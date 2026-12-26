# Ethiopic, Canadian syllabics and Yi

2,469 characters in three preview fonts, **for review** until native readers approve them. How the checks work: `docs/overseas-scripts.md`.

| | Ethiopic | Canadian syllabics | Yi |
|---|---|---|---|
| Used for | Amharic, Tigrinya, Ge'ez and others | Inuktitut, Cree, Ojibwe, Carrier and others | Nuosu, in south-west China |
| Characters | 523, all of Unicode's five blocks | 726, all three blocks | 1,220: 1,165 syllables and 55 radicals |
| 1 Complete | ✅ | ✅ | ✅ |
| 2 Reading, misread per 1,000 at 12, 16 and 40px | ✅ 4.9, 1.2, 3.2 (Noto Sans: 2.3, 0.3, 2.3) | ✅ 15, 21, 17 (limit 48) | ✅ 29, 11, 10 (limit 48) |
| 3 Shape against trusted fonts | ✅ 505 of 520 | ✅ 720 of 726 | ✅ 1,114 of 1,220 |
| 4 Words: nothing touches | ✅ | ✅ | ✅ |
| Against its description file, four weights and sizes | ✅ | ✅ | ✅ |
| 5 Native readers | Not yet, test page ready | Not yet, test page ready | Not yet, test page ready |
| Web file | 131 KB | 112 KB | 423 KB |

- **Reading:** a text recogniser reads Amharic. None knows the other two, so each sign is matched against every sign of a trusted font.
- **Trusted fonts:** only one free design covers all of Canadian syllabics, and only one covers Yi (Noto Sans). Those two results are weaker proof than for
  scripts with several, so native readers matter more.
- **Yi shape check:** nearly all of the 106 differences are the arc over a sign. Ours stands clear of the sign; Noto's touches it.

## How they are drawn
- **Ethiopic:** each consonant with its vowels, which add an arm, a foot, a bowl or a shorter leg.
- **Canadian syllabics:** about 150 shapes, turned and mirrored as the writing system does. Dots and rings are placed at a measured distance.
- **Yi:** 878 signs drawn one by one. The 342 signs of one tone are the plain sign under an arc.
- No kerning pairs in any of the three: every sign keeps its own even side space.

## Weak spots
- **Bold is the weak side of all three.** In ExtraBold, crowded signs use thinner strokes than their neighbours so that gaps stay open. They look lighter in a line.
  In the matching test ExtraBold is misread far more often than Regular: Yi 76 to 167 per 1,000, Canadian syllabics 81 to 142.
- **Canadian syllabics in Light:** 44 to 145 per 1,000. The dots beside a sign are thin at small sizes.
- **Ethiopic:** in bold, እ is read as አ. The ቨ row (v) sits close to the ሸ row (sh) in the shape check, so readers should look at it.
- **Font styles:** the drawings follow the modern printed forms. Older Ethiopic manuscripts and regional syllabics styles differ.
- **Font Bakery:** the long preview name fails, and `descent` for Ethiopic and Yi, which have almost nothing below the line. Both go away inside the main fonts.
- **Zoomed in:** 94 Ethiopic, 79 Canadian and 659 Yi drawings have a small notch, nearly all where a slanted stroke meets a stem in ExtraBold, drawn like the corners of
  Arbux Sans's Z, N and M. Looked at and accepted.
- **Reader test:** `python3 tools/make_reader_page.py ethiopic,canadian,yi` makes one page for the three. `READER` in each module splits it, so that someone who reads
  Inuktitut never has to judge Carrier signs. The sample words for Canadian syllabics and Yi are mostly made up, and the page says so.
