"""Arbux Old Persian: original drawings for the wedge signs of the Persian kings (about 520 to 330 BC). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/oldpersian*.txt. What every sign must look like: docs/scripts/oldpersian.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="xpeo", name="Old Persian")
GALLERY = ("Middle East", "Old Persian, in ancient Iran", None)
OPT = dict(high=1.0, width=(0.85, 0.35))
FORMS = sign_script(globals(), "oldpersian", side=0.9, **OPT)
ABOUT = "Old Persian signs are groups of wedges cut into stone: upright, lying and hooked. Each wedge has a solid head and a thin tail."
_l, _words = samples(FORMS)
QA = dict(code="Xpeo", codes='103A0-103C3 103C8-103D5', scale=(-120, 760), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansOldPersian-Regular.ttf"], pointed=_words)
