"""Shared art kit: PixelForge's sculpt pipeline tuned for a whole game's worth of sprites.

PixelForge supplies the modeller (`Model`), rig helpers, light model (`shade`), the
palettes (OKLCH ramps) and the quantizer (`to_doc`). This module adds

  * extra primitives (boxes, cylinders, tori) for machines and buildings,
  * a numba tracer with the same maths as `pixelforge.sculpt.render`, because we
    render thousands of frames,
  * one fixed 2:1 isometric camera, so every sprite sits on the same 64x32 tile grid,
  * trimmed atlas packing.

Coordinates follow PixelForge: x forward, y up, z right. One unit = one map tile.
"""
import json
import math
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("NUMBA_NUM_THREADS", "1")
import numpy as np
from numba import njit
from PIL import Image

from pixelforge import Palette
from pixelforge.rig import dir_yaw
from pixelforge.sculpt import Camera, Material, Model, Prim, RenderResult, _camera_basis, frame_from, rot, shade, to_doc

f32 = np.float32
OUT = Path(__file__).resolve().parent.parent / "client" / "assets"
TILE_W, TILE_H = 64, 32
PPU = TILE_W / math.sqrt(2)          # pixels per unit across the screen
PITCH = 30.0                         # asin(1/2): the 2:1 "isometric" camera
DIRS = ["E", "SE", "S", "SW", "W", "NW", "N", "NE"]
LIGHT = (-0.62, 1.35, 0.55)


def V(*a):
    return np.array(a, f32)


def unit(v):
    v = np.asarray(v, f32)
    return v / (np.linalg.norm(v) + 1e-9)


class KModel(Model):
    """PixelForge Model plus hard-surface primitives."""

    def box(self, c, half, mat, k=0.0, R=None, r=0.02):
        self.prims.append(Prim("box", np.asarray(c, f32), V(r, 0, 0), tuple(float(x) for x in half), mat, k,
                               np.eye(3, dtype=f32) if R is None else np.asarray(R, f32), tag=dict(self.tag)))
        return self

    def cyl(self, a, b, r, mat, k=0.0, r2=None):
        """Flat-ended cylinder or cone frustum from a to b."""
        self.prims.append(Prim("cyl", np.asarray(a, f32), np.asarray(b, f32),
                               (float(r), float(r if r2 is None else r2)), mat, k, tag=dict(self.tag)))
        return self

    def torus(self, c, R_, r, mat, k=0.0, axis=(0, 1, 0)):
        self.prims.append(Prim("tor", np.asarray(c, f32), None, (float(R_), float(r)), mat, k, frame_from(axis),
                               tag=dict(self.tag)))
        return self


KIND = {"sph": 0, "cap": 1, "ell": 2, "box": 3, "cyl": 4, "tor": 5}


def pack(model):
    n = len(model.prims)
    kind, k = np.zeros(n, np.int32), np.zeros(n, f32)
    a, b, r, R = np.zeros((n, 3), f32), np.zeros((n, 3), f32), np.zeros((n, 3), f32), np.zeros((n, 3, 3), f32)
    bc, br = np.zeros((n, 3), f32), np.zeros(n, f32)
    for i, p in enumerate(model.prims):
        kind[i], k[i], a[i] = KIND[p.kind], p.k, p.a
        if p.b is not None:
            b[i] = p.b
        r[i, :len(p.r)] = p.r
        R[i] = np.eye(3) if p.R is None else p.R
        if p.kind in ("cap", "cyl"):
            bc[i], br[i] = (p.a + p.b) / 2, np.linalg.norm(p.b - p.a) / 2 + max(p.r)
        elif p.kind == "ell":
            bc[i], br[i] = p.a, max(p.r)
        elif p.kind == "box":
            bc[i], br[i] = p.a, float(np.linalg.norm(p.r))
        elif p.kind == "tor":
            bc[i], br[i] = p.a, p.r[0] + p.r[1]
        else:
            bc[i], br[i] = p.a, p.r[0]
    return kind, a, b, r, R, k, bc, br


@njit(fastmath=True, cache=True)
def _pd(i, x, y, z, kind, a, b, r, R):
    px, py, pz = x - a[i, 0], y - a[i, 1], z - a[i, 2]
    t = kind[i]
    if t == 0:
        return math.sqrt(px * px + py * py + pz * pz) - r[i, 0]
    if t == 1 or t == 4:
        bx, by, bz = b[i, 0] - a[i, 0], b[i, 1] - a[i, 1], b[i, 2] - a[i, 2]
        bb = max(bx * bx + by * by + bz * bz, 1e-9)
        h = (px * bx + py * by + pz * bz) / bb
        if t == 1:
            h = min(max(h, 0.0), 1.0)
            qx, qy, qz = px - h * bx, py - h * by, pz - h * bz
            return math.sqrt(qx * qx + qy * qy + qz * qz) - (r[i, 0] + (r[i, 1] - r[i, 0]) * h)
        L = math.sqrt(bb)
        hc = min(max(h, 0.0), 1.0)
        qx, qy, qz = px - h * bx, py - h * by, pz - h * bz
        rad = math.sqrt(qx * qx + qy * qy + qz * qz) - (r[i, 0] + (r[i, 1] - r[i, 0]) * hc)
        slope = L / math.sqrt(L * L + (r[i, 0] - r[i, 1]) ** 2)
        rad *= slope
        ax = (abs(h - 0.5) - 0.5) * L
        o = math.sqrt(max(rad, 0.0) ** 2 + max(ax, 0.0) ** 2)
        return min(max(rad, ax), 0.0) + o
    qx = px * R[i, 0, 0] + py * R[i, 1, 0] + pz * R[i, 2, 0]
    qy = px * R[i, 0, 1] + py * R[i, 1, 1] + pz * R[i, 2, 1]
    qz = px * R[i, 0, 2] + py * R[i, 1, 2] + pz * R[i, 2, 2]
    if t == 2:
        ux, uy, uz = qx / r[i, 0], qy / r[i, 1], qz / r[i, 2]
        k0 = math.sqrt(ux * ux + uy * uy + uz * uz)
        ux, uy, uz = ux / r[i, 0], uy / r[i, 1], uz / r[i, 2]
        k1 = math.sqrt(ux * ux + uy * uy + uz * uz)
        return k0 * (k0 - 1) / max(k1, 1e-6)
    if t == 3:
        rr = b[i, 0]
        dx, dy, dz = abs(qx) - r[i, 0] + rr, abs(qy) - r[i, 1] + rr, abs(qz) - r[i, 2] + rr
        o = math.sqrt(max(dx, 0.0) ** 2 + max(dy, 0.0) ** 2 + max(dz, 0.0) ** 2)
        return o + min(max(dx, max(dy, dz)), 0.0) - rr
    m = math.sqrt(qy * qy + qz * qz) - r[i, 0]          # torus: ring in the local y/z plane
    return math.sqrt(m * m + qx * qx) - r[i, 1]


@njit(fastmath=True, cache=True)
def _dist(x, y, z, act, n, kind, a, b, r, R, k, bc, br):
    """Smooth-union distance over the first n primitives listed in act."""
    d = 1e9
    for j in range(n):
        i = act[j]
        lim = d + k[i] + br[i]
        if lim < 1e8:                                    # cannot touch the running minimum
            q = (x - bc[i, 0]) ** 2 + (y - bc[i, 1]) ** 2 + (z - bc[i, 2]) ** 2
            if lim <= 0 or q > lim * lim:
                continue
        di = _pd(i, x, y, z, kind, a, b, r, R)
        if k[i] > 0 and d < 1e8:
            h = min(max(0.5 + 0.5 * (d - di) / k[i], 0.0), 1.0)
            d = d * (1 - h) + di * h - k[i] * h * (1 - h)
        else:
            d = min(d, di)
    return d


@njit(fastmath=True, cache=True)
def _trace(O, D, L, eps, kind, a, b, r, R, k, bc, br):
    n, m = len(O), len(kind)
    pid = np.full(n, -1, np.int32)
    P, N = np.zeros((n, 3), np.float32), np.zeros((n, 3), np.float32)
    ao, sh = np.ones(n, np.float32), np.ones(n, np.float32)
    A = (kind, a, b, r, R, k, bc, br)
    act = np.zeros(m, np.int32)
    e = eps * 1.5
    for q in range(n):
        ox, oy, oz = O[q, 0], O[q, 1], O[q, 2]
        # primitives whose bounding sphere this ray crosses, and the span to search
        na, t0, t1 = 0, 1e9, -1e9
        for i in range(m):
            cx, cy, cz = bc[i, 0] - ox, bc[i, 1] - oy, bc[i, 2] - oz
            tc = cx * D[0] + cy * D[1] + cz * D[2]
            rr = br[i] + k[i] + eps * 2
            h2 = rr * rr - (cx * cx + cy * cy + cz * cz - tc * tc)
            if h2 > 0:
                act[na] = i
                na += 1
                h = math.sqrt(h2)
                t0, t1 = min(t0, tc - h), max(t1, tc + h)
        if na == 0:
            continue
        t, ok = t0, False
        for _ in range(120):
            d = _dist(ox + D[0] * t, oy + D[1] * t, oz + D[2] * t, act, na, *A)
            if d < eps:
                ok = True
                break
            t += d * 0.9
            if t > t1:
                break
        if not ok:
            continue
        x, y, z = ox + D[0] * t, oy + D[1] * t, oz + D[2] * t
        best, bi, near = 1e9, 0, 0
        for i in range(m):                               # material owner, and the neighbourhood for normals and AO
            g = br[i] + k[i] + 0.36
            if (x - bc[i, 0]) ** 2 + (y - bc[i, 1]) ** 2 + (z - bc[i, 2]) ** 2 > g * g:
                continue
            act[near] = i
            near += 1
            di = _pd(i, x, y, z, kind, a, b, r, R)
            if di < best:
                best, bi = di, i
        pid[q] = bi
        nx = _dist(x + e, y, z, act, near, *A) - _dist(x - e, y, z, act, near, *A)
        ny = _dist(x, y + e, z, act, near, *A) - _dist(x, y - e, z, act, near, *A)
        nz = _dist(x, y, z + e, act, near, *A) - _dist(x, y, z - e, act, near, *A)
        ln = math.sqrt(nx * nx + ny * ny + nz * nz) + 1e-9
        nx, ny, nz = nx / ln, ny / ln, nz / ln
        P[q, 0], P[q, 1], P[q, 2] = x, y, z
        N[q, 0], N[q, 1], N[q, 2] = nx, ny, nz
        o = 1.0
        for i in range(1, 5):
            h = 0.04 * i
            o -= (h - _dist(x + nx * h, y + ny * h, z + nz * h, act, near, *A)) * (0.9 / i)
        ao[q] = min(max(o, 0.15), 1.0)
        # self-shadow: only primitives near the shadow ray
        ns = 0
        sx, sy, sz = x + nx * 0.01, y + ny * 0.01, z + nz * 0.01
        for i in range(m):
            cx, cy, cz = bc[i, 0] - sx, bc[i, 1] - sy, bc[i, 2] - sz
            tc = max(cx * L[0] + cy * L[1] + cz * L[2], 0.0)
            ex, ey, ez = cx - tc * L[0], cy - tc * L[1], cz - tc * L[2]
            g = br[i] + k[i] + tc * 0.12
            if ex * ex + ey * ey + ez * ez < g * g:
                act[ns] = i
                ns += 1
        s, tt = 1.0, 0.04
        if ns:
            for _ in range(36):
                dd = _dist(sx + L[0] * tt, sy + L[1] * tt, sz + L[2] * tt, act, ns, *A)
                s = min(s, min(max(9 * dd / tt, 0.0), 1.0))
                tt += min(max(dd, 0.02), 0.25)
                if s <= 0.001 or tt > 4:
                    break
        sh[q] = s
    return pid, P, N, ao, sh


def vnoise3(P, freq, seed=0.0):
    p = P * freq + seed
    i = np.floor(p)
    f = p - i
    f = f * f * (3 - 2 * f)
    out = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (f[..., 0] if dx else 1 - f[..., 0]) * (f[..., 1] if dy else 1 - f[..., 1]) * (f[..., 2] if dz else 1 - f[..., 2])
                h = np.modf(np.sin((i + np.array([dx, dy, dz], f32)) @ np.array([127.1, 311.7, 74.7], f32)) * 43758.5453)[0]
                out = out + w * np.abs(h)
    return out


def camera(size, foot, yaw=45.0, contrast=1.12, fill=0.34):
    """The game camera for a (w, h) cell whose anchor (0,0,0) lands `foot` pixels above the bottom edge."""
    w, h = size
    ext = max(w, h) / 2 / PPU
    up_px = h / 2 - foot                                 # the anchor sits this far below the cell centre
    ty = up_px / (PPU * math.cos(math.radians(PITCH)))
    return Camera(yaw=yaw, pitch=PITCH, target=(0.0, ty, 0.0), ext=ext, light=LIGHT, fill=(0.8, 0.1, 0.6),
                  fill_strength=fill, contrast=contrast)


def sprite(model, mats, pal, size, foot, yaw=45.0, ss=3, dither=0.12, edge=1, rules=None, contrast=1.12, fill=0.34):
    """Render to palette indices (h, w). Same light model and quantizer as pixelforge.sculpt."""
    w, h = size
    S = max(w, h)
    cam = camera(size, foot, yaw, contrast, fill)
    to_cam, fwd, right, up, L = _camera_basis(cam)
    N = S * ss
    s = (np.arange(N, dtype=f32) + 0.5) / N * 2 - 1
    U, W = np.meshgrid(s, -s)
    O = (np.asarray(cam.target, f32) + U[..., None] * right * cam.ext + W[..., None] * up * cam.ext + to_cam * 10.0
         ).reshape(-1, 3).astype(f32)
    A = pack(model)
    pid, P, nr, ao, sh = _trace(O, fwd.astype(f32), L.astype(f32), cam.ext / N * 0.6, *A)
    H = np.nonzero(pid >= 0)[0]
    names = [model.prims[i].mat for i in pid[H]]
    P, nr, ao, sh = P[H], nr[H], ao[H], sh[H]
    if rules:
        names = rules(P, nr, names)
    mat_list = sorted(set(names))
    look = {m: i for i, m in enumerate(mat_list)}
    midx = np.array([look[m] for m in names], np.int32)
    get = lambda attr: np.array([getattr(mats[m], attr) for m in mat_list], f32)[midx]
    amp, freq = get("bump"), get("bump_freq")[:, None]
    if amp.any():
        g = np.stack([vnoise3(P + np.array(v, f32) * 0.01, freq) - vnoise3(P, freq) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))], -1) / 0.01
        g = g - (g * nr).sum(-1, keepdims=True) * nr
        nr = nr - amp[:, None] * g / freq
        nr = nr / (np.linalg.norm(nr, axis=-1, keepdims=True) + 1e-9)
    lum = shade(nr, ao, sh, get("spec"), get("shine"), cam)
    fm, fl = np.full(N * N, -1, np.int32), np.zeros(N * N, f32)
    fm[H], fl[H] = midx, lum
    res = RenderResult((fm >= 0).reshape(N, N), fm.reshape(N, N), fl.reshape(N, N), np.zeros((N, N), f32), mat_list)
    doc = to_doc(res, {m: mats[m] for m in mat_list}, pal, S, ss, dither=dither, edge_dark=edge)
    img = doc.layers["body"]
    y0, x0 = (S - h) // 2, (S - w) // 2
    return img[y0:y0 + h, x0:x0 + w].copy()


def lut(pal):
    return np.array([(0, 0, 0)] + list(pal.colors[1:]), np.uint8)


def to_rgba(idx, pal):
    out = np.zeros(idx.shape + (4,), np.uint8)
    m = idx > 0
    out[m, :3] = lut(pal)[idx[m]]
    out[m, 3] = 255
    return Image.fromarray(out, "RGBA")


def yaws():
    return [dir_yaw(d, PITCH) for d in range(8)]


# ---------------------------------------------------------------- atlas
def pack_atlas(frames, pal, path, ax, ay, width=1024):
    """frames: {key: index image}. Trims, dedupes and shelf-packs into one indexed PNG.
    Returns {key: [x, y, w, h, ox, oy]} with (ox, oy) = anchor -> top-left offset in pixels."""
    rects, seen = {}, {}
    for key, im in frames.items():
        ys, xs = np.nonzero(im)
        if not len(ys):
            continue
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        rects[key] = (im[y0:y1, x0:x1], int(x0 - ax), int(y0 - ay))
    order = sorted(rects, key=lambda k: -rects[k][0].shape[0])
    x = y = shelf = 0
    meta, places = {}, []
    for key in order:
        c, ox, oy = rects[key]
        sig = (c.shape, c.tobytes())
        h, w = c.shape
        if sig in seen:
            px, py = seen[sig]
        else:
            if x + w + 1 > width:
                x, y, shelf = 0, y + shelf + 1, 0
            px, py = x, y
            places.append((c, px, py))
            seen[sig] = (px, py)
            x += w + 1
            shelf = max(shelf, h)
        meta[key] = [px, py, w, h, ox, oy]
    H = y + shelf
    canvas = np.zeros((H, width), np.uint8)
    for c, px, py in places:
        canvas[py:py + c.shape[0], px:px + c.shape[1]] = c
    im = Image.fromarray(canvas, "P")
    im.putpalette(lut(pal).tobytes())
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, transparency=0, optimize=True)
    return meta


def write_json(path, obj):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, separators=(",", ":")))


def parallel(fn, jobs, workers=None):
    with ProcessPoolExecutor(workers or os.cpu_count()) as ex:
        yield from ex.map(fn, jobs)


def hexes(cols):
    return ["#%02x%02x%02x" % tuple(int(v) for v in c) for c in cols]
