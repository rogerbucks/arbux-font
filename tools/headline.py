"""Corrections by eye for headline sizes (Roger, 2026-12-30, "Full"; docs/design-spec.md, "Headline corrections").

A level stroke looks thicker than an upright one of the same width, and a round letter looks smaller than a flat one of the same
height. Most fonts correct both. Arbux does so only in the design for 72px: level strokes are thinner by LEVEL, and round letters go
OVER units past the line. Text sizes keep one stroke and exact lines; between LARGE_FROM and LARGE_FULL (build_var.py) one turns into the other.

    strokes, squash, slope = headline.adjust(strokes, p, W, wght, low, slant)
    contours = headline.squashed(varstroke.planned(key, strokes, W, slant=slope), squash)

The drawing is stretched, outlined with the even pen and squashed again: level strokes get thinner, uprights keep their width, and the
outline has the same points as at the other sizes."""
import math, unicodedata
import skia
from skeleton import Dot, Fill

LEVEL = {200: 0.93, 400: 0.86, 800: 0.765}      # thickness of a level stroke, as a share of an upright one
OVER = 9                                        # units a round letter goes past its line


SIGNS = {*map(ord, "!#$%&()*+-/:;<=>?@[\\]_{}~¡¢£¥§¬±¿×÷–—†‡‰−≈≠≤≥"), *range(0x20A0, 0x20C2)}


def corrected(name, uni):
    """Letters, figures and the common signs, drawn with a pen (signs since 2026-12-31: beside a corrected 25, the € looked too dark). Arrows, small
    print in other characters and full-width letters stay as they are."""
    if uni is None and "." in name:
        from glyphs import G
        uni = G.get(name.split(".")[0], (None,))[0]
    if uni is not None and uni in SIGNS: return True
    return uni is not None and (uni < 0x2000 or 0xA720 <= uni < 0xAC00) and unicodedata.category(chr(uni))[0] in "LN" and uni not in range(0xB2, 0xBF)


def small(name, uni):
    if uni is None:
        from glyphs import G
        uni = G.get(name.split(".")[0], (None,))[0]
    return unicodedata.category(chr(uni)) not in ("Lu", "Lt") and not chr(uni).isdigit() and uni not in SIGNS


def lines(p, w, small):
    """Heights where the middle of a stroke stands that ends on a line, and which way that line lies."""
    return [(p.desc + w, -1), (w, -1), (p.xh - w, 1), (p.asc - w, 1)] if small else [(w, -1), (p.cap - w, 1)]


def rounds(path, stops):
    """The lines that a stroke touches with a curve: [(height, way)]. Not with its end, a corner or a level piece."""
    me = skia.PathMeasure(path, False); L = me.getLength(); out = []
    if L < 40: return out
    n = max(24, int(L / 3)); q = [me.getPosTan(L * i / n) for i in range(n + 1)]; closed = path.isLastContourClosed()
    for h, way in stops:
        near = [i for i, (a, _) in enumerate(q) if abs(a.y() - h) < 0.6]
        if not near or any((a.y() - h) * way > 1.5 for a, _ in q): continue
        i = near[len(near) // 2]
        if not closed and (near[0] < 3 or near[-1] > n - 3): continue
        if max(q[j][0].x() for j in near) - min(q[j][0].x() for j in near) > 80 and not closed: continue
        a, b = q[(i - 3) % n][1], q[(i + 3) % n][1]
        if a.x() * b.x() + a.y() * b.y() < 0.7: continue           # a corner, as in v
        out.append((h, way))
    return out


def adjust(strokes, p, W, wght, small, slant=0.0, still=0):
    """small: a small letter (its lines are the x-height, the ascender and the descender). still: how many strokes at the end are accents."""
    k = LEVEL[wght]; w = W / 2; d = w * (1 - k); stops = lines(p, w, small); xs = [h for h, _ in stops]
    lean = math.tan(math.radians(slant)); out = []

    def level(y):
        if y <= xs[0]: return y - d
        if y >= xs[-1]: return y + d
        for (a, s), (b, t) in zip(stops, stops[1:]):
            if a <= y <= b: return y + d * (s + (t - s) * (y - a) / (b - a))
    for i, s in enumerate(strokes):
        fine = getattr(s, "fine", 0)                      # a thinner stroke lies that much further out (s in ExtraBold)
        if isinstance(s, Dot):
            e = Dot(s.x, s.y / k, s.r); e.tall = 1 / k; out.append(e); continue
        mark = i >= len(strokes) - still; up = skia.Matrix(); up.setSkew(-lean, 0, 0, p.xh / 2); path = skia.Path(s.p); path.transform(up)
        side = getattr(s, "flush", 0); less = side * w * (1 - s.wf)                 # the edges of a thin bar and of the thicker stroke drawn after it stay level
        beside = skia.Path(strokes[i + 1].p if side else s.p); beside.transform(up)
        b = beside.computeTightBounds(); lo, hi = b.top(), b.bottom(); mid = (lo + hi) / 2
        bend = [] if mark or hi - lo < 60 else rounds(beside, lines(p, w - fine, small))

        def y_of(y):
            y -= less; z = y + d if mark else level(y)
            for h, way in bend:
                if (y - mid) * way > 0: z += way * (OVER - fine * (1 - k)) * min(1, (y - mid) / (h - mid))
            return z + less * k
        new = skia.PathBuilder(); at = lambda q: skia.Point(q.x() + lean * (y_of(q.y()) - q.y()) + lean * (q.y() - p.xh / 2), y_of(q.y()) / k)
        for verb, q in path:
            q = [at(v) for v in q]
            if verb == skia.Path.kMove_Verb: new.moveTo(q[0])
            elif verb == skia.Path.kLine_Verb: new.lineTo(q[1])
            elif verb == skia.Path.kQuad_Verb: new.quadTo(q[1], q[2])
            elif verb == skia.Path.kCubic_Verb: new.cubicTo(q[1], q[2], q[3])
            elif verb == skia.Path.kClose_Verb: new.close()
            else: raise ValueError(f"no {verb} in a letter")
        e = type(s).__new__(type(s)); e.__dict__.update(s.__dict__); e.p = new.detach(); out.append(e)
    return out, k, math.degrees(math.atan(lean * k))


def squashed(contours, k):
    return [[(o[0], *((x, y * k) for x, y in o[1:])) for o in c] for c in contours]


def drawable(strokes):
    return bool(strokes) and not any(isinstance(s, Fill) for s in strokes)
