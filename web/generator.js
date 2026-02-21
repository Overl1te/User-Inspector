const MSG = {
  en: {
    pageTitle: "User Inspector - Generator",
    kicker: "EMBEDDABLE STATS",
    heading: "User stats generator",
    subtitle: "Build user card or top languages card URLs, preview, and copy Markdown.",
    back: "Back to homepage",
    config: "Configuration",
    importLabel: "Import by username / API URL / Markdown",
    importPlaceholder: "octocat or ![Card](https://.../api?...)",
    importButton: "Import",
    usernameLabel: "GitHub username",
    kindLabel: "Card type",
    kindUser: "User stats",
    kindTopLangs: "Top languages",
    formatLabel: "Format",
    themeLabel: "Theme",
    randomTheme: "Random theme",
    customPalette: "Custom palette",
    customHint: "Pick colors manually. Values are appended to SVG URL as query params.",
    presetLabel: "Palette preset",
    presetOcean: "Ocean Breeze",
    presetEmber: "Ember",
    presetNeon: "Neon Pulse",
    presetPaper: "Paper",
    presetForest: "Forest Ink",
    applyPreset: "Apply preset",
    randomize: "Randomize",
    resetPalette: "Reset palette",
    colorBgStart: "BG start",
    colorBgEnd: "BG end",
    colorBorder: "Border",
    colorPanel: "Panel",
    colorOverlay: "Overlay",
    colorChipBg: "Chip background",
    colorChipText: "Chip text",
    colorText: "Text",
    colorMuted: "Muted text",
    colorAccent: "Accent",
    colorAccent2: "Accent 2",
    colorAccentSoft: "Soft accent",
    colorTrack: "Track",
    colorPass: "PASS color",
    colorWarn: "WARN color",
    colorFail: "FAIL color",
    localeLabel: "Locale",
    titleLabel: "Custom title",
    titlePlaceholder: "Optional title",
    fieldsLabel: "Fields",
    enableAll: "Enable all",
    disableAll: "Disable all",
    hideAvatar: "Avatar",
    hideBio: "Bio",
    hideFollowers: "Followers",
    hideFollowing: "Following",
    hideRepos: "Repos",
    hideGists: "Gists",
    hideStars: "Stars",
    hideForks: "Forks",
    hideFooter: "Footer",
    showBorder: "Show border",
    widthLabel: "Card width",
    langsLabel: "Languages count",
    animateLabel: "Enable animation",
    animationLabel: "Animation mode",
    durationLabel: "Animation duration (ms)",
    cacheLabel: "Cache seconds",
    excludeLabel: "Exclude repos",
    excludePlaceholder: "repo1,repo2",
    includeForks: "Include forks",
    includeArchived: "Include archived",
    previewTitle: "Preview",
    copyUrl: "Copy URL",
    copyMd: "Copy Markdown",
    openUrl: "Open URL",
    urlLabel: "Generated URL",
    mdLabel: "Markdown embed",
    invalidImport: "Enter username, API URL, or Markdown embed.",
    invalidUsername: "Enter a valid GitHub username.",
    failedJson: "Failed to load JSON.",
    allEnabled: "All enabled",
    allDisabled: "All disabled",
    offPrefix: "Disabled",
    apiMissing: "API base is not configured. Set API_BASE in web/config.js.",
    copied: "Copied",
  },
  ru: {
    pageTitle: "User Inspector - Генератор",
    kicker: "ВСТРАИВАЕМАЯ СТАТИСТИКА",
    heading: "Генератор карточек пользователя",
    subtitle: "Собирайте URL карточек пользователя и топа языков, смотрите превью и копируйте Markdown.",
    back: "Назад на главную",
    config: "Конфигурация",
    importLabel: "Импорт из username / API URL / Markdown",
    importPlaceholder: "octocat или ![Card](https://.../api?...)",
    importButton: "Импорт",
    usernameLabel: "GitHub username",
    kindLabel: "Тип карточки",
    kindUser: "Статистика пользователя",
    kindTopLangs: "Топ языков",
    formatLabel: "Формат",
    themeLabel: "Тема",
    randomTheme: "Случайная тема",
    customPalette: "Кастомная палитра",
    customHint: "Выберите цвета вручную. Значения добавляются в SVG URL как query-параметры.",
    presetLabel: "Пресет палитры",
    presetOcean: "Морской бриз",
    presetEmber: "Угли",
    presetNeon: "Неон",
    presetPaper: "Бумага",
    presetForest: "Лесные чернила",
    applyPreset: "Применить пресет",
    randomize: "Случайно",
    resetPalette: "Сброс палитры",
    colorBgStart: "Начало фона",
    colorBgEnd: "Конец фона",
    colorBorder: "Граница",
    colorPanel: "Панель",
    colorOverlay: "Подложка",
    colorChipBg: "Фон чипов",
    colorChipText: "Текст чипов",
    colorText: "Текст",
    colorMuted: "Вторичный текст",
    colorAccent: "Акцент",
    colorAccent2: "Акцент 2",
    colorAccentSoft: "Мягкий акцент",
    colorTrack: "Трек",
    colorPass: "Цвет PASS",
    colorWarn: "Цвет WARN",
    colorFail: "Цвет FAIL",
    localeLabel: "Язык",
    titleLabel: "Свой заголовок",
    titlePlaceholder: "Необязательный заголовок",
    fieldsLabel: "Поля",
    enableAll: "Включить все",
    disableAll: "Выключить все",
    hideAvatar: "Аватар",
    hideBio: "Био",
    hideFollowers: "Подписчики",
    hideFollowing: "Подписки",
    hideRepos: "Репозитории",
    hideGists: "Гисты",
    hideStars: "Звезды",
    hideForks: "Форки",
    hideFooter: "Футер",
    showBorder: "Показывать рамку",
    widthLabel: "Ширина карточки",
    langsLabel: "Количество языков",
    animateLabel: "Включить анимацию",
    animationLabel: "Режим анимации",
    durationLabel: "Длительность анимации (мс)",
    cacheLabel: "Кэш (сек)",
    excludeLabel: "Исключить репозитории",
    excludePlaceholder: "repo1,repo2",
    includeForks: "Учитывать форки",
    includeArchived: "Учитывать архивные",
    previewTitle: "Превью",
    copyUrl: "Копировать URL",
    copyMd: "Копировать Markdown",
    openUrl: "Открыть URL",
    urlLabel: "Сгенерированный URL",
    mdLabel: "Markdown для встраивания",
    invalidImport: "Введите username, API URL или Markdown-вставку.",
    invalidUsername: "Введите корректный GitHub username.",
    failedJson: "Не удалось загрузить JSON.",
    allEnabled: "Все включено",
    allDisabled: "Все выключено",
    offPrefix: "Выключено",
    apiMissing: "API не настроен. Укажите API_BASE в web/config.js.",
    copied: "Скопировано",
  },
};

const THEME_IDS = [
  "ocean",
  "light",
  "midnight",
  "sunset",
  "forest",
  "graphite",
  "nord",
  "rose",
  "amber",
  "lavender",
  "mint",
  "slate",
  "mono",
  "aurora",
  "sand",
  "matrix",
  "volcano",
  "arctic",
  "noir",
  "sakura",
  "custom",
];

const THEME_LABELS = {
  ocean: "Ocean",
  light: "Light",
  midnight: "Midnight",
  sunset: "Sunset",
  forest: "Forest",
  graphite: "Graphite",
  nord: "Nord",
  rose: "Rose",
  amber: "Amber",
  lavender: "Lavender",
  mint: "Mint",
  slate: "Slate",
  mono: "Mono",
  aurora: "Aurora",
  sand: "Sand",
  matrix: "Matrix",
  volcano: "Volcano",
  arctic: "Arctic",
  noir: "Noir",
  sakura: "Sakura",
  custom: "Custom",
};

const THEME_LABELS_RU = {
  ocean: "Океан",
  light: "Светлая",
  midnight: "Ночная",
  sunset: "Закат",
  forest: "Лес",
  graphite: "Графит",
  nord: "Норд",
  rose: "Роза",
  amber: "Янтарь",
  lavender: "Лаванда",
  mint: "Мята",
  slate: "Сланец",
  mono: "Моно",
  aurora: "Аврора",
  sand: "Песок",
  matrix: "Матрица",
  volcano: "Вулкан",
  arctic: "Арктика",
  noir: "Нуар",
  sakura: "Сакура",
  custom: "Кастомная",
};

const PRESETS = {
  ocean: {
    bg_start: "#F8FBFF",
    bg_end: "#EEF5FF",
    border: "#A8CBFF",
    panel: "#FFFFFF",
    overlay: "#EDF4FF",
    chip_bg: "#E7F0FF",
    chip_text: "#2D4E83",
    text: "#14284B",
    muted: "#3F6191",
    accent: "#16A4E0",
    accent_2: "#1AB9A2",
    accent_soft: "#B8DBFF",
    track: "#D3E3FB",
    pass: "#0F7F39",
    warn: "#B55A0C",
    fail: "#BE1D2D",
  },
  ember: {
    bg_start: "#2E120C",
    bg_end: "#431A12",
    border: "#8C3E2A",
    panel: "#35160F",
    overlay: "#2C130D",
    chip_bg: "#4C2117",
    chip_text: "#FFD6B7",
    text: "#FFEDE1",
    muted: "#E5B79A",
    accent: "#FF6A3D",
    accent_2: "#FFB347",
    accent_soft: "#6B2A1D",
    track: "#6A2F22",
    pass: "#58D68D",
    warn: "#FFC14A",
    fail: "#FF6E6E",
  },
  neon: {
    bg_start: "#090B1B",
    bg_end: "#140F2B",
    border: "#3D2E73",
    panel: "#130F28",
    overlay: "#1B1537",
    chip_bg: "#231B47",
    chip_text: "#CFFBFF",
    text: "#F4F6FF",
    muted: "#B5B9E0",
    accent: "#28F0E2",
    accent_2: "#FF4FD8",
    accent_soft: "#2E2A60",
    track: "#37346B",
    pass: "#55F08A",
    warn: "#FFD65A",
    fail: "#FF6B9A",
  },
  paper: {
    bg_start: "#FFFDF8",
    bg_end: "#F4EFE2",
    border: "#D8CCB1",
    panel: "#FFF9EE",
    overlay: "#F2EBDC",
    chip_bg: "#EADFC8",
    chip_text: "#5A4631",
    text: "#2F2518",
    muted: "#6F5D49",
    accent: "#8B5E34",
    accent_2: "#B08952",
    accent_soft: "#D8C3A3",
    track: "#D9CFBC",
    pass: "#2E7D32",
    warn: "#B26A00",
    fail: "#B64033",
  },
  forest: {
    bg_start: "#0F2018",
    bg_end: "#183129",
    border: "#2D5E4F",
    panel: "#153027",
    overlay: "#11251D",
    chip_bg: "#1E4236",
    chip_text: "#CFEFDF",
    text: "#EDFDF4",
    muted: "#A4C7B8",
    accent: "#3ECF8E",
    accent_2: "#80E3C1",
    accent_soft: "#255145",
    track: "#2C5044",
    pass: "#54D98C",
    warn: "#E3B84F",
    fail: "#F07F7F",
  },
};

const THEME_KEYS = [
  "bg_start",
  "bg_end",
  "border",
  "panel",
  "overlay",
  "chip_bg",
  "chip_text",
  "text",
  "muted",
  "accent",
  "accent_2",
  "accent_soft",
  "track",
  "pass",
  "warn",
  "fail",
];

const HEX_RE = /^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$/;
const USER_RE = /^[a-z\d](?:[a-z\d-]{0,37}[a-z\d])?$/i;

let lang = "en";
let defaultPalette = null;

function t(key) {
  return (MSG[lang] && MSG[lang][key]) || MSG.en[key] || key;
}

function normalizeBase(raw) {
  const value = String(raw || "").trim();
  return value ? value.replace(/\/+$/, "") : "";
}

function getApiBase() {
  const query = normalizeBase(new URLSearchParams(window.location.search).get("api_base"));
  if (query) return query;
  const host = String(window.location.hostname || "").toLowerCase();
  if (["localhost", "127.0.0.1", "::1"].includes(host)) return normalizeBase(window.location.origin);
  const cfg = window.USER_INSPECTOR_CONFIG || {};
  const fromCfg = normalizeBase(cfg.API_BASE);
  if (fromCfg) return fromCfg;
  if (!host.endsWith(".github.io")) return normalizeBase(window.location.origin);
  return "";
}

const API_BASE = getApiBase();

function parseLang() {
  const query = new URLSearchParams(window.location.search).get("lang");
  if (query === "ru" || query === "en") return query;
  const attr = (document.body.dataset.lang || "").toLowerCase();
  return attr === "ru" ? "ru" : "en";
}

function normalizeUsername(value) {
  const raw = String(value || "").trim();
  if (!raw) return "";
  let username = raw.replace(/^@+/, "");
  if (/^https?:\/\//i.test(username)) {
    try {
      const url = new URL(username);
      if (/^github\.com$/i.test(url.hostname.replace(/^www\./i, ""))) {
        username = url.pathname.replace(/^\/+/, "").split("/")[0] || "";
      }
    } catch {
      // keep as-is
    }
  }
  return username.normalize("NFKC").replace(/[\u200B-\u200D\uFEFF]/g, "").trim();
}

function validUsername(value) {
  return USER_RE.test(normalizeUsername(value));
}

function clamp(value, min, max, fallback) {
  const n = Number(value);
  if (!Number.isFinite(n)) return fallback;
  return Math.max(min, Math.min(max, n));
}

function boolVal(value, fallback = false) {
  if (value == null) return fallback;
  const v = String(value).trim().toLowerCase();
  if (["1", "true", "yes", "on"].includes(v)) return true;
  if (["0", "false", "no", "off"].includes(v)) return false;
  return fallback;
}

function hex(value) {
  const raw = String(value || "").trim();
  if (!HEX_RE.test(raw)) return null;
  if (raw.length === 4) return `#${raw[1]}${raw[1]}${raw[2]}${raw[2]}${raw[3]}${raw[3]}`.toUpperCase();
  return raw.toUpperCase();
}

function debounce(fn, delay) {
  let timer = null;
  return (...args) => {
    if (timer) window.clearTimeout(timer);
    timer = window.setTimeout(() => fn(...args), delay);
  };
}

function populateThemes() {
  const node = document.getElementById("gen-theme");
  if (!node) return;
  const selected = String(node.value || "ocean");
  const labels = lang === "ru" ? THEME_LABELS_RU : THEME_LABELS;
  node.innerHTML = "";
  THEME_IDS.forEach((id) => {
    const opt = document.createElement("option");
    opt.value = id;
    opt.textContent = labels[id] || id;
    node.appendChild(opt);
  });
  node.value = THEME_IDS.includes(selected) ? selected : "ocean";
}

function applyLangUi() {
  document.documentElement.lang = lang;
  document.body.dataset.lang = lang;
  document.title = t("pageTitle");
  const setText = (id, key) => {
    const node = document.getElementById(id);
    if (node) node.textContent = t(key);
  };
  setText("gen-kicker", "kicker");
  setText("gen-title-heading", "heading");
  setText("gen-subtitle", "subtitle");
  setText("gen-config-title", "config");
  setText("gen-import-label", "importLabel");
  setText("gen-import-btn", "importButton");
  setText("gen-username-label", "usernameLabel");
  setText("gen-kind-label", "kindLabel");
  setText("gen-format-label", "formatLabel");
  setText("gen-theme-label", "themeLabel");
  setText("gen-theme-random", "randomTheme");
  setText("gen-custom-theme-title", "customPalette");
  setText("gen-custom-theme-hint", "customHint");
  setText("gen-theme-preset-label", "presetLabel");
  setText("gen-apply-preset", "applyPreset");
  setText("gen-randomize-palette", "randomize");
  setText("gen-reset-palette", "resetPalette");
  setText("gen-color-label-bg_start", "colorBgStart");
  setText("gen-color-label-bg_end", "colorBgEnd");
  setText("gen-color-label-border", "colorBorder");
  setText("gen-color-label-panel", "colorPanel");
  setText("gen-color-label-overlay", "colorOverlay");
  setText("gen-color-label-chip_bg", "colorChipBg");
  setText("gen-color-label-chip_text", "colorChipText");
  setText("gen-color-label-text", "colorText");
  setText("gen-color-label-muted", "colorMuted");
  setText("gen-color-label-accent", "colorAccent");
  setText("gen-color-label-accent_2", "colorAccent2");
  setText("gen-color-label-accent_soft", "colorAccentSoft");
  setText("gen-color-label-track", "colorTrack");
  setText("gen-color-label-pass", "colorPass");
  setText("gen-color-label-warn", "colorWarn");
  setText("gen-color-label-fail", "colorFail");
  setText("gen-locale-label", "localeLabel");
  setText("gen-title-label", "titleLabel");
  setText("gen-hide-label", "fieldsLabel");
  setText("gen-hide-select-all", "enableAll");
  setText("gen-hide-clear", "disableAll");
  setText("gen-hide-avatar", "hideAvatar");
  setText("gen-hide-bio", "hideBio");
  setText("gen-hide-followers", "hideFollowers");
  setText("gen-hide-following", "hideFollowing");
  setText("gen-hide-repos", "hideRepos");
  setText("gen-hide-gists", "hideGists");
  setText("gen-hide-stars", "hideStars");
  setText("gen-hide-forks", "hideForks");
  setText("gen-hide-footer", "hideFooter");
  setText("gen-show-border-label", "showBorder");
  setText("gen-width-label", "widthLabel");
  setText("gen-langs-label", "langsLabel");
  setText("gen-animate-label", "animateLabel");
  setText("gen-animation-label", "animationLabel");
  setText("gen-duration-label", "durationLabel");
  setText("gen-cache-label", "cacheLabel");
  setText("gen-exclude-label", "excludeLabel");
  setText("gen-include-forks-label", "includeForks");
  setText("gen-include-archived-label", "includeArchived");
  setText("gen-preview-title", "previewTitle");
  setText("gen-copy-url", "copyUrl");
  setText("gen-copy-md", "copyMd");
  setText("gen-open-url", "openUrl");
  setText("gen-url-label", "urlLabel");
  setText("gen-md-label", "mdLabel");
  const back = document.getElementById("gen-back");
  if (back) {
    back.textContent = t("back");
    back.href = `./index.html?lang=${encodeURIComponent(lang)}`;
  }
  const importInput = document.getElementById("gen-import-input");
  if (importInput) importInput.placeholder = t("importPlaceholder");
  const titleInput = document.getElementById("gen-title");
  if (titleInput) titleInput.placeholder = t("titlePlaceholder");
  const excludeInput = document.getElementById("gen-exclude-repos");
  if (excludeInput) excludeInput.placeholder = t("excludePlaceholder");
  const kindNode = document.getElementById("gen-kind");
  if (kindNode) {
    const optUser = kindNode.querySelector('option[value="user"]');
    const optLangs = kindNode.querySelector('option[value="top-langs"]');
    if (optUser) optUser.textContent = t("kindUser");
    if (optLangs) optLangs.textContent = t("kindTopLangs");
  }
  const preset = document.getElementById("gen-theme-preset");
  if (preset) {
    const labels = {
      ocean: t("presetOcean"),
      ember: t("presetEmber"),
      neon: t("presetNeon"),
      paper: t("presetPaper"),
      forest: t("presetForest"),
    };
    Array.from(preset.options).forEach((o) => {
      o.textContent = labels[o.value] || o.value;
    });
  }
  const switcher = document.getElementById("gen-lang-switch");
  if (switcher) {
    switcher.classList.toggle("lang-en", lang === "en");
    switcher.classList.toggle("lang-ru", lang === "ru");
    switcher.querySelectorAll("[data-lang]").forEach((link) => {
      link.classList.toggle("active", link.dataset.lang === lang);
    });
  }
  populateThemes();
}

function importSource(value) {
  const input = String(value || "").trim();
  if (!input) return "";
  const md1 = input.match(/!\[[^\]]*]\(\s*<([^>]+)>\s*\)/);
  if (md1 && md1[1]) return md1[1].trim();
  const md2 = input.match(/!\[[^\]]*]\(\s*([^\s)]+)(?:\s+["'][^"']*["'])?\s*\)/);
  if (md2 && md2[1]) return md2[1].trim();
  return input.replace(/^<|>$/g, "").trim();
}

function parseApiImport(value) {
  const input = importSource(value);
  if (!input) return null;
  let url = null;
  try {
    url = new URL(input, window.location.origin);
  } catch {
    return null;
  }

  const params = url.searchParams;
  const result = {
    username: "",
    kind: "user",
    format: "svg",
    theme: params.get("theme"),
    locale: params.get("locale"),
    title: params.get("custom_title") || params.get("title"),
    hide: params.get("hide"),
    width: params.get("card_width"),
    langs: params.get("langs_count"),
    animate: params.get("animate"),
    animation: params.get("animation"),
    duration: params.get("duration"),
    hideBorder: params.get("hide_border"),
    cache: params.get("cache_seconds"),
    exclude: params.get("exclude_repo"),
    includeForks: params.get("include_forks"),
    includeArchived: params.get("include_archived"),
    colors: {},
  };

  const path = String(url.pathname || "").toLowerCase();
  if (path === "/api") {
    result.username = normalizeUsername(params.get("username") || params.get("user") || params.get("login") || "");
    result.kind = String(params.get("kind") || "user").toLowerCase() === "top-langs" ? "top-langs" : "user";
    result.format = String(params.get("format") || "svg").toLowerCase() === "json" ? "json" : "svg";
  } else if (path === "/api/top-langs") {
    result.username = normalizeUsername(params.get("username") || params.get("user") || params.get("login") || "");
    result.kind = "top-langs";
    result.format = String(params.get("format") || "svg").toLowerCase() === "json" ? "json" : "svg";
  } else {
    const mUser = path.match(/^\/api\/stats\/user\/([^/.]+)\.(svg|json)$/);
    const mLangs = path.match(/^\/api\/stats\/top-langs\/([^/.]+)\.(svg|json)$/);
    if (mUser) {
      result.username = normalizeUsername(decodeURIComponent(mUser[1]));
      result.kind = "user";
      result.format = mUser[2];
    } else if (mLangs) {
      result.username = normalizeUsername(decodeURIComponent(mLangs[1]));
      result.kind = "top-langs";
      result.format = mLangs[2];
    } else {
      return null;
    }
  }

  THEME_KEYS.forEach((key) => {
    const color = hex(params.get(key) || "");
    if (color) result.colors[key] = color;
  });
  if (!result.theme && Object.keys(result.colors).length) result.theme = "custom";
  if (!validUsername(result.username)) return null;
  return result;
}

function parseImport(value) {
  const parsedApi = parseApiImport(value);
  if (parsedApi) return parsedApi;
  const input = importSource(value);
  if (!input) return null;
  const username = normalizeUsername(input);
  if (validUsername(username)) return { username };
  const gh = input.match(/^https?:\/\/github\.com\/([^/\s?#]+)(?:[/?#].*)?$/i);
  if (gh) {
    const u = normalizeUsername(gh[1]);
    if (validUsername(u)) return { username: u };
  }
  return null;
}

function paletteFromInputs() {
  const out = {};
  THEME_KEYS.forEach((key) => {
    const node = document.getElementById(`gen-color-${key}`);
    const value = hex(node?.value || "");
    if (value) out[key] = value;
  });
  return out;
}

function applyPalette(palette) {
  THEME_KEYS.forEach((key) => {
    const node = document.getElementById(`gen-color-${key}`);
    const value = hex(palette?.[key] || "");
    if (node && value) node.value = value;
  });
}

function captureDefaultPalette() {
  if (!defaultPalette) defaultPalette = paletteFromInputs();
}

function randomHex() {
  return `#${Math.floor(Math.random() * 0xffffff).toString(16).padStart(6, "0").toUpperCase()}`;
}

function randomPalette() {
  const out = {};
  THEME_KEYS.forEach((key) => {
    out[key] = randomHex();
  });
  return out;
}

function randomizeColorKey(key) {
  const node = document.getElementById(`gen-color-${key}`);
  if (!node) return;
  node.value = randomHex();
}

function syncHideField() {
  const hidden = document.getElementById("gen-hide");
  const summary = document.getElementById("gen-hide-summary-text");
  if (!hidden) return;
  const active = Array.from(document.querySelectorAll(".gen-hide-option:not(:disabled)"));
  const disabledFlags = active
    .filter((n) => !n.checked)
    .map((n) => String(n.value || "").trim())
    .filter(Boolean);
  hidden.value = disabledFlags.join(",");
  if (!summary) return;
  if (!active.length || !disabledFlags.length) {
    summary.textContent = t("allEnabled");
    return;
  }
  if (disabledFlags.length === active.length) {
    summary.textContent = t("allDisabled");
    return;
  }
  summary.textContent = `${t("offPrefix")}: ${disabledFlags.join(", ")}`;
}

function applyHideFlags(raw) {
  const tokens = new Set(
    String(raw || "")
      .split(",")
      .map((v) => v.trim().toLowerCase())
      .filter(Boolean)
  );
  document.querySelectorAll(".gen-hide-option").forEach((node) => {
    node.checked = !tokens.has(String(node.value || "").trim().toLowerCase());
  });
  syncHideField();
}

function syncHideOptions() {
  const kind = document.getElementById("gen-kind")?.value || "user";
  const isSvg = (document.getElementById("gen-format")?.value || "svg") === "svg";
  document.querySelectorAll(".gen-hide-option").forEach((node) => {
    const kinds = String(node.dataset.kinds || "user,top-langs")
      .split(",")
      .map((v) => v.trim())
      .filter(Boolean);
    const enabled = isSvg && kinds.includes(kind);
    node.disabled = !enabled;
    node.closest(".multi-select-option")?.classList.toggle("is-disabled", !enabled);
  });
  const panel = document.getElementById("gen-hide-panel");
  if (panel) {
    panel.classList.toggle("is-disabled", !isSvg);
    if (!isSvg) panel.removeAttribute("open");
  }
  syncHideField();
}

function syncCustomTheme() {
  const isSvg = (document.getElementById("gen-format")?.value || "svg") === "svg";
  const isCustom = (document.getElementById("gen-theme")?.value || "ocean") === "custom";
  const show = isSvg && isCustom;
  const panel = document.getElementById("gen-custom-theme-panel");
  if (panel) panel.classList.toggle("hidden", !show);
  THEME_KEYS.forEach((key) => {
    const node = document.getElementById(`gen-color-${key}`);
    if (node) node.disabled = !show;
  });
  document.querySelectorAll(".gen-color-random").forEach((node) => {
    node.disabled = !show;
    node.classList.toggle("is-disabled", !show);
  });
  ["gen-theme-preset", "gen-apply-preset", "gen-randomize-palette", "gen-reset-palette"].forEach((id) => {
    const node = document.getElementById(id);
    if (!node) return;
    node.disabled = !show;
    node.classList.toggle("is-disabled", !show);
  });
}

function syncAnimationFields() {
  const isSvg = (document.getElementById("gen-format")?.value || "svg") === "svg";
  const animate = Boolean(document.getElementById("gen-animate")?.checked);
  const enabled = isSvg && animate;
  ["gen-animation", "gen-duration"].forEach((id) => {
    const node = document.getElementById(id);
    if (!node) return;
    node.disabled = !enabled;
    node.classList.toggle("is-disabled", !enabled);
  });
}

function syncVisibility() {
  const kind = document.getElementById("gen-kind")?.value || "user";
  const isSvg = (document.getElementById("gen-format")?.value || "svg") === "svg";
  const isTopLangs = kind === "top-langs";

  const langs = document.getElementById("gen-langs-group");
  if (langs) langs.classList.toggle("hidden", !isTopLangs);

  [
    "gen-theme",
    "gen-theme-random",
    "gen-locale",
    "gen-title",
    "gen-hide-panel",
    "gen-hide-select-all",
    "gen-hide-clear",
    "gen-show-border",
    "gen-width",
    "gen-animate",
    "gen-animation",
    "gen-duration",
    "gen-cache-seconds",
  ].forEach((id) => {
    const node = document.getElementById(id);
    if (!node) return;
    node.disabled = !isSvg;
    node.classList.toggle("is-disabled", !isSvg);
  });

  syncHideOptions();
  syncCustomTheme();
  syncAnimationFields();
}

function applyImport(parsed) {
  const username = document.getElementById("gen-username");
  const kind = document.getElementById("gen-kind");
  const format = document.getElementById("gen-format");
  const theme = document.getElementById("gen-theme");
  const locale = document.getElementById("gen-locale");
  const title = document.getElementById("gen-title");
  const showBorder = document.getElementById("gen-show-border");
  const width = document.getElementById("gen-width");
  const langs = document.getElementById("gen-langs");
  const animate = document.getElementById("gen-animate");
  const animation = document.getElementById("gen-animation");
  const duration = document.getElementById("gen-duration");
  const cache = document.getElementById("gen-cache-seconds");
  const exclude = document.getElementById("gen-exclude-repos");
  const forks = document.getElementById("gen-include-forks");
  const archived = document.getElementById("gen-include-archived");

  if (username && parsed.username) username.value = normalizeUsername(parsed.username);
  if (kind && parsed.kind) kind.value = parsed.kind === "top-langs" ? "top-langs" : "user";
  if (format && parsed.format) format.value = parsed.format === "json" ? "json" : "svg";
  syncVisibility();

  if (theme && parsed.theme && THEME_IDS.includes(String(parsed.theme).toLowerCase())) {
    theme.value = String(parsed.theme).toLowerCase();
  }
  if (locale && parsed.locale) {
    const v = String(parsed.locale).toLowerCase();
    if (v === "en" || v === "ru") locale.value = v;
  }
  if (title) title.value = parsed.title || "";
  if (showBorder) showBorder.checked = !boolVal(parsed.hideBorder, false);
  if (width && parsed.width != null) width.value = String(clamp(parsed.width, 640, 1400, 760));
  if (langs && parsed.langs != null) langs.value = String(clamp(parsed.langs, 1, 30, 6));
  if (animate && parsed.animate != null) animate.checked = boolVal(parsed.animate, true);
  if (animation && parsed.animation) {
    const v = String(parsed.animation).toLowerCase();
    if (["all", "soft", "bars", "none"].includes(v)) animation.value = v;
  }
  if (duration && parsed.duration != null) duration.value = String(clamp(parsed.duration, 350, 7000, 1400));
  if (cache && parsed.cache != null) cache.value = String(clamp(parsed.cache, 0, 86400, 21600));
  if (exclude) exclude.value = parsed.exclude || "";
  if (forks && parsed.includeForks != null) forks.checked = boolVal(parsed.includeForks, false);
  if (archived && parsed.includeArchived != null) archived.checked = boolVal(parsed.includeArchived, false);

  applyHideFlags(parsed.hide || "");
  if (parsed.colors && Object.keys(parsed.colors).length) {
    applyPalette(parsed.colors);
    if (theme) theme.value = "custom";
  }
  syncVisibility();
}

function buildPath() {
  const username = normalizeUsername(document.getElementById("gen-username")?.value || "");
  if (!validUsername(username)) return "";

  const kind = (document.getElementById("gen-kind")?.value || "user") === "top-langs" ? "top-langs" : "user";
  const format = (document.getElementById("gen-format")?.value || "svg") === "json" ? "json" : "svg";
  const theme = document.getElementById("gen-theme")?.value || "ocean";
  const locale = (document.getElementById("gen-locale")?.value || "en") === "ru" ? "ru" : "en";
  const title = String(document.getElementById("gen-title")?.value || "").trim();
  const hide = String(document.getElementById("gen-hide")?.value || "").trim();
  const showBorder = Boolean(document.getElementById("gen-show-border")?.checked);
  const width = Number(document.getElementById("gen-width")?.value || 760);
  const langs = Number(document.getElementById("gen-langs")?.value || 6);
  const animate = Boolean(document.getElementById("gen-animate")?.checked);
  const animation = document.getElementById("gen-animation")?.value || "all";
  const duration = Number(document.getElementById("gen-duration")?.value || 1400);
  const cache = Number(document.getElementById("gen-cache-seconds")?.value || 21600);
  const exclude = String(document.getElementById("gen-exclude-repos")?.value || "").trim();
  const includeForks = Boolean(document.getElementById("gen-include-forks")?.checked);
  const includeArchived = Boolean(document.getElementById("gen-include-archived")?.checked);

  const params = new URLSearchParams();
  params.set("username", username);
  params.set("kind", kind);
  params.set("format", format);
  if (exclude) params.set("exclude_repo", exclude);
  if (includeForks) params.set("include_forks", "true");
  if (includeArchived) params.set("include_archived", "true");
  if (kind === "top-langs") params.set("langs_count", String(clamp(langs, 1, format === "svg" ? 10 : 30, 6)));

  if (format === "svg") {
    params.set("theme", theme);
    params.set("locale", locale);
    params.set("card_width", String(clamp(width, 640, 1400, 760)));
    if (title) params.set("title", title);
    if (hide) params.set("hide", hide);
    if (!showBorder) params.set("hide_border", "true");
    params.set("animate", animate ? "true" : "false");
    if (animate) {
      params.set("animation", ["all", "soft", "bars", "none"].includes(animation) ? animation : "all");
      params.set("duration", String(clamp(duration, 350, 7000, 1400)));
    }
    params.set("cache_seconds", String(clamp(cache, 0, 86400, 21600)));
    if (theme === "custom") {
      const palette = paletteFromInputs();
      Object.entries(palette).forEach(([key, value]) => params.set(key, value));
    }
  }

  return `/api?${params.toString()}`;
}

function joinUrl(path) {
  const base = API_BASE || normalizeBase(window.location.origin);
  return `${base}${path.startsWith("/") ? path : `/${path}`}`;
}

function setLinkState(node, disabled) {
  if (!node) return;
  node.classList.toggle("is-disabled", disabled);
  if (disabled) {
    node.setAttribute("aria-disabled", "true");
    node.setAttribute("tabindex", "-1");
    node.setAttribute("href", "#");
  } else {
    node.removeAttribute("aria-disabled");
    node.removeAttribute("tabindex");
  }
}

function setBtnState(node, disabled) {
  if (!node) return;
  node.disabled = disabled;
  node.classList.toggle("is-disabled", disabled);
}

async function copyText(value) {
  const text = String(value || "");
  if (!text) return false;
  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text);
      return true;
    }
  } catch {
    // fallback below
  }
  try {
    const area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "true");
    area.style.position = "fixed";
    area.style.left = "-9999px";
    document.body.appendChild(area);
    area.focus();
    area.select();
    const ok = document.execCommand("copy");
    document.body.removeChild(area);
    return ok;
  } catch {
    return false;
  }
}

function flashCopied(node) {
  if (!node) return;
  const prev = node.textContent;
  node.textContent = t("copied");
  window.setTimeout(() => {
    node.textContent = prev || "";
  }, 900);
}

async function refreshPreview() {
  const urlNode = document.getElementById("gen-url");
  const mdNode = document.getElementById("gen-md");
  const imgNode = document.getElementById("gen-preview-image");
  const jsonNode = document.getElementById("gen-preview-json");
  const svgWrap = document.getElementById("gen-svg-wrap");
  const openNode = document.getElementById("gen-open-url");
  const copyUrl = document.getElementById("gen-copy-url");
  const copyMd = document.getElementById("gen-copy-md");
  const warning = document.getElementById("gen-api-warning");
  const format = (document.getElementById("gen-format")?.value || "svg") === "json" ? "json" : "svg";
  const username = normalizeUsername(document.getElementById("gen-username")?.value || "");
  if (!urlNode || !mdNode || !imgNode || !jsonNode || !svgWrap || !openNode) return;

  if (!API_BASE && warning) {
    warning.textContent = t("apiMissing");
    warning.classList.remove("hidden");
  } else if (warning) {
    warning.textContent = "";
    warning.classList.add("hidden");
  }

  const path = buildPath();
  if (!path) {
    urlNode.value = "";
    mdNode.value = "";
    jsonNode.textContent = "";
    imgNode.removeAttribute("src");
    svgWrap.classList.remove("hidden");
    jsonNode.classList.add("hidden");
    setLinkState(openNode, true);
    setBtnState(copyUrl, true);
    setBtnState(copyMd, true);
    return;
  }

  const absolute = joinUrl(path);
  urlNode.value = absolute;
  openNode.href = absolute;
  setLinkState(openNode, false);
  setBtnState(copyUrl, false);

  if (format === "svg") {
    const kind = document.getElementById("gen-kind")?.value || "user";
    mdNode.value = `![${username} ${kind === "top-langs" ? "top languages" : "user stats"}](${absolute})`;
    setBtnState(copyMd, false);
    svgWrap.classList.remove("hidden");
    jsonNode.classList.add("hidden");
    const busted = `${absolute}${absolute.includes("?") ? "&" : "?"}_ts=${Date.now()}`;
    imgNode.src = busted;
    return;
  }

  mdNode.value = "";
  setBtnState(copyMd, true);
  svgWrap.classList.add("hidden");
  jsonNode.classList.remove("hidden");
  try {
    const response = await fetch(absolute, { cache: "no-store" });
    const payload = await response.json();
    jsonNode.textContent = JSON.stringify(payload, null, 2);
  } catch (error) {
    jsonNode.textContent = error instanceof Error ? error.message : t("failedJson");
  }
}

function init() {
  if (document.body.dataset.page !== "generator") return;
  lang = parseLang();
  applyLangUi();
  populateThemes();
  captureDefaultPalette();

  const animate = document.getElementById("gen-animate");
  if (animate) animate.checked = true;
  const showBorder = document.getElementById("gen-show-border");
  if (showBorder) showBorder.checked = true;
  document.querySelectorAll(".gen-hide-option").forEach((node) => {
    node.checked = true;
  });

  const delayed = debounce(() => {
    void refreshPreview();
  }, 160);

  [
    "gen-username",
    "gen-kind",
    "gen-format",
    "gen-theme",
    "gen-locale",
    "gen-title",
    "gen-show-border",
    "gen-width",
    "gen-langs",
    "gen-animate",
    "gen-animation",
    "gen-duration",
    "gen-cache-seconds",
    "gen-exclude-repos",
    "gen-include-forks",
    "gen-include-archived",
    "gen-theme-preset",
  ].forEach((id) => {
    const node = document.getElementById(id);
    if (!node) return;
    node.addEventListener("input", delayed);
    node.addEventListener("change", delayed);
  });

  THEME_KEYS.forEach((key) => {
    const node = document.getElementById(`gen-color-${key}`);
    if (!node) return;
    node.addEventListener("input", delayed);
    node.addEventListener("change", delayed);
  });

  document.querySelectorAll(".gen-hide-option").forEach((node) => {
    node.addEventListener("change", () => {
      syncHideField();
      delayed();
    });
  });

  ["gen-kind", "gen-format", "gen-theme", "gen-animate"].forEach((id) => {
    document.getElementById(id)?.addEventListener("change", () => {
      syncVisibility();
      delayed();
    });
  });

  document.getElementById("gen-theme-random")?.addEventListener("click", (event) => {
    event.preventDefault();
    const theme = document.getElementById("gen-theme");
    if (!theme) return;
    const options = Array.from(theme.options)
      .map((n) => String(n.value || ""))
      .filter((v) => v && v !== "custom");
    if (!options.length) return;
    const current = String(theme.value || "");
    const pool = options.length > 1 ? options.filter((v) => v !== current) : options;
    theme.value = pool[Math.floor(Math.random() * pool.length)];
    theme.dispatchEvent(new Event("change", { bubbles: true }));
    syncVisibility();
    delayed();
  });

  document.querySelectorAll(".gen-color-random").forEach((node) => {
    node.addEventListener("click", (event) => {
      event.preventDefault();
      const key = String(node.getAttribute("data-color-key") || "").trim();
      if (!THEME_KEYS.includes(key)) return;
      randomizeColorKey(key);
      delayed();
    });
  });

  document.getElementById("gen-apply-preset")?.addEventListener("click", (event) => {
    event.preventDefault();
    const preset = (document.getElementById("gen-theme-preset")?.value || "ocean").toLowerCase();
    applyPalette(PRESETS[preset] || PRESETS.ocean);
    delayed();
  });
  document.getElementById("gen-randomize-palette")?.addEventListener("click", (event) => {
    event.preventDefault();
    applyPalette(randomPalette());
    delayed();
  });
  document.getElementById("gen-reset-palette")?.addEventListener("click", (event) => {
    event.preventDefault();
    applyPalette(defaultPalette || PRESETS.ocean);
    delayed();
  });

  document.getElementById("gen-hide-select-all")?.addEventListener("click", () => {
    document.querySelectorAll(".gen-hide-option:not(:disabled)").forEach((n) => {
      n.checked = true;
    });
    syncHideField();
    delayed();
  });
  document.getElementById("gen-hide-clear")?.addEventListener("click", () => {
    document.querySelectorAll(".gen-hide-option:not(:disabled)").forEach((n) => {
      n.checked = false;
    });
    syncHideField();
    delayed();
  });

  const hidePanel = document.getElementById("gen-hide-panel");
  document.addEventListener("click", (event) => {
    if (!hidePanel) return;
    if (!hidePanel.contains(event.target)) hidePanel.removeAttribute("open");
  });

  document.getElementById("gen-lang-switch")?.querySelectorAll("[data-lang]").forEach((link) => {
    link.addEventListener("click", (event) => {
      event.preventDefault();
      const next = link.dataset.lang;
      if (next !== "en" && next !== "ru") return;
      lang = next;
      const url = new URL(window.location.href);
      url.searchParams.set("lang", lang);
      window.history.replaceState({}, "", url);
      applyLangUi();
      syncHideField();
      void refreshPreview();
    });
  });

  const importInput = document.getElementById("gen-import-input");
  const importBtn = document.getElementById("gen-import-btn");
  const importErr = document.getElementById("gen-import-error");
  const userNode = document.getElementById("gen-username");

  const doImport = () => {
    const parsed = parseImport(importInput?.value || "");
    if (!parsed) {
      if (importErr) importErr.textContent = t("invalidImport");
      return;
    }
    applyImport(parsed);
    if (userNode && parsed.username) userNode.value = normalizeUsername(parsed.username);
    if (importErr) importErr.textContent = "";
    delayed();
  };

  importBtn?.addEventListener("click", doImport);
  importInput?.addEventListener("keydown", (event) => {
    if (event.key !== "Enter") return;
    event.preventDefault();
    doImport();
  });
  importInput?.addEventListener("input", () => {
    if (importErr) importErr.textContent = "";
  });

  userNode?.addEventListener("blur", () => {
    const value = normalizeUsername(userNode.value || "");
    userNode.value = value;
    if (value && !validUsername(value) && importErr) {
      importErr.textContent = t("invalidUsername");
    }
  });

  const copyUrl = document.getElementById("gen-copy-url");
  const copyMd = document.getElementById("gen-copy-md");
  const urlNode = document.getElementById("gen-url");
  const mdNode = document.getElementById("gen-md");

  copyUrl?.addEventListener("click", async () => {
    const ok = await copyText(urlNode?.value || "");
    if (ok) flashCopied(copyUrl);
  });
  copyMd?.addEventListener("click", async () => {
    const ok = await copyText(mdNode?.value || "");
    if (ok) flashCopied(copyMd);
  });

  syncVisibility();
  syncHideField();
  void refreshPreview();
}

init();
