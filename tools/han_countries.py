"""Chinese characters that countries draw differently: which form each country gets, and where its parts stand.

    python3 tools/han_countries.py 1                # set 1 of han_kit.sets(): puts the form of China in layout_1.txt, and writes the other forms to tools/han/countries_1.txt
    python3 tools/han_countries.py 1 直骨           # only prints these characters
    python3 tools/han_countries.py left 1 J         # the characters of set 1 whose form for Japan still lies furthest from the published one

tools/han/countries.txt lists the parts that differ and who draws them how; the drawings are ours (tools/han/parts12.txt). Noto Sans CJK has a published form of every
character for China, Taiwan, Japan and Korea. It is only measured: for every part with more than one form we take the one that lies closest to it.
A country gets a form only of characters in its own standard. Other parts of the character stay where they are.
"""
import collections, glob, os, re, sys
from functools import lru_cache
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
from scipy.spatial import cKDTree
import han_kit
import han_fit as hf

FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"          # the package fonts-noto-cjk
FACE = dict(J=0, K=1, C=2, T=3)
STANDARD = dict(J="euc_jis_2004", K="euc_kr", T="big5", C=None)
NEAR, CAP = 6, 12                                           # how far round a part its form is judged, and the distance that counts as "not there"
BETTER = .93                                                # another form than today's has to lie this much closer


def families():
    """{part, or parts with +: [(part, countries)]}: all forms that can stand in its place."""
    out = {}
    for line in open(f"{han_kit.HERE}/countries.txt", encoding="utf8"):
        if line.strip() and line[0] != "#":
            forms = [tuple(f.rsplit(":", 1)) for f in line.split()]
            for name, _ in forms:
                if name in out and "+" not in name:                     # a part may start one family and be a member of others
                    continue
                out[name] = [(n, who) for n, who in forms]
    return out


FAMILIES = families()
for _line in open(f"{han_kit.HERE}/countries.txt", encoding="utf8"):    # the family that a part starts comes first
    if _line.strip() and _line[0] != "#":
        _forms = [tuple(f.rsplit(":", 1)) for f in _line.split()]; FAMILIES[_forms[0][0]] = _forms


def fonts():
    global FT
    FT = {k: skia.Font(skia.Typeface.MakeFromFile(FONT, i), hf.N) for k, i in FACE.items()}


FT = {}


def glyph(c, who):
    return FT[who].unicharToGlyph(ord(c))


@lru_cache(4000)
def target(c, who):
    if not glyph(c, who):
        return None
    s = skia.Surface(hf.N, hf.N); s.getCanvas().drawString(c, 0, hf.N * .88, FT[who], skia.Paint(AntiAlias=True))
    r = hf.middle(s.makeImageSnapshot().toarray()[:, :, 3] > 110, (hf.N / 2, hf.N / 2), hf.N); return r and hf.trees(*r)


def standard(c, who):
    code = STANDARD[who]
    try:
        return not code or bool(c.encode(code))
    except UnicodeEncodeError:
        return False


# ---------------------------------------------------------------- parts and their boxes
def box(part, m):
    P = hf.drawn(part)[0]; lo, hi = P.min(0), P.max(0); return [m[0] + lo[0] * m[2], m[1] + lo[1] * m[3], m[0] + hi[0] * m[2], m[1] + hi[1] * m[3]]


def place(part, b):
    """Where a part has to stand so that it fills the box: (x, y, width, height)."""
    P = hf.drawn(part)[0]; lo, hi = P.min(0), P.max(0); f = [(b[i + 2] - b[i]) / (hi[i] - lo[i]) if hi[i] - lo[i] > 1 else 1 for i in (0, 1)]
    return b[0] - lo[0] * f[0], b[1] - lo[1] * f[1], *f


def cloud(ps):
    """The points of a character with their directions, as han_fit measures them."""
    kids = [hf.shape(k) for k, _ in ps]; X, D = [], []
    for kid, (k, m) in zip(kids, ps):
        b = np.array(box(k, m)); s = b[2:] - b[:2]; X.append(b[:2] + kid[0] * s); t = kid[1][:, :2] * (np.maximum(s, 1e-6) if s.min() > .5 else 1)
        D.append(t / np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-6))
    return hf.feats(np.concatenate(X), np.concatenate(D))


def apart(ps, Q, b):
    """How far the character lies from the published strokes in and near the box b."""
    F, q = cloud(ps), Q[0]; near = lambda a: (a[:, 0] > b[0] - NEAR) & (a[:, 0] < b[2] + NEAR) & (a[:, 1] > b[1] - NEAR) & (a[:, 1] < b[3] + NEAR)
    d1, d2 = Q[2].query(F)[0][near(F)], cKDTree(F).query(q)[0][near(q)]
    return float((np.minimum(d1, CAP) ** 2).mean() + (np.minimum(d2, CAP) ** 2).mean()) if len(d1) and len(d2) else 99.


def swapped(ps, at, n, part, Q):
    """The character with another form in place of the n parts from number at on, moved to where the published strokes are."""
    bs = [box(k, m) for k, m in ps]; old = bs[at:at + n]; b = [min(x[0] for x in old), min(x[1] for x in old), max(x[2] for x in old), max(x[3] for x in old)]
    rest = [i for i in range(len(ps)) if not at <= i < at + n]
    if n > 1 or part[0] in "言户戶戸戻麻":                          # the loose dot that tools/han_dots.py put on top goes with it
        rest = [i for i in rest if not (ps[i][0] == "丶v" and b[0] < (bs[i][0] + bs[i][2]) / 2 < b[2] and b[1] - 12 < bs[i][1] < b[1] + .3 * (b[3] - b[1]))]
    names = [part] + [ps[i][0] for i in rest]; B = [b] + [bs[i] for i in rest]; C, _ = hf.fit([hf.shape(k) for k in names], B, Q, rounds=8, reach=14)
    C = [new if abs(new - was) < 14 else was for new, was in zip(C[0], b)]                # it stays about where it was
    if part == "兹t.J":                                          # no wider than the line it stands in for
        C = [max(C[0], b[0]), C[1], min(C[2], b[2]), C[3]]
    if part[0] == "㕣":                                         # its legs start on the line of the frame, not above it
        C = [C[0], *next((bs[i][1:2] for i in rest if ps[i][0][0] == "冂" and abs(bs[i][1] - C[1]) < 5), C[1:2]), *C[2:]]
    here = min(at, len(rest)); return [ps[i] for i in rest[:here]] + [(part, place(part, C))] + [ps[i] for i in rest[here:]]


def choose(c, ps, who):
    """The parts of c as a country draws them, and which parts changed."""
    Q = target(c, who); changed = []
    if Q is None:
        return ps, changed
    whole = FAMILIES.get("=" + c)
    if whole:
        bs = [box(k, m) for k, m in ps]; b = (min(x[0] for x in bs), min(x[1] for x in bs), max(x[2] for x in bs), max(x[3] for x in bs))
        best = min((((ps if n[0] == "=" else [(n, place(n, b))]), n) for n, w in whole if who in w), key=lambda x: apart(x[0], Q, (0, 0, 100, 100)))
        return best[0], [] if best[1][0] == "=" else [best[1]]
    i = 0
    while i < len(ps):
        key, n = next(((k, n) for n in (3, 2, 1) for k in ["+".join(p for p, _ in ps[i:i + n])] if k in FAMILIES and i + n <= len(ps)), (None, 1))
        if key == "一+尸" or key == "一+尸w":                # only a line right above it, of about its width
            a, b = box(*ps[i]), box(*ps[i + 1])
            if not (0 < b[1] - a[1] < 24 and a[0] - 8 < b[0] and b[2] < a[2] + 8):
                key, n = (ps[i][0], 1) if ps[i][0] in FAMILIES else (None, 1)
        if key:
            bs = [box(k, m) for k, m in ps[i:i + n]]; b = (min(x[0] for x in bs), min(x[1] for x in bs), max(x[2] for x in bs), max(x[3] for x in bs)); tries = []
            for name, w in FAMILIES[key]:
                if who in w or name == key:
                    new = ps if name == key else swapped(ps, i, n, name, Q) if "+" not in name else None
                    if new:
                        far = min(apart(new, Q, b), apart(swapped(ps, i, 1, name, Q), Q, b)) if name == key and n == 1 else apart(new, Q, b)      # today's form also gets the chance to move
                        tries.append((far * (1 if who in w else 1.25) * (BETTER if name == key else 1), name, new))
            _, name, new = min(tries, key=lambda x: x[0])
            if name != key:
                changed.append(name); i -= sum(1 for k, _ in ps[:i] if k == "丶v") - sum(1 for k, _ in new[:i] if k == "丶v"); ps, n = new, 1
        i += n
    return ps, changed


def _job(x):
    c, made, ps = x; home, ch = choose(c, ps, "C"); out = {}
    for who in "TJK":
        if standard(c, who) and glyph(c, who) != glyph(c, "C") or standard(c, who) and ch:
            new, changed = choose(c, home, who)
            if changed:
                out.setdefault(tuple(changed), [new, ""])[1] += who
    return c, made, home, ch, out


def row(ps):
    return " ".join(f"{k}:{round(m[0] * 10)},{round(m[1] * 10)},{round(m[2] * 1000)},{round(m[3] * 1000)}" for k, m in ps)


def main(n, only=None):
    from multiprocessing import Pool
    L = han_kit.layout(n); todo = [(c, made, ps) for c, (made, ps) in L.items() if not only or c in only]
    with Pool(initializer=fonts) as pool:
        R = pool.map(_job, todo, chunksize=20)
    count = collections.Counter(who for *_, out in R for _, whos in out.values() for who in whos); home = [r for r in R if r[3]]
    print(f"set {n}: {len(R)} characters. The form of China changed in {len(home)}: {''.join(r[0] for r in home)[:200]}\nforms: {sum(len(r[4]) for r in R)} drawings; " + ", ".join(f"{k} {v}" for k, v in count.items()))
    used = collections.Counter((k, w) for *_, out in R for ks, (_, ws) in out.items() for k in ks for w in ws); print(" ".join(f"{k}{w}{v}" for (k, w), v in used.most_common()))
    if only:
        return R
    path = f"{han_kit.HERE}/layout_{n}.txt"; lines = open(path, encoding="utf8").read().split("\n"); new = {c: f"{c} {made} {row(ps)}" for c, made, ps, *_ in home}
    open(path, "w", encoding="utf8").write("\n".join(new.get(l[:1], l) if l[:1] != "#" else l for l in lines))
    with open(f"{han_kit.HERE}/countries_{n}.txt", "w", encoding="utf8") as f:
        f.write("# character, countries (T Taiwan and Hong Kong, J Japan, K Korea), then part:x,y,width,height as in layout_1.txt. Written by tools/han_countries.py\n")
        for c, _, _, _, out in R:
            for ps, whos in out.values():
                f.write(f"{c} {whos} {row(ps)}\n")
    return R


def lacking(ps, Q, far=8):
    """How long the strokes are that only one of the two has, ours or the published ones."""
    F, q = cloud(ps), Q[0]; d = lambda t, a, k: (t.query(a)[0] > far).sum() * k
    return max(d(cKDTree(F), q, 100 / hf.N / .6), d(Q[2], F, 2.2))


def _left(x):
    c, ps, who = x; Q = target(c, who); return c, lacking(ps, Q) if Q else 0


def state(n):
    """{character: {country: its parts}} as drawn now. C has them all, the others only what differs."""
    out = {c: {"C": ps} for c, (_, ps) in han_kit.layout(n).items()}
    for c, who, ps in han_kit.countries(n):
        out[c].update({w: ps for w in who})
    return out


def left(n, who, most=150):
    """Characters whose form still lacks something, with the parts that come back most often: draw a form for those next."""
    from multiprocessing import Pool
    S = state(n); todo = [(c, s.get(who, s["C"]), who) for c, s in S.items() if standard(c, who)]
    with Pool(initializer=fonts) as pool:
        R = pool.map(_left, todo, chunksize=40)
        base = dict(pool.map(_left, [(c, S[c]["C"], "C") for c, *_ in todo], chunksize=40))
    bad = sorted(((c, v) for c, v in R if v > 12 and (who == "C" or v > base[c] + 7)), key=lambda x: -x[1]); parts = collections.Counter(k for c, _ in bad for k in {k for k, _ in S[c].get(who, S[c]["C"])}); all_ = collections.Counter(k for c, ps, _ in todo for k in {k for k, _ in ps})
    print(f"set {n}, {who}: {len(bad)} of {len(todo)}\n" + "".join(c for c, _ in bad[:most]) + "\n" + " ".join(f"{k}{v}/{all_[k]}" for k, v in sorted(parts.items(), key=lambda x: -x[1] * x[1] / all_[x[0]])[:70]))
    return [c for c, _ in bad]


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "left":
        left(a[1], a[2])
    else:
        main(*a[:2])
