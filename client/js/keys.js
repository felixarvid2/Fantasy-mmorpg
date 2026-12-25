// Which key does what. Everything in the game asks for the key that it has always been (its `code`), and what is kept here says where
// that key has been moved to. Moving one onto another swaps the two, so nothing can ever end up without a key.

export const KEYMAP = [
  ['Moving', [['KeyW', 'Up'], ['KeyA', 'Left'], ['KeyS', 'Down'], ['KeyD', 'Right'], ['KeyU', 'Mount'], ['KeyV', 'Sit and recover']]],
  ['Fighting', [['Space', 'Attack nearest, or pull in a fish'], ['Tab', 'Next target'], ['KeyZ', 'Pick up, gather or talk']]],
  ['Hotbar', [...Array.from({ length: 9 }, (_, i) => [`Digit${i + 1}`, `Slot ${i + 1}`]), ...'QERFGXCTY'.split('').map((c, i) => [`Key${c}`, `Slot ${i + 10}`])]],
  ['Windows', [['KeyP', 'Hero'], ['KeyI', 'Bag'], ['KeyK', 'Skills'], ['KeyL', 'Quests'], ['KeyM', 'Map'], ['KeyO', 'Social'], ['KeyJ', 'Pets and fellows'], ['KeyN', 'Achievements'], ['Period', 'Beyond'], ['Slash', 'What now?'], ['KeyB', 'Bestiary'], ['KeyH', 'Menu'], ['Comma', 'Play music'], ['F2', 'Photo mode']]],
];
export const KEY_IDS = KEYMAP.flatMap(([, L]) => L.map((k) => k[0]));
export const FIXED = ['Enter', 'Escape', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'AltLeft', 'AltRight', 'ControlLeft', 'ControlRight', 'MetaLeft', 'MetaRight', 'ShiftLeft', 'ShiftRight', 'ContextMenu', 'CapsLock'];
let moved = {}, back = {}, board = null; // moved: what it was -> where it is; back: the other way round
export const whereIs = (id) => moved[id] || id;
export const logical = (code) => back[code] || (moved[code] ? '' : code); // the key that this one stands for ('' if it has been moved away and nothing took its place)
export function setKeys(m) { moved = {}; back = {}; for (const id of KEY_IDS) { const to = m && typeof m[id] === 'string' ? m[id] : id; if (to !== id && !FIXED.includes(to)) moved[id] = to; } const seen = new Set(); for (const id of KEY_IDS) { if (seen.has(whereIs(id))) { moved = {}; break; } seen.add(whereIs(id)); } for (const id in moved) back[moved[id]] = id; return { ...moved }; }
export function moveKey(id, to) { if (!KEY_IDS.includes(id) || FIXED.includes(to)) return null; const was = whereIs(id), other = KEY_IDS.find((k) => k !== id && whereIs(k) === to), m = { ...moved, [id]: to }; if (other) m[other] = was; for (const k in m) if (m[k] === k) delete m[k]; return setKeys(m); }
const NAMES = { Space: 'Space', Tab: 'Tab', Period: '.', Comma: ',', Backslash: '\\', Slash: '/', Semicolon: ';', Quote: "'", BracketLeft: '[', BracketRight: ']', Minus: '-', Equal: '=', Backquote: '`', IntlBackslash: '<', Backspace: '⌫' };
const typed = (code) => { if (NAMES[code] && !(board && NAMES[code].length === 1)) return NAMES[code]; const q = board && board.get(code); if (q) return q.length === 1 ? q.toUpperCase() : q; return code.startsWith('Key') ? code.slice(3) : code.startsWith('Digit') ? code.slice(5) : code.startsWith('Numpad') ? `Num ${code.slice(6)}` : NAMES[code] || code; };
export const keyName = (id) => typed(whereIs(id));
export const readBoard = async (then) => { try { board = await navigator.keyboard.getLayoutMap(); then(); } catch { /* only some browsers will say what is printed on the keys */ } };

export const keyUi = ({ h, btn, store, sfx }) => ({
  keysInit() { setKeys(this.set.keys); this.keyCaps(); readBoard(() => this.keyCaps()); },
  keyCaps() { this.g.r.useCap = matchMedia('(pointer: coarse)').matches ? '' : keyName('KeyZ'); [...this.bar.children].forEach((s, i) => { const c = keyName(i < 9 ? `Digit${i + 1}` : `Key${'QERFGXCTY'[i - 9]}`), b = s.querySelector('.key'); b.textContent = c.length > 5 ? `${c.slice(0, 4)}…` : c; }); const W = { char: 'KeyP', bag: 'KeyI', skills: 'KeyK', quests: 'KeyL', world: 'KeyM', party: 'KeyO', pets: 'KeyJ', feats: 'KeyN', over: 'Period', now: 'Slash', bestiary: 'KeyB', menu: 'KeyH' }; for (const b of this.hud.querySelectorAll('[data-w]')) { const id = W[b.dataset.w]; if (id) b.title = `${b.textContent} (${keyName(id)})`; } this.refresh('controls'); },
  keepKeys(m) { this.set.keys = m; store.set('hs.settings', this.set); this.g.keys.clear(); this.keyCaps(); },
  // wait for one key, before anybody else gets to hear about it
  catchKey(id) {
    if (this.keyStop) this.keyStop(); this.keyWait = id; const on = (e) => { if (e.ctrlKey || e.metaKey || e.altKey) return; e.preventDefault(); e.stopImmediatePropagation(); if (e.code === 'Escape' || e.code === 'Enter') return stop(); if (!e.code) return; if (FIXED.includes(e.code)) { this.keyNo = 'That key has a job already, and it cannot be moved.'; return stop(); } const other = KEY_IDS.find((k) => k !== id && whereIs(k) === e.code), m = moveKey(id, e.code); this.keyNo = other ? `It changed places with “${KEYMAP.flatMap((q) => q[1]).find((q) => q[0] === other)[1]}”.` : ''; if (m) { this.keepKeys(m); sfx('good'); } stop(); };
    const stop = () => { removeEventListener('keydown', on, true); this.keyStop = null; this.keyWait = ''; this.refresh('controls'); }; this.keyStop = stop; this.keyNo = ''; addEventListener('keydown', on, true); this.refresh('controls');
  },
  w_controls() {
    const changed = Object.keys(this.set.keys || {}).length; const pad = this.padInfo();
    const finger = matchMedia('(pointer: coarse)').matches; return [finger && pad, h('p', { class: 'mut' }, this.keyWait ? 'Press the key that you want. Esc leaves it as it was.' : this.keyNo || 'Choose something, and then press the key that you want for it. If the key is taken, the two change places.'),
      h('div', { class: 'keymap' }, [KEYMAP[2], KEYMAP[0], KEYMAP[1], KEYMAP[3]].map(([t, L]) => h('section', { class: t === 'Hotbar' ? 'nine' : '' }, h('h4', {}, t), L.map(([id, n]) => h('button', { type: 'button', class: `kb ${this.keyWait === id ? 'on' : ''} ${whereIs(id) !== id ? 'moved' : ''}`, onclick: () => { sfx('click'); if (this.keyWait === id) this.keyStop(); else this.catchKey(id); } }, h('span', {}, t === 'Hotbar' ? n.slice(5) : n), h('kbd', {}, this.keyWait === id ? '…' : keyName(id))))))),
      h('p', { class: 'mut' }, 'Always the same: Enter to chat, Esc to close, the arrows to walk, left Shift to jump aside, Alt and 1 to 4 for your sets, Shift and a number for the lower row.'), changed ? h('div', { class: 'row' }, btn('Put everything back', () => { this.keyNo = ''; this.keepKeys(setKeys({})); }, 'sm')) : null, !finger && pad];
  },
});
