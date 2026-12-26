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
from fontTools import unicodedata as ud
from scipy import ndimage
from fontTools.ttLib import TTFont
import qa_script as qa
from build_script import RTL
from description import FORMS, hanging, is_hanging, is_simple, read, signs, simple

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


def check_joined(script, path, wght=None, opsz=16):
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


REF = {"thai": "\u0e01", "lao": "\u0e97", "hindi": "\u0928", "bengali": "\u09a8", "punjabi": "\u0a38", "gujarati": "\u0aa8", "odia": "\u0b28", "tamil": "\u0baa", "telugu": "\u0c2c", "kannada": "\u0cac", "malayalam": "\u0d2a", "sinhala": "\u0db4"}      # the letter that sets the normal height
def ref(script): return REF.get(script) or qa.config(script)["ref"]
def carrier_of(script): return CARRIER.get(script) or qa.config(script)["ref"]


DOT_BELOW = "\u093c\u09bc\u0a3c\u0abc\u0b3c"
CARRIER = {"thai": "\u0e01", "lao": "\u0e94", "hindi": "\u0928", "bengali": "\u09a8", "punjabi": "\u0a38", "gujarati": "\u0aa8", "odia": "\u0b28", "tamil": "\u0baa", "telugu": "\u0c2c", "kannada": "\u0cac", "malayalam": "\u0d2a", "sinhala": "\u0db4"}


def ink(face, run, k, pad=8):
    """The run drawn at k pixels a unit: (pixels, x of the left edge, y of the top edge in units)."""
    path = skia.Path()
    for g, _, x, y in run:
        q = skia.Path(face.path(g)); m = skia.Matrix(); m.setTranslate(x, y); q.transform(m); path.addPath(q)
    b = path.computeTightBounds()
    if b.isEmpty():
        return None
    W, H = int(b.width() * k) + 2 * pad, int(b.height() * k) + 2 * pad
    s = skia.Surface(W, H); c = s.getCanvas(); c.translate(pad, H - pad); c.scale(k, -k); c.translate(-b.left(), -b.top())
    path.setFillType(skia.PathFillType.kWinding); c.drawPath(path, skia.Paint(AntiAlias=True))
    return s.makeImageSnapshot().toarray()[:, :, 3] > 128, b.left() - pad / k, b.top() + (H - pad) / k


ROWS = {"under": (-9, -0.02), "bottom": (-0.02, 0.37), "middle": (0.33, 0.67), "top": (0.63, 1.0), "over": (1.0, 9)}
COLS = {"left": (-9, 0.36), "middle": (0.30, 0.70), "right": (0.64, 9)}


def place(spot, x, y, slack=0.06):
    """Whether a loop at (x, y), as parts of the letter's width and of the normal height, is where the file says."""
    row, col = spot.rstrip("?").split(" ", 1); inside = lambda v, r: r[0] - slack <= v <= r[1] + slack
    return any(inside(y, ROWS[r]) for r in row.split("/")) and any(inside(x, COLS[c.rstrip("?")]) for c in col.split("/"))


def fits(spots, found):
    """Every loop found has a place of its own, and every place that is not optional has a loop."""
    from scipy.optimize import linear_sum_assignment
    must = [not s.endswith("?") for s in spots]; n = len(found)
    if not sum(must) <= n <= len(spots):
        return False
    if not n:
        return True
    cost = np.array([[(0 if m else 1) if place(s, *f) else 1000 for s, m in zip(spots, must)] for f in found]); i, j = linear_sum_assignment(cost)
    return cost[i, j].max() < 1000 and sum(must[q] for q in j) == sum(must)


def check_simple(script, path, wght=None, opsz=16):
    f = qa.Face(path, wght, opsz); k = 0.30 * 1000 / f.upem; out = []; seen = 0; cover = set(TTFont(path).getBestCmap())
    a, _, y0 = ink(f, f.shape(ref(script))[0], k); H = y0 - np.nonzero(a.any(1))[0].min() / k
    for cp, where, loops, height, below, parts in simple(script):
        c = chr(cp); name = ud.name(c, "").lower(); say = lambda t: out.append((cp, name, "", t))
        if cp not in cover:
            say("missing"); continue
        base = f.shape(carrier_of(script))[0]; run = [(f.hb.get_nominal_glyph(cp), 0, 0, 0)] if where == "letter" else (lambda whole: whole[:-len(base)] if script in RTL else whole[len(base):])(f.shape(carrier_of(script) + c)[0])
        if where != "letter" and cp != 0x25CC:              # text software puts a dotted circle under a sign that can't stand there: it isn't part of the sign
            run = [r for r in run if r[0] != f.hb.get_nominal_glyph(0x25CC)]
        got = ink(f, run, k)
        if got is None:
            say("nothing drawn"); continue
        seen += 1; a, x0, y0 = got; ys, xs = np.nonzero(a); left, width = xs.min(), xs.max() - xs.min() + 1
        lab, n = ndimage.label(a, np.ones((3, 3))); n = sum(1 for s in ndimage.sum(a, lab, range(1, n + 1)) if s > 8)
        bg, nb = ndimage.label(~np.pad(a, 1)); found = []
        for i in range(2, nb + 1):
            hy, hx = np.nonzero(bg == i)
            if len(hy) >= 5:
                found.append(((hx.mean() - 1 - left) / width, (y0 - (hy.mean() - 1) / k) / H))
        top, bottom = (y0 - ys.min() / k) / H, (y0 - ys.max() / k) / H
        if where == "letter":
            spots = [] if loops == "none" else [s.strip() for s in loops.split(",")]
            if loops == "any":
                pass
            elif loops[0].isdigit():                        # Chinese: how many, not where
                if str(len(found)) not in loops.split("/"):
                    say(f"{len(found)} loops, wanted {loops}")
            elif not fits(spots, found):
                say(f"loops at {' '.join(f'({x:.2f}, {y:.2f})' for x, y in found) or 'none'}, wanted {loops}")
            if height == "normal" and top > 1.13 or height == "tall" and top < 1.10:
                say(f"height {top:.2f}, wanted {height}")
            if below == "yes" and bottom > -0.08 or below == "no" and bottom < -0.08:
                say(f"lowest point {bottom:.2f}, wanted below the line: {below}")
        else:
            if loops != "any" and str(len(found)) not in loops.split("/"):
                say(f"{len(found)} loops, wanted {loops}")
            if where == "above" and bottom < 0.9 or where == "below" and top > qa.config(script).get("under", 0.02):   # signs may stand under a hook, beside the letter
                say(f"not {where} the letter ({bottom:.2f} to {top:.2f})")
            if where == "above and below" and not bottom < 0 < 0.9 < top:
                say(f"not above and below the letter ({bottom:.2f} to {top:.2f})")
        if parts != "any" and str(n) not in parts.split("/"):
            say(f"{n} parts, wanted {parts}")
    return out, seen


def rings(a, x, y0, k, H):
    """Places of the closed loops in a drawing: x as a part of its width, y as a part of the normal height."""
    left, width = x.min(), x.max() - x.min() + 1; bg, nb = ndimage.label(~np.pad(a, 1)); out = []
    for i in range(2, nb + 1):
        hy, hx = np.nonzero(bg == i)
        if len(hy) >= 5:
            out.append(((hx.mean() - 1 - left) / width, (y0 - (hy.mean() - 1) / k) / H))
    return out


def pieces(a):
    lab, n = ndimage.label(a, np.ones((3, 3)))
    return sum(1 for s in ndimage.sum(a, lab, range(1, n + 1)) if s > 8)


def check_hanging(script, path, wght=None, opsz=16):
    """Letters that hang from a headline. The normal height is the top of the headline."""
    f = qa.Face(path, wght, opsz); k = 0.30 * 1000 / f.upem; out = []; seen = 0; cover = set(TTFont(path).getBestCmap()); singles, joined = hanging(script)
    base = f.shape(carrier_of(script))[0][0][0]; a, _, y0 = ink(f, f.shape(ref(script))[0], k); H = y0 - np.nonzero(a.any(1))[0].min() / k; w0 = f.shape(carrier_of(script))[1]

    def headline(a, xs, y0):
        r = max(0, int((y0 - H * 0.95) * k)); return a[r].sum() / (xs.max() - xs.min() + 1) if r < len(a) else 0

    def bar(want, got, say):
        if want != "none" and not any({"full": got >= 0.88, "part": 0.5 <= got < 0.88, "none": got < 0.5}[w] for w in want.split("/")):
            say(f"headline covers {got:.2f}, wanted {want}")

    for cp, where, head, stem, loops, below, parts in singles:
        c = chr(cp); name = ud.name(c, "").lower(); say = lambda t: out.append((cp, name, "", t))
        if cp not in cover:
            say("missing"); continue
        carrier = "\u092a" if c == "\u093c" else carrier_of(script); whole = f.shape(carrier + c)[0]; bg = f.shape(carrier)[0][0][0]      # na and a dot are one character
        run = f.shape(c)[0] if where == "letter" else whole[1:] if where == "below" and c not in DOT_BELOW else [r for r in whole if r[0] != bg]      # a letter may change under a sign below it
        if script in ("tamil", "telugu", "kannada", "malayalam", "sinhala") and (where == "sign" or where == "letter" and ud.category(c)[0] == "M" or not any(r[0] == bg for r in whole)):
            run = [(f.hb.get_nominal_glyph(cp), 0, 0, 0)]    # a sign that makes one shape with its letter: look at the sign alone
        if c in DOT_BELOW and whole[0][0] != bg:
            run = [(f.hb.get_nominal_glyph(cp), 0, 0, 0)]    # the font joins them, so look at the dot alone
        got = ink(f, run, k)
        if got is None:
            say("nothing drawn"); continue
        seen += 1; a, x0, y0 = got; ys, xs = np.nonzero(a); found = rings(a, xs, y0, k, H); n = pieces(a); top, bottom = (y0 - ys.min() / k) / H, (y0 - ys.max() / k) / H
        if where == "letter":
            bar(head, headline(a, xs, y0), say)
            band = a[max(0, int((y0 - H * 0.75) * k)):max(0, int((y0 - H * 0.12) * k))]; col = band.mean(0) if len(band) else np.zeros(a.shape[1]); st = (np.nonzero(col > 0.93)[0] - xs.min()) / (xs.max() - xs.min() + 1)
            foot = a[max(0, int((y0 - H * 0.75) * k)):max(0, int((y0 - H * 0.02) * k))]; down = len(foot) and (foot.mean(0) > 0.96).any()      # the side of a heavy bowl is upright too, but not down to the foot
            if not any({"right": len(st) and st.max() > 0.68, "middle": len(st) and 0.4 < st.max() < 0.72, "none": not len(st) or st.max() < 0.84 or not down}[w] for w in stem.split("/")):
                say(f"stem at {st.max() if len(st) else 0:.2f} of the width, wanted {stem}")
            if not fits([] if loops == "none" else [s.strip() for s in loops.split(",")], found):
                say(f"loops at {' '.join(f'({x:.2f}, {y:.2f})' for x, y in found) or 'none'}, wanted {loops}")
            if below == "yes" and bottom > -0.08 or below == "no" and bottom < -0.08:
                say(f"lowest point {bottom:.2f}, wanted below the line: {below}")
        else:
            mid = x0 + (xs.min() + xs.max()) / 2 / k
            if not {"above": bottom > 0.82, "below": top < 0.25 or c in DOT_BELOW and bottom >= 0, "left": whole[-1][0] == bg, "right": mid > w0 * 0.6, "sign": True}[where]:
                say(f"not {where} the letter (x {mid:.0f}, height {bottom:.2f} to {top:.2f})")
            if str(len(found)) not in loops.split("/"):
                say(f"{len(found)} loops, wanted {loops}")
        if str(n) not in parts.split("/"):
            say(f"{n} parts, wanted {parts}")
    virama = {f.hb.get_nominal_glyph(ord(c)) for c in "\u094d\u09cd\u0a4d\u0acd\u0b4d" if ord(c) in cover}
    for t, parts, head, wider, what in joined:
        say = lambda x: out.append((ord(t[0]), what, t, x)); run, w = f.shape(t); got = ink(f, run, k)
        if got is None or any(g == 0 for g, *_ in run):
            continue
        seen += 1; a, x0, y0 = got; ys, xs = np.nonzero(a); one = max(f.shape(c)[1] for c in t if ud.category(c) == "Lo")
        if any(g in virama for g, *_ in run):
            say("shows the no-vowel sign"); continue
        bar(head, headline(a, xs, y0), say)
        if str(pieces(a)) not in parts.split("/"):
            say(f"{pieces(a)} parts, wanted {parts}")
        if wider == "no" and w > one * 1.45 or wider == "yes" and w < one * 1.1:
            say(f"{w / one:.2f} times as wide as one letter, wanted wider: {wider}")
    return out, seen


TLWG = [qa.FREE + f"tlwg/{n}.ttf" for n in ("Loma", "Waree", "Garuda", "Norasi", "Sawasdee", "Laksaman")]
TRUSTED = {"thai": [qa.FREE + "noto/NotoLoopedThai-Regular.ttf", *TLWG], "lao": [qa.FREE + "noto/NotoLoopedLao-Regular.ttf", qa.FREE + "lao/Phetsarath_OT.ttf"],
           "bengali": [qa.FREE + p for p in ("noto/NotoSansBengali-Regular.ttf", "lohit-bengali/Lohit-Bengali.ttf", "freefont/FreeSans.ttf", "noto/NotoSerifBengali-Regular.ttf", "fonts-beng-extra/Mukti.ttf", "fonts-beng-extra/LikhanNormal.ttf")],
           "gujarati": [qa.FREE + p for p in ("noto/NotoSansGujarati-Regular.ttf", "lohit-gujarati/Lohit-Gujarati.ttf", "noto/NotoSerifGujarati-Regular.ttf", "fonts-gujr-extra/Rekha.ttf", "samyak-fonts/Samyak-Gujarati.ttf")],
           "odia": [qa.FREE + p for p in ("noto/NotoSansOriya-Regular.ttf", "lohit-oriya/Lohit-Odia.ttf", "samyak-fonts/Samyak-Oriya.ttf", "fonts-orya-extra/utkal.ttf")],
           "sinhala": [*(qa.NPM + n + ".ttf" for n in ("noto-sans-sinhala", "noto-serif-sinhala", "abhaya-libre")), qa.FREE + "sinhala/lklug.ttf"],
           "malayalam": [*(qa.NPM + n + ".ttf" for n in ("noto-sans-malayalam", "noto-serif-malayalam", "manjari", "baloo-chettan-2", "anek-malayalam")), qa.FREE + "lohit-malayalam/Lohit-Malayalam.ttf"],
           "kannada": [*(qa.NPM + n + ".ttf" for n in ("noto-sans-kannada", "noto-serif-kannada", "baloo-tamma-2", "anek-kannada")), *(qa.FREE + p for p in ("lohit-kannada/Lohit-Kannada.ttf", "Gubbi/Gubbi.ttf", "Navilu/Navilu.ttf"))],
           "telugu": [*(qa.NPM + n + ".ttf" for n in ("noto-sans-telugu", "hind-guntur", "mandali", "anek-telugu", "baloo-tammudu-2", "noto-serif-telugu")), qa.FREE + "lohit-telugu/Lohit-Telugu.ttf"],
           "tamil": [qa.FREE + "noto/NotoSansTamil-Regular.ttf", qa.FREE + "lohit-tamil/Lohit-Tamil.ttf", *(qa.NPM + n + ".ttf" for n in ("hind-madurai", "mukta-malar", "catamaran", "baloo-thambi-2"))],
           "punjabi": [qa.FREE + p for p in ("noto/NotoSansGurmukhi-Regular.ttf", "lohit-punjabi/Lohit-Gurmukhi.ttf", "fonts-guru-extra/Saab.ttf", "noto/NotoSerifGurmukhi-Regular.ttf")],
           "hindi": [qa.FREE + p for p in ("noto/NotoSansDevanagari-Regular.ttf", "lohit-devanagari/Lohit-Devanagari.ttf", "freefont/FreeSans.ttf", "noto/NotoSerifDevanagari-Regular.ttf",
                                           "fonts-deva-extra/kalimati.ttf", "fonts-deva-extra/samanata.ttf", "fonts-deva-extra/chandas1-2.ttf")],
           "arabic": [qa.FREE + p for p in ("noto/NotoSansArabic-Regular.ttf", "noto/NotoNaskhArabic-Regular.ttf", "scheherazade/Scheherazade-Regular.ttf", "harmattan/Harmattan-Regular.ttf",
                                            "vazirmatn/Vazirmatn-Regular.ttf", "dejavu/DejaVuSans.ttf", "noto/NotoKufiArabic-Regular.ttf")]}


def main():
    script = sys.argv[1]; check = check_hanging if is_hanging(script) else check_simple if is_simple(script) else check_joined
    if "--trusted" in sys.argv:
        votes, has = collections.Counter(), collections.Counter(); why = {}
        for p in TRUSTED.get(script) or qa.config(script)["trusted"]:
            cover = set(TTFont(p).getBestCmap()); bad, n = check(script, p)
            print(f"{os.path.basename(p):36} {n} forms, {len([x for x in bad if x[3] != 'missing'])} complaints")
            for cp, name, form, t in bad:
                if t != "missing":
                    k = (cp, name, form, t.split("wanted")[0].split(" ")[0]); votes[k] += 1; why.setdefault(k, []).append(t)
            has.update(cover)
        for k, v in sorted(votes.items()):
            if v * 2 > has[k[0]]:
                print(f"  U+{k[0]:04X} {k[1]}, {k[2]}: {v} of {has[k[0]]} fonts: {collections.Counter(why[k]).most_common(1)[0][0]}")
        return 0
    path = next((a for a in sys.argv[2:] if not a.startswith("-")), None) or qa.bs.font_path(script); bad = []
    if script not in qa.SCRIPTS and qa.config(script).get("strokes"):      # Chinese: loops say little, so look at every stroke
        import qa_strokes
        fail = qa_strokes.check(qa.config(script), path)[1]; print("RESULT:", "needs a look" if fail else "pass"); return fail
    for w, o in ((400, 16), (800, 16), (200, 16), (400, 5)) if "fvar" in TTFont(path) else ((None, 16),):
        r, n = check(script, path, w, o); bad += r
        print(f"{w or ''} {n} forms checked against the description: " + ("all right" if not r else f"{len(r)} differ"))
        for cp, name, form, t in r[:40]:
            print(f"  U+{cp:04X} {name}, {form}: {t}")
    print("RESULT:", "pass" if not bad else "needs a look")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
