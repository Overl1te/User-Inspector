import re

from app.stats_card import build_top_languages_svg, build_user_stats_svg


def _payload() -> dict[str, object]:
    return {
        "user": {
            "username": "octocat",
            "display_name": "The Octocat",
            "avatar_url": "https://github.com/images/error/octocat_happy.gif",
            "bio": "Just a test account for rendering.",
            "followers": 320,
            "following": 14,
            "public_repos": 28,
            "public_gists": 6,
            "total_stars": 1420,
            "total_forks": 310,
            "repositories_scanned": 26,
            "account_created_at": "2020-01-01T00:00:00+00:00",
        },
        "languages": [
            {"name": "Python", "bytes": 6000, "percent": 60.0},
            {"name": "TypeScript", "bytes": 3000, "percent": 30.0},
            {"name": "Shell", "bytes": 1000, "percent": 10.0},
        ],
    }


def test_build_user_stats_svg_contains_core_fields() -> None:
    svg = build_user_stats_svg(_payload(), theme="ocean")
    assert "The Octocat" in svg
    assert "@octocat" in svg
    assert "Followers" in svg


def test_build_user_stats_svg_hides_metrics() -> None:
    svg = build_user_stats_svg(_payload(), hide={"stars", "forks", "footer"}, title="Custom")
    assert "Custom" in svg
    assert "Stars" not in svg
    assert "Forks" not in svg
    assert "Member since" not in svg


def test_build_top_languages_svg_contains_language_legend() -> None:
    svg = build_top_languages_svg(_payload(), theme="light", langs_count=3)
    assert "Python" in svg
    assert "TypeScript" in svg
    assert "Shell" in svg


def test_build_top_languages_svg_formats_tiny_share_without_zero_percent() -> None:
    payload = _payload()
    payload["languages"] = [
        {"name": "Dart", "bytes": 999},
        {"name": "Kotlin", "bytes": 1},
    ]
    svg = build_top_languages_svg(payload, theme="ocean", langs_count=2)
    assert "Kotlin 0%" not in svg
    assert "Kotlin 0.1%" in svg
    assert "Dart 99.9%" in svg


def test_top_languages_svg_uses_bar_animation_class_when_enabled() -> None:
    svg = build_top_languages_svg(_payload(), animate=True, animation="bars")
    assert "lang-seg" in svg
    assert "animation: grow" in svg
    assert re.search(r'class="lang-seg"[^>]*\\srx=', svg) is None


def test_build_top_languages_svg_respects_requested_rows_limit() -> None:
    payload = _payload()
    payload["languages"] = [{"name": f"Lang{i}", "bytes": 1000 - i} for i in range(1, 13)]
    svg = build_top_languages_svg(payload, theme="ocean", langs_count=10)
    assert "Lang10" in svg
    assert "Lang11" not in svg


def test_top_languages_legend_wraps_when_many_items() -> None:
    payload = _payload()
    payload["languages"] = [{"name": f"Language{i}", "bytes": 1000 - i} for i in range(1, 7)]
    svg = build_top_languages_svg(payload, theme="ocean", card_width=640, langs_count=6)
    y_positions = set()
    for i in range(1, 7):
        match = re.search(rf'<text x="[^"]+" y="([^"]+)"[^>]*>Language{i} [^<]+</text>', svg)
        assert match is not None
        y_positions.add(match.group(1))
    assert len(y_positions) >= 2


def test_custom_theme_overrides_are_applied() -> None:
    svg = build_user_stats_svg(
        _payload(),
        theme="custom",
        custom_theme={"panel": "#123abc", "text": "#222244"},
    )
    assert "#123ABC" in svg
    assert "#222244" in svg
