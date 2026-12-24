"""Arbux Colour: flags.

A flag is a list of areas on a 600 x 400 field, x from -300 to 300 and y from -200 to 200, cut to the outline. Coats of arms, seals and
writing are simplified: at emoji size only their shape and colours can be seen. In one colour a country's flag shows its two letters.
"""
from colour_kit import (ADVANCE, EMOJI, MID, above, at, below, body, box, change, curve, disc, e, fan, flat_list, join, left, line,  # noqa: F401
                        mirrored, moved, on, poly, rect, right, ring, shape, star, text, turned)
from colour_symbols import word

RIM_ = 34
ink = lambda *a: on(join(a), "ink")
white = lambda *a: on(join(a), "white")
dots = lambda r, *ps: join(disc(x, y, r) for x, y in ps)


# ---------------------------------------------------------------- building blocks
def H(cs, at_=None):
    """Bands from top to bottom, all alike or with the given shares."""
    cs = cs.split(); w = at_ or [1] * len(cs); t = sum(w); y = 200; out = []
    for c, k in zip(cs, w):
        out.append(on(rect(-300, y - 400 * k / t, 300, y), c)); y -= 400 * k / t
    return out


def V(cs, at_=None):
    """Bands from left to right."""
    cs = cs.split(); w = at_ or [1] * len(cs); t = sum(w); x = -300; out = []
    for c, k in zip(cs, w):
        out.append(on(rect(x, -200, x + 600 * k / t, 200), c)); x += 600 * k / t
    return out


F = lambda c: on(rect(-300, -200, 300, 200), c)                                    # the whole field
T = lambda c, x=-40, h=200, x0=-300: on(poly([(x0, h), (x, 0), (x0, -h)]), c)       # triangle at the pole
R = lambda c, *a: on(rect(*a), c)
D = lambda c, x, y, r: on(disc(x, y, r), c)
P = lambda c, *pts: on(poly(pts), c)
L = lambda c, w, *pts: on(line(*pts, w=w), c)
S5 = lambda c, x, y, r, a=90: on(star(5, r, 0.42, a, x, y), c)
S = lambda c, n, x, y, r, q=0.5, a=90: on(star(n, r, q, a, x, y), c)
N = lambda c, w, x=-90: on(rect(x - w / 2, -200, x + w / 2, 200) + rect(-300, -w / 2, 300, w / 2), c)      # cross
X = lambda c, w: on(line((-330, 220), (330, -220), w=w) + line((-330, -220), (330, 220), w=w), c)
moon = lambda c, x, y, r, dx=0.3, k=0.8, dy=0: on(disc(x, y, r) - disc(x + dx * r, y + dy * r, r * k), c)
sun = lambda c, x, y, r, n=12, core=0.55: [on(star(n, r, 0.6, 90, x, y), c)]
cut = lambda parts, a: change(parts, lambda b: b & a)
bird = lambda c, x, y, k=1.0: on(join(curve((0, 60), (-40, 90, -130, 110, -170, 60), (-140, 0, -90, -20, -50, -30), (50, -30), (90, -20, 140, 0, 170, 60), (130, 110, 40, 90, 0, 60)),
                                 line((0, 85), (0, -40), w=62), poly([(-52, -90), (52, -90), (0, 10)])).scale(k).move(x, y), c)
eagle2 = lambda c, x, y, k=1.0: on(join(line((0, 60), (0, -70), w=66), poly([(-46, -130), (46, -130), (0, -50)]), *[join(line((s * 8, 50), (s * 44, 112), w=34), line((s * 44, 112), (s * 88, 104), w=16),
                                  *[line((s * 20, 30 - i * 14), (s * q[0], q[1]), w=30) for i, q in enumerate(((120, 118), (146, 70), (146, 18), (126, -34)))], line((s * 16, -50), (s * 78, -96), w=20)) for s in (-1, 1)]).scale(k).move(x, y), c)
palm = lambda x, y, k=1.0, c="green", t="brown": [on(line((-8, -100), (0, 20), w=22).scale(k).move(x, y), t), on(join(line((0, 25), (s * 30, 75, s * 70, 70, s * 95, h), w=26) for s in (-1, 1) for h in (15, 60)).scale(k).move(x, y), c)]
wreath = lambda c, x, y, r, w=16: on(ring(x, y, r, w) - rect(x - r * 0.35, y, x + r * 0.35, y + r * 2), c)
shield = lambda x, y, k: curve((-60, 70), (60, 70), (60, -10), (60, -50, 25, -70, 0, -85), (-25, -70, -60, -50, -60, -10)).scale(k).move(x, y)


def arms(x, y, k, c="white", top=None, dot=None, edge=None):
    """A coat of arms: a shield, its upper part, a mark on it."""
    a = shield(x, y, k); out = [on(a.grow(10), edge)] if edge else []
    out.append(on(a, c))
    if top:
        out.append(on(a & above(y + 18 * k), top))
    if dot:
        out.append(D(dot, x, y - 18 * k, 26 * k))
    return out


def jack(x0=-300, y0=0, x1=0, y1=200, field="navy"):
    """The Union Jack in a corner or on the whole field."""
    cx, cy, h, f = (x0 + x1) / 2, (y0 + y1) / 2, y1 - y0, rect(x0, y0, x1, y1)
    diag = lambda w: line((x0, y0), (x1, y1), w=w) + line((x0, y1), (x1, y0), w=w)
    plus = lambda w: rect(cx - w / 2, y0, cx + w / 2, y1) + rect(x0, cy - w / 2, x1, cy + w / 2)
    return [on(f, field), white(diag(h * 0.22) & f), on(diag(h * 0.08) & f, "red"), white(plus(h * 0.34)), on(plus(h * 0.2), "red")]


ensign = lambda *p, c="navy": [F(c), *jack(field="navy"), *p]
cross_stars = lambda c="white", edge=None, k=1.0: [q for x, y, r in ((150, 130, 30), (150, -140, 34), (80, 15, 30), (215, 40, 30)) for q in
                                                   ([S5(edge, x, y, r * k + 14)] if edge else []) + [S5(c, x, y, r * k)]]
strokes = lambda c, w, x, y, k, *ls: on(join(line(*[tuple(v * k + (x if i % 2 == 0 else y) for i, v in enumerate(p)) for p in l], w=w) for l in ls), c)

OUTLINE = box(-320, -220, 320, 220, 34); FIELD = OUTLINE.shrink(RIM_ - 6)


def flag(code, *parts, outline=None):
    """code: the two letters, or a full emoji."""
    ch = "".join(chr(0x1F1E6 + ord(c) - 65) for c in code) if code.isascii() else code

    def fn():
        a = outline or OUTLINE; inner = a.shrink(RIM_ - 6)
        ps = [body(a, "white", RIM_), *change([q() if callable(q) else q for q in parts], lambda b: b & inner)]
        abs_ = moved(ps, ADVANCE / 2, MID)
        letters = word(code, 330, 210) if code.isascii() else None
        plain = (a - a.shrink(RIM_)) + letters if letters else None
        return {"parts": abs_, "plain": plain.move(ADVANCE / 2, MID), "advance": ADVANCE} if letters else ps
    if code.isascii():
        EMOJI[ch] = fn
    else:
        e(ch, fn)


# ================================================================ plain bands
for c, bands in {"AM": "red blue orange", "AT": "red white red", "BG": "white green red", "BO": "red yellow green", "DE": "ink red yellow", "EE": "blue ink white",
                 "GA": "green yellow blue", "HU": "red white green", "LT": "yellow green red", "LU": "red white sky", "NL": "red white blue", "BQ": "red white blue",
                 "RU": "white blue red", "YE": "red white ink", "ID": "red white", "MC": "red white", "PL": "white red", "UA": "blue yellow", "SL": "green white sky"}.items():
    flag(c, *H(bands))
for c, bands in {"BE": "ink yellow red", "CI": "orange white green", "FR": "navy white red", "GN": "red yellow green", "IE": "green white orange", "IT": "green white red",
                 "ML": "green yellow red", "NG": "green white green", "PE": "red white red", "RO": "blue yellow red", "TD": "navy yellow red"}.items():
    flag(c, *V(bands))
for c in ("BL", "CP", "GF", "GP", "MF", "NC", "PM", "RE", "WF", "YT"):             # these fly the French flag
    flag(c, *V("navy white red"))
flag("LV", *H("wine white wine", [2, 1, 2])); flag("TH", *H("red white navy white red", [1, 1, 2, 1, 1])); flag("CR", *H("blue white red white blue", [1, 1, 2, 1, 1]))
flag("CO", *H("yellow blue red", [2, 1, 1])); flag("MU", *H("red blue yellow green")); flag("GM", *H("red white blue white green", [6, 1, 4, 1, 6])); flag("BW", *H("sky white ink white sky", [9, 1, 4, 1, 9]))
flag("JP", F("white"), D("red", 0, 0, 115)); flag("BD", F("forest"), D("red", -40, 0, 125)); flag("PW", F("sky"), D("yellow", -40, 0, 120)); flag("LA", *H("red blue red", [1, 2, 1]), D("white", 0, 0, 82)); flag("NE", *H("orange white green"), D("orange", 0, 0, 52))
flag("GL", *H("white red"), on(disc(-80, 0, 130) & above(0), "red"), white(disc(-80, 0, 130) & below(0)))

# ================================================================ crosses
for c in ("NO", "BV", "SJ"):
    flag(c, F("red"), N("white", 110), N("navy", 56))
flag("DK", F("red"), N("white", 60)); flag("SE", F("blue"), N("yellow", 76)); flag("FI", F("white"), N("blue", 100)); flag("IS", F("blue"), N("white", 110), N("red", 56)); flag("FO", F("white"), N("blue", 110), N("red", 56))
flag("AX", F("blue"), N("yellow", 120), N("red", 58)); flag("🏴󠁧󠁢󠁥󠁮󠁧󠁿", F("white"), N("red", 80, 0)); flag("🏴󠁧󠁢󠁳󠁣󠁴󠁿", F("blue"), X("white", 78))
flag("GE", F("white"), N("red", 76, 0), *[on(rect(x - 34, y - 11, x + 34, y + 11) + rect(x - 11, y - 34, x + 11, y + 34), "red") for x in (-165, 165) for y in (115, -115)])
flag("GG", F("white"), N("red", 100, 0), N("yellow", 40, 0)); flag("GB", *jack(-300, -200, 300, 200)); flag("JM", P("green", (-300, 200), (300, 200), (0, 0)), P("green", (-300, -200), (300, -200), (0, 0)), P("ink", (-300, 200), (-300, -200), (0, 0)), P("ink", (300, 200), (300, -200), (0, 0)), X("yellow", 66))
flag("JE", F("white"), X("red", 52), *arms(0, 130, 0.62, "red", dot="yellow")); flag("CQ", F("white"), N("red", 80, 0), R("red", -300, 0, 0, 200), L("yellow", 26, (-230, 145), (-90, 145)), L("yellow", 26, (-230, 75), (-90, 75)))
swiss = box(-250, -250, 250, 250, 34)
flag("CH", on(rect(-300, -300, 300, 300), "red"), white(rect(-150, -46, 150, 46) + rect(-46, -150, 46, 150)), outline=swiss)
key = lambda c: line((-60, -120), (40, 60), w=26) + ring(62, 98, 38, 22) + line((-60, -120), (-20, -140), w=26)
flag("VA", on(rect(-300, -300, 0, 300), "yellow"), white(rect(0, -300, 300, 300)), on(key(0).move(120, -30), "gold"), on(key(0).mirror().move(120, -30), "grey"), on(shape((90, 90), (150, 90), (140, 170), (120, 200), (100, 170), r=8), "red"), outline=swiss)
flag("DO", R("blue", -300, 0, 0, 200), R("red", 0, 0, 300, 200), R("red", -300, -200, 0, 0), R("blue", 0, -200, 300, 0), N("white", 90, 0), *arms(0, 0, 0.42, "blue", "red")); flag("TO", F("red"), R("white", -300, 10, -20, 200), on(rect(-235, 82, -85, 128) + rect(-183, 30, -137, 180), "red"))
flag("DM", F("green"), on(rect(-300, 32, 300, 64) + rect(-64, -200, -32, 200), "yellow"), on(rect(-300, -16, 300, 32) + rect(-32, -200, 16, 200), "ink"), white(rect(-300, -48, 300, -16) + rect(16, -200, 48, 200)), D("red", 0, 0, 122), on(join(star(5, 20, 0.45, 90, *at(92, a)) for a in range(0, 360, 36)), "lime"), on(join(disc(0, -5, 26, 42), disc(8, 38, 18)), "purple"))

# ================================================================ triangle or band at the pole
flag("CZ", *H("white red"), T("blue", 0)); flag("PS", *H("ink white green"), T("red", -100)); flag("SD", *H("red white ink"), T("green", -110)); flag("JO", *H("ink white green"), T("red", 0), S("white", 7, -205, 0, 34))
flag("AE", *H("green white ink"), R("red", -300, -200, -150, 200)); flag("MG", *H("red green"), R("white", -300, -200, -100, 200)); flag("BJ", *H("yellow red"), R("green", -300, -200, -60, 200)); flag("KW", *H("green white red"), P("ink", (-300, 200), (-150, 67), (-150, -67), (-300, -200)))
flag("BH", F("red"), on(poly([(-300, 200), (-150, 200)] + [q for i in range(5) for q in ((-60, 160 - i * 80), (-150, 120 - i * 80))] + [(-300, -200)]), "white")); flag("QA", F("wine"), on(poly([(-300, 200), (-130, 200)] + [q for i in range(9) for q in ((-60, 200 - 44.4 * (i + 0.5)), (-130, 200 - 44.4 * (i + 1)))] + [(-300, -200)]), "white"))
flag("BS", *H("teal yellow teal"), T("ink", -20)); flag("DJ", *H("sky green"), T("white", 10), S5("red", -205, 0, 52)); flag("EH", *H("ink white green"), T("red", -110), moon("red", 60, 0, 58), S5("red", 95, 0, 26)); flag("GW", *H("yellow green"), R("red", -300, -200, -100, 200), S5("ink", -200, 0, 72))
flag("TL", F("red"), T("yellow", 20), T("ink", -80), S5("white", -205, 0, 56, 60)); flag("GY", F("green"), T("white", 300), T("yellow", 262, 186), T("ink", 10), T("red", -25, 184)); flag("VU", *H("red green"), P("ink", (-300, 200), (-300, -200), (0, 0)), L("ink", 104, (0, 0), (330, 0)), L("yellow", 34, (-300, 170), (-30, 0), (320, 0)), L("yellow", 34, (-300, -170), (-30, 0)), on(ring(-215, 0, 44, 20), "yellow"))
flag("GQ", *H("green white red"), T("blue", -140), *arms(40, 4, 0.6, "pale"), on(disc(40, 16, 22) + rect(35, -30, 45, 10), "green")); flag("KM", *H("yellow white red blue"), T("green", 0), moon("white", -200, 0, 74), on(join(star(5, 18, 0.45, 90, -172, y) for y in (54, 18, -18, -54)), "white"))
flag("SS", *H("ink white red white green", [6, 1, 6, 1, 6]), T("blue", -30), S5("yellow", -205, 0, 58, 72)); flag("MZ", *H("green white ink white yellow", [6, 1, 6, 1, 6]), T("red", -20), S5("yellow", -200, 0, 80), white(box(-235, -30, -165, 12, 4)), L("ink", 14, (-240, -40), (-150, 40)))
flag("ZW", *H("green yellow red ink red yellow green"), T("ink", 10), T("white", -10, 186), S5("red", -210, 0, 74), on(line((-215, -30), (-205, 30), w=26) + line((-205, 30), (-180, 24), w=14), "yellow"))
flag("ER", P("green", (-300, 200), (300, 200), (300, 0)), P("blue", (-300, -200), (300, -200), (300, 0)), T("red", 300), wreath("yellow", -165, 0, 80, 18), L("yellow", 18, (-165, -70), (-165, 50)))
flag("CU", *H("blue white blue white blue"), T("red", 0), S5("white", -205, 0, 64)); flag("PR", *H("red white red white red"), T("blue", 0), S5("white", -205, 0, 64)); flag("PH", *H("blue red"), T("white", 0), S("yellow", 8, -200, 0, 62, 0.6), on(join(star(5, 24, 0.45, 90, x, y) for x, y in ((-272, 145), (-272, -145), (-60, 0))), "yellow"))
flag("SX", *H("red blue"), T("white", 0), *arms(-200, 6, 0.75, "sky", dot="yellow", edge="red")); flag("MQ", *H("green ink"), T("red", 0))
flag("BA", F("blue"), P("yellow", (-130, 200), (200, 200), (200, -200)), on(join(star(5, 34, 0.42, 90, -190 + i * 63, 200 - i * 78) for i in range(6)), "white"))
flag("ZA", *H("red white white blue", [10, 3, 3, 10]), white(line((-330, 230), (-60, 0), (330, 0), w=140) + line((-330, -230), (-60, 0), w=140)), T("yellow", -75, 165), L("green", 80, (-330, 230), (-60, 0), (330, 0)), L("green", 80, (-330, -230), (-60, 0)), T("ink", -120, 122))
flag("AF", *V("ink red green"), wreath("white", 0, 0, 66, 18), white(box(-26, -30, 26, 26, 6), poly([(-30, 26), (30, 26), (0, 54)])))
flag("SY", *H("green white ink"), *[S5("red", x, 0, 46) for x in (-130, 0, 130)])

# ================================================================ stars and moons
flag("VN", F("red"), S5("yellow", 0, 0, 130)); flag("SO", F("sky"), S5("white", 0, 0, 115)); flag("GH", *H("red yellow green"), S5("ink", 0, 0, 68)); flag("SN", *V("green yellow red"), S5("green", 0, 0, 68)); flag("CM", *V("green red yellow"), S5("yellow", 0, 0, 68)); flag("BF", *H("red green"), S5("yellow", 0, 0, 82))
flag("CN", F("red"), S5("yellow", -200, 95, 72), *[S5("yellow", x, y, 26, a) for x, y, a in ((-95, 160, 20), (-55, 115, 50), (-55, 55, 80), (-95, 12, 110))]); flag("MA", F("red"), on(join(line(at(115, 90 + i * 144), at(115, 90 + (i + 1) * 144), w=18) for i in range(5)), "forest"))
flag("SR", *H("green white red white green", [2, 1, 4, 1, 2]), S5("yellow", 0, 0, 68)); flag("MM", *H("yellow green red"), S5("white", 0, -6, 128)); flag("CL", *H("white red"), R("blue", -300, 0, -100, 200), S5("white", -200, 100, 58)); flag("TG", *H("green yellow green yellow green"), R("red", -300, -40, -60, 200), S5("white", -180, 80, 72))
flag("FM", F("sky"), *[S5("white", x, y, 38, a) for x, y, a in ((0, 110, 90), (0, -110, 270), (-115, 0, 180), (115, 0, 0))]); flag("CW", F("blue"), R("yellow", -300, -110, 300, -60), S5("white", -225, 135, 30), S5("white", -150, 75, 46)); flag("NR", F("navy"), R("yellow", -300, -14, 300, 18), S("white", 12, -150, -100, 60, 0.6))
flag("AW", F("sky"), R("yellow", -300, -85, 300, -55), R("yellow", -300, -145, 300, -115), S("white", 4, -200, 100, 78, 0.34), S("red", 4, -200, 100, 58, 0.32)); flag("PA", R("red", 0, 0, 300, 200), R("blue", -300, -200, 0, 0), S5("blue", -150, 100, 62), S5("red", 150, -100, 62))
flag("CV", F("blue"), *[R(c, -300, a, 300, b) for c, a, b in (("white", -35, 0), ("red", -68, -35), ("white", -102, -68))], on(join(star(5, 26, 0.42, 90, *at(98, 90 + i * 36, -80, -50)) for i in range(10)), "yellow")); flag("EU", F("blue"), on(join(star(5, 28, 0.42, 90, *at(130, i * 30)) for i in range(12)), "yellow"))
flag("HN", *H("sky white sky"), *[S5("sky", x, y, 26) for x, y in ((0, 0), (-90, 34), (90, 34), (-90, -34), (90, -34))]); flag("SB", P("blue", (-300, 200), (300, 200), (-300, -200)), P("green", (300, -200), (300, 200), (-300, -200)), L("yellow", 34, (-330, -220), (330, 220)), *[S5("white", x, y, 28) for x, y in ((-245, 150), (-115, 150), (-180, 100), (-245, 50), (-115, 50))])
flag("TR", F("red"), moon("white", -90, 0, 105, 0.26), S5("white", 45, 0, 48, 180)); flag("TN", F("red"), D("white", 0, 0, 105), moon("red", -5, 0, 78, 0.28), S5("red", 26, 0, 40, 180)); flag("PK", F("forest"), R("white", -300, -200, -150, 200), moon("white", 70, -5, 105, 0.24, 0.86, 0.22), S5("white", 125, 55, 40, 60))
flag("DZ", *V("green white"), moon("red", -10, 0, 98, 0.24, 0.8), S5("red", 45, 0, 46, 180)); flag("AZ", *H("sky red green"), moon("white", -14, 0, 54), S("white", 8, 36, 0, 32)); flag("LY", *H("red ink green", [1, 2, 1]), moon("white", -20, 0, 68), S5("white", 45, 0, 34, 180)); flag("MR", *H("red green red", [1, 4, 1]), on(disc(0, 5, 125) - disc(0, 50, 128), "yellow"), S5("yellow", 0, 45, 44))
flag("MV", F("red"), R("green", -190, -110, 190, 110), moon("white", 15, 0, 76, 0.36, 0.84)); flag("SG", *H("red white"), moon("white", -205, 100, 74, 0.32, 0.9), *[S5("white", *at(40, 90 + i * 72, -115, 100), 18) for i in range(5)]); flag("UZ", *H("sky white green", [1, 1, 1]), R("red", -300, 62, 300, 74), R("red", -300, -74, 300, -62), moon("white", -225, 135, 48), *[S5("white", x, y, 14) for x, y in ((-80, 165), (-115, 165), (-150, 135), (-115, 135), (-80, 135), (-150, 102), (-115, 102), (-80, 102), (-45, 102), (-45, 135), (-45, 165), (-150, 165))])
flag("MY", *H("red white " * 7), R("navy", -300, -29, 0, 200), moon("yellow", -190, 86, 74, 0.28, 0.86), S("yellow", 14, -95, 86, 56, 0.55)); flag("TM", F("green"), moon("white", -20, 110, 58), on(join(star(5, 14, 0.45, 90, x, y) for x, y in ((25, 150), (60, 130), (25, 110), (60, 90), (25, 72))), "white"), R("wine", -235, -200, -130, 200), *[S("white", 4, -182, y, 40, 0.6) for y in (150, 75, 0, -75, -150)], *[D("orange", -182, y, 14) for y in (150, 75, 0, -75, -150)])
flag("HR", *H("red white blue"), *[R("red" if (i + j) % 2 == 0 else "white", -60 + i * 24, 44 - j * 24, -36 + i * 24, 68 - j * 24) for i in range(5) for j in range(5)], *[D(c, x, 88, 14) for c, x in (("sky", -48), ("navy", -24), ("blue", 0), ("sky", 24), ("navy", 48))])

# ================================================================ suns
flag("AR", *H("sky white sky"), S("gold", 16, 0, 0, 56, 0.6), D("gold", 0, 0, 34)); flag("UY", *H("white blue white blue white blue white blue white"), R("white", -300, -22, -60, 200), S("gold", 16, -180, 88, 82, 0.6), D("yellow", -180, 88, 42)); flag("RW", *H("sky yellow green", [2, 1, 1]), S("yellow", 24, 195, 110, 62, 0.6))
flag("KG", F("red"), S("yellow", 28, 0, 0, 120, 0.76), on(ring(0, 0, 62, 14), "red"), L("red", 12, (-50, -26), (50, 26)), L("red", 12, (-50, 26), (50, -26))); flag("KZ", F("sky"), S("yellow", 24, 20, 40, 84, 0.76), on(line((-90, -20), (-50, -90, 90, -90, 130, -20), w=26), "yellow"), on(join(star(4, 24, 0.6, 90, -262, y) for y in (150, 90, 30, -30, -90, -150)), "yellow"))
flag("MK", F("red"), *[on(poly([(0, 0), at(420, a - w), at(420, a + w)]), "yellow") for a, w in ((0, 7), (90, 10), (180, 7), (270, 10), (34, 6), (146, 6), (214, 6), (326, 6))], D("red", 0, 0, 80), D("yellow", 0, 0, 62)); flag("MW", *H("ink red green"), on(star(24, 82, 0.72, 90, 0, 72) & above(72), "red"))
flag("NA", P("blue", (-300, 200), (300, 200), (-300, -200)), P("green", (300, -200), (300, 200), (-300, -200)), L("white", 150, (-330, -220), (330, 220)), L("red", 104, (-330, -220), (330, 220)), S("yellow", 12, -190, 105, 66, 0.66)); flag("TW", F("red"), R("blue", -300, 0, 0, 200), S("white", 12, -150, 100, 82, 0.6), D("blue", -150, 100, 46), D("white", -150, 100, 38))
flag("AG", F("red"), P("ink", (-300, 200), (300, 200), (225, 100), (-225, 100)), S("yellow", 16, 0, 60, 105, 0.65), P("blue", (-225, 100), (225, 100), (105, -60), (-105, -60)), on(star(16, 105, 0.65, 90, 0, 60) & above(100), "yellow"), P("white", (-150, 0), (150, 0), (0, -200)), P("red", (-300, 200), (-300, -200), (0, -200)), P("red", (300, 200), (300, -200), (0, -200)))
flag("KI", F("red"), on(star(18, 105, 0.72, 90, 0, -20) & above(-20), "yellow"), on(line((-95, 125), (-40, 165, -20, 150, 0, 130), (20, 150, 40, 165, 95, 125), w=20), "yellow"), R("blue", -300, -200, 300, -20), *[on(join(line((-320 + i * 107, y), (-285 + i * 107, y + 24, -250 + i * 107, y + 24, -213 + i * 107, y), w=20) for i in range(6)), "white") for y in (-55, -110, -165)])
flag("MH", F("navy"), P("orange", (-300, -200), (300, 200), (300, 110)), P("white", (-300, -200), (300, 110), (300, 20)), S("white", 12, -160, 90, 88, 0.4)); flag("GR", *H("blue white blue white blue white blue white blue"), R("blue", -300, -22, -78, 200), white(rect(-300, 68, -78, 112) + rect(-211, -22, -167, 200)))
flag("BT", P("yellow", (-300, 200), (300, 200), (-300, -200)), P("orange", (300, -200), (300, 200), (-300, -200)), on(line((-190, -110), (-120, -20, -60, -110, -10, -10), (30, 80, 90, 0, 170, 100), w=54) + line((-120, -70), (-150, 0), w=26) + line((-20, -20), (30, -80), w=26) + line((80, 40), (40, 100), w=26) + line((170, 100), (215, 90), w=34), "white"), ink(disc(168, 108, 10)))

# ================================================================ emblems on bands
flag("AD", *V("blue yellow red"), *arms(0, 0, 0.95, "red", "gold", "yellow", "brown")); flag("MD", *V("blue yellow red"), bird("brown", 0, 0, 0.62), *arms(0, -8, 0.42, "blue", "red")); flag("MX", *V("green white red"), bird("brown", 0, 14, 0.5), on(line((-55, -28), (-30, -68, 30, -68, 55, -28), w=16), "green"))
flag("GT", *V("sky white sky"), wreath("green", 0, 0, 62, 18), on(box(-26, -20, 26, 22, 4), "cream"), D("red", 0, 32, 14)); flag("EC", *H("yellow blue red", [2, 1, 1]), bird("ink", 0, 62, 0.4), on(disc(0, 0, 52, 66), "gold"), on(disc(0, 6, 38, 48), "sky"), on(disc(0, 0, 38, 48) & below(0), "green")); flag("VE", *H("yellow blue red"), on(join(star(5, 22, 0.42, 90, *at(105, 10 + i * 160 / 7, 0, -48)) for i in range(8)), "white"))
flag("ES", *H("red yellow red", [1, 2, 1]), *arms(-110, 4, 0.72, "red", "gold", "white"), on(line((-185, -48), (-185, 48), w=18) + line((-35, -48), (-35, 48), w=18), "pale")); flag("EA", *H("red yellow red", [1, 2, 1]), *arms(-110, 4, 0.72, "red", "gold", "white"), on(line((-185, -48), (-185, 48), w=18) + line((-35, -48), (-35, 48), w=18), "pale")); flag("IC", *V("white blue yellow"), *arms(0, 0, 0.9, "sky", dot="white", edge="gold"))
flag("PT", *V("green red", [2, 3]), on(ring(-60, 0, 84, 26), "yellow"), *arms(-60, 6, 0.86, "white", edge="red"), on(dots(11, (-60, 28), (-60, 0), (-60, -28), (-84, 0), (-36, 0)), "blue")); flag("RS", *H("red blue white"), *arms(-90, 0, 1.0, "red", dot="white", edge="white"), on(join(box(-125, 78, -55, 112, 8), disc(-90, 118, 12)), "gold")); flag("SI", *H("white blue red"), *arms(-170, 66, 0.72, "blue", edge="red"), P("white", (-205, 40), (-170, 96), (-135, 40), (-170, 22)))
flag("SK", *H("white blue red"), *arms(-110, 0, 1.25, "red", edge="white"), white(rect(-118, -52, -102, 66), rect(-140, 34, -80, 48), rect(-150, 2, -70, 16)), on(join(disc(x, -78, 26) for x in (-138, -110, -82)) & shield(-110, 0, 1.25), "blue")); flag("SM", *H("white sky"), wreath("green", 0, 0, 82, 16), *arms(0, -4, 0.7, "sky", dot="green", edge="gold"), D("gold", 0, 76, 24)); flag("LI", *H("blue red"), on(join(box(-235, 62, -105, 92, 6), line((-225, 92), (-225, 150, -180, 150, -170, 130), w=20), line((-115, 92), (-115, 150, -160, 150, -170, 130), w=20), line((-170, 92), (-170, 165), w=20)), "yellow"))
flag("PY", *H("red white blue"), on(ring(0, 0, 46, 14), "green"), S5("yellow", 0, 0, 28)); flag("NI", *H("blue white blue"), P("gold", (0, 54), (54, -38), (-54, -38)), P("sky", (0, 34), (36, -28), (-36, -28)), P("green", (0, 6), (28, -28), (-28, -28))); flag("SV", *H("blue white blue"), wreath("green", 0, 0, 52, 14), P("gold", (0, 34), (34, -24), (-34, -24)))
flag("HT", *H("navy red"), R("white", -72, -62, 72, 62), *palm(0, 4, 0.5, "green", "green"), on(line((-45, -40), (45, -40), w=18), "gold")); flag("EG", *H("red white ink"), bird("gold", 0, 0, 0.44)); flag("ET", *H("green yellow red"), D("blue", 0, 0, 96), on(join(line(at(72, 90 + i * 144), at(72, 90 + (i + 1) * 144), w=12) for i in range(5)), "yellow")); flag("LS", *H("navy white green", [3, 4, 3]), on(join(poly([(-62, -46), (62, -46), (0, 46)]), line((0, 40), (0, 58), w=16)), "ink"))
flag("KH", *H("navy red navy", [1, 2, 1]), white(rect(-120, -62, 120, -42), *[join(rect(x - 20, -42, x + 20, h - 28), poly([(x - 20, h - 28), (x + 20, h - 28), (x, h + 10)])) for x, h in ((-80, 30), (0, 64), (80, 30))], rect(-100, -42, 100, -18))); flag("MN", *V("red blue red"), on(join(rect(-262, -90, -242, 20), rect(-158, -90, -138, 20), disc(-200, -35, 32), rect(-230, 0, -170, 14), rect(-230, -90, -170, -76), disc(-200, 40, 22), poly([(-214, 66), (-186, 66), (-200, 110)])), "yellow"))
flag("TJ", *H("red white green", [2, 3, 2]), on(join(line((-34, -36), (34, -36), w=18), line((-34, -30), (-46, 10), w=14), line((34, -30), (46, 10), w=14), line((0, -30), (0, 24), w=16), *[star(5, 12, 0.45, 90, *at(62, a, 0, -4)) for a in (20, 55, 90, 125, 160)]), "gold")); flag("LB", *H("red white red", [1, 2, 1]), on(join(poly([(-24 - i * 24, 38 - i * 36), (24 + i * 24, 38 - i * 36), (0, 88 - i * 30)]) for i in range(4)) + rect(-12, -92, 12, -60), "green")); flag("CY", F("white"), on(curve((-140, 0), (-120, 50, -40, 10, 30, 60), (90, 80, 120, 90, 180, 118), (120, 60, 110, 30, 100, 0), (40, -50, -100, -70, -140, 0)), "orange"), on(line((-90, -90), (-50, -140, -20, -140, 0, -145), w=18) + line((90, -90), (50, -140, 20, -140, 0, -145), w=18), "green"))
flag("CF", *H("blue white green yellow"), R("red", -45, -200, 45, 200), S5("yellow", -215, 148, 42)); flag("BI", P("red", (-300, 200), (300, 200), (0, 0)), P("red", (-300, -200), (300, -200), (0, 0)), P("green", (-300, 200), (-300, -200), (0, 0)), P("green", (300, 200), (300, -200), (0, 0)), X("white", 58), D("white", 0, 0, 104), *[S("red", 6, x, y, 32, 0.58) for x, y in ((0, 44), (-42, -28), (42, -28))]); flag("BB", *V("blue yellow blue"), ink(line((0, -90), (0, 90), w=22), line((-62, 80), (-52, -10, -40, -30, 0, -30), w=20), line((62, 80), (52, -10, 40, -30, 0, -30), w=20)))
flag("KP", *H("blue white red white blue", [6, 1, 16, 1, 6]), D("white", -100, 0, 88), S5("red", -100, 0, 80)); flag("IL", F("white"), R("blue", -300, 100, 300, 150), R("blue", -300, -150, 300, -100), on(join(line(at(68, a), at(68, a + 120), w=14) for a in (90, 210, 330, 30, 150, 270)), "blue")); flag("IN", *H("orange white green"), on(join(ring(0, 0, 46, 10), disc(0, 0, 10), *[line((0, 0), at(44, a), w=5) for a in range(0, 360, 30)]), "navy"))
flag("GD", F("red"), P("yellow", (-240, 140), (240, 140), (0, 0)), P("yellow", (-240, -140), (240, -140), (0, 0)), P("green", (-240, 140), (-240, -140), (0, 0)), P("green", (240, 140), (240, -140), (0, 0)), D("red", 0, 0, 56), S5("yellow", 0, 0, 48), *[S5("yellow", x, y, 24) for x in (-160, 0, 160) for y in (170, -170)], L("yellow", 26, (-205, 10), (-180, -20)))
flag("KE", *H("ink white red white green", [6, 1, 6, 1, 6]), L("white", 16, (-80, -130), (80, 130)), L("white", 16, (80, -130), (-80, 130)), on(disc(0, 0, 62, 118), "red"), ink(disc(-60, 0, 40, 76) & disc(0, 0, 62, 118), disc(60, 0, 40, 76) & disc(0, 0, 62, 118)), white(disc(0, 0, 14, 40), disc(0, 78, 10), disc(0, -78, 10))); flag("SZ", *H("blue yellow wine yellow blue", [3, 1, 8, 1, 3]), L("tan", 14, (-190, 40), (190, 40)), L("tan", 14, (-190, -40), (190, -40)), ink(disc(0, 0, 130, 66) & left(0)), white(disc(0, 0, 130, 66) & right(0)), *[L(c, 18, (x, -14), (x, 14)) for c, x in (("white", -70), ("white", -30), ("ink", 30), ("ink", 70))])
flag("UG", *H("ink yellow red ink yellow red"), D("white", 0, 0, 78), on(join(disc(0, -10, 26, 34), line((8, 10), (16, 42), w=14)), "grey"), D("red", 14, 48, 14), L("ink", 10, (0, -38), (0, -66))); flag("ZM", F("green"), R("red", 130, -200, 187, 60), R("ink", 187, -200, 243, 60), R("orange", 243, -200, 300, 60), bird("orange", 212, 118, 0.48)); flag("AO", *H("red ink"), on(join(fan(ring(0, 0, 78, 20) & right(0), 1, -40), star(5, 38, 0.42, 90, -6, 26), line((-70, -86), (70, -26), w=20)), "yellow"))
flag("CG", P("green", (-300, 200), (120, 200), (-300, -200)), P("yellow", (-300, -200), (-120, -200), (300, 200), (120, 200)), P("red", (300, -200), (300, 200), (-120, -200))); flag("CD", F("sky"), L("yellow", 130, (-330, -220), (330, 220)), L("red", 86, (-330, -220), (330, 220)), S5("yellow", -200, 105, 74)); flag("TT", F("red"), P("white", (-300, 200), (-90, 200), (300, -200), (90, -200)), P("ink", (-262, 200), (-128, 200), (262, -200), (128, -200))); flag("TZ", P("green", (-300, 200), (300, 200), (-300, -200)), P("sky", (300, -200), (300, 200), (-300, -200)), L("yellow", 156, (-330, -220), (330, 220)), L("ink", 106, (-330, -220), (330, 220)))
flag("KN", P("green", (-300, 200), (300, 200), (-300, -200)), P("red", (300, -200), (300, 200), (-300, -200)), L("yellow", 176, (-330, -220), (330, 220)), L("ink", 134, (-330, -220), (330, 220)), S5("white", -100, -66, 54, 60), S5("white", 100, 66, 54, 60)); flag("SC", P("blue", (-300, -200), (-300, 200), (-100, 200)), P("yellow", (-300, -200), (-100, 200), (100, 200)), P("red", (-300, -200), (100, 200), (300, 200), (300, 67)), P("white", (-300, -200), (300, 67), (300, -67)), P("green", (-300, -200), (300, -67), (300, -200)))
flag("BR", F("green"), P("yellow", (-255, 0), (0, 160), (255, 0), (0, -160)), D("blue", 0, 0, 92), on(line((-105, 20), (-30, 50, 50, 20, 95, -36), w=20) & disc(0, 0, 92), "white"), white(dots(8, (-30, -30), (20, -50), (-50, -10), (40, -20), (0, -70)))); flag("LC", F("sky"), P("white", (0, 165), (120, -135), (-120, -135)), P("ink", (0, 130), (100, -135), (-100, -135)), P("yellow", (0, 0), (120, -135), (-120, -135))); flag("VC", *V("blue yellow green", [1, 2, 1]), *[P("green", (x, y + 58), (x + 38, y), (x, y - 58), (x - 38, y)) for x, y in ((-50, 34), (50, 34), (0, -56))])
flag("BN", F("yellow"), P("white", (-300, 200), (-300, 40), (300, -160), (300, 0)), P("ink", (-300, 40), (-300, -70), (300, -260), (300, -160)), on(join(line((0, -70), (0, 80), w=18), ring(0, 10, 62, 20) & below(10), line((-34, 84), (34, 84), w=18), line((-60, -76), (60, -76), w=20)), "red")); flag("BY", *H("red green", [2, 1]), R("white", -300, -200, -236, 200), on(join(star(4, 32, 0.6, 90, -268, y) for y in range(-168, 180, 56)), "red")); flag("BZ", *H("red blue red", [1, 8, 1]), D("white", 0, 0, 125), wreath("green", 0, 0, 98, 16), *arms(0, -4, 0.75, "sky", "yellow", "brown"))
flag("CA", *V("red white red", [1, 2, 1]), lambda: on(MAPLE, "red")); flag("LK", F("yellow"), R("green", -270, -170, -205, 170), R("orange", -205, -170, -140, 170), R("wine", -110, -170, 270, 170), on(join(line((10, -10), (150, 0), w=74), disc(0, 60, 44), line((0, -20), (-10, -100), w=26), line((60, -30), (50, -100), w=26), line((120, -20), (110, -100), w=26), line((165, -10), (175, -100), w=26), line((175, 10), (230, 60, 200, 110, 160, 100), w=18), line((-30, 10), (-60, 10), (-60, 120), w=18)), "yellow"))
MAPLE = join(poly([(0, 118), (24, 72), (52, 88), (40, 22), (72, 56), (80, 36), (116, 42), (102, 8), (118, -4), (58, -50), (66, -72), (0, -62)]), poly([(0, 118), (24, 72), (52, 88), (40, 22), (72, 56), (80, 36), (116, 42), (102, 8), (118, -4), (58, -50), (66, -72), (0, -62)]).mirror(), rect(-6, -118, 6, -50))
flag("ME", F("gold"), R("red", -275, -175, 275, 175), eagle2("gold", 0, 0, 1.0), *arms(0, 0, 0.4, "blue", dot="yellow")); flag("AL", F("red"), eagle2("ink", 0, 0, 1.15)); flag("VI", F("white"), bird("gold", 0, 10, 0.95), *arms(0, 6, 0.66, "white", "blue"), *[R("red", x - 6, -52, x + 6, 16) for x in (-20, 0, 20)], on(word("V", 60, 80, -230, 0) + word("I", 22, 80, 230, 0), "blue"))
flag("GI", *H("white red", [2, 1]), on(join(box(-170, -56, 170, 40, 4), rect(-170, 40, -90, 90), rect(-45, 40, 45, 125), rect(90, 40, 170, 90)), "red"), ink(rect(-20, -56, 20, 0), rect(-140, -50, -112, -10), rect(112, -50, 140, -10)), on(line((0, -70), (0, -150), w=18) + line((0, -145), (28, -145), w=16), "yellow")); flag("MT", *V("white red"), on(rect(-262, 110, -178, 138) + rect(-234, 82, -206, 166), "grey")); flag("NF", *V("green white green", [7, 9, 7]), on(join(poly([(-34 - i * 16, 60 - i * 54), (34 + i * 16, 60 - i * 54), (0, 160 - i * 54)]) for i in range(4)) + rect(-12, -150, 12, -100), "green"))
flag("IM", F("red"), white(fan(line((0, 0), (20, 105), (105, 65), (125, 100), w=36), 3))); flag("CX", P("green", (-300, 200), (300, 200), (300, -200)), P("blue", (-300, 200), (300, -200), (-300, -200)), D("yellow", 0, 0, 62), on(disc(0, 0, 36, 24), "green"), bird("yellow", 170, 100, 0.5), *[S5("white", x, y, r) for x, y, r in ((-190, 20, 24), (-190, -145, 26), (-240, -60, 24), (-140, -45, 24), (-160, -90, 14))]); flag("CC", F("green"), D("yellow", -190, 105, 62), *palm(-190, 112, 0.5, "green", "brown"), moon("yellow", -10, 0, 58), *cross_stars("yellow", k=0.9))
flag("AQ", F("blue"), white(curve((-150, 60), (-130, 100, -120, 110, -100, 60), (-60, 130, 80, 140, 140, 70), (190, 10, 150, -110, 40, -120), (0, -120, -10, -60, -40, -60), (-120, -60, -120, 0, -150, 60)))); flag("AS", F("navy"), P("red", (300, 200), (-300, 0), (300, -200)), P("white", (300, 172), (-215, 0), (300, -172)), bird("brown", 150, 0, 0.62)); flag("GU", F("red"), R("navy", -272, -172, 272, 172), on(curve((0, 120), (70, 60, 70, -60, 0, -120), (-70, -60, -70, 60, 0, 120)).grow(12), "red"), on(curve((0, 120), (70, 60, 70, -60, 0, -120), (-70, -60, -70, 60, 0, 120)), "sky"), on(curve((0, 120), (70, 60, 70, -60, 0, -120), (-70, -60, -70, 60, 0, 120)) & below(-40), "yellow"), *palm(6, 10, 0.7))
flag("MP", F("blue"), on(ring(0, 0, 118, 34), "green"), on(join(rect(-32, -90, 32, 40), curve((-52, 40), (52, 40), (52, 90, -52, 90, -52, 40))), "grey"), S5("white", 0, 0, 66)); flag("MO", F("teal"), white(join(disc(0, 0, 30, 60), disc(-46, -8, 24, 48).rot(28, -46, -30), disc(46, -8, 24, 48).rot(-28, 46, -30), line((-90, -80), (90, -80), w=14), line((-60, -108), (60, -108), w=12))), *[S5("yellow", x, y, r) for x, y, r in ((0, 125, 30), (-62, 108, 18), (62, 108, 18), (-108, 72, 18), (108, 72, 18))]); flag("HK", F("red"), white(fan(disc(0, 70, 36, 56).rot(-14, 0, 0), 5)), on(fan(line((0, 14), (4, 72), w=8), 5), "red"))
flag("KR", F("white"), on(disc(0, 0, 98), "red"), on(((disc(0, 0, 98) & below(0)) + disc(-49, 0, 49)) - disc(49, 0, 49), "blue"), *[ink(join(line((-32, d), (32, d), w=14) if not b else line((-32, d), (-10, d), w=14) + line((10, d), (32, d), w=14) for d, b in zip((26, 0, -26), br)).rot(a).move(x, y)) for x, y, a, br in ((-190, 118, 56, (0, 0, 0)), (190, 118, -56, (1, 0, 1)), (-190, -118, -56, (0, 1, 0)), (190, -118, 56, (1, 1, 1)))])
flag("PF", *H("red white red", [1, 2, 1]), on(disc(0, 0, 80), "sky"), on(disc(0, 0, 80) & below(-10), "blue"), on(star(12, 62, 0.6, 90, 0, 6) & above(0), "yellow"), on(line((-46, -26), (46, -26), w=26) + line((0, -20), (0, 40), w=18), "red")); flag("PG", P("red", (-300, 200), (300, 200), (300, -200)), P("ink", (-300, 200), (300, -200), (-300, -200)), bird("yellow", 130, 90, 0.72), *[S5("white", x, y, r) for x, y, r in ((-180, 30, 28), (-180, -150, 28), (-240, -60, 28), (-120, -45, 28), (-150, -95, 16))]); flag("XK", F("blue"), on(shape((-6, 74), (50, 40), (76, -10), (20, -50), (0, -100), (-40, -50), (-76, 0), (-50, 40), r=10), "gold"), *[S5("white", x, y, 22) for x, y in ((-125, 100), (-76, 124), (-26, 136), (26, 136), (76, 124), (125, 100))])
flag("TF", F("navy"), white(rect(-300, 0, 20, 200)), R("navy", -300, 20, -200, 200), R("white", -200, 20, -100, 200), R("red", -100, 20, 0, 200), white(line((95, -40), (145, 60), (195, -40), w=20), line((110, -10), (180, -10), w=16)), *[S5("white", x, y, 18) for x, y in ((90, -90), (145, -100), (200, -90), (70, 20), (220, 20))]); flag("UN", F("sky"), white(ring(0, 10, 74, 10), ring(0, 10, 42, 8), line((-74, 10), (74, 10), w=8), line((0, -64), (0, 84), w=8)), wreath("white", 0, 0, 118, 20)); flag("TK", F("blue"), on(curve((-140, -110), (40, -60, 170, 20, 200, 160), (60, 100, -60, 20, -140, -90)) + line((-170, -130), (60, -140, 160, -120, 230, -90), w=16), "yellow"), *[S5("white", x, y, 24) for x, y in ((-200, 140), (-200, 0), (-245, 75), (-150, 80))])
flag("NP", on(rect(-300, -400, 400, 400), "red"), white(disc(-80, -140, 60), disc(-80, 110, 60) - disc(-80, 140, 62), disc(-80, 105, 26)), outline=shape((-215, 300), (190, 20), (-20, 20), (215, -290), (-215, -290), r=20))

# ================================================================ writing in Arabic: Allah, God is great, and the Muslim creed, in plain strokes from right to left
alef = lambda x: [[(x, 0), (x, 70)]]
lamalef = lambda x: [[(x, 70), (x - 6, 20, x - 20, 0, x - 34, 0), (x - 46, 6, x - 30, 24, x - 24, 20), (x - 40, 70)]]
allah = lambda x: [[(x, 0), (x, 70)], [(x - 22, 70), (x - 22, 0), (x - 44, 0), (x - 44, 70)], [(x - 44, 0), (x - 64, 0), (x - 66, 26, x - 92, 24, x - 88, 6), (x - 84, -6, x - 66, -4, x - 64, 0)]]
ilah = lambda x: [*alef(x), [(x, -22), (x, -20)], [(x - 22, 70), (x - 22, 0), (x - 42, 0), (x - 44, 26, x - 70, 24, x - 66, 6), (x - 62, -6, x - 44, -4, x - 42, 0)]]
meem = lambda x: [[(x, 0), (x + 2, 24, x - 24, 24, x - 22, 4), (x - 20, -8, x - 2, -8, x, 0)], [(x - 22, 2), (x - 30, 0)]]
muhammad = lambda x: [*meem(x), [(x - 34, 30), (x - 56, 30), (x - 36, 4), (x - 66, 0), (x - 30, 0)], *meem(x - 64), [(x - 94, 0), (x - 118, 0), (x - 112, 10, x - 108, 24, x - 116, 36)]]
rasul = lambda x: [[(x, 20), (x + 2, -10, x - 10, -22, x - 24, -24)], [(x - 30, 20), (x - 30, 0), (x - 44, 0), (x - 44, 18), (x - 44, 0), (x - 58, 0), (x - 58, 18), (x - 58, 0), (x - 74, 0)], [(x - 74, 0), (x - 70, 22, x - 94, 24, x - 92, 6), (x - 90, -4, x - 78, 0, x - 74, 4), (x - 76, -18, x - 88, -24, x - 98, -24)], [(x - 112, 70), (x - 112, 0), (x - 112, -26, x - 142, -26, x - 142, 2)]]
akbar = lambda x: [*alef(x), [(x, 88), (x + 4, 88)], [(x - 20, 70), (x - 44, 46), (x - 24, 26), (x - 26, 0), (x - 60, 0), (x - 60, 20), (x - 60, 0), (x - 76, 0), (x - 78, -16, x - 90, -24, x - 100, -24)], [(x - 58, -20), (x - 57, -20)]]
flag("SA", F("forest"), strokes("white", 11, 0, 60, 1.25, *lamalef(176), *ilah(118), *alef(28), [(28, -22), (28, -20)], *lamalef(8), *allah(-60)), strokes("white", 11, 0, -40, 1.0, *muhammad(208), *rasul(66), *allah(-104)), L("white", 18, (-150, -135), (170, -135)), L("white", 18, (130, -118), (130, -152)))
flag("IQ", *H("red white ink"), strokes("green", 13, 0, -28, 0.95, *allah(130), *akbar(-10)))
flag("IR", *H("green white red"), on(join(line((0, -44), (0, 44), w=14), line((-18, 34), (-46, 10, -46, -24, -14, -44), w=13), line((18, 34), (46, 10, 46, -24, 14, -44), w=13)), "red"))

# ================================================================ with the Union Jack, and other corner fields
for c, sh in {"AC": ("sky", None), "TA": ("navy", "white"), "SH": ("sky", "yellow"), "KY": ("sky", "red"), "TC": ("yellow", None), "VG": ("green", None), "FK": ("blue", None), "GS": ("green", None), "MS": ("sky", None), "PN": ("blue", "green")}.items():
    mark = {"AC": [P("green", (100, -34), (200, -34), (150, 58))], "FK": [on(disc(150, 26, 34, 20) + rect(124, 2, 134, 20) + rect(166, 2, 176, 20), "white"), L("white", 10, (112, -24), (188, -24)), L("white", 10, (122, -46), (178, -46))],
            "GS": [P("white", (90, 74), (150, 74), (90, 0)), P("white", (210, 74), (150, 74), (210, 0)), S5("gold", 150, -16, 34)], "VG": [on(disc(150, -4, 14, 36), "white"), D("peach", 150, 34, 12)], "TC": [D("pink", 130, 10, 14), D("red", 170, 10, 14), L("green", 14, (150, -20), (150, -50))], "MS": [L("ink", 12, (166, -56), (166, 46)), L("ink", 12, (148, 22), (184, 22)), L("green", 20, (138, -50), (138, 10))],
            "KY": [L("blue", 10, (110, -10), (190, -10)), L("blue", 10, (110, -34), (190, -34))], "PN": [P("green", (110, -40), (190, -40), (150, 36))]}.get(c, [D("gold", 150, -20, 18)])
    flag(c, *ensign(*arms(150, 0, 1.1, sh[0], sh[1], edge="white"), *mark))
flag("BM", F("red"), *jack(), *arms(150, 0, 1.2, "white", edge="white"), on(shield(150, 0, 1.2) & below(-40), "green"), D("red", 150, 20, 30)); flag("AI", *ensign(on(shield(150, 0, 1.2), "white"), on(shield(150, 0, 1.2) & below(-50), "sky"), on(fan(line((-24, 26), (0, 44, 20, 36, 26, 20), w=16), 3).move(150, 6), "orange")))
flag("FJ", F("sky"), *jack(), *arms(150, 0, 1.2, "white", "red"), on(rect(142, -96, 158, 30) + rect(92, -30, 208, -14), "red")); flag("TV", F("sky"), *jack(), *[S5("yellow", x, y, 26) for x, y in ((250, 130), (205, 60), (250, 0), (195, -40), (140, -80), (205, -120), (90, -150), (140, -10), (60, -100))]); flag("CK", *ensign(on(join(star(5, 20, 0.42, 90, *at(105, 90 + i * 24, 150, 0)) for i in range(15)), "white")))
flag("AU", *ensign(S("white", 7, -150, -105, 58, 0.45), *cross_stars(), S5("white", 185, -25, 18))); flag("HM", *ensign(S("white", 7, -150, -105, 58, 0.45), *cross_stars(), S5("white", 185, -25, 18))); flag("NZ", *ensign(*cross_stars("red", "white", 0.95))); flag("NU", F("yellow"), *jack(), D("navy", -150, 100, 34), S5("yellow", -150, 100, 30), *[S5("yellow", x, y, 16) for x, y in ((-245, 100), (-55, 100), (-150, 170), (-150, 30))])
waves = lambda: on(join(line(*[(-330, y)] + [(-330 + i * 165 + 55, y + 34, -330 + i * 165 + 110, y - 34, -165 + i * 165, y) for i in range(4)], w=30) for y in (160, 80, 0, -80, -160)), "blue")
for c in ("IO", "DG"):
    flag(c, F("white"), waves(), *jack(), *palm(150, 0, 1.3), on(shape((118, -40), (182, -40), (190, 10), (165, -8), (150, 18), (135, -8), (110, 10), r=4), "gold"))
for c in ("US", "UM"):
    flag(c, *H("red white " * 6 + "red"), R("navy", -300, -15, -20, 200), white(dots(10, *[(-275 + i * 46 + (23 if j % 2 else 0), 178 - j * 34) for j in range(6) for i in range(5 if j % 2 else 6)])))
flag("LR", *H("red white " * 5 + "red"), R("navy", -300, 18, -118, 200), S5("white", -209, 109, 64)); flag("WS", F("red"), R("navy", -300, 0, 0, 200), *[S5("white", x, y, r) for x, y, r in ((-150, 160, 28), (-150, 40, 30), (-210, 110, 26), (-95, 118, 26), (-120, 80, 16))])
flag("ST", *H("green yellow green", [2, 3, 2]), T("red", -150), S5("ink", 20, 0, 52), S5("ink", 170, 0, 52)); flag("OM", *H("white red green"), R("red", -300, -200, -140, 200), white(line((-250, 90), (-190, 150), w=16), line((-190, 90), (-250, 150), w=16), line((-220, 86), (-220, 154), w=16)))

# ================================================================ Wales and the flags that are not countries
flag("🏴󠁧󠁢󠁷󠁬󠁳󠁿", *H("white green"), on(join(line((-110, 0), (90, 10), w=74), line((-110, 10), (-150, 90), w=44), line((-150, 95), (-215, 80), w=34), line((-160, 110), (-140, 130), w=16), curve((-60, 20), (-40, 150), (0, 100), (50, 140), (60, 80), (120, 90), (70, 10)), line((-110, -20), (-190, -40), w=26), line((-80, -30), (-100, -130), w=28), line((50, -20), (30, -130), w=28), line((90, 0), (140, -60), (130, -130), w=28), line((110, 20), (190, 20, 170, 110, 220, 120), w=20)), "red"))
pole = lambda *parts, c="white": [text(line((-290, 320), (-290, -320), w=46)), body(box(-300, -90, 320, 310, 20), c, 34), *change(parts, lambda a: a.scale(0.94).move(10, 110) & box(-272, -62, 292, 282, 4))]
d = lambda ch, *p: e(ch, lambda: list(p)) if ch.replace("\ufe0f", "") not in {k.replace("\ufe0f", "") for k in EMOJI} else None
d("🏁", *pole(ink(*[rect(-300 + i * 100, 200 - (j + 1) * 100, -200 + i * 100, 200 - j * 100) for i in range(6) for j in range(4) if (i + j) % 2 == 0])))
d("🚩", text(line((-200, 310), (-200, -320), w=50)), body(shape((-170, 290), (260, 110), (-170, -60), r=20), "red"))
d("🎌", *[q for m in (1, -1) for q in (text(line((m * 250, 300), (m * -140, -310), w=36)),)], *turned([body(box(-320, 20, -20, 230, 14), "white", 30), on(disc(-170, 125, 50), "red")], -12, -170, 125), *turned([body(box(20, 20, 320, 230, 14), "white", 30), on(disc(170, 125, 50), "red")], 12, 170, 125))
wave = lambda c: [text(line((-250, 320), (-250, -320), w=50)), body(curve((-240, 280), (-120, 340, -30, 210, 90, 250), (180, 280, 250, 270, 310, 250), (310, -60), (250, -40, 180, -30, 90, -60), (-30, -100, -120, 30, -240, -30)), c, 38)]
d("🏴", *wave("ink")); d("🏳️", *wave("white"))
d("🏳️‍🌈", *pole(*H("red orange yellow green blue purple"))); d("🏳️‍⚧️", *pole(*H("sky rose white rose sky")))
d("🏴‍☠️", *pole(white(join(disc(0, 60, 88, 78), box(-46, -40, 46, 20, 14)), line((-120, -50), (120, -140), w=28), line((120, -50), (-120, -140), w=28)), ink(disc(-36, 50, 24), disc(36, 50, 24), poly([(-12, 14), (12, 14), (0, 34)])), c="ink"))
