Every visible character of Unicode 18 is drawn, counting 195 preview fonts for scripts beyond Latin, Greek and Cyrillic.
They are **previews**: computers have checked them, but people who read them have not.

| Download | What is in it |
|---|---|
| Living scripts | Arabic, Hebrew, Hindi, Thai, Korean, Ethiopic and many more |
| Chinese and Japanese | Kana, Bopomofo, and Chinese in 14 sets. Most readers need only sets 1 and 2 |
| Ancient and historic | Hieroglyphs, cuneiform, runes and other scripts of the past |

Get them from [Releases](https://github.com/rogerbucks/arbux-font/releases/latest). Each download lists its known weak spots.

## From drawing to finished

```mermaid
%%{init: {"flowchart": {"htmlLabels": false}}}%%
flowchart LR
  A["1 Complete?<br>against Unicode's list"] --> B["2 Readable?<br>by text recognition"] --> C["3 Right shape?<br>against published fonts"] --> D["4 Real text?<br>joining and marks"] --> E["5 Native readers<br>approve it"] --> F["Joins the<br>main fonts"]
```

All 195 are now waiting at step 5, and any step a script hasn't fully passed is listed with its weak spots. For ancient scripts, specialists take the
place of native readers.

## What to know before using one

- Chinese has one shape for each character, so readers in one country may meet a neighbouring country's form.
- Chinese and Korean have no vertical layout yet.
- Lines that mix scripts can have uneven heights.
- Egyptian signs stack into groups, but SignWriting can't place signs freely on a page: that is beyond what a font can do.

## More

- Results and weak spots, script by script: [docs/overseas-scripts.md](https://github.com/rogerbucks/arbux-font/blob/main/docs/overseas-scripts.md) and [docs/overseas](https://github.com/rogerbucks/arbux-font/tree/main/docs/overseas)
- What is still open: [issues about other writing systems](https://github.com/rogerbucks/arbux-font/issues?q=is%3Aissue+is%3Aopen+label%3A%22overseas+scripts%22)
