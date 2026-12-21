# Arbux Sans and Arbux Mono

An original, open font family built to be easy to read: on screens, in long text and at any zoom level.

| Goal | How |
|---|---|
| Readable when small or zoomed | Tall lowercase, open shapes, even rounded strokes |
| No mix-ups | I, l and 1 differ; O and 0 differ; b, d, p and q can differ in shape |
| Warm, friendly look | Rounded stroke ends and joins on a humanist skeleton |
| Works everywhere | Variable TTF, static OTF and TTF, WOFF2 for the web |

**Status:** design directions stage. See `specimens/directions.html`.

## How it is made

Every glyph is drawn as centre-line strokes in `tools/glyphs.py`. `tools/skeleton.py` expands the strokes with
round caps and joins. One skeleton gives every weight and style, and the design is original from the first line.

```sh
pip install -r requirements.txt
python3 tools/build_preview.py          # preview fonts into build/preview
python3 tools/make_directions_page.py   # specimens/directions.html
```

## Licence

SIL Open Font License 1.1, see `OFL.txt`. It sits alongside MPL-licensed code without conflict, since the fonts are
separate files.
