"""Arbux Chinese 5: original drawings for rare characters of the Unicode block called extension A (3400 to 4DBF). A labelled preview until it is reviewed.

About 600 parts are drawn as centre lines (tools/han/parts*.txt). tools/han/layout_5.txt says which parts a character is made of and where they stand;
tools/han_fit.py wrote it. What every character is made of: docs/scripts/chinese_5.txt.
"""
import han_kit

SCRIPT = dict(tag="hani", name="Chinese 5")
GALLERY = ("East Asia", "Chinese and Japanese", "㐂㙟䴉")
SIZES = (16,)                                              # one drawing for every size: with the four sizes of Arbux Sans the file would be too large
CHARS = han_kit.fill(globals(), 5)
ABOUT = ("Every character fills a square. The words say which smaller characters or parts it is made of and where they stand. A part in brackets is made of parts itself.\n"
         "Dense characters have thinner strokes than simple ones, more so in bold.")
QA = han_kit.checks(5, CHARS, " ".join(map("".join, zip(*[iter(list(CHARS)[::40])] * 4))))
