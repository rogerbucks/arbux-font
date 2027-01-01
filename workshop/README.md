# Workshop

Trial code for work that is decided but not finished. Nothing here is part of a build or a check. Saved on 1 January 2027 as it was last used,
and not run again since: paths such as `/tmp/fx` belong to the machine it ran on.

| Folder | What it is | Next step |
|---|---|---|
| `joined/` | The trial of **Arbux Neat** and **Arbux Quick**, one weight. `trial-build.py <0 or 100>` makes Neat (0) or Quick (100) from a changed copy of `tools/build_joined.py`. `hand2.py` holds the settings of each look. `joins-demo.py` draws the small loop of g j y. `styles/` has the two finished trial fonts | Move it into `tools/build_joined.py`, for every weight. The rules are in `docs/design-spec.md` and `docs/design-history.md`, Arbux Joined |
| `reader-test/` | The first reader test: Sans, Easy Read and Joined compared. **`index.html` is the finished page, with its fonts inside**: download it and open it in a browser. `page.html` is the source, filled with the three fonts here by `build_page.py` | Share it with readers ([#149](https://github.com/rogerbucks/arbux-font/issues/149)). Keep the page and its fonts unchanged while readers use it |
| `reader-test/settings/` | The second test, "Set the letters your way", version 4. **`index.html` is the finished page**, as above. `make_fonts.py` cut the fonts down, `build_page.py` puts them in | The same |

The fonts in `reader-test/` are copies from 0.300, and those in `reader-test/settings/` from 0.500, on purpose: every reader has to see the same letters.

The **character review page** is not here, because it is over 200 MB when finished. `tools/make_review_page.py` makes it (`docs/releases.md`, "The review page"). To include the
two handwriting trials, add `--hand workshop/joined/styles`. What is left to review: [#374](https://github.com/rogerbucks/arbux-font/issues/374).

The website has both reading tests too, with the fonts of the newest release instead of the ones here: `docs/releases.md`, "The website".
