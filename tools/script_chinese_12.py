"""Arbux Chinese 12: original drawings for rare characters of extensions F and I (2CEB0 to 2EE5D) and the compatibility supplement (2F800 to 2FA1D). A labelled preview until it is reviewed.

About 960 parts are drawn as centre lines (tools/han/parts*.txt). tools/han/layout_12.txt says which parts a character is made of and where they stand;
tools/han_fit.py wrote it from Unicode's charts (tools/han_charts.py). What every character is made of: docs/scripts/chinese_12.txt.
"""
import han_kit

SCRIPT = dict(tag="hani", name="Chinese 12")
GALLERY = ("East Asia", "Chinese and Japanese", "𬺷𮤯𮯰")
SIZES = (16,)                                              # one drawing for every size: with the four sizes of Arbux Sans the file would be too large
CHARS = han_kit.fill(globals(), 12)
ABOUT = ("Every character fills a square. The words say which smaller characters or parts it is made of and where they stand. A part in brackets is made of parts itself.\n"
         "Dense characters have thinner strokes than simple ones, more so in bold.")
QA = han_kit.checks(12, CHARS, " ".join(map("".join, zip(*[iter(list(CHARS)[::40])] * 4))))
