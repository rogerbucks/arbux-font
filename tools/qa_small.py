"""Clear in small text on a screen (rule 14 of docs/design-language.md).

1. In a font whose letters all have one width, that width is a whole number of pixels at the common sizes, so every copy of a
   letter gets the same pixels. A width such as 620 gives 14.88 pixels at 12px on a Retina screen: each copy lands a little
   further on and the strokes look uneven.
2. The gaps inside e and s stay open in bold. Each letter is drawn in pixels as a screen does it, at four places within a
   pixel, and the test reads how grey its fullest gap is: 0 open, 1 closed.

    python3 tools/qa_small.py             # every main font in build/var, a few seconds
    python3 tools/qa_small.py --show      # with the figures
"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
from fontTools.ttLib import TTFont
import qa_rhythm

VAR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "build/var")
WHOLE = [(1, 16), (1, 24), (2, 12), (2, 16), (2, 20), (2, 24)]          # pixels per px (1 ordinary, 2 Retina), text size
SIZES = (10, 11, 12, 13, 14, 16)
# Fullest gap allowed, in pixels per px 1 and 2, up to 12px, at 13 and 14px, and from 16px. The best other fonts are no more open: Inter
# ExtraBold reaches 0.40, 0.32 and 0.15 on an ordinary screen.
LIMIT = {1: (0.50, 0.26, 0.14), 2: (0.05, 0.05, 0.05)}
SLANTED = 0.06                                                         # a slanted letter's gap is read at an angle
SKIP = {"ArbuxJoined": "for 16px and up, as its page says", "ArbuxMicro": "drawn pixel by pixel"}


def raster(path, px, dx):
    k = px / 1000; surface = skia.Surface(int(px * 1.5) + 8, int(px * 3)); c = surface.getCanvas()
    c.clear(0xFFFFFFFF); c.translate(3 + dx, int(px * 1.2) + 4); c.scale(k, -k); c.drawPath(path, skia.Paint(AntiAlias=True))
    return 1 - surface.toarray()[:, :, 0] / 255.0


def fullest(path, px):
    """How grey the fullest gap down the middle of e or s is, the mean of four places within a pixel."""
    b = path.getBounds(); out = []
    for dx in (0, 0.25, 0.5, 0.75):
        line = raster(path, px, dx)[:, int(3 + dx + b.centerX() * px / 1000)]
        tops = [i for i in range(1, len(line) - 1) if line[i] >= line[i - 1] and line[i] > line[i + 1] and line[i] > 0.45]
        gaps = [line[a:b_].min() for a, b_ in zip(tops, tops[1:])]
        out.append(max(gaps) if len(gaps) >= 2 else 1.0)                # a stroke that has merged with the next one: closed
    return float(np.mean(out))


def main(show=False):
    bad, fonts = [], [p for p in sorted(glob.glob(f"{VAR}/Arbux*.ttf")) if not os.path.basename(p).startswith(tuple(SKIP))]
    if not fonts:
        print("qa_small: no fonts in build/var"); return 1
    for p in fonts:
        font, name = TTFont(p, lazy=True), os.path.basename(p).split("[")[0]; cmap = font.getBestCmap()
        if "fvar" not in font: continue
        if font["post"].isFixedPitch:
            wide = font["hmtx"][cmap[ord("n")]][0]
            for d, s in WHOLE:
                if (wide * d * s) % font["head"].unitsPerEm:
                    bad.append(f"{name}: a letter is {wide * d * s / 1000:g} pixels wide at {s}px{' on Retina' if d == 2 else ''}, not a whole number")
        for w in (700, 800):
            row = []
            for s in SIZES:
                gs = font.getGlyphSet(location={"wght": w, "opsz": s}); step = 0 if s <= 12 else 1 if s < 16 else 2
                for d in (1, 2):
                    v = np.mean([fullest(qa_rhythm.outline(gs, cmap[ord(c)]), s * d) for c in "es"]); row.append(f"{v:.2f}")
                    if v > LIMIT[d][step] + (SLANTED if "Italic" in name else 0):
                        bad.append(f"{name} {w} at {s}px{' on Retina' if d == 2 else ''}: the gaps in e and s are {v:.0%} full")
            if show: print(f"{name:24}{w}  " + "  ".join(f"{s}px {row[2 * i]}/{row[2 * i + 1]}" for i, s in enumerate(SIZES)))
    print(f"qa_small: {len(fonts)} fonts, {len(bad)} faults"); print(*bad, sep="\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main("--show" in sys.argv))
