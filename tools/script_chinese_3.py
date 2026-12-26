"""Arbux Chinese 3: original drawings for rare characters, the first half of what is left of the main Unicode block (4E00 to 9FFF). A labelled preview until it is reviewed.

About 600 parts are drawn as centre lines (tools/han/parts*.txt). tools/han/layout_3.txt says which parts a character is made of and where they stand;
tools/han_fit.py wrote it. What every character is made of: docs/scripts/chinese_3.txt.
"""
import han_kit

SCRIPT = dict(tag="hani", name="Chinese 3")
GALLERY = ("East Asia", "Chinese and Japanese", "囍丣匶")
SIZES = (16,)                                              # one drawing for every size: with the four sizes of Arbux Sans the file would be too large
CHARS = han_kit.fill(globals(), 3)
ABOUT = ("Every character fills a square. The words say which smaller characters or parts it is made of and where they stand. A part in brackets is made of parts itself.\n"
         "Dense characters have thinner strokes than simple ones, more so in bold.")
QA = han_kit.checks(3, CHARS, " ".join(map("".join, zip(*[iter(list(CHARS)[::40])] * 4))))
