# Bamum

Cameroon. Drawn for Arbux from its own centre lines. Preview "For review" until native readers approve; nothing is in the shipped fonts.
The columns are explained in [overseas-scripts.md](../overseas-scripts.md).

| Script, date | Characters | Reading and matching checks | Known weak spots |
|---|---|---|---|
| Bamum, 2026-12-26 | 657: the 88 of today's script (with 2 tone signs) and the 569 picture signs of its six older stages | matching: 17, 14, 12 (one font to compare with) | The older signs are small pictures, and ours are simplified: 118 of 655 differ from the trusted font in the number of gaps or parts, and 127 of 657 in Regular from the description. ExtraBold: 174 differ, and dense pictures (fringes, combs, nets) close some gaps |

How the bold works: a dense picture can't take the full stroke. `STROKES` in `tools/script_bamum.py` gives every older sign the heaviest strokes that keep its gaps open, so bold is less bold in the densest signs.

What a reader should look at first: the older signs 𖠎, 𖢹, 𖡃 and 𖦹 in ExtraBold, and whether the simplified pictures are still recognised.
