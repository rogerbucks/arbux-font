"""Musical notation (U+1D100-1D1EA), Unicode coverage batch 4: staves, clefs, notes, rests, signs, old and Kievan notation.

Solid shapes, upright in the italics too, because notation is not slanted. Their lines follow the weight (Roger, 2026-12-30). Drawn
round (0, 0), which lands on the middle of the capitals. Notes are drawn round the middle of their head instead, which sits
just above the baseline, so that stems, flags and articulation marks fit any head.

Text tools often split a note into head + stem + flag (Unicode's own rules do so). LIGATURES puts such a note together again.
Imported in glyphs.py after more_tiles.py.
"""
import more_marks as mm
from accents import _bounds, name_of
from more_alphabets import flow
from more_enclosed import DIGITS, line as text_line
from more_grid import UPRIGHT
from more_letters import B
from more_shapes import around, comma6, dia, dsc, shape, union
from skeleton import S
from solid import SAME, Area, disc, frozen, ink, inside, poly, rect, reference, ringed

SP = 146                                 # one staff space
THIN, LINE, BOLD = 26, 40, 84            # line widths
HEAD_Y = 62                              # height of a note head's middle
HEAD = 96                                # half the width of a note head


def music(uv, fn, y=None, **how):
    shape(uv, fn, y, **how)
    UPRIGHT.add(name_of(uv))


def note(uv, fn, half=HEAD, **how):
    """A sign that takes stems, flags and marks. half: from its left edge to the middle of the head."""
    music(uv, fn, lambda R: HEAD_Y, **how)
    mm.NOTES[name_of(uv)] = half


def mark(uv, cls, fn, y):
    """A combining sign, drawn round the middle of the note before it."""
    mm.mark(uv, cls, frozen(uv, lambda R: fn().move(0, y(R)), fit=False))
    UPRIGHT.add(name_of(uv))


def pen(*lines, w=LINE):
    """Lines (lists), curves (tuples) and strokes."""
    out = []
    for q in lines:
        if isinstance(q, list):
            s = S(*q[0])
            for p in q[1:]:
                s.L(*p)
        else:
            s = q if isinstance(q, S) else flow(list(q), 1)
        out.append(ink([s], w))
    return union(out)


def letters(items, h, w=58, lean=0.0, gap=70):
    """Small text, h high (capitals), centred on (0, 0)."""
    R = reference(); k = h / R.cap
    return ink(text_line(R, items, k, gap, 0, 0), w).map(lambda x, y: (x + lean * y, y))


up = lambda a: a.flip()
dots = lambda x=0, d=SP / 2, r=33: disc(x, d, r) + disc(x, -d, r)

# ================================================================ bar lines, repeats, signs of direction
H = 330
_bar = lambda x, w=THIN, y0=-H, y1=H: rect(x - w / 2, y0, x + w / 2, y1)
music(0x1D100, lambda: _bar(0)); music(0x1D101, lambda: _bar(-46) + _bar(46)); _final = lambda: _bar(-76) + _bar(28, BOLD)
music(0x1D102, _final); music(0x1D103, lambda: _final().mirror()); music(0x1D104, lambda: union(_bar(0, THIN, y - 42, y + 42) for y in (-288, -144, 0, 144, 288))); music(0x1D105, lambda: _bar(0, THIN, 0, H))
_repeat = lambda: _bar(-120, BOLD) + _bar(-30) + dots(62)
music(0x1D106, _repeat); music(0x1D107, lambda: _repeat().mirror()); music(0x1D108, dots)
_dot_text = lambda s: letters([c if c != "." else "period" for c in s], 380, 62, 0.15, 62)
music(0x1D109, lambda: _dot_text("D.S.")); music(0x1D10A, lambda: _dot_text("D.C."))
_ess = ((150, 170), (120, 250), (0, 290), (-120, 240), (-140, 130), (-40, 40), (40, -40), (140, -130), (120, -240), (0, -290), (-120, -250), (-150, -170))
music(0x1D10B, lambda: pen(_ess, w=52) + disc(140, 172, 42) + disc(-140, -172, 42) + pen([(-190, -300), (190, 300)], w=36) + disc(-190, 10, 34) + disc(190, -10, 34))
music(0x1D10C, lambda: disc(0, 0, 190, 235) - disc(0, 0, 122, 196) + pen([(-260, 0), (260, 0)], [(0, -315), (0, 315)], w=36))
_beam = lambda x: poly([(x - 215, -SP), (x + 125, SP), (x + 215, SP), (x - 125, -SP)])
music(0x1D10D, lambda: _beam(0)); music(0x1D10E, lambda: _beam(0) + disc(-140, 85, 36) + disc(140, -85, 36)); music(0x1D10F, lambda: _beam(-80) + _beam(80) + disc(-215, 85, 36) + disc(215, -85, 36))
_fermata = lambda: ((disc(0, -120, 280) - disc(0, -165, 262)) & rect(-400, -118, 400, 400)) + disc(0, -78, 42)
music(0x1D110, _fermata); music(0x1D111, lambda: up(_fermata())); music(0x1D112, lambda: comma6(0.9)); music(0x1D113, lambda: pen([(-160, -230), (10, 230)], [(-10, -230), (160, 230)], w=44))
music(0x1D114, lambda: inside(S(120, 420).C(-60, 330, 20, 120, -90, 0).C(20, -120, -60, -330, 120, -420).C(10, -330, 130, -110, -60, 0).C(130, 110, 10, 330, 120, 420)).grow(9))
music(0x1D115, lambda: _bar(-60, 72, -380, 380) + pen(((-60, 380), (20, 392), (100, 440)), ((-60, -380), (20, -392), (100, -440)), w=34))
for _n in range(1, 7):
    music(0x1D115 + _n, lambda n=_n: union(rect(-280, y - 12, 280, y + 12) for y in [(i - (n - 1) / 2) * SP * 0.95 for i in range(n)]))
_frets = lambda n: (lambda w: pen(*([(x * 88 - w, -240), (x * 88 - w, 240)] for x in range(n)), *([(-w, y), (w, y)] for y in range(-240, 241, 120)), w=28) + rect(-w - 14, 226, w + 14, 274))((n - 1) * 44)
music(0x1D11C, lambda: _frets(6)); music(0x1D11D, lambda: _frets(4))

# ================================================================ clefs
_G = ((-0.42, -0.10), (-0.22, 0.46), (0.40, 0.56), (0.92, 0.10), (0.78, -0.72), (0.02, -1.02), (-0.90, -0.74), (-1.28, 0.16), (-0.90, 1.12), (-0.12, 1.96), (0.42, 2.80), (0.44, 3.66), (0.14, 3.96),
      (-0.16, 3.46), (-0.12, 2.56), (0.10, 1.10), (0.36, -0.60), (0.48, -1.62), (0.22, -2.30), (-0.34, -2.34), (-0.52, -2.02))
_gclef = lambda k=1.0: (pen(tuple((x * SP, (y - 0.82) * SP) for x, y in _G), w=50) + disc(-0.42 * SP, -2.74 * SP, 50)).scale(k)
_oct = lambda: letters(["eight"], 210, 50)
music(0x1D11E, _gclef); music(0x1D11F, lambda: _gclef(0.80).move(0, -110) + _oct().move(25, 440)); music(0x1D120, lambda: _gclef(0.80).move(0, 110) + _oct().move(20, -440))
_bow = lambda: pen(((26, 0), (74, 58), (128, 76), (196, 150), (190, 268), (110, 316), (40, 280), (34, 232)), w=54) + disc(66, 226, 50)
music(0x1D121, lambda: _bar(-120, BOLD, -300, 300) + _bar(-32, 32, -300, 300) + _bow() + up(_bow()))
_fclef = lambda k=1.0: (pen(((-150, 70), (-160, 180), (-70, 268), (50, 230), (92, 100), (40, -80), (-90, -210), (-210, -280)), w=54) + disc(-112, 92, 66) + dots(196, SP / 2, 34).move(0, 98)).scale(k)
music(0x1D122, _fclef); music(0x1D123, lambda: _fclef(0.86).move(0, -100) + _oct().move(0, 270)); music(0x1D124, lambda: _fclef(0.86).move(0, 110) + _oct().move(60, -250))
music(0x1D125, lambda: _bar(-70, 62, -SP * 1.5, SP * 1.5) + _bar(70, 62, -SP * 1.5, SP * 1.5)); music(0x1D126, lambda: rect(-95, -SP * 1.7, 95, SP * 1.7).outline(40))

# ================================================================ sharps, flats, time, octaves
def sign_of(uv, w=58):
    """An accidental of the font, centred, as a solid shape."""
    a = ink(B(uv, reference()), w); x0, y0, x1, y1 = a.box
    return a.move(-(x0 + x1) / 2, -(y0 + y1) / 2)


_flat, _natural, _sharp = (lambda: sign_of(0x266D)), (lambda: sign_of(0x266E)), (lambda: sign_of(0x266F))


def pointed(fn, right, top, four=False):
    """An accidental with an arrow head (or a small 4) on one of its uprights."""
    def draw():
        a = fn(); x0, y0, x1, y1 = a.box; y = (y1 - 60) if top else (y0 + 60)
        cut = a & rect(-900, y - 3, 900, y + 3); parts = [min(p[-1][0] for p in c[1:]) for c in cut.contours()]
        x = (max(parts) if right else min(parts)) + 29; s = 1 if top else -1; e = y1 if top else y0
        if four:
            return a + pen([(x, e + 95), (x - 105, e + 10), (x + 62, e + 10)], [(x, e + 95), (x, e - 40)], w=42)
        return a + poly([(x - 82, e - 10 * s), (x + 82, e - 10 * s), (x, e + 130 * s)]).shrink(6).grow(14)
    return draw


music(0x1D12A, lambda: pen([(-95, -95), (95, 95)], [(-95, 95), (95, -95)], w=52) + union(rect(x - 48, y - 48, x + 48, y + 48) for x in (-110, 110) for y in (-110, 110)))
music(0x1D12B, lambda: (lambda a: a.move(-a.box[2] + 22) + a.move(-a.box[0] - 6))(_flat()))
for _uv, _f, _r, _t in ((0x1D12C, _flat, False, True), (0x1D12D, _flat, False, False), (0x1D12E, _natural, False, True), (0x1D12F, _natural, True, False), (0x1D130, _sharp, True, True), (0x1D131, _sharp, False, False)):
    music(_uv, pointed(_f, _r, _t))
music(0x1D132, pointed(_sharp, False, True, True)); music(0x1D133, pointed(_flat, False, True, True))
_common = lambda: pen(((170, 130), (110, 215), (-20, 230), (-150, 140), (-180, 0), (-150, -140), (-20, -230), (110, -205), (180, -110)), w=66) + disc(150, 118, 50)
music(0x1D134, _common); music(0x1D135, lambda: _common() + _bar(0, 34, -330, 330))
_octave = lambda n, s: letters([DIGITS[int(c)] for c in n], 420, 64, 0.15, 60).move(-150, 0) + (lambda a: a.move(-a.box[0] + (112 if len(n) > 1 else 15), 95 - a.box[1]))(letters(list(s), 270, 48, 0.15, 46))
music(0x1D136, lambda: _octave("8", "va")); music(0x1D137, lambda: _octave("8", "vb")); music(0x1D138, lambda: _octave("15", "ma")); music(0x1D139, lambda: _octave("15", "mb"))

# ================================================================ rests
music(0x1D129, lambda: rect(-250, -48, 250, 48) + _bar(-250, 30, -150, 150) + _bar(250, 30, -150, 150))
_line = lambda y: rect(-190, y - 13, 190, y + 13)
music(0x1D13A, lambda: _line(73) + _line(-73) + rect(-90, -73, 90, 73)); music(0x1D13B, lambda: _line(40) + rect(-100, -45, 100, 40)); music(0x1D13C, lambda: _line(-40) + rect(-100, -40, 100, 45))
music(0x1D13D, lambda: inside(S(-70, 340).L(110, 120).C(30, 30, 40, -20, 130, -150).C(10, -110, -60, -190, 40, -320).C(-140, -270, -140, -80, 30, -100).L(-90, 60).C(10, 130, 0, 220, -70, 340)).grow(12))


def rest(n):
    top = 95 + 62 * (n - 1); low = -215 - 45 * (n - 1); a, b = (95, top + 40), (-30 - 12 * n, low)
    out = pen([a, b], w=38)
    for i in range(n):
        y = top - i * 128; x = a[0] + (b[0] - a[0]) * (a[1] - y - 40) / (a[1] - b[1])
        out = out + disc(x - 165, y + 8, 46) + pen(((x - 165, y - 16), (x - 95, y - 34), (x - 35, y), (x, y + 40)), w=34)
    return out


for _n in range(1, 6):
    music(0x1D13D + _n, lambda n=_n: rest(n))

# ================================================================ note heads
R_ = 88                                  # half the height of the squarer heads
_black = lambda: disc(0, 0, 100, 66).rot(22)
_void = lambda: _black() - disc(0, 0, 82, 34).rot(32)
_outl = lambda a: a.outline(30)
note(0x1D143, lambda: pen([(-R_, -R_), (R_, R_)], [(-R_, R_), (R_, -R_)], w=36), R_ + 18); note(0x1D144, lambda: pen([(-R_, 0), (R_, 0)], [(0, -R_), (0, R_)], w=36), R_ + 18)
note(0x1D145, lambda: ringed(0, 0, 104, 30) + pen([(-70, -70), (70, 70)], [(-70, 70), (70, -70)], w=30), 119)
_heads = [lambda: rect(-R_, -R_ * 0.85, R_, R_ * 0.85), lambda: poly([(-105, -88), (0, 95), (105, -88)]), lambda: poly([(-98, 98), (-98, -80), (98, -80)]), lambda: poly([(98, 98), (98, -80), (-98, -80)]),
          lambda: poly([(-105, 88), (0, -95), (105, 88)]), lambda: poly([(-98, 80), (98, 80), (98, -98)]), lambda: disc(0, 62, 108, 145) & rect(-200, -200, 200, 62),
          lambda: inside(S(-100, 30).C(-90, 110, 90, 110, 100, 30).L(0, -98).L(-100, 30))]
_wide = (R_, 105, 98, 98, 105, 98, 108, 100)
for _i, (_f, _w) in enumerate(zip(_heads, _wide)):
    note(0x1D146 + 2 * _i, lambda f=_f: _outl(f()), _w); note(0x1D147 + 2 * _i, _f, _w, look=SAME)
note(0x1D156, lambda: (lambda a: a + a.mirror())(pen(((-45, 95), (-88, 45), (-88, -45), (-45, -95)), w=30)), 103)
note(0x1D157, _void); note(0x1D158, _black, look=SAME)
note(0x1D15A, lambda: _outl(rect(-80, -60, 80, 420)), 80); note(0x1D15B, lambda: rect(-80, -60, 80, 420), 80)
_whole = lambda: disc(0, 0, 138, 76) - disc(0, 0, 78, 46).rot(-55)
note(0x1D15C, lambda: _whole() + union(_bar(s * x, 24, -105, 105) for s in (1, -1) for x in (152, 200)), 212); note(0x1D15D, _whole, 138)

# ================================================================ stems and flags
SX, SW, TOP = HEAD - 14, 28, 500         # the stem's middle, its width and its top, from the middle of the head


def flag(y, k=1.0):
    return inside(S(SX - 14, y).C(SX + 6, y - 110 * k, SX + 178, y - 150 * k, SX + 118, y - 345 * k).C(SX + 128, y - 235 * k, SX + 60, y - 190 * k, SX - 14, y - 165 * k).L(SX - 14, y))


def flags(n, top=TOP):
    return union(flag(top - i * 92, 1.0 if n == 1 else 0.78) for i in range(n))


stem = lambda top=TOP: rect(SX - SW / 2, 22, SX + SW / 2, top)


def stemmed(head, n=0):
    top = TOP + 74 * max(0, n - 2)
    return head + stem(top) + flags(n, top)


note(0x1D15E, lambda: stemmed(_void())); LIGATURES = {0x1D15E: (0x1D157, 0x1D165)}
for _n in range(6):
    note(0x1D15F + _n, lambda n=_n: stemmed(_black(), n)); LIGATURES[0x1D15F + _n] = (0x1D158, 0x1D165) + ((0x1D16D + _n,) if _n else ())
_on = lambda R: HEAD_Y
mark(0x1D165, "over", stem, _on); mark(0x1D166, "over", lambda: stem() + pen([(SX - 62, 200), (SX + 62, 324)], [(SX - 62, 324), (SX + 62, 200)], w=30), _on)
_slants = lambda n, a, step, w, cy=0: union(poly([(-a, y - a * 0.28 - w / 2), (-a, y - a * 0.28 + w / 2), (a, y + a * 0.28 + w / 2), (a, y + a * 0.28 - w / 2)]) for y in [cy + (i - (n - 1) / 2) * step for i in range(n)])
for _n in (1, 2, 3):
    mark(0x1D166 + _n, "over", lambda n=_n: _slants(n, 100, 82, 46, 265).move(SX), _on); music(0x1D169 + _n, lambda n=_n: _slants(n, 220, 125, 62))
music(0x1D16D, lambda: dsc(38), lambda R: HEAD_Y)
for _n in range(1, 6):
    mark(0x1D16D + _n, "over", lambda n=_n: flags(n), _on)

# ================================================================ articulation. Below: hangs from y = 0. Above: stands on y = 0
_under = lambda R: -62
_above = lambda R: R.xh + 70
_accent = lambda: pen([(-90, 0), (90, -56), (-90, -112)], w=32)
_marcato = lambda: pen([(-62, 0), (0, -130), (62, 0)], w=34)
_spot = lambda y=-34: disc(0, y, 34)
for _uv, _f in ((0x1D17B, _accent), (0x1D17C, _spot), (0x1D17D, lambda: pen([(-88, -18), (88, -18)], w=34)), (0x1D17E, lambda: poly([(-26, -6), (26, -6), (0, -140)]).grow(10)), (0x1D17F, _marcato),
                (0x1D180, lambda: _marcato() + _spot(-206)), (0x1D181, lambda: _accent() + _spot(-190)), (0x1D182, lambda: _spot() + pen([(-88, -112), (88, -112)], w=34))):
    mark(_uv, "bottom", _f, _under)
_tongue = lambda xs: pen(((-150, 0), (-105, -78), (0, -108), (105, -78), (150, 0)), w=30) + union(disc(x, -18, 28) for x in xs)
mark(0x1D18A, "bottom", lambda: _tongue((-45, 45)), _under); mark(0x1D18B, "bottom", lambda: _tongue((-74, 0, 74)), _under)
for _uv, _f in ((0x1D185, lambda: pen(((-105, 24), (-20, 14), (62, 50), (100, 140)))), (0x1D186, lambda: pen(((-105, 118), (-15, 134), (68, 96), (100, 10)))), (0x1D187, lambda: pen([(-95, 10), (-95, 130)], ((-95, 130), (-10, 118), (60, 72), (100, 10)))),
                (0x1D188, lambda: pen(((-110, 44), (-60, 92), (0, 62), (60, 32), (110, 80)))), (0x1D189, lambda: pen(((-84, 140), (-78, 48), (0, 14), (78, 48), (84, 140)))),
                (0x1D1AA, lambda: rect(-90, 70, 90, 150) + _bar(-76, 28, 0, 110) + _bar(76, 28, 0, 110)), (0x1D1AB, lambda: pen([(-70, 160), (0, 14), (70, 160)], w=34)), (0x1D1AC, lambda: ringed(0, 62, 48, 28)),
                (0x1D1AD, lambda: ringed(0, 74, 60, 30) + pen([(0, 74), (0, 200)], w=30))):
    mark(_uv, "top", _f, _above)
_wave = lambda n, step, a: tuple((a * (1 if i % 2 else -1), (i - (n - 1) / 2) * step) for i in range(n))
music(0x1D183, lambda: pen(_wave(10, 72, 34), w=44)); music(0x1D184, lambda: pen(_wave(9, 72, 34), w=44).move(0, 45) + poly([(-80, -240), (80, -240), (0, -385)]).shrink(6).grow(12))

# ================================================================ dynamics, ornaments
_dyn = lambda s, h=440, w=92: letters(list(s), h, w, 0.24, 56)
for _uv, _c in zip(range(0x1D18C, 0x1D192), "rszpmf"):
    music(_uv, lambda c=_c: _dyn(c), lambda R: R.cap / 2 + 20)
music(0x1D192, lambda: pen([(270, 110), (-270, 0), (270, -110)], w=34)); music(0x1D193, lambda: pen([(-270, 110), (270, 0), (-270, -110)], w=34))
_grace = lambda: stemmed(_black(), 1).move(-HEAD, -TOP / 2 + 20).scale(0.74)
music(0x1D194, lambda: _grace() + pen([(-120, -30), (150, 170)], w=28)); music(0x1D195, _grace); music(0x1D196, lambda: _dyn("tr", 420, 84), lambda R: R.cap / 2 + 20)
_turn = lambda: pen(((-150, -62), (-225, -40), (-240, 40), (-160, 96), (-70, 60), (0, 0), (70, -60), (160, -96), (240, -40), (225, 40), (150, 62)), w=52) + disc(-152, -40, 46) + disc(152, 40, 46)
music(0x1D197, _turn); music(0x1D198, lambda: up(_turn())); music(0x1D199, lambda: _turn() + pen([(0, -190), (0, 190)], w=36)); music(0x1D19A, lambda: _turn().rot(90))
music(0x1D19B, lambda: pen([(-30, 190), (-30, -150)], ((-30, -150), (0, -186), (60, -180)), w=44))
_zig = lambda pts, w=30: pen(pts, w=w) + union(poly([(a[0] - 24, a[1]), (a[0] + 24, a[1]), (b[0] + 24, b[1]), (b[0] - 24, b[1])]).grow(12) for a, b in zip(pts, pts[1:]) if b[1] < a[1])
music(0x1D19C, lambda: _zig([(-150, -40), (-40, 80), (80, -80)])); music(0x1D19D, lambda: _zig([(-150, -40), (-50, 80), (60, -80), (150, 20)]))
music(0x1D19E, lambda: pen(((-50, 220), (20, 170), (40, 100), (10, 20)))); music(0x1D19F, lambda: pen(((-50, -20), (20, -70), (40, -140), (10, -220))))
music(0x1D1A0, lambda: _bar(0, LINE, -260, 260)); _cee = lambda k=1.0: pen(((130, 150), (30, 205), (-90, 150), (-130, 0), (-90, -150), (30, -205), (130, -150)), w=52).scale(k)
music(0x1D1A1, lambda: _cee(0.8) + poly([(10, 170), (215, -30), (230, -110), (180, -110)]).grow(12)); music(0x1D1A2, _cee)
music(0x1D1A3, lambda: pen(((-160, -50), (-85, 35), (0, 60), (85, 35), (160, -50)))); music(0x1D1A4, lambda: pen(((-160, 50), (-85, -35), (0, -60), (85, -35), (160, 50)))); music(0x1D1A5, lambda: _cee(0.62))
_corner = [(110, 260), (290, 260)]
music(0x1D1A6, lambda: pen([(-190, -260), (-190, 260)], [(-190, 0), (110, 0)], [(110, -260), (110, 260), (290, 260)], w=50)); music(0x1D1A7, lambda: pen([(-190, -260), (-190, 260), (110, -260), (110, 260), (290, 260)], w=50))
music(0x1D1A8, lambda: pen([(-110, 260), (110, 260), (110, -260)], w=50)); music(0x1D1A9, lambda: ringed(0, 0, 84, 40) + pen([(-120, -130), (120, 130)], w=36))

# ================================================================ pedal, slides, harp and percussion signs
music(0x1D1AE, lambda: letters(["P", "e", "d", "period"], 400, 62, 0.24, 76)); music(0x1D1AF, lambda: around(rect(0, -20, 200, 20) + disc(215, 0, 52), 8) + dsc(62) - dsc(26))
music(0x1D1B0, lambda: pen([(-280, -70), (-80, -70), (0, 110), (80, -70), (280, -70)], w=36)); _slide = lambda: pen(tuple((x, 26 * (1 if i % 2 else -1)) for i, x in enumerate(range(-330, 331, 66))), w=44)
music(0x1D1B1, lambda: _slide().rot(38)); music(0x1D1B2, lambda: _slide().rot(-38)); music(0x1D1B3, lambda: (disc(0, -70, 180) & rect(-300, -70, 300, 300)).outline(36))
_plus = lambda a, w: pen([(-a, 0), (a, 0)], [(0, -a), (0, a)], w=w)
music(0x1D1B4, lambda: ringed(0, 0, 125, 36) + _plus(200, 36)); music(0x1D1B5, lambda: ringed(0, 0, 118, 32) + ringed(0, 0, 200, 32) + _plus(270, 32))

# ================================================================ old (mensural) notation
_box = lambda a: rect(-a, 42, a, 92) + rect(-a, -92, a, -42) + _bar(-a + 14, 28, -125, 125)
music(0x1D1B6, lambda: _box(220) + _bar(206, 28, -125, 400), lambda R: 130); music(0x1D1B7, lambda: _box(125) + _bar(111, 28, -125, 400), lambda R: 130); music(0x1D1B8, lambda: _box(125) + _bar(111, 28, -125, 125), lambda R: 130)
_diam, _open = (lambda: dia(108, 0.78)), (lambda: dia(108, 0.78).outline(30))
note(0x1D1B9, _open, 84); note(0x1D1BA, _diam, 84, look=SAME)


def mensural(head, n):
    """A diamond with its stem straight above, and n flags."""
    a = head + rect(-14, 84, 14, 560)
    return a + union(pen(((0, 546 - i * 120), (70, 500 - i * 120), (112, 430 - i * 120), (100, 350 - i * 120)), w=32) for i in range(n))


for _i in range(6):
    _n, _h = _i // 2, (_open, _diam)[_i % 2]
    note(0x1D1BB + _i, lambda h=_h, n=_n: mensural(h(), n), 84); LIGATURES[0x1D1BB + _i] = (0x1D1B9 + _i % 2, 0x1D165) + ((0x1D16D + _n,) if _n else ())
music(0x1D1C1, lambda: _bar(0, LINE, -330, 330)); music(0x1D1C2, lambda: _bar(0, LINE, -110, 330)); music(0x1D1C3, lambda: _bar(0, LINE, 110, 330)); music(0x1D1C4, lambda: _bar(0, LINE, 0, 110)); music(0x1D1C5, lambda: _bar(0, LINE, 0, 110).move(0, -110))
music(0x1D1C6, lambda: _bar(0, LINE, -110, 0) + rect(-20, -40, 100, 0))
_o, _c = (lambda: ringed(0, 0, 215, LINE)), (lambda: ringed(0, 0, 215, LINE) - poly([(0, 0), (400, 260), (400, -260)])); _pt = lambda: dsc(38); _cut = lambda: _bar(0, 34, -310, 310)
music(0x1D1C7, lambda: _o() + _pt()); music(0x1D1C8, _o); music(0x1D1C9, lambda: _o() + _cut()); music(0x1D1CA, lambda: _c() + _pt()); music(0x1D1CB, _c); music(0x1D1CC, lambda: _c().mirror())
music(0x1D1CD, lambda: _c() + _cut()); music(0x1D1CE, lambda: _c().mirror() + _cut()); music(0x1D1CF, lambda: pen(*([(x - 150, s * 150), (x + 150, -s * 150)] for x in (-90, 90) for s in (1, -1)), w=34))

# ================================================================ Gregorian chant: square notes
Q = 62                                   # half a square note
_sq = lambda x, y: rect(x - Q, y - Q, x + Q, y + Q)
_dm = lambda x, y: dia(74).move(x, y)
_v = lambda x, y0, y1: rect(x - 13, y0, x + 13, y1)
music(0x1D1D0, lambda: _sq(0, 105) + _sq(0, -105) + rect(-Q, -105, -Q + 46, 105)); music(0x1D1D1, lambda: _sq(-150, 170) + _v(-101, -210, 170) + _sq(70, 200) + _sq(70, -10) + rect(8, -10, 54, 200))
music(0x1D1D2, lambda: pen([(-80, 270), (-80, -130), (80, -200), (80, 20), (-80, 90)], w=42)); music(0x1D1D3, lambda: _sq(0, 170) + _v(49, -230, 170))
_pod = lambda: _sq(0, -95) + _sq(0, 95) + _v(49, -95, 95); _cliv = lambda: _sq(-60, 160) + _v(-109, -230, 160) + _sq(66, 30)
music(0x1D1D4, _pod); music(0x1D1D5, _cliv); music(0x1D1D6, lambda: _sq(-62, -170) + _sq(62, -20) + _sq(62, 150) + _v(111, -20, 150)); music(0x1D1D7, lambda: _sq(-150, 170) + _v(-101, -230, 170) + _dm(20, 70) + _dm(150, -60))
music(0x1D1D8, lambda: _sq(-126, -62) + _sq(0, 62) + _sq(126, -62))
_por = lambda: _v(-190, -230, 170) + poly([(-203, 200), (-203, 90), (150, -200), (150, -90)]) + _v(137, -160, 170) + _sq(88, 170)
music(0x1D1D9, _por); music(0x1D1DA, lambda: _por() + _sq(212, 40)); music(0x1D1DB, lambda: _pod().move(-150, 0) + _cliv().move(95, 60)); music(0x1D1DC, lambda: _por() + _sq(-252, -190))
music(0x1D1DD, lambda: _pod().move(-150, 0) + _dm(15, -20) + _dm(145, -140))

# ================================================================ Kievan square notation
music(0x1D1DE, lambda: rect(-130, 90, 40, 210) + _v(27, -200, 150) + _dm(27, -170) + rect(-60, -186, 114, -154))
music(0x1D1DF, lambda: pen(((95, 300), (0, 330), (-95, 250), (-60, 120), (40, 10), (90, -120), (40, -290), (-60, -290), (-85, -170), (-20, -40), (80, 80), (100, 210), (30, 270)), w=40))
music(0x1D1E0, lambda: _bar(80, 34, -280, 280) + rect(-90, 70, 80, 185) + rect(-90, -185, 80, -70)); music(0x1D1E1, lambda: _bar(-260, 30, -250, 250) + _bar(-190, 30, -250, 250) + _bar(190, 30, -250, 250) + _bar(260, 30, -250, 250) + rect(-190, 95, 190, 165) + rect(-190, -165, 190, -95))
music(0x1D1E2, lambda: dia(105).move(0, 125) + dia(105).move(0, -125) + _bar(0, 28, -290, 290)); _thick = lambda y0, y1: rect(-10, y0, 80, y1)
music(0x1D1E3, lambda: _thick(-280, 280) + rect(-120, 40, 0, 160)); music(0x1D1E4, lambda: _thick(-280, 280) + rect(-140, 160, 0, 280)); music(0x1D1E5, lambda: _thick(-280, 280) + rect(-140, -280, 0, -160))
_ei = lambda: _thick(-280, 110) + rect(-80, -10, 0, 110) + poly([(-150, 290), (-40, 290), (-40, 190), (30, 100), (-80, 100), (-80, 180), (-150, 180)])
music(0x1D1E6, _ei); music(0x1D1E7, lambda: _thick(-280, 280) + rect(-140, -280, 0, -160) + poly([(-140, 280), (-60, 280), (-60, 120), (0, 60), (0, -50), (-140, 100)]))
music(0x1D1E8, lambda: pen(((30, 320), (-60, 180), (-110, 0), (-90, -180), (10, -290), (90, -190), (95, -60), (30, 10)), w=48))

# ================================================================ Persian quarter tones
music(0x1D1E9, lambda: _bar(-60, 34, -250, 250) + _bar(40, 34, -250, 250) + pen([(-150, 95), (40, 130), (175, 0), (40, -130), (-150, -95)], w=44)); music(0x1D1EA, lambda: pen([(-90, -280), (-90, 280), (140, 130), (-90, -10)], w=46))
