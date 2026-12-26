// Every quest that makes somebody into something: one for each class, and one for each form on each road.
import { CRAFT } from './kit.js';
import './vanguard.js';
import './arcanist.js';
import './strider.js';
import './shade.js';
import './acolyte.js';
import './tinker.js';
import './minstrel.js';
import './caller.js';
import './gunner.js';
import './summoner.js';
import './changer.js';
import './novice.js';
export { CRAFT };
export const joinQuest = (line) => `j_${line}`;
