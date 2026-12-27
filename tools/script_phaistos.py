"""Arbux Phaistos Disc: original drawings for the stamped signs of the Phaistos Disc from Crete (about 1700 BC). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/phaistos*.txt. What every sign must look like: docs/scripts/phaistos.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="latn", name="Phaistos Disc")
GALLERY = ("Europe and the Caucasus", "The Phaistos Disc from ancient Crete. Nobody can read it yet", None)
METRICS = (1000, -300)
OPT = dict(high=1.2, width=(0.88, 0.36))
FORMS = sign_script(globals(), "phaistos", side=0.8, under=(0x101FD,), **OPT)
ABOUT = "The signs of the Phaistos Disc are small pictures: people, animals, plants and tools."
_l, _words = samples(FORMS, skip=(0x101FD,))
QA = dict(code="Zyyy", codes='101D0-101FD', scale=(0, 700), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansSymbols2-Regular.ttf"], pointed=_words)
