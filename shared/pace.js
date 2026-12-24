// Watches how evenly pictures come, and says when to draw less. It only ever acts on a long, steady run of slow frames:
// a hidden tab, a loading screen or one heavy explosion must not take the nice water away from somebody.
export class Pace {
  constructor() { this.reset(); }
  reset() { this.t = 0; this.n = 0; this.slow = 0; this.bad = 0; }
  // dt in seconds. Returns true when six windows of two seconds in a row have been below 28 pictures a second.
  frame(dt) {
    if (dt > 0.5) { this.reset(); return false; } this.t += dt; this.n++; if (this.t < 2) return false;
    this.bad = this.n / this.t < 28 ? this.bad + 1 : 0; this.t = 0; this.n = 0; if (this.bad < 6) return false; this.bad = 0; return true;
  }
}
