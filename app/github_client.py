"""Async GitHub REST API client for user statistics endpoints."""

from __future__ import annotations

import asyncio
import base64
from dataclasses import dataclass
from datetime import datetime
from typing import Any
from urllib.parse import urlparse

import httpx

from app.config import get_settings


class GitHubAPIError(Exception):
    """Raised when GitHub API request fails or returns invalid response."""

    pass


@dataclass
class UserPublicStats:
    """Aggregated public profile statistics used by cards and JSON API."""

    username: str
    display_name: str | None
    html_url: str
    avatar_url: str
    avatar_data_url: str | None
    bio: str | None
    company: str | None
    blog: str | None
    location: str | None
    twitter_username: str | None
    followers: int
    following: int
    public_repos: int
    public_gists: int
    total_stars: int
    total_forks: int
    repositories_scanned: int
    account_created_at: datetime | None
    account_updated_at: datetime | None
    languages: dict[str, int]
    language_total_bytes: int


class GitHubClient:
    """High-level GitHub API client with typed helper methods."""

    REPOS_PER_PAGE = 100
    MAX_REPO_PAGES = 10
    LANGS_CONCURRENCY = 8

    def __init__(self, token: str | None = None) -> None:
        settings = get_settings()
        self.base_url = settings.github_api_base.rstrip("/")
        runtime_token = token.strip() if isinstance(token, str) else None
        self.token = runtime_token or settings.github_app_token or settings.github_token
        self.headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "user-inspector",
        }
        if self.token:
            self.headers["Authorization"] = f"Bearer {self.token}"

    async def check_user_access(self, username: str) -> None:
        """Validate user visibility and token access."""

        await self._request("GET", f"/users/{username}")

    async def get_user_public_stats(
        self,
        username: str,
        *,
        exclude_repos: set[str] | None = None,
        include_forks: bool = False,
        include_archived: bool = False,
    ) -> UserPublicStats:
        """Fetch profile and aggregate repository-level stats for one GitHub user."""

        profile = await self._request("GET", f"/users/{username}")
        repos = await self._fetch_user_repositories(username)
        excluded = {item.strip().lower() for item in (exclude_repos or set()) if item.strip()}

        total_stars = 0
        total_forks = 0
        repositories_scanned = 0
        languages: dict[str, int] = {}
        scanned_repos: list[dict[str, object]] = []

        for repo in repos:
            if not isinstance(repo, dict):
                continue
            name = str(repo.get("name", "")).strip()
            if not name:
                continue
            if name.lower() in excluded:
                continue

            is_fork = bool(repo.get("fork", False))
            is_archived = bool(repo.get("archived", False))
            if is_fork and not include_forks:
                continue
            if is_archived and not include_archived:
                continue

            repositories_scanned += 1
            total_stars += self._safe_int(repo.get("stargazers_count"))
            total_forks += self._safe_int(repo.get("forks_count"))
            scanned_repos.append(repo)

        semaphore = asyncio.Semaphore(self.LANGS_CONCURRENCY)
        language_maps = await asyncio.gather(
            *(self._fetch_repo_languages(repo, semaphore=semaphore) for repo in scanned_repos)
        )
        for repo, repo_langs in zip(scanned_repos, language_maps, strict=False):
            if repo_langs:
                for language, amount in repo_langs.items():
                    languages[language] = languages.get(language, 0) + amount
                continue
            # Fallback to repo primary language when detailed language stats are unavailable.
            language = repo.get("language")
            if isinstance(language, str) and language.strip():
                size_kb = max(self._safe_int(repo.get("size")), 1)
                languages[language] = languages.get(language, 0) + size_kb * 1024

        avatar_url = str(profile.get("avatar_url", ""))
        avatar_data_url = await self._fetch_avatar_data_url(avatar_url)

        return UserPublicStats(
            username=str(profile.get("login", username)),
            display_name=profile.get("name") if isinstance(profile.get("name"), str) else None,
            html_url=str(profile.get("html_url", f"https://github.com/{username}")),
            avatar_url=avatar_url,
            avatar_data_url=avatar_data_url,
            bio=profile.get("bio") if isinstance(profile.get("bio"), str) else None,
            company=profile.get("company") if isinstance(profile.get("company"), str) else None,
            blog=profile.get("blog") if isinstance(profile.get("blog"), str) else None,
            location=profile.get("location") if isinstance(profile.get("location"), str) else None,
            twitter_username=(
                profile.get("twitter_username")
                if isinstance(profile.get("twitter_username"), str)
                else None
            ),
            followers=self._safe_int(profile.get("followers")),
            following=self._safe_int(profile.get("following")),
            public_repos=self._safe_int(profile.get("public_repos")),
            public_gists=self._safe_int(profile.get("public_gists")),
            total_stars=total_stars,
            total_forks=total_forks,
            repositories_scanned=repositories_scanned,
            account_created_at=self._parse_dt(profile.get("created_at")),
            account_updated_at=self._parse_dt(profile.get("updated_at")),
            languages=languages,
            language_total_bytes=sum(languages.values()),
        )

    async def _fetch_user_repositories(self, username: str) -> list[dict[str, object]]:
        rows: list[dict[str, object]] = []
        for page in range(1, self.MAX_REPO_PAGES + 1):
            payload = await self._request(
                "GET",
                f"/users/{username}/repos",
                params={
                    "per_page": self.REPOS_PER_PAGE,
                    "page": page,
                    "type": "owner",
                    "sort": "updated",
                    "direction": "desc",
                },
            )
            if not isinstance(payload, list):
                break
            typed_page = [item for item in payload if isinstance(item, dict)]
            rows.extend(typed_page)
            if len(payload) < self.REPOS_PER_PAGE:
                break
        return rows

    async def _fetch_repo_languages(
        self,
        repo: dict[str, object],
        *,
        semaphore: asyncio.Semaphore | None = None,
    ) -> dict[str, int]:
        raw_url = str(repo.get("languages_url", "")).strip()
        path = self._extract_api_path(raw_url)
        if not path:
            return {}
        try:
            if semaphore is None:
                payload = await self._request("GET", path)
            else:
                async with semaphore:
                    payload = await self._request("GET", path)
        except GitHubAPIError:
            return {}

        if not isinstance(payload, dict):
            return {}
        result: dict[str, int] = {}
        for language, amount in payload.items():
            if not isinstance(language, str):
                continue
            safe_amount = max(self._safe_int(amount), 0)
            if safe_amount <= 0:
                continue
            clean_name = language.strip()
            if not clean_name:
                continue
            result[clean_name] = result.get(clean_name, 0) + safe_amount
        return result

    @staticmethod
    def _extract_api_path(url_or_path: str) -> str:
        raw = (url_or_path or "").strip()
        if not raw:
            return ""
        if raw.startswith("/"):
            return raw
        parsed = urlparse(raw)
        path = parsed.path or ""
        if not path.startswith("/"):
            return ""
        if parsed.query:
            return f"{path}?{parsed.query}"
        return path

    async def _request(self, method: str, path: str, params: dict[str, Any] | None = None) -> Any:
        url = f"{self.base_url}{path}"
        timeout = httpx.Timeout(20.0)
        async with httpx.AsyncClient(timeout=timeout) as client:
            try:
                response = await client.request(method, url, headers=self.headers, params=params)
            except httpx.HTTPError as exc:
                detail = self._http_error_detail(exc)
                raise GitHubAPIError(f"GitHub request failed: {detail}") from exc

        payload: Any = None
        try:
            payload = response.json()
        except ValueError:
            payload = None

        if response.status_code in (401, 403):
            detail = (
                payload.get("message")
                if isinstance(payload, dict)
                else "Unauthorized or rate-limited by GitHub API."
            )
            raise GitHubAPIError(f"GitHub API error ({response.status_code}): {detail}")
        if response.status_code >= 400:
            detail = (
                payload.get("message")
                if isinstance(payload, dict)
                else response.text[:200] or "Unknown error"
            )
            raise GitHubAPIError(f"GitHub API error ({response.status_code}): {detail}")
        if payload is not None:
            return payload
        raise GitHubAPIError("GitHub API returned non-JSON response.")

    async def _fetch_avatar_data_url(self, avatar_url: str) -> str | None:
        """Fetch avatar bytes and convert to inline data URL for stable SVG rendering."""

        source = (avatar_url or "").strip()
        if not source:
            return None
        sized = source
        if "?" in sized:
            sized = f"{sized}&s=96"
        else:
            sized = f"{sized}?s=96"
        try:
            async with httpx.AsyncClient(timeout=httpx.Timeout(10.0)) as client:
                response = await client.get(sized, headers={"User-Agent": "user-inspector"})
        except httpx.HTTPError:
            return None
        if response.status_code >= 400:
            return None
        content = response.content
        if not content:
            return None
        mime = response.headers.get("content-type", "image/png").split(";")[0].strip() or "image/png"
        encoded = base64.b64encode(content).decode("ascii")
        return f"data:{mime};base64,{encoded}"

    @staticmethod
    def _http_error_detail(exc: httpx.HTTPError) -> str:
        direct = str(exc).strip()
        if direct:
            return direct
        cause = exc.__cause__ or exc.__context__
        if cause:
            nested = str(cause).strip()
            if nested:
                return nested
        if isinstance(exc, httpx.ConnectTimeout):
            return "Connection timed out while reaching GitHub API."
        if isinstance(exc, httpx.ReadTimeout):
            return "GitHub API did not respond in time."
        if isinstance(exc, httpx.ConnectError):
            return "Could not establish network connection to GitHub API."
        if isinstance(exc, httpx.TimeoutException):
            return "GitHub API request timed out."
        return f"{exc.__class__.__name__} while contacting GitHub API."

    @staticmethod
    def _parse_dt(value: str | None) -> datetime | None:
        if not value:
            return None
        return datetime.fromisoformat(value.replace("Z", "+00:00"))

    @staticmethod
    def _safe_int(value: object, default: int = 0) -> int:
        try:
            return int(value)
        except (TypeError, ValueError):
            return default
