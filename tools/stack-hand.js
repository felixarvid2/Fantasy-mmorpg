// One pair of hands for build-solo: takes a list of pictures, puts them into one file, and throws the single ones away.
import { readFileSync, rmSync, writeFileSync } from 'node:fs';
import { parentPort } from 'node:worker_threads';
import { stack } from './stack.js';
const at = (p) => new URL(`../dist/assets/${p}`, import.meta.url);
parentPort.on('message', ({ to, names, note }) => { const S = stack(names.map((n) => readFileSync(at(n))), note); for (const n of names) rmSync(at(n)); writeFileSync(at(to), S.png); parentPort.postMessage({ to, names, at: S.at }); });
