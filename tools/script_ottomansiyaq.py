"""Arbux Ottoman Siyaq: original drawings for the bookkeeping numbers of the Ottoman Empire. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/ottomansiyaq.txt. What every sign must look like: docs/scripts/ottomansiyaq.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="arab", name="Ottoman Siyaq")
GALLERY = ("Middle East", "Siyaq numbers of the Ottoman Empire: words for numbers, written so short that they became signs. For account books, from right to left", None)
METRICS = (1150, -400)
OPT = dict(high=1.2, width=(.82, .4), drop=30)
FORMS = sign_script(globals(), "ottomansiyaq", side=0.8, **OPT)
ABOUT = "The numbers are shortened Arabic words. Tens begin with a small hook at the left, thousands have a tall arch."
_l, _words = samples(FORMS)
QA = dict(code="Zyyy", chart='1ED00', by_strokes=True, codes='1ED01-1ED3D', scale=(0, 780), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSerifOttomanSiyaq-Regular.ttf"], pointed=_words)
