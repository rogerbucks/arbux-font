"""Find the ExtraBold stroke for the letters of the overseas scripts, so that their gaps stay open.

    python3 tools/fit_overseas.py              # every script: about 10 minutes on four processors
    python3 tools/fit_overseas.py thai hindi   # these only; the others keep their lines

ExtraBold has the stroke of Arbux Sans, 148 (Roger, 2027-01-01, "Do both"). A crowded letter closes up with it. For each letter this tries the full
stroke first and then lighter ones, down to the 128 that every letter had before, and keeps the heaviest with
  the same separate parts and enclosed spaces as Regular, and no new long slit (tools/qa_separation.py)
  the same structure of its outline as in Regular, or the variable font does not build
  no dent or filled ring when zoomed in that it doesn't have at 128 (tools/qa_zoom.py).
A letter that was closed at 128 already may not get worse.
  Letters that join   one stroke for the whole script, or the joins would show a step. A crowded letter may be STEP lighter.
  Other scripts       if more than a quarter of the letters need a lighter stroke, all of them get it.
  Signs               the small signs above and below letters keep 128: with more they run into one another.
  KEEP                these keep 128: with more, the parts of half the characters run together.

Writes tools/overseas_bold.txt, which params() in tools/build_script.py reads: script | stroke of the script | stroke: letters ...
Run it after drawing or changing letters, before a build.
"""
import importlib, os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
from scipy import ndimage as nd
import build_script as bs
import changed_scripts
import qa_separation as qa
import qa_zoom
import varstroke as vs

FULL = bs.WGHT[800]; TRIES = (FULL, 143, 138, 133, 128); STEP = 8
KEEP = ("chinese_", "seal")
HOLE = 30                                    # units: a space at least this wide is open enough
SLIT = 37.5 * qa.EM_PX / 1000                # pixels: narrower than this counts as a slit
PART = 300                                   # letters looked at in one go


class _Drawn:
    def __init__(self, path): self.path = path
    def draw(self, pen): pen.p.addPath(self.path)


class _Pen:
    def __init__(self): self.p = skia.Path()
    def moveTo(self, a): self.p.moveTo(*a)
    def lineTo(self, a): self.p.lineTo(*a)
    def qCurveTo(self, a, b): self.p.quadTo(*a, *b)
    def closePath(self): self.p.close()


def look(mod, n, wght):
    """(parts, enclosed spaces, narrowest of them, longest slit) of a letter, and the pieces of its outline. None: a blank. False: its structure broke."""
    p = bs.params(wght, 16, mod, n); st = mod.LETTERS[n][1](p)[0]
    if not st:
        return None
    try:
        cs = bs.outline(mod, n, st, p, wght, 16); kinds = [[o[0] for o in c] for c in cs]
        if hasattr(mod, "BARE"): kinds += [[o[0] for o in c] for c in bs.outline(mod, f"{n}|bare", mod.bare(n, p), p, wght, 16)]
        elif hasattr(mod, "features"): kinds += [[o[0] for o in c] for c in bs.hanging_body(mod, n, p, wght, 16)[0]]
    except (TypeError, IndexError, KeyError):
        return False
    pen = _Pen(); vs.draw(cs, pen, nd=2); ink = qa.raster({n: _Drawn(pen.p)}, n)
    if ink is None:
        return None
    ink = np.pad(ink, 2); _, parts = nd.label(ink, np.ones((3, 3))); bg, k = nd.label(~ink)
    wide = 2 * nd.maximum(nd.distance_transform_edt(~ink), bg, range(2, k + 1)) * 1000 / qa.EM_PX if k > 1 else np.array([])
    wide = wide[wide >= qa.SPECK + 2]; return (parts, len(wide)), wide.min(initial=999), qa.narrow(ink, SLIT), kinds


def worse(mod, n, W, all_):
    """Are there more dents than with the lightest stroke?"""
    faults = len(qa_zoom.letter(mod, n, 800, 16)[0])
    if not faults: return False
    bs.BOLD[mod.__name__[7:]] = all_, {n: TRIES[-1]}; return faults > len(qa_zoom.letter(mod, n, 800, 16)[0])


def most(mod, n, all_):
    """The heaviest stroke, up to that of the script, with which a letter stays as open as it must."""
    script = mod.__name__[7:]; zoom = "codes" not in getattr(mod, "QA", {}) and n not in qa_zoom.KNOWN.get(script, {})
    def at(W): bs.BOLD[script] = all_, {n: W}; return look(mod, n, 800)
    first = look(mod, n, 200); reg = look(mod, n, 400)                       # ExtraLight first, as in a build: it settles the structure
    if not first or not reg:
        return all_
    old = at(TRIES[-1])
    if not old:
        return TRIES[-1]
    for W in [w for w in TRIES[:-1] if w <= all_]:
        new = at(W)
        if not new or new[3] != reg[3]: continue
        same = new[0] == reg[0] and new[1] >= HOLE and new[2] <= max(qa.NOTCH, 1.5 * reg[2])
        no_worse = new[0] == old[0] and new[1] >= min(HOLE, old[1] - 4) and new[2] <= max(qa.NOTCH, 1.5 * reg[2], 1.15 * old[2])
        if (same or no_worse) and not (zoom and worse(mod, n, W, all_)):
            return W
    return TRIES[-1]


def part(job):
    script, names, all_ = job; mod = importlib.import_module(f"script_{script}"); return script, {n: most(mod, n, all_) for n in names}


def fitted(pool, scripts):
    """{script: {letter: stroke}} for {script: the most it may be}."""
    jobs, out = [], {s: {} for s in scripts}
    for s, all_ in scripts.items():
        names = list(importlib.import_module(f"script_{s}").LETTERS); jobs += [(s, names[i:i + PART], all_) for i in range(0, len(names), PART)]
    for s, own in pool.imap_unordered(part, sorted(jobs, key=lambda j: -len(j[1])), chunksize=1):
        out[s].update(own)
    return out


def near(mod, n, W, all_):
    """The stroke of a crowded letter that joins: no more than STEP lighter than its neighbours, unless its outline breaks there."""
    if W >= all_ - STEP: return W
    bs.BOLD[mod.__name__[7:]] = all_, {n: all_ - STEP}; first, reg, new = (look(mod, n, w) for w in (200, 400, 800))
    return all_ - STEP if not reg or new and new[3] == reg[3] else W


def level(script, own):
    """The stroke of the whole script."""
    row = sorted(own.values()); return row[len(row) // (10 if hasattr(importlib.import_module(f"script_{script}"), "BARE") else 4)]


def main(only):
    every = changed_scripts.every(); names = [s for s in only or every if not s.startswith(KEEP)]; keep = {s: v for s, v in bs.BOLD.items() if s in every and s not in names}
    with Pool() as pool:
        own = fitted(pool, {s: FULL for s in names}); all_ = {s: level(s, o) for s, o in own.items()}
        own.update(fitted(pool, {s: a for s, a in all_.items() if TRIES[-1] < a < FULL}))            # a lighter script is narrower too: look again
    for s in names:
        mod = importlib.import_module(f"script_{s}"); o = own[s]
        for n, base in mod.COMPOSED.items():                # a letter with a sign on it is the same letter
            if n in o and base in o: o[base] = min(o[base], o[n])
        o.update({n: min(o[n], o[base]) for n, base in mod.COMPOSED.items() if n in o and base in o})
        if hasattr(mod, "BARE"): o = {n: near(mod, n, w, all_[s]) for n, w in o.items()}
        o.update(dict.fromkeys(mod.MARKS, TRIES[-1])); keep[s] = all_[s], {n: w for n, w in o.items() if w < all_[s]}
        print(s, all_[s], len(keep[s][1]), "lighter", flush=True)
    keep.update({s: (TRIES[-1], {}) for s in every if s.startswith(KEEP)})
    with open(bs.BOLD_FILE, "w", encoding="utf8") as f:
        f.write("# Strokes in ExtraBold of the overseas scripts, written by tools/fit_overseas.py: script | all letters | crowded letters that stay lighter\n")
        for s, (a, o) in sorted(keep.items()):
            f.write(f"{s} | {a} | " + " ".join(f"{w}: " + " ".join(sorted(n for n in o if o[n] == w)) for w in sorted(set(o.values()))) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
