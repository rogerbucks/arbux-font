# Japanese, Bopomofo and Chinese
All **for review**: they wait for native readers. How the checks work: `../overseas-scripts.md`.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px | Known weak spots |
|---|---|---|---|
| Kana, 2026-12-26 | 549 | reading: 26, 13, 13 (22, 16, 14) | All checks pass. ビ and ピ are the pair mixed up most at 12px |
| Bopomofo, 2026-12-27 | 80 | matching: passed | All checks pass. ㄏ and ㄛ are drawn a little larger. The small rings of the Minnan letters nearly close in bold |
| Chinese 1, 2026-12-27 | 5,009 | reading: 54, 26, 20 (37, 18, 18), **not passed** | At 12px it trails the published fonts (29, 37, 47); from 16px it is close. Bold is dense where a character has many strokes |
| Chinese 2, 2026-12-27 | 5,260 | none: no word list uses mainly these characters | The most crowded traditional characters close up in bold |
| Chinese 3, 2026-12-27 | 5,361 | none: no word list uses these characters | Rare characters, looked at less than Chinese 1 and 2 |
| Chinese 4, 2026-12-27 | 5,362 | none: no word list uses these characters | 16 characters are in no published font we can reach, so their parts stand where we think best |
| Chinese 5, 2026-12-27 | 6,592 | none: no word list uses these characters | Extension A: 10 characters are in no published font we can reach |
| Chinese 6, 2026-12-28 | 8,544 | none: no word list uses these characters | Up to about 1 in 100 may have a fault. The most crowded characters fill in at the heaviest weights |
| Chinese 7, 2026-12-28 | 8,544 | none: no word list uses these characters | Up to about 1 in 100 may have a fault. The most crowded characters fill in at the heaviest weights |
| Chinese 8, 2026-12-28 | 8,544 | none: no word list uses these characters | Up to about 1 in 100 may have a fault. The most crowded characters fill in at the heaviest weights |
| Chinese 9, 2026-12-28 | 8,544 | none: no word list uses these characters | Up to about 1 in 100 may have a fault. The most crowded characters fill in at the heaviest weights |
| Chinese 10, 2026-12-28 | 8,544 | none: no word list uses these characters | Up to about 1 in 100 may have a fault. The most crowded characters fill in at the heaviest weights |
| Chinese 11, 2026-12-28 | 10,157 | none: no word list uses these characters | Up to about 1 in 100 may have a fault. The most crowded characters fill in at the heaviest weights |
| Chinese 12, 2026-12-28 | 8,637 | none: no word list uses these characters | Up to about 1 in 100 may have a fault. The most crowded characters fill in at the heaviest weights |
| Chinese 13, 2026-12-27 | 9,131 | none: no word list uses these characters | Up to about 1 in 100 may have a fault. The most crowded characters fill in at the heaviest weights |
| Chinese 14, 2026-12-28 | 4,298 | none: no word list uses these characters | Up to about 1 in 100 may have a fault. The most crowded characters fill in at the heaviest weights |
| Old Kana, 2026-12-26 | 285 | matching: 11, 0, 0, passed (one trusted font) | All checks pass. The brush's thick and thin is left out, so tight loops close in bold |
| Chinese signs, 2026-12-26 | 1,238 | matching: 378, 335, 291 (322, 314, 324) | Everything inside a ring is matched by its ring first, so the published fonts are mixed up as often. Half-size signs crowd in bold. The figures and letters in units are narrow |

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
| 3 Shape | Pass, since ㄏ and ㄛ were drawn a little larger on 2026-12-27 |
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

**Shapes that wrap round another one** need a form of their own, with a longer foot or lower legs: 門 in 間, 走 in 起, 鹿 in 麗. They stand in the parts files with a w
behind the name (門w), and `tools/han_fit.py` takes them by itself. A missing one shows as a foot that stops short.

**To redraw a character or a part:** change it in `tools/han/parts*.txt`, run `python3 tools/han_fit.py 1 <parts>` (and 2, signs), then build.

| Check | Chinese 1 | Chinese 2 | Signs |
|---|---|---|---|
| 1 Complete | 5,009 of 5,009 | 5,260 of 5,260 | 1,238 of 1,238 |
| 2 Reading | **Not passed.** Regular misreads 54, 26 and 20 per 1,000 at 12, 16 and 40px (59, 27 and 25 before the dots on top were made taller; 48, 21 and 17 with the thicker strokes of 2026-12-26); the middle trusted font 37, 18 and 18, and WenQuanYi 47, 18 and 18 | No word list to read | Pass, against three published fonts |
| 3 Shape | Pass: 13 look more like another character than like themselves; trusted fonts 12, 17 and 42 | Pass: 12 (it was 153, then 55); trusted fonts 45, 51 and 120 | Pass: 120 differ in loops or pieces from the published fonts, which differ from each other in 130, 8 and 120 |
| 4 Real text | Pass | Pass | Pass |
| Strokes | Pass: 2 have a stroke out of place; trusted fonts 1, 18 and 3 | Pass: 6; trusted fonts 3, 22 and 22 | Pass: 23, mostly raised reading marks, which are small in ours and full size in the published fonts |
| Zoomed in | **Not passed.** 800 have a tiny step where two strokes meet (it was 2,775) | **Not passed.** 1,311 (it was 3,498) | **Not passed.** 195 (it was 559) |
| Font Bakery | Only the long preview name | Only the long preview name | Only the long preview name |

Every character of Chinese 1 and 2 was looked at once beside a trusted font, and those furthest from it a second time.

**Shapes that differ by country.** Unicode gives China, Taiwan, Japan and Korea one code for many characters that they write slightly differently, such as 骨 or 直.
Since 2026-12-28 Chinese 1 to 5 hold these forms, and the font picks one by the language of the text. What is drawn, how, and what is not: `country-shapes.md`.

**The rare sets.** Chinese 3 and 4 are the rest of the main block of Unicode (4E00 to 9FFF), Chinese 5 is extension A (3400 to 4DBF). They hold names of people and places,
old texts and dialect words.

| Check | Chinese 3 | Chinese 4 | Chinese 5 |
|---|---|---|---|
| 1 Complete | 5,361 of 5,361 | 5,362 of 5,362 | 6,592 of 6,592 |
| 3 Shape | Pass: 33 look more like another character than like themselves (it was 145); trusted fonts 43, 27 and 177 | Pass: 60 (it was 254); trusted fonts 77, 82 and 228 | Pass: 5 (it was 91); the two trusted fonts that have the block, both by one maker, 8 and 4 |
| 4 Real text | Pass | Pass | Pass |
| Strokes | Pass: 4 have a stroke out of place; trusted fonts 0, 5 and 42 | Pass: 9; trusted fonts 0, 26 and 20 | Pass: 2 have a stroke out of place (it was 59, then 26); the two trusted fonts, both by one maker, 5 and 5 |
| Zoomed in | **Not passed.** 1,145 have a tiny step where two strokes meet (it was 3,253) | **Not passed.** 1,591 (it was 3,886) | **Not passed.** 1,791 (it was 4,515) |

The 330 characters of each rare set that stood furthest from the trusted fonts were looked at, and about 45 of them drawn again.

## The rarest Chinese: 74,943 characters
Roger asked for them on 2026-12-26. They stand in old books, names of people and places, and dialects. Hardly any published font has them, and no word list uses them.

| Font | What is in it | Characters | Drawn |
|---|---|---|---|
| Chinese 6 | Extension B, part 1 of 5 | 8,544 | yes |
| Chinese 7 to 10 | Extension B, parts 2 to 5 | 34,176 | yes |
| Chinese 11 | Extensions C, D and E | 10,157 | yes |
| Chinese 12 | Extensions F and I, and the compatibility supplement | 8,637 | yes |
| Chinese 13 | Extensions G and H | 9,131 | yes |
| Chinese 14 | Extension J | 4,298 | yes |

**How they are made.** As the other sets, but `tools/han_charts.py` measures where the parts stand in Unicode's own charts instead of in published fonts. The charts are
measured and looked at only; nothing is copied. Where a chart shows several national forms, ours follows the first.

**The close look.** Two checks compare every character with the chart. The first measures how far our strokes stand from the chart's; the second
finds strokes that are missing or too many. Everything the two named was looked at beside the chart, several thousand characters, and after each
round of repairs whatever they named anew. About 2,000 characters are now drawn whole, by hand: those that the list describes only roughly, and those where the
parts could not be placed well. Such a drawing stands in `tools/han/parts10.txt` under the character itself, or with an s behind it (甲s) where the character is also a
part of others and the two need different forms. Taken at random after
that: 1 of 160 was wrong in Chinese 9, 2 of 160 in Chinese 10, none of 280 in the other seven. So up to about 1 in 100 may still have a fault, and only a reader
of old Chinese can find those. The 600 where one part wraps under another (⿺) were looked at as well: 30 were wrong and are now drawn by hand. The compatibility characters (2F800 to 2FA1F) exist only because they differ a little from an everyday character, and 118 of 542 still had the everyday shape; they have their own now. About 1 chart picture in 200 hangs over the edge of its square. Ours stands in the middle, and the check (`seated` in `tools/qa_strokes.py`) moves the picture there before it compares.

**Two limits in `tools/han_fit.py`.** A dot (丶) may not be pulled out into a line, and a part may not be pressed flat. `python3 tools/han_dots.py <set>` then gives the
dots on roofs (宀, 亠, 穴) the height they have in the charts. Run it after every `han_fit.py`, because newly placed characters lose their dots.

| Check | Chinese 6 | Chinese 7 | Chinese 8 | Chinese 9 | Chinese 10 | Chinese 11 | Chinese 12 | Chinese 13 | Chinese 14 |
|---|---|---|---|---|---|---|---|---|---|
| 1 Complete | 8,544 of 8,544 | 8,544 of 8,544 | 8,544 of 8,544 | 8,544 of 8,544 | 8,544 of 8,544 | 10,157 of 10,157 | 8,637 of 8,637 | 9,131 of 9,131 | 4,298 of 4,298 |
| 3 Shape: look more like another character | Pass: 298 | Pass: 316 | Pass: 310 | Pass: 291 | Pass: 407 | Pass: 193 | Pass: 302 | Pass: 3 (it was 49) | Pass: 16 |
| 4 Real text | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| Strokes: differ from the chart | Pass: 18 | Pass: 38 | Pass: 18 | Pass: 36 | Pass: 73 | Pass: 47 | Pass: 80 | Pass: 79 | Pass: 27 |
| Zoomed in: tiny steps | **Not passed:** 2,382 | **Not passed:** 2,487 | **Not passed:** 3,093 | **Not passed:** 2,371 | **Not passed:** 3,787 | **Not passed:** 3,166 | **Not passed:** 2,601 | **Not passed:** 2,886 | **Not passed:** 1,433 |
| Darkness, English = 1 | 1.33 | 1.34 | 1.35 | 1.35 | 1.38 | 1.34 | 1.34 | 1.33 | 1.35 |

"Zoomed in" counts tiny steps where two strokes meet, which show only when enlarged about 15 times.

## Redrawn, 2026-12-27
Six fonts were gone over again: Chinese 1 to 5 and 13.
- **The upright of 彐** was too short in 230 characters (扫 灵 寻 急 侵): the published list writes it as コ with a bar above, so the bar stood apart. It is one part now.
  On 2026-12-28 the same was done for 584 characters of the rare sets 6 to 12 and 14, among them those with 臼 split in two (興 與 學). All were looked at beside Unicode's charts.
- **Wrong parts:** 真 where 眞 belongs (槇 鎭 巓), 日 where 囚 belongs (溫 榲 慍), and a few single characters. New parts stand in `tools/han/parts11.txt`.
- **Dots on top.** `tools/han_dots.py` had never been run on sets 1 to 5, so the dot of 宀 亠 立 言 was a short stub. It is as tall as in the published fonts now, in 1,133 characters,
  and what stands under it is 3% lower. For these sets the script does both. Run it once after `han_fit.py`, only on the characters that were fitted again.
- **Look-alikes.** `python3 tools/han_nudge.py <set> <characters>` moves the parts of a character a little towards its published drawing and away from the character it is mistaken for,
  and predicts both checks without a build. About 300 characters were moved this way and looked at.

## Stroke width, 2026-12-27
Chinese looked 1.43 to 1.60 times as dark as the English beside it, because crowded characters had nearly the full stroke. `CROWDED` in `tools/square.py` now
makes the stroke thinner the more line a character holds, about as much as Noto Sans SC does. Published Chinese measures 1.29 on this scale; ours is now 1.23 to 1.29, and 1.33 to 1.38 in the rare sets 6 to 14 (1.45 to 1.52 before), whose characters hold more strokes.
- Joined strokes stay joined: of 180 characters looked at before and after, the only gaps that opened were parts that used to touch by accident.
- About 12% fewer characters have a tiny step where strokes meet.
- At the heaviest weights the most crowded characters still fill in, a little less than before.
- The price: reading at 11 to 13px went from 62 to 69 misread per 1,000 in Chinese 1; from 14px on from 21 to 23, which is within chance.
