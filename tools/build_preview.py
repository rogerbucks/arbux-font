"""Build quick preview fonts for the design directions (static TTF + WOFF2)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from skeleton import outline, to_ttglyph
from glyphs import G, GLYPH_ORDER, P, LINE_TOP, LINE_BOTTOM
from accents import COMPOSITE, SPECIAL, BELOW_ONLY, kern_fea
from spacing import optical_sidebearings, auto_kern, carons
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
import features
import accents
from more_letters import XZONE
from more_marks import MARKS, default_dx
from more_grid import FIXED, GRID, CELL as GRID_CELL
from extras import WSCALE, wscale
import varstroke as vs

DIRECTIONS = {
    "A": dict(label="Soft", W=84, xh=530, nw=296, capw=380, n=2.25, arch_t0=166,
              a_form="double", zero="slash", spurs=False, sb=60),
    "B": dict(label="Round", W=92, xh=560, nw=342, capw=420, n=1.95, arch_t0=172,
              a_form="auto", zero="dot", spurs=False, sb=64),
    "C": dict(label="Clear", W=86, xh=540, nw=312, capw=400, n=2.6, arch_t0=162,
              a_form="double", zero="slash", spurs=True, sb=84),
}

FIGS = {"zero","one","two","three","four","five","six","seven","eight","nine"}
SIDE = {"S": 1.0, "R": 0.82, "O": 0.62, "D": 0.30, "N": -0.35, "F": -0.98, "f": -1.40}     # F and f: the fraction slash, which leans over and under the small figures beside it, with the same air on both sides


LAST = {}
ACCENT_AIR = (0.03, 0.09)  # extra sidebearing (in sb) each side of accented letters: (lightest, heaviest)
J_CLOSER, J_BOLD = 0.62, 24      # j stands half as far from an even gap as its hook put it (Roger, 2026-12-31, "Half way"): in sidebearings, and units more in bold
FIG_AIR = 0.10        # extra sidebearing each side of figures
SPACE_W = 0.92        # word space, in n-widths (Roger: space between numbers too tight at 0.78)
LOW_MARKS = {"period", "comma", "colon", "semicolon"}
GREEK_KERN = set(range(0x391, 0x3AA)) | set(range(0x3B1, 0x3CA))                    # the modern alphabet; accented letters share their base letter's kerning
CYRILLIC_KERN = set(range(0x410, 0x450)) | set(range(0x400, 0x410)) | set(range(0x450, 0x460)) | {0x490, 0x491}   # Russian, Ukrainian, Belarusian, Serbian, Macedonian


def build(key, weight_name="Regular", W=None, out="build/preview", over=None, tag=None, match=None):
    accents.box_all()                                # nothing rises above or sinks below the line box
    d = dict(DIRECTIONS[key])
    d.update(over or {})
    label = d.pop("label")
    if W:
        d["W"] = W
    p = P(**d)
    glyphs, metrics, cmap, shapes = {}, {}, {}, {}
    nd = TTGlyphPen(None)
    for (x0, y0, x1, y1) in [(50, 0, 450, 700), (100, 50, 400, 650)]:
        nd.moveTo((x0, y0)); nd.lineTo((x0, y1)); nd.lineTo((x1, y1)); nd.lineTo((x1, y0)); nd.closePath()
    glyphs[".notdef"] = nd.glyph(); metrics[".notdef"] = (500, 50)
    glyphs["space"] = TTGlyphPen(None).glyph()
    metrics["space"] = (match["space"] if match else int(p.nw * SPACE_W), 0)
    LAST["space"] = metrics["space"][0]
    cmap[0x20] = "space"
    for name, (uni, fn) in G.items():
        strokes, ls, rs = fn(p)
        if not strokes:                                  # the blank braille cell
            glyphs[name] = TTGlyphPen(None).glyph(); metrics[name] = (GRID_CELL, 0); cmap[uni] = name
            LAST.setdefault("w", {})[name] = (GRID_CELL, 0, 0)
            continue
        scale = wscale(name, p.W)
        if getattr(p, "regular", p.W) < p.W:            # heavier than Regular: spacing sees the real, squarer ends
            pp = vs.union(vs.slim_contours(strokes, p.W * scale, regular=vs.corner(p.W * scale)))
        else:
            pp = outline(strokes, p.W * scale)
        xmin, ymin, xmax, ymax = pp.bounds
        if name in MARKS or name in GRID:                # own place: over the letter before, or in a fixed cell
            dx = round(default_dx(name, metrics["n"][0])) if name in MARKS else 0
            adv = 0 if name in MARKS else GRID_CELL
            glyphs[name] = to_ttglyph(pp, dx)
            metrics[name] = (adv, round(xmin + dx)); cmap[uni] = name
            LAST.setdefault("w", {})[name] = (adv, round(xmin + dx), xmax - xmin)
            continue
        if name in FIXED:                                # a set width, such as a full-width letter's square
            adv = round(1000 * FIXED[name][0]); side = FIXED[name][1]
            lsb = round(adv / 2 + xmin if side is None else adv * side - (xmax - xmin) / 2)
            glyphs[name] = to_ttglyph(pp, lsb - xmin); metrics[name] = (adv, lsb); cmap[uni] = name
            LAST.setdefault("w", {})[name] = (adv, lsb, xmax - xmin)
            continue
        if name in COMPOSITE:
            # accented letter: exactly the base letter's position and advance
            # accented letter: the base letter's position, plus a little air on both sides so
            # marks don't crowd their neighbours (Roger: accented text too tight at all weights)
            t = min(1.24, max(0.0, (p.W - 44) / (128 - 44)))
            extra = round(p.sb * (ACCENT_AIR[0] + (ACCENT_AIR[1] - ACCENT_AIR[0]) * t)) if name not in BELOW_ONLY else 0
            dx, adv = shapes[COMPOSITE[name]][1] + extra, shapes[COMPOSITE[name]][2] + 2 * extra
            glyphs[name] = to_ttglyph(pp, dx)
            metrics[name] = (adv, round(xmin + dx))
            LAST.setdefault("w", {})[name] = (adv, round(xmin + dx), xmax - xmin)
            shapes[name] = (pp, dx, adv)
            if uni is not None:
                cmap[uni] = name
            continue
        if p.optical and ((len(name) == 1 and name.isalpha()) or name in FIGS or name in SPECIAL or name in XZONE):
            lower = len(name) == 1 and name.islower() or name in XZONE
            zone = (0, p.xh) if lower else (0, p.cap)
            depth = 0.16 * (zone[1] - zone[0])
            ref = p.sb * 1.22 if lower else p.sb * 1.32
            lsb, rsb = optical_sidebearings(pp, zone, ref, depth)
            lsb = max(lsb, -p.sb * 0.6) + p.track / 2
            rsb = max(rsb, -p.sb * 0.6) + p.track / 2
            if name == "j": lsb -= J_CLOSER * p.sb + J_BOLD * p.bold      # its hook pushed it away from the letter before it
            if name in FIGS:      # Roger: figures a smidge more spaced
                lsb += p.sb * FIG_AIR; rsb += p.sb * FIG_AIR
        else:
            lsb = p.sb * SIDE[ls] + p.track / 2
            rsb = p.sb * SIDE[rs] + p.track / 2
            if name in LOW_MARKS:
                # small dots look further away the lighter the stroke: pull them in at light weights
                f = min(1.0, max(0.6, p.W / 66))
                lsb *= f; rsb *= (1 + f) / 2
        dx = round(lsb - xmin)
        glyphs[name] = to_ttglyph(pp, dx)
        adv = round(lsb + (xmax - xmin) + rsb)
        if name in features.TNUM:        # tabular figures: one width (the widest figure), shape centred
            adv = max(shapes[f][2] for f in FIGS)
            dx = round((adv - (xmax - xmin)) / 2 - xmin)
            glyphs[name] = to_ttglyph(pp, dx)
        if match and name in match["metrics"]:
            # duplexed: keep the reference advance, centre the new shape in it
            adv0, lsb0, w0 = match["metrics"][name]
            lsb = lsb0 - ((xmax - xmin) - w0) / 2
            dx = round(lsb - xmin)
            glyphs[name] = to_ttglyph(pp, dx)
            adv = adv0
        metrics[name] = (adv, round(xmin + dx))
        LAST.setdefault("w", {})[name] = (adv, round(xmin + dx), xmax - xmin)
        shapes[name] = (pp, dx, adv)
        if uni is not None:
            cmap[uni] = name
    for name, (uni, wf) in features.SPACES.items():
        glyphs[name] = TTGlyphPen(None).glyph()
        metrics[name] = (round(wf(metrics["space"][0], {n: (a, 0, 0) for n, (a, _) in metrics.items()})), 0)
        LAST["w"][name] = (metrics[name][0], 0, 0)
        cmap[uni] = name
    tag = tag or key
    fam = f"Arbux Preview {tag} {label}"
    LAST["metrics"] = dict(LAST.pop("w"))
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(GLYPH_ORDER)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=LINE_TOP, descent=LINE_BOTTOM)
    fb.setupNameTable({"familyName": fam, "styleName": weight_name,
                       "copyright": "Copyright 2026 The Arbux Font Project Authors (https://github.com/rogerbucks/arbux-font)",
                       "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
                       "licenseInfoURL": "https://openfontlicense.org"})
    fb.setupOS2(sTypoAscender=LINE_TOP, sTypoDescender=LINE_BOTTOM, sTypoLineGap=0, usWinAscent=1000, usWinDescent=300,
                sxHeight=round(p.xh), sCapHeight=p.cap, usWeightClass=700 if weight_name == "Bold" else 400,
                fsSelection=0x80 | (0x20 if weight_name == "Bold" else 0x40))
    fb.setupPost()
    if p.optical:
        import unicodedata
        from spacing import MARKS as KERN_MARKS
        script = {n: sc for n, (u, _) in G.items() if u and n in shapes
                  for sc, codes in (("grek", GREEK_KERN), ("cyrl", CYRILLIC_KERN)) if u in codes}      # 2026-12-28: these had no kerning (ГА, Тд, Γα)
        small = {n for n in script if unicodedata.category(chr(G[n][0])) == "Ll"}
        kn = [n for n in shapes if (len(n) == 1 and n.isalpha()) or n in FIGS or n in KERN_MARKS or n in script]
        kerns = match["kerns"] if match else auto_kern(shapes, p, kn, factor=getattr(p, 'kern_factor', 0.7), minimum=getattr(p, 'kern_min', 20),
                                                       small=small, script=script)
        if not match: kerns.update(carons({n: s for n, s in shapes.items()}, kerns, G, COMPOSITE))
        LAST["kerns"] = kerns
        fea = features.gsub_fea(GLYPH_ORDER) + kern_fea(kerns)
        addOpenTypeFeaturesFromString(fb.font, fea)
        print(f'{tag}: {len(kerns)} kerning pairs')
    fb.setupHead(unitsPerEm=1000)
    os.makedirs(out, exist_ok=True)
    base = f"{out}/ArbuxPreview{tag}-{weight_name}"
    fb.save(base + ".ttf")
    fb.font.flavor = "woff2"
    fb.save(base + ".woff2")
    return base


if __name__ == "__main__":
    for k in DIRECTIONS:
        print(build(k))
        print(build(k, "Bold", W=DIRECTIONS[k]["W"] * 1.62))
