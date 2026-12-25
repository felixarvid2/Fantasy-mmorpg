"""The big sheets of the world as lossless WebP, a third of the size, next to the PNGs that the art scripts and tools read. `python3 webp.py` does them all."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
WORLD = Path(__file__).resolve().parent.parent / "client" / "assets" / "world"
BOOK = Path(__file__).resolve().parent / "webp.json"  # which picture each one was made from; test/build.test.js looks
NAMES = ["props", "fauna", "icons", "terrain", "liquid", "ships", "fish", "table"]


def twin(*names):
    book = json.loads(BOOK.read_text()) if BOOK.exists() else {}
    for n in names:
        src, to = WORLD / f"{n}.png", WORLD / f"{n}.webp"
        im = Image.open(src).convert("RGBA"); im.save(to, "WEBP", lossless=True, quality=100, method=4, exact=True)
        assert np.array_equal(np.asarray(im), np.asarray(Image.open(to).convert("RGBA"))), n
        book[n] = hashlib.sha1(src.read_bytes()).hexdigest(); print(f"{n}: {src.stat().st_size // 1024} -> {to.stat().st_size // 1024} KB")
    BOOK.write_text(json.dumps(book, indent=1) + "\n")


if __name__ == "__main__":
    twin(*(sys.argv[1:] or NAMES))
