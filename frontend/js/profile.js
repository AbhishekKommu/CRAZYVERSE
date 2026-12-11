/* Profile: avatar picker and theme preference. */
(async function () {
  const root = document.getElementById("profile");
  if (!root) return;
  const user = await CV.requireLogin();
  if (!user) return;
  const p = await CV.api("/profile/me");
  let current = p.user;

  function render() {
    root.innerHTML = `
      <section class="card profile-head">
        <span class="avatar float" aria-hidden="true">${current.avatar}</span>
        <div><h1 style="font-size:2rem;margin:0">${current.username}</h1>
          <p class="muted" style="margin:0">${current.email}</p>
          <p style="margin:.4rem 0 0"><span class="badge">Level ${current.level}</span> <span class="badge">${current.xp} XP</span></p></div>
      </section>
      <section class="card"><h2>Pick your avatar</h2>
        <div class="avatar-grid">${p.avatars.map((a) => `<button aria-pressed="${a === current.avatar}" data-avatar="${a}" aria-label="Avatar ${a}">${a}</button>`).join("")}</div>
      </section>
      <section class="card"><h2>Pick your world</h2>
        <div class="theme-swatches">${CV.themes.map((t) => `<button class="swatch" style="background:${t.swatch}" aria-pressed="${t.id === document.documentElement.dataset.theme}" data-theme-id="${t.id}">${t.emoji} ${t.name}</button>`).join("")}</div>
      </section>`;
  }
  render();

  root.addEventListener("click", async (e) => {
    const av = e.target.closest("[data-avatar]");
    const th = e.target.closest("[data-theme-id]");
    try {
      if (av) {
        current = (await CV.api("/profile/me", { method: "PUT", body: { avatar: av.dataset.avatar } })).user;
        CV.user = current; CV.toast("Avatar updated");
        render();
        document.getElementById("nav-user")?.querySelector("a")?.replaceChildren(`${current.avatar} ${current.username}`);
      } else if (th) {
        localStorage.setItem("cv-theme-chosen", "1");
        CV.setTheme(th.dataset.themeId);
        CV.toast("Theme saved");
        render();
      }
    } catch (err) { CV.toast(err.message); }
  });
})();
