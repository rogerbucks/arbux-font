"""Arbux Aegean Numbers: original drawings for the numbers and measures of Linear A and Linear B. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/aegeannumbers*.txt. What every sign must look like: docs/scripts/aegeannumbers.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="linb", name="Aegean Numbers")
GALLERY = ("Europe and the Caucasus", "The numbers and measures of Linear A and Linear B", None)
OPT = dict(high=1.0, width=(1.0, .42))
FORMS = sign_script(globals(), "aegeannumbers", side=0.8, **OPT)
ABOUT = "Aegean numbers are built from uprights (ones), bars (tens), rings (hundreds) and rings with rays (thousands)."
_l, _words = samples(FORMS)
QA = dict(code="Zyyy", codes='10100-10102 10107-10133 10137-1013F', scale=(0, 800), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansLinearB-Regular.ttf"], pointed=_words)
