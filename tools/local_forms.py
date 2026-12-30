"""Letters that some languages draw their own way, reached through the language of the text (`locl`), and the slashed zero (`zero`).

  Romanian, Moldovan   ş ţ typed with a cedilla show the comma below that the languages use
  Catalan              the dot of l·l sits close between its letters (Sans only)
  Dutch                a stressed íj has an accent on both letters
  Turkish, Azeri       the optional fi join is left out, because it hides the dot that tells i from ı
  Bulgarian            в г д ж и й к л п т ц ш щ ю in the shapes that Bulgarian schools and print use. No Bulgarian reader has checked them

An app has to say which language the text is in (on a web page: lang="bg"). Everything else stays as it is.
Imported by features.py, after its own alternates; gsub_fea() there adds the code from fea().
"""
import copy
import accents
import glyphs
from accents import name_of
from glyphs import G, S, m, mirror_x, ring, rotate180

LIKE = {}                                    # new glyph -> the glyph whose kerning it shares
SANS_ONLY = {"zero.slash", "zero.slash.tnum", "periodcentered.cat", "periodcentered.catcap"}      # Mono has a slashed zero and one width already
CEDILLA = {"Scedilla": name_of(0x218), "scedilla": name_of(0x219), name_of(0x162): name_of(0x21A), name_of(0x163): name_of(0x21B)}
AS_M = {"uni0442.bg", "uni0448.bg", "uni0449.bg"}                  # drawn from m, so Mono shapes them like its m


def _add(name, fn, like):
    G[name] = (None, fn); accents.SPECIAL.add(name); LIKE[name] = like


def _slashed(P):
    """The plain zero of Sans with a short slash inside, which stays clear of the ring."""
    q = copy.copy(P); q.__dict__.update(zero="plain"); st, a, b0 = G["zero"][1](q)
    x0, _, x1, _ = accents._bounds(st); c = (x0 + x1) / 2; r = (x1 - x0) / 2; b = max(0, P.W - 72)
    lw = 0.85 - 0.45 * b / P.W                       # share of the letter's stroke: a lighter slash leaves more air
    dy = P.cap * (0.15 - 0.0004 * b)
    h = max(8, min(r * 0.31, (r - P.W / 2) * 0.93 - P.W * lw * 0.52 - 54))      # 50 units clear of the ring at every weight, in Narrow too: the ring's inner edge decides how far the slash leans
    bar = S(c - h, P.cap / 2 - dy).L(c + h, P.cap / 2 + dy); bar.wf = lw
    return st + [bar], a, b0


_add("zero.slash", _slashed, "zero")
G["zero.slash.tnum"] = (None, _slashed)


# ---------------------------------------------------------------- Bulgarian
def _letter(ch):
    return lambda P: G[ch][1](P)


def _tail(P, x):
    return S(x, P.w).L(x + P.nw * 0.16, P.w).L(x + P.nw * 0.16, P.desc * 0.40)


def _ve(P):
    """в: a tall upright with a small open loop over a round bowl."""
    k = m(P); w = P.nw; ym = P.xh * 0.56
    up = S(0, k["B"]).L(0, k["A"] - w * 0.36).arc(w * 0.40, k["A"] - w * 0.36, w * 0.40, w * 0.36, 180, 0, P.n)
    up.C(w * 0.80, ym + P.xh * 0.22, w * 0.66, ym, w * 0.36, ym)
    low = S(w * 0.36, ym).L(w * 0.46, ym).arc(w * 0.46, (ym + k["B"]) / 2 - P.ov / 2, w * 0.54, (ym - k["B"] + P.ov) / 2, 90, -90, P.n).L(0, k["B"])
    return [up, low], "S", "R"


def _ghe(P):
    return mirror_x(G["s"][1](P)[0], P.nw * 0.43), "O", "O"


def _zhe(P):
    """ж with a tall upright."""
    st, a, b = G["uni0436"][1](P); x = st[0].p.getPoint(0).x()
    return [S(x, P.w).L(x, P.asc - P.w)] + st[1:], a, b


def _el(P):
    k = m(P); w = P.nw * 1.06
    return [S(0, k["B"]).L(w / 2, k["X"]).L(w, k["B"])], "D", "D"


def _sha(P):
    return rotate180(G["m"][1](P)[0], P.nw * 0.8, P.xh / 2), "S", "S"


def _yu(P):
    """ю with a tall upright."""
    k = m(P); rx = P.nw * 0.50; x0 = P.nw * 0.34
    return [S(0, k["B"]).L(0, k["A"]), S(0, k["cy"]).L(x0, k["cy"]), ring(x0 + rx, k["cy"], rx, k["ry"], P.n)], "S", "R"


BULGARIAN = {"в": (_ve, "b"), "г": (_ghe, "s"), "д": (_letter("g"), "g"), "ж": (_zhe, "x"), "и": (_letter("u"), "u"), "к": (_letter("k"), "k"),
             "л": (_el, "v"), "п": (_letter("n"), "n"), "т": (_letter("m"), "m"), "ш": (_sha, "u"), "ю": (_yu, "b"),
             "ц": (lambda P: (G["u"][1](P)[0] + [_tail(P, P.nw)], "S", "S"), "u"),
             "щ": (lambda P: (_sha(P)[0] + [_tail(P, P.nw * 1.6)], "S", "S"), "u")}
for _c, (_fn, _like) in BULGARIAN.items():
    _add(f"{name_of(ord(_c))}.bg", _fn, _like)
for _u, _mark in ((0x439, 0x306), (0x45D, 0x300)):                 # й ѝ
    _n = f"{name_of(_u)}.bg"
    G[_n] = (None, accents._make(_u, "uni0438.bg", [_mark], "и")); accents.COMPOSITE[_n] = "uni0438.bg"
BG = [name_of(ord(c)) for c in BULGARIAN] + [name_of(0x439), name_of(0x45D)]

# ---------------------------------------------------------------- Dutch and Catalan
_add("uni0237.acute", accents._make(0x135, "j", [0x301], "j"), "j")
_add("J.acute", accents._make(0x134, "J", [0x301], "J"), "J")
G["periodcentered.cat"] = (None, G["periodcentered"][1])
G["periodcentered.catcap"] = (None, lambda P: (accents._shift(G["periodcentered"][1](P)[0], 0, (P.cap - P.xh) / 2 + P.xh * 0.02), "S", "S"))


def fit(metrics):
    """Widths that don't come from the optical spacing: the Catalan dots stand close between their letters."""
    w = metrics["periodcentered"][2]
    metrics["periodcentered.cat"], metrics["periodcentered.catcap"] = (round(w + 25), 0, w), (round(w + 32), 20, w)


def languages(have, joins):
    """Script and language lines for the top of the feature code. joins: the font has the optional fi join."""
    latin = [t for t, need in (("ROM", "uni0219" in have), ("MOL", "uni0219" in have), ("CAT", "periodcentered.cat" in have),
                               ("NLD", "uni0237.acute" in have), ("TRK", joins), ("AZE", joins)) if need]
    return [f"languagesystem latn {t};" for t in latin], ["languagesystem cyrl BGR;"] if "uni0432.bg" in have else []


def fea(have):
    """The `locl` and `zero` features, for the glyphs that a font has."""
    L, latin, cyrillic = [], [], []

    def lookup(name, rules):
        L.append(f"lookup {name} {{ {' '.join(rules)} }} {name};")
    if {*CEDILLA, *CEDILLA.values()} <= have:
        lookup("ROMANIAN", [f"sub {a} by {b};" for a, b in CEDILLA.items()])
        latin += ["language ROM; lookup ROMANIAN;", "language MOL; lookup ROMANIAN;"]
    if {"periodcentered.cat", "periodcentered.catcap", "l", "L"} <= have:
        lookup("DOT", ["sub periodcentered by periodcentered.cat;"]); lookup("DOT_CAPITAL", ["sub periodcentered by periodcentered.catcap;"])
        lookup("CATALAN", ["sub l periodcentered' lookup DOT l;", "sub L periodcentered' lookup DOT_CAPITAL L;"])
        latin.append("language CAT; lookup CATALAN;")
    if {"uni0237.acute", "J.acute", "iacute", "Iacute", "j", "J"} <= have:
        lookup("J_ACUTE", ["sub j by uni0237.acute;", "sub J by J.acute;"])
        lookup("DUTCH", ["sub iacute j' lookup J_ACUTE;", "sub Iacute J' lookup J_ACUTE;"])
        latin.append("language NLD; lookup DUTCH;")
    if {f"{n}.bg" for n in BG} | set(BG) <= have:
        lookup("BULGARIAN", [f"sub {n} by {n}.bg;" for n in BG]); cyrillic.append("language BGR; lookup BULGARIAN;")
    if latin or cyrillic:
        L += ["feature locl {", *(["  script latn;", *("  " + x for x in latin)] if latin else []),
              *(["  script cyrl;", *("  " + x for x in cyrillic)] if cyrillic else []), "} locl;"]
    if SANS_ONLY <= have:
        L.append("feature zero { sub zero by zero.slash; sub zero.tnum by zero.slash.tnum; } zero;")
    return L
