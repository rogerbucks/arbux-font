"""Draw the README's pictures from the real fonts and fill in its facts, so the page always shows the latest build.

Reads the web fonts in fonts/, writes docs/readme/<name>-light.svg and -dark.svg, and rewrites the part of
README.md between the facts markers. Letters are stored as outlines, because GitHub does not load fonts in a README.
tools/build_all.py runs this on every full build.

    python3 tools/make_readme.py            # redraw
    python3 tools/make_readme.py --check    # fail if the pictures or facts don't match the fonts in fonts/
"""
import io, os, sys
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from itertools import groupby
from webfonts import PARTS, parts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/docs/readme"
FILES = {"sans": "ArbuxSans", "italic": "ArbuxSans-Italic", "mono": "ArbuxMono", "monoitalic": "ArbuxMono-Italic"}
THEMES = {"light": dict(ink="#1f2328", mute="#59636e", acc="#c93a22", line="#d1d9e0"),
          "dark": dict(ink="#f0f6fc", mute="#9198a1", acc="#ff8068", line="#3d444d")}
W = 880                                   # about as wide as GitHub shows a README, so sizes are close to real pixels
WEIGHTS = [(200, "ExtraLight"), (300, "Light"), (400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"),
           (800, "ExtraBold")]
FONTS, FACES, COLOUR = {}, {}, {}


def path_of(key):
    return f"{ROOT}/fonts/variable/{FILES[key]}[opsz,wght].woff2"


def load():
    for key in FILES:
        for name, path in [("", path_of(key)), *parts(path_of(key))]:       # the web files of one font, everyday characters first
            f = FONTS[key, name] = TTFont(path)
            f.flavor = None
            b = io.BytesIO(); f.save(b)
            FACES[key, name] = hb.Face(b.getvalue())
    f = COLOUR["font"] = TTFont(f"{ROOT}/fonts/colour/ArbuxColour-Regular.woff2"); f.flavor = None
    b = io.BytesIO(); f.save(b); COLOUR["face"] = hb.Face(b.getvalue())


def file_with(font, char):
    """The web file that has a character, as a browser would pick it."""
    name = next((n for n in ("", *PARTS) if (font, n) in FONTS and ord(char) in FONTS[font, n].getBestCmap()), None)
    return name if name is not None else sys.exit(f"the {font} font lacks {char!r}")


class Picture:
    def __init__(self, height, colours):
        self.h, self.c, self.defs, self.body = height, colours, {}, []

    def outline(self, font, key):
        if key not in self.defs:
            d = []
            n = lambda *v: " ".join(f"{round(x, 1):g}" for x in v)
            fn = hb.DrawFuncs()
            fn.set_move_to_func(lambda x, y, _: d.append("M" + n(x, y)))
            fn.set_line_to_func(lambda x, y, _: d.append("L" + n(x, y)))
            fn.set_quadratic_to_func(lambda a, b, x, y, _: d.append("Q" + n(a, b, x, y)))
            fn.set_cubic_to_func(lambda a, b, e, f, x, y, _: d.append("C" + n(a, b, e, f, x, y)))
            fn.set_close_path_func(lambda _: d.append("Z"))
            font.draw_glyph(key[-1], fn)
            self.defs[key] = (f"g{len(self.defs)}", "".join(d))
        return self.defs[key]

    def text(self, x, y, size, s, font="sans", wght=400, opsz=None, colour="ink", anchor="start", **features):
        """One line of text with its baseline at y. The optical size follows the text size unless given. Returns its width."""
        opsz = min(72, max(5, size)) if opsz is None else opsz
        pen, uses = 0, []
        for name, run in groupby(s, lambda c: file_with(font, c)):
            f = hb.Font(FACES[font, name]); f.set_variations({"wght": wght, "opsz": opsz})
            buf = hb.Buffer(); buf.add_str("".join(run)); buf.guess_segment_properties()
            hb.shape(f, buf, features)
            for i, p in zip(buf.glyph_infos, buf.glyph_positions):
                gid, d = self.outline(f, (font, name, wght, opsz, i.codepoint))
                if d:
                    uses.append(f'<use href="#{gid}" x="{round(pen + p.x_offset, 1):g}" y="{round(p.y_offset, 1):g}"/>')
                pen += p.x_advance
        k = size / 1000
        width = pen * k
        x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
        self.body.append(f'<g fill="{self.c[colour]}" transform="translate({x:.1f} {y:.1f}) scale({k:.5f} {-k:.5f})">'
                         + "".join(uses) + "</g>")
        return width

    def rule(self, y):
        self.body.append(f'<path d="M0 {y}H{W}" stroke="{self.c["line"]}"/>')

    def svg(self):
        defs = "".join(f'<path id="{i}" d="{d}"/>' for i, d in self.defs.values() if d)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {self.h}" width="{W}" height="{self.h}">'
                f'<defs>{defs}</defs>{"".join(self.body)}</svg>\n')


def hero(c):
    p = Picture(270, c)
    p.text(-6, 150, 190, "Arbux", wght=600, colour="acc")
    p.text(W, 78, 56, "Aa", anchor="end")
    p.text(W, 146, 56, "Gg", "italic", anchor="end")
    p.text(0, 226, 36, "Clear letters, from tiny to huge.")
    return p


def clear(c):
    p = Picture(300, c)
    for i, (s, label) in enumerate([("Il1", "I, l and 1"), ("O0", "O and 0"), ("B8ß", "B, 8 and ß"), ("rnm", "r n and m")]):
        x = W * (i + 0.5) / 4
        p.text(x, 92, 88, s, anchor="middle")
        p.text(x, 132, 22, label, colour="mute", anchor="middle")
    p.rule(160)
    p.text(W * 0.25, 240, 80, "bdpq", anchor="middle")
    p.text(W * 0.25, 284, 22, "Standard", colour="mute", anchor="middle")
    footed(p, W * 0.75, 240, 80)
    p.text(W * 0.75, 284, 22, "Dyslexia-friendly option", colour="mute", anchor="middle")
    return p


def footed(p, middle, y, size):
    """b d p q with the foot of d, the only thing that ss01 changes, in the accent colour (Roger, 2026-12-30)."""
    plain = Picture(0, p.c).text(0, 0, size, "b"); stem = Picture(0, p.c).text(0, 0, size, "bd") - size * .13
    width = Picture(0, p.c).text(0, 0, size, "bdpq", ss01=True); x = middle - width / 2
    p.body.append(f'<clipPath id="foot"><path d="M{x + stem:.1f} {y - size * .2:.1f}h{size * .2:.1f}v{size * .3:.1f}h{-size * .2:.1f}z"/></clipPath>')
    p.text(x, y, size, "b"); p.text(x + plain, y, size, "d")
    p.body.append('<g clip-path="url(#foot)">'); p.text(x + plain, y, size, "d", colour="acc", ss01=True); p.body.append("</g>")
    p.text(x + width - Picture(0, p.c).text(0, 0, size, "pq"), y, size, "pq")


def weights(c):
    p = Picture(438, c)
    for i, (w, name) in enumerate(WEIGHTS):
        y = 46 + i * 60
        p.text(0, y, 44, "Reading made easy", wght=w)
        p.text(490, y, 44, "Reading", "italic", wght=w)
        p.text(W, y, 22, f"{name} {w}", colour="mute", anchor="end")
    return p


def sizes(c):
    p = Picture(330, c)
    for x, opsz, label in ((0, 5, "Drawn for 5px"), (W / 3, 16, "Drawn for 16px"), (W * 2 / 3, 72, "Drawn for 72px")):
        p.text(x, 92, 84, "Page", opsz=opsz, colour="acc" if opsz == 5 else "ink")
        p.text(x, 136, 22, label, colour="mute")
    p.rule(162)
    y = 162
    for s in (12, 16, 24, 40):
        y += s * 1.1 + 13
        p.text(0, y, s, "Small text opens up, large text tightens.")
        p.text(W, y, 18, f"{s}px", colour="mute", anchor="end")
    return p


def languages(c):
    p = Picture(262, c)
    for i, (s, label) in enumerate([("Crème brûlée, Straße, Łódź", "Latin"), ("Tiếng Việt rất đẹp", "Vietnamese"),
                                    ("Καλημέρα κόσμε", "Greek"), ("Съешь ещё булок", "Cyrillic"),
                                    ("← ↑ → ↓ ✓ ✗ ★ ☆ ① ② ③ ⚠ ♥ ⌂", "Symbols")]):
        y = 38 + i * 50
        p.text(0, y, 38, s)
        p.text(W, y, 22, label, colour="mute", anchor="end")
    return p


def mono(c):
    p = Picture(196, c)
    for i, (s, col, f) in enumerate([("# O and 0, I and l and 1", "mute", "monoitalic"), ("def zoom(level=1.0):", "ink", "mono"),
                                     ("    if level >= 0.10:", "ink", "mono"), ("        return level * 100", "acc", "mono")]):
        p.text(0, 36 + i * 46, 32, s, f, colour=col)
    return p


EMOJI = """😀 😂 🥰 😎 🤔 😴 🥳 🤖 👋 👍 🤝🏽 👩🏽‍💻 🧑🏿‍🚀 👨🏻‍🍳
🐶 🦊 🐼 🦋 🐙 🌻 🌵 🍎 🍕 🍔 🍩 ☕ 🚗 ✈️
🏠 🌈 ⚡ 🎉 🎁 ⚽ 🎸 📷 💡 📚 ❤️ ✅ ⚠️ 🏳️‍🌈
🇦🇺 🇧🇷 🇨🇦 🇫🇷 🇬🇷 🇮🇳 🇯🇵 🇰🇪 🇰🇷 🇳🇿 🇺🇦 🇺🇸 🇻🇳 🇿🇦"""


def colour(c):
    """Emoji from Arbux Colour: each is a stack of flat outlines."""
    p = Picture(268, c); f = COLOUR["font"]; hbf = hb.Font(COLOUR["face"]); order = f.getGlyphOrder(); layers = f["COLR"].ColorLayers
    palette = [f"#{x.red:02x}{x.green:02x}{x.blue:02x}" for x in f["CPAL"].palettes[0]]
    for j, row in enumerate(EMOJI.split("\n")):
        for i, emoji in enumerate(row.split()):
            buf = hb.Buffer(); buf.add_str(emoji); buf.guess_segment_properties(); hb.shape(hbf, buf)
            if len(buf.glyph_infos) != 1:
                sys.exit(f"Arbux Colour does not draw {emoji} as one picture")
            uses = []
            for x in layers[order[buf.glyph_infos[0].codepoint]]:
                gid, _ = p.outline(hbf, ("colour", f.getGlyphID(x.name)))
                uses.append(f'<use href="#{gid}" fill="{c["ink"] if x.colorID == 0xFFFF else palette[x.colorID]}"/>')
            p.body.append(f'<g transform="translate({i * 63.2:.1f} {54 + j * 66}) scale(.076 -.076)">{"".join(uses)}</g>')
    return p


PICTURES = [hero, clear, weights, sizes, languages, mono, colour]


def characters():
    """Characters in Arbux Sans: all its web files together, without those it holds only to reveal them."""
    import glyphs  # noqa: F401  (loads the drawing modules in the right order)
    from features import SELECTORS_AND_TAGS
    return len(set().union(*(FONTS["sans", n].getBestCmap() for n in ("", *PARTS))) - set(SELECTORS_AND_TAGS))


def facts():
    sizes = " · ".join(f"{n} {round(os.path.getsize(path_of(k)) / 1024)} KB" for k, n in
                       [("sans", "Sans"), ("italic", "Sans Italic"), ("mono", "Mono"), ("monoitalic", "Mono Italic")])
    return (f"| Version | Characters you can see | Weights | Web font sizes |\n|---|---|---|---|\n"
            f"| {FONTS['sans', '']['head'].fontRevision:.3f} | {characters():,} | 200 to 800, plus italics | {sizes} |\n")


def outputs():
    """path -> contents of everything this script writes."""
    load()
    out = {f"{OUT}/{f.__name__}-{t}.svg": f(c).svg() for f in PICTURES for t, c in THEMES.items()}
    readme = open(f"{ROOT}/README.md", encoding="utf-8").read()
    a, b = "<!-- facts:start (written by tools/make_readme.py) -->\n", "<!-- facts:end -->"
    if a not in readme or b not in readme:
        sys.exit("README.md has lost its facts markers")
    out[f"{ROOT}/README.md"] = readme.split(a)[0] + a + facts() + b + readme.split(b, 1)[1]
    return out


def main(argv=()):
    out = outputs()
    if "--check" in argv:
        stale = [os.path.relpath(p, ROOT) for p, s in out.items()
                 if not os.path.exists(p) or open(p, encoding="utf-8").read() != s]
        if stale:
            sys.exit("out of date, run python3 tools/make_readme.py: " + ", ".join(stale))
        print("README pictures and facts match the fonts")
        return
    os.makedirs(OUT, exist_ok=True)
    for p, s in out.items():
        open(p, "w", encoding="utf-8").write(s)
    print(f"readme: {len(out) - 1} pictures, {sum(len(s) for p, s in out.items() if p.endswith('.svg')) // 1024} KB")


if __name__ == "__main__":
    main(sys.argv[1:])
