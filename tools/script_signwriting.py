"""Arbux SignWriting: original drawings for SignWriting, which writes sign languages. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/signwriting.txt. What every sign must look like: docs/scripts/signwriting.txt.
The signs stand in a row, upright, and the parts of a face sit on the head before them. This preview doesn't turn or fill a sign, and it can't
place signs above and beside one another: Unicode leaves that to other software.
"""
from signs import samples, sign_script

SCRIPT = dict(tag="sgnw", name="SignWriting")
GALLERY = ("Americas", "Writes the hands, face and movements of sign languages. Shown one after another: turning, filling and two-dimensional placing aren't done yet", None)
METRICS = (950, -350)
FACE = (*range(0x1DA00, 0x1DA37), *range(0x1DA3B, 0x1DA6D), 0x1DA75, 0x1DA84)      # laid over the head or body before them
OPT = dict(high=1.45, width=(0.7, 0.4), drop=20)
FORMS = sign_script(globals(), "signwriting", side=0.6, over=FACE, **OPT)
ABOUT = "SignWriting shows how a signer moves: hand shapes, contacts, arrows for movement, a head with the parts of a face, and the body."
_l, _words = samples(FORMS, skip=FACE)
QA = dict(code="Sgnw", codes='1D800-1DA8B 1DA9B-1DA9F 1DAA1-1DAAF', scale=(-200, 800), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NotoSansSignWriting-Regular.ttf"], pointed=_words, seat="\U0001D9FF")
