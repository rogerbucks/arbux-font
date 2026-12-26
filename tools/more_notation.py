"""Later signs of modern music: quarter-tone sharps and flats, figured bass, short flags and rests, fermatas, clefs with numbers
(the rest of U+1D100-1D1FF, and U+1D250-1D281). The rest of the music is in more_music.py.

Imported in glyphs.py after more_chess.py.
"""
from glyphs import S
from more_music import (BOLD, HEAD, SP, SW, SX, TOP, _above, _bar, _dyn, _fclef, _flat, _gclef, _line, _on, _slants, _under, comma6, flag, letters, mark, music,
                        note, pen, pointed, rest, sign_of, stem, up)
from more_shapes import dia, union
from solid import disc, poly, rect, ringed, soft

# ================================================================ sharps and flats
_across = lambda y, a, w=66, slope=0.26: poly([(-a, y - a * slope - w / 2), (-a, y - a * slope + w / 2), (a, y + a * slope + w / 2), (a, y + a * slope - w / 2)])


def sharp(n, bars=((-88, 1), (88, 1)), gap=105, tall=300):
    """n uprights, and crossing bars at these heights, each this much longer than the uprights need."""
    half = (n - 1) / 2 * gap
    return union(rect(x - 21, -tall + x * .26, x + 21, tall + x * .26) for x in (i * gap - half for i in range(n))) + union(_across(y, half + 72 * k) for y, k in bars)


_half, _more = (lambda: sharp(1)), (lambda: sharp(3))
_left = lambda: (lambda a: a.move(-a.box[0] - 29))(_flat())                 # a flat with the middle of its stem at x = 0
_back, _heart = (lambda: _left().mirror()), (lambda: _left() + _left().mirror())
music(0x1D1EB, _half); music(0x1D1EC, _more); music(0x1D1ED, _back); music(0x1D1EE, _heart)
for _uv, _f, _r, _t in ((0x1D1EF, _half, True, True), (0x1D1F0, _half, True, False), (0x1D1F1, _more, True, True), (0x1D1F2, _more, False, False), (0x1D1F3, _back, True, True),
                        (0x1D1F4, _back, True, False), (0x1D1F5, _heart, True, True), (0x1D1F6, _heart, True, False)):
    music(_uv, pointed(_f, _r, _t))
music(0x1D256, lambda: _left() + _across(170, 95, 50)); music(0x1D257, lambda: _left() + _across(215, 95, 50) + _across(115, 95, 50)); music(0x1D258, lambda: _left() + (lambda b: rect(-128, b[1] + 10, -86, b[3] - 5))(_left().box))
music(0x1D259, lambda: sharp(1, ((-150, 1), (0, 2.1), (150, 1)))); music(0x1D25A, lambda: sharp(2, ((-150, .8), (0, 1.5), (150, .8))))
music(0x1D260, lambda: union(_left().move(150 * i) for i in (-1, 0, 1)))

# ---------------------------------------------------------------- figured bass: figures with a stroke
_fig = lambda name: letters([name], 440, 62)
_FIGURES = {0x1D1F7: ("two", [(0, -190), (225, -190)], [(150, -90), (150, -285)]), 0x1D1F8: ("four", [(60, -88), (255, -88)], [(190, 10), (190, -185)]),
            0x1D1F9: ("five", [(20, 192), (225, 192)], [(150, 290), (150, 95)]), 0x1D1FA: ("six", [(-95, 270), (75, 110)]), 0x1D1FB: ("seven", [(-60, 290), (-60, 95)]),
            0x1D1FC: ("nine", [(-75, -110), (95, -270)]), 0x1D1FD: ("five", [(0, -95), (185, -245)]), 0x1D1FE: ("seven", [(-120, 35), (85, -110)])}
for _uv, (_n, *_strokes) in _FIGURES.items():
    music(_uv, lambda n=_n, s=_strokes: _fig(n) + pen(*s, w=48))

# ================================================================ rests, flags, tremolos
music(0x1D1FF, lambda: _line(SP) + _line(0) + _line(-SP) + rect(-90, -SP, 90, SP))
for _n, _k in ((6, 0.86), (7, 0.77), (8, 0.70)):
    music(0x1D24D + _n, lambda n=_n, k=_k: rest(n).scale(k))


def _flags(n):
    """Six to eight flags, on a stem that grows by as much as they need."""
    top = TOP + 66 * (n - 5)
    return union(flag(top - 70 * i, 0.62) for i in range(n)) + rect(SX - SW / 2, TOP - 40, SX + SW / 2, top)


for _n in (6, 7, 8):
    mark(0x1D24A + _n, "over", lambda n=_n: _flags(n), _on)
for _n in (4, 5):
    mark(0x1D257 + _n, "over", lambda n=_n: _slants(n, 100, 70, 38, 275).move(SX), _on); music(0x1D259 + _n, lambda n=_n: _slants(n, 200, 118, 58))
mark(0x1D25F, "over", lambda: stem() + pen([(SX - 74, 330), (SX + 74, 330), (SX - 74, 200), (SX + 74, 200)], w=34), _on)
mark(0x1D280, "over", lambda: stem() + pen(((SX - 105, 270), (SX - 82, 350), (SX, 385), (SX + 82, 350), (SX + 105, 270)), w=32), _on)
mark(0x1D281, "over", lambda: stem() + (disc(SX, 270, 120, 115) & rect(-400, 270, 600, 600)), _on)
mark(0x1D127, "bottom", lambda: pen([(-80, -100), (80, -10)], w=36), _under); mark(0x1D128, "bottom", lambda: pen(((-90, -10), (-45, -78), (45, -78), (90, -10)), w=34), _under)

# ================================================================ bar lines, dynamics, note heads
_arch = lambda a, y, h, w=40: pen(((-a, y), (-a * .55, y + h * .8), (0, y + h), (a * .55, y + h * .8), (a, y)), w=w)
music(0x1D261, lambda: _arch(200, -60, 120) + ringed(0, 128, 62, 38))
music(0x1D262, lambda: _bar(-75, BOLD, -220, 220) + _bar(75, BOLD, -220, 220)); music(0x1D263, lambda: _slants(2, 230, 165, 88).map(lambda x, y: (x, y + x * .22)))
music(0x1D264, lambda: _dyn("n"), lambda R: R.cap / 2 + 20)
_fork = lambda: ringed(-268, 0, 48, 34) + pen([(290, 105), (-205, 14)], [(290, -105), (-205, -14)], w=36)
music(0x1D265, _fork); music(0x1D266, lambda: _fork().mirror())
_dia = lambda r=112: dia(r)
note(0x1D267, lambda: (poly([(-140, 40), (-40, 100), (140, -40), (40, -100)]).outline(34)), 140); note(0x1D268, lambda: _dia() - disc(0, 0, 66, 34).rot(-40), 112)
note(0x1D269, _dia, 112); note(0x1D26A, lambda: _dia().outline(28) + (_dia() & rect(-200, -200, 0, 200)), 112)

# ================================================================ fermatas and breaths
_dot = lambda x=0, y=-95: disc(x, y, 40)
_roof = lambda a, y, h, w=46: pen([(-a, y), (0, y + h), (a, y)], w=w)
_box = lambda a, y, h, w=46: pen([(-a, y), (-a, y + h), (a, y + h), (a, y)], w=w)
music(0x1D26B, lambda: _roof(200, -120, 240) + _dot()); music(0x1D26C, lambda: _roof(250, -120, 330, 38) + _roof(150, -120, 200, 38) + _dot(0, -100))
music(0x1D26D, lambda: _box(190, -120, 200) + _dot()); music(0x1D26E, lambda: _box(250, -120, 260, 38) + _box(150, -120, 150, 38) + _dot(0, -100))
_fermata = lambda: (disc(0, -120, 280) - disc(0, -165, 262)) & rect(-400, -118, 400, 400)
music(0x1D26F, lambda: _fermata() + _dot(-68, -78) + _dot(68, -78)); music(0x1D270, lambda: (_fermata() & rect(-400, -400, 0, 400)) + _dot(20, -78))
music(0x1D271, lambda: _arch(130, -60, 120).move(-130) + _arch(130, -60, 120).move(130)); music(0x1D272, lambda: _arch(190, 20, 110) + comma6(0.62).move(0, -95))
music(0x1D273, lambda: pen([(-100, 170), (-100, -10)], ((-100, -10), (-80, -120), (0, -165), (80, -120), (100, -10)), [(100, -10), (100, 170)], w=52)); music(0x1D274, lambda: pen([(-120, -170), (0, 170), (120, -170)], w=52))

# ================================================================ clefs with numbers
_num = lambda s, h=190: letters([{"1": "one", "5": "five", "8": "eight", "(": "parenleft", ")": "parenright"}[c] for c in s], h, 44, 0.12 if s == "15" else 0, 46)
_cclef = lambda k: (lambda a: a.scale(k))(_bar(-150, BOLD, -300, 300) + _bar(-62, 32, -300, 300) + _bows().move(-30))


def _bows():
    from more_music import _bow
    return _bow() + up(_bow())


music(0x1D275, lambda: _gclef(0.80).move(0, 110) + _num("(8)").move(20, -440)); music(0x1D276, lambda: _gclef(0.92).move(-95) + _gclef(0.92).move(95))
music(0x1D277, lambda: _gclef(0.86) + _bar(330, 34, -260, 260) + pen([(235, 60), (325, 60)], [(235, -60), (325, -60)], w=34))
music(0x1D278, lambda: _cclef(0.86).move(0, 80) + _num("8").move(0, -320))
music(0x1D279, lambda: _gclef(0.80).move(0, -110) + _num("15").move(25, 440)); music(0x1D27A, lambda: _gclef(0.80).move(0, 110) + _num("15").move(20, -440))
music(0x1D27B, lambda: _fclef(0.86).move(0, -100) + _num("15").move(0, 280)); music(0x1D27C, lambda: _fclef(0.86).move(0, 110) + _num("15").move(60, -260))
music(0x1D27D, lambda: _cclef(0.86).move(0, 80) + _num("15").move(0, -320))
music(0x1D27E, lambda: letters(["T"], 230, 62).move(0, 290) + letters(["A"], 230, 62) + letters(["B"], 230, 62).move(0, -290))
music(0x1D27F, lambda: pen(tuple((34 * (1 if i % 2 else -1), (i - 4) * 72) for i in range(9)), w=44).move(0, -45) + soft([(-80, 240), (80, 240), (0, 385)], 8).grow(8))
