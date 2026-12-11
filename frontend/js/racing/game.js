/* Crazy Race main loop. Depends on controls, player, obstacles, collision, scoring. */
class RacingGame {
  constructor(canvas) {
    this.canvas = canvas; this.ctx = canvas.getContext("2d");
    this.W = canvas.width; this.H = canvas.height;
    this.lanes = 3; this.laneW = this.W / this.lanes;
    this.cfg = { base_speed: 280, acceleration: 8, max_speed: 760, coin_value: 25, seed: 1 };
    this.state = "ready"; this.t = 0; this.shake = 0; this.roadOffset = 0;
    this.car = new RaceCar(this.lanes, this.laneW, this.H - 150);
    this.obstacles = new ObstacleManager(this.lanes, this.laneW);
    this.score = new Scoreboard(this.cfg.coin_value);
    this.onChange = () => {}; this.onOver = () => {};
    Controls.onMove = (d) => { if (this.state === "running") this.car.move(d); };
    Controls.init(canvas);
    requestAnimationFrame((ts) => { this.last = ts; this.loop(ts); });
  }
  readColors() {
    const cs = getComputedStyle(document.documentElement);
    this.colors = { accent: cs.getPropertyValue("--accent").trim(), accent2: cs.getPropertyValue("--accent2").trim(), accent3: cs.getPropertyValue("--accent3").trim() };
  }
  async start() {
    try { this.cfg = await CV.api("/games/crazy-race/config"); } catch (_) { /* use defaults */ }
    this.readColors();
    this.speed = this.cfg.base_speed;
    this.score = new Scoreboard(this.cfg.coin_value);
    this.obstacles.reset(); this.obstacles.setSeed(this.cfg.seed);
    this.car = new RaceCar(this.lanes, this.laneW, this.H - 150);
    this.state = "running"; this.onChange("running");
  }
  update(dt) {
    this.speed = Math.min(this.cfg.max_speed, this.speed + this.cfg.acceleration * dt);
    this.car.update(dt);
    this.obstacles.update(dt, this.speed);
    this.score.addDistance(this.speed, dt);
    this.roadOffset = (this.roadOffset + this.speed * dt) % 80;
    const me = this.car.rect;
    for (const o of this.obstacles.items) {
      if (rectsOverlap(me, { x: o.x, y: o.y, w: o.size, h: o.size })) {
        if (o.kind === "coin") { o.gone = true; this.score.addCoin(); }
        else { this.crash(); return; }
      }
    }
    this.onChange("tick");
    if (CVRoom.inRoom) CVRoom.sendScore(this.score.total);
  }
  crash() {
    this.state = "over"; this.shake = 0.45;
    this.onOver(this.score.total);
    this.onChange("over");
  }
  draw() {
    const { ctx, W, H } = this;
    if (!this.colors) this.readColors();
    ctx.save();
    if (this.shake > 0) ctx.translate((Math.random() - 0.5) * 14, (Math.random() - 0.5) * 14);
    const road = ctx.createLinearGradient(0, 0, 0, H);
    road.addColorStop(0, "#14102b"); road.addColorStop(1, "#241a4d");
    ctx.fillStyle = road; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = this.colors.accent; ctx.fillRect(0, 0, 8, H); ctx.fillRect(W - 8, 0, 8, H);
    ctx.fillStyle = "rgba(255,255,255,0.55)";
    for (let l = 1; l < this.lanes; l++)
      for (let y = -80 + this.roadOffset; y < H; y += 80) ctx.fillRect(l * this.laneW - 3, y, 6, 42);
    this.obstacles.draw(ctx, this.colors, this.t);
    this.car.draw(ctx, this.colors, this.t);
    ctx.restore();
  }
  loop(ts) {
    const dt = Math.min(0.05, (ts - this.last) / 1000 || 0);
    this.last = ts; this.t += dt;
    if (this.shake > 0) this.shake -= dt;
    if (this.state === "running") this.update(dt);
    this.draw();
    requestAnimationFrame((n) => this.loop(n));
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const canvas = document.getElementById("race-canvas");
  if (!canvas) return;
  const game = new RacingGame(canvas);
  const overlay = document.getElementById("race-overlay");
  const title = document.getElementById("overlay-title");
  const text = document.getElementById("overlay-text");
  const startBtn = document.getElementById("start-btn");
  const $ = (id) => document.getElementById(id);

  game.onChange = (kind) => {
    if (kind === "running") overlay.classList.add("hidden");
    if (kind === "tick") {
      $("hud-score").textContent = game.score.total;
      $("hud-coins").textContent = game.score.coins;
      $("hud-speed").textContent = Math.round(game.speed / 10);
    }
    if (kind === "over") {
      overlay.classList.remove("hidden");
      title.textContent = "Crash!";
      text.textContent = `You scored ${game.score.total} with ${game.score.coins} coins.`;
      startBtn.textContent = "Race again";
      canvas.classList.add("shake"); setTimeout(() => canvas.classList.remove("shake"), 450);
    }
  };
  game.onOver = async (score) => {
    CVRoom.sendFinish(score);
    await CV.submitScore("crazy-race", score);
  };
  startBtn.addEventListener("click", () => game.start());
  document.addEventListener("cv:start", () => game.start());
  window.addEventListener("keydown", (e) => {
    if ((e.key === " " || e.key === "Enter") && game.state !== "running" && document.activeElement === document.body) game.start();
  });
  CVRoom.bind();
});
