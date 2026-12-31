"""Find the bold stroke for the characters of the wide Unicode coverage (more_*.py), so their gaps stay open.

A dense character drawn with ExtraBold's full stroke fills in. For each one, upright and italic, in Sans and in Mono, this tries
the full stroke first and then lighter ones, and keeps the heaviest that has the same separate parts and enclosed
spaces as Regular with at least GAP units between them, and no open gap that bold narrows into a long slit
(qa_separation's third rule). Sans letters never go below LETTER_MIN, so they still look bold. Mono letters may, because wide ones are
squeezed into the cell.

Writes tools/bold_caps.json, which extras.load_bold_caps() reads. Run it after drawing or changing characters there,
before a build (a few minutes):  python3 tools/fit_bold.py [ending ...]
With endings, such as .bg, it measures only the glyphs whose names end so and keeps the rest of the file.
"""
import json, math, os, sys, unicodedata
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
import glyphs as g
import build_mono as bm
import build_var as bv
import extras
import more_grid as mg
import more_letters as ml
import more_marks as mm
import qa_separation as qa
import varstroke as vs
from accents import _bounds
from skeleton import Dot

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bold_caps.json")
CAPS = (None, 136, 120, 112, 104, 92, 84, 76, 72)          # None: no cap. 72: stays at Regular's stroke
LETTER_MIN = 84
LIVING = set()                              # letters of living languages: as dark as their neighbours (issue 307)
for _l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "living_letters.txt"), encoding="utf-8"):
    if not _l.startswith("#"):
        LIVING.add(int(_l.split(";")[0], 16))
MOST = {("uni04B4", True): 92, ("uni0257.ss01", False): 92, ("uni0246", False): 104,      # (glyph, Mono): a lighter start: gaps that close in the built font, in the
        ("uni1DB6", False): 104, ("uni1DB6", True): 104}                                       # slanted style, in Narrow or at 8 to 16px
LIVING_MIN = 92                             # and never lighter than this in Sans
GAP = 37.5                                  # units: qa_separation's limit at 16px, the hardest size of the text design
REG, BOLD = bv.WGHT[400], {False: bv.WGHT[800], True: bv.MONO_WGHT[800]}      # by font: not Mono, Mono
D = GAP * qa.EM_PX / 1000.0                 # the same limit in raster pixels, for open gaps


def params(W, mono, italic):
    k = dict(bv.AIRYK, **bv.weight_params(W, BOLD[mono]), W=W, **(bv.ITALIC if italic else {}))
    if mono:
        k.update(zero="slash", mono_room=bm.CELL * (1 - 2 * bm.MIN_SIDE))
    return g.P(**k)


PS = {(w, m, i): params(w, m, i) for m in (False, True) for w in (REG, BOLD[m]) for i in (False, True)}


class _Drawn:
    def __init__(self, path): self.path = path
    def draw(self, pen): pen.p.addPath(self.path)


def ink(n, W, mono, italic=False, nd=2, dx=0):
    """The glyph as pixels, drawn as build_var and build_mono do at opsz 16."""
    p = PS[(W, mono, italic)]
    st, sw, like = g.G[n][1](p)[0], W, n
    if not st:
        return None
    if mono:
        st = bm.mono_forms(n, st, p)
        st, sw, like = bm.fitted(n, st, p, W, REG)
    if italic:
        st = bv.slant(st, p)
    R = bv.corner(W)
    path = skia.Path()

    class Pen:
        def moveTo(self, a): path.moveTo(*a)
        def lineTo(self, a): path.lineTo(*a)
        def qCurveTo(self, a, b): path.quadTo(*a, *b)
        def closePath(self): path.close()

    vs.draw(vs.slim_contours(st, sw * extras.wscale(like, sw, mono=mono), regular=R * extras.wscale(like, R, mono=mono),
                             slant=bv.SLANT if italic else 0), Pen(), nd=nd, dx=dx)
    return qa.raster({n: _Drawn(path)}, n)


def is_letter(n):
    u = g.G[n.split(".")[0]][0]
    return unicodedata.category(chr(u))[0] == "L" and not 0x2B0 <= u < 0x300


def fit(job):
    n, mono = job
    caps, rates = (extras.MONO_CAP, extras.MONO_RATE) if mono else (extras.SYM_CAP, extras.SYM_RATE)
    hand = extras.HAND_CAP.get(n)
    tries = []; reg = None
    for cap in [hand] + [c for c in CAPS if c and (hand is None or c < hand) and not (c < (LIVING_MIN if g.G[n.split(".")[0]][0] in LIVING else LETTER_MIN) and not mono and is_letter(n))]:
        if (cap or 200) > MOST.get((n, mono), 200):
            continue
        caps.pop(n, None); rates.pop(n, None)
        if cap:
            caps[n] = cap
            if cap <= REG and cap != hand:
                rates[n] = 0.0
        elif mono:
            extras.SYM_CAP.pop(n, None)
        if reg is None:
            reg = [ink(n, REG, mono, i) for i in (False, True)]
            if reg[0] is None:
                return n, mono, None, True
            want = [qa.topology(a)[:2] for a in reg]
            slit = [max(qa.NOTCH, 1.5 * qa.narrow(a, D)) for a in reg]
        heavy = [ink(n, BOLD[mono], mono, i) for i in (False, True)]
        got = [qa.topology(b) for b in heavy]
        same = all(b[:2] == a for a, b in zip(want, got))
        open_ = min(min(b[2:]) for b in got)
        if same and open_ >= GAP and all(qa.narrow(b, D) <= lim for b, lim in zip(heavy, slit)):
            return n, mono, cap if cap != hand else None, True
        off = sum(abs(b[k] - a[k]) for a, b in zip(want, got) for k in (0, 1))
        if 1 <= off <= (3 if n == "uni023A" else 1) and open_ >= GAP and g.G[n.split(".")[0]][0] in LIVING:
            return n, mono, cap if cap != hand else None, True     # a sliver beside a struck line closes: better than a pale letter
        tries.append((-off, min(open_, 30), cap or 200) if same else (-off, 0, -(cap or 200)))
    best = abs(max(tries)[2])                       # nothing passes: the fewest faults, then the most open
    return n, mono, best if best not in (200, hand) else None, False


def main(endings=()):
    names = [n for n in g.G if (n.split(".")[0] in ml.NEW or n.endswith(".bg")) and n not in mg.GRID and n not in mg.FIXED]
    out = {"sans": {}, "mono": {}}
    if endings:
        names = [n for n in names if n.endswith(tuple(endings))]
        out = {k: {c: [n for n in v if n not in names] for c, v in caps.items()} for k, caps in json.load(open(OUT)).items()}
    with Pool() as pool:
        res = pool.map(fit, [(n, m) for n in names for m in (False, True)], chunksize=20 if len(names) > 200 else 1)
    for n, mono, cap, _ in res:
        if cap:
            out["mono" if mono else "sans"].setdefault(str(cap), []).append(n)
    out = {k: {c: sorted(v[c]) for c in sorted(v, key=int) if v[c]} for k, v in out.items()}
    json.dump(out, open(OUT, "w"), indent=1)
    for mono, label in ((False, "Sans"), (True, "Mono")):
        left = [n for n, m, _, ok in res if m == mono and not ok]
        print(f"{label}: {sum(len(v) for v in out[label.lower()].values())} capped, {len(left)} still tight: {' '.join(left)}")


if __name__ == "__main__":
    main(sys.argv[1:])
