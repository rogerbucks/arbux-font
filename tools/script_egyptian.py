"""Arbux Egyptian Hieroglyphs: original drawings for the picture signs of ancient Egypt (about 3200 BC to 400 AD). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/egyptian*.txt. What every sign must look like: docs/scripts/egyptian.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="egyp", name="Egyptian Hiero")
GALLERY = ("Africa", "Ancient Egyptian", None)
METRICS = (1050, -250)
OPT = dict(high=1.3, width=(0.55, 0.33))
FORMS = sign_script(globals(), "egyptian", side=0.8, **OPT)
ABOUT = "Egyptian hieroglyphs are pictures of people, gods, animals, plants, buildings and tools. People and animals look to the left."
_l, _words = samples(FORMS)
QA = dict(code="Egyp", codes='13000-13455 13460-143FA', scale=(0, 1000), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NewGardiner.ttf", "noto/UniHieroglyphica.ttf"], pointed=_words, room=(-400, 1200))
