# Hieroglyphs, cuneiform and other ancient signs
14 scripts and sets of numbers drawn on 2026-12-26, 8,187 signs in all, all **for review**. They need a specialist in each script, not a native reader. The columns are those of `docs/overseas-scripts.md`.

- Drawings: lines of text in `tools/signs/`, read by `tools/signs.py`. Descriptions: `docs/scripts/`.
- No text recogniser reads these scripts, so `tools/qa_signs.py` replaces checks 1 to 4. It asks if every sign is there, if each sign looks more like its own published sign
  than like any other, if signs are cut off or touch, and if holes stay open in ExtraBold.
- "Own sign nearest" below 90% counts as not passed.
- Egyptian passes, after four rounds. On 2026-12-26 the figures were redrawn, each change the same for every sign that shares the piece:
  people have smaller heads with a hair line, broad shoulders, higher waists and longer legs, and raised hands reach the top of the head; seated gods hold the sceptre upright;
  the falcon, jackal, ram, cow, lion, ibis, crocodile and Seth heads are new; crowned human heads tip back; cattle, dogs and baboons have slimmer bodies, longer legs and feet.
  Women have a bust and a hair line, mummies are slimmer, and soldiers and prisoners kneel with the back foot on its toes.
  Eight signs in a wrong pose were drawn again (U+13023, U+130E7, U+135BB, U+135C4 to U+135C7, U+13F42).
  Most of the signs still missed are people, gods and mammals that differ from each other in one detail and have to be redrawn sign by sign.
  A second round the same day reshaped about 1,900 signs: gods, people, dogs, cats, donkeys, horses, cattle, snakes, vultures, baboons, boats, walls and the insert and damage marks.
  Every shared piece now has one size and place, and every kind of figure one width, set for all signs that use it together and never for one sign alone.
  On the measure GitHub uses, own sign nearest went from 72.0% to 74.1% (3,360 of 4,537). ExtraBold got worse: 351 signs now close a hole, 44 of them more than a third of their holes.
  A third round the same day went through every sign still missed, one by one beside Unicode's own chart, and redrew about 300 by hand where the drawing was at fault:
  baboons, lions, sphinxes, standing gods and goddesses, birds with bent knees, kings in crowns, children, prisoners and boats. Own sign nearest went to 74.4% (3,375 of 4,537).
  Crowded signs now take less of the extra weight in bold (`N` in tools/signs/, 376 signs), so 25 signs close a hole in ExtraBold where 351 did, and one (U+13A85) loses more than a third of its holes where 44 did.
  The price: those crowded signs look a little lighter than their neighbours in ExtraBold.
  Egyptian passes since 2026-12-27. Roger chose on 2026-12-26 to compare the direction and order of strokes (`by_strokes` in tools/qa_signs.py, as for Tangut and Jurchen) instead of the exact shape, with the same 90% mark.
  By that measure Arbux had 88.0% on 2026-12-26, 89.7% after the third round and has 90.2% now (4,091 of 4,537), with 4,444 in the first five. UniHieroglyphica, which has the shapes of the Unicode chart, scores 77.3% against New Gardiner.
  By the exact shape it is still about 73%, so most of the rise comes from measuring in another way. New Gardiner lacks 568 signs. They are compared with UniHieroglyphica when that font is installed, which GitHub does not do: about 130 of them are nearer to another sign there.
  A fourth round redrew about 80 more: lions, baboons, ibis heads, mothers with a child, chairs without a tall back, men between palm branches, cows with a calf, and the marks that begin and end a name ring.
  The strokes were too pale beside English (0.79). In Regular they are now thicker (0.64 of Arbux Sans, was 0.55): 0.90 times as dark as English, which counts as even. ExtraBold is nearly as before.
  About 540 crowded signs take less bold or a thinner stroke (`N` and `W` in tools/signs/), so that no sign loses more than a third of its holes in ExtraBold.
  How far this can go: measured the same way, UniHieroglyphica finds its own sign in New Gardiner for 56% of signs, and Egyptian Text for 80% of the 1,127 commonest, where Arbux has 82% of 1,071.
  So 90% asks for more agreement than two published fonts have with each other. That is by exact shape. The mark stays at 90% (Roger, 2026-12-26).
  A trial that stretched each sign by itself until it scored best reached 92%. It was not used: it tunes the drawing to the published shape and to the check, so the pass would prove nothing.
- Cuneiform, Ugaritic and Old Persian were corrected on 2026-12-26. The heads of the wedges were too small: a long wedge is pressed in deeper and has a larger head, about a tenth of its length to each side.
  The frames were too wide and the signs inside them too small or in the wrong place. The width of each frame and the place and size of what stands inside were measured on the published font; the wedges themselves are ours.
  About 100 of the least alike signs in Egyptian and 130 in cuneiform were looked at beside the published ones, and all showed the right picture.
- Nothing is copied: published fonts were looked at and measured. 172 signs that came out close to a published font were drawn again.
- The zoom check finds small notches where strokes meet in ExtraBold: Linear A 75 signs, Linear B 33, Phaistos 9, Cypro-Minoan 7, Meroitic 5, Ugaritic 1, Cypriot 1, Old Persian none.
  It was not run on the number sets, Anatolian, cuneiform and Egyptian.
- Font Bakery: the long preview name fails on all 14, and some also get `descent`. Its look-up of names already in use could not run here.
- Published fonts to compare with: Noto Sans for each script, and New Gardiner with UniHieroglyphica for Egyptian.

Egyptian signs in real text (2026-12-26). The layout codes U+13430 to U+13455 and the turned signs that Unicode lists now work:

| | Works | Doesn't work |
|---|---|---|
| Stacks | Signs above one another, rows of signs inside a stack, and a stack inside a row of a stack, all made to fit the height of one sign | A third level of brackets is laid out in a row. Four tall signs above one another are more than a stack can hold: they stick out |
| Signs set into others | One sign in a corner, at the top, at the foot or in the middle of another, as large as the free space there allows, or laid over it | A whole group set into a sign stands beside it instead. Where a sign has no free space the small one touches it |
| Name rings and walls | The two lines, or the wall, run over everything between the start and end codes, and the signs inside get smaller | A stack around a ring |
| Mirrored and turned | Every sign, and the 138 turned signs of Unicode | In a stack, only the 1,072 oldest signs (U+13000 to U+1342F) are mirrored: a font holds 65,535 pictures at most, and this one has 64,990 |
| Lost and damaged | Lost signs, blanks, and hatching over any quarter of a sign | Hatching over a sign that is itself set into another covers the larger one |

- Signs in small groups have thinner lines than the signs beside them, because they are smaller copies.
- `tools/hiero_groups.py` has the rules, `tools/qa_signs.py egyptian` tests 1,962 groups. Tried with HarfBuzz (Chrome, Firefox, Android) only: Safari and Word use other software to lay out text, and that is untested.

| Script | Characters | Matching with the published signs | Known weak spots |
|---|---|---|---|
| Ugaritic, 2026-12-26 | 31 | matching: own sign nearest for 30 of 31 | 𐎟 is nearer to another sign. Short wedges have small heads |
| Old Persian, 2026-12-26 | 50 | matching: own sign nearest for 49 of 50 | 𐎸 is nearer to another sign |
| Cypriot, 2026-12-26 | 55 | matching: own sign nearest for 55 of 55 | None found |
| Cypro-Minoan, 2026-12-26 | 99 | matching: own sign nearest for 98 of 99 | 𒿜 is nearer to its neighbour |
| Linear A, 2026-12-26 | 341 | matching: own sign nearest for 341 of 341 | Joined signs are small and dense in bold |
| Linear B, 2026-12-26 | 211 | matching: own sign nearest for 211 of 211 | Small notches at sharp corners in ExtraBold |
| Aegean Numbers, 2026-12-26 | 57 | matching: own sign nearest for 55 of 57 | 90 thousand and 9 thousand are nearer to nine plain rings: their rays are short, so that three rings fit side by side |
| Mayan Numerals, 2026-12-26 | 20 | matching: own sign nearest for 20 of 20 | Bars and dots stay the same in every weight |
| Phaistos Disc, 2026-12-26 | 46, with 1 stroke below signs | matching: own sign nearest for 42 of 46 | 𐇜, 𐇮, 𐇲 and 𐇹 are nearer to another sign |
| Meroitic Hiero, 2026-12-26 | 32 | matching: own sign nearest for 32 of 32 | None found |
| Cuneiform, 2026-12-26 | 1,246 | matching: own sign nearest for 1,116 of 1,234 | Twelve new numbers (U+1246F, U+12475 to U+1247F) are drawn from the name alone. Signs inside signs are small, so they need large text: 39 signs close a hole in ExtraBold. A few small signs cross the edge of their frame |
| Early Cuneiform, 2026-12-26 | 311 | matching: not tested, because no published font has these numbers | Drawn from their names and from pictures in a public sign list (CDLI). U+12587 to U+1258B, U+1258E to U+12599 are drawn from the name alone: compare them with the Unicode chart. 27 signs close a hole in ExtraBold |
| Anatolian Hiero, 2026-12-26 | 583 | matching: own sign nearest for 572 of 583 | Some plain shapes are still fairly close to the published arrangement. U+14473 is simpler than its description |
| Egyptian Hiero, 2026-12-26 | 5,105, with 38 layout signs | all pass; own sign nearest for 4,098 of 4,537 by stroke direction | Stacks, name rings and damage marks work, with the limits above. About 150 signs have no published description and were read from a picture alone. 151 signs close a small hole in ExtraBold. U+13748, U+1314B, U+13869, U+1392A, U+13D49 and U+13DA9 are simplified |

## Stroke width, 2026-12-27
Anatolian, Meroitic, Phaistos and Aegean signs looked paler than English (0.54 to 0.82 times as dark). Their strokes are thicker now (`width` in each script's module): 0.94 to 1.00.
ExtraBold gains less extra weight in return, so that gaps stay open. In Anatolian 11 of 583 signs close a hole in ExtraBold.
Egyptian is 0.91. Signs with a low `W` or `N` had looked much paler than their neighbours, so 737 of them were raised to at least about nine tenths of the usual stroke for their crowding.
The price: 151 signs close a small hole in ExtraBold (it was 69), 3 of them more than a third of their holes.
