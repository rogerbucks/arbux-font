"""Static fonts from the variable fonts: every named weight, upright and italic, Sans, Mono, Easy Read, Narrow and Joined.

Overlaps are removed (static renderers expect it), then each font is hinted with ttfautohint
for crisp small sizes on Windows / low-DPI screens. Output: TTF, WOFF2 and OTF in build/var/static/.
The OTF is the same design with cubic (CFF) outlines and no hinting, for design and print apps.
The fonts are independent of each other, so they are built side by side, one per processor.
"""
import copy, glob, os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont, OverlapMode
import logging
import cffsubr
import ttfautohint
import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.filterPen import ContourFilterPen
from fontTools.pens.qu2cuPen import Qu2CuPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.removeOverlaps import removeOverlaps
import build_easy
import build_var as bv
import webfonts
import qa_outlines
from qa_separation import raster


class _Failed(logging.Handler):
    def __init__(self):
        super().__init__(); self.names = []

    def emit(self, record):
        msg = record.getMessage()
        if "Failed to remove overlaps" in msg:
            self.names.append(msg.split("'")[1])


def union_by_contour(font, name, scale=1):
    """Fallback when Skia can't simplify a whole glyph at once: union its contours one by one.
    Working at a larger scale sidesteps some near-touching edges that Skia gets wrong."""
    rp = RecordingPen(); font.getGlyphSet()[name].draw(rp)
    conts, cur = [], []
    for op, args in rp.value:
        cur.append((op, args))
        if op in ("closePath", "endPath"):
            conts.append(cur); cur = []
    acc = None
    for c in conts:
        p = pathops.Path(); pen = p.getPen()
        for op, args in c:
            getattr(pen, op)(*[a and (a[0] * scale, a[1] * scale) for a in args])
        acc = p if acc is None else pathops.op(acc, p, pathops.PathOp.UNION, fix_winding=True)
    tp = TTGlyphPen(None); acc.draw(TransformPen(tp, (1 / scale, 0, 0, 1 / scale, 0, 0)))
    g = tp.glyph(); g.recalcBounds(font["glyf"])
    font["glyf"][name] = g


def _ybounds(font):
    from fontTools.pens.boundsPen import BoundsPen
    gs = font.getGlyphSet(); y0 = y1 = 0
    for g in font.getGlyphOrder():
        bp = BoundsPen(gs); gs[g].draw(bp)
        if bp.bounds:
            y0, y1 = min(y0, bp.bounds[1]), max(y1, bp.bounds[3])
    return y0, y1


def pinned(src, wght, **options):
    """A variable font held at one weight, at text size and full stroke if it has sizes and grades."""
    font = TTFont(src)
    return instantiateVariableFont(font, {a.axisTag: {"wght": wght, "opsz": 16, "GRAD": 0}[a.axisTag] for a in font["fvar"].axes}, **options)


def family_win(srcs):
    """One usWinAscent/Descent for the whole family, covering every glyph of every weight and style
    (Windows clips outside it; Font Bakery wants it identical across the family)."""
    asc = desc = 0
    for src in srcs:
        vf = TTFont(src)
        asc, desc = max(asc, vf["OS/2"].usWinAscent), max(desc, vf["OS/2"].usWinDescent)
        for w in (200, 800):
            y0, y1 = _ybounds(pinned(src, w))
            asc, desc = max(asc, round(y1)), max(desc, round(-y0))
    return asc, desc


def fit_win_metrics(font, win):
    font["OS/2"].usWinAscent, font["OS/2"].usWinDescent = win


def _ink(font):
    """Inked pixels of every glyph, to notice shapes that overlap removal damaged."""
    gs, out = font.getGlyphSet(), {}
    for n in font.getGlyphOrder():
        a = raster(gs, n)
        if a is not None:
            out[n] = int(a.sum())
    return out


def remove_overlaps(font):
    before = copy.deepcopy(font["glyf"].glyphs)
    ink = _ink(font)
    h = _Failed(); log = logging.getLogger("fontTools.ttLib.removeOverlaps"); log.addHandler(h)
    try:
        removeOverlaps(font, ignoreErrors=True)
    finally:
        log.removeHandler(h)
    for n in h.names:
        union_by_contour(font, n)
        print("  overlaps removed contour by contour:", n)
    after = _ink(font)
    for n in ink:                                          # Skia can also lose part of a shape without saying so
        off = abs(after.get(n, 0) - ink[n])
        if n in h.names or off <= 0.1 * ink[n]:            # outline rounding alone moves a few percent
            continue
        for scale in (1, 7, 64):
            font["glyf"].glyphs[n] = copy.deepcopy(before[n])
            union_by_contour(font, n, scale)
            a = raster(font.getGlyphSet(), n)
            if a is not None and abs(int(a.sum()) - ink[n]) <= 0.05 * ink[n]:
                print("  part of the shape was lost, redone contour by contour:", n)
                break
        else:                                              # overlapping strokes draw correctly, a damaged shape doesn't
            font["glyf"].glyphs[n] = before[n]
            print("  part of the shape was lost, overlaps kept:", n)
    tidy(font)


# How to join a shape again: scale and a shift under half a unit, so that a new corner lands on another whole unit
TRIES = [(1, 0, 0), (1, 0, 0), (7, 0, 0), (64, 0, 0)] + [(1, x, y) for x in (-.45, .45, 0) for y in (-.45, .45, 0)]


def tidy(font):
    """Whole units leave crossings of a unit and specks without any size where strokes were joined. On screen they don't show, but in a
    design app they become stray lines and objects, so the letters people are likely to outline lose them (tools/qa_outlines.py)."""
    glyf, left = font["glyf"], list(qa_outlines.wanted(font))
    for n in left:                                         # the parts of accented letters join the queue
        left += [c.glyphName for c in getattr(glyf[n], "components", []) if c.glyphName not in left]
    for n in left:
        if glyf[n].isComposite() or not any(now := qa_outlines.faults(qa_outlines.outline(font, n))): continue
        for scale, dx, dy in TRIES:
            path = pathops.Path(); glyf[n].draw(TransformPen(path.getPen(), (scale, 0, 0, scale, scale * dx, scale * dy)), glyf)
            path.simplify(fix_winding=True, clockwise=True)
            tp = TTGlyphPen(None); pen = TransformPen(tp, (1 / scale, 0, 0, 1 / scale, 0, 0))
            for c in path.contours:
                if abs(c.area) >= qa_outlines.SPECK * scale * scale: c.draw(pen)
            old = glyf[n]; glyf[n] = tp.glyph(dropImpliedOnCurves=False); glyf[n].recalcBounds(glyf)
            new = qa_outlines.faults(qa_outlines.outline(font, n))
            if len(new[0]) + new[1] >= len(now[0]) + now[1]: glyf[n] = old
            else: now = new                                # the next try goes on from the better shape
            if not any(now): break


OUT = f"{bv.OUT}/static"
WEIGHTS = [(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]


def weights(fam):
    """The named weights of a family: Easy Read has fewer (see build_easy.py)."""
    return [(v, n) for v, n in WEIGHTS if fam != "ArbuxEasyRead" or v in build_easy.NAMED]


def source(fam, italic):
    """The variable font that a static font is cut from. Joined has one drawing for every size, and is never slimmed."""
    lean = "-Italic" if italic else ""
    return f"{bv.OUT}/{fam}{lean}[wght].ttf" if fam == "ArbuxJoined" else f"{bv.OUT}/unslimmed/{fam}{lean}[opsz,wght].ttf"


def style_name(w, italic):
    return (("Italic" if w == "Regular" else w + "Italic") if italic else w)


class StartPointPen(ContourFilterPen):
    """Gives contours made only of curve control points (a TrueType shorthand) a real start point, as cubic needs."""

    def filterContour(self, contour):
        pts = contour[0][1]
        if contour[0][0] == "qCurveTo" and pts[-1] is None:
            (ax, ay), (bx, by) = pts[-2], pts[0]
            mid = ((ax + bx) / 2, (ay + by) / 2)
            return [("moveTo", (mid,)), ("qCurveTo", (*pts[:-1], mid)), ("closePath", ())]


def save_otf(ttf, path):
    """The same font with cubic (CFF) outlines, within 0.5/1000 em of the TrueType ones."""
    f = TTFont(ttf)
    gs, widths = f.getGlyphSet(), {g: m[0] for g, m in f["hmtx"].metrics.items()}
    cs = {}
    for g in f.getGlyphOrder():
        pen = T2CharStringPen(widths[g], gs)
        gs[g].draw(StartPointPen(Qu2CuPen(pen, 0.5, all_cubic=True, reverse_direction=True)))
        cs[g] = pen.getCharString()
    nm = f["name"].getDebugName
    for t in ("glyf", "loca", "cvt ", "fpgm", "prep", "gasp"):
        if t in f:
            del f[t]
    f.sfntVersion = "OTTO"
    f["maxp"].tableVersion = 0x00005000
    fb = FontBuilder(font=f)
    fb.setupCFF(nm(6), {"version": nm(5).split()[-1], "FullName": nm(4), "FamilyName": nm(16) or nm(1),
                        "Weight": nm(17) or nm(2), "Copyright": nm(0)}, cs, {})
    f["post"].formatType = 3.0                 # glyph names live in the CFF table
    cffsubr.subroutinize(f)
    f.save(path)


def instance(fam, italic, wv, wn, win):
    """One named weight: hinted TTF, WOFF2 and unhinted OTF."""
    ps = f"{fam}-{style_name(wn, italic)}"
    # simple glyphs: safest for hinting
    st = pinned(source(fam, italic), wv, overlap=OverlapMode.KEEP_AND_SET_FLAGS, updateFontNames=False)
    remove_overlaps(st)
    fit_win_metrics(st, win)
    famname = {"ArbuxEasyRead": "Arbux Easy Read"}.get(fam, fam.replace("Arbux", "Arbux "))
    sty = style_name(wn, italic).replace("Italic", " Italic").strip() if wn != "Regular" or italic else "Regular"
    rib = wn in ("Regular", "Bold")
    name = st["name"]
    fam_legacy = famname if rib else f"{famname} {wn}"
    sub_legacy = ("Bold " if wn == "Bold" else "") + ("Italic" if italic else ("Regular" if wn != "Bold" else ""))
    sub_legacy = sub_legacy.strip() or "Regular"
    for nid, val in [(1, fam_legacy), (2, sub_legacy), (3, f"{bv.VERSION:.3f};{bv.VENDOR};{ps}"), (4, f"{famname} {sty}"),
                     (6, ps), (16, famname), (17, sty)]:
        name.setName(val, nid, 3, 1, 0x409)
    name.removeNames(nameID=25)
    st["OS/2"].usWeightClass = wv
    sel = 0
    if italic: sel |= 0x01
    if wn == "Bold": sel |= 0x20
    if not italic and wn != "Bold": sel |= 0x40      # legacy subfamily is "Regular"
    st["OS/2"].fsSelection = sel | 0x80
    st["head"].macStyle = (1 if wn == "Bold" else 0) | (2 if italic else 0)
    raw = f"{OUT}/{ps}.unhinted.ttf"
    st.save(raw)
    save_otf(raw, f"{OUT}/{ps}.otf")
    out = raw.replace(".unhinted", "")
    ttfautohint.ttfautohint(in_file=raw, out_file=out, hint_composites=True, default_script="latn", no_info=True)
    os.remove(raw)
    f = TTFont(out)
    f["head"].flags |= 1 << 3          # hinted: force integer ppem (Font Bakery integer_ppem_if_hinted)
    f.save(out)
    webfonts.write(out, out.replace(".ttf", ".woff2"), webfonts.first(f))      # the first character set
    print("static:", os.path.basename(out), flush=True)
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    jobs = []
    for fam in ("ArbuxSans", "ArbuxMono", "ArbuxEasyRead", "ArbuxNarrow", "ArbuxJoined"):
        srcs = {i: source(fam, i) for i in (False, True)}
        srcs = {i: p for i, p in srcs.items() if os.path.exists(p)}
        win = family_win(srcs.values())
        jobs += [(fam, i, wv, wn, win) for i in srcs for wv, wn in weights(fam)]
    with Pool() as pool:
        made = pool.starmap(instance, jobs, chunksize=1)
    micro = f"{OUT}/ArbuxMicro-Regular"          # from build_micro.py
    if os.path.exists(micro + ".ttf"):
        save_otf(micro + ".ttf", micro + ".otf")
    return made


if __name__ == "__main__":
    main()
