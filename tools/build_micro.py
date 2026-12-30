"""Build Arbux Micro: a pixel-grid font for crisp text at 4-6pt (8px) on standard screens.

The Arbux Micro (opsz 5) skeletons are drawn with a one-pixel stroke on an 8-pixel em
(cap 6 px, x-height 5 px, descender 2 px) and snapped to whole pixels. Each lit pixel run
becomes a rectangle, so at 8px (and 16, 24 …) every edge lands on the pixel grid.
Use it at exactly 8px, or whole multiples.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import skia
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
import glyphs as _glyphs
from glyphs import P
from more_letters import NEW
from skeleton import stroke_to_path
import build_var as bv
import features
import local_forms
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

# The tiny pixel font keeps the first character set: the later, wider Unicode coverage is too detailed for 5 pixels
G = {n: g for n, g in _glyphs.G.items() if n.split(".")[0] not in NEW and not n.endswith((".bg", ".acute", ".ss02")) and n not in local_forms.SANS_ONLY}
GLYPH_ORDER = [n for n in _glyphs.GLYPH_ORDER if n in G or n not in _glyphs.G]

PX = 125                 # font units per pixel (UPM 1000 = 8 px)
OUT = bv.OUT


def _snap(v):
    return (np.floor(v / PX) + 0.5) * PX


def snap(strokes):
    """Move every skeleton point to a pixel centre, so 1-px strokes light whole pixels."""
    from skeleton import Dot
    out = []
    for s in strokes:
        if isinstance(s, Dot):
            out.append(Dot(_snap(s.x), _snap(s.y), max(s.r, PX * 0.6)))
            continue
        q = skia.Path()
        it = skia.Path.Iter(s.p, False)
        while True:
            verb, pts = it.next()
            if verb == skia.Path.kDone_Verb:
                break
            P_ = [(_snap(t.x()), _snap(t.y())) for t in pts]
            if verb == skia.Path.kMove_Verb:
                q.moveTo(*P_[0])
            elif verb == skia.Path.kLine_Verb:
                q.lineTo(*P_[1])
            elif verb == skia.Path.kQuad_Verb:
                q.quadTo(*P_[1], *P_[2])
            elif verb == skia.Path.kCubic_Verb:
                q.cubicTo(*P_[1], *P_[2], *P_[3])
            elif verb == skia.Path.kClose_Verb:
                q.close()
        s.p = q
        out.append(s)
    return out


def bitmap(strokes, W, ss=8):
    """Rasterise strokes at 1 px = PX units with ss x ss supersampling, threshold at half coverage."""
    paths = stroke_to_path(strokes, W)
    if not paths:
        return None, 0, 0
    b = skia.Rect.MakeEmpty()
    for q in paths:
        b.join(q.computeTightBounds())
    x0 = int(np.floor(b.left() / PX)) - 1; x1 = int(np.ceil(b.right() / PX)) + 1
    y0 = int(np.floor(b.top() / PX)) - 1; y1 = int(np.ceil(b.bottom() / PX)) + 1
    w, h = (x1 - x0) * ss, (y1 - y0) * ss
    if w <= 0 or h <= 0:
        return None, x0, y0
    surf = skia.Surface(w, h)
    c = surf.getCanvas(); c.clear(skia.ColorBLACK)
    c.scale(ss / PX, ss / PX); c.translate(-x0 * PX, -y0 * PX)
    paint = skia.Paint(Color=skia.ColorWHITE, AntiAlias=True)
    for q in paths:
        c.drawPath(q, paint)
    img = surf.makeImageSnapshot().toarray()[:, :, 0].astype(np.float32) / 255
    cov = img.reshape(y1 - y0, ss, x1 - x0, ss).mean(axis=(1, 3))
    return cov > 0.5, x0, y0


# Hand-drawn pixels for letters the automatic rasteriser muddles at 8px (e and a looked like 8, 0 like D …).
# name -> (y of the top row, rows from top to bottom). x-height 5 rows (y 0-4), caps 6 (0-5), descender y -1, -2.
PIX = {
    "a": (4, [".###.", "....#", ".####", "#...#", ".####"]),
    "e": (4, [".###.", "#...#", "#####", "#....", ".###."]),
    "s": (4, [".####", "#....", ".###.", "....#", "####."]),
    "g": (4, [".####", "#...#", "#...#", "#...#", ".####", "....#", ".###."]),
    "f": (5, ["..##", ".#..", "####", ".#..", ".#..", ".#.."]),
    "zero": (5, [".##.", "#..#", "#.##", "##.#", "#..#", ".##."]),
    "four": (5, ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#."]),
    "percent": (5, ["##...#", "##..#.", "...#..", "..#...", ".#..##", "#...##"]),
    "germandbls": (5, [".##.", "#..#", "#.#.", "#..#", "#..#", "#.#."]),
    "uni1E9E": (5, ["####", "#..#", "#.#.", "#..#", "#..#", "#.#."]),
    "D": (5, ["####.", "#...#", "#...#", "#...#", "#...#", "####."]),
    "I": (5, ["###", ".#.", ".#.", ".#.", ".#.", "###"]),                    # both serifs: with the left ones only it read as J or ]
    "ae": (4, [".##.##.", "...#..#", ".######", "#..#...", ".##.###"]),
    "oslash": (4, [".####", "#..##", "#.#.#", "##..#", "####."]),
    "SF100000": (2, ["###"]),                                                  # ─ (too thin for the rasteriser)
    "hidden": (5, ["####", "#..#", "#..#", "#..#", "#..#", "####"]),
    "uni03B5": (4, [".###", "#...", ".##.", "#...", ".###"]),
    # Signs: the rasteriser filled their small gaps, so * " © read as lumps (review of 0.600, 2026-12-29). + and × share a middle (y 2) with - and =.
    "exclam": (5, ["#", "#", "#", "#", ".", "#"]),
    "question": (5, [".##.", "#..#", "...#", "..#.", "....", "..#."]),
    "exclamdown": (3, ["#", ".", "#", "#", "#", "#"]),
    "questiondown": (3, [".#..", "....", ".#..", "#...", "#..#", ".##."]),
    "quotedbl": (5, ["#.#", "#.#"]),
    "numbersign": (5, [".#.#.", "#####", ".#.#.", ".#.#.", "#####", ".#.#."]),
    "dollar": (6, ["..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."]),
    "ampersand": (5, [".##..", "#..#.", ".##..", "#.#.#", "#..#.", ".##.#"]),
    "asterisk": (5, ["..#..", "#.#.#", ".###.", "#.#.#", "..#.."]),
    "multiply": (3, ["#.#", ".#.", "#.#"]),
    "divide": (4, ["..#..", ".....", "#####", ".....", "..#.."]),
    "plusminus": (4, [".#.", "###", ".#.", "...", "###"]),
    "less": (4, ["..#", ".#.", "#..", ".#.", "..#"]),
    "greater": (4, ["#..", ".#.", "..#", ".#.", "#.."]),
    "at": (5, [".####.", "#....#", "#.##.#", "#.##.#", "#.###.", "#.....", ".####."]),
    "parenleft": (6, ["..#", ".#.", "#..", "#..", "#..", "#..", "#..", ".#.", "..#"]),
    "parenright": (6, ["#..", ".#.", "..#", "..#", "..#", "..#", "..#", ".#.", "#.."]),
    "braceleft": (6, ["..#", ".#.", ".#.", ".#.", "#..", ".#.", ".#.", ".#.", "..#"]),
    "braceright": (6, ["#..", ".#.", ".#.", ".#.", "..#", ".#.", ".#.", ".#.", "#.."]),
    "asciitilde": (3, [".#.#", "#.#."]),
    "grave": (6, ["#.", ".#"]),
    "sterling": (5, ["..##.", ".#..#", ".#...", "####.", ".#...", "#####"]),
    "Euro": (5, ["..###", ".#...", "####.", ".#...", "####.", "..###"]),
    "yen": (5, ["#...#", ".#.#.", "#####", "..#..", "#####", "..#.."]),
    "copyright": (5, ["..###..", ".#...#.", "#..##.#", "#.#...#", "#..##.#", ".#...#.", "..###.."]),
    "registered": (5, ["..###..", ".#...#.", "#.##..#", "#.##..#", "#.#.#.#", ".#...#.", "..###.."]),
    "trademark": (5, ["###.#...#", ".#..##.##", ".#..#.#.#"]),
    "degree": (5, [".#.", "#.#", ".#."]),
    "quoteleft": (6, [".#", "#.", "##"]),
    "quoteright": (6, ["##", ".#", "#."]),
    "quotedblleft": (6, [".#..#", "#..#.", "##.##"]),
    "quotedblright": (6, ["##.##", ".#..#", "#..#."]),
    "bullet": (3, ["###", "###", "###"]),
    "ellipsis": (0, ["#.#.#"]),
    "guillemotleft": (4, ["..#..#", ".#..#.", "#..#..", ".#..#.", "..#..#"]),
    "guillemotright": (4, ["#..#..", ".#..#.", "..#..#", ".#..#.", "#..#.."]),
    "onequarter": (5, ["#....#...", "#...#....", "#..#.....", "..#..#.#.", ".#...###.", "#......#."]),
    "onehalf": (5, ["#.....#....", "#....#.....", "#...#..##..", "#..#.....#.", "..#.....#..", ".#.....###."]),
    "threequarters": (5, ["###...#...", ".##..#....", "###.#.....", "...#..#.#.", "..#...###.", ".#......#."]),
    "uni00B9": (5, [".#", "##", ".#", ".#"]),
    "uni00B2": (5, ["##.", "..#", ".#.", "###"]),
    "uni00B3": (5, ["###", ".##", "..#", "###"]),
    "ordfeminine": (5, [".##", "#.#", ".##", "...", "###"]),
    "ordmasculine": (5, [".#.", "#.#", ".#.", "...", "###"]),
    "arrowleft": (4, ["..#..", ".#...", "#####", ".#...", "..#.."]),
    "arrowright": (4, ["..#..", "...#.", "#####", "...#.", "..#.."]),
    "arrowup": (4, ["..#..", ".###.", "#.#.#", "..#..", "..#.."]),
    "arrowdown": (4, ["..#..", "..#..", "#.#.#", ".###.", "..#.."]),
}


def _raster(strokes, W):
    bm, x0, y0 = bitmap(snap(strokes), W)
    if bm is None:
        return set()
    return {(x0 + c, y0 + r) for r, c in zip(*np.nonzero(bm))}


def _pix_set(name, dx=0):
    top, rows = PIX[name]
    return {(dx + c, top - r) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}


def pixels(name, fn, p):
    """Lit pixels of a glyph: hand-drawn where PIX has it (also under accents on those letters), else rasterised."""
    from accents import COMPOSITE
    if name in PIX:
        return _pix_set(name)
    base = COMPOSITE.get(name)
    st = fn(p)[0]
    if base in PIX:
        nb = len(G[base][1](p)[0])
        own = _raster(st[:nb], p.W)
        dx = min(x for x, y in own) if own else 0
        return _pix_set(base, dx) | _raster(st[nb:], p.W)
    return _raster(st, p.W)


def main():
    p = P(**dict(bv.AIRYK, W=PX * 0.80, xh=5 * PX, cap=6 * PX, asc=6.4 * PX, desc=-2 * PX, ov=0,
                 nw=round(bv.AIRYK["nw"] * 1.26), capw=round(bv.AIRYK["capw"] * 1.18), a_form="double"))      # its pixel a is the printed one
    glyphs, metrics, cmap = {}, {}, {0x20: "space"}
    glyphs[".notdef"] = bv.missing_box(PX, 0, 5 * PX, 6 * PX, PX); metrics[".notdef"] = (6 * PX, PX)
    glyphs["space"] = TTGlyphPen(None).glyph(); metrics["space"] = (3 * PX, 0)
    for name, (uni, fn) in G.items():
        px = pixels(name, fn, p)
        pen = TTGlyphPen(None)
        if not px:
            glyphs[name] = pen.glyph(); metrics[name] = (3 * PX, 0)
            if uni is not None:
                cmap[uni] = name
            continue
        cmin = min(x for x, y in px); cmax = max(x for x, y in px)
        for y in sorted({y for x, y in px}):
            c = cmin
            while c <= cmax:
                if (c, y) in px:
                    s0 = c
                    while (c, y) in px:
                        c += 1
                    xa, xb = (s0 - cmin + 1) * PX, (c - cmin + 1) * PX
                    pen.moveTo((xa, y * PX)); pen.lineTo((xa, (y + 1) * PX)); pen.lineTo((xb, (y + 1) * PX)); pen.lineTo((xb, y * PX)); pen.closePath()
                else:
                    c += 1
        glyphs[name] = pen.glyph()
        metrics[name] = ((cmax - cmin + 3) * PX, PX)      # 1 px each side
        if uni is not None:
            cmap[uni] = name
    for name, (uni, wf) in features.SPACES.items():
        glyphs[name] = TTGlyphPen(None).glyph()
        w = 0 if name in features.ZERO_WIDTH else max(1, round(wf(3 * PX, {"zero.tnum": metrics["zero"], "period": metrics["period"]}) / PX)) * PX
        metrics[name] = (w, 0)
        cmap[uni] = name
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(GLYPH_ORDER)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=10 * PX, descent=-3 * PX)      # 2026-12-28: the line holds the tallest letter (Ẳ, 10 rows) and the deepest (Ḁ, 3 rows), so none is cut off; it was 7 and 2 with a gap of 1
    fb.setupNameTable({"familyName": "Arbux Micro", "styleName": "Regular",
                       "copyright": "Copyright 2026 The Arbux Font Project Authors (https://github.com/rogerbucks/arbux-font)",
                       "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
                       "licenseInfoURL": "https://openfontlicense.org"})
    fb.setupOS2(version=4, sTypoAscender=10 * PX, sTypoDescender=-3 * PX, sTypoLineGap=0, usWinAscent=10 * PX, usWinDescent=3 * PX,
                sxHeight=5 * PX, sCapHeight=6 * PX, usWeightClass=400, fsSelection=0xC0)
    fb.setupPost()
    bv.lines(fb.font, PX, 5 * PX)                   # one pixel thick
    fb.font["post"].underlinePosition = -PX        # and one clear pixel below the letters
    fb.setupHead(unitsPerEm=1000)
    addOpenTypeFeaturesFromString(fb.font, features.gsub_fea(GLYPH_ORDER, mono=True))
    bv.finalize(fb.font, "Arbux Micro", "Regular")
    os.makedirs(f"{OUT}/static", exist_ok=True)
    fb.save(f"{OUT}/static/ArbuxMicro-Regular.ttf")
    fb.font.flavor = "woff2"
    fb.save(f"{OUT}/static/ArbuxMicro-Regular.woff2")
    print("micro:", f"{OUT}/static/ArbuxMicro-Regular.ttf")


if __name__ == "__main__":
    main()
