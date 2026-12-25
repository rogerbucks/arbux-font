"""Letters written as short lines of text: the smaller overseas scripts (script_cherokee.py and others).

A letter is a string of commands in letter units. y is 0 on the baseline and 1 at the letter's full height, both on the centre line of the
stroke. x is 0 at the left edge, in units of K.q (about 0.88 of the height).
    M x y            a new stroke starts here
    L x y            a straight line
    h x y            a quarter turn that leaves level and arrives upright
    v x y            a quarter turn that leaves upright and arrives level
    C a b c d x y    a free curve
    Z                closes the stroke into a ring
    O x y rx ry      a ring
    D x y [r]        a dot (r: size against the normal dot)
    =NAME x y [s]    a letter of Arbux Sans, moved by x, y and scaled by s sideways
    ~NAME |NAME ^NAME   the same letter turned half round, mirrored left to right, or flipped upside down
G at the start: x and y are read off a grid instead, where 1 is the letter's full height with its strokes (a stroke is 0.12 thick, so y runs .06 to .94).
A number can carry its change in bold: .5+2 is 0.5, and 0.5 + 0.002 per unit of extra stroke. W .8 at the start: dense letters keep 80% of the
stroke that bold adds. I .15 after G: the letter leans, .15 to the right at its top.
"""
import copy, re
import skia
from glyphs import G
from skeleton import S, Dot, ring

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


def draw(k, text, ease=1.0):
    """The strokes of a letter written in the commands above. ease: the share of the bold weight kept by every letter."""
    out, s, share = [], None, 1.0; toks = re.findall(r"[=~|^][A-Za-z]+|[A-Za-z]|-?[\d.]+(?:[+-][\d.]+(?=\s|$))?", text); i = 0; cur = (0, 0); n = 0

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
        elif cmd == "M":
            cur = tuple(take(2)); s = S(*at(*cur)); out.append(s)
        elif cmd == "L":
            cur = tuple(take(2)); s.L(*at(*cur))
        elif cmd in "hv":
            a, b = cur; x, y = take(2); t = TURN
            p = (a + (x - a) * t, b, x, y - (y - b) * t) if cmd == "h" else (a, b + (y - b) * t, x - (x - a) * t, y)
            s.C(*at(*p[:2]), *at(*p[2:]), *at(x, y)); cur = (x, y)
        elif cmd == "C":
            v = take(6); s.C(*at(*v[:2]), *at(*v[2:4]), *at(*v[4:])); cur = (v[4], v[5])
        elif cmd == "Z":
            s.p.close()
        elif cmd == "O":
            x, y, rx, ry = take(4); o = ring(k.x(x), k.y(y), rx * k.q, ry * k.h, k.P.n); lean = getattr(k, "lean", 0) * k.q / k.h
            if lean:
                m = skia.Matrix(); m.setAll(1, lean, -lean * k.y(.06), 0, 1, 0, 0, 0, 1); o.p.transform(m)
            out.append(o)
        elif cmd == "D":
            x, y = take(2); r = take(1)[0] if more() else 1; out.append(Dot(*at(x, y), k.dot * r))
        elif cmd[0] in "=~|^":
            x, y = take(2) if more() else (0, 0); sx = take(1)[0] if more() else 1; out += latin(k.P, k, cmd, x, y, sx)
        else:
            raise ValueError(f"{cmd} in {text}")
    share *= ease
    if share < 1:
        for s in out:
            if not isinstance(s, Dot):
                s.wf = min(s.wf, (k.P.W - (1 - share) * k.up) / k.P.W)
    return out


class Mark(K):
    """x 0 is the middle of the letter below, y 0 the edge of its ink. One unit is the height of a capital."""

    def __init__(self, P): super().__init__(P, P.cap); self.q = self.h = P.cap; self.b = 0; self.dot = 0.5 * P.W * 1.18


def places(name, P, st, inside=None):
    """Where marks sit: over or under the middle of the letter, a little off its ink. inside: where a mark inside the letter goes, as parts of
    its width and of the height of a capital; without it, the mark follows the letter at half its height."""
    import varstroke
    r = [s.p.computeTightBounds() if not isinstance(s, Dot) else skia.Rect.MakeLTRB(s.x - s.r, s.y - s.r, s.x + s.r, s.y + s.r) for s in st]; h = P.W / 2; gap = P.xh * 0.12
    mid = (min(b.left() for b in r) + max(b.right() for b in r)) / 2
    left, right = min(b.left() for b in r) - h, max(b.right() for b in r) + h
    return dict(mid=(left + inside[0] * (right - left), inside[1] * P.cap) if inside else (right + 3 * gap, 0.5 * P.cap), top=(mid, max(max(b.bottom() for b in r) + h, P.xh) + gap), bot=(mid, min(min(b.top() for b in r) - h, 0) - gap))


def alphabet(module, forms, small=None, words=None, spread=(1.25, 1.18), ease=0.66, depth=0, arms=(), pairs=None, bold=1.0, own=None, marks=None, high=1.0, wide=1.0, inside=None):
    """Everything build_script.py needs from a script module, made from {code point: letter in the commands above}.

    small: {capital: small letter}, where the small letters are the capitals at a smaller size. high, wide: the letters' height and width, where 1 is a Latin capital. own: {capital: (letter, words)}, small letters with a shape of their own. words: one line for each form, in the same order.
    spread: side space of full-height and small letters. ease: the share of the bold weight kept by small letters. depth: how far below the line
    a letter counts for its spacing. marks: {code: ("top", "bot" or "mid", drawing, words)}, drawn around x 0 (1 = letter height), y 0 at the letter's edge. inside: {code: (x, y)}, see places(). bold: the share of the bold weight kept by full-height letters. arms: letters that never kern with the next one. pairs: kern(a, b), if not every pair of letters."""
    small = small or {}; own = own or {}; little = {v: k for k, v in small.items()}; letters = {}
    size = lambda P: P.cap * 0.62 + P.xh * 0.21             # small letters: a little above x-height, so that hooks and bars stay open
    for u, text in forms.items():
        letters[f"uni{u:04X}"] = (u, lambda P, t=text: (draw(K(P, P.cap * high, wide), t, bold), {}))
        if u in small:
            letters[f"uni{small[u]:04X}"] = (small[u], lambda P, t=own.get(u, (text,))[0]: (draw(K(P, size(P)), t, ease), {}))
    signs = {f"uni{u:04X}": (u, side, lambda P, t=text: draw(Mark(P), t, 0.8)) for u, (side, text, _) in (marks or {}).items()}
    module.update(
        LETTERS=letters, MARKS=signs, COMPOSED={}, SIDES={}, KERNED=[*forms, *little], height=lambda P: P.xh, anchors=lambda name, P, st, given: places(name, P, st, (inside or {}).get(letters[name][0])) if marks else {},
        zone=lambda name, P: (((-depth * P.cap, P.cap * high), spread[0]) if letters[name][0] not in little else ((-depth * size(P), size(P)), spread[1])),
        kerned=lambda a, b: a not in arms and (pairs(a, b) if pairs else b in little or a not in little))      # no capital follows a small letter
    if marks and words:
        words = words.strip() + "\n" + "\n".join(w for _, _, w in marks.values()); forms = {**forms, **{u: 0 for u in marks}}
    if words:
        lines = words.strip().split("\n"); assert len(lines) == len(forms), (len(lines), len(forms))
        module["WORDS"] = dict(zip(forms, lines)); module["WORDS"].update({v: own[k][1] if k in own and own[k][1].startswith("the small letter") else f"the small letter: the same shape as {chr(k)}, smaller" + (own[k][1] if k in own else "") for k, v in small.items()})


def table(text):
    """{code: letter} and the words, from lines of "code / letter in the commands above / plain words"."""
    rows = [[c.strip() for c in line.split(" / ")] for line in text.strip().split("\n")]
    return {int(c, 16): t for c, t, _ in rows}, "\n".join(w for _, _, w in rows)
