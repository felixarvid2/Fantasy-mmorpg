// Puts the two hundred modules of the browser version into one file, so that a page loads in one go instead of asking for them one after the other.
// Every name at the top of a module gets a tail of its own (`lv` in module 17 becomes `lv$h`), which means that nothing inside a function can ever hide it.
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { parse } from './vendor/acorn.mjs';

const names = (p, out = []) => { // every name that a pattern makes
  if (!p) return out;
  if (p.type === 'Identifier') out.push(p.name);
  else if (p.type === 'ObjectPattern') p.properties.forEach((q) => names(q.type === 'RestElement' ? q.argument : q.value, out));
  else if (p.type === 'ArrayPattern') p.elements.forEach((q) => names(q, out));
  else if (p.type === 'AssignmentPattern') names(p.left, out);
  else if (p.type === 'RestElement') names(p.argument, out);
  return out;
};
const isFn = (n) => /Function/.test(n.type);
const kids = (n) => Object.values(n).flatMap((v) => (Array.isArray(v) ? v : [v])).filter((v) => v && typeof v === 'object' && typeof v.type === 'string');
const hoisted = (n, S) => { // `var` belongs to the function
  for (const q of kids(n)) { if (q.type === 'VariableDeclaration' && q.kind === 'var') q.declarations.forEach((d) => names(d.id).forEach((k) => S.add(k))); if (!isFn(q) && q.type !== 'StaticBlock') hoisted(q, S); }
};
const own = (L, S) => { // what a block itself declares
  for (let q of L) {
    if (q.type === 'ExportNamedDeclaration' && q.declaration) q = q.declaration;
    if (q.type === 'VariableDeclaration' && q.kind !== 'var') q.declarations.forEach((d) => names(d.id).forEach((k) => S.add(k)));
    else if ((q.type === 'FunctionDeclaration' || q.type === 'ClassDeclaration') && q.id) S.add(q.id.name);
  }
  return S;
};
const seek = (n, f) => { f(n); kids(n).forEach((q) => seek(q, f)); };

const outside = (n) => /\/vendor\//.test(n.source.value); // a big library that is only fetched when it is wanted

export function pack(entry) {
  const mods = new Map(), order = [];
  const load = (file) => {
    if (mods.has(file)) return;
    const src = readFileSync(file, 'utf8'), notes = [], ast = parse(src, { ecmaVersion: 'latest', sourceType: 'module', onComment: (block, t, s, e) => notes.push([s, e]) });
    const M = { file, src, ast, notes, id: `$${mods.size.toString(36)}`, from: new Map(), out: new Map(), late: new Map() }; mods.set(file, M);
    for (const n of ast.body) {
      if (n.type === 'ExportAllDeclaration' || n.type === 'ExportDefaultDeclaration') throw new Error(`${file}: ${n.type} is not something that this can do`);
      if (n.source) load(resolve(dirname(file), n.source.value));
    }
    order.push(M);
  };
  load(resolve(entry));
  for (let i = 0; i < order.length; i++) seek(order[i].ast, (n) => { if (n.type === 'ImportExpression' && !outside(n)) { const f = resolve(dirname(order[i].file), n.source.value); load(f); order[i].late.set(n, f); } });
  for (const M of order) {
    M.top = own(M.ast.body, new Set()); hoisted(M.ast, M.top); const at = (n) => resolve(dirname(M.file), n.source.value);
    for (const n of M.ast.body) {
      if (n.type === 'ImportDeclaration') for (const s of n.specifiers) { if (s.type !== 'ImportSpecifier') throw new Error(`${M.file}: ${s.type}`); M.from.set(s.local.name, [at(n), s.imported.name]); }
      else if (n.type === 'ExportNamedDeclaration') {
        if (n.declaration) { own([n], new Set()).forEach((k) => M.out.set(k, k)); if (n.declaration.kind === 'var') throw new Error(`${M.file}: export var`); }
        for (const s of n.specifiers) { const k = s.local.name; if (n.source) M.from.set(`*${k}`, [at(n), k]); M.out.set(s.exported.name, n.source ? `*${k}` : k); }
      }
    }
  }
  const real = (M, k) => { // the name that somebody else's name has got by now
    if (!M.from.has(k)) return `${k}${M.id}`;
    const [f, q] = M.from.get(k), N = mods.get(f); if (!N.out.has(q)) throw new Error(`${M.file} wants ${q} from ${f}, and it is not there`); return real(N, N.out.get(q));
  };
  return { code: order.map((M) => rewrite(M, mods, real)).join('\n;\n'), files: order.map((M) => M.file) };
}

function rewrite(M, mods, real) {
  const cuts = M.notes.map(([s, e]) => [s, e, /\n/.test(M.src.slice(s, e)) ? '\n' : ' ']), known = (k) => M.top.has(k) || M.from.has(k);
  const use = (n, sc, short) => { const k = n.name; if (known(k) && !sc.some((S) => S.has(k))) cuts.push([n.start, n.end, `${short ? `${k}: ` : ''}${real(M, k)}`]); };
  const all = (L, sc) => L.forEach((q) => q && walk(q, sc));
  const pattern = (p, sc) => {
    if (!p) return;
    if (p.type === 'Identifier') use(p, sc);
    else if (p.type === 'ArrayPattern') p.elements.forEach((q) => pattern(q, sc));
    else if (p.type === 'AssignmentPattern') { pattern(p.left, sc); walk(p.right, sc); }
    else if (p.type === 'RestElement') pattern(p.argument, sc);
    else if (p.type === 'ObjectPattern') {
      for (const q of p.properties) {
        if (q.type === 'RestElement') { pattern(q.argument, sc); continue; } if (q.computed) walk(q.key, sc);
        if (!q.shorthand) pattern(q.value, sc); else if (q.value.type === 'AssignmentPattern') { use(q.value.left, sc, true); walk(q.value.right, sc); } else use(q.value, sc, true);
      }
    } else walk(p, sc);
  };
  const fn = (n, sc) => {
    const S = new Set(), block = n.body.type === 'BlockStatement', to = [...sc, S]; if (n.type === 'FunctionExpression' && n.id) S.add(n.id.name); if (n.type !== 'ArrowFunctionExpression') S.add('arguments');
    n.params.forEach((p) => names(p).forEach((k) => S.add(k))); if (block) { hoisted(n.body, S); own(n.body.body, S); } n.params.forEach((p) => pattern(p, to)); if (block) all(n.body.body, to); else walk(n.body, to);
  };
  const klass = (n, sc) => {
    const to = n.type === 'ClassExpression' && n.id ? [...sc, new Set([n.id.name])] : sc; if (n.type === 'ClassDeclaration') use(n.id, sc); if (n.superClass) walk(n.superClass, to);
    for (const q of n.body.body) { if (q.type === 'StaticBlock') { const S = own(q.body, new Set()); hoisted(q, S); all(q.body, [...to, S]); continue; } if (q.computed) walk(q.key, to); if (q.value) walk(q.value, to); }
  };
  const loop = (d) => (d && d.type === 'VariableDeclaration' ? own([d], new Set()) : new Set());
  function walk(n, sc) {
    switch (n.type) {
      case 'Identifier': return use(n, sc);
      case 'FunctionDeclaration': use(n.id, sc); return fn(n, sc);
      case 'FunctionExpression': case 'ArrowFunctionExpression': return fn(n, sc);
      case 'ClassDeclaration': case 'ClassExpression': return klass(n, sc);
      case 'BlockStatement': return all(n.body, [...sc, own(n.body, new Set())]);
      case 'SwitchStatement': { walk(n.discriminant, sc); const S = [...sc, own(n.cases.flatMap((c) => c.consequent), new Set())]; for (const c of n.cases) { if (c.test) walk(c.test, S); all(c.consequent, S); } return undefined; }
      case 'ForStatement': return all([n.init, n.test, n.update, n.body], [...sc, loop(n.init)]);
      case 'ForInStatement': case 'ForOfStatement': { const S = [...sc, loop(n.left)]; if (n.left.type === 'VariableDeclaration') walk(n.left, S); else pattern(n.left, S); walk(n.right, S); return walk(n.body, S); }
      case 'VariableDeclaration': return n.declarations.forEach((d) => { pattern(d.id, sc); if (d.init) walk(d.init, sc); });
      case 'AssignmentExpression': pattern(n.left, sc); return walk(n.right, sc);
      case 'CatchClause': { const S = [...sc, new Set(names(n.param))]; pattern(n.param, S); return walk(n.body, S); }
      case 'MemberExpression': walk(n.object, sc); if (n.computed) walk(n.property, sc); return undefined;
      case 'Property': if (n.computed) walk(n.key, sc); return n.shorthand ? use(n.value, sc, true) : walk(n.value, sc);
      case 'LabeledStatement': return walk(n.body, sc);
      case 'BreakStatement': case 'ContinueStatement': case 'MetaProperty': return undefined;
      case 'ImportExpression': { if (outside(n)) return undefined; const N = mods.get(M.late.get(n)); cuts.push([n.start, n.end, `Promise.resolve({ ${[...N.out].map(([k, v]) => `${k}: ${real(N, v)}`).join(', ')} })`]); return undefined; }
      default: return all(kids(n), sc);
    }
  }
  for (const n of M.ast.body) {
    if (n.type === 'ImportDeclaration' || (n.type === 'ExportNamedDeclaration' && !n.declaration)) cuts.push([n.start, n.end, '']);
    else if (n.type === 'ExportNamedDeclaration') { cuts.push([n.start, n.declaration.start, '']); walk(n.declaration, []); } else walk(n, []);
  }
  cuts.sort((a, b) => a[0] - b[0] || a[1] - b[1]); let out = '', at = 0;
  for (const [s, e, t] of cuts) { if (s < at) continue; out += M.src.slice(at, s) + t; at = e; }
  return out + M.src.slice(at);
}
