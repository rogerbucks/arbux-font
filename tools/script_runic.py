"""Arbux Runic: original drawings for the runes of the Germanic languages: Old Norse, Old English, Gothic and others. A preview until specialists approve it.

Straight strokes, as they are cut into wood and stone. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/runic.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="runr", lang="non-Runr")
GALLERY = ("Europe and the Caucasus", "Old Norse, Old English and other Germanic languages", "ᚠᚢᚦᚨᚱᚲ")
FORMS, NOTES = table("""
16A0 / G M .06 .00 L .06 1.00 M .06 .67 C .28 .67 .42 .79 .42 1.00 M .06 .41 C .48 .41 .73 .64 .73 1.00 / a stem with two arms at the right that curve upwards
16A1 / G M .06 .00 L .06 1.00 M .06 .65 C .28 .65 .46 .78 .46 1.00 M .06 .41 C .49 .41 .76 .64 .76 1.00 D .25 .92 1.25-9 / a stem with two arms at the right that curve upwards, and a dot inside
16A2 / G M .06 .00 L .06 .94 L .15 .94 C .48 .94 .63 .75 .63 .48 L .63 .00 / like Latin n: a stem and an arch
16A3 / G M .06 .00 L .06 .94 L .14 .94 L .66+.6 .00 M .31+.3 .00 L .31+.3 .28-.8 / a stem and a slanting leg, with a short stroke between their feet
16A4 / G M .06 .00 L .06 .94 L .15 .94 C .48 .94 .63 .75 .63 .48 L .63 .00 D .35 .45 / like Latin n with a dot inside
16A5 / G M .06 .00 L .06 .94 L .15 .94 C .48 .94 .63 .75 .63 .48 L .63 .00 M .06 .55 C .26 .55 .35 .44 .35 .25 L .35 .00 / like Latin n with a smaller arch inside
16A6 / G M .06 .00 L .06 1.00 M .06 .82 C .35 .81 .48 .70 .48 .50 C .48 .30 .35 .20 .06 .18 / a stem with a bowl at its middle
16A7 / G M .06 .00 L .06 1.00 M .06 .82 C .35 .81 .48 .70 .48 .50 C .48 .30 .35 .20 .06 .18 D .26 .50 / a stem with a bowl at its middle and a dot inside
16A8 / G M .06 .00 L .06 1.00 M .06 .94 L .34 .82 M .06 .72 L .34 .59 / a stem with two short arms that slope down to the right from its top
16A9 / G M .06 .00 L .06 1.00 M .06 .98 L .40 .79 L .63 .94 M .06 .75 L .40 .56 L .63 .71 / a stem with two arms at the right that go down and turn up
16AA / G M .06 .00 L .06 1.00 M .06 .98 L .40 .79 L .63 .94 M .06 .75 L .40 .55 / a stem with two arms that slope down to the right, the upper one turning up
16AB / G M .06 .00 L .06 1.00 M .06 .97 L .56 .70 M .06 .74 L .56 .47 / a stem with two long arms that slope down to the right from its top
16AC / G M .30 .00 L .30 1.00 M .02 .79 L .57 .48 M .02 .57 L .57 .26 / a stem crossed by two bars that slope down to the right
16AD / G M .06 .00 L .06 1.00 M .06 .62 L .34 .48 M .06 .39 L .34 .25 / a stem with two short arms that slope down to the right from its middle
16AE / G M .31 .00 L .31 1.00 M .02 .50 L .31 .65 M .02 .27 L .31 .42 / a stem with two short arms at the left that slope down
16AF / G M .31 .00 L .31 1.00 M .02 .49 L .59 .79 M .02 .26 L .59 .56 / a stem crossed by two bars that rise to the right
16B0 / G M .31 .00 L .31 1.00 M .02 .49 L .59 .79 M .02 .26 L .31 .42 / a stem crossed by a bar that rises to the right, with a short arm at the left under it
16B1 / G M .06 .00 L .06 .97 L .39 .78 L .39 .70 L .27 .49 L .46 .00 / like Latin R made of straight strokes
16B2 / G M .22 .75 L .04 .52 L .22 .29 / a small angle that points left
16B3 / G M .06 .00 L .06 1.00 M .06 .48 L .42 .00 / a stem with a leg that slopes down to the right from its middle
16B4 / G M .06 .00 L .06 1.00 M .06 .45 C .40 .45 .58 .67 .58 1.00 / a stem with one arm at the right that curves upwards
16B5 / G M .06 .00 L .06 1.00 M .06 .45 C .40 .45 .58 .67 .58 1.00 D .30 .83 1.25-6 / a stem with one arm at the right that curves upwards, and a dot inside
16B6 / G M .14 .00 L .14 1.00 M .14 .45 C .47 .45 .65 .67 .65 1.00 D .14 .45 2.3-7 / a stem with a big dot on it and one arm at the right that curves upwards
16B7 / G M .08 1.00 L .75 .00 M .72 1.00 L .05 .00 / like Latin X
16B8 / G M .08 1.00 L .73 .00 M .72 1.00 L .06 .00 M .19 .82 L .05 .50 L .20 .20 M .60 .82 L .74 .50 L .59 .20 / like Latin X with a pointed side at the left and at the right
16B9 / G M .06 .00 L .06 1.00 M .06 .97 L .37 .68 L .06 .38 / a stem with a pointed bowl at its top
16BA / G M .06 .00 L .06 1.00 M .69 .00 L .69 1.00 M .06 .67 L .69 .33 / like Latin H whose bar slopes down to the right
16BB / G M .06 .00 L .06 1.00 M .69 .00 L .69 1.00 M .06 .81 L .69 .47 M .06 .53 L .69 .19 / like Latin H with two bars that slope down to the right
16BC / G M .30 1.00 L .30 .00 M .02 .68 L .58 .32 M .58 .68 L .02 .32 / a stem crossed by a small letter X at its middle
16BD / G M .13 1.00 L .13 .00 D .13 .52 2.3-7 / a stem with a big dot at its middle
16BE / G M .30 1.00 L .30 .00 M .02 .67 L .58 .35 / a stem crossed by a bar that slopes down to the right
16BF / G M .06 1.00 L .06 .00 M .06 .50 L .34 .35 / a stem with a short arm that slopes down to the right from its middle
16C0 / G M .30 1.00 L .30 .00 M .02 .67 L .58 .35 D .30 .52 2.3-7 / a stem with a big dot, crossed by a bar that slopes down to the right
16C1 / G M .06 1.00 L .06 .00 / a plain stem
16C2 / G M .13 1.00 L .13 .00 D .13 .52 2.3-7 / a stem with a big dot at its middle
16C3 / G W .5 M .22 .95 L .04 .78 L .17 .58 M .31+.6 .77 L .46+.6 .58 L .29+.6 .38 / two small angles that lie into each other
16C4 / G M .27 1.00 L .27 .00 M .27 .76 L .54 .52 L .27 .27 L .00 .52 L .27 .76 / a stem through a diamond
16C5 / G M .31 1.00 L .31 .00 M .02 .37 L .59 .67 / a stem crossed by a bar that rises to the right
16C6 / G M .31 1.00 L .31 .00 M .02 .37 L .31 .52 / a stem with a short arm at the left that slopes down
16C7 / G M .58 .82 L .30 .98 L .30 .02 L .02 .18 / a stem with a short arm down to the right at its top and one up to the left at its foot
16C8 / G M .45 .95 L .30 .79 L .06 .98 L .06 .02 L .30 .21 L .45 .05 / a stem whose top and foot open to the right like small letters V
16C9 / G M .42 1.00 L .42 .00 M .05 1.00 L .42 .51 L .79 1.00 / a stem with two arms that rise from its middle
16CA / G M .37 1.00 L .05 .74 L .37 .49 L .05 .25 L .35 .00 / a tall zigzag of four strokes
16CB / G M .06 1.00 L .06 .37 L .58 .73 L .58 .00 / like a flash of lightning: two stems joined by a rising stroke
16CC / G M .06 1.00 L .06 .65 / a short stem at the top
16CD / G M .13 1.00 L .13 .54 D .13 .52 2.3-7 / a short stem at the top with a big dot at its foot
16CE / G M .30 1.00 L .30 .44 M .02 .57 L .30 .42 L .58 .57 / a short arrow at the top that points down
16CF / G M .30 .00 L .30 .96 M .02 .82 L .30 .97 L .58 .82 / an arrow that points up
16D0 / G M .31 .00 L .31 .96 L .02 .82 / a stem with a short arm down to the left at its top
16D1 / G M .31 .00 L .31 .96 L .02 .82 D .31 .52 2.3-7 / a stem with a short arm down to the left at its top, and a big dot at its middle
16D2 / G M .06 .00 L .06 1.00 M .06 .98 L .48 .74 L .09 .50 L .48 .26 L .06 .02 / like Latin B with pointed bowls
16D3 / G M .06 .00 L .06 1.00 M .06 .66 L .35 .81 M .06 .43 L .35 .58 / a stem with two short arms at the right that rise
16D4 / G M .06 .94 L .22 .94 C .40 .94 .48 .85 .48 .74 C .48 .62 .38 .53 .20 .53 L .06 .53 M .20 .53 C .40 .53 .49 .42 .49 .29 C .49 .15 .38 .06 .20 .06 L .06 .06 M .06 .00 L .06 1.00 D .27 .74 .8 D .27 .29 .8 / like Latin B with a dot in each bowl
16D5 / G M .06 .00 L .06 1.00 M .49 1.00 L .10 .50 L .51 .00 / like Latin K whose angle stands apart from its stem
16D6 / G M .06 .00 L .06 .97 L .38 .75 L .69 .97 L .69 .00 / like Latin M with a flat middle
16D7 / G M .06 .00 L .06 1.00 M .72 .00 L .72 1.00 M .06 .97 L .72 .39 M .72 .97 L .06 .39 / two stems with a cross between their upper halves
16D8 / G M .45 1.00 L .45 .00 M .07 1.00 C .10 .78 .25 .68 .45 .68 C .65 .68 .79 .78 .82 1.00 / a stem with two arms that curve upwards
16D9 / G M .13 .83 L .13 .00 D .13 .86 2.3-7 / a stem with a big dot at its top
16DA / G M .06 .00 L .06 .98 L .35 .82 / a stem with a short arm down to the right at its top
16DB / G M .13 .00 L .13 .98 L .42 .82 D .13 .52 2.3-7 / a stem with a short arm down to the right at its top, and a big dot at its middle
16DC / G M .18 .71 L .30 .71 L .42 .58 L .42 .47 L .30 .35 L .18 .35 L .05 .47 L .05 .58 L .18 .71 / a small diamond with cut corners
16DD / G M .02 1.00 L .65 .52 L .02 .00 M .70 1.00 L .08 .52 L .70 .00 / a diamond whose sides cross and run on like two letters X
16DE / G M .06 .00 L .06 .96 L .69 .04 L .69 .96 L .06 .04 / two stems with a big cross between them, like a butterfly
16DF / G M .02 .00 L .65 .65 L .35 .98 L .06 .65 L .68 .00 / a diamond on two crossed legs
16E0 / G M .43 .00 L .43 .97 M .02 .98 L .20 .81 L .43 .98 L .66 .81 L .84 .98 / a stem with two arms that go down and turn up
16E1 / G M .30 1.00 L .30 .00 M .02 .68 L .58 .32 M .58 .68 L .02 .32 / a stem crossed by a small letter X at its middle
16E2 / G M .02 .09 L .19 .22 L .43 .02 L .43 .98 L .67 .79 L .83 .93 / a stem whose top opens to the right and foot to the left, like small hooks
16E3 / G M .42 1.00 L .42 .00 M .05 .00 L .42 .49 L .79 .00 / a stem with two legs that slope down from its middle
16E4 / G M .42 1.00 L .42 .00 M .09 1.00 L .75 .00 M .75 1.00 L .10 .00 M .19 .82 L .05 .50 L .19 .18 M .65 .82 L .79 .50 L .65 .18 / like Latin X with a stem through its middle and a pointed side at the left and at the right
16E5 / G M .06 .00 L .06 1.00 M .69 .00 L .69 1.00 M .06 .97 L .69 .55 M .69 .97 L .06 .55 M .06 .45 L .69 .03 M .69 .45 L .06 .03 / two stems with two crosses between them
16E6 / G M .45 1.00 L .45 .00 M .07 .00 C .10 .22 .25 .32 .45 .32 C .65 .32 .79 .22 .82 .00 / a stem with two legs that curve downwards
16E7 / G M .06 .00 L .06 .38 / a short stem at the foot
16E8 / G M .31 .97 L .31 .03 M .02 .83 L .31 .98 L .59 .83 M .02 .17 L .31 .02 L .59 .17 / a stem with an arrow at both ends
16E9 / G M .37 .00 L .37 1.00 M .37 .97 L .06 .68 L .37 .38 / a stem with a pointed bowl at the left of its top
16EA / G M .26 1.00 L .26 .37 L .78 .72 L .78 .00 M .00 .84 L .52 .84 M .52 .17 L 1.04 .17 / a flash of lightning whose two stems each have a crossbar
16EB / G D .12 .52 1.8 / a dot at half height that parts words
16EC / G D .09 .68 1.3 D .09 .34 1.3 / two dots, one above the other, that part words
16ED / G M .25 .76 L .25 .28 M .01 .52 L .48 .52 / a small cross that parts words
16EE / G M .31 .00 L .31 .98 L .59 .82 M .02 .37 L .31 .52 / a stem with a short arm down to the right at its top and one down to the left at its middle, the number seventeen
16EF / G M .45 1.00 L .45 .00 M .07 1.00 C .10 .78 .25 .68 .45 .68 C .65 .68 .79 .78 .82 1.00 M .07 .00 C .10 .22 .25 .32 .45 .32 C .65 .32 .79 .22 .82 .00 / a stem with two arms that curve up and two legs that curve down, the number eighteen
16F0 / G O .35 .50 .29 .25 M .35 1.00 L .35 .00 / a stem through a ring, the number nineteen
16F1 / G M .06 1.00 L .06 .00 M .06 .43 L .28 .53 L .51 .00 / like Latin h with a pointed arch
16F2 / G M .06 .00 L .06 .66 L .44 .37 L .44 1.00 / two stems joined by a stroke that slopes down to the right
16F3 / G M .27 .98 L .27 .00 M .27 .98 L .50+1 .77 L .27 .53-.5 L .04-1 .77 L .27 .98 / a stem with a diamond at its top
16F4 / G M .15 1.00 L .15 .29 M .52 .71 L .52 .00 M .02 .38 L .66 .63 / two short stems, the left one higher, crossed by a bar that rises to the right
16F5 / G M .26 .99 L .05 .83 L .22 .67 L .05 .50 L .22 .33 L .05 .17 L .26 .01 / a tall zigzag of six short strokes
16F6 / G M .07 1.00 L .50 .00 M .05 .32 L .52 .67 / a leaning stem crossed by a bar that rises to the right
16F7 / G M .06 1.00 L .06 .00 M .06 .65 C .32 .64 .44 .45 .44 .18 L .44 .00 / like Latin h
16F8 / G M .38 1.00 L .38 .45 M .05 .00 L .38 .47 L .70 .00 / a short stem on two legs
""")
ABOUT = "Runes are stems with slanting arms, as tall as capitals. A big dot on a stem changes the sound. The last ones are punctuation, numbers from old calendars, letters that Tolkien used and signs of the Franks Casket."
alphabet(globals(), FORMS, words=NOTES, bold=0.78, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Runr", ocr=None, letters=[c for c in _l if c not in "ᛂᛡ"], words=_words, ref="ᚠ",
    trusted=["npm/noto-sans-runic"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᚫᚱᛇᛈᛋᛐᛑᛖᛚᛛᛢᛪᛮᛲ", "where two strokes meet": "ᚩᚪᚸᚹᛒᛗᛞᛥᛩ"}      # looked at zoomed in (qa_zoom.py)
