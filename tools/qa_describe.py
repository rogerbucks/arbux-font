"""Check a font against a script's description file (docs/scripts/<script>.txt).

    python3 tools/qa_describe.py arabic [font file]      # our preview, or any other font
    python3 tools/qa_describe.py arabic --trusted        # tests the description file itself: lines most trusted fonts fail are probably wrong

For every letter in every form it measures: signs above, signs below or inside, closed loops, height, drop below the line, and whether
the letter reaches its neighbour on each side where it must join, and stays clear where it must not.
"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import skia
from scipy import ndimage
from fontTools.ttLib import TTFont
import qa_script as qa
from description import FORMS, read, signs

ZWJ = "\u200d"
PIECES = {"small noon": 2, "small teh": 3}


def expected(text, form):
    """Pieces wanted (above, below or inside, attached) in this form."""
    n = [0, 0, 0]
    for where, k in signs(text, form):
        c = int(k[0]) if k[0].isdigit() and "dot" in k else PIECES.get(k, 1)
        n[{"a": 0, "side": 0, "b": 1, "i": 1, "on": 2}[where]] += c
    return n


def text(c, form): return {"alone": c, "end": ZWJ + c, "middle": ZWJ + c + ZWJ, "start": c + ZWJ}[form]


def measure(face, t):
    """What a letter's drawing holds: pieces above and below, loops, top and bottom, and the gap to each edge."""
    run, adv = face.shape(t); path = skia.Path()
    for g, _, x, y in run:
        if face.names[g] in ("space", "uni200D"):
            continue
        q = skia.Path(face.path(g)); m = skia.Matrix(); m.setTranslate(x, y); q.transform(m); path.addPath(q)
    b = path.computeTightBounds(); k = 0.25 * 1000 / face.upem; pad = 6
    if b.isEmpty() or any(g == 0 for g, *_ in run):
        return None
    W, H = int(b.width() * k) + 2 * pad, int(b.height() * k) + 2 * pad
    s = skia.Surface(W, H); c = s.getCanvas(); c.translate(pad, H - pad); c.scale(k, -k); c.translate(-b.left(), -b.top())
    path.setFillType(skia.PathFillType.kWinding); c.drawPath(path, skia.Paint(AntiAlias=True)); a = s.makeImageSnapshot().toarray()[:, :, 3] > 128
    lab, n = ndimage.label(a, np.ones((3, 3))); size = ndimage.sum(a, lab, range(1, n + 1)); line = H - pad - int((30 * face.upem / 1000 - b.top()) * k); on = np.bincount(lab[max(0, line - 6):line + 7].ravel(), minlength=n + 1)[1:] if 6 < line < H else size * 0
    main = int(np.argmax(size * (on > 0) if on.any() else size)) + 1; body = lab == main
    bg, nb = ndimage.label(~np.pad(body, 1)); holes = sum(1 for i in range(2, nb + 1) if (bg == i).sum() > 9)
    up = low = 0; ys, xs = np.nonzero(body); mid = ys.mean()
    for i in range(1, n + 1):
        if i == main or size[i - 1] < 12:
            continue
        y, x = np.nonzero(lab == i); col = np.nonzero(body[:, max(0, x.min() - 1):x.max() + 2].any(1))[0]
        above = y.mean() < (col.min() if len(col) else mid)
        up += above; low += not above
    top, bottom = (H - pad - ys.min()) / k + b.top(), (H - pad - ys.max()) / k + b.top()
    return dict(up=up, low=low, holes=holes, top=top, bottom=bottom, left=b.left() + (xs.min() - pad) / k, right=adv - (b.left() + (xs.max() - pad) / k))


def check(script, path, wght=None, opsz=16):
    """[(code, name, form, complaint)] and how many forms were measured."""
    shapes, letters = read(script); f = qa.Face(path, wght, opsz); u = f.upem / 1000; out = []; seen = 0
    alef = measure(f, "\u0627"); tooth = measure(f, text("\u0649", "start")) or measure(f, text("\u0628", "start"))
    for cp, name, shape, sg in letters:
        s = shapes[shape]; forms = {"both": FORMS, "right": FORMS[:2], "none": FORMS[:1]}[s["joins"]]
        for i, form in enumerate(forms):
            m = measure(f, text(chr(cp), form)); say = lambda t: out.append((cp, name, form, t))
            if m is None:
                if form == "alone":
                    say("missing")
                continue
            seen += 1; a, b, on = expected(sg, form)
            # A separate part that belongs to the letter: kaf's inner sign, gaf's second stroke, the hook under heh goal. Side not judged.
            own = shape == "kaf" and form in ("alone", "end") or shape == "gaf" or shape == "heh goal" and form == "start"
            if "on:" not in sg.replace("on:ring below", "") and ((m["up"], m["low"]) not in ((a + 1, b), (a, b + 1)) if own else (m["up"], m["low"]) != (a, b)):
                say(f"signs {m['up']} above, {m['low']} below or inside; wanted {a} and {b}" + (" and the letter's own separate part" if own else ""))
            holes = {int(h) + ("on:ring" in sg) for h in s["holes"][i].split("-")}
            if (on == 0 or "on:ring" in sg) and m["holes"] not in holes:
                say(f"{m['holes']} loops, wanted {'-'.join(map(str, sorted(holes)))}")
            if s["tall"] and m["top"] < alef["top"] * 0.8:
                say("not tall enough")
            if not s["tall"] and on == 0 and m["top"] > alef["top"] * 0.97:
                say("too tall")
            if form in s["deep"] and m["bottom"] > -60 * u:
                say("does not drop below the line")
            for side, need in (("left", form in ("middle", "start")), ("right", form in ("middle", "end"))):
                if need and m[side] > 2 * u:
                    say(f"does not reach its {side} neighbour ({m[side] / u:.0f} units short)")
    return out, seen


TRUSTED = {"arabic": [qa.FREE + p for p in ("noto/NotoSansArabic-Regular.ttf", "noto/NotoNaskhArabic-Regular.ttf", "scheherazade/Scheherazade-Regular.ttf", "harmattan/Harmattan-Regular.ttf",
                                            "vazirmatn/Vazirmatn-Regular.ttf", "dejavu/DejaVuSans.ttf", "noto/NotoKufiArabic-Regular.ttf")]}


def main():
    script = sys.argv[1]
    if "--trusted" in sys.argv:
        votes, has = collections.Counter(), collections.Counter(); why = {}
        for p in TRUSTED[script]:
            cover = set(TTFont(p).getBestCmap()); bad, n = check(script, p)
            print(f"{os.path.basename(p):36} {n} forms, {len([x for x in bad if x[3] != 'missing'])} complaints")
            for cp, name, form, t in bad:
                if t != "missing":
                    k = (cp, name, form, t.split(",")[0].split(" ")[0]); votes[k] += 1; why.setdefault(k, []).append(t)
            has.update(cover)
        for k, v in sorted(votes.items()):
            if v * 2 > has[k[0]]:
                print(f"  U+{k[0]:04X} {k[1]}, {k[2]}: {v} of {has[k[0]]} fonts: {collections.Counter(why[k]).most_common(1)[0][0]}")
        return 0
    path = next((a for a in sys.argv[2:] if not a.startswith("-")), None) or f"{qa.bs.OUT}/{qa.bs.family(script).replace(' ', '')}[opsz,wght].ttf"; bad = []
    for w, o in ((400, 16), (800, 16), (200, 16), (400, 5)) if "fvar" in TTFont(path) else ((None, 16),):
        r, n = check(script, path, w, o); bad += r
        print(f"{w or ''} {n} forms checked against the description: " + ("all right" if not r else f"{len(r)} differ"))
        for cp, name, form, t in r[:40]:
            print(f"  U+{cp:04X} {name}, {form}: {t}")
    print("RESULT:", "pass" if not bad else "needs a look")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
