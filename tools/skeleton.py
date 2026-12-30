"""Arbux skeleton engine.

Every glyph is drawn as centre-line strokes (lines + cubic curves) which are
expanded with round caps and joins. This gives the rounded, warm look and
keeps the design fully original and parametric: one set of skeletons, many
parameter sets (directions, weights).
"""
import math
import skia
import pathops
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.cu2qu import curve_to_quadratic


class S:
    """A single centre-line stroke (open path)."""

    def __init__(self, x, y):
        self.p = skia.Path()
        self.p.moveTo(x, y)
        self.cur = (x, y)
        self.wf = 1.0          # stroke width factor (1 = the glyph's stroke; accents can be lighter in bold)
        self.cut = 0.0         # degrees that the last end's cut is turned from square, anticlockwise (e: its end faces up)
        self.flush = 0         # a thinner level stroke whose underside (-1) or top (1) runs on into the end of a thicker upright one (e: its bar)

    def L(self, x, y):
        self.p.lineTo(x, y)
        self.cur = (x, y)
        return self

    def C(self, x1, y1, x2, y2, x, y):
        self.p.cubicTo(x1, y1, x2, y2, x, y)
        self.cur = (x, y)
        return self

    def turn(self, x1, y1, x, y, k=0.6):
        """Smooth turn to (x, y): it leaves towards the corner (x1, y1) and arrives coming from it."""
        x0, y0 = self.cur
        return self.C(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, x + (x1 - x) * k, y + (y1 - y) * k, x, y)

    def arc(self, cx, cy, rx, ry, t0, t1, n=2.0, join=True, k=None):
        """Superellipse arc from angle t0 to t1 (degrees, CCW positive), in k pieces. Give k where the angles change with
        the weight, or the masters could get different numbers of pieces."""
        pts = sarc_beziers(cx, cy, rx, ry, t0, t1, n, k)
        if join:
            self.L(*pts[0][0])
        for (p0, p1, p2, p3) in pts:
            self.C(*p1, *p2, *p3)
        return self


class Fill(S):
    """A solid polygon with exact, sharp corners (box drawing, blocks): its outline is the shape itself, so the
    stroke width does not change it. hole=True cuts it out of the shapes around it."""

    def __init__(self, pts, hole=False):
        super().__init__(*pts[0])
        for q in pts[1:]:
            self.L(*q)
        self.p.close()
        self.hole = hole


def _se(cx, cy, rx, ry, t, n):
    c, s = math.cos(t), math.sin(t)
    e = 2.0 / n
    x = cx + rx * math.copysign(abs(c) ** e, c)
    y = cy + ry * math.copysign(abs(s) ** e, s)
    return x, y


def sarc_beziers(cx, cy, rx, ry, t0, t1, n=2.0, k=None):
    """Approximate a superellipse arc with cubic Beziers (Hermite fit)."""
    a0, a1 = math.radians(t0), math.radians(t1)
    span = a1 - a0
    k = k or max(2, int(math.ceil(abs(span) / math.radians(22.5))))
    ts = [a0 + span * i / k for i in range(k + 1)]
    out = []
    h = 1e-4
    for i in range(k):
        ta, tb = ts[i], ts[i + 1]
        dt = tb - ta
        pa, pb = _se(cx, cy, rx, ry, ta, n), _se(cx, cy, rx, ry, tb, n)

        def d(t):
            p1 = _se(cx, cy, rx, ry, t - h, n)
            p2 = _se(cx, cy, rx, ry, t + h, n)
            return ((p2[0] - p1[0]) / (2 * h), (p2[1] - p1[1]) / (2 * h))

        da, db = d(ta), d(tb)
        # Past n = 2 the curve's speed is infinite where it crosses an axis, so the plain Hermite handle there
        # reaches beyond the next point and puts a kink in the outline (the dents in 0's top and bottom).
        # Cap each handle at 0.4 of the chord; ordinary arcs (about a third) are untouched.
        lim = 0.4 * math.dist(pa, pb)
        fa = min(1.0, lim / max(1e-9, math.hypot(*da) * abs(dt) / 3))
        fb = min(1.0, lim / max(1e-9, math.hypot(*db) * abs(dt) / 3))
        out.append((pa,
                    (pa[0] + da[0] * dt / 3 * fa, pa[1] + da[1] * dt / 3 * fa),
                    (pb[0] - db[0] * dt / 3 * fb, pb[1] - db[1] * dt / 3 * fb),
                    pb))
    return out


def fit_curve(fn, t0, t1, k):
    """Fit cubic Beziers to any parametric curve fn(t) -> (x, y)."""
    h = 1e-5
    ts = [t0 + (t1 - t0) * i / k for i in range(k + 1)]
    out = []
    for i in range(k):
        ta, tb = ts[i], ts[i + 1]
        dt = tb - ta
        pa, pb = fn(ta), fn(tb)
        da = [(a - b) / (2 * h) for a, b in zip(fn(ta + h), fn(ta - h))]
        db = [(a - b) / (2 * h) for a, b in zip(fn(tb + h), fn(tb - h))]
        out.append((pa, (pa[0] + da[0] * dt / 3, pa[1] + da[1] * dt / 3),
                    (pb[0] - db[0] * dt / 3, pb[1] - db[1] * dt / 3), pb))
    return out


def ring(cx, cy, rx, ry, n=2.0):
    s = S(*_se(cx, cy, rx, ry, 0, n))
    s.arc(cx, cy, rx, ry, 0, 360, n, join=False)
    s.p.close()
    return s


class Dot:
    def __init__(self, x, y, r):
        self.x, self.y, self.r = x, y, r


def stroke_to_path(strokes, width):
    """Expand strokes into a single filled skia path (overlaps unioned later)."""
    paint = skia.Paint(StrokeWidth=width, Style=skia.Paint.kStroke_Style,
                       StrokeCap=skia.Paint.kRound_Cap,
                       StrokeJoin=skia.Paint.kRound_Join, AntiAlias=True)
    paths = []
    for s in strokes:
        if isinstance(s, Dot):
            p = skia.Path()
            p.addCircle(s.x, s.y, s.r)
            paths.append(p)
            continue
        if isinstance(s, Fill):
            paths.append(s.p)
            continue
        f = skia.Path()
        paint.getFillPath(s.p, f, None, 0.15)
        paths.append(f)
    return paths


def _skia_into_pathops(sp, pp):
    pen = pp.getPen()
    it = skia.Path.Iter(sp, False)
    while True:
        verb, pts = it.next()
        if verb == skia.Path.kDone_Verb:
            break
        if verb == skia.Path.kMove_Verb:
            pen.moveTo((pts[0].x(), pts[0].y()))
        elif verb == skia.Path.kLine_Verb:
            pen.lineTo((pts[1].x(), pts[1].y()))
        elif verb == skia.Path.kQuad_Verb:
            pen.qCurveTo((pts[1].x(), pts[1].y()), (pts[2].x(), pts[2].y()))
        elif verb == skia.Path.kConic_Verb:
            w = it.conicWeight()
            quads = skia.Path.ConvertConicToQuads(pts[0], pts[1], pts[2], w, 2)
            for j in range(1, len(quads), 2):
                pen.qCurveTo((quads[j].x(), quads[j].y()),
                             (quads[j + 1].x(), quads[j + 1].y()))
        elif verb == skia.Path.kCubic_Verb:
            pen.curveTo(*[(q.x(), q.y()) for q in pts[1:4]])
        elif verb == skia.Path.kClose_Verb:
            pen.closePath()
    # pathops pen needs explicit end for open contours; stroked paths are closed


def outline(strokes, width):
    """Return a pathops.Path with overlaps removed, TrueType winding."""
    acc = pathops.Path()
    for st, sp in zip(strokes, stroke_to_path(strokes, width)):
        pp = pathops.Path()
        _skia_into_pathops(sp, pp)
        cut = pathops.PathOp.DIFFERENCE if getattr(st, "hole", False) else pathops.PathOp.UNION
        acc = pathops.op(acc, pp, cut, fix_winding=True)
    acc = pathops.simplify(acc, clockwise=True)
    return acc


class _QuadPen:
    """Forward to a TT pen, converting cubics to quadratics and rounding."""

    def __init__(self, pen):
        self.pen = pen
        self.cur = None

    def _r(self, p):
        return None if p is None else (round(p[0]), round(p[1]))

    def moveTo(self, p):
        self.cur = p
        self.pen.moveTo(self._r(p))

    def lineTo(self, p):
        self.cur = p
        self.pen.lineTo(self._r(p))

    def qCurveTo(self, *pts):
        self.cur = pts[-1]
        self.pen.qCurveTo(*[self._r(p) for p in pts])

    def curveTo(self, *pts):
        q = curve_to_quadratic([self.cur] + list(pts), 1.0)
        self.cur = pts[-1]
        self.pen.qCurveTo(*[self._r(p) for p in q[1:]])

    def closePath(self):
        self.pen.closePath()

    def endPath(self):
        self.pen.endPath()


def to_ttglyph(pp, dx=0):
    tp = TTGlyphPen(None)
    qp = _QuadPen(tp)
    if dx:
        from fontTools.pens.transformPen import TransformPen
        pp.draw(TransformPen(qp, (1, 0, 0, 1, dx, 0)))
    else:
        pp.draw(qp)
    return tp.glyph()
