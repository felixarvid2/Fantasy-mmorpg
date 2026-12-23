// Load test: node tools/bots.js [count] [seconds] [url]. Every bot is a real WebSocket client that walks and fights.
import { WebSocket } from 'ws';
const [count = 50, secs = 30, url = 'ws://localhost:8080/ws'] = process.argv.slice(2), lines = ['vanguard', 'arcanist', 'strider', 'shade', 'acolyte', 'tinker', 'minstrel', 'caller'], run = Date.now().toString(36).slice(-5); let bytes = 0, msgs = 0, pings = [], inWorld = 0;
for (let i = 0; i < +count; i++) setTimeout(() => {
  const ws = new WebSocket(url), send = (m) => ws.readyState === 1 && ws.send(JSON.stringify(m)), n = `Load${run}${i}`, mobs = new Map(); let me = null;
  ws.on('open', () => send({ t: 'register', u: n, p: `pw-${run}-${i}-x` })); ws.on('error', (e) => console.error(e.message));
  ws.on('message', (d) => { bytes += d.length; const m = JSON.parse(d); if (m.t === 'err') console.error(m.m); if (m.t === 'pong') pings.push(performance.now() - m.c); if (m.t === 'chars') m.c.length ? send({ t: 'enter', name: n }) : send({ t: 'create', name: n, line: lines[i % 6], sex: 'f', hair: i % 8, dye: i % 8 }); if (m.t === 'b') for (const q of m.m) { msgs++; if (q.t === 'map') { me = { x: q.x, y: q.y }; mobs.clear(); inWorld++; } if (q.t === 'sp' && q.e.k === 'm') mobs.set(q.e.i, q.e); if (q.t === 'de') mobs.delete(q.i); if (q.t === 'dead') send({ t: 'respawn' }); } });
  setInterval(() => { if (!me) return; const m = [...mobs.keys()]; if (m.length && Math.random() < 0.7) send({ t: 'atk', id: m[Math.floor(Math.random() * m.length)] }); else send({ t: 'move', x: 50 - Math.random() * 12, y: 32 + Math.random() * 3 }); send({ t: 'ping', c: performance.now() }); }, 1000 + Math.random() * 500);
}, i * 40);
setTimeout(() => { pings.sort((a, b) => a - b); console.log(`${inWorld} map entries, ${msgs} messages, ${(bytes / 1024 / secs / count).toFixed(1)} KB/s per client, ping p50 ${pings[pings.length >> 1]?.toFixed(1)} ms, p99 ${pings[Math.floor(pings.length * 0.99)]?.toFixed(1)} ms`); process.exit(0); }, secs * 1000);
