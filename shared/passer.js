// Which of the ones that walk can be seen from here, for somebody who has been of help to them.
const EVERY = 260, LONG = 74;
// where one of them is, at this second, for somebody who has got these endings. Null when there is nobody
export function passer(map, tale, sec, night) {
  const T = tale || {}, did = (t, e) => T[t] && T[t][e];
  if (map === 'meadow' && did('gihill', 'walk')) { const t = sec % EVERY; if (t > LONG) return null; const x = 5 + t, b = Math.abs(Math.sin((t * Math.PI) / 1.6)); return { who: 'hill', k: 'gi_hill2', x, y: 25 + Math.sin(t / 7) * 1.6, z: b * 7, foot: Math.floor(t / 1.6), s: 1.7 }; }
  if (map === 'coast' && night > 0.35 && did('gisea', 'ships')) return { who: 'cape', k: 'gi_sea2', x: 21.5 + Math.sin(sec / 23) * 1.2, y: 63.5 + Math.cos(sec / 31) * 1.2, z: Math.sin(sec * 0.8) * 3, foot: 0, s: 1.4, light: (sec * 0.7) % 6.283 };
  if (map === 'frost' && (did('giold', 'mountain') || did('giold', 'stairs'))) return { who: 'old', k: Math.sin(sec / 19) > 0.8 ? 'gi_old2' : 'gi_old', x: 40.5, y: 24.2, z: 0, foot: 0, s: 1.6, steps: did('giold', 'stairs') };
  return null;
}
