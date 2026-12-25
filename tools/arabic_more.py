"""Arabic, everything that is not a joining letter: vowel and recitation marks, digits, punctuation, phrase signs, ready-made pairs,
mathematical letters, Rumi numbers and crown letters. Adds to LETTERS and MARKS of script_arabic.py."""
from fontTools import unicodedata as ud
from skeleton import S, Dot, ring
import arabic_signs as sg
from arabic_signs import SIGNS, centred, digit, dot_r, dots, e, ink, letter, pitch, put, small, sw, thin, wave, word
from arabic_shapes import K, light

NOT_SEEN = {0x10EF9, *range(0x10ED9, 0x10EEF), 0x10ED0}   # drawn from the name alone: no picture was available (docs/overseas-scripts.md)


def flip(st, x=False, y=False):
    import skia
    m = skia.Matrix(); m.setScale(-1 if x else 1, -1 if y else 1); out = []
    for s in st:
        if isinstance(s, Dot):
            out.append(Dot(-s.x if x else s.x, -s.y if y else s.y, s.r))
        else:
            s.p.transform(m); out.append(s)
    return out


def stack(k, *parts, gap=0.075):
    """Signs on top of one another, the first at the bottom."""
    out, y = [], 0.0
    for st in parts:
        st = put(k, centred(k, st), 0, y); out += st; y = ink(k, st)[3] + k.P.xh * gap
    return out


def beside(k, *parts, gap=0.075):
    """Signs side by side, the first on the right, all standing on 0."""
    out, x = [], 0.0
    for st in parts:
        st = put(k, st, 0, 0); b = ink(k, st); st = sg._shift(st, x - b[2], 0); out += st; x -= b[2] - b[0] + k.P.xh * gap
    return centred(k, out)


# ---------------------------------------------------------------- marks
def w_(text, f=0.42): return lambda k: small(k, text, f)
def sig(n): return SIGNS[n]
def closed(*p):
    """A closed shape with straight sides. It starts in the middle of a side, so that every corner is a joint and no side is drawn twice."""
    x, y = (p[0][0] + p[-1][0]) / 2, (p[0][1] + p[-1][1]) / 2; s = S(x, y)
    for q in (*p, (x, y)):
        s.L(*q)
    return s
def box(k, a, h): return thin(k, [closed((-a, h), (a, h), (a, 0), (-a, 0))])
def diamond(k): a = 15 * e(k) + 0.25 * k.more; return thin(k, [closed((-a, a), (0, 2 * a), (a, a), (0, 0))], 0.8)
def circle(k, r=20): r = r * e(k) + 0.2 * k.more; return thin(k, [ring(0, r, r, r)])
def big_dot(k): return [Dot(0, 0, dot_r(k) * 1.25)]
def curl(k): a = 16 * e(k) + 0.2 * k.more; return thin(k, [S(-a, a * 0.2).C(-a * 1.25, -a * 0.9, -a * 0.2, -a * 0.9, 0, 0).C(a * 0.2, a * 0.9, a * 1.25, a * 0.9, a, -a * 0.2)])
def two(f, d=1.0): return lambda k: sg_pair(k, f, d)
def sg_pair(k, f, d): return f(k) + sg._shift(f(k), 0, (sw(k) + k.P.xh * 0.075) * d)
def side2(f): return lambda k: beside(k, f(k), f(k), gap=0.05)
def loop(k): r = 9 * e(k) + 0.2 * k.more; return thin(k, [ring(0, r, r * 1.1, r), S(r * 0.8, r * 0.45).C(r * 1.2, r * 0.1, r * 1.7, r * 0.1, r * 2.1, r * 0.4), S(r * 0.8, r * 1.55).C(r * 1.2, r * 1.9, r * 1.7, r * 1.9, r * 2.1, r * 1.6)])
def head(k, right, turn=0): a = 24 * e(k) + 0.15 * k.more; f = 1 if right else -1; return thin(k, [S(f * a * 0.42, a).L(f * a * 0.5, 0).L(-f * a * 0.5, -a * 0.02)])
def ne(k): a = 20 * e(k) + 0.15 * k.more; return thin(k, [S(-a, a).L(a, a).L(a, -a)])
def sw_(k): a = 20 * e(k) + 0.15 * k.more; return thin(k, [S(a, -a).L(-a, -a).L(-a, a)])
def swords(k): a = 24 * e(k) + 0.25 * k.more; return thin(k, [S(-a, 0).L(-a * 0.35, a * 0.75).L(a * 0.35, a * 0.12).L(a, a * 0.87)])
def dotted(f, below=False): return lambda k: stack(k, f(k), dots(k, [(0, 0)])) if not below else stack(k, dots(k, [(0, 0)]), f(k))
def crown(k): a = 26 * e(k) + 0.2 * k.more; return thin(k, [S(-a, a * 0.55).C(-a * 0.9, 0, -a * 0.3, 0, 0, a * 1.0), S(0, a * 1.0).C(a * 0.3, 0, a * 0.9, 0, a, a * 0.55)])
def bars(k): a = 9 * e(k) + 0.3 * k.more; return thin(k, [S(-a, 0).L(-a, 24 * e(k)), S(a, 0).L(a, 24 * e(k))])
def percent_fatha(k): return stack(k, dots(k, [(-0.5, 0)]), SIGNS["fatha"](k), dots(k, [(0.5, 0)]), gap=0.05)
def ghunna(k): a = 17 * e(k) + 0.2 * k.more; return thin(k, [S(-a, a).C(-a, -a * 0.35, a, -a * 0.35, a, a)])
def half(k): a = k.u * 0.17; return thin(k, [wave(k, a, 9 * e(k))])
def waajib(k): return thin(k, [S(-k.u * 0.30, -20 * e(k)).L(-k.u * 0.36, 0).C(-k.u * 0.20, 10 * e(k), k.u * 0.05, 9 * e(k), k.u * 0.36, 11 * e(k))])
def mokhassas(k): h = 38 * e(k); return thin(k, [S(0, h).L(0, 0).C(k.u * 0.03, h * 0.45, k.u * 0.12, h * 0.55, k.u * 0.30, h * 0.60)])


J = "\u200D"
TOP = {0x610: w_("ص"), 0x611: w_("ع"), 0x612: w_("رح"), 0x613: w_("رض"), 0x614: w_("س"), 0x615: SIGNS["small tah"], 0x616: w_("الے", 0.36), 0x617: w_("ز"), 0x618: lambda k: thin(k, [sg.bar(k, k.u * 0.13, 5 * e(k))]),
       0x619: w_("و", 0.34), 0x657: lambda k: flip(SIGNS["damma"](k), True, True), 0x658: ghunna, 0x659: lambda k: thin(k, [sg.bar(k, k.u * 0.22, 0)]), 0x65A: SIGNS["small v"], 0x65B: SIGNS["small v turned"],
       0x65D: lambda k: flip(SIGNS["damma"](k), True), 0x65E: percent_fatha, 0x6D6: w_("صلے", 0.36), 0x6D7: w_("قلے", 0.36), 0x6D8: w_("م" + J, 0.46), 0x6D9: w_("لا", 0.36), 0x6DA: w_("ج"),
       0x6DB: lambda k: dots(k, [(-.5, 0), (.5, 0), (0, .87)]), 0x6DC: w_("س", 0.40), 0x6DF: lambda k: circle(k, 14), 0x6E0: lambda k: box(k, 9 * e(k) + 0.25 * k.more, 30 * e(k)), 0x6E1: w_("ح" + J, 0.44),
       0x6E2: w_("م", 0.46), 0x6E4: half, 0x6E7: w_("ے", 0.36), 0x6E8: w_("ن"), 0x6EB: diamond, 0x6EC: big_dot, 0x897: swords, 0x898: w_("الجزء", 0.34), 0x89C: waajib, 0x89D: mokhassas,
       0x89E: lambda k: sg_pair(k, SIGNS["madda"], 1.3), 0x89F: lambda k: stack(k, SIGNS["madda"](k), half(k), gap=0.05), 0x8CA: w_("ی", 0.36), 0x8CB: lambda k: stack(k, dots(k, [(-.5, 0), (.5, 0)]), small(k, "ے", 0.36)),
       0x8CC: w_("ص" + J, 0.44), 0x8CD: w_("ظ", 0.40), 0x8CE: big_dot, 0x8D4: w_("الربع", 0.34), 0x8D5: w_("ص", 0.40), 0x8D6: w_("ع", 0.44), 0x8D7: w_("ق", 0.40), 0x8D8: lambda k: stack(k, SIGNS["fatha"](k), small(k, "ن", 0.40)),
       0x8DA: w_("الثلثة", 0.34), 0x8DB: w_("السجدة", 0.32), 0x8DC: w_("النصف", 0.32), 0x8DD: w_("سكتة", 0.34), 0x8DE: w_("قف", 0.38), 0x8DF: w_("وقفة", 0.36), 0x8E0: lambda k: note(k, 0.44), 0x8E1: w_("ص" + J, 0.48),
       0x8E4: curl, 0x8E5: lambda k: SIGNS["damma"](k) + sg._shift(thin(k, [S(0, 0).C(8 * e(k), -4 * e(k), 14 * e(k), 0, 12 * e(k), 8 * e(k))]), 2 * e(k), 4 * e(k)), 0x8E7: two(curl, 1.25), 0x8E8: side2(SIGNS["damma"]), 0x8EA: lambda k: dots(k, [(0, 0)]),
       0x8EB: lambda k: dots(k, [(-.5, 0), (.5, 0)]), 0x8EC: loop, 0x8F0: lambda k: SIGNS["fatha"](k) + sg._shift(SIGNS["fatha"](k), -k.u * 0.16, sw(k) + k.P.xh * 0.06), 0x8F1: side2(SIGNS["damma"]), 0x8F3: w_("و", 0.44),
       0x8F4: lambda k: SIGNS["fatha"](k) + centred(k, sg._shift(SIGNS["ring"](k), 0, -8 * e(k))), 0x8F5: dotted(SIGNS["fatha"]), 0x8F7: lambda k: head(k, False), 0x8F8: lambda k: head(k, True), 0x8FB: two(lambda k: head(k, True), 1.6),
       0x8FC: lambda k: beside(k, sg_pair(k, lambda q: head(q, True), 1.6), dots(k, [(0, 0)])), 0x8FD: lambda k: beside(k, head(k, True), dots(k, [(0, 0)])), 0x8FE: lambda k: beside(k, SIGNS["damma"](k), dots(k, [(0, 0)])),
       0x8FF: lambda k: thin(k, [S(-12 * e(k), 30 * e(k)).C(14 * e(k), 28 * e(k), 14 * e(k), 2 * e(k), -12 * e(k), 0)]), 0x10ECB: ne, 0x10ECE: lambda k: circle(k, 10), 0x10ECF: circle,
       0x10EF3: lambda k: stack(k, small(k, "ن", 0.40), SIGNS["fatha"](k)), 0x10EF5: lambda k: stack(k, small(k, "ن", 0.40), SIGNS["damma"](k)), 0x10EF7: w_("ه" + J, 0.44), 0x10EF8: w_("كبر", 0.36), 0x10EF9: crown}
BOT = {0x61A: TOP[0x618], 0x65C: lambda k: dots(k, [(0, 0)]), 0x65F: SIGNS["wavy hamza"], 0x6E3: TOP[0x6DC], 0x6EA: diamond, 0x6ED: TOP[0x6E2], 0x899: w_("اشمام", 0.34), 0x89A: w_("امالة", 0.34), 0x89B: w_("تسهيل", 0.34), 0x8CF: big_dot,
       0x8D0: SIGNS["ring"], 0x8D1: circle, 0x8D2: lambda k: circle(k, 24) + [Dot(0, 24 * e(k) + 0.2 * k.more, 9 * e(k))], 0x8D3: TOP[0x8F3], 0x8D9: TOP[0x8D8], 0x8E3: TOP[0x657], 0x8E6: curl, 0x8E9: two(curl, 1.25), 0x8ED: TOP[0x8EA], 0x8EE: TOP[0x8EB],
       0x8EF: loop, 0x8F2: TOP[0x8F0], 0x8F6: dotted(SIGNS["fatha"], True), 0x8F9: TOP[0x8F7], 0x8FA: TOP[0x8F8], 0x10ECC: ne, 0x10ECD: sw_, 0x10EF0: TOP[0x6E0], 0x10EF1: lambda k: box(k, 13 * e(k) + 0.2 * k.more, 26 * e(k) + 0.4 * k.more),
       0x10EF2: lambda k: [S(-14 * e(k), 14 * e(k)).L(14 * e(k), 14 * e(k)), S(-14 * e(k), 0).L(14 * e(k), 0), S(-14 * e(k), 7 * e(k)).L(14 * e(k), 7 * e(k))], 0x10EF4: TOP[0x10EF3], 0x10EF6: TOP[0x10EF5], 0x10EFA: bars, 0x10EFB: TOP[0x6E8],
       0x10EFD: TOP[0x8DD], 0x10EFE: w_("قصر", 0.36), 0x10EFF: w_("مد", 0.38)}


# ---------------------------------------------------------------- signs that stand alone. A function takes K and returns strokes on the line.
def note(k, f=None):
    r = k.r * 0.9; st = [ring(r, k.b + r, r, r), S(r, k.b).L(r + k.u * 1.1, k.b)]
    return st if f is None else mini(k, note, f)


def mini(k, fn, f):
    from glyphs import P
    from script_parts import scaled
    q = K(P(**dict(k.P.__dict__, W=min(132, sw(k) / f)))); return thin(k, scaled(fn(q), f, 0, 0))


def long_base(k, st, n=1.2): x = ink(k, st)[0] + k.w; return st + [S(x, k.b).L(x - k.u * n, k.b)]


def root(k, d):
    A = k.A; u = k.u; s = [S(0, A).L(u * 0.16, A).L(u * 0.62, k.b).L(u * 0.98, A * 0.62)]
    q = put(k, mini(k, lambda q: digit(q, d), 0.52), u * 0.96, A * 0.62); b = ink(k, q)
    return s + sg._shift(q, u * 0.44 - b[0] + k.more * 0.3, k.P.xh * 0.10)


def percent(k, n=1):
    A = k.A; u = k.u * 0.95; r = dot_r(k) * 1.1; d = 2 * r + 34
    s = S(0, k.b).L(u * 0.75, A); s.wf = light(k) * 1.1
    return [s, Dot(u * 0.08, A - r * 0.8, r)] + [Dot(u * 0.74 + i * d, r, r) for i in range(n)]


def hollow_star(k):
    """Two squares turned against each other, with a ring in the middle: the rub el hizb."""
    c = k.P.cap / 2; a = c * 1.02; q = a * 0.7071; o = []
    for p in ([(q, q), (-q, q), (-q, -q), (q, -q)], [(a, 0), (0, a), (-a, 0), (0, -a)]):
        s = closed(*((x, y + c) for x, y in p))
        o.append(s)
    return thin(k, o + [ring(0, c, a * 0.24, a * 0.24)], 1.0)


def ayah(k, spikes=0):
    c = k.P.cap / 2; r = c * 1.05; st = [ring(0, c, r, r)]
    for x, y in ((0, 1), (1, 0), (0, -1), (-1, 0))[:4]:
        st.append(Dot(x * r, c + y * r, k.w * 1.5) if not spikes else ring(x * r * 1.16, c + y * r * 1.16, r * 0.16, r * 0.16))
    return st


def mihrab(k):
    a = k.u * 0.52 + k.more * 0.4; h = k.P.cap * 0.62; t = k.P.cap - k.w
    return [S(-a, k.b).L(-a, h).C(-a, h + (t - h) * 0.6, -a * 0.5, t - (t - h) * 0.15, 0, t).C(a * 0.5, t - (t - h) * 0.15, a, h + (t - h) * 0.6, a, h).L(a, k.b), S(-a * 1.25, k.b).L(a * 1.25, k.b), S(0, k.b).L(0, h * 0.86)]


def paren(k, f):
    c = k.P.cap * 0.45; h = k.P.cap * 0.72; w = k.u * 0.42; g = k.P.xh * 0.13; st = []
    for s in (1, -1):
        p = S(w * 0.9, c + s * h).C(w * 0.25, c + s * h * 0.75, 0, c + s * h * 0.5, 0, c + s * (g + k.w * 0.4)); st.append(p)
    a = g * 0.75; st.append(closed((-a, c), (0, c + a), (a, c), (0, c - a))); st[-1].wf = 0.62
    return st if f > 0 else flip(st, True)


def comma(k, up=False): r = dot_r(k) * 1.12; return [Dot(0, r, r), S(r * 0.02 - r + k.w, r).C(-r + k.w, r + 12 * e(k), 2 * e(k), 26 * e(k), 12 * e(k), 30 * e(k))]


def question(k):
    from skeleton import S as _S
    t = k.P.cap - k.w; a = k.u * 0.40; y = t - a * 0.95; r = dot_r(k) * 1.12
    return [_S(a, y + a * 0.30).C(a * 0.95, t, a * 0.4, t, 0, t).C(-a * 0.75, t, -a * 1.05, y + a * 0.45, -a * 0.9, y).C(-a * 0.7, y - a * 0.55, 0, y - a * 0.6, 0, 2 * r + k.w + 44), Dot(0, r, r)]


def text_end(k):
    t = k.P.cap - k.w; u = k.u
    return [S(u * 0.20, t * 0.62).C(u * 0.36, t * 0.85, u * 0.20, t, 0, t).C(-u * 0.26, t, -u * 0.34, t * 0.74, -u * 0.10, t * 0.56).C(u * 0.10, t * 0.42, u * 0.02, k.b, u * 0.24, k.b).C(u * 0.38, k.b, u * 0.46, k.b + 30, u * 0.44, k.b + 110)]


def ticks(k, x): y = -k.P.xh * 0.10; return [S(x + s * (k.u * 0.09 + k.more * 0.3), y).L(x + s * (k.u * 0.09 + k.more * 0.3), y - k.P.xh * 0.18) for s in (-1, 1)]
def raised(k, n, y=None): return put(k, SIGNS[n](k), 0, k.P.xh * 0.75 if y is None else y, y is None)
def plain(k, u, r=False, l=False): return letter(k, u, r, l)[1]


def afghani(k):
    rr = k.r * 1.05; u = k.u; b = k.b + k.P.xh * 0.10; cy = b + rr * 1.35
    return [ring(0, cy, rr, rr), S(rr, cy).C(rr, b + rr * 0.3, rr * 0.7, b, rr * 0.2, b).L(-u * 0.42, b), Dot(0, cy + rr + k.w + 56 + dot_r(k), dot_r(k)), S(0, -k.P.xh * 0.14).L(0, -k.P.xh * 0.36)]


def misra(k):
    st = plain(k, 0x639); b = ink(k, st); r = k.r * 0.75
    return st + [ring(b[2] - r * 1.6, k.DD + r, r, r)]


def sindhi_and(k): st = plain(k, 0x621); return st + ticks(k, k.u * 0.28)
def sindhi_in(k): st = plain(k, 0x645, False, True); return st + ticks(k, k.u * 0.30 + k.r)


def verse(k): return note(k)
def sanah(k):
    d = k.u * 0.36 + k.more * 0.5; t = k.h * 0.8; x = 3 * d
    return [S(0, t).L(0, k.b), S(d, t).L(d, k.b), S(2 * d, t).L(2 * d, k.b), S(0, k.b).L(x + k.u * 1.0, k.b).L(x + k.u * 1.16, k.b - k.P.xh * 0.10)]


ALONE = {0x600: lambda k: long_base(k, plain(k, 0x639, False, True)), 0x601: sanah, 0x602: verse, 0x603: lambda k: long_base(k, plain(k, 0x635, False, True)), 0x604: lambda k: long_base(k, word(k, "سم" + J), 0.9),
         0x605: lambda k: put(k, SIGNS["madda"](k), 0, k.A), 0x606: lambda k: root(k, "3"), 0x607: lambda k: root(k, "4"), 0x608: lambda k: word(k, "ٮٯ"), 0x609: lambda k: percent(k, 2), 0x60A: lambda k: percent(k, 3),
         0x60B: afghani, 0x60C: comma, 0x60D: lambda k: thin(k, [S(0, 0).C(k.u * 0.10, k.A * 0.25, k.u * 0.24, k.A * 0.45, k.u * 0.42, k.A * 0.55)], 1.2), 0x60E: lambda k: note(k), 0x60F: misra,
         0x61B: lambda k: comma_over(k), 0x61D: text_end, 0x61E: lambda k: put(k, SIGNS["3 dots"](k), 0, 0), 0x61F: question, 0x66A: percent, 0x66B: lambda k: mini(k, lambda q: plain(q, 0x631), 0.62),
         0x66C: lambda k: put(k, flip(comma(k), True, True), 0, k.P.xh * 0.12), 0x66D: lambda k: star5(k), 0x674: lambda k: put(k, SIGNS["hamza"](k), 0, k.P.xh * 0.72), 0x6D4: lambda k: [S(0, k.b).L(k.u * 0.24, k.b)],
         0x6DD: ayah, 0x6DE: hollow_star, 0x6E5: lambda k: small(k, "و", 0.52), 0x6E6: lambda k: small(k, "ے", 0.46), 0x6E9: mihrab, 0x6FD: sindhi_and, 0x6FE: sindhi_in, 0x887: lambda k: [Dot(0, dot_r(k), dot_r(k))],
         0x888: lambda k: [Dot(0, k.P.xh * 0.62, dot_r(k))], 0x890: lambda k: put(k, small(k, "ح" + J, 0.56), 0, k.A * 0.95), 0x891: lambda k: put(k, small(k, "ص" + J, 0.56), 0, k.A * 0.95), 0x8AD: lambda k: [S(0, k.b).L(0, k.b - k.P.xh * 0.42)],
         0x8C9: lambda k: small(k, "ی", 0.50), 0x8E2: lambda k: ayah(k, 1), 0x10EC5: lambda k: stack(k, dots(k, [(-.5, 0), (.5, 0)]), small(k, "ے", 0.46)), 0x10EC9: lambda k: thin(k, [sg.bar(k)]), 0x10ECA: lambda k: small(k, "ح" + J, 0.48),
         0x10ED0: lambda k: ayah(k, 0) + [Dot(0, k.P.cap / 2, k.w * 1.6)], 0xFD3E: lambda k: paren(k, 1), 0xFD3F: lambda k: paren(k, -1)}


def comma_over(k): r = dot_r(k) * 1.12; return [Dot(0, r, r)] + sg._shift(comma(k), 0, 2 * r + 52)


def star5(k):
    import math
    a = k.P.xh * 0.26; c = k.P.cap * 0.66
    return thin(k, [S(0, c).L(a * math.cos(math.radians(90 + 72 * i)), c + a * math.sin(math.radians(90 + 72 * i))) for i in range(5)], 1.2)


for _i, (_n, _up) in enumerate((("dot", 1), ("dot", 0), ("2 dots", 1), ("2 dots", 0), ("3 dots", 1), ("3 dots", 0), ("3 dots down", 1), ("3 dots down", 0), ("4 dots", 1), ("4 dots", 0), ("bars", 0), ("2 dots upright", 1), ("2 dots upright", 0),
                                ("ring", 1), ("small tah", 1), ("small tah", 0), ("wasla", 1))):
    ALONE[0xFBB2 + _i] = lambda k, n=_n, up=_up: put(k, bars(k) if n == "bars" else SIGNS[n](k), 0, k.P.xh * 0.66 if up else -k.P.xh * 0.06, bool(up))

# Phrases said after a name, and other words set as one sign: written with our own letters, on two or three lines
PHRASES = {0xFBC3: "جل|وعلا", 0xFBC4: "دامت|بركاتهم", 0xFBC5: "رحمة الله|تعالى عليه", 0xFBC6: "رحمة الله|عليهم", 0xFBC7: "رحمة الله|عليهما", 0xFBC8: "رحمهم الله|تعالى", 0xFBC9: "رحمهما|الله", 0xFBCA: "رحمهما الله|تعالى",
           0xFBCB: "رضي الله|تعالى عنهم", 0xFBCC: "حفظه|الله", 0xFBCD: "حفظه الله|تعالى", 0xFBCE: "حفظهم الله|تعالى", 0xFBCF: "حفظهما الله|تعالى", 0xFBD0: "صلى الله|تعالى عليه|وسلم", 0xFBD1: "عجل الله|فرجه الشريف", 0xFBD2: "عليه|الرحمة",
           0xFD40: "رحمه|الله", 0xFD41: "رضي الله|عنه", 0xFD42: "رضي الله|عنها", 0xFD43: "رضي الله|عنهم", 0xFD44: "رضي الله|عنهما", 0xFD45: "رضي الله|عنهن", 0xFD46: "صلى الله|عليه وآله", 0xFD47: "عليه|السلام", 0xFD48: "عليهم|السلام",
           0xFD49: "عليهما|السلام", 0xFD4A: "عليه الصلاة|والسلام", 0xFD4B: "قدس|سره", 0xFD4C: "صلى الله|عليه وآله|وسلم", 0xFD4D: "عليها|السلام", 0xFD4E: "تبارك|وتعالى", 0xFD4F: "رحمهم|الله", 0xFD90: "رحمة الله|عليه", 0xFD91: "رحمة الله|عليها",
           0xFDC8: "رحمه الله|تعالى", 0xFDC9: "رضي الله|تعالى عنه", 0xFDCA: "رضي الله|تعالى عنها", 0xFDCB: "رضي الله|تعالى عنهما", 0xFDCC: "صلى الله|عليه وعلى|آله وسلم", 0xFDCD: "عجل الله|تعالى فرجه|الشريف", 0xFDCE: "كرم الله|وجهه",
           0xFDCF: "سلامه|علينا", 0xFDF0: "صلے", 0xFDF1: "قلے", 0xFDF2: "الله", 0xFDF3: "اكبر", 0xFDF4: "محمد", 0xFDF5: "صلعم", 0xFDF6: "رسول", 0xFDF7: "عليه", 0xFDF8: "وسلم", 0xFDF9: "صلى", 0xFDFA: "صلى الله|عليه وسلم", 0xFDFB: "جل|جلاله",
           0xFDFC: "ریال", 0xFDFD: "بسم الله الرحمن الرحيم", 0xFDFE: "سبحانه|وتعالى", 0xFDFF: "عز|وجل", 0x10ED1: "عليها الصلاة|والسلام", 0x10ED2: "عليهم الصلاة|والسلام", 0x10ED3: "عليهما الصلاة|والسلام", 0x10ED4: "قدس الله|سره", 0x10ED5: "قدس|سرهم",
           0x10ED6: "قدس|سرهما", 0x10ED7: "قدست|أسرارهم", 0x10ED8: "نور الله|مرقده"}


def phrase(k, text):
    lines = text.split("|"); n = len(lines)
    if n == 1:
        return word(k, text)
    f = 0.50 if n == 2 else 0.37; out = []; t = f * (80 + 0.62 * k.more); step = (0.98 if n == 2 else 1.0) * f * 960
    for i, l in enumerate(lines):
        q = small(k, l, f, t); y = ink(k, q); out += sg._shift(q, 0, k.P.cap * 0.42 + ((n - 1) / 2 - i) * step - (y[1] + y[3]) / 2)
    return out


# Rumi numbers, used in old account books: h the height, u the width
def rumi(k):
    h, u, b = k.P.cap - k.W, k.u, k.b
    p = lambda x, y: (u * x, b + h * y)

    def path(x, y, *cs):
        s = S(*p(x, y))
        for c in cs:
            s.L(*p(*c)) if len(c) == 2 else s.C(*p(*c[:2]), *p(*c[2:4]), *p(*c[4:]))
        return s
    c = lambda x, y, r: ring(u * x, b + h * y, k.r * r, k.r * r)
    three = lambda dy=0.0, m=1.0: path(0.95, 0.42 * m + dy, (1.05, 0.62 * m + dy, 0.85, 0.72 * m + dy, 0.74, 0.58 * m + dy), (0.66, 0.44 * m + dy, 0.62, 0.30 * m + dy, 0.56, 0.24 * m + dy), (0.46, 0.44 * m + dy, 0.20, 0.60 * m + dy, 0.02, 0.40 * m + dy), (-0.06, 0.28 * m + dy, 0.02, 0.18 * m + dy, 0.12, 0.10 * m + dy))
    teeth = lambda y=0.72: path(0.0, y + 0.26, (0.02, y, 0.30, y, 0.38, y + 0.20), (0.44, y, 0.80, y, 0.84, y + 0.28))
    return {
        1: [path(0.52, 1.0, (0.52, 0.62, 0.52, 0.10, 0.24, 0.02)), c(0.22, 0.16, 0.62)], 2: [path(0.86, 1.0, (0.58, 0.94, 0.38, 0.80, 0.38, 0.66), (0.38, 0.52, 0.66, 0.50, 0.66, 0.26), (0.66, 0.02, 0.50, 0.0, 0.32, 0.0), (0.10, 0.0, 0.02, 0.10, 0.02, 0.32))],
        3: [three()], 4: [path(0.0, 0.0, (0.34, 0.50, 0.50, 0.78, 0.68, 0.74), (0.92, 0.68, 0.78, 0.46, 0.62, 0.24))], 5: [path(0.32, 1.0, (0.06, 0.56), (0.80, 0.70), (0.16, 0.0))], 6: [path(0.78, 0.94, (0.40, 0.66, 0.10, 0.36, 0.06, 0.12), (0.06, 0.02, 0.16, 0.0, 0.28, 0.02))],
        7: [path(0.0, 0.10, (0.72, 0.62), (0.92, 0.82, 0.66, 1.0, 0.44, 0.84), (0.34, 0.76, 0.30, 0.66, 0.26, 0.60))], 8: [path(0.42, 1.0, (0.20, 0.52), (0.60, 0.84, 0.92, 0.60, 0.80, 0.34), (0.70, 0.14, 0.40, 0.12, 0.10, 0.24)), path(0.10, 0.24, (0.0, 0.0))],
        9: [path(0.98, 0.98, (0.70, 0.84, 0.46, 0.72, 0.46, 0.54), (0.46, 0.38, 0.62, 0.30, 0.56, 0.14), (0.48, -0.04, 0.04, -0.06, 0.02, 0.12), (0.02, 0.24, 0.20, 0.26, 0.16, 0.44))], 10: [path(0.56, 0.80, (0.30, 0.62, 0.06, 0.42, 0.06, 0.24), (0.06, 0.06, 0.34, 0.08, 0.66, 0.24))],
        20: [teeth()], 30: [path(0.86, 1.0, (0.86, 0.48, 0.80, 0.18, 0.58, 0.16), (0.34, 0.14, 0.26, 0.38, 0.12, 0.30), (0.0, 0.20, 0.04, 0.06, 0.14, 0.0))], 40: [teeth(0.76), path(0.0, 0.98, (0.36, 0.52), (0.76, 0.60)), path(0.36, 0.52, (0.10, 0.30, 0.16, -0.06, 0.44, -0.10), (0.56, -0.12, 0.66, -0.08, 0.72, -0.04))],
        50: [path(1.05, 0.94, (0.72, 0.46), (0.62, 0.70, 0.46, 0.92, 0.32, 0.76), (0.24, 0.62, 0.46, 0.40, 0.36, 0.22), (0.28, 0.08, 0.14, 0.04, 0.0, 0.04))], 60: [path(0.30, 0.58, (0.10, 0.70, 0.20, 0.98, 0.42, 1.0), (0.72, 1.0, 0.66, 0.62, 0.28, 0.58), (0.14, 0.50, 0.06, 0.36, 0.06, 0.24), (0.06, 0.02, 0.32, -0.04, 0.58, 0.06))],
        70: [c(0.3, 0.44, 1.05)], 80: [path(0.74, 1.0, (0.40, 0.76, 0.06, 0.46, 0.06, 0.22), (0.06, -0.02, 0.36, -0.02, 0.54, 0.14), (0.60, 0.20, 0.60, 0.20, 0.62, 0.22), (0.72, 0.0, 0.96, 0.10, 0.92, 0.28), (0.90, 0.36, 0.84, 0.42, 0.78, 0.46))],
        90: [path(0.44, 1.08, (0.44, 0.76)), c(0.60, 0.74, 0.62), path(0.10, 0.62, (0.62, 0.52), (0.24, 0.40, 0.18, 0.0, 0.62, -0.06))], 100: [path(0.12, 0.40, (0.60, 0.36, 0.86, 0.60, 0.66, 0.80), (0.42, 0.98, 0.06, 0.62, 0.10, 0.34), (0.12, 0.08, 0.36, 0.06, 0.62, 0.08))],
        200: [path(0.10, 1.0, (0.24, 0.84, 0.18, 0.70, 0.16, 0.60), (0.44, 0.78, 0.80, 0.70, 1.0, 0.52)), path(0.58, 0.58, (0.46, 0.30, 0.30, 0.12, 0.12, 0.0))], 300: [path(0.70, 0.98, (0.30, 0.74, 0.02, 0.44, 0.06, 0.20), (0.12, -0.04, 0.54, -0.02, 0.86, 0.12)), path(0.52, 0.62, (0.32, 0.50, 0.36, 0.30, 0.72, 0.36))],
        400: [path(0.0, 0.80, (0.20, 1.0, 0.36, 0.76, 0.78, 0.36), (0.10, 0.22), (0.60, 0.40, 0.86, 0.66, 0.92, 0.98))], 500: [path(0.52, 0.0, (0.34, 0.14, 0.24, 0.36, 0.30, 0.62), (0.34, 0.80, 0.56, 0.90, 0.72, 0.84)), c(0.26, 0.84, 0.72), c(0.66, 0.70, 0.78)],
        600: [path(0.24, 1.0, (0.14, 0.82, 0.22, 0.74, 0.40, 0.72), (0.70, 0.70, 0.88, 0.86, 1.0, 0.80)), path(0.60, 0.92, (0.0, 0.02)), path(1.0, 0.80, (0.42, 0.0))], 700: [path(0.36, 0.84, (0.0, 0.32), (0.96, 0.44)), path(0.54, 0.60, (0.14, 0.06), (1.10, 0.12))],
        800: [teeth(0.70), path(0.42, 0.52, (0.32, 0.28, 0.16, 0.12, 0.0, 0.0))], 900: [teeth(0.70), path(0.40, 0.50, (0.32, 0.30, 0.18, 0.12, 0.04, 0.04), (0.76, 0.22))],
        "1/2": [path(0.92, 0.76, (0.60, 0.64, 0.42, 0.54, 0.46, 0.38), (0.62, 0.22, 0.52, 0.0, 0.26, 0.0), (0.16, 0.0, 0.08, 0.04, 0.02, 0.10)), *[Dot(u * x, b + h * y, dot_r(k)) for x, y in ((0.10, 1.04), (0.42, 0.96), (0.16, 0.66))]], "1/4": [path(0.0, 0.0, (0.94, 1.06)), path(0.42, 0.0, (0.72, 0.42, 0.86, 0.62, 1.02, 0.54), (1.18, 0.44, 1.04, 0.30, 0.94, 0.16))],
        "1/3": [three(-0.04, 0.9), path(0.04, 0.66, (0.28, 0.84, 0.50, 0.94, 0.76, 0.98))], "2/3": [three(-0.10, 0.9), path(0.04, 0.60, (0.28, 0.76, 0.50, 0.86, 0.76, 0.90)), path(0.0, 0.84, (0.24, 1.02, 0.46, 1.10, 0.72, 1.14))]}


RUMI = [*range(1, 10), *range(10, 100, 10), *range(100, 1000, 100), "1/2", "1/4", "1/3", "2/3"]


# ---------------------------------------------------------------- mathematical letters
def end_of(k, u):
    """Where the letter's last curve ends, and to which side it can go on."""
    g, st = letter(k, u, False, False); shape = sg.LETTER[u][0]
    if shape in ("hah", "ain"):
        return st, g.st[-1].cur, 1
    s = min((s for s in g.st if not isinstance(s, Dot)), key=lambda s: s.cur[0])
    return st, s.cur, -1


def maths(name):
    kind, _, rest = name.partition(" "); kinds = ("INITIAL", "TAILED", "STRETCHED", "LOOPED", "DOUBLE-STRUCK")
    return (kind, rest) if kind in kinds else ("", name)


def math_letter(k, kind, u):
    if kind == "":
        return plain(k, u)
    if kind == "INITIAL":
        return plain(k, u, False, True)
    if kind == "STRETCHED":                                 # the line runs on and rises like an alef
        st = plain(k, u, False, True); c = k.c * 0.8; x = -k.u * 0.12
        return st + [S(0, k.b).L(x, k.b).arc(x, k.b + c, c, c, -90, -180).L(x - c, k.A)]
    if kind == "DOUBLE-STRUCK":
        d = k.w * 1.15 + 20; a, b = plain(k, u), plain(k, u); out = []
        for s in a:
            out.append(thin(k, [ring(s.x + d / 2, s.y - d / 2, s.r * 0.9, s.r * 0.9)], 0.62)[0] if isinstance(s, Dot) else s)
        out += [s for s in sg._shift(b, d, -d) if not isinstance(s, Dot)]
        for s in out:
            s.wf = min(s.wf, 0.5)
        return out
    st, (x, y), f = end_of(k, u); xh = k.P.xh
    if kind == "TAILED":
        return st + [S(x, y).C(x + f * k.u * 0.10, y + xh * 0.05, x + f * k.u * 0.22, y + xh * 0.05, x + f * k.u * 0.24, y - xh * 0.10).L(x + f * k.u * 0.24, y - xh * 0.24)]
    r = k.r * 0.82
    return st + [ring(x + f * r, y, r, r), S(x + f * r, y - r).L(x + f * r * 0.7, y - r - xh * 0.16)]


CROWNED = {n: u for n, u in zip("BEH PEH TEH THEH JEEM HAH KHAH SEEN SHEEN SAD DAD TAH ZAH AIN GHAIN FEH QAF KAF MEEM NOON HEH YEH".split(), (0x628, 0x67E, 0x62A, 0x62B, 0x62C, 0x62D, 0x62E, *range(0x633, 0x63B), 0x641, 0x642, 0x643, 0x645, 0x646, 0x647, 0x64A))}


def crowned(k, u):
    g, st = letter(k, u, False, False); q = crown(k)
    return st + put(k, centred(k, q), *g.top)


# ---------------------------------------------------------------- putting it all in
def register(m):
    """Fill LETTERS, MARKS and ALIAS of script_arabic.py (m)."""
    for u, f in TOP.items():
        m.mark(u, "top", f)
    for u, f in BOT.items():
        m.mark(u, "bot", f)
    m.mark(0x10EFC, "over", lambda k: thin(k, [S(0, 0).L(0, k.A * 0.9)]))

    def alone(u, fn): m.add(m.nm(u), u, m.free(fn))
    for u, f in ALONE.items():
        alone(u, f)
    for u, text in PHRASES.items():
        alone(u, lambda k, t=text: phrase(k, t))
    for i, n in enumerate(RUMI):
        alone(0x10E60 + i, lambda k, n=n: rumi(k)[n])
    for i in range(10):
        m.add(m.nm(0x660 + i), 0x660 + i, m.figure(str(i))); p = {4: "p4", 5: "p5", 6: "p6"}.get(i, str(i))
        m.ALIAS[0x6F0 + i] = m.nm(0x660 + i) if i not in (4, 5, 6) else None
        if i in (4, 5, 6):
            m.add(m.nm(0x6F0 + i), 0x6F0 + i, m.figure(p)); del m.ALIAS[0x6F0 + i]
    for i, u in enumerate(CROWNED.values()):
        alone(0x10ED9 + i, lambda k, u=u: crowned(k, u))
    for u in range(0x1EE00, 0x1EEF2):
        n = ud.name(chr(u), "")
        if not n:
            continue
        kind, _ = maths(n.replace("ARABIC MATHEMATICAL ", "")); d = ud.normalize("NFKC", chr(u))
        if u in (0x1EEF0, 0x1EEF1):
            alone(u, lambda k, t="محـــ" if u == 0x1EEF0 else "حـــد": word(k, t))
        elif kind == "" and ord(d) in sg.LETTER:
            m.ALIAS[u] = m.nm(ord(d))
        else:
            alone(u, lambda k, kind=kind, c=ord(d): math_letter(k, kind, c))
    for u, (t, hi) in {0x883: ("hamza", 0.10), 0x884: ("waw", 0)}.items():
        m.add(m.nm(u), u, m.on_line(t))
    m.add(m.nm(0x885), 0x885, m.on_line("2 dots")); m.add(m.nm(0xFE73), 0xFE73, m.tail)
    for u in (0x61C, 0x200C, 0x200D, 0x200E, 0x200F, 0xFEFF):
        m.EMPTY.append(u)
    ready_made(m)


def ready_made(m):
    """The old ready-made forms and pairs (FB50 to FDFB, FE70 to FEFC): one form of one letter shares its glyph; pairs are set as a word."""
    end = {"isolated": "", "final": ".fina", "medial": ".medi", "initial": ".init"}
    for u in (*range(0xFB50, 0xFDFC), *range(0xFE70, 0xFEFD)):
        d = ud.decomposition(chr(u))
        if not d.startswith("<") or m.nm(u) in m.LETTERS:
            continue
        kind, *codes = d.split(); kind = kind.strip("<>"); T = [int(c, 16) for c in codes]
        if len(T) == 1:
            m.ALIAS[u] = m.nm(T[0]) + end[kind]; continue
        marks = [c for c in T if m.nm(c) in m.MARKS]
        if T[0] in (0x20, 0x640) and len(marks) == len(T) - 1:
            m.add(m.nm(u), u, m.set_marks(marks, T[0] == 0x640)); continue
        text = (J if kind in ("final", "medial") else "") + "".join(map(chr, T)) + (J if kind in ("initial", "medial") else "")
        m.add(m.nm(u), u, m.ready(text))
