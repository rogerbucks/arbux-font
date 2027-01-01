# Working notes

Traps and shortcuts learned while building Arbux up to release 0.600 that no other document holds. Collected on 1 January 2027, when the
work moved to another project. 💡 All of it is Claude's experience, not Roger's decisions. Check a note before you lean on it: the code moves on.

## Before you change a drawing

- Look at **bold and Mono** as well as Regular: squeezed letters behave differently. Look at 500 to 700 too, because the checks see only the main weights.
- See a change in seconds, without a build: draw it with `G[name][1](P)` and look at it through `varstroke.planned`, as `tools/fit_bold.py` does.
  A direct drawing can look right and still come out twisted in ExtraBold.
- Show Roger a picture of a new look before building every weight.
- Rare letters are built on common ones. After a change to e or s, run the whole of `tools/qa_separation.py` (about 6 minutes), not a part of it.
- After a change to `tools/spacing.py`, rebuild every font, upright Sans too, or the integrity check fails.
- Heavier text is set tighter. In the overseas fonts `NEAR` in `tools/build_script.py` keeps letters apart.
- A font file drops a contour's last point if it falls on the first. The weights then no longer match and the Mono build crashes. `solid._open_end` guards against this.
- `model.getDeltas` changes its input: pass copies.

## Building

| What | How long, measured in the cloud in December 2026 |
|---|---|
| One Mono master: `cd tools && python3 -c "import build_mono as bm; bm.master(800,16)"` | 75 seconds |
| Joined alone | Under a minute |
| Single-weight fonts alone | 6 to 16 minutes |
| Full build | 10 to 30 minutes, more as the fonts grew |
| All preview fonts, in the Previews workflow | 31 minutes |
| All 195 scripts, in the Checks workflow | 60 to 80 minutes |
| A draft release | 72 minutes, of the 90 that `release.yml` allows |

- Never edit `tools/` while a build runs, and never build Joined beside Sans: both give a wrong font without an error.
- If only a late step of the full build failed, run the steps after it from a small script.
- Don't name a scratch script `inspect.py` or `fs.py`: it hides a Python library.
- Leave Font Bakery on Sans and Mono to GitHub. It takes over 9 minutes here.
- Before a push: `ruff check tools --select E9,F63,F7,F82`.

## Overseas scripts

- `tools/fit_overseas.py --settle <name>` takes a few minutes. All scripts take over an hour. After a full run on GitHub, check again only the scripts whose line in `tools/overseas_bold.txt` changed.
- The finished variable font rounds outlines, so a letter at its limit can pass alone and fail there. A reading score at the limit can pass here and fail on GitHub.
- When a miss looks odd, check the comparison before you redraw: the trusted font may show another form of the letter, or the text recogniser may have learned from that very font.
- `tools/han_charts.py` keeps only the first set's characters and then skips the chart file. Check sets 6 to 10 in separate copies of the repository, or the look-alike check compares with nothing.
- Number glyphs need an explicit GDEF class.
- `vs.SMOOTH_ENDS` is off for overseas scripts on purpose: the new stroke ends dented Thai letters (#187).
- Cherokee's small letters are small on purpose. Thaana, Syriac and Mandaic also have low letters, and nobody has compared those with other fonts yet.
- Turned down: stretching each sign until it scores best. It tunes the drawing to the check, so a pass proves nothing.

## GitHub

- A pull request that touches every script takes 40 minutes or more of checks and starts again at every push: collect fixes, push once.
- "could not fetch ...: 503" in a Script job is a download that failed: run that job again.
- Claude can't edit or delete releases, delete branches, change settings or change the project board. Roger does those.
- While a draft release waits for Roger, don't run the draft step again: it replaces the draft.

## Unfinished work kept in `workshop/`

`workshop/` holds trial code that is not part of any build. See [workshop/README.md](../workshop/README.md).
