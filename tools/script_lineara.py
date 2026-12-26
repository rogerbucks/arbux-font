"""Arbux Linear A: original drawings for the undeciphered signs of Minoan Crete (about 1800 to 1450 BC). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/lineara*.txt. What every sign must look like: docs/scripts/lineara.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="lina", name="Linear A")
GALLERY = ("Europe and the Caucasus", "Minoan, on ancient Crete. Nobody can read it yet", None)
METRICS = (1000, -300)
OPT = dict(high=1.15, width=(0.75, 0.4))
FORMS = sign_script(globals(), "lineara", side=0.8, **OPT)
ABOUT = "Linear A signs are line drawings scratched into clay: syllables, goods and measures."
_l, _words = samples(FORMS)
QA = dict(code="Lina", codes='10600-10736 10740-10755 10760-10767', scale=(0, 800), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansLinearA-Regular.ttf"], pointed=_words)
