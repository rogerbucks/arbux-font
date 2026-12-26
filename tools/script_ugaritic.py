"""Arbux Ugaritic: original drawings for the wedge letters of the city of Ugarit (about 1400 to 1200 BC). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/ugaritic*.txt. What every sign must look like: docs/scripts/ugaritic.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="ugar")
GALLERY = ("Middle East", "Ugaritic, in ancient Syria", None)
OPT = dict(high=1.0, width=(0.85, 0.35))
FORMS = sign_script(globals(), "ugaritic", side=0.9, **OPT)
ABOUT = "Ugaritic letters are groups of wedges pressed into clay: upright, lying and hooked. Each wedge has a solid head and a thin tail."
_l, _words = samples(FORMS)
QA = dict(code="Ugar", codes='10380-1039D 1039F', scale=(-112, 740), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansUgaritic-Regular.ttf"], pointed=_words)
