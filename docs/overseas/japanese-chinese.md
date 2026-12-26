# Japanese, Bopomofo and Chinese
All **for review**: they wait for native readers. How the checks work: `../overseas-scripts.md`.

## Kana: 542 characters
Hiragana and katakana with the voiced, small, half-width and Ainu letters, ringed and squared words, the punctuation of Japanese and Chinese,
and the forms for vertical text. Every letter fills a square of one em, drawn as centre lines (`tools/kana_shapes.py`, `tools/square.py`).

| Check | Result |
|---|---|
| 1 Complete | 321 of 327. Missing: 1B124 to 1B128 and 1B168, six very new old-style letters that no font or chart we can reach shows. 1B123 is left out for the same reason. The 286 hentaigana (1B002 to 1B11E) are still to draw |
| 2 Reading | Pass. Regular misreads 26, 15 and 15 letters per 1,000 at 12, 16 and 40px; the middle trusted font 22, 16 and 14 |
| 3 Shape | Just misses: 14 letters stand out, 11 to 16 in the four trusted fonts (middle 13). Most are pairs that differ only in the voicing mark, or ヘ against へ |
| 4 Real text | Pass: 22,069 words and pairs |
| Description | 45 of 512 differ in Regular, 134 in ExtraBold. Looked at: rings that a bold stroke closes or opens, strokes that touch in the squared words, and marks the published fonts place elsewhere. No wrong letter among them |
| Zoomed in | 63 letters accepted after looking: sharp corners in bold, and joints |

Weak spots: ヘ and へ look the same, as they do in every font. ビ and ピ, バ and パ are the pairs a recogniser mixes up most at 12px. The squared words are dense in bold.

## Bopomofo: 80 characters
All letters for Mandarin, Minnan and Hakka, and two tone marks.

| Check | Result |
|---|---|
| 1 Complete | 77 of 77 |
| 2 Matching | Pass. No text recogniser reads Bopomofo, so letters are matched against trusted fonts |
| 3 Shape | Four letters stand out against 2, 2 and 6 in the trusted fonts. Three of them (ㄪ ㄫ ㄬ) also differ between the trusted fonts |
| 4 Real text | Pass |
| Description | Six differ: three reach a little lower, three close a small ring that the published fonts leave open |
| Zoomed in | 28 letters accepted after looking |

Weak spots: the small rings of the Minnan letters nearly close in bold.
