# Smaller living scripts of Asia, Africa and Europe
15 scripts drawn on 2026-12-26, all **for review**: native readers have not seen them yet. The columns are those of `docs/overseas-scripts.md`.
Earlier smaller scripts are listed in `docs/overseas-scripts.md`.

- Checks 1 to 4 pass, unless the row says "not passed" or describes a difference. Kerning is off in all of them except Vithkuqi and Ol Onal.
- The descriptions in `docs/scripts/` fit in Regular, except for the letters named here. In ExtraBold small loops in dense letters close, or a hook meets its stem, mostly in Ol Onal, Vithkuqi and Gurung Khema.
- Zoomed in, sharp corners in bold and crossings show small marks. They were looked at and accepted (`ACCEPTED` in each module).
- For the first eight scripts only one published font was found to compare with, so their shapes rest on less evidence. The others were mostly compared with two versions of one family.
- Twelve scripts were repaired on 2026-12-26 after the first round: letters taken for a neighbour, and letters that touched. Three things in the checks changed with them:
  - Check 2 and 3 don't count a mistake between two letters that every published font draws alike, such as the Javanese digits that are also letters, or a small letter that repeats its capital. They also skip a letter that a published font lacks, and use a bigger picture for letters that reach far above or below the line.
  - Check 3 was no test with only one published font: it always passed. Now at most 1 letter in 20 may be closest to another letter.
  - Check 4 leaves out words where a published font also draws one part through another (15 in Balinese, 18 in Javanese).
- Fonts to compare with: `tools/get_trusted.sh` with the names in each module. Garay and Tolong Siki use the web fonts of r12a's script notes, Kirat Rai uses Kanchenjunga, Beria Erfe uses Kedebideri, and Syriac uses Noto Sans Syriac.
- Font Bakery: one failure on all 15, the long preview name. Beria Erfe, Kirat Rai, Ol Onal, Tai Yo and Tolong Siki also get `descent`, because nothing in them goes far below the line, and Tai Yo gets one because its script code is newer than Font Bakery's list.
  Its look-up of names already in use could not run here, because the network blocks it.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px | Known weak spots |
|---|---|---|---|
| Vithkuqi, 2026-12-26 | 70, both cases | matching: 57, 29, 14 | 𐖡 is sometimes matched with 𐕺 and 𐕱 with 𐖀, near pairs in the script. Capitals and small letters of a few pairs differ only in size |
| Garay, 2026-12-26 | 69, both cases, with 5 signs | matching: 0, 0, 0 | 10 of 64 letters differ in parts or closed spaces from the published font |
| Kirat Rai, 2026-12-26 | 58 | matching: 0, 0, 0 | The vowels 𖵨, 𖵩 and 𖵪 are shown as two or three signs in a row, as Unicode defines them, so checks 2 and 3 look at those signs instead |
| Ol Onal, 2026-12-26 | 44, with 2 signs | matching: 0, 24, 0 | Many letters have strokes inside a bowl: in ExtraBold these come close to the bowl |
| Tolong Siki, 2026-12-26 | 54 | matching: 37, 19, 19 | The digit one and the sign 𑷚 look the same, as in the published font |
| Beria Erfe, 2026-12-26 | 50, both cases | matching: 0, 0, 0 | Capitals run a little below the line, as in the published font |
| Gurung Khema, 2026-12-26 | 58, with 15 signs | matching: 25, 25, 0 | Several letters in ExtraBold are close to a neighbour in the script. The signs for u, o and au stack two lines over the headline, as Unicode defines them, and rise high |
| Tai Yo, 2026-12-26 | 55, with 5 signs | matching: 0, 0, 0 | Written from left to right here; people write it from top to bottom, which is not built. Even strokes in place of the brush strokes of the published font. 𞛬 closes its small hook in ExtraBold |
| Newa, 2026-12-26 | 97, with signs | matching: 0, 0, 0 | In a joined pair the second letter stands small below the first; Noto squeezes both into one line instead. Ra before a letter is a hook above. The six breathy letters keep the joining sign, as in Noto. Small letters are dense in ExtraBold |
| Javanese, 2026-12-26 | 91, and 47 consonants for below another one | matching: 0, 0, 0 | Several digits look the same as a letter in the script itself (꧑ and ꦒ, ꧒ and ꦊ, ꧙ and ꦪ). A letter below ꦐ, ꦘ, ꦡ or ꦛ stands a little to the right of its middle |
| Balinese, 2026-12-26 | 127, and 44 consonants for below another one | matching: 290, 274, 290, with little to learn from it: the two published fonts score 484 on one another | ᭎, ᭏ and ᭿ were drawn from their names alone. Gaps close in seven ExtraBold letters |
| Tai Tham, 2026-12-26 | 127, with signs and consonants below | matching: 0, 0, 0 | Tall stacks can leave the line's space. Small letters below another one are dense in ExtraBold |
| Syriac, 2026-12-26 | 88, with 28 signs | matching: 10, 31, 10 (published fonts 21) | Eastern and western forms are not separate styles yet. The eleven letters for Malayalam have estimated proportions, and no published font to compare with was found. The mark ܏ is left out of checks 2 and 3: programs stretch it over a word |
| Miao, 2026-12-26 | 149, with signs | matching: 0, 0, 0 | The small tone letters are easily taken for one another in ExtraBold at small sizes. Two vowels below a letter sit a little off its middle |
| Mende Kikakui, 2026-12-26 | 213, with 7 signs | matching: 5, 0, 0 | 𞢨 is matched with 𞢹 at 12px. The digits 𞣇, 𞣊 and 𞣏 have the shape of a letter in the published fonts too |
