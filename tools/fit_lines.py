"""Choose the line height of each preview font: one of seven shared ones, so that lines stay even when a page mixes writing systems.

    python3 tools/fit_lines.py           # measures the fonts and rewrites tools/line_heights.txt, about a minute

It reads your own builds in build/scripts/, and for the other scripts the published set in preview/ (python3 tools/previews.py get).

Every script used to have a line height of its own, 64 different ones. Now it gets the first line that holds every character of the script by itself, in
Regular and in ExtraBold, and real words: Article 1 of the Universal Declaration of Human Rights where the gallery has it, sample letters elsewhere,
leaving out the most extreme 2%. A rare taller stack of signs still shows in full: usWinAscent and usWinDescent cover all the ink (build_var.finalize),
but it may come close to the next line.
"""
import os, sys, unicodedata
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import uharfbuzz as hb

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); LIST = f"{ROOT}/tools/line_heights.txt"
# name: units above and below the baseline. "even" is the line of Arbux Sans.
LINES = {"even": (1075, -330), "tall": (1260, -450), "deep": (1200, -650), "high": (1450, -650), "stacked": (1550, -1000),
         "deepest": (1550, -1250), "tallest": (1950, -1000)}
SPARE = 50             # units that a word may reach past its line: two lines then meet only where the tallest word stands under the deepest
CLOSE = 10             # the same for a single character, in Regular and in ExtraBold
BY_HAND = {"hebrew": "even"}      # one rare sign, ׈, reaches 42 units past the line; every other character fits in it
HEAD = """# Line height of each preview font, written by tools/fit_lines.py: script | line | how far 98% of its words reach above and below the baseline | how far its characters do
# even 1075 -330 (as in Arbux Sans), tall 1260 -450, deep 1200 -650, high 1450 -650, stacked 1550 -1000,
# deepest 1550 -1250, tallest 1950 -1000, in 1/1000 of the text size
"""


def chosen():
    """script -> line name, from the list."""
    rows = [r.split("|") for r in open(LIST, encoding="utf8") if r.strip() and r[0] != "#"]
    return {r[0].strip(): r[1].strip() for r in rows}


def line(script):
    """(ascent, descent) of a script's font. One that isn't listed yet has the line of Arbux Sans."""
    return LINES[chosen().get(script, "even")]


def square(script):
    """Chinese, Korean, Kana and Bopomofo sit in a square of one size, inside the line of Arbux Sans: nothing to measure."""
    return script.startswith("chinese") or script in ("korean", "kana", "old_kana", "bopomofo")


def reach(job):
    import make_gallery as g, qa_script as qa
    script, path = job
    font = hb.Font(hb.Face(hb.Blob.from_file_path(path))); passages = g.PASSAGES.get(script)
    texts = [p[2] for p in passages] if passages else [g.sample(qa.config(script)["pointed"], 3000)]
    top, low, above, below = [], [], 0, 0
    for word in " ".join(texts).split():
        buf = hb.Buffer(); buf.add_str(word); buf.guess_segment_properties(); hb.shape(font, buf)
        ink = [(p.y_offset + e.y_bearing, p.y_offset + e.y_bearing + e.height) for i, p in zip(buf.glyph_infos, buf.glyph_positions)
               for e in [font.get_glyph_extents(i.codepoint)] if e and e.height]
        if ink:
            top.append(max(a for a, _ in ink)); low.append(min(b for _, b in ink))
    for weight in (400, 800):
        font.set_variations({"wght": weight})
        ink = [e for c in font.face.unicodes if unicodedata.category(chr(c))[0] != "M" for e in [font.get_glyph_extents(font.get_nominal_glyph(c))] if e and e.height]
        above, below = max(above, *(e.y_bearing for e in ink)), min(below, *(e.y_bearing + e.height for e in ink))
    return script, int(np.percentile(top, 98)) if top else 0, int(np.percentile(low, 2)) if low else 0, above, below


def fit(top, low, above, below):
    return next((n for n, (a, d) in LINES.items() if top <= a + SPARE and low >= d - SPARE and above <= a + CLOSE and below >= d - CLOSE), "tallest")


def fonts():
    """(script, its font): your own build where there is one, else the published one."""
    import build_script as bs, changed_scripts
    found = []
    for n in changed_scripts.every():
        paths = [bs.font_path(n), f"{ROOT}/preview/{bs.family(n).replace(' ', '')}.ttf"]
        found += [(n, p) for p in paths if os.path.exists(p)][:1]
    return found


def main():
    import changed_scripts
    if len(fonts()) < len(changed_scripts.every()):
        sys.exit("Some fonts are missing, and their lines would be lost: run python3 tools/previews.py get")
    with Pool() as pool:
        rows = pool.map(reach, [f for f in fonts() if not square(f[0])], chunksize=1)
    with open(LIST, "w", encoding="utf8") as f:
        f.write(HEAD + "".join(f"{s} | {BY_HAND.get(s) or fit(*r)} | {r[0]} {r[1]} | {r[2]} {r[3]}\n" for s, *r in rows))
    print({n: list(chosen().values()).count(n) for n in LINES})


if __name__ == "__main__":
    main()
