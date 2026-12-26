# Short results for the gallery
`tools/make_gallery.py` reads this table for scripts whose own file here uses another layout. The full results are in `japanese-chinese.md` and
`ethiopic-canadian-yi.md`. A script that already has a row like these in its own file doesn't belong here.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px (middle trusted font) | Known weak spots |
|---|---|---|---|
| Kana, 2026-12-26 | 542 | reading: 26, 15, 15 (22, 16, 14) | Check 1 is not complete: six very new old-style letters are missing, because no reachable font or chart shows them, and the 286 hentaigana are still to draw. Check 3 just misses, not passed: 14 letters stand out, against 13 in the middle trusted font. 45 of 512 forms differ from the description in Regular, none of them a wrong letter. ビ and ピ, バ and パ are mixed up most at 12px. The squared words are dense in bold |
| Bopomofo, 2026-12-26 | 80 | matching: passed | Check 3: four letters stand out, against 2, 2 and 6 in the trusted fonts. Six forms differ from the description: three reach a little lower, three close a small ring. The small rings of the Minnan letters nearly close in bold |
| Ethiopic, 2026-12-26 | 523 | reading: 4.9, 1.2, 3.2 (Noto Sans: 2.3, 0.3, 2.3) | In bold, እ is read as አ. The ቨ row sits close to the ሸ row in shape, so readers should look at it. ExtraBold: crowded signs look lighter than their neighbours |
| Canadian syllabics, 2026-12-26 | 726 | matching: 15, 21, 17 (one font) | Light: the dots beside a sign are thin at small sizes, 44 to 145 per 1,000 in the matching test. ExtraBold: 81 to 142 |
| Yi, 2026-12-26 | 1,220 | matching: 29, 11, 10 (one font) | ExtraBold: crowded signs look lighter than their neighbours, and 76 to 167 per 1,000 are matched wrongly. Nearly all differences in shape are the arc over a sign, which stands clear of it in ours |
