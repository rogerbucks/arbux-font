# Overseas scripts

Scripts beyond Latin, Greek and Cyrillic, one at a time. ✅ Roger, 2026-12-24: every one is drawn as an Arbux original, and
nothing is taken from another font. Full plan (order, sizes, splits): https://claude.ai/artifact/SPqzF2Yk5eBAPRx9LNrqDk

| Stage | Meaning |
|---|---|
| Preview | Passes checks 1 to 4. A labelled font of its own, kept out of `fonts/`, `web/arbux.css` and releases |
| Finished | Native readers approved it. It joins the main fonts |

| Check | How |
|---|---|
| 1 Complete | Every character Unicode lists for the script |
| 2 Reading | Text recognition reads dictionary words; Regular must do about as well as the middle trusted font |
| 3 Shape | Same parts and holes as trusted fonts, and closest to the right letter. Trusted fonts are measured, never copied |
| 4 Real text | Direction, joining and marks; nothing touches or leaves the line |
| 5 Native readers | Ideally two, one a type designer. Roger sends the test page |

```sh
apt-get install tesseract-ocr tesseract-ocr-heb culmus hunspell-he
python3 tools/build_script.py hebrew         # preview font in build/scripts/
python3 tools/qa_script.py hebrew            # checks 1 to 4 (--only 2 for one of them)
python3 tools/make_reader_page.py hebrew     # page for check 5
```

To add a script: write `tools/script_<name>.py` like `script_hebrew.py`, then add it to `TAGS` in `build_script.py` and to
`SCRIPTS` in `qa_script.py` and `make_reader_page.py`.

## Status

**Hebrew: preview, 2026-12-24.** 136 characters: letters, vowel points, Bible accents, Yiddish pairs and wide letters. 22 KB.

- Regular misreads 0.7 letters per 1,000 at 12px, and 0.2 at 16px and 40px. The middle trusted font has 2.9, 0.7 and 0.7.
- Weak spot: at weight 200 and 12px, ז reads as ו and ד as ר (13 per 1,000).
- At weight 800, the inner dot sits closer than the usual limit in ףּ פּ צּ at 8 and 11px (and in אּ at 8px), and the double accent
  U+05A6 at 11px.
- Font Bakery: one failure, the long preview name. It goes away when Hebrew joins Arbux Sans. Its name lookup needs a network this
  build doesn't have.
- Drawn from the character names alone, so ask a reader: the two signs new in Unicode 18 (U+05C8, U+05C9).
- Not tested: two or more accents on one letter, Mono.
