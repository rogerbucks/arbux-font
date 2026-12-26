"""Arbux Chinese signs: original drawings for the signs that are made of Chinese characters, letters and figures in one square: circled and bracketed characters,
units (km, cal, mol), months, days and hours, radicals, strokes, the signs that describe how a character is made, and the compatibility characters.
A labelled preview until it is reviewed.

Chinese characters come from tools/han (layout_1.txt to layout_3.txt; radicals, strokes and compatibility characters: layout_signs.txt). Letters and figures are
drawn as centre lines in LATIN below. What every sign shows: docs/scripts/chinese_signs.txt.
"""
from fontTools import unicodedata as ud
import han_kit
from square import letter

SCRIPT = dict(tag="hani", name="Chinese signs")
GALLERY = ("East Asia", "Chinese and Japanese", "漢字")
SIZES = (16,)
ABOUT = "Every sign fills a square. The words say what it shows."

# width: strokes. The height of a capital runs from 0 to 100 (the line), y down
LATIN = {k: (float(w), t) for k, w, t in (l.split(" ", 2) for l in """
0 58 29,0 c62,0 62,100 29,100 c-4,100 -4,0 29,0 z
1 34 2,20 26,0 26,100
2 54 3,24 c5,-8 52,-8 50,28 c49,52 14,70 3,100 L 54,100
3 54 4,12 c22,-10 50,0 48,24 c46,44 30,47 18,47 c34,47 54,54 53,74 c51,104 18,108 1,90
4 60 44,100 44,0 2,70 60,70
5 54 48,0 10,0 6,44 c26,32 54,42 53,70 c52,104 18,106 1,90
6 56 48,3 c18,8 3,40 3,68 c3,110 55,110 55,68 c55,32 8,32 3,64
7 52 2,0 52,0 c36,30 22,60 19,100
8 56 28,47 c-1,47 -1,0 28,0 c57,0 57,47 28,47 z; 28,47 c-5,47 -5,100 28,100 c61,100 61,47 28,47 z
9 56 8,97 c38,92 53,60 53,32 c53,-10 1,-10 1,32 c1,68 48,68 53,36
A 68 2,100 34,0 66,100; 13,68 55,68
B 58 4,48 32,48 c60,48 60,0 32,0 L 4,0 4,100 34,100 c66,100 66,48 32,48
C 64 62,16 c44,-8 2,-8 2,50 c2,108 44,108 62,84
D 64 4,0 4,100 26,100 c76,100 76,0 26,0 z
E 50 50,0 4,0 4,100 50,100; 4,48 44,48
F 48 48,0 4,0 4,100; 4,48 42,48
G 68 64,14 c44,-8 2,-8 2,50 c2,106 44,108 66,86 L 66,54 42,54
H 64 4,0 4,100; 60,0 60,100; 4,48 60,48
I 40 20,0 20,100; 2,0 38,0; 2,100 38,100
K 60 4,0 4,100; 56,0 4,62; 22,42 58,100
L 48 4,0 4,100 48,100
M 80 4,100 4,0 40,66 76,0 76,100
P 56 4,100 4,0 30,0 c62,0 62,54 30,54 L 4,54
R 62 4,100 4,0 32,0 c62,0 62,52 32,52 L 4,52; 32,52 60,100
S 56 52,16 c42,-6 4,-6 4,24 c4,56 54,42 54,74 c54,108 8,108 2,84
T 60 2,0 58,0; 30,0 30,100
U 64 4,0 4,62 c4,112 60,112 60,62 L 60,0
V 66 2,0 33,100 64,0
W 92 2,0 24,100 46,20 68,100 90,0
a 52 6,38 c14,24 47,22 47,52 L 47,100; 47,60 c14,58 2,66 2,82 c2,106 38,106 47,82
b 56 4,0 4,100; 4,62 c8,20 54,20 54,65 c54,110 8,110 4,68
c 48 47,42 c34,22 2,24 2,65 c2,106 34,108 47,88
d 56 52,0 52,100; 52,62 c48,20 2,20 2,65 c2,110 48,110 52,68
e 54 3,62 52,62 c52,18 2,20 2,65 c2,108 38,108 50,88
f 36 36,3 c18,-3 14,8 14,24 L 14,100; 2,32 34,32
g 56 52,32 52,98 c52,124 18,124 5,112; 52,62 c48,20 2,20 2,65 c2,110 48,110 52,68
h 54 4,0 4,100; 4,58 c10,24 50,22 50,56 L 50,100
i 12 6,32 6,100; d 6,6
k 50 4,0 4,100; 46,32 4,72; 20,58 50,100
l 14 4,0 4,86 q4,100 16,100
ℓ 42 2,74 c24,62 38,34 38,16 c38,-5 16,-5 16,24 L 16,78 q16,106 40,88
m 82 4,32 4,100; 4,54 c10,24 41,22 41,54 L 41,100; 41,54 c47,24 78,22 78,54 L 78,100
n 54 4,32 4,100; 4,56 c10,24 50,22 50,56 L 50,100
o 56 28,31 c62,31 62,100 28,100 c-6,100 -6,31 28,31 z
p 56 4,32 4,119; 4,62 c8,20 54,20 54,65 c54,110 8,110 4,68
q 56 52,32 52,119; 52,62 c48,20 2,20 2,65 c2,110 48,110 52,68
r 34 4,32 4,100; 4,58 c8,34 22,30 34,34
s 46 43,40 c30,26 4,28 4,46 c4,70 44,58 44,82 c44,106 12,106 2,90
t 38 14,8 14,82 c14,102 26,102 36,97; 2,32 34,32
v 50 2,32 25,100 48,32
x 48 3,32 45,100; 45,32 3,100
y 50 2,32 26,98; 48,32 c34,80 26,120 4,118
z 46 3,32 44,32 3,100 45,100
μ 54 4,32 4,119; 4,80 c4,106 44,106 48,72; 48,32 48,100
Ω 70 4,100 24,100 c-8,72 -4,0 35,0 c74,0 78,72 46,100 L 66,100
∕ 34 32,-8 2,112
. 12 d 6,96
""".strip().split("\n"))}
RING = "o 50,50 45,45"
SQUARE = "5,5 95,5 95,95 5,95 z"
ROUND = "20,5 r95,5 r95,95 r5,95 r5,5 20,5"
THIN = 0.5                                                 # rings and frames are thinner than the character inside, as in most fonts
CHARS = {}
for n in (1, 2, 3, "signs"):
    CHARS.update(han_kit.layout(n))
PARTS, _ = han_kit.load_parts()


def han(c, box):
    """A Chinese character, in the box (left, top, right, bottom)."""
    x0, y0, x1, y1 = box; kx, ky = (x1 - x0) / 100, (y1 - y0) / 100
    return [han_kit.moved(s, (x0 + kx * m[0], y0 + ky * m[1], kx * m[2], ky * m[3])) for k, m in CHARS[c][1] for s in PARTS[k]]


def latin(text, box, up=""):
    """Letters and figures side by side, stretched to the width of the box. The box runs from the top of a capital to the line. up: a small figure raised above the end of the last, low letter."""
    x0, y0, x1, y1 = box; gap = 19; k = (y1 - y0) / 100; full = sum(LATIN[c][0] for c in text) + gap * (len(text) - 1); kx = min(k, (x1 - x0) / full)
    x = x0 + ((x1 - x0) - full * kx) / 2; out = []
    for c in text:
        w, t = LATIN[c]; out += [shift(s, (x, y0, kx, k)) for s in t.split(";")]; x += (w + gap) * kx
    for c in up:
        w, t = LATIN[c]; out += [shift(s, (x - gap * kx - w * k * .36, y0 - 16 * k, k * .36, k * .36)) for s in t.split(";")]
    return out


def shift(s, m):
    s = s.strip(); return han_kit.moved(s, m)


def sides(k):
    """Bracket shapes on both sides."""
    return ["15,4 q2,50 15,96", "85,4 q98,50 85,96"] if k == "(" else ["17,5 8,16 8,84 17,95", "83,5 92,16 92,84 83,95"]


def dashed(*lines):
    """Lines of short dashes, for the signs that say how a character is made."""
    out = []
    for x0, y0, x1, y1 in lines:
        L = max(abs(x1 - x0), abs(y1 - y0)); n = max(1, round((L + 11) / 25)); d = (L - 11 * (n - 1)) / n
        for i in range(n):
            a, b = i * (d + 11) / L, (i * (d + 11) + d) / L; out.append(f"{x0 + (x1 - x0) * a:.1f},{y0 + (y1 - y0) * a:.1f} {x0 + (x1 - x0) * b:.1f},{y0 + (y1 - y0) * b:.1f}")
    return out


def frame(a, b, c, d):
    return [(a, b, c, b), (c, b, c, d), (a, d, c, d), (a, b, a, d)]


F = frame(6, 6, 94, 94)
HOW = {0x2FF0: [*F, (50, 6, 50, 94)], 0x2FF1: [*F, (6, 50, 94, 50)], 0x2FF2: [*F, (35, 6, 35, 94), (65, 6, 65, 94)], 0x2FF3: [*F, (6, 35, 94, 35), (6, 65, 94, 65)], 0x2FF4: [*F, *frame(29, 29, 71, 71)],
       0x2FF5: [*F, (29, 34, 71, 34), (29, 34, 29, 94), (71, 34, 71, 94)], 0x2FF6: [*F, (29, 66, 71, 66), (29, 6, 29, 66), (71, 6, 71, 66)], 0x2FF7: [*F, (34, 29, 94, 29), (34, 71, 94, 71), (34, 29, 34, 71)],
       0x2FF8: [*F, (34, 34, 94, 34), (34, 34, 34, 94)], 0x2FF9: [*F, (6, 34, 66, 34), (66, 34, 66, 94)], 0x2FFA: [*F, (34, 6, 34, 66), (34, 66, 94, 66)], 0x2FFB: [*frame(6, 6, 62, 62), *frame(38, 38, 94, 94)],
       0x2FFC: [*F, (6, 29, 66, 29), (6, 71, 66, 71), (66, 29, 66, 71)], 0x2FFD: [*F, (66, 6, 66, 66), (6, 66, 66, 66)], 0x2FFE: [*F, (50, 14, 50, 86)], 0x2FFF: F, 0x31EF: [*F, (30, 50, 70, 50)]}
ARROWS = {0x2FFE: ["22,38 34,50 22,62", "78,38 66,50 78,62"], 0x2FFF: ["36,30 c70,22 80,56 58,70 c44,78 30,68 28,58", "20,66 28,56 40,62"], 0x31EF: []}
INSIDE = (15, 15, 85, 85)                                  # the room for a character in a ring


def sign(u):
    """(strokes, words) of a sign."""
    c = chr(u); t = ud.normalize("NFKC", c); name = ud.name(c, "").lower(); cap = (6, 13, 94, 86)
    if u in HOW:
        return dashed(*HOW[u]) + ARROWS.get(u, []), "dashed boxes that show how the parts of a character stand: " + name.replace("ideographic description character ", "").replace("ideographic description ", "")
    if u == 0x3190:
        return ["50,6 50,94"], "an upright line, a reading mark"
    if u == 0x3191:
        return ["32,8 32,86 q66,74 86,46"], "an upright that turns up to the right, a reading mark like レ"
    if 0x3192 <= u <= 0x319F:
        return han(t, (24, 4, 76, 56)), f"a small raised {t}, a reading mark"
    if u == 0x327F:
        return ["88,40 c80,-6 14,-6 10,42 L 44,42", "12,60 c20,106 86,106 90,58 L 56,58", *latin("K", (30, 34, 70, 66))], "a ring in two halves around a letter K, the Korean standard mark"
    if u == 0x3250:
        return latin("PTE", cap), "the letters PTE side by side"
    if u in (0x1F250, 0x1F251) or 0x3244 <= u <= 0x3247 or 0x3251 <= u <= 0x325F or 0x3280 <= u <= 0x32BF:
        x = t if u < 0x3244 or u > 0x3247 else "問幼文箏"[u - 0x3244]
        return [RING] + (latin(x, (19, 28, 81, 72)) if x[0].isdigit() else han(x, INSIDE)), f"{x} in a ring"
    if 0x3220 <= u <= 0x3243 or 0x1F240 <= u <= 0x1F248:
        x = t[1]; k = "(" if u < 0x4000 else "["
        return sides(k) + han(x, (18, 6, 82, 94)), f"{x} between {'round' if k == '(' else 'cut-off'} brackets"
    if 0x1F210 <= u <= 0x1F23B:
        return [SQUARE] + han(t, (12, 12, 88, 88)), f"{t} in a square"
    if 0x1F260 <= u <= 0x1F265:
        x = "福祿壽喜囍財"[u - 0x1F260]
        return [RING] + han(x, INSIDE), f"{x} in a ring, a sign of good luck"
    if t[-1] in "月日点點":                                    # months, hours, days
        d = t[:-1]; w = 41 if len(d) == 1 else 48
        return latin(d, (4, 15, w, 87)) + han(t[-1], (w + 4, 7, 98, 98)), f"the figure {d} and {t[-1]} side by side"
    if len(t) == 4 and ord(t[0]) > 0x3000:
        return [s for i, x in enumerate(t) for s in han(x, (3 + 48 * (i % 2), 3 + 48 * (i // 2), 49 + 48 * (i % 2), 49 + 48 * (i // 2)))], f"{t}, two above two"
    if len(t) == 2 and ord(t[0]) > 0x3000:
        return han(t[0], (1, 4, 50, 96)) + han(t[1], (50, 4, 99, 96)), f"{t[0]} and {t[1]} side by side, narrow"
    if 0x3395 <= u <= 0x3398:                                # the litre has a letter of its own in these signs
        t = t.replace("l", "ℓ")
    up = t[-1] if t[-1] in "23" and u != 0x3377 or u in (0x3378, 0x3379) else ""
    return latin(t[:-1] if up else t, cap, up), f"the letters {t[:-1] if up else t} side by side" + (f" and a small raised {up}" if up else "")


WANT = [*HOW, *range(0x3190, 0x31A0), *range(0x3220, 0x3248), *range(0x3250, 0x3260), *range(0x327F, 0x32D0), 0x32FF, *range(0x3358, 0x3400), *range(0x1F210, 0x1F213), *range(0x1F214, 0x1F23C),
        *range(0x1F240, 0x1F249), 0x1F250, 0x1F251, *range(0x1F260, 0x1F266)]
LETTERS, WORDS = {}, {}
han_kit.fill(globals(), "signs")                           # radicals, strokes, compatibility characters
for u in WANT:
    s, w = sign(u); n = 1 if s[0] in (RING, SQUARE) else len(s) if u in HOW else 0; border, inside = "; ".join(s[:n]), "; ".join(s[n:])
    LETTERS[f"uni{u:04X}" if u < 0x10000 else f"u{u:05X}"] = u, lambda P, a=border, b=inside, thin=0.84 if n == 1 or 0x337A < u < 0x3380 or u == 0x32FF else 1.0: (
        (letter(P, [(a, han_kit.clear(P, 5, 95))], THIN) if a else []) + (letter(P, [(b, han_kit.clear(P, 5, 95))], thin, even=True) if b else []), {}); WORDS[u] = w
SAME = dict(line.split() for line in open(f"{han_kit.HERE}/same.txt", encoding="utf8") if line[0] != "#")
for u in WORDS:
    if u < 0x2FE0 or 0x31C0 <= u < 0x31E6 or 0xF900 <= u < 0xFB00:
        c = chr(u); k = "radical" if u < 0x3000 else "stroke" if u < 0x4000 else "compatibility character"; WORDS[u] = (f"{SAME[c]} as a {k}: " if c in SAME else f"a {k}: ") + WORDS[u]
ONE = [chr(u) for u in WANT if u not in HOW]
QA = dict(code="Hani", ocr=None, strokes=True, letters=ONE, wanted=han_kit.sets()["signs"] | set(map(chr, WANT)), ref="㊀", joined=False, marks=[], differs={"㆒㆓㆔㆕㆖㆗㆘㆙㆚㆛㆜㆝㆞㆟": "small and raised, as Unicode describes them; the published font fills the square"},
          trusted=["npm/noto-sans-cjk-jp", "../opentype/ipafont-gothic/ipag.ttf", "vlgothic/VL-Gothic-Regular.ttf"], room=(-260, 1010), words=" ".join(map("".join, zip(*[iter(ONE)] * 3))), pointed=" ".join(map("".join, zip(*[iter(ONE)] * 4))))
