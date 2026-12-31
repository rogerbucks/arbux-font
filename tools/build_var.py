"""Build the Arbux Sans variable font (wght, opsz, GRAD) from the locked D design.

Axes
  wght 200-800, default 400. Roger's chosen stroke (W=66, shown as 'Light' in the demos) is the
       Regular (400) master, so apps get it without setting a weight. 200 -> W44, 800 -> W128 (see weight_params).
  opsz 5-72 (CSS px), default 16. Masters at 5 (Micro), 10 (Caption) and 16 (Text).
       Text (>= 16px) tightens spacing by TIGHTEN em; from 10px down it is C's airy spacing.

  GRAD -100-0, default 0. Thinner strokes with the same widths and kerning, so text doesn't move: light text on a dark
       background looks bolder than it is, and about -50 evens that out. One extra master, at Regular and the text size, serves every weight and size.

Every glyph is drawn with tools/varstroke.py, so all masters are point-compatible.
Overlaps are kept (OVERLAP_SIMPLE flag); the static fonts remove them.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.designspaceLib import DesignSpaceDocument, AxisDescriptor, SourceDescriptor, InstanceDescriptor
from fontTools import varLib
from fontTools.ttLib import TTFont
import build_preview as bp
from glyphs import G, GLYPH_ORDER, P, LINE_TOP, LINE_BOTTOM
from build_caption import TEXT, CAPTION, MICRO
from build_weights_demo import AIRYK
import math
import pathops
import skia
from skeleton import Dot
import varstroke as vs
from accents import COMPOSITE, _bounds, kern_fea
import more_marks as mm
from more_grid import FIXED, GRID, UPRIGHT
from solid import Cut
import features
import headline
import local_forms
from extras import WSCALE, wscale

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/build/var"
TIGHTEN = 0.02                     # em removed per glyph at >= 16px (Roger: D at -2%)
# Roger 2026-12-22 (book test, Option 3): Sans is slightly bolder at every size. Each master is drawn as the old
# font looked 40 weight units heavier (Regular = old 440, Light = old 240); ExtraBold stays as it was.
# Mono matches (Roger 2026-12-22, "Yes, match Sans").
# ExtraBold: 148 (Roger, 2026-12-31, "Stroke 148"; it was 128, about as dark as the SemiBold of other fonts). Bold keeps the 114 it had:
# heavy_step() bends the axis there, so nothing up to Bold changes.
# Mono: 112 in ExtraBold, for every letter and figure ("Everything 112, m and w 104"; docs/design-spec.md, Weight).
WGHT = {200: 48, 400: 72, 800: 148}
MONO_WGHT = {200: 48, 400: 72, 800: 112}
BOLD = 114                         # the stroke at 700
FULL = 128                         # the stroke at which the corrections for bold letters (P.bold) count in full
corner = vs.corner                 # how round the ends of a stroke are
# Small sizes (Roger 2026-12-22, Option 2 shapes): tall letters (h d l) stand taller and small letters a little
# lower, so h is not read as n below 16px.
OPSZ = {16: {}, 72: {}, 10: dict(xh=578, asc=775), 5: dict(xh=590, asc=800, desc=MICRO["desc"])}
MONO_OPSZ = OPSZ                   # Mono: same small-size shapes as Sans (Roger 2026-12-22)
WADD = {16: 0, 72: 0, 10: 10, 5: 18}       # small sizes: a little heavier, added (not scaled) so bold stays sane
# ExtraBold goes the other way (Roger 2026-12-29, "lighter small bold"): with its full stroke the gaps inside e and s
# close at 10 to 13px. Bold and SemiBold, between it and Regular, get lighter with it. Tested in qa_small.py.
SMALL_BOLD = 114                           # the stroke of ExtraBold at 10px and less


def small_add(wght, opsz, strokes=None):
    """Stroke added to a master of the main fonts at a small size."""
    return min(WADD[opsz], SMALL_BOLD - (strokes or WGHT)[wght]) if wght > 400 and WADD[opsz] else WADD[opsz]


def small_air(wght, opsz, strokes=None):
    """What small bold gave up of its stroke. The gaps between accents and letters keep the room they had for it (P.air)."""
    return WADD[opsz] - small_add(wght, opsz, strokes)


# Display sizes (Roger: "slightly tighter on letters above 28pt", and a-d in "Reading"). The 72 master has the
# Text shapes with tighter spacing; an avar map holds opsz 16-36 at the Text design, so nothing changes below
# about 28pt (37px) and the tightening grows gradually to 72px. Only spacing and kerning change: half the
# space comes off each side, so a letter stays in the middle of its width.
# Display spacing (Roger 2026-12-22: "Reading" still loose at 27pt and 36pt). Text spacing holds to LARGE_FROM px,
# tightens to 60% by 36px (27pt) and is full from LARGE_FULL px (36pt) up; avar does the ramp.
LARGE_TIGHTEN = 0.020                # em removed per glyph when full, on top of TIGHTEN (was 0.015, full only at 72px)
LARGE_FROM = 24                      # px (18pt): spacing starts tightening above this optical size (was 36)
LARGE_MID = (36, 0.6)                # px, share of the full amount reached there
LARGE_FULL = 48                      # px (36pt): full amount from here up
FAMILY = "Arbux Sans"                # build_narrow.py sets this and AIRYK to draw the narrower family
AXES = [("wght", "Weight", 200, 400, 800), ("opsz", "Optical size", 5, 16, 72), ("GRAD", "Grade", -100, 0, 0)]
THINNEST = -100                      # the grade of the extra master
GRADE = 14                           # units of stroke taken off there (Regular's is 72)


def place(at):
    """File name part of a master: weight, size and, for the thinner one, its grade."""
    return "wght%d-opsz%d" % at[:2] + (f"-grade{at[2]}" if len(at) > 2 else "")


W_TEXT = 66


def weight_params(W, top=None):
    """Weight compensation, so heavy weights keep their counters and their spacing balance.

    Strokes grow inward as well as outward, so without help the counters of a, e, s, 8, B shrink
    while the gaps between letters stay the same: the eye reads that as loose spacing and clogged
    letters. Heavy masters therefore get wider letters (most of the added weight goes to width),
    smaller sidebearings, a touch more x-height, and per-glyph fixes keyed on `bold`.
    top: the stroke of an ExtraBold that is lighter than FULL (Arbux Mono). Its letters are as wide as with FULL, or those inside circles shrink.
    """
    d = W - W_TEXT; bold = max(0.0, d) / (FULL - W_TEXT)
    if top and top < FULL and W > WGHT[400]: d = WGHT[400] + (W - WGHT[400]) * (FULL - WGHT[400]) / (top - WGHT[400]) - W_TEXT
    hv = max(0.0, d)
    lo, mid, hi = WGHT[200], WGHT[400], top or WGHT[800]
    wght = 400 + 200 * (W - mid) / (mid - lo) if W < mid else 400 + 400 * (W - mid) / (hi - mid)
    return dict(wght=wght, nw=AIRYK["nw"] + 0.75 * hv, capw=AIRYK["capw"] + 0.75 * hv,
                sb=AIRYK["sb"] + 0.15 * min(d, 0) - 0.35 * hv, xh=round(AIRYK["xh"] + 0.25 * hv),
                bold=bold)


ITALIC = dict(lean=True)      # italic: slanted
SLANT = 12.0                        # degrees (was 9: too upright in v w x z e o c s; Roger, 2026-12-23)


def reference(W, italic=False):
    """Optical spacing + kerning of the airy Text design at stroke W (the static build)."""
    extra = ITALIC if italic else {}
    bp.build("B", over=dict(AIRYK, W=W, regular=corner(W), **weight_params(W), **extra), tag=f"VarRef{'It' if italic else ''}{round(W)}",
             out=f"{OUT}/ref")
    return dict(metrics=dict(bp.LAST["metrics"]), kerns=dict(bp.LAST["kerns"]), space=bp.LAST["space"])


def slant(strokes, P):
    """Lean the skeleton (not the outline), so strokes keep their weight."""
    t = math.tan(math.radians(SLANT)); c = P.xh / 2
    mt = skia.Matrix(); mt.setSkew(t, 0, 0, c)
    out = []
    for s in strokes:
        if isinstance(s, Dot):
            out.append(Dot(s.x + t * (s.y - c), s.y, s.r))
        else:
            s.p.transform(mt); out.append(s)
    return out


def lean_aside(cs, P, still=False):
    """How far to move a slanted outline, centred by its box, so that it stands where the upright letter stands. Centred, the
    bowl of d slid 40 to the left, because its top leans over (Roger, 2026-12-29). Measured by standing the outline up again.
    still: a solid picture, one outline in every master. It takes Regular's middle height, or it would move a little between weights."""
    t = math.tan(math.radians(SLANT)); path = pathops.Path()
    vs.draw(cs, TransformPen(path.getPen(), (1, 0, -t, 1, t * P.xh / 2, 0)), nd=3)
    a, _, b, _ = vs.bounds(cs); c, _, d, _ = path.bounds
    return (a + b - c - d) / 2 + (t * (P.xh - AIRYK["xh"]) / 2 if still else 0)


def slant_x(P):
    """Where slant() moves a point: used for the anchors that place accents."""
    t = math.tan(math.radians(SLANT))
    return lambda x, y: x + t * (y - P.xh / 2)


def anchor(strokes, P, name=None):
    """Upright anchor of a letter for combining accents: its middle (a note: the middle of its head), and the heights of
    its top and bottom."""
    box = _bounds(strokes)
    if name and features.tailed(name, getattr(P, "lean", False)):                     # over the round part of the a, not over its tail as well
        return P.nw * 0.52, *mm.anchor_heights(P, box)
    return box[0] + mm.NOTES.get(name, (box[2] - box[0]) / 2), *mm.anchor_heights(P, box)


def missing_box(x0=50, y0=0, x1=450, y1=700, line=50):
    """.notdef, the sign for a character the font doesn't have: a hollow box. The inside runs the other way round, or it would fill in."""
    pen = TTGlyphPen(None)
    a, b, c, d = x0 + line, y0 + line, x1 - line, y1 - line
    for corners in ([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], [(a, b), (c, b), (c, d), (a, d)]):
        pen.moveTo(corners[0])
        for xy in corners[1:]:
            pen.lineTo(xy)
        pen.closePath()
    return pen.glyph()


def master(wght, opsz, ref, kern_pairs, italic=False, grade=0):
    import accents; accents.box_all()                # nothing rises above or sinks below the line box
    at = (wght, opsz, grade) if grade else (wght, opsz); thin = round(GRADE * grade / 100)
    W = WGHT[wght] + small_add(wght, opsz) + thin
    wp = weight_params(WGHT[wght])
    if "xh" in OPSZ[opsz]:
        wp["xh"] = OPSZ[opsz]["xh"] + (wp["xh"] - AIRYK["xh"])
    p = P(**dict(AIRYK, **dict(OPSZ[opsz], **wp), W=W, air=small_air(wght, opsz), **(ITALIC if italic else {})))
    adv_tight = (round(TIGHTEN * 1000) if opsz in (16, 72) else 0) + (round(LARGE_TIGHTEN * 1000) if opsz == 72 else 0)   # taken off equally left and right
    glyphs, metrics, cmap = {}, {}, {0x20: "space"}
    glyphs[".notdef"] = missing_box(); metrics[".notdef"] = (500, 50)
    glyphs["space"] = TTGlyphPen(None).glyph(); metrics["space"] = (ref["space"] - adv_tight, 0)
    dxs, anchors, mark_box = {}, {}, {}
    takes_accents = set(mm.bases())
    mark_dx = mm.default_dx("", ref["metrics"]["n"][0])
    for name, (uni, fn) in G.items():
        st = fn(p)[0]
        still = name in ref["still"] or name in FIXED                           # a solid picture: one outline, one spacing in every master
        if not st:                                             # the blank braille cell
            glyphs[name] = TTGlyphPen(None).glyph(); metrics[name] = (ref["metrics"][name][0], 0); cmap[uni] = name
            RAW.setdefault(italic, {}).setdefault(at, {})[name] = ([], [], [])
            continue
        lean = italic and name not in GRID and name not in UPRIGHT
        if name in takes_accents:
            anchors[name] = anchor(st, p, name)
        sw = W * wscale(name, W); drawn = slant(st, p) if lean else st
        R = corner(sw) if wght > 400 else sw
        if opsz == 72 and headline.corrected(name, uni) and headline.drawable(st):
            base = COMPOSITE.get(name, name); marks_ = len(st) - len(G[base][1](p)[0]) if name in COMPOSITE else 0
            drawn, k, lean_ = headline.adjust(drawn, p, sw, wght, headline.small(name, uni), SLANT if lean else 0, max(0, marks_))
            cs = headline.squashed(vs.planned(("sans", italic, name), drawn, sw, regular=R, slant=lean_), k)
        else:
            cs = vs.planned(("sans", italic, name), drawn, sw, regular=R, slant=SLANT if lean else 0)
        xmin, ymin, xmax, ymax = vs.bounds(cs)
        adv0, lsb0, w0 = ref["metrics"][name]
        if name in GRID:
            dx = 0
        elif name in mm.MARKS:
            dx = mm.default_dx(name, ref["metrics"]["n"][0]); mark_box[name] = (xmin, ymin, xmax, ymax)
        elif name in COMPOSITE:                                # sit on the base letter, plus its extra air
            dx = dxs[COMPOSITE[name]] + (adv0 - ref["metrics"][COMPOSITE[name]][0]) / 2
        else:
            lsb = lsb0 - ((xmax - xmin) - w0) / 2 - (0 if still else adv_tight / 2)  # centre in the advance at this size
            dx = lsb - xmin + (lean_aside(cs, p, still) if lean else 0)
        dxs[name] = dx
        pen = TTGlyphPen(None)
        vs.draw(cs, pen, dx=dx, nd=5)                           # unrounded: kept for slim.py
        RAW.setdefault(italic, {}).setdefault(at, {})[name] = (list(pen.points), list(pen.endPts), list(pen.types))
        g = pen.glyph()
        g.flags[0] |= 0x40                                      # OVERLAP_SIMPLE
        glyphs[name] = g
        fixed = name in GRID or name in mm.MARKS or still
        metrics[name] = (adv0 if fixed else adv0 - adv_tight, round(xmin + dx))
        if uni is not None:
            cmap[uni] = name
    for name, (uni, wf) in features.SPACES.items():
        glyphs[name] = TTGlyphPen(None).glyph()
        adv = ref["metrics"][name][0]
        metrics[name] = (adv - adv_tight if uni in (0x2007, 0x2008) else adv, 0)
        cmap[uni] = name
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(GLYPH_ORDER)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    for n, g in glyphs.items():
        g.recalcBounds(fb.font["glyf"])
        if g.numberOfContours:   # side bearing = glyf xMin (control points included), or renderers shift the glyph
            metrics[n] = (metrics[n][0], g.xMin)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=LINE_TOP, descent=LINE_BOTTOM)
    fb.setupNameTable({"familyName": FAMILY, "styleName": "Italic" if italic else "Regular",
                       "copyright": "Copyright 2026 The Arbux Font Project Authors (https://github.com/rogerbucks/arbux-font)",
                       "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
                       "licenseInfoURL": "https://openfontlicense.org"})
    fb.setupOS2(version=4, sTypoAscender=LINE_TOP, sTypoDescender=LINE_BOTTOM, sTypoLineGap=0, usWinAscent=1000, usWinDescent=300,
                sxHeight=round(p.xh), sCapHeight=p.cap, usWeightClass=400, fsSelection=0x81 if italic else 0xC0)
    fb.setupPost(italicAngle=-SLANT if italic else 0)
    lines(fb.font, W, p.xh)
    fea = features.gsub_fea(GLYPH_ORDER) + kern_fea({pr: ref["kerns"].get(pr, 0) for pr in kern_pairs})
    fea += mm.ccmp_fea(GLYPH_ORDER) + mm.note_fea(GLYPH_ORDER) + mm.mark_fea({n: (*a, dxs[n]) for n, a in anchors.items()}, mark_box, p, mark_dx,
                                                  slant_x(p) if italic else lambda x, y: x)
    addOpenTypeFeaturesFromString(fb.font, fea); mm.mark_classes(fb.font)
    FEA[(italic, *at)] = fea
    fb.setupHead(unitsPerEm=1000, macStyle=2 if italic else 0)
    path = f"{OUT}/masters/{FAMILY.replace(' ', '')}{'-Italic' if italic else ''}-{place(at)}.ttf"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fb.save(path)
    open(path[:-4] + ".fea", "w").write(FEA[(italic, *at)])
    return path


def still_glyphs():
    """Glyphs made only of finished outlines (tools/solid.py), which keep their width and place at every weight and size."""
    p = P(**dict(AIRYK, **weight_params(WGHT[400]), W=WGHT[400]))
    drawn = ((n, fn(p)[0]) for n, (_, fn) in G.items() if n not in GRID and n not in mm.MARKS and n not in COMPOSITE)
    return {n for n, st in drawn if st and all(isinstance(s, Cut) and not s.letter for s in st)}


def line_up(refs):
    """Lined-up figures as wide at every weight as at Regular, so a bold total sits under a regular column."""
    wide = refs[400]["metrics"]["zero.tnum"][0]
    for r in refs.values():
        mt = r["metrics"]
        for n in [f + ".tnum" for f in features.FIG] + ["zero.slash.tnum"]:
            mt[n] = (wide, (wide - mt[n][2]) / 2, mt[n][2])
        figure_space = features.name_of(0x2007); mt[figure_space] = (wide, *mt[figure_space][1:])
        local_forms.fit(mt)


def main(italic=False):
    refs = {wg: reference(W, italic) for wg, W in WGHT.items()}
    still = still_glyphs()
    for r in refs.values():
        r["metrics"].update({n: refs[400]["metrics"][n] for n in still}); r["still"] = still
    line_up(refs)
    pairs = sorted(set().union(*(r["kerns"] for r in refs.values())))
    ds = DesignSpaceDocument()
    for tag, name, lo, df, hi in AXES:
        a = AxisDescriptor(); a.tag, a.name, a.minimum, a.default, a.maximum = tag, name, lo, df, hi
        ds.addAxis(a)
    for wg in WGHT:
        for oz in OPSZ:
            s = SourceDescriptor()
            s.path = master(wg, oz, refs[wg], pairs, italic)
            s.location = {"Weight": wg, "Optical size": oz}
            ds.addSource(s)
    s = SourceDescriptor(); s.path = master(400, 16, refs[400], pairs, italic, THINNEST); s.location = {"Weight": 400, "Optical size": 16, "Grade": THINNEST}
    ds.addSource(s)
    for wg, sty in [(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"),
                    (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]:
        i = InstanceDescriptor(); i.familyName = FAMILY
        i.styleName = ("Italic" if sty == "Regular" else sty + " Italic") if italic else sty
        i.location = {"Weight": wg, "Optical size": 16}
        ds.addInstance(i)
    base = f"{OUT}/{FAMILY.replace(' ', '')}{'-Italic' if italic else ''}[opsz,wght]"
    ds.write(base.replace("[opsz,wght]", "") + ".designspace")
    vf, _, _ = varLib.build(ds)
    add_avar(vf)
    add_stat(vf, italic)
    finalize(vf, FAMILY, "Italic" if italic else "Regular")
    os.makedirs(f"{OUT}/unslimmed", exist_ok=True)
    unslimmed = f"{OUT}/unslimmed/{os.path.basename(base)}.ttf"     # before slimming (static fonts start here)
    vf.save(unslimmed)
    import slim
    size, info = slim.slim(unslimmed, RAW[italic], f"{OUT}/masters/{FAMILY.replace(' ', '')}{'-Italic' if italic else ''}-%s.ttf",
                           base + ".woff2", base + ".ttf")
    import webfonts
    parts = webfonts.variable(base + ".ttf", base + ".woff2")      # the everyday file and one per group
    print("slim woff2:", os.path.basename(base), size // 1024, "KB, split into", " + ".join(str(n // 1024) for n in parts), "KB", info)
    print("variable font:", base + ".ttf", len(pairs), "kerning pairs")


RAW = {}             # italic -> (wght, opsz[, grade]) -> glyph -> unrounded (points, endPts, types), for slim.py
FEA = {}             # feature code per master (kept for the UFO sources)
VERSION = 0.600


UNDERLINE_GAP = 100     # from the baseline down to the top of an underline: clear of the letters, and descenders cross it


def lines(font, stroke, xh):
    """Where apps draw an underline and a strike-through, and how thick: as thick as the letters' own stroke.
    Left at 0, apps drew the underline on the baseline, touching the letters (review of 0.500, 2026-12-28)."""
    stroke = round(stroke)
    font["post"].underlinePosition, font["post"].underlineThickness = -UNDERLINE_GAP, stroke
    font["OS/2"].yStrikeoutPosition, font["OS/2"].yStrikeoutSize = round(xh / 2 + stroke / 2), stroke


MAKER = "The Arbux Font Project"
MAKER_URL = "https://github.com/rogerbucks/arbux-font"
CREDIT = "Designed & directed by Roger Bucks, drawn with Claude"      # name 9, the designer. Roger's wording, 2026-12-28
# The four-letter maker code (OS/2 achVendID, and part of name 3). "NONE" is the usual value for a maker with no code registered
# at Microsoft. It was ARBX until 2026-12-28: that is a US trademark for betting software, and it was never registered for fonts.
VENDOR = "NONE"


def ink_range(font):
    """Lowest and highest ink of any glyph, also in the lightest and boldest weight at the smallest and largest size:
    Windows clips there (usWinAscent, usWinDescent), and bold accents below a letter reach furthest."""
    from fontTools.pens.boundsPen import BoundsPen
    places = [None]
    if "fvar" in font:
        axes = {a.axisTag: (a.minValue, a.maxValue) for a in font["fvar"].axes}
        sizes = axes.get("opsz", (None,))
        places += [{"wght": w, **({"opsz": o} if o is not None else {})} for w in axes.get("wght", ()) for o in sizes]
    y0 = y1 = 0
    for loc in places:
        gs = font.getGlyphSet(location=loc) if loc else font.getGlyphSet()
        for g in font.getGlyphOrder():
            bp = BoundsPen(gs); gs[g].draw(bp)
            if bp.bounds:
                y0, y1 = min(y0, bp.bounds[1]), max(y1, bp.bounds[3])
    return y0, y1


def finalize(font, family, style, ps_family=None, maker=True):
    """Release metadata shared by every Arbux build (Font Bakery: names, version, code pages,
    win metrics from real bounds, no Mac names, smart dropout + gasp for crisp small sizes).
    maker: also the maker's name and code, the kind of font (PANOSE) and the slope of the text cursor in italics."""
    from fontTools.ttLib import newTable
    from fontTools.ttLib.tables import ttProgram
    from fontTools.pens.boundsPen import BoundsPen
    ps = (ps_family or family.replace(" ", "")) + "-" + style.replace(" ", "")
    nm = font["name"]
    nm.removeNames(platformID=1)
    full = family + ("" if style == "Regular" else " " + style)
    for nid, val in [(1, family), (2, style), (3, f"{VERSION:.3f};{VENDOR};{ps}"), (4, full),
                     (5, f"Version {VERSION:.3f}"), (6, ps)]:
        nm.setName(val, nid, 3, 1, 0x409)
    font["head"].fontRevision = VERSION
    nm.setName(CREDIT, 9, 3, 1, 0x409)
    if maker:
        nm.setName(MAKER, 8, 3, 1, 0x409); nm.setName(MAKER_URL, 11, 3, 1, 0x409)
        font["OS/2"].achVendID = VENDOR
        pan = font["OS/2"].panose
        if not pan.bFamilyType:                             # Latin text, sans-serif with even strokes: apps use it to pick a stand-in
            pan.bFamilyType, pan.bSerifStyle = 2, 11
        angle = font["post"].italicAngle
        if angle:                                           # the text cursor leans with italic letters
            font["hhea"].caretSlopeRise, font["hhea"].caretSlopeRun = 1000, round(math.tan(math.radians(-angle)) * 1000)
    from fontTools.misc.timeTools import timestampNow
    font["head"].created = font["head"].modified = timestampNow()
    import features
    names = set(font.getGlyphOrder())
    for t in font["cmap"].tables:                          # no-break spaces, soft hyphen … share an existing glyph
        if t.isUnicode():
            for u, g in features.SHARED.items():
                if g in names and (u < 0x10000 or t.format == 12):
                    t.cmap.setdefault(u, g)
    os2 = font["OS/2"]
    os2.fsType = 0                                         # installable embedding: the OFL allows it without limits
    os2.recalcCodePageRanges(font)
    os2.recalcUnicodeRanges(font)
    y0, y1 = ink_range(font)
    step = lambda v: int(math.ceil(v / 50.0) * 50)      # whole 50s, so every font of the family gets the same value
    os2.usWinAscent = max(os2.usWinAscent, step(y1)); os2.usWinDescent = max(os2.usWinDescent, step(-y0))
    font["hhea"].ascent, font["hhea"].descent, font["hhea"].lineGap = os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap
    os2.fsSelection |= 0x80                               # USE_TYPO_METRICS
    if "prep" not in font:
        prep = newTable("prep"); prep.program = ttProgram.Program()
        prep.program.fromAssembly(["PUSHW[ ]", "511", "SCANCTRL[ ]", "PUSHB[ ]", "4", "SCANTYPE[ ]"])
        font["prep"] = prep
    if "gasp" not in font:
        gasp = newTable("gasp"); gasp.gaspRange = {0xFFFF: 0x000F}; font["gasp"] = gasp
    return font


def heavy_step():
    """How far Bold stands on the way from Regular to ExtraBold. A straight line would make it bolder than BOLD."""
    return round((BOLD - WGHT[400]) / (WGHT[800] - WGHT[400]), 4) if BOLD else None


def add_avar(vf, bend=True):
    """Hold opsz 16-LARGE_FROM at the Text design; display tightening ramps in to full at LARGE_FULL."""
    from fontTools.ttLib import newTable
    av = newTable("avar")
    nz = lambda px: (px - 16) / (72 - 16)
    step = heavy_step() if bend else None
    av.segments = {"wght": {-1.0: -1.0, 0.0: 0.0, **({0.75: step} if step else {}), 1.0: 1.0},
                   "opsz": {-1.0: -1.0, 0.0: 0.0, nz(LARGE_FROM): 0.0, nz(LARGE_MID[0]): LARGE_MID[1],
                            nz(LARGE_FULL): 1.0, 1.0: 1.0},
                   "GRAD": {-1.0: -1.0, 0.0: 0.0, 1.0: 1.0}}
    av.segments = {a.axisTag: av.segments[a.axisTag] for a in vf["fvar"].axes}
    vf["avar"] = av


def add_stat(vf, italic):
    from fontTools.otlLib.builder import buildStatTable
    wn = [(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]
    axes = [
        dict(tag="wght", name="Weight", values=[dict(value=v, name=n, **({"flags": 2, "linkedValue": 700} if v == 400 else {})) for v, n in wn]),
        dict(tag="opsz", name="Optical size", values=[dict(value=5, name="Micro"), dict(value=10, name="Caption"),
                                                       dict(value=16, name="Text", flags=2),
                                                       dict(value=72, name="Display")]),
        dict(tag="GRAD", name="Grade", values=[dict(value=0, name="Normal", flags=2)]),
        dict(tag="ital", name="Italic", values=[dict(value=1, name="Italic")] if italic else
             [dict(value=0, name="Roman", flags=2, linkedValue=1)]),
    ]
    have = {a.axisTag for a in vf["fvar"].axes} | {"ital"}    # some fonts have one drawing for every size, or no grades
    axes = [a for a in axes if a["tag"] in have]
    buildStatTable(vf, axes, elidedFallbackName=2)


if __name__ == "__main__":
    main(italic="--italic" in sys.argv)
    if "--both" in sys.argv:
        main(italic=True)
