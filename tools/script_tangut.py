"""Arbux Tangut: original drawings for the script of the Tangut empire in north-west China, 11th to 16th century. A preview until specialists approve it.

882 components are drawn by hand (tools/signs/tangut_parts.txt); the characters are put together from them (tangut_a.txt, tangut_b.txt). Read with tools/signs.py:
a box of 0 to 100, y down. Every character fills the same square, as in Chinese. What each must look like: docs/scripts/tangut.txt.
"""
from signs import samples, square_script

SCRIPT = dict(tag="tang", lang="txg-Tang", name="Tangut")
GALLERY = ("East Asia", None, None)
ABOUT = "Tangut characters look like dense Chinese characters, but none is the same. Each fills one square box, and is put together from components, which are listed here too under 18800 to 18D7F and are named in the words of each character."
FORMS = square_script(globals(), "tangut")
_l, _words = samples(FORMS)
QA = dict(code="Tang", codes="16FE0 17000-18AFF 18D00-18D20 18D80-18DF2", scale=(0, 1000), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["npm/noto-serif-tangut"], pointed=_words, room=(-400, 1200))
