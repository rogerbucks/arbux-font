"""Letters written as short lines of text: the smaller overseas scripts (script_cherokee.py and others).

A letter is a string of commands in letter units. y is 0 on the baseline and 1 at the letter's full height, both on the centre line of the
stroke. x is 0 at the left edge, in units of K.q (about 0.88 of the height).
    M x y            a new stroke starts here
    L x y            a straight line
    h x y            a quarter turn that leaves level and arrives upright
    v x y            a quarter turn that leaves upright and arrives level
    C a b c d x y    a free curve
    S x y x y ...    a smooth curve through these points; s: the same, leaving in the direction the stroke arrived
    l x y            a straight line that the curve before it runs into smoothly
    R x y r          a straight line towards this corner, which is rounded off from r before it to r after it (then L or R)
    Z                closes the stroke into a ring
    O x y rx ry      a ring
    F x y x y ...    a solid shape with straight sides, whose edge is these points
    D x y [r]        a dot (r: size against the normal dot)
    e n, b n         the stroke just drawn stops n short of its end (e) or starts n late (b), in letter heights: e 0+2 only gives way in bold, where a loose end would run into its neighbour
    =NAME x y [s]    a letter of Arbux Sans, moved by x, y and scaled by s sideways
    ~NAME |NAME ^NAME   the same letter turned half round, mirrored left to right, or flipped upside down
    J x y x y        where the next letter joins at the left and the letter before at the right: a bar runs from here to the edge (joining scripts)
                     two more numbers: where those edges are, for letters that keep the same room at each side whatever their shape (Ogham)
    N, Y before J    nothing joins this letter at the left (N) or at the right (Y)
    E before J       the bar is drawn whole and ends at the letter's edges: letters that hang from a line along the top
    Q before J       the bar at the right ends close to its join: letters with a leg that runs on under the letter before
    (r ...) (i ...)  only when the letter joins at the right; only when it does not. (l ...) (n ...): the same for the left; (a ...) joined at neither side; (f ...) at the right alone; (g ...) at the left alone; (m ...) at both
G at the start: x and y are read off a grid instead, where 1 is the letter's full height with its strokes (a stroke is 0.12 thick, so y runs .06 to .94).
A number can carry its change in bold: .5+2 is 0.5, and 0.5 + 0.002 per unit of extra stroke. W .8 at the start: dense letters keep 80% of the
stroke that bold adds. T .5 at the start: a sign that reaches half a capital's height under or over the letter before it (a second number: over the letter after it).
A x y x y anywhere: signs above sit on the first point and signs below under the second (the last A counts), not over and under the middle of the letter. I .15 after G: the letter leans, .15 to the right at its top.
"""
import cmath, copy, math, re
import numpy as np
import skia
from glyphs import G
from skeleton import S, Dot, Fill, ring

TURN = 0.58                                                 # how square a quarter turn is: 0.55 is a circle


class K:
    """b: baseline of the centre line. h: height to the centre line at the top. q: unit of width. up: the stroke that bold adds."""

    def __init__(self, P, height, wide=1.0, share=0.88):
        self.P = P; self.w = P.W / 2; self.b = self.w; self.h = height - P.W; self.up = max(0, P.W - 72); self.top = height
        self.q = (self.h * share + 0.80 * self.up) * wide; self.dot = 0.5 * P.W * 1.18

    def x(self, v): return v * self.q
    def y(self, v): return self.b + v * self.h


class Grid(K):
    """The same letter box, read off a grid where 1 is the full height with the strokes."""

    lean = 0

    def __init__(self, k): self.__dict__.update(k.__dict__); self.q = k.q * 1.27; self.h = k.h / 0.88
    def x(self, v): return (v - .06) * self.q
    def y(self, v): return self.b + (v - .06) * self.h


def _number(t, up):
    m = re.fullmatch(r"(-?[\d.]+)(?:([+-])([\d.]+))?", t)
    return float(m[1]) + (0 if not m[2] else float(m[2] + m[3]) * 0.001 * up)


def latin(P, k, name, dx, dy, sx):
    """A letter of Arbux Sans at this height."""
    how, name = name[0], name[1:]
    Q = copy.copy(P); r = k.top / P.cap if name.isupper() else 1; Q.cap = k.top; Q.capw = P.capw * (0.18 + 0.82 * r) * sx
    if not name.isupper():
        Q.asc = k.top
    st = G[name][1](Q)[0]; m = skia.Matrix(); out = []; fx, fy = {"=": (1, 1), "~": (-1, -1), "|": (-1, 1), "^": (1, -1)}[how]
    ends = [v for s in st for v in ((s.x, s.x) if isinstance(s, Dot) else (s.p.computeTightBounds().left(), s.p.computeTightBounds().right()))]
    a = (0 if fx > 0 else min(ends) + max(ends)) + k.q * dx; b = (0 if fy > 0 else k.top) + k.h * dy; m.setAll(fx, 0, a, 0, fy, b, 0, 0, 1)
    for s in st:
        if isinstance(s, Dot):
            out.append(Dot(fx * s.x + a, fy * s.y + b, s.r)); continue
        s.p.transform(m); out.append(s)
    return out


def smooth(pts, first=None, last=None):
    """Cubic pieces through these points, as round as they can be (Hobby's method). first, last: directions at the ends, if fixed."""
    z = [complex(*p) for p in pts]; n = len(z) - 1; d = [z[i + 1] - z[i] for i in range(n)]; turn = [cmath.phase(d[i + 1] / d[i]) for i in range(n - 1)]
    A = np.zeros((n + 1, n + 1)); r = np.zeros(n + 1)       # unknown: the angle at which the curve leaves each point, against the chord
    if first is None: A[0, 0] = A[0, 1] = 1; r[0] = -turn[0] if turn else 0
    else: A[0, 0] = 1; r[0] = cmath.phase(complex(*first) / d[0])
    for i in range(1, n):
        a, b = 1 / abs(d[i - 1]), 1 / abs(d[i]); A[i, i - 1] = a; A[i, i] = 2 * (a + b); A[i, i + 1] = b
        r[i] = -2 * a * turn[i - 1] - (b * turn[i] if i < n - 1 else 0)
    if last is None: A[n, n - 1] = A[n, n] = 1
    else: A[n, n] = 1; r[n] = cmath.phase(complex(*last) / d[-1])
    t = np.linalg.solve(A, r); out = []

    def reach(a, b):
        sa, ca, sb, cb = np.sin(a), np.cos(a), np.sin(b), np.cos(b)
        return (2 + 2 ** .5 * (sa - sb / 16) * (sb - sa / 16) * (ca - cb)) / (3 * (1 + (5 ** .5 - 1) / 2 * ca + (3 - 5 ** .5) / 2 * cb))
    for i in range(n):
        a = t[i]; b = -(t[i + 1] + (turn[i] if i < n - 1 else 0)) if i < n - 1 else -t[n]
        p, q = z[i] + d[i] * cmath.exp(1j * a) * min(reach(a, b), .7), z[i + 1] - d[i] * cmath.exp(-1j * b) * min(reach(b, a), .7)
        out.append((p.real, p.imag, q.real, q.imag, *pts[i + 1]))
    return out


FACE = 20        # degrees, see aim() in shorten()


def shorten(path, late, early):
    """The same path, starting `late` units further on and ending `early` units sooner. Only its first and last piece change, so every weight keeps the same pieces."""
    part = lambda a, b, t: tuple(p + (q - p) * t for p, q in zip(a, b)); rows = [(v, [(q.x(), q.y()) for q in pts]) for v, pts in path]; out = skia.Path()

    def split(p, t):                                       # de Casteljau: the piece before t and the piece after it
        left, right = [p[0]], [p[-1]]
        while len(p) > 1:
            p = [part(a, b, t) for a, b in zip(p, p[1:])]; left.append(p[0]); right.append(p[-1])
        return left, right[::-1]

    def at(p, far):                                        # where on the piece its length reaches `far`, at most 0.8 of the way
        q = [split(p, i / 100)[0][-1] for i in range(101)]; run = np.cumsum([0] + [abs(complex(*b) - complex(*a)) for a, b in zip(q, q[1:])]); return min(0.8, float(np.interp(far, run, np.linspace(0, 1, 101))))

    def aim(p, was):                                       # the end p[-1] may face at most FACE degrees away from where it faced before the cut: more leaves a rough end between Regular and ExtraBold
        ang = lambda a, b: math.atan2(b[1] - a[1], b[0] - a[0]); now = ang(p[-2], p[-1]); off = math.remainder(now - ang(*was), 2 * math.pi)
        if len(p) == 4 and abs(off) > math.radians(FACE):
            d = now - off + math.copysign(math.radians(FACE), off); far = math.dist(p[-2], p[-1]); p = [*p[:2], (p[3][0] - far * math.cos(d), p[3][1] - far * math.sin(d)), p[3]]
        return p
    draws = [i for i, (v, _) in enumerate(rows) if v in (skia.Path.kLine_Verb, skia.Path.kQuad_Verb, skia.Path.kCubic_Verb)]
    if late > 0:
        i = draws[0]; q = rows[i][1]; rows[i] = (rows[i][0], aim(split(q, at(q, late))[1][::-1], (q[1], q[0]))[::-1]); rows[0] = (rows[0][0], [rows[i][1][0]])
    if early > 0:
        i = draws[-1]; q = rows[i][1]; rows[i] = (rows[i][0], aim(split(q[::-1], at(q[::-1], early))[1][::-1], (q[-2], q[-1])))
    for v, q in rows:
        if v == skia.Path.kMove_Verb: out.moveTo(*q[0])
        elif v == skia.Path.kLine_Verb: out.lineTo(*q[1])
        elif v == skia.Path.kQuad_Verb: out.quadTo(*q[1], *q[2])
        elif v == skia.Path.kCubic_Verb: out.cubicTo(*q[1], *q[2], *q[3])
    return out


def draw(k, text, ease=1.0):
    """The strokes of a letter written in the commands above. ease: the share of the bold weight kept by every letter."""
    out, s, share, way = [], None, 1.0, None; toks = re.findall(r"[=~|^][A-Za-z]+|[A-Za-z]|-?[\d.]+(?:[+-][\d.]+(?=\s|$))?", text); i = 0; cur = (0, 0); n = 0; cuts = []

    def take(c):
        nonlocal i
        v = [_number(t, k.up) for t in toks[i:i + c]]; i += c; return v
    more = lambda: i < len(toks) and not re.match(r"[=~|^A-Za-z]", toks[i])
    at = lambda x, y: (k.x(x + getattr(k, "lean", 0) * (y - .06)), k.y(y))
    while i < len(toks):
        cmd = toks[i]; i += 1
        if cmd == "G":
            k = Grid(k)
        elif cmd == "I":
            k.lean, = take(1)
        elif cmd == "W":
            share, = take(1)
        elif cmd == "T":
            take(2 if toks[i + 1] != "M" and re.match(r"-?[\d.]", toks[i + 1]) else 1)
        elif cmd in "ENYQ":
            pass
        elif cmd == "A":
            take(4)
        elif cmd == "M":
            cur = tuple(take(2)); s = S(*at(*cur)); out.append(s)
        elif cmd in "Ll":
            old = at(*cur) if not isinstance(cur, complex) else (cur.real, cur.imag); cur = tuple(take(2)); s.L(*at(*cur)); way = (at(*cur)[0] - old[0], at(*cur)[1] - old[1])
        elif cmd == "R":
            x, y, r = take(3); assert toks[i] in "LR", text; c, e = complex(*at(x, y)), complex(*at(_number(toks[i + 1], k.up), _number(toks[i + 2], k.up)))
            p = complex(*(at(*cur) if not isinstance(cur, complex) else (cur.real, cur.imag))); r *= k.h; a = c + (p - c) / abs(p - c) * r; b = c + (e - c) / abs(e - c) * r
            s.L(a.real, a.imag); s.C(*[v for z in (a + (c - a) * .6, b + (c - b) * .6, b) for v in (z.real, z.imag)]); cur = b
        elif cmd in "Ss":
            v = [cur]
            while more(): v.append(tuple(take(2)))
            pts = [at(*c) for c in v]; to = None; cur = v[-1]
            if i < len(toks) and toks[i] == "l":
                e = at(_number(toks[i + 1], k.up), _number(toks[i + 2], k.up)); to = (e[0] - pts[-1][0], e[1] - pts[-1][1])
            for c in smooth(pts, way if cmd == "s" else None, to): s.C(*c)
            way = (c[4] - c[2], c[5] - c[3])
        elif cmd in "hv":
            a, b = cur; x, y = take(2); t = TURN
            p = (a + (x - a) * t, b, x, y - (y - b) * t) if cmd == "h" else (a, b + (y - b) * t, x - (x - a) * t, y)
            s.C(*at(*p[:2]), *at(*p[2:]), *at(x, y)); cur = (x, y); way = tuple(m - n for m, n in zip(at(x, y), at(*p[2:])))
        elif cmd == "C":
            v = take(6); s.C(*at(*v[:2]), *at(*v[2:4]), *at(*v[4:])); cur = (v[4], v[5])
        elif cmd == "Z":
            s.p.close()
        elif cmd in "be":
            v, = take(1); cuts.append((s, cmd, max(0, v) * k.h))
        elif cmd == "O":
            x, y, rx, ry = take(4); o = ring(k.x(x), k.y(y), rx * k.q, ry * k.h, k.P.n); lean = getattr(k, "lean", 0) * k.q / k.h
            if lean:
                m = skia.Matrix(); m.setAll(1, lean, -lean * k.y(.06), 0, 1, 0, 0, 0, 1); o.p.transform(m)
            out.append(o)
        elif cmd == "F":
            v = []
            while more(): v.append(at(*take(2)))
            out.append(Fill(v))
        elif cmd == "D":
            x, y = take(2); r = take(1)[0] if more() else 1; out.append(Dot(*at(x, y), k.dot * r))
        elif cmd[0] in "=~|^":
            x, y = take(2) if more() else (0, 0); sx = take(1)[0] if more() else 1; out += latin(k.P, k, cmd, x, y, sx)
        else:
            raise ValueError(f"{cmd} in {text}")
    for s, end, far in cuts:
        s.p = shorten(s.p, far * (end == "b"), far * (end == "e"))
    share *= ease
    if share < 1:
        for s in out:
            if not isinstance(s, Dot):
                s.wf = min(s.wf, (k.P.W - (1 - share) * k.up) / k.P.W)
    return out


REACH = 0.11                                               # how far a joining bar runs past the ink, in capital heights


def joined(k, text, right, left, ease):
    """A letter that joins at these sides: (its strokes, how many of them are the letter itself, the joined edges at the left and right)."""
    text = re.sub(r"\(([rinlafgm]) ([^)]*)\)", lambda m: m[2] if {"r": right, "i": not right, "l": left, "n": not left, "a": not right and not left, "f": right and not left, "g": left and not right, "m": left and right}[m[1]] else "", text)
    m = re.search(r"J ([-\d.]+) ([-\d.]+)(?: ([-\d.]+) ([-\d.]+)(?: ([-\d.]+) ([-\d.]+))?)?", text); own = draw(k, text.replace(m[0], ""), ease); n = len(own); g = Grid(k); v = [float(x) for x in m.groups() if x]; edges = v[4:]; v = v[:4]
    if re.search(r"\bE\b", text):                             # the line along the top is as thick in every letter
        own[0].wf = (k.P.W - (1 - ease) * k.up) / k.P.W
    if re.search(r"\bN\b", text):                             # a letter that starts left of its line: nothing joins it there
        left = False
    if re.search(r"\bY\b", text):                             # the same at the right: the sign that ends an Ogham line
        right = False
    b = [s.p.computeTightBounds() for s in own if not isinstance(s, Dot)]; room = 0.02 * k.P.cap if re.search(r"\bE\b", text) else (REACH + 0.06) * k.P.cap + max(0, 0.18 * k.P.cap - max(r.right() for r in b) + min(r.left() for r in b)) / 2; xl = min(r.left() for r in b) - room if left else None; xr = max(r.right() for r in b) + room if right else None
    if edges:
        xl = g.x(edges[0]) if left else None; xr = g.x(edges[1]) if right else None
    if right and re.search(r"\bQ\b", text):                   # a leg that runs under the letter before: the bar ends close to its join
        xr = g.x(v[-2]) + room
    for x, y, to in ((v[0], v[1], xl), (v[-2], v[-1], xr)):
        if to is not None:
            s = S(g.x(x), g.y(y)); s.L(to, g.y(y)); s.wf = own[0].wf if not isinstance(own[0], Dot) else 1; own.append(s)
    return own, n, xl, xr


class Mark(K):
    """x 0 is the middle of the letter below, y 0 the edge of its ink. One unit is the height of a capital."""

    def __init__(self, P): super().__init__(P, P.cap); self.q = self.h = P.cap; self.b = 0; self.dot = 0.5 * P.W * 1.18


def places(name, P, st, inside=None):
    """Where marks sit: over or under the middle of the letter, a little off its ink. left: beside its upper half. inside: where a mark inside the letter goes, as parts of
    its width and of the height of a capital; without it, the mark follows the letter at half its height."""
    import varstroke
    r = [s.p.computeTightBounds() if not isinstance(s, Dot) else skia.Rect.MakeLTRB(s.x - s.r, s.y - s.r, s.x + s.r, s.y + s.r) for s in st]; h = P.W / 2; gap = P.xh * 0.12
    high = [v for s in st if not isinstance(s, Dot) for m in [skia.PathMeasure(s.p, False)] for i in range(41) for v in [m.getPosTan(m.getLength() * i / 40)[0]] if v.y() > 0.5 * P.cap]
    mid = (min(b.left() for b in r) + max(b.right() for b in r)) / 2
    left, right = min(b.left() for b in r) - h, max(b.right() for b in r) + h
    return dict(right=(right + 2 * gap, 0.5 * P.cap), left=(min([v.x() for v in high] or [left + h]) - h - gap / 2, 0.61 * P.cap), mid=(left + inside[0] * (right - left), inside[1] * P.cap) if inside else (right + 3 * gap, 0.5 * P.cap), top=(mid, max(max(b.bottom() for b in r) + h, P.xh) + gap), bot=(mid, min(min(b.top() for b in r) - h, 0) - gap))


def lowered(P, st, keep=1):
    """A small letter to hang under another: its middle on x 0, its top edge at y 0, and strokes a little thinner than the big letter's. keep: the share of bold the dots keep."""
    r = [s.p.computeTightBounds() if not isinstance(s, Dot) else skia.Rect.MakeLTRB(s.x - s.r, s.y - s.r, s.x + s.r, s.y + s.r) for s in st]
    dx, dy = -(min(b.left() for b in r) + max(b.right() for b in r)) / 2, -max(b.bottom() for b in r) - P.W * 0.45; m = skia.Matrix(); m.setTranslate(dx, dy)
    for s in st:
        if isinstance(s, Dot):
            s.x += dx; s.y += dy; s.r *= 0.85 * (P.W - (1 - keep) * max(0, P.W - 72)) / P.W
        else:
            s.p.transform(m); s.wf *= 0.88
    return st


def alphabet(module, forms, small=None, words=None, spread=(1.25, 1.18), ease=0.66, depth=0, arms=(), pairs=None, bold=1.0, own=None, marks=None, high=1.0, wide=1.0, inside=None, always=(), stack=None, ltr=False, low=0.72):
    """Everything build_script.py needs from a script module, made from {code point: letter in the commands above}.

    small: {capital: small letter}, where the small letters are the capitals at a smaller size. high, wide: the letters' height and width, where 1 is a Latin capital. own: {capital: (letter, words)}, small letters with a shape of their own. words: one line for each form, in the same order.
    spread: side space of full-height and small letters. ease: the share of the bold weight kept by small letters. depth: how far below the line
    a letter counts for its spacing. marks: {code: ("top", "bot", "mid", "left" or "right", drawing, words)}, drawn around x 0 (1 = letter height), y 0 at the letter's edge. inside: {code: (x, y)}, see places(). bold: the share of the bold weight kept by full-height letters. arms: letters that never kern with the next one. pairs: kern(a, b), if not every pair of letters. A letter with J in its drawing joins its neighbours in right-to-left text, or with ltr in left-to-right text (Mongolian, lying down); always: joining bars that have no free form.
    stack: (joining sign, letters, size): a letter after the joining sign stands small under the letter before it, as in most scripts that come from Brahmi. A fourth item {code: letter in the commands above} gives
    small letters a shape of their own. low: the share of bold they keep, of what the full letters keep: less where gaps would close."""
    small = small or {}; own = own or {}; little = {v: k for k, v in small.items()}; letters = {}
    size = lambda P: P.cap * 0.62 + P.xh * 0.21             # small letters: a little above x-height, so that hooks and bars stay open
    for u, text in forms.items():
        letters[f"uni{u:04X}"] = (u, lambda P, t=text: (draw(K(P, P.cap * high, wide), t, bold), {}))
        if u in small:
            letters[f"uni{small[u]:04X}"] = (small[u], lambda P, t=own.get(u, (text,))[0]: (draw(K(P, size(P)), t, ease), {}))
    bodies, code = {}, {n: u for n, (u, _) in letters.items()}
    for u, text in forms.items():
        for end, (r, l) in dict([("", (False, False)), (".fina", (True, False)), (".medi", (True, True)), (".init", (False, True))]).items() if "J " in text else ():
            r, l = (l, r) if ltr else (r, l)
            if end and u in always:
                continue
            name = f"uni{u:04X}{end}"; r, l = (True, True) if u in always else (r, l); code[name] = u; bodies[name] = lambda P, t=text, r=r, l=l: joined(K(P, P.cap * high, wide), t, r, l, bold)

            def form(P, name=name):
                st, n, xl, xr = bodies[name](P); return st, dict(seated(name, P, st[:n]), xl=xl, xr=xr)
            letters[name] = (u if not end else None, form)
    signs = {f"uni{u:04X}": (u, side, lambda P, t=text: draw(Mark(P), t, 0.8)) for u, (side, text, _) in (marks or {}).items()}
    if stack:                                               # small letters below: marks without a code of their own
        joiner, below, scale, own_low = (*stack, {})[:4]
        for u in below:
            signs[f"uni{u:04X}.low"] = (None, "low", lambda P, t=own_low.get(u, forms[u]): lowered(P, draw(K(P, P.cap * high * scale, wide), t, bold * low), 1 if low == 0.72 else low))
        rule = f"feature blwf {{\n" + "".join(f" sub uni{joiner:04X} uni{u:04X} by uni{u:04X}.low;\n" for u in below) + "} blwf;\n"
    tuck = {u: (float(m[1]), float(m[2] or 0)) for u, t in forms.items() for m in [re.search(r"\bT (-?[\d.]+)(?: (-?[\d.]+))?", t)] if m}
    seats = {u: [float(v) for v in m.groups()] for u, t in forms.items() for m in re.finditer(r"(?:^|\s)A" + r" (-?[\d.]+)" * 4, t)}      # the last one counts

    def seated(name, P, st):
        out = places(name, P, st, (inside or {}).get(code[name])); g = Grid(K(P, P.cap * high, wide)); far = P.W / 2 + P.xh * 0.12
        if code[name] in seats and name in letters:
            a, b, c, d = seats[code[name]]; out.update(top=(g.x(a), g.y(b) + far), bot=(g.x(c), g.y(d) - far))
        out["low"] = out["bot"]
        return out
    module.update(
        LETTERS=letters, MARKS=signs, COMPOSED={}, SIDES={}, KERNED=[u for u in (*forms, *little) if u not in tuck], TUCK={f"uni{u:04X}": v for u, v in tuck.items()}, height=lambda P: P.xh, anchors=lambda name, P, st, given: seated(name, P, st) if marks else {},
        zone=lambda name, P: (((-depth * P.cap, P.cap * high), spread[0]) if code[name] not in little else ((-depth * size(P), size(P)), spread[1])),
        kerned=lambda a, b: a not in arms and (pairs(a, b) if pairs else b in little or a not in little))      # no capital follows a small letter
    if bodies:                                              # letters that join: their forms are chosen by the font as you type
        plain = {n: f for n, (_, f) in letters.items() if n not in bodies}
        for n, f in plain.items():
            letters[n] = (code[n], lambda P, n=n, f=f: (f(P)[0], dict(places(n, P, f(P)[0]), xl=None, xr=None)))
        module.update(BARE={n: n for n in bodies}, WIDE={"-"}, GROUPS={}, KERN_TO=None, kern_group=lambda name: None, bare=lambda name, P: (lambda b: b[0][:b[1]])(bodies[name](P)) if name in bodies else plain[name](P)[0],
                      FEATURES="".join(f"feature {t} {{\n" + "".join(f" sub {n[:-5]} by {n};\n" for n in bodies if n.endswith("." + t)) + f"}} {t};\n" for t in ("init", "medi", "fina") if any(n.endswith("." + t) for n in bodies)))
    if stack:
        module["FEATURES"] = module.get("FEATURES", "") + rule
    if marks and words:
        words = words.strip() + "\n" + "\n".join(w for _, _, w in marks.values()); forms = {**forms, **{u: 0 for u in marks}}
    if words:
        lines = words.strip().split("\n"); assert len(lines) == len(forms), (len(lines), len(forms))
        module["WORDS"] = dict(zip(forms, lines)); module["WORDS"].update({v: own[k][1] if k in own and own[k][1].startswith("the small letter") else f"the small letter: the same shape as {chr(k)}, smaller" + (own[k][1] if k in own else "") for k, v in small.items()})


def table(text):
    """{code: letter} and the words, from lines of "code / letter in the commands above / plain words"."""
    rows = [[c.strip() for c in line.split(" / ")] for line in text.strip().split("\n")]
    return {int(c, 16): t for c, t, _ in rows}, "\n".join(w for _, _, w in rows)
