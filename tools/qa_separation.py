"""Separation check: parts of a glyph that are separate stay separate, and enclosed spaces stay open, at the
heaviest weight and every main size (Roger: bold g's tail joined its bowl; earlier, e's eye closed up).

For every glyph in every variable font (Sans, Sans Italic, Mono, Mono Italic; encoded and alternate glyphs),
at wght 800 and each main size, the outline is rasterised at high resolution and compared with the same glyph
at the Regular weight (400) and the same optical size:

  1. Topology: the number of separate parts (i and its dot, accents, ...) and of enclosed spaces (counters of
     e, a, o, 8, ...) must match Regular. Bold may not join parts or close counters.
  2. Visible gaps: on screen, at that size, the narrowest gap between two parts and the narrowest enclosed
     space must be at least MIN_PX pixels wide, so the eye still sees them as separate.
  3. Open gaps (open on one side or between strokes of one part, e.g. €'s and ≠'s bars, @'s spiral): no slit
     that a disc of the size limit can't enter may be longer than NOTCH limits in ExtraBold, unless Regular
     already has one nearly as long (a design feature, not bold closing it up). Corners and joins make
     short wedges, so they don't count.

Sizes are CSS px; the optical size axis follows the size (font-optical-sizing: auto).
Run: python3 tools/qa_separation.py [--fonts build/var/X.ttf ...] [--sizes 11,16,...]
Exit code 1 when anything fails that is not listed in tools/qa_separation_known.txt (glyph, font, sizes and a
reason: accepted designs, or known issues still to fix). An entry excuses only its font and sizes.
Solid shapes of the wide Unicode coverage (tools/solid.py: snowman, chess, tiles, maths alphabets) follow the weight since 2026-12-30. Many
are dense by nature, so they are compared with their own Regular: nothing joins or closes, and gaps keep SHAPE_KEEPS of their width.
The report lists glyph, size, and what closed.
build_all.py runs it after every build and stops on a new problem.
"""
import argparse, glob, os, re, sys, zlib
import numpy as np
import skia
from scipy import ndimage
from fontTools.ttLib import TTFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glyphs  # noqa: F401  (fills NEW)
from more_letters import NEW
from more_grid import UPRIGHT
from fontTools.varLib.models import normalizeValue, piecewiseLinearMap
from fontTools.pens.basePen import BasePen
from fontTools.pens.recordingPen import DecomposingRecordingPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KNOWN_FILE = os.path.join(ROOT, "tools", "qa_separation_known.txt")


def short(path):
    """ArbuxSans-Italic[opsz,wght].ttf -> SansItalic."""
    return os.path.basename(path).split("[")[0].replace("Arbux", "").replace("-", "")


def known():
    """(font, glyph) -> set of sizes, from qa_separation_known.txt. A line is 'glyph font sizes  # reason',
    e.g. 'g Mono 8,11  # ...'. Only those fonts and sizes are excused; anything else in that glyph still fails."""
    out = {}
    if os.path.exists(KNOWN_FILE):
        for line in open(KNOWN_FILE):
            body = line.partition("#")[0].split()
            if len(body) == 3:
                fonts = [body[1]] + ([body[1].replace("Sans", "Narrow")] if "Sans" in body[1] else [])      # Narrow has the signs of Sans
                for f in fonts:
                    out.setdefault((f, body[0]), set()).update(int(x) for x in body[2].split(","))
    return out


PATTERN = re.compile(r"uni(28[0-9A-F]{2}|259[1-3])$")     # braille and shades: many dots at fixed places, sized to stay apart
WIDE_FROM = 16         # px: characters of the wide Unicode coverage (phonetics, ancient Greek, maths ...) are held to
                       # these limits from here up. Below, dense ones may blur in the heaviest weight.
SIZES = [8, 11, 16, 24, 36, 72]       # px, the main sizes (8px = 6pt, the smallest supported size)
HEAVY, REF = 800, 400
EM_PX = 240                            # raster size of one em for the topology check (2.5 units per pixel)
MIN_PX = {8: 0.35, 11: 0.5, 16: 0.6, 24: 0.75, 36: 1.0, 72: 1.5}   # narrowest visible gap or counter, screen px


class _SkPen(BasePen):
    def __init__(self, gs):
        super().__init__(gs); self.p = skia.Path()

    def _moveTo(self, pt): self.p.moveTo(*pt)
    def _lineTo(self, pt): self.p.lineTo(*pt)
    def _curveToOne(self, a, b, c): self.p.cubicTo(*a, *b, *c)
    def _qCurveToOne(self, a, b): self.p.quadTo(*a, *b)
    def _closePath(self): self.p.close()


def raster(gs, name):
    pen = _SkPen(gs); gs[name].draw(pen)
    p = pen.p
    if p.countPoints() == 0:
        return None
    p.setFillType(skia.PathFillType.kWinding)
    b = p.computeTightBounds()
    s = EM_PX / 1000.0
    w = int((b.width()) * s) + 8; h = int((b.height()) * s) + 8
    if w <= 8 or h <= 8:
        return None
    surf = skia.Surface(w, h); c = surf.getCanvas(); c.clear(skia.ColorBLACK)
    c.translate(4, h - 4); c.scale(s, -s); c.translate(-b.left(), -b.top())
    c.drawPath(p, skia.Paint(Color=skia.ColorWHITE, AntiAlias=False))
    return surf.makeImageSnapshot().toarray()[:, :, 0] > 127


SHAPE_KEEPS = 0.42  # solid shapes (tools/solid.py) are as open in Regular as their picture allows, judged by eye. ExtraBold keeps this share
SPECK = 10       # units: enclosed spaces narrower than this (stroke joints) and specks smaller than this don't count


def topology(ink):
    """(parts, counters, narrowest gap between parts in units, narrowest counter in units)."""
    upx = 1000.0 / EM_PX
    lab, parts = ndimage.label(ink, structure=np.ones((3, 3)))
    sizes = ndimage.sum(ink, lab, range(1, parts + 1))
    keep = [i + 1 for i, a in enumerate(sizes) if a * upx * upx >= SPECK * SPECK]
    if len(keep) < parts:
        ink = np.isin(lab, keep)
        lab, parts = ndimage.label(ink, structure=np.ones((3, 3)))
    bg, nb = ndimage.label(~ink)                                   # 4-connected background
    border = set(np.unique(np.concatenate([bg[0], bg[-1], bg[:, 0], bg[:, -1]]))) - {0}
    holes = [i for i in range(1, nb + 1) if i not in border]
    holes = [h for h in holes if 2 * ndimage.distance_transform_edt(bg == h).max() * upx >= SPECK]
    gap = np.inf
    if parts > 1:                                                  # distance from each part to the nearest other part
        for i in range(1, parts + 1):
            d = ndimage.distance_transform_edt(lab != i)
            other = (lab != i) & (lab > 0)
            gap = min(gap, d[other].min())
    counter = np.inf
    for h in holes:                                                # widest circle that fits = how open it looks
        m = bg == h
        counter = min(counter, 2 * ndimage.distance_transform_edt(m).max())
    return parts, len(holes), gap * upx, counter * upx


def by_design(font_path, sizes):
    """Sizes grouped by the drawing they use (16, 24 and 36px share the text design), so each drawing is measured once."""
    vf = TTFont(font_path); ax = next(a for a in vf["fvar"].axes if a.axisTag == "opsz")
    seg = vf["avar"].segments["opsz"] if "avar" in vf else {-1.0: -1.0, 0.0: 0.0, 1.0: 1.0}
    out = {}
    for s in sizes:
        v = normalizeValue(max(ax.minValue, min(ax.maxValue, s)), (ax.minValue, ax.defaultValue, ax.maxValue))
        out.setdefault(round(piecewiseLinearMap(v, seg), 4), []).append(s)
    return list(out.values())


NOTCH = 2.5      # longest slit allowed in bold, in (size limit) lengths, if Regular's was under 2/3 of it.
                 # Corners and joins make short wedges (A, W, M: under 2.3 at every weight); at 16px bold
                 # the bars of € ≠ ŧ ™ and the gap in @'s spiral were 3 to 8.


def _disc(d):
    r = d / 2; n = int(np.ceil(r)); y, x = np.ogrid[-n:n + 1, -n:n + 1]
    return x * x + y * y <= r * r


def narrow(ink, d):
    """Length of the longest slit of background that a disc of diameter d (pixels) can't enter, in d's: a gap
    narrower than d, open or closed. Measured as the diagonal of the slit's bounding box."""
    pad = int(d) + 2
    a = np.pad(ink, pad)
    lab, _ = ndimage.label(ndimage.binary_closing(a, structure=_disc(d)) & ~a)
    return max((np.hypot(y.stop - y.start, x.stop - x.start) / d for y, x in ndimage.find_objects(lab)), default=0.0)


def _points(gs, n):
    pen = DecomposingRecordingPen(gs); gs[n].draw(pen)
    return [op for op, _ in pen.value], np.array([p for _, pts in pen.value for p in pts if p is not None], float).reshape(-1, 2)


def shape(small, big, n):
    """A solid shape (tools/solid.py): the only drawings that are the same at every size. Letters of the maths alphabets stand closer together
    in large text, so the whole drawing may stand further along."""
    for gs, gt in zip(small, big):
        (ops, a), (ops2, b) = _points(gs, n), _points(gt, n)
        if ops != ops2 or a.shape != b.shape or not len(a):
            return False
        move = b - a
        if np.ptp(move, axis=0).max() > 2 or np.abs(move).max() > 3 and n not in UPRIGHT:
            return False
    return True


def open_in(ink):
    """What must stay open of a solid shape in Regular: (parts, counters, most counters, gap, counter). A hairline of 8 units or less, such as where the
    points of a star meet, is no gap: whether it shows depends on how the outline is rounded."""
    p, h, gap, cnt = topology(ink); thick = np.pad(ink, 2)
    p1, h1, _, _ = topology(ndimage.binary_dilation(thick, np.ones((3, 3))))
    return min(p, p1), min(h, h1), max(h, h1), gap, cnt


def closing(regular, bold, lim=37.5, keeps=SHAPE_KEEPS):
    """What closes in the ExtraBold of a solid shape, from open_in(Regular) and topology(ExtraBold). lim: the narrowest gap at this size, in units."""
    (pa, ha, most, gap0, cnt0), (pb, hb, gap, cnt) = regular, bold; why = []
    if pb < pa:
        why.append(f"{pa - pb} part(s) joined")
    if hb < ha:
        why.append(f"{ha - hb} counter(s) closed")
    if hb > most:
        why.append("parts touch and trap a new space")
    if gap < min(lim, keeps * gap0):
        why.append(f"gap {gap0:.0f} -> {gap:.0f} units")
    if cnt < min(lim, keeps * cnt0):
        why.append(f"space {cnt0:.0f} -> {cnt:.0f} units")
    return why


def check(font_path, sizes, names=None):
    """sizes: px sizes that use the same drawing (by_design)."""
    vf = TTFont(font_path)
    axes = {a.axisTag: a for a in vf["fvar"].axes}
    opsz = lambda s: max(axes["opsz"].minValue, min(axes["opsz"].maxValue, s))
    order = [n for n in vf.getGlyphOrder() if not n.startswith("_c") and n not in (".notdef",)]
    order = [n for n in order if not PATTERN.match(n)]
    if names:
        order = [n for n in order if n in names]
    fails = []
    loc = opsz(sizes[0])
    ref = vf.getGlyphSet(location={"wght": REF, "opsz": loc})
    hv = vf.getGlyphSet(location={"wght": min(HEAVY, axes["wght"].maxValue), "opsz": loc})
    ends = [[vf.getGlyphSet(location={"wght": w, "opsz": o}) for w in (REF, min(HEAVY, axes["wght"].maxValue))] for o in (axes["opsz"].minValue, 16)]
    for n in order:
        wide = n.split(".")[0] in NEW
        judged = [s for s in sizes if s >= WIDE_FROM or not wide]
        a, b = (raster(ref, n), raster(hv, n)) if judged else (None, None)
        if a is None or b is None or wide and np.array_equal(a, b):
            continue
        drawn = wide and shape(*ends, n); firm = drawn and open_in(a)
        pa, ha, gap0, cnt0 = topology(a)
        pb, hb, gap, cnt = topology(b)
        for s in judged:
            lim = MIN_PX.get(s, 0.6) * 1000.0 / s                   # screen px -> font units at this size
            if drawn:
                why = closing(firm, (pb, hb, gap, cnt), lim)
                if why:
                    fails.append((n, s, "; ".join(why)))
                continue
            why = []
            if pb < pa:
                why.append(f"{pa - pb} part(s) joined")
            if hb < ha:
                why.append(f"{ha - hb} counter(s) closed")
            if hb > ha:
                why.append("parts touch and trap a new space")
            if gap < lim:
                why.append(f"gap {gap * s / 1000:.2f}px")
            if cnt < lim:
                why.append(f"counter {cnt * s / 1000:.2f}px")
            upx = 1000.0 / EM_PX; dpx = lim / upx
            na, nb = narrow(a, dpx), narrow(b, dpx)
            if nb > NOTCH and nb > 1.5 * na:
                why.append(f"open gap narrows ({na:.2f} -> {nb:.2f})")
            if why:
                fails.append((n, s, "; ".join(why)))
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fonts", nargs="*", default=sorted(p for p in glob.glob(f"{ROOT}/build/var/unslimmed/*.ttf") if "EasyRead" not in p),
                    help="default: Sans and Mono. Easy Read has the shapes of Sans")
    ap.add_argument("--sizes", default=",".join(map(str, SIZES)))
    ap.add_argument("--glyphs", default="")
    ap.add_argument("--write-known", action="store_true", help="append every new problem glyph to the known list")
    a = ap.parse_args()
    sizes = [int(x) for x in a.sizes.split(",")]
    names = set(a.glyphs.split(",")) if a.glyphs else None
    from multiprocessing import Pool
    todo = set(names or ()) or {n for f in a.fonts for n in TTFont(f).getGlyphOrder()}      # Sans and Narrow have glyphs Mono lacks
    parts = [{n for n in todo if zlib.crc32(n.encode()) % 3 == k} for k in range(3)]           # even shares of the work
    jobs = [(f, group, part) for f in a.fonts for group in by_design(f, sizes) for part in parts]
    with Pool() as pool:
        res = pool.starmap(check, jobs, chunksize=1)
    per = {}
    for (f, _, _), r in zip(jobs, res):
        per.setdefault(f, []).extend(r)
    ok = known()
    bad = 0; new_rows = []
    for f in a.fonts:
        fn = short(f)
        fails = per[f]
        new = [x for x in fails if x[1] not in ok.get((fn, x[0]), ())]
        bad += len(new)
        print(f"{os.path.basename(f)}: {len(new)} new problems, {len(fails) - len(new)} known")
        by = {}
        for n, s, why in fails:
            tag = "NEW   " if s not in ok.get((fn, n), ()) else "known "
            by.setdefault(n, []).append(f"{tag}{s}px {why}")
        for n, v in sorted(by.items()):
            print(f"  {n:18} " + " | ".join(v))
        for n in sorted({x[0] for x in new}):
            new_rows.append(f"{n} {fn} {','.join(str(x[1]) for x in new if x[0] == n)}  # to review")
    if a.write_known and new_rows:
        with open(KNOWN_FILE, "a") as fh:
            fh.write("\n".join(new_rows) + "\n")
    print("PASS" if not bad else f"FAIL: {bad} new problems (fix them, or list glyph, font and sizes in tools/qa_separation_known.txt with a reason)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
