"""Cyrillic Extended-A, -B and -C: Church Slavonic, Abkhaz and Old Abkhaz letters, and letters written over letters; plus the
rest of the combining accents (Unicode coverage, batch 2, December 2026).

Imported in glyphs.py after more_medieval.py; registers into glyphs.G.
"""
import math
import accents
import extras
import more_letters as ml
import more_marks as mm
import scripts
from accents import name_of, _bounds, _shift, _h, _dot_r, mk_tilde, mk_breve
from glyphs import S, Dot, m, cm, ring, pr, clear
from more_letters import add, low, like, pair, raised, B, x1, rev, small, arc, _mid, _with_stem, mid_hook, digraph
from more_marks import mark, _T, _U, _top, _bot, hline, tiny_plus, tiny_x, arrowhead, small_arrow
from symbols import xform


# ================================================================ Church Slavonic
_ztail = lambda P: S(P.capw * 0.90, P.w).C(P.capw * 1.04, P.w, P.capw * 1.02, P.desc * 0.55, P.capw * 0.72, P.desc * 0.50).C(P.capw * 0.50, P.desc * 0.46, P.capw * 0.36, P.desc * 0.56, P.capw * 0.24, P.desc * 0.72)
pair(0xA640, "D", "O", lambda P: B("Z", P) + [_ztail(P)])
pair(0xA642, "D", "O", lambda P: B(0xA640, P) + [S(P.capw * 0.14, P.cap / 2).L(P.capw * 0.80, P.cap / 2)])
like(0xA644, 0x1A7); like(0xA645, 0x1A8)
pair(0xA646, "S", "O", lambda P: [S(0, cm(P)["C"]).L(0, P.cap * 0.26).C(0, P.cap * 0.06, P.capw * 0.10, P.w - P.ov, P.capw * 0.38, P.w)])


def _djerv(P):
    w = P.capw * 0.98; t = P.cap * 0.76
    return [S(0, P.w).L(0, P.cap * 0.20).L(w / 2, t).L(w, P.cap * 0.20).L(w, P.w), S(w / 2, t).L(w / 2, P.cap * 1.06), S(w * 0.24, P.cap * 0.92).L(w * 0.76, P.cap * 0.92)]


pair(0xA648, "D", "D", _djerv)
like(0xA64A, 0x222); like(0xA64B, 0x1D15)


def _broad_omega(P):
    k = cm(P); w = P.capw * 1.62
    half = lambda x0, s: S(x0 + s * w * 0.24, k["C"] - P.cap * 0.05).C(x0 + s * w * 0.10, k["C"] + P.ov, x0, P.cap * 0.84, x0, P.cap * 0.48).C(x0, P.cap * 0.16, x0 + s * w * 0.10, P.w - P.ov, x0 + s * w * 0.24, P.w - P.ov) \
        .C(x0 + s * w * 0.40, P.w - P.ov, x0 + s * w * 0.5, P.cap * 0.14, x0 + s * w * 0.5, P.cap * 0.36)
    return [half(0, 1), half(w, -1)]


pair(0xA64C, "R", "R", _broad_omega)
_yer_top = lambda P: [S(0, P.cap - P.w - P.nw * 0.2).C(0, cm(P)["C"] + P.ov, -P.capw * 0.30, cm(P)["C"] + P.ov, -P.capw * 0.32, P.cap * 0.74)]
pair(0xA64E, "O", "R", lambda P: [S(0, P.w).L(0, P.cap - P.w - P.nw * 0.2)] + scripts.Soft(P)[-1:] + _yer_top(P) if len(scripts.Soft(P)) > 1 else scripts.Soft(P) + _yer_top(P))
pair(0xA650, "O", "S", lambda P: (lambda st: st + [S(x1(st) + P.capw * 0.30 + P.W * 0.5, P.w).L(x1(st) + P.capw * 0.30 + P.W * 0.5, cm(P)["C"])])(scripts.Hard(P)))
_yat = lambda P: scripts.Soft(P) + [S(-P.capw * 0.26, P.cap * 0.78).L(P.capw * 0.34, P.cap * 0.78)]
pair(0xA652, "S", "R", lambda P: (lambda dx: [S(0, P.w).L(0, cm(P)["C"]), S(0, P.cap * 0.40).L(dx, P.cap * 0.40)] + _shift(scripts.Soft(P) + [S(-P.capw * 0.20, P.cap * 0.78).L(P.capw * 0.34, P.cap * 0.78)], dx))(P.capw * 0.42 + P.W * 0.4))
pair(0xA654, "R", "S", lambda P: rev(scripts.Yu(P)))
pair(0xA656, "S", "D", _with_stem(lambda P: B("A", P), 0.36, 0.22))


def _closed_yus(P):
    k = cm(P); w = P.capw * 1.14; y = P.cap * 0.42; f = (y - P.w) / (k["C"] - P.w)
    return [S(0, P.w).L(w / 2, k["C"]).L(w, P.w).L(0, P.w), S(w / 2 * f, y).L(w - w / 2 * f, y), S(w / 2, y).L(w / 2, P.w)]


pair(0xA658, "D", "D", _closed_yus)


def _blended_yus(P):
    k = cm(P); w = P.capw * 1.22; y = P.cap * 0.56; e = P.cap * 0.30
    return [S(w * 0.14, k["C"]).L(w * 0.86, k["C"]).L(w / 2, y).L(w * 0.14, k["C"]), S(w / 2, y).L(w / 2, P.w), S(0, P.w).L(0, e).L(w, e).L(w, P.w)]


pair(0xA65A, "S", "S", _blended_yus)
pair(0xA65C, "S", "D", _with_stem(_closed_yus, 0.42, 0.24))
pair(0xA65E, "D", "D", lambda P: (lambda w, k: [S(w / 2, P.w).L(w / 2, k["C"]), S(0, P.cap * 0.40).C(w * 0.08, P.cap * 0.66, w * 0.30, P.cap * 0.84, w / 2, k["C"]).C(w * 0.70, P.cap * 0.84, w * 0.92, P.cap * 0.66, w, P.cap * 0.40)])(P.capw * 1.10, cm(P)))
pair(0xA660, "O", "S", lambda P: rev(scripts.Tse(P)))
_soft_bar = lambda P, st: st + [S(x1(st) - P.W, cm(P)["C"]).L(x1(st) + P.capw * 0.40, cm(P)["C"]).L(x1(st) + P.capw * 0.40, P.cap * 0.76)]
pair(0xA662, "D", "O", lambda P: (lambda st, xr: st + [S(P.capw * 0.60, cm(P)["C"]).L(xr + P.capw * 0.34, cm(P)["C"]).L(xr + P.capw * 0.34, P.cap * 0.76)])(scripts.De(P), x1(scripts.De(P))))
pair(0xA664, "D", "O", lambda P: _soft_bar(P, scripts.El(P)))
pair(0xA666, "S", "O", lambda P: _soft_bar(P, B("M", P)))
_eye = lambda P: min(pr(P), P.cap * 0.10)
pair(0xA668, "R", "R", lambda P: (lambda st: st + [Dot(_mid(st), P.cap / 2, _eye(P))])(B("O", P)))
pair(0xA66A, "R", "R", lambda P: (lambda rx: [ring(rx, P.cap / 2, rx, cm(P)["ry"], P.n)] + [Dot(rx + s * max(rx * 0.40, _eye(P) + clear(P) * 0.6), P.cap / 2, _eye(P)) for s in (1, -1)])(P.capw * 0.70))
pair(0xA66C, "R", "R", lambda P: (lambda a: a + _shift(B(0xA668, P), x1(a) - _bounds(a)[0]))(B(0xA668, P)))


def _many_eyes(P):
    """ꙮ, the seven-eyed O of one old manuscript."""
    r = P.xh * 0.34; cx, cy = r * 3, P.cap / 2; out = []
    for x, y in [(cx, cy)] + [(cx + 2 * r * math.cos(math.radians(a)), cy + 2 * r * math.sin(math.radians(a))) for a in range(0, 360, 60)]:
        out += [ring(x, y, r, r, 2.0), Dot(x, y, min(_eye(P), r - P.w - clear(P) * 0.8) if r - P.w - clear(P) * 0.8 > 20 else 20)]
    return out


add(0xA66E, "R", "R", _many_eyes)
extras.WSCALE[name_of(0xA66E)] = 0.72
mm.alone(0xA673, lambda P: (lambda r, cy: [S(*[f(math.radians(90)) for f in (lambda t: r * math.cos(t), lambda t: cy + r * math.sin(t))])] and
                            (lambda pts: [_closed(pts)])([((r if i % 2 == 0 else r * 0.56) * math.cos(math.radians(90 + 30 * i)), cy + (r if i % 2 == 0 else r * 0.56) * math.sin(math.radians(90 + 30 * i))) for i in range(12)]))(P.capw * 0.48, P.cap / 2))


def _closed(pts):
    s = S(*pts[0])
    for q in pts[1:]:
        s.L(*q)
    s.L(*pts[0]); s.p.close()
    return s


mm.alone(0xA67E, lambda P: mk_breve(P, 0, P.cap - _h(P, 1) - P.w, 0.8))
_payerok = lambda P: xform(scripts.Che(small(P)), 0.46, 0.46, 0, 0)
mm.alone(0xA67F, lambda P: _shift(_payerok(P), 0, P.cap * 0.62))

# ---------------------------------------------------------------- Abkhaz and Ossetic of the 1800s
pair(0xA680, "D", "D", lambda P: scripts.De(P) + [S(P.capw * 0.52, cm(P)["C"]).L(P.capw * 0.52, P.cap * 1.16)])
pair(0xA682, "O", "O", lambda P: (lambda st: st + [S(x1(st) - P.capw * 0.07, P.cap * 0.74).L(x1(st) - P.capw * -0.01, P.cap * 1.06)])(B("S", P)))
pair(0xA684, "O", "D", lambda P: (lambda z: z + _shift([S(0, P.cap * 0.52).L(P.capw * 0.40, P.cap * 0.52), S(P.capw * 0.40, P.w).L(P.capw * 0.40, cm(P)["C"]), S(P.capw * 1.10, cm(P)["C"]).L(P.capw * 0.40, P.cap * 0.52).L(P.capw * 1.10, P.w)], x1(z) - P.capw * 0.10))(scripts.Ze(P)))
pair(0xA686, "S", "S", lambda P: (lambda w: [S(0, cm(P)["C"]).L(0, P.cap * 0.56).C(0, P.cap * 0.40, w * 0.12, P.cap * 0.36, w * 0.26, P.cap * 0.36).L(w, P.cap * 0.36), S(w / 2, cm(P)["C"]).L(w / 2, P.cap * 0.36), S(w, cm(P)["C"]).L(w, P.w)])(P.capw * 1.24))
_curl_tail = lambda P, x: S(x, P.w).C(x + P.nw * 0.42, P.w * 0.4, x + P.nw * 0.44, P.desc * 0.92, x + P.nw * 0.04, P.desc * 0.92).C(x - P.nw * 0.24, P.desc * 0.92, x - P.nw * 0.24, P.desc * 0.44, x + P.nw * 0.02, P.desc * 0.46)
pair(0xA688, "D", "O", lambda P: (lambda w: [S(0, P.desc * 0.40).L(0, P.w).L(w, P.w), S(w * 0.10, P.w).C(w * 0.24, P.cap * 0.30, w * 0.28, P.cap * 0.6, w * 0.30, cm(P)["C"]).L(w * 0.84, cm(P)["C"]).L(w * 0.84, P.w), _curl_tail(P, w)])(P.capw * 1.10))
pair(0xA68A, "O", "R", lambda P: B("T", P) + mid_hook(P, P.capw * 0.49, P.cap * 0.52, P.cap))
pair(0xA68C, "O", "O", lambda P: [S(0, cm(P)["C"]).L(P.capw * 0.98, cm(P)["C"]), S(P.capw * 0.46, cm(P)["C"]).L(P.capw * 0.46, P.cap * 0.26).C(P.capw * 0.46, P.w, P.capw * 0.60, P.w - P.ov, P.capw * 0.94, P.w + P.cap * 0.03)])
_under_u = lambda P, xe: S(xe, P.w).C(xe + P.nw * 0.26, P.desc * 0.10, xe + P.nw * 0.22, P.desc * 0.66, xe - P.nw * 0.20, P.desc * 0.66).L(P.nw * 0.10, P.desc * 0.62)
pair(0xA68E, "S", "S", lambda P: (lambda w: [S(0, cm(P)["C"]).L(0, P.w).L(w, P.w), S(w, cm(P)["C"]).L(w, P.w), _under_u(P, w)])(P.capw * 0.92))
pair(0xA690, "O", "O", lambda P: [S(0, cm(P)["C"]).L(P.capw * 1.0, cm(P)["C"]), S(P.capw * 0.52, cm(P)["C"]).L(P.capw * 0.52, P.cap * 0.04).C(P.capw * 0.52, P.desc * 0.46, P.capw * 0.36, P.desc * 0.60, P.capw * 0.02, P.desc * 0.56)])
pair(0xA692, "O", "S", lambda P: (lambda w: [S(0, cm(P)["C"]).L(w, cm(P)["C"]).L(w, P.w), S(w * 0.38, cm(P)["C"]).L(w * 0.38, P.cap * 0.60).C(w * 0.38, P.cap * 0.44, w * 0.50, P.cap * 0.42, w * 0.64, P.cap * 0.42).L(w, P.cap * 0.42)])(P.capw * 1.12))
pair(0xA694, "S", "S", lambda P: (lambda w: [S(0, P.w).L(0, P.cap * 0.72).C(0, P.cap * 1.04, w * 0.72, P.cap * 1.04, w * 0.72, P.cap * 0.76), S(0, P.cap * 0.34).C(w * 0.10, P.cap * 0.56, w, P.cap * 0.62, w, P.cap * 0.30).L(w, P.w)])(P.capw * 0.80))
pair(0xA696, "S", "S", lambda P: (lambda w: [S(0, cm(P)["C"]).L(0, P.w).L(w, P.w), S(w / 2, cm(P)["C"]).L(w / 2, P.w), S(w, cm(P)["C"]).L(w, P.w), _under_u(P, w)])(P.capw * 1.30))
like(0xA698, 0xA74E); like(0xA699, 0xA74F)
pair(0xA69A, "R", "R", lambda P: (lambda rx: [ring(rx, P.cap / 2, rx, cm(P)["ry"], P.n), S(rx, cm(P)["C"]).L(rx, P.w), S(0, P.cap / 2).L(2 * rx, P.cap / 2)])(P.capw * 0.56))
raised(0xA69C, 0x44A); raised(0xA69D, 0x44C)

# ================================================================ Cyrillic Extended-C: letter forms of old printed books
low(0x1C80, "R", "R", lambda P: (lambda w: [arc(w * 0.52, P.xh / 2, w * 0.52, m(P)["ry"], 48, 312, P.n), S(w * 0.10, P.xh * 0.50).C(w * 0.60, P.xh * 0.62, w * 1.06, P.xh * 0.72, w * 0.90, P.xh * 0.86), S(w * 0.10, P.xh * 0.50).C(w * 0.60, P.xh * 0.38, w * 1.06, P.xh * 0.28, w * 0.90, P.xh * 0.14)])(P.nw * 1.0))
low(0x1C81, "D", "D", lambda P: (lambda w: [S(0, P.desc * 0.80).L(0, P.w).L(w, P.w).L(w, P.desc * 0.80), S(w * 0.14, P.w).C(w * 0.24, P.xh * 0.30, w * 0.28, P.xh * 0.6, w * 0.30, m(P)["X"]).L(w * 0.82, m(P)["X"]).L(w * 0.82, P.w)])(P.nw * 1.20))
low(0x1C82, "R", "R", lambda P: [ring(P.nw * 0.36, P.xh / 2, P.nw * 0.36, m(P)["ry"], P.n)])
low(0x1C83, "R", "O", lambda P: [arc(P.nw * 0.62, P.xh / 2, P.nw * 0.62, m(P)["ry"], 48, 312, P.n)])
add(0x1C84, "O", "O", lambda P: [S(0, P.xh * 0.94).L(0, m(P)["A"] * 0.94).L(P.nw * 0.72, m(P)["A"] * 0.94).L(P.nw * 0.72, P.w)])
low(0x1C85, "S", "S", lambda P: [S(0, P.w).L(0, m(P)["X"]).L(P.nw * 1.40, m(P)["X"]).L(P.nw * 1.40, P.w), S(P.nw * 0.70, m(P)["X"]).L(P.nw * 0.70, P.w)])
add(0x1C86, "O", "R", lambda P: B(0x44C, P) + [S(0, P.xh * 0.6).L(0, m(P)["A"]).L(-P.nw * 0.32, m(P)["A"])])
add(0x1C87, "O", "R", lambda P: B(0x44C, P) + [S(0, P.xh * 0.6).L(0, m(P)["A"]), S(-P.nw * 0.30, P.xh).L(P.nw * 0.34, P.xh)])
low(0x1C88, "R", "R", lambda P: (lambda w: [ring(w / 2, P.xh * 0.27, w * 0.42, P.xh * 0.27 - P.w + P.ov, P.n), S(0, P.xh * 1.10).L(w * 0.5, P.xh * 0.56), S(w, P.xh * 1.10).L(w * 0.5, P.xh * 0.56)])(P.nw * 0.90))


# ================================================================ letters written over letters
def over_letter(uv, src, s=0.46, below=False, extra=None):
    def fn(P):
        st = xform(src(P) if callable(src) else B(src, P), s, s, 0, 0)
        b = _bounds(st)
        st = _shift(st, -(b[0] + b[2]) / 2, (_bot(P, 1.6) + P.xh * 0.02 - b[1]) if below else _top(P) - b[1])
        return st + (extra(P, st) if extra else [])
    mark(uv, "bottom" if below else "top", fn)
    extras.WSCALE[name_of(uv)] = 0.72


_colour = {0x2DE0: 0x431, 0x2DE1: 0x432, 0x2DE2: 0x433, 0x2DE3: 0x434, 0x2DE4: 0x436, 0x2DE5: 0x437, 0x2DE6: 0x43A, 0x2DE7: 0x43B, 0x2DE8: 0x43C, 0x2DE9: 0x43D,
           0x2DEA: "o", 0x2DEB: 0x43F, 0x2DEC: "p", 0x2DED: "c", 0x2DEE: 0x442, 0x2DEF: "x", 0x2DF0: 0x446, 0x2DF1: 0x447, 0x2DF2: 0x448, 0x2DF3: 0x449, 0x2DF4: 0x473,
           0x2DF6: "a", 0x2DF7: "e", 0x2DF8: 0xA649, 0x2DF9: 0xA64B, 0x2DFA: 0x463, 0x2DFB: 0x44E, 0x2DFC: 0xA657, 0x2DFD: 0x467, 0x2DFE: 0x46B, 0x2DFF: 0x46D,
           0xA674: 0x454, 0xA675: 0x438, 0xA676: 0x457, 0xA677: 0x443, 0xA678: 0x44A, 0xA67A: 0x44C, 0xA67B: 0x461, 0xA69E: 0x444, 0xA69F: 0x465}
_colour[0xA679] = scripts.yeru_apart                     # the bar of a small ы stands clear
for _uv, _n in _colour.items():
    over_letter(_uv, _n)
over_letter(0x2DF5, digraph("c", 0x442))
for _uv, _n in {0x1DD4: "ae", 0x1DD5: 0xA735, 0x1DD6: 0xA739, 0x1DD7: 0xE7, 0x1DD8: 0xA77A, 0x1DD9: 0xF0, 0x1DDA: "g", 0x1DDB: 0x262, 0x1DDC: "k", 0x1DDD: ml._plain_l,
                0x1DDE: 0x29F, 0x1DDF: 0x1D0D, 0x1DE0: "n", 0x1DE1: 0x274, 0x1DE2: 0x280, 0x1DE3: 0xA75B, 0x1DE4: "s", 0x1DE5: 0x17F, 0x1DE6: "z", 0x1DE7: 0x3B1, 0x1DE8: "b",
                0x1DE9: 0x3B2, 0x1DEA: 0x259, 0x1DEB: "f", 0x1DEC: 0xAB38, 0x1DEE: "p", 0x1DEF: 0x283, 0x1DF1: "w", 0x1DF2: 0xE4, 0x1DF3: 0xF6, 0x1DF4: 0xFC,
                0x1ACC: 0x1D79, 0x1ACD: 0xA783, 0x1ACE: 0xA787, 0x1DD2: 0xA76F}.items():
    over_letter(_uv, _n)
_cross_low = lambda n: (lambda P: B(n, P) + [S(-P.nw * 0.36, -P.xh * 0.10).L(P.nw * 0.24, P.xh * 0.40)])
over_letter(0x1DED, _cross_low("o")); over_letter(0x1DF0, _cross_low("u"))
over_letter(0x1DD3, lambda P: [S(0, P.xh * 0.70).C(P.nw * 0.05, P.w, P.nw * 0.60, P.w, P.nw * 0.66, P.xh * 0.40).C(P.nw * 0.72, P.w, P.nw * 1.30, P.w, P.nw * 1.32, P.xh * 0.70)])
over_letter(0x1DCA, "r", below=True); over_letter(0x1ABF, "w", 0.40, below=True); over_letter(0x1AC0, 0x28D, 0.40, below=True)

# ================================================================ accents: Extended and Supplement
_g = lambda P: P.W + clear(P)
_acute, _grave = accents.mk_acute, accents.mk_grave
_zig = lambda P, y, pts, w=0.30: (lambda h: [(lambda s: [s.L(x * P.nw * w, y + v * h) for x, v in pts[1:]] and s)(S(pts[0][0] * P.nw * w, y + pts[0][1] * h))])(_h(P, 1) * 0.9)
_dot = lambda P, x, y: Dot(x, y, _dot_r(P))
_par = lambda P, x, y, right, k=1.0: (lambda h, s: S(x - s * P.nw * 0.07, y + h).C(x + s * P.nw * 0.05, y + h * 0.75, x + s * P.nw * 0.05, y + h * 0.25, x - s * P.nw * 0.07, y))(_h(P, 1) * 1.7 * k, 1 if right else -1)
_brk = lambda P, x, y, right: (lambda h, s: S(x - s * P.nw * 0.10, y + h).L(x, y + h).L(x, y).L(x - s * P.nw * 0.10, y))(_h(P, 1) * 1.6, 1 if right else -1)
_infinity = lambda P, y: (lambda r: [ring(-r, y + r, r, r * 0.95, 2.0), ring(r, y + r, r, r * 0.95, 2.0)])(max(P.nw * 0.12, P.w * 1.5))
_waves = lambda P, y, n=2, w=0.36: (lambda h, d: [(lambda s: [s.L(-P.nw * w + d * i, y + (h if i % 2 else 0)) for i in range(1, 2 * n + 1)] and s)(S(-P.nw * w, y))])(_h(P, 1) * 0.8, P.nw * w / n)
_lh = lambda P, y, right, up=True: (lambda a, h: [S(-a, y).L(a, y), S(a if right else -a, y).L((a - h) if right else (h - a), y + (h if up else -h))])(P.nw * 0.32, P.nw * 0.15)
_arrow = lambda P, y, right: (lambda a, h: [S(-a, y).L(a, y)] + [S((a - h) if right else (h - a), y + h).L(a if right else -a, y).L((a - h) if right else (h - a), y - h)])(P.nw * 0.40, P.nw * 0.19)
_yy = lambda P, y: y + P.nw * 0.19
_hash = lambda P, y: [S(s * _g(P) * 0.55, y).L(s * _g(P) * 0.55, y + _g(P) * 2.2) for s in (1, -1)] + [S(-_g(P) * 1.1, y + _g(P) * (1.1 + 0.55 * s)).L(_g(P) * 1.1, y + _g(P) * (1.1 + 0.55 * s)) for s in (1, -1)]
_shape = lambda P, y, pts, k=1.0: (lambda h: [S(pts[0][0] * P.nw, y + pts[0][1] * h).C(*[c for x, v in pts[1:] for c in (x * P.nw, y + v * h)])])(_h(P, 1) * k)
_ring_arrow = lambda P, right: (lambda r, cx, cy, s: [arc(0, cy, P.nw * 0.30, _h(P, 1) * 1.1, 180 if right else 0, 10 if right else 170), S(s * P.nw * 0.30 - s * P.nw * 0.22, cy).L(s * P.nw * 0.30, cy - P.nw * 0.02).L(s * P.nw * 0.30 + s * P.nw * 0.02, cy + P.nw * 0.22)])(0, 0, _top(P) + P.w * 0.4, 1 if right else -1)
for _uv, _fn in {
    0x1AB0: lambda P, y: _zig(P, y, [(-1, 0), (-0.5, 1), (0, 0), (0.5, 1), (1, 0)]),
    0x1AB1: lambda P, y: (lambda r: [ring(0, y + r, r, r, 2.0), _dot(P, -r - _g(P) * 0.9 - _dot_r(P) * 0.4, y + r), _dot(P, r + _g(P) * 0.9 + _dot_r(P) * 0.4, y + r)])(max(P.nw * 0.12, P.w * 1.5)),
    0x1AB2: _infinity, 0x1AB3: lambda P, y: (lambda h, a: [S(0, y + h).L(0, y), S(-a, y + a).L(0, y).L(a, y + a)])(_h(P, 1) * 1.5, P.nw * 0.14),
    0x1AB4: lambda P, y: [_dot(P, 0, y + _dot_r(P) + _g(P) * 1.1)] + [_dot(P, s * _g(P) * 0.75, y + _dot_r(P)) for s in (1, -1)],
    0x1ABB: lambda P, y: [_par(P, -P.nw * 0.26, y, False), _par(P, P.nw * 0.26, y, True)],
    0x1ABC: lambda P, y: [_par(P, s * (P.nw * 0.24 + d * _g(P)), y, s > 0) for s in (1, -1) for d in (0, 1)],
    0x1AC1: lambda P, y: [_par(P, -P.nw * 0.60, y, False)], 0x1AC2: lambda P, y: [_par(P, P.nw * 0.60, y, True)],
    0x1AC5: lambda P, y: [_brk(P, -P.nw * 0.28, y, False), _brk(P, P.nw * 0.28, y, True)],
    0x1AC6: _hash, 0x1AC7: lambda P, y: [arc(s * P.nw * 0.15, y + _h(P, 1) * 0.8, P.nw * 0.15, _h(P, 1) * 0.8, 180, 360) for s in (-1, 1)],
    0x1AC8: lambda P, y: tiny_plus(P, 0, y), 0x1AC9: lambda P, y: tiny_plus(P, -P.nw * 0.24 - P.w * 0.5, y) + tiny_plus(P, P.nw * 0.24 + P.w * 0.5, y),
    0x1ACB: lambda P, y: [S(d * _g(P) - P.nw * 0.05, y).L(d * _g(P) + P.nw * 0.08, y + _h(P, 1)) for d in (-1, 0, 1)],
    0x1DC0: lambda P, y: _grave(P, 0, y + P.xh * 0.04, 1.2) + [_dot(P, -P.nw * 0.20 - P.w * 0.4, y + _dot_r(P) * 0.6), _dot(P, P.nw * 0.20 + P.w * 0.4, y + _h(P, 1) * 1.3)],
    0x1DC1: lambda P, y: _acute(P, 0, y + P.xh * 0.04, 1.2) + [_dot(P, -P.nw * 0.20 - P.w * 0.4, y + _h(P, 1) * 1.3), _dot(P, P.nw * 0.20 + P.w * 0.4, y + _dot_r(P) * 0.6)],
    0x1DC3: lambda P, y: mk_breve(P, 0, y, 0.9) + [S(P.nw * 0.22, y + _h(P, 1) * 0.8).L(P.nw * 0.34, y + _h(P, 1) * 0.8)],
    0x1DC4: lambda P, y: _zig(P, y, [(-1, 0), (0, 0), (1, 1)]), 0x1DC5: lambda P, y: _zig(P, y, [(-1, 1), (0, 0), (1, 0)]),
    0x1DC6: lambda P, y: _zig(P, y, [(-1, 1), (0, 1), (1, 0)]), 0x1DC7: lambda P, y: _zig(P, y, [(-1, 0), (0, 1), (1, 1)]),
    0x1DC8: lambda P, y: _zig(P, y, [(-1, 1), (-0.4, 0), (0.4, 1), (1, 0)]), 0x1DC9: lambda P, y: _zig(P, y, [(-1, 0), (-0.4, 1), (0.4, 0), (1, 1)]),
    0x1DCB: lambda P, y: _shape(P, y, [(-0.32, 1), (-0.28, -0.2), (-0.06, -0.2), (0.0, 0.7)]) + [S(0, y + _h(P, 1) * 0.7).L(P.nw * 0.32, y + _h(P, 1) * 0.7)],
    0x1DCC: lambda P, y: [S(-P.nw * 0.32, y + _h(P, 1) * 0.7).L(0, y + _h(P, 1) * 0.7)] + _shape(P, y, [(0, 0.7), (0.06, -0.2), (0.28, -0.2), (0.32, 1)]),
    0x1DCE: lambda P, y: _shape(P, y, [(0.02, 0), (-0.20, 0.5), (-0.12, 1.3), (0.14, 1.2)]),
    0x1DD1: lambda P, y: _shape(P, y, [(-0.30, 0.2), (-0.10, 1.9), (0.10, -1.0), (0.30, 0.8)]),
    0x1DF5: lambda P, y: mm.tack(P, 0, y, "U"), 0x1DF6: lambda P, y: mk_breve(P, P.nw * 0.50, y, 0.7), 0x1DF7: lambda P, y: mk_breve(P, -P.nw * 0.50, y, 0.7),
    0x1DF8: lambda P, y: [_dot(P, -P.nw * 0.50, y + _dot_r(P))], 0x1DFB: lambda P, y: [S(d * _g(P) - P.nw * 0.05, y).L(d * _g(P) + P.nw * 0.08, y + _h(P, 1)) for d in (-1, 0, 1)] + [S(-P.nw * 0.40, y + _h(P, 1) * 0.1).L(P.nw * 0.40, y + _h(P, 1) * 0.9)],
    0x1DFE: lambda P, y: arrowhead(P, 0, y, "L"),
    0x20D0: lambda P, y: _lh(P, y + P.w * 0.3, False), 0x20D1: lambda P, y: _lh(P, y + P.w * 0.3, True), 0x20D6: lambda P, y: _arrow(P, _yy(P, y), False), 0x20D7: lambda P, y: _arrow(P, _yy(P, y), True),
    0x20D4: lambda P, y: _ring_arrow(P, False), 0x20D5: lambda P, y: _ring_arrow(P, True),
    0x20DB: lambda P, y: [_dot(P, d * (_dot_r(P) * 2 + clear(P)), y + _dot_r(P)) for d in (-1, 0, 1)], 0x20DC: lambda P, y: [_dot(P, d * (_dot_r(P) * 2 + clear(P)), y + _dot_r(P)) for d in (-1.5, -0.5, 0.5, 1.5)],
    0x20E1: lambda P, y: _shift(small_arrow(P, 0, 0, both=True, w=0.36), 0, y), 0x20E9: lambda P, y: [S(-P.nw * 0.56, y).L(-P.nw * 0.56, y + _h(P, 1)).L(P.nw * 0.56, y + _h(P, 1)).L(P.nw * 0.56, y)],
    0x20F0: lambda P, y: (lambda r: [S(r * math.cos(math.radians(a)), y + r + r * math.sin(math.radians(a))).L(-r * math.cos(math.radians(a)), y + r - r * math.sin(math.radians(a))) for a in (90, 30, 150)])(P.nw * 0.17 + P.w * 0.3),
    0xA66F: lambda P, y: [S(-P.nw * 0.40, y).L(-P.nw * 0.40, y + P.xh * 0.12).L(P.nw * 0.40, y + P.xh * 0.12).L(P.nw * 0.40, y)],
    0xA67C: lambda P, y: mk_breve(P, 0, y, 0.75), 0xA67D: lambda P, y: (lambda st: _shift(st, -_mid(st), y))(_payerok(P)),
    0xFE2E: lambda P, y: [S(-P.nw * 0.44, y).L(-P.nw * 0.44, y + P.xh * 0.10).L(P.nw * 0.50, y + P.xh * 0.10)], 0xFE2F: lambda P, y: [S(-P.nw * 0.50, y + P.xh * 0.10).L(P.nw * 0.44, y + P.xh * 0.10).L(P.nw * 0.44, y + P.xh * 0.20)],
    0xFE24: lambda P, y: [S(0, y + P.xh * 0.10).L(P.nw * 0.62, y + P.xh * 0.10)], 0xFE25: lambda P, y: [S(-P.nw * 0.62, y + P.xh * 0.10).L(0, y + P.xh * 0.10)], 0xFE26: lambda P, y: hline(P, 0, y + P.xh * 0.10, 0.62),
    0xFE20: lambda P, y: [arc(P.nw * 0.62, y, P.nw * 0.62, P.xh * 0.18, 180, 90)], 0xFE21: lambda P, y: [arc(-P.nw * 0.62, y, P.nw * 0.62, P.xh * 0.18, 90, 0)],
    0xFE22: lambda P, y: _shape(P, y, [(-0.44, 0), (-0.24, 1.6), (0.20, 1.6), (0.60, 0.6)]), 0xFE23: lambda P, y: _shape(P, y, [(-0.60, 0.6), (-0.20, -0.4), (0.24, -0.4), (0.44, 1.2)]),
}.items():
    mark(_uv, "top", _T(_fn))
for _uv, _hh, _fn in [
    (0x1AB5, 1.0, lambda P, y: tiny_x(P, -P.nw * 0.20 - P.w * 0.5, y) + tiny_x(P, P.nw * 0.20 + P.w * 0.5, y)), (0x1AB6, 0.8, lambda P, y: _waves(P, y)),
    (0x1AB7, 1.1, lambda P, y: _shape(P, y, [(-0.05, 1.2), (-0.10, 0.6), (0.0, 0.1), (0.12, 0.0)])), (0x1AB8, 1.1, lambda P, y: [s for d in (-1, 1) for s in _shift(_shape(P, y, [(-0.05, 1.2), (-0.10, 0.6), (0.0, 0.1), (0.12, 0.0)]), d * (_g(P) * 0.62 + P.nw * 0.04))]),
    (0x1AB9, 1.0, lambda P, y: [S(-P.nw * 0.34, y).L(-P.nw * 0.06, y + _h(P, 1))]), (0x1ABA, 1.0, lambda P, y: [S(-P.nw * 0.34, y).L(-P.nw * 0.06, y + _h(P, 1)), _dot(P, -P.nw * 0.32, y)]),
    (0x1ABD, 1.7, lambda P, y: [_par(P, -P.nw * 0.26, y, False), _par(P, P.nw * 0.26, y, True)]), (0x1AC3, 1.7, lambda P, y: [_par(P, -P.nw * 0.60, y, False)]), (0x1AC4, 1.7, lambda P, y: [_par(P, P.nw * 0.60, y, True)]),
    (0x1ACA, 1.2, lambda P, y: tiny_plus(P, -P.nw * 0.24 - P.w * 0.5, y) + tiny_plus(P, P.nw * 0.24 + P.w * 0.5, y)),
    (0x1DC2, 1.0, lambda P, y: _zig(P, y, [(-1, 1.2), (-0.1, 0.8), (0.1, 0.3), (1, 0)])), (0x1DCF, 1.3, lambda P, y: [S(P.nw * 0.10, y + _h(P, 1) * 1.3).L(-P.nw * 0.12, y + _h(P, 1) * 0.75).L(P.nw * 0.12, y + _h(P, 1) * 0.55).L(-P.nw * 0.10, y)]),
    (0x1DD0, 1.0, lambda P, y: [S(-P.nw * 0.24, y + _h(P, 1) * 0.8).L(-P.nw * 0.24, y).L(P.nw * 0.30, y)]), (0x1DF9, 0.9, lambda P, y: [S(-P.nw * 0.56, y + _h(P, 1)).L(-P.nw * 0.56, y).L(P.nw * 0.56, y).L(P.nw * 0.56, y + _h(P, 1))]),
    (0x1DFA, 1.0, lambda P, y: [_dot(P, -P.nw * 0.50, -P.xh * 0.14 - _dot_r(P))]), (0x1DFD, 1.6, lambda P, y: mk_tilde(P, 0, y, 1.0) + mk_tilde(P, 0, y + _g(P) + P.xh * 0.02, 1.0)),
    (0x1DFF, 1.2, lambda P, y: arrowhead(P, -P.nw * 0.18, y, "R") + arrowhead(P, P.nw * 0.20, y + P.nw * 0.04, "D")),
    (0x20E8, 0.6, lambda P, y: [_dot(P, d * (_dot_r(P) * 2 + clear(P)), -P.xh * 0.14 - _dot_r(P)) for d in (-1, 0, 1)]),
    (0x20EC, 0.9, lambda P, y: _lh(P, -P.xh * 0.16 - P.w, True, False)), (0x20ED, 0.9, lambda P, y: _lh(P, -P.xh * 0.16 - P.w, False, False)), (0x20EE, 1.3, lambda P, y: _arrow(P, _yy(P, y), False)), (0x20EF, 1.3, lambda P, y: _arrow(P, _yy(P, y), True)),
    (0xFE27, 1.0, lambda P, y: [arc(P.nw * 0.62, y + P.xh * 0.14, P.nw * 0.62, P.xh * 0.16, 180, 270)]), (0xFE28, 1.0, lambda P, y: [arc(-P.nw * 0.62, y + P.xh * 0.14, P.nw * 0.62, P.xh * 0.16, 270, 360)]),
    (0xFE29, 1.0, lambda P, y: _shape(P, y, [(-0.44, 0), (-0.24, 1.4), (0.20, 1.4), (0.60, 0.6)])), (0xFE2A, 1.0, lambda P, y: _shape(P, y, [(-0.60, 0.6), (-0.20, -0.2), (0.24, -0.2), (0.44, 1.2)])),
    (0xFE2B, 0.6, lambda P, y: [S(0, y).L(P.nw * 0.62, y)]), (0xFE2C, 0.6, lambda P, y: [S(-P.nw * 0.62, y).L(0, y)]), (0xFE2D, 0.6, lambda P, y: hline(P, 0, y, 0.62))]:
    mark(_uv, "bottom", _U(_fn, _hh))
mark(0x1DCD, "top", lambda P: (lambda y: [S(-P.nw * 0.90, y).L(0, y + _h(P, 1) * 1.1).L(P.nw * 0.90, y)])(_top(P) + P.xh * 0.06), double=True)
mark(0x1DFC, "bottom", lambda P: mm.wide_arc(P, _bot(P, 1.0), True), double=True)
extras.WSCALE.update({name_of(u): 0.72 for u in (0x1AB0, 0x1AB2, 0x1ABC, 0x1AC6, 0x1AC9, 0x1ACA, 0x1ACB, 0x1DFB, 0x20D4, 0x20D5, 0x20E1, 0x20F0, 0x1AB5, 0x1DC8, 0x1DC9, 0xA67D, 0xA67F, 0x20D6, 0x20D7, 0x20EE, 0x20EF, 0x1AB1, 0x1AB3, 0x1DFF, 0x20D9, 0x20DA, 0x1DCF, 0x1AC5)})

# ---------------------------------------------------------------- through and around a letter
_CY = 0.48                                                              # a letter's middle, in x-heights: where "over" marks are anchored
_R = lambda P: P.cap * 0.80
_c = lambda P: P.xh * _CY
_poly = lambda P, pts: [_closed([(x * _R(P), _c(P) + y * _R(P)) for x, y in pts])]


def _soft_square(cx, cy, a, r):
    """Square of half-width a with rounded corners."""
    k = r * 0.45; s = S(cx - a + r, cy - a)
    s.L(cx + a - r, cy - a).C(cx + a - k, cy - a, cx + a, cy - a + k, cx + a, cy - a + r).L(cx + a, cy + a - r).C(cx + a, cy + a - k, cx + a - k, cy + a, cx + a - r, cy + a)
    s.L(cx - a + r, cy + a).C(cx - a + k, cy + a, cx - a, cy + a - k, cx - a, cy + a - r).L(cx - a, cy - a + r).C(cx - a, cy - a + k, cx - a + k, cy - a, cx - a + r, cy - a)
    s.p.close()
    return s


_xring = lambda P: ring(0, _c(P), P.nw * 0.28, P.nw * 0.28, 2.0)
_flag = lambda P, s: [arc(0, _c(P), P.nw * 0.24, P.nw * 0.24, 60, 60 + 290 * s), S(P.nw * 0.24 * 0.5 - P.nw * 0.02, _c(P) + P.nw * 0.36).L(P.nw * 0.12, _c(P) + P.nw * 0.21).L(P.nw * 0.30, _c(P) + P.nw * 0.10)]
for _uv, _fn in {
    0x1ABE: lambda P: [_par(P, -P.nw * 0.66, _c(P) - _h(P, 1) * 0.85, False), _par(P, P.nw * 0.66, _c(P) - _h(P, 1) * 0.85, True)],
    0x20D2: lambda P: [S(0, _c(P) - P.cap * 0.68).L(0, _c(P) + P.cap * 0.68)], 0x20D3: lambda P: [S(0, _c(P) - P.xh * 0.36).L(0, _c(P) + P.xh * 0.36)],
    0x20D8: lambda P: [_xring(P)], 0x20D9: lambda P: _flag(P, 1), 0x20DA: lambda P: ml.mirror_x(_flag(P, 1), 0),
    0x20DD: lambda P: [ring(0, _c(P), _R(P), _R(P), 2.0)], 0x20DE: lambda P: _poly(P, [(-0.94, -0.94), (0.94, -0.94), (0.94, 0.94), (-0.94, 0.94)]), 0x20DF: lambda P: _poly(P, [(0, -1.25), (1.25, 0), (0, 1.25), (-1.25, 0)]),
    0x20E0: lambda P: [ring(0, _c(P), _R(P), _R(P), 2.0), S(-_R(P) * 0.70, _c(P) + _R(P) * 0.70).L(_R(P) * 0.70, _c(P) - _R(P) * 0.70)],
    0x20E2: lambda P: _poly(P, [(-1.1, -0.70), (1.1, -0.70), (1.1, 0.94), (-1.1, 0.94)]) + [S(-_R(P) * 1.1, _c(P) - _R(P) * 0.70 - _g(P) * 1.1).L(_R(P) * 1.1, _c(P) - _R(P) * 0.70 - _g(P) * 1.1)],
    0x20E3: lambda P: [_soft_square(0, _c(P), _R(P) * 0.92 + d, P.nw * 0.14 + d) for d in (0, _g(P))],
    0x20E4: lambda P: _poly(P, [(0, 1.62), (1.42, -0.80), (-1.42, -0.80)]), 0x20E5: lambda P: [S(-P.nw * 0.34, _c(P) + P.xh * 0.62).L(P.nw * 0.34, _c(P) - P.xh * 0.62)],
    0x20E6: lambda P: [S(s * _g(P) * 0.6, _c(P) - P.cap * 0.60).L(s * _g(P) * 0.6, _c(P) + P.cap * 0.60) for s in (1, -1)],
    0x20E7: lambda P: [S(-P.nw * 0.90, P.asc * 1.02).L(P.nw * 0.66, P.asc * 1.02).L(P.nw * 0.66, P.w)],
    0x20EA: lambda P: [S(P.nw * 0.70, _c(P)).L(-P.nw * 0.70, _c(P)), S(-P.nw * 0.46, _c(P) + P.nw * 0.24).L(-P.nw * 0.70, _c(P)).L(-P.nw * 0.46, _c(P) - P.nw * 0.24)],
    0x20EB: lambda P: [S(d * _g(P) * 0.62 - P.nw * 0.28, _c(P) - P.xh * 0.62).L(d * _g(P) * 0.62 + P.nw * 0.28, _c(P) + P.xh * 0.62) for d in (1, -1)],
    0xA670: lambda P: mm._round_of(P, 8, lambda x, y, a: tiny_x(P, x, y - P.nw * 0.10)),
    0xA671: lambda P: [S(-P.nw * 0.40, _c(P) + s * P.nw * 0.90).L(-P.nw * 0.40, _c(P) + s * P.nw * 1.06).L(P.nw * 0.40, _c(P) + s * P.nw * 1.06).L(P.nw * 0.40, _c(P) + s * P.nw * 0.90) for s in (1, -1)]
                    + [S(s * P.nw * 0.90, _c(P) - P.nw * 0.40).L(s * P.nw * 1.06, _c(P) - P.nw * 0.40).L(s * P.nw * 1.06, _c(P) + P.nw * 0.40).L(s * P.nw * 0.90, _c(P) + P.nw * 0.40) for s in (1, -1)],
    0xA672: lambda P: [S(d * _g(P), _c(P) + s * P.nw * 0.88).L(d * _g(P), _c(P) + s * P.nw * 1.10) for s in (1, -1) for d in (-1, 0, 1)] + [S(s * P.nw * 0.88, _c(P) + d * _g(P)).L(s * P.nw * 1.10, _c(P) + d * _g(P)) for s in (1, -1) for d in (-1, 0, 1)],
}.items():
    mark(_uv, "over", _fn)

# Tiny shapes with parts close together keep nearly Regular's stroke in bold, or they turn into blobs.
for _uv in [0x1AB0, *range(0x1AB2, 0x1AB4), *range(0x1AB5, 0x1ABB), 0x1AC5, *range(0x1AC7, 0x1ACC), *range(0x1DC0, 0x1DCD), 0x1DCF, 0x1DD0, 0x1DD1, 0x1DD3, 0x1DF5, 0x1DF6, 0x1DF7, 0x1DFB, 0x1DFD, 0x1DFE, 0x1DFF,
            0x20D0, 0x20D1, 0x20D4, 0x20D5, 0x20D6, 0x20D7, 0x20D8, 0x20D9, 0x20DA, 0x20E1, 0x20EA, *range(0x20EC, 0x20F1), 0xA66F, 0xA67C, 0xA67E, 0xA788, 0xA71B, 0xA71C, 0xA720, 0xA721, 0xA717, 0xA718,
            *range(0xA700, 0xA708), 0x1C80]:
    extras.SYM_CAP[name_of(_uv)] = 78
    extras.SYM_RATE[name_of(_uv)] = 0.12
