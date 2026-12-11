/* CRAZYVERSE shared runtime: theme, animated background, nav, API helper, toasts. */
(function () {
  const THEMES = [
    { id: "neon-night", name: "Neon Night", emoji: "🌃", swatch: "linear-gradient(135deg,#0b0221,#ff2e97)" },
    { id: "candy-sunset", name: "Candy Sunset", emoji: "🍭", swatch: "linear-gradient(135deg,#c8326e,#ffe66d)" },
    { id: "jungle-pop", name: "Jungle Pop", emoji: "🌴", swatch: "linear-gradient(135deg,#0b5a38,#c6ff3d)" },
    { id: "ocean-rush", name: "Ocean Rush", emoji: "🌊", swatch: "linear-gradient(135deg,#035070,#3df2e0)" },
    { id: "galaxy-dream", name: "Galaxy Dream", emoji: "🪐", swatch: "linear-gradient(135deg,#140a38,#b69cff)" },
    { id: "lava-rush", name: "Lava Rush", emoji: "🌋", swatch: "linear-gradient(135deg,#5a1000,#ff7a1a)" },
    { id: "arctic-frost", name: "Arctic Frost", emoji: "❄️", swatch: "linear-gradient(135deg,#0e5a86,#b8f1ff)" },
    { id: "cyber-matrix", name: "Cyber Matrix", emoji: "💾", swatch: "linear-gradient(135deg,#00210e,#00ff7f)" },
    { id: "cherry-blossom", name: "Cherry Blossom", emoji: "🌸", swatch: "linear-gradient(135deg,#a02963,#ffd1e3)" },
    { id: "desert-mirage", name: "Desert Mirage", emoji: "🏜️", swatch: "linear-gradient(135deg,#b4471f,#ffe29a)" },
    { id: "retro-arcade", name: "Retro Arcade", emoji: "🕹️", swatch: "linear-gradient(135deg,#14144a,#ffec00)" },
    { id: "storm-night", name: "Storm Night", emoji: "⛈️", swatch: "linear-gradient(135deg,#1b2745,#8fb0ff)" },
  ];

  const CV = { themes: THEMES, user: null };
  window.CV = CV;

  async function api(path, opts = {}) {
    const init = { credentials: "same-origin", method: opts.method || "GET", headers: { "Content-Type": "application/json" } };
    if (opts.body !== undefined) init.body = JSON.stringify(opts.body);
    const res = await fetch("/api" + path, init);
    let data = {};
    try { data = await res.json(); } catch (_) { /* empty body */ }
    if (!res.ok) {
      const err = new Error(data.error || "Something went wrong. Try again.");
      err.status = res.status;
      throw err;
    }
    return data;
  }
  CV.api = api;

  function toast(message, ms = 3200) {
    let stack = document.querySelector(".toast-stack");
    if (!stack) {
      stack = document.createElement("div");
      stack.className = "toast-stack";
      stack.setAttribute("role", "status");
      document.body.appendChild(stack);
    }
    const el = document.createElement("div");
    el.className = "toast";
    el.textContent = message;
    stack.appendChild(el);
    setTimeout(() => el.remove(), ms);
  }
  CV.toast = toast;

  function setTheme(id, save = true) {
    if (!THEMES.some((t) => t.id === id)) id = "neon-night";
    document.documentElement.dataset.theme = id;
    localStorage.setItem("cv-theme", id);
    document.querySelectorAll(".theme-menu button").forEach((b) => b.setAttribute("aria-checked", b.dataset.id === id));
    if (save && CV.user) api("/profile/me", { method: "PUT", body: { theme: id } }).catch(() => {});
  }
  CV.setTheme = setTheme;

  function buildScene() {
    const scene = document.createElement("div");
    scene.className = "bg-scene";
    scene.setAttribute("aria-hidden", "true");
    scene.innerHTML = '<div class="bg-orb"></div><div class="bg-orb"></div><div class="bg-orb"></div>' +
      '<div class="bg-grid"></div><div class="bg-stars"></div><div class="bg-waves"></div><div class="bg-sun"></div>';
    document.body.prepend(scene);
  }

  function buildHeader() {
    const page = document.body.dataset.page || "";
    const link = (href, label, key) =>
      `<a href="${href}"${page === key ? ' aria-current="page"' : ""}>${label}</a>`;
    const header = document.createElement("header");
    header.className = "site-header";
    header.innerHTML = `
      <a class="brand" href="/">CRAZY<span>VERSE</span></a>
      <nav class="nav" aria-label="Main">
        ${link("/games.html", "Games", "games")}
        ${link("/leaderboard.html", "Leaderboard", "leaderboard")}
        <span id="nav-user" class="row" style="gap:.3rem"></span>
        <div class="theme-wrap">
          <button class="btn ghost sm theme-btn" aria-haspopup="true" aria-expanded="false" aria-label="Change theme">🎨</button>
          <div class="theme-menu" role="menu">
            ${THEMES.map((t) => `<button role="menuitemradio" aria-checked="false" data-id="${t.id}"><span>${t.emoji}</span>${t.name}</button>`).join("")}
          </div>
        </div>
      </nav>`;
    document.body.prepend(header);

    const btn = header.querySelector(".theme-btn");
    const menu = header.querySelector(".theme-menu");
    btn.addEventListener("click", () => {
      const open = menu.classList.toggle("open");
      btn.setAttribute("aria-expanded", open);
    });
    menu.addEventListener("click", (e) => {
      const b = e.target.closest("button[data-id]");
      if (b) { setTheme(b.dataset.id); menu.classList.remove("open"); }
    });
    document.addEventListener("click", (e) => { if (!e.target.closest(".theme-wrap")) menu.classList.remove("open"); });
    setTheme(localStorage.getItem("cv-theme") || "neon-night", false);
  }

  function renderUserNav(user) {
    const slot = document.getElementById("nav-user");
    const page = document.body.dataset.page || "";
    if (!slot) return;
    if (user) {
      slot.innerHTML = `<a href="/dashboard.html"${page === "dashboard" ? ' aria-current="page"' : ""}>${user.avatar} ${user.username}</a>
        <a href="/profile.html"${page === "profile" ? ' aria-current="page"' : ""}>Profile</a>
        <button class="btn ghost sm" id="logout-btn">Log out</button>`;
      document.getElementById("logout-btn").addEventListener("click", async () => {
        await api("/auth/logout", { method: "POST" });
        location.href = "/";
      });
    } else {
      slot.innerHTML = `<a href="/login.html">Log in</a><a class="btn sm" href="/register.html">Sign up</a>`;
    }
  }

  CV.requireLogin = async function () {
    await CV.ready;
    if (!CV.user) location.href = "/login.html?next=" + encodeURIComponent(location.pathname);
    return CV.user;
  };

  CV.submitScore = async function (game, score) {
    await CV.ready;
    if (!CV.user) {
      toast("Log in to save your score and climb the leaderboard.");
      return null;
    }
    try {
      const result = await api("/scores", { method: "POST", body: { game, score } });
      CV.user.xp = result.xp;
      toast(result.new_best ? `New personal best: ${result.score}!` : `Score saved: ${result.score}`);
      (result.achievements || []).forEach((a, i) =>
        setTimeout(() => toast(`${a.emoji} Achievement unlocked: ${a.title}`, 4500), 700 * (i + 1)));
      return result;
    } catch (err) {
      toast(err.message);
      return null;
    }
  };

  document.addEventListener("DOMContentLoaded", () => {
    buildScene();
    buildHeader();
    CV.ready = api("/auth/me")
      .then(({ user }) => {
        CV.user = user;
        renderUserNav(user);
        if (user && user.theme && !localStorage.getItem("cv-theme-chosen")) setTheme(user.theme, false);
        document.dispatchEvent(new CustomEvent("cv:ready", { detail: user }));
        return user;
      })
      .catch(() => {
        renderUserNav(null);
        document.dispatchEvent(new CustomEvent("cv:ready", { detail: null }));
        return null;
      });
  });
  // Keep a promise available even before DOMContentLoaded fires.
  CV.ready = new Promise((resolve) => document.addEventListener("cv:ready", (e) => resolve(e.detail)));
})();
