"""Phonetic Extensions and their Supplement, Latin Extended-E, -F and -G (Unicode coverage, batch 2, December 2026).

Most of these letters are a letter Arbux already has, turned, raised, or given a hook, a tail, a stroke or a tilde.
Imported in glyphs.py after more_marks.py; registers into glyphs.G.
"""
import skia
import more_letters as ml
import more_marks as mm
import scripts
from accents import _bounds, _shift, _hook_top
from glyphs import S, Dot, m, ring, pr, clear
from more_letters import (add, low, like, raised, B, over, x1, turn, rev, flip, sc, turned, reversed_, slash, retro, palatal, digraph, small, arc, _mid, _dbl_a, _alpha, _plain_l, _ou, _Ezh, SUB_Y)


# ---------------------------------------------------------------- helpers
def quarter(st, cw=True):
    """Lying on its side: a quarter turn, moved back onto the baseline and to the left edge."""
    mt = skia.Matrix(); mt.setRotate(-90 if cw else 90)
    out = []
    for s in st:
        if isinstance(s, Dot):
            out.append(Dot(s.y, -s.x, s.r) if cw else Dot(-s.y, s.x, s.r))
        else:
            s.p.transform(mt); out.append(s)
    return out


def lying(name, k=1.0, cw=True):
    """A letter on its side, centred in the x-height."""
    def fn(P):
        st = quarter(B(name, P) if isinstance(name, (str, int)) else name(P), cw)
        x0, y0, _, y1_ = _bounds(st)
        return _shift(st, -x0, P.xh / 2 - (y0 + y1_) / 2)
    return fn


def wave(P, cx, y, a, h=None):
    """A tilde drawn through a letter: half-width a."""
    h = h or P.xh * 0.10
    return S(cx - a, y - h * 0.5).C(cx - a * 0.6, y + h, cx - a * 0.2, y + h * 0.7, cx, y).C(cx + a * 0.2, y - h * 0.7, cx + a * 0.6, y - h, cx + a, y + h * 0.5)


def tilded(name, y=0.48, x=None, a=None):
    """A letter with a tilde through its middle. x, a in n-widths; by default it spans the letter."""
    def fn(P):
        st = B(name, P); c = _mid(st) if x is None else P.nw * x
        half = (x1(st) - _bounds(st)[0]) / 2 + P.nw * 0.20 if a is None else P.nw * a
        return st + [wave(P, c, P.xh * y, half)]
    return fn


def at_right(name, tail, dx=0.0):
    """A tail on the letter's right stem."""
    return lambda P: (lambda st: st + [tail(P, x1(st) + P.nw * dx)])(B(name, P) if isinstance(name, (str, int)) else name(P))


def at(name, tail, x):
    """A tail at x (n-widths), for letters whose stem is not on the right."""
    return lambda P: (B(name, P) if isinstance(name, (str, int)) else name(P)) + [tail(P, P.nw * x)]


def under(P, x):
    """Palatal hook under a round letter: leaves the middle of its base."""
    d = P.desc * 0.55; r = P.nw * 0.20
    return S(x, P.w).C(x + r * 1.5, P.w * 0.4, x + r * 1.5, d, x + r * 0.2, d).L(x - r * 0.5, d)


def off_right(P, st, y=0.16):
    """Retroflex tail for letters that end in an open curve (e, c, open e): it leaves the lower right end."""
    x = x1(st) - P.nw * 0.10; d = P.desc * 0.62; r = P.nw * 0.24
    return S(x, P.xh * y).C(x, P.w * 0.6, x - r * 0.4, P.w * 0.3, x - r * 0.4, d + r * 0.8).C(x - r * 0.4, d + r * 0.1, x, d, x + r * 0.7, d)


curved = lambda name: (lambda P: (lambda st: st + [off_right(P, st)])(B(name, P)))
crossed_tail = lambda P, x: S(x, P.w * 2).L(x, P.desc * 0.35).C(x, P.desc * 0.85, x - P.nw * 0.42, P.desc * 0.95, x - P.nw * 0.40, P.desc * 0.55).C(
    x - P.nw * 0.38, P.desc * 0.22, x - P.nw * 0.05, P.desc * 0.35, x + P.nw * 0.24, P.desc * 0.55)


def low_ring(P, cx, cy=None):
    r = P.nw * 0.12 + P.w * 0.5
    return ring(cx, r + P.w * 0.4 if cy is None else cy, r, r, 2.0)


# ================================================================ Phonetic Extensions: small capitals and turned letters
for _uv, _n, _l, _r in [(0x1D00, "A", "D", "D"), (0x1D01, "AE", "D", "O"), (0x1D05, "D", "S", "R"), (0x1D06, "Eth", "O", "R"), (0x1D07, "E", "S", "O"),
                        (0x1D0A, "J", "O", "S"), (0x1D0B, "K", "S", "D"), (0x1D0C, "Lslash", "O", "O"), (0x1D0D, "M", "S", "S"), (0x1D18, "P", "S", "R"),
                        (0x1D1B, "T", "O", "O"), (0x1D1C, "U", "S", "S"), (0x1D26, 0x393, "S", "O"), (0x1D27, 0x39B, "D", "D"), (0x1D28, 0x3A0, "S", "S"),
                        (0x1D29, 0x3A1, "S", "R"), (0x1D2A, 0x3A8, "S", "S")]:
    low(_uv, _l, _r, sc(_n))
low(0x1D2B, "D", "S", lambda P: scripts.El(small(P)))
for _uv, _n in [(0x1D04, "c"), (0x1D0F, "o"), (0x1D20, "v"), (0x1D21, "w"), (0x1D22, "z"), (0x1D10, 0x254)]:
    like(_uv, _n)                                                       # these small capitals are their small letters
low(0x1D02, "O", "O", lambda P: turn(B("ae", over(P, a_form="double")), P.xh))
low(0x1D03, "O", "R", lambda P: sc("B")(P) + [S(-P.nw * 0.24, P.xh / 2).L(P.nw * 0.30, P.xh / 2)])
low(0x1D08, "O", "R", turned(0x3B5))
low(0x1D09, "O", "O", turned("i"))
low(0x1D0E, "S", "S", lambda P: rev(sc("N")(P)))
low(0x1D11, "R", "R", lying("o"))
low(0x1D12, "R", "R", lying(0x254, cw=False))
low(0x1D13, "R", "R", lambda P: slash(lying("o")(P), P, P.xh, 0.0))
low(0x1D14, "O", "R", turned("oe"))
low(0x1D15, "R", "R", lambda P: _ou(P, P.nw * 0.96, P.xh))
_half = lambda a0, a1: (lambda P: (lambda rx: [arc(rx, P.xh / 2, rx, m(P)["ry"], a0, a1, P.n)])(P.nw * 0.52))
low(0x1D16, "R", "R", _half(180, 0))
low(0x1D17, "R", "R", _half(180, 360))
low(0x1D19, "D", "S", lambda P: rev(sc("R")(P)))
low(0x1D1A, "D", "S", lambda P: turn(sc("R")(P), P.xh))
low(0x1D1D, "O", "O", lying("u", cw=False))
low(0x1D1E, "O", "O", lambda P: (lambda st, r: st + [Dot(_bounds(st)[0] - P.nw * 0.34 - r, P.xh / 2 + s * max(P.nw * 0.26, r + clear(P) * 0.6), r) for s in (1, -1)])(lying("u", cw=False)(P), pr(P) * 0.92))
low(0x1D1F, "O", "O", lying("m"))
low(0x1D23, "O", "R", lambda P: _Ezh(small(P)))
low(0x1D24, "O", "O", lambda P: (lambda w, k: [S(w, P.w).L(0, P.w).C(0, P.xh * 0.40, w * 0.98, P.xh * 0.44, w * 0.98, P.xh * 0.70)
                                                .C(w * 0.98, P.xh * 0.90, w * 0.80, k["X"] + P.ov, w * 0.50, k["X"] + P.ov).C(w * 0.18, k["X"] + P.ov, 0, P.xh * 0.90, 0, P.xh * 0.72)
                                                .C(0, P.xh * 0.50, w * 0.34, P.xh * 0.46, w * 0.52, P.xh * 0.45)])(P.nw * 0.92, m(P)))
low(0x1D25, "O", "O", lambda P: (lambda w, k: [S(0, P.w).C(w * 0.18, P.w - P.ov, w * 0.42, P.xh * 0.14, w * 0.50, P.xh * 0.34)
                                                .C(w * 0.20, P.xh * 0.42, w * 0.08, k["X"] + P.ov, w * 0.50, k["X"] + P.ov).C(w * 0.92, k["X"] + P.ov, w * 0.80, P.xh * 0.42, w * 0.50, P.xh * 0.34)
                                                .C(w * 0.58, P.xh * 0.14, w * 0.82, P.w - P.ov, w, P.w)])(P.nw * 1.20, m(P)))

# ================================================================ raised and lowered letters
for _uv, _n in [(0x1D2C, "A"), (0x1D2D, "AE"), (0x1D2E, "B"), (0x1D2F, lambda P: B("B", P) + [S(-P.capw * 0.24, P.cap * 0.53).L(P.capw * 0.30, P.cap * 0.53)]),
                (0x1D30, "D"), (0x1D31, "E"), (0x1D32, 0x18E), (0x1D33, "G"), (0x1D34, "H"), (0x1D35, 0x26A), (0x1D36, "J"), (0x1D37, "K"), (0x1D38, "L"),
                (0x1D39, "M"), (0x1D3A, "N"), (0x1D3B, lambda P: rev(B("N", P))), (0x1D3C, "O"), (0x1D3D, 0x222), (0x1D3E, "P"), (0x1D3F, "R"), (0x1D40, "T"),
                (0x1D41, "U"), (0x1D42, "W"), (0x1D43, _dbl_a), (0x1D44, 0x250), (0x1D45, 0x251), (0x1D46, 0x1D02), (0x1D47, "b"), (0x1D48, "d"), (0x1D49, "e"),
                (0x1D4A, 0x259), (0x1D4B, 0x3B5), (0x1D4C, 0x1D08), (0x1D4D, "g"), (0x1D4E, 0x1D09), (0x1D4F, "k"), (0x1D50, "m"), (0x1D51, 0x14B), (0x1D52, "o"),
                (0x1D53, 0x254), (0x1D54, 0x1D16), (0x1D55, 0x1D17), (0x1D56, "p"), (0x1D57, "t"), (0x1D58, "u"), (0x1D59, 0x1D1D), (0x1D5A, 0x26F), (0x1D5B, "v"),
                (0x1D5C, 0x1D25), (0x1D5D, 0x3B2), (0x1D5E, 0x3B3), (0x1D5F, 0x3B4), (0x1D60, 0x3C6), (0x1D61, 0x3C7), (0x1D78, lambda P: B("H", small(P))),
                (0x1D9B, 0x252), (0x1D9C, "c"), (0x1D9D, 0x255), (0x1D9E, 0xF0), (0x1D9F, 0x25C), (0x1DA0, "f"), (0x1DA1, 0x25F), (0x1DA2, "g"), (0x1DA3, 0x265),
                (0x1DA4, 0x268), (0x1DA5, 0x3B9), (0x1DA6, 0x26A), (0x1DA8, 0x29D), (0x1DA9, 0x26D), (0x1DAB, 0x29F), (0x1DAC, 0x271), (0x1DAD, 0x270),
                (0x1DAE, 0x272), (0x1DAF, 0x273), (0x1DB0, 0x274), (0x1DB1, 0x275), (0x1DB2, 0x278), (0x1DB3, 0x282), (0x1DB4, 0x283), (0x1DB5, 0x1AB), (0x1DB6, 0x289),
                (0x1DB7, 0x28A), (0x1DB8, 0x1D1C), (0x1DB9, 0x28B), (0x1DBA, 0x28C), (0x1DBB, "z"), (0x1DBC, 0x290), (0x1DBD, 0x291), (0x1DBE, 0x292), (0x1DBF, 0x3B8)]:
    raised(_uv, _n)
for _uv, _n in [(0x1D62, "i"), (0x1D63, "r"), (0x1D64, "u"), (0x1D65, "v"), (0x1D66, 0x3B2), (0x1D67, 0x3B3), (0x1D68, 0x3C1), (0x1D69, 0x3C6), (0x1D6A, 0x3C7)]:
    raised(_uv, _n, SUB_Y)

# ================================================================ middle tildes, strokes and other letters
low(0x1D6B, "S", "O", digraph("u", "e"))
add(0x1D6C, "O", "R", tilded("b", 1.16, 0.0, 0.34))
add(0x1D6D, "R", "O", lambda P: (lambda st: st + [wave(P, x1(st), P.xh * 1.16, P.nw * 0.34)])(B("d", P)))
add(0x1D6E, "O", "O", lambda P: (lambda st: st + [wave(P, P.nw * 0.20, P.xh * 0.46, P.nw * 0.38)])(B("f", P)))
low(0x1D6F, "O", "O", tilded("m"))
low(0x1D70, "O", "O", tilded("n"))
low(0x1D71, "O", "O", tilded("p"))
low(0x1D72, "O", "O", tilded("r", 0.42, 0.04, 0.36))
low(0x1D73, "O", "O", tilded(0x27E, 0.42, 0.04, 0.36))
low(0x1D74, "O", "O", tilded("s"))
low(0x1D75, "O", "O", tilded("t", 0.42, 0.24, 0.38))
low(0x1D76, "O", "O", tilded("z", 0.50))
low(0x1D77, "S", "R", turned("g"))
low(0x1D79, "O", "R", lambda P: (lambda w, d: [S(0, m(P)["X"]).L(w * 0.96, m(P)["X"]).C(w * 0.30, P.xh * 0.72, w * 0.10, P.xh * 0.40, w * 0.52, P.xh * 0.34)
                                                .C(w * 1.02, P.xh * 0.26, w * 1.10, d, w * 0.48, d).C(w * 0.20, d, w * 0.02, d + P.xh * 0.12, 0, d + P.xh * 0.26)])(P.nw * 0.94, m(P)["D"]))
add(0x1D7A, "O", "S", lambda P: (lambda t: (lambda h: t + h + [S(P.nw * 0.05, P.xh * 0.30).L(x1(h) + P.nw * 0.12, P.asc * 0.92)])(_shift(B("h", P), x1(t) + P.nw * 0.30)))(B("t", P)))
low(0x1D7B, "O", "O", lambda P: B(0x26A, P) + [S(-P.nw * 0.30, P.xh / 2).L(P.nw * 0.30, P.xh / 2)])
low(0x1D7C, "O", "O", lambda P: B(0x3B9, P) + [S(-P.nw * 0.28, P.xh * 0.50).L(P.nw * 0.28, P.xh * 0.50)])
low(0x1D7E, "O", "O", lambda P: sc("U")(P) + [S(-P.nw * 0.20, P.xh * 0.46).L(P.nw * 1.22, P.xh * 0.46)])
low(0x1D7F, "O", "O", lambda P: B(0x28A, P) + [S(-P.nw * 0.10, P.xh * 0.42).L(P.nw * 1.24, P.xh * 0.42)])

# ================================================================ palatal and retroflex hooks
add(0x1D80, "S", "R", lambda P: B("b", P) + [under(P, P.nw * 0.56)])
add(0x1D81, "R", "S", at_right("d", palatal))
add(0x1D82, "O", "O", lambda P: (lambda st: st + [palatal(P, _bounds(st[:1])[0])])(B("f", P)))
low(0x1D83, "R", "O", lambda P: (lambda st, x: st + [S(x, P.w * 2).C(x + P.nw * 0.10, 0, x + P.nw * 0.40, P.w, x + P.nw * 0.40, P.desc * 0.35).C(x + P.nw * 0.40, P.desc * 0.8, x + P.nw * 0.25, m(P)["D"], x + P.nw * 0.10, m(P)["D"])])(B("g", P), x1(B("g", P))))
add(0x1D84, "S", "D", lambda P: (lambda st: st + [palatal(P, x1(st) - P.w * 0.3)])(B("k", P)))
add(0x1D85, "S", "S", lambda P: _plain_l(P) + [palatal(P, 0)])
low(0x1D86, "S", "S", at_right("m", palatal))
low(0x1D87, "S", "S", at_right("n", palatal))
low(0x1D88, "S", "R", lambda P: B("p", P) + [under(P, P.nw * 0.60)])
low(0x1D89, "S", "O", at("r", palatal, 0.0))
low(0x1D8A, "O", "O", lambda P: B("s", P) + [under(P, P.nw * 0.44)])
add(0x1D8B, "O", "O", lambda P: (lambda r: [S(2 * r, m(P)["A"] - r * 0.25).C(1.8 * r, m(P)["A"], r, m(P)["A"] + P.ov, r, m(P)["A"] - r).L(r, P.w), palatal(P, r)])(P.nw * 0.30))
low(0x1D8C, "D", "D", lambda P: (lambda st: st + [palatal(P, _mid(st))])(B("v", P)))
low(0x1D8D, "D", "D", lambda P: (lambda st: st + [palatal(P, x1(st))])(B("x", P)))
low(0x1D8E, "D", "O", lambda P: (lambda st: st + [palatal(P, x1(st))])(B("z", P)))
low(0x1D8F, "O", "O", lambda P: at_right(_dbl_a, retro)(P))
low(0x1D90, "R", "O", at_right(_alpha, retro))
add(0x1D91, "R", "O", at_right(0x257, lambda P, x: retro(P, _bounds(B("d", P))[2])))
low(0x1D92, "R", "O", curved("e"))
low(0x1D93, "R", "O", curved(0x3B5))
low(0x1D94, "O", "O", lambda P: (lambda st: st + [retro(P, _mid(st), P.w)])(B(0x25C, P)))
low(0x1D95, "O", "O", lambda P: (lambda st: st + [off_right(P, st, 0.34)])(B(0x259, P)))
low(0x1D96, "S", "O", at("i", retro, 0.0))
low(0x1D97, "O", "O", lambda P: (lambda st: st + [retro(P, _mid(st), P.w)])(B(0x254, P)))
add(0x1D98, "O", "O", lambda P: (lambda r: [S(2 * r, m(P)["A"] - r * 0.25).C(1.8 * r, m(P)["A"], r, m(P)["A"] + P.ov, r, m(P)["A"] - r).L(r, P.w), retro(P, r)])(P.nw * 0.30))
low(0x1D99, "S", "O", at_right("u", retro))
low(0x1D9A, "O", "O", lambda P: (lambda st: st + [S(_mid(st) + P.nw * 0.06, m(P)["D"]).C(_mid(st) + P.nw * 0.10, P.desc * 1.25, _mid(st) + P.nw * 0.30, P.desc * 1.28, _mid(st) + P.nw * 0.56, P.desc * 1.24)])(
    ml.ezh(P, P.nw * 0.92, m(P)["X"], P.desc * 0.55, P.xh * 0.48)))
raised(0x1DA7, 0x1D7B); raised(0x1DAA, 0x1D85)

# ================================================================ Latin Extended-E: German and Americanist dialect letters
low(0xAB30, "O", "O", lambda P: _alpha(P) + [S(-P.nw * 0.18, P.xh * 0.48).L(x1(_alpha(P)) + P.nw * 0.20, P.xh * 0.48)])
low(0xAB31, "O", "R", lambda P: (lambda a: a + _shift(rev(B(0x259, P)), x1(a)))(_dbl_a(P)))
low(0xAB32, "R", "O", lambda P: [S(P.nw * 0.10, P.xh * 0.26).L(P.nw * 0.90, P.xh * 0.62).arc(P.nw * 0.50, P.xh / 2, P.nw * 0.47, m(P)["ry"], 24, 322, P.n)])
low(0xAB33, "O", "O", lambda P: B("e", P) + [S(-P.nw * 0.20, P.xh * 0.52).L(P.nw * 0.20, P.xh * 0.52)])
low(0xAB34, "O", "O", lambda P: B("e", P) + [S(P.nw * 0.08, P.xh * 0.38).C(-P.nw * 0.10, P.xh * 0.62, -P.nw * 0.36, P.xh * 0.50, -P.nw * 0.36, P.xh * 0.18)])
add(0xAB35, "O", "O", lambda P: (lambda st: st[:1] + [S(_bounds(st[:1])[0], m(P)["X"]).L(P.nw * 0.62, m(P)["X"])])(B("f", P)))
low(0xAB36, "R", "O", lambda P: (lambda d, k: [S(x1(d), m(P)["X"]).L(x1(d), P.desc * 0.30).C(x1(d), P.desc * 0.92, k * 0.10, P.desc * 1.05, k * 0.10, P.desc * 0.62)
                                              .C(k * 0.12, P.desc * 0.28, k * 0.80, P.desc * 0.40, k * 1.30, P.desc * 0.72)] + d[1:])(_alpha(P), P.nw))
add(0xAB37, "O", "O", lambda P: _plain_l(P) + [S(-P.nw * 0.34, P.asc * 0.42).C(-P.nw * 0.42, P.asc * 0.62, -P.nw * 0.10, P.asc * 0.62, 0, P.asc * 0.52).C(P.nw * 0.10, P.asc * 0.42, P.nw * 0.42, P.asc * 0.42, P.nw * 0.34, P.asc * 0.62)])
add(0xAB38, "O", "O", lambda P: _plain_l(P) + [wave(P, 0, P.asc * 0.52 + s * max(P.asc * 0.085, (P.W + clear(P)) * 0.62), P.nw * 0.34) for s in (1, -1)])
add(0xAB39, "O", "O", lambda P: _plain_l(P) + [ring(0, P.asc * 0.52, P.nw * 0.24, P.nw * 0.22, 2.0)])
for _uv, _n in [(0xAB3A, "m"), (0xAB3B, "n")]:
    low(_uv, "S", "O", at_right(_n, crossed_tail))
low(0xAB3C, "S", "O", lambda P: (lambda nw, d: [S(0, P.w).L(0, m(P)["X"])] + [B("n", P)[1], S(nw, P.w * 3).L(nw, P.desc * 0.30).C(nw, d, nw * 0.45, d, nw * 0.45, P.desc * 0.60)
                                               .C(nw * 0.45, P.desc * 0.30, nw * 0.90, P.desc * 0.34, nw * 1.32, P.desc * 0.66)])(P.nw, P.desc * 0.95))
_blacko = lambda P: [S(P.nw * 0.44, m(P)["X"] + P.ov).C(P.nw * 0.10, P.xh * 0.78, 0, P.xh * 0.62, 0, P.xh * 0.50).C(0, P.xh * 0.36, P.nw * 0.10, P.xh * 0.22, P.nw * 0.44, P.w - P.ov)
                     .C(P.nw * 0.78, P.xh * 0.22, P.nw * 0.88, P.xh * 0.36, P.nw * 0.88, P.xh * 0.50).C(P.nw * 0.88, P.xh * 0.62, P.nw * 0.78, P.xh * 0.78, P.nw * 0.44, m(P)["X"] + P.ov)]
low(0xAB3D, "R", "R", _blacko)
low(0xAB3E, "R", "R", lambda P: slash(_blacko(P), P, P.xh))
low(0xAB3F, "O", "R", lambda P: slash(B(0x254, P), P, P.xh))
low(0xAB40, "R", "O", lambda P: rev(turn(B("oe", P), P.xh)))
_oe_t = lambda P: turn(B("oe", P), P.xh)
low(0xAB41, "O", "R", lambda P: slash(_oe_t(P), P, P.xh))
low(0xAB42, "O", "R", lambda P: (lambda st: st + [S(-P.nw * 0.02, P.xh * 0.50).L(x1(st) + P.nw * 0.18, P.xh * 0.50)])(_oe_t(P)))
_open_oo = lambda P: (lambda a: a + _shift(turn(B("o", P), P.xh), x1(a) - 0))(turn(B("c", P), P.xh))
low(0xAB43, "O", "R", _open_oo)
low(0xAB44, "O", "R", lambda P: slash(_open_oo(P), P, P.xh))
low(0xAB45, "O", "O", lambda P: (lambda w: [S(w / 2, m(P)["X"]).L(w / 2, P.xh * 0.58).C(w * 0.10, P.xh * 0.56, 0, P.xh * 0.34, 0, P.w), S(w / 2, P.xh * 0.58).C(w * 0.90, P.xh * 0.56, w, P.xh * 0.34, w, P.w)])(P.nw * 0.86))
low(0xAB46, "S", "O", lambda P: (lambda st: st + [S(x1(st) - P.w * 0.2, P.w).C(x1(st) + P.nw * 0.06, P.desc * 0.35, x1(st) + P.nw * 0.12, P.desc * 0.55, x1(st) + P.nw * 0.36, P.desc * 0.55)])(sc("R")(P)))
low(0xAB47, "S", "O", lambda P: [S(0, P.w).L(0, m(P)["X"]).L(P.nw * 0.26, m(P)["X"])])
_rr = lambda P: [S(0, P.w).L(0, m(P)["X"])] + [s for k in (0, 1) for s in [S(P.nw * 0.40 * k, P.xh * (0.60 if not k else 0.80)).C(P.nw * (0.40 * k + 0.05), m(P)["X"] + P.ov, P.nw * (0.40 * k + 0.22), m(P)["X"] + P.ov, P.nw * (0.40 * k + 0.36), m(P)["X"] - P.xh * 0.10)]]
low(0xAB48, "S", "O", _rr)
low(0xAB49, "O", "O", at("r", crossed_tail, 0.0))
low(0xAB4A, "O", "O", lambda P: _rr(P) + [crossed_tail(P, 0)])
_script_r = lambda P: (lambda w: [S(0, P.xh * 0.80).C(w * 0.10, P.xh * 1.02, w * 0.30, m(P)["X"], w * 0.50, P.xh * 0.86).L(w, m(P)["X"]).L(w, P.w)])(P.nw * 0.76)
low(0xAB4B, "O", "S", _script_r)
low(0xAB4C, "O", "O", lambda P: _script_r(P) + [low_ring(P, P.nw * 0.76 + P.nw * 0.12 + P.w * 0.5)])
add(0xAB4D, "O", "O", lambda P: (lambda r: [S(2 * r, m(P)["A"] - r * 0.25).C(1.8 * r, m(P)["A"], r, m(P)["A"] + P.ov, r, m(P)["A"] - r).L(r, P.w + r).C(r, P.w - P.ov, r * 0.2, P.w, 0, P.w + r * 0.25)])(P.nw * 0.30))
_u_short = lambda P: (lambda nw: [S(0, m(P)["X"]).L(0, P.xh * 0.40).C(0, P.xh * 0.1, nw * 0.2, P.w - P.ov, nw * 0.46, P.w - P.ov).C(nw * 0.75, P.w - P.ov, nw, P.xh * 0.16, nw, P.xh * 0.36), S(nw, P.xh * 0.66).L(nw, P.w)])(P.nw)
low(0xAB4E, "S", "S", _u_short)
low(0xAB4F, "O", "O", lambda P: _u_short(P) + [S(-P.nw * 0.20, P.xh * 0.48).L(P.nw * 1.20, P.xh * 0.48)])
low(0xAB50, "S", "S", lambda P: (lambda w, st: st + [S(w / 2, P.xh * 0.50).L(w / 2, P.w), Dot(w / 2, P.xh * 0.80, min(pr(P), w / 2 - P.w - clear(P) * 0.8))])(P.nw * 1.30, B("u", over(P, nw=P.nw * 1.30))))
low(0xAB51, "S", "S", lambda P: turn(B(0xAB50, P), P.xh))
low(0xAB52, "O", "S", lambda P: (lambda st: st + [S(0, m(P)["X"] - P.xh * 0.12).C(0, m(P)["X"] + P.ov, -P.nw * 0.30, m(P)["X"] + P.ov, -P.nw * 0.34, P.xh * 0.72)])(B("u", P)))
like(0xAB53, 0x3C7)
_x_ring = lambda st, P, y: (lambda r, x: st + [ring(x + r * 0.7, y + r * 0.3, r, r, 2.0)])(P.nw * 0.10 + P.w * 0.6, x1(st))
low(0xAB54, "D", "O", lambda P: _x_ring(B(0x3C7, P), P, m(P)["D"] + P.nw * 0.10))
low(0xAB55, "D", "D", lambda P: B(0x3C7, P) + [S(-P.nw * 0.10, m(P)["D"]).L(P.nw * 0.26, m(P)["D"])])
low(0xAB56, "D", "O", lambda P: _x_ring(B("x", P), P, P.w))
_x_leg = lambda P: (lambda w: [S(0, m(P)["X"]).L(w, P.w), S(w, m(P)["X"]).L(-w * 0.45, m(P)["D"])])(P.nw * 0.92)
low(0xAB57, "D", "D", _x_leg)
low(0xAB58, "D", "O", lambda P: _x_ring(_x_leg(P)[1:] + _x_leg(P)[:1], P, P.w))
low(0xAB59, "D", "D", lambda P: _x_leg(P) + [S(-P.nw * 0.70, m(P)["D"]).L(-P.nw * 0.20, m(P)["D"])])
low(0xAB5A, "S", "S", lambda P: (lambda st, nw: st + [S(nw * 0.70, P.w * 0.8 + P.xh * 0.10).L(nw * 0.70, P.desc * 0.35).C(nw * 0.70, P.desc * 0.8, nw * 0.5, m(P)["D"], nw * 0.12, m(P)["D"])])(
    [S(0, m(P)["X"]).L(0, P.xh * 0.40).C(0, P.xh * 0.1, P.nw * 0.2, P.w - P.ov, P.nw * 0.46, P.w - P.ov).C(P.nw * 0.75, P.w - P.ov, P.nw, P.xh * 0.16, P.nw, P.xh * 0.40).L(P.nw, m(P)["X"])], P.nw))
mm.alone(0xAB5B, lambda P: [arc(0, P.xh * 1.22 + s * max(P.xh * 0.13, P.W * 0.5 + clear(P) * 0.6) + s * P.xh * 0.08, P.nw * 0.32, P.xh * 0.10, *((200, 340) if s > 0 else (160, 20))) for s in (1, -1)])
low(0xAB60, "S", "R", lambda P: (lambda s: [S(0, P.w).L(0, m(P)["X"]).L(P.nw * 0.62, m(P)["X"])] + _shift(s, P.nw * 0.62))(scripts.Soft(small(P))) + [S(P.nw * 0.62, P.xh * 0.5).L(P.nw * 0.62, m(P)["X"])])
low(0xAB61, "S", "O", lambda P: [S(0, P.w).L(0, m(P)["X"]), S(0, P.xh * 0.52).L(P.nw * 0.44, P.xh * 0.52)] + _shift(B("e", P), P.nw * 0.42))
low(0xAB62, "O", "O", digraph(0x254, "e"))
low(0xAB63, "S", "R", lambda P: (lambda u: u + _shift(B("o", P), x1(u)))([S(0, m(P)["X"]).L(0, P.xh * 0.36).C(0, P.w, P.nw * 0.2, P.w - P.ov, P.nw * 0.46, P.w - P.ov).C(P.nw * 0.75, P.w - P.ov, P.nw * 0.96, P.xh * 0.2, P.nw * 0.96, P.xh * 0.5)]))
low(0xAB64, "R", "O", lambda P: (lambda st: st + [S(x1(st), P.xh * 0.70).C(x1(st), m(P)["X"], x1(st) + P.nw * 0.10, m(P)["X"], x1(st) + P.nw * 0.26, m(P)["X"])])(flip(_alpha(P), P.xh)))
low(0xAB65, "R", "R", sc(0x3A9))
add(0xAB66, "R", "O", lambda P: (lambda d: d + _shift(B(0x290, over(P, nw=P.nw * 0.86)), x1(d)))(B("d", P)))
low(0xAB67, "O", "O", lambda P: (lambda t: t + _shift(B(0x282, P), x1(t) + P.nw * 0.13 + P.w))(B("t", P)))
low(0xAB68, "O", "O", lambda P: (lambda st: st + [wave(P, x1(st), P.xh * 0.58, P.nw * 0.36)])(B(0x279, P)))
_tack = lambda s: (lambda P: [S(0, P.cap * 0.32).L(0, P.cap * 0.84), S(0, P.cap * 0.58).L(s * P.nw * 0.44, P.cap * 0.58)])
add(0xAB6A, "O", "O", _tack(-1)); add(0xAB6B, "O", "O", _tack(1))
for _uv, _n in [(0xAB5C, 0x267), (0xAB5D, 0xAB37), (0xAB5E, 0x26B), (0xAB5F, 0xAB52), (0xAB69, 0x28D)]:
    raised(_uv, _n)

# ================================================================ Latin Extended-G: for transcribing disordered speech and Swedish dialects
_trill = lambda P, x0, x1_: S(x0, P.asc + P.xh * 0.16).L(x1_, P.asc + P.xh * 0.16)
low(0x1DF01, "S", "R", lambda P: rev(B("g", P)))
low(0x1DF02, "S", "R", lambda P: turn(sc("G")(P), P.xh))
add(0x1DF03, "D", "S", reversed_("k"))
low(0x1DF04, "O", "O", lambda P: sc("L")(P) + [S(P.nw * 0.34, P.xh * 0.54).C(P.nw * 0.10, P.xh * 0.46, -P.nw * 0.40, P.xh * 0.46, -P.nw * 0.40, P.xh * 0.62)
                                              .C(-P.nw * 0.40, P.xh * 0.76, -P.nw * 0.12, P.xh * 0.72, 0, P.xh * 0.54)])
add(0x1DF05, "S", "O", lambda P: _plain_l(P) + _shift(B(0x1D9A, P), P.nw * 0.02 + P.w))
_belt = lambda P, x, y: S(x + P.nw * 0.34, y).C(x + P.nw * 0.10, y - P.xh * 0.08, x - P.nw * 0.42, y - P.xh * 0.08, x - P.nw * 0.42, y + P.xh * 0.10).C(x - P.nw * 0.42, y + P.xh * 0.24, x - P.nw * 0.12, y + P.xh * 0.20, x, y + P.xh * 0.02)
add(0x1DF06, "O", "D", lambda P: (lambda st: st + [_belt(P, P.nw * 0.24, P.xh * 1.20)])(B(0x28E, P)))
low(0x1DF07, "S", "S", lambda P: rev(B(0x14B, P)))
low(0x1DF08, "O", "O", lambda P: (lambda st: st + [retro(P, x1(st))])(B(0x27A, P)))
add(0x1DF09, "O", "O", lambda P: (lambda t, x0: [S(x0, P.asc - P.w - P.nw * 0.18).L(x0, P.w * 2), t[1], _hook_top(P, x0, P.asc - P.w - P.nw * 0.18), retro(P, x0, P.w * 3)])(B("t", P), P.nw * 0.22))
add(0x1DF0A, "S", "O", lambda P: [S(0, m(P)["A"]).L(0, P.xh * 0.42), retro(P, 0, P.xh * 0.18)])
_eshbar = lambda P: [S(P.nw * 0.30 - P.nw * 0.36, y).L(P.nw * 0.30 + P.nw * 0.36, y) for y in (P.xh * 0.36, P.xh * 0.36 + max(P.xh * 0.24, P.W + clear(P)))]
add(0x1DF0B, "O", "O", lambda P: B(0x283, P) + _eshbar(P))
add(0x1DF0C, "O", "O", lambda P: B(0x286, P) + _shift(_eshbar(P), P.nw * 0.02))
add(0x1DF0D, "O", "O", lambda P: (lambda x0: [S(x0, P.w * 1.2 + P.xh * 1.08).L(x0, P.w + P.xh * 0.02), S(x0 - P.nw * 0.32, P.w + P.xh * 0.24).L(x0 + P.nw * 0.34, P.w + P.xh * 0.24), S(x0, P.xh * 1.14).C(x0, P.xh * 1.30, x0 - P.nw * 0.34, P.xh * 1.32, x0 - P.nw * 0.34, P.xh * 1.14)] + [crossed_tail(P, x0)])(P.nw * 0.40))
add(0x1DF0E, "O", "O", lambda P: (lambda w, r: [S(w * 0.46, m(P)["A"]).L(w * 0.46, P.asc * 0.62).C(w * 0.46, P.asc * 0.48, w, P.asc * 0.44, w, P.asc * 0.24).C(w, P.w - P.ov, w * 0.10, P.w - P.ov * 2, w * 0.10, P.asc * 0.20)
                                                .C(w * 0.10, P.asc * 0.36, w * 0.60, P.asc * 0.34, w * 0.66, P.asc * 0.20)])(P.nw * 0.90, 0))
add(0x1DF0F, "R", "O", lambda P: (lambda rx, t, b: [arc(rx, (t + b) / 2, rx, (t - b) / 2 + P.ov, 50, 292, P.n).C(rx * 2.1, b + P.xh * 0.02, rx * 2.4, b + P.xh * 0.40, rx * 1.75, b + P.xh * 0.38)
                                                .C(rx * 1.2, b + P.xh * 0.34, rx * 1.7, b + P.xh * 0.06, rx * 2.6, b - P.xh * 0.02)])(P.nw * 0.48, m(P)["A"], m(P)["D"]))
low(0x1DF10, "D", "S", lambda P: turn(sc("K")(P), P.xh))
add(0x1DF11, "S", "O", lambda P: _plain_l(P) + [S(0, P.xh * 0.56).C(0, m(P)["X"], P.nw * 0.16, m(P)["X"] + P.ov, P.nw * 0.32, m(P)["X"]).C(P.nw * 0.46, m(P)["X"] - P.xh * 0.04, P.nw * 0.50, P.xh * 0.86, P.nw * 0.50, P.xh * 0.70)])
_dezh_hook = lambda tail: (lambda P: (lambda d: d + _shift(tail(P), x1(d)))(B("d", P)))
_ezh_pal = lambda P: (lambda st: st + [S(_mid(st) + P.nw * 0.16, P.desc * 0.52).C(_mid(st) + P.nw * 0.60, P.desc * 0.50, _mid(st) + P.nw * 0.70, P.desc * 1.2, _mid(st) + P.nw * 0.30, P.desc * 1.2)])(ml.ezh(P, P.nw * 0.92, m(P)["X"], P.desc * 0.45, P.xh * 0.48))
add(0x1DF12, "R", "O", _dezh_hook(_ezh_pal))
add(0x1DF13, "O", "O", lambda P: B(0x26C, P) + [palatal(P, 0)])
low(0x1DF14, "S", "O", lambda P: (lambda nw: B(0x14B, P) + [S(nw, P.w * 2).C(nw * 1.08, 0, nw * 1.36, P.w, nw * 1.36, P.desc * 0.35).C(nw * 1.36, P.desc * 0.8, nw * 1.22, m(P)["D"], nw * 1.08, m(P)["D"])])(P.nw))
low(0x1DF15, "O", "S", at_right(0x279, palatal))
low(0x1DF16, "S", "O", at(0x27E, palatal, 0.0))
_tesh_with = lambda tail: (lambda P: (lambda st, r: st + [tail(P, x1(st) - r * 1.0)])(B("t", P) + _shift([S(P.nw * 0.60, m(P)["A"] - P.nw * 0.075).C(P.nw * 0.54, m(P)["A"], P.nw * 0.30, m(P)["A"] + P.ov, P.nw * 0.30, m(P)["A"] - P.nw * 0.30).L(P.nw * 0.30, P.w)], x1(B("t", P)) - P.nw * 0.10), P.nw * 0.30))
add(0x1DF17, "O", "O", _tesh_with(palatal))
low(0x1DF18, "O", "O", _ezh_pal)
add(0x1DF19, "R", "O", _dezh_hook(lambda P: B(0x1D9A, P)))
low(0x1DF1A, "O", "O", lambda P: B(0x1D96, P) + [S(-P.nw * 0.26, P.xh * 0.46).L(P.nw * 0.26, P.xh * 0.46)])
low(0x1DF1B, "R", "O", lambda P: (lambda st: st + [retro(P, _mid(st), P.w)])(B("o", P)))
add(0x1DF1C, "O", "O", _tesh_with(retro))
low(0x1DF1D, "R", "O", lambda P: (lambda st: st + [retro(P, _mid(st), P.w)])(B("c", P)))
low(0x1DF1E, "O", "O", lambda P: B("s", P) + [S(P.nw * 0.44, P.w - P.ov).L(P.nw * 0.44, P.desc * 0.30).C(P.nw * 0.44, P.desc * 0.85, P.nw * 0.04, P.desc * 0.95, P.nw * 0.04, P.desc * 0.55)
                                              .C(P.nw * 0.04, P.desc * 0.22, P.nw * 0.40, P.desc * 0.35, P.nw * 0.70, P.desc * 0.60)])
add(0x1DF00, "O", "S", lambda P: (lambda st: st + [_trill(P, _bounds(st)[0], x1(st)), ] + [S(x, P.asc + P.xh * 0.16).L(x, P.asc + P.xh * 0.04) for x in (_bounds(st)[0], x1(st))])(B(0x2A9, over(P, asc=P.asc - P.xh * 0.10))))


def _mid_left(name, x=0.0):
    """Mid-height left hook: an arm that leaves the stem at x-height and drops at its left end."""
    def fn(P):
        st = B(name, P); xs = P.nw * x
        return st + [S(xs, P.xh * 0.52).C(xs - P.nw * 0.05, m(P)["X"] + P.ov * 0.5, xs - P.nw * 0.52, m(P)["X"] + P.xh * 0.08, xs - P.nw * 0.58, P.xh * 0.60)]
    return fn


add(0x1DF25, "O", "S", lambda P: B("d", P) + [S(P.nw * 0.10, P.xh * 0.66).C(-P.nw * 0.06, m(P)["X"] + P.ov, -P.nw * 0.46, m(P)["X"] + P.xh * 0.06, -P.nw * 0.52, P.xh * 0.60)])
add(0x1DF26, "O", "S", lambda P: _plain_l(P) + [S(0, P.xh * 0.52).C(-P.nw * 0.05, m(P)["X"] + P.ov * 0.5, -P.nw * 0.52, m(P)["X"] + P.xh * 0.08, -P.nw * 0.58, P.xh * 0.60)])
low(0x1DF27, "O", "S", _mid_left("n"))
low(0x1DF28, "O", "O", _mid_left("r"))
low(0x1DF29, "O", "O", lambda P: B("s", P) + [S(P.nw * 0.06, P.xh * 0.72).C(-P.nw * 0.04, m(P)["X"] + P.ov, -P.nw * 0.46, m(P)["X"] + P.xh * 0.06, -P.nw * 0.52, P.xh * 0.60)])
low(0x1DF2A, "O", "O", _mid_left("t", 0.22))

# ================================================================ Latin Extended-F: raised phonetic letters
for _uv, _n in [(0x10780, lambda P: (lambda a: a + _shift(sc("A")(P), x1(a) - P.nw * 0.10))(sc("A")(P))),
                (0x10783, "ae"), (0x10784, 0x299), (0x10785, 0x253), (0x10787, 0x2A3), (0x10788, 0xAB66), (0x10789, 0x2A5), (0x1078A, 0x2A4), (0x1078B, 0x256),
                (0x1078C, 0x257), (0x1078D, 0x1D91), (0x1078E, 0x258), (0x1078F, 0x25E), (0x10790, 0x2A9), (0x10791, 0x264), (0x10792, 0x262), (0x10793, 0x260),
                (0x10794, 0x29B), (0x10795, 0x127), (0x10796, 0x29C), (0x10797, 0x267), (0x10798, 0x284), (0x10799, 0x2AA), (0x1079A, 0x2AB), (0x1079B, 0x26C),
                (0x1079C, 0x1DF04), (0x1079E, 0x26E), (0x1079F, 0x1DF05), (0x107A0, 0x28E), (0x107A1, 0x1DF06), (0x107A2, 0xF8), (0x107A3, 0x276), (0x107A4, 0x277),
                (0x107A5, "q"), (0x107A6, 0x27A), (0x107A7, 0x1DF08), (0x107A8, 0x27D), (0x107A9, 0x27E), (0x107AA, 0x280), (0x107AB, 0x2A8), (0x107AC, 0x2A6),
                (0x107AD, 0xAB67), (0x107AE, 0x2A7), (0x107AF, 0x288), (0x107B0, 0x2C71), (0x107B2, 0x28F), (0x107B3, 0x2A1), (0x107B4, 0x2A2), (0x107B5, 0x298),
                (0x107B6, 0x1C0), (0x107B7, 0x1C1), (0x107B8, 0x1C2), (0x107B9, 0x1DF0A), (0x107BA, 0x1DF1E), (0x10781, 0x2D0), (0x10782, 0x2D1)]:
    raised(_uv, _n)
