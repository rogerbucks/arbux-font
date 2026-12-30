"""Weights for solid shapes (tools/solid.py): a shape drawn once, made lighter or bolder by moving its edges.

A solid shape is one finished outline, made with real union, subtract and intersect. Drawing it again with thicker lines gives other
points, which a variable font can't use. So the finished outline is kept and every edge moves straight out or in, by half of what the
line it belongs to should gain or lose. The points stay the same ones, only their places change.

How far an edge moves depends on what is there:
  - a line gets `k` times as thick. A shape too broad to be a line (SOLID) keeps its edge, in between it moves less;
  - a gap keeps at least KEEP of its width, or TIGHT where it is narrow for a short way only.
Then the shape is brought back to its own height and width, so a tile stays as large in every weight.
"""
import math
import numpy as np

LINE, SOLID = 105, 170                   # up to LINE units broad a part is a line; from SOLID it is a surface
KEEP, TIGHT = 0.52, 26                   # share of a gap that stays open in bold; and no gap gets narrower than this
FRAME = 0.6                              # in bold a frame takes this share of the extra weight: the room goes to what stands in it
SLOPE = 0.05                             # how fast the move may change along a smooth edge, or a curve gets a dent
THIN = 15                                # no line gets thinner than this
STEP = 9                                 # distance between the points at which an outline is measured
SMOOTH = math.cos(math.radians(14))      # two edges that meet at a smaller angle than this are one smooth edge


def _norm(v):
    n = math.hypot(*v)
    return (v[0] / n, v[1] / n) if n > 1e-6 else None


def _segments(ops):
    """(from, control or None, to) for each piece, with the closing line."""
    out = []; at = ops[0][1]
    for o in ops[1:]:
        out.append((at, o[1] if o[0] == "Q" else None, o[-1])); at = o[-1]
    if math.dist(at, ops[0][1]) > 0.5:
        out.append((at, None, ops[0][1]))
    return out


def _tangents(s):
    a, c, b = s
    whole = _norm((b[0] - a[0], b[1] - a[1])) or (1.0, 0.0)
    if c is None:
        return whole, whole
    return _norm((c[0] - a[0], c[1] - a[1])) or whole, _norm((b[0] - c[0], b[1] - c[1])) or whole


def _sample(s, n):
    a, c, b = (np.array(q, float) if q is not None else None for q in s)
    t = ((np.arange(n) + 0.5) / n)[:, None]
    if c is None:
        return a + (b - a) * t, np.repeat((b - a)[None], n, 0)
    return (1 - t) ** 2 * a + 2 * t * (1 - t) * c + t * t * b, 2 * (1 - t) * (c - a) + 2 * t * (b - c)


def _length(s):
    a, c, b = s
    return math.dist(a, b) if c is None else (math.dist(a, c) + math.dist(c, b) + math.dist(a, b)) / 2


def _share(v, weight, share):
    """The value that this share of the weight stays below."""
    o = np.argsort(v); w = np.cumsum(weight[o])
    return v[o][np.searchsorted(w, w[-1] * share)]


_median = lambda v, weight: _share(v, weight, 0.5)


def _area(c):
    """Area inside the corners and controls of a contour: enough to tell large from small."""
    p = [q for s in c for q in (s[0], s[1]) if q]
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) / 2


def _solve(n0, d0, n1, d1, limit):
    """The move that shifts one edge by d0 along n0 and the other by d1 along n1."""
    det = n0[0] * n1[1] - n0[1] * n1[0]
    if n0[0] * n1[0] + n0[1] * n1[1] > SMOOTH or abs(det) < 0.05:
        n = _norm((n0[0] + n1[0], n0[1] + n1[1])) or n0; d = (d0 + d1) / 2
        return n[0] * d, n[1] * d
    x, y = (d0 * n1[1] - d1 * n0[1]) / det, (n0[0] * d1 - n1[0] * d0) / det
    far = math.hypot(x, y); most = limit * max(abs(d0), abs(d1), 0.01)
    return (x, y) if far <= most else (x * most / far, y * most / far)


class Outline:
    """The contours [(ops, hole)] of a shape, measured once: how thick each piece's part is and how wide the gap in front of it."""

    def __init__(self, contours, ink_right=True, frame=False, cut=False, pen=0):
        """frame: the shape stands in a frame (tiles, cards), which gets its full weight whatever is inside.
        cut: the lines are cut out of a dark shape, such as the figure in ❷: the white lines get bolder and the dark shape stays.
        cut="through": the white lines run all the way across it.
        pen: a surface too grows and shrinks, as if this broad a pen had drawn its edge."""
        ink_right ^= bool(cut); self.cut = cut; self.pen = pen
        self.contours = [_segments(ops) for ops, _ in contours]
        self.starts = [ops[0][1] for ops, _ in contours]
        side = self.side = 1 if ink_right else -1
        self.out = lambda t: (-t[1] * side, t[0] * side)                 # away from the ink
        size = [abs(_area(c)) for c in self.contours]
        self.rim = sorted(range(len(size)), key=lambda i: -size[i])[:2 if frame else 1 if cut is True else 0]
        pts, nor, own, rim = [], [], [], []
        k = 0
        for i, c in enumerate(self.contours):
            for s in c:
                n = max(3, int(_length(s) / STEP)); p, t = _sample(s, n)
                ln = np.maximum(np.hypot(*t.T), 1e-9)
                pts.append(p); nor.append(np.stack([-t[:, 1] * side / ln, t[:, 0] * side / ln], 1)); own += [k] * n; rim += [i in self.rim] * n; k += 1
        self.p, self.n, self.own = np.concatenate(pts), np.concatenate(nor), np.array(own)
        beside = []                                                   # the pieces before and after each one
        for c in self.contours:
            j = len(beside); beside += [(j + (i - 1) % len(c), j + (i + 1) % len(c)) for i in range(len(c))]
        beside = np.array(beside)
        rim = np.array(rim); thick, gap, wall = (np.full(len(self.p), 1e4) for _ in range(3))
        for i in range(0, len(self.p), 256):
            v = self.p[None] - self.p[i:i + 256, None]; q = (v ** 2).sum(2); a = (v * self.n[i:i + 256, None]).sum(2)
            turn = (self.n[None] * self.n[i:i + 256, None]).sum(2)       # below 0: an edge that looks the other way
            with np.errstate(divide="ignore", invalid="ignore"):
                inn = np.where((a < -0.5) & (turn < 0.35), q / -a, 1e4); far = np.where((a > 0.5) & (turn < -0.55), q / a, 1e4)
            if pen:                                                   # the two sides of a corner: a bolder line moves the corner and closes nothing
                far[(self.own[None] == beside[self.own[i:i + 256], 0][:, None]) | (self.own[None] == beside[self.own[i:i + 256], 1][:, None])] = 1e4
            thick[i:i + 256] = inn.min(1); gap[i:i + 256] = np.where(rim, 1e4, far).min(1); wall[i:i + 256] = np.where(rim, far, 1e4).min(1)
        at = [self.own == j for j in range(k)]; self.thick = np.array([np.percentile(thick[a], 65 if a.sum() > 6 else 100) for a in at])      # a short end: only its middle tells
        self.spread = np.array([np.percentile(thick[a], 90) / max(1, np.percentile(thick[a], 25)) if a.sum() > 6 else 1 for a in at])      # 1: as thick all along
        self.gap, self.wall = (np.array([np.percentile(a[self.own == j], 12) for j in range(k)]) for a in (gap, wall))      # wall: the gap to the frame

    def moves(self, k):
        """How far each piece moves outward for lines k times as thick. A contour moves as one: its edges stay parallel to what they were,
        so no curve gets a dent and both sides of a line change by as much."""
        t = self.thick; at = 0; rows = []
        for c in self.contours:
            rows.append(slice(at, at + len(c))); at += len(c)
        full = np.minimum(t, LINE) * (k - 1) / 2; d = np.zeros(len(t)); tight = {}
        grown = 0 if self.cut else max([2 * FRAME * np.median(full[rows[i]]) for i in self.rim], default=0)
        for i, c in enumerate(self.contours):
            r = rows[i]; ln = np.array([_length(s) for s in c]); line = t[r] < (LINE + SOLID) / 2
            if self.cut and i in self.rim:
                continue
            elif i in self.rim:
                d[r] = np.median(full[r]) * (FRAME if k > 1 else 1)
                continue
            usual = min(self.pen, _median(t[r], ln)) * (k - 1) / 2
            if ln[line].sum() > 0.5 * ln.sum() and not self._broad(c, r, ln):        # else a surface, perhaps with narrow corners, such as a heart
                usual = max(usual, _median(full[r][line], ln[line]) * np.clip((SOLID - _median(t[r][line], ln[line])) / (SOLID - LINE), 0, 1), key=abs)
            if usual:
                if k > 1:
                    g, w = self.gap[r], self.wall[r]
                    most = np.minimum((1 - KEEP) * g / 2, (1 - KEEP) * w - grown); last = np.minimum((g - TIGHT) / 2, w - TIGHT - grown)
                    usual = max(0, min(usual, _share(most, ln, 0.2)))
                    if self.pen and _area(c) * self.side > 0:         # a hole keeps its share of the largest circle that fits in it
                        usual = min(usual, (1 - KEEP) * 2 * abs(_area(c)) / ln.sum())
                    if last.min() < usual:
                        tight[i] = np.maximum(0, last)
                else:
                    usual = min(0, max(usual, -(_share(t[r], ln, 0.05) - THIN) / 2, -0.12 * _median(self.gap[r], ln) if _median(t[r], ln) > 60 else -99))
                if ln.sum() < 3.8 * _median(t[r], ln):               # a dot: a third as fast as lines, or it fills the room round it
                    usual *= 0.35
                d[r] = usual
        ink = {}                                                      # separate lines of one sign, as in a Chinese character, change alike
        for i, c in enumerate(self.contours):
            if i not in self.rim and d[rows[i]][0] and _area(c) * self.side < 0:
                ink[i] = (_median(t[rows[i]], np.array([_length(s) for s in c])), sum(map(_length, c)))
        for i, (thick, _) in ink.items():
            near = [j for j, (o, _) in ink.items() if 0.75 < o / thick < 1.33]
            m = _share(np.array([abs(d[rows[j]][0]) for j in near]), np.array([ink[j][1] for j in near]), 0.2)
            d[rows[i]] = np.sign(k - 1) * min(m, abs(d[rows[i]][0]))
        alike = {}                                                    # copies of one shape (pips, sticks) stay copies
        for i, c in enumerate(self.contours):
            alike.setdefault((len(c), round(abs(_area(c)) / 400)), []).append(rows[i])
        for same in alike.values():
            m = min((d[r][0] for r in same), key=abs)
            for r in same:
                d[r] = m
        for i, most in tight.items():                                 # a narrow spot: the edge moves less there, and evens out along the way
            d[rows[i]] = self._even(self.contours[i], np.minimum(d[rows[i]], most))
        return d

    def pulled(self, by, keep):
        """The moves for a colour inside a rim, whose edges all move out by the same amount, or in (below 0). It keeps this share of its width."""
        d = np.zeros(len(self.thick)); at = 0
        for c in self.contours:
            r = slice(at, at + len(c)); at += len(c)
            d[r] = max(by, -(1 - keep) * _share(self.thick[r], np.array([_length(s) for s in c]), 0.15) / 2)
        return d

    def like(self, whole, d, x, y, near=8, least=0):
        """The moves of a piece cut out of a larger shape, which stands at x, y in it: those of the whole shape in the same places.
        A contour with less than this share of the area of the whole stays as it is."""
        out = np.zeros(self.own.max() + 1); small = [abs(_area(c)) < least * max(abs(_area(o)) for o in whole.contours) for c in self.contours for _ in c]
        for j in range(len(out)):
            p = self.p[self.own == j]; p = p[len(p) // 2] + (x, y); q = ((whole.p - p) ** 2).sum(1); i = q.argmin()
            out[j] = d[whole.own[i]] if q[i] < near * near and not small[j] else 0
        return out

    def _broad(self, c, r, ln):
        """A diamond, or a star, which gets narrower all the way to its points: a surface too, not a line."""
        t = self.thick[r]
        return 4 * math.pi * abs(_area(c)) / ln.sum() ** 2 > 0.5 and _median(t, ln) > 90 or _median(self.spread[r], ln) > 1.6 and _median(t, ln) > 60

    @staticmethod
    def _even(c, v):
        """The moves along one contour, without jumps where its edge runs on smoothly."""
        m = len(c); tan = [_tangents(s) for s in c]; half = [_length(s) / 2 for s in c]; v = v.copy()
        smooth = [tan[i - 1][1][0] * tan[i][0][0] + tan[i - 1][1][1] * tan[i][0][1] > SMOOTH for i in range(m)]      # with the piece before
        for order, step in ((range(m), -1), (range(m - 1, -1, -1), 1)):
            for i in [*order, *order]:
                j = (i + step) % m
                if smooth[i if step == -1 else j]:
                    v[i] = min(v[i], v[j] + SLOPE * (half[i] + half[j]))
        return v

    def drawn(self, k, fit=True, still=None, move=None, within=None):
        """The contours with lines k times as thick, as lists of operations. still(a, b): pieces that must not move. move(k): use these moves.
        within: a box that a shape which lies free in it must not grow out of."""
        d = move(k) if move else self.moves(k); limit = 2.4 if fit else 5; out = []; j = 0
        if self.pen and not move:
            d = self.unfolded(d, still, limit)
        for c in self.contours:
            out.append(self._moved(c, d[j:j + len(c)], still, limit)); j += len(c)
        if within and not move:
            a, b = self.box(), _box(out); held = [p for c in self.contours for s in c if still(s[0], s[2]) for p in (s[0], s[2])]
            want = [max(b[i], min(a[i], within[i])) if i < 2 else min(b[i], max(a[i], within[i])) for i in range(4)]
            for i in (0, 1):                                         # an edge on the side of the cell stays there
                at = [p[i] for p in held if abs(p[i] - within[i]) < 5 or abs(p[i] - within[i + 2]) < 5]
                if any(min(abs(v - b[i]), abs(v - b[i + 2])) > 0.5 for v in at):
                    want[i], want[i + 2] = b[i], b[i + 2]
            return _fitted(out, want, b)
        return _fitted(out, self.box(), _box(out)) if fit and not self.cut else out

    def unfolded(self, d, still=None, limit=5):
        """The moves, smaller where an edge would turn round between two others that close in on it."""
        d = np.array(d, float); j = 0
        for c in self.contours:
            r = slice(j, j + len(c)); j += len(c)
            for _ in range(10):
                if not _folded(c, self._moved(c, d[r], still, limit)):
                    break
                d[r] *= 0.8
        return d

    def _moved(self, c, d, still, limit):
        """One contour with each piece moved by its d."""
        m = len(c); dd = [0.0 if still and still(s[0], s[2]) else float(d[i]) for i, s in enumerate(c)]
        tan = [_tangents(s) for s in c]; nrm = [(self.out(a), self.out(b)) for a, b in tan]
        joint = []                                               # the move at the start of each piece
        for i in range(m):
            a, b = nrm[i - 1][1], nrm[i][0]; d0, d1 = dd[i - 1], dd[i]
            if a[0] * b[0] + a[1] * b[1] > SMOOTH and d0 != d1:
                d0 = d1 = (d0 if abs(d0) < abs(d1) else d1)
            joint.append((_solve(a, d0, b, d1, limit), d0, d1))
        ops = [("M", _add(c[0][0], joint[0][0]))]
        for i, s in enumerate(c):
            end = _add(s[2], joint[(i + 1) % m][0])
            if s[1] is None:
                ops.append(("L", end))
            else:
                ops.append(("Q", _add(s[1], _solve(nrm[i][0], joint[i][2], nrm[i][1], joint[(i + 1) % m][1], 3.5)), end))
        return ops

    def box(self):
        return (*self.p.min(0), *self.p.max(0))


def _folded(c, ops):
    """Whether a piece now runs backwards, which makes the outline cross itself."""
    at = ops[0][1]
    for s, o in zip(c, ops[1:]):
        v = _norm((s[2][0] - s[0][0], s[2][1] - s[0][1])) or (0, 0)
        if (o[-1][0] - at[0]) * v[0] + (o[-1][1] - at[1]) * v[1] < -2:
            return True
        at = o[-1]
    return False


def _add(p, v):
    return p[0] + v[0], p[1] + v[1]


def _box(cs):
    p = np.concatenate([_sample(s, 24)[0] for c in cs for s in _segments(c)])
    return (*p.min(0), *p.max(0))


def _fitted(cs, want, got):
    """Back to the height and width it had. A sign that is a single line one way, such as a bar, has no width to keep."""
    side = [want[i + 2] - want[i] for i in (0, 1)]; spot = max(side) < 1.6 * min(side)      # as wide as high: no line, however small
    f = [side[i] / max(1.0, got[i + 2] - got[i]) if spot or side[i] > 1.5 * SOLID else None for i in (0, 1)]
    m = lambda q: tuple(q[i] if f[i] is None else want[i] + (q[i] - got[i]) * f[i] for i in (0, 1))
    return [[(o[0], *[m(q) for q in o[1:]]) for o in c] for c in cs]
