"""Build every Arbux font in order: Sans (upright + italic), Mono, Micro, static + hinted, ThoughtKnot
subsets, Obsidian CSS, UFO sources; then copy the WOFF2 files into fonts/.

    python3 tools/build_all.py            # everything
    python3 tools/build_all.py --no-ufo   # skip the UFO export
"""
import glob, os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
import build_var, build_mono, build_micro, build_static

ROOT = build_var.ROOT


def copy_woff2():
    out = f"{ROOT}/fonts"
    for f in glob.glob(f"{build_var.OUT}/*.woff2"):
        shutil.copy(f, f"{out}/variable/")
    for f in glob.glob(f"{build_var.OUT}/static/*.woff2"):
        shutil.copy(f, f"{out}/static/")


if __name__ == "__main__":
    build_var.main(False)
    build_var.main(True)
    build_mono.main(False)
    build_mono.main(True)
    build_micro.main()
    build_static.main()
    copy_woff2()
    import build_thoughtknot, build_obsidian
    build_thoughtknot.main() if hasattr(build_thoughtknot, "main") else None
    build_obsidian.main() if hasattr(build_obsidian, "main") else None
    if "--no-ufo" not in sys.argv:
        import export_ufo
        export_ufo.main()
    import qa_optimise                      # docs/optimisation-standard.md: a build that breaks it fails
    sys.exit(1 if qa_optimise.main([]) else 0)
