"""Build Arbux Math: the letters, figures and maths signs of Arbux Sans, with the layout table (MATH) that equation software needs.

The table says how high powers and fractions sit, how thick lines are, and which taller drawing of a bracket, root or sum to use around tall
contents. Without it a browser or Word can't set an equation in Arbux. Signs that stretch keep their stroke: each taller one is drawn from the
same skeleton, and past the tallest one the sign is put together from the bracket pieces that Unicode has.
One weight, Regular, as equation fonts usually have. Output: build/var/static/ArbuxMath-Regular (TTF, OTF, WOFF2).

    python3 tools/build_math.py       # after build_var.py, a few seconds
"""
import math, os, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
import skia
from fontTools import subset
from fontTools.otlLib.builder import buildMathTable
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
import build_static, build_var as bv, varstroke as vs, webfonts
from glyphs import G, P, S
from accents import _bounds

FAMILY = "Arbux Math"
AXIS = 281                       # height of the middle of + and =, and of fraction lines
RULE = 64                        # thickness of fraction lines and root bars, a little under the letters' stroke
JOIN = 36                        # how far the root bar overlaps the end of the root sign, half its stroke
HEIGHTS = [1.35, 1.8, 2.4, 3.2]  # taller brackets and roots, against the ordinary one
WIDER = [1.1, 1.2, 1.3, 1.4]     # their width, the same way
FENCES = ["parenleft", "parenright", "bracketleft", "bracketright", "braceleft", "braceright", "uni27E8", "uni27E9", "uni2308", "uni2309", "uni230A", "uni230B"]
BARS = ["bar", "uni2016", "uni2225", "slash"]
BIG = {**{n: 1.45 for n in ("summation", "product", "uni2210", "uni22C0", "uni22C1", "uni22C2", "uni22C3", "uni2A00", "uni2A01", "uni2A02", "uni2A04", "uni2A06")},
       **{n: 1.9 for n in ("integral", "uni222C", "uni222D", "uni222E", "uni222F", "uni2230")}}      # one larger size, for equations on a line of their own
ACROSS = ["uni0302", "tildecomb", "uni20D7", "uni0305", "uni0332", "circumflex", "tilde", "macron", "uni203E", "uni23DC", "uni23DD", "uni23DE", "uni23DF", "uni23B4", "uni23B5"]
ARROWS = ["arrowleft", "arrowright", "arrowboth", "arrowdblleft", "arrowdblright", "arrowdblboth", "uni21A6", "uni21CC"]      # only their shaft grows, so the heads keep their shape
WIDTHS = [1.6, 2.4, 3.6, 5.4]
# bottom, extender, top (with a middle for braces), from Unicode's bracket pieces
PIECES = {"parenleft": ("239D", "239C", "239B"), "parenright": ("23A0", "239F", "239E"), "bracketleft": ("23A3", "23A2", "23A1"), "bracketright": ("23A6", "23A5", "23A4"),
          "braceleft": ("23A9", "23AA", "23A8", "23AA", "23A7"), "braceright": ("23AD", "23AA", "23AC", "23AA", "23AB"), "uni2308": ("23A2", "23A1"), "uni230A": ("23A3", "23A2"),
          "uni2309": ("23A5", "23A4"), "uni230B": ("23A6", "23A5"), "bar": ("23D0", "23D0")}
STRAIGHT = {"uni239C", "uni239F", "uni23A2", "uni23A5", "uni23AA"}      # the pieces that repeat
CONSTANTS = dict(
    ScriptPercentScaleDown=72, ScriptScriptPercentScaleDown=58, DelimitedSubFormulaMinHeight=1300, DisplayOperatorMinHeight=1100, MathLeading=150, AxisHeight=AXIS,
    AccentBaseHeight=562, FlattenedAccentBaseHeight=700, SubscriptShiftDown=170, SubscriptTopMax=450, SubscriptBaselineDropMin=100, SuperscriptShiftUp=390,
    SuperscriptShiftUpCramped=320, SuperscriptBottomMin=140, SuperscriptBaselineDropMax=250, SubSuperscriptGapMin=4 * RULE, SuperscriptBottomMaxWithSubscript=450, SpaceAfterScript=50,
    UpperLimitGapMin=130, UpperLimitBaselineRiseMin=200, LowerLimitGapMin=130, LowerLimitBaselineDropMin=600,
    StackTopShiftUp=480, StackTopDisplayStyleShiftUp=720, StackBottomShiftDown=360, StackBottomDisplayStyleShiftDown=700, StackGapMin=3 * RULE, StackDisplayStyleGapMin=7 * RULE,
    StretchStackTopShiftUp=200, StretchStackBottomShiftDown=600, StretchStackGapAboveMin=130, StretchStackGapBelowMin=130,
    FractionNumeratorShiftUp=430, FractionNumeratorDisplayStyleShiftUp=690, FractionDenominatorShiftDown=370, FractionDenominatorDisplayStyleShiftDown=700,
    FractionNumeratorGapMin=RULE, FractionNumDisplayStyleGapMin=2 * RULE, FractionRuleThickness=RULE, FractionDenominatorGapMin=RULE, FractionDenomDisplayStyleGapMin=2 * RULE,
    SkewedFractionHorizontalGap=350, SkewedFractionVerticalGap=70, OverbarVerticalGap=2 * RULE, OverbarRuleThickness=RULE, OverbarExtraAscender=RULE,
    UnderbarVerticalGap=2 * RULE, UnderbarRuleThickness=RULE, UnderbarExtraDescender=RULE,
    RadicalVerticalGap=80, RadicalDisplayStyleVerticalGap=140, RadicalRuleThickness=72, RadicalExtraAscender=RULE, RadicalKernBeforeDegree=200, RadicalKernAfterDegree=-300,
    RadicalDegreeBottomRaisePercent=60)


def wanted(u):
    """The first character set, and everything of Unicode that equations use."""
    return (unicodedata.category(chr(u)) == "Sm" or any(a <= u <= b for a, b in ((0x300, 0x36F), (0x2000, 0x206F), (0x20D0, 0x20FF), (0x2100, 0x214F), (0x2190, 0x22FF), (0x2308, 0x230B),
                                                        (0x239B, 0x23BD), (0x23D0, 0x23D0), (0x23DC, 0x23E1), (0x25A0, 0x25FF), (0x27C0, 0x27FF), (0x2900, 0x2AFF), (0x1D400, 0x1D7FF))))


def lengthened(path, by):
    """The same line with everything right of the middle (0) moved right and everything left of it moved left."""
    out = skia.Path()
    for verb, pts in path:
        pts = [(q.x() + math.copysign(by, q.x()) * (abs(q.x()) > 1), q.y()) for q in pts]
        if verb == skia.Path.kMove_Verb:
            out.moveTo(*pts[0])
        elif verb == skia.Path.kLine_Verb:
            out.lineTo(*pts[1])
        elif verb == skia.Path.kClose_Verb:
            out.close()
        elif verb != skia.Path.kDone_Verb:
            return None                            # a curve
    return out


def stretched(name, sx, sy, middle, shaft=False):
    """The strokes of a glyph drawn sx times as wide and sy times as tall about a height, with the stroke as thick as before.
    shaft: grow only in the middle, for arrows."""
    p = P(**dict(bv.AIRYK, **bv.weight_params(bv.WGHT[400]), W=bv.WGHT[400]))
    st = G[name][1](p)[0]; t = skia.Matrix(); t.setScale(sx, sy, 0, middle)
    if shaft:
        x0, _, x1, _ = _bounds(st); move = skia.Matrix(); move.setTranslate(-(x0 + x1) / 2, 0)
    for s in st:
        if isinstance(s, S) and shaft:
            s.p.transform(move); s.p = lengthened(s.p, (x1 - x0) * (sx - 1) / 2)
            if s.p is None:
                return None, None
        elif isinstance(s, S):
            s.p.transform(t)
        else:
            return None, None                      # a solid shape or a dot would stretch out of shape
    return st, bv.WGHT[400] * bv.wscale(name, bv.WGHT[400])


def add(font, name, base, contours):
    """A new glyph with the side spacing of the one it stands in for."""
    glyf, hmtx = font["glyf"], font["hmtx"]; adv, lsb = hmtx[base]; b = glyf[base]; x0, _, x1, _ = vs.bounds(contours)
    pen = TTGlyphPen(None); mark = adv == 0
    vs.draw(contours, pen, dx=(b.xMin + b.xMax) / 2 - (x0 + x1) / 2 if mark else b.xMin - x0); g = pen.glyph(); g.flags[0] |= 0x40
    font.setGlyphOrder([n for n in font.getGlyphOrder() if n != name] + [name]); glyf.glyphs[name] = g; glyf.glyphOrder = font.getGlyphOrder(); g.recalcBounds(glyf)
    hmtx[name] = (0 if mark else round(adv - (b.xMax - b.xMin) + x1 - x0), g.xMin)


def grow(font, name, steps, middle, shaft=False):
    """Draw the larger sizes of a sign. Returns the names, smallest first."""
    made = [name]
    for i, (sx, sy) in enumerate(steps, 1):
        st, w = stretched(name, sx, sy, middle, shaft)
        if st is None:
            return made
        n = f"{name}.v{i}"; add(font, n, name, vs.planned(("math", n), st, w, regular=w, slant=0)); made.append(n)
    return made


def assembly(font, names):
    """The parts of a sign of any height. The straight ends of neighbouring pieces overlap, so no seam shows."""
    glyf, out = font["glyf"], []
    for i, n in enumerate(names):
        g = glyf[n]; full = g.yMax - g.yMin
        repeats = n in STRAIGHT or i and n == names[0]
        out.append((n, 1 if repeats else 0, 0 if i == 0 and not repeats else 300, 0 if i == len(names) - 1 and not repeats else 300, full))
    return out


def bare_radical(P):
    """The root sign without its short bar at the top. Chrome draws the bar of the root centred on the top of the sign, half a line higher than
    other browsers, so a bar of the sign's own shows as a step (issue 381). The sign ends where the browser's bar begins."""
    w = P.w
    return [S(0, P.cap * 0.44).L(P.nw * 0.16, P.cap * 0.50).L(P.nw * 0.42, w).L(P.nw * 0.80, P.cap - w)], "O", "O"


def join_radical(font, names):
    """The browser starts the bar at the advance width: end the advance on the sign's last stroke, not a side space further on."""
    glyf, hmtx = font["glyf"], font["hmtx"]
    for n in names:
        glyf[n].recalcBounds(glyf); hmtx[n] = (glyf[n].xMax - JOIN, hmtx[n][1])


def lean(font):
    """Slanted maths letters: how far each leans past its own width (for powers), and where an accent goes."""
    cmap, glyf, hmtx, tilt = font.getBestCmap(), font["glyf"], font["hmtx"], math.tan(math.radians(bv.SLANT)); past, top = {}, {}
    for u, n in cmap.items():
        name = unicodedata.name(chr(u), ""); g = glyf[n]
        if not (0x1D400 <= u < 0x1D7CE or u == 0x210E) or not g.numberOfContours:
            continue
        slanted = "ITALIC" in name
        top[n] = round((g.xMin + g.xMax) / 2 + (tilt * (g.yMax - g.yMin) / 2 if slanted else 0))
        if slanted:
            past[n] = max(0, round(g.xMax - hmtx[n][0] + 45))
    return past, top


def main():
    font = build_static.pinned(f"{bv.OUT}/unslimmed/ArbuxSans[opsz,wght].ttf", 400, updateFontNames=False)
    codes = {u for u in font.getBestCmap() if wanted(u)} | webfonts.first(font)
    o = subset.Options(); o.layout_features = ["*"]; o.notdef_outline = o.glyph_names = True; o.name_IDs = o.name_languages = ["*"]; o.drop_tables = []; o.recalc_timestamp = False
    cmap = font.getBestCmap(); lost = [n for n in (*FENCES, *BARS, *BIG, *ACROSS, *ARROWS, "radical") if n not in font["glyf"].glyphs]
    s = subset.Subsetter(o); s.populate(unicodes=codes); s.subset(font)
    G["radical"] = (G["radical"][0], bare_radical)
    st, w = stretched("radical", 1, 1, AXIS)
    add(font, "radical", "radical", vs.planned(("math", "radical"), st, w, regular=w, slant=0))
    join_radical(font, ["radical"])
    up, wide = {}, {}
    for n in FENCES + BARS + ["radical"]:
        if n not in lost:
            up[n] = grow(font, n, list(zip([1] * 4 if n in BARS else WIDER, HEIGHTS)), AXIS)
    join_radical(font, up["radical"][1:])
    for n, k in BIG.items():
        if n not in lost:
            up[n] = grow(font, n, [((1 + k) / 2, k)], AXIS)
    for n in ACROSS:
        if n not in lost:
            wide[n] = grow(font, n, [(w, 1) for w in WIDTHS], 0)
    for n in ARROWS:
        if n not in lost:
            wide[n] = grow(font, n, [(w, 1) for w in WIDTHS], 0, shaft=True)
    if lost:
        sys.exit("Arbux Math: Arbux Sans has no " + ", ".join(lost))
    build_static.remove_overlaps(font)
    glyf = font["glyf"]; tall = lambda g: glyf[g].yMax - glyf[g].yMin; across = lambda g: glyf[g].xMax - glyf[g].xMin
    parts = {n: [f"uni{c}" for c in names] for n, names in PIECES.items()}
    cm = font.getBestCmap(); parts = {n: [cm[int(c[3:], 16)] for c in names] for n, names in parts.items()}
    past, top = lean(font); past.update({n: 90 if not n.endswith(".v1") else 170 for g in ("integral", "uni222C", "uni222D", "uni222E", "uni222F", "uni2230") for n in up[g]})
    buildMathTable(font, constants=CONSTANTS, italicsCorrections=past, topAccentAttachments=top, extendedShapes={g for v in up.values() for g in v}, minConnectorOverlap=90,
                   vertGlyphVariants={n: [(g, tall(g)) for g in v] for n, v in up.items()}, horizGlyphVariants={n: [(g, across(g)) for g in v] for n, v in wide.items()},
                   vertGlyphAssembly={n: [assembly(font, p), 0] for n, p in parts.items()})
    ps = FAMILY.replace(" ", "") + "-Regular"; name = font["name"]; name.removeNames(nameID=25)
    for i, v in ((1, FAMILY), (2, "Regular"), (3, f"{bv.VERSION:.3f};{bv.VENDOR};{ps}"), (4, FAMILY), (6, ps)):
        name.setName(v, i, 3, 1, 0x409)
    font["OS/2"].usWeightClass = 400
    low, high = build_static._ybounds(font); font["OS/2"].usWinAscent = max(font["OS/2"].usWinAscent, round(high)); font["OS/2"].usWinDescent = max(font["OS/2"].usWinDescent, round(-low))
    font["OS/2"].recalcAvgCharWidth(font); font["OS/2"].recalcUnicodeRanges(font)
    os.makedirs(build_static.OUT, exist_ok=True); out = f"{build_static.OUT}/{ps}"
    font.save(out + ".ttf"); build_static.save_otf(out + ".ttf", out + ".otf")
    web = TTFont(out + ".ttf"); web["post"].formatType = 3.0; web.flavor = "woff2"; web.save(out + ".woff2")
    print("maths:", len(font.getBestCmap()), "characters,", sum(len(v) - 1 for v in (*up.values(), *wide.values())), "larger drawings,", os.path.getsize(out + ".woff2") // 1000, "KB")


if __name__ == "__main__":
    main()
