# Bamum

Cameroon. Drawn for Arbux from its own centre lines. Preview "For review" until native readers approve; nothing is in the shipped fonts.
The columns are explained in [overseas-scripts.md](../overseas-scripts.md).

| Script, date | Characters | Reading and matching checks | Known weak spots |
|---|---|---|---|
| Bamum, 2026-12-26 | 657: the 88 of today's script (with 2 tone signs) and the 569 picture signs of its six older stages | matching: 18, 12, 11 (one font to compare with) | Dense pictures (fringes, combs, nets) take only part of the bold weight, so that their gaps stay open. There is only one published design to compare with, and the Unicode chart uses the same one |

How the bold works: a dense picture can't take the full stroke. `STROKES` in `tools/script_bamum.py` gives every older sign the heaviest strokes that keep its gaps open, so bold is less bold in the densest signs.

How the older signs are checked: they are pictures of up to 25 gaps. A gap that opens or closes in the published drawing itself when its strokes get a little thinner or heavier (`PICTURES` in the same file) may be open or closed in ours. All other gaps, joins and parts must match. On 2026-12-26 this and 135 redrawn signs brought the differences from the description from 573 to none.

What a reader should look at first: the older signs 𖠎, 𖢹, 𖡃 and 𖦹 in ExtraBold, and whether the simplified pictures are still recognised.
