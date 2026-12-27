"""Moves the parts of a few Chinese characters a little, until each looks like itself: closest to its own published drawing, and farther from its look-alikes.

    python3 tools/han_nudge.py 5 㣩㩳㰖            # rewrites their lines in tools/han/layout_5.txt. Look at every one afterwards

For characters that the look-alike check (tools/qa_script.py, check 3) or the stroke check (tools/qa_strokes.py) names although every stroke is there.
tools/han_fit.py places the parts by distance alone and does not know what a character can be mistaken for. This measures as those two checks do, without a build.
A character with a wrong or missing part needs a drawing in tools/han/parts*.txt instead. Running tools/han_fit.py on the same characters afterwards undoes this.
"""
import os, re, sys
from multiprocessing import get_context
import numpy as np
import skia
from scipy import ndimage
from scipy.spatial import cKDTree
import build_script as bs, han_kit, qa_script as qa, qa_strokes as qs
from square import _sample, inside, frame, place, strokes, thinned

N, P = 96, bs.params(400, 16)
TRIES = 700
FAR = 15                                                    # how far a side of a part may go, in hundredths of the square


def drawn(ps):
    """The strokes of a character at Regular, as han_kit.fill() makes them."""
    text = "; ".join(han_kit.joined([han_kit.moved(s, m) for k, m in ps for s in PARTS[k]])); x = [float(a) for a, _ in han_kit.NUM.findall(text)]
    return thinned(strokes(text, place(inside(han_kit.clear(P, min(x), max(x)), frame(P, 0))), 1.0, P.W), P.W, floor=.6, full=P.W, even=True, gap=.3)


def lines(st):
    """Points in the middle of the strokes, as qa_strokes.middle() finds them in a font."""
    a = np.array([p[:2] for s in st if hasattr(s, "p") for p in _sample(s, 12)]); return np.c_[a[:, 0] / 10, 88 - a[:, 1] / 10]


def ink(st, box=None):
    """The picture that the look-alike check takes. Without a box: the edges of the drawing."""
    s = skia.Surface(N, N); c = s.getCanvas(); edge = skia.Rect.MakeEmpty()
    if box:
        x0, y0, x1, y1 = box; c.translate(N * .1, N * .9); c.scale(N * .8 / (x1 - x0), -N * .8 / (y1 - y0)); c.translate(-x0, -y0)
    for k in st:
        if hasattr(k, "p"):
            w = P.W * k.wf; edge.join(k.p.computeTightBounds().makeOutset(w / 2, w / 2))
            c.drawPath(k.p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
    return s.makeImageSnapshot().toarray()[:, :, 3] > 100 if box else edge


def start(n):
    """Everything that stays the same for all characters of a set."""
    global CFG, CHARS, PARTS, OURS, SHAPES, MIDDLES
    CFG = qa.config(f"chinese_{n}"); CHARS = han_kit.layout(n); PARTS = han_kit.load_parts()[0]
    q = lambda B: [np.percentile([b[i] for b in B], p) for i, p in enumerate((10, 10, 90, 90))]; L = CFG["letters"][::25]
    OURS = q([tuple(ink(drawn(CHARS[c][1]))) for c in L]); SHAPES, MIDDLES = [], []
    if CFG.get("charts"):                                   # rare characters: Unicode's charts, read by tools/han_charts.py
        import glob, han_charts
        held = han_charts.forms(set(CFG["letters"]))
        for k in (0, 1):
            pics = {c: v[k] > 110 for c, v in held.items() if len(v) > k}
            if pics:
                box = q([(x.min(), y.min(), x.max(), y.max()) for c in list(pics)[::25] for y, x in [np.nonzero(pics[c])]]); SHAPES.append(lambda c, pics=pics, box=box: pictured(pics.get(c), box))
        want = {ord(c) for c in CFG["letters"]}; forms = {}
        for f in sorted(glob.glob(f"{bs.bv.ROOT}/build/charts/*_middle.npz")):
            z = np.load(f); pts, at = z["q"], z["at"]
            for i, u in enumerate(z["code"].tolist()):
                if u in want:
                    forms.setdefault(chr(u), []).append(qs.seated(pts[at[i]:at[i + 1], :2].astype(float)))
        MIDDLES.append(lambda c: forms.get(c, []))
        return
    for f in map(qa.Face, CFG["trusted"]):
        box = q([tuple(f.path(f.shape(c)[0][0][0]).computeTightBounds()) for c in L if f.shape(c)[0][0][0]])
        SHAPES.append(lambda c, f=f, box=box: published(f, c, box)); MIDDLES.append(lambda c, f=f: [m] if (m := qs.middle(f, c)) is not None else [])


def published(f, c, box):
    g = f.shape(c)[0][0][0]
    if not g:
        return None
    x0, y0, x1, y1 = box; s = skia.Surface(N, N); d = s.getCanvas(); d.translate(N * .1, N * .9); d.scale(N * .8 / (x1 - x0), -N * .8 / (y1 - y0)); d.translate(-x0, -y0)
    d.drawPath(f.path(g), skia.Paint(AntiAlias=True)); f.cache.clear(); return s.makeImageSnapshot().toarray()[:, :, 3] > 100


def pictured(p, box):
    if p is None:
        return None
    x0, y0, x1, y1 = box; at = lambda a, b, size: np.clip(np.round(a + (np.arange(N) / N - .1) / .8 * (b - a)), 0, size - 1).astype(int); return p[np.ix_(at(y0, y1, p.shape[0]), at(x0, x1, p.shape[1]))]


def judging(c):
    """A function that tells how a drawing of c does: (longest stroke out of place, lead over its closest look-alike, distance from the published drawings). The first two as in the checks."""
    field = lambda a: ndimage.distance_transform_edt(~a).astype("f4"); far = lambda v: np.partition(v, k := int(len(v) * .93))[k]
    held = {m: [(a, field(a), a.mean()) for f in SHAPES if (a := f(m)) is not None and a.any()] for m in CFG["rivals"](c)[:9]}; held = {m: v for m, v in held.items() if v}
    middles = [(m, cKDTree(m)) for f in MIDDLES for m in f(c)]

    def judge(ps):
        st = drawn(ps); q = lines(st); t = cKDTree(q); a = ink(st, OURS); fa = field(a); d, out, near = {}, [], []; long = len(q) * 1.2          # the points of lines() stand 1.2 apart
        for m, tm in middles:
            u, v = tm.query(q)[0], t.query(m)[0]; out.append(max((u > qs.FAR).mean(), (v > qs.FAR).mean()) * long); near.append((np.minimum(u, 15).mean() + np.minimum(v, 15).mean()) / 2)
        for m, v in held.items():
            d[m] = np.median([max(far(fa[b]), far(fb[a])) + (fa[b].mean() + fb[a].mean()) / 2 for b, fb, _ in v])
        return min(out, default=0), min((v for m, v in d.items() if m != c), default=99) - d.get(c, 0), min(near, default=0) + .3 * d.get(c, 0)
    return judge


def nudged(c):
    """The new places of the parts of one character, with (longest stroke out of place, lead over its closest look-alike) before and after."""
    made, ps = CHARS[c]; box0 = np.array([m for _, m in ps], float) * (1, 1, 100, 100); judge = judging(c)       # all in hundredths of the square
    boxed = lambda B: [(k, (x, y, w / 100, h / 100)) for (k, _), (x, y, w, h) in zip(ps, B)]

    def cost(r, B):
        return r[2] + .15 * max(0, r[0] - 10) + 3 * max(0, .5 - r[1]) + .04 * np.abs(B - box0).mean()
    first = r = judge(boxed(box0)); B, best = box0, cost(first, box0); rng = np.random.default_rng(ord(c))
    for n in range(TRIES):
        C = B.copy(); step = 3.5 if n < TRIES / 2 else 1.5
        for k in rng.choice(len(ps), size=min(len(ps), int(rng.integers(1, 3))), replace=False):
            move, grow = rng.normal(0, step, 2) * (rng.random(2) < .7), rng.normal(0, step, 2) * (rng.random(2) < .5)
            C[k, :2] += move - grow / 2; C[k, 2:] += grow * (box0[k, 2:] > 0)
        if np.abs(C - box0).max() > FAR or (C[:, 2:] < .6 * box0[:, 2:]).any():
            continue
        try:
            s = judge(boxed(C))
        except (ValueError, IndexError):                    # a part too small to be drawn
            continue
        if (e := cost(s, C)) < best:
            B, best, r = C, e, s
    return c, boxed(B), first[:2], r[:2]


def main():
    n, chars = sys.argv[1], [c for c in dict.fromkeys("".join(sys.argv[2:])) if not c.isspace()]; n = int(n) if n.isdigit() else n; start(n)
    with get_context("fork").Pool(maxtasksperchild=4) as pool:
        new = {}
        for c, ps, a, b in pool.imap_unordered(nudged, [c for c in chars if len(CHARS[c][1]) > 1]):
            new[c] = ps; print(f"{c} longest stroke out of place {a[0]:.0f} -> {b[0]:.0f}, lead over its look-alike {a[1]:.2f} -> {b[1]:.2f}", flush=True)
    path = f"{han_kit.HERE}/layout_{n}.txt"; rows = open(path, encoding="utf8").read().split("\n")
    for i, row in enumerate(rows):
        if row and row[0] in new and row[1:2] == " ":
            rows[i] = " ".join(row.split()[:2] + [f"{k}:{x * 10:.0f},{y * 10:.0f},{w * 1000:.0f},{h * 1000:.0f}" for k, (x, y, w, h) in new[row[0]]])
    open(path, "w", encoding="utf8").write("\n".join(rows))


if __name__ == "__main__":
    main()
