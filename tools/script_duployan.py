"""Arbux Duployan: original drawings for Duployan shorthand, used for French, Chinook Jargon, Romanian and English. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/duployan.txt. What every sign must look like: docs/scripts/duployan.txt.
The letters of a word join into one line, each beginning where the last one ended. Lines and arcs keep their direction. Circles, hooks and small
quarter arcs turn: a circle lies outside a corner and inside a curve, a hook goes on in the direction of the stroke before it.
"""
import math
from signs import HERE, load_once, parts, samples, sign_script, strokes

SCRIPT = dict(tag="dupl", name="Duployan")
GALLERY = ("Europe and the Caucasus", "A French shorthand of 1860, also used for Chinook Jargon in Canada. The letters of a word join into one line, and circles and hooks turn to fit", None)
METRICS = (1320, -560)
OPT = dict(width=(0.95, 0.7))
FORMS = sign_script(globals(), "duployan", side=0.9, over=(0x1BC9E,), **OPT)
JOINERS = (*range(0x1BCA0, 0x1BCA4), "over", "step.down", "step.up")      # overlap (2), step down, step up: nothing to see. In a word the rules put the named ones in their place
ABOUT = "Duployan is a shorthand: letters are dots, lines, arcs and circles, and their size and direction tell them apart."
_l, _words = samples(FORMS, skip=(0x1BC9E,))
QA = dict(code="Dupl", codes='1BC00-1BC6A 1BC70-1BC7C 1BC80-1BC88 1BC90-1BC99 1BC9C-1BC9F', scale=(0, 700), ocr=None, letters=_l, words=_words, ref=_l[2], trusted=["npm/noto-sans-duployan"], pointed=_words)

LETTERS, SIDES, _seats = (globals()[k] for k in ("LETTERS", "SIDES", "anchors"))      # made by sign_script

# Joining. Directions are in degrees, anticlockwise from "to the right". sense: +1 turns anticlockwise, -1 clockwise, 0 a straight line; +2 and -2: a circle; +3 and -3: a hook.
WAYS = (0, 45, 60, 90, 120, 180, 225, 240, 270, 300)
RINGS = {0x1BC41: (17, 78, 17), 0x1BC42: (17, 78, 17), 0x1BC43: (22, 73, 22), 0x1BC44: (27, 68, 27), 0x1BC45: (33, 62, 33), 0x1BC56: (27, 68, 27), 0x1BC5A: (30, 65, 30), 0x1BC5B: (29, 66, 29),
         0x1BC5C: (36, 59, 36), 0x1BC5D: (36, 59, 36), 0x1BC5E: (36, 59, 36), 0x1BC5F: (36, 59, 36), 0x1BC60: (38, 57, 38)}      # circles: middle and radius
LENSES = {0x1BC57: (26, 66, 36), 0x1BC58: (28, 64, 39.6), 0x1BC59: (26, 66, 36)}                                       # long rings, drawn at 48 degrees; half their length
HOOKS = {0x1BC46: 1, 0x1BC47: -1, 0x1BC4C: -1, 0x1BC4D: -1, 0x1BC4E: -1}      # half circles: +1 goes the way of the curve beside it, -1 the other way
QUARTERS = {0x1BC51: 1, 0x1BC53: 1, 0x1BC64: 1, 0x1BC65: -1, 0x1BC69: 1}
BACK = {0x1BC05, 0x1BC0A, 0x1BC0F, 0x1BC14, 0x1BC15, 0x1BC34, 0x1BC35, 0x1BC38, 0x1BC39, 0x1BC3A, 0x1BC4F, 0x1BC52, 0x1BC62, 0x1BC66}      # written from the last point of the drawing to the first
SECANTS = tuple(range(0x1BC70, 0x1BC78))                    # a line through the stroke before it; on their own they show that stroke as dots
JOINING = [*range(0x1BC02, 0x1BC6B), 0x1BC79, 0x1BC7A, 0x1BC7B, 0x1BC7C]
TURNING = [*RINGS, *LENSES, *HOOKS, *QUARTERS]
FIXED = [u for u in JOINING if u not in TURNING]
_signs, _pieces = load_once("duployan"); N = "uni{:04X}".format
near = lambda a: min(WAYS, key=lambda w: abs((a - w + 180) % 360 - 180))
turn = lambda a, b: (b - a + 180) % 360 - 180               # from direction a to direction b, -180 to 179
PLACE = {}                                                  # glyph: (where it begins, where it ends), in the drawing's own points; None: no neighbour there
STATE = {}                                                  # glyph: (direction at the start, sense there, direction at the end, sense there)


REACH = {}                                                  # glyph: its left and right edge


def _way(a, b): return near(math.degrees(math.atan2(a[1] - b[1], b[0] - a[0])))


def _read(u):
    """Begin and end of the first stroke of a drawing, and its directions there."""
    p = []
    for c, pts, _ in parts(_signs[u][0], _pieces):
        if c == "M" and p: break
        if c in "MLC": p += pts
    p = [q for i, q in enumerate(p) if not i or q != p[i - 1]]
    if u in BACK: p.reverse()
    a, b = _way(p[0], p[1]), _way(p[-2], p[-1]); bend = lambda i: (lambda v: (v > .5) - (v < -.5))(-((p[i + 1][0] - p[i][0]) * (p[i + 2][1] - p[i + 1][1]) - (p[i + 1][1] - p[i][1]) * (p[i + 2][0] - p[i + 1][0]))) if len(p) > 2 else 0
    return p[0], p[-1], (a, bend(0), b, bend(len(p) - 3) if len(p) > 2 else 0)


def _reach(text):
    """How far a drawing reaches to the left and to the right."""
    xs = [x + d for c, pts, e in parts(text, _pieces) for x, _ in pts for d in ((-max(e[:2]), max(e[:2])) if c == "O" else (0,))]; return min(xs), max(xs)


def _add(name, text, begin, end, state):
    """A form without a code: its drawing, its two ends and its directions."""
    prims = parts(text, _pieces)
    LETTERS[name] = (None, lambda P: (strokes(P, prims, **OPT), {})); REACH[name] = _reach(text); SIDES[name] = .9; PLACE[name] = (begin, end); STATE[name] = state


def _moved(u, x, y, a, flip):
    """The drawing turned by a degrees round x y, and mirrored if flip; and what that does to a point."""
    s = -1 if flip else 1; t = math.radians(a); f = lambda px, py: (px * s * math.cos(t) - py * math.sin(t), px * s * math.sin(t) + py * math.cos(t)); m = f(x, y)
    return f"<{u:X} {x - m[0]:.2f} {y - m[1]:.2f} {s} 1 {a:.1f}>", lambda p: (x - m[0] + f(*p)[0], y - m[1] + f(*p)[1])


for _u in FIXED:
    PLACE[N(_u)], STATE[N(_u)] = (lambda r: (r[:2], r[2]))(_read(_u)); REACH[N(_u)] = _reach(_signs[_u][0])
for _u in SECANTS:                                          # without the dots
    _t = _signs[_u][0].split(" D ")[0]; _p = [q for _, pts, _ in parts(_t, _pieces) for q in pts]; _y = 95 if _u < 0x1BC76 else (_p[0][1] + _p[1][1]) / 2
    _add(f"{N(_u)}.thru", _t, None, None, None); PLACE[f"{N(_u)}.thru"] = (({0x1BC70: 78, 0x1BC71: 56, 0x1BC72: 34}.get(_u, 0), 60 if _u < 0x1BC73 else _y), None)
THICK = [u for u in FIXED if u <= 0x1BC40]
for _u in THICK:                                            # followed by the thick letter selector
    _p, _s = PLACE[N(_u)], STATE[N(_u)]; _prims = parts(_signs[_u][0], _pieces); SIDES[f"{N(_u)}.thick"] = .9; PLACE[f"{N(_u)}.thick"], STATE[f"{N(_u)}.thick"] = _p, _s; REACH[f"{N(_u)}.thick"] = REACH[N(_u)]
    LETTERS[f"{N(_u)}.thick"] = (None, lambda P, t=_prims: ([setattr(s, "wf", s.wf * 1.8) or s if hasattr(s, "wf") else s for s in strokes(P, t, **OPT)], {}))


def rings_sense(a, sa, b, sb):
    """A circle lies outside the corner of its neighbours. Where they run straight on or straight back, it lies inside a curve, or to the left."""
    if abs(sa) > 1: return -1 if sa > 0 else 1              # after a circle or a hook: on the other side of the line
    t = turn(a, b) if a is not None and b is not None else 0
    return (-1 if t > 0 else 1) if 20 < abs(t) < (140 if sa or sb else 175) else sa or sb // (abs(sb) or 1) or 1


def _build():
    ins = sorted({(s[2], s[3]) for s in STATE.values() if s} | {(w, s) for w in WAYS for s in (-3, -2, -1, 1, 2, 3)}); outs = sorted({s[:2] for s in STATE.values() if s}); rules = {}
    lit = lambda a: "x" if a is None else str(a)

    def form(u, a, b, sense):
        """The form of a turning letter that arrives in direction a and leaves in direction b."""
        name = f"{N(u)}.{lit(a)}{'l' if sense > 0 else 'r'}" + (lit(b) if u in RINGS else ""); c = a if a is not None else b
        if u in HOOKS or u in QUARTERS:
            if a is None: c = near(b - 180 if u in HOOKS else b - 90 * sense); name = f"{N(u)}.{c}{'l' if sense > 0 else 'r'}"
            if name in PLACE: return name
            p0, p1, (d, s, _, _) = _read(u); (x, y) = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2); flip = s != sense
            # turned clockwise by the angle from where the drawing starts out (mirrored: from the mirrored start) to where this one does
            text, at = _moved(u, x, y, -turn((180 - d) % 360 if flip else d, c), flip); _add(name, text, at(p0), at(p1), (c, sense, near(c + sense * (180 if u in HOOKS else 90)), 3 * sense if u in HOOKS else sense)); return name
        if name in PLACE: return name
        if u in LENSES:
            x, y, r = LENSES[u]; text, at = _moved(u, x, y, -(c - 48 - 90), False); t = math.radians(c); k = sense * 13 * (1.1 if u == 0x1BC58 else 1); p = (x + k * math.sin(t), y + k * math.cos(t))
            text, at = _moved(u, x, y, -(c - 48), False); _add(name, text, p, p, (c, 2 * sense, c, 2 * sense)); return name
        x, y, r = RINGS[u]; p = [(x + sense * r * math.sin(math.radians(w)), y + sense * r * math.cos(math.radians(w))) if w is not None else None for w in (a, b)]
        _add(name, f"<{u:X}>", p[0], p[1] or p[0], (a, 2 * sense, b if b is not None else a, 2 * sense)); return name

    for u in TURNING:
        for a, sa in ins:
            for b, sb in [(None, 0), *outs]:
                if u in RINGS or u in LENSES: rules.setdefault(((a, sa), (b, sb) if b is not None else None), {})[N(u)] = form(u, a, b, rings_sense(a, sa, b, sb))
            if u in HOOKS and sa in (-2, 2):                # beside the circle, not on top of it: one hook goes on, the other goes back
                rules.setdefault(((a, sa), None), {})[N(u)] = form(u, near(a + 180), None, sa // 2) if HOOKS[u] > 0 else form(u, a, None, -sa // 2)
            elif u in HOOKS and abs(sa) == 3 and HOOKS[u] > 0: continue      # two hooks the same way would close to a circle, another letter: they stay apart
            elif u in HOOKS or u in QUARTERS: rules.setdefault(((a, sa), None), {})[N(u)] = form(u, a, None, (max(-1, min(1, sa)) or 1) * {**HOOKS, **QUARTERS}[u])
        for b, sb in outs:
            if u in HOOKS: s = (sb or -1) * HOOKS[u]
            elif u in QUARTERS: s = (sb or -1) * QUARTERS[u]
            else: s = rings_sense(None, 0, b, sb)
            rules.setdefault((None, (b, sb)), {})[N(u)] = form(u, None, b, s)
        rules.setdefault((None, "turning"), {})[N(u)] = form(u, None, 0, HOOKS.get(u) or QUARTERS.get(u) or 1)      # a word that begins with two of them
    return rules


def _features(rules):
    L, seen, code = [], {}, []; cls = lambda ns: "[" + " ".join(sorted(ns)) + "]"
    for u in (N(u) for u in THICK): code.append(f"  sub {u} uni1BC9D by {u}.thick;")
    L += ["lookup THICK {", *code, "} THICK;"]
    after, before = {}, {}
    for n, s in STATE.items():
        if s: after.setdefault((s[2], s[3]), []).append(n)
    for n in [*map(N, FIXED), *(f"{N(u)}.thick" for u in THICK)]: before.setdefault(STATE[n][:2], []).append(n)
    L += [f"@AFTER{i} = {cls(v)};" for i, v in enumerate(after.values())] + [f"@BEFORE{i} = {cls(v)};" for i, v in enumerate(before.values())]
    A = {k: f"@AFTER{i}" for i, k in enumerate(after)}; B = {k: f"@BEFORE{i}" for i, k in enumerate(before)}; body = []
    for (a, b), m in sorted(rules.items(), key=lambda r: (r[0][0] is None, r[0][1] in (None, 'turning'), str(r[0]))):      # both neighbours first, then one
        if (a and a not in A) or not m: continue
        k = tuple(sorted(m.items()))
        if k not in seen: seen[k] = f"TURN{len(seen)}"; L += [f"lookup {seen[k]} {{", *(f"  sub {x} by {y};" for x, y in k), f"}} {seen[k]};"]
        body.append(f"  sub {A[a] if a else ''} {cls(m)}' lookup {seen[k]} {'@TURNING' if b == 'turning' else B[b] if b else ''};")
    joined = cls(n for n, s in STATE.items() if s)
    L += [f"@JOINED = {joined};", f"@TURNING = {cls(map(N, TURNING))};", "lookup STEP {", "  sub uni1BCA2 by step.down;", "  sub uni1BCA3 by step.up;", "  sub uni1BCA0 by over;", "  sub uni1BCA1 by over;", "} STEP;",
          "lookup THRU {", *(f"  sub {N(u)} by {N(u)}.thru;" for u in SECANTS), "} THRU;", "feature rlig {", " lookup THICK;", " lookup JOIN {", *body, " } JOIN;",
          " lookup BESIDE {", f"  sub @JOINED {cls(map(N, SECANTS))}' lookup THRU;", "  sub @JOINED [uni1BCA0 uni1BCA1 uni1BCA2 uni1BCA3]' lookup STEP @JOINED;", " } BESIDE;", "} rlig;"]
    return "\n".join(L) + "\n"


FEATURES = _features(_build())


def anchors(name, P, st, given):
    out = {}; H, q = P.cap, P.cap / 100
    if name in PLACE:
        out |= {k: (p[0] * q, H - p[1] * q) for k, p in zip(("begin", "end"), PLACE[name]) if p}
    return _seats(name, P, st, given) | out


def _room():
    """Rules that move a word aside. It is as wide as from its first to its last letter, but may reach further left than its first one and further right than its last one.
    Two neighbours are looked at. In steps of 36 points of the drawing: {(first letter, those after it): points}, and the same back from the last letter."""
    step, kinds = 36, ({}, {}); f = lambda v: round(v / step)
    for n, s in STATE.items():
        if s:
            a, e = PLACE[n]; a, e = a or e, e or a; x0, x1 = REACH[n]
            kinds[0].setdefault((f(e[0] - a[0]), min(f(x0 - a[0]), 0)), []).append(n); kinds[1].setdefault((f(e[0] - a[0]), min(f(e[0] - x1), 0)), []).append(n)      # the second one: seen in a mirror
    out = []
    for kind in kinds:
        rules = []

        def grow(seq, at, low, own):
            need = max(0, own - low)
            if len(seq) > 1 and need > grow.known.get(seq[:-1], 0): rules.append((seq, need))
            grow.known[seq] = max(need, grow.known.get(seq[:-1], 0))
            if len(seq) < 3:
                for d, l in kind: grow((*seq, (d, l)), at + d, min(low, at + l), own)
        grow.known = {}
        for d, l in kind: grow(((d, l),), d, l, l)
        out.append((kind, rules))
    return step, out


ROOM = _room()


def mark_code(at, box, p):
    """GPOS: every letter begins where the one before it ended. A word may run to the left of where it began: then it moves aside for the word before it, and after it."""
    import build_script as b, sys
    pt = lambda a: f"<anchor {round(a[0])} {round(a[1])}>" if a else "<anchor NULL>"; q = p.cap / 100; L = [b.mark_code(sys.modules[__name__], at, box, p, False)]
    thru = [n for n in at if n.endswith(".thru")]; live = [n for n, s in STATE.items() if s]; aside = []
    for w, (kind, rules) in enumerate(ROOM[1]):
        cls = {k: f"@SIDE{w}_{i}" for i, k in enumerate(kind)}; aside += [f"{cls[k]} = [{' '.join(v)}];" for k, v in kind.items()]; most = sorted({v for _, v in rules}); do = []; same = {}
        for v in most:
            x = round(v * ROOM[0] * q); aside.append(f"lookup BY{w}_{v} {{ pos @JOINED {f'<{x} 0 {x} 0>' if not w else x}; }} BY{w}_{v};")
        for k, v in sorted(rules, key=lambda r: -len(r[0])):
            do.append(f"  pos {cls[k[0]]}' lookup BY{w}_{v} {' '.join(cls[c] for c in k[1:])};" if not w else f"  pos {' '.join(cls[c] for c in reversed(k[1:]))} {cls[k[0]]}' lookup BY{w}_{v};")
        aside += [f"lookup ASIDE{'_AFTER' * w} {{", "  ignore pos @JOINED @JOINED';" if not w else "  ignore pos @JOINED' @JOINED;", *do, f"}} ASIDE{'_AFTER' * w};"]
    L += ["lookup MIDDLE {", "  pos cursive over <anchor 0 0> <anchor 0 0>;", *(f"  pos cursive {n} {pt(at[n]['mid'])} {pt(at[n]['mid'])};" for n in live), *(f"  pos cursive {n} {pt(at[n]['begin'])} <anchor NULL>;" for n in thru), "} MIDDLE;"]
    L += [*aside, "feature curs {", " lookup ASIDE;", " lookup ASIDE_AFTER;", " lookup JOINS {", *(f"  pos cursive {n} {pt(at[n].get('begin'))} {pt(at[n].get('end'))};" for n in live),
          *(f"  pos cursive step.{w} <anchor 0 0> <anchor 0 {round(s * 40 * q)}>;" for w, s in (("down", -1), ("up", 1))), " } JOINS;",
          " lookup SAME {", *(f"  pos {l} {l}' <{x} {y} {x} {y}>;" for w, (x, y) in {0: (0, -12), 45: (6, -10), 240: (10, 5), 270: (12, 0), 300: (10, -5)}.items() for l in [f"[{' '.join(n for n in live if STATE[n] == (w, 0, w, 0))}]"]), " } SAME;",
          f" lookup OVER {{\n  pos @JOINED over' lookup MIDDLE @JOINED' lookup MIDDLE;\n  pos @JOINED [{' '.join(thru)}]' lookup MIDDLE;\n }} OVER;", "} curs;"]
    return "\n".join(L) + "\n"

