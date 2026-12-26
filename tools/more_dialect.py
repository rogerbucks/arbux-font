"""Letters that Unicode added late: old spelling reforms and phonotypy, Americanist and disordered-speech phonetics, raised letters,
and the accents of Combining Diacritical Marks Extended (December 2026).

Built like more_phonetics.py: a letter Arbux already has, with a bar, a hook, a curl or a tail. Imported in glyphs.py after more_fullwidth.py.
"""
import accents
import more_marks as mm
from accents import _bounds, _dot_r, _h, _light, _shift
from glyphs import S, Dot, clear, cm, m, ring
from more_letters import (B, SUB_Y, _dbl_a, _alpha, _ezh, _mid, _omega, _plain_l, add, arc, curl, digraph, esh, flip, heart_o, glottal_joined, like, low, over, palatal,
                          raised, retro, rev, sc, small, turn, x1)
from more_phonetics import at_right
from more_symbols import add as sign, gap


def x0(st):
    return _bounds(st)[0]


def get(n, P):
    return B(n, P) if isinstance(n, (str, int)) else n(P)


def barred(n, y=0.48, out=0.20, cap=False, a=None, b=None):
    """A letter with a level bar right through it, reaching `out` n-widths past both sides."""
    def fn(P):
        st = get(n, P); h = (P.cap if cap else P.xh) * y; l = x0(st) if a is None else P.nw * a; r = x1(st) if b is None else P.nw * b
        return st + [S(l - P.nw * out, h).L(r + P.nw * out, h)]
    return fn


def hook_at(n, x):
    """A palatal hook at x n-widths, for letters whose stem is not on the right."""
    return lambda P: get(n, P) + [palatal(P, P.nw * x)]


def hook_under(n, dx=0.0):
    """A palatal hook that drops from the right half of a round foot."""
    return lambda P: (lambda st: (lambda x: st + [palatal(P, x)] + [S(x, P.w * 1.5).L(x, P.xh * 0.13)])(_mid(st) + (x1(st) - _mid(st)) * 0.66 + P.nw * dx))(get(n, P))


def side_hook(n, y, start=None):
    """A palatal hook that leaves a letter below the line: from its right side, or from a stem at its middle or left."""
    def fn(P):
        st = get(n, P); x = x1(st) if start is None else P.nw * 0.44 + (_mid(st) if start == "mid" else x0(st)); h = P.xh * y; r = P.nw * 0.20; d = h + P.desc * 0.55
        return st + [S(x - P.nw * (0.20 if start is None else 0.44), h).L(x + r * 0.6, h).L(x + r * 0.6, d + r).C(x + r * 0.6, d + r * 0.2, x + r * 0.2, d, x - r * 0.4, d)]
    return fn


_t = lambda P: B("t", P)
_t_stem = 0.22                                              # where t's stem stands, in n-widths
_t_ret = lambda P: (lambda x: [S(x, P.xh * 1.20 - P.w).L(x, P.w * 2), _t(P)[1], retro(P, x, P.w * 3)])(P.nw * _t_stem)
_belted_l = lambda P: _plain_l(P) + [S(0, P.xh * 0.72).C(-P.nw * 0.10, P.xh * 0.60, -P.nw * 0.46, P.xh * 0.60, -P.nw * 0.46, P.xh * 0.78).C(-P.nw * 0.46, P.xh * 0.94, -P.nw * 0.14, P.xh * 0.90, P.nw * 0.30, P.xh * 0.62)]
_lezh = lambda P: B(0x26E, P)
_ezh_curl = lambda P: B(0x293, P)
_ezh_ret = lambda P: B(0x1D9A, P)
_esh_curl = lambda P: B(0x286, P)
_tesh = lambda second, g=0.10: (lambda P: (lambda t: t + _shift(second(P), x1(t) - x0(second(P)) + P.nw * g))(_t(P)))

# ================================================================ digraphs
add(0x1DF1F, "R", "R", digraph("d", 0xF0))
add(0x1DF20, "R", "R", digraph("d", _lezh, 0.44))
add(0x1DF21, "R", "O", digraph("d", lambda P: _plain_l(P) + _ezh_ret(P), 0.44))
add(0x1DF22, "O", "O", lambda P: (lambda t: t + _shift(_belted_l(P), x1(t) + P.nw * 0.62))(_t(P)))
add(0x1DF23, "O", "O", lambda P: (lambda t: t + _shift(_belted_l(P) + [retro(P, 0)], x1(t) + P.nw * 0.62))(_t(P)))
add(0x1DF24, "O", "R", lambda P: (lambda t, h: t + _shift(h, x1(t) - x0(h) + P.nw * 0.12))(_t(P), B(0x3B8, P)))
add(0x1DF2B, "R", "O", digraph("d", _ezh_curl))
add(0x1DF2C, "O", "O", _tesh(_esh_curl))
add(0x1DF2D, "R", "O", lambda P: (lambda st, x: st + [palatal(P, x)])(B(0x257, P), x1(B("d", P))))
add(0x1DF2E, "R", "O", lambda P: (lambda st: st + [palatal(P, x1(st) - P.w * 0.2)])(B(0x2A3, P)))
add(0x1DF38, "O", "O", lambda P: (lambda st: st + [palatal(P, P.nw * (_t_stem + 0.34))])(B(0x2A6, P)))
add(0x1DF5B, "O", "S", lambda P: (lambda r, h: [S(P.nw * 0.62, m(P)["X"] - P.xh * 0.04).C(P.nw * 0.34, m(P)["X"] + P.ov, 0, P.xh * 0.86, 0, P.xh * 0.30).C(0, P.desc * 0.72, P.nw * 0.24, P.desc * 0.96, P.nw * 0.72, P.desc * 0.62)] + _shift(h, P.nw * 0.62))(0, B("h", P)))
_lun_e = lambda P: B(0x454, P)
low(0x1DF5C, "R", "O", lambda P: (lambda e: e + _shift(_lun_e(P), x1(e) - P.nw * 0.04))(_lun_e(P)))
low(0x1DF5D, "S", "O", lambda P: (lambda e: B("i", P) + [S(0, P.xh * 0.50).L(P.nw * 0.60, P.xh * 0.50)] + _shift(e, P.nw * 0.44))(B("e", P)))
_o_flag = lambda P, x: (lambda o: o + [S(_mid(o), m(P)["X"] + P.ov * 0.3).L(x1(o) + x, m(P)["X"])])(B("o", P))
low(0x1DF5E, "R", "S", lambda P: (lambda g: (lambda o: o + _shift(B("i", P), _mid(B("o", P)) * 2 + g))(_o_flag(P, g)))(P.nw * 0.36 + P.w * 0.6))
low(0x1DF5F, "R", "S", lambda P: (lambda g: (lambda o: o + _shift(B("u", P), _mid(B("o", P)) * 2 + g))(_o_flag(P, g)))(P.nw * 0.36 + P.w * 0.6))
add(0x1DF62, "O", "S", lambda P: [esh(P)] + _shift(B("h", P), P.nw * 0.60 + P.nw * 0.10))
add(0x1DF63, "O", "S", lambda P: (lambda t: t + _shift(B("h", P), P.nw * 0.92))(
    [_t_ret(P)[0], _t_ret(P)[2], S(-P.nw * 0.04, m(P)["X"]).L(P.nw * 0.92, m(P)["X"])]))
add(0x1DF64, "O", "S", lambda P: [S(P.nw * 0.40, P.xh * 1.20 - P.w).L(P.nw * 0.40, P.nw * 0.30).C(P.nw * 0.40, P.w * 0.6, P.nw * 0.10, P.w * 0.6, -P.nw * 0.06, P.w + P.xh * 0.04), S(P.nw * 0.12, m(P)["X"]).L(P.nw * 1.04, m(P)["X"])] + _shift(B("h", P), P.nw * 1.04))
add(0x1DF65, "D", "S", lambda P: (lambda w: w + [S(x1(w), m(P)["X"]).L(x1(w) + P.nw * 0.14, m(P)["A"])] + _shift(B("h", P), x1(w) + P.nw * 0.14))(B("w", P)))
add(0x1DF67, "S", "O", lambda P: _plain_l(P) + _ezh_curl(P))

# ================================================================ palatal hooks
add(0x1DF2F, "R", "R", hook_under(0xF0))
low(0x1DF30, "R", "S", lambda P: (lambda st: st + [palatal(P, x1(st))])(sc("G")(P)))
low(0x1DF31, "D", "O", side_hook(0x263, -0.22))
add(0x1DF32, "O", "O", at_right("hbar", palatal))
low(0x1DF33, "R", "O", side_hook(0x3C6, -0.20, "mid"))
low(0x1DF34, "R", "O", side_hook("q", -0.24))
low(0x1DF35, "S", "O", lambda P: (lambda st: st + [palatal(P, x1(st) - P.w * 0.3)])(B(0x280, P)))
low(0x1DF36, "S", "O", lambda P: (lambda st: st + [palatal(P, x1(st) - P.w * 0.3)])(B(0x281, P)))
low(0x1DF37, "O", "O", lambda P: (lambda x, d: [S(x, m(P)["X"]).L(x, d * 0.6 + P.w)] + B("r", P)[1:] + [S(x, d * 0.6 + P.w).L(x + P.nw * 0.24, d * 0.6 + P.w).L(x + P.nw * 0.24, d * 1.0).C(x + P.nw * 0.24, d * 1.2, x + P.nw * 0.1, d * 1.24, x - P.nw * 0.10, d * 1.24)])(0, P.desc * 0.80))
low(0x1DF39, "S", "R", hook_under(0x28B, 0.05))
add(0x1DF3A, "D", "O", lambda P: (lambda st: st + [palatal(P, _mid([st[-1]]) + 0)])(rev(glottal_joined(P))))
add(0x1DF3B, "S", "O", side_hook(0x3B2, -0.20, "left"))
add(0x1DF3C, "R", "R", hook_under(0x3B8))
low(0x1DF3D, "D", "O", side_hook(0x3C7, -0.22))
low(0x1DF45, "R", "O", lambda P: side_hook(barred("g", 0.50, 0.18), -0.20)(P))

# ================================================================ bars
low(0x1DF3E, "O", "O", barred(0x265))
low(0x1DF3F, "D", "D", barred("w", 0.44, 0.10))
add(0x1DF40, "D", "D", barred("A", 0.52, 0.10, cap=True))
low(0x1DF41, "O", "O", barred(_dbl_a, 0.50, 0.18))
low(0x1DF42, "O", "O", barred(0x254, 0.50, 0.16))
low(0x1DF43, "O", "O", lambda P: (lambda st: st + [S(-P.nw * 0.24, P.xh / 2).L(P.nw * 0.30, P.xh / 2)])(sc("E")(P)))
low(0x1DF44, "O", "O", barred(0x3B5, 0.50, 0.16))
add(0x1DF46, "O", "O", barred("h"))
add(0x1DF47, "O", "O", barred(0x266))
add(0x1DF48, "O", "D", lambda P: B("K", P) + [S(-P.nw * 0.26, P.cap * 0.50).L(P.nw * 0.30, P.cap * 0.50)])
add(0x1DF49, "O", "D", lambda P: B("k", P) + [S(-P.nw * 0.26, P.xh * 0.42).L(P.nw * 0.30, P.xh * 0.42)])
add(0x1DF4A, "O", "O", barred("M", 0.46, 0.22, cap=True))
low(0x1DF4B, "O", "O", barred("m"))
low(0x1DF4C, "O", "O", barred(0x271))
add(0x1DF4D, "O", "O", barred("N", 0.50, 0.22, cap=True))
low(0x1DF4E, "O", "O", barred("n"))
low(0x1DF4F, "O", "O", barred(0x14B))
low(0x1DF50, "O", "O", lambda P: (lambda st: st + [S(x1(st) - P.nw * 0.28, P.xh * 0.52).L(x1(st) + P.nw * 0.24, P.xh * 0.52)])(B(0x279, P)))
add(0x1DF51, "D", "D", barred("V", 0.48, 0.02, cap=True))
low(0x1DF52, "D", "D", barred("v", 0.48, 0.04))
low(0x1DF53, "O", "O", lambda P: barred(lambda q: turn(heart_o(q, q.xh, q.nw * 1.30), q.xh))(P))
low(0x1DF54, "O", "O", lambda P: (lambda st: st + [S(_mid(st) - P.nw * 0.44, P.xh * 0.16).L(_mid(st) + P.nw * 0.44, P.xh * 0.16)])(B(0x3C7, P)))
low(0x1DF55, "D", "D", lambda P: (lambda st: st + [S(P.nw * -0.02, P.desc * 0.34).L(P.nw * 0.62, P.desc * 0.34)])(B("y", P)))
add(0x1DF56, "D", "O", lambda P: (lambda st, d, x: st + [S(x - P.nw * 0.30, y).L(x + P.nw * 0.30, y) for y in (P.xh * 0.52, P.xh * 0.52 - d)])(glottal_joined(P), max(P.xh * 0.22, gap(P)), P.nw * 0.84 * 0.46))

# ================================================================ split, stretched and looped letters
_midhook = lambda P: (lambda st, x: st + [S(x, P.xh * 0.46).C(x, P.xh * 0.20, x + P.nw * 0.10, P.w, x + P.nw * 0.30, P.w).C(x + P.nw * 0.44, P.w, x + P.nw * 0.50, P.w * 1.4, x + P.nw * 0.52, P.xh * 0.20)])(B(0x279, P), x1(B(0x279, P)))
low(0x1DF57, "O", "O", _midhook)


def _split_o(P):
    rx = P.nw * 0.53; g = max(24, clear(P) * 0.5 + 6)
    a = 14 + (P.W - 72) * 0.10
    return [arc(rx, m(P)["cy"], rx, m(P)["ry"], a, 180 - a, P.n), arc(rx, m(P)["cy"], rx, m(P)["ry"], 180 + a, 360 - a, P.n)]


low(0x1DF58, "R", "R", _split_o)


def _split_u(P):
    c = P.xh * 0.52; g = (P.W + clear(P)) / 2 * 1.05
    return [S(0, m(P)["X"]).L(0, c + g), S(0, c - g).L(0, P.xh * 0.40).C(0, P.w * 1.2, P.nw * 0.2, P.w - P.ov, P.nw * 0.46, P.w - P.ov).C(P.nw * 0.74, P.w - P.ov, P.nw, P.xh * 0.12, P.nw, P.xh * 0.26),
            S(P.nw, m(P)["X"]).L(P.nw, c + g), S(P.nw, c - g).L(P.nw, P.w)]


low(0x1DF59, "S", "S", _split_u)
low(0x1DF5A, "R", "S", lambda P: (lambda w: [S(w * 0.42, m(P)["X"] + P.ov).C(w * 0.82, m(P)["X"] + P.ov, w, P.xh * 0.84, w, P.xh * 0.62).L(w, P.w),
                                             S(w * 0.42, m(P)["X"] + P.ov).C(w * 0.10, P.xh * 0.86, 0, P.xh * 0.56, 0, P.xh * 0.30).C(0, P.w, w * 0.18, P.w - P.ov, w * 0.36, P.w - P.ov).C(w * 0.66, P.w - P.ov, w, P.xh * 0.16, w, P.xh * 0.36)])(P.nw * 0.96))
low(0x1DF60, "R", "R", lambda P: (lambda w, r: [S(w * 0.24, m(P)["X"]).C(w * 0.06, P.xh * 0.86, 0, P.xh * 0.64, 0, P.xh * 0.42).C(0, P.w, w * 0.12, P.w - P.ov, w * 0.26, P.w - P.ov).C(w * 0.42, P.w - P.ov, w * 0.66, P.xh * 0.34, w * 0.66, P.xh * 0.58),
                                                 S(w * 0.76, m(P)["X"]).C(w * 0.94, P.xh * 0.86, w, P.xh * 0.64, w, P.xh * 0.42).C(w, P.w, w * 0.88, P.w - P.ov, w * 0.74, P.w - P.ov).C(w * 0.58, P.w - P.ov, w * 0.34, P.xh * 0.34, w * 0.34, P.xh * 0.58)
                                                 .C(w * 0.34, P.xh * 0.86, w * 0.66, P.xh * 0.86, w * 0.66, P.xh * 0.58)])(P.nw * 1.42, 0))
low(0x1DF61, "O", "O", lambda P: B("r", P) + [S(0, m(P)["X"]).C(-P.nw * 0.10, P.xh * 0.60, -P.nw * 0.20, P.w, -P.nw * 0.56, P.w)])
low(0x1DF66, "D", "D", lambda P: rev(B("z", P)))
_aswash = lambda P, h, w: S(w * 0.50, h).C(w * 0.20, h * 1.04, -w * 0.02, h * 0.90, -w * 0.02, h * 0.66).C(-w * 0.02, h * 0.44, w * 0.20, h * 0.36, w * 0.36, h * 0.36)
add(0x1DF68, "R", "D", lambda P: (lambda st: st + [_aswash(P, P.cap - P.w, x1(st))])(B("A", P)[:1] + B("A", P)[1:]))
low(0x1DF69, "O", "O", at_right(_dbl_a, retro))
_round_a = lambda P, h, w: [S(0, P.w).L(0, h * 0.56).C(0, h * 0.86, w * 0.16, h - P.w + P.ov, w * 0.5, h - P.w + P.ov).C(w * 0.84, h - P.w + P.ov, w, h * 0.86, w, h * 0.56).L(w, P.w), S(0, h * 0.45).L(w, h * 0.45)]
add(0x1DF6A, "S", "S", lambda P: _round_a(P, P.cap, P.capw * 1.02))
low(0x1DF6B, "O", "R", lambda P: rev(_dbl_a(P)))
like(0x1DF6C, 0x404); like(0x1DF6D, 0x454)
add(0x1DF6E, "O", "O", lambda P: [S(0, cm(P)["C"]).L(0, P.w), S(-P.nw * 0.14, cm(P)["C"]).L(P.nw * 0.14, cm(P)["C"]), S(-P.nw * 0.14, P.w).L(P.nw * 0.14, P.w), S(-P.nw * 0.36, P.cap * 0.52).L(P.nw * 0.36, P.cap * 0.52)])
low(0x1DF6F, "O", "O", lambda P: [s for s in B("i", P) if isinstance(s, Dot)] + [S(0, m(P)["X"]).L(0, P.w * 2).C(0, P.desc * 0.10, -P.nw * 0.46, P.desc * 0.10, -P.nw * 0.46, P.desc * 0.66).C(-P.nw * 0.46, P.desc * 1.04, -P.nw * 0.02, P.desc * 1.04, -P.nw * 0.02, P.desc * 0.62)])
low(0x1DF70, "O", "O", lambda P: B("i", P) + [S(0, P.xh * 0.46).C(0, P.xh * 0.20, -P.nw * 0.10, P.w, -P.nw * 0.30, P.w).C(-P.nw * 0.44, P.w, -P.nw * 0.50, P.w * 1.4, -P.nw * 0.52, P.xh * 0.20)])
low(0x1DF71, "S", "S", lambda P: [s for s in B("i", P) if isinstance(s, Dot)] + [S(0, m(P)["X"]).L(0, m(P)["D"]), S(-P.nw * 0.18, m(P)["D"]).L(P.nw * 0.18, m(P)["D"])])
_o_curl = lambda P, o, h: (lambda a, b: o + [S(a, h * 0.62).C(a + (b - a) * 0.2, h * 0.44, b - (b - a) * 0.2, h * 0.44, b, h * 0.62).C(b + P.nw * 0.02, h * 0.86, b + P.nw * 0.10, h * 1.0, b + P.nw * 0.34, h * 0.96)])(x0(o), x1(o))
add(0x1DF72, "R", "O", lambda P: _o_curl(P, B("O", P), P.cap))
low(0x1DF73, "R", "O", lambda P: _o_curl(P, B("o", P), P.xh))
_long_stem = lambda P, h, w: [ring(w / 2, h / 2, w / 2, h / 2 - P.w + P.ov, P.n), S(w / 2, h - P.w).L(w / 2, P.w)]
add(0x1DF74, "R", "R", lambda P: _long_stem(P, P.cap, P.capw * 1.18))
low(0x1DF75, "R", "R", lambda P: _long_stem(P, P.xh, P.nw * 1.30))
add(0x1DF76, "R", "R", lambda P: heart_o(P, P.cap, P.capw * 1.18))
low(0x1DF77, "R", "R", lambda P: heart_o(P, P.xh, P.nw * 1.30))
add(0x1DF78, "O", "S", lambda P: (lambda w: [S(0, cm(P)["C"]).L(0, P.w), S(0, cm(P)["C"]).L(w * 0.86, cm(P)["C"]), S(0, P.cap * 0.40).C(w * 0.2, P.cap * 0.60, w, P.cap * 0.66, w, P.cap * 0.36).L(w, P.w)])(P.capw * 0.92))
low(0x1DF79, "O", "R", lambda P: (lambda w: [S(w * 0.22, P.xh * 1.34 - P.w).C(w * 0.70, P.xh * 1.16, w, P.xh * 0.88, w, P.xh * 0.50).C(w, P.xh * 0.16, w * 0.86, P.w - P.ov, w * 0.60, P.w - P.ov).C(w * 0.32, P.w - P.ov, w * 0.22, P.xh * 0.16, w * 0.22, P.xh * 0.36).L(w * 0.22, P.xh * 1.34 - P.w),
                                              S(-w * 0.10, P.xh * 0.78).L(w * 0.56, P.xh * 0.78)])(P.nw * 0.96))
_u_tail = lambda P, st, x: st + [S(x, P.w).C(x + P.nw * 0.10, P.desc * 0.30, x + P.nw * 0.30, P.desc * 0.52, x + P.nw * 0.62, P.desc * 0.44)]
add(0x1DF7A, "S", "O", lambda P: (lambda st: _u_tail(P, st, _mid(st)))(B("U", P)))
low(0x1DF7B, "S", "O", at_right("u", retro))
_notched = lambda P, h, w: [S(0, h - P.w).L(0, h * 0.40).C(0, P.w - P.ov, w / 2, P.w - P.ov, w / 2, h * 0.34).L(w / 2, h * 0.40), S(w / 2, h * 0.34).C(w / 2, P.w - P.ov, w, P.w - P.ov, w, h * 0.40).L(w, h - P.w)]
add(0x1DF7C, "S", "S", lambda P: _notched(P, P.cap, P.capw * 1.24))
low(0x1DF7D, "S", "S", lambda P: _notched(P, P.xh, P.nw * 1.44))
low(0x1DF7F, "S", "S", lambda P: rev(B("u", P)))
add(0x1DF7E, "S", "S", lambda P: rev(B("u", over(P, xh=P.cap, nw=P.capw * 0.95))))
add(0x1DF80, "D", "D", lambda P: (lambda st: st + [S(x0(st) + P.nw * 0.10, cm(P)["C"]).L(x1(st) - P.nw * 0.10, cm(P)["C"])])(B("A", P)))
add(0x1DF81, "S", "O", lambda P: (lambda st, w: [S(0, cm(P)["C"]).L(0, P.w), S(0, P.w).L(w, P.w), S(0, P.cap * 0.46).L(w * 0.80, P.cap * 0.46),
                                                 S(0, cm(P)["C"]).L(w * 0.62, cm(P)["C"]).C(w * 1.02, cm(P)["C"], w * 1.06, P.cap * 0.80, w * 0.80, P.cap * 0.70)])(0, P.capw * 0.90))
low(0x1DF90, "R", "O", lambda P: (lambda st, x: st + [S(x - P.nw * 0.12, P.desc * 0.62).L(x + P.nw * 0.20, P.xh * 0.30)])(B("c", P), _mid(B("c", P))))
low(0x1DF91, "R", "O", lambda P: (lambda st, x: st + [S(x, P.w - P.ov).C(x + P.nw * 0.06, P.desc * 0.30, x + P.nw * 0.34, P.desc * 0.55, x + P.nw * 0.34, P.desc * 0.86).C(x + P.nw * 0.34, P.desc * 1.18, x - P.nw * 0.34, P.desc * 1.18, x - P.nw * 0.34, P.desc * 0.86)
                                                          .C(x - P.nw * 0.34, P.desc * 0.60, x + P.nw * 0.10, P.desc * 0.44, x + P.nw * 0.46, P.desc * 0.10)])(B("c", P), _mid(B("c", P))))
low(0x1DF92, "R", "O", lambda P: (lambda x: B("c", P) + [S(x, P.xh * 0.66).C(x + P.nw * 0.12, P.xh * 0.50, x + P.nw * 0.90, P.xh * 0.50, x + P.nw * 0.90, P.xh * 0.86).C(x + P.nw * 0.90, P.xh * 1.14, x + P.nw * 0.30, P.xh * 1.06, x + P.nw * 0.30, P.xh * 0.40)
                                                                .C(x + P.nw * 0.30, -P.xh * 0.06, x + P.nw * 0.44, P.desc * 0.86, x + P.nw * 0.84, P.desc * 0.56)])(x1(B("c", P)) - P.nw * 0.10))
low(0x1DF93, "R", "R", lambda P: (lambda w: [S(w * 0.10, P.desc * 0.55).C(w * 0.10, P.desc * 1.05, w, P.desc * 1.05, w, P.xh * 0.02).C(w, P.xh * 0.50, w * 0.14, P.xh * 0.70, w * 0.14, P.xh * 1.06).C(w * 0.14, P.xh * 1.44, w * 0.86, P.xh * 1.44, w * 0.86, P.xh * 1.06)
                                              .C(w * 0.86, P.xh * 0.78, 0, P.xh * 0.72, 0, P.xh * 0.36).C(0, P.w - P.ov, w * 0.60, P.w - P.ov, w * 0.86, P.xh * 0.40)])(P.nw * 0.94))
low(0x1DF94, "O", "O", lambda P: (lambda w: [S(0, P.xh * 0.80).C(w * 0.10, m(P)["X"] + P.ov, w * 0.90, m(P)["X"] + P.ov, w * 0.86, P.xh * 0.70).C(w * 0.80, P.xh * 0.44, w * 0.30, P.xh * 0.28, w * 0.02, P.w).L(w * 1.40, P.w)
                                              .C(w * 2.30, P.w, w * 2.60, P.xh * 0.44, w * 2.60, P.xh * 0.66).C(w * 2.60, P.xh * 1.08, w * 1.46, P.xh * 1.04, w * 1.46, P.xh * 0.10).C(w * 1.46, P.desc * 0.75, w * 1.80, P.desc * 1.0, w * 2.30, P.desc * 0.62)])(P.nw * 0.62))

def _low_sharp(P):
    """ſ and s joined, the ſ reaching below the line: an ß with a hooked foot."""
    d = m(P)["D"]; w = P.nw * 0.92; t = m(P)["A"]
    return [S(-P.nw * 0.40, d + P.nw * 0.10).C(-P.nw * 0.32, d - P.ov, 0, d - P.ov, 0, d + P.nw * 0.30).L(0, t - P.nw * 0.34).C(0, t + P.ov, w * 0.92, t + P.ov, w * 0.92, P.asc * 0.78).C(w * 0.92, P.asc * 0.62, w * 0.50, P.asc * 0.60, w * 0.50, P.asc * 0.47)
            .C(w * 0.50, P.asc * 0.34, w * 1.06, P.asc * 0.36, w * 1.06, P.asc * 0.18).C(w * 1.06, P.w - P.ov, w * 0.62, P.w - P.ov, w * 0.36, P.xh * 0.14)]


add(0x1DF95, "O", "O", _low_sharp)
add(0x1DF96, "O", "O", lambda P: (lambda t: [S(0, m(P)["D"]).L(0, t - P.nw * 0.34).C(0, t + P.ov, P.nw * 0.96, t + P.ov, P.nw * 0.96, t - P.xh * 0.30).C(P.nw * 0.96, t - P.xh * 0.52, P.nw * 0.36, t - P.xh * 0.52, P.nw * 0.36, t - P.xh * 0.26)
                                                  .C(P.nw * 0.36, t + P.xh * 0.02, P.nw * 1.06, t - P.xh * 0.10, P.nw * 1.24, t + P.xh * 0.10), S(-P.nw * 0.22, P.xh * 0.94).L(0, P.xh * 0.94)])(m(P)["A"]))

# ================================================================ Latin Extended-D and -E, Cyrillic
_ram = lambda P, w, h: [S(-w * 0.04, h - P.w * 1.4).C(w * 0.16, h * 1.04, w * 0.26, h * 0.86, w * 0.42, h * 0.56).C(w * 0.60, h * 0.28, w * 0.74, h * 0.30, w * 0.74, h * 0.20).C(w * 0.74, P.w - P.ov, w * 0.26, P.w - P.ov, w * 0.26, h * 0.20)
                        .C(w * 0.26, h * 0.30, w * 0.40, h * 0.28, w * 0.58, h * 0.56).C(w * 0.74, h * 0.86, w * 0.84, h * 1.04, w * 1.04, h - P.w * 1.4)]
add(0xA7CB, "D", "D", lambda P: _ram(P, P.capw * 1.14, P.cap))
_sdiag = lambda n, h: (lambda P: (lambda st, c, w: st + [S(c - w, -h(P) * 0.08).L(c + w, h(P) * 1.08)])(B(n, P), _mid(B(n, P)), P.nw * 0.40))
add(0xA7CC, "O", "O", _sdiag("S", lambda P: P.cap)); low(0xA7CD, "O", "O", _sdiag("s", lambda P: P.xh))
add(0xA7CE, "D", "O", lambda P: rev(glottal_joined(P, P.cap)))
low(0xA7CF, "D", "O", lambda P: rev(glottal_joined(P, P.xh)))


add(0xA7D2, "S", "R", lambda P: (lambda k, w, y0, y1: [S(0, k["C"]).L(0, P.w)] + [s for a, b in ((y1, (y0 + y1) / 2), ((y0 + y1) / 2, y0)) for s in [S(0, a).L(w * 0.46, a).arc(w * 0.46, (a + b) / 2, w * 0.46, (a - b) / 2, 90, -90, P.n).L(0, b)]])(cm(P), P.capw * 0.92, P.cap * 0.12, P.cap * 0.88))
add(0xA7D4, "S", "R", lambda P: (lambda k, w, y0: [S(0, k["C"]).L(0, P.desc * 0.5)] + [s for a, b in ((k["C"], P.cap * 0.54), (P.cap * 0.54, y0)) for s in [S(0, a).L(w * 0.40, a).arc(w * 0.40, (a + b + (a - b) * 0.08) / 2, w * 0.56, (a - b) * 0.46, 90, -60, P.n).L(0, b - (a - b) * 0.18)]])(cm(P), P.capw * 0.86, P.cap * 0.17))
_inv_y = lambda P, h, w: [S(w / 2, h - P.w).L(w / 2, h * 0.56).L(0, P.w), S(w / 2, h * 0.56).L(w, P.w)]
add(0xA7DA, "D", "D", lambda P: _inv_y(P, P.cap, P.capw * 1.10))
like(0xA7DB, 0x3BB)
add(0xA7DC, "D", "D", lambda P: _inv_y(P, P.cap, P.capw * 1.10) + [S(P.capw * 0.24, P.cap * 0.66).L(P.capw * 0.86, P.cap * 0.82)])
add(0xA7DD, "R", "R", lambda P: turn(heart_o(P, P.cap, P.capw * 1.18), P.cap))
add(0xA7E2, "S", "O", lambda P: [S(0, cm(P)["C"]).L(0, P.w), S(0, P.cap * 0.62).C(P.nw * 0.10, cm(P)["C"] + P.ov, P.nw * 0.96, cm(P)["C"] + P.ov * 2, P.nw * 0.96, P.cap * 0.72)])
_scr = lambda P, h, r=None: (lambda w: [S(0, h * 0.86).L(0, h - P.w).L(w * 0.96, h - P.w).C(w * 0.56, h * 0.68, 0, h * 0.52, 0, h * 0.27).C(0, P.w - P.ov, w * 0.62, P.w - P.ov, w * 0.92, h * 0.17 + P.w * 0.3)])(P.capw * 0.84)
add(0xAB6C, "O", "O", lambda P: _scr(P, P.cap))
add(0xAB6D, "O", "R", lambda P: (lambda w, h: [S(0, h * 0.84).L(0, h - P.w).L(w * 0.96, h - P.w).L(w * 0.30, h * 0.52), ring(w * 0.48, h * 0.285, w * 0.48, h * 0.285 - P.w + P.ov, P.n)])(P.capw * 0.86, P.cap))
_tje = lambda P: (lambda h, w: [S(-w * 0.06, h - P.w).L(w * 0.86, h - P.w), S(w * 0.34, h - P.w).L(w * 0.34, P.w).L(w * 0.66, P.w).C(w * 1.12, P.w, w * 1.12, h * 0.56, w * 0.66, h * 0.56).L(w * 0.34, h * 0.56)])(P.cap, P.capw * 0.98)
add(0x1C89, "O", "R", _tje); low(0x1C8A, "O", "R", lambda P: _tje(small(P)))

# ================================================================ raised and lowered letters
sign(0x208F, lambda P: [S(0, P.cap * 1.02).L(0, P.cap * 0.72), S(0, P.cap * 0.10).L(0, -P.cap * 0.20)], "S", "S")
for _u, _n in ((0x209D, "w"), (0x209E, "y"), (0x209F, "z"), (0x1DFD0, 0x263)):
    raised(_u, _n, SUB_Y)
raised(0xA7F1, "S")
_strclosed = lambda P: [S(P.nw * 0.84, m(P)["A"] - P.xh * 0.10).C(P.nw * 0.60, m(P)["A"] + P.ov, 0, P.asc * 0.94, 0, P.xh * 0.56).C(0, P.w - P.ov, P.nw * 0.56, P.w - P.ov, P.nw * 0.84, P.xh * 0.18)]
for _u, _n in ((0x107BB, 0x287), (0x107BC, 0x296), (0x107BD, _strclosed), (0x107BE, 0x29E), (0x107BF, 0x1DF0B),
               (0x1DFCD, 0x1DF57), (0x1DFCE, 0x1DF58), (0x1DFCF, 0x1DF59), (0x1DFD1, 0x1D18), (0x1DFD2, 0x180), (0x1DFD3, "dcroat"), (0x1DFD4, 0x1E5), (0x1DFD5, "lslash"), (0x1DFD6, 0x19A),
               (0x1DFD7, 0x1DF50), (0x1DFD8, 0x1DF3E), (0x1DFD9, 0x249), (0x1DFDA, 0x1D7F), (0x1DFDB, 0x1DF3F), (0x1DFDC, 0x19E), (0x1DFDD, 0x27C), (0x1DFDE, 0x238), (0x1DFDF, 0x239),
               (0x1DFE0, 0x1DF2B), (0x1DFE1, 0x1DF19), (0x1DFE2, 0x286), (0x1DFE3, 0x1D98), (0x1DFE4, 0x1DF2C), (0x1DFE5, 0x1DF1C), (0x1DFE6, 0x293), (0x1DFE7, 0x1D9A), (0x1DFE8, 0x1D05), (0x1DFE9, 0x1D00), (0x1DFEA, 0x1D07),
               (0x1DFEB, 0x27F), (0x1DFEC, 0x285), (0x1DFED, 0x2AE), (0x1DFEE, 0x2AF), (0x1DFEF, 0x221), (0x1DFF0, 0x234), (0x1DFF1, 0x235), (0x1DFF2, 0x236), (0x1DFF3, 0x3C8), (0x1DFF4, 0x3C9),
               (0x1DFF5, 0x1D81), (0x1DFF6, 0xA795), (0x1DFF7, 0x1D87), (0x1DFF8, 0x1D8A), (0x1DFF9, 0x1D8E), (0x1DFFA, 0x188), (0x1DFFB, 0x199), (0x1DFFC, 0x1A5), (0x1DFFD, 0x2A0), (0x1DFFE, 0x1AD), (0x1DFFF, 0x1DF09)):
    raised(_u, _n)

# ================================================================ accents
_H = lambda P: _h(P, 1)
_A = lambda P: P.nw * 0.15


def _run(*pts):
    """A line through points given in accent widths and heights: x -1..1, y 0..1."""
    return lambda P, y: [(lambda s: [s.L(P.nw * 0.27 * a, y + _H(P) * 1.15 * b) for a, b in pts[1:]] and s)(S(P.nw * 0.27 * pts[0][0], y + _H(P) * 1.15 * pts[0][1]))]


_acute = lambda P, x, y: accents.mk_acute(P, x, y, 0.9)
_grave = lambda P, x, y: accents.mk_grave(P, x, y, 0.9)
_side = lambda P: P.W * 0.5 + clear(P) * 0.7 + P.nw * 0.06
for _u, _f in {
    0x1ACF: _run((-1.5, 1), (-0.75, 0), (0, 1), (0.75, 0), (1.5, 1)),
    0x1AD0: _run((-0.35, 1.1), (-0.35, 0), (0.75, 1.1)), 0x1AD1: _run((-0.75, 1.1), (0.35, 0), (0.35, 1.1)),
    0x1AD2: _run((-0.45, 0), (-0.45, 1.1), (0.75, 0)), 0x1AD3: _run((-0.75, 0), (0.45, 1.1), (0.45, 0)),
    0x1AD4: _run((-0.8, 1.2), (-0.8, 0), (0.9, 0)), 0x1AD5: _run((-0.9, 0), (0.8, 0), (0.8, 1.2)),
    0x1AD6: _run((-1.1, 1.1), (-1.1, 0), (0.1, 1.1), (1.2, 0)),
    0x1AD7: _run((-1.1, 0), (-1.1, 1.1), (0.1, 0), (1.2, 1.1)), 0x1AD8: _run((-1.6, 0), (-0.6, 0), (0.4, 1.1), (1.5, 0)),
    0x1AD9: lambda P, y: (lambda d, h: [S(x, y + (dy - 0.12) * h).L(x, y + (1 + dy) * h) for x, dy in ((-d, 0), (d, 0.12))] + [S(-d * 2.0, y + h * (k - 0.10)).L(d * 2.0, y + h * (k + 0.16)) for k in (0.24, 0.78)])(P.W * 0.5 + clear(P) * 0.6, max(_H(P) * 1.9, (P.W + clear(P)) * 1.8)),
    0x1ADA: lambda P, y: (lambda h, a: [S(-a, y + h * 1.9).L(-a, y).C(a * 0.6, y + h * 0.20, a * 1.5, y + h * 0.60, a * 1.1, y + h * 0.90).C(a * 0.6, y + h * 1.2, -a * 0.3, y + h * 0.95, -a, y + h * 0.62)])(_H(P) * 1.1, P.nw * 0.13 + P.w * 0.3),
    0x1ADB: lambda P, y: mm.tack(P, 0, y, "D"), 0x1ADC: lambda P, y: [Dot(-_side(P), y + _dot_r(P) + _H(P) * 0.75, _dot_r(P)), Dot(_side(P), y + _dot_r(P), _dot_r(P))],
    0x1ADE: lambda P, y: _shift(_grave(P, 0, y), -P.nw * 0.14) + [Dot(P.nw * 0.22 + P.w * 0.5, y + _H(P) * 0.5, _dot_r(P))], 0x1ADF: lambda P, y: _shift(_acute(P, 0, y), P.nw * 0.14) + [Dot(-P.nw * 0.22 - P.w * 0.5, y + _H(P) * 0.5, _dot_r(P))],
    0x1AE0: lambda P, y: mm.tack(P, 0, y, "L"), 0x1AE1: lambda P, y: mm.tack(P, 0, y, "R"),
    0x1AE2: lambda P, y: mm.hline(P, 0, y + _H(P) * 0.45, 0.20), 0x1AE3: lambda P, y: mm.bridge(P, 0, y, False),
    0x1AE4: lambda P, y: (lambda a: [S(-a, y).L(a, y).L(a, y + a * 1.7).L(-a, y + a * 1.7).L(-a, y)])(P.nw * 0.15 + P.w * 0.3),
    0x1AE5: lambda P, y: [S(-P.nw * 0.34, y).C(-P.nw * 0.28, y + _H(P) * 1.2, -P.nw * 0.06, y + _H(P) * 1.2, 0, y + _H(P) * 0.30).C(P.nw * 0.06, y + _H(P) * 1.2, P.nw * 0.28, y + _H(P) * 1.2, P.nw * 0.34, y)],
    0x1AE7: lambda P, y: [arc(s * (P.nw * 0.15 + P.w * 0.2), y, P.nw * 0.15 + P.w * 0.2, _H(P), 180, 0) for s in (-1, 1)],
    0x1AE8: lambda P, y: mm.hline(P, 0, y + P.w * 0.3, 0.26) + mm.hline(P, 0, y + P.w * 0.3 + P.W + clear(P), 0.26),
    0x1AE9: lambda P, y: mm.angle(P, 0, y, True), 0x1AEA: lambda P, y: mm.small_arrow(P, 0, y, up=True),
    0x1AEC: lambda P, y: _run((-1.3, 1.1), (-0.65, 0), (0.0, 1.1))(P, y) + _shift(_acute(P, 0, y), P.nw * 0.24 + P.w * 0.9),
    0x1AED: lambda P, y: _run((-1.0, 1.1), (-1.0, 0), (-0.1, 1.1))(P, y) + _shift(_acute(P, 0, y), P.nw * 0.22 + P.w * 0.9),
    0x1AF0: lambda P, y: mm.two(P, lambda d: mm.comma_(P, d * 1.15, y)),
}.items():
    mm.mark(_u, "top", lambda P, f=_f: f(P, mm._top(P)))
_wide = lambda P: (lambda a, y, h: [S(-a, y).L(a, y), S(a - h, y + h).L(a, y).L(a - h, y - h)])(P.nw * 0.82, P.asc + P.xh * 0.18, P.nw * 0.13)
mm.mark(0x1AEB, "top", _wide, double=True)
for _u, _f, _k in (
    (0x1ADD, lambda P, y: (lambda r: [Dot(-_side(P) * 1.1, y + r, _dot_r(P)), ring(_side(P) * 1.1, y + r, r, r, 2.0)])(max(P.nw * 0.10, P.w * 1.5)), 1.0),
    (0x1AE6, lambda P, y: [arc(s * (P.nw * 0.15 + P.w * 0.2), y, P.nw * 0.15 + P.w * 0.2, _H(P), 180, 0) for s in (-1, 1)], 1.0),
    (0x1AEE, lambda P, y: _shift(_grave(P, 0, y), -P.w - clear(P) * 0.6) + _shift(_grave(P, 0, y), P.w + clear(P) * 0.6), 1.0),
    (0x1AEF, lambda P, y: _shift(_acute(P, 0, y), -P.w - clear(P) * 0.6) + _shift(_acute(P, 0, y), P.w + clear(P) * 0.6), 1.0)):
    mm.mark(_u, "bottom", lambda P, f=_f, k=_k: f(P, mm._bot(P, k)))
