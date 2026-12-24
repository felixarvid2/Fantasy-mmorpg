// The house with twelve windows, on the square in Haven and on a sheet of paper: which of them are burning, and who lives behind them.
import { TALES, PANE_IDS } from '../shared/tales/index.js';
import { HOUSE, nextPane } from '../shared/panes.js';
import { A, canvas, npcSheet, monsterSheet } from './assets.js';
import { mug } from './faces.js';

// where the panes are in the picture of the house: x, y, and the far corner
export const PANES = [[31, 148, 46, 174], [66, 163, 80, 190], [111, 162, 124, 189], [144, 147, 157, 173], [35, 108, 50, 136], [68, 128, 83, 158], [109, 128, 124, 155], [144, 111, 158, 137], [30, 78, 46, 105], [65, 93, 79, 119], [111, 92, 124, 118], [144, 75, 157, 102]];
// who opens, and what one can say about them on the back of a drawing
export const HOMES = [
  [['tw_osvald', 'tw_edda'], 'He cooks. She fetches the salt.'], [['tw_pim', 'b:tw_under'], 'One of them lives on top of the bed. It was decided by drawing lots.'], [['tw_tack', 'tw_reed'], 'There is a wall in here. One can hear it from the street.'], [['p:tw_bowl'], 'He would be glad to see you again. He would be glad every time.'],
  [['tw_nan', 'b:cat'], 'She is asleep. She will tell you so herself.'], [['tw_bobbin'], 'Six kittens, and as far as anybody knows only the one ball of wool.'], [['tw_hobson'], 'He has polished the window from the inside. And the frame. And the view.'], [['tw_quire'], 'Quiet! He has got to chapter two.'],
  [['tw_mira'], 'Every evening at seven. There is one seat free, between two rabbits.'], [['tw_juno', 'tw_bert'], 'If you have anything to carry, do not go past there.'], [['tw_dorrit'], 'Go quietly past this one. All of them have JUST gone off.'], [['tw_otti'], 'She draws. If you look closely, there is something new every time.'],
];
const has = (x, i) => !x || !!x[PANE_IDS[i]];

// the lights that this hero has lit, over the dark house in the square
export function drawPanes(r, x, X, Y) {
  const f = A.props.tw_house1, g = r.g; if (!f) return; const all = !x || !!x.pane13;
  PANES.forEach((q, i) => { if (!has(x, i)) return; const [a, b, c, d] = q; g.drawImage(A.propImg, f[0] + a, f[1] + b, c - a, d - b, X + f[4] + a, Y + f[5] + b, c - a, d - b); r.lights.push([X + f[4] + (a + c) / 2, Y + f[5] + (b + d) / 2, (all ? 62 : 48) * (0.35 + 0.65 * r.sky.night) * (0.95 + Math.sin(r.t * 2.3 + i * 1.9) * 0.05), '#ffc86a']); });
  if (all) for (let i = 0; i < 5; i++) { const q = (r.t * 0.16 + i / 5) % 1; g.globalAlpha = (1 - q) * 0.45; g.fillStyle = '#f4efe6'; const z = 4 + Math.round(q * 6); g.fillRect(Math.round(X + 34 + Math.sin(i * 2 + r.t * 0.8) * 7 * q - z / 2), Math.round(Y - 206 - q * 46), z, z); g.globalAlpha = 1; }
}

function picture(x) { // the house as it looks tonight
  const f = A.props.tw_house0, l = A.props.tw_house1, c = canvas(190, 258), g = c.getContext('2d'); if (!f || !l) return c; g.imageSmoothingEnabled = false; g.drawImage(A.propImg, f[0], f[1], f[2], f[3], 0, 0, f[2], f[3]); PANES.forEach(([a, b, p, q], i) => { if (has(x, i)) g.drawImage(A.propImg, l[0] + a, l[1] + b, p - a, q - b, a, b, p - a, q - b); }); return c;
}
const thing = (k) => { const f = A.props[k], c = canvas(70, 75), g = c.getContext('2d'); if (f) { g.imageSmoothingEnabled = false; const z = Math.min(2, 66 / f[2], 71 / f[3]); g.drawImage(A.propImg, f[0], f[1], f[2], f[3], Math.round(35 - (f[2] * z) / 2), Math.round(73 - f[3] * z), Math.round(f[2] * z), Math.round(f[3] * z)); } c.className = 'mugshot2'; return c; };
const face = (k) => (k.startsWith('p:') ? thing(k.slice(2)) : k.startsWith('b:') ? mug({ b: k.slice(2) }, () => monsterSheet(k.slice(2))) : mug({ s: k }, () => npcSheet(k)));

export const paneUi = ({ h, btn }) => ({
  panesLit() { const x = (this.g.ext && this.g.ext.tale) || {}; return PANE_IDS.filter((k) => x[k]).length; },
  paneCan() { const e = this.g.ext; return !!e && this.g.me.level >= HOUSE.lv && !!nextPane({ x2: e }) && (this.panesLit() === 12 || !!e.pane || this.count('lampoil') > 0); },
  paneRow() { const x = (this.g.ext && this.g.ext.tale) || {}, k = this.panesLit(); return h('div', { class: 'casetag' }, h('button', { type: 'button', onclick: () => { this.paneAt = null; this.open('panes', 'The house with twelve windows'); } }, h('b', {}, 'The house with twelve windows'), h('span', {}, x.pane13 ? 'They are all at home' : k ? `${k} of 12 windows are lit` : 'On the square in Haven, from level 5'))); },
  panesAt(n, o) { if (n.role !== 'panes') return; const k = this.panesLit(), x = (this.g.ext && this.g.ext.tale) || {}; o('The house with twelve windows', x.pane13 ? 'They are all at home' : k === 12 ? 'All twelve are burning. There is only the door left' : k ? `${k} of 12 are burning` : 'Not one of them is burning', () => { this.paneAt = null; this.close('npc', true); this.open('panes', 'The house with twelve windows'); }); },
  w_panes() {
    const g = this.g, x = (g.ext && g.ext.tale) || {}, k = this.panesLit(), next = nextPane({ x2: g.ext || {} }), ni = PANE_IDS.indexOf(next), low = g.me.level < HOUSE.lv, oil = this.count('lampoil'), can = this.paneCan(); let at = this.paneAt; if (at == null) at = next === 'pane13' || x.pane13 ? 12 : ni; const look = (id) => () => { this.close('panes', true); this.send({ t: 'scene', a: 'start', id }); }, pick = (i) => () => { this.paneAt = i; this.refresh('panes'); };
    const pct = ([a, b, c, d]) => `left:${((a - 4) / 1.9).toFixed(2)}%;top:${((b - 4) / 2.58).toFixed(2)}%;width:${((c - a + 8) / 1.9).toFixed(2)}%;height:${((d - b + 8) / 2.58).toFixed(2)}%`;
    const wait = low ? `She lets nobody up the ladder before level ${HOUSE.lv}.` : g.ext && g.ext.pane ? 'She holds up her pole. There is oil in the can for one window tonight.' : oil ? `Her can is empty for tonight. But you have got ${oil === 1 ? 'a flask' : `${oil} flasks`} of lamp oil on you.` : 'Her can is empty for tonight. She fills it once a day. Monsters sometimes carry a flask of lamp oil. Bring her one, and she will light another window at once.';
    const side = () => {
      if (at === 12) return x.pane13 ? [h('b', {}, 'They are all at home'), h('p', {}, 'The door is not locked. There is a chair for you at the table, a little crooked, and coloured in with everything that was left.'), h('div', { class: 'row' }, btn('Go in again', look('pane13'), 'pri'))] : [h('b', {}, 'The Door'), h('p', {}, k === 12 ? 'All twelve are burning. Wilhelmina has taken her hat off. She has not moved for quite some time.' : 'There is no handle on it.'), k === 12 && btn('Go to the door with her', look('pane13'), 'pri')];
      const id = PANE_IDS[at], T = TALES[id], e = x[id]; if (!e) return at === ni ? [h('b', {}, `Window ${at + 1}`), h('p', {}, k ? 'It is dark in there. Something is moving.' : 'It stands here every winter, and all of the other times as well. Nobody has seen anybody go in. She lights a window with her pole, you climb up, and look in.'), h('p', { class: 'mut' }, wait), btn('Light it, and climb up', look(id), can ? 'pri' : '')] : [h('b', {}, `Window ${at + 1}`), h('p', {}, 'Dark. They have to be lit in order, she says. From the bottom, and to the right. She does not know why.')];
      const got = T.ends.filter((q) => e[q[0]]); return [h('b', {}, T.name), h('div', { class: 'row who' }, HOMES[at][0].filter((q) => q !== 'tw_edda' || e.candle).map(face)), h('p', {}, HOMES[at][1]), ...got.map((q) => h('p', { class: 'hand' }, h('em', {}, `${q[1]}. `), q[2])), h('div', { class: 'row' }, btn('Look in again', look(id), 'sm'), h('small', {}, `${got.length} of ${T.ends.length} endings`))];
    };
    return [h('div', { class: 'panes' }, h('div', { class: 'house' }, picture(x), PANES.map((q, i) => h('button', { type: 'button', class: `pane ${has(x, i) ? 'lit' : ''} ${i === ni ? 'next' : ''} ${i === at ? 'on' : ''}`, style: pct(q), 'aria-label': `Window ${i + 1}, ${has(x, i) ? TALES[PANE_IDS[i]].name : 'dark'}`, onclick: pick(i) })), h('button', { type: 'button', class: `pane ${at === 12 ? 'on' : ''} ${next === 'pane13' ? 'next' : ''}`, style: pct([112, 193, 132, 234]), 'aria-label': 'The door', onclick: pick(12) })), h('div', { class: 'side scroll' }, side()))];
  },
});
