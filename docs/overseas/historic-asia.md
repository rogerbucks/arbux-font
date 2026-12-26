# Historic scripts of South, South-east, Central and East Asia
Drawn 2026-12-26. All are **for review**: these need a specialist, because few or no people grow up reading them.
How the checks work: `docs/overseas-scripts.md`. What each character must look like: `docs/scripts/<name>.txt`.

- Checks 1 (complete), 3 (shape) and 4 (real text) pass for all, except where the table says so.
- Nearly all have one published font to compare with. Check 2 then has a fixed limit of 48 letters per 1,000, and check 3 says little.
- Check 4 lets vowel signs touch their letter where the script joins them on purpose.
- In most of these scripts a consonant after the joining sign stands small under the one before it (`stack` in `tools/alphabet.py`).
- The names the scripts call themselves (`GALLERY` in the modules) come from memory. Ask the specialist.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px | Known weak spots |
|---|---|---|---|
| Ahom | 65 | 40, 60, 60 | r before a letter wraps round it; kha+r, pha+r and the second form of ta+ja are not drawn. A tall ring above can touch that r on narrow letters |
| Bhaiksuki | 97 | 12, 25, 37 | Second letters stand small below, not joined. Special forms of ka, ga and pa with some vowels are not drawn. ExtraBold closes a gap in nine dense forms; 20 small helper forms show a dent zoomed in |
| Brahmi | 115 | 32, 21, 21 | Vowel signs grow out of each letter's own stroke. Second letters stand small below. In ExtraBold the second bar of ai and au can run into the bar of ka. The lotus is simplified |
| Dives Akuru | 72 | 0, 0, 0 | **23 characters are in no published font** (10 letters, 3 signs, the digits; listed in the description file) and were drawn from related scripts. Checks 2 and 3 leave 21 of them out. The sign ai is drawn as two e signs, unlike the published font. Joined letters show a plus |
| Dogra | 60 | 0, 0, 0 | Joined: ksa, jna, tra, shra and three more; others show the vowel-killing sign. va can look like ba in ExtraBold |
| Grantha | 85 | 0, 0, 0 | Special joined shapes such as tra are not drawn: the ordinary letter with the r sign stands there. ExtraBold: the raised 5 and ka close a loop |
| Kaithi | 68 | 19, 19, 19 | Half letters for 20 consonants, r above and r below are drawn. ka+ka and five other joined pairs, and half ka and pha, are not |
| Kawi | 87 | 14, 14, 14 | U+11F5A (three dots above) is in no published font: drawn from its name. r does not wrap round its letter, and six second letters stand small below where print has a tall form at the right. Nine letters have their own low shape |
| Kharoshthi | 68 | 36, 36, 36 | Right to left. 20 joined groups and 14 letters with a vowel have their own shape; others show a small cross. The ring U+10A51 is nearly closed in ExtraBold |
| Khitan Small Script | 472 of 477 | 23, 13, 6 | **5 of 477 characters are missing** (U+18CD6 to U+18CDA): no picture of them found. In real text 2 to 7 signs share one square; here they stand one after another. Check 3 finds the right sign for all, but 92 of 470 have another number of parts or gaps than the one, brush-style, published font |
| Khojki | 65 | 216, 226, 265 | Only r joins (a stroke below); other pairs show the joining sign. The two published fonts differ a lot, so matching says little |
| Khudawadi | 69 | 0, 18, 18 | None found. The script has no joined letters |
| Mahajani | 39 | 0, 0, 0 | None found |
| Makasar | 25 | 48, 48, 48 | ma has a very small triangle in ExtraBold. Matching sits exactly on the limit |
| Marchen | 68 | 312, 344, 281 | Check 2 **not passed**: the published font is almost bold with square corners. Set side by side the letters agree. Low wa, ra and u stand under the letter instead of joining its stem |
| Modi | 79 | 32, 32, 48 | Letters hang from a line along the word. r above and below are drawn; half letters, ksa and the special shapes with aa, u and uu are not |
| Multani | 38 | 0, 0, 0 | None found |
| Nandinagari | 65 | 0, 0, 0 | Half letters, ksa and jna are not drawn: stacks stand there. After letters with a short top line the sign aa does not reach the line. Five small forms show a dent zoomed in |
| Nushu | 397 | 40, 23, 25 | ExtraBold looks uneven: the densest signs barely gain weight. U+1B209 is as close to U+1B219, which differs in one small part |
| Phags-pa | 56 | 232, 161, 143 | Check 2 **not passed**: near twins such as i and na. Set side by side the letters agree. Turned a quarter, as fonts store it, so the app must set it in columns; the joined forms are drawn |
| Sharada | 104 | 14, 14, 14 | **U+11B60 and U+11B67 are in no published font**, and only rough pictures exist of U+11B61 to U+11B66. About 100 special joined shapes are not drawn: stacks stand there, and nine of them are dense in bold |
| Siddham | 92 | 54, 40, 54 | Second letters stand small below, not fused as in print; dense ones nearly fill in ExtraBold (20 zoom faults left). Special vowel forms are not drawn. Description: three forms differ in Regular, two of them only because the published font shows a dotted circle |
| Soyombo | 83 | 250, 196, 196 | Check 2 and the description check **not passed**: vowel signs include a piece of stem, and the three national symbols and two end marks are simpler than in print. Second letters hang small on the stem. ExtraBold is dense; 49 zoom faults left, on small and joined forms |
| Takri | 68 | 36, 0, 18 | Joined ya and ra are drawn; side ha and tra are not. The vowel pairs i/ii and o/au are close |
| Tirhuta | 82 | 16, 16, 16 | About 65 special joined shapes are not drawn: stacks stand there. 21 zoom faults left, on small second letters |
| Zanabazar Square | 72 | 0, 0, 0 | Second letters are smaller than in print. First ra stands on its letter, except on four wide ones. 14 zoom faults left, on small forms |

## Description files with hand corrections
`tools/make_description.py` measures the published fonts. Some facts in these files were set by hand, because the published font lacks the character, shows a dotted circle
with it, or joins it in another way: Brahmi, Bhaiksuki, Dives Akuru, Khitan (U+18CFF), Sharada (U+11B60 to U+11B67), Tirhuta (U+114BB, 114BC, 114BE). Running the tool again
overwrites them, so compare with git before you keep a new file. For those characters the description check is not independent evidence.

Published fonts to compare with: `tools/get_trusted.sh noto-sans-brahmi brahmi noto-sans-bhaiksuki bhaiksuki noto-serif-makasar makasar` and so on, with the names under `trusted` in each module's `QA`.
Font Bakery: only the known preview faults (long names, `descent` for five scripts with little below the line, PANOSE for Khitan, a name lookup that needs a network this build lacks).
