"""Shared by the scripts of India whose letters hang from a headline (Devanagari and its relatives): measurements, a pen with letter-sized units, half letters,
letters joined with ra, stacks, and marks.

A letter function returns its strokes without the headline. tools/build_script.py measures the letter, gives it side space and lays the headline over the
whole width, so that the headlines of neighbours run into one another. What a letter can say about itself (its second return value):
  head   x where the headline begins, in letter units (left out: at the left edge)     nohead   no headline at all
  gap    x where the headline breaks off and where it goes on (left out: it is whole)
  stem   the stem's stroke number; a half letter is the letter without it              xs       x of that stem, or of the short neck: signs above stand there
  cx     x of the middle, for signs that stand clear below (left out: bx)
  bx     x where signs below hang, if not xs                                           by       how far down the letter reaches there, if not to the line
  floor  how far down the letter reaches for signs that stand clear below, when only its tail goes lower
  free   number of last strokes that reach over the neighbours and take no side space  lx, rx   where the letter's space begins and ends, when it is not to be measured
"""
import copy
import math
import skia
from skeleton import S, Dot, ring
from loops import wide


class K:
    """H the centre line of the headline, b the centre line of foot strokes, q the unit of width, W the stem, lh the headline's stroke."""

    def __init__(self, P):
        self.P = P; self.more = m = P.W - 72; self.up = max(0, m)
        self.W = P.W - 0.36 * self.up; self.w = self.W / 2; self.lh = self.W - 0.10 * self.up
        self.T = P.xh + 0.74 * (P.cap - P.xh); self.H = self.T - self.lh / 2; self.b = self.w; self.h = self.H - self.b
        self.q = self.T * 0.96 + 0.9 * self.up + 0.10 * min(0, m)
        self.sw = min(self.W, 60 + 0.40 * m); self.gap = P.xh * 0.075      # stroke of the signs above and below
        self.dot = 52 + 0.20 * m                                          # radius of a dot

        self.dip = 0.0009 * self.up                         # bold: strokes just under the headline move down, so that a gap stays open

    def y(self, f): return self.b + self.h * (f - self.dip * max(0, 1 - abs(f - 0.82) / (0.14 if f > 0.82 else 0.34)))
    def pen(self, x, y): return Pen(self, x, y)
    def off(self, x, y, x1, y1):
        """A stroke that leaves the middle of another one at (x, y) towards (x1, y1). It starts half a stroke along, so that its end stays hidden."""
        a, b, c, d = x * self.q, self.y(y), x1 * self.q, self.y(y1); f = self.w * 0.9 / math.hypot(c - a, d - b); s = Pen(self, 0, 0); s.p.reset(); s.p.moveTo(a + (c - a) * f, b + (d - b) * f)
        return s
    def stem(self, x, top=1.0, foot=0.0): return Pen(self, x, top).l(x, foot)
    def spot(self, x, y, r=1.0): return Dot(x * self.q, self.y(y), self.dot * r)
    def ring(self, x, y, rx, ry): return ring(x * self.q, self.y(y), rx * self.q, ry * self.h)


class Pen(S):
    """A stroke drawn in letter units: x in widths q, y from 0 (foot) to 1 (headline)."""

    def __init__(self, k, x, y):
        super().__init__(x * k.q, k.y(y)); self.k = k

    def l(self, x, y): return self.L(x * self.k.q, self.k.y(y))
    def c(self, a, b, c, d, x, y): k = self.k; return self.C(a * k.q, k.y(b), c * k.q, k.y(d), x * k.q, k.y(y))


def moved(st, sx=1, sy=1, dx=0, dy=0, width=1.0):
    """The strokes scaled and shifted, with their stroke widths times `width`."""
    m = skia.Matrix(); m.setScale(sx, sy); m.postTranslate(dx, dy); out = []
    for s in st:
        if isinstance(s, Dot):
            out.append(Dot(s.x * sx + dx, s.y * sy + dy, s.r * width)); continue
        t = copy.copy(s); t.p = skia.Path(s.p); t.p.transform(m); t.wf = s.wf * width; out.append(t)
    return out


def span(st):
    """Left and right ends of the centre lines."""
    b = [s.p.computeTightBounds() for s in st if not isinstance(s, Dot)]
    if not b:
        return min(s.x for s in st), max(s.x for s in st)
    return min(r.left() for r in b), max(r.right() for r in b)


def alphabet(K=K):
    """Empty lists of letters and marks, and the decorators that fill them. K: the measurements to draw with."""
    letters, signs = {}, {}

    def add(name, u, fn):
        def draw(P):
            k = K(P); r = fn(k); st, at = r if isinstance(r, tuple) else (r, {}); at = dict(at)
            for s in st:
                if not isinstance(s, Dot) and not hasattr(s, "set"):
                    s.wf = k.W / P.W
            if not at.get("nohead"):                       # a stand-in headline: the build lays the real one
                a, z = span(st[:len(st) - at.get("free", 0)]); st = [headline(k, at["head"] * k.q if "head" in at else a - k.w, z + k.w)] + st
            return st, at
        letters[name] = (u, draw); draw.shape = fn

    def letter(u, name=None):
        def deco(fn):
            add(name or f"uni{u:04X}", u, fn); return fn
        return deco

    def mark(u, cls, name=None):
        def deco(fn):
            def draw(P):
                k = K(P); return [s if isinstance(s, Dot) or hasattr(s, "set") else wide(s, k, k.sw) for s in fn(k)]
            signs[name or f"uni{u:04X}"] = (u, cls, draw); draw.shape = fn
            return fn
        return deco
    return letters, signs, letter, mark, add


def sub(k, st, x0, y0, sx, sy, width=0.88):
    """Strokes placed small inside another letter: their foot line at y0, their headline at y0 + sy, in letter units."""
    return moved(st, sx, sy, x0 * k.q, k.b + k.h * y0 - sy * k.b, width)


def half(k, st, at, touch=0):
    """A letter without its stem, for the start of a joined group. touch: how far it runs into the next letter, in units."""
    i = at["stem"] % len(st); st = st[:i] + st[i + 1:]; at = {a: v for a, v in at.items() if a not in ("stem", "bx", "by")}
    return st, dict(at, rx=(span(st)[1] + k.w - (touch - 0.8 * min(0, k.more) if touch else 30)) / k.q)


def with_ra(k, st, at, high=0.84):
    """A letter with a stem, and ra under it: a slanting stroke at the lower left of the stem."""
    i = at["stem"] % len(st) if "stem" in at else at["mid"]; xs = at["xs"]; dy = k.H * (1 - high)
    out = [s if j == i else moved([s], 1, high, 0, dy)[0] for j, s in enumerate(st)]
    return out + [k.pen(xs, 0.27).l(xs - 0.40, -0.03)], dict(at, stem=i) if "stem" in at else at


def lowest(k, st, x):
    """How far down the strokes come near x, in units."""
    ys = [k.y(0.5)]
    for s in st:
        if not isinstance(s, Dot):
            m = skia.PathMeasure(s.p, False); n = 40; at = [m.getPosTan(m.getLength() * i / n)[0] for i in range(n + 1)]; ys += [q.y() for q in at if abs(q.x() - x) < k.dot + k.w]
    return min(ys) - k.w


def dotted(k, st, at, x=None):
    """A letter with the dot below that makes a new sound, at x or under the middle. A vowel sign goes below the dot."""
    x = at.get("bx", at["xs"]) if x is None else x; r = 1.08; y = min(-0.06, (lowest(k, st, x * k.q) - k.dot * r - k.gap * 0.9 - k.b) / k.h); st = st + [k.spot(x, y, r)]
    return st, dict(at, by=min(at.get("by", 0) if y > -0.1 else 0, y - 0.08 if x > at["xs"] - 0.40 else 0), **({"stem": at["stem"] % (len(st) - 1)} if "stem" in at else {}))


def anchors(k, st, at):
    """Where signs hang: top at the stem on the headline, bot at the foot, high and low clear of the letter."""
    a, z = span(st); xs = at["xs"] * k.q if "xs" in at else (a + z) / 2; bx = at["bx"] * k.q if "bx" in at else xs; by = k.h * at.get("by", 0); g = k.gap
    top = max([k.T] + [s.p.computeTightBounds().bottom() + k.w for s in st if not isinstance(s, Dot)] + [s.y + s.r for s in st if isinstance(s, Dot)])
    low = min([0] + [s.p.computeTightBounds().top() - k.w for s in st if not isinstance(s, Dot)] + [s.y - s.r for s in st if isinstance(s, Dot)])
    return dict(top=(xs + at.get("lift", 0) * k.q + (0.75 * k.up if at.get("lift") else 0), at.get("down", 0) * k.h), bot=(bx, by), high=(xs, top + g), low=(at["cx"] * k.q if "cx" in at else bx, (k.h * at["floor"] - k.w if "floor" in at else low) - g))


def mark_code(mod, at, box, p):
    """GPOS. Signs of class top and bot are drawn where they stand on a stem at x = 0; after one of them the next stands at its EXIT.
    Signs of class high and low stand clear above and below whatever is there."""
    k = mod.K(p); pt = lambda x, y: f"<anchor {round(x)} {round(y)}>"; kinds = ("top", "bot", "high", "low"); g = k.gap; cls = {n: c for n, (_, c, _) in mod.MARKS.items()}
    mid = lambda n: (box[n][0] + box[n][2]) / 2
    used = [c for c in kinds if c in cls.values()]; entry = {n: {"top": (0, 0), "bot": (0, 0), "high": (mid(n), box[n][1]), "low": (mid(n), box[n][3])}[c] for n, c in cls.items()}
    L = [f"markClass {n} {pt(*entry[n])} @{c};" for n, c in cls.items()] + ["feature mark {"]
    L += [f" pos base {n} " + " ".join(f"{pt(*a[c])} mark @{c}" for c in used) + ";" for n, a in at.items()] + ["} mark;", "feature mkmk {"]
    for up, own, clear in ((1, "top", "high"), (0, "bot", "low")):
        ns = [n for n, c in cls.items() if c in (own, clear)]
        if not ns:
            continue
        L.append(f" lookup STACK_{own} {{\n  lookupflag MarkAttachmentType [{' '.join(ns)}];")
        for n in ns:
            x, y = mod.EXIT.get(n, (0, 0)); beyond = pt(mid(n), box[n][3] + g if up else box[n][1] - g)
            L.append(f"  pos mark {n}" + f" {pt(x * k.q + (0.75 * k.up if up and x else 0), y * k.h - (0 if up else 0.9 * k.up)) if cls[n] == own else beyond} mark @{own}" * (own in used) + (f" {beyond} mark @{clear};" if clear in used else ";"))
        L.append(f" }} STACK_{own};")
    return "\n".join(L + ["} mkmk;"]) + "\n"


def reach_rules(letters, reach, sign, met, k, half_n, full):
    """GSUB: how far the arch of the sign i (`sign`, with one glyph per entry of `reach`) goes. It ends over the stem of the letter it belongs to, and that
    stem's place is the sum of the half letters' widths and the stem's place in the last letter."""
    own = met[sign][1] + k.w; to = {}; L = [" lookup REACH {"]
    for n in full:
        st, at = parts(letters, n, k); to[n] = own + met[n][0] - (span([s for s in st if not isinstance(s, Dot)][:len(st) - at.get("free", 0)])[0] - k.w if "lx" not in at else at["lx"] * k.q) + at.get("xs", 0.3) * k.q
    pick = lambda d: min(reach, key=lambda t: abs(reach[t] * k.q - d)); size = lambda n: round(met[n][2] / 40) * 40
    for hs in (0, 1):
        for w in sorted({size(n) for n in half_n}) if hs else (0,):
            bins = {}; hn = [n for n in half_n if size(n) == w]
            for n in full:
                bins.setdefault(pick(to[n] + w), []).append(n)
            L += [f"  sub {sign}' {'[' + ' '.join(hn) + '] ' if hs else ''}[{' '.join(ns)}] by {sign}{t};" for t, ns in bins.items() if t]
    L.append(f"  sub {sign}' [{' '.join(half_n)}] [{' '.join(half_n)}] [{' '.join(full)}] by {sign}{max(reach, key=reach.get)};")
    return "\n".join(L + [" } REACH;"])


def headline(k, x0, x1): return wide(S(x0, k.H).L(x1, k.H), k, k.lh)


def parts(letters, name, k):
    """The strokes of a letter, and what it says about itself."""
    r = letters[name][1].shape(k); return r if isinstance(r, tuple) else (r, {})
