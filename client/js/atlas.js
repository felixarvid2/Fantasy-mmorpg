// The known world, as a painted map: where you have been, where people want you, and which places suit your level.
import { MAPS } from '../shared/maps.js';
import { QUESTS } from '../shared/quests.js';
import { whereTo } from '../shared/way.js';
import { canvas, atlasArt } from './assets.js';
import { MAP_POS, ATLAS } from './data.js';
import { sfx } from './audio.js';

const [W, H] = ATLAS, IDS = Object.keys(MAP_POS);
const bossOf = (M) => M.bossMob || (M.boss && M.boss[2]);
const suits = (M, l) => (!M.lv ? '' : l < M.lv[0] - 4 ? 'hard' : l > M.lv[1] + 3 ? 'easy' : 'fit');

export const atlasUi = ({ h, btn }) => ({
  // Everything unseen lies under a grey haze; the place that is chosen gets a golden edge.
  atlasPaint(c, art, sel) {
    const seen = new Set(this.g.me.visited), near = new Set(IDS.filter((k) => !seen.has(k) && MAPS[k].portals.some((p) => seen.has(p.to)))), g = c.getContext('2d'), d = g.createImageData(W, H), P = d.data, { px, id } = art, s = IDS.indexOf(sel);
    for (let y = 0, i = 0; y < H; y++) for (let x = 0; x < W; x++, i++) {
      const o = id[i], j = i * 4, k = o < 255 ? IDS[o] : null; let r = px[j], a = px[j + 1], b = px[j + 2];
      if (k && !seen.has(k)) { const l = r * 0.3 + a * 0.55 + b * 0.15, f = near.has(k) ? 0.45 : 0.78, t = 0.2 + (l / 255) * 0.42; r += (t * 205 - r) * f; a += (t * 214 - a) * f; b += (t * 262 - b) * f; if (!near.has(k) && ((x + y * 2) & 7) === 0) { r += 10; a += 10; b += 14; } }
      if (o === s && (id[i - 1] !== s || id[i + 1] !== s || id[i - W] !== s || id[i + W] !== s)) { r = 255; a = 226; b = 130; }
      P[j] = r; P[j + 1] = a; P[j + 2] = b; P[j + 3] = 255;
    }
    g.putImageData(d, 0, 0);
  },
  // which quests are waiting in each area: { map: { '!': [ids], '?': [ids] } }
  atlasQuests() {
    const g = this.g, out = {}; for (const id of Object.keys(QUESTS)) { const s = this.qstate(id), q = QUESTS[id]; if (!s || (s === 'avail' && (q.repeat || q.join) && !q.calling)) continue; const w = whereTo(id, s, g.me.quests[id], g.mapId); if (w && MAP_POS[w.to]) ((out[w.to] = out[w.to] || {})[s === 'avail' ? '!' : '?'] = (out[w.to][s === 'avail' ? '!' : '?'] || [])).push(id); }
    return out;
  },
  w_world() {
    const g = this.g, me = g.me, sel = MAP_POS[this.mapSel] ? this.mapSel : MAP_POS[g.mapId] ? g.mapId : 'haven', M = MAPS[sel], Q = this.atlasQuests(), pick = (k) => { sfx('click'); this.mapSel = k; this.atlasAt = k; this.refresh('world'); };
    if (!this.atlasC) { this.atlasC = canvas(W, H); this.atlasC.className = 'sheet'; } const key = `${sel}|${me.visited.length}`; if (this.atlasKey !== key) atlasArt().then((art) => { this.atlasKey = key; this.atlasPaint(this.atlasC, art, sel); }).catch(() => {});
    const tag = (k) => { const m = MAPS[k], q = Q[k] || {}, seen = me.visited.includes(k), n = (q['!'] || []).length, a = (q['?'] || []).length; return h('button', { type: 'button', class: `place ${suits(m, me.level)} ${k === sel ? 'on' : ''} ${seen ? '' : 'fog'} ${m.lv ? '' : 'town'}`, style: `left:${MAP_POS[k][0] * 2}px;top:${MAP_POS[k][1] * 2 + 14}px`, 'aria-label': `${m.name}${m.lv ? `, level ${m.lv[0]} to ${m.lv[1]}` : ''}${n ? `, ${n} new quests` : ''}`, onclick: () => pick(k) }, k === g.mapId && h('i', { class: 'you' }, 'You'), h('b', {}, m.name), m.lv && h('small', {}, `${m.lv[0]}-${m.lv[1]}`), a > 0 && h('em', { class: 'act' }, '?'), n > 0 && h('em', {}, n > 1 ? `! ${n}` : '!')); };
    const box = h('div', { class: 'atlas scroll', tabindex: -1, onpointerdown: (e) => { if (e.pointerType !== 'mouse' || e.target.closest('button')) return; const x = e.clientX + box.scrollLeft, y = e.clientY + box.scrollTop, mv = (v) => { box.scrollLeft = x - v.clientX; box.scrollTop = y - v.clientY; }, up = () => { removeEventListener('pointermove', mv); removeEventListener('pointerup', up); }; addEventListener('pointermove', mv); addEventListener('pointerup', up); } }, h('div', { class: 'ground' }, this.atlasC, IDS.map(tag)));
    const at = this.atlasAt === undefined ? sel : this.atlasAt; if (at) requestAnimationFrame(() => { box.scrollTo({ left: MAP_POS[at][0] * 2 - box.clientWidth / 2, top: MAP_POS[at][1] * 2 - box.clientHeight / 2 }); this.atlasAt = null; });
    const fit = IDS.filter((k) => MAPS[k].lv && suits(MAPS[k], me.level) === 'fit').sort((a, b) => Math.abs((MAPS[a].lv[0] + MAPS[a].lv[1]) / 2 - me.level) - Math.abs((MAPS[b].lv[0] + MAPS[b].lv[1]) / 2 - me.level)).slice(0, 4), here = ['?', '!'].flatMap((k) => ((Q[sel] || {})[k] || []).sort((a, b) => QUESTS[b].lv - QUESTS[a].lv)), mobs = [...Object.keys(M.mobs || {}), bossOf(M)].filter(Boolean);
    return [h('div', { class: 'fits' }, h('span', {}, `For level ${me.level}`), fit.map((k) => h('button', { type: 'button', class: k === sel ? 'on' : '', onclick: () => pick(k) }, MAPS[k].name))), box,
      h('div', { class: 'area' }, h('div', {}, h('h3', {}, M.name, sel === g.mapId && h('span', {}, 'You are here')), h('p', { class: 'mut' }, M.lv ? `Level ${M.lv[0]} to ${M.lv[1]}. ` : '', M.portals.length ? `Roads to ${M.portals.filter((p) => MAP_POS[p.to]).map((p) => MAPS[p.to].name).join(', ')}.` : 'No road leads here.'), sel !== g.mapId && M.portals.length > 0 && btn('Show me the way', () => this.showPlace(sel), 'sm pri')),
        here.length > 0 && h('ul', { class: 'wants' }, here.slice(0, 5).map((id) => h('li', {}, h('button', { type: 'button', title: 'Show me the way', onclick: () => { this.showWay(id); this.close('world', true); } }, h('em', { class: me.quests[id] ? 'act' : '' }, me.quests[id] ? '?' : '!'), QUESTS[id].name, h('small', {}, `Lv ${QUESTS[id].lv}`)))), here.length > 5 && h('li', { class: 'mut' }, `and ${here.length - 5} more`)),
        this.oddRow(sel), this.strayRow(sel), mobs.length > 0 && h('div', { class: 'mobrow' }, mobs.map((k) => this.mobTile(k))))];
  },
});
