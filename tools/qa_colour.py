"""Check Arbux Colour (build/colour, from tools/build_colour.py). Exit code 1 if any rule fails.

  1 every emoji of the Unicode list, and every game tile, playing card and Chinese chess piece, is drawn in colour, as one character, with and without the hidden U+FE0F
  2 U+FE0E (text style) gives the one-colour drawing
  3 no two emoji look the same, except those that should
  4 details stay in the em box, and the web file within its size limit
  5 in every weight each colour stays clear: in ExtraBold it keeps a third of its area or more, and no part of a drawing goes missing
  6 the emoji list is from the same Unicode version as tools/unicode.txt, the list of all characters
"""
import os, re, sys
import uharfbuzz as hb
from fontTools.pens.areaPen import AreaPen
from fontTools.ttLib import TTFont
from build_colour import OUT, ROOT, TONES, VS15, VS16, games, wanted, web_codes
from emoji_list import version

# Regular alone, and every weight in one file: the other weights take about 430 KB (2026-12-30).
# Raised by 10 and 30 KB on 2026-12-30: emoji are 25% larger (Roger), so their curves need larger numbers. The drawings are the same.
LIMIT_KB = {"ArbuxColour-Regular": 610, "ArbuxColour[wght]": 1060}      # 1,923 emoji, 2,040 skin-tone versions, 143 game tiles, 81 playing cards and 14 chess pieces
CLEAR = 0.33             # share of its area that a colour keeps in the thickest and thinnest outlines
FRANCE = "BL CP FR GF GP MF NC PM RE WF YT"
SAME = [FRANCE.split(), ["NO", "BV", "SJ"], ["AU", "HM"], ["US", "UM"], ["IO", "DG"], ["NL", "BQ"], ["ES", "EA"], ["ID", "MC"], ["RO", "TD"]]     # flags that are, or look, the same
FAMILY = {(0x1F46A,), (0x1F468, 0x200D, 0x1F469, 0x200D, 0x1F466)}
FULL = {0x1F3F3, 0x1F441, 0x1F575, 0x2764, 0x26A7, 0x2640, 0x2642, 0x2695, 0x2696, 0x2708, 0x1F5E8, 0x27A1, 0x2620, 0x2194, 0x2195, 0x26D3, 0x1F3CB, 0x1F3CC, 0x26F9}


def main():
    path = f"{OUT}/ArbuxColour[wght].ttf"; font = TTFont(path); names = font.getGlyphOrder(); colr = font["COLR"].ColorLayers
    hbf = hb.Font(hb.Face(hb.Blob.from_file_path(path))); bad = []

    def shape(codes):
        buf = hb.Buffer(); buf.add_str("".join(map(chr, codes))); buf.guess_segment_properties(); hb.shape(hbf, buf)
        return [names[i.codepoint] for i in buf.glyph_infos]

    seen = {}
    for code, (_, name) in {**wanted(), **games()}.items():
        spelled = [c for x in code for c in ((x, VS16) if x in FULL else (x,))]
        first = shape(code)
        for form in (code, (*code, VS16), spelled):
            got = shape(form)
            if got != first or len(got) != 1 or not colr.get(got[0]):
                bad.append(f"{''.join(map(chr, code))} {name}: drawn as {got}")
                break
        else:
            seen.setdefault(tuple((x.name, x.colorID) for x in colr[first[0]]), []).append((code, name))
        if len(code) == 1 and code[0] not in TONES:
            plain = shape((*code, VS15))
            if len(plain) != 1 or plain[0] in colr or not font["glyf"][plain[0]].numberOfContours:
                bad.append(f"{chr(code[0])} {name}: no one-colour drawing")
    letters = lambda code: "".join(chr(c - 0x1F1E6 + 65) for c in code) if code[0] in range(0x1F1E6, 0x1F200) else None
    for twins in seen.values():
        keys = [letters(c) for c, _ in twins]
        if len(twins) > 1 and {c for c, _ in twins} != FAMILY and not any(set(keys) <= set(s) for s in SAME):
            bad.append("the same drawing: " + ", ".join(f"{''.join(map(chr, c))} {n}" for c, n in twins))
    glyf = font["glyf"]
    for n in names:
        g = glyf[n]
        if g.numberOfContours > 0 and (g.yMin < -250 or g.yMax > 950 or g.xMin < -60 or g.xMax > font["hmtx"][n][0] + 60):
            bad.append(f"{n} sticks out: x {g.xMin} to {g.xMax} of {font['hmtx'][n][0]}, y {g.yMin} to {g.yMax}")
    lost = web_codes() - set(font.getBestCmap())
    if lost:
        bad.append(f"{len(lost)} characters of web/arbux.css are not in the font")
    if os.path.exists(f"{ROOT}/tools/unicode.txt"):
        with open(f"{ROOT}/tools/unicode.txt", encoding="utf-8") as f:
            current = re.search(r"Unicode (\d+\.\d+)", f.readline())[1]
        if current != version():
            bad.append(f"the emoji list is from Unicode {version()}, tools/unicode.txt from {current}: run tools/emoji_list.py --update")
    looks = [font.getGlyphSet(location={"wght": w}) for w in (200, 400, 800)]
    for n in sorted({x.name for ls in colr.values() for x in ls if x.colorID != 0xFFFF}):
        areas = []
        for gs in looks:
            pen = AreaPen(gs); gs[n].draw(pen); areas.append(abs(pen.value))
        if min(areas) < CLEAR * areas[1]:
            bad.append(f"{n} in {', '.join(sorted(g for g, ls in colr.items() if any(x.name == n for x in ls)))[:80]}: a colour of {areas[1]:.0f} square units shrinks to {min(areas):.0f}")
    size = {f: os.path.getsize(f"{OUT}/{f}.woff2") / 1000 for f in LIMIT_KB}
    bad += [f"{f}: web file {kb:.0f} KB (limit {LIMIT_KB[f]})" for f, kb in size.items() if kb > LIMIT_KB[f]]
    print("\n".join(bad[:60])); print(f"colour: {len(wanted())} emoji and {len(games())} tiles, cards and chess pieces checked, web files {" and ".join(f"{kb:.0f} KB (limit {LIMIT_KB[f]})" for f, kb in size.items())}, {len(bad)} problems")
    return not bad


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
