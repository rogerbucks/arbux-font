"""Arbux Linear B: original drawings for the signs of Mycenaean Greek (about 1450 to 1200 BC). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/linearb*.txt. What every sign must look like: docs/scripts/linearb.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="linb", name="Linear B")
GALLERY = ("Europe and the Caucasus", "Mycenaean Greek, the oldest written Greek", None)
METRICS = (1000, -300)
OPT = dict(high=1.15, width=(0.75, 0.4))
FORMS = sign_script(globals(), "linearb", side=0.8, **OPT)
ABOUT = "Linear B signs are line drawings scratched into clay: syllables, and pictures of people, animals and goods."
_l, _words = samples(FORMS)
QA = dict(code="Linb", codes='10000-1000B 1000D-10026 10028-1003A 1003C-1003D 1003F-1004D 10050-1005D 10080-100FA', scale=(0, 800), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansLinearB-Regular.ttf"], pointed=_words)
