#!/usr/bin/env python3
"""The dot on top of a roof (宀 亠 穴) in the Chinese sets, after tools/han_fit.py has placed the parts.
The fit follows the long strokes, so on a flat roof the dot can sink into the line below it. This measures the dot in Unicode's charts, or for sets 1 to 5 in the
published fonts, and gives ours the same height. In sets 1 to 5 the parts that carry such a dot themselves (立 言 方 文 高 ...) get it too: without it 童 and 案 are misread at 12px.
Usage: python3 tools/han_dots.py <set number> [characters]
"""
import os, re, sys
import numpy as np
import han_charts as hc

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = 1000 / hc.EM                                             # layout units in one dot of the chart picture
ROOF = {"宀": (.32, .28), "亠": (.60, .56), "穴": (.17, .15), "穴t": (.26, .24)}      # where the line stands in the part, and how long the dot is
LOOSE = r" 丶:(-?\d+),(-?\d+),(\d+),(\d+) (一|冖):(-?\d+),(-?\d+),(\d+),(\d+)"
DOT, SIDE = (50, 105), 62                                       # shortest and longest dot, shortest side of the roof


def carriers():
    """{part: (where the line stands that its dot rests on, how long the dot is, how far the dot stands from the middle)}, for the parts whose first stroke is a dot on a level line."""
    out = {}
    for f in sorted(os.listdir(f"{HERE}/han")):
        for row in open(f"{HERE}/han/{f}", encoding="utf8") if f.startswith("parts") else ():
            if m := re.match(r"(\S+) V(\d+) (\d) (\d\d)(?:;.*)", row):
                x, top, line = map(int, m.groups()[1:])
                if 11 < line < 27 and 40 < x < 60 and re.search(rf"; (H{line} |-?\d+,\d+ -?\d+,{line} \d+,{line}\b)", row) and m[1] not in ROOF:
                    out[m[1]] = line / 100, (line - top) / 100, (x - 50) / 100
    return out


def published(chars):
    """The same pictures as hc.forms(), from the published fonts."""
    import skia, qa_script as qa
    out = {}
    for f in map(qa.Face, qa.config("chinese_1")["trusted"]):
        for c in chars:
            if g := f.shape(c)[0][0][0]:
                s = skia.Surface(hc.WIDE, hc.HIGH); d = s.getCanvas(); d.translate(hc.WIDE / 2, hc.HIGH / 2); k = hc.EM / f.upem; d.scale(k, -k); d.translate(-.5 * f.upem, -.38 * f.upem)
                d.drawPath(f.path(g), skia.Paint(AntiAlias=True)); out.setdefault(c, []).append(s.makeImageSnapshot().toarray()[:, :, 3])
    return out


def measure(forms, x, width, line):
    """Height of the dot above the line at this height, for each form in the chart that has such a line."""
    out = []
    for form in forms:
        middle = 100 + (x + width / 2 - 500) / UNIT; near = hc.HIGH / 2 + (line - 500) / UNIT
        strip = (form > 110)[:, max(int(middle - max(6, width * .14 / UNIT)), 0):int(middle + max(6, width * .10 / UNIT)) + 1]
        if strip.shape[1] < 4: continue
        ink = strip.mean(1); rows = [r for r in range(max(0, int(near - 9)), min(hc.HIGH, int(near + 10))) if ink[r] > .93]
        if not rows: continue
        r = min(rows, key=lambda r: abs(r - near))
        while r > 0 and ink[r - 1] > .93: r -= 1
        top = r
        while top > 3 and strip[top - 4:top].any(): top -= 1    # a gap of up to three dots of the picture still belongs to it
        while top < r and not strip[top].any(): top += 1
        out.append((r - top) * UNIT)
    return out


def lowered(row):
    """The character pressed 3% lower under a dot at its top, and the dot 1% higher, so that the dot stands clear at small sizes."""
    dots = [m for m in re.finditer(r" 丶v:(-?\d+),(-?\d+),(\d+),(\d+)", row) if int(m[2]) < 150]
    if not dots:
        return row

    def move(m):
        part, x, y, w, h = m[1], *map(int, m.groups()[1:])
        if part == "丶v" and y < 150:
            top = y - 10; return f" {part}:{x},{top},{w},{round(.97 * (y + h) + 30) - top}"
        return f" {part}:{x},{round(.97 * y + 30)},{w},{round(.97 * h)}"
    return re.sub(r" ([^ :]+):(-?\d+),(-?\d+),(\d+),(\d+)", move, row)


def main(number, only=None):
    path = f"{HERE}/han/layout_{number}.txt"; lines = open(path, encoding="utf8").read().split("\n"); found = r" (宀|亠|穴t?):(-?\d+),(-?\d+),(\d+),(\d+)(?!\d| 丶v)"
    carry = carriers() if number < 6 else {}; standing = r"(?<= )(" + "|".join(map(re.escape, sorted(carry, key=len, reverse=True))) + r"):(-?\d+),(-?\d+),(\d+),(\d+)(?!\d| 丶v)"
    want = {l[0] for l in lines if l and l[0] != "#" and (re.search(found, l) or re.search(LOOSE, l) or carry and re.search(standing, l)) and (not only or l[0] in only)}; forms = published(want) if number < 6 else hc.forms(want); changed = []
    for i, l in enumerate(lines):
        if not l or l[0] not in want: continue

        def better(m):
            part, (x, y, w, h) = m[1], map(int, m.groups()[1:]); at, long = ROOF[part]; line = y + at * h; seen = [v for v in measure(forms.get(l[0], []), x, w, line) if 40 < v < 190]
            dot = min(max((min(seen) if seen else 0) - 10, DOT[0]), DOT[1])
            if not seen and line < 330: dot = max(dot, min(85, line - 75))                      # nothing above it
            side = max(.6 * h, SIDE)
            if dot < long * h + 8 and (part != "宀" or side < .6 * h + 8): return m[0]
            dot = max(dot, long * h); changed.append(l[0])
            if part == "亠": return f" 亠:{x},{round(line - .6 * dot / .56)},{w},{round(dot / .56)}"
            roof = m[0] if part != "宀" else f" 冖:{x},{round(line - .6 * side)},{w},{round(side * 5)}"
            return roof + f" 丶v:{x},{round(line - dot)},{w},{round(dot)}"

        def taller(m):
            part, (x, y, w, h) = m[1], map(int, m.groups()[1:]); at, long, off = carry[part]; line = y + at * h; seen = [v for v in measure(forms.get(l[0], []), x + off * w, w, line) if 40 < v < 190]
            dot = min(max((min(seen) if seen else 0) - 10, 0), DOT[1])
            if dot < long * h + 8: return m[0]
            changed.append(l[0]); return m[0] + f" 丶v:{round(x + off * w)},{round(line - dot)},{w},{round(dot)}"

        def loose(m):
            """A dot written as a part of its own (⿱丶一, ⿱丶冖) that the fit has pulled out to the width of the line below."""
            part, (x, y, w, h) = m[5], map(int, m.groups()[5:]); line = y + (.12 * h if part == "冖" else 0); seen = [v for v in measure(forms.get(l[0], []), x, w, line) if 40 < v < 190]
            dot = min(max((min(seen) if seen else 0) - 10, DOT[0]), DOT[1]); changed.append(l[0])
            return f" 丶v:{x},{round(line - dot)},{w},{round(dot)} {part}:{x},{y},{w},{h}"
        l = l[0] + re.sub(standing, taller, l[1:]) if carry else l
        lines[i] = l[0] + re.sub(LOOSE, lambda m: loose(m) if int(m[3]) > 900 else m[0], re.sub(found, better, l[1:]))
        if number < 6 and l[0] in changed: lines[i] = l[0] + lowered(lines[i][1:])
    open(path + ".new", "w", encoding="utf8").write("\n".join(lines)); os.replace(path + ".new", path)
    print(f"set {number}: {len(want)} characters with a roof, {len(set(changed))} dots made as tall as in the charts or published fonts")
    return "".join(dict.fromkeys(changed))


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else None)
