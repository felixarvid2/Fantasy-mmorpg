// A gamepad. The left stick walks; a trigger held down turns the buttons into the hotbar; in a window the cross moves from button to button.
let sfx = () => {}; export const usePadSound = (f) => { sfx = f; };
const B = { a: 0, b: 1, x: 2, y: 3, lb: 4, rb: 5, lt: 6, rt: 7, back: 8, start: 9, ls: 10, rs: 11, up: 12, down: 13, left: 14, right: 15 };
export const PAD_SLOTS = ['x', 'y', 'b', 'a', 'left', 'up', 'right', 'down']; // with LT: slots 1-8, with RT: 9-16, with both: 17 and 18
const DEAD = 0.28, FACE = { xbox: { a: 'A', b: 'B', x: 'X', y: 'Y', lb: 'LB', rb: 'RB', lt: 'LT', rt: 'RT' }, sony: { a: '✕', b: '○', x: '□', y: '△', lb: 'L1', rb: 'R1', lt: 'L2', rt: 'R2' } }, ARROW = { up: '↑', down: '↓', left: '←', right: '→' };
export const padSlot = (i) => (i < 8 ? ['lt', PAD_SLOTS[i]] : i < 16 ? ['rt', PAD_SLOTS[i - 8]] : ['both', PAD_SLOTS[i - 16]]);
const glyph = (k, sony) => ARROW[k] || FACE[sony ? 'sony' : 'xbox'][k];
// the nearest thing in that direction: what lies straight ahead counts for more than what is merely close
export function nearestTo(from, all, dx, dy) {
  const mid = (r) => [(r.left + r.right) / 2, (r.top + r.bottom) / 2], [x, y] = mid(from); let best = null, s = Infinity;
  for (const q of all) { const [a, b] = mid(q.r), ahead = dx ? (a - x) * dx : (b - y) * dy, gap = dx ? Math.max(0, q.r.top - from.bottom, from.top - q.r.bottom) + Math.abs(b - y) * 0.15 : Math.max(0, q.r.left - from.right, from.left - q.r.right) + Math.abs(a - x) * 0.15; if (ahead < 4) continue; const v = ahead + gap * 2.6; if (v < s) { s = v; best = q; } } return best;
}
const things = (box) => [...box.querySelectorAll('button:not([disabled]),input,select,[tabindex="0"]')].filter((e) => { const r = e.getBoundingClientRect(); return r.width > 2 && r.height > 2 && getComputedStyle(e).visibility !== 'hidden'; });

export const padGame = {
  // called with every picture. Gives back where the stick points, or nothing
  padTick(now) {
    let L; try { L = navigator.getGamepads ? navigator.getGamepads() : []; } catch { return null; } let G = null; for (const g of L) if (g && g.connected && g.buttons.length >= 10 && (!G || g.timestamp > G.timestamp)) G = g; if (!G) { if (this.padOn) this.padOff(); this.padWas = null; return null; }
    const down = G.buttons.map((b) => b.pressed || b.value > 0.5), was = this.padWas || down, ax = [0, 1, 2, 3].map((i) => (Math.abs(G.axes[i] || 0) > DEAD ? G.axes[i] : 0)); this.padWas = down; const hit = (k) => down[B[k]] && !was[B[k]];
    if (!this.padMet) { this.padMet = true; if (this.playing) this.ui.toast('A gamepad. The left stick walks, A strikes, and the triggers hold your skills. More under Menu, Keys and gamepad.', 'good'); }
    if (!this.padOn && (down.some((d, i) => d && !was[i]) || ax.some(Boolean))) { this.padOn = true; this.padSony = /054c|sony|dualshock|dualsense|playstation|wireless controller/i.test(G.id); document.documentElement.classList.add('pad'); this.ui.padCaps(); } if (!this.padOn) return null;
    const box = this.ui.padBox(), mod = down[B.lt] ? (down[B.rt] ? 'both' : 'lt') : down[B.rt] ? 'rt' : ''; if (mod !== this.padMod) { this.padMod = mod; this.ui.bar.classList.toggle('padlt', mod === 'lt'); this.ui.bar.classList.toggle('padrt', mod === 'rt'); this.ui.bar.classList.toggle('padboth', mod === 'both'); if (this.held && this.held[1] === 'pad') this.held = null; }
    if (this.enc && !this.enc.done) { ['left', 'down', 'x', 'b'].forEach((k, i) => { if (hit(k)) this.encHit(i); }); if (hit('start')) this.encEnd(true); return null; }
    // the cross: once when it is pressed, and again and again when it is held
    const dir = ['up', 'down', 'left', 'right'].find((k) => down[B[k]]) || ''; let step = ''; if (dir !== this.padDir) { this.padDir = dir; this.padNext = now + 380; step = dir; } else if (dir && now > this.padNext) { this.padNext = now + 110; step = dir; }
    if (this.playing && !box && !mod && this.ui.lineOn) { if (hit('a')) this.ui.advance(); return null; } if (this.playing && this.arriving) { if (hit('a')) this.nextSight(); else if (hit('b')) this.endSights(); return null; }
    if (box && !mod) { if (step) this.ui.padMove(box, step); if (hit('a')) this.ui.padPress(box); this.ui.padStay(box); if (ax[3]) this.ui.padScroll(box, ax[3]); }
    if (!this.playing) return null; if (hit('start')) { if (this.ui.wins.menu) this.ui.close('menu'); else this.ui.open('menu'); } if (hit('back')) this.ui.toggle('world'); const cut = this.stage && this.stage.cut; if (hit('b') && !mod) { if (this.aim) { this.aim = null; this.ui.slots(); } else if (Object.keys(this.ui.wins).length) this.ui.escape(); else if (!cut && !box) { if (this.my && !this.duo) this.hop(); else this.send({ t: 'stop' }); } }
    if (cut || this.dead || !this.my) return null; this.padWay = ax[0] || ax[1] ? [ax[0], ax[1]] : null;
    if (this.fight) { this.haul(down[B.a] ? 1 : 0); return this.padWay; } if (this.ht && !box) { this.htPad(hit, step); return null; } if (this.lmp && !box) { this.lmPad(hit, step); return null; } if (this.tw && !box) { this.twPad(hit, step); return null; } if (this.bs && this.bs.on && !box) { this.bsPad(hit); return this.padWay; }
    if (mod) { for (let i = 0; i < PAD_SLOTS.length; i++) if (hit(PAD_SLOTS[i])) { const n = mod === 'lt' ? i : mod === 'rt' ? 8 + i : 16 + i; if (n < 18) { this.pressSlot(n, 'pad'); this.padBtn = PAD_SLOTS[i]; } } }
    else if (!box && this.boatOn()) { this.padFire = down[B.a]; if (hit('x')) { if (this.sail.dock) this.seaKey('KeyF', {}); else this.seaDock(); } if (hit('y')) this.seaOrder(); if (hit('b')) this.seaPatch(); return this.padWay; } else if (!box) { if (hit('a')) { if (this.duo) this.duoAct('swap'); else if (this.derby && this.derby.ph === 'race') this.cheer6(); else if (!this.reel(true)) this.attackNearest(); } if (hit('x')) { if (this.duo) this.duoAct('toss'); else this.loot(); } if (hit('y')) this.padTarget(1); if (this.vt && step) { if (step === 'up') this.vtUse(); else if (step === 'down') this.vtNext(); } else if (step === 'up') this.ui.toggle('char'); else if (step === 'left') this.ui.toggle('bag'); else if (step === 'right') this.ui.toggle('skills'); else if (step === 'down') this.ui.toggle('quests'); }
    if (hit('rb')) this.padTarget(1); if (hit('lb')) this.padTarget(-1); if (hit('ls')) this.send({ t: 'sit' }); if (hit('rs')) { if (this.vt) this.vtUse(); else this.send({ t: 'mount' }); } if (this.held && this.held[1] === 'pad' && !down[B[this.padBtn]]) this.held = null;
    if (!box && (ax[2] || ax[3]) && now > (this.padFlick || 0)) { this.padFlick = now + 260; this.padLook(ax[2], ax[3]); } return this.padWay;
  },
  padOff() { this.padOn = false; this.padWay = null; this.padMod = ''; this.ui.bar.classList.remove('padlt', 'padrt', 'padboth'); document.documentElement.classList.remove('pad'); if (this.held && this.held[1] === 'pad') this.held = null; this.ui.keyCaps(); },
  padTarget(n) { const f = this.foes(); if (!f.length) return; const i = f.findIndex((q) => q.i === this.target); this.target = f[i < 0 ? 0 : (i + n + f.length) % f.length].i; this.ui.target(); sfx('tick'); },
  // the right stick picks out whoever stands that way
  padLook(x, y) { const L = Math.hypot(x, y); let b = null, s = 0.5; for (const e of this.foes()) { const [a, c] = this.r.toScreen(e.x, e.y), [u, v] = this.r.toScreen(this.my.x, this.my.y), d = Math.hypot(a - u, c - v) || 1, cos = ((a - u) * x + (c - v) * y) / (d * L), q = cos - d / 2400; if (cos > 0.6 && q > s) { s = q; b = e; } } if (b && b.i !== this.target) { this.target = b.i; this.ui.target(); sfx('tick'); } },
  // a skill that wants a place on the ground: at whoever you are fighting, or a few steps the way you are going
  padSpot(s) { const t = this.ents.get(this.target), f = t && this.foes().includes(t) ? t : this.foes()[0], me = this.my; if (f && !s.blink) return [f.x, f.y]; const a = this.padWay ? Math.atan2(this.padWay[1] - this.padWay[0], this.padWay[0] + this.padWay[1]) : ((q) => Math.atan2(Math.sin(q) * 2 - Math.cos(q), Math.cos(q) + Math.sin(q) * 2))((me.d * Math.PI) / 4); for (let k = s.blink ? 5 : 3; k > 0.8; k -= 0.5) { const x = me.x + Math.cos(a) * k, y = me.y + Math.sin(a) * k; if (!this.r.m.block[(y | 0) * this.r.m.n + (x | 0)]) return [x, y]; } return [me.x, me.y]; },
  buzz(n) { if (!this.padOn || this.ui.set.rumble === false || this.ui.isCalm) return; try { for (const g of navigator.getGamepads()) if (g && g.connected && g.vibrationActuator) { g.vibrationActuator.playEffect('dual-rumble', { duration: 90 + n * 160, strongMagnitude: Math.min(1, n), weakMagnitude: Math.min(1, n * 0.7) }).catch(() => {}); break; } } catch { /* not every pad can shake */ } },
};
export const padUi = ({ h, btn, store }) => ({
  // where the cross goes: the topmost thing that wants an answer
  padBox() {
    const g = this.g; if (!g.playing) return document.querySelector('.front'); if (this.lineOn && this.lineOn.o) return this.sLine; if (this.sEnd && !this.sEnd.hidden) return this.sEnd; if (!this.deadBox.hidden) return this.deadBox; if (this.askBox.children.length) return this.askBox.lastChild; const ks = Object.keys(this.wins); if (!ks.length) return null; return this.wins[ks.reduce((a, b) => (+this.wins[a].w.style.zIndex > +this.wins[b].w.style.zIndex ? a : b))].w;
  },
  padAt(box) { const a = document.activeElement; return a && box.contains(a) && a !== box ? a : null; },
  padStay(box) { // a window that has just been drawn anew has forgotten where one was
    if (this.padAt(box)) { this.padIn = box; const L = things(box); this.padN = L.indexOf(document.activeElement); return; } const L = things(box); if (!L.length) return; const first = this.padIn === box ? Math.min(Math.max(0, this.padN), L.length - 1) : Math.max(0, L.findIndex((e) => !e.classList.contains('x'))); this.padIn = box; this.padN = first; L[first].focus({ preventScroll: true });
  },
  padMove(box, dir) {
    const at = this.padAt(box); if (!at) return this.padStay(box); const dx = dir === 'left' ? -1 : dir === 'right' ? 1 : 0, dy = dir === 'up' ? -1 : dir === 'down' ? 1 : 0; if (dx && at.type === 'range') { dx > 0 ? at.stepUp() : at.stepDown(); at.dispatchEvent(new Event('input', { bubbles: true })); return; } if (dx && at.tagName === 'SELECT') { at.selectedIndex = Math.max(0, Math.min(at.options.length - 1, at.selectedIndex + dx)); at.dispatchEvent(new Event('change', { bubbles: true })); return; }
    const L = things(box).filter((e) => e !== at).map((e) => ({ e, r: e.getBoundingClientRect() })), q = nearestTo(at.getBoundingClientRect(), L, dx, dy); if (!q) return; q.e.focus({ preventScroll: true }); q.e.scrollIntoView({ block: 'nearest', inline: 'nearest' }); this.padN = things(box).indexOf(q.e); this.padIn = box; sfx('tick');
  },
  padPress(box) { const at = this.padAt(box); if (!at) return this.padStay(box); if (/^(text|password|number|)$/.test(at.type || 'x')) return; at.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true, view: window })); },
  padScroll(box, v) { const s = [...box.querySelectorAll('.scroll,.body'), box].find((e) => e.scrollHeight > e.clientHeight + 4 && getComputedStyle(e).overflowY !== 'visible'); if (s) s.scrollTop += v * 14; },
  padCaps() { this.g.r.useCap = glyph('x', this.g.padSony); [...this.bar.children].forEach((s, i) => { const [m, k] = padSlot(i); s.querySelector('.key').textContent = `${m === 'both' ? `${glyph('lt', this.g.padSony)}+${glyph('rt', this.g.padSony)}` : glyph(m, this.g.padSony)} ${glyph(k, this.g.padSony)}`; }); this.refresh('controls'); },
  padInfo() {
    const y = this.g.padSony, k = (q) => glyph(q, y), T = [['Left stick', 'Walk'], [k('a'), 'Attack, pull in a fish, go on, press the button'], [k('x'), 'Pick up, gather or talk'], [`${k('y')}, ${k('rb')}, ${k('lb')}`, 'Next and last target'], ['Right stick', 'Look at whoever stands that way; scroll in a window'], [k('b'), 'Jump aside; close'], [`${k('lt')} and a button`, 'Slots 1 to 8'], [`${k('rt')} and a button`, 'Slots 9 to 16'], [`Both and ${k('x')}, ${k('y')}`, 'Slots 17 and 18'], ['↑ ← → ↓', 'Hero, Bag, Skills, Quests. In a window: from button to button'], ['↑ and ↓ in a vault', 'Use the tool, next tool'], ['Start, Back', 'Menu, Map'], ['Press a stick', 'Left: sit. Right: mount']];
    return h('section', { class: 'padinfo' }, h('h4', {}, 'Gamepad'), h('p', { class: 'mut' }, this.g.padWas ? 'There is one here, and it is ready.' : 'Plug one in, or pair it, and press any button.'), h('dl', { class: 'keys' }, T.map(([a, b]) => [h('dt', {}, a), h('dd', {}, b)])), h('label', { class: 'chk' }, h('input', { type: 'checkbox', checked: this.set.rumble !== false, onchange: (e) => { this.set.rumble = e.target.checked; store.set('hs.settings', this.set); if (e.target.checked) this.g.buzz(0.6); } }), 'Shake when I am hit'));
  },
});
