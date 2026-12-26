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
| Ahom, 2026-12-26 | 65 | matching: 40, 60, 60 | r before a letter wraps round it; kha+r, pha+r and the second form of ta+ja are not drawn. A tall ring above can touch that r on narrow letters. Some forms differ from the description file |
| Bhaiksuki, 2026-12-26 | 97 | matching: 12, 25, 37 | Second letters stand small below, not joined. Special forms of ka, ga and pa with some vowels are not drawn. ExtraBold closes a gap in nine dense forms; 20 small helper forms show a dent zoomed in. Some forms differ from the description file. 20 zoom faults left |
| Brahmi, 2026-12-26 | 115 | matching: 32, 21, 21 | Vowel signs grow out of each letter's own stroke. Second letters stand small below. In ExtraBold the second bar of ai and au can run into the bar of ka. The lotus is simplified. 1 zoom fault left |
| Dives Akuru, 2026-12-26 | 72 | matching: 0, 0, 0 | 23 characters are in no published font (10 letters, 3 signs, the digits; listed in the description file). They are drawn from their pictures in the Unicode chart, and checks 2 and 3 leave 21 of them out. The sign ai is drawn as two e signs, unlike the published font. Joined letters show a plus. Some forms differ from the description file |
| Dogra, 2026-12-26 | 60 | matching: 0, 0, 0 | Joined: ksa, jna, tra, shra and three more; others show the vowel-killing sign. va can look like ba in ExtraBold. 4 zoom faults left |
| Grantha, 2026-12-26 | 85 | matching: 0, 0, 0 | Special joined shapes such as tra are not drawn: the ordinary letter with the r sign stands there. ExtraBold: the raised 5 and ka close a loop. Some forms differ from the description file. 9 zoom faults left |
| Kaithi, 2026-12-26 | 68 | matching: 19, 19, 19 | Half letters for 20 consonants, r above and r below are drawn. ka+ka and five other joined pairs, and half ka and pha, are not. 8 zoom faults left |
| Kawi, 2026-12-26 | 87 | matching: 14, 14, 14 | U+11F5A (three dots above) is in no published font: drawn from its name. r does not wrap round its letter, and six second letters stand small below where print has a tall form at the right. Nine letters have their own low shape. Some forms differ from the description file |
| Kharoshthi, 2026-12-26 | 68 | matching: 36, 36, 36 | Right to left. 20 joined groups and 14 letters with a vowel have their own shape; others show a small cross. The ring U+10A51 is nearly closed in ExtraBold. Some forms differ from the description file. 1 zoom fault left |
| Jurchen, 2026-12-26 | 965 | matching: 55 of 714 nearest, **not passed** | The published fonts are scans of handwritten books, so matching says little. The 914 characters and 51 radicals were all compared by eye with the Unicode chart, which decides where it differs from the books. 200 characters are in the chart only |
| Khitan Small Script, 2026-12-26 | 477 | matching: 23, 13, 6 | U+18CD6 to U+18CDA are in no published font and are drawn from the Unicode chart. In real text 2 to 7 signs share one square; here they stand one after another. Check 3 finds the right sign for all others, but 92 of 470 have another number of parts or gaps than the one, brush-style, published font. Some forms differ from the description file |
| Khojki, 2026-12-26 | 65 | matching: 216, 226, 265 | Only r joins (a stroke below); other pairs show the joining sign. The two published fonts differ a lot, so matching says little |
| Khudawadi, 2026-12-26 | 69 | matching: 0, 18, 18 | None found. The script has no joined letters |
| Mahajani, 2026-12-26 | 39 | matching: 0, 0, 0 | None found |
| Makasar, 2026-12-26 | 25 | matching: 48, 48, 48 | ma has a very small triangle in ExtraBold. Matching sits exactly on the limit |
| Marchen, 2026-12-26 | 68 | matching: 312, 344, 281, **not passed** | The published font is almost bold with square corners. Set side by side the letters agree. Low wa, ra and u stand under the letter instead of joining its stem. Some forms differ from the description file |
| Modi, 2026-12-26 | 79 | matching: 32, 32, 48 | Letters hang from a line along the word. r above and below are drawn; half letters, ksa and the special shapes with aa, u and uu are not. Some forms differ from the description file |
| Multani, 2026-12-26 | 38 | matching: 0, 0, 0 | None found |
| Nandinagari, 2026-12-26 | 65 | matching: 0, 0, 0 | Half letters, ksa and jna are not drawn: stacks stand there. After letters with a short top line the sign aa does not reach the line. Five small forms show a dent zoomed in. Some forms differ from the description file. 5 zoom faults left |
| Nushu, 2026-12-26 | 397 | matching: 40, 23, 25 | ExtraBold looks uneven: the densest signs barely gain weight. U+1B209 is as close to U+1B219, which differs in one small part |
| Phags-pa, 2026-12-26 | 56 | matching: 232, 161, 143, **not passed** | Near twins such as i and na. Set side by side the letters agree. Turned a quarter, as fonts store it, so the app must set it in columns; the joined forms are drawn |
| Sharada, 2026-12-26 | 104 | matching: 14, 14, 14 | U+11B60 to U+11B67 are in no published font and are drawn from the Unicode chart. About 100 special joined shapes are not drawn: stacks stand there, and nine of them are dense in bold. 9 zoom faults left |
| Siddham, 2026-12-26 | 92 | matching: 54, 40, 54 | Second letters stand small below, not fused as in print; dense ones nearly fill in ExtraBold (20 zoom faults left). Special vowel forms are not drawn. Description: three forms differ in Regular, two of them only because the published font shows a dotted circle. Some forms differ from the description file |
| Soyombo, 2026-12-26 | 83 | matching: 250, 196, 196, **not passed** | Some forms differ from the description file. Vowel signs include a piece of stem, and the three national symbols and two end marks are simpler than in print. Second letters hang small on the stem. ExtraBold is dense; 49 zoom faults left, on small and joined forms |
| Takri, 2026-12-26 | 68 | matching: 36, 0, 18 | Joined ya and ra are drawn; side ha and tra are not. The vowel pairs i/ii and o/au are close |
| Small Seal, 2026-12-26 | 11,328 | matching: 77% nearest to its own picture in the Unicode chart, 88% in the first five, **not passed** | No published font has these codes yet, so the chart is the only thing to compare with. About 2,000 building blocks are drawn by hand; a program puts the characters together from them. Every combined character was looked at beside the chart, and about 6,500 were put right by hand. The chart also shows forms from other editions of the dictionary; ours follows the first one. Neighbouring parts touch in some characters where the chart leaves a gap. ExtraBold: 339 lose a small gap, 71 of them more than a third. Zoom: 3,287 show a small dent, mostly where two strokes or parts meet; **not passed**. One drawing for every text size, because four would make a 44 MB file |
| Tangut, 2026-12-26 | 7,061 | matching: 82% nearest, 91% in the first five, **not passed** | 883 components drawn by hand; a program puts 6,178 characters together from them, in boxes measured on the published font. Many characters differ from a neighbour in one stroke. 147 are in no font we compare with. In ExtraBold 68 lose a small gap |
| Tirhuta, 2026-12-26 | 82 | matching: 16, 16, 16 | About 65 special joined shapes are not drawn: stacks stand there. 21 zoom faults left, on small second letters |
| Zanabazar Square, 2026-12-26 | 72 | matching: 0, 0, 0 | Second letters are smaller than in print. First ra stands on its letter, except on four wide ones. 14 zoom faults left, on small forms |

## Description files with hand corrections
`tools/make_description.py` measures the published fonts. Some facts in these files were set by hand, because the published font lacks the character, shows a dotted circle
with it, or joins it in another way: Brahmi, Bhaiksuki, Dives Akuru, Khitan (U+18CFF), Sharada (U+11B60 to U+11B67), Tirhuta (U+114BB, 114BC, 114BE). Running the tool again
overwrites them, so compare with git before you keep a new file. For those characters the description check is not independent evidence.

## Tangut and Jurchen
Drawings: `tools/signs/tangut_parts.txt` (components), `tangut_a.txt`, `tangut_b.txt`, `jurchen.txt`. Edit a component and every character that uses it changes. Check with `tools/qa_signs.py`. The Tangut build takes about 8 minutes.

## Small Seal
Drawings: `tools/signs/seal_parts.txt` (building blocks and characters that are one block), `seal_a.txt` to `seal_c.txt` (characters put together from them). Edit a block and every character that uses it changes. Check with `tools/qa_signs.py seal`. The build takes about 7 minutes.
The words in `docs/scripts/seal.txt` start with the modern Chinese character. "In its modern form left A and right B" describes that modern character: the seal form can differ.

Published fonts to compare with: `tools/get_trusted.sh noto-sans-brahmi brahmi noto-sans-bhaiksuki bhaiksuki noto-serif-makasar makasar` and so on, with the names under `trusted` in each module's `QA`.
Font Bakery: only the known preview faults (long names, `descent` for five scripts with little below the line, PANOSE for Khitan, a name lookup that needs a network this build lacks).
