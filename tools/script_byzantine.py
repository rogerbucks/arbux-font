"""Arbux Byzantine Music: original drawings for the signs of Byzantine chant, old and modern. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/byzantine.txt. What every sign must look like: docs/scripts/byzantine.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="latn", name="Byzantine Music")
GALLERY = ("Europe and the Caucasus", "Byzantine chant, the music of the Greek church. The signs stand above the words and show how the voice moves", None)
METRICS = (1000, -330)
OPT = dict(high=1.0, width=(.78, .4), drop=18)
FORMS = sign_script(globals(), "byzantine", side=1.0, **OPT)
ABOUT = "The signs are strokes, commas, hooks and dots, and some short Greek letters. Small signs are drawn larger than in the Unicode chart."
_l, _words = samples(FORMS)
QA = dict(code="Zyyy", chart='1D000', by_strokes=True, codes='1D000-1D0F5', scale=(0, 780), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoMusic-Regular.ttf"], pointed=_words)
