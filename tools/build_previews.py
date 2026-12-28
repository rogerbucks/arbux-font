"""Pack the overseas preview fonts into three downloads of a GitHub release. tools/build_release.py runs this.

    Arbux-<version>-Preview-Living-scripts.zip            scripts in use today, and signs such as SignWriting and church music
    Arbux-<version>-Preview-Chinese-and-Japanese.zip      apart, because the files are large
    Arbux-<version>-Preview-Ancient-and-historic.zip      hieroglyphs, cuneiform, runes and other scripts of the past

The fonts come from preview/, where tools/previews.py puts the newest set. Each gets the release's version and a line that says it is a preview.
Every zip has a list of its fonts (README.txt) and what is known to be weak in each (Known weak spots.txt), both written from docs/.
A new script goes with the living ones, unless it is named below.

    python3 tools/build_previews.py        # the three zips alone, in build/release/
"""
import ast, datetime, glob, os, re, sys, zipfile
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.ttLib import TTFont
import build_script as bs
import build_var as bv
import make_gallery as gallery
import qa_coverage

VERSION = f"{bv.VERSION:.3f}"
STAGED = f"{bv.ROOT}/build/previews"
CHINESE = {*(f"chinese_{i}" for i in range(1, 15)), "chinese_signs", "chinesemarks", "bopomofo", "kana", "old_kana"}
HISTORIC = set("""aegeannumbers ahom anatolian aramaic avestan bhaiksuki brahmi carian caucasianalbanian chorasmian coptic copticnumbers cuneiform cypriot
    cyprominoan deseret divesakuru dogra egyptian elbasan elymaic glagolitic gothic grantha hatran indicnumbers indicsiyaq jurchen kaithi kawi kharoshthi khitan
    khojki khudawadi lineara linearb lycian lydian mahajani makasar manichaean marchen mayannumerals meroitic meroiticcursive modi multani nabataean nandinagari
    nushu ogham oldhungarian olditalic oldnortharabian oldpermic oldpersian oldsogdian oldsoutharabian oldturkic olduyghur ottomansiyaq pahlavi palmyrene parthian
    phagspa phaistos phoenician protocuneiform psalterpahlavi runic seal sharada shavian siddham sidetic sogdian soyombo takri tangut todhri tulutigalari
    ugaritic vithkuqi zanabazar""".split())
SETS = [("Preview-Living-scripts", "Scripts in use today, from Arabic, Hindi, Thai and Korean to small alphabets, and signs such as SignWriting"),
        ("Preview-Chinese-and-Japanese", "Chinese, Japanese and the letters of Bopomofo"),
        ("Preview-Ancient-and-historic", "Hieroglyphs, cuneiform, runes and other scripts of the past")]
WARNING = "PREVIEW: people who read these scripts have not checked them yet. Some letters may be wrong."
README = """Arbux {title}: {what}

{warning}
Please don't use them for anything where a wrong letter matters, such as signs, medicine labels, legal text or teaching.
"Known weak spots.txt" says what we know is weak in each font.

Do you read one of these scripts? Please tell us what looks wrong: https://github.com/rogerbucks/arbux-font/issues

Mac:      open a font file and choose Install, or drag the files into Font Book.
Windows:  select the files, right-click and choose Install.
Install only the scripts you need. Each is a font of its own, called "Arbux ... Preview", in seven weights. None has an italic.
They can stay installed beside the main Arbux fonts, which you need for Latin, Greek and Cyrillic letters.
{more}
The fonts in this folder ({fonts} fonts, {characters:,} characters):

{rows}

Licence: SIL Open Font License 1.1, see OFL.txt. Free to use, embed and change, but not to sell on its own.
https://github.com/rogerbucks/arbux-font
"""
WHICH_CHINESE = """
Which Chinese fonts do I need? Chinese 1 has the characters that readers meet most, and Chinese 2 the rest of the everyday standards of China, Taiwan
and Japan, traditional forms included. Chinese 3 to 14 have rare characters only. Japanese needs Kana, Chinese 1 and Chinese 2.
"""


def zip_name(kind, version):
    return f"Arbux-{version}-{kind}.zip" if version else f"Arbux-{kind}.zip"


def folder(script):
    return SETS[1 if script in CHINESE else 2 if script in HISTORIC else 0][0]


def about(script):
    """What the script writes: from the gallery's list, or the first sentence of the script's module."""
    if told := gallery.PLACE.get(script, (0, None))[1]:
        return told
    if script == "mongolian":                               # its module opens in another way
        return "Mongolian, Todo, Sibe and Manchu"
    text = re.sub(r"\s+", " ", ast.get_docstring(ast.parse(open(f"{bv.ROOT}/tools/script_{script}.py", encoding="utf8").read())))
    m = re.search(r"(?:original drawings for|the Fraser script, for) (.*?)\.(?: |$)", text)
    if not m:
        sys.exit(f"tools/script_{script}.py: the first sentence must say 'original drawings for ...', for the list in the preview download")
    return m[1][0].upper() + m[1][1:]


def stage(script):
    """The font with this release's version, checked. Returns (problems, characters)."""
    file = bs.family(script).replace(" ", "") + ".ttf"; path = f"{bv.ROOT}/preview/{file}"
    if not os.path.exists(path):
        return [f"{file}: not in preview/. Run: python3 tools/previews.py get"], set()
    f = TTFont(path, recalcBBoxes=False, recalcTimestamp=False); name, ps = f["name"], file[:-4] + "-Regular"
    for i, v in {3: f"{VERSION};{bv.VENDOR};{ps}", 5: f"Version {VERSION}", 10: WARNING}.items():
        name.setName(v, i, 3, 1, 0x409)
    f["head"].fontRevision = bv.VERSION; f.save(f"{STAGED}/{file}")
    f = TTFont(f"{STAGED}/{file}"); get = f["name"].getDebugName; bad = []
    want = {0: open(f"{bv.ROOT}/OFL.txt").readline().strip(), 1: bs.family(script), 5: f"Version {VERSION}", 6: ps, 14: "https://openfontlicense.org"}
    bad += [f"{file}: name {i} is {get(i)!r}, expected {v!r}" for i, v in want.items() if get(i) != v]
    if "SIL Open Font License, Version 1.1" not in (get(13) or ""):
        bad.append(f"{file}: licence text is missing")
    if f["OS/2"].fsType != 0:
        bad.append(f"{file}: embedding is restricted")
    if len(f["fvar"].instances) != 7:
        bad.append(f"{file}: {len(f['fvar'].instances)} weights instead of 7")
    if set(f.getBestCmap()) != qa_coverage.previews().get(script):
        bad.append(f"{file}: its characters are not those in docs/preview-characters.txt")
    return bad, set(f.getBestCmap())


def weak_spots(script, result):
    """What is known to be weak in one script, as lines of text."""
    tidy = lambda t: re.sub(r"\s+", " ", re.sub(r" \(Roger approved it\)| LOOK$|✅ Roger, [\d-]+: ", "", t)).strip()
    listed = {"reading": "Reading test", "signs": "Matching test", "shape": "Shapes", "text": "Real text", "description": "Against its description", "zoom": "Zoomed far in", "complete": "Missing characters"}
    lines = [f"Check with a remark: {name}. {words}." for name, state, words in gallery.checks(script, result) if state == "look"]
    lines += [tidy(w) for w in result["weak"]] + [f"{listed[c]}: {tidy(why)}" for c, why in gallery.misses(script).items() if why]
    return list(dict.fromkeys(lines))


def build(out, version=VERSION):
    """Write the three zips to out: for a release, or without a version for a set of previews by itself (tools/previews.py). Returns [(file name, what is in it, fonts, characters)] and the number of fonts with a check to look at."""
    title = version or f"previews, {datetime.date.today():%B %Y}"; os.makedirs(STAGED, exist_ok=True); scripts = sorted(bs.TAGS, key=lambda s: re.sub(r"\d+", lambda n: n[0].zfill(3), bs.family(s)).lower())
    if unknown := (CHINESE | HISTORIC) - set(scripts):
        sys.exit(f"tools/build_previews.py names scripts that don't exist: {', '.join(sorted(unknown))}")
    with Pool() as pool:
        made = dict(zip(scripts, pool.map(stage, scripts, chunksize=1)))
    bad = [b for problems, _ in made.values() for b in problems]
    extra = {os.path.basename(p) for p in glob.glob(f"{bv.ROOT}/preview/*") if p.endswith(".ttf")} - {bs.family(s).replace(" ", "") + ".ttf" for s in scripts}
    if bad or extra:
        sys.exit("\n".join(bad + [f"preview/{x} belongs to no script" for x in sorted(extra)]))
    found = gallery.results(); rows, look = [], 0
    for kind, what in SETS:
        mine = [s for s in scripts if folder(s) == kind]; top = zip_name(kind, version)[:-4]; characters = set().union(*(made[s][1] for s in mine)); notes = []
        for s in mine:
            result = gallery.result_of(s, found)
            if not result:
                sys.exit(f"{s}: no results in docs/overseas-scripts.md or docs/overseas/, so its weak spots are not known")
            lines = weak_spots(s, result[1]); look += any(n.startswith("Check with") for n in lines)
            notes.append(f"{bs.family(s)}\n" + "".join(f"  - {n}\n" for n in lines or ["None found by the automatic checks."]))
        text = README.format(title=title, what=what, warning=WARNING, more=WHICH_CHINESE if "Chinese" in kind else "", fonts=len(mine), characters=len(characters),
                             rows="\n".join(f"  {bs.family(s)[6:-8]}: {about(s)}" for s in mine))
        weak = f"Arbux {title}: known weak spots\n\n{WARNING}\nThis list comes from automatic checks and from looking at the letters beside published fonts and the Unicode charts.\n\"None found\" does not mean that a font is right: only people who read the script can say that.\n\n" + "\n".join(notes)
        with zipfile.ZipFile(f"{out}/{top}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.write(f"{bv.ROOT}/OFL.txt", f"{top}/OFL.txt")
            z.writestr(f"{top}/README.txt", text.encode("utf-8-sig")); z.writestr(f"{top}/Known weak spots.txt", weak.encode("utf-8-sig"))      # the mark at the start tells Windows and Mac that it is UTF-8
            for s in mine:
                file = bs.family(s).replace(" ", "") + ".ttf"; z.write(f"{STAGED}/{file}", f"{top}/{file}")
        print(f"release: {top}.zip, {len(mine)} fonts, {len(characters):,} characters, {os.path.getsize(f'{out}/{top}.zip') / 1e6:.1f} MB")
        rows.append((f"{top}.zip", what, len(mine), len(characters)))
    return rows, look


if __name__ == "__main__":
    os.makedirs(f"{bv.ROOT}/build/release", exist_ok=True); print(build(f"{bv.ROOT}/build/release"))
