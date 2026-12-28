"""Arbux Old Kana: original drawings for the 285 old Japanese letters (hentaigana), the other ways to write a hiragana sound that schools dropped
in 1900. They live on in family names, old books and shop signs. A labelled preview until it is reviewed.

Every letter fills a square of one em. The shapes are centre lines in tools/hentaigana_shapes.py. What every character must look like:
docs/scripts/old_kana.txt.
"""
from fontTools import unicodedata as ud
from hentaigana_shapes import HENTAIGANA
from square import strokes, place, frame, inside, _sample, ADVANCE

SCRIPT = dict(tag="kana", lang="ja", name="Old Kana", rtl=False)
GALLERY = ("East Asia", "Japanese, before 1900", "\U0001B006\U0001B048\U0001B05B")
MARKS, COMPOSED, SIDES, KERNED, METRICS = {}, {}, {}, [], (1000, -250)
VERTICAL = True


def height(P): return P.cap
def drawn(P, t):
    """One thickness for the whole letter, as a brush would give it: the more line there is in the square, the thinner."""
    st = strokes(t, place(inside(None, frame(P))), 1.0, P.W); ink = sum(len(_sample(s)) for s in st) * 0.022; bold = max(0, min(1, (P.W - 72) / 56))
    for s in st:
        s.wf = max(0.78 - 0.25 * bold, min(0.98 - 0.08 * bold, 1.08 - 0.065 * ink + bold * (0.12 - 0.065 * ink)))
    return st


def anchors(*a): return {}
def advance(n): return ADVANCE


LETTERS = {f"u{u:05X}": (u, lambda P, t=t: (drawn(P, t), {})) for u, t in HENTAIGANA.items()}
WORDS = {u: "an old way to write " + ud.name(chr(u)).split("LETTER ")[1].rsplit("-", 1)[0].lower().replace("-", " or ") + ", form " + (ud.name(chr(u)).rsplit("-", 1)[1]) for u in HENTAIGANA}
ABOUT = ("Hentaigana are the other ways to write a hiragana sound, dropped by schools in 1900. Each is a Chinese character worn down by fast writing, and fills a square.\n"
         "One sound can have up to eleven forms, and one form can stand for two sounds.")
_l = [chr(u) for u in HENTAIGANA]


def rivals(c): return _l


QA = dict(strokes=True, code="Kana", wanted=_l, ocr=None, letters=_l, ref="\U0001B004", joined=False, marks=[], rivals=rivals, room=(-260, 1010), trusted=["npm/noto-serif-hentaigana"],
          words=" ".join("".join(_l[i:i + 4]) for i in range(0, len(_l), 4)), pointed="".join(_l[::9]))
ONE_WIDTH = True
FOLD = True                                                # see varstroke.py
SIZES = (16,)                                              # one design for every text size, so that the font stays small
ACCEPTED = {"where two strokes meet or cross at a narrow angle": "𛀐𛀔𛀕𛀜𛀝𛀟𛀤𛀧𛀩𛀫𛀰𛀱𛀻𛀽𛁀𛁉𛁋𛁌𛁎𛁐𛁑𛁜𛁞𛁣𛁤𛁦𛁮𛁳𛁹𛁺𛁻𛁼𛁽𛁿𛂃𛂆𛂋𛂏𛂗𛂚𛂣𛂧𛂩𛂱𛂳𛂴𛂵𛂷𛂺𛂼𛂽𛂾𛃁𛃈𛃊𛃋𛃏𛃑𛃛𛃠𛃡𛃢𛃦𛃫𛃬𛃭𛃰𛃴𛃵𛃶𛃺𛃾𛄁𛄅𛄆𛄇𛄈𛄉𛄎𛄑𛄒𛄓𛄔𛄖𛄚"}      # looked at zoomed in (qa_zoom.py)
