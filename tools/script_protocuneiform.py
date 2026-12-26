"""Arbux Early Cuneiform Numbers: original drawings for the oldest written numbers, pressed into clay in Mesopotamia (about 3500 to 2300 BC). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/protocuneiform*.txt. What every sign must look like: docs/scripts/protocuneiform.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="xsux", name="Early Cuneiform")
GALLERY = ("Middle East", "The oldest written numbers, from ancient Iraq", None)
OPT = dict(high=1.0, width=(0.6, 0.28))
FORMS = sign_script(globals(), "protocuneiform", side=0.8, **OPT)
ABOUT = "These numbers were pressed with a round stylus: long and round marks, in rows."
_l, _words = samples(FORMS)
QA = dict(code="Pcun", codes='12550-12686', scale=(0, 100), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansCuneiform-Regular.ttf"], pointed=_words)
