"""Subset builds for ThoughtKnot: the characters its UI uses (docs/thoughtknot-characters.md) plus full
Western European, Latin Extended-A (pseudo-localisation) and basic Greek and Cyrillic (homoglyph tests).
Writes fonts/thoughtknot/*.woff2. Run after build_var.py and build_mono.py.
Keeps only the OpenType features an app UI uses (kerning, dyslexia and single-storey sets,
figures, capital punctuation), so fraction and superscript glyphs stay out of the bundle."""
import os, subprocess, tempfile
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "build", "var")
OUT = os.path.join(HERE, "..", "fonts", "thoughtknot")
RANGES = ",".join([
    "U+0020-007E", "U+00A0-017F",                       # Latin, Latin-1, Extended-A
    "U+0180,U+0181,U+0187,U+0188,U+0191-0193,U+019E,U+01A4,U+01A5,U+0220,U+0243,U+024A,U+024B,U+0253,U+0260",
    "U+1E12,U+1E13,U+1E16,U+1E17,U+1E3E,U+1E3F,U+1E7C,U+1E7D,U+1E86,U+1E87,U+1E8A,U+1E8B,U+1E8E,U+1E8F,U+1E90,U+1E91",
    "U+0370-03FF", "U+0400-045F", "U+04AE,U+04AF,U+04BA,U+04BB,U+04C0,U+04CF,U+0500,U+0501,U+051A-051D",
    "U+2010-2027", "U+202F-203A", "U+20AC", "U+2122", "U+2139",
    "U+2190-21FF", "U+2212", "U+2227,U+2228", "U+2248", "U+2260", "U+2264,U+2265", "U+27E6,U+27E7", "U+27F6",
    "U+2302", "U+2328", "U+23F0-23F3", "U+2460-2473", "U+2500-25FF",
    "U+2600-26FF", "U+2700-27BF", "U+2921,U+2922", "U+29C9",
])
WGHT = (400, 700)    # the app only sets regular and bold: dropping the light and heavy ends saves about a quarter
FILES = ["ArbuxSans[opsz,wght]", "ArbuxSans-Italic[opsz,wght]", "ArbuxMono[opsz,wght]"]


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in FILES:
        out = os.path.join(OUT, f.replace("[opsz,wght]", "-ThoughtKnot") + ".woff2")
        tmp = os.path.join(tempfile.mkdtemp(), "vf.ttf")
        instantiateVariableFont(TTFont(os.path.join(SRC, f + ".ttf")), {"wght": WGHT}).save(tmp)
        subprocess.run(["pyftsubset", tmp, f"--unicodes={RANGES}", "--layout-features=kern,ss01,ss02,tnum,pnum,case",
                        "--flavor=woff2", "--name-IDs=*", f"--output-file={out}"], check=True)
        print("thoughtknot:", os.path.basename(out), os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
