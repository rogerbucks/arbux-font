# Arbux
Original open font family: Arbux Sans, Mono and Micro. Main target: a zooming app.

## Where the work is
- The live work is on `design-directions` (pull request 1). `main` has no fonts, tools or docs until that merges.
- Start font work from `design-directions` and open pull requests into it. The files named below are on that branch.
- When pull request 1 merges, delete this section.

## Where decisions live
- Design: `docs/design-spec.md` (added by pull request 2). Only Roger changes rows marked Roger. Update it in the same pull request as any font change.
- File size and speed: `docs/optimisation-standard.md`

## Commands
- Install if missing: `uv pip install --system --break-system-packages -r requirements.txt`. skia also needs the system package `libegl1`.
- Full build: `python3 tools/build_all.py`. It takes about 10 minutes, so run it in the background.
- Look-alike letters: `python3 tools/qa_confusables.py [font file]`, on Sans and on Mono. The full build doesn't include it.
- Font Bakery: `fontbakery check-universal`, with Sans and Mono in separate runs. A mixed run fails on family names.

## Gotchas
- `fonts/` is build output. Edit `tools/` and rebuild. If fonts conflict in a merge, rebuild instead of picking a side.
- Don't change an arc's angular span between weights. It breaks the variable font. Change radii or positions.
- In `tools/symbols.py`, don't put a helper function directly after an `@sym` line. The decorator registers the helper instead of the symbol.

## Helpers
- Draw, space, kern and edit build code in the main thread.
- Use `test-runner` for full builds and long test runs, and `researcher` for questions that need several web sources.
- Otherwise use no helpers, and don't use one to re-check your own work.
