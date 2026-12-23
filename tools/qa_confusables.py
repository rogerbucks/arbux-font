"""Confusable-letter check: renders pairs that must never look alike (I l 1 | O 0 o …) at several sizes and weights
and reports how different they are (share of pixels that differ). Run: python3 tools/qa_confusables.py [font.ttf]"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

PAIRS = ["Il", "I1", "l1", "O0", "o0", "|l", "rn m", "cl d", "5S", "8B", "2Z", "6b", "9g", "uv", "ae"]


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


def main(font):
    worst = []
    for size in (11, 16, 32):
        for wght in (200, 400, 800):
            opsz = max(5, min(72, size))
            for p in PAIRS:
                a, b = (p.split() if " " in p else (p[0], p[1]))
                d = diff(render(font, a, size, wght, opsz), render(font, b, size, wght, opsz))
                worst.append((d, p, size, wght))
    worst.sort()
    print("least different pairs (0 = identical, 1 = nothing shared):")
    for d, p, s, w in worst[:12]:
        print(f"  {p:6} {s:3}px wght {w}: {d:.2f}")
    bad = [x for x in worst if x[0] < 0.25]
    print("PASS" if not bad else f"CHECK {len(bad)} pairs under 0.25")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "build/var/ArbuxSans[opsz,wght].ttf"))
