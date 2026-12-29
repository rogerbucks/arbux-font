"""Confusable-letter check: renders pairs that must never look alike (I l 1 | O 0 o …) at several sizes and weights
and reports how different they are (share of pixels that differ). Run: python3 tools/qa_confusables.py [font.ttf]

A result under LIMIT fails, unless tools/qa_confusables_known.txt lists it for that font: then it fails only when it gets
worse than the listed score. Take a line out of that file once its pair is drawn apart.
    python3 tools/qa_confusables.py font.ttf --list     # prints the lines for the known file"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

PAIRS = ["Il", "I1", "l1", "O0", "o0", "|l", "rn m", "cl d", "5S", "8B", "2Z", "6b", "9g", "uv", "ae", "ao", "aq"]
LIMIT = 0.25
SLACK = 0.01          # a listed result may drift this much before it counts as worse
KNOWN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qa_confusables_known.txt")


def known(font):
    """{(pair, size, weight): listed score} for this font file."""
    out, name = {}, os.path.basename(font)
    if os.path.exists(KNOWN):
        for line in open(KNOWN, encoding="utf-8"):
            f = [x.strip() for x in line.split("|")]
            if line.strip() and not line.startswith("#") and len(f) >= 5 and f[0] == name:
                out[(f[1].replace("bar", "|"), int(f[2]), int(f[3]))] = float(f[4])
    return out


def render(font, ch, size, wght, opsz):
    f = ImageFont.truetype(font, size)
    try:
        f.set_variation_by_axes([wght, opsz])
    except Exception:
        pass
    im = Image.new("L", (size * 3, size * 2), 0)
    ImageDraw.Draw(im).text((size // 2, size // 4), ch, font=f, fill=255)
    a = np.asarray(im) > 96
    ys, xs = np.nonzero(a)
    if len(xs) == 0:
        return a
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def diff(a, b):
    h, w = max(a.shape[0], b.shape[0]), max(a.shape[1], b.shape[1])
    pa = np.zeros((h, w), bool); pb = np.zeros((h, w), bool)
    pa[:a.shape[0], :a.shape[1]] = a; pb[:b.shape[0], :b.shape[1]] = b
    return (pa ^ pb).sum() / max(1, (pa | pb).sum())


def main(font, listing=False):
    worst = []
    for size in (11, 16, 32):
        for wght in (200, 400, 800):
            opsz = max(5, min(72, size))
            for p in PAIRS:
                a, b = (p.split() if " " in p else (p[0], p[1]))
                d = diff(render(font, a, size, wght, opsz), render(font, b, size, wght, opsz))
                worst.append((d, p, size, wght))
    worst.sort()
    listed = known(font)
    if listing:
        for d, p, s, w in worst:
            if d < LIMIT:
                print(f"{os.path.basename(font)} | {p.replace('|', 'bar')} | {s} | {w} | {d:.2f} | TODO why")
        return 0
    print("least different pairs (0 = identical, 1 = nothing shared):")
    for d, p, s, w in worst[:12]:
        print(f"  {p:6} {s:3}px wght {w}: {d:.2f}")
    low = [x for x in worst if x[0] < LIMIT]
    bad = [x for x in low if (x[1], x[2], x[3]) not in listed or x[0] < listed[(x[1], x[2], x[3])] - SLACK]
    for d, p, s, w in bad:
        was = listed.get((p, s, w))
        print(f"  FAIL {p} {s}px wght {w}: {d:.2f}" + (f", worse than the listed {was:.2f}" if was is not None else f", under {LIMIT} and not listed"))
    fixed = [k for k in listed if k not in {(x[1], x[2], x[3]) for x in low}]
    for p, s, w in fixed:
        print(f"  now clear, take it out of qa_confusables_known.txt: {p} {s}px wght {w}")
    if bad:
        print(f"FAIL {len(bad)} look-alike results are new or worse")
    elif low:
        print(f"KNOWN {len(low)} results under {LIMIT}, all listed")
    else:
        print("PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(args[0] if args else "build/var/ArbuxSans[opsz,wght].ttf", "--list" in sys.argv))
