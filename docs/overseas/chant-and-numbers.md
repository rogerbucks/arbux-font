# Chant music and old numbers
Seven small sets drawn on 2026-12-26, 607 signs, all **for review**: chant signs need a specialist in church music, the numbers a specialist in old accounts. The columns are those of `docs/overseas-scripts.md`.

- Drawings: `tools/signs/<name>.txt`, read by `tools/signs.py`. Descriptions: `docs/scripts/`. Checks: `tools/qa_signs.py`, as for `ancient-signs.md`.
- Nothing is copied: every sign was drawn beside the Unicode 18 chart, and then looked at beside a published font where there is one (Noto).
- All seven pass the checks for every sign being there and for room. In bold, 598 of 607 signs keep every hole open; the nine others are Byzantine.
- Since 2026-12-27 Znamenny, Byzantine and both Siyaqs are compared with Unicode's own chart (`chart` in a script's `QA`, read by `tools/sign_charts.py`) by the direction and order of the strokes (`by_strokes`).
  The published fonts draw some of these signs differently from the chart, and with very thin and very thick parts. About 60 Byzantine signs and a few of each other set were redrawn at the same time.
  With the older pixel comparison against the chart, 81 to 90% are nearest to their own sign, so the change of method helped as well as the redrawing.

| Script | Characters | Matching with the published signs | Known weak spots |
|---|---|---|---|
| Znamenny, 2026-12-27 | 185 | matching: passed, own sign nearest for 167 of 185 against the Unicode chart | Thick dots stand clear of the strokes, where the published font lets them touch. 18 marks are the same shape in another place. Several marks on one sign can overlap |
| Byzantine Music, 2026-12-27 | 246 | matching: passed, own sign nearest for 228 of 246 against the Unicode chart | U+1D045, U+1D079 and U+1D07B are crowded in bold. Signs stand side by side: placing them above one another is left to music software |
| Indic Siyaq, 2026-12-27 | 68 | matching: passed, own sign nearest for 67 of 68 against the Unicode chart | The heads on the long lines are drawn larger than usual, so that they can be read |
| Ottoman Siyaq, 2026-12-27 | 61 | matching: passed, own sign nearest for 57 of 61 against the Unicode chart | The forms of the Unicode chart. The published font has other forms for 5, 8 and U+1ED2F |
| Coptic Numbers, 2026-12-26 | 28 | matching: passed | The stroke below for thousands stands under one number, not under a whole group |
| Indic Numbers, 2026-12-26 | 10 | matching: passed | None known |
| Chinese Marks, 2026-12-26 | 9 | Not compared: no published font that could be fetched has them | The two Vietnamese reading marks need a Chinese character before them, and this preview holds none: they sit right only when the marks and the characters come from one font |
