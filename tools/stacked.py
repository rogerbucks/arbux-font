"""Scripts whose signs and small second letters stand over, under and around a letter: Burmese, Khmer and Tibetan.

Every drawing is a line of text in the commands of tools/alphabet.py, read off a grid where 1 is the height of a normal letter with its strokes, y 0 is the
line and x 0 the left edge (a stroke is 0.12 thick, so centre lines of a normal letter run from .06 to .94). Signs are drawn at the height where they belong,
around x 0, which is laid on a seat of the letter. One more command:
    E cx cy rx ry a b    an arc of a ring, from angle a to angle b in degrees (0 is right, 90 is up); e: the same, going on from the stroke before
A row of the table: name / seats and settings / drawing / plain words. A name is a code point, or a form with no code of its own (1014.alt, 1000.s).
Seats and settings, as key=value: t, b, m: x of the seat for signs above, signs below and second letters (or x,y to move the sign up or down as well).
    l, r: where the letter's space begins and ends, for signs that reach over a neighbour. free: how many of the last strokes reach over a neighbour.
    k: the kind of sign, top, bot or mid; without k it is a letter that takes room of its own. nt, nb, nm: seats that a sign offers to the next sign.
"""
import math, re
import hanging as hg
from alphabet import draw as strokes
from skeleton import Dot


def arcs(text):
    """E and e written out as cubic curves."""
    def one(m):
        go, *v = m.groups(); cx, cy, rx, ry, a, b = map(float, v); n = max(1, math.ceil(abs(b - a) / 90 - 1e-6)); d = math.radians(b - a) / n; k = 4 / 3 * math.tan(d / 4); t = math.radians(a); f = lambda *p: " ".join(f"{x:.3f}" for x in p)
        out = [] if go == "e" else ["M " + f(cx + rx * math.cos(t), cy + ry * math.sin(t))]
        for _ in range(n):
            u = t + d; c, s, c2, s2 = math.cos(t), math.sin(t), math.cos(u), math.sin(u); t = u
            out.append("C " + f(cx + rx * (c - k * s), cy + ry * (s + k * c), cx + rx * (c2 + k * s2), cy + ry * (s2 - k * c2), cx + rx * c2, cy + ry * s2))
        return " ".join(out)
    return re.sub(r"\b([Ee]) " + " ".join([r"(-?[\d.]+)"] * 6), one, text)


class K:
    """h: how far the centre line runs up in a normal letter. q: unit of width. x and y read the grid."""
    high, wide, pad, deep = 0.30, 1.0, -0.04, 0                      # pad: side space, against that of Arbux Sans; deep: how much further tails reach down in bold

    def __init__(self, P, kind=None):
        self.P = P; self.kind = kind; self.up = max(0, P.W - 72); self.top = self.T = P.xh + self.high * (P.cap - P.xh); self.h = (self.top - P.W) / 0.88; self.w = P.W / 2
        self.q = (self.h * 0.985 + 0.95 * self.up) * self.wide; self.dot = 0.5 * P.W * 1.18

    def x(self, v): return v * self.q

    def y(self, v):
        """Signs keep their distance from the letter when the strokes grow: above, heights count up from its top edge, and below, down from the line."""
        if self.kind == "top": return self.T + self.w + (v - 1.06) * self.h
        if self.kind and v <= 0: return (v + 0.06) * self.h - self.w
        return self.w + (v - 0.06) * self.h - self.deep * self.up * min(1, max(0, -v / 0.3))


def rows(text):
    """{name: (code or None, settings, drawing, words)}."""
    out = {}
    for line in text.strip().split("\n"):
        if not line.strip() or line.startswith("#"):
            continue
        name, keys, art, words = [c.strip() for c in line.split(" / ")]; keys = dict(k.split("=") for k in keys.split() if k != "-")
        u = int(name, 16) if re.fullmatch(r"[0-9A-F]{4,5}", name) else None; assert name not in out, name; out[name] = (u, keys, art, words)
    return out


def glyph(name): return name if not re.match(r"[0-9A-F]{4,5}(\b|_)", name) else ("uni" if len(re.match(r"[0-9A-F]+", name)[0]) == 4 else "u") + name


def point(v): x, _, y = v.partition(","); return float(x), float(y or 0)


def fill(module, table, seats, K, pieces=None, light=0.62):
    """Everything build_script.py needs. seats(name, keys, width) gives {"top": (x, y), "bot": .., "mid": ..} for letters that do not name their own.
    pieces: {name: drawing} that a drawing may use as <name dx dy sx sy>. light: the share of the bold stroke that signs keep."""
    letters, marks, words, nexts = {}, {}, {}, {}; pieces = pieces or {}

    def expand(t):
        def one(m):
            n, *v = m[1].split(); dx, dy, sx, sy = [float(a) for a in v] + [0, 0, 1, 1][len(v):]; o, c, i = [], "", 0
            for tok in re.sub(r"\bW [\d.]+ ?", "", arcs(expand(pieces.get(n) or table[n][2]))).split():
                if tok.isalpha():
                    c, i = tok, 0; o.append(tok); continue
                a = 0 if c in "WDR" and (c == "W" or i > 1) else float(tok); o.append(tok if c in "W" or c in "DR" and i > 1 else f"{a * (abs(sx) if i % 2 == 0 else abs(sy)):g}" if c == "O" and i > 1 else f"{round(dx + sx * a if i % 2 == 0 else dy + sy * a, 6):g}"); i += 1
            return " ".join(o)
        return arcs(re.sub(r"<([^>]*)>", one, t))

    for name, (u, keys, art, text) in table.items():
        art = expand(art); g = glyph(name); kind = keys.get("k")
        if u is not None:
            words[u] = text
        if kind:
            marks[g] = (u, kind, lambda P, a=art, kind=kind: strokes(K(P, kind), a, light)); nexts[g] = {c: point(keys[s]) for s, c in (("nt", "top"), ("nb", "bot"), ("nm", "mid")) if s in keys}
            continue
        xs = [float(v) for v in re.findall(r"[MLC] (?:-?[\d.]+ -?[\d.]+ -?[\d.]+ -?[\d.]+ )?(-?[\d.]+)", art)] + [v for m in re.finditer(r"O (-?[\d.]+) -?[\d.]+ (-?[\d.]+)", art) for v in (float(m[1]) + float(m[2]), float(m[1]) - float(m[2]))]
        at = {**seats(name, keys, max(xs) if xs else 0), **{c: point(keys[s]) for s, c in (("t", "top"), ("b", "bot"), ("m", "mid")) if s in keys}}

        def fn(P, a=art, keys=keys, at=at):
            k = K(P); given = dict(nohead=1, pad=float(keys.get("pad", k.pad)), seat=at, free=int(keys.get("free", 0)))
            given.update({t: k.x(float(keys[s])) / k.q for s, t in (("l", "lx"), ("r", "rx")) if s in keys}); return strokes(k, a), given
        letters[g] = (u, fn)
    module.update(LETTERS=letters, MARKS=marks, COMPOSED={}, WORDS=words, NEXT=nexts, K=K, hg=hg, height=lambda P: K(P).T, anchors=None, SIDES=1.0,
                  hang=lambda k, st, given: {c: (k.x(x), y * k.h) for c, (x, y) in given["seat"].items()}, mark_code=lambda at, box, p: mark_code(marks, nexts, K(p), at))


def mark_code(marks, nexts, k, at):
    """GPOS: every sign stands on the seat of its kind; a sign may offer seats to the next one."""
    pt = lambda x, y: f"<anchor {round(x)} {round(y)}>"; used = sorted({c for _, c, _ in marks.values()})
    L = [f"markClass {n} {pt(0, 0)} @{c};" for n, (_, c, _) in marks.items()] + ["feature mark {"]
    L += [f" pos base {n} " + " ".join(f"{pt(*a[c])} mark @{c}" for c in used if c in a) + ";" for n, a in at.items() if any(c in a for c in used)] + ["} mark;"]
    if any(nexts.values()):
        L.append("feature mkmk {")
        for c in sorted(used, key=lambda c: c != "mid"):         # the joined letters first, so that a vowel below hangs from where they end up
            ns = [n for n in marks if c in nexts[n]]
            if ns:
                near = sorted({*ns, *(n for n, (_, d, _) in marks.items() if d == c)})
                L += [f" lookup NEXT_{c} {{", f"  lookupflag UseMarkFilteringSet [{' '.join(near)}];", *(f"  pos mark {n} {pt(k.x(nexts[n][c][0]), nexts[n][c][1] * k.h)} mark @{c};" for n in ns), f" }} NEXT_{c};"]
        L.append("} mkmk;")
    return "\n".join(L) + "\n"
