"""Check that nothing in the finished fonts is hidden, swapped or altered.

    python3 tools/qa_integrity.py                  # everything in build/ against fonts/ and web/arbux.css
    python3 tools/qa_integrity.py variable         # only these: variable, static, colour
    python3 tools/qa_integrity.py --font a.ttf     # only the first four checks, on any font file

1 Shapes    each keyboard character looks more like itself than like any other one, measured against published fonts (not Micro)
2 Letters   by default a font never draws one character as another, no character is blank that should show,
            and the sign for a missing character is a hollow box
3 Contents  the file holds only known tables, and its notes only names, version, licence and credit
4 Marks     hidden characters draw nothing by default; in Sans, Mono and Micro ss03 shows each of them
5 Same      the web fonts in fonts/ are the ones that tools/ builds (all but the build time), with none missing or added

A swap that check 1 can't see, such as two rare letters, still shows in check 5 unless tools/ was changed too, and that needs a reviewer.
"""
import argparse, glob, os, re, sys, unicodedata
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import skia
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from scipy.ndimage import distance_transform_edt
from scipy.optimize import linear_sum_assignment
from webfonts import HIDDEN

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = {"variable": ("build/var/*wght].woff2", "fonts/variable"), "static": ("build/var/static/*.woff2", "fonts/static"),
         "colour": ("build/colour/*.woff2", "fonts/colour")}
TRUSTED = ["dejavu/DejaVuSans.ttf", "liberation/LiberationSans-Regular.ttf", "dejavu/DejaVuSansMono.ttf", "liberation/LiberationMono-Regular.ttf"]
MARGIN = 0.15            # a near tie is no sign of a swap. Tried on every weight: no false alarms, and any swap of two keys shows in Regular
TAIL = {"Arbux Joined": (set("adhiklmntu"), 60)}      # letters with a tail at the end of a word, which moves their middle: set this much further right
KEYS = [chr(c) for c in range(0x21, 0x7F)]
TABLES = set("COLR CPAL GDEF GPOS GSUB HVAR MATH MVAR OS/2 STAT avar cmap cvt fpgm fvar gasp glyf gvar head hhea hmtx loca maxp name post prep".split()) | {"CFF "}
STYLE = r"((Extra)?(Light|Bold)|SemiBold|Medium|Regular|Roman|Italic|Micro|Caption|Text|Display)"
NOTES = [r"Copyright 2026 The Arbux Font Project Authors \(https://github\.com/rogerbucks/arbux-font\)",
         r"The Arbux Font Project", r"https://github\.com/rogerbucks/arbux-font", r"Designed & directed by Roger Bucks, drawn with Claude",        # who made it, and where (names 8 and 11)
         r"This Font Software is licensed under the SIL Open Font License, Version 1\.1\.", r"https://openfontlicense\.org",
         r"Version \d\.\d{3}", r"\d\.\d{3};NONE;Arbux[A-Za-z]+-[A-Za-z]+", r"Arbux ?[A-Z][A-Za-z -]{2,30}", rf"{STYLE}( Italic)?", "Weight", "Optical size", "Grade", "Normal",
         r"Dyslexia-friendly b d p q", r"Printed a, with two levels", r"Show hidden characters"]
BLANK = {0x2800: "the empty braille cell", 0x1D159: "an invisible note head", **{u: "where beams, ties and slurs begin and end" for u in range(0x1D173, 0x1D17B)}}
DROPS_DOT = {"i": "dotlessi", "j": "uni0237", "uni0456": "dotlessi", "uni0458": "uni0237"}         # before an accent, as in î
COMMA_FOR_CEDILLA = {0x15E: 0x218, 0x15F: 0x219, 0x162: 0x21A, 0x163: 0x21B}
DEFAULT_ON = {"ccmp", "locl", "rlig", "rclt", "rvrn", "calt", "liga", "clig", "init", "medi", "fina", "isol"}


def picture(face, char, upem=100, aside=0):
    """How far each spot of a 48 x 64 cell is from the character's ink, with the cell set on the letter's middle and the baseline.
    aside: move the letter right by this much, in thousandths of the type size."""
    font = skia.Font(face, upem); path = font.getPath(font.unicharToGlyph(ord(char))); box = path.computeTightBounds()
    s = skia.Surface(96, 128); c = s.getCanvas(); c.translate(48 - box.centerX() + aside * upem / 1000, 92); c.drawPath(path, skia.Paint(AntiAlias=True))
    ink = s.makeImageSnapshot().toarray()[::2, ::2, 3] > 100
    return ink, np.minimum(distance_transform_edt(~ink), 12) if ink.any() else np.full(ink.shape, 12.0)


def apart(a, b):
    return a[1][b[0]].mean() + b[1][a[0]].mean() if a[0].any() and b[0].any() else 24.0


def shapes(path):
    """Keyboard characters that together fit the trusted fonts better under other names, which is what a swap looks like."""
    font = TTFont(path)
    if not {ord(c) for c in KEYS} <= set(font.getBestCmap()) or "Micro" in font["name"].getDebugName(1):      # too few pixels to compare
        return []
    tailed, by = TAIL.get(font["name"].getBestFamilyName(), ((), 0))
    ours = skia.Typeface.MakeFromFile(path); ours = [picture(ours, c, aside=by if c in tailed else 0) for c in KEYS]
    found = [p for t in TRUSTED for p in glob.glob(f"/usr/share/fonts/**/{t}", recursive=True)]
    if len(found) < 2:
        return ["no published fonts to compare with: install fonts-dejavu-core and fonts-liberation"]
    theirs = [[picture(face, c) for c in KEYS] for face in map(skia.Typeface.MakeFromFile, found)]
    cost = np.min([[[apart(a, b) for b in t] for a in ours] for t in theirs], axis=0) - MARGIN * np.eye(len(KEYS))
    swapped = {(KEYS[i], KEYS[j]) for i, j in zip(*linear_sum_assignment(cost)) if i != j}
    tall = {c: ours[KEYS.index(c)][0].any(1).sum() for c in "Ww"}
    if tall["W"] > tall["w"]:                                    # these two differ only in size, so size decides
        swapped -= {("W", "w"), ("w", "W")}
    return [f"{a} looks like {b}" for a, b in sorted(swapped)]


def substitutions(font):
    """(glyphs in, glyphs out) of every rule that is on by default, with the rules those call."""
    if "GSUB" not in font or not font["GSUB"].table.FeatureList:
        return
    t = font["GSUB"].table
    todo = {i for r in t.FeatureList.FeatureRecord if r.FeatureTag in DEFAULT_ON for i in r.Feature.LookupListIndex}; done = set()
    while todo - done:
        n = (todo - done).pop(); done.add(n)
        for st in t.LookupList.Lookup[n].SubTable:
            st = getattr(st, "ExtSubTable", st)
            if st.LookupType == 1:
                yield from (((a,), (b,)) for a, b in st.mapping.items())
            elif st.LookupType == 2:
                yield from (((a,), tuple(b)) for a, b in st.mapping.items())
            elif st.LookupType == 3:
                yield from (((a,), (b,)) for a, bs in st.alternates.items() for b in bs)
            elif st.LookupType == 4:
                yield from (((a, *lig.Component), (lig.LigGlyph,)) for a, ligs in st.ligatures.items() for lig in ligs)
            else:
                stack = [st]                                     # contextual: find the lookups it calls
                while stack:
                    o = stack.pop()
                    if hasattr(o, "ensureDecompiled"):
                        o.ensureDecompiled()
                    if isinstance(o, (list, tuple)):
                        stack += o
                    elif type(o).__name__ in ("SubstLookupRecord",):
                        todo.add(o.LookupListIndex)
                    elif hasattr(o, "__dict__") and type(o).__module__.startswith("fontTools"):
                        stack += [v for k, v in vars(o).items() if k not in ("reader", "font")]


def language_pairs(font):
    """Swaps that one language asks for: in Romanian and Moldovan text only, the comma letters for the same ones typed with a cedilla."""
    if "GSUB" not in font or not font["GSUB"].table.ScriptList:
        return set()
    t = font["GSUB"].table; everyone, some, cmap = set(), set(), font.getBestCmap()
    for sr in t.ScriptList.ScriptRecord:
        for tag, use in [("", sr.Script.DefaultLangSys), *((r.LangSysTag.strip(), r.LangSys) for r in sr.Script.LangSysRecord)]:
            for i in use.FeatureIndex if use else []:
                r = t.FeatureList.FeatureRecord[i]
                if r.FeatureTag in DEFAULT_ON:
                    (some if tag in ("ROM", "MOL") else everyone).update(r.Feature.LookupListIndex)
    rules = {(a, b) for i in some - everyone for st in t.LookupList.Lookup[i].SubTable for a, b in getattr(getattr(st, "ExtSubTable", st), "mapping", {}).items()}
    return rules & {(cmap.get(a), cmap.get(b)) for a, b in COMMA_FOR_CEDILLA.items()}


def letters(font):
    cmap = font.getBestCmap(); chars = {}
    for u, g in cmap.items():
        chars.setdefault(g, []).append(u)
    bad = []; allowed = language_pairs(font)
    for a, b in substitutions(font):
        if len(a) == len(b) == 1 and (DROPS_DOT.get(a[0]) == b[0] or (a[0], b[0]) in allowed) or not any(g in chars for g in b):
            continue
        # a joined sign may stand for its parts only where Unicode says that it is the same text, as with musical notes
        whole = "".join(chr(chars[g][0]) if g in chars else "?" for g in b); parts = "".join(chr(chars[g][0]) if g in chars else "?" for g in a)
        if unicodedata.normalize("NFD", whole) != unicodedata.normalize("NFD", parts):
            bad.append(f"draws {'+'.join(a)} as {'+'.join(b)}")
    glyphs = font.getGlyphSet(); coloured = set(font["COLR"].ColorLayers) if "COLR" in font else set()
    from fontTools.pens.boundsPen import ControlBoundsPen
    from fontTools.pens.pointInsidePen import PointInsidePen
    for u, g in cmap.items():
        pen = ControlBoundsPen(glyphs); glyphs[g].draw(pen); ink = pen.bounds and max(pen.bounds[2] - pen.bounds[0], pen.bounds[3] - pen.bounds[1]) > 5
        if not ink and g not in coloured and u not in BLANK and u not in HIDDEN and unicodedata.category(chr(u)) != "Zs":
            bad.append(f"U+{u:04X} is blank")
        if ink and u in HIDDEN and "COLR" not in font:
            bad.append(f"U+{u:04X} is a hidden character but draws something")
    pen = ControlBoundsPen(glyphs); glyphs[".notdef"].draw(pen)
    if not pen.bounds:
        bad.append("shows nothing for a missing character")
    else:
        x0, y0, x1, y1 = pen.bounds; middle = PointInsidePen(glyphs, ((x0 + x1) / 2, (y0 + y1) / 2)); glyphs[".notdef"].draw(middle)
        if middle.getResult():
            bad.append("shows a solid block, not a hollow box, for a missing character")
    return bad


def contents(font):
    bad = [f"has an unknown table, {t}" for t in font.keys() if t != "GlyphOrder" and t.strip() not in TABLES and t not in TABLES]
    for n in font["name"].names:
        if not any(re.fullmatch(p, str(n)) for p in NOTES):
            bad.append(f"note {n.nameID} says something unexpected: {str(n)[:80]!r}")
    return bad


def marks(path, font):
    """ss03 must show every hidden character the font has, and nothing may show without it."""
    if "COLR" in font:
        return []
    cmap = font.getBestCmap(); have = sorted(set(cmap) & (HIDDEN | {0xAD}))
    if not have:
        return []
    import io
    font.flavor = None; b = io.BytesIO(); font.save(b); hbf = hb.Font(hb.Face(b.getvalue())); bad = []

    def width(text, on):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(hbf, buf, {"ss03": on, "kern": False})
        return sum(p.x_advance for p in buf.glyph_positions)
    other = next((chr(u) for u in cmap if unicodedata.category(chr(u)) == "Ll"), "\u200b"); plain = width(other, False)
    for u in have:
        if width(other + chr(u), False) != plain:
            bad.append(f"U+{u:04X} takes up space")
        if width(other + chr(u), True) <= plain:
            bad.append(f"ss03 does not show U+{u:04X}")
    return bad


def inspect(path):
    font = TTFont(path)
    todo = path
    if path.endswith(".woff2"):                                  # skia reads plain fonts only
        import tempfile
        font.flavor = None; todo = tempfile.mkstemp(suffix=".ttf")[1]; font.save(todo); font = TTFont(todo)
    try:
        found = shapes(todo) + letters(font) + contents(font) + marks(todo, TTFont(todo))
    finally:
        if todo != path:
            os.remove(todo)
    return [f"{os.path.basename(path)}: {b}" for b in found]


def same(pair):
    """Differences between two builds of a font, leaving out the build time and the checksum that depends on it."""
    a, b = (TTFont(p) for p in pair); name = os.path.basename(pair[1])

    def data(f, t):
        d = f.reader[t]
        return d[:8] + d[12:20] + d[36:] if t == "head" else d       # checkSumAdjustment, created, modified
    tables = sorted((set(a.reader.keys()) ^ set(b.reader.keys())) | {t for t in set(a.reader.keys()) & set(b.reader.keys()) if data(a, t) != data(b, t)})
    return [f"fonts/ has a different {name} from the one tools/ builds ({', '.join(tables)}): run tools/build_all.py and commit fonts/"] if tables else []


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kinds", nargs="*", help="variable, static, colour"); ap.add_argument("--font", nargs="+", default=[])
    a = ap.parse_args(argv)
    if set(a.kinds) - set(KINDS):
        ap.error("choose from " + ", ".join(KINDS))
    files, pairs, bad = list(a.font), [], []
    for kind in ([] if a.font else a.kinds or KINDS):
        pattern, home = KINDS[kind]
        built = {os.path.basename(p): p for p in glob.glob(f"{ROOT}/{glob.escape(os.path.dirname(pattern))}/*.woff2") if kind != "variable" or p.endswith("wght].woff2")}
        kept = {os.path.basename(p): p for p in glob.glob(f"{ROOT}/{home}/*")}
        if not built:
            bad.append(f"no {kind} fonts in build/: build them first")
        bad += [f"{home}/{n} is not something tools/ builds" for n in sorted(kept.keys() - built.keys())]
        bad += [f"{home}/{n} is missing" for n in sorted(built.keys() - kept.keys())]
        pairs += [(built[n], kept[n]) for n in sorted(built.keys() & kept.keys())]; files += sorted(built.values())
        if kind == "variable" and built:
            bad += stylesheet()
    with Pool() as pool:
        bad += sum(pool.map(inspect, files, chunksize=1), []) + sum(pool.map(same, pairs, chunksize=1), [])
    if bad:
        print("\n".join(bad[:60]) + (f"\n... and {len(bad) - 60} more" if len(bad) > 60 else ""))
    print(f"Integrity: {len(files)} fonts checked, " + (f"{len(bad)} FAILED" if bad else "nothing hidden, swapped or altered"))
    return bad


def stylesheet():
    """web/arbux.css must be the one tools/ writes, and load nothing from another website."""
    import shutil, tempfile
    import webfonts
    path = f"{ROOT}/web/arbux.css"; text = open(path).read(); bad = []
    with tempfile.TemporaryDirectory() as d:
        shutil.copy(path, f"{d}/a.css"); webfonts.css(f"{d}/a.css", TTFont(f"{ROOT}/build/var/ArbuxSans[opsz,wght].ttf"))
        if open(f"{d}/a.css").read() != text:
            bad.append("web/arbux.css differs from the one tools/ writes: run tools/build_all.py and commit it")
    # Found 2026-12-29: the extra letters of Easy Read and Narrow were in no rule, so no page ever loaded them.
    bad += [f"web/arbux.css never loads fonts/variable/{f}" for f in sorted(os.listdir(f"{ROOT}/fonts/variable")) if f.endswith(".woff2") and f not in text]
    if any(not u.startswith("../fonts/") for u in re.findall(r"url\(['\"]?([^'\")]+)", text)) or "@import" in text:
        bad.append("web/arbux.css loads something from outside fonts/")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
