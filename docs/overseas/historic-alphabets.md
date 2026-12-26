# Historic alphabets of Europe, the Middle East, Africa and Central Asia
33 scripts drawn on 2026-12-26, all **for review**: specialists in each script have not seen them yet. The columns are those of `docs/overseas-scripts.md`.
Check 2 compares with one published font for each script unless the row says otherwise, so the shapes rest on less evidence than the big scripts.

- Checks 1 to 4, the descriptions in `docs/scripts/` and the zoom check pass, unless the row says "not passed" or describes a difference.
- Font Bakery: one failure on all 33, the long preview name. 16 fonts also get `descent`, because nothing in them goes far below the line.
  Old Italic gets five more, because Font Bakery takes the word "Italic" in its name for a slanted font. These should go away inside the main fonts.
  Its look-up of names already in use could not run here, because the network blocks it.
- Published fonts to compare with: `tools/get_trusted.sh` with the names below. Sidetic was compared with the font Lentariso instead.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px | Known weak spots |
|---|---|---|---|
| Old Italic, 2026-12-26 | 39 | matching: 51, 51, 51 | The numbers 𐌠 and 𐌢 have the shape of the letters 𐌉 and 𐌗, so they are matched with each other |
| Ogham, 2026-12-26 | 29 | matching: 393, 393, 357, **not passed** | Letters differ only in their number of strokes. Ours stand further apart than in the published font, so many are matched with a neighbour. In some weights ᚘ closes one loop fewer than described. Check 4 leaves out the line that runs through every letter |
| Runic, 2026-12-26 | 86 | matching: 46, 12, 12 | ᛂ and ᛡ look the same as another rune, so they are left out of the matching. ExtraBold: parts of ᚡ, ᚣ, ᛃ and ᛳ join. ExtraLight: ᛕ is in two parts. No kerning |
| Gothic, 2026-12-26 | 27 | matching: 0, 0, 0 | None found |
| Old Permic, 2026-12-26 | 43, with 5 signs | matching: 0, 0, 0 | No kerning |
| Coptic, 2026-12-26 | 137, both cases, with 3 signs | matching: 30, 37, 15 | ⲥ and ⳟ are close in small text, and ϧ is matched with ⲃ. ExtraBold: ⳉ, Ⳏ and ⳏ close a bow. A few letters have an old Egyptian form that differs from book to book, so a specialist should look at the Old Coptic ones first |
| Glagolitic, 2026-12-26 | 134, both cases, with 38 small letters that stand above others | matching: 0, 11, 0 | Ⱟ and ⱟ were drawn from a coarse bitmap font, because no published outline font has them: compare them with the Unicode chart. They have no reading, shape or description check. The small letters above others are drawn with a finer stroke; the densest fill in below about 16px. ExtraBold: the foot of Ⱓ stays a little higher than described |
| Old Hungarian, 2026-12-26 | 108 | matching: 436, 455, 473, **not passed** (18.2, 0.0, 0.0 against the published font's left-to-right forms) | **To fix: the letters face left to right, but the script runs right to left, so letters that are not symmetrical come out mirrored.** Capitals stand on the line; the trusted font drops them below it. Small letters checked for matching, because of that; the numbers one and ten are left out, as they look the same as two letters. 𐳀 and 𐳉 stand out. Small bold letters are tight. No kerning |
| Old Turkic, 2026-12-26 | 73 | matching: 0.0, 0.0, 0.0 | Straight strokes make small notches at sharp corners in ExtraBold. No kerning |
| Caucasian Albanian, 2026-12-26 | 53 | matching: 207.5, 169.8, 198.1 (two fonts, which also differ: 349.1, 320.8, 339.6) | 𐔴 and 𐕅 stand out. The family is named "Arbux Caucasus Albanian Preview" to fit 31 characters. No kerning |
| Carian, 2026-12-26 | 49 | matching: 0.0, 0.0, 0.0 | Small notches at sharp corners in ExtraBold. No kerning |
| Phoenician, 2026-12-26 | 29 | matching: 0.0, 0.0, 0.0 | In ExtraBold the cross in 𐤈 touches its ring; tiny dents at sharp bold corners, looked at and accepted; kerning off |
| Imperial Aramaic, 2026-12-26 | 31 | matching: 0.0, 0.0, 0.0 | tiny dents at sharp bold corners, looked at and accepted; kerning off |
| Palmyrene, 2026-12-26 | 32 | matching: 0.0, 31.2, 0.0 | 𐡰 nearest to 𐡽 at 16px; leaf ornaments 𐡷 𐡸 are dense in bold; tiny dents at sharp bold corners, looked at and accepted; kerning off |
| Nabataean, 2026-12-26 | 40 | matching: 0.0, 0.0, 0.0 | tiny dents at sharp bold corners, looked at and accepted; kerning off |
| Hatran, 2026-12-26 | 26 | matching: 38.5, 38.5, 38.5 | Number one 𐣻 and nun 𐣭 are nearly the same shape in the script itself; tiny dents at sharp bold corners, looked at and accepted; kerning off |
| Elymaic, 2026-12-26 | 23 | matching: 0.0, 0.0, 0.0 | In ExtraBold 𐿨 closes a loop; small notch inside 𐿠, accepted |
| Lycian, 2026-12-26 | 29 | matching: 0.0, 0.0, 0.0 | In ExtraBold the stems of 𐊘 and 𐊚 join the arms above; tiny dents at sharp bold corners, looked at and accepted; kerning off |
| Lydian, 2026-12-26 | 27 | matching: 0.0, 0.0, 0.0 | tiny dents at sharp bold corners, looked at and accepted; kerning off |
| Sidetic, 2026-12-26 | 26 | matching: 38.5, 0.0, 38.5 | Checked only against Lentariso; 𐥘 nearest to 𐥀 or 𐥕 at 12 and 40px; tiny dents at sharp bold corners, looked at and accepted; kerning off |
| Old South Arabian, 2026-12-26 | 32 | matching: 31.2, 0.0, 0.0 | 𐩸 nearest to 𐩻 at 12px; small rings are tight in ExtraBold; tiny dents at sharp bold corners, looked at and accepted; kerning off |
| Old North Arabian, 2026-12-26 | 32 | matching: 0.0, 0.0, 0.0 | 𐪗 and 𐪕 are dense in ExtraBold; tiny dents at sharp bold corners, looked at and accepted; kerning off |
| Manichaean, 2026-12-26 | 51 | matching: 41, 41, 41 | 𐫙 and the number five, and 𐫛 and the number twenty, have the same shape in every font, so they are matched with each other. ExtraBold: the arches of 𐫐, 𐫑 and 𐫒 close, and so does the flower mark 𐫱. All four forms of the joined letters were compared with one font only |
| Psalter Pahlavi, 2026-12-26 | 29 | matching: 35, 69, 69 | The two four-dot marks 𐮙 and 𐮚 differ only in which dots are rings, and are mixed up in small text. The script is known from one book, so a specialist should look at the joined forms |
| Sogdian, 2026-12-26 | 42, with 11 signs | matching: 0, 0, 0 | The turns of the spiral 𐼽 come close in small text. The number one hundred 𐽔 is very wide. The flowing hand of late texts is not drawn, only the formal one with its joined forms |
| Old Uyghur, 2026-12-26 | 26, with 4 signs | matching: 364, 409, 409, **not passed** | The one trusted font copies a broad pen with solid wedge teeth; ours has an even stroke and open teeth, so 8 of 22 letters are matched with a neighbour that has the same long bar (𐽰, 𐽱, 𐽵, 𐽷, 𐽺, 𐽽, 𐽿, 𐾀). A specialist should look at this script first. It lies on its side, as Unicode encodes it; it is not turned for vertical text |
| Chorasmian, 2026-12-26 | 28 | matching: 36, 0, 36 | 𐾸 and the number one 𐿅 are almost the same stem. The joined numbers ten and twenty have their bar above the line, as in the trusted font, so they do not meet the bar of a letter before them |
| Old Sogdian, 2026-12-26 | 40 | matching: 0, 0, 0 | The letters do not join. The number thirty 𐼤 has a finer stroke to keep its three bows open |
| Avestan, 2026-12-26 | 61 | matching: 16.4, 0.0, 16.4 | Every check passes. The ligatures of the trusted font are not drawn. The ring signs 𐬹 𐬾 𐬿 are heavier than the trusted ones, with small holes. In ExtraBold, matching rises to 98.4 at 12px: 𐬆 looks like 𐬇, 𐬢 like 𐬤, and the ring signs like the dot signs |
| Inscriptional Parthian, 2026-12-26 | 30 | matching: 0.0, 0.0, 0.0 | Every check passes. The ligatures of the trusted font are not drawn. In ExtraBold the numbers 2 to 4 and the small arch below 𐭃 are dense |
| Inscriptional Pahlavi, 2026-12-26 | 27 | matching: 0.0, 0.0, 0.0 | Every check passes. Six letters have a small notch at a sharp corner in ExtraBold; looked at and accepted |
| Samaritan, 2026-12-26 | 61 | matching: 0.0, 0.0, 0.0 | Every check passes. Matching and shape cover 40 characters; the 21 marks are not in those two checks. In bold the dots are much bigger than the trusted ones: the two dots of ࠲ touch and the ring ࠾ is almost closed |
| Meroitic Cursive, 2026-12-26 | 90 | matching: 22.2, 22.2, 11.1 | Checks 1 to 4 and the zoom check pass; the description check is right in Regular but **not passed** in ExtraBold (parts join in 𐦿 𐧅 𐧩) and Light (𐦮 slightly tall, 𐧉 slightly low). The numbers 500, 600 and 700 look alike, and small numbers inside the large ones clog in bold. Only U+109A0 to 109FF |

```
tools/get_trusted.sh noto-sans-ogham ogham noto-sans-runic runic noto-sans-coptic coptic noto-sans-glagolitic glagolitic noto-sans-gothic gothic noto-sans-old-italic old-italic noto-sans-old-permic old-permic noto-sans-carian carian noto-sans-lycian lycian noto-sans-lydian lydian noto-sans-caucasian-albanian caucasian-albanian noto-sans-phoenician phoenician noto-sans-imperial-aramaic imperial-aramaic noto-sans-palmyrene palmyrene noto-sans-nabataean nabataean noto-sans-hatran hatran noto-sans-samaritan samaritan noto-sans-old-south-arabian old-south-arabian noto-sans-old-north-arabian old-north-arabian noto-sans-manichaean manichaean noto-sans-avestan avestan noto-sans-inscriptional-parthian inscriptional-parthian noto-sans-inscriptional-pahlavi inscriptional-pahlavi noto-sans-psalter-pahlavi psalter-pahlavi noto-sans-old-turkic old-turkic noto-sans-old-hungarian old-hungarian noto-sans-old-sogdian old-sogdian noto-sans-sogdian sogdian noto-sans-chorasmian chorasmian noto-sans-elymaic elymaic noto-sans-meroitic meroitic noto-serif-old-uyghur old-uyghur
```
