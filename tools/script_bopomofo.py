"""Arbux Bopomofo: original drawings for the letters that spell the sounds of Chinese in Taiwan, with the letters added for Min Nan, Hakka,
Cantonese and the Miao languages. A labelled preview until it is reviewed.

Every letter fills a square of one em. The shapes are centre lines in tools/kana_shapes.py. What every character must look like: docs/scripts/bopomofo.txt.
"""
from fontTools import unicodedata as ud
from kana_shapes import BOPOMOFO, BOPOMOFO_MORE
from square import letter, ADVANCE

SCRIPT = dict(tag="bopo", lang="zh-Bopo", name="Bopomofo", rtl=False)
GALLERY = ("East Asia", "Mandarin and other languages of Taiwan", "ㄅㄆㄇㄈ")
SHAPES = {**BOPOMOFO, **BOPOMOFO_MORE}
LETTERS = {f"uni{ord(c):04X}": (ord(c), lambda P, t=t: (letter(P, [(t, None)]), {})) for c, t in SHAPES.items()}
LETTERS["uni02EA"] = (0x2EA, lambda P: (letter(P, [("30,34 30,78 74,78", (0, 0, 70, 100))]), {}))      # the two tone marks that only Bopomofo uses
LETTERS["uni02EB"] = (0x2EB, lambda P: (letter(P, [("30,34 30,78 74,78; 30,56 66,56", (0, 0, 70, 100))]), {}))
MARKS, COMPOSED, SIDES, KERNED, METRICS = {}, {}, {}, [], (1000, -250)
VERTICAL = True


def height(P): return P.cap
def anchors(*a): return {}
def advance(n): return 700 if n.startswith("uni02E") else ADVANCE


WORDS = {u: ud.name(chr(u)).lower() for u, _ in LETTERS.values()}
ABOUT = ("Bopomofo letters are simple parts of old Chinese characters. Each fills a square. A ring at the end of a stroke marks a sound of Min Nan or Hakka that Mandarin does not have.\n"
         "Small letters at the lower left are sounds that end a syllable.")
_l = list(BOPOMOFO); _s = _l[:21]; _m = _l[21:37]
QA = dict(strokes=True, code="Bopo", ocr=None, letters=_l[:40], ref="ㄖ", joined=False, marks=[], rivals=lambda c: _l[:40], room=(-260, 1010),
          trusted=["npm/noto-sans-cjk-tc", "npm/wqy-microhei", "droid/DroidSansFallbackFull.ttf"], words=" ".join(a + b + c for a, b, c in zip(_s * 4, (_m * 6)[::1], (_m * 6)[5:])), pointed="ㄖㄣ ㄖㄣ ㄕㄥ ㄦ ㄗ ㄧㄡ ㆠㆡㆢㆣ")
UNSEEN_OK = True                                           # some rare signs are in no published font: they are listed at the top of the description
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ㄅㄆㄉㄋㄌㄎㄐㄘㄛㄜㄞㄢㄣㄥㄪㄯㆠㆢㆣㆪㆴㆵㆸ", "where two strokes meet": "ㄊㄔㆨㆫㆮㆳ"}      # looked at zoomed in (qa_zoom.py)
