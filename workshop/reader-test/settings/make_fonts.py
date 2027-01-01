"""Fonts for the settings page, cut down to the characters it needs. Usage: make_fonts.py <repo> <out folder>
Sans: as in the repo. EasyTail: Easy Read as in the repo. EasyPlain: Sans turned into Easy Read the way tools/build_easy.py does it,
but with the plain a (ss02) instead of the a with a tail. Everything except the a is checked to match Easy Read."""
import sys
repo, out = sys.argv[1:]
sys.path.insert(0, f"{repo}/tools")
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import build_easy
TEXT = list(range(0x20, 0x7F)) + [ord(c) for c in "řá’‘“”–—é"]


def cut(font):
    o = subset.Options(); o.layout_features = ["*"]; o.glyph_names = True; o.notdef_outline = True
    s = subset.Subsetter(o); s.populate(unicodes=TEXT); s.subset(font)
    return font


def swaps(font, tag):
    gs = font["GSUB"].table
    return {k: v for r in gs.FeatureList.FeatureRecord if r.FeatureTag == tag for i in r.Feature.LookupListIndex
            for st in gs.LookupList.Lookup[i].SubTable for k, v in getattr(getattr(st, "ExtSubTable", st), "mapping", {}).items()}


src = lambda n: cut(TTFont(f"{repo}/fonts/variable/{n}[opsz,wght].woff2"))
sans, tail, plain = src("ArbuxSans"), src("ArbuxEasyRead"), src("ArbuxSans")
easy = {**swaps(plain, "ss01"), **swaps(plain, "ss02")}
assert {"a", "d"} <= set(easy), easy                                     # the q of Sans is already the easy one (#313)
for t in plain["cmap"].tables:
    if t.isUnicode():
        t.cmap.update({u: easy[g] for u, g in t.cmap.items() if g in easy})
build_easy.widen(plain)
if "HVAR" in plain:
    del plain["HVAR"]                                                     # widths then come from the outlines' own table

for at in ({"wght": 400, "opsz": 16}, {"wght": 700, "opsz": 11}):         # nothing but the a may differ
    a, b = (instantiateVariableFont(TTFont_copy, at) for TTFont_copy in map(__import__("copy").deepcopy, (tail, plain)))
    diff = []
    for u in TEXT:
        x, y = a.getBestCmap()[u], b.getBestCmap()[u]
        boxes = [(f["hmtx"][g][0], *(getattr(f["glyf"][g], k, 0) for k in ("xMin", "yMin", "xMax", "yMax"))) for f, g in ((a, x), (b, y))]
        if any(abs(p - q) > 1 for p, q in zip(*boxes)):
            diff.append((chr(u), boxes))
    print(at, "differ:", diff)
    assert {c for c, _ in diff} <= set("aá"), "more than the a differs"
for f, n in ((sans, "Sans"), (tail, "EasyTail"), (plain, "EasyPlain")):
    f.flavor = "woff2"; f.save(f"{out}/{n}.woff2")
