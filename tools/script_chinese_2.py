"""Arbux Chinese 2: original drawings for the rest of the everyday standards of China, Taiwan and Japan, 5,260 characters: most traditional forms are here. A labelled preview until it is reviewed.

About 600 parts are drawn as centre lines (tools/han/parts*.txt). tools/han/layout_2.txt says which parts a character is made of and where they stand;
tools/han_fit.py wrote it. What every character is made of: docs/scripts/chinese_2.txt.
"""
import han_kit

SCRIPT = dict(tag="hani", name="Chinese 2")
GALLERY = ("East Asia", "Chinese and Japanese", "龜鱷貓")
SIZES = (16,)                                              # one drawing for every size: with the four sizes of Arbux Sans the file would be too large
CHARS = han_kit.fill(globals(), 2)
ABOUT = ("Every character fills a square. The words say which smaller characters or parts it is made of and where they stand. A part in brackets is made of parts itself.\n"
         "Dense characters have thinner strokes than simple ones, more so in bold.")
QA = han_kit.checks(2, CHARS, " ".join(map("".join, zip(*[iter(list(CHARS)[::40])] * 4))))
