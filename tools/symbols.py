"""Punctuation, currency, maths, arrows, shapes and monochrome UI symbols (incl. ThoughtKnot's set).

Everything is drawn as centre-line strokes in the same round-ended style as the letters, so it
weights and scales with the variable font. Solid shapes are filled with a fixed number of nested
strokes (fixed so every master has the same structure).

Imported at the end of glyphs.py; registers into glyphs.G.
"""
import copy
import accents
import math
import skia
from fontTools.agl import UV2AGL
from skeleton import Fill
from glyphs import G, S, Dot, m, cm, _se, ring, mirror_x, comma_strokes, high_comma, high_turned, pdot, pr, clear, grow, neck, heavy, pair_apart, SLASH

SYMBOL = set()


def name_of(uv):
    return UV2AGL.get(uv, f"uni{uv:04X}" if uv <= 0xFFFF else f"u{uv:X}")


def sym(uv, ls="O", rs="O"):
    def deco(fn):
        n = name_of(uv)
        G[n] = (uv, lambda P, fn=fn: (fn(P), ls, rs))
        SYMBOL.add(n)
        return fn
    return deco


# ---------------------------------------------------------------- helpers
MATHS = 0.493        # half the width of + − = < > ÷, as a share of the width of n (Roger, 2026-12-30: a third larger; it was 0.34)


def head_size(P):
    """Length of the sides of an arrowhead, as a share of the width of n. Bold: larger, so the head still shows (Roger, 2026-12-30; it was 0.34)."""
    return getattr(P, "head", None) or 0.56 + 0.0025 * (min(P.W, 96) - 72)


def bolder(P, k=0.10):
    """How much larger a sign with something inside is drawn in bold: 1 at Regular, 1 + k in ExtraBold (Roger, 2026-12-30)."""
    return 1 + k * heavy(P)


def ax(P):
    """Maths / arrow axis height (centre of lowercase)."""
    return P.xh * 0.48


def poly(pts, close=True):
    s = S(*pts[0])
    for p in pts[1:]:
        s.L(*p)
    if close:
        s.L(*pts[0])
    return s


def circle(cx, cy, r):
    return ring(cx, cy, r, r, 2.0)


def arc(cx, cy, rx, ry, t0, t1, n=2.0):
    s = S(*_se(cx, cy, rx, ry, math.radians(t0), n))
    s.arc(cx, cy, rx, ry, t0, t1, n, join=False)
    return s


def filled_poly(P, pts):
    """Solid polygon: the outline and its inside. (Smaller and smaller copies left scallops along the edges.)"""
    return [poly(pts), Fill(pts)]


def disc(cx, cy, r):
    """The inside of a circle of this radius: its corners lie under the circle's stroke."""
    return Fill([(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(0, 360, 30)])


def filled_circle(cx, cy, r):
    return [Dot(cx, cy, r)]


def xform(strokes, sx, sy, dx, dy):
    mt = skia.Matrix(); mt.setScaleTranslate(sx, sy, dx, dy)
    out = []
    for s in strokes:
        if isinstance(s, Dot):
            out.append(Dot(s.x * sx + dx, s.y * sy + dy, s.r * min(sx, sy)))
        else:
            if sx * sy < 0: s.cut = -getattr(s, "cut", 0.0)
            s.p.transform(mt); out.append(s)
    return out


def box(P):
    """Icon box: square of cap height sitting on the baseline."""
    k = cm(P)
    return k["B"], k["C"], P.cap - P.W      # bottom, top, size


def arrow(P, x0, y0, x1, y1, head=None):
    """Line from (x0,y0) to (x1,y1) with an open arrowhead at the end."""
    h = head or P.nw * 0.30
    a = math.atan2(y1 - y0, x1 - x0)
    out = [S(x0, y0).L(x1, y1)]
    for d in (2.45, -2.45):
        out.append(S(x1 + h * math.cos(a + d), y1 + h * math.sin(a + d)).L(x1, y1))
    return out


# ---------------------------------------------------------------- ASCII
@sym(0x23)
def g_numbersign(P):
    k = cm(P); w = P.nw * 1.04; h = P.cap * 0.90; t = P.nw * 0.11              # 2026-12-31: a tenth larger, as + − = grew the day before (Roger)
    return [S(w * 0.32 + t, h).L(w * 0.32 - t, 0 + P.w), S(w * 0.72 + t, h).L(w * 0.72 - t, P.w),
            S(0, h * 0.66).L(w, h * 0.66), S(0, h * 0.30).L(w, h * 0.30)]


@sym(0x24)
def g_dollar(P):
    import glyphs as g
    st, _, _ = g.G["S"][1](P)
    cx = P.capw * 0.45
    line = S(cx, P.cap * 1.10).L(cx, -P.cap * 0.10)          # one line, all the way through (Roger, 2026-12-28)
    return st + accents._light(P, [line], 0.7)               # bold: lighter than the S, or its four openings fill


@sym(0x25)
def g_percent(P):
    k = cm(P); r = P.nw * 0.225; w = P.nw * 1.44
    return [arc(r, P.cap - r * 1.3, r, r * 1.3, 0, 360), arc(w - r, r * 1.3, r, r * 1.3, 0, 360),
            S(P.w, k["B"]).L(w - P.w, k["C"])]


@sym(0x26, "R", "D")
def g_ampersand(P):
    """One motion, as a pen writes it (Roger, 2026-12-28): up the diagonal, round the top loop, down across into the bowl and up to the arm."""
    k = cm(P); w = P.capw; ry = P.cap * 0.17; cx, rx = w * 0.42, w * 0.23; y = k["C"] + P.ov - ry; low = P.cap * 0.27; b = w * 0.40
    ex, ey = w * 0.36, P.cap * 0.55; dx, dy = w * 0.62, ey - k["B"]                         # the diagonal, and the way it runs
    s = S(w * 0.98, k["B"]).L(ex, ey).C(ex - dx * 0.16, ey + dy * 0.16, cx - rx, y - ry * 0.75, cx - rx, y)
    s.arc(cx, y, rx, ry, 180, 0, 2.0)
    s.C(cx + rx, P.cap * 0.52, 0, P.cap * 0.50, 0, low)
    B = k["B"] - P.ov                                                                  # the bowl is a curve, so it goes past the line
    return [s.C(0, low - (low - B) * 0.60, b * 0.40, B, b, B).C(w * 0.66, B, w * 0.86, P.cap * 0.18, w * 0.92, P.cap * 0.42)]


@sym(0x2A, "O", "O")
def g_asterisk(P):
    r = P.nw * 0.38; cy = min(P.cap * 0.74, P.cap - P.w - r)
    return [S(r, cy).L(r + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (90, 162, 234, 306, 18)]


@sym(0x2B)
def g_plus(P):
    y = ax(P); r = P.nw * MATHS
    return [S(0, y).L(2 * r, y), S(r, y - r).L(r, y + r)]


@sym(0x2212)
def g_minus(P):
    y = ax(P); r = P.nw * MATHS
    return [S(0, y).L(2 * r, y)]


def _bars(P, d):
    """Half the distance between two parallel bars: bold keeps a clear gap between them (= ≠ €)."""
    return max(d, (P.W + clear(P)) / 2)


@sym(0x3D)
def g_equal(P):
    y = ax(P); r = P.nw * MATHS; d = _bars(P, P.xh * 0.13)
    return [S(0, y + d).L(2 * r, y + d), S(0, y - d).L(2 * r, y - d)]


@sym(0x3C)
def g_less(P):
    y = ax(P); r = P.nw * MATHS
    return [S(2 * r, y + r * 0.9).L(0, y).L(2 * r, y - r * 0.9)]


@sym(0x3E)
def g_greater(P):
    y = ax(P); r = P.nw * MATHS
    return [S(0, y + r * 0.9).L(2 * r, y).L(0, y - r * 0.9)]


@sym(0x2264)
def g_lessequal(P):
    r = P.nw * MATHS; gap = max(r * 0.55, P.W + clear(P))   # bar never touches the arm (was 0.45 r, joined in bold)
    y = ax(P) + (gap - r * 0.45) / 2 + P.xh * 0.08
    yb = y - r * 0.8 - gap
    return [S(2 * r, y + r * 0.8).L(0, y).L(2 * r, y - r * 0.8), S(0, yb).L(2 * r, yb)]


@sym(0x2265)
def g_greaterequal(P):
    r = P.nw * MATHS; gap = max(r * 0.55, P.W + clear(P))   # bar never touches the arm (was 0.45 r, joined in bold)
    y = ax(P) + (gap - r * 0.45) / 2 + P.xh * 0.08
    yb = y - r * 0.8 - gap
    return [S(0, y + r * 0.8).L(2 * r, y).L(0, y - r * 0.8), S(0, yb).L(2 * r, yb)]


@sym(0x2260)
def g_notequal(P):
    y = ax(P); r = P.nw * MATHS; d = _bars(P, P.xh * 0.13)
    return [S(0, y + d).L(2 * r, y + d), S(0, y - d).L(2 * r, y - d), S(r * 0.55, y - r * 1.1).L(r * 1.45, y + r * 1.1)]


def _tilde_line(P, y, w, h=0.10):
    h = P.xh * h
    return S(0, y - h * 0.3).C(w * 0.25, y + h, w * 0.30, y + h, w * 0.5, y).C(w * 0.7, y - h, w * 0.75, y - h, w, y + h * 0.3)


@sym(0x7E)
def g_asciitilde(P):
    return [_tilde_line(P, ax(P), P.nw * 0.875, 0.118)]


@sym(0x2248)
def g_approxequal(P):
    d = max(P.xh * 0.12, (P.W + clear(P)) / 2 + P.xh * 0.07)
    return [_tilde_line(P, ax(P) + d, P.nw * MATHS * 2), _tilde_line(P, ax(P) - d, P.nw * MATHS * 2)]


@sym(0xB1)
def g_plusminus(P):
    r = P.nw * 0.464; apart = P.W + clear(P)                                # from the foot of the plus to the bar: they ran together in bold
    h = 531 + 29 * min(1.0, heavy(P)) - P.W; low = ax(P) - h / 2                # as a whole level with +, at every weight (Roger, 2026-12-31: it jumped up in ExtraBold)
    v = min(r, (h - apart) / 2); y = low + h - v
    return [S(0, y).L(2 * r, y), S(r, y - v).L(r, y + v), S(0, low).L(2 * r, low)]


@sym(0xD7)
def g_multiply(P):
    y = ax(P); r = P.nw * 0.377
    return [S(0, y - r).L(2 * r, y + r), S(0, y + r).L(2 * r, y - r)]


@sym(0xF7)
def g_divide(P):
    y = ax(P); r = P.nw * MATHS; d = pr(P); o = max(r * 0.75, P.w + clear(P) + d)
    return [S(0, y).L(2 * r, y), Dot(r, y + o, d), Dot(r, y - o, d)]


@sym(0xAC)
def g_logicalnot(P):
    y = ax(P) + P.xh * 0.06; r = P.nw * 0.34
    return [S(0, y).L(2 * r, y).L(2 * r, y - r * 0.7)]


@sym(0x2227)
def g_logicaland(P):
    r = P.nw * 0.32
    return [S(0, P.w).L(r, P.xh * 0.85).L(2 * r, P.w)]


@sym(0x2228)
def g_logicalor(P):
    r = P.nw * 0.32
    return [S(0, P.xh * 0.85).L(r, P.w).L(2 * r, P.xh * 0.85)]


@sym(0x40, "R", "R")
def g_at(P):
    """The right leg of the a runs on into the ring, round the top and the left, and stops at the bottom with a clear gap to that leg (Roger, 2026-12-28)."""
    r = P.cap * 0.44; cy = P.cap * 0.40
    inner = ring(r, cy, r * 0.34, r * 0.40)
    x, u, v = r * 1.34, r * 0.33, r * 0.30                 # the leg's turn: half an ellipse from the stem to the ring's right side
    line = S(x, cy + r * 0.40).L(x, cy).C(x, cy - v * 0.55, x + u * 0.45, cy - v, x + u, cy - v).C(x + u * 1.55, cy - v, 2 * r, cy - v * 0.55, 2 * r, cy)
    return [inner, line.arc(r, cy, r, r * 1.02, 0, 302, 2.0, join=False)]


@sym(0x5B, "S", "R")
def g_bracketleft(P):
    w = P.nw * 0.30; t = P.cap * 1.02; b = P.desc * 0.55
    return [S(w, t).L(0, t).L(0, b).L(w, b)]


@sym(0x5D, "R", "S")
def g_bracketright(P):
    w = P.nw * 0.30; t = P.cap * 1.02; b = P.desc * 0.55
    return [S(0, t).L(w, t).L(w, b).L(0, b)]


@sym(0x27E6, "S", "R")
def g_whitesquarebracketleft(P):
    w = P.nw * 0.60; t = P.cap * 1.02; b = P.desc * 0.55; d = min(P.W, 80) * 1.75 + P.nw * 0.12  # more room between uprights
    return [S(w, t).L(0, t).L(0, b).L(w, b), S(d, t).L(d, b)]


@sym(0x27E7, "R", "S")
def g_whitesquarebracketright(P):
    w = P.nw * 0.60; t = P.cap * 1.02; b = P.desc * 0.55; d = w - min(P.W, 80) * 1.75 - P.nw * 0.12
    return [S(0, t).L(w, t).L(w, b).L(0, b), S(d, t).L(d, b)]


@sym(0x5C, "D", "D")
def g_backslash(P):
    return [S(0, SLASH[1] - P.w).L(P.nw * 0.85, SLASH[0] + P.w)]


@sym(0x5E)
def g_asciicircum(P):
    r = P.nw * 0.36
    return [S(0, P.cap * 0.50).L(r, P.cap - P.w).L(2 * r, P.cap * 0.50)]


@sym(0x5F, "S", "S")
def g_underscore(P):
    y = P.desc * 0.40
    return [S(0, y).L(P.nw * 0.95, y)]


@sym(0x60)
def g_grave(P):
    a = P.nw * 0.13
    return [S(a * 2, P.xh + P.W).L(0, P.xh + P.W + P.xh * 0.20)]


@sym(0xB4)
def g_acute(P):
    a = P.nw * 0.13
    return [S(0, P.xh + P.W).L(a * 2, P.xh + P.W + P.xh * 0.20)]


@sym(0xA8)
def g_dieresis(P):
    r = P.w * 1.12; d = P.nw * 0.19
    return [Dot(0, P.xh + P.W + r, r), Dot(2 * d, P.xh + P.W + r, r)]


@sym(0xAF)
def g_macron(P):
    y = P.xh + P.W * 1.5
    return [S(0, y).L(P.nw * 0.52, y)]


@sym(0xB8)
def g_cedilla(P):
    return accents.mk_cedilla(P, 0, 0, 1.0)


def _brace(P, flip):
    t = P.cap * 1.02; b = P.desc * 0.55; mid = (t + b) / 2; w = P.nw * 0.36; r = w * 0.5
    s = S(w, t).C(r * 1.4, t, r, t - r * 0.4, r, t - r).L(r, mid + r).C(r, mid + r * 0.4, r * 0.4, mid, 0, mid) \
        .C(r * 0.4, mid, r, mid - r * 0.4, r, mid - r).L(r, b + r).C(r, b + r * 0.4, r * 1.4, b, w, b)
    return mirror_x([s], w / 2) if flip else [s]


@sym(0x7B, "S", "R")
def g_braceleft(P):
    return _brace(P, False)


@sym(0x7D, "R", "S")
def g_braceright(P):
    return _brace(P, True)


@sym(0x7C, "S", "S")
def g_bar(P):
    return [S(0, P.cap * 1.10).L(0, P.desc * 0.95)]      # from above the tall letters to the foot of g: at 11px it was taken for l


@sym(0xA6, "S", "S")
def g_brokenbar(P):
    return [S(0, P.cap * 1.10).L(0, P.cap * 0.52), S(0, P.cap * 0.26).L(0, P.desc * 0.95)]


# ---------------------------------------------------------------- Latin-1 / general punctuation
@sym(0xA1, "S", "S")
def g_exclamdown(P):
    r = pr(P)
    return [S(0, P.xh - max(P.cap * 0.32 - P.w, 2 * r + clear(P) + P.w)).L(0, P.desc * 0.6), pdot(P, 0, P.xh - r)]


@sym(0xBF, "O", "O")
def g_questiondown(P):
    import glyphs as g
    st, _, _ = g.G["question"][1](P)
    from glyphs import rotate180
    return rotate180(st, P.nw * 0.45, P.xh / 2)


@sym(0xA2, "R", "O")
def g_cent(P):
    import glyphs as g
    st, _, _ = g.G["c"][1](P)
    x = P.nw * 0.52
    return st + [S(x, P.xh + P.xh * 0.14).L(x, -P.xh * 0.14)]


@sym(0xA3, "S", "O")
def g_sterling(P):
    k = cm(P); w = P.capw * 0.90
    y = P.cap * 0.80 - grow(P, 0.5)                          # heavy: the end hangs lower, so the turn has room for the stroke
    top = k["C"] + P.ov
    s = S(w * 0.92, y).C(w * 0.87, y + (top - y) * 0.85, w * 0.72, top, w * 0.50, top) \
        .C(w * 0.25, top, w * 0.18, P.cap * 0.85, w * 0.18, P.cap * 0.65).L(w * 0.18, P.cap * 0.25) \
        .C(w * 0.18, P.cap * 0.12, w * 0.10, k["B"], 0, k["B"]).L(w, k["B"])
    return [s, S(0, P.cap * 0.46).L(w * 0.66, P.cap * 0.46)]


@sym(0xA5, "D", "D")
def g_yen(P):
    k = cm(P); w = P.capw * 1.0; more = max(0.0, P.W - 72)                          # bold: the bars move apart, or their gap closes at 16px
    ym = P.cap * 0.48 + 0.3 * more; low = P.cap * 0.32 - 0.95 * more
    return [S(0, k["C"]).L(w / 2, ym).L(w, k["C"]), S(w / 2, ym).L(w / 2, k["B"]),
            S(w * 0.18, ym).L(w * 0.82, ym), S(w * 0.18, low).L(w * 0.82, low)]


@sym(0x20AC, "R", "O")
def g_Euro(P):
    import glyphs as g
    st, _, _ = g.G["C"][1](P)
    d = _bars(P, P.cap * 0.10); y = P.cap * 0.50
    return st + [S(-P.capw * 0.12, y + d).L(P.capw * 0.70, y + d),
                 S(-P.capw * 0.12, y - d).L(P.capw * 0.62, y - d)]


@sym(0xA7, "O", "O")
def g_section(P):
    """Two linked hooks, one the other turned upside down: each runs through the middle and ends on the other (Roger, 2026-12-28: they did not meet)."""
    from glyphs import rotate180
    top, bot = P.cap - P.w, P.w - P.cap * 0.12; m, h = (top + bot) / 2, top - bot
    c = P.nw * 0.37; rx, ry = P.nw * 0.32, h * 0.15; y = top - ry; R = P.nw * 0.37

    def hook():
        s = arc(c, y, rx, ry, 28, 180)
        s.C(c - rx, y - ry * 1.15, c + R, m + h * 0.15, c + R, m)
        return s.C(c + R, m - h * 0.07, c + R * 0.62, m - h * 0.115, c + R * 0.10, m - h * 0.155)
    return [hook()] + rotate180([hook()], c, m)


@sym(0xB6, "S", "S")
def g_paragraph(P):
    k = cm(P); w = P.nw * 0.90
    bowl = S(w * 0.55, k["C"]).L(w * 0.40, k["C"]).arc(w * 0.40, P.cap * 0.72, w * 0.40, P.cap * 0.28 - P.w, 90, 270, 2.0).L(w * 0.55, P.cap * 0.44 + P.w)
    return [bowl, S(w * 0.55, k["C"]).L(w * 0.55, P.desc * 0.5), S(w * 0.55, k["C"]).L(w, k["C"]).L(w, P.desc * 0.5)]


def _inside(P, r, cy, strokes, extent):
    """Letter inside a ring (© ®): shrink it about the centre so it stays clear of the ring when heavy."""
    room = (r - P.W) - P.w - clear(P)                       # ring inner edge - letter half-stroke - gap
    f = min(1.0, room / extent)
    return xform(strokes, f, f, r * (1 - f), cy * (1 - f))


@sym(0xA9, "R", "R")
def g_copyright(P):
    r = P.cap * 0.50; cy = P.cap * 0.50
    return [circle(r, cy, r - P.w)] + _inside(P, r, cy, [arc(r, cy, r * 0.42, r * 0.46, 50, 310)], r * 0.46)


@sym(0xAE, "R", "R")
def g_registered(P):
    """Small and raised, as after a brand name (Roger, 2026-12-31). In bold the R inside has a finer pen than the ring, so its eye stays open."""
    pen = P.W * 0.70; R = 230; cy = P.cap - R; b = min(1.36, max(0.0, P.W - 72) / 25)
    h = 104 - 3 * b; x0 = R - 62 - 4 * b; x1 = R + 66 + 6 * b; t, low, mid = cy + h, cy - h, cy - 6 - 8 * b; eye = (t - mid) / 2
    st = [S(x0, low).L(x0, t).L(x1 - eye, t).arc(x1 - eye, mid + eye, eye, eye, 90, -90, 2.0).L(x0, mid), S(R + 6, mid).L(x1 + 6, low)]
    for x in st: x.wf = 0.94 - 0.16 * b
    return [circle(R, cy, R - pen / 2)] + st


@sym(0x2122, "S", "S")
def g_trademark(P):
    k = cm(P); y0 = P.cap * 0.62; w = P.nw * 0.40
    m0 = max(w * 1.35, w + P.W + clear(P))                   # bold: M keeps clear of T's bar
    return [S(0, k["C"]).L(w, k["C"]), S(w / 2, k["C"]).L(w / 2, y0),
            S(m0, y0).L(m0, k["C"]).L(m0 + w * 0.5, y0 + (k["C"] - y0) * 0.35).L(m0 + w, k["C"]).L(m0 + w, y0)]


@sym(0xB0, "O", "O")
def g_degree(P):
    r = max(P.nw * 0.16, (P.W + 1.2 * clear(P)) / 2)       # heavy: keep the ring's hole open
    return [circle(r, P.cap - r - P.w, r)]


@sym(0xB7, "S", "S")
def g_periodcentered(P):
    return [Dot(0, ax(P), pr(P))]


@sym(0x2022, "S", "S")
def g_bullet(P):
    r = 90 + (0.3 if P.W < 72 else 60 / 76) * (P.W - 72)   # Roger, 2026-12-30: 180 wide in Regular; 2026-12-31: 300 in ExtraBold, where it was nearly the middle dot
    return filled_circle(r, ax(P), r)


@sym(0x2026, "S", "S")
def g_ellipsis(P):
    r = pr(P); d = max(P.nw * 0.42, 2 * r + clear(P))
    return [Dot(0, r, r), Dot(d, r, r), Dot(2 * d, r, r)]


@sym(0x2014, "O", "O")
def g_emdash(P):
    y = P.xh * 0.48
    return [S(0, y).L(P.nw * 2.3, y)]


@sym(0x2018, "S", "S")
def g_quoteleft(P):
    return high_turned(P)


@sym(0x201A, "S", "S")
def g_quotesinglbase(P):
    return comma_strokes(P, 0)


@sym(0x201C, "S", "S")
def g_quotedblleft(P):
    a = g_quoteleft(P); b = g_quoteleft(P)
    return a + xform(b, 1, 1, pair_apart(P), 0)


@sym(0x201D, "S", "S")
def g_quotedblright(P):
    d = pair_apart(P)
    return high_comma(P) + xform(high_comma(P), 1, 1, d, 0)


@sym(0x201E, "S", "S")
def g_quotedblbase(P):
    d = pair_apart(P)
    return comma_strokes(P, 0) + xform(comma_strokes(P, 0), 1, 1, d, 0)


def _guil(P, x0, right):
    y = ax(P); r = P.nw * 0.22
    return S(x0 + (0 if right else r), y + r).L(x0 + (r if right else 0), y).L(x0 + (0 if right else r), y - r)


@sym(0x2039)
def g_guilsinglleft(P):
    return [_guil(P, 0, False)]


@sym(0x203A)
def g_guilsinglright(P):
    return [_guil(P, 0, True)]


def _guil_step(P):
    return max(P.nw * 0.30, 1.3 * (P.W + clear(P)))


@sym(0xAB)
def g_guillemotleft(P):
    return [_guil(P, 0, False), _guil(P, _guil_step(P), False)]


@sym(0xBB)
def g_guillemotright(P):
    return [_guil(P, 0, True), _guil(P, _guil_step(P), True)]


@sym(0x2020, "O", "O")
def g_dagger(P):
    """Raised like *, so it reads as a mark on the word before it (Roger, 2026-12-28). To Unicode it is plain punctuation, not a superscript."""
    w = P.nw * 0.56; k = cm(P)
    return [S(w / 2, k["C"]).L(w / 2, P.cap * 0.18), S(0, P.cap * 0.70).L(w, P.cap * 0.70)]


@sym(0x2021, "O", "O")
def g_daggerdbl(P):
    w = P.nw * 0.56; k = cm(P); bot = P.cap * 0.14; m = (k["C"] + bot) / 2; d = max(P.cap * 0.16, P.W / 2 + clear(P) * 0.65)
    return [S(w / 2, k["C"]).L(w / 2, bot), S(0, m + d).L(w, m + d), S(0, m - d).L(w, m - d)]


@sym(0x2139, "S", "S")
def g_info(P):
    r = P.w * 1.3
    return [S(0, P.w).L(0, P.xh - P.W * 0.5), Dot(0, P.cap - r, r)]


# ---------------------------------------------------------------- arrows
def _arr(uv, ang, double=False, dashed=False, long=False, heavy=False):
    @sym(uv)
    def fn(P):
        y = ax(P) + P.xh * 0.04; L = P.nw * (1.95 if long else 1.35)
        a = math.radians(ang)
        cx, cy = L / 2, y
        dx, dy = math.cos(a) * L / 2, math.sin(a) * L / 2
        if ang % 90 and not ang % 45:
            k = 1.19 if double else 1.02                  # longer diagonals; ⤡ ⤢ heads well apart
            dx, dy = dx * k, dy * k
        x0, y0, x1, y1 = cx - dx, cy - dy, cx + dx, cy + dy
        if dashed:
            out = []
            for i in range(3):
                t0, t1 = i / 3, i / 3 + 0.18
                out.append(S(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0).L(x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1))
            return out + arrow(P, x0 + (x1 - x0) * 0.75, y0 + (y1 - y0) * 0.75, x1, y1, P.nw * head_size(P))
        out = arrow(P, x0, y0, x1, y1, P.nw * head_size(P))
        if double:
            out += arrow(P, x1, y1, x0, y0, P.nw * head_size(P))[1:]
        if heavy:
            out += [S(x1 - (x1 - x0) * 0.15, y1 - (y1 - y0) * 0.15 + P.W * 0.5).L(x0, y0 + P.W * 0.5),
                    S(x1 - (x1 - x0) * 0.15, y1 - (y1 - y0) * 0.15 - P.W * 0.5).L(x0, y0 - P.W * 0.5)]
        return out
    return fn


for uv, ang in [(0x2190, 180), (0x2191, 90), (0x2192, 0), (0x2193, -90), (0x2196, 135), (0x2197, 45),
                (0x2198, -45), (0x2199, -135)]:
    _arr(uv, ang)
_arr(0x2194, 0, double=True)
_arr(0x2195, 90, double=True)
_arr(0x21E2, 0, dashed=True)
_arr(0x27F6, 0, long=True)
_arr(0x27A1, 0, heavy=True)
_arr(0x2921, 135, double=True)      # ⤡
_arr(0x2922, 45, double=True)       # ⤢


def double_arrow(P, two=False, n=2):
    """Arrow with n lines and one wide head, round (0, 0), as long and as high as → (Roger, 2026-12-31). With a head at both ends it is longer, or the
    heads run together into a diamond."""
    t = min(1.36, heavy(P)); L = P.nw * 1.35; H = P.nw * (0.52 + 0.012 * t) * (1 if n == 2 else 1.3); D = H * 0.8; q = P.nw * (0.242 + 0.008 * t) * (1 if n == 2 else 1.5)
    if two: L += P.nw * 0.46
    a = L / 2; ys = (q, -q) if n == 2 else (q, 0, -q); st = []
    for y in ys:
        x = D * abs(y) / H + (0 if y else P.w * 0.5)
        st.append(S(-a + x if two else -a, y).L(a - x, y))
    st.append(S(a - D, H).L(a, 0).L(a - D, -H))
    if two: st.append(S(-a + D, H).L(-a, 0).L(-a + D, -H))
    return st


@sym(0x21D2)
def g_arrowdblright(P):
    return xform(double_arrow(P), 1, 1, P.nw * 0.675, ax(P) + P.xh * 0.04)


@sym(0x21D0)
def g_arrowdblleft(P):
    return mirror_x(g_arrowdblright(P), P.nw * 0.675)


@sym(0x21C4)
def g_arrowrightoverleft(P):
    y = ax(P); L = P.nw; h = P.nw * 0.24
    d = max(P.xh * 0.20, (h * 0.64 + P.W * 1.5 + clear(P)) / 2)   # head clears the other shaft at every weight
    if getattr(P, "mono_room", None):
        d *= 1.15                                          # Mono squeezes the heads wider: a little more room
    return arrow(P, 0, y + d, L, y + d, P.nw * 0.24) + arrow(P, L, y - d, 0, y - d, P.nw * 0.24)


@sym(0x21C5)
def g_arrowupdown(P):
    y = ax(P); L = P.nw; h = P.nw * 0.24
    d = max(P.nw * 0.26, (h * 0.64 + P.W * 1.5 + clear(P)) / 2)   # head clears the other shaft at every weight
    return arrow(P, L / 2 - d, y - L / 2, L / 2 - d, y + L / 2, P.nw * 0.24) + arrow(P, L / 2 + d, y + L / 2, L / 2 + d, y - L / 2, P.nw * 0.24)


# ---------------------------------------------------------------- shapes
SQUARE, ROUND = 562, 600     # how wide ■ □ and ● ○ are, in every weight (Roger, 2026-12-31: "Fixed sizes, and ● as large as ○")


def _sq(P, scale=1.0):
    b, t, s = box(P)
    s *= scale; y0 = (t + b) / 2 - s / 2
    return [(0, y0), (s, y0), (s, y0 + s), (0, y0 + s)]


@sym(0x25A1)
def g_whitesquare(P):
    return [poly(_sq(P, (SQUARE - P.W) / (P.cap - P.W)))]


@sym(0x25A0)
def g_blacksquare(P):
    return filled_poly(P, _sq(P, (SQUARE - P.W) / (P.cap - P.W)))


@sym(0x2610)
def g_ballotbox(P):
    return [poly(_sq(P, 0.86 * bolder(P)))]


@sym(0x2611)
def g_ballotboxcheck(P):
    pts = _sq(P, 0.86 * bolder(P)); s = pts[1][0]; y0 = pts[0][1]
    return [poly(pts), S(s * 0.22, y0 + s * 0.52).L(s * 0.43, y0 + s * 0.28).L(s * 0.80, y0 + s * 0.76)]


@sym(0x2612)
def g_ballotboxx(P):
    pts = _sq(P, 0.86 * bolder(P)); s = pts[1][0]; y0 = pts[0][1]
    return [poly(pts), S(s * 0.27, y0 + s * 0.27).L(s * 0.73, y0 + s * 0.73), S(s * 0.27, y0 + s * 0.73).L(s * 0.73, y0 + s * 0.27)]


def _tri(P, rot, scale=0.86):
    s = 628 * scale; cy = P.cap / 2; r = s * 0.58 - (P.W - 72)           # as large in every weight
    return [(s / 2 + r * math.cos(math.radians(rot + a)), cy + r * math.sin(math.radians(rot + a))) for a in (90, 210, 330)]


for uv, rot, solid, sc in [(0x25B2, 0, True, 0.86), (0x25B3, 0, False, 0.86), (0x25B4, 0, True, 0.55), (0x25B6, -90, True, 0.86),
                           (0x25BC, 180, True, 0.86), (0x25BE, 180, True, 0.55), (0x25BD, 180, False, 0.86), (0x25C0, 90, True, 0.86)]:
    def _f(P, rot=rot, solid=solid, sc=sc):
        pts = _tri(P, rot, sc)
        return filled_poly(P, pts) if solid else [poly(pts)]
    sym(uv)(_f)


def _diamond(P, scale=0.86):
    s = 628 * scale - math.sqrt(2) * (P.W - 72); cy = P.cap / 2             # as large in every weight
    return [(s / 2, cy + s / 2), (s, cy), (s / 2, cy - s / 2), (0, cy)]


@sym(0x25C7)
def g_whitediamond(P):
    return [poly(_diamond(P))]


@sym(0x25C6)
def g_blackdiamond(P):
    return filled_poly(P, _diamond(P))


@sym(0x25CB, "R", "R")
def g_whitecircle(P):
    r = (ROUND - P.W) / 2
    return [circle(r, P.cap / 2, r)]


@sym(0x25CF, "R", "R")
def g_blackcircle(P):
    r = (ROUND - P.W) / 2; cy = P.cap / 2
    return [circle(r, cy, r), disc(r, cy, r)]


@sym(0x25CC, "R", "R")
def g_dottedcircle(P):
    b, t, s = box(P); r = s * 0.42; cy = (t + b) / 2
    return [Dot(r + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)), P.w * 1.0) for a in range(0, 360, 30)]


@sym(0x25D0, "R", "R")
def g_circlelefthalfblack(P):
    r = (ROUND - P.W) / 2; cy = P.cap / 2
    c = r - P.w                                            # black edge sits exactly on the centre line
    fill = [arc(c, cy, (r - P.w) * f, (r - P.w) * f, 90, 270) for f in (0.9, 0.68, 0.46, 0.24)]   # stays inside the ring
    return [circle(r, cy, r), S(c, cy + r - P.w).L(c, cy - r + P.w)] + fill


@sym(0x2500, "N", "N")
def g_boxhoriz(P):
    y = ax(P)
    return [S(0, y).L(P.nw * 1.0, y)]


@sym(0x2501, "N", "N")
def g_boxhorizheavy(P):
    y = ax(P)
    return [S(0, y).L(P.nw * 1.0, y)]          # one stroke, drawn heavier (WSCALE in extras)


@sym(0x275A, "S", "S")
def g_heavyverticalbar(P):
    return [S(0, P.cap - P.w).L(0, P.w)]       # one stroke, drawn heavier (WSCALE in extras)


@sym(0x29C9)
def g_twojoinedsquares(P):
    b, t, s = box(P); s *= 0.66; y0 = b + (t - b - s) / 2 - s * 0.15
    return [poly([(0, y0), (s, y0), (s, y0 + s), (0, y0 + s)]),
            poly([(s * 0.4, y0 + s * 0.4), (s * 1.4, y0 + s * 0.4), (s * 1.4, y0 + s * 1.4), (s * 0.4, y0 + s * 1.4)])]


@sym(0x26F6)
def g_squarefourcorners(P):
    b, t, s = box(P); s *= 0.86; y0 = (t + b) / 2 - s / 2; c = s * 0.30
    return [S(0, y0 + c).L(0, y0).L(c, y0), S(s - c, y0).L(s, y0).L(s, y0 + c),
            S(s, y0 + s - c).L(s, y0 + s).L(s - c, y0 + s), S(c, y0 + s).L(0, y0 + s).L(0, y0 + s - c)]


# ---------------------------------------------------------------- UI symbols
@sym(0x2713)
def g_check(P):
    b, t, s = box(P); s *= 0.80
    return [S(0, b + s * 0.45).L(s * 0.32, b + s * 0.10).L(s, b + s * 0.95)]


@sym(0x2717)
def g_ballotx(P):
    b, t, s = box(P); s *= 0.70; y0 = b + (t - b - s) / 2
    return [S(0, y0).C(s * 0.4, y0 + s * 0.35, s * 0.6, y0 + s * 0.65, s, y0 + s), S(s * 0.1, y0 + s).L(s * 0.9, y0)]


@sym(0x2715)
def g_multiplyx(P):
    b, t, s = box(P); s *= 0.66; y0 = b + (t - b - s) / 2
    return [S(0, y0).L(s, y0 + s), S(0, y0 + s).L(s, y0)]


@sym(0x2716)
def g_heavymultiplyx(P):
    b, t, s = box(P); s *= 0.66; y0 = b + (t - b - s) / 2
    return [S(0, y0).L(s, y0 + s), S(0, y0 + s).L(s, y0)]     # one X, drawn heavier (WSCALE in extras)


def _star(P, n=5, inner=0.42, scale=0.92):
    b, t, s = box(P); s *= scale; cy = (t + b) / 2 - s * 0.03; r = s * 0.52
    pts = []
    for i in range(2 * n):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(90 + i * 180 / n)
        pts.append((s / 2 + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


@sym(0x2606)
def g_whitestar(P):
    return [poly(_star(P, scale=0.92 * bolder(P)))]


@sym(0x2605)
def g_blackstar(P):
    return filled_poly(P, _star(P))


@sym(0x2726)
def g_blackfourpointedstar(P):
    return filled_poly(P, _star(P, 4, 0.30, 0.86))


@sym(0x26A0)
def g_warning(P):
    from extras import wscale
    b, t, s = box(P); s *= 0.98; y0 = b
    pts = [(0, y0), (s, y0), (s / 2, y0 + s * 0.88)]
    room = getattr(P, "mono_room", None)
    w = P.W * wscale("uni26A0", P.W, mono=bool(room)) / 2   # the stroke this symbol is really drawn with (capped)
    g = max(P.xh * 0.08, 0.9 * w)                           # clear gap, as clear() for that stroke
    rd = min(w, 36) * 0.95
    if room:                                               # Mono: narrower triangle at every weight
        g *= 0.7; rd *= 0.8                                 # Mono's narrow heavy triangle: a smaller, tighter mark
    sx = min(1.0, (room - P.W) / s) if room else 1.0        # Mono squeezes the triangle to fit the cell
    yd = y0 + w + g * 1.2 + rd                              # dot: a clear gap above the base at every weight
    yb = yd + rd + g + w                                    # stem starts a clear gap above the dot
    # the stem stops where the inside of the triangle is still a clear gap wider than the stem on each side
    top = y0 + s * 0.88 * (1 - 2 * (2.15 * w + g * 0.5) / (sx * s)) - w   # sides slope away: half a gap is enough
    yt = max(yb + s * (0.05 if room else 0.07), min(yb + s * 0.15, top))
    return [poly(pts), S(s / 2, yt).L(s / 2, yb), Dot(s / 2, yd, rd)]   # mark low, big gap under the tip


@sym(0x2691)
def g_flag(P):
    b, t, s = box(P)
    return [S(0, b).L(0, t - s * 0.21), poly([(0, t), (s * 0.75, t - s * 0.20), (0, t - s * 0.42)])]     # the flag's own edge carries the pole on to the top


@sym(0x270E)
def g_pencil(P):
    b, t, s = box(P); s *= 0.86; d = s * 0.15             # wider body (was 0.12)
    return [poly([(0, b), (d * 2.4, b + d * 0.5), (s, t - d * 1.4), (s - d * 1.4, t), (d * 0.5, b + d * 2.4)]),
            S(s - d * 3.0, t - d * 2.6).L(s - d * 1.6, t - d * 4.0)]     # one dividing line, well clear of the tip


@sym(0x2328)
def g_keyboard(P):
    b, t, s = box(P); w = s * 1.30; h = s * 0.66; y0 = b + (t - b - h) / 2
    out = [poly([(0, y0), (w, y0), (w, y0 + h), (0, y0 + h)])]
    for row, y in enumerate((y0 + h * 0.70, y0 + h * 0.47)):
        for i in range(3):                                # six smaller keys
            out.append(Dot(w * (0.27 + 0.23 * i), y, min(P.w, 40) * 0.75))
    out.append(S(w * 0.30, y0 + h * 0.24).L(w * 0.70, y0 + h * 0.24))
    return out


@sym(0x2302)
def g_house(P):
    b, t, s = box(P); s *= 0.9
    return [poly([(s * 0.12, b), (s * 0.12, b + s * 0.55), (s / 2, b + s * 0.95), (s * 0.88, b + s * 0.55), (s * 0.88, b)])]


def _clock(P, extra):
    b, t, s = box(P); r = s * 0.42; cy = (t + b) / 2 - s * 0.04
    out = [circle(r, cy, r), S(r, cy + r * 0.55).L(r, cy).L(r + r * 0.40, cy - r * 0.25)]
    return out + extra(r, cy, s)


@sym(0x23F1)
def g_stopwatch(P):
    return _clock(P, lambda r, cy, s: [S(r, cy + r).L(r, cy + r * 1.28), S(r * 0.7, cy + r * 1.28).L(r * 1.3, cy + r * 1.28)])


@sym(0x23F0)
def g_alarmclock(P):
    return _clock(P, lambda r, cy, s: (lambda e: [arc(r * 0.25, cy + r * 0.95, e, e, 100, 220), arc(r * 1.75, cy + r * 0.95, e, e, -40, 80)])(max(r * 0.30, P.w * 1.1)))


@sym(0x23F3)
def g_hourglass(P):
    b, t, s = box(P); w = s * 0.62
    return [S(0, t).L(w, t), S(0, b).L(w, b), S(w * 0.08, t).L(w * 0.92, b), S(w * 0.92, t).L(w * 0.08, b)]


def _sun(P, rays_out=1.0, solid=False):
    b, t, s = box(P); cy = (t + b) / 2; r = s * (0.20 if solid else 0.23); cx = s * 0.5   # ☼: a roomier middle
    out = [circle(cx, cy, r)] + ([disc(cx, cy, r)] if solid else [])                   # ☀: filled to the ring
    for i in range(8):
        a = math.radians(i * 45); r0 = 1.8 if solid else 1.55     # ☀: rays start further out, clear of the disc
        out.append(S(cx + r * r0 * math.cos(a), cy + r * r0 * math.sin(a)).L(cx + r * 2.25 * rays_out * math.cos(a), cy + r * 2.25 * rays_out * math.sin(a)))
    return out


@sym(0x2600)
def g_sun(P):
    return _sun(P, solid=True)         # ☀ black sun: solid disc; ☼ stays outlined


@sym(0x263C)
def g_sunrays(P):
    return _sun(P, 0.9)


@sym(0x2601)
def g_cloud(P):
    """Three puffs on a flat foot. It takes little of the added weight in bold (SYM_CAP): the points where two puffs meet would grow into stubs in the empty middle."""
    b, t, s = box(P); w = s * 1.15; y0 = b + s * 0.22
    puffs = [(w * 0.18, y0 + s * 0.18, w * 0.17, s * 0.18), (w * 0.44, y0 + s * 0.31, w * 0.25, s * 0.29), (w * 0.80, y0 + s * 0.20, w * 0.18, s * 0.20)]
    a, m, z = puffs; p, q = _cross(a, m), _cross(m, z); at = lambda e, xy: math.degrees(math.atan2((xy[1] - e[1]) / e[3], (xy[0] - e[0]) / e[2]))
    out = [S(a[0], y0).L(z[0], y0), arc(*a, at(a, p), 270), arc(*m, at(m, q), at(m, p)), arc(*z, -90, at(z, q))]      # each puff starts where the last one ends
    return out


def _cross(e, f):
    """The upper point where two ellipses (cx, cy, rx, ry) meet, e left of f."""
    a, b = 0.0, 180.0                                    # along e, from its right side, inside f, to its left side, outside it
    for _ in range(50):
        t = math.radians((a + b) / 2); x, y = e[0] + e[2] * math.cos(t), e[1] + e[3] * math.sin(t)
        if ((x - f[0]) / f[2]) ** 2 + ((y - f[1]) / f[3]) ** 2 < 1:
            a = (a + b) / 2
        else:
            b = (a + b) / 2
    return x, y


def _heart(P, scale=0.9):
    b, t, s = box(P); s *= scale; y0 = b + s * 0.05
    return [(s / 2, y0), (s * 0.08, y0 + s * 0.48), (s * 0.06, y0 + s * 0.72), (s * 0.18, y0 + s * 0.88), (s * 0.36, y0 + s * 0.88),
            (s / 2, y0 + s * 0.74), (s * 0.64, y0 + s * 0.88), (s * 0.82, y0 + s * 0.88), (s * 0.94, y0 + s * 0.72), (s * 0.92, y0 + s * 0.48)]


@sym(0x2665)
def g_heart(P):
    return filled_poly(P, _heart(P))


@sym(0x2764)
def g_heavyheart(P):
    return filled_poly(P, _heart(P, 1.06))     # ❤ larger and fuller than ♥


@sym(0x266A)
def g_eighthnote(P):
    b, t, s = box(P); r = s * 0.17
    return [Dot(r, b + r, r), S(r * 1.85, b + r).L(r * 1.85, t).C(r * 2.2, t - s * 0.25, r * 3.6, t - s * 0.25, r * 3.4, t - s * 0.55)]


@sym(0x26A1)
def g_lightning(P):
    b, t, s = box(P); s *= 0.95
    return filled_poly(P, [(s * 0.62, t), (s * 0.18, b + s * 0.42), (s * 0.48, b + s * 0.42), (s * 0.32, b), (s * 0.82, b + s * 0.58), (s * 0.52, b + s * 0.58)])


@sym(0x2709)
def g_envelope(P):
    b, t, s = box(P); s *= bolder(P); w = s * 1.25; h = s * 0.72; y0 = b + (t - b - h) / 2
    return [poly([(0, y0), (w, y0), (w, y0 + h), (0, y0 + h)]), S(0, y0 + h).L(w / 2, y0 + h * 0.42).L(w, y0 + h)]


# ---------------------------------------------------------------- circled numbers ①–⑳
_FIGN = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def _circled(n):
    def fn(P):
        import glyphs as g
        from extras import circled_stroke
        digits = [int(c) for c in str(n)]
        b, t, s = box(P); cy = (t + b) / 2
        r = s * 0.62                                          # one size and ring for all twenty (was 0.55)
        rx = r
        room = getattr(P, "mono_room", None)                  # Mono: full height, as wide as the cell allows
        if room:
            rx = min(r, (room - min(P.W, 66)) / 2)
        cx = rx
        out = [ring(cx, cy, rx, r, 2.0)]
        sw = P.W * circled_stroke(n, bool(room), P.W)         # the stroke these digits will be drawn with
        sc = 0.50 if len(digits) == 1 else 0.52
        widths, parts = [], []
        for d in digits:
            st, _, _ = g.G[_FIGN[d]][1](P)
            xs = []
            for x in st:
                if isinstance(x, Dot):
                    xs += [x.x - x.r, x.x + x.r]
                else:
                    rb = x.p.computeTightBounds(); xs += [rb.left(), rb.right()]
            widths.append((min(xs), max(xs))); parts.append(st)
        sx = sc if len(digits) == 1 else sc * 0.80              # two digits: less squeezed (was 0.66)
        gap = max(P.nw * 0.06, sw + clear(P) * 0.9) if len(digits) > 1 else 0   # digits never touch each other
        nat = sum(w1 - w0 for w0, w1 in widths)
        inner = 2 * rx - 2 * sw - 2 * clear(P)                # centreline room inside the ring, with a clear gap
        if nat * sx + gap > inner:
            sx = max(0.15, (inner - gap) / nat)               # narrower digits...
            if len(digits) > 1 and sx < sc * 0.72:
                sc = sx / 0.72                                # ...but never squeezed past 0.72: smaller instead, so 0 stays open
        total = nat * sx + gap
        x = cx - total / 2
        for (w0, w1), st in zip(widths, parts):
            out += xform(st, sx, sc, x - w0 * sx, cy - P.cap * sc / 2)
            x += (w1 - w0) * sx + gap
        return out
    return fn


for i in range(1, 21):
    sym(0x2460 + i - 1, "R", "R")(_circled(i))
