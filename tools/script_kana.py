"""Arbux Kana: original drawings for the Japanese letters (hiragana and katakana, small and old ones too) and the punctuation of Japanese and
Chinese. A labelled preview until it is reviewed.

Every letter fills a square of one em. The shapes are centre lines in tools/kana_shapes.py; this file adds the voicing marks, the small,
half-width and circled letters, and the words written in one square. What every character must look like: docs/scripts/kana.txt.
"""
from fontTools import unicodedata as ud
from kana_shapes import HIRAGANA, KATAKANA, KANA_MORE, MARKS as VOICE, SIGNS
from square import strokes, place, letter, inside, rotated, ADVANCE

SCRIPT = dict(tag="kana", lang="ja", name="Kana", rtl=False)
GALLERY = ("East Asia", "Japanese", "かな")
LETTERS, MARKS, COMPOSED, SIDES, WORDS = {}, {}, {}, {}, {}
KERNED = []
METRICS = (1000, -250)
VERTICAL = True
SMALL, HALF = (13, 24, 87, 98), (3, 0, 47, 100)
WIDTH = {}
BLEED = {"50,0 50,100", "0,94 26,94; 38,94 62,94; 74,94 100,94", "0,94 40,94; d.9 50,94; 60,94 100,94", "0,10 26,10; 38,10 62,10; 74,10 100,10", "0,10 40,10; d.9 50,10; 60,10 100,10"}                                   # lines that run on into the next square
SEAT = {"く": (-11, 25), "ふ": (-5, 3), "て": (-6, 32), "し": (-12, 12), "つ": (-2, 3), "へ": (-9, 8), "ヘ": (-9, 8), "ト": (-9, 8), "ゝ": (-6, 14), "ヽ": (-6, 14)}      # where a letter leaves room, its voicing mark comes closer
BASE = {**HIRAGANA, **KATAKANA, **KANA_MORE, **SIGNS}


def height(P): return P.cap
def anchors(*a): return {}
def advance(n): return WIDTH.get(n, ADVANCE)


def parts(c):
    """[(strokes as text, box)] of a character."""
    if c in BASE:
        return [(BASE[c], None)]
    name = ud.name(c, ""); d = ud.normalize("NFD", c)
    if len(d) == 2:
        x, y = SEAT.get(d[0], (0, 0))
        return [(BASE[d[0]], (0, 3, 95, 99) if y > 3 else (0, 6, 93, 99)), (VOICE["voiced" if d[1] == "\u3099" else "half"], (x, y, x + 100, y + 100))]
    if "SMALL" in name:
        full = {"ゕ": "か", "ゖ": "け", "ヵ": "カ", "ヶ": "ケ"}.get(c) or ud.lookup(name.replace("LETTER SMALL", "LETTER"))
        return [(t, tuple(SMALL[i % 2] + (SMALL[2 + i % 2] - SMALL[i % 2]) * v / 100 for i, v in enumerate(b or (0, 0, 100, 100)))) for t, b in parts(full)]
    raise KeyError(c)


def pen(P, ps, light=1.0):
    """The voicing marks keep a width of their own. Lines in BLEED run on into the next square."""
    if ps and ps[0][0] in BLEED:
        return strokes(ps[0][0], place(), 1.0, P.W)
    return [s for v in (False, True) for s in letter(P, [p for p in ps if (p[0] in VOICE.values()) == v], light * (0.74 if v else 1), 0.42 if v else 0.6)]


def add(cp, ps, width=None, name=None, light=1.0):
    n = name or f"uni{cp:04X}"; LETTERS[n] = (cp, lambda P: (pen(P, ps, light), {}))
    if width is not None:
        WIDTH[n] = width


KANA = [chr(u) for a, b in ((0x3041, 0x3097), (0x309B, 0x30A0), (0x30A1, 0x3100), (0x31F0, 0x3200), (0x1AFF0, 0x1AFFF), (0x1B000, 0x1B002), (0x1B11F, 0x1B129),
                            (0x1B132, 0x1B133), (0x1B150, 0x1B153), (0x1B155, 0x1B156), (0x1B164, 0x1B169)) for u in range(a, b) if ud.name(chr(u), None)]
BASE["゛"], BASE["゜"] = "10,8 20,24; 25,3 35,19", "o 16,16 11,11"
for _c in (*KANA, *SIGNS):
    if _c == "ヿ" or _c not in ("",):
        add(ord(_c), parts(_c))
# voicing marks typed after a letter: they stand on its upper right corner
for _u, _k in ((0x3099, "voiced"), (0x309A, "half")):
    add(_u, [(VOICE[_k], (-100, 0, 0, 100))], 0)
# tone marks of old Chinese books: a small open ring on a corner of the character before
for _u, (_x, _y) in {0x302A: (-91, 91), 0x302B: (-91, 10), 0x302C: (-9, 10), 0x302D: (-9, 91)}.items():
    add(_u, [(f"{_x - 8},{_y + 7} S {_x - 7},{_y - 8} {_x + 7},{_y - 8} {_x + 8},{_y + 7}", None)], 0, light=0.7)
add(0x3000, [])

# half-width katakana, for old terminals
for _u in range(0xFF61, 0xFFA0):
    _c = ud.normalize("NFKC", chr(_u)); _c = {"\u3099": "゛", "\u309a": "゜"}.get(_c, _c)
    if _c in "゛゜。、「」":
        add(_u, [(BASE[_c], {"「": (-50, 0, 50, 100)}.get(_c))], ADVANCE // 2)
    else:
        add(_u, [(t, inside(b, HALF)) for t, b in parts(_c)], ADVANCE // 2)

# katakana in a ring, and words written in one square
RING = "o 50,50 44,44"
for _u in [*range(0x32D0, 0x32FF), 0x1F201, 0x1F202, 0x1F213, 0x1F200]:
    _t = ud.normalize("NFKC", chr(_u))
    if len(_t) == 1 and _u < 0x1F000:
        add(_u, [(RING, None)] + [(t, inside(b, (24, 24, 76, 76))) for t, b in parts(_t)], light=0.85)
    else:
        n = len(_t); w = min(64, 82 / n); add(_u, [("8,8 92,8 92,92 8,92 z", None)] + [(t, inside(b, (50 + (i - n / 2) * w, 50 - w / 2 * (1.5 if n > 1 else 1), 50 + (i - n / 2 + 1) * w, 50 + w / 2 * (1.5 if n > 1 else 1)))) for i, c in enumerate(_t) for t, b in parts(c)], light=0.85)


def word(text):
    """Up to six letters in two rows, as printers set them."""
    t = ud.normalize("NFC", text); n = len(t); top = {3: 2, 4: 2, 5: 3, 6: 3}.get(n, n)
    rows = [t] if n < 3 else [t[:top], t[top:]]; w = 96 / max(len(r) for r in rows); h = 48 if len(rows) == 2 else 60; out = []
    for i, r in enumerate(rows):
        y = 2 + i * 48 if len(rows) == 2 else 20
        out += [(s, inside(b, (2 + k * w, y, 2 + (k + 1) * w, y + h))) for k, c in enumerate(r) for s, b in parts(c)]
    return out


for _u in range(0x3300, 0x3358):
    add(_u, word(ud.normalize("NFKC", chr(_u))), light=0.74)

# forms for vertical text: brackets and dashes turn, small letters and full stops move to the upper right
TURN = "「」『』【】〈〉《》〔〕〖〗〘〙〚〛ー〜゠〰"
VERT = {}
for _c in TURN:
    _t = SIGNS.get(_c) or BASE[_c]; VERT[_c] = [(rotated(_t), None)]
VERT["ー"] = [("50,9 50,91", None)]
VERT["〜"] = [("44,8 S 58,18 62,32 51,50 39,68 43,82 56,92", None)]
for _c in "、。":
    VERT[_c] = [(BASE[_c], (60, -62, 160, 38))]
for _c in [c for c in KANA if "SMALL" in ud.name(c)]:
    VERT[_c] = [(t, inside(b, (11, -11, 111, 89))) for t, b in parts(_c)]
for _c, _p in VERT.items():
    add(None, _p, name=f"uni{ord(_c):04X}.vert")
_line = lambda y: f"6,{y} 94,{y}"
FORMS = {0xFE10: [("20,9 q32,18 42,31", (45, -4, 145, 96))], 0xFE11: VERT["、"], 0xFE12: VERT["。"], 0xFE13: [("d1.3 50,36; d1.3 50,64", None)], 0xFE14: [("d1.3 50,36; 54,60 q56,70 44,80", None)],
         0xFE15: [("50,12 50,64; d1.2 50,86", None)], 0xFE16: [("28,30 S 32,14 50,11 70,16 72,32 60,48 50,64; d1.2 50,87", None)], 0xFE17: VERT["〖"], 0xFE18: VERT["〗"], 0xFE19: [("d 50,20; d 50,50; d 50,80", None)],
         0xFE30: [("d 50,30; d 50,70", None)], 0xFE31: [("50,0 50,100", None)], 0xFE32: [("50,20 50,80", None)], 0xFE33: [("14,0 14,100", None)], 0xFE34: [("14,2 S 22,16 14,27 6,38 14,50 22,62 14,73 6,86 14,98", None)],
         0xFE35: [("5,92 S 22,70 50,64 78,70 95,92", None)], 0xFE36: [("5,8 S 22,30 50,36 78,30 95,8", None)], 0xFE37: [("6,94 S 8,80 22,79 L 40,79 S 48,78 50,66 S 52,78 60,79 L 78,79 S 92,80 94,94", None)],
         0xFE38: [("6,6 S 8,20 22,21 L 40,21 S 48,22 50,34 S 52,22 60,21 L 78,21 S 92,20 94,6", None)], 0xFE45: [("f 42,30 52,34 62,46 68,60 66,69 58,73 49,70 44,60 41,46", None)], 0xFE46: [("40,26 S 56,34 68,54 68,68 58,75 47,68 42,50 L 40,26", None)],
         0xFE47: [("7,93 7,70 93,70 93,93", None)], 0xFE48: [("7,7 7,30 93,30 93,7", None)], 0xFE49: [("0,10 26,10; 38,10 62,10; 74,10 100,10", None)], 0xFE4A: [("0,10 40,10; d.9 50,10; 60,10 100,10", None)],
         0xFE4B: [("2,10 S 14,3 26,10 38,17 50,10 62,3 74,10 86,17 98,10", None)], 0xFE4C: [("2,8 S 14,3 26,8 38,13 50,8 62,3 74,8 86,13 98,8; 2,22 S 14,17 26,22 38,27 50,22 62,17 74,22 86,27 98,22", None)],
         0xFE4D: [("0,94 26,94; 38,94 62,94; 74,94 100,94", None)], 0xFE4E: [("0,94 40,94; d.9 50,94; 60,94 100,94", None)], 0xFE4F: [("2,94 S 14,87 26,94 38,101 50,94 62,87 74,94 86,101 98,94", None)]}
for _u, _c in zip(range(0xFE39, 0xFE45), "〔〕【】《》〈〉「」『』"):
    FORMS[_u] = VERT[_c]
for _u, _p in FORMS.items():
    add(_u, _p)
# Taiwan and Hong Kong set the comma and the full stop in the middle of the square, also in vertical text
MIDDLE = {"、": (29, -29, 129, 71), "。": (29, -31, 129, 69)}
for _c, _b in MIDDLE.items():
    add(None, [(BASE[_c], _b)], name=f"uni{ord(_c):04X}.t")
FEATURES = "languagesystem hani dflt;\nlanguagesystem hani ZHT;\nlanguagesystem hani ZHH;\nfeature locl {\n script hani;\n" + "".join(f" language {t};\n" + "".join(f"  sub uni{ord(c):04X} by uni{ord(c):04X}.t;\n" for c in MIDDLE) for t in ("ZHT", "ZHH")) + "} locl;\n" + "".join(f"feature {t} {{\n" + "".join(f" sub uni{ord(c):04X} by uni{ord(c):04X}.vert;\n" for c in VERT) + f"}} {t};\n" for t in ("vert", "vrt2"))

# ---------------------------------------------------------------- what each character must look like, and the settings for the checks
COUNT = dict(zip("あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわゐゑをん", map(int, "322233413231231421124322131414323233222212121131")))
KCOUNT = dict(zip("アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヰヱヲンー", map(int, "2233323232332223333222241221142322322322213243321")))
PLAIN = {"、": "a short stroke down to the right at the lower left", "。": "a small ring at the lower left", "・": "a dot in the middle", "ー": "a level bar in the middle", "「": "an upright with a bar to the right at its top", "」": "an upright with a bar to the left at its foot"}
for _n, (_u, _) in LETTERS.items():
    if _u is not None:
        _c = chr(_u); _k = COUNT.get(_c) or KCOUNT.get(_c); _w = ud.name(_c).lower()
        WORDS[_u] = PLAIN.get(_c, _w + (f", {_k} stroke{'s' if _k > 1 else ''}" if _k else ""))
_h, _k = list(HIRAGANA), list(KATAKANA)[:-1]
_voiced = [c for c in KANA if len(ud.normalize("NFD", c)) == 2 and c not in "ゞヾヷヸヹヺ"]
ABOUT = ("Hiragana are flowing letters, katakana are straight and angular. Every letter fills a square. Small letters stand at the lower left of the middle.\n"
         "Two short strokes at the upper right voice a sound, and a small ring turns h into p.")
QA = dict(
    strokes=True, code="Kana", ocr="jpn", small=[11, 11.5, 12, 12.5, 13], letters=_h + _k + _voiced, ref="ロ", joined=False, marks=[], rivals=lambda c: _h + _k + _voiced, room=(-260, 1010),
    trusted=["npm/noto-sans-cjk-jp", "../opentype/ipafont-gothic/ipag.ttf", "vlgothic/VL-Gothic-Regular.ttf", "../opentype/mplus/Mplus1-Regular.otf"],
    words="ありがとう おはよう こんにちは さようなら すみません たべもの のみもの ともだち せんせい がっこう でんしゃ じてんしゃ ひこうき くるま みち まち むら うみ やま かわ そら ほし つき ひかり かぜ あめ ゆき はな さくら もり むし とり さかな いぬ ねこ うさぎ ぞう へび かえる ちょう "
          "あさごはん ひるごはん ばんごはん りんご みかん ぶどう たまご やさい にく こめ みず おちゃ ぎゅうにゅう しお さとう しょうゆ あかい あおい しろい くろい きいろい おおきい ちいさい あたらしい ふるい ながい みじかい よむ かく きく はなす あるく はしる ねむる おきる わらう なく あそぶ べんきょう しごと やすみ ぬいもの ゑびす ゐど をとこ "
          "アイスクリーム アメリカ イギリス ウイスキー エレベーター オレンジ カメラ キロメートル クリスマス ケーキ コーヒー サッカー シャツ スポーツ セーター ソース タクシー チョコレート ツアー テレビ トマト ナイフ ニュース ヌードル ネクタイ ノート ハンバーガー ビール フランス ヘリコプター ホテル マンション ミルク ムード メニュー モーター ヤクルト ユーロ ヨーグルト ラジオ リボン ルール レストラン ロボット ワイン "
          "パソコン ピアノ プール ペン ポスト ガラス ギター グラス ゲーム ゴルフ ザリガニ ジュース ズボン ゼリー ゾンビ ダンス デパート ドア バナナ ブラジル ベッド ボタン ヴァイオリン ファックス ウェブ ヱビス ヰスキー ヲタク",
    pointed="すべてのにんげんは、うまれながらにしてじゆうであり、かつ、そんげんとけんりとについてびょうどうである。 「テスト」 『ホン』 ヽヾゝゞ ㋐㋾ ㌔㍍ ｱｲｳ")
UNSEEN_OK = True                                           # some rare signs are in no published font: they are listed at the top of the description
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𛄧ぼゑァアスズマルヱヹㇲㇽ𛅑𛅥〆〖〗〪〭〫〬ﾙﾚ㋐㋕㋧㋮㋸㋽🈀㌀㌁㌂㌃㌈㌋㌍㌏㌛㌦㌱㌸㍃㍄㍆㍐㍖︗︘", "where two strokes meet": "そぞゐゟタダチヂネ𛅐ｶﾁ㌐㍋"}      # looked at zoomed in (qa_zoom.py)
