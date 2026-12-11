/* Leaderboard with a tab per game. */
(async function () {
  const tabs = document.getElementById("lb-tabs");
  const body = document.getElementById("lb-body");
  if (!tabs) return;
  const { games } = await CV.api("/games");
  const entries = [{ slug: "", title: "Overall" }, ...games];
  const medals = ["🥇", "🥈", "🥉"];

  async function load(slug) {
    tabs.querySelectorAll("button").forEach((b) => b.setAttribute("aria-selected", b.dataset.slug === slug));
    body.innerHTML = '<tr><td colspan="3" class="muted">Loading…</td></tr>';
    const { players } = await CV.api("/leaderboard" + (slug ? `?game=${slug}` : ""));
    body.innerHTML = players.length
      ? players.map((p) => `<tr class="rank-${p.rank}"><td>${medals[p.rank - 1] || p.rank}</td>
          <td><span class="podium-name"><span>${p.avatar}</span>${p.username}</span></td><td><b>${p.score}</b></td></tr>`).join("")
      : '<tr><td colspan="3" class="muted">No scores yet. Be the first on the board.</td></tr>';
  }

  tabs.innerHTML = entries.map((g) => `<button role="tab" data-slug="${g.slug}">${g.title}</button>`).join("");
  tabs.addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) load(b.dataset.slug); });
  load("");
})();
