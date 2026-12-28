"""Export UFO 3 sources + designspace files from the built masters (build/var/masters/*.ttf).

The skeleton code in tools/ is the real source of the design; the UFOs are a standard, editable
snapshot of every master (outlines, metrics, character map, alternates and the full feature code),
so the fonts can be opened and rebuilt in any UFO tool (Fontra, FontForge, Glyphs, RoboFont, fontmake).
Output: build/sources/<Family>/*.ufoz (zipped UFO 3, about 1 MB each) and build/sources/<Family>.designspace.
They are not stored in the repository: each GitHub release carries them (tools/build_release.py).
"""
import glob, os, re, shutil, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
import ufoLib2
from fontTools.ttLib import TTFont
from fontTools.designspaceLib import DesignSpaceDocument, AxisDescriptor, SourceDescriptor, InstanceDescriptor
import build_var as bv

SRC = f"{bv.ROOT}/build/sources"
STYLES = [(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]


def to_ufo(ttf, family, style):
    f = TTFont(ttf)
    u = ufoLib2.Font()
    i = u.info
    i.familyName, i.styleName = family, style
    i.unitsPerEm = f["head"].unitsPerEm
    os2 = f["OS/2"]
    i.ascender, i.descender = os2.sTypoAscender, os2.sTypoDescender
    i.xHeight, i.capHeight = os2.sxHeight, os2.sCapHeight
    i.italicAngle = f["post"].italicAngle
    i.copyright = f["name"].getDebugName(0)
    i.openTypeNameLicense = "This Font Software is licensed under the SIL Open Font License, Version 1.1."
    i.openTypeNameLicenseURL = "https://openfontlicense.org"
    i.versionMajor, i.versionMinor = 0, round(bv.VERSION * 1000)
    rev = {}
    for uv, g in f.getBestCmap().items():
        rev.setdefault(g, []).append(uv)
    gs = f.getGlyphSet()
    order = f.getGlyphOrder()
    for name in order:
        g = u.newGlyph(name)
        g.width = f["hmtx"][name][0]
        g.unicodes = sorted(rev.get(name, []))
        gs[name].draw(g.getPen())
    u.lib["public.glyphOrder"] = order
    fea = ttf[:-4] + ".fea"
    if os.path.exists(fea):
        u.features.text = open(fea).read()
    return u


def export(prefix, family, italic):
    tag = "-Italic" if italic else ""
    masters = sorted(glob.glob(f"{bv.OUT}/masters/{prefix}{tag}-wght*-opsz*.ttf"))
    masters = [m for m in masters if ("-Italic-" in m) == italic]
    if not masters:
        return
    fam_dir = f"{SRC}/{prefix}"
    os.makedirs(fam_dir, exist_ok=True)
    ds = DesignSpaceDocument()
    for t, n, lo, df, hi in bv.AXES:
        a = AxisDescriptor(); a.tag, a.name, a.minimum, a.default, a.maximum = t, n, lo, df, hi
        ds.addAxis(a)
    for mpath in masters:
        w, o, g = (int(x or 0) for x in re.search(r"wght(\d+)-opsz(\d+)(?:-grade(-\d+))?", mpath).groups())
        style = f"{'Italic ' if italic else ''}wght{w} opsz{o}{f' grade{g}' if g else ''}"
        u = to_ufo(mpath, family, style)
        out = f"{fam_dir}/{os.path.basename(mpath)[:-4]}.ufoz"
        u.save(out, structure="zip", overwrite=True)
        s = SourceDescriptor(); s.path = out; s.filename = os.path.relpath(out, SRC)
        s.location = {"Weight": w, "Optical size": o, "Grade": g}
        ds.addSource(s)
    for wv, sty in STYLES:
        inst = InstanceDescriptor(); inst.familyName = family
        inst.styleName = ("Italic" if sty == "Regular" else sty + " Italic") if italic else sty
        inst.location = {"Weight": wv, "Optical size": 16}
        ds.addInstance(inst)
    ds.write(f"{SRC}/{prefix}{tag}.designspace")
    print("ufo:", f"{SRC}/{prefix}{tag}.designspace", len(masters), "masters")


def main():
    with Pool() as pool:
        pool.starmap(export, [(p, n, i) for p, n in [("ArbuxSans", "Arbux Sans"), ("ArbuxMono", "Arbux Mono")]
                              for i in (False, True)], chunksize=1)
    micro = f"{bv.OUT}/static/ArbuxMicro-Regular.ttf"
    if os.path.exists(micro):
        os.makedirs(f"{SRC}/ArbuxMicro", exist_ok=True)
        out = f"{SRC}/ArbuxMicro/ArbuxMicro-Regular.ufoz"
        to_ufo(micro, "Arbux Micro", "Regular").save(out, structure="zip", overwrite=True)
        print("ufo:", out)


if __name__ == "__main__":
    main()
