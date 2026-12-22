"""Static fonts from the variable fonts: every named weight, upright and italic, Sans and Mono.

Overlaps are removed (static renderers expect it), then each font is hinted with ttfautohint
for crisp small sizes on Windows / low-DPI screens. Output: TTF + WOFF2 in build/var/static/.
"""
import copy, glob, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont, OverlapMode
import logging
import ttfautohint
import pathops
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.removeOverlaps import removeOverlaps
import build_var as bv
from qa_separation import raster


class _Failed(logging.Handler):
    def __init__(self):
        super().__init__(); self.names = []

    def emit(self, record):
        msg = record.getMessage()
        if "Failed to remove overlaps" in msg:
            self.names.append(msg.split("'")[1])


def union_by_contour(font, name):
    """Fallback when Skia can't simplify a whole glyph at once: union its contours one by one."""
    rp = RecordingPen(); font.getGlyphSet()[name].draw(rp)
    conts, cur = [], []
    for op, args in rp.value:
        cur.append((op, args))
        if op in ("closePath", "endPath"):
            conts.append(cur); cur = []
    acc = None
    for c in conts:
        p = pathops.Path(); pen = p.getPen()
        for op, args in c:
            getattr(pen, op)(*args)
        acc = p if acc is None else pathops.op(acc, p, pathops.PathOp.UNION, fix_winding=True)
    tp = TTGlyphPen(None); acc.draw(tp)
    g = tp.glyph(); g.recalcBounds(font["glyf"])
    font["glyf"][name] = g


def _ybounds(font):
    from fontTools.pens.boundsPen import BoundsPen
    gs = font.getGlyphSet(); y0 = y1 = 0
    for g in font.getGlyphOrder():
        bp = BoundsPen(gs); gs[g].draw(bp)
        if bp.bounds:
            y0, y1 = min(y0, bp.bounds[1]), max(y1, bp.bounds[3])
    return y0, y1


def family_win(srcs):
    """One usWinAscent/Descent for the whole family, covering every glyph of every weight and style
    (Windows clips outside it; Font Bakery wants it identical across the family)."""
    asc = desc = 0
    for src in srcs:
        vf = TTFont(src)
        asc, desc = max(asc, vf["OS/2"].usWinAscent), max(desc, vf["OS/2"].usWinDescent)
        for w in (200, 800):
            y0, y1 = _ybounds(instantiateVariableFont(TTFont(src), {"wght": w, "opsz": 16}))
            asc, desc = max(asc, round(y1)), max(desc, round(-y0))
    return asc, desc


def fit_win_metrics(font, win):
    font["OS/2"].usWinAscent, font["OS/2"].usWinDescent = win


def _ink(font):
    """Inked pixels of every glyph, to notice shapes that overlap removal damaged."""
    gs, out = font.getGlyphSet(), {}
    for n in font.getGlyphOrder():
        a = raster(gs, n)
        if a is not None:
            out[n] = int(a.sum())
    return out


def remove_overlaps(font):
    before = copy.deepcopy(font["glyf"].glyphs)
    ink = _ink(font)
    h = _Failed(); log = logging.getLogger("fontTools.ttLib.removeOverlaps"); log.addHandler(h)
    try:
        removeOverlaps(font, ignoreErrors=True)
    finally:
        log.removeHandler(h)
    for n in h.names:
        union_by_contour(font, n)
        print("  overlaps removed contour by contour:", n)
    after = _ink(font)
    for n in ink:                                          # Skia can also lose part of a shape without saying so
        off = abs(after.get(n, 0) - ink[n])
        if n in h.names or off <= 0.1 * ink[n]:            # outline rounding alone moves a few percent
            continue
        kept = font["glyf"].glyphs[n]
        font["glyf"].glyphs[n] = before[n]
        union_by_contour(font, n)
        a = raster(font.getGlyphSet(), n)
        if a is None or abs(int(a.sum()) - ink[n]) >= off:
            font["glyf"].glyphs[n] = kept
            print("  WARNING: overlap removal damaged", n)
        else:
            print("  part of the shape was lost, redone contour by contour:", n)


OUT = f"{bv.OUT}/static"
WEIGHTS = [(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]


def style_name(w, italic):
    return (("Italic" if w == "Regular" else w + "Italic") if italic else w)


def main():
    os.makedirs(OUT, exist_ok=True)
    made = []
    for fam, pat in [("ArbuxSans", "ArbuxSans"), ("ArbuxMono", "ArbuxMono")]:
        win = family_win([f"{bv.OUT}/unslimmed/{pat}{i}[opsz,wght].ttf" for i in ("", "-Italic")
                          if os.path.exists(f"{bv.OUT}/unslimmed/{pat}{i}[opsz,wght].ttf")])
        for italic in (False, True):
            src = f"{bv.OUT}/unslimmed/{pat}{'-Italic' if italic else ''}[opsz,wght].ttf"   # simple glyphs: safest for hinting
            if not os.path.exists(src):
                continue
            for wv, wn in WEIGHTS:
                vf = TTFont(src)
                st = instantiateVariableFont(vf, {"wght": wv, "opsz": 16}, overlap=OverlapMode.KEEP_AND_SET_FLAGS,
                                             updateFontNames=False)
                remove_overlaps(st)
                fit_win_metrics(st, win)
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
                if not italic and wn != "Bold": sel |= 0x40      # legacy subfamily is "Regular"
                st["OS/2"].fsSelection = sel | 0x80
                st["head"].macStyle = (1 if wn == "Bold" else 0) | (2 if italic else 0)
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
                f = TTFont(out)
                f["head"].flags |= 1 << 3          # hinted: force integer ppem (Font Bakery integer_ppem_if_hinted)
                f.save(out)
                f.flavor = "woff2"; f.save(out.replace(".ttf", ".woff2"))
                made.append(out)
                print("static:", os.path.basename(out))
    return made


if __name__ == "__main__":
    main()
