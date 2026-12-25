// What is new since you were last here: told once to a hero who has been away, and kept in the menu.
import { canMeet } from './together.js';
import { MAPS, season } from '../shared/maps.js';
import { QUESTS } from '../shared/quests.js';
import { sfx } from './audio.js';

const EDITION = 6, NEW = ['rocket', 'frogs', 'woolly', 'hiccup', 'collect', 'nose', 'queue', 'manners', 'mittens', 'crab', 'points', 'waltz', 'blank', 'tugofwar'].map((k) => `t_${k}`), COMPANY = ['ajar', 'ticking', 'unhurried', 'returned', 'change', 'thirdbranch', 'knocking', 'cabbage', 'ninthplace'].map((k) => `t_${k}`);

export const newsGame = {
  // wait until nothing else is going on. Somebody who starts today has nothing to catch up with
  newsSoon(n = 0) {
    clearTimeout(this.newsT); const U = this.ui, S = U && U.set; if (!S || S.news === EDITION || n > 400) return; this.newsT = setTimeout(() => {
      const m = this.me; if (!m || !this.playing) return this.newsSoon(n + 1); if (m.level < 4) return U.newsRead(); const c = document.querySelector('.bannered, .cine'); if (this.stage || this.war || this.warQ || this.dead || this.arriving || c || Object.keys(U.wins).length || this.target || this.foes().some((e) => Math.hypot(e.x - this.my.x, e.y - this.my.y) < 12)) return this.newsSoon(n + 1);
      U.newsRead(); U.open('news', 'What is new'); }, 3000);
  },
};
export const newsUi = ({ h, btn, store }) => ({
  newsRead() { this.set.news = EDITION; store.set('hs.settings', this.set); },
  w_news() {
    const g = this.g, me = g.me, go = (f) => () => { this.close('news', true); f(); }, way = (k) => btn('Show me the way', go(() => this.showPlace(k)), 'sm'), quest = (id) => h('li', {}, h('button', { type: 'button', class: 'lnk', onclick: go(() => { sfx('good'); this.showWay(id); }) }, QUESTS[id].name), h('small', {}, ` level ${QUESTS[id].lv}`)), row = (t, m, ...b) => h('article', {}, h('h4', {}, t), h('p', {}, m), b.some(Boolean) ? h('div', { class: 'row' }, b) : null);
    const open = (L) => L.filter((id) => QUESTS[id] && this.qstate(id)).sort((a, b) => QUESTS[b].lv - QUESTS[a].lv), T = open(NEW).slice(0, 5), F = open(COMPANY).slice(0, 3), n = Object.keys((g.ext && g.ext.fel) || {}).length;
    return [h('div', { class: 'scroll news' },
      row('Rockets', `Fuse Wetherby stands by the square in Haven with a cart full of them. Put together a show of your own, moment by moment, write your name in the sky, and light it wherever you like.${season === 'winter' ? ' On New Year\'s Eve there is one every ten minutes in Haven. At midnight there is THE one.' : ''}`, btn('Make a show', go(() => this.openShow()), 'sm')),
      row('A garden on the island', `Sixteen beds, and Wilbur Loam, who says good morning to every one of them. Two flowers that bloom side by side give a seed of something in between. There are 96 to find, and every one of them is a rocket too.${this.vil() ? '' : ' You need an island first.'}`, this.vil() && btn('The garden', go(() => { this.garTab = 'beds'; this.send({ t: 'gar', a: 'state' }); this.open('garden', 'The garden'); }), 'sm')),
      row('Presents under the ground', `Odile Underhay in Haven has looked into holes all her life, for something that she heard under the stairs when she was seven. Five vaults full of doors, keys, blocks, lamps and mirrors, a new tool in each, and something big at the end. The vaults have got music of their own now, too.${me.level < 12 ? ' From level 12.' : ''}`, me.level >= 12 && this.qstate('t_present1') && btn('Show me the way', go(() => { sfx('good'); this.showWay('t_present1'); }), 'sm'), btn('The five presents', go(() => this.open('vaults', 'Presents Under the Ground')), 'sm')),
      me.level >= 12 && row('The Sunday House', `It takes a big one and a small one. Fifteen rooms with doors, plates, tin cats and holes, and you are both of them: change over whenever you like, and throw the small one across. Or bring a friend, and be one each.${me.level < 15 ? ' From level 15.' : ''}`, me.level >= 15 && this.qstate('t_sunday') && btn('Show me the way', go(() => { sfx('good'); this.showWay('t_sunday'); }), 'sm'), this.sunDone() && btn('The drawer', go(() => this.open('drawer', 'The Drawer Full of Rooms')), 'sm')),
      row('The Cheese War', `Five against five, one road, and one very large cheese. Stand close to it, and it rolls. Old Magda in Haven takes names, and villagers fill the empty places.${me.level < 8 ? ' From level 8.' : ''}`, me.level >= 8 && !(g.war || g.stage) && btn('Sign up', go(() => this.send({ t: 'cw', a: 'join' })), 'sm'), btn('How it works', go(() => this.open('war', 'The Cheese War')), 'sm')),
      season === 'winter' && !me.done.includes('t_nightround') && row('The Night Round', 'Only in December, and a few days into the new year. Somebody has to go round Haven in the dark with the parcels, and the snow has eaten the labels.', this.qstate('t_nightround') && btn('Show me the way', go(() => { sfx('good'); this.showWay('t_nightround'); }), 'sm')),
      row('Weapons that show it', 'From +4 your weapon begins to shine, and a +10 lights up the street. Unique weapons look like the thing that they do: fire burns, frost falls, and one that steals life drips.', btn('Bag', go(() => this.open('bag')), 'sm')),
      canMeet() && row('Friends over', 'Up to three friends can visit your world, straight from browser to browser. No server and no accounts. Send them a link, and paste what you get back.', btn('Invite a friend', go(() => { this.socTab = 'visit'; this.open('party', 'Party and guild'); }), 'sm')),
      row('An island that is not on the map', `Nobody lives there, so it is not there. Clementine Halfpenny, by the south road in Haven, would very much like somebody to. Give it a name, build twelve houses where you like, and see who moves in.${me.level < 10 ? ' From level 10.' : ''}`, btn('The island', go(() => { this.vilAt = this.vilWho = null; this.open('village', g.vilName()); }), 'sm')),
      row('Postcards', 'Every tale leaves you a picture of how it looked when it ended. Collect them, read the backs, and put the best ones on an easel at home.', btn('The shoebox', go(() => { this.viewAt = this.views = this.easelAt = null; this.open('shoebox', 'Postcards'); }), 'sm')),
      row('A house with twelve windows', 'It stands on the square in Haven, and nobody has ever been seen going in. The lamplighter has oil for one window an evening. She lights it, you climb up, and look in.', g.mapId !== 'haven' && way('haven'), btn('The house', go(() => { this.paneAt = null; this.open('panes', 'The house with twelve windows'); }), 'sm')),
      row('Nine cases for Inspector Moth', 'Look for evidence, listen to people, and find the thing that does not fit.', btn('The casebook', go(() => this.open('casebook', 'The casebook')), 'sm')),
      row('Everybody has got a face', 'People show what they feel when they talk, thirty-three monsters have got new bodies, and your biggest skills have learnt to make an entrance.'),
      T.length > 0 && h('article', {}, h('h4', {}, 'New tales for you'), h('p', {}, 'Choose one, and the arrow shows you who to talk to.'), h('ul', {}, T.map(quest))),
      row('Fellows', `Eight people who will travel with you, fight beside you and talk to each other about it. Each of them has a tale first.${n ? ` ${n} of them ${n > 1 ? 'have' : 'has'} joined you.` : ''}`, F.length > 0 && h('ul', {}, F.map(quest))),
      row('Every boss has a trick', 'Stand still, hide, catch the lights, take the parcel back. Read the strip under its name. If you follow the rule, the boss loses its balance, and you hit much harder.', btn('Bestiary', go(() => this.open('bestiary')), 'sm')),
      row('Reactions', 'Put two different elements on the same monster, and something happens. There are seventeen to find.', btn('The notebook', go(() => this.open('react', 'Reactions')), 'sm')),
      row('Odd things', 'Three in every area. They glint when you come close, and the map has a hint for each of them.', btn('The map', go(() => this.open('world')), 'sm')),
      row(MAPS.orchard.name, `A new place for level ${MAPS.orchard.lv[0]} to ${MAPS.orchard.lv[1]}, where clouds grow on trees.${me.level > MAPS.orchard.lv[1] + 5 ? ' You are too strong for it by now, but the people there have still got tales to tell.' : ''}`, g.mapId !== 'orchard' && way('orchard')),
      row('Sets, keys and a gamepad', 'Keep four sets of gear in your bag, and change with Alt and a number. You can move every key, and plug in a gamepad.', btn('Bag', go(() => this.open('bag')), 'sm'), btn('Keys and gamepad', go(() => this.open('controls')), 'sm')), g.net.solo && row('Take a hero along', 'Your heroes live in this browser only. In the list of heroes there is now "Take along" under each of them: it turns a hero into a piece of text, to keep safe or to paste into another browser.')),
    h('div', { class: 'row' }, btn('Go and play', () => this.close('news'), 'pri'))];
  },
});
