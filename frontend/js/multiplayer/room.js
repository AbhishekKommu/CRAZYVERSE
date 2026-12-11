/* Room panel: create / join / start a multiplayer race. */
window.CVRoom = (function () {
  const state = { code: null, game: "crazy-race", host: false, started: false };
  let lastSent = 0;
  const $ = (id) => document.getElementById(id);

  function ui(snap) {
    $("room-idle").hidden = !!snap;
    $("room-live").hidden = !snap;
    if (!snap) return;
    $("room-code").textContent = snap.code;
    const me = snap.players.find((p) => p.sid === CVSocket.connect().id);
    state.host = !!(me && me.host);
    $("room-start").hidden = !state.host;
    $("room-status").textContent = snap.started ? "Race in progress" : state.host ? "Share the code, then start the race." : "Waiting for the host to start.";
    CVPlayers.render($("room-players"), snap.players);
  }

  function bind() {
    const s = CVSocket.connect();
    s.on("room_update", (snap) => { state.code = snap.code; state.started = snap.started; ui(snap); });
    s.on("room_left", () => { state.code = null; ui(null); });
    s.on("room_error", (e) => CV.toast(e.message));
    s.on("game_start", () => document.dispatchEvent(new CustomEvent("cv:start")));
    s.on("emote", (e) => CV.toast(`${e.name}: ${e.emoji}`, 1800));

    $("room-create").addEventListener("click", () => {
      s.emit("room_create", { game: state.game, name: CV.user && CV.user.username, avatar: CV.user && CV.user.avatar });
    });
    $("room-join").addEventListener("click", () => {
      const code = $("room-code-input").value.trim().toUpperCase();
      if (code.length !== 4) return CV.toast("Room codes have 4 letters.");
      s.emit("room_join", { code, name: CV.user && CV.user.username, avatar: CV.user && CV.user.avatar });
    });
    $("room-start").addEventListener("click", () => s.emit("room_start"));
    $("room-leave").addEventListener("click", () => s.emit("room_leave"));
    document.querySelectorAll("[data-emote]").forEach((b) =>
      b.addEventListener("click", () => s.emit("emote", { emoji: b.dataset.emote })));
  }

  return {
    state,
    bind,
    get inRoom() { return !!state.code; },
    sendScore(score) {
      const now = Date.now();
      if (!state.code || now - lastSent < 400) return;
      lastSent = now;
      CVSocket.emit("score_update", { score });
    },
    sendFinish(score) { if (state.code) CVSocket.emit("player_finish", { score }); },
  };
})();
