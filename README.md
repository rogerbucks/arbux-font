# Arbux Sans and Arbux Mono

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/hero-dark.svg">
  <img src="docs/readme/hero-light.svg" width="880" alt="The word Arbux in large rounded letters, with the line: Clear letters, from tiny to huge.">
</picture>

An original, open font family built to be easy to read: on screens, in long text and at any zoom level.

<!-- facts:start (written by tools/make_readme.py) -->
| Version | Characters | Weights | Web font sizes |
|---|---|---|---|
| 0.500 | 9,954 | 200 to 800, plus italics | Sans 113 KB · Sans Italic 135 KB · Mono 149 KB · Mono Italic 181 KB |
<!-- facts:end -->

## Letters you can't mix up

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/clear-dark.svg">
  <img src="docs/readme/clear-light.svg" width="880" alt="Capital I, small l and 1 side by side, then O and 0, B, 8 and ß, and r n next to m. Below, the letters b d p q in the standard shapes and in the dyslexia-friendly shapes, where they are not mirror images.">
</picture>

## Seven weights, upright and italic

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/weights-dark.svg">
  <img src="docs/readme/weights-light.svg" width="880" alt="The words Reading made easy in seven weights from ExtraLight 200 to ExtraBold 800, upright and italic.">
</picture>

## Letters that adapt to their size

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/sizes-dark.svg">
  <img src="docs/readme/sizes-light.svg" width="880" alt="The word Page enlarged in the designs for 5, 16 and 72 pixels. The 5 pixel design is taller and more widely spaced. Below, one sentence at 12, 16, 24 and 40 pixels.">
</picture>

## Many languages, and symbols

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/languages-dark.svg">
  <img src="docs/readme/languages-light.svg" width="880" alt="Sample words in Latin, Vietnamese, Greek and Cyrillic, and a row of symbols such as arrows, ticks, stars and circled numbers.">
</picture>

## Every emoji, in colour

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/colour-dark.svg">
  <img src="docs/readme/colour-light.svg" width="880" alt="Four rows of emoji in flat colours with a clear outline: smileys, hands and people with different skin tones, animals, food, travel, objects, signs and flags.">
</picture>

Arbux Colour is a separate font, so nothing changes unless you ask for it: `font-family: "Arbux Colour", "Arbux Sans", sans-serif`.

## Arbux Mono, for code

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/mono-dark.svg">
  <img src="docs/readme/mono-light.svg" width="880" alt="A few lines of Python code in Arbux Mono, with a slashed zero.">
</picture>

*These pictures are drawn from the fonts themselves and redrawn with every build.*

## Details

**Design spec:** [docs/design-spec.md](docs/design-spec.md) holds the design decisions, spacing rules and release checks.

**Test page:** `specimens/test.html`, with every character and a size and weight slider.

| Family | What it is |
|---|---|
| Arbux Sans, Arbux Sans Italic | Variable fonts, weight 200–800 and optical size 5–72 |
| Arbux Mono, Arbux Mono Italic | Same design in one fixed width for code |
| Arbux Easy Read, Arbux Easy Read Italic | For dyslexic readers, children and schools: Arbux Sans with b d p q that are not mirror images, a simple a with a small tail that keeps it apart from o, and more room between letters and words. Pick it by name, no settings needed |
| Arbux Joined | Flowing, joined-up school handwriting for about 16px and up, with a slight slant and roomy spacing. Weight 200–800, Latin letters |
| Arbux Micro | Pixel font for crisp 8px text |
| Arbux Colour | All 3,963 emoji of Unicode 18, skin tones and flags included, and mahjong tiles, dominoes, playing cards and Chinese chess pieces, in flat colours (COLR version 0) |

**Coverage:** the Latin, Greek and Cyrillic letters of Unicode, modern, historic and phonetic, with combining accents that
sit on any letter; punctuation and currency; maths, with its script, black-letter and double-struck alphabets; arrows,
shapes, box drawing, braille, technical signs and one-colour pictographs; music, mahjong tiles, dominoes and playing cards, chess, alchemy
signs, counting rods and old numbers, the block pictures of old computers, and full-width letters.

**Web fonts** are easy to add: copy one folder and link one stylesheet, `arbux.css`. Each font is stored in groups (everyday Latin
characters, symbols, Greek, Cyrillic, music, tiles and so on), and a browser downloads only the groups a page uses.

**Features:** `ss01` dyslexia-friendly b d p q (not mirror images), `ss02` single-storey a, `ss03` shows hidden
characters (invisible spaces, direction marks, tags), `dlig` fi fl (opt-in, so the i keeps its dot),
`tnum`/`pnum` figures, `frac`, `sups`, `subs`/`sinf`, `numr`/`dnom`, `case` punctuation, kerning.

## How it is made

Every glyph is drawn as centre-line strokes in `tools/glyphs.py`. `tools/skeleton.py` expands the strokes with
round caps and joins. One skeleton gives every weight and style, and the design is original from the first line.

## Install

Download the TTF zip from [Releases](https://github.com/rogerbucks/arbux-font/releases). Releases also carry OTF, web
fonts and editable UFO sources: see `docs/releases.md`. The web fonts are in `fonts/` too.

**Other writing systems** (Arabic, Hindi, Thai, Korean, Chinese, Japanese, hieroglyphs and many more) come as separate downloads marked
*Preview*: they are drawn, but people who read them have not checked them yet. Each download lists the known weak spots.

## Build

```sh
pip install -r requirements.txt
python3 tools/build_all.py              # every font into build/var, WOFF2 into fonts/, UFO sources into build/sources/
python3 tools/build_colour.py           # only the colour emoji; --sheet also writes a page that shows them all
python3 tools/qa_colour.py              # every emoji is there, in colour, as one picture
python3 tools/build_release.py          # checks the fonts and packs the release zips into build/release/
python3 tools/make_readme.py            # this page's pictures and facts, drawn from fonts/; runs in build_all
python3 tools/make_test_page.py         # specimens/test.html
python3 tools/make_symbols_page.py build/var "label" build/symbols.html   # every symbol inside a sentence
python3 tools/qa_confusables.py         # letters that must never look alike
python3 tools/qa_optimise.py            # size, spacing and quality limits (docs/optimisation-standard.md)
python3 tools/qa_separation.py          # ExtraBold keeps parts apart and counters open (every glyph, 8-72px); runs in build_all
fontbakery check-universal build/var/*.ttf
```

These checks also run on every pull request: see `docs/checks.md`.

## Licence

SIL Open Font License 1.1, see `OFL.txt`. It sits alongside MPL-licensed code without conflict, since the fonts are
separate files.
