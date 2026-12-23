# What makes a font easy to read

Working notes that drive the design rules and the automated checks.

## Letterforms

- **Open apertures** (c, e, a, s) stay readable when blurred or small. Practitioner advice backs avoiding small
  counters that fill in, and thin strokes that break up (Lonsdale, Visible Language 48.3).
- **Character differentiation** improved comprehension in Poulton (1965). Atkinson Hyperlegible applies it on purpose:
  distinct I, l, 1; marked 0; 8 with a wider lower bowl; distinctive i and g.
- **Low stroke contrast** avoids a dazzle effect and survives low-resolution screens.
- **Large x-height** reads bigger at the same point size. Studies that match x-height show no legibility loss, so a
  tall lowercase is a free gain on screen.

## Spacing

- Too tight or too loose both hurt. A working range is 1/8 to 1/3 em between words (Lonsdale review).
- Dyslexia style guides (British Dyslexia Association) ask for slightly wider letter spacing and word spacing about
  3.5 times the letter spacing. Arbux keeps this in its dyslexia stylistic set.

## Reading conditions

- Lowercase reads 10 to 14% faster than all caps. Italics slow reading a little, so italics stay low-slant and open.
- Medium and bold read at the same speed; readers prefer medium. Regular is tuned slightly heavier for screens.

## Production standard

The Google Fonts guide is the quality bar: GF Latin Core glyph set, proportional figures by default with `tnum`,
correct vertical metrics with Use Typo Metrics, installable embedding, OFL name-table text, and Font Bakery passing.

Sources:
- https://eprints.whiterose.ac.uk/82895/11/VisibleLanguage-48-3_28-67-Lonsdale-TypeFeatures.pdf
- https://www.printmag.com/type-tuesday/atkinson-hyperlegible-next-applied-design/
- https://googlefonts.github.io/gf-guide/requirements.html
- https://googlefonts.github.io/gf-guide/qa.html
- https://dyslexiascotland.org.uk/dyslexia-friendly-typed-formats
