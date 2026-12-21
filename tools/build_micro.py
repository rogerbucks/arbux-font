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
from glyphs import G, GLYPH_ORDER, P
from skeleton import stroke_to_path
import build_var as bv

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


def main():
    p = P(**dict(bv.AIRYK, W=PX * 0.80, xh=5 * PX, cap=6 * PX, asc=6.4 * PX, desc=-2 * PX, ov=0,
                 nw=round(bv.AIRYK["nw"] * 1.26), capw=round(bv.AIRYK["capw"] * 1.18)))
    glyphs, metrics, cmap = {}, {}, {0x20: "space"}
    nd = TTGlyphPen(None)
    for (a, b_, c_, d) in [(1, 0, 5, 6)]:
        nd.moveTo((a * PX, b_ * PX)); nd.lineTo((a * PX, d * PX)); nd.lineTo((c_ * PX, d * PX)); nd.lineTo((c_ * PX, b_ * PX)); nd.closePath()
    glyphs[".notdef"] = nd.glyph(); metrics[".notdef"] = (6 * PX, PX)
    glyphs["space"] = TTGlyphPen(None).glyph(); metrics["space"] = (3 * PX, 0)
    for name, (uni, fn) in G.items():
        bm, x0, y0 = bitmap(snap(fn(p)[0]), p.W)
        pen = TTGlyphPen(None)
        if bm is None or not bm.any():
            glyphs[name] = pen.glyph(); metrics[name] = (3 * PX, 0); cmap[uni] = name
            continue
        cols = np.where(bm.any(axis=0))[0]
        cmin, cmax = cols.min(), cols.max()
        # skia rows run top-down in y-up font space mirrored: row r covers font y from (y0 + r) .. (y0 + r + 1)
        for r in range(bm.shape[0]):
            row = bm[r]
            c = cmin
            while c <= cmax:
                if row[c]:
                    s = c
                    while c <= cmax and row[c]:
                        c += 1
                    xa, xb = (s - cmin + 1) * PX, (c - cmin + 1) * PX
                    ya, yb = (y0 + r) * PX, (y0 + r + 1) * PX
                    pen.moveTo((xa, ya)); pen.lineTo((xa, yb)); pen.lineTo((xb, yb)); pen.lineTo((xb, ya)); pen.closePath()
                else:
                    c += 1
        glyphs[name] = pen.glyph()
        metrics[name] = ((cmax - cmin + 3) * PX, PX)      # 1 px each side
        cmap[uni] = name
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(GLYPH_ORDER)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=7 * PX, descent=-2 * PX)
    fb.setupNameTable({"familyName": "Arbux Micro", "styleName": "Regular",
                       "copyright": "Copyright 2026 The Arbux Font Project Authors (https://github.com/rogerbucks/arbux-font)",
                       "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
                       "licenseInfoURL": "https://openfontlicense.org"})
    fb.setupOS2(version=4, sTypoAscender=7 * PX, sTypoDescender=-2 * PX, sTypoLineGap=PX, usWinAscent=7 * PX, usWinDescent=2 * PX,
                sxHeight=5 * PX, sCapHeight=6 * PX, usWeightClass=400, fsSelection=0xC0)
    fb.setupPost()
    fb.setupHead(unitsPerEm=1000)
    bv.finalize(fb.font, "Arbux Micro", "Regular")
    os.makedirs(f"{OUT}/static", exist_ok=True)
    fb.save(f"{OUT}/static/ArbuxMicro-Regular.ttf")
    fb.font.flavor = "woff2"
    fb.save(f"{OUT}/static/ArbuxMicro-Regular.woff2")
    print("micro:", f"{OUT}/static/ArbuxMicro-Regular.ttf")


if __name__ == "__main__":
    main()
