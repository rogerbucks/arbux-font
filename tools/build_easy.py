"""Build Arbux Easy Read: Arbux Sans with its easiest letter shapes switched on, and more room between letters and words.

It is made from the finished Arbux Sans, so it always has the same drawings, weights and sizes. Three things differ:

  Shapes    b d p q are not mirror images (the ss01 letters) and a is the simple one that children learn to write, with a small
            tail so that it is never taken for o ("easy" in features.py).
            They are the ordinary letters of this font, so they show in every app, also where font settings can't be reached.
  Spacing   LETTER and WORD below. A gap between words is about three times the gap between letters.
  Contents  the first character set of webfonts.py: Latin, modern Greek and Cyrillic, and common symbols. The phonetic letters
            stay out, because there the simple a is a letter with a meaning of its own (ɑ).

    python3 tools/build_easy.py       # after build_var.py, upright and italic
"""
import copy, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from fontTools import subset
from fontTools.ttLib import TTFont
import build_var as bv
from glyphs import LINE_TOP, LINE_BOTTOM
import features
import webfonts
from more_grid import GRID

FAMILY = "Arbux Easy Read"
LETTER = 30          # 1/1000 em added to every character
WORD = 190           # 1/1000 em added to the word space
# Weights in font menus. With the longer names (ExtraLight, SemiBold, ExtraBold) "Arbux Easy Read ..." passes 31 characters, and Word on
# Windows then swaps accented letters for another font. On web pages every weight from 200 to 800 still works.
NAMED = (300, 400, 500, 700)
OWN_SPACES = {n for n, (u, _) in features.SPACES.items() if u not in (0x2007, 0x2008)}      # em, thin, zero width …: their widths are fixed


def pick_shapes(font):
    """Characters show their easy form, and only the first character set stays."""
    easy = {**features.SETS["ss01"], **features.SETS["ss02"], **features.SETS["easy"]}
    for t in font["cmap"].tables:
        if t.isUnicode():
            t.cmap.update({u: easy[g] for u, g in t.cmap.items() if g in easy})
    o = subset.Options()
    o.layout_features = [r.FeatureTag for r in font["GSUB"].table.FeatureList.FeatureRecord if r.FeatureTag not in features.SETS]
    o.layout_features += [r.FeatureTag for r in font["GPOS"].table.FeatureList.FeatureRecord]
    o.notdef_outline = o.glyph_names = True
    o.name_IDs = o.name_languages = ["*"]; o.drop_tables = []; o.recalc_timestamp = False
    s = subset.Subsetter(o); s.populate(unicodes=webfonts.first(font)); s.subset(font)
    left = {g for lk in font["GSUB"].table.LookupList.Lookup for st in lk.SubTable for g in getattr(st, "mapping", {})} & set(easy)
    if left:                                                # a feature that still expects the ordinary shape would skip these letters
        sys.exit("Easy Read: font features act on letters it doesn't show: " + ", ".join(sorted(left)))


def _anchors(font, shift):
    """Accents attach to letters at fixed points: move those points with the outlines."""
    def move(record, names, field):
        for name, r in zip(names, record):
            v = getattr(r, field)
            for i, a in enumerate(v if isinstance(v, list) else [v]):
                if a is None:
                    continue
                a = copy.copy(a); a.XCoordinate += shift[name]
                if isinstance(v, list):
                    v[i] = a
                else:
                    setattr(r, field, a)
    for lk in font["GPOS"].table.LookupList.Lookup:
        for st in lk.SubTable:
            st = getattr(st, "ExtSubTable", st)
            if st.LookupType == 4:
                move(st.MarkArray.MarkRecord, st.MarkCoverage.glyphs, "MarkAnchor")
                move(st.BaseArray.BaseRecord, st.BaseCoverage.glyphs, "BaseAnchor")
            elif st.LookupType == 6:
                move(st.Mark1Array.MarkRecord, st.Mark1Coverage.glyphs, "MarkAnchor")
                move(st.Mark2Array.Mark2Record, st.Mark2Coverage.glyphs, "Mark2Anchor")
            elif st.LookupType != 2:
                sys.exit(f"Easy Read: can't widen positioning rules of type {st.LookupType}")


def widen(font):
    """More room: half of it on each side of a character, so that a letter alone still sits in the middle."""
    glyf, hmtx, order = font["glyf"], font["hmtx"], font.getGlyphOrder()
    marks = {g for g, c in font["GDEF"].table.GlyphClassDef.classDefs.items() if c == 3}
    wide = {n for n in order if hmtx[n][0] and n not in GRID and n not in OWN_SPACES and n not in marks and n != "space"}
    # an accent stands back over the letter before it, which now ends LETTER further on and starts LETTER / 2 further in
    shift = {n: LETTER // 2 if n in wide else -(LETTER // 2) if n in marks else 0 for n in order}
    for n in order:
        g = glyf[n]
        if g.isComposite():
            for c in g.components:
                c.x += shift[n] - shift[c.glyphName]
        elif g.numberOfContours > 0:
            g.coordinates.translate((shift[n], 0))
    for n in order:
        glyf[n].recalcBounds(glyf)
        extra = LETTER if n in wide else WORD if n == "space" else 0
        hmtx[n] = (hmtx[n][0] + extra, getattr(glyf[n], "xMin", 0))
    _anchors(font, shift)


def rename(font):
    font["name"].removeUnusedNames(font)
    for r in font["name"].names:
        r.string = str(r).replace("Arbux Sans", FAMILY).replace("ArbuxSans", FAMILY.replace(" ", ""))


def name_weights(font):
    """Only the weights in NAMED appear in font menus."""
    font["fvar"].instances = [i for i in font["fvar"].instances if i.coordinates["wght"] in NAMED]
    st = font["STAT"].table
    weight = [a.AxisTag for a in st.DesignAxisRecord.Axis].index("wght")
    st.AxisValueArray.AxisValue = [v for v in st.AxisValueArray.AxisValue if v.AxisIndex != weight or v.Value in NAMED]
    st.AxisValueCount = len(st.AxisValueArray.AxisValue)


def fit_heights(font):
    """Room above and below for the characters that stayed, in every weight and size, as in build_var.finalize. Never less than the line."""
    step = lambda v: math.ceil(v / 50) * 50
    low, high = bv.ink_range(font)
    font["OS/2"].usWinAscent, font["OS/2"].usWinDescent = max(step(high), LINE_TOP), max(step(-low), -LINE_BOTTOM)


def make(src, out):
    font = TTFont(src)
    pick_shapes(font); widen(font); fit_heights(font); name_weights(font); rename(font)
    font["OS/2"].recalcAvgCharWidth(font); font["OS/2"].recalcUnicodeRanges(font); font["OS/2"].recalcCodePageRanges(font)
    font.save(out)


def strip(path):
    """Take the shapes that only Easy Read shows out of an Arbux Sans file: no letter and no feature of Sans reaches them.
    Its web files never held them. Returns how many went."""
    font = TTFont(path)
    order = font.getGlyphOrder(); gone = set(features.SETS["easy"].values()) & set(order)
    if not gone:
        return 0
    o = subset.Options()
    o.layout_features = ["*"]; o.notdef_outline = o.glyph_names = True; o.name_IDs = o.name_languages = ["*"]
    o.drop_tables = []; o.recalc_timestamp = False; o.recalc_average_width = False; o.legacy_kern = False; o.hinting = True
    o.prune_unicode_ranges = o.prune_codepage_ranges = False
    s = subset.Subsetter(o); s.populate(glyphs=[n for n in order if n not in gone]); s.subset(font)
    back = gone & set(font.getGlyphOrder())
    if back:                                                # the subsetter keeps whatever a feature can reach
        sys.exit(f"Easy Read: {os.path.basename(path)} can still reach " + ", ".join(sorted(back)))
    font.save(path)
    return len(gone)


def main():
    for lean in ("", "-Italic"):
        name = lambda fam: f"{fam}{lean}[opsz,wght].ttf"
        out = f"{bv.OUT}/{name('ArbuxEasyRead')}"
        sources = (f"{bv.OUT}/unslimmed/{name('ArbuxSans')}", f"{bv.OUT}/{name('ArbuxSans')}")
        for src in sources:
            if not set(features.SETS["easy"].values()) & set(TTFont(src).getGlyphOrder()):
                sys.exit(f"Easy Read: {os.path.basename(src)} no longer holds the easy shapes. Build Arbux Sans again first (build_var.py).")
        make(sources[0], f"{bv.OUT}/unslimmed/{name('ArbuxEasyRead')}")      # for build_static.py and qa_optimise.py
        make(sources[1], out)
        parts = webfonts.variable(out, out.replace(".ttf", ".woff2"))
        print("easy read:", os.path.basename(out), "web files", " + ".join(str(n // 1024) for n in parts), "KB")
        print("  out of", name("ArbuxSans") + ":", strip(sources[1]), "shapes that only Easy Read shows;", strip(sources[0]), "out of the unslimmed one")


if __name__ == "__main__":
    main()
