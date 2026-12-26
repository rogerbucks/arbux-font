"""SignWriting, filled and turned: works out the second to sixth fill of a sign from its first one.

Unicode writes a hand or an arrow as one code, then a fill (F2 to F6), then a turn (R2 to R16). For a hand the fill says which side is seen:
F1 the palm, light; F2 the edge, half dark; F3 the back, dark; F4 to F6 the same with the hand level, so that the fingers stand off a little.
For an arrow it says which hand moves: F1 the right, a black head; F2 the left, an open head; F3 both, a bare tip; F4 no head.
Fills that follow no rule are drawn in tools/signs/fills-signwriting.txt.
"""
import math, os, re
from signs import HERE, NUM, load_once, parts

SCRIPT = "signwriting"; OWN_BALLS = {0x1D80C}; GAP = 7                              # how far fingers stand off in a level hand
HANDS = range(0x1D800, 0x1D905)
FLAT = {0x1D84D, 0x1D84F, 0x1D851, 0x1D85C, 0x1D85E, 0x1D8F6, 0x1D904}      # a hand seen from its tips: one fill


def codes(text): return {u for t in text.split() for a, _, b in [t.partition("-")] for u in range(int(a, 16) + 0x1D000, int(b or a, 16) + 0x1D001)}


MIRROR = {2: codes("845 8CA 8CD-8D0 8D5"), 3: codes("800 806-80B 80D-80F 811-818 81A-827 82D-830 833-834 844-845 84C 84E 850 852 858 85D 85F 861 863-865 87F 88E-890 892-894 897-89A 89C 8A0-8A1 8A4-8A5 8A9-8AB 8AE-8B1 8B4-8BF 8C4 8C9-8D0 8D5 8DC 8DE-8E5 8F5 8F7-8F9 8FB 8FD-900 902")}

STAY = {0x1D8BC: 1, 0x1D8CF: 1, 0x1D8D0: 4}                             # the open side of these hands stays at the left, only the fingers change sides: so many pieces stay


def subs(prims):
    """The drawing in pieces: every stroke, ring, dot or solid shape by itself."""
    out = []
    for q in prims:
        if q[0] in "LCZ" and out and out[-1][0][0] == "M": out[-1].append(q)
        elif q[0] != "W": out.append([q])
    return out


def flat(s, n=8):
    """A piece as points along its line."""
    c, pts, e = s[0]
    if c == "O": return [(pts[0][0] + e[0] * math.cos(i * math.pi / 16), pts[0][1] + e[1] * math.sin(i * math.pi / 16)) for i in range(32)]
    if c != "M": return list(pts)
    out = [pts[0]]
    for c, p, _ in s[1:]:
        if c == "L": out.append(p[0])
        elif c == "C":
            a = out[-1]; out += [tuple((1 - t) ** 3 * a[k] + 3 * t * (1 - t) ** 2 * p[0][k] + 3 * t * t * (1 - t) * p[1][k] + t ** 3 * p[2][k] for k in (0, 1)) for t in ((i + 1) / n for i in range(n))]
    return out


def inside(p, poly, slack=0):
    """Is a point in a shape, or as near to it as slack?"""
    x, y = p; odd = False
    for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]):
        if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a: odd = not odd
    return odd or slack and near(p, poly) <= slack


def near(p, poly):
    """How far a point is from the edge of a shape."""
    best = 99
    for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]):
        l = (c - a) ** 2 + (d - b) ** 2; t = max(0, min(1, ((p[0] - a) * (c - a) + (p[1] - b) * (d - b)) / l)) if l else 0
        best = min(best, math.hypot(p[0] - a - t * (c - a), p[1] - b - t * (d - b)))
    return best


def right_of(poly, x):
    """The part of a shape to the right of x."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        if p[0] >= x: out.append(p)
        if (p[0] >= x) != (q[0] >= x): t = (x - p[0]) / (q[0] - p[0]); out.append((x, p[1] + t * (q[1] - p[1])))
    return out


def moved(s, dx, dy): return [(c, [(x + dx, y + dy) for x, y in p], e) for c, p, e in s]
def mirrored(s): return turned(s, 0, True)


def white(line, w):
    """A stroke seen on a dark ground: taken away from it."""
    out = []
    for (a, b), (c, d) in zip(line, line[1:]):
        l = math.hypot(c - a, d - b)
        if l > .5: x, y = (d - b) / l * w / 2, (a - c) / l * w / 2; out.append([("F", [(a + x, b + y), (c + x, d + y), (c - x, d - y), (a - x, b - y)], True)])
    return out


def hand(u, F, prims):
    """The hand seen from another side."""
    side = {1: 1, 2: 2, 3: 3, 4: 1, 5: 2, 6: 3}[F]; ss = subs(prims)
    flip = u in MIRROR.get(side, ()); fast = STAY.get(u, 0)
    if flip: ss = ss[:fast] + [mirrored(s) for s in ss[fast:]]
    palm, rest = ss[0], ss[1:]; edge = flat(palm)
    if len(edge) > 30 and palm[-1][0] == "C": edge = edge[6:]      # a curled hand: without its tail
    if palm[-1][0] != "Z" and palm[0][0] == "M": edge.append((edge[0][0], edge[-1][1]))      # folded fingers cover a corner of the palm
    x0, x1 = min(p[0] for p in edge), max(p[0] for p in edge); y0, y1 = min(p[1] for p in edge), max(p[1] for p in edge); mid = (x0 + x1) / 2
    inner = [s for s in rest if all(inside(p, edge, 1.5) for p in flat(s))]; outer = [s for s in rest if s not in inner]
    balls = [s for s in outer if s[0][0] == "Q" and len(s[0][1]) == 17 and s[0][1][0][0] - s[0][1][8][0] < 14 and x0 - 2 < (s[0][1][0][0] + s[0][1][8][0]) / 2 < x1 + 12]
    if side == 2 and balls and u not in OWN_BALLS:          # a bent finger, a ball from the front, is a slanting line from the edge
        stalks = [s for s in outer if s not in balls and any(math.dist(p, mean(b[0][1][0], b[0][1][8])) < 9 for b in balls for p in flat(s))]; outer = [s for s in outer if s not in balls and s not in stalks]
        for i in range(len(balls)): t = math.radians((22 if any(p[1] < y0 - 6 for s in outer for p in flat(s)) else 42) - 20 * i * (len(balls) > 1)); y = y0 + 7 * (palm[0][0] == "O"); outer.append([("M", [(x1, y)], None), ("L", [(x1 - 40 * math.cos(t), y - 40 * math.sin(t))], None)])
    if F > 3:                                               # what touches the palm stands off, with everything that hangs on it
        groups = []
        for s in outer:
            pts = flat(s); hit = [g for g in groups if any(min(math.dist(p, q) for q in pts) < 2.5 or near(p, pts) < 2 for t in g for p in flat(t)) or any(near(p, flat(t)) < 2 for t in g for p in pts)]
            groups = [g for g in groups if g not in hit] + [[s, *(t for g in hit for t in g)]]
        outer = []; above = touching = False
        for g in groups:
            pts = [p for s in g for p in flat(s)]; at = [p for p in pts if near(p, edge) < 2.5 or inside(p, edge)]
            cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts); dx = dy = 0
            if at:
                touching = True
                ax, ay = sum(p[0] for p in at) / len(at), sum(p[1] for p in at) / len(at); l = math.hypot(cx - ax, cy - ay) or 1; dx, dy = (cx - ax) / l * GAP, (cy - ay) / l * GAP
            above |= cy < y0; outer += [moved(s, dx, dy) for s in g]
    half = lambda: (lambda e: [mean(e[0], e[1]), e[1], e[2], mean(e[2], e[3])])(edge[1::-1] + edge[:1:-1] if flip and not fast else edge) if len({*edge}) == 4 else right_of(edge, mid)      # a box is halved along its own middle, tilted or not
    solid = edge if side == 3 else half() if side == 2 else None; done = []; out = [("W", [], e) for c, _, e in prims if c == "W"]
    if solid: out.append(("F", solid, None))
    for s in inner:
        c, pts, e = s[0]; line = flat(s)
        if side == 2 and c == "D":                          # the thumb lies on the palm: from the edge it is seen on the light side
            x, y = x0 - (F > 3) * GAP, pts[0][1]; out += [("M", [(x, y)], None), ("L", [(x - 14, y - 13 * (len(outer) > 2))], None)]; continue
        if side == 2 and not flip and (c in "DFB" or s[-1][0] == "Z"): m = 2 * mid; s = [(k, [(m - x, y) for x, y in p], v) for k, p, v in s]; out += s; continue      # a thumb laid on the palm: on its light half
        dark = [p for p in line if solid and inside(p, solid, .1)]
        if not dark or side == 1: out += s
        elif c == "D": x, y = pts[0]; out.append(("Q", circle(x, y, 5), True))
        elif c == "F" or s[-1][0] == "Z":
            a, b = [min(p[k] for p in line) for k in (0, 1)], [max(p[k] for p in line) for k in (0, 1)]
            if (a, b) not in done: done.append((a, b)); out.append(("F", [(a[0] - 2, a[1] - 2), (b[0] + 2, a[1] - 2), (b[0] + 2, b[1] + 2), (a[0] - 2, b[1] + 2)], True))
        else: out += [q for t in white(line, 4.5) for q in t]
    if F > 3 and (not touching or len({*edge}) == 5 and not above): out = parted(out, palm, edge, solid, y0 + (y1 - y0) * .55)      # no finger to stand off: the palm itself is parted
    else: out += palm
    return out + [q for s in outer for q in s]


def mean(p, q): return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def parted(out, palm, edge, solid, y):
    """The palm with a gap across it at y."""
    c, pts, e = palm[0]; res = []
    for top in (True, False):
        lim = y - 3.5 if top else y + 3.5; cut = lambda poly: right_of([(-q if top else q, p) for p, q in poly], -lim if top else lim); back = lambda poly: [(b, -a if top else a) for a, b in poly]
        if solid: res.append(("F", back(cut(solid)), None))
        if c == "O":                                        # an arc of the ring
            (x, m), r = pts[0], e[0]; t = math.asin((lim - m) / r); a, b = (math.pi - t, 2 * math.pi + t) if top else (t, math.pi - t); n = 3; k = 4 / 3 * math.tan((b - a) / n / 4) * r
            at = lambda t: (x + r * math.cos(t), m + r * math.sin(t)); res.append(("M", [at(a)], None))
            for i in range(n):
                t0, t1 = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; p, q = at(t0), at(t1); res.append(("C", [(p[0] - k * math.sin(t0), p[1] + k * math.cos(t0)), (q[0] + k * math.sin(t1), q[1] - k * math.cos(t1)), q], None))
            continue
        line = back(cut(edge)); on = [i for i, p in enumerate(line) if abs(p[1] - lim) < .01]
        i = next(i for i in range(len(line)) if abs(line[i][1] - lim) < .01 and abs(line[i - 1][1] - lim) < .01); line = line[i:] + line[:i]; res += [("M", [line[0]], None), *(("L", [p], None) for p in line[1:])]
    return [q for q in out if not (q[0] == "F" and q[2] is None and q[1] == solid)][:1 * (out[:1] != [] and out[0][0] == "W")] + res + [q for q in out if q[0] != "W" and not (q[0] == "F" and q[1] == solid)]


def circle(x, y, r):
    k = 1 / math.cos(math.pi / 8); return [(x + r * (k if i % 2 else 1) * math.cos(i * math.pi / 8), y + r * (k if i % 2 else 1) * math.sin(i * math.pi / 8)) for i in range(17)]


def arrow(F, prims):
    """Heads that are open, bare or left out."""
    out = []; seen = 0
    for c, p, e in prims:
        if c != "F" or len(p) != 3 or e: out.append((c, p, e)); continue
        seen += 1; tip, a, b = p
        if F == 2: g = [sum(q[k] for q in p) / 3 for k in (0, 1)]; t = [(g[0] + (x - g[0]) * .8, g[1] + (y - g[1]) * .8) for x, y in p]; out += [("M", [t[0]], None), ("L", [t[1]], None), ("L", [t[2]], None), ("Z", [], None)]
        elif F == 3: g = [sum(q[k] for q in p) / 3 for k in (0, 1)]; t = [(g[0] + (x - g[0]) * .9, g[1] + (y - g[1]) * .9) for x, y in p]; out += [("M", [t[1]], None), ("L", [t[0]], None), ("L", [t[2]], None)]
    return out if seen else None


def own():
    """{(code, fill, turn): drawing} from tools/signs/fills-signwriting.txt: CODE FILL TURN / drawing."""
    out = {}; pieces = load_once(SCRIPT)[1]
    for n, line in enumerate(open(f"{HERE}/fills-signwriting.txt", encoding="utf8"), 1):
        line = line.strip()
        if line.startswith(":"): k, t = line[1:].split("=", 1); pieces[k.strip()] = t.strip()
        elif line and not line.startswith("#"):
            k, t = line.split(" / ")[:2]; c, f, r = k.split(); assert (int(c, 16), int(f), int(r)) not in out, f"line {n}: drawn twice"; out[int(c, 16), int(f), int(r)] = parts(t, pieces)
    return out


# Arrows and contacts whose fills and turns follow rules of their own
CONTACT = {0x1D905: 34, 0x1D908: 34, 0x1D90B: 38, 0x1D90E: 38, 0x1D911: 38}      # one touch, grasp, strike, brush or rub: twice in the next code, between two things in the one after. How far apart
DOTS = {0x1D918: (0x1D916, 24), 0x1D919: (0x1D917, 18), 0x1D91D: (0x1D91B, 25), 0x1D91E: (0x1D91C, 18)}
CEILING, FLOOR = codes("9B7-9C5"), codes("9C6-9D4"); ACROSS = codes("9A6-9B3"); CURVES = {0x1D9D5: 18, 0x1D9D6: 26, 0x1D9D7: 34, 0x1D9D8: 40}
ROWS = {0x1D921: "2,2 2,1 3,1 4,1", 0x1D922: "2,2 2,1 3,1 4,1", 0x1D925: "2,1 3,1 4,1", 0x1D926: "2,1 3,1 4,1", 0x1D927: "2,1 3,1 4,1"}      # up and down again and again: how often, and how wide apart
HALF = (0, 1, .7, .7, .5, .5)                               # a breath: large, small, smaller


PAIRS = {0x1D9C5: (4, 33, 66, 0), 0x1D9D4: (5, 22, 58, 24)}      # two arrows that go opposite ways: how many pieces the first one has, where the two stems stand, and room to add


def turned(prims, a, flip=False):
    """Mirrored if flip, then turned a degrees anticlockwise, around the middle of the box."""
    t = math.radians(-a); s = -1 if flip else 1; f = lambda p: (50 + s * (p[0] - 50) * math.cos(t) - (p[1] - 50) * math.sin(t), 50 + s * (p[0] - 50) * math.sin(t) + (p[1] - 50) * math.cos(t))
    way = lambda c, p: p if not flip or c not in "FQ" else p[:1] + p[:0:-1] if c == "F" else p[::-1]      # a solid shape keeps running the same way round
    return [(c, way(c, [f(p) for p in pts]), (e[0], e[1], s * e[2] + t) if c == "O" else e) for c, pts, e in prims]


def scaled(prims, k, x=50, y=50): return [(c, [(x + (a - x) * k, y + (b - y) * k) for a, b in p], (e[0] * k, e[1] * k, e[2]) if c == "O" else e) for c, p, e in prims]
def shift(prims, dx, dy=0): return [q for s in subs(prims) for q in moved(s, dx, dy)]
def head(s): return s[0][0] == "F" and len(s[0][1]) == 3 and not s[0][2]
def upright(s): p = flat(s); return s[0][0] == "M" and max(x for x, _ in p) - min(x for x, _ in p) < 1
def level(s): p = flat(s); return s[0][0] == "M" and max(y for _, y in p) - min(y for _, y in p) < 1
def join(ss, share=None): return ([("W", [], share)] if share else []) + [q for s in ss for q in s]


def turns():
    """{code: (the turns of each fill, drawn again?)} from tools/signs/turns-signwriting.txt."""
    out = {}
    for line in open(f"{HERE}/turns-signwriting.txt"):
        if line[0] != "#":
            r, m, how = line.strip().split(" / "); a, b = (int(x, 16) for x in r.split("-")); m = [int(x, 16) for x in m.split()]
            for u in range(a, b + 1): out[u] = ([{R for R in range(1, 17) if v >> (16 - R) & 1} for v in m], how == "own")
    return out


def bend(prims):
    """Small curved arrows across a long one: the other way of turning, their arcs hang down instead of standing up."""
    ss = subs(prims); long = [s for s in ss if upright(s) or head(s) and abs(s[0][1][0][0] - 50) < 1]; rest = [s for s in ss if s not in long]; heads = [s for s in rest if head(s)]; arcs = [s for s in rest if not head(s)]
    mid = lambda s: sum(y for _, y in flat(s)) / len(flat(s)); rows = [[h] for h in heads]
    for s in arcs: min(rows, key=lambda r: abs(mid(r[0]) - 7 - mid(s))).append(s)
    out = list(long)
    for r in rows:
        tops = [min(y for _, y in flat(s)) for s in r[1:]]; m = sum(tops) / len(tops)
        out += [[(c, [(x, 2 * m - y) for x, y in p], e) for c, p, e in s] for s in r]
    return join(out)


def shape(u, F, prims):
    """The drawing for a fill, still with black heads, and which head it takes: 1 black, 2 open, 3 bare, 0 none."""
    share = next((e for c, _, e in prims if c == "W"), None); ss = subs(prims); g = (F - 1) % 3 + 1; keep = lambda f, k=None: join([s for s in ss if f(s)], k or share)
    if u in ROWS and F > 1:
        n, k = map(int, ROWS[u].split()[F - 2].split(",")); w = max(p[0] for p in prims[-1][1]) - min(flat(ss[0]), key=lambda p: p[0])[0]; w *= 1 if k == 1 else 1.4
        return join([[(c, [(50 + (x - 50) + (i - (n - 1) / 2) * w, y) for x, y in p], e) for c, p, e in s] for s in ss for i in range(n)], share), 1
    if u in (0x1D928, 0x1D929) and F > 1:
        ways = {2: "uu", 3: "ud", 4: "uuu", 5: "udu"}[F]; q = [x for x in prims if x[0] != "W"]
        return join([shift(turned(q, 180) if w == "d" else q, (i - (len(ways) - 1) / 2) * 28) for i, w in enumerate(ways)], share), 1
    if u in (0x1D9F7, 0x1D9F9, 0x1D9FA) and F > 1:
        q = turned([x for x in prims if x[0] != "W"], 0, F in (2, 4)); return join([q] if F == 2 else [shift(q, 0, -12), shift(q, 0, 12)], share), 1
    if u in (0x1DA39, 0x1DA3A): return turned(scaled(prims, HALF[F - 1] or 1), 0, F % 2 == 0), 1
    if u in (0x1DA37, 0x1DA38): return (scaled(prims, .7) if F == 2 else prims), 1
    if u in range(0x1DA77, 0x1DA7E): return ([("W", [], 2.4)] if F == 2 else []) + prims, 1
    if u in (0x1D9F5, 0x1D9F6): return prims, g
    if u in range(0x1D94B, 0x1D951) or u in range(0x1D981, 0x1D987): return (([("W", [], share)] if share else []) + bend([q for q in prims if q[0] != "W"]) if F > 3 else prims), g
    if u in (0x1D9A5, 0x1D9E2) and F > 3: return keep(lambda s: not head(s) and (F == 4 or not upright(s))), 0
    if u in range(0x1D9A2, 0x1D9A5) or u in range(0x1D9DF, 0x1D9E2):
        if F < 4: return prims, g
        ss = [s for s in ss if not upright(s)]
        if u > 0x1D9A5: ss += [[("M", [(40, y)], None), ("C", [(46.4, y - 2.8), (53.6, y - 2.8), (60, y)], None)] for y in sorted({round(p[-1][1]) for s in ss for _, p, _ in s if s[0][0] == "M" and abs(p[-1][0] - 40) < .6})]
        return join(ss, share), g
    if u in range(0x1D955, 0x1D95D) and F == 5: return keep(lambda s: not upright(s) and not head(s)), 0
    if u in (0x1D92E, 0x1D969) and F == 4: return keep(level), 0
    if u in range(0x1D9E7, 0x1D9ED) and F > 3: return turned(prims, 0, True), g
    if u in (0x1D9B7, 0x1D9B8, 0x1D9C6, 0x1D9C7) and F > 3:      # the short form
        k = 14 if u in (0x1D9B7, 0x1D9C6) else 20; up = u < 0x1D9C0; return [(c, [(x, y - k if up and y > 45 else y + k if not up and y < 50 else y) for x, y in p], e) for c, p, e in prims], g
    if u in range(0x1D9C3, 0x1D9C6) or u in range(0x1D9D2, 0x1D9D5): return (scaled(keep(lambda s: not level(s), .8), .85) if F > 3 else prims), g
    n = 0 if F == 4 else F
    return (prims, n) if F < 5 and any(head(s) for s in ss) else (None, 0)


def far(u, prims):
    """An arrow that comes back from the ceiling or the floor, seen on its way out: the head stands at its other end."""
    out = []; ss = subs(prims); W = [q for q in prims if q[0] == "W"]
    if u in PAIRS:                                          # one goes out while the other comes back: each hook opens to its other side
        bare = not any(level(s) for s in ss); n, *stems, wide = PAIRS[u]; f = lambda x: 50 + (x - 50) * .85 if bare else x
        return W + join([moved(s, wide / 2, 0) if level(s) else moved(turned(s, 0, True), 2 * f(stems[i >= n - bare]) - 100 + wide * (i >= n - bare), 0) for i, s in enumerate(ss) if not level(s) or flat(s)[-1][0] - flat(s)[0][0] > 12])
    for s in ss:
        if head(s): continue
        c, p, _ = s[0]
        if c == "F" and len(p) == 6 and u in CEILING:
            x = (p[0][0] + p[1][0]) / 2; y, b = p[0][1], max(q[1] for q in p); s = [("F", [(x - 2, y), (x + 2, y), (x + 5, b - 9), (x - 5, b - 9)], None), ("F", [(x, b + 4), (x + 12, b - 10), (x - 12, b - 10)], None)]
        elif c == "Q" and u in FLOOR: x, y = p[0]; s = [*s, ("F", [(x - 6, y - 16), (x + 6, y - 2), (x - 18, y - 2)], None)]
        out.append(s)
    return W + turned(join(out), 0, True)


def curve(w, R):
    """The second, third and fourth turn of a curve that lies on the floor: seen from above it would be the first one turned; seen from the side it is a hook."""
    v = max(9, .55 * w); y = 50 - v; b = 50 + v; l = 50 - w; h = 6 + w * .16
    line = lambda x: [("M", [(x, y)], None), ("L", [(l + v, y)], None), ("C", [(l + v * .45, y), (l, 50 - v * .55), (l, 50)], None), ("C", [(l, 50 + v * .55), (l + v * .45, b), (l + v, b)], None), ("L", [(50 + w - h - 2, b)], None), ("F", [(50 + w + 4, b), (50 + w - h - 4, b + h + 2), (50 + w - h - 4, b - h - 2)], None), ("F", [(l + v, b - 3.4), (50 + w - h - 3, b - 3.4), (50 + w - h - 3, b + 3.4), (l + v, b + 3.4)], None)]
    if R > 2: return line(50 + w * .6 if R == 3 else l + v + 3)
    x = 50 - w * .35; r = min(9, v); return [("M", [(50 + w, y)], None), ("L", [(x + r, y)], None), ("C", [(x + r * .45, y), (x, y + r * .45), (x, y + r)], None), ("L", [(x, b - h)], None), ("F", [(x, b + 5), (x - h - 2, b - h - 2), (x + h + 2, b - h - 2)], None)]


def contact(u, F, R):
    """Two or three touches in a row, and touches between two things: the row turns, the signs stay upright."""
    signs, pieces = load_once(SCRIPT); a = math.radians(45 * (R - 1)); at = lambda d: (d * math.cos(a), -d * math.sin(a))
    if u in DOTS: one, d = DOTS[u]; bars = False
    else: one = next(k for k in CONTACT if k < u < k + 3); d = CONTACT[one]; bars = u == one + 2
    base = parts(signs[one][0], pieces); w = [q for q in base if q[0] == "W"]; q = [x for x in base if x[0] != "W"]; n = F if bars else F + 1; out = list(w)
    if bars: d = 40
    for i in range(n): out += shift(scaled(q, .8 if bars or n == 3 and d > 33 else 1), *at((i - (n - 1) / 2) * d * (.8 if n == 3 else 1)))
    if bars:
        for i in range(n + 1): out += turned([("M", [(50 + (i - n / 2) * d, 34)], None), ("L", [(50 + (i - n / 2) * d, 66)], None)], 45 * (R - 1))
    return out


def drawn(u, F, R, base):
    """The prims of a sign with a fill and a turn, or None if a plain turn of the first one does. base: the sign itself."""
    from signwriting_body import bars, body, wrist
    if u in DOTS or any(k < u < k + 3 for k in CONTACT): return contact(u, F, R)
    own = body(u, F, R)
    if own: return arrow(F, own) or own if u == 0x1D9D9 else own
    p, g = (hand(u, F, base), 1) if u in HANDS and u not in FLAT and F > 1 else shape(u, F, base) if F > 1 else (base, 1)
    if p is None: return None
    heads = lambda q: q if g == 1 else arrow(g, q) or q
    if u in (0x1D9EF, 0x1D9F0): return heads(wrist(F, R, p))
    if R == 1: return heads(p)
    if u in ACROSS: return heads(turned(p, 180 * (R > 2), R in (2, 3)))
    if u in CEILING or u in FLOOR:
        if u == 0x1D9D4 and R in (2, 5): return heads(far(u, p) if R == 2 else turned(p, 0, True))
        q = far(u, p) if 3 < R < 8 else p; return heads(turned(turned(q, {3: 45, 4: -45, 7: -45, 8: 45}.get(R, 0)), 0, R in (2, 6, 7, 8)))
    if u in CURVES:
        k = (R - 1) % 8; q = p if k % 4 == 0 else curve(CURVES[u], k % 4 + 1); return heads(turned(q, 180 * (k > 3), R > 8))
    if u in range(0x1D981, 0x1D987) and R % 4 == 3: return heads(bars(u, F, R))
    if u in range(0x1D9DF, 0x1D9E2) and F < 4 or u in range(0x1D9A2, 0x1D9A5) and F < 4 and R % 4 == 3:
        k = (R - 1) % 8; ss = subs(p); long = [s for s in ss if upright(s) or head(s) and abs(s[0][1][0][0] - 50) < 1]; rest = [s for s in ss if s not in long]
        if k % 4 == 0: return heads(join(long) + turned(join(rest), 180 * (k > 3), R > 8))
        tips = [s[0][1][0] for s in rest if head(s)]; mid = sum(y for _, y in tips) / len(tips); out = [q for q in p if q[0] == "W"] + join(long)
        for x, y in tips: out += shift(turned(curve(17, k % 4 + 1), 180 * (k > 3), (R > 8) != (x > 50)), 0, (y - mid) * 1.15)
        return heads(out)
    return None


def same(a, b): return len(a) == len(b) and all(p[0] == q[0] and len(p[1]) == len(q[1]) and all(math.dist(v, w) < .3 for v, w in zip(p[1], q[1])) and (p[0] != "O" or max(abs(p[2][0] - q[2][0]), abs(p[2][1] - q[2][1])) < .1) for p, q in zip(a, b))


def plan(form, turns):
    """What the font needs: {glyph name: drawing}, and for every {(code, fill, turn): (glyph name, degrees, mirrored)}. A drawing that is another one of the same
    fill turned or mirrored isn't kept: the font turns that one."""
    draw, use = {}, {}
    for u, (masks, _) in turns.items():
        for F, mask in enumerate(masks, 1):
            if not mask: continue
            base = form(u, F); kept = []
            for R in sorted(mask | {1}):
                a, flip = 45 * ((R - 1) % 8) * (1 if R < 9 else -1), R > 8; p = form(u, F, R) if R > 1 else base; stem = f"uni{u:04X}" + f".f{F}" * (F > 1)
                if p is None and R > 1: use[u, F, R] = (stem, a, flip); continue
                if p is None: continue                      # a blank: the script's module makes it
                for n, q in kept:
                    hit = next(((b, m) for m in (False, True) for b in range(0, 360, 45) if same(p, turned(q, b, m))), None)
                    if hit: use[u, F, R] = (n, *hit); break
                else: n = stem + f".r{R}" * (R > 1); kept.append((n, p)); draw[n] = p; use[u, F, R] = (n, 0, False)
    return draw, use
