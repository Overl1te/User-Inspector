from __future__ import annotations

import asyncio

import httpx

from app.github_client import GitHubClient


def test_get_user_public_stats_aggregates_repositories() -> None:
    client = GitHubClient()

    async def fake_request(method: str, path: str, params=None):  # type: ignore[no-untyped-def]
        if path == "/users/octocat":
            return {
                "login": "octocat",
                "name": "The Octocat",
                "html_url": "https://github.com/octocat",
                "avatar_url": "https://example.com/avatar.png",
                "followers": 10,
                "following": 2,
                "public_repos": 4,
                "public_gists": 1,
                "created_at": "2020-01-01T00:00:00Z",
                "updated_at": "2024-01-01T00:00:00Z",
            }
        if path == "/users/octocat/repos":
            page = int((params or {}).get("page", 1))
            if page == 1:
                return [
                    {
                        "name": "api",
                        "fork": False,
                        "archived": False,
                        "stargazers_count": 11,
                        "forks_count": 4,
                        "size": 200,
                        "language": "Python",
                        "languages_url": "https://api.github.com/repos/octocat/api/languages",
                    },
                    {
                        "name": "forked",
                        "fork": True,
                        "archived": False,
                        "stargazers_count": 30,
                        "forks_count": 9,
                        "size": 100,
                        "language": "Go",
                        "languages_url": "https://api.github.com/repos/octocat/forked/languages",
                    },
                    {
                        "name": "archived",
                        "fork": False,
                        "archived": True,
                        "stargazers_count": 8,
                        "forks_count": 2,
                        "size": 30,
                        "language": "Rust",
                        "languages_url": "https://api.github.com/repos/octocat/archived/languages",
                    },
                ]
            return []
        if path == "/repos/octocat/api/languages":
            return {"Python": 150000, "HTML": 28000, "Dockerfile": 5000}
        raise AssertionError(f"Unexpected path: {path}")

    client._request = fake_request  # type: ignore[method-assign]

    async def fake_avatar(*_args, **_kwargs):  # type: ignore[no-untyped-def]
        return None

    client._fetch_avatar_data_url = fake_avatar  # type: ignore[method-assign]
    stats = asyncio.run(client.get_user_public_stats("octocat"))

    assert stats.username == "octocat"
    assert stats.display_name == "The Octocat"
    assert stats.total_stars == 11
    assert stats.total_forks == 4
    assert stats.repositories_scanned == 1
    assert stats.languages["Python"] == 150000
    assert stats.languages["HTML"] == 28000
    assert stats.languages["Dockerfile"] == 5000
    assert "Go" not in stats.languages
    assert "Rust" not in stats.languages


def test_http_error_detail_for_blank_connect_error() -> None:
    detail = GitHubClient._http_error_detail(httpx.ConnectError(""))
    assert detail == "Could not establish network connection to GitHub API."


def test_http_error_detail_prefers_exception_message() -> None:
    detail = GitHubClient._http_error_detail(httpx.HTTPError("boom"))
    assert detail == "boom"
