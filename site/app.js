// Two small things that need code: the doors on the front page, and the figure that turns on a class page.
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

const tabs = [...document.querySelectorAll('.doors [role=tab]')];
function open(tab, focus) {
  for (const t of tabs) { const on = t === tab; t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; document.getElementById(t.getAttribute('aria-controls')).toggleAttribute('data-off', !on); }
  if (focus) tab.focus();
}
tabs.forEach((t, i) => {
  t.addEventListener('click', () => open(t));
  t.addEventListener('keydown', (e) => { const to = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key]; if (to !== undefined) { e.preventDefault(); open(tabs[(to + tabs.length) % tabs.length], true); } });
});

for (const box of document.querySelectorAll('[data-viewer]')) {
  const cv = box.querySelector('canvas'), g = cv.getContext('2d'), sel = box.querySelector('select'), sheets = {}, MS = { idle: 260, walk: 90, attack: 95, cast: 240 };
  let pose = 'idle', sex = 'm', dir = 1, t0 = 0, seen = true, cur = null;
  const load = async () => {
    const key = `${sel.value}_${sex}`;
    try { sheets[key] ||= await Promise.all([fetch(`../sheets/${key}.json`).then((r) => r.json()), new Promise((ok, no) => { const im = new Image(); im.onload = () => ok(im); im.onerror = no; im.src = `../sheets/${key}.png`; })]); } catch { return; }
    if (key === `${sel.value}_${sex}`) { cur = sheets[key]; draw(performance.now()); }
  };
  function draw(now) {
    if (!cur) return;
    const [J, im] = cur, c = J.anims[pose] || 1, i = still && pose !== 'walk' && pose !== 'attack' ? 0 : Math.floor((now - t0) / (MS[pose] || 300)) % (pose === 'attack' ? c + 5 : c), f = J.frames[`${pose}${dir}${Math.min(i, c - 1)}`] || J.frames[`idle${dir}0`];
    g.clearRect(0, 0, cv.width, cv.height); g.drawImage(im, f[0], f[1], f[2], f[3], Math.round(cv.width / 2) + f[4], Math.round(cv.height * .74) + f[5], f[2], f[3]);
  }
  const press = (b, on) => b.parentNode.querySelectorAll(`[data-${on}]`).forEach((x) => x.setAttribute('aria-pressed', x === b)), turn = (n) => { dir = (dir + n + 8) % 8; draw(performance.now()); };
  sel.addEventListener('change', load);
  box.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.pose) { pose = b.dataset.pose; t0 = performance.now(); press(b, 'pose'); } else if (b.dataset.sex) { sex = b.dataset.sex; press(b, 'sex'); load(); } else turn(+b.dataset.turn);
  });
  let grab = null; cv.addEventListener('pointerdown', (e) => { grab = e.clientX; cv.setPointerCapture(e.pointerId); }); cv.addEventListener('pointermove', (e) => { if (grab !== null && Math.abs(e.clientX - grab) > 26) { turn(e.clientX > grab ? -1 : 1); grab = e.clientX; } }); cv.addEventListener('pointerup', () => { grab = null; }); cv.addEventListener('pointercancel', () => { grab = null; });
  new IntersectionObserver(([x]) => { seen = x.isIntersecting; }).observe(cv);
  const loop = (now) => { if (seen) draw(now); requestAnimationFrame(loop); }; requestAnimationFrame(loop); load();
}
