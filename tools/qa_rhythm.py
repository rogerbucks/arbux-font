"""Even spacing (docs/design-language.md, "Even spacing"; Roger, 2026-12-29, about "freedoms": d and o stood far apart, e and d close).

  slanted  Leaning must not move a letter. Every slanted character and every other form of it (raised, lowered, in fractions, lined-up
           figures), set upright again, stands where the upright font has it and is as wide.
           Before this test the build centred the leaning shape, so tall letters slid up to 60 units to the left.
  room     The white between two small letters, averaged over the x-height, with deep openings counted up to a little more than two
           uprights stand apart. No pair may have less than LEAST of what n and o have, kerning included. Two letters whose facing
           sides are both closed may not have more than MOST of it. Figures are measured over their own height, against the mean of
           all pairs of figures, and near points count more than far ones (figure_room in tools/spacing.py).

    python3 tools/qa_rhythm.py [folder with the variable fonts]          # about a minute; --all prints every pair that is off"""
import glob, math, os, re, sys, unicodedata
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import skia
import uharfbuzz as hb
from fontTools.ttLib import TTFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spacing import _SkiaPen, figure_room

LEAST, MOST, MOVED = .75, 1.25, 6
OPEN_RIGHT, OPEN_LEFT = set("cekrftvwxyzsaluijqgζκλξγςτχкгтжхуэзсеч"), set("aftvwxyzsjτχγλжхутлдзэя347")       # a side with a deep opening, an arm or a tail
FIGURES = "0123456789"
OTHER = set("æӕ𐞃QԚ")            # drawn differently when slanted: the a of æ has one level, and the leg of Q turns with the slant
WHY = {}                       # (font, character): reason, for a slanted one that stands elsewhere on purpose


def places(font):
    axes = {a.axisTag: (a.minValue, a.defaultValue, a.maxValue) for a in font["fvar"].axes}
    return [{"wght": w, **({"opsz": o} if "opsz" in axes else {})} for w in axes["wght"] for o in (axes["opsz"][::1] if "opsz" in axes else (0,))]


def outline(gs, name):
    pen = _SkiaPen(); pen.glyphSet = gs; gs[name].draw(pen); return pen.p


def slanted(up, lean):
    """Characters of a slanted font that don't stand where the upright font has them."""
    a, b = TTFont(up), TTFont(lean); ca = {n: u for u, n in a.getBestCmap().items()}; both = set(b.getGlyphOrder()); t = math.tan(math.radians(-b["post"].italicAngle)); bad = []
    for at in ({"wght": 400}, {"wght": 800}):
        ga, gb = a.getGlyphSet(location=at), b.getGlyphSet(location=at); xh = a["OS/2"].sxHeight
        for n in a.getGlyphOrder():
            u = ca.get(n, ca.get(n.split(".")[0], 0))
            if n.endswith(".ss02"): continue                                    # the printed a, which slanted text doesn't have
            if n not in both or not u or unicodedata.category(chr(u))[0] == "M": continue
            p, q = outline(ga, n), outline(gb, n)
            if p.isEmpty() or q.isEmpty(): continue
            x = p.computeTightBounds(); as_is = q.computeTightBounds()
            m = skia.Matrix(); m.setSkew(-t, 0, 0, xh / 2); q.transform(m); y = q.computeTightBounds()
            off = (y.left() + y.right() - x.left() - x.right()) / 2; wide = gb[n].width - ga[n].width
            if abs(as_is.left() - x.left()) < 2 and abs(as_is.right() - x.right()) < 2 and not wide: continue          # a sign that doesn't lean
            if unicodedata.normalize("NFD", chr(u))[0] in OTHER or 0x1AB0 <= u <= 0x1AFF: continue
            if abs(off) > (MOVED if unicodedata.normalize("NFD", chr(u)) == chr(u) else 2 * MOVED + 1) or abs(wide) > (4 if unicodedata.category(chr(u))[0] in "LNP" else 10): bad.append((n, u, at["wght"], round(off), round(wide)))
    return bad


def room(path):
    """Pairs of small letters that stand too close together or too far apart."""
    font = TTFont(path); cmap = font.getBestCmap(); lean = math.tan(math.radians(-font["post"].italicAngle)); f = hb.Font(hb.Face(hb.Blob.from_file_path(path))); bad = []
    for at in places(font):
        gs = font.getGlyphSet(location=at); f.set_variations(at); side = {}
        n = 70
        for script in ("abcdefghijklmnopqrstuvwxyz", "αβγδεζηθικλμνξοπρστυφχψω", "абвгдежзийклмнопрстуфхцчшщъыьэюя", FIGURES):
            xh = outline(gs, cmap[ord("H" if script is FIGURES else "x")]).computeTightBounds().bottom(); zero = outline(gs, cmap[ord("x")]).computeTightBounds().bottom() / 2
            letters = [c for c in script if ord(c) in cmap]
            for c in letters + ["n", "o"]:
                p = outline(gs, cmap[ord(c)]); m = skia.Matrix(); m.setSkew(-lean, 0, 0, zero); p.transform(m); b = p.getBounds(); w = int(b.width()) + 4
                s = skia.Surface(w, n); k = s.getCanvas(); k.clear(0); k.scale(1, n / xh); k.translate(2 - b.left(), xh); k.scale(1, -1); k.drawPath(p, skia.Paint(Color=0xff000000)); ink = s.toarray()[:, :, 3] > 127
                some = ink.any(1); left = np.where(some, ink.argmax(1) - 2 + b.left(), np.inf); right = np.where(some, w - 1 - ink[:, ::-1].argmax(1) - 2 + b.left() + 1, -np.inf); side[c] = left, right

            def white(a, b, most):
                q = hb.Buffer(); q.add_str(a + b); q.guess_segment_properties(); hb.shape(f, q); step = q.glyph_positions[0].x_advance
                gaps = side[b][0] + step - side[a][1]
                return None if len(q.glyph_infos) != 2 else figure_room(gaps, most / 1.1) if a in FIGURES else float(np.mean(np.minimum(gaps, most)))
            most = 1.1 * white("n", "n", 1e6); plain = (white("n", "n", most) + white("o", "o", most)) / 2
            all_ = {(a, b): white(a, b, most) for a in letters for b in letters}
            if script is FIGURES: plain = float(np.mean([r for r in all_.values() if r is not None]))
            for (a, b), r in all_.items():
                if r is None: continue
                r /= plain
                if r < LEAST or r > MOST and a not in OPEN_RIGHT and b not in OPEN_LEFT: bad.append((a + b, tuple(at.values()), round(r, 2)))
    return bad


def job(j):
    return slanted(*j) if isinstance(j, tuple) else room(j)


def main(folder="build/var", everything=False):
    fonts = [p for p in sorted(glob.glob(folder + "/Arbux*wght*.ttf")) if not re.search("Joined|Micro|Math", p)]
    pairs = [(p.replace("-Italic", ""), p) for p in fonts if "-Italic" in p]; even = [p for p in fonts if "Mono" not in p]          # Mono: one cell for every letter, so its room can't be even
    failed = 0
    with ProcessPoolExecutor(min(4, os.cpu_count())) as pool:
        for j, bad in zip([*pairs, *even], pool.map(job, [*pairs, *even])):
            name = os.path.basename(j[1] if isinstance(j, tuple) else j)
            if isinstance(j, tuple):
                bad = [x for x in bad if (name, chr(x[1])) not in WHY]
                print(f"{name}: {len({x[0] for x in bad})} slanted characters stand elsewhere than upright", *(f"\n    {chr(u)} {n} at weight {w}: {o:+d}, width {d:+d}" for n, u, w, o, d in (bad if everything else bad[:12])))
            else:
                print(f"{name}: {len(bad)} pairs out of step", *(f"\n    {p} at {a}: {r:.2f} of the room between n and o" for p, a, r in (bad if everything else sorted(bad, key=lambda x: x[2])[:12])))
            failed += len(bad)
    print("PASS even spacing" if not failed else f"FAIL {failed} in spacing"); return 1 if failed else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--all"]; sys.exit(main(*(args or ["build/var"]), everything="--all" in sys.argv))
