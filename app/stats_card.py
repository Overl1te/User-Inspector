# ruff: noqa: E501
"""SVG card rendering for user stats and top languages endpoints."""

from __future__ import annotations

from html import escape
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader

from app.i18n_store import get_translation_section
from app.theme_store import HEX_COLOR_RE, THEME_KEYS, get_theme_palette

APP_DIR = Path(__file__).resolve().parent
SVG_TEMPLATE_DIR = APP_DIR / "templates" / "svg"
SVG_TEMPLATE_ENV = Environment(
    loader=FileSystemLoader(str(SVG_TEMPLATE_DIR)),
    autoescape=False,
    trim_blocks=True,
    lstrip_blocks=True,
)


def build_user_stats_svg(
    payload: dict[str, Any],
    *,
    theme: str = "ocean",
    custom_theme: dict[str, str] | None = None,
    locale: str = "en",
    card_width: int = 760,
    hide: set[str] | None = None,
    title: str | None = None,
    animate: bool = False,
    animation: str = "all",
    duration_ms: int = 1400,
) -> str:
    """Render user profile stats card as SVG."""

    palette = _theme(theme, overrides=custom_theme)
    labels = _labels(locale)
    user = payload.get("user", {})
    if not isinstance(user, dict):
        user = {}
    hide_set = _normalize_flags(hide)
    anim_flags = _animation_flags(animate, animation)
    card_width = _clamp_int(card_width, 640, 1400)

    username = str(user.get("username", "unknown"))
    display_name = str(user.get("display_name") or username)
    title_text = _clip(title.strip(), 58) if title and title.strip() else display_name
    subtitle = f"@{username}"
    bio = _clip(str(user.get("bio") or labels["no_bio"]), 98)
    created_at = str(user.get("account_created_at") or labels["na"])
    created_short = created_at.split("T", 1)[0] if "T" in created_at else created_at

    stat_items = [
        ("followers", labels["followers"], _compact_int(user.get("followers", 0))),
        ("following", labels["following"], _compact_int(user.get("following", 0))),
        ("repos", labels["repos"], _compact_int(user.get("public_repos", 0))),
        ("gists", labels["gists"], _compact_int(user.get("public_gists", 0))),
        ("stars", labels["stars"], _compact_int(user.get("total_stars", 0))),
        ("forks", labels["forks"], _compact_int(user.get("total_forks", 0))),
    ]
    aliases = {"commits": "stars", "prs": "forks", "issues": "gists"}
    normalized_hide = {aliases.get(item, item) for item in hide_set}
    stat_items = [item for item in stat_items if item[0] not in normalized_hide]
    if not stat_items:
        stat_items = [("repos", labels["repos"], "0")]

    show_avatar = "avatar" not in hide_set
    show_bio = "bio" not in hide_set
    show_stack = "stack" not in hide_set
    show_footer = "footer" not in hide_set

    stack_langs = _top_languages(payload.get("languages"), limit=4) if show_stack else []
    stack_points = _language_percent_points(stack_langs) if stack_langs else []

    card_height = 316 if show_bio else 272
    if stack_langs:
        card_height += 26
    if not show_footer:
        card_height -= 34

    base_x = 24
    avatar_size = 68 if show_avatar else 0
    text_x = base_x + (avatar_size + 18 if show_avatar else 0)
    metrics_y = 124 if show_bio else 102

    metric_gap = 10
    metric_w = max(94, (card_width - base_x * 2 - metric_gap * (len(stat_items) - 1)) // len(stat_items))
    metric_svg: list[str] = []
    for idx, (_, label, value) in enumerate(stat_items):
        x = base_x + idx * (metric_w + metric_gap)
        delay = 120 + idx * 55
        cls = "cell animate-rise" if anim_flags["soft"] else "cell"
        metric_svg.append(
            f"""
    <g class="{cls}" style="--d:{delay}ms;">
      <rect x="{x}" y="{metrics_y}" width="{metric_w}" height="54" rx="12" fill="{palette["panel"]}" />
      <rect x="{x + 1}" y="{metrics_y}" width="{metric_w - 2}" height="4" rx="2" fill="{palette["accent_soft"]}" />
      <text x="{x + 12}" y="{metrics_y + 22}" class="meta">{escape(label)}</text>
      <text x="{x + 12}" y="{metrics_y + 44}" class="metric-value">{escape(value)}</text>
    </g>
"""
        )

    avatar_svg = ""
    if show_avatar:
        avatar_url = str(user.get("avatar_data_url") or user.get("avatar_url") or "")
        if avatar_url:
            avatar_svg = (
                f'<clipPath id="avatar-clip"><rect x="{base_x}" y="30" width="{avatar_size}" height="{avatar_size}" rx="16"/></clipPath>'
                f'<image x="{base_x}" y="30" width="{avatar_size}" height="{avatar_size}" href="{escape(avatar_url)}" clip-path="url(#avatar-clip)" />'
                f'<rect x="{base_x}" y="30" width="{avatar_size}" height="{avatar_size}" rx="16" fill="none" stroke="{palette["border"]}" />'
            )
        else:
            avatar_svg = (
                f'<rect x="{base_x}" y="30" width="{avatar_size}" height="{avatar_size}" rx="16" fill="{palette["panel"]}" />'
                f'<text x="{base_x + 24}" y="72" class="metric-value">?</text>'
            )

    bio_line = f'<text x="{text_x}" y="92" class="subtitle">{escape(bio)}</text>' if show_bio else ""
    stack_svg = ""
    if stack_langs:
        stack_label_y = metrics_y + 76
        chips_y = stack_label_y + 10
        chips = _language_chip_row(
            stack_langs,
            stack_points=stack_points,
            x=base_x,
            y=chips_y,
            max_width=card_width - base_x * 2,
            animated=anim_flags["soft"],
        )
        stack_svg = (
            f'<text x="{base_x}" y="{stack_label_y}" class="meta">{escape(labels["top_stack"])}</text>'
            f"{chips}"
        )

    footer_y = card_height - 32
    repos_scanned = _compact_int(user.get("repositories_scanned", 0))
    footer_line = (
        (
            f'<text x="{base_x}" y="{footer_y}" class="meta">{labels["member_since"]}: {escape(created_short)}</text>'
            f'<text x="{base_x}" y="{footer_y + 18}" class="meta">{labels["repositories_scanned"]}: {escape(repos_scanned)}</text>'
        )
        if show_footer
        else ""
    )

    style = _style_block(palette, anim_flags, duration_ms)
    return _render_svg_template(
        "user_card.xml",
        card_width=card_width,
        card_height=card_height,
        border=palette["border"],
        bg_start=palette["bg_start"],
        bg_end=palette["bg_end"],
        base_x=base_x,
        user_card_aria=labels["user_card_aria"],
        title_text=escape(title_text),
        subtitle=escape(subtitle),
        text_x=text_x,
        avatar_svg=avatar_svg,
        bio_line=bio_line,
        metric_svg="".join(metric_svg),
        stack_svg=stack_svg,
        footer_line=footer_line,
        style_block=style,
    )


def build_top_languages_svg(
    payload: dict[str, Any],
    *,
    theme: str = "ocean",
    custom_theme: dict[str, str] | None = None,
    locale: str = "en",
    card_width: int = 760,
    langs_count: int = 6,
    hide: set[str] | None = None,
    title: str | None = None,
    animate: bool = False,
    animation: str = "all",
    duration_ms: int = 1400,
) -> str:
    """Render top languages card as SVG."""

    palette = _theme(theme, overrides=custom_theme)
    labels = _labels(locale)
    hide_set = _normalize_flags(hide)
    anim_flags = _animation_flags(animate, animation)
    card_width = _clamp_int(card_width, 640, 1400)

    user = payload.get("user", {})
    if not isinstance(user, dict):
        user = {}
    username = str(user.get("username", "unknown"))
    default_title = f"{labels['top_languages']} - @{username}"
    title_text = _clip(title.strip(), 58) if title and title.strip() else default_title
    langs = _top_languages(payload.get("languages"), limit=max(1, langs_count))
    visible_rows = min(max(len(langs), 1), max(3, langs_count))

    show_footer = "footer" not in hide_set
    base_x = 28
    bars_y = 90
    bars_w = card_width - base_x * 2
    legend_y = bars_y + 42
    legend, legend_rows = _language_legend(
        langs,
        x=base_x,
        y=legend_y,
        color=palette["text"],
        max_width=bars_w,
        empty_label=labels["no_language_data"],
    )
    legend_block_height = max(1, legend_rows) * 20
    breakdown_title_y = legend_y + legend_block_height + 12
    breakdown_rows_y = breakdown_title_y + 18
    breakdown_height = visible_rows * 24
    card_height = breakdown_rows_y + breakdown_height + (44 if show_footer else 24)
    footer_line = (
        f'<text x="{base_x}" y="{card_height - 14}" class="meta">{labels["repositories_scanned"]}: {escape(_compact_int(user.get("repositories_scanned", 0)))}</text>'
        if show_footer
        else ""
    )

    bars = _language_bars(
        langs,
        x=base_x,
        y=bars_y,
        width=bars_w,
        height=14,
        animated=anim_flags["bars"],
    )
    breakdown_rows = _language_breakdown_rows(
        langs,
        x=base_x,
        y=breakdown_rows_y,
        width=bars_w,
        rows_limit=visible_rows,
        track_color=palette["track"],
        text_color=palette["text"],
        muted_color=palette["muted"],
        animated=anim_flags["bars"],
    )

    style = _style_block(palette, anim_flags, duration_ms)
    return _render_svg_template(
        "top_languages_card.xml",
        card_width=card_width,
        card_height=card_height,
        border=palette["border"],
        bg_start=palette["bg_start"],
        bg_end=palette["bg_end"],
        base_x=base_x,
        top_languages_card_aria=labels["top_languages_card_aria"],
        title_text=escape(title_text),
        subtitle=labels["top_languages_subtitle"],
        bars=bars,
        legend=legend,
        breakdown_label=labels["languages_breakdown"],
        breakdown_title_y=breakdown_title_y,
        breakdown_rows=breakdown_rows,
        footer_line=footer_line,
        style_block=style,
    )


def _style_block(palette: dict[str, str], anim_flags: dict[str, bool], duration_ms: int) -> str:
    duration_ms = _clamp_int(duration_ms, 350, 7000)
    rise_ms = int(duration_ms * 0.55)
    bar_ms = int(duration_ms * 0.72)
    animations = ""
    if anim_flags["soft"]:
        animations += f"""
    .animate-rise {{
      opacity: 0;
      transform: translateY(8px);
      animation: rise {rise_ms}ms cubic-bezier(0.22, 1, 0.36, 1) forwards;
      animation-delay: var(--d, 0ms);
    }}
"""
    if anim_flags["bars"]:
        animations += f"""
    .lang-seg {{
      transform-origin: left center;
      transform-box: fill-box;
      transform: scaleX(0.001);
      animation: grow {bar_ms}ms cubic-bezier(0.22, 1, 0.36, 1) forwards;
      animation-delay: var(--d, 0ms);
    }}
"""
    return f"""
  <style>
    .title {{
      fill: {palette["text"]};
      font-size: 24px;
      font-weight: 760;
      font-family: 'Sora', Arial, sans-serif;
      letter-spacing: -0.012em;
    }}
    .subtitle {{
      fill: {palette["muted"]};
      font-size: 12px;
      font-family: 'Sora', Arial, sans-serif;
      font-weight: 560;
    }}
    .meta {{
      fill: {palette["muted"]};
      font-size: 11.4px;
      font-family: 'Sora', Arial, sans-serif;
      font-weight: 560;
    }}
    .metric-value {{
      fill: {palette["text"]};
      font-size: 21px;
      font-family: 'Sora', Arial, sans-serif;
      font-weight: 780;
    }}
    .stack-chip {{
      fill: {palette["chip_bg"]};
      stroke: {palette["border"]};
      stroke-width: 0.6;
    }}
    .stack-chip-text {{
      fill: {palette["chip_text"]};
      font-size: 11.2px;
      font-family: 'Sora', Arial, sans-serif;
      font-weight: 640;
    }}
    .row-name {{
      fill: {palette["text"]};
      font-size: 12px;
      font-family: 'Sora', Arial, sans-serif;
      font-weight: 620;
    }}
    .row-pct {{
      fill: {palette["muted"]};
      font-size: 11px;
      font-family: 'Sora', Arial, sans-serif;
      font-weight: 620;
    }}
    {animations}
    @keyframes rise {{
      from {{ opacity: 0; transform: translateY(8px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes grow {{
      from {{ transform: scaleX(0.001); }}
      to {{ transform: scaleX(1); }}
    }}
  </style>
"""


def _animation_flags(animate: bool, animation: str) -> dict[str, bool]:
    if not animate:
        return {"soft": False, "bars": False}
    mode = (animation or "all").strip().lower()
    if mode in {"none", "off"}:
        return {"soft": False, "bars": False}
    if mode == "soft":
        return {"soft": True, "bars": False}
    if mode == "bars":
        return {"soft": False, "bars": True}
    return {"soft": True, "bars": True}


def _normalize_flags(value: set[str] | None) -> set[str]:
    if not value:
        return set()
    return {item.strip().lower() for item in value if item and item.strip()}


def _theme(name: str, overrides: dict[str, str] | None = None) -> dict[str, str]:
    palette = get_theme_palette(name)
    for key, value in _sanitize_theme_overrides(overrides).items():
        if key in palette:
            palette[key] = value
    return palette


def _sanitize_theme_overrides(overrides: dict[str, str] | None) -> dict[str, str]:
    if not overrides:
        return {}
    sanitized: dict[str, str] = {}
    for key in THEME_KEYS:
        raw = overrides.get(key)
        if not isinstance(raw, str):
            continue
        color = _normalize_hex_color(raw)
        if color:
            sanitized[key] = color
    return sanitized


def _normalize_hex_color(value: str) -> str | None:
    raw = value.strip()
    if not HEX_COLOR_RE.match(raw):
        return None
    if len(raw) == 4:
        raw = "#" + "".join(ch * 2 for ch in raw[1:])
    return raw.upper()


def _labels(locale: str) -> dict[str, str]:
    defaults = {
        "user_card_aria": "User stats card",
        "top_languages_card_aria": "Top languages card",
        "followers": "Followers",
        "following": "Following",
        "repos": "Repos",
        "gists": "Gists",
        "stars": "Stars",
        "forks": "Forks",
        "member_since": "Member since",
        "repositories_scanned": "Repositories scanned",
        "top_stack": "Top stack",
        "top_languages": "Top languages",
        "top_languages_subtitle": "Language usage across public repositories",
        "languages_breakdown": "Breakdown",
        "no_language_data": "No language data",
        "no_bio": "No bio",
        "na": "n/a",
    }
    stats_i18n = get_translation_section("stats_card")
    lang = "ru" if locale.lower() == "ru" else "en"
    raw = stats_i18n.get(lang)
    if not isinstance(raw, dict):
        return defaults
    translated = {key: value for key, value in raw.items() if isinstance(key, str) and isinstance(value, str)}
    merged = dict(defaults)
    merged.update(translated)
    return merged


def _clip(value: str, max_len: int) -> str:
    if len(value) <= max_len:
        return value
    return value[: max_len - 1].rstrip() + "..."


def _compact_int(value: object) -> str:
    number = _to_int(value)
    abs_number = abs(number)
    if abs_number >= 1_000_000:
        return f"{number / 1_000_000:.1f}M".replace(".0M", "M")
    if abs_number >= 1_000:
        return f"{number / 1_000:.1f}K".replace(".0K", "K")
    return str(number)


def _top_languages(raw: object, limit: int = 6) -> list[tuple[str, int]]:
    rows: list[tuple[str, int]] = []
    if isinstance(raw, dict):
        for key, value in raw.items():
            if not isinstance(key, str):
                continue
            amount = _to_int(value)
            if amount > 0:
                rows.append((key, amount))
    elif isinstance(raw, list):
        for item in raw:
            if not isinstance(item, dict):
                continue
            name = item.get("name")
            if not isinstance(name, str):
                continue
            amount = _to_int(item.get("bytes"))
            if amount > 0:
                rows.append((name, amount))
    rows.sort(key=lambda item: item[1], reverse=True)
    return rows[:limit]


def _language_bars(
    languages: list[tuple[str, int]],
    *,
    x: int,
    y: int,
    width: int,
    height: int,
    animated: bool,
) -> str:
    if not languages:
        return (
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="7" fill="#dbeafe" />'
            f'<rect x="{x}" y="{y}" width="{max(int(width * 0.28), 24)}" height="{height}" rx="7" fill="#0ea5e9" />'
        )
    total = sum(item[1] for item in languages)
    clip_id = f"lang-clip-{x}-{y}-{width}-{height}"
    chunks = [
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="7" fill="#dbeafe" />',
        f'<clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="{width}" height="{height}" rx="7" /></clipPath>',
        f'<g clip-path="url(#{clip_id})">',
    ]
    cursor = x
    for idx, (_, amount) in enumerate(languages):
        part_width = width - (cursor - x) if idx == len(languages) - 1 else max(int(width * (amount / max(total, 1))), 14)
        cls = "lang-seg" if animated else ""
        delay = 120 + idx * 85
        chunks.append(
            f'<rect x="{cursor}" y="{y}" width="{part_width}" height="{height}" fill="{_bar_color(idx)}" class="{cls}" style="--d:{delay}ms;" />'
        )
        cursor += part_width
    chunks.append("</g>")
    return "".join(chunks)


def _language_legend(
    languages: list[tuple[str, int]],
    *,
    x: int,
    y: int,
    color: str,
    max_width: int,
    empty_label: str = "No language data",
) -> tuple[str, int]:
    if not languages:
        return (
            f'<text x="{x}" y="{y}" fill="{color}" font-size="11" '
            f'font-family="\'Sora\',Arial,sans-serif">{escape(empty_label)}</text>',
            1,
        )
    percent_points = _language_percent_points(languages)
    parts: list[str] = []
    cursor_x = x
    cursor_y = y
    rows = 1
    line_gap = 16
    row_step = 20
    max_x = x + max_width
    for idx, (name, _) in enumerate(languages):
        percent_label = _format_percent_points(percent_points[idx] if idx < len(percent_points) else 0)
        label = f"{escape(name)} {percent_label}"
        item_width = min(214, max(108, len(name) * 7 + 48))
        if cursor_x > x and (cursor_x + item_width) > max_x:
            cursor_x = x
            cursor_y += row_step
            rows += 1
        dot_color = _bar_color(idx)
        dot_cx = cursor_x + 5
        parts.append(
            f'<circle cx="{dot_cx}" cy="{cursor_y - 4}" r="4.5" fill="{dot_color}" />'
            f'<text x="{cursor_x + 14}" y="{cursor_y}" fill="{color}" font-size="11" font-family="\'Sora\',Arial,sans-serif">{label}</text>'
        )
        cursor_x += item_width + line_gap
    return "".join(parts), rows


def _language_breakdown_rows(
    languages: list[tuple[str, int]],
    *,
    x: int,
    y: int,
    width: int,
    rows_limit: int,
    track_color: str,
    text_color: str,
    muted_color: str,
    animated: bool,
) -> str:
    if not languages:
        return (
            f'<text x="{x}" y="{y + 4}" fill="{muted_color}" font-size="11" '
            f'font-family="\'Sora\',Arial,sans-serif">No language data</text>'
        )
    langs = languages[: max(1, rows_limit)]
    percent_points = _language_percent_points(langs)
    total = sum(item[1] for item in langs)
    right_pad = 78
    bar_x = x + 174
    bar_w = max(100, width - 174 - right_pad)
    rows: list[str] = []
    for idx, (name, amount) in enumerate(langs):
        row_y = y + idx * 24
        pct_points = percent_points[idx] if idx < len(percent_points) else 0
        pct = _format_percent_points(pct_points)
        ratio = amount / total if total > 0 else 0
        fill_w = max(6, int(bar_w * ratio))
        bar_class = "lang-seg" if animated else ""
        delay = 180 + idx * 65
        rows.append(
            f'<text x="{x}" y="{row_y + 11}" class="row-name">{escape(_clip(name, 22))}</text>'
            f'<rect x="{bar_x}" y="{row_y + 2}" width="{bar_w}" height="8" rx="4" fill="{track_color}" />'
            f'<rect x="{bar_x}" y="{row_y + 2}" width="{fill_w}" height="8" rx="4" fill="{_bar_color(idx)}" class="{bar_class}" style="--d:{delay}ms;" />'
            f'<text x="{bar_x + bar_w + 8}" y="{row_y + 11}" class="row-pct">{pct}</text>'
        )
    return "".join(rows)


def _language_chip_row(
    languages: list[tuple[str, int]],
    *,
    stack_points: list[int],
    x: int,
    y: int,
    max_width: int,
    animated: bool,
) -> str:
    if not languages:
        return ""
    cursor = x
    end_x = x + max_width
    chunks: list[str] = []
    for idx, (name, _) in enumerate(languages):
        pct = _format_percent_points(stack_points[idx] if idx < len(stack_points) else 0)
        text = f"{name} {pct}"
        width = min(210, max(88, len(text) * 6 + 24))
        if cursor + width > end_x:
            break
        cls = "animate-rise" if animated else ""
        delay = 170 + idx * 60
        chunks.append(
            f'<g class="{cls}" style="--d:{delay}ms;">'
            f'<rect x="{cursor}" y="{y}" width="{width}" height="24" rx="12" class="stack-chip" />'
            f'<circle cx="{cursor + 11}" cy="{y + 12}" r="4" fill="{_bar_color(idx)}" />'
            f'<text x="{cursor + 20}" y="{y + 16}" class="stack-chip-text">{escape(text)}</text>'
            "</g>"
        )
        cursor += width + 8
    return "".join(chunks)


def _bar_color(index: int) -> str:
    palette = ["#0ea5e9", "#22c55e", "#f59e0b", "#a855f7", "#ec4899", "#6366f1", "#14b8a6"]
    return palette[index % len(palette)]


def _language_percent_points(languages: list[tuple[str, int]]) -> list[int]:
    total_amount = sum(max(0, amount) for _, amount in languages)
    if total_amount <= 0:
        return [0 for _ in languages]
    total_points = 1000
    raw_points = [max(0, amount) * total_points / total_amount for _, amount in languages]
    points = [int(value) for value in raw_points]
    for idx, (_, amount) in enumerate(languages):
        if amount > 0 and points[idx] == 0:
            points[idx] = 1
    current = sum(points)
    positive_indices = [idx for idx, (_, amount) in enumerate(languages) if amount > 0]
    if not positive_indices:
        return [0 for _ in languages]
    if current > total_points:
        overflow = current - total_points
        ordered = sorted(positive_indices, key=lambda idx: (points[idx], raw_points[idx]), reverse=True)
        for idx in ordered:
            if overflow <= 0:
                break
            reducible = max(points[idx] - 1, 0)
            if reducible <= 0:
                continue
            take = min(reducible, overflow)
            points[idx] -= take
            overflow -= take
    elif current < total_points:
        remaining = total_points - current
        ordered = sorted(
            positive_indices,
            key=lambda idx: (raw_points[idx] - points[idx], raw_points[idx]),
            reverse=True,
        )
        if ordered:
            for step in range(remaining):
                points[ordered[step % len(ordered)]] += 1
    return points


def _format_percent_points(points: int) -> str:
    safe_points = max(0, int(points))
    if safe_points % 10 == 0:
        return f"{safe_points // 10}%"
    return f"{safe_points / 10:.1f}%"


def _clamp_int(value: int, minimum: int, maximum: int) -> int:
    return max(minimum, min(maximum, value))


def _to_int(value: object) -> int:
    try:
        return int(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return 0


def _render_svg_template(template_name: str, **context: object) -> str:
    return SVG_TEMPLATE_ENV.get_template(template_name).render(**context)
