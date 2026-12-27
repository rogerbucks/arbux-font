"""Arbux Znamenny: original drawings for the signs of Znamenny chant, the old church song of Russia (from about 1000 AD). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/znamenny.txt. What every sign must look like: docs/scripts/znamenny.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="latn", name="Znamenny")
GALLERY = ("Europe and the Caucasus", "Znamenny chant, the old church song of Russia. The signs stand above the words and show how the voice moves", None)
METRICS = (1300, -450)
OPT = dict(high=1.25, width=(.82, .28))
RIGHT = (*range(0x1CF0C, 0x1CF18), 0x1CF2A, 0x1CF33, 0x1CF35, *range(0x1CF3B, 0x1CF41), 0x1CF44)
UNDER = (0x1CF23, 0x1CF25, 0x1CF26, 0x1CF28, 0x1CF36, 0x1CF37, 0x1CF41)
TOP = (0x1CF27, 0x1CF29, 0x1CF2B, 0x1CF2C, 0x1CF30, 0x1CF31, 0x1CF32, 0x1CF38, 0x1CF39, 0x1CF3A)
SIGNS = (*range(0x1CF00, 0x1CF2E), *range(0x1CF30, 0x1CF47))
LEFT = tuple(u for u in SIGNS if u not in {*RIGHT, *UNDER, *TOP})
FORMS = sign_script(globals(), "znamenny", side=1.3, under=UNDER, top=TOP, left=LEFT, right=RIGHT, **OPT)
ABOUT = "The signs are strokes, hooks and short thick dots, in many combinations. Small letters and marks beside a sign give the pitch."
_l, _words = samples(FORMS, skip=SIGNS)
QA = dict(code="Zyyy", chart='1CF00', by_strokes=True, codes='1CF00-1CF2D 1CF30-1CF46 1CF50-1CFC3', scale=(0, 780), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoZnamennyMusicalNotation-Regular.ttf"], pointed=_words)
