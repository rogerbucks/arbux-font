| ✏️ Draw | ➜ | 🔧 Build | ➜ | 🤖 Check | ➜ | 👀 Review | ➜ | 📦 Release |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Strokes, in code | | Every weight and size | | By computer | | By eye. A fault goes back to Draw | | For everyone |

| Step | What happens | Who |
|---|---|---|
| Draw | Letters are written as strokes in `tools/` | Claude |
| Build | One command makes every weight, size and file | Automatic |
| Check | GitHub tests every change | Automatic |
| Review | Samples are compared by eye, before a new look is built in full | Roger |
| Release | A draft is built and tested on Mac and Windows, then published | Roger presses Publish |

## What blocks a change

- A font standard fails (Font Bakery).
- Two letters look too alike, or parts of a letter close up in bold.
- A letter breaks a rule of the design language, leaves its line, or stands unevenly beside its neighbours.
- A file grows past its size limit, or a character goes missing.
- Something is hidden, swapped or altered, or the fonts don't match their drawings.

Known problems are written down with a reason, and block again if they get worse. The full list of checks: [docs/checks.md](https://github.com/rogerbucks/arbux-font/blob/main/docs/checks.md).

**What a computer can't judge:** whether people find Arbux easier to read. That is why [[Reader tests]] matter most for 1.0.

## Where things are written down

| What | Where | Changed by |
|---|---|---|
| Design rules and who decided them | [Design spec](https://github.com/rogerbucks/arbux-font/blob/main/docs/design-spec.md) | The same pull request as the font |
| The rules behind the letters, with pictures | [Design language](https://github.com/rogerbucks/arbux-font/blob/main/docs/design-language.md) | The same pull request as the font |
| Outstanding work | [Issues](https://github.com/rogerbucks/arbux-font/issues) | Opened when found, closed by the pull request that fixes it |
| What changed in each version | [Changelog](https://github.com/rogerbucks/arbux-font/blob/main/CHANGELOG.md) | Every pull request that users would notice |
| How to release | [docs/releases.md](https://github.com/rogerbucks/arbux-font/blob/main/docs/releases.md) | |
| This wiki | [the `wiki` folder](https://github.com/rogerbucks/arbux-font/tree/main/wiki) | A pull request. GitHub then updates the wiki by itself |

**Don't edit the wiki on GitHub:** the next update from the folder would replace your change.
