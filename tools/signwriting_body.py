"""SignWriting, filled and turned: the signs for the head, the body and the limbs, and contacts and hinges in a row. Each fill and turn is worked out here, as a line of
drawing in the language of tools/signs.py. In most of them a fill or a turn doesn't turn the sign: it moves one part of it, a ball, a line or an arrow.
"""
import functools, math
from signs import load_once, parts

n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
line = lambda *p: "M " + " L ".join(f"{n(x)} {n(y)}" for x, y in p) + " "
solid = lambda *p: line(*p) + "Z F " + " ".join(f"{n(x)} {n(y)}" for x, y in p) + " "
box = lambda x0, y0, x1, y1: solid((x0, y0), (x1, y0), (x1, y1), (x0, y1))
black = lambda x, y, r=8: f"Q {n(x)} {n(y)} {n(r)} "
ring = lambda x, y, r=6: f"O {n(x)} {n(y)} {n(r)} "


def spin(prims, a, flip=False):
    from signwriting import turned
    return turned(prims, a, flip)


def text(t): return parts(t, load_once("signwriting")[1])


def flap(p, way, side=1):
    """A half ring that lies along a line: p on that line, way its direction in degrees, side +1 for the left of that way."""
    t = math.radians(way); u, v = (math.cos(t), -math.sin(t)), (-side * math.sin(t), -side * math.cos(t)); at = lambda a, b: f"{n(p[0] + u[0] * a + v[0] * b)} {n(p[1] + u[1] * a + v[1] * b)} "
    return f"M {at(-11, 9)}L {at(11, 9)}M {at(-8, 9)}C {at(-8, 23)}{at(8, 23)}{at(8, 9)}"


def cut(p, q, spots):
    """The line from p to q with a gap at each spot (point, half the gap)."""
    d = math.dist(p, q); at = lambda t: (p[0] + (q[0] - p[0]) * t / d, p[1] + (q[1] - p[1]) * t / d); free = [(0, d)]
    for (x, y), g in spots:
        t = ((x - p[0]) * (q[0] - p[0]) + (y - p[1]) * (q[1] - p[1])) / d; off = math.dist(at(t), (x, y))
        if off < g: g = math.sqrt(g * g - off * off); free = [s for a, b in free for s in ((a, min(b, t - g)), (max(a, t + g), b)) if s[1] - s[0] > 3]
    return "".join(line(at(a), at(b)) for a, b in free)


# In a row on an arc: squeezes, flicks and hinges
def arc(a, b, r=30, x=42, y=50):
    k = math.radians(b - a) / 2; f = 4 / 3 * math.tan(k / 4) * r; out = ""
    for a, b in ((a, (a + b) / 2), ((a + b) / 2, b)):
        a, b = math.radians(a), math.radians(b); A, B = (x + r * math.cos(a), y - r * math.sin(a)), (x + r * math.cos(b), y - r * math.sin(b))
        out += ("" if out else line(A)) + "C " + " ".join(n(v) for v in (A[0] - f * math.sin(a), A[1] - f * math.cos(a), B[0] + f * math.sin(b), B[1] + f * math.cos(b), *B)) + " "
    return out


def row(u, F):
    if F == 5: return "W .7 " + line((38, 48), (50, 36), (62, 48)) + line((50, 38), (50, 62))
    many = {2: 3, 3: 4, 4: 5, 6: 2}[F]; first = {2: 45, 3: 62, 4: 80, 6: 45}[F]; step = 45; at = lambda a, r=30: (42 + r * math.cos(math.radians(a)), 50 - r * math.sin(math.radians(a))); out = "W .7 "
    spots = [first - i * step for i in range(many)]; g = {0x1D91A: 0, 0x1D91F: 14, 0x1D923: 16, 0x1D924: 16}[u]; tip = first + 50
    if F != 6:
        x, y = at(tip + 2); t = math.radians(tip + 80); out += line(*((x + 14 * math.cos(t + s), y - 14 * math.sin(t + s)) for s in (2.36,)), (x, y), *((x + 14 * math.cos(t + s), y - 14 * math.sin(t + s)) for s in (-2.36,)))
    out += arc(first + g, tip)
    for a, b in zip(spots, spots[1:]): out += arc(b + g, a - g) if step > 2 * g + 2 else ""
    if u > 0x1D91F and F == 6: out += arc(spots[-1] - 36, spots[-1] - g)
    for a in spots:
        if u == 0x1D91A: out += black(*at(a), 7)
        elif u == 0x1D91F: out += ring(*at(a), 6.5)
        else: out += line(at(a + 15, 28 if u == 0x1D923 else 34), at(a, 39 if u == 0x1D923 else 22), at(a - 15, 28 if u == 0x1D923 else 34))
    return out


# The head
def head(F, R):
    top = 128 if F == 2 else 100                            # where the thicker edge begins
    side = {1: "", 2: arc(top, 260, 40, 45, 50) + arc(top + 4, 250, 39, 47.5, 50), 3: arc(148, 212, 50, 50, 50) + arc(-32, 32, 50, 50, 50), 4: arc(-80, 180 - top, 40, 55, 50) + arc(-70, 176 - top, 39, 52.5, 50)}[R]
    if F == 1: return text("O 50 50 38 " + side)
    if F == 2: return text(arc(130, 270, 38, 50, 50) + arc(270, 410, 38, 50, 50) + side)
    if F == 3: return text("O 50 50 38 ") + spin(text(box(92, 43, 98, 57) + box(2, 43, 8, 57)), 45 * (R - 1))
    a = math.degrees(math.acos(38 / 53.7)); d = {1: 135, 2: 180, 3: 45, 4: 0}[R]; at = lambda a, r: (50 + r * math.cos(math.radians(a)), 50 - r * math.sin(math.radians(a)))
    return text("O 50 50 38 " + line(at(d + a, 38), at(d, 53.7), at(d - a, 38)))


# Shoulders and hips, a bar seen level, slanted or from the end
def slant(prims, up): return [(c, [(x, 50 + (y - 50) * (1 - up * .5 * (x - 50) / 50 * (1 if up > 0 else 1)) - up * 11 * (x - 50) / 50) for x, y in p], e) for c, p, e in prims]


def spine(F, R):
    up = {1: 0, 2: 1, 3: 0, 4: -1}[R]; bar = text(box(15, 48, 85, 52)); s = ["", "W .75 "][R % 2 == 0]
    if F == 3: tilt = spin(bar, 11 * (1 if R < 3 else -1)); return tilt if R % 2 == 0 else [(c, [(x, y - 20) for x, y in p], e) for c, p, e in tilt] + text(box(15, 78, 85, 82))
    one = [("W", [], .75)] * bool(up) + (slant(bar, up) if up else bar)
    if F == 1: return one + text(line((50, 52), (50, 88))) if R == 3 else one
    return one[:1] * bool(up) + [(c, [(x, y + d) for x, y in p], e) for d in (-21, 21) for c, p, e in one if c != "W"] + (text(line((50, 29), (50, 71))) if R == 3 else [])


def steps(F, R):
    """The shoulder line, raised or lowered at its ends."""
    if F == 5: return text([box(50, 36, 64, 40) + box(50, 36, 54, 62), box(36, 36, 50, 40) + box(46, 36, 50, 62), box(42, 48, 58, 52), box(48, 36, 52, 62), "", ""][R - 1]) or slant(text(box(42, 48, 58, 52)), 1 if R == 5 else -1)
    wing = lambda x, y: box(x, y - 2, x + 13, y + 2); post = lambda x: box(x - 2, 38, x + 2, 63)
    low, high = 61, 40; body = box(18, 59, 82, 63); top = box(18, 38, 82, 42)
    t = {1: wing(5, high) + post(18) + body + post(82) + wing(82, high), 2: box(8, 59, 78, 63) + post(78) + wing(78, high), 3: box(8, 38, 78, 42) + post(78) + wing(78, low), 4: wing(5, 74) + box(16, 52, 20, 76) + box(18, 52, 82, 56) + box(80, 32, 84, 56) + wing(82, 34)}[F]
    p = text(t); up, flip = {1: (0, 0), 2: (1, 0), 3: (-1, 0), 4: (0, 1), 5: (-1, 1), 6: (1, 1)}[R]
    if F == 1:
        up, flip = {1: (0, 0), 2: (1, 0), 3: (-1, 1), 4: (0, 1), 5: (1, 1), 6: (-1, 1)}[R]
        if flip: p = [(c, [(x, 100 - y) for x, y in q], e) for c, q, e in p]
        flip = 0
    p = [("W", [], .8)] * bool(up) + (slant(p, up) if up else p); return spin(p, 0, True) if flip else p


ARROWS = {0x1DA6F: "M -8 -3 L 0 -11 L 8 -3 M -3 -7 L -3 11 M 3 -7 L 3 11 ", 0x1DA70: "M -8 -3 L 0 -11 L 8 -3 M 0 -10 L 0 11 ", 0x1DA71: "Q 0 -5 6 M 0 -5 L 0 11 "}
move = lambda prims, dx, dy: [(c, [(x + dx, y + dy) for x, y in p], e) for c, p, e in prims]


def beside(u, F, R):
    """A bar that stays, with arrows at its end that turn."""
    way = {1: "u", 2: "uu", 3: "ud", 4: "uuu", 5: "udu", 6: "u"}[F]; gap = 20 if u == 0x1DA6F else 18 if u == 0x1DA70 else 15; a = 45 * ((R - 1) % 8); t = math.radians(a); one = move(text(ARROWS[u]), 50, 50); up = []
    if F == 3 and (R - 1) % 8 > 3: way = "du"
    for i, w in enumerate(way): up += move(spin(one, 180) if w == "d" else one, (i - (len(way) - 1) / 2) * gap, 0)
    up = spin(up, a); wide = (len(way) - 1) * gap + 16; half = (abs(math.cos(t)) * wide + abs(math.sin(t)) * 22) / 2
    p = [("W", [], .8)] + (up if F == 6 else text(box(6, 48, 48, 52)) + move(up, half + 12, 0)); return spin(p, 0, True) if R > 8 else p


def above(u, F, R):
    """A bar with arrows over it that turn. F3 and F4: the arrows alone."""
    alone = F > 2; two = F % 2 == 0; W = [("W", [], .8)]
    if u == 0x1DA72:
        a = move(text("M -9 -4 L 0 -13 L 9 -4 M -3 -9 L -3 13 M 3 -9 L 3 13 "), 50, 50); d = spin(a, 180)
        p = {1: a, 2: spin(a, 45), 3: d, 4: spin(a, -45)}[R] if not two else {1: move(a, -13, 0) + move(d, 13, 0), 2: spin(a, -135), 3: move(d, -13, 0) + move(a, 13, 0), 4: spin(a, 135)}[R]
        return W + (p if alone else move(p, 0, -12) + text(box(15, 66, 85, 70)))
    a = text("M 27 47 L 27 59 L 39 59 M 31 52 C 42 38 60 38 74 54 M 38 54 C 46 46 57 46 66 59 " if u == 0x1DA73 else "M 27 44 L 27 57 L 39 57 M 34 49 C 44 40 58 41 71 54 ")      # an arc, its arrow at the left
    if two: a = spin(a, 180, True)
    if R % 2: p = a if alone else move(a, 0, -7 if two else -5) + text(box(15, 66, 85, 70)); return W + (spin(p, 0, True) if R == 3 else p)
    p = spin(a, -90, two)
    if not alone: p = move(p, -36 if two else 36, -6) + spin(move(text(box(18, 48, 74, 52)), 8 if two else 0, 4), 11)
    return W + (spin(p, 0, True) if R == 4 else p)


# The body from the front: a line across it, a line along it, a ball on it
ARM = "M 27 82 L 27 50 v 37 41 L 50 41 "; OTHER = "M 73 82 L 73 50 v 63 41 L 50 41 "; BUST = "Q 50 23 13 " + box(46, 36, 54, 40)
FOOT = "L 58 72 L 58 79 C 52 72 46 73 42 77 C 38 81 33 81 28 78 "
HALF = "M 43 12 C 33 13 33 33 43 34 Z F 43 12 38 15 35.5 23 38 31 43 34 M 43 34 L 43 41 L 37 41 h 27 50 L 27 82 M 37 52 L 37 82 "


def height(F, R):
    if F == 1 or R < 3:
        y = [63, 47, 41, 31, 23, 15, 4, -4][R - 1] if F == 1 else [78, 92][R - 1]; d = {4: 22, 5: 23, 6: 22}.get(R, 0) if F == 1 else 0
        if F == 1 and R == 2: ends = [((9, y), (91, y))]; inner = 47
        else: ends = [((9, y), (50 - d, y)), ((50 + d, y), (91, y))] if d else [((82, y), (96, y))] if F == 1 and R == 3 else [((9, y), (91, y))]; inner = 52
        return BUST + ARM + OTHER + line((41, inner), (41, 82)) + line((59, inner), (59, 82)) + "".join(line(*e) for e in ends)
    y = [20, 35, 50, 65, 79, 93][R - 3]; return box(48, 9, 82, 13) + line((50, 13), (36, 35)) + "L 58 72 " + FOOT[8:] + (line((4, y), (18, y)) + line((68, y), (96, y)) if R == 7 else line((9, y), (91, y)))


def width(R):
    if R == 1: return text("W .85 M 50 2 L 50 82 " + HALF) + spin(text(HALF), 0, True)
    if R < 4:
        t = "W .85 M 59 2 L 59 82 M 50 10 C 33 11 33 35 50 36 Z F 50 10 41 13 37 23 41 33 50 36 M 50 36 L 50 41 L 37 41 h 27 50 L 27 82 M 40 52 L 40 82 M 73 82 L 73 50 C 73 46 72 44 69 42"; return spin(text(t), 0, R == 3)
    x = [73, 86, 97][(R - 4) // 2]; t = "W .85 " + BUST + ARM + line((41, 52), (41, 82)) + line((59, 52), (59, 82)) + (line((73, 2), (73, 82)) + "M 50 41 L 73 41 " if x == 73 else OTHER + line((x, 2), (x, 82)))
    return spin(text(t), 0, R % 2 == 1)


def depth(R):
    top = lambda y: "Q 50 47 17 O 23 50 12 9 O 77 50 12 9 " + box(49, 23, 51, 32) + line((5, y), (95, y))
    if R < 5: return top([23, 13, 3, -7][R - 1])
    if R > 5: return "Q 50 47 17 O 23 50 12 9 O 77 50 12 9 " + box(49, 23, 51, 32) + line((5, [69, 79, 89][R - 6]), (95, [69, 79, 89][R - 6]))
    return "W .75 " + line((2, 50), (98, 50)) + box(49, 20, 51, 27) + "M 35 41 C 36 25 64 25 65 41 Z F 35 41 40 31 50 28 60 31 65 41 M 35 59 C 36 75 64 75 65 59 Z F 35 59 40 69 50 72 60 69 65 59 M 28 42 C 20 36 8 40 7 50 C 8 60 20 64 28 58 M 72 42 C 80 36 92 40 93 50 C 92 60 80 64 72 58 "


def torso(F, R):
    y = [42, 51, 60, 70, 87][F - 1]; k = (R - 1) % 8 + 1; x = {1: 50, 2: 38, 3: 27, 4: 38}.get(k if k < 6 else {6: 4, 7: 3, 8: 2}[k], 50); left = k < 5
    if F == 1 and k in (2, 4, 6, 8): x = 27
    if F == 5 and x == 38: x = 36
    gone = x == 27 and k in (3, 7); s = [((x, y), 12.5)] if not gone else []
    arm = ("M 34 39 L 50 39 " if F < 3 else "M 27 " + n(y - 14) + " L 27 48 v 37 39 L 50 39 ") if gone else "M 27 92 L 27 58 " if F == 1 and x == 27 else "M 27 92 L 27 48 v 37 39 L 50 39 "
    if F == 1 and x == 27: arm += "M 40 39 L 50 39 "
    if F == 1 and x == 50: arm = "M 27 92 L 27 48 v 37 39 L 38 39 "
    t = "W .8 Q 50 17 13 " + box(47, 29, 53, 32 if F == 1 and x == 50 else 36) + arm + cut((38, 52), (38, 79), s) + ""; other = "M 73 92 L 73 48 v 63 39 L " + ("62" if F == 1 and x == 50 else "50") + " 39 " + (cut((62, 52), (62, 79), s))
    base = cut((33.5, 87), (66.5, 87), [((x, y), 12)] if not gone else []); base = "".join(box(float(a), 86, float(b), 88) for a, b in [(q.split()[0], q.split()[3]) for q in base.split("M ")[1:]])
    ball = flap((27 + 6, y), 90, 1) if gone else ring(x, y) if k in (1, 2, 8) else black(x, y)
    return spin(text(t + other + base + ball), 0, k > 5)


def limb(F, R):
    """An arm, a leg, a finger or a thumb with a ball at one place on it: open in front, black behind, a half ring at either side."""
    k = (R - 1) % 4; leg = R > 8 and F < 5; t = "W .8 "; mirror = (R - 1) % 8 > 3
    if F < 5:
        if leg: pts = [(50, 16), (36, 37), (58, 73)]; p, way = [((43, 26.5) if k % 2 == 0 else (39, 32.5), 236), ((36, 37) if k < 3 else (43, 38), 270), ((47, 55), 301), ((58, 76) if k != 1 else (28, 70), 290)][F - 1]; t += box(48, 10, 82, 13)
        elif F == 2: pts = [(28, 17), (28, 66), (64, 34)]; p, way = (28, 66), 270; t += box(28, 11, 80, 15)
        else: pts = [(28, 17), (28, 58), (64, 92)]; p, way = [((28, 36), 270), 0, ((44, 73), 317), ((58, 86.5), 317)][F - 1]; t += box(28, 11, 80, 15)
        s = [(p, 9)] if k == 0 else []
        t += "".join(cut(a, b, s) for a, b in zip(pts, pts[1:])) if s else line(*pts)
        if leg: t += ("M 53 78 " if F == 4 and k == 0 else "M 58 73 L 58 80 ") + "C 52 73 46 74 42 78 C 38 82 33 82 28 79 "
        if F == 2 and k % 2 and not leg: t += flap((28, 60), 90, 1) if k == 1 else flap((28, 70), 0, -1); return spin(text(t), 0, mirror)
    elif F == 5:
        pts = [(34, 54), (34, 10)]; p, way = ((34, 14) if R < 9 else (34, 36)), 270; s = [(p, 9)] if k == 0 else []
        if R < 9 and k == 0: pts[1] = p
        t += cut(*pts, s) + "M 34 54 L 70 54 L 70 90 L 34 90 Z "
    else:
        y = 52 if R < 9 else 82; p, way = (50, y), 270; w = 15
        if k % 2: t += f"M 35 34 L 50 18 L 65 34 L 65 86 L 35 86 Z "; p = (35 if k == 1 else 65, min(y, 72))
        elif R < 9: t += f"M 32 36 L 50 18 L 68 36 M 33 72 L 33 86 L 67 86 L 67 72 "
        else: t += f"M 35 66 L 35 34 L 50 18 L 65 34 L 65 66 "
        t += (ring(*p, 9) if R < 9 else ring(*p, 9)) if k == 0 else black(*p, 11) if k == 2 else flap(p, 270, -1 if k == 1 else 1)
        return spin(text(t), 0, mirror)
    t += ring(*p) if k == 0 else black(*p) if k == 2 else flap(p, way, -1 if k == 1 else 1)
    return spin(text(t), 0, mirror)


BENT = {1: None, 2: (90, 68), 3: (90, 45), 4: (135, 90), 5: (90, 0), 6: (112, 0), 7: (90, -45), 8: (45, -90)}


def elbow(R):
    """Two limbs that cross or meet at every angle."""
    if R in (1, 9): e = 72 if R == 1 else 62; return text(line((26, 26), (e + 2, e + 2)) + line((74, 26), (100 - e - 2, e + 2)))
    a, b = BENT[(R - 1) % 8 + 1]; f = lambda d, l: (50 + l * math.cos(math.radians(d)), 50 - l * math.sin(math.radians(d))); p = [f(a, 58), (50, 50), f(b, 36 if R % 8 in (2, 3) else 54)]
    x, y = ((min(q[i] for q in p) + max(q[i] for q in p)) / 2 for i in (0, 1)); return spin(text(line(*((u + 50 - x, v + 50 - y) for u, v in p))), 0, R > 8)


LEAN = (0, 10, 22.5, 45, 57, 68, 90, 100)
SPEED = {2: "M 62 36 L 41 48 L 61 48 ", 3: "M 37 50 v 50 38 h 63 50 ", 4: "M 38 50 C 38 38 46 38 50 44 C 54 50 62 50 62 38 "}


def stop(u, F, R):
    """A comma or a full stop, in every direction. With a fill it carries the mark for fast, relaxed or tense, which stays upright."""
    a = (R - 1) % 4; mark = spin(text(SPEED[F]), 0, R > 4 and F != 3); W = [("W", [], .85)]
    if a == 2: return W + move(mark, 0, -36) + text(line((43, 28), (43, 98)) + line((57, 28), (57, 98)) if u == 0x1DA87 else box(46, 28, 54, 98))
    if a == 0: return W + move(mark, 0, -1) + text(line((3, 43), (28, 43)) + line((72, 43), (97, 43)) + line((3, 59), (97, 59)) if u == 0x1DA87 else box(3, 46, 27, 59) + box(73, 46, 97, 59) + line((27, 60), (73, 60)))
    return W + move(mark, 0, 5) + spin(text("".join(line((x, y), (z, y)) for y in (43, 57) for x, z in ((2, 28), (72, 98))) if u == 0x1DA87 else box(2, 46, 27, 54) + box(73, 46, 98, 54)), 45 if a == 1 else -45)


def snake(R):
    """A long arrow on the floor that turns back at both ends."""
    k = (R - 1) % 8; a = {1: "M 88 36 L 32 36 C 10 36 10 64 32 64 L 34 64 F 47 64 33 78 33 50", 2: "M 32 32 C 10 32 10 62 30 62 L 74 62 F 90 62 76 76 76 48", 3: "M 84 36 L 32 36 C 10 36 10 64 32 64 L 72 64 F 88 64 74 78 74 50"}[k % 4]
    if k == 5: return spin(text("M 66 64 C 92 64 92 36 68 36 L 32 36 C 10 36 10 64 32 64 L 34 64 F 47 64 33 78 33 50"), 0, R > 8)
    if k == 7: return spin(text("M 66 64 C 92 64 92 36 68 36 L 30 36 C 18 36 14 44 14 52 F 14 66 0 50 28 50"), 0, R > 8)
    return spin(text(a), 180 * (k > 3), R > 8)


def bars(u, F, R):
    """A long arrow that lies on its side, with small ones that curl round it: bows for 1D981 to 1D983, canes for 1D984 to 1D986."""
    kinds = {0: (1,), 1: (1, 1), 2: (1, 2)}[(u - 0x1D981) % 3]; one = {}
    if u < 0x1D984:
        one[1] = text("M 59 36 L 50 36 C 32 36 32 64 50 64 L 55 64 F 68 64 55 74 55 54"); one[2] = [(c, [(x, 100 - y) for x, y in p], e) for c, p, e in one[1]]
        if F > 3: one = {k: spin(p, 0, True) for k, p in one.items()}
    else:
        one[1] = text("M 57 40 L 57 34 C 57 21 43 21 43 34 L 43 68 F 43 82 33 69 53 69"); one[2] = text("M 43 78 L 43 34 C 43 21 57 21 57 34 L 57 35 F 57 47 47 34 67 34 F 41 58 45 58 49 78 37 78")
        if F > 3: one = {k: [(c, [(x, 100 - y) for x, y in p], e) for c, p, e in one[3 - k]] for k in (1, 2)}
    out = text("W .9 M 16 50 L 100 50 F 0 50 17 38 17 62")
    for i, k in enumerate(kinds): out += move(one[k], 10 if len(kinds) == 1 else (-9, 28)[i], 0)
    return spin(out, 180 if R in (7, 15) else 0, R > 8)


def rings(u, F, R, base):
    """Circles of dots or dashes: the arrow on them moves round, the circle stays."""
    if u < 0x1D9F3:
        p = base if F == 1 else [q for i, q in enumerate(base) if q[0] != "D" or q[1][0][1] < 50]; k = (R - 1) % 4; return spin(p, 90 * k * (1 if R < 5 else -1), R > 4)
    if F == 2:
        from signwriting import flat, subs
        base = [q for s in subs(base) if sum(x for x, _ in flat(s)) / len(flat(s)) > 50.5 for q in s]
    a, f = {1: (0, 0), 2: (180, 1), 3: (0, 1), 4: (180, 0), 5: (-90, 0), 6: (90, 1), 7: (-90, 1), 8: (90, 0)}[R]; return [("W", [], .8)] * (F == 2) + spin(base, a, f)


def wrist(F, R, base):
    """The wrist, half black, stays; the arrow round it goes to its other sides. F2, the left hand, is F1 in a mirror."""
    if F == 2:
        big = []
        for q in base:                                      # an open head needs room inside
            if q[0] == "F":
                (x, y), far = q[1][0], [big[-1][1][0]] if big and big[-1][0] == "F" else []; dx, dy = (x - far[0][0], y - far[0][1]) if far else (0, 0)
                m = [(q[1][1][k] + q[1][2][k]) / 2 for k in (0, 1)]; q = ("F", [(m[0] + (a - m[0]) * 1.7 + dx * .6, m[1] + (b - m[1]) * 1.7 + dy * .6) for a, b in q[1]], None)
            big.append(q)
        return spin(wrist(1, {5: 6, 6: 5}.get(R, R), big), 0, True)
    hand = [q for q in base if q[0] in "OQ"]; way = [q for q in base if q[0] not in "OQ"]
    if R < 3: return spin(base, 0, True) if R == 2 else base
    if R == 3: return hand + move(spin(way, 180, True), 0, 2)
    if R == 4: return spin(hand, 180) + move(spin(way, 180), 0, 2)
    return spin(hand, -90) + (spin(way, -90) if R == 6 else spin(way, -90, True))


@functools.lru_cache(None)
def body(u, F, R):
    """The drawing of a sign of this module, or None if it has no rule here."""
    base = text(load_once("signwriting")[0][u][0]); W = lambda t: text(t) if isinstance(t, str) else t
    if R > 1 and u in (0x1D914, 0x1D915, 0x1D91A, 0x1D91F, 0x1D920, 0x1D923, 0x1D924): return None      # simply turned
    if u == 0x1D914 and F == 2: return W("M 33 52 L 67 52 M 33 64 L 67 64 M 40 52 v 50 41 h 60 52")
    if u == 0x1D915 and F == 2: return W("W .8 M 32 45 L 68 45 M 32 55 L 68 55 M 39 45 C 39 31 61 31 61 45 M 39 55 C 39 69 61 69 61 55")
    if u in (0x1D91A, 0x1D91F, 0x1D923, 0x1D924) and F > 1: return W(row(u, F))
    if u == 0x1D920 and F == 2: return W("W .7 Q 18 56 7 O 34 44 6 Q 50 56 7 O 66 44 6 Q 82 56 7")
    if u in range(0x1D9F1, 0x1D9F5): return rings(u, F, R, base)
    if u == 0x1D9D9 and R % 4 != 1: return snake(R)
    if u == 0x1D9FF and F < 5: return head(F, R)
    if u == 0x1DA6D: return spine(F, R)
    if u == 0x1DA6E: return steps(F, R)
    if u in ARROWS: return beside(u, F, R)
    if u in range(0x1DA72, 0x1DA75): return above(u, F, R)
    if u == 0x1DA76: return elbow(R)
    if u in range(0x1DA77, 0x1DA7E) and R > 1: return spin([("W", [], 2.4)] * (F == 2) + base, LEAN[(R - 1) % 8] * (1 if R < 9 else -1))
    if u == 0x1DA7E and F > 1: return W({2: "M 43 38 L 58 38 L 58 63", 3: "M 42 53 L 42 46 v 50 37 h 58 46 L 58 67", 4: "O 50 50 8 12", 5: "M 45 44 L 49 44 h 56 50 v 49 56 L 45 56", 6: "M 36 37 L 52 37 h 62 47 L 62 65"}[F]) if R == 1 else None
    if u in (0x1DA7F, 0x1DA80) and F > 1 and R == 1:
        i = next(i for i, q in enumerate(base) if q[0] == "M" and q[1] == [(43.5, 12 if u == 0x1DA7F else 8)]); a = 12 if u == 0x1DA7F else 8; lo, hi = {2: (.52, 1), 3: (.24, .7), 4: (0, .45)}[F]; y = lambda t: a + (50 - a) * t
        return base[:i] + text(line((43.5, a), (43.5, 50)) + line((56.5, a), (56.5, 50)) + box(43.5, y(lo), 56.5, y(hi)))
    if u == 0x1DA81: return W(height(F, R))
    if u == 0x1DA82: return width(R)
    if u == 0x1DA83: return W(depth(R))
    if u == 0x1DA85: return torso(F, R)
    if u == 0x1DA86: return limb(F, R)
    if u in (0x1DA87, 0x1DA88) and F > 1: return stop(u, F, R)
    return None
