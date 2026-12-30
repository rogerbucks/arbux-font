"""No two characters touch (docs/design-spec.md, "Nothing touches"; Roger, 2026-12-30: common pairs on every change).

Every pair of the letters, figures and punctuation of English, set as an app sets it (kerning and swaps included), in every font, weight and
size. The white between the two is measured along every height; a pair with less than LEAST units fails.
With --all, every accented Latin letter, Greek and Cyrillic too, at the lightest, Regular and heaviest weight: the nightly run.
Arbux Joined is left out: its letters join on purpose (tools/qa_joined.py).

    python3 tools/qa_touching.py [--all] [fonts]          # under a minute; --all takes a few minutes"""
import glob, itertools, os, sys, unicodedata
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import skia
import uharfbuzz as hb
from fontTools.ttLib import TTFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spacing import _SkiaPen

LEAST = 12                     # units: a quarter of a pixel at 20px. Less than that reads as touching
STEP = 5                       # units between two measured heights
NEAR = 3                       # steps up and down that count as beside each other
COMMON = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.,:;!?'\"()[]{}/\\&@#%*+-=<>$£€“”‘’–—…·•"
JOINS = {"–", "—", "…"}        # a line of these is one line
WHY = {}                       # (font, pair): reason


def points(font, wide):
    axes = {a.axisTag: a for a in font["fvar"].axes}
    w = axes["wght"]
    weights = sorted({w.minValue, 400, w.maxValue} if wide else {w.minValue, 400, 600, 700, w.maxValue})
    sizes = ((10, 16, 72) if wide else (5, 10, 16, 24, 36, 72)) if "opsz" in axes else (None,)
    return [{"wght": a, **({"opsz": o} if o else {})} for a in weights for o in sizes]


def sides(gs, name, top, bottom):
    """First and last ink at every height, in units."""
    pen = _SkiaPen(); pen.glyphSet = gs; gs[name].draw(pen); p = pen.p; b = p.computeTightBounds(); rows = (top - bottom) // STEP + 1
    left, right = np.full(rows, 9e4), np.full(rows, -9e4)
    if p.isEmpty(): return left, right
    x0 = int(b.left()) - 4; width = int(b.width()) + 8
    s = skia.Surface(width, rows); c = s.getCanvas(); c.clear(0xFFFFFFFF); c.scale(1, -1 / STEP); c.translate(-x0, -top)
    c.drawPath(p, skia.Paint(Color=0xFF000000, AntiAlias=False))
    ink = s.makeImageSnapshot().toarray()[:, :, 0] < 128; has = ink.any(1)
    left[has] = ink.argmax(1)[has] + x0; right[has] = width - ink[:, ::-1].argmax(1)[has] + x0
    return left, right


def measure(job):
    path, at, wide = job
    font = TTFont(path); cmap = font.getBestCmap(); order = font.getGlyphOrder(); gs = font.getGlyphSet(location=at)
    face = hb.Font(hb.Face(hb.Blob.from_file_path(path))); face.set_variations(at)
    chars = [c for c in COMMON if ord(c) in cmap]
    if wide:
        chars += [chr(u) for u in sorted(cmap) if (0xA0 < u < 0x250 or 0x370 <= u < 0x530 or 0x1E00 <= u < 0x2000) and unicodedata.category(chr(u)) in ("Lu", "Ll") and chr(u) not in chars]
    top, bottom = font["hhea"].ascent + 100, font["hhea"].descent - 100; seen = {}; bad = []

    def side(n):
        if n not in seen: seen[n] = sides(gs, order[n], top, bottom)
        return seen[n]
    for a in chars:
        rows = []; pairs = []
        for b in chars:
            if a == b and a in JOINS: continue
            buf = hb.Buffer(); buf.add_str(a + b); buf.guess_segment_properties(); hb.shape(face, buf)
            info, pos = buf.glyph_infos, buf.glyph_positions
            if len(info) != 2: continue                                         # one drawing for both, or a letter built of parts
            rows.append(side(info[1].codepoint)[0] + pos[0].x_advance + pos[1].x_offset - pos[0].x_offset); pairs.append((b, side(info[0].codepoint)[1]))
        if not rows: continue
        L = np.array(rows); R = np.array([r for _, r in pairs]); least = np.full(len(rows), 9e4)
        for k in range(-NEAR, NEAR + 1):
            away = np.roll(L, k, 1) - R; flat = away.min(1)
            least = np.minimum(least, np.where(flat > 0, np.hypot(flat, k * STEP), flat))
        bad += [(a + b, int(g)) for (b, _), g in zip(pairs, least) if g < LEAST]
    return os.path.basename(path), at, bad, len(chars)


def main(args=()):
    wide = "--all" in args
    paths = [a for a in args if not a.startswith("--")] or sorted(p for p in glob.glob(os.path.join(os.path.dirname(__file__), "../build/var/*wght].ttf")) if "Joined" not in p)
    if not paths:
        print("no fonts in build/var: build them first"); return 1
    jobs = [(p, at, wide) for p in paths for at in points(TTFont(p), wide)]; worst = {}; count = 0
    with ProcessPoolExecutor(os.cpu_count()) as pool:
        for name, at, bad, n in pool.map(measure, jobs):
            count += n * n
            for pair, g in bad:
                if (name.split("[")[0], pair) not in WHY: worst.setdefault((name, pair), []).append((g, at))
    for (name, pair), hits in sorted(worst.items(), key=lambda x: min(h[0] for h in x[1])):
        g, at = min(hits, key=lambda h: h[0])
        print(f"  {name}: {pair}  {'overlaps by ' + str(-g) if g <= 0 else str(g) + ' units apart'} at {', '.join(f'{k} {v:g}' for k, v in at.items())}; {len(hits)} settings")
    print(f"touching: {count:,} pairs in {len(jobs)} settings, {len(worst)} touch" if worst else f"touching: {count:,} pairs in {len(jobs)} settings, none touch")
    return 1 if worst else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
