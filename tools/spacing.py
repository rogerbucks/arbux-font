"""Optical (perceived) sidebearings.

Measures the white space a glyph's profile leaves against a vertical line, inside the
zone the eye reads (x-height for lowercase, cap height for capitals and figures).
Very deep openings are capped, because the eye does not count the inside of a c or
the space above an l's tail as part of the gap. The sidebearing is then set so every
glyph shows the same amount of white space as a straight-sided reference (n or H).
This is the same idea as the area method used by type designers, done automatically.
"""
import numpy as np
import skia
from fontTools.pens.basePen import BasePen

SCALE = 0.5   # raster units per font unit


class _SkiaPen(BasePen):
    def __init__(self):
        super().__init__(None)
        self.p = skia.Path()

    def _moveTo(self, pt): self.p.moveTo(*pt)
    def _lineTo(self, pt): self.p.lineTo(*pt)
    def _curveToOne(self, a, b, c): self.p.cubicTo(*a, *b, *c)
    def _qCurveToOne(self, a, b): self.p.quadTo(*a, *b)
    def _closePath(self): self.p.close()


def profile(pp, y0, y1):
    """Leftmost and rightmost ink x for each raster row between y0 and y1 (None if empty)."""
    pen = _SkiaPen()
    pp.draw(pen)
    xmin, ymin, xmax, ymax = pp.bounds
    w = int((xmax - xmin) * SCALE) + 4
    h = int((y1 - y0) * SCALE) + 1
    surf = skia.Surface(w, h)
    c = surf.getCanvas()
    c.clear(skia.ColorTRANSPARENT)
    c.translate(2 - xmin * SCALE, (y1) * SCALE)
    c.scale(SCALE, -SCALE)
    c.drawPath(pen.p, skia.Paint(Color=skia.ColorBLACK, AntiAlias=False))
    a = surf.makeImageSnapshot().toarray()[:, :, 3] > 127
    left, right = [], []
    for row in a:
        idx = np.nonzero(row)[0]
        if len(idx):
            left.append((idx[0] - 2) / SCALE + xmin)
            right.append((idx[-1] - 2) / SCALE + xmin)
        else:
            left.append(None)
            right.append(None)
    return left, right


def side_area(xs, edge, depth, sign):
    """White area (font units^2 / row height) between the profile and the glyph edge."""
    tot, n = 0.0, len(xs)
    for x in xs:
        d = depth if x is None else min(depth, abs(x - edge))
        tot += d
    return tot / n   # average gap per row, in font units


def optical_sidebearings(pp, zone, ref_sb, depth):
    y0, y1 = zone
    left, right = profile(pp, y0, y1)
    xmin, _, xmax, _ = pp.bounds
    la = side_area(left, xmin, depth, 1)
    ra = side_area(right, xmax, depth, -1)
    return ref_sb - la, ref_sb - ra


def _prof_arrays(pp, dx, y0, y1):
    left, right = profile(pp, y0, y1)
    L = np.array([np.inf if v is None else v + dx for v in left])
    R = np.array([-np.inf if v is None else v + dx for v in right])
    return L, R


def auto_kern(shapes, p, names, factor=0.7, minimum=20):
    """Optical kerning: make each pair's perceived gap match the n-n / H-H gap.

    shapes: name -> (pathops path, dx, advance). Returns {(left, right): value}.
    """
    lo, hi = p.desc, p.asc
    prof = {n: _prof_arrays(shapes[n][0], shapes[n][1], lo, hi) for n in names}
    nrows = len(next(iter(prof.values()))[0])
    ys = np.linspace(hi, lo, nrows)            # row 0 is the top
    zx = (ys >= 0) & (ys <= p.xh)
    zc = (ys >= 0) & (ys <= p.cap)

    def interaction(a, b, zone, depth):
        """Extra white space the pair shows beyond what per-glyph spacing already accounted for."""
        La, Ra = prof[a]; Lb, Rb = prof[b]
        ra = shapes[a][2] - Ra[zone]; lb = Lb[zone]
        rsb = float(np.min(shapes[a][2] - Ra)); lsb = float(np.min(Lb))
        ra = np.where(np.isfinite(ra), ra, rsb + 4 * depth)
        lb = np.where(np.isfinite(lb), lb, lsb + 4 * depth)
        indiv = np.minimum(ra - rsb, depth) + np.minimum(lb - lsb, depth) + rsb + lsb
        comb = np.minimum(ra + lb, rsb + lsb + 2 * depth)
        return float(np.mean(comb - indiv))

    dx_, dc_ = 0.16 * p.xh, 0.16 * p.cap
    kerns = {}
    for a in names:
        for b in names:
            low = (len(a) == 1 and a.islower()) or (len(b) == 1 and b.islower())
            zone, depth = (zx, dx_) if low else (zc, dc_)
            k = -interaction(a, b, zone, depth) * factor
            k = max(k, -p.sb * 2.4)
            if k >= -minimum:
                continue
            # never let shapes come closer than a third of a sidebearing
            La, Ra = prof[a]; Lb, Rb = prof[b]
            d = (shapes[a][2] - Ra) + Lb
            k = max(k, p.sb * 0.33 - float(np.min(d)))
            if k < -minimum:
                kerns[(a, b)] = int(round(k / 2) * 2)
    # Small marks (. , ' ") only sit in one band of the line. The area measure above under-reads
    # them (e.g. "T." or "\"A" stayed loose), so kern them by the nearest ink *within their band*,
    # matched to how close they sit to a plain straight-sided letter.
    for a in names:
        for b in names:
            if (a in MARKS) == (b in MARKS):
                continue
            mark, other = (b, a) if b in MARKS else (a, b)
            band = np.isfinite(prof[mark][0])
            ref = "H" if (len(other) == 1 and other.isupper()) or other in FIGS_ else "n"
            def gap(x, y, rows):
                return float(np.min((shapes[x][2] - prof[x][1][rows]) + prof[y][0][rows]))
            target = gap(ref, mark, band) if mark == b else gap(mark, ref, band)
            have = gap(a, b, band)
            if not np.isfinite(have):
                continue
            # tuck only part of the way into open space, and never more than ~1.2 sidebearings
            k = max((target - have) * 0.6, -p.sb * 1.2)
            La, Ra = prof[a]; Lb, Rb = prof[b]
            k = max(k, p.sb * 0.33 - float(np.min((shapes[a][2] - Ra) + Lb)), -p.sb * 2.4)
            if k < -minimum:
                kerns[(a, b)] = int(round(k / 2) * 2)
            else:
                kerns.pop((a, b), None)
    return kerns


MARKS = {"period", "comma", "quotesingle", "quotedbl", "quoteright"}
FIGS_ = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}
