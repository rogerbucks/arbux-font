"""Chinese: is every stroke there, and where it belongs? Used by tools/qa_describe.py for the scripts whose QA says strokes=True.

Counting loops and separate pieces, as for other scripts, says little here: whether two strokes touch is a matter of style, and the published fonts differ in it
for nearly every character. So the middle of every stroke is compared with the published drawings of the same character, both ways: a stroke of ours that they
don't have, and a stroke of theirs that we lack. A character is named when a stretch of LONG or more has nothing within FAR, in every published font that has
the character. The published fonts are held against each other in the same way, and ours may have no more than the middle one of them.
"""
import os, sys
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
