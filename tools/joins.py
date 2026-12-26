"""Stroke ends that just miss the stroke they should meet are moved onto it, for signs put together from many parts by a program (Small Seal).

An end that stops a little beside or beyond another stroke's centre line shows as a small bump or dent at the joint when zoomed in. meet() moves such ends, by no more
than REACH units: along their own stroke when that reaches the other one, sideways otherwise. A stroke that is one straight line moves as a whole, so that it stays
upright or level. Works on centre lines only, so every weight gets the same move and the variable font stays intact.

clear() then looks at ends that stop so close to another stroke that the two touch, although their centre lines don't meet. Such an end is cut back until there is white
between them in bold too. Where the Unicode chart shows the two joined, it is lengthened to meet the other stroke instead: those ends are listed in
tools/signs/joins-<script>.txt, one line a sign: CODE, then the place of each end in the box of 0 to 100, as x,y.
"""
import functools
import math
import os
import numpy as np
import skia
from scipy.spatial import cKDTree

REACH = 20          # units. Ends further away than this are meant to stand clear, or lie on the other stroke's edge
STUB = 30           # units. A stroke that ends this short a way past a crossing shows only as a bump, so it is cut back to the crossing
SLANT = 40          # a stroke that has to stay where it is may lean by one part in this many
STEP = 2.0


def _ops(p):
    """The path as [[verb, points]], or None when it is closed or has more than one part."""
    out = []; it = skia.Path.Iter(p, False)
    while True:
        verb, pts = it.next()
        if verb == skia.Path.kDone_Verb: break
        q = [(a.x(), a.y()) for a in pts]
        if verb == skia.Path.kMove_Verb: out.append(["M", q[:1]])
        elif verb == skia.Path.kLine_Verb: out.append(["L", q[1:]])
        elif verb == skia.Path.kCubic_Verb: out.append(["C", q[1:]])
        else: return None
    return out if len(out) > 1 and sum(o[0] == "M" for o in out) == 1 else None


def _path(ops):
    p = skia.Path()
    for v, q in ops:
        {"M": p.moveTo, "L": p.lineTo, "C": p.cubicTo}[v](*[c for a in q for c in a])
    return p


def _points(p):
    m = skia.PathMeasure(p, False, 4.0); out = []
    while True:
        n = max(1, math.ceil(m.getLength() / STEP)); out += [(q[0].x(), q[0].y()) for q in (m.getPosTan(m.getLength() * i / n) for i in range(n + 1)) if q]
        if not m.nextContour(): return np.array(out) if out else np.zeros((0, 2))


def _move(ops, last, d):
    """The end moved by d, with the handle beside it."""
    add = lambda a: (a[0] + d[0], a[1] + d[1])
    if sum(v != "M" for v, _ in ops) == 1 and ops[1][0] == "L" and last is None:
        for o in ops: o[1] = [add(a) for a in o[1]]
    elif last:
        o = ops[-1]; o[1][-1] = add(o[1][-1])
        if o[0] == "C": o[1][1] = add(o[1][1])
    else:
        ops[0][1][0] = add(ops[0][1][0])
        if ops[1][0] == "C": ops[1][1][0] = add(ops[1][1][0])


def meet(strokes):
    """The strokes of one sign, their ends moved where they just miss another stroke."""
    from skeleton import S
    lines = [s if type(s) is S else None for s in strokes]; ops = [_ops(s.p) if s else None for s in lines]; pts = [_points(s.p) if s else np.zeros((0, 2)) for s in lines]
    start = [(o[0][1][0], o[-1][1][-1]) if o else None for o in ops]
    for _ in range(3):
        moved = False
        for i, o in enumerate(ops):
            if not o or len(pts[i]) < 2 or math.dist(o[0][1][0], o[-1][1][-1]) < 1: continue
            for last in (False, True):
                e = o[-1][1][-1] if last else o[0][1][0]; near = [(np.hypot(*(q - e).T), q) for j, q in enumerate(pts) if j != i and len(q)]
                near = [(d.min(), d, q) for d, q in near]
                if not near: continue
                d, ds, q = min(near, key=lambda n: n[0])
                if not STEP * .6 < d < STUB: continue
                if d >= REACH:
                    own = pts[i][::-1] if last else pts[i]; own = own[:int(STUB / STEP) + 1]; gap = np.hypot(*(own[:, None] - q[None]).transpose(2, 0, 1)).min(1)
                    if gap.min() > STEP * .8 or len(pts[i]) * STEP < 3 * STUB: continue
                    _move(o, last, own[gap.argmin()] - e); lines[i].p = _path(o); pts[i] = _points(lines[i].p); moved = True; continue
                to = q[ds.argmin()] - e; whole = False
                if (o[-1] if last else o[1])[0] == "L":
                    b = (o[-2] if last else o[1])[1][-1]; t = np.array(e) - b; size = np.hypot(*t)
                    if size > REACH:
                        t = t / size; close = q[ds < REACH * 1.3] - e; side = np.abs(close @ (-t[1], t[0])); k = side.argmin()
                        if side[k] < STEP: to = t * (close[k] @ t)
                        else: whole = len(o) == 2
                if whole:                          # not when the other stroke is the shorter one and meets it end to end (that one moves), nor when this one crosses a third stroke
                    mid = pts[i][int(1.5 * REACH / STEP):-int(1.5 * REACH / STEP)]
                    if len(q) < len(pts[i]) and min(ds.argmin(), len(q) - 1 - ds.argmin()) < 3: continue
                    if any(np.hypot(*(mid[:, None] - r[None]).transpose(2, 0, 1)).min() < STEP for j, r in enumerate(pts) if j != i and len(r) and len(mid)):
                        if np.hypot(*to) * SLANT > size: continue
                        whole = False           # a long one may lean a little instead: nobody sees that, but the bump shows
                if math.dist(e, start[i][last]) + np.hypot(*to) > STUB: continue          # two strokes must not chase each other
                _move(o, None if whole else last, to); lines[i].p = _path(o); pts[i] = _points(lines[i].p); moved = True
        if not moved: break
    return strokes


@functools.lru_cache(None)
def joined(script):
    """{code: places of the ends that meet the stroke in front of them}."""
    path = f"{os.path.dirname(os.path.abspath(__file__))}/signs/joins-{script}.txt"
    rows = [l.split() for l in open(path) if l.strip() and l[0] != "#"] if os.path.exists(path) else []
    return {int(c, 16): [tuple(float(v) for v in a.split(",")) for a in at] for c, *at in rows}


def ahead(own, others, far):
    """How far an end has to grow straight on to meet another stroke, or None. own: the points of its stroke, the end first."""
    e = own[0]; t = e - own[min(6, len(own) - 1)]; t = t / (np.hypot(*t) or 1); v = others - e; along = v @ t; side = np.abs(v @ (-t[1], t[0])); hit = along[(side < STEP * .7) & (along > 0) & (along < far)]
    return (t, hit.min()) if len(hit) else None


def clear(strokes, w, at=()):
    """Ends that touch another stroke without meeting it: cut back, or lengthened when their place is in at. w: the stroke at Regular."""
    from skeleton import S
    ops = [_ops(s.p) if type(s) is S else None for s in strokes]; pts = [_points(s.p) if o else (_points(s.p) if hasattr(s, "p") else np.zeros((0, 2))) for s, o in zip(strokes, ops)]
    for grow in (True, False):                     # first the ends that grow: they may be what another end has to keep clear of
        for i, o in enumerate(ops):
            if not o or len(pts[i]) < 3 or math.dist(o[0][1][0], o[-1][1][-1]) < 1: continue
            for last in (False, True):
                others = [q for j, q in enumerate(pts) if j != i and len(q)]
                if not others: continue
                others = np.concatenate(others); own = pts[i][::-1] if last else pts[i]; d = np.hypot(*(others - own[0]).T).min()
                if not .5 * w < d < 1.42 * w: continue
                meets = any(math.dist(own[0], a) < 12 for a in at)
                if grow != meets: continue
                if not grow:
                    n = int(min(1.25 * w, .4 * STEP * len(own)) / STEP) + 1; away = cKDTree(others).query(own[:n])[0]
                    cut = next((k for goal in (1.5, 1.4, 1.25, 1.1) if goal * w > d + 2 for k in range(1, n) if away[k] >= goal * w), None)
                    if cut and away[:cut + 1].min() >= .9 * d:
                        m = skia.PathMeasure(strokes[i].p, False, 4.0); size = m.getLength(); p = skia.Path(); c = cut * STEP
                        if m.getSegment(0 if last else c, size - c if last else size, p, True) and (new := _ops(p)):
                            o[:] = new; strokes[i].p = _path(o); pts[i] = _points(strokes[i].p)
                        continue
                    if d > 1.05 * w: continue       # too short to cut back, and in front of the other stroke: they meet
                if hit := ahead(own, others, (1.6 if grow else 1.25) * w):
                    _grow(o, last, hit[0] * hit[1]); strokes[i].p = _path(o); pts[i] = _points(strokes[i].p)
    return strokes


def _grow(ops, last, d):
    """The end lengthened by d: a straight stroke moves its end, a curve gets a straight piece."""
    e = ops[-1][1][-1] if last else ops[0][1][0]; to = (float(e[0] + d[0]), float(e[1] + d[1]))
    if last:
        if ops[-1][0] == "L": ops[-1][1][-1] = to
        else: ops.append(["L", [to]])
    elif ops[1][0] == "L": ops[0][1][0] = to
    else: ops[:1] = [["M", [to]], ["L", [e]]]
