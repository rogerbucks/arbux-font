# Getting Arbux into ThoughtKnot

Status: replaced on 22 December 2026. The plug-in will not bundle fonts: Arbux is its own Obsidian theme instead (see
`obsidian/README.md`), and the ThoughtKnot font subsets were removed. The plan below is kept for its findings.
The size problem is solved: the everyday web file of Arbux Sans is about 155 KB.

## What I found in ThoughtKnot

| Finding | Where | Why it matters |
|---|---|---|
| The Obsidian plug-in is the product, and the own app is frozen | Q-46 in `requirements/editor-requirements.md` | The fonts go into the Obsidian plug-in, not `packages/app` |
| An Obsidian plug-in ships only `main.js`, `manifest.json` and `styles.css` | Obsidian's plug-in rules | The fonts must be embedded (base64) or installed by the user |
| Graph labels are laid out by Graphviz with **Helvetica** sizes | `python/graph_spec/src/graph_svg.style.json` (`"font": "Helvetica"`) | Arbux is wider, so labels would spill out of their boxes unless the layout measures with Arbux |
| The fonts are read through `--font-interface` and `--font-monospace` | `styles.css`, `theme-tokens.ts` | The rest of the UI switches in a single line |
| Zoom resizes the SVG (`graph-view.ts` `apply(v)`) | `packages/core/src/display/graph-view/graph-view.ts` | This is the single place to call `applyArbuxZoom(svg, 16.7, v.scale)` |
| The canvas painter hard-codes `sans-serif` | `mark-painter.ts` | Needs the family name passed in |

## Size problem to fix first (solved)

Each variable WOFF2 is about 650 KB. That is because every stroke segment is its own capsule, so `o` has 530
points. A subset to ThoughtKnot's characters is still 380 KB. A static Regular is 80 KB.

Fix in this repo: merge each glyph's capsules into one outline per master, keeping the same point structure. The
target is about 120 KB per variable font. Until then, ThoughtKnot could ship static Regular and Bold at three
optical sizes (Micro, Caption and Text).

## Steps, as planned then (not followed)

1. **arbux-font:** slim the outlines, then make a `thoughtknot` subset build from `docs/thoughtknot-characters.md`.
2. **ThoughtKnot:**
   - Add a requirement, for example `arbux_type` in §44.
   - Add a plug-in setting, "Arbux fonts", which is on by default for the reading-support preset.
   - Embed the subset fonts with `@font-face` and set `--gn-font-ui` and `--gn-font-mono`.
   - Pass Arbux sizes to the layout.
   - Wire `web/arbux-zoom.js` into `graph-view.ts` `apply()`.
   - Write tests first, as the repo requires, and sign off as Roger.
3. **Check:** use the device check list on desktop and iPhone in real Obsidian, and the zoom from fit to 4x.

## Ready now in this repo

- `web/arbux-zoom.js`: sets the optical size from font size times zoom, flags tiny text, and adds no dependencies.
- `web/arbux.css`: the `@font-face` rules for all families, plus thicker node frames for tiny text.
