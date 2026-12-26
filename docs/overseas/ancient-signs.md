# Hieroglyphs, cuneiform and other ancient signs
14 scripts and sets of numbers drawn on 2026-12-26, 8,187 signs in all, all **for review**. They need a specialist in each script, not a native reader. The columns are those of `docs/overseas-scripts.md`.

- Drawings: lines of text in `tools/signs/`, read by `tools/signs.py`. Descriptions: `docs/scripts/`.
- No text recogniser reads these scripts, so `tools/qa_signs.py` replaces checks 1 to 4. It asks if every sign is there, if each sign looks more like its own published sign
  than like any other, if signs are cut off or touch, and if holes stay open in ExtraBold.
- "Own sign nearest" below 90% counts as not passed. For Egyptian and cuneiform this comes mostly from the drawing style: our people sit upright, and our frames are wider so that the signs inside stay readable.
  About 100 of the least alike signs in Egyptian and 140 in cuneiform were looked at beside the published ones, and all showed the right picture.
- Nothing is copied: published fonts were looked at and measured. 172 signs that came out close to a published font were drawn again.
- The zoom check finds small notches where strokes meet in ExtraBold: Linear A 75 signs, Linear B 33, Phaistos 9, Cypro-Minoan 7, Meroitic 5, Ugaritic 4, Cypriot 1, Old Persian none.
  It was not run on the number sets, Anatolian, cuneiform and Egyptian.
- Font Bakery: the long preview name fails on all 14, and some also get `descent`. Its look-up of names already in use could not run here.
- Published fonts to compare with: Noto Sans for each script, and New Gardiner with UniHieroglyphica for Egyptian.

| Script | Characters | Matching with the published signs | Known weak spots |
|---|---|---|---|
| Ugaritic, 2026-12-26 | 31 | matching: own sign nearest for 28 of 31 | 𐎀, 𐎚 and 𐎟 are nearer to another sign |
| Old Persian, 2026-12-26 | 50 | matching: own sign nearest for 48 of 50 | 𐎸 and 𐏑 are nearer to another sign |
| Cypriot, 2026-12-26 | 55 | matching: own sign nearest for 55 of 55 | None found |
| Cypro-Minoan, 2026-12-26 | 99 | matching: own sign nearest for 98 of 99 | 𒿜 is nearer to its neighbour |
| Linear A, 2026-12-26 | 341 | matching: own sign nearest for 341 of 341 | Joined signs are small and dense in bold |
| Linear B, 2026-12-26 | 211 | matching: own sign nearest for 211 of 211 | Small notches at sharp corners in ExtraBold |
| Aegean Numbers, 2026-12-26 | 57 | matching: own sign nearest for 50 of 57, **not passed** | Groups of small rings differ only in short rays and a dash inside, so seven are nearer to a sign without them |
| Mayan Numerals, 2026-12-26 | 20 | matching: own sign nearest for 17 of 20, **not passed** | Two dots over bars stand closer together than published. Bars and dots stay the same in every weight |
| Phaistos Disc, 2026-12-26 | 46, with 1 stroke below signs | matching: own sign nearest for 42 of 46 | 𐇜, 𐇮, 𐇲 and 𐇹 are nearer to another sign |
| Meroitic Hiero, 2026-12-26 | 32 | matching: own sign nearest for 32 of 32 | None found |
| Cuneiform, 2026-12-26 | 1,246 | matching: own sign nearest for 692 of 1,234, **not passed** | Frames are wider than published, and signs inside them are simpler. Twelve new numbers (U+1246F, U+12475 to U+1247F) are drawn from the name alone. Tall early signs are squeezed. 15 signs close a hole in ExtraBold |
| Early Cuneiform, 2026-12-26 | 311 | matching: not tested, because no published font has these numbers | Drawn from their names and from pictures in a public sign list (CDLI). U+12587 to U+1258B, U+1258E to U+12599 are drawn from the name alone: compare them with the Unicode chart. 27 signs close a hole in ExtraBold |
| Anatolian Hiero, 2026-12-26 | 583 | matching: own sign nearest for 572 of 583 | Some plain shapes are still fairly close to the published arrangement. U+14473 is simpler than its description |
| Egyptian Hiero, 2026-12-26 | 5,105, with 38 layout signs | matching: own sign nearest for 3,327 of 5,105, **not passed** | The layout signs show as boxes: they don't stack signs yet. About 150 signs have no published description and were read from a picture alone. 255 signs close a hole in ExtraBold. U+13748, U+1314B, U+13869, U+1392A, U+13D49 and U+13DA9 are simplified |
