The [design spec](https://github.com/rogerbucks/arbux-font/blob/main/docs/design-spec.md) holds every rule, and says who decided it. This page is the short version.

## Native readers come first

Text in any language must read naturally and easily to the people who grew up reading it. Each script follows its own conventions. They share a look, but if that look makes reading harder, the reader wins.

## Priorities, in order

When two rules clash, the higher one wins.

| | Priority | In practice |
|---|---|---|
| 1 | 👁️ Clear letters | Each letter can be identified on its own |
| 2 | 🔍 Readable at every size | Shapes and spacing adapt smoothly from tiny to large |
| 3 | ↔️ Even spacing | Gaps look equal to the eye, not just to a ruler |
| 4 | 🙂 Warm look | Rounded and friendly |
| 5 | 📦 Small files | Smaller only if nothing visible changes |

*Example:* joining f and i looks tidy but hides the dot on the i. Clear letters win, so the join is off by default.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/rogerbucks/arbux-font/main/docs/readme/clear-dark.svg">
  <img src="https://raw.githubusercontent.com/rogerbucks/arbux-font/main/docs/readme/clear-light.svg" width="880" alt="Capital I, small l and 1 side by side, then O and 0, B, 8 and ß, and r n next to m. Below, the letters b d p q in the standard shapes and in the dyslexia-friendly shapes.">
</picture>

## What makes it work

- **One drawing, every weight.** Letters are strokes, and the build sets their thickness. A change reaches all weights at once.
- **Signs follow the weight too.** Tiles, cards, chess, music, arrows, stars, the pictures of old computers and the outlines of colour emoji get lighter and bolder with the text. In the maths alphabets a bold letter stays bolder than a plain one at every weight.
- **One design language.** Fifteen rules say how every letter is drawn, and a test measures the letters against them: [the rules, with pictures](https://github.com/rogerbucks/arbux-font/blob/main/docs/design-language.md).
- **Letters that change with size.** Tiny text gets taller, wider-spaced letters. Large text gets tighter spacing. Bold gets lighter in small text, so its gaps stay open.
- **All original.** Published fonts are measured for comparison, never copied.
- **Modest claims.** Research gives some support to wider spacing for dyslexic readers, and little to special letter shapes. Readers will decide: [[Reader tests]].

## Who decides what

| Label in the spec | Meaning |
|---|---|
| ✅ Roger | Decided by Roger, and only Roger changes it |
| 💡 Claude | Claude's choice or advice, not confirmed yet |
| 🔄 In progress | Decided, but not finished in the fonts |

The reading research behind the rules: [docs/research.md](https://github.com/rogerbucks/arbux-font/blob/main/docs/research.md).
