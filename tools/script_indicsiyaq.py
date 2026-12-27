"""Arbux Indic Siyaq: original drawings for the bookkeeping numbers used in India under the Mughals and after. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/indicsiyaq.txt. What every sign must look like: docs/scripts/indicsiyaq.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="arab", name="Indic Siyaq")
GALLERY = ("South Asia", "Siyaq numbers of India: words for numbers, written so short that they became signs. For account books, from right to left", None)
METRICS = (1150, -400)
OPT = dict(high=1.2, width=(.82, .4), drop=30)
FORMS = sign_script(globals(), "indicsiyaq", side=0.8, **OPT)
ABOUT = "The numbers are shortened Arabic words. Tens begin with a loop at the left, thousands stand on a long base line."
_l, _words = samples(FORMS)
QA = dict(code="Zyyy", chart='1EC70', by_strokes=True, codes='1EC71-1ECB4', scale=(0, 780), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansIndicSiyaqNumbers-Regular.ttf"], pointed=_words)
