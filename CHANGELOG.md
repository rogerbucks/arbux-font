# Changes

What changed in each release. `tools/build_release.py` copies the section for the version being released into its notes, and stops if there isn't one.

## Next version

- **Cyrillic ы, Ы, ӹ and Ӹ:** clear room between the bowl and the bar, which nearly touched (Arbux Mono Italic joined them in ExtraBold).
- **Cyrillic б** has an upright stem out of the oval and a bar that lifts at its end, so that it is no longer taken for 6.
- **Alchemy signs 🜆 🜇 🝈 🝫 🝬:** the round part runs on from the top bar without a lump.
- **Arbux Math, square roots:** the root sign has lost its short top bar and runs straight into the bar of the equation, which left a gap and a step on web pages.

## 0.600

**⚠️ Before you update: your text will move.**

- **Lines get taller.** The line height built into the main fonts rises from 1.2 to 1.4 times the text size, about 17%, so that no accent is cut off. Documents and pages that use the fonts' own line height get longer, and page breaks can move. Text with a line height of its own, such as `line-height: 1.5` on a web page, keeps it.
- **Lines get a little longer or shorter.** Letters and spacing changed in every font. Code in Arbux Mono runs 0.8% longer. Arbux Joined is completely redrawn.
- **The a is different.** The simple, handwritten a is now the ordinary one. For the printed a with two levels, switch on `ss02`, which used to do the opposite.
- **On a website,** replace the whole folder, `arbux.css` included. The everyday web files are larger: Arbux Sans goes from 115 to 230 KB.

### New fonts

- **Arbux Narrow:** Arbux Sans in about four fifths of the room, for labels, tables and buttons from 12px up. Every weight, upright and italic.
- **Arbux Math:** for equations on web pages. Brackets, roots, arrows and sums grow with what they hold. One weight.

### Letters

- **One a in every font:** simple and handwritten, with a small tail, upright and italic.
- **No more cut-off accents.** Tall letters such as Ẳ, Ỗ and Ǻ lost their tops in text fields and other tight spaces. Every letter and sign now fits inside the line, in every weight.
- **Letters stand exactly on their lines.** Round letters no longer stick out past the straight ones. In headlines, level strokes are a little thinner and round letters a little taller, so that both look even.
- **Smooth joins at any size.** Strokes meet without bumps or small steps, so that letters also hold up in a logo.
- **Letters that looked alike are further apart:** q has a sharp flick, | is taller than l, 5 differs more from S in bold, and the 0 of Arbux Mono is narrower than O.
- **Accents that look meant:** the tail of ą ę į ų opens to the right, the horn of ơ and ư grows out of the letter, and the two accents of Vietnamese ấ, ầ and ế no longer touch.
- **Arbux Joined is redrawn** in the manner of semi-joined school handwriting, upright and narrower. Letters of one language, such as ß, þ, æ and ł, follow the handwriting taught in that country's schools.
- **Arbux Micro is clearer:** letters and signs that looked the same, such as B and 8, are set again pixel by pixel.
- **More languages:** Romanian, Catalan, Dutch, Turkish and Bulgarian get their own letter forms when the text says its language. Arbux Easy Read and Arbux Narrow have 169 rarer letters, such as Ɓ ɗ ƭ in Fula and ɣ ʋ in Ewe.

### Weight

- **A real ExtraBold.** Its strokes are about 16% thicker in Arbux Sans and Easy Read. In Arbux Mono they are thinner, and even from letter to letter. Arbux Joined follows Arbux Sans, and so do the overseas previews as far as their letters have room: 101 fully, 71 in part, and 23 crowded ones, such as Chinese, stay as they were.
- **Clearer bold:** e, a and s stay open, stroke ends are softer, and below 16px bold gets lighter by itself.
- **Everything follows the weight:** mahjong tiles, dominoes, playing cards, chess, music, stars, arrows, the mathematical alphabets and the outlines of Arbux Colour used to have one weight.
- **Thinner strokes for dark backgrounds:** light text on dark looks bolder than it is. A new setting, grade (`GRAD`, 0 to -100), thins the strokes of Sans, Mono, Easy Read and Narrow without moving the text. On a web page, add `class="arbux-dark"`.

### Spacing

- **Even gaps** between letters, also in slanted text and around j, between figures as in 2012, and in number ranges and dates such as 24/7.
- **Greek, Cyrillic, quotes and dashes are fitted to each other** as Latin letters are: ГА, Тд, Γα, “A and T-shirt had gaps.
- **Nothing touches:** every pair of letters, figures and marks keeps a gap, in every font, weight and size.
- **Lined-up figures (`tnum`) have one width at every weight,** so a bold total sits under a regular column.
- **Arbux Mono is 625 wide** instead of 620, a whole number of pixels at 16 and 24px, so that copies of a letter look the same.

### Signs and emoji

- **Redrawn as a pen would write them:** Q $ & § @ % ‰ and commas and quotes. “ and ” now hang level.
- **Larger:** + − = < > × ÷ ± ~ ^ # * % and arrows, and • no longer looks like a full stop. Currency signs share one stroke.
- **Fractions you can read:** in ½, ¼, ¾ and in 1/2 with `frac`, the figures stand clear of the bar.
- **Raised and lowered text (`sups`, `subs`) works for letters and signs,** not only for figures. On web pages it covers a to z, figures and + − = ( ).
- **A slashed zero in Sans (`zero`),** off by default. Mono always has one.
- **Underlines sit clear of the letters,** and are as thick as the letters' own stroke. Several _ in a row join into one line, except in Mono.
- **Larger emoji:** 25% larger, with a dark outline on every page. 🙏 and 🤷 are redrawn, and playing cards have more room.

### For websites and design apps

- **Steadier web pages:** `arbux.css` has a stand-in for each text font, a font the device already has, scaled to fit. Paragraphs then rarely change height when Arbux arrives.
- **Clean outlines:** in the single-weight fonts each letter is one clean shape, so text turned into outlines in a design app has no stray overlaps or specks.
- **The fonts carry their credit:** "Designed & directed by Roger Bucks, drawn with Claude".

### Previews of other writing systems

- **Chinese characters follow the language of the text.** Chinese 1 to 5 now hold the forms of Taiwan, Japan and Korea beside those of China, for characters such as 直, 骨, 令 and 角. Before, they mixed the styles.
- **Even lines:** all 195 fonts share seven line heights instead of 64, so lines stay even when a page mixes scripts, and long tails stay inside the line. Their underlines are clear of the letters too.
- **Vertical text** in Chinese, Japanese and Korean has proper spacing.
- **Redrawn:** the twelve weakest scripts, such as Jurchen, Yezidi, Odia and Bopomofo, and a short stroke in more than 800 Chinese characters.
- **Fixed:** ᥓ and ᥔ in Tai Le and the digit 𑥔 in Dives Akuru stayed at one thickness in every weight.
- **Newer versions between releases:** the previews now also come out by themselves whenever a drawing changes, one font at a time or all together. [Newest previews](https://github.com/rogerbucks/arbux-font/releases?q=previews).

The reasons behind each change are in the [design history](https://github.com/rogerbucks/arbux-font/blob/main/docs/design-history.md).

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
