# Japanese, Bopomofo and Chinese
All **for review**: they wait for native readers. How the checks work: `../overseas-scripts.md`.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px | Known weak spots |
|---|---|---|---|
| Kana, 2026-12-26 | 549 | reading: 26, 13, 13 (22, 16, 14) | All checks pass. ビ and ピ are the pair mixed up most at 12px |
| Bopomofo, 2026-12-26 | 80 | matching: passed | Check 3, shapes, **not passed**: ㄏ and ㄛ, which the published fonts themselves draw differently. The small rings of the Minnan letters nearly close in bold |
| Chinese 1, 2026-12-26 | 5,009 | reading: 90, 24, 18 (37, 18, 18), **not passed** | Small text trails the trusted fonts; at 40px it is level. Check 3, shapes, **not passed**. Bold is dense where a character has many strokes |
| Chinese 2, 2026-12-26 | 5,260 | none: no word list uses mainly these characters | Check 3, shapes, **not passed**. The most crowded traditional characters close up in bold |
| Chinese 3, 2026-12-26 | 5,361 | none: no word list uses these characters | Check 3, shapes, **not passed**. Rare characters, looked at less than Chinese 1 and 2 |
| Chinese 4, 2026-12-26 | 5,362 | none: no word list uses these characters | Check 3, shapes, **not passed**. 16 characters are in no published font we can reach, so their parts stand where we think best |
| Chinese 5, 2026-12-26 | 6,592 | none: no word list uses these characters | Check 3, shapes, **not passed**. Extension A: 10 characters are in no published font we can reach |
| Old Kana, 2026-12-26 | 285 | matching: 11, 0, 0, passed (one trusted font) | All checks pass. The brush's thick and thin is left out, so tight loops close in bold |
| Chinese signs, 2026-12-26 | 1,238 | matching: 469, 403, 387, **not passed** (one trusted font) | Everything inside a ring is matched by its ring first. Half-size signs crowd in bold. The figures and letters in units are narrow |

## Kana: 549 characters
Hiragana and katakana with the voiced, small, half-width and Ainu letters, ringed and squared words, the punctuation of Japanese and Chinese,
and the forms for vertical text. Every letter fills a square of one em, drawn as centre lines (`tools/kana_shapes.py`, `tools/square.py`).

| Check | Result |
|---|---|
| 1 Complete | 327 of 327. Seven old letters (1B123 to 1B128, 1B168) are in no published font we can reach, so they were drawn by eye from Unicode's own charts. The 13 tone letters of Minnan (1AFF0 to 1AFFE) and 1B120 were first drawn from their names; compared with the charts, all 14 were wrong and are redrawn. The 285 hentaigana (1B002 to 1B11E) have their own font, Old Kana |
| 2 Reading | Pass. Regular misreads 26, 13 and 13 letters per 1,000 at 12, 16 and 40px; the middle trusted font 22, 16 and 14 |
| 3 Shape | Pass: 11 letters stand out, 11 to 16 in the four trusted fonts. The marks of ご and ず now stand at the upper right, as in the published fonts, and や is more open |
| 4 Real text | Pass: 22,069 words and pairs |
| Strokes | Pass: every stroke is where a published font has it (see "Stroke by stroke" below) |
| Zoomed in | 72 letters accepted after looking: sharp corners in bold, and joints |

Weak spots: ヘ and へ look the same, as they do in every font. ビ and ピ, バ and パ are the pairs a recogniser mixes up most at 12px. The squared words are dense in bold.

## Old Kana: 285 characters
Hentaigana, the other ways to write a hiragana sound that schools dropped in 1900. They live on in family names, old books and shop signs. They are a font of
their own, so that a page of modern Japanese does not load them. Drawn as centre lines of one thickness (`tools/hentaigana_shapes.py`); a letter with more line in it is a little thinner.

| Check | Result |
|---|---|
| 1 Complete | 285 of 285 |
| 2 Matching | Pass. No text recogniser knows these letters, so each was matched with one published brush font: Regular 11, 0 and 0 mix-ups per 1,000 at 12, 16 and 40px. ExtraBold is weak: 105, 77 and 39 |
| 3 Shape | Pass, by the rule for a single trusted font: no letter looks more like another letter |
| 4 Real text | Pass |
| Strokes | Pass: every stroke is where the published font has it. Two letters (1B060, 1B102) had one out of place and are redrawn |
| Zoomed in | 85 accepted after looking: small notches where strokes cross at a narrow angle |

## Bopomofo: 80 characters
All letters for Mandarin, Minnan and Hakka, and two tone marks.

| Check | Result |
|---|---|
| 1 Complete | 77 of 77 |
| 2 Matching | Pass. No text recogniser reads Bopomofo, so letters are matched against trusted fonts |
| 3 Shape | **Not passed:** ㄏ and ㄛ stand out against 0 in the middle trusted font. The three published fonts place these two letters differently from one another |
| 4 Real text | Pass |
| Strokes | Pass |
| Zoomed in | 28 letters accepted after looking |

Weak spots: the small rings of the Minnan letters nearly close in bold.

## Stroke by stroke: the check for Japanese and Chinese
The other scripts are described by counting loops, separate pieces and heights. That says little here: whether two strokes touch is a matter of style, and the
published fonts differ from one another in it for nearly every character. The old count named 5,410 differences in Chinese 1 alone, and
hid the real faults among them. Since 2026-12-26 `tools/qa_strokes.py` compares the middle of every stroke with the published drawings of the same character,
both ways: a stroke of ours that they lack, and one of theirs that we lack. The published fonts are held against each other in the same way, and ours may have
no more misses than the middle one. A script asks for it with `strokes=True` in its `QA`.

It is the stricter check. It found faults that counting had missed: every figure 8 in the ringed numbers filled in solid, 將 without its upright, and shapes that wrap
round another one (門, 鹿, 見, 光, 瓜) and stopped short.

## Chinese: 5,009 + 5,260 characters and 1,238 signs
| Font | What is in it |
|---|---|
| Chinese 1 | The characters met most: level 1 of the Chinese standard GB 2312 and of the Japanese standard JIS X 0208 |
| Chinese 2 | The rest of both standards and of Big5 level 1, the everyday set of Taiwan. Most traditional forms are here |
| Chinese 3, 4 | The rest of the main block, 4E00 to 9FFF |
| Chinese 5 | Extension A, 3400 to 4DBF |
| Chinese signs | Ringed, squared and bracketed characters, units, months, days, hours, radicals, strokes, signs that describe a character, compatibility characters |

**How they are made.** About 980 parts are drawn by us as centre lines (`tools/han/parts*.txt`). A published list says which parts a character is made of
(`github.com/yi-bai/ids`, MIT licence, notice in `tools/han/LICENSE-ids.txt`). `tools/han_fit.py` measures where each part stands in three published fonts
(Noto Sans CJK for China and for Japan, WenQuanYi Micro Hei) and takes the average. No outline is copied. `tools/han_kit.py` turns the result into a font.
Six fonts, because one file with every character would be too large. Each has one drawing for all sizes, and the full range of weights.

**To redraw a character or a part:** change it in `tools/han/parts*.txt`, run `python3 tools/han_fit.py 1 <parts>` (and 2, signs), then build.

| Check | Chinese 1 | Chinese 2 | Signs |
|---|---|---|---|
| 1 Complete | 5,009 of 5,009 | 5,260 of 5,260 | 1,238 of 1,238 |
| 2 Reading | **Not passed.** Regular misreads 90, 24 and 18 per 1,000 at 12, 16 and 40px; the middle trusted font 37, 18 and 18 | No word list to read | **Not passed**, see the table above |
| 3 Shape | **Not passed.** 61 look more like another character than like themselves; trusted fonts 13, 17 and 45. Nearly all are pairs such as 増 and 增 or 抗 and 杭 | **Not passed.** 153; trusted fonts 44, 53 and 119 | Not used: one trusted font |
| 4 Real text | Pass | Pass | Pass |
| Description | **Not passed:** 5,410 differences in Regular, in the number of loops, pieces or height. Fonts differ in which strokes touch, so this test says little about Chinese | **Not passed:** 7,155 differences, the same reason | **Not passed:** 721 of them |
| Zoomed in | **Not passed.** 2,775 have small notches where strokes meet at a sharp corner | **Not passed.** 3,498, the same | **Not passed.** 559, the same. About 50 looked at, all readable |
| Font Bakery | Only the long preview name | Only the long preview name | Only the long preview name |

Every character of Chinese 1 and 2 was looked at once beside a trusted font, and those furthest from it a second time.

**Shapes that differ by country.** Unicode gives China, Taiwan, Japan and Korea one code for many characters that they write slightly differently, such as 骨 or 直.
Arbux has one form of each: the one nearest to the three measured fonts. A reader in one country will see some characters in the neighbour's form.

**The rare sets.** Chinese 3 and 4 are the rest of the main block of Unicode (4E00 to 9FFF), Chinese 5 is extension A (3400 to 4DBF). They hold names of people and places,
old texts and dialect words.

| Check | Chinese 3 | Chinese 4 | Chinese 5 |
|---|---|---|---|
| 1 Complete | 5,361 of 5,361 | 5,362 of 5,362 | 6,592 of 6,592 |
| 3 Shape | **Not passed.** 145 look more like another character than like themselves; trusted fonts 43, 25 and 181 | **Not passed.** 254; trusted fonts 75, 82 and 226 | **Not passed.** 91; the two trusted fonts that have the block 8 and 4 |
| 4 Real text | Pass | Pass | Pass |
| Description | **Not passed:** 6,815 differences in Regular, for the same reason as above | **Not passed:** 8,235 | **Not passed:** 10,866 |
| Zoomed in | **Not passed.** 3,253 have small notches where strokes meet | **Not passed.** 3,886 | **Not passed.** 4,515 |

The 330 characters of each rare set that stood furthest from the trusted fonts were looked at, and about 45 of them drawn again.

**Not drawn, by choice.** Roger decided on 2026-12-26 to stop at these 27,584 characters. The rarest ones, extension B and later (about 75,000), show in the device's own font.
