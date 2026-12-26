"""Arbux Coptic Numbers: original drawings for the epact numbers of Coptic and Arabic scribes in Egypt, used for dates and accounts. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/copticnumbers.txt. What every sign must look like: docs/scripts/copticnumbers.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="copt", name="Coptic Numbers")
GALLERY = ("Africa", "Epact numbers of Coptic scribes in Egypt, used for dates and accounts", None)
METRICS = (1050, -350)
OPT = dict(high=1.0, width=(1.0, .6))
FORMS = sign_script(globals(), "copticnumbers", side=0.9, under=(0x102E0,), **OPT)
ABOUT = "The numbers are small letters written fast in one line. A stroke below a number makes it a thousand."
_l, _words = samples(FORMS, skip=(0x102E0,))
QA = dict(code="Zyyy", codes='102E0-102FB', scale=(0, 700), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansSymbols2-Regular.ttf"], pointed=_words)
