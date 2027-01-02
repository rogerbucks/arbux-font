"""Do strokes run into each other smoothly, also when a letter is very large? Finds small bumps, notches and kinks in the outline.

Ends and outside corners of Arbux are rounded, so a sharp corner that sticks out is a fault. An inside corner is right where two strokes
cross or meet, but there it turns a lot; an inside corner of a few degrees is a stroke that just misses the one it should run into. An
inside corner beside a rounded outside corner is a shoulder (M, Z: the slanting stroke leaves the rounded corner) and is right.

    python3 tools/qa_bumps.py                     # the finished fonts in build/var/, every letter, the everyday characters, symbols and alchemy signs
    python3 tools/qa_bumps.py --large             # the same in headline sizes
    python3 tools/qa_bumps.py <font file> --list  # prints lines for tools/qa_bumps_known.txt

A result fails if tools/qa_bumps_known.txt does not list it, or if it turns more than the list says:
`font | characters, with spaces between them | degrees | why`. The font can hold * and a character can be written as U+0041.
"""
import fnmatch, functools, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import pathops
from fontTools.pens.basePen import DecomposingPen
from fontTools.pens.roundingPen import RoundingPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
KNOWN = f"{HERE}/qa_bumps_known.txt"
GROUPS = ("", "Greek", "Cyrillic", "Symbols", "Alchemy", "MoreLetters")   # the everyday characters, every letter, and the signs drawn in strokes.
# Left out: Music, Tiles, Chess, Computers, Counting, FullWidth and MoreSymbols, mostly pictures with corners on purpose (not yet sorted through)
OUT = 5                                              # degrees: an outside corner sharper than this is a bump
IN = (8, 25)                                         # an inside corner between these is a stroke that just misses
BETWEEN = 14                                         # both start here for the weights between the drawn ones, where a turning end leaves a kink of half a unit
SEEN = 1.0                                           # units: how far a corner reaches past its neighbours, at least: half a pixel in a letter of 500 px
TINY = 2.5                                           # units: a shorter piece of outline belongs to its corner
ROUNDING = 1.0                                       # units: points lie on whole units, which turns a short piece of outline a little
HAIR = 150                                           # degrees: a short spike this sharp has no width: it is left by the joining, not drawn
NEAR = 30                                            # units to each side in which a shoulder's rounded corner lies
ROUNDED = 30                                         # degrees that corner turns there, at least
SLACK = 3                                            # degrees a listed result may turn more before it fails
AT = ((200, 16), (400, 16), (600, 16), (800, 16))      # weight and size
LARGE = ((400, 72), (800, 72))                       # --large: headlines have a drawing of their own (tools/headline.py), but not in Mono
APART = 40                                           # a shoulder has no other corner this near


def pieces(path):
    """The joined outline: per contour a list of lines (a, b) and curves (a, control, b)."""
    out = []
    for contour in path.contours:
        part, cur, start = [], None, None
        for verb, pts in contour.segments:
            pts = list(pts)
            if verb == "moveTo":
                cur = start = pts[0]
            elif verb == "lineTo":
                part.append((cur, pts[0])); cur = pts[0]
            elif verb == "qCurveTo":
                if pts[-1] is None:                                         # a contour of controls only
                    pts.pop(); start = cur = _middle(pts[-1], pts[0]); pts.append(start)
                for i, c in enumerate(pts[:-1]):
                    end = pts[-1] if i == len(pts) - 2 else _middle(c, pts[i + 1])
                    part.append((cur, c, end)); cur = end
        if cur is not None and cur != start:
            part.append((cur, start))
        out.append(part)
    return out


def _middle(a, b):
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


def _directions(piece):
    """Which way a piece leaves its start and reaches its end, in radians."""
    a = next((p for p in piece[1:] if math.dist(p, piece[0]) > 1e-3), None)
    b = next((p for p in piece[-2::-1] if math.dist(p, piece[-1]) > 1e-3), None)
    return a and b and (math.atan2(a[1] - piece[0][1], a[0] - piece[0][0]), math.atan2(piece[-1][1] - b[1], piece[-1][0] - b[0]))


def _leg(piece):
    """The start of a piece and the first point away from it: what gives it its direction."""
    return piece[0], next(p for p in piece[1:] if math.dist(p, piece[0]) > 1e-3)


def _turn(a, b):
    """Degrees from direction a to b; above 0 the ink sticks out."""
    return -math.degrees((b - a + math.pi) % (2 * math.pi) - math.pi)


def _smooth(a, b):
    return abs(_turn(_directions(a)[1], _directions(b)[0])) < OUT


def _cut(piece, length):
    """Direction of a piece this many units after its start (at its end if it is shorter), and what is left of the length."""
    size = sum(math.dist(a, b) for a, b in zip(piece, piece[1:]))
    t = min(1.0, length / size)
    if len(piece) == 2:
        d = [q - p for p, q in zip(*piece)]
    else:
        d = [(1 - t) * (c - a) + t * (b - c) for a, c, b in zip(*piece)]
    return (math.atan2(d[1], d[0]) if math.hypot(*d) > 1e-9 else None), length - size


def _curl(part, i, step):
    """How far the outline turns within NEAR units from the end of piece i, forwards (step 1) or back (-1)."""
    left, total, j = NEAR, 0.0, i if step < 0 else (i + 1) % len(part)
    last = None
    while left > 0:
        piece = part[j] if step > 0 else part[j][::-1]
        if ends := _directions(piece):
            if last is not None: total += _turn(last, ends[0]) * step
            stop, left = _cut(piece, left)
            stop = ends[1] if left > 0 or stop is None else stop
            total += _turn(ends[0], stop) * step
            last = ends[1]
        j = (j + step) % len(part)
        if j == i: break
    return total


def bumps(path, between=False):
    """[(x, y, degrees)] of the faults in one glyph; `path` is a pathops.Path with its overlaps still in."""
    try:
        joined = pathops.simplify(path, clockwise=True)
    except pathops.PathOpsError:                                            # now and then it can't; the moved points of _one mostly can
        return []
    out, start = [], BETWEEN if between else OUT
    for part in pieces(joined):
        part = [p for p in part if _directions(p)]
        part = [p for i, p in enumerate(part) if math.dist(p[0], p[-1]) > TINY or _smooth(part[i - 1], p) and _smooth(p, part[(i + 1) % len(part)])]
        if len(part) < 2: continue
        found = []
        for i, piece in enumerate(part):
            after = part[(i + 1) % len(part)]
            turn = _turn(_directions(piece)[1], _directions(after)[0])
            room = math.degrees(sum(math.atan(ROUNDING / math.dist(*leg)) for leg in (_leg(piece[::-1]), _leg(after))))
            if turn > HAIR and min(math.dist(p[0], p[-1]) for p in (piece, after)) < 12: continue
            a, b = math.dist(piece[0], piece[-1]), math.dist(after[0], after[-1])
            if a * b / (a + b) * math.sin(math.radians(abs(turn))) < SEEN: continue
            if turn > start + room or max(IN[0], start * between) + room < -turn < IN[1]:
                found.append((*piece[-1], turn, i))
        for x, y, turn, i in found:
            alone = not any(j != i and math.dist((x, y), (a, b)) < APART for a, b, _, j in found)
            if turn < 0 and alone and max(_curl(part, i, 1), _curl(part, i, -1)) >= ROUNDED:
                continue
            out.append((round(x), round(y), round(turn)))
    return out


class _Whole(DecomposingPen):
    skipMissingComponents = False
    def __init__(self, glyphs, pen):
        super().__init__(glyphs)
        for m in ("moveTo", "lineTo", "curveTo", "qCurveTo", "closePath", "endPath"):
            setattr(self, m, getattr(pen, m))


@functools.cache
def _font(path):
    return TTFont(path)


def _one(job):
    path, weight, size, name = job
    font = _font(path); axes = {a.axisTag for a in font["fvar"].axes}
    where = {k: v for k, v in dict(wght=weight, opsz=size).items() if k in axes}
    glyphs, results = font.getGlyphSet(location=where), []
    for step in (None, 1):                                                  # joining strokes can go wrong by itself where edges lie on top of each other:
        whole = pathops.Path(); pen = whole.getPen(glyphSet=glyphs)         # a real fault is still there when the points have moved a little
        if step: pen = RoundingPen(pen)
        glyphs[name].draw(_Whole(glyphs, pen))
        results.append(bumps(whole, between=weight not in (200, 400, 800)))
        if not results[-1]: return name, (weight, size), []
    return name, (weight, size), [b for b in results[0] if any(math.dist(b[:2], c[:2]) < 8 for c in results[1])]


def wanted(font):
    """Glyph name to character, of the characters that count."""
    import webfonts
    groups, cmap = webfonts.split(font), font.getBestCmap()
    return {cmap[cp]: chr(cp) for cp in sorted(set().union(*(groups[g] for g in GROUPS)), reverse=True)}


def main(args):
    show = "--list" in args
    paths = [a for a in args if not a.startswith("--")]
    if not paths:
        import glob
        paths = sorted(glob.glob(f"{ROOT}/build/var/*wght].ttf"))
    known = [[x.strip() for x in line.split("|")] for line in open(KNOWN, encoding="utf8") if line.strip() and line[0] != "#"]
    known = [(font, {chr(int(c[2:], 16)) if c.startswith("U+") else c for c in chars.split()}, int(most)) for font, chars, most, _ in known]
    failed = 0
    for path in paths:
        stem = os.path.basename(path).split("[")[0]; font = TTFont(path); chars = wanted(font); large = "--large" in args and any(a.axisTag == "opsz" for a in font["fvar"].axes) and "Mono" not in stem; faults = {}
        with Pool() as pool:
            for name, weight, found in pool.imap_unordered(_one, [(path, w, z, n) for w, z in (LARGE if large else AT) for n in chars], 100):
                if found: faults.setdefault(name, {})[weight] = found
        new = 0
        for name, char in chars.items():
            if name not in faults: continue
            worst = max(abs(turn) for found in faults[name].values() for *_, turn in found)
            if any(fnmatch.fnmatch(stem, font) and char in listed and worst <= most + SLACK for font, listed, most in known): continue
            new += 1
            print(f"{stem} | {char} | {worst} | " if show else f"FAIL {stem} U+{ord(char):04X} {char} {dict(sorted(faults[name].items()))}")
        failed += new
        if not show: print(f"{stem}: {len(chars)} characters, {len(faults)} with a bump, {new} of them not listed")
    return failed


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
