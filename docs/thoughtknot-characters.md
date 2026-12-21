# Characters ThoughtKnot needs

Audit of the characters used in ThoughtKnot's UI source (`packages/*/src`, `styles.css`, tests excluded), December 2026.
The fonts must cover these so the app never falls back to another font mid-word.

| Group | Characters | Plan |
|---|---|---|
| Punctuation | § · … ’ ‘ “ ” – — • › « » ¿ ° × − | Core set |
| Latin accents | é ï ö ü ç ø and the pseudo-localisation set (Latin Extended-A, plus ƀ Ɓ Ƈ ƒ Ɠ ƞ Ƥ ɋ Ḓ Ḗ Ḿ Ṽ Ẇ Ẋ Ẏ Ẑ and lower case) | Core set plus a pseudo-loc extension |
| Greek and Cyrillic | α β γ ε η ι κ μ ν ο π ρ τ υ χ; а в е к м н о р с т у х ь ѕ і ј ү һ ӏ ԁ ԛ ԝ | Greek and Cyrillic stage (include ԁ ԛ ԝ ӏ for homoglyph tests) |
| Maths | ≤ ≥ ≠ ≈ ∧ ∨ ¬ ⟦ ⟧ | Core set |
| Arrows | ← ↑ → ↓ ↖ ↗ ↘ ↙ ⇄ ⇅ ⇢ ⟶ ➡ ⤡ ⤢ | Symbol set |
| Numbered | ① to ⑳ | Symbol set |
| Shapes | ─ ━ □ ▲ △ ▴ ▶ ▼ ▾ ◇ ○ ● ◌ ◐ ❚ ⧉ ⛶ | Symbol set |
| UI symbols | ⚠ ℹ ✓ ✕ ✖ ✗ ★ ✦ ⚑ ✎ ⌨ ⌂ ⏱ ⏳ ⏰ ☀ ☁ ☼ ♥ ❤ ♪ ⚡ ✉ | Symbol set, monochrome, Arbux style |
| Emoji | 😀 🔒 🔗 📌 etc. (about 40) | Left to the system emoji font, as agreed |
| Other scripts | Arabic, Hebrew, CJK, Armenian (test data only) | Out of scope; system fallback |

ThoughtKnot uses `--font-interface` and `--font-monospace`, so Arbux Sans and Arbux Mono map straight onto them.
