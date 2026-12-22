# Arbux Sans and Arbux Mono

An original, open font family built to be easy to read: on screens, in long text and at any zoom level.

| Goal | How |
|---|---|
| Readable when small or zoomed | Tall lowercase, open shapes, even rounded strokes |
| No mix-ups | I, l and 1 differ; O and 0 differ; b, d, p and q can differ in shape |
| Warm, friendly look | Rounded stroke ends and joins on a humanist skeleton |
| Works everywhere | Variable TTF, static OTF and TTF, WOFF2 for the web |

**Design spec:** [docs/design-spec.md](docs/design-spec.md) holds the design decisions, spacing rules and release checks.

**Status:** version 0.100, complete character set for review. Test page: `specimens/test.html`.

| Family | What it is |
|---|---|
| Arbux Sans, Arbux Sans Italic | Variable fonts, weight 200–800 and optical size 5–72 |
| Arbux Mono, Arbux Mono Italic | Same design in one fixed width for code |
| Arbux Micro | Pixel font for crisp 8px text |

**Coverage (1,110 characters):** Latin for Western, Central and Eastern European languages, Vietnamese, Romanian,
Turkish and Azerbaijani; Greek; Cyrillic for Russian, Ukrainian, Belarusian, Serbian, Macedonian, Bulgarian, Kazakh,
Tatar, Bashkir, Uzbek, Tajik and Kyrgyz; punctuation, currency, maths, arrows and monochrome UI symbols.

**Features:** `ss01` dyslexia-friendly b d p q (not mirror images), `ss02` single-storey a, `dlig` fi fl (opt-in, so the i keeps its dot),
`tnum`/`pnum` figures, `frac`, `sups`, `subs`/`sinf`, `numr`/`dnom`, `case` punctuation, kerning.

## How it is made

Every glyph is drawn as centre-line strokes in `tools/glyphs.py`. `tools/skeleton.py` expands the strokes with
round caps and joins. One skeleton gives every weight and style, and the design is original from the first line.

## Install

Download the TTF zip from [Releases](https://github.com/rogerbucks/arbux-font/releases), once version 1 is out. Releases also carry OTF, web
fonts and editable UFO sources: see `docs/releases.md`. The web fonts are in `fonts/` too.

## Build

```sh
pip install -r requirements.txt
python3 tools/build_all.py              # every font into build/var, WOFF2 into fonts/, UFO sources into build/sources/
python3 tools/build_release.py          # checks the fonts and packs the release zips into build/release/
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
