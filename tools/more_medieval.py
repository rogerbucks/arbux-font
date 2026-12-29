"""Latin Extended-D: Egyptology, medieval abbreviations, insular letters, Volapük and others, plus tone letters and the last
ligatures (Unicode coverage, batch 2, December 2026).

Imported in glyphs.py after more_phonetics.py; registers into glyphs.G.
"""
import more_letters as ml
import more_marks as mm
import scripts
from accents import _bounds, _shift
from glyphs import S, Dot, m, cm, ring, pr, clear
from more_letters import (add, low, like, pair, raised, B, over, x1, turn, turned, rev, sc, palatal, digraph, small, _mid, _dbl_a, _plain_l,
                          _ezh, side_by_side)
from more_latin import descender
from more_phonetics import under
from symbols import xform


def both(cap, ls, rs, fn_cap, fn_low, x=True):
    """A capital and its small letter, each with its own drawing. x: the small letter has no ascender."""
    add(cap, ls, rs, fn_cap)
    (low if x else add)(cap + 1, ls, rs, fn_low)


def with_bar(name, y, x0, xe):
    """A bar across the letter. y in parts of the letter's own height, x in widths of the letter."""
    def fn(P):
        st = B(name, P); a, _, c, _ = _bounds(st); w = c - a
        return st + [S(a + w * x0, y(P)).L(a + w * xe, y(P))]
    return fn


# ================================================================ Egyptology, Mayan and Semitic letters
def _alef(P):
    """Two small hooks, one above the other."""
    k = cm(P); w = P.capw * 0.52
    hook = lambda y0, y1_: S(0, y1_).C(w * 0.55, y1_ + P.w * 0.2, w, y1_ - (y1_ - y0) * 0.15, w, y1_ - (y1_ - y0) * 0.48).C(w, y0 + (y1_ - y0) * 0.1, w * 0.6, y0, w * 0.05, y0)
    return [hook(P.cap * 0.54, k["C"]), hook(P.w, P.cap * 0.46 - P.w * 0.1)]


pair(0xA722, "O", "O", _alef)
_ain = lambda P: [S(P.capw * 0.50, cm(P)["C"]).C(P.capw * 0.10, cm(P)["C"], 0, P.cap * 0.80, 0, P.cap * 0.62).C(0, P.cap * 0.42, P.capw * 0.20, P.cap * 0.36, P.capw * 0.52, P.cap * 0.38)]
pair(0xA724, "O", "O", _ain)
both(0xA726, "S", "S", lambda P: B("H", P) + [S(x1(B("H", P)), P.w * 2).L(x1(B("H", P)), P.desc * 0.35).C(x1(B("H", P)), P.desc * 0.8, x1(B("H", P)) - P.nw * 0.10, m(P)["D"], x1(B("H", P)) - P.nw * 0.34, m(P)["D"])],
     lambda P: B("h", P) + [S(P.nw, P.w * 2).L(P.nw, P.desc * 0.35).C(P.nw, P.desc * 0.8, P.nw * 0.90, m(P)["D"], P.nw * 0.62, m(P)["D"])], x=False)
both(0xA728, "O", "R", lambda P: (lambda t: t + _shift(_ezh(P), x1(t) - P.capw * 0.20))(B("T", P)), lambda P: (lambda t: t + _shift(_ezh(P), x1(t) - P.nw * 0.06))(B("t", P)))
_tres = lambda P: (lambda k, w: [S(w, P.cap * 0.84).C(w * 0.86, k["C"] + P.ov, w * 0.12, k["C"] + P.ov * 2, w * 0.10, P.cap * 0.74).C(w * 0.10, P.cap * 0.60, w * 0.30, P.cap * 0.54, w * 0.62, P.cap * 0.54)
                                  .C(w * 0.20, P.cap * 0.54, 0, P.cap * 0.44, 0, P.cap * 0.28).C(0, P.w - P.ov * 2, w * 0.86, P.w - P.ov * 2, w, P.cap * 0.20)])(cm(P), P.capw * 0.86)
pair(0xA72A, "R", "O", _tres)
_cuat = lambda P: (lambda w: [S(w * 0.72, P.cap * 0.02).L(w * 0.72, cm(P)["C"]).L(0, P.cap * 0.36).L(w, P.cap * 0.36), S(w * 0.72, P.cap * 0.06).C(w * 0.72, -P.cap * 0.14, w * 0.40, -P.cap * 0.14, w * 0.20, -P.cap * 0.10)])(P.capw * 0.92)
pair(0xA72C, "D", "O", _cuat)
pair(0xA72E, "D", "O", lambda P: _cuat(P) + [S(P.capw * 1.18, P.cap * 0.12).C(P.capw * 1.26, 0, P.capw * 1.18, -P.cap * 0.10, P.capw * 1.06, -P.cap * 0.18)])
low(0xA730, "S", "O", sc("F")); like(0xA731, "s")

# ================================================================ medieval ligatures and abbreviations
_a_cap = lambda P: (lambda w: [S(0, P.w).L(0, P.cap * 0.62).C(0, cm(P)["C"], w * 0.14, cm(P)["C"] + P.ov, w * 0.5, cm(P)["C"] + P.ov).C(w * 0.86, cm(P)["C"] + P.ov, w, cm(P)["C"], w, P.cap * 0.62).L(w, P.w),
                               S(0, P.cap * 0.40).L(w, P.cap * 0.40)])(P.capw * 0.88)


def _join(a, b, dx=0.0):
    return lambda P: (lambda s, t: s + _shift(t, x1(s) - _bounds(t)[0] + P.nw * dx))(a(P), b(P))


both(0xA732, "S", "S", _join(_a_cap, _a_cap), _join(_dbl_a, _dbl_a, 0.20))
both(0xA734, "S", "R", _join(_a_cap, lambda P: B("O", P)), _join(_dbl_a, lambda P: B("o", P)))
both(0xA736, "S", "S", _join(_a_cap, lambda P: B("U", P)), _join(_dbl_a, lambda P: B("u", P)))
both(0xA738, "S", "D", _join(_a_cap, lambda P: B("V", P)), _join(_dbl_a, lambda P: B("v", P)))
_bar_v = lambda P, st, y: st + [S(x1(st) - P.nw * 0.92, y).L(x1(st) + P.nw * 0.10, y)]
both(0xA73A, "S", "D", lambda P: _bar_v(P, B(0xA738, P), P.cap * 0.42), lambda P: _bar_v(P, B(0xA739, P), P.xh * 0.44))
both(0xA73C, "S", "D", _join(_a_cap, lambda P: [S(0, cm(P)["C"]).L(P.capw * 0.48, P.cap * 0.10), S(P.capw * 0.92, cm(P)["C"]).L(P.capw * 0.40, m(P)["D"]).L(P.capw * 0.06, m(P)["D"])]), _join(_dbl_a, lambda P: B("y", P)))
both(0xA73E, "O", "R", lambda P: (lambda st: st + [Dot(_mid(st) - P.nw * 0.04, P.cap / 2, min(pr(P), P.xh * 0.11))])(rev(B("C", P))), lambda P: (lambda st: st + [Dot(_mid(st) - P.nw * 0.02, P.xh / 2, min(pr(P), P.xh * 0.11))])(rev(B("c", P))))
_kbar = lambda P, y: S(-P.nw * 0.26, y).L(P.nw * 0.32, y)
_kdiag = lambda P, st: S(x1(st) - P.nw * 0.62, P.w + P.xh * 0.02).L(x1(st) + P.nw * 0.10, P.w + P.xh * 0.42)
both(0xA740, "O", "D", lambda P: B("K", P) + [_kbar(P, P.cap * 0.78)], lambda P: B("k", P) + [_kbar(P, P.asc * 0.80)], x=False)
both(0xA742, "S", "D", lambda P: (lambda st: st + [_kdiag(P, st)])(B("K", P)), lambda P: (lambda st: st + [_kdiag(P, st)])(B("k", P)), x=False)
both(0xA744, "O", "D", lambda P: B(0xA742, P) + [_kbar(P, P.cap * 0.78)], lambda P: B(0xA743, P) + [_kbar(P, P.asc * 0.80)], x=False)
both(0xA746, "O", "O", lambda P: [S(-P.capw * 0.12, cm(P)["C"]).L(-P.capw * 0.12, P.cap * 0.50).L(0, P.cap * 0.50).L(0, P.w).L(P.capw * 0.76, P.w)],
     lambda P: [S(-P.nw * 0.20, m(P)["A"]).L(-P.nw * 0.20, P.asc * 0.50).L(0, P.asc * 0.50).L(0, P.w)], x=False)
both(0xA748, "O", "O", lambda P: B("L", P) + [S(-P.capw * 0.24, P.cap * 0.76).L(P.capw * 0.28, P.cap * 0.76)], lambda P: _plain_l(P) + [S(-P.nw * 0.26, P.asc * 0.76).L(P.nw * 0.26, P.asc * 0.76)], x=False)
both(0xA74A, "O", "O", with_bar("O", lambda P: P.cap / 2, -0.20, 1.20), with_bar("o", lambda P: P.xh / 2, -0.22, 1.22))
_oloop = lambda c, h: (lambda P: (lambda st, r: st + [ring(x1(st) - P.nw * 0.04 + r * 0.6, h(P) - P.w * 0.4 + r * 0.2, r, r, 2.0)])(B(c, P), P.nw * 0.14 + P.w * 0.5))
both(0xA74C, "R", "O", _oloop("O", lambda P: P.cap), _oloop("o", lambda P: P.xh))
both(0xA74E, "R", "R", digraph("O", "O"), digraph("o", "o"))
both(0xA750, "O", "R", lambda P: B("P", P) + [S(-P.capw * 0.26, P.cap * 0.18).L(P.capw * 0.30, P.cap * 0.18)], lambda P: B("p", P) + [S(-P.nw * 0.28, P.desc * 0.56).L(P.nw * 0.30, P.desc * 0.56)])
_flour = lambda P, y: S(0, y).C(-P.nw * 0.10, y + P.xh * 0.02, -P.nw * 0.50, y - P.xh * 0.02, -P.nw * 0.50, y - P.xh * 0.28).C(-P.nw * 0.50, y - P.xh * 0.44, -P.nw * 0.34, y - P.xh * 0.44, -P.nw * 0.22, y - P.xh * 0.42)
both(0xA752, "O", "R", lambda P: B("P", P) + [_flour(P, P.cap * 0.50)], lambda P: B("p", P) + [_flour(P, P.xh * 0.08)])
_squir = lambda P, h: S(0, h * 0.44).C(-P.nw * 0.36, h * 0.52, -P.nw * 0.16, h - P.w, -P.nw * 0.62, h - P.w * 1.1)
both(0xA754, "O", "R", lambda P: B("P", P) + [_squir(P, P.cap)], lambda P: B("p", P) + [_squir(P, P.xh)])
both(0xA756, "R", "O", lambda P: [ring(P.capw * 0.52, P.cap / 2, P.capw * 0.52, cm(P)["ry"], P.n), S(P.capw * 0.52, P.w).L(P.capw * 0.52, m(P)["D"]), S(P.capw * 0.20, P.desc * 0.52).L(P.capw * 0.84, P.desc * 0.52)],
     lambda P: (lambda st: st + [S(x1(st) - P.nw * 0.30, P.desc * 0.56).L(x1(st) + P.nw * 0.28, P.desc * 0.56)])(B("q", P)))
_q_arm = lambda P, st, h: st + [S(x1(st) - P.nw * 0.46, P.desc * 0.80).C(x1(st) + P.nw * 0.10, P.desc * 0.40, x1(st) + P.nw * 0.40, h * 0.40, x1(st) + P.nw * 0.36, h * 0.66).C(x1(st) + P.nw * 0.34, h * 0.76, x1(st) + P.nw * 0.24, h * 0.80, x1(st) + P.nw * 0.16, h * 0.78)]
both(0xA758, "R", "O", lambda P: _q_arm(P, B(0xA756, P)[:2], P.cap), lambda P: _q_arm(P, B("q", P), P.xh))


def _r_rot(P):
    """R rotunda: the bowl and leg of an r after a round letter, shaped like a 2 without its foot."""
    k = cm(P); w = P.capw * 0.80
    return [S(0, P.cap * 0.82).C(w * 0.10, k["C"] + P.ov, w * 0.92, k["C"] + P.ov * 2, w * 0.92, P.cap * 0.70).C(w * 0.92, P.cap * 0.50, w * 0.60, P.cap * 0.48, w * 0.30, P.cap * 0.48).L(w * 0.94, P.w)]


pair(0xA75A, "O", "D", _r_rot)
_rum = lambda P: (lambda w: [S(0, P.cap * 0.80).C(w * 0.10, cm(P)["C"] + P.ov, w * 0.92, cm(P)["C"] + P.ov * 2, w * 0.92, P.cap * 0.68).C(w * 0.92, P.cap * 0.48, w * 0.20, P.cap * 0.30, 0, P.w).L(w * 1.02, P.w),
                             S(w * 1.10, P.cap * 0.26).L(w * 0.56, P.desc * 0.55)])(P.capw * 0.84)
pair(0xA75C, "O", "O", _rum)
both(0xA75E, "D", "D", lambda P: B("V", P) + [S(-P.capw * 0.02, P.cap * 0.22).L(P.capw * 1.06, P.cap * 0.76)], lambda P: B("v", P) + [S(-P.nw * 0.06, P.xh * 0.18).L(P.nw * 0.98, P.xh * 0.78)])
_vy = lambda P: (lambda w: [S(0, cm(P)["C"]).L(0, P.w), S(0, P.w + P.cap * 0.10).C(w * 0.1, P.w - P.ov, w * 0.5, P.w - P.ov, w * 0.5, P.cap * 0.30).L(w * 0.5, P.cap * 0.72), S(w * 0.5, P.cap * 0.30).C(w * 0.5, P.w - P.ov, w * 0.92, P.w - P.ov, w, P.cap * 0.22),
                            S(w, cm(P)["C"]).L(w, P.desc * 0.30).C(w, P.desc * 0.75, w * 0.8, P.desc * 0.80, w * 0.46, P.desc * 0.80)])(P.capw * 1.24)
pair(0xA760, "S", "S", _vy)
both(0xA762, "R", "R", lambda P: (lambda w: [S(w * 0.96, P.cap * 0.86).C(w * 0.70, cm(P)["C"] + P.ov * 2, 0, cm(P)["C"] + P.ov * 2, w * 0.04, P.cap * 0.74).L(w * 0.92, P.cap * 0.74).L(w * 0.36, P.cap * 0.46)
                                                 .C(w * 1.10, P.cap * 0.46, w * 1.14, P.desc * 0.55, w * 0.50, P.desc * 0.55).C(w * 0.20, P.desc * 0.55, w * 0.04, P.desc * 0.30, 0, P.cap * 0.02)])(P.capw * 0.88),
     lambda P: (lambda w: [S(w * 0.96, P.xh * 0.92).C(w * 0.70, P.xh * 1.12, 0, P.xh * 1.10, w * 0.04, P.xh * 0.74).L(w * 0.92, P.xh * 0.74).L(w * 0.36, P.xh * 0.40)
                                                 .C(w * 1.10, P.xh * 0.40, w * 1.14, m(P)["D"], w * 0.50, m(P)["D"]).C(w * 0.20, m(P)["D"], w * 0.04, P.desc * 0.66, 0, P.desc * 0.44)])(P.nw * 0.88))
both(0xA764, "O", "R", lambda P: B("Thorn", P) + [S(-P.capw * 0.24, P.cap * 0.86).L(P.capw * 0.28, P.cap * 0.86)], lambda P: B("thorn", P) + [S(-P.nw * 0.26, P.asc * 0.84).L(P.nw * 0.30, P.asc * 0.84)], x=False)
both(0xA766, "O", "R", lambda P: B("Thorn", P) + [S(-P.capw * 0.24, P.cap * 0.10).L(P.capw * 0.28, P.cap * 0.10)], lambda P: B("thorn", P) + [S(-P.nw * 0.28, P.desc * 0.56).L(P.nw * 0.30, P.desc * 0.56)], x=False)
def _vend(P):
    """A v whose right arm bends out to the right at the top."""
    k = cm(P); w = P.capw * 0.80; x, y = w * 0.60, P.cap * 0.74; dx, dy = x - w * 0.10, y - P.w
    return [S(0, k["C"]).L(w * 0.10, P.w).L(x, y).C(x + dx * 0.20, y + dy * 0.20, w * 0.76, k["C"] + P.ov, w * 0.96, k["C"] + P.ov)]


pair(0xA768, "D", "D", _vend)
both(0xA76A, "O", "R", lambda P: (lambda w: [S(0, cm(P)["C"]).C(w * 0.40, cm(P)["C"] + P.ov, w * 0.92, P.cap * 0.96, w * 0.92, P.cap * 0.76).C(w * 0.92, P.cap * 0.60, w * 0.60, P.cap * 0.54, w * 0.28, P.cap * 0.54).C(w * 0.80, P.cap * 0.54, w, P.cap * 0.40, w, P.cap * 0.26).C(w, P.cap * 0.02, w * 0.66, P.desc * 0.50, w * 0.16, P.desc * 0.50)])(P.capw * 0.80),
     lambda P: (lambda w: [S(0, m(P)["X"]).C(w * 0.40, m(P)["X"] + P.ov, w * 0.90, P.xh * 0.96, w * 0.90, P.xh * 0.70).C(w * 0.90, P.xh * 0.50, w * 0.60, P.xh * 0.42, w * 0.28, P.xh * 0.42).C(w * 0.80, P.xh * 0.42, w, P.xh * 0.22, w, P.xh * 0.02).C(w, P.desc * 0.60, w * 0.66, m(P)["D"], w * 0.16, m(P)["D"])])(P.nw * 0.80))


def _is(P, top, bot):
    """Medieval abbreviation for -is: a stem with a loop at the top and a bar."""
    r = P.nw * 0.24 + P.w * 0.3; xs = r * 1.4; h = top - bot
    return [S(0, bot + P.xh * 0.03).C(xs * 0.6, bot, xs, bot + h * 0.08, xs, bot + h * 0.26).L(xs, top - h * 0.28).C(xs, top - h * 0.02, xs + r * 1.9, top + h * 0.06, xs + r * 1.9, top - h * 0.18).C(xs + r * 1.9, top - h * 0.36, xs + r, top - h * 0.42, xs - r * 1.1, top - h * 0.42)]


both(0xA76C, "O", "O", lambda P: _is(P, cm(P)["C"], P.w), lambda P: _is(P, m(P)["A"], m(P)["D"]), x=False)
_con = lambda P: (lambda w: [S(w * 0.62, P.cap * 0.52).C(w * 0.30, P.cap * 0.44, 0, P.cap * 0.52, 0, P.cap * 0.74).C(0, P.cap * 0.92, w * 0.2, cm(P)["C"] + P.ov, w * 0.48, cm(P)["C"] + P.ov)
                             .C(w * 0.86, cm(P)["C"] + P.ov, w * 0.98, P.cap * 0.76, w * 0.98, P.cap * 0.52).C(w * 0.98, P.cap * 0.18, w * 0.70, P.w - P.ov, w * 0.10, P.w)])(P.capw * 0.88)
add(0xA76E, "R", "R", _con)
low(0xA76F, "R", "R", lambda P: _shift(_con(over(small(P), cap=P.xh * 1.32)), 0, -P.xh * 0.32))
raised(0xA770, 0xA76F)


def _um(name, dy=0.0, dx=0.0):
    """A letter whose last stroke is cut through: Latin -um."""
    def fn(P):
        st = name(P) if callable(name) else B(name, P); e = x1(st) + P.nw * dx; y = P.w + dy * P.xh
        return st + [S(e, y).L(e + P.nw * 0.42, y - P.xh * 0.20), S(e + P.nw * 0.06, y - P.xh * 0.36).L(e + P.nw * 0.44, y + P.xh * 0.18)]
    return fn


add(0xA771, "R", "O", _um("d")); add(0xA772, "S", "O", _um(_plain_l))
low(0xA773, "S", "O", _um("m")); low(0xA774, "S", "O", _um("n"))
low(0xA775, "S", "O", _um("r", 0.80)); low(0xA776, "S", "O", _um(0x280)); low(0xA777, "O", "O", _um("t", 0.78, -0.06))
low(0xA778, "R", "O", lambda P: (lambda w: [S(w, P.w).L(0, P.w).C(w * 0.5, P.xh * 0.16, w * 0.92, P.xh * 0.30, w * 0.92, P.xh * 0.46).C(w * 0.92, P.xh * 0.60, w * 0.08, P.xh * 0.56, w * 0.08, P.xh * 0.78)
                                             .C(w * 0.08, P.xh * 0.90, w * 0.24, m(P)["X"] + P.ov, w * 0.48, m(P)["X"] + P.ov).C(w * 0.74, m(P)["X"] + P.ov, w * 0.92, P.xh * 0.90, w * 0.92, P.xh * 0.78)
                                             .C(w * 0.92, P.xh * 0.54, w * 0.08, P.xh * 0.52, w * 0.08, P.xh * 0.34)])(P.nw * 0.90))

# ================================================================ insular letters
_ins_d = lambda P, rx, cy, ry, top: [ring(rx, cy, rx, ry, P.n), S(rx * 1.98, cy + ry * 0.12).C(rx * 1.98, top - P.xh * 0.10, rx * 1.2, top - P.xh * 0.02, rx * 0.30, top)]
both(0xA779, "R", "R", lambda P: _ins_d(P, P.capw * 0.52, P.cap * 0.38, P.cap * 0.38 - P.w + P.ov, cm(P)["C"]), lambda P: _ins_d(P, P.nw * 0.52, P.xh / 2, m(P)["ry"], m(P)["A"]), x=False)
both(0xA77B, "S", "O", lambda P: [S(0, P.desc * 0.55).L(0, cm(P)["C"]).L(P.capw * 0.76, cm(P)["C"]), S(0, P.cap * 0.42).L(P.capw * 0.60, P.cap * 0.42)],
     lambda P: [S(0, m(P)["D"]).L(0, P.xh * 0.62), S(0, P.xh * 0.62).C(P.nw * 0.04, m(P)["X"] + P.ov, P.nw * 0.40, m(P)["X"] + P.ov * 2, P.nw * 0.72, P.xh * 0.84), S(0, P.xh * 0.20).L(P.nw * 0.62, P.xh * 0.20)])
add(0xA77D, "O", "R", lambda P: B(0x1D79, over(P, xh=P.cap, nw=P.capw * 0.94, desc=P.desc * 0.5)))
_tig = lambda P: (lambda w: [S(0, P.w).L(w, P.w).C(w * 0.30, P.xh * 0.16, w * 0.02, P.xh * 0.34, w * 0.50, P.xh * 0.46), ring(w * 0.50, P.xh * 0.75 - P.w * 0.3, w * 0.34, P.xh * 0.29 - P.w * 0.7, 2.0)])(P.nw * 0.94)
both(0xA77E, "O", "O", lambda P: _tig(small(over(P, xh=P.cap, nw=P.capw))), _tig)
add(0xA780, "O", "S", lambda P: turn(B("L", P), P.cap))
low(0xA781, "S", "O", lambda P: turn(_shift(_plain_l(P), 0, 0), P.xh))
both(0xA782, "S", "O", lambda P: [S(0, P.desc * 0.55).L(0, cm(P)["C"]), S(0, P.cap * 0.66).C(P.capw * 0.1, cm(P)["C"], P.capw * 0.72, cm(P)["C"] + P.ov * 2, P.capw * 0.72, P.cap * 0.62).L(P.capw * 0.72, P.cap * 0.50).L(P.capw * 0.92, P.cap * 0.30)],
     lambda P: [S(0, m(P)["D"]).L(0, m(P)["X"]), S(0, P.xh * 0.60).C(P.nw * 0.1, m(P)["X"], P.nw * 0.72, m(P)["X"] + P.ov * 2, P.nw * 0.72, P.xh * 0.56).L(P.nw * 0.72, P.xh * 0.40).L(P.nw * 0.92, P.xh * 0.16)])
both(0xA784, "S", "O", lambda P: [S(0, P.desc * 0.55).L(0, P.cap * 0.60).C(0, P.cap * 0.84, P.capw * 0.24, cm(P)["C"], P.capw * 0.70, cm(P)["C"])],
     lambda P: [S(0, m(P)["D"]).L(0, P.xh * 0.52).C(0, P.xh * 0.84, P.nw * 0.24, m(P)["X"], P.nw * 0.70, m(P)["X"])])
_ins_t = lambda P: (lambda w: [S(0, cm(P)["C"]).L(w * 0.94, cm(P)["C"]), S(w * 0.40, cm(P)["C"]).C(w * 0.10, P.cap * 0.76, w * 0.02, P.cap * 0.56, w * 0.02, P.cap * 0.40).C(w * 0.02, P.cap * 0.10, w * 0.22, P.w - P.ov, w * 0.50, P.w - P.ov).C(w * 0.74, P.w - P.ov, w * 0.86, P.cap * 0.08, w * 0.94, P.cap * 0.22)])(P.capw * 0.92)
pair(0xA786, "O", "O", _ins_t)
mm.alone(0xA788, lambda P: B(0x32D, P))
like(0xA789, "colon")
add(0xA78A, "O", "O", lambda P: [S(0, P.xh / 2 + s * (P.W + clear(P)) * 0.56).L(P.nw * 0.46, P.xh / 2 + s * (P.W + clear(P)) * 0.56) for s in (1, -1)])
add(0xA78B, "S", "S", lambda P: [S(0, cm(P)["C"]).L(0, P.cap * 0.50)])
add(0xA78C, "S", "S", lambda P: [S(0, cm(P)["C"]).L(0, P.cap * 0.62)])
add(0xA78E, "O", "O", lambda P: B(0x26C, P)[1:] + B(0x26D, P))
add(0xA78F, "O", "O", lambda P: [Dot(0, P.xh * 0.52, pr(P) * 1.45)])

# ================================================================ letters of modern alphabets
both(0xA790, "S", "S", descender("N"), descender("n"))
both(0xA792, "O", "O", lambda P: B("C", P) + [S(-P.capw * 0.20, P.cap / 2).L(P.capw * 0.40, P.cap / 2)], lambda P: B("c", P) + [S(-P.nw * 0.22, P.xh / 2).L(P.nw * 0.42, P.xh / 2)])
low(0xA794, "R", "O", lambda P: B("c", P) + [under(P, P.nw * 0.52)])
add(0xA795, "S", "S", lambda P: B("h", P) + [palatal(P, P.nw)])
_bfl = lambda P, y: S(0, y).C(-P.nw * 0.10, y + P.xh * 0.02, -P.nw * 0.44, y - P.xh * 0.04, -P.nw * 0.44, y - P.xh * 0.26).C(-P.nw * 0.44, y - P.xh * 0.42, -P.nw * 0.24, y - P.xh * 0.42, 0, P.w)
both(0xA796, "O", "R", lambda P: B("B", P) + [_bfl(P, P.cap * 0.54)], lambda P: B("b", P) + [S(0, P.w).C(-P.nw * 0.44, P.w, -P.nw * 0.48, P.xh * 0.44, -P.nw * 0.18, P.xh * 0.44).L(0, P.xh * 0.44)], x=False)
both(0xA798, "O", "O", lambda P: B("F", P) + [S(-P.capw * 0.24, P.cap * 0.24).L(P.capw * 0.30, P.cap * 0.24)], lambda P: (lambda st, x: st + [S(x - P.nw * 0.30, P.xh * 0.42).L(x + P.nw * 0.34, P.xh * 0.42)])(B("f", P), _bounds(B("f", P)[:1])[0]), x=False)


def _vol(tail):
    """Volapük letters: a round bowl whose top curls in to the middle."""
    def fn(P):
        k = cm(P); w = P.capw * 0.96
        return tail(P, k, w)
    return fn


pair(0xA79A, "R", "S", _vol(lambda P, k, w: [S(0, P.cap * 0.66).C(w * 0.02, P.cap * 0.86, w * 0.30, k["C"] + P.ov, w * 0.56, k["C"]).L(w, k["C"]).L(w, P.w),
                                             S(w, P.cap * 0.60).C(w * 0.60, P.cap * 0.66, 0, P.cap * 0.52, 0, P.cap * 0.30).C(0, P.cap * 0.10, w * 0.20, P.w - P.ov, w * 0.46, P.w - P.ov).C(w * 0.74, P.w - P.ov, w * 0.96, P.cap * 0.16, w, P.cap * 0.32)]))
pair(0xA79C, "O", "R", _vol(lambda P, k, w: [S(w * 0.42, P.cap * 0.44).C(w * 0.16, P.cap * 0.40, 0, P.cap * 0.50, 0, P.cap * 0.68).C(0, P.cap * 0.90, w * 0.22, k["C"] + P.ov, w * 0.52, k["C"] + P.ov)
                                             .C(w * 0.86, k["C"] + P.ov, w, P.cap * 0.78, w, P.cap * 0.5).C(w, P.cap * 0.18, w * 0.80, P.w - P.ov, w * 0.46, P.w - P.ov).C(w * 0.20, P.w - P.ov, w * 0.06, P.cap * 0.08, 0, P.cap * 0.20)]))
pair(0xA79E, "O", "S", _vol(lambda P, k, w: [S(w, k["C"]).L(w, P.w), S(0, k["C"]).C(w * 0.02, P.cap * 0.70, w * 0.34, P.cap * 0.62, w, P.cap * 0.58), S(w * 0.40, P.cap * 0.62).C(w * 0.10, P.cap * 0.56, 0, P.cap * 0.44, 0, P.cap * 0.30)
                                             .C(0, P.cap * 0.10, w * 0.20, P.w - P.ov, w * 0.48, P.w - P.ov).C(w * 0.76, P.w - P.ov, w, P.cap * 0.14, w, P.cap * 0.32)]))
for _i, _c in enumerate("GKNRS"):
    both(0xA7A0 + 2 * _i, "O", "O", lambda P, c=_c: (lambda st: st + [S(_bounds(st)[0] - P.capw * 0.16, P.cap * 0.26).L(x1(st) + P.capw * 0.16, P.cap * 0.70)])(B(c, P)),
         lambda P, c=_c.lower(): (lambda st: st + [S(_bounds(st)[0] - P.nw * 0.18, P.xh * 0.22).L(x1(st) + P.nw * 0.18, P.xh * 0.72)])(B(c, P)), x=_c != "K")
low(0xA7AF, "R", "O", sc("Q"))
like(0xA7B3, "X")
both(0xA7B4, "S", "R", lambda P: B("B", P) + [S(0, P.w * 2).L(0, P.desc * 0.55)], lambda P: [S(0, m(P)["D"]).L(0, P.xh * 0.70), S(0, P.xh * 0.66).C(0, m(P)["X"] + P.ov, P.nw * 0.80, m(P)["X"] + P.ov * 2, P.nw * 0.80, P.xh * 0.74)
     .C(P.nw * 0.80, P.xh * 0.58, P.nw * 0.60, P.xh * 0.53, P.nw * 0.34, P.xh * 0.53).C(P.nw * 0.70, P.xh * 0.53, P.nw * 0.90, P.xh * 0.42, P.nw * 0.90, P.xh * 0.28).C(P.nw * 0.90, P.w - P.ov * 2, P.nw * 0.24, P.w - P.ov, 0, P.xh * 0.10)])
both(0xA7B6, "R", "R", lambda P: B(0x3C9, over(P, xh=P.cap, nw=P.capw * 0.90)), lambda P: B(0x3C9, P))
both(0xA7B8, "O", "O", lambda P: (lambda st: st + [S(_bounds(st)[0] - P.capw * 0.14, P.cap * 0.22).L(x1(st) + P.capw * 0.14, P.cap * 0.78)])(B("U", P)), lambda P: (lambda st: st + [S(_bounds(st)[0] - P.nw * 0.16, P.xh * 0.18).L(x1(st) + P.nw * 0.16, P.xh * 0.80)])(B("u", P)))
_glot = lambda P, cx, y: (lambda w, h: [S(cx - w * 0.5, y + h * 0.84).C(cx - w * 0.3, y + h * 1.08, cx + w * 0.55, y + h * 1.08, cx + w * 0.5, y + h * 0.70).C(cx + w * 0.45, y + h * 0.45, cx, y + h * 0.48, cx, y)])(P.nw * 0.34, P.xh * 0.40)
for _uv, _c in [(0xA7BA, "A"), (0xA7BC, "I"), (0xA7BE, "U")]:
    add(_uv, "O", "O", lambda P, c=_c: (lambda st: st + _glot(P, _bounds(st)[0] - (P.nw * 0.10 if c != "I" else P.nw * 0.40), P.cap * 0.66))(B(c, P)))
    _l = {"A": "a", "I": "dotlessi", "U": "u"}[_c]
    add(_uv + 1, "O", "O", lambda P, c=_l: (lambda st: st + _glot(P, _mid(st), P.xh + P.w + clear(P)))(B(c, P)))
both(0xA7C0, "R", "R", lambda P: (lambda st: st + [S(_mid(st), y0).L(_mid(st), y1_) for y0, y1_ in ((cm(P)["C"], P.cap * 1.14), (P.w, -P.cap * 0.14))])(B("O", P)),
     lambda P: (lambda st: st + [S(_mid(st), y0).L(_mid(st), y1_) for y0, y1_ in ((m(P)["X"], P.xh * 1.28), (P.w, -P.xh * 0.28))])(B("o", P)))
_ang_w = lambda P: (lambda w: [S(0, cm(P)["C"]).L(0, P.cap * 0.34).C(0, P.w, w * 0.36, P.w - P.ov, w * 0.44, P.cap * 0.22).L(w * 0.62, cm(P)["C"])] + _shift(xform(scripts.Ze(P), 0.62, 1, 0, 0), w * 0.62))(P.capw * 1.0)
pair(0xA7C2, "S", "R", _ang_w)
add(0xA7C4, "R", "O", lambda P: B("C", P) + [under(P, P.capw * 0.56)])
add(0xA7C6, "D", "O", lambda P: (lambda st: st + [palatal(P, x1(st))])(B("Z", P)))
both(0xA7C7, "S", "R", lambda P: B("D", P) + [S(0, P.cap / 2).L(P.capw * 0.52, P.cap / 2)], lambda P: (lambda st: st + [S(x1(st), P.xh * 0.50).L(x1(st) - P.nw * 0.56, P.xh * 0.50)])(B("d", P)), x=False)
both(0xA7C9, "O", "O", lambda P: B("S", P) + [S(P.capw * 0.10, P.cap * 0.50).L(P.capw * 0.76, P.cap * 0.50)], lambda P: B("s", P) + [S(P.nw * 0.08, P.xh * 0.50).L(P.nw * 0.78, P.xh * 0.50)])
_closed_g = lambda P, h, d: (lambda w: [S(0, h - P.w).L(w, h - P.w), S(w * 0.82, h - P.w).C(w * 0.34, h * 0.76, w * 0.10, h * 0.42, w * 0.50, h * 0.36).C(w * 1.02, h * 0.28, w * 1.06, d, w * 0.48, d).C(-w * 0.06, d, 0, h * 0.24, w * 0.50, h * 0.36)])(P.nw * 0.94)
both(0xA7D0, "O", "R", lambda P: _closed_g(over(P, nw=P.capw), P.cap, P.w), lambda P: _closed_g(P, P.xh, m(P)["D"]))
_dbl_bowl = lambda P, top: [S(0, top).L(0, m(P)["D"]), S(0, P.xh * 0.92).C(P.nw * 0.90, P.xh * 1.10, P.nw * 0.90, P.xh * 0.54, P.nw * 0.20, P.xh * 0.52), S(0, P.xh * 0.52).L(P.nw * 0.36, P.xh * 0.52).C(P.nw * 1.08, P.xh * 0.52, P.nw * 1.08, P.w - P.ov, P.nw * 0.36, P.w - P.ov).L(0, P.w)]
add(0xA7D3, "S", "R", lambda P: _dbl_bowl(P, m(P)["A"]))
low(0xA7D5, "S", "R", lambda P: _dbl_bowl(P, m(P)["X"])[:2] + [S(0, P.xh * 0.52).L(P.nw * 0.36, P.xh * 0.52).C(P.nw * 1.08, P.xh * 0.50, P.nw * 0.90, P.xh * 0.10, 0, P.w * 0.6)])
_scots = lambda P, top, bot: [S(0, bot).L(0, top - P.nw * 0.30).C(0, top + P.ov, P.nw * 0.84, top + P.ov, P.nw * 0.84, top - P.nw * 0.34).C(P.nw * 0.84, top - (top - P.w) * 0.42, P.nw * 0.36, top - (top - P.w) * 0.46, P.nw * 0.42, top - (top - P.w) * 0.58)
                              .C(P.nw * 0.48, top - (top - P.w) * 0.70, P.nw * 0.92, P.xh * 0.36, P.nw * 0.92, P.xh * 0.22).C(P.nw * 0.92, P.w - P.ov, P.nw * 0.52, P.w - P.ov, P.nw * 0.32, P.xh * 0.10)]
both(0xA7D6, "S", "R", lambda P: _scots(over(P, nw=P.capw * 0.96), cm(P)["C"], P.w), lambda P: _scots(P, m(P)["A"], P.w) + [S(-P.nw * 0.26, P.xh * 0.52).L(P.nw * 0.10, P.xh * 0.52)], x=False)
_sig_s = lambda P: (lambda w, k: [S(w * 0.90, P.cap * 0.84).C(w * 0.76, k["C"] + P.ov * 2, w * 0.06, k["C"] + P.ov * 2, w * 0.06, P.cap * 0.72).C(w * 0.06, P.cap * 0.50, w * 0.94, P.cap * 0.52, w * 0.94, P.cap * 0.26)
                                  .C(w * 0.94, P.w - P.ov * 2, 0, P.w - P.ov * 2, 0, P.cap * 0.26).C(0, P.cap * 0.44, w * 0.24, P.cap * 0.50, w * 0.50, P.cap * 0.53)])(P.capw * 0.90, cm(P))
pair(0xA7D8, "R", "R", _sig_s)

# ================================================================ epigraphic and raised letters
for _uv, _n in [(0xA7F2, "C"), (0xA7F3, "F"), (0xA7F4, "Q"), (0xA7F8, 0x126), (0xA7F9, "oe"), (0x1079D, 0xA78E)]:
    raised(_uv, _n)
pair(0xA7F5, "O", "S", lambda P: rev([S(0, P.w).L(0, cm(P)["C"]), S(0, P.cap * 0.52).L(P.capw * 0.60, P.cap * 0.52)]))
low(0xA7F7, "S", "S", lambda P: [S(0, P.xh * 0.72).L(0, P.xh * 0.28), S(0, P.xh / 2).L(P.nw * 0.90, P.xh / 2), S(P.nw * 0.90, P.xh * 0.72).L(P.nw * 0.90, P.xh * 0.28)])
low(0xA7FA, "S", "S", turned("m"))
add(0xA7FB, "O", "S", lambda P: rev(B("F", P)))
add(0xA7FC, "R", "S", lambda P: rev(B("P", P)))
add(0xA7FD, "S", "S", lambda P: turn(B("M", P), P.cap))
add(0xA7FE, "O", "O", lambda P: [S(0, P.w).L(0, P.cap * 1.18), S(-P.capw * 0.24, P.w).L(P.capw * 0.24, P.w), S(-P.capw * 0.24, P.cap * 1.18).L(P.capw * 0.24, P.cap * 1.18)])
add(0xA7FF, "D", "D", lambda P: (lambda w, t: [S(0, P.w).L(w * 0.25, t).L(w * 0.5, P.w).L(w * 0.75, t).L(w, P.w).L(w * 1.25, t)])(P.capw * 1.40, cm(P)["C"]))

# ================================================================ tone letters
_mk = lambda P, y, right: mm.half_ring(P, 0, y, right, 1.55)
for _i in range(4):                                                     # ꜀-꜇: a corner of the syllable, plain or underlined
    _y = (lambda P, i=_i: P.w if i in (0, 3) else P.cap - P.w - P.nw * 0.42)
    _right = _i >= 2
    mm.alone(0xA700 + 2 * _i, lambda P, y=_y, r=_right: _mk(P, y(P), r))
    mm.alone(0xA701 + 2 * _i, lambda P, y=_y, r=_right: _mk(P, y(P), r) + [S(-P.nw * 0.16, y(P) - P.W - clear(P) * 0.9).L(P.nw * 0.16, y(P) - P.W - clear(P) * 0.9)])
_lev = lambda P, i: cm(P)["C"] - (cm(P)["C"] - P.w) * i / 4
for _i in range(5):
    add(0xA708 + _i, "O", "S", lambda P, i=_i: [S(0, P.w).L(0, cm(P)["C"]), Dot(-P.nw * 0.34 - P.w * 0.6, min(max(_lev(P, i), pr(P)), P.cap - pr(P)), pr(P) * 0.95)])
    add(0xA70D + _i, "S", "O", lambda P, i=_i: [S(0, P.w).L(0, cm(P)["C"]), Dot(P.nw * 0.34 + P.w * 0.6, min(max(_lev(P, i), pr(P)), P.cap - pr(P)), pr(P) * 0.95)])
    add(0xA712 + _i, "S", "O", lambda P, i=_i: [S(0, P.w).L(0, cm(P)["C"]), S(0, _lev(P, i)).L(P.nw * 0.44, _lev(P, i))])
_ddot = lambda P: pr(P) * 0.92
mm.alone(0xA717, lambda P: [S(P.nw * 0.10, P.cap - P.w).L(P.nw * 0.10, P.cap * 0.62), Dot(-P.nw * 0.14 - P.w * 0.7, P.cap * 0.81, _ddot(P))])
mm.alone(0xA718, lambda P: [S(P.nw * 0.16, P.cap - P.w).L(-P.nw * 0.10, P.cap * 0.62), Dot(-P.nw * 0.20 - P.w * 0.5, P.cap * 0.90, _ddot(P))])
mm.alone(0xA719, lambda P: [S(-P.nw * 0.20, P.cap * 0.66).L(P.nw * 0.20, P.cap * 0.66), Dot(0, P.cap * 0.66 + P.w + _ddot(P) + clear(P), _ddot(P))])
mm.alone(0xA71A, lambda P: [S(-P.nw * 0.24, P.w).L(P.nw * 0.10, P.w).L(P.nw * 0.10, P.cap * 0.32)])
_arr = lambda P, up: (lambda h, a, y0: [S(0, y0).L(0, y0 + h)] + ([S(-a, y0 + h - a * 1.1).L(0, y0 + h).L(a, y0 + h - a * 1.1)] if up else [S(-a, y0 + a * 1.1).L(0, y0).L(a, y0 + a * 1.1)]))(P.cap * 0.46, P.nw * 0.24, P.cap * 0.50 - P.w)
mm.alone(0xA71B, lambda P: _arr(P, True)); mm.alone(0xA71C, lambda P: _arr(P, False))
for _uv, _n in [(0xA71D, "exclam"), (0xA71E, "exclamdown")]:
    raised(_uv, _n)
raised(0xA71F, "exclamdown", ml.SUB_Y)
mm.alone(0xA720, lambda P: [S(-P.nw * 0.24, P.cap - P.w).L(P.nw * 0.30, P.cap - P.w), S(-P.nw * 0.24, P.cap - P.w).L(-P.nw * 0.24, P.cap * 0.70), S(P.nw * 0.04, P.cap - P.w).L(P.nw * 0.04, P.cap * 0.70)])
mm.alone(0xA721, lambda P: [S(-P.nw * 0.24, P.desc * 0.80).L(P.nw * 0.30, P.desc * 0.80), S(-P.nw * 0.24, P.desc * 0.80).L(-P.nw * 0.24, P.desc * 0.80 + P.cap * 0.26), S(P.nw * 0.04, P.desc * 0.80).L(P.nw * 0.04, P.desc * 0.80 + P.cap * 0.26)])

# ================================================================ ligatures encoded as characters
_close = lambda names: side_by_side(names, 0.55)
add(0xFB00, "O", "O", _close(["f", "f"])); add(0xFB03, "O", "S", _close(["f", "f", "i"])); add(0xFB04, "O", "S", _close(["f", "f", "l"]))


def _arch_t(P, st, x, y):
    """s or long s joined to a t by an arch over the pair."""
    t = _shift(B("t", P), x1(st) + P.nw * 0.10 + P.W)
    xt = _bounds(t[:1])[0]
    return st + t + [S(x, y).C(x + P.nw * 0.10, P.asc + P.ov, xt, P.asc + P.ov, xt, P.xh * 1.10)]


low(0xFB05, "O", "O", lambda P: _arch_t(P, [S(0, P.w).L(0, m(P)["A"] - P.nw * 0.2)], 0, m(P)["A"] - P.nw * 0.2))
low(0xFB06, "O", "O", lambda P: (lambda s: _arch_t(P, s, x1(s) - P.nw * 0.10, P.xh * 0.90))(B("s", P)))
