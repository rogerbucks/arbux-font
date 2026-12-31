# Overseas scripts

Scripts beyond Latin, Greek and Cyrillic, one at a time. ✅ Roger, 2026-12-24: every one is drawn as an Arbux original, and
nothing is taken from another font. ✅ Roger, 2026-12-25: every script in Unicode, living and historic. All are drawn since
2026-12-27, as 195 preview fonts, and wait for readers.

| Stage | Meaning |
|---|---|
| For review | Passes checks 1 to 4 and waits for native readers (✅ Roger, 2026-12-25: mark them this way). A labelled preview font of its own, a download on the [Releases page](https://github.com/rogerbucks/arbux-font/releases?q=previews), kept out of `fonts/` and `web/arbux.css`. Releases carry it in separate downloads marked Preview (✅ Roger, 2026-12-27) |
| Finished | Native readers approved it. It joins the main fonts |

| Check | How |
|---|---|
| 1 Complete | Every character Unicode lists for the script |
| 2 Reading | Text recognition reads dictionary words; Regular must do about as well as the middle trusted font (within 3 per 1,000, or a quarter) |
| 3 Shape | Same parts and holes as trusted fonts, and closest to the right letter. With one trusted font at most 1 letter in 20 may be closest to another letter; with more, it passes when no more letters stand out than in a middle trusted font held against the others. Trusted fonts are measured, never copied |
| 4 Real text | Direction, joining and marks; nothing touches or leaves the line |
| Description | From Arabic on, a plain text file beside the font says what each character must look like (✅ Roger, 2026-12-25). `qa_describe.py` measures the finished font against it |
| Zoomed in | From Thai on, `qa_zoom.py` looks for dents where strokes meet and strokes that poke into a ring. The other checks work at reading size and miss them. Accepted letters are listed in it with the reason |
| 5 Native readers | Ideally two, one a type designer. Roger sends the test page |

```sh
apt-get install tesseract-ocr tesseract-ocr-{heb,hye,kat,kor,ara,tha,lao,hin,ben,asm,pan,guj,ori,tam,tel,kan,mal,sin,chr} culmus hunspell-he aspell aspell-hy fonts-dejavu fonts-lohit-deva fonts-deva-extra hunspell-hi fonts-beng fonts-beng-extra fonts-lohit-beng-bengali hunspell-bn fonts-guru fonts-guru-extra fonts-lohit-guru fonts-gujr-extra fonts-lohit-gujr fonts-samyak-gujr hunspell-gu fonts-orya fonts-orya-extra fonts-lohit-orya fonts-samyak-orya fonts-lohit-taml fonts-samyak-taml fonts-lohit-telu fonts-telu-extra fonts-freefont-ttf fonts-bpg-georgian fonts-nanum fonts-unfonts-core fonts-baekmuk hunspell-ko fonts-noto-core fonts-vazirmatn fonts-thai-tlwg-ttf fonts-lao hunspell-th hunspell-lo fonts-lohit-knda fonts-knda fonts-lohit-mlym fonts-mlym hunspell-ml fonts-lklug-sinhala hunspell-si fonts-lg-aboriginal fonts-ancient-scripts fonts-sil-tagmukay
tools/get_trusted.sh anek-odia oriya baloo-bhaina-2 oriya hind-madurai tamil mukta-malar tamil catamaran tamil baloo-thambi-2 tamil noto-sans-telugu telugu noto-serif-telugu telugu hind-guntur telugu mandali telugu anek-telugu telugu baloo-tammudu-2 telugu noto-sans-kannada kannada noto-serif-kannada kannada baloo-tamma-2 kannada anek-kannada kannada noto-sans-malayalam malayalam noto-serif-malayalam malayalam manjari malayalam baloo-chettan-2 malayalam anek-malayalam malayalam noto-sans-sinhala sinhala noto-serif-sinhala sinhala abhaya-libre sinhala noto-sans-cherokee cherokee noto-sans-lisu lisu noto-sans-osage osage noto-sans-deseret deseret noto-sans-shavian shavian noto-sans-ol-chiki ol-chiki noto-sans-tifinagh tifinagh noto-sans-osmanya osmanya noto-sans-sora-sompeng sora-sompeng noto-sans-mro mro noto-sans-wancho wancho noto-serif-toto toto noto-sans-bassa-vah bassa-vah noto-sans-nag-mundari nag-mundari noto-sans-elbasan elbasan noto-sans-warang-citi warang-citi noto-sans-sunuwar sunuwar noto-sans-pau-cin-hau pau-cin-hau noto-sans-vai vai noto-sans-thaana thaana noto-sans-nko nko noto-sans-adlam adlam noto-sans-hanifi-rohingya hanifi-rohingya noto-sans-medefaidrin medefaidrin noto-sans-tai-le tai-le noto-sans-kayah-li kayah-li noto-sans-rejang rejang noto-sans-buginese buginese noto-sans-hanunoo hanunoo noto-sans-tagalog tagalog noto-sans-tagbanwa tagbanwa noto-sans-buhid buhid noto-sans-new-tai-lue new-tai-lue noto-sans-tai-viet tai-viet noto-sans-sundanese sundanese noto-sans-limbu limbu noto-sans-meetei-mayek meetei-mayek noto-sans-lepcha lepcha noto-sans-cham cham noto-sans-mandaic mandaic noto-sans-batak batak noto-serif-yezidi yezidi noto-sans-tangsa tangsa noto-sans-pahawh-hmong pahawh-hmong noto-serif-nyiakeng-puachue-hmong nyiakeng-puachue-hmong noto-serif-np-hmong nyiakeng-puachue-hmong noto-sans-syloti-nagri syloti-nagri noto-sans-saurashtra saurashtra noto-sans-gunjala-gondi gunjala-gondi noto-sans-masaram-gondi masaram-gondi noto-sans-chakma chakma noto-serif-todhri todhri      # fonts that are not packages, for checking only
python3 tools/fit_overseas.py hebrew         # after a drawing changed: how bold each letter can get without closing up
python3 tools/build_script.py hebrew         # preview font in build/scripts/
python3 tools/qa_script.py hebrew            # checks 1 to 4 (--only 2 for one of them)
python3 tools/qa_describe.py arabic          # the font against docs/scripts/arabic.txt (--trusted tests the file on trusted fonts)
python3 tools/qa_zoom.py thai faults.png     # faults that only show when zoomed far in, circled in a picture
python3 tools/make_reader_page.py hebrew     # page for check 5
```

To add a script: write `tools/script_<name>.py` with a `SCRIPT` line, which the tools read by themselves (see "The smaller scripts"). Only the first scripts, such as
Hebrew, are listed by hand in `TAGS` in `build_script.py` and in `SCRIPTS` in `qa_script.py` and `make_reader_page.py`.

## Checked by GitHub
✅ Roger, 2026-12-26: GitHub tests each script before it goes in, with known misses listed openly. ✅ Roger, 2026-12-28: only the drawings stay in the
repository. The built preview fonts are downloads, and old ones can be deleted at any time.

1. When the script is ready, run `python3 tools/check_script.py <name> --save`. It builds the font in `build/scripts/`, runs every check and lists its
   characters in `docs/preview-characters.txt`.
2. If it names a new miss, fix it, or add `--list` and write the reason in `docs/known-misses/<name>.txt`.
3. A new script has the line height of Arbux Sans until its words are measured: run `python3 tools/previews.py get`, then `python3 tools/fit_lines.py`. If the
   script's line in `tools/line_heights.txt` is not `even`, build it again.
4. Commit the drawing, `docs/scripts/`, `docs/known-misses/` and `docs/preview-characters.txt` and `tools/line_heights.txt` together, never the font. GitHub repeats the checks (`docs/checks.md`).
5. After the merge, the next nightly run of the Previews workflow publishes the new font. To have it sooner: Actions, Previews, Run workflow, on `main`.

`python3 tools/previews.py get` puts the newest published set in `preview/` on your machine, for the gallery and other tools. Add script names to get only those.

## The gallery
A private page for Roger with every script: letters, text, weights, a box to type in, check results and weak spots. `tools/make_gallery.py`
builds it from the preview fonts and this file, so nothing on it is written by hand.

1. With the drawing: put one line in `tools/script_<name>.py`, `GALLERY = ("Africa", None, "ꕙꔤ")`: the part of the world (as in `WHERE` in
   `tools/make_gallery.py`), the languages (`None` takes them from the first line of the file), and its own name or another real word (`None` shows its first letters).
   After the merge, build from the latest `main` only: several people draw at once, and an older branch would drop the others' scripts from the list.
2. `python3 tools/previews.py get`, then `python3 tools/make_gallery.py --fonts preview <folder with the fonts that are not published yet> --links links.json` (half a minute). It names every script it left out.
   A check shows as passed only if neither the results row nor `docs/known-misses/<name>.txt` says otherwise.
3. Republish to the same artifact: `index.html` (it holds the list), `results.json` (the check results of every script) and the changed files in
   `build/gallery/scripts/`, one for each script, font included.

Sample text is Article 1 of the Universal Declaration of Human Rights where a translation in the script could be found
(`tools/gallery_passages.json`, from the npm package `udhr`). The other scripts show their test letters, and the page says so.

## The smaller scripts
Small alphabets are drawn with `tools/alphabet.py`: each letter is one line of text in `tools/script_<name>.py`, next to the plain words for
its description file and the settings for the checks (`QA`). `python3 tools/make_description.py <name>` writes `docs/scripts/<name>.txt`.
`python3 tools/make_reader_page.py small` puts the reader tests of all of them on one page.

A new script names itself: a line `SCRIPT = dict(tag="todr", lang="sq-Todr", name="Two Words", rtl=True)` in its module gives the OpenType tag, and
the language for the shared reader page; `name` and `rtl` only where needed. Results of scripts drawn from 2026-12-26 on are in `docs/overseas/`, one
file for each group of scripts, so that groups can be drawn at the same time without editing the same table.

No text recogniser knows most of these scripts. Check 2 then matches every letter, small and softened, against all letters of the trusted
fonts, and passes when no more letters look like the wrong one than the trusted fonts show among themselves (1 in 20 with one trusted font).
Font Bakery also reports `descent` for scripts that have nothing below the line, such as Deseret and Wancho; that goes away inside the main fonts.
Several have only one or two published fonts, so their shapes rest on less evidence than the big scripts.

All of these are **for review**:

| Script | Characters | Check 2, Regular, per 1,000 at 12, 16, 40px (middle trusted font) | Known weak spots |
|---|---|---|---|
| Cherokee, 2026-12-25 | 172, both cases | reading: 0.6, 0.0, 1.1 (0.8, 0.3, 0.0) | None found |
| Lisu, 2026-12-25 | 49 | matching: 16, 41, 24 (61, 61, 61) | None found. Many letters are Latin capitals turned round |
| Osage, 2026-12-25 | 72, both cases | matching: 28, 28, 0 (one font) | The accents that Osage puts over vowels are not in the preview yet |
| Deseret, 2026-12-25 | 80, both cases | matching: 175, 188, 162 (388, 425, 400) | None found |
| Shavian, 2026-12-25 | 48 | matching: 0, 0, 0 (one font) | None found |
| Ol Chiki, 2026-12-25 | 48 | matching: 0, 0, 0 (0, 0, 0) | None found |
| Tifinagh, 2026-12-25 | 59, with the Tuareg letters | matching: 235, 196, 201 (402, 384, 393) | The joined pairs of Tuareg writing are not in the preview yet |
| Osmanya, 2026-12-25 | 40 | matching: 125, 75, 100 (150, 138, 125) | ExtraBold: 𐒁, 𐒋 and 𐒎 are dense |
| Sora Sompeng, 2026-12-25 | 35 | matching: 57, 29, 29 (one font) | 𑃶 and 𑃹 look alike |
| Mro, 2026-12-25 | 43 | matching: 24, 24, 24 (0, 0, 0) | 𖩀 is matched with 𖩉 |
| Wancho, 2026-12-25 | 59, with four tones | matching: 18, 18, 18 (one font) | Letters that differ only by a dot are close at small sizes |
| Toto, 2026-12-25 | 31, with the rising tone | matching: 33, 33, 33 (one font) | None found |
| Bassa Vah, 2026-12-25 | 36, with five tones | matching: 0, 0, 0 (0, 0, 0) | None found |
| Nag Mundari, 2026-12-25 | 42, with four marks | matching: 0, 0, 0 (one font) | None found |
| Elbasan, 2026-12-25 | 40 | matching: 0, 0, 0 (0, 0, 0) | None found. Historic script, so scholars rather than native readers |
| Warang Citi, 2026-12-25 | 84, both cases | matching: 0, 12, 0 (0, 0, 0) | The sacred sign om is simpler than in print |
| Sunuwar, 2026-12-25 | 44 | matching: 0, 0, 0 (one font) | None found |
| Pau Cin Hau, 2026-12-25 | 57, with 20 tone signs | matching: 0, 0, 0 (0, 0, 0) | None found |
| Vai, 2026-12-25 | 300 signs | reading by letter shape: 3, 3, 0 (0, 0, 0) | Dense: ExtraBold keeps every gap by taking on less weight in about 30 signs |
| Thaana, 2026-12-25 | 50, with 11 vowel signs | matching: 423, 449, 474 (756, 782, 808) | Trusted fonts slant and shape the letters so differently that matching says little: a reader's view matters most here |
| N'Ko, 2026-12-25 | 62, with 10 signs | matching: 39, 10, 10 (29, 19, 19) | Letters join along the line. The tone signs are narrower than in print, so that they stay apart over ߊ |
| Adlam, 2026-12-25 | 88, both cases, with 7 signs | matching: 0, 0, 0 (0, 0, 0) | Letters join along the line |
| Hanifi Rohingya, 2026-12-25 | 50, with 4 signs | matching: 22, 22, 22 (0, 0, 0) | Letters join along the line. Zoomed in, the foot of some joined letters shows a dent of a few thousandths of an em |
| New Tai Lue, 2026-12-26 | 83 | matching: 325, 313, 307 (458, 476, 500) | The two trusted fonts draw the letters differently, so matching says little |
| Tai Viet, 2026-12-26 | 72, with 9 signs | matching: 0, 0, 16 (0, 0, 0) | The opening sign ꫞ is a small picture with 13 pieces, crowded below 16px |
| Sundanese, 2026-12-26 | 72, with 16 signs | matching: 18, 0, 0 (0, 0, 0) | ExtraBold: ᮅ looks close to the digit ᮳, and ᳂ to ᳁, at small sizes |
| Limbu, 2026-12-26 | 68, with 24 signs | matching: 0, 0, 0 (0, 0, 0) | The upper sign of ᤥ and ᤦ sits at a fixed place, so over narrow letters it is not quite in the middle |
| Meetei Mayek, 2026-12-26 | 79, with 17 signs | matching: 0, 0, 0 (0, 0, 0) | None found |
| Lepcha, 2026-12-26 | 74, with 22 signs | matching: 0, 0, 0 (0, 0, 0) | None found |
| Cham, 2026-12-26 | 83, with 19 signs | matching: 0, 0, 0 (30, 30, 30) | Two digits have the shape of a letter in every font. Signs below stand under the hook at the end of a letter, further to the right on letters with a tail |
| Mandaic, 2026-12-26 | 29, with 3 signs; the letters join | matching: 0, 0, 0 (0, 0, 0) | None found |
| Batak, 2026-12-26 | 56, with 14 signs | matching: 12, 12, 12 (12, 12, 12) | None found |
| Yezidi, 2026-12-27 | 47, with 2 signs | matching: 22, 0, 0, passed (one trusted font) | Compared with the Unicode chart. Seven letters redrawn on 2026-12-27 (𐺔 𐺝 𐺞 𐺟 𐺣 𐺤 𐺥). The only published font is drawn with a broad pen; ours has an even stroke. It used to be listed twice, in two versions, which asked for an impossible 0. A native reader should look at these seven first |
| Tangsa, 2026-12-26 | 89 | matching: 0, 0, 0 (one font) | None found |
| Pahawh Hmong, 2026-12-26 | 127, with 7 signs | matching: 0, 0, 0 (0, 0, 0) | The clan signs 𖭽 and 𖮋 differ only by a small triangle |
| Nyiakeng Puachue Hmong, 2026-12-26 | 71, with 7 signs | matching: 16, 0, 0 (0, 0, 0) | ExtraBold: nine curls close up |
| Syloti Nagri, 2026-12-26 | 45, with 9 signs | matching: 0, 28, 0 (0, 0, 0) | Letters hang from a line that joins them, as in Bengali. No joined letters (conjuncts) are drawn: the joining sign shows above, as the published font does for all but a few pairs |
| Saurashtra, 2026-12-26 | 82, with 20 signs | matching: 0, 0, 0 (0, 0, 0) | A second vertical bar touches a vowel sign only in text that never occurs |
| Gunjala Gondi, 2026-12-26 | 63, with 12 signs | matching: 0, 0, 0 (0, 0, 0) | In a joined pair the first letter loses the top of its right stem |
| Masaram Gondi, 2026-12-26 | 75, with 17 signs | matching: 0, 18, 0 (0, 0, 0) | Vowel signs stand on the bar of the letter. In a joined pair the first letter loses that bar |
| Chakma, 2026-12-26 | 71, with 19 signs | matching: 0, 0, 0 (0, 0, 0) | 𑅇 is close to 𑄝 in small text; they differ by one bar. In a joined pair the second letter stands small below; ya, ra and wa have forms of their own there |
| Todhri, 2026-12-26 | 52 | matching: 0, 19, 0 (one font, a serif) | 𐗉 and 𐗤 are a stem and a ring with a dot above, which the matching test mixes up with the same letters without the dot. Only one design to compare with, and it has thick and thin strokes |
| Medefaidrin, 2026-12-25 | 91, with 32 capital and small letters and 20 digits | matching: 0, 0, 0 (0, 0, 0) | Only one design to compare with, so ours follows its skeleton closely |
| Tai Le, 2026-12-25 | 35 | matching: 0, 0, 0 (0, 0, 0) | None found |
| Kayah Li, 2026-12-25 | 47, and the full stop | matching: 0, 0, 0 (0, 0, 0) | Tone signs under a letter with a tail sit lower than the usual line. The tones only follow vowels, which have no tail |
| Rejang, 2026-12-25 | 37 | matching: 21, 21, 21 (42, 42, 42) | The two trusted fonts draw ꤽ differently; ours follows the newer one |
| Buginese, 2026-12-25 | 30 | matching: 0, 0, 0 (0, 0, 0) | None found |
| Tagalog (Baybayin), 2026-12-25 | 23, and 2 punctuation marks | matching: 0, 0, 0 (95, 95, 95) | The two newest letters, ᜍ and ᜟ, are hard to compare: few fonts have them |
| Hanunoo, 2026-12-25 | 21, and 2 punctuation marks | matching: 0, 0, 0 (0, 0, 0) | The sign that takes the vowel away stands after its letter; in print it reaches under it |
| Buhid, 2026-12-25 | 20 | matching: 0, 0, 0 (0, 0, 0) | None found |
| Tagbanwa, 2026-12-25 | 18 | matching: 0, 0, 0 (0, 0, 0) | None found |

## Zoomed in: the clean-up round
The zoom check came with Thai. Run on the earlier scripts (2026-12-25) it marked 8 drawings in Hebrew, 14 in Armenian, 32 in Georgian,
132 in Korean and 252 in Arabic, and later 23 in Kayah Li, Sundanese and Rejang. Cleaned up on 2026-12-26: curled tips in Georgian and Armenian,
the ring of middle م and the slanting stroke of ج ح خ in Arabic (its S-bend had been flattened), the bar of ㅋ in Korean, and tails and joints in the rest.
What is left are corners in bold and joints of two strokes, looked at and listed with a reason in `ACCEPTED` in each script's module. The Hebrew page that
readers are testing still shows the first version.

## The bold round
On 2026-12-26 the checks still marked about 600 forms in 58 of the scripts above, nearly all in ExtraBold: a loose end ran into its neighbour and closed a gap, or two
pieces ran together. What changed:
- **About 360 letters redrawn.** `e` and `b` in `tools/alphabet.py` pull a loose end back, only in bold where that is enough. The densest letters take on less weight, or got more room.
- **Two wrong shapes put right:** New Tai Lue ᦄ had its lower curl the wrong way round, and Balinese ᬽ lacked the loop above.
- **Sinhala's old numbers** 8, 10, 30, 50, 70, 100 and 1,000 keep their gaps, and so does ඹ in bold.
- **Bassa Vah's tone marks** are thinner, as in print, so they no longer touch their vowel.
- **Description files** of ten scripts were wrong where the published font misleads: it fills in a loop, or shows a dotted circle. `CORRECTIONS` in each module gives the reason.
- **Check 3** cut off the tops of tall letters in six scripts. They get more room (`pad`), which also tells 𖭽 from 𖮋 and 𑵧 from 𑵨.
- **Kayah Li** ꤍ ꤑ ꤕ ꤞ ꤢ open wider in ExtraBold. They looked like the digit ꤀.
- **Smooth ends between Regular and ExtraBold.** An end that is pulled back may turn at most 20 degrees (`FACE` in `tools/alphabet.py`). More left a rough end at SemiBold.
  The zoom check looks only at the main weights, so look at weight 600 too.

When a check passes, look as well: pulling back an end that stands on another stroke breaks the
letter, and the count of rings can still be right.

When readers approve a script, it joins the main fonts with a row in `GROUPS` in `tools/webfonts.py`, limits in `PART_LIMIT_KB` in
`tools/qa_optimise.py` and a block in `tools/make_test_page.py`. Its marks go in its own web file. These scripts have no italic: list
them in `UPRIGHT_ONLY`, test that path, and leave them out of the italic fonts (the build doesn't do that yet).

## Status

**Hebrew: for review, 2026-12-24.** 136 characters: letters, vowel points, Bible accents, Yiddish pairs and wide letters. 22 KB.

- Regular misreads 0.7 letters per 1,000 at 12px, and 0.2 at 16px and 40px. The middle trusted font has 2.6, 0.8 and 0.7.
- Version 2, same day: ז and ד have a longer bar in the light weights (12px misreads at weight 200 fell from 13 to 3 per 1,000), and
  the inner dot has more room in אּ ףּ פּ צּ in bold. The reader test page still shows version 1 while readers use it.
- At weight 800 the double accent U+05A6 is closer than the usual limit at 11px.
- Font Bakery: one failure, the long preview name. It goes away when Hebrew joins Arbux Sans. Its name lookup needs a network this
  build doesn't have.
- Drawn from the character names alone, so ask a reader: the two signs new in Unicode 18 (U+05C8, U+05C9).
- Not tested: two or more accents on one letter, Mono.

**Armenian: for review, 2026-12-24.** 99 characters: both cases, joined pairs, punctuation, dram and eternity signs. 32 KB.

- Regular misreads 2.8, 1.1 and 1.1 letters per 1,000 at 12, 16 and 40px. The middle trusted font has 3.8, 2.7 and 3.3.
- The reading check found ե drawn like its capital Ե. It now has its own foot.
- In bold, է and its capital Է are easy to swap in a test without context (6 to 8 per 1,000 in all).
- Closer than the usual limit at weight 800: ե, թ and the pair ﬔ at 8px, թ and ﬔ at 11px.

**Georgian: for review, 2026-12-24.** 173 characters: Mkhedruli, its Mtavruli capitals, and the historic Asomtavruli and Nuskhuri. 82 KB.

- Regular misreads 1.0, 0.8 and 0.6 letters per 1,000 at 12, 16 and 40px. Trusted fonts have almost none (0 to 1), so this is a pass
  within the limit, not a tie. The words come from the recogniser's own list, because no Georgian spelling list is packaged.
- The checks led to redrawing კ, პ, ჰ, ჭ, ზ, უ, ფ and გ.
- Mtavruli, Asomtavruli, Nuskhuri and the rare letters ჱ to ჿ have no reading or shape check: the recogniser and most trusted fonts
  don't cover them. They passed completeness and the gap check only, so they need a reader most.
- Closer than the usual limit at weight 800: ჰ ჱ and their capitals, Ჴ, Ჶ at most sizes; a few historic letters at 8 or 11px.

**Korean: for review, 2026-12-25.** 11,742 characters: all 11,172 modern syllables, every modern and old letter, circled, bracketed and
half-width forms. 170 KB. Checks 1 to 4 pass.

- How it is built: 1,059 parts are drawn (a letter for each place it can take in the square) and the syllables are put together from
  them, so one better part improves hundreds of syllables. Every syllable is 920 wide, with no kerning. `tools/korean_fit.py` holds
  small measured corrections to each first letter's box.
- **Reading:** Regular misreads 43.0, 24.7 and 23.0 syllables per 1,000 at 12, 16 and 40px. The middle trusted font has 36.1, 23.0 and 23.0.
  Korean's 12px figure is the average of 11, 11.5, 12, 12.5 and 13px, for every font, because one size alone was pixel luck: the same
  trusted font scores 34 at 12px and 64 at 11.5px.
- **Shape:** 489 of the 2,350 common syllables stand out. The middle trusted font has 557 (the five score 523 to 1,231).
  **This pass depends on how the fonts are lined up.** The check first used the middle edges of all syllables, which jump
  between two groups of syllables and made Arbux about 5% too wide. It now uses the outer edges, for every font. By the old line-up Arbux
  has 613 and the middle trusted font 515. Letter positions were also tuned with this same measure, so the reader matters most here.
- Korean's shape check differs from the other scripts: it counts holes only, compares a syllable only with those one letter away, and gives
  weight to the worst 7% of the ink. ㅠ and ㅃ keep a gap where trusted fonts let letters touch. That is on purpose.
- ExtraBold is weak in small text: 54.8 per 1,000 around 12px. 골 and 글 are often mixed up in bold.
- Old letters are drawn singly. Old syllables aren't put together yet. Old letters and signs have no reading or shape check.
- Font Bakery: three failures. The long preview name; characters with no width (invisible fillers and two old tone marks); and shared
  pieces inside shared pieces, which keeps the file small but which some old software may draw wrongly. Fix or accept that before Korean joins the main fonts.

**Arabic: for review, 2026-12-25.** 1,452 characters, every one Unicode lists: letters for Arabic, Persian, Urdu and the other languages
that use the script, vowel and Quran marks, numbers, phrase signs, maths letters. 261 KB. Checks 1 to 4 and the description check pass.

- A plain, level style (Naskh made simple), like the trusted fonts it is measured against. It is not the sloping Nastaliq style many
  Urdu readers prefer for books.
- **Reading:** Regular misreads 6.2, 1.5 and 0.0 letters per 1,000 at 12, 16 and 40px. The middle trusted font has 8.7, 1.7 and 1.2.
  The recogniser sometimes drops a whole line, so the check now also reads line by line at three sizes and keeps the best, for every font.
- **Shape:** 10 of 36 letters stand out. The five trusted fonts have 7, 8, 11, 12 and 20.
- **Description:** `docs/scripts/arabic.txt` covers 269 letters. All 889 forms (alone, end, middle, start) match it at weights 200, 400
  and 800: signs above and below, loops, height, depth, joins. What it can and can't show:
  - It was written before drawing, then tested on trusted fonts, which exposed 9 mistakes in it. DejaVu now disagrees with it 0 times,
    Vazirmatn 2, Noto Sans 19 (mostly dots that touch). Two traditional book fonts disagree over 370 times.
  - The drawing code places each letter's signs from this same file. So a wrong sign in the file would be wrong in the font too, and
    only trusted fonts and readers can catch it.
- Lam and alef join into one shape by a font rule, with any marks or dotted variants. Letters that don't join are kerned so that a
  gap inside a word doesn't look like a space.
- **Drawn from the character name alone,** because no picture could be reached: the crown letters U+10ED9 to U+10EEE, the crown mark
  U+10EF9, and U+10ED0. Compare them with the Unicode chart before Arabic is finished.
- ExtraLight is weak in small text: 22.3 per 1,000 at 12px. Phrase signs are dense in small sizes.
- Numbers, marks, phrase signs and rare letters have no reading check. Marks were checked for touching and position only.
- Font Bakery: one failure, the long preview name.

**Thai: for review, 2026-12-25.** 86 characters, every one Unicode lists as Thai (the baht sign ฿ was already in Arbux Sans). 47 KB. Checks 1
to 4, the description check and the zoom check pass.

- Traditional rings, not the loopless modern style, because the rings are what tells ค from ด and ข from บ.
- **Reading:** Regular misreads 21.2, 12.3 and 10.7 letters per 1,000 at 12, 16 and 40px. The middle trusted font has 25.5, 9.6 and 8.6,
  so this is a narrow pass within the limit, not a tie (the 16px limit is 12.6). The first drawing had about 47 at 40px. That led to new heads for ข ฃ ช ซ ฆ ฑ and new shapes for ง
  and several small signs.
- **Shape:** 8 of 55 letters stand out. The five trusted fonts have 5, 6, 10, 11 and 12.
- Weak spot: in bold, ช is easy to read as ซ without context (the notch is the only difference).
- ญ and ฐ lose their lower part before a sign below, by a font rule. ฎ and ฏ keep theirs, so ฎุ reaches further down than normal lines allow.

**Lao: for review, 2026-12-25.** 83 characters, every one Unicode lists, with the 14 letters for Pali. 46 KB. Checks 1 to 4, the
description check and the zoom check pass.

- **Reading:** Regular misreads 101.0, 70.2 and 81.4 per 1,000 at 12, 16 and 40px. The middle trusted font has 94.4, 76.8 and 89.1. The
  recogniser is weak at Lao in every font, so this check says less here than for other scripts.
- **Shape:** 8 of 37 letters stand out. The four trusted fonts have 5, 6, 11 and 37. Only those four could be found.
- The Pali letters have no reading or shape check: few fonts have them.
- Vowel signs and tone marks sit over the middle of the letter, and left of a tall stem.

Thai and Lao share `tools/loops.py` (rings, stems, stacked signs). It also joins each ring to its stem without a dent. Their description files were tested on trusted fonts first; Noto Looped
agrees with every line of both. Font Bakery: one failure each, the long preview name.

**Hindi: for review, 2026-12-25.** The Devanagari script, which also writes Marathi, Nepali and Sanskrit. 218 characters: all 165 Unicode
lists for the script and the Vedic signs shared with others, plus about 130 half letters and joined forms. 132 KB.
Checks 1 to 4, the description check and the zoom check pass.

- **Reading:** Regular misreads 10.7, 6.4 and 6.1 letters per 1,000 at 12, 16 and 40px. The middle trusted font has 11.0, 4.3 and 4.9, so this is a pass
  within the limit, not a tie. The first drawing had 27.1, 18.9 and 16.1. What fixed it: the parts under the headline sat too high, and
  the dot below was too close to its letter.
- **Shape:** 1 of 46 letters stands out (न, a tie with म). The five trusted fonts have 1, 3, 4, 4 and 22.
- **Description:** `docs/scripts/hindi.txt` covers 128 characters and 25 joined forms. It was tested on seven trusted fonts before use. All
  153 match at weights 200, 400 and 800.
- **Weak spot:** ExtraBold misreads 16.6 per 1,000 at 12px, mostly the dot above being dropped.
- Joined letters follow plain modern practice: त्त, न्न, श्व and ष्ट stand side by side. Traditional fonts stack some of them. A question for the readers.
- U+11B0A, new in Unicode, was drawn from its name alone: no picture could be reached. Compare it with the Unicode chart before Hindi is finished.
- Vedic signs, small Samaveda letters and head marks have no reading, shape or description check. They were compared by eye with published fonts.
- `tools/hanging.py` holds what other scripts with a headline (Bengali, Gurmukhi and more) can share: the headline that runs through, half letters,
  ra forms, dots below and stacked signs.

**Bengali: for review, 2026-12-25.** The script of Bengali and Assamese. 98 characters: every one Unicode
lists. 170 joined forms. 160 KB. Checks 1 to 4, the description check and the zoom check pass.

- **Reading:** Regular misreads 31.2, 20.6 and 28.2 letters per 1,000 at 12, 16 and 40px. The middle trusted font has 28.6, 19.3 and 28.4.
  The first full drawing had 55.8, 35.0 and 38.4. Small changes were tried letter by letter against the recogniser, on several shapes each.
- **Shape:** 3 of 47 letters stand out (খ, ঢ and ভ). The five trusted fonts have 3, 4, 4, 8 and 14.
- **Description:** `docs/scripts/bengali.txt` covers 123 characters and joined forms. All match at weights 200, 400 and 800.
- **Zoom check:** passes with 107 of 320 drawings accepted as they are, listed with reasons in `tools/qa_zoom.py`. They are small corners where
  strokes meet, mostly in bold joined forms and only seen when zoomed far in. They belong to the later clean-up round.
- **Weak spots:** ূ is read as ু in small text, which happens in trusted fonts too. ExtraBold misreads 38.8 per 1,000 at 12px. The densest joined
  forms in bold (ঞ্জ, ষ্ট, ঙ্ক) fill in at small sizes.
- Joined letters that are clear side by side stay side by side. Those with a form of their own (ক্ষ, জ্ঞ, ঙ্গ, ত্র, হ্ম and more) are drawn as readers know them.
- U+11DF0 and U+11DF1, new in Unicode, were drawn from their names alone: no picture could be reached. Compare them with the Unicode chart
  before Bengali is finished. Font Bakery: one failure, the long preview name.
- The recogniser drops whole lines of Bengali in every font, so `tools/qa_script.py` reads lost lines again word by word.

**Punjabi: for review, 2026-12-25.** The Gurmukhi script. 80 characters, every one Unicode lists. 41 KB. Checks 1 to 4, the description check
and the zoom check pass.

- **Reading:** Regular misreads 14.4, 6.2 and 30.8 letters per 1,000 at 12, 16 and 40px. The middle trusted font has 18.2, 17.0 and 34.9.
- **Shape:** 1 of 44 letters stands out (ਦ, a near tie with ਚ). The four trusted fonts have 2, 2, 4 and 4.
- **Description:** `docs/scripts/punjabi.txt` covers 80 characters and 12 joined forms. All match at weights 200, 400 and 800.
- **Weak spot:** Light misreads about twice as often as Regular.
- ਰ, ਹ, ਵ and ten more letters have a small form that stands under another letter. Trusted fonts disagree about the ten: some show the no-vowel sign.
  A question for the readers.
- `tools/build_script.py` can now leave a gap in the headline. That gap is what tells ਪ from ਧ and ਮ from ਸ.

**Gujarati: for review, 2026-12-25.** 91 characters, every one Unicode lists, 36 joined shapes, 20 letters with ra, and half letters. 75 KB.
Checks 1 to 4, the description check and the zoom check pass.

- **Reading:** Regular misreads 7.0, 6.4 and 7.9 letters per 1,000 at 12, 16 and 40px. The middle trusted font has 11.2, 6.6 and 5.0. At 40px
  that is just inside the limit of 8.0.
- **Shape:** 15 of 47 letters stand out. The four trusted fonts have 13, 20, 24 and 28: Gujarati fonts differ a lot from one another.
- **Description:** `docs/scripts/gujarati.txt` covers 91 characters and 37 joined forms. All match at weights 200, 400 and 800.
- **Weak spots:** Light misreads up to twice as often as Regular. The recogniser reads દ્ધ and દ્વ worse than in trusted fonts. In bold, the stacks
  of ટ ઠ ડ ઢ are dense.
- **Stems end in a small foot**, as in most Gujarati fonts. A vowel sign that hangs from the stem takes the foot's place (glyphs ending in `.f`).
- The six signs for Arabic words (U+0AFA to U+0AFF) are rare. Only one trusted font has them, so compare them with the Unicode chart.

**Odia: for review, 2026-12-27.** 93 characters, every one Unicode lists, 23 joined shapes and small second letters for the rest. 76 KB.
Checks 1 to 4, the description check and the zoom check pass.

- **Reading, read this with care:** Regular misreads 51.5, 29.8 and 28.8 letters per 1,000 at 12, 16 and 40px. Three modern fonts (Noto Sans,
  Anek, Baloo) have 51.9, 44.1 and 40.9 in the middle, and Arbux is judged against those. Three older fonts (Lohit, Samyak, utkal) have 3 to 19.
  The recogniser almost certainly learned Odia from those older fonts, so they are printed but don't count. Reading is therefore a weaker test here than
  for other scripts, and native readers matter more.
- **Shape:** 4 of 48 letters stand out. The trusted fonts have 2 to 9.
- **Description:** `docs/scripts/odia.txt` covers 93 characters and 36 joined forms. All match at weights 200, 400 and 800.
- **Weak spots:** କ and ଜ are close at 12px. Both were opened up on 2026-12-27: ଜ is read for କ half as often. The no-vowel sign is dropped most often. Stacked letters are dense in bold.
- U+0B53 and U+0B54 are new in Unicode and drawn from their names alone (one dot and two dots above). Compare them with the Unicode chart.
- The zoom check accepts 31 drawings by name: corners and small curls, looked at one by one.

**Sinhala: for review, 2026-12-25.** All 111 characters: the Sinhala block and the 20 old Sinhala numbers. Many letters join the signs i, ii, u, uu and the
no-vowel sign in a way of their own, and 13 pairs of letters join. 107 KB. Checks 1 to 4 and the zoom check pass.

- **Reading:** Regular misreads 7.2, 3.3 and 3.8 letters per 1,000 at 12, 16 and 40px. Four trusted fonts have 19.0, 2.6 and 7.3 in the middle.
  16px is above the middle but inside the limit of 5.6. One of the four is an old font (lklug) that the recogniser reads badly.
- **Shape:** 4 of 59 letters stand out. The trusted fonts have 6 to 17.
- **Description:** `docs/scripts/sinhala.txt` covers 691 letters, letters with signs and joined forms. All match, since the bold round of 2026-12-26.
- **What helped most:** measuring where the sign i sits on each letter in the trusted fonts (misreads 50 to 15 per 1,000), a joined ra as wide as its letter (15 to 7),
  and a u sign that starts at the end of the foot line of ල and ද.
- **Weak spots:** bold is dense: ExtraBold misreads 31 per 1,000 at 16px (හ as ඟ, ග as ඟ, a dropped i or no-vowel sign). Light misreads 11 at 40px. The old numbers
  could be compared with one font only.
- The zoom check accepts 33 drawings by name.

**Malayalam: for review, 2026-12-25.** All 118 characters of the Malayalam block, old fractions and measures included, plus 69 joined letters. 85 KB.
Checks 1 to 4, the description check and the zoom check pass.

- **Style:** today's printed style. The signs u, uu and vocalic r stay apart from their letter. The joined letters are the ones that at least three of five
  modern fonts join; any other pair shows the no-vowel sign. The older style with many more joined letters could be added later.
- **Reading:** Regular misreads 3.8, 4.0 and 3.4 letters per 1,000 at 12, 16 and 40px. Seven trusted fonts have 21.9, 6.4 and 6.6 in the middle, from 2 (Noto Sans) to 34.
- **Shape:** none of 56 letters stands out. The trusted fonts have 0 to 5.
- **Description:** `docs/scripts/malayalam.txt` covers 118 characters and 525 letters with signs or joined. All match at weights 200, 400 and 800.
- **What helped most:** building nearly every letter as a row of round arches, and setting words beside a trusted font at once. That showed ര and റ swapped,
  which no other check had named. A doubled pa is read far better with a small second pa below than with a wave on top.
- **Weak spots:** Light misreads 13.8 per 1,000 at 40px, mostly the no-vowel sign. Few people know the old fractions, and few fonts have them to compare.
- The preview has no rupee sign (Font Bakery asks for one); Arbux Sans has it.
- The zoom check accepts 8 drawings by name.

**Kannada: for review, 2026-12-25.** All 92 characters of the Kannada block. Each letter joined with a vowel sign has a shape of its own, 288 in all,
and every letter has a small form for the second place in a joined group. Many parts are shared with Telugu, its sister script. 115 KB.
Checks 1 to 4, the description check and the zoom check pass.

- **Reading:** Regular misreads 5.1, 6.6 and 8.3 letters per 1,000 at 12, 16 and 40px. Seven trusted fonts have 9.0, 6.4 and 6.0 in the middle, from 1 (Noto Sans) to 25.
  40px is close to the limit of 9.0.
- **Shape:** 2 of 48 letters stand out, ಊ and ಸ. The trusted fonts have 1 to 12.
- **Description:** `docs/scripts/kannada.txt` covers 92 characters and 394 joined forms. All match at weights 200, 400 and 800.
- **What helped most:** a second letter's raised arm must stand clear of the first letter, and letters about 9% narrower than Telugu's.
- **Weak spots:** the second letters ನ (read as ಮ) and ಯ. The no-vowel sign is dropped most often.
- **Rare characters** with no or few fonts to compare: U+0CDC (old shri), U+0C84, U+0CDD. ಌ and ೡ differ from font to font.
- ಷ್ಯ touches at the joint, as it does in the trusted fonts.
- The zoom check accepts 24 drawings by name, mostly the inside of small curls in extra bold.

**Telugu: for review, 2026-12-25.** All 101 characters of the Telugu block. Each letter joined with a vowel sign has a shape of its own, 395 in all,
and every letter has a small form for the second place in a joined group. 112 KB. Checks 1 to 4, the description check and the zoom check pass.

- **Reading:** Regular misreads 4.9, 4.9 and 7.2 letters per 1,000 at 12, 16 and 40px. Eight trusted fonts have 6.6, 4.2 and 5.1 in the middle.
- **Shape:** none of 48 letters stands out. The trusted fonts have 0 to 6.
- **Description:** `docs/scripts/telugu.txt` covers 101 characters, 385 vowel forms and joined groups. All match at weights 200, 400 and 800.
  The file was measured on published fonts. It did not say where a vowel sign sits, so signs in the wrong place on ఖ ట ణ బ జ and others were found by
  looking at both side by side. Compare every letter with every sign for the next scripts too.
- **Weak spots:** Light misreads 14.2 per 1,000 at 40px, mostly య read as వ. The no-vowel sign is dropped most often.
- **Rare characters** with few or no fonts to compare: U+0C5C (old shri), U+0C5D, U+0C77 to U+0C7F.
- ష with య or వ, స్కా, షృ and క్ష్మి touch at the joint, as they do in the trusted fonts.
- The zoom check accepts 28 drawings by name, mostly one corner in extra bold ఱ and its vowel forms.

**Tamil: for review, 2026-12-25.** 123 characters: all 72 of the Tamil block and all 51 old fractions and account signs of the Tamil Supplement.
Each letter joined with i, ii, u or uu has a shape of its own, 96 in all, plus க்ஷ and ஸ்ரீ. 88 KB. Checks 1 to 4, the description check and the zoom check pass.

- **Reading:** Regular misreads 0.8, 0.2 and 1.5 letters per 1,000 at 12, 16 and 40px. Eight trusted fonts have 4.4, 2.8 and 3.2 in the middle.
- **Shape:** 1 of 35 letters stands out, ஜ. The trusted fonts have 1 to 7.
- **Description:** `docs/scripts/tamil.txt` covers 123 characters and 98 joined forms. All match at weights 200, 400 and 800. The stems, loops and
  parts in it were measured on five published fonts, not on Arbux.
- **Weak spots:** Light misreads 5.9 per 1,000 at 40px, mostly த read as க. The rupee, month and number signs are dense in bold.
- **The old account signs** (U+11FC0 to U+11FFF) were compared with one font only, Noto Sans Tamil Supplement, because hardly any other font has them.
- The dot over a letter is a round dot. U+0B82, hardly used in Tamil, is a small ring.
- The zoom check accepts 3 rare signs by name.
