const I18N = {
  en: {
    tab: "User Inspector - Pages",
    heroKicker: "USER STATISTICS",
    heroTitle: "User Inspector",
    heroSubtitle: "Generate embeddable GitHub user cards (user stats + top languages).",
    userLabel: "GitHub username",
    loadButton: "Load cards",
    invalidUsername: "Enter a valid GitHub username.",
    loading: "Loading cards...",
    ready: "Cards loaded.",
    notFound: "GitHub user not found.",
    apiUnavailable: "API is unavailable. Check API_BASE or local backend.",
    openGenerator: "Open SVG/JSON generator",
    previewTitle: "Preview",
    previewPlaceholder: "Enter username to render cards.",
    userCard: "User card",
    langsCard: "Top languages card",
    api: "API",
    copyUserUrl: "Copy user URL",
    copyLangsUrl: "Copy langs URL",
    copyMarkdown: "Copy Markdown",
    copied: "Copied",
  },
  ru: {
    tab: "User Inspector - Pages",
    heroKicker: "СТАТИСТИКА ПОЛЬЗОВАТЕЛЯ",
    heroTitle: "User Inspector",
    heroSubtitle: "Генерация встраиваемых карточек GitHub пользователя (общая статистика + топ языков).",
    userLabel: "GitHub username",
    loadButton: "Загрузить карточки",
    invalidUsername: "Введите корректный GitHub username.",
    loading: "Загрузка карточек...",
    ready: "Карточки загружены.",
    notFound: "GitHub пользователь не найден.",
    apiUnavailable: "API недоступен. Проверьте API_BASE или локальный backend.",
    openGenerator: "Открыть SVG/JSON генератор",
    previewTitle: "Превью",
    previewPlaceholder: "Введите username, чтобы построить карточки.",
    userCard: "Карточка пользователя",
    langsCard: "Карточка топ языков",
    api: "API",
    copyUserUrl: "Копировать URL user",
    copyLangsUrl: "Копировать URL langs",
    copyMarkdown: "Копировать Markdown",
    copied: "Скопировано",
  },
};

let lang = "en";
const langQuery = new URLSearchParams(window.location.search).get("lang");
if (langQuery === "ru" || langQuery === "en") {
  lang = langQuery;
}

const refs = {
  body: document.body,
  langSwitch: document.getElementById("lang-switch"),
  heroKicker: document.getElementById("hero-kicker"),
  heroTitle: document.getElementById("hero-title"),
  heroSubtitle: document.getElementById("hero-subtitle"),
  userLabel: document.getElementById("user-label"),
  loadBtn: document.getElementById("load-btn"),
  form: document.getElementById("user-form"),
  input: document.getElementById("username"),
  error: document.getElementById("form-error"),
  openGenerator: document.getElementById("open-generator"),
  previewTitle: document.getElementById("preview-title"),
  previewPlaceholder: document.getElementById("preview-placeholder"),
  previewImages: document.getElementById("preview-images"),
  previewUser: document.getElementById("preview-user"),
  previewLangs: document.getElementById("preview-langs"),
  previewUserLabel: document.getElementById("preview-user-label"),
  previewLangsLabel: document.getElementById("preview-langs-label"),
  previewApiLabel: document.getElementById("preview-api-label"),
  copyUserUrl: document.getElementById("copy-user-url"),
  copyLangsUrl: document.getElementById("copy-langs-url"),
  copyMarkdown: document.getElementById("copy-markdown"),
};

function tr(key) {
  return (I18N[lang] && I18N[lang][key]) || I18N.en[key] || key;
}

function normalizeApiBase(raw) {
  const value = String(raw || "").trim();
  if (!value) return "";
  return value.replace(/\/$/, "");
}

function getApiBase() {
  const fromQuery = normalizeApiBase(new URLSearchParams(window.location.search).get("api_base"));
  if (fromQuery) return fromQuery;
  const host = String(window.location.hostname || "").toLowerCase();
  const isLocalHost = host === "localhost" || host === "127.0.0.1" || host === "::1";
  if (isLocalHost) return normalizeApiBase(window.location.origin);
  const cfg = window.USER_INSPECTOR_CONFIG || {};
  const fromConfig = normalizeApiBase(cfg.API_BASE);
  if (fromConfig) return fromConfig;
  if (!host.endsWith(".github.io")) return normalizeApiBase(window.location.origin);
  return "";
}

const API_BASE = getApiBase();

function normalizeUsernameInput(value) {
  const raw = String(value || "").trim();
  if (!raw) return "";
  let username = raw.replace(/^@+/, "");
  if (/^https?:\/\//i.test(username)) {
    try {
      const url = new URL(username);
      if (/^www\./i.test(url.hostname)) {
        url.hostname = url.hostname.replace(/^www\./i, "");
      }
      if (/^github\.com$/i.test(url.hostname)) {
        username = url.pathname.replace(/^\/+/, "").split("/")[0] || "";
      }
    } catch {
      // Keep original value, API will validate later.
    }
  }
  username = username.normalize("NFKC");
  username = username.replace(/[\u200B-\u200D\uFEFF]/g, "");
  return username.trim();
}

function isValidUsername(value) {
  const username = normalizeUsernameInput(value);
  if (!username) return false;
  if (username.length > 39) return false;
  if (username.includes("/")) return false;
  return true;
}

function buildUrls(username) {
  const base = `${API_BASE}/api`;
  const userUrl = `${base}?username=${encodeURIComponent(username)}&kind=user&format=svg&theme=ocean&locale=${lang}`;
  const langsUrl = `${base}?username=${encodeURIComponent(username)}&kind=top-langs&format=svg&theme=ocean&locale=${lang}&langs_count=6`;
  return { userUrl, langsUrl };
}

async function copyText(value) {
  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(String(value || ""));
      return true;
    }
  } catch {
    // Fallback below.
  }
  try {
    const area = document.createElement("textarea");
    area.value = String(value || "");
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

function setCopied(node) {
  const prev = node.textContent;
  node.textContent = tr("copied");
  window.setTimeout(() => {
    node.textContent = prev;
  }, 900);
}

function applyI18n() {
  document.documentElement.lang = lang;
  refs.body.dataset.lang = lang;
  document.title = tr("tab");
  refs.heroKicker.textContent = tr("heroKicker");
  refs.heroTitle.textContent = tr("heroTitle");
  refs.heroSubtitle.textContent = tr("heroSubtitle");
  refs.userLabel.textContent = tr("userLabel");
  refs.loadBtn.textContent = tr("loadButton");
  refs.openGenerator.textContent = tr("openGenerator");
  refs.openGenerator.href = `./generator.html?lang=${encodeURIComponent(lang)}`;
  refs.previewTitle.textContent = tr("previewTitle");
  refs.previewPlaceholder.textContent = tr("previewPlaceholder");
  refs.previewUserLabel.textContent = tr("userCard");
  refs.previewLangsLabel.textContent = tr("langsCard");
  refs.previewApiLabel.textContent = tr("api");
  refs.copyUserUrl.textContent = tr("copyUserUrl");
  refs.copyLangsUrl.textContent = tr("copyLangsUrl");
  refs.copyMarkdown.textContent = tr("copyMarkdown");

  if (refs.langSwitch) {
    refs.langSwitch.classList.toggle("lang-ru", lang === "ru");
    refs.langSwitch.classList.toggle("lang-en", lang === "en");
    refs.langSwitch.querySelectorAll(".link").forEach((node) => {
      node.classList.toggle("active", node.dataset.lang === lang);
    });
  }
}

async function checkUserExists(username) {
  try {
    const response = await fetch(`${API_BASE}/api?username=${encodeURIComponent(username)}&kind=user&format=json`, {
      cache: "no-store",
    });
    if (response.ok) return { ok: true, message: "" };
    if (response.status === 404) return { ok: false, message: tr("notFound") };
    try {
      const payload = await response.json();
      if (payload && typeof payload === "object" && payload.detail) {
        return { ok: false, message: String(payload.detail) };
      }
    } catch {
      // Keep generic message.
    }
    return { ok: false, message: `API error: ${response.status}` };
  } catch {
    return { ok: false, message: tr("apiUnavailable") };
  }
}

let currentUrls = { userUrl: "", langsUrl: "" };
let currentUsername = "";

async function loadCards(username) {
  refs.error.textContent = tr("loading");
  const check = await checkUserExists(username);
  if (!check.ok) {
    refs.error.textContent = check.message || tr("notFound");
    refs.previewImages.classList.add("hidden");
    refs.previewPlaceholder.classList.remove("hidden");
    return;
  }

  currentUrls = buildUrls(username);
  currentUsername = username;
  refs.previewUser.src = currentUrls.userUrl;
  refs.previewLangs.src = currentUrls.langsUrl;
  refs.previewPlaceholder.classList.add("hidden");
  refs.previewImages.classList.remove("hidden");
  refs.error.textContent = tr("ready");
}

if (refs.form) {
  refs.form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (!API_BASE) {
      refs.error.textContent = "Set API_BASE in web/config.js";
      return;
    }
    const username = normalizeUsernameInput(refs.input.value);
    refs.input.value = username;
    if (!isValidUsername(username)) {
      refs.error.textContent = tr("invalidUsername");
      return;
    }
    await loadCards(username);
  });
}

refs.copyUserUrl?.addEventListener("click", async () => {
  if (!currentUrls.userUrl) return;
  const ok = await copyText(currentUrls.userUrl);
  if (ok) setCopied(refs.copyUserUrl);
});

refs.copyLangsUrl?.addEventListener("click", async () => {
  if (!currentUrls.langsUrl) return;
  const ok = await copyText(currentUrls.langsUrl);
  if (ok) setCopied(refs.copyLangsUrl);
});

refs.copyMarkdown?.addEventListener("click", async () => {
  if (!currentUrls.userUrl || !currentUrls.langsUrl) return;
  const markdown = [
    `<img src="${currentUrls.userUrl}" alt="${currentUsername} user stats" />`,
    `<img src="${currentUrls.langsUrl}" alt="${currentUsername} top languages" />`,
  ].join("\n");
  const ok = await copyText(markdown);
  if (ok) setCopied(refs.copyMarkdown);
});

refs.langSwitch?.querySelectorAll(".link").forEach((node) => {
  node.addEventListener("click", (event) => {
    event.preventDefault();
    const next = node.dataset.lang;
    if (next !== "ru" && next !== "en") return;
    lang = next;
    applyI18n();
    if (currentUsername) {
      currentUrls = buildUrls(currentUsername);
      refs.previewUser.src = currentUrls.userUrl;
      refs.previewLangs.src = currentUrls.langsUrl;
    }
  });
});

applyI18n();
