"""Arbux Anatolian Hieroglyphs: original drawings for the picture signs of the Hittite and Luwian kings (about 1400 to 700 BC). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/anatolian*.txt. What every sign must look like: docs/scripts/anatolian.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="hluw", name="Anatolian Hiero")
GALLERY = ("Middle East", "Luwian, in ancient Turkey and Syria", None)
METRICS = (1260, -360)
OPT = dict(high=1.2, width=(0.70, 0.26))
FORMS = sign_script(globals(), "anatolian", side=0.8, **OPT)
ABOUT = "Anatolian hieroglyphs are pictures of people, animals, buildings and tools, and plain line signs for syllables."
_l, _words = samples(FORMS)
QA = dict(code="Hluw", codes='14400-14646', scale=(0, 780), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansAnatolianHieroglyphs-Regular.ttf"], pointed=_words, room=(-500, 1400))
