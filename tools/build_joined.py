"""Build Arbux Joined: flowing school handwriting, for about 16px and up.

Roger, 2026-12-28: the upright, narrower letters of semi-joined school handwriting, with joins a little lighter than the letters.

  Small letters  drawn here as pen strokes. A stroke thins a little on its way up to the right (THIN), as a pen does, so that
                 joins grow out of the letters and never look stuck on.
  Pen path       every letter is stored the way a hand writes it: its strokes in order and in their direction (Hand.letter). So its
                 first point is where the pen starts.
  Joins          a little lighter than the letters (JOIN), so that you can see what is letter and what is join, and written: each one
                 runs from where the pen finishes a letter to where it starts the next, easing off and pressing again. Where the pen
                 starts further on (b h k l f t at the top, a c d g o q s over the top), the join meets the stroke on the way there and
                 the pen runs back along it. qa_joined.py checks this for every letter (astray).
  Forms          every joining letter has a plain form, for the end of a word, and one form for each way of entering the
                 next letter (LAND). The calt feature, which apps have on by default, picks the form.
  Breaks         b g j p q s y don't join to the next letter, and letters that end on the baseline don't join to x and z.
  The rest       capitals, figures and signs come from the skeletons of Arbux Sans (glyphs.py), with round ends. Their
                 spacing and kerning come from its finished masters.
  Axis           weight only. There is no italic.
  Contents       the first character set of webfonts.py without Greek and Cyrillic.

    python3 tools/build_joined.py       # after build_var.py
"""
import math
import numpy as np, os, re, sys, unicodedata
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
from fontTools import subset, varLib
from fontTools.designspaceLib import AxisDescriptor, DesignSpaceDocument, InstanceDescriptor, SourceDescriptor
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from glyphs import G, P
from more_grid import GRID, UPRIGHT
import accents
import build_var as bv
import features
import more_marks as mm
import varstroke as vs
import webfonts
from build_weights_demo import AIRYK
from skeleton import Dot

FAMILY = "Arbux Joined"
SLANT = 0            # degrees
THIN = (.26, .40)    # how much thinner a stroke gets on its way up to the right, in Regular and in ExtraBold
JOIN = .58           # how thick a join is where it is thinnest, as a share of the pen
JOIN_MIN = 26        # but never below this width, or it would vanish in the light weights
PEN = {200: 54, 400: 80, 700: 120.5, 800: 168}      # the pen, full width. ExtraBold is as heavy as that of Arbux Sans since 2027-01-01 (Roger, "Do both"); up to Bold nothing changed
SIGN = {200: 51, 400: 74, 700: 107, 800: 148}       # the stroke of capitals and signs: the pen as its upright strokes come out
FLAT = {800: .2}                                    # how much thinner level strokes are than the pen: with all of it the eye of e and the gaps of s would close
CROWDED = 118                                       # the ExtraBold stroke of signs and letters that Arbux Sans keeps lighter
HEIGHTS = dict(xh=520, cap=735, asc=775, desc=-262)
SPACE = 262
NEAR = {("gjy", "j"): 90, ("q", "j"): 125, ("bprs", "j"): 40, ("ry", "t"): 35}; MORE = {800: (60, 20)}                        # room for the tail of j and the bar of t
AZ = "abcdefghijklmnopqrstuvwxyz"
BREAK = set("bgjpqsy")
TOP = set("ovwfr")   # these join from the top, the others from the baseline
CLASSES = dict(stem="ijmnpruyŋĳ", tall="bhklßþł", bar="t", hook="f", round="acdgoqðæœ", eye="e", ess="s", tip="vw", cross="xz")     # how a letter is entered
ENTRY = {c: k for k, cs in CLASSES.items() for c in cs}
SPECIAL = {0xF8: "o", 0x1FF: "o", 0x111: "d", 0x127: "h", 0x131: "i", 0x167: "t"}      # ø ǿ đ ħ ı ŧ
OWN = {ord(c): c for c in "ßþðŋæœłĳ"}      # letters of one language, drawn here as its schools teach them (docs/design-spec.md)
ONWARD = set("ßþæœł")                      # those that join onwards too
OUT = bv.OUT
REACH = 10           # samples to each side over which the width of a stroke is evened out
ROOM = .8            # how near to the middle of its turn the inside edge of a stroke may come, as a share
TAN = math.tan(math.radians(SLANT))


def direction(a):
    return math.cos(math.radians(a)), math.sin(math.radians(a))


WAVY = set()         # the pieces of outline that bend left and then right in some weight: they need two curves, and get them in every weight


def bend(a, ta, b, tb, piece):
    """From a to b, leaving along ta and arriving along tb."""
    c = vs._isect(a, ta, b, tb)
    if (c[0] - a[0]) * ta[0] + (c[1] - a[1]) * ta[1] < 0 or (b[0] - c[0]) * tb[0] + (b[1] - c[1]) * tb[1] < 0: WAVY.add(piece)
    if piece not in WAVY: return [("Q", c, b)]
    turn = math.acos(max(-1, min(1, ta[0] * tb[0] + ta[1] * tb[1]))); k = math.dist(a, b) / (4 * math.cos(turn / 4) ** 2)
    c, d = (a[0] + ta[0] * k, a[1] + ta[1] * k), (b[0] - tb[0] * k, b[1] - tb[1] * k)
    return [("Q", c, ((c[0] + d[0]) / 2, (c[1] + d[1]) / 2)), ("Q", d, b)]


class Stroke:
    """A pen stroke: lines ("L", a, b) and curves ("C", a, b, c, d, pieces), or a closed ring."""
    STEPS = 40       # samples of each part; the outline has a point at every STEPS / pieces of them

    def __init__(self, *points, pieces=2, narrow=None, into="", sharp=0):
        """points: the start, then a point for a line, or two control points and an end for a curve.
        narrow: the share of the width at each place, from 0 at the start to 1 at the end.
        into: "a" if the start lies in an upright and becomes it, "z" if the end does, "az" for both.
        sharp: how many pieces of outline from the start may keep a sharp inside corner (the foot of v)."""
        self.parts, self.ring, self.narrow, self.into, self.sharp, cur = [], False, narrow, into, sharp, points[0]
        for q in points[1:]:
            line = isinstance(q[0], (int, float))
            self.parts.append(("L", cur, q) if line else ("C", cur, *q, pieces))
            cur = q if line else q[2]

    @classmethod
    def oval(cls, cx, cy, rx, ry, a0, a1, n=2.25):
        s = cls((0, 0)); s.ring = abs(a1 - a0) == 360; k = round(abs(a1 - a0) / 45)
        at = lambda a: (cx + rx * math.copysign(abs(math.cos(a)) ** (2 / n), math.cos(a)), cy + ry * math.copysign(abs(math.sin(a)) ** (2 / n), math.sin(a)))
        s.parts = [("P", [at(math.radians(a0 + (a1 - a0) * (j + i / cls.STEPS) / k)) for i in range(cls.STEPS + 1)]) for j in range(k)]
        return s

    def path(self):
        """The middle of the stroke as close points, and the places in it where the outline gets a point."""
        pts, nodes, lines = [], [0], []
        for p in self.parts:
            if p[0] == "P": new, cuts = p[1], [self.STEPS]
            elif p[0] == "L": new, cuts = [tuple(p[1][k] + (p[2][k] - p[1][k]) * i / self.STEPS for k in (0, 1)) for i in range(self.STEPS + 1)], [self.STEPS]
            else: new, cuts = [vs._cubic(p[1:5], i / self.STEPS) for i in range(self.STEPS + 1)], [self.STEPS * (j + 1) // p[5] for j in range(p[5])]
            at = nodes[-1]
            pts += new if not pts else new[1:]
            nodes += [at + c for c in cuts]; lines += [p[0] == "L"] * len(cuts)
        return pts, nodes, lines

    def inside(self, pts, nodes, t, half, sign):
        """The width on one side, less where the stroke turns so sharply to that side that its edge would fold over (s and hooks in bold)."""
        n = len(pts); at = (lambda i: i % (n - 1)) if self.ring else (lambda i: min(n - 1, max(0, i)))
        limit = []
        for i in range(n):
            if i < nodes[self.sharp]: limit.append(1e6); continue
            (a, b), (c, d) = t[at(i - 3)], t[at(i + 3)]; turn = math.atan2(a * d - b * c, a * c + b * d) * sign
            way = sum(math.dist(pts[at(j)], pts[at(j + 1)]) for j in range(i - 3, i + 3))
            limit.append(ROOM * way / turn if turn > 1e-3 else 1e6)
        def around(reach):                                    # for each point, the points within reach of it (in arrays: this was a third of the build)
            j = np.arange(n)[:, None] + np.arange(-reach, reach + 1)
            return j % (n - 1) if self.ring else np.clip(j, 0, n - 1)
        width = np.array(half, float)
        low = np.minimum(width, np.array(limit)[around(14)].min(1))
        ends = 1 if self.ring else np.minimum(1, np.minimum(np.arange(n) / 30, (n - 1 - np.arange(n)) / 30))
        cut = (width - low) * ends                           # nothing at the ends, which are round
        if not cut.max() > 0:
            return half
        return (width - np.cumsum(cut[around(20)], axis=1)[:, -1] / 41).tolist()          # cumsum adds in the order of sum()

    def outline(self, w, thin, key=None, flat=0):
        """Contours at half width w, before slanting. key: which stroke of which letter this is. The number of points never depends on the weight."""
        pts, nodes, lines = self.path(); n, reach = len(pts), REACH
        at = (lambda i: pts[i % (n - 1)]) if self.ring else (lambda i: pts[min(n - 1, max(0, i))])
        t = [vs._norm(vs._v(at(i - 1), at(i + 1))) for i in range(n)]
        f = [1 - thin * max(0, math.cos(2 * (math.atan2(v, u) - math.radians(56)))) - flat * u * u for u, v in t]
        def near(i):                                         # a stroke's end keeps the width of its own direction, so that it fits inside the stroke it ends in
            if self.ring: return [f[j % (n - 1)] for j in range(i - reach, i + reach + 1)]
            r = min(reach, i, n - 1 - i, *(max(0, a - i, i - b) for a, b in straight)); return f[i - r:i + r + 1]
        straight = [(a, b) for a, b, line in zip(nodes, nodes[1:], lines) if line]          # an upright is as wide at its ends as in its middle
        half = [w * sum(near(i)) / len(near(i)) for i in range(n)]         # the width changes smoothly
        if self.narrow:
            half = [h * self.narrow(i / (n - 1)) for i, h in enumerate(half)]
        for end in self.into:                                # its far edge follows that of the upright and never shows beyond it; the other edge leaves it smoothly
            k, part = (0, range(n // 3)) if end == "a" else (n - 1, range(n - n // 3, n)); (x, y), (u, v) = pts[k], t[k]
            inside = half[k] - 1.2                           # so that whole units never put it a unit outside
            for i in part:
                aside = abs((pts[i][0] - x) * v - (pts[i][1] - y) * u)
                half[i] = max(min(half[i], inside + aside), inside - aside / 2)
        inner = {1: self.inside(pts, nodes, t, half, 1), -1: self.inside(pts, nodes, t, half, -1)}
        side = lambda sign: [(p[0] - sign * v[1] * h, p[1] + sign * v[0] * h) for p, v, h in zip(pts, t, inner[sign])]

        def run(edge, order, straight):
            def way(i, back):                                # the edge's own direction, or the stroke's where the edge stands still
                (u, v), (x, y) = vs._norm(vs._v(edge[max(0, i - 1)], edge[min(n - 1, i + 1)])), t[i]
                if u * x + v * y < .5: u, v = x, y
                return (-u, -v) if back else (u, v)
            back = order[0] > order[-1]; ops = []
            def leave(k, near, a, b):                        # a curve takes over the exact direction of a line it runs on from
                v = way(order[k], back)
                if not 0 <= near < len(straight) or not straight[near]: return v
                u = vs._norm(vs._v(edge[a], edge[b])); return u if u[0] * v[0] + u[1] * v[1] > .9 else v
            for k, (a, b, line) in enumerate(zip(order, order[1:], straight)):
                ops += [("L", edge[b])] if line else bend(edge[a], leave(k, k - 1, order[k - 1], a), edge[b], leave(k + 1, k + 1, b, order[min(k + 2, len(order) - 1)]), (key, back, k))
            return ops
        left, right = side(1), side(-1); rev = nodes[::-1]
        if self.ring:                                        # drawn anticlockwise: the right side is the outside
            return [[("M", right[-1])] + run(right, rev, lines[::-1]), [("M", left[0])] + run(left, nodes, lines)]
        cap = lambda i, v: vs._cap_slim(pts[i], v, half[i])
        ops = run(left, nodes, lines) + cap(-1, (-t[-1][1], t[-1][0])) + run(right, rev, lines[::-1]) + cap(0, (t[0][1], -t[0][0]))
        return [[("M", left[0])] + ops]


def spot(x, y, r):
    ops = [("M", (x + r, y))] + vs._cap_slim((x, y), (1, 0), r) + vs._cap_slim((x, y), (-1, 0), r)
    return [ops]


DOT = "dot"          # the dot of i and j, which stays round: (DOT, how far right of the start)


class Hand:
    """The small letters at one weight. Heights are measured along the middle of the stroke, with 0 on the baseline."""

    def __init__(self, wght, settled=False):
        if not settled and not WAVY: self.settle()
        W = PEN[wght]; self.w = w = W / 2; self.flat = FLAT.get(wght, 0); self.h = w * (1 - self.flat); top = wght == 800
        heavy = 1 if top else .75 * (W - PEN[400]) / (PEN[700] - PEN[400])
        mix = lambda a, b, c=None: c if top and c is not None else a + (b - a) * heavy         # Regular, what Bold is drawn towards, ExtraBold
        self.thin = mix(*THIN) if heavy > 0 else THIN[0]
        self.mix = lambda a, b, c=None: mix(a, b, c) if heavy > 0 else a
        self.X, self.A, self.D = HEIGHTS["xh"] - 2 * self.h, HEIGHTS["asc"] - 2 * self.h, HEIGHTS["desc"] + PEN[400] / 2          # tails reach the same depth in every weight
        self.N, self.R, self.r = mix(294, 322, 345), mix(169, 180, 191), mix(94, 108, 128)          # width of n, half width of o, the turn at the foot
        self.stub = mix(34, 30, 42)                                                      # how far the bar of f shows on its left
        self.cross = mix(150, 120)                                                   # how far t stands above its bar
        more = mix(0, 38, 56)
        self.low = {k: v + more for k, v in dict(stem=302, tall=306, bar=310, hook=296, round=266, eye=266, ess=285, tip=326).items()}
        self.high = {k: v + more for k, v in dict(stem=267, tall=272, bar=297, hook=268, round=227, eye=212, ess=247, tip=257, cross=257).items()}
        self.left = {k: v + mix(0, 20, 32) for k, v in dict(stem=120, tall=120, bar=135, hook=98, round=78, eye=78, ess=80, tip=65, cross=65).items()}
        self.eye = mix(.47, .47, .43)                                                # how high the bar of e starts: lower in ExtraBold, to leave its eye room
        self.right = mix(121, 143, 152)                                                   # room after a letter that doesn't join

    def on(self, a):
        """A point on the round letters at angle a, and the way the pen moves there going clockwise."""
        X, R, n = self.X, self.R, 2.25
        f = lambda c, s: (R + R * math.copysign(abs(c) ** (2 / n), c), X / 2 + X / 2 * math.copysign(abs(s) ** (2 / n), s))
        p, q = f(*direction(a)), f(*direction(a - 1))
        return p, math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))

    def land(self, cls, high):
        """Where a join meets the next letter, and the way it is going there."""
        X, N, R = self.X, self.N, self.R
        if high:
            return dict(stem=((0, X * .97), 34), tall=((0, X * 1.02), 40), bar=((-N * .34, X), 6), hook=((-self.stub, X), 4), round=self.on(112), eye=((R * .22, X * self.eye), 16),
                        ess=((N * .15, X * .91), 40), tip=((0, X), 30), cross=((0, X), 26))[cls]
        return dict(stem=((0, X * .95), 58), tall=((0, X), 58), bar=((0, X * .88), 58), hook=((0, X * .88), 58), round=self.on(141), eye=((R * .22, X * self.eye), 24),
                    ess=((N * .05, X * .80), 70), tip=((0, X), 52))[cls]

    def letter(self, c):
        """Strokes of a letter without its ending, the right edge that spacing is measured from, and where its join starts."""
        X, A, D, N, R, r = self.X, self.A, self.D, self.N, self.R, self.r; S = Stroke

        def foot(x, top): return S((x, top), (x, r * 1.1), ((x, r * .42), (x + r * .38, 0), (x + r * .92, 0))), (x + r * .92, 0)

        def bowl(turn=False):
            q = (lambda x, y: (2 * R - x, y)) if turn else (lambda x, y: (x, y))
            i = 2 * R                                                 # it runs into the upright and becomes it
            return S(q(i, X * .60), (q(i, X * .88), q(R * 1.62, X), q(R * 1.04, X)), (q(R * .36, X), q(0, X * .80), q(0, X * .5)),
                     (q(0, X * .20), q(R * .36, 0), q(R, 0)), (q(R * 1.6, 0), q(i, X * .14), q(i, X * .44)), into="az")

        def arch(x, w, last=True):
            top = [(x, X * .52), ((x, X * .82), (x + w * .30, X), (x + w * .58, X)), ((x + w * .88, X), (x + w, X * .84), (x + w, X * .62))]
            if not last: return S(*top, (x + w, 0), into="a")
            y = r * 1.1
            return S(*top, (x + w, y), ((x + w, r * .42), (x + w + r * .38, 0), (x + w + r * .92, 0)), into="a"), (x + w + r * .92, 0)
        if c in "ad": f, e = foot(2 * R, X if c == "a" else A); return [bowl(), f], 2 * R, e
        if c == "g": return [bowl(), S((2 * R, X), (2 * R, D * .45), ((2 * R, D * .86), (R * 1.6, D), (R, D)), ((R * .7, D), (R * .45, D * .96), (R * .28, D * .84)))], 2 * R, None
        if c == "q": return [bowl(), S((2 * R, X), (2 * R, D)), S((2 * R, D), (2 * R + 88, D + 104))], 2 * R, None                     # the tail flicks up
        if c in "bp": return [S((0, A if c == "b" else X), (0, 0 if c == "b" else D)), bowl(True)], 2 * R - 22, None
        if c == "c": return [S.oval(R, X / 2, R, X / 2, 45, 270)], 2 * R - 40, (R, 0)
        if c == "e":
            return [S((R * .22, X * self.eye), ((R * .9, X * (self.eye + .03)), (R * 1.9, X * (self.eye + .07)), (R * 1.9, X * .74)), ((R * 1.9, X * .92), (R * 1.4, X), (R * 1.06, X)),
                      ((R * .38, X), (0, X * .78), (0, X * .47)), ((0, X * .18), (R * .42, 0), (R * 1.12, 0)))], 2 * R - 38, (R * 1.12, 0)
        if c == "o": return [S.oval(R, X / 2, R, X / 2, 60, 420)], 2 * R, self.on(58)[0]
        if c == "i": f, e = foot(0, X); return [f, "dot"], 0, e
        if c == "j": m = self.mix; return [S((0, X), (0, D * m(.45, .45, .3)), ((0, D * m(.86, .86, .8)), (-R * .4, D), (-R * m(.95, .95, .85), D)), ((-R * m(1.1, 1.1, 1.08), D), (-R * m(1.2, 1.2, 1.28), D * m(.97, .97, .96)), (-R * m(1.3, 1.3, 1.45), D * m(.90, .90, .84)))), "dot"], 0, None
        if c == "l": f, e = foot(0, A); return [f], 0, e
        if c in "hn": a, e = arch(0, N); return [S((0, A if c == "h" else X), (0, 0)), a], N, e
        if c == "m": a, e = arch(N * .84, N * .84); return [S((0, X), (0, 0)), arch(0, N * .84, False), a], N * 1.68, e
        if c == "u":
            f, e = foot(N, X)
            return [S((0, X), (0, X * self.mix(.38, .38, .46)), ((0, X * self.mix(.14, .14, .18)), (N * .14, 0), (N * .42, 0)), ((N * .72, 0), (N, X * .18), (N, X * .48)), into="z"), f], N, e
        if c == "r": return [S((0, X), (0, 0)), S((0, X * .52), ((0, X * .82), (N * .24, X), (N * .48, X)), ((N * .56, X), (N * .62, X * .985), (N * .68, X * .95)), into="a")], N * .62 - 14, (N * .46, X)
        if c == "t": f, e = foot(0, X + self.cross); return [f, S((-N * .34, X), (N * .31, X))], 0, e
        if c == "f":
            m = self.mix; t = m(78, 112, 128)                                    # how wide the hook turns: a round quarter, wider than the pen, or its inside closes in bold
            return [S((m(144, 182, 202), A - m(12, 3)), ((m(128, 164, 183), A - m(4, 1)), (m(108, 142, 160), A), (t, A)), ((t * .36, A), (0, A - t * .36), (0, A - t)), (0, 0)),
                    S((-self.stub, X), (N * .46, X))], N * .42, (N * .46, X)
        if c == "k": return [S((0, A), (0, 0)), S((N * .86, X), (N * .02, X * .40)), S((N * .30 + self.w * .25, X * .58 - self.w * .25), (N * .70, X * .17), ((N * .80, X * .05), (N * .92, 0), (N * 1.10, 0)))], N * .86, (N * 1.10, 0)
        if c == "s":
            W = N * .90
            return [S((W * .92, X * .88), ((W * .80, X * .97), (W * .66, X), (W * .50, X)), ((W * .22, X), (W * .05, X * .90), (W * .05, X * .74)), ((W * .05, X * .42), (W, X * .62), (W, X * .27)),
                      ((W, X * .09), (W * .76, 0), (W * .48, 0)), ((W * .28, 0), (W * .12, X * .05), (0, X * .14)), pieces=4)], W - 20, None
        if c in "vw":
            w = N * (1.02 if c == "v" else self.mix(.82, .82, .88)); k = 1 if c == "v" else 2; st = []; low = self.mix(4, *((8, 6.5) if c == "v" else (10, 6.5)))          # the pen is thinner at the foot: lower it, to stand on the baseline
            p, y = self.mix(.04, .04, .06), self.mix(.06, .06, .09)                # half the width of the foot, and its height: wider in ExtraBold, or its outside edge shows a notch
            for i in range(k):
                a = i * w; st.append(S((a + (self.w * self.thin * 1.35 if i else 0), X), (a + w * (.5 - p), X * y - low), ((a + w * (.5 - p * .375), -X * .02 - low), (a + w * (.5 + p * .375), -X * .02 - low), (a + w * (.5 + p), X * y - low)), (a + w, X), sharp=3))
            return st, k * w, (k * w, X)
        if c == "x": d = self.mix(0, 0, 4); return [S((0, X - d), (N * .72, X * .16), ((N * .82, X * .05), (N * .92, 0), (N * 1.08, 0))), S((N * .90, X - d), (0, d))], N * .88, (N * 1.08, 0)
        if c == "y":
            return [S((0, X), (0, X * self.mix(.38, .38, .46)), ((0, X * self.mix(.14, .14, .18)), (N * .14, 0), (N * .42, 0)), ((N * .72, 0), (N, X * .18), (N, X * .48)), into="z"),
                    S((N, X), (N, D * .45), ((N, D * .86), (N - R * .4, D), (N - R, D)), ((N - R * 1.3, D), (N - R * 1.55, D * .96), (N - R * 1.72, D * .84)))], N, None
        if c == "ŋ":
            return [S((0, X), (0, 0)), S((0, X * .52), ((0, X * .82), (N * .30, X), (N * .58, X)), ((N * .88, X), (N, X * .84), (N, X * .62)), (N, D * .45),
                      ((N, D * .86), (N - R * .4, D), (N - R, D)), ((N - R * 1.3, D), (N - R * 1.55, D * .96), (N - R * 1.72, D * .84)), into="a")], N, None
        if c == "þ": return [S((0, A), (0, D)), bowl(True)], 2 * R - 22, (R * 1.05, 0)
        if c in "æœ":                                                   # a or o run on into e; the upright of a keeps them apart
            x = 2 * R + self.w * .16; at = lambda px, py: (x + px, py)
            e = S(at(self.w * .2, X * self.eye), (at(R * .7, X * (self.eye + .03)), at(R * 1.9, X * (self.eye + .07)), at(R * 1.9, X * .74)), (at(R * 1.9, X * .92), at(R * 1.4, X), at(R * 1.06, X)),
                  (at(R * .38, X), at(0, X * .78), at(0, X * .47)), (at(0, X * .18), at(R * .42, 0), at(R * 1.12, 0)))
            return [bowl(), S((2 * R, X), (2 * R, 0)), e] if c == "æ" else [S.oval(R, X / 2, R, X / 2, 60, 420), e], x + 2 * R - 38, at(R * 1.12, 0)
        if c == "ł":                                                    # the Polish bar: high on the upright, clear of the height of the bar of t
            f, e = foot(0, A); y = X * .42 + A * .58; thin = min(1, 48 / self.w)
            return [f, S((-N * .33, y - N * .19), (N * .33, y + N * .19), narrow=lambda q: thin)], 0, e
        if c == "ĳ": return self.letter("i")
        if c == "ð":                                                    # o with a stem that leans back over it, and a bar: both lighter in bold, to stay apart
            f = min(1, 44 / self.w)
            return [S.oval(R, X / 2, R, X / 2, 60, 420), S((R * .62, A), ((R * 1.30, A * .93), (2 * R - self.w * .1, X * 1.02), (2 * R - self.w * .1, X * .5)), narrow=lambda q: f + (1 - f) * q), S((R * .52, A * .79), (R * 1.94, A * .99), narrow=lambda q: f)], 2 * R, None
        if c == "ß":                                                    # as German schools teach it: from below the line up, over, and round two bowls
            t = N * .43; y = A - t; x, v = t * 1.5, y - t * .87; b, h = N * .54, v / 2
            return [S((0, D), (0, y), ((0, y + t * .55), (t * .36, A), (t, A)), ((t * 1.55, A), (t * 2, y + t * .55), (t * 2, y)), ((t * 2, y - t * .36), (t * 1.81, y - t * .69), (x, v))),
                    S((x, v), ((x + b * .55, v), (x + b, h * 1.55), (x + b, h)), ((x + b, h * .45), (x + b * .55, 0), (x, 0)), (x - b * .12, 0))], x + b, (x + b * .10, 0)
        if c == "z": return [S((0, X), (N * .88, X)), S((N * .88, X), (0, 0)), S((0, 0), (N * .92, 0))], N * .84, (N * .92, 0)

    def join(self, c, cls, edge, a, st):
        """Carry the letter's last stroke on into the next letter, as a pen does: it eases off as it leaves the letter, is lightest on the
        way up and presses again as it meets the next letter. Changes the strokes `st` and returns the start of the next letter."""
        X, N, high = self.X, self.N, c in TOP
        if c == "ß": st.append(Stroke(st[-1].path()[0][-1], a))      # the pen runs back along the foot before it goes on
        if c == "þ": st.append(Stroke((a[0] - self.R * .06, 0), a))
        go = edge + (self.high if high else self.low)[cls]
        if c == "f" and cls in ("bar", "hook"):                        # one stroke crosses both letters, as in tt
            st.append(Stroke(a, (go, X))); return go
        (lx, ly), ang = self.land(cls, high)
        b = (go + lx, ly); u, v = direction(ang); s = st[-1]; start = a; first = 1
        ease = 0                                             # how early the pen eases off: above 0 in the last part of the letter, below 0 in the join
        if high:
            way = -30 if cls == "eye" else -14
            if c in "vw":                                    # the last arm turns over at the top instead of stopping there
                foot = s.parts.pop()[1]; ax, ay = vs._norm(vs._v(foot, a)); ease = .15
                p = tuple(foot[k] + (a[k] - foot[k]) * .74 for k in (0, 1)); start = (edge + N * .14, X * .985)
                s.parts += [("L", foot, p), ("C", p, (p[0] + ax * X * .17, p[1] + ay * X * .17), (start[0] - N * .12, start[1]), start, 2)]
            elif c == "o":
                start, first = self.on(64)[0], .78; s = Stroke(start); st.append(s); way = -50 if cls == "eye" else -24
            else:
                way = -14 if cls == "eye" else -4
                if c == "r": s.parts.pop()                   # the arm runs on into the join instead of ending in its drop
            n = math.hypot(b[0] - start[0], b[1] - start[1]); p, q = direction(way)
            c1, c2 = (start[0] + p * n * .40, start[1] + q * n * .40), (b[0] - u * n * .42, b[1] - v * n * .42)
        else:
            s = self.ends(st, a); wide = c in "ceßþæœ"          # t: its upright, not its bar
            dx, dy = b[0] - a[0], b[1] - a[1]; n = min(.60 * math.hypot(dx, dy), dy / v * .80)
            c1, c2 = (a[0] + dx * (.50 if wide else .40), 0), (b[0] - u * n, b[1] - v * n)
            ease = -.12 if wide else 0 if c in "kxz" else .45
        s.parts.append(("C", start, c1, c2, b, 6))             # enough points to hold the changing width
        parts, last, light = len(s.parts), 1 if cls in ("bar", "hook") and high else .66, .62               # the pressure at the landing, and where it is lightest
        thin = max(JOIN, JOIN_MIN / (2 * self.w)); soft = lambda z: z * z * (3 - 2 * z)

        def narrow(t):
            q = t * parts - (parts - 1)                      # 0 where the join starts, 1 where it lands
            if q < light: return first + (thin - first) * soft(min(1, max(0, (q + ease) / (light + ease))))
            return thin + (last - thin) * soft((q - light) / (1 - light))
        s.narrow = narrow
        return go

    def settle(self):
        """Find the wavy pieces of every form before the first weight is drawn."""
        for w in PEN:
            hand = Hand(w, settled=True)
            for c in (*AZ, *OWN.values()):
                for cls in (None, *(CLASSES if c not in BREAK and (c in AZ or c in ONWARD) else ())):
                    if not (cls == "cross" and c not in TOP): hand.draw(c, cls)
            hand.draw("t", "tee")

    def ends(self, st, a):
        """The stroke that ends at point a."""
        return next(q for q in st if q != "dot" and math.dist(q.path()[0][-1], a) < 1)

    def stand(self, st):
        """An upright or slanting stroke is thinner than the pen, so its round end would stop short of the line it stands on or
        reaches up to (by 10 to 25 units in bold). Its middle line is made that much longer."""
        ends = []                                            # (stroke, which part, at its start or its end, the end, the way out of the stroke)
        for s in st:
            if s == "dot": continue
            for i, k in ((0, 1), (len(s.parts) - 1, 2)):
                p = s.parts[i]
                if p[0] == "L": ends.append((s, i, k, p[k], vs._norm(vs._v(p[3 - k], p[k]))))
        tips = [(s, q) for s in st if s != "dot" for q in (s.path()[0][0], s.path()[0][-1])]
        corner = [any(o is not e[0] and math.dist(q, e[3]) < 1 for o, q in tips) for e in ends]          # two strokes end at one point
        for (s, i, k, (x, y), (u, v)), shared in zip(ends, corner):
            if min(abs(y - h) for h in (0, self.X, self.A, self.D)) > 5 or abs(v) < .6: continue
            if shared and abs(v) < .97: continue             # the corners of z, the tail of q
            more = (self.w * self.thin * max(0, math.cos(2 * (math.atan2(v, u) - math.radians(56)))) - self.w * self.flat * v * v) / abs(v)
            p = list(s.parts[i]); p[k] = (x + u * more, y + v * more); s.parts[i] = tuple(p)

    def draw(self, c, cls=None, dotless=False):
        """Contours of a letter with its start at x = 0, on the baseline of the font but not slanted, and its advance from there."""
        if c == "ĳ":                                         # one letter in Dutch: i joined to j
            (one, by), (two, go) = self.draw("i", "stem"), self.draw("j")
            return one + [(DOT, k[1] + by) if k[0] == DOT else [(o[0], *((x + by, y) for x, y in o[1:])) for o in k] for k in two], by + go
        st, edge, a = self.letter(c)
        if cls: go = self.join(c, "bar" if cls == "tee" else cls, edge, a, st)
        else:
            go = edge + self.right
            if a and c not in TOP and c not in "ßþ":                           # a short tail at the end of a word
                m = self.mix; self.ends(st, a).parts.append(("C", a, (a[0] + 46, 0), (a[0] + m(74, 74, 80), 20), (a[0] + m(92, 92, 104), m(50, 50, 52)), 1)); go = max(edge, a[0] + 47) + self.right
        if cls == "tee": st.append(Stroke((0, self.X), (self.low["bar"] + self.N * .31, self.X)))      # tt: one stroke crosses both
        self.stand(st)
        out = []
        for k, s in enumerate(st):
            out += s.outline(self.w, self.thin, (c, cls, k), self.flat) if s != "dot" else [] if dotless else [(DOT, 0)]
        return out, go

    def ring(self, c):
        """The ring of å and ů: large enough to stay open."""
        r = 58 + self.w * .14; pen = min(self.w, 20 + self.w * .18)
        s = Stroke.oval(self.middle(c), self.X + self.h + 34 + pen + r, r, r, 0, 360, n=2); s.narrow = lambda q: pen / self.w
        return place(s.outline(self.w, 0), 0, self.h)

    def middle(self, c):
        """The middle of a letter without its ending, for accents."""
        xs = [p[0] for s in self.letter(c)[0] if s != "dot" for p in s.path()[0]]
        return (min(xs) + max(xs)) / 2 if c not in "ijltłĳ" else 0


def place(cs, dx, h):
    """Slant contours drawn on the middle line and set them on the baseline."""
    f = lambda p: (p[0] + TAN * p[1] + dx, p[1] + h)
    return [[(o[0], *(f(p) for p in o[1:])) for o in c] for c in cs]


def glyph_of(c):
    return c if c in AZ else accents.name_of(ord(c))


def letters(have):
    """glyph -> (letter a-z, its Unicode, may it join onwards) for every small letter drawn here."""
    out = {}
    for n, (u, _) in G.items():
        if u is None or n not in have or not chr(u).islower():
            continue
        c = chr(u) if n in AZ else SPECIAL.get(u) or OWN.get(u) or accents.COMPOSITE.get(n)
        c = {glyph_of(o): o for o in OWN.values()}.get(c, c)                                 # ǽ is an accented æ
        if c is None or c not in ENTRY:
            continue
        marks = {ord(x) for x in unicodedata.normalize("NFD", chr(u))[1:]}
        out[n] = (c, u, c not in BREAK and (c in AZ or c in ONWARD))
    return out


def marks_of(p, n, c):
    """What an accented letter has besides its base letter, that letter as Arbux Sans draws it, and whether it loses its dot."""
    base, full = G[glyph_of(c)][1](p)[0], G[n][1](p)[0]
    dots = lambda st: sum(isinstance(s, Dot) for s in st)
    dotless = c in "ij" and (n == "dotlessi" or accents.COMPOSITE.get(n) == glyph_of(c) and not set(unicodedata.normalize("NFD", chr(G[n][0]))[1:]) <= {"\u0328", "\u0323", "\u0330"})
    return full[len(base) - (dots(base) if dotless else 0):], base, dotless


def aligned(hand, p, c, base, u):
    """How far to move an accent of Arbux Sans to sit on the letter drawn here."""
    x0, _, x1, _ = accents._bounds([s for s in base if not isinstance(s, Dot)])
    if u in (0x10F, 0x111): return 2 * hand.R - (x1 - p.w) + (24 if u == 0x10F else 0)               # ď đ: at the upright
    if u == 0x127: return -(x0 + p.w)                                    # ħ
    if c == "l": return -(x0 + p.w)
    if c in "ij": return -base[-1].x                                     # the dot
    if c == "t": return -p.nw * .22
    return hand.middle(c) - (x0 + x1) / 2


def small_letters(hand, p, font, letts):
    """Draw every form. Returns {glyph: [its forms]}, the outlines with their advances, and where combining accents go."""
    forms, made, anchors = {}, {}, {}
    lift = TAN * (p.xh / 2 - hand.h)                                     # bv.slant() turns about another height
    takes = set(mm.bases())
    for n, (c, u, onward) in letts.items():
        left = hand.left[ENTRY[c]]; forms[n] = [n]
        classes = [k for k in (*CLASSES, "tee") if not (k == "cross" and c not in TOP) and not (k == "tee" and c != "t")] if onward else []
        over = {ord(x) for x in unicodedata.normalize("NFD", chr(u))[1:]}
        if 0x30C in over and c in "dlt": classes = [k for k in classes if k not in ("tall", "bar", "hook", "tee")]          # ď ľ ť: their mark needs the room of a tall letter
        plain = n == glyph_of(c)
        extra, base, dotless = marks_of(p, n, c) if not plain else ([], G[n][1](p)[0], False)
        by = aligned(hand, p, c, base, u) if not plain else 0
        marks = []
        if extra:
            if 0x328 in {ord(x) for x in unicodedata.normalize("NFD", chr(u))} and c in "au": by += hand.r * .5       # ogonek: on the turn of the foot
            low = -70 * p.bold if u in (0x111, 0x127) else 0         # the bar of đ ħ in bold: clear of the top of the upright
            st = bv.slant(accents._shift(extra, by, low), p)
            marks = vs.planned(("joined", n), st, p.W, regular=p.W, slant=SLANT)
            if 0x30A in over and len(over) == 1: marks = hand.ring(c)
        for cls in [None, *classes]:
            cs, go = hand.draw(c, cls, dotless)
            cs = [spot(left + k[1] + TAN * (hand.A - 12), hand.A - 12 + hand.h, hand.h * 1.3)[0] if k[0] == DOT else place([k], left, hand.h)[0] for k in cs] + [[(o[0], *((q[0] + left + lift, q[1]) for q in o[1:])) for o in k] for k in marks]
            if cls: adv = left + go - hand.left["bar" if cls == "tee" else cls]
            else:
                adv = left + go
                if u in (0x10F, 0x13E, 0x165): adv = max(adv, vs.bounds(cs)[2] + 60)       # ď ľ ť: clear of the mark too
            pen = TTGlyphPen(None); vs.draw(cs, pen); g = pen.glyph(); g.flags[0] |= 0x40    # OVERLAP_SIMPLE
            name = f"{n}.{cls}" if cls else n
            if cls: forms[n].append(name)
            made[name] = (g, round(adv))
        if n in takes:
            box = accents._bounds(G[n][1](p)[0])
            anchors.update({f: (hand.middle(c), *mm.anchor_heights(p, box), left + lift) for f in forms[n]})
    return forms, made, anchors


def expand(master_fea, order, kept, forms, onward, entry, marks, more=(0, 0)):
    """The feature code of this font: kerning and accent positions of Arbux Sans, for the letters and forms that it has."""
    kept = set(kept); out = []
    names = lambda text: [x for x in text.strip("[]").split() if x in kept]
    every = lambda ns: [f for n in ns for f in forms.get(n, [n])]
    group = lambda ns: "[" + " ".join(ns) + "]"
    text = features.gsub_fea(order)
    out.append(re.sub(r"feature dlig \{.*?\} dlig;\n", "", text, flags=re.S) + mm.ccmp_fea(order))
    joining = [n for n in forms if n in onward]
    can = lambda k: [n for n in joining if f"{n}.{k}" in forms[n]]
    out += [f"lookup TO_{k} {{ {' '.join(f'sub {n} by {n}.{k};' for n in can(k))} }} TO_{k};" for k in (*CLASSES, "tee")]
    out.append("feature calt {\n lookup JOIN {\n  lookupflag IgnoreMarks;")
    out.append(f"  sub {group(can('tee'))}' lookup TO_tee {group([n for n in entry['bar'] if onward.get(n) == 't'])};")
    out += [f"  sub {group(can(k))}' lookup TO_{k} {group(entry[k])};" for k in CLASSES]
    out.append(" } JOIN;\n} calt;\nfeature kern {")
    kern = master_fea[master_fea.index("feature kern {"):]; kern = kern[:kern.index("} kern;")]
    tops = {n for n in joining if onward[n] in TOP}
    for (a, b), v in NEAR.items():                      # pair by pair and first, so that no group of the Sans kerning comes before them
        out.append(f" enum pos {group([n for n in forms if n[0] in a and n not in onward])} {group([n for n in forms if n[0] in b])} {v + more[b != 'j']};")
    for a, b, v in re.findall(r"pos (\[[^\]]*\]|\S+) (\[[^\]]*\]|\S+) (-?\d+);", kern):
        a, b = names(a), names(b)
        free = [n for n in a if n not in onward]; top = [n for n in a if n in tops]; signs = [n for n in b if n not in forms]
        if free and b: out.append(f" pos {group(free)} {group(every(b))} {v};")
        if top and signs: out.append(f" pos {group(top)} {group(signs)} {v};")
    out.append("} kern;")
    # accents that are typed on their own
    for line in marks.splitlines():
        t = line.split()
        if line.startswith("markClass") or t[:2] == ["pos", "mark"]:
            if t[1 if line.startswith("markClass") else 2] in kept: out.append(line)
        elif "MarkAttachmentType" in line:
            out.append("lookupflag MarkAttachmentType " + group(names(line[line.index("["):line.index("]") + 1])) + ";")
        else:
            out.append(line)
    return "\n".join(out)


def spaced(wght=None):
    """The Text masters of Arbux Sans, and one more for Bold: the spacing and kerning of capitals and signs."""
    if wght: return wght, bv.reference(bv.WGHT[wght])
    with Pool(3) as pool: refs = dict(pool.map(spaced, bv.WGHT))
    still = bv.still_glyphs()
    for r in refs.values(): r["metrics"].update({n: refs[400]["metrics"][n] for n in still}); r["still"] = still
    bv.line_up(refs); pairs = sorted(set().union(*(r["kerns"] for r in refs.values())))
    for w in (400, 200, 700, 800): bv.master(w, 16, refs[w], pairs)


def master(wght):
    path = f"{bv.OUT}/masters/ArbuxSans-wght{wght}-opsz16"
    font, fea = TTFont(path + ".ttf"), open(path + ".fea").read()
    o = subset.Options(); o.layout_features = ["ccmp", "tnum", "pnum", "sups", "subs", "sinf", "numr", "dnom", "frac", "case", "ss03"]
    o.notdef_outline = o.glyph_names = True; o.name_IDs = o.name_languages = ["*"]; o.recalc_timestamp = False; o.drop_tables = []
    codes = webfonts.first(font) - webfonts.GREEK - webfonts.CYRILLIC
    s = subset.Subsetter(o); s.populate(unicodes=codes); s.subset(font)
    for t in ("GSUB", "GPOS", "GDEF"):
        if t in font: del font[t]
    order = font.getGlyphOrder(); glyf, hmtx = font["glyf"], font["hmtx"]
    letts = letters(set(order)); hand = Hand(wght)
    sans = P(**dict(AIRYK, **bv.weight_params(bv.WGHT[wght]), W=bv.WGHT[wght]))                    # as the master was drawn
    p = P(**dict(AIRYK, **dict(bv.weight_params(bv.WGHT[wght]), **HEIGHTS), W=SIGN[wght], a_form="single"))
    bv.SLANT, keep = SLANT, bv.SLANT
    try:
        forms, made, anchors = small_letters(hand, p, font, letts)
        takes = set(mm.bases()); box = {}; origin = {}
        for n in [*order, *(m for m in mm.MARKS if m not in order)]:         # capitals, figures, signs and typed accents: the same places, slanted
            mark, still = n in mm.MARKS, n in GRID or n in UPRIGHT
            if n in made or n not in G or still and not mark: continue
            if wght == 800: p.W = max(CROWDED, SIGN[800] * bv.wscale(n, SIGN[800]))         # crowded signs keep the stroke they had
            st = G[n][1](p)[0]
            if not st: continue
            if mark: dx = mm.default_dx(n, hmtx["n"][0])
            else:
                x0, _, x1, _ = accents._bounds(G[n][1](sans)[0]); y0, _, y1, _ = accents._bounds(st)
                g = glyf[n]; g.recalcBounds(glyf); dx = (g.xMin + g.xMax) / 2 - (y0 + y1) / 2 if n not in accents.COMPOSITE else origin.get(accents.COMPOSITE[n], (g.xMin + g.xMax) / 2 - (y0 + y1) / 2)
                origin[n] = dx
                if n in takes: anchors[n] = (*bv.anchor(st, p, n), dx)
            cs = vs.planned(("joined", n), st if still else bv.slant(st, p), p.W, regular=p.W, slant=0 if still else SLANT)
            if mark: box[n] = vs.bounds(cs)
            if n not in order: continue
            pen = TTGlyphPen(None); vs.draw(cs, pen, dx=dx); g = pen.glyph(); g.flags[0] |= 0x40; g.recalcBounds(glyf)
            glyf.glyphs[n] = g; hmtx.metrics[n] = (hmtx[n][0], g.xMin)
        p.W = SIGN[wght]
        entry = {k: [n for n, (c, _, _) in letts.items() if ENTRY[c] == k] for k in CLASSES}
        kept = {n: a for n, a in anchors.items() if n in made or n in order}
        marks = mm.mark_fea(kept, box, p, mm.default_dx("", hmtx["n"][0]), bv.slant_x(p))
    finally:
        bv.SLANT = keep
    new = [n for n in made if n not in order]
    font.setGlyphOrder(order + new); glyf.glyphOrder = order + new
    for n, (g, adv) in made.items():
        glyf.glyphs[n] = g; g.recalcBounds(glyf); hmtx.metrics[n] = (adv, g.xMin)
    hmtx.metrics["space"] = (SPACE, 0)
    font["OS/2"].sxHeight, font["OS/2"].sCapHeight = HEIGHTS["xh"], HEIGHTS["cap"]
    bv.lines(font, SIGN[wght], HEIGHTS["xh"])
    onward = {n: c for n, (c, _, on) in letts.items() if on}
    text = expand(fea, font.getGlyphOrder(), order, forms, onward, entry, marks, MORE.get(wght, (0, 0)))
    addOpenTypeFeaturesFromString(font, text); mm.mark_classes(font)
    out = f"{OUT}/masters/ArbuxJoined-wght{wght}.ttf"
    font.save(out); open(out[:-4] + ".fea", "w").write(text)
    return out


def main():
    accents.box_all()                                # nothing rises above or sinks below the line box
    keep = bv.OUT, bv.WGHT, bv.RAW, bv.FEA
    bv.OUT, bv.WGHT, bv.RAW, bv.FEA = f"{OUT}/joined", {**bv.WGHT, 700: bv.BOLD}, {}, {}
    os.makedirs(f"{bv.OUT}/masters", exist_ok=True); os.makedirs(f"{OUT}/masters", exist_ok=True)
    try:
        spaced(); paths = {w: master(w) for w in (400, 200, 700, 800)}      # Regular first: it settles the structure of each outline
    finally:
        bv.OUT, bv.WGHT, bv.RAW, bv.FEA = keep
    ds = DesignSpaceDocument()
    a = AxisDescriptor(); a.tag, a.name, a.minimum, a.default, a.maximum = "wght", "Weight", 200, 400, 800; ds.addAxis(a)
    for wg in paths:
        s = SourceDescriptor(); s.path = paths[wg]; s.location = {"Weight": wg}; ds.addSource(s)
    for wg, sty in [(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]:
        i = InstanceDescriptor(); i.familyName = FAMILY; i.location = {"Weight": wg}; i.styleName = sty; ds.addInstance(i)
    vf, _, _ = varLib.build(ds)
    bv.add_stat(vf, False); bv.finalize(vf, FAMILY, "Regular")
    vf["name"].removeUnusedNames(vf)
    out = f"{OUT}/ArbuxJoined[wght].ttf"
    vf.save(out)
    size = webfonts.write(out, out[:-4] + ".woff2", set(vf.getBestCmap()))              # one web file: it has no groups
    print("joined:", os.path.basename(out), len(vf.getGlyphOrder()), "glyphs, web file", size // 1024, "KB")
    return out


if __name__ == "__main__":
    main()
