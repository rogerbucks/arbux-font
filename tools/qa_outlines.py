"""Are the letters of the single-weight fonts clean shapes, ready to be turned into outlines or given an outer stroke in a design app?

The variable fonts keep overlapping strokes, so that every weight fits; tools/build_static.py joins them. A crossing that is left shows as a
line or a slit through the letter once it is an outline, and a speck without any size becomes a stray object.

    python3 tools/qa_outlines.py                # every font in build/var/static/: everyday characters, Greek, Cyrillic and symbols
    python3 tools/qa_outlines.py <font file>
"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import numpy as np
import pathops
from fontTools.ttLib import TTFont
from qa_bumps import ROOT, _Whole, pieces, wanted

SPECK = 6                                            # square units: a contour smaller than this can't be seen at any size
STEPS = 4, 48                                        # a curve is checked as four lines, and a crossing found so once more with finer ones


def outline(font, name):
    glyphs = font.getGlyphSet(); path = pathops.Path()
    glyphs[name].draw(_Whole(glyphs, path.getPen(glyphSet=glyphs)))
    return path


def faults(path, steps=STEPS[0]):
    """(crossings [(x, y)], number of specks) of an outline."""
    start, end = [], []
    for part in pieces(path):
        line = []
        for piece in part:
            a, *c, b = piece
            line += [a] if not c else [tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * q + t * t * r for p, q, r in zip(a, c[0], b)) for t in (i / steps for i in range(steps))]
        line = [p for i, p in enumerate(line) if p != line[i - 1]]
        start += line; end += line[1:] + line[:1]
    specks = sum(abs(c.area) < SPECK for c in path.contours)
    if not start: return [], specks
    P, Q = np.array(start, float), np.array(end, float); D = Q - P
    side = lambda X: D[:, None, 0] * (X[None, :, 1] - P[:, None, 1]) - D[:, None, 1] * (X[None, :, 0] - P[:, None, 0])
    apart = side(P) * side(Q) < -1e-6                                       # the ends of line j lie on both sides of line i
    cross = [tuple(map(round, start[i])) for i, j in np.argwhere(apart & apart.T) if i < j]
    return faults(path, STEPS[1]) if cross and steps == STEPS[0] else (cross, specks)


def _one(path):
    font = TTFont(path)
    return path, {ch: f for name, ch in wanted(font).items() if any(f := faults(outline(font, name)))}


def main(paths):
    paths = paths or sorted(glob.glob(f"{ROOT}/build/var/static/*.ttf"))
    failed = 0
    with Pool() as pool:
        for path, found in pool.imap(_one, paths):
            failed += len(found)
            for ch, (cross, specks) in found.items():
                print(f"FAIL {os.path.basename(path)} U+{ord(ch):04X} {ch}: " + ", ".join(x for x in (cross and f"lines cross at {cross[:3]}", specks and f"{specks} specks") if x))
    print(f"Outlines: {len(paths)} single-weight fonts, " + (f"{failed} characters with crossing lines or specks" if failed else "every character is a clean shape"))
    return failed


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) or not glob.glob(f"{ROOT}/build/var/static/*.ttf") else 0)
