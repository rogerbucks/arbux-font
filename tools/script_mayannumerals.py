"""Arbux Mayan Numerals: original drawings for the numbers of the Maya. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/mayannumerals*.txt. What every sign must look like: docs/scripts/mayannumerals.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="latn", name="Mayan Numerals")
GALLERY = ("Americas", "The numbers of the ancient Maya", None)
OPT = dict(high=1.0, width=(1.0, 0.6))
FORMS = sign_script(globals(), "mayannumerals", side=0.8, **OPT)
ABOUT = "Mayan numbers count ones as dots and fives as bars, from zero (a shell) to nineteen."
_l, _words = samples(FORMS)
QA = dict(code="Zyyy", codes='1D2E0-1D2F3', scale=(0, 650), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansMayanNumerals-Regular.ttf"], pointed=_words)
