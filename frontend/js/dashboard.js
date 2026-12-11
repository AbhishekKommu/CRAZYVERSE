/* Dashboard: stats, recent scores and achievements for the signed-in player. */
(async function () {
  const root = document.getElementById("dash");
  if (!root) return;
  const user = await CV.requireLogin();
  if (!user) return;
  const names = { "crazy-race": "Crazy Race", "dance-madness": "Dance Madness", "crazy-challenges": "Crazy Challenges", "battle-arena": "Battle Arena" };
  try {
    const p = await CV.api("/profile/me");
    const u = p.user;
    const bestOverall = Math.max(0, ...Object.values(p.bests).map((b) => b.best));
    root.innerHTML = `
      <section class="hello">
        <span class="avatar float" aria-hidden="true" style="font-size:3.2rem">${u.avatar}</span>
        <div><h1 style="font-size:2.2rem;margin:0">Hey, ${u.username}!</h1>
        <p class="muted" style="margin:0">Level ${u.level} · ${u.xp_into_level}/${u.xp_per_level} XP to the next level</p></div>
      </section>
      <div class="bar" aria-label="XP progress"><i style="width:${(u.xp_into_level / u.xp_per_level) * 100}%"></i></div>
      <section class="grid cols-4">
        <div class="card stat"><strong>${u.level}</strong>Level</div>
        <div class="card stat"><strong>${p.games_played}</strong>Games played</div>
        <div class="card stat"><strong>${bestOverall}</strong>Best score</div>
        <div class="card stat"><strong>${p.achievements.filter((a) => a.unlocked_at).length}/${p.achievements.length}</strong>Achievements</div>
      </section>
      <section class="grid cols-2">
        <div class="card"><h2>Jump back in</h2>
          <div class="row">${Object.entries(names).map(([s, n]) => `<a class="btn sm ${s === "crazy-race" ? "" : "ghost"}" href="/games/${s}.html">${n}</a>`).join("")}</div>
          <h3 style="margin-top:1.4rem">Personal bests</h3>
          <ul class="recent">${Object.keys(names).map((s) => `<li><span>${names[s]}</span><b>${p.bests[s] ? p.bests[s].best : "-"}</b></li>`).join("")}</ul>
        </div>
        <div class="card"><h2>Recent games</h2>
          ${p.recent.length ? `<ul class="recent">${p.recent.map((r) => `<li><span>${names[r.game] || r.game}</span><b>${r.score}</b></li>`).join("")}</ul>` : '<p class="muted">No games yet. Pick one and set your first score.</p>'}
        </div>
      </section>
      <section class="card"><h2>Achievements</h2>
        <div class="ach-list">${p.achievements.map((a) => `
          <div class="ach ${a.unlocked_at ? "" : "locked"}"><span class="emoji">${a.emoji}</span><div><b>${a.title}</b><small>${a.description}</small></div></div>`).join("")}</div>
      </section>`;
  } catch (err) {
    root.innerHTML = `<p class="card">${err.message}</p>`;
  }
})();
