#!/usr/bin/env python3
"""Quick check for a fix to a few letters: which drawings changed, a small font with only those, and every check on it.

    python3 tools/quick.py                      # what this branch changed since it left origin/main
    python3 tools/quick.py --base HEAD          # what is not committed yet
    python3 tools/quick.py --also uni044B,g     # these glyphs too, changed or not
    python3 tools/quick.py --find               # only list what changed

1. FIND: every glyph is drawn as paths (not outlines) from the old and the new code, and compared. Copies (raised, lowered, above
   a letter, accented) are found the same way.
2. BUILD: Sans, Mono and Narrow, upright and italic, with the changed glyphs and the basic Latin, Greek and Cyrillic beside them.
   They go to build/quick/, never to fonts/.
3. CHECK: every check runs, and all faults are reported together. Pictures: build/quick/changed.png.

It does not replace the full build (tools/build_all.py): spacing and touching pairs with letters outside the small set, shapes that
must match, the other families and the download files are only checked there."""
import argparse, contextlib, glob, hashlib, io, os, subprocess, sys, tempfile, time, traceback
from multiprocessing import get_context

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/build/quick"
BUILDERS = ("build_", "varstroke", "slim", "spacing", "features", "headline", "skeleton", "webfonts")      # a change there can reach every letter
BESIDE = [*range(0x20, 0x7F), *range(0xA0, 0x180), *range(0x300, 0x370), *range(0x391, 0x3CA), *range(0x410, 0x450), *range(0x2000, 0x2070)]      # neighbours, accents and blanks


# ------------------------------------------------------------------ 1. find
def plain(x, seen=0):
    """A drawing as numbers and names, the same from run to run."""
    if isinstance(x, float):
        return round(x, 1) + 0.0
    if x is None or isinstance(x, (int, str, bool)):
        return x
    if seen > 8:
        return type(x).__name__
    if isinstance(x, (list, tuple)):
        return [plain(v, seen + 1) for v in x]
    if isinstance(x, dict):
        return [[str(k), plain(v, seen + 1)] for k, v in sorted(x.items(), key=lambda i: str(i[0]))]
    if hasattr(x, "segments"):                                                   # a finished outline (pathops)
        return [[v, plain(list(p), seen + 1)] for v, p in x.segments]
    if hasattr(x, "getVerbs"):                                                   # skia
        return [str(x.getVerbs()), [plain([p.x(), p.y()], seen + 1) for p in x.getPoints()]]
    names = [*getattr(x, "__dict__", {}), *(s for c in type(x).__mro__ for s in getattr(c, "__slots__", ()))]
    return [type(x).__name__, *([n, plain(getattr(x, n, None), seen + 1)] for n in sorted(set(names)))]


def signatures(tree):
    """One line per glyph of the code in `tree`: name and a fingerprint of how it is drawn."""
    sys.path[0] = f"{tree}/tools"
    import fit_bold as fb
    places = [fb.params(W, mono, False) for mono in (False, True) for W in (40, fb.REG, fb.BOLD[mono])]
    for name, (uni, fn) in fb.g.G.items():
        try:
            drawn = [plain(fn(p)) for p in places]
        except Exception as e:                                                   # some are only drawn in one of the two
            drawn = repr(e)
        scale = [fb.extras.wscale(name, W, mono=mono) for mono in (False, True) for W in (fb.REG, 140)]
        print(name, hashlib.sha1(repr([uni, drawn, plain(scale)]).encode()).hexdigest())


def fingerprints(tree):
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "--signatures", tree], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"could not read the drawings of {tree}:\n{r.stderr[-2000:]}")
    return dict(line.split() for line in r.stdout.splitlines() if len(line.split()) == 2)


def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True, check=True).stdout.strip()


def find(base):
    with tempfile.TemporaryDirectory() as tmp:
        old = f"{tmp}/old"
        git("worktree", "add", "--detach", "-q", old, base)
        try:
            before, after = fingerprints(old), fingerprints(ROOT)
        finally:
            git("worktree", "remove", "--force", old)
    changed = [n for n in after if before.get(n) != after[n]]
    gone = [n for n in before if n not in after]
    files = git("diff", "--name-only", base, "--", "tools").split()
    wide = [f for f in files if os.path.basename(f).startswith(BUILDERS) and f.endswith(".py")]
    return changed, gone, wide


# ------------------------------------------------------------------ 2. build
def build(job):
    family, italic, keep = job
    sys.path.insert(0, f"{ROOT}/tools")
    log = io.StringIO()
    try:
        with contextlib.redirect_stdout(log):
            import glyphs, accents, features, build_var as bv, build_narrow as bn
            import more_marks as mm
            bv.OUT = f"{OUT}/var"; os.makedirs(bv.OUT, exist_ok=True)
            bn.trim(set(keep), BESIDE)
            if family == "mono":
                import build_mono
                build_mono.main(italic)
            elif family == "narrow":
                bn.main(italic)
            else:
                bv.main(italic)
        return None
    except Exception:
        return f"{family}{' italic' if italic else ''} did not build:\n{traceback.format_exc()[-1500:]}"


# ------------------------------------------------------------------ 3. check
def checks(changed):
    var = f"{OUT}/var"
    fonts = sorted(glob.glob(f"{var}/Arbux*wght].ttf"))
    sys.path.insert(0, f"{ROOT}/tools")
    import qa_bumps, qa_linebox, qa_lines, qa_rhythm, qa_touching, qa_small, qa_confusables, qa_language
    qa_small.VAR = var

    def separation():
        r = subprocess.run([sys.executable, f"{ROOT}/tools/qa_separation.py", "--fonts",
                            *sorted(p for p in glob.glob(f"{var}/unslimmed/*.ttf")), "--glyphs", ",".join(changed)], capture_output=True, text=True)
        print("\n".join(line[:200] for line in (r.stdout + r.stderr).splitlines() if "NEW" in line or "new problems" in line))
        return r.returncode

    return [("smooth joins", lambda: qa_bumps.main(fonts)), ("smooth joins, large", lambda: qa_bumps.main([*fonts, "--large"])),
            ("gaps stay open", separation), ("nothing cut off", lambda: qa_linebox.main(fonts)), ("letters on their lines", lambda: qa_lines.main(fonts)),
            ("even spacing", lambda: qa_rhythm.main(var)), ("no touching", lambda: qa_touching.main(fonts)), ("clear when small", lambda: qa_small.main()),
            ("look-alikes", lambda: max(qa_confusables.main(f) for f in fonts)), ("design language", lambda: qa_language.main())]


def pictures(changed):
    """The changed glyphs of Sans, Regular and ExtraBold."""
    from fontTools.pens.freetypePen import FreeTypePen
    from fontTools.ttLib import TTFont
    from PIL import Image
    font = TTFont(f"{OUT}/var/ArbuxSans[opsz,wght].ttf")
    names = [n for n in changed if n in font.getGlyphOrder()][:60]
    if not names:
        return
    sheet = Image.new("L", (10 * 200, 2 * 260 * ((len(names) + 9) // 10)), 255)
    for row, w in enumerate((400, 800)):
        gs = font.getGlyphSet(location={"wght": w, "opsz": 16})
        for i, n in enumerate(names):
            pen = FreeTypePen(gs); gs[n].draw(pen)
            ink = pen.image(width=200, height=260, transform=(0.18, 0, 0, 0.18, 30, 60)).getchannel("A")
            sheet.paste(0, (i % 10 * 200, (2 * (i // 10) + row) * 260), ink)
    sheet.save(f"{OUT}/changed.png")


def main():
    ap = argparse.ArgumentParser(description="Quick check for a fix to a few letters")
    ap.add_argument("--base", default=None, help="compare with this commit; default: where the branch left origin/main")
    ap.add_argument("--also", default="", help="glyph names to include, changed or not")
    ap.add_argument("--find", action="store_true", help="only list what changed")
    a = ap.parse_args()
    start = time.time()
    changed, gone, wide = find(a.base or git("merge-base", "HEAD", "origin/main"))
    print(f"FOUND {len(changed)} changed glyphs: {' '.join(changed[:80])}{' ...' if len(changed) > 80 else ''}")
    if gone:
        print(f"GONE  {len(gone)}: {' '.join(gone[:40])}")
    if wide:
        print("NOTE  these change how every letter is built, so only the full build proves them:", " ".join(wide))
    changed += [n for n in a.also.split(",") if n and n not in changed]
    if a.find or not changed:
        return 0

    sys.path.insert(0, f"{ROOT}/tools")
    import glyphs                                                                # noqa: E402  (loads every glyph)
    byu = {u: n for n, (u, _) in glyphs.G.items() if u is not None}
    keep = sorted({*changed, *(byu[u] for u in BESIDE if u in byu)})
    for f in glob.glob(f"{OUT}/var/**/*.ttf", recursive=True):                  # an earlier run must not be checked again
        os.remove(f)
    jobs = [(family, italic, keep) for family in ("sans", "mono", "narrow") for italic in (False, True)]
    with get_context("spawn").Pool(min(6, os.cpu_count() or 1), maxtasksperchild=1) as pool:
        broken = [e for e in pool.map(build, jobs, chunksize=1) if e]
    print(*broken, sep="\n")
    print(f"BUILT in {time.time() - start:.0f}s")

    failed = ["build"] if broken else []
    for label, run in checks(changed):
        log = io.StringIO()
        try:
            with contextlib.redirect_stdout(log):
                bad = run()
        except (Exception, SystemExit):
            bad = 1; log.write(traceback.format_exc()[-1500:])
        print(f"{'FAIL' if bad else 'PASS'}  {label}")
        if bad:
            failed.append(label)
            lines = [line for line in log.getvalue().splitlines() if not line.startswith("PASS") and ", 0 of them not listed" not in line and "0 pairs out" not in line]
            print(*("      " + line[:220] for line in lines[:30]), sep="\n")
    pictures(changed)
    print(f"{'FAILED: ' + ', '.join(failed) if failed else 'All checks passed'} ({time.time() - start:.0f}s). Pictures: build/quick/changed.png")
    return 1 if failed else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["--signatures"]:
        signatures(sys.argv[2])
    else:
        sys.exit(main())
