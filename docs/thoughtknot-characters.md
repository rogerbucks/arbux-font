# Characters ThoughtKnot needs

Audit of the characters used in ThoughtKnot's UI source (`packages/*/src`, `styles.css`, tests excluded), December 2026.
The fonts must cover these so the app never falls back to another font mid-word.

**Checked on 30 December 2026:** Arbux Sans has every character named here except the emoji, which are in Arbux Colour. The last column says where each group is.

| Group | Characters | Where it is |
|---|---|---|
| Punctuation | § · … ’ ‘ “ ” – — • › « » ¿ ° × − | Core set |
| Latin accents | é ï ö ü ç ø and the pseudo-localisation set (Latin Extended-A, plus ƀ Ɓ Ƈ ƒ Ɠ ƞ Ƥ ɋ Ḓ Ḗ Ḿ Ṽ Ẇ Ẋ Ẏ Ẑ and lower case) | Core set, and the web group MoreLetters for the rarer ones |
| Greek and Cyrillic | α β γ ε η ι κ μ ν ο π ρ τ υ χ; а в е к м н о р с т у х ь ѕ і ј ү һ ӏ ԁ ԛ ԝ | Greek and Cyrillic, with ԁ ԛ ԝ ӏ for homoglyph tests |
| Maths | ≤ ≥ ≠ ≈ ∧ ∨ ¬ ⟦ ⟧ | Core set |
| Arrows | ← ↑ → ↓ ↖ ↗ ↘ ↙ ⇄ ⇅ ⇢ ⟶ ➡ ⤡ ⤢ | Symbol set |
| Numbered | ① to ⑳ | Symbol set |
| Shapes | ─ ━ □ ▲ △ ▴ ▶ ▼ ▾ ◇ ○ ● ◌ ◐ ❚ ⧉ ⛶ | Symbol set |
| UI symbols | ⚠ ℹ ✓ ✕ ✖ ✗ ★ ✦ ⚑ ✎ ⌨ ⌂ ⏱ ⏳ ⏰ ☀ ☁ ☼ ♥ ❤ ♪ ⚡ ✉ | Symbol set, monochrome, Arbux style |
| Emoji | 😀 🔒 🔗 📌 etc. (about 40) | Arbux Colour, a separate font, or the system emoji font |
| Other scripts | Arabic, Hebrew, CJK, Armenian (test data only) | Preview fonts of their own ([overseas-scripts.md](overseas-scripts.md)), or the system's font |

ThoughtKnot uses `--font-interface` and `--font-monospace`, so Arbux Sans and Arbux Mono map straight onto them.
