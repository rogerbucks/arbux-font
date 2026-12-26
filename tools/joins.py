"""Stroke ends that just miss the stroke they should meet are moved onto it, for signs put together from many parts by a program (Small Seal).

An end that stops a little beside or beyond another stroke's centre line shows as a small bump or dent at the joint when zoomed in. meet() moves such ends, by no more
than REACH units: along their own stroke when that reaches the other one, sideways otherwise. A stroke that is one straight line moves as a whole, so that it stays
upright or level. Works on centre lines only, so every weight gets the same move and the variable font stays intact.
"""
import math
import numpy as np
import skia

REACH = 20          # units. Ends further away than this are meant to stand clear, or lie on the other stroke's edge
STUB = 30           # units. A stroke that ends this short a way past a crossing shows only as a bump, so it is cut back to the crossing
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
                    if any(np.hypot(*(mid[:, None] - r[None]).transpose(2, 0, 1)).min() < STEP for j, r in enumerate(pts) if j != i and len(r) and len(mid)): continue
                if math.dist(e, start[i][last]) + np.hypot(*to) > STUB: continue          # two strokes must not chase each other
                _move(o, None if whole else last, to); lines[i].p = _path(o); pts[i] = _points(lines[i].p); moved = True
        if not moved: break
    return strokes
