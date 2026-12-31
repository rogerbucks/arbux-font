"""Interpolation-safe stroke expansion for variable fonts.

Every skeleton segment becomes its own closed "capsule" contour: the segment offset
by half the stroke width on each side, plus caps at both ends (round up to Regular; heavier
weights keep Regular's corner size, see _cap). The number and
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


AHEAD = False        # True: a control point that would lie behind the start or past the end is not used. A nearly straight curve that bends both ways
                     # otherwise throws a hairline far out of the stroke. Off for the older scripts, whose saved fonts would change (tools/script_seal.py turns it on)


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
    if AHEAD and (s < 0 or (b[0] - c[0]) * tb[0] + (b[1] - c[1]) * tb[1] < 0):
        return mid
    return c


def _semicircle(center, n_from, r):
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
        ops += [("Q", c, p) for c, p in _semicircle(p1, n, w)]
        ops += [("L", R[1])]
        ops += [("Q", c, p) for c, p in _semicircle(p0, (-n[0], -n[1]), w)]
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
    ops += [("Q", c, p) for c, p in _semicircle(pts[-1], nrm[-1], w)]
    for i in range(N_CURVE, 0, -1):
        ops.append(("Q", _isect(right[i], tans[i], right[i - 1], tans[i - 1]), right[i - 1]))
    ops += [("Q", c, p) for c, p in _semicircle(pts[0], (-nrm[0][0], -nrm[0][1]), w)]
    return ops


# ---------------------------------------------------------------- slim contours (runs)
# A stroke's segments that meet smoothly are drawn as ONE contour: left offsets along the run, a cap,
# right offsets back, a cap. A closed smooth stroke (o, 0) becomes two rings. Corners still start a new
# contour. Decisions use only the skeleton's structure + clear angle margins, so all
# masters stay point-compatible. About 5x fewer points than one capsule per segment.
SMOOTH_DEG = 12      # joins turning less than this are merged into one run
CAP_SLIM = 2         # quad pieces per semicircle cap


def _turn_deg(seg):
    """How far a segment's tangent turns (0 for lines)."""
    if seg[0] == "L":
        return 0.0
    P = seg[1:]
    tot, prev = 0.0, _ctan(P, 0)
    for i in range(1, 9):
        t = _ctan(P, i / 8)
        tot += abs(math.degrees(math.atan2(prev[0] * t[1] - prev[1] * t[0], prev[0] * t[0] + prev[1] * t[1])))
        prev = t
    return tot


class Plan:
    """Structure decisions (run breaks, rings, quads per side) recorded on the first master drawn and replayed
    on every other master, so all masters get the same points even where an angle is near a threshold."""
    def __init__(self):
        self.items, self.i, self.recording = [], 0, True

    def take(self, value):
        if self.recording:
            self.items.append(value); return value
        v = self.items[self.i]; self.i += 1
        return v

    def replay(self):
        self.recording, self.i = False, 0
        return self


_PLAN = None


def _decide(value):
    return _PLAN.take(value) if _PLAN is not None else value


BENDS = False        # True: S-shaped segments get enough quads to keep both bends (tools/build_script.py turns it on)


def _s_bend(seg):
    """Does the segment turn one way and then the other?"""
    ts = [_ctan(seg[1:], i / 12) for i in range(13)]
    d = [math.degrees(math.atan2(a[0] * b[1] - a[1] * b[0], a[0] * b[0] + a[1] * b[1])) for a, b in zip(ts, ts[1:])]
    return min(sum(x for x in d if x > 0), -sum(x for x in d if x < 0)) > 4


def _pieces(seg):
    """Quads per offset side, by how much the segment bends."""
    if seg[0] == "L":
        return 0
    a = _turn_deg(seg)
    if _decide(bool(BENDS and a < 110 and _s_bend(seg))):
        return _decide(4)
    return _decide(1 if a < 50 else 2 if a < 110 else 4)


def _side(seg, w, sign, n):
    """Offset of a segment on one side: start point, list of ('L', p) / ('Q', c, p) ops."""
    if seg[0] == "L":
        p0, p1 = seg[1], seg[2]
        t = _norm(_v(p0, p1)); nn = (-t[1] * sign * w, t[0] * sign * w)
        return (p0[0] + nn[0], p0[1] + nn[1]), [("L", (p1[0] + nn[0], p1[1] + nn[1]))], t, t
    P = seg[1:]
    ts = [i / n for i in range(n + 1)]
    pts = [_cubic(P, t) for t in ts]
    tans = [_ctan(P, t) for t in ts]
    off = [(p[0] - t[1] * sign * w, p[1] + t[0] * sign * w) for p, t in zip(pts, tans)]
    ops = [("Q", _isect(off[i], tans[i], off[i + 1], tans[i + 1]), off[i + 1]) for i in range(n)]
    return off[0], ops, tans[0], tans[-1]


def _end_tan(seg):
    return _norm(_v(seg[1], seg[2])) if seg[0] == "L" else _ctan(seg[1:], 1)


def _start_tan(seg):
    return _norm(_v(seg[1], seg[2])) if seg[0] == "L" else _ctan(seg[1:], 0)


def _angle(a, b):
    return abs(math.degrees(math.atan2(a[0] * b[1] - a[1] * b[0], a[0] * b[0] + a[1] * b[1])))


def _rev_seg(seg):
    return ("L", seg[2], seg[1]) if seg[0] == "L" else ("C", seg[4], seg[3], seg[2], seg[1])


def _cap_slim(center, n_from, r):
    a0 = math.atan2(n_from[1], n_from[0]); step = -math.pi / CAP_SLIM
    k = r / math.cos(step / 2); out = []
    for i in range(CAP_SLIM):
        am, a1 = a0 + step * (i + 0.5), a0 + step * (i + 1)
        out.append(("Q", (center[0] + k * math.cos(am), center[1] + k * math.sin(am)),
                    (center[0] + r * math.cos(a1), center[1] + r * math.sin(a1))))
    return out


# ---------------------------------------------------------------- stroke ends heavier than Regular
# Roger (2026-12-22): bold keeps Regular's corner size. A round end grows with the stroke, so ExtraBold had about
# twice Regular's rounding and looked childish. Above Regular, every visible end and outer corner is flat with
# corners of radius r (half of Regular's stroke at the same optical size). At Regular and lighter r == w, and the
# points fall exactly on the old half circle, so those weights don't change.
ROUND, HIDDEN, SQUARE, LEVEL, FLAT, MITER, FOLDED = "round", "hidden", "square", "level", "flat", "miter", "folded"
SMOOTH_ENDS = True   # False: the ends of 2026-12-22, with small bumps where strokes meet. The overseas scripts are still drawn and checked with those
TUCK = 0.88          # how far a hidden end reaches, as a share of its half width: never through the stroke it ends in
BURIED = 28          # units: an end this close to another stroke's centre line is hidden inside it
FLAT_FROM = 70       # corners turning more than this get a flat tip (v, A, accents) instead of a pointed one,
LEANING = 0          # letters built of leaning stems: a level stroke meets them in a pointed corner up to this turn
FOLD = False         # True: where a level or upright stroke folds back into a slanting one (了, 乙), it ends where the edge of the slanting stroke passes, without a step
MITER_MAX = 100      # except arrowheads, which stay pointed up to here
LEVEL_DEG = 57       # long straight strokes within this angle of upright are cut level (x, A, V feet)
TRIM_DEG = 65        # flatter ones up to here are cut square, but no taller than a round end (Q tail); so are
                     # exact diagonals (multiply sign, arrows)
TRIM_SHORT = 75      # the same for curves (c, s, e) and short strokes (accents), so gaps stay open
CURVE_TRIM = 0.4     # curves are cut back further, so the openings of c, e, s and g don't narrow
FOLDED_FROM = 4      # degrees that a slanting stroke has to turn back past the cut of the level or upright stroke it meets (Z, N, 4) for a stepless corner
LEVEL_MIN = 160      # units: shorter strokes (accents, commas) are cut square to the stroke


def _unslant(v, tan):
    return _norm((v[0] - tan * v[1], v[1]))


def _is_axis(u):
    return min(abs(u[0]), abs(u[1])) < 0.035             # within 2 degrees of upright or level


def _square_cut(t, tan):
    """Direction an end faces: level for upright strokes, along the slant for level ones, else along the stroke."""
    u = _unslant(t, tan)
    if abs(u[0]) < 0.035:
        return (0.0, math.copysign(1.0, t[1]))
    if abs(u[1]) < 0.035:
        return _norm((math.copysign(1.0, t[0]), -math.copysign(1.0, t[0]) * tan))
    return t


def _outer_turn(t, other, tan):
    """How far the outline turns from the outer edge of a level or upright stroke facing t to its cut end, in a corner with a stroke facing other."""
    m = (-t[1], t[0])
    if m[0] * other[0] + m[1] * other[1] < 0:
        m = (-m[0], -m[1])
    return _angle(m, _square_cut(t, tan))


def _samples(run):
    """Points along a run with their distance from its start."""
    pts = [run[0][1]]
    for g in run:
        k = max(2, int(math.hypot(*_v(g[1], g[-1])) / 12))
        for i in range(1, k + 1):
            f = i / k
            pts.append((g[1][0] + f * (g[2][0] - g[1][0]), g[1][1] + f * (g[2][1] - g[1][1])) if g[0] == "L"
                       else _cubic(g[1:], f))
    d = [0.0]
    for a, b in zip(pts, pts[1:]):
        d.append(d[-1] + math.hypot(*_v(a, b)))
    return pts, d


def _classify(runs, solid, tan):
    """How each run end is drawn: {(run, end): (kind, partner end, option)}, end 0 = start, 1 = finish.
    The option is "cut level" for FLAT; for SQUARE, how far past
    its corners the end may reach (1 = as high as a round end, 0 = not trimmed).
    `runs` are (stroke number, segments); `solid` are closed smooth strokes, which only hide other ends."""
    ends, out = {}, {}
    for i, (_, run) in enumerate(runs):
        t0, t1 = _start_tan(run[0]), _end_tan(run[-1])
        if len(run) == 1 and math.hypot(*_v(run[0][1], run[0][-1])) < 6:
            out[i, 0] = out[i, 1] = (ROUND, None, False)    # a stub between two strokes: hidden in their corner
            continue
        ends[i, 0] = (run[0][1], (-t0[0], -t0[1]), run[0])
        ends[i, 1] = (run[-1][-1], t1, run[-1])
    lines = [(i, *_samples(run)) for i, (_, run) in enumerate(runs)] + [(None, *_samples(r)) for r in solid]
    for e, (p, t, seg) in ends.items():
        if e in out:
            continue
        node = [f for f in ends if math.hypot(*_v(p, ends[f][0])) < 6]
        buried = False
        for i, pts, d in lines:
            touching = [f[1] for f in node if f[0] == i]
            for q, s in zip(pts, d):
                if (0 in touching and s < 3 * BURIED) or (1 in touching and d[-1] - s < 3 * BURIED):
                    continue
                if math.hypot(*_v(p, q)) < BURIED:
                    buried = True
        if buried:
            out.update({f: (ROUND if len(node) > 1 else HIDDEN, None, False) for f in node}); continue
        if len(node) == 1:
            u = _unslant(t, tan)
            lean = math.degrees(math.atan2(abs(u[0]), abs(u[1])))
            size = math.hypot(*_v(seg[1], seg[2])) if seg[0] == "L" else 0
            long = size > LEVEL_MIN
            diagonal = abs(lean - 45) < 0.05
            if long and 2 < lean < LEVEL_DEG and not diagonal and (lean < 44 or size > 1.3 * LEVEL_MIN):
                out[e] = (LEVEL, None, False)
            else:
                out[e] = (SQUARE, None, float(44 <= lean < TRIM_DEG) if long else
                          (CURVE_TRIM if seg[0] == "C" else 1.0) * (2 < lean < TRIM_SHORT))
            continue
        head = len(node) > 2
        if head:                                   # an arrow's shaft ends inside its head's corner
            same = [(f, g) for f in node for g in node if f < g and runs[f[0]][0] == runs[g[0]][0]]
            out.update({f: (ROUND, None, False) for f in node})
            if len(same) != 1:
                continue
            third = ends[next(f for f in node if f not in same[0])][1]
            tips = [ends[f][1] for f in same[0]]
            if len(node) > 3 or sum(third[k] * (tips[0][k] + tips[1][k]) for k in (0, 1)) <= 0:
                continue                                    # Y: the stem carries on from the corner
            node = list(same[0])
        f, g = node
        tf, tg = ends[f][1], ends[g][1]
        turn = 180 - _angle(tf, tg)
        axis = [_is_axis(_unslant(x, tan)) for x in (tf, tg)]
        if turn < SMOOTH_DEG:
            kinds = (ROUND, ROUND)
        elif all(axis):
            kinds = (SQUARE, SQUARE)
        elif turn <= (MITER_MAX if head else (LEANING or 95 * FOLD) if any(axis) else FLAT_FROM) or turn <= FLAT_FROM:
            kinds = (MITER, MITER)
        elif any(axis):                                     # N, z, 1: the upright or level stroke makes the corner
            kinds = tuple(SQUARE if x else ROUND if FOLD else HIDDEN for x in axis)
            if SMOOTH_ENDS and not FOLD:                    # the edge of the slanting stroke runs into the end of the other one, without a step (Roger, 2026-12-28: Z)
                a, b, slanting = (tf, tg, ends[g][2]) if axis[0] else (tg, tf, ends[f][2])
                if slanting[0] == "L" and turn > _outer_turn(a, b, tan) + FOLDED_FROM:         # a curve bends away from it: ß keeps its corner
                    kinds = tuple(FOLDED if x else HIDDEN for x in axis)
        else:
            kinds = (FLAT, FLAT)
        level = False
        if kinds[0] == FLAT:
            b = _unslant((tf[0] + tg[0], tf[1] + tg[1]), tan)
            level = abs(b[0]) < 0.35                        # v, w, A: the tip is cut level
        if FOLD and SQUARE in kinds and ROUND in kinds and not head:
            level = -math.tan(math.radians(_angle(tf, tg)) / 2)                     # below 0: how far the square end reaches, as a share
        out[f], out[g] = (kinds[0], g, level), (kinds[1], f, level)
    return out


def _cap(p, t, w, r, kind, other, option, tan, cut=0.0):
    """Stroke end at p facing t, from the left edge to the right edge.
    Returns (first point, ops, first point is off the plain edge, last point is off the plain edge)."""
    n = (-t[1], t[0])
    heavy = w - r > 1e-6
    flat = heavy or SMOOTH_ENDS                             # the corner formula of bold, at every weight
    neg = (-n[0], -n[1])

    def at(c, v, k):
        return (c[0] + v[0] * k, c[1] + v[1] * k)

    def corner(v, d, rad):
        """Centre and control direction of a corner of radius rad between the edge facing v and the cut facing d."""
        k = 1 + v[0] * d[0] + v[1] * d[1]
        u = ((v[0] + d[0]) / k, (v[1] + d[1]) / k)
        return at(p, u, w - rad), u

    def hidden(v, d):
        """Control point of a quarter turn of radius w that never swells past the circle (it sits inside another stroke)."""
        half = math.sqrt(max(0.0, (1 + v[0] * d[0] + v[1] * d[1]) / 2))
        return at(p, _norm((v[0] + d[0], v[1] + d[1])), w * (1.92 - half))

    def old(v, d):
        """The part of a round end's quarter curve that starts facing v and stops facing d: (start, control, stop).
        Regular's points sit where the flat end's corners will be, so the weights in between have no dents."""
        side = _norm((d[0] - v[0] * (v[0] * d[0] + v[1] * d[1]), d[1] - v[1] * (v[0] * d[0] + v[1] * d[1])))
        want = _angle(v, d)
        lo, hi = 0.0, 1.0
        for _ in range(40):
            k = (lo + hi) / 2
            lo, hi = (k, hi) if math.degrees(math.atan2(2 * k - k * k, 1 - k * k)) < want else (lo, k)
        x, y = 1 - lo * lo, 2 * lo - lo * lo
        return at(p, v, w), at(at(p, v, w), side, w * lo), at(at(p, v, w * x), side, w * y)

    if SMOOTH_ENDS and kind in (ROUND, HIDDEN):             # a true half circle: its edges run on smoothly where they show, and it swells past no other end
        tuck = lambda q: at(q, t, (TUCK - 1) * ((q[0] - p[0]) * t[0] + (q[1] - p[1]) * t[1])) if kind == HIDDEN else q
        return at(p, n, w), [("Q", tuck(c), tuck(q)) for c, q in _semicircle(p, n, w)], False, False
    if kind in (ROUND, HIDDEN):
        if not heavy:
            return at(p, n, w), _cap_slim(p, n, w), False, False
        a, z = hidden(n, t), hidden(neg, t)                 # tip halfway between the controls: slim.py can drop it
        return at(p, n, w), [("Q", a, ((a[0] + z[0]) / 2, (a[1] + z[1]) / 2)), ("Q", z, at(p, neg, w))], False, False
    if kind == LEVEL:                                       # two pieces per corner: one is much sharper than the other
        d = (0.0, math.copysign(1.0, t[1]))
        sides = []
        for v in (n, neg):
            wide = v[0] * d[0] + v[1] * d[1] < 0            # the sharp corner turns more than a quarter: split it at t
            if flat:
                c, u = corner(v, d, r)
                h = t if wide and not SMOOTH_ENDS else _norm(u)     # halfway: both pieces turn as far, so none is so short that whole units bend it
                k1, k2 = 1 + v[0] * h[0] + v[1] * h[1], 1 + d[0] * h[0] + d[1] * h[1]
                sides.append((at(c, v, r), at(c, ((v[0] + h[0]) / k1, (v[1] + h[1]) / k1), r), at(c, h, r),
                              at(c, ((d[0] + h[0]) / k2, (d[1] + h[1]) / k2), r), at(c, d, r)))
            elif wide:
                sides.append((at(p, v, w), at(at(p, v, w), t, w), *old(t, d)))
            else:
                a, q, z = old(v, d)
                a1, z1 = ((a[0] + q[0]) / 2, (a[1] + q[1]) / 2), ((z[0] + q[0]) / 2, (z[1] + q[1]) / 2)
                sides.append((a, a1, ((a1[0] + z1[0]) / 2, (a1[1] + z1[1]) / 2), z1, z))
        x, y = sides
        return x[0], [("Q", x[1], x[2]), ("Q", x[3], x[4]), ("L", y[4]), ("Q", y[3], y[2]), ("Q", y[1], y[0])], True, True
    if kind == SQUARE:
        d = _square_cut(t, tan)
        if cut: a = math.radians(cut); d = (d[0] * math.cos(a) - d[1] * math.sin(a), d[0] * math.sin(a) + d[1] * math.cos(a))
        (c1, u1), (c2, u2) = corner(n, d, r), corner(neg, d, r)
        if option and heavy:                                # no further up or down than the round end reached
            back = (w - r) * (max(0.0, 1 + option) if option < 0 else 1 - option * min(1.0, (1 - abs(t[0])) / abs(t[1])))
            c1, c2 = at(c1, t, -back), at(c2, t, -back)
        ops = [("Q", at(c1, u1, r), at(c1, d, r)), ("L", at(c2, d, r)), ("Q", at(c2, u2, r), at(c2, neg, r))]
        return at(c1, n, r), ops, True, True
    b = _norm((t[0] + other[0], t[1] + other[1]))
    left = _decide(n[0] * b[0] + n[1] * b[1] > 0)           # which edge is on the outside of the corner. Where a stroke turns right back, it could differ between masters
    o = n if left else neg
    i = (-o[0], -o[1])
    if kind == FOLDED:                                      # Z, N, 4: two rounded corners, from the outer edge to the cut and from the cut to the other stroke's edge
        d = _square_cut(t, tan)
        o2 = (-other[1], other[0])
        if o2[0] * b[0] + o2[1] * b[1] < 0:
            o2 = (-o2[0], -o2[1])
        (c1, u1), (c2, u2) = corner(o, d, r), corner(o2, d, r)
        q = [at(c1, o, r), at(c1, u1, r), at(c1, d, r), at(c2, d, r), at(c2, u2, r), at(c2, o2, r), at(p, o2, w), at(p, i, w)]
        if left:
            return q[0], [("Q", q[1], q[2]), ("L", q[3]), ("Q", q[4], q[5]), ("L", q[6]), ("L", q[7])], True, False
        return q[7], [("L", q[6]), ("L", q[5]), ("Q", q[4], q[3]), ("L", q[2]), ("Q", q[1], q[0])], False, True
    if kind == FLAT:
        d = (0.0, math.copysign(1.0, b[1])) if option else b
        c, u = corner(o, d, r)
        a, q, z = (at(c, o, r), at(c, u, r), at(c, d, r)) if flat else old(o, d)
        pts = [a, q, z, at(p, d, w) if flat else z, hidden(i, d), at(p, i, w)]
    else:
        o2 = (-other[1], other[0])                          # the other stroke's outside edge
        if o2[0] * b[0] + o2[1] * b[1] < 0:
            o2 = (-o2[0], -o2[1])
        c, _ = corner(o, o2, r)
        ks = 1 + o[0] * b[0] + o[1] * b[1]
        pts = [at(c, o, r), at(c, ((o[0] + b[0]) / ks, (o[1] + b[1]) / ks), r), at(c, b, r),
               at(c, ((o2[0] + b[0]) / ks, (o2[1] + b[1]) / ks), r), at(c, o2, r), at(p, i, w)]
        if not flat:
            pts = [*old(o, b), *old(o2, b)[1::-1], at(p, i, w)]
    if kind == FLAT:                                        # on off on on off on
        q = pts if left else pts[::-1]
        ops = [("Q", q[1], q[2]), ("L", q[3]), ("Q", q[4], q[5])]
    elif left:                                              # on off on off on on
        q = pts; ops = [("Q", q[1], q[2]), ("Q", q[3], q[4]), ("L", q[5])]
    else:
        q = pts[::-1]; ops = [("L", q[1]), ("Q", q[2], q[3]), ("Q", q[4], q[5])]
    return q[0], ops, left, not left


def _run_ops(run, w, start_cap, end_cap):
    """One contour: left side, end cap, right side, start cap. Caps come from _cap."""
    ns = [_pieces(g) for g in run]
    back = [_rev_seg(g) for g in reversed(run)]

    def side(segs, ns, after, cap):
        first, ops = None, []
        for g, n in zip(segs, ns):
            s0, o, _, _ = _side(g, w, 1, n)
            first = first or s0
            ops += o
        if after[3] and segs[0][0] == "C":                  # from the previous cap's corner to where the curve starts
            ops.insert(0, ("L", first))
        if cap[2]:                                          # on to where the next cap's corner starts
            if segs[-1][0] == "L":
                ops[-1] = ("L", cap[0])
            else:
                ops.append(("L", cap[0]))
        return ops + cap[1]

    ops = side(run, ns, start_cap, end_cap) + side(back, ns[::-1], end_cap, start_cap)
    return [("M", ops[-1][-1])] + ops


def _ring_ops(run, w, sign, ns):
    start, ops = None, []
    for g, n in zip(run, ns):
        s0, o, _, _ = _side(g, w, sign, n)
        if start is None:
            start = s0
        ops += o
    return [("M", start)] + ops


def _stroke_runs(path):
    segs = [g for g in _segments(path) if math.hypot(*_v(g[1], g[-1])) > 1e-6 or g[0] == "C"]
    joined = []                                             # a stub line of a few units just moves the curve's start
    for g in segs:
        if joined and _decide(g[0] == "C" and joined[-1][0] == "L" and math.hypot(*_v(joined[-1][1], joined[-1][2])) < 6
                             and _angle(_end_tan(joined[-1]), _start_tan(g)) < 30):
            g = ("C", joined.pop()[1], *g[2:])
        joined.append(g)
    segs = joined
    closed = False
    it = skia.Path.Iter(path, False)
    while True:
        verb, _ = it.next()
        if verb == skia.Path.kDone_Verb:
            break
        if verb == skia.Path.kClose_Verb:
            closed = True
    runs, cur = [], []
    for g in segs:
        if cur and _decide(_angle(_end_tan(cur[-1]), _start_tan(g)) >= SMOOTH_DEG):
            runs.append(cur); cur = []
        cur.append(g)
    if cur:
        runs.append(cur)
    ring = _decide(bool(closed and len(runs) == 1 and segs and _angle(_end_tan(segs[-1]), _start_tan(segs[0])) < SMOOTH_DEG))
    return runs, ring


def corner(W):
    """How round the ends of a stroke are: a half circle up to Regular's stroke, then halfway between that and the tight corners that bold
    had until 2026-12-30, which looked machine-cut (Roger: "Softer corners")."""
    return W if W <= 72 else min(W, 66 + (0.985 * W - 66) / 2)


def slim_contours(strokes, W, plan=None, regular=None, slant=0.0):
    """Contours of a glyph at stroke width W. `regular` is the same glyph's stroke width at the Regular weight:
    heavier strokes keep its corner size (None: fully round ends). `slant` is the italic angle in degrees."""
    global _PLAN
    _PLAN = plan
    try:
        return _slim(strokes, W, W if regular is None else min(W, regular), math.tan(math.radians(slant)))
    finally:
        _PLAN = None


def _slim(strokes, W, corner, tan):
    from skeleton import Dot, Fill
    w = W / 2
    out = []
    parts = []                                              # (stroke, runs, ring) or a Dot
    pf = []                                                 # width factor of each part (S.wf)
    pc = []                                                 # how far the cut of its last end is turned (S.cut)
    for s in strokes:
        if isinstance(s, (Dot, Fill)):
            parts.append(s); pf.append(1.0); pc.append(0.0)
        else:
            sub = [_stroke_runs(sp) for sp in _split_moves(s.p)]
            parts += sub; pf += [getattr(s, "wf", 1.0)] * len(sub); pc += [0.0] * (len(sub) - 1) + [getattr(s, "cut", 0.0)] * bool(sub)
    flat = [(k, run) for k, x in enumerate(parts) if not isinstance(x, (Dot, Fill)) and not x[1] for run in x[0]]
    fw = [pf[k] for k, x in enumerate(parts) if not isinstance(x, (Dot, Fill)) and not x[1] for run in x[0]]
    cuts = [pc[k] if run is x[0][-1] else 0.0 for k, x in enumerate(parts) if not isinstance(x, (Dot, Fill)) and not x[1] for run in x[0]]
    solid = [x[0][0] for x in parts if not isinstance(x, (Dot, Fill)) and x[1]]
    if _PLAN is None or _PLAN.recording:
        kinds = _decide(_classify(flat, solid, tan))
    else:
        kinds = _decide(None)

    def facing(e):
        run = flat[e[0]][1]
        if e[1]:
            return _end_tan(run[-1])
        t = _start_tan(run[0])
        return (-t[0], -t[1])

    def cap(i, end):
        run = flat[i][1]
        kind, other, option = kinds[i, end]
        return _cap(run[-1][-1] if end else run[0][1], facing((i, end)), w * fw[i], corner / 2 * fw[i], kind,
                    facing(other) if other else None, option, tan, cuts[i] if end else 0.0)

    i = 0
    for x, f in zip(parts, pf):
        if isinstance(x, Dot):
            ops = [("M", (x.x + x.r, x.y))] + _cap_slim((x.x, x.y), (1, 0), x.r) + _cap_slim((x.x, x.y), (-1, 0), x.r)
            tall = getattr(x, "tall", 1)                    # drawn taller, to be squashed again (tools/headline.py)
            if tall != 1: ops = [(o[0], *((a, x.y + (b - x.y) * tall) for a, b in o[1:])) for o in ops]
            out.append(_reverse(ops) if _decide(_area(ops) >= 0) else ops)
            continue
        if isinstance(x, Fill):
            ops, it = [], skia.Path.Iter(x.p, False)
            while True:
                verb, pts = it.next()
                if verb == skia.Path.kDone_Verb:
                    break
                q = [(t.x(), t.y()) for t in pts]
                if verb == skia.Path.kMove_Verb:
                    ops.append(("M", q[0]))
                elif verb == skia.Path.kLine_Verb:
                    ops.append(("L", q[1]))
                elif verb == skia.Path.kQuad_Verb:
                    ops.append(("Q", q[1], q[2]))
            out.append(_reverse(ops) if _decide((_area(ops) >= 0) != x.hole) else ops)
            continue
        runs, ring = x
        if ring:
            ns = [_pieces(g) for g in runs[0]]
            a, b = _ring_ops(runs[0], w * f, 1, ns), _ring_ops(runs[0], w * f, -1, ns)
            outer, inner = (a, b) if _decide(abs(_area(a)) > abs(_area(b))) else (b, a)
            out.append(_reverse(outer) if _decide(_area(outer) >= 0) else outer)
            out.append(_reverse(inner) if _decide(_area(inner) <= 0) else inner)
            continue
        for run in runs:
            c = _run_ops(run, w * f, cap(i, 0), cap(i, 1))
            out.append(_reverse(c) if _decide(_area(c) >= 0) else c)
            i += 1
    return out


def _split_moves(path):
    """One skia path per moveTo (a stroke can hold several sub-paths)."""
    res, cur = [], None
    it = skia.Path.Iter(path, False)
    while True:
        verb, pts = it.next()
        if verb == skia.Path.kDone_Verb:
            break
        if verb == skia.Path.kMove_Verb:
            cur = skia.Path(); res.append(cur); cur.moveTo(pts[0])
        elif verb == skia.Path.kLine_Verb:
            cur.lineTo(pts[1])
        elif verb == skia.Path.kQuad_Verb:
            cur.quadTo(pts[1], pts[2])
        elif verb == skia.Path.kConic_Verb:
            cur.conicTo(pts[1], pts[2], it.conicWeight())
        elif verb == skia.Path.kCubic_Verb:
            cur.cubicTo(pts[1], pts[2], pts[3])
        elif verb == skia.Path.kClose_Verb:
            cur.close()
    return res


def dot(x, y, r):
    ops = [("M", (x + r, y))]
    ops += [("Q", c, p) for c, p in _semicircle((x, y), (1, 0), r)]
    ops += [("Q", c, p) for c, p in _semicircle((x, y), (-1, 0), r)]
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
    for nd in (3, 1, 0):                                    # the joining now and then fails on a many-stroke picture: rounded a little differently it works
        pp = pathops.Path()
        draw(cs, pp.getPen(), nd=nd)
        try:
            return pathops.simplify(pp, clockwise=True)
        except pathops.PathOpsError:
            if not nd: raise


def bounds(cs):
    """Tight bounds of the overlapping contours (no overlap removal needed)."""
    pp = pathops.Path()
    draw(cs, pp.getPen(), nd=3)
    return pp.bounds


PLANS = {}


SMOOTH_JOINT = 12    # degrees: two curves that meet at less than this in the first drawing are one curve in every weight
JOINT_MOVE = 14      # units: a point is moved no further than this to make them so


def _joints(cs):
    """Where two curves run on into each other: per contour the numbers of the operations that end there."""
    out = []
    for c in cs:
        n = len(c); on = []
        for i in range(1, n):
            j = i + 1 if i + 1 < n else 1
            if c[i][0] != "Q" or c[j][0] != "Q" or i + 1 == n and math.dist(c[i][2], c[0][1]) > 2: continue
            a, b = _v(c[i][1], c[i][2]), _v(c[i][2], c[j][1])
            if math.hypot(*a) > 0.5 and math.hypot(*b) > 0.5 and _angle(_norm(a), _norm(b)) < SMOOTH_JOINT: on.append(i)
        out.append(on)
    return out


def _smoothed(cs, joints):
    """The same contours, with the point between two curves on the line between their control points, so that no kink is left where a tight inner edge
    bunches up in bold (issues 338 and 341)."""
    if len(joints) != len(cs): return cs
    out = []
    for c, on in zip(cs, joints):
        c = [tuple(o) for o in c]; n = len(c)
        for i in on:
            j = i + 1 if i + 1 < n else 1
            if i >= n or c[i][0] != "Q" or c[j][0] != "Q": continue
            a, p, b = c[i][1], c[i][2], c[j][1]; d = _v(a, b); size = d[0] ** 2 + d[1] ** 2
            t = 0.5 if size < 1e-6 else min(0.9, max(0.1, ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / size)); q = (a[0] + d[0] * t, a[1] + d[1] * t)
            if math.dist(p, q) > JOINT_MOVE: continue
            c[i] = ("Q", a, q)
            if j == 1: c[0] = ("M", q)
        out.append(c)
    return out


def planned(key, strokes, W, regular=None, slant=0.0):
    """slim_contours with the structure decisions shared by every master drawn under the same key."""
    pl = PLANS.get(key)
    if pl is None:
        pl = PLANS[key] = Plan()
        cs = slim_contours(strokes, W, pl, regular, slant); pl.joints = _joints(cs) if SMOOTH_ENDS else []
        pl.replay()
        return _smoothed(cs, pl.joints)
    return _smoothed(slim_contours(strokes, W, pl.replay(), regular, slant), pl.joints)
