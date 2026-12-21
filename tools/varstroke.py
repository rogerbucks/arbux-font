"""Interpolation-safe stroke expansion for variable fonts.

Every skeleton segment becomes its own closed "capsule" contour: the segment offset
by half the stroke width on each side, plus round caps at both ends. The number and
type of points depends only on the skeleton's structure, never on the stroke width
or the metrics, so every master is point-compatible and weight interpolates exactly
(offset points are linear in the stroke width). Overlapping capsules give round joins
for free; variable fonts keep the overlaps, static fonts get them removed.
"""
import math
import skia
import pathops

N_CURVE = 4          # quadratic pieces per offset cubic side
CAP_PIECES = 4       # quadratic pieces per semicircle cap


def _v(a, b):
    return (b[0] - a[0], b[1] - a[1])


def _norm(v):
    l = math.hypot(*v)
    return (v[0] / l, v[1] / l) if l > 1e-9 else (1.0, 0.0)


def _cubic(p, t):
    mt = 1 - t
    return (mt**3 * p[0][0] + 3 * mt * mt * t * p[1][0] + 3 * mt * t * t * p[2][0] + t**3 * p[3][0],
            mt**3 * p[0][1] + 3 * mt * mt * t * p[1][1] + 3 * mt * t * t * p[2][1] + t**3 * p[3][1])


def _ctan(p, t):
    """Unit tangent of a cubic, robust where control points coincide with ends."""
    mt = 1 - t
    d = (3 * mt * mt * (p[1][0] - p[0][0]) + 6 * mt * t * (p[2][0] - p[1][0]) + 3 * t * t * (p[3][0] - p[2][0]),
         3 * mt * mt * (p[1][1] - p[0][1]) + 6 * mt * t * (p[2][1] - p[1][1]) + 3 * t * t * (p[3][1] - p[2][1]))
    if math.hypot(*d) < 1e-6:
        a, b = _cubic(p, max(0, t - 0.01)), _cubic(p, min(1, t + 0.01))
        d = _v(a, b)
        if math.hypot(*d) < 1e-9:
            d = _v(p[0], p[3])
    return _norm(d)


def _isect(a, ta, b, tb):
    """Control point for a quadratic from a (tangent ta) to b (tangent tb)."""
    den = ta[0] * tb[1] - ta[1] * tb[0]
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if abs(den) < 1e-6:
        return mid
    dx, dy = b[0] - a[0], b[1] - a[1]
    s = (dx * tb[1] - dy * tb[0]) / den
    c = (a[0] + ta[0] * s, a[1] + ta[1] * s)
    if math.hypot(*_v(mid, c)) > 2 * math.hypot(dx, dy) + 1:
        return mid
    return c


def _cap(center, n_from, r):
    """Semicircle (clockwise) from center + r*n_from to center - r*n_from. Returns quad pieces."""
    a0 = math.atan2(n_from[1], n_from[0])
    step = -math.pi / CAP_PIECES
    k = r / math.cos(step / 2)
    out = []
    for i in range(CAP_PIECES):
        am = a0 + step * (i + 0.5)
        a1 = a0 + step * (i + 1)
        out.append(((center[0] + k * math.cos(am), center[1] + k * math.sin(am)),
                    (center[0] + r * math.cos(a1), center[1] + r * math.sin(a1))))
    return out


def _segments(path):
    """Yield ('L', p0, p1) or ('C', p0, c1, c2, p1) for every segment, closing lines included."""
    it = skia.Path.Iter(path, False)
    start = cur = None
    while True:
        verb, pts = it.next()
        if verb == skia.Path.kDone_Verb:
            break
        P = [(q.x(), q.y()) for q in pts]
        if verb == skia.Path.kMove_Verb:
            start = cur = P[0]
        elif verb == skia.Path.kLine_Verb:
            yield ("L", cur, P[1]); cur = P[1]
        elif verb == skia.Path.kCubic_Verb:
            yield ("C", cur, P[1], P[2], P[3]); cur = P[3]
        elif verb == skia.Path.kClose_Verb:
            yield ("L", cur, start); cur = start


def capsule(seg, w):
    """Ops for one closed contour: list of ('M', p) / ('L', p) / ('Q', c, p)."""
    if seg[0] == "L":
        p0, p1 = seg[1], seg[2]
        t = _norm(_v(p0, p1))
        n = (-t[1], t[0])
        L = [(p0[0] + n[0] * w, p0[1] + n[1] * w), (p1[0] + n[0] * w, p1[1] + n[1] * w)]
        R = [(p1[0] - n[0] * w, p1[1] - n[1] * w), (p0[0] - n[0] * w, p0[1] - n[1] * w)]
        ops = [("M", L[0]), ("L", L[1])]
        ops += [("Q", c, p) for c, p in _cap(p1, n, w)]
        ops += [("L", R[1])]
        ops += [("Q", c, p) for c, p in _cap(p0, (-n[0], -n[1]), w)]
        return ops
    P = seg[1:]
    ts = [i / N_CURVE for i in range(N_CURVE + 1)]
    pts = [_cubic(P, t) for t in ts]
    tans = [_ctan(P, t) for t in ts]
    nrm = [(-t[1], t[0]) for t in tans]
    left = [(p[0] + n[0] * w, p[1] + n[1] * w) for p, n in zip(pts, nrm)]
    right = [(p[0] - n[0] * w, p[1] - n[1] * w) for p, n in zip(pts, nrm)]
    ops = [("M", left[0])]
    for i in range(N_CURVE):
        ops.append(("Q", _isect(left[i], tans[i], left[i + 1], tans[i + 1]), left[i + 1]))
    ops += [("Q", c, p) for c, p in _cap(pts[-1], nrm[-1], w)]
    for i in range(N_CURVE, 0, -1):
        ops.append(("Q", _isect(right[i], tans[i], right[i - 1], tans[i - 1]), right[i - 1]))
    ops += [("Q", c, p) for c, p in _cap(pts[0], (-nrm[0][0], -nrm[0][1]), w)]
    return ops


def dot(x, y, r):
    ops = [("M", (x + r, y))]
    ops += [("Q", c, p) for c, p in _cap((x, y), (1, 0), r)]
    ops += [("Q", c, p) for c, p in _cap((x, y), (-1, 0), r)]
    return ops


def _area(ops):
    pts = [o[-1] for o in ops]
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) / 2


def _reverse(ops):
    """Reverse a closed contour of M/L/Q ops."""
    segs = []
    cur = ops[0][1]
    for o in ops[1:]:
        segs.append((cur, o))
        cur = o[-1]
    segs.append((cur, ("L", ops[0][1])))  # implicit close
    out = [("M", ops[0][1])]
    for start, o in reversed(segs):
        if o[0] == "L":
            out.append(("L", start))
        else:
            out.append(("Q", o[1], start))
    # drop the closing duplicate (last point == first point)
    if out[-1][0] == "L" and out[-1][1] == out[0][1]:
        out.pop()
    return out


def contours(strokes, W):
    from skeleton import Dot
    w = W / 2
    out = []
    for s in strokes:
        if isinstance(s, Dot):
            out.append(dot(s.x, s.y, s.r))
            continue
        for seg in _segments(s.p):
            out.append(capsule(seg, w))
    # TrueType: clockwise outer contours (negative area in y-up)
    return [_reverse(c) if _area(c) > 0 else c for c in out]


def draw(cs, pen, dx=0, nd=0):
    r = (lambda p: (round(p[0] + dx, nd) if nd else round(p[0] + dx), round(p[1], nd) if nd else round(p[1])))
    for c in cs:
        # a contour that ends where it started must close on exactly the same point in every
        # master, otherwise rounding decides whether the pen drops the duplicate (point counts differ)
        c = list(c)
        if c[-1][0] != "M" and math.hypot(*_v(c[-1][-1], c[0][1])) < 2:
            c[-1] = c[-1][:-1] + (c[0][1],)
        for o in c:
            if o[0] == "M":
                pen.moveTo(r(o[1]))
            elif o[0] == "L":
                pen.lineTo(r(o[1]))
            else:
                pen.qCurveTo(r(o[1]), r(o[2]))
        pen.closePath()


def union(cs):
    pp = pathops.Path()
    draw(cs, pp.getPen(), nd=3)
    return pathops.simplify(pp, clockwise=True)


def bounds(cs):
    """Tight bounds of the overlapping contours (no overlap removal needed)."""
    pp = pathops.Path()
    draw(cs, pp.getPen(), nd=3)
    return pp.bounds
