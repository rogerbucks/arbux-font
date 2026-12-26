"""How Egyptian signs stack into groups: small copies of every sign, and the rules that choose and place them.

A font can't calculate, so the signs of a group carry invisible number glyphs. The rules pass these along and add them up:
  oH oW ow   height of a row, width of a row, width of one sign          ot oM   height of all rows, width of the widest
  iH iW iw it iM   the same inside a second level of brackets            IX IY   how far an inserted sign moves from the middle of its host
  as   how many steps smaller an inserted sign is                        Q       the only glyph of a group with a width; it stands first
All are in units of U, a twelfth of the usual height of a sign. Then the group picks one of the SIZES in which it fits, and every number and sign takes it.
Each number is glued to the one before it by its own amount, so the places add up by themselves.

Order of work: read() turns joiners into rules, signs into numbers and a small sign; add() does the sums; pick() chooses the size, for groups and for signs inside a name ring.
"""
import math
from collections import defaultdict

U, HIGH, MID = 75, 12, 455                      # a unit, units in the height of a sign, the middle of a sign above the line
SIZES = [.8 ** i for i in range(6)]
GAP = 42                                        # the room around a sign in a group
WIDEST, RINGED = 14, 8.6                        # a stack is never wider than this; inside a name ring it is never higher than this
TALL = 16                                       # a few signs are taller than usual
CAP = dict(iH=TALL, iW=30, iw=24, it=28, iM=30, oH=28, oW=42, ow=30, ot=42, oM=42)      # sums stop here
K = range(len(SIZES))
VERTICAL, HORIZONTAL, INSERTS, OVERLAY, OPEN, CLOSE, MIRROR = 0x13430, 0x13431, (0x13432, 0x13433, 0x13434, 0x13435, 0x13439, 0x1343A, 0x1343B), 0x13436, 0x13437, 0x13438, 0x13440
SIDE = {0x13432: (-1, 1), 0x13433: (-1, -1), 0x13434: (1, 1), 0x13435: (1, -1), 0x13439: (0, 0), 0x1343A: (0, 1), 0x1343B: (0, -1)}      # which way from the middle
RINGS = {0x1343C: "e", 0x1343D: "e", 0x1343E: "f", 0x1343F: "f"}
DAMAGE = {0x13447 + i: [q for q in range(4) if i + 1 >> q & 1] for i in range(15)}      # quarters: top start, bottom start, top end, bottom end
BLANKS = {0x13441: (12, 12), 0x13442: (6, 6)}
FREE = sorted([(3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (3, 5), (3, 7), (3, 10), (5, 3), (7, 3), (10, 3), (5, 8), (8, 5), (4, 6), (6, 4), (10, 6), (6, 10)], key=lambda f: -f[0] * f[1])      # free places to look for: height, width
u4 = lambda u: f"uni{u:04X}"


def cell(w, h):
    """The box of a sign, in units: height, width."""
    tall = math.ceil((h + GAP) / U - .15); return min(TALL, max(1, tall if tall < HIGH else max(HIGH, math.ceil(h / U - .2)))), min(24, max(1, math.ceil((w + GAP) / U - .15)))


def damage_cell(h, w): return min(HIGH, (h + 2) // 3 * 3), min(18, (w + 2) // 3 * 3)


class Rules:
    """Collects lookups in the feature language."""
    def __init__(self): self.cls, self.sets, self.out, self.n = {}, {}, [], 0

    def c(self, glyphs, name=None):
        g = tuple(glyphs)
        if len(g) == 1: return g[0]
        if g not in self.cls: self.cls[g] = f"@{name or 'c'}{len(self.cls)}"; self.out.append(f"{self.cls[g]} = [{' '.join(g)}];")
        return self.cls[g]

    def lookup(self, rules, see=None, flag=None, name=None, over=False):
        """see: the marks that this lookup sees; it passes over all other marks, and with over=True over the signs too."""
        self.n += 1; name = name or f"L{self.n}"; f = f"lookupflag {'IgnoreBaseGlyphs ' * over}UseMarkFilteringSet {self.c(sorted(set(see)), 'see')};" if see else f"lookupflag {flag};" if flag else "lookupflag 0;"
        self.out.append(f"lookup {name} {{ {f}\n" + "\n".join(rules) + f"\n}} {name};"); return name


def rules(signs, mirrored, free, rings, blank):
    """The feature text. signs: {glyph: (height, width, its small copy)}, mirrored: {glyph: glyph}, free: {small copy: {joiner: size}}. Returns text, number glyphs, group starts."""
    r = Rules(); names = list(signs); S = r.c(names, "signs"); small = [signs[n][2] for n in names]; stage1, stage2 = [], []
    do = lambda *a, **k: stage1.append(r.lookup(*a, **k)); num = {}      # number glyph: what it is
    def N(kind, v): num[f"{kind}{v}"] = (kind, v); return f"{kind}{v}"
    all_ = lambda kind: [N(kind, v) for v in range(1, CAP[kind] + 1)]
    A = {k: all_(k) for k in CAP}
    P = [N("P", d) for d in range(5)]; E = [N("E", d) for d in range(5)]; V = [N("V", d) for d in range(5)]; H = [N("H", d) for d in range(5)]
    Vo, Ho, Vi, Hi, Pi, Ei, Ps, Hs, O, X = (N(k, "") for k in ("Vo", "Ho", "Vi", "Hi", "Pi", "Ei", "Ps", "Hs", "O", "X"))
    I = {j: N("I", f"{j:X}") for j in INSERTS}; D = {j: N("D", f"{j:X}") for j in DAMAGE}; quarter = [N("dq", q) for q in range(4)]
    # ---- read: which codes stand between two signs
    ends = names + E + list(D.values()) + [X]; J = {VERTICAL: V[0], HORIZONTAL: H[0], OVERLAY: O, **I}
    if mirrored: do([f"sub {r.c(mirrored)}' {u4(MIRROR)} by {r.c(mirrored.values())};"])
    mir = [mirrored.get(n, n) for n in names]
    do([f"sub {S} {u4(MIRROR)}' by {X};"])
    do([f"sub {r.c(names + [X])} {u4(d)}' by {g};" for d, g in D.items()])
    do([f"sub {u4(OPEN)}' {r.c(names + [u4(OPEN)])} by {P[0]};"]); do([f"sub {r.c(ends)} {u4(CLOSE)}' by {E[0]};"])
    do([f"sub {r.c(ends)} {u4(j)}' {r.c(names + P)} by {g};" for j, g in J.items()])
    # ---- how deep in brackets
    past = lambda rules, see=None: do(rules, see=see, over=bool(see))      # these look at the joiners alone
    par = P + E; deep = lambda d: r.c([P[d], E[d]])      # P1: opens the first level. E0: closes it
    r_open = [r.lookup([f"sub {P[0]} by {P[min(d + 1, 4)]};", f"sub {E[0]} by {E[max(d - 1, 0)]};"] if d != 1 else [f"sub {P[0]} by {P[2]};"], name=f"IN{d}") for d in range(1, 5)]
    first = r.lookup([f"sub {P[0]} by {P[1]};"], name="IN0")
    past([f"sub {deep(d)} [{P[0]} {E[0]}]' lookup IN{d};" for d in range(1, 5)] + [f"sub {P[0]}' lookup IN0;"], see=par)
    for T in (V, H): past([f"sub {r.c([P[d], E[d], T[d]])} {T[0]}' by {T[d]};" for d in range(1, 5)], see=par + T)
    # ---- a joiner that puts one above the other outside all brackets makes one stack of the whole; without it, signs side by side stay as they are
    past([f"sub [{V[0]} {Hs}] {H[0]}' by {Hs};"], see=[V[0], H[0], Hs]); past([f"rsub {H[0]}' [{V[0]} {Hs}] by {Hs};"], see=[V[0], H[0], Hs])
    top = [V[0], Hs, Ps, P[1]]; past([f"sub [{V[0]} {Hs}] {P[1]}' by {Ps};", f"sub {P[1]}' [{V[0]} {Hs}] by {Ps};"], see=top)
    past([f"sub {Ps} {E[0]}' by {Ei};"], see=[Ps, P[1], E[0]])
    level = lambda T, a: past([f"sub {Ps} {T}' by {a};"], see=[Ps, P[1], T])
    level(V[1], Vi); level(H[1], Hi); [level(T, Hi) for T in (V[2], V[3], V[4], H[2], H[3], H[4])]
    past([f"sub {Ps} {P[2]}' by {X};"], see=[Ps, P[1], P[2]]); past([f"sub {P[2]} {E[1]}' by {Ei};"], see=[P[1], Ps, P[2], E[1]])      # a third level is laid out in a row
    past([f"sub {a} by {b};" for a, b in [(V[0], Vo), (Hs, Ho), (V[1], Vo), (H[1], Ho), (Ps, Pi), (P[2], Pi), (V[2], Vi), (H[2], Hi), (V[3], Hi), (H[3], Hi), (V[4], Hi), (H[4], Hi), (H[0], X), (P[1], X), (P[3], X), (P[4], X), *((e, X) for e in E)]])
    ins = [*I.values(), O]
    # ---- a sign beside a joiner becomes: its box, its small copy
    joins = [Vo, Ho, Pi, Vi, Hi, *ins]; after = [Vo, Ho, Ei, Vi, Hi, *ins, *D.values()]
    boxes = sorted({signs[n][:2] for n in names}); box = {b: N("c", f"{b[0]}_{b[1]}") for b in boxes}
    expand = r.lookup([f"sub {n} by {box[signs[n][:2]]} {signs[n][2]};" for n in names], name="EXPAND")
    do([f"sub {S}' lookup EXPAND {r.c(after)};", f"sub {r.c(joins)} {S}' lookup EXPAND;"], see=[*{*joins, *after, *box.values()}])
    # ---- brackets around what is inserted: laid beside its host instead
    do([f"sub {r.c(ins)}' {Pi} by {Ho};", f"sub {Ei} {r.c(ins)}' by {Ho};"], see=[*ins, Pi, Ei, *box.values()])
    # ---- the group's first glyph
    Q = "Q"; q_box = r.lookup([f"sub {b} by {Q} {b};" for b in box.values()] + [f"sub {Pi} by {Q} {Pi};"], name="START")
    do([f"ignore sub {r.c(joins)} {r.c([*box.values(), Pi])}';", f"sub {r.c([*box.values(), Pi])}' lookup START;"], see=[*joins, Pi, *box.values()])
    # ---- insertions: how much room the host has there, how small the guest must be, how far from the middle it goes
    fr = {(j, f): N(f"I{j:X}f{f[0]}_", f[1]) for j in INSERTS for f in FREE}; by = defaultdict(list)
    for s, d in free.items():
        for j, f in d.items(): by[j, f].append(s)
    do([f"sub {r.c(by[j, f])} {I[j]}' by {fr[j, f]};" for j in INSERTS for f in FREE if by[j, f]] + [f"sub {I[j]}' by {fr[j, (4, 4)]};" for j in INSERTS], see=[*I.values(), *small])
    As = [N("as", s) for s in K]; boxed = [*box.values()]
    fit = lambda b, f: next((s for s in K if b[0] * SIZES[s] <= f[0] + .3 and b[1] * SIZES[s] <= f[1] + .3), K[-1]); steps = defaultdict(lambda: defaultdict(list))
    for f in FREE:
        for b in boxes: steps[f][fit(b, f)].append(box[b])
    d_h, d_w = sorted({damage_cell(*b)[0] for b in boxes}), sorted({damage_cell(*b)[1] for b in boxes}); dam = {(q, h, w): N(f"d{q}_{h}_", w) for q in range(4) for h in d_h for w in d_w}
    do([f"sub {g} by {' '.join(quarter[q] for q in DAMAGE[j])};" for j, g in D.items()])
    same = defaultdict(list); [same[damage_cell(*b)].append(box[b]) for b in boxes]
    do([f"sub {r.c(l)} {quarter[q]}' by {dam[q, h, w]};" for q in range(4) for (h, w), l in same.items()], see=[*quarter, *boxed])
    aH, aW = [N("aH", h) for h in range(1, TALL + 1)], [N("aW", w) for w in range(1, 25)]
    laid = r.lookup([f"sub {box[b]} by aH{b[0]} aW{b[1]} {As[0]};" for b in boxes], name="LAID")
    do([f"sub {r.c([fr[j, f] for j in INSERTS])} {r.c(l)}' by {As[s]};" for f in FREE for s, l in steps[f].items()], see=[*fr.values(), *boxed])
    do([f"sub {O} {r.c(boxed)}' lookup LAID;"], see=[O, *fr.values(), *boxed])
    py, px = ({(j, v): N(f"p{'yx'[i]}{SIDE[j][1 - i] % 3}_", v) for j in INSERTS for v in {f[i] for f in FREE}} for i in (0, 1))
    do([f"sub {fr[j, f]} by {px[j, f[1]]} {py[j, f[0]]};" for j, f in fr] + [f"sub {O} by IX0 IY0;"])
    high, wide = defaultdict(list), defaultdict(list); [(high[b[0]].append(box[b]), wide[b[1]].append(box[b])) for b in boxes]
    sgn = lambda v: f"{'m' if v < 0 else ''}{abs(v)}"; IX, IY = {}, {}
    def shift(T, kind, v): T[v] = N(kind, sgn(v)); return T[v]
    shift(IX, "IX", 0), shift(IY, "IY", 0)
    do([f"sub {r.c(l)} {px[j, f]}' by {shift(IX, 'IX', SIDE[j][0] * max(0, w - f))};" for j, f in {px[k]: k for k in px}.values() for w, l in wide.items()], see=[*boxed, *{*px.values()}])
    do([f"sub {r.c(l)} {py[j, f]}' by {shift(IY, 'IY', SIDE[j][1] * max(0, h - f))};" for j, f in {py[k]: k for k in py}.values() for h, l in high.items()], see=[*boxed, *{*py.values()}])
    # ---- the other signs: numbers for their level
    into = lambda p, name: r.lookup([f"sub {box[b]} by {p}H{b[0]} {p}W{b[1]} {p}w{b[1]};" for b in boxes], name=name); into("i", "INNER"), into("o", "OUTER")
    do([f"sub [{Pi} {Vi} {Hi}] {r.c(boxed)}' lookup INNER;", f"sub {r.c(boxed)}' lookup OUTER;"], see=[Pi, Ei, Vi, Hi, Vo, Ho, *boxed])
    for p in "io":      # a sign laid over another: the box holds both
        for d, a, most in (("H", aH, TALL), ("W", aW, 24), ("w", aW, 24)): do([f"rsub {r.c(A[p + d][:v - 1])}' {a[v - 1]} by {A[p + d][v - 1]};" for v in range(2, most + 1)], see=A["iH"] + A["oH"] + aH if d == "H" else A[p + d] + aW + A["oH"] + A["iH"])
    # ---- the sums, inner level first
    top_ = lambda k: r.c(A[k]); PH, PW, Pw = (N(k, "") for k in ("PH", "PW", "Pw"))
    def total(k, see): do([f"rsub {top_(k)}' {A[k][b - 1]} by {r.c([A[k][min(CAP[k], a + b) - 1] for a in range(1, CAP[k] + 1)])};" if len(set(min(CAP[k], a + b) for a in range(1, CAP[k] + 1))) > 1 else f"rsub {top_(k)}' {A[k][b - 1]} by {A[k][-1]};" for b in range(1, CAP[k] + 1)], see=A[k] + see)
    def biggest(k, see): do([f"rsub {r.c(A[k][:b - 1])}' {A[k][b - 1]} by {A[k][b - 1]};" for b in range(2, CAP[k] + 1)], see=A[k] + see)
    def drop(k, see): do([f"sub {top_(k)} {top_(k)}' by {X};"], see=A[k] + see)
    for p, row, end in (("i", [Vi, Pi, Ei], [Pi, Ei]), ("o", [Vo], [])):
        a, b, c, t, m = p + "H", p + "W", p + "w", p + "t", p + "M"
        biggest(a, row); total(b, row); drop(a, row); drop(b, row)
        do([f"sub {A[a][v]} by {A[t][v]} {A[a][v]};" for v in range(CAP[a])] + [f"sub {A[b][v]} by {A[m][v]} {A[b][v]};" for v in range(CAP[b])])
        total(t, end); biggest(m, end); drop(t, end); drop(m, end)
        if p == "i":      # the brackets take the size of what they hold
            do([f"sub {Pi} by {PH} {PW} {Pw};"])
            do([f"sub {PH}' {A['it'][v]} by {A['oH'][v]};" for v in range(CAP["it"])], see=[PH] + A["it"])
            for g, k in ((PW, "oW"), (Pw, "ow")): do([f"sub {g}' {A['iM'][v]} by {A[k][v]};" for v in range(CAP["iM"])], see=[g] + A["iM"])
            do([f"sub {r.c(A['iM'])} by {X};"])
    do([f"sub {r.c([Vo, Ho, Vi, Hi, Ei, *aH, *aW])} by {X};"])
    # ---- pick the size. Signs between the two ends of a name ring become groups of their own first
    do2 = lambda *a, **k: stage2.append(r.lookup(*a, **k)); ring = {m: [f"{m}begin", f"{m}end"] for m in "ef"}
    any_ = r.c(names + [Q, Q + "e", Q + "f"], "all"); start = {c: (f"{RINGS[c]}begin" if c in (0x1343C, 0x1343E) else f"{RINGS[c]}end") for c in RINGS}
    do2([f"sub {any_} {u4(c)}' by {g};" for c, g in start.items()] + [f"sub {u4(c)}' {any_} by {g};" for c, g in start.items()], flag="IgnoreMarks")
    alone = r.lookup([f"sub {box[b]} by {Q} ot{b[0]} oH{b[0]} oM{b[1]} oW{b[1]} ow{b[1]};" for b in boxes], name="ALONE")
    for m in "ef": r.lookup([f"sub {Q} by {Q}{m};"], name=f"RING{m}")
    do2([x for m in "ef" for x in (f"sub [{m}begin {Q}{m}] {Q}' lookup RING{m};", f"sub [{m}begin {Q}{m}] {S}' lookup EXPAND lookup ALONE lookup RING{m};")], flag="IgnoreMarks")
    do2([f"sub {any_} {u4(b)}' by {g};" for b, g in blank.items()] + [f"sub {u4(b)}' {any_} by {g};" for b, g in blank.items()], flag="IgnoreMarks")
    start_of, qs = {}, []
    for m in ("", "e", "f"):
        fits = lambda T, M: next((k for k in K if (k > 1 or not m) and T * SIZES[k] <= (RINGED if m else HIGH) + .2 and M * SIZES[k] <= WIDEST + .2), K[-1]); same = defaultdict(list)
        for T in range(1, CAP["ot"] + 1):
            for M in range(1, CAP["oM"] + 1): same[M, fits(T, M)].append(T)
        for (M, k), Ts in same.items(): n = f"Q{m}.{k}.{M}"; start_of[n] = (m, k, M); qs.append(f"sub {Q}{m}' {r.c([A['ot'][T - 1] for T in Ts])} {A['oM'][M - 1]} by {n};")
    do2(qs, see=A["ot"] + A["oM"]); do2([f"sub {r.c(A['oM'])} by {X};"])
    # ---- all numbers and signs of the group take the size
    plain = [X, *(g for k in ("ot", "oH", "oW", "ow", "it", "iH", "iW", "iw") for g in A[k]), *As, *IX.values(), *IY.values(), *dam.values()]; sized = lambda g, k: f"{g}.k{k}"
    # a group is at least as high and wide as each number in it, so a large number never meets the largest sizes: those copies are left out, a font holds 65,535 glyphs
    least = {g: next((k for k in K if v * SIZES[k] <= (HIGH if a[1] in "Ht" else WIDEST) + .2), K[-1]) for a in ("ot", "oH", "oW", "ow", "it", "iH", "iW", "iw") for v, g in enumerate(A[a], 1)}
    ks = lambda g: K[least.get(g, 0):]; at_k = {k: [g for g in plain if k in ks(g)] for k in K}
    do2([f"sub {r.c([n for n, v in start_of.items() if v[1] == k] + [sized(g, k) for g in at_k[k]])} {r.c(at_k[k])}' by {r.c([sized(g, k) for g in at_k[k]])};" for k in K], see=plain + [sized(g, k) for g in plain for k in ks(g)])
    order = sorted(set(small)); copy = lambda k: r.c([f"{s}{k}" for s in order], f"k{k}")
    give = [r.lookup([f"sub {r.c(order)} by {copy(k)};"], name=f"SIZE{k}") for k in K if k]
    do2([f"sub {r.c([sized(As[s], k) for s in K for k in K if min(K[-1], s + k) == t])} {r.c(order)}' lookup SIZE{t};" for t in K if t]
        + [f"sub {r.c([sized(g, k) for g in A['ow'] + A['iw'] if k in ks(g)])} {r.c(order)}' lookup SIZE{k};" for k in K if k], see=[*(sized(g, k) for g in As + A["ow"] + A["iw"] for k in ks(g)), *order])
    feat = lambda tag, l: f"feature {tag} {{ " + " ".join(f"lookup {n};" for n in l) + f" }} {tag};"
    # ---- places
    pl = []; mk = r.out.append; at = lambda x, y=0: f"<anchor {round(x)} {round(y)}>"
    def glue(name, see, marks, bases):
        """marks: {number: its point}; bases: {number: the point the next one sticks to}; both for full size."""
        same = defaultdict(list)
        for g, (x, y) in marks.items(): [same[at(x * U * SIZES[k], y * U * SIZES[k])].append(sized(g, k)) for k in ks(g)]
        for a, g in same.items(): mk(f"markClass {r.c(g)} {a} @{name};")
        same = defaultdict(list)
        for g, (x, y) in bases.items(): [same[at(x * U * SIZES[k], y * U * SIZES[k])].append(sized(g, k)) for k in ks(g)]
        pl.append(r.lookup([f"pos mark {r.c(g)} {a} mark @{name};" for a, g in same.items()], see=[sized(g, k) for g in see for k in ks(g)]))
    v = lambda k: {g: i + 1 for i, g in enumerate(A[k])}
    mk(f"markClass {r.c([sized(g, k) for g in A['ot'] for k in ks(g)])} <anchor 0 0> @T;"); wide_ = lambda m, k, M: round(M * SIZES[k] * U + 2 * (78 - GAP / 2))
    byw = defaultdict(list); [byw[wide_(*x)].append(n) for n, x in start_of.items()]
    pl_base = r.lookup([f"pos base {r.c(g)} <anchor {round(w / 2)} {MID}> mark @T;" for w, g in byw.items()], name="FIRST")
    half = lambda k, sx=0, sy=0: {g: (sx * n / 2, sy * n / 2) for g, n in v(k).items()}; none = lambda k: {g: (0, 0) for g in A[k]}
    for p in "oi":
        t, a, b, c = p + "t", p + "H", p + "W", p + "w"
        if p == "i": glue("It", A["ow"] + A["it"], none("it"), half("ow", 1))
        glue(p + "A", A[t] + A[a], half(a, 0, 1), {**half(t, 0, 1), **half(a, 0, -1)}); glue(p + "B", A[a] + A[b], none(b), none(a)); glue(p + "C", A[b] + A[c], none(c), {**half(b, -1), **{g: (n, 0) for g, n in v(c).items()}})
    IXs, IYs = {g: n for n, g in IX.items()}, {g: n for n, g in IY.items()}; both = {**half("ow", 1), **half("iw", 1)}
    glue("Ix", A["ow"] + A["iw"] + [*IXs], dict.fromkeys(IXs, (0, 0)), {**both, **dict.fromkeys(IXs, (0, 0))}); glue("Iy", [*IXs, *IYs], dict.fromkeys(IYs, (0, 0)), {g: (n / 2, 0) for g, n in IXs.items()})
    seat = {**both, **{g: (0, n / 2) for g, n in IYs.items()}}
    glue("Dm", [*seat, *dam.values()], dict.fromkeys(dam.values(), (0, 0)), {**both, **dict.fromkeys(dam.values(), (0, 0))})
    copies = [f"{s}{k or ''}" for s in order for k in K]; same = defaultdict(list)
    for g, (x, y) in seat.items(): [same[at(x * U * SIZES[k], y * U * SIZES[k])].append(sized(g, k)) for k in ks(g)]
    seen = r.c([*(sized(g, k) for g in seat for k in ks(g)), *copies], "seats")
    for t in K:      # one size at a time, or the table grows too large
        mk(f"markClass {copy(t) if t else r.c(order)} <anchor 0 {MID}> @S{t};")
        pl.append(r.lookup([f"pos mark {r.c(g)} {a} mark @S{t};" for a, g in same.items()], see=[seen]))
    marks = r.c(dict.fromkeys([*num, *(sized(g, k) for g in plain for k in ks(g)), *copies]), "marks"); bases = r.c([*names, Q, Q + "e", Q + "f", *start_of, *start.values(), *blank.values()], "bases")
    text = "languagesystem DFLT dflt; languagesystem egyp dflt;\n" + "\n".join(r.out) + "\n" + feat("ccmp", stage1) + feat("pres", stage2) + f"feature mark {{ lookup FIRST; }} mark;" + feat("mkmk", pl) + f"table GDEF {{ GlyphClassDef {bases}, , {marks}, ; }} GDEF;"
    return text, dict(num=num, sized=[(g, k) for g in plain for k in ks(g)], starts=start_of, wide=wide_, damage=dam, small=order)
