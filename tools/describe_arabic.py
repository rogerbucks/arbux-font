"""Write docs/scripts/arabic.txt: what every Arabic letter must look like, in plain text, before it is drawn.

    python3 tools/describe_arabic.py

Sources: the Unicode Character Database (names, joining groups), and general knowledge of the script for the shapes. Nothing comes from
our own drawings. tools/qa_describe.py checks a font against the file, trusted fonts too: a line they fail is probably wrong itself.
"""
import os, re, subprocess
from fontTools import unicodedata as ud

OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "scripts", "arabic.txt")
# shape: (joins, holes in the forms alone/end/middle/start, "tall" where it rises to alef's height, "deep" where it drops below the line, description)
SHAPES = {
    "alef": ("right", "0/0", "tall", "", "one upright stroke, standing on the line"),
    "beh": ("both", "0/0/0/0", "", "", "a long shallow dish on the line, both ends turned up; at the start and in the middle only a short tooth"),
    "hah": ("both", "0/0/0/0", "", "alone end", "a flat top stroke that turns back into a big bowl open to the right, below the line; at the start and in the middle only the top, meeting the line at a point"),
    "dal": ("right", "0/0", "", "", "a short bent stroke like a hook, open to the left, on the line"),
    "reh": ("right", "0/0", "", "alone end", "a short curve that falls below the line to the left"),
    "seen": ("both", "0/0/0/0", "", "alone end", "three small teeth; alone and at the end a round bowl follows, below the line"),
    "sad": ("both", "1/1/1/1", "", "alone end", "a long flat loop on the line, then one small tooth; alone and at the end a round bowl follows"),
    "tah": ("both", "1/1/1/1", "tall", "", "a long flat loop on the line with a tall upright stroke at its left end"),
    "ain": ("both", "0/1/1/0", "", "alone end", "alone, a small open curve like c above a big bowl; in the middle a small closed loop; at the start only the small c"),
    "feh": ("both", "1/1/1/1", "", "", "a small ring on a short neck at the right end of a long shallow dish"),
    "qaf": ("both", "1/1/1/1", "", "alone end", "a small ring with a deep round bowl; at the start and in the middle the same as feh"),
    "kaf": ("both", "0/0/0/0", "tall", "", "a tall stroke at the right with a flat foot and a small zigzag sign inside; at the start and in the middle a slanting arm instead"),
    "keheh": ("both", "0/0/0/0", "tall", "", "a slanting arm over a long flat foot, with no sign inside"),
    "gaf": ("both", "0/0/0/0", "tall", "", "keheh with a second, separate stroke along its arm"),
    "swash kaf": ("both", "0/0/0/0", "tall", "", "a kaf stretched wide with a long slanting arm"),
    "lam": ("both", "0/0/0/0", "tall", "alone end", "a tall stroke that turns into a round bowl below the line; at the start and in the middle the tall stroke only"),
    "meem": ("both", "1/1/1/1", "", "alone end", "a small ring on the line; alone and at the end a straight tail falls below the line"),
    "noon": ("both", "0/0/0/0", "", "alone end", "a round, deep bowl, both ends up; at the start and in the middle a short tooth like beh"),
    "heh": ("both", "1/1/1-2/2", "", "", "alone, one closed loop; at the end a loop against a short upright; at the start two loops side by side; in the middle two loops, one above the other"),
    "heh doachashmee": ("both", "2/2/2/2", "", "", "a wide shape with two eyes side by side, in every form"),
    "heh goal": ("both", "1/0/0/0", "", "", "alone, one closed loop; at the end an open hook; at the start a tooth with a separate small hook below; in the middle a small dip"),
    "teh marbuta": ("right", "1/1", "", "", "heh's closed loop, alone or against a short upright"),
    "teh marbuta goal": ("right", "1/0", "", "", "heh goal alone and at the end"),
    "waw": ("right", "1/1", "", "alone end", "a small ring whose right side runs on into a tail below the line, to the left"),
    "straight waw": ("right", "1/1", "", "alone end", "a small ring whose tail falls straight down below the line"),
    "yeh": ("both", "0/0/0/0", "", "alone end", "a flowing s-curve that ends in a wide bowl below the line; at the start and in the middle a short tooth like beh"),
    "yeh with tail": ("right", "0/0", "", "alone end", "yeh whose bowl ends in a tail turned down"),
    "yeh barree": ("right", "0/0", "", "", "a small head, then one long stroke that turns back to the right under the word"),
    "rohingya yeh": ("right", "1/1", "", "", "a small ring standing on a long flat stroke whose left end hooks down"),
    "thin yeh": ("both", "0/0/0/0", "", "alone end", "a narrow yeh"),
    "thin noon": ("both", "0/0/0/0", "", "alone end", "a narrow noon"),
    "vertical tail": ("right", "0/0", "", "alone end", "a short hook whose stem falls straight down below the line"),
    "hamza": ("none", "0", "", "", "a small c on top of a short slanting foot; it joins nothing"),
}
GROUP = {"Alef": "alef", "Beh": "beh", "Hah": "hah", "Dal": "dal", "Reh": "reh", "Seen": "seen", "Sad": "sad", "Tah": "tah", "Ain": "ain", "Feh": "feh", "Qaf": "qaf",
         "Kaf": "kaf", "Gaf": "keheh", "Swash_Kaf": "swash kaf", "Lam": "lam", "Meem": "meem", "Noon": "noon", "Nya": "noon", "Heh": "heh", "Knotted_Heh": "heh doachashmee",
         "Heh_Goal": "heh goal", "Teh_Marbuta": "teh marbuta", "Teh_Marbuta_Goal": "teh marbuta goal", "Waw": "waw", "Straight_Waw": "straight waw", "Yeh": "yeh",
         "Farsi_Yeh": "yeh", "Yeh_With_Tail": "yeh with tail", "Yeh_Barree": "yeh barree", "Burushaski_Yeh_Barree": "yeh barree", "Rohingya_Yeh": "rohingya yeh",
         "Thin_Yeh": "thin yeh", "Thin_Noon": "thin noon", "Vertical_Tail": "vertical tail", "African_Feh": "feh", "African_Qaf": "qaf", "African_Noon": "noon"}
# The signs each named letter carries before the name adds any: a above, b below, i inside
OWN = {"BEH": "b:dot", "TEH": "a:2 dots", "THEH": "a:3 dots", "TTEH": "a:small tah", "TTEHEH": "a:2 dots upright", "BEEH": "b:2 dots upright", "PEH": "b:3 dots down", "TEHEH": "a:4 dots",
       "BEHEH": "b:4 dots", "JEEM": "i:dot", "KHAH": "a:dot", "NYEH": "i:2 dots", "DYEH": "i:2 dots upright", "TCHEH": "i:3 dots down", "TCHEHEH": "i:4 dots", "THAL": "a:dot",
       "DDAL": "a:small tah", "DAHAL": "a:2 dots", "DDAHAL": "b:2 dots", "DUL": "a:3 dots", "ZAIN": "a:dot", "RREH": "a:small tah", "JEH": "a:3 dots", "SHEEN": "a:3 dots",
       "DAD": "a:dot", "ZAH": "a:dot", "GHAIN": "a:dot", "FEH": "a:dot", "QAF": "a:2 dots", "VEH": "a:3 dots", "PEHEH": "a:4 dots", "NG": "a:3 dots", "NGOEH": "a:2 dots",
       "GUEH": "b:2 dots upright", "NOON": "a:dot", "RNOON": "a:small tah", "TEH MARBUTA": "a:2 dots", "TEH MARBUTA GOAL": "a:2 dots", "OE": "a:small v", "U": "a:damma",
       "YU": "a:small alef", "KIRGHIZ YU": "a:small v turned", "KIRGHIZ OE": "on:bar", "VE": "a:3 dots", "YEH": "b:2 dots", "E": "b:2 dots upright", "KASHMIRI YEH": "b:ring",
       "ALEF WASLA": "a:wasla", "AFRICAN QAF": "", "HAMZA": ""}
# Letters whose names don't say it: the whole list of signs
EXACT = {0x10EC6: "a:dot", 0x675: "side:hamza", 0x676: "side:hamza", 0x678: "side:hamza", 0x677: "a:damma side:hamza", 0x626: "a:hamza", 0x649: "", 0x6D1: "b:3 dots down", 0x777: "b:digit four",
         0x6A2: "b:dot", 0x6A5: "b:3 dots", 0x760: "b:2 dots", 0x761: "b:3 dots", 0x8B5: "b:dot", 0x750: "b:3 dots level", 0x6C0: "a:hamza", 0x6D5: "", 0x6BA: "", 0x6A1: "",
         0x66E: "", 0x66F: "", 0x88D: "b:2 dots upright", 0x8B0: "on:stroke down", 0x8C8: "on:small hook", 0x6AB: "on:ring", 0x76A: "on:bar", 0x8A6: "on:2 bars", 0x75B: "on:bar", 0x8AA: "on:ring",
         0x6CD: "", 0x886: "b:2 dots", 0x889: "a:small v turned", 0x76F: "i:small tah i:2 dots", 0x88E: "", 0x8AC: "b:2 dots", 0x8B1: "", 0x8AB: "i:dot", 0x8AD: "", 0x67C: "a:2 dots on:ring below", 0x6BC: "a:dot on:ring below", 0x689: "on:ring below", 0x693: "on:ring below", 0x6B0: "on:ring below", 0x6C4: "on:ring below",
         0x758: "i:3 dots", 0x76E: "i:small tah", 0x77C: "i:digit four", 0x88A: "i:small v turned", 0x8C6: "i:dot b:3 dots down", 0x8B8: "a:small teh", 0x6BD: "a:3 dots",
         0x752: "b:3 dots", 0x67D: "a:3 dots down", 0x753: "b:3 dots a:2 dots", 0x755: "b:small v turned", 0x756: "a:small v", 0x8A0: "b:small v"}
COUNT = {"DOT": "dot", "TWO DOTS": "2 dots", "THREE DOTS": "3 dots", "FOUR DOTS": "4 dots"}
FORMS = {"right": ("alone", "end"), "both": ("alone", "end", "middle", "start"), "none": ("alone",)}
BLOCKS = [(0x620, 0x700), (0x750, 0x780), (0x870, 0x8CA), (0x10EC2, 0x10EC8)]


def groups():
    """{code: joining group} from the Unicode Character Database that comes with Perl."""
    code = 'my ($l,$m)=prop_invmap("Joining_Group");for my $i(0..$#$l-1){next if $$m[$i] eq "No_Joining_Group";for my $c($$l[$i]..$$l[$i+1]-1){printf "%X %s\\n",$c,$$m[$i]}}'
    return {int(a, 16): b for a, b in (l.split() for l in subprocess.run(["perl", "-MUnicode::UCD=prop_invmap", "-e", code], capture_output=True, text=True, check=True).stdout.splitlines())}


def signs(u, name, shape):
    """The dots and small signs of a letter, read from its Unicode name."""
    if u in EXACT:
        return EXACT[u].replace(" a:", ", a:").replace(" b:", ", b:").replace(" side:", ", side:").replace(" on:", ", on:").replace(" i:", ", i:")
    if shape == "alef" and "ATTACHED" in name or "MIDDLE STROKE" in name or "LEFT RING" in name:
        return "on:" + name.split(" WITH ")[1].lower().replace("attached ", "")
    base, _, rest = name.partition(" WITH "); out = [OWN[base]] if OWN.get(base) else []
    if shape in ("yeh",) and base == "YEH" and "DOTS BELOW" not in rest and u != 0x64A:
        out = []
    if base in ("QAF", "FEH", "YEH", "BEH") and re.search(r"DOTS? .*?(ABOVE|BELOW)", rest) and (base in ("BEH", "YEH") or re.search(r"DOTS?( \w+)* ABOVE", rest)):
        out = []
    where = "a"
    for t in rest.split(" AND ") if rest else []:
        w = "b" if "BELOW" in t else "a"
        m = re.match(r"(TWO DOTS|THREE DOTS|FOUR DOTS|DOT)", t)
        if m:
            k = COUNT[m[1]] + (" upright" if "VERTICAL" in t else " level" if "HORIZONTAL" in t else " down" if "DOWNWARDS" in t or (w == "b" and m[1] == "THREE DOTS" and "UPWARDS" not in t and shape != "keheh") else "")
        else:
            k = {"SMALL V": "small v", "INVERTED SMALL V": "small v turned", "INVERTED V": "small v turned", "HAMZA": "hamza", "WAVY HAMZA": "wavy hamza", "MADDA": "madda", "RING": "ring",
                 "SMALL TAH": "small tah", "SMALL MEEM": "small meem", "SMALL NOON": "small noon"}.get(re.sub(r" (ABOVE|BELOW)$", "", t)) or t.lower().replace("extended arabic-indic ", "").replace(" above", "").replace(" below", "")
        out.append(f"{w}:{k}")
    return ", ".join(out)


def rows():
    jg = groups()
    jg.update({0x10EC2: "Dal", 0x10EC3: "Tah", 0x10EC4: "Kaf", 0x88F: "Noon", 0x10EC6: "Thin_Noon", 0x10EC7: "Yeh"})      # newer than Perl's data
    for a, b in BLOCKS:
        for u in range(a, b):
            c = chr(u)
            if ud.script(c) != "Arab" or ud.category(c) not in ("Lo", "Lm"):
                continue
            name = ud.name(c).replace("ARABIC LETTER ", "").replace("ARABIC ", ""); shape = GROUP.get(jg.get(u)) or ("hamza" if u == 0x621 else None)
            if shape is None:
                continue
            if shape == "keheh" and re.match("GAF|NGOEH|GUEH|GRAF", name):
                shape = "gaf"
            s = signs(u, name, shape); more = "; at the start and in the middle also b:2 dots" if jg.get(u) == "Farsi_Yeh" else ""
            if jg.get(u) in ("African_Feh", "African_Qaf", "African_Noon"):
                n = {"African_Feh": "b:dot", "African_Qaf": "a:dot", "African_Noon": "a:dot"}[jg[u]]; more = f"; at the start and in the middle also {n}"
            if jg.get(u) == "Nya":
                more = "; at the start and in the middle instead b:3 dots down"
            yield u, name, shape, (s or "no signs") + more


def main():
    data = list(rows()); like = {}
    for _, n, s, _ in data:
        like[s] = like.get(s, 0) + 1
    L = ["ARABIC: WHAT EACH LETTER MUST LOOK LIKE", "",
         "Written from the Unicode data and general knowledge of the script before the letters were drawn, not from our drawings.",
         "Then tested on trusted fonts, which corrected some entries.",
         "Made by tools/describe_arabic.py. Read by tools/qa_describe.py, which checks a font against it. Edit the tables in the first file, not this one.", "",
         "HOW TO READ IT", "Arabic runs from right to left. A letter changes with its place in a word: alone, at the end, in the middle, at the start.",
         "Signs: a: above, b: below, i: inside the bowl, on: attached to the letter, side: beside it.", "3 dots form a triangle that points up; \"3 dots down\" points down; \"upright\" is one above the other.",
         "Holes are closed loops. 1-2 means either is right.", "", "SHAPES", "shape | joins | holes " + "alone/end/middle/start" + " | tall | below the line | description"]
    for s, (j, h, t, d, text) in SHAPES.items():
        L.append(f"{s} | {j} | {h} | {t or '-'} | {d or '-'} | {text}")
    L += ["", "LETTERS", "code | letter | name | shape | signs"]
    L += [f"U+{u:04X} | {chr(u)} | {n.lower()} | {s} | {g}" for u, n, s, g in data]
    os.makedirs(os.path.dirname(OUT), exist_ok=True); open(OUT, "w", encoding="utf8").write("\n".join(L) + "\n")
    print(len(data), "letters")


if __name__ == "__main__":
    main()
