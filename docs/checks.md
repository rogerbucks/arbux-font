# Automatic checks

`.github/workflows/checks.yml` runs on every pull request into `main`. One result, **Font checks**,
sums up the rest. The repository's rules require it before a merge.

| Check | Runs on a pull request | Blocks |
|---|---|---|
| Leaked secrets, code errors, and built preview fonts that were committed by mistake | Always | Yes |
| Characters in no Arbux font (`qa_coverage.py`): Sans, Mono, Colour and the preview fonts together against all of Unicode | Always, and at the end of every full build | Yes, for characters not in `docs/coverage-gaps.txt` |
| Build of the variable fonts | When `tools/`, `fonts/`, `requirements.txt` or `.github/` change | Yes |
| Gaps and counters in bold (`qa_separation.py`) | Same | Yes, for problems not in `qa_separation_known.txt` |
| Nothing cut off by the line box (`qa_linebox.py`) | Same | Yes |
| Small letters, capitals and figures end on their lines, curves too (`qa_lines.py`) | Same | Yes |
| Even gaps between small letters, and slanted letters in the place of the upright ones (`qa_rhythm.py`) | Same | Yes |
| No two characters touch: every pair of English letters, figures and punctuation, in every main font, weight and size (`qa_touching.py`). Every accented letter, Greek and Cyrillic too in the nightly run (`--all`) | Same | Yes |
| Small text on a screen: letters of one width are whole pixels wide at common sizes, and the gaps in bold e and s stay open from 10px (`qa_small.py`) | Same | Yes |
| Characters that share a shape match: the a of å, ą and Cyrillic а is the plain a, and an accent is the same over every letter (`qa_shapes.py`). The map: [shape-map.md](shape-map.md) | Same | Yes |
| Every Latin, Greek and Cyrillic letter follows the [design language](design-language.md): curves on the lines, one bowl, one arch, one set of bars, dots and openings, mirrored letters (`qa_language.py`) | Same | Yes |
| Size, spacing and quality limits (`qa_optimise.py`) | Same | Yes |
| Font Bakery, Sans, Mono, Easy Read, Narrow and Joined | Same | Yes, on FAIL or ERROR |
| No bumps, notches or kinks where strokes meet, also when a letter is very large (`qa_bumps.py`) | Same | Yes, for results not in `qa_bumps_known.txt`, and for listed ones that get worse |
| Joined letters connect, and breaks stay apart (`qa_joined.py`) | Same | Yes |
| Single-weight, Micro and Math fonts build, and their everyday letters, Greek, Cyrillic and symbols are clean shapes for outlining (`qa_outlines.py`) | Same | Yes |
| Colour emoji: all 3,963, and the game tiles, playing cards and Chinese chess pieces, are there, in colour, each as one picture (`qa_colour.py`), and Font Bakery | Same | Yes |
| Nothing hidden, swapped or altered (`qa_integrity.py`): keyboard characters show their own shapes, no default letter changes, no unexpected text or data, and the web fonts in `fonts/` match the drawings | Same | Yes |
| README pictures and facts match the fonts in `fonts/` (`make_readme.py --check`) | Same | Yes |
| Look-alike letters (`qa_confusables.py`) | Same | Yes, for results not in `tools/qa_confusables_known.txt`, and for listed ones that get worse |
| Overseas scripts: build, all their checks, and the font has the characters listed for it in `docs/preview-characters.txt` (`check_script.py`) | For each script the change touches | Yes, for misses not in `docs/known-misses/` |
| Stroke width (`qa_weight.py`): each script as dark as English by eye, and no character much paler or heavier than its own script. `python3 tools/qa_weight.py` measures every preview font in about 2 minutes | For each script the change touches | No, it only warns |

- The full `tools/build_all.py` runs nightly on `main`, at 2 am in Brisbane.
- Every overseas script is checked weekly on `main`, early on Sunday in Brisbane. To check some now: Actions, Checks, Run workflow, and type their names or `all`.
- Font Bakery's `fontdata_namecheck` is left out because it depends on an outside website.
- The checks rebuild the fonts from `tools/` and compare them with the files in `fonts/`. A change to how a main font is drawn
  therefore needs `tools/build_all.py` and the rebuilt `fonts/` in the same pull request.
- Tool versions are pinned in `.github/constraints.txt`.
- No fixed waits (`sleep`) in tests, and speed tests count operations, not seconds.

## Other workflows

| Workflow | What it does | When |
|---|---|---|
| `previews.yml` | Builds the overseas scripts that changed and publishes them as downloads, keeping only the newest set ([releases.md](releases.md#between-releases)) | Every night at 5 am in Brisbane, or by hand |
| `release.yml` | Builds a release, checks it and leaves a draft ([releases.md](releases.md#making-a-release)) | By hand. As a dry run on pull requests that change the release tools |
| `wiki.yml` | Copies the `wiki` folder to the GitHub wiki | When a change to it reaches `main` |
| `project-status.yml` | Moves issues along on the project board: a linked pull request puts one in progress, closing it makes it done | On those events, and every 15 minutes |

## New emoji
`tools/colour_emoji.txt` is the list Arbux Colour must cover, and names its Unicode version. The nightly run warns when unicode.org has emoji it lacks.
`python3 tools/emoji_list.py --update` fetches the new list; `qa_colour.py` then fails and names each new emoji until it is drawn.

## Missing characters
`tools/qa_coverage.py` counts what is in no Arbux font and writes `build/qa/coverage.md`; on GitHub the same report is on the run's summary page.
`docs/coverage-gaps.txt` is the open list of known gaps: `codes | to draw, or left out | why`. Take a line out once its characters are drawn.
`tools/unicode.txt` holds the Unicode version that counts. The nightly run says when unicode.org has a newer one; `qa_coverage.py --update` fetches it.

## Overseas scripts
`tools/changed_scripts.py` picks the scripts. A script is checked when its drawing, description, known misses, list of characters or a file its drawing
uses has changed. When a file shared by many scripts changes, a sample of eight is checked, one for each way of building; the weekly run does the rest.

Japanese and Chinese are compared stroke by stroke with published fonts (`tools/qa_strokes.py`) instead of by counting loops and pieces. Why: `docs/overseas/japanese-chinese.md`. The rare sets, which hardly any font has, are compared with Unicode's own charts (`tools/han_charts.py` fetches them).

Signs are compared with a published font, or with Unicode's own chart when the script's `QA` says `chart="<first code of the block>"` (`tools/sign_charts.py` fetches it). Use the chart where the published fonts are handwriting or draw other forms. Letters of one published font may be misread 1 in 20 times; don't list two versions of the same font as two.

Scripts that fill a square have one more check, `tools/qa_countries.py`: does the language of the text bring the right country form, and are the measures of vertical text right? It blocks.

`docs/known-misses/<script>.txt` lists what a script does not pass yet, one line for each check: `check | most misses allowed | reason`.
A listed miss shows as a yellow warning on the pull request. It blocks when it gets worse than its number (for reading, by more than a tenth and one letter, because results differ a little between computers). An unlisted miss always blocks.

Published fonts to compare with are fetched by `tools/get_trusted.py`. A font that is neither a system package nor on npm needs a line in `SOURCES` there.
If one can't be fetched, its check does not run, and that blocks unless the script's file says `not run` in place of a number.

## Look-alike letters

`tools/qa_confusables.py` blocks since 2026-12-28 (Roger, after the review of 0.500). A pair that scores under 0.25 fails unless
`tools/qa_confusables_known.txt` lists it for that font, size and weight: `font file | pair | size | weight | score | why`. A listed result fails
when it drops more than 0.01 below its listed score. `python3 tools/qa_confusables.py <font> --list` prints the lines. Take a line out when its pair is redrawn.
