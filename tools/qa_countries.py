"""Does the text's language bring the right country form, and are the measures of vertical text there? Part of tools/check_script.py for the scripts that fill a square.

    python3 tools/qa_countries.py chinese_1

Every form in tools/han/countries_<n>.txt has to come up in text of its own country, and in no other. Vertical text: every character moves the line on by the height of
its square and its ink starts where the font says.
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uharfbuzz as hb
from fontTools.ttLib import TTFont
import build_script as bs
import han_kit

TEXT = {"C": ("zh-Hans", "zh-CN"), "T": ("zh-Hant", "zh-TW", "zh-HK"), "J": ("ja",), "K": ("ko",)}      # as web pages and apps name the languages


def shaped(font, text, lang, down=False):
    b = hb.Buffer(); b.add_str(text); b.guess_segment_properties(); b.language = lang
    if text[0] in "、。":
        b.script = "Hani"                                    # as beside Chinese characters: a comma has no script of its own
    if down:
        b.direction = "ttb"
    hb.shape(font, b); return b


def main(script):
    path = bs.font_path(script); f = TTFont(path); mod = importlib.import_module(f"script_{script}"); order = f.getGlyphOrder(); cmap = f.getBestCmap(); font = hb.Font(hb.Face(hb.Blob.from_file_path(path))); bad = []
    n = script.split("_", 1)[1] if script.startswith("chinese_") else ""; want = {}
    for c, who, _ in han_kit.countries(n):
        want.update({(c, w): f"{cmap[ord(c)]}.{who.lower()}" for w in who})
    if script == "kana":
        want.update({(c, "T"): f"uni{ord(c):04X}.t" for c in mod.MIDDLE})
    chars = sorted({c for c, _ in want})
    for who, langs in TEXT.items():
        for lang in langs:
            for i in range(0, len(chars), 500):             # no spaces: every character gives one shape
                part = ("字" if n else "") + "".join(chars[i:i + 500]); got = [order[g.codepoint] for g in shaped(font, part, lang).glyph_infos]
                bad += [f"{c} in {lang}: {g}" for c, g in zip(part, got) if ord(c) in cmap and g != want.get((c, who), cmap[ord(c)])]
    forms = {g for g in want.values()}
    print(f"country forms: {len(forms)} drawings for {len(chars)} characters, {len(bad)} wrong" + "".join(f"\n  {b}" for b in bad[:20]))
    tall = []
    if "vmtx" not in f or "vhea" not in f:
        tall = ["no measures for vertical text"]
    else:
        glyf, vm, hm = f["glyf"], f["vmtx"].metrics, f["hmtx"].metrics
        for g in order:
            top = getattr(glyf[g], "yMax", None); high = 1000 if hm[g][0] else 0
            if vm[g][0] != high or top is not None and vm[g][1] != 880 - top:
                tall.append(f"{g}: {vm[g]}")
        some = [chr(u) for u in list(cmap)[1:400:7] if hm[cmap[u]][0]]
        tall += [f"{c} moves {p.y_advance}" for c in some for p in shaped(font, c, "ja", True).glyph_positions if p.y_advance != -1000]
    print(f"vertical text: {len(tall)} wrong" + "".join(f"\n  {t}" for t in tall[:20]))
    print(f"RESULT: {len(bad) + len(tall)} wrong"); return 1 if bad or tall else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
