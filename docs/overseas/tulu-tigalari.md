# Tulu-Tigalari
**For review, 2026-12-26.** An Arbux original for a historic script of coastal Karnataka and northern Kerala (Unicode 16, U+11380 to U+113E2). Manuscripts use it for Tulu, Kannada and Sanskrit. It stays outside the main fonts until a specialist approves it.

Drawn with the shared engine `tools/stacked.py` in `tools/script_tulutigalari.py`. File: 65 KB.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px | Known weak spots |
|---|---|---|---|
| Tulu-Tigalari, 2026-12-26 | 80 | matching: 44, 22, 44, passed | Put right the same day; all checks pass. Five letters follow the Unicode chart where the one published font has another style, so nothing judges them but the chart. Specialists should look at those first |

## Which shapes it follows
Only two sources show the whole script: the Unicode code chart and Mallige Unicode, an open font based on manuscripts. Arbux follows the chart where they differ. For five letters they differ so much that Mallige can't judge Arbux: vocalic rr, nga, nya, va and sa. Checks 2 and 3 leave those out and say why (`DIFFERS` in the script's module).

## Check results
| Check | Result |
|---|---|
| 1 Complete | pass, 80 of 80 |
| 2 Matching, Regular | 44, 22, 44 letters per 1,000 look more like another letter of Mallige; the limit is 48: pass |
| 3 Shape | 4 of 45 letters stand out, 2 of them closer to another letter of Mallige; the limit is 2: pass |
| 4 Real text | pass: nothing touches that should stand apart, in 5 weights and sizes |
| Description | pass, all weights |
| Zoom | looked at and accepted: corners in bold |
| Font Bakery | passes, except the family name length and one check that needs a website |

The checks first measured only half of ii, uu, ai and au, because Mallige puts these together from two parts. That was a fault in the check, and is put right. ii and uu were redrawn: their second part now stands after the foot, as in both sources. i, ai and ba also came closer to both.
For a second opinion the letters were first measured against pictures of the code chart too, before this repair: 300 per 1,000 of Arbux's letters looked more like another letter, against 420 for the two sources compared with each other.
A specialist still has to judge the shapes.

## Known weak spots
- **Joined letters.** Any second letter stands small below the first, y and r sweep round from its foot, and r in front becomes a short stem above. Unicode's proposal accepts such stacks where the special joined shapes are missing. Those special side-by-side shapes (k-ta, k-ssa, n-na and others) are not drawn.
- **Looped virama** has its own joined shape after ka, ga, tta, ta and na. After other letters it is a loop beside the letter.
- **Vowel signs u and uu** are rings, as in the code chart. Some manuscripts bend the letter's foot instead.
- **The gemination mark and pluta** (U+113D2, U+113D3) are in the code chart only.
- Four or more letters in one stack run into the next line at normal line height.

## To run the checks
Mallige Unicode: `Mallige_Unicode_v2.ttf` from github.com/TantryTuluFonts/mallige_unicode at be241ec, under the SIL Open Font License, saved as `build/trusted/mallige-unicode.ttf`. It is only measured, never copied.
```
python3 tools/build_script.py tulutigalari && python3 tools/qa_script.py tulutigalari
python3 tools/qa_describe.py tulutigalari && python3 tools/qa_zoom.py tulutigalari
```
`docs/scripts/tulutigalari.txt` was measured on Mallige and on the pictures of the code chart. `tools/make_description.py` alone would measure Mallige only and overwrite it.

Sources: [code chart](https://www.unicode.org/Public/18.0.0/charts/PDF/U11380.pdf), [proposal L2/22-031](https://www.unicode.org/L2/L2022/22031-tulu-tigalari-prop.pdf).
