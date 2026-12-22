# Arbux design spec

The reference for every change to Arbux Sans, Arbux Mono and Arbux Micro. If the fonts and this page disagree, one of
them is wrong: fix it or ask Roger.

**Last updated:** 22 December 2026, against fonts at commit `2bdc87c`.

| Label | Meaning |
|---|---|
| ✅ **Roger** | Roger decided or asked for it. Only Roger changes it. |
| 💡 **Claude** | Claude's choice or advice. Roger hasn't confirmed it. |
| 🔄 **In progress** | Being built now, so not in the fonts at the commit above. |

## 1. Purpose

✅ **Roger:** a font that makes reading easy and stays readable at many zoom levels.

- **For:** general readers, dyslexic readers, low-vision readers and children, all in one family.
- **Main target:** a zooming app, where the same text can be tiny or huge.
- **Used on:** screens first (interfaces and long reading). Print is secondary.
- **Original:** not based on copyrighted fonts.

## 2. Priorities, in order

💡 **Claude: proposed order, not confirmed by Roger.** When two rules clash, the higher one wins.

| | Priority | In practice |
|---|---|---|
| 1 | 👁️ **Clear letters** | Each letter can be identified on its own |
| 2 | ↔️ **Even spacing** | Gaps look equal to the eye, not just to a ruler |
| 3 | 🔍 **Readable at every size** | Shapes and spacing adapt smoothly from tiny to large |
| 4 | 🙂 **Warm look** | Rounded and friendly |
| 5 | 📦 **Small files** | Smaller only if nothing visible changes |

*Example:* joining f and i looks tidy but removes the dot on the i, so clear letters win and the join goes off by default.

## 3. Letter shapes

| Rule | Decided by |
|---|---|
| Rounded, warm sans-serif with open shapes (direction "B Round") | ✅ Roger |
| I, l and 1 never look alike, nor do O and 0 | ✅ Roger |
| Sans 0 is plain and narrow. 8 is two stacked bowls. n has a smooth shoulder | ✅ Roger |
| The dot on i and j is large and high enough to see when the letter stands alone | ✅ Roger |
| Full stop, comma, colon, ! and ? have larger dots | ✅ Roger asked for the full stop; Claude matched the rest |
| Parts that should be separate stay separate, even in the heaviest weight: the holes in a and e stay open, and the lower loop of g stays clear of its upper part | ✅ Roger |
| ß is open, so it doesn't read as B | ✅ Roger flagged it; Claude redrew it |
| Italic leans about 9° with a few handwritten forms, such as a simpler a. It isn't full cursive | ✅ Roger |
| Strokes stay even, without strong thick and thin contrast | 💡 Claude |
| Mono 0 has a slash, for code | 💡 Claude |

**Optional shapes**, off by default:

| Switch | What it does | For |
|---|---|---|
| `ss01` | d gets a tail and q a flick, so b/d and p/q aren't mirror images | Dyslexic readers |
| `ss02` | Simpler, single-storey a | Children |
| 🔄 fi/fl join | Joins f to i or l. On by default in Sans today, moving to off (💡 Claude) | Display text |

`ss01` changes shapes only. It doesn't add spacing, although `research.md` says it does.

## 4. Weight

- ✅ **Roger:** the default is a light stroke. It is named Regular (400), so apps use it automatically.
- ✅ **Roger:** all styles, with a continuous weight range. It runs from 200 to 800.
- ✅ **Roger:** bold must not look loosely spaced. Bold letters are wider and sit closer together.
- 💡 **Claude:** watch thin strokes at small sizes, because the default is fairly light.

## 5. Spacing and size

✅ **Roger:** space by eye, using perceived gaps.
💡 **Claude:** too tight confuses letters, and too loose breaks words apart.

| Size on screen | Spacing | Shapes |
|---|---|---|
| **10px and below** | Wide and airy | Taller and slightly heavier as text shrinks to 5px |
| **10 to 16px** | Tightens gradually, by 2% of the text size per letter | Blend smoothly to normal |
| **16px and up** | Stays at the 16px setting | Normal |
| 🔄 **Above 28pt (about 37px)** | Slightly tighter again. ✅ Roger asked; final values pending | Normal |

- ✅ **Roger:** letters stay wide at every size, with strong kerning (pair-by-pair spacing).
- ✅ **Roger:** changes with zoom are gradual. Lines may re-wrap gently, never all at once.
- ✅ **Roger:** no grey bars in place of tiny text.
- ✅ **Roger:** word spaces are wide enough to separate numbers. Figures and accented letters get extra room.
- 🔄 ✅ **Roger:** a and d in "Reading" sit slightly closer. This was flagged twice, so check it at large sizes on every release.
- 🔄 ✅ **Roger approved:** fix a fault that draws many letters slightly too far right. Letters will shift a little at all sizes.

**Zooming apps** must set the optical size from *text size × zoom*, not text size alone. Use `web/arbux-zoom.js`.

**Tiny text:** ✅ Roger: keep the small-size design, because it will be used later. ✅ Roger also chose a minimum of 6pt (8px) on standard screens for Sans, plus **Arbux Micro**, a pixel font for
crisp small text. Use Micro at 8px or whole multiples only.

## 6. Recommended text settings

💡 **Claude: not confirmed by Roger, and not tested with readers.**

| Where | Size | Line height |
|---|---|---|
| Long reading | 18px | 1.6 |
| Notes and body text | 16px | 1.6 |
| Cards and interface | 14px | 1.5 |
| Smallest labels | 12px | 1.4 |

- **Column width:** up to about 34 times the text size, or roughly 65 characters.
- **Allow extra width:** at 16px, Arbux runs about 13% wider than the Mac system font, 8% wider than Inter and 16% wider
  than Helvetica (Sans, regular weight, one test paragraph).

## 7. Characters

- ✅ **Roger:** Latin with Western European accents, Greek, Cyrillic, and one-colour symbols such as arrows, ticks, stars,
  checkboxes and warnings. Later additions include Vietnamese and more Cyrillic languages.
- ✅ **Roger:** every character ThoughtKnot needs, listed in `thoughtknot-characters.md`.
- **Today:** 1,110 characters, the same set in every family.

## 8. Files and use

- ✅ **Roger:** variable TTF, OTF/TTF and WOFF2, under the SIL Open Font License.
- ✅ **Roger:** the variable fonts come first, because zooming needs them. Single-weight files are a separate, extra output.
- ✅ **Roger:** make the files smaller and faster in the same formats, with no visible change.
- 🔄 ✅ **Roger:** optimise the fonts at every major build, using the standard below. A trial cut the four
  main web fonts from 1,396 KB to 678 KB.
- ✅ **Roger:** in Obsidian, Arbux is **its own theme**, separate from the ThoughtKnot plug-in.
  This replaces the plan in `thoughtknot-integration.md`, and the note in `obsidian/README.md` that the plug-in
  carries its own copy of the fonts.

### Optimisation standard for every major build

✅ **Roger:** optimise the fonts with each major build. The steps, pass limits and size limits are in
[`optimisation-standard.md`](optimisation-standard.md), and `tools/qa_optimise.py` checks them. 🔄 Both files are being
added in a separate pull request.

In short: remove rounding noise, drop points the curve doesn't need, store repeated shapes once, remove internal names from
web files, and correct each letter's side spacing. Nothing visible may be lost. In particular, never remove the small-size
design to save space (✅ Roger).

## 9. What Arbux won't do

- 🚫 **Colour emoji.** The device supplies them. (✅ Roger chose one-colour symbols instead)
- 🚫 **Arabic, Hebrew, Chinese, Japanese or Korean.** The device's fonts take over. (💡 Claude)
- 🚫 **Trade clear letters for style or smaller files.** (💡 Claude, follows from section 2)

## 10. Checks before each release

💡 **Claude** chose the pass marks. ✅ **Roger** asked for the test page, for automated checks, and for the
separate-parts test.

| Check | How | Pass | At `2bdc87c` |
|---|---|---|---|
| Look-alike letters | `tools/qa_confusables.py`, run on Sans and on Mono | Every pair scores 0.25 or more | ❌ Sans: 3 results below. Mono: 11 below |
| Separate parts stay separate | Every character at each main size, at the heaviest weight (800). 🔄 Test being built | No gap closes and no enclosed space fills in. Sizes and limits pending | ❌ Roger found the lower loop of bold g touching its upper part, on the left |
| Font standards | Font Bakery `check-universal` | 0 failures | ✅ 0, reported by the build |
| Spacing by eye | Kerning page, plus "Reading", "Handgloves", "Dvořák" and "1,048" | Roger is happy | 🔄 Changes in progress |
| Optimisation | `tools/qa_optimise.py` | Meets `optimisation-standard.md` | 🔄 Being added to the build |
| All sizes and styles | Test page, 3pt to 72pt | Roger is happy | ⏳ Waiting for Roger |
| Symbols in sentences | Symbols next to real words, small and large | Roger is happy | ⏳ Page being made |

The look-alike failures are mostly in the heaviest weight:

- **Sans, at 11px:** a/e and 8/B at weight 800, and the bar | against l at weight 200.
- **Mono:** a/e, O/0, 8/B, 5/S and I/l at weight 800, I/l at weight 200, and I/1 at weight 400.

## 11. Waiting for Roger

1. Is the priority order in section 2 right?
2. Are the text sizes and line heights in section 6 right?
3. Do the symbols and ß look right?

## Where the exact numbers live

| Topic | File |
|---|---|
| Weights, optical sizes, tightening | `tools/build_var.py` |
| Letter widths, side spacing | `tools/build_caption.py`, `tools/build_weights_demo.py` |
| Roger's kerning corrections | `tools/kern_review.py` |
| Word spaces, room around figures and accents | `tools/build_preview.py` |
| Why these rules help reading | `docs/research.md` |

**Changing this spec:** update it in the same pull request as the font change, with the label for who decided.
