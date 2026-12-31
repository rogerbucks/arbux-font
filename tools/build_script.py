"""Build one overseas script as its own preview font: Sans, variable weight and optical size, same masters as Arbux Sans.

    python3 tools/build_script.py hebrew      # build/scripts/ArbuxHebrewPreview[opsz,wght].ttf and .woff2

A preview stays out of fonts/, web/arbux.css and the releases until native readers approve it (docs/overseas-scripts.md).
A script module (tools/script_<name>.py) gives LETTERS, MARKS, COMPOSED, anchors() and height().
"""
import math, ast, glob, importlib, multiprocessing, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.designspaceLib import DesignSpaceDocument, AxisDescriptor, SourceDescriptor, InstanceDescriptor
from fontTools import varLib
from fontTools.ttLib import TTFont
import build_var as bv
import fit_lines
import varstroke as vs
from build_weights_demo import AIRYK
from glyphs import P
import numpy as np
from scipy.ndimage import maximum_filter1d, minimum_filter1d
from spacing import SCALE, _prof_arrays, auto_kern, near_by, optical_sidebearings

OUT = f"{bv.ROOT}/build/scripts"
WGHT = bv.WGHT                           # the strokes of Arbux Sans. Crowded letters stay lighter in ExtraBold: BOLD
TAGS = {"hebrew": "hebr", "armenian": "armn", "georgian": "geor", "korean": "hang", "arabic": "arab", "thai": "thai", "lao": "lao ", "hindi": "dev2", "bengali": "bng2", "punjabi": "gur2", "gujarati": "gjr2", "odia": "ory2", "tamil": "tml2", "telugu": "tel2", "kannada": "knd2", "malayalam": "mlm2", "sinhala": "sinh", "cherokee": "cher",
        "lisu": "lisu", "osage": "osge", "deseret": "dsrt", "shavian": "shaw", "olchiki": "olck", "tifinagh": "tfng",
        "osmanya": "osma", "sorasompeng": "sora", "mro": "mroo", "wancho": "wcho",
        "toto": "toto", "bassavah": "bass", "nagmundari": "nagm", "elbasan": "elba", "warangciti": "wara", "sunuwar": "sunu", "paucinhau": "pauc", "medefaidrin": "medf", "taile": "tale", "kayahli": "kali", "rejang": "rjng", "buginese": "bugi", "tagalog": "tglg", "hanunoo": "hano", "buhid": "buhd", "tagbanwa": "tagb", "vai": "vaii", "thaana": "thaa", "nko": "nko ", "adlam": "adlm", "rohingya": "rohg", "newtailue": "talu", "taiviet": "tavt", "sundanese": "sund", "limbu": "limb", "meeteimayek": "mtei", "lepcha": "lepc", "cham": "cham", "mandaic": "mand", "batak": "batk", "yezidi": "yezi", "tangsa": "tnsa", "pahawh": "hmng", "nyiakeng": "hmnp", "sylotinagri": "sylo", "saurashtra": "saur", "gunjala": "gong", "masaram": "gonm", "chakma": "cakm", "todhri": "todr"}
RTL = {"hebrew", "arabic", "thaana", "nko", "adlam", "rohingya", "mandaic", "yezidi"}
NAMES = {"olchiki": "Ol Chiki", "sorasompeng": "Sora Sompeng", "bassavah": "Bassa Vah", "nagmundari": "Nag Mundari", "warangciti": "Warang Citi", "paucinhau": "Pau Cin Hau", "taile": "Tai Le", "kayahli": "Kayah Li", "nko": "NKo", "rohingya": "Hanifi Rohingya", "newtailue": "New Tai Lue", "taiviet": "Tai Viet", "meeteimayek": "Meetei Mayek", "pahawh": "Pahawh Hmong", "nyiakeng": "Nyiakeng Hmong", "sylotinagri": "Syloti Nagri", "gunjala": "Gunjala Gondi", "masaram": "Masaram Gondi"}      # where the script's name is more than one word
# A newer script says this in its own module, so that several can be drawn at once without touching this file:
# SCRIPT = dict(tag="vith", lang="sq-Vith", name="Vithkuqi", rtl=False)      (name and rtl only where needed; lang puts it on the small scripts' reader page)
LANGS = {}
for _f in sorted(glob.glob(f"{os.path.dirname(os.path.abspath(__file__))}/script_*.py")):
    if _m := re.search(r"^SCRIPT = dict\((.*)\)", open(_f, encoding="utf8").read(), re.M):
        _k = os.path.basename(_f)[7:-3]; _d = ast.literal_eval("{" + re.sub(r"(\w+)=", r'"\1": ', _m[1]) + "}")
        TAGS[_k] = _d["tag"]
        if "name" in _d: NAMES[_k] = _d["name"]
        if _d.get("rtl"): RTL.add(_k)
        if "lang" in _d: LANGS[_k] = _d["lang"]
SPACE = 0.92               # word space in n-widths, as in Arbux Sans

CORNER_W = 66        # the tight bold ends of before 2026-12-30: the softer ones of the main fonts put dents in these drawings (docs/design-history.md)


def bold():
    """{script: (stroke of its ExtraBold, {letter: its own, if it is lighter})}, from tools/fit_overseas.py."""
    out = {}
    for line in open(BOLD_FILE, encoding="utf8") if os.path.exists(BOLD_FILE) else ():
        if line[0] != "#":
            script, all_, own = (x.strip() for x in line.split("|")); at, few = 0, {}
            for word in own.split():
                if word[-1] == ":": at = int(word[:-1])
                else: few[word] = at
            out[script] = int(all_), few
    return out


UNTIL_2026 = 128           # the ExtraBold of before: a letter with less in that file has the heights and widths of then too
BOLD_FILE = f"{os.path.dirname(os.path.abspath(__file__))}/overseas_bold.txt"
BOLD = bold()


def params(wght, opsz, mod=None, n=None):
    """The measures of a weight and size: of a script, or of one of its letters. All letters of a script have the same heights and widths, whatever
    their own stroke. At 10px and less ExtraBold is lighter, as in Arbux Sans."""
    all_ = W = WGHT[wght]
    if wght == 800 and mod:
        all_, own = BOLD.get(mod.__name__[7:], (W, {})); W = own.get(n, all_)
        if W < UNTIL_2026: all_ = UNTIL_2026
    wp = dict(bv.weight_params(all_), wght=wght)
    if "xh" in bv.OPSZ[opsz]:
        wp["xh"] = bv.OPSZ[opsz]["xh"] + (wp["xh"] - AIRYK["xh"])
    return P(**dict(AIRYK, **dict(bv.OPSZ[opsz], **wp), W=min(W, WGHT[wght] + bv.small_add(wght, opsz)) if wght > 400 else W + bv.WADD[opsz]))


def ways(mod):
    vs.SMOOTH_ENDS = False; vs.BENDS = True; vs.LEANING = getattr(mod, "LEANING", 0); vs.FOLD = getattr(mod, "FOLD", False)


def outline(mod, name, st, p, wght, opsz):
    R = (CORNER_W if wght > 400 else bv.WGHT[400]) + bv.WADD[opsz]
    ways(mod); return vs.planned((mod.__name__, name), st, p.W, regular=R)


NEAR = 40.7                # the least space beside a letter, before the text is set a little tighter: with less, heavy letters look as if they touch


def reference(mod, wght):
    """Spacing and kerning at the Text size: {letter: (advance, left side, ink width)}, {(left, right): kern}."""
    if hasattr(mod, "BARE"):
        return joined_reference(mod, wght)
    if hasattr(mod, "features"):
        return hanging_reference(mod, wght), {}
    if hasattr(mod, "advance"):                             # a script on a square grid: fixed widths, no kerning
        return None, {}
    p = params(wght, 16, mod); T = mod.height(p); met, shapes = {}, {}
    for n, (u, fn) in mod.LETTERS.items():
        if n in mod.COMPOSED:
            continue
        p = params(wght, 16, mod, n)
        pp = vs.union(outline(mod, n, fn(p)[0], p, wght, 16)); x0, _, x1, _ = pp.bounds
        z = mod.zone(n, p) if hasattr(mod, "zone") else ((0, T), 1.18)
        l = r = p.sb * mod.SIDES[n] if z is None else 0
        if z:
            l, r = (max(v, p.sb * 0.45, NEAR) for v in optical_sidebearings(pp, z[0], p.sb * z[1], 0.16 * (z[0][1] - z[0][0])))
        l, r = (v - t * p.cap for v, t in zip((l, r), getattr(mod, "TUCK", {}).get(n, (0, 0))))      # a sign that reaches under or over its neighbours
        met[n] = (round(l + x1 - x0 + r), round(l), x1 - x0); shapes[n] = (pp, round(l - x0), met[n][0])
    p = params(wght, 16, mod); kern = {} if not mod.KERNED else auto_kern(shapes, p, [n for n, (u, _) in mod.LETTERS.items() if u in mod.KERNED], factor=0.5, minimum=12)
    if wght == 800 and kern: keep_apart(shapes, p, kern)
    ok = getattr(mod, "kerned", lambda a, b: True); u = lambda n: mod.LETTERS[n][0]
    return met, {k: v for k, v in kern.items() if k[0] in shapes and k[1] in shapes and ok(u(k[0]), u(k[1]))}      # auto_kern adds Arbux Sans's own pairs


def keep_apart(shapes, p, kern, least=2 * NEAR):
    """Kerning in ExtraBold may not bring two letters nearer than `least`: with the heavy stroke they would look as if they touched."""
    prof = {n: _prof_arrays(shapes[n][0], shapes[n][1], p.desc, p.asc) for n in {n for k in kern for n in k if n in shapes}}; slack = round(least * SCALE)
    for (a, b), v in kern.items():
        if v < 0 and a in prof and b in prof:
            kern[a, b] = min(0, max(v, math.ceil(least - near_by(prof[a], shapes[a][2], prof[b], slack))))


def hanging_body(mod, n, p, wght, opsz):
    """Bounds and outline of a letter that hangs from a headline, without the headline and without strokes that reach over its neighbours."""
    st, at = mod.LETTERS[n][1](p); body = st[0 if at.get("nohead") else 1:len(st) - at.get("free", 0)]
    return outline(mod, n + "|body", body, p, wght, opsz), st, at


def hanging_reference(mod, wght):
    """Letters that hang from a headline: {letter: (space on the left, space on the right, width of the body)}. No kerning: the headline must not break."""
    p = params(wght, 16, mod); T = mod.height(p); met = {}
    for n in mod.LETTERS:
        p = params(wght, 16, mod, n)
        cs, _, at = hanging_body(mod, n, p, wght, 16); pp = vs.union(cs); x0, _, x1, _ = pp.bounds
        l = r = p.sb * 0.9 + at.get("pad", 0) * T
        if not at.get("bare") and "pad" not in at:
            l, r = (min(max(v, p.sb * 0.42), p.sb) for v in optical_sidebearings(pp, (0, T * 0.86), p.sb * mod.SIDES, 0.16 * T))
        met[n] = (l, r, x1 - x0)
    return met


def gap_kern(shapes, lefts, rights, p, same):
    """A gap inside a word must not look like a space: every pair gets the smallest gap that the pair `same` has, as far as a limit.
    Heights are blurred a little, so that a tail passing just under a letter still counts as near it."""
    lo, hi = -750, 1150; blur = max(3, round(p.xh * 0.10 * SCALE) * 2 + 1); L, R = {}, {}
    for g in {*lefts, *rights}:
        l, r = _prof_arrays(shapes[g][0], shapes[g][1], lo, hi); L[g] = minimum_filter1d(l, blur); R[g] = shapes[g][2] - maximum_filter1d(r, blur)
    gap = lambda a, b: float(np.min(R[a] + L[b])); want = gap(*same); out = {}
    for a in lefts:
        for b in rights:
            v = max(want - gap(a, b), -p.nw * 0.36); v = 2 * round((v if v < 0 else max(0, v - want * 0.45)) / 2)
            if abs(v) >= 8:
                out[a, b] = v
    return out


def joined_reference(mod, wght):
    """The same for a script whose letters join. A joined side has no space; a free side is measured on the letter without its dots.
    Kerning is between groups of letters that share a shape: {letter: (left side, right side)}, {(left group, right group): kern}."""
    p = params(wght, 16, mod); met, side, shapes = {}, {}, {}; mod.GROUPS.clear()
    if not mod.WIDE:                                        # letters with a sign wider than themselves, at any weight
        for w in WGHT:
            for n in mod.BARE:
                q = params(w, 16, mod, n)
                a, b = (vs.bounds(outline(mod, n + x, s, q, w, 16)) for x, s in (("", mod.LETTERS[n][1](q)[0]), ("|bare", mod.bare(n, q))))
                if b[0] - a[0] > 8 or a[2] - b[2] > 8:
                    mod.WIDE.add(n)
    for n, (_, fn) in mod.LETTERS.items():
        p = params(wght, 16, mod, n); st, given = fn(p); key = mod.BARE.get(n, n)
        if key not in side:
            pp = vs.union(outline(mod, f"{n}|bare", mod.bare(n, p), p, wght, 16)); (z, f) = mod.zone(n, p)
            side[key] = pp, [max(v, p.sb * 0.45, NEAR) for v in optical_sidebearings(pp, z, p.sb * f, 0.16 * p.xh)]
        pp, (l, r) = side[key]; full = vs.bounds(outline(mod, n, st, p, wght, 16)); b = pp.bounds
        l, r = max(l, 26 + b[0] - full[0]), max(r, 26 + full[2] - b[2])      # wide signs keep their own room
        l, r = (v + max(0, -t) * p.cap for v, t in zip((l, r), getattr(mod, "TUCK", {}).get(n, (0, 0))))      # a letter that asks for more room
        met[n] = (0 if given["xl"] is not None else l, 0 if given["xr"] is not None else r)
        g = mod.kern_group(n)
        if g:
            mod.GROUPS.setdefault(g, []).append(n)
            if g not in shapes:
                qq = vs.union(outline(mod, n, st, p, wght, 16)); x0, _, x1, _ = pp.bounds
                dx = l - x0 if given["xl"] is None else -given["xl"]; shapes[g] = (qq, dx, dx + (x1 + r if given["xr"] is None else given["xr"]))
    if not shapes:
        return met, {}
    p = params(wght, 16, mod); free = {g: (mod.LETTERS[ns[0]][1](p)[1]) for g, ns in mod.GROUPS.items()}
    return met, gap_kern(shapes, [g for g in shapes if free[g]["xr"] is None], [g for g in shapes if free[g]["xl"] is None], p, mod.KERN_TO)


def mark_code(mod, at, box, p, rtl):
    """GPOS: marks on letters, and a second mark beside the first, on the side where the text runs to."""
    gap = round(p.xh * 0.075); L = []
    pt = lambda x, y: f"<anchor {round(x)} {round(y)}>"
    cls = {}
    for n, (_, c, _) in mod.MARKS.items():
        cls.setdefault(c, []).append(n); L.append(f"markClass {n} {pt(0, 0)} @{c};")
    if not mod.MARKS:
        return ""
    side = {"bot": "bot", "botr": "bot", "top": "top", "topl": "top", "topr": "top", "hol": "top", "shin": "top", "sin": "top"}
    for n, (_, c, _) in mod.MARKS.items():
        if c in side:
            L.append(f"markClass {n} {pt(box[n][2] + gap if rtl else box[n][0] - gap, 0)} @{side[c]}_beside;")
    L.append("feature mark {\n lookup MARKS {")
    for n, a in at.items():
        L.append(f"  pos base {n} " + " ".join(f"{pt(*a[c])} mark @{c}" for c in cls) + ";")
    L.append(" } MARKS;\n} mark;\nfeature mkmk {")
    for s in ("bot", "top"):
        names = [n for n, (_, c, _) in mod.MARKS.items() if side.get(c) == s]
        L.append(f" lookup BESIDE_{s} {{\n  lookupflag MarkAttachmentType [{' '.join(names)}];")
        L += [f"  pos mark {n} {pt(box[n][0 if rtl else 2], 0)} mark @{s}_beside;" for n in names]
        L.append(f" }} BESIDE_{s};")
    lows = [n for n, (_, c, _) in mod.MARKS.items() if c == "low"]      # small letters below: the next one, or a sign below, goes under them
    if lows:
        names = lows + [n for n, (_, c, _) in mod.MARKS.items() if c == "bot"]
        L.append(f" lookup UNDER {{\n  lookupflag UseMarkFilteringSet [{' '.join(names)}];")
        L += [f"  pos mark {n} " + " ".join(f"{pt(0, box[n][1] - gap)} mark @{c}" for c in ("low", "bot") if c in cls) + ";" for n in lows]
        L.append(" } UNDER;")
    return "\n".join(L + ["} mkmk;"]) + "\n"


def master(script, mod, wght, opsz, ref, pairs, raw):
    p = params(wght, opsz, mod); met, kerns = ref
    tight = round(bv.TIGHTEN * 1000) if opsz in (16, 72) else 0
    adv_tight = tight + (round(bv.LARGE_TIGHTEN * 1000) if opsz == 72 else 0)
    glyphs, metrics, cmap, dxs, at, box = {}, {}, {0x20: "space"}, {}, {}, {}
    glyphs[".notdef"] = bv.missing_box(); metrics[".notdef"] = (500, 50)
    glyphs["space"] = TTGlyphPen(None).glyph(); metrics["space"] = (int(params(wght, 16).nw * getattr(mod, "SPACE", SPACE)) - adv_tight if met else 300, 0)
    for u in getattr(mod, "JOINERS", ()):                   # invisible characters that the font rules look for
        n = u if isinstance(u, str) else f"uni{u:04X}"; glyphs[n] = TTGlyphPen(None).glyph(); metrics[n] = (0, 0)      # a name instead of a code: only the rules put it in
        if n != u: cmap[u] = n
    raw[(wght, opsz)] = {}

    def add(n, st, dx, adv):
        cs = outline(mod, n, st, params(wght, opsz, mod, n), wght, opsz); pen = TTGlyphPen(None); vs.draw(cs, pen, dx=dx, nd=5)
        raw[(wght, opsz)][n] = (list(pen.points), list(pen.endPts), list(pen.types))
        g = pen.glyph(); glyphs[n] = g
        if st:                                              # a blank, such as the full-width space, has no points
            g.flags[0] |= 0x40
        metrics[n] = (adv, 0)

    for n in sorted(mod.LETTERS, key=lambda n: n in mod.COMPOSED):
        u, fn = mod.LETTERS[n]; own = params(wght, opsz, mod, n); st, given = fn(own)
        if hasattr(mod, "BARE"):                            # letters that join: the joined edges stay where they are drawn
            l, r = met[n]; x0, _, x1, _ = vs.bounds(outline(mod, f"{n}|bare", mod.bare(n, own), own, wght, opsz))
            dx = -given["xl"] if given["xl"] is not None else l - tight / 2 - x0
            add(n, st, dx, round(dx + (given["xr"] if given["xr"] is not None else x1 + r - tight / 2 - (adv_tight - tight))))
            if u is not None:
                cmap[u] = n
            given = dict(given, low=given.get("low", given["bot"])) if "bot" in given else given; at[n] = {c: (given[c][0] + dx, given[c][1]) for c in ("top", "bot", "low") if c in given}
            continue
        if hasattr(mod, "features"):                        # a headline: laid over the whole advance, so that neighbours run into one another
            cs, st, _ = hanging_body(mod, n, own, wght, opsz); x0, _, x1, _ = vs.bounds(cs); k = mod.K(own); top = mod.K(p); l, r, _ = met[n]
            a = given["lx"] * k.q if "lx" in given else x0 - l + tight / 2; z = given["rx"] * k.q if "rx" in given else x1 + r - tight / 2 - (adv_tight - tight)
            if not given.get("nohead"):
                g0, g1 = (v * k.q for v in given.get("gap", (0, 0)))      # a gap in the headline: two pieces
                st = ([mod.hg.headline(top, a, g0), mod.hg.headline(top, g1, z)] if g1 else [mod.hg.headline(top, given["head"] * k.q if "head" in given else a, z)]) + st[1:]
                for s in st[:2 if g1 else 1]: s.wf *= p.W / own.W      # as thick over a crowded letter as over its neighbours
            add(n, st, -a, round(z - a)); at[n] = {c: (x - a, y) for c, (x, y) in getattr(mod, "hang", mod.hg.anchors)(k, st[0 if given.get("nohead") else 1:], given).items()}
            if u is not None:
                cmap[u] = n
            continue
        if met is None:
            add(n, st, 0, mod.advance(n))
            if u is not None:                               # parts of a syllable have no code of their own
                cmap[u] = n
            continue
        base = mod.COMPOSED.get(n, n); adv, lsb, w = met[base]
        if n == base:
            x0, _, x1, _ = vs.bounds(outline(mod, n, st, own, wght, opsz))
            dxs[n] = lsb - (x1 - x0 - w) / 2 - tight / 2 - x0
        add(n, st, dxs[base], adv - adv_tight)
        if u is not None:
            cmap[u] = n
        at[n] = {c: (x + dxs[base], y) for c, (x, y) in mod.anchors(n, own, mod.LETTERS[base][1](own)[0], given).items()}
    for n, (u, c, fn) in mod.MARKS.items():
        own = params(wght, opsz, mod, n); st = fn(own); box[n] = vs.bounds(outline(mod, n, st, own, wght, opsz)); add(n, st, 0, 0)
        if u is not None:
            cmap[u] = n
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder([".notdef", "space", *(u if isinstance(u, str) else f"uni{u:04X}" for u in getattr(mod, "JOINERS", ())), *sorted(mod.LETTERS), *sorted(mod.MARKS)])
    fb.setupCharacterMap(cmap); fb.setupGlyf(glyphs)
    for n, g in glyphs.items():
        g.recalcBounds(fb.font["glyf"])
        if g.numberOfContours:
            metrics[n] = (metrics[n][0], g.xMin)
    fb.setupHorizontalMetrics(metrics); up, low = fit_lines.line(script); fb.setupHorizontalHeader(ascent=up, descent=low)
    fb.setupNameTable({"familyName": family(script), "styleName": "Regular",
                       "copyright": "Copyright 2026 The Arbux Font Project Authors (https://github.com/rogerbucks/arbux-font)",
                       "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
                       "licenseInfoURL": "https://openfontlicense.org"})
    fb.setupOS2(version=4, sTypoAscender=up, sTypoDescender=low, sTypoLineGap=0, usWinAscent=up + 50, usWinDescent=50 - low,
                sxHeight=round(p.xh), sCapHeight=p.cap, usWeightClass=400, fsSelection=0xC0)
    if getattr(mod, "ONE_WIDTH", False):
        fb.font["OS/2"].panose.bFamilyType, fb.font["OS/2"].panose.bProportion = 2, 9      # every character has the same width
    fb.setupPost(); bv.lines(fb.font, p.W, p.xh)
    fea = f"languagesystem DFLT dflt;\nlanguagesystem {TAGS[script]} dflt;\n" + (mod.RULES if hasattr(mod, "features") else getattr(mod, "FEATURES", ""))
    if mod.MARKS:
        fea += "table GDEF { GlyphClassDef [%s], , [%s], ; } GDEF;\n" % (" ".join(sorted(mod.LETTERS)), " ".join(sorted(mod.MARKS)))
    if pairs:
        fea += "feature kern {\n lookup KERN {\n  lookupflag IgnoreMarks;\n"
    if hasattr(mod, "BARE"):
        fea += "".join(f"  pos [{' '.join(mod.GROUPS[r])}] [{' '.join(mod.GROUPS[l])}] <{v} 0 {v} 0>;\n" for l, r in pairs for v in [kerns.get((l, r), 0)])
    for l, r in [] if hasattr(mod, "BARE") else pairs:      # right to left: the letter read first stands on the right
        v = kerns.get((l, r), 0)
        fea += f"  pos {r} {l} <{v} 0 {v} 0>;\n" if script in RTL else f"  pos {l} {r} {v};\n"
    fea += (" } KERN;\n} kern;\n" if pairs else "") + (mod.mark_code(at, box, p) if hasattr(mod, "mark_code") else mark_code(mod, at, box, p, script in RTL))
    addOpenTypeFeaturesFromString(fb.font, fea); fb.setupHead(unitsPerEm=1000)
    path = f"{OUT}/masters/{script}-wght{wght}-opsz{opsz}.ttf"
    os.makedirs(os.path.dirname(path), exist_ok=True); fb.save(path)
    return path


def family(script):
    return f"Arbux {NAMES.get(script, script.title())} Preview"


def font_path(script):
    """Where the font of a script goes: a font with one drawing for every size has no size in its name."""
    one = re.search(r"^SIZES = \(16,\)", open(f"{os.path.dirname(os.path.abspath(__file__))}/script_{script}.py", encoding="utf8").read(), re.M)
    return f"{OUT}/{family(script).replace(' ', '')}[{'wght' if one else 'opsz,wght'}].ttf"


def upright(path, woff2):
    """The measures of vertical text, for scripts that fill a square: every character is as high as its square, 880 above the line to 120 below it, whatever the height of a line is."""
    from fontTools.ttLib import newTable
    f = TTFont(path); glyf, hm = f["glyf"], f["hmtx"].metrics; em = f["head"].unitsPerEm; top = 880
    f["vmtx"] = vm = newTable("vmtx"); vm.metrics = {n: (em if hm[n][0] else 0, top - getattr(glyf[n], "yMax", top)) for n in f.getGlyphOrder()}
    f["vhea"] = vh = newTable("vhea"); vh.tableVersion, vh.ascent, vh.descent, vh.lineGap = 0x00011000, em // 2, -em // 2, 0
    vh.advanceHeightMax = em; vh.minTopSideBearing = vh.minBottomSideBearing = vh.yMaxExtent = 0      # recalculated on saving
    vh.caretSlopeRise, vh.caretSlopeRun, vh.caretOffset, vh.metricDataFormat, vh.numberOfVMetrics = 0, 1, 0, 0, len(vm.metrics)
    for i in range(4):
        setattr(vh, f"reserved{i + 1}", 0)
    f.save(path); f["post"].formatType = 3.0; f.flavor = "woff2"; f.save(woff2); return os.path.getsize(woff2)


def _run(wo): return _job(wo)


def main(script):
    import slim
    mod = importlib.import_module(f"script_{script}")
    refs = {w: reference(mod, w) for w in WGHT}
    if hasattr(mod, "features"):
        mod.RULES = mod.features(refs[400][0], mod.K(params(400, 16)))
    pairs = sorted(set().union(*(k for _, k in refs.values())))
    raw, ds = {}, DesignSpaceDocument()
    sizes = getattr(mod, "SIZES", list(bv.OPSZ))            # (16,): one drawing for every size, for the very large Chinese fonts
    for tag, name, lo, df, hi in [("wght", "Weight", 200, 400, 800), ("opsz", "Optical size", 5, 16, 72)][:1 + (len(sizes) > 1)]:
        a = AxisDescriptor(); a.tag, a.name, a.minimum, a.default, a.maximum = tag, name, lo, df, hi; ds.addAxis(a)
    where = [(w, o) for w in WGHT for o in sizes]; paths = [master(script, mod, *where[0], refs[where[0][0]], pairs, raw)]
    global _job                                             # the first master settles every stroke's plan; the others follow it, side by side
    _job = lambda wo: (lambda r: (master(script, mod, *wo, refs[wo[0]], pairs, r), r))({})
    with multiprocessing.get_context("fork").Pool(min(4, os.cpu_count())) as pool:
        for path, r in pool.imap(_run, where[1:]):
            paths.append(path); raw.update(r)
    for (w, o), path in zip(where, paths):
        s = SourceDescriptor(); s.path = path
        s.location = {"Weight": w, "Optical size": o} if len(sizes) > 1 else {"Weight": w}; ds.addSource(s)
    for w, sty in ((200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")):
        i = InstanceDescriptor(); i.familyName, i.styleName, i.location = family(script), sty, {"Weight": w, "Optical size": 16} if len(sizes) > 1 else {"Weight": w}; ds.addInstance(i)
    vf, _, _ = varLib.build(ds)
    bv.add_avar(vf, bend=False)                             # Bold keeps the stroke that it has in Arbux Sans, however heavy ExtraBold is
    vf["avar"].segments["wght"][0.75] = min(0.75, round((bv.BOLD - WGHT[400]) / (BOLD.get(script, (WGHT[800],))[0] - WGHT[400]), 4))
    bv.add_stat(vf, False); bv.finalize(vf, family(script), "Regular")
    base = font_path(script)[:-4]
    os.makedirs(f"{OUT}/unslimmed", exist_ok=True)
    un = f"{OUT}/unslimmed/{os.path.basename(base)}.ttf"; vf.save(un)
    size, info = slim.slim(un, raw, f"{OUT}/masters/{script}-%s.ttf", base + ".woff2", base + ".ttf")
    if hasattr(mod, "finish"):
        size = mod.finish(base + ".ttf", base + ".woff2"); vf = TTFont(base + ".ttf")
    if getattr(mod, "VERTICAL", False):
        size = upright(base + ".ttf", base + ".woff2")
    print(f"{family(script)}: {len(vf.getBestCmap())} characters, {len(pairs)} kerning pairs, WOFF2 {size / 1024:.1f} KB", info)
    return base + ".ttf"


if __name__ == "__main__":
    main(sys.argv[1])
