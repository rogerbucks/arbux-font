"""The letter picker: find a letter, choose its weight, copy or download it as an SVG, for logos and artwork.

    python3 tools/make_letter_picker.py          # everything goes in build/picker/; about 2 minutes

Every shape comes from fonts/variable/, so run it again after a merge that changes the fonts, then publish the whole folder
(docs/releases.md, "The letter picker"). A new family there joins by itself. Parts that overlap in the font are merged into one
clean outline, because a logo may be cut, engraved or given an outline. Each merged shape is compared with the font's own
drawing, and the run stops if any differs.
"""
import glob, json, multiprocessing, os, re, shutil, sys, unicodedata
import pathops, skia
from fontTools.pens.basePen import BasePen, DecomposingPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FONTS = f"{ROOT}/fonts/variable"; OUT = f"{ROOT}/build/picker"

WEIGHTS = [(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]
GROUPS = ["", "Greek", "Cyrillic", "Symbols"]        # the web files a logo is likely to need; the rest are rare signs
ORDER = ["Sans", "Narrow", "EasyRead", "Mono", "Joined"]
SIZE = 72                                            # artwork is large, so take the design for large sizes
SETS = ["Capitals", "Small letters", "Figures", "Punctuation and signs", "Symbols", "Accented letters", "Greek", "Cyrillic", "Other letters"]
# Words people type that are not in the Unicode name
ALSO = {"@": "at email", "&": "and", "#": "hash hashtag pound", "*": "star", "/": "forward slash", "!": "exclamation", ".": "dot period",
        "-": "dash minus", "–": "dash", "—": "dash", "'": "quote", '"': "quote", "’": "quote", "“": "quote", "”": "quote", "€": "currency money",
        "£": "currency money", "$": "currency money", "¥": "currency money", "©": "c in a circle", "®": "r in a circle", "™": "tm",
        "ß": "eszett", "✓": "tick", "✔": "tick", "✕": "cross close", "✗": "cross", "♥": "love", "→": "next", "←": "back", "°": "degrees",
        "(": "bracket", ")": "bracket", "[": "bracket", "]": "bracket", "{": "brace", "}": "brace", "×": "times", "÷": "divide"}


def styles():
    """{(family, slanted): [font files]}, from the files that are there."""
    found = {}
    for path in sorted(glob.glob(f"{glob.escape(FONTS)}/*.woff2")):
        m = re.fullmatch(r"Arbux([A-Za-z]+)(-Italic)?(?:-(\w+))?\[.*\]\.woff2", os.path.basename(path))
        if m and (m[3] or "") in GROUPS:
            found.setdefault((m[1], bool(m[2])), []).append(path)
    rank = lambda k: (ORDER.index(k[0]) if k[0] in ORDER else len(ORDER), k)
    return {k: found[k] for k in sorted(found, key=rank)}


def wanted(cp):
    return unicodedata.category(chr(cp))[0] not in "ZCM"          # no spaces, controls or accents without a letter


def set_of(ch):
    name, cat = unicodedata.name(ch, ""), unicodedata.category(ch)
    if "GREEK" in name: return "Greek"
    if "CYRILLIC" in name: return "Cyrillic"
    if cat == "Nd": return "Figures"
    if cat[0] == "L":
        if ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ": return "Capitals"
        if ch in "abcdefghijklmnopqrstuvwxyz": return "Small letters"
        return "Accented letters" if unicodedata.decomposition(ch)[:1] not in ("", "<") else "Other letters"
    return "Punctuation and signs" if cat[0] == "P" or cat == "Sc" or ord(ch) < 0x100 else "Symbols"


def plain_name(ch):
    """'capital A with acute': the Unicode name without the words that say nothing here."""
    name = unicodedata.name(ch, f"U+{ord(ch):04X}").lower()
    name = re.sub(r"\b(latin|digit) ", "", name).replace("capital letter ", "capital ").replace("small letter ", "small ").replace("hyphen-minus", "hyphen")
    if set_of(ch) not in ("Greek", "Cyrillic"):
        name = re.sub(r"\b(capital|small) ([a-z])\b", lambda m: f"{m[1]} {m[2].upper() if m[1] == 'capital' else m[2]}", name)
    return re.sub(r"\b(greek|cyrillic|ukrainian|byelorussian|hebrew|roman|celsius|fahrenheit|vietnamese)\b", lambda m: m[1].capitalize(), name)


class Rounder(DecomposingPen):
    """Passes a letter on with its points rounded to a step."""
    skipMissingComponents = False
    def __init__(self, glyphs, pen, step):
        super().__init__(glyphs); self.pen, self.step = pen, step
    def near(self, pts): return [p and tuple(round(v / self.step) * self.step for v in p) for p in pts]
    def moveTo(self, p): self.pen.moveTo(*self.near([p]))
    def lineTo(self, p): self.pen.lineTo(*self.near([p]))
    def curveTo(self, *pts): self.pen.curveTo(*self.near(pts))
    def qCurveTo(self, *pts): self.pen.qCurveTo(*self.near(pts))
    def closePath(self): self.pen.closePath()
    def endPath(self): self.pen.endPath()


class SkiaPen(BasePen):
    def __init__(self, glyphs):
        super().__init__(glyphs); self.path = skia.Path()
    def _moveTo(self, p): self.path.moveTo(*p)
    def _lineTo(self, p): self.path.lineTo(*p)
    def _qCurveToOne(self, a, b): self.path.quadTo(*a, *b)
    def _curveToOne(self, a, b, c): self.path.cubicTo(*a, *b, *c)
    def _closePath(self): self.path.close()


def merged(glyphs, name, step):
    """The letter as one outline without overlaps, or None. A step rounds the points first: that frees the few letters
    whose edges lie almost on top of each other, which the merging tool gives up on."""
    shape = pathops.Path(); pen = shape.getPen(glyphSet=glyphs)
    glyphs[name].draw(Rounder(glyphs, pen, step) if step else pen)
    try: shape.simplify(fix_winding=True, keep_starting_points=True)
    except pathops.PathOpsError: return None
    return shape


def differs(own, made):
    """How many places differ by more than about two units, at one pixel a unit."""
    box = own.getBounds(); box.join(made.getBounds()); box.outset(4, 4)
    def dots(path):
        c = (img := skia.Surface(int(box.width()) + 1, int(box.height()) + 1)).getCanvas(); c.clear(skia.ColorWHITE)
        c.translate(-box.left(), -box.top()); c.drawPath(path, skia.Paint(AntiAlias=False))
        return img.makeImageSnapshot().toarray()[:, :, 0] < 128
    d = dots(own) != dots(made)
    return int((d[1:, 1:] & d[1:, :-1] & d[:-1, 1:] & d[:-1, :-1]).sum())


def num(v):
    v = round(v, 1)
    return str(int(v)) if v == int(v) else f"{v:.1f}".replace("0.", ".", 1) if abs(v) < 1 else f"{v:.1f}"


def svg_path(path):
    """SVG path data, y down, to a tenth of a unit; each step is measured from the rounded point before it, so nothing drifts."""
    out, at, start = [], (0, 0), (0, 0)
    def rel(*pts):
        text = ""
        for p in pts:
            for i in (0, 1):
                n = num(p[i] - at[i]); text += n if not text or n[0] == "-" else " " + n
        return text
    for verb, pts in path:
        pts = [(round(x, 1), round(-y, 1)) for x, y in pts]
        if verb == pathops.PathVerb.MOVE: out.append("M" + num(pts[0][0]) + " " + num(pts[0][1])); at = start = pts[0]
        elif verb == pathops.PathVerb.CLOSE: out.append("z"); at = start
        elif pts[-1] != at or len(pts) > 1:
            out.append({pathops.PathVerb.LINE: "l", pathops.PathVerb.QUAD: "q", pathops.PathVerb.CUBIC: "c"}[verb] + rel(*pts)); at = pts[-1]
    return "".join(out)


def one_weight(job):
    """Writes {character: [width, left, top, right, bottom, outline]} for one style and weight; returns (characters, faults)."""
    key, files, weight = job
    out, bad = {}, []
    for path in files:
        font = TTFont(path)
        cut = {a.axisTag: weight if a.axisTag == "wght" else min(SIZE, a.maxValue) if a.axisTag == "opsz" else a.defaultValue for a in font["fvar"].axes}
        instantiateVariableFont(font, cut, inplace=True)
        glyphs, unit = font.getGlyphSet(), 1000 / font["head"].unitsPerEm
        assert unit == 1, f"{path}: not 1000 units"
        for cp, name in font.getBestCmap().items():
            if not wanted(cp) or cp in out: continue
            own = SkiaPen(glyphs); glyphs[name].draw(own)
            for step in (0, 1, .5, .25, 2):
                shape, fault = merged(glyphs, name, step), "can't be merged"
                if shape is None: continue
                d = svg_path(shape); made = SkiaPen(None); parse_path(d, made)
                made.path.transform(skia.Matrix.Scale(1, -1))
                fault = differs(own.path, made.path)
                if not fault: break
            if fault: bad.append(f"{key} {weight} {chr(cp)} U+{cp:04X}: {fault if isinstance(fault, str) else f'{fault} places differ'}"); continue
            if not d: continue
            x0, y0, x1, y1 = shape.bounds
            out[cp] = [round(glyphs[name].width), *(round(v, 1) for v in (x0, -y1, x1, -y0)), d]
    with open(f"{OUT}/shapes/{key}-{weight}.json", "w", encoding="utf-8") as f:
        f.write("{\n" + ",\n".join(f"{json.dumps(chr(c), ensure_ascii=False)}:{json.dumps(v, separators=(',', ':'))}" for c, v in sorted(out.items())) + "\n}\n")
    return key, set(out), bad


def main():
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(f"{OUT}/shapes")
    found = styles(); key = lambda s: (re.sub(r"(?<=[a-z])(?=[A-Z])", "-", s[0]) + ("-italic" if s[1] else "")).lower()
    jobs = [(key(s), files, w) for s, files in found.items() for w, _ in WEIGHTS]
    with multiprocessing.Pool() as pool: done = pool.map(one_weight, jobs, chunksize=1)
    faults = [b for _, _, bad in done for b in bad]
    if faults: sys.exit("The merged outline differs from the font:\n" + "\n".join(faults))
    chars = {}
    for k, got, _ in done:
        if chars.setdefault(k, got) != got: sys.exit(f"{k}: not every weight has the same characters")
    rank = lambda c: (SETS.index(set_of(chr(c))), c)
    letters = [[chr(c), plain_name(chr(c)), set_of(chr(c)), ALSO.get(chr(c), "")] for c in sorted(set().union(*chars.values()), key=rank)]
    first = TTFont(next(iter(found.values()))[0])
    families = {}
    for fam, slanted in found:
        name = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", fam)
        families.setdefault(fam, {"name": name, "upright": None, "slanted": None})["slanted" if slanted else "upright"] = key((fam, slanted))
    json.dump({"version": f"{first['head'].fontRevision:.3f}", "line": [first["hhea"].ascent, first["hhea"].descent], "weights": WEIGHTS, "sets": SETS,
               "families": list(families.values()), "letters": letters}, open(f"{OUT}/letters.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    shutil.copy(f"{HERE}/letter_picker.html", f"{OUT}/index.html")
    sans = next(p for p in found["Sans", False] if os.path.basename(p).startswith("ArbuxSans["))
    shutil.copy(sans, f"{OUT}/ArbuxSans.woff2")
    size = sum(os.path.getsize(p) for p in glob.glob(f"{OUT}/**/*.*", recursive=True))
    print(f"{len(letters):,} characters, {len(found)} styles, {len(WEIGHTS)} weights: {len(jobs)} files, {size / 1e6:.1f} MB in build/picker/")


if __name__ == "__main__":
    main()
