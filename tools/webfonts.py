"""Split each web font (WOFF2) in two, so everyday pages stay as light as before the wide Unicode coverage.

  ArbuxSans[opsz,wght].woff2         everyday characters: the first character set plus the usual combining accents
  ArbuxSans-Extra[opsz,wght].woff2   everything else (phonetics, ancient Greek, arrows, maths, box drawing ...)

web/arbux.css gives the Extra files a unicode-range, so a browser fetches one only when a page uses it. The Extra faces come
last there, so they win when both files could draw a character: ῇ and ≰ then use their own drawing, not separate parts.
The installable fonts (TTF, OTF) are never split. The single-weight WOFF2 files hold the everyday characters only.
"""
import io
from fontTools import subset
from fontTools.ttLib import TTFont

# A browser draws a letter and its accents from one file, or falls back to another font. So every accent is in the Extra file,
# next to the phonetic, Greek and old Cyrillic letters, and the ones used on everyday letters are in the everyday file too:
# the accents of living languages, then the phonetic ones (t͡s, t̪, n̩).
MARKS = {*range(0x300, 0x363), *range(0x483, 0x488)}
EVERYDAY_MARKS = {*range(0x300, 0x316), 0x31B, *range(0x323, 0x329), 0x32D, 0x32E, 0x330, 0x331, 0x335, 0x338, 0x342, 0x345,
                  *range(0x318, 0x31B), *range(0x31C, 0x321), 0x329, 0x32A, 0x32C, 0x32F, 0x334, *range(0x339, 0x33E), 0x35C, 0x361}


def split(font):
    """(everyday, extra) code points of a font."""
    from glyphs import G
    from more_letters import NEW, SHARE
    late = {u for n, (u, _) in G.items() if u is not None and n in NEW} | set(SHARE)
    have = set(font.getBestCmap())
    return have - (late - EVERYDAY_MARKS), have & (late | MARKS)


def write(src, out, codes):
    o = subset.Options()
    o.layout_features = ["*"]; o.notdef_outline = True; o.name_IDs = ["*"]; o.name_languages = ["*"]
    o.glyph_names = False; o.flavor = "woff2"; o.recalc_timestamp = False; o.recalc_average_width = False
    o.legacy_kern = False; o.hinting = True; o.drop_tables = []
    f = TTFont(src)
    s = subset.Subsetter(o); s.populate(unicodes=sorted(codes)); s.subset(f)
    f["post"].formatType = 3.0
    f.flavor = "woff2"
    b = io.BytesIO(); f.save(b)
    open(out, "wb").write(b.getvalue())
    return len(b.getvalue())


def variable(ttf, woff2):
    """Everyday and Extra web files from a finished (slimmed) variable TTF."""
    core, extra = split(TTFont(ttf))
    head, tail = woff2.split("[")
    return write(ttf, woff2, core), write(ttf, f"{head}-Extra[{tail}", extra)


def css(path, codes):
    """Rewrite the Extra faces in web/arbux.css, between its markers."""
    text = open(path).read()
    a, b = "/* extra:start (written by tools/webfonts.py) */\n", "/* extra:end */"
    faces = []
    for fam in ("Sans", "Mono"):
        for style in ("normal", "italic"):
            name = f"Arbux{fam}{'-Italic' if style == 'italic' else ''}-Extra[opsz,wght].woff2"
            faces.append(f"@font-face {{\n  font-family: 'Arbux {fam}';\n  src: url('../fonts/variable/{name}') format('woff2-variations');\n"
                         f"  font-weight: 200 800;\n  font-style: {style};\n  font-display: swap;\n  unicode-range: {unicode_range(codes)};\n}}\n")
    open(path, "w").write(text.split(a)[0] + a + "".join(faces) + b + text.split(b, 1)[1])


def unicode_range(codes):
    """CSS unicode-range for a set of code points."""
    out, run = [], []
    for u in sorted(codes) + [None]:
        if run and u != run[-1] + 1:
            out.append(f"U+{run[0]:X}" + (f"-{run[-1]:X}" if len(run) > 1 else "")); run = []
        run.append(u)
    return ", ".join(out)
