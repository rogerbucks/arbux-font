# Releases

Installable fonts and editable design files are attached to each
[GitHub release](https://github.com/rogerbucks/arbux-font/releases), not stored in the repository.

| Download | What is in it |
|---|---|
| `Arbux-<version>-TTF.zip` | Variable and single-weight TrueType fonts, and the colour emoji, for installing on Mac and Windows |
| `Arbux-<version>-OTF.zip` | Single-weight OpenType (CFF) fonts, for design and print apps |
| `Arbux-<version>-WOFF2.zip` | Web fonts, the same designs as `fonts/` |
| `Arbux-<version>-sources.zip` | Every master as a UFO (`.ufoz`), with designspace files |
| `Arbux-<version>-Preview-Living-scripts.zip`, `-Preview-Chinese-and-Japanese.zip`, `-Preview-Ancient-and-historic.zip` | The overseas scripts, which native readers have not approved yet. Each zip has a list of its fonts and their known weak spots |

Each zip carries the licence. The TTF and OTF zips also have install steps.

## What 1.0 means

✅ Roger, 2026-12-28: each font reaches 1.0 on its own, when it passes its own checks. Arbux Sans and Arbux Mono go first. The others stay labelled "preview" until they pass.

**A preview can be downloaded and used now,** under the same free licence. The label means that its checks by people or on real devices are not finished, so its shapes and spacing may still change.

💡 Claude: the checks below, sorted by font from the list Roger agreed to in [#144](https://github.com/rogerbucks/arbux-font/issues/144).

**Every font**

- The faults from the review of 0.500 that affect it are fixed.
- It passes the automatic checks. Any known problem left is written down with a reason.
- It has been tried in Microsoft Word on Mac and Windows ([#145](https://github.com/rogerbucks/arbux-font/issues/145)), at small sizes on Windows ([#146](https://github.com/rogerbucks/arbux-font/issues/146)), and in Safari, on an iPhone and in Mac apps ([#147](https://github.com/rogerbucks/arbux-font/issues/147)).
- The free trademark registers have been searched for the name Arbux ([#173](https://github.com/rogerbucks/arbux-font/issues/173)). Roger decided against a lawyer.

**And for each font**

| Font | Also needs |
|---|---|
| **Arbux Sans** | A type designer's review ([#148](https://github.com/rogerbucks/arbux-font/issues/148)), reader results ([#149](https://github.com/rogerbucks/arbux-font/issues/149)), and its spacing and weight confirmed by readers ([#150](https://github.com/rogerbucks/arbux-font/issues/150)). Roger signed off the spacing by eye on 2026-12-28 |
| **Arbux Mono** | Nothing more: it shares its design with Sans, so changes from the review of Sans are carried over first |
| **Arbux Easy Read** | Results from dyslexic readers and children ([#149](https://github.com/rogerbucks/arbux-font/issues/149)). It is made from Sans, so Sans passes first |
| **Arbux Narrow** | Readers have tried it ([#171](https://github.com/rogerbucks/arbux-font/issues/171)). It is made from the drawings of Sans, so Sans passes first |
| **Arbux Math** | It has been tried in Word, LibreOffice, Safari and TeX ([#172](https://github.com/rogerbucks/arbux-font/issues/172)) |
| **Arbux Joined** | Results from dyslexic readers and children ([#149](https://github.com/rogerbucks/arbux-font/issues/149)), and joins that work in Word ([#145](https://github.com/rogerbucks/arbux-font/issues/145)). Two fonts, Neat and Quick, will take its place (Roger, 2026-12-29); each then gets this row |
| **Arbux Micro** | Nothing more |
| **Arbux Colour** | Nothing more |
| **Each living script** | Approval by native readers ([#151](https://github.com/rogerbucks/arbux-font/issues/151)) |
| **Each ancient or historic script** | Approval by a specialist ([#154](https://github.com/rogerbucks/arbux-font/issues/154)) |

A new font gets a row here in the pull request that adds it. All fonts share one version number today: [#179](https://github.com/rogerbucks/arbux-font/issues/179) changes that before the first one reaches 1.0.

## Making a release

1. Set `VERSION` in `tools/build_var.py` and in `tools/build_obsidian.py`, add a section for it to `CHANGELOG.md` (it goes into the release notes), update the known issues in `tools/build_release.py`, run `tools/build_all.py` and merge the rebuilt fonts. Then run the Previews workflow on `main`: a new version number counts as a changed drawing.
2. Run the [Release workflow](https://github.com/rogerbucks/arbux-font/actions/workflows/release.yml) on `main` with **draft** ticked. It builds
   everything from `tools/`, checks it and leaves a draft with every file attached. It stops if that version is already published.
3. Open the draft on the [Releases page](https://github.com/rogerbucks/arbux-font/releases) and choose **Publish release**. Publishing makes the tag.

Never publish a release by hand or by pushing a tag: it would have no files, and once releases are locked none can be added.

The version in `VERSION` is what apps show, so raise it for every release.

## The letter picker

A page to find a letter, choose its weight, and copy or download it as an SVG. `python3 tools/make_letter_picker.py` makes it in
`build/picker/` from the fonts in `fonts/variable/`, in about a minute. Run it again after a merge that changes those fonts, then publish the whole
folder. A new family joins the page by itself. The run stops if a letter's merged outline differs from the font.

## The review page

✅ Roger, 2026-12-28: a full list of every character, to give feedback on before a release. `python3 tools/previews.py get`, then `python3 tools/make_review_page.py`
makes it in `build/review/` in about 5 minutes: every character of every main font, the other shapes behind font features, all emoji and all overseas scripts. After a
change to the main fonts alone, add `--main` (about a minute and a half) and publish everything but `packs/`. `--label "0.600 draft"` sets the version shown. The run stops if a character is left out.
The menu has seven kinds of review: letters, pairs, look-alikes, letters in a text, handwriting, every join, and what Roger marked. For a trial of the
handwriting styles in place of Joined, add `--hand <folder>` with `neat.woff2` and `quick.woff2`.

The page needs the `db` capability, with the collections `marks` (what Roger flagged: character, font, weight, reasons, note) and `done` (groups looked through), both written by the owner only.
A flag is stored by font and character code, so flags survive a new version of the page. Keep it private.

✅ Roger, 2026-12-28, also asked for: very large characters, letter pairs inside words (`tools/review_pairs.txt`), look-alikes (`tools/review_lookalikes.txt`). Tapping a character shows everything about it in one view (Roger: no "Look closer" step): the outline, the strokes,
before and after. "Every font and weight" adds words, look-alikes, letter pairs and small sizes in light and dark. The strokes come from the variable fonts, which keep each pen stroke as a shape of its own. Publish `strokes/` and `before/` with the fonts.
For before and after, keep a copy of the `fonts/` of the page Roger looked at (project folder, `arbux/review/before-1`) and pass it as `--before <folder>`. A flag then takes "Fixed" or "Still wrong" (field `verdict`).

✅ Roger, 2026-12-29: a public domain text in many languages, "so that I can see all the different characters in context". `tools/make_texts.py` (part of the page's build) takes the Universal
Declaration of Human Rights in 529 languages and 37 writing systems from the open source package [udhr](https://www.npmjs.com/package/udhr) (MIT licence) and writes `texts/`. Claude chose it: no book is free in
nearly as many languages. It is not in the repository or in any font download. It holds 658 of the 10,309 characters of the main fonts (hidden ones included; 9,954 of them can be seen); the page lists the rest by group. Publish `texts/` with the fonts.

## The website

Roger, 2027-01-01, asked for the review page and the reading tests to be online, with the newest web fonts linked instead of embedded. `tools/make_site.py` puts the site together
in `build/site/` from `build/review/`, `fonts/`, `web/` and `workshop/reader-test/`: about 217 MB, and GitHub allows 1 GB. The Website workflow publishes it from `main` after each release, or when run by hand.

| Address on the site | What |
|---|---|
| `/` | What Arbux is for, its design goals in order, and links to everything else. The words follow `docs/design-spec.md`, sections 1 and 2: change both together |
| `/review/#capitals/0047/sans-i-400` | One character, in one font, slant and weight. `#find=arrow` is a search |
| `/review/` | The review page for everyone. Flags stay in the visitor's browser. "Send feedback" opens a filled-in GitHub issue |
| `/reader-test/`, `/reader-test/settings/` | The two reading tests (#149) |
| `/fonts/`, `/web/arbux.css` | The newest web fonts at an address that stays the same |

- ✅ Roger, 2027-01-01: no database and no personal details on these pages; people send feedback through GitHub issues. So the tests no longer ask for an age, whether reading is hard work, or a
  free note. `tools/make_site.py` stops if a page names another site, can send data, or asks about the person.
- **How answers arrive:** the page fills in a form on GitHub and the visitor submits it. Characters use `.github/ISSUE_TEMPLATE/font-feedback.yml` and go on the board. Reading tests use
  `reading-test.yml`, with the label "reading test", and stay off the board. Someone without an account copies the answers and gives them to whoever sent the link.
- **Address:** arbuxfont.thoughtknot.app (Roger, 2027-01-01). The README links to it.
- **Once:** Settings, Pages, Source: GitHub Actions. Only Roger can do this, and until then a run stops at its last step. Everything on the site is public.
- ✅ Roger, 2027-01-01: Back, Forward and links work in the review page and in the tests. The address of the character goes into the feedback form, so a click on it in the issue opens that character. In a test, Back returns to the step before.
- ✅ Roger, 2027-01-02: the strip at the top of the review page has the view first, then the font, every weight from 200 to 800, and sizes from 1 point. Words, look-alikes and pairs of a
  character are in "Every font and weight", not in Designer, and "Your feedback" is an area of its own. 💡 Sizes go up to 600 points. Up to 6 points the page also enlarges the pixels of each letter, because
  nobody can judge them by eye. Below 5 pixels (about 4 points) the fonts have no design of their own, so the 5 pixel one is used. On a phone the strip is at the bottom.
- ✅ Roger, 2027-01-02: the front page shows every font with what it is for and a sample. Change it together with "Which font do I need?" in the README.
- All links inside the site are relative, so it also works at an address of its own.
- The answers name the version of the fonts, because a release can change the letters between two readers.
- Flags that Roger made on his private page are not in the files, so they can't reach the site.

## The previews

✅ Roger, 2026-12-27: overseas previews go into the release as three separate downloads, clearly marked, and the main fonts stay as they are.
`tools/build_previews.py` takes the newest published set (`tools/previews.py get`), gives the fonts the release's version and writes both lists from `docs/`, so nothing is kept up by hand. A new script
goes with the living ones unless the file names it as historic or Chinese. Before a release, run all scripts once (Actions, Checks, Run workflow, `all`): it shows that every script still passes. Then run the
Previews workflow on `main`: a draft stops if a drawing changed after the newest set was built.

The release workflow installs every variable font, previews included, on a Mac and on Windows and draws a letter with each (`tools/test_install.py`). The draft is made only if that works.

### Between releases

✅ Roger, 2026-12-28: only the drawings are stored in the repository, and the built previews are downloads. The Previews workflow
(`.github/workflows/previews.yml`) builds the scripts that changed, every night and on request. If a font came out different, it publishes a new set:
[all sets](https://github.com/rogerbucks/arbux-font/releases?q=previews). Each is a release of its own, tagged `previews-<date>` and marked as a pre-release,
so "latest release" stays the main fonts. It has every font as a file, three zips, and the commit it was built from.

✅ Roger, 2027-01-01: only the newest set is kept. Once a new set is complete and published, the same run deletes the older ones. It never touches the main
releases, and on a night without a new set it deletes nothing. Never delete the newest set by hand: the tools and the next set start from it.
GitHub [sets no limit](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) on the total size of a release or on downloads.

## Locked releases

With **Enable release immutability** on in the repository's settings, a published release can't be changed: not its files, nor its tag. GitHub
also signs a record of it. To check that a download is the real one:

```sh
gh release verify-asset v0.300 Arbux-0.300-TTF.zip --repo rogerbucks/arbux-font
```

Releases 0.100 and 0.200 came before this. For those, compare the file's SHA-256 with the one on the release's page.

## Dry run

The workflow also runs on pull requests that change the release tools, and from the Actions tab with **draft** left off. Those runs publish
nothing. The files are on the run's page for 7 days. On your own machine:

```sh
python3 tools/build_all.py && python3 tools/build_release.py    # files in build/release/
```

`tools/build_release.py` checks every font before packing: names, version, licence, copyright, embedding rights, and that
each OTF has the same characters, widths and outlines as its TTF.

## Which fonts to install

The variable and single-weight fonts share family names, and so do the TTF and OTF files. Install one set only. The OTF
files have no small-size hinting, so TTF is the better choice on Windows.
