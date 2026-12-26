// Builds _site/: the web page about the game, with the single-player game under play/. Classes, skills, areas, monsters and every number in the guides are read from the game's own data.
//   npm run site              everything
//   npm run site -- --keep    uses the dist/ that is already there
import { spawnSync } from 'node:child_process';
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { strip } from './stack.js';
import { AREA_TEXT, CLASS_TEXT } from '../site/text.js';
import { GUIDES } from '../site/guides.js';

const root = new URL('..', import.meta.url), at = (p) => new URL(p, root), read = (p) => readFileSync(at(p)), REPO = 'https://github.com/felixarvid2/Fantasy-mmorpg', URL_ = process.env.SITE_URL || 'https://felixarvid2.github.io/Fantasy-mmorpg/';
if (!process.argv.includes('--keep') || !existsSync(at('dist/index.html')) || !existsSync(at('_mods'))) { const r = spawnSync(process.execPath, [fileURLToPath(at('tools/build-solo.js'))], { stdio: 'inherit' }); if (r.status) process.exit(r.status || 1); }

// The client's own modules know how to describe a skill. They expect a page around them, so they get a very small one. In _mods/ they lie next to shared/, as they do in the browser.
globalThis.document ??= { documentElement: { dataset: {} } };
const game = (p) => import(at(`_mods/${p}`));
const [C, S, I, M, F, X, Q, R, CR, RL, AL, HO, PO, RE, CU, W, AR, FO, CD, TA, UQ, PR, OV, ST, CF] = await Promise.all(['shared/classes.js', 'shared/skills.js', 'shared/items.js', 'shared/maps.js', 'shared/formulas.js', 'shared/monsters.js', 'shared/quests.js', 'shared/systems.js', 'shared/craft.js', 'shared/relics.js', 'shared/album.js', 'shared/home.js', 'shared/post.js', 'shared/realm.js', 'shared/cup.js', 'shared/world.js', 'shared/arrivals.js', 'js/forms.js', 'js/data.js', 'shared/tales/index.js', 'shared/uniques.js', 'shared/procs.js', 'shared/over.js', 'shared/stars.js', 'shared/cheesefield.js'].map(game));
const { LINES, LINE_IDS, ALL_LINES, EVOLVE_BASE, formId, formLore, formName, formsOf, roadForms, trOf } = C, { SKILLS, STATUS, lv, roadSkills } = S, { ITEMS, describeMods } = I, { MAPS } = M, { MOBS } = X;
const grab = (file, re) => { const m = re.exec(read(file).toString()); if (!m) throw new Error(`${file} no longer says ${re}`); return +m[1]; };

// ---- small things
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'), n = (v) => Number(v).toLocaleString('en-US'), r1 = (v) => Math.round(v * 10) / 10, cap = (s) => s[0].toUpperCase() + s.slice(1), pc = (v) => `${Math.round(v * 100)}%`;
const list = (a, w = 'and') => (a.length < 2 ? a.join('') : `${a.slice(0, -1).join(', ')} ${w} ${a.at(-1)}`), slug = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const put = (p, data) => { const u = at(`_site/${p}`); mkdirSync(dirname(fileURLToPath(u)), { recursive: true }); writeFileSync(u, data); };
const table = (head, rows, cls = '') => `<div class="wide" tabindex="0"><table class="${cls}"><thead><tr>${head.map((h) => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${rows.map((r) => `<tr>${r.map((c) => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
const el = (e) => `<span class="el" style="--e:${F.EL_COLOR[e]}">${cap(e)}</span>`, IC = JSON.parse(read('client/assets/world/icons.json'));
const icon = (k) => { const p = IC.i[k]; if (!p) throw new Error(`No icon for ${k}`); return `<i class="ic" style="--x:${p[0]};--y:${p[1]}"></i>`; };
const weak = (e) => F.ELEMENTS.filter((a) => F.elementMult(a, e) > 1);

rmSync(at('_site'), { recursive: true, force: true }); mkdirSync(at('_site'));
// friends can only visit one another from a page that everybody can open, so that is switched on here (client/js/together.js)
cpSync(at('dist'), at('_site/play'), { recursive: true }); writeFileSync(at('_site/play/index.html'), readFileSync(at('_site/play/index.html'), 'utf8').replace('data-mode="solo"', 'data-mode="solo" data-together="1"')); cpSync(at('site/img'), at('_site/img'), { recursive: true });
for (const f of ['style.css', 'app.js']) cpSync(at(`site/${f}`), at(`_site/${f}`));
cpSync(at('client/assets/fonts'), at('_site/fonts'), { recursive: true }); cpSync(at('client/assets/world/icons.webp'), at('_site/img/icons.webp')); cpSync(at('client/assets/world/atlas.png'), at('_site/img/atlas.png')); cpSync(at('client/favicon.svg'), at('_site/favicon.svg')); put('.nojekyll', '');

// ---- moving pictures: four frames of standing still for every form and monster, and the whole sheet of every form for the viewer
const strips = {};
function sprite(dir, id, k, up) {
  const key = `${dir}/${id}`, s = strips[key] ||= (() => { const J = JSON.parse(read(`client/assets/${key}.json`)), c = J.anims.idle, o = strip(read(`client/assets/${key}.png`), [0, 1, 2, 3].map((i) => J.frames[`idle1${i % c}`])); put(`img/${key}.png`, o.png); return o; })();
  return `<i class="spr" style="--w:${s.w};--h:${s.h};--k:${typeof k === 'function' ? k(s) : k};background-image:url(${up}img/${key}.png)"></i>`;
}
for (const l of ALL_LINES) for (const tr of formsOf(l)) for (const s of ['m', 'f']) for (const x of ['png', 'json']) { const f = `${formId(l, tr)}_${s}.${x}`; mkdirSync(at('_site/sheets'), { recursive: true }); cpSync(at(`client/assets/heroes/${f}`), at(`_site/sheets/${f}`)); }
const body = (l, tr) => ((ALL_LINES.indexOf(l) + tr) % 2 ? 'm' : 'f'), hero = (l, tr, k, up) => sprite('heroes', `${formId(l, tr)}_${body(l, tr)}`, k, up);

// ---- the page around every page
const NAV = [['classes.html', 'Classes'], ['world.html', 'World'], ['guides.html', 'Guides']];
function page(path, { title, desc, main, cls = '', here = '', image = 'img/card.jpg' }) {
  const up = '../'.repeat(path.split('/').length - 1), full = title ? `${title} · Hollowstar Online` : 'Hollowstar Online';
  put(path, `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(full)}</title>
<meta name="description" content="${esc(desc)}">
<meta name="theme-color" content="#1b1838">
<meta property="og:title" content="${esc(full)}">
<meta property="og:description" content="${esc(desc)}">
<meta property="og:image" content="${URL_}${image}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="${up}favicon.svg" type="image/svg+xml">
<link rel="preload" href="${up}fonts/chakra-petch-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="${up}style.css">
<script>document.documentElement.classList.add('js')</script>
<script src="${up}app.js" defer></script>
</head>
<body class="${cls}">
<a class="skip" href="#main">Skip to the content</a>
<header class="top"><a class="mark" href="${up}index.html">Hollowstar</a><nav aria-label="Main">${NAV.map(([h, t]) => `<a href="${up}${h}"${here === h ? ' aria-current="page"' : ''}>${t}</a>`).join('')}</nav><a class="btn gold" href="${up}play/">Play</a></header>
<main id="main">${main(up)}</main>
<footer class="foot"><p>Hollowstar Online. The world, the names and all the art are original, and every sprite is made in code.</p><p><a href="${REPO}">Source code on GitHub</a> <a href="${up}guides/play.html">Run your own server</a></p></footer>
</body>
</html>
`);
}
const link = (up) => (h, t) => `<a href="${up}${h}">${t}</a>`, area = (up) => (k) => `<a href="${up}world/${k}.html">${esc(MAPS[k].name)}</a>`, cls = (up) => (l) => `<a href="${up}classes/${l}.html">${esc(LINES[l].forms[0])}</a>`;

// ---- the fork: one form, a road that divides, and four evolutions on each side
function fork(l, up, h, to = `${up}classes/${l}.html`) {
  const L = LINES[l], one = L.roads.length < 2, cell = (tr, lvl) => `<a class="form" href="${to}#${slug(formName(l, tr))}"><span class="pic">${hero(l, tr, 2, up)}</span><span class="dot"></span><b>${esc(formName(l, tr))}</b><small>${lvl}</small></a>`;
  return `<div class="fork${one ? ' one' : ''}" style="--c:${L.color}"><div class="start">${cell(1, l === 'novice' ? 'Level 1' : `Level ${C.CALL.lv}`)}</div><div class="roads">${L.roads.map((r, br) => `<section class="road"><${h}>${esc(r.name)}</${h}><div class="steps">${roadForms(l, br).map((tr, i) => cell(tr, `Level ${EVOLVE_BASE[i + 1]}`)).join('')}</div></section>`).join('')}</div></div>`;
}

// ---- skills, in the same words as the card in the game
const both = (f, s) => { const a = f(1), b = f(s.max); return a === b ? a : `${a} to ${b}`; };
function facts(s) {
  const v = (x, L) => Math.round(lv(x, L) * 100) / 100, out = [];
  if (s.type !== 'passive') {
    out.push(`${both((L) => S.skillSp(s, L), s)} SP`, `${both((L) => r1(S.skillCd(s, L)), s)} s cooldown`); if (S.skillCast(s, 1)) out.push(`${both((L) => r1(S.skillCast(s, L)), s)} s cast`);
    if (s.mult) out.push(`${both((L) => Math.round(v(s.mult, L) * 100), s)}% ${s.dmg === 'mag' || s.type === 'heal' ? 'MATK' : 'ATK'}${s.hits > 1 ? `, ${s.hits} hits` : ''}${s.tick ? ` every ${s.tick} s` : ''}`); if (s.pct) out.push(`${both((L) => Math.round(v(s.pct, L) * 100), s)}% of max HP`);
    if (s.dur) out.push(`Lasts ${both((L) => v(s.dur, L), s)} s`); if (s.status) out.push(`${both((L) => Math.min(100, Math.round(lv(s.status[1], L) * 100)), s)}% chance: ${STATUS[s.status[0]].name}`);
  }
  if (s.mods) { const of = (L) => describeMods(Object.fromEntries(Object.entries(s.mods).map(([k, x]) => [k, k === 'statusp' || typeof x === 'string' ? x : v(x, L)]))), a = of(1), b = of(s.max); a.forEach((t, i) => { const e = /[+-]?[\d.]+%?$/.exec(b[i]); out.push(t === b[i] || !e ? t : `${t} to ${e[0]}`); }); }
  const a = FO.traitsOf(s, 1), b = FO.traitsOf(s, s.max); a.forEach((t, i) => { const p = /[\d.]+/.exec(t), q = b[i] && /[\d.]+/.exec(b[i]); out.push(t === b[i] || !p || !q ? t : t.replace(p[0], `${p[0]} to ${q[0]}`)); });
  return out;
}
const KIND = { passive: 'Passive', hit: 'Attack', field: 'Area', heal: 'Heal', buff: 'Strengthens', dash: 'Leap', summon: 'Summons', taunt: 'Taunt', res: 'Revives', cleanse: 'Cures' };
const skill = (k) => { const s = SKILLS[k], req = Object.entries(s.req); return `<li class="skill" id="s-${k}"><span class="cell" style="--e:${F.EL_COLOR[s.el || 'neutral']}">${icon(`s:${k}`)}</span><div><h4>${esc(s.name)}</h4><p class="kind">${KIND[s.type]}${s.el && s.el !== 'neutral' ? ` · ${cap(s.el)}` : ''} · ${s.max} levels</p><p>${esc(s.desc)}</p><p class="facts">${facts(s).map((t) => `<span>${esc(t)}</span>`).join(' ')}</p>${req.length ? `<p class="kind">Needs ${list(req.map(([r, q]) => `${esc(SKILLS[r].name)} ${q}`))}</p>` : ''}</div></li>`; };
const byName = Object.fromEntries(Object.values(SKILLS).map((s) => [s.name, s])), prose = (l, t) => esc(t).replace(/\{([^}]+)\}/g, (_, q) => { const s = byName[q]; if (!s || s.line !== l) throw new Error(`${l} has no skill called ${q}`); return `<a href="#s-${s.id}">${q}</a>`; });
const WEAPON = { sword: 'Sword', staff: 'Staff', bow: 'Bow', dagger: 'Twin daggers', mace: 'Mace', hammer: 'Hammer', lute: 'Lute', bell: 'Bell', gun: 'Pistols and rifles', tome: 'Book', claw: 'Claws' };
const TOP = { hp: 1.5, sp: 1.5, aspd: 1.4, range: 7.5 }, meter = (name, v, top) => { const k = Math.max(1, Math.round((v / top) * 8)); return `<div class="meter"><dt>${name}</dt><dd aria-label="${k} of 8">${Array.from({ length: 8 }, (_, i) => `<i${i < k ? ' class="on"' : ''}></i>`).join('')}</dd></div>`; };
const meters = (t) => `<dl class="meters">${meter('HP', t.hp, TOP.hp)}${meter('SP', t.sp, TOP.sp)}${meter('Speed', t.aspd, TOP.aspd)}${meter('Reach', t.range, TOP.range)}</dl>`;

function classPage(l) {
  const L = LINES[l], T = CLASS_TEXT[l], nov = l === 'novice', name = L.forms[0];
  const block = (tr, lvl, br) => `<article class="stage" id="${slug(formName(l, tr))}"><div class="who"><span class="pic">${hero(l, tr, 3, '../')}</span></div><div class="what"><h3>${esc(formName(l, tr))}</h3><p class="lore">${esc(formLore(l, tr))}</p><p class="when">${lvl}</p></div><ul class="skills">${roadSkills(l, tr > 10 ? tr - 10 : tr, br).map(skill).join('')}</ul></article>`;
  const others = ALL_LINES.filter((k) => k !== l);
  page(`classes/${l}.html`, {
    title: name, here: 'classes.html', desc: `${name}: ${L.blurb} Every evolution and all ${S.LINE_SKILLS[l].length} skills.`,
    main: () => `<div class="wrap" style="--c:${L.color}">
<div class="chead"><div><h1>${esc(name)}</h1><p class="lead">${esc(L.blurb)}</p><p>${prose(l, T.play)}</p>
<dl class="spec"><div><dt>Weapon</dt><dd>${nov ? 'Any' : WEAPON[L.weapon]}</dd></div><div><dt>Armour</dt><dd>${nov ? 'Any' : cap(L.armor)}</dd></div><div><dt>Suits</dt><dd>${FO.suits(l, 0)}</dd></div></dl>${meters(nov ? C.traits({ line: l, equip: {} }) : L)}</div>
<div class="viewer" data-viewer="${l}"><canvas width="142" height="130" aria-label="${esc(name)}, turning on the spot"></canvas><div class="ctl"><label>Form <select>${formsOf(l).map((tr) => `<option value="${formId(l, tr)}">${esc(formName(l, tr))}</option>`).join('')}</select></label><div class="seg" role="group" aria-label="Pose">${[['idle', 'Stand'], ['walk', 'Walk'], ['attack', 'Attack'], ['cast', 'Cast'], ['sit', 'Sit']].map(([k, t], i) => `<button type="button" data-pose="${k}" aria-pressed="${!i}">${t}</button>`).join('')}</div><div class="seg" role="group" aria-label="Body and direction"><button type="button" data-sex="m" aria-pressed="true">Body A</button><button type="button" data-sex="f" aria-pressed="false">Body B</button><button type="button" data-turn="1" aria-label="Turn left">↺</button><button type="button" data-turn="-1" aria-label="Turn right">↻</button></div></div></div></div>
<h2>${nov ? 'Four evolutions' : 'Two roads, eight evolutions'}</h2>
${fork(l, '../', 'h3', '')}
<h2>${nov ? 'Where you begin' : 'The first form'}</h2>
<p class="intro">${nov ? 'Six small skills, and no obligations.' : `These six skills are yours from level ${C.CALL.lv}, and both roads keep them.`}</p>
${block(1, nov ? 'From level 1' : `From level ${C.CALL.lv}`, 0)}
${L.roads.map((r, br) => `<section class="roadpart" id="road-${br + 1}"><h2>${esc(r.name)}</h2><p class="lead">${esc(r.blurb)}</p><p class="intro">${prose(l, T.roads[br])}</p>${nov ? '' : `<p class="intro suits">Suits ${FO.suits(l, br)}.</p>${meters(C.traits({ line: l, br, tier: 2 }))}`}${roadForms(l, br).map((tr, i) => block(tr, `From level ${EVOLVE_BASE[i + 1]}`, br)).join('')}</section>`).join('')}
<h2>The other classes</h2><nav class="others" aria-label="Classes">${others.map((k) => `<a href="${k}.html" style="--c:${LINES[k].color}"><span class="pic">${hero(k, 1, 1, '../')}</span>${esc(LINES[k].forms[0])}</a>`).join('')}</nav>
</div>`,
  });
}
ALL_LINES.forEach(classPage);

page('classes.html', {
  title: 'Classes', here: 'classes.html', desc: 'Ten classes and one who never chose, each with every evolution: two roads and four new forms on each.',
  main: (up) => `<div class="wrap"><h1>Classes</h1><p class="lead">Everybody begins as a Wakeling. At level ${C.CALL.lv} you may choose one of eleven classes, or none of them. At level ${EVOLVE_BASE[1]} your class divides into two roads, and the choice is for good.</p><p>Choose a form to see its skills. ${link(up)('guides/evolution.html', 'How evolving works')}.</p>
<nav class="jump" aria-label="Classes on this page">${[...LINE_IDS, 'novice'].map((l) => `<a href="#${l}" style="--c:${LINES[l].color}">${esc(LINES[l].forms[0])}</a>`).join('')}</nav>
${[...LINE_IDS, 'novice'].map((l) => `<section class="line" id="${l}" style="--c:${LINES[l].color}"><div class="lhead"><h2><a href="${up}classes/${l}.html">${esc(LINES[l].forms[0])}</a></h2><p>${esc(LINES[l].blurb)}</p></div>${fork(l, up, 'h3')}</section>`).join('')}</div>`,
});

// ---- the world
const AREAS = Object.keys(CD.MAP_POS); for (const k of AREAS) if (!AREA_TEXT[k]) throw new Error(`site/text.js says nothing about ${k}`); for (const k of Object.keys(AREA_TEXT)) if (!AREAS.includes(k)) throw new Error(`There is no area called ${k}`);
const gates = (k) => [...new Set((MAPS[k].portals || []).map((p) => p.to || p[2]))].filter((t) => AREAS.includes(t)), bossOf = (k) => MAPS[k].bossMob || (MAPS[k].boss && MAPS[k].boss[2]), levels = (k) => (MAPS[k].lv ? `Level ${MAPS[k].lv.join('–')}` : MAPS[k].pvp ? 'Heroes against heroes' : k === 'derby' ? 'Racing' : 'City');
const kindOf = (k) => (MAPS[k].lv ? 'wild' : MAPS[k].pvp ? 'pvp' : 'town'), sorted = AREAS.filter((k) => MAPS[k].lv).sort((a, b) => MAPS[a].lv[0] - MAPS[b].lv[0]), rest = AREAS.filter((k) => !MAPS[k].lv).sort((a, b) => (kindOf(a) > kindOf(b) ? -1 : 1) || 0);
const pic = (k, up, eager) => `<img src="${up}img/${k === 'haven' ? 'haven-m' : k}.webp" width="1200" height="675" alt="${esc(MAPS[k].name)}"${eager ? '' : ' loading="lazy"'}>`, cardOf = (k, up) => `<a class="area" href="${up}world/${k}.html">${pic(k, up)}<b>${esc(MAPS[k].name)}</b><small>${levels(k)}</small></a>`;
page('world.html', {
  title: 'World', here: 'world.html', desc: `${AREAS.length} areas, from the meadow outside the gate to the inside of a dream, with their monsters, bosses and cards.`,
  main: (up) => `<div class="wrap"><h1>World</h1><p class="lead">A starship fell on a kingdom of mages. Four hundred years later there are towns in the wreck, forests round the engines, and one city that is still up there.</p>
<div class="mapbox" tabindex="0"><div class="map" role="group" aria-label="Map of the world"><img src="${up}img/atlas.png" width="1080" height="640" alt="">${AREAS.map((k) => `<a class="${kindOf(k)}" href="${up}world/${k}.html" style="left:${CD.MAP_POS[k][0] * 2}px;top:${CD.MAP_POS[k][1] * 2 + 14}px"><b>${esc(MAPS[k].name)}</b>${MAPS[k].lv ? `<small>${MAPS[k].lv.join('–')}</small>` : ''}</a>`).join('')}</div></div>
<p class="key"><span class="town">City or meeting place</span><span class="wild">Wild area, with its levels</span><span class="pvp">Heroes fight each other</span></p>
<h2>In the order you meet them</h2><div class="areas">${sorted.map((k) => cardOf(k, up)).join('')}</div>
<h2>Cities, and places to meet</h2><div class="areas">${rest.map((k) => cardOf(k, up)).join('')}</div></div>`,
});
const ROLE = { home: 'Lets cabins', evolve: 'The class that you have, and the road that you are on', doors: 'Shows you the way to the guilds', reset: 'Gives back stat and skill points', operator: 'Storage, travel and save point', siege: 'Starfall Keep and the Little Cup', craft: 'The workbench, and refining', spire: 'The Endless Spire', train: 'The Nine Forty', keeper: 'Unspent Days, and your lamp', curator: 'The cabinet: waking and melting unique gear', astronomer: 'The star map', prompter: 'Second Nights', bailiff: 'Grudges, and the Overdue', nan: 'The Last Minute', glazier: 'What Starglass buys', watch: 'The Long Watch', derby: 'Bets', groom: 'Lets your companion race', parcel: 'A parcel a day', press: 'Photo assignments for the Gazette', quest: 'Quests' };
const SHOP = { smith: 'Weapons, and refining', armorer: 'Armour', alchemist: 'Potions and ore', nomad: 'Supplies and weapons', angler: 'Supplies, charts and the first weapons', tailor: 'Hats, and a leaf to ride', vael: 'The best gear money can buy', pets: 'Eggs', toymaker: 'Presents, and a sleigh', kitemaker: 'Supplies, and a balloon basket', candler: 'Supplies', lastlight: 'Supplies for a very long day', noodler: 'Noodles' };
const RACE = { slime: 'Slime', beast: 'Beast', machine: 'Machine', plant: 'Plant', spirit: 'Spirit', golem: 'Golem', humanoid: 'Humanoid', undead: 'Undead', dragon: 'Dragon', alien: 'Alien' }, SLOT = { accessory: 'relic slot', armor: 'body', weapon: 'weapon', head: 'head', boots: 'boots', cloak: 'cloak', offhand: 'off hand' };
const beast = (id) => { const m = MOBS[id], w = weak(m.el); return `<li class="mob${m.boss ? ' boss' : ''}"><span class="pic">${sprite('monsters', id, (s) => (s.w > 78 || s.h > 74 ? 1 : 2), '../')}</span><div><h3>${esc(m.name)}</h3><p>Level ${m.level} · ${RACE[m.race] || cap(m.race)} · ${el(m.el)}</p>${w.length ? `<p>Weak to ${list(w.map(el))}</p>` : ''}<p class="kind">Card, ${SLOT[m.card[0]] || m.card[0]}: ${esc(describeMods(m.card[1]).join(', '))}</p>${m.boss && I.BOSS_RELIC[id] ? `<p class="kind">Treasure: ${esc(ITEMS[I.BOSS_RELIC[id]].name)}</p>` : ''}</div></li>`; };
const NODE = { ore_b: ITEMS.mt_lime.name, ore_a: ITEMS.mt_amber.name, ore_c: ITEMS.mt_cyan.name, ore_d: ITEMS.mt_violet.name, herb_a: ITEMS.hb_sun.name, herb_b: ITEMS.hb_glow.name, herb_c: ITEMS.hb_dream.name, fish: 'Fishing spots' };
for (const k of AREAS) {
  const A = MAPS[k], mobs = Object.keys(A.mobs || {}).filter((m) => !MOBS[m].hid).sort((a, b) => MOBS[a].level - MOBS[b].level), boss = bossOf(k), folk = (A.npcs || []).filter((p) => ROLE[p.role] || SHOP[p.shop]), said = AR.ARRIVALS[k] && AR.ARRIVALS[k][0], got = Object.entries(A.nodes || {}).filter(([, c]) => c), i = sorted.indexOf(k), fee = M.WARP_COST[k];
  page(`world/${k}.html`, {
    title: A.name, here: 'world.html', desc: AREA_TEXT[k], image: `img/${k === 'haven' ? 'haven-m' : k}.webp`,
    main: (up) => `<div class="wrap"><p class="back"><a href="${up}world.html">World</a></p><h1>${esc(A.name)}</h1><p class="when big">${levels(k)}</p><p class="lead">${esc(AREA_TEXT[k])}</p><div class="shot">${pic(k, up, true)}</div>
${said ? `<blockquote><p>${esc(said[4])}</p><footer>${esc(said[3])}</footer></blockquote>` : ''}
<dl class="spec row"><div><dt>Gates to</dt><dd>${gates(k).map(area(up)).join(', ')}</dd></div>${fee ? `<div><dt>Kestrel fare</dt><dd>${n(fee)} credits</dd></div>` : ''}${got.length ? `<div><dt>To gather</dt><dd>${got.sort((a, b) => b[1] - a[1]).map(([s]) => esc(NODE[s])).join(', ')}</dd></div>` : ''}</dl>
${boss ? `<h2>Boss</h2><ul class="mobs one">${beast(boss)}</ul>` : ''}${mobs.length ? `<h2>Monsters</h2><ul class="mobs">${mobs.map(beast).join('')}</ul>` : ''}
${folk.length ? `<h2>People</h2>${table(['Who', 'What for'], folk.map((p) => [`<b>${esc(p.name)}</b>`, SHOP[p.shop] || ROLE[p.role]]))}` : ''}
${i >= 0 ? `<nav class="prev" aria-label="Areas by level">${i ? `<a href="${sorted[i - 1]}.html"><small>Before</small>${esc(MAPS[sorted[i - 1]].name)}</a>` : '<span></span>'}${i < sorted.length - 1 ? `<a href="${sorted[i + 1]}.html"><small>After</small>${esc(MAPS[sorted[i + 1]].name)}</a>` : ''}</nav>` : ''}</div>`,
  });
}

// ---- the guides
const bosses = Object.values(MOBS).filter((m) => m.boss && !m.hid).sort((a, b) => a.level - b.level), home = (id) => AREAS.find((k) => bossOf(k) === id), SHAPE = { slam: 'Slam', nova: 'Burst', ring: 'Ring', cross: 'Cross', spin: 'Fan', rain: 'Rain', roots: 'Roots', charge: 'Charge' };
const d = { ...C, ...F, ITEMS, WAR: CF.WAR, ISLAND: (await import('../shared/village.js')).ISLAND, GARDEN: await import('../shared/garden.js'), ROCKETS: await import('../shared/rockets.js'), STAT_HELP: CD.STAT_HELP, TRADES: I.TRADES, TRADE_CAP: I.TRADE_CAP, BOND_CAP: I.BOND_CAP, MOUNT_SPEED: I.MOUNT_SPEED, STORE: W.STORE, PARTY_MAX: W.PARTY_MAX, PER_CARD: AL.PER_CARD, HOME: HO.HOME, POSTAGE: PO.POSTAGE, KEEP: RE.KEEP, STALL_SLOTS: RE.STALL_SLOTS, CUP_LV: CU.MINLV, GUILD_COST: R.GUILD_COST, GUILD_MAX: R.GUILD_MAX, bossCount: bosses.length, KEEP_BONUS: grab('shared/realm.js', /keepMods = .*?xpp: (\d+)/), RESET: grab('shared/world.js', /fee = c\.level \* (\d+)/) };
const npc = Object.fromEntries(Object.values(MAPS).flatMap((A) => (A.npcs || []).map((p) => [p.id, p.name])));
const FROM = { tailor: 'Tailor Perrin in Vael', vael: 'Skytrader Odo in Vael', seal: `${ITEMS.seal.name}s, from the Harbormaster in Vael`, spire: `${ITEMS.sigil.name}s, from the Spirekeeper in Vael`, craft: 'The workbench', toymaker: 'The toymaker in Lanternfall', kitemaker: 'The kitemaker in Kitefall Isles' }, DROPS = { manta: 'tidemaw', tome: 'orrery' };
const ctx = (up) => ({
  d, n, pc, table, area: area(up), cls: cls(up), link: link(up), repo: REPO, item: (id) => esc(ITEMS[id].name),
  guilds: LINE_IDS.map((l) => { const q = Q.QUESTS[`j_${l}`]; return [cls(up)(l), esc(MAPS[`g_${l}`].name), esc(npc[q.npc]), `<b>${esc(q.name)}</b>`]; }),
  trials: ALL_LINES.flatMap((l) => LINES[l].roads.flatMap((r, br) => roadForms(l, br).map((tr, i) => { const q = Q.QUESTS[`e_${l}${i + 2}${br ? 'b' : ''}`]; return [`<b>${esc(formName(l, tr))}</b>`, q.lv, esc(q.name), esc(npc[q.npc])]; }))),
  elements: table(['Attack', ...F.ELEMENTS.map((e) => el(e))], F.ELEMENTS.map((a) => [el(a), ...F.ELEMENTS.map((b) => { const m = F.elementMult(a, b); return `<span class="x ${m > 1 ? 'up' : m < 1 ? 'down' : ''}">${pc(m)}</span>`; })]), 'grid'),
  areasByLevel: sorted.map((k) => [MAPS[k].lv.join('–'), area(up)(k), bossOf(k) ? esc(MOBS[bossOf(k)].name) : '']),
  story: Array.from({ length: 30 }, (_, i) => Q.QUESTS[`s${i + 1}`]).filter(Boolean).map((q) => [q.lv, `<b>${esc(q.name)}</b>`, esc(npc[q.npc] || q.npc)]),
  uq: UQ.UNIQUE_IDS.length, sets: Object.entries(UQ.SETS).map(([id, S]) => `<li><b>${esc(S.name)}</b> (${UQ.SET_PARTS[id].length} pieces). ${S.gives.map(([need, b]) => `With ${need}: ${esc([(b.mods ? describeMods(b.mods).join(', ') : ''), ...(b.fx || []).map((f) => PR.tell(f).replace(/\.$/, ''))].filter(Boolean).join('. '))}`).join('. ')}.</li>`).join(''),
  uniques: [['Weapons', 'weapon'], ['Off hand', 'offhand'], ['Armour', 'armor'], ['Hats', 'head'], ['Cloaks', 'cloak'], ['Boots', 'boots'], ['Rings and trinkets', 'acc']].map(([t, slot]) => { const L = UQ.UNIQUE_IDS.filter((k) => UQ.UNIQUES[k].slot === slot).sort((a, b) => UQ.UNIQUES[a].lvl - UQ.UNIQUES[b].lvl); if (!L.length) throw new Error(`no uniques in ${slot}`); return `<h2>${t}</h2>${table(['Level', 'Name', 'What it does', 'From'], L.map((k) => { const u = UQ.UNIQUES[k]; return [u.lvl, `<b>${esc(u.name)}</b>`, u.fx.map((f) => esc(PR.tell(f))).join('<br>'), esc(OV.homeName(k))]; }))}`; }).join(''),
  stars: ST.SIGNS.map((S) => [`<b>${esc(S.name)}</b>`, esc(S.key[0]), S.key[1].map((f) => esc(PR.tell(f))).join('<br>')]), ov: { OVER_LV: OV.OVER_LV, STAR_CAP: ST.STAR_CAP, LAMP_CAP: OV.LAMP_CAP, CAB_STEP: OV.CAB_STEP, WAKES: PR.WAKES },
  tiers: I.TIER_LV.map((l, t) => { const w = ITEMS[`w_sword_${t + 1}`]; return [t + 1, l, esc(w.name), w.mods.atk, t < 6 ? n(w.price) : 'Found only']; }),
  refine: Array.from({ length: 10 }, (_, r) => [`+${r}`, `+${r + 1}`, pc(F.refineRate(r)), F.refineRate(r) === 1 ? '' : `Back to +${r - (r >= 6 ? 2 : 1)}`, `+${F.refineBonus('weapon', r + 1).atk} ATK and MATK`]),
  pages: AL.PAGES.map((p) => [esc(p.name), AREAS.includes(p.map) ? area(up)(p.map) : esc(MAPS[p.map].name), esc(describeMods(p.mods).join(', '))]), relics: Object.values(RL.RELICS).map((r) => [cls(up)(r.line), `<b>${esc(r.name)}</b>`, esc(r.says)]),
  bosses: bosses.map((m) => [m.level, `<b>${esc(m.name)}</b>`, home(m.id) ? area(up)(home(m.id)) : MOBS[m.id].level > 85 ? 'The Last Minute' : 'The Nine Forty', el(m.el), weak(m.el).map(el).join(' ') || 'Nothing', [...new Set(R.MOVES[m.id].map((k) => SHAPE[k]))].join(', '), esc(ITEMS[I.BOSS_RELIC[m.id]].name)]),
  moves: [['Slam', 'A circle where you stand', 'Walk out of it'], ['Burst', 'A large circle round the boss', 'Run away from the boss'], ['Ring', 'A wide ring round the boss, with a hole in the middle', 'Go close to the boss, or far away'], ['Cross', 'Four lines out from the boss', 'Stand between two lines'], ['Fan', 'Six lines, one after another, turning', 'Follow behind the line that has just gone off'], ['Rain, Roots', 'Many small circles, near everybody', 'Keep walking'], ['Charge', 'One line from the boss towards you', 'Step to the side']].map(([a, b, c]) => [`<b>${a}</b>`, b, c]),
  nodes: Object.entries(I.NODES).filter(([s]) => s !== 'fish').sort((a, b) => (a[1][1] < b[1][1] ? 1 : -1) || a[1][2] - b[1][2]).map(([s, N]) => { const best = AREAS.filter((k) => (MAPS[k].nodes || {})[s]).sort((a, b) => MAPS[b].nodes[s] - MAPS[a].nodes[s]).slice(0, 3); return [`<b>${esc(NODE[s])}</b>`, I.TRADES[N[1]], N[2], best.map(area(up)).join(', ')]; }),
  recipes: [...new Set(CR.RECIPES.map((r) => r.g))].map((g) => `<h3>${esc(g)}</h3>${table(['Makes', 'Crafting level', 'From', 'Credits'], CR.RECIPES.filter((r) => r.g === g).sort((a, b) => a.lv - b.lv).map((r) => [`<b>${r.n > 1 ? `${r.n} ` : ''}${esc(ITEMS[r.id].name)}</b>`, r.lv, Object.entries(r.need).map(([k, q]) => `${q} ${esc(ITEMS[k].name)}`).join(', '), n(r.cr)]))}`).join(''),
  pets: Object.entries(I.PETS).map(([id, P]) => [`<b>${esc(P[0])}</b>`, ...[1, I.BOND_CAP].map((b) => esc(describeMods(I.petMods({ id, b })).join(', ')))]),
  mounts: Object.entries(I.MOUNTS).sort((a, b) => a[1][2] - b[1][2]).map(([k, [name, price, l, from]]) => [`<b>${esc(name)}</b>`, l, `${from === 'boss' ? `Sometimes dropped by ${esc(MOBS[DROPS[k]].name)}` : FROM[from]}${price ? `, ${n(price)} credits` : ''}`]),
});
GUIDES.forEach((g, i) => page(`guides/${g.id}.html`, {
  title: g.title, here: 'guides.html', desc: g.lead,
  main: (up) => { const html = g.body(ctx(up)).replace(/<h2>([^<]+)<\/h2>/g, (_, t) => `<h2 id="${slug(t)}">${t}</h2>`), heads = [...html.matchAll(/<h2 id="([^"]+)">([^<]+)</g)]; if (/undefined|NaN|\[object/.test(html)) throw new Error(`${g.id}: ${/.{60}(undefined|NaN|\[object).{40}/.exec(html)}`); return `<div class="wrap read"><p class="back"><a href="${up}guides.html">Guides</a></p><h1>${g.title}</h1><p class="lead">${g.lead}</p>${heads.length > 3 ? `<nav class="toc" aria-label="On this page">${heads.map(([, id, t]) => `<a href="#${id}">${t}</a>`).join('')}</nav>` : ''}<article class="paper">${html}</article><nav class="prev" aria-label="Guides">${i ? `<a href="${GUIDES[i - 1].id}.html"><small>Before</small>${GUIDES[i - 1].title}</a>` : '<span></span>'}${i < GUIDES.length - 1 ? `<a href="${GUIDES[i + 1].id}.html"><small>Next</small>${GUIDES[i + 1].title}</a>` : ''}</nav></div>`; },
}));
const guideList = (up) => `<ul class="guides">${GUIDES.map((g) => `<li><a href="${up}guides/${g.id}.html"><b>${g.title}</b><span>${g.lead}</span></a></li>`).join('')}</ul>`;
page('guides.html', { title: 'Guides', here: 'guides.html', desc: 'How to begin, choose a class, evolve, refine, fish, beat a boss and run a server of your own.', main: (up) => `<div class="wrap"><h1>Guides</h1><p class="lead">New here? Read the first two. The rest can wait until you need them.</p>${guideList(up)}</div>` });

// ---- the front page
const kinds = Object.values(MOBS).filter((m) => !m.hid).length, tales = Object.values(TA.TALES).length, ends = Object.values(TA.TALES).reduce((a, t) => a + (t.ends || []).length, 0), DOORS = [...LINE_IDS, 'novice'];
page('index.html', {
  title: '', cls: 'home', desc: 'An isometric science-fantasy MMORPG for the browser. Eleven classes with two roads of four evolutions each, a world in the wreck of a starship, and stories instead of errands.',
  main: (up) => `<section class="hero"><img src="img/haven.webp" width="1600" height="900" alt="The square in Hollowstar Haven, with a crystal in the middle and heroes of every class around it" fetchpriority="high"><div class="in"><h1 class="logo">Hollowstar<span>Online</span></h1><p>A starship fell on a kingdom of mages. People still live in the wreck.</p><div class="go"><a class="btn gold big" href="play/">Play in your browser</a><a class="btn big" href="guides/first-steps.html">First steps</a></div><small>Single-player, free, nothing to install</small></div></section>
<div class="wrap">
<section class="about"><h2>What is this?</h2><div class="two"><div><p>Hollowstar Online is an isometric role-playing game in the spirit of the classic Ragnarok Online years: click to move, cards in your gear, +10 refining, a town full of people, and a class system worth planning for.</p><p>You come in on the night ferry as a Wakeling, with a stick. From there it is up to you. There are ${AREAS.length} areas between the meadow outside the gate and the inside of somebody's dream, and ${kinds} kinds of monster, ${bosses.length} of them bosses who show you on the ground what they are about to do.</p></div><div><p>The quests are not errands. There are ${tales} scripted tales with ${ends} endings: chases, card games, court cases, a goose. People remember what you did, and some of them write to you afterwards.</p><p>It runs in the browser, and you can play it right here, alone or ${link(up)('guides/play.html', 'with up to three friends in your world')}. Or start a server of your own, and everybody who opens the address shares the same world.</p></div></div></section>
<section class="hall"><h2>The Hall of Eleven Doors</h2><p class="lead">At level ${C.CALL.lv} you may knock on one of eleven doors. Behind each is a guild, and a quest that decides whether you get in.</p>
<div class="doors" role="tablist" aria-label="Classes">${DOORS.map((l, i) => `<button type="button" role="tab" id="t-${l}" aria-controls="p-${l}" aria-selected="${!i}"${i ? ' tabindex="-1"' : ''} style="--c:${LINES[l].color}"${l === 'novice' ? ' class="none"' : ''}><span class="door"><span class="pic">${hero(l, 1, 2, up)}</span></span>${l === 'novice' ? 'No door' : esc(LINES[l].forms[0])}</button>`).join('')}</div>
${DOORS.map((l, i) => `<div class="panel" role="tabpanel" id="p-${l}" aria-labelledby="t-${l}"${i ? ' data-off' : ''} style="--c:${LINES[l].color}"><div class="lhead"><h3>${esc(LINES[l].forms[0])}</h3><p>${esc(LINES[l].blurb)} <a href="classes/${l}.html">All ${S.LINE_SKILLS[l].length} skills</a></p></div>${fork(l, up, 'h4')}</div>`).join('')}
<p><a href="classes.html">See all the classes side by side</a></p></section>
<section><h2>Somewhere to go</h2><a class="mapbox" href="world.html"><img src="img/atlas.png" width="1080" height="640" loading="lazy" alt="The map of the world: a patchwork of countries, with islands in the sky above and in the sea below"></a><div class="areas big">${['isles', 'warrens', 'choir', 'gloam', 'dream', 'yule'].map((k) => cardOf(k, up)).join('')}</div><p><a href="world.html">The map, and all ${AREAS.length} areas</a></p></section>
<section class="nights"><h2>Something to do when you get there</h2>
<div class="night"><img src="img/shot-sky.webp" width="1280" height="720" loading="lazy" alt="A ship with turquoise sails among the clouds, firing at a robber, while a whale with trees on its back swims past"><div><h3>Sail a ship of your own</h3><p>Somebody has left you one, and she leaks. Hold the tiller yourself, go with the wind, and load up in one port what another one is short of. There are robbers who are only late with the rent, islands with something the matter with them, nine people to hire, and one lighthouse too many.</p></div></div>
<div class="night"><img src="img/shot-train.webp" width="1280" height="720" loading="lazy" alt="A fight with a tea trolley in the dining car of the Nine Forty"><div><h3>Ride the Nine Forty</h3><p>A night train that left eighty years ago and has not arrived. Five carriages, different every time, tickets that change how you fight, and an engine that is afraid of the last station. For one to six people.</p></div></div>
<div class="night"><img src="img/shot-house.webp" width="1280" height="720" loading="lazy" alt="A tall, crooked house that looks as if it had been drawn in crayon, with nine of its twelve windows lit, on a snowy square in the evening"><div><h3>Look in at a window</h3><p>In the square in Haven there is a house that nobody has ever been seen going into. The lamplighter lights one of its twelve windows each evening. Climb up: there is somebody behind every one of them, and none of them has ever seen the stairs.</p></div></div>
<div class="night"><img src="img/shot-vault.webp" width="1280" height="720" loading="lazy" alt="A hall full of tall mirrors, where a beam of light is bent by a hand mirror onto a doll as big as a house"><div><h3>Go down under the stairs</h3><p>Somebody once built five small worlds under Haven, for a child who never got to open them. There are locked doors, small keys and one big one, blocks to push, beams of light to bend and boards that are not always there. Every one of them gives you a tool, and at the end there is something very large that used to be a toy.</p></div></div>
<div class="night"><img src="img/shot-isle.webp" width="1280" height="720" loading="lazy" alt="A small green island with a bakery shaped like a loaf, a tea house shaped like a teapot, a house made of books and a balloon with a house under it"><div><h3>Give twelve people a home</h3><p>There is an island outside Haven that is not on the map, because nobody lives there. Name it, choose who gets which piece of ground, and move in a baker who cannot sleep, a watchman who is afraid of the dark, and ten more who did not fit anywhere else. Every one of them has a story. The mayor is a goat.</p></div></div>
<div class="night"><img src="img/shot-cheese.webp" width="1280" height="720" loading="lazy" alt="Ten people with blue and red kerchiefs fighting round a gigantic wheel of cheese on a wooden bridge"><div><h3>Fight a war about a cheese</h3><p>Upper Nettle and Lower Nettle have been at it since 1821. Five against five, one road, and a cheese as tall as a house door: stand close, and it rolls towards the other village. Villagers fill the empty places. Mind the geese, and stop when it is time for tea.</p></div></div>
<div class="night"><img src="img/shot-watch.webp" width="1280" height="720" loading="lazy" alt="The lighthouse at night, with machines on plinths and monsters coming out of the sea"><div><h3>Keep the lamp lit</h3><p>Every night, things come up out of the sea to get at the lighthouse. Build harpoon guns and soup kettles, and hold out through ten waves. Odda will be in the middle of a chapter.</p></div></div>
<div class="night"><img src="img/shot-foundry.webp" width="1280" height="720" loading="lazy" alt="A fight in the Ember Foundry"><div><h3>Climb, fish, duel, furnish</h3><p>There is an endless spire, a castle to fight over, a cup for eight, a newspaper that prints your own photographs, monster racing, a card game that everybody plays, and cabins with bad sofas.</p></div></div>
<div class="night"><img src="img/lastlight.webp" width="1200" height="675" loading="lazy" alt="Lastlight, a small town round a lighthouse at the edge of the map"><div><h3>Walk off the edge of the map</h3><p>After level 80 there is a town called Lastlight, where people keep the days that never happened. Live through one, fight an old boss on its second night, or wake up the very last minute. There are ${UQ.UNIQUE_IDS.length} unique weapons and pieces of armour to find on the way, and every one of them does something of its own.</p></div></div>
<p><a href="guides/overmorrow.html">After level 80</a> · <a href="guides/uniques.html">All the unique gear</a> · <a href="guides/together.html">Things to do together</a></p></section>
<section><h2>Guides</h2>${guideList(up)}</section>
</div>`,
});
page('404.html', { title: 'Not here', desc: 'There is no page here.', main: () => `<div class="wrap"><h1>There is no page here</h1><p class="lead">The path is there on most days. Try <a href="${URL_}">the front page</a>.</p></div>` });
writeFileSync(at('_site/404.html'), readFileSync(at('_site/404.html'), 'utf8').replace('<head>', `<head>\n<base href="${URL_}">`));
// ---- every link and every picture has to lead somewhere
const files = new Set(readdirSync(at('_site'), { recursive: true }).map((f) => f.replaceAll('\\', '/'))), pages = [...files].filter((f) => f.endsWith('.html') && !f.startsWith('play/') && f !== '404.html'), text = Object.fromEntries(pages.map((f) => [f, readFileSync(at(`_site/${f}`), 'utf8')])), bad = [];
for (const f of pages) {
  const ids = [...text[f].matchAll(/ id="([^"]+)"/g)].map((m) => m[1]); if (new Set(ids).size < ids.length) bad.push(`${f} uses an id twice: ${ids.filter((x, i) => ids.indexOf(x) < i)}`);
  for (const [, a, b] of text[f].matchAll(/(?:href|src)="([^"]*)"|url\(([^)]+)\)/g)) {
    const u = a || b; if (!u || /^https?:/.test(u)) continue; const [p, h] = u.split('#'), to = p ? new URL(p, `http://x/${f}`).pathname.slice(1).replace(/(^|\/)$/, '$1index.html') : f;
    if (!files.has(to) || (h && text[to] && !text[to].includes(` id="${h}"`))) bad.push(`${f} links to ${u}`);
  }
}
if (bad.length) { console.error(bad.join('\n')); process.exit(1); }
console.log(`_site/ is ready: ${pages.length} pages, and the game under play/.`); process.exit(0);
