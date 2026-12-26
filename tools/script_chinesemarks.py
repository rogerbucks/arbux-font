"""Arbux Chinese Marks: original drawings for rare marks used beside Chinese characters: old punctuation, Vietnamese reading marks and signs for the yangqin. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/chinesemarks.txt. What every sign must look like: docs/scripts/chinesemarks.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="hani", name="Chinese Marks")
GALLERY = ("East Asia", "Old Chinese punctuation, Vietnamese reading marks and rhythm signs for the yangqin", None)
METRICS = (1050, -300)
OPT = dict(high=1.15, width=(.8, .5))
FORMS = sign_script(globals(), "chinesemarks", side=0.9, right=(0x16FF0, 0x16FF1), **OPT)
ABOUT = "The two reading marks stand to the right of a character."
_l, _words = samples(FORMS, skip=(0x16FF0, 0x16FF1))
QA = dict(code="Zyyy", codes='16FE2-16FE3 16FF0-16FF6', scale=(0, 760), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansSymbols2-Regular.ttf"], pointed=_words, seat="\U00016FF2")
