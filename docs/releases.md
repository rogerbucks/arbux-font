# Releases

Installable fonts and editable design files are attached to each
[GitHub release](https://github.com/rogerbucks/arbux-font/releases), not stored in the repository.

| Download | What is in it |
|---|---|
| `Arbux-<version>-TTF.zip` | Variable and single-weight TrueType fonts, and the colour emoji, for installing on Mac and Windows |
| `Arbux-<version>-OTF.zip` | Single-weight OpenType (CFF) fonts, for design and print apps |
| `Arbux-<version>-WOFF2.zip` | Web fonts, the same designs as `fonts/` |
| `Arbux-<version>-sources.zip` | Every master as a UFO (`.ufoz`), with designspace files |

Each zip carries the licence. The TTF and OTF zips also have install steps.

## Making a release

1. Set `VERSION` in `tools/build_var.py`, add a section for it to `CHANGELOG.md` (it goes into the release notes), run `tools/build_all.py` and merge the rebuilt fonts.
2. Push a tag with the same number, for example `v0.100`, or publish a new release with that tag on the
   [Releases page](https://github.com/rogerbucks/arbux-font/releases/new). `.github/workflows/release.yml` builds everything from
   `tools/`, checks it and publishes the release. It stops if the tag and the fonts' version differ.

The version in `VERSION` is what apps show, so raise it for every release.

## Dry run

The workflow also runs on pull requests that change the release tools, and from the Actions tab. Those runs publish
nothing. The files are on the run's page for 7 days. On your own machine:

```sh
python3 tools/build_all.py && python3 tools/build_release.py    # files in build/release/
```

`tools/build_release.py` checks every font before packing: names, version, licence, copyright, embedding rights, and that
each OTF has the same characters, widths and outlines as its TTF.

## Which fonts to install

The variable and single-weight fonts share family names, and so do the TTF and OTF files. Install one set only. The OTF
files have no small-size hinting, so TTF is the better choice on Windows.
