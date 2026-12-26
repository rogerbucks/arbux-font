# Smaller living scripts of Asia, Africa and Europe
15 scripts drawn on 2026-12-26, all **for review**: native readers have not seen them yet. The columns are those of `docs/overseas-scripts.md`.
Earlier smaller scripts are listed in `docs/overseas-scripts.md`.

- Checks 1 to 4 pass, unless the row says "not passed" or describes a difference. Kerning is off in all of them except Vithkuqi and Ol Onal.
- The descriptions in `docs/scripts/` fit in Regular, except for the letters named here. In ExtraBold small loops in dense letters close, or a hook meets its stem, mostly in Ol Onal, Vithkuqi and Gurung Khema.
- Zoomed in, sharp corners in bold and crossings show small marks. They were looked at and accepted (`ACCEPTED` in each module).
- For the first eight scripts only one published font was found to compare with, so their shapes rest on less evidence. The others were mostly compared with two versions of one family.
- Fonts to compare with: `tools/get_trusted.sh` with the names in each module. Garay and Tolong Siki use the web fonts of r12a's script notes, Kirat Rai uses Kanchenjunga, Beria Erfe uses Kedebideri, and Syriac uses Noto Sans Syriac with a few added letters.
- Font Bakery: one failure on all 15, the long preview name. Beria Erfe, Kirat Rai, Ol Onal, Tai Yo and Tolong Siki also get `descent`, because nothing in them goes far below the line, and Tai Yo gets one because its script code is newer than Font Bakery's list.
  Its look-up of names already in use could not run here, because the network blocks it.

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px | Known weak spots |
|---|---|---|---|
| Vithkuqi, 2026-12-26 | 70, both cases | matching: 86, 43, 57, **not passed** | 𐕱 is matched with 𐖀, 𐖈 with 𐕺 and 𐖝 with 𐕶, near pairs in the script. Capitals and small letters of a few pairs differ only in size |
| Garay, 2026-12-26 | 69, both cases, with 5 signs | matching: 0, 0, 0 | 10 of 64 letters differ in parts or closed spaces from the published font |
| Kirat Rai, 2026-12-26 | 58 | matching: 52, 52, 52 | The vowels 𖵨, 𖵩 and 𖵪 are shown as two or three vowels in a row, as Unicode defines them, so the checks count them as differences |
| Ol Onal, 2026-12-26 | 44, with 2 signs | matching: 0, 24, 0 | Many letters have strokes inside a bowl: in ExtraBold these come close to the bowl. 𞗿 stands close to two letters in ExtraBold (Check 4, **not passed**) |
| Tolong Siki, 2026-12-26 | 54 | matching: 37, 19, 19 | The digit one and the sign 𑷚 look the same, as in the published font |
| Beria Erfe, 2026-12-26 | 50, both cases | matching: 0, 0, 0 | Capitals run a little below the line, as in the published font |
| Gurung Khema, 2026-12-26 | 58, with 15 signs | matching: 25, 0, 0 | Seven letters in ExtraBold are close to a neighbour in the script. The signs for u, o and au stack two lines over the headline, as Unicode defines them, and rise high |
| Tai Yo, 2026-12-26 | 55, with 5 signs | matching: 0, 0, 0 | Written from left to right here; people write it from top to bottom, which is not built. Even strokes in place of the brush strokes of the published font. 𞛬 closes its small hook in ExtraBold |
| Newa, 2026-12-26 | 97, with signs | matching: 0, 0, 0 | Joined consonants are not drawn yet: the joining sign shows instead. 𑐧 is close to 𑐔 and 𑐯 to 𑐤 (Check 3, **not passed**). The ring 𑑏 stands close to letters in ExtraBold (Check 4, **not passed**) |
| Javanese, 2026-12-26 | 91, and 47 consonants for below another one | matching: 110, 110, 110, **not passed** | Several digits look the same as a letter in the script itself (꧑ and ꦒ, ꧒ and ꦊ, ꧙ and ꦪ), and the published fonts mix up the same ones less often (Check 3, **not passed**). A letter below ꦙ, ꦘ or ꦛ overlaps it, and ꦐ or ꦘ with a sign below runs under the line's space (Check 4, **not passed**). With a second consonant or vowel below, the sign ꦿ stays at the left |
| Balinese, 2026-12-26 | 127, and 44 consonants for below another one | matching: 554, 554, 554, with nothing to learn from it: the published fonts score 737 | A letter below ᬛ, ᬜ or ᬝ overlaps it (Check 4, **not passed**). ᭎, ᭏ and ᭿ were drawn from their names alone. Gaps close in seven ExtraBold letters |
| Tai Tham, 2026-12-26 | 127, with signs and consonants below | matching: 35, 35, 35 (published fonts 23) | Tall stacks can leave the line's space. 10 of 87 letters differ in parts from the published fonts, some of them digits and ornaments (Check 3, **not passed**) |
| Syriac, 2026-12-26 | 88, with 28 signs | matching: 142, 175, 158 (published fonts 208) | Eastern and western forms are not separate styles yet. The sign ܲ touches letters with deep tails (Check 4, **not passed**). The ten letters for Malayalam have estimated proportions |
| Miao, 2026-12-26 | 149, with signs | matching: 79, 56, 56, **not passed** | The small tone letters are larger than in the published fonts, so they are matched with each other (Check 3, **not passed**). Two vowels below a letter sit a little off its middle |
| Mende Kikakui, 2026-12-26 | 213, with 7 signs | matching: 29, 24, 19, **not passed** (published font 15) | 𞢨, 𞣇, 𞣊 and 𞣏 are matched with a near neighbour |
