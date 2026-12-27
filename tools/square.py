"""Letters that fill a square (Japanese, Bopomofo, Chinese), written as short lines of text.

The square is 100 wide and 100 high. x runs to the right and y runs DOWN from the top. The square is 1000 units wide: y 0 is 880 above the
line, y 100 is 120 below it. A letter is a list of strokes with ; between them. A stroke is a list of points on its centre line:
    10,20 90,20         a straight line; more points make corners
    r50,95              a corner that is rounded off (r12:50,95 with that radius; 8 without a number)
    q50,60 20,90        a curve that pulls towards the first point and ends at the second
    c50,40 50,60 20,90  a curve with two control points
    s 20,30 40,50 ...   a smooth curve through all points up to the end of the stroke. It leaves in the direction the stroke arrived; S starts afresh
    l 40,90             after s or S: a straight line that the curve runs into smoothly. L 40,90: a straight line after a corner
    z                   closes the stroke into a ring
    o 50,50 20,30       a ring: middle, half width and half height
    d 50,50             a dot (d1.2 is larger)
    f 10,10 90,10 50,90 a solid shape with these corners
"""
import re
import numpy as np
import skia
import glyphs  # noqa: F401  (first, because it and alphabet need each other)
from alphabet import smooth
from skeleton import S, Dot, Fill, ring

EM, TOP = 1000, 880
ADVANCE = EM


def place(box=None):
    """Turns square coordinates into font units. box: (left, top, right, bottom) in square coordinates, where the whole square goes."""
    x0, y0, x1, y1 = box or (0, 0, 100, 100); kx, ky = (x1 - x0) / 100, (y1 - y0) / 100
    return lambda x, y: ((x0 + kx * x) * 10, TOP - (y0 + ky * y) * 10)


def points(t):
    return [tuple(float(v) for v in p.split(",")) for p in t]


def strokes(text, at=None, dot=1.0, W=72):
    """The strokes of a letter. at: place(...). dot: size of dots against the normal one."""
    at = at or place(); out = []
    for part in text.split(";"):
        t = part.split()
        if not t:
            continue
        if t[0] == "o":
            (cx, cy), (rx, ry) = points(t[1:3]); a, b = at(cx - rx, cy - ry), at(cx + rx, cy + ry)
            out.append(ring((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, abs(b[0] - a[0]) / 2, abs(a[1] - b[1]) / 2, 2.05)); continue
        if t[0] == "f":
            out.append(Fill([at(*p) for p in points(t[1:])])); continue
        if t[0][0] == "d":
            out.append(Dot(*at(*points(t[1:2])[0]), 0.62 * W * float(t[0][1:] or 1) * dot)); continue
        cur = points(t[:1])[0]; s = S(*at(*cur)); way = None; i = 1; out.append(s)
        while i < len(t):
            c = t[i]; a = at(*cur)
            if c == "z":
                s.p.close(); i += 1
            elif c in "sS":
                j = i + 1
                while j < len(t) and not t[j][0].isalpha():
                    j += 1
                v = points(t[i + 1:j]); pts = [a] + [at(*p) for p in v]; to = None
                if j < len(t) and t[j] == "l":
                    e = at(*points(t[j + 1:j + 2])[0]); to = (e[0] - pts[-1][0], e[1] - pts[-1][1])
                for q in smooth(pts, way if c == "s" else None, to):
                    s.C(*q)
                way = (q[4] - q[2], q[5] - q[3]); cur = v[-1]; i = j
            elif c in "lL":
                i += 1
            elif c[0] == "q":
                p, e = points([c[1:], t[i + 1]]); p, z = at(*p), at(*e)
                s.C(a[0] + (p[0] - a[0]) * 2 / 3, a[1] + (p[1] - a[1]) * 2 / 3, z[0] + (p[0] - z[0]) * 2 / 3, z[1] + (p[1] - z[1]) * 2 / 3, *z)
                way = (z[0] - p[0], z[1] - p[1]); cur = e; i += 2
            elif c[0] == "c":
                p, q, e = points([c[1:], *t[i + 1:i + 3]]); p, q, z = at(*p), at(*q), at(*e); s.C(*p, *q, *z); way = (z[0] - q[0], z[1] - q[1]); cur = e; i += 3
            elif c[0] == "r":
                m = re.fullmatch(r"r(?:([\d.]+):)?(.*)", c); r = float(m[1] or 8) * 10; e = points([m[2]])[0]; n = points([re.sub(r"^r(?:[\d.]+:)?|^[qc]", "", t[i + 1])])[0]
                p, z = at(*e), at(*n); k = abs((at(100, 0)[0] - at(0, 0)[0]) * (at(0, 0)[1] - at(0, 100)[1])) ** 0.5 / 1000; r *= k
                u = lambda g: (lambda d, l: (d[0] / l, d[1] / l, l))((g[0] - p[0], g[1] - p[1]), ((g[0] - p[0]) ** 2 + (g[1] - p[1]) ** 2) ** 0.5)
                b, f = u(a), u(z); ra, rz = min(r, b[2] * 0.95), min(r, f[2] * 0.72)
                s.L(p[0] + b[0] * ra, p[1] + b[1] * ra); q = (p[0] + f[0] * rz, p[1] + f[1] * rz)
                s.C(p[0] + b[0] * ra * 0.42, p[1] + b[1] * ra * 0.42, p[0] + f[0] * rz * 0.42, p[1] + f[1] * rz * 0.42, *q)
                inv = at(0, 0); cur = ((q[0] - inv[0]) / (at(1, 0)[0] - inv[0]), (q[1] - inv[1]) / (at(0, 1)[1] - inv[1])); way = f[:2]; i += 1
            else:
                e = points([c])[0]; z = at(*e); s.L(*z); way = (z[0] - a[0], z[1] - a[1]); cur = e; i += 1
    return out


def rotated(text):
    """A quarter turn clockwise, for the forms in vertical text."""
    p = lambda m: f"{100 - float(m[2]):g},{float(m[1]):g}"
    out = []
    for part in text.split(";"):
        t = part.split()
        if t and t[0] == "o":
            (cx, cy), (rx, ry) = points(t[1:3]); out.append(f"o {100 - cy:g},{cx:g} {ry:g},{rx:g}")
        else:
            out.append(re.sub(r"(-?[\d.]+),(-?[\d.]+)", p, part))
    return "; ".join(out)


CROWDED = ((2.5, .97), (3.8, .95), (4.8, .89), (5.4, .815), (6.0, .76), (6.6, .71), (7.2, .67), (8, .61), (10, .50), (14, .40))      # length of the strokes of a Chinese character in squares: share of an English stroke, as in published fonts (tools/qa_weight.py)
GAP = 0.38                         # the clear space between two strokes, as a share of the distance between their middles


def _sample(s, step=22):
    """Points on a stroke with their directions."""
    out = []; m = skia.PathMeasure(s.p, False)
    while True:
        n = m.getLength(); k = max(2, int(n / step))
        for i in range(k + 1):
            a, t = m.getPosTan(n * i / k); out.append((a.x(), a.y(), t.x(), t.y()))
        if not m.nextContour():
            return out


def thinned(st, W, floor=0.42, spread=1.22, gap=GAP, full=None, even=False):
    """Crowded letters get thinner strokes: no stroke may fill the space to its neighbour. All strokes of a letter stay close to one another in width.
    W: the widest stroke allowed. full: the stroke of the whole font, if that is wider. even: judge the letter by the length of its lines, not by its tightest spot."""
    full = full or W
    lines = [(s, _sample(s)) for s in st if not isinstance(s, (Dot, Fill))]
    if not lines:
        return st
    A = np.array([p for _, v in lines for p in v]); own = np.concatenate([[i] * len(v) for i, (_, v) in enumerate(lines)])
    dx = A[:, None, 0] - A[None, :, 0]; dy = A[:, None, 1] - A[None, :, 1]; d = np.hypot(dx, dy) + 1e-6
    par = np.abs(A[:, None, 2] * A[None, :, 2] + A[:, None, 3] * A[None, :, 3]) > 0.965
    face = np.abs(dx * A[None, :, 2] + dy * A[None, :, 3]) / d < 0.25                # the neighbour is beside the stroke, not in line with it
    d = np.where(par & face & (d > 24), d, 1e4); near = d.min(1); best = []
    for i, (s, _) in enumerate(lines):
        v = np.sort(near[own == i]); best.append(min(W, float(v[int(len(v) * 0.2)]) * (1 - gap)))
    if even:                                                # Chinese: the more line a character holds, the thinner its strokes. All of them, so that no character looks spotted
        long = sum(np.hypot(*np.diff(np.array(v)[:, :2], axis=0).T).sum() for _, v in lines) / EM
        low = W * (0.94 - 0.0021 * max(0, W - 72) if W > 72 else 1) * float(np.interp(long, *zip(*CROWDED)))
        for (s, _), b in zip(lines, best):
            s.wf = min(1.0, max(low * 0.84, min(b, low)) / full)
        spread = 1.0
    else:
        low = max(min(best), W * floor)
        for (s, _), b in zip(lines, best):
            s.wf = min(1.0, max(low, min(b, low * spread)) / full)
    r = low * (1 + spread) / 2 / W
    for s in st:
        if isinstance(s, Dot):
            s.r *= min(1.0, r)
    return st


def inside(b, box):
    """A box inside a box."""
    b = b or (0, 0, 100, 100); x0, y0, x1, y1 = box; w, h = (x1 - x0) / 100, (y1 - y0) / 100
    return x0 + b[0] * w, y0 + b[1] * h, x0 + b[2] * w, y0 + b[3] * h


def frame(P, rim=1.2):
    """The part of the square that centre lines may use. Bold strokes grow inwards, so that neighbours never touch."""
    e = rim + max(0, P.W - 72) / 20; return e, e, 100 - e, 100 - e


def letter(P, parts, light=1.0, floor=0.6, even=False):
    """The strokes of a letter from [(text, box)]. light: the share of the stroke's width that small letters keep."""
    return thinned([s for t, b in parts for s in strokes(t, place(inside(b, frame(P, 0 if even else 1.2))), light, P.W)], P.W * light, floor=floor, full=P.W, even=even, gap=0.3 if even else GAP)
