"""Static fonts from the variable fonts: every named weight, upright and italic, Sans and Mono.

Overlaps are removed (static renderers expect it), then each font is hinted with ttfautohint
for crisp small sizes on Windows / low-DPI screens. Output: TTF + WOFF2 in build/var/static/.
"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont, OverlapMode
import ttfautohint
import build_var as bv

OUT = f"{bv.OUT}/static"
WEIGHTS = [(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]


def style_name(w, italic):
    return (("Italic" if w == "Regular" else w + "Italic") if italic else w)


def main():
    os.makedirs(OUT, exist_ok=True)
    made = []
    for fam, pat in [("ArbuxSans", "ArbuxSans"), ("ArbuxMono", "ArbuxMono")]:
        for italic in (False, True):
            src = f"{bv.OUT}/{pat}{'-Italic' if italic else ''}[opsz,wght].ttf"
            if not os.path.exists(src):
                continue
            for wv, wn in WEIGHTS:
                vf = TTFont(src)
                st = instantiateVariableFont(vf, {"wght": wv, "opsz": 16}, overlap=OverlapMode.REMOVE_AND_IGNORE_ERRORS,
                                             updateFontNames=False)
                famname = fam.replace("Arbux", "Arbux ")
                sty = style_name(wn, italic).replace("Italic", " Italic").strip() if wn != "Regular" or italic else "Regular"
                rib = wn in ("Regular", "Bold")
                name = st["name"]
                fam_legacy = famname if rib else f"{famname} {wn}"
                sub_legacy = ("Bold " if wn == "Bold" else "") + ("Italic" if italic else ("Regular" if wn != "Bold" else ""))
                sub_legacy = sub_legacy.strip() or "Regular"
                for nid, val in [(1, fam_legacy), (2, sub_legacy), (4, f"{famname} {sty}"),
                                 (6, f"{fam}-{style_name(wn, italic)}"), (16, famname), (17, sty)]:
                    name.setName(val, nid, 3, 1, 0x409)
                name.removeNames(nameID=25)
                st["OS/2"].usWeightClass = wv
                sel = 0
                if italic: sel |= 0x01
                if wn == "Bold": sel |= 0x20
                if not italic and wn == "Regular": sel |= 0x40
                st["OS/2"].fsSelection = sel | 0x80
                st["head"].macStyle = (1 if wn == "Bold" else 0) | (2 if italic else 0)
                for t in ("STAT",):
                    if t in st:
                        del st[t]
                raw = f"{OUT}/{fam}-{style_name(wn, italic)}.unhinted.ttf"
                st.save(raw)
                out = raw.replace(".unhinted", "")
                try:
                    ttfautohint.ttfautohint(in_file=raw, out_file=out, hint_composites=True,
                                            default_script="latn", no_info=True)
                    os.remove(raw)
                except Exception as e:
                    print("hinting failed for", out, e)
                    os.replace(raw, out)
                f = TTFont(out); f.flavor = "woff2"; f.save(out.replace(".ttf", ".woff2"))
                made.append(out)
                print("static:", os.path.basename(out))
    return made


if __name__ == "__main__":
    main()
