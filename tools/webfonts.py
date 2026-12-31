"""Split each web font (WOFF2) into groups of characters, so a page downloads only the groups it uses.

  ArbuxSans[opsz,wght].woff2               everyday: Latin letters, figures, punctuation, the usual accents, a few arrows and signs
  ArbuxSans-<group>[opsz,wght].woff2       one file for each entry of GROUPS below

web/arbux.css gives every group a unicode-range, so a browser fetches it only when a page uses one of its characters. Those
faces come after the everyday one, so they win when two files could draw a character: ῇ and ≰ then use their own drawing,
not separate parts.

To add characters: draw them, then add a line to GROUPS and its size limits to tools/qa_optimise.py. The rest (arbux.css, the release
downloads, the test page, the checks) follows GROUPS. A script that has no italic also goes in UPRIGHT_ONLY.

Keep letters that stand next to each other in one group: a browser can't kern across two files. That is why Vietnamese and
Central European letters stay with the everyday ones (T and ế, V and ő). The price for Greek and Cyrillic is that their
letters no longer tuck in next to a full stop, comma or quotation mark.

The installable fonts (TTF, OTF) are never split. The single-weight WOFF2 files and the Obsidian theme hold FIRST in one file.
"""
import io
import os
from itertools import product
from fontTools import subset
from fontTools.ttLib import TTFont

# A browser draws a letter and its accents from one file, or falls back to another font. So the usual accents are in every
# file with letters: the accents of living languages, then the phonetic ones (t͡s, t̪, n̩). MoreLetters has all of them.
MARKS = {*range(0x300, 0x363), *range(0x483, 0x488)} - {0x34F}
EVERYDAY_MARKS = {*range(0x300, 0x316), 0x31B, *range(0x323, 0x329), 0x32D, 0x32E, 0x330, 0x331, 0x335, 0x338, 0x342, 0x345,
                  *range(0x318, 0x31B), *range(0x31C, 0x321), 0x329, 0x32A, 0x32C, 0x32F, 0x334, *range(0x339, 0x33E), 0x35C, 0x361}


def between(*spans):
    return {u for a, b in spans for u in range(a, b)}


SYMBOLS = between((0x2010, 0x2070), (0x20A0, 0x2150), (0x2190, 0x2C00), (0x2E00, 0x2E80), (0x3000, 0x3040), (0x3200, 0x3300), (0xFFFC, 0xFFFE), (0x10140, 0x101B0),
                  (0x1CEC0, 0x1CF00), (0x1D200, 0x1D250), (0x1D400, 0x1D800), (0x1F000, 0x1FC00))
EVERYDAY_SYMBOLS = set(map(ord, "™−←↑→↓✓≤≥≈≠"))          # so common that they should not cost a page a second file
GREEK = between((0x370, 0x3E2), (0x3F0, 0x400), (0x1F00, 0x2000))
CYRILLIC = between((0x400, 0x530))

# Spaces with no width, joiners, direction marks, tags and variation selectors. They stay in the everyday file. A browser takes a tag or a
# selector from the file of the letter before it, so ss03 can only show it there, and a page with 👩‍💻 must not download a second file for its
# joiner. On web pages, ss03 therefore misses tags and selectors that follow a letter of another group. The installed fonts show them all.
HIDDEN = {0x34F, 0x61C, *range(0x200B, 0x2010), *range(0x2028, 0x202F), *range(0x2060, 0x2070), *range(0xFE00, 0xFE10), 0xFEFF,
          0xE0001, *range(0xE0020, 0xE0080), *range(0xE0100, 0xE01F0)}

# name, what is in it, its age and its characters: a set, or None for all the rest. The first match wins.
# "early" groups are part of the first character set and "late" ones of the wide Unicode coverage. An "own" group is a subject
# or a script by itself: it takes all of its characters.
GROUPS = [
    ("Music", "modern, old, chant and Kievan musical notation", "own", between((0x1D100, 0x1D282))),
    ("Tiles", "mahjong tiles, dominoes and playing cards", "own", between((0x1F000, 0x1F100))),
    ("Chess", "chess pieces turned to every side, half black, and of fairy chess", "own", between((0x1FA00, 0x1FA70))),
    ("Computers", "block graphics and pictures of old computers", "own", between((0x1CC00, 0x1CEC0), (0x1FB00, 0x1FC00))),
    ("Counting", "hexagrams, tetragrams, counting rods and tally marks", "own", between((0x4DC0, 0x4E00), (0x1D2C0, 0x1D380))),
    ("Alchemy", "alchemical signs", "own", between((0x1F700, 0x1F780))),
    ("FullWidth", "full-width letters, figures and punctuation, and small forms", "own", between((0x3000, 0x3001), (0xFE50, 0xFE70), (0xFF01, 0xFFF0))),
    ("Symbols", "arrows, ticks, stars, circled numbers, fractions and maths signs", "early", between((0x2100, 0x2C00)) - EVERYDAY_SYMBOLS),
    ("Greek", "modern Greek letters", "early", GREEK),
    ("Cyrillic", "modern Cyrillic letters", "early", CYRILLIC),
    ("MoreSymbols", "rarer arrows, maths and its alphabets, box drawing, shapes and pictures", "late", SYMBOLS),
    ("MoreLetters", "phonetics, ancient Greek, historic Latin and Cyrillic, and every accent", "late", None),
]
PARTS = [g[0] for g in GROUPS]
FIRST = ["", *(g[0] for g in GROUPS if g[2] == "early")]       # together: the first character set
LETTERS = {"Greek", "Cyrillic"}                                # groups that also carry the usual accents
SMALL = ("EasyRead", "Narrow")                                 # families with the first character set and LIVING
LIVING = {int(line.split(";")[0], 16) for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "living_letters.txt"), encoding="utf8") if line[0] != "#"}      # rarer letters that living languages use
UPRIGHT_ONLY = set()                                           # groups with no italic: italic text shows them upright


def part(woff2, name):
    """Path of a group's file, next to the everyday web file."""
    return woff2.replace("[", f"-{name}[") if name else woff2


def parts(woff2):
    """The group files that go with an everyday web file, as (group, path). Easy Read and Narrow have the first character set and, in MoreLetters, LIVING."""
    return [(name, part(woff2, name)) for name in ([*FIRST[1:], "MoreLetters"] if any(f in woff2 for f in SMALL) else PARTS) if not ("-Italic" in woff2 and name in UPRIGHT_ONLY)]


def split(font):
    """Code points of each web file: "" is the everyday file, the rest are GROUPS."""
    from glyphs import G
    from more_letters import NEW, SHARE
    have = set(font.getBestCmap())
    late = {u for n, (u, _) in G.items() if u is not None and n in NEW} | set(SHARE) - HIDDEN
    left = {"early": have - (late - EVERYDAY_MARKS), "late": have & late}
    out = {name: have & chars for name, _, age, chars in GROUPS if age == "own"}
    left = {age: codes.difference(*out.values()) for age, codes in left.items()}
    for name, _, age, chars in GROUPS:
        if age == "own":
            continue
        out[name] = set(left[age]) if chars is None else left[age] & chars
        left[age] -= out[name]
    out["MoreLetters"] |= have & MARKS
    for name in LETTERS:
        out[name] |= have & EVERYDAY_MARKS
    return {"": left["early"], **out}


def first(font):
    """The first character set, for files that hold everything in one: single weights and Obsidian."""
    groups = split(font)
    return set().union(*(groups[n] for n in FIRST))


def small(font):
    """What Easy Read and Narrow hold: the first character set and the letters of living languages."""
    return first(font) | LIVING & set(font.getBestCmap())


RAISED = set("abcdefghijklmnopqrstuvwxyz0123456789+=()\u2212-")      # what sups and subs raise and lower in web files: 21st, 3e, xⁿ⁺¹. The installed fonts have every letter


def common_only(font):
    """Leave the rarer raised letters out of sups and subs, or every page would download them with the everyday letters."""
    name = {u: g for u, g in font.getBestCmap().items()}; keep = {name[ord(c)] for c in RAISED if ord(c) in name}
    gsub = font["GSUB"].table
    for r in gsub.FeatureList.FeatureRecord:
        if r.FeatureTag not in ("sups", "subs", "sinf"): continue
        for i in r.Feature.LookupListIndex:
            for t in gsub.LookupList.Lookup[i].SubTable:
                t = getattr(t, "ExtSubTable", t)
                t.mapping = {a: b for a, b in t.mapping.items() if a in keep}


def write(src, out, codes):
    o = subset.Options()
    o.layout_features = ["*"]; o.notdef_outline = True; o.name_IDs = ["*"]; o.name_languages = ["*"]
    o.glyph_names = False; o.flavor = "woff2"; o.recalc_timestamp = False; o.recalc_average_width = False
    o.legacy_kern = False; o.hinting = True; o.drop_tables = []
    f = TTFont(src)
    if "GSUB" in f: common_only(f)
    s = subset.Subsetter(o); s.populate(unicodes=sorted(codes)); s.subset(f)
    f["post"].formatType = 3.0
    f.flavor = "woff2"
    b = io.BytesIO(); f.save(b)
    open(out, "wb").write(b.getvalue())
    return len(b.getvalue())


def variable(ttf, woff2):
    """Write every web file of a finished (slimmed) variable TTF. Returns their sizes."""
    font = TTFont(ttf); groups = split(font)
    if any(f in ttf for f in SMALL):                           # signs of living languages, such as ⹁, sit there with their letters
        groups["MoreLetters"] |= set(font.getBestCmap()).difference(*(groups[n] for n in FIRST))
    return [write(ttf, path, groups[name]) for name, path in [("", woff2), *parts(woff2)]]


def css(path, font):
    """Rewrite the group faces in web/arbux.css, between its markers."""
    text = open(path).read()
    a, b = "/* groups:start (written by tools/webfonts.py) */\n", "/* groups:end */"
    groups = split(font)
    faces = []
    for fam, style, name in product(("Sans", "Mono", "Easy Read", "Narrow"), ("normal", "italic"), PARTS):
        few = fam.replace(" ", "") in SMALL
        if few and name not in (*FIRST, "MoreLetters"):
            continue
        codes = LIVING & set(font.getBestCmap()) if few and name == "MoreLetters" else groups[name]
        lean = "-Italic" if style == "italic" and name not in UPRIGHT_ONLY else ""
        file = part(f"Arbux{fam.replace(' ', '')}{lean}[opsz,wght].woff2", name)
        faces.append(f"@font-face {{\n  font-family: 'Arbux {fam}';\n  src: url('../fonts/variable/{file}') format('woff2-variations');\n"
                     f"  font-weight: 200 800;\n  font-style: {style};\n  font-display: swap;\n  unicode-range: {unicode_range(codes)};\n}}\n")
    from build_colour import web_codes
    # Most text is Regular: it gets a file of half the size. The same files for both styles, so that a browser doesn't slant them.
    for style, (weight, file, kind) in product(("normal", "italic"), (("400", "ArbuxColour-Regular", "woff2"), ("200 399", "ArbuxColour[wght]", "woff2-variations"), ("401 800", "ArbuxColour[wght]", "woff2-variations"))):
        faces.append(f"@font-face {{\n  font-family: 'Arbux Colour';\n  src: url('../fonts/colour/{file}.woff2') format('{kind}');\n"
                     f"  font-weight: {weight};\n  font-style: {style};\n  font-display: swap;\n  unicode-range: {unicode_range(web_codes())};\n}}\n")
    open(path, "w").write(text.split(a)[0] + a + "".join(faces) + b + text.split(b, 1)[1])


def release_css(path):
    """arbux.css for the release download, where it sits next to the variable and static folders."""
    return open(path).read().replace("url('../fonts/", "url('")


def unicode_range(codes):
    """CSS unicode-range for a set of code points."""
    out, run = [], []
    for u in sorted(codes) + [None]:
        if run and u != run[-1] + 1:
            out.append(f"U+{run[0]:X}" + (f"-{run[-1]:X}" if len(run) > 1 else "")); run = []
        run.append(u)
    return ", ".join(out)
