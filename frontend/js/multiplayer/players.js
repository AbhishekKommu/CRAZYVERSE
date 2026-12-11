/* Renders the live player list for a room. */
window.CVPlayers = {
  render(container, players) {
    if (!players || !players.length) { container.innerHTML = ""; return; }
    container.innerHTML = players.map((p) => `
      <li class="${p.finished ? "done" : ""}">
        <span aria-hidden="true">${p.avatar}</span>
        <span>${escapeHtml(p.name)}${p.host ? ' <span class="badge">host</span>' : ""}${p.finished ? " ✔" : ""}</span>
        <span class="score">${p.score}</span>
      </li>`).join("");
  },
};
function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
