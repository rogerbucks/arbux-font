"""Is the stroke width even? Compares every character with its own script, and every script with the English letters of Arbux Sans.

    python3 tools/qa_weight.py                      # all preview fonts in preview/ (first: python3 tools/previews.py get), Regular; the report goes to build/qa/weight.md
    python3 tools/qa_weight.py korean thai          # some scripts
    python3 tools/qa_weight.py --font some.ttf ...  # any font files, for example trial builds

The aim is equal darkness by eye, not one stroke width: a character with many strokes needs thinner ones. Two things are measured:
- darkness: ink blurred over a tenth of an em, seen where the ink is. 1.00 is as dark as English. A script passes between SCRIPT[0] and SCRIPT[1];
  published Chinese, Korean and Indian fonts come out at 1.2 to 1.3 on this scale.
- stroke: the width against what a character that crowded should have (CURVE, from Noto Sans SC and KR beside Noto Sans).
  A character stands out when it is more than ODD away from the middle of its own script.
It reports and never blocks: pictures, music and scripts written with thick and thin strokes need a person to look.
"""
import glob, os, sys, tempfile, unicodedata
from concurrent.futures import ProcessPoolExecutor

import freetype as ft
import numpy as np
from fontTools.ttLib import TTFont
from scipy import ndimage as nd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PX = 160                                   # pixels per em: a Regular stroke is 11 wide
SCRIPT, ODD = (0.87, 1.30), 0.25
CURVE = ((4.0, 1.0), (5.3, .87), (6.0, .82), (6.7, .77), (7.35, .74), (8.05, .70), (8.7, .66), (9.45, .625), (14.0, .42), (20.0, .30))      # crowding (stroke length per square em of its box): share of the English stroke
ENGLISH = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def face(path, wght=400, opsz=16):
    f = ft.Face(path)
    f.set_pixel_sizes(0, PX)
    try:
        axes = [a.tag for a in f.get_variation_info().axes]
    except ft.FT_Exception:
        axes = []
    if axes:
        f.set_var_design_coords([{"wght": wght, "opsz": opsz}.get(t, 0) for t in axes])
    return f


def measure(f, code):
    """Stroke width (units), crowding and darkness of one character, or None for blanks and dots."""
    f.load_char(code, ft.FT_LOAD_RENDER | ft.FT_LOAD_NO_HINTING)
    b, adv = f.glyph.bitmap, f.glyph.linearHoriAdvance / 65536
    if b.width < 3 or b.rows < 3:
        return None
    a = np.pad(np.array(b.buffer, np.uint8).reshape(b.rows, b.pitch)[:, :b.width] / 255, 2)
    ink = a.sum()
    edge = np.hypot(a[1:, 1:] - a[:-1, :-1], a[1:, :-1] - a[:-1, 1:]).sum() / 2 ** .5      # length of the outline
    width, length = 2 * ink / edge, edge / 2
    if length < 2.2 * width:               # a dot or a solid shape has no stroke
        return None
    box = max(b.width, .9 * adv, .3 * PX) * max(b.rows, .5 * PX)
    s, n = 5, max(1, round(adv / 5))       # darkness: ink blurred over a tenth of an em, seen where the ink is, with the same letter on both sides
    h, w = -(-a.shape[0] // s) * s, -(-a.shape[1] // s) * s
    q = np.zeros((h, w))
    q[:a.shape[0], :a.shape[1]] = a
    q = q.reshape(h // s, s, w // s, s).mean((1, 3))
    p = 10
    row = np.zeros((q.shape[0] + 2 * p, q.shape[1] + 2 * p + 2 * n))
    for k in (0, n, 2 * n):
        row[p:p + q.shape[0], p + k:p + k + q.shape[1]] += q
    seen = nd.gaussian_filter(row, .1 * PX / s)[p:p + q.shape[0], p + n:p + n + q.shape[1]]
    return width / PX * 1000, length * PX / box, float((seen * q).sum() / q.sum())


def font(path, wght=400):
    """{code: (stroke, crowding, darkness)} for every character of a font."""
    f, out = face(path, wght), {}
    for code, _ in f.get_chars():
        if code > 32 and (m := measure(f, code)):
            out[code] = m
    return out


def english():
    """Stroke and darkness of the English letters of Arbux Sans."""
    with tempfile.TemporaryDirectory() as d:
        f = TTFont(f"{ROOT}/fonts/variable/ArbuxSans[opsz,wght].woff2")
        f.flavor = None
        f.save(f"{d}/sans.ttf")
        g = face(f"{d}/sans.ttf")
        return np.median([measure(g, ord(c)) for c in ENGLISH], axis=0)[[0, 2]]


def judge(found, eng):
    """(darkness, stroke, pale characters, heavy characters) of a script, against English = 1. Letters set the middle; without letters, every sign does."""
    letters = [c for c in found if unicodedata.category(chr(c))[0] == "L"]
    codes = letters if len(letters) > 7 else list(found)
    if not codes:
        return None
    v = np.array([found[c] for c in codes])
    share = v[:, 0] / eng[0] / np.interp(v[:, 1], *zip(*CURVE))
    mid = np.median(share)
    return float(np.median(v[:, 2]) / eng[1]), float(mid), [c for c, s in zip(codes, share) if s < mid * (1 - ODD)], [c for c, s in zip(codes, share) if s > mid * (1 + ODD)]


def verdict(dark):
    return "too pale" if dark < SCRIPT[0] else "too dark" if dark > SCRIPT[1] else "even"


def main(args):
    if args[:1] == ["--font"]:
        paths = args[1:]
    else:
        import build_script as bs
        paths = [f"{ROOT}/preview/{os.path.basename(bs.font_path(s)).split('[')[0]}.ttf" for s in args] or glob.glob(f"{ROOT}/preview/*.ttf")
    paths.sort(key=os.path.getsize, reverse=True)
    eng = english()
    with ProcessPoolExecutor() as pool:
        rows = [(os.path.basename(p).removeprefix("Arbux").split("Preview")[0], *j) for p, d in zip(paths, pool.map(font, paths)) if (j := judge(d, eng))]
    rows.sort(key=lambda r: r[1])
    some = lambda cs: " ".join(f"{c:04X}" for c in cs[:12]) + (" ..." if len(cs) > 12 else "")
    out = ["# Stroke width and darkness, Regular", "", f"English = 1.00. A script is even from {SCRIPT[0]} to {SCRIPT[1]}. {sum(verdict(r[1]) == 'even' for r in rows)} of {len(rows)} are.", "",
           "| Script | Darkness | Stroke | Result | Pale characters | Heavy characters |", "|---|---|---|---|---|---|"]
    out += [f"| {n} | {d:.2f} | {s:.2f} | {verdict(d)} | {len(p)} {some(p)} | {len(h)} {some(h)} |" for n, d, s, p, h in rows]
    os.makedirs(f"{ROOT}/build/qa", exist_ok=True)
    with open(f"{ROOT}/build/qa/weight.md", "w", encoding="utf8") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out[:6] + [r for r in out[6:] if "| even |" not in r or len(rows) < 12]))
    print("RESULT: weight report in build/qa/weight.md")


if __name__ == "__main__":
    main(sys.argv[1:])
