"""Works out how the drawn parts of tools/han/parts*.txt go together into Chinese characters, and writes tools/han/layout_<n>.txt.

    git clone --depth 1 https://github.com/yi-bai/ids build/ids       # which parts a character is made of (MIT licence, tools/han/LICENSE-ids.txt)
    python3 tools/han_fit.py 1                                        # set 1 of han_kit.sets(), 3 to 6 minutes
    python3 tools/han_fit.py 1 冠蔵                                   # only the characters that hold one of these parts, after a change
    python3 tools/han_fit.py worst 100                                # the drawn parts and compositions that fit least well: draw those whole next

The parts are our own drawings. The published fonts are only measured: for each part of a character we look for the box (left, top, right, bottom) in
which our drawing lies closest to the middle of the strokes in three fonts, and take the average of the three boxes. No outline is taken from them.
"""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from functools import lru_cache
import numpy as np
import skia
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize
import han_kit
from square import strokes, _sample

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDS = f"{ROOT}/build/ids/ids_lv1.txt"
FONTS = [("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 2), ("/usr/share/fonts/truetype/wqy/wqy-microhei.ttc", 0), ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 0)]
N = 128                                                     # pixels a character is measured at
OPS = {**han_kit.SPLIT, "⿾": 1, "⿿": 1, "㇯": 2}
PARTS, _ = han_kit.load_parts()


# ---------------------------------------------------------------- what a character is made of
def load():
    out = {}
    for line in open(IDS, encoding="utf8"):
        f = line.rstrip("\n").split("\t") + ["", ""]; out[f[0]] = [re.sub(r"\([^()]*\)$", "", s) for s in (f[1] + ";" + f[2]).split(";") if s]
    return out


MADE = load() if os.path.exists(IDS) else {}
MADE.update({k: [v] for k, v in (line.split() for line in open(f"{han_kit.HERE}/made.txt", encoding="utf8") if line[0] != "#")})
SAME = dict(line.split() for line in open(f"{han_kit.HERE}/same.txt", encoding="utf8") if line[0] != "#")          # radicals and compatibility characters: the character they repeat
LEFT = {"⿰示": "⿰礻", "⿰食": "⿰飠"}                      # the list writes some left-hand forms as the full character

# Parts that split around another one, named by the parts they really stand in
SPLIT = [("⿸攸(.)", "⿲亻丨⿱夂\\1"), ("⿸𭤨(.)", "⿰方⿱𠂉\\1"), ("⿸䧹(.)", "⿸广⿱⿰亻隹\\1"), ("⿸雁(.)", "⿸厂⿱⿰亻隹\\1"), ("⿸厌(.)", "⿸厂⿱犬\\1"), ("⿴衣(.)", "⿳亠\\1𧘇"),
         ("⿴辡(.)", "⿲辛\\1辛"), ("⿴行(.)", "⿲彳\\1亍"), ("⿹頃(.)", "⿰⿱匕\\1頁"), ("⿹顷(.)", "⿰⿱匕\\1页")]


@lru_cache(None)
def compositions(c):
    if c in SAME:                                           # its own form may keep the full 示 on the left
        return tuple(dict.fromkeys(y for x in compositions(SAME[c]) for y in (x, x.replace("⿰礻", "⿰示"))))
    out = []; list_ = [re.sub(r"\[[^\]]*\]", "", s) for s in MADE.get(c, [])]
    for s in list(dict.fromkeys([re.sub(a, b, s) for s in list_ for a, b in SPLIT if re.search(a, s)] + list_)):
        for t in [s.replace(a, b) for a, b in LEFT.items() if a in s] + [s]:
            t = re.sub(r"\[[^\]]*\]", "", t)
            if t and t != c and not set(t) & set("#{㇯?") and t not in out:
                out.append(t)
    return out[:7]


@lru_cache(None)
def ready(x):
    """Can it be made from the drawn parts?"""
    return x in PARTS or any(all(y in OPS or y != x and ready(y) for y in t) for t in compositions(x))


def tree(t):
    x = t.pop(0)
    return (x, *(tree(t) for _ in range(OPS[x]))) if x in OPS else x


def variant(x, op, i):
    """A part on the left or on top has a form of its own, where one is drawn."""
    if isinstance(x, str) and i == 0:
        for ops, end in (("⿰⿲", "l"), ("⿱⿳", "t"), ("⿺⿸⿵", "w")):
            if op in ops and x + end in PARTS:
                return x + end
    return x


# ---------------------------------------------------------------- measuring
def feats(xy, t, weight=9):
    """Points with the direction of their stroke, so that a level stroke is not matched to an upright."""
    a = 2 * np.arctan2(t[:, 1], t[:, 0]); return np.c_[xy, weight * np.cos(a), weight * np.sin(a)]


FT = [skia.Font(skia.Typeface.MakeFromFile(f, i), N) for f, i in FONTS] if all(os.path.exists(f) for f, _ in FONTS) else []


@lru_cache(None)
def target(c, k):
    """The middle of the strokes of a character in published font k."""
    f = FT[k]
    if c in SAME and not f.unicharToGlyph(ord(c)):          # no font shows it: like the character it repeats
        c = SAME[c]
    if len(c) > 1 or not f.unicharToGlyph(ord(c)):
        return None
    s = skia.Surface(N, N); s.getCanvas().drawString(c, 0, N * .88, f, skia.Paint(AntiAlias=True)); a = s.makeImageSnapshot().toarray()[:, :, 3] > 110
    y, x = np.nonzero(skeletonize(a)); q = np.c_[x + .5, y + .5] * 100 / N
    if len(q) < 4:
        return None
    _, i = cKDTree(q).query(q, k=min(7, len(q))); d = q[i] - q[i].mean(1, keepdims=True); _, v = np.linalg.eigh(np.einsum("nij,nik->njk", d, d))
    return feats(q, v[:, :, 1])


@lru_cache(None)
def drawn(name):
    """A drawn part as points with directions, in its own square."""
    out = []
    for s in strokes(";".join(PARTS[name]), lambda x, y: (x * 10, y * 10)):
        if hasattr(s, "p"):
            out += _sample(s, 20)
    a = np.array(out); return a[:, :2] / 10, a[:, 2:]


def norm(P):
    lo, hi = P.min(0), P.max(0); return lo, np.maximum(hi - lo, 1e-6)


@lru_cache(None)
def shape(node):
    """A component in its own box: points 0 to 1, directions, size, [(part, (x, y, width, height))]."""
    if node in PARTS:
        P, T = drawn(node); lo, sz = norm(P); flat = sz <= 1; sc = np.where(flat, 1, sz); o = np.where(flat, .5 - lo, -lo / sc)
        return (P - lo) / sz * ~flat, T, sz, [(node, (o[0], o[1], 1 / sc[0], 1 / sc[1]))]
    r = layout(node)
    if r is None:
        return None
    P, T, L = r[:3]; lo, sz = norm(P); return (P - lo) / sz, T, sz, [(n, ((m[0] - lo[0]) / sz[0], (m[1] - lo[1]) / sz[1], m[2] / sz[0], m[3] / sz[1])) for n, m in L]


def build(kids, B):
    Ps, Ts, L = [], [], []
    for (P, T, _, ls), b in zip(kids, B):
        o = np.array(b[:2]); s = np.array([b[2] - b[0], b[3] - b[1]]); Ps.append(o + P * s); T = T * s if min(s) > .5 else T
        Ts.append(T / np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-6)); L += [(n, (o[0] + m[0] * s[0], o[1] + m[1] * s[1], m[2] * s[0], m[3] * s[1])) for n, m in ls]
    return Ps, Ts, L


def guess(op, kids):
    """Boxes to start from. Side by side or on top of each other, a part gets room by the number of strokes that need it."""
    f = (6, 6, 94, 94)
    if op not in "⿰⿲⿱⿳":
        return [list(b) for b in {"⿴": [f, (27, 28, 73, 76)], "⿵": [f, (26, 36, 74, 90)], "⿶": [f, (28, 8, 72, 72)], "⿷": [f, (26, 22, 90, 76)], "⿸": [f, (26, 28, 94, 94)], "⿹": [f, (8, 36, 68, 92)],
                                 "⿺": [f, (38, 6, 94, 74)]}.get(op, [f, f])]
    ax = 0 if op in "⿰⿲" else 1; B = [list(f) for _ in kids]
    w = np.array([max(.6, np.abs(T[:, 1 - ax]).sum() / (sz[1 - ax] / 2)) ** .62 * (.35 + .65 * min(1, sz[ax] / 88)) for _, T, sz, _ in kids]); w = w / sum(w) * (88 - 8 * (len(kids) - 1)); x = 6
    for b, v in zip(B, w):
        b[ax], b[ax + 2] = x, x + v; x += v + 8
    return B


def fit(kids, B, Q, rounds=14):
    """Moves and stretches the boxes until our points lie on the published strokes Q. Returns them and the average distance."""
    B = [list(b) for b in B]; tq = cKDTree(Q); own = np.concatenate([[k] * len(kid[0]) for k, kid in enumerate(kids)]); U = np.concatenate([k[0] for k in kids])
    for n in range(rounds):
        Ps, Ts, _ = build(kids, B); F = np.concatenate([feats(p, t) for p, t in zip(Ps, Ts)]); d1, i1 = tq.query(F); d2, i2 = cKDTree(F).query(Q)
        cap = max(6, 26 - 2 * n); w1 = np.where(d1 < cap, 1, .15); w2 = np.where(d2 < cap, 1, .15)
        for k, kid in enumerate(kids):
            a = own == k; b = own[i2] == k
            for ax in (0, 1):
                u = np.r_[U[a, ax], U[i2[b], ax]]; v = np.r_[Q[i1[a], ax], Q[b, ax]]; w = np.r_[w1[a], w2[b]]
                if len(u) < 4:
                    continue
                if kid[2][ax] <= 1:                         # a straight stroke: only its place
                    B[k][ax] = B[k][ax + 2] = (w * v).sum() / w.sum(); continue
                A = np.c_[1 - u, u]; hold = .03 * w.sum() + 1e-6
                s = np.linalg.solve((A * w[:, None]).T @ A + hold * np.eye(2), (A * w[:, None]).T @ v + hold * np.array([B[k][ax], B[k][ax + 2]]))
                if s[1] - s[0] > 4:
                    B[k][ax], B[k][ax + 2] = s
    for b in B:
        for ax in (0, 1):
            lo, hi = sorted((b[ax], b[ax + 2])); flat = hi - lo < 1; b[ax], b[ax + 2] = max(lo, 4), min(hi, 97)
            if flat:
                b[ax] = b[ax + 2] = min(max(lo, 4), 97)
    return B, float(np.mean(np.minimum(np.r_[d1, d2], 20)))


@lru_cache(None)
def layout(node):
    """The best way to put a character together: (points, directions, [(part, place)], boxes, components, distance)."""
    if not isinstance(node, str):
        return arrange(node, None)
    best = None
    for t in compositions(node):
        if all(x in OPS or x != node and ready(x) for x in t):
            try:
                r = arrange(tree(list(t)), node)
            except (IndexError, KeyError):
                continue
            if r and (best is None or r[5] < best[5] * .93):
                best = r
            if best and best[5] < 1.6:
                break
    return best


def arrange(tr, node):
    op = tr[0]; names = [variant(k, op, i) for i, k in enumerate(tr[1:])]; kids = [shape(k) for k in names]
    if any(k is None for k in kids):
        return None
    B = guess(op, kids); err = 0
    while node:                                             # a component that is no character of its own cannot be measured alone: fit its parts here instead
        k = next((k for k, x in enumerate(names) if x not in PARTS and (not isinstance(x, str) or target(x, 0) is None) and layout(x) and len(kids) < 9), None)
        if k is None:
            break
        r = layout(names[k]); lo, sz = norm(r[0]); b = B[k]; sx, sy = (b[2] - b[0]) / sz[0], (b[3] - b[1]) / sz[1]
        B[k:k + 1] = [[b[0] + (q[0] - lo[0]) * sx, b[1] + (q[1] - lo[1]) * sy, b[0] + (q[2] - lo[0]) * sx, b[1] + (q[3] - lo[1]) * sy] for q in r[3]]
        kids[k:k + 1] = [shape(q) for q in r[4]]; names[k:k + 1] = r[4]
    B, err = settle(kids, B, node) if node else (B, 0)
    if err > 2.6 and len(kids) == 2 and op in "⿰⿱⿺⿸⿵":         # it may have settled in the wrong place: start again with other shares of the room
        whole = [6.0, 6.0, 94.0, 94.0]
        for share in (28, 40, 60, 72):
            S = {"⿰": [[6, 6, share - 4, 94], [share + 4, 6, 94, 94]], "⿱": [[6, 6, 94, share - 4], [6, share + 4, 94, 94]], "⿺": [whole, [share + 8, 6, 94, 78]], "⿸": [whole, [26, share, 94, 94]], "⿵": [whole, [20, share, 80, 94]]}[op]
            S, e = settle(kids, S, node)
            if e < err * .95:
                B, err = S, e
    Ps, Ts, L = build(kids, B); return np.concatenate(Ps), np.concatenate(Ts), L, [list(map(float, b)) for b in B], names, err


def settle(kids, B, c):
    """The boxes in each published font, averaged without the fonts that draw another form of the character."""
    res = [fit(kids, B, Q) for Q in (target(c, k) for k in range(len(FT))) if Q is not None]
    if not res:
        return B, 0
    e = np.array([r[1] for r in res]); good = e < e.min() * 1.5 + .3
    return np.average([r[0] for r, g in zip(res, good) if g], axis=0, weights=(1 / (e + .3) ** 2)[good]), float(e.min())


def place(c):
    """(character, [(part, place)], distance from the closest published font), or None where a part is not drawn yet."""
    if c in PARTS or c in SAME and (SAME[c] in PARTS or layout(c) is None):
        x = c if c in PARTS else SAME[c]
        if x not in PARTS and layout(x) is None:
            return c, None, None
        P, T = drawn(x) if x in PARTS else layout(x)[:2]; lo, sz = norm(P); kid = shape(x); B, e = settle([kid], [[*lo, *(lo + np.where(sz > 1, sz, 0))]], c); return c, build([kid], B)[2], e
    r = layout(c) if ready(c) else None; return c, r and r[2], r[5] if r else None


def everything(chars):
    from multiprocessing import get_context
    with get_context("fork").Pool() as pool:
        return pool.map(place, sorted(chars), chunksize=20)


# ---------------------------------------------------------------- writing
def made(c, deep=0):
    """What a character is made of. A rare part that few fonts can show is named by its own parts."""
    A = compositions(c)
    if not A:
        return c if deep else "-"
    return "".join(x if x in OPS or ord(x) < 0x20000 and not 0xE000 <= ord(x) < 0xF900 or deep > 3 else made(x, deep + 1) for x in A[0])


def holds(c, parts, deep=0):
    return c in parts or c not in PARTS and deep < 9 and any(holds(x, parts, deep + 1) for x in {x for s in compositions(c)[:2] for x in s} - set(OPS) - {c})


def mouth(c, L):
    """口 on the left always stands at one height. Its short sides say little about where it ends, so the search sometimes stretches it."""
    if L and made(c).startswith("⿰口") and L[0][0] == "口" and L[0][1][3] > 0.72:
        x, _, w, _ = L[0][1]; L = [("口", (max(x, 7.0) if w > 0.33 else x, 7.8, min(w, 0.3), 0.69)), *L[1:]]
    return L


def main(n, only=""):
    R = [(c, mouth(c, L), d) for c, L, d in everything(c for c in han_kit.sets()[n] if not only or holds(c, only))]; bad = [c for c, L, _ in R if L is None]
    old = f"{han_kit.HERE}/layout_{n}.txt"; new = {c for c, L, _ in R if L}
    keep = [line for line in open(old, encoding="utf8") if line[0] != "#" and line[0] not in new] if only else []
    with open(old, "w", encoding="utf8") as f:
        f.write("# character, what it is made of, then part:x,y,width,height. x and y in tenths, sizes in thousandths of the part as drawn. Written by tools/han_fit.py\n")
        f.writelines(sorted(keep + [f"{c} {made(c)} " + " ".join(f"{k}:{round(x * 10)},{round(y * 10)},{round(w * 1000)},{round(h * 1000)}" for k, (x, y, w, h) in L) + "\n" for c, L, _ in R if L]))
    E = sorted(((e, c) for c, L, e in R if L), reverse=True)
    print(f"set {n}: {len(E)} characters, average distance {np.mean([e for e, _ in E]):.2f} of 100. Not made: {len(bad)} {' '.join(bad[:40])}\nLeast close: " + " ".join(f"{c}{e:.1f}" for e, c in E[:60]))


def worst(k):
    """Components by how badly they fit and how many characters use them."""
    use = collections.Counter()

    def walk(c, seen):
        for x in (compositions(c) or [""])[0] if c not in PARTS else "":
            if x not in OPS and x not in seen:
                seen.add(x); walk(x, seen)
    S = han_kit.sets()
    for c in S["1"] | S["2"]:
        s = set(); walk(c, s); use.update(s - {c})
    R = everything([x for x, v in use.items() if x not in PARTS and v > 3])
    print(" ".join(f"{c}{e:.1f}x{use[c]}" for _, c, e in sorted(((e * use[c] ** .5, c, e) for c, L, e in R if L), reverse=True)[:k]))


if __name__ == "__main__":
    worst(int(sys.argv[2])) if sys.argv[1] == "worst" else main(*sys.argv[1:3])
