# Hollowstar Online

An isometric science-fantasy MMORPG for the browser, inspired by the classic Ragnarok Online era: click to move, cards in your gear, +10 refining, a town full of players and a job system worth planning for. The world, the names and all the art are original.

A starship fell on a kingdom of mages. People still live in the wreck.

![Hollowstar Haven](docs/town.png)

![A fight in the Ember Foundry](docs/foundry.png)

## Play

You need Node 22.13 or newer.

```
npm install
npm start          # http://localhost:8080
```

Everyone who opens that address shares the same world. Accounts and heroes are stored in `data/world.db` (SQLite).

| Variable | Default | What it does |
| --- | --- | --- |
| `PORT`, `HOST` | `8080`, all interfaces | Where the server listens |
| `DB_FILE` | `data/world.db` | Database file |
| `BOTS` | `0` | Number of simulated adventurers |
| `XP_RATE`, `DROP_RATE` | `1` | Server rates |
| `MAX_PLAYERS` | `500` | Player limit |
| `TRUST_PROXY=1` | off | Read the client address from `X-Forwarded-For`. Only behind your own proxy |
| `DEV=1` | off | Developer commands. **Never on a public server** |

There is a `Dockerfile`. Mount a volume for `data/`, and put a TLS proxy that forwards WebSockets in front of a public server: passwords travel over the same connection as the game.

`npm run solo` builds `dist/`, a static single-player preview where the same simulation runs in the page with simulated adventurers. It cannot connect players to each other.

## What is in it

**Six classes, two evolutions each** (at level 20 and 40, after a trial), 12 skills per class:

| Start | First evolution | Second evolution |
| --- | --- | --- |
| Vanguard | Runeguard | Aegis Paragon |
| Arcanist | Voidweaver | Singularity Sage |
| Strider | Railhunter | Starpiercer |
| Shade | Phasewalker | Eclipse Reaper |
| Acolyte | Luminary | Seraph Archon |
| Tinker | Machinist | Titan Architect |

- **79 monsters**, seven of them bosses, each with its own card and eight-direction animation
- **11 areas**, from the town and starter meadow to a dungeon, a shattered orbit and a player-versus-player arena
- Six stats, HIT and FLEE, seven elements, base and job levels, level cap 60
- Gear with card slots, refining, storage, shops, player trading, parties with shared XP, quests, a bestiary, chat and emotes
- Keyboard and mouse, or touch on a phone

Controls: click or WASD to move, click a monster to attack, `Space` nearest target, `1`-`9` and `Q E R F G X C T Y` hotbar, `Z` pick up or talk, `V` sit, `Enter` chat. The menu lists the rest.

## How it is built

```
shared/   game data, formulas and the world simulation (no I/O, runs in Node and in the page)
server/   HTTP, WebSocket, accounts, SQLite
client/   the browser client: Canvas 2D world, DOM interface, no build step
art/      Python source for every sprite, tile and icon
test/     npm test
tools/    load test and solo build
```

The server decides everything. A client only sends intentions such as "walk here" or "use this skill", so a modified client cannot give itself items, levels or speed.

`npm test` checks the data, every skill of every class, evolution, trading, hostile input, accounts, persistence and ten simulated minutes with 24 adventurers. `node tools/bots.js 50 30` puts 50 real WebSocket clients on a running server for 30 seconds; start that server with `DEV=1`, which lifts the limit of 20 logins a minute per address.

## Art

Every sprite is sculpted and rendered in code with [PixelForge](https://github.com/saldestechnology/pixelforge). The results are committed, so you only need this to change the art:

```
cd art
pip install -r requirements.txt
python heroes.py && python monsters.py && python props.py && python terrain.py && python icons.py
```

`python monsters.py glimmop` renders one monster.

Fonts: Chakra Petch and Grenze Gotisch, both under the SIL Open Font License (texts in `client/assets/fonts/`).
