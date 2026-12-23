// Start-up: loading, account screens, character select and creation, main loop.
import { loadWorld, heroSheet, A } from './assets.js';
import { unlock, sfx, play } from './audio.js';
import { Online, Solo, store } from './net.js';
import { Game } from './game.js';
import { UI, h, figure } from './ui.js';
import { LINES, LINE_IDS, HAIR_COLORS, DYE_COLORS, formName } from '../shared/classes.js';
import { MAPS, buildMap } from '../shared/maps.js';
import { MOBS } from '../shared/monsters.js';

const $ = (s) => document.querySelector(s), solo = document.documentElement.dataset.mode === 'solo';
const root = $('#ui'), front = h('div', { class: 'front' }), ui = new UI(root); let game, chars = [], slots = 4, authed = '', playingAs = null, view = '', lost = null, auto = null;
const sess = { get() { try { return sessionStorage.getItem('hs.t'); } catch { return null; } }, set(v) { try { v ? sessionStorage.setItem('hs.t', v) : sessionStorage.removeItem('hs.t'); } catch { /* blocked */ } } };
const HAIRC = ['#7a4a30', '#e8bf5a', '#2e2c40', '#c03a3a', '#d5dae6', '#4a8be0', '#6fd8a8', '#9a62d8'], DYEC = ['', '#cf3f3f', '#e0952e', '#6f9a3a', '#2fa39a', '#3a62d0', '#8a4ad0', '#e0709a'];
const make = { line: 'vanguard', sex: 'm', hair: 0, dye: 0, name: '' };

function message(m) {
  if (m.t === 'b') return game.batch(m.m);
  if (m.t === 'open') { if (lost) { lost.remove(); lost = null; } const t = sess.get(); if (t) game.send({ t: 'resume', token: t }); else show('login'); }
  else if (m.t === 'closed') { const was = playingAs; game.reset(); ui.show(false); if (m.kicked) { auto = null; playingAs = null; backdrop(); show('login'); say('This character was opened somewhere else.'); return; } auto = was; if (!lost) { lost = h('div', { class: 'lost' }, 'Connection lost. Reconnecting…'); root.append(lost); } }
  else if (m.t === 'auth') { sess.set(m.token); authed = m.name; } else if (m.t === 'expired') { sess.set(null); auto = null; backdrop(); show('login'); }
  else if (m.t === 'chars') { chars = m.c; slots = m.slots; if (auto) { playingAs = auto; auto = null; game.send({ t: 'enter', name: playingAs }); return; } show(chars.length ? 'select' : 'create'); }
  else if (m.t === 'enter') { front.hidden = true; game.reset(); ui.show(true); } else if (m.t === 'err') { sfx('bad'); say(m.m); if (view === 'select' && playingAs) playingAs = null; }
}
const say = (t) => { const e = front.querySelector('.err'); if (e) { e.textContent = t; } };
function enter(name) { playingAs = name; game.send({ t: 'enter', name }); }
ui.onLogout = () => { playingAs = null; game.send({ t: 'logout' }); game.reset(); ui.show(false); backdrop(); };

function show(v) { view = v; front.hidden = false; front.replaceChildren(...[SCREENS[v]()].flat()); front.dataset.v = v; }
const title = () => h('h1', { class: 'logo' }, 'Hollowstar', h('span', {}, 'Online'));
const SCREENS = {
  loading: () => [title(), h('div', { class: 'load' }, h('i', { id: 'loadbar' }))],
  login() {
    let mode = 'login'; const u = h('input', { name: 'u', autocomplete: 'username', required: true, maxLength: 20, 'aria-label': 'Account name', placeholder: 'Account name' }), p = h('input', { name: 'p', type: 'password', autocomplete: 'current-password', required: true, minLength: 8, 'aria-label': 'Password', placeholder: 'Password' }), go = h('button', { class: 'btn pri wide' }, 'Log in'), sw = h('button', { type: 'button', class: 'link', onclick: () => { mode = mode === 'login' ? 'register' : 'login'; go.textContent = mode === 'login' ? 'Log in' : 'Create account'; sw.textContent = mode === 'login' ? 'New here? Create an account' : 'I already have an account'; p.autocomplete = mode === 'login' ? 'current-password' : 'new-password'; say(''); } }, 'New here? Create an account');
    return [title(), h('form', { class: 'panel login', onsubmit: (e) => { e.preventDefault(); unlock(); say(''); game.send({ t: mode, u: u.value.trim(), p: p.value }); } }, u, p, h('p', { class: 'err', role: 'alert' }), go, sw)];
  },
  select() {
    return [title(), h('div', { class: 'panel select' }, h('div', { class: 'chars' }, chars.map((c) => h('div', { class: 'char' }, h('button', { type: 'button', class: 'go', onclick: () => { unlock(); sfx('good'); enter(c.name); } }, figure(() => heroSheet(c.line, c.tier, c.sex, c.hair, c.dye), 'idle1', 132, 1.7, 0.94), h('b', {}, c.name), h('span', {}, formName(c.line, c.tier)), h('small', {}, `Level ${c.level} · ${MAPS[c.map].name}`)), delBtn(c))), chars.length < slots && h('div', { class: 'char' }, h('button', { type: 'button', class: 'go new', onclick: () => { unlock(); sfx('click'); show('create'); } }, h('i', {}, '+'), h('b', {}, 'New character')))), h('p', { class: 'err', role: 'alert' }), !solo && h('button', { type: 'button', class: 'link', onclick: () => { sess.set(null); location.reload(); } }, `Log out ${authed}`))];
  },
  create() {
    const L = LINES[make.line], redo = () => show('create'), look = (t) => () => heroSheet(make.line, t, make.sex, make.hair, make.dye), name = h('input', { value: make.name, maxLength: 16, placeholder: 'Name', 'aria-label': 'Character name', autocomplete: 'off', required: true, oninput: (e) => { make.name = e.target.value; } });
    const sw = (k, cols, names) => h('div', { class: 'sws', role: 'group', 'aria-label': k }, cols.map((c, i) => h('button', { type: 'button', class: make[k] === i ? 'on' : '', style: `--c:${c || L.color}`, title: names[i], 'aria-label': names[i], onclick: () => { make[k] = i; sfx('click'); redo(); } })));
    return [h('form', { class: 'panel create', onsubmit: (e) => { e.preventDefault(); unlock(); say(''); game.send({ t: 'create', ...make, name: make.name.trim() }); make.sent = true; } }, h('h2', {}, 'Choose your calling'), h('div', { class: 'classes' }, LINE_IDS.map((l) => h('button', { type: 'button', class: l === make.line ? 'on' : '', style: `--c:${LINES[l].color}`, onclick: () => { make.line = l; unlock(); sfx('click'); redo(); } }, figure(() => heroSheet(l, 1, make.sex, l === make.line ? make.hair : LINE_IDS.indexOf(l) % 8, l === make.line ? make.dye : 0), 'idle1', 84, 1, 0.92), h('b', {}, LINES[l].forms[0])))),
      h('div', { class: 'evo' }, [1, 2, 3].map((t) => h('div', {}, figure(look(t), 'idle1', 150, 1.7, 0.94), h('b', {}, L.forms[t - 1]), h('small', {}, L.lore[t - 1])))), h('p', { class: 'blurb' }, L.blurb), h('div', { class: 'opts2' }, h('div', { class: 'tabs' }, [['m', 'Body A'], ['f', 'Body B']].map(([k, t]) => h('button', { type: 'button', class: make.sex === k ? 'on' : '', onclick: () => { make.sex = k; sfx('click'); redo(); } }, t))), h('label', {}, 'Hair', sw('hair', HAIRC, HAIR_COLORS)), h('label', {}, 'Outfit', sw('dye', DYEC, DYE_COLORS))), h('div', { class: 'row' }, name, h('button', { class: 'btn pri' }, 'Begin'), chars.length > 0 && h('button', { class: 'btn', type: 'button', onclick: () => show('select') }, 'Back')), h('p', { class: 'err', role: 'alert' }))];
  },
};
function delBtn(c) { let sure = 0; const b = h('button', { type: 'button', class: 'link', onclick: () => { if (sure) game.send({ t: 'remove', name: c.name }); else { sure = 1; b.textContent = 'Delete forever?'; setTimeout(() => { sure = 0; b.textContent = 'Delete'; }, 3000); } } }, 'Delete'); return b; }

// The town (or a random area) lives behind the menus.
function backdrop() {
  const m = buildMap('haven'), g = game; g.r.setMap(m); g.pos = { x: 31, y: 34 }; g.playing = false; g.ents.clear(); let id = -1; for (const n of m.npcs) g.ents.set(id, { i: id--, k: 'n', npc: n.id, n: n.name, s: n.sprite, x: n.x + 0.5, y: n.y + 0.5, d: n.d, fade: 1, st: [], at: 0 });
  LINE_IDS.forEach((l, i) => { const a = (i / 6) * 6.283 + 0.4; g.ents.set(id, { i: id--, k: 'p', l, tr: 1 + (i % 3), sx: i % 2 ? 'f' : 'm', h: i, dy: 0, n: '', x: 30.5 + Math.cos(a) * 4.4, y: 31.5 + Math.sin(a) * 4.4, d: (i * 3) % 8, fade: 1, st: [], at: 0, hp: 1, mx: 1 }); });
}
let last = performance.now();
function loop(now) { const dt = Math.min(0.1, (now - last) / 1000); last = now; if (!game.playing) { const t = now / 1000; game.pos = { x: 30.5 + Math.sin(t * 0.07) * 6, y: 33.5 + Math.cos(t * 0.09) * 5 }; game.my = null; } try { game.update(dt); game.draw(dt); } catch (e) { console.error(e); } requestAnimationFrame(loop); }

async function start() {
  root.append(front); show('loading'); await Promise.all([loadWorld((f) => { const b = $('#loadbar'); if (b) b.style.width = `${f * 100}%`; }), document.fonts ? Promise.race([document.fonts.load('700 14px "Chakra Petch"'), new Promise((r) => setTimeout(r, 2500))]).catch(() => {}) : 0]);
  game = new Game({ send() {} }, $('#scene'), $('#over')); ui.attach(game); front.remove(); root.append(front); backdrop(); play('town'); addEventListener('pointerdown', unlock); addEventListener('keydown', unlock); requestAnimationFrame(loop); if (!solo) show('login'); game.net = solo ? new Solo(message) : new Online(message); window.HS = { game, ui, A, MOBS };
}
start().catch((e) => { console.error(e); front.replaceChildren(title(), h('p', { class: 'panel' }, 'The game could not load. Reload the page to try again.')); });
