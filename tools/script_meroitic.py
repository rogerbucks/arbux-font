"""Arbux Meroitic Hieroglyphs: original drawings for the picture letters of the kingdom of Meroe in Sudan (about 200 BC to 400 AD). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/meroitic*.txt. What every sign must look like: docs/scripts/meroitic.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="mero", name="Meroitic Hiero")
GALLERY = ("Africa", "Meroitic, the language of ancient Kush in Sudan", None)
METRICS = (1000, -360)
OPT = dict(high=1.15, width=(0.55, 0.35))
FORMS = sign_script(globals(), "meroitic", side=0.8, **OPT)
ABOUT = "Meroitic hieroglyphs are letters drawn as pictures: people, animals, plants and tools."
_l, _words = samples(FORMS)
QA = dict(code="Mero", codes='10980-1099F', scale=(-10, 720), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansMeroitic-Regular.ttf"], pointed=_words)
