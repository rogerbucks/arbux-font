"""Arbux Cypro-Minoan: original drawings for the undeciphered signs of Bronze Age Cyprus (about 1550 to 1050 BC). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/cyprominoan*.txt. What every sign must look like: docs/scripts/cyprominoan.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="cpmn", name="Cypro-Minoan")
GALLERY = ("Europe and the Caucasus", "Bronze Age Cyprus. Nobody can read it yet", None)
OPT = dict(high=1.1, width=(0.9, 0.55))
FORMS = sign_script(globals(), "cyprominoan", side=0.8, **OPT)
ABOUT = "Cypro-Minoan signs are simple line drawings pressed into clay."
_l, _words = samples(FORMS)
QA = dict(code="Cpmn", codes='12F90-12FF2', scale=(0, 810), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansCyproMinoan-Regular.ttf"], pointed=_words)
