"""Arbux Small Seal: original drawings for the script of the Qin empire, 3rd century BC, as the dictionary Shuowen Jiezi keeps it. A preview until specialists approve it.

About 2,000 building blocks are drawn by hand (tools/signs/seal_parts.txt); the characters are put together from them (seal_a.txt to seal_c.txt), some with lines of
their own. Read with tools/signs.py: a box of 0 to 100, y down. The Unicode chart decides what each looks like. What each must look like: docs/scripts/seal.txt.
"""
import varstroke
from signs import samples, square_script

varstroke.AHEAD = True

SIZES = (16,)                                              # one drawing for every size: with the four sizes of Arbux Sans the file would be 44 MB
SCRIPT = dict(tag="seal", lang="lzh-Seal", name="Small Seal")
GALLERY = ("East Asia", None, None)
ABOUT = "Small seal characters are tall and narrow, with even strokes and round curves; left and right halves often mirror each other. Each stands in a square box. The words name the modern Chinese character first, then the building blocks by their modern forms."
FORMS = square_script(globals(), "seal", width=(1.0, .46), join=True)      # less extra weight in bold than the other square scripts: up to 30 strokes share one square
_l, _words = samples(FORMS)
QA = dict(code="Seal", codes="3D000-3FC3F", scale=(0, 1000), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=[], pointed=_words, room=(-400, 1200))
