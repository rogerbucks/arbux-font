#!/usr/bin/env python3
"""Checks for the picture and sign scripts drawn with tools/signs.py. A text recogniser can't read these, so every sign is compared with the published one.

  1 complete   every code of the script (QA codes in tools/script_<name>.py) has a drawing, and no two drawings are the same
  2 matching   each sign, brought to one size (as it is, and stretched to a square: some of ours are wider), is compared with every published sign of the script: is its own the nearest?
               chart="1CF00" in the script's QA: compared with Unicode's own chart of that block, where the published fonts differ from it
               by_strokes=True in the script's QA: compared by the direction and order of the strokes, where the published signs are written with a brush and ours are not
  3 room       nothing is cut off above or below, and signs keep their distance, at Light, Regular and ExtraBold
  4 bold       holes that are open in Regular and closed in ExtraBold
  6 text       where a script's module has text_test(face): signs that turn, fill, join or stack do so in real text
  5 words      docs/scripts/<name>.txt: how wide each sign is for its height, against the published sign
Usage: python3 tools/qa_signs.py script [--list]     --write first makes docs/scripts/<name>.txt from the plain words in tools/signs/ and the published fonts
"""
import glob, os, sys
import numpy as np, skia
from scipy.ndimage import gaussian_filter, label, sobel, sum_labels, zoom
from fontTools.ttLib import TTFont
import qa_script as q
import signs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); N = 40


def codes(cfg):
    out = []
    for t in cfg["codes"].split():
        a, _, b = t.partition("-"); out += range(int(a, 16), int(b or a, 16) + 1)
    return out


def raster(path, n=N, stretch=False, pad=2):
    """The sign in an n x n picture: as large as fits, in the middle; stretch: filling it both ways. 0 = white, 1 = black."""
    b = path.computeTightBounds(); w, h, m = max(b.width(), 1), max(b.height(), 1), n - 2 * pad; s = m / max(w, h); sx, sy = (m / w, m / h) if stretch and .2 < w / h < 5 else (s, s); S = skia.Surface(n, n); c = S.getCanvas(); c.clear(skia.ColorWHITE)
    c.translate(n / 2 - (b.left() + b.right()) / 2 * sx, n / 2 + (b.top() + b.bottom()) / 2 * sy); c.scale(sx, -sy); c.drawPath(path, skia.Paint(AntiAlias=True))
    return 1 - S.toarray()[:, :, 0] / 255


def vector(path, stretch=False):
    """What two drawings are compared by: the lines, whatever their weight, blurred a little and a lot."""
    a = raster(path, stretch=stretch); edge = np.hypot(*np.gradient(a)); out = []
    for v, r in ((edge, 1), (edge, 2), (a, 2)):
        v = gaussian_filter(v, r, mode="constant");              # blurred, so that a line a little to the side still counts
        v = v - v.mean(); out.append(v.ravel() / (np.linalg.norm(v) or 1))
    return np.concatenate(out) / 3 ** .5


def strokes(path):
    """What two drawings of different styles are compared by: which way the strokes run, and where. A brush letter and one with even strokes have the same strokes in the same
    order across the box, but not the same weight or spacing. So each drawing is spread until its strokes are evenly far apart, and only the directions of its edges are kept
    (the usual way to read handwritten Chinese characters)."""
    a = raster(path, 128); ys, xs = np.nonzero(a > .4); a = zoom(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 96 / max(np.ptp(ys) + 1, np.ptp(xs) + 1), order=1); a = np.pad(a > .43, 3).astype(float)
    f = gaussian_filter(a, 1.3); gx, gy = sobel(f, 1), sobel(f, 0); m = np.hypot(gx, gy); y, x = np.nonzero(m > .05 * m.max()); way = np.arctan2(gy, gx)[y, x] % np.pi / np.pi * 8; k = way.astype(int)

    def spread(ax):                                        # where each row or column comes to stand, 0 to 15: seven tenths by the strokes it crosses, three tenths as it was
        n = a.shape[1 - ax]; d = gaussian_filter(np.abs(np.diff(a, axis=1 - ax, append=0)), 1.5).sum(ax) + .02; c = np.cumsum(.7 * d / d.sum() + .3 / n); return (c - c[0]) / (c[-1] - c[0]) * 15
    X, Y = spread(0)[x], spread(1)[y]; i, j = X.astype(int).clip(0, 14), Y.astype(int).clip(0, 14); out = np.zeros((8, 16, 16))
    for dk, u in ((k % 8, 1 - way + k), ((k + 1) % 8, way - k)):
        for dj in (0, 1):
            for di in (0, 1):
                np.add.at(out, (dk, j + dj, i + di), m[y, x] * u * np.abs(1 - dj - Y + j) * np.abs(1 - di - X + i))
    return np.sqrt(gaussian_filter(out, (0, 1, 1), mode="constant")).ravel()


def likeness(ours, theirs):
    """How alike every pair of drawings is, by strokes(): what all signs share is taken out first. Also the published signs among themselves."""
    A, B = (np.array([strokes(p) for p in ps], np.float32) for ps in (ours, theirs)); A, B = A - A.mean(0), B - B.mean(0)
    A, B = (v / np.linalg.norm(v, axis=1, keepdims=True) for v in (A, B)); return A @ B.T, B @ B.T


def holes(path, n=220):
    """Closed white areas of more than a speck."""
    lab, k = label(raster(path, n) < .5); size = sum_labels(np.ones_like(lab), lab, range(1, k + 1))
    return int((size > 14).sum()) - 1


def published(cfg):
    if "chart" in cfg:
        import sign_charts
        return sign_charts.signs(cfg["chart"], codes(cfg))
    faces = [q.Face(f) for f in cfg["trusted"]]; out = {}
    for u in codes(cfg):
        for f in faces:
            g = f.hb.get_nominal_glyph(u)
            if not g: continue
            p = f.path(g); run = f.shape(chr(u))[0]
            if len(run) > 1 and f.hb.get_nominal_glyph(0x25CC) not in [n for n, *_ in run]:      # put together from parts by the font's rules
                p = skia.Path(); [p.addPath(f.path(n), x, y) for n, _, x, y in run]
            if not p.computeTightBounds().isEmpty(): out[u] = (p, f.upem); break
    return out


def size(path): b = path.computeTightBounds(); return b.width(), b.height()


def write(script, cfg, words, pub):
    import importlib
    about = importlib.import_module(f"script_{script}").ABOUT; ref = np.median([size(p)[1] / m for p, m in pub.values()]) if pub else 1
    L = [f"{script.upper()}: WHAT EACH SIGN MUST LOOK LIKE", "", "The words say what the picture shows. Width and height were measured on a published font, never on our drawings.", "tools/qa_signs.py checks the font against this file.", "",
         "HOW TO READ IT", about, "Wide: the width of the sign for a height of 100. High: its height against the usual sign of the script, 100. Not measured: no published font was found, so the sign was drawn from its name or from a published list of signs.", "", "SIGNS", "code | sign | wide | high | description"]
    for u in (u for u in codes(cfg) if u in words):          # check 1 names the ones that are missing
        w, h = size(pub[u][0]) if u in pub else (0, 0); L.append(f"U+{u:04X} | {chr(u)} | {f'{100 * w / h:.0f} | {100 * h / pub[u][1] / ref:.0f}' if h else 'not measured | not measured'} | {words[u]}")
    open(f"{ROOT}/docs/scripts/{script}.txt", "w").write("\n".join(L) + "\n")


def main():
    script = sys.argv[1]; cfg = q.config(script); full = "--list" in sys.argv
    import build_script as b
    path = b.font_path(script); want = codes(cfg); drawn, _ = signs.load(script); words = {u: w for u, (_, w) in drawn.items()}; pub = published(cfg)
    if "--write" in sys.argv: write(script, cfg, words, pub)
    say = lambda us: " ".join(f"{u:04X}" for u in (us if full else us[:24])) + ("" if full or len(us) <= 24 else f" and {len(us) - 24} more")
    font = TTFont(path); cm = font.getBestCmap(); miss = [u for u in want if u not in cm or u not in words]
    F = {w: q.Face(path, w, 16) for w in (200, 400, 800)}; at = lambda w, u: F[w].path(F[w].hb.get_nominal_glyph(u)); have = [u for u in want if u not in miss]
    V, Z = (np.array([vector(at(400, u), z) for u in have], np.float32) for z in (False, True)); same = [(have[i], have[j]) for i, j in np.argwhere(np.triu(V @ V.T, 1) > .9995)]
    print(f"{script}\n1 complete: {len(have)} of {len(want)} signs", "PASS" if not miss else "missing " + say(miss), f"; drawn alike: {' '.join(f'{x:04X}={y:04X}' for x, y in same)}" if same else "")
    ref = [u for u in have if u in pub]
    if ref:
        R, T = (np.array([vector(pub[u][0], z) for u in ref], np.float32) for z in (False, True)); own = {u: i for i, u in enumerate(have)}; k = [own[u] for u in ref]
        lines = cfg.get("by_strokes"); C, alike = likeness([at(400, u) for u in ref], [pub[u][0] for u in ref]) if lines else (np.maximum(V[k] @ R.T, Z[k] @ T.T), R @ R.T); me = C.diagonal()
        twin = alike > .97                                # signs that Unicode shows (nearly) alike don't count against one another
        a, b = (np.log([max(size(p)) for p in ps]) for ps in ([at(400, u) for u in ref], [pub[u][0] for u in ref])); a, b = a[:, None] - a[None], b[:, None] - b[None]
        kin = (alike > (2 if lines else .88)) & (abs(b) > .08) & (a * b > 0) & (abs(a) > .08); sized = int(((C > me[:, None] + 1e-6) & kin & ~twin).any(1).sum()); twin |= kin      # one shape in two sizes: the pictures here are all of one size, so ours must differ in size the same way round
        near = ((C > me[:, None] + 1e-6) & ~twin).sum(1)
        bad = [f"{u:04X}>{ref[int(np.argmax(np.where(twin[i], -1, C[i])))]:04X}" for i, u in enumerate(ref) if near[i]]; far = [u for i, u in enumerate(ref) if near[i] > 4]
        print(f"2 matching: {sum(near == 0)} of {len(ref)} nearest to their own published sign ({100 * np.mean(near == 0):.1f}%), {sum(near < 5)} in the first five; median likeness {np.median(me):.2f}", "PASS" if np.mean(near == 0) > .9 else "LOOK")
        if bad: print("   nearer to another:", " ".join(bad if full else bad[:24]))
        if far: print("   not in the first five:", say(far))
        if sized: print(f"   told apart by size: {sized}, the same shape as another sign and larger or smaller than it, as published")
        r = [(u, (lambda a, b: (a[0] / a[1]) / (b[0] / b[1]))(size(at(400, u)), size(pub[u][0]))) for u in ref if min(*size(pub[u][0]), *size(at(400, u))) > 12]; off = [u for u, x in r if not .67 < x < 1.5]
        print(f"5 words: {len(r) - len(off)} of {len(r)} as wide for their height as the published sign", "PASS" if not off else "look: " + say(off))
    up, low = font["hhea"].ascent, font["hhea"].descent; cut, tight = {}, {}
    for w in F:
        for u in have:
            g = F[w].hb.get_nominal_glyph(u); p = F[w].path(g).computeTightBounds(); adv = F[w].hb.get_glyph_h_advance(g)
            if not adv and "seat" in cfg:                       # a sign laid over another: where it lands on that one
                b = q.hb.Buffer(); b.add_str(cfg["seat"] + chr(u)); b.guess_segment_properties(); q.hb.shape(F[w].hb, b); p.offset(0, b.glyph_positions[-1].y_offset)
            if p.bottom() > up or p.top() < low: cut[u] = max(cut.get(u, 0), round(max(p.bottom() - up, low - p.top())))
            if adv and min(p.left(), adv - p.right()) < 12: tight[u] = 1
    print("3 room:", "PASS" if not cut and not tight else f"cut off (units): {' '.join(f'{u:04X}:{v}' for u, v in list(cut.items())[:None if full else 24])} ; too near the next sign: {say(list(tight))}")
    h = [(u, holes(at(400, u)), holes(at(800, u))) for u in have]; shut = [u for u, a, z in h if z < a]; much = [u for u, a, z in h if a - z > max(1, .34 * a)]
    print(f"4 bold: {len(have) - len(shut)} of {len(have)} keep every hole open; {len(much)} lose more than a third:", say(much) or "none")
    import importlib
    if test := getattr(importlib.import_module(f"script_{script}"), "text_test", None):
        n, wrong = test(F[400]); print(f"6 text: {n - len(wrong)} of {n} set as they should", "PASS" if not wrong else "LOOK " + " ".join(wrong if full else wrong[:24]))


if __name__ == "__main__":
    main()
