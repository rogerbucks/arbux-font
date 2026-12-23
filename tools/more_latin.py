"""Latin Extended-C, and the capitals of phonetic letters that live in Latin Extended-D (Unicode coverage).

Imported in glyphs.py after more_letters.py; registers into glyphs.G.
"""
import extras
import more_letters as ml
from accents import name_of, _bounds, _shift, mk_tilde
from glyphs import S, m, cm, ring, grow, clear
from more_letters import add, low, like, B, over, rev, turn, x1, _mid, slash, retro, lefthook, turned_cap, sc


def descender(name, x=None):
    """A small foot below the right end of the letter, as in Ң."""
    def fn(P):
        st = B(name, P)
        e = x1(st) if x is None else P.nw * x
        return st + [S(e, P.w).L(e + P.nw * 0.16, P.w).L(e + P.nw * 0.16, P.desc * 0.55)]
    return fn


two = lambda P: max(P.W + clear(P), P.nw * 0.30)
add(0x2C60, "S", "O", lambda P: B("L", P) + [S(-P.capw * 0.22, P.cap * 0.50 + s * two(P) / 2).L(P.capw * 0.30, P.cap * 0.50 + s * two(P) / 2) for s in (1, -1)])
add(0x2C61, "O", "O", lambda P: ml._plain_l(P) + [S(-P.nw * 0.26, P.asc * 0.48 + s * two(P) / 2).L(P.nw * 0.26, P.asc * 0.48 + s * two(P) / 2) for s in (1, -1)])
add(0x2C62, "O", "O", lambda P: B("L", P) + _shift(mk_tilde(P, 0, 0, 1.15), 0, P.cap * 0.44))
add(0x2C63, "O", "R", lambda P: B("P", P) + [S(-P.capw * 0.18, P.cap * 0.22).L(P.capw * 0.40, P.cap * 0.22)])
add(0x2C64, "S", "O", lambda P: (lambda st: st + [retro(P, x1(st), P.w)])(B("R", P)))
low(0x2C65, "R", "S", lambda P: slash(B("a", P), P, P.xh, 0.16))
add(0x2C66, "O", "O", lambda P: (lambda st: st + [S(_bounds(st)[0] - P.nw * 0.02, -P.xh * 0.10).L(x1(st) + P.nw * 0.04, P.asc * 0.94)])(B("t", P)))
add(0x2C67, "S", "O", descender("H")); add(0x2C68, "S", "O", descender("h"))
add(0x2C69, "S", "O", descender("K")); add(0x2C6A, "S", "O", descender("k"))
add(0x2C6B, "D", "O", descender("Z")); low(0x2C6C, "D", "O", descender("z"))
_cap_as = lambda name: (lambda P: B(name, over(P, xh=P.cap, nw=P.capw * 0.98)))
add(0x2C6D, "R", "S", _cap_as(0x251))
add(0x2C6E, "S", "O", lambda P: (lambda st: st + [lefthook(P, x1(st), P.w)])(B("M", P)))
add(0x2C6F, "D", "D", turned_cap("A"))
add(0x2C70, "S", "R", lambda P: turn(_cap_as(0x251)(P), P.cap))


def _hooked(name, h):
    """v and w whose right arm curls in at the top."""
    def fn(P):
        st = B(name, P); x = x1(st); y = h(P) - P.w; r = P.nw * 0.13
        return st + [S(x, y).C(x + r * 0.5, y + r * 1.4, x + r * 1.9, y + r * 1.3, x + r * 2.0, y + r * 0.1)]
    return fn


low(0x2C71, "D", "O", _hooked("v", lambda P: P.xh))
add(0x2C72, "D", "O", _hooked("W", lambda P: P.cap)); low(0x2C73, "D", "O", _hooked("w", lambda P: P.xh))
low(0x2C74, "D", "O", lambda P: (lambda st, x, r: [S(st[0].p.getPoint(0).x(), m(P)["X"]).L((_bounds(st)[0] + x) / 2, P.w).L(x, m(P)["X"])
                                                  .C(x + r * 1.0, P.xh * 1.22, x + r * 2.4, P.xh * 1.02, x + r * 1.4, P.xh * 0.84).C(x + r * 0.7, P.xh * 0.74, x - r * 0.4, P.xh * 0.80, x - r * 1.2, P.xh * 0.90)])(B("v", P), x1(B("v", P)), P.nw * 0.14))
_half = lambda h: (lambda P: (lambda t: [S(0, t - P.w).L(0, P.w), S(0, t * 0.52).L(P.nw * 0.62, t * 0.52)])(h(P)))
add(0x2C75, "S", "O", _half(lambda P: P.cap)); low(0x2C76, "S", "O", _half(lambda P: P.xh))
low(0x2C77, "R", "R", lambda P: (lambda k, w: [S(w * 0.34, k["X"] + P.ov * 0.5).C(w * 0.02, P.xh * 0.90, 0, P.xh * 0.66, 0, P.xh * 0.46).C(0, P.xh * 0.14, w * 0.18, k["B"] - P.ov, w * 0.5, k["B"] - P.ov)
                                              .C(w * 0.82, k["B"] - P.ov, w, P.xh * 0.14, w, P.xh * 0.48).C(w, P.xh * 0.82, w * 0.88, k["X"] + P.ov, w * 0.72, k["X"] + P.ov).C(w * 0.54, k["X"] + P.ov, w * 0.5, P.xh * 0.82, w * 0.5, P.xh * 0.62).L(w * 0.5, k["B"])])(m(P), P.nw * 1.22))
low(0x2C78, "R", "O", lambda P: B("e", P) + [S(x1(B("e", P)) - P.nw * 0.02, P.xh * 0.10).L(x1(B("e", P)) + P.nw * 0.14, P.xh * 0.30)])
low(0x2C79, "O", "S", lambda P: B(0x279, P) + [retro(P, x1(B(0x279, P)))])
low(0x2C7A, "R", "R", lambda P: B("o", P) + (lambda c, r: [ring(c, P.w * 2 + clear(P) * 0.7 + r * 0.8, r, r * 0.9, 2.0)])(_mid(B("o", P)), P.nw * 0.13 + P.w * 0.2))
extras.WSCALE[name_of(0x2C7A)] = 0.80
low(0x2C7B, "O", "S", lambda P: turn(sc("E")(P), P.xh))
ml.raised(0x2C7C, "j", extras.SUB_Y)
ml.raised(0x2C7D, "V")
add(0x2C7E, "O", "O", lambda P: (lambda w: [B("S", P)[0], S(w * 0.42, P.w - P.ov).C(w * 0.30, P.desc * 0.25, w * 0.55, P.desc * 0.60, w * 1.05, P.desc * 0.55)])(P.capw * 0.90))
add(0x2C7F, "D", "O", lambda P: [S(0, cm(P)["C"]).L(P.capw * 0.92, cm(P)["C"]).L(0, P.w).C(P.capw * 0.40, P.w * 1.2, P.capw * 0.30, P.desc * 0.62, P.capw * 1.02, P.desc * 0.55)])

# ================================================================ capitals of phonetic letters (Latin Extended-D)
add(0xA78D, "S", "S", lambda P: turn(B("h", over(P, asc=P.cap, xh=P.cap * 0.70, nw=P.capw * 0.92)), P.cap))
add(0xA7AA, "S", "S", lambda P: B("H", P) + [S(0, cm(P)["C"]).C(-P.nw * 0.04, P.cap * 1.08, -P.nw * 0.20, P.cap * 1.10, -P.nw * 0.30, P.cap * 1.00)])
add(0xA7AB, "O", "R", lambda P: rev(B(0x190, P)))
add(0xA7AC, "R", "S", lambda P: _shift(B("g", over(P, xh=P.cap * 0.82, nw=P.capw * 0.94)), 0, P.cap * 0.18))
add(0xA7AD, "O", "O", lambda P: B("L", P) + [S(P.nw * 0.36, P.cap * 0.52).C(P.nw * 0.10, P.cap * 0.45, -P.nw * 0.42, P.cap * 0.45, -P.nw * 0.42, P.cap * 0.60)
                                            .C(-P.nw * 0.42, P.cap * 0.72, -P.nw * 0.12, P.cap * 0.68, 0, P.cap * 0.52)])
like(0xA7AE, "I")
add(0xA7B0, "D", "S", turned_cap("K"))
add(0xA7B1, "D", "D", turned_cap("T"))
add(0xA7B2, "O", "O", lambda P: (lambda x, r, d: [S(x, cm(P)["C"]).L(x, P.cap * 0.10).C(x, d, x - r * 1.6, d, x - r * 1.5, P.desc * 0.30).C(x - r * 1.4, P.desc * -0.10, x - r * 0.3, P.desc * 0.25, x + r * 1.1, d)])(0, P.nw * 0.34 + grow(P, 0.5), P.desc * 0.62))
add(0xA7C5, "O", "O", lambda P: B("S", P) + [S(P.capw * 0.07, P.cap * 0.18).L(P.capw * 0.07, P.desc * 0.35).C(P.capw * 0.07, P.desc * 0.72, P.capw * 0.15, P.desc * 0.72 + P.w, P.capw * 0.32, P.desc * 0.72 + P.w)])
low(0x1D7D, "S", "R", lambda P: B("p", P) + [S(-P.nw * 0.24, P.desc * 0.50).L(P.nw * 0.26, P.desc * 0.50)])       # ᵽ, the small letter of Ᵽ
