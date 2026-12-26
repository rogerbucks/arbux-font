"""Arbux Duployan: original drawings for Duployan shorthand, used for French, Chinook Jargon, Romanian and English. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/duployan.txt. What every sign must look like: docs/scripts/duployan.txt.
The letters stand side by side. In real shorthand they join into one line, and circles turn to fit: this preview doesn't do that.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="dupl", name="Duployan")
GALLERY = ("Europe and the Caucasus", "A French shorthand of 1860, also used for Chinook Jargon in Canada. Shown letter by letter: the letters don't join yet", None)
METRICS = (1320, -560)
OPT = dict(width=(0.95, 0.7))
FORMS = sign_script(globals(), "duployan", side=0.9, over=(0x1BC9E,), **OPT)
JOINERS = tuple(range(0x1BCA0, 0x1BCA4))                    # they say how strokes cross and step: nothing to see
ABOUT = "Duployan is a shorthand: letters are dots, lines, arcs and circles, and their size and direction tell them apart."
_l, _words = samples(FORMS, skip=(0x1BC9E,))
QA = dict(code="Dupl", codes='1BC00-1BC6A 1BC70-1BC7C 1BC80-1BC88 1BC90-1BC99 1BC9C-1BC9F', scale=(0, 700), ocr=None, letters=_l, words=_words, ref=_l[2], trusted=["noto/NotoSansDuployan-Regular.ttf"], pointed=_words)
