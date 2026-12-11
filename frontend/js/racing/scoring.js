class Scoreboard {
  constructor(coinValue = 25) { this.coinValue = coinValue; this.reset(); }
  reset() { this.distance = 0; this.coins = 0; }
  addDistance(speed, dt) { this.distance += (speed * dt) / 20; }
  addCoin() { this.coins += 1; }
  get total() { return Math.floor(this.distance) + this.coins * this.coinValue; }
}
