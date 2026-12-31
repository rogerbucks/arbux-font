"""Accented and extra Western European letters (Latin-1 Supplement + Latin Extended-A).

Accented letters are built from their base letter's skeleton plus a mark skeleton, so they
stay point-compatible across every master and inherit the base letter's spacing and kerning.
Letters with no base (ß, æ, ø, þ, ð, ŋ ...) are drawn here and get their own optical spacing.

Imported at the end of glyphs.py; registers into glyphs.G.
"""
import copy
import math
import skia
import unicodedata
from fontTools.agl import UV2AGL
import glyphs as g
from glyphs import G, S, Dot, m, cm, _se

BELOW_ONLY = set()  # accented letters whose only marks sit below (ç, ą): no extra air needed
COMPOSITE = {}     # glyph name -> base glyph name (shares base spacing + kerning class)
SPECIAL = set()    # new letters that need their own optical spacing


def name_of(uv):
    return UV2AGL.get(uv, f"uni{uv:04X}" if uv < 0x10000 else f"u{uv:X}")


def _bounds(strokes):
    x0 = y0 = math.inf; x1 = y1 = -math.inf
    for s in strokes:
        if isinstance(s, Dot):
            b = (s.x - s.r, s.y - s.r, s.x + s.r, s.y + s.r)
        else:
            r = s.p.computeTightBounds(); b = (r.left(), r.top(), r.right(), r.bottom())
        x0, y0, x1, y1 = min(x0, b[0]), min(y0, b[1]), max(x1, b[2]), max(y1, b[3])
    return x0, y0, x1, y1


def _shift(strokes, dx, dy=0):
    out = []
    for s in strokes:
        if isinstance(s, Dot):
            out.append(Dot(s.x + dx, s.y + dy, s.r))
        else:
            s.p.offset(dx, dy); out.append(s)
    return out


# ---------------------------------------------------------------- marks
# Each mark: (P, cx, y, s) -> strokes. y is the bottom of the mark zone (above letters) or the
# baseline (below); s scales the mark (1 lowercase, smaller for capitals).
def _gap(P):
    """Space between letter and accent: keeps a fixed minimum so light weights don't crowd."""
    w = P.W + P.air
    return P.xh * 0.07 + w * 0.45 + 0.45 * max(0.0, w - 90)   # heavy weights: more room, or marks touch the letter


def _grow(P, k=1.0):
    return g.grow(P, k)


TOP, BOTTOM = g.LINE_TOP, g.LINE_BOTTOM      # the line box. No letter or sign may leave it, or apps cut it off
SAFE = 8                      # fitted marks stop this far inside the box: Mono's forms and the slant of italics move ink a little
GAP = 52                      # smallest gap between two stacked marks after fitting, in units (the separation check's limit at 8 to 11px)
FLOOR = 1.15                  # fitted marks keep at least 1.15 times Regular's stroke


def _fit(P, marks, limit=None, down=False, parts=None, near=None):
    """Flatten the marks above a letter until their ink stays under TOP (or, with down, the marks below until they stay
    above BOTTOM). Stacked accents on capitals used to reach 1,195 in ExtraBold and a ring below reached -428.
    Each mark keeps its width and loses height and some stroke weight, the way most text fonts draw accents on
    capitals. The distance from the letter stays, and the gap between two stacked marks never falls under GAP,
    so the eye still sees them apart at small sizes. Marks that already fit are untouched, and so is their order."""
    import varstroke as vs
    limit = (BOTTOM + SAFE if down else TOP - SAFE) if limit is None else limit
    if not marks:
        return list(marks)
    sg = -1 if down else 1                               # work as if the marks were above: y runs away from the letter

    def ink(ms):
        b = vs.bounds(vs.slim_contours(ms, P.W, regular=getattr(P, "regular", None)))
        return (b[1], b[3]) if not down else (-b[3], -b[1])
    lo, hi = ink(marks)
    if hi <= sg * limit:
        return list(marks)
    parts = parts or [[i] for i in range(len(marks))]    # the strokes of each mark; a mark is flattened about its own foot
    spans = sorted((ink([marks[i] for i in part]), part) for part in parts)
    groups = []                                          # marks that share a height are one group (ô's hat and the accent beside it)
    for (l, h), part in spans:
        if groups and l < groups[-1][1] - 1:
            groups[-1][1] = max(groups[-1][1], h); groups[-1][2].append((l, part))
        else:
            groups.append([l, h, [(l, part)]])
    gaps = [groups[j + 1][0] - groups[j][1] for j in range(len(groups) - 1)]

    def squash(m, k, wf, fix, dy=0.0):
        """A copy of one mark, flattened by k about the height `fix`, lighter by wf, moved by dy (all in letter-outward terms)."""
        if isinstance(m, Dot):
            return Dot(m.x, sg * (fix + (sg * m.y - fix) * k + dy), m.r * wf)
        n = copy.copy(m); n.p = skia.Path(m.p)
        mat = skia.Matrix(); mat.setAll(1, 0, 0, 0, k, sg * (fix * (1 - k) + dy), 0, 0, 1)
        n.p.transform(mat); n.wf = m.wf * wf
        return n

    def lay(k, tight=1.0):
        wf = max(min(1.0, FLOOR * 72 / P.W), 1 - 1.3 * (1 - k))      # lighter as well as flatter, within limits
        out = {}; y = lo
        for j, (l, h, members) in enumerate(groups):
            flat = [squash(marks[i], k, wf, pl) for pl, part in members for i in part]
            l2, h2 = ink(flat)
            for pl, part in members:
                for i in part:
                    out[i] = squash(marks[i], k, wf, pl, y - l2)
            y += h2 - l2
            if j < len(gaps):
                y += min(gaps[j], max(GAP, gaps[j] * k)) * tight
        return [out[i] for i in range(len(marks))], y

    room = max(0.0, lo - (sg * near + GAP)) if near is not None else 0.0     # how far the marks may move towards the letter
    k = 1.0
    while k > 0.36:
        k -= 0.03
        out, top = lay(k)
        if top - room <= sg * limit:
            return _shift(out, 0, -sg * max(0.0, top - sg * limit))
    for tight in (0.85, 0.7, 0.55, 0.4):                 # as flat as they go: now the gaps give way
        out, top = lay(k, tight)
        if top <= sg * limit:
            return out
    return _shift(out, 0, sg * (sg * limit - top))        # a single flat stroke can't be squashed: move it in


def fit_box(P, strokes):
    """The safety net for every letter and sign: marks that sit wholly above the small letters, or wholly below the
    baseline, are fitted into the line box. Cheap for the many glyphs that are already inside."""
    def span(m):
        if isinstance(m, Dot):
            return m.y - m.r, m.y + m.r, 0.0
        r = m.p.computeTightBounds()
        return r.top(), r.bottom(), (0.0 if type(m) is not S else P.W * m.wf * 0.55)
    sp = [span(m) for m in strokes]
    if not sp or (max(h + w for l, h, w in sp) <= TOP - SAFE and min(l - w for l, h, w in sp) >= BOTTOM + SAFE):
        return strokes
    up = [m for m, (l, h, w) in zip(strokes, sp) if l > P.xh + P.W * 0.3]
    dn = [m for m, (l, h, w) in zip(strokes, sp) if h < -P.W * 0.3]
    rest = [m for m in strokes if not any(m is x for x in up + dn)]
    import varstroke as vs
    box = vs.bounds(vs.slim_contours(rest, P.W, regular=getattr(P, "regular", None))) if rest and (up or dn) else None
    new = {id(a): b for a, b in list(zip(up, _fit(P, up, near=box and box[3])))
           + list(zip(dn, _fit(P, dn, down=True, near=box and box[1])))}
    return [new.get(id(m), m) for m in strokes]       # same order in every weight, or the variable font breaks


def box_all():
    """Wrap every letter and sign with fit_box. Combining marks are left alone: they stack without limit by design.
    Builders call this once, after their imports."""
    import more_marks
    for n, (u, fn) in list(G.items()):
        if getattr(fn, "boxed", False) or n in more_marks.MARKS or (u and unicodedata.category(chr(u))[0] == "M"):
            continue

        def boxed(P, fn=fn):
            r = fn(P)
            return (fit_box(P, r[0]),) + tuple(r[1:])
        boxed.boxed = True
        G[n] = (u, boxed)


def _light(P, strokes, k=0.5):
    """Curled marks (hook above, ogonek) and the stem of ð take only part of the added bold weight, so their curl stays open.
    Regular and lighter unchanged."""
    w0 = 72                                            # Regular's stroke (Sans and Mono)
    f = 1 - k * max(0.0, P.W - w0) / P.W
    for st in strokes:
        if isinstance(st, S):
            st.wf = f
    return strokes


def _barlift(P):
    """ħ đ ƀ in Sans bold: the bar rises, so the hole under it stays open (Mono's narrower letters are already clear)."""
    return _grow(P, 0.6 if getattr(P, "mono_room", None) else 1.0)


def _h(P, s):
    return P.xh * 0.20 * s


def mk_acute(P, cx, y, s):
    a = P.nw * 0.13 * s
    return [S(cx - a, y).L(cx + a, y + _h(P, s))]


def mk_grave(P, cx, y, s):
    a = P.nw * 0.13 * s
    return [S(cx + a, y).L(cx - a, y + _h(P, s))]


def mk_circumflex(P, cx, y, s):
    a = P.nw * 0.24 * s
    return [S(cx - a, y).L(cx, y + _h(P, s)).L(cx + a, y)]


def mk_caron(P, cx, y, s):
    a = P.nw * 0.24 * s
    return [S(cx - a, y + _h(P, s)).L(cx, y).L(cx + a, y + _h(P, s))]


def _dot_r(P):
    return P.w * 1.12 * (1 - 0.15 * getattr(P, "bold", 0.0))


def mk_dieresis(P, cx, y, s):
    r = _dot_r(P); d = max(P.nw * 0.19 * s, r * 1.45, r + 26)            # never closer than 52, 0.4 pixels at 8px
    return [Dot(cx - d, y + r, r), Dot(cx + d, y + r, r)]


def mk_dot(P, cx, y, s):
    r = _dot_r(P)
    return [Dot(cx, y + r, r)]


def mk_macron(P, cx, y, s):
    a = P.nw * 0.26 * s
    return [S(cx - a, y + _h(P, s) * 0.45).L(cx + a, y + _h(P, s) * 0.45)]


def mk_breve(P, cx, y, s):
    a = P.nw * 0.24 * s; h = _h(P, s)
    st = S(*_se(cx, y + h, a, h, math.radians(180), 2.0))
    st.arc(cx, y + h, a, h, 180, 360, 2.0, join=False)
    return [st]


def mk_tilde(P, cx, y, s):
    a = P.nw * 0.28 * s; h = _h(P, s) * 0.75; y0 = y + h * 0.15
    return [S(cx - a, y0).C(cx - a * 0.6, y0 + h, cx - a * 0.2, y0 + h, cx, y0 + h / 2)
            .C(cx + a * 0.2, y0, cx + a * 0.6, y0, cx + a, y0 + h)]


def mk_ring(P, cx, y, s):
    r = max(P.nw * 0.13 * s, P.w * 1.6 + P.air * 0.4)
    st = S(cx, y + 2 * r)
    st.arc(cx, y + r, r, r, 90, 450, 2.0, join=False)
    return [st]


def mk_hungarumlaut(P, cx, y, s):
    d = max(P.nw * 0.13 * s, 0.6 * (P.W + P.air + g.clear(P)))
    return mk_acute(P, cx - d, y, s * 0.85) + mk_acute(P, cx + d, y, s * 0.85)


def mk_cedilla(P, cx, y, s):
    k = m(P); r = P.nw * 0.14                          # (lighter in bold: a full stroke can't turn that tightly)
    st = S(cx, k["B"] - P.w * (0.2 + 0.25 * getattr(P, "bold", 0.0))).L(cx, -P.xh * 0.08)      # its round end stays inside the letter, whose foot is thinner in headlines
    st.arc(cx, -P.xh * 0.08 - r, r, r, 90, -150, 2.0)
    return _light(P, [st], 0.75)


def mk_ogonek(P, cx, y, s):
    """A tail that leaves the letter down to the left and opens to the right (Roger, 2026-12-28: it was the wrong way round, so į looked like j)."""
    r = P.nw * 0.19; low = -P.xh * 0.27 - _grow(P, 0.7); x = cx - r; y0 = low * 0.62; q = P.xh * 0.13
    return [S(cx, P.w * 0.7).C(cx - r * 0.45, P.w * 0.1 - P.xh * 0.025, x, y0 + P.xh * 0.10, x, y0).C(x, low + (y0 - low) * 0.42, x + q * 0.42, low, x + q, low)
            .C(x + q * 1.5, low, cx + r * 0.45, low + r * 0.08, cx + r * 0.75, low + r * 0.24)]


def _ogonek_x(P, ch, x0, x1):
    """Where the tail leaves each letter: the last point a pen touches."""
    if ch in "OoUQ": return (x0 + x1) / 2 + P.nw * 0.10
    if ch == "e": return x0 + (x1 - x0) * 0.74
    if ch == "E": return x1 - P.nw * 0.16
    if ch in "Ii": return 0
    if ch in "AА": return x1 - P.w * 0.3
    return x1


def mk_commabelow(P, cx, y, s):
    return [S(cx + P.nw * 0.04, -P.xh * 0.10).L(cx - P.nw * 0.08, -P.xh * 0.28)]


def mk_caronvert(P, x, y, s):
    """Caron on d, l, t, L: a short stroke to the right of the stem top (like an apostrophe)."""
    return [S(x, y).L(x - P.nw * 0.05, y - _h(P, 1) * 1.1)]


def mk_dotbelow(P, cx, y, s):
    r = _dot_r(P)
    return [Dot(cx, -P.xh * 0.10 - r, r)]


def mk_circumflexbelow(P, cx, y, s):
    a = P.nw * 0.22; h = P.xh * 0.16; y0 = -P.xh * 0.08 - h
    return [S(cx - a, y0).L(cx, y0 + h).L(cx + a, y0)]


def mk_macronbelow(P, cx, y, s):
    a = P.nw * 0.26; y0 = -P.xh * 0.14
    return [S(cx - a, y0).L(cx + a, y0)]


def mk_hookabove(P, cx, y, s):
    """Vietnamese hook above: a small question-mark curl."""
    a = P.nw * 0.16 * s; h = _h(P, s) * 1.25          # larger than a dot-sized curl, so ả never reads as ȧ
    st = S(*_se(cx, y + h * 0.62, a, h * 0.38, math.radians(160), 2.0))
    st.arc(cx, y + h * 0.62, a, h * 0.38, 160, -50, 2.0, join=False)   # open curl (was to -80)
    return [st]


def mk_doublegrave(P, cx, y, s):
    d = max(P.nw * 0.13 * s, 0.6 * (P.W + P.air + g.clear(P)))
    return mk_grave(P, cx - d, y, s * 0.85) + mk_grave(P, cx + d, y, s * 0.85)


def mk_invbreve(P, cx, y, s):
    a = P.nw * 0.24 * s; h = _h(P, s)
    st = S(*_se(cx, y, a, h, math.radians(180), 2.0))
    st.arc(cx, y, a, h, 180, 0, 2.0, join=False)
    return [st]


def _below_y(P, s):
    return -P.xh * 0.10 - _h(P, s) * 0.8


def mk_ringbelow(P, cx, y, s):
    r = max(P.nw * 0.10, P.w * 1.5 + P.air * 0.4)
    st = S(cx, -P.xh * 0.08 - P.w)
    st.arc(cx, -P.xh * 0.08 - P.w - r, r, r, 90, 450, 2.0, join=False)
    return [st]


def mk_tildebelow(P, cx, y, s):
    return mk_tilde(P, cx, _below_y(P, 0.9) - P.w, 0.9)


def mk_brevebelow(P, cx, y, s):
    return mk_breve(P, cx, _below_y(P, 0.9) - P.w, 0.9)


def mk_dieresisbelow(P, cx, y, s):
    r = _dot_r(P)
    return mk_dieresis(P, cx, -P.xh * 0.10 - 2 * r, 1.0)


def mk_horn(P, x1, top, ring=None):
    """Vietnamese horn: a curl that grows out of the top right of o / u (x1 = right edge, top = letter top)."""
    r = P.nw * 0.30; ys = top - P.w; wide = 0.62
    if ring:                                          # o: from the shoulder of the ring; u: from the top of the stem
        x0, y0, y1 = ring; xs, ys = _se((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2, math.radians(40), P.n)
        x1 = x1 - r * 0.25; return _light(P, [S(xs, ys).C(xs + (x1 - xs) * 0.5 + r * 0.45, ys + r * 0.1, x1 + r * 0.95, top - P.w + r * 0.2, x1 + r * 0.95, top - P.w + r)], 0.6)
    return _light(P, [S(x1, ys).C(x1 + r * wide, ys, x1 + r * 0.95, ys + r * 0.35, x1 + r * 0.95, ys + r * 1.0)], 0.6)


ABOVE = {0x300: mk_grave, 0x301: mk_acute, 0x302: mk_circumflex, 0x303: mk_tilde, 0x304: mk_macron,
         0x306: mk_breve, 0x307: mk_dot, 0x308: mk_dieresis, 0x30A: mk_ring, 0x30B: mk_hungarumlaut,
         0x30C: mk_caron, 0x309: mk_hookabove, 0x30F: mk_doublegrave, 0x311: mk_invbreve}
BELOW = {0x327: mk_cedilla, 0x328: mk_ogonek, 0x323: mk_dotbelow, 0x32D: mk_circumflexbelow, 0x331: mk_macronbelow,
         0x326: mk_commabelow, 0x325: mk_ringbelow, 0x330: mk_tildebelow, 0x32E: mk_brevebelow, 0x324: mk_dieresisbelow,
         0x31B: None}                       # horn: drawn on the letter itself (see _make)
def _beside(P, mk):
    """More room between a circumflex and the accent beside it (ấ ầ ẩ), so that they never touch, upright or slanted."""
    reg, bold = VIET_ROOM[mk, bool(getattr(P, "lean", False))]
    return reg + (bold - reg) * min(1.0, getattr(P, "bold", 0.0))


# (accent, slanted): room at Regular and at ExtraBold, for a gap of 36 or more in every size (BESIDE in tools/qa_language.py).
VIET_ROOM = {(0x301, False): (110, 52), (0x300, False): (110, 52), (0x309, False): (52, 0),
             (0x301, True): (104, 36), (0x300, True): (128, 82), (0x309, True): (46, 0)}
VIET_SIDE = {0x301: 1, 0x309: 1, 0x300: -1}  # after a circumflex, these sit beside it (Vietnamese)
COMMA_BELOW = set("GKLNRgklnr")          # Latvian/… cedilla is drawn as a comma below
CARON_VERT = set("dltL")


def _base_strokes(base, P, dotless):
    st, ls, rs = G[base][1](P)
    if dotless:
        st = [x for x in st if not isinstance(x, Dot)]
    return st, ls, rs


def _make(uv, base, marks, bchar=None):
    ch = bchar or base

    def fn(P):
        dotless = ch in "ijіј" and any(mk in ABOVE for mk in marks)
        st, ls, rs = _base_strokes(base, P, dotless)
        x0, y0, x1, y1 = _bounds(st)
        upper = ch.isupper()
        cx = (x0 + x1) / 2
        if ch in "ijіј":
            cx = 0                                    # the stem
        if ch in "aа" and P.a_form in ("tail", "auto"):
            cx = P.nw * 0.52                          # over the round part, not over its tail as well
        out = list(st); up = []; parts = []          # up: the marks above, fitted under the line box at the end; parts: the strokes of each
        top = (P.cap if upper else (P.xh if ch not in "bdfhklt" else P.asc)) + _gap(P)
        if ch in "ijіј":
            top = P.xh + _gap(P)
        s = 0.82 if upper else 1.0
        s *= 1 - 0.22 * getattr(P, "bold", 0.0)      # heavy weights: compact marks so neighbours don't touch
        if ch in "iIjlJt" or ch == "dotlessi":
            s *= 0.78                                 # narrow letters: keep the mark within the letter's space
        prev = None
        side = next((k for h, k in zip(marks, marks[1:]) if h == 0x302 and k in VIET_SIDE), None)
        if side:
            cx -= VIET_SIDE[side] * 0.35 * _beside(P, side)      # the hat gives way a little, so the pair stays over the letter
        for mk in marks:
            if mk == 0x31B:
                out += mk_horn(P, x1, (P.cap if upper else P.xh), (x0, y0, y1) if ch in "Oo" else None)
                continue
            if prev == 0x302 and mk in VIET_SIDE:
                a = P.nw * 0.24 * s
                sx = cx + VIET_SIDE[mk] * (a + P.nw * (0.13 if mk == 0x309 else 0.10) * s + _grow(P, 1.3) + _beside(P, mk))   # the larger hook sits a little further out
                mark = ABOVE[mk](P, sx, top - _h(P, s) - _gap(P) * 0.8 + _h(P, s) * 0.45, s * 0.85)
                parts.append(list(range(len(up), len(up) + len(mark))))
                up += _light(P, mark, 1.0) if mk == 0x309 else mark
                prev = mk
                continue
            prev = mk
            if mk == 0x30C and ch in CARON_VERT:
                out += mk_caronvert(P, _grow(P, 2.1 if ch == "t" else 1.1) + (46 * min(1.0, getattr(P, "bold", 0.0)) if ch == "d" else 0) + 100 * max(0.0, getattr(P, "bold", 0.0) - 1) + (x1 + P.nw * 0.12 if ch != "L" else x0 + P.capw * 0.30),
                                    (P.asc if ch != "L" else P.cap) - P.w, s)
            elif mk in ABOVE:
                if ch == "g":
                    top = P.xh + _gap(P)
                mark = ABOVE[mk](P, cx, top, s)
                parts.append(list(range(len(up), len(up) + len(mark))))
                up += _light(P, mark, 1.0) if mk == 0x309 else mark
                hm = 2 * max(P.nw * 0.13 * s, P.w * 1.6) if mk == 0x30A else _h(P, s)   # a ring is taller than _h
                top += hm + _gap(P) * 0.8 + _grow(P, 1.0)     # stacked marks stay apart when heavy
            elif mk == 0x327 and ch in COMMA_BELOW:
                if ch == "g":   # ģ: turned comma above
                    out += [S(cx - P.nw * 0.03, P.xh + P.W * 0.9).L(cx + P.nw * 0.07, P.xh + P.W * 0.9 + _h(P, 1))]
                else:
                    out += _shift(mk_commabelow(P, cx, 0, s), 0, -_grow(P))
            elif mk == 0x327:
                out += mk_cedilla(P, cx, 0, s)
            elif mk == 0x323 and ch == "y":
                out += _shift(mk_dotbelow(P, cx, 0, s), 90 * max(0.0, getattr(P, "bold", 0.0) - 1), -_grow(P))      # clear of the tail in ExtraBold
            elif mk in (0x326, 0x323, 0x32D, 0x331, 0x325, 0x330, 0x32E, 0x324):
                out += _shift(BELOW[mk](P, cx, 0, s), 0, -_grow(P))   # heavy: drop below-marks clear of the letter
            elif mk == 0x328:
                out += _light(P, mk_ogonek(P, _ogonek_x(P, ch, x0, x1), 0, s), 0.6)
            else:
                raise KeyError(hex(mk))
        return out + _fit(P, up, parts=parts), ls, rs
    return fn


def _register(uv, fn, base=None):
    n = name_of(uv)
    G[n] = (uv, fn)
    if base:
        COMPOSITE[n] = base
    else:
        SPECIAL.add(n)


RANGES = list(range(0xC0, 0x100)) + list(range(0x100, 0x180)) + list(range(0x180, 0x250)) + list(range(0x1E00, 0x1F00))
for uv in RANGES:
    d = unicodedata.normalize("NFD", chr(uv))
    if len(d) < 2 or d[0] not in G:
        continue
    marks = [ord(c) for c in d[1:]]
    if all(mk in ABOVE or mk in BELOW for mk in marks):
        _register(uv, _make(uv, d[0], marks), d[0])
        if all(mk in BELOW for mk in marks):
            BELOW_ONLY.add(name_of(uv))


# ---------------------------------------------------------------- new letters
def _strike(st, P, x0, x1, y):
    return st + [S(x0, y).L(x1, y)]


def tall_bar(P, x0, x1):
    """The bar of ħ đ ƀ ђ ћ: one height and one weight. Bold: it rises and takes half of the added weight, so the hole under it stays open."""
    y = P.asc - P.xh * 0.26 + _barlift(P)
    return _light(P, [S(x0, y).L(x1, y)], 0.5)


def _with(base, extra):
    def fn(P):
        st, ls, rs = G[base][1](P)
        return extra(P, st), ls, rs
    return fn


def o_slash(P, st):
    x0, y0, x1, y1 = _bounds(st)
    pad = P.nw * 0.06
    return st + [S(x0 + pad, y0 - pad).L(x1 - pad, y1 + pad)]


_register(0xF8, _with("o", o_slash))
_register(0xD8, _with("O", o_slash))
_register(0x111, _with("d", lambda P, st: st + tall_bar(P, _bounds(st)[2] - P.nw * 0.30, _bounds(st)[2] + P.nw * 0.16)))
_register(0x127, _with("h", lambda P, st: st + tall_bar(P, -P.nw * 0.16, P.nw * 0.30)))
_register(0x126, _with("H", lambda P, st: _strike(st, P, _bounds(st)[0] - P.nw * 0.14, _bounds(st)[2] + P.nw * 0.14,
                                                  P.cap * 0.76)))
for uv in (0x110, 0xD0):
    _register(uv, _with("D", lambda P, st: _strike(st, P, -P.nw * 0.16, P.capw * 0.36, P.cap * 0.5)))
_register(0x166, _with("T", lambda P, st: _strike(st, P, _bounds(st)[0] + P.capw * 0.30, _bounds(st)[2] - P.capw * 0.30, P.cap * 0.5)))
_register(0x167, _with("t", lambda P, st: _strike(st, P, -P.nw * 0.02, P.nw * 0.50,
          min(P.xh * 0.52, m(P)["X"] - _grow(P, 0.9) - P.W - g.clear(P)))))   # bold: below t's lowered bar, with a gap
_register(0x142, _with("l", lambda P, st: st + [S(-P.nw * 0.16, P.xh * 0.42).L(P.nw * 0.20, P.xh * 0.78)]))
_register(0x141, _with("L", lambda P, st: st + [S(-P.nw * 0.14, P.cap * 0.36).L(P.nw * 0.28, P.cap * 0.62)]))
_register(0x131, lambda P: (_base_strokes("i", P, True)[0], "S", "S"))
_register(0x140, _with("l", lambda P, st: st + [Dot(P.nw * 0.42 + 60 * max(0.0, getattr(P, "bold", 0.0) - 1), P.xh * 0.55, _dot_r(P))]))
_register(0x13F, _with("L", lambda P, st: st + [Dot(P.capw * 0.46, P.cap * 0.48, _dot_r(P))]))


def g_thorn(P):
    k = m(P)
    st, ls, rs = G["p"][1](P)
    return st + [S(0, k["X"]).L(0, k["A"])], "S", "R"


def g_Thorn(P):
    k = cm(P); pw = P.capw * 0.92
    return [S(0, k["B"]).L(0, k["C"]), g.cap_bowl(P, pw * 0.48, P.cap * 0.78, P.cap * 0.24, pw * 0.42)], "S", "R"


def g_germandbls(P):
    """ß: stem + arch into a small upper bowl, then an open lower bowl whose end stays clear of the stem."""
    k = m(P); rT = P.nw * 0.40
    yc = k["A"] + P.ov - rT
    s1 = S(0, k["B"]).L(0, yc).arc(rT, yc, rT, rT, 180, -60, P.n)
    xe, ye = rT + rT * 0.5, yc - rT * 0.866          # where the upper bowl ends (angle -60)
    bw = P.nw * 0.50
    ry = (ye - k["B"] + P.ov) / 2
    lo = S(xe, ye).arc(xe, ye - ry, bw, ry, 90, -105, P.n)
    return [s1, lo], "S", "R"


def g_eth(P):
    k = m(P)
    st, _, _ = G["o"][1](P)
    x0, y0, x1, y1 = _bounds(st)
    cx = (x0 + x1) / 2
    xs = x1 + P.w - min(P.w, 36)                       # bold: the stem is lighter than the bowl, and their outside edges run on
    stem = S(xs, k["cy"]).C(xs, P.xh * 0.95,   # starts on the bowl's own line, so no bump or trapped sliver inside
                cx + P.nw * 0.15, P.asc * 0.92, cx - P.nw * 0.10, k["A"])
    bar = S(cx - P.nw * 0.10, P.asc * 0.80).L(x1 + P.nw * 0.04, P.asc * 0.92)
    return st + _light(P, [stem, bar], 1.0), "R", "R"


def g_eng(P):
    k = m(P); rj = P.nw * 0.30; ry = P.xh * 0.24
    st, _, _ = G["n"][1](P)
    st = [x for x in st]
    st.append(S(P.nw, k["B"]).L(P.nw, k["D"] - P.ov + ry).arc(P.nw - rj, k["D"] - P.ov + ry, rj, ry, 0, -150, 2.0))
    return st, "S", "S"


def g_Eng(P):
    k = cm(P); rj = P.nw * 0.32; ry = P.xh * 0.24
    st, _, _ = G["N"][1](P)
    x1 = _bounds(st)[2] - P.w
    st.append(S(x1, k["B"]).L(x1, P.desc + P.w - P.ov + ry).arc(x1 - rj, P.desc + P.w - P.ov + ry, rj, ry, 0, -150, 2.0))
    return st, "S", "S"


def g_kgreenlandic(P):
    p2 = copy.copy(P); p2.cap = P.xh; p2.capw = P.nw * 1.0
    st, ls, rs = G["K"][1](p2)
    return st, ls, rs


def _pair(a, b, gap):
    def fn(P):
        sa, ls, _ = G[a][1](P)
        sb, _, rs = G[b][1](P)
        x1 = _bounds(sa)[2]
        x0 = _bounds(sb)[0]
        return sa + _shift(sb, x1 - x0 + gap(P)), ls, rs
    return fn


def g_ae(P):
    p2 = copy.copy(P); p2.a_foot = P.w + m(P)["ry"] * 0.36     # the a's stem ends inside the e's curve, with no foot of its own
    sa, ls, _ = G["a"][1](p2)
    se, _, rs = G["e"][1](P)
    xa = _bounds(sa)[2]                  # the a's right stem
    xe = _bounds(se)[0]                  # the e's left curve
    return sa + _shift(se, xa - xe), ls, rs


def g_oe(P):
    so, ls, _ = G["o"][1](P)
    se, _, rs = G["e"][1](P)
    xo = _bounds(so)[2]
    xe = _bounds(se)[0]
    return so + _shift(se, xo - xe), ls, rs


def g_AE(P):
    k = cm(P)
    sa, ls, _ = G["A"][1](P)
    x1 = _bounds(sa)[2]
    aw = x1 - _bounds(sa)[0]
    # A whose right leg stops at the top; E shares the apex
    st = [S(0, k["B"]).L(aw * 0.62, k["C"]), S(aw * 0.18, P.cap * 0.30).L(aw * 0.62, P.cap * 0.30)]
    ew = P.capw * 0.62
    xs = aw * 0.62
    st += [S(xs + ew, k["C"]).L(xs, k["C"]).L(xs, k["B"]).L(xs + ew, k["B"]), S(xs, P.cap * 0.52).L(xs + ew * 0.85, P.cap * 0.52)]
    return st, "D", "O"


def g_OE(P):
    k = cm(P)
    so, ls, _ = G["O"][1](P)
    x0, _, x1, _ = _bounds(so)
    xs = x1 - P.w - P.capw * 0.08
    # flatten: O plus an E whose stem stands just inside the O's right side
    ew = P.capw * 0.58
    st = so + [S(xs + ew, k["C"]).L(xs, k["C"]).L(xs, k["B"]).L(xs + ew, k["B"]),
               S(xs, P.cap * 0.52).L(xs + ew * 0.85, P.cap * 0.52)]
    return st, "R", "O"


def g_florin(P):
    k = m(P); rt = P.nw * 0.28; x0 = P.nw * 0.30; xs = x0 + rt * 0.4; r = max(rt * 0.6, P.w * 1.1)      # hooks wide enough for the stroke to turn
    s = S(*_se(xs + r, k["A"] + rt * 0.3 - r, r, r, math.radians(60), 2.0))
    s.arc(xs + r, k["A"] + rt * 0.3 - r, r, r, 60, 180, 2.0, join=False).L(xs, k["D"] + rt * 0.3 + r)
    s.arc(xs - r, k["D"] + rt * 0.3 + r, r, r, 0, -150, 2.0, join=False)
    return [s, S(0, k["X"]).L(x0 + P.nw * 0.45, k["X"])], "O", "O"


def _hook_top(P, x, y, right=True):
    r = P.nw * 0.18
    return S(x, y).arc(x + (r if right else -r), y, r, r * 1.1, 180 if right else 0, 60 if right else 120, 2.0)


_register(0x180, _with("b", lambda P, st: st + tall_bar(P, -P.nw * 0.16, P.nw * 0.30)))
_register(0x19E, _with("n", lambda P, st: st + [S(P.nw, P.w * 2).L(P.nw, m(P)["D"])]))
_register(0x181, _with("B", lambda P, st: st + [S(0, cm(P)["C"]).L(-P.capw * 0.22, cm(P)["C"] - P.cap * 0.10)]))
def _hook_on(st, r):
    """Hook that sets off from the upper end of C, G or c: up, over to the right and down. r is its size."""
    a = st[0].p.getPoint(0); x, y = a.x(), a.y()
    hook = S(x + r * 1.30, y + r * 0.95).C(x + r * 0.55, y + r * 1.45, x, y + r * 0.95, x, y)
    hook.p.addPath(st[0].p, skia.Path.AddPathMode.kExtend_AddPathMode)      # one stroke with the letter, so the corner between them is clean
    return [hook] + st[1:]


_register(0x187, _with("C", lambda P, st: _hook_on(st, P.capw * 0.22)))
_register(0x193, _with("G", lambda P, st: _hook_on(st, P.capw * 0.22)))
_register(0x1A4, _with("P", lambda P, st: st + [S(0, cm(P)["C"]).L(-P.capw * 0.22, cm(P)["C"] - P.cap * 0.10)]))
def _hook_tail(P, x, top, r):
    """Ɋ ɋ: a stem that ends in a wide open hook, rounder and higher than the foot of q, so the two stay apart."""
    y = m(P)["D"] - P.ov + r
    return S(x, top).L(x, y).arc(x + r, y, r, r, 180, 345, 2.0)


_register(0x24B, _with("q", lambda P, st: [_hook_tail(P, st[0].p.getPoint(0).x(), m(P)["X"], P.nw * 0.30)] + st[1:]))
_register(0x24A, lambda P: ([_hook_tail(P, P.capw, cm(P)["C"], P.capw * 0.24), g.bowl_left(P, P.capw, cm(P)["C"], cm(P)["B"], P.capw * 0.5)], "R", "O"))
_register(0x192, g_florin)

for uv, fn in [(0xFE, g_thorn), (0xDE, g_Thorn), (0xDF, g_germandbls), (0xF0, g_eth), (0x14B, g_eng),
               (0x14A, g_Eng), (0x138, g_kgreenlandic), (0xE6, g_ae), (0x153, g_oe), (0xC6, g_AE), (0x152, g_OE),
               (0x133, _pair("i", "j", lambda P: P.sb * 1.3)), (0x132, _pair("I", "J", lambda P: P.sb * 1.4))]:
    _register(uv, fn)


SIDE_ROOM = 16            # Vietnamese ế ồ: more room between the outer accent and a tall letter beside it. Narrow needs more (build_narrow.py)
SIDE_BY = {1: ("T", "V", "W", "Y", "I", "quotedblright"), -1: ("T", "V", "W", "Y", "F", "K", "I", "k", "l", "t", "quotedblleft")}      # after ế, before ồ


def side_kerns(kerns):
    """Kerning of its own for letters whose second accent reaches out sideways: (left, right, value)."""
    out = []
    for n, b in COMPOSITE.items():
        marks = [ord(c) for c in unicodedata.normalize("NFD", chr(G[n][0]))[1:]] if G[n][0] else []
        side = VIET_SIDE.get(marks[1]) if len(marks) == 2 and marks[0] == 0x302 else None
        for o in SIDE_BY.get(side, ()):
            pair, base = ((n, o), (b, o)) if side == 1 else ((o, n), (o, b))
            if o in G: out.append((*pair, kerns.get(base, 0) + SIDE_ROOM))
    return out


def kern_fea(kerns):
    """kern feature using classes, so accented letters share their base letter's kerning."""
    import features
    members = {}
    for n, b in COMPOSITE.items():
        members.setdefault(b, [b]).append(n)
    for n, b in features.KERN_LIKE.items():
        if n not in members.get(b, []):
            members.setdefault(b, [b]).append(n)
    cls = lambda x: "[" + " ".join(members[x]) + "]" if x in members else x
    own = {k: v for k, v in kerns.items() if k[0] in COMPOSITE}                        # ľ ť: pairs of their own (spacing.carons), before the classes
    lines = [f"  pos {a} {b} {v};" for a, b, v in side_kerns(kerns)] + [f"  pos {a} {b} {v};" for (a, b), v in own.items()] + [f"  pos {cls(a)} {cls(b)} {v};" for (a, b), v in kerns.items() if (a, b) not in own]
    return "feature kern {\n" + "\n".join(lines) + "\n} kern;\n"
