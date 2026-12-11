/* The player's car. */
class RaceCar {
  constructor(laneCount, laneWidth, y) {
    this.laneCount = laneCount; this.laneWidth = laneWidth;
    this.w = 56; this.h = 92; this.y = y;
    this.lane = Math.floor(laneCount / 2);
    this.x = this.targetX();
  }
  targetX() { return this.lane * this.laneWidth + (this.laneWidth - this.w) / 2; }
  move(dir) { this.lane = Math.max(0, Math.min(this.laneCount - 1, this.lane + dir)); }
  update(dt) { this.x += (this.targetX() - this.x) * Math.min(1, dt * 14); }
  get rect() { return { x: this.x + 6, y: this.y + 8, w: this.w - 12, h: this.h - 16 }; }
  draw(ctx, colors, t) {
    const { x, y, w, h } = { x: this.x, y: this.y, w: this.w, h: this.h };
    ctx.save();
    ctx.fillStyle = colors.accent3; // exhaust flame
    ctx.beginPath(); ctx.moveTo(x + w / 2 - 10, y + h); ctx.lineTo(x + w / 2, y + h + 16 + Math.sin(t * 40) * 6); ctx.lineTo(x + w / 2 + 10, y + h); ctx.fill();
    ctx.fillStyle = "#0a0a14"; // wheels
    [[-5, 14], [w - 5, 14], [-5, h - 34], [w - 5, h - 34]].forEach(([dx, dy]) => ctx.fillRect(x + dx, y + dy, 10, 22));
    ctx.fillStyle = colors.accent2; // body
    ctx.beginPath(); ctx.roundRect(x, y, w, h, 16); ctx.fill();
    ctx.fillStyle = "rgba(255,255,255,0.9)"; // windshield
    ctx.beginPath(); ctx.roundRect(x + 10, y + 22, w - 20, 24, 6); ctx.fill();
    ctx.fillStyle = colors.accent; // racing stripe
    ctx.fillRect(x + w / 2 - 4, y + 4, 8, 14); ctx.fillRect(x + w / 2 - 4, y + h - 30, 8, 24);
    ctx.restore();
  }
}
