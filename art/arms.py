"""Where the weapon is in every frame of every hero: from the hand to the tip, on the screen. The game draws light, sparks and sword strokes along it.
Nothing is rendered here, the figures are only posed. Run it again when a pose or a weapon has changed:  python3 art/arms.py"""
import base64
import kit
from kit import *
import chibi
from chibi import KModel, V, arms_items, pose_for, solve, unit
from heroes import ANIMS, CELL, FOOT, LOOKS, OUT, _camera_basis, camera, write_json, yaws


def ends(p):
    """The outermost points of one piece."""
    if p.kind in ("cap", "cyl"):
        return [np.asarray(p.a), np.asarray(p.b)]
    if p.kind in ("sph", "tor"):
        r = p.r[0] + (p.r[1] if p.kind == "tor" else 0)
        return [np.asarray(p.a) + V(*o) * r for o in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    R = np.eye(3) if p.R is None else np.asarray(p.R)
    return [np.asarray(p.a) + R[:, i] * p.r[i] * s for i in range(3) for s in (-1, 1)]


def blades(L, pose):
    J = solve(pose)
    m = KModel()
    arms_items(m, J, {**L, "off": L.get("off") if L["style"] in ("dual", "guns", "tome") and L.get("off") else None})
    P = np.array([q for p in m.prims for q in ends(p)]) if m.prims else np.zeros((0, 3))
    r, l = J["hnr"], J["hnl"]
    if not len(P):
        return [(r, r + J["wd"] * 0.05)]
    if L["style"] in ("bow", "lute"):                                        # as long as it is wide: from one end to the other
        c = P.mean(0)
        ax = np.linalg.svd(P - c)[2][0]
        t = (P - c) @ ax
        return [(P[t.argmin()], P[t.argmax()])]
    out = []
    near = np.linalg.norm(P - r, axis=1) <= np.linalg.norm(P - l, axis=1)
    for hand, d, own in ((r, J["wd"], near), (l, J["ld"], ~near)):
        Q = P[own] - hand
        if not len(Q):
            continue
        t = Q @ unit(d) - 0.35 * np.linalg.norm(np.cross(Q, unit(d)), axis=1)
        out.append((hand, hand + unit(d) * max(0.06, float(t.max()))))
    if L["style"] not in ("dual", "guns"):
        out = out[:1]
    return out


def main():
    axes = [np.stack(_camera_basis(camera(CELL, FOOT, y))[:4]) for y in yaws()]
    out, n = {}, 0
    for name, L in LOOKS.items():
        two = L["style"] in ("dual", "guns")
        buf = bytearray()
        for a, c in ANIMS.items():
            for i in range(c):
                pose = pose_for(L["style"], a, i, c)
                B = blades(L, pose)
                B = (B + B)[:2] if two else B[:1]
                chest = solve(pose)["T"](0, 0.15, 0)
                for d in range(8):
                    for p, q in B:
                        u, v, m = axes[d] @ p, axes[d] @ q, axes[d] @ chest
                        xy = [u[2] * kit.PPU, -u[3] * kit.PPU, v[2] * kit.PPU, -v[3] * kit.PPU]
                        front = (u[0] + v[0]) / 2 > m[0]
                        buf += bytes([max(0, min(255, round(float(t)) + 128)) for t in xy[:3]] + [max(0, min(255, round(float(xy[3])) + 160))] + [int(front)])
        out[name] = [int(two), base64.b64encode(bytes(buf)).decode()]
        n += 1
    write_json(OUT / "heroes" / "arms.json", dict(anims=ANIMS, a=out))
    print("arms", n, (OUT / "heroes" / "arms.json").stat().st_size)


if __name__ == "__main__":
    main()
