# Arbux in Obsidian

Two ways. Both carry the full variable fonts (every weight, italics, automatic optical size).

**Snippet (keeps your current theme).**
1. Copy `snippets/arbux-fonts.css` into your vault's `.obsidian/snippets/` folder.
2. In Settings → Appearance → CSS snippets, switch on `arbux-fonts`.

**Theme.**
1. Copy the `theme/Arbux` folder into your vault's `.obsidian/themes/` folder.
2. In Settings → Appearance → Themes, pick Arbux.

The theme is Obsidian's default look with Arbux type. The ThoughtKnot plug-in embeds a smaller copy of its own for
the graph, so it works without either of these.

Rebuild with `python3 tools/build_obsidian.py` after the fonts change.
