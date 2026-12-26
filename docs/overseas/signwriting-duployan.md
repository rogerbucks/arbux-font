# SignWriting and Duployan shorthand
Two scripts drawn on 2026-12-26, 815 signs, both **for review**. SignWriting needs people who write a sign language with it, Duployan needs a specialist in shorthand. The columns are those of `docs/overseas-scripts.md`.

Both scripts place their signs by position. How much of that the previews do:

| | Works | Doesn't work yet |
|---|---|---|
| SignWriting | Every fill and every turn that a sign has, 36,723 forms beside the 672 upright signs: type the sign, then its fill code, then its turn code. The parts of a face sit on the head typed before them | Placing signs above and beside one another. Unicode has no code for a position, so no font can do it: that takes SignWriting software, which can use this font for its signs |
| Duployan | The letters of a word join into one line, each beginning where the last one ended. Circles, hooks and small quarter arcs turn to fit: a circle lies outside a corner and inside a curve. The overlap codes cross two letters, the step codes move the next one up or down, the thick letter code makes the letter before it thick, and the secant affixes cross the letter before them | A long word that runs far to the left or right can come close to its neighbour: the font looks at three letters to make room. Two hooks (i, e) that would close into a circle stay apart. High and low affixes stand after the word, not over or under a chosen letter. Shorthand's own abbreviations and freehand slants are up to the writer |

- Drawings: `tools/signs/signwriting.txt` and `tools/signs/duployan.txt`, read by `tools/signs.py`. Descriptions: `docs/scripts/`. Checks: `tools/qa_signs.py`, as for `ancient-signs.md`.
- Nothing is copied: the published fonts (Noto Sans SignWriting and Noto Sans Duployan) were looked at and measured. In both scripts the shapes themselves are fixed by the standard, so any two fonts look alike.
- Both pass the checks for every sign being there and for room. In bold, all of Duployan and 659 of 672 SignWriting signs keep their holes open.
- Duployan is compared with the Noto font of today, not with the one from 2020 in the system package: that one prints small arrows beside the letters and doesn't join them. Letters that have one shape in two sizes, such as the four circles, count as told apart when ours differ in size the same way round.
- SignWriting is compared with the Noto font of today as well: the one from 2020 differs in some signs. `tools/qa_signs.py` types every fill and turn and asks for one sign of its own each time. 32 forms are the same picture as an earlier one, such as a line turned upside down; the published font repeats them too.
- The turned signs are copies of drawn ones, so they add little to the file: 451 KB for the web. `tools/signs/turns-signwriting.txt` lists the fills and turns that exist, `tools/signwriting.py` says how they are made.
- The zoom check finds small notches where strokes meet: 1,175 of the 3,804 SignWriting drawings, most of them fills, and 2 Duployan letters.
- Font Bakery: the long preview name fails on both. Its look-up of names already in use could not run here.

| Script | Characters | Matching with the published signs | Known weak spots |
|---|---|---|---|
| SignWriting, 2026-12-26 | 672, in 36,723 more forms | matching: own sign nearest for 612 of 672 | Most misses are the same arrow in another size. U+1D8BD and U+1DA66 are crowded in bold. No two-dimensional placing |
| Duployan, 2026-12-26 | 147, with 4 invisible codes | matching: own sign nearest for 129 of 143 | The secant affixes show the letter they cross as dots, larger than in the published font. Circles are larger against the lines than published, so that they stay open in small text |
