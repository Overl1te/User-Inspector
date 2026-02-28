"""FastAPI application entrypoint for User Inspector."""

from __future__ import annotations

import os
import time
from collections import defaultdict, deque
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles

from app.config import get_settings
from app.github_client import GitHubAPIError, GitHubClient, UserPublicStats
from app.stats_card import build_top_languages_svg, build_user_stats_svg
from app.theme_store import HEX_COLOR_RE, THEME_KEYS, get_theme_palette

settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0")
APP_DIR = Path(__file__).resolve().parent
WEB_DIR = APP_DIR.parent / "web"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
if WEB_DIR.exists():
    app.mount("/web", StaticFiles(directory=str(WEB_DIR), html=True), name="web")

_RATE_WINDOW_SECONDS = 60
_USER_STATS_CACHE_TTL_SECONDS = 300
_scan_requests: dict[str, deque[float]] = defaultdict(deque)
_scan_daily_usage: dict[str, tuple[date, int]] = {}
_user_stats_cache: dict[str, tuple[float, UserPublicStats]] = {}
_started_at = time.time()
_metrics: dict[str, float] = {
    "http_requests_total": 0,
    "http_request_errors_total": 0,
    "github_api_errors_total": 0,
    "stats_cache_hits_total": 0,
    "stats_cache_misses_total": 0,
}
_PAGES_HOME_URL = os.getenv("USI_PUBLIC_WEB_URL", "https://overl1te.github.io/User-Inspector/")
_PAGES_GENERATOR_URL = os.getenv(
    "USI_PUBLIC_GENERATOR_URL",
    f"{_PAGES_HOME_URL.rstrip('/')}/generator.html",
)


@app.middleware("http")
async def collect_http_metrics(request: Request, call_next: Any) -> Any:
    _metrics["http_requests_total"] += 1
    try:
        return await call_next(request)
    except Exception:
        _metrics["http_request_errors_total"] += 1
        raise


@app.get("/", response_class=HTMLResponse)
async def index(lang: str = "en") -> HTMLResponse:
    normalized_lang = normalize_lang(lang)
    if _is_vercel_runtime():
        return HTMLResponse(content=_backend_landing_page(normalized_lang))
    if WEB_DIR.exists():
        return RedirectResponse(url=f"/web/index.html?lang={normalized_lang}", status_code=307)
    return HTMLResponse(content=_backend_landing_page(normalized_lang))


@app.get("/generator", response_class=HTMLResponse)
async def generator(lang: str = "en") -> HTMLResponse:
    normalized_lang = normalize_lang(lang)
    if _is_vercel_runtime():
        return RedirectResponse(url=_lang_url(_PAGES_GENERATOR_URL, normalized_lang), status_code=307)
    if WEB_DIR.exists():
        return RedirectResponse(url=f"/web/generator.html?lang={normalized_lang}", status_code=307)
    return RedirectResponse(url=_lang_url(_PAGES_GENERATOR_URL, normalized_lang), status_code=307)


@app.get("/health")
async def health() -> JSONResponse:
    return JSONResponse(
        {
            "status": "ok",
            "app": settings.app_name,
            "uptime_seconds": int(time.time() - _started_at),
            "timestamp": datetime.now(UTC).isoformat(),
        }
    )


@app.get("/metrics")
async def metrics() -> PlainTextResponse:
    lines = []
    for key in sorted(_metrics):
        lines.append(f"# TYPE {key} counter")
        lines.append(f"{key} {int(_metrics[key])}")
    lines.append("# TYPE uptime_seconds gauge")
    lines.append(f"uptime_seconds {int(time.time() - _started_at)}")
    return PlainTextResponse("\n".join(lines) + "\n")


@app.api_route("/api/stats/user/{username}.json", methods=["GET", "HEAD"])
async def user_stats_json(
    username: str,
    fields: str | None = None,
    langs_count: int = Query(default=8, ge=1, le=30),
    exclude_repo: str | None = None,
    include_forks: bool = False,
    include_archived: bool = False,
) -> JSONResponse:
    payload = await _build_user_stats_payload(
        username,
        langs_count=langs_count,
        exclude_repo=exclude_repo,
        include_forks=include_forks,
        include_archived=include_archived,
    )
    if fields:
        user_raw = payload.get("user")
        if isinstance(user_raw, dict):
            payload["user"] = _select_dict_fields(user_raw, fields)
    return JSONResponse(payload)


@app.api_route("/api/stats/user/{username}.svg", methods=["GET", "HEAD"])
async def user_stats_svg(
    username: str,
    theme: str = "ocean",
    locale: str = "en",
    hide: str | None = None,
    title: str | None = None,
    custom_title: str | None = None,
    card_width: int = Query(default=760, ge=640, le=1400),
    animate: bool = False,
    disable_animations: bool = False,
    animation: str = "all",
    duration: int = Query(default=1400, ge=350, le=7000),
    cache_seconds: int = Query(default=21600, ge=0, le=86400),
    exclude_repo: str | None = None,
    include_forks: bool = False,
    include_archived: bool = False,
    bg_start: str | None = Query(default=None),
    bg_end: str | None = Query(default=None),
    border: str | None = Query(default=None),
    panel: str | None = Query(default=None),
    overlay: str | None = Query(default=None),
    chip_bg: str | None = Query(default=None),
    chip_text: str | None = Query(default=None),
    text: str | None = Query(default=None),
    muted: str | None = Query(default=None),
    accent: str | None = Query(default=None),
    accent_2: str | None = Query(default=None),
    accent_soft: str | None = Query(default=None),
    track: str | None = Query(default=None),
    pass_color: str | None = Query(default=None, alias="pass"),
    warn: str | None = Query(default=None),
    fail: str | None = Query(default=None),
    hide_border: bool = False,
    bg_color: str | None = None,
    title_color: str | None = None,
    text_color: str | None = None,
    icon_color: str | None = None,
) -> Response:
    payload = await _build_user_stats_payload(
        username,
        langs_count=8,
        exclude_repo=exclude_repo,
        include_forks=include_forks,
        include_archived=include_archived,
    )
    hidden = _parse_csv_flags(hide)
    if disable_animations:
        animate = False
    resolved_title = custom_title.strip() if custom_title and custom_title.strip() else title
    custom_theme = _collect_custom_theme(
        theme=theme,
        hide_border=hide_border,
        raw_values={
            "bg_start": bg_start,
            "bg_end": bg_end,
            "border": border,
            "panel": panel,
            "overlay": overlay,
            "chip_bg": chip_bg,
            "chip_text": chip_text,
            "text": text,
            "muted": muted,
            "accent": accent,
            "accent_2": accent_2,
            "accent_soft": accent_soft,
            "track": track,
            "pass": pass_color,
            "warn": warn,
            "fail": fail,
        },
        mapped_compat_colors={
            "bg_color": bg_color,
            "title_color": title_color,
            "text_color": text_color,
            "icon_color": icon_color,
        },
    )
    svg = build_user_stats_svg(
        payload,
        theme=theme,
        custom_theme=custom_theme,
        locale=normalize_lang(locale),
        card_width=card_width,
        hide=hidden,
        title=resolved_title,
        animate=animate,
        animation=animation,
        duration_ms=duration,
    )
    return Response(content=svg, media_type="image/svg+xml", headers=_svg_cache_headers(cache_seconds))


@app.api_route("/api/stats/top-langs/{username}.json", methods=["GET", "HEAD"])
async def top_langs_json(
    username: str,
    fields: str | None = None,
    langs_count: int = Query(default=8, ge=1, le=30),
    exclude_repo: str | None = None,
    include_forks: bool = False,
    include_archived: bool = False,
) -> JSONResponse:
    payload = await _build_top_languages_payload(
        username,
        langs_count=langs_count,
        exclude_repo=exclude_repo,
        include_forks=include_forks,
        include_archived=include_archived,
    )
    if fields:
        payload["languages"] = _select_fields_from_rows(payload.get("languages"), fields)
    return JSONResponse(payload)


@app.api_route("/api/stats/top-langs/{username}.svg", methods=["GET", "HEAD"])
async def top_langs_svg(
    username: str,
    theme: str = "ocean",
    locale: str = "en",
    hide: str | None = None,
    title: str | None = None,
    custom_title: str | None = None,
    card_width: int = Query(default=760, ge=640, le=1400),
    langs_count: int = Query(default=6, ge=1, le=10),
    animate: bool = False,
    disable_animations: bool = False,
    animation: str = "all",
    duration: int = Query(default=1400, ge=350, le=7000),
    cache_seconds: int = Query(default=21600, ge=0, le=86400),
    exclude_repo: str | None = None,
    include_forks: bool = False,
    include_archived: bool = False,
    bg_start: str | None = Query(default=None),
    bg_end: str | None = Query(default=None),
    border: str | None = Query(default=None),
    panel: str | None = Query(default=None),
    overlay: str | None = Query(default=None),
    chip_bg: str | None = Query(default=None),
    chip_text: str | None = Query(default=None),
    text: str | None = Query(default=None),
    muted: str | None = Query(default=None),
    accent: str | None = Query(default=None),
    accent_2: str | None = Query(default=None),
    accent_soft: str | None = Query(default=None),
    track: str | None = Query(default=None),
    pass_color: str | None = Query(default=None, alias="pass"),
    warn: str | None = Query(default=None),
    fail: str | None = Query(default=None),
    hide_border: bool = False,
    bg_color: str | None = None,
    title_color: str | None = None,
    text_color: str | None = None,
    icon_color: str | None = None,
) -> Response:
    payload = await _build_top_languages_payload(
        username,
        langs_count=max(1, langs_count),
        exclude_repo=exclude_repo,
        include_forks=include_forks,
        include_archived=include_archived,
    )
    hidden = _parse_csv_flags(hide)
    if disable_animations:
        animate = False
    resolved_title = custom_title.strip() if custom_title and custom_title.strip() else title
    custom_theme = _collect_custom_theme(
        theme=theme,
        hide_border=hide_border,
        raw_values={
            "bg_start": bg_start,
            "bg_end": bg_end,
            "border": border,
            "panel": panel,
            "overlay": overlay,
            "chip_bg": chip_bg,
            "chip_text": chip_text,
            "text": text,
            "muted": muted,
            "accent": accent,
            "accent_2": accent_2,
            "accent_soft": accent_soft,
            "track": track,
            "pass": pass_color,
            "warn": warn,
            "fail": fail,
        },
        mapped_compat_colors={
            "bg_color": bg_color,
            "title_color": title_color,
            "text_color": text_color,
            "icon_color": icon_color,
        },
    )
    svg = build_top_languages_svg(
        payload,
        theme=theme,
        custom_theme=custom_theme,
        locale=normalize_lang(locale),
        card_width=card_width,
        langs_count=langs_count,
        hide=hidden,
        title=resolved_title,
        animate=animate,
        animation=animation,
        duration_ms=duration,
    )
    return Response(content=svg, media_type="image/svg+xml", headers=_svg_cache_headers(cache_seconds))


@app.api_route("/api", methods=["GET", "HEAD"])
async def readme_stats_api(
    username: str | None = None,
    user: str | None = None,
    login: str | None = None,
    kind: str = Query(default="user", pattern="^(user|top-langs)$"),
    format: str = Query(default="svg", pattern="^(svg|json)$"),
    theme: str = "ocean",
    locale: str = "en",
    hide: str | None = None,
    title: str | None = None,
    custom_title: str | None = None,
    card_width: int = Query(default=760, ge=640, le=1400),
    langs_count: int = Query(default=6, ge=1, le=30),
    animate: bool = False,
    disable_animations: bool = False,
    animation: str = "all",
    duration: int = Query(default=1400, ge=350, le=7000),
    cache_seconds: int = Query(default=21600, ge=0, le=86400),
    fields: str | None = None,
    exclude_repo: str | None = None,
    include_forks: bool = False,
    include_archived: bool = False,
    bg_start: str | None = Query(default=None),
    bg_end: str | None = Query(default=None),
    border: str | None = Query(default=None),
    panel: str | None = Query(default=None),
    overlay: str | None = Query(default=None),
    chip_bg: str | None = Query(default=None),
    chip_text: str | None = Query(default=None),
    text: str | None = Query(default=None),
    muted: str | None = Query(default=None),
    accent: str | None = Query(default=None),
    accent_2: str | None = Query(default=None),
    accent_soft: str | None = Query(default=None),
    track: str | None = Query(default=None),
    pass_color: str | None = Query(default=None, alias="pass"),
    warn: str | None = Query(default=None),
    fail: str | None = Query(default=None),
    hide_border: bool = False,
    bg_color: str | None = None,
    title_color: str | None = None,
    text_color: str | None = None,
    icon_color: str | None = None,
) -> Response:
    normalized_username = _pick_username(username, user, login)
    if not normalized_username:
        raise HTTPException(status_code=400, detail="Use query params: username=<username>")

    normalized_locale = normalize_lang(locale)
    resolved_title = custom_title.strip() if custom_title and custom_title.strip() else title

    if format == "json":
        if kind == "top-langs":
            payload = await _build_top_languages_payload(
                normalized_username,
                langs_count=langs_count,
                exclude_repo=exclude_repo,
                include_forks=include_forks,
                include_archived=include_archived,
            )
            if fields:
                payload["languages"] = _select_fields_from_rows(payload.get("languages"), fields)
        else:
            payload = await _build_user_stats_payload(
                normalized_username,
                langs_count=langs_count,
                exclude_repo=exclude_repo,
                include_forks=include_forks,
                include_archived=include_archived,
            )
            if fields:
                user_raw = payload.get("user")
                if isinstance(user_raw, dict):
                    payload["user"] = _select_dict_fields(user_raw, fields)
        return JSONResponse(payload)

    hidden = _parse_csv_flags(hide)
    if disable_animations:
        animate = False
    custom_theme = _collect_custom_theme(
        theme=theme,
        hide_border=hide_border,
        raw_values={
            "bg_start": bg_start,
            "bg_end": bg_end,
            "border": border,
            "panel": panel,
            "overlay": overlay,
            "chip_bg": chip_bg,
            "chip_text": chip_text,
            "text": text,
            "muted": muted,
            "accent": accent,
            "accent_2": accent_2,
            "accent_soft": accent_soft,
            "track": track,
            "pass": pass_color,
            "warn": warn,
            "fail": fail,
        },
        mapped_compat_colors={
            "bg_color": bg_color,
            "title_color": title_color,
            "text_color": text_color,
            "icon_color": icon_color,
        },
    )

    if kind == "top-langs":
        payload = await _build_top_languages_payload(
            normalized_username,
            langs_count=max(1, langs_count),
            exclude_repo=exclude_repo,
            include_forks=include_forks,
            include_archived=include_archived,
        )
        svg = build_top_languages_svg(
            payload,
            theme=theme,
            custom_theme=custom_theme,
            locale=normalized_locale,
            card_width=card_width,
            langs_count=langs_count,
            hide=hidden,
            title=resolved_title,
            animate=animate,
            animation=animation,
            duration_ms=duration,
        )
    else:
        payload = await _build_user_stats_payload(
            normalized_username,
            langs_count=langs_count,
            exclude_repo=exclude_repo,
            include_forks=include_forks,
            include_archived=include_archived,
        )
        svg = build_user_stats_svg(
            payload,
            theme=theme,
            custom_theme=custom_theme,
            locale=normalized_locale,
            card_width=card_width,
            hide=hidden,
            title=resolved_title,
            animate=animate,
            animation=animation,
            duration_ms=duration,
        )
    return Response(content=svg, media_type="image/svg+xml", headers=_svg_cache_headers(cache_seconds))


@app.api_route("/api/top-langs", methods=["GET", "HEAD"])
async def top_langs_compat_endpoint(
    username: str | None = None,
    user: str | None = None,
    login: str | None = None,
    format: str = Query(default="svg", pattern="^(svg|json)$"),
    theme: str = "ocean",
    locale: str = "en",
    hide: str | None = None,
    title: str | None = None,
    custom_title: str | None = None,
    card_width: int = Query(default=760, ge=640, le=1400),
    langs_count: int = Query(default=6, ge=1, le=30),
    animate: bool = False,
    disable_animations: bool = False,
    animation: str = "all",
    duration: int = Query(default=1400, ge=350, le=7000),
    cache_seconds: int = Query(default=21600, ge=0, le=86400),
    exclude_repo: str | None = None,
    include_forks: bool = False,
    include_archived: bool = False,
) -> Response:
    normalized_username = _pick_username(username, user, login)
    if not normalized_username:
        raise HTTPException(status_code=400, detail="Use query params: username=<username>")
    if format == "json":
        payload = await _build_top_languages_payload(
            normalized_username,
            langs_count=langs_count,
            exclude_repo=exclude_repo,
            include_forks=include_forks,
            include_archived=include_archived,
        )
        return JSONResponse(payload)
    if disable_animations:
        animate = False
    resolved_title = custom_title.strip() if custom_title and custom_title.strip() else title
    payload = await _build_top_languages_payload(
        normalized_username,
        langs_count=max(1, langs_count),
        exclude_repo=exclude_repo,
        include_forks=include_forks,
        include_archived=include_archived,
    )
    svg = build_top_languages_svg(
        payload,
        theme=theme,
        custom_theme=None,
        locale=normalize_lang(locale),
        card_width=card_width,
        langs_count=langs_count,
        hide=_parse_csv_flags(hide),
        title=resolved_title,
        animate=animate,
        animation=animation,
        duration_ms=duration,
    )
    return Response(content=svg, media_type="image/svg+xml", headers=_svg_cache_headers(cache_seconds))


async def _build_user_stats_payload(
    username: str,
    *,
    langs_count: int = 8,
    exclude_repo: str | None = None,
    include_forks: bool = False,
    include_archived: bool = False,
) -> dict[str, object]:
    exclude_repos = _parse_csv_flags(exclude_repo)
    stats = await _fetch_user_stats(
        username,
        exclude_repos=exclude_repos,
        include_forks=include_forks,
        include_archived=include_archived,
    )
    languages = _serialize_languages(stats.languages, limit=max(1, langs_count))
    user_data = _serialize_user_stats(stats)
    return {
        "generated_at": datetime.now(UTC).isoformat(),
        "user": user_data,
        "languages": languages,
        "links": {
            "user_json": f"/api/stats/user/{stats.username}.json",
            "user_svg": f"/api/stats/user/{stats.username}.svg",
            "top_langs_json": f"/api/stats/top-langs/{stats.username}.json",
            "top_langs_svg": f"/api/stats/top-langs/{stats.username}.svg",
        },
    }


async def _build_top_languages_payload(
    username: str,
    *,
    langs_count: int = 8,
    exclude_repo: str | None = None,
    include_forks: bool = False,
    include_archived: bool = False,
) -> dict[str, object]:
    payload = await _build_user_stats_payload(
        username,
        langs_count=langs_count,
        exclude_repo=exclude_repo,
        include_forks=include_forks,
        include_archived=include_archived,
    )
    return {
        "generated_at": payload["generated_at"],
        "user": payload["user"],
        "languages": payload["languages"],
        "links": payload["links"],
    }


async def _fetch_user_stats(
    username: str,
    *,
    exclude_repos: set[str],
    include_forks: bool,
    include_archived: bool,
) -> UserPublicStats:
    _enforce_scan_access_limits()
    key = (
        f"{username.strip().lower()}|exclude={','.join(sorted(exclude_repos))}"
        f"|forks={1 if include_forks else 0}|archived={1 if include_archived else 0}"
    )
    cached = _user_stats_cache.get(key)
    if cached and (time.time() - cached[0]) <= _USER_STATS_CACHE_TTL_SECONDS:
        _metrics["stats_cache_hits_total"] += 1
        return cached[1]

    _metrics["stats_cache_misses_total"] += 1
    client = GitHubClient()
    try:
        stats = await client.get_user_public_stats(
            username,
            exclude_repos=exclude_repos,
            include_forks=include_forks,
            include_archived=include_archived,
        )
    except GitHubAPIError as exc:
        _metrics["github_api_errors_total"] += 1
        raise _github_error_to_http(exc) from exc
    _user_stats_cache[key] = (time.time(), stats)
    return stats


def _serialize_user_stats(stats: UserPublicStats) -> dict[str, object]:
    return {
        "username": stats.username,
        "display_name": stats.display_name,
        "html_url": stats.html_url,
        "avatar_url": stats.avatar_url,
        "avatar_data_url": stats.avatar_data_url,
        "bio": stats.bio,
        "company": stats.company,
        "blog": stats.blog,
        "location": stats.location,
        "twitter_username": stats.twitter_username,
        "followers": stats.followers,
        "following": stats.following,
        "public_repos": stats.public_repos,
        "public_gists": stats.public_gists,
        "total_stars": stats.total_stars,
        "total_forks": stats.total_forks,
        "repositories_scanned": stats.repositories_scanned,
        "account_created_at": stats.account_created_at.isoformat() if stats.account_created_at else None,
        "account_updated_at": stats.account_updated_at.isoformat() if stats.account_updated_at else None,
        "language_total_bytes": stats.language_total_bytes,
    }


def _serialize_languages(languages: dict[str, int], limit: int = 8) -> list[dict[str, object]]:
    total = sum(max(0, int(amount)) for amount in languages.values())
    rows: list[dict[str, object]] = []
    for name, amount in sorted(languages.items(), key=lambda item: item[1], reverse=True)[:limit]:
        safe_amount = max(0, int(amount))
        percent = round((safe_amount / total) * 100, 2) if total > 0 else 0.0
        rows.append({"name": name, "bytes": safe_amount, "percent": percent})
    return rows


def _pick_username(username: str | None, user: str | None, login: str | None) -> str | None:
    for candidate in (username, user, login):
        if candidate and candidate.strip():
            return candidate.strip()
    return None


def normalize_lang(lang: str) -> str:
    return "ru" if str(lang).strip().lower() == "ru" else "en"


def _parse_csv_flags(value: str | None) -> set[str]:
    if not value:
        return set()
    return {item.strip().lower() for item in value.split(",") if item.strip()}


def _collect_custom_theme(
    *,
    theme: str,
    hide_border: bool,
    raw_values: dict[str, str | None],
    mapped_compat_colors: dict[str, str | None],
) -> dict[str, str] | None:
    sanitized: dict[str, str] = {}
    for key in THEME_KEYS:
        normalized = _normalize_hex_color(raw_values.get(key))
        if normalized:
            sanitized[key] = normalized

    bg_color = _normalize_hex_color(mapped_compat_colors.get("bg_color"))
    title_color = _normalize_hex_color(mapped_compat_colors.get("title_color"))
    text_color = _normalize_hex_color(mapped_compat_colors.get("text_color"))
    icon_color = _normalize_hex_color(mapped_compat_colors.get("icon_color"))
    if bg_color:
        sanitized["bg_start"] = bg_color
        sanitized["bg_end"] = bg_color
    if title_color:
        sanitized["accent"] = title_color
    if text_color:
        sanitized["text"] = text_color
    if icon_color:
        sanitized["accent_2"] = icon_color

    if hide_border:
        base = get_theme_palette(theme)
        sanitized["border"] = sanitized.get("bg_end") or base.get("bg_end", "#FFFFFF")
    return sanitized or None


def _normalize_hex_color(value: str | None) -> str | None:
    if not value:
        return None
    candidate = value.strip()
    if candidate and not candidate.startswith("#"):
        candidate = f"#{candidate}"
    if not HEX_COLOR_RE.match(candidate):
        return None
    if len(candidate) == 4:
        candidate = "#" + "".join(ch * 2 for ch in candidate[1:])
    return candidate.upper()


def _select_dict_fields(data: dict[str, object], fields: str) -> dict[str, object]:
    allowed = _parse_csv_flags(fields)
    if not allowed:
        return data
    return {key: value for key, value in data.items() if key.lower() in allowed}


def _select_fields_from_rows(data: object, fields: str) -> list[dict[str, object]]:
    allowed = _parse_csv_flags(fields)
    if not allowed or not isinstance(data, list):
        return data if isinstance(data, list) else []
    rows: list[dict[str, object]] = []
    for item in data:
        if not isinstance(item, dict):
            continue
        rows.append({key: value for key, value in item.items() if key.lower() in allowed})
    return rows


def _github_error_to_http(exc: GitHubAPIError) -> HTTPException:
    message = str(exc)
    lowered = message.lower()
    if "rate limit exceeded" in lowered:
        return HTTPException(
            status_code=429,
            detail=(
                "GitHub API rate limit exceeded. Add `github.token` to `config.yml` "
                "or set `USI_GITHUB_TOKEN`, then restart the app."
            ),
        )
    if "(401)" in lowered or "bad credentials" in lowered:
        return HTTPException(
            status_code=401,
            detail="GitHub authentication failed. Check `github.token` in `config.yml`.",
        )
    if "github api error (404)" in lowered:
        return HTTPException(status_code=404, detail="GitHub user not found.")
    return HTTPException(status_code=502, detail=message)


def _svg_cache_headers(cache_seconds: int) -> dict[str, str]:
    if cache_seconds <= 0:
        return {"Cache-Control": "no-store"}
    return {"Cache-Control": f"public, max-age={cache_seconds}"}


def _enforce_scan_access_limits() -> None:
    identity = "global"
    now = time.time()
    queue = _scan_requests[identity]
    while queue and now - queue[0] > _RATE_WINDOW_SECONDS:
        queue.popleft()
    if len(queue) >= settings.scan_rate_limit_per_minute:
        raise HTTPException(status_code=429, detail="Rate limit exceeded.")
    queue.append(now)
    if settings.scan_daily_quota <= 0:
        return
    today = datetime.now(UTC).date()
    day, count = _scan_daily_usage.get(identity, (today, 0))
    if day != today:
        day, count = today, 0
    if count >= settings.scan_daily_quota:
        raise HTTPException(status_code=429, detail=f"Daily quota exceeded: {settings.scan_daily_quota}")
    _scan_daily_usage[identity] = (day, count + 1)


def _is_vercel_runtime() -> bool:
    return bool(os.getenv("VERCEL"))


def _lang_url(url: str, lang: str) -> str:
    separator = "&" if "?" in url else "?"
    return f"{url}{separator}lang={lang}"


def _backend_landing_page(lang: str) -> str:
    home_url = _lang_url(_PAGES_HOME_URL, lang)
    generator_url = _lang_url(_PAGES_GENERATOR_URL, lang)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{settings.app_name} - API endpoint</title>
  <meta http-equiv="refresh" content="3; url={generator_url}">
  <style>
    :root {{
      color-scheme: light;
      --bg: #f6f9ff;
      --card: #ffffff;
      --text: #0f172a;
      --muted: #475569;
      --accent: #2563eb;
      --line: #dbeafe;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      background: radial-gradient(900px 400px at 50% -10%, #dbeafe 0%, transparent 65%), var(--bg);
      font-family: "Segoe UI", sans-serif;
      color: var(--text);
      padding: 1rem;
    }}
    .card {{
      max-width: 620px;
      width: 100%;
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 1.15rem;
      box-shadow: 0 12px 34px rgba(15, 23, 42, 0.08);
    }}
    h1 {{
      margin: 0 0 0.5rem;
      font-size: 1.28rem;
    }}
    p {{
      margin: 0 0 0.64rem;
      color: var(--muted);
      line-height: 1.45;
    }}
    .actions {{
      display: flex;
      gap: 0.6rem;
      flex-wrap: wrap;
      margin-top: 0.9rem;
    }}
    a {{
      display: inline-block;
      padding: 0.56rem 0.9rem;
      border-radius: 10px;
      text-decoration: none;
      font-weight: 700;
      border: 1px solid var(--line);
      color: var(--accent);
      background: #eff6ff;
    }}
  </style>
</head>
<body>
  <main class="card">
    <h1>{settings.app_name} backend</h1>
    <p>This domain serves API only.</p>
    <p>Open the web app and generator on GitHub Pages.</p>
    <div class="actions">
      <a href="{home_url}">Open web app</a>
      <a href="{generator_url}">Open generator</a>
    </div>
  </main>
</body>
</html>"""
