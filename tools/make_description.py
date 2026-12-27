"""Writes docs/scripts/<script>.txt for a script drawn with tools/alphabet.py: what every character must look like.

    python3 tools/make_description.py cherokee

The plain words are ABOUT and WORDS in tools/script_<name>.py. Loops, height, depth and parts are measured on the trusted fonts in QA, never on Arbux.
"""
import importlib, os, sys
from functools import lru_cache
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from fontTools.ttLib import TTFont
from scipy import ndimage
import build_script as bs
import qa_describe as qd
import qa_script as qa

HEAD = """{title}: WHAT EACH CHARACTER MUST LOOK LIKE

The plain words say how each character is built. Loops, height, depth and parts were measured on {n} published font{s}, never on our drawings.
tools/qa_describe.py checks a font against this file.

HOW TO READ IT
{about}
Loops are closed rings, given as height and side: "bottom left" is a ring at the foot on the left. "over" is above the normal letter height, "under" is below the line.
"any" means styles differ too much to say. "?" after a loop means it is optional: styles differ. A slash means either is right.
Height: normal, tall (rises above the other letters) or small (a mark; its loops are only counted). Below: whether the character drops below the line. Parts: how many separate pieces.
{one}
CHARACTERS
code | character | where | loops | height | below | parts | description
"""


def spot(x, y):
    row = ["under" if y < -.02 else "bottom" if y < .35 else "middle" if y < .65 else "top" if y <= 1 else "over"]; col = ["left" if x < .33 else "middle" if x < .67 else "right"]
    for at, near, a, b in ((-.02, .08, "bottom", "under"), (.35, .11, "bottom", "middle"), (.65, .11, "middle", "top"), (1, .08, "top", "over")):
        if abs(y - at) < near:
            row = [a, b]
    for at, a, b in ((.33, "left", "middle"), (.67, "middle", "right")):
        if abs(x - at) < .09:
            col = [a, b]
    return "/".join(row) + " " + "/".join(col)


@lru_cache(None)
def face(path, ref):
    f = qa.Face(path); k = 0.30 * 1000 / f.upem; a, _, y0 = qd.ink(f, f.shape(ref)[0], k); return f, k, y0 - np.nonzero(a.any(1))[0].min() / k


def heavier(a, by):
    """The same drawing with every stroke wider (or narrower) by this many pixels on each side."""
    a = np.pad(a, 8)
    return ndimage.distance_transform_edt(~a) <= by if by > 0 else ndimage.distance_transform_edt(a) > -by


def facts(c, fonts, ref, count=False, picture=0, typed=False):
    """What the published fonts agree on for one character. picture (PICTURES in a script's module): small pictures full of tiny gaps are also measured
    with the published strokes this many units wider and narrower on each side. A gap or a join that comes and goes with that is a matter of stroke weight, not of the sign.
    typed (AS_TYPED in a script's module): measure what the published font shows when the letter is typed, because its glyph for the bare code is another form."""
    seen = []
    for path in fonts:
        if ord(c) not in fonts[path]:
            continue
        f, k, H = face(path, ref)
        circle = f.hb.get_nominal_glyph(0x25CC); got = qd.ink(f, [r for r in f.shape(c)[0] if r[0] != circle] if typed and c != "\u25cc" else [(f.hb.get_nominal_glyph(ord(c)), 0, 0, 0)], k)
        if got:
            a, _, y0 = got; ys, xs = np.nonzero(a); more = [(b, y0 + 8 / k) for by in (-picture, -picture / 2, picture / 2, picture) if by and (b := heavier(a, by * k)).any()]
            seen += [(qd.rings(b, np.nonzero(b)[1], y, k, H), qd.pieces(b), (y0 - ys.max() / k) / H, (y0 - ys.min() / k) / H) for b, y in more]; seen.append((qd.rings(a, xs, y0, k, H), qd.pieces(a), (y0 - ys.max() / k) / H, (y0 - ys.min() / k) / H))
    if not seen:
        return None
    many = "/".join(map(str, sorted({len(s[0]) for s in seen}))); base = [] if count else max((s[0] for s in seen), key=len); group = [[p] for p in base]; hits = [0] * len(base)
    for rings, *_ in seen if not count else ():                                  # the same loop in every font
        left = list(range(len(base)))
        for x, y in rings:
            j = min(left, key=lambda j: (base[j][0] - x) ** 2 + (base[j][1] - y) ** 2); left.remove(j); hits[j] += 1; group[j].append((x, y))
    loops = ", ".join(spot(*np.median(np.array(g), 0)) + ("" if h == len(seen) else "?") for g, h in zip(group, hits)) or (many if count else "none")
    low = [s[2] for s in seen]; high = [s[3] for s in seen]
    below = "yes" if max(low) < -.10 else "no" if min(low) > -.06 else "yes/no"; height = "tall" if min(high) > 1.13 else "normal" if max(high) < 1.10 else "normal/tall"
    return loops, height, below, "/".join(map(str, sorted({s[1] for s in seen}))), len([p for p in fonts if ord(c) in fonts[p]])


def main(script):
    mod = importlib.import_module(f"script_{script}"); cfg = qa.config(script); fonts = {p: set(TTFont(p).getBestCmap()) for p in cfg["trusted"]}; rows, one, alone = [], [], []; marks = {u: c for u, c, _ in mod.MARKS.values()}
    for u, words in sorted(mod.WORDS.items()):
        c = chr(u); got = facts(c, fonts, cfg["ref"], getattr(mod, "COUNT_ONLY", False), getattr(mod, "PICTURES", {}).get(u, 0), getattr(mod, "AS_TYPED", False)) or getattr(mod, "FACTS", {}).get(u)
        if got is None and any(u in f for f in fonts.values()):   # the trusted fonts show nothing: a sign that only joins two letters
            got = ("none", "normal", "yes", "1", 0)
        if got is None and getattr(mod, "UNSEEN_OK", False):
            if cfg.get("charts"):                              # rare Chinese: the words count, and the strokes are compared with Unicode's charts
                rows.append(f"U+{u:04X} | {c} | letter | any | any | any | any | {words}"); continue
            alone.append(f"U+{u:04X}"); continue
        if got is None:
            import glob                                        # no published font has it: measured on our own drawing, and the words say so
            own = [p for p in glob.glob(f"{bs.bv.ROOT}/build/scripts/Arbux*Preview*.ttf") if bs.family(script).replace(" ", "") + "[" in p]; got = facts(c, {p: set(TTFont(p).getBestCmap()) for p in own}, cfg["ref"]); words += " (in no published font we have: drawn from its name, and measured on our drawing)"
            if got is None:
                sys.exit(f"U+{u:04X} is in none of the trusted fonts")
        *f, n = got if len(got) == 5 else (*got, 1); side = marks.get(u)
        if f[2] == "yes" and u in getattr(mod, "STANDS", ()):            # letters that stand on the line in the Unicode chart but drop below it in the published font
            f[2] = "yes/no"
        if side:                                            # a mark: how many loops, and which side of the letter
            f = [str(0 if f[0] == "none" else f[0].count(",") + 1), "small", "yes" if side in ("bot", "low", "foot") else "no", f[3]]
        fix = {"parts": "any"} if u == 0x25CC else getattr(mod, "CORRECTIONS", {}).get(u, {})      # the dotted circle: the number of dots is a matter of style. CORRECTIONS in the script's module give their reasons there
        f = [fix.get(k, v) for k, v in zip(("loops", "height", "below", "parts"), f)]
        one += [f"U+{u:04X}"] * (n == 1 and len(fonts) > 1); rows.append(" | ".join([f"U+{u:04X}", "\u25cc" + c if side else c, fix.get("where") or dict(top="above", bot="below", low="below", mid="inside", left="left", right="right").get(side, "letter"), *f, words]))
    note = "" if not one else f"Measured on one font only{", or on pictures of the code chart" if hasattr(mod, "FACTS") else ""}, because hardly any font has them: {' '.join(one) if len(one) < 60 else f'{len(one)} characters, {one[0]} to {one[-1]}'}\n"
    note += "" if not cfg.get("charts") else "Hardly any font has these characters. Where a row says any four times, nothing was measured: every stroke is compared with Unicode's own charts instead (tools/qa_strokes.py).\n"
    note += "" if not alone else f"In no published font we have, so not measured and not listed: {' '.join(alone)}\n"
    note += "" if not getattr(mod, "CORRECTIONS", {}) else f"Corrected by hand, because measuring gives a wrong answer there (reasons: CORRECTIONS in tools/script_{script}.py): {' '.join(f'U+{u:04X}' for u in sorted(mod.CORRECTIONS))}\n"
    out = f"{bs.bv.ROOT}/docs/scripts/{script}.txt"; n = len(fonts)
    open(out, "w").write(HEAD.format(title=script.replace("_", " ").upper(), n=n, s="" if n == 1 else "s", about=mod.ABOUT, one=note) + "\n".join(rows) + "\n"); print(out, len(rows))


if __name__ == "__main__":
    main(sys.argv[1])
