"""Nothing is cut off: every letter, figure and sign stays inside the line box, in every weight and size.

Apps clip text to the line box in text fields, table cells, terminals and any area that hides overflow. The box is the
hhea and typo ascender and descender (tools/glyphs.py: LINE_TOP, LINE_BOTTOM), and Windows clips at the win values,
which must hold every drawn glyph, marks included.

Not checked against the line box, by design:
  - combining marks and enclosing marks: they stack on any letter, without limit;
  - box-drawing lines, blocks and the pieces of tall brackets and integrals: they run past the line on purpose,
    so that two rows join without a hairline between them.

    python3 tools/qa_linebox.py [font files]      (default: the variable fonts in build/var)
"""
import glob
import math
import os
import sys
import unicodedata

from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glyphs import LINE_TOP, LINE_BOTTOM  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# rows that join: bracket and integral pieces, dentistry signs (their stems join row to row), box drawing, blocks, old computers' pictures
JOINING = [(0x2320, 0x2321), (0x239B, 0x23B3), (0x23B7, 0x23CC), (0x23D0, 0x23D0), (0x2500, 0x259F), (0x1FB00, 0x1FBFF), (0x1CC00, 0x1CEBF)]
KNOWN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qa_linebox_known.txt")


def corners(font):
    if "fvar" not in font:
        return [{}]
    axes = {a.axisTag: a for a in font["fvar"].axes}
    out = [{}]
    for w in (axes["wght"].minValue, axes["wght"].maxValue):
        for o in ((axes["opsz"].minValue, axes["opsz"].maxValue) if "opsz" in axes else (None,)):
            out.append({"wght": w, **({"opsz": o} if o is not None else {})})
    return out


def known():
    if not os.path.exists(KNOWN):
        return set()
    return {line.split("|")[0].strip() for line in open(KNOWN, encoding="utf-8") if line.strip() and not line.startswith("#")}


def check(path):
    font = TTFont(path)
    os2, hhea = font["OS/2"], font["hhea"]
    bad = []
    if (hhea.ascent, hhea.descent, hhea.lineGap) != (LINE_TOP, LINE_BOTTOM, 0) or \
            (os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap) != (LINE_TOP, LINE_BOTTOM, 0) or not os2.fsSelection & 0x80:
        bad.append(f"line box is not {LINE_TOP} / {LINE_BOTTOM} with no gap in both hhea and typo values")
    skip = known()
    for loc in corners(font):
        gs = font.getGlyphSet(location=loc) if loc else font.getGlyphSet()      # measured from the outlines: a stored box can be stale
        where = " ".join(f"{k} {v:g}" for k, v in loc.items()) or "default"
        box = {}
        for n in font.getGlyphOrder():
            pen = BoundsPen(gs); gs[n].draw(pen)
            if pen.bounds:
                box[n] = (math.floor(pen.bounds[1]), math.ceil(pen.bounds[3]))
        low, top = min((v[0] for v in box.values()), default=0), max((v[1] for v in box.values()), default=0)
        if top > os2.usWinAscent or -low > os2.usWinDescent:
            bad.append(f"{where}: ink from {low} to {top} leaves the Windows clipping box ({-os2.usWinDescent} to {os2.usWinAscent})")
        for u, n in sorted(font.getBestCmap().items()):
            if n not in box or unicodedata.category(chr(u))[0] in "MC" or any(a <= u <= b for a, b in JOINING):
                continue
            if (box[n][1] > LINE_TOP or box[n][0] < LINE_BOTTOM) and f"U+{u:04X}" not in skip:
                bad.append(f"{where}: U+{u:04X} {chr(u)} reaches from {box[n][0]} to {box[n][1]}")
    return bad


def main(paths=()):
    paths = paths or sorted(glob.glob(f"{ROOT}/build/var/Arbux*wght].ttf"))
    failed = 0
    for path in paths:
        bad = check(path)
        failed += bool(bad)
        print(f"{'FAIL' if bad else 'PASS'}  {os.path.basename(path)}" + (f": {len(bad)} problems" if bad else f": all inside {LINE_BOTTOM} to {LINE_TOP}"))
        for line in bad[:25]:
            print("      " + line)
        if len(bad) > 25:
            print(f"      and {len(bad) - 25} more")
    print("Line box: " + ("FAILED" if failed else "nothing is cut off"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
