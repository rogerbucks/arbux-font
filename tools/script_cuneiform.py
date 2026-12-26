"""Arbux Cuneiform: original drawings for the wedge signs of Sumer, Akkad, Assyria and Babylon (about 3300 BC to 100 AD). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/cuneiform*.txt. What every sign must look like: docs/scripts/cuneiform.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="xsux")
GALLERY = ("Middle East", "Sumerian, Akkadian, Hittite and other languages of the ancient Middle East", None)
METRICS = (1240, -400)
OPT = dict(high=1.2, width=(0.56, 0.28))
FORMS = sign_script(globals(), "cuneiform", side=0.8, **OPT)
ABOUT = "Cuneiform signs are groups of wedges pressed into clay: upright, lying, slanting and hooked. Many signs hold another sign inside."
_l, _words = samples(FORMS)
QA = dict(code="Xsux", codes='12000-12399 12400-1246F 12470-12474 12475-12543', scale=(-158, 772), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansCuneiform-Regular.ttf"], pointed=_words, room=(-550, 1350))
