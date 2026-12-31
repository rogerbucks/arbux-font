# Design language

What makes a letter look like Arbux: fifteen rules that every drawing follows. Numbers are in thousandths of the text size, for Sans Regular.

Written by `python3 tools/make_language.py`: change the rules there. `python3 tools/qa_language.py` measures every Latin, Greek and Cyrillic letter against them, and
stops a build when one breaks a rule without a stated reason. Who decided what is in [design-spec.md](design-spec.md).

## 1. One pen

<img src="language/one-pen.svg" alt="One pen" height="190">

Every letter is drawn with one round pen, 72 thick in Regular. Level, upright and slanting strokes are equally thick, and ends are round. Headlines are the exception: from 48px up level strokes are thinner, by 14% in Regular.

**Why:** Even strokes hold up at tiny sizes, where thin parts vanish first.

## 2. Lines

<img src="language/lines.svg" alt="Lines" height="190">

Flat and pointed ends stand exactly on the line: 0, 562 for small letters, 700 for capitals, 750 for tall letters, −210 for tails. Curves end on it too. Only in headlines, from 48px up, do curves go 9 past it.

**Why:** Many fonts let curves dip past the line, so that they look as large as flat letters. On screen that shows as a step between t and h, so Arbux does not.

## 3. One bowl

<img src="language/one-bowl.svg" alt="One bowl" height="190">

b d g o p q share one round bowl, 463 wide. The bowl of a is 2% narrower, which keeps it further from o. c and e are narrower too, because they are open on one side.

**Why:** Equal bowls give text an even rhythm. The stems and tails tell the letters apart.

## 4. One arch

<img src="language/one-arch.svg" alt="One arch" height="190">

n h m share one arch, and u is that arch turned round. n, h and u are equally wide (440); m has two arches of 80%. r is the start of the arch.

**Why:** The arch leaves its stem in one smooth line, without a notch that fills in when small.

## 5. Open ends

<img src="language/open-ends.svg" alt="Open ends" height="190">

Round letters that are open, C G c and those like them, stop 46 degrees above and below the middle.

**Why:** Wide openings keep c from reading as o, and e from reading as a filled ring.

## 6. Bars

<img src="language/bars.svg" alt="Bars" height="190">

Bars sit just above the middle in straight capitals (E H at 364) and exactly in the middle of round ones (Θ Э Ю at 350). F, P and R go lower, A lowest, because they are open or wide below.

**Why:** The eye sees the middle a little too low, so a bar at half height looks as if it sags.

## 7. Hooks, tails and feet

<img src="language/hooks-tails-and-feet.svg" alt="Hooks, tails and feet" height="190">

f, j, g and ʃ end in a round hook. t and l end in one small foot, and a in a smaller one. q flicks up at 45 degrees from a sharp point, just long enough to leave a little air beside its stem. The bars of f and t are level, and so are those of ħ đ ƀ ђ ћ.

**Why:** Hooks and feet make l, t, i and a hard to mistake for each other, and q for p.

## 8. Dots

<img src="language/dots.svg" alt="Dots" height="190">

Two sizes: 104 across on i and j, 99 in punctuation. Both are wider than the pen.

**Why:** Dots are the first thing to disappear on a small screen.

## 9. Even spacing

<img src="language/even-spacing.svg" alt="Even spacing" height="190">

The white between two letters is the same all along a word. No pair of small letters has less than nine tenths of the room between n and o. Any two figures get the same room, and each figure keeps its own width. A slanted letter stands exactly where its upright letter stands.

**Why:** Uneven gaps make a word fall apart: in freedoms, a loose o reads as a break.

## 10. Slants

<img src="language/slants.svg" alt="Slants" height="190">

Slanting strokes are straight and come to a point on the line. Pairs lean alike: A V v y by about 20 degrees, X x by about 35, Z z by about 32.

**Why:** Similar angles make slanting letters look like one family beside the upright ones.

## 11. Widths

<img src="language/widths.svg" alt="Widths" height="190">

Capitals come in three widths: narrow (E F L), middle (H N U T, all 486) and wide (O C G D). M and W are widest. Figures are as high as capitals.

**Why:** Classic proportions: words get a shape of their own, which helps you to recognise them.

## 12. The same shape is the same drawing

<img src="language/the-same-shape-is-the-same-drawing.svg" alt="The same shape is the same drawing" height="190">

å holds the plain a. Cyrillic а is the Latin a. И is N and Я is R in the mirror, and ɔ is c. Accents have one drawing for small letters and one for capitals. The full list, with measurements, is in the [shape map](shape-map.md).

**Why:** Different versions of one letter look like mistakes.

## 13. Bold

<img src="language/bold.svg" alt="Bold" height="190">

The pen grows from 72 to 148, and the letters get wider with it. Ends turn flat with soft corners, dots stay round, and curled marks and the bars of ħ and đ take only part of the weight. In a solid sign, such as an arrow or a chess piece, the edge moves as if a pen of that breadth drew it.

**Why:** All holes and gaps stay open, so bold stays as readable as Regular.

## 14. Small text on a screen

<img src="language/small-text-on-a-screen.svg" alt="Small text on a screen" height="190">

Below 16px small letters get taller. Light and Regular get heavier, and bold gets lighter: ExtraBold's pen is 114 at 10px, against 148 in large text. A letter of a font with one width is a whole number of pixels wide at the common sizes, so Mono's is 625 wide. `tools/qa_small.py` tests every font, new ones too.

**Why:** Bold strokes would fill the gaps in e and s. Letters that start at a different part of a pixel each time look uneven, as if printed badly.

## 15. Balance

<img src="language/balance.svg" alt="Balance" height="190">

What stands on two sides of a line has the same air on both. In ½ ¼ ¾ and every other fraction, the average gap between each figure and the bar is the same, with the near parts counting most. On a playing card the space above, between and below the rank and the suit is about even.

**Why:** The eye compares the white, not the distance between two corners, so equal distances can still look lopsided.

## How the other fonts differ

| Font | What is different |
|---|---|
| Mono | Every character has one width, so wide letters are squeezed, and M W m w have shallower middles. i, j and l have extra feet and flags. The width, 625, is a whole number of pixels at 16 and 24px, and at 12 and 20px on a Retina screen. |
| Narrow | Four fifths as wide, with the same pen. |
| Easy Read | Sans with a tail on d, and more room between letters and words. |
| Joined | Follows school handwriting, with small letters of its own. Capitals and signs come from Sans. Being replaced by Neat and Quick: `docs/design-spec.md`, Arbux Joined. |
| Italic | Leans 12 degrees. The leg of Q leans with it. |
| Rare letters | A few follow another rule on purpose. `tools/qa_language.py` lists each one with its reason. |
