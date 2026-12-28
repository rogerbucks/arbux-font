# Changes

What changed in each release. `tools/build_release.py` copies the section for the version being released into its notes, and stops if there isn't one.

## Unreleased

- **Underlines and strike-through lines sit clear of the letters.** They used to be drawn on the baseline, touching the letters. They are now as thick as the letters' own stroke, in every weight.
- **The text cursor leans with italic text.**
- **The fonts name their maker,** and tell apps what kind of font they are, so that a stand-in font is a better match.
- **New font, Arbux Narrow:** Arbux Sans in about four fifths of the room, for labels, tables and buttons from 12px up. The strokes stay as thick; only the letters and the gaps are narrower. Every weight, upright and italic.
- **New font, Arbux Math:** for equations on web pages. Brackets, roots, arrows and sums grow with what they hold. One weight.
- **Thinner strokes for dark backgrounds:** light text on dark looks bolder than it is. A new setting, grade (`GRAD`, 0 to -100), thins the strokes of Sans, Mono, Easy Read and Narrow without moving the text. On a web page, add `class="arbux-dark"`.
- **Lined-up figures (`tnum`) have one width at every weight,** so a bold total sits under a regular column. They used to get wider as they got bolder.
- **A slashed zero in Sans (`zero`),** off by default. Mono always has one.
- **Letter forms for Romanian, Catalan, Dutch, Turkish and Bulgarian,** used when the text says which language it is in. No Bulgarian reader has checked them yet.
- **Steadier web pages:** `arbux.css` has a stand-in for each font, a font the device already has, scaled to fit. Paragraphs then rarely change height when Arbux arrives: about 8 in 100 in our test, against 87.
- **Chinese characters follow the language of the text.** The previews Chinese 1 to 5 now hold the forms of Taiwan, Japan and Korea beside those of China, 3,900 drawings more, for characters such as 直, 骨, 令 and 角. Before, they mixed the styles. Not checked by native readers yet.
- **Chinese, Japanese and Korean previews carry the measures of vertical text,** and have the underline of Arbux Sans and a taller line, 1.405 times the size, so that nothing is cut off.
- **The previews of other writing systems share seven line heights** instead of 64, so lines stay even when a page mixes scripts, and long tails no longer leave the line. Their underlines are clear of the letters too.
- **Arbux Joined is redrawn** with the upright, narrower letters of semi-joined school handwriting. The joins are a little lighter than the letters and end where the pen starts the next letter, and r joins on. The f has no tail, and most of its bar is on the right. Letters of one language, such as ß, þ, æ, œ and ł, follow the handwriting taught in that country's schools.
- **Look-alike letters now block a change on GitHub** instead of only warning.
- **Kerning for Greek, Cyrillic, curly quotes, hyphens and dashes.** Pairs such as ГА, Тд, Γα, “A and T-shirt had gaps; they now close up the way LA, To and "A do. Latin pairs are unchanged.
- **No more cut-off accents.** Tall letters such as Ẳ, Ỗ and Ǻ lost their tops in text fields and other tight spaces. Every letter and sign now fits inside the line, in every weight. The built-in line height rises from 1.2 to 1.4 to make the room, so text that uses the default line height sits on taller lines; text with its own line height does not move. Stacked accents in the bold weights are flatter.
- **Tidier Sans:** 33 letter shapes that only Easy Read shows are no longer inside the installable Arbux Sans.
- **The fonts carry their credit:** "Designed & directed by Roger Bucks, drawn with Claude". The maker code ARBX is gone, because another company owns that name.
- **Letters that looked alike are further apart:** the bar | is taller than l, the bold 0 of Arbux Mono is narrower than O, its bold 5 differs more from S, and the capital I of Arbux Micro no longer reads as J.
- **Smooth joins at any size.** In very large letters, such as a logo, small bumps showed where strokes meet: in D, a, b, d, 2, 5, @, & and most others. They are gone in Sans, Mono, Easy Read, Narrow and Joined, in every weight.
- **A clearer @:** the a runs on into the ring, and the ring stops at the bottom with a clear gap. It used to be a closed circle around the a.
- **Clean outlines for design apps.** Every letter of the single-weight fonts is now one clean shape. Before, @ and a few others kept overlapping strokes, and some carried specks too small to see.

## 0.500

- **Previews of 195 more fonts, in three downloads:** every other writing system in Unicode, from Arabic, Hindi, Thai, Korean, Chinese and Japanese to hieroglyphs and cuneiform. All are drawn for Arbux. They are clearly marked as previews, because people who read them have not checked them yet, and each download lists the known weak spots.
- **Every visible character of Unicode 18 is now in one of the downloads:** 172,372 of them, counting the previews.
- **Arbux Sans, Mono, Easy Read, Joined, Micro and Colour look the same as in 0.400.** Only their version number is new.

## 0.400

- **New font, Arbux Easy Read:** for dyslexic readers, children and schools, and for small print. It is Arbux Sans with b d p q that are not mirror images, a simple a with a small tail that keeps it apart from o, and more room between letters and words. You pick it by name, in any app, with no settings to find.
- **New font, Arbux Joined:** flowing, joined-up school handwriting for about 16px and up, in seven weights, with a slight slant and roomy spacing. It has Latin letters with their accents, figures and common symbols. There is no separate italic.
- **1,661 more characters in Arbux Sans and Arbux Mono:** the pictures of old home computers, chess in every turn and colour, Chinese chess, the newest letters of phonetics and dialects, counting rods and other old number signs, note heads and pauses, Chinese hexagrams, new currency signs, and the last pictographs. Most other writing systems, such as Arabic, Hindi and Chinese, are not in this release: they are previews until people who read them have checked them.
- **More colour in Arbux Colour:** mahjong tiles, dominoes and Chinese chess pieces.
- **The new emoji of Unicode 18:** lighthouse, meteor, eraser, net, monarch butterfly, pickle, cracking face, and two sideways thumbs in every skin tone.

## 0.300

- **Playing cards:** all 82, with four suits, jokers, the card back and the tarot trumps, in Arbux Sans and Arbux Mono. Arbux Colour has them in colour.
- **Show hidden characters:** a new optional style, `ss03`, puts a small frame where text has invisible characters. People can't see those, but an AI reads them.
- **Lighter pages with emoji or invisible characters:** a joined emoji or a direction mark no longer makes a page download the 430 KB file of rare letters.
- **Fixed:** the box-drawing line ─ was blank in Arbux Micro, and a character that a font doesn't have showed as a solid black block. It is now a hollow box.
- **Safer downloads:** once published, a release can no longer be changed, and GitHub checks that the web fonts match the drawings.

## 0.200

- **New font, Arbux Colour:** all 3,944 emoji of Unicode 17, skin tones and flags included, in flat colours with an outline.
- **Far more characters:** Arbux Sans and Arbux Mono go from 1,110 to 8,211. They now have all of Unicode's Latin, Greek and Cyrillic letters, and maths, arrows, pictographs, music, mahjong tiles, dominoes and alchemy signs.
- **Easier to tell apart in bold:** e from a, 8 from B in Sans, and O from 0 in Mono. In Mono, 1 also has a longer flag, so it reads less like I.
- **Clearer italics:** they lean 12° instead of 9°.
- **Smoother shapes:** 0 and other squarish curves have no more dents, æ and œ no longer clot, and ♥ is a true curve.
- **Bold gaps stay open** in = ≠ € ŧ ™ @ and ¶.
- **Lighter web pages:** each font is split into groups of characters, and a browser downloads only what a page uses. The everyday Sans file is 110 KB, down from 172 KB.

**If you use the web fonts:** replace the whole folder, and link the new `arbux.css` that comes with it. The everyday file no longer holds Greek, Cyrillic or the rarer symbols.

## 0.100

The first public release: Arbux Sans, Arbux Mono and Arbux Micro.
