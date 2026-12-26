"""The faces that people talk with. The same models as in the world, seen from close by, with a face painted on that has got
a mind of its own: seven expressions, eyes that blink and a mouth that moves.

python portraits.py            everybody
python portraits.py + smith    only those, the rest is kept
python portraits.py preview OUT.png smith vanguard1:f ...
"""
import json
import sys

import chibi
from chibi import build, pose_for, solve
from kit import *
from kit import _trace

W, H, SS = 104, 112, 3
FACES = ["calm", "talk", "blink", "glad", "sad", "cross", "shock"]
FLAT = {"sclera": ("sclera", 0.8), "irisd": ("iris", 0.12), "irism": ("iris", 0.45), "irisl": ("iris", 0.9), "lash": ("lash", 0.1), "glint": ("sclera", 0.95), "brow": ("brow", 0.5), "lip": ("lip", 0.35),
        "mouth": ("lip", 0.0), "tongue": ("lip", 0.75), "rouge": ("lip", 0.6), "teeth": ("sclera", 0.95), "flush": ("skin2", 0.55), "nose": ("skin2", 0.62), "lid": ("skin2", 0.6), "tear": ("tear", 0.8)}
MATS = {**chibi.MATS, **{k: Material(r, gain=0.0, bias=b) for k, (r, b) in FLAT.items()}}


# what the years, the weather and the work have done
TRAITS = {k: v.split() for k, v in dict(
    xm_ambrose="beard old", captain="tash", angler="beard old", archkeeper="beard old specs", postmaster="beard", scholar="specs", fk_elder="beard old", oldhand="beard old", rm_wall="beard old scar", rm_song="tash old", gm_caller="old specs", gm_acolyte="old",
    rm_pact="old", rm_barrel="scar", cp_engineer="tash old", cp_barkeep="tash", ik_librarian="specs old", ik_author="beard", qs_notary="tash old", ll_keeper="beard old", ll_curator="specs", lo_applegarth="tash old", ng_captain="beard",
    aeronaut="tash", gravekeeper="old", warmaster="scar", fk_sailor="beard", gm_arcanist="beard old", rm_fist="tash old", rm_machine="tash", rm_dark="specs lips", rm_flask="specs freckles", artificer="freckles", kid="freckles", ov_boy="freckles",
    fl_tilly="freckles", toymaker="specs freckles", conductor="tash", magistrate="old specs", ghostlord="tash", duchess="lips", rm_dance="lips", rm_trick="lips", rm_storm="scar", cp_marshal="freckles scar", qs_general="tash", qs_drakemum="freckles",
    ov_groom="tash", ov_judge="old specs", qc_boiler="tash", qc_king="beard", qc_clerk="specs", editor="specs", fk_student="specs", fk_baker="freckles", fk_nurse="lips", cantor="lips", ll_nan="old", candler="lips", gm_tinker="freckles",
    wo_grower="freckles", wo_pedlar="tash", vd_explorer="freckles", thief="freckles", ranger="freckles", gm_vanguard="scar old", gm_gunner="scar", gm_changer="lips old", rm_fur="beard old", rm_face="tash", cg_painter="freckles", rm_elem="lips", rm_lantern="lips old", harbormaster="lips", fk_dandy="lips", gm_summoner="specs tash",
    fl_amble="beard", fl_solveig="scar", fl_ingrith="freckles scar", qg_nell="lips freckles", qg_black="scar", cb_apiarist="specs old", sl_salter="freckles", qc_plumb="tash", qc_storm="beard", qc_ferry="old", lo_magician="tash lips",
    ca_basil="freckles", ca_gran="old specs", ca_saw="tash scar", ca_pell="tash", ca_nils="beard", ca_agaric="old lips", ca_spore="specs beard", ca_silas="tash", ca_isidor="beard", ca_osk="freckles", ca_runa="freckles", ca_zahra="lips", ca_clerk="specs", ca_klang1="freckles", ca_stella="lips",
    raider="scar", dunechief="scar", pyromancer="lips", wrecker="freckles", sexton="old", skycorsair="scar", inspector="tash").items()}


ROBOTS = {"robot", "tw_hobson", "operator", "railguard", "fl_kaydee", "clockguard", "kzero"}
KIDS = {"kid", "kid2", "kid3", "toymaker", "fk_student", "fl_tilly", "coalimp", "wo_wick", "tw_pim", "tw_mira", "tw_otti"}
FELLOW_TONE = {"fl_vex": 2, "fl_solveig": 3, "fl_amble": 1}


def dress(m, J, Rh, t):
    """What there is of it that has got a shape."""
    H = J["H"]
    if "beard" in t:
        m.ellipsoid(H(0.055, -0.186, 0), (0.158, 0.088, 0.150), "hair", R=Rh)
        m.capsule(H(0.13, -0.225, 0), H(0.15, -0.30, 0), 0.075, 0.02, "hair", k=0.05)
        for z in (-1, 1):
            m.capsule(H(0.07, -0.04, 0.205 * z), H(0.10, -0.16, 0.15 * z), 0.032, 0.05, "hair", k=0.03)
    if "beard" in t or "tash" in t:
        for z in (-1, 1):
            m.capsule(H(0.222, -0.106, 0.008 * z), H(0.196, -0.126, 0.062 * z), 0.019, 0.007, "hair", k=0.01)
    if "specs" in t:
        for z in (-1, 1):
            m.torus(H(0.222, -0.036, 0.088 * z), 0.062, 0.0075, "gold", axis=Rh @ V(1, 0, 0.36 * z))
            m.capsule(H(0.195, -0.03, 0.146 * z), H(0.0, -0.015, 0.232 * z), 0.007, 0.007, "gold")
        m.capsule(H(0.238, -0.030, -0.028), H(0.238, -0.030, 0.028), 0.007, 0.007, "gold")


def who(name):
    """-> look, sex, palette for an npc, a walking monster or (name:sex) a hero."""
    import fellows
    import monsters as M
    if ":" in name:
        import heroes
        n, sex = name.split(":")
        L = heroes.LOOKS[n]
        return L, sex, chibi.palette(L)
    if name in fellows.FELLOWS:
        L = fellows.FELLOWS[name]
        L = {**L, "tone": FELLOW_TONE.get(name, 0)}
    else:
        L = M.npc(name) if name in M.NPCS else M.HUMANOID[name]
    return L, L.get("sex", "m"), M.pal_look(L)


def eyes_of(L, name):
    """Everybody has got a colour of their own, and it is always the same one."""
    k = sum(ord(c) * (i + 3) for i, c in enumerate(name.split(":")[0].rstrip("b0123456789")))
    return [245, 150, 60, 200, 300, 40, 170, 265, 20, 95][k % 10] if "eyes" not in L else L["eyes"]


def paint(name, sex, e, hd, Rh, face_yaw, traits=()):
    """A rule for the renderer: what the skin of a face is called at every point of it."""
    f = sex == "f"
    ew, eh = (0.040, 0.060) if f else (0.036, 0.050)
    if "old" in traits:
        eh *= 0.84
    big = 1.18 if e == "shock" else 1.0
    left = 1 if face_yaw >= 0 else -1

    def rule(P, nr, names):
        q = (P - hd) @ Rh
        x, y, z = q[:, 0], q[:, 1], q[:, 2]
        names = np.array(names, dtype=object)
        ok = (names == "skin") & (x > 0.07) & (np.abs(z) < 0.215) & (y > -0.215) & (y < 0.2)
        out = names.copy()

        def put(mask, mat):
            out[ok & mask] = mat
        for s in (-1, 1):
            u, v = (z - 0.089 * s) * s, y + 0.035                     # u points away from the nose
            if f or e in ("glad",):
                put((u - 0.05) ** 2 / 0.030 ** 2 + (v + 0.078) ** 2 / 0.013 ** 2 < 1, "flush")
            if "freckles" in traits:
                for a, b in ((0.018, -0.062), (0.034, -0.071), (0.050, -0.058), (0.002, -0.074)):
                    put((u - a) ** 2 + (v - b) ** 2 < 0.0058 ** 2, "flush")
            if "old" in traits:
                put((np.abs(u) < 0.036) & (np.abs(v + 0.070 - (u / 0.036) ** 2 * 0.012) < 0.0046), "nose")
                put((u > 0.050) & (u < 0.074) & (np.abs(v + (u - 0.05) * 0.5) < 0.0046), "nose")
            w, h = ew * big, eh * big
            r = (np.abs(u) / w) ** 2.3 + (np.abs(v) / h) ** 2.3
            if e in ("blink", "glad"):
                bow = -0.010 if e == "blink" else 0.016              # closed in rest, or closed because it is all so nice
                c = v - (bow * (1 - (u / w) ** 2) - (0.012 if e == "blink" else 0.004))
                put((np.abs(u) < w * 1.12) & (np.abs(c) < 0.0075), "lash")
                if f:
                    put((u > w * 0.8) & (u < w * 1.35) & (np.abs(c - (u - w) * 0.6) < 0.007), "lash")
            else:
                lid = {"sad": 0.62 - 0.55 * u / w * 0.5, "cross": 0.5 + 0.7 * u / w * 0.5}.get(e, 9)       # how far the lid has come down
                see = (r < 1) & (v < h * lid)
                put((r < 1.55) & (r >= 1) & (v > h * 0.18), "lash")
                put((r < 1) & ~(v < h * lid), "lid")
                if e in ("sad", "cross"):
                    put((r < 1.2) & (np.abs(v - h * lid) < 0.007), "lash")
                put(see, "sclera")
                k = 0.62 if e == "shock" else 0.80
                iu, iv = (u + 0.003) / (w * k), (v + (0.004 if e != "sad" else 0.010)) / (h * (0.62 if e == "shock" else 0.88))
                ir = iu ** 2 + iv ** 2
                put(see & (ir < 1), "irism")
                put(see & (ir < 1) & (iv > 0.25), "irisd")
                put(see & (ir < 1) & (iv < -0.42), "irisl")
                put(see & (ir < 1) & (ir > 0.72) & (iv > -0.5), "irisd")
                put(see & (iu ** 2 / 0.17 + (iv - 0.05) ** 2 / 0.22 < 1), "lash")
                gz = z - 0.089 * s + 0.013 * left
                put(see & (gz ** 2 / 0.0115 ** 2 + (v - h * 0.40) ** 2 / 0.0145 ** 2 < 1), "glint")
                put(see & ((gz - 0.026 * left) ** 2 + (v + h * 0.42) ** 2 < 0.0068 ** 2), "glint")
                if f:                                                    # three lashes, at the outer corner
                    put((u > w * 0.72) & (u < w * 1.42) & (np.abs(v - (h * 0.45 + (u - w * 0.72) * 0.9)) < 0.0075), "lash")
                if e == "sad":
                    put(((u - 0.010) ** 2 / 0.012 ** 2 + (v + h * 1.02) ** 2 / 0.010 ** 2 < 1), "tear")
            up, tilt = {"calm": (0, 0), "talk": (0, 0), "blink": (-0.002, 0), "glad": (0.012, -0.06), "sad": (0.006, -0.38), "cross": (-0.018, 0.5), "shock": (0.024, -0.08)}[e]
            by = v - (eh * 1.12 + 0.024 + up + tilt * u - (u / 0.05) ** 2 * 0.007)
            put((np.abs(u) < (0.040 if f else 0.044)) & (np.abs(by) < (0.0062 if f else 0.0085)), "brow")
            if "scar" in traits and s == left:
                put((np.abs(u - 0.006 + v * 0.22) < 0.0062) & (((v > eh * 1.05) & (v < 0.105)) | ((v < -eh * 1.0) & (v > -0.095))), "flush")
        m = y + 0.137
        put((np.abs(z) < 0.010) & (np.abs(y + 0.088) < 0.006), "nose")
        if e in ("calm", "blink"):
            put((np.abs(z) < 0.030) & (np.abs(m - (z / 0.03) ** 2 * 0.009) < 0.0058), "lip")
            if "lips" in traits:
                put((z / 0.026) ** 2 + ((m + 0.004) / 0.013) ** 2 < 1, "rouge")
                put((np.abs(z) < 0.028) & (np.abs(m - (z / 0.03) ** 2 * 0.009) < 0.0040), "lip")
        elif e == "talk":
            r = (z / 0.026) ** 2 + (m / 0.021) ** 2
            put(r < 1, "mouth")
            put((r < 1) & (m < -0.006), "tongue")
        elif e == "glad":
            r = (np.abs(z) / 0.044) ** 2.4 + ((m - 0.012) / 0.036) ** 2
            put((r < 1) & (m < 0.012), "mouth")
            put((r < 1) & (m < 0.012) & (m > 0.002), "teeth")
            put((r < 1) & (m < -0.010), "tongue")
        elif e == "sad":
            put((np.abs(z) < 0.026) & (np.abs(m + 0.004 + (z / 0.026) ** 2 * 0.010) < 0.0058), "lip")
        elif e == "cross":
            put((np.abs(z) < 0.032) & (np.abs(m + 0.002 + (z / 0.032) ** 2 * 0.008 + z * 0.10) < 0.0065), "lip")
        else:
            r = (z / 0.020) ** 2 + (m / 0.028) ** 2
            put(r < 1, "mouth")
            put((r < 1) & (m < -0.012), "tongue")
        return list(out)
    return rule


REST = dict(hr=(0.05, 0.02, 0.27), hl=(0.12, 0.05, -0.22), wd=(-0.25, 1, 0.62), ld=(0.6, 0.5, -0.5), feet=chibi.FEET)      # whatever is in the hands stays out of the face


def look_at(cx, cy, cz, ext, yaw, pitch=9.0):
    return Camera(yaw=yaw, pitch=pitch, target=(cx, cy, cz), ext=ext, light=(-0.55, 1.05, 0.95), fill=(0.8, 0.1, 0.6), fill_strength=0.42, contrast=1.05)


def trace(model, cam, N, step=0.6):
    to_cam, fwd, right, up, Lt = kitcam(cam)
    s = (np.arange(N, dtype=f32) + 0.5) / N * 2 - 1
    U, Wv = np.meshgrid(s, -s)
    O = (np.asarray(cam.target, f32) + U[..., None] * right * cam.ext + Wv[..., None] * up * cam.ext + to_cam * 10.0).reshape(-1, 3).astype(f32)
    return _trace(O, fwd.astype(f32), Lt.astype(f32), cam.ext / N * step, *pack(model))


from pixelforge.sculpt import _camera_basis as kitcam  # noqa: E402


def draw(name):
    """-> palette, {face: (H, W) palette indices}"""
    L, sex, pal = who(name)
    L = {**L, "bust": True}
    pose = pose_for(L["style"], "idle", 0, 4)
    pose.update(REST)
    J, m = solve(pose), build(L, sex, pose)
    hd, yaw, traits = J["head"], 90 - 24.0, TRAITS.get(name, ()) if L.get("hat") not in ("fullhelm", "bucket", "vending") else ()
    dress(m, J, J["Rh"], traits)
    hue = eyes_of(L, name)
    hair = pal.ramps["hair"]
    pal.ramps.update({k: v for k, v in Palette.generated({
        "iris": dict(hue=hue, n=5, light=(0.3, 0.86), chroma=0.14, shift_dark=25), "sclera": dict(hue=260, n=4, light=(0.74, 0.99), chroma=0.012), "lash": dict(hue=300, n=2, light=(0.17, 0.26), chroma=0.04),
        "lip": dict(hue=22, n=4, light=(0.3, 0.72), chroma=0.12, shift_dark=10), "tear": dict(hue=225, n=3, light=(0.7, 0.96), chroma=0.08)}).ramps.items()})
    pal.ramps["skin2"] = [c.copy() if hasattr(c, "copy") else c for c in pal.ramps["skin"]]
    pal.ramps["brow"] = [np.array([max(0, int(v) - 1) for v in hair[1]]), np.array([max(0, int(v) - 2) for v in hair[1]])]
    pal._rebuild()
    # how tall is the hat? look once from far away, and then come as close as it allows
    pid = _first(m, look_at(float(hd[0]), float(hd[1]) + 0.25, float(hd[2]), 0.8, yaw), 96)
    col = pid[:, 26:70].any(1)
    top = 0.25 + 0.8 * (1 - 2 * (int(np.argmax(col)) if col.any() else 40) / 96)
    ppu = min(122.0, max(80.0, 66.0 / max(0.25, top)))
    ext = max(W, H) / 2 / ppu
    cam = look_at(float(hd[0]) * 0.6, float(hd[1]) + min(top, 66 / ppu) - (H / 2 - 3) / ppu, float(hd[2]), ext, yaw)
    S, N = max(W, H), max(W, H) * SS
    pid, P, nr, ao, sh = trace(m, cam, N)
    hit = np.nonzero(pid >= 0)[0]
    base = [m.prims[i].mat for i in pid[hit]]
    P, nr, ao, sh = P[hit], nr[hit], ao[hit], sh[hit]
    out = {}
    for e in FACES:
        names = paint(name, sex, e, np.asarray(hd, f32), np.asarray(J["Rh"], f32), 1, traits)(P, nr, base)
        ml = sorted(set(names))
        look = {k: i for i, k in enumerate(ml)}
        midx = np.array([look[k] for k in names], np.int32)
        get = lambda a: np.array([getattr(MATS[k], a) for k in ml], f32)[midx]  # noqa: E731
        lum = shade(nr, ao, sh, get("spec"), get("shine"), cam)
        fm, fl = np.full(N * N, -1, np.int32), np.zeros(N * N, f32)
        fm[hit], fl[hit] = midx, lum
        res = RenderResult((fm >= 0).reshape(N, N), fm.reshape(N, N), fl.reshape(N, N), np.zeros((N, N), f32), ml)
        img = to_doc(res, {k: MATS[k] for k in ml}, pal, S, SS, dither=0.10, edge_dark=1).layers["body"]
        x0 = (S - W) // 2
        out[e] = img[:, x0:x0 + W].copy()
    return pal, out


def _first(m, cam, N):
    return trace(m, cam, N, 1.0)[0].reshape(N, N) >= 0


def job(name):
    pal, f = draw(name)
    return name, {e: to_rgba(im, pal) for e, im in f.items()}


def beast(name):
    """A monster from close by: all of a small one, and of a big one the end that has got the eyes."""
    import monsters as M
    d = M.SPECIES[name]
    m, pal = M.make_model(name, M.St("idle", 0, M.ANIMS["idle"])), M.pal_species(d)
    yaw = 90 - 32.0
    far = look_at(0, 1.3, 0, 3.6, yaw, 12.0)
    N = 200
    pid = trace(m, far, N, 1.0)[0].reshape(N, N)
    ys, xs = np.nonzero(pid >= 0)
    px = 2 * far.ext / N
    eye = np.isin(pid, [i for i, p in enumerate(m.prims) if p.mat == "eye"])
    if not eye.any():                                                                                # no eyes: then what is furthest forward and high up
        bc = pack(m)[6]
        lo, hi, top = bc[:, 0].min(), bc[:, 0].max(), bc[:, 1].max()
        eye = np.isin(pid, np.nonzero((bc[:, 0] > lo + (hi - lo) * 0.72) & (bc[:, 1] > top * 0.45))[0])
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    whole = max((x1 - x0) * px / (W - 4), (y1 - y0) * px / (H - 4))                            # world units for a pixel, if all of it must fit
    ppu = min(1 / whole, 128.0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if ppu < 62:                                                                                     # too big for the frame
        ppu = max(min(62.0, ppu * 1.9), ppu)
        hw, hh = W / 2 / ppu / px, H / 2 / ppu / px
        if eye.any():
            ey, ex = np.nonzero(eye)
            cx, cy = ex.mean(), ey.mean() + hh * 0.12
        else:
            cy = y0 + hh * 0.96
        top = y0 + hh - 2
        cy = max(cy, top) if y1 - y0 > 2 * hh else (y0 + y1) / 2
        cy = min(cy, y1 - hh + 2) if y1 - y0 > 2 * hh else cy
        cx = min(max(cx, x0 + hw * 0.92), x1 - hw * 0.92) if x1 - x0 > 2 * hw else (x0 + x1) / 2
    _, _, right, up, _ = kitcam(far)
    c = np.asarray(far.target) + right * (cx - N / 2) * px - up * (cy - N / 2) * px
    cam = look_at(float(c[0]), float(c[1]), float(c[2]), max(W, H) / 2 / ppu, yaw, 12.0)
    S = max(W, H)
    n = S * SS
    pid, P, nr, ao, sh = trace(m, cam, n)
    hit = np.nonzero(pid >= 0)[0]
    base = [m.prims[i].mat for i in pid[hit]]
    P, nr, ao, sh = P[hit], nr[hit], ao[hit], sh[hit]
    nr0, out = nr, {}
    for e in ("calm", "blink"):
        names = [("a" if q in ("eye", "white") else q) for q in base] if e == "blink" and "eye" in base else base
        ml = sorted(set(names))
        look = {k: i for i, k in enumerate(ml)}
        midx = np.array([look[k] for k in names], np.int32)
        get = lambda a: np.array([getattr(M.MATS2[k], a) for k in ml], f32)[midx]  # noqa: E731
        amp, freq, nr = get("bump"), get("bump_freq")[:, None], nr0
        if amp.any():
            g = np.stack([vnoise3(P + np.array(v, f32) * 0.01, freq) - vnoise3(P, freq) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))], -1) / 0.01
            g = g - (g * nr).sum(-1, keepdims=True) * nr
            nr = nr - amp[:, None] * g / freq
            nr = nr / (np.linalg.norm(nr, axis=-1, keepdims=True) + 1e-9)
        lum = shade(nr, ao, sh, get("spec"), get("shine"), cam)
        fm, fl = np.full(n * n, -1, np.int32), np.zeros(n * n, f32)
        fm[hit], fl[hit] = midx, lum
        res = RenderResult((fm >= 0).reshape(n, n), fm.reshape(n, n), fl.reshape(n, n), np.zeros((n, n), f32), ml)
        img = to_doc(res, {k: M.MATS2[k] for k in ml}, pal, S, SS, dither=0.10, edge_dark=1).layers["body"]
        q = (S - W) // 2
        out[e] = img[:, q:q + W].copy()
    return pal, out


def cut_beast(name):
    pal, f = beast(name)
    parts = {}
    for e, im in f.items():
        ys, xs = np.nonzero(im if e == "calm" else im != f["calm"])
        if len(ys):
            box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
            parts[e] = (box[0], box[1], to_rgba(im, pal).crop(box))
    return name, parts, None, None


def cut(name):
    """The calm face in full, and of all the others only the part that is different."""
    pal, f = draw(name)
    base = f["calm"]
    ys, xs = np.nonzero(base)
    lips = np.isin(np.stack(list(f.values())), [pal.c(f"lip:{i}") for i in range(4)]).any(0)
    ys, xs = np.nonzero(lips)
    mouth = [int(xs.min()) - 1, int(ys.min()) - 1, int(xs.max() - xs.min()) + 3, int(ys.max() - ys.min()) + 3] if len(ys) else None
    ys, xs = np.nonzero(base)
    parts = {"calm": (int(xs.min()), int(ys.min()), to_rgba(base, pal).crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)))}
    for e in FACES[1:]:
        ys, xs = np.nonzero(f[e] != base)
        if len(ys):
            box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
            parts[e] = (box[0], box[1], to_rgba(f[e], pal).crop(box))
    return name, parts, ([hexes(pal.ramps["brow"][:1])[0]] if ":" in name else None), mouth


def sheet(names, path, cut=cut):
    """One picture with all of these faces -> {name: {face: [x, y, w, h, ox, oy]}}"""
    todo, meta = [], {}
    for n, parts, brow, mouth in parallel(cut, names):
        meta[n] = {} if not brow else {"brow": brow[0]}
        if mouth:
            meta[n]["m"] = mouth
        todo += [(n, e, *p) for e, p in parts.items()]
    todo.sort(key=lambda t: -t[4].height)
    x = y = shelf = 0
    A = Image.new("RGBA", (1024, 4096))
    for n, e, ox, oy, im in todo:
        if x + im.width > 1024:
            x, y, shelf = 0, y + shelf, 0
        A.paste(im, (x, y))
        meta[n][FACES.index(e)] = [x, y, im.width, im.height, ox, oy]
        x, shelf = x + im.width, max(shelf, im.height)
    path.parent.mkdir(parents=True, exist_ok=True)
    A.crop((0, 0, 1024, y + shelf)).save(path, optimize=True)
    return meta


def voice(name):
    """What somebody sounds like: f, m, o (old), k (young) or r (a machine)."""
    L, sex, _ = who(name)
    t = TRAITS.get(name, ())
    if L.get("skinhue") or name in ROBOTS or L.get("hat") in ("fullhelm", "mechhelm"):
        return "r"
    return ("O" if sex == "f" else "o") if "old" in t else ("k" if name in KIDS else sex)


def main(only=None):
    """faces/index.json: {name: [sheet, {face: rect}]}. The heroes have a sheet for every calling."""
    import fellows
    import heroes
    import monsters as M
    out = OUT / "faces"
    folk = [*M.NPCS, *fellows.FELLOWS, *M.HUMANOID]
    size = 36
    sheets = {f"folk{i // size}": folk[i:i + size] for i in range(0, len(folk), size)}
    for n in heroes.LOOKS:
        if n.rstrip("b")[-1].isdigit():
            sheets.setdefault(n.rstrip("b").rstrip("0123456789"), []).extend([f"{n}:m", f"{n}:f"])
    beasts = [*M.SPECIES]
    sheets.update({f"beast{i // size}": beasts[i:i + size] for i in range(0, len(beasts), size)})
    idx = out / "index.json"
    index = json.loads(idx.read_text()) if idx.exists() else {}
    for k, names in sheets.items():
        if only and k not in only and not any(n in only for n in names):
            continue
        for n, f in sheet(names, out / f"{k}.png", cut_beast if k.startswith("beast") else cut).items():
            index[n] = [k, f] if ":" in n else [k, f, "b"] if k.startswith("beast") else [k, f, voice(n)]
        print("faces", k, len(names), flush=True)
    write_json(idx, index)


if __name__ == "__main__":
    import sleuths  # noqa: F401  registers everybody
    import weather  # noqa: F401
    import frontier  # noqa: F401
    import morrow  # noqa: F401
    import overmorrow  # noqa: F401
    import tenants  # noqa: F401  kin, and everybody in the house with twelve windows
    import villagers  # noqa: F401  and those who moved to the island
    import toys  # noqa: F401  and what lives in the presents
    import yard  # noqa: F401  Colonel Straw and everybody that he has got
    import china  # noqa: F401  Willowware, and who lives on it
    import ebb  # noqa: F401  the Long Ebb
    import backfolk  # noqa: F401  Behind the Scenery
    import digfolk  # noqa: F401  Further Down
    import busfolk  # noqa: F401  the Night Bus
    import wordfolk  # noqa: F401  five more errands
    import huntfolk  # noqa: F401  the Forty
    import shopfolk  # noqa: F401  Tallow & Nobody
    import cloakfolk  # noqa: F401  the Cloakroom
    import hidebeasts  # noqa: F401  what a Changeling turns into
    import darks  # noqa: F401  what comes up Lamplighter's Lane, and who stands in the way
    import hotel  # noqa: F401  the Hotel Below, and those who cannot leave it
    if sys.argv[1:2] == ["beasts"]:
        out, names = sys.argv[2], sys.argv[3:]
        import backfolk, busfolk, digfolk, errfolk, longfolk, clubfolk, darks, ebb, frontier, huntfolk, hidebeasts, hotel, morrow, overmorrow, toys  # noqa: E401, F401
        import monsters as M
        names = names or [*M.SPECIES]
        A = Image.new("RGBA", (W * 18, H * -(-len(names) // 18)), (60, 44, 92, 255))
        for i, (n, parts, _, _) in enumerate(parallel(cut_beast, names)):
            x, y, im = parts["calm"]
            A.alpha_composite(im, (i % 18 * W + x, i // 18 * H + y))
        A.save(out)
    elif sys.argv[1:2] == ["preview"]:
        out, names, COLS = sys.argv[2], sys.argv[3:], 7
        sheet = Image.new("RGBA", (W * COLS, H * len(names)), (60, 44, 92, 255))
        for r, (n, f) in enumerate(parallel(job, names)):
            for c, e in enumerate(FACES[:COLS]):
                sheet.alpha_composite(f[e], (c * W, r * H))
        sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(out)
    else:
        main([a for a in sys.argv[1:] if a != "+"])
