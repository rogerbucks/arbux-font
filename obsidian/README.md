# Arbux in Obsidian

Arbux is its own Obsidian theme, separate from the ThoughtKnot plug-in (the plug-in bundles no fonts).
Both options below carry Arbux Sans and Arbux Mono as variable fonts: every weight, italics, and automatic optical size.
They hold Latin, modern Greek and Cyrillic, and the common symbols; rarer characters come from the device.
Each file is about 1.5 MB, well inside Obsidian Sync's 5 MB per-file limit (Standard plan).

**Theme (Obsidian's default look with Arbux type)**
1. Copy the `theme/Arbux` folder into your vault's `.obsidian/themes/` folder.
2. In Settings → Appearance → Themes, pick Arbux.

**Snippet (keeps your current theme, swaps only the fonts)**
1. Copy `snippets/arbux-fonts.css` into your vault's `.obsidian/snippets/` folder.
2. In Settings → Appearance → CSS snippets, switch on `arbux-fonts`.

**Mac.** `.obsidian` is hidden in Finder: open the vault folder and press Cmd + Shift + . to show it.

**iPhone / iPad.** Copy the files on the Mac, then let the vault sync:
- Obsidian Sync: in Settings → Sync → Vault configuration sync, on both devices, switch on
  "Themes and snippets" and "Appearance". The phone then picks up the theme or snippet and your choice.
- iCloud vault: the files arrive with the vault; pick the theme or snippet in Settings → Appearance on the phone.

Not submitted to Obsidian's community theme directory. Rebuild with `python3 tools/build_obsidian.py`
(build_all.py does it) after the fonts change.
