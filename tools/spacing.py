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


def figure_room(gaps, plain):
    """The white between two figures, row by row, as one number. plain: what two n's have between them."""
    return 1 / float(np.mean(1 / np.clip(gaps, 10, 1.6 * plain)))


def auto_kern(shapes, p, names, factor=0.7, minimum=20, small=None, script=None):
    """Optical kerning: make each pair's perceived gap match the n-n / H-H gap.

    shapes: name -> (pathops path, dx, advance). Returns {(left, right): value}.
    small: names of small letters whose name doesn't say so (alpha, uni0434). script: name -> "grek" or "cyrl";
    letters of two scripts are not kerned with each other, because they don't meet in words.
    """
    small = set(small or ()); script = script or {}
    is_low = lambda g: (len(g) == 1 and g.islower()) or g in small
    apart = lambda a, b: script.get(a, "latn") != script.get(b, "latn") and a not in MARKS and b not in MARKS \
        and (a in script or len(a) == 1) and (b in script or len(b) == 1)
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

    def nearest(a, b, zone):
        """How much further apart the pair's closest points are than each glyph's own closest point.

        Per-glyph optical spacing already balances each letter's open area against a straight
        neighbour, so a straight or one-sided pair (ll, rn, Hn) needs no kern. Kerning is only for
        pairs whose closest points sit at different heights (To, Wa, LT), where a gap opens up.
        """
        La, Ra = prof[a]; Lb, Rb = prof[b]
        ra = shapes[a][2] - Ra[zone]; lb = Lb[zone]
        both = np.isfinite(ra) & np.isfinite(lb)
        if not both.any():
            return 0.0
        rsb = float(np.min(ra[np.isfinite(ra)])); lsb = float(np.min(lb[np.isfinite(lb)]))
        return float(np.min(ra[both] + lb[both])) - (rsb + lsb)

    def straight(g, side, zone, depth):
        """True if the glyph's facing side is mostly a vertical stem (l, n, H, r's left, b's left)."""
        L, R = prof[g]
        x = (shapes[g][2] - R[zone]) if side == 1 else L[zone]
        x = x[np.isfinite(x)]
        if len(x) == 0:
            return False
        return float(np.mean(x <= np.min(x) + 0.08 * depth)) >= 0.6

    # The room between two small letters: the mean gap over the x-height, with deep openings counted up to a little more than two
    # uprights stand apart. The spacing of e already allows for its opening. Kerning it for the same opening again made ee and ed
    # tighter than no and oo (Roger, 2026-12-29), so no kern goes below what n and o have.
    room = None
    if "n" in prof and "o" in prof:
        gap = lambda a, b: (shapes[a][2] - prof[a][1][zx]) + prof[b][0][zx]; most = 1.1 * float(np.median(gap("n", "n")))
        room = lambda a, b: float(np.mean(np.minimum(gap(a, b), most))); plain = (room("n", "n") + room("o", "o")) / 2

    dx_, dc_ = 0.16 * p.xh, 0.16 * p.cap
    kerns = {}
    for a in names:
        for b in names:
            if apart(a, b):
                continue
            low = is_low(a) or is_low(b)
            zone, depth = (zx, dx_) if low else (zc, dc_)
            own = lambda g: (zx, dx_) if is_low(g) else (zc, dc_)
            if straight(a, 1, *own(a)) or straight(b, 0, *own(b)):
                continue     # optical spacing already balanced this pair against a straight side
            k = -nearest(a, b, zone) * factor if NEAREST else -interaction(a, b, zone, depth) * factor
            k = max(k, -p.sb * 2.4)
            if k >= -minimum:
                continue
            # never let shapes come closer than a third of a sidebearing
            La, Ra = prof[a]; Lb, Rb = prof[b]
            d = (shapes[a][2] - Ra) + Lb
            k = max(k, p.sb * 0.33 - float(np.min(d)))
            if room and is_low(a) and is_low(b): k = max(k, min(0, plain - room(a, b)))          # never tighter than plain letters stand
            if k < -minimum:
                kerns[(a, b)] = int(round(k / 2) * 2)
    # Two figures: every pair gets the same room, both ways, because years and prices put any figure next to any other (Roger,
    # 2026-12-29: "2012 looks ... odd"). Near points count more than far ones, and deep openings count up to a limit.
    figs = [n for n in names if n in FIGS_]
    if len(figs) == 10 and "n" in prof:
        nn = float(np.median((shapes["n"][2] - prof["n"][1][zx]) + prof["n"][0][zx])); between = lambda a, b: (shapes[a][2] - prof[a][1][zc]) + prof[b][0][zc]
        white = lambda a, b, k=0: figure_room(between(a, b) + k, nn); even = float(np.mean([white(a, b) for a in figs for b in figs])); near = lambda a, b: float(np.min(between(a, b)))
        for a in figs:
            for b in figs:
                k = 0.7 * min(range(-60, 61, 2), key=lambda k: abs(white(a, b, k) - even))
                k = max(min(max(k, -36), 36), min(0, 0.55 * near("zero", "zero") - near(a, b))); kerns.pop((a, b), None)
                if abs(k) >= 6: kerns[(a, b)] = int(round(k / 2) * 2)
    # Small marks (. , ' ") only sit in one band of the line. The area measure above under-reads
    # them (e.g. "T." or "\"A" stayed loose), so kern them by the nearest ink *within their band*,
    # matched to how close they sit to a plain straight-sided letter.
    for a in names:
        for b in names:
            if (a in MARKS) == (b in MARKS):
                continue
            mark, other = (b, a) if b in MARKS else (a, b)
            # a dash or guillemet is spaced against the whole small-letter zone, or it would slide into the mouth of c or e
            band = zx if mark in DASHES else np.isfinite(prof[mark][0])
            ref = "n" if is_low(other) else "H" if (len(other) == 1 and other.isupper()) or other in FIGS_ or other in script else "n"
            def gap(x, y, rows):
                if mark in DASHES:      # nearest ink of each over the zone, wherever it is
                    return float(np.min(shapes[x][2] - prof[x][1][rows]) + np.min(prof[y][0][rows]))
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
    import kern_review
    return kern_review.apply(kerns, p.sb, p.W)


NEAREST = False
MARKS = {"period", "comma", "quotesingle", "quotedbl", "quoteright",
         "quoteleft", "quotedblleft", "quotedblright", "hyphen", "endash", "emdash", "guillemotleft", "guillemotright"}   # 2026-12-28: quotes and dashes had no kerning
DASHES = {"hyphen", "endash", "emdash", "guillemotleft", "guillemotright"}
FIGS_ = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}
