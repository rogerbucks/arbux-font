"""Works out how the drawn parts of tools/han/parts*.txt go together into Chinese characters, and writes tools/han/layout_<n>.txt.

    git clone --depth 1 https://github.com/yi-bai/ids build/ids       # which parts a character is made of (MIT licence, tools/han/LICENSE-ids.txt)
    python3 tools/han_fit.py 1                                        # set 1 of han_kit.sets(), 3 to 6 minutes
    python3 tools/han_fit.py 1 冠蔵                                   # only the characters that hold one of these parts, after a change
    python3 tools/han_fit.py worst 100                                # the drawn parts and compositions that fit least well: draw those whole next
    python3 tools/han_fit.py 6 𠁁𠆺 hard                              # only these characters, with a long search: for those that settled in the wrong place

The parts are our own drawings. The published fonts are only measured: for each part of a character we look for the box (left, top, right, bottom) in
which our drawing lies closest to the middle of the strokes in three fonts, and take the average of the three boxes. No outline is taken from them.
"""
import collections, glob, json, os, re, sys, unicodedata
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
ENDS = 5                                                    # a loose end counts as much as this many points of a stroke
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
SAME.update({chr(u): unicodedata.normalize("NFD", chr(u)) for u in range(0x2F800, 0x2FA1E)})
LEFT = {"⿰示": "⿰礻", "⿰食": "⿰飠"}                      # the list writes some left-hand forms as the full character

# Parts that split around another one, named by the parts they really stand in
SPLIT = [("(?<=.)⿼コ一", "彐"), ("⿸攸(.)", "⿲亻丨⿱夂\\1"), ("⿸𭤨(.)", "⿰方⿱𠂉\\1"), ("⿸䧹(.)", "⿸广⿱⿰亻隹\\1"), ("⿸雁(.)", "⿸厂⿱⿰亻隹\\1"), ("⿸厌(.)", "⿸厂⿱犬\\1"), ("⿴衣(.)", "⿳亠\\1𧘇"),
         ("⿴辡(.)", "⿲辛\\1辛"), ("⿴行(.)", "⿲彳\\1亍"), ("⿹頃(.)", "⿰⿱匕\\1頁"), ("⿹顷(.)", "⿰⿱匕\\1页"),
         ("⿱鹿(.)$", "⿸鹿\\1"), ("⿰光(.)", "⿺光\\1"), ("⿰瓜(.)", "⿺瓜\\1"), ("⿰鼠(.)", "⿺鼠\\1"), ("⿰麦(.)", "⿺麦\\1"), ("⿰麥(.)", "⿺麥\\1"), ("⿺⿱甶儿(.)", "⿺鬼\\1"),
         ("⿻几二", "𲋄"), ("⿻⿱了一⺊", "𤴔"), ("⿺𠃊㠯", "\ue0f1"), ("⿺𠃊⿱丿㠯", "\ue0f1"), ("(?<=.)⿻甲一", "\ue0f2")]


@lru_cache(None)
def compositions(c):
    if c in SAME and c not in MADE:                                           # its own form may keep the full 示 on the left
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
        for ops, end in (("⿰⿲", "l"), ("⿱⿳", "t"), ("⿺⿸⿵⿹", "w")):
            if op in ops and x + end in PARTS:
                return x + end
    return x


# ---------------------------------------------------------------- measuring
def feats(xy, t, weight=9):
    """Points with the direction of their stroke, so that a level stroke is not matched to an upright."""
    a = 2 * np.arctan2(t[:, 1], t[:, 0]); return np.column_stack((xy, weight * np.cos(a), weight * np.sin(a)))


FT = [skia.Font(skia.Typeface.MakeFromFile(f, i), N) for f, i in FONTS] if all(os.path.exists(f) for f, _ in FONTS) else []


def middle(a, mid, em):
    """The middle of the strokes in a picture, as points with directions, and the loose ends. mid: the middle of the square in the picture, em: its size."""
    y, x = np.nonzero(skeletonize(a)); q = (np.c_[x + .5, y + .5] - np.array(mid)) * 100 / em + 50
    if len(q) < 4:
        return None
    _, i = cKDTree(q).query(q, k=min(7, len(q))); d = q[i] - q[i].mean(1, keepdims=True); _, v = np.linalg.eigh(np.einsum("nij,nik->njk", d, d))
    n = np.array([len(j) for j in cKDTree(np.c_[x, y]).query_ball_point(np.c_[x, y], 1.5)]); e = np.flatnonzero(n == 2)                       # the loose ends of its strokes, with the way they point
    far = [q[cKDTree(q).query_ball_point(q[j], 5)].mean(0) for j in e]; out = q[e] - np.array(far).reshape(-1, 2)
    q, e = feats(q, v[:, :, 1])[np.isin((x + 2 * y) % 5, (0, 1, 3) if em < 150 else (0, 2))], np.c_[q[e], out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-6)]
    return q, e


def trees(q, e):
    """The points with all that is needed to search among them, and a thinned set for quick trials."""
    few = q[np.random.default_rng(1).random(len(q)) < .45]; return q, e, cKDTree(q), cKDTree(e[:, :2]) if len(e) else None, few, cKDTree(few)


CHARTS = {}


def chart(c, k):
    """The same for a character that only the charts of Unicode show (tools/han_charts.py)."""
    if not CHARTS:
        CHARTS[""] = ()
        for f in sorted(glob.glob(f"{ROOT}/build/charts/*_middle.npz")):
            z = np.load(f); q, e, a, b = z["q"], z["e"], z["at"], z["ends"]
            for i, u in enumerate(z["code"].tolist()):
                CHARTS.setdefault(chr(u), []).append((q[a[i]:a[i + 1]], e[b[i]:b[i + 1]]))
    v = CHARTS.get(c, ()); r = v[k] if k < len(v) else None
    return r and trees(*(x.astype(float) for x in r))


@lru_cache(20000)
def target(c, k):
    """The middle of the strokes of a character in published font k."""
    if len(c) == 1 and ord(c) > 0x1FFFF:
        return chart(c, k)
    f = FT[k]
    if c in SAME and not f.unicharToGlyph(ord(c)):          # no font shows it: like the character it repeats
        c = SAME[c]
    if len(c) > 1 or not f.unicharToGlyph(ord(c)):
        return None
    s = skia.Surface(N, N); s.getCanvas().drawString(c, 0, N * .88, f, skia.Paint(AntiAlias=True)); a = s.makeImageSnapshot().toarray()[:, :, 3] > 110
    r = middle(a, (N / 2, N / 2), N); return r and trees(*r)


@lru_cache(None)
def drawn(name):
    """A drawn part as points with directions, in its own square. The third number marks a loose end: 1 the last point of a stroke, -1 the first."""
    out = []; own = []
    for k, s in enumerate(s for s in strokes(";".join(PARTS[name]), lambda x, y: (x * 10, y * 10)) if hasattr(s, "p")):
        v = _sample(s, 24); out += v; own += [k] * len(v)
    a = np.array(out); P, own = a[:, :2] / 10, np.array(own); end = np.zeros(len(P))
    for k in set(own):
        i = np.flatnonzero(own == k); rest = P[own != k]
        for j, way in ((i[0], -1), (i[-1], 1)):
            if np.linalg.norm(P[i[0]] - P[i[-1]]) > 3 and (not len(rest) or np.linalg.norm(rest - P[j], axis=1).min() > 4):
                end[j] = way
    return P, np.c_[a[:, 2:4], end]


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
        o = np.array(b[:2]); s = np.array([b[2] - b[0], b[3] - b[1]]); Ps.append(o + P * s); t = T[:, :2] * s ** .6 if min(s) > .5 else T[:, :2]
        Ts.append(np.c_[t / np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-6), T[:, 2]]); L += [(n, (o[0] + m[0] * s[0], o[1] + m[1] * s[1], m[2] * s[0], m[3] * s[1])) for n, m in ls]
    return Ps, Ts, L


def guess(op, kids):
    """Boxes to start from. Side by side or on top of each other, a part gets room by the number of strokes that need it."""
    f = (6, 6, 94, 94)
    if op not in "⿰⿲⿱⿳":
        return [list(b) for b in {"⿴": [f, (27, 28, 73, 76)], "⿵": [f, (26, 36, 74, 90)], "⿶": [f, (28, 8, 72, 72)], "⿷": [f, (26, 22, 90, 76)], "⿸": [f, (26, 28, 94, 94)], "⿹": [f, (8, 36, 68, 92)],
                                 "⿺": [f, (38, 6, 94, 74)]}.get(op, [f] * len(kids))]
    ax = 0 if op in "⿰⿲" else 1; B = [list(f) for _ in kids]
    w = np.array([max(.6, np.abs(T[:, 1 - ax]).sum() / (sz[1 - ax] / 2)) ** .62 * (.35 + .65 * min(1, sz[ax] / 88)) for _, T, sz, _ in kids]); w = w / sum(w) * (88 - 8 * (len(kids) - 1)); x = 6
    for b, v in zip(B, w):
        b[ax], b[ax + 2] = x, x + v; x += v + 8
    return B


@lru_cache(None)
def least(name):
    """How small a part may get, width and height: its parallel strokes need room."""
    P, T = drawn(name); out = []; wide = np.ptp(P, axis=0)
    for ax in (0, 1):
        v = np.sort(P[np.abs(T[:, 1 - ax]) > .92 * np.hypot(T[:, 0], T[:, 1]), ax]); out.append(max(4 if name in "丿冖" or min(wide) < 14 else 9, 7 * (np.diff(v) > 6).sum()))      # flatter than a stroke and a half it would look like one line
    return out


DOT = (17, 21)                                              # a dot is never larger


def fit(kids, B, Q, rounds=14, reach=26, rough=False):
    """Moves and stretches the boxes until our points lie on the published strokes Q. Returns them and the average distance. rough: with fewer points, to choose between trials."""
    B = np.array(B, float); Q, E, tq, te, *few = Q; Q, tq = few if rough else (Q, tq); K = len(kids); own = np.repeat(np.arange(K), [len(k[0]) for k in kids]); U = np.concatenate([k[0] for k in kids]); T = np.concatenate([k[1] for k in kids])
    if rough:
        some = (np.arange(len(U)) % 2 == 0) | (T[:, 2] != 0); own, U, T = own[some], U[some], T[some]
    room = np.array([least(k[3][0][0]) if len(k[3]) == 1 else (4, 4) for k in kids]); dots = [i for i, k in enumerate(kids) if len(k[3]) == 1 and k[3][0][0] == "丶"]
    flat = np.array([k[2] <= 1 for k in kids]); j = np.flatnonzero(T[:, 2]); m = min(3, len(E)) if te is not None and len(j) else 0; Uj, oj = U[j], own[j]
    for n in range(rounds):
        size = B[:, 2:] - B[:, :2]; X = B[own, :2] + U * size[own]; D = T[:, :2] * np.where(size.min(1, keepdims=True) > .5, np.maximum(size, 1e-6) ** .6, 1)[own]; D /= np.maximum(np.sqrt((D * D).sum(1, keepdims=True)), 1e-6)
        F = feats(X, D); d1, i1 = tq.query(F); d2, i2 = cKDTree(F, balanced_tree=False, compact_nodes=False).query(Q)
        cap = max(6, reach - 2 * n); w1 = np.where(d1 < cap, 1, .15); w2 = np.where(d2 < cap, 1, .15)
        o, u, v, w = [own, own[i2]], [U, U[i2]], [Q[i1, :2], Q[:, :2]], [w1, w2]
        if m:                                               # a loose end belongs to a loose end that points the same way: this gives the length of a stroke
            d, i = te.query(X[j], k=m); d, i = d.reshape(-1, m), i.reshape(-1, m); same = np.einsum("nki,ni->nk", E[i][:, :, 2:], D[j] * T[j, 2:]); d = np.where(same > .35, d, 99); b = d.argmin(1); r = np.arange(len(j))
            o.append(oj); u.append(Uj); v.append(E[i[r, b], :2]); w.append(np.where(d[r, b] < max(10, cap * .7), ENDS, 0))
        o, u, v, w = np.concatenate(o), np.concatenate(u), np.concatenate(v), np.concatenate(w); total = np.bincount(o, w, K); some = np.bincount(o, minlength=K) > 3; hold = .03 * total + 1e-6
        for ax in (0, 1):
            x, y = u[:, ax], v[:, ax]; wx = w * x; add = lambda z: np.bincount(o, z, K); sx, sxx, sy, sxy = add(wx), add(wx * x), add(w * y), add(wx * y)
            a, c = total - 2 * sx + sxx + hold, sxx + hold; b = sx - sxx; p, q = sy - sxy + hold * B[:, ax], sxy + hold * B[:, ax + 2]; det = a * c - b * b      # least squares for the two sides of each box
            lo, hi = (c * p - b * q) / det, (a * q - b * p) / det; one = flat[:, ax]; go = some & ~one & (hi - lo > room[:, ax])
            B[go, ax], B[go, ax + 2] = lo[go], hi[go]; go = some & one; B[go, ax] = B[go, ax + 2] = (sy / np.maximum(total, 1e-9))[go]      # a straight stroke: only its place
            for i in dots:                                  # a dot stays a dot: next to a long line it would else be pulled out into a line of its own
                if B[i, ax + 2] - B[i, ax] > DOT[ax]:
                    c = (B[i, ax] + B[i, ax + 2]) / 2; B[i, ax], B[i, ax + 2] = c - DOT[ax] / 2, c + DOT[ax] / 2
    if K > 1:                                               # two parts must not lie on the same published stroke
        q = Q[i1[d1 < 6]]; o = own[d1 < 6]; key = (q[:, 0] // 4 * 30 + q[:, 1] // 4) * 9 + np.round(np.arctan2(q[:, 3], q[:, 2]) * 4 / np.pi) + 4
        hit = np.unique(np.column_stack((key, o)), axis=0); u, n = np.unique(hit[:, 0], return_counts=True); twice = 6 * max(0, (n > 1).mean() - .06) if len(u) else 0
        names = [k[3][0][0] if len(k[3]) == 1 else None for k in kids]; size = np.maximum(B[:, 2:] - B[:, :2], 1)
        twice += sum(.6 * (np.abs(np.log(size[a] / size[b])).max() > .6) for a in range(K) for b in range(a) if names[a] and names[a] == names[b])      # and a part that comes twice keeps about the same size
    else:
        twice = 0
    B = B.tolist()
    for b in B:
        for ax in (0, 1):
            lo, hi = sorted((b[ax], b[ax + 2])); flat = hi - lo < 1; b[ax], b[ax + 2] = max(lo, 4), min(hi, 97)
            if flat:
                b[ax] = b[ax + 2] = min(max(lo, 4), 97)
    return B, float(np.mean(np.minimum(np.concatenate((d1, d2)), 20))) + twice


def book(c):
    """The charts of Unicode show book type. Its thin and thick strokes and small feet never lie as close to our lines as the published sans fonts do."""
    return .9 if isinstance(c, str) and ord(c[0]) > 0x1FFFF else 0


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
            if best and best[5] < 1.6 + book(node):
                break
    return best


def opened(names, kids, B, node):
    """A component that is no character of its own cannot be measured alone: its parts are fitted in the character instead."""
    names, kids, B = list(names), list(kids), [list(b) for b in B]
    while (k := next((k for k, x in enumerate(names) if x not in PARTS and (not isinstance(x, str) or target(x, 0) is None) and layout(x) and len(kids) < 9), None)) is not None:
        r = layout(names[k]); lo, sz = norm(r[0]); b = B[k]; sx, sy = (b[2] - b[0]) / sz[0], (b[3] - b[1]) / sz[1]
        B[k:k + 1] = [[b[0] + (q[0] - lo[0]) * sx, b[1] + (q[1] - lo[1]) * sy, b[0] + (q[2] - lo[0]) * sx, b[1] + (q[3] - lo[1]) * sy] for q in r[3]]
        kids[k:k + 1] = [shape(q) for q in r[4]]; names[k:k + 1] = r[4]
    return names, kids, B


def arrange(tr, node):
    op = tr[0]; names = [variant(k, op, i) for i, k in enumerate(tr[1:])]; kids = [shape(k) for k in names]
    if any(k is None for k in kids):
        return None
    first = [guess(op, kids)]; whole = [6.0, 6.0, 94.0, 94.0]
    if node and len(kids) == 2 and op in "⿰⿱⿺⿸⿵":            # it may settle in the wrong place: also start with other shares of the room
        first += [{"⿰": [[6, 6, x - 4, 94], [x + 4, 6, 94, 94]], "⿱": [[6, 6, 94, x - 4], [6, x + 4, 94, 94]], "⿺": [whole, [x + 8, 6, 94, 78]], "⿸": [whole, [26, x, 94, 94]], "⿵": [whole, [20, x, 80, 94]]}[op] for x in (50, 28, 40, 60, 72)]
    B, err = first[0], 0
    if node:
        best = None
        for n, b in enumerate(first):
            r = opened(names, kids, b, node); r = (*r[:2], *settle(r[1], r[2], node, rounds=9, rough=True))
            if best is None or r[3] < best[3] * (.95 if n else 1):
                best = r
            if best[3] < 1.5 + book(node):
                break
        names, kids, B, err = best; B, err = settle(kids, B, node, rounds=8, reach=16)
    Ps, Ts, L = build(kids, B)
    if node and 1 < len(L) < 16:                    # then every drawn part by itself, a short way from where its component put it
        ks = [shape(n) for n, _ in L]; bs = [[m[0] + lo[0] * m[2], m[1] + lo[1] * m[3], m[0] + hi[0] * m[2], m[1] + hi[1] * m[3]] for (n, m), (lo, hi) in ((l, (lambda P: (P.min(0), P.max(0)))(drawn(l[0])[0])) for l in L)]
        bs, e = settle(ks, bs, node, rounds=10, reach=12)
        if e > 1.2 + book(node):
            bs, e = settle(ks, jolt(ks, bs, node), node, rounds=10, reach=10)
        if e < err:
            B, kids, names, err = bs, ks, [n for n, _ in L], e; Ps, Ts, L = build(kids, B)
    return np.concatenate(Ps), np.concatenate(Ts), L, [list(map(float, b)) for b in B], names, err


def jolt(kids, B, c):
    """A part can stop one stroke too high or too low, because its strokes look alike. Push each part a little, and keep what fits better."""
    best = None
    for Q in (target(c, k) for k in range(len(FT))):
        if Q is not None:
            r = fit(kids, B, Q, 2, 8, True)
            if best is None or r[1] < best[1]:
                best = (*r, Q)
    B, e, Q = best
    for step in (1, 2):
        old = e
        for k, kid in sorted(enumerate(kids), key=lambda x: -len(x[1][0])):
            x0, y0, x1, y1 = B[k]; w, h = x1 - x0, y1 - y0; tries = [(x0, y0 + v, x1, y1 + v) for v in (-9, 9)] + [(x0 + v, y0, x1 + v, y1) for v in (-9, 9)]
            tries += [(x0, y0, x1, y0 + .6 * h), (x0, y1 - .6 * h, x1, y1)] * int(h > 20) + [(x0, y0, x0 + .6 * w, y1), (x1 - .6 * w, y0, x1, y1)] * int(w > 20) + [(x0, y0 - .5 * h, x1, y1), (x0, y0, x1, y1 + .5 * h)] * int(3 < h < 50) + [(x0 - .5 * w, y0, x1, y1), (x0, y0, x1 + .5 * w, y1)] * int(3 < w < 50)
            for b in tries[: 8 if len(kids) > 7 else None]:
                C, f = fit(kids, [*B[:k], list(b), *B[k + 1:]], Q, 5, 12, True)
                if f < e * .97:
                    B, e = C, f
        if step == 1 and e > 1.8 + book(c) and len(kids) < 6:         # two parts that lie on each other: share their room out again
            for k in range(len(kids)):
                for l in range(len(kids)):
                    for ax in (0, 1):
                        lo, hi = min(B[k][ax], B[l][ax]), max(B[k][ax + 2], B[l][ax + 2])
                        if k == l or hi - lo < 30 or min(B[k][ax + 2], B[l][ax + 2]) - max(B[k][ax], B[l][ax]) < 8:
                            continue
                        for part in (.33, .5, .67):
                            C = [list(b) for b in B]; C[k][ax], C[k][ax + 2] = lo, lo + part * (hi - lo) - 3; C[l][ax], C[l][ax + 2] = lo + part * (hi - lo) + 3, hi
                            C, f = fit(kids, C, Q, 6, 14, True)
                            if f < e * .97:
                                B, e = C, f
        if e < 1 + book(c) or e > old * .97:
            break
    return B


def settle(kids, B, c, **how):
    """The boxes in each published font, averaged without the fonts that draw another form of the character."""
    res = [fit(kids, B, Q, **how) for Q in (target(c, k) for k in range(len(FT))) if Q is not None]
    if not res:
        return B, 0
    e = np.array([r[1] for r in res]); good = e < e.min() * 1.5 + .3; first = np.array(res[int(e.argmin())][0]); good &= np.array([np.abs(np.array(r[0]) - first).max() < 13 for r in res])      # and no average of two different answers
    return np.average([r[0] for r, g in zip(res, good) if g], axis=0, weights=(1 / (e + .3) ** 2)[good]), float(e.min())


def place(c):
    """(character, [(part, place)], distance from the closest published font), or None where a part is not drawn yet."""
    if c in PARTS or c in SAME and (SAME[c] in PARTS or layout(c) is None):
        x = c + "s" if c + "s" in PARTS else c if c in PARTS else SAME[c]          # s: standing alone it has a form that differs from the one inside others
        if x not in PARTS and layout(x) is None:
            return c, None, None
        P, T = drawn(x) if x in PARTS else layout(x)[:2]; lo, sz = norm(P); kid = shape(x); B, e = settle([kid], [[*lo, *(lo + np.where(sz > 1, sz, 0))]], c); return c, build([kid], B)[2], e
    try:
        r = layout(c) if ready(c) else None
    except ValueError as e:                                # one odd composition must not stop a run of hours: the character is listed as not made
        print(f"{c} {compositions(c)}: {e}", flush=True); return c, None, None
    return c, r and r[2], r[5] if r else None


def search(c, trials=700):
    """For a character that settled in the wrong place: throws one or two parts somewhere else, again and again, and keeps what lies closer."""
    c, L, e = place(c)
    if not L or len(L) < 2:
        return c, L, e
    rng = np.random.default_rng(ord(c[0])); names = [n for n, _ in L]; ks = [shape(n) for n in names]; ends = [norm(drawn(n)[0]) for n in names]
    now = np.array([[m[0] + lo[0] * m[2], m[1] + lo[1] * m[3], m[0] + (lo + sz)[0] * m[2], m[1] + (lo + sz)[1] * m[3]] for (n, m), (lo, sz) in zip(L, ends)]); found = []
    for Q in (target(c, k) for k in range(3)):
        if Q is None:
            continue
        B, f = fit(ks, now, Q, 6, 12, True); best = B, f
        for t in range(trials):
            C = np.array(B if t % 3 else best[0])
            for k in rng.choice(len(ks), size=min(len(ks), int(rng.integers(1, 3))), replace=False):
                w, h = rng.uniform(16, 90, 2); x, y = rng.uniform(5, 95 - w), rng.uniform(5, 95 - h); flat = ks[k][2] <= 1; C[k] = [x, y, x + w * (not flat[0]), y + h * (not flat[1])]
            C, g = fit(ks, C, Q, 9, 22, True)
            if g < f + .05 * rng.random():
                B, f = C, g
            if g < best[1]:
                best = C, g
        found.append(fit(ks, best[0], Q, 10, 10))
    B, f = min(found, key=lambda r: r[1])
    return (c, build(ks, B)[2], f) if f < e else (c, L, e)


def several(one, chars):
    return [one(c) for c in chars]


def everything(chars, one=place):
    """All characters, on every processor. If the computer runs out of memory and stops a helper, its share is lost without a word: then it is done again here."""
    import time
    from multiprocessing import get_context
    C = sorted(chars); k = 20 if one is place else 2; P = [C[i:i + k] for i in range(0, len(C), k)]
    with get_context("fork").Pool(maxtasksperchild=25) as pool:
        jobs = [pool.apply_async(several, (one, p)) for p in P]; done, since = -1, time.time()
        while (n := sum(j.ready() for j in jobs)) < len(jobs) and time.time() - since < 300:
            if n != done:
                done, since = n, time.time()
            time.sleep(.5)
        return [r for j, p in zip(jobs, P) for r in (j.get() if j.ready() else several(one, p))]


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


def main(n, only="", hard=""):
    R = [(c, mouth(c, L), d) for c, L, d in everything((c for c in han_kit.sets()[n] if not only or (c in only if hard else holds(c, only))), search if hard else place)]; bad = [c for c, L, _ in R if L is None]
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
    worst(int(sys.argv[2])) if sys.argv[1] == "worst" else main(*sys.argv[1:4])
