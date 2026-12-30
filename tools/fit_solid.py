"""Find how bold the solid shapes (tools/solid.py) can get, so that their gaps stay open: tiles, chess, music, maths alphabets and the like.

In ExtraBold the lines of a crowded picture can meet. For each shape this tries the full extra weight first and then smaller shares of it, and
keeps the largest with which nothing joins or closes, upright and slanted, in Sans and squeezed into the cell of Mono (closing() in
tools/qa_separation.py). The cells of one picture of an old computer get one share, or their lines would not meet.

Writes tools/solid_caps.json. Run it after drawing or changing a solid shape, before a build (about three minutes): python3 tools/fit_solid.py
"""
import json, os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fit_bold
import glyphs as g
import qa_separation as qa
import solid
from more_grid import UPRIGHT

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "solid_caps.json")
SHARES = (1, 0.85, 0.7, 0.55, 0.4, 0.25, 0.1, 0)
KEEPS = qa.SHAPE_KEEPS + 0.04             # a little stricter than the check

FLOOR = 0.7                               # letters and Chinese chess pieces get at least this: a pale one among bold ones is worse than a small loop that closes


def together(key):
    """The shape is one of a set that is read in a row."""
    return isinstance(key, tuple) and key[0] != "legacy" or isinstance(key, int) and 0x1FA60 <= key < 0x1FA6E


def seen(n, weight, mono, italic, dx, look=qa.topology):
    """The parts and gaps of the glyph as a font shows it, in whole units. dx: where it stands, which decides how it is rounded."""
    a = fit_bold.ink(n, weight, mono, italic, nd=0, dx=dx)
    return None if a is None else look(a)


def fit(job):
    n, mono = job
    solid.CAPS.clear(); caps = solid.CAPS["mono" if mono else "sans"] = {}; solid._CACHE.clear()
    p = fit_bold.PS[(fit_bold.REG, mono, False)]; st = g.G[n][1](p)[0]
    if not st or not all(isinstance(s, solid.Cut) for s in st) or len(solid._CACHE) != 1:
        return n, mono, None, 1, True
    (key, looks), = solid._CACHE.items()
    if looks[1] == looks[2]:
        return n, mono, key, 1, True
    ways = [(i, dx) for i in ((False,) if n in UPRIGHT else (False, True)) for dx in (0, 0.25, 0.5, 0.75)]
    regular = {w: seen(n, fit_bold.REG, mono, *w, qa.open_in) for w in ways}
    for share in (s for s in SHARES if s >= FLOOR or not together(key)):
        caps[str(key)] = share
        if all(regular[w] is None or not qa.closing(regular[w], seen(n, fit_bold.BOLD, mono, *w), keeps=KEEPS) for w in ways):
            break
    return n, mono, key, share, share > 0


def main():
    with Pool() as pool:
        res = [r for r in pool.map(fit, [(n, m) for n in g.G for m in (False, True)], chunksize=40) if r[2] is not None]
    out = {}
    for mono, font in ((False, "sans"), (True, "mono")):
        rows = [r for r in res if r[1] == mono]; group = {}; share = {}
        for _, _, key, s, _ in rows:
            k = solid.WHOLE.get(key, key); group[k] = min(s, group.get(k, 1))
        for _, _, key, _, _ in rows:
            s = group[solid.WHOLE.get(key, key)]
            if s < 1:
                share.setdefault(str(s), set()).add(str(key))
        out[font] = {s: sorted(share[s]) for s in sorted(share, key=float)}
        print(f"{font}: {len(rows)} solid shapes, " + ", ".join(f"{len(k)} get {float(s):.0%}" for s, k in out[font].items()) + " of the extra weight, the rest all of it")
        print("  no bolder than Regular:", " ".join(n for n, _, _, _, ok in rows if not ok))
    json.dump(out, open(OUT, "w"), indent=0)


if __name__ == "__main__":
    main()
