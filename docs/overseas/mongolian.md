# Mongolian

Mongolia and northern China. Drawn for Arbux from its own centre lines. Preview "For review" until native readers approve; nothing is in the shipped fonts.
The columns are explained in [overseas-scripts.md](../overseas-scripts.md).

| Script, date | Characters | Reading and matching checks | Known weak spots |
|---|---|---|---|
| Mongolian, 2026-12-26 | 168 (Mongolian, Todo, Sibe, Manchu and the letters for Sanskrit and Tibetan), drawn as 472 shapes for the start, middle and end of a word | matching: 55, 18, 18 (limit 48, and the check allows a quarter more; one font to compare with) | Several rare letters differ only by a tick, so at 12 pixels they need the word around them: ᡘ and ᠺ, ᠳ and ᡖ. In ExtraBold about 80 letters in 1,000 sit closest to a neighbour |

How it is written: down the page, in columns that run from left to right. The font is drawn lying on its side, and a browser turns it with `writing-mode: vertical-lr`. Without that setting the words lie on their side.

How the letters change: `tools/script_mongolian.py` holds rows of parts for each shape, and the rules that choose between them (place in the word, masculine or feminine word, the letter before, and the variation selectors). On about 28,600 made-up words the rules chose the same shape as the trusted font in more than 99 of 100.

- Several alphabets share one shape (ᠤ and ᠣ, ᡋ and ᠪ, ᡏ and ᠮ). That is how the script is written, so the matching check uses one letter for each shape.
- Our own choice, to be confirmed by a reader: ᠭ before ᠠ, ᠣ or ᠤ in the middle of a word keeps its two dots.
- Round letters with a following round vowel are joined into one shape for the common pairs only; the rare pairs simply stand side by side.

What a reader should look at first: the dots on ᠭ in the middle of a word, the rare letters ᡘ and ᢋ at small sizes, and ᠊ᠩ before other letters in ExtraBold.

## Put right on 2026-12-26

- 𑙤 and 𑙥 had rows of curls under them that the Unicode 18 chart does not show. They now have only the hook and its bows.
- The curls of ᢅ and ᢆ, and the hooks of 𑙢 and 𑙣, closed into rings. They now stay open in every weight.
- Dots, dashes and rings touched their letter in ExtraBold (ᠨ ᠱ ᡍ ᢊ ᢔ ᢚ ᢜ ᢝ ᢡ ᢢ ᢤ ᢥ ᠉). They now stand clear of it.
- ᡘ has wider feet, ᢒ a wider opening and ᢋ a hook that turns up, so that they are told apart from ᠺ, ᠪ and ᡜ at 12 pixels.
- The description was measured on the wrong drawing for some letters. The published font keeps another form of 126 letters under the bare code and swaps it when the letter is typed. `AS_TYPED` in `tools/script_mongolian.py` now measures the letter that a reader sees.
