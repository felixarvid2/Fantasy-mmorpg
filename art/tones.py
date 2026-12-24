"""Gives the people of the world their own skin, without drawing them again: only the palette of the sheet is changed.
`python tones.py` is for sheets that were drawn before there were tones. Whatever is drawn now gets the right one at once."""
import sys

import lastfolk  # noqa: F401  registers everybody
import weather  # noqa: F401
import fellows
import monsters as M
import portraits
from chibi import palette
from kit import *

if __name__ == "__main__":
    base = [tuple(int(v) for v in c) for c in palette(M.NPCS["smith"]).ramps["skin"]]
    for name in [*M.NPCS, *fellows.FELLOWS]:
        t = portraits.FELLOW_TONE.get(name, 0) if name in fellows.FELLOWS else M.npc(name).get("tone", 0)
        path = OUT / "npcs" / f"{name}.png"
        if not t or not path.exists():
            continue
        im = Image.open(path)
        p = im.getpalette()
        new, n = [tuple(int(v) for v in c) for c in M.tone_ramp(t)], 0
        for i in range(len(p) // 3):
            c = tuple(p[i * 3:i * 3 + 3])
            if c in base:
                p[i * 3:i * 3 + 3] = list(new[base.index(c)])
                n += 1
        if n:
            im.putpalette(p)
            im.save(path, transparency=0, optimize=True)
        print(name, t, n, "ramps" if n else "untouched", file=sys.stdout)
