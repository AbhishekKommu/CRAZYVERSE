/* Keyboard, swipe and tap controls. Calls Controls.onMove(-1 | 1). */
const Controls = {
  onMove: null,
  init(canvas) {
    window.addEventListener("keydown", (e) => {
      const k = e.key.toLowerCase();
      if (k === "arrowleft" || k === "a") { this.onMove && this.onMove(-1); e.preventDefault(); }
      if (k === "arrowright" || k === "d") { this.onMove && this.onMove(1); e.preventDefault(); }
    });
    let startX = null;
    canvas.addEventListener("pointerdown", (e) => { startX = e.clientX; });
    canvas.addEventListener("pointerup", (e) => {
      if (startX === null) return;
      const dx = e.clientX - startX;
      if (Math.abs(dx) > 30) this.onMove && this.onMove(dx > 0 ? 1 : -1);
      else {
        const rect = canvas.getBoundingClientRect();
        this.onMove && this.onMove(e.clientX - rect.left < rect.width / 2 ? -1 : 1);
      }
      startX = null;
    });
    document.querySelectorAll("[data-move]").forEach((b) =>
      b.addEventListener("click", () => this.onMove && this.onMove(Number(b.dataset.move))));
  },
};
