// A short way of writing down what an item does. See procs.js for what the words mean.
export const on = (why, p, cd, ...d) => ({ on: why, p, cd, do: d }), nth = (why, n, ...d) => ({ on: why, nth: n, cd: 1, do: d }), iff = (cond, f) => ({ ...f, if: cond }), when = (k, mods) => ({ when: k, mods }), per = (k, max, mods) => ({ per: k, max, mods }), conv = (a, b, r) => ({ conv: [a, b, r] });
export const C = (k, l = 1) => ['cast', k, l];
// chances and pauses, tuned together: a little oftener than they are written
const P = (p) => (p >= 60 ? p : Math.min(60, Math.round(p * 1.4))), T = (cd) => (cd < 1.5 ? cd : Math.round(cd * 7.5) / 10);
export const hit = (p, cd, ...d) => on('hit', P(p), T(cd), ...d), crit = (p, cd, ...d) => on('crit', P(p), T(cd), ...d), kill = (cd, ...d) => on('kill', 100, cd, ...d), hurt = (p, cd, ...d) => on('hurt', p, cd, ...d), skill = (p, cd, ...d) => on('skill', P(p), T(cd), ...d), pet = (p, cd, ...d) => on('pet', P(p), T(cd), ...d), every = (cd, ...d) => on('tick', 100, cd, ...d), low = (cd, ...d) => on('low', 100, cd, ...d), dodge = (p, cd, ...d) => on('dodge', p, cd, ...d), drink = (cd, ...d) => on('drink', 100, cd, ...d);
