#!/usr/bin/env python3
"""Letters end on their lines: every small letter, capital and figure, in every variable font, weight and size.

    python3 tools/qa_lines.py [font file ...]        # build/var by default. Exit code 1 if a letter ends off its line

Every end, flat, pointed or curved, stands exactly on its line: the baseline, the x-height, the line for capitals, the ascender or the
descender (Roger, 2026-12-29). What is off, and why, is in docs/design-spec.md, "Where letters end", and in KNOWN below. Change both together."""
import glob, os, sys
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from headline import OVER

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The letters that end on each line. Those left out end somewhere else on purpose: the tops of t, i and j, the tail of Q
ENDS = {"baseline": ("fhiklmnrtvwxz" "ABDEFHIKLMNPRTVWXYZ" "1247" "abcdeosu" "CGJOSU" "035689"),
        "x-height": "uvwxyzacegmnopqrs", "ascender": "bdhklf", "capitals": "ABDEFHIJKLMNPRTUVWXYZ" "1457" "CGOQS" "023689", "descender": "pqygj"}
JOINED = {"baseline": ("abcdefhiklmnrstuvwxz" "ABDEFHIKLMNPRTVWXYZ" "1247" "CGJOSU" "035689"), "x-height": "acegmnpqrsuvwxyz",
          "ascender": "bdfhkl", "capitals": ENDS["capitals"], "descender": "gjpqy"}
# In the design for 72px the curves of these go OVER past their line (tools/headline.py; Roger, 2026-12-30). Mono and Joined keep the lines
CURVED = {"baseline": "abcdelostuCGJOSU035689", "x-height": "acegmnopqrs", "ascender": "f", "capitals": "CGOQS023689", "descender": "gj"}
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
            for name, letters in (JOINED if joined else ENDS).items():
                for c in letters:
                    way, end = (1, box(c)[3]) if name not in ("baseline", "descender") else (-1, box(c)[1])
                    off = (end - line[name]) * way - (OVER if size == 72 and "Mono" not in base and not joined and c in CURVED[name] else 0); n += 1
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
