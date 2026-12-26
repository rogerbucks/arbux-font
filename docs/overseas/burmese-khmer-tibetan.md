# Burmese, Khmer and Tibetan
**For review, 2026-12-26.** All three are Arbux originals, drawn with the shared engine `tools/stacked.py` (letters with signs and second letters stacked above, below and beside them). They stay outside the main fonts until native readers approve them.

Burmese covers Shan, Karen, Mon, Kayah, Aiton, Phake, Pali and the Pa'o numbers too. Khmer includes the fortune-telling numbers and the 32 lunar dates. Tibetan covers Dzongkha, Ladakhi, Sanskrit in Tibetan letters, and religious and astrological signs. Files: 126, 77 and 114 KB.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px | Known weak spots |
|---|---|---|---|
| Burmese, 2026-12-26 | 243 | reading: 5.4, 4.7, 13.3 (middle comparison font 6.2, 4.7, 3.1), **not passed** | Check 2 not passed: the 40px size is over the limit, where the recogniser drops whole lines at random. In ExtraBold the dot below in ည့် touches slightly. The Pa'o numbers are in no comparison font, so their height is a guess. Some forms differ from the description: 4 differences in Regular, 15 in ExtraBold |
| Khmer, 2026-12-26 | 146 | reading: 46.6, 39.3, 41.5 (middle comparison font 45.1, 36.8, 25.6), **not passed** | Check 2 not passed: the 40px size is over the limit. Check 4 not passed: some signs touch, mostly in ExtraBold, and ឡ្តុ hangs below the line. Small rings close up in ExtraBold, so many letters differ from the description there |
| Tibetan, 2026-12-26 | 207 | reading: 72.9, 80.6, 82.8 (middle comparison font 18.3, 15.0, 13.6), **not passed** | Check 2 not passed at any size: the small ra and ya below and the vowel u are lost most often. Check 3 not passed: 8 of 37 letters stand out. The comparison fonts are pen-style and Arbux has even strokes, which may explain part of this. ཟློ and doubled signs touch. In ExtraBold i and e are mixed up at 12px and dense signs fill in. Some forms differ from the description: 38 differences in Regular, mostly religious signs |

## Check results in detail
Reading is misread letters per 1,000 at 12, 16 and 40px. Lower is better.

| Check | Burmese | Khmer | Tibetan |
|---|---|---|---|
| 1 Complete | pass | pass | pass |
| 2 Reading, Regular | 5.4, 4.7, 13.3: **fails**, at 40px | 46.6, 39.3, 41.5: **fails**, at 40px | 72.9, 80.6, 82.8: **fails**, at every size |
| 2 Middle comparison font | 6.2, 4.7, 3.1 | 45.1, 36.8, 25.6 | 18.3, 15.0, 13.6 |
| 3 Shape: letters that stand out | 3 of 37 (comparison fonts 2 to 11) | 2 of 33 (6 to 12) | **8 of 37 (0 to 4): needs a look** |
| 4 Real text | slight touches in ExtraBold: the dot below in ည့် | touches, mostly ExtraBold: ៀ after some letters, rare stacks on ឡ; ឡ្តុ hangs below the line | a stack in ཟློ under the sign o; doubled signs such as ལུུ |
| Description, Regular | 3 differ | 4 differ | 38 differ, mostly religious signs, and vowels measured on their own |
| Zoom | looked at and accepted: corners in bold and joints | same | same |
| Font Bakery | passes, except the family name length and one check that needs a website | same | same, plus a warning on two rare symbols (U+0FC4, U+0FC8) |

## Known weak spots
- **Tibetan reads worst.** The comparison fonts are all pen-style, and the recogniser learned that style; Arbux has even strokes. That may explain much of the gap, but it isn't proven, so a native reader matters most here. Most often lost: the small ra and ya below, and the vowel u.
- **Tibetan in ExtraBold** mixes up i and e at 12px. Head marks and other dense signs fill in.
- **Khmer in ExtraBold:** small rings close up in many letters (74 forms differ from the description).
- **Khmer reading:** two of the four comparison fonts (Battambang, Noto Serif Khmer) are left out of the limit because the recogniser learned them.
- **Burmese spacing:** a long foot (ဉ ရ ဋ ဍ) runs under the next letter, as in published fonts, and ဉ် takes a short foot. Before a letter with something below the line it keeps its room, so ဉတု and ရတ္တ have a wider gap. The sign ာ stands just clear of its letter; published fonts join them. A native reader should say which is better.
- **Burmese at 40px:** the recogniser drops whole lines at random. An earlier version with nearly the same shapes gave 8.8 at this size.
- **Pa'o numbers** (U+116D0 to U+116E3) are in no comparison font. They were drawn from a stretched picture of the code chart, so their height is a guess.
- Tibetan lines need room: stacks go deep, so the reading check uses 2.6 times the text size as line height, for every font.

## To run the checks
```
apt-get install tesseract-ocr-mya tesseract-ocr-khm tesseract-ocr-bod fonts-sil-padauk fonts-tibetan-machine
tools/get_trusted.sh noto-sans-myanmar myanmar noto-serif-myanmar myanmar noto-sans-khmer khmer noto-serif-khmer khmer kantumruy-pro khmer battambang khmer noto-serif-tibetan tibetan jomolhari tibetan
python3 tools/build_script.py burmese && python3 tools/qa_script.py burmese
```
