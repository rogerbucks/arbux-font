# SignWriting and Duployan shorthand
Two scripts drawn on 2026-12-26, 815 signs, both **for review**. SignWriting needs people who write a sign language with it, Duployan needs a specialist in shorthand. The columns are those of `docs/overseas-scripts.md`.

Both scripts place their signs by position, and the previews show only part of that:

| | Works | Doesn't work yet |
|---|---|---|
| SignWriting | Every sign, upright. The parts of a face sit on the head typed before them | Turning and filling a sign: the 5 fill codes and 15 rotation codes show as small labels, F2 to R16. Placing signs above and beside one another: Unicode leaves that to other software |
| Duployan | Every letter, side by side, standing on the line. The double mark crosses the letter before it | Joining letters into one stroke, and turning circles to fit. The four overlap and step codes are invisible and do nothing. The code for a thick stroke shows as a small label |

- Drawings: `tools/signs/signwriting.txt` and `tools/signs/duployan.txt`, read by `tools/signs.py`. Descriptions: `docs/scripts/`. Checks: `tools/qa_signs.py`, as for `ancient-signs.md`.
- Nothing is copied: the published fonts (Noto Sans SignWriting and Noto Sans Duployan) were looked at and measured. In both scripts the shapes themselves are fixed by the standard, so any two fonts look alike.
- Both pass the checks for every sign being there and for room. In bold, all of Duployan and 659 of 672 SignWriting signs keep their holes open.
- The zoom check finds small notches where strokes meet: 140 SignWriting signs and 2 Duployan letters.
- Font Bakery: the long preview name fails on both. Its look-up of names already in use could not run here.

| Script | Characters | Matching with the published signs | Known weak spots |
|---|---|---|---|
| SignWriting, 2026-12-26 | 672 | matching: own sign nearest for 601 of 672, **not passed** (just under 90%) | Most misses are the same arrow in another size. U+1D8BD and U+1DA66 are crowded in bold. No turning, filling or two-dimensional placing |
| Duployan, 2026-12-26 | 147, with 4 invisible codes | matching: own sign nearest for 88 of 105, **not passed** | Circles and lines that differ only in size, and marks that differ only in height, look alike when compared one by one. 38 letters could not be compared this way. Letters don't join |
