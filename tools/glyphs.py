"""Arbux glyph skeletons (original designs, centre-line construction).

Each function takes a parameter set P and returns (strokes, left_side, right_side)
where side is one of 'S' straight, 'R' round, 'D' diagonal, 'O' open.
"""
import math
import skia
from skeleton import S, Dot, ring, _se


class P:
    def __init__(self, **kw):
        # defaults: a soft humanist regular
        self.W = 86
        self.wght = 400        # the font's weight, for shapes that are not strokes (solid.py)
        self.xh = 530
        self.cap = 700
        self.asc = 750
        self.desc = -210
        self.ov = 0            # curves end on the line, like flat letters: a dip showed on screen (Roger, 2026-12-29). It was 10
        self.nw = 300          # n stem-to-stem centre distance
        self.capw = 380        # base cap width
        self.n = 2.2           # superellipse exponent (2 = ellipse, higher = squarer)
        self.arch_t0 = 165     # where arches branch off stems
        self.arch_ya = 0.42    # height (x xh) of the arch centre
        self.eight = "stacked" # stacked | cross | square
        self.q_form = "auto"    # auto (features.py picks) | foot | plain
        self.a_form = "auto"    # auto: features.py picks per character (tail | single | double)
        self.zero = "slash"    # slash | dot
        self.spurs = False     # dyslexia b/d p/q differentiation
        self.sb = 62           # sidebearing for straight sides
        self.track = 0
        self.optical = False
        self.air = 0           # stroke taken off small bold: gaps stay as wide as for the full stroke, so they open up
        self.__dict__.update(kw)

    @property
    def w(self):
        return self.W / 2


def mirror_x(strokes, cx):
    m = skia.Matrix(); m.setScale(-1, 1, cx, 0)
    out = []
    for s in strokes:
        if isinstance(s, Dot):
            out.append(Dot(2 * cx - s.x, s.y, s.r))
        else:
            s.p.transform(m); s.cut = -getattr(s, "cut", 0.0)
            out.append(s)
    return out


def rotate180(strokes, cx, cy):
    m = skia.Matrix(); m.setRotate(180, cx, cy)
    out = []
    for s in strokes:
        if isinstance(s, Dot):
            out.append(Dot(2 * cx - s.x, 2 * cy - s.y, s.r))
        else:
            s.p.transform(m); s.flush = -getattr(s, "flush", 0)
            out.append(s)
    return out


G = {}


def glyph(name, uni):
    def deco(fn):
        G[name] = (uni, fn)
        return fn
    return deco


# ---------------------------------------------------------------- helpers
def m(P):
    w = P.w
    return dict(w=w, B=w, X=P.xh - w, Cc=P.cap - w, A=P.asc - w, D=P.desc + w,
                cy=P.xh / 2, ry=P.xh / 2 - w + P.ov, ov=P.ov)


def arch(P, x0, nw, top, ya=None):
    """Arch branching from a stem at x0 and dropping into a stem at x0+nw."""
    ya = P.xh * P.arch_ya if ya is None else ya
    rx = nw / 2
    ry = top + P.ov - ya
    s = S(*_se(x0 + rx, ya, rx, ry, math.radians(P.arch_t0), P.n))
    s.arc(x0 + rx, ya, rx, ry, P.arch_t0, 0, P.n, join=False)
    s.L(x0 + nw, P.w)
    return s


# A bowl is a whole ring that runs down the middle of its stem, so its inside edge meets the stem without a corner.
# Ends that stopped 30 degrees short left knobs where bowl met stem in d g a q b p (Roger, 2026-12-22); 12 degrees
# short still left bumps in large letters (issue 183).
def bowl_right(P, x0, top, bottom, rx):
    """Bowl attached on the right of a stem at x0 (b, p)."""
    cy = (top + bottom) / 2
    ry = (top - bottom) / 2 + P.ov
    return ring(x0 + rx, cy, rx, ry, P.n)


def bowl_left(P, xs, top, bottom, rx):
    """Bowl attached on the left of a stem at xs (d, q, a, g)."""
    cy = (top + bottom) / 2
    ry = (top - bottom) / 2 + P.ov
    return ring(xs - rx, cy, rx, ry, P.n)


def foot_tail(s, x, y_from, r, P, line=None):
    """Continue a vertical stroke at x down into a right-curving tail. line: the middle of a stroke that stands on it, the baseline unless given.
    The foot stands on the line, as h does: it is too small and one-sided to look short there, and past it t looked lower than h (Roger, 2026-12-29)."""
    y = (P.w if line is None else line) + r
    s.L(x, y)
    s.arc(x + r, y, r, r, 180, 285, 2.0)
    return s


def into_stem(x0, y0, x, y, xs=0):
    """Straight stroke from (x0, y0) through (x, y), on to the middle of the stem at xs, so its end stays hidden in there."""
    return S(x0, y0).L(xs, y0 + (y - y0) * (xs - x0) / (x - x0))


def on_line(s, x):
    """The point at x on a straight stroke. A stroke that starts there has its end hidden in it."""
    a, b = s.p.getPoint(0), s.p.getPoint(1)
    return x, a.y() + (b.y() - a.y()) * (x - a.x()) / (b.x() - a.x())


# ---------------------------------------------------------------- lowercase
@glyph("o", 0x6F)
def g_o(P):
    k = m(P); rx = P.nw * 0.53
    return [ring(rx, k["cy"], rx, k["ry"], P.n)], "R", "R"


@glyph("n", 0x6E)
def g_n(P):
    k = m(P)
    return [S(0, k["B"]).L(0, k["X"]), arch(P, 0, P.nw, k["X"])], "S", "S"


@glyph("h", 0x68)
def g_h(P):
    k = m(P)
    return [S(0, k["B"]).L(0, k["A"]), arch(P, 0, P.nw, k["X"])], "S", "S"


@glyph("m", 0x6D)
def g_m(P):
    k = m(P); nm = P.nw * 0.80
    return [S(0, k["B"]).L(0, k["X"]), arch(P, 0, nm, k["X"]),
            arch(P, nm, nm, k["X"])], "S", "S"


@glyph("r", 0x72)
def g_r(P):
    k = m(P); rx = P.nw * 0.45; ya = P.xh * P.arch_ya
    ry = k["X"] + P.ov - ya
    s = S(*_se(rx, ya, rx, ry, math.radians(P.arch_t0), P.n))
    s.arc(rx, ya, rx, ry, P.arch_t0, 62, P.n, join=False)
    return [S(0, k["B"]).L(0, k["X"]), s], "S", "O"


@glyph("u", 0x75)
def g_u(P):
    k = m(P); nw = P.nw
    s = rotate180([arch(P, 0, nw, k["X"])], nw / 2, P.xh / 2)
    return [S(nw, k["X"]).L(nw, k["B"])] + s, "S", "S"


@glyph("b", 0x62)
def g_b(P):
    k = m(P); rx = P.nw * 0.53
    st = S(0, k["A"]).L(0, k["B"])
    return [st, bowl_right(P, 0, k["X"], k["B"], rx)], "S", "R"


@glyph("p", 0x70)
def g_p(P):
    k = m(P); rx = P.nw * 0.53
    return [S(0, k["X"]).L(0, k["D"]), bowl_right(P, 0, k["X"], k["B"], rx)], "S", "R"


@glyph("d", 0x64)
def g_d(P):
    k = m(P); rx = P.nw * 0.53; xs = 2 * rx
    st = S(xs, k["A"])
    if P.spurs:
        foot_tail(st, xs, None, max(P.nw * 0.26, P.w * 1.9), P)     # wider in bold, so that the inside stays round when it leans
    else:
        st.L(xs, k["B"])
    return [st, bowl_left(P, xs, k["X"], k["B"], rx)], "R", "D" if P.spurs else "S"


@glyph("q", 0x71)
def g_q(P):
    k = m(P); rx = P.nw * 0.53; xs = 2 * rx
    st = S(xs, k["X"]).L(xs, k["D"])
    bowl = bowl_left(P, xs, k["X"], k["B"], rx)
    if P.q_form != "foot": return [st, bowl], "R", "S"        # small copies (ⓠ) and letters that add to the stem (ɋ ꝗ)
    return [st, bowl, flick(P, xs, k["D"])], "R", "N"


def flick(P, xs, D):
    """The flick of q: up at 45 degrees from the foot of its stem, which tells q from a, g and p (Roger, 2026-12-29: a sharp point, and
    a little air between flick and stem, "enough but no more at any size/thickness"). So the air is set, not the length: flick and
    stem stand apart by `air` at the flick's end. In bold the flick is lighter than the stem, or the short tail has no room for air."""
    h = P.w; mono = getattr(P, "mono_room", None)
    t = min(h, 36 + max(0, h - 36) * 0.25)                    # half its stroke
    r = min(h, 36)                                            # the corner of the stem's foot, which its lower edge leaves smoothly
    air = max(P.xh * 0.095, P.W * (0.42 if mono else 0.75 * min(1, P.nw / 410))) * (1.3 if P.asc >= 775 else 1)      # less where the letter is narrow, more in the small-size designs
    n = math.sqrt(0.5); at = t - 0.586 * r * t / h            # where the flick starts, along itself
    x0 = h - 0.586 * r + (at - t) * n; y0 = D - h + (at + t) * n; x1 = h + air
    f = min(1, (mono - P.W - x1) / xs) if mono else 1         # Mono squeezes q into its cell: the flick keeps its angle and its air
    out = S(xs + x0 / f, y0).L(xs + x1 / f, y0 + x1 - x0); out.wf = t / h
    return out


@glyph("a", 0x61)
def g_a(P):
    k = m(P)
    if P.a_form != "double":
        rx = P.nw * 0.52; xs = 2 * rx; st = S(xs, k["X"])      # a hair narrower than d q o: it keeps a further from o (docs/design-language.md)
        if P.a_form != "single":              # the foot of a dyslexia d, which tells a from o
            foot_tail(st, xs, None, max(P.nw * 0.26, P.w * 1.9), P)
        else:
            st.L(xs, k["B"])
        return [st, bowl_left(P, xs, k["X"], k["B"], rx)], "R", "S" if P.a_form == "single" else "D"
    b = getattr(P, "bold", 0.0)
    sa = P.nw * 0.90
    ya = P.xh * (0.58 + 0.03 * b)        # heavy strokes: lift the top arch to give the bowl room
    ry = k["X"] + P.ov - ya
    foot = getattr(P, "a_foot", k["B"])  # æ ends this stem inside its e
    top = S(sa, foot).L(sa, ya).arc(sa / 2, ya, sa / 2, ry, 0, 152, P.n, join=False)
    ybt = P.xh * (0.54 + 0.04 * b) - k["w"]
    rb = sa * 0.48
    cy = (ybt + k["B"] - P.ov) / 2
    bry = (ybt - (k["B"] - P.ov)) / 2
    bowl = S(sa, ybt).L(rb, ybt).arc(rb, cy, rb, bry, 90, 270, P.n, join=False)
    bowl.arc(rb, cy, sa - rb, bry, 270, 360, P.n, join=False)      # ends upright in the middle of the stem, so no edge shows inside
    return [top, bowl], "O", "S"


@glyph("g", 0x67)
def g_g(P):
    k = m(P); rx = P.nw * 0.53; xs = 2 * rx
    rg = P.nw * 0.48
    ry = P.xh * 0.33 - 0.85 * max(0.0, P.W - 66) - 36 * max(0.0, getattr(P, "bold", 0.0) - 1)    # heavy strokes: flatter hook, so its end stays clear of the bowl
    st = S(xs, k["X"]).L(xs, k["D"] - P.ov + ry)
    st.arc(xs - rg, k["D"] - P.ov + ry, rg, ry, 0, -158, 2.0, join=False)
    return [st, bowl_left(P, xs, k["X"], k["B"], rx)], "R", "S"


@glyph("c", 0x63)
def g_c(P):
    k = m(P); rx = P.nw * 0.50
    s = S(*_se(rx, k["cy"], rx, k["ry"], math.radians(46), P.n))
    s.arc(rx, k["cy"], rx, k["ry"], 46, 314, P.n, join=False)
    return [s], "R", "O"


@glyph("e", 0x65)
def g_e(P):
    k = m(P); rx = P.nw * 0.52
    b = getattr(P, "bold", 0.0)          # 0 at the text weight, 1 at the heaviest master
    ye, thin = P.xh * 0.52, 1 - 0.25 * b                    # a thinner bar in bold: a full one leaves the eye or the opening almost closed (Roger, 2026-12-31)
    y0 = ye - P.w * thin + P.w                              # the right side ends level with the underside of the bar
    yv = max(k["cy"] + P.xh * 0.04, y0 + 10 + 20 * b)       # and leaves it upright, so their corner is clean
    bar = S(rx - rx * 0.92, ye).L(2 * rx - P.w * 0.5 * b, ye); bar.wf = thin; bar.flush = -1
    s = S(2 * rx, y0).L(2 * rx, yv)
    s.arc(rx, yv, rx, k["cy"] + k["ry"] - yv, 0, 90, P.n, join=False)
    s.arc(rx, k["cy"], rx, k["ry"], 90, 270, P.n, join=False, k=8)              # to the lowest point, the same in every weight, so e stands on the line in between too
    end, reach = 332 - 21 * b, rx * (1.03 + 0.12 * b)      # up towards the bar with a clear gap; bold has less height for it, so there the leg reaches further sideways
    s.arc(rx, k["cy"], reach, k["ry"], 270, end, P.n, join=False, k=3)
    (x0, y0), (x1, y1) = (_se(0, 0, reach, k["ry"], math.radians(a), P.n) for a in (end - 1, end))
    s.cut = 0.5 * (90 - math.degrees(math.atan2(y1 - y0, x1 - x0)))             # its end faces halfway up (Roger, 2026-12-31: as if it returned to the bar)
    return [bar, s], "R", "O"


@glyph("s", 0x73)
def g_s(P):
    return s_shape(P, P.nw * 0.86, m(P)["X"], m(P)["B"]), "O", "O"


FINER = 0.12         # how much thinner s is than the other letters in ExtraBold, past the stroke of Bold: its two gaps would close at 16px (tools/qa_small.py)


def s_shape(P, sw, top, bot):
    finer = FINER * max(0.0, heavy(P) - 1) / 0.36; fine = P.w * finer; top += fine; bot -= fine
    ym = (top + bot) / 2 + (top - bot) * 0.03
    ryU = (top + P.ov - ym) / 2; yU = ym + ryU
    ryL = (ym - (bot - P.ov)) / 2; yL = ym - ryL
    rxU = sw / 2 * 0.90; rxL = sw / 2
    cx = sw / 2
    s = S(*_se(cx, yU, rxU, ryU, math.radians(32), P.n))
    s.arc(cx, yU, rxU, ryU, 32, 270, P.n, join=False)
    s.arc(cx, yL, rxL, ryL, 90, -148, P.n)
    m = skia.Matrix(); m.setSkew(0.05, 0, 0, (top + bot) / 2); s.p.transform(m)          # the top is narrower and open on the right: without this it looks pushed to the left
    # (Roger, 2026-12-31). More would pinch the inside of the turns in bold italic
    s.wf, s.fine = 1 - finer, fine
    return [s]


@glyph("f", 0x66)
def g_f(P):
    k = m(P); x0 = P.nw * 0.24; rf = P.nw * 0.36
    s = S(x0, k["B"]).L(x0, k["A"] - rf + P.ov)
    s.arc(x0 + rf, k["A"] - rf + P.ov, rf, rf, 180, 48, 2.0)
    yb = k["X"] - grow(P, 0.9)                 # bold: bar drops so it stays clear of the hook (Roger, B1)
    bar = S(0, yb).L(x0 + P.nw * 0.46, yb)
    return [s, bar], "O", "D"


@glyph("t", 0x74)
def g_t(P):
    k = m(P); x0 = P.nw * 0.22; rt = P.nw * 0.30
    s = S(x0, P.xh + P.xh * 0.20 - k["w"])
    foot_tail(s, x0, None, rt, P)
    yb = k["X"] - grow(P, 0.9)                 # bold: bar drops so it stays clear of the hook (Roger, B1)
    bar = S(0, yb).L(x0 + P.nw * 0.44, yb)
    return [s, bar], "O", "D"


@glyph("l", 0x6C)
def g_l(P):
    k = m(P); rt = P.nw * 0.30
    s = S(0, k["A"])
    foot_tail(s, 0, None, rt, P)
    return [s], "S", "O"


def idot(P, x):
    """The i/j dot: clearly bigger than the stroke and well clear of the stem (Roger: dot was hard
    to see on its own at every zoom), with a floor so light weights still get a visible dot."""
    r = max(P.w * 1.45, P.xh * 0.058)
    gap = P.xh * 0.09 + P.W * 0.45
    return Dot(x, P.xh + gap + r, r)


@glyph("i", 0x69)
def g_i(P):
    k = m(P)
    return [S(0, k["B"]).L(0, k["X"]), idot(P, 0)], "S", "S"


@glyph("j", 0x6A)
def g_j(P):
    k = m(P); rj = P.nw * 0.32; ry = P.xh * 0.26
    s = S(0, k["X"]).L(0, k["D"] - P.ov + ry)
    s.arc(-rj, k["D"] - P.ov + ry, rj, ry, 0, -150, 2.0, join=False)
    return [s, idot(P, 0)], "N", "S"


@glyph("k", 0x6B)
def g_k(P):
    k = m(P); kw = P.nw * 0.92
    arm = into_stem(kw, k["X"], k["w"] * 0.4, P.xh * 0.34)
    leg = S(*on_line(arm, kw * 0.36)).L(kw * 1.02, k["B"])
    return [S(0, k["B"]).L(0, k["A"]), arm, leg], "S", "D"


@glyph("v", 0x76)
def g_v(P):
    k = m(P); vw = P.nw * 1.06
    return [S(0, k["X"]).L(vw / 2, k["B"]).L(vw, k["X"])], "D", "D"


@glyph("w", 0x77)
def g_w(P):
    k = m(P); ww = P.nw * 1.62
    return [S(0, k["X"]).L(ww * 0.25, k["B"]).L(ww * 0.5, k["X"] * 0.86)
            .L(ww * 0.75, k["B"]).L(ww, k["X"])], "D", "D"


@glyph("x", 0x78)
def g_x(P):
    k = m(P); xw = P.nw * 0.98
    return [S(0, k["X"]).L(xw, k["B"]), S(xw, k["X"]).L(0, k["B"])], "D", "D"


@glyph("y", 0x79)
def g_y(P):
    k = m(P); yw = P.nw * 1.06
    ex, ey = yw * 0.40, k["D"] + P.xh * 0.14
    f = (k["X"] - k["B"]) / (k["X"] - ey)
    jx = yw - f * (yw - ex)
    right = S(yw, k["X"]).L(ex, ey).C(ex - yw * 0.06, k["D"] + P.xh * 0.02,
                                      yw * 0.20, k["D"], yw * 0.02, k["D"])
    left = S(0, k["X"]).L(jx, k["B"])
    return [left, right], "D", "D"


@glyph("z", 0x7A)
def g_z(P):
    k = m(P); zw = P.nw * 0.90
    return [S(0, k["X"]).L(zw, k["X"]).L(0, k["B"]).L(zw, k["B"])], "D", "D"


# ---------------------------------------------------------------- capitals
def cm(P):
    w = P.w
    return dict(w=w, B=w, C=P.cap - w, cy=P.cap / 2, ry=P.cap / 2 - w + P.ov)


@glyph("A", 0x41)
def g_A(P):
    k = cm(P); aw = P.capw * 1.18; yb = P.cap * 0.30
    f = (yb - k["B"]) / (k["C"] - k["B"])
    return [S(0, k["B"]).L(aw / 2, k["C"]).L(aw, k["B"]),
            S(aw / 2 * f, yb).L(aw - aw / 2 * f, yb)], "D", "D"


def cap_bowl(P, x_in, top, bot, rx):
    cy = (top + bot) / 2; ry = (top - bot) / 2
    return S(0, top).L(x_in, top).arc(x_in, cy, rx, ry, 90, -90, P.n).L(0, bot)


@glyph("B", 0x42)
def g_B(P):
    k = cm(P); bw = P.capw * 0.92; ym = P.cap * 0.54
    return [S(0, k["B"]).L(0, k["C"]), cap_bowl(P, bw * 0.52, k["C"], ym, bw * 0.40),
            cap_bowl(P, bw * 0.55, ym, k["B"], bw * 0.45)], "S", "R"


@glyph("C", 0x43)
def g_C(P):
    k = cm(P); rx = P.capw * 0.60
    s = S(*_se(rx, k["cy"], rx, k["ry"], math.radians(46), P.n))
    s.arc(rx, k["cy"], rx, k["ry"], 46, 314, P.n, join=False)
    return [s], "R", "O"


@glyph("D", 0x44)
def g_D(P):
    k = cm(P); dw = P.capw * 1.10
    return [S(0, k["B"]).L(0, k["C"]),
            cap_bowl(P, dw * 0.40, k["C"], k["B"], dw * 0.60)], "S", "R"


@glyph("E", 0x45)
def g_E(P):
    k = cm(P); ew = P.capw * 0.74
    return [S(ew, k["C"]).L(0, k["C"]).L(0, k["B"]).L(ew, k["B"]),
            S(0, P.cap * 0.52).L(ew * 0.88, P.cap * 0.52)], "S", "O"


@glyph("F", 0x46)
def g_F(P):
    k = cm(P); ew = P.capw * 0.72
    return [S(ew, k["C"]).L(0, k["C"]).L(0, k["B"]),
            S(0, P.cap * 0.50).L(ew * 0.88, P.cap * 0.50)], "S", "O"


@glyph("G", 0x47)
def g_G(P):
    k = cm(P); rx = P.capw * 0.62
    s = S(*_se(rx, k["cy"], rx, k["ry"], math.radians(46), P.n))
    s.arc(rx, k["cy"], rx, k["ry"], 46, 270, P.n, join=False)
    y = P.cap * 0.45; yv = y - P.cap * 0.03                 # the lower right turns fully upright before the bar
    s.arc(rx, yv, rx * 0.97, yv - (k["cy"] - k["ry"]), 270, 360, P.n, join=False)
    s.L(rx * 1.97, y).L(rx * 1.08, y)
    return [s], "R", "S"


@glyph("H", 0x48)
def g_H(P):
    k = cm(P); hw = P.capw * 0.98
    return [S(0, k["B"]).L(0, k["C"]), S(hw, k["B"]).L(hw, k["C"]),
            S(0, P.cap * 0.52).L(hw, P.cap * 0.52)], "S", "S"


@glyph("I", 0x49)
def g_I(P):
    k = cm(P); iw = P.capw * 0.20
    return [S(0, k["B"]).L(0, k["C"]), S(-iw, k["C"]).L(iw, k["C"]),
            S(-iw, k["B"]).L(iw, k["B"])], "S", "S"


@glyph("J", 0x4A)
def g_J(P):
    k = cm(P); jx = P.capw * 0.56; rx = jx * 0.52; ry = P.cap * 0.24
    s = S(jx, k["C"]).L(jx, k["B"] - P.ov + ry)
    s.arc(jx - rx, k["B"] - P.ov + ry, rx, ry, 0, -162, 2.0, join=False)
    return [s], "O", "S"


@glyph("K", 0x4B)
def g_K(P):
    k = cm(P); kw = P.capw * 0.95
    arm = into_stem(kw, k["C"], k["w"] * 0.4, P.cap * 0.36)
    return [S(0, k["B"]).L(0, k["C"]), arm, S(*on_line(arm, kw * 0.34)).L(kw * 1.03, k["B"])], "S", "D"


@glyph("L", 0x4C)
def g_L(P):
    k = cm(P)
    return [S(0, k["C"]).L(0, k["B"]).L(P.capw * 0.72, k["B"])], "S", "O"


@glyph("M", 0x4D)
def g_M(P):
    k = cm(P); mw = P.capw * 1.26
    return [S(0, k["B"]).L(0, k["C"]).L(mw / 2, P.cap * 0.28).L(mw, k["C"]).L(mw, k["B"])], "S", "S"


@glyph("N", 0x4E)
def g_N(P):
    k = cm(P); nw = P.capw * 0.98
    return [S(0, k["B"]).L(0, k["C"]).L(nw, k["B"]).L(nw, k["C"])], "S", "S"


@glyph("O", 0x4F)
def g_O(P):
    k = cm(P); rx = P.capw * 0.64
    return [ring(rx, k["cy"], rx, k["ry"], P.n)], "R", "R"


@glyph("P", 0x50)
def g_P(P):
    k = cm(P); pw = P.capw * 0.92
    return [S(0, k["B"]).L(0, k["C"]), cap_bowl(P, pw * 0.50, k["C"], P.cap * 0.44, pw * 0.44)], "S", "R"


LEAN_45 = math.tan(math.radians(33)) + math.tan(math.radians(12))      # run for a drop of 1 that slanting by 12 degrees (bv.SLANT) turns into a 57 degree line


@glyph("Q", 0x51)
def g_Q(P):
    k = cm(P); rx = P.capw * 0.64
    # the leg runs at 45 degrees through the lower right of the bowl (Roger, 2026-12-28). Mono squeezes Q into its cell: drawn flatter, it still comes out at 45.
    # Italic: the leg turns by the same 12 degrees as the stems, to 57. Slanting alone gives only 52, so it is drawn a little steeper first
    s = LEAN_45 if getattr(P, "lean", False) else 1.0
    qx, qy = _se(rx, k["cy"], rx, k["ry"], math.radians(-45), P.n); part = getattr(P, "part", False)
    d = P.cap * 0.15 - (grow(P, 1.0) if part or getattr(P, "mono_room", None) else 0); end = k["B"] - P.cap * (0.0 if part else 0.07); f = 1.0      # inside a ring or brackets the leg stays short
    for _ in range(3 if getattr(P, "mono_room", None) and not part else 0):
        f = min(1.0, (P.mono_room - P.W) / max(2 * rx, qx + (qy - end) * s / f))
    return [ring(rx, k["cy"], rx, k["ry"], P.n), S(qx - d * s / f, qy + d).L(qx + (qy - end) * s / f, end)], "R", "R"


@glyph("R", 0x52)
def g_R(P):
    k = cm(P); pw = P.capw * 0.92; ym = P.cap * 0.46
    return [S(0, k["B"]).L(0, k["C"]), cap_bowl(P, pw * 0.50, k["C"], ym, pw * 0.44),
            S(pw * 0.48, ym).L(pw * 1.02, k["B"])], "S", "D"


@glyph("S", 0x53)
def g_S(P):
    k = cm(P)
    return s_shape(P, P.capw * 0.90, k["C"], k["B"]), "O", "O"


@glyph("T", 0x54)
def g_T(P):
    k = cm(P); tw = P.capw * 0.98
    return [S(0, k["C"]).L(tw, k["C"]), S(tw / 2, k["C"]).L(tw / 2, k["B"])], "O", "O"


@glyph("U", 0x55)
def g_U(P):
    k = cm(P); uw = P.capw * 0.98; yc = P.cap * 0.40
    ry = yc - (k["B"] - P.ov)
    return [S(0, k["C"]).L(0, yc).arc(uw / 2, yc, uw / 2, ry, 180, 360, P.n).L(uw, k["C"])], "S", "S"


@glyph("V", 0x56)
def g_V(P):
    k = cm(P); vw = P.capw * 1.12
    return [S(0, k["C"]).L(vw / 2, k["B"]).L(vw, k["C"])], "D", "D"


@glyph("W", 0x57)
def g_W(P):
    k = cm(P); ww = P.capw * 1.66
    return [S(0, k["C"]).L(ww * 0.24, k["B"]).L(ww * 0.5, k["C"] * 0.84)
            .L(ww * 0.76, k["B"]).L(ww, k["C"])], "D", "D"


@glyph("X", 0x58)
def g_X(P):
    k = cm(P); xw = P.capw * 1.02
    return [S(0, k["C"]).L(xw, k["B"]), S(xw, k["C"]).L(0, k["B"])], "D", "D"


@glyph("Y", 0x59)
def g_Y(P):
    k = cm(P); yw = P.capw * 1.04; yj = P.cap * 0.44
    return [S(0, k["C"]).L(yw / 2, yj).L(yw, k["C"]), S(yw / 2, yj).L(yw / 2, k["B"])], "D", "D"


@glyph("Z", 0x5A)
def g_Z(P):
    k = cm(P); zw = P.capw * 0.92
    return [S(0, k["C"]).L(zw, k["C"]).L(0, k["B"]).L(zw, k["B"])], "D", "D"


# ---------------------------------------------------------------- figures
def fw(P):
    return P.nw * 1.08


@glyph("zero", 0x30)
def g_0(P):
    k = cm(P); rx = fw(P) * 0.46
    if P.zero == "plain":
        rx = fw(P) * 0.437                                 # 420 wide in Regular: at 390 it looked thin beside a 2 (Roger, 2026-12-29). O is 613
        return [ring(rx, k["cy"], rx, k["ry"], 2.35)], "R", "R"
    if P.zero == "slash":
        rx = fw(P) * (0.42 - 0.06 * (0.0 if getattr(P, "part", False) else getattr(P, "bold", 0.0)))     # Mono 0 narrower than O, and more so in bold, where the slash fills in (O ≠ 0)
    out = [ring(rx, k["cy"], rx, k["ry"], P.n)]
    if P.zero == "dot":
        out.append(Dot(rx, k["cy"], k["w"] * 1.05))
    elif P.zero == "rslash":
        out.append(S(rx - rx * 0.40, P.cap * 0.68).L(rx + rx * 0.40, P.cap * 0.32))
    else:
        e = 1 - grow(P) * 0.003              # (option: longer slash in bold, O ≠ 0) heavy: shorter slash, so it stays clear of the ring (else 0 reads as Ø)
        out.append(S(rx - rx * 0.42 * e, P.cap * (0.5 - 0.20 * e)).L(rx + rx * 0.42 * e, P.cap * (0.5 + 0.20 * e)))
    return out, "R", "R"


@glyph("one", 0x31)
def g_1(P):
    k = cm(P); f = fw(P); x1 = f * 0.52
    fl = 0.42 if getattr(P, "mono_room", None) else 0.34    # option: Mono 1 longer flag (1 ≠ I)
    return [S(x1, k["B"]).L(x1, k["C"]).L(x1 - f * fl, k["C"] - P.cap * 0.22 * fl / 0.34),
            S(x1 - f * 0.34, k["B"]).L(x1 + f * 0.34, k["B"])], "O", "O"


def neck(s, x, y, x1, y1):
    """From the right side of a bowl, where it runs straight down, into the straight stroke through (x, y) to (x1, y1), without a corner."""
    f = (s.cur[0] - x1) / (x - x1)
    xc, yc = s.cur[0], y1 + (y - y1) * f                    # where the two directions cross
    d = (s.cur[1] - yc) / math.dist((xc, yc), (x1, y1))
    return s.turn(xc, yc, xc + (x1 - xc) * d, yc + (y1 - yc) * d).L(x1, y1)


@glyph("two", 0x32)
def g_2(P):
    k = cm(P); f = fw(P); cy = P.cap * 0.70; ry = k["C"] + P.ov - cy; rx = f * 0.47
    s = S(*_se(f * 0.49, cy, rx, ry, math.radians(158), P.n))
    s.arc(f * 0.49, cy, rx, ry, 158, 0, P.n, join=False)
    neck(s, *_se(f * 0.49, cy, rx, ry, math.radians(-18), P.n), 0, k["B"]).L(f, k["B"])
    return [s], "O", "O"


@glyph("three", 0x33)
def g_3(P):
    k = cm(P); f = fw(P); ym = P.cap * 0.55
    ryU = (k["C"] + P.ov - ym) / 2; ryL = (ym - (k["B"] - P.ov)) / 2
    yU, yL = ym + ryU, ym - ryL
    s = S(*_se(f * 0.48, yU, f * 0.44, ryU, math.radians(152), P.n))
    s.arc(f * 0.48, yU, f * 0.44, ryU, 152, -90, P.n, join=False)
    s.arc(f * 0.48, yL, f * 0.50, ryL, 90, -152, P.n)
    return [s], "O", "R"


@glyph("four", 0x34)
def g_4(P):
    """As wide as the 2, with a low bar: the weight sits low and the hole is large, or it looks shorter than the 2 (Roger, 2026-12-30)."""
    k = cm(P); f = fw(P); xs = f * 0.686; yb = P.cap * 0.23
    return [S(xs, k["B"]).L(xs, k["C"]).L(0, yb).L(f, yb)], "D", "O"


@glyph("five", 0x35)
def g_5(P):
    b = 0.0 if getattr(P, "part", False) else getattr(P, "bold", 0.0)      # bold: a higher bowl and a slightly longer flag, or 5 reads as S in small text
    k = cm(P); f = fw(P); cy = P.cap * (0.33 + 0.03 * b); ry = cy - (k["B"] - P.ov); rx = f * 0.50
    x, y = f * 0.08, cy + ry - f * 0.105       # the neck's foot, where the bowl sets off at the same angle in every weight
    s = S(f * (0.90 + 0.03 * b), k["C"]).L(f * (0.14 - 0.03 * b), k["C"]).L(x, y)
    s.C(x + f * 0.10, y + f * 0.075, f * 0.32, cy + ry, f * 0.48, cy + ry)
    s.arc(f * 0.48, cy, rx, ry, 90, -152, P.n, join=False)
    return [s], "O", "R"


@glyph("six", 0x36)
def g_6(P):
    k = cm(P); f = fw(P); cy = P.cap * 0.33; ry = cy - (k["B"] - P.ov); rx = f * 0.49
    bcy = (k["C"] + P.ov + k["B"] - P.ov) / 2; bry = (k["C"] - k["B"]) / 2 + P.ov
    s = S(*_se(rx, bcy, rx, bry, math.radians(58), P.n))
    s.arc(rx, bcy, rx, bry, 58, 180, P.n, join=False)
    s.L(rx - rx, cy)
    return [ring(rx, cy, rx, ry, P.n), s], "R", "R"


@glyph("seven", 0x37)
def g_7(P):
    k = cm(P); f = fw(P)
    return [S(0, k["C"]).L(f, k["C"]).L(f * 0.34, k["B"])], "O", "O"


@glyph("eight", 0x38)
def g_8(P):
    k = cm(P); f = fw(P); ym = P.cap * 0.56
    if P.eight == "cross":
        return [eight_cross(P, f, k)], "R", "R"
    if P.eight in ("square", "stacked"):
        ym = P.cap * 0.555                 # small top bowl, narrow waist: keeps 8 apart from B when small
        ne = 2.35 if P.eight == "square" else P.n
        ryU = (k["C"] + P.ov - ym) / 2; ryL = (ym - (k["B"] - P.ov)) / 2
        return [ring(f / 2, k["C"] + P.ov - ryU, f * (0.375 - (0 if getattr(P, "mono_room", None) else 0.05) * getattr(P, "bold", 0.0)), ryU, ne),   # option: narrower top bowl in bold (8 ≠ B)
                ring(f / 2, k["B"] - P.ov + ryL, f * 0.49, ryL, ne)], "R", "R"
    if False:
        ryU = ryL = 0
        return [ring(f / 2, k["C"] + P.ov - ryU, f * 0.44, ryU, P.n),
                ring(f / 2, k["B"] - P.ov + ryL, f * 0.48, ryL, P.n)], "R", "R"
    ryU = (k["C"] + P.ov - ym) / 2 + k["w"] * 0.5; ryL = (ym - (k["B"] - P.ov)) / 2 + k["w"] * 0.5
    return [ring(f / 2, k["C"] + P.ov - ryU, f * 0.41, ryU, P.n),
            ring(f / 2, k["B"] - P.ov + ryL, f * 0.50, ryL, P.n)], "R", "R"


@glyph("nine", 0x39)
def g_9(P):
    f = fw(P)
    st, l, r = g_6(P)
    return rotate180(st, f * 0.49, P.cap / 2), r, l


def eight_cross(P, f, k):
    """One continuous stroke that crosses at the waist (lemniscate-style 8)."""
    from skeleton import fit_curve
    ym = P.cap * 0.55
    bt = k["C"] + P.ov - ym
    bb = ym - (k["B"] - P.ov)
    at, ab = f * 0.84, f * 0.98

    def fn(t):
        s = math.sin(t)
        a = at if s >= 0 else ab
        b = bt if s >= 0 else bb
        return (f / 2 + a * math.sin(2 * t) / 2, ym + b * s)
    s = S(*fn(0))
    for seg in fit_curve(fn, 0, 2 * math.pi, 16):
        s.C(*seg[1], *seg[2], *seg[3])
    s.p.close()
    return s


# ---------------------------------------------------------------- punctuation
def pr(P):
    """Punctuation dot radius: clearly larger than the stroke, with a floor for light weights
    (Roger: full stop a little small)."""
    return max(P.w * 1.38, P.xh * 0.05)


def clear(P):
    """Smallest open space between two separate parts of a glyph (dot and stem, accent and letter, two marks).
    Grows with the stroke, so heavy weights keep their parts apart (tools/qa_separation.py checks it)."""
    return max(P.xh * 0.08, (P.W + P.air) * 0.45)


# The line box: hhea and typo ascender and descender of every Arbux font (1.405 em, no line gap). No letter or sign leaves it,
# so apps that clip text to the line (text fields, table cells, terminals) cut nothing off. Until 2026-12-28 it was 950, -250.
LINE_TOP, LINE_BOTTOM = 1075, -330


def heavy(P, most=1.36):
    """How bold the drawing is: 0 at Regular, 1 at a stroke of 128, 1.36 in ExtraBold."""
    return min(most, max(0.0, P.W - 72) / 56)


def grow(P, k=1.0):
    """Extra room for heavy weights: 0 at Regular (W 66) and lighter, k units per added unit of stroke."""
    return k * max(0.0, P.W + P.air - 66)


def pdot(P, x, y):
    return Dot(x, y, pr(P))


@glyph("period", 0x2E)
def g_period(P):
    r = pr(P)
    return [pdot(P, 0, r)], "S", "S"


def comma_strokes(P, y0):
    """A dot whose right side runs straight on into the tail, as one shape: the tail starts with its outer edge on the dot's edge."""
    b = heavy(P)                      # bold: a shorter, thinner tail on a slightly smaller dot (Roger, 2026-12-30: it hung low and heavy)
    r = comma_dot(P); t = 1 - 0.14 * b; d = 1 - 0.25 * b
    x, up = r - P.w * t, 0.25 + grow(P, 0.0035)                             # up: how far below the middle of the dot it starts, so that its end stays inside the dot
    if getattr(P, "lean", False):                            # italic: the dot stays round and the tail leans, so they touch lower down
        x, up = r * (1.035 - 0.015 * b) - P.w * t, 0.30 + 0.40 * b
    tail = S(x, y0 + r - P.w * up).C(x, y0 - r * 0.5 * d, x - r * 0.45, y0 - r * 1.6 * d, -r * 0.9, y0 - r * 2.4 * d); tail.wf = t
    return [Dot(0, y0 + r, r), tail]


def comma_dot(P):
    return pr(P) * (1 - 0.08 * heavy(P))


def high_comma(P):
    """The closing quote and the apostrophe: a comma whose top is level with the capitals (Roger, 2026-12-30)."""
    return comma_strokes(P, P.cap - 2 * comma_dot(P))


def quote_gap(P, k):
    """The air between the two marks of a double quote: k strokes up to Regular, and hardly more in bold, or they read as two single quotes
    (Roger, 2026-12-31, "Gap 110"; it was 161 in ExtraBold)."""
    return k * P.W if P.W <= 72 else k * 72 + (118 - k * 72) * min(1.0, (P.W - 72) / 76)


def pair_apart(P):
    """From one mark of a curly double quote to the other."""
    import varstroke as vs
    if P.W <= 72: return P.W * 2.6
    wide = lambda Q: (lambda b: b[2] - b[0])(vs.bounds(vs.slim_contours(comma_strokes(Q, 0), Q.W, regular=vs.corner(Q.W))))
    Q = type(P)(**dict(P.__dict__, W=72.0)); air = 72 * 2.6 - wide(Q)
    return wide(P) + air + (118 - air) * min(1.0, (P.W - 72) / 76)


def high_turned(P):
    """The opening quote: the closing one turned round, its top as high as that one's (Roger, 2026-12-30: it stood 87 to 146 units above it)."""
    import varstroke as vs
    st = comma_strokes(P, 0); low = vs.bounds(vs.slim_contours(st, P.W, regular=min(P.W, 72)))[1]
    return rotate180(st, 0, (P.cap + low) / 2)


@glyph("comma", 0x2C)
def g_comma(P):
    return comma_strokes(P, 0), "S", "S"


@glyph("colon", 0x3A)
def g_colon(P):
    r = pr(P)
    return [pdot(P, 0, r), pdot(P, 0, P.xh - r)], "S", "S"


@glyph("semicolon", 0x3B)
def g_semicolon(P):
    r = pr(P)
    r = comma_dot(P)
    return comma_strokes(P, 0) + [Dot(0, P.xh - r, r)], "S", "S"


@glyph("exclam", 0x21)
def g_exclam(P):
    k = cm(P); r = pr(P)
    return [S(0, k["C"]).L(0, max(P.cap * 0.32, 2 * r + clear(P) + P.w)), pdot(P, 0, r)], "S", "S"


@glyph("question", 0x3F)
def g_question(P):
    k = cm(P); qw = P.nw * 0.90; cy = P.cap * 0.72; ry = k["C"] + P.ov - cy; r = pr(P)
    s = S(*_se(qw / 2, cy, qw / 2, ry, math.radians(160), P.n))
    s.arc(qw / 2, cy, qw / 2, ry, 160, 0, P.n, join=False)
    y = max(P.cap * 0.32, 2 * r + clear(P) + P.w); h = cy - y
    s.C(qw, cy - h * 0.55, qw * 0.47, y + h * 0.55, qw * 0.47, y)
    return [s, pdot(P, qw * 0.47, r)], "O", "O"


@glyph("hyphen", 0x2D)
def g_hyphen(P):
    y = P.xh * 0.48
    return [S(0, y).L(P.nw * 0.62, y)], "O", "O"


@glyph("endash", 0x2013)
def g_endash(P):
    y = P.xh * 0.48
    return [S(0, y).L(P.nw * 1.5, y)], "O", "O"


@glyph("quotesingle", 0x27)
def g_qs(P):
    k = cm(P)
    return [S(0, k["C"]).L(0, P.cap * 0.70)], "S", "S"


@glyph("quotedbl", 0x22)
def g_qd(P):
    k = cm(P); d = P.W + quote_gap(P, 1.2)
    return [S(0, k["C"]).L(0, P.cap * 0.70), S(d, k["C"]).L(d, P.cap * 0.70)], "S", "S"


@glyph("quoteright", 0x2019)
def g_qr(P):
    return high_comma(P), "S", "S"


@glyph("parenleft", 0x28)
def g_pl(P):
    cy = P.cap * 0.38; ry = P.cap * 0.62; rx = P.nw * 0.55
    s = S(*_se(rx, cy, rx, ry, math.radians(112), 2.0))
    s.arc(rx, cy, rx, ry, 112, 248, 2.0, join=False)
    return [s], "R", "S"     # inner side spaced like a stem: "(T", "(j" were too tight


@glyph("parenright", 0x29)
def g_pr(P):
    st, l, r = g_pl(P)
    return mirror_x(st, P.nw * 0.3), r, l


SLASH = (-75, 775)       # it reaches as far below the figures as above them (Roger, 2026-12-31: beside one that only hung below, the 7 looked short)


@glyph("slash", 0x2F)
def g_slash(P):
    return [S(0, SLASH[0] + P.w).L(P.nw * 0.85, SLASH[1] - P.w)], "D", "D"


import accents  # noqa: E402  (registers accented + extra Western European letters)
import symbols  # noqa: E402  (punctuation, currency, maths, arrows, shapes, UI symbols)
import scripts  # noqa: E402  (Greek and Cyrillic)
import extras   # noqa: E402  (the rest of the agreed set: small figures, maths, accents, ẞ, more Cyrillic …)
import more_letters  # noqa: E402  (Unicode coverage: rest of Latin, IPA, archaic Greek, more Cyrillic, raised letters)
import more_latin  # noqa: E402  (Latin Extended-C, capitals of phonetic letters)
import more_marks  # noqa: E402  (combining accents, ancient Greek, mark anchors)
import more_phonetics  # noqa: E402  (phonetic extensions, dialect letters, raised phonetic letters)
import more_medieval  # noqa: E402  (Latin Extended-D, tone letters, encoded ligatures)
import more_cyrillic  # noqa: E402  (Cyrillic Extended, letters over letters, the rest of the accents)
import more_symbols  # noqa: E402  (punctuation, currency, arrows, maths)
import more_maths  # noqa: E402,F401  (maths A and B, supplemental operators)
import more_arrows  # noqa: E402,F401  (arrows A, B, C, block and dingbat arrows)
import more_shapes    # noqa: E402  (geometric shapes, stars, asterisks, crosses, ornaments)
import more_punctuation # noqa: E402  (Supplemental Punctuation, Ornamental Dingbats)
import more_technical   # noqa: E402  (technical and letter-like signs)
import more_pictures    # noqa: E402  (weather, chess, zodiac, planets, signs, hands)
import more_alphabets   # noqa: E402  (mathematical alphabets)
import more_ancient     # noqa: E402,F401  (ancient Greek numbers and music, Cyrillic Extended-D)
import more_alchemy     # noqa: E402,F401  (alchemical signs)
import more_tiles       # noqa: E402,F401  (mahjong tiles and dominoes)
import more_grid  # noqa: E402  (box drawing, blocks, braille)
import more_legacy  # noqa: E402,F401  (legacy computing: block pictures)
import more_enclosed  # noqa: E402,F401  (circled and squared letters, control pictures)
import more_music     # noqa: E402,F401  (musical notation)
import more_cards     # noqa: E402,F401  (playing cards)
import more_fullwidth  # noqa: E402,F401  (full-width letters and signs)
import more_dialect   # noqa: E402,F401  (letters and accents that Unicode added late)
import more_drawn     # noqa: E402,F401  (signs and pictures written as lines of text, tools/signs/extra_*.txt)
import more_signs     # noqa: E402,F401  (new currency signs, small forms and other signs that Unicode added late)
import more_counting  # noqa: E402,F401  (hexagrams, counting rods, tally marks)
import more_computers # noqa: E402,F401  (old computers: octants, separated blocks, large type pieces, pictures)
import more_chess     # noqa: E402,F401  (chess pieces turned round, half black, fairy chess)
import more_notation  # noqa: E402,F401  (later signs of modern music)
import features  # noqa: E402  (alternates for stylistic sets, tabular figures, case forms; GSUB code)
extras.load_bold_caps()
import on_lines  # noqa: E402  (rare letters go past their lines like o does)
on_lines.settle()

GLYPH_ORDER = [".notdef", "space"] + list(G.keys()) + list(features.SPACES)
