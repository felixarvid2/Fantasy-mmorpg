// The casebook of Inspector Moth: nine pages, a stamp on each, and something on the back that is written in the dark.
import { TALES } from '../shared/tales/index.js';
import { MAPS } from '../shared/maps.js';
import { A, npcSheet, canvas } from './assets.js';
import { mug } from './faces.js';

// who was there, what lay about, what the inspector thinks of it, and what stands on the last page
export const CASES = {
  jam: [['potts', 'basil', 'gran'], ['jar', 'button', 'spoon', 'dust'], 'Suspect: a goat. Mrs. Potts says that she has not got a goat. That is what they ALL say.', 'The wick of a porch lamp. Warm. Is this her? No. Too small.'],
  walkout: [['lind', 'saw'], ['moons', 'barrow', 'map', 'gloves', 'dust'], 'The tree was tired of standing. I know how it feels. The goat had nothing to do with it, this time.', 'One jar of fireflies. They sang. Is this her? No. Too many.'],
  twice: [['pell', 'osk', 'nils'], ['plug', 'plank', 'policy', 'dust'], 'There was a handle, and I pulled it. That is called police work. The duck is still lying about something.', 'The mast lamp from a ferry. It rocks. Is this her? No. Too wet.'],
  lightsout: [['agaric', 'spore', 'umbra'], ['brooch', 'shell', 'tin', 'snuff', 'dust'], 'The great-aunt is innocent. She has been dead for eighty years, and has got an alibi for all of them.', 'The big one, over the table. I only put my hands round it. Is this her? No. Too near.'],
  onestep: [['silas', 'zahra'], ['plaster', 'sandwich', 'slip', 'dust'], 'I questioned a statue for an hour. She did not deny it once. I have never been so close to an arrest.', 'The lamp in a tent. It smelt of sand. Is this her? No. Too yellow.'],
  iceguest: [['isidor', 'runa'], ['rope', 'ring', 'diary', 'dust'], 'The victim complained about the breakfast. That is unusual, for a murder. I have put a question mark.', 'It stood on a ridge, and it was waiting for somebody. I thought that it was for me. Is this her? No.'],
  twobells: [['klang1', 'klang2'], ['mould1', 'mould2', 'clap', 'dust'], 'Both of them did it. Neither of them did it. It was their mother. She has got an alibi as well.', 'The lantern in the loft. It was humming. Is this her? No. Too low.'],
  northstar: [['stella', 'clerk'], ['hook', 'form', 'star0', 'dust'], 'I would rather not write anything about this one.', 'So high up. So white. I was SURE. It weighed almost nothing. Is this her? ...'],
  company: [['moth'], ['shelf', 'hat', 'star', 'dust'], 'Suspect: a goat.', ''],
};
export const CASE_IDS = Object.keys(CASES), NUMBER = ['One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine'];

export const placeOf = (id) => Object.keys(MAPS).find((m) => (MAPS[m].npcs || []).some((q) => q.id === id)); // where somebody lives

function exhibit(k) { // a small thing in a square of felt
  const f = A.props[`ca_${k}`]; if (!f) return null; const c = canvas(44, 44), g = c.getContext('2d'), z = Math.min(40 / f[2], 40 / f[3]), s = z >= 1 ? Math.min(2, Math.floor(z)) : z; g.imageSmoothingEnabled = false; g.drawImage(A.propImg, f[0], f[1], f[2], f[3], Math.round((44 - f[2] * s) / 2), Math.round((44 - f[3] * s) / 2), Math.round(f[2] * s), Math.round(f[3] * s)); return c;
}

export const caseUi = ({ h, btn }) => ({
  casesDone() { const x = (this.g.ext && this.g.ext.tale) || {}; return CASE_IDS.filter((k) => x[k]).length; },
  caseRow() { const x = (this.g.ext && this.g.ext.tale) || {}, n = this.casesDone(); return h('div', { class: 'casetag' }, h('button', { type: 'button', onclick: () => this.open('casebook', 'The casebook') }, h('b', {}, 'The casebook of Inspector Moth'), h('span', {}, x.company ? 'All nine cases are closed' : n ? `${n} of 9 cases closed` : 'Nine cases. The first one is about jam'))); },
  w_casebook() {
    const g = this.g, x = (g.ext && g.ext.tale) || {}, back = !!x.northstar, all = !!x.company, next = CASE_IDS.find((k) => !x[k]);
    return [
      h('p', { class: 'mut' }, all ? 'Every light has gone back to where it was. There is one nail left on the wall, and your hat hangs on it.' : back ? 'You have looked at the last page of every case. The writing leans over, as if it had been written in the dark.' : 'He lets you carry it. There is something written on the back of every page, but it is too faint to read.'),
      h('div', { class: 'scroll casebook' }, CASE_IDS.map((k, i) => {
        const T = TALES[k], C = CASES[k], done = x[k], n = Object.keys(done || {}).length, on = k === next, to = placeOf(T.npc), at = MAPS[to], low = g.me.level < T.lv;
        if (!done) return h('article', { class: `case shut ${on ? 'next' : ''}` }, h('i', { class: 'no' }, NUMBER[i]), h('div', {}, h('b', {}, on ? T.name : 'A clean page'), h('p', {}, on ? `${this.npcName(T.npc)}${at ? `, ${at.name}` : ''}. ${low ? `From level ${T.lv}.` : 'They are waiting for somebody with a notebook.'}` : `Level ${T.lv}`), on && at && !low && btn('Show me the place', () => { this.close('casebook', true); this.showPlace(to); }, 'sm')));
        return h('article', { class: 'case' }, h('i', { class: 'no' }, NUMBER[i]), h('div', {}, h('b', {}, T.name), h('div', { class: 'row who' }, C[0].map((s) => mug({ s: `ca_${s}` }, () => npcSheet(`ca_${s}`))), h('span', { class: 'felt' }, C[1].map(exhibit))), h('p', { class: 'hand' }, C[2]), back && C[3] && h('p', { class: 'hand lean' }, C[3]), all && !C[3] && h('p', { class: 'hand lean' }, x.company.moon ? 'It is her. She was there the whole time.' : 'It is warm here. Somebody has put the kettle on.'), h('small', {}, `${n} of ${T.ends.length} endings`)), h('span', { class: 'sealed' }, 'Closed'));
      })),
    ];
  },
});
