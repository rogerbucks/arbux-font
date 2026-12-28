# Optimisation standard

Every major build must keep the Arbux fonts small and quick to load without changing how they look or losing any
character, weight or feature. Roger approved this standard on 22 December 2026.

**A major build** is any build that will be released, embedded in an app or theme, or sent for review, and any build that
adds characters, weights or sizes. `tools/build_all.py` runs the check at the end, so a full build always includes it.

**The main target is a zooming app.** The main output is one variable font per family and style, covering every weight and
every size from 5 to 72 px. Single-weight files are a separate output.

## Steps

| # | Step | Why | Quality |
|---|---|---|---|
| 1 | Set each side bearing to the glyph's stored left edge (`glyf` xMin), in every master | A mismatch pushes letters to the right | Corrects a fault |
| 2 | Work out weight and size changes from unrounded drawings | Rounding each master first adds thousands of tiny, useless changes | Visually identical |
| 3 | Drop curve points that their neighbours already imply, if they do so in every master | Less to store and draw | Visually identical |
| 4 | Store each repeated shape once and reuse it (é uses e plus its accent) | Most outline pieces are copies | Visually identical |
| 5 | Remove glyph names from WOFF2 files only | Browsers don't use them. Desktop TTFs keep them | Lossless |
| 6 | Split each variable web font into everyday characters and groups such as Symbols, Greek and Cyrillic (`tools/webfonts.py`) | A page loads only the groups it uses | Lossless |

## Pass limits

`tools/qa_optimise.py` checks the eight variable fonts (Easy Read, made from Sans, has the same limits) and fails the build if any rule is broken.

| Rule | Limit |
|---|---|
| 1. WOFF2 size | Everyday file at or below `LIMIT_KB`, each group's file at or below `PART_LIMIT_KB`, and together they hold every character of the TTF |
| 2. Side spacing | No glyph with a side bearing that differs from its stored left edge |
| 3. Rounding noise | At most 60 combined weight-and-size changes of 1/1000 em or less per character |
| 4. Outline points | At most 35 stored per everyday character (30 before the flat bold ends), and 48 across the whole font, because script, black-letter and picture symbols need more points than letters |
| 5. Repeated shapes | At most 10% of stored outline pieces. A piece counts only if it also changes the same way with weight and size |
| 6. Glyph names | None in WOFF2 |
| 7. Same letters before and after slimming | Same characters. No width or shaping differences. Outlines within 5/1000 em |

Rule 7 compares each font with the copy saved just before slimming in `build/var/unslimmed/`. At 16 px, 5/1000 em is
0.08 of a pixel.

Font Bakery must also report no failures on the slimmed files.

## When a font grows

- Explain any WOFF2 growth of more than 5% since the last major build in the commit message.
- Raise a size limit only when new characters or designs need the space, and give the reason in the same commit.
- If a slimmed font fails rule 7, fix the slimming. Until then, use the unslimmed font with step 1 applied.

## Never remove to save space

- The tiny-text design (the optical size axis). Roger confirmed on 22 December 2026 that it stays.
- Characters, weights, kerning or typesetting features.

## Running it

```sh
python3 tools/qa_optimise.py            # every character at 14 weight, size and grade settings, about 5 minutes
python3 tools/qa_optimise.py --step 5   # quicker look: every 5th character
```
