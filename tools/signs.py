"""Picture and sign scripts, written as lines of text: hieroglyphs, cuneiform, Linear A and B and the like (tools/signs/<script>*.txt).

One line for each sign:  CODE / drawing / plain words
A sign stands in a box 100 high. x runs to the right from 0, y runs DOWN from 0 at the top to 100 at the foot. Points are on the centre line of the stroke.
    M x y   L x y ...   C a b c d x y ...   a new stroke, straight lines, free curves
    S x y x y ...       a smooth curve through these points; s: the same, leaving in the direction the stroke arrived; l x y: a line the curve runs into
    h x y   v x y       a quarter turn that leaves level and arrives upright; that leaves upright and arrives level
    Z                   closes the stroke
    O x y rx ry         a ring          D x y [r]   a dot (r: size against the normal dot)
    F x y x y ...       a solid shape with straight sides
    B x y x y           a rectangle, from corner to corner
    Q x y rx [ry]       a solid ellipse     H x y x y b   a solid half-moon: straight from point to point, its belly b deep to the left of that way
    q and f             the same as Q and F, but taken away from what is under them; what reaches outside stays black
    w x y x y           a wedge: its head at the first point, its tail at the second; t: a short one pressed in deep, with a wide head     k x y dx dy     a hook wedge: its point, and how far its two arms reach
                        to the right and up and down (18 24 if left out)
    E I X V   G 6       only in the solid pictures of more_drawn.py: see there
    W .8                at the start: every stroke of this sign at .8 of its width. In a piece it counts for the whole sign too; of several pieces the thinnest one counts
    N .6                at the start: a crowded sign, which takes only .6 of the extra weight in bold, so that its small gaps stay open. In pieces the least one counts
:name = drawing         a piece, used as <name>, <name dx dy>, <name dx dy sx sy> or <name dx dy sx sy turn>: scaled, then turned clockwise by degrees, both round
                        0 0, then moved. A minus scale mirrors. A CODE is a piece too: <12000 30 0 .5 .5>. Strokes keep their width whatever the scale.
"""
import functools, glob, math, os, re
import skia
from skeleton import S, Dot, Fill
from alphabet import smooth, TURN

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "signs")
NUM = r"-?(?:\d+\.?\d*|\.\d+)"


def load(script, strict=True):
    """{code: (drawing, words)} and the pieces, from tools/signs/<script>.txt and <script>_*.txt. strict=False: says what is wrong with a line and goes on."""
    signs, pieces = {}, {}
    for path in sorted(glob.glob(f"{HERE}/{script}.txt") + glob.glob(f"{HERE}/{script}_*.txt")):
        for n, line in enumerate(open(path), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                if line.startswith(":"):
                    k, t = line[1:].split("=", 1); k = k.strip(); assert k not in pieces, f"piece {k} is already defined"; pieces[k] = t.strip(); continue
                c, t, w = [v.strip() for v in line.split(" / ", 2)]; u = int(c, 16); assert u not in signs, f"{c} is already drawn"
                signs[u] = (t, w); pieces[f"{u:X}"] = t
            except (ValueError, AssertionError) as e:
                if strict: raise SystemExit(f"{path}:{n}: {e}")
                print(f"{path}:{n}: {e}")
    return signs, pieces


def parts(text, pieces, depth=0):
    """The drawing as [(command, points, extra)], with pieces opened up and every curve a cubic."""
    assert depth < 9, f"a piece that uses itself: {text}"
    out, i, cur, way = [], 0, None, None; share = 1.0
    toks = re.findall(rf"<[^>]*>|[A-Za-z]|{NUM}", text)
    left = re.sub(rf"<[^>]*>|[A-Za-z]|{NUM}|[\s,]", "", text); assert not left, f"cannot read {left!r} in {text}"

    def nums():
        nonlocal i
        v = []
        while i < len(toks) and re.fullmatch(NUM, toks[i]): v.append(float(toks[i])); i += 1
        return v
    two = lambda v: [(v[j], v[j + 1]) for j in range(0, len(v) - 1, 2)]
    while i < len(toks):
        c = toks[i]; i += 1
        if c[0] == "<":
            name, *a = c[1:-1].split(); a = [float(x) for x in a]; assert name in pieces, f"no piece {name}"
            dx, dy = (a + [0, 0])[:2] if len(a) < 2 else a[:2]; sx, sy = a[2:4] if len(a) > 3 else (a[2], a[2]) if len(a) == 3 else (1, 1); t = math.radians(a[4]) if len(a) > 4 else 0
            f = lambda p: (dx + p[0] * sx * math.cos(t) - p[1] * sy * math.sin(t), dy + p[0] * sx * math.sin(t) + p[1] * sy * math.cos(t))
            for q, pts, e in parts(pieces[name], pieces, depth + 1):
                if q == "O":
                    e = (abs(e[0] * sx), abs(e[1] * sy), e[2] + (t if sx * sy > 0 else t))
                out.append((q, [f(p) for p in pts], e))
            cur = None; continue
        v = nums()
        if c == "W": share = v[0]
        elif c == "N": out.append(("N", [], v[0]))
        elif c == "M": out.append(("M", two(v[:2]), None)); cur = tuple(v[:2]); way = None; v = v[2:]; c = "L" if v else c
        elif c == "Z": out.append(("Z", [], None))
        elif c == "O": out.append(("O", [(v[0], v[1])], (v[2], v[3] if len(v) > 3 else v[2], 0)))
        elif c == "D": out.append(("D", [(v[0], v[1])], v[2] if len(v) > 2 else 1))
        elif c == "F": out.append(("F", two(v), None))
        elif c in "Qq":
            rx, ry = v[2], v[3] if len(v) > 3 else v[2]; k = 1 / math.cos(math.pi / 8); at = lambda i, m: (v[0] + rx * m * math.cos(i * math.pi / 8), v[1] + ry * m * math.sin(i * math.pi / 8))
            out.append(("Q", [at(0, 1), *(at(i, k if i % 2 else 1) for i in range(1, 17))], c == "q"))
        elif c == "H":
            a, b, d, e, g = v; m = math.hypot(d - a, e - b); out.append(("Q", [(a, b), ((a + d) / 2 + (e - b) / m * 2 * g, (b + e) / 2 - (d - a) / m * 2 * g), (d, e)], False))
        elif c == "f": out.append(("F", two(v), True))
        elif c == "B": out += [("M", [(v[0], v[1])], None), ("L", [(v[2], v[1])], None), ("L", [(v[2], v[3])], None), ("L", [(v[0], v[3])], None), ("Z", [], None)]
        elif c in "wt": assert len(v) == 4, f"{c} needs 4 numbers: {text}"; out.append((c, two(v), None))
        elif c == "k": a, b = v[2:4] if len(v) > 2 else (18, 24); out.append(("k", [(v[0], v[1]), (v[0] + a, v[1] - b), (v[0] + a, v[1] + b)], None))
        elif c in "EIXV": out.append((c, [], None))
        elif c == "G": out.append(("G", [], v[0]))
        elif c not in "LlCSshv": raise ValueError(f"{c} in {text}")
        if c in "LlCSshv" and v:
            assert cur, f"{c} without M in {text}"
            if c in "Ll":
                for p in two(v): out.append(("L", [p], None)); way = (p[0] - cur[0], p[1] - cur[1]); cur = p
            elif c == "C":
                assert len(v) % 6 == 0, f"C needs 6 numbers a time: {text}"
                for j in range(0, len(v), 6):
                    a, b, e = two(v[j:j + 6]); out.append(("C", [a, b, e], None)); way = (e[0] - b[0], e[1] - b[1]) if e != b else (e[0] - a[0], e[1] - a[1]); cur = e
            elif c in "hv":
                for x, y in two(v):
                    a, b = cur; q = [(a + (x - a) * TURN, b), (x, y - (y - b) * TURN)] if c == "h" else [(a, b + (y - b) * TURN), (x - (x - a) * TURN, y)]
                    out.append(("C", [*q, (x, y)], None)); cur = (x, y); way = (x - q[1][0], y - q[1][1])
            else:
                pts = [cur]
                for p in two(v):
                    if p != pts[-1]: pts.append(p)
                to = None
                if i < len(toks) and toks[i] == "l": to = (float(toks[i + 1]) - pts[-1][0], float(toks[i + 2]) - pts[-1][1])
                for q in smooth(pts, way if c == "s" else None, to) if len(pts) > 1 else []:
                    out.append(("C", two(q), None)); way = (q[4] - q[2], q[5] - q[3])
                cur = pts[-1]
    share *= min([e for q, _, e in out if q == "W"], default=1); out = [x for x in out if x[0] != "W"]         # the thinnest piece sets the width of the whole sign
    crowded = [e for q, _, e in out if q == "N"]; out = [("N", [], min(crowded)), *(x for x in out if x[0] != "N")] if crowded else out
    return out if share == 1 else [("W", [], share), *out]


@functools.lru_cache(None)
def _opened(script, u): signs, pieces = load_once(script); return parts(signs[u][0], pieces)


@functools.lru_cache(None)
def load_once(script): return load(script)


def strokes(P, prims, high=1.0, width=(1.0, 1.0), wide=1.0, drop=0):
    """The sign as strokes. width: the stroke at Regular and the share of the extra weight in bold, both against Arbux Sans.
    drop: how far the foot of the box, y = 100, hangs below the line."""
    H = P.cap * high * (1 - drop / 100); extra = next((e for c, _, e in prims if c == "N"), 1); w = width[0] * 72 + width[1] * extra * (P.W - 72); out = []; s = None; q = P.cap * high / 100
    for c, _, e in prims:
        if c == "W": w *= e
    X = lambda p: (p[0] * q * wide, H - p[1] * q)

    def new(s): s.wf = w / P.W; out.append(s); return s
    for c, pts, e in prims:
        pts = [X(p) for p in pts]
        if c == "M": s = new(S(*pts[0]))
        elif c == "L": s.L(*pts[0])
        elif c == "C": s.C(*pts[0], *pts[1], *pts[2])
        elif c == "Z": s.p.close()
        elif c == "O":
            rx, ry, t = e[0] * q * wide, e[1] * q, -e[2]; x, y = pts[0]; k = .5523; f = lambda a, b: (x + a * rx * math.cos(t) - b * ry * math.sin(t), y + a * rx * math.sin(t) + b * ry * math.cos(t))
            s = new(S(*f(1, 0)))
            for a, b, d in (((1, k), (k, 1), (0, 1)), ((-k, 1), (-1, k), (-1, 0)), ((-1, -k), (-k, -1), (0, -1)), ((k, -1), (1, -k), (1, 0))): s.C(*f(*a), *f(*b), *f(*d))
            s.p.close()
        elif c == "D": out.append(Dot(*pts[0], max(.62 * w, 1.0 * w * e)))
        elif c == "F": out.append(Fill(pts, hole=bool(e)))
        elif c == "Q":
            g = Fill(pts[:2], hole=e); g.p = skia.Path(); g.p.moveTo(*pts[0]); [g.p.quadTo(*pts[j], *pts[j + 1]) for j in range(1, len(pts) - 1, 2)]; g.p.close(); out.append(g)
        elif c in "wt":
            (x, y), (x1, y1) = pts; d = math.hypot(x1 - x, y1 - y) or 1; ux, uy = (x1 - x) / d, (y1 - y) / d; a = max(.8 * w, min(.11 * d + .4 * w, 105)); b = min(max(1.5 * w, .7 * d), .85 * d)      # half the head's width, and its length: a long wedge was pressed in deeper, so it has a larger head
            if c == "t": a, b = min(.3 * d, 130), .9 * d
            out.append(Fill([(x - uy * a, y + ux * a), (x + ux * b, y + uy * b), (x + uy * a, y - ux * a)])); s = new(S(x + ux * b * .3, y + uy * b * .3)); s.L(x1, y1); s.wf *= .8
        elif c == "k":
            (x, y), *arms = pts; n = []
            for x1, y1 in arms:
                d = math.hypot(x1 - x, y1 - y) or 1; k = min(max(2 * w, .6 * d), .8 * d) / d; n.append((x + (x1 - x) * k, y + (y1 - y) * k))
            out.append(Fill([(x, y), n[0], n[1]])); s = new(S(*arms[0])); s.L(x, y); s.L(*arms[1]); s.wf *= .85
    return out


def _down(s, d):
    if isinstance(s, Dot):
        s.y -= d
    else:
        s.p.offset(0, -d)
    return s


def sign_script(module, script, high=1.0, width=(1.0, 1.0), wide=1.0, side=0.8, sides=None, under=(), over=(), top=(), left=(), right=(), drop=0):
    """Everything build_script.py needs, from the lines in tools/signs/. side: the space beside each sign, against a letter's. sides: {code: its own}.
    under: the codes that sit below the sign before them, drawn around x = 0 with y = 0 at the top.
    over: the codes laid over the sign before them, drawn around x = 0, y = 50, which meets the middle of that sign.
    top, left, right: the codes above and beside the sign before them. Above: drawn around x = 0 with y = 100 at the foot. Beside: x = 0 is the side of that
    sign and y = 50 its middle."""
    signs, _ = load_once(script); down = lambda P: -.04 * P.cap * high
    def seats(name, P, st, given):                          # below the middle of the sign, from its lowest point; and the middle itself
        import varstroke as vs
        x0, y0, x1, y1 = vs.bounds(vs.slim_contours(st, P.W)); x, y, gap = (x0 + x1) / 2, (y0 + y1) / 2, down(P)
        return {"bot": (x, y0 + gap), "mid": (x, y), "top": (x, y1 - gap), "left": (x0 + gap, y), "right": (x1 - gap, y)}
    draw = lambda P, u: strokes(P, _opened(script, u), high, width, wide, drop); marks = {*under, *over, *top, *left, *right}
    module.update(
        LETTERS={f"uni{u:04X}": (u, lambda P, u=u: (draw(P, u), {})) for u in sorted(signs) if u not in marks},
        MARKS={f"uni{u:04X}": (u, "bot", lambda P, u=u: [_down(t, P.cap * high * (1 - drop / 100)) for t in draw(P, u)]) for u in under}
        | {f"uni{u:04X}": (u, k, lambda P, u=u: [_down(t, P.cap * high * (.5 - drop / 100)) for t in draw(P, u)]) for k, us in (("mid", over), ("left", left), ("right", right)) for u in us}
        | {f"uni{u:04X}": (u, "top", lambda P, u=u: [_down(t, -P.cap * high * drop / 100) for t in draw(P, u)]) for u in top},
        COMPOSED={}, SIDES={f"uni{u:04X}": (sides or {}).get(u, side) for u in signs if u not in marks}, KERNED=[], height=lambda P: P.cap * high, anchors=seats if marks else lambda *a: {},
        zone=lambda name, P: None, WORDS={u: w for u, (_, w) in sorted(signs.items())}, FORMS=dict.fromkeys(sorted(signs)))
    return module["FORMS"]


def square_script(module, script, width=(1.0, .58), join=False):
    """The same for a script of square characters, as in Chinese: all 1000 wide, a box 880 high and wide that reaches 158 below the line. No kerning.
    join: stroke ends that just miss another stroke are moved onto it, and ends that touch one without meeting it are cut back (tools/joins.py)."""
    signs, _ = load_once(script)

    def draw(P, u):
        out = strokes(P, _opened(script, u), high=880 / P.cap, width=width)
        if join:
            from joins import clear, joined, meet
            thin = next((e for c, _, e in _opened(script, u) if c == "W"), 1); out = meet(clear(meet(out), 72 * width[0] * thin, [(x * 8.8, 880 - y * 8.8) for x, y in joined(script).get(u, ())]))
        for s in out:
            s.p.offset(60, -158)
        return out
    module.update(LETTERS={f"uni{u:04X}": (u, lambda P, u=u: (draw(P, u), {})) for u in sorted(signs)}, MARKS={}, COMPOSED={}, SIDES={}, KERNED=[], METRICS=(950, -250),
                  height=lambda P: P.xh, advance=lambda name: 1000, WORDS={u: w for u, (_, w) in sorted(signs.items())}, FORMS=dict.fromkeys(sorted(signs)))
    return module["FORMS"]


def samples(forms, skip=()):
    """The signs as letters, and groups of two to four of them that pass for words."""
    l = [chr(u) for u in forms if u not in skip]
    return l, " ".join("".join(l[(i * a + b) % len(l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(l)))
