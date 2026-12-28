"""Build Arbux Narrow: Arbux Sans with narrower letters and closer spacing, for labels, tables and buttons where room is short.

It is drawn from the same skeletons as Arbux Sans, so the stroke stays as thick as it is there; squeezing a finished font would thin the
uprights. It is spaced and kerned from scratch. Text takes about three quarters of the room. It has the first character set of webfonts.py:
Latin, modern Greek and Cyrillic, and common symbols.

    python3 tools/build_narrow.py             # upright and italic, each in a process of its own
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from multiprocessing import get_context
import glyphs                                # first: it loads the modules that add letters to it
import accents, build_var as bv, extras, features, webfonts
import more_marks as mm

LETTERS = 0.80       # width of the letters, as a share of Arbux Sans
SIDES = 0.72         # room between them, the same way


class _Every:
    """Stands in for a font that has every character, to ask webfonts.py for the first set."""
    def getBestCmap(self):
        return {**{u: n for n, (u, _) in glyphs.G.items() if u is not None}, **{u: n for n, (u, _) in features.SPACES.items()}, 0x20: "space", **features.SHARED}


def trim():
    """Drop the glyphs that Narrow doesn't have, before anything is drawn. Changes the shared glyph list, so only in a process of its own."""
    G = glyphs.G; codes = webfonts.first(_Every())
    keep = {n for n, (u, _) in G.items() if u in codes}
    keep |= {n for n, (u, _) in G.items() if u is None and not n.endswith(".easy") and (n.split(".")[0] in keep or n == features.HIDDEN_MARK)}
    keep |= {*extras.SUP_NAMES, *extras.SUB_NAMES, *extras.DNOM_NAMES, "uni00AD"}
    for n in list(keep):
        while n in accents.COMPOSITE:
            n = accents.COMPOSITE[n]; keep.add(n)
    for table in (G, mm.MARKS):
        for n in [n for n in table if n not in keep]:
            del table[n]
    for table in (accents.COMPOSITE, features.KERN_LIKE):
        for n in [n for n in table if n not in keep or table[n] not in keep]:
            del table[n]
    glyphs.GLYPH_ORDER[:] = [n for n in glyphs.GLYPH_ORDER if n in keep or n in (".notdef", "space") or n in features.SPACES]


def main(italic=False):
    trim()
    bv.FAMILY = "Arbux Narrow"
    bv.AIRYK.update(nw=bv.AIRYK["nw"] * LETTERS, capw=bv.AIRYK["capw"] * LETTERS, sb=bv.AIRYK["sb"] * SIDES)
    bv.main(italic)


if __name__ == "__main__":
    with get_context("spawn").Pool(2, maxtasksperchild=1) as pool:
        pool.map(main, [False, True], chunksize=1)
