# How to help

Arbux needs people more than code. The computer checks the shapes; only readers can say if they work.

| You are | What helps | Time |
|---|---|---|
| **A reader with dyslexia or low vision, a parent or a teacher** | Say which letters slow you down, and at what size | 5 minutes |
| **A native reader of another writing system** | Look at the [preview font](https://github.com/rogerbucks/arbux-font/releases?q=previews) for your script and name any letter that looks wrong | 10 minutes |
| **A type designer** | Tell us what you would change first, and why | As long as you like |
| **Anyone** | Report a letter that looks wrong or gets cut off, or two that touch | 2 minutes |

**How:** [open an issue](https://github.com/rogerbucks/arbux-font/issues/new). Give the font, the weight, the size, the app, and a picture if you can.
Work that is waiting for people: [issues marked "needs people"](https://github.com/rogerbucks/arbux-font/issues?q=is%3Aissue+is%3Aopen+label%3A%22needs+people%22).

## If you change the code

1. Every shape is drawn in `tools/`. Never edit `fonts/`: it is build output.
2. Copy nothing from other fonts. Arbux is original from the first line; other fonts are only measured.
3. Follow the [design language](docs/design-language.md) and the [design spec](docs/design-spec.md). Rows marked Roger change only when Roger says so.
4. Run `python3 tools/build_all.py` and commit the rebuilt `fonts/` with your change.
5. Open a pull request. The [checks](docs/checks.md) run by themselves.

What you add is published under the fonts' licence, the SIL Open Font License 1.1 (`OFL.txt`).
