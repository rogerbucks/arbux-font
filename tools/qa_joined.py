"""Check the joins of Arbux Joined (tools/build_joined.py).

    python3 tools/qa_joined.py [font.ttf ...]      # default: the variable font in build/var

At weights 200, 400 and 800, for every pair of small letters a-z, and every accented letter between two others:
1 Joined    letters that join are one connected shape, and letters that don't are apart
2 Forms     the plain form ends each word, and a join never comes from a letter in BREAK
3 Open      the round part of a b d e g o p q stays open in every form
4 Letters   every joined form keeps the letter as it is: the top half of the plain form is still there
5 Strokes   every join ends where the pen starts the next letter, or on its stroke on the way there (astray)
6 Clean     the end of a join stays inside the letter it reaches, and never shows on its far side (through)
7 Size      the web file is under LIMIT_KB
"""
import glob, math, os, sys, unicodedata
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import skia
import uharfbuzz as hb
from fontTools.pens.basePen import BasePen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from scipy.ndimage import label
import build_joined as bj

LIMIT_KB = 320                   # 230 until 2027-01-01. Bold and ExtraBold are drawn apart since then, which costs 80 KB
KEEP = 0.94                      # share of the top half of a letter that its joined forms must cover; a little less for r, whose arm runs on into the join
OPEN = 1500                      # square units of white, at least, inside a round letter
WEIGHTS = (200, 400, 800)


def ink(path, scale=0.2):
    """A picture of a skia path. Outlines that overlap many times are safer to look at than to join by calculation."""
    x0, y0, x1, y1 = path.getBounds(); box = skia.Matrix(); box.setTranslate(20 - x0, 20 - y0); box.postScale(scale, scale)
    q = skia.Path(path); q.transform(box); q.setFillType(skia.PathFillType.kWinding)
    surface = skia.Surface(int((x1 - x0 + 40) * scale) + 1, int((y1 - y0 + 40) * scale) + 1)
    surface.getCanvas().drawPath(q, skia.Paint(AntiAlias=True))
    return surface.makeImageSnapshot().toarray()[:, :, 3] > 90


def pieces(path):
    return label(ink(path), np.ones((3, 3)))[1]


class SkiaPen(BasePen):
    def __init__(self, glyphs):
        super().__init__(glyphs); self.path = skia.Path()

    def _moveTo(self, p): self.path.moveTo(*p)
    def _lineTo(self, p): self.path.lineTo(*p)
    def _qCurveToOne(self, a, b): self.path.quadTo(*a, *b)
    def _curveToOne(self, a, b, c): self.path.cubicTo(*a, *b, *c)
    def _closePath(self): self.path.close()


def astray(wght):
    """Joins that end somewhere else than the pen starts the next letter."""
    hand = bj.Hand(wght); bad = []
    for c in (*bj.AZ, *bj.OWN.values()):
        st, cls = [s for s in hand.letter(c)[0] if s != "dot"], bj.ENTRY[c]
        for high in (False, True):
            if cls == "cross" and not high: continue                       # x and z are not joined to from the baseline
            (x, y), angle = hand.land(cls, high); u, v = bj.direction(angle)
            path = st[1 if high and cls in ("bar", "hook") else 0].path()[0]           # from the top, t and f are entered along their bar
            i = min(range(len(path)), key=lambda k: math.dist(path[k], (x, y)))
            a, b = path[max(0, i - 1)], path[min(len(path) - 1, i + 1)]
            start = math.dist(path[0], (x, y)) <= hand.w
            back = ((b[0] - a[0]) * u + (b[1] - a[1]) * v) < -.3 * math.dist(a, b)      # the pen runs back along the stroke to its start
            if c == "ß": start = ((b[0] - a[0]) * u + (b[1] - a[1]) * v) > .3 * math.dist(a, b)     # its first stroke goes up, and the join runs into it
            if math.dist(path[i], (x, y)) > hand.w or not start and not (back and cls in ("tall", "bar", "hook", "round", "ess")):
                bad.append(f"at {wght}: the join into {c} from the {'top' if high else 'baseline'} ends away from the start of its stroke")
    return bad


def check(job):
    file, wght = job
    tt = TTFont(file); gs = tt.getGlyphSet(location={"wght": wght}); font = hb.Font(hb.Face(hb.Blob.from_file_path(file)))
    font.set_variations({"wght": wght}); cmap = tt.getBestCmap(); bad = []; tag = f"{os.path.basename(file)} at {wght}"
    dots = {}

    def shape(text):
        b = hb.Buffer(); b.add_str(text); b.guess_segment_properties(); hb.shape(font, b)
        x, pen, names = 0, SkiaPen(gs), []
        for i, q in zip(b.glyph_infos, b.glyph_positions):
            n = tt.getGlyphName(i.codepoint); names.append(n)
            gs[n].draw(TransformPen(pen, (1, 0, 0, 1, x + q.x_offset, q.y_offset))); x += q.x_advance
        return names, pen.path

    def parts(ch):
        if ch not in dots:
            dots[ch] = pieces(shape(ch)[1])
        return dots[ch]
    def through(a, b):
        """Does the join from a show beyond the stroke it reaches in b? Its ink that b does not cover must be no more pieces than a has."""
        buf = hb.Buffer(); buf.add_str(a + b); buf.guess_segment_properties(); hb.shape(font, buf)
        one, two = (tt.getGlyphName(i.codepoint) for i in buf.glyph_infos[:2]); adv = buf.glyph_positions[0].x_advance; pics = []
        for n, dx in ((one, 0), (two, adv)):
            pen = SkiaPen(gs); gs[n].draw(TransformPen(pen, (.4, 0, 0, .4, (dx + 200) * .4, 200))); surface = skia.Surface(700, 620)
            surface.getCanvas().drawPath(pen.path, skia.Paint(AntiAlias=True)); pics.append(surface.makeImageSnapshot().toarray()[:, :, 3])
        left, k = label((pics[0] > 128) & (pics[1] < 60), np.ones((3, 3)))
        beyond = int((adv + 200) * .4)                                   # where b starts: what lies further right is the end of the join
        return any((left == i).sum() >= 4 and np.where(left == i)[1].min() > beyond for i in range(1, k + 1))
    entered = [chr(u) for u, n in cmap.items() if chr(u) in bj.AZ or u in bj.OWN]
    for a in "norvfe":
        bad += [f"{a}{b}: the join shows beyond the stroke of {b}" for b in entered if through(a, b)]
    accented = [chr(u) for u, n in cmap.items() if u > 0x7F and chr(u).islower() and f"{n}.stem" in gs]
    tests = [a + b for a in bj.AZ for b in bj.AZ] + [f"n{c}n" for c in accented]
    for t in tests:
        names, path = shape(t); want = sum(parts(c) for c in t)
        for a, b, n in zip(t, t[1:], names):
            joins = f"{cmap[ord(a)]}.stem" in gs and (unicodedata.normalize("NFD", b)[0] not in "xz" or f"{cmap[ord(a)]}.cross" in gs)
            if joins != ("." in n): bad.append(f"{t}: {n} is the wrong form")
            want -= joins
        got = pieces(path)
        if "." in names[-1]: bad.append(f"{t}: no plain form at the end")
        if got > want or got < want and len(t) == 2: bad.append(f"{t}: {got} shapes, not {want}")
    for c in "abdegopq":
        for n in [c, *(f"{c}.{k}" for k in bj.CLASSES if f"{c}.{k}" in gs)]:
            pen = SkiaPen(gs); gs[n].draw(pen); white, k = label(~ink(pen.path))                 # the first one is the outside
            room = sorted((white == i).sum() / 0.2 ** 2 for i in range(1, k + 1))
            if k < 2 or room[-2] < OPEN: bad.append(f"{n} is closed up")
    def top(n):
        pen = SkiaPen(gs); gs[n].draw(pen); surface = skia.Surface(300, 160); cv = surface.getCanvas(); cv.scale(0.2, 0.2); cv.translate(200, -300)
        cv.drawPath(pen.path, skia.Paint(AntiAlias=True)); return surface.makeImageSnapshot().toarray()[:, :, 3] > 90
    for c in bj.AZ:
        plain = top(c)
        for n in (f"{c}.{k}" for k in (*bj.CLASSES, "tee") if f"{c}.{k}" in gs):
            share = (plain & top(n)).sum() / plain.sum()
            if share < KEEP - .06 * (c == "r") - .015 * (c in "vw"):          # the arm of r and the last arm of v and w turn into the join
                bad.append(f"{n} has lost part of its letter ({share:.0%} left)")
    return [f"{tag}: {b}" for b in bad], len(tests)


def main(files=None):
    files = files or sorted(glob.glob(f"{bj.OUT}/ArbuxJoined[[]wght].ttf"))
    if not files:
        print("no Arbux Joined in build/var: run tools/build_joined.py"); return 1
    with Pool() as pool:
        done = pool.map(check, [(f, w) for f in files for w in WEIGHTS], chunksize=1)
    bad = [b for r, _ in done for b in r] + [b for w in WEIGHTS for b in astray(w)]
    for f in files:
        web = f[:-4] + ".woff2"
        if os.path.exists(web) and os.path.getsize(web) > LIMIT_KB * 1024: bad.append(f"{os.path.basename(web)} is over {LIMIT_KB} KB")
    print("\n".join(bad[:50])); print(f"Joins: {sum(n for _, n in done)} letter groups in {len(files)} fonts, {len(bad)} FAILED" if bad else f"Joins: {sum(n for _, n in done)} letter groups in {len(files)} fonts, all right")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
