# Workshop

Trial code for work that is decided but not finished. Nothing here is part of a build or a check. Saved on 1 January 2027 as it was last used,
and not run again since: paths such as `/tmp/fx` belong to the machine it ran on.

| Folder | What it is | Next step |
|---|---|---|
| `joined/` | The trial of **Arbux Neat** and **Arbux Quick**, one weight. `trial-build.py <0 or 100>` makes Neat (0) or Quick (100) from a changed copy of `tools/build_joined.py`. `hand2.py` holds the settings of each look. `joins-demo.py` draws the small loop of g j y | Move it into `tools/build_joined.py`, for every weight. The rules are in `docs/design-spec.md` and `docs/design-history.md`, Arbux Joined |
| `reader-test/` | The first reader test: Sans, Easy Read and Joined compared. `page.html`, filled with fonts by `build_page.py` | Keep the page unchanged while readers use it |
| `reader-test/settings/` | The second test, "Set the letters your way", version 4. `make_fonts.py` cuts the fonts down, `build_page.py` puts them in | The same |
