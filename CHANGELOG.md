# Changes

What changed in each release. `tools/build_release.py` copies the section for the version being released into its notes, and stops if there isn't one.

## 0.600

**⚠️ Before you update: lines of text get taller.** The line height built into the main fonts rises from 1.2 to 1.4 times the text size, about 17%, so that no accent is cut off. Documents and pages that use the fonts' own line height get longer, and page breaks can move. Text with a line height of its own, such as `line-height: 1.5` on a web page, stays as it is. Arbux Joined is redrawn, so text set in it runs to new lengths too. Lines of code in Arbux Mono get 0.8% longer, and text in Arbux Sans can run slightly shorter or longer. The switch `ss02` now gives the printed a; it used to give the simple one, which is now the ordinary a. On a website, replace the whole folder, `arbux.css` included.

### New fonts

- **Arbux Narrow:** Arbux Sans in about four fifths of the room, for labels, tables and buttons from 12px up. The strokes stay as thick. Every weight, upright and italic.
- **Arbux Math:** for equations on web pages. Brackets, roots, arrows and sums grow with what they hold. One weight.

### Better letters

- **One a in every font:** Arbux Sans, Mono, Narrow, Math and Easy Read now share the simple, handwritten a with a small tail, upright and italic. The printed a with two levels is still there: switch on `ss02` for upright text, which used to give the simple a. Text in Sans and Narrow can run to slightly different lengths.
- **No more cut-off accents.** Tall letters such as Ẳ, Ỗ and Ǻ lost their tops in text fields and other tight spaces. Every letter and sign now fits inside the line, in every weight. Stacked accents in the bold weights are flatter.
- **Smooth joins at any size.** Letters such as D, a, b, M, 2 and 5 showed small bumps where strokes meet when they were very large, as in a logo.
- **A clearer @:** the ring stops short of the a at the bottom, so the gap stays open in the boldest weight.
- **Accents that look meant:** the tail of ą ę į ų ǫ was the wrong way round, so į looked like j. It now opens to the right and grows out of the letter, and so does the horn of ơ and ư.
- **Clear Vietnamese accents:** in ấ, ầ, ế, ồ and the others with two accents side by side, the accents touched. Now there is a gap between them at every weight and size.
- **Clean corners:** in Z, z, N, M, 1, 2, 4 and 7, and hundreds of signs, a slanting stroke now runs into the bar or stem it meets without a small step.
- **Letters in the middle of their space:** at large sizes in Sans, Narrow and Easy Read, letters sat about 1% of the text size too far right. The gaps between letters are unchanged.
- **Bold Mono at full height:** in Medium to ExtraBold, letters such as A, H, M and m stopped a little short of the baseline and of their top line. Now they reach both.
- **Accented letters match their plain letter:** in Arbux Mono, í, ĺ, ĵ, Ḿ, ŵ, ẅ and the Greek and Cyrillic letters like them had an older shape than i, l, j, M and w. In bold, Greek letters with two marks (ἄ, Ἄ) were a little light. Every accented letter is now tested against its plain letter.
- **One design language:** fifteen rules, written down with pictures in `docs/design-language.md`, and tested. About 120 letters, most of them rare, were brought in line, such as ß, Ω, &, £, З, ʃ, ħ and đ.
- **Arbux Joined stands on the line:** v, w, r, f and x stopped a little short of the baseline, most in bold, and tails were less deep in bold than in light. Now every small letter reaches its lines in every weight.
- **Signs redrawn as a pen would write them:** Q has a 45 degree leg, which leans with the letter in italic, the line of $ runs all the way through, & is one motion, the two curves of § link up, and “ ” ‘ ’ and commas are one shape instead of a dot with a stroke.
- **Tiles, music and symbols in every weight:** mahjong tiles, dominoes, playing cards, chess, music, hexagrams, stars, weather signs, the mathematical alphabets and the pictures of old computers had one weight. Now they get lighter and bolder with the text around them. In Regular, tiles, cards and chess pieces are a little lighter than before. Arrows, stars, hands and other dark shapes follow too. Bold 𝐀 stays bolder than plain 𝖠 at every weight and has a larger hole, and the lines of old computer pictures still meet.
- **Colour emoji in every weight:** the outlines of Arbux Colour get thinner and thicker with the text, and the colours stay clear. The other weights are in a web file of their own, so pages in Regular load no more than before.
- **Fractions you can read:** in ½, ¼, ¾ and the others, and in 1/2 with `frac`, the figures stand clear of a bar that leans, with the same air on both sides of it. ‰ and ‱ have separate noughts, in Arbux Mono too.
- **A steadier 4:** as wide as the 2, with a lower bar and a larger hole. It looked shorter than the figures beside it, although it wasn't.
- **Nothing touches:** in large bold text, pairs such as TT, LI and TY in Arbux Narrow ran into each other, and so did ľ and ť with a tall letter after them. Every pair of letters, figures and marks now keeps a gap, in every font, weight and size. A 4 after a comma has more room too, as in 2,480.
- **Level quotes:** the opening “ ‘ stood higher than the closing ” ’. All four now hang level with the capitals. In bold, the tails of commas and quotes are shorter and lighter.
- **A longer leg on e, a steadier s:** in bold the leg of e stopped far short of the letter's edge. It now reaches further and turns up towards the bar, and a higher, thinner bar leaves the opening more than twice as tall. The top of s and S sat a little too far left; it now stands over the bottom.
- **Softer bold:** the ends of bold strokes are rounder, half way between flat and round.
- **Larger signs:** + − = < > × ÷ ± are about a third wider, the arrow is longer with a larger head, and the bullet • no longer looks like a full stop. In bold, arrows, stars, boxes and other signs share one stroke, and their heads and holes stay open.
- **Headlines corrected for the eye:** above 24px, level strokes get a little thinner and round letters a little taller, so both look even beside upright strokes and flat letters. Text sizes stay as they are. In Sans, Narrow and Easy Read.
- **Even capitals in bold Mono:** M and W were much thinner than I and L.
- **Larger emoji:** 25% larger, with a white ☁️. The outline is dark on every page, so there are no white outlines on dark pages, and it is no thicker in bold.
- **Clearer Arbux Micro:** ½ has a readable 2, and * has six arms.
- **Round letters stand on the line:** a, b, e, o, t, O, 3 and all other curves went 1% of the text size past every line. Next to n or h that showed as a step. Every letter, capital and figure now ends exactly on its line, except in headlines (above).
- **A more open bold e:** the opening at the bottom of e was nearly closed in ExtraBold. Its tail is now shorter there.
- **Clearer bold in small text:** below 16px, SemiBold, Bold and ExtraBold are drawn with a lighter stroke, so the gaps inside e, a and s stay open. In Sans, Mono, Easy Read and Narrow. Small bold text runs slightly shorter in Sans, Easy Read and Narrow.
- **Even strokes in Arbux Mono:** each letter is now 625 wide instead of 620, a whole number of pixels at 16 and 24px, and at 12 and 20px on Retina screens. Copies of a letter used to look different in small text. Lines of code are 0.8% longer.
- **A flick on q:** the tail of q turns up in a sharp point, so it is no longer the mirror image of p, and it differs more from g. In Sans, Mono, Narrow, Math and Easy Read.
- **Even gaps in slanted text:** tall letters such as d, f and l stood up to 6% of the text size too far left, which tore words like *freedoms* apart. Every slanted letter now stands where its upright letter stands. In upright text, e no longer stands closer to the next letter than o does.
- **Even figures:** in years and prices such as 2012, every pair of figures now has about the same room, and the 0 is a little wider. Figures keep their own width. For columns, `tnum` still gives figures of one width.
- **More languages in Easy Read and Narrow:** 169 rarer letters of living languages, such as Ɓ ɗ ƭ in Fula and ɣ ʋ in Ewe. Web pages load them only when they are used.
- **Rare bold letters as dark as the others:** Ɣ ɣ ɬ ǥ ⱥ Ҵ ҵ and other letters of living languages were too pale in Bold and ExtraBold. Only the line struck through a letter stays a little lighter.
- **Clear signs in Arbux Micro:** *, ", &, @, ©, ½ and about 40 others were lumps of pixels. They are redrawn pixel by pixel.
- **Playing cards with room to breathe:** the rank stood almost against the top edge. Rank and suit now have even space around them, in one colour and in colour, and the star on tarot cards has five even points. The letters have thinner strokes and are slightly larger, so the holes in 4, 8 and A stay open.
- **Ɋ and ɋ have their own shape.** Ɋ looked the same as Q.
- **† and ‡ are raised,** like the asterisk.
- **Arbux Joined is redrawn** with the upright, narrower letters of semi-joined school handwriting. The joins are a little lighter than the letters and end where the pen starts the next letter. r joins on, and f has no tail. Letters of one language, such as ß, þ, æ, œ and ł, follow the handwriting taught in that country's schools.
- **Letters that looked alike are further apart:** the bar | is taller than l, the bold 0 of Arbux Mono is narrower than O, the bold 5 of every font differs more from S, and the capital I of Arbux Micro no longer reads as J.
- **Better spacing in Greek and Cyrillic, and around curly quotes, hyphens and dashes.** Pairs such as ГА, Тд, Γα, “A and T-shirt had gaps. 
- **Letter forms for Romanian, Catalan, Dutch, Turkish and Bulgarian,** used when the text says which language it is in.

### Numbers, underlines and dark backgrounds

- **Lined-up figures (`tnum`) have one width at every weight,** so a bold total sits under a regular column.
- **A slashed zero in Sans (`zero`),** off by default. Mono always has one.
- **Underlines and strike-through lines sit clear of the letters,** and are as thick as the letters' own stroke. They used to touch the letters.
- **Thinner strokes for dark backgrounds:** light text on dark looks bolder than it is. A new setting, grade (`GRAD`, 0 to -100), thins the strokes of Sans, Mono, Easy Read and Narrow without moving the text. On a web page, add `class="arbux-dark"`.
- **The text cursor leans with italic text.**

### For websites and design apps

- **Steadier web pages:** `arbux.css` has a stand-in for each text font, a font the device already has, scaled to fit. Paragraphs then rarely change height when Arbux arrives: about 8 in 100 in our test, against 87.
- **Clean outlines:** in the single-weight fonts each letter is one clean shape, so text turned into outlines in a design app has no stray overlaps or specks.
- **Tidier Sans:** 33 letter shapes that only Easy Read shows are no longer inside the installable Arbux Sans.
- **The fonts carry their credit:** "Designed & directed by Roger Bucks, drawn with Claude".

### Previews of other writing systems

- **Chinese characters follow the language of the text.** Chinese 1 to 5 now hold the forms of Taiwan, Japan and Korea beside those of China, for characters such as 直, 骨, 令 and 角. Before, they mixed the styles.
- **Even lines:** all 195 fonts share seven line heights instead of 64, so lines stay even when a page mixes scripts, and long tails stay inside the line. Their underlines are clear of the letters too.
- **Vertical text** in Chinese, Japanese and Korean has proper spacing.
- **Redrawn:** the twelve weakest scripts, such as Jurchen, Yezidi, Odia and Bopomofo, and a short stroke in more than 800 Chinese characters.
- **Fixed:** ᥓ and ᥔ in Tai Le and the digit 𑥔 in Dives Akuru stayed at one thickness in every weight. They now get lighter and bolder with the rest.
- **Newer versions between releases:** the previews now also come out by themselves whenever a drawing changes, one font at a time or all together. [Newest previews](https://github.com/rogerbucks/arbux-font/releases?q=previews).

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
