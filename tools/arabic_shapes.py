"""Arabic: the thirty-odd dotless shapes that every letter is made from, each in up to four forms. Original centre-line drawings.

A shape function takes K (the measurements) and two flags: r, joined on the right (to the letter before), and l, joined on the left (to the
letter after). It returns a G: strokes, the x of each joined edge, and where dots and signs go. A joined edge is a stroke that ends exactly
on the edge at the height of the line (y = k.b); the neighbour's stroke starts there, so the two ends lie on top of each other.
"""
from skeleton import S, Dot, ring

SHAPES = {}


class K:
    """b the centre of the line everything joins on, h tooth, A tall letters, D bottom of round bowls, u the width of a Latin n."""

    def __init__(self, P):
        W, w = P.W, P.w; self.P = P; self.w, self.W = w, W; self.b = w; self.u = P.nw * 1.14 - 0.45 * max(0, W - 72)       # wider than a Latin n; bold gets its extra room from more
        self.more = W - 72                                 # extra stroke against Regular: 0 at Regular, 56 at ExtraBold
        self.h = P.xh * 0.56 - w                           # centre of a tooth's top end
        self.A = P.cap * 0.96 - w                           # alef, lam, kaf
        self.D = -206 + w                         # bowls of noon, seen, lam
        self.DD = -296 + w - 0.35 * self.more     # the deep bowls of hah and ain
        self.dots = 1.0                                    # size of dots: smaller inside a bowl
        self.r = 97 + 0.27 * self.more                     # small rings
        self.c = P.nw * 0.26                               # corner radius
        self.air = P.xh * 0.10


class G:
    def __init__(self, st, xl=None, xr=None, **at):
        self.st, self.xl, self.xr, self.at = st, xl, xr, at


def shape(name):
    def deco(fn):
        SHAPES[name] = fn
        return fn
    return deco


def base(k, x0, x1): return S(x1, k.b).L(x0, k.b)


# ---------------------------------------------------------------- parts
def bowl(k, xr, q, top, left=None, D=None, first=None):
    """An arm at xr from height top, then a round bowl to the left, q wide, both ends up."""
    D = k.D if D is None else D; left = k.b + k.P.xh * 0.16 if left is None else left; yc = k.b + (D - k.b) * 0.22; rx = q / 2
    s = first or S(xr, top)
    s.L(xr, yc).arc(xr - rx, yc, rx, yc - D, 0, -180, 2.15).L(xr - q, left)
    return s


def drop(k, cx, rx, top):
    """A loop that comes to a point on the line: round at the top."""
    b = k.b; m = b + (top - b) * 0.56
    s = S(cx, b).C(cx - rx * 0.55, b + (m - b) * 0.30, cx - rx, m - (m - b) * 0.42, cx - rx, m)
    s.C(cx - rx, top - (top - m) * 0.42, cx - rx * 0.56, top, cx, top).C(cx + rx * 0.56, top, cx + rx, top - (top - m) * 0.42, cx + rx, m)
    s.C(cx + rx, m - (m - b) * 0.42, cx + rx * 0.55, b + (m - b) * 0.30, cx, b)
    return s


# ---------------------------------------------------------------- upright letters
@shape("alef")
def alef(k, r, l):
    if not r:
        return G([S(0, k.A).L(0, k.b)], above=(0, k.A), below=(0, k.b))
    c = k.c * 0.8
    return G([S(k.u * 0.36, k.b).L(c, k.b).arc(c, k.b + c, c, c, -90, -180).L(0, k.A)], xr=k.u * 0.36, above=(0, k.A), below=(k.u * 0.08, k.b))


@shape("lam")
def lam(k, r, l):
    if l:
        g = tooth(k, r, l, k.A); g.at["above"] = (g.at["above"][0], k.A)
        return g
    q = k.u * 1.02 + k.more * 0.4; st = [bowl(k, q, q, k.A)]; xr = None
    if r:
        xr = q + k.u * 0.34; st.append(S(xr, k.b).L(q, k.b))
    return G(st, xr=xr, above=(q, k.A), below=(q / 2, k.D), inside=(q / 2, k.b + k.h * 0.4))


def tooth(k, r, l, top, left=0.40, right=0.34):
    """One upright on the line, joined on the left."""
    x = k.u * left + k.more * 0.35
    if r:
        R = x + k.u * right + k.more * 0.35
        return G([S(x, top).L(x, k.b), base(k, 0, R)], xl=0, xr=R, above=(x, top), below=(x, k.b))
    c = k.c * 0.8
    return G([S(x, top).L(x, k.b + c).arc(x - c, k.b + c, c, c, 0, -90).L(0, k.b)], xl=0, above=(x, top), below=(x - k.u * 0.05, k.b))


# ---------------------------------------------------------------- dishes and teeth
def dish(k, q, right, left=None, r=False):
    """A long flat dish on the line, q wide, ends turned up to right and left."""
    b = k.b; left = b + k.P.xh * 0.40 if left is None else left; c = k.u * 0.40; cy = left - b
    s = S(q, right).L(q, b + c * 0.7).arc(q - c, b + c * 0.7, c, c * 0.7, 0, -90) if not r else S(q, b)
    return s.L(c, b).arc(c, b + cy * 0.92, c, cy * 0.92, -90, -180, 2.2).L(0, left)


@shape("beh")
def beh(k, r, l):
    if l:
        return tooth(k, r, l, k.h + 0)
    q = k.u * 1.72 + k.more * 0.8
    if not r:
        return G([dish(k, q, k.b + k.P.xh * 0.36)], above=(q / 2, k.b + k.P.xh * 0.14), below=(q / 2, k.b))
    R = q + k.u * 0.34
    return G([dish(k, q, 0, r=True), S(q, k.h).L(q, k.b), base(k, q, R)], xr=R, above=(q / 2, k.b + k.P.xh * 0.14), below=(q / 2, k.b))


@shape("noon")
def noon(k, r, l, wide=1.06):
    if l:
        return tooth(k, r, l, k.h)
    q = k.u * wide + k.more * 0.4; st = [bowl(k, q, q, k.h)]; xr = None
    if r:
        xr = q + k.u * 0.34; st.append(S(xr, k.b).L(q, k.b))
    return G(st, xr=xr, above=(q / 2, k.b + k.P.xh * 0.20), below=(q / 2, k.D), inside=(q / 2, k.b))


SHAPES["thin noon"] = lambda k, r, l: noon(k, r, l, 0.80)


def yeh_bowl(k, s, q, y, D, left):
    s.C(q, y - (y - D) * 0.62, q * 0.80, D, q * 0.52, D).C(q * 0.20, D, 0, D + (y - D) * 0.30, 0, left)
    return s


@shape("yeh")
def yeh(k, r, l):
    if l:
        return tooth(k, r, l, k.h)
    q = k.u * 1.16 + k.more * 0.6; b = k.b; x = k.P.xh; D = k.D - 0.06 * x; left = b + 0.02 * x
    if r:
        q *= 1.14; R = q + k.u * 0.20; hp = b + x * 0.15; xr = q * 0.72; D -= 0.01 * x; left = b - 0.10 * x
        s = S(R, b).C(q * 1.04, b, q * 0.98, hp, q * 0.88, hp).C(q * 0.78, hp, xr, b + (hp - b) * 0.45, xr, b - x * 0.05).L(xr, b - x * 0.07)
        s.C(xr, D + (b - D) * 0.30, xr * 0.80, D, xr * 0.50, D).C(xr * 0.16, D, 0, D + (b - D) * 0.34, 0, left)
        return G([s], xr=R, above=(q * 0.50, hp), below=(xr * 0.5, D), inside=(xr * 0.5, b))
    t = x * 0.70 - k.w; y = b - x * 0.05; xm = q * 0.56 - k.more * 0.2
    s = S(q * 0.98, t - x * 0.07).C(q * 0.90, t + x * 0.01, q * 0.80, t, q * 0.76, t).C(xm + q * 0.06, t, xm, t - x * 0.06, xm, t - (t - y) * 0.36)
    s.C(xm, t - (t - y) * 0.72, q, t - (t - y) * 0.56, q, y)
    return G([yeh_bowl(k, s, q, y, D, left)], above=(q * 0.72, t), below=(q * 0.5, D), inside=(q * 0.4, b - 0.02 * x))


# ---------------------------------------------------------------- seen, sad, tah
def step(k): return k.u * 0.44 + k.more * 0.62


@shape("seen")
def seen(k, r, l):
    d = step(k); t = k.h * 0.94; b = k.b; c = k.c * 0.6; x3 = k.u * 0.36 + k.more * 0.3 if l else k.u * 1.0 + k.more * 0.4; x1 = x3 + 2 * d; st = []; xr = None
    if r:
        xr = x1 + k.u * 0.34 + k.more * 0.3; st += [S(x1, t).L(x1, b), base(k, 0 if l else x3, xr)]
    else:
        st.append(S(x1, t).L(x1, b + c).arc(x1 - c, b + c, c, c, 0, -90).L(0 if l else x3, b))
    st.append(S(x3 + d, t).L(x3 + d, b))
    st.append(S(x3, t).L(x3, b) if l else bowl(k, x3, x3, t))
    return G(st, xl=0 if l else None, xr=xr, above=(x3 + d, t), below=(x3 + d, b) if l else (x3 + d * 1.1, b), inside=(x3 / 2, b))


def eye(k, x0, q, h):
    """The long flat loop of sad and tah: from x0 on the line, up and over to the right, back along the line."""
    b = k.b
    s = S(x0, b).C(x0 + q * 0.20, b + h * 0.62, x0 + q * 0.44, b + h, x0 + q * 0.68, b + h).C(x0 + q * 0.87, b + h, x0 + q, b + h * 0.80, x0 + q, b + h * 0.50)
    return s.C(x0 + q, b + h * 0.18, x0 + q * 0.86, b, x0 + q * 0.62, b).L(x0, b)


@shape("sad")
def sad(k, r, l):
    b = k.b; q = k.u * 1.02 + k.more * 1.1; h = k.P.xh * 0.60 - k.W + k.more * 0.12; t = k.h * 0.88; x0 = k.u * 0.36 + k.more * 0.3 if l else k.u * 1.0 + k.more * 0.4
    xe = x0 + k.w * 0.3; st = [eye(k, xe, q, h), S(x0, t).L(x0, b) if l else bowl(k, x0, x0, t)]; xr = None
    if l:
        st.append(base(k, 0, xe + q * 0.5))
    if r:
        xr = xe + q + k.u * 0.18; st.append(S(xr, b).L(xe + q * 0.62, b))
    return G(st, xl=0 if l else None, xr=xr, above=(xe + q * 0.60, b + h), below=(xe + q * 0.45, b), inside=(x0 / 2, b))


@shape("tah")
def tah(k, r, l):
    b = k.b; q = k.u * 1.06 + k.more * 1.1; h = k.P.xh * 0.60 - k.W + k.more * 0.12; x0 = k.u * 0.30 + k.more * 0.25 if l else k.u * 0.16; xe = x0; xr = None
    st = [eye(k, xe, q, h), S(x0, k.A).L(x0, b), base(k, 0, xe + q * 0.5)]
    if r:
        xr = xe + q + k.u * 0.18; st.append(S(xr, b).L(xe + q * 0.62, b))
    return G(st, xl=0 if l else None, xr=xr, above=(xe + q * 0.66, b + h), below=(xe + q * 0.5, b))


# ---------------------------------------------------------------- rings
@shape("feh")
def feh(k, r, l):
    b = k.b; rr = k.r; up = b + k.P.xh * 0.66 - k.W; x = k.u * 0.34 + k.more * 0.3
    if l and r:
        cx = x + rr * 0.55; R = cx + rr * 0.55 + x
        return G([drop(k, cx, rr * 1.06, up), base(k, 0, R)], xl=0, xr=R, above=(cx, up), below=(cx, b))
    if l:
        cx = x + rr; cy = up - rr
        return G([ring(cx, cy, rr, rr), S(cx + rr, cy).L(cx + rr, b + k.c * 0.7).arc(cx + rr - k.c * 0.7, b + k.c * 0.7, k.c * 0.7, k.c * 0.7, 0, -90).L(0, b)], xl=0, above=(cx, up), below=(cx, b))
    q = k.u * 1.76 + k.more * 0.9
    if r:
        cx = q - rr * 0.2; R = cx + rr * 0.55 + x
        return G([dish(k, q, 0, r=True), drop(k, cx, rr * 1.06, up), base(k, q, R)], xr=R, above=(cx, up), below=(q * 0.5, b))
    cx, cy = q - rr, up - rr + k.P.xh * 0.02
    return G([ring(cx, cy, rr, rr), dish(k, q, cy)], above=(cx, cy + rr), below=(q * 0.5, b))


@shape("qaf")
def qaf(k, r, l):
    if l:
        return feh(k, r, l)
    q = k.u * 1.06 + k.more * 0.5; rr = k.r; up = k.b + k.P.xh * 0.62 - k.W; cy = up - rr; xr = None
    st = [ring(q - rr, cy, rr, rr), bowl(k, q, q, cy)]
    if r:
        xr = q + k.u * 0.34; st.append(S(xr, k.b).L(q, k.b))
    return G(st, xr=xr, above=(q - rr, up), below=(q / 2, k.D), inside=(q / 2, k.b))


def waw_tail(k, s, x, q, y):
    D = k.D
    return s.C(x, y - (y - D) * 0.66, x - q * 0.36, D, x - q, D)


@shape("waw")
def waw(k, r, l):
    rr = k.r * 1.04; b = k.b; cx = k.u * 0.62 + k.more * 0.3; cy = b + rr; xr = None; st = [ring(cx, cy, rr, rr)]
    st.append(waw_tail(k, S(cx + rr, cy).L(cx + rr, b), cx + rr, cx + rr, b))
    if r:
        xr = cx + rr + k.u * 0.26; st.append(S(xr, b).L(cx, b))
    return G(st, xr=xr, above=(cx, cy + rr), below=(cx * 0.7, k.D), inside=(cx - rr * 1.05 - k.more * 0.2, (k.D + b) / 2))


@shape("meem")
def meem(k, r, l):
    rr = k.r * 1.02; b = k.b; xl = 0 if l else None; xr = None
    if l:
        cx = k.u * 0.30 + rr + k.more * 0.1; cy = b + rr - (k.P.xh * 0.12 if r else 0); st = [ring(cx, cy, rr, rr)]
        if r:
            e = (rr ** 2 - (cy - b) ** 2) ** 0.5      # where the line meets the middle of the ring's stroke
            xr = cx + rr + k.u * 0.28; st += [S(xr, b).L(cx + e, b), S(cx - e, b).L(0, b)]
        else:
            st.append(S(cx, b).L(0, b))
        return G(st, xl, xr, above=(cx, cy + rr), below=(cx, cy - rr))
    c = k.c * 0.8; cx = k.u * 0.26 + rr + k.more * 0.2; cy = b + rr
    st = [ring(cx, cy, rr, rr), S(cx, b).L(c, b).arc(c, b - c, c, c, 90, 180).L(0, k.D - k.P.xh * 0.04)]
    if r:
        xr = cx + rr + k.u * 0.28; st.append(S(xr, b).L(cx, b))
    return G(st, xr=xr, above=(cx, cy + rr), below=(cx + rr * 0.3, b))


# ---------------------------------------------------------------- dal, reh
@shape("dal")
def dal(k, r, l):
    b = k.b; q = k.u * 0.80 + k.more * 0.3; h = k.P.xh * 0.72 - k.W
    if not r:
        s = S(q * 0.40, b + h).C(q * 0.74, b + h * 0.80, q, b + h * 0.58, q, b + h * 0.32).C(q, b + h * 0.10, q * 0.88, b, q * 0.62, b).L(0, b)
        return G([s], above=(q * 0.40, b + h), below=(q * 0.5, b))
    R = q + k.u * 0.30
    return G([S(q * 0.42, b + h).C(q * 0.70, b + h * 0.74, q * 0.88, b + h * 0.40, q * 0.92, b), base(k, 0, R)], xr=R, above=(q * 0.42, b + h), below=(q * 0.5, b))


@shape("reh")
def reh(k, r, l):
    q = k.u * 0.66 + k.more * 0.2; b = k.b; t = k.P.xh * 0.48 - k.w; xr = None; st = [waw_tail(k, S(q, t).L(q, b), q, q, b)]
    if r:
        xr = q + k.u * 0.30; st.append(S(xr, b).L(q, b))
    return G(st, xr=xr, above=(q * 0.92, t), below=(q * 0.55, k.D), inside=(q * 0.4, b))


# ---------------------------------------------------------------- hah, ain
def deep(k, s, x, y, q, end=1.0):
    """The big bowl that opens to the right: from (x, y) back to the left edge x = 0, round, and out to q * end."""
    D = k.DD; m = y + (D - y) * 0.54
    s.C(x * 0.42, y - (y - m) * 0.10, 0, m + (y - m) * 0.50, 0, m).C(0, D + (m - D) * 0.42, q * 0.26, D, q * 0.60, D)
    return s.C(q * 0.76, D, q * 0.90, D + (m - D) * 0.06, q * end, D + (m - D) * 0.18)


@shape("hah")
def hah(k, r, l):
    b = k.b; x = k.P.xh
    if l:
        q = k.u * 0.98 + k.more * 0.5; t = b + x * 0.62 - k.W; R = q + k.u * 0.22 if r else None; xa = k.u * 0.20
        arm = S(xa, t - x * 0.05).C(xa + q * 0.12, t + x * 0.02, xa + q * 0.24, t + x * 0.01, xa + q * 0.36, t - x * 0.07).C(xa + q * 0.48, t - x * 0.15, q * 0.86, b + (t - b) * 0.24, q - (0 if r else k.w * 0.35), b + (0 if r else k.w * 0.3))      # alone at the right it stops inside the corner
        return G([arm, S(R or q, b).L(0, b)], xl=0, xr=R, above=(q * 0.42, t), below=(q * 0.50, b), inside=(q * 0.50, b))
    q = k.u * 1.10 + k.more * 0.6; xa = q * 0.10
    if r:
        t = b + x * 0.62 - k.W; R = q + k.u * 0.24
        arm = S(xa, t - x * 0.05).C(xa + q * 0.12, t + x * 0.02, xa + q * 0.24, t + x * 0.01, xa + q * 0.36, t - x * 0.07).C(xa + q * 0.48, t - x * 0.15, q * 0.80, b + (t - b) * 0.24, q * 0.92, b)
        return G([arm, S(R, b).L(q * 0.92, b), deep(k, S(q * 0.92, b), q * 0.92, b, q)], xr=R, above=(q * 0.44, t), below=(q * 0.5, k.DD), inside=(q * 0.66, b + (k.DD - b) * 0.52))
    t = x * 0.62 - k.w
    arm = S(xa, t - x * 0.06).C(xa + q * 0.10, t + x * 0.03, xa + q * 0.22, t + x * 0.02, xa + q * 0.36, t - x * 0.01).C(q * 0.66, t - x * 0.05, q * 0.80, t - x * 0.04, q * 0.97, t)
    return G([arm, deep(k, S(q * 0.97, t), q * 0.97, t, q)], above=(q * 0.50, t), below=(q * 0.5, k.DD), inside=(q * 0.60, k.DD + (t - k.DD) * 0.42))


@shape("ain")
def ain(k, r, l):
    b = k.b; x = k.P.xh; rx = k.u * 0.30 + k.more * 0.35
    if r:
        top = b + x * 0.62 - k.W; cx = k.u * 0.30 + rx * 0.9 if l else k.u * 0.62 + k.more * 0.3; e = rx * 1.05
        h = top - b
        loop = S(cx, b).C(cx - e * 0.44, b + h * 0.26, cx - e * 1.12, b + h * 0.58, cx - e * 1.12, b + h * 0.84).C(cx - e * 1.12, b + h * 0.97, cx - e * 0.92, top, cx - e * 0.6, top)
        loop.L(cx + e * 0.6, top).C(cx + e * 0.92, top, cx + e * 1.12, b + h * 0.97, cx + e * 1.12, b + h * 0.84).C(cx + e * 1.12, b + h * 0.58, cx + e * 0.44, b + h * 0.26, cx, b)
        if l:
            R = cx + rx * 0.9 + k.u * 0.30
            return G([loop, base(k, 0, R)], xl=0, xr=R, above=(cx, top), below=(cx, b))
        q = k.u * 1.02 + k.more * 0.5; R = cx + rx + k.u * 0.30
        return G([loop, S(R, b).L(cx, b), deep(k, S(cx, b), cx, b, q, 1.0)], xr=R, above=(cx, top), below=(q * 0.55, k.DD), inside=(q * 0.60, b + (k.DD - b) * 0.52))
    top = x * 0.70 - k.w
    if l:
        ry = (top - b) / 2; cx = k.u * 0.30 + rx * 1.1
        return G([S(cx + rx * 1.15, b).L(0, b), S(cx + rx * 0.78, b + ry * 1.72).C(cx + rx * 0.45, top, cx + rx * 0.2, top, cx, top).arc(cx, b + ry, rx, ry, 90, 270)], xl=0, above=(cx, top), below=(cx, b))
    q = k.u * 1.02 + k.more * 0.5; cx = q * 0.56; y1 = b - x * 0.03; ry = (top - y1) / 2
    s = S(cx + rx * 0.86, y1 + ry * 1.70).C(cx + rx * 0.5, top, cx + rx * 0.25, top, cx, top).arc(cx, y1 + ry, rx, ry, 90, 225).C(cx - rx * 0.45, y1 + ry * 0.10, cx, y1, cx + rx * 1.0, y1 + ry * 0.06)
    return G([s, deep(k, S(cx + rx * 1.0, y1 + ry * 0.06), cx + rx * 0.6, y1, q)], above=(cx, top), below=(q * 0.55, k.DD), inside=(q * 0.60, b + (k.DD - b) * 0.52))


# ---------------------------------------------------------------- kaf
@shape("kaf")
def kaf(k, r, l):
    if l:
        return keheh(k, r, l)
    q = k.u * 1.42 + k.more * 0.7; b = k.b; R = q + k.u * 0.34 if r else None; m = k.u * 0.20 + k.more * 0.06; cx, cy = q * 0.52, b + k.A * 0.47
    z = S(cx + m * 0.8, cy + m * 1.5).C(cx - m * 0.4, cy + m * 1.5, cx - m * 1.2, cy + m * 0.9, cx - m * 0.4, cy + m * 0.35).C(cx + m * 0.5, cy - m * 0.1, cx + m * 1.0, cy - m * 0.5, cx - m * 0.9, cy - m * 0.75)
    z.wf = light(k)
    st = [dish(k, q, k.A) if not r else dish(k, q, 0, r=True), z] + ([S(q, k.A).L(q, b), base(k, q, R)] if r else [])
    return G(st, xr=R, above=(q * 0.5, k.A * 0.86), below=(q * 0.5, b), arm=(q, k.A))


def light(k): return min(1.0, (56 + 0.5 * k.more) / k.W)


def arm(k, x, y, x1, y1, d=0.0, a=0.0, z=1.0):
    """kaf's slanting arm from (x, y) up to (x1, y1), moved d across; a and z cut it short."""
    n = ((x1 - x) ** 2 + (y1 - y) ** 2) ** 0.5; ox, oy = -(y1 - y) / n * d, (x1 - x) / n * d
    return (x + (x1 - x) * a + ox, y + (y1 - y) * a + oy), (x + (x1 - x) * z + ox, y + (y1 - y) * z + oy)


def keheh(k, r, l, wide=1.0, two=False):
    b = k.b; q = k.u * (0.92 if l else 1.50) * wide + k.more * 0.7; e = k.u * 0.14; xk = q - k.u * 0.74 * wide - k.more * 0.2; yk = b + k.A * 0.47; top = (q + k.u * 0.02, k.A * (0.94 if two else 1.0)); st = []; R = None
    hand = S(*top).L(xk, yk)
    if r:
        v = q - e; hand.C(xk + (v - xk) * 0.30, yk - (yk - b) * 0.22, v - (v - xk) * 0.16, b + (yk - b) * 0.46, v, b); R = q + k.u * 0.20; st = [hand, S(R, b).L(v, b)]
        st.append(S(v, b).L(0, b) if l else dish(k, v, 0, r=True))
    else:
        c = (yk - b) * 0.42; hand.C(xk + (q - xk) * 0.40, yk - (yk - b) * 0.24, q, yk - (yk - b) * 0.30, q, b + c).C(q, b + c * 0.4, q - c * 0.6, b, q - c * 1.2, b)
        if l:
            hand.L(0, b)
        else:
            c, cy = k.u * 0.40, k.P.xh * 0.40; hand.L(c, b).arc(c, b + cy * 0.92, c, cy * 0.92, -90, -180, 2.2).L(0, b + cy)
        st = [hand]
    if two:
        p0, p1 = arm(k, xk, yk, *top, d=k.W + k.air * 0.75, a=0.34, z=1.0); st.append(S(*p1).L(*p0))
    return G(st, xl=0 if l else None, xr=R, above=(q * 0.50, k.A * (1.0 if not two else 1.12)), below=(q * 0.5, b), arm=(xk + (top[0] - xk) * 0.66, yk + (top[1] - yk) * 0.66))


SHAPES["keheh"] = keheh
SHAPES["gaf"] = lambda k, r, l: keheh(k, r, l, two=True)
SHAPES["swash kaf"] = lambda k, r, l: keheh(k, r, l, wide=1.55)


# ---------------------------------------------------------------- heh and its relatives
@shape("heh")
def heh(k, r, l):
    b = k.b; x = k.P.xh; rx = k.u * 0.36 + k.more * 0.3; top = b + x * 0.68 - k.W
    if l and r:
        cx = k.u * 0.28 + rx * 0.7; R = cx + rx * 0.7 + k.u * 0.28; ru = (top - b) / 2; lo = (b - k.D + x * 0.03) / 2; e = rx * 0.86
        return G([ring(cx, b + ru, e, ru, 2.0), ring(cx, b - lo, e * 0.92, lo, 2.0), base(k, 0, R)], xl=0, xr=R, above=(cx, top), below=(cx, b - 2 * lo))
    if l:
        return doachashmee(k, r, l)
    if r:
        q = rx * 1.7; R = q + k.u * 0.32; t = top + x * 0.06
        s = S(q, t).C(q * 0.60, t - x * 0.02, 0, b + (t - b) * 0.70, 0, b + (t - b) * 0.34).C(0, b + (t - b) * 0.10, q * 0.16, b, q * 0.40, b).C(q * 0.72, b, q, b + (t - b) * 0.16, q, b + (t - b) * 0.40).L(q, t)
        return G([s, S(q, b + (t - b) * 0.40).L(q, b), S(R, b).L(q, b)], xr=R, above=(q * 0.62, t), below=(q * 0.5, b))
    t = top + x * 0.04
    s = S(rx * 0.86, t).C(rx * 0.40, t - (t - b) * 0.16, 0, b + (t - b) * 0.62, 0, b + (t - b) * 0.38).C(0, b + (t - b) * 0.12, rx * 0.42, b, rx, b)
    s.C(rx * 1.58, b, 2 * rx, b + (t - b) * 0.12, 2 * rx, b + (t - b) * 0.42).C(2 * rx, b + (t - b) * 0.78, rx * 1.36, b + (t - b) * 0.94, rx * 0.86, t)
    return G([s], above=(rx, t), below=(rx, b))


@shape("heh doachashmee")
def doachashmee(k, r, l):
    b = k.b; x = k.P.xh; rr = k.r * 0.94; q = k.u * 0.96 + k.more * 1.25; x0 = k.u * 0.22 if l else 0; t = b + x * 0.80 - k.W + k.more * 0.3; cx = x0 + rr; R = None
    out = S(cx, b + 2 * rr).C(cx, b + 2 * rr + (t - b - 2 * rr) * 0.4, cx - rr * 0.1, t - (t - b) * 0.10, cx - rr * 0.35, t)
    out2 = S(cx - rr * 0.35, t).C(cx + (x0 + q - cx) * 0.55, t - (t - b) * 0.04, x0 + q, b + (t - b) * 0.72, x0 + q, b + (t - b) * 0.38).C(x0 + q, b + (t - b) * 0.14, x0 + q - rr * 0.5, b, x0 + q - rr * 1.1, b).L(cx, b)
    st = [ring(cx, b + rr, rr, rr), out, out2]
    if l:
        st.append(S(cx, b).L(0, b))
    if r:
        R = x0 + q + k.u * 0.20; st.append(S(R, b).L(x0 + q - rr * 1.1, b))
    return G(st, xl=0 if l else None, xr=R, above=(x0 + q * 0.45, t), below=(x0 + q * 0.5, b))


SHAPES["teh marbuta"] = lambda k, r, l: heh(k, r, False)
SHAPES["teh marbuta goal"] = lambda k, r, l: goal(k, r, False)


@shape("heh goal")
def goal(k, r, l):
    b = k.b; x = k.P.xh; e = k.u * 0.34 + k.more * 0.2
    if not r and not l:
        return heh(k, r, l)
    if l and r:
        R = k.u * 0.30 + 2.1 * e + k.u * 0.10; xm = k.u * 0.24 + e; t = b + x * 0.22; lo = b - x * 0.30
        s = S(R, b).C(R - e * 0.30, b, xm + e * 0.72, t, xm + e * 0.52, t).C(xm + e * 0.30, t, xm + e * 0.22, lo, xm - e * 0.12, lo).C(xm - e * 0.52, lo, xm - e * 0.40, b, 0, b)
        return G([s], xl=0, xr=R, above=(xm + e * 0.5, t), below=(xm, lo))
    if l:
        g = tooth(k, r, l, k.h); y = b - k.W - k.air * 0.9; h = S(g.at["below"][0] + k.u * 0.02, y).C(g.at["below"][0] - k.u * 0.16, y - x * 0.05, g.at["below"][0] - k.u * 0.14, y - x * 0.15, g.at["below"][0], y - x * 0.17); h.wf = light(k)
        g.st.append(h); g.at["below"] = (g.at["below"][0], y - x * 0.17)
        return g
    R = k.u * 0.30 + 2.3 * e; t = b + x * 0.52 - k.w; q = 1.9 * e
    return G([S(R, b).C(q * 1.02, b, q * 0.96, t, q * 0.55, t).C(q * 0.18, t, q * 0.06, b + (t - b) * 0.40, 0, b - x * 0.10)], xr=R, above=(q * 0.52, t), below=(q * 0.5, b))


# ---------------------------------------------------------------- rare shapes
@shape("yeh barree")
def barree(k, r, l):
    b = k.b; x = k.P.xh; q = k.u * 1.55 + k.more * 0.8; lo = b - x * (0.36 if r else 0.12) - k.more * 0.6; R = None
    if r:
        R = q * 0.80; s = S(R, b).L(q * 0.52, b).C(q * 0.20, b, 0, b - (b - lo) * 0.22, 0, b - (b - lo) * 0.58).C(0, lo + (b - lo) * 0.10, q * 0.10, lo, q * 0.30, lo).L(q, lo)
        return G([s], xr=R, above=(q * 0.40, b), below=(q * 0.5, lo))
    t = x * 0.62 - k.w; m = lo + (t - lo) * 0.46
    s = S(q * 0.98, m + x * 0.04).C(q * 0.94, t, q * 0.84, t, q * 0.78, t).C(q * 0.62, t, q * 0.52, m + x * 0.02, q * 0.34, m).C(q * 0.12, m - x * 0.03, 0, lo + (m - lo) * 0.72, 0, lo + (m - lo) * 0.42).C(0, lo, q * 0.14, lo, q * 0.30, lo).L(q * 0.94, lo)
    return G([s], above=(q * 0.74, t), below=(q * 0.5, lo))


@shape("yeh with tail")
def yeh_tail(k, r, l):
    g = yeh(k, r, False); x = k.P.xh; y = k.b + 0.02 * x if not r else k.b - 0.10 * x
    g.st.append(S(0, y).C(-k.u * 0.02, y + x * 0.10, -k.u * 0.20, y + x * 0.10, -k.u * 0.24, y - x * 0.02).L(-k.u * 0.24, y - x * 0.32))
    return g


@shape("straight waw")
def straight_waw(k, r, l):
    g = waw(k, r, l); rr = k.r * 1.04; cx = k.u * 0.62 + k.more * 0.3
    g.st[1] = S(cx + rr, k.b + rr).L(cx + rr, k.b).L(cx + rr * 0.8, k.D - k.P.xh * 0.02); g.at["below"] = (cx, k.D)
    return g


@shape("rohingya yeh")
def rohingya(k, r, l):
    b = k.b; rr = k.r * 0.98; q = k.u * 1.0 + k.more * 0.8; x = k.P.xh; cx = q * 0.52; R = q + k.u * 0.30 if r else None; y = b + 0.0
    return G([ring(cx, y + k.W * 0.6 + rr, rr, rr), S(R or q, y).L(k.u * 0.12, y).C(-k.u * 0.04, y, -k.u * 0.04, y - x * 0.16, k.u * 0.06, y - x * 0.18)], xr=R, above=(cx, y + k.W * 0.6 + 2 * rr), below=(cx + k.u * 0.10, b))


@shape("thin yeh")
def thin_yeh(k, r, l):
    if l:
        return tooth(k, r, l, k.h * 0.9)
    g = yeh(k, r, l)
    return g


@shape("vertical tail")
def vertical_tail(k, r, l):
    b = k.b; x = k.P.xh; R = k.u * 0.36 if r else None; t = b if r else b + x * 0.10
    return G([S(R, b).L(0, b).L(0, k.D - x * 0.08) if r else S(k.u * 0.26, t - x * 0.12).L(0, t).L(0, k.D - x * 0.08)], xr=R, above=(0, t), below=(0, k.D - x * 0.08))


def hamza_at(k, x, y, m, wf=1.0):
    """The hamza: a small c on a slanting foot, m high, standing at y with its middle at x."""
    a = m * 0.42
    s = S(x + a * 0.85, y + m * 0.90).C(x + a * 0.2, y + m * 1.06, x - a * 0.95, y + m * 0.98, x - a * 0.80, y + m * 0.60).C(x - a * 0.70, y + m * 0.36, x - a * 0.1, y + m * 0.32, x + a * 0.70, y + m * 0.40)
    s2 = S(x + a * 0.70, y + m * 0.40).L(x - a * 1.1, y); s.wf = s2.wf = wf
    return [s, s2]


@shape("hamza")
def hamza(k, r, l):
    m = k.P.xh * 0.62 - k.W + k.more * 0.9
    return G(hamza_at(k, k.u * 0.3, k.b, m), above=(k.u * 0.3, k.b + m), below=(k.u * 0.3, k.b))


# ---------------------------------------------------------------- lam and alef together: alef leans into lam's foot
def alef_after_lam(k):
    R = k.u * 0.50
    return G([S(0, k.A).L(R + k.u * 0.06, k.b)], xr=R, above=(0, k.A), below=(R * 0.6, k.b))


def lam_before_alef(k, r):
    x = k.u * 0.26 + k.more * 0.45
    if r:
        R = x + k.u * 0.28
        return G([S(x, k.A).L(x, k.b), base(k, 0, R)], xl=0, xr=R, above=(x, k.A), below=(x, k.b))
    c = k.c * 0.8
    return G([S(x, k.A).L(x, k.b + c).arc(x - c, k.b + c, c, c, 0, -90).L(0, k.b)], xl=0, above=(x, k.A), below=(x, k.b))
