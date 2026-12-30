# Arbux

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/hero-dark.svg">
  <img src="docs/readme/hero-light.svg" width="880" alt="The word Arbux in large rounded letters, with the line: Clear letters, from tiny to huge.">
</picture>

An original, open font family built to be easy to read: on screens, in long text and at any zoom level.
It is for general readers, dyslexic readers, low-vision readers and children.

**[Download](https://github.com/rogerbucks/arbux-font/releases/latest)** · **[Which font do I need?](#which-font-do-i-need)** · **[Wiki](https://github.com/rogerbucks/arbux-font/wiki)** · **[Outstanding work](https://github.com/rogerbucks/arbux-font/issues)** · **[What changed](CHANGELOG.md)**

<!-- facts:start (written by tools/make_readme.py) -->
| Version | Characters you can see | Weights | Web font sizes |
|---|---|---|---|
| 0.600 | 9,954 | 200 to 800, plus italics | Sans 172 KB · Sans Italic 196 KB · Mono 161 KB · Mono Italic 181 KB |
<!-- facts:end -->

This page describes the fonts in this repository. The newest download can be a version behind: [Releases](https://github.com/rogerbucks/arbux-font/releases) shows its number.

## Letters made hard to mix up

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/clear-dark.svg">
  <img src="docs/readme/clear-light.svg" width="880" alt="Capital I, small l and 1 side by side, then O and 0, B, 8 and ß, and r n next to m. Below, the letters b d p q in the standard shapes and in the dyslexia-friendly shapes, where they are not mirror images.">
</picture>

*Only the d changes: it gets a foot, so it is no longer a mirrored b.*

A few pairs are still close in small text, mostly a beside o and q. Every one is on a public list, with its reason: `tools/qa_confusables_known.txt`.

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

Arbux Colour is a separate font, so nothing changes unless you ask for it. Its outlines get thinner and thicker with the text: `font-family: "Arbux Colour", "Arbux Sans", sans-serif`.

## Arbux Mono, for code

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/mono-dark.svg">
  <img src="docs/readme/mono-light.svg" width="880" alt="A few lines of Python code in Arbux Mono, with a slashed zero.">
</picture>

*These pictures are drawn from the fonts themselves and redrawn with every build.*

## Which font do I need?

| Font | Pick it for |
|---|---|
| **Arbux Sans**, with italics | Almost everything. Weight 200 to 800, and letters that adapt from 5 to 72px |
| **Arbux Mono**, with italics | Code and columns: the same design in one fixed width |
| **Arbux Easy Read**, with italics | Dyslexic readers, children and small print: d has a tail, so b and d are not mirror images, and there is more room between letters and words. No settings needed |
| **Arbux Narrow**, with italics | Labels, tables and buttons where room is short, from 12px up: about a fifth narrower, with the same stroke |
| **Arbux Math** | Equations on web pages: brackets, roots and sums grow with what they hold. One weight |
| **Arbux Joined** | Joined-up school handwriting, from about 16px up. Latin letters only. Two new styles, Neat and Quick, will take its place |
| **Arbux Micro** | Crisp pixel text at 8px |
| **Arbux Colour** | All 3,963 emoji of Unicode 18, plus mahjong tiles, dominoes, playing cards and Chinese chess |
| **Previews** | 195 fonts for other writing systems, from Arabic and Hindi to Chinese and hieroglyphs. [Download the newest](https://github.com/rogerbucks/arbux-font/releases?q=previews) |

## Is it ready?

| Part | State |
|---|---|
| Narrow, Math, and thinner strokes for dark backgrounds | 🟡 New in version 0.600, and no reader has tested them yet. Math has been tried in Chrome only |
| Sans, Mono, Easy Read, Micro, Colour | 🟢 Released and usable. They pass the automatic checks, apart from known problems that are listed openly |
| Joined | 🟡 Released and usable, but it will be replaced by two more natural styles, Neat and Quick |
| Previews of other writing systems | 🟡 Drawn, but not yet checked by people who read them. Each download lists its known weak spots |
| Proof from people | 🔴 No dyslexic reader, child, native reader or type designer has tested Arbux yet |
| Microsoft Word, Safari and iPhone | 🔴 Not tried yet |

**You can use every font now, previews included.** They are free to download and use. "Preview" means that people have not finished checking a font, so its
shapes and spacing may still change. Each font reaches 1.0 on its own, Sans and Mono first: [what 1.0 needs](docs/releases.md#what-10-means).

**Can you help?** Most of all if reading is hard work for you, please [take the reading test](https://claude.ai/artifact/2Rttqj9xLY6ZkMZ47Ly5bz): move two sliders until the letters feel right, then compare a few words. There is no
clock and no score, and children can do it with an adult. It sends nothing by itself. At the end you copy your answers and, if you want to, post them on
[issue 149](https://github.com/rogerbucks/arbux-font/issues/149). **That page is public and shows your GitHub name**, so leave out anything private.

**Do you read another language?** [Find its reader test](https://github.com/rogerbucks/arbux-font/issues?q=is%3Aissue+is%3Aopen+label%3A%22reader+test%22): each language has an issue of its own.

[How to help](CONTRIBUTING.md) takes a minute to read. Native readers, dyslexic readers and type designers are what Arbux needs most:
see [work that is waiting for people](https://github.com/rogerbucks/arbux-font/issues?q=is%3Aissue+is%3Aopen+label%3A%22needs+people%22).

## Install

**On a computer:** download the TTF zip from [Releases](https://github.com/rogerbucks/arbux-font/releases/latest) and follow the steps inside.
OTF, web fonts and editable sources are there too: [docs/releases.md](docs/releases.md) says which is which.

**On a website:** copy the `fonts` and `web` folders side by side and link one stylesheet. A browser downloads only the groups of characters a page uses.

```html
<link rel="stylesheet" href="web/arbux.css">
<style>body { font-family: "Arbux Sans", "Arbux Sans Stand-in", sans-serif; }</style>
```

The stand-in is a font the device already has, scaled to fit, so the page doesn't move when Arbux arrives. On a dark background, add
`class="arbux-dark"`: the strokes get slightly thinner and nothing moves.

**In an app that zooms:** set the optical size from *text size × zoom*. `web/arbux-zoom.js` does it.

**In Obsidian:** see [obsidian/README.md](obsidian/README.md).

**In a design app** (logos, cutting, lettering): to turn text into outlines or give it an outer stroke, use the single-weight fonts, OTF or TTF. Their letters
are one clean shape each. The variable fonts keep overlapping strokes, which show as lines through the letters once outlined; if you use one, unite the
shapes afterwards.

**In Word:** for Arbux Joined, tick *Use Contextual Alternates* under Font, Advanced, or the letters stay apart.

<details>
<summary><b>Optional letter shapes and number styles</b></summary>

| Switch | What it does |
|---|---|
| `ss01` | A tail on d, so b and d are not mirror images |
| `ss02` | The printed a, with two levels |
| `ss03` | Shows hidden characters: invisible spaces, direction marks, tags |
| `dlig` | Joins fi and fl. Off by default, so the i keeps its dot |
| `zero` | A slashed zero in Sans. Mono always has one |
| `tnum` / `pnum` | Numbers that line up in columns, regular and bold alike, or numbers with natural widths |
| `frac`, `sups`, `subs` / `sinf`, `numr` / `dnom`, `case` | Fractions, raised and lowered figures, punctuation for capitals |

**By language:** Romanian, Catalan, Dutch, Turkish and Bulgarian text gets its own letter forms when the page or app says which language it is
(`lang="ro"`). No Bulgarian reader has checked those shapes yet.

</details>

<details>
<summary><b>Which characters are in Sans and Mono</b></summary>

The Latin, Greek and Cyrillic letters of Unicode, modern, historic and phonetic, with combining accents that sit on any letter; punctuation and
currency; maths, with its script, black-letter and double-struck alphabets; arrows, shapes, box drawing, braille, technical signs and one-colour
pictographs; music, mahjong tiles, dominoes and playing cards, chess, alchemy signs, counting rods and old numbers, the block pictures of old
computers, and full-width letters.

</details>

## How it is made

| ✏️ Draw | ➜ | 🔧 Build | ➜ | 🤖 Check | ➜ | 👀 Review | ➜ | 📦 Release |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Strokes, in code | | Every weight and size | | By computer, on every change | | By eye, then by readers | | For everyone |

Every glyph is drawn as centre-line strokes in `tools/`, and the build gives those strokes their thickness. One drawing gives every weight. Tiles, chess pieces, music and other solid signs get lighter and bolder too: their edges move instead.
The design is original from the first line: other fonts are measured for comparison, never copied.

## Where to find things

| Question | Place |
|---|---|
| What is still to do? | [Issues](https://github.com/rogerbucks/arbux-font/issues), sorted into [milestones](https://github.com/rogerbucks/arbux-font/milestones) |
| How does the project work? | [Wiki](https://github.com/rogerbucks/arbux-font/wiki) |
| What are the design rules, and who decided? | [Design spec](docs/design-spec.md) |
| Why, and what was tried before? | [Design history](docs/design-history.md) |
| Which rules do the letters follow, in pictures? | [Design language](docs/design-language.md) |
| Which characters share a shape? | [Shape map](docs/shape-map.md) |
| What does the reading research say? | [docs/research.md](docs/research.md) |
| What is checked, and what blocks a change? | [docs/checks.md](docs/checks.md) |
| How are the other writing systems doing? | [docs/overseas-scripts.md](docs/overseas-scripts.md) |
| How small must the files be? | [docs/optimisation-standard.md](docs/optimisation-standard.md) |
| How is a release made? | [docs/releases.md](docs/releases.md) |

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
python3 tools/make_letter_picker.py     # build/picker/: every letter as an SVG, on a page to pick from
python3 tools/qa_confusables.py         # letters that must never look alike
python3 tools/qa_touching.py            # no two characters touch, in any font, weight or size
python3 tools/qa_optimise.py            # size, spacing and quality limits (docs/optimisation-standard.md)
python3 tools/qa_separation.py          # ExtraBold keeps parts apart and counters open (every glyph, 8-72px); runs in build_all
fontbakery check-universal build/var/ArbuxSans*.ttf   # one family at a time: a mixed run fails on the family names
```

These are the main commands. Every check, and what runs on a pull request: [docs/checks.md](docs/checks.md).

## Licence

SIL Open Font License 1.1, see `OFL.txt`. It sits alongside MPL-licensed code without conflict, since the fonts are
separate files.
