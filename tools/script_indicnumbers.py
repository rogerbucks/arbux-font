"""Arbux Indic Numbers: original drawings for the signs for fractions, money and amounts that many scripts of northern India share. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/indicnumbers.txt. What every sign must look like: docs/scripts/indicnumbers.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="deva", name="Indic Numbers")
GALLERY = ("South Asia", "Fractions and money signs that many scripts of northern India share", None)
METRICS = (1000, -300)
OPT = dict(high=1.0, width=(1.0, .8))
FORMS = sign_script(globals(), "indicnumbers", side=0.9, **OPT)
ABOUT = "Upright strokes are quarters, slanted strokes are sixteenths."
_l, _words = samples(FORMS)
QA = dict(code="Zyyy", codes='A830-A839', scale=(0, 700), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansDevanagari-Regular.ttf"], pointed=_words)
