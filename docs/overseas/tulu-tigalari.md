# Tulu-Tigalari
**For review, 2026-12-26.** An Arbux original for a historic script of coastal Karnataka and northern Kerala (Unicode 16, U+11380 to U+113E2). Manuscripts use it for Tulu, Kannada and Sanskrit. It stays outside the main fonts until a specialist approves it.

Drawn with the shared engine `tools/stacked.py` in `tools/script_tulutigalari.py`. File: 65 KB.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px | Known weak spots |
|---|---|---|---|
| Tulu-Tigalari, 2026-12-26 | 80 | matching: 220, 220, 220, **not passed** | Checks 2 and 3 not passed: the one published font draws several letters in another style than the Unicode chart, which Arbux follows. Second letters stand small below; manuscripts also join some pairs side by side. Needs a specialist |

## Which shapes it follows
Only two sources show the whole script: the Unicode code chart and Mallige Unicode, an open font based on manuscripts. They differ for some letters, such as i, nga, nya, ma, va, sa and the signs u and uu. Arbux follows the code chart there.

## Check results
| Check | Result |
|---|---|
| 1 Complete | pass, 80 of 80 |
| 2 Matching, Regular | 220, 220, 220 letters per 1,000 look more like another letter of Mallige; the limit is 48: **fails** |
| 3 Shape | 14 of 50 letters stand out, 8 of them closer to another letter of Mallige; the limit is 2: **fails** |
| 4 Real text | pass: nothing touches that should stand apart, in 5 weights and sizes |
| Description | 4 differ in Regular, 7 in ExtraBold: the vowel vocalic rr, the conjoiner's plus (counted as two parts in the published font) and the repha (measured on a dotted circle); in bold also vocalic r, au and lla |
| Zoom | looked at and accepted: corners in bold |
| Font Bakery | passes, except the family name length and one check that needs a website |

Part of checks 2 and 3 can't be fair here: text software splits ii, uu, ai and au into two parts in Mallige, so only half of each is compared.
For a second opinion the letters were also measured against pictures of the code chart, with their proportions restored. Then 300 per 1,000 of Arbux's letters look more like another letter, against 420 for the two sources compared with each other.
So Arbux sits between them, but a specialist has to judge the shapes.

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
