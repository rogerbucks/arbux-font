"""Arbux Korean: original drawings for the whole Korean script. A preview (tools/build_script.py) until native readers approve it.

A Korean syllable is a square of two or three basic letters. Each letter is drawn once for every kind of square it can stand in:
14 vowel shapes (where the vowel sits) times 3 (no bottom letter, a light one, a crowded one). The 11,172 syllables are then put
together from those parts (finish()), so they cost almost nothing in file size and one better part improves hundreds of syllables.

Boxes are the ink's outer edge, so a heavier weight grows inwards and every syllable keeps its size.
"""
import math
from korean_fit import FIT
from skeleton import S, Dot, ring
from fontTools import unicodedata as ud

LETTERS, MARKS, COMPOSED, SIDES = {}, {}, {}, {}
KERNED = []
ADVANCE = 920                      # every syllable is equally wide, as Korean readers expect
FEATURES = ""
VERTICAL = True
INIT = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
VOWEL = "ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ"
FINAL = ["", *"ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ"]
PAIR = dict(zip("ㄲㄸㅃㅆㅉㄳㄵㄶㄺㄻㄼㄽㄾㄿㅀㅄ", ["ㄱㄱ", "ㄷㄷ", "ㅂㅂ", "ㅅㅅ", "ㅈㅈ", "ㄱㅅ", "ㄴㅈ", "ㄴㅎ", "ㄹㄱ", "ㄹㅁ", "ㄹㅂ", "ㄹㅅ", "ㄹㅌ", "ㄹㅍ", "ㄹㅎ", "ㅂㅅ"]))
CROWDED = set("ㄹㅂㅌㅍㅊㅎㄶㄺㄻㄼㄽㄾㄿㅀㅄ")
DEEP = "ㄹㅊㅌㅍㅎ"                    # first letters that need more height: a level vowel below them moves down


def height(P): return P.cap


def anchors(*a): return {}


# ---------------------------------------------------------------- the 14 consonants. (strokes across, strokes down): how crowded each is
COUNT = {"ㄱ": (1.4, 1.2), "ㄴ": (1.4, 1.2), "ㄷ": (2, 1.2), "ㄹ": (3, 1.6), "ㅁ": (2, 2), "ㅂ": (2.7, 2), "ㅅ": (1.4, 2), "ㅇ": (2, 2), "ㅈ": (2.2, 2),
         "ㅊ": (3.1, 2), "ㅋ": (2.2, 1.4), "ㅌ": (3, 1.4), "ㅍ": (2.2, 2.2), "ㅎ": (3.7, 2), "ㅿ": (2.2, 2), "ㆁ": (2.8, 2), "ㆆ": (3, 2)}


def full(P): return P.W * 0.94


def room(n, size):
    """The thickest stroke that leaves clear gaps between n strokes side by side."""
    return size / (n + 0.66 * (n - 1))


def thick(P, j, w, h):
    a, b = COUNT[j]; return min(full(P), room(a, h), room(b, w))


def consonant(P, j, box, lean, sw=None):
    """One basic consonant in a box. lean: ㄱ and ㅋ sweep to the left (beside an upright vowel)."""
    x0, y0, x1, y1 = box; sw = sw or thick(P, j, x1 - x0, y1 - y0); i = sw / 2
    x0, y0, x1, y1 = x0 + i, y0 + i, x1 - i, y1 - i; w, h = x1 - x0, y1 - y0; cx = (x0 + x1) / 2
    H = lambda t: y0 + t * h
    X = lambda t: x0 + t * w

    def leg(top):                                          # right side of ㄱ, from the top bar
        s = S(x0, top).L(x1, top)
        if lean:
            return s.C(x1, top - (top - y0) * 0.46, X(0.60), y0 + (top - y0) * 0.17, X(0.06), y0)
        return s.C(x1, top - (top - y0) * 0.45, X(0.985), y0 + (top - y0) * 0.25, X(0.93), y0)

    def legs(top, y=None):                                 # ㅅ hanging from (cx, top)
        d = top - y0
        return [S(cx, top).C(cx, top - d * 0.42, X(0.26), y0 + d * 0.16, x0, y0), S(cx + w * 0.02, top - d * 0.36).C(X(0.62), y0 + d * 0.32, X(0.80), y0 + d * 0.13, x1, y0)]
    if j == "ㄱ":
        out = [leg(y1)]
    elif j == "ㅋ":
        out = [leg(y1), S(x0, H(0.52)).L(X(0.83 if lean else 0.97), H(0.52 if not lean else 0.54))]
    elif j == "ㄴ":
        out = [S(x0, y1).L(x0, y0).L(x1, y0)]
    elif j == "ㄷ":
        out = [S(x1, y1).L(x0, y1).L(x0, y0).L(x1, y0)]
    elif j == "ㅌ":
        out = [S(x1, y1).L(x0, y1).L(x0, y0).L(x1, y0), S(x0, H(0.5)).L(X(0.96), H(0.5))]
    elif j == "ㄹ":
        out = [S(x0, y1).L(x1, y1).L(x1, H(0.51)).L(x0, H(0.51)).L(x0, y0).L(x1, y0)]
    elif j == "ㅁ":
        out = [S(x0, y0).L(x0, y1).L(x1, y1).L(x1, y0), S(x0, y0).L(x1, y0)]
    elif j == "ㅂ":
        out = [S(x0, y1).L(x0, y0).L(x1, y0).L(x1, y1), S(x0, H(0.52)).L(x1, H(0.52))]
    elif j == "ㅅ":
        out = legs(y1)
    elif j == "ㅈ":
        out = [S(X(0.05), y1).L(X(0.95), y1)] + legs(y1)
    elif j == "ㅊ":
        b = min(H(0.73), y1 - sw * 1.55); out = [S(X(0.30), y1).L(X(0.70), y1), S(X(0.04), b).L(X(0.96), b)] + legs(b)
    elif j == "ㅍ":
        out = [S(X(0.02), y1).L(X(0.98), y1), S(x0, y0).L(x1, y0), S(X(0.29), y1).L(X(0.29), y0), S(X(0.71), y1).L(X(0.71), y0)]
    elif j == "ㅇ":
        out = [ring(cx, H(0.5), w / 2, h / 2, 2.05)]
    elif j in "ㅎㆆ":
        b = H(0.76) if j == "ㅎ" else y1; t = b - max(sw * 1.42, h * 0.15); r = min(w * 0.46, max((t - y0) * 1.0, w * 0.40))
        out = [S(x0, b).L(x1, b), ring(cx, (t + y0) / 2, r, (t - y0) / 2, 2.05)]
        if j == "ㅎ":
            out.append(S(X(0.28), y1).L(X(0.72), y1))
    elif j == "ㅿ":
        out = [S(X(0.02), y0).L(cx, y1).L(X(0.98), y0), S(x0, y0).L(x1, y0)]
    elif j == "ㆁ":
        t = H(0.78); out = [ring(cx, (t + y0) / 2, w / 2, (t - y0) / 2, 2.05), S(cx, y1).L(cx, t)]
    for s in out:
        s.wf = min(1.0, sw / P.W)
    return out


ROUND = {"ㅇ": 1.10, "ㅁ": 1.12, "ㄷ": 1.18, "ㄴ": 1.18, "ㅂ": 1.25, "ㄹ": 1.25, "ㅌ": 1.25, "ㅍ": 1.15, "ㅎ": 1.62, "ㅅ": 1.30, "ㅈ": 1.25, "ㅊ": 1.40, "ㄱ": 1.40, "ㅋ": 1.40}


def cons(P, j, box, lean=False):
    """Any consonant or cluster in a box. A tall box is not filled: the letter keeps its proportions around the box's middle."""
    x0, y0, x1, y1 = box; parts = split(j); n = len(parts); w = x1 - x0
    if n == 1:
        most = ROUND.get(j, 1.2) * w
        if y1 - y0 > most:
            m = (y0 + y1) / 2 + (y1 - y0 - most) * 0.08; y0, y1 = m - most / 2, m + most / 2
        return consonant(P, j, (x0, y0, x1, y1), lean)
    gap = w * (-0.12 if parts[0] in "ㅅㅈ" and parts[0] == parts[1] else 0.085 if n == 2 else 0.06); each = (w - gap * (n - 1)) / n
    most = 2.35 * each
    if y1 - y0 > most:
        m = (y0 + y1) / 2 + (y1 - y0 - most) * 0.08; y0, y1 = m - most / 2, m + most / 2
    b = [(x0 + i * (each + gap), y0, x0 + i * (each + gap) + each, y1) for i in range(n)]
    sw = min(thick(P, p, each * 1.06, y1 - y0) for p in parts)
    return [s for p, q in zip(parts, b) for s in consonant(P, p, q, lean and p in "ㄱㅋ" and n == 2 and parts[0] == parts[1], sw)]


def split(j):
    return [q for p in j for q in PAIR.get(p, p)]


# ---------------------------------------------------------------- the squares. f: 0 no bottom letter, 1 a light one, 2 a crowded one
TOP, BOT, LEFT, RIGHT = 785, -85, 50, 876
FTOP = (None, 212, 256)            # top of the bottom letter beside an upright vowel
FLOW = (None, 218, 258)            # and under a level one
STEM = (BOT, 250, 292)             # foot of an upright vowel
KIND = dict(zip(VOWEL, ["a", "ae", "a", "ae", "eo", "e", "eo", "e", "o", "wa", "wae", "oe", "o", "u", "wo", "we", "wi", "u", "eu", "ui", "i"]))
WIDE = {"a": (88, 528), "i": (108, 534), "eo": (80, 533), "ae": (89, 466), "e": (80, 474), "o": (146, 762), "u": (156, 766), "eu": (154, 752), "wa": (94, 563), "wae": (88, 502), "oe": (119, 597), "wo": (129, 589), "we": (95, 506), "wi": (127, 570), "ui": (115, 608)}      # first letter, sideways
FOOT = {"o": (368, 477, 509), "u": (406, 463, 478), "eu": (293, 416, 443), "ui": (346, 422, 450), "wa": (378, 443, 480), "wae": (379, 460, 502), "oe": (382, 480, 473), "wo": (388, 486, 506), "we": (416, 485, 500), "wi": (394, 469, 486)}
SOLE = {"a": (154, 336, 370), "eo": (158, 318, 357), "ae": (149, 328, 349), "e": (119, 306, 330), "i": (146, 325, 374)}      # foot of a first letter beside an upright vowel
# vowels, as centre lines. Tuples of three are for no, a light or a crowded bottom letter
MID = {"a": (414, 508, 546), "eo": (437, 522, 543), "ae": (410, 529, 544), "e": (429, 496, 552), "i": (408, 505, 530)}      # height of the short bars on an upright vowel
STEMS = {"a": [693], "i": [750], "eo": [762], "ae": [575, 764], "e": [613, 780], "wa": [702], "wae": [600, 779], "oe": [750], "wi": [741], "ui": [746], "wo": [752], "we": [611, 778]}
ARM = {"eo": 575, "e": 507, "wo": 506, "we": 437}      # where a bar pointing left starts
BAR = {"o": (70, 316, 354), "u": (264, 379, 402), "eu": (78, 340, 366), "ui": (173, 335, 369), "wi": (284, 378, 406), "wa": (152, 326, 356), "wae": (137, 314, 356), "oe": (162, 322, 352), "wo": (296, 401, 418), "we": (306, 392, 412)}      # height of the level stroke
END = {"o": 866, "u": 866, "eu": 866, "wa": 682, "wae": 594, "oe": 714, "wo": 653, "we": 519, "wi": 609, "ui": 734}      # right end of the level stroke
POST = {"wa": 329, "wae": 272, "oe": 366, "wo": 353, "we": 311, "wi": 385}      # the short upright on it
SIDE = {"wa": (388, 466, 504), "wae": (384, 497, 575), "wo": (156, 324, 352), "we": (195, 324, 356)}      # height of the second vowel's bar
TIP = {"o": (326, 441, 460), "wa": (334, 403, 437), "wae": (342, 401, 462), "oe": (338, 437, 434)}      # top of the short upright on ㅗ
TWIN = {"a": (128, 92, 90), "eo": (110, 85, 76), "ae": (112, 70, 88), "e": (128, 98, 70)}      # half the distance between two short bars


HIGH = "ㅎㅊ"                       # first letters stacked three high: a level vowel below them moves down most
DROP = {"o": (24, 24, 24), "u": (24, 56, 44), "eu": (24, 40, 32), "wo": (24, 50, 36), "we": (24, 50, 36), "wi": (24, 50, 36)}


def down(j, k, f):
    """How far a level vowel k moves down below the first letter j."""
    return DROP.get(k, DROP["o"])[f] if j in HIGH else (0, 30, 22)[f] if j in DEEP else 0


GROUP = {"a": "tall", "i": "tall", "eo": "tall", "ae": "narrow", "e": "narrow", "o": "o", "u": "level", "eu": "level"}      # the rest: corner


def fit(j, k, f):
    """Small corrections of a first letter's box (left, foot, right, top), measured letter by letter."""
    return FIT.get(f"{j}{GROUP.get(k, 'corner')}{f}", (0, 0, 0, 0))


def initial_box(kind, f, j):
    return tuple(a + b for a, b in zip(square(kind, f, j), fit(j, kind, f)))


def square(kind, f, j):
    x0, x1 = WIDE[kind]
    if j in PAIR and kind in UPRIGHT:
        x0, x1 = x0 - 12, x1 + (0 if kind in ("ae", "e") else 14) + (6 if j in "ㅆㅉ" else 0)
    if j in ("ㅁ", "ㅂ") and kind in UPRIGHT:             # a closed box looks bigger than an open letter
        x0, x1 = x0 + 4, x1 - 16
    tall = 24 if j in "ㅎㅊ" and j else 0                  # their short top stroke stands above the other letters
    if kind in FOOT:
        return x0, FOOT[kind][f] - down(j, kind, f), x1, (770 if not f else 785) + tall - (0 if f else 4)
    return x0, SOLE[kind][f] - down(j, "o", f) * 0.4 - (16 if j == "ㅎ" else 0), x1, (715, 762, 768)[f] + (down(j, "o", f) * 0.4 if not tall else tall)


def upright(P, xs, f, sw, arms=(), y=None):
    """Upright vowel strokes at xs, and short bars: arms = [(from x, to x)] at the heights y."""
    i = sw / 2; out = []
    for k, x in enumerate(xs):
        d = 30 if len(xs) == 2 and k == 0 else 0           # the inner of two strokes is a little shorter
        out.append(S(x, TOP - i - d).L(x, STEM[f] + i + (d if not f else d * 0.4)))
    return out + [S(a, h).L(b, h) for a, b in arms for h in y]


def vowel(P, v, f, low=0):
    """A vowel in place. The numbers are centre lines. low: how far a level bar moves down for a deep first letter."""
    base = full(P); two = lambda d: (mid + d, mid - d); d2 = TWIN.get(KIND[v], TWIN["a"])[f]; cap = lambda k: min(base, k)
    k = KIND[v]; sw = base; out = []; mid = MID.get(k, MID["a"])[f]
    if k in ("a", "eo", "ae", "e", "i"):
        ys = (mid,) if v in "ㅏㅓㅐㅔㅣ" else two(d2)
        if len(ys) == 2:
            sw = cap(d2 * 2 * 0.60)
        if k in ("ae", "e"):
            sw = min(sw, 104)
        i = sw / 2
        out = {"a": lambda: upright(P, STEMS[k], f, sw, [(STEMS[k][0], RIGHT - 8 - i)], ys), "i": lambda: upright(P, STEMS[k], f, sw),
               "eo": lambda: upright(P, STEMS[k], f, sw, [(ARM[k] + i, STEMS[k][0])], ys), "ae": lambda: upright(P, STEMS[k], f, sw, [tuple(STEMS[k])], ys),
               "e": lambda: upright(P, STEMS[k], f, sw, [(ARM[k] + i, STEMS[k][0])], ys)}[k]()
    else:
        up = v in "ㅗㅛㅘㅙㅚ"; hang = v in "ㅜㅠㅝㅞㅟ"
        if k in ("o", "u", "eu"):
            y = BAR[k][f]; sw = cap(500 if not f else 96); i = sw / 2
            x0, x1 = LEFT, END[k]; mids = [460] if v in "ㅗㅜ" else [318, 602] if v in "ㅛㅠ" else []
        else:
            y = BAR[k][f]
            sw = cap((112 if k not in ("wae", "we") else 98) if not f else 82 if k not in ("wo", "we") else 66); i = sw / 2
            x0, x1 = LEFT - 4, END[k]; mids = [POST[k]] if k in POST else []
        y -= low; out = [S(x0 + i, y).L(x1 - i, y)]
        if up:
            t = TIP[k][f] - low; out += [S(m, y).L(m, t - i) for m in mids]
        if hang:
            t = (BOT if k == "u" else BOT + 25, 240, 282)[f]; out += [S(m, y).L(m, t + i) for m in mids]
        if k == "wa":
            out += upright(P, STEMS[k], f, sw, [(STEMS[k][0], RIGHT - 2 - i)], [SIDE[k][f]])
        elif k == "wae":
            out += upright(P, STEMS[k], f, sw, [tuple(STEMS[k])], [SIDE[k][f]])
        elif k in ("oe", "wi", "ui"):
            out += upright(P, STEMS[k], f, sw)
        elif k in ("wo", "we"):
            out += upright(P, STEMS[k], f, sw, [(ARM[k] + i, STEMS[k][0])], [SIDE[k][f] - low])
    for s in out:
        s.wf = min(1.0, sw / P.W)
    return out


KINDS = list(dict.fromkeys(KIND.values()))
UPRIGHT = ("a", "i", "eo", "ae", "e")


def weight_class(t): return 0 if not t else 2 if t in CROWDED else 1


UNDER = [(158, 752), (186, 800), (168, 776)]               # bottom letter, sideways: under a level vowel, an upright one, one with a bar to the right


def under(k): return 0 if k in ("o", "u", "eu") else 2 if k in ("a", "wa") else 1


def final_box(t, u):
    x0, x1 = UNDER[u]; return x0, BOT + 5, x1, (FTOP if u else FLOW)[weight_class(t)]


def part(name, fn): LETTERS[name] = (None, lambda P: (fn(P), {}))


for _k in KINDS:
    for _f in range(3):
        for _n, _j in enumerate(INIT):
            part(f"kI{_n}.{_k}{_f}", lambda P, j=_j, k=_k, f=_f: cons(P, j, initial_box(k, f, j), k in UPRIGHT))
for _n, _v in enumerate(VOWEL):
    for _f in range(3):
        part(f"kV{_n}.{_f}", lambda P, v=_v, f=_f: vowel(P, v, f))
        if KIND[_v] not in UPRIGHT:
            part(f"kV{_n}.{_f}h", lambda P, v=_v, f=_f: vowel(P, v, f, down("ㅎ", KIND[v], f)))
            if _f:
                part(f"kV{_n}.{_f}low", lambda P, v=_v, f=_f: vowel(P, v, f, down("ㅌ", KIND[v], f)))
for _n, _t in enumerate(FINAL[1:], 1):
    for _u in range(3):
        part(f"kF{_n}.{_u}", lambda P, t=_t, u=_u: cons(P, t, final_box(t, u)))


def pieces(cp):
    """The parts of a syllable."""
    s = cp - 0xAC00; i, v, t = s // 588, s % 588 // 28, s % 28; k = KIND[VOWEL[v]]; f = weight_class(FINAL[t])
    low = "" if k in UPRIGHT or not down(INIT[i], k, f) else "h" if INIT[i] in HIGH else "low"
    return [f"kI{i}.{k}{f}", f"kV{v}.{f}{low}"] + ([f"kF{t}.{under(k)}"] if t else [])


SYLLABLES = {cp: pieces(cp) for cp in range(0xAC00, 0xD7A4)}

# ---------------------------------------------------------------- letters on their own, old letters included
BASIC = dict(KIYEOK="ㄱ", NIEUN="ㄴ", TIKEUT="ㄷ", RIEUL="ㄹ", MIEUM="ㅁ", PIEUP="ㅂ", SIOS="ㅅ", IEUNG="ㅇ", CIEUC="ㅈ", CHIEUCH="ㅊ", KHIEUKH="ㅋ", THIEUTH="ㅌ",
             PHIEUPH="ㅍ", HIEUH="ㅎ", PANSIOS="ㅿ", YESIEUNG="ㆁ", YEORINHIEUH="ㆆ", KAPYEOUNMIEUM="ㅁ/ㅇ", KAPYEOUNPIEUP="ㅂ/ㅇ", KAPYEOUNSSANGPIEUP="ㅃ/ㅇ",
             KAPYEOUNPHIEUPH="ㅍ/ㅇ", KAPYEOUNRIEUL="ㄹ/ㅇ", CHITUEUMSIOS="<ㅅ", CEONGCHIEUMSIOS=">ㅅ", CHITUEUMCIEUC="<ㅈ", CEONGCHIEUMCIEUC=">ㅈ",
             CHITUEUMCHIEUCH="<ㅊ", CEONGCHIEUMCHIEUCH=">ㅊ")
VNAME = dict(zip("A AE YA YAE EO E YEO YE O WA WAE OE YO U WEO WE WI YU EU YI I".split(), VOWEL)); VNAME["ARAEA"] = "ㆍ"
MIDBOX = (140, 5, 780, 705)


def consonants(name):
    """Unicode's name of a consonant cluster as [letters], with / before a small ring below."""
    out = ""
    for p in name.split("-"):
        if p in BASIC:
            out += BASIC[p]
        elif p.startswith("SSANG") and p[5:] in BASIC:
            q = BASIC[p[5:]]; out += q + q
        elif p.startswith("CHITUEUMSSANG") or p.startswith("CEONGCHIEUMSSANG"):
            q = ("<" if p[1] == "H" else ">") + BASIC[p.split("SSANG")[1]]; out += q + q
        else:
            return None
    return out


def slanted(P, j, box, side):
    """Old ㅅ, ㅈ and ㅊ with one long leg: < on the left, > on the right."""
    st = consonant(P, j, box, False); a = st[-2] if side == "<" else st[-1]; dx = (box[2] - box[0]) * (-0.16 if side == "<" else 0.16)
    x, y = a.cur; a.L(x + dx, y - (box[3] - box[1]) * 0.07); return st


def cluster(P, text, box):
    if text.endswith("/ㅇ"):
        x0, y0, x1, y1 = box; m = y0 + (y1 - y0) * 0.36; w = x1 - x0
        return cluster(P, text[:-2], (x0, m + 40, x1, y1)) + consonant(P, "ㅇ", (x0 + w * 0.28, y0, x1 - w * 0.28, m), False)
    if "<" in text or ">" in text:
        n = len(text) // 2; x0, y0, x1, y1 = box; w = (x1 - x0) / n
        return [s for i in range(n) for s in slanted(P, text[2 * i + 1], (x0 + i * w + w * 0.08, y0, x0 + (i + 1) * w - w * 0.08, y1), text[2 * i])]
    if "/" in text:
        text = text.replace("/ㅇ", "ㅇ")
    return cons(P, text, box)


def shift(st, dx, dy=0):
    from script_parts import move
    return move(st, dx, dy) if dy else move(st, dx)


def centred(st):
    b = [s.p.computeTightBounds() for s in st if not isinstance(s, Dot)]; x = [v for r in b for v in (r.left(), r.right())]
    x += [s.x for s in st if isinstance(s, Dot)]
    return shift(st, ADVANCE / 2 - (min(x) + max(x)) / 2)


def alone(P, v):
    """A vowel, or an old pair of vowels, on its own."""
    if v == "ㆍ":
        return [Dot(ADVANCE / 2, 350, 34 + P.W * 0.42)]
    return centred(vowel(P, v, 0))


def old_vowel(P, names):
    """Old vowel groups: level vowels stand under one another on the left, upright ones side by side on the right."""
    vs = [VNAME[n] for n in names]; flat = [v for v in vs if KIND.get(v) in ("o", "u", "eu") or v == "ㆍ"]; tall = [v for v in vs if v not in flat]
    if len(vs) == 1:
        return alone(P, vs[0])
    if not tall:
        return level(P, flat, (110, 20, 810, 690))
    out = []; right = RIGHT; n = len(tall)
    for i, v in enumerate(reversed(tall)):
        st = squeeze(P, vowel(P, v, 0), 0.72 if n == 1 else 0.55); b = [s.p.computeTightBounds() for s in st]; hi = max(r.right() for r in b); lo = min(r.left() for r in b)
        out += shift(st, right - hi); right -= hi - lo + P.W * 0.5 + 70
    return out + (level(P, flat, (50, 20, max(right, 330), 690)) if flat else [])


def squeeze(P, st, kx):
    import skia
    m = skia.Matrix(); m.setScale(kx, 1)
    for s in st:
        s.p.transform(m); s.wf = min(s.wf, 78 / P.W)
    return st


def level(P, flat, box):
    x0, y0, x1, y1 = box; n = len(flat); h = (y1 - y0) / n; out = []
    for i, v in enumerate(flat):
        a = y1 - (i + 1) * h + h * 0.10; b = y1 - i * h - h * 0.10; m = (a + b) / 2; sw = min(full(P), h * 0.30); q = sw / 2; cx = (x0 + x1) / 2
        if v == "ㆍ":
            out.append(Dot(cx, m, 24 + sw * 0.5)); continue
        y = a + q if v in "ㅗㅛ" else b - q if v in "ㅜㅠ" else m
        st = [S(x0 + q, y).L(x1 - q, y)]; end = b - q if v in "ㅗㅛ" else a + q
        st += [S(x, y).L(x, end) for x in ([cx] if v in "ㅗㅜ" else [cx - (x1 - x0) * 0.18, cx + (x1 - x0) * 0.18] if v in "ㅛㅠ" else [])]
        for s in st:
            s.wf = min(1.0, sw / P.W)
        out += st
    return out


def syllable(P, text):
    """A syllable or letter as strokes, for the signs in rings and brackets."""
    if "가" <= text <= "힣":
        return [s for n in SYLLABLES[ord(text)] for s in LETTERS[n][1](P)[0]]
    return cons(P, text, MIDBOX) if text not in VOWEL else alone(P, text)


def shrunk(P, st, k, cx, cy):
    """Strokes scaled to k around the square's middle, then moved to (cx, cy). The stroke shrinks less than the letter."""
    from script_parts import scaled
    keep = [getattr(s, "wf", 1) for s in st]; out = scaled(st, k, cx - ADVANCE / 2 * k, cy - 350 * k)
    for s, f in zip(out, keep):
        if not isinstance(s, Dot):
            s.wf = min(f * min(1, k * (1.25 if P.W <= 90 else 1.1)), 1)
    return out


def signs(cp):
    name = ud.name(chr(cp)); text = ud.normalize("NFKD", chr(cp)); text = ud.normalize("NFC", text).strip("()")
    text = "".join(COMPAT.get(c, c) for c in text)

    def f(P):
        n = len(text); k = (0.56 if n == 1 else 0.40) if cp < 0x3260 else (0.55 if n == 1 else 0.36); st = []
        for i, c in enumerate(text):
            st += shrunk(P, syllable(P, c), k, 460 + (i - (n - 1) / 2) * 860 * k, 350)
        if cp < 0x3260:
            x = 292 if n == 1 else 372; a = [S(460 - x + 62, 770).C(460 - x - 38, 560, 460 - x - 38, 140, 460 - x + 62, -70), S(460 + x - 62, 770).C(460 + x + 38, 560, 460 + x + 38, 140, 460 + x - 62, -70)]
        else:
            a = [ring(460, 350, 408, 408, 2)]
        for s in a:
            s.wf = min(1.0, (46 + 0.18 * P.W) / P.W)
        return st + a
    return f


COMPAT = {}
COMPAT.update({chr(0x1100 + i): c for i, c in enumerate(INIT)}); COMPAT.update({chr(0x1161 + i): c for i, c in enumerate(VOWEL)})
COMPAT.update({chr(0x11A7 + i): c for i, c in enumerate(FINAL) if c})


def add(cp, fn): LETTERS[f"uni{cp:04X}"] = (cp, lambda P: (fn(P), {}))


ALIAS, EMPTY, ODD = {}, [], []


def lone():
    """Every letter that Unicode lists on its own. Codes that mean the same letter share one drawing."""
    seen = {}
    for a, b in ((0x3131, 0x318E), (0x1100, 0x11FF), (0xA960, 0xA97C), (0xD7B0, 0xD7C6), (0xD7CB, 0xD7FB)):
        for cp in range(a, b + 1):
            name = ud.name(chr(cp)).split(" ", 2)[2] if cp != 0x3164 else "FILLER"
            if "FILLER" in name:
                EMPTY.append(cp); continue
            name = name.replace("LETTER ", ""); names = name.split("-")
            text = consonants(name)
            if name in ("KAPYEOUNSSANGPIEUP",):
                text = "ㅃ/ㅇ"
            if text is None and all(n in VNAME for n in names):
                key = ("v", *names); fn = lambda P, n=names: old_vowel(P, n)
            elif text is None and name == "ARAEAE":
                key = ("v", "ARAEA", "I"); fn = lambda P: old_vowel(P, ["ARAEA", "I"])
            elif text is None and name == "SSANGARAEA":
                key = ("v", name); fn = lambda P: [Dot(460 + d, 350, 34 + P.W * 0.36) for d in (-125, 125)]
            elif text is None:
                ODD.append((hex(cp), name)); continue
            else:
                text = "".join(split(text)) if "<" not in text and ">" not in text and "/" not in text else text
                key = ("c", text); fn = lambda P, t=text: cluster(P, t, MIDBOX)
            if key in seen:
                ALIAS[cp] = seen[key]
            else:
                seen[key] = f"uni{cp:04X}"; add(cp, fn)
    return seen


SEEN = lone()
for _cp in (*range(0x3200, 0x321F), *range(0x3260, 0x327F)):
    add(_cp, signs(_cp))

# half-width letters, for old terminals: the same letters in half the width
HALF = [*range(0xFFA1, 0xFFBF), *range(0xFFC2, 0xFFC8), *range(0xFFCA, 0xFFD0), *range(0xFFD2, 0xFFD8), *range(0xFFDA, 0xFFDD)]; EMPTY.append(0xFFA0)


def half(c):
    if c in VOWEL:
        return lambda P: shift(squeeze(P, centred(vowel(P, c, 0)), 0.50), 0)
    return lambda P: cons(P, c, (45, 60, 415, 640))


for _cp in HALF:
    add(_cp, half(ud.normalize("NFKC", chr(_cp)) if ud.normalize("NFKC", chr(_cp)) in VOWEL + INIT + "".join(FINAL) else COMPAT.get(ud.normalize("NFKC", chr(_cp)), "ㄱ")))
# tone marks of old Korean stand to the left of the syllable typed before them
add(0x302E, lambda P: [Dot(-ADVANCE + 8, 350, 26 + P.W * 0.25)])
add(0x302F, lambda P: [Dot(-ADVANCE + 8, 350 + d, 26 + P.W * 0.25) for d in (-115, 115)])


def advance(n):
    u = LETTERS[n][0]; return 0 if u in (0x302E, 0x302F) else ADVANCE // 2 if u and u >= 0xFFA0 else ADVANCE


def finish(path, woff2):
    """Put the syllables together from their parts, after slimming. Nothing in them varies on its own, so they carry no variation data."""
    from fontTools.ttLib import TTFont
    from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent
    f = TTFont(path); glyf, hm, gv = f["glyf"], f["hmtx"], f["gvar"]; order = list(f.getGlyphOrder()); cmap = {}

    def put(name, parts, adv):
        g = Glyph(); g.numberOfContours = -1 if parts else 0; g.components = []
        for i, p in enumerate(parts):
            c = GlyphComponent(); c.glyphName = p; c.x = c.y = 0; c.flags = 0x0002 | (0x0400 if i == 0 else 0); g.components.append(c)
        if not parts:
            del g.components
        order.append(name); glyf.glyphs[name] = g; gv.variations[name] = []; hm.metrics[name] = (adv, 0)
    glyphs = {f"uni{cp:04X}": p for cp, p in SYLLABLES.items()}
    for n, p in glyphs.items():
        put(n, p, ADVANCE); cmap[int(n[3:], 16)] = n
    put("kEmpty", [], 0)
    for cp in EMPTY:
        cmap[cp] = "kEmpty"
    for cp, n in ALIAS.items():
        cmap[cp] = n
    f.setGlyphOrder(order); glyf.glyphOrder = order
    if hasattr(glyf, "_reverseGlyphOrder"):
        del glyf._reverseGlyphOrder
    for n in glyphs:
        glyf.glyphs[n].recalcBounds(glyf); hm.metrics[n] = (ADVANCE, glyf.glyphs[n].xMin)
    for t in f["cmap"].tables:
        t.cmap.update({k: v for k, v in cmap.items() if k < 0x10000})
    f["hhea"].numberOfHMetrics = len(order)
    if "HVAR" in f:
        del f["HVAR"]                                      # every width is the same in every weight
    f["maxp"].recalc(f); f["OS/2"].recalcAvgCharWidth(f); f["OS/2"].recalcUnicodeRanges(f)
    f.save(path); f["post"].formatType = 3.0; f.flavor = "woff2"; f.save(woff2)
    import os
    return os.path.getsize(woff2)


ACCEPTED = {"the feet or legs of ㅅ, ㅆ, ㅈ and ㅉ meet, and corners in bold": ["kI10.a0", "kI13.a0", "kI10.a1", "kI13.a1", "kI13.a2", "kI10.ae0", "kI13.ae0", "kI10.eo0", "kI13.eo0", "kI10.eo1",
            "kI13.eo1", "kI10.eo2", "kI13.eo2", "kI10.e0", "kI13.e0", "kI10.o1", "kI13.o1", "kI10.o2", "kI13.o2", "kI10.wa0", "kI13.wa0", "kI10.wa1", "kI13.wa1", "kI10.oe0", "kI13.oe0", "kI13.oe1",
            "kI10.u0", "kI13.u0", "kI10.u1", "kI13.u1", "kI10.u2", "kI13.u2", "kI10.wo0", "kI13.wo0", "kI13.wo1", "kI13.wo2", "kI13.wi0", "kI13.wi1", "kI10.eu0", "kI13.eu0", "kI10.eu1", "kI13.eu1",
            "kI10.eu2", "kI13.eu2", "kI10.ui0", "kI13.ui0", "kI10.ui1", "kI13.ui1", "kI10.ui2", "kI13.ui2", "kI10.i0", "kI13.i0", "kI10.i1", "kI13.i2", "kV10.1h", "kV10.1low", "kV10.2h", "kV10.2low",
            "kV14.1low", "kV15.1low", "kV15.2", "kV15.2low", "kF20.0", "kF20.1", "kF20.2", "uni3133", "uni3135", "uni313D", "uni3144", "uni3146", "uni3149", "uni3167", "uni3168", "uni316C", "uni316F",
            "uni3170", "uni3176", "uni317A", "uni317B", "uni317C", "uni317D", "uni317E", "uni317F", "uni3182", "uni3183", "uni1130", "uni1131", "uni1134", "uni1135", "uni1137", "uni1138", "uni1139",
            "uni113A", "uni113B", "uni1145", "uni1146", "uni1148", "uni114D", "uniA962", "uniA963", "uniA96D", "uniA975", "uniA978", "uniA97B", "uniD7E2", "uniD7EC", "uniD7ED", "uniD7EE", "uniD7F3",
            "uniD7F4", "uniD7F7", "uniD7FA", "uniFFB5", "uniFFB6", "uniFFB9"]}      # looked at zoomed in (qa_zoom.py)
