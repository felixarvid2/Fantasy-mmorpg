// Persistence on Node's built-in SQLite. Characters are stored as one JSON document each.
import { DatabaseSync } from 'node:sqlite';
import { mkdirSync } from 'node:fs';
import { dirname } from 'node:path';
import { randomBytes, scrypt, timingSafeEqual } from 'node:crypto';
import { promisify } from 'node:util';

const kdf = promisify(scrypt);
const HASH = { N: 16384, r: 8, p: 1 };

export function openDb(file) {
  if (file !== ':memory:') mkdirSync(dirname(file), { recursive: true });
  const db = new DatabaseSync(file);
  db.exec(`PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL; PRAGMA foreign_keys=ON;
    CREATE TABLE IF NOT EXISTS accounts(id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE COLLATE NOCASE, salt BLOB NOT NULL, hash BLOB NOT NULL, created INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS chars(id INTEGER PRIMARY KEY, account INTEGER NOT NULL REFERENCES accounts(id), name TEXT NOT NULL UNIQUE COLLATE NOCASE, data TEXT NOT NULL, updated INTEGER NOT NULL);
    CREATE INDEX IF NOT EXISTS chars_account ON chars(account);
    CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY, data TEXT NOT NULL);`);
  const q = {
    acc: db.prepare('SELECT * FROM accounts WHERE name=?'), addAcc: db.prepare('INSERT INTO accounts(name,salt,hash,created) VALUES(?,?,?,?)'),
    list: db.prepare('SELECT data FROM chars WHERE account=? ORDER BY id'), one: db.prepare('SELECT data FROM chars WHERE account=? AND name=?'), taken: db.prepare('SELECT 1 FROM chars WHERE name=?'),
    add: db.prepare('INSERT INTO chars(account,name,data,updated) VALUES(?,?,?,?)'), save: db.prepare('UPDATE chars SET data=?, updated=? WHERE name=?'), del: db.prepare('DELETE FROM chars WHERE account=? AND name=?'),
  };
  const dummy = { salt: randomBytes(16), hash: randomBytes(32) };
  return {
    async register(name, pass) {
      if (q.acc.get(name)) throw new Error('That account name is taken.');
      const salt = randomBytes(16), hash = await kdf(pass, salt, 32, HASH);
      try { return Number(q.addAcc.run(name, salt, hash, Date.now()).lastInsertRowid); } catch { throw new Error('That account name is taken.'); }
    },
    async login(name, pass) { // same work whether or not the account exists
      const a = q.acc.get(name), h = await kdf(pass, a ? a.salt : dummy.salt, 32, HASH);
      if (!timingSafeEqual(h, Buffer.from(a ? a.hash : dummy.hash)) || !a) throw new Error('Wrong account name or password.');
      return a.id;
    },
    chars: (account) => q.list.all(account).map((r) => JSON.parse(r.data)),
    char: (account, name) => { const r = q.one.get(account, name); return r ? JSON.parse(r.data) : null; },
    nameTaken: (name) => !!q.taken.get(name),
    nameOf: (name) => db.prepare('SELECT name FROM chars WHERE name=?').get(name)?.name || '',
    addChar: (account, c) => { q.add.run(account, c.name, JSON.stringify(c), Date.now()); },
    saveChar: (c) => { q.save.run(JSON.stringify(c), Date.now(), c.name); },
    meta: () => { const r = db.prepare('SELECT data FROM meta WHERE k=?').get('world'); return r ? JSON.parse(r.data) : null; },
    saveMeta: (m) => { db.prepare('INSERT INTO meta(k,data) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET data=excluded.data').run('world', JSON.stringify(m)); },
    delChar: (account, name) => { q.del.run(account, name); },
    tx(f) { db.exec('BEGIN'); try { f(); db.exec('COMMIT'); } catch (e) { db.exec('ROLLBACK'); throw e; } },
    close: () => db.close(),
  };
}
