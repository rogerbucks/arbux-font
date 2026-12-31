"""Find the ExtraBold stroke for the letters of the overseas scripts, so that their gaps stay open.

    python3 tools/fit_overseas.py              # every script: about an hour and a half on four processors
    python3 tools/fit_overseas.py thai hindi   # these only; the others keep their lines
    python3 tools/fit_overseas.py --settle [names]    # only the second half: start from the strokes in the file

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

The second half builds the ExtraBold alone and runs the checks of a finished font on it: the description of each letter (tools/qa_describe.py),
words and pairs (tools/qa_script.py) and the zoomed letters. A letter with a fault that it doesn't have at 128 gets a lighter stroke, until none is left, in a few cases
less than 128, with the heights of before. The variable font is built at the end, and its letters
are compared with their description once more.

Writes tools/overseas_bold.txt, which params() in tools/build_script.py reads: script | stroke of the script | stroke: letters ...
Run it after drawing or changing letters, before a build.
"""
import contextlib, functools, importlib, io, multiprocessing, os, sys, tempfile
from concurrent.futures import ProcessPoolExecutor, as_completed
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
from scipy import ndimage as nd
import build_script as bs
import changed_scripts
import qa_describe as qd
import qa_script as qs
import qa_separation as qa
import qa_zoom
import varstroke as vs

FULL = bs.WGHT[800]; TRIES = (FULL, 143, 138, 133, 128); STEP = 8; LAST = (127, 122, 117)
HAND = {"khitan": {"uni18C49": FULL},          # with less, simplifying the outlines cuts a corner off this one in ExtraLight, and a leg comes loose
        "medefaidrin": {"uni16E6B": 130}}      # every other stroke from 116 to 138 leaves a dent, or closes it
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


_plans = {}
def dented(mod, n, opsz):
    """Has the letter a fault when zoomed in? With outlines of its own, as in tools/qa_zoom.py: a finished font settles some of them otherwise."""
    kept, vs.PLANS = vs.PLANS, _plans
    try:
        if (mod.__name__, n) not in _plans: qa_zoom.letter(mod, n, 400, 16)
        return qa_zoom.letter(mod, n, 800, opsz)[0]
    finally: vs.PLANS = kept


def zoomed(script, mod):
    out = {}
    for n in mod.LETTERS:
        if n not in qa_zoom.KNOWN.get(script, {}) and n not in accepted(mod):
            for o in (16, 72)[:1 + (len(getattr(mod, "SIZES", (1, 2))) > 1)]:
                if dented(mod, n, o): out["zoom", n] = {n}
    return out


def faults(script, mod):
    """{(kind, what): the letters it is about} in the ExtraBold of a script with the strokes of now."""
    from unittest import mock
    ref = bs.reference(mod, 800); path = bs.master(script, mod, 800, 16, ref, sorted(ref[1]), {}); face = qs.Face(path); out = {}
    drawn = lambda text: {face.names[g] for g, *_ in face.shape(text)[0]} & set(mod.LETTERS)
    out.update(zoomed(script, mod))
    if hasattr(mod, "QA") and "codes" in mod.QA: return out                       # hieroglyphs and other sets of signs: tools/qa_signs.py
    if os.path.exists(f"{bs.bv.ROOT}/docs/scripts/{script}.txt") and not (script not in qs.SCRIPTS and qs.config(script).get("strokes")):
        check = qd.check_hanging if qd.is_hanging(script) else qd.check_simple if qd.is_simple(script) else qd.check_joined
        for cp, name, form, say in check(script, path)[0]:
            out["description", cp, form, say.split(" ")[0] if say[0].isalpha() else ""] = drawn(form if form and form not in qd.FORMS else qd.text(chr(cp), form or "alone"))
    cfg = qs.config(script); found = {}
    with mock.patch.object(qs, "word_list", words):
        for o in (16, 5)[:1 + (bool(mod.MARKS) and 5 in getattr(mod, "SIZES", bs.bv.OPSZ))]:         # signs stack up higher in tiny text
            some = {}; qs.real_text(cfg, path if o == 16 else bs.master(script, mod, 800, o, ref, sorted(ref[1]), {}), 700, script, at=((800, o),), found=some)
            for kind, ex in some.items(): found.setdefault(kind, []).extend(ex)
    out.update({(kind, w): drawn(w) for kind, ex in found.items() for w, *_ in ex}); return out


_words = qs.word_list; qs.config = functools.lru_cache(None)(qs.config)
def words(cfg, n):
    try: return _words(cfg, n)
    except (OSError, IndexError): return []                 # its word list is not on this computer: the pairs of letters are looked at all the same


def accepted(mod):
    return {n for cs in getattr(mod, "ACCEPTED", {}).values() for c in cs for n in ((c,) if len(c) > 1 else (f"uni{ord(c):04X}", f"u{ord(c):04X}"))}


def signs(script, mod, all_, own):
    """Small signs keep 128, but at the heights of a heavier script a few get a dent from that: they take the nearest stroke without one."""
    sizes = (16, 72)[:1 + (len(getattr(mod, "SIZES", (1, 2))) > 1)]; own = dict(own)
    for n in mod.MARKS:
        if n in qa_zoom.KNOWN.get(script, {}) or n in accepted(mod): continue
        for w in (own.get(n, all_), *(w for w in TRIES[::-1] if w <= all_)):
            bs.BOLD[script] = all_, {**own, n: w}
            if not any(dented(mod, n, o) for o in sizes): own[n] = w; break
    return {n: w for n, w in own.items() if w < all_}


def built(script, mod):
    """The same faults in the finished variable font, which has rounded and simplified the outlines: a letter at its limit can just miss."""
    if not os.path.exists(f"{bs.bv.ROOT}/docs/scripts/{script}.txt") or "codes" in getattr(mod, "QA", {}): return {}
    path = bs.main(script); face = qs.Face(path); out = {}; drawn = lambda text: {face.names[g] for g, *_ in face.shape(text)[0]} & set(mod.LETTERS)
    for w, o in ((800, 16),):
        check = qd.check_hanging if qd.is_hanging(script) else qd.check_simple if qd.is_simple(script) else qd.check_joined
        for cp, name, form, say in check(script, path, w, o)[0]:
            out["description", cp, form, w] = drawn(form if form and form not in qd.FORMS else qd.text(chr(cp), form or "alone"))
    return {**out, **zoomed(script, mod)}


def settle(script, look=None):
    """Lighter strokes for the letters with which the built ExtraBold has a fault that it doesn't have at 128."""
    all_, own = bs.BOLD[script]; own = {**own, **HAND.get(script, {})}; say = []
    if all_ == TRIES[-1]: look = built                      # as heavy as before: only the letters that miss their description in the finished font
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        bs.OUT = d; mod = importlib.import_module(f"script_{script}"); refs = {w: bs.reference(mod, w) for w in (200, 400)}
        if hasattr(mod, "features"): mod.RULES = mod.features(refs[400][0], mod.K(bs.params(400, 16)))
        bs.master(script, mod, 200, next(iter(getattr(mod, "SIZES", bs.bv.OPSZ))), refs[200], sorted(refs[200][1]), {})       # it settles the structure of the outlines
        look = look or faults; bs.BOLD[script] = TRIES[-1], {}; old = faults(script, mod) if look is faults else {}; joined = hasattr(mod, "BARE")
        own.update({n: TRIES[-1] for ns in old.values() for n in ns if not joined})     # at the limit already: no heavier than before
        while True:
            bs.BOLD[script] = all_, own; new = {k: v for k, v in look(script, mod).items() if k not in old}; say.append(len(new))
            if not new: break
            step = False
            for n in set().union(*new.values()) - set(HAND.get(script, {})):
                at = own.get(n, all_); less = next((w for w in (*TRIES, *LAST) if w < at), None)
                if less is None or joined and less < all_ - STEP: step = True; continue
                same = {n, mod.COMPOSED.get(n, n)}; own.update({m: less for m in {*same, *(m for m, b in mod.COMPOSED.items() if b in same)} if own.get(m, all_) > less})
            if (step or not any(new.values())) and all_ == TRIES[-1]: break
            if step or not any(new.values()): say.append("(all lighter for " + " ".join(sorted(str(k[1]) for k, v in new.items() if not v or any(n in v and own.get(n, all_) <= (all_ - STEP if joined else LAST[-1]) for n in v)))[:60] + ")"); all_ = next(w for w in TRIES if w < all_)
            own = {n: w for n, w in own.items() if w < all_}
        own = signs(script, mod, all_, own)
    if look is faults:
        bs.BOLD[script] = all_, own; _, all_, own, more = settle(script, built); say.append("| built: " + more)
    return script, all_, own, " ".join(map(str, say))


def save(keep):
    with open(bs.BOLD_FILE, "w", encoding="utf8") as f:
        f.write("# Strokes in ExtraBold of the overseas scripts, written by tools/fit_overseas.py: script | all letters | crowded letters that stay lighter\n")
        for s, (a, o) in sorted(keep.items()):
            f.write(f"{s} | {a} | " + " ".join(f"{w}: " + " ".join(sorted(n for n in o if o[n] == w)) for w in sorted(set(o.values()))) + "\n")


def settled(names):
    """Several scripts side by side; each writes its line as soon as it is ready."""
    with ProcessPoolExecutor(os.cpu_count(), max_tasks_per_child=1, mp_context=multiprocessing.get_context("spawn")) as pool:
        for job in as_completed(jobs := {pool.submit(settle, s): s for s in names}):
            try: s, all_, own, say = job.result()
            except Exception as e: print(jobs[job], "NOT SETTLED:", repr(e)[:300], flush=True); continue
            save({**bs.bold(), s: (all_, own)}); print(s, all_, len(own), "lighter; faults:", say, flush=True)


def main(only):
    if "--settle" in only: return settled([s for s in only if s != "--settle"] or [s for s in bs.BOLD if not s.startswith(KEEP)])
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
    save(keep); bs.BOLD.update(keep); settled(names)


if __name__ == "__main__":
    main(sys.argv[1:])
