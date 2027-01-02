"""Build every Arbux font in order: Sans (upright + italic), Mono, Narrow, Easy Read (from Sans), Joined, Micro, static + hinted, Math,
the web fonts split into groups of characters (tools/webfonts.py), Arbux Colour (emoji), Obsidian CSS, UFO sources (build/sources); copy the WOFF2 files into fonts/
and redraw the README's pictures from them.
After the variable fonts, the separation test runs (tools/qa_separation.py, report in build/qa/separation.txt);
the build stops if a glyph not in tools/qa_separation_known.txt loses a gap or counter at ExtraBold.

    python3 tools/build_all.py            # everything
    python3 tools/build_all.py --no-ufo   # skip the UFO export
"""
import glob, os, shutil, subprocess, sys, traceback
sys.path.insert(0, os.path.dirname(__file__))
from multiprocessing import get_context
from fontTools.ttLib import TTFont
import build_var, build_mono, build_micro, build_static, build_colour, build_easy, build_joined, build_math, build_narrow, qa_bumps, qa_colour, qa_joined, qa_outlines, webfonts

ROOT = build_var.ROOT


def variable(job):
    module, italic = job
    module = {"sans": build_var, "mono": build_mono, "narrow": build_narrow}[module]
    module.main(italic)


def separation():
    os.makedirs(f"{ROOT}/build/qa", exist_ok=True)
    r = subprocess.run([sys.executable, f"{ROOT}/tools/qa_separation.py"], capture_output=True, text=True)
    open(f"{ROOT}/build/qa/separation.txt", "w").write(r.stdout + r.stderr)
    print("separation:", (r.stdout.strip().splitlines() or ["?"])[-1])
    return r.returncode


def copy_woff2():
    out = f"{ROOT}/fonts"
    for f in glob.glob(f"{out}/variable/*.woff2"):          # a group that was renamed or dropped must not stay behind
        os.remove(f)
    for f in glob.glob(f"{build_var.OUT}/*wght].ttf"):
        web = f[:-4] + ".woff2"
        for path in (web, *(p for _, p in webfonts.parts(web) if "Joined" not in web)):
            shutil.copy(path, f"{out}/variable/")
    for f in glob.glob(f"{build_var.OUT}/static/*.woff2"):
        shutil.copy(f, f"{out}/static/")


if __name__ == "__main__":
    with get_context("spawn").Pool(min(6, os.cpu_count() or 1), maxtasksperchild=1) as pool:      # the variable fonts, side by side
        pool.map(variable, [("sans", False), ("sans", True), ("mono", False), ("mono", True), ("narrow", False), ("narrow", True)], chunksize=1)
    build_easy.main()                       # from the finished Sans
    build_joined.main()                     # from the masters of Sans
    wrong = []                              # every check runs, and all faults are reported together (issue 380)

    def check(run, why):
        try:
            if run():
                wrong.append(why)
        except (Exception, SystemExit) as e:
            traceback.print_exc()
            wrong.append(f"{why} ({e})")

    check(qa_joined.main, "the joins of Arbux Joined failed")
    check(lambda: qa_bumps.main([]) + qa_bumps.main(["--large"]), "strokes meet with a bump that tools/qa_bumps_known.txt does not list")
    webfonts.css(f"{ROOT}/web/arbux.css", TTFont(f"{build_var.OUT}/ArbuxSans[opsz,wght].ttf"))
    check(separation, "separation test failed: see build/qa/separation.txt")
    import qa_linebox, qa_lines, qa_rhythm, qa_touching, qa_small, qa_language, qa_shapes
    check(qa_linebox.main, "line box check failed: a character would be cut off")
    check(qa_lines.main, "a letter ends off its line: docs/design-spec.md, Where letters end")
    check(qa_rhythm.main, "uneven gaps, or a slanted letter out of its place: tools/qa_rhythm.py")
    check(qa_touching.main, "two characters touch: tools/qa_touching.py")
    check(qa_small.main, "unclear in small text on a screen: tools/qa_small.py")
    check(qa_language.main, "a letter breaks a rule of docs/design-language.md, or that page is out of date")
    check(qa_shapes.main, "characters that share a shape differ, or docs/shape-map.md is out of date")
    if wrong:
        sys.exit(f"{len(wrong)} checks failed:\n  " + "\n  ".join(wrong))
    build_micro.main()
    build_static.main()
    build_math.main()                       # from the finished Sans
    if qa_outlines.main([]):
        sys.exit("letters of the single-weight fonts have crossing lines or specks")
    copy_woff2()
    build_colour.main()                     # after copy_woff2: signs that Arbux Sans has keep its drawing
    if not qa_colour.main():
        sys.exit("the colour emoji test failed")
    import qa_coverage                      # which characters are in no Arbux font yet: build/qa/coverage.md
    if qa_coverage.main():
        sys.exit("characters are missing that docs/coverage-gaps.txt does not list")
    import qa_integrity
    if qa_integrity.main([]):
        sys.exit("the integrity check failed")
    import make_readme, build_obsidian
    make_readme.main()                      # the README's pictures and facts, drawn from the new fonts
    build_obsidian.main() if hasattr(build_obsidian, "main") else None
    if "--no-ufo" not in sys.argv:
        import export_ufo
        export_ufo.main()
    import qa_optimise                      # docs/optimisation-standard.md: a build that breaks it fails
    sys.exit(1 if qa_optimise.main([]) else 0)
