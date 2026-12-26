"""Arbux Chinese 1: original drawings for the characters that Chinese and Japanese readers meet most, 5,009 of them (level 1 of the Chinese and of
the Japanese standard). A labelled preview until it is reviewed.

About 600 parts are drawn as centre lines (tools/han/parts*.txt). tools/han/layout_1.txt says which parts a character is made of and where they stand;
tools/han_fit.py wrote it. What every character is made of: docs/scripts/chinese_1.txt.
"""
import han_kit

SCRIPT = dict(tag="hani", name="Chinese 1")
GALLERY = ("East Asia", "Chinese and Japanese", "漢字")
SIZES = (16,)                                              # one drawing for every size: with the four sizes of Arbux Sans the file would be too large
CHARS = han_kit.fill(globals(), 1)
ABOUT = ("Every character fills a square. The words say which smaller characters or parts it is made of and where they stand. A part in brackets is made of parts itself.\n"
         "Dense characters have thinner strokes than simple ones, more so in bold.")
QA = han_kit.checks(1, CHARS, "人人生而自由 在尊严和权利上一律平等 他们赋有理性和良心 并应以兄弟关系的精神相对待 自由 尊厳 権利 平等 理性 良心 精神 行動")
