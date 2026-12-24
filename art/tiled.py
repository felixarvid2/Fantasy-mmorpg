"""One 64x32 diamond per kind of ground, for the Tiled map editor. Run after terrain.py."""
import json
from pathlib import Path
import numpy as np
from PIL import Image

W = Path(__file__).parent.parent / "client/assets/world"
meta = json.loads((W / "terrain.json").read_text())
ter, liq = Image.open(W / "terrain.png").convert("RGBA"), Image.open(W / "liquid.png").convert("RGBA")
cols, n = ter.width // meta["w"], len(meta["tex"]) + len(meta["liquid"])
y, x = np.mgrid[0:32, 0:64]
mask = Image.fromarray(((np.abs(x - 31.5) / 32 + np.abs(y - 15.5) / 16 <= 1.02) * 255).astype(np.uint8))
out = Image.new("RGBA", (64 * 8, 32 * ((n + 7) // 8)))
for i in range(n):
    k = i - len(meta["tex"])
    src, a, b = (ter, (i % cols) * meta["w"], (i // cols) * meta["h"]) if k < 0 else (liq, 0, k * 128)
    out.paste(src.crop((a + 64, b + 32, a + 128, b + 64)), (i % 8 * 64, i // 8 * 32), mask)
dst = Path(__file__).parent.parent / "tools/tiled/ground.png"
out.save(dst)
print(dst, out.size, n)
