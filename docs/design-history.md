# Arbux design history

How the rules in [design-spec.md](design-spec.md) came about: who decided what, when, why, and what was tried before. This was the design spec until 30 December 2026.
Its text was moved here word for word (Roger's choice of that day). Where this page and the spec differ, the spec counts.

Add new decisions here with their date. Don't rewrite old ones.

| Label | Meaning |
|---|---|
| ✅ **Roger** | Roger decided or asked for it. Only Roger changes it. |
| 💡 **Claude** | Claude's choice or advice. Roger hasn't confirmed it. |
| 🔄 **In progress** | Not finished in the fonts at that time. |

## 1. Purpose

✅ **Roger:** a font that makes reading easy and stays readable at many zoom levels.

- **For:** general readers, dyslexic readers, low-vision readers and children, all in one family.
- **Main target:** a zooming app, where the same text can be tiny or huge.
- **Used on:** screens first (interfaces and long reading). Print is secondary.
- **Original:** not based on copyrighted fonts.

## 2. Priorities, in order

✅ **Roger**, 22 December 2026. When two rules clash, the higher one wins.

| | Priority | In practice |
|---|---|---|
| 1 | 👁️ **Clear letters** | Each letter can be identified on its own |
| 2 | 🔍 **Readable at every size** | Shapes and spacing adapt smoothly from tiny to large, because the main target is a zooming app |
| 3 | ↔️ **Even spacing** | Gaps look equal to the eye, not just to a ruler |
| 4 | 🙂 **Warm look** | Rounded and friendly |
| 5 | 📦 **Small files** | Smaller only if nothing visible changes |

*Example:* joining f and i looks tidy but removes the dot on the i, so clear letters win and the join is off by default.

## 3. Letter shapes

| Rule | Decided by |
|---|---|
| Rounded, warm sans-serif with open shapes (direction "B Round") | ✅ Roger |
| I, l and 1 never look alike, nor do O and 0 | ✅ Roger |
| Sans 0 is plain and narrow: 420 wide in Regular, where 2 is 470 and O is 613. It was 390 until 2026-12-29, which looked thin beside a 2 (Roger: "Do your recommended wider 0"). Easy Read, Narrow and Math share it. Mono keeps its own. 8 is two stacked bowls. 4 is as wide as 2, with its bar at 23% of the height (✅ Roger, 2026-12-30). n has a smooth shoulder | ✅ Roger |
| The dot on i and j is large and high enough to see when the letter stands alone | ✅ Roger |
| Full stop, comma, colon, ! and ? have larger dots | ✅ Roger asked for the full stop; Claude matched the rest |
| Parts that should be separate stay separate, even in the heaviest weight: the holes in a and e stay open, and the lower loop of g stays clear of its upper part | ✅ Roger |
| In bold the tail of e ends lower (at 304 degrees in ExtraBold, 328 in Regular), so the opening under its bar stays open at every size. ə, æ and œ follow | 💡 Claude, 2026-12-29: once curves ended exactly on the line, the opening had shrunk from 22 to 14 thousandths, and to 2 in the smallest text |
| The leg of e turns up as if it returned to the bar, and leaves a clear gap: it ends at 332 degrees in Regular and 311 in ExtraBold, where it is drawn 1.15 times as wide, and its end is cut halfway between square and level. The bar stays at 52% of the x-height in every weight and is a quarter thinner than the other strokes in ExtraBold. This replaces 328 and 304 degrees, and a bar of full thickness that dropped to 45% | ✅ Roger, 2026-12-31 ("Why is the leg of the e so short?"; then, of a first version with the old bar, "in bold the bar is too low down … almost closed"): in ExtraBold the leg stopped 16% of the width short of the right edge, now 6% (Inter 2%, Lexend 4%), and the opening grew from 6% of the height to 14% (Inter 13%). 💡 Claude: the amounts |
| The top of s and S stands over the bottom. The drawing leans 2.9 degrees to the right, upright and italic: more would pinch the inside of its turns in bold italic | ✅ Roger, 2026-12-31 ("leaning slightly to the left"): the top was narrower and open on the right, so its middle sat 5% of the width too far left. Now within 2% (Inter 1%, Figtree 1 to 3% to the right). 💡 Claude: the amount |
| The round part of d, g, a, q, b and p runs straight into the upright bar, with no knob at the join | ✅ Roger flagged d and g; Claude matched the rest |
| Above Regular, stroke ends and outer corners are flat with soft corners: in ExtraBold half way between Regular's small corner and a round end. The overseas preview fonts keep the small corner: with the softer one, 7 of the 14 scripts checked got dents of 20 to 58 units in ExtraBold (💡 Claude, 2026-12-30). The dots on i and j, full stops and other dots stay round. Until 2026-12-30 bold had Regular's small corner, and its ends looked cut off beside the round letters | ✅ Roger, 2026-12-30 (choice 8 of the review); 💡 Claude kept the dots round |
| Above Regular, the feet and tips of v, w, x, k, A, K and similar are cut level with the line | 💡 Claude |
| Above Regular, the crossbars of f and t move down as the weight grows, so the bar keeps clear of the hook in bold. Bar ends stay square like the rest of the bold (option B1) | ✅ Roger, 2026-12-22 |
| Above Regular, curled marks stay light so their curl stays open: the Vietnamese hook above keeps Regular's stroke, the ogonek and the horn take under half of the added weight, and the stem of ð takes none of the added weight. The hook above is a little larger and more open at every weight, so ả never reads as ȧ. The bars of ħ đ ƀ rise with the weight | 💡 Claude, 2026-12-22 (Roger's rule: parts stay separate at full bold) |
| Q has a leg at 45 degrees, right through the bowl | ✅ Roger, 2026-12-28 |
| Italic Q: the leg leans with the letter, by the full 12 degrees of the stems (57 degrees; slanting alone gave 52) | ✅ Roger, 2026-12-28; the angle is Claude's reading |
| Where a level or upright stroke meets a slanting one (Z, z, N, M, 1, 2, 4, 7), the edge of the slanting stroke runs into the end of the other one, without a step | ✅ Roger, 2026-12-28 (Z); 💡 Claude: the same corner in every character |
| A letter stands exactly on the baseline (0) and reaches exactly its line, such as 700 for capitals, at every weight. In bold Mono, where strokes are thinned to fit the cell, the letter is stretched to do so | 💡 Claude, 2026-12-29, after Roger asked for the lines to be perfect |
| $ has one line all the way through the S. Above Regular the line is lighter than the S, or the four openings fill | ✅ Roger, 2026-12-28; lighter line 💡 Claude |
| & is one motion: up the diagonal, round the top loop, down into the bowl | ✅ Roger, 2026-12-28 |
| § is two linked hooks, one the other turned upside down; each ends on the other. It hangs a little below the line | ✅ Roger asked for the link, 2026-12-28; the shape is 💡 Claude's |
| Fractions (½, and typed 1/2 with `frac`): the figures stand clear of the bar, and the bar leans about 30 degrees. The two figures are in balance: each has the same air between it and the bar, about 210 on average in Regular, as in ¼, which looks good (✅ Roger, 2026-12-30). A round figure on top, as in ¾, goes half way, so there both sides have about 175 (💡 Claude). The gap to the bar takes ‰ as its guide: at least 82 for a figure's nearest corner, against 113 for the round noughts of ‰ (Roger, 2026-12-29) (Mono: as far as the cell allows, and lighter in bold, so 6 8 9 0 stay open) | ✅ Roger, 2026-12-28 |
| ‰ and ‱ have separate noughts. In Mono, ‰ and ‱ have thinner strokes and narrower noughts, so that they fit beside a bar of full height, as in the other fonts (✅ Roger, 2026-12-29: until then they stood under a short bar). % ‰ ‱ take less of the added bold weight, so the noughts stay open | ✅ Roger asked for separate noughts, 2026-12-28; the rest 💡 Claude |
| Comma, ; and the curly quotes are one shape: the tail runs straight on from the side of the dot. In bold the tail is shorter and lighter, so it doesn't read as a slash (✅ Roger, 2026-12-30). “ ” ‘ ’ all hang level with the capitals; the opening ones stood 60 higher before (✅ Roger, 2026-12-30) | ✅ Roger asked for “ and ‘, 2026-12-28; Claude matched the rest |
| † and ‡ are raised: they hang from the height of the capitals and stop above the line. To Unicode they are plain punctuation, not superscripts | ✅ Roger, 2026-12-28; the height is 💡 Claude's |
| The ogonek (Ą Ę Į Ų Ǫ) opens to the right, starts where the pen leaves the letter, and is the mirror of the hook of j | ✅ Roger, 2026-12-28; it was the wrong way round |
| The horn (Ơ Ư) grows out of the letter: from the shoulder of o, from the top of the upright of u | ✅ Roger, 2026-12-28 |
| ΅ has its stroke between the two dots, touching neither | ✅ Roger, 2026-12-28 |
| ß is open, so it doesn't read as B | ✅ Roger approved the redrawn ß |
| Italic leans 12° (was 9°, which hid the lean in letters with no upright stem: v w x z e o c s) with a few handwritten forms. It isn't full cursive | ✅ Roger, 2026-12-23 |
| @ has a clear gap between the end of the bottom curve and the right leg of the a. That leg runs on into the ring | ✅ Roger, 2026-12-28 |
| Strokes run smoothly into each other, with no bump, notch or kink, also when a letter is as large as a logo. A bowl is a whole ring behind its stem, and an end that lies inside another stroke never pokes out | 💡 Claude, 2026-12-28 (Roger said yes to smoothing the bumps) |
| The a is the simple, handwritten one with a small tail, in Sans, Mono, Narrow, Math and Easy Read, upright and italic, with its accented letters and Cyrillic а. ⚠️ It is closer to o than the printed a was: see `ao` in `tools/qa_confusables_known.txt` | ✅ Roger, 2026-12-29 |
| Small copies of the a have no tail (ⓐ ℀), except ª, which would read as º. Upright æ keeps its printed a, or it would read as œ. So do the medieval ꜳ ꜵ ꜷ ꜹ ꜻ ꜽ, and the phonetic ɐ ᴂ ᵃ ᶏ and their like, which must differ from the ɑ letters. The phonetic ɑ has no tail, which tells it from a. Micro keeps its pixel a | 💡 Claude, 2026-12-29 |
| Strokes stay even, without strong thick and thin contrast | 💡 Claude |
| Overseas scripts look as dark as the English beside them: pale scripts get thicker strokes, and crowded characters thinner ones. Measured by `tools/qa_weight.py`, where 1.00 is English and 0.87 to 1.30 is even | ✅ Roger, 2026-12-27; 💡 Claude chose the limits |
| Mono 0 has a slash, for code | 💡 Claude |
| The bar \| runs from above the tall letters to the foot of g, so that it is not taken for l in small light text | 💡 Claude, 2026-12-28 (review of 0.500) |
| In Mono, the 0 gets narrower as the weight grows, to keep O and 0 apart in the fixed cell. In every font the bold 5 has a higher bowl (36% of the capital height instead of 33%) and a slightly longer flag, so that it doesn't read as S in small text (💡 Claude, 2026-12-29). Small copies (fractions, raised figures) keep the old shapes, or their gaps would close | 💡 Claude, 2026-12-28 (review of 0.500) |
| q flicks up at 45 degrees from a sharp point on the line for tails, in every font but Micro: it is no mirror image of p, and tells itself from a and g. A little air stands between flick and stem, "enough but no more at any size/thickness": 5% of the text size in light and Regular, 10% in ExtraBold (5% in Mono, where the letter is narrow), a third more in the small-size designs. The air sets the length of the flick, and in bold the flick is lighter than the stem to make room for it. A rounded point was tried and turned down: it made q look like a. Letters that add to the stem of q (ꝗ ꝙ ʠ ȹ) and small copies (ⓠ) keep the stem straight, or the flick would run into the addition. ɋ and Ɋ end in a wider hook that turns up, so they differ from q | ✅ Roger, 2026-12-29; the exceptions 💡 Claude |
| d has no foot in Sans, Mono, Narrow and Math. Its upright ends straight on the line. In Easy Read it keeps its small tail | ✅ Roger, 2026-12-29: "Keep d as it is please." |
| Arbux Micro's signs, such as * " & @ © and ½, are set pixel by pixel. Made from the outlines they filled up and read as lumps | 💡 Claude, 2026-12-29, after Roger asked about + and * |
| Arbux Micro's capital I has both serifs. With the left ones only it read as J | 💡 Claude, 2026-12-28 (review of 0.500) |

**Optional shapes**, off by default:

| Switch | What it does | For |
|---|---|---|
| `ss01` | d gets a tail, so b and d aren't mirror images. q always has its foot | Dyslexic readers |
| `zero` | A slash in the 0 of Sans. Mono always has one (✅ Roger, 2026-12-28) | Codes and serial numbers |
| `ss02` | The printed a, with two levels, in upright letters (💡 Claude, 2026-12-29: until 0.500 this switch gave the simple a, which is now the ordinary one) | Readers who prefer it, or need a and o further apart |
| `ss03` | Shows a small frame for each hidden character: spaces with no width, joiners, direction marks, soft hyphens, tags and variation selectors (✅ Roger, 2026-12-26) | Spotting hidden text, which an AI can read |
| `dlig` | Joins f to i or l. Sans only. Off by default, so the i keeps its dot (💡 Claude) | Display text |

`ss03` only helps people. An app must still remove or flag hidden characters before it gives text to an AI. It must stay off by default,
because emoji and some scripts need these characters out of sight. On web pages it misses tags and selectors that follow a character outside
the everyday file, such as a Greek letter. The Hangul fillers are not covered, because Korean fonts need them.

`ss01` changes shapes only. Arbux Easy Read has the same shapes with more spacing.

**By language**, only when the text says which language it is in (`locl`, in `tools/local_forms.py`). ✅ **Roger, 2026-12-28:** build all ten design ideas of
the review, this one included. 💡 **Claude** chose the forms:

| Language | What changes |
|---|---|
| Romanian, Moldovan | ş ţ typed with a cedilla show the comma that the languages use |
| Catalan | The dot of l·l sits close between its letters (not in Mono) |
| Dutch | A stressed íj gets an accent on both letters |
| Turkish, Azeri | The optional fi join is left out, because it hides the dot that tells i from ı |
| Bulgarian | в г д ж и й к л п т ц ш щ ю in the Bulgarian shapes. ⏳ No Bulgarian reader has checked them |

### Where letters end

✅ **Roger, 2026-12-29:** if a character goes slightly over a line for any reason, the reason is written here. `tools/qa_lines.py`
measures every small letter, capital and figure in every font, weight and size, and stops the build when one ends anywhere else.
All numbers are in thousandths of the text size.

✅ **Roger, 2026-12-29: every end stands exactly on its line,** flat, pointed or curved, in Sans, Narrow, Easy Read, Mono and Math. The lines: baseline 0, x-height 562
(Regular), capitals 700, ascender 750, descender −210. Until then curves went 10 past every line, as in many fonts, so that they look as large as flat letters. On screen it showed as a step:
in Vietnamese "thể" and "bản" the t, ể, b and ả stood lower than the h and n.

✅ **Roger, 2026-12-30: one exception, for headlines only.** In the design for large text (complete from 48px up), round letters go 9 past their line, so that they look as large as flat ones. At 24px and below nothing changes: the ends stand on the line ("Headline corrections", section 4).

**Ends that belong to no line:** the top of t, the dots of i and j, and the leg of Q, which goes through the bowl and 50 below the baseline.

**Other small differences, each with its reason:**

| Where | How far | Reason |
|---|---|---|
| Any letter | up to 1 | Points sit on whole units |
| Mono, Medium to ExtraBold at 5 to 10px: tails of g j p q y | up to 6 deeper | The strokes are thinned to fit the cell, and the whole letter is stretched to its lines, tail included. Under a tenth of a pixel |
| Joined: x and the tops of v and w | 2 to 4 past | A stroke ends round at a slant. Capitals and figures are those of Sans |
| Mono, ExtraBold: capitals with Greek breathings, and a few crowded rare signs | up to 20 short | Not on purpose: crowded signs are made lighter and end short: issue #298 |

Joined has lines of its own: x-height 520, ascender 775, capitals 735, descender −222, the same in every weight.

### Design language

✅ **Roger, 2026-12-29:** the letters have a design language; it is written down and the letters keep to it. The fifteen rules, with pictures, are in
[design-language.md](design-language.md). `tools/qa_language.py` measures every Latin, Greek and Cyrillic letter against them.

💡 **Claude, 2026-12-29,** made these letters follow the rules: g has the bowl of d and q (it was 2% narrower). a stays 2% narrower on purpose: with their bowl it came closer to o in the look-alike check, at 32px from 0.25 to 0.17. c, C and G open by the same 46 degrees. t has
the foot of l. ħ đ ƀ ђ ћ share one bar, a little lighter in bold. ʃ has the hooks of f and j. П is as wide as Н. ß β ϑ Ω & £ З and about 90 rare letters end
exactly on their line, as o does (until 0.600 curves went 10 past it). In Mono, an accented letter is as wide and heavy as its plain letter and stands in the same place, and its accent keeps its size.

### Characters that share a shape

✅ **Roger, 2026-12-29:** there is a map of which characters share a shape, with the measurements of the template, and the fonts are tested
against it. The map is [shape-map.md](shape-map.md). `tools/qa_shapes.py` writes it and stops the build when a character differs without a reason.

- The template is the plain letter. An accented letter, and a letter that looks the same in Greek or Cyrillic, holds it unchanged.
- An accent is one drawing over all small letters and one over all capitals. Narrow letters (i j l t f) carry a smaller copy.
- What differs on purpose is listed with its reason at the end of the map. Nearly all of it is Mono, whose cell has one width.

### Arbux Easy Read

✅ **Roger, 2026-12-26:** a font of its own for dyslexic readers, children and schools, because many apps don't offer the switches above.
It covers small print too, with letters that are not joined and roomier spacing.

- 💡 **Claude:** it is Arbux Sans with `ss01` always on, made from the finished Sans by `tools/build_easy.py`. A change to Sans reaches it by itself.
- ✅ **Roger, 2026-12-29:** its simple a with a small tail, the same tail as its d, is now the a of every Arbux font.
- 💡 **Claude:** each letter gets 3% of the text size more room, at every size, and a word space 19%. The gap between words is then three times the gap between
  letters (it is 2.4 times in Sans). Text runs about 12% wider. Sans is already spaced more widely than dyslexia guides ask for, so the extra goes
  mostly to the word spaces. No reader has tested the amounts yet.
- 💡 **Claude:** small sizes get the taller, slightly heavier small-size letters of Sans, plus the extra room. Apps that can't use variable fonts, and the
  single-weight files, keep the normal shapes at small sizes.
- 💡 **Claude:** it has the first character set: Latin, modern Greek and Cyrillic, and common symbols.
- ✅ **Roger, 2026-12-29:** it also has the rarer letters of living languages, such as ƭ in Pular; so does Narrow. 💡 Claude: 169 letters,
  listed with their languages in `tools/living_letters.txt` and in a web file of their own, so that everyday pages stay as light. They come from
  Hyperglot, a list of the letters of living languages, and from the 529 languages of the review page. Historic and phonetic letters stay out.
- 💡 **Claude:** font menus list Light, Regular, Medium and Bold, each with an italic. The names of the other weights would be too long for Word on Windows,
  which then swaps accented letters for another font. Web pages can still use every weight from 200 to 800.

### Arbux Joined

✅ **Roger, 2026-12-26:** a separate joined-up font for about 16px and up, with simple joins, generous spacing and the clear b d p q. Small print stays unjoined.

⏳ **Changing. The font in this version is still the older upright one.** ✅ **Roger, 2026-12-29:** it "doesn't feel natural". It becomes two fonts,
**Arbux Neat** (leans 3 degrees, nearly even pen) and **Arbux Quick** (leans 8 degrees, narrower, livelier); a style between the two was turned down.
Joins to upright letters such as i and l meet them near the bottom when the letter before ends low, as in Roger's own writing. 💡 Claude: at 40%
of the x-height, for every letter that starts with a downstroke; the two names are working names. Roger is reviewing every join.
✅ **Roger, 2026-12-29 ("Both, small loop"):** in both fonts g, j and y join on with a small loop, q joins u, and letters join into x and z. This replaces
"b g j p q s y don't join onwards" and "don't join to x and z" below; b, p and s still end a join. **Not tested yet:** the joins of Neat and Quick are judged by Roger on the
review page until the fonts are built from `tools/`, and `tools/qa_joined.py` covers them from then on. The rules below
stay in force where these don't change them.

- ✅ **Roger, 2026-12-28:** the letter shapes of semi-joined school handwriting: upright, narrower, with a tail on y. This replaces the leaning, wider letters of 26 December. The drawings are our own.
- ✅ **Roger, 2026-12-28:** f stands on the line with no tail below it. Its bar shows only a very short stub on the left, and most of it is on the right. This replaces the f with a tail.
- ✅ **Roger, 2026-12-28:** handwritten joins that are a little lighter than the letters. Joins as thick as the letters made it hard to see what was letter and what was join.
- ✅ **Roger, 2026-12-28:** r joins to the next letter. This replaces the unjoined r of 26 December.
- ✅ **Roger, 2026-12-28:** a join goes to where the pen starts the next letter, such as the top of v.
- ✅ **Roger, 2026-12-28:** ß as German schools teach it: from below the line upwards, over the top, round two bowls, and joined on to the next letter.
- ✅ **Roger, 2026-12-28:** a letter that belongs mainly to one language follows the handwriting taught in that country's schools. Letters shared with English keep the shapes above.
- 💡 **Claude, 2026-12-28:** the models, compared by eye with the Playwrite school fonts and drawn by us: ß Germany; þ ð Iceland; æ ø å Norway and Denmark; œ France; ł Poland, with its bar high on the upright; ď ť ů Czechia; ľ Slovakia; ĳ Netherlands; đ Croatia; ơ Vietnam. They set shapes and joins, not our slant or loops. No school model was found for ŋ ħ ə ğ ş ı, or for the letters of Baltic languages, Welsh and Esperanto, so these keep Claude's drawing.
- 💡 **Claude, 2026-12-28:** every letter is stored as pen strokes in writing order and direction. Where the pen starts further on (the top of b h k l f t, the right end of a c d g o q s), the join meets the stroke on the way there and the pen runs back along it. `tools/qa_joined.py` fails if a join ends anywhere else.
- 💡 **Claude, 2026-12-28:** the pen eases off as it leaves a letter, is lightest on the way up (`JOIN` in `tools/build_joined.py`) and presses again as it meets the next one. v and w turn over at the top, and one stroke crosses both letters in tt and ff.
- 💡 **Claude:** spacing stays roomier than in the school model, after Roger's choice of the roomiest spacing on 26 December.
- 💡 **Claude:** a stroke gets a little thinner on its way up to the right, as a pen does (`THIN`). Stroke ends are round in every weight.
- 💡 **Claude:** b g j p q s y don't join onwards, as in many school styles. Letters that end on the baseline don't join to x and z, because the join would run along their own strokes.
- 💡 **Claude:** o v w f r join from the top and the rest from the baseline. Capitals stand alone, and a is the simple one.
- 💡 **Claude:** there is no italic.
- 💡 **Claude:** Latin letters with their accents, and common symbols. Greek and Cyrillic are left out. Cyrillic has joined handwriting of its own and may follow.
- 💡 **Claude:** ß þ æ œ ł join on both sides. ð ŋ ĳ are joined to from the left only, and ď ľ ť don't join to tall letters, which would run into their mark. `tools/qa_joined.py` fails if the end of a join shows on the far side of the letter it reaches. Rare letters such as ƀ and ə stand alone.
- 💡 **Claude:** it changes with weight but not with size, because it isn't meant for small text.
- No reader has tested it yet. Extra letter spacing set in an app or on a web page pulls the joins apart, or turns them off.
- The joins are contextual alternates (`calt`). Word leaves those off, so there the letters stand apart until the user ticks "Use Contextual Alternates"
  under Font, Advanced. The release notes say so. Not tried in Word itself (review of 0.500, 2026-12-28).

- 💡 **Claude, 2026-12-28, checked against UK handwriting (✅ Roger: UK, not Queensland):** the UK has no single letter model that Claude could find. Joined was
  compared with Playwrite England, a free font drawn from research into the models that English schools teach. It is close to the semi-joined kind: b g j p q s y
  don't join onwards in either. It differs in r (joins on there), f (goes below the line there) and in leaning and being wider. Nothing changed.

### Arbux Narrow

✅ **Roger, 2026-12-28:** a narrower Arbux, one of the review's ten design ideas.

- 💡 **Claude:** a family of its own, not a width setting inside Sans, so that Sans stays small. Drawn from the same skeletons by `tools/build_narrow.py`.
- 💡 **Claude:** letters are 80% as wide as in Sans, with 80% of the room between them. The stroke is the same, a little less in the boldest weights.
- ✅ **Roger, 2026-12-30 ("Looser everywhere"):** letters no longer move closer in large text, and no two capitals stand nearer than 70. Until then TT, LI and TY touched in large bold.
- 💡 **Claude:** accents, symbols, small figures and signs such as % and @ keep the width of Sans, because their gaps would close.
- 💡 **Claude:** for short text where room is short, from 12px up. Smaller, a and e get too few pixels on an ordinary screen. Sans stays the choice for reading: wide letters are a Roger rule (section 5). No reader has tested Narrow.

### Arbux Math

✅ **Roger, 2026-12-28:** equations, one of the review's ten design ideas.

- 💡 **Claude:** a font of its own, `tools/build_math.py`, made from the finished Sans with one weight. It adds the layout table (`MATH`) that browsers and equation
  editors need, and taller or wider drawings of brackets, roots, sums, arrows and accents. Their stroke stays the same.
- Tried in Chrome only. Not yet in Word, Safari, Firefox or TeX.

## 4. Weight

- ✅ **Roger, 2026-12-28:** a dark-background weight. 💡 **Claude:** it is a setting called grade (`GRAD`), from 0 to -100. At -100 the stroke is 14 units thinner
  (72 becomes 58 in Regular) and no letter gets wider or narrower, so text never moves. -50 is the suggested value on dark, and `.arbux-dark` in `web/arbux.css` sets it.
  It is off unless an app or page asks for it. One extra master serves every weight and size. No reader has tested the amount.

- ✅ **Roger:** the default is a light stroke. It is named Regular (400), so apps use it automatically.
- ✅ **Roger:** all styles, with a continuous weight range. It runs from 200 to 800.
- ✅ **Roger:** bold must not look loosely spaced. Bold letters are wider and sit closer together.
- 💡 **Claude:** watch thin strokes at small sizes, because the default is fairly light.
- 💡 **Claude, 2026-12-28 (review of 0.500):** shapes that change unevenly between weights. fontTools' check flags 12 in Sans (ѵ, ⑮, ⋐ ⋑ ⋒ ⋓, 🆠 and five rare phonetic and sign letters). Each was drawn at 400, 500, 550, 600, 650, 700 and 800: none shows a kink or a thin spot. Nothing was changed.
- ✅ **Roger, 2026-12-22 (book test, Option 3):** Sans is slightly bolder at every size. Regular looks as the old 440 did (stroke 72, was 66) and Light as the old 240; ExtraBold is unchanged and the weights between follow. Mono matches Sans (✅ Roger, 2026-12-22: "Yes, match Sans"), keeping its fixed character width.
- ✅ **Roger, 2026-12-30:** every set of characters follows the weight, not only letters and figures. "Is there any reason that numbers, symbols, edges etc
  shouldn't be glyph based with weight levels?" There was none. Built 2026-12-30.

  | Set | From Light to ExtraBold | Decided by |
  |---|---|---|
  | Mahjong tiles, dominoes, playing cards | Lighter than today in Light and Regular, bolder in Bold | ✅ Roger, 2026-12-30 |
  | Chess, music, hexagrams and similar signs | The same | ✅ Roger, 2026-12-30 |
  | Stars, weather, ornaments, arrows, shapes | Where they have lines. A solid shape has no line to thicken | ✅ Roger, 2026-12-30 |
  | Mathematical alphabets | They move together: bold 𝐀 is clearly bolder than plain 𝖠 at every weight, so each still reads as itself. Strokes from Light to ExtraBold (💡 Claude): plain 48, 72, 104; bold 92, 120, 138. Bold A and 4 have a lower level stroke and stand wider, so their hole stays large: "I don't want it to look like an arrow" (Roger) | ✅ Roger, 2026-12-30 |
  | Pictures and blocks of old computers | Lines get bolder and still join up with their neighbours | ✅ Roger, 2026-12-30 |
  | Solid blocks of old computers | No change: they fill their part of the cell exactly | 💡 Claude's reading of the row above |
  | Arbux Colour | Weights too. Bold outlines leave the colours clear | ✅ Roger, 2026-12-30 |

- 💡 **Claude, 2026-12-30:** how it is done (`tools/weights.py`). Such a shape is drawn once, and its edges then move in or out by half of what its lines lose or gain, so
  every weight has the same points. Against the drawing, lines are 0.67, 1 and 1.6 times as thick in ExtraLight, Regular and ExtraBold. Tiles, cards and chess
  pieces stand close and look dark, so they get 0.62, 0.8 and 1.5. A gap keeps about half of its width in ExtraBold, so a crowded Chinese character gains less than
  a simple one. A frame takes 60% of the extra weight, which leaves the room to what stands in it. Dots grow a third as fast as lines. A white sign in a dark
  shape, such as ❷, gets bolder white lines. Height and width stay the same, and so does the room each sign takes in a line of text.
- ✅ **Roger, 2026-12-30:** dark shapes follow the weight too: "It feels like a lot of these shapes need a thinner/bolder pen to be applied." The edge of an arrow, a
  star, a hand or a vehicle moves as if a pen as broad as Regular's stroke (72) drew it. 💡 Claude: a plain dark shape without lines or notches, such as ♥ or ■, stays as it is,
  because its size would be all that changes.
- ✅ **Roger, 2026-12-30:** "Review all Old Computer shapes and see what this should change." All 378 drawn pictures were reviewed, and 193 of them hardly changed before.
  The pictures, people, arrows, chess pieces and segmented digits now get lighter and bolder, inside their own cell. A segment is 64, 96 and 140 thick in ExtraLight,
  Regular and ExtraBold, and the digit stays as large. 💡 Claude: what fills exact fractions of the cell to join its neighbours (blocks, quarter discs, large type pieces) stays the same.
- 💡 **Claude, 2026-12-30:** about 100 crowded signs get less of the extra weight in ExtraBold, and 3 of them in Sans none, such as ☫, because a gap would close
  (`tools/fit_solid.py` measures it). Letters and Chinese chess pieces always get at least 70% of it, so that none looks pale in its row. A small loop, as in the script ℒ,
  may then fill in.
- 💡 **Claude, 2026-12-30:** outlined signs with something inside, such as ① Ⓐ 🄰 🇦, get lighter in Light but no bolder than Regular. Measured in ExtraBold: with
  a stroke only an eighth thicker, gaps close at 16px in 48 of the 193 signs in Sans and 132 in Mono. The white-on-black ones (❶ 🅐 🅰) do get bolder.
- 💡 **Claude, 2026-12-30:** one picture spread over several old computer characters changes as one picture, so its lines meet at every weight.

### Headline corrections

✅ **Roger, 2026-12-30 ("Full"):** large text gets the corrections that the eye needs there (`tools/headline.py`). They start above 24px and are complete from 48px up, like the tighter spacing.

| What | How much | Why |
|---|---|---|
| Level strokes of letters and figures are thinner than upright ones | 7% in ExtraLight, 14% in Regular, 21% in ExtraBold | A level stroke of the same thickness looks heavier |
| Round letters go past their line | 9 | A curve that only touches the line looks smaller than a flat letter |

Small text keeps even strokes and exact lines: there, both corrections would show as blur or as a step.

### Signs in bold

✅ **Roger, 2026-12-30:** signs beside bold text get one medium-bold stroke, 96 in ExtraBold, where letters have 128.

- **Arrows, stars and boxes** get larger heads and shapes, so the bold lines keep room between them. ☆ ★ ☐ ☑ ☒ ✉ are 10% larger in ExtraBold.
- **An arrow** is 1.35 times as long as n is wide (it was 1.25), and its head is larger.
- **ⓘ** keeps its i clear of its ring.
- 💡 **Claude:** about 75 crowded signs, ⌦ ⌫ among them, keep Regular's stroke, or their gaps would close.
- **Mono's capitals** have nearly even strokes, 104 to 112 in ExtraBold. M and W were much thinner than I and L before.

## 5. Spacing and size

✅ **Roger:** space by eye, using perceived gaps.
💡 **Claude:** too tight confuses letters, and too loose breaks words apart.

| Size on screen | Spacing | Shapes |
|---|---|---|
| **10px and below** | Wide and airy | Taller and slightly heavier as text shrinks to 5px. In Sans, tall letters (h, d, l) stand taller and small letters a little lower, so h is not read as n (✅ Roger, 2026-12-22, Option 3: x-height 590 and ascender 800 at 5px, 578 and 775 at 10px). Mono the same (✅ Roger, 2026-12-22) |
| **10 to 16px** | Tightens gradually, by 2% of the text size per letter | Blend smoothly to normal |
| **16 to 24px** | Stays at the 16px setting | Normal |
| **24 to 48px (18 to 36pt)** | Sans tightens gradually, by a further 1.2% per letter at 36px and 2% at 48px | Normal |
| **48px and up** | Sans stays at the 48px setting | Normal |

- ✅ **Roger:** large text is tighter, clearly so at 27pt and 36pt. 💡 **Claude** set the amounts. Mono keeps its fixed width.
- ✅ **Roger, 2026-12-29:** the space taken off comes equally from the left and the right, so a letter stays in the middle of its width at every size.
- ✅ **Roger:** letters stay wide at every size, with strong kerning (pair-by-pair spacing).
- ✅ **Roger, 2026-12-29:** the gaps in a word are even, upright and slanted (seen in "freedoms"). 💡 Claude's reading: a slanted letter
  stands exactly where its upright letter stands. It used to be centred, so the leaning top of d, f or l pushed the letter up to 60
  units to the left. And kerning never makes two small letters tighter than n and o stand: e was moved in twice for one opening.
  `tools/qa_rhythm.py` tests both.
- ✅ **Roger, 2026-12-29:** a letter of Mono is **625** wide, not 620 ("some sort of dither/off-colour on the text"). At 620 a letter was 14.88 pixels
  wide at 12px on a Retina screen, so every copy landed on other pixels. 625 is whole at 16 and 24px, and at 12 and 20px on Retina. It isn't at
  14 or 18px. **Any new font with one width needs a whole number of pixels too.** Fonts with varied widths can't have this and don't show the
  steady pattern. `tools/qa_small.py` tests every font.
- ✅ **Roger, 2026-12-29:** heavy weights are drawn **lighter below 16px** ("almost like "micro" version"), chosen for Mono; then "Yes - thank you" to Claude's
  proposal to do the same in Sans, Easy Read and Narrow. 💡 Claude: ExtraBold's stroke is 114 at 10px and below, and 128 from 16px (`BOLD_WADD` in
  `tools/build_var.py`); SemiBold and Bold follow. The gaps inside e and s must stay open from 10px, on ordinary and Retina screens
  (`tools/qa_small.py`, which holds the limits). Light weights look pale below 14px on ordinary screens: that comes with a thin stroke, so use Regular there.
- ✅ **Roger, 2026-12-29:** figures keep their own widths, with even gaps ("2012 looks ... odd"). 💡 Claude: any two figures get
  about the same room, by kerning of at most 36 thousandths of the text size (`figure_room` in `tools/spacing.py`). Near points
  count more than far ones. `tnum` figures and Mono have one width and no kerning.
- ✅ **Roger, 2026-12-30: nothing touches.** Every pair of English letters, figures and punctuation keeps at least 12 thousandths of the text size of white, in every font,
  weight and size. `tools/qa_touching.py` tests it on every change, and every accented letter in the nightly run. 💡 Claude: in Sans, a last step of the kerning
  opens every pair of letters, figures and marks to at least 42 in text and 22 in headlines.
- ✅ **Roger, 2026-12-30:** after ľ and ť the next letter moves away when it would run into the mark, as in ľv and ťT. The mark keeps its shape.
- ✅ **Roger, 2026-12-30:** a 4 after a comma or full stop keeps a gap of 100, so 2,480 doesn't close up.
- 💡 **Claude, 2026-12-28:** kerning also covers Greek, Cyrillic, curly quotes, hyphens, dashes and « ». It follows the
  same rules as Latin, so ГА, Тд, Γα, “A and T-shirt close up like LA, To and "A. Letters of two scripts are not kerned with each
  other. A dash only moves towards a letter whose whole side stands back (T, Г, 7), so it never slides into the mouth of c or E.
  No Latin pair changed.
- ✅ **Roger, 2026-12-28:** no character may be cut off ("why would I want characters cut-off?"). 💡 **Claude** set how:
  the line box of every Arbux font is 1,075 above the baseline and 330 below (a built-in line height of 1.405, up from
  1.2), and every letter, figure and sign stays inside it in every weight and size. Before, capitals with two accents
  (Ẳ, Ỗ, Ǻ) rose to 1,075 in Regular and 1,326 in ExtraBold above a box that ended at 950, so text fields and clipped
  boxes sliced their tops off. `tools/qa_linebox.py` checks it in every build and on GitHub.
  - Marks that would leave the box are flattened and take less of the bold weight (never less than 1.15 times Regular’s
    stroke), keeping their width, their distance from the letter and a clear gap between two stacked marks (`accents.fit_box`). Regular changes only in Ǻ.
  - Box-drawing lines, blocks and bracket pieces fill the new box, so rows still join in a terminal.
  - Combining marks typed on their own can still stack without limit; Windows' clipping values hold every drawn glyph.
  - Arbux Micro is a pixel font and can't flatten an accent, so its line grows instead: 10 rows above the baseline and 3 below
    (13px lines at 8px, up from 10px).
  - The recommended line heights below (1.4 to 1.6) do not change. Only text left at the default line height gets taller.
- ✅ **Roger:** changes with zoom are gradual. Lines may re-wrap gently, never all at once.
- ✅ **Roger:** no grey bars in place of tiny text.
- ✅ **Roger, 2026-12-28:** lined-up figures (`tnum`) have one width at every weight, so a bold total lines up with a regular column. They stay optional.
- ✅ **Roger:** word spaces are wide enough to separate numbers. Figures and accented letters get extra room.
- ✅ **Roger:** a and d in "Reading" sit closer still, by an extra 1.6% at full strength, in every weight. Roger has raised
  large-size spacing three times, so check "Reading" at 27, 36 and 54pt on every release.
- ✅ **Roger approved:** each letter sits exactly where it was designed to. An earlier fault drew many slightly too far right.

**Zooming apps** must set the optical size from *text size × zoom*, not text size alone. Use `web/arbux-zoom.js`.

**Tiny text:** ✅ Roger: keep the small-size design, because it will be used later. ✅ Roger also chose a minimum of 6pt (8px) on standard screens for Sans, plus **Arbux Micro**, a pixel font for
crisp small text. Use Micro at 8px or whole multiples only.

## 6. Recommended text settings

✅ **Roger** accepted these as a starting point on 22 December 2026 and asked for a small print size. 💡 **Claude** chose the
small print values. None of them has been tested with readers. Sizes are at 100% zoom.

| Where | Size | Line height |
|---|---|---|
| Long reading | 18px | 1.6 |
| Notes and body text | 16px | 1.6 |
| Cards and interface | 14px | 1.5 |
| Labels | 12px | 1.4 |
| Small print, such as footnotes and legal notes | 11px (about 8pt) | 1.5 |

- **Small print:** short passages only, and never for anything people must read. Low-vision readers will need to zoom.
- **Column width:** up to about 34 times the text size, or roughly 65 characters.
- **Allow extra width:** at 16px, Arbux runs about 16% wider than the Mac system font, 10% wider than Inter and 18% wider
  than Helvetica (Sans, regular weight, one test paragraph, measured again on 30 December 2026; it was 13, 8 and 16% on 22 December).

## 7. Characters

- ✅ **Roger:** Latin with Western European accents, Greek, Cyrillic, and one-colour symbols such as arrows, ticks, stars,
  checkboxes and warnings. Later additions include Vietnamese and more Cyrillic languages.
- ✅ **Roger:** every character ThoughtKnot needs, listed in `thoughtknot-characters.md`.
- ✅ **Roger, 2026-12-23:** cover all of Unicode for Latin, Greek, Cyrillic and symbols, about 7,600 characters, all drawn as
  Arbux originals ("I want them all done").
- ✅ **Roger, 2026-12-24:** add overseas scripts too, all drawn as Arbux originals. Each is a labelled preview, outside the main
  fonts, until native readers approve it. Hebrew was first, then Armenian, Georgian, Korean, Arabic, Thai, Lao, Hindi, Bengali,
  Punjabi, Gujarati, Odia, Tamil, Telugu, Kannada, Malayalam, Sinhala, Cherokee, Lisu, Osage, Deseret, Shavian, Ol Chiki, Tifinagh,
  Osmanya, Sora Sompeng, Mro, Wancho, Toto, Bassa Vah, Nag Mundari, Elbasan, Warang Citi, Sunuwar, Pau Cin Hau, Vai, Thaana, N'Ko, Adlam,
  Hanifi Rohingya, New Tai Lue, Tai Viet, Sundanese, Limbu, Meetei Mayek, Lepcha, Cham, Mandaic, Batak, Yezidi, Tangsa, Pahawh Hmong, Nyiakeng Puachue Hmong, Syloti Nagri, Saurashtra, Gunjala Gondi, Masaram Gondi, Chakma, Todhri, those listed in `docs/overseas/`, Medefaidrin, Tai Le, Kayah Li, Rejang, Buginese, Tagalog, Hanunoo, Buhid and Tagbanwa.
  Checks and status: `overseas-scripts.md`.
- 💡 **Claude, 2026-12-29:** Cherokee's small letters are its capitals at 552 high instead of 700, as in published fonts, so a Cherokee page looks smaller than others
  (Roger asked). That is right as it is: don't enlarge them. `tools/qa_describe.py` checks their shapes against the capitals' description, not their size.
- ✅ **Roger, 2026-12-27:** releases carry the previews as three separate downloads (living scripts, Chinese and Japanese, ancient and historic), marked as not
  yet checked by native readers. The main fonts don't change. 💡 Claude: which script goes in which download (`tools/build_previews.py`).
- ✅ **Roger, 2026-12-28:** Chinese characters take the form of the reader's country ("All 10 please", idea 7). 💡 Claude: text of no known language gets the form of
  China; Hong Kong gets that of Taiwan; differences of type style, such as the slant of the dot on 亠, stay alike (`overseas/country-shapes.md`).
- ✅ **Roger, 2026-12-25:** every script in Unicode ("Fully unicode"), one after another. A plain text file beside each new
  script says what each character must look like, and the font is checked against it (`scripts/`).
- ✅ **Roger, 2026-12-25:** Arabic goes in as it is, and drawn scripts are marked "For review" until native readers approve them.
- Claude's choice, 2026-12-25: Thai and Lao keep their traditional rings, because the rings tell similar letters apart.
- Claude's choice, 2026-12-25: Hindi uses the plain modern joined forms (त्त, न्न and श्व side by side, not stacked) and an open, level style without thick and thin strokes.
- Claude's choice, 2026-12-26: joined consonants follow the published fonts. In Masaram and Gunjala Gondi the first letter is shortened; in Chakma and Newa the second one stands small below.
- Claude's choice, 2026-12-25: Bengali keeps its angular triangles (ব ক ধ) and straight slanting strokes, with the same level headline and stroke as Hindi.
- ✅ **Roger, 2026-12-30:** + − = < > ÷ are 436 wide in Regular, a third wider than before, and as wide as a figure. × and ± grew with them, and * a little less. 💡 Claude: ≤ ≥ ≠ ≈ and the other
  signs of comparison follow.
- ✅ **Roger, 2026-12-30:** the bullet • is 180 across, so it no longer looks like a full stop or a middle dot.
- **Batch 1, 2026-12-23:** 2,894 characters in Sans and Mono, up from 1,110. New: the rest of Latin Extended-B and C, the
  International Phonetic Alphabet, combining accents that sit on any letter, ancient Greek with all its accents, Coptic, old and
  minority Cyrillic, Roman numerals, punctuation, currency, every arrow and maths operator, box drawing, blocks and braille.
- 💡 **Claude, 2026-12-23:** æ and œ (and ǣ ǽ ӕ) share one stroke where the two letters meet. They used to overlap by a full
  stroke, which made a dark blob in every weight. The upright æ also loses the small foot at its join.
- **Batch 2, 2026-12-23:** the rest of Latin, phonetic and Cyrillic letters, enclosed letters and numbers, maths, arrows, shapes,
  stars, ornaments, old punctuation, technical signs, and pictographs from Miscellaneous Symbols and Dingbats.
- **Batch 3, 2026-12-23:** the mathematical alphabets, the block pictures of old computers, ancient Greek numbers and musical
  notation, and raised and lowered Cyrillic. 7,599 characters in all.
- ✅ **Roger, 2026-12-24:** add game tiles, modern music, alchemy signs and full-width letters.
- **Batch 4, 2026-12-24:** those four groups, 612 characters: mahjong tiles and dominoes, musical notation (modern, old, chant and
  Kievan), alchemical signs with the newest planet signs, and full-width letters. 8,211 characters in all. Each group has a web
  file of its own.
- ✅ **Roger, 2026-12-24:** add playing cards.
- **Batch 5, 2026-12-25:** 82 playing cards: four suits with a knight, three jokers, the back and the tarot trumps. 8,293 characters in
  all. They share the web file of the game tiles.
- 💡 **Claude, 2026-12-25:** a card shows a large number or letter above a large suit, because rows of pips and portraits close up at text
  size. The knight is C, for cavalier. A trump has a star below its number, and the fool is the star alone.
- ✅ **Roger, 2026-12-26:** complete all the missing characters.
- **Batch 6, 2026-12-26:** 1,661 characters: the pictures of old home computers, chess in every turn and colour, Chinese chess, the newest letters of phonetics and
  dialects, counting rods and other old number signs, note heads and pauses, Chinese hexagrams, new currency signs, and the pictographs left over from
  earlier batches. 9,954 characters that can be seen; with the hidden ones, such as tags, 10,309. Chess, old computers and counting signs have web files of their own.
- 💡 **Claude, 2026-12-26:** the blocks of old computers fill their cell to the edge, so that pictures made of them join up. Chess pieces turn as a whole:
  the drawing is the same in all directions.
- 💡 **Claude, 2026-12-26:** dots inside a sign grow a third as fast as its lines in bold, so that they stay clear of them.
- 💡 **Claude, not included in Sans and Mono:** emoji pictures (🌍 🚗), which Arbux Colour has, and the sets that are preview fonts of their own, such as
  Byzantine music, Znamenny chant and Siyaq numbers.
- 💡 **Claude, 2026-12-24:** music and tiles stay upright in italics. They kept one weight until Roger's decision of 2026-12-30 (section 4). A note written as head, stem and flag is drawn
  as one note. Alchemy signs and full-width letters get bolder and lean like text.
- 💡 **Claude, 2026-12-24:** a full-width character is one em wide in Sans and exactly two cells in Mono, so columns stay in line.
- 💡 **Claude, 2026-12-24:** the tiles are drawn in one colour in Sans and Mono. Their drawings name each part (frame, sign, dots) in `LAYERS` of
  `tools/more_tiles.py`, which Arbux Colour paints.
- 💡 **Claude:** the mathematical alphabets mean something by their weight and slant, so they never lean with the text. ✅ **Roger, 2026-12-30:** they
  do get bolder with it, all together, so that bold and plain stay apart (section 4). Arbux has no serifs, so its "sans-serif" maths letters share the plain maths drawings. Script letters are one flowing line,
  black letter is a broad pen, and double-struck letters double their main stroke.
- ✅ **Roger, 2026-12-30:** stars, ornaments, chess and weather follow the weight where they have lines (section 4). This replaces Claude's choice of one weight, made
  to keep the files small.
- 💡 **Claude:** coloured circles and squares (🟥 🟦 🟩) are drawn in one colour with the hatching that heralds use: red upright lines,
  blue level lines, green and purple slanted lines, yellow dots, orange dots and lines, brown crossed lines.
- 💡 **Claude, 2026-12-23:** ♥ and ❤ are now smooth curves. The old ones were made of short straight pieces.
- 💡 **Claude, 2026-12-26:** a character that a font doesn't have shows as a hollow box. It was meant to be one, but was drawn as a solid block up to 0.200.
- 💡 **Claude:** Arbux Micro keeps its first set. The new characters are too detailed for a five-pixel letter.
- 💡 **Claude:** a dense new character thickens less than its neighbours in bold, so its gaps stay open
  (`tools/fit_bold.py`). Box, block and braille characters have one fixed width in every font and never lean, so they join up.

### Colour emoji: Arbux Colour

- ✅ **Roger, 2026-12-24:** colour symbols are welcome. The choice was **every emoji, in style A**: an outline in the text colour with flat colours
  inside. All are Arbux originals. This replaces the decision of 2026-12-21 to leave colour emoji to the device.
- ✅ **Roger, 2026-12-30:** emoji are 25% larger, ☁️ is white, and the outline no longer gets thicker in ExtraBold.
- ✅ **Roger, 2026-12-30: no white outlines** ("I don't think they go well"). The outline is dark on every page. 💡 Claude's reading: on a dark page the colours stand without an
  outline. A dark object, such as 🖤, keeps a thin soft grey rim, or it would vanish. Lines that stand free, such as an arrow, still follow the text colour.
- 💡 **Claude:** it is a separate font, so Sans and Mono keep their approved one-colour symbols and their size. All 3,963 emoji of Unicode 18 are
  in: 1,923 pictures and 2,040 skin-tone versions. Signs that Arbux Sans has keep that drawing, with colour added.
- ✅ **Roger, 2026-12-26:** mahjong tiles and dominoes have colour too.
- 💡 **Claude, 2026-12-28 (review of 0.500):** checked in dark mode. Every emoji was drawn on black and on white, and the 150 most at risk on each were looked at: all are readable. Dark shapes keep a rim in the text colour, so ⬛ and 🖤 show as outlines on black. Nothing was changed. (Replaced on 2026-12-30: the rim is a soft grey.)
- 💡 **Claude:** the circles tiles have the colours of a real mahjong set. Domino pips have one colour for each number: 1 red, 2 green, 3 blue,
  4 brown, 5 purple, 6 dark. The number of pips says the same, so nothing depends on seeing the colour. The red dragon 🀄 lost its green
  frame and grew to match the other tiles.
- ✅ **Roger, 2026-12-26:** check Unicode for any other characters that should have colour.
- 💡 **Claude, 2026-12-26:** outside emoji and the game sets, Unicode names colours only for the 14 Chinese chess pieces (U+1FA60 to 1FA6D), so
  they are in too: cream with a red character, or dark with a white one. The two sides also differ without colour (`tools/more_xiangqi.py`).
- ✅ **Roger, 2026-12-25:** the playing cards have colour. Hearts and diamonds are red, spades and clubs dark, and tarot trumps have a gold
  star. In Sans and Mono they stay in one colour.
- 💡 **Claude, 2026-12-25:** coloured cards, 🃏 included, are as high as a capital letter, so that the ranks read in a line of text.
- 💡 **Claude:** never slanted. ✅ **Roger, 2026-12-30:** weights here too, as the last step (section 4). It had one weight, because a bold outline can swallow the colour.
- 💡 **Claude, 2026-12-30:** the outline gets thinner below Regular, 0.62 times as thick in ExtraLight, and stays the same above it (Roger's choice of the same day; it was 1.45 in ExtraBold).
  It takes the room from the colour inside, so an emoji stays as large, and each colour keeps at least a third of its area. There are two web files: one for Regular (about 550 KB), which most pages need, and one for all other weights
  (about 1 MB). A browser fetches the second only for text that isn't Regular.
- 💡 **Claude:** the format is COLR version 0, because Safari can't show version 1. Apps without colour fonts show a one-colour drawing. For a
  country's flag that is its two letters.
- 💡 **Claude:** outlines and details inside a colour use a fixed dark ink. Until 2026-12-30 the outline followed the text colour.
- 💡 **Claude:** coloured circles and squares keep their hatching, so colour-blind readers can tell them apart.
- 💡 **Claude:** coats of arms, seals and writing on flags are simplified. The Arabic on the flags of Saudi Arabia and Iraq, and the
  Japanese characters on signs such as 🈶, still need a reader's check.
- 💡 **Claude:** territories without a widely used flag of their own show the flag they fly officially, such as France's for Réunion.
- 💡 **Claude, on web pages:** name Arbux Colour before Arbux Sans. The other way round, Sans draws the signs it has in one colour, and a flag
  as two boxed letters. Keycaps such as 1️⃣ come from the device, because the font must not take over ordinary digits.
- The drawings are in `tools/colour_*.py`, the list of emoji in `tools/colour_emoji.txt` (from unicode.org, by
  `tools/emoji_list.py`), and the checks in `tools/qa_colour.py`.

## 8. Files and use

- ✅ **Roger:** variable TTF, OTF/TTF and WOFF2, under the SIL Open Font License.
- ✅ **Roger:** the TTF and OTF files, and the editable UFO masters, are attached to GitHub releases, not stored in the
  repository. See `releases.md`.
- 💡 **Claude:** every font allows installable embedding (`fsType` 0), as the licence does.
- 💡 **Claude, 2026-12-28:** an underline starts 100 units below the baseline and is as thick as the letters' own stroke, in every weight; a strike-through
  is as thick and runs through the middle of the small letters (`lines` in `tools/build_var.py`). Both were 0 up to 0.500, so apps drew the underline
  on the baseline. In italics the text cursor leans 12° with the letters. Each font names its maker, "The Arbux Font Project".
  The preview fonts have all of this too.
- ✅ **Roger, 2026-12-28:** the credit inside every font (the designer field) reads "Designed & directed by Roger Bucks, drawn with Claude".
- 💡 **Claude, 2026-12-28:** the four-letter maker code is `NONE`, the usual value for a maker with no code registered at Microsoft.
  It was `ARBX`, which is a US trademark for betting software and was never registered for fonts. A real code can be registered
  with Microsoft by email, free of charge; whether a candidate is free could not be checked from the build machine.
- 💡 **Claude, 2026-12-28:** each preview font has one of seven shared line heights, so that lines stay even when a page mixes writing systems. Before, there were 64.
  Every character by itself fits in the line of its script, and so do 98 of 100 words of real text; rarer stacks still show in full, but may come close to the next line. The seven, and how each
  script got its own: `tools/fit_lines.py` and `tools/line_heights.txt`.
- ✅ **Roger:** the variable fonts come first, because zooming needs them. Single-weight files are a separate, extra output.
- ✅ **Roger:** make the files smaller and faster in the same formats, with no visible change.
- ✅ **Roger:** optimise the fonts at every major build, using the standard below. The four main web fonts went from
  1,396 KB to 715 KB. The flatter bold ends then added about 18%. Since the split of 24 December an English page loads only the everyday
  files: the README's table has today's sizes, in units of 1,024 bytes.
- ✅ **Roger, 2026-12-24:** split the web files so that a page downloads only the characters it uses, in sensible groups. The person using
  them copies one folder and links one stylesheet, `arbux.css`.
- 💡 **Claude, 2026-12-24:** the groups are listed in `tools/webfonts.py`. The everyday file has every common Latin letter, figures,
  punctuation, the usual accents and a few signs such as → and ✓. **Symbols**, **Greek**, **Cyrillic**, **Music**, **Tiles**, **Chess**,
  **Computers**, **Counting**, **Alchemy**, **FullWidth**, **MoreSymbols** and **MoreLetters** are separate. The everyday Sans file went from 188 KB to 113 KB. Vietnamese and Central European letters stay
  in the everyday file, because a browser can't adjust the space between letters from two files (T and ế). For the same
  reason Greek and Cyrillic letters no longer tuck in next to a full stop or comma on web pages. Every file with letters has the usual
  accents, because a browser draws a letter and its accent from one file. The installable fonts hold everything in one file.
  Single-weight web files and the Obsidian theme hold the first character set in one file, without the groups that came later.
- ✅ **Roger, 2026-12-28:** single letters are offered as artwork for logos, through a letter picker page: find a letter, choose its weight, copy
  or download it as an SVG. 💡 **Claude:** it takes the shapes from the fonts in `fonts/variable/`, in the design for large sizes, as one outline with
  no overlaps, and holds the everyday letters, Greek, Cyrillic and the common symbols of Sans, Easy Read, Mono and Joined. How to refresh it: `releases.md`.
- ✅ **Roger:** in Obsidian, Arbux is **its own theme**, separate from the ThoughtKnot plug-in.
  Install steps are in `obsidian/README.md`. This replaces the plan in `thoughtknot-integration.md`.

- ✅ **Roger, 2026-12-28:** steadier page loading. `web/arbux.css` has a stand-in for each family: Arial, or Roboto on Android, scaled to the room that Arbux takes.
  💡 **Claude** measured the amounts with `tools/fit_standin.js`: 8 in 100 paragraphs change height when Arbux arrives, against 87 without it.

### Optimisation standard for every major build

✅ **Roger:** optimise the fonts with each major build. The steps, pass limits and size limits are in
[`optimisation-standard.md`](optimisation-standard.md), and `tools/qa_optimise.py` checks them at the end of every full build.

In short: remove rounding noise, drop points the curve doesn't need, store repeated shapes once, remove internal names from
web files, and correct each letter's side spacing. Nothing visible may be lost. In particular, never remove the small-size
design to save space (✅ Roger).

## 9. What Arbux won't do

- 🚫 **Colour in Arbux Sans or Mono.** Their symbols stay one colour. Colour emoji are in a separate font, Arbux Colour (section 7).
- 🚫 **Borrowed letters.** Overseas scripts are drawn as originals or left to the device's fonts. (✅ Roger, 2026-12-24)
- 🚫 **Trade clear letters for style or smaller files.** (💡 Claude, follows from section 2)

## 10. Checks before each release

💡 **Claude, 2026-12-29:** each lesson becomes a rule in the design language where it is general, a row here with its reason, and an automatic test where it can be
measured. What rests on review: whether handwriting looks natural, whether a slant or a bold weight looks right, and the joins of Neat and Quick until they are built from `tools/`.

💡 **Claude** chose the pass marks. ✅ **Roger** asked for the test page, for automated checks, and for the
separate-parts test.

| Check | How | Pass | Result, with its date where it is newer than `c8855b9` (22 December) |
|---|---|---|---|
| Look-alike letters | `tools/qa_confusables.py`, run on every font in `build/var/`. It blocks on GitHub since 2026-12-28 | Every pair scores 0.25 or more, or is listed in `tools/qa_confusables_known.txt` and no worse than listed | 🟡 2026-12-30: 105 results are listed, each with its reason. 54 are a and o, and 40 a and q, which come from Roger's choices of the simple a and the flick on q. The rest are mostly 8 and B in ExtraBold and thin strokes at 11px |
| Separate parts stay separate | `tools/qa_separation.py`, run in every full build. Every character in the four variable fonts at weight 800 and 8, 11, 16, 24, 36 and 72px. The wide coverage of section 7 is checked from 16px up. Solid shapes (section 4) are compared with their own Regular: their gaps keep at least 42% of their width (💡 Claude) | Nothing joins or fills in, and gaps meet the minimums below | 🟡 g is clear at every size. No unlisted problems, but about 300 characters still have known ones |
| Open gaps stay open in bold | `tools/qa_separation.py`, same run (💡 Claude, 2026-12-23). A slit of background too narrow for the gap minimum may not grow longer than 2.5 minimums in ExtraBold unless Regular already has one nearly as long. Corners make short wedges and don't count. `tools/fit_bold.py` applies the same rule when it picks the bold stroke for the wide coverage | Bars of = ≠ € ŧ, ™, @ and ¶ keep a clear gap in bold | 🟡 = ≠ € ŧ ™ @ ¶ fixed (bars move apart with weight; ™ @ ¶ thicken a third as fast past Medium). About 220 rarer characters listed, mostly breve cups at 36 to 72px and small figures at 8 to 11px |
| Smooth rounds at every weight | By eye at 400, 500, 600, 700 and 800, plus a scan of 964 common characters for notches that appear only between Regular and ExtraBold (💡 Claude, 2026-12-24) | No kinks or dents in curves | ✅ Squarish rounds (0 and other superellipse curves) were kinked where they cross the centre lines; curve handles are now capped at 0.4 of the chord (`tools/skeleton.py`) |
| Smooth joins at any size | `tools/qa_bumps.py`, run in every full build: everyday characters, Greek, Cyrillic and symbols in all nine variable fonts at weights 200, 400, 600 and 800 (💡 Claude, 2026-12-28) | No corner of more than 5° sticks out of a stroke, and no stroke misses the one it runs into by a few degrees, unless listed in `tools/qa_bumps_known.txt` | ✅ Joins redrawn in every variable font on 2026-12-28. Listed: shapes with a real corner, such as ♥, and nicks too small to see at 500 px |
| Clean outlines for design apps | `tools/qa_outlines.py`, run in every full build on all single-weight fonts (💡 Claude, 2026-12-28, after Roger asked about outlining) | No crossing lines and no specks in the everyday characters, Greek, Cyrillic and symbols | ✅ All 59 fonts. The variable fonts keep overlapping strokes on purpose |
| Look-alike pairs pulled apart | `tools/qa_confusables.py` at 11, 16 and 32px | Roger picked all four (2026-12-24) | ✅ e's bar lower in bold (a/e), until 2026-12-31, when Roger asked for a higher one; Sans 8's top bowl narrower in bold (8/B); Mono 0 narrower with a longer slash that may touch the ring (O/0); Mono 1 longer flag (I/1). Small copies (superscripts, enclosed) listed in qa_separation_known.txt |
| Nothing hidden, swapped or altered | `tools/qa_integrity.py`: characters show their own shapes, nothing changes a letter by default, the files hold no unexpected text or data, and `fonts/` matches a fresh build | No findings | ✅ Runs on every pull request |
| Font standards | Font Bakery `check-universal` | 0 failures | ✅ 0, reported by the build |
| Spacing by eye | Kerning page, plus "Reading", "Handgloves", "Dvořák" and "1,048" | Roger is happy | ✅ Roger signed off the spacing as it is on 2026-12-28, after comparing words blind: 5 of 10 for ours, 5 for the other version. Readers can still change it ([#150](https://github.com/rogerbucks/arbux-font/issues/150)) |
| No two characters touch | `tools/qa_touching.py`, run in every full build and on every pull request that changes the fonts; all accented letters nightly | At least 12 thousandths of the text size between any two (💡 Claude) | ✅ 2026-12-30 |
| Optimisation | `tools/qa_optimise.py` | Meets `optimisation-standard.md` | ✅ All rules pass, reported by the build |
| All sizes and styles | Test page, 3pt to 72pt | Roger is happy | ⏳ Waiting for Roger ([#189](https://github.com/rogerbucks/arbux-font/issues/189)) |
| Reading a whole book | `tools/qa_book.py` (run by hand) and the Book tab of the test page: misread letters per 1,000, even gaps, even colour | No worse than the last release. A machine reader stands in for people, so Roger's eye decides | ✅ With Option 3, tiny text (4 to 6px, 2x screen) has 2.8 misreads per 1,000, down from 23.6. Mono with the same fix: 3.0, down from 28.4. h is hardly ever read as n now |
| Symbols in sentences | Symbols next to real words, small and large | Roger is happy | ✅ Roger approved the symbols on 2026-12-23 ("Looks good"). [Review page](https://claude.ai/artifact/RiW9SfiZN4ViVvRMxSb1Tj). Batch 1 redrawn (💡 Claude): ● true circle; ━ ❚ ✖ one solid shape; ①–⑳ lighter stroke (0.8×), bigger ring, ⑩–⑳ taller narrower digits; ⟦ ⟧ longer arms, wider inside; ⚠ ⇐ ⇒ ⇅ ⌨ ✎ wider gaps; ☀ solid disc, ☼ outlined; ❤ larger than ♥; ∞ one crossing loop. Rule: these symbols, © ® and ∞ thicken only a third as fast past Medium (SYM_CAP 80; circled numbers 66). ①–⑳ share one size (ring 0.62 of the box) and one stroke (0.8×, Regular's thickness at every weight); ☀ and ⚠ are no heavier than Regular either; ® thickens a third as fast past Regular, inside a larger ring (0.54 cap). Mono: full-height oval badges as wide as the cell allows, ⑩–⑳ drawn with a 0.62× stroke and narrow digits that keep a gap to each other and the ring. Roger's review (2026-12-22), all fixed: ⇄ ⇅ shafts move apart with weight so heads never touch; ⤡ ⤢ and diagonal arrows longer; ⑩–⑳ digits wider (0.80 of height, were 0.66), smaller rather than squeezed past 0.72 so the 0 stays open; ◐ black edge exactly on the centre line; ⚠ mark lower; ≤ ≥ bar keeps a clear gap at every weight; ⟦ ⟧ more room between the uprights. Still tight: Mono ⚠ ☼ in ExtraBold (accepted), ® at 8px (listed in qa_separation_known.txt) |

**Smallest visible gap, by text size**

| 8px | 11px | 16px | 24px | 36px | 72px |
|---|---|---|---|---|---|
| 0.35px | 0.5px | 0.6px | 0.75px | 1px | 1.5px |

**Known problems don't stop a build.** `tools/qa_separation_known.txt` lists each one by character, font and size, with a
reason. Anything not listed stops the build. Most are symbols, Mono, and stacked accents.

**On GitHub:** these checks run on pull requests that change the fonts. See [`checks.md`](checks.md).

## 11. Waiting for Roger

- A look at every size and style on the test page, 3pt to 72pt ([#189](https://github.com/rogerbucks/arbux-font/issues/189)).

## 12. Questions and answers from the review of 0.600

✅ **Roger, 2026-12-29:** "add them all to the spec please with the answers". What he saw or asked, the cause as measured, and what holds from now on.
Numbers are thousandths of the text size. The last column says what stops the fault from coming back; 👁 means that only a person can judge it.

| Question or fault | Answer, with the measurement | Decision | Check |
|---|---|---|---|
| Letters overlap the baseline and the x-height | Curves went 10 past every line, on purpose, as in most fonts, to make round letters look as tall as flat ones. Beside n or h it showed as a step | Every letter ends exactly on its line (✅ Roger, "None"). Anything over a line has its reason in "Where letters end" | `qa_lines.py`, `qa_linebox.py` |
| å held an older a than a did. Which characters should match? | Accented letters and Greek and Cyrillic twins were drawn separately in places, most of them in Mono | One drawing for each shape, listed with its measurements in `shape-map.md` | `qa_shapes.py` |
| Is there a design language, and do the letters keep to it? | About 120 letters differed, most of them rare | Fifteen rules in `design-language.md` | `qa_language.py` |
| q looks too much like a | The curved foot chosen first had the same curve as the tail of a | A flick at 45 degrees from a sharp point, with a little air beside the stem; shorter in Mono ExtraBold. Rounding the point, a longer flick and no flick were turned down (✅ Roger) | `qa_confusables.py`; the air 👁 |
| Should d get a foot too? | The idea was to match the curved foot of q, which is gone | "Keep d as it is please" (✅ Roger): no foot in Sans, Mono, Narrow and Math. Easy Read's d keeps its tail | `qa_language.py`, one bowl; the foot 👁 |
| "freedoms", slanted: the o is miles from d and m | Slanted letters were centred with their leaning tops, which moved d, f and l up to 60 to the left. In upright text e was moved in twice | A slanted letter stands where its upright letter stands. No small pair is tighter than nine tenths of n and o | `qa_rhythm.py` |
| "Article", slanted: do A, r and t lean differently? | All lean 12 degrees. The gaps were uneven, for the same reason as in "freedoms" | The same fix | `qa_rhythm.py` |
| "2012" looks odd. Why don't figures have one width? | One width leaves holes around 1. Figures in text read better with their own widths; columns can use `tnum` | Own widths, with even gaps. 0 is wider: 420 in Sans Regular, it was 390 (✅ Roger). Mono's 0 stays narrow, away from O | `qa_rhythm.py`; the width of 0 👁 |
| The 0 with a slash (`zero`) had its slash off to the left, on the ring | Found by Claude: the slash was set for the old, narrower 0 | The slash is set from the middle of the ring and is a little lighter than it. The room inside the ring decides how far the slash leans, so it stays about 50 units clear at every weight. In Narrow it stands almost upright | `qa_separation.py` |
| The 4 of ¼ and ¾ is too close to the bar | Its corner stood nearer to the bar than the 2 of ½ | Every figure keeps the room that the noughts of ‰ have. The 4 stood where the 2 stands until the next row | `qa_language.py` |
| ½ and ¾: "2 needs to move a little right. 4 a little left. Do you have a way of assessing balance?" | Yes, now. Balance is the air between a figure and the bar, averaged over the height of the figure, with the near parts counting most. ¼ had 209 on both sides, and looked good. In ½ the 2 had 31 less than the 1; in ¾ the 4 had 66 more than the 3. The eye and the measurement agree | The same air on both sides, in every fraction, font and weight. One exception: ⅘ in Mono, where the figures share one cell and more air would close the hole of the 4. It replaces "the 4 stands where the 2 stands" (✅ Roger, 2026-12-30) | `qa_language.py`: at most 14 apart |
| "The 4 looks shorter than the 2. Is that correct?" "What about a slightly wider 4?" | They are equally high: 436 and 434 in a fraction. The 4 looked shorter because only a tip touches the top line and only a thin foot the baseline. Roger compared six heights of the bar and three widths | As wide as the 2 (470 in Regular, it was 479), with the bar at 23% of the height, it was 30%. The weight sits lower and the hole is larger (✅ Roger, "stick with E for the moment") | 👁 for how high it looks; `qa_language.py`: as wide as the 2; `qa_lines.py` for the real height |
| ‰ in Mono: why are the noughts under the slash? | A cell was too narrow for a full bar with two noughts beside it | Thinner strokes and narrower noughts beside a full bar | `qa_separation.py`; the layout 👁 |
| In Mono ExtraBold the 4 of ¼, ¾ and ⅘ had no hole | Found by Claude while checking. The fraction is squeezed into one cell, and bold strokes and gaps left the 4 no room | These three keep Regular's stroke in every weight of Mono | `qa_separation.py`, once their lines leave its known list |
| Vietnamese "thể", "bản": letters step at the baseline | The same 10 past the line as above; it touched every language | Fixed for every language by the first row | `qa_lines.py` |
| In Vietnamese ấ and ầ, the two accents touch | Found by Claude. In Regular they ran into each other in every font, and in bold when slanted | At least 35 between them, about 0.4 pixels at 11px. The hat moves aside a little, so the pair stays over its letter | `qa_language.py` |
| Mono at 12px: "some sort of dither/off-colour on the text" | A letter was 620 wide: 14.88 pixels at 12px on a Retina screen, so no two copies of a letter got the same pixels (they differed by 19%, and by 0% at 625) | 625 wide. Whole pixels at 16 and 24px, and at 12 and 20px on Retina; not at 14 and 18px | `qa_small.py`, for every font with one width, new ones too |
| Mono ExtraBold at 12px "looks almost like "micro" version" | Small sizes added weight to every stroke. That helps Regular and fills the gaps in bold | Bold is lighter below 16px. It costs about 9% in file size, 13 KB for the everyday file of Sans, because small bold now has corrections of its own | `qa_small.py`, `qa_optimise.py` |
| In bold slanted Mono at 11px, 5 and S are nearly the same | Found by Claude. The bowl of 5 sat exactly where the lower curve of S runs. A shorter flag, tried on 2026-12-28, made it worse | A higher bowl and a slightly longer flag in bold, in every font. Difference at 11px 30%, it was 24%; Regular has 36% | `qa_confusables.py` |
| Are a and o too close in small ExtraBold? | Measured with soft edges, at every place a letter can fall on the pixels: 19% different, the same as in Regular. The check on GitHub counts hard pixels, so one row of pixels moves its result | No change. A longer tail adds 1 to 3 points and makes every a wider | `qa_confusables.py` |
| Some rare bold letters look too pale | Found by Claude: Ɣ ɣ ɬ ǥ Ҵ ҵ and letters with a slash took as little as a third of the added weight, to keep their gaps open | Only the line struck through a letter stays light, as in ħ; loops get larger and stems move apart. In Sans, 146 of the 169 living letters now take the full weight, it was 138, and the others take more of it than before; besides small raised letters these are Ⱥ Ɇ ɇ Ɍ Ҍ ҩ Ǥ ǥ. In Mono, two capitals in one cell (Ǆ Ǌ Ǉ) stay light | `fit_bold.py` picks the heaviest stroke whose gaps stay open; `qa_separation.py` |
| ☁ has stubs inside its outline | Found by Claude. Bold strokes made a stub where two puffs meet | Three puffs, and little added weight in bold | `qa_bumps.py` |
| Web pages never loaded the 169 extra letters of Easy Read and Narrow | Found by Claude. The files were there, but `web/arbux.css` didn't name them | They are named, and ⹁ is in them too | `qa_integrity.py`: every web file must be named |
| Do other fonts have the same trouble? | Uneven pixels: no, only fonts with one width. Small bold: yes, see the table below | The lighter small bold in Sans, Easy Read and Narrow too (✅ Roger, "Yes - thank you") | `qa_small.py` |
| Easy Read lacks ⹁ and ƭ. Why? | It held only the first character set. All 10,309 characters (9,954 that can be seen, and 355 hidden ones) would add about 2 MB to each font, mostly symbols, which look much the same in any font and can come from Sans | Easy Read and Narrow got the 169 letters and marks that living languages use, ⹁ and ƭ among them (✅ Roger). Other rare signs come from Sans | `qa_coverage.py` counts all fonts together; `living_letters.txt` is the list |
| Playing cards: "The placement of the letter/number is too high" | The rank stood 13 from the top edge, with 85 between it and the suit, and 28 below the suit | About as much above as between and below (now 67), in one colour and in colour | `qa_language.py` |
| Playing cards: "Check the holes ... e.g. 4. the hole is quite small. Any options?" | The strokes were as thick as ExtraBold. The hole in the 4 was 16 wide, in A 32, in 6 and 9 82 | Thinner strokes and slightly larger letters, with the suits 10% smaller (✅ Roger, option 2 of 3). The 4 now has 40, A 56, 6 and 9 110 | `qa_language.py`: no hole under 36 |
| "Why are playing cards black and white again?" | They never lost their colour. Arbux Colour holds the coloured cards; Sans and Mono hold a version in one colour, for text and for apps without colour. The review page didn't say which one it showed | The page says it, with a button to the other version | 👁 |
| The star on the 22 tarot cards had a filled notch | Found by Claude: a thick pen went round the outline of ★ and closed one corner | The star has five even points | 👁 |
| Cherokee looks much smaller than other scripts | Its small letters are its capitals at 552 high instead of 700. Published fonts do the same | No change: don't enlarge them | Not needed |
| Burmese lines stand very close together | The script stacks signs above and below its letters, so it needs more line height than English | The review page gives each script the line height it needs; an app has to do the same | 👁 |
| The handwriting font doesn't feel natural | Upright, every copy of a letter the same, an even pen | Two fonts, Neat and Quick, in place of Joined (✅ Roger) | 👁 |
| Joins to i and l should be low, not up the letter | Joins went to the top, where the pen starts | After a letter that ends low they meet the upright at 40% of the x-height | 👁 now; `qa_joined.py` once the two fonts are built from `tools/` |
| Which letters don't join on, and why? | b, p and s end curling back to the left, so a join would have to double back. Capitals stand alone, as most schools teach. Small breaks also show where a letter ends, which helps dyslexic readers and children | b, p, s and capitals end a join. g, j and y join on with a small loop, q joins u, and letters join into x and z, in both fonts (✅ Roger, "Both, small loop") | 👁 now; `qa_joined.py` later |

How full the gaps inside e and s are at 12px on an ordinary screen (0% open, 100% closed), before and after bold was made lighter:

| Font | Bold before | Bold now | ExtraBold before | ExtraBold now |
|---|---|---|---|---|
| Sans | 48% | 30% | 57% | 46% |
| Easy Read | 48% | 29% | 57% | 46% |
| Mono | 48% | 30% | 58% | 46% |
| Narrow | 29% | 18% | 35% | 26% |
| Inter, to compare | 25% | | 28% | |

On a Retina screen ExtraBold was up to 14% closed at 12px, and 25% when slanted. Now every gap is open there from 10px up.

## 13. Third review, 31 December 2026

Roger asked for another adversarial review with a font designer and a graphic artist. It had 24 findings, each with drawn options, and Roger picked one for each on the same day (issue #343).

| # | What was wrong | Roger's pick |
|---|---|---|
| 1 | A hole in front of j: its hook reached back and pushed it away | "Half way". Not fully even: that would bring j too close to g and a comma |
| 2, 21 | Micro: B read as 8, S as 5, and é ê ë looked the same | Redraw every unclear letter, and the European accents |
| 3 | Double quotes were wider apart in bold than two letters (143 and 161) | A gap of 110 |
| 4 | ExtraBold (128) was as dark as the SemiBold of other fonts | A stroke of 148 |
| 5 | Narrow ExtraBold (104) looked like Bold | 116, with Bold unchanged |
| 6 | Letters of bold Mono had strokes from 92 to 128 | Everything 112, m and w 104 |
| 7 | In headlines the signs were darker than the corrected letters beside them | Correct the signs too |
| 8 | The slash in 24/7 stood 161 from the 4 and 68 from the 7 | 90 on both sides |
| 9 | Dashes in ranges stood far from the figures (165 in Regular) | A third tighter in Regular |
| 10 | Underscores in a row left gaps | Joined |
| 11 | – and — were equally long in Mono | Three clear lengths |
| 12 | ~ ^ # * % looked small | 15 to 25% larger |
| 13 | Currency signs had strokes from 74 to 128 | One stroke. The drawing showed 108 beside letters of 128. Beside the heavier letters of 148 it is 114, or ₹ and ₺ close up |
| 14 | The bullet hardly grew in bold | 300 in ExtraBold |
| 15 | ± was taller than + and stood lower | Slightly smaller and centred |
| 16 | ● was smaller than ○, and shapes changed size with the weight | Fixed sizes, ● as large as ○ |
| 17 | © and ® had different sizes, and ⓘ another | ® small and raised, © and ⓘ as tall as a capital |
| 18 | ⇒ was shorter than →, and ⇔ closed into a diamond in bold | Redrawn to match → |
| 19 | Mono's bold fractions had strokes from 58 to 78 | About 78 |
| 20 | Superscript changed figures only, so 21st and xⁿ⁺¹ broke | All raised letters too |
| 22 | Joins in headline sizes had small kinks | All of them before 0.600 |
| 23 | 🙏 looked like one blade and 🤷 had bars for hands | Redraw both |
| 24 | The spec was out of date in five places | Correct it |

**Roger's questions**

- "Why is the bold 7 so short? It looks like it's above the 4's line. Should the slash be both above and below the numbers?" The 7 is exactly as tall as the 4 at every weight. The old slash hung below the figures only, from −151 to 700 in Regular, and that pulled the 7 up to the eye. It now reaches as far above as below: from −75 to 775.
- "Is there a way to make two underscores look completely joined together if they are adjacent?" Yes: kerning lays the round end of one inside the next, so no notch shows. In Mono every character keeps its own cell, so they stay apart there.
- "Add a little more space in the bold r internal text" (®). The R in bold ® has a finer pen than its ring, and a larger eye.

**How it was built** (💡 Claude's choices)

- 130 instead of 90 was tried between 7 and a slash and between a slash and 4, because their straight strokes run along the slash. ✅ Roger, 1 January 2027: "90 everywhere is better."
- ExtraBold is drawn at 148 and the weight axis has a bend at 700, so nothing changes up to Bold. The corrections for bold letters run on past the point where they were full before.
- At 10px and less ExtraBold stays at 114, as Roger chose on 29 December.
- About 220 crowded characters of Sans (`tools/calm.txt`) and 270 of Mono (`tools/calm_mono.txt`), such as Æ, ₹, circled letters and arrows with a stroke through them, keep a lighter stroke in ExtraBold. With the full one their gaps closed. Those of Mono are also drawn for the broad pen of Sans first and thinned after that, because drawn for a lighter pen their parts moved together.
- The kinks in headlines came from rounding: each of the twelve steps of a variable font was rounded by itself, and together they moved points by up to 2 units. `tools/slim.py` now lets each step make up for the ones before it. `tools/varstroke.py` also keeps the point between two curves on their common line in every weight. The check now covers headline sizes too (`tools/qa_bumps.py --large`).
- Joined and the overseas previews kept the ExtraBold they had, because their letters were drawn for it. Section 14 has what followed.
- On web pages, `sups` and `subs` raise the letters a to z, figures and + − = ( ). All other raised letters work in the installed fonts only: they would make every page about 25% heavier.

## 14. ExtraBold of Joined and the overseas fonts, 1 January 2027

ExtraBold of Joined had a stroke of 118 and the overseas previews one of 128, beside 148 in Sans. Roger: "why hold off on the lighter extra bold issue?", and then "Do both and then release 0.6 please" (issue #344).

**How it was built** (💡 Claude's choices)

- **Joined** has a drawing of its own for Bold now, so nothing changes up to Bold. ExtraBold is drawn with a pen of 168 instead of 134. A pen is widest in curves, so upright strokes come out at about 148. Level strokes take 20% less, or e and s would close. Letters are up to 23 units wider, the bar of e starts lower, and v, w and the hook of j have more room.
- Capitals and signs of Joined come from Sans with 148. Those that Sans keeps lighter keep 118.
- The web file of Joined grew from 223 KB to 307 KB, because Bold and ExtraBold are now stored apart. A version that stored only small letters twice saved 30 KB, and was not worth a second way of building.
- **Overseas:** `tools/fit_overseas.py` draws each letter at 148 and then lighter, and keeps the heaviest stroke at which no part joins another, no space closes and no new dent shows when zoomed in. Small signs above and below the letters keep 128, because in Hindi two of them ran into one another. If more than a quarter of the letters of a script need less, the whole script gets less, so that words stay even. Letters that join share one stroke, or the joins would show a step.
- The first check on GitHub failed about half of the scripts, for two reasons. Heavy letters are set tighter, so some came within 45 units of each other: they keep the space of before now. And small loops shrank or moved. The fitting tool now builds the ExtraBold of each script, runs the same checks on it, and gives a letter with a fault a lighter stroke until none is left. A few letters stand at the limit already, and get a little less than before.
- The feet of v and w in Joined had a small notch, because the pen turned too sharply there. The foot is a little wider now.
- A crowded letter that takes less in ExtraBold is up to 10% lighter in Bold too, as in Sans.
- **Chinese** stays at 128. With 148 about half of a sample of 160 characters closed up or had parts run together, simple characters as often as dense ones.
- The weight axis of each script bends at 700, so that Bold keeps the stroke of 114.

## 15. Native readers come first, 1 January 2027

✅ **Roger:** "Make native language understandability a principle please". It came up with the Cyrillic б, which looked like a 6, and ы, whose two parts nearly touched.
Roger also asked for a review of Cyrillic "rather than reusing the latin design system. They should be compatible but not hinder native language user's reading."

💡 Claude chose the wording and the place: above the priorities in section 2 of the design spec, because it holds for all of them. It changes no letter by itself. The work it leads to is in the issues.

## 16. ы, б and the alchemy bowls, 1 January 2027

✅ **Roger** asked: ы needs "a smidge more space", then "make sure there is clear distance". He approved the trial ("Proposed is better"). б should have "a harder top stem for the left join into the main oval", and on the first trial, whose bar was nearly level: "The bar at the top is more nuanced in its slope". Then: "fix those issues please".

💡 Claude's choices:

- **ы:** 45 more room up to Regular in Sans, fading to none in ExtraBold, which Roger found about right. Mono keeps the 45 and gains up to 45 more in bold, because the squeeze into the cell takes room away. The tiny ы (raised, lowered, above a letter) gets more room in bold, because its stroke is thick for its size.
- **б:** the bar leaves the stem at 3 degrees and ends at 15. In bold the oval is up to 4% lower and the stroke 14% thinner. The wedge between bar and oval is a little long in bold and in the tiny forms; it is listed in `tools/qa_separation_known.txt`, because giving it more room by lowering the bar broke the stroke. Roger has not seen this slope confirmed.
- **Alchemy:** the curves that grow out of bars start and end level (`Level` in `tools/more_ancient.py`). The foot of 🝫 went, as the level bowl makes it.

## 17. The square root on web pages, 2 January 2027

✅ **Roger** saw that the root sign and the bar of an equation did not join, and asked for the gap and the step in height to be fixed.

💡 Claude's choice: the sign in Arbux Math ends at the top of its long stroke, and its width ends there too. A short bar of its own always showed as a step in Chrome, which centres the bar of a root on the top of the sign. Firefox and Safari have not been tried.

## Where the exact numbers live

| Topic | File |
|---|---|
| Weights, optical sizes, tightening | `tools/build_var.py` |
| Letter widths, side spacing | `tools/build_caption.py`, `tools/build_weights_demo.py` |
| Roger's kerning corrections | `tools/kern_review.py` |
| Word spaces, room around figures and accents | `tools/build_preview.py` |
| Why these rules help reading | `docs/research.md` |

**Changing this spec:** update it in the same pull request as the font change, with the label for who decided.
