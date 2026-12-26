# SignWriting and Duployan shorthand
Two scripts drawn on 2026-12-26, 815 signs, both **for review**. SignWriting needs people who write a sign language with it, Duployan needs a specialist in shorthand. The columns are those of `docs/overseas-scripts.md`.

Both scripts place their signs by position. How much of that the previews do:

| | Works | Doesn't work yet |
|---|---|---|
| SignWriting | Every sign, upright. The parts of a face sit on the head typed before them | Turning and filling a sign: the 5 fill codes and 15 rotation codes show as small labels, F2 to R16. Placing signs above and beside one another: Unicode leaves that to other software |
| Duployan | The letters of a word join into one line, each beginning where the last one ended. Circles, hooks and small quarter arcs turn to fit: a circle lies outside a corner and inside a curve. The overlap codes cross two letters, the step codes move the next one up or down, the thick letter code makes the letter before it thick, and the secant affixes cross the letter before them | A long word that runs far to the left or right can come close to its neighbour: the font looks at three letters to make room. Two hooks (i, e) that would close into a circle stay apart. High and low affixes stand after the word, not over or under a chosen letter. Shorthand's own abbreviations and freehand slants are up to the writer |

- Drawings: `tools/signs/signwriting.txt` and `tools/signs/duployan.txt`, read by `tools/signs.py`. Descriptions: `docs/scripts/`. Checks: `tools/qa_signs.py`, as for `ancient-signs.md`.
- Nothing is copied: the published fonts (Noto Sans SignWriting and Noto Sans Duployan) were looked at and measured. In both scripts the shapes themselves are fixed by the standard, so any two fonts look alike.
- Both pass the checks for every sign being there and for room. In bold, all of Duployan and 659 of 672 SignWriting signs keep their holes open.
- Duployan is compared with the Noto font of today, not with the one from 2020 in the system package: that one prints small arrows beside the letters and doesn't join them. Letters that have one shape in two sizes, such as the four circles, count as told apart when ours differ in size the same way round.
- The zoom check finds small notches where strokes meet: 140 SignWriting signs and 2 Duployan letters.
- Font Bakery: the long preview name fails on both. Its look-up of names already in use could not run here.

| Script | Characters | Matching with the published signs | Known weak spots |
|---|---|---|---|
| SignWriting, 2026-12-26 | 672 | matching: own sign nearest for 601 of 672, **not passed** (just under 90%) | Most misses are the same arrow in another size. U+1D8BD and U+1DA66 are crowded in bold. No turning, filling or two-dimensional placing |
| Duployan, 2026-12-26 | 147, with 4 invisible codes | matching: own sign nearest for 129 of 143 | The secant affixes show the letter they cross as dots, larger than in the published font. Circles are larger against the lines than published, so that they stay open in small text |
