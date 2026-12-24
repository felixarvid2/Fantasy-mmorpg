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
import { TALL } from './tall.js';
import { TABLE } from './table.js';
import { SKYWARD } from './skyward.js';
import { STORY as CHAPTERS } from './story.js';
import { KEEPSAKES } from './keepsakes.js';
import { FINALES } from './finales.js';
import { JOBS } from './jobs.js';
import { DAWN } from './dawn.js';
import { SHAPES } from './shapes.js';
import { EXPRESS } from './express.js';
import { VIGIL } from './watch.js';
import { PAPER } from './paper.js';
import { CRAFT } from '../craft/index.js';
const STORY = { ...CHAPTERS, ...KEEPSAKES, ...FINALES, ...DAWN, ...SHAPES, ...CRAFT };
export const TALES = { ...EARLY, ...MIDDLE, ...LATE, ...LAST, ...OATHS, ...SAGA, ...ODD, ...NIGHT, ...NIGHT2, ...TALL, ...TABLE, ...SKYWARD, ...STORY, ...JOBS, ...EXPRESS, ...VIGIL, ...PAPER };
export const STORY_IDS = Object.keys(STORY); // chapters of the ordinary quests; name, npc and pay come from shared/quests.js
export const TALE_IDS = Object.keys(TALES).filter((id) => !STORY[id] && !TALES[id].job).sort((a, b) => TALES[a].lv - TALES[b].lv);
