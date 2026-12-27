# Preview fonts: scripts still being checked

⚠️ **Not finished.** Each file here is one overseas script, drawn for Arbux and waiting for native readers or specialists to approve it.
Shapes can still change. These fonts are not part of Arbux Sans and not in `web/arbux.css`. Releases carry them as three separate downloads marked Preview.

- **To try one:** open its `.ttf` and press Install. It appears in your apps as "Arbux … Preview", for example "Arbux Hebrew Preview".
- **Known weak spots:** one file for each script in [`docs/known-misses/`](../docs/known-misses). No file means that every automatic check passes.
- **What the checks are:** [`docs/overseas-scripts.md`](../docs/overseas-scripts.md)

## For whoever changes a font
These are build output: change the drawing in `tools/`, then run `python3 tools/check_script.py <name> --save`.
Every saved copy stays in the repository's history for good, so save once, when the pull request is ready, not after each correction.
