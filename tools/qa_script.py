"""Checks 1 to 4 for an overseas script preview (docs/overseas-scripts.md). Check 5 is native readers.

    python3 tools/qa_script.py hebrew [--quick] [--only 1|2|3|4]

1 Complete   every character Unicode lists for the script is in the font
2 Reading    Tesseract reads pages of Arbux without being told the text; trusted fonts read the same pages for comparison
3 Shape      each letter against the same letter in trusted fonts: number of parts and holes, and which letter it is closest to.
             The trusted fonts are only measured. No outline is copied from them.
4 Real text  words shaped with HarfBuzz: right font, right order, marks attached, nothing touching or cut off

Needs: apt-get install tesseract-ocr tesseract-ocr-heb culmus hunspell-he
"""
import argparse, collections, glob, os, random, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import skia
import uharfbuzz as hb
from fontTools import unicodedata as ud
from fontTools.ttLib import TTFont
from scipy import ndimage
import build_script as bs

CULMUS = "/usr/share/fonts/truetype/culmus/"
SCRIPTS = {"hebrew": dict(
    code="Hebr", ocr="heb", letters=[chr(u) for u in range(0x5D0, 0x5EB)], words="/usr/share/hunspell/he_IL.dic",
    trusted=[CULMUS + f for f in ("SimpleCLM-Medium.ttf", "MiriamCLM-Book.ttf", "NachlieliCLM-Light.otf", "FrankRuehlCLM-Medium.ttf",
                                  "DavidCLM-Medium.otf", "HadasimCLM-Regular.ttf")],
    # The start of Genesis, with vowel points (public domain), for the marks
    pointed="בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ׃ וְהָאָרֶץ הָיְתָה תֹהוּ וָבֹהוּ וְחֹשֶׁךְ עַל־פְּנֵי תְהוֹם וְרוּחַ אֱלֹהִים מְרַחֶפֶת עַל־פְּנֵי הַמָּיִם׃ "
            "וַיֹּאמֶר אֱלֹהִים יְהִי אוֹר וַיְהִי־אוֹר׃ וַיַּרְא אֱלֹהִים אֶת־הָאוֹר כִּי־טוֹב וַיַּבְדֵּל אֱלֹהִים בֵּין הָאוֹר וּבֵין הַחֹשֶׁךְ׃")}


class Face:
    """A font at one weight and size, drawn with HarfBuzz and Skia."""

    def __init__(self, path, wght=None, opsz=None):
        self.hb = hb.Font(hb.Face(hb.Blob.from_file_path(path))); self.upem = self.hb.face.upem
        self.names = TTFont(path).getGlyphOrder()
        if wght:
            self.hb.set_variations({"wght": wght, "opsz": opsz or 16})
        self.cache = {}

    def path(self, gid):
        if gid not in self.cache:
            p = skia.Path()
            fn = hb.DrawFuncs()
            fn.set_move_to_func(lambda x, y, d: p.moveTo(x, y)); fn.set_line_to_func(lambda x, y, d: p.lineTo(x, y))
            fn.set_quadratic_to_func(lambda a, b, x, y, d: p.quadTo(a, b, x, y))
            fn.set_cubic_to_func(lambda a, b, c, e, x, y, d: p.cubicTo(a, b, c, e, x, y)); fn.set_close_path_func(lambda d: p.close())
            self.hb.draw_glyph(gid, fn, None); self.cache[gid] = p
        return self.cache[gid]

    def shape(self, text):
        """[(glyph id, cluster, x, y)] and the width, in font units."""
        b = hb.Buffer(); b.add_str(text); b.guess_segment_properties(); hb.shape(self.hb, b)
        x, out = 0, []
        for g, p in zip(b.glyph_infos, b.glyph_positions):
            out.append((g.codepoint, g.cluster, x + p.x_offset, p.y_offset)); x += p.x_advance
        return out, x

    def draw(self, c, text, right, y, px):
        run, w = self.shape(text); s = px / self.upem
        for g, _, gx, gy in run:
            c.save(); c.translate(right + (gx - w) * s, y - gy * s); c.scale(s, -s)
            c.drawPath(self.path(g), skia.Paint(AntiAlias=True)); c.restore()


def complete(cfg, path):
    want = {u for u in range(0x110000) if ud.script(chr(u)) == cfg["code"] and ud.category(chr(u)) not in ("Cn", "Co")}
    miss = want - set(TTFont(path).getBestCmap())
    print(f"1 complete: {len(want) - len(miss)} of {len(want)} characters", "PASS" if not miss else "missing " + " ".join(f"{u:04X}" for u in sorted(miss)))
    return not miss


def word_list(cfg, n):
    good = set(cfg["letters"])
    ws = {l.split("/")[0].strip() for l in open(cfg["words"], encoding="utf8")}
    ws = sorted(w for w in ws if 2 <= len(w) <= 9 and set(w) <= good)
    return random.Random(7).sample(ws, n)


def distance(a, b):
    """Edit steps from a to b, as [(wanted, read)]."""
    D = np.zeros((len(a) + 1, len(b) + 1), int); D[:, 0] = range(len(a) + 1); D[0] = range(len(b) + 1)
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            D[i, j] = min(D[i - 1, j] + 1, D[i, j - 1] + 1, D[i - 1, j - 1] + (a[i - 1] != b[j - 1]))
    out, i, j = [], len(a), len(b)
    while i or j:
        if i and j and D[i, j] == D[i - 1, j - 1] + (a[i - 1] != b[j - 1]):
            if a[i - 1] != b[j - 1]:
                out.append((a[i - 1], b[j - 1]))
            i -= 1; j -= 1
        elif i and D[i, j] == D[i - 1, j] + 1:
            out.append((a[i - 1], "")); i -= 1
        else:
            out.append(("", b[j - 1])); j -= 1
    return out


def ocr(cfg, face, words, px, zoom):
    """Misread letters per 1,000, and what they were read as. zoom: how much the page is enlarged before reading."""
    lines = [" ".join(words[i:i + 7]) for i in range(0, len(words), 7)]
    W, lh = int(px * 42), int(px * 1.8)
    s = skia.Surface(W, lh * len(lines) + lh); c = s.getCanvas(); c.clear(skia.ColorWHITE)
    for i, l in enumerate(lines):
        face.draw(c, l, W - px * 2, lh * (i + 1), px)
    im = s.makeImageSnapshot()
    if zoom != 1:
        im = im.resize(int(W * zoom), int(im.height() * zoom), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    with tempfile.NamedTemporaryFile(suffix=".png") as f:
        im.save(f.name, skia.kPNG)
        t = subprocess.run(["tesseract", f.name, "-", "-l", cfg["ocr"], "--psm", "6", "--dpi", "300"], capture_output=True, text=True, env={**os.environ, "OMP_THREAD_LIMIT": "1"}).stdout
    got = [" ".join(l.split()) for l in t.splitlines() if l.strip()]
    keep = lambda t: "".join(ch for ch in t if ch in cfg["letters"])
    bad = []
    if len(got) == len(lines):
        for a, b in zip(lines, got):
            bad += distance(keep(a), keep(b))
    else:
        bad = distance(keep("".join(lines)), keep("".join(got)))
    return 1000 * len(bad) / len(keep("".join(lines))), bad


def _ocr_job(j):
    (script, path, wght, opsz, words, px, zoom) = j
    return ocr(SCRIPTS[script], Face(path, wght, opsz), words, px, zoom)


def reading(script, cfg, path, n):
    from multiprocessing import Pool
    words = word_list(cfg, n); sizes = [(12, 4), (16, 3), (40, 1)]
    who = [(f"Arbux {w}", path, w) for w in (200, 400, 700, 800)] + [(os.path.basename(f).split(".")[0], f, None) for f in cfg["trusted"]]
    jobs = [(script, f, w, max(5, min(72, px)), words, px, z) for _, f, w in who for px, z in sizes]
    with Pool() as pool:
        res = pool.map(_ocr_job, jobs, chunksize=1)
    print(f"2 reading: misread letters per 1,000, {len(words)} dictionary words, at " + ", ".join(f"{p}px" for p, _ in sizes))
    rate = {}
    for i, (name, _, w) in enumerate(who):
        r = res[i * len(sizes):(i + 1) * len(sizes)]; rate[name] = [x[0] for x in r]
        mix = collections.Counter(b for x in r for b in x[1]).most_common(6)
        print(f"  {name:22}" + "".join(f"{x[0]:8.1f}" for x in r) + "   " + "  ".join(f"{a or '+'}>{b or '-'} {k}" for (a, b), k in mix))
    ref = np.median([v for k, v in rate.items() if not k.startswith("Arbux")], axis=0)
    ok = all(a <= max(b * 1.25, b + 3) for a, b in zip(rate["Arbux 400"], ref))
    print("  Regular against the middle trusted font:", "PASS" if ok else "FAIL", [round(x, 1) for x in ref])
    return ok


def raster(face, ch, n=96):
    """The letter's ink on a grid, scaled so the script's normal height (bet) fills 60%; centred sideways."""
    def box(c):
        return face.path(face.shape(c)[0][0][0]).computeTightBounds()
    b, r = box("\u05D1"), box(ch); k = n * 0.6 / (b.bottom() - b.top())
    s = skia.Surface(n, n); c = s.getCanvas(); c.translate(n / 2, n * 0.72); c.scale(k, -k); c.translate(-(r.left() + r.right()) / 2, -b.top())
    c.drawPath(face.path(face.shape(ch)[0][0][0]), skia.Paint(AntiAlias=True))
    return s.makeImageSnapshot().toarray()[:, :, 3] > 100


def topo(a):
    lab, parts = ndimage.label(a, np.ones((3, 3))); sizes = ndimage.sum(a, lab, range(1, parts + 1))
    bg, nb = ndimage.label(~np.pad(a, 1))
    return int((np.atleast_1d(sizes) > 6).sum()), sum(1 for i in range(2, nb + 1) if (bg == i).sum() > 6)


def shapes(cfg, path):
    arb = Face(path, 400, 16); refs = [Face(f) for f in cfg["trusted"]]; L = cfg["letters"]
    field = lambda a: ndimage.distance_transform_edt(~a)
    R = {l: [raster(f, l) for f in refs] for l in L}
    print("3 shape: letters to look at"); odd = 0
    for l in L:
        a = raster(arb, l); fa = field(a); why = []
        votes = collections.Counter(topo(x) for x in R[l]); t = topo(a)
        if t not in votes:
            why.append(f"parts/holes {t}, trusted {dict(votes)}")
        d = {m: np.median([(fa[x].mean() + field(x)[a].mean()) / 2 for x in R[m]]) for m in L}
        best = sorted(d, key=d.get)[:2]
        if best[0] != l:
            why.append(f"closest to {best[0]} ({d[best[0]]:.2f}), itself {d[l]:.2f}")
        if why:
            odd += 1; print(f"  {l} {ud.name(l)}: " + "; ".join(why))
    print(f"  {len(L) - odd} of {len(L)} match in parts, holes and nearest letter")
    return odd


def min_gap(a, b, step=4):
    """Smallest distance between two shapes, in font units (measured on a grid of `step`)."""
    r, q = a.computeTightBounds(), b.computeTightBounds()
    x0, y0 = min(r.left(), q.left()), min(r.top(), q.top()); W, H = (int(max(r.right(), q.right()) - x0) // step + 3, int(max(r.bottom(), q.bottom()) - y0) // step + 3)
    ink = []
    for p in (a, b):
        s = skia.Surface(W, H); c = s.getCanvas(); c.scale(1 / step, 1 / step); c.translate(step - x0, step - y0); c.drawPath(p, skia.Paint())
        ink.append(s.makeImageSnapshot().toarray()[:, :, 3] > 127)
    return ndimage.distance_transform_edt(~ink[0])[ink[1]].min() * step


def real_text(cfg, path, n):
    TT = TTFont(path); marks = {g for g, k in TT["GDEF"].table.GlyphClassDef.classDefs.items() if k == 3}
    bad = collections.Counter(); ex = {}
    pts = [0x5B0, 0x5B1, 0x5B2, 0x5B3, 0x5B4, 0x5B5, 0x5B6, 0x5B7, 0x5B8, 0x5B9, 0x5BB, 0x5BC]
    full = [l for l in cfg["letters"] if l not in "ךםןףץ"]            # end-of-word letters: only final kaf takes points, and only two
    combos = [l + chr(v) for l in full for v in pts] + [l + "\u05BC" + chr(v) for l in full for v in pts[:-1]]
    combos += ["ך" + d + v for d in ("", "\u05BC") for v in "\u05B0\u05B8"]
    pairs = [a + b for a in cfg["letters"] for b in cfg["letters"]]
    combos += ["ש" + d + chr(v) for d in "\u05C1\u05C2" for v in pts]
    words = cfg["pointed"].split() + word_list(cfg, n) + combos + pairs
    near = set(pairs)
    for w, o in ((200, 16), (400, 16), (400, 5), (800, 16), (800, 5)):
        f = Face(path, w, o)
        for t in words:
            run, _ = f.shape(t); cl = [c for _, c, _, _ in run]
            note = lambda k: (bad.update([k]), ex.setdefault(k, []).append((t, w, o)))
            if any(g == 0 for g, *_ in run):
                note("missing glyph")
            if cl != sorted(cl, reverse=True):
                note("not right to left")
            ink = []
            for g, _, x, y in run:
                m = skia.Matrix(); m.setTranslate(x, y); p = skia.Path(f.path(g)); p.transform(m)
                ink.append((f.names[g] in marks, skia.Simplify(p) or p, g))
            if t in near:                                    # two letters: their ink must stay clearly apart
                gap = min_gap(ink[0][1], ink[1][1])
                if gap < 45:
                    note("letters closer than 45 units")
            for i, (ma, pa, ga) in enumerate(ink):
                b = pa.computeTightBounds()
                if b.bottom() > 1200 or b.top() < -400:
                    note("outside the line")
                for mb, pb, gb in ink[i + 1:]:
                    if skia.Rect.Intersects(b, pb.computeTightBounds()):
                        q = skia.Op(pa, pb, skia.kIntersect_PathOp)
                        if q and not q.isEmpty() and q.computeTightBounds().width() * q.computeTightBounds().height() > 60:
                            note("mark touches letter" if ma != mb else "marks touch" if ma else "letters touch")
    print(f"4 real text: {len(words)} words and letter-and-point pairs, 5 weights and sizes:", "PASS" if not bad else dict(bad))
    for k, v in ex.items():
        print(f"  {k}: " + "  ".join(f"{t} ({' '.join('%04X' % ord(c) for c in t)}) {w}/{o}" for t, w, o in v[:14]))
    return not bad


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("script"); ap.add_argument("--quick", action="store_true")
    ap.add_argument("--only", type=int, choices=(1, 2, 3, 4)); a = ap.parse_args()
    cfg = SCRIPTS[a.script]; path = f"{bs.OUT}/{bs.family(a.script).replace(' ', '')}[opsz,wght].ttf"; n = 140 if a.quick else 700
    checks = {1: lambda: complete(cfg, path), 2: lambda: reading(a.script, cfg, path, n), 3: lambda: not shapes(cfg, path), 4: lambda: real_text(cfg, path, n)}
    r = {k: f() for k, f in checks.items() if a.only in (None, k)}
    print("RESULT: " + (f"check {a.only or '1 to 4'}: pass" if all(r.values()) else "needs a look: check " + ", ".join(str(k) for k, x in r.items() if not x)))
    return 0 if all(r.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
