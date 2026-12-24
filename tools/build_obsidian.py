"""Obsidian: a CSS snippet (works with any theme) and a minimal "Arbux" theme, both carrying the full
variable fonts as data URLs (Obsidian cannot load font files next to a snippet).
Writes obsidian/snippets/arbux-fonts.css and obsidian/theme/Arbux/{theme.css,manifest.json}."""
import base64, json, os, tempfile
from fontTools.ttLib import TTFont
import webfonts

HERE = os.path.dirname(os.path.abspath(__file__))
VAR = os.path.join(HERE, "..", "build", "var")
OUT = os.path.join(HERE, "..", "obsidian")
FACES = [("Arbux Sans", "normal", "ArbuxSans[opsz,wght]"), ("Arbux Sans", "italic", "ArbuxSans-Italic[opsz,wght]"),
         ("Arbux Mono", "normal", "ArbuxMono[opsz,wght]"), ("Arbux Mono", "italic", "ArbuxMono-Italic[opsz,wght]")]
VERSION = "0.1.0"

SETTINGS = """
/* Arbux fonts for Obsidian. Notes, interface and code use Arbux; the browser picks the optical size from
   the text size, so small UI text gets the airy small-size design and large headings the tighter one. */
body {
  --font-text-theme: 'Arbux Sans';
  --font-interface-theme: 'Arbux Sans';
  --font-monospace-theme: 'Arbux Mono';
  font-optical-sizing: auto;
}
"""


def faces():
    out = []
    for fam, style, f in FACES:
        ttf = os.path.join(VAR, f + ".ttf")
        with tempfile.TemporaryDirectory() as tmp:
            webfonts.write(ttf, f"{tmp}/one.woff2", webfonts.first(TTFont(ttf)))      # the first character set in one file
            data = base64.b64encode(open(f"{tmp}/one.woff2", "rb").read()).decode()
        out.append(f"@font-face {{\n  font-family: '{fam}';\n  font-style: {style};\n  font-weight: 200 800;\n"
                   f"  font-display: swap;\n  src: url(data:font/woff2;base64,{data}) format('woff2');\n}}")
    return "\n".join(out)


def main():
    head = "/* Arbux Sans and Arbux Mono. SIL Open Font License 1.1. https://github.com/rogerbucks/arbux-font */\n"
    css = head + faces() + "\n" + SETTINGS
    os.makedirs(f"{OUT}/snippets", exist_ok=True)
    open(f"{OUT}/snippets/arbux-fonts.css", "w").write(css)
    os.makedirs(f"{OUT}/theme/Arbux", exist_ok=True)
    open(f"{OUT}/theme/Arbux/theme.css", "w").write(css)
    json.dump({"name": "Arbux", "version": VERSION, "minAppVersion": "1.0.0", "author": "Roger Bucks",
               "authorUrl": "https://github.com/rogerbucks"}, open(f"{OUT}/theme/Arbux/manifest.json", "w"), indent=2)
    print("obsidian snippet:", len(css) // 1024, "KB")


if __name__ == "__main__":
    main()
