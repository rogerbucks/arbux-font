"""Arbux Cypriot: original drawings for the syllable signs of ancient Cyprus (about 1100 to 300 BC). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/cypriot*.txt. What every sign must look like: docs/scripts/cypriot.txt.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="cprt")
GALLERY = ("Europe and the Caucasus", "Greek and an older language, on ancient Cyprus", None)
OPT = dict(high=1.0, width=(1.0, 0.6))
FORMS = sign_script(globals(), "cypriot", side=0.8, **OPT)
ABOUT = "Cypriot signs are syllables made of straight and curved strokes."
_l, _words = samples(FORMS)
QA = dict(code="Cprt", codes='10800-10805 10808 1080A-10835 10837-10838 1083C 1083F', scale=(0, 724), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansCypriot-Regular.ttf"], pointed=_words)
