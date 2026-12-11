/* Cones, crates and coins that fall down the road. */
class ObstacleManager {
  constructor(laneCount, laneWidth) {
    this.laneCount = laneCount; this.laneWidth = laneWidth; this.items = []; this.timer = 0;
    this.seed = 1;
  }
  setSeed(seed) { this.seed = seed; }
  rand() { // small deterministic PRNG so a room can share a seed later
    this.seed = (this.seed * 16807) % 2147483647;
    return (this.seed - 1) / 2147483646;
  }
  reset() { this.items = []; this.timer = 0; }
  spawn() {
    const lane = Math.floor(this.rand() * this.laneCount);
    const r = this.rand();
    const kind = r < 0.3 ? "coin" : r < 0.65 ? "cone" : "crate";
    const size = kind === "coin" ? 36 : 60;
    this.items.push({ kind, lane, size, x: lane * this.laneWidth + (this.laneWidth - size) / 2, y: -size });
  }
  update(dt, speed) {
    this.timer -= dt;
    if (this.timer <= 0) { this.spawn(); this.timer = Math.max(0.32, 0.95 - speed / 1100); }
    this.items.forEach((o) => { o.y += speed * dt; });
    this.items = this.items.filter((o) => o.y < 900 && !o.gone);
  }
  draw(ctx, colors, t) {
    this.items.forEach((o) => {
      ctx.save();
      if (o.kind === "coin") {
        const squish = Math.abs(Math.cos(t * 5 + o.lane));
        ctx.fillStyle = colors.accent3;
        ctx.beginPath(); ctx.ellipse(o.x + o.size / 2, o.y + o.size / 2, (o.size / 2) * Math.max(0.25, squish), o.size / 2, 0, 0, Math.PI * 2); ctx.fill();
      } else if (o.kind === "cone") {
        ctx.fillStyle = "#ff7a1a";
        ctx.beginPath(); ctx.moveTo(o.x + o.size / 2, o.y); ctx.lineTo(o.x + o.size, o.y + o.size); ctx.lineTo(o.x, o.y + o.size); ctx.closePath(); ctx.fill();
        ctx.fillStyle = "#fff"; ctx.fillRect(o.x + 14, o.y + 26, o.size - 28, 8);
      } else {
        ctx.fillStyle = "#a8652d"; ctx.fillRect(o.x, o.y, o.size, o.size);
        ctx.strokeStyle = "#5c3512"; ctx.lineWidth = 5; ctx.strokeRect(o.x + 2, o.y + 2, o.size - 4, o.size - 4);
        ctx.beginPath(); ctx.moveTo(o.x, o.y); ctx.lineTo(o.x + o.size, o.y + o.size); ctx.moveTo(o.x + o.size, o.y); ctx.lineTo(o.x, o.y + o.size); ctx.stroke();
      }
      ctx.restore();
    });
  }
}
