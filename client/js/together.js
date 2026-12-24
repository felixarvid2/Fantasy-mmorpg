// Two browsers, one world. Whoever invites runs the world; the invitation and the answer are pieces of text that friends send each other any way they like.
// There is no server in between. If the friends are in different homes, their browsers ask a public service what their own address looks like from outside.
import { Door, Trip, SEATS } from '../shared/visit.js';
import { pipe, to64, from64, packHero } from '../shared/carry.js';
import { MAPS } from '../shared/maps.js';
import { formName } from '../shared/classes.js';
import { sfx } from './audio.js';

export const canMeet = () => typeof RTCPeerConnection === 'function' && typeof CompressionStream === 'function' && document.documentElement.dataset.together === '1';
const OUTSIDE = ['stun:stun.cloudflare.com:3478', 'stun:stun.l.google.com:19302'], make = (far) => new RTCPeerConnection({ iceServers: far ? [{ urls: OUTSIDE }] : [] });
const gathered = (pc) => new Promise((r) => { const look = () => { if (pc.iceGatheringState === 'complete') r(); }; pc.addEventListener('icegatheringstatechange', look); look(); setTimeout(r, 4000); });
const wrap = async (k, sdp) => k + to64(await pipe(new TextEncoder().encode(sdp), new CompressionStream('deflate'))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
async function unwrap(k, text) { // takes the bare text, or a whole link with the text at the end of it
  const t = String(text).replace(/\s+/g, '').replace(/^.*#visit=/, ''); if (!t.startsWith(k)) throw new Error(k === 'HSI' ? 'This is not an invitation.' : t.startsWith('HSI') ? 'This is your own invitation. Your friend sends you another text back.' : 'This is not the answer to an invitation.');
  try { return new TextDecoder().decode(await pipe(from64(t.slice(3).replace(/-/g, '+').replace(/_/g, '/')), new DecompressionStream('deflate'), 40000)); } catch { throw new Error('The end of the text is missing. Copy all of it.'); }
}
export const invited = () => { const m = /#visit=(HSI[\w-]+)/.exec(location.hash); return m ? m[1] : ''; };

// the one who invites
export class Host {
  constructor(home, changed) { Object.assign(this, { home, changed, doors: [], wait: null, link: '', busy: false }); addEventListener('pagehide', () => this.shut()); }
  shut() { this.drop(); for (const d of [...this.doors]) { d.leave('bye'); d.line.close(); } }
  async invite(far) {
    this.drop(); this.busy = true; this.changed(); const pc = make(far), ch = pc.createDataChannel('hollowstar'), W = (this.wait = { pc, ch });
    try { await pc.setLocalDescription(await pc.createOffer()); await gathered(pc); const t = await wrap('HSI', pc.localDescription.sdp); if (this.wait === W) this.link = `${location.origin}${location.pathname}#visit=${t}`; } finally { this.busy = false; this.changed(); }
    ch.onopen = () => this.open(W);
  }
  async accept(text) { const W = this.wait; if (!W) return; const sdp = await unwrap('HSR', text); try { await W.pc.setRemoteDescription({ type: 'answer', sdp }); } catch { throw new Error('This answer belongs to another invitation. Make a new one.'); } W.said = true; this.changed(); W.late = setTimeout(() => { if (this.wait === W) { this.drop(); this.lost = true; this.changed(); } }, 25000); }
  open(W) {
    clearTimeout(W.late); this.wait = null; this.link = ''; this.lost = false; const H = this.home, raw = { send: (t) => { if (W.ch.bufferedAmount > 2e7) throw new Error('too slow'); W.ch.send(t); }, close: () => W.pc.close() };
    const D = new Door(H.world, raw, { World: H.World, taken: (n) => H.mem.some((c) => c.name.toLowerCase() === n.toLowerCase()), beside: () => { const p = H.player; return p && !p.z.inst && !MAPS[p.z.map].inst ? [p.z.map, ...p.z.freeSpot(p.x, p.y, 1.6)] : null; }, told: () => this.changed() });
    W.ch.onmessage = (e) => D.take(e.data); W.ch.onclose = () => D.line.close(); const gone = D.line.gone; D.line.gone = () => { gone(); this.doors = this.doors.filter((q) => q !== D); this.pace(); this.changed(); }; this.doors.push(D); this.pace(); this.changed();
  }
  drop() { if (!this.wait) return; clearTimeout(this.wait.late); this.wait.pc.close(); this.wait = null; this.link = ''; }
  pace() { // a page that nobody looks at gets a slow clock, but a worker does not: the world has to go on for the visitors
    if (this.doors.length && !this.timer) { this.timer = setInterval(() => this.doors.forEach((d) => d.tick(0.25)), 250); try { this.work = new Worker(URL.createObjectURL(new Blob(['setInterval(() => postMessage(0), 100)'], { type: 'text/javascript' }))); this.work.onmessage = () => this.home.step(); } catch { /* then it goes slowly while the page is hidden */ } }
    if (!this.doors.length && this.timer) { clearInterval(this.timer); this.timer = null; this.work?.terminate(); this.work = null; }
  }
}

// the one who visits: reads the invitation, gives an answer, and waits for the line to open
export async function answer(text, far) {
  const pc = make(far), sdp = await unwrap('HSI', text), line = new Promise((r) => { pc.ondatachannel = (e) => { const ch = e.channel; if (ch.readyState === 'open') r(ch); else ch.onopen = () => r(ch); }; });
  try { await pc.setRemoteDescription({ type: 'offer', sdp }); await pc.setLocalDescription(await pc.createAnswer()); } catch { pc.close(); throw new Error('This is not an invitation.'); } await gathered(pc); return { pc, line, reply: await wrap('HSR', pc.localDescription.sdp) };
}
export async function depart({ pc, line }, hero, on) { const ch = await line, T = new Trip({ send: (t) => ch.send(t), close: () => pc.close() }, on); ch.onmessage = (e) => T.take(e.data); ch.onclose = () => T.line.close(); T.go(hero.name, await packHero(hero)); return T; }

export async function copyText(box) { box.focus(); box.select(); try { await navigator.clipboard.writeText(box.value); return true; } catch { try { return document.execCommand('copy'); } catch { return false; } } }
export const FAR = 'We are in different homes', FAR_WHY = 'Your browsers talk straight to each other, so each of them learns the other\'s internet address. To find out their own, they ask Cloudflare or Google. On the same home network you can leave this out.';

export const togetherUi = ({ h, btn }) => ({
  hosting() { const g = this.g; if (!canMeet() || !g.net.solo) return null; return (this.hostOf ||= new Host(g.net, () => { if (this.socTab === 'visit') this.refresh('party'); })); },
  visitTab() {
    const g = this.g; if (g.net.away) return [h('p', {}, 'You are in a friend\'s world. Your hero is saved in your own browser all the time.'), btn('Go home', () => { this.close('party', true); this.onLogout(); }, 'pri')];
    const H = this.hosting(), V = (this.visBox ||= { far: true, text: '', err: '' }); if (!H) return [h('p', { class: 'mut' }, 'This only works in the version on the website.')];
    const there = H.doors.filter((d) => d.p), who = there.length > 0 && h('ul', { class: 'plist' }, there.map((d) => h('li', {}, h('b', {}, d.name), h('span', {}, `Lv ${d.p.c.level} ${formName(d.p.c.line, d.p.look?.tr || d.p.tr || d.p.c.tr || 1)} · ${MAPS[d.p.z.map].name}`), btn('Send home', () => d.sendHome(), 'sm ghost'))));
    const top = [h('p', {}, 'Up to three friends can play in your world, straight from browser to browser. They bring their own heroes and take them home again. The world is open for as long as this page is.'), who];
    if (H.doors.length >= SEATS) return [...top, h('p', { class: 'mut' }, 'Every seat is taken.')]; if (H.busy) return [...top, h('p', { class: 'mut' }, 'Writing an invitation…')];
    const far = h('label', { class: 'chk' }, h('input', { type: 'checkbox', checked: V.far, onchange: (e) => { V.far = e.target.checked; } }), FAR);
    if (!H.wait) return [...top, H.lost && h('p', { class: 'err' }, 'The two browsers did not find each other. Try once more. Some networks do not allow it: a different one, or a phone\'s, may.'), far, h('p', { class: 'mut' }, FAR_WHY), btn(there.length ? 'Invite somebody else' : 'Write an invitation', () => { V.text = ''; V.err = ''; H.lost = false; H.invite(V.far).catch(() => { H.drop(); H.lost = true; this.refresh('party'); }); }, 'pri')];
    if (H.wait.said) return [...top, h('p', { class: 'mut' }, 'Opening the door…')];
    const link = h('input', { readOnly: true, value: H.link, 'aria-label': 'Invitation' }), box = h('textarea', { rows: 3, spellcheck: false, autocomplete: 'off', placeholder: 'HSR…', 'aria-label': 'Your friend\'s answer', oninput: (e) => { V.text = e.target.value; } }); box.value = V.text;
    return [...top, h('h4', {}, '1. Send this link to one friend'), h('div', { class: 'row' }, link, btn('Copy', async () => { const ok = await copyText(link); this.toast(ok ? 'Copied. Send it to your friend.' : 'It is selected. Copy it by hand.', ok ? 'good' : 'info'); }, 'pri')), h('h4', {}, '2. Paste the answer that you get back'), box, V.err && h('p', { class: 'err' }, V.err),
      h('div', { class: 'row' }, btn('Let them in', () => { V.err = ''; H.accept(box.value).catch((e) => { V.err = e.message; sfx('bad'); this.refresh('party'); }); }, 'pri'), btn('Never mind', () => { H.drop(); this.refresh('party'); }, 'ghost')), h('p', { class: 'mut' }, 'Keep this page open while you wait.')];
  },
});
