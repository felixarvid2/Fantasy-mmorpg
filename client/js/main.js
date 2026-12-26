// Start-up: loading, account screens, character select and creation, main loop.
import { Pace } from '../shared/pace.js';
import { loadWorld, heroSheet, A } from './assets.js';
import { unlock, sfx, play } from './audio.js';
import { Online, Solo, store } from './net.js';
import { Game } from './game.js';
import { answer, canMeet, copyText, depart, invited, FAR, FAR_WHY } from './together.js';
import { UI, h, figure } from './ui.js';
import { gleam } from '../shared/gleam.js';
import { LINES, LINE_IDS, CALL, HAIR_COLORS, DYE_COLORS, formName, roadForms, formsOf, trOf } from '../shared/classes.js';
import { MAPS, buildMap } from '../shared/maps.js';
import { MOBS } from '../shared/monsters.js';

const $ = (s) => document.querySelector(s), solo = document.documentElement.dataset.mode === 'solo' || new URLSearchParams(location.search).has('alone');
const fade = h('div', { class: 'tourfade' }), root = $('#ui'), front = h('div', { class: 'front' }), ui = new UI(root); let game, chars = [], slots = 4, authed = '', playingAs = null, view = '', lost = null, auto = null;
const sess = { get() { try { return sessionStorage.getItem('hs.t'); } catch { return null; } }, set(v) { try { v ? sessionStorage.setItem('hs.t', v) : sessionStorage.removeItem('hs.t'); } catch { /* blocked */ } } };
const HAIRC = ['#7a4a30', '#e8bf5a', '#2e2c40', '#c03a3a', '#d5dae6', '#4a8be0', '#6fd8a8', '#9a62d8'], DYEC = ['', '#cf3f3f', '#e0952e', '#6f9a3a', '#2fa39a', '#3a62d0', '#8a4ad0', '#e0709a'];
let peek = ''; // the class somebody is looking at while they make a hero
const make = { line: 'novice', sex: 'm', hair: 0, dye: 0, name: '' };

function message(m) {
  if (m.t === 'b') return game.batch(m.m);
  if (m.t === 'open') { if (lost) { lost.remove(); lost = null; } const t = sess.get(); if (t) game.send({ t: 'resume', token: t }); else show('login'); }
  else if (m.t === 'closed') { const was = playingAs; game.reset(); ui.show(false); if (m.kicked) { auto = null; playingAs = null; backdrop(); show('login'); say('This character was opened somewhere else.'); return; } auto = was; if (!lost) { lost = h('div', { class: 'lost' }, h('div', {}, h('p', {}, 'Connection lost. Reconnecting…'), h('button', { type: 'button', class: 'link', onclick: () => { location.search = '?alone'; } }, 'Play alone on this device meanwhile'))); root.append(lost); } }
  else if (m.t === 'auth') { sess.set(m.token); authed = m.name; } else if (m.t === 'expired') { sess.set(null); auto = null; backdrop(); show('login'); }
  else if (m.t === 'chars') { chars = m.c; slots = m.slots; if (card && canMeet()) { fresh = ''; return show(chars.length ? 'visit' : 'create'); } if (fresh && chars.some((c) => c.name.toLowerCase() === fresh.toLowerCase())) return enter(chars.find((c) => c.name.toLowerCase() === fresh.toLowerCase()).name); if (auto) { playingAs = auto; auto = null; game.send({ t: 'enter', name: playingAs }); return; } show(chars.length ? 'select' : 'create'); }
  else if (m.t === 'enter') { front.hidden = true; game.reset(); ui.show(true); } else if (m.t === 'err') { fresh = ''; sfx('bad'); say(m.m); if (view === 'select' && playingAs) playingAs = null; }
}
const say = (t) => { const e = front.querySelector('.err'); if (e) { e.textContent = t; } };
let fresh = '', take = '', card = '', far = true, trip = null; // card: an invitation to somebody else's world
function enter(name) { playingAs = name; game.prologue = !!fresh && fresh.toLowerCase() === name.toLowerCase(); fresh = ''; game.send({ t: 'enter', name }); }
ui.onLogout = () => { playingAs = null; game.send({ t: 'logout' }); game.reset(); ui.show(false); backdrop(); };

function show(v) { view = v; front.hidden = false; front.replaceChildren(...[SCREENS[v]()].flat()); front.dataset.v = v; }
const title = () => h('h1', { class: 'logo' }, 'Hollowstar', h('span', {}, 'Online'));
const SCREENS = {
  loading: () => [title(), h('div', { class: 'load' }, h('i', { id: 'loadbar' }))],
  login() {
    let mode = 'login'; const u = h('input', { name: 'u', autocomplete: 'username', required: true, maxLength: 20, 'aria-label': 'Account name', placeholder: 'Account name' }), p = h('input', { name: 'p', type: 'password', autocomplete: 'current-password', required: true, minLength: 8, 'aria-label': 'Password', placeholder: 'Password' }), go = h('button', { class: 'btn pri wide' }, 'Log in'), sw = h('button', { type: 'button', class: 'link', onclick: () => { mode = mode === 'login' ? 'register' : 'login'; go.textContent = mode === 'login' ? 'Log in' : 'Create account'; sw.textContent = mode === 'login' ? 'New here? Create an account' : 'I already have an account'; p.autocomplete = mode === 'login' ? 'current-password' : 'new-password'; say(''); } }, 'New here? Create an account');
    return [title(), h('form', { class: 'panel login', onsubmit: (e) => { e.preventDefault(); unlock(); say(''); game.send({ t: mode, u: u.value.trim(), p: p.value }); } }, u, p, h('p', { class: 'err', role: 'alert' }), go, sw, h('button', { type: 'button', class: 'link alone', onclick: () => { location.search = '?alone'; } }, 'Play alone on this device, without an account'))];
  },
  select() {
    return [title(), h('div', { class: 'panel select' }, h('div', { class: 'chars' }, chars.map((c) => h('div', { class: 'char' }, h('button', { type: 'button', class: 'go', onclick: () => { unlock(); sfx('good'); enter(c.name); } }, figure(() => heroSheet(c.line, c.tr || trOf(c), c.sex, c.hair, c.dye), 'idle1', 132, 1.7, 0.94, '', { l: c.line, tr: c.tr || trOf(c), wg: c.wg || (c.equip ? gleam(c.equip) : '') }), h('b', {}, c.name), h('span', {}, formName(c.line, c.tr || trOf(c))), h('small', {}, `Level ${c.level} · ${MAPS[c.map].name}`)), h('div', { class: 'links' }, solo && h('button', { type: 'button', class: 'link', onclick: () => { take = c.name; show('carry'); } }, 'Take along'), delBtn(c)))), chars.length < slots && h('div', { class: 'char' }, h('button', { type: 'button', class: 'go new', onclick: () => { unlock(); sfx('click'); show('create'); } }, h('i', {}, '+'), h('b', {}, 'New character')))), h('p', { class: 'err', role: 'alert' }), solo && chars.length < slots && h('button', { type: 'button', class: 'link alone', onclick: () => { take = ''; show('carry'); } }, 'A hero of mine is somewhere else'), solo && canMeet() && h('button', { type: 'button', class: 'link alone', onclick: () => { show('visit'); } }, 'Visit a friend\'s world'), !solo && h('button', { type: 'button', class: 'link', onclick: () => { sess.set(null); location.reload(); } }, `Log out ${authed}`), document.documentElement.dataset.mode !== 'solo' && solo && h('button', { type: 'button', class: 'link', onclick: () => { location.search = ''; } }, 'Play online instead'))];
  },
  create() { // everybody starts as a Wakeling. The class comes later, at the Hall of Eleven Doors
    const L = LINES.novice, redo = () => show('create'), name = h('input', { value: make.name, maxLength: 16, placeholder: 'Name', 'aria-label': 'Character name', autocomplete: 'off', required: true, oninput: (e) => { make.name = e.target.value; } });
    const sw = (k, cols, names) => h('div', { class: 'sws', role: 'group', 'aria-label': k }, cols.map((c, i) => h('button', { type: 'button', class: make[k] === i ? 'on' : '', style: `--c:${c || L.color}`, title: names[i], 'aria-label': names[i], onclick: () => { make[k] = i; sfx('click'); redo(); } })));
    return [h('form', { class: 'panel create', onsubmit: (e) => { e.preventDefault(); unlock(); say(''); fresh = make.name.trim(); make.sent = true; game.send({ t: 'create', ...make, name: fresh }); } }, h('h2', {}, 'Who is on the night ferry?'), card && canMeet() && h('p', { class: 'invited' }, 'A friend has invited you to their world. First of all: who are you?'),
      h('div', { class: 'newhero' }, h('div', { class: 'evo one' }, h('div', {}, figure(() => heroSheet('novice', 1, make.sex, make.hair, make.dye), 'idle1', 220, 2.6, 0.92), h('b', {}, L.forms[0]), h('small', {}, L.lore[0]))),
        h('div', { class: 'opts2' }, h('p', { class: 'blurb' }, L.blurb), h('div', { class: 'tabs' }, [['m', 'Body A'], ['f', 'Body B']].map(([k, t]) => h('button', { type: 'button', class: make.sex === k ? 'on' : '', onclick: () => { make.sex = k; sfx('click'); redo(); } }, t))), h('label', {}, 'Hair', sw('hair', HAIRC, HAIR_COLORS)), h('label', {}, 'Outfit', sw('dye', DYEC, DYE_COLORS)))),
      h('div', { class: 'row' }, name, h('button', { class: 'btn pri' }, 'Begin'), chars.length > 0 && h('button', { class: 'btn', type: 'button', onclick: () => show('select') }, 'Back')), h('p', { class: 'err', role: 'alert' }),
      h('p', {}, `At level ${CALL.lv} you may choose one of eleven classes, or none of them. Every class divides into two roads, and every road has four evolutions.`), h('div', { class: 'classes' }, LINE_IDS.map((l) => h('button', { type: 'button', class: peek === l ? 'on' : '', style: `--c:${LINES[l].color}`, onclick: () => { peek = peek === l ? '' : l; unlock(); sfx('click'); redo(); } }, figure(() => heroSheet(l, 1, make.sex, make.hair, make.dye), 'idle1', 84, 1, 0.92), h('b', {}, LINES[l].forms[0])))),
      peek && h('div', { class: 'peek' }, h('p', {}, LINES[peek].blurb), LINES[peek].roads.map((r, br) => h('div', { class: 'way' }, h('h4', {}, r.name), h('div', {}, roadForms(peek, br).map((t) => h('span', {}, figure(() => heroSheet(peek, t, make.sex, make.hair, make.dye), 'idle1', 84, 1, 0.92), h('small', {}, formName(peek, t)))))))),
      solo && !chars.length && h('button', { type: 'button', class: 'link alone', onclick: () => { take = ''; show('carry'); } }, 'A hero of mine is somewhere else'))];
  },
  // off to a friend's world with one of the heroes: read the invitation, send the answer back, and wait
  visit() {
    let who = chars[0], T = null, off = false; const home = game.net, box = h('textarea', { rows: 4, spellcheck: false, autocomplete: 'off', 'aria-label': 'Invitation', placeholder: 'The link that your friend sent you' }), back = h('button', { class: 'btn', type: 'button', onclick: () => { off = true; card = ''; if (T) T.pc.close(); if (location.hash) history.replaceState(null, '', location.pathname + location.search); show('select'); } }, 'Back'); box.value = card;
    const faces = h('div', { class: 'chars small' }), draw = () => faces.replaceChildren(...chars.map((c) => h('button', { type: 'button', class: `go ${c === who ? 'on' : ''}`, 'aria-pressed': c === who, onclick: () => { who = c; draw(); } }, figure(() => heroSheet(c.line, c.tr || trOf(c), c.sex, c.hair, c.dye), 'idle1', 84, 1.1, 0.94), h('b', {}, c.name), h('small', {}, `Level ${c.level}`)))); draw();
    const farIn = h('input', { type: 'checkbox', checked: far, onchange: (e) => { far = e.target.checked; } }), step = h('div', { class: 'steps2' }, !card && box, h('label', { class: 'chk' }, farIn, FAR), h('p', { class: 'mut' }, FAR_WHY), h('p', { class: 'err', role: 'alert' }), h('div', { class: 'row' }, h('button', { class: 'btn pri', type: 'button', onclick: go }, 'Answer'), back));
    async function go(e) {
      const b = e.currentTarget; b.disabled = true; say(''); try { T = await answer(card || box.value, far); } catch (q) { b.disabled = false; sfx('bad'); return say(q.message); } if (off) return T.pc.close();
      const out = h('textarea', { rows: 4, readOnly: true, 'aria-label': 'Your answer' }); out.value = T.reply; faces.querySelectorAll('button').forEach((q) => { q.disabled = true; });
      step.replaceChildren(h('p', {}, h('b', {}, 'Send this back to your friend.'), ' When they have pasted it in, the door opens by itself.'), out, h('p', { class: 'err', role: 'alert' }), h('div', { class: 'row' }, h('button', { class: 'btn pri', type: 'button', onclick: async () => { say(await copyText(out) ? 'Copied. Keep this page open.' : 'It is selected. Copy it by hand.'); } }, 'Copy'), back));
      await T.line; if (off) return undefined; card = ''; if (location.hash) history.replaceState(null, '', location.pathname + location.search); ui.hostOf?.shut(); home.out = true; playingAs = who.name;
      trip = await depart(T, who, { on: message, keep: (c) => { home.bring(c); }, over: (why) => { trip = null; game.net = home; home.out = false; playingAs = null; game.reset(); ui.show(false); backdrop(); home.list(); if (why) { sfx('bad'); say(why); } } }); if (home.out) game.net = trip; return undefined;
    }
    return [h('div', { class: 'panel carry visit' }, h('h2', {}, 'Off to a friend\'s world'), h('p', {}, 'Your hero goes along, and comes home again with everything they have found. Who is going?'), faces, step)];
  },
  // heroes live in this browser only. Here they become a piece of text that can be kept, or carried to another one
  carry() {
    const out = take, box = h('textarea', { rows: 6, spellcheck: false, autocomplete: 'off', readOnly: !!out, 'aria-label': out ? `${out}, as text` : 'The text of your hero', placeholder: out ? '' : 'HOLLOWSTAR1.' }), back = h('button', { class: 'btn', type: 'button', onclick: () => show(chars.length ? 'select' : 'create') }, 'Back');
    if (out) { game.net.carry(out).then((t) => { box.value = t; }, () => say('This browser cannot do that.')); const b = h('button', { class: 'btn pri', type: 'button', onclick: async () => { box.focus(); box.select(); let ok = 0; try { await navigator.clipboard.writeText(box.value); ok = 1; } catch { try { ok = document.execCommand('copy'); } catch { /* by hand, then */ } } say(ok ? 'Copied. Paste it somewhere safe, or into the game in another browser.' : 'It is selected. Copy it by hand.'); } }, 'Copy'); return [h('div', { class: 'panel carry' }, h('h2', {}, `Take ${out} along`), h('p', {}, 'Your heroes live in this browser, and nowhere else. This text is the whole of this one. Keep it somewhere safe, or paste it into the game in another browser or on another device.'), h('p', { class: 'mut' }, 'It is a copy. What you do here afterwards is not in it, and a guild stays where it is.'), box, h('p', { class: 'err', role: 'alert' }), h('div', { class: 'row' }, b, back))]; }
    let busy = false; return [h('form', { class: 'panel carry', onsubmit: async (e) => { e.preventDefault(); if (busy) return; busy = true; say(''); try { await game.net.arrive(box.value); sfx('good'); } catch (q) { sfx('bad'); say(q.message); } busy = false; } }, h('h2', {}, 'A hero from somewhere else'), h('p', {}, 'In the other browser, choose "Take along" under the hero, and copy the text. Then paste all of it here.'), box, h('p', { class: 'err', role: 'alert' }), h('div', { class: 'row' }, h('button', { class: 'btn pri' }, 'Bring them here'), back))];
  },
};
function delBtn(c) { let sure = 0; const b = h('button', { type: 'button', class: 'link', onclick: () => { if (sure) game.send({ t: 'remove', name: c.name }); else { sure = 1; b.textContent = 'Delete forever?'; setTimeout(() => { sure = 0; b.textContent = 'Delete'; }, 3000); } } }, 'Delete'); return b; }

// A slow tour of the world plays behind the menus: town first, then one place after another at its best hour.
const TOUR = [['haven', 30.5, 33, 0.36, 1], ['vael', 32, 31, 0.77, 1], ['gloam', 45, 47, 0.8, 1], ['isles', 23, 47, 0.7, 1], ['yule', 46, 49, 0.79, 1], ['orchard', 42, 43, 0.4, 1], ['copper', 44, 45, 0.72, 1], ['salt', 47, 47, 0.24, 1], ['inkwood', 45, 45, 0.5, 1], ['verdigris', 46, 43, 0.5, 1], ['willow', 45, 44, 0.42, 1], ['ebb', 45, 44, 0.44, 1], ['backstage', 45, 44, 0.5, 1], ['lastlight', 31, 33, 0.8, 1], ['leftover', 45, 45, 0.6, 1], ['nightglass', 46, 45, 0.02, 1], ['coast', 22, 24, 0.42], ['dream', 30, 30, 0.6], ['glowcap', 30, 30, 0.4], ['meadow', 33, 41, 0.73], ['frost', 30, 30, 0.5], ['orbit', 28, 28, 0.4], ['dome', 30, 30, 0.45], ['reliquary', 30, 30, 0.4]], STOP = 15;
let stop = 0, stopT = 0;
function backdrop(k = 0) {
  const [id, x, y, hour, folk] = TOUR[k], m = buildMap(id), g = game; stop = k; stopT = 0; g.r.setMap(m); g.r.clock = 1440 * (hour + 1 - 0.36) % 1440; g.playing = false; g.pets.clear(); g.ents.clear(); let n = -1; const put = (e) => { g.ents.set(n, { i: n--, fade: 1, st: [], at: 0, n: '', ...e }); }, free = (a, b) => !m.block[(b | 0) * m.n + (a | 0)], R = (q) => { const v = Math.sin(q * 91.7 + k * 7.3) * 9999; return v - Math.floor(v); };
  for (const q of m.npcs) put({ k: 'n', npc: q.id, n: q.name, s: q.sprite, x: q.x + 0.5, y: q.y + 0.5, d: q.d });
  LINE_IDS.forEach((l, i) => { const a = (i / LINE_IDS.length) * 6.283 + 0.4, q = { k: 'p', l, tr: formsOf(l)[(i * 4 + k * 5) % 9], sx: (i + k) % 2 ? 'f' : 'm', h: (i + k) % 8, dy: k ? (i * 3 + k) % 8 : 0, x: x + Math.cos(a) * 4.4, y: y - 1.5 + Math.sin(a) * 4.4, d: (i * 3 + k) % 8, hp: 1, mx: 1 }; if ((folk || i < 3) && free(q.x, q.y)) put(q); });
  if (!folk) { const kinds = m.def.mobs ? Object.keys(m.def.mobs) : []; for (let i = 0; i < 14 && kinds.length; i++) { const id2 = kinds[Math.floor(R(i) * kinds.length)], a = x + (R(i + 20) - 0.5) * 17, b = y + (R(i + 40) - 0.5) * 17; if (MOBS[id2] && !MOBS[id2].boss && free(a, b)) put({ k: 'm', m: id2, x: a, y: b, d: Math.floor(R(i + 60) * 8), hp: 1, mx: 1 }); } }
}
const pace = new Pace(); let last = performance.now();
function loop(now) {
  const raw = (now - last) / 1000, dt = Math.min(0.1, raw); last = now; if (!game.playing || document.hidden) pace.reset(); else if (pace.frame(raw)) ui.tooSlow();
  if (!game.playing) { const t = now / 1000, [, x, y] = TOUR[stop]; stopT += dt; if (view !== 'create' && stopT > STOP) backdrop((stop + 1) % TOUR.length); game.pos = { x: x + Math.sin(t * 0.07) * 4.5, y: y + Math.cos(t * 0.09) * 4 }; game.my = null; fade.style.opacity = lost ? 0 : Math.max(0, 1 - stopT / 1.1, view !== 'create' ? (stopT - STOP + 1) / 1 : 0); } else fade.style.opacity = 0;
  const slow = game.slow > 0 && game.playing; if (slow) game.slow -= dt; try { game.update(dt); game.draw(slow ? dt * 0.28 : dt); } catch (e) { console.error(e); } requestAnimationFrame(loop);
}

async function start() {
  card = canMeet() ? invited() : ''; root.append(front); show('loading'); await Promise.all([loadWorld((f) => { const b = $('#loadbar'); if (b) b.style.width = `${f * 100}%`; }), document.fonts ? Promise.race([document.fonts.load('700 14px "Chakra Petch"'), new Promise((r) => setTimeout(r, 2500))]).catch(() => {}) : 0]);
  game = new Game({ send() {} }, $('#scene'), $('#over')); ui.attach(game); front.remove(); root.append(fade, front); backdrop(); play('title'); addEventListener('pointerdown', unlock); addEventListener('keydown', unlock); requestAnimationFrame(loop); if (!solo) show('login'); game.net = solo ? new Solo(message) : new Online(message); window.HS = { game, ui, A, MOBS, tour: (k) => backdrop(k ?? (stop + 1) % TOUR.length) };
}
// an installable copy that also works without a network (not in the single-page build, which has no server to come from)
if ('serviceWorker' in navigator && document.documentElement.dataset.mode !== 'solo') navigator.serviceWorker.register('sw.js').then(() => navigator.serviceWorker.ready).then((r) => { if (!navigator.connection || !navigator.connection.saveData) setTimeout(() => r.active && r.active.postMessage('fill'), 20000); }).catch(() => {});
start().catch((e) => { console.error(e); front.replaceChildren(title(), h('p', { class: 'panel' }, 'The game could not load. Reload the page to try again.')); });
