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
CELL = 620
MIN_SIDE = 0.10          # of the cell, each side
FAMILY = "Arbux Mono"
FEA = {}
RAW = {}


def mono_forms(name, st, p):
    """Mono-only shapes. Wide letters get shallower middles, so squeezing them into the cell leaves
    open counters instead of a dark knot (M W m w)."""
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
        return G[name][1](p2)[0]
    if name in ("i", "dotlessi"):
        return st + [S(-tab, k["X"]).L(0, k["X"]), S(-tab, k["B"]).L(tab, k["B"])]
    if name in ("j", "uni0237"):
        return st + [S(-tab, k["X"]).L(0, k["X"])]
    if name == "l":
        return st + [S(-tab, k["A"]).L(0, k["A"])]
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
            s.p.transform(skia.Matrix.Translate(0, up) if up else mt); out.append(s)
    return out


def line_room(name, st, W):
    """Widest a glyph's centre lines may be: the cell less its sides and one stroke. Characters of the wide Unicode coverage
    count the stroke they are really drawn with, and solid pictures have none, so those stay the same at every weight."""
    if all(isinstance(s, Cut) for s in st):
        W = 0
    elif name.split(".")[0] in NEW:
        W *= wscale(name, W, mono=True)
    return room_for(name) - W


def cells(name):
    """Width of a glyph: one cell, or two for a full-width character."""
    return round(CELL * 2 * FIXED[name][0]) if name in FIXED else CELL


def room_for(name):
    return cells(name) - 2 * MIN_SIDE * CELL


def master(wght, opsz, italic=False, grade=0):
    at = (wght, opsz, grade) if grade else (wght, opsz); thin = round(bv.GRADE * grade / 100)
    W = bv.MONO_WGHT[wght] + bv.WADD[opsz] + thin
    wp = bv.weight_params(bv.MONO_WGHT[wght])
    if "xh" in bv.MONO_OPSZ[opsz]:
        wp["xh"] = bv.MONO_OPSZ[opsz]["xh"] + (wp["xh"] - bv.AIRYK["xh"])
    p = P(**dict(bv.AIRYK, **dict(bv.MONO_OPSZ[opsz], **wp), W=W, zero="slash", mono_room=CELL * (1 - 2 * MIN_SIDE), **(bv.ITALIC if italic else {})))
    glyphs, metrics, cmap = {}, {}, {0x20: "space"}
    glyphs[".notdef"] = bv.missing_box(); metrics[".notdef"] = (CELL, 50)
    glyphs["space"] = TTGlyphPen(None).glyph(); metrics["space"] = (CELL, 0)
    anchors, mark_box = {}, {}
    takes_accents = set(mm.bases())
    for name, (uni, fn) in G.items():
        st = mono_forms(name, fn(p)[0], p)
        if not st:                                                # the blank braille cell
            glyphs[name] = TTGlyphPen(None).glyph(); metrics[name] = (CELL, 0); cmap[uni] = name
            RAW.setdefault(italic, {}).setdefault(at, {})[name] = ([], [], [])
            continue
        x0, _, x1, _ = _bounds(st)
        sw = W
        placed = name in GRID or name in mm.MARKS
        room = line_room(name, st, W)
        if x1 - x0 > room and not placed and FIXED.get(name, (1, 0.5))[1] is not None:
            f = room / (x1 - x0)
            st = squeeze(st, f, x0)
            # A squeezed glyph keeps its stroke, so its gaps shrink; above Regular, the added weight shrinks with
            # the squeeze too, or heavy æ œ Ä Ы … fill in (tools/qa_separation.py). Regular and lighter unchanged.
            base = bv.MONO_WGHT[400] + bv.WADD[opsz] + thin
            if W > base:
                q = math.ceil(f ** 1.5 * 4) / 4            # in 1/4 steps, so stems and dots stay shared (slim.py)
                sw = base + (W - base) * q
                st = [Dot(d.x, d.y, d.r * sw / W) if isinstance(d, Dot) else d for d in st]   # dots slim with it
                st = full_height(name, st, p, (W - sw) * wscale(name, W, mono=True) / 2)
            if features.tailed(name, italic) and name in accents.COMPOSITE:      # the tail takes room from the a, not from its accents: a narrower breve fills in
                mid = x0 + (p.nw * 0.52 - x0) * f
                for i, s in enumerate(st):
                    _, b, _, t = _bounds([s])
                    if b >= p.xh or t <= 0:
                        st[i] = squeeze([s], 1 / f, mid)[0]
        if name in takes_accents:
            anchors[name] = bv.anchor(st, p, name)
        lean = italic and name not in GRID and name not in UPRIGHT
        if lean:
            st = bv.slant(st, p)
        R = (bv.CORNER_W if wght > 400 else bv.MONO_WGHT[400]) + bv.WADD[opsz] + thin
        cs = vs.planned(("mono", italic, name), st, sw * wscale(name, sw, mono=True),
                        regular=R * wscale(name, R, mono=True), slant=bv.SLANT if lean else 0)
        bx0, by0, bx1, by1 = vs.bounds(cs)
        side = FIXED.get(name, (1, 0.5))[1]
        dx = cells(name) / 2 if side is None else cells(name) * side - (bx1 - bx0) / 2 - bx0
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
