# Overseas scripts

Scripts beyond Latin, Greek and Cyrillic, one at a time. ✅ Roger, 2026-12-24: every one is drawn as an Arbux original, and
nothing is taken from another font. Full plan (order, sizes, splits): https://claude.ai/artifact/SPqzF2Yk5eBAPRx9LNrqDk

| Stage | Meaning |
|---|---|
| Preview | Passes checks 1 to 4. A labelled font of its own, kept out of `fonts/`, `web/arbux.css` and releases |
| Draft | Drawn, but fails one of checks 1 to 4. Kept out of the same places |
| Finished | Native readers approved it. It joins the main fonts |

| Check | How |
|---|---|
| 1 Complete | Every character Unicode lists for the script |
| 2 Reading | Text recognition reads dictionary words; Regular must do about as well as the middle trusted font (within 3 per 1,000, or a quarter) |
| 3 Shape | Same parts and holes as trusted fonts, and closest to the right letter. Passes when no more letters stand out than in a middle trusted font held against the others. Trusted fonts are measured, never copied |
| 4 Real text | Direction, joining and marks; nothing touches or leaves the line |
| 5 Native readers | Ideally two, one a type designer. Roger sends the test page |

```sh
apt-get install tesseract-ocr tesseract-ocr-{heb,hye,kat,kor} culmus hunspell-he aspell aspell-hy fonts-dejavu fonts-freefont-ttf fonts-bpg-georgian fonts-nanum fonts-unfonts-core fonts-baekmuk hunspell-ko
python3 tools/build_script.py hebrew         # preview font in build/scripts/
python3 tools/qa_script.py hebrew            # checks 1 to 4 (--only 2 for one of them)
python3 tools/make_reader_page.py hebrew     # page for check 5
```

To add a script: write `tools/script_<name>.py` like `script_hebrew.py`, then add it to `TAGS` in `build_script.py` and to
`SCRIPTS` in `qa_script.py` and `make_reader_page.py`.

When readers approve a script, it joins the main fonts with a row in `GROUPS` in `tools/webfonts.py`, limits in `PART_LIMIT_KB` in
`tools/qa_optimise.py` and a block in `tools/make_test_page.py`. Its marks go in its own web file. These scripts have no italic: list
them in `UPRIGHT_ONLY`, test that path, and leave them out of the italic fonts (the build doesn't do that yet).

## Status

**Hebrew: preview, 2026-12-24.** 136 characters: letters, vowel points, Bible accents, Yiddish pairs and wide letters. 22 KB.

- Regular misreads 0.7 letters per 1,000 at 12px, and 0.2 at 16px and 40px. The middle trusted font has 2.6, 0.8 and 0.7.
- Version 2, same day: ז and ד have a longer bar in the light weights (12px misreads at weight 200 fell from 13 to 3 per 1,000), and
  the inner dot has more room in אּ ףּ פּ צּ in bold. The reader test page still shows version 1 while readers use it.
- At weight 800 the double accent U+05A6 is closer than the usual limit at 11px.
- Font Bakery: one failure, the long preview name. It goes away when Hebrew joins Arbux Sans. Its name lookup needs a network this
  build doesn't have.
- Drawn from the character names alone, so ask a reader: the two signs new in Unicode 18 (U+05C8, U+05C9).
- Not tested: two or more accents on one letter, Mono.

**Armenian: preview, 2026-12-24.** 99 characters: both cases, joined pairs, punctuation, dram and eternity signs. 32 KB.

- Regular misreads 2.8, 1.1 and 1.1 letters per 1,000 at 12, 16 and 40px. The middle trusted font has 3.8, 2.7 and 3.3.
- The reading check found ե drawn like its capital Ե. It now has its own foot.
- In bold, է and its capital Է are easy to swap in a test without context (6 to 8 per 1,000 in all).
- Closer than the usual limit at weight 800: ե, թ and the pair ﬔ at 8px, թ and ﬔ at 11px.

**Georgian: preview, 2026-12-24.** 173 characters: Mkhedruli, its Mtavruli capitals, and the historic Asomtavruli and Nuskhuri. 82 KB.

- Regular misreads 1.0, 0.8 and 0.6 letters per 1,000 at 12, 16 and 40px. Trusted fonts have almost none (0 to 1), so this is a pass
  within the limit, not a tie. The words come from the recogniser's own list, because no Georgian spelling list is packaged.
- The checks led to redrawing კ, პ, ჰ, ჭ, ზ, უ, ფ and გ.
- Mtavruli, Asomtavruli, Nuskhuri and the rare letters ჱ to ჿ have no reading or shape check: the recogniser and most trusted fonts
  don't cover them. They passed completeness and the gap check only, so they need a reader most.
- Closer than the usual limit at weight 800: ჰ ჱ and their capitals, Ჴ, Ჶ at most sizes; a few historic letters at 8 or 11px.

**Korean: draft, 2026-12-25. Check 3 fails.** 11,742 characters: all 11,172 modern syllables, every modern and old letter, circled,
bracketed and half-width forms. 153 KB. Checks 1, 2 and 4 pass.

- How it is built: 1,059 parts are drawn (a letter for each place it can take in the square) and the syllables are put together from
  them, so one better part improves hundreds of syllables. Every syllable is 920 wide, with no kerning.
- **Check 3:** 688 of the 2,350 common syllables stand out. The pass line, the middle trusted font, is 515 (the five score 481 to 1,192).
  Four other plain Korean fonts held against the same five score 441, 497, 547 and 930. Positions were tuned by measurement until
  nothing improved, so what is left needs letters redrawn: ㅎ ㄹ ㅉ ㅊ first. In 42 of the 688, ㅠ or ㅃ keeps a gap where the
  trusted fonts let letters touch. That is on purpose.
- Regular misreads 40.4, 24.7 and 26.4 syllables per 1,000 at 12, 16 and 40px. The middle trusted font has 36.1, 23.0 and 23.0.
- Korean's 12px figure is the average of 11, 11.5, 12, 12.5 and 13px, for every font. One size alone was pixel luck: the same font could
  score 34 at 12px and 64 at 11.5px. At exactly 12px the previous build, nearly the same, scored 41.3 against a limit of 40.5.
- ExtraBold is weak in small text: 56.5 per 1,000 around 12px. 골 and 글 are the pair most often mixed up.
- Check 3 for Korean differs from the other scripts: it counts holes only, puts every font's square on one frame, compares a syllable only
  with those one letter away, and gives weight to the worst 7% of the ink.
- Old letters are drawn singly. Old syllables aren't put together yet. Old letters and signs have no reading or shape check.
- Font Bakery: one failure, characters with no width. They are the invisible fillers and the two old tone marks.
