# Mongolian

Mongolia and northern China. Drawn for Arbux from its own centre lines. Preview "For review" until native readers approve; nothing is in the shipped fonts.
The columns are explained in [overseas-scripts.md](../overseas-scripts.md).

| Script, date | Characters | Reading and matching checks | Known weak spots |
|---|---|---|---|
| Mongolian, 2026-12-26 | 168 (Mongolian, Todo, Sibe, Manchu and the letters for Sanskrit and Tibetan), drawn as 472 shapes for the start, middle and end of a word | matching: 82, 36, 36. Check 2 not passed: the 12-pixel size is over the limit of 48 (one font to compare with) | Several rare letters differ only by a small tick, and blur into each other at 12 pixels: ᡘ and ᠺ, ᢋ and ᡜ. The stacked opening ornaments 𑙢 to 𑙥 are dense in ExtraBold. 26 of 166 differ from the description in Regular, 36 in ExtraBold |

How it is written: down the page, in columns that run from left to right. The font is drawn lying on its side, and a browser turns it with `writing-mode: vertical-lr`. Without that setting the words lie on their side.

How the letters change: `tools/script_mongolian.py` holds rows of parts for each shape, and the rules that choose between them (place in the word, masculine or feminine word, the letter before, and the variation selectors). On about 28,600 made-up words the rules chose the same shape as the trusted font in more than 99 of 100.

- Several alphabets share one shape (ᠤ and ᠣ, ᡋ and ᠪ, ᡏ and ᠮ). That is how the script is written, so the matching check uses one letter for each shape.
- Our own choice, to be confirmed by a reader: ᠭ before ᠠ, ᠣ or ᠤ in the middle of a word keeps its two dots.
- Round letters with a following round vowel are joined into one shape for the common pairs only; the rare pairs simply stand side by side.

What a reader should look at first: the dots on ᠭ in the middle of a word, the rare letters ᡘ and ᢋ at small sizes, and ᠊ᠩ before other letters in ExtraBold.
