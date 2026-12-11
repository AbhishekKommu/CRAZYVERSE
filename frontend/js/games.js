/* Game library page: renders cards from the API. */
(async function () {
  const grid = document.getElementById("game-grid");
  if (!grid) return;
  try {
    const { games } = await CV.api("/games");
    grid.innerHTML = games.map((g) => `
      <a class="card game-card pop" href="/games/${g.slug}.html">
        <span class="emoji float" aria-hidden="true">${g.emoji}</span>
        <h3>${g.title}</h3>
        <p>${g.description}</p>
        <span>${g.multiplayer ? '<span class="badge">Multiplayer rooms</span>' : '<span class="badge">Solo</span>'}</span>
      </a>`).join("");
  } catch (err) {
    grid.innerHTML = `<p class="card">${err.message}</p>`;
  }
})();
