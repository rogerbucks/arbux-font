"""Build Arbux Narrow: Arbux Sans with narrower letters and closer spacing, for labels, tables and buttons where room is short.

It is drawn from the same skeletons as Arbux Sans, so the stroke stays as thick as it is there (a little less in the boldest weights); squeezing a finished font would thin the
uprights. It is spaced and kerned from scratch. Text takes about four fifths of the room. It has the first character set of webfonts.py
(Latin, modern Greek and Cyrillic, common symbols) and the rarer letters of living languages (living_letters.txt).

    python3 tools/build_narrow.py             # upright and italic, each in a process of its own
"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from multiprocessing import get_context
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
import glyphs                                # first: it loads the modules that add letters to it
import accents, build_var as bv, extras, features, scripts, spacing, webfonts
import more_marks as mm

LETTERS = 0.80       # width of the letters, as a share of Arbux Sans
SIDES = 0.80         # room between them, the same way
HEAVIEST = 116       # stroke of ExtraBold (Roger, 2026-12-31: "ExtraBold goes to 116"; at 104 it looked like Bold)
BOLD = 96            # and of Bold, which stays as it was
FULL = 104
SMALL_BOLD = 106     # of ExtraBold at 10px and less: its letters have less room inside than those of Sans
SMALL_PARTS = {"percent", "perthousand", "at", "copyright", "registered", "trademark", "ordfeminine", "ordmasculine", "onequarter", "onehalf", "threequarters", "uni042B", "uni044B", "uni0452", "uni045B", "uni0180", "yen", "uni0432.bg", "cedilla", "breve", "dieresis", "ogonek", "ring",
               *extras.SUP_NAMES, *extras.SUB_NAMES, *extras.DNOM_NAMES}


ROOMIER = {"AE", "uni042E", "uni0402", "uni044E.bg", "uni04B9", "numbersign", "Theta", "guillemotleft", "guillemotright"}      # crowded: halfway between the two widths


def keep_width(full):
    """Symbols, small figures, accents and signs made of small parts are drawn as wide as in Arbux Sans: narrower, their gaps would close."""
    signs = webfonts.split(_Every())["Symbols"]; G = glyphs.G

    def wide(fn, share=1.0):
        def draw(P, *rest):
            q = copy.copy(P)
            q.nw += share * (full["nw"] - bv.AIRYK["nw"]); q.capw += share * (full["capw"] - bv.AIRYK["capw"])
            return fn(q, *rest)
        return draw
    for n, (u, fn) in list(G.items()):
        if n in SMALL_PARTS or n in mm.MARKS or u in signs or n in scripts.ALIAS and accents.COMPOSITE[n] in SMALL_PARTS:      # Ӹ is drawn from Ы and a mark, each of them wide already
            G[n] = (u, wide(fn))
        elif n in ROOMIER:
            G[n] = (u, wide(fn, 0.5))
    for table in (accents.ABOVE, accents.BELOW):
        table.update({u: wide(fn) for u, fn in table.items() if fn})
    accents.VIET_ROOM.update({k: (reg + 12, bold + 36) for k, (reg, bold) in accents.VIET_ROOM.items()})      # ấ ầ: marks as wide as in Sans, on letters that are not
    gap = accents._gap; accents._gap = lambda P: gap(P) + 18 * P.bold             # accents a little higher in bold: the letters under them grow less than in Sans
    accents.mk_cedilla, accents.mk_ogonek = wide(accents.mk_cedilla), wide(accents.mk_ogonek)


class _Every:
    """Stands in for a font that has every character, to ask webfonts.py for the first set."""
    def getBestCmap(self):
        return {**{u: n for n, (u, _) in glyphs.G.items() if u is not None}, **{u: n for n, (u, _) in features.SPACES.items()}, 0x20: "space", **features.SHARED}


def trim(only=None, codes_too=()):
    """Drop the glyphs that Narrow doesn't have, before anything is drawn. Changes the shared glyph list, so only in a process of its own.
    only: keep just these names and what they need, and codes_too: characters without a glyph of their own (tools/quick.py)."""
    G = glyphs.G; codes = webfonts.small(_Every()) if only is None else {G[n][0] for n in only if n in G and G[n][0] is not None} | set(codes_too)
    keep = {n for n, (u, _) in G.items() if u in codes} | {n for n in only or () if n in G}
    keep |= {n for n, (u, _) in G.items() if u is None and (n.split(".")[0] in keep or n == features.HIDDEN_MARK)}
    keep |= {*extras.SUP_NAMES, *extras.SUB_NAMES, *extras.DNOM_NAMES, "uni00AD"}
    for n in list(keep):
        while n in accents.COMPOSITE:
            n = accents.COMPOSITE[n]; keep.add(n)
    for table in (G, mm.MARKS):
        for n in [n for n in table if n not in keep]:
            del table[n]
    for u in [u for u in features.SHARED if u not in codes]:                      # rare characters that only borrow a drawing
        del features.SHARED[u]
    for n in [n for n, (u, _) in features.SPACES.items() if u not in codes]:       # blanks for music
        del features.SPACES[n]
    for table in (accents.COMPOSITE, features.KERN_LIKE):
        for n in [n for n in table if n not in keep or table[n] not in keep]:
            del table[n]
    glyphs.GLYPH_ORDER[:] = [n for n in glyphs.GLYPH_ORDER if n in keep or n in (".notdef", "space") or n in features.SPACES]


def wide_map(finalize):
    """Hidden tag characters lie beyond U+FFFF and need a character map of their own (format 12). Sans has one because of its rarer letters."""
    def run(font, *rest, **more):
        if not any(t.format == 12 for t in font["cmap"].tables):
            t = CmapSubtable.newSubtable(12); t.platformID, t.platEncID, t.language, t.cmap = 3, 10, 0, dict(font.getBestCmap())
            font["cmap"].tables.append(t)
        return finalize(font, *rest, **more)
    return run


def main(italic=False):
    trim(); keep_width(dict(bv.AIRYK)); bv.WGHT[800] = HEAVIEST; bv.BOLD, bv.FULL, bv.SMALL_BOLD = BOLD, FULL, SMALL_BOLD
    bv.LARGE_TIGHTEN = 0                 # large sizes keep the spacing of text: tightened, L and I touched (Roger, 2026-12-30: "Looser everywhere")
    spacing.CAPITALS_APART = 70          # and capitals keep this much between them
    bv.FAMILY = "Arbux Narrow"; bv.finalize = wide_map(bv.finalize)
    accents.SIDE_ROOM = 42
    bv.AIRYK.update(nw=bv.AIRYK["nw"] * LETTERS, capw=bv.AIRYK["capw"] * LETTERS, sb=bv.AIRYK["sb"] * SIDES)
    bv.main(italic)


if __name__ == "__main__":
    with get_context("spawn").Pool(2, maxtasksperchild=1) as pool:
        pool.map(main, [False, True], chunksize=1)
