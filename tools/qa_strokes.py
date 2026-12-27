"""Chinese: is every stroke there, and where it belongs? Used by tools/qa_describe.py for the scripts whose QA says strokes=True.

Counting loops and separate pieces, as for other scripts, says little here: whether two strokes touch is a matter of style, and the published fonts differ in it
for nearly every character. So the middle of every stroke is compared with the published drawings of the same character, both ways: a stroke of ours that they
don't have, and a stroke of theirs that we lack. A character is named when a stretch of LONG or more has nothing within FAR, in every published font that has
the character. The published fonts are held against each other in the same way, and ours may have no more than the middle one of them.

Hardly any font has the rare characters (charts=True in the QA). They are compared with Unicode's own charts, which tools/han_charts.py reads, and the yardstick is how
often two national forms of one character in the chart differ.

    python3 tools/qa_strokes.py chinese_14          # the same check with every character it names
"""
import glob, os, sys
import numpy as np
import skia
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize
import qa_script as qa

N, FAR, LONG = 112, 9, 22                                  # pixels a square is measured at; hundredths of the square


def middle(face, c):
    """Points in the middle of the strokes, 100 to a square, or None."""
    run, _ = face.shape(c)
    if len(run) != 1 or not run[0][0]:
        return None
    s = skia.Surface(N, N); d = s.getCanvas(); k = N / face.upem; d.translate(0, N * .88); d.scale(k, -k); d.drawPath(face.path(run[0][0]), skia.Paint(AntiAlias=True)); face.cache.clear()
    y, x = np.nonzero(skeletonize(s.makeImageSnapshot().toarray()[:, :, 3] > 110))
    return np.c_[x, y] * 100 / N if len(x) > 3 else None


def missing(a, b):
    """How long the lines of a are that have nothing of b near them."""
    return (cKDTree(b).query(a)[0] > FAR).sum() * 112 / N


def worst(a, others):
    v = [max(missing(a, b), missing(b, a)) for b in others if b is not None]; return min(v) if a is not None and v else None


def _job(c):
    P = [middle(f, c) for f in _faces]; return c, [worst(p, P[1:i] + P[i + 1:] if i else P[1:]) if p is not None else None for i, p in enumerate(P)]


def check(cfg, path):
    if cfg.get("charts"):
        return against_charts(cfg, path)
    from multiprocessing import get_context
    global _faces
    _faces = [qa.Face(path, 400, 16)] + [qa.Face(f) for f in cfg["trusted"]]
    with get_context("fork").Pool() as pool:
        R = pool.map(_job, cfg["letters"], chunksize=40)
    bad = [[(c, v[i]) for c, v in R if v[i] is not None and v[i] >= LONG] for i in range(len(_faces))]; n = [sum(v[i] is not None for _, v in R) for i in range(len(_faces))]
    ours = sorted(bad[0], key=lambda x: -x[1]); usual = [len(b) for b in bad[1:]]
    print(f"400 {n[0]} characters compared stroke by stroke: {len(ours)} differ\n  " + " ".join(f"{c}{v:.0f}" for c, v in ours[:150]))
    print("  published fonts against each other: " + ", ".join(f"{b} of {k}" for b, k in zip(usual, n[1:])))
    return ours, bool(len(ours) / max(1, n[0]) > float(np.median([b / k for b, k in zip(usual, n[1:]) if k] or [0])))


def seated(q):
    """A chart picture that hangs over the upper or lower edge of its square stands in the wrong place, about one in 200. Ours stands in the middle, so the picture is moved there first."""
    top, foot = q[:, 1].min(), q[:, 1].max()
    if not (top < 0 and foot < 87 or foot > 97):
        return q
    a, b = (7, 91) if foot - top > 72 else (50 - (foot - top) / 2, 50 + (foot - top) / 2)
    return np.c_[q[:, 0], a + (q[:, 1] - top) * (b - a) / (foot - top)]


def _chart_job(c):
    ours = middle(_faces[0], c); forms = _forms.get(c, []); step = 100 / 182 / .4                                # the charts keep two points in five, 182 to a square
    far = lambda a, b, k: (cKDTree(b).query(a)[0] > FAR).sum() * k
    pair = lambda a, b, k: max(far(a, b, k), far(b, a, step))
    return c, min((pair(ours, f, 100 / N) for f in forms), default=None) if ours is not None else None, pair(forms[0], forms[1], step) if len(forms) > 1 else None


def against_charts(cfg, path, names=150):
    """The same against the national forms in Unicode's charts. A character passes when it is like one of them."""
    from multiprocessing import get_context
    global _faces, _forms
    _faces, _forms, want = [qa.Face(path, 400, 16)], {}, {ord(c) for c in cfg["letters"]}
    for f in sorted(glob.glob(f"{qa.bs.bv.ROOT}/build/charts/*_middle.npz")):
        z = np.load(f); code = z["code"]; mine = [i for i, u in enumerate(code.tolist()) if u in want]
        if mine:
            q, at = z["q"], z["at"]
            for i in mine:
                _forms.setdefault(chr(code[i]), []).append(seated(q[at[i]:at[i + 1], :2].astype(float)))
    with get_context("fork").Pool() as pool:
        R = pool.map(_chart_job, cfg["letters"], chunksize=40)
    ours = sorted(((c, v) for c, v, _ in R if v is not None and v >= LONG), key=lambda x: -x[1]); two = [v for _, _, v in R if v is not None]; seen = sum(v is not None for _, v, _ in R); far = sum(v >= LONG for v in two)
    if seen < len(cfg["letters"]):
        print(f"{len(cfg['letters']) - seen} characters have no chart here: run python3 tools/han_charts.py first"); return ours, True
    print(f"400 {seen} characters compared with Unicode's charts, stroke by stroke: {len(ours)} differ\n  " + " ".join(f"{c}{v:.0f}" for c, v in ours[:names]))
    print(f"  two national forms in the chart against each other: {far} of {len(two)}")
    return ours, bool(len(ours) / seen > far / max(1, len(two)))


if __name__ == "__main__":
    against_charts(qa.config(sys.argv[1]), qa.bs.font_path(sys.argv[1]), 9999)
