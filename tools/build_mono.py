"""Build Arbux Mono (variable wght, opsz and GRAD, upright and italic) from the Arbux Sans skeletons.

Every glyph sits centred in one fixed cell. Letters too wide for the cell (m w M W ш ж …) are
narrowed by squeezing the skeleton horizontally, so stroke weight stays the same. Mono-specific
forms: slashed zero, and i / j / l with a top-left tab (i also gets a foot) so i, l, 1 and I
stay distinct in code.
"""
import math
import os, sys
import unicodedata
sys.path.insert(0, os.path.dirname(__file__))
import skia
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.designspaceLib import DesignSpaceDocument, AxisDescriptor, SourceDescriptor, InstanceDescriptor
from fontTools import varLib
from glyphs import G as _G, GLYPH_ORDER as _ORDER, P, S, Dot, m, LINE_TOP, LINE_BOTTOM
from accents import _bounds
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
import features
import local_forms
import extras
from extras import WSCALE, wscale
import build_var as bv
import more_marks as mm
from more_grid import FIXED, GRID, UPRIGHT
from more_letters import NEW
from solid import Cut
import varstroke as vs

import accents
accents.box_all()                                # nothing rises above or sinks below the line box
G = {n: g for n, g in _G.items() if n not in local_forms.SANS_ONLY}
GLYPH_ORDER = [n for n in _ORDER if n in G or n not in _G]
from more_grid import CELL                       # 625, on whole pixels: the reason is there
MIN_SIDE = 0.10          # of the cell, each side
FAMILY = "Arbux Mono"
FEA = {}
RAW = {}


def root(name):
    """The plain letter of an accented one or of a Greek or Cyrillic twin."""
    while name in accents.COMPOSITE: name = accents.COMPOSITE[name]
    return name


def decomposed(name):
    """Letter and marks of a character, also of an alternate shape without a code of its own (aogonek.ss02)."""
    return unicodedata.normalize("NFD", chr(G[name][0] or G.get(name.split(".")[0], (32,))[0] or 32))


def marks(name, st, p):
    """How many strokes at the end of an accented letter are its marks, when they stand above or below it (or hang from it, as an ogonek does).
    0: a plain letter, or a mark beside the letter, such as a horn: then letter and mark share the width of the cell."""
    if name not in accents.COMPOSITE: return 0
    b = root(name); plain = mono_forms(b, G[b][1](p)[0], p); own = [s for s in plain if not isinstance(s, Dot)] if b in ("i", "j") and st and len(st) > len(plain) - 1 and not any(isinstance(s, Dot) and abs(s.x - plain[1].x) < 1 and abs(s.y - plain[1].y) < 1 for s in st) else plain
    n = len(st) - len(own)
    if n <= 0: return 0
    _, y0, _, y1 = _bounds(st[:len(own)]); tail = "\u0328" in decomposed(name)
    clear_ = lambda s: _bounds([s])[1] >= y1 - 1 or _bounds([s])[3] <= max(y0, p.w) + 1 or tail
    return n if all(clear_(s) for s in st[-n:]) else 0


def mono_forms(name, st, p):
    """Mono-only shapes. Wide letters get shallower middles, so squeezing them into the cell leaves
    open counters instead of a dark knot (M W m w). Accented letters and Greek and Cyrillic twins get the form of their
    plain letter (tools/qa_shapes.py checks it): its strokes come first in theirs."""
    full = name not in accents.COMPOSITE; name = root(name)
    k = m(p); tab = p.nw * 0.26
    if name in ("M", "W", "w"):
        pts = st[0].p.getPoints(st[0].p.countPoints())
        if name == "M" and len(pts) == 5:
            mid = (pts[2].x(), p.cap * 0.46)
        elif name in ("W", "w") and len(pts) == 5:
            top = p.cap if name == "W" else p.xh
            mid = (pts[2].x(), top * 0.60)
        else:
            return st
        s0 = S(pts[0].x(), pts[0].y()).L(pts[1].x(), pts[1].y()).L(*mid).L(pts[3].x(), pts[3].y()).L(pts[4].x(), pts[4].y())
        return [s0] + st[1:]
    if name == "m" or name in local_forms.AS_M:
        p2 = P(**dict(p.__dict__)); p2.arch_ya = p.arch_ya + 0.08     # arches branch higher: rounder, more open counters
        return G[name][1](p2)[0] + st[len(G[name][1](p)[0]):]
    if name in ("i", "dotlessi"):
        feet = [S(-tab, k["X"]).L(0, k["X"]), S(-tab, k["B"]).L(tab, k["B"])]
        return st + feet if full else st[:1] + feet + st[1:]
    if name in ("j", "uni0237"):
        return st + [S(-tab, k["X"]).L(0, k["X"])] if full else st[:1] + [S(-tab, k["X"]).L(0, k["X"])] + st[1:]
    if name == "l":
        return st + [S(-tab, k["A"]).L(0, k["A"])] if full else st[:1] + [S(-tab, k["A"]).L(0, k["A"])] + st[1:]
    return st


def squeeze(strokes, sx, x0):
    mt = skia.Matrix(); mt.setScale(sx, 1, x0, 0)
    out = []
    for s in strokes:
        if isinstance(s, Dot):
            out.append(Dot(x0 + (s.x - x0) * sx, s.y, s.r))
        else:
            s.p.transform(mt); out.append(s)
    return out


BY_CODE = {u: n for n, (u, _) in G.items() if u is not None}


def thinner(st, f, W, base):
    """A squeezed glyph keeps its stroke, so its gaps shrink; above Regular, the added weight shrinks with the squeeze too, or heavy æ œ Ä Ы …
    fill in (tools/qa_separation.py). Regular and lighter unchanged."""
    if W <= base: return W, st
    sw = base + (W - base) * math.ceil(f ** 1.5 * 4) / 4      # in 1/4 steps, so stems and dots stay shared (slim.py)
    return sw, [Dot(d.x, d.y, d.r * sw / W) if isinstance(d, Dot) else d for d in st]      # dots slim with it


def full_height(name, st, p, lost):
    """A letter drawn with a thinner stroke than planned ends `lost` units short at its feet and at its top. Stretch its
    centre lines so that it stands on the baseline and reaches its line again. Accents move along, by no more than that."""
    u = G[name.split(".")[0]][0] if name.split(".")[0] in G else None
    if u is None or unicodedata.category(chr(u)) not in ("Lu", "Ll", "Lt", "Lo", "Nd"):
        return st
    base = ord(unicodedata.normalize("NFD", chr(u))[0])
    plain = BY_CODE.get(base, name)
    _, y0, _, y1 = _bounds(mono_forms(plain, G[plain][1](p)[0], p))
    y0 = max(y0, p.W / 2) if y1 > p.W else y0                  # a tail below the line keeps its place
    if y1 - y0 < p.xh / 3:                                      # a small raised letter or a dash
        return st
    k = (y1 - y0 + 2 * lost) / (y1 - y0); mid = (y0 + y1) / 2
    mt = skia.Matrix(); mt.setScale(1, k, 0, mid)
    out = []
    for s in st:
        _, b, _, t = _bounds([s])
        up = lost if b >= y1 else -lost if t <= y0 else None      # an accent of its own keeps its shape
        if isinstance(s, Dot):
            out.append(Dot(s.x, s.y + up if up else mid + (s.y - mid) * k, s.r))
        else:
            s.p.transform(skia.Matrix.Translate(0, up) if up else mt)
            if plain in FOOT and b < -p.xh / 6: s.p = shorter(s.p, (b - lost) / _bounds([s])[1])
            out.append(s)
    return out


FOOT = {"q", "uni051B"}      # q ԛ: the stretch would carry their long foot past the line for tails


def shorter(path, k):
    """A path with everything below the baseline k times as deep. For a stem that crosses the baseline upright, so it gets no bend there."""
    out = skia.Path(); f = lambda q: skia.Point(q.x(), q.y() * k if q.y() < 0 else q.y())
    for verb, q in path:
        q = [f(v) for v in q]
        if verb == skia.Path.kMove_Verb: out.moveTo(q[0])
        elif verb == skia.Path.kLine_Verb: out.lineTo(q[1])
        elif verb == skia.Path.kQuad_Verb: out.quadTo(q[1], q[2])
        elif verb == skia.Path.kCubic_Verb: out.cubicTo(q[1], q[2], q[3])
        else: raise ValueError(f"a stem with a foot has no {verb}")
    return out


# Strokes in ExtraBold, thinnest and thickest. Capitals had 98 to 128, so words looked patchy (Roger, 2026-12-30: "Nearly even"). Since 2026-12-31 small
# letters and figures too: "Everything 112, m and w 104". Letters with more strokes than these (æ щ ж …) stay as thin as their gaps need.
EVEN = (104, 112)
EVERYDAY = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789ßþðøØÞ")
EVERYDAY |= set("абвгдеёзийклмнопрстухцчьэяіїјѕһүұґєАБВГДЕЁЗИЙКЛМНОПРСТУХЦЧЬЭЯІЇЈЅҺҮҐЄԚԜԛԝαβγδεζηθικλμνξοπρσςτυχΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΧΩϹϲϳӀӏԁ")
FRACTIONS = {features.name_of(u) for u in (0xBC, 0xBD, 0xBE, *range(0x2150, 0x215F), 0x2189)}
CROWDED = {name for name, (u, _) in _G.items() if u and chr(u) in "mwMWмМΜԝԜды"}

# Three dashes that can be told apart in a cell (Roger, 2026-12-31, "Three clear lengths"); – and — were both as wide as the cell allows
DASHES = {**dict.fromkeys(("hyphen", "uni00AD", "uni2010", "uni2011"), 330), **dict.fromkeys(("endash", "uni2012"), 460), **dict.fromkeys(("emdash", "uni2015"), 585)}


def capital(name):
    u = (G.get(name) or G.get(name.split(".")[0]) or (None,))[0]
    return u is not None and u < 0x2000 and unicodedata.category(chr(u)) == "Lu"


def line_room(name, st, W):
    """Widest a glyph's centre lines may be: the cell less its sides and one stroke. Characters of the wide Unicode coverage
    count the stroke they are really drawn with. Solid pictures (tools/solid.py) have none: they are finished outlines, as large in every weight."""
    if all(isinstance(s, Cut) for s in st):
        W = 0
    elif name.split(".")[0] in NEW or name == "perthousand":
        W *= wscale(name, W, mono=True)
    return room_for(name) - W


def cells(name):
    """Width of a glyph: one cell, or two for a full-width character."""
    return round(CELL * 2 * FIXED[name][0]) if name in FIXED else CELL


def room_for(name):
    return cells(name) - 2 * MIN_SIDE * CELL


def fitted(name, st, p, W, base):
    """Fit a glyph into its cell: (strokes, stroke width, the glyph whose stroke scale it takes). `base` is Regular's stroke.

    An accented letter keeps the width and weight of its plain letter, and an accent its size (tools/qa_shapes.py). Only an
    accent that is wider than the cell itself is squeezed, on its own."""
    nm = marks(name, st, p); own, st = (st[-nm:], st[:-nm]) if nm else ([], st); like = root(name) if nm else name
    x0, _, x1, _ = _bounds(st)
    sw = W; f = 1
    if name.split(".")[0] in DASHES:
        return squeeze(st, (DASHES[name.split(".")[0]] - W) / (x1 - x0), x0), W, name
    room = line_room(like, st, W)
    if x1 - x0 > room and name not in GRID and name not in mm.MARKS and FIXED.get(name, (1, 0.5))[1] is not None:
        f = room / (x1 - x0)
        st = squeeze(st, f, x0)
        if name not in FRACTIONS: sw, st = thinner(st, f, W, base)      # theirs is set in tools/extras.py
    everyday = like in G and chr(G[like][0] or 0) in EVERYDAY
    if (capital(like) or everyday) and W > base and not any(isinstance(s, Cut) for s in st):
        lo, hi = (base + (W - base) * (v - 72) / (EVEN[1] - 72) for v in EVEN); was = sw
        sw = min(hi, max(sw, (lo if like in CROWDED else hi) if everyday else min(lo, sw + (W - base) * 6 / 56)))
        st = [Dot(d.x, d.y, d.r * sw / was) if isinstance(d, Dot) else d for d in st]
    if sw != W: st = full_height(like, st, p, (W - sw) * wscale(like, W, mono=True) / 2)
    if not nm: return st, sw, name
    tail = "\u0328" in decomposed(name)
    for low in (False, True):
        g = [s for s in own if (_bounds([s])[1] < p.xh / 2) == low]
        if not g: continue
        a, _, b, _ = _bounds(g); at = g[0].p.getPoint(0).x() if tail and low else (a + b) / 2; lw = W; q = 1
        if b - a > p.mono_room - W:                                  # the accent alone is wider than the cell
            q = (p.mono_room - W) / (b - a); lw, g = thinner(squeeze(g, q, at), q, W, base)
        g = accents._shift(g, (at - x0) * (f - 1))
        for s in g:
            if isinstance(s, S): s.wf *= lw * wscale(name, lw, mono=True) / (sw * wscale(like, sw, mono=True))
        st = st + g
    return st, sw, like


def broad(name):
    """Is this one of the crowded signs of tools/calm_mono.txt? They are drawn for the broad pen of Arbux Sans and then get their own thinner stroke.
    Drawn for the lighter pen of Mono, their parts would move towards each other. Letters keep the size of the letters beside them."""
    return (name in extras.CALM_MONO and name not in FRACTIONS and not capital(name) and root(name) == name
            and chr(G[name.split(".")[0]][0] or 0) not in EVERYDAY)


def master(wght, opsz, italic=False, grade=0):
    at = (wght, opsz, grade) if grade else (wght, opsz); thin = round(bv.GRADE * grade / 100)
    W = bv.MONO_WGHT[wght] + bv.small_add(wght, opsz, bv.MONO_WGHT) + thin
    wp = bv.weight_params(bv.MONO_WGHT[wght], bv.MONO_WGHT[800])
    if "xh" in bv.MONO_OPSZ[opsz]:
        wp["xh"] = bv.MONO_OPSZ[opsz]["xh"] + (wp["xh"] - bv.AIRYK["xh"])
    p = P(**dict(bv.AIRYK, **dict(bv.MONO_OPSZ[opsz], **wp), W=W, air=bv.small_air(wght, opsz, bv.MONO_WGHT), zero="slash", mono_room=CELL * (1 - 2 * MIN_SIDE), **(bv.ITALIC if italic else {})))
    p_own, W_own = p, W; W_broad = bv.WGHT[wght] + thin
    p_broad = P(**dict(bv.AIRYK, **bv.weight_params(W_broad), W=W_broad, zero="slash", mono_room=p.mono_room, **(bv.ITALIC if italic else {})))
    glyphs, metrics, cmap = {}, {}, {0x20: "space"}
    glyphs[".notdef"] = bv.missing_box(); metrics[".notdef"] = (CELL, 50)
    glyphs["space"] = TTGlyphPen(None).glyph(); metrics["space"] = (CELL, 0)
    anchors, mark_box, middle = {}, {}, {}
    takes_accents = set(mm.bases()); still = bv.still_glyphs()
    for name, (uni, fn) in sorted(G.items(), key=lambda g: g[0] in accents.COMPOSITE):      # plain letters first
        p, W = (p_broad, W_broad) if wght > 400 and opsz >= 16 and broad(name) else (p_own, W_own)
        st = mono_forms(name, fn(p)[0], p)
        if not st:                                                # the blank braille cell
            glyphs[name] = TTGlyphPen(None).glyph(); metrics[name] = (CELL, 0); cmap[uni] = name
            RAW.setdefault(italic, {}).setdefault(at, {})[name] = ([], [], [])
            continue
        st, sw, scale_as = fitted(name, st, p, W, bv.MONO_WGHT[400] + bv.WADD[opsz] + thin)
        if name in takes_accents:
            anchors[name] = bv.anchor(st, p, name)
        lean = italic and name not in GRID and name not in UPRIGHT
        if lean:
            st = bv.slant(st, p)
        aw = sw * wscale(scale_as, sw, mono=True); R = bv.corner(aw) if wght > 400 else aw
        cs = vs.planned(("mono", italic, name), st, aw, regular=R, slant=bv.SLANT if lean else 0)
        bx0, by0, bx1, by1 = vs.bounds(cs)
        side = FIXED.get(name, (1, 0.5))[1]
        dx = cells(name) / 2 if side is None else cells(name) * side - (bx1 - bx0) / 2 - bx0
        if lean and side is not None: dx += bv.lean_aside(cs, p, name in still)  # stand where the upright letter stands, not centred by its leaning top
        if scale_as != name:
            dx = middle.get(scale_as, dx)                       # the letter stands where its plain letter stands, whatever its accent
        middle[name] = dx
        if name in GRID:
            dx = 0
        elif name in mm.MARKS:
            dx = mm.default_dx(name, CELL); mark_box[name] = (bx0, by0, bx1, by1)
        if name in anchors:
            anchors[name] = (*anchors[name], dx)
        pen = TTGlyphPen(None)
        vs.draw(cs, pen, dx=dx, nd=5)                           # unrounded: kept for slim.py
        RAW.setdefault(italic, {}).setdefault(at, {})[name] = (list(pen.points), list(pen.endPts), list(pen.types))
        g = pen.glyph(); g.flags[0] |= 0x40
        glyphs[name] = g
        metrics[name] = (0 if name in mm.MARKS else cells(name), round(bx0 + dx))
        if uni is not None:
            cmap[uni] = name
    p = p_own
    for name, (uni, wf) in features.SPACES.items():
        glyphs[name] = TTGlyphPen(None).glyph()
        metrics[name] = (0 if name in features.ZERO_WIDTH else 2 * CELL if uni == 0x3000 else CELL, 0)
        cmap[uni] = name
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(GLYPH_ORDER)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    for n, g in glyphs.items():
        g.recalcBounds(fb.font["glyf"])
        if g.numberOfContours:   # side bearing = glyf xMin (control points included), or renderers shift the glyph
            metrics[n] = (metrics[n][0], g.xMin)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=LINE_TOP, descent=LINE_BOTTOM)
    fb.setupNameTable({"familyName": FAMILY, "styleName": "Italic" if italic else "Regular",
                       "copyright": "Copyright 2026 The Arbux Font Project Authors (https://github.com/rogerbucks/arbux-font)",
                       "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
                       "licenseInfoURL": "https://openfontlicense.org"})
    fb.setupOS2(version=4, sTypoAscender=LINE_TOP, sTypoDescender=LINE_BOTTOM, sTypoLineGap=0, usWinAscent=1000, usWinDescent=300,
                sxHeight=round(p.xh), sCapHeight=p.cap, usWeightClass=400, fsSelection=0x81 if italic else 0xC0)
    fb.font["OS/2"].panose.bFamilyType = 2
    fb.font["OS/2"].panose.bProportion = 9      # monospaced
    fb.setupPost(isFixedPitch=1, italicAngle=-bv.SLANT if italic else 0)
    bv.lines(fb.font, W, p.xh)
    fb.setupHead(unitsPerEm=1000, macStyle=2 if italic else 0)
    fea = features.gsub_fea(GLYPH_ORDER, mono=True) + mm.ccmp_fea(GLYPH_ORDER) + mm.note_fea(GLYPH_ORDER)
    fea += mm.mark_fea(anchors, mark_box, p, mm.default_dx("", CELL), bv.slant_x(p) if italic else lambda x, y: x)
    addOpenTypeFeaturesFromString(fb.font, fea); mm.mark_classes(fb.font)
    FEA[(italic, *at)] = fea
    path = f"{bv.OUT}/masters/ArbuxMono{'-Italic' if italic else ''}-{bv.place(at)}.ttf"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fb.save(path)
    open(path[:-4] + ".fea", "w").write(FEA[(italic, *at)])
    return path


def main(italic=False):
    ds = DesignSpaceDocument()
    for tag, name, lo, df, hi in bv.AXES:
        a = AxisDescriptor(); a.tag, a.name, a.minimum, a.default, a.maximum = tag, name, lo, df, hi
        ds.addAxis(a)
    for wg in bv.MONO_WGHT:
        for oz in (16, 10, 5):        # fixed cell: no display-size spacing master
            s = SourceDescriptor(); s.path = master(wg, oz, italic)
            s.location = {"Weight": wg, "Optical size": oz}
            ds.addSource(s)
    s = SourceDescriptor(); s.path = master(400, 16, italic, bv.THINNEST); s.location = {"Weight": 400, "Optical size": 16, "Grade": bv.THINNEST}
    ds.addSource(s)
    for wg, sty in [(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"),
                    (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]:
        i = InstanceDescriptor(); i.familyName = FAMILY
        i.styleName = ("Italic" if sty == "Regular" else sty + " Italic") if italic else sty
        i.location = {"Weight": wg, "Optical size": 16}
        ds.addInstance(i)
    base = f"{bv.OUT}/ArbuxMono{'-Italic' if italic else ''}[opsz,wght]"
    vf, _, _ = varLib.build(ds)
    bv.add_stat(vf, italic)
    bv.finalize(vf, FAMILY, "Italic" if italic else "Regular")
    os.makedirs(f"{bv.OUT}/unslimmed", exist_ok=True)
    unslimmed = f"{bv.OUT}/unslimmed/{os.path.basename(base)}.ttf"     # before slimming (static fonts start here)
    vf.save(unslimmed)
    import slim
    size, info = slim.slim(unslimmed, RAW[italic], f"{bv.OUT}/masters/ArbuxMono{'-Italic' if italic else ''}-%s.ttf",
                           base + ".woff2", base + ".ttf")
    import webfonts
    parts = webfonts.variable(base + ".ttf", base + ".woff2")      # the everyday file and one per group
    print("slim woff2:", os.path.basename(base), size // 1024, "KB, split into", " + ".join(str(n // 1024) for n in parts), "KB", info)
    print("mono:", base + ".ttf")


if __name__ == "__main__":
    main(False)
    main(True)
