"""Arbux Chinese 10: original drawings for rare characters of extension B, last of five parts (28580 to 2A6DF). A labelled preview until it is reviewed.

About 960 parts are drawn as centre lines (tools/han/parts*.txt). tools/han/layout_10.txt says which parts a character is made of and where they stand;
tools/han_fit.py wrote it from Unicode's charts (tools/han_charts.py). What every character is made of: docs/scripts/chinese_10.txt.
"""
import han_kit

SCRIPT = dict(tag="hani", name="Chinese 10")
GALLERY = ("East Asia", "Chinese and Japanese", "𨭎𩸽𪘂")
SIZES = (16,)                                              # one drawing for every size: with the four sizes of Arbux Sans the file would be too large
CHARS = han_kit.fill(globals(), 10)
ABOUT = ("Every character fills a square. The words say which smaller characters or parts it is made of and where they stand. A part in brackets is made of parts itself.\n"
         "Dense characters have thinner strokes than simple ones, more so in bold.")
QA = han_kit.checks(10, CHARS, " ".join(map("".join, zip(*[iter(list(CHARS)[::40])] * 4))))
