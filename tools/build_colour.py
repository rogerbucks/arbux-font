"""Build Arbux Colour: flat-colour emoji (COLR version 0, which every current browser reads, Safari included).

    python3 tools/build_colour.py             # build/colour/ArbuxColour-Regular.ttf and .woff2, and the web file in fonts/colour/
    python3 tools/build_colour.py --sheet     # also build/colour/sheet.html, every emoji on light and dark

One weight, upright, one size design: in bold the outlines would swallow the colour. Each emoji also has a one-colour glyph
that apps without colour support show, and that U+FE0E (text style) asks for. Signs that Arbux Sans has keep that drawing.
Sequences (families, flags, keycaps, skin tones) are ligatures; U+FE0F is dropped first, so they work with and without it.
"""
import argparse, functools, glob, os, shutil, sys, unicodedata
from multiprocessing import get_context
sys.path.insert(0, os.path.dirname(__file__))
from fontTools import feaLib  # noqa: F401
from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import pathops
from glyphs import LINE_TOP, LINE_BOTTOM

ROOT = os.path.abspath(f"{os.path.dirname(__file__)}/..")
OUT = f"{ROOT}/build/colour"
FAMILY = "Arbux Colour"
LIST = f"{ROOT}/tools/colour_emoji.txt"
TONES = [0x1F3FB + i for i in range(5)]
VS15, VS16, ZWJ = 0xFE0E, 0xFE0F, 0x200D
SWATCH = {**{t: f"skin{i + 1}" for i, t in enumerate(TONES)}, 0x1F9B0: "orange", 0x1F9B1: "hair", 0x1F9B2: "skin", 0x1F9B3: "pale"}
# Never taken from Arbux Colour on a web page: ordinary text uses them. (A keycap such as 1️⃣ in a
# web page's text therefore comes from the device.) The joining characters must be here, or a browser splits 👩‍💻 in two.
NOT_ON_WEB = {*range(0x80), *map(ord, "©®™")}


def wanted():
    """Every emoji of the Unicode list: {code points without U+FE0F: (group, name)}."""
    out = {}
    for row in open(LIST, encoding="utf-8"):
        if row.strip() and row[0] != "#":
            code, group, name = row.rstrip("\n").split(";", 2)
            out[tuple(int(c, 16) for c in code.split())] = (group, name)
    return out


def games():
    """Game tiles, playing cards and Chinese chess, which are not emoji (apart from 🀄 and 🃏, which are): {code points: (group, name)}."""
    return {(u,): ("games", unicodedata.name(chr(u)).lower()) for u in (*range(0x1F000, 0x1F0F6), *range(0x1FA60, 0x1FA6E)) if unicodedata.name(chr(u), "") and (u,) not in wanted()}


def web_codes():
    """The characters web/arbux.css lets a browser take from Arbux Colour."""
    return {VS16, *(c for code in {**wanted(), **games()} for c in code)} - NOT_ON_WEB


def drawings():
    """All registered drawings, by code points without U+FE0F."""
    import colour_kit as k
    import colour_signs
    colour_signs.load()
    for path in sorted(glob.glob(f"{ROOT}/tools/colour_*.py")):
        name = os.path.basename(path)[:-3]
        if name not in ("colour_kit", "colour_signs"):
            __import__(name)
    return {tuple(ord(c) for c in s if ord(c) != VS16): fn for s, fn in k.EMOJI.items()}


def name_of(code):
    return "u" + "_".join(f"{c:04X}" for c in code)


def contours(a):
    """An area as whole-unit outlines, ready to store and to compare."""
    from solid import MIN_AREA, _clean, _refit
    import varstroke as vs
    out = []
    for c in a.contours():
        c = _clean(c)
        if len(c) > 2 and abs(vs._area(c)) > MIN_AREA:
            c = _refit(c)
            out.append(tuple((o[0], *[(round(x), round(y)) for x, y in o[1:]]) for o in c))
    return tuple(out)


def draw(code):
    try:
        return drawn(code)
    except Exception as err:                     # report every faulty drawing at once
        return "".join(map(chr, code)), f"{type(err).__name__}: {err}"


def drawn(code):
    """(code, advance, one-colour outline, [(outline, colour)]) of one emoji."""
    import colour_kit as k
    parts = DRAW[code](); given = None
    if isinstance(parts, dict):                  # a sign from Arbux Sans brings its own outline and width
        parts, given, adv = parts["parts"], parts["plain"], parts["advance"]
    else:
        parts = k.moved(parts, k.ADVANCE / 2, k.MID); adv = k.ADVANCE
    ls = [(contours(a), c) for a, c in k.layers(parts)]
    return code, adv, contours(given if given is not None else k.one_colour(parts)), [(c, n) for c, n in ls if c]


def _start():
    global DRAW
    DRAW = drawings()


def glyph(cs):
    pen = TTGlyphPen(None)
    for ops in cs:
        ops = list(ops)
        pen.moveTo(ops[0][1])
        if ops[-1][0] == "L" and ops[-1][1] == ops[0][1]:
            ops.pop()
        for o in ops[1:]:
            (pen.lineTo if o[0] == "L" else pen.qCurveTo)(*o[1:])
        pen.closePath()
    return pen.glyph()


def build(only=None):
    import build_var as bv
    import colour_kit as k
    _start()
    codes = [c for c in DRAW if only is None or c in only]
    with get_context("fork").Pool(min(4, os.cpu_count() or 1)) as pool:
        done = pool.map(draw, codes, chunksize=8)
    bad = [d for d in done if len(d) == 2]
    if bad:
        sys.exit("could not draw:\n" + "\n".join(f"  {ch}  {why}" for ch, why in bad))
    glyphs = {".notdef": bv.missing_box(), "space": glyph([])}
    widths = {".notdef": 500, "space": 300}; cmap = {0x20: "space", ZWJ: "zwj", VS16: "vs16"}; plain = {}; colr = {}; stored = {}
    for n in ("zwj", "vs16"):
        glyphs[n] = glyph([]); widths[n] = 0

    def store(cs, adv):                          # an outline that several emoji share is kept once
        if (cs, adv) not in stored:
            stored[cs, adv] = f"part{len(stored)}"; glyphs[stored[cs, adv]] = glyph(cs); widths[stored[cs, adv]] = adv
        return stored[cs, adv]

    ligs = []
    for code, adv, mono, ls in done:
        n = name_of(code); glyphs[n] = glyph(mono); widths[n] = adv
        refs = [(store(cs, adv), c) for cs, c in ls]
        colr[n] = [(g, k.TEXT if c is None else k.NAMES.index(c)) for g, c in refs]
        if len(code) == 1:
            cmap[code[0]] = n; plain[code[0]] = n + ".text"
            glyphs[n + ".text"] = glyph(mono); widths[n + ".text"] = adv
        else:
            ligs.append((code, n))
        for seq, i, j in (toned().get(code, ()) if any(c in ("skin", "skinb") for _, c in ls) else ()):
            m = f"{n}.tone{i}{j if j != i else ''}"
            if m not in glyphs:
                glyphs[m] = glyph(mono); widths[m] = adv
                colr[m] = [(g, k.TEXT if c is None else k.NAMES.index({"skin": f"skin{i}", "skinb": f"skin{j}"}.get(c, c))) for g, c in refs]
            ligs.append((seq, m))
    for c in sorted({c for code, _ in ligs for c in code} - set(cmap)):        # the characters that only make up sequences
        n = cmap[c] = name_of((c,)); widths[n] = 0; glyphs[n] = glyph([])
        letter = c if c < 0x80 else c - 0x1F1E6 + 65 if 0x1F1E6 <= c < 0x1F200 else None
        if letter:                               # digits, # and *, and the letters of flags, as in Arbux Sans
            area, widths[n] = sans_area(letter, sans()); glyphs[n] = glyph(contours(area))
        elif c == 0x20E3:                        # an empty keycap
            area = k.box(-300, -300, 300, 300, 90).move(k.ADVANCE / 2, k.MID); widths[n] = k.ADVANCE; glyphs[n] = glyph(contours(area - area.shrink(k.RIM)))
        elif c in SWATCH:                        # a skin tone or hair by itself is a colour swatch
            adv = widths[n] = k.ADVANCE; area = k.box(-200, -200, 200, 200, 80).move(adv / 2, k.MID)
            glyphs[n] = glyph(contours(area)); colr[n] = [(store(contours(x), adv), i) for x, i in ((area, k.TEXT), (area.shrink(k.RIM), k.NAMES.index(SWATCH[c])))]
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(list(glyphs)); fb.setupCharacterMap(cmap, [(u, VS15, n) for u, n in plain.items()] + [(u, VS16, None) for u in plain])
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics({n: (w, getattr(glyphs[n], "xMin", 0) if glyphs[n].numberOfContours else 0) for n, w in widths.items()})
    fb.setupHorizontalHeader(ascent=LINE_TOP, descent=LINE_BOTTOM)
    v = f"{bv.VERSION:.3f}"
    fb.setupNameTable({"familyName": FAMILY, "styleName": "Regular", "uniqueFontIdentifier": f"{v};{bv.VENDOR};ArbuxColour-Regular",
                       "fullName": f"{FAMILY} Regular", "psName": "ArbuxColour-Regular", "version": f"Version {v}",
                       "copyright": "Copyright 2026 The Arbux Font Project Authors (https://github.com/rogerbucks/arbux-font)",
                       "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
                       "licenseInfoURL": "https://openfontlicense.org"}, mac=False)
    fb.setupOS2(version=4, sTypoAscender=LINE_TOP, sTypoDescender=LINE_BOTTOM, sTypoLineGap=0, usWinAscent=LINE_TOP, usWinDescent=0, sxHeight=500,      # finalize raises the Windows box to the ink
                sCapHeight=700, usWeightClass=400, fsSelection=0xC0, achVendID=bv.VENDOR, fsType=0)
    fb.setupPost(keepGlyphNames=False); fb.font["head"].fontRevision = bv.VERSION
    bv.lines(fb.font, bv.WGHT[400], 564)            # the underline of Arbux Sans Regular, which it sits beside
    fea = "languagesystem DFLT dflt;\nfeature ccmp {\n lookup VS { sub vs16 by NULL; } VS;\n"
    if ligs:
        fea += " lookup SEQ {\n" + "".join(f"  sub {' '.join(cmap[c] for c in code)} by {n};\n" for code, n in sorted(ligs, key=lambda x: -len(x[0]))) + " } SEQ;\n"
    addOpenTypeFeaturesFromString(fb.font, fea + "} ccmp;\n")
    fb.font["COLR"] = buildCOLR(colr, version=0)
    fb.font["CPAL"] = buildCPAL([[tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (1.0,) for h in k.PAL.values()]])
    bv.finalize(fb.font, FAMILY, "Regular")
    return fb.font, len(done), len([x for x in ligs if ".tone" in x[1]])


PAIRS = {"🫱‍🫲": "🤝", "🧑‍🐰‍🧑": "👯", "👨‍🐰‍👨": "👯‍♂", "👩‍🐰‍👩": "👯‍♀", "🧑‍🫯‍🧑": "🤼", "👨‍🫯‍👨": "🤼‍♂", "👩‍🫯‍👩": "🤼‍♀", "👩‍🤝‍👩": "👭",
         "👩‍🤝‍👨": "👫", "👨‍🤝‍👨": "👬", "🧑‍❤‍💋‍🧑": "💏", "🧑‍❤‍🧑": "💑"}          # two people with a tone each: the emoji whose drawing they use


@functools.lru_cache(None)
def toned():
    """Skin-tone sequences by the emoji they belong to: {emoji: [(sequence, first tone, second tone)]}."""
    pairs = {tuple(map(ord, a)): tuple(map(ord, b)) for a, b in PAIRS.items()}; out = {}
    for seq in wanted():
        t = [TONES.index(c) + 1 for c in seq if c in TONES]
        if t:
            base = tuple(c for c in seq if c not in TONES)
            out.setdefault(pairs.get(base, base) if len(t) == 2 else base, []).append((seq, t[0], t[-1]))
    return out


def main(sheet=False):
    os.makedirs(OUT, exist_ok=True)
    font, n, tones = build(); path = f"{OUT}/ArbuxColour-Regular"
    font.save(path + ".ttf")
    web = TTFont(path + ".ttf", recalcTimestamp=False); web.flavor = "woff2"; web.save(path + ".woff2")
    print(f"Arbux Colour: {n} drawings, {tones} skin tones, {os.path.getsize(path + '.woff2') / 1024:.0f} KB web file")
    os.makedirs(f"{ROOT}/fonts/colour", exist_ok=True); shutil.copy(path + ".woff2", f"{ROOT}/fonts/colour/")
    if sheet:
        write_sheet()


def write_sheet(match=None, path=None):
    """Contact sheet for review by eye."""
    chars = ["".join(map(chr, c)) for c in drawings() if match is None or match(c)]
    cells = "".join(f"<span>{c}</span>" for c in chars)
    path = path or f"{OUT}/sheet.html"
    open(path, "w").write("<!doctype html><meta charset=utf-8><style>@font-face{font-family:C;src:url(ArbuxColour-Regular.ttf)}body{margin:0;font:64px/1.25 C}"
                          "div{padding:8px}span{display:inline-block;width:82px;text-align:center}.d{background:#121417;color:#eef0f2}</style>"
                          f"<div>{cells}</div><div class=d>{cells}</div>")
    return path


@functools.lru_cache(None)
def sans():
    """Arbux Sans as built, at the text size: {code point: (font, glyph name)}."""
    found = {}
    for f in sorted(glob.glob(f"{ROOT}/fonts/variable/ArbuxSans*.woff2")):
        if "Italic" not in f:
            font = instantiateVariableFont(TTFont(f), {"wght": 400, "opsz": 16, "GRAD": 0})
            for u, g in font.getBestCmap().items():
                found.setdefault(u, (font, g))
    return found


def sans_area(u, found):
    from solid import Area, _merged
    font, g = found[u]; gs = font.getGlyphSet(); rec = DecomposingRecordingPen(gs); gs[g].draw(rec)
    p = pathops.Path(); rec.replay(p.getPen(glyphSet=gs))
    return _merged(Area(p)), font["hmtx"][g][0]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--sheet", action="store_true")
    main(ap.parse_args().sheet)
