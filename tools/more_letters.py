"""The rest of Latin Extended-B, the phonetic alphabet (IPA), archaic Greek, Coptic, historic and minority Cyrillic,
modifier letters, raised and lowered letters and Roman numerals (Unicode coverage, batch 1, December 2026).

Letters are built from the shapes Arbux already has wherever the alphabet does the same: turned and reversed letters,
small capitals, hooks and tails. Only shapes with no relative in the font are drawn from scratch.

Imported at the end of extras.py's chain in glyphs.py; registers into glyphs.G.
"""
import copy
import math
import accents
import extras
import scripts
from accents import name_of, _bounds, _shift, _gap, _hook_top, mk_tilde
from glyphs import G, S, Dot, m, cm, ring, mirror_x, rotate180, arch, foot_tail, grow, pr, clear, cap_bowl
from scripts import small, arc
from skeleton import _se
from symbols import xform

NEW = set()          # every glyph added by the Unicode coverage batches (Arbux Micro leaves them out)
XZONE = set()        # letters spaced by their x-height zone, like a-z
SHARE = {}           # code point -> glyph it shares (same character, encoded twice)


def add(uv, ls, rs, fn, x=False):
    """Register a letter. fn(P) returns strokes; x: spaced like a lowercase letter without an ascender."""
    n = name_of(uv)
    if n in G:
        raise KeyError(f"{uv:04X} is already in the font")
    G[n] = (uv, lambda P, fn=fn: (fn(P), ls, rs))
    accents.SPECIAL.add(n)
    NEW.add(n)
    if x:
        XZONE.add(n)
    return n


def low(uv, ls, rs, fn):
    return add(uv, ls, rs, fn, x=True)


def like(uv, src):
    """The same shape as an existing letter (spacing and kerning too)."""
    src = src if isinstance(src, str) else name_of(src)
    scripts.alias(uv, src)
    NEW.add(name_of(uv))


def pair(cap, ls, rs, fn, lower=None):
    """A capital and its small letter, drawn as the same design at x-height (Cyrillic, Coptic)."""
    add(cap, ls, rs, fn)
    low(lower or cap + 1, ls, rs, lambda P: fn(small(P)))


def B(name, P):
    return G[name if isinstance(name, str) else name_of(name)][1](over(P, part=True) if name == "Q" else P)[0]      # Q as a part: its leg is not set for Mono's cell


def over(P, **kw):
    p2 = copy.copy(P); p2.__dict__.update(kw)
    return p2


def x1(st):
    return _bounds(st)[2]


def turn(st, h):
    """Turned 180 degrees inside its own height."""
    a, _, b, _ = _bounds(st)
    return rotate180(st, (a + b) / 2, h / 2)


def rev(st):
    a, _, b, _ = _bounds(st)
    return mirror_x(st, (a + b) / 2)


def flip(st, h):
    return rev(turn(st, h))


def turned(name):
    return lambda P: turn(B(name, P), P.xh)


def turned_cap(name):
    return lambda P: turn(B(name, P), P.cap)


def reversed_(name):
    return lambda P: rev(B(name, P))


def sc(name):
    """Small capital."""
    return lambda P: B(name, small(P, P.nw * 1.02))


def bar(st, x0, xe, y):
    return st + [S(x0, y).L(xe, y)]


def struck(P, x0, y0, x1, y1, share=0.5):
    """The line struck through a letter. In bold it takes only part of the added weight, as the bar of ħ and đ does: the letter
    itself keeps its full stroke and is as dark as its neighbours, and the gaps beside the line stay open."""
    return accents._light(P, [S(x0, y0).L(x1, y1)], share)


def slash(st, P, h, ext=0.10, flat=0.0):
    a, _, b, _ = _bounds(st)
    c = (a + b) / 2; w = max((b - a) * 0.42, P.nw * 0.30) + grow(P, flat)
    return st + struck(P, c - w, -h * ext, c + w, h * (1 + ext), 0.8)


# ---------------------------------------------------------------- hooks, tails and curls
def retro(P, x, y=None):
    """Retroflex tail: the stem runs below the line and curls right."""
    d = P.desc * 0.72 + P.w; r = P.nw * 0.26
    return S(x, P.w * 1.5 if y is None else y).L(x, d + r * 0.9).C(x, d + r * 0.2, x + r * 0.35, d, x + r, d)


def lefthook(P, x, y=None):
    """The same tail curling left."""
    d = P.desc * 0.72 + P.w; r = P.nw * 0.26
    return S(x, P.w * 1.5 if y is None else y).L(x, d + r * 0.9).C(x, d + r * 0.2, x - r * 0.35, d, x - r, d)


def palatal(P, x):
    """Palatal hook: a short tail curling left, close to the line."""
    d = P.desc * 0.45; r = P.nw * 0.20
    return S(x, P.w * 1.5).L(x, d + r).C(x, d + r * 0.2, x - r * 0.4, d, x - r, d)


def curl(P, x, y):
    """Alveolo-palatal curl: the stroke's end loops back over itself, starting at (x, y) and going right."""
    r = P.nw * 0.28 + grow(P, 0.35)
    return S(x, y).C(x + r * 1.0, y - r * 0.1, x + r * 1.9, y + r * 0.6, x + r * 1.9, y + r * 1.3) \
        .C(x + r * 1.9, y + r * 2.0, x + r * 0.8, y + r * 2.0, x + r * 0.8, y + r * 1.2) \
        .C(x + r * 0.8, y + r * 0.5, x + r * 1.5, y - r * 0.4, x + r * 2.2, y - r * 0.7)


def top_hook(P, x, y):
    """Implosive hook: grows out of an ascender's top and curls right."""
    return _hook_top(P, x, y)


def cap_hook(P):
    """Hook on the top left of a capital's stem (as in the B with hook)."""
    return S(0, cm(P)["C"]).L(-P.capw * 0.22, cm(P)["C"] - P.cap * 0.10)


def looped(P, w, top, bot, f=0.24):
    """Latin gamma: two arms that cross and close in a small loop below. Bold: a wider and taller loop, or it fills in."""
    b = grow(P) / 62; w = w + 24 * b
    yb = bot + (top - bot) * (f + 0.06 * b); xa = w * (0.60 + 0.05 * b)
    dx, dy = xa, yb - top; l = math.hypot(dx, dy); h = (yb - bot) * 1.30
    c = (xa + dx / l * h, yb + dy / l * h)
    return [S(0, top).L(xa, yb).C(c[0], c[1], w - c[0], c[1], w - xa, yb).L(w, top)]


def ezh(P, w, top, bot, mid):
    """Ʒ: flat top, diagonal, round bowl."""
    ry = (mid - bot) / 2 + P.ov / 2
    return [S(0, top).L(w * 0.92, top).L(w * 0.34, mid).L(w * 0.42, mid).arc(w * 0.42, mid - ry, w * 0.54, ry, 90, -146, P.n)]


def e_rev_bar(st, P, y):
    return bar(st, _bounds(st)[0] - P.nw * 0.12, _bounds(st)[2] + P.nw * 0.12, y)


def esh(P):
    """ʃ: the hook of f at the top and that of j below the line, on one stem."""
    k = m(P); x = r = P.nw * 0.30; top, foot = k["A"] + P.ov - r, k["D"] - P.ov + r
    s = S(*_se(x + r, top, r, r, math.radians(48), 2.0)).arc(x + r, top, r, r, 48, 180, 2.0, join=False).L(x, foot)
    return s.arc(x - r, foot, r, r, 0, -150, 2.0, join=False)


def glottal(P, top=None):
    """ʔ: a question mark's bowl standing on a stem."""
    top = top or P.asc; w = P.nw * 0.84; r = top * 0.235
    cy = top - P.w - r + P.ov
    return [arc(w / 2, cy, w / 2, r, 158, -90, P.n).L(w * 0.44, cy - r).L(w * 0.44, P.w)]


def glottal_joined(P, top=None):
    """As above, but drawn as one line: bowl, neck and stem."""
    top = top or P.asc; w = P.nw * 0.84; r = top * 0.21
    cy = top - P.w - r + P.ov; xs = w * 0.46
    return [arc(w / 2, cy, w / 2, r, 158, -50, P.n).C(w * 0.62, cy - r * 1.05, xs, cy - r * 1.3, xs, cy - r * 1.9).L(xs, P.w)]


def digraph(a, b, gap=0.0, h=None):
    """Two letters sharing a stem or standing close together. gap in n-widths between centre lines."""
    def fn(P):
        sa = B(a, P) if isinstance(a, (str, int)) else a(P)
        sb = B(b, P) if isinstance(b, (str, int)) else b(P)
        return sa + _shift(sb, x1(sa) - _bounds(sb)[0] + P.nw * gap)
    return fn


def side_by_side(names, air=1.15):
    """Letters set close, as in Roman numerals and DŽ."""
    def fn(P):
        out = []
        for n in names:
            st = B(n, P)
            if out:
                st = _shift(st, x1(out) - _bounds(st)[0] + P.W + P.sb * air)
            out += st
        return out
    return fn


# ================================================================ Latin Extended-B
like(0x182, 0x411)                                                                              # Ƃ
add(0x183, "S", "R", lambda P: B("b", P) + [S(0, m(P)["A"]).L(P.nw * 0.72, m(P)["A"])])          # ƃ
for _uv, _f in [(0x184, lambda P: P), (0x185, lambda P: small(P))]:                             # Ƅ ƅ
    add(_uv, "O", "R", lambda P, f=_f: scripts.Soft(f(P)) + [S(0, f(P).cap - P.w).L(-f(P).capw * 0.20, f(P).cap - P.w - f(P).cap * 0.10)], x=_uv == 0x185)
add(0x186, "O", "R", reversed_("C"))
low(0x254, "O", "R", reversed_("c"))
like(0x189, "Eth")
add(0x18A, "O", "R", lambda P: B("D", P) + [cap_hook(P)])
add(0x18B, "R", "S", reversed_(name_of(0x411)))
add(0x18C, "R", "S", lambda P: B("d", P) + [S(x1(B("d", P)), m(P)["A"]).L(x1(B("d", P)) - P.nw * 0.72, m(P)["A"])])
low(0x18D, "R", "R", turned(0x3B4))
add(0x18E, "O", "S", reversed_("E"))
low(0x1DD, "O", "R", turned("e"))
_tall_eps = lambda P: over(P, xh=P.cap, nw=P.capw * 0.95)
add(0x190, "R", "O", lambda P: B(0x3B5, _tall_eps(P)))
add(0x194, "D", "D", lambda P: looped(P, P.capw * 1.0, cm(P)["C"], cm(P)["B"]))
low(0x263, "D", "D", lambda P: looped(P, P.nw * 1.0, m(P)["X"], m(P)["D"]))
low(0x264, "D", "D", lambda P: looped(P, P.nw * 1.05, m(P)["X"], m(P)["B"], 0.34))
like(0x25B, 0x3B5)
add(0x195, "S", "S", lambda P: B("h", P) + [S(P.nw, P.xh * 0.34).C(P.nw, P.w, P.nw * 1.2, P.w - P.ov, P.nw * 1.40, P.w - P.ov)
                                             .C(P.nw * 1.72, P.w - P.ov, P.nw * 1.84, P.xh * 0.40, P.nw * 1.84, m(P)["X"])])
add(0x1F6, "S", "S", lambda P: (lambda w: B("H", P) + [S(w, P.cap * 0.40).C(w, P.w, w * 1.2, P.w - P.ov, w * 1.36, P.w - P.ov)
                                                       .C(w * 1.66, P.w - P.ov, w * 1.76, P.cap * 0.30, w * 1.76, P.cap * 0.56)])(P.capw * 0.98))
add(0x196, "S", "O", lambda P: [foot_tail(S(0, cm(P)["C"]), 0, None, P.nw * 0.30, P)])
like(0x269, 0x3B9)
add(0x197, "S", "S", lambda P: e_rev_bar(B("I", P), over(P, nw=P.nw * 0.2), P.cap / 2))
low(0x268, "S", "S", lambda P: B("i", P) + [S(-P.nw * 0.26, P.xh * 0.46).L(P.nw * 0.26, P.xh * 0.46)])
add(0x198, "S", "D", lambda P: B("K", P) + [S(P.capw * 0.95, cm(P)["C"]).C(P.capw * 1.02, cm(P)["C"] + P.cap * 0.07, P.capw * 1.12, cm(P)["C"] + P.cap * 0.07, P.capw * 1.18, cm(P)["C"])])
add(0x199, "S", "D", lambda P: B("k", P) + [top_hook(P, 0, m(P)["A"] - P.w * 0.5)])
add(0x19A, "O", "O", lambda P: B("l", P) + [S(-P.nw * 0.24, P.asc * 0.46).L(P.nw * 0.24, P.asc * 0.46)])
add(0x19B, "D", "D", lambda P: B(0x3BB, P) + [S(P.nw * 0.16, P.asc * 0.62).L(P.nw * 0.74, P.asc * 0.86)])
_cap_m = lambda P: over(P, xh=P.cap, nw=P.capw * 0.80)
add(0x19C, "S", "S", lambda P: turn(B("m", _cap_m(P)), P.cap))
low(0x26F, "S", "S", turned("m"))
add(0x19D, "O", "S", lambda P: B("N", P) + [lefthook(P, 0)])
add(0x1A2, "R", "S", lambda P: (lambda rx: [ring(rx, P.cap / 2, rx, cm(P)["ry"], P.n), S(rx * 2.62, cm(P)["C"]).L(rx * 2.62, P.desc * 0.55),
                                             S(rx, cm(P)["C"] + P.ov).L(rx * 2.62, cm(P)["C"] + P.ov * 0)])(P.capw * 0.48))
low(0x1A3, "R", "S", lambda P: (lambda rx: [ring(rx, P.xh / 2, rx, m(P)["ry"], P.n), S(rx * 2.62, m(P)["X"]).L(rx * 2.62, m(P)["D"]),
                                             S(rx, m(P)["X"] + P.ov).L(rx * 2.62, m(P)["X"])])(P.nw * 0.46))
add(0x1A6, "S", "D", lambda P: B("R", over(P, cap=P.cap)) + [S(P.capw * 0.94, P.w).L(P.capw * 1.08, P.desc * 0.35)])
add(0x1A7, "O", "O", reversed_("S"))
low(0x1A8, "O", "O", reversed_("s"))
like(0x1A9, 0x3A3)
add(0x1AA, "O", "O", lambda P: rev([esh(P)]) + [S(P.nw * 0.60, P.asc * 0.72).C(P.nw * 0.45, P.asc * 0.72, P.nw * 0.30, P.asc * 0.76, P.nw * 0.30, P.asc * 0.70)])
low(0x1AB, "O", "D", lambda P: B("t", P) + [S(P.nw * 0.50, P.w - P.ov).C(P.nw * 0.62, P.w * 0.6, P.nw * 0.62, P.desc * 0.50, P.nw * 0.36, P.desc * 0.55)])
add(0x1AC, "O", "O", lambda P: (lambda tw: [S(tw * 0.08, P.cap * 0.76).C(0, P.cap * 0.90, tw * 0.02, cm(P)["C"], tw * 0.20, cm(P)["C"]).L(tw, cm(P)["C"]),
                                             S(tw * 0.58, cm(P)["C"]).L(tw * 0.58, P.w)])(P.capw * 1.0))
add(0x1AD, "O", "D", lambda P: (lambda x0, st: [foot_tail(S(x0, P.asc - P.w - P.nw * 0.18), x0, None, P.nw * 0.28, P), st[1],
                                                _hook_top(P, x0, P.asc - P.w - P.nw * 0.18)])(P.nw * 0.22, B("t", P)))
add(0x1AE, "O", "O", lambda P: B("T", P) + [retro(P, P.capw * 0.49)])
low(0x288, "O", "D", lambda P: (lambda x0, st: [S(x0, P.xh * 1.20 - P.w).L(x0, P.w * 2), st[1], retro(P, x0, P.w * 3)])(P.nw * 0.22, B("t", P)))


def _upsilon_cap(P, w, top, bot):
    """Ʊ: a horseshoe standing on its curve, with feet turned out at the top."""
    r = w * 0.44; ry = (top - bot) * 0.44
    return [S(0, top).L(w * 0.24, top).C(w * 0.02, top - (top - bot) * 0.22, w / 2 - r, bot + ry * 1.5, w / 2 - r, bot + ry)
            .arc(w / 2, bot + ry - P.ov, r, ry, 180, 360, P.n).C(w / 2 + r, bot + ry * 1.5, w * 0.98, top - (top - bot) * 0.22, w * 0.76, top).L(w, top)]


add(0x1B1, "R", "R", lambda P: _upsilon_cap(P, P.capw * 1.18, cm(P)["C"], cm(P)["B"]))
low(0x28A, "R", "R", lambda P: _upsilon_cap(P, P.nw * 1.14, m(P)["X"], m(P)["B"]))


def _vhook(P, w, top, bot):
    r = w / 2
    return [S(0, top).L(0, bot + (top - bot) * 0.45).arc(r, bot + (top - bot) * 0.45, r, (top - bot) * 0.45 + P.ov, 180, 360, P.n)
            .C(w, top - (top - bot) * 0.22, w * 0.98, top, w * 0.70, top)]


add(0x1B2, "S", "R", lambda P: _vhook(P, P.capw * 0.98, cm(P)["C"], cm(P)["B"]))
low(0x28B, "S", "R", lambda P: _vhook(P, P.nw * 0.98, m(P)["X"], m(P)["B"]))
add(0x1B3, "D", "O", lambda P: B("Y", P) + [S(P.capw * 1.04, cm(P)["C"]).C(P.capw * 1.10, cm(P)["C"] + P.cap * 0.07, P.capw * 1.20, cm(P)["C"] + P.cap * 0.07, P.capw * 1.27, cm(P)["C"])])
low(0x1B4, "D", "O", lambda P: B("y", P) + [S(P.nw * 1.06, m(P)["X"]).C(P.nw * 1.12, m(P)["X"] + P.xh * 0.09, P.nw * 1.24, m(P)["X"] + P.xh * 0.09, P.nw * 1.32, m(P)["X"])])
add(0x1B5, "D", "D", lambda P: B("Z", P) + [S(P.capw * 0.20, P.cap / 2).L(P.capw * 0.72, P.cap / 2)])
low(0x1B6, "D", "D", lambda P: B("z", P) + [S(P.nw * 0.16, P.xh / 2).L(P.nw * 0.74, P.xh / 2)])
_Ezh = lambda P: ezh(P, P.capw * 0.92, cm(P)["C"], cm(P)["B"], P.cap * 0.56)
_ezh = lambda P: ezh(P, P.nw * 0.92, m(P)["X"], m(P)["D"], P.xh * 0.46)
add(0x1B7, "O", "R", _Ezh)
low(0x292, "O", "R", _ezh)
add(0x1B8, "R", "O", lambda P: rev(_Ezh(P)))
low(0x1B9, "R", "O", lambda P: rev(_ezh(P)))
low(0x1BA, "O", "O", lambda P: ezh(P, P.nw * 0.92, m(P)["X"], P.desc * 0.35, P.xh * 0.50) + [
    S(P.nw * 0.10, P.desc * 0.35 + P.xh * 0.13).C(P.nw * 0.0, P.desc * 0.8, P.nw * 0.4, P.desc * 0.95, P.nw * 0.92, P.desc * 0.72)])
add(0x1BB, "O", "O", lambda P: B("two", P) + [S(P.nw * 0.10, P.cap * 0.38).L(P.nw * 0.98, P.cap * 0.38)])
add(0x1BC, "O", "R", lambda P: B("five", over(P, nw=P.capw * 0.88)))
low(0x1BD, "O", "R", lambda P: B("five", over(P, cap=P.xh, nw=P.nw * 0.88)))
add(0x1BE, "O", "O", lambda P: turn(glottal(P, P.xh), P.xh) + [S(0, P.xh * 0.74).L(P.nw * 0.72, P.xh * 0.74)])


def _wynn(P, top, bot, w):
    return [S(0, top).L(0, bot), cap_bowl(P, w * 0.40, top, top - (top - bot) * 0.55, w * 0.50).L(0, bot + (top - bot) * 0.24)]


low(0x1BF, "S", "R", lambda P: _wynn(P, m(P)["X"], m(P)["D"], P.nw * 0.92))
add(0x1F7, "S", "R", lambda P: _wynn(P, cm(P)["C"], cm(P)["B"], P.capw * 0.92))
_click = lambda P: [S(0, m(P)["A"]).L(0, P.desc * 0.55)]
add(0x1C0, "S", "S", _click)
add(0x1C1, "S", "S", lambda P: _click(P) + _shift(_click(P), P.W + P.nw * 0.26))
add(0x1C2, "O", "O", lambda P: _click(P) + [S(-P.nw * 0.34, y).L(P.nw * 0.34, y) for y in (P.xh * 0.36, P.xh * 0.36 + max(P.xh * 0.24, P.W + clear(P)))])
like(0x1C3, "exclam")
for _uv, _a, _b in [(0x1C4, "D", 0x17D), (0x1C5, "D", 0x17E), (0x1C6, "d", 0x17E), (0x1C7, "L", "J"), (0x1C8, "L", "j"), (0x1C9, "l", "j"),
                    (0x1CA, "N", "J"), (0x1CB, "N", "j"), (0x1CC, "n", "j"), (0x1F1, "D", "Z"), (0x1F2, "D", "z"), (0x1F3, "d", "z")]:
    add(_uv, "R" if _a == "d" else "S", "S", side_by_side([_a, _b]))
add(0x1E4, "R", "S", lambda P: B("G", P) + struck(P, P.capw * 0.80, P.cap * 0.24, P.capw * 1.42, P.cap * 0.24))
low(0x1E5, "R", "S", lambda P: B("g", P) + struck(P, P.nw * 0.62, P.desc * 0.34, P.nw * 1.34, P.desc * 0.34))


def _yogh(P, w, top, bot):
    mid = bot + (top - bot) * 0.52
    ry = (mid - bot) / 2 + P.ov / 2
    return [S(w * 0.06, top).L(w * 0.86, top).L(w * 0.30, mid + (top - bot) * 0.06)
            .C(w * 0.75, mid + (top - bot) * 0.10, w * 0.98, mid - ry * 0.45, w * 0.98, mid - ry)
            .C(w * 0.98, bot + ry * 0.35, w * 0.74, bot, w * 0.38, bot - P.ov * 0.5)]


add(0x21C, "O", "R", lambda P: _yogh(P, P.capw * 0.92, cm(P)["C"], cm(P)["B"]))
low(0x21D, "O", "R", lambda P: _yogh(P, P.nw * 0.92, m(P)["X"], m(P)["D"]))
add(0x221, "R", "O", lambda P: (lambda st: st + [curl(P, x1(st), P.w)])(B("d", P)))
add(0x234, "S", "O", lambda P: [S(0, m(P)["A"]).L(0, P.w), curl(P, 0, P.w)])
low(0x235, "S", "O", lambda P: (lambda st: st + [curl(P, x1(st), P.w)])(B("n", P)))
low(0x236, "O", "O", lambda P: [S(P.nw * 0.22, P.xh * 1.20 - P.w).L(P.nw * 0.22, P.w), B("t", P)[1], curl(P, P.nw * 0.22, P.w)])


def _ou(P, w, h):
    """Ȣ: an o whose top opens into two arms (o with u on it)."""
    ry = h * 0.30; cy = ry + P.w - P.ov
    return [ring(w / 2, cy, w / 2, ry, P.n), S(w * 0.10, h - P.w).C(w * 0.10, h * 0.74, w * 0.36, cy + ry + P.w * 0.3, w / 2, cy + ry)
            .C(w * 0.64, cy + ry + P.w * 0.3, w * 0.90, h * 0.74, w * 0.90, h - P.w)]


add(0x222, "R", "R", lambda P: _ou(P, P.capw * 0.98, P.cap))
add(0x223, "R", "R", lambda P: _ou(P, P.nw * 0.98, P.asc))
_zhook = lambda P, w: S(w, P.w).C(w * 1.16, P.w, w * 1.10, P.desc * 0.55, w * 0.80, P.desc * 0.60)
add(0x224, "D", "D", lambda P: B("Z", P) + [_zhook(P, P.capw * 0.92)])
low(0x225, "D", "D", lambda P: B("z", P) + [_zhook(P, P.nw * 0.90)])
add(0x238, "R", "R", lambda P: (lambda d: d + _shift(B("b", P)[1:], x1(d)))(B("d", P)))
low(0x239, "R", "R", lambda P: (lambda q: q + _shift(B("p", P)[1:], x1(q)))(B("q", P)))
add(0x23A, "D", "D", lambda P: slash(B("A", P), P, P.cap, flat=0.9))
add(0x23B, "R", "O", lambda P: slash(B("C", P), P, P.cap))
low(0x23C, "R", "O", lambda P: slash(B("c", P), P, P.xh))
add(0x23D, "O", "O", lambda P: B("L", P) + [S(-P.capw * 0.20, P.cap * 0.42).L(P.capw * 0.32, P.cap * 0.42)])
add(0x23E, "O", "O", lambda P: slash(B("T", P), P, P.cap, 0.06))
_swash = lambda P, x: S(x, P.w).C(x + P.nw * 0.05, P.desc * 0.3, x + P.nw * 0.2, P.desc * 0.62, x + P.nw * 0.55, P.desc * 0.62)
low(0x23F, "O", "O", lambda P: (lambda w: [B("s", P)[0], S(w * 0.42, P.w - P.ov).C(w * 0.30, P.desc * 0.25, w * 0.55, P.desc * 0.60, w * 1.05, P.desc * 0.55)])(P.nw * 0.86))
low(0x240, "D", "O", lambda P: [S(0, m(P)["X"]).L(P.nw * 0.90, m(P)["X"]).L(0, P.w).C(P.nw * 0.40, P.w * 1.2, P.nw * 0.30, P.desc * 0.62, P.nw * 1.0, P.desc * 0.55)])
add(0x241, "O", "O", lambda P: glottal_joined(over(P, nw=P.capw * 0.92), P.cap))
low(0x242, "O", "O", lambda P: glottal_joined(P, P.xh))
add(0x244, "O", "O", lambda P: B("U", P) + [S(-P.capw * 0.16, P.cap * 0.46).L(P.capw * 1.14, P.cap * 0.46)])
low(0x289, "O", "O", lambda P: B("u", P) + [S(-P.nw * 0.20, P.xh * 0.48).L(P.nw * 1.20, P.xh * 0.48)])
add(0x245, "D", "D", turned_cap("V"))
low(0x28C, "D", "D", turned("v"))
add(0x246, "S", "O", lambda P: slash(B("E", P), P, P.cap))
low(0x247, "R", "O", lambda P: slash(B("e", P), P, P.xh))
add(0x248, "O", "S", lambda P: B("J", P) + [S(P.capw * 0.26, P.cap * 0.52).L(P.capw * 0.80, P.cap * 0.52)])
low(0x249, "O", "S", lambda P: B("j", P) + [S(-P.nw * 0.26, P.xh * 0.46).L(P.nw * 0.26, P.xh * 0.46)])
add(0x24C, "S", "D", lambda P: B("R", P) + struck(P, -P.capw * 0.20, P.cap * 0.26, P.capw * 0.56, P.cap * 0.26))
low(0x24D, "O", "O", lambda P: B("r", P) + [S(-P.nw * 0.22, P.xh * 0.40).L(P.nw * 0.40, P.xh * 0.40)])
add(0x24E, "D", "D", lambda P: B("Y", P) + [S(P.capw * 0.22, P.cap * 0.26).L(P.capw * 0.82, P.cap * 0.26)])
low(0x24F, "D", "D", lambda P: B("y", P) + [S(P.nw * 0.02, P.desc * 0.22).L(P.nw * 0.94, P.desc * 0.22)])

# ================================================================ IPA
_alpha = lambda P: B("a", over(P, a_form="single"))
_dbl_a = lambda P: B("a", over(P, a_form="double"))        # the turned a is always the two-storey one, also in italic
low(0x250, "S", "O", lambda P: turn(_dbl_a(P), P.xh))
low(0x251, "R", "S", _alpha)
low(0x252, "S", "R", lambda P: turn(_alpha(P), P.xh))


def _c_curl(P):
    k = m(P); rx = P.nw * 0.50
    s = arc(rx, k["cy"], rx, k["ry"], 48, 292, P.n)
    x, y = s.cur
    r = P.nw * 0.27 + grow(P, 0.3)
    return [s, S(x, y).C(x + r * 1.2, y + r * 0.35, x + r * 1.6, y + r * 1.0, x + r * 1.3, y + r * 1.5)
            .C(x + r * 1.0, y + r * 1.9, x + r * 0.35, y + r * 1.6, x + r * 0.55, y + r * 0.9).C(x + r * 0.7, y + r * 0.3, x + r * 1.4, y - r * 0.2, x + r * 2.0, y - r * 0.35)]


low(0x255, "R", "O", _c_curl)
add(0x256, "R", "O", lambda P: (lambda st: st + [retro(P, x1(st))])(B("d", P)))
add(0x257, "R", "O", lambda P: (lambda st: st + [_hook_top(P, x1(st), m(P)["A"] - P.w * 0.5)])(B("d", P)))
low(0x258, "O", "R", reversed_("e"))
_rhotic = lambda P, x, y: S(x, y).L(x + P.nw * 0.16, y + P.xh * 0.10).C(x + P.nw * 0.24, y + P.xh * 0.15, x + P.nw * 0.36, y + P.xh * 0.12, x + P.nw * 0.36, y + P.xh * 0.26)
low(0x25A, "O", "O", lambda P: (lambda st: st + [_rhotic(P, x1(st), P.xh * 0.52)])(B(0x259, P)))
low(0x25C, "O", "R", reversed_(name_of(0x3B5)))
low(0x25D, "O", "O", lambda P: (lambda st: st + [_rhotic(P, x1(st) - P.nw * 0.05, P.xh * 0.50)])(rev(B(0x3B5, P))))


def _closed_eps(P):
    """ɞ / ʚ: an open e closed into one outline with a waist on one side."""
    w = P.nw * 0.96; k = m(P); ym = P.xh * 0.53
    return [S(w * 0.40, k["X"] + P.ov).C(w * 0.80, k["X"] + P.ov, w * 0.96, ym + P.xh * 0.18, w * 0.62, ym)
            .C(w * 1.10, ym - P.xh * 0.06, w * 1.02, k["B"] - P.ov, w * 0.44, k["B"] - P.ov)
            .C(w * 0.10, k["B"] - P.ov, 0, P.xh * 0.28, 0, P.xh * 0.50).C(0, P.xh * 0.74, w * 0.12, k["X"] + P.ov, w * 0.40, k["X"] + P.ov)]


low(0x25E, "R", "R", _closed_eps)
low(0x29A, "R", "R", lambda P: rev(_closed_eps(P)))
_jbar = lambda P: [S(-P.nw * 0.26, P.xh * 0.40).L(P.nw * 0.26, P.xh * 0.40)]
_jless = lambda P: [s for s in B("j", P) if not isinstance(s, Dot)]
low(0x25F, "O", "O", lambda P: _jless(P) + _jbar(P))
low(0x284, "O", "O", lambda P: [s for s in _jless(P)] + _jbar(P) + [_hook_top(P, 0, m(P)["X"])])
like(0x261, "g")
low(0x262, "R", "S", sc("G"))
low(0x29B, "R", "S", lambda P: (lambda p2: B(0x193, p2))(small(P, P.nw * 1.02)))
low(0x265, "S", "S", lambda P: turn(B("h", P), P.xh))
add(0x266, "S", "S", lambda P: B("h", over(P, asc=P.asc - P.nw * 0.10)) + [_hook_top(P, 0, P.asc - P.nw * 0.10 - P.w)])
add(0x267, "S", "S", lambda P: B(0x266, P) + [lefthook(P, P.nw)])
low(0x26A, "S", "S", lambda P: [S(0, P.w).L(0, m(P)["X"]), S(-P.nw * 0.24, P.w).L(P.nw * 0.24, P.w), S(-P.nw * 0.24, m(P)["X"]).L(P.nw * 0.24, m(P)["X"])])
_plain_l = lambda P: [S(0, m(P)["A"]).L(0, P.w)]
add(0x26B, "O", "O", lambda P: _plain_l(P) + _shift(mk_tilde(P, 0, 0, 1.15), 0, P.asc * 0.44))


def _belt(P):
    """The loop through ɬ and Ɬ. Bold: larger, and with half of the added weight."""
    b = grow(P) / 62; x = -P.nw * (0.42 + 0.14 * b); a = P.asc
    return accents._light(P, [S(P.nw * 0.36, a * 0.50).C(P.nw * 0.10, a * (0.44 - 0.03 * b), x, a * (0.44 - 0.05 * b), x, a * 0.57)
                              .C(x, a * (0.68 + 0.052 * b), -P.nw * 0.12, a * (0.66 + 0.052 * b), 0, a * (0.52 + 0.03 * b))])


add(0x26C, "O", "O", lambda P: _plain_l(P) + _belt(P))
add(0x26D, "S", "O", lambda P: [S(0, m(P)["A"]).L(0, P.w * 2), retro(P, 0, P.w * 3)])
add(0x26E, "S", "R", lambda P: _plain_l(P) + _shift(_ezh(P), P.nw * 0.02 + P.w))
low(0x270, "S", "S", lambda P: (lambda st: st + [S(x1(st), P.w * 2).L(x1(st), m(P)["D"])])(turn(B("m", P), P.xh)))
low(0x271, "S", "O", lambda P: (lambda st: st + [lefthook(P, x1(st))])(B("m", P)))
low(0x272, "O", "S", lambda P: B("n", P) + [lefthook(P, 0)])
low(0x273, "S", "O", lambda P: B("n", P) + [retro(P, P.nw)])
low(0x274, "S", "S", sc("N"))
low(0x276, "R", "O", sc("OE"))


def heart_o(P, h, w):
    """An omega turned over and closed: round below, two arches above, a short stem between them."""
    t = h - P.w + P.ov; y = h * 0.60
    return [S(w / 2, h * 0.42).L(w / 2, y).C(w / 2, t, 0, t, 0, h * 0.46).C(0, h * 0.18, w * 0.18, P.w - P.ov, w / 2, P.w - P.ov).C(w * 0.82, P.w - P.ov, w, h * 0.18, w, h * 0.46).C(w, t, w / 2, t, w / 2, y)]


low(0x277, "R", "R", lambda P: turn(heart_o(P, P.xh, P.nw * 1.30), P.xh))
add(0x278, "R", "R", lambda P: [ring(P.nw * 0.56, P.xh / 2, P.nw * 0.56, m(P)["ry"], P.n), S(P.nw * 0.56, m(P)["A"]).L(P.nw * 0.56, m(P)["D"]),
                                                          S(P.nw * 0.34, m(P)["A"]).L(P.nw * 0.78, m(P)["A"]), S(P.nw * 0.34, m(P)["D"]).L(P.nw * 0.78, m(P)["D"])])
low(0x279, "O", "S", turned("r"))
add(0x27A, "O", "S", lambda P: (lambda st: st + [S(x1(st), P.xh * 0.5).L(x1(st), m(P)["A"])])(turn(B("r", P), P.xh)))
low(0x27B, "O", "O", lambda P: (lambda st: st + [retro(P, x1(st))])(turn(B("r", P), P.xh)))
low(0x27C, "S", "O", lambda P: B("r", P) + [S(0, P.w * 2).L(0, m(P)["D"])])
low(0x27D, "S", "O", lambda P: B("r", P) + [retro(P, 0)])


def _fishhook(P):
    r = P.nw * 0.36
    return [S(0, P.w).L(0, P.xh * 0.56).C(0, m(P)["X"] - P.xh * 0.05, r * 0.4, m(P)["X"] + P.ov, r, m(P)["X"] + P.ov)
            .C(r * 1.5, m(P)["X"] + P.ov, r * 1.9, P.xh * 0.90, r * 1.95, P.xh * 0.74)]


low(0x27E, "S", "O", _fishhook)
low(0x27F, "O", "S", lambda P: rev(_fishhook(P)))
low(0x280, "S", "D", sc("R"))
low(0x281, "S", "D", lambda P: flip(sc("R")(P), P.xh))
low(0x282, "O", "O", lambda P: (lambda w: B("s", P) + [S(P.nw * 0.055, P.xh * 0.24).L(P.nw * 0.055, P.desc * 0.35).C(P.nw * 0.055, P.desc * 0.72, P.nw * 0.14, P.desc * 0.72 + P.w, P.nw * 0.32, P.desc * 0.72 + P.w)])(0))
add(0x283, "O", "O", lambda P: [esh(P)])
add(0x285, "O", "O", lambda P: (lambda r: [S(0, P.asc - P.w - r * 0.2).C(r * 0.2, P.asc - P.w, r, P.asc - P.w, r, P.asc - P.w - r).L(r, P.desc * 0.35)
                                            .C(r, P.desc * 0.75, r * 1.3, m(P)["D"], r * 2.1, m(P)["D"])])(P.nw * 0.28))
add(0x286, "O", "O", lambda P: (lambda r: [S(2 * r, P.asc - P.w - r * 0.25).C(1.8 * r, P.asc - P.w, r, P.asc - P.w + P.ov, r, P.asc - P.w - r).L(r, P.desc * 0.2)
                                            .C(r, P.desc * 0.95, -r * 0.9, P.desc * 0.95, -r * 0.8, P.desc * 0.35)
                                            .C(-r * 0.7, P.desc * 0.02, r * 0.5, P.desc * 0.1, r * 1.9, P.desc * 0.72)])(P.nw * 0.32))
low(0x287, "D", "O", turned("t"))
low(0x28D, "D", "D", turned("w"))
add(0x28E, "D", "D", lambda P: turn(B("y", P), P.xh))
low(0x28F, "D", "D", sc("Y"))
low(0x290, "D", "O", lambda P: B("z", P) + [S(P.nw * 0.90, P.w).L(P.nw * 0.90, P.desc * 0.35).C(P.nw * 0.90, P.desc * 0.72, P.nw * 0.98, P.desc * 0.72 + P.w, P.nw * 1.16, P.desc * 0.72 + P.w)])
low(0x291, "D", "O", lambda P: [S(0, m(P)["X"]).L(P.nw * 0.86, m(P)["X"]).L(0, P.w).L(P.nw * 0.66, P.w), curl(P, P.nw * 0.66, P.w)])
low(0x293, "O", "O", lambda P: (lambda w, bot: [
    S(0, m(P)["X"]).L(w * 0.92, m(P)["X"]).L(w * 0.34, P.xh * 0.46).L(w * 0.42, P.xh * 0.46)
    .C(w * 0.85, P.xh * 0.44, w * 1.0, bot + P.xh * 0.10, w * 0.62, bot).C(w * 0.36, bot - P.xh * 0.06, w * 0.02, bot, w * 0.06, bot + P.xh * 0.17)
    .C(w * 0.12, bot + P.xh * 0.34, w * 0.60, bot + P.xh * 0.20, w * 1.10, bot - P.xh * 0.02)])(P.nw * 0.92, m(P)["D"]))
add(0x294, "O", "O", glottal_joined)
add(0x295, "O", "O", lambda P: rev(glottal_joined(P)))
add(0x296, "O", "O", lambda P: turn(glottal_joined(P), P.asc))
add(0x297, "R", "O", lambda P: (lambda rx, t, b: [arc(rx, (t + b) / 2, rx, (t - b) / 2 + P.ov, 50, 310, P.n)])(P.nw * 0.46, m(P)["A"], m(P)["D"]))
low(0x298, "R", "R", lambda P: (lambda rx: [ring(rx, P.xh / 2, rx, m(P)["ry"], P.n), Dot(rx, P.xh / 2, min(pr(P), rx - P.W - clear(P)))])(P.nw * 0.60))
low(0x299, "S", "R", sc("B"))
low(0x29C, "S", "S", sc("H"))
low(0x29D, "O", "O", lambda P: (lambda d, r: [s for s in B("j", P) if isinstance(s, Dot)] + [
    S(0, m(P)["X"]).L(0, P.desc * 0.3).C(0, d, -r * 1.6, d, -r * 1.5, P.desc * 0.40).C(-r * 1.4, P.desc * 0.05, -r * 0.3, P.desc * 0.35, r * 1.1, d)])(m(P)["D"] - P.xh * 0.03 - grow(P, 0.6), P.nw * 0.34 + grow(P, 0.5)))
low(0x29E, "D", "S", lambda P: turn(B("k", P), P.xh))
low(0x29F, "S", "O", sc("L"))
low(0x2A0, "R", "O", lambda P: (lambda st: st + [_hook_top(P, x1(st), m(P)["X"])])(B("q", P)))
add(0x2A1, "O", "O", lambda P: glottal_joined(P) + [S(P.nw * 0.08, P.asc * 0.24).L(P.nw * 0.70, P.asc * 0.24)])
add(0x2A2, "O", "O", lambda P: rev(glottal_joined(P)) + [S(P.nw * 0.14, P.asc * 0.24).L(P.nw * 0.76, P.asc * 0.24)])
_zlow = lambda P: B("z", over(P, nw=P.nw * 0.86))
add(0x2A3, "R", "D", lambda P: (lambda d: d + _shift(_zlow(P), x1(d)))(B("d", P)))
add(0x2A4, "R", "R", lambda P: (lambda d: d + _shift(_ezh(P), x1(d)))(B("d", P)))
add(0x2A5, "R", "O", lambda P: (lambda d: d + _shift(B(0x291, P), x1(d)))(B("d", P)))
low(0x2A6, "O", "O", lambda P: (lambda t: t + _shift(B("s", P), x1(t) + P.nw * 0.13 + P.w))(B("t", P)))
add(0x2A7, "O", "O", lambda P: (lambda t: t + _shift([esh(P)], x1(t) + P.nw * 0.10))(B("t", P)))
low(0x2A8, "O", "O", lambda P: (lambda t: t + _shift(_c_curl(P), x1(t) + P.nw * 0.11 + P.w))(B("t", P)))
add(0x2A9, "O", "S", lambda P: (lambda f: f[:1] + [S(0, m(P)["X"]).L(P.nw * 0.62, m(P)["X"])] + _shift(B(0x14B, P), P.nw * 0.24 + P.nw * 0.42))(B("f", P)))
add(0x2AA, "S", "O", lambda P: _plain_l(P) + _shift(B("s", P), P.W + P.nw * 0.22))
add(0x2AB, "S", "D", lambda P: _plain_l(P) + _shift(B("z", P), P.W + P.nw * 0.20))
low(0x2AC, "D", "D", lambda P: (lambda q: q + _shift(xform(B("w", P), 0.60, 0.42, 0, 0), 0, P.xh * 0.52))(xform(B("w", P), 0.60, 0.42, 0, 0)))
low(0x2AD, "S", "S", lambda P: (lambda w: [S(0, P.xh * 0.62).L(0, m(P)["X"]).L(w, m(P)["X"]).L(w, P.xh * 0.62), S(0, P.xh * 0.38).L(0, P.w).L(w, P.w).L(w, P.xh * 0.38)])(P.nw * 0.86))
_turned_h_fish = lambda P: (lambda nw: [S(nw, m(P)["X"]).L(nw, m(P)["D"])] + rotate180([arch(P, 0, nw, m(P)["X"])], nw / 2, P.xh / 2) + [
    S(0, P.xh * 0.7).C(0, m(P)["X"] + P.ov, -P.nw * 0.1, m(P)["X"] + P.ov, -P.nw * 0.30, m(P)["X"])])(P.nw)
low(0x2AE, "O", "S", _turned_h_fish)
low(0x2AF, "O", "O", lambda P: _turned_h_fish(over(P, desc=P.desc * 0.4)) + [retro(P, P.nw, P.desc * 0.2)])

# ================================================================ Middle Welsh and other Latin
add(0x1EFA, "S", "S", lambda P: (lambda w: [S(0, cm(P)["C"]).L(0, P.w).L(w, P.w).L(w, cm(P)["C"] * 0.98), S(w * 0.40, cm(P)["C"]).L(w * 0.40, P.w), S(w * 0.70, P.cap * 0.48).L(w * 0.70, P.w)])(P.capw * 1.1))
add(0x1EFB, "S", "S", lambda P: [S(0, m(P)["A"]).L(0, P.w), S(P.nw * 0.62, m(P)["A"]).L(P.nw * 0.62, P.w), S(0, P.asc * 0.62).L(P.nw * 0.62, P.asc * 0.62)])


def _mwv(P, w, h):
    """Ỽ: a 6-like v, with a tall curled left arm and a round bowl."""
    return [S(w * 0.42, h - P.w).C(w * 0.10, h * 0.90, 0, h * 0.62, 0, h * 0.34).C(0, h * 0.12, w * 0.18, P.w - P.ov, w * 0.48, P.w - P.ov)
            .C(w * 0.80, P.w - P.ov, w * 0.96, h * 0.14, w * 0.96, h * 0.30).C(w * 0.96, h * 0.46, w * 0.84, h * 0.58, w * 0.62, h * 0.60)]


add(0x1EFC, "R", "R", lambda P: _mwv(P, P.capw * 0.98, P.cap))
add(0x1EFD, "R", "R", lambda P: _mwv(P, P.nw * 0.98, P.asc))
add(0x1EFE, "D", "O", lambda P: B("Y", P) + [_rhotic(P, P.capw * 1.04, cm(P)["C"] - P.xh * 0.02)])
low(0x1EFF, "D", "O", lambda P: B("y", P) + [_rhotic(P, P.nw * 1.06, m(P)["X"] - P.xh * 0.02)])

# ================================================================ modifier letters, raised and lowered letters
RAISED = 0.62
SUP_Y, SUB_Y = 0.40, -0.17


def raised(uv, name, y=SUP_Y):
    """A small letter above or below the line, drawn with a lighter stroke so it doesn't look bold."""
    def fn(P):
        return xform(B(name, P) if isinstance(name, (str, int)) else name(P), RAISED, RAISED, 0, P.cap * y)
    n = add(uv, "O", "O", fn)
    extras.WSCALE[n] = 0.80


for _uv, _n in [(0x2B0, "h"), (0x2B1, 0x266), (0x2B2, "j"), (0x2B3, "r"), (0x2B4, 0x279), (0x2B5, 0x27B), (0x2B6, 0x281), (0x2B7, "w"), (0x2B8, "y"),
                (0x2C0, lambda P: glottal_joined(over(P, asc=P.asc))), (0x2C1, lambda P: rev(glottal_joined(P))), (0x2E0, 0x263), (0x2E1, "l"), (0x2E2, "s"),
                (0x2E3, "x"), (0x2E4, lambda P: rev(glottal_joined(P))), (0x2071, "i"), (0x207A, "plus"), (0x207B, "minus"), (0x207C, "equal"), (0x207D, "parenleft"),
                (0x207E, "parenright"), (0x207F, "n")]:
    raised(_uv, _n)
for _uv, _n in [(0x208A, "plus"), (0x208B, "minus"), (0x208C, "equal"), (0x208D, "parenleft"), (0x208E, "parenright"), (0x2090, "a"), (0x2091, "e"),
                (0x2092, "o"), (0x2093, "x"), (0x2094, 0x259), (0x2095, "h"), (0x2096, "k"), (0x2097, "l"), (0x2098, "m"), (0x2099, "n"), (0x209A, "p"),
                (0x209B, "s"), (0x209C, "t")]:
    raised(_uv, _n, SUB_Y)

# ================================================================ Greek: archaic letters and symbol forms
_Heta = lambda P: [S(0, cm(P)["C"]).L(0, P.w), S(0, P.cap * 0.52).L(P.capw * 0.60, P.cap * 0.52)]
pair(0x370, "S", "O", _Heta)


def _sampi_arch(P):
    w = P.capw * 1.10; t = cm(P)["C"]
    return [S(0, P.cap * 0.70).L(0, t).L(w, t).L(w, P.cap * 0.70), S(w / 2, t).L(w / 2, P.w)]


pair(0x372, "O", "O", _sampi_arch)
add(0x375, "S", "S", lambda P: [S(P.nw * 0.10, -P.xh * 0.04).L(-P.nw * 0.04, P.desc * 0.85)])
pair(0x376, "S", "S", lambda P: rev([S(0, P.w).L(0, cm(P)["C"]).L(P.capw * 0.96, P.w).L(P.capw * 0.96, cm(P)["C"])]))
add(0x37A, "O", "O", lambda P: accents_iota_sub(P, 0))
accents_iota_sub = lambda P, cx: [S(cx - P.nw * 0.04, -P.xh * 0.10 - P.w * 0.6).L(cx - P.nw * 0.04, -P.xh * 0.26).C(cx - P.nw * 0.04, -P.xh * 0.33, cx + P.nw * 0.02, -P.xh * 0.35, cx + P.nw * 0.10, -P.xh * 0.34)]
_dotted = lambda get, h: lambda P: (lambda st: st + [Dot((_bounds(st)[0] + _bounds(st)[2]) / 2 + 0.0, h(P) / 2, min(pr(P), P.xh * 0.11))])(get(P))
_xhf, _capf = (lambda P: P.xh), (lambda P: P.cap)
like(0x3F2, "c")
like(0x3F9, "C")
low(0x37B, "O", "R", reversed_("c"))
low(0x37C, "R", "O", _dotted(lambda P: B("c", P), _xhf))
low(0x37D, "O", "R", _dotted(reversed_("c"), _xhf))
add(0x3FD, "O", "R", reversed_("C"))
add(0x3FE, "R", "O", _dotted(lambda P: B("C", P), _capf))
add(0x3FF, "O", "R", _dotted(reversed_("C"), _capf))
like(0x37F, "J")
like(0x3F3, "j")


def _kai(P, w, top, bot):
    """Ϗ: a kappa whose leg runs into a tail below the line."""
    h = top - bot
    return [S(0, bot).L(0, top), S(w, top).L(w * 0.08, bot + h * 0.42).L(w * 0.30, bot + h * 0.60).L(w * 0.82, bot + h * 0.06)
            .C(w * 0.95, bot - h * 0.10, w * 0.90, P.desc * 0.80, w * 0.50, P.desc * 0.80)]


add(0x3CF, "S", "D", lambda P: _kai(P, P.capw * 0.92, cm(P)["C"], P.w))
low(0x3D7, "S", "D", lambda P: _kai(P, P.nw * 0.92, m(P)["X"], P.w))
add(0x3D0, "R", "R", lambda P: (lambda w: [S(w * 0.52, P.asc * 0.52).C(w * 0.95, P.asc * 0.60, w * 0.98, m(P)["A"] + P.ov, w * 0.62, m(P)["A"] + P.ov).C(w * 0.20, m(P)["A"] + P.ov, 0, P.asc * 0.62, 0, P.asc * 0.30)
                                              .C(0, P.asc * 0.10, w * 0.2, P.w - P.ov, w * 0.48, P.w - P.ov).C(w * 0.84, P.w - P.ov, w, P.asc * 0.14, w, P.asc * 0.27).C(w, P.asc * 0.44, w * 0.80, P.asc * 0.52, w * 0.52, P.asc * 0.52)])(P.nw * 1.0))
add(0x3D1, "O", "R", lambda P: (lambda w: [S(-P.nw * 0.10, P.asc * 0.52).C(w * 0.2, P.asc * 0.46, w * 0.7, P.asc * 0.46, w * 1.12, P.asc * 0.54),
                                              S(0, P.asc * 0.36).C(0, P.asc * 0.12, w * 0.22, P.w - P.ov, w * 0.5, P.w - P.ov).C(w * 0.82, P.w - P.ov, w * 0.94, P.asc * 0.3, w * 0.94, P.asc * 0.55)
                                              .C(w * 0.94, P.asc * 0.80, w * 0.84, m(P)["A"] + P.ov, w * 0.60, m(P)["A"] + P.ov).C(w * 0.34, m(P)["A"] + P.ov, w * 0.24, P.asc * 0.80, w * 0.36, P.asc * 0.66)])(P.nw * 0.98))


def _ups_hook(P):
    w = P.capw * 1.16; k = cm(P); yj = P.cap * 0.42
    return [S(0, P.cap * 0.84).C(w * 0.06, k["C"] + P.ov, w * 0.26, k["C"] + P.ov, w * 0.36, P.cap * 0.76).C(w * 0.44, P.cap * 0.66, w / 2, P.cap * 0.56, w / 2, yj).L(w / 2, P.w),
            S(w, P.cap * 0.84).C(w * 0.94, k["C"] + P.ov, w * 0.74, k["C"] + P.ov, w * 0.64, P.cap * 0.76).C(w * 0.56, P.cap * 0.66, w / 2, P.cap * 0.56, w / 2, yj)]


add(0x3D2, "D", "D", _ups_hook)
like(0x3D5, 0x278)
low(0x3D6, "R", "R", lambda P: B(0x3C9, P) + [S(-P.nw * 0.06, m(P)["X"]).L(P.nw * 1.76, m(P)["X"])])


def _koppa_old(P):
    w = P.capw * 1.08; cy = P.cap * 0.62; ry = P.cap * 0.38 - P.w + P.ov
    return [ring(w / 2, cy, w / 2, ry, P.n), S(w / 2, cy - ry).L(w / 2, P.w)]


pair(0x3D8, "R", "R", _koppa_old)


def _stigma(P, w, top, bot):
    h = top - bot
    return [S(w * 1.0, top).L(w * 0.62, top).C(w * 0.18, top, 0, bot + h * 0.72, 0, bot + h * 0.48).C(0, bot + h * 0.10, w * 0.80, bot + h * 0.20, w * 0.80, bot - h * 0.04)
            .C(w * 0.80, bot - h * 0.18, w * 0.62, bot - h * 0.24, w * 0.40, bot - h * 0.24)]


add(0x3DA, "R", "O", lambda P: _stigma(P, P.capw * 0.95, cm(P)["C"], P.w + P.cap * 0.04))
low(0x3DB, "R", "O", lambda P: _stigma(P, P.nw * 0.95, m(P)["X"], P.w))
like(0x3DC, "F")
low(0x3DD, "S", "O", lambda P: [S(P.nw * 0.70, m(P)["X"]).L(0, m(P)["X"]).L(0, m(P)["D"]), S(0, P.xh * 0.40).L(P.nw * 0.58, P.xh * 0.40)])


def _koppa(P, w, top, bot):
    return [S(w * 0.62, top).L(w * 0.10, bot + (top - bot) * 0.48).L(w * 0.86, bot + (top - bot) * 0.60).L(w * 0.30, bot)]


add(0x3DE, "D", "D", lambda P: _koppa(P, P.capw * 0.92, cm(P)["C"], P.w))
add(0x3DF, "D", "D", lambda P: _koppa(P, P.nw * 0.92, m(P)["A"], P.desc * 0.4))


def _sampi(P, w, top, bot):
    h = top - bot
    return [S(0, bot + h * 0.42).C(0, bot + h * 0.80, w * 0.24, top, w * 0.52, top).C(w * 0.86, top, w, bot + h * 0.74, w, bot + h * 0.50).C(w, bot + h * 0.2, w * 0.86, bot, w * 0.60, bot - h * 0.12),
            S(w * 0.40, top - h * 0.04).L(w * 0.40, bot + h * 0.46)]


add(0x3E0, "O", "R", lambda P: _sampi(P, P.capw * 1.05, cm(P)["C"], P.w + P.cap * 0.08))
low(0x3E1, "O", "R", lambda P: _sampi(P, P.nw * 1.05, m(P)["X"], P.w))
low(0x3F0, "S", "D", lambda P: [S(0, m(P)["X"]).L(P.nw * 0.20, m(P)["X"]).L(P.nw * 0.78, P.w).L(P.nw * 0.98, P.w), S(P.nw * 0.92, m(P)["X"]).L(P.nw * 0.06, P.w)])
low(0x3F1, "R", "R", lambda P: (lambda rx: [ring(rx, P.xh / 2, rx, m(P)["ry"], P.n), S(0, P.xh / 2).L(0, P.desc * 0.30).C(0, P.desc * 0.72 + P.w, rx * 0.4, P.desc * 0.72 + P.w, rx * 1.3, P.desc * 0.72 + P.w)])(P.nw * 0.53))
like(0x3F4, 0x398)
_lunate_e = lambda P: B("c", P) + [S(P.w * 0.5, P.xh / 2).L(P.nw * 0.74, P.xh / 2)]
low(0x3F5, "R", "O", _lunate_e)
low(0x3F6, "O", "R", lambda P: rev(_lunate_e(P)))
like(0x3F7, 0xDE)
like(0x3F8, 0xFE)
like(0x3FA, "M")
low(0x3FB, "S", "S", lambda P: B("M", over(small(P, P.nw * 0.94), desc=P.desc)) + [S(0, P.w * 2).L(0, m(P)["D"])])
low(0x3FC, "S", "R", lambda P: B(0x3C1, P) + [S(-P.nw * 0.24, P.desc * 0.45).L(P.nw * 0.36, P.desc * 0.45)])


# ---------------------------------------------------------------- Coptic letters in the Greek block
def _shei(P):
    k = cm(P); w = P.capw * 1.30; y = P.cap * 0.44; r = w / 4
    return [S(0, k["C"]).L(0, y).arc(r, y, r, y - P.w + P.ov, 180, 360, P.n).L(2 * r, P.cap * 0.80), S(2 * r, y).arc(3 * r, y, r, y - P.w + P.ov, 180, 360, P.n).L(4 * r, k["C"]),
            S(4 * r, y).L(4 * r, P.desc * 0.3).L(3.2 * r, P.desc * 0.45)]


pair(0x3E2, "S", "S", _shei)
pair(0x3E4, "R", "S", lambda P: (lambda w: [S(w, cm(P)["C"]).L(w, P.w), S(w, P.cap * 0.86).C(w * 0.7, cm(P)["C"] + P.ov, 0, cm(P)["C"], 0, P.cap * 0.66).C(0, P.cap * 0.40, w * 0.6, P.cap * 0.40, w, P.cap * 0.52)])(P.capw * 0.90))
pair(0x3E6, "R", "O", lambda P: (lambda w: [S(w * 0.90, cm(P)["C"]).C(w * 0.2, cm(P)["C"], 0, P.cap * 0.62, 0, P.cap * 0.38).C(0, P.cap * 0.1, w * 0.25, P.w - P.ov, w * 0.48, P.w - P.ov)
                                               .C(w * 0.80, P.w - P.ov, w * 0.92, P.cap * 0.18, w * 0.92, P.cap * 0.32).C(w * 0.92, P.cap * 0.5, w * 0.7, P.cap * 0.60, w * 0.48, P.cap * 0.60)
                                               .C(w * 0.25, P.cap * 0.60, w * 0.02, P.cap * 0.50, 0, P.cap * 0.38)])(P.capw * 0.98))
pair(0x3E8, "O", "O", lambda P: B("two", over(P, nw=P.capw * 0.86)))
pair(0x3EA, "D", "D", lambda P: (lambda w: [S(0, cm(P)["C"]).C(w * 0.1, P.cap * 0.75, w * 0.35, P.cap * 0.62, w / 2, P.cap * 0.50).C(w * 0.65, P.cap * 0.62, w * 0.9, P.cap * 0.75, w, cm(P)["C"]),
                                               S(w / 2, P.cap * 0.50).L(0, P.w).L(w, P.w).L(w / 2, P.cap * 0.50)])(P.capw * 0.94))
pair(0x3EC, "R", "O", lambda P: (lambda rx: [ring(rx, P.cap * 0.32, rx, P.cap * 0.32 - P.w + P.ov, P.n), S(rx * 0.05, P.cap * 0.36).C(rx * 0.05, P.cap * 0.80, rx * 0.7, cm(P)["C"], rx * 2.3, cm(P)["C"])])(P.capw * 0.48))
pair(0x3EE, "O", "O", lambda P: (lambda w: [S(0, cm(P)["C"]).L(w, cm(P)["C"]), S(w / 2, cm(P)["C"]).L(w / 2, P.w), S(w * 0.10, P.cap * 0.26).L(w * 0.10, P.w).L(w * 0.90, P.w).L(w * 0.90, P.cap * 0.26)])(P.capw * 1.0))

# ================================================================ Cyrillic: historic letters
_mid = lambda st: (_bounds(st)[0] + _bounds(st)[2]) / 2


def _omega(P):
    k = cm(P); w = P.capw * 1.36; r = w / 4; y = P.cap * 0.42
    return [S(w * 0.06, k["C"]).C(-w * 0.03, P.cap * 0.72, 0, y, 0, y).arc(r, y, r, y - P.w + P.ov, 180, 360, P.n).L(2 * r, P.cap * 0.62),
            S(2 * r, y).arc(3 * r, y, r, y - P.w + P.ov, 180, 360, P.n).C(w, y, w * 1.03, P.cap * 0.72, w * 0.94, k["C"])]


pair(0x460, "R", "R", _omega)
pair(0x462, "O", "R", lambda P: [s for s in scripts.Soft(P)] + [S(-P.capw * 0.26, P.cap * 0.78).L(P.capw * 0.34, P.cap * 0.78)])


def _iotified(fn, gap=0.30):
    """A stem joined by a bar to the letter that follows it."""
    def g(P):
        st = _shift(fn(P), 0)
        st = _shift(st, P.capw * gap + P.W * 0.5 - _bounds(st)[0])
        return [S(0, P.w).L(0, cm(P)["C"]), S(0, P.cap / 2).L(_bounds(st)[0] + g.reach * P.capw, P.cap / 2)] + st
    g.reach = 0.0
    return g


pair(0x464, "S", "O", _iotified(lambda P: scripts._Ie_uk(P)))


def _yus(P):
    k = cm(P); w = P.capw * 1.22; yb = P.cap * 0.38; f = (yb - P.w) / (k["C"] - P.w)
    return [S(0, P.w).L(w / 2, k["C"]).L(w, P.w), S(w / 2 * f, yb).L(w - w / 2 * f, yb), S(w / 2, yb).L(w / 2, P.w)]


def _big_yus(P):
    k = cm(P); w = P.capw * 1.26; y = P.cap * 0.54
    return [S(w * 0.10, k["C"]).L(w * 0.90, k["C"]).L(w / 2, y).L(w * 0.10, k["C"]), S(0, P.w).C(w * 0.06, P.cap * 0.42, w * 0.30, y, w / 2, y).C(w * 0.70, y, w * 0.94, P.cap * 0.42, w, P.w), S(w / 2, y).L(w / 2, P.w)]


def _with_stem(fn, y, reach):
    def g(P):
        st = fn(P); dx = P.capw * 0.30 + P.W * 0.4
        return [S(0, P.w).L(0, cm(P)["C"]), S(0, P.cap * y).L(dx + P.capw * reach, P.cap * y)] + _shift(st, dx - _bounds(st)[0])
    return g


pair(0x466, "D", "D", _yus)
pair(0x468, "S", "D", _with_stem(_yus, 0.38, 0.24))
pair(0x46A, "D", "D", _big_yus)
pair(0x46C, "S", "D", _with_stem(_big_yus, 0.38, 0.12))
pair(0x46E, "O", "R", lambda P: xform(scripts.Ze(P), 1, 0.92, 0, P.cap * 0.0) + [S(P.capw * 0.20, P.cap * 1.22 + P.w).L(P.capw * 0.38, P.cap * 1.08 + P.w).L(P.capw * 0.58, P.cap * 1.22 + P.w)])
like(0x470, 0x3A8)
low(0x471, "S", "S", lambda P: B(0x3A8, small(P)))
like(0x472, 0x398)
low(0x473, "R", "R", lambda P: B(0x398, small(P, P.nw * 0.84)))


def _izhitsa(P):
    k = cm(P); w = P.capw * 1.12
    return [S(0, k["C"]).L(w * 0.44, P.w).L(w * 0.78, P.cap * 0.80).C(w * 0.84, P.cap * 0.95, w * 0.92, k["C"], w * 1.06, k["C"])]


pair(0x474, "D", "O", _izhitsa)
add(0x478, "R", "D", side_by_side(["O", "y"]))
low(0x479, "R", "D", side_by_side(["o", "y"]))
pair(0x47A, "R", "R", lambda P: (lambda rx: [ring(rx, P.cap / 2, rx, cm(P)["ry"], P.n), S(rx, P.cap * 1.06).L(rx, P.cap * 0.84), S(rx, P.cap * 0.16).L(rx, -P.cap * 0.06)])(P.capw * 0.64))


def _titlo(P, cx, y, w):
    return [S(cx - w, y).L(cx - w, y + P.xh * 0.10).L(cx + w, y + P.xh * 0.10).L(cx + w, y + P.xh * 0.20)]


pair(0x47C, "R", "R", lambda P: (lambda st: st + _titlo(P, _mid(st), P.cap + P.W * 0.5 + clear(P), P.capw * 0.40))(_omega(P)))
pair(0x47E, "R", "R", lambda P: (lambda st: st + [S(_mid(st) - P.capw * 0.34, P.cap + P.W * 0.9 + clear(P) + P.cap * 0.07).L(_mid(st) + P.capw * 0.34, P.cap + P.W * 0.9 + clear(P) + P.cap * 0.07),
                                                  S(_mid(st), P.cap + P.W * 0.9 + clear(P) + P.cap * 0.07).L(_mid(st), P.cap * 0.62)])(_omega(P)))
pair(0x480, "R", "O", lambda P: B("C", over(P, cap=P.cap)) + [S(P.capw * 0.60, P.w).L(P.capw * 0.60, P.desc * 0.55)])
add(0x482, "O", "O", lambda P: [S(0, P.desc * 0.4).L(P.nw * 0.80, P.xh * 0.70), S(P.nw * 0.10, P.xh * 0.44).L(P.nw * 0.36, P.xh * 0.26), S(P.nw * 0.40, P.xh * 0.12).L(P.nw * 0.66, -P.xh * 0.06)])

# ---------------------------------------------------------------- Cyrillic: other languages (Abkhaz, Komi, Sami, Chuvash, Khanty ...)
_K, _H, _El, _Ge, _Pe = (lambda P: B("K", P)), (lambda P: B("H", P)), scripts.El, scripts.Ge, scripts.Pe


def _with_low(cap, ls, rs, fn_cap, fn_low):
    add(cap, ls, rs, fn_cap)
    low(cap + 1, ls, rs, fn_low)


def tail(P, x, dx=0.10):
    """Short descender at the right leg."""
    return [S(x, P.w).L(x + P.nw * dx, P.w).L(x + P.nw * dx, P.desc * 0.40)]


def el_tail(P, x):
    """Slanted tail of the Sami letters (Ӆ Ӊ Ӎ)."""
    return [S(x, P.w).L(x + P.nw * 0.12, P.w).L(x - P.nw * 0.02, P.desc * 0.55)]


def cy_hook(P, x):
    """Hook curling left below the line (Ӈ Ӄ Ԓ)."""
    d = P.desc * 0.72 + P.w; r = P.nw * 0.26
    return [S(x, P.w * 1.5).L(x, d + r * 0.9).C(x, d + r * 0.2, x - r * 0.35, d, x - r, d)]


def right_leg(fn, extra, dx=0.0):
    return lambda P: (lambda st: st + extra(P, _bounds(st)[2] - (P.w * dx)))(fn(P))


def mid_hook(P, x, y, h):
    """The middle hook (Ҕ Ҧ Ԣ): a bowl that leaves the stem and curls under the line."""
    w = P.nw * 0.62
    return [S(x, y).L(x + w * 0.35, y).C(x + w, y, x + w, y - h * 0.25, x + w, P.xh * 0.10).C(x + w, P.desc * 0.55, x + w * 0.8, P.desc * 0.62, x + w * 0.35, P.desc * 0.62)]


pair(0x48A, "S", "S", lambda P: (lambda st: st + accents.mk_breve(P, _mid(st), P.cap + _gap(P), 0.8) + el_tail(P, x1(st)))(scripts.I_(P)))
pair(0x48C, "O", "R", lambda P: scripts.Soft(P) + struck(P, -P.capw * 0.22, P.cap * 0.76, P.capw * 0.22, P.cap * 0.76))
add(0x48E, "S", "R", lambda P: B("P", P) + [S(P.capw * 0.52, P.cap * 0.60).L(P.capw * 0.92, P.cap * 0.34)])
low(0x48F, "S", "R", lambda P: B("p", P) + [S(P.nw * 0.66, P.xh * 0.34).L(P.nw * 1.12, -P.xh * 0.04)])
pair(0x494, "S", "O", lambda P: _Ge(P) + mid_hook(P, 0, P.cap * 0.52, P.cap))
_with_low(0x49E, "O", "D", lambda P: _K(P) + struck(P, -P.capw * 0.18, P.cap * 0.78, P.capw * 0.26, P.cap * 0.78),
          lambda P: B("k", P) + struck(P, -P.nw * 0.20, P.asc * 0.80, P.nw * 0.28, P.asc * 0.80))
pair(0x4A4, "S", "O", lambda P: _H(P) + [S(P.capw * 0.98, cm(P)["C"]).L(P.capw * 1.62, cm(P)["C"])])
pair(0x4A6, "S", "R", lambda P: _Pe(P) + mid_hook(P, P.capw * 0.95, P.cap * 0.52, P.cap))


def _abkh_ha(P):
    k = cm(P); w = P.capw * 1.12 + grow(P, 0.6)
    return [S(w * 0.72, k["C"]).C(w * 0.2, k["C"], 0, P.cap * 0.74, 0, P.cap * 0.44).C(0, P.cap * 0.16, w * 0.16, P.w - P.ov, w * 0.40, P.w - P.ov)
            .C(w * 0.66, P.w - P.ov, w * 0.78, P.cap * 0.18, w * 0.78, P.cap * 0.34).C(w * 0.78, P.cap * 0.52, w * 0.70, P.cap * 0.62, w * 0.56, P.cap * 0.62)
            .C(w * 0.40, P.cap * 0.62, w * 0.34, P.cap * 0.50, w * 0.34, P.cap * 0.38).C(w * 0.34, P.cap * 0.14, w * 0.62, P.w, w * 1.0, P.w)]


pair(0x4A8, "R", "O", _abkh_ha)
pair(0x4AC, "O", "O", lambda P: B("T", P) + tail(P, P.capw * 0.49))


def _abkh_tse(P):
    """Ҵ: Т and the right half of Ц on one foot. Bold: the second stem stands further off, so the gap between them stays open."""
    k = cm(P); w = P.capw; d = grow(P, 1.1)
    return [S(0, k["C"]).L(w * 0.78, k["C"]), S(w * 0.40, k["C"]).L(w * 0.40, P.w).L(w * 1.12 + d, P.w).L(w * 1.12 + d, P.desc * 0.40),
            S(w * 1.04 + d, k["C"]).L(w * 1.04 + d, P.w)]


pair(0x4B4, "O", "S", _abkh_tse)


def _abkh_che(P):
    k = cm(P); rx = P.capw * 0.54; x0 = P.capw * 0.28
    return [S(0, P.cap * 0.66).C(0, P.cap * 0.52, x0 * 0.4, P.cap * 0.50, x0, P.cap * 0.50).L(x0 + 2 * rx, P.cap * 0.50)
            .arc(x0 + rx, k["cy"], rx, k["ry"], 0, 316, P.n)]


pair(0x4BC, "O", "O", _abkh_che)
pair(0x4BE, "O", "O", lambda P: _abkh_che(P) + [S(P.capw * 0.82, P.w).L(P.capw * 0.82, P.desc * 0.45)])
pair(0x4C3, "S", "D", lambda P: _K(P) + cy_hook(P, P.capw * 0.95 * 1.03))
pair(0x4C5, "D", "S", right_leg(_El, el_tail))
pair(0x4C7, "S", "S", right_leg(_H, cy_hook))
pair(0x4C9, "S", "S", right_leg(_H, el_tail))
pair(0x4CB, "S", "S", lambda P: scripts.Che(P) + [S(P.capw * 0.88, P.w).L(P.capw * 0.88 - P.nw * 0.14, P.w).L(P.capw * 0.88 - P.nw * 0.14, P.desc * 0.40)])
pair(0x4CD, "S", "S", right_leg(lambda P: B("M", P), el_tail))
like(0x4D4, "AE")
like(0x4D5, "ae")
like(0x4E0, 0x1B7)
like(0x4E1, 0x292)
pair(0x4F6, "S", "O", lambda P: _Ge(P) + [S(0, P.w).L(P.nw * 0.12, P.w).L(P.nw * 0.12, P.desc * 0.40)])
pair(0x4FA, "O", "O", lambda P: _Ge(P) + [S(-P.capw * 0.20, P.cap * 0.50).L(P.capw * 0.40, P.cap * 0.50)] + [S(0, P.w * 1.5).L(0, P.desc * 0.35).C(0, P.desc * 0.72, P.nw * 0.05, P.desc * 0.72 + P.w, P.nw * 0.26, P.desc * 0.72 + P.w)])
pair(0x4FC, "D", "D", lambda P: B("X", P) + cy_hook(P, P.capw * 1.02))
pair(0x4FE, "D", "D", lambda P: B("X", P) + [S(P.capw * 0.14, P.cap / 2).L(P.capw * 0.88, P.cap / 2)])


# Komi
def _komi_d(P):
    """Ԁ's bowl on the left of a stem."""
    k = cm(P); w = P.capw * 0.92
    return mirror_x(scripts.Soft(P), 0), w


def _soft_left(P):
    return rev(scripts.Soft(P))


_komi_hook = lambda P, x: [S(x, P.cap * 0.40).L(x, P.cap * 0.24).C(x, P.w, x + P.capw * 0.12, P.w - P.ov, x + P.capw * 0.30, P.w - P.ov)
                           .C(x + P.capw * 0.52, P.w - P.ov, x + P.capw * 0.60, P.cap * 0.16, x + P.capw * 0.60, P.cap * 0.42)]
pair(0x502, "R", "S", lambda P: (lambda st: st + _komi_hook(P, x1(st)))(_soft_left(P)))
pair(0x504, "O", "S", lambda P: (lambda st: [arc(P.capw * 0.40, P.cap * 0.755, P.capw * 0.36, P.cap * 0.215 - P.w + P.cap * 0.03, 150, -90), S(P.capw * 0.22, P.cap * 0.54).L(P.capw * 0.44, P.cap * 0.54)
                                             .C(P.capw * 0.72, P.cap * 0.54, P.capw * 0.72, P.cap * 0.40, P.capw * 0.72, P.cap * 0.30)] + _komi_hook(P, P.capw * 0.72))(0))
pair(0x506, "R", "R", lambda P: (lambda st: st + _shift(scripts.Ze(P), x1(st) + P.w * 0.2 - P.capw * 0.10))(_soft_left(P)))
pair(0x508, "D", "S", lambda P: (lambda _: [S(-P.w * 0.5, P.w).C(P.capw * 0.12, P.w, P.capw * 0.18, P.cap * 0.5, P.capw * 0.20, cm(P)["C"]).L(P.capw * 0.80, cm(P)["C"]).L(P.capw * 0.80, P.cap * 0.30)] + _komi_hook(P, P.capw * 0.80))(0))
pair(0x50A, "S", "S", lambda P: [S(0, P.w).L(0, cm(P)["C"]), S(0, P.cap * 0.52).L(P.capw * 0.86, P.cap * 0.52), S(P.capw * 0.86, cm(P)["C"]).L(P.capw * 0.86, P.cap * 0.30)] + _komi_hook(P, P.capw * 0.86))
pair(0x50C, "R", "O", lambda P: (lambda rx: [arc(rx, P.cap / 2, rx, cm(P)["ry"], 48, 270, P.n).C(rx * 1.75, P.w - P.ov, rx * 1.9, P.cap * 0.18, rx * 1.9, P.cap * 0.42).L(rx * 1.05, P.cap * 0.42)])(P.capw * 0.58))
pair(0x50E, "O", "S", lambda P: [S(0, cm(P)["C"]).L(P.capw * 0.84, cm(P)["C"]), S(P.capw * 0.42, cm(P)["C"]).L(P.capw * 0.42, P.cap * 0.30)] + _komi_hook(P, P.capw * 0.42))
pair(0x510, "R", "O", lambda P: rev(scripts.Ze(P)))
pair(0x512, "D", "S", right_leg(_El, cy_hook))
pair(0x514, "D", "D", lambda P: (lambda st: st + [S(x1(st), P.cap * 0.50).L(x1(st) + P.capw * 0.52, cm(P)["C"]), S(x1(st), P.cap * 0.50).L(x1(st) + P.capw * 0.52, P.w)])(_El(P)))
pair(0x516, "S", "D", lambda P: B("P", P) + [S(P.capw * 1.30, cm(P)["C"]).L(P.capw * 0.865, P.cap * 0.70).L(P.capw * 1.30, P.w)])
pair(0x518, "D", "O", lambda P: (lambda st: st + _shift([S(P.capw * 0.60, cm(P)["C"]).L(0, cm(P)["C"]), S(P.capw * 0.60, P.w).L(0, P.w), S(P.capw * 0.52, P.cap * 0.52).L(0, P.cap * 0.52)], x1(st)))(scripts.Ya(P)))
pair(0x51E, "S", "D", lambda P: _K(P) + [S(P.capw * 0.40, P.cap * 0.92).L(P.capw * 0.92, P.cap * 0.60)])
pair(0x520, "D", "R", lambda P: _El(P) + mid_hook(P, P.capw * 0.98, P.cap * 0.52, P.cap))
pair(0x522, "S", "R", lambda P: _H(P) + mid_hook(P, P.capw * 0.98, P.cap * 0.52, P.cap))
pair(0x524, "S", "S", right_leg(_Pe, tail))
add(0x526, "S", "S", lambda P: (lambda st: st + tail(P, x1(st)))(B(0x4BA, P)))
add(0x527, "S", "S", lambda P: B("h", P) + tail(P, P.nw))
pair(0x528, "S", "S", lambda P: _H(P) + [S(0, P.w * 1.5).L(0, P.desc * 0.35).C(0, P.desc * 0.72, -P.nw * 0.05, P.desc * 0.72 + P.w, -P.nw * 0.26, P.desc * 0.72 + P.w)])
pair(0x52A, "D", "D", lambda P: (lambda st: st + _shift(scripts.Zhe(P), x1(st) + P.w - P.capw * 0.02))(xform(scripts.De(P), 0.8, 1, 0, 0)))
pair(0x52C, "R", "S", lambda P: (lambda st: st + _shift(scripts.Che(P), x1(st)))(_soft_left(P)))
pair(0x52E, "D", "S", right_leg(_El, tail))

# ================================================================ Roman numerals and other number forms
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "L", "C", "D", "M"]
for _i, _r in enumerate(ROMAN):
    if len(_r) == 1:
        like(0x2160 + _i, _r)
        like(0x2170 + _i, _r.lower())
    else:
        add(0x2160 + _i, "S" if _r[0] == "I" else "D", "S" if _r[-1] == "I" else "D", side_by_side(list(_r), 0.6))
        low(0x2170 + _i, "S" if _r[0] == "I" else "D", "S" if _r[-1] == "I" else "D", side_by_side(list(_r.lower()), 0.9))
add(0x215F, "O", "O", lambda P: (lambda a, sl: _shift(a, extras._beside(P, a, sl[0], False)[0]) + sl)(extras.small_fig("one", P, extras.SUP_Y), extras.g_fraction(P)))
for _i, _r in enumerate(ROMAN):                                        # Mono: several letters in one cell need a thinner stroke
    if len(_r) > 1:
        extras.MONO_WSCALE[name_of(0x2160 + _i)] = extras.MONO_WSCALE[name_of(0x2170 + _i)] = {2: 0.84, 3: 0.70, 4: 0.58}[len(_r)]
extras.MONO_WSCALE.update({name_of(_u): _k for _u, _k in ((0x2181, 0.80), (0x2182, 0.52), (0x2187, 0.66), (0x2188, 0.50))})
extras.WSCALE[name_of(0x215F)] = 0.80


def _cd(P, extra=0):
    """ↀ ↂ: thousand and ten thousand, a stem between nested bows."""
    k = cm(P); r = P.capw * 0.42; g_ = P.W + clear(P)
    c = r + (g_ if extra else 0)
    out = [S(c, k["C"]).L(c, P.w), arc(c, P.cap / 2, r, k["ry"], 108, 252), arc(c, P.cap / 2, r, k["ry"], 72, -72)]
    if extra:
        out += [arc(c, P.cap / 2, r + g_, k["ry"], 108, 252), arc(c, P.cap / 2, r + g_, k["ry"], 72, -72)]
    return out


def _nested_d(P, n):
    k = cm(P); g_ = P.W + clear(P); r = P.capw * 0.34
    return [S(0, k["C"]).L(0, P.w)] + [S(0, k["C"]).C((r + g_ * i) * 1.3, k["C"], (r + g_ * i) * 1.3, P.w, 0, P.w) if i else
                                       S(0, P.cap * 0.80).C(r * 1.3, P.cap * 0.80, r * 1.3, P.cap * 0.20, 0, P.cap * 0.20) for i in range(n)]


add(0x2180, "R", "R", _cd)
add(0x2181, "S", "R", lambda P: _nested_d(P, 2))
add(0x2182, "R", "R", lambda P: _cd(P, 1))
like(0x2183, 0x186)
like(0x2184, 0x254)
add(0x2185, "R", "O", lambda P: _stigma(P, P.capw * 0.95, cm(P)["C"], P.w + P.cap * 0.18))
add(0x2186, "D", "D", lambda P: (lambda w: [S(0, cm(P)["C"]).L(w / 2, P.cap * 0.30).L(w, cm(P)["C"]), S(w / 2, cm(P)["C"]).L(w / 2, P.w)])(P.capw * 1.08))
add(0x2187, "S", "R", lambda P: _nested_d(P, 3))
add(0x2188, "R", "R", lambda P: (lambda st: st + [arc(_mid(st), P.cap / 2, (_bounds(st)[2] - _bounds(st)[0]) / 2 + P.W + clear(P), cm(P)["ry"], a, b) for a, b in ((104, 256), (76, -76))])(_cd(P, 1)))
add(0x218A, "O", "O", lambda P: turn(B("two", P), P.cap))
add(0x218B, "R", "O", lambda P: turn(B("three", P), P.cap))
