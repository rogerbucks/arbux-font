"""Letters and numbers in circles, squares and brackets; control pictures; OCR signs (Unicode coverage, batch 2).

White-on-black signs are solid shapes (solid.py) and follow the weight. The outlined ones, like ①–⑳, get lighter but not bolder than
Regular: measured on 2026-12-30, a stroke only an eighth thicker closes gaps at 16px in 48 of 193 (Sans) and 132 (Mono).
Imported in glyphs.py after more_grid.py.
"""
import extras
import symbols
from accents import name_of, _bounds, _shift
from glyphs import S, Dot, ring, clear, mirror_x
from more_letters import B, NEW, over
from more_symbols import add, rot, _arc_arrow
from solid import CUT, Area, disc, frozen, ink, rect, soft
from symbols import box, poly, xform

DIGITS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
CAPS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
num = lambda n: [DIGITS[int(c)] for c in str(n)]
SMALL = {"-": "hyphen", ".": "period", ",": "comma", "!": "exclam"}


def names(text):
    return [DIGITS[int(c)] if c.isdigit() else SMALL.get(c, c) for c in text]


def fixed(uv, w=0.80):
    """No bolder than Regular: see the top of this file."""
    n = name_of(uv)
    extras.WSCALE[n] = w; extras.SYM_CAP[n] = 66; extras.SYM_RATE[n] = 0.0


def line(P, items, sc, gap, cx, cy, sx=None, mid=None):
    """Letters side by side, scaled to sc and centred on (cx, cy). mid: the height in the letters that lands on cy."""
    sx = sc if sx is None else sx
    mid = P.cap / 2 if mid is None else mid
    parts = [B(n, P) for n in items]
    bs = [_bounds(p) for p in parts]
    total = sum((b[2] - b[0]) * sx for b in bs) + gap * (len(items) - 1)
    x, out = cx - total / 2, []
    for p, b in zip(parts, bs):
        if len(p) == 1 and isinstance(p[0], Dot):
            p = [Dot(p[0].x, p[0].y, p[0].r * 1.5)]                    # a point between figures must stay visible
        out += xform(p, sx, sc, x - b[0] * sx, cy - mid * sc)
        x += (b[2] - b[0]) * sx + gap
    return out


def size(P):
    """Middle height and radius shared by every enclosed sign (as ①–⑳)."""
    b, t, s = box(P)
    return (t + b) / 2, s * 0.62


low_mid = lambda P: (P.asc + P.desc) / 2


def fit(P, items, room, sc, gap):
    """Horizontal scale at which the letters fit in room."""
    nat = sum(b[2] - b[0] for b in (_bounds(B(n, P)) for n in items))
    return max(0.12, min(sc, (room - gap * (len(items) - 1)) / nat))


def in_circle(items, sc=0.50, mid=None, double=False):
    def fn(P):
        cy, r = size(P); rx = r; w = min(P.W, 66) * 0.8
        if getattr(P, "mono_room", None):
            rx = min(r, (P.mono_room - min(P.W, 66)) / 2)
        g_ = w + clear(P) * 0.8 if len(items) > 1 else 0
        k = (w + clear(P)) if double else 0
        s_ = sc * (0.84 if double else 1)
        sx = fit(P, items, 2 * (rx - k) - 2 * w - 2 * clear(P) - (P.nw * 0.12 if len(items) > 1 else 0), s_ * (0.84 if len(items) > 1 else 1), g_)
        return [ring(rx, cy, rx - d, r - d, 2.0) for d in ((0, k) if double else (0,))] + line(P, items, s_, g_, rx, cy, sx, mid(P) if mid else None)
    return fn


def black_circle(items, sc=0.54, mid=None):
    def fn(R):
        cy, r = size(R); r += 29
        g_ = 92 if len(items) > 1 else 0
        sx = fit(R, items, 2 * r - 210, sc * (0.84 if len(items) > 1 else 1), g_)
        return disc(r, cy, r) - ink(line(R, items, sc, g_, r, cy, sx, mid(R) if mid else None), 62)
    return fn


def in_square(items, sc=0.56, mid=None, frame=None):
    """Outlined box round one or more letters: the box grows with its text. frame: draws another outline."""
    def fn(P):
        cy, r = size(P); h = r * 0.92; w = min(P.W, 66) * 0.8
        g_ = w + clear(P) * 0.9
        nat = sum((b[2] - b[0]) for b in (_bounds(B(n, P)) for n in items))
        sx = sc * (1 if len(items) == 1 else 0.86)
        half = max(h, (nat * sx + g_ * (len(items) - 1)) / 2 + w + clear(P) * 1.8)
        room = getattr(P, "mono_room", None)
        if room and half > (room - min(P.W, 66)) / 2:
            half = (room - min(P.W, 66)) / 2
            sx = fit(P, items, 2 * half - 2 * w - 2 * clear(P), sx, g_)
        out = frame(P, half, cy, h) if frame else [poly([(0, cy - h), (2 * half, cy - h), (2 * half, cy + h), (0, cy + h)])]
        return out + line(P, items, sc, g_, half, cy, sx, mid(P) if mid else None)
    return fn


def two_lines(top, bottom, sc=0.36):
    """Outlined box with two rows of small letters."""
    def fn(P):
        cy, r = size(P); h = r * 0.92; w = min(P.W, 66) * 0.66; g_ = w + clear(P) * 0.7
        half = max(h, max(sum(b[2] - b[0] for b in (_bounds(B(n, P)) for n in t)) * sc * 0.9 + g_ * (len(t) - 1) for t in (top, bottom)) / 2 + w + clear(P) * 1.6)
        room = getattr(P, "mono_room", None)
        if room:
            half = min(half, (room - min(P.W, 66)) / 2)
        d = P.cap * sc / 2 + (w + clear(P)) / 2
        out = [poly([(0, cy - h), (2 * half, cy - h), (2 * half, cy + h), (0, cy + h)])]
        for t, y in ((top, cy + d), (bottom, cy - d)):
            out += line(P, t, sc, g_, half, y, fit(P, t, 2 * half - 2 * w - 2 * clear(P), sc * 0.9, g_))
        return out
    return fn


def black_square(items, sc=0.58, extra=None):
    def fn(R):
        cy, r = size(R); h = r * 0.92 + 29; g_ = 96
        nat = sum((b[2] - b[0]) for b in (_bounds(B(n, R)) for n in items)); sx = sc * (1 if len(items) == 1 else 0.86)
        half = max(h, (nat * sx + g_ * (len(items) - 1)) / 2 + 118)
        a = soft([(0, cy - h), (2 * half, cy - h), (2 * half, cy + h), (0, cy + h)], 40)
        a = a - ink(line(R, items, sc, g_, half, cy, sx), 62)
        return extra(a, half, cy, h) if extra else a
    return fn


def outlined(uv, fn, w=0.80):
    add(uv, fn, "R", "R"); fixed(uv, w)


def black(uv, fn):
    add(uv, frozen(uv, fn, look=CUT, cut=True), "R", "R")


# ---------------------------------------------------------------- circles
for _i, _c in enumerate(CAPS):
    outlined(0x24B6 + _i, in_circle([_c]))
    outlined(0x24D0 + _i, in_circle([_c.lower()], 0.54, low_mid))
    black(0x1F150 + _i, black_circle([_c]))
outlined(0x24EA, in_circle(["zero"]))


def _info(P):
    """ⓘ: the information button of apps, so it follows the weight like other signs; its dot keeps clear of the ring (Roger, 2026-12-30)."""
    w = INFO(P.W) / 2; cy, r = P.cap / 2, P.cap / 2 - w;       # as tall as a capital, like © (Roger, 2026-12-31)
    rx = min(r, P.mono_room / 2 - w) if getattr(P, "mono_room", None) else r
    d = max(w * 1.3, 48); air = 34; top = cy + r - w - air - 2 * d              # from the top: ring, air, dot, air, stem
    return [ring(rx, cy, rx, r, 2.0), Dot(rx, top + d, d), S(rx, cy - r * 0.46).L(rx, top - air - w)]


INFO = lambda W: W * extras.wscale("uni24D8", W)
symbols.sym(0x24D8, "R", "R")(_info); extras.WSCALE.pop("uni24D8"); extras.SYM_CAP["uni24D8"] = 72; extras.SYM_RATE["uni24D8"] = 0.3
for _i in range(1, 11):
    outlined(0x24F4 + _i, in_circle(num(_i), double=True), 0.72)
    black(0x2775 + _i, black_circle(num(_i)))
    black(0x2789 + _i, black_circle(num(_i), 0.48))                    # the "sans-serif" dingbats: a slightly smaller figure
    outlined(0x277F + _i, in_circle(num(_i), 0.44))
for _i in range(11, 21):
    black(0x24EB + _i - 11, black_circle(num(_i)))
black(0x24FF, black_circle(["zero"])); outlined(0x1F10B, in_circle(["zero"], 0.44)); black(0x1F10C, black_circle(["zero"], 0.48))


def _ring(P):
    cy, r = size(P); rx = r
    if getattr(P, "mono_room", None):
        rx = min(r, (P.mono_room - min(P.W, 66)) / 2)
    return [ring(rx, cy, rx, r, 2.0)], rx, cy, r


def _across(st, P, down=True, k=0.707):
    """Ring plus a line through it from edge to edge."""
    rg, rx, cy, r = _ring(P); s = 1 if down else -1
    return rg + st + [S(rx - rx * k, cy + s * r * k).L(rx + rx * k, cy - s * r * k)]


outlined(0x1F10D, lambda P: (lambda g_: g_[0] + line(P, ["zero"], 0.50, 0, g_[1], g_[2]) + [S(g_[1] - P.nw * 0.30, g_[2] - P.cap * 0.30).L(g_[1] + P.nw * 0.30, g_[2] + P.cap * 0.30)])(_ring(P)))
outlined(0x1F10E, lambda P: (lambda g_: g_[0] + xform(_arc_arrow(over(P, nw=P.nw * 0.72), 60, 380, g_[3] * 0.50, 0, 1), g_[1] / g_[3], 1, g_[1], g_[2]))(_ring(P)))
outlined(0x1F10F, lambda P: _across(line(P, ["dollar"], 0.50, 0, _ring(P)[1], size(P)[0]), P))
outlined(0x1F16E, lambda P: _across(line(P, ["C"], 0.50, 0, _ring(P)[1], size(P)[0]), P))
_lean = lambda st, c, k=0.20: [_skewed(s, c, k) for s in st]


def _skewed(s, c, k):
    import skia
    m = skia.Matrix(); m.setSkew(k, 0, 0, c); s.p.transform(m)
    return s


for _uv, _c in ((0x1F12B, "C"), (0x1F12C, "R")):
    outlined(_uv, lambda P, c=_c: (lambda g_: g_[0] + _lean(line(P, [c], 0.50, 0, g_[1], g_[2]), g_[2]))(_ring(P)))
outlined(0x1F12D, in_circle(["C", "D"], 0.46), 0.72); outlined(0x1F12E, in_circle(["W", "z"], 0.42), 0.66)
outlined(0x1F16D, in_circle(["c", "c"], 0.52, lambda P: P.xh / 2)); outlined(0x1F1AD, in_circle(["M"]))
outlined(0x1F12F, lambda P: (lambda g_: g_[0] + mirror_x(line(P, ["C"], 0.50, 0, g_[1], g_[2]), g_[1]))(_ring(P)))


def _person(P):
    rg, rx, cy, r = _ring(P); w = rx * 0.27
    return rg + [Dot(rx, cy + r * 0.52, r * 0.13), S(rx - w, cy - r * 0.02).L(rx - w, cy + r * 0.24).L(rx + w, cy + r * 0.24).L(rx + w, cy - r * 0.02),
                 S(rx - w * 0.42, cy + r * 0.20).L(rx - w * 0.42, cy - r * 0.60), S(rx + w * 0.42, cy + r * 0.20).L(rx + w * 0.42, cy - r * 0.60)]


outlined(0x1F16F, _person)

# ---------------------------------------------------------------- squares
for _i, _c in enumerate(CAPS):
    outlined(0x1F130 + _i, in_square([_c])); black(0x1F170 + _i, black_square([_c]))
for _uv, _t in {0x1F14A: "HV", 0x1F14B: "MV", 0x1F14C: "SD", 0x1F14D: "SS", 0x1F14E: "PPV", 0x1F14F: "WC", 0x1F191: "CL", 0x1F194: "ID", 0x1F195: "NEW", 0x1F196: "NG", 0x1F197: "OK",
                0x1F198: "SOS", 0x1F199: "UP!", 0x1F19A: "VS", 0x1F19B: "3D", 0x1F19D: "2K", 0x1F19E: "4K", 0x1F19F: "8K", 0x1F1A0: "5.1", 0x1F1A1: "7.1", 0x1F1A6: "HC", 0x1F1A7: "HDR",
                0x1F1AA: "SHV", 0x1F1AB: "UHD", 0x1F1AC: "VOD", 0x1F1A3: "60P"}.items():
    outlined(_uv, in_square(names(_t), 0.50 if len(_t) == 2 else 0.46), 0.76 if len(_t) == 2 else 0.68)
for _uv, (_a, _b) in {0x1F19C: ("2nd", "Scr"), 0x1F1A8: ("Hi", "Res"), 0x1F1A9: ("LOSS", "LESS")}.items():
    outlined(_uv, two_lines(names(_a), names(_b), 0.34 if len(_b) < 4 else 0.30), 0.66 if len(_b) < 4 else 0.56)
for _uv, (_a, _b) in {0x1F192: ("CO", "OL"), 0x1F193: ("FR", "EE"), 0x1F1A2: ("22", ".2"), 0x1F1A4: ("12", "0P")}.items():
    # one line; Mono has no room for four letters in a row, so there they sit two by two
    outlined(_uv, lambda P, a=_a, b=_b: (two_lines(names(a), names(b), 0.34) if getattr(P, "mono_room", None) else in_square(names(a + b), 0.44))(P), 0.66)
outlined(0x1F1A5, in_square(["d"], 0.56, low_mid))
for _uv, _t in {0x1F18B: "IC", 0x1F18C: "PA", 0x1F18D: "SA", 0x1F18E: "AB", 0x1F18F: "WC"}.items():
    black(_uv, black_square(names(_t), 0.52))
black(0x1F18A, black_square(["P"], 0.50, lambda a, x, cy, h: a - (ink([S(0, cy - h).L(2 * x, cy + h), S(0, cy + h).L(2 * x, cy - h)], 50) - rect(x - h * 0.44, cy - h * 0.62, x + h * 0.44, cy + h * 0.62))))
add(0x1F190, lambda P: line(P, ["D", "J"], 0.86, P.W + clear(P) * 1.4, P.capw * 0.9, P.cap * 0.43), "S", "S")


def _dashes(P, half, cy, h):
    """Dotted frame of the flag letters."""
    n = 4; a = 0.42
    side = lambda t: [(t - a) * 2 / n - 1 + 1 / n, (t + a) * 2 / n - 1 + 1 / n]
    out = []
    for i in range(n):
        u, v = side(i)
        out += [S(half + half * u, cy + s * h).L(half + half * v - half * 0.20, cy + s * h) for s in (1, -1)]
        out += [S(half + s * half, cy + h * u).L(half + s * half, cy + h * v - h * 0.20) for s in (1, -1)]
    return _shift(out, half * 0.03, h * 0.05)


for _i, _c in enumerate(CAPS):
    outlined(0x1F1E6 + _i, in_square([_c], 0.54, frame=_dashes), 0.72)

# ---------------------------------------------------------------- brackets, full stops, raised signs


def bracketed(items, sc=0.66, mid=None, br=None):
    def fn(P):
        w = P.W * 0.86; g_ = w + clear(P) * (0.9 if len(items) > 1 else 1)
        a, b = br(P) if br else (B("parenleft", P), B("parenright", P)); ab = _bounds(a)
        sx = sc * (0.80 if len(items) > 1 else 0.94)
        tot = sum((q[2] - q[0]) for q in (_bounds(B(n, P)) for n in items)) * sx + g_ * (len(items) - 1)
        x = ab[2] - (ab[2] - ab[0]) * 0.10 + w + clear(P) * 0.6
        c = (ab[1] + ab[3]) / 2
        return a + line(P, items, sc, g_, x + tot / 2, c, sx, mid(P) if mid else None) + _shift(b, x + tot + w + clear(P) * 0.6 - (ab[2] - ab[0]) * 0.90 - _bounds(b)[0])
    return fn


for _i in range(1, 21):
    add(0x2473 + _i, bracketed(num(_i)), "R", "R", w=0.86, cap=84)
for _i, _c in enumerate(CAPS):
    add(0x249C + _i, bracketed([_c.lower()], 0.80, low_mid), "R", "R", w=0.86, cap=84)
    add(0x1F110 + _i, bracketed([_c]), "R", "R", w=0.86, cap=84)
_shell = lambda P: (lambda a, t, b, k: [S(a, t).L(0, t - k).L(0, b + k).L(a, b)])(P.nw * 0.26, P.asc, P.desc * 0.6, P.nw * 0.24)
add(0x1F12A, bracketed(["S"], br=lambda P: (_shell(P), mirror_x(_shell(P), P.nw * 0.13))), "R", "R", w=0.86, cap=84)


def row(items, sx=1.0):
    """Full-size characters side by side, as typed."""
    def fn(P):
        out, x = [], 0
        for n in items:
            st = xform(B(n, P), sx if n in DIGITS else 1, 1, 0, 0); b = _bounds(st)
            out += _shift(st, x - b[0]); x += b[2] - b[0] + P.W + clear(P) * (1.1 if len(items) < 3 else 0.9)
        return out
    return fn


for _i in range(1, 21):
    add(0x2487 + _i, row(num(_i) + ["period"], 1 if _i < 10 else 0.86), "R", "S")
add(0x1F100, row(["zero", "period"]), "R", "S")
for _i in range(10):
    add(0x1F101 + _i, row([DIGITS[_i], "comma"]), "R", "S")
for _uv, _t in {0x1F16A: "MC", 0x1F16B: "MD", 0x1F16C: "MR"}.items():
    add(_uv, lambda P, t=_t: line(P, list(t), 0.46, P.W * 0.72 + clear(P), P.nw * 0.7, P.cap * 0.77, 0.44), "S", "O", w=0.72)

# ---------------------------------------------------------------- control pictures: small capitals stepping down


def steps(text):
    def fn(P):
        items = names(text); n = len(items); sc = 0.44 if n == 3 else 0.50; w = min(P.W, 84) * 0.66; k = P.cap - 2 * P.w
        out, x = [], 0
        for i, c in enumerate(items):
            st = xform(B(c, P), sc * 0.92, sc, 0, 0); b = _bounds(st)
            out += _shift(st, x - b[0], P.cap * (1 - sc) * (1 - i / (n - 1)))
            x += b[2] - b[0] + (w + clear(P) * 0.8) * (1 if n == 3 else 0.6)
        return out
    return fn


_CTRL = "NUL SOH STX ETX EOT ENQ ACK BEL BS HT LF VT FF CR SO SI DLE DC1 DC2 DC3 DC4 NAK SYN ETB CAN EM SUB ESC FS GS RS US SP DEL".split()
for _i, _t in enumerate(_CTRL):
    add(0x2400 + _i, steps(_t), "O", "O", w=0.66, cap=80)
add(0x2424, steps("NL"), "O", "O", w=0.66, cap=80)
add(0x2422, lambda P: B("b", P) + [S(-P.nw * 0.16, P.xh * 0.02).L(P.nw * 0.46, P.asc * 0.98)][:0] + [S(-P.nw * 0.24, P.asc * 0.66).L(P.nw * 0.34, P.asc * 0.98)], "O", "R")
add(0x2423, lambda P: [S(0, P.xh * 0.16).L(0, -P.xh * 0.10).L(P.nw * 1.1, -P.xh * 0.10).L(P.nw * 1.1, P.xh * 0.16)], "S", "S")
add(0x2425, lambda P: [S(i * (P.W + clear(P)) * 1.25, P.xh * 0.10).L(i * (P.W + clear(P)) * 1.25 + P.nw * 0.45, P.xh * 0.95) for i in range(3)], "D", "D", cap=96)
add(0x2426, lambda P: mirror_x(B("question", P), 0), "O", "O")

# ---------------------------------------------------------------- OCR signs
_h = lambda P: P.cap - P.W
add(0x2440, lambda P: (lambda a: [S(a * 0.55, P.w).C(0, P.w, 0, P.cap * 0.36, a * 0.55, P.cap * 0.36).L(a * 0.55, P.cap - P.w).L(a * 1.35, P.cap - P.w).L(a * 1.35, P.cap * 0.36)])(P.nw * 0.8))
add(0x2441, lambda P: (lambda a: [S(0, P.w).L(0, P.cap * 0.52).L(a, P.cap * 0.52), S(a, P.cap - P.w).L(a, P.w)])(P.nw * 0.8), "S", "S")
_fork = lambda P: (lambda a: [S(0, P.cap - P.w).L(0, P.cap * 0.48).L(a, P.cap * 0.48).L(a, P.cap - P.w), S(a / 2, P.cap * 0.48).L(a / 2, P.w)])(P.nw * 0.9)
add(0x2442, _fork, "S", "S"); add(0x2443, lambda P: rot(_fork(P), 180, P.nw * 0.45, P.cap / 2), "S", "S")
add(0x2444, lambda P: (lambda a: [S(0, P.cap * 0.30).L(0, P.w).L(a, P.w).L(a, P.cap * 0.30), S(0, P.cap * 0.70).L(0, P.cap - P.w).L(a, P.cap - P.w).L(a, P.cap * 0.70), S(a / 2, P.w).L(a / 2, P.cap - P.w)])(P.nw * 1.0), "S", "S")
add(0x2445, lambda P: (lambda a, y, h: [poly([(0, y + h), (0, y - h), (a, y + h), (a, y - h)])])(P.nw * 0.95, P.cap * 0.62, P.cap * 0.20), "S", "S")
_bars = lambda *rs: (lambda R: sum((rect(*[q * 100 for q in r]) for r in rs), Area()))
for _uv, _rs in {0x2446: ((0, .5, 1.1, 6.5), (2.2, 4.0, 4.4, 6.5), (2.2, .5, 4.4, 3.0)), 0x2447: ((0, 0, 1.3, 2.6), (1.9, 2.2, 3.2, 4.8), (3.8, 4.4, 5.1, 7.0)),
                 0x2448: ((0, 0, 1.0, 7), (1.7, 0, 2.7, 7), (3.6, 4.6, 6.0, 7)), 0x2449: ((0, .8, 1.3, 6.2), (2.0, .8, 3.3, 6.2), (4.0, .8, 5.3, 6.2))}.items():
    add(_uv, frozen(_uv, _bars(*_rs)), "S", "S")
add(0x244A, lambda P: [S(d, P.cap - P.w).L(d + P.nw * 0.62, P.w) for d in (0, (P.W + clear(P)) * 1.2)], "D", "D", cap=96)
