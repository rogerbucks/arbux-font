"""Pack the built fonts into the files attached to a GitHub release (.github/workflows/release.yml).

Run after tools/build_all.py. Every font is checked first (names, version, licence, and that each OTF matches its
TTF); a font that fails stops the release. Output: build/release/
    Arbux-<version>-TTF.zip      variable and single-weight TrueType fonts, for installing on Mac, Windows and Linux
    Arbux-<version>-OTF.zip      single-weight OpenType (CFF) fonts, for design and print apps
    Arbux-<version>-WOFF2.zip    web fonts
    Arbux-<version>-sources.zip  editable UFO masters and designspace files
    Arbux-<version>-Preview-*.zip  the overseas scripts, for people to try and check (tools/build_previews.py)
    notes.md                     the release text

    python3 tools/build_release.py                 # pack
    python3 tools/build_release.py --tag v0.100    # pack, and check that the tag matches the fonts' version
"""
import argparse, glob, os, re, shutil, sys, zipfile
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont
import build_previews
import build_var as bv
from build_static import style_name, weights
from webfonts import GROUPS, PARTS, parts, release_css

ROOT, OUT = bv.ROOT, f"{bv.ROOT}/build/release"
VERSION = f"{bv.VERSION:.3f}"
REPO = "rogerbucks/arbux-font"
VARIABLE = [f"{f}{i}[opsz,wght]" for f in ("ArbuxSans", "ArbuxMono", "ArbuxEasyRead", "ArbuxNarrow") for i in ("", "-Italic")]
VARIABLE += ["ArbuxJoined[wght]"]
STATIC = [f"{f}-{style_name(w, i)}" for f in ("ArbuxSans", "ArbuxMono", "ArbuxEasyRead", "ArbuxNarrow", "ArbuxJoined") for i in (False, True) if not (i and f == "ArbuxJoined") for _, w in weights(f)]
STATIC += ["ArbuxMicro-Regular", "ArbuxMath-Regular"]
COLOUR = "ArbuxColour[wght]"
COLOUR_REGULAR = "ArbuxColour-Regular"              # web only: Regular alone, half the size
INSTALL = f"""Arbux {VERSION}

{{what}}

Mac:      open a font file and choose Install, or drag the files into Font Book.
Windows:  select the files, right-click and choose Install.

{{which}}

Licence: SIL Open Font License 1.1, see OFL.txt. Free to use, embed and change, but not to sell on its own.
https://github.com/rogerbucks/arbux-font
"""


def bounds(font):
    gs, out = font.getGlyphSet(), {}
    for u, g in font.getBestCmap().items():
        bp = BoundsPen(gs); gs[g].draw(bp)
        out[u] = (gs[g].width, bp.bounds or (0, 0, 0, 0))
    return out


def check(path):
    """Problems with one font file, as a list of sentences."""
    f, base, bad = TTFont(path), os.path.basename(path), []
    name = f["name"].getDebugName
    ps = base.split("[")[0].rsplit(".", 1)[0]
    ps = next((ps[:-len(p) - 1] for p in PARTS if "[" in base and ps.endswith("-" + p)), ps)      # parts of the same font
    if "[" in base and "-" not in ps:
        ps += "-Regular"
    family = {"ArbuxSans": "Arbux Sans", "ArbuxMono": "Arbux Mono", "ArbuxMicro": "Arbux Micro", "ArbuxEasyRead": "Arbux Easy Read", "ArbuxJoined": "Arbux Joined", "ArbuxNarrow": "Arbux Narrow", "ArbuxMath": "Arbux Math", "ArbuxColour": "Arbux Colour"}[ps.split("-")[0]]
    want = {3: f"{VERSION};{bv.VENDOR};{ps}", 5: f"Version {VERSION}", 6: ps, 14: "https://openfontlicense.org"}
    bad += [f"{base}: name {i} is {name(i)!r}, expected {v!r}" for i, v in want.items() if name(i) != v]
    if (name(16) or name(1)) != family:
        bad.append(f"{base}: family is {name(16) or name(1)!r}, expected {family!r}")
    if "SIL Open Font License, Version 1.1" not in (name(13) or ""):
        bad.append(f"{base}: licence text is missing")
    if name(0) != open(f"{ROOT}/OFL.txt").readline().strip():
        bad.append(f"{base}: copyright differs from OFL.txt")
    if abs(f["head"].fontRevision - bv.VERSION) > 0.0005:
        bad.append(f"{base}: revision is {f['head'].fontRevision}")
    if f["OS/2"].fsType != 0:
        bad.append(f"{base}: embedding is restricted")
    if path.endswith(".otf"):
        if f.sfntVersion != "OTTO" or "glyf" in f:
            bad.append(f"{base}: not a CFF font")
        a, b = bounds(f), bounds(TTFont(path[:-4] + ".ttf"))
        if a.keys() != b.keys():
            bad.append(f"{base}: characters differ from the TTF")
        else:
            off = [u for u in a if a[u][0] != b[u][0] or max(abs(x - y) for x, y in zip(a[u][1], b[u][1])) > 1]
            if off:
                bad.append(f"{base}: {len(off)} characters differ from the TTF, such as U+{off[0]:04X}")
    return bad


def pack(kind, files, readme=None):
    """files: (path on disk, path in the zip). Returns the zip's path."""
    top = f"Arbux-{VERSION}-{kind}"
    with zipfile.ZipFile(f"{OUT}/{top}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(f"{ROOT}/OFL.txt", f"{top}/OFL.txt")
        if readme:
            z.writestr(f"{top}/README.txt", readme)
        for src, dst in files:
            z.write(src, f"{top}/{dst}")
    print(f"release: {top}.zip, {len(files)} files, {os.path.getsize(f'{OUT}/{top}.zip') / 1e6:.1f} MB")


WEB = """Arbux web fonts.

To use them:
  1. Copy this whole folder to your website and call it "arbux".
  2. Link one stylesheet:   <link rel="stylesheet" href="arbux/arbux.css">
  3. Use the fonts:         body {{ font-family: "Arbux Sans", sans-serif; }}
                            code {{ font-family: "Arbux Mono", monospace; }}
     For dyslexic readers and children, use "Arbux Easy Read" in place of "Arbux Sans". For joined-up handwriting, use "Arbux Joined".
     Where room is short, use "Arbux Narrow". Equations written in MathML get "Arbux Math" by themselves.
     To stop the page moving while a font loads, add its stand-in:   font-family: "Arbux Sans", "Arbux Sans Stand-in", sans-serif;
     On a dark background, add class="arbux-dark": slightly thinner strokes, and nothing moves.
     For Arbux's own colour emoji, name that font first:   body {{ font-family: "Arbux Colour", "Arbux Sans", sans-serif; }}

You don't need to pick files. Each font is stored in groups of characters, and a browser downloads only the groups a page uses.
Keep the folders and file names as they are, so the stylesheet can find them.

variable/  the fonts arbux.css uses, in every weight and size. The file without a group name has the everyday characters. The others:
{groups}
static/    one file per weight, without the rarer letters and symbols, for tools that can't use variable fonts.
colour/    Arbux Colour, every emoji: one file for Regular, one for the other weights. A page that has no emoji downloads neither.
arbux-zoom.js  optional, for apps that zoom: it picks the letter design that suits the size on screen.
"""


def changes():
    """This version's section of CHANGELOG.md."""
    found = re.search(rf"^## {re.escape(VERSION)}\n(.+?)(?=^## |\Z)", open(f"{ROOT}/CHANGELOG.md").read(), re.M | re.S)
    if not found:
        sys.exit(f"CHANGELOG.md has no section for {VERSION}: say what changed")
    return found[1].strip()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", help="the release's git tag, which must be v<version>")
    a = ap.parse_args(argv)
    if a.tag and a.tag != f"v{VERSION}":
        sys.exit(f"tag {a.tag} does not match the fonts' version: set VERSION in tools/build_var.py or tag v{VERSION}")
    new = changes()
    var, st = bv.OUT, f"{bv.OUT}/static"
    ttf = [(f"{var}/{n}.ttf", f"variable/{n}.ttf") for n in VARIABLE] + [(f"{st}/{n}.ttf", f"static/{n}.ttf") for n in STATIC]
    ttf.append((f"{bv.ROOT}/build/colour/{COLOUR}.ttf", f"colour/{COLOUR}.ttf"))
    otf = [(f"{st}/{n}.otf", f"{n}.otf") for n in STATIC]
    web = [(s[:-4] + ".woff2", d[:-4] + ".woff2") for s, d in ttf]
    web += [(f"{var}/{x}.woff2", f"variable/{x}.woff2") for n in VARIABLE if "Joined" not in n for _, x in parts(n)]
    web.append((f"{bv.ROOT}/build/colour/{COLOUR_REGULAR}.woff2", f"colour/{COLOUR_REGULAR}.woff2"))
    src = [(p, os.path.relpath(p, f"{ROOT}/build/sources")) for p in
           sorted(glob.glob(f"{ROOT}/build/sources/**/*", recursive=True)) if os.path.isfile(p)]
    missing = [s for s, _ in ttf + otf + web if not os.path.exists(s)] + ([] if src else ["build/sources"])
    if missing:
        sys.exit("run tools/build_all.py first, missing: " + ", ".join(map(os.path.basename, missing[:5]))
                 + (f" and {len(missing) - 5} more" if len(missing) > 5 else ""))
    with Pool() as pool:
        bad = sum(pool.map(check, [s for s, _ in ttf + otf + web], chunksize=1), [])
    if bad:
        sys.exit("\n".join(bad))
    print(f"release: {len(ttf) + len(otf) + len(web)} fonts passed the name, version, licence and outline checks")

    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    pack("TTF", ttf, INSTALL.format(
        what="Arbux Sans, Arbux Mono, Arbux Easy Read, Arbux Narrow and Arbux Joined, plus Arbux Micro, a pixel font for crisp 8px text, Arbux Math, for equations, and Arbux Colour, every emoji in colour.",
        which="Install one folder, not both, because the fonts share the same names:\n"
              "  variable/  every weight and size in one file per style. Best for current apps.\n"
              "  static/    one file per weight. For apps that don't support variable fonts. Arbux Micro is here.\n"
              "colour/ is a separate font, so you can add it to either. Apps that can't show colour fonts draw its emoji in one colour."))
    pack("OTF", otf, INSTALL.format(
        what="Single-weight OpenType fonts for design and print apps.",
        which="Install these or the TTF fonts, not both, because they share the same names.\n"
              "For everyday use on Windows choose the TTF fonts, which are sharper at small sizes."))
    os.makedirs(f"{ROOT}/build/web", exist_ok=True)
    open(f"{ROOT}/build/web/arbux.css", "w").write(release_css(f"{ROOT}/web/arbux.css"))
    lost = [u for u in re.findall(r"url\('([^']+)'\)", open(f"{ROOT}/build/web/arbux.css").read()) if u not in {d for _, d in web}]
    if lost:
        sys.exit("arbux.css points at files that are not in the web download: " + ", ".join(lost))
    web += [(f"{ROOT}/build/web/arbux.css", "arbux.css"), (f"{ROOT}/web/arbux-zoom.js", "arbux-zoom.js")]
    pack("WOFF2", web, WEB.format(groups="\n".join(f"  -{n:<12} {what}" for n, what, *_ in GROUPS)))
    pack("sources", src)
    previews, look = build_previews.build(OUT); total = sum(n for _, _, n, _ in previews)
    rows = "\n".join(f"| {file} | {what}: {n} fonts, {characters:,} characters |" for file, what, n, characters in previews)
    open(f"{OUT}/notes.md", "w").write(f"""An original font family built to be easy to read, on screens, in long text and at any zoom level.

- **Arbux Sans** and **Arbux Mono**, upright and italic, in seven weights that adjust themselves from tiny to large text.
- **Arbux Easy Read**, for dyslexic readers, children and schools: Arbux Sans with a tail on the d, so that b and d are not mirror images, and more room between letters and words. Pick it by name, no settings needed.
- **Arbux Narrow**, about a fifth narrower than Sans, for labels, tables and buttons from 12px up.
- **Arbux Joined**, joined-up school handwriting for about 16px and up, with upright letters, lighter joins and roomy spacing. Two more natural styles will take its place in a later version.
- **Arbux Math**, for equations on web pages.
- **Arbux Micro**, a pixel font for crisp 8px text.
- **Arbux Colour**, every Unicode 18 emoji in flat colours with an outline that follows the weight, skin tones and flags included. It is a separate font, so nothing changes unless you use it.
- Every Latin, Greek and Cyrillic letter in Unicode, plus maths, arrows, music and other symbols.
- In Arbux Sans and Mono, optional letter shapes for dyslexic readers (`ss01`), the printed a with two levels (`ss02`), and a style that shows hidden characters (`ss03`).

## What is new in {VERSION}

{new}

## Which file do I need?

| Download | For |
|---|---|
| Arbux-{VERSION}-TTF.zip | **Installing on a Mac or Windows PC** |
| Arbux-{VERSION}-OTF.zip | Design and print apps |
| Arbux-{VERSION}-WOFF2.zip | Websites and web apps |
| Arbux-{VERSION}-sources.zip | Editing the letter shapes in a font editor |

## Previews of other writing systems

⚠️ **These {total} fonts are not finished.** They are drawn and pass most automatic checks, but nobody who reads these scripts has approved them yet, so some letters may be wrong. {look} of them have a check with a remark. Don't use them where a wrong letter matters. They are separate fonts, each called "Arbux … Preview", and the main fonts don't change if you leave them out.

| Download | What is in it |
|---|---|
{rows}

These are the previews as they were on the day of this release. Newer ones, also one font at a time, are under [newest previews](https://github.com/{REPO}/releases?q=previews).

Each download lists its fonts and the **known weak spots** of every one. **Do you read one of these scripts?** [Tell us what looks wrong](https://github.com/{REPO}/issues).

## Installing

**To install:** unzip the TTF file, open the fonts in the `variable` folder and choose Install. For the emoji, do the same in the `colour` folder. If an older Arbux is installed, remove it first.

This is an early version, so letter shapes and spacing may still change before 1.0.

## Known issues

- In ExtraBold (800), small gaps get very narrow or close up in about 1,500 characters, mostly rare letters and symbols.
- In most of the fonts a is still close to o and q, mainly in text of 16px and smaller, and in ExtraBold also 5 to S and 8 to B, mostly in Arbux Mono and Arbux Narrow. Every pair is listed with its reason in [tools/qa_confusables_known.txt](https://github.com/{REPO}/blob/v{VERSION}/tools/qa_confusables_known.txt).
- No dyslexic readers, children or schools have tested Arbux Easy Read or Arbux Joined yet. Neither has been tried in Word.
- Arbux Narrow, Arbux Math and the dark-background strokes (`GRAD`) are new, and no readers have tested them. Arbux Math has been tried in Chrome only, not in Word or TeX.
- No Bulgarian reader has checked the Bulgarian letter shapes, and no reader of Chinese, Japanese or Korean the shapes that Chinese characters take for each country.
- Changing the letter spacing of Arbux Joined can pull its joins apart.
- In Word, Arbux Joined shows its letters unjoined until you select the text, open Font, then Advanced, and tick "Use Contextual Alternates". Word leaves that setting off.
- The emoji have only been tested in Chrome's engine so far, not in Safari, Word or on a phone. Apps that can't show colour fonts draw them in one colour.
- The preview fonts come as variable TrueType fonts only: no web fonts, no single-weight files and no italics yet. Apps that can't use variable fonts show the regular weight.
- On web pages, keycap emoji such as 1️⃣ come from the reader's device.
- The style that shows hidden characters (`ss03`) has only been tested in Chrome's engine. On web pages it misses some of them after a letter outside the everyday file, such as a Greek one.

Licence: SIL Open Font License 1.1. [See the font in use](https://github.com/{REPO}/tree/v{VERSION}#readme).
""")


if __name__ == "__main__":
    main()
