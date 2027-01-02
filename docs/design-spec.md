# Arbux design spec

The rules in force, one line each. If the fonts and this page disagree, one of them is wrong: fix it or ask Roger.
Why each rule exists, when it was decided and what was tried before: [design-history.md](design-history.md).

**Last updated:** 1 January 2027. Numbers are thousandths of the text size unless they say px.

| Label | Meaning |
|---|---|
| ✅ | Roger decided or asked for it. Only Roger changes it |
| 💡 | Claude's choice or advice. Roger hasn't confirmed it |
| ⏳ | Decided, but not finished in the fonts |

## 1. Purpose

✅ A font that makes reading easy and stays readable at many zoom levels.

- **For:** general readers, dyslexic readers, low-vision readers and children, all in one family.
- **Main target:** a zooming app, where the same text can be tiny or huge. Screens first, print second.
- **Original:** nothing is copied from another font.

## 2. Priorities, in order

✅ **Principle: native readers come first** (Roger, 1 January 2027). Text in any language must read naturally and easily to the people who grew up reading it.
It holds for every priority below. In practice (💡):

- Each script follows its own conventions. Scripts share a look, so that they go together on a page, but no script is drawn by the rules of Latin where that makes it harder to read.
- Where a language or country has its own form of a letter, its readers get that form.
- If the Arbux look and a native reader's ease of reading clash, the reader wins.
- People who read the language judge it. Computer checks don't replace them.

✅ When two rules clash, the higher one wins.

| | Priority | In practice |
|---|---|---|
| 1 | 👁️ **Clear letters** | Each letter can be identified on its own |
| 2 | 🔍 **Readable at every size** | Shapes and spacing adapt smoothly from tiny to large |
| 3 | ↔️ **Even spacing** | Gaps look equal to the eye, not just to a ruler |
| 4 | 🙂 **Warm look** | Rounded and friendly |
| 5 | 📦 **Small files** | Smaller only if nothing visible changes |

## 3. Letter shapes

The fifteen rules behind every drawing, with pictures: [design-language.md](design-language.md). Decisions on single characters:

| Character | Rule | |
|---|---|---|
| All | Rounded, warm and without serifs, with open shapes and even strokes | ✅ |
| I l 1, O 0 | Never look alike | ✅ |
| a | The simple, handwritten one with a small tail, upright and italic. `ss02` gives the printed one | ✅ |
| Small copies of a, æ | ⓐ ℀ have no tail. ª, upright æ, the medieval pairs and phonetic ɐ keep the printed a | 💡 |
| b d g p q | The round part runs straight into the stem, without a knob | ✅ |
| d | No foot in Sans, Mono, Narrow and Math. A small tail in Easy Read and with `ss01` | ✅ |
| q | Flicks up at 45 degrees from a sharp point, with a little air beside the stem: 5% in Regular, 10% in ExtraBold | ✅ |
| i j | A large dot, high enough to see on its own. j stands half as far from the letter before it as an even gap would put it, because its hook reaches back | ✅ |
| e | The leg turns up towards the bar and stops with a clear gap. The bar stays at the same height in every weight, and is thinner than the other strokes in bold | ✅ |
| s S | The top stands in the middle over the bottom, not to the left of it | ✅ |
| f t | Bars move down as the weight grows. Bar ends stay square | ✅ |
| ß | Open, so it doesn't read as B | ✅ |
| Q | The leg goes right through the bowl at 45 degrees, and leans with the italic | ✅ |
| Z z N M 1 2 4 7 | A slanting stroke runs into a level or upright one without a step | ✅ |
| 0 | Plain and 420 wide in Sans. Slashed in Mono (✅), and with `zero` | ✅ |
| 4 | As wide as 2, with its bar at 23% of the height | ✅ |
| 5 | A higher bowl and a longer flag in bold, away from S | 💡 |
| . , : ; ! ? | Larger dots. Comma, semicolon and quotes are one shape; in bold the tail is shorter and lighter | ✅ |
| “ ” ‘ ’ | All level with the capitals. The two marks of a double quote stand 110 apart in bold (118 in ExtraBold) | ✅ |
| • | 180 across in Regular, 300 in ExtraBold | ✅ |
| / \\ | From 75 below the figures to 75 above them, in the middle of the space between two figures: 90 on both sides | ✅ |
| - – — | Three lengths that can be told apart. In Mono 330, 460 and 585 | ✅ |
| _ | Several in a row join into one line. In Mono they stay apart | ✅ |
| 9–5 | In a range, the dash stands a third closer to the figures than it did: 110 in Regular | ✅ |
| $ | One line through the whole S; lighter than the S above Regular (💡) | ✅ |
| & § @ | & is one motion. § is two linked hooks. @ has a clear gap at the leg of the a, which runs into the ring | ✅ |
| † ‡ | Raised: they hang from the height of the capitals | ✅ |
| ½ ¼ ¾, `frac` | Figures stand clear of the bar, with the same air on both sides | ✅ |
| % ‰ ‱ | Separate noughts, beside a bar of full height | ✅ |
| ą į ơ ư ΅ | The ogonek opens to the right. The horn grows out of the letter. The stroke of ΅ stands between its dots | ✅ |
| \| | From above the tall letters to the foot of g, away from l | 💡 |
| + − = < > ÷ × ± | + − = < > ÷ are 436 wide in Regular. × goes with them, a little smaller. ± is no taller than + and stands on the same middle | ✅ |
| ~ ^ # * % | Large enough to read as signs, not as accents or dots: 15 to 25% larger than before 31 December 2026 | ✅ |
| € £ $ ¥ ₹ ₺ and other currency | One stroke for all: 114 in ExtraBold, beside letters of 148. 💡 Crowded ones, such as ₩, are lighter | ✅ |
| ● ○ ■ □ ▲ △ ◆ ◇ | As large in every weight. ● is as large as ○ and ■ as □ | ✅ |
| ® © ⓘ | ® is small and raised. © and ⓘ are as tall as a capital | ✅ |
| ⇒ ⇐ ⇔ ⇑ … | As long as →, with a head as high | ✅ |
| `sups`, `subs` | Every raised or lowered letter and sign that Unicode has, not only figures | ✅ |
| Italic | Leans 12 degrees, with a few handwritten forms. Not cursive | ✅ |
| ы Ы | The bar stands well clear of the bowl, at every weight as far as in ExtraBold | ✅ |
| б | An upright stem rises from the oval, turns a round shoulder, runs almost level and lifts at its end. A firm stem is Roger's; the slope is Claude's | 💡 |
| √ in Arbux Math | No short top bar of its own: it ends where the browser's bar begins, because Chrome draws that bar half a line high. Arbux Sans keeps it | 💡 |
| Micro | Letters that looked alike (B 8, S 5, Z 2), signs and the accents of European languages are set pixel by pixel. ½ has a wide 2, and * has six arms. 💡 Letters with two accents (ấ) and circled numbers don't fit in 8 pixels and are not clear | ✅ |

**Bold** (above Regular):

- ✅ Parts that should be separate stay separate: the holes of a and e stay open, and g's lower loop stays clear.
- ✅ Stroke ends are flat with soft corners, in ExtraBold half way between a small corner and a round end. The overseas preview fonts keep the small corner (💡 Claude: the softer one dents their drawings). 💡 Dots stay round, and tips and feet of v w x k A K are cut level with the line.
- 💡 Curled marks and the bars of ħ đ ƀ take only part of the added weight.

**Optional shapes**, off by default:

| Switch | What it does | |
|---|---|---|
| `ss01` | A tail on d, so b and d aren't mirror images | ✅ |
| `ss02` | The printed a | 💡 |
| `ss03` | A small frame for each hidden character. Must stay off by default: emoji and some scripts need them out of sight | ✅ |
| `zero` | A slashed 0 in Sans | ✅ |
| `dlig` | Joins f to i or l, in Sans | 💡 |

**By language** (`locl`): ✅ Romanian, Catalan, Dutch, Turkish and Bulgarian get their own forms when the text says its language. 💡 The forms are Claude's.
⏳ No Bulgarian reader has checked them.

### Where letters end

✅ Every end stands exactly on its line, flat, pointed or curved, in every font. If a character goes over a line for any reason, the reason stands here.
`tools/qa_lines.py` stops the build otherwise.

| Line | Height |
|---|---|
| Baseline | 0 |
| Small letters | 562 in Regular |
| Capitals and figures | 700 |
| Tall letters | 750 |
| Tails | −210 |

Joined has lines of its own: 520, 735, 775 and −222.

| Where | How far off | Reason |
|---|---|---|
| Round letters in large text, above 24px and in full from 48px, in Sans, Narrow and Easy Read | 9 past | A curve that only touches the line looks too small (✅ "Headline corrections", section 4) |
| Top of t, dots of i and j | They belong to no line | Their own height |
| Leg of Q | 50 below | It goes through the bowl |
| Any letter | up to 1 | Points sit on whole units |
| Mono, Medium to ExtraBold at 5 to 10px: tails of g j p q y | up to 6 deeper | The letter is stretched to its lines, tail included |
| Joined: x and the tops of v and w | 2 to 4 past | A stroke ends round at a slant |
| Mono ExtraBold: capitals with Greek breathings, a few crowded signs | up to 20 short | Not on purpose: issue #298 |

### Characters that share a shape

✅ An accented letter, and its Greek or Cyrillic twin, holds the plain letter unchanged. The list with measurements is [shape-map.md](shape-map.md).

## 4. Weight

- ✅ Weights run from 200 to 800 without steps. The default is a light stroke, named Regular (400).
- ✅ Strokes: 48 in ExtraLight, 72 in Regular, 114 in Bold and 148 in ExtraBold. The steps from Bold to ExtraBold are therefore larger.
- ✅ Narrow: the same up to Regular, then 96 in Bold and 116 in ExtraBold. Mono: the same up to Regular, then 102 and 112.
- ✅ Joined and the overseas previews follow the ExtraBold of Sans (Roger, 1 January 2027: "Do both"). Bold stays as it was.
- 💡 Joined: 148 in upright strokes and about 134 in level ones, so that the eye of e and the gaps of s stay open.
- 💡 Overseas: 148 in the 101 scripts whose letters have room for it, 133 to 143 in 71, and still 128 in Chinese, Small Seal and seven joined scripts. Two letters never come nearer to one another than they did at 128. Crowded letters are lighter than the others of their script, and small signs above and below keep 128. The list is `tools/overseas_bold.txt`.
- 💡 Overseas in small text: 114 in ExtraBold at 10px and less, as in Sans. Fonts with one drawing for every size, such as Chinese, don't have this.
- ✅ Bold letters are wider and sit closer together.
- ✅ Below 16px bold gets lighter: 114 in ExtraBold at 10px and less. Light and Regular get a little heavier.
- ✅ Letters and figures of Mono have even strokes: 112 in ExtraBold, and 104 for m w M W. 💡 Crowded ones, such as æ and щ, are lighter.
- ✅ Fractions of Mono have a stroke of 78 in ExtraBold.
- ✅ Grade (`GRAD`, 0 to −100) thins the strokes for dark backgrounds, and no text moves. 💡 −50 is the suggested value.
- ✅ Every set of characters follows the weight: tiles, cards, chess, music, arrows, stars, maths alphabets, old computers and colour emoji.
  💡 A plain solid shape such as ♥ stays as it is (✅ ● and ■), and blocks that must join up keep their size.
- ✅ In the maths alphabets, bold stays bolder than plain at every weight.
- 💡 Crowded signs take less of the weight, so that their gaps stay open (`tools/fit_bold.py`, `tools/fit_solid.py`).
- ✅ Overseas scripts look as dark as the English beside them.

### Headline corrections

✅ They start above 24px and are complete from 48px up, in Sans, Easy Read and Narrow. Text sizes keep even strokes and exact lines.

- Level strokes of letters, figures and common signs (€ + = ( ) & ? …) are thinner than upright ones: by 7% in ExtraLight, 14% in Regular and 23% in ExtraBold.
- Round letters go 9 past their line.

### Signs in bold

✅ Arrows, stars, boxes and other line signs have one medium-bold stroke, 104 in ExtraBold where letters have 148, and 90 in Bold. Heads and shapes are larger, so that the lines keep room.

- ✅ An arrow is 1.35 times as long as n is wide. ☆ ★ ☐ ☑ ☒ ✉ are 10% larger in ExtraBold.
- 💡 Crowded signs, such as ⌫, keep Regular's stroke.

## 5. Spacing and size

| Size on screen | Spacing | Shapes | |
|---|---|---|---|
| **10px and below** | Wide and airy | Taller and slightly heavier. h d l stand taller, so h is not read as n | ✅ |
| **10 to 16px** | Tightens by 2% per letter | Blend to normal | 💡 |
| **16 to 24px** | Steady | Normal | 💡 |
| **24 to 48px** | Sans tightens by a further 2% | Headline corrections come in | ✅ |
| **48px and up** | Steady | Headline corrections, complete | ✅ |

- ✅ Space by eye. Letters stay wide, with strong kerning. Gaps in a word are even, upright and slanted (`tools/qa_rhythm.py`).
- ✅ Changes with zoom are gradual, and tiny text is never replaced by grey bars.
- ✅ Tightening comes equally from the left and the right of a letter.
- ✅ Figures have their own widths, with even gaps. `tnum` gives one width, the same at every weight.
- ✅ Word spaces are wide enough to separate numbers. a and d in "Reading" sit 1.6% closer still.
- ✅ Mono is 625 wide, a whole number of pixels at common sizes. It is sharpest at 8, 16, 24 and 32px, and on Retina screens also at 12, 20 and 28px. Any new font with one width needs that too (`tools/qa_small.py`).
- ✅ No character is cut off. Every font's line reaches from 1,075 above the baseline to 330 below, and Micro's from 1,250 to 375 (`tools/qa_linebox.py`).
- ✅ The small-size design is never removed to save space.
- ✅ For text of 8px on ordinary screens, use Arbux Micro. It is sharp at 8px and whole multiples only, so smaller text needs 8px too.
- **Zooming apps** must set the optical size from *text size × zoom*: `web/arbux-zoom.js`.

### Nothing touches

✅ No two letters, figures or marks touch, in any font, weight or size. `tools/qa_touching.py` stops a change when a pair comes closer than 12 (💡 the limit).

- ✅ After ľ and ť the next letter moves away when it would run into the mark. The mark keeps its shape.
- ✅ A 4 after a comma or full stop keeps a gap of 100.
- ✅ Narrow doesn't tighten in large text, and its capitals keep at least 70.

## 6. Recommended text settings

✅ Accepted as a starting point. 💡 The small print values are Claude's. No reader has tested them. Sizes are at 100% zoom.

| Where | Size | Line height |
|---|---|---|
| Long reading | 18px | 1.6 |
| Notes and body text | 16px | 1.6 |
| Cards and interface | 14px | 1.5 |
| Labels | 12px | 1.4 |
| Small print, never for what people must read | 11px | 1.5 |

Columns hold about 65 characters. At 16px, Arbux runs about 10% wider than Inter and 16% wider than the Mac system font.

## 7. The fonts

| Font | Rules of its own | |
|---|---|---|
| **Mono** | One width of 625. Slashed 0. `i j l` have extra feet and flags | ✅ |
| **Easy Read** | Sans with `ss01` always on, for dyslexic readers, children and small print. 💡 3% more room per letter, 19% per word | ✅ |
| **Narrow** | 80% as wide. The same stroke up to Regular, lighter in bold (section 4). 💡 For short text from 12px up | ✅ |
| **Math** | Equations. One weight. Brackets, roots and sums grow | ✅ |
| **Joined** | School handwriting from about 16px up. ⏳ Becomes two fonts, Neat (leans 3 degrees) and Quick (leans 8 degrees) | ✅ |
| **Micro** | Pixel text at 8px | ✅ |
| **Colour** | Every emoji, game tile, playing card and Chinese chess piece, in flat colours | ✅ |
| **Previews** | Every other script of Unicode, outside the main fonts until native readers approve it | ✅ |

### Arbux Joined

- ✅ Upright, semi-joined school letters. Handwritten joins, a little lighter than the letters, go to where the pen starts the next letter.
- ✅ f stands on the line. ß is the one German schools teach. A letter that belongs mainly to one language follows that country's schools (💡 the models).
- ⏳ In Neat and Quick: g j y join on with a small loop, q joins u, letters join into x and z, and joins to i and l meet low. b p s and capitals end a join.
- 💡 Until then b g j p q s y don't join on, and there is no italic, Greek or Cyrillic.

### Colour emoji: Arbux Colour

- ✅ Flat colours with a dark outline, all original. Emoji are 25% larger than they were in 0.500, and ☁️ is white.
- ✅ No white outlines. 💡 On a dark page a dark object keeps a thin soft grey rim, and lines that stand free follow the text colour.
- ✅ The outline follows the weight up to Regular, and is no thicker in bold.
- ✅ Playing cards, mahjong tiles, dominoes and Chinese chess are in colour.
- 💡 A separate font in COLR version 0, never slanted. Domino pips and coloured circles can be told apart without seeing colour.
- 💡 On web pages, name Arbux Colour before Arbux Sans.

## 8. Characters

- ✅ Sans and Mono hold all of Unicode's Latin, Greek and Cyrillic, and its symbols, in one colour. 9,954 characters that can be seen; 10,309 with the hidden ones.
- ✅ Easy Read and Narrow hold the everyday set and 169 rarer letters of living languages.
- ✅ Every script in Unicode gets drawn, as an original. Status: [overseas-scripts.md](overseas-scripts.md).
- ✅ Chinese characters take the form of the reader's country.
- ✅ Every character that ThoughtKnot needs is in: [thoughtknot-characters.md](thoughtknot-characters.md).
- 💡 Cherokee's small letters are its capitals at 552 high. Don't enlarge them.

## 9. Files and use

- ✅ Variable TTF first, then OTF, TTF and WOFF2, under the SIL Open Font License. TTF, OTF and UFO files are attached to releases, not kept here.
- ✅ Every font reads "Designed & directed by Roger Bucks, drawn with Claude". 💡 Its maker is "The Arbux Font Project", with the code `NONE`.
- ✅ A web page downloads only the groups of characters it uses, from one folder with one stylesheet. 💡 The groups: `tools/webfonts.py`.
- ✅ Every major build is optimised, with no visible change: [optimisation-standard.md](optimisation-standard.md).
- ✅ A stand-in font keeps web pages steady while Arbux loads.
- ✅ In Obsidian, Arbux is its own theme.
- ✅ Single letters are offered as SVG artwork, on the letter picker page.

## 10. What Arbux won't do

- 🚫 Colour in Arbux Sans or Mono. (✅)
- 🚫 Borrowed letters. Scripts are drawn as originals or left to the device. (✅)
- 🚫 Trade clear letters for style or smaller files. (💡)

## 11. Checks

✅ Every rule that can be measured has an automatic check: [checks.md](checks.md). Results that are known and allowed are listed with their reason in `tools/*_known.txt`.
People judge the rest: whether handwriting looks natural, and whether a slant or a bold weight looks right.

**Smallest visible gap, by text size** (💡)

| 8px | 11px | 16px | 24px | 36px | 72px |
|---|---|---|---|---|---|
| 0.35px | 0.5px | 0.6px | 0.75px | 1px | 1.5px |

**Waiting for Roger:** a look at every size and style on the test page, 3pt to 72pt ([#189](https://github.com/rogerbucks/arbux-font/issues/189)).

## Changing this spec

1. Change the rule here, in the same pull request as the font.
2. Add the date, the reason and what was tried to [design-history.md](design-history.md).
3. Give each the label of who decided.
