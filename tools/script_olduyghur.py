"""Arbux Old Uyghur: original drawings for Old Uyghur and other old Turkic languages. A preview until specialists approve it.

Teeth, hooks and rings on one line. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/olduyghur.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="ougr", lang="oui-Ougr", name="Old Uyghur", rtl=True)
GALLERY = ("Central Asia", "Old Uyghur and other old Turkic languages", None)
FORMS, NOTES = table("""
10F70 / G (n M .30 .79 C .23 .21 .28 .06 .53 .06 L 2.59 .06 ) M 2.69 1.20 C 2.59 .79 2.58 .43 2.59 .06 L 3.05 .06 J 2.50 .06 3.00 .06 / a tooth at the right end of a long bar; joined at the left, a tooth on the line
10F71 / G M 1.55 .87 C 2.12 1.49 2.75 .90 2.70 .06 (n L .53 .06 C .28 .06 .23 .21 .30 .79 ) (l L 1.32 .06 ) J 1.32 .06 2.70 .06 / a wide hook over a long bar
10F72 / G (n M .21 .76 L .57 1.29 C .65 .87 .68 .43 .50 .06 L .05 -1.26 M .50 .06 ) (l M .25 .06 C .45 .06 .54 .41 .55 1.31 C .59 .35 .70 .06 .88 .06 ) L .90 .06 C 1.27 .06 1.30 .61 1.15 1.31 J .30 .06 .97 .06 / two teeth over a long tail that falls to the left; joined on both sides, two teeth on the line
10F73 / G M .90 .06 C .90 .68 1.00 1.12 1.40 1.12 C 1.73 1.12 1.82 .78 1.82 .32 L 1.82 .06 (n L .50 .06 C .30 .06 .17 .06 .04 .00 ) (l L .72 .06 ) J .72 .06 1.82 .06 / an arch on a bar
10F74 / G N M .86 1.49 L .71 1.23 L .71 .06 L .40 .06 C .23 .06 .15 .06 .01 .00 J .71 .06 .71 .06 / a stem that turns to a short bar at the left, with a tick at its top
10F75 / G N M .28 .68 C .20 .21 .28 .06 .53 .06 L 2.50 .06 C 2.95 .06 2.95 .68 2.83 1.38 M 2.48 1.60 C 2.19 1.01 2.12 .50 2.17 .06 J 2.55 .06 2.55 .06 / two teeth at the right end of a long bar
10F76 / G M .65 .78 C .85 1.16 1.06 1.38 1.25 1.38 C 1.62 1.38 1.77 .78 1.80 .06 (n L .45 .06 C .23 .06 .15 .06 .01 .00 ) (l L .55 .06 ) J .55 .06 1.80 .06 / a hook over a bar
10F77 / G (n M .28 .68 C .20 .21 .28 .06 .53 .06 L 2.50 .06 C 2.90 .06 2.88 .68 2.79 1.46 M 2.02 1.27 C 2.30 .90 2.48 .50 2.52 .06 ) (l M .82 .06 C .70 -.39 .75 -.56 1.05 -.56 C 1.75 -.56 2.77 -.14 2.90 .50 L 2.83 1.49 M 1.77 1.22 C 1.95 .68 2.15 .41 2.40 .13 ) J .82 .06 2.69 .06 / a hook and a tooth on a long bar; joined at the left, the bar sinks below the line
10F78 / G M 1.90 1.84 C 1.77 2.33 1.95 2.88 2.42 3.42 C 2.33 2.15 2.45 .96 2.95 .06 (n L .53 .06 C .28 .06 .23 .21 .30 .79 ) (l L 1.62 .06 ) J 1.62 .06 2.95 .06 / a very tall stroke with a hook to the left at its top, on a long bar
10F79 / G M .93 .06 L 2.75 .06 M 1.88 1.30 C 2.00 .68 2.05 .24 2.08 .06 C 2.15 -.21 2.30 -.39 2.50 -.47 C 2.45 -.67 2.33 -.67 2.20 -.67 L .38 -.67 C .23 -.67 .15 -.74 .04 -.88 J 1.02 .06 2.62 .06 / a tooth on a bar, with a second bar below the line
10F7A / G M 2.83 1.20 C 3.02 .72 3.12 .06 2.70 .06 (n L .53 .06 C .28 .06 .23 .21 .30 .79 ) (l L 2.45 .06 ) J 2.45 .06 2.70 .06 / a small leaning tooth that turns to a long bar; joined at the left, the tooth alone
10F7B / G (n M .04 -.58 C .62 -.14 .97 .46 1.20 1.16 ) (l M .80 .06 C 1.07 .06 1.18 .59 1.20 1.16 ) C 1.52 .78 1.55 -.08 1.12 -.64 L 1.95 -.01 C 2.20 .32 2.08 .78 1.93 1.30 J .82 .06 2.02 .06 / two peaks whose feet meet below the line, with a long tail to the left
10F7C / G (n M .05 2.63 C .12 1.05 .62 .06 1.38 .06 L 2.45 .06 C 2.77 .50 2.45 1.49 2.12 1.49 C 1.75 1.49 1.77 .68 1.88 .06 ) (l M .56 .06 C .45 -.39 .50 -.59 .88 -.59 C 1.75 -.54 2.50 -.01 2.65 .41 C 2.62 1.05 2.40 1.51 2.06 1.51 C 1.60 1.51 1.50 .90 1.73 .41 L 2.00 -.19 ) J .56 .06 2.50 .06 / a ring on a line that swings up at the left; joined at the left, the line sinks below the ring
10F7D / G (n M .28 .83 C .20 .21 .28 .06 .53 .06 ) (l M 2.08 .06 ) L 3.10 .06 M 2.23 .06 L 2.35 .83 C 2.40 1.12 2.45 1.12 2.58 1.12 C 2.81 1.12 3.00 1.18 3.15 1.40 J 2.08 .06 3.00 .06 / two bars at the right, one over the other, joined by a short stem on a long bar
10F7E / G (n M .97 1.27 C 1.25 .96 1.45 .50 1.48 .06 M .01 .00 C .15 .06 .23 .06 .45 .06 L 1.60 .06 C 1.95 .06 1.90 .68 1.79 1.38 ) (l M .78 .06 C 1.02 .06 1.10 .50 1.10 1.27 C 1.15 .39 1.25 .06 1.43 .06 C 1.75 .06 1.77 .50 1.71 1.31 ) J .81 .06 1.48 .06 / two teeth on a bar
10F7F / G (n M .04 -.58 C .62 -.14 1.00 .50 1.27 1.16 ) (l M .80 .06 C 1.07 .06 1.20 .50 1.25 1.20 ) L 1.50 -.56 C 2.06 -.01 2.27 .41 1.93 1.30 J .82 .06 2.05 .06 / like Latin N that sinks below the line, with a long tail to the left
10F80 / G (n M .28 .87 C .20 .21 .28 .06 .53 .06 ) (l M 2.00 .06 ) L 3.48 .06 C 3.52 1.05 3.40 1.42 3.23 1.42 C 2.95 1.42 2.65 .90 2.42 .46 M 2.77 1.67 C 2.40 1.05 2.33 .59 2.40 .06 J 2.00 .06 3.48 .06 / a tooth and an arch at the right end of a long bar; joined at the left, like Latin b
10F81 / G (n M .50 1.75 C .00 .87 .15 .06 .60 .06 C .95 .06 .95 .50 1.20 1.42 ) (l M .20 .06 C .50 .06 .65 .50 .65 1.31 C .72 .50 .90 .06 1.23 .06 ) M .55 .06 L .35 -.96 L 1.12 -.96 J .23 .06 .85 .06 / a cup with a tail below the line that turns to the right; joined at the left, a tooth with that tail
10F86 / G M .07 .01 L .82 1.46 / a slanting stroke
10F87 / G M .07 .01 L .82 1.46 M .75 .01 L 1.50 1.46 / two slanting strokes
10F88 / G D .40 .34 2 D 1.26 .34 2 / two dots side by side
10F89 / G D .40 .88 2 D 1.45 .88 2 D .93 1.44 2 D .93 .31 2 / four dots like a diamond
""")
MARKS_ = {
    0x10F82: ("top", "M -.06 .01 L .06 .19", "a dot above, drawn as a short slanting stroke"),
    0x10F83: ("bot", "M -.06 -.19 L .06 -.01", "a dot below, drawn as a short slanting stroke"),
    0x10F84: ("top", "M -.20 .01 L -.08 .19 M .06 .01 L .18 .19", "two dots above, drawn as short slanting strokes"),
    0x10F85: ("bot", "M -.20 -.19 L -.08 -.01 M .06 -.19 L .18 -.01", "two dots below, drawn as short slanting strokes"),
}
ABOUT = "Old Uyghur is the parent of the Mongolian script. It was written downwards; in Unicode its letters lie on their side and run from right to left. Neighbouring letters join along the line and change their shape when they do."
alphabet(globals(), FORMS, words=NOTES, bold=0.62, high=0.72, wide=1.32, depth=0.35, marks=MARKS_)
LEANING = 140                                              # see varstroke.py
METRICS = (1560, -700)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [c for c in _l if c.isalpha()]; _words += " " + " ".join("".join(l + _m[(i * 3 + j) % len(_m)] for j, l in enumerate(_c[i:i + 3])) for i in range(0, 18, 2))
OWN = {                                                    # forms that are not the letter with a bar
    (0x10F72, ".init"): "G J .30 .06 .30 .06 M .25 .06 C .45 .06 .53 .50 .53 1.34 C .55 .13 .62 -.39 .80 -.64 C 1.19 -.39 1.45 .13 1.15 1.31",
    (0x10F79, ".medi"): "G J 1.02 .06 2.62 .06 M 1.02 .06 L 1.93 .06 L 2.39 .61 M 1.88 1.38 L 1.98 .06 M .89 -.80 C 1.38 -.33 2.06 .06 2.62 .06",
    (0x10F79, ".fina"): "G J 2.58 .06 2.58 .06 M 1.96 1.97 C 2.00 .87 1.62 -.64 .84 -1.28 M 1.07 1.31 L 2.79 1.31 M 1.98 1.31 L 2.58 .06 M 1.65 .06 L 2.58 .06",
    (0x10F80, ".init"): "G J 2.33 .06 2.33 .06 M 2.75 1.45 C 2.33 .59 2.25 -.14 2.42 -.41 C 2.62 -.69 3.52 -.14 3.50 .13 C 3.48 .46 2.75 .43 2.35 -.01",
    (0x10F81, ".medi"): "G J .23 .06 .82 .06 M .17 .06 C .45 .06 .50 .50 .50 1.27 C .55 .43 .65 .06 .82 .06 C 1.07 .06 1.12 .50 1.12 1.38 M .53 .06 L .35 -.96 L 1.12 -.96",
}
bare, LETTERS = globals()["bare"], globals()["LETTERS"]        # made by alphabet()


def own_form(u, end, text):
    t = {}; alphabet(t, {u: text}, bold=0.62, high=0.72, wide=1.32, depth=0.35); n = f"uni{u:04X}{end}"; old = bare; LETTERS[n] = t["LETTERS"][n]
    globals()["bare"] = lambda name, P: t["bare"](n, P) if name == n and "bare" in t else t["LETTERS"][n][1](P)[0] if name == n else old(name, P)
    if "J " not in text:
        LETTERS[n] = (u, lambda P: (lambda s: (s, dict(alphabet.__globals__["places"](n, P, s), xl=None, xr=None)))(t["LETTERS"][n][1](P)[0]))


for (_u, _e), _t in OWN.items():
    own_form(_u, _e, _t)
QA = dict(
    code="Ougr", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐽰", marks=_m, joined=False,
    trusted=["npm/noto-serif-old-uyghur"], pointed=_words, room=(-1150, 2050))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐽷", "where two strokes meet": "𐾀𐽹"}      # looked at zoomed in (qa_zoom.py)
