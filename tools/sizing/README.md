# Size and width comparison

Measures Arbux Sans against Inter, the Mac system font and Helvetica, and draws the comparison picture.

```sh
node tools/sizing/measure_sizing.js "fonts/variable/ArbuxSans[opsz,wght].woff2" <Inter-Regular.otf> output.png
```

Needs Node with Playwright and Chromium, and a copy of Inter Regular (version 4.0 was used). The Mac widths in
`sizing-mac-widths.json` were measured on 22 December 2026; `sizing-mac-snippet.js` measures them again on a Mac.
