"""The design language of Arbux, with pictures drawn from the font's own drawings.

    python3 tools/make_language.py            # docs/design-language.md and docs/language/*.svg
    python3 tools/make_language.py --page     # also build/language/index.html, the same as one page

RULES is the text of both. tools/qa_language.py checks what can be measured; change a rule, its drawing and its check together."""
import html, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
import glyphs, accents, build_var as bv, varstroke as vs, qa_language as ql
from skeleton import Dot

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = bv.WGHT[400]; p = ql.at(W); B = ql.at(bv.WGHT[800])
_k = bv.weight_params(bv.WGHT[800]); _k["xh"] += bv.OPSZ[10]["xh"] - bv.AIRYK["xh"]
SMALL = ql.P(**dict(bv.AIRYK, **dict(bv.OPSZ[10], **_k), W=bv.WGHT[800] + bv.small_add(800, 10), regular=W))      # ExtraBold as drawn at 10px
r = lambda v: str(round(v)).replace("-", "−")
bowl_w, bowl_h = ql.bowl("o", p); n_w = ql.size("n", p)[0]
bar = lambda c: r(ql.level(c, p, 0.45, 0.6)); dot_i, dot_p = ql.dots("i", p)[0], ql.dots(".", p)[0]


def outline(c, P):
    out = []

    class Pen:
        def moveTo(s, a): out.append(f"M{a[0]:.0f} {-a[1]:.0f}")
        def lineTo(s, a): out.append(f"L{a[0]:.0f} {-a[1]:.0f}")
        def qCurveTo(s, a, b): out.append(f"Q{a[0]:.0f} {-a[1]:.0f} {b[0]:.0f} {-b[1]:.0f}")
        def closePath(s): out.append("Z")
    vs.draw(vs.slim_contours(ql.draw(c, P), P.W, regular=bv.corner(P.W), slant=0), Pen(), nd=2); return "".join(out)


def middle(s, t0=0.0, t1=1.0):
    """The middle line of a stroke, or of a share of its length, as an SVG path."""
    if isinstance(s, Dot): return f"M{s.x:.0f} {-s.y:.0f}h.1"
    me = skia.PathMeasure(s.p, False); L = me.getLength(); q = [me.getPosTan(L * (t0 + (t1 - t0) * i / 60))[0] for i in range(61)]
    return "M" + "L".join(f"{a.x():.0f} {-a.y():.0f}" for a in q)


def picture(letters, lines=(), notes=(), P=p, gap=150):
    """letters: (character, parts to colour, label below). A part is a stroke's number, or (number, from, to) as shares of its length.
    lines: (height, label). notes: (letter number, function(P) -> svg)."""
    x = 0; body = []; top, low = 800, -300
    for i, (c, parts, label) in enumerate(letters):
        st = ql.draw(c, P); b = accents._bounds(st); x -= b[0]; g = [f'<path class="i" d="{outline(c, P)}"/>']
        for part in parts:
            k, t0, t1 = part if isinstance(part, tuple) else (part, 0, 1); s = st[k]
            g.append(f'<path class="h" stroke-width="{s.r * 2 if isinstance(s, Dot) else P.W:.0f}" d="{middle(s, t0, t1)}"/>')
        g += [f(P) for j, f in notes if j == i]
        if label: g.append(f'<text x="{(b[0] + b[2]) / 2:.0f}" y="{-low + 20}" text-anchor="middle">{html.escape(label)}</text>')
        body.append(f'<g transform="translate({x:.0f} 0)">{"".join(g)}</g>'); x += b[2] + P.W + gap
    x -= gap; left = -260 if lines else -60; out = []
    for y, label in lines: out.append(f'<path class="l" d="M-60 {-y:.0f}H{x + 40:.0f}"/>' + (f'<text x="-75" y="{-y + 20:.0f}" text-anchor="end">{html.escape(label)}</text>' if label else ""))
    labelled = any(l for _, _, l in letters); right = x + 60
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{left} {-top} {right - left:.0f} {top - low + (50 if labelled else 0)}" role="img" aria-label="{html.escape(" ".join(c for c, _, _ in letters))}">'
            + "".join(out[:0]) + "".join(body) + "".join(out) + "</svg>")


def ray(cx, cy, length, *angles):
    return lambda P: "".join(f'<path class="m" d="M{cx(P):.0f} {-cy(P):.0f}l{length * math.cos(math.radians(a)):.0f} {-length * math.sin(math.radians(a)):.0f}"/>' for a in angles)


half = lambda P: P.W / 2
C = lambda *cs: [(c, (), "") for c in cs]
ALL = lambda c, k, label="": (c, (k,), label)
xl = [(0, "0"), (p.xh, r(p.xh)), (700, "700")]
LINE = {c: max(range(len(st)), key=lambda i: st[i].p.getBounds().height()) for c in "¼½¾" for st in [ql.draw(c, p)]}      # which stroke is the bar
RULES = [
    ("One pen", f"Every letter is drawn with one round pen, {W} thick in Regular. Level, upright and slanting strokes are equally thick, and ends are round. Headlines are the exception: from 48px up level strokes are thinner, by 14% in Regular.",
     "Even strokes hold up at tiny sizes, where thin parts vanish first.", picture([("n", (0, 1), ""), ("e", (0,), ""), ("k", (0, 1, 2), ""), ("S", (0,), ""), ("A", (0, 1), "")])),
    ("Lines", f"Flat and pointed ends stand exactly on the line: 0, {r(p.xh)} for small letters, 700 for capitals, 750 for tall letters, −210 for tails. Curves end on it too. Only in headlines, from 48px up, do curves go 9 past it.",
     "Many fonts let curves dip past the line, so that they look as large as flat letters. On screen that shows as a step between t and h, so Arbux does not.", picture(C("H", "x", "o", "d", "g", "O"), [(0, "0"), (p.xh, r(p.xh)), (700, "700"), (750, "750"), (-210, "−210")])),
    ("One bowl", f"b d g o p q share one round bowl, {r(bowl_w + W)} wide. The bowl of a is 2% narrower, which keeps it further from o. c and e are narrower too, because they are open on one side.",
     "Equal bowls give text an even rhythm. The stems and tails tell the letters apart.", picture([ALL("a", 1), ALL("b", 1), ALL("d", 1), ALL("g", 1), ("o", (0,), ""), ALL("p", 1), ALL("q", 1)])),
    ("One arch", f"n h m share one arch, and u is that arch turned round. n, h and u are equally wide ({r(n_w + W)}); m has two arches of 80%. r is the start of the arch.",
     "The arch leaves its stem in one smooth line, without a notch that fills in when small.", picture([ALL("n", 1), ALL("h", 1), ("m", (1, 2), ""), ALL("u", 1), ALL("r", 1)])),
    ("Open ends", "Round letters that are open, C G c and those like them, stop 46 degrees above and below the middle.",
     "Wide openings keep c from reading as o, and e from reading as a filled ring.",
     picture(C("c", "C", "G", "Э", "s"), notes=[(0, ray(lambda P: P.nw * .5, lambda P: P.xh / 2, 330, 46, -46)), (1, ray(lambda P: P.capw * .6, lambda P: 350, 400, 46, -46)), (2, ray(lambda P: P.capw * .62, lambda P: 350, 400, 46))])),
    ("Bars", f"Bars sit just above the middle in straight capitals (E H at {bar('E')}) and exactly in the middle of round ones (Θ Э Ю at 350). F, P and R go lower, A lowest, because they are open or wide below.",
     "The eye sees the middle a little too low, so a bar at half height looks as if it sags.",
     picture([("E", (1,), bar("E")), ("H", (2,), bar("H")), ("Θ", (1,), "350"), ("F", (1,), "350"), ("P", ((1, .55, 1),), r(ql.level("P", p, .3, .5))), ("R", ((1, .55, 1),), r(ql.level("R", p, .3, .5))), ("A", (1,), r(ql.level("A", p, .2, .4)))])),
    ("Hooks, tails and feet", "f, j, g and ʃ end in a round hook. t and l end in one small foot, and a in a smaller one. q flicks up at 45 degrees from a sharp point, just long enough to leave a little air beside its stem. The bars of f and t are level, and so are those of ħ đ ƀ ђ ћ.",
     "Hooks and feet make l, t, i and a hard to mistake for each other, and q for p.",
     picture([("f", ((0, .72, 1),), ""), ("j", ((0, .70, 1),), ""), ("g", ((0, .62, 1),), ""), ("ʃ", ((0, 0, .2), (0, .8, 1)), ""), ("t", ((0, .78, 1),), ""), ("l", ((0, .80, 1),), ""), ("q", ((0, .70, 1),), ""), ("a", ((0, .76, 1),), "")])),
    ("Dots", f"Two sizes: {r(2 * dot_i)} across on i and j, {r(2 * dot_p)} in punctuation. Both are wider than the pen.",
     "Dots are the first thing to disappear on a small screen.", picture([("i", (1,), ""), ("j", (1,), ""), (".", (0,), ""), (":", (0, 1), ""), ("!", (1,), ""), ("?", (1,), ""), (";", (0, 2), "")], gap=190)),
    ("Even spacing", "The white between two letters is the same all along a word. No pair of small letters has less than nine tenths of the room between n and o. Any two figures get the same room, and each figure keeps its own width. A slanted letter stands exactly where its upright letter stands.",
     "Uneven gaps make a word fall apart: in freedoms, a loose o reads as a break.", picture(C("f", "r", "e", "e", "d", "o", "m", "s"), gap=125)),
    ("Slants", "Slanting strokes are straight and come to a point on the line. Pairs lean alike: A V v y by about 20 degrees, X x by about 35, Z z by about 32.",
     "Similar angles make slanting letters look like one family beside the upright ones.", picture([("A", (0,), "21°"), ("V", (0,), "20°"), ("v", (0,), "21°"), ("y", (0, 1), "20 to 22°"), ("X", (0, 1), "34°"), ("x", (0, 1), "36°"), ("Z", ((0, .33, .67),), "31°")])),
    ("Widths", f"Capitals come in three widths: narrow (E F L), middle (H N U T, all {r(ql.size('H', p)[0] + W)}) and wide (O C G D). M and W are widest. Figures are as high as capitals.",
     "Classic proportions: words get a shape of their own, which helps you to recognise them.", picture([("E", (), "narrow"), ("L", (), "narrow"), ("H", (), "middle"), ("N", (), "middle"), ("U", (), "middle"), ("O", (), "wide"), ("D", (), "wide")])),
    ("The same shape is the same drawing", "å holds the plain a. Cyrillic а is the Latin a. И is N and Я is R in the mirror, and ɔ is c. Accents have one drawing for small letters and one for capitals. The full list, with measurements, is in the [shape map](shape-map.md).",
     "Different versions of one letter look like mistakes.", picture([("a", (0, 1), ""), ("å", (0, 1), ""), ("а", (0, 1), "Cyrillic"), ("N", (0,), ""), ("И", (0,), "Cyrillic"), ("c", (0,), ""), ("ɔ", (0,), "")])),
    ("Bold", f"The pen grows from {W} to {bv.WGHT[800]}, and the letters get wider with it. Ends turn flat with soft corners, dots stay round, and curled marks and the bars of ħ and đ take only part of the weight. In a solid sign, such as an arrow or a chess piece, the edge moves as if a pen of that breadth drew it.",
     "All holes and gaps stay open, so bold stays as readable as Regular.", picture(C("a", "e", "s", "g", "ħ", "R", "8"), P=B)),
    ("Small text on a screen", f"Below 16px small letters get taller. Light and Regular get heavier, and bold gets lighter: ExtraBold's pen is {bv.WGHT[800] + bv.small_add(800, 10)} at 10px, against {bv.WGHT[800]} in large text. A letter of a font with one width is a whole number of pixels wide at the common sizes, so Mono's is 625 wide. `tools/qa_small.py` tests every font, new ones too.",
     "Bold strokes would fill the gaps in e and s. Letters that start at a different part of a pixel each time look uneven, as if printed badly.", picture(C("e", "a", "s", "B", "8", "g"), P=SMALL)),
    ("Balance", "What stands on two sides of a line has the same air on both. In ½ ¼ ¾ and every other fraction, the average gap between each figure and the bar is the same, with the near parts counting most. On a playing card the space above, between and below the rank and the suit is about even.",
     "The eye compares the white, not the distance between two corners, so equal distances can still look lopsided.", picture([("¼", (LINE["¼"],), "even"), ("½", (LINE["½"],), "even"), ("¾", (LINE["¾"],), "even")], gap=150)),
]
DIFFER = [
    ("Mono", "Every character has one width, so wide letters are squeezed, and M W m w have shallower middles. i, j and l have extra feet and flags. The width, 625, is a whole number of pixels at 16 and 24px, and at 12 and 20px on a Retina screen."),
    ("Narrow", "Four fifths as wide, with the same pen."),
    ("Easy Read", "Sans with a tail on d, and more room between letters and words."),
    ("Joined", "Follows school handwriting, with small letters of its own. Capitals and signs come from Sans. Being replaced by Neat and Quick: `docs/design-spec.md`, Arbux Joined."),
    ("Italic", "Leans 12 degrees. The leg of Q leans with it."),
    ("Rare letters", "A few follow another rule on purpose. `tools/qa_language.py` lists each one with its reason."),
]
INTRO = "What makes a letter look like Arbux: fifteen rules that every drawing follows. Numbers are in thousandths of the text size, for Sans Regular."
STYLE = "<style>.i{fill:#12162b}.h{fill:none;stroke:#e8590c;stroke-linecap:round;stroke-linejoin:round}.l{stroke:#1746d1;stroke-width:4;fill:none}.m{stroke:#1746d1;stroke-width:8;fill:none}text{font:64px system-ui,sans-serif;fill:#1746d1}@media(prefers-color-scheme:dark){.i{fill:#eef0fb}.h{stroke:#ff8a3d}.l,.m{stroke:#a9bdff}text{fill:#a9bdff}}</style>"


def files():
    """path -> text of the document and its pictures."""
    md = ["# Design language", "", INTRO, "", "Written by `python3 tools/make_language.py`: change the rules there. `python3 tools/qa_language.py` measures every Latin, Greek and Cyrillic letter against them, and",
          "stops a build when one breaks a rule without a stated reason. Who decided what is in [design-spec.md](design-spec.md).", ""]; out = {}
    for i, (title, rule, why, pic) in enumerate(RULES, 1):
        name = title.lower().replace(",", "").replace(" ", "-"); out[f"docs/language/{name}.svg"] = pic.replace(">", ">" + STYLE, 1) + "\n"
        md += [f"## {i}. {title}", "", f'<img src="language/{name}.svg" alt="{title}" height="190">', "", rule, "", f"**Why:** {why}", ""]
    md += ["## How the other fonts differ", "", "| Font | What is different |", "|---|---|"] + [f"| {a} | {b} |" for a, b in DIFFER]
    out["docs/design-language.md"] = "\n".join(md) + "\n"; return out


def main(argv):
    os.makedirs(f"{ROOT}/docs/language", exist_ok=True)
    for path, text in files().items(): open(f"{ROOT}/{path}", "w", encoding="utf-8").write(text)
    print("wrote docs/design-language.md")
    if "--page" in argv:
        os.makedirs(f"{ROOT}/build/language", exist_ok=True); page = open(f"{ROOT}/tools/language_page.html", encoding="utf-8").read()
        text = lambda s: html.escape(s).replace("[shape map](shape-map.md)", "shape map").replace("`", "")
        rules = "".join(f'<section><div class="pic">{pic}</div><h2>{html.escape(t)}</h2><p>{text(a)}</p><p class="why">{text(w)}</p></section>' for t, a, w, pic in RULES)
        import base64
        page = page.replace("@@FONT@@", base64.b64encode(open(f"{bv.OUT}/ArbuxSans[opsz,wght].woff2", "rb").read()).decode()).replace("<!--RULES-->", rules).replace("<!--DIFFER-->", "".join(f"<div><dt>{a}</dt><dd>{text(b)}</dd></div>" for a, b in DIFFER)).replace("<!--INTRO-->", html.escape(INTRO))
        page = page.replace("<!--HERO-->", picture([ALL("a", 1), ALL("b", 1), ALL("d", 1), ALL("g", 1), ALL("n", 1), ALL("h", 1), ALL("u", 1)], [(0, ""), (p.xh, ""), (750, ""), (-210, "")]))
        open(f"{ROOT}/build/language/index.html", "w", encoding="utf-8").write(page); print("wrote build/language/index.html")


if __name__ == "__main__":
    main(sys.argv[1:])
