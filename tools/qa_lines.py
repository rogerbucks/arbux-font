#!/usr/bin/env python3
"""Letters end on their lines: every small letter, capital and figure, in every variable font, weight and size.

    python3 tools/qa_lines.py [font file ...]        # build/var by default. Exit code 1 if a letter ends off its line

A flat or pointed end stands exactly on its line: the baseline, the x-height, the line for capitals, the ascender or the
descender. A curve goes past it by one fixed amount, because a curve that only touches a line looks too small. Which letter
does what, and why, is in docs/design-spec.md, "Where letters end"; ENDS below is the same list. KNOWN holds what is off for
another reason. Change all three together."""
import glob, os, sys
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# line: (letters that end exactly on it, letters whose curve goes past it). Letters in neither end somewhere else on purpose: the tops of t, i and j, the tail of Q
ENDS = {"baseline": ("fhikmnrvwxz" "ABDEFHIKLMNPRTVWXYZ" "1247", "abcdelostu" "CGJOSU" "035689"),
        "x-height": ("uvwxyz", "acegmnopqrs"),
        "ascender": ("bdhkl", "f"),
        "capitals": ("ABDEFHIJKLMNPRTUVWXYZ" "1457", "CGOQS" "023689"),
        "descender": ("py", "gjq")}
# In Joined the letters run into each other, so the pen turns on the line itself: only o, which is a ring, goes past it, and x by a hair
JOINED = {"baseline": ("abcdefhiklmnrstuvwxz" "ABDEFHIKLMNPRTVWXYZ" "1247", "CGJOSU" "035689"), "x-height": ("acegmnpqrsuvwxyz", ""),
          "ascender": ("bdfhkl", ""), "capitals": ENDS["capitals"], "descender": ("gjpqy", "")}
SLACK = 1.6          # rounding to whole units, and between weights
KNOWN = {            # (font, line, letters, largest size, lightest weight): how far off, and why
    ("ArbuxMono", "descender", "gjpqy", 10, 500): (7, "bold Mono at 5 to 10px: the letter is stretched to its lines, and the tail with it"),
    ("ArbuxJoined", "x-height", "vwx", 99, 200): (4, "round ends of slanting strokes, most in bold"),
    ("ArbuxJoined", "baseline", "x", 99, 200): (2.5, "round ends of slanting strokes"),
}


def check(path):
    base = os.path.basename(path).split("[")[0]; joined = "Joined" in base; font = TTFont(path); cmap = font.getBestCmap(); bad = []; n = 0
    axes = {a.axisTag for a in font["fvar"].axes}
    for size in (8, 16, 72) if "opsz" in axes else (16,):
        for w in range(200, 801, 100):
            gs = font.getGlyphSet(location={"wght": w, **({"opsz": size} if "opsz" in axes else {})})

            def box(c):
                pen = BoundsPen(gs); gs[cmap[ord(c)]].draw(pen); return pen.bounds
            line = {"baseline": 0, "x-height": box("x" if not joined else "z")[3], "ascender": box("h")[3], "capitals": box("H")[3], "descender": box("p")[1]}
            curve = {False: -box("o")[1], True: -box("O")[1]}
            if not joined and abs(curve[False] - curve[True]) > SLACK: bad.append(f"{base} {w} at {size}: o goes {curve[False]:.0f} past the baseline, O {curve[True]:.0f}")
            for name, (flat, round_) in (JOINED if joined else ENDS).items():
                for c in flat + round_:
                    way, end = (1, box(c)[3]) if name not in ("baseline", "descender") else (-1, box(c)[1])
                    off = (end - line[name]) * way - (curve[not c.islower()] if c in round_ else 0); n += 1
                    room = max([SLACK] + [v for (f, l, cs, top, low), (v, _) in KNOWN.items() if base.replace("-Italic", "") == f and l == name and c in cs and size <= top and w >= low])
                    if abs(off) > room: bad.append(f"{base} {w} at {size}: {c} ends {abs(off):.1f} {'past' if off > 0 else 'short of'} where it should at the {name}")
    return bad, n


def main(argv=None):
    files = argv or [f for f in sorted(glob.glob(f"{glob.escape(ROOT)}/build/var/Arbux*.ttf")) if not any(k in f for k in ("Micro", "Colour", "Math"))]
    total = 0; fails = 0
    for f in files:
        bad, n = check(f); total += n; fails += len(bad)
        print(f"{'FAIL' if bad else 'PASS'}  {os.path.basename(f)}: {n} ends checked, {len(bad)} off their line")
        for b in bad[:40]: print("   ", b)
    print(f"Lines: {total} ends of letters and figures, {fails} off")
    return 1 if fails or not files else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
