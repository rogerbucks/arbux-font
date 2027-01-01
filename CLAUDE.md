# Arbux
Original open font family: Arbux Sans, Mono, Easy Read, Narrow, Math, Joined, Micro and Colour, and preview fonts for overseas scripts. Main target: a zooming app.

## Where decisions live
- Design rules in force: `docs/design-spec.md`; why, when and what was tried: `docs/design-history.md`; the rules behind the letters, with pictures: `docs/design-language.md`. Only Roger changes rows marked Roger. Update both in the same pull request as any font change.
- Native readers come first (`docs/design-spec.md`, section 2): before drawing or changing a letter of any script, check how its own readers write and print it, and whether a country or language has a form of its own.
- File size and speed: `docs/optimisation-standard.md`
- Traps, build times and shortcuts: `docs/working-notes.md`. Trial code for unfinished work: `workshop/README.md`
- Outstanding work: GitHub issues, in the milestones Next version, 1.0 and Later. Open one, with a "Done when" line, for anything found and not fixed. Put `Fixes #<number>` in the pull request that finishes it.
- Wiki: edit `wiki/`, never the wiki on GitHub. A merge to `main` publishes it.

## Board card
Keep the issue's card on the project board current. Add a label, and `project-status.yml` moves the card and removes the label:
- `assessing`: as soon as you pick up the issue, before reading the code.
- `awaiting-feedback`: when a question for Roger holds the issue up. Ask the question too, because the label does not.
- `in-progress`: when Roger has answered and work resumes. Opening a pull request that says `Fixes #<number>` also does this.

`gh api -X POST repos/{owner}/{repo}/issues/N/labels -f 'labels[]=assessing'`

## Commands
- Install if missing: `uv pip install --system --break-system-packages -r requirements.txt`. skia also needs the system package `libegl1`.
- Full build: `python3 tools/build_all.py`. It takes about 30 minutes, so run it in the background. It runs every check and lists all faults at the end.
- After a fix to a few letters, first: `python3 tools/quick.py`, about 6 minutes. It finds which glyphs changed, copies included, builds them into small fonts in `build/quick/` and runs every check on them.
- Release: `docs/releases.md`. A draft can be made any time; publish it only when Roger asks. Never push a `v*` tag.
- Look-alike letters: `python3 tools/qa_confusables.py [font file]`, on each font in `build/var/`. The full build doesn't include it, and GitHub blocks on it. Known results: `tools/qa_confusables_known.txt`.
- Nothing cut off: `python3 tools/qa_linebox.py`. Every letter must stay inside the line box (`LINE_TOP`, `LINE_BOTTOM` in `tools/glyphs.py`). It runs in the full build.
- Letters end on their lines: `python3 tools/qa_lines.py`. Any letter that goes over a line for any reason has that reason in `docs/design-spec.md`, "Where letters end". It runs in the full build.
- Even gaps between letters, and slanted letters in the place of the upright ones: `python3 tools/qa_rhythm.py`, half a minute. It runs in the full build.
- No two characters touch: `python3 tools/qa_touching.py`, under a minute. It runs in the full build. `--all` adds every accented letter, Greek and Cyrillic; the nightly run does that.
- Clear in small text on a screen (letter width in whole pixels, open gaps in small bold): `python3 tools/qa_small.py`, a few seconds. It runs in the full build.
- Letters follow the design language (`docs/design-language.md`): `python3 tools/qa_language.py`, 15 seconds, no build needed. Run it after any change to a drawing. `python3 tools/make_language.py` writes the page.
- Characters that share a shape match: `python3 tools/qa_shapes.py`. It runs in the full build. After a redraw, `--map` rewrites `docs/shape-map.md`. A difference on purpose needs its reason in `WHY`.
- After a new or changed solid shape (tiles, chess, music, maths alphabets: `frozen()` in `tools/solid.py`): `python3 tools/fit_solid.py`, three minutes, before a build. It writes how bold each can get in `tools/solid_caps.json`.
- After drawing or changing overseas letters: `python3 tools/fit_overseas.py <name>`, before a build. It writes how bold each can get in ExtraBold in `tools/overseas_bold.txt`.
- One overseas script, built and checked as GitHub does it: `python3 tools/check_script.py <name>`. Add `--save` when its set of characters changed: it updates `docs/preview-characters.txt`.
- Preview fonts are downloads, never committed: `python3 tools/previews.py get` puts the newest set in `preview/`. The Previews workflow builds a new set every night from `main`, or when run by hand.
- Hidden, swapped or altered characters: `python3 tools/qa_integrity.py`. It fails if `fonts/` differs from what `tools/` builds.
- Font Bakery: `fontbakery check-universal`, with Sans and Mono in separate runs. A mixed run fails on family names.

## Gotchas
- Arbux Easy Read has no drawings of its own: `tools/build_easy.py` makes it from the finished Sans, so rebuild it after any change to Sans. The same goes for Arbux Math (`tools/build_math.py`).
- Arbux Narrow comes from the skeletons of Sans: rebuild it too (`tools/build_narrow.py`).
- Arbux Joined draws its own small letters in `tools/build_joined.py`. Its capitals and signs come from the skeletons of Sans, and their spacing from the masters of Sans. Rebuild it after any change to Sans, then run `python3 tools/qa_joined.py`.
- `fonts/` is build output. Edit `tools/` and rebuild. If fonts conflict in a merge, rebuild instead of picking a side.
- Don't change an arc's angular span between weights. It breaks the variable font. Change radii or positions.
- In `tools/symbols.py`, don't put a helper function directly after an `@sym` line. The decorator registers the helper instead of the symbol.

## Helpers
- Draw, space, kern and edit build code in the main thread.
- Use `test-runner` for full builds and long test runs, and `researcher` for questions that need several web sources.
- Otherwise use no helpers, and don't use one to re-check your own work.
