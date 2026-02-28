from app.main import _collect_custom_theme, _normalize_hex_color, _select_dict_fields, app


def test_normalize_hex_color_accepts_hashless_values() -> None:
    assert _normalize_hex_color("abc") == "#AABBCC"
    assert _normalize_hex_color("00ff11") == "#00FF11"
    assert _normalize_hex_color("#2a3b4c") == "#2A3B4C"
    assert _normalize_hex_color("not-color") is None


def test_collect_custom_theme_maps_compat_colors() -> None:
    theme = _collect_custom_theme(
        theme="ocean",
        hide_border=False,
        raw_values={},
        mapped_compat_colors={
            "bg_color": "0d1117",
            "title_color": "58a6ff",
            "text_color": "c9d1d9",
            "icon_color": "79c0ff",
        },
    )
    assert theme is not None
    assert theme["bg_start"] == "#0D1117"
    assert theme["bg_end"] == "#0D1117"
    assert theme["accent"] == "#58A6FF"
    assert theme["text"] == "#C9D1D9"
    assert theme["accent_2"] == "#79C0FF"


def test_select_dict_fields_returns_only_requested_keys() -> None:
    source = {"followers": 10, "following": 5, "total_stars": 22}
    assert _select_dict_fields(source, "followers,total_stars") == {"followers": 10, "total_stars": 22}


def test_stats_api_routes_allow_head() -> None:
    methods_by_path = {
        route.path: set(route.methods or set())
        for route in app.routes
        if getattr(route, "path", "").startswith("/api")
    }
    for path in (
        "/api",
        "/api/top-langs",
        "/api/stats/user/{username}.json",
        "/api/stats/user/{username}.svg",
        "/api/stats/top-langs/{username}.json",
        "/api/stats/top-langs/{username}.svg",
    ):
        assert "GET" in methods_by_path[path]
        assert "HEAD" in methods_by_path[path]
