"""Optical (perceived) sidebearings.

Measures the white space a glyph's profile leaves against a vertical line, inside the
zone the eye reads (x-height for lowercase, cap height for capitals and figures).
Very deep openings are capped, because the eye does not count the inside of a c or
the space above an l's tail as part of the gap. The sidebearing is then set so every
glyph shows the same amount of white space as a straight-sided reference (n or H).
This is the same idea as the area method used by type designers, done automatically.
"""
import math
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
        white_ = lambda a, b: (shapes[a][2] - prof[a][1][zx]) + prof[b][0][zx]; most = 1.1 * float(np.median(white_("n", "n")))
        room = lambda a, b: float(np.mean(np.minimum(white_(a, b), most))); plain = (room("n", "n") + room("o", "o")) / 2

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
    kerns = kern_review.apply(kerns, p.sb, p.W)
    # Shapes that would touch, or nearly: a last push apart. The design for headlines takes 20 more off every pair than text does.
    caps = {n for n in names if len(n) == 1 and n.isupper() or n in script and n not in small} | FIGS_
    slashes = [n for n in ("slash", "backslash") if n in shapes and n not in prof]              # these get no other kerning
    for n in slashes: prof[n] = _prof_arrays(shapes[n][0], shapes[n][1], lo, hi)
    for a in names + slashes:
        for b in names + slashes:
            if apart(a, b) or a in MARKS and b in MARKS or a in slashes and b in slashes: continue
            least = CAPITALS_APART + TIGHT if CAPITALS_APART and a in caps and b in caps else APART
            need = least - near_by(prof[a], shapes[a][2], prof[b]) - kerns.get((a, b), 0)
            if need > 1: kerns[(a, b)] = int(round((kerns.get((a, b), 0) + need) / 2) * 2)
    # Small letters that still stand far apart, such as а and ч in ExtraBold, come together until they are LOOSE times as far as n and o (tools/qa_rhythm.py)
    if room:
        from accents import name_of
        open_right, open_left = ({name_of(ord(c)) for c in side} for side in (OPEN_RIGHT, OPEN_LEFT))
        for a in names:
            for b in names:
                if not (is_low(a) and is_low(b)) or a in MARKS or b in MARKS: continue
                k = kerns.get((a, b), 0); over = room(a, b) + k - LOOSE * plain
                if over > 1: k = max(k - over, min(k, APART - near_by(prof[a], shapes[a][2], prof[b])))
                if p.W > 128 and a in script and b in script and a not in open_right and b not in open_left:      # Greek and Cyrillic have few kerns of their own: count their whole gap
                    seen = lambda k: float(np.mean(np.minimum(white_(a, b) + k, most)))
                    while seen(k) > 1.07 * plain and near_by(prof[a], shapes[a][2], prof[b]) + k > APART: k -= 2
                if kerns.get((a, b), 0) - k >= 4: kerns[(a, b)] = int(round(k / 2) * 2)
    # The hook of j reaches back under the character before it (J_CLOSER in build_preview.py). Beside brackets and behind capitals it needs its room, also in
    # small text, where it sits higher: there count what is a little above and below as beside it
    for n in sorted(HOOKED):
        if n in shapes and n not in prof: prof[n] = _prof_arrays(shapes[n][0], shapes[n][1], lo, hi)
    for n in [n for n in prof if n in shapes and (n in caps or n in HOOKED)] if "j" in prof else []:
        need = APART - near_by(prof[n], shapes[n][2], prof["j"], round(90 * SCALE)) - kerns.get((n, "j"), 0)
        if need > 1: kerns[(n, "j")] = int(round((kerns.get((n, "j"), 0) + need) / 2) * 2)
    for n in ("k", "z") if "j" in prof else ():                  # their feet reach out as far as the hook of j does, which leaves no room at 5px
        if n in prof: kerns[(n, "j")] = kerns.get((n, "j"), 0) + 12
    # A slash stands midway between two figures (Roger, 2026-12-31, "90 on both sides"; in 24/7 it had 161 before it and 68 after)
    # A range, 9–5, holds together: the dash had 165 of air in Regular (the same day, "A third tighter in Regular")
    flat = lambda a, b: float(np.min(shapes[a][2] - prof[a][1][zc]) + np.min(prof[b][0][zc]))
    # The straight strokes of 7 and 4 run along the slash, so 90 looked half as wide in 7/4 as in 1/2: more there (Claude, the same day; to undo, SLANT_AIR = 90)
    for f in [n for n in names if n in FIGS_]:
        for a, b in ((f, "slash"), ("slash", f)):
            air = SLANT_AIR if (a, b) in (("seven", "slash"), ("slash", "four")) else SLASH_AIR
            if "slash" in prof: kerns[(a, b)] = int(round((air + TIGHT - near_by(prof[a], shapes[a][2], prof[b])) / 2) * 2)
        for a, b in ((f, "endash"), ("endash", f)):
            if "endash" in names: kerns[(a, b)] = min(kerns.get((a, b), 0), int(round((RANGE_AIR + TIGHT - flat(a, b)) / 2) * 2))
    # Underscores join up to a line (Roger, 2026-12-31: "completely joined together if they are adjacent"): the round end of one lies inside the next
    if "underscore" in shapes:
        a = _prof_arrays(shapes["underscore"][0], shapes["underscore"][1], lo, hi); w = shapes["underscore"][2]
        kerns[("underscore", "underscore")] = -int(math.ceil(w - np.max(a[1]) + np.min(a[0]) + p.W))
    # The 4 leans back over a comma or full stop before it (Roger, 2026-12-30: "Gap 100"; it was 10 in Regular)
    if "four" in names:
        for m in ("comma", "period"):
            if m not in names: continue
            have = shapes[m][2] - np.max(prof[m][1][np.isfinite(prof[m][1])]) + np.min(prof["four"][0][np.isfinite(prof["four"][0])]) + kerns.get((m, "four"), 0)
            if have < 100 + TIGHT: kerns[(m, "four")] = int(round((kerns.get((m, "four"), 0) + 100 + TIGHT - have) / 2) * 2)
    return kerns


SLASH_AIR, SLANT_AIR, RANGE_AIR = 90, 130, 110
TIGHT = 20                 # units that text sizes take off every pair (TIGHTEN in build_var.py)
HOOKED = {"bracketleft", "bracketright", "braceleft", "braceright", "ampersand", "parenleft", "parenright", "semicolon", "comma", "backslash", "slash", "quotesinglbase", "quotedblbase", "underscore", "sterling"}
LOOSE = 1.20
OPEN_RIGHT, OPEN_LEFT = "ζκλξγςτχкгтжхуэзсеч", "τχγλжхутлдзэя"            # a side with a deep opening (as in tools/qa_rhythm.py)
APART = 40 + 22            # no pair of letters, figures or marks may come closer: 22 units are left in headlines
CAPITALS_APART = 0         # Arbux Narrow: room between capitals and figures


def near_by(left, advance, right, slack=8):
    """The smallest gap between two shapes set side by side, looking a little up and down as well as level."""
    r = advance - left[1]; l = right[0]; out = np.inf
    for k in range(-slack, slack + 1, 2):
        a, b = (r[k:], l[:len(l) - k]) if k >= 0 else (r[:k], l[-k:])
        d = a + b; d = d[np.isfinite(d)]
        if len(d): out = min(out, math.hypot(max(0, float(np.min(d))), k / SCALE) if np.min(d) > 0 else float(np.min(d)))
    return out if np.isfinite(out) else 1e6


AFTER_CARON = "aáäbcčdďeéěfghiíjkklĺľmnňoóôpqrŕřsštťuúůvwxyýzžABCDEFGHIJKLMNOPQRSTUVWXYZ,.;:!?'\"’”“‘)]-–"


def carons(shapes, kerns, G, composite):
    """ď ľ ť Ľ carry their mark at the right, where it ran into the next letter from Bold up. They keep the kerning of d l t L, plus the room the mark
    needs (Roger, 2026-12-30: "Move the next letter away")."""
    code = {u: n for n, (u, _) in reversed(list(G.items())) if u}; out = {}
    prof = {}
    def of(n):
        if n not in prof: prof[n] = _prof_arrays(shapes[n][0], shapes[n][1], -330, 1075)
        return prof[n]
    for c in "ďľťĽ":
        a = code[ord(c)]
        if a not in shapes: continue
        for o in dict.fromkeys(AFTER_CARON):
            b = code.get(ord(o))
            if b not in shapes: continue
            base = kerns.get((composite.get(a, a), composite.get(b, b)), 0)
            need = 45 + TIGHT - near_by(of(a), shapes[a][2], of(b)) - base
            out[(a, b)] = int(round((base + max(0, need)) / 2) * 2)
    return out


NEAREST = False
MARKS = {"period", "comma", "quotesingle", "quotedbl", "quoteright",
         "quoteleft", "quotedblleft", "quotedblright", "hyphen", "endash", "emdash", "guillemotleft", "guillemotright"}   # 2026-12-28: quotes and dashes had no kerning
DASHES = {"hyphen", "endash", "emdash", "guillemotleft", "guillemotright"}
FIGS_ = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}
