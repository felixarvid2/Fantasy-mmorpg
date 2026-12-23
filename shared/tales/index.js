// The repertoire. Each tale: who asks, where it plays, how it can end, and `run`, the play itself (see shared/stage.js).
import { EARLY } from './early.js';
import { MIDDLE } from './middle.js';
import { LATE } from './late.js';
import { LAST } from './last.js';
import { OATHS } from './oaths.js';
import { SAGA } from './saga.js';
import { ODD } from './odd.js';
import { NIGHT } from './night.js';
import { NIGHT2 } from './night2.js';
export const TALES = { ...EARLY, ...MIDDLE, ...LATE, ...LAST, ...OATHS, ...SAGA, ...ODD, ...NIGHT, ...NIGHT2 };
export const TALE_IDS = Object.keys(TALES).sort((a, b) => TALES[a].lv - TALES[b].lv);
