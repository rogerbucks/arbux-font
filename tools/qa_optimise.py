"""Check the variable fonts against docs/optimisation-standard.md. Exit code 1 if any rule fails.

    python3 tools/qa_optimise.py                      # build/var against build/var/unslimmed
    python3 tools/qa_optimise.py --dir D --before B   # other folders
    python3 tools/qa_optimise.py --step 5             # quicker look: compare every 5th character

--dir holds <font>.ttf and <font>.woff2; --before holds the same fonts saved just before slimming.
"""
import argparse, os, random, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.iup import iup_delta
from scipy.spatial import cKDTree
from webfonts import parts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Largest allowed WOFF2, in KB (1 KB = 1000 bytes). Raise one only with the reason in the commit message.
# These are the everyday files: Latin letters, figures, punctuation and the usual accents. Lowered 2026-12-24 (from 199, 234, 252
# and 292) when common symbols, Greek and Cyrillic got files of their own.
# Raised on 2026-12-28 for the grade axis (thinner strokes on dark backgrounds) and the letter forms by language: 5 to 9% more.
# Raised by 8 to 10 KB on 2026-12-28: tall accent stacks (Vietnamese above all) are pressed to fit the line, so that none is cut off,
# and each pressed stack is a shape of its own (68 more in Sans).
# Mono Italic, Easy Read and the Alchemy files raised by 2 or 3 KB on 2026-12-28: a slanting stroke now runs into a bar or stem without a step (Z, N, 4,
# triangles), which takes a few points more per corner.
# Sans, Mono, Mono Italic, Narrow and Narrow Italic raised by 2 to 4 KB on 2026-12-29: letters stay in the middle of their width at every size, and bold
# Mono reaches its lines, so more points move between sizes and weights (about 1.3% larger).
# Sans Italic, Mono, Mono Italic, Narrow and Narrow Italic raised by 1 to 2 KB on 2026-12-29: the simple a ends in a small tail, in all its accented letters too.
# Easy Read raised by 2 KB and Narrow by 1 KB on 2026-12-29: letters that share a shape now hold the same drawing, and q ends in a curved foot (about 0.8% larger).
# Raised by about 9% on 2026-12-29 (Roger, "lighter small bold"): small bold used to be bold plus a fixed amount, which takes no room. Now it has a correction
# of its own for about 950 everyday characters, it was 600. The same holds for the group files below. Arbux Mono, 625 wide, moves a little with it.
# Sans, Easy Read and Narrow raised by about 11% on 2026-12-30 (Roger, "full headline correction"): thinner bars, thinner joins and rounder turns at large
# sizes are a correction of their own for every letter. The same holds for their Greek, Cyrillic and MoreLetters files. Mono has no headline design; it
# shrank by 12 to 18% because its bold strokes are more even, so its limits came down.
# Raised on 2026-12-31 (Roger's 24 picks of the third review): Sans and Easy Read by about 30%, Narrow by 22%, Mono by 4 to 9%. ExtraBold is heavier,
# so its corrections are larger and more of them must be stored; the raised letters are drawn for headlines too; and joints that would show a
# kink keep the exact points that rounding used to drop (tools/slim.py). The groups of letters move with it.
LIMIT_KB = {"ArbuxSans[opsz,wght]": 234, "ArbuxSans-Italic[opsz,wght]": 272,
            "ArbuxMono[opsz,wght]": 175, "ArbuxMono-Italic[opsz,wght]": 206,
            "ArbuxEasyRead[opsz,wght]": 228, "ArbuxEasyRead-Italic[opsz,wght]": 268,          # as for Sans, which it is made from
            "ArbuxNarrow[opsz,wght]": 208, "ArbuxNarrow-Italic[opsz,wght]": 247}
# The files a page fetches only when it uses their characters (GROUPS in tools/webfonts.py): Sans, Sans Italic, Mono, Mono Italic, and Easy Read,
# Narrow and their italics for the groups that they have.
# Chess, italic, raised by 2 KB on 2026-12-29: a slanted piece now stands where the upright piece stands, so its place differs a little between weights.
# Music, Tiles, Chess, Computers, Counting and MoreSymbols raised on 2026-12-30 (Roger): their characters had one weight and now follow the text from
# ExtraLight to ExtraBold, so each stores its outline and two sets of changes. The everyday files stay as they were.
PART_LIMIT_KB = {"Music": (88, 92, 88, 92), "Tiles": (32, 32, 32, 32), "Chess": (35, 41, 37, 40), "Computers": (81, 82, 84, 85), "Counting": (18, 20, 18, 20),
                 "Alchemy": (87, 104, 95, 114), "FullWidth": (55, 61, 50, 56),
                 "Symbols": (72, 83, 82, 90, 72, 83, 65, 75), "Greek": (56, 64, 41, 48, 56, 64, 52, 61), "Cyrillic": (95, 110, 73, 84, 93, 110, 88, 104),      # Sans, Easy Read and Narrow raised 2026-12-28: these letters got kerning
                 "MoreSymbols": (1170, 1315, 1174, 1310), "MoreLetters": (815, 918, 787, 890, 115, 130, 105, 118)}      # the last four: letters of living languages in Easy Read and Narrow, 2026-12-29
MAX_REPEATED = 0.10      # share of stored outline pieces that are copies of another one
MAX_POINTS = 35         # outline points stored per everyday character (flat bold ends need two more per end than round ones)
MAX_POINTS_ALL = 48     # the same for the whole font: script, black-letter and picture symbols need more points than letters
MAX_TINY = 60           # combined weight-and-size changes of 1 unit or less, stored per character
MAX_SHAPE = 5.0          # largest outline difference before/after slimming, in 1/1000 em
# Weight, size and, where given, grade.
SETTINGS = [(400, 16, -100), (200, 16, -100), (800, 16, -50), (200, 5), (200, 16), (400, 5), (400, 10), (400, 16), (400, 72), (800, 5), (800, 16), (800, 72), (600, 8), (300, 40)]
LANGUAGES = ["en", "ro", "ca", "nl", "tr", "bg"]
SCALE = 64
PIECE = 8                # outlines are compared as straight pieces no longer than this


def stored(font):
    """What the font stores: share of repeated outline pieces, outline points per character, and combined
    weight-and-size changes of 1 unit or less per character (mostly rounding noise).

    A piece counts as repeated only if it also changes the same way with weight and size (within 2 units):
    pieces that match at Regular but not at ExtraBold can't be shared."""
    glyf, gvar = font["glyf"], font["gvar"].variations
    regions = sorted({tuple(sorted(v.axes.items())) for vs in gvar.values() for v in vs})
    kinds, pieces, repeated, points, tiny = {}, 0, 0, 0, 0
    for name in font.getGlyphOrder():
        g = glyf[name]
        for v in gvar.get(name, []):
            if len(v.axes) > 1:
                tiny += sum(d is not None and max(abs(d[0]), abs(d[1])) <= 1 for d in v.coordinates)
        if g.numberOfContours <= 0:
            continue
        coords, ends = [tuple(p) for p in g.coordinates], list(g.endPtsOfContours)
        points += len(coords)
        moves = np.zeros((len(regions), len(coords), 2))
        for v in gvar.get(name, []):
            full = iup_delta(v.coordinates, coords + [(0, 0)] * 4, ends)      # fill in the implied changes
            moves[regions.index(tuple(sorted(v.axes.items())))] = np.array(full[:-4], float)
        for start, end in zip([0] + [e + 1 for e in ends], [e + 1 for e in ends]):
            pts = coords[start:end]
            key = tuple((x - pts[0][0], y - pts[0][1], f & 1) for (x, y), f in zip(pts, g.flags[start:end]))
            move = moves[:, start:end] - moves[:, start:start + 1]
            known = kinds.setdefault(key, [])
            if any(np.abs(move - k).max(initial=0) <= 2 for k in known):
                repeated += 1
            else:
                known.append(move)
            pieces += 1
    chars = len(set(font.getBestCmap().values()))
    return repeated / pieces, points / chars, tiny / chars


def everyday_points(font, chars):
    """Outline points stored per character for these characters only, with the shared pieces they use."""
    cmap, glyf = font.getBestCmap(), font["glyf"]
    todo, seen = [cmap[u] for u in chars], set()
    while todo:
        name = todo.pop()
        if name not in seen:
            seen.add(name)
            todo += [c.glyphName for c in glyf[name].components] if glyf[name].isComposite() else []
    points = sum(len(glyf[n].coordinates) for n in seen if glyf[n].numberOfContours > 0)
    return points / len({cmap[u] for u in chars})


def hb_font(path):
    f = hb.Font(hb.Face(hb.Blob.from_file_path(path)))
    f.scale = (1000 * SCALE, 1000 * SCALE)
    return f


def outline(font, gid):
    """The glyph as short straight pieces (starts, ends), drawn by HarfBuzz."""
    segs, cur, first = [], [None], [None]

    def steps(length, least): return np.linspace(0, 1, max(least, int(np.ceil(length / PIECE))) + 1)[:, None]

    def move(x, y, _): cur[0] = first[0] = np.array([x, y]) / SCALE

    def line(x, y, _):
        p = np.array([x, y]) / SCALE
        if (p != cur[0]).any():
            segs.append(cur[0] + (p - cur[0]) * steps(np.linalg.norm(p - cur[0]), 1))
        cur[0] = p

    def quad(cx, cy, x, y, _):
        c, p = np.array([cx, cy]) / SCALE, np.array([x, y]) / SCALE
        t = steps(np.linalg.norm(c - cur[0]) + np.linalg.norm(p - c), 4)
        segs.append((1 - t) ** 2 * cur[0] + 2 * t * (1 - t) * c + t * t * p)
        cur[0] = p

    def close(_): line(*(first[0] * SCALE), None)

    fn = hb.DrawFuncs()
    fn.set_move_to_func(move); fn.set_line_to_func(line); fn.set_quadratic_to_func(quad); fn.set_close_path_func(close)
    font.draw_glyph(gid, fn)
    return (np.concatenate([s[:-1] for s in segs]), np.concatenate([s[1:] for s in segs])) if segs else None


def farthest(p, q):
    """Largest distance from outline p to outline q."""
    a, d = q[0], q[1] - q[0]
    _, near = cKDTree(a + d / 2).query(p[0], k=min(12, len(a)))
    near = near.reshape(len(p[0]), -1)
    w, d = p[0][:, None] - a[near], d[near]
    u = np.clip((w * d).sum(-1) / np.maximum((d * d).sum(-1), 1e-12), 0, 1)
    return np.linalg.norm(w - u[..., None] * d, axis=-1).min(1).max()


def compare(before, after, step):
    """(largest shape difference, its glyph, advance differences, shaping differences)"""
    names = TTFont(before).getGlyphOrder()
    same = {n: i for i, n in enumerate(TTFont(after).getGlyphOrder())}      # slimming may add glyphs that others share
    here = {n: i for i, n in enumerate(names)}; back = {i: here.get(n, n) for n, i in same.items()}
    a, b = hb_font(before), hb_font(after)
    chars = sorted(a.face.unicodes)
    if chars != sorted(b.face.unicodes):
        return None
    rnd = random.Random(1)
    texts = ["".join(map(chr, rnd.choices(chars, k=40))) for _ in range(150)] + ["AVATAR Wave To. 1/2 first flat", "Ёлка Γειά Tạ Việt", "col·legi COL·LEGI", "bíj́na bíjna", "İfi fi ış şţ", "Във всички случаи"] * 2
    worst, adv, shaped = (0.0, "-"), 0, 0
    for w, o, *grade in SETTINGS:
        for f in (a, b):
            f.set_variations({"wght": w, "opsz": o, "GRAD": grade[0] if grade else 0})
        for gid, name in enumerate(names):
            adv += a.get_glyph_h_advance(gid) != b.get_glyph_h_advance(same[name])
            if gid % step:
                continue
            p, q = outline(a, gid), outline(b, same[name])
            if (p is None) != (q is None):
                worst = (float("inf"), name)
            elif p is not None:
                worst = max(worst, (max(farthest(p, q), farthest(q, p)), f"{name} at wght {w}, opsz {o}" + (f", GRAD {grade[0]}" if grade else "")))
        for i, text in enumerate(texts):
            runs = []
            for f, order in ((a, range(len(names))), (b, back)):
                buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); buf.language = LANGUAGES[i % len(LANGUAGES)]
                hb.shape(f, buf, {t: i % 2 == 0 for t in ("liga", "dlig", "frac", "ss01", "ss02", "ss03", "tnum", "sups", "case", "zero")})
                runs.append([(order[g.codepoint], g.cluster, p.x_advance, p.x_offset, p.y_offset)
                             for g, p in zip(buf.glyph_infos, buf.glyph_positions)])
            shaped += runs[0] != runs[1]
    return worst[0], worst[1], adv, shaped


def check(args):
    base, folder, before, step = args
    rows, ttf, woff = [], f"{folder}/{base}.ttf", f"{folder}/{base}.woff2"
    if not (os.path.exists(ttf) and os.path.exists(woff)):
        return base, [(False, "files", f"{base}.ttf and .woff2 must both exist")]
    kb = os.path.getsize(woff) / 1000
    rows.append((kb <= LIMIT_KB[base], "1 size", f"{kb:.0f} KB (limit {LIMIT_KB[base]})"))
    everyday = set(TTFont(woff).getBestCmap())
    web = set(everyday)
    for name, file in parts(woff):
        limit = dict(zip(LIMIT_KB, PART_LIMIT_KB[name]))
        kb = os.path.getsize(file) / 1000 if os.path.exists(file) else float("inf")
        rows.append((kb <= limit[base], f"1 size, {name} file", f"{kb:.0f} KB (limit {limit[base]})"))
        web |= set(TTFont(file).getBestCmap()) if kb < 1e9 else set()
    lost = set(TTFont(ttf).getBestCmap()) ^ web
    rows.append((not lost, "1 nothing lost in the split", f"{len(lost)} characters differ between the web files and the TTF"))
    font = TTFont(ttf); font["post"].formatType = TTFont(woff)["post"].formatType
    glyf, hmtx = font["glyf"], font["hmtx"]
    off = [n for n in font.getGlyphOrder() if glyf[n].numberOfContours and hmtx[n][1] != glyf[n].xMin]
    rows.append((not off, "2 side spacing", f"{len(off)} characters off-centre"))
    rep, points, tiny = stored(font)
    rows.append((tiny <= MAX_TINY, "3 rounding noise", f"{tiny:.0f} tiny changes per character (limit {MAX_TINY})"))
    few = everyday_points(font, everyday & set(font.getBestCmap()))
    rows.append((few <= MAX_POINTS, "4 outline points, everyday", f"{few:.0f} per character (limit {MAX_POINTS})"))
    rows.append((points <= MAX_POINTS_ALL, "4 outline points, whole font", f"{points:.0f} per character (limit {MAX_POINTS_ALL})"))
    rows.append((rep <= MAX_REPEATED, "5 repeated shapes", f"{rep:.0%} (limit {MAX_REPEATED:.0%})"))
    rows.append((font["post"].formatType == 3, "6 no glyph names in WOFF2", f"post format {font['post'].formatType:g}"))
    ref = f"{before}/{base}.ttf"
    if not os.path.exists(ref):
        rows.append((False, "7 same letters", f"no pre-slimming font at {ref}"))
    else:
        r = compare(ref, ttf, step)
        rows.append((False, "7 same letters", "character sets differ") if r is None else
                    (r[0] <= MAX_SHAPE and not r[2] and not r[3], "7 same letters",
                     f"shape {r[0]:.1f}/1000 at most ({r[1]}), {r[2]} width and {r[3]} shaping differences"))
    return base, rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", default=f"{ROOT}/build/var")
    ap.add_argument("--before")
    ap.add_argument("--step", type=int, default=1)
    ap.add_argument("--only", nargs="*", default=[""], help="fonts whose name holds one of these, such as Sans Narrow")
    a = ap.parse_args(argv)
    jobs = [(b, a.dir, a.before or f"{a.dir}/unslimmed", a.step) for b in LIMIT_KB if any(o in b for o in a.only)]
    failed = 0
    with ProcessPoolExecutor() as pool:
        for base, rows in pool.map(check, jobs):
            print(base)
            for ok, rule, detail in rows:
                failed += not ok
                print(f"  {'PASS' if ok else 'FAIL'}  {rule}: {detail}")
    print("Optimisation standard:", f"{failed} FAILED" if failed else "all passed")
    return failed


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
