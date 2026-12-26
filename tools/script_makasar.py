"""Arbux Makasar: original drawings for the old bird script of the Makassar people of Sulawesi, used until the 19th century. A preview until native readers approve it.

Hills, valleys and loops. For specialists. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/makasar.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="maka", lang="mak-Maka")
GALLERY = ('Islands of Asia', None, None)
FORMS, NOTES = table("""
11EE0 / G M .06 .40 C .20 .55 .31 .69 .46 .71 M .46 .71 C .57 .88 .69 .95 .80 .95 C .97 .95 1.06 .78 1.11 .66 C .98 .57 .89 .51 .80 .48 C .69 .55 .58 .68 .46 .71 M .88 .26 C .98 .23 1.11 .28 1.22 .40 / the letter ka: a rising wave that ends in a tall slanting ring, with a short bow under its right side
11EE1 / G M .06 .62 C .22 .78 .32 .94 .42 .94 C .51 .94 .60 .75 .71 .62 C .82 .75 .91 .94 1.00 .94 C 1.09 .94 1.20 .77 1.31 .62 M .31 .06 C .45 .22 .60 .40 .72 .40 C .85 .40 1.00 .23 1.12 .06 / the letter ga: two hills side by side over one hill
11EE2 / G M .06 .40 C .20 .57 .32 .77 .46 .77 C .60 .77 .69 .63 .80 .51 M .43 .38 C .54 .23 .63 .11 .75 .11 C .89 .11 1.03 .32 1.15 .49 / the letter nga: a hill at the left and a valley at the right, one over the other
11EE3 / G M .06 .09 C .22 .28 .35 .51 .49 .51 C .63 .51 .75 .29 .94 .06 L .89 1.06 L 1.11 1.06 / the letter pa: a hill whose right foot turns up in a tall stem with a bar to the right at its top
11EE4 / G M .06 .62 C .22 .78 .32 .94 .42 .94 C .51 .94 .60 .75 .71 .62 C .82 .75 .91 .94 1.00 .94 C 1.09 .94 1.20 .77 1.31 .62 M .31 .40 C .45 .22 .58 .06 .71 .06 C .83 .06 .98 .20 1.12 .35 / the letter ba: two hills side by side over a valley
11EE5 / G M .06 .63 C .22 .79 .32 .95 .42 .95 C .51 .95 .60 .77 .71 .62 C .82 .77 .91 .95 1.00 .95 C 1.09 .95 1.20 .79 1.31 .63 M .46 .09 C .56 .25 .62 .40 .71 .40 C .79 .40 .85 .25 .95 .09 Z / the letter ma: two hills side by side over a small triangle
11EE6 / G M .06 .09 C .31 .35 .55 .77 .74 .77 C .88 .77 .98 .58 1.09 .45 C 1.17 .32 1.23 .25 1.23 .17 C 1.23 .09 1.17 .06 1.11 .06 C 1.03 .06 .98 .12 .98 .22 C .98 .31 1.03 .38 1.09 .45 / the letter ta: a hill whose right foot ends in a small loop
11EE7 / G M .54 .43 C .46 .60 .38 .82 .25 .82 C .12 .82 .05 .72 .08 .60 C .12 .42 .20 .26 .26 .12 C .28 .08 .29 .06 .35 .06 L .88 .06 C .97 .06 1.00 .11 .97 .20 C .91 .43 .77 .74 .77 .89 C .77 1.00 .85 1.06 .94 1.06 C 1.12 1.06 1.22 .75 1.32 .54 / the letter da: a bowl with a flat foot, whose left side curls in and whose right side goes over in an arch
11EE8 / G M .06 .09 C .31 .35 .55 .77 .74 .77 C .91 .77 1.08 .43 1.37 .06 / the letter na: one large hill
11EE9 / G M .32 .45 C .40 .35 .45 .26 .45 .18 C .45 .11 .37 .06 .26 .06 C .14 .06 .06 .12 .06 .23 C .06 .35 .31 .46 .37 .55 C .45 .66 .52 .77 .63 .77 C .75 .77 .82 .62 .91 .49 C 1.00 .38 1.09 .26 1.09 .17 C 1.09 .09 1.03 .06 .95 .06 C .88 .06 .83 .11 .83 .20 C .83 .31 .86 .42 .91 .49 / the letter ca: a hill with a small loop at each foot
11EEA / G M .06 .62 C .20 .77 .31 .94 .42 .94 C .55 .94 .65 .75 .74 .60 C .83 .45 .89 .32 .89 .22 C .89 .11 .83 .06 .75 .06 C .66 .06 .60 .12 .60 .23 C .60 .35 .66 .48 .74 .60 C .83 .75 .89 .94 1.00 .94 C 1.11 .94 1.20 .77 1.32 .62 / the letter ja: two hills joined by a loop that hangs below
11EEB / G M .06 .62 C .20 .77 .31 .94 .42 .94 C .55 .94 .65 .75 .74 .60 C .83 .45 .88 .32 .88 .22 C .88 .11 .82 .06 .74 .06 C .66 .06 .60 .12 .60 .23 C .60 .35 .66 .48 .74 .60 C .83 .75 .89 .94 .98 .94 C 1.11 .94 1.20 .75 1.29 .60 C 1.38 .45 1.43 .32 1.43 .22 C 1.43 .11 1.37 .06 1.29 .06 C 1.22 .06 1.15 .12 1.15 .23 C 1.15 .35 1.22 .48 1.29 .60 C 1.38 .75 1.45 .94 1.54 .94 C 1.65 .94 1.74 .77 1.86 .62 / the letter nya: three hills joined by two loops that hang below
11EEC / G M .06 .40 C .20 .55 .31 .69 .46 .71 M .46 .71 C .54 .86 .62 .98 .71 .98 C .80 .98 .85 .89 .91 .80 C .97 .89 1.03 .97 1.09 .97 C 1.20 .97 1.26 .77 1.31 .65 C 1.15 .57 1.03 .52 .91 .48 C .77 .55 .63 .68 .46 .71 M .95 .25 C 1.09 .22 1.23 .26 1.34 .40 / the letter ya: a rising wave that ends in a ring with two hills on top, with a short bow under its right side
11EED / G M .11 .09 L .06 .78 C .22 .65 .43 .63 .65 .74 M .29 .19 C .40 .14 .55 .15 .71 .25 / the letter ra: a stem with a bow to the right at its top and a second bow at its foot
11EEE / G M .06 .06 L .49 .06 C .58 .06 .62 .11 .58 .20 C .52 .43 .35 .74 .35 .89 C .35 1.00 .43 1.06 .54 1.06 C .72 1.06 .82 .75 .92 .54 / the letter la: a flat foot whose right side rises and goes over in an arch
11EEF / G M .05 .54 C .15 .75 .25 1.06 .42 1.06 C .52 1.06 .58 1.00 .58 .89 C .58 .74 .45 .43 .42 .20 C .40 .11 .43 .06 .51 .06 L 1.03 .06 C 1.12 .06 1.15 .11 1.12 .20 C 1.06 .43 .94 .74 .94 .89 C .94 1.00 1.02 1.06 1.11 1.06 C 1.29 1.06 1.38 .75 1.49 .54 / the letter wa: a bowl with a flat foot, both sides of which go over outwards in arches
11EF0 / G M .11 .06 C .08 .20 .06 .29 .06 .37 C .06 .51 .15 .57 .26 .55 L .37 .48 M .26 .55 C .22 .63 .18 .75 .18 .83 C .18 .95 .25 1.03 .35 1.03 C .52 1.03 .60 .78 .69 .58 / the letter sa: two arches, one over the other
11EF1 / G M .06 .06 L .31 .06 C .40 .06 .42 .12 .38 .20 C .34 .31 .26 .37 .26 .43 C .26 .52 .34 .57 .45 .55 L .57 .48 M .45 .55 C .38 .65 .32 .75 .32 .83 C .32 .95 .38 1.03 .49 1.03 C .66 1.03 .74 .78 .83 .58 / the letter a: two arches, one over the other, on a flat foot
11EF2 / G M .11 .09 L .06 .78 C .22 .65 .43 .63 .65 .74 / the angka, which repeats a consonant: a stem with a bow to the right at its top
11EF5 / G M .08 .06 L .08 .75 L .28 .75 / the vowel e, before the letter: a stem with a short bar to the right at its top
11EF6 / G M .28 .06 L .28 .75 L .06 .75 / the vowel o, after the letter: a stem with a short bar to the left at its top
11EF7 / G D .10 .89 1.5-6 D .10 .50 1.5-6 D .10 .11 1.5-6 / the mark at the end of a part of a sentence: three dots, one above the other
11EF8 / G D .10 .85 1.5-6 D .10 .48 1.5-6 D .10 .11 1.5-6 D .42 .66 1.5-6 D .42 .29 1.5-6 D .73 .48 1.5-6 / the mark at the end of a text: six dots in a triangle that points to the right
""")
MARKS_ = {
    0x11EF3: ("top", "D 0 .12 1.6", "the vowel i: a dot above"),
    0x11EF4: ("bot", "D 0 -.12 1.6", "the vowel u: a dot below"),
}
ABOUT = "Makasar letters are hills, valleys and loops, about as tall as capitals. The vowels i and u are a dot above and a dot below; e stands before its letter and o after it."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
METRICS = (1210, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x11EE0, 0x11EF2)]; _words += " " + " ".join(l + m for l in _c for m in _m)
QA = dict(
    code="Maka", ocr=None, letters=[c for c in _l if c not in "𑻵𑻶"], words=_words, ref="𑻡", marks=_m, joined=False,
    trusted=["npm/noto-serif-makasar"], pointed=_words, room=(-560, 1530))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑻥"}      # looked at zoomed in (qa_zoom.py)
