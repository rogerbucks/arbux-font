"""Solid shapes for symbols: silhouettes, and letters cut out of black discs and squares.

A solid shape is worked out once, from the Regular drawing, with real union / subtract / intersect. tools/weights.py then makes its lines
lighter or bolder by moving the edges of that same outline, so all masters match point for point and a cut-out never closes up in bold. In Mono a wide shape is scaled down whole instead of being squeezed.
"""
import json
import math
import os
import pathops
from fontTools.cu2qu import curve_to_quadratic
from fontTools.qu2cu import quadratic_to_curves
import skia
import varstroke as vs
import weights
from skeleton import Dot, Fill, S

MIN_AREA = 60


class Area:
    """A filled region. a + b joins, a - b cuts, a & b keeps the overlap, a ^ b keeps what only one of them covers."""

    def __init__(self, path=None):
        self.p = path if path is not None else pathops.Path()

    def _op(self, o, kind):
        for nudge in (0, 0.31, -0.47, 0.83):                     # the boolean engine can fail on exact coincidences
            try:
                q = o if not nudge else o.map(lambda x, y: (x + nudge, y + nudge * 0.7))
                return Area(pathops.op(self.p, q.p, kind, fix_winding=True))
            except pathops.PathOpsError:
                pass
        raise ValueError("boolean operation failed")

    def __add__(self, o):
        return self._op(o, pathops.PathOp.UNION)

    def __sub__(self, o):
        return self._op(o, pathops.PathOp.DIFFERENCE)

    def __and__(self, o):
        return self._op(o, pathops.PathOp.INTERSECTION)

    def __xor__(self, o):
        return self._op(o, pathops.PathOp.XOR)

    def map(self, fn):
        """The region with every point moved by fn(x, y)."""
        q = pathops.Path(); pen = q.getPen()
        for ops in self.contours():
            pen.moveTo(fn(*ops[0][1]))
            for o in ops[1:]:
                (pen.lineTo if o[0] == "L" else pen.qCurveTo)(*[fn(*t) for t in o[1:]])
            pen.closePath()
        return Area(pathops.simplify(q, clockwise=True))

    def move(self, dx, dy=0):
        return self.map(lambda x, y: (x + dx, y + dy))

    def scale(self, sx, sy=None, cx=0, cy=0):
        sy = sx if sy is None else sy
        return self.map(lambda x, y: (cx + (x - cx) * sx, cy + (y - cy) * sy))

    def rot(self, deg, cx=0, cy=0):
        c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        return self.map(lambda x, y: (cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c))

    def mirror(self, cx=0):
        return self.scale(-1, 1, cx)

    def flip(self, cy=0):
        return self.scale(1, -1, 0, cy)

    @property
    def box(self):
        return self.p.bounds

    def contours(self):
        """Closed contours as lists of ("M"/"L", point) and ("Q", control, point)."""
        out = []
        for verb, pts in self.p:
            if verb == pathops.PathVerb.MOVE:
                out.append([("M", pts[0])])
            elif verb == pathops.PathVerb.LINE:
                out[-1].append(("L", pts[0]))
            elif verb == pathops.PathVerb.QUAD:
                out[-1].append(("Q", *pts))
            elif verb != pathops.PathVerb.CLOSE:
                raise ValueError(verb)
        return out

    def edge(self, w):
        """A line of width w along the outline."""
        a = Area()
        for ops in self.contours():
            s = S(*ops[0][1])
            for o in ops[1:] + [("L", ops[0][1])]:
                if math.dist(s.cur, o[-1]) < 0.5:
                    continue
                if o[0] == "L":
                    s.L(*o[1])
                else:
                    (x0, y0), (cx, cy), (x1, y1) = s.cur, o[1], o[2]
                    s.C(x0 + (cx - x0) * 2 / 3, y0 + (cy - y0) * 2 / 3, x1 + (cx - x1) * 2 / 3, y1 + (cy - y1) * 2 / 3, x1, y1)
            a = a + ink([s], w)
        return a

    def grow(self, d):
        return self + self.edge(2 * d)

    def shrink(self, d):
        return self - self.edge(2 * d)

    def outline(self, w):
        """Only a rim of width w, just inside the edge."""
        return self - self.shrink(w)


def raw(cs):
    """Contours as they are, overlaps kept: for letters that need no cutting."""
    p = pathops.Path(); vs.draw(cs, p.getPen(), nd=2)
    return Area(p)


def _picture(a, k=0.1):
    """Coarse picture of a region (1 unit in 10), to notice when the boolean engine went wrong."""
    s = skia.Surface(int(2000 * k), int(2000 * k)); c = s.getCanvas(); q = skia.Path(); q.setFillType(skia.PathFillType.kWinding)
    for ops in a.contours():
        q.moveTo(*ops[0][1])
        for o in ops[1:]:
            q.lineTo(*o[1]) if o[0] == "L" else q.quadTo(*o[1], *o[2])
        q.close()
    c.translate(600 * k, 600 * k); c.scale(k, k); c.drawPath(q, skia.Paint(AntiAlias=True))
    return s.makeImageSnapshot().toarray()[:, :, 3].astype(int)


def traced(strokes, w):
    """Strokes at width w, round ends, overlaps kept. The light outline of tools/varstroke.py can grow a spike where a
    line bends tighter than its own width: then the full outline is used, with its strokes merged."""
    a = raw(vs.slim_contours(strokes, w)); full = vs.contours(strokes, w)
    wrong = abs(_picture(a, 0.25) - _picture(raw(full), 0.25)) > 100
    return _merged(raw(full)) if wrong.sum() > 2 else a


def _merged(a):
    """The same region without overlaps."""
    want = _picture(a)
    for nudge in (0, 0.013, -0.021, 0.034, 0.055, -0.08):
        q = a.p if not nudge else _nudged(a, nudge)
        try:
            b = Area(pathops.simplify(q, clockwise=True))
        except pathops.PathOpsError:
            continue
        if abs(_picture(b) - want).sum() < 0.03 * want.sum() + 2500:
            return b
    raise ValueError("could not merge the strokes")


def _nudged(a, k):
    p = pathops.Path(); pen = p.getPen(); n = 0
    for ops in a.contours():
        for o in ops:
            f = []
            for x, y in o[1:]:
                n += 1; f.append((x + k * (n * 7 % 11 - 5), y + k * (n * 5 % 13 - 6)))
            (pen.moveTo if o[0] == "M" else pen.lineTo if o[0] == "L" else pen.qCurveTo)(*f)
        pen.closePath()
    return p


def ink(strokes, w):
    """Strokes drawn at width w, round ends, as a region."""
    a = _merged(traced([s for s in strokes if not isinstance(s, Fill)], w))
    for s in strokes:
        if isinstance(s, Fill):
            f = poly([(q.x(), q.y()) for q in s.p.getPoints(s.p.countPoints())][:-1] if s.p.isLastContourClosed() else [])
            a = a - f if s.hole else a + f
    return a


def poly(pts):
    p = pathops.Path(); pen = p.getPen(); pen.moveTo(pts[0])
    for q in pts[1:]:
        pen.lineTo(q)
    pen.closePath()
    return Area(pathops.simplify(p, clockwise=True))


def rect(x0, y0, x1, y1):
    return poly([(x0, y0), (x0, y1), (x1, y1), (x1, y0)])


def disc(cx, cy, r, ry=None):
    ry = r if ry is None else ry
    n = 8; k = 1 / math.cos(math.pi / n)
    at = lambda a, f=1.0: (cx + r * f * math.cos(a), cy + ry * f * math.sin(a))
    p = pathops.Path(); pen = p.getPen(); pen.moveTo(at(0))
    for i in range(n):
        pen.qCurveTo(at(2 * math.pi * (i + 0.5) / n, k), at(2 * math.pi * (i + 1) / n))
    pen.closePath()
    return Area(pathops.simplify(p, clockwise=True))


def ringed(cx, cy, r, w):
    """A circle line of width w centred on radius r."""
    return disc(cx, cy, r + w / 2) - disc(cx, cy, r - w / 2)


def soft(pts, r):
    """A polygon with corners rounded to about radius r, same outer size."""
    a = poly(pts).shrink(r)
    return a.grow(r)


def pill(x0, y0, x1, y1, w):
    return ink([S(x0, y0).L(x1, y1)], w)


def blob(pts, close=True):
    """Smooth closed region through the points (Catmull-Rom)."""
    n = len(pts); s = S(*pts[0])
    for i in range(n):
        a, b, c, d = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        s.C(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, *c)
    return inside(s)


def inside(s):
    """The region inside a stroke path: its outline as straight and quadratic pieces."""
    p = pathops.Path(); pen = p.getPen(); first = True
    for g in vs._segments(s.p):
        if first:
            pen.moveTo(g[1]); first = False
        if g[0] == "L":
            pen.lineTo(g[2])
        else:
            c = g[1:]; n = 4
            for i in range(n):
                t0, t1 = i / n, (i + 1) / n
                a, b = vs._cubic(c, t0), vs._cubic(c, t1)
                pen.qCurveTo(vs._isect(a, vs._ctan(c, t0), b, vs._ctan(c, t1)), b)
    pen.closePath()
    return Area(pathops.simplify(p, clockwise=True))


class Cut(Fill):
    """One contour of a solid shape: lines and quadratics, used as it is."""

    def __init__(self, ops, hole, letter=False):
        """letter: spaced like a letter, afresh in every weight."""
        S.__init__(self, *ops[0][1]); self.letter = letter
        for o in ops[1:]:
            (self.p.lineTo if o[0] == "L" else self.p.quadTo)(*[c for q in o[1:] for c in q])
        self.p.close()
        self.hole = hole


def _clean(ops):
    """Whole units, without the tiny steps that boolean operations leave behind."""
    r = lambda q: (round(q[0]), round(q[1]))
    out = [("M", r(ops[0][1]))]
    for o in ops[1:]:
        o = (o[0], *[r(q) for q in o[1:]])
        if math.dist(out[-1][-1], o[-1]) >= 2:
            out.append(o)
        elif len(out) > 1:
            out[-1] = out[-1][:-1] + (o[-1],)
    if len(out) > 2 and math.dist(out[-1][-1], out[0][1]) < 2:
        out[-1] = out[-1][:-1] + (out[0][1],)
    return out


def _refit(ops, tol=1.5):
    """The same outline with fewer curve pieces: smooth runs are drawn again within tol units."""
    start = ops[0][1]; out = [ops[0]]; run = []; at = start

    def flush():
        if not run:
            return
        new = []
        for c in quadratic_to_curves(run, tol / 2):
            c = [complex(*q) for q in c]
            if len(c) == 4:
                c = curve_to_quadratic([(q.real, q.imag) for q in c], tol / 2)
                c = [complex(round(q[0]), round(q[1])) if 0 < i < len(c) - 1 else complex(*q) for i, q in enumerate(c)]
            for i in range(1, len(c) - 1):
                e = c[-1] if i == len(c) - 2 else (c[i] + c[i + 1]) / 2        # a joint its neighbours imply is not stored
                new.append(("Q", (c[i].real, c[i].imag), (e.real, e.imag)))
        out.extend(new if len(new) < len(run) or len(new) == 1 else [("Q", *q[1:]) for q in run])
        run.clear()

    for o in ops[1:]:
        if o[0] == "L":
            flush(); out.append(o)
        else:
            run.append((at, o[1], o[2]))
        at = o[-1]
    flush()
    return out


_CACHE = {}
WEIGHTS = (200, 400, 800)                # the weights that are drawn; those between are in between
# How thick the lines are in each of them, against the drawing. LINES: as the text does. PACKED: tiles, cards and chess pieces, whose many
# lines stand close together and look darker than text (Roger, 2026-12-30: "The current weight is quite large")
# CUT: white lines in a dark shape, where a white line looks bolder than a black one.
# GRID_LINES: with the box-drawing lines, which stop at 110.
GRID_LINES = (0.67, 1.0, 1.53)
PEN = 72                                 # a dark shape without lines changes as if this pen drew its edge (Roger, 2026-12-30: "a thinner/bolder pen")
LINES, PACKED, CUT, SAME = (0.67, 1.0, 1.6), (0.62, 0.80, 1.5), (0.72, 1.0, 1.45), (1.0, 1.0, 1.0)


def reference():
    import build_var as bv
    import glyphs as g
    return g.P(**dict(bv.AIRYK, **bv.weight_params(72), W=72))


def _finished(a):
    """The contours of a region as [(operations, hole)]."""
    cs = [_refit(c) for c in (_clean(o) for o in a.contours()) if len(c) > 2 and abs(vs._area(c)) > MIN_AREA]
    ink_ = max((vs._area(c) for c in cs), key=abs) > 0        # the largest contour is ink: the ones that turn its way are too
    return [(c, (vs._area(c) > 0) != ink_) for c in cs], ink_


def _weighed(fn, look, **how):
    """The shape in each weight of WEIGHTS: the same points, moved (tools/weights.py)."""
    cs, ink_ = _finished(fn(reference()))
    if look == SAME:
        return [cs] * len(WEIGHTS)
    pen = how.pop("pen", 0 if how.get("frame") or how.get("cut") or how.get("fit") is False else PEN); o = weights.Outline(cs, not ink_, how.pop("frame", False), how.pop("cut", False), pen); whole = how.pop("whole", None)
    if whole:
        a, x, y = whole; wcs, wink = _finished(a()); w = weights.Outline(wcs, not wink, pen=pen)
        how["move"] = lambda k: o.like(w, w.unfolded(w.moves(k)), x, y)
    keep = lambda c: c
    if how.get("within"):                        # a cell picture stays in its cell, or as far out of it as it was drawn
        a, b = o.box(), how["within"]; lo, hi = [min(a[i], b[i] - 4) for i in (0, 1)], [max(a[i + 2], b[i + 2] + 4) for i in (0, 1)]
        keep = lambda c: [(op[0], *[tuple(min(max(q[i], lo[i]), hi[i]) for i in (0, 1)) for q in op[1:]]) for op in c]
    out = [cs if k == 1 else [(_open_end(keep(c), b), h) for c, (b, h) in zip(o.drawn(k, **how), cs)] for k in look]
    if pen and how.get("fit", True) and look[1] == 1:       # a plain dark shape, such as a heart, brought back to its size: nothing worth a second drawing
        ink = [abs(sum(vs._area(c) for c, _ in l)) for l in out]
        if all(abs(i / ink[1] - 1) < 0.07 for i in ink):
            return [cs] * len(WEIGHTS)
    return out


def _open_end(c, base):
    """c with every line of the drawing at least a few units long: a font file drops one of two points that fall together,
    and then the weights no longer match. The last point stays off the first one for the same reason."""
    if len(c) > len(base):                       # the line back to the start, which every outline has unsaid
        c = c[:-1]
    c = list(c)

    def apart(p, q, bp, bq):
        """q, moved away from p the way it lies in the drawing."""
        d = math.dist(bp, bq)
        least = 4 if d >= 5 else 2.6
        return q if d < 1 or math.dist(p, q) >= least else (p[0] + 1.1 * least * (bq[0] - bp[0]) / d, p[1] + 1.1 * least * (bq[1] - bp[1]) / d)

    for i in range(1, len(c)):
        if c[i][0] == "L":
            c[i] = ("L", apart(c[i - 1][-1], c[i][1], base[i - 1][-1], base[i][1]))
    c[-1] = (*c[-1][:-1], apart(c[0][1], c[-1][-1], base[0][1], base[-1][-1]))
    return c


def _redrawn(fn):
    """fn(R, weight) draws the shape itself in each weight, with the same points every time (letters made of strokes)."""
    out = []
    for w in WEIGHTS:
        cs = list(fn(reference(), w).contours()); ink_ = max((vs._area(c) for c in cs), key=abs) > 0
        out.append([(c, (vs._area(c) > 0) != ink_) for c in cs])
    shape = [[[o[0] for o in c] for c, _ in cs] for cs in out]
    if not shape[0] == shape[1] == shape[2]:
        raise ValueError("a letter has other points in another weight")
    return out


def _mixed(one, other, f):
    """Between two weights of a shape, which have the same points. f: how far on the way to the other."""
    mix = lambda p, q: (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
    return [([(o[0], *[mix(p, q) for p, q in zip(o[1:], r[1:])]) for o, r in zip(a, b)], h) for (a, h), (b, _) in zip(one, other)]


def _share(key, mono):
    """The share of the extra weight that a shape gets in ExtraBold, so that its gaps stay open: measured by tools/fit_solid.py."""
    if not CAPS:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "solid_caps.json")
        for font, rows in (json.load(open(path)) if os.path.exists(path) else {"sans": {}}).items():
            CAPS[font] = {k: float(share) for share, keys in rows.items() for k in keys}
    return CAPS.get("mono" if mono else "sans", {}).get(str(key), 1)


CAPS, WHOLE = {}, {}                     # what tools/fit_solid.py wrote; the picture that a cell is a part of


def _between(looks, wght):
    """The outline at a weight."""
    wght = min(max(wght, WEIGHTS[0]), WEIGHTS[-1])
    if wght in WEIGHTS:
        return looks[WEIGHTS.index(wght)]
    i = 0 if wght < WEIGHTS[1] else 1
    return _mixed(looks[i], looks[i + 1], (wght - WEIGHTS[i]) / (WEIGHTS[i + 1] - WEIGHTS[i]))


def frozen(key, fn, cy=None, squeeze=False, look=LINES, redraw=False, **how):
    """Glyph function for a solid shape. fn(R) returns an Area drawn with the Regular settings R.
    squeeze: in Mono, narrow a wide shape instead of scaling it down (letters).
    look: how thick its lines are in each weight. how: fit, still, frame and cut, see weights.Outline.
    redraw: fn(R, weight) draws every weight itself, and the shape takes the spacing of a letter, unless redraw is "cell"."""
    if how.get("whole"):
        WHOLE[key] = how["whole"][0]

    def draw(P):
        if key not in _CACHE:
            _CACHE[key] = _redrawn(fn) if redraw else _weighed(fn, look, **how)
        room = getattr(P, "mono_room", None); wght = getattr(P, "wght", 400)
        if wght > 400:
            wght = 400 + (wght - 400) * _share(key, bool(room))
        cs = _between(_CACHE[key], wght)
        if room:
            pts = [q for c, _ in cs for o in c for q in o[1:]]
            x0, x1 = min(q[0] for q in pts), max(q[0] for q in pts)
            f = min(1.0, room / (x1 - x0))
            if f < 1 and squeeze:
                cs = [([(o[0], *[((q[0] - x0) * f, q[1]) for q in o[1:]]) for o in c], h) for c, h in cs]
            elif f < 1:
                y = P.cap / 2 if cy is None else cy
                m = lambda q: ((q[0] - x0) * f, y + (q[1] - y) * f)
                cs = [([(o[0], *[m(q) for q in o[1:]]) for o in c], h) for c, h in cs]
        return [Cut(c, h, redraw is True) for c, h in cs]
    return draw
