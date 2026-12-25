"""Shared by the scripts of South-East Asia whose strokes start in a small ring (Thai, Lao): measurements, rings, and stacked marks.

A ring is a little thinner than the stems in the heavy weights, so its hole stays open. A stem runs up to the middle of its ring, and their outer
edges line up, so the outline turns from one into the other without a corner.
"""
import math
import skia
from skeleton import S, Dot, ring


class K:
    """T the height of letters, A of tall ones, D the lowest tails; t and b the centre lines of the top and foot strokes; q the normal width."""

    def __init__(self, P):
        self.P = P; self.more = m = P.W - 72                 # extra stroke against Regular: 56 at ExtraBold, -24 at ExtraLight
        self.W = P.W - 0.34 * max(0, m); self.w = self.W / 2      # stems: a little lighter than Latin's in bold, because the letters are denser
        self.lw = self.W - max(0, 5 + 0.12 * m)            # ring stroke
        self.hr = 46 - 0.03 * m                            # radius of a ring's hole
        self.ro = self.hr + self.lw                        # outer radius of a ring
        self.d = self.ro - self.w                          # from a ring's centre to the centre line of the stem beside it
        self.e = self.hr + self.w                          # to the centre line of a stroke that runs over a ring without closing its hole
        self.over = self.ro + self.e + self.w * 0.05       # where a stem that comes down on a ring on the line ends
        self.T = P.xh + 0.22 * (P.cap - P.xh); self.A = P.asc + 0.1 * (P.asc - P.xh); self.D = -252
        self.t, self.b = self.T - self.w, self.w; self.h = self.t - self.b
        self.q = P.nw * 1.06 + 0.45 * max(0, m) + 0.10 * min(0, m)
        self.c = P.nw * 0.24                               # corner radius
        self.sw = min(self.W, 52 + 0.36 * m)               # stroke of the small signs
        self.sr = 32 - 0.05 * m + self.sw / 2              # their ring, on its centre line
        self.gap = P.xh * 0.075
        self.z = 2.0 * max(0, self.w - 36)                 # how far above a foot a slanting stroke starts, so that bold's squarer foot stays clean

    def y(self, f): return self.b + self.h * f

    def done(self, st, **at):
        """Give every stroke its width, and every ring a smooth join. Rings and small signs have set theirs already."""
        st = st + ties(self, st)
        for s in st:
            if not isinstance(s, Dot) and not hasattr(s, "set"):
                s.wf = self.W / self.P.W
        return st, at


def wide(s, k, width):
    s.wf = width / k.P.W; s.set = True
    return s


def loop(k, cx, cy, hr=None, lw=None):
    lw = lw or k.lw; r = (hr or k.hr) + lw / 2
    s = wide(ring(cx, cy, r, r), k, lw); s.ring = cx, cy, r + lw / 2, lw
    return s


def loose(s):
    """A stroke that crosses a ring instead of running along its side: no join."""
    s.loose = True
    return s


def ends(s):
    """The two ends of an open stroke, each with the direction it points in."""
    segs = [(v, [(q.x(), q.y()) for q in p]) for v, p in s.p if v in (skia.Path.kLine_Verb, skia.Path.kCubic_Verb)]
    if not segs or hasattr(s, "ring"):
        return []
    way = lambda a, b: ((b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b))
    a, z = segs[0][1], segs[-1][1]
    return [(a[0], way(a[1], a[0])), (z[-1], way(z[-2], z[-1]))]


def ties(k, st):
    """Where a stroke runs into the side of a ring, a short piece along their shared outer edge, so that the outline has no dent there."""
    out = []
    for r in st:
        if not hasattr(r, "ring"):
            continue
        cx, cy, ro, lw = r.ring
        for s in st:
            if isinstance(s, Dot) or hasattr(s, "set") or hasattr(s, "loose"):
                continue
            for (x, y), (dx, dy) in ends(s):
                x, y = x - cx, y - cy; back = -(x * dx + y * dy); n = x + back * dx, y + back * dy; d = math.hypot(*n)
                if 0.3 * k.w < back < 2.1 * k.w and abs(d - (ro - k.w)) < 1.5:
                    a = (ro - lw / 2) / d; px, py = cx + n[0] * a, cy + n[1] * a; far = back + 0.25 * k.w
                    out.append(wide(S(px, py).L(px - dx * far, py - dy * far), k, lw))
    return out


def head(k, x, y0, side=-1, top=None, foot=None):
    """A stem at x from y0 up, that runs into a ring beside its top (side -1: the ring is on the left)."""
    cy = (k.T if top is None else top) - k.ro; cx = x + side * k.d
    s = (foot or S(x, y0)).L(x, cy - k.w * 0.9)
    return [s, loop(k, cx, cy)]


def feet(k, x, y1, side=1, s=None):
    """A stem at x from y1 down, that runs into a ring beside its foot (side 1: the ring is on the right)."""
    cy = k.ro; cx = x + side * k.d
    s = (s or S(x, y1)).L(x, cy + k.w * 0.9)
    return [s, loop(k, cx, cy)]


def alphabet(K=K):
    """Empty lists of letters and marks, and the decorators that fill them. K: the measurements to draw with. A letter returns its strokes, or (strokes, where marks go)."""
    letters, signs = {}, {}

    def letter(u, code=True, tag=""):
        def deco(fn):
            def draw(P):
                k = K(P); r = fn(k); st, at = r if isinstance(r, tuple) else (r, {})
                return k.done(st, **at)
            letters[f"uni{u:04X}{tag}"] = (u if code else None, draw); draw.shape = fn
            return fn
        return deco

    def mark(u, cls):
        def deco(fn):
            def draw(P):
                k = K(P); return [s if isinstance(s, Dot) else wide(s, k, k.sw) for s in fn(k)]
            signs[f"uni{u:04X}"] = (u, cls, draw); draw.shape = fn
            return fn
        return deco
    return letters, signs, letter, mark


def marks(mod, at, box, p, more="", centre=False):
    """GPOS for marks that stack: each stands on the one before it. at: anchors of the letters, box: the marks' bounds.
    centre: marks hang by their middle, not by x = 0."""
    pt = lambda x, y: f"<anchor {round(x)} {round(y)}>"; gap = p.xh * 0.055
    kinds = {c: [n for n, (_, k, _) in mod.MARKS.items() if k == c] for c in ("top", "bot")}
    mid = lambda n: (box[n][0] + box[n][2]) / 2 if centre else 0
    L = [f"markClass {n} {pt(mid(n), 0)} @{c};" for c, ns in kinds.items() for n in ns] + ["feature mark {"]
    L += [f" pos base {n} " + " ".join(f"{pt(*a[c])} mark @{c}" for c in kinds) + ";" for n, a in at.items()] + ["} mark;", "feature mkmk {"]
    for c, ns in kinds.items():
        L.append(f" lookup STACK_{c} {{\n  lookupflag MarkAttachmentType [{' '.join(ns)}];")
        L += [f"  pos mark {n} {pt(mid(n), box[n][3] + gap if c == 'top' else box[n][1] - gap)} mark @{c};" for n in ns] + [f" }} STACK_{c};"]
    return "\n".join(L + ["} mkmk;"]) + more + "\n"
