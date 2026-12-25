"""Arbux Lisu: the Fraser script, for the Lisu people of China, Burma and Thailand. A labelled preview until native readers approve it.

The script was designed from Latin capitals, some of them turned or mirrored, so most letters are Arbux's own capitals (tools/alphabet.py).
What every character must look like: docs/scripts/lisu.txt.
"""
from alphabet import alphabet, table

def comma(x, y=.08): return f"D{x} {y} M{x + .025:.3f} {y} C{x + .025:.3f} {y - .11:.3f} {x - .01:.3f} {y - .19:.3f} {x - .09:.3f} {y - .24:.3f}"


FORMS, NOTES = table(f"""
A4D0 / =B / like Latin B
A4D1 / =P / like Latin P
A4D2 / ~P / like Latin P turned upside down
A4D3 / =D / like Latin D
A4D4 / =T / like Latin T
A4D5 / ^T / like Latin T upside down
A4D6 / =G / like Latin G
A4D7 / =K / like Latin K
A4D8 / ~K / like Latin K turned upside down
A4D9 / =J / like Latin J
A4DA / =C / like Latin C
A4DB / ~C / like Latin C facing left
A4DC / =Z / like Latin Z
A4DD / =F / like Latin F
A4DE / ~F / like Latin F turned upside down
A4DF / =M / like Latin M
A4E0 / =N / like Latin N
A4E1 / =L / like Latin L
A4E2 / =S / like Latin S
A4E3 / =R / like Latin R
A4E4 / ~R / like Latin R turned upside down
A4E5 / ^V / like Latin V upside down
A4E6 / =V / like Latin V
A4E7 / =H / like Latin H
A4E8 / ~G / like Latin G turned upside down
A4E9 / ~J / like Latin J turned upside down
A4EA / =W / like Latin W
A4EB / =X / like Latin X
A4EC / =Y / like Latin Y
A4ED / ~B / like Latin B turned upside down
A4EE / =A / like Latin A
A4EF / ~A / like Latin A upside down
A4F0 / =E / like Latin E
A4F1 / ~E / like Latin E facing left
A4F2 / G M.06 .94 L.06 .06 / an upright line, like Latin I without bars
A4F3 / =O / like Latin O
A4F4 / =U / like Latin U
A4F5 / ~U / like Latin U upside down
A4F6 / ~L / like Latin L turned upside down
A4F7 / ~D / like Latin D facing left
A4F8 / G D.08 .08 / a dot on the line: a tone
A4F9 / G {comma(.1)} / a comma on the line: a tone
A4FA / G D.08 .08 D.37 .08 / two dots side by side on the line: a tone
A4FB / G D.08 .08 {comma(.38)} / a dot, then a comma, on the line: a tone
A4FC / G D.1 .64 {comma(.1)} / a dot above a comma: a tone
A4FD / G D.08 .64 D.08 .08 / two dots, one above the other: a tone
A4FE / G M.06 .5 L.42 .5 D.64 .22 / a short bar, then a dot lower down: punctuation, a comma
A4FF / G M.06 .52 L.52 .52 M.06 .24 L.52 .24 / two bars, one above the other: punctuation, a full stop
11FB0 / G M.38 .94 L.38 .56 L.04 .06 M.38 .56 L.72 .06 / like Latin Y upside down
""")
MARKS_ = [*range(0xA4F8, 0xA500)]
ABOUT = ("Lisu letters stand on the line and are as tall as Latin capitals. Many are Latin capitals; others are the same capitals turned upside down or facing the other way, "
         "so which way a letter faces is what tells it from its twin.\nThe tones are dots and commas that follow the syllable.")
alphabet(globals(), FORMS, words=NOTES, arms={0xA4DA}, pairs=lambda a, b: a not in MARKS_)
QA = dict(
    code="Lisu", ocr=None, letters=[chr(u) for u in FORMS if u not in MARKS_], words="ꓡꓲꓢꓴ ꓬꓲ ꓟꓬ ꓥꓪꓮ ꓠꓬ ꓞꓳ ꓫꓵ ꓙꓳ ꓐꓴ ꓗꓪ ꓝꓲ ꓤꓰ", ref="ꓐ",
    trusted=["npm/noto-sans-lisu", "freefont/FreeSans.ttf", "dejavu/DejaVuSans.ttf"], pointed="ꓡꓲꓸꓢꓴꓹ ꓬꓲꓺ ꓟꓬꓻ ꓥꓪꓮꓼ ꓠꓬꓽ ꓞꓳ꓾ ꓫꓵ ꓙꓳ ꓐꓴꓸꓗꓪꓽ ꓝꓲ ꓤꓰ꓿")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ꓜꓟꓠ"}      # looked at zoomed in (qa_zoom.py)
