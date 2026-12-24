// The Haven Gazette, set in type: your own picture on the front page, and a story that was written round it.
import { STORIES, STORY_IDS } from '../shared/press.js';
import { npcSheet, canvas } from './assets.js';
import { store } from './net.js';
import { sfx } from './audio.js';

const DAYS = ['Moonday', 'Tuesday', 'Windsday', 'Thornsday', 'Fryday', 'Starday', 'Sunday'];
const shelf = (g) => `hs.press.${g.me.name}`;
export const pressGame = {
  on_press(m) {
    const U = this.ui, was = JSON.stringify(this.press || 0); this.press = { got: m.got, ok: m.ok || (this.press && this.press.ok) || [] }; const news = JSON.stringify(this.press) !== was; if (news && this.photo && U.phBar && this.photo.tab === 'Press') U.photoBar();
    if (m.out) { if (this.plate) { const S = store.get(shelf(this)) || {}; S[m.out] = this.plate; store.set(shelf(this), S); this.plate = null; } U.photoOff(); sfx('evolve'); U.paper = m.out; U.payday = m.cr; U.open('press', 'The Haven Gazette'); U.refresh('press'); U.banner('Extra! Extra!', STORIES[m.out].head); } else if (news) U.refresh('press');
  },
  makePlate() { // what the camera sees now, without frame and caption, small enough to keep
    const r = this.r, k = Math.min(r.W / 4, r.H / 3), w = k * 4, q = k * 3, c = canvas(480, 360), g = c.getContext('2d'); g.imageSmoothingEnabled = false; g.drawImage(r.cv, (r.W - w) / 2, Math.max(0, (r.H - q) / 2 - 6), w, q, 0, 0, 480, 360); return c.toDataURL('image/jpeg', 0.82);
  },
};
export const pressUi = ({ h, btn, figure }) => ({
  pressTab() { // in photo mode
    const g = this.g, P = g.press || { got: {}, ok: [] }, left = STORY_IDS.filter((k) => !P.got[k] && g.me.level >= STORIES[k].lv); if (!left.length) return [h('p', {}, 'The editor has got nothing for you at the moment. Come back when you have been further.')];
    const ok = left.filter((k) => P.ok.includes(k)); return [ok.length ? ok.map((k) => h('div', { class: 'ph-story' }, h('span', {}, STORIES[k].brief.split('. ')[0].replace(/\.$/, '')), h('button', { type: 'button', class: 'btn sm pri', onclick: () => { g.plate = g.makePlate(); this.send({ t: 'press', a: 'send', k }); } }, 'Send to the Gazette'))) : h('p', {}, `The Gazette wants ${left.length} more picture${left.length === 1 ? '' : 's'}, and this is not one of them yet. Editor Quillfeather in Haven has got the list.`)];
  },
  pressAt(n, o) { if (n.role === 'press') { const g = this.g, got = (g.press && g.press.got) || {}, left = STORY_IDS.filter((k) => !got[k] && g.me.level >= STORIES[k].lv).length; o('Assignments and back issues', left ? `${left} picture${left === 1 ? '' : 's'} wanted` : 'Nothing new today', () => { this.paper = null; this.send({ t: 'press', a: 'see' }); this.close('npc', true); this.open('press', 'The Haven Gazette'); }); } },
  sheetOf(k) {
    const g = this.g, S = STORIES[k], n = g.press.got[k] || 1, pic = (store.get(shelf(g)) || {})[k], words = S.text.split(' '), half = Math.ceil(words.length / 2);
    return h('article', { class: `gazette ${S.ad ? '' : 'bare'}` }, h('div', { class: 'mast' }, h('h2', {}, 'The Haven Gazette'), h('p', {}, h('span', {}, `No. ${400 + n * 7}`), h('span', {}, `${DAYS[n % 7]}, late edition`), h('span', {}, 'One credit'))), h('h3', {}, S.head), h('p', { class: 'sub' }, S.sub), pic ? h('img', { src: pic, alt: `Your photograph for "${S.head}"`, width: 480, height: 360 }) : h('div', { class: 'nopic' }, 'The plate for this picture is at another printer\'s. (Pictures stay on the device that took them.)'), h('p', { class: 'by' }, `Picture: ${g.me.name}`), h('div', { class: 'cols' }, h('p', {}, words.slice(0, half).join(' ')), h('p', {}, words.slice(half).join(' '))), S.ad && h('p', { class: 'smallad' }, S.ad));
  },
  w_press() {
    const g = this.g, P = g.press; if (!P) return [h('p', { class: 'mut' }, 'The ink is still wet.')];
    if (this.paper) return [this.payday ? h('p', { class: 'mut' }, `The editor pays you ${this.payday.toLocaleString('en-US')} credits, in very small coins.`) : null, h('div', { class: 'scroll gzscroll' }, this.sheetOf(this.paper)), h('div', { class: 'row' }, btn('All pages', () => { this.paper = null; this.payday = 0; this.refresh('press'); }), btn('Good', () => { this.paper = null; this.payday = 0; this.close('press'); }, 'pri'))];
    const plates = store.get(shelf(g)) || {}, done = STORY_IDS.filter((k) => P.got[k]).sort((a, b) => P.got[a] - P.got[b]), todo = STORY_IDS.filter((k) => !P.got[k] && g.me.level >= STORIES[k].lv), later = STORY_IDS.length - done.length - todo.length;
    return [h('div', { class: 'talk' }, figure(() => npcSheet('editor'), 'idle1', 90, 1.4, 0.95), h('p', {}, todo.length ? 'Here is what I need. Go there, open the camera, and look under Press. If it is in the picture, the picture is in the paper.' : later ? 'You have done all of it! Go and see more of the world. I shall think of something.' : 'That is every page. I have never had every page before. What do I do NOW?')), todo.length > 0 && h('ul', { class: 'briefs scroll' }, todo.map((k) => h('li', {}, STORIES[k].brief))), h('div', { class: 'row' }, btn('Open the camera', () => { this.close('press', true); this.photoOn(); if (g.photo) { g.photo.tab = 'Press'; this.photoBar(); } }, 'pri')), done.length > 0 && h('h4', {}, `Back issues: ${done.length} of ${STORY_IDS.length}`), h('div', { class: 'issues' }, done.map((k) => h('button', { type: 'button', onclick: () => { this.paper = k; this.payday = 0; sfx('open'); this.refresh('press'); } }, plates[k] ? h('img', { src: plates[k], alt: '', width: 96, height: 72 }) : h('i', {}), h('b', {}, STORIES[k].head)))), later > 0 && h('p', { class: 'mut' }, `${later} more when you have seen more of the world.`)];
  },
});
