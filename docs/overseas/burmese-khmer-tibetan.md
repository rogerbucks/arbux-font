# Burmese, Khmer and Tibetan
**For review, 2026-12-26.** All three are Arbux originals, drawn with the shared engine `tools/stacked.py` (letters with signs and second letters stacked above, below and beside them). They stay outside the main fonts until native readers approve them.

Burmese covers Shan, Karen, Mon, Kayah, Aiton, Phake, Pali and the Pa'o numbers too. Khmer includes the fortune-telling numbers and the 32 lunar dates. Tibetan covers Dzongkha, Ladakhi, Sanskrit in Tibetan letters, and religious and astrological signs. Files: 130, 81 and 135 KB.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px | Known weak spots |
|---|---|---|---|
| Burmese, 2026-12-26 | 243 | reading: 5.8, 3.9, 5.2 (middle comparison font 6.2, 4.7, 3.1), passed | Put right the same day; all checks pass. The letter ဪ lacked its last part and has it now. The Pa'o numbers are in no comparison font, so their height is a guess |
| Khmer, 2026-12-26 | 146 | reading: 39.3, 37.8, 30.5 (middle comparison font 45.1, 36.8, 25.6), passed | Redrawn the same day; all checks pass. The strokes of dense letters grow less in ExtraBold, so that their small rings stay open |
| Tibetan, 2026-12-26 | 207 | reading: 43.6, 37.4, 44.7 (comparison font 37.8, 31.5, 38.1; limits 47.3, 39.4, 47.6) | The one font to compare with is drawn with a pen and Arbux has even strokes, so a native reader matters most here. Light at 40px reads worse than Regular: 63 |

## Check results in detail
Reading is misread letters per 1,000 at 12, 16 and 40px. Lower is better.

| Check | Burmese | Khmer | Tibetan |
|---|---|---|---|
| 1 Complete | pass | pass | pass |
| 2 Reading, Regular | 5.8, 3.9, 5.2: pass | 39.3, 37.8, 30.5: pass | 43.6, 37.4, 44.7: pass |
| 2 Middle comparison font | 6.2, 4.7, 3.1 | 45.1, 36.8, 25.6 | 37.8, 31.5, 38.1 |
| 3 Shape: letters that stand out | 3 of 37 (comparison fonts 2 to 11) | 3 of 33 (6 to 12) | 1 of 37 |
| 4 Real text | pass | pass | pass |
| Description, all weights | pass | pass | pass |
| Zoom | looked at and accepted: corners in bold and joints | same | same |
| Font Bakery | passes, except the family name length and one check that needs a website | same | same, plus a warning on two rare symbols (U+0FC4, U+0FC8) |

## Known weak spots
- **Tibetan reads worst of the three,** though much better than at first (73, 81, 83).
- **The Tibetan vowel u runs on from its letter.** It hangs from the right leg of the letter, and the tails of ཉ ཏ ད ན ཞ ཧ run down into it, as in the three published fonts compared. Under letters with no leg, such as ང and ཅ, it stands alone. Before 2026-12-26 it always stood alone and was the sign most often lost. The small ya below is also deeper, so that its two bowls stay apart.
- **Tibetan comparison fonts:** Jomolhari and Tibetan Machine Uni are left out of the reading limit, because the recogniser learned from both (its own list: tesseract-ocr/langdata_lstm, bod/okfonts.txt).
- **Tibetan second letters touch the letter above on purpose.** The published fonts join them too: 22 to 37 of 37 tried.
- **Descriptions corrected:** some were measured wrongly, such as signs with one half above and one below the letter. Each correction has its reason beside it, under CORRECTIONS in the script's module.
- **Khmer reading:** two of the four comparison fonts (Battambang, Noto Serif Khmer) are left out of the limit because the recogniser learned them.
- **Burmese spacing:** a long foot (ဉ ရ ဋ ဍ) runs under the next letter, as in published fonts, and ဉ် takes a short foot. Before a letter with something below the line it keeps its room, so ဉတု and ရတ္တ have a wider gap. The sign ာ stands just clear of its letter; published fonts join them. A native reader should say which is better.
- **Pa'o numbers** (U+116D0 to U+116E3) are in no comparison font. They were drawn from a stretched picture of the code chart, so their height is a guess.
- Tibetan lines need room: stacks go deep, so the reading check uses 2.6 times the text size as line height, for every font.

## To run the checks
```
apt-get install tesseract-ocr-mya tesseract-ocr-khm tesseract-ocr-bod fonts-sil-padauk fonts-tibetan-machine
tools/get_trusted.sh noto-sans-myanmar myanmar noto-serif-myanmar myanmar noto-sans-khmer khmer noto-serif-khmer khmer kantumruy-pro khmer battambang khmer noto-serif-tibetan tibetan jomolhari tibetan
python3 tools/build_script.py burmese && python3 tools/qa_script.py burmese
```
