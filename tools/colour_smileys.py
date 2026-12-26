"""Arbux Colour: smileys, cat and monkey faces, hearts and feelings."""
from colour_kit import (above, at, below, bit, body, box, curve, disc, droplet, e, fan, heart, join, left, line, mirrored, on, poly, rect,
                        right, ring, shape, star, text, turned)

both = lambda a: a + a.mirror()
R = 318

# ---------------------------------------------------------------- eyes (both, unless one is asked for)
one = lambda x=105, y=70, r=34, h=52: disc(x, y, r, h)
dots = lambda y=70, x=105, r=34, h=52: both(one(x, y, r, h))
arch = lambda x=105, y=55, w=52, h=60, t=34: line((x - w, y), (x - w * 0.7, y + h, x + w * 0.7, y + h, x + w, y), w=t)        # ^ happy
dip = lambda x=105, y=85, w=52, h=48, t=34: line((x - w, y), (x - w * 0.7, y - h, x + w * 0.7, y - h, x + w, y), w=t)         # closed, asleep
dash = lambda x=105, y=70, w=50, t=34: line((x - w, y), (x + w, y), w=t)
squint = lambda x=105, y=75, w=48, h=48, t=34: line((x + w, y + h), (x - w, y), (x + w, y - h), w=t)                          # > <
cross = lambda x=105, y=75, w=42, t=34: line((x - w, y - w), (x + w, y + w), w=t) + line((x - w, y + w), (x + w, y - w), w=t)
brow = lambda x0, y0, x1, y1, t=30: line((x0, y0), (x1, y1), w=t)


def big(x=105, y=70, r=74, look=(0, 0), p=30, c="white"):
    """A round eye with a pupil."""
    return [bit(disc(x, y, r), c, 20), on(disc(x + look[0], y + look[1], p), "ink")]


bigs = lambda y=70, r=74, look=(0, 0), p=30, x=105: big(-x, y, r, look, p) + big(x, y, r, look, p)

# ---------------------------------------------------------------- mouths
smile = lambda w=150, y=-70, h=100, t=36: line((-w, y), (-w * 0.6, y - h, w * 0.6, y - h, w, y), w=t)
frown = lambda w=120, y=-165, h=85, t=36: line((-w, y), (-w * 0.6, y + h, w * 0.6, y + h, w, y), w=t)
flat = lambda w=110, y=-110, t=36: line((-w, y), (w, y), w=t)
cup = lambda w=185, y=-40, h=205: curve((-w, y), (w, y), (w, y - h * 0.75, w * 0.55, y - h, 0, y - h), (-w * 0.55, y - h, -w, y - h * 0.75, -w, y))
wail = lambda w=130, y=-195, h=150: curve((-w, y), (w, y), (w, y + h * 0.75, w * 0.55, y + h, 0, y + h), (-w * 0.55, y + h, -w, y + h * 0.75, -w, y))
wavy = lambda w=140, y=-115, h=34, t=34: line((-w, y - h / 2), (-w * 0.8, y + h, -w * 0.5, y + h, -w / 3, y), (-w * 0.15, y - h, w * 0.15, y - h, w / 3, y), (w * 0.5, y + h, w * 0.8, y + h, w, y - h / 2), w=t)
oh = lambda r=52, h=66, y=-125: disc(0, y, r, h)


def grin(w=185, y=-40, h=205, tongue=True):
    """Open, laughing mouth with teeth."""
    m = cup(w, y, h)
    return [on(m, "ink"), on(m.shrink(20) & above(y - h * 0.32), "white")] + ([on(m.shrink(20) & disc(0, y - h * 1.02, w * 0.55, h * 0.42), "red")] if tongue else [])


def teeth(w=170, y=-60, h=120):
    m = cup(w, y, h) if h > 125 else box(-w, y - h, w, y, 50)
    return [on(m, "ink"), on(m.shrink(22) - join(rect(x - 7, -900, x + 7, 900) for x in (-w / 2, 0, w / 2)) - rect(-900, y - h / 2 - 7, 900, y - h / 2 + 7), "white")]


tongue = lambda x=20, y=-120, r=62, h=95: bit(curve((x - r, y), (x + r, y), (x + r, y - h * 1.5, x - r, y - h * 1.5, x - r, y)), "red", 22)
kiss = lambda x=0, y=-120: line((x - 22, y + 62), (x + 48, y + 62, x + 48, y + 6, x - 8, y), (x + 48, y - 6, x + 48, y - 62, x - 22, y - 62), w=32)
blush = on(both(disc(195, -30, 50, 32)), "peach")
tear = lambda x=165, y=-30, r=46: bit(droplet(x, y, r), "sky", 18)
sweat = lambda x=225, y=170, r=52: body(droplet(x, y, r), "sky", 30)
halo_hand = lambda a, c="skin": body(a, c, 30)


def face(*parts, c="yellow"):
    return [body(disc(0, 0, R), c), *[p for p in parts]]


ink = lambda *a: on(join(a), "ink")
f = lambda ch, *parts, c="yellow": e(ch, lambda: face(*[p() if callable(p) else p for p in parts], c=c))

# ================================================================ happy
f("😀", ink(dots()), grin(tongue=False))
f("😃", ink(dots(90, h=62, r=38)), grin(170, -30, 215))
f("😄", ink(both(arch())), grin(180, -35, 215))
f("😁", ink(both(arch())), teeth(180, -45, 130))
f("😆", ink(squint(), squint().mirror()), grin(185, -40, 215))
f("😅", ink(both(arch())), grin(180, -40, 205), sweat())
f("🙂", ink(dots(60), smile(130, -80, 85)))
e("🙃", lambda: turned(face(ink(dots(60), smile(130, -80, 85))), 180))
e("🤣", lambda: turned(face(ink(squint(), squint().mirror()), grin(170, -40, 200)), -22) + [body(droplet(-275, 20, 62).rot(-55, -275, 20), "sky", 28), body(droplet(275, -10, 62).rot(40, 275, -10), "sky", 28)])
f("😂", ink(both(arch())), grin(160, -40, 200), body(droplet(-255, -40, 66).rot(-28, -255, -40), "sky", 28), body(droplet(255, -40, 66).rot(28, 255, -40), "sky", 28))
f("😉", ink(one(-105, 70), line((55, 60), (75, 95, 140, 95, 160, 75), w=34), smile(130, -75, 90)))
f("😊", ink(both(arch()), smile(120, -90, 80)), blush)
f("😇", ink(both(dip()), smile(120, -85, 85)), body(disc(0, 300, 200, 62) - disc(0, 300, 130, 24), "sky", 22))
e("🫠", lambda: [body(join(disc(0, 60, 270) & above(-80), curve((-268, 60), (-280, -150, -320, -200, -330, -250), (-330, -330, 330, -330, 330, -250), (320, -190, 280, -160, 268, 60))), "yellow"), ink(dots(95), smile(120, -40, 80))])

# ================================================================ love
hearts = lambda y=70, k=0.26: [on(both(heart(k + 0.05, 115, y)), "ink"), on(both(heart(k, 115, y)), "red")]
f("😍", hearts(75, 0.29), grin(155, -70, 170))
f("🥰", ink(both(arch(y=60)), smile(115, -75, 80)), blush, *[body(heart(k, x, y), "red", 26) for x, y, k in ((-250, 215, 0.33), (255, 130, 0.36), (170, -265, 0.30))])
f("🤩", on(both(star(5, 112, 0.48, x=118, y=75)), "ink"), on(both(star(5, 74, 0.48, x=118, y=75)), "white"), grin(160, -60, 180))
f("😘", ink(one(-105, 70), arch(105, 55), kiss(-20)), body(heart(0.34, 235, -165), "red", 26))
f("😗", ink(dots(), kiss()))
f("😚", ink(both(dip()), kiss()), blush)
f("😙", ink(both(arch()), kiss()))
f("🥲", ink(both(arch(y=60)), smile(130, -80, 85)), tear(150, -40, 40))

# ================================================================ playful
f("😋", ink(both(arch()), smile(150, -60, 100)), tongue(95, -125, 48, 62))
f("😛", ink(dots(85)), ink(flat(150, -60)), tongue(0, -60, 68, 125))
f("😜", ink(squint(105, 75).mirror()), big(105, 75, 76), ink(flat(150, -70)), tongue(20, -70, 68, 120))
f("🤪", big(-115, 85, 92, (15, 10), 34), big(115, 60, 62, (-10, -8), 24), ink(smile(150, -60, 70)), tongue(50, -100, 62, 105))
f("😝", ink(squint(), squint().mirror(), flat(150, -60)), tongue(0, -60, 68, 125))
f("🤑", on(both(disc(110, 80, 78)), "forest"), on(both(line((142, 108), (125, 128, 78, 128, 78, 100), (78, 76, 142, 86, 142, 60), (142, 32, 95, 32, 78, 52), w=22) + line((110, 140), (110, 20), w=18)), "white"), ink(smile(150, -50, 90)), bit(box(-70, -230, 70, -95, 14), "lime"))

# ================================================================ hands (they come in front)
def fingers(x, y, w, h, n, deg=0, c="yellow"):
    """A flat hand seen from outside: a block with lines between its n fingers."""
    a = [*bit(box(x - w / 2, y - h / 2, x + w / 2, y + h / 2, h / (2 * n)), c), on(join(line((x - w * 0.12, y - h / 2 + h * i / n), (x + w / 2 - 26, y - h / 2 + h * i / n), w=18) for i in range(1, n)), "ink")]
    return turned(a, deg, x, y)
f("🤗", ink(both(arch(y=95)), smile(110, -5, 75)), lambda: [fingers(-165, -195, 190, 160, 4, 62), mirrored(fingers(-165, -195, 190, 160, 4, 62))])
f("🤭", ink(both(arch(y=70))), blush, lambda: fingers(15, -165, 290, 180, 4, 8))
f("🫢", ink(dots(85, h=62)), lambda: fingers(15, -165, 290, 180, 4, 8))
f("🫣", ink(one(-105, 70), flat(60, -170).move(-70)), lambda: fingers(120, -10, 340, 250, 4, 96), bit(disc(86, 85, 40, 46), "white", 16), on(disc(86, 85, 18, 24), "ink"))
f("🤫", ink(dots(95), line((-75, -95), (75, -95), w=34)), lambda: [*bit(join(line((0, -190), (0, -15), w=84), box(-40, -300, 190, -130, 55)), "yellow"), on(join(line((75, y), (165, y), w=18) for y in (-188, -242)), "ink")])
f("🤔", ink(dots(70), brow(-160, 165, -60, 190), brow(60, 150, 160, 150), line((-70, -95), (90, -75), w=34)), body(join(line((-150, -190), (30, -170), w=62), box(-210, -330, -40, -170, 55), line((-170, -190), (-190, -90), w=56)), "yellow", 28))
f("🫡", ink(dots(50), flat(80, -130)), body(join(line((60, 165), (240, 120), w=74), line((235, 120), (330, 20), w=80), line((215, 105), (200, 55), w=44)), "yellow", 28))

# ================================================================ neutral, doubtful
f("🤐", ink(dots(90)), on(line((-150, -105), (150, -105), w=62), "ink"), on(line((-140, -105), (120, -105), w=16) + join(rect(x - 9, -128, x + 9, -82) for x in range(-130, 131, 37)), "pale"), bit(box(120, -200, 175, -85, 20), "grey", 14))
f("🤨", ink(dots(50), brow(-165, 135, -55, 125), line((50, 165), (75, 215, 140, 210, 165, 175), w=30), flat(100, -125)))
f("😐", ink(dots(), flat()))
f("😑", ink(both(dash()), flat()))
f("😶", ink(dots(45)))
e("🫥", lambda: [text(fan(disc(0, 0, 320) - disc(0, 0, 276), 1) & fan(poly([(0, 0), at(500, -9), at(500, 9)]), 12)), text(dots(45) + flat())])
e("😶‍🌫️", lambda: face(ink(dots(80))) + [body(join(disc(-190, -160, 105), disc(-40, -110, 115), disc(120, -150, 110), disc(230, -190, 85), box(-290, -290, 310, -160, 60)), "pale", 34)])
f("😏", ink(both(dash(105, 95, 48)), disc(-85, 62, 26, 30), disc(125, 62, 26, 30), line((-70, -125), (20, -145, 90, -120, 130, -60), w=36)))
f("😒", ink(both(dash(105, 95, 52)), disc(-130, 62, 27, 30), disc(80, 62, 27, 30), frown(100, -170, 60)))
f("🙄", bigs(70, 76, (0, 40), 28), ink(flat(80, -130)))
f("😬", ink(dots(85)), teeth(175, -50, 145))
e("😮‍💨", lambda: face(ink(both(dash(105, 65)), brow(-165, 120, -70, 150), brow(70, 150, 165, 120), oh(36, 36, -110))) + [body(join(disc(120, -190, 62), disc(210, -220, 80), disc(290, -190, 50)), "pale", 28)])
f("🤥", ink(dots(85), frown(90, -190, 45)), body(line((10, -5), (285, 25), w=88), "yellow", 26))
e("🫨", lambda: face(ink(dots(75, h=60)), ink(oh(60, 50))) + [text(line((-330, 170), (-345, 60, -345, -60, -330, -170), w=30).move(-28) + line((330, 170), (345, 60, 345, -60, 330, -170), w=30).move(28))])
head_arrow = lambda deg: body(join(line((-170, 0), (170, 0), w=62), line((-120, 75), (-205, 0), (-120, -75), w=62), line((120, 75), (205, 0), (120, -75), w=62)).rot(deg), "blue", 18)
f("🙂‍↔️", ink(both(dip(y=120)), smile(100, -5, 60)), lambda: head_arrow(0).__class__((*head_arrow(0)[:1], head_arrow(0)[1].move(0, -195), *head_arrow(0)[2:])))
f("🙂‍↕️", ink(both(dip(x=130, y=80)).move(-60), smile(80, -100, 60).move(-60)), lambda: ("body", head_arrow(90)[1].move(215, 0), "blue", 18))

# ================================================================ sleepy, unwell
f("😌", ink(both(dip()), smile(100, -100, 55), brow(-165, 150, -70, 170), brow(70, 170, 165, 150)))
f("😔", ink(both(dip(y=60)), frown(85, -165, 50), brow(-160, 120, -65, 155), brow(65, 155, 160, 120)))
f("😪", ink(both(dip()), oh(46, 34, -140)), tear(80, -80, 44))
f("🤤", ink(both(dip()), smile(130, -70, 85)), bit(droplet(120, -190, 48, 2.6), "sky", 18))
zed = lambda x, y, k: line((x - 40 * k, y + 45 * k), (x + 40 * k, y + 45 * k), (x - 40 * k, y - 45 * k), (x + 40 * k, y - 45 * k), w=max(28, 34 * k))
e("😴", lambda: [body(disc(-30, -40, 280), "yellow"), ink(both(dip(y=50)).move(-30), disc(-30, -150, 48, 40)), on(zed(200, 180, 1.5), "blue"), on(zed(300, 40, 0.8), "blue")])
f("🫩", ink(both(dash(105, 85, 55)), dots(60, r=26, h=26), both(line((60, 10), (85, -14, 125, -14, 150, 10), w=20)), wavy(90, -140, 24)))
mask = lambda: bit(shape((-170, -20), (0, 20), (170, -20), (150, -210), (0, -265), (-150, -210), r=20), "white", 24)
f("😷", ink(both(dip(y=110)), both(line((180, -10), (300, 70), w=24) + line((165, -190), (265, -150), w=24))), mask)
f("🤒", ink(dots(60), brow(-165, 130, -70, 160), brow(70, 160, 165, 130), flat(70, -125)), lambda: body(line((60, -125), (255, -245), w=74), "white", 26), on(line((85, -140), (180, -200), w=24), "red"))
f("🤕", ink(dots(20), frown(90, -185, 50)), lambda: bit((disc(0, 0, 278) & poly([(-330, 60), (-330, 200), (330, 330), (330, 170)])), "white", 24), on(line((-120, 160), (-60, 230), w=22) + line((-150, 215), (-40, 180), w=22), "red"))
f("🤢", ink(both(dash(105, 80, 45)), brow(-165, 120, -70, 155), brow(70, 155, 165, 120), wavy(120, -120)), c="lime")
f("🤮", ink(squint(), squint().mirror()), lambda: bit(join(disc(0, -95, 100, 75), curve((-95, -100), (95, -100), (90, -200, 150, -290, 150, -320), (-150, -320), (-150, -290, -90, -200, -95, -100))), "green", 24))
f("🤧", ink(both(dip(y=110))), lambda: body(shape((-170, -20), (-60, -60), (0, -10), (60, -60), (170, -20), (130, -260), (0, -220), (-130, -260), r=20), "white", 28), ink(line((0, -50), (0, -160), w=20)))
f("🥵", ink(both(dash(105, 80, 45)), brow(-165, 120, -70, 155), brow(70, 155, 165, 120), cup(100, -60, 80)), tongue(0, -95, 56, 115), lambda: [body(droplet(x, y, 42), "sky", 26) for x, y in ((-235, 150), (240, 60))], c="red")
f("🥶", ink(dots(70)), teeth(140, -70, 100), lambda: body(join(box(-250, -290, 250, -215, 30), *[shape((x - 28, -250), (x + 28, -250), (x, -340 + abs(x) / 4), r=6) for x in (-190, -95, 0, 95, 190)]), "white", 24), c="sky")
f("🥴", big(-110, 80, 78, (20, -15)), ink(dash(105, 75, 48), wavy(130, -120, 40), brow(60, 170, 160, 130)))
f("😵", ink(cross(), cross().mirror(), oh(56, 60, -135)))
spiral = lambda x, y, k=1.0, t=24: line((x, y), (x + 34 * k, y + 8 * k, x + 20 * k, y - 38 * k, x - 14 * k, y - 32 * k), (x - 62 * k, y - 24 * k, x - 52 * k, y + 52 * k, x + 4 * k, y + 56 * k), (x + 88 * k, y + 60 * k, x + 90 * k, y - 60 * k, x + 30 * k, y - 82 * k), w=t)
f("😵‍💫", ink(spiral(-115, 75), spiral(115, 75), wavy(120, -140)))
f("🤯", ink(dots(-10, h=56), oh(52, 56, -170)), lambda: body(join(disc(-120, 230, 85), disc(0, 270, 95), disc(120, 230, 85), box(-190, 150, 190, 240, 40)), "orange", 34), ink(line((-240, 120), (-120, 150), (-60, 105), (30, 150), (110, 105), (240, 125), w=26)))

# ================================================================ dressed up
f("🤠", ink(dots(20), smile(140, -90, 90)), lambda: body(join(line((-300, 175), (-200, 110, 200, 110, 300, 175), w=100), curve((-170, 140), (-160, 330, -90, 350, 0, 300), (90, 350, 160, 330, 170, 140))), "brown", 34), on(line((-165, 175), (-60, 150, 60, 150, 165, 175), w=34), "red"))
f("🥳", ink(both(arch(y=40)), smile(110, -80, 40)), lambda: [body(shape((-110, 205), (110, 205), (25, 335), (-25, 335), r=16), "purple", 30), on(line((-70, 235), (35, 265), w=24), "yellow"), body(line((40, -130), (250, -175), w=78), "red", 26)] + [body(disc(x, y, 34), c, 18) for x, y, c in ((-270, 230, "blue"), (270, 220, "green"), (-300, -200, "red"))])
glasses = lambda c="white": [bit(both(disc(115, 65, 95)), c, 24), on(line((-22, 75), (22, 75), w=26), "ink")]
f("🥸", glasses("white"), ink(dots(65, 115, 26, 36), both(line((50, 190), (90, 225, 150, 220, 185, 180), w=40)), both(curve((0, -85), (70, -60, 130, -100, 190, -170), (110, -190, 30, -175, 0, -130)))), lambda: bit(disc(0, -30, 55, 62), "peach", 22))
f("😎", ink(both(box(20, 5, 235, 135, 45)), line((-280, 115), (280, 115), w=38), smile(120, -110, 75)), on(both(line((70, 40), (120, 95), w=18)), "white"))
f("🤓", glasses("white"), ink(dots(65, 115, 30, 40), smile(140, -90, 90)), bit(box(-48, -205, 48, -135, 8), "white", 18))
f("🧐", ink(one(-105, 70), brow(-170, 165, -60, 150), brow(50, 200, 165, 215), frown(80, -165, 40)), bit(disc(115, 65, 92), "white", 26), ink(one(115, 65, 28, 40), line((195, 20), (215, -140), w=20)))

# ================================================================ worried
sad = lambda *more: (ink(dots(60)), *more)
upbrows = lambda y=140: both(brow(65, y + 45, 165, y))
downbrows = lambda y=130: both(brow(50, y, 165, y + 55, 34))
f("😕", ink(dots(), line((-100, -150), (-40, -120, 50, -95, 110, -95), w=36)))
f("🫤", ink(dots(), line((-120, -140), (-50, -85, 40, -170, 120, -95), w=36)))
f("😟", ink(dots(50), upbrows(125), frown(110, -175, 75)))
f("🙁", ink(dots(60), frown(110, -160, 70)))
f("😮", ink(dots(85), oh(62, 72)))
f("😯", ink(dots(70), upbrows(150), oh(44, 48)))
f("😲", ink(dots(80, h=58)), ink(both(brow(60, 205, 150, 205))), [on(oh(95, 100, -140), "ink"), on(oh(60, 34, -88), "white")])
f("😳", bigs(70, 80), blush, ink(flat(60, -140)))
f("🫪", bigs(60, 88, (0, 0), 20), ink(both(brow(60, 200, 160, 215)), wavy(130, -140, 30)))
glossy = lambda y=60: [ink(both(disc(112, y, 84))), on(both(disc(90, y + 30, 28)) + both(disc(138, y - 28, 16)), "white")]
f("🥺", glossy(50), ink(upbrows(160), frown(60, -160, 40)))
f("🥹", glossy(60), on(both(line((55, -10), (90, -40, 140, -40, 170, -10), w=30)), "sky"), ink(upbrows(165), smile(90, -110, 55)))
f("😦", ink(dots(70), wail(95, -205, 110)))
f("😧", ink(dots(60), upbrows(140), wail(95, -205, 110)))
night = lambda: on((disc(0, 0, 277) & above(60)), "sky")
f("😨", night, ink(dots(60), upbrows(140), wail(100, -205, 110)))
f("😰", night, ink(dots(60), upbrows(140), wail(95, -200, 100)), sweat(-230, -20))
f("😥", ink(dots(60), upbrows(135), frown(95, -170, 60)), sweat(-215, -30, 48))
f("😢", ink(dots(60), upbrows(130), frown(95, -175, 65)), tear(150, -70, 50))
f("😭", lambda: on(both(rect(62, -330, 148, 60)) & disc(0, 0, 277), "sky"), ink(both(dip(y=85)), wail(85, -190, 150)))
f("😱", night, ink(both(disc(100, 80, 44, 62)), disc(0, -140, 60, 95)), lambda: [body(join(line((x, -270), (x * 0.86, -60), w=74), box(min(x, x * 1.1) - 60, -340, max(x, x * 1.1) + 60, -220, 50)), "yellow", 26) for x in (-215, 215)])
f("😖", ink(squint(), squint().mirror(), line((-120, -150), (-60, -95), (0, -150), (60, -95), (120, -150), w=34)))
f("😣", ink(squint(), squint().mirror(), frown(95, -170, 60)))
f("😞", ink(both(dip(y=70)), upbrows(130), frown(105, -175, 70)))
f("😓", ink(both(dip(y=70)), upbrows(130), frown(95, -175, 65)), sweat())
f("😩", ink(both(line((55, 30), (150, 60), w=34) + line((55, 30), (120, 100), w=34)), upbrows(140), wail(130, -200, 140)))
f("😫", ink(squint(), squint().mirror(), wail(130, -205, 150)))
f("🥱", ink(both(dip(y=110)), disc(0, -80, 80, 95)), lambda: fingers(-20, -205, 270, 170, 4, 10))

# ================================================================ angry
f("😤", ink(both(dip(y=85)), downbrows(140), frown(90, -165, 45)), lambda: [body(join(disc(s * 150, -190, 55), disc(s * 225, -215, 65), disc(s * 295, -190, 42)), "pale", 26) for s in (-1, 1)])
f("😡", ink(dots(50), downbrows(110), frown(115, -180, 75)), c="red")
f("😠", ink(dots(50), downbrows(110), frown(115, -180, 75)))
f("🤬", ink(dots(60), downbrows(120), box(-235, -205, 235, -75, 24)), on(line((-180, -170), (-130, -110), w=20) + line((-180, -110), (-130, -170), w=20) + star(5, 40, 0.45, x=-55, y=-140) + line((20, -110), (20, -145), w=22) + disc(20, -172, 13) + line((80, -160), (120, -120), w=20) + line((80, -120), (120, -160), w=20) + ring(180, -140, 24, 18), "white"), c="red")
horns = lambda c: body(both(curve((90, 240), (170, 270, 240, 320, 270, 350), (290, 260, 270, 180, 200, 130))), c, 34)
e("😈", lambda: [horns("purple"), *face(ink(dots(50), downbrows(115), smile(140, -80, 95)), c="purple")])
e("👿", lambda: [horns("purple"), *face(ink(dots(50), downbrows(115), frown(115, -180, 75)), c="purple")])
skull = lambda: [body(join(disc(0, 60, 265, 245), box(-140, -300, 140, -60, 50)), "white"), ink(both(disc(110, 40, 72, 78)), shape((0, -50), (-22, -100), (22, -100), r=10), *[line((x, -225), (x, -300), w=22) for x in (-55, 0, 55)])]
e("💀", skull)

# ================================================================ characters
e("💩", lambda: [body(join(box(-300, -300, 300, -110, 90), box(-225, -170, 225, 60, 90), curve((-150, 20), (-150, 180, -20, 170, -30, 320), (90, 290, 160, 180, 150, 20))), "brown"), *[x for s in (-1, 1) for x in big(s * 85, -20, 58, (0, 0), 24)], on(cup(110, -130, 95), "white")])
e("🤡", lambda: [body(both(join(disc(270, 60, 95), disc(265, -60, 75), disc(215, 170, 80))), "red", 34), body(disc(0, 0, 285), "cream"), on(both(disc(110, 80, 62, 88)), "sky"), ink(dots(80, 110, 30, 46)), on(cup(180, -80, 160), "red"), on(cup(125, -100, 90), "white"), *bit(disc(0, -15, 62), "red", 20)])
ogre = lambda c: [body(both(shape((120, 230), (290, 335), (250, 120), r=14)), "tan", 30), body(disc(0, -10, 300, 300), c), *[x for s in (-1, 1) for x in big(s * 115, 60, 70, (0, 0), 28, "yellow")], ink(both(line((35, 125), (180, 195), w=46))), on(box(-170, -240, 170, -110, 50), "ink"), on(both(shape((110, -200), (150, -200), (130, -80), r=8)) + box(-70, -165, 70, -128, 8), "white")]
e("👹", lambda: [*ogre("red"), *bit(disc(0, -45, 62, 45), "red", 20)])
e("👺", lambda: [body(disc(0, 0, 295, 318), "red"), *[x for s in (-1, 1) for x in big(s * 125, 85, 62, (0, 0), 24, "yellow")], ink(both(line((50, 165), (200, 220), w=46)), both(curve((30, -150), (110, -140, 170, -170, 210, -230), (130, -230, 60, -210, 30, -190)))), body(line((0, 10), (0, -150), w=110), "red", 28)])
ghost = lambda: curve((0, 325), (170, 325, 240, 190, 235, 20), (330, 60), (300, -40, 255, -90, 235, -90), (240, -200, 270, -260, 290, -310), (200, -330, 170, -270, 120, -260), (70, -330, -30, -330, -80, -260), (-140, -330, -200, -330, -290, -300), (-240, -240, -235, -160, -235, -90), (-260, -90, -300, -40, -330, 60), (-235, 20), (-240, 190, -170, 325, 0, 325))
e("👻", lambda: [body(ghost(), "white"), ink(one(-85, 130, 34, 48), one(85, 130, 42, 58), cup(95, 35, 100)), *bit(curve((-45, -20), (45, -20), (45, -130, -45, -130, -45, -20)), "red", 18)])
e("👽", lambda: [body(curve((0, 325), (220, 325, 290, 190, 270, 40), (250, -110, 120, -320, 0, -320), (-120, -320, -250, -110, -270, 40), (-290, 190, -220, 325, 0, 325)), "mint"), ink(disc(-120, 20, 62, 105).rot(38, -120, 20), disc(120, 20, 62, 105).rot(-38, 120, 20), smile(60, -190, 35, 26))])
e("👾", lambda: [body(join(rect(-200, -140, 200, 180), rect(-310, -60, 310, 60), rect(-260, 0, 260, 120), rect(-200, 170, -120, 290), rect(120, 170, 200, 290), rect(-260, -260, -140, -100), rect(140, -260, 260, -100)), "purple"), on(both(rect(70, 20, 140, 110)) + rect(-90, -95, 90, -50), "white")])
e("🤖", lambda: [body(join(line((0, 200), (0, 290), w=60), disc(0, 285, 55)), "red", 26), body(both(box(230, -70, 325, 90, 30)), "grey", 30), body(box(-255, -280, 255, 220, 60), "pale"), *[x for s in (-1, 1) for x in bit(disc(s * 115, 70, 66), "yellow", 26)], ink(box(-160, -190, 160, -80, 20)), on(join(rect(x - 34, -165, x + 34, -105) for x in (-110, -37, 37, 110)).scale(0.92, 1, 0, 0), "white")])

# ================================================================ cats
ears = lambda c: body(both(shape((70, 220), (245, 315), (275, 80), r=22)), c)
whisk = both(line((190, -45), (285, -20), w=20) + line((190, -90), (285, -100), w=20))
cat = lambda *p, c="yellow": [ears(c), on(both(shape((140, 215), (222, 258), (235, 150), r=8)), "peach"), body(disc(0, -20, 300, 280), c), on(whisk, "ink"), on(shape((-24, 0), (24, 0), (0, -26), r=10), "ink"), *p]
cx = lambda ch, *p: e(ch, lambda: cat(*[q() if callable(q) else q for q in p]))
mew = lambda y=-45, w=70: line((-w, y - 25), (-w * 0.8, y - 62, -10, y - 62, 0, y - 10), (10, y - 62, w * 0.8, y - 62, w, y - 25), w=28)
cx("😺", ink(dots(85, r=30, h=46)), grin(115, -65, 130, False))
cx("😸", ink(both(arch(y=70))), teeth(120, -65, 90))
cx("😹", ink(both(arch(y=70))), grin(110, -65, 130, False), body(both(droplet(255, 0, 52).rot(28, 255, 0)), "sky", 26))
cx("😻", hearts(85, 0.27), grin(105, -65, 120, False))
cx("😼", ink(both(dash(105, 110, 48)), dots(82, r=26, h=28), line((-60, -110), (20, -125, 80, -100, 110, -55), w=30)))
cx("😽", ink(both(dip(y=100)), kiss(0, -110).scale(0.8, 0.8, 0, -110)), on(both(disc(180, 0, 36, 24)), "peach"))
cx("🙀", ink(both(disc(105, 85, 36, 54)), disc(0, -135, 48, 72)), lambda: [body(box(s * 225 - 50, -310, s * 225 + 50, -110, 48), "yellow", 26) for s in (-1, 1)])
cx("😿", ink(dots(80, r=30, h=46), upbrows(140), mew()), tear(140, -40, 42))
cx("😾", ink(dots(70, r=30, h=44), downbrows(120), frown(70, -150, 45, 30)))

# ================================================================ three monkeys
monkey = lambda: [body(both(disc(255, 20, 80)), "brown", 34), on(both(disc(265, 20, 34)), "tan"), body(disc(0, 20, 265, 290), "brown"), on(join(both(disc(85, 80, 110)), disc(0, -110, 160, 130)), "tan")]
paws = lambda x, y, deg: [body(join(box(x - 95, y - 60, x + 95, y + 60, 55), *[line((x + 30, y + dy), (x + 112, y + dy), w=42) for dy in (-38, 0, 38)]).rot(deg, x, y), "brown", 28)]
e("🙈", lambda: [*monkey(), ink(smile(70, -110, 45, 28), disc(-22, -60, 12), disc(22, -60, 12)), *paws(-110, 80, 14), *[q for q in mirrored(paws(-110, 80, 14))]])
e("🙉", lambda: [*monkey(), ink(dots(80, 80, 28, 38), disc(-22, -40, 12), disc(22, -40, 12), cup(80, -100, 80)), *paws(-265, 40, 70), *mirrored(paws(-265, 40, 70))])
e("🙊", lambda: [*monkey(), ink(dots(90, 80, 28, 38), disc(-22, -20, 12), disc(22, -20, 12)), *paws(-85, -130, 14), *mirrored(paws(-85, -130, 14))])

# ================================================================ hearts
for ch, c in (("🩷", "pink"), ("🧡", "orange"), ("💛", "yellow"), ("💚", "green"), ("💙", "blue"), ("🩵", "sky"), ("💜", "purple"), ("🤎", "brown"), ("🖤", "ink"), ("🩶", "grey"), ("🤍", "white")):
    e(ch, lambda c=c: [body(heart(1.04), c)])
e("💌", lambda: [body(box(-320, -230, 320, 230, 40), "pale"), ink(line((-275, 185), (0, -10), (275, 185), w=30)), *bit(heart(0.42, 0, -40), "red", 26)])
e("💘", lambda: [body(heart(0.95), "red"), body(line((-290, -230), (270, 210), w=62), "blue", 18), body(shape((210, 285), (320, 270), (305, 165), r=14), "blue", 22), body(shape((-250, -180), (-320, -180), (-330, -300), (-215, -300), (-215, -230), r=12), "blue", 22)])
e("💝", lambda: [body(heart(1.04), "pink"), on(line((-250, 180), (240, -110), w=52), "yellow"), *bit(join(disc(-95, 165, 72, 48).rot(35, -95, 165), disc(35, 190, 72, 48).rot(-65, 35, 190), disc(-30, 100, 34)), "yellow", 22)])
e("💖", lambda: [body(heart(0.9, -10, -20), "pink"), *[body(star(4, r, 0.35, x=x, y=y).grow(6), "yellow", 22) for x, y, r in ((235, 225, 120), (-265, -190, 90), (250, -170, 70))]])
e("💗", lambda: [body(heart(1.06), "pink"), on(heart(0.66), "rose"), on(heart(0.36), "pink")])
e("💓", lambda: [body(heart(0.74, 0, -10), "pink"), text(both(line((235, 210), (330, 110, 320, -30, 250, -130), w=34)) + both(line((60, 290), (110, 330, 180, 320, 210, 290), w=32)))])
e("💞", lambda: [body(heart(0.68, 85, 70), "pink"), body(heart(0.5, -130, -80), "pink"), text(line((-240, 130), (-210, 240, -130, 290, -60, 290), w=32) + line((230, -130), (200, -230, 110, -290, 30, -285), w=32))])
e("💕", lambda: [body(heart(0.72, 90, 85), "pink"), body(heart(0.55, -130, -120), "pink")])
e("💟", lambda: [body(box(-310, -310, 310, 310, 90), "purple"), on(heart(0.72), "white")])
crack = lambda: poly([(-15, 400), (45, 150), (-50, 40), (45, -60), (-25, -400), (25, -400), (95, -50), (0, 45), (95, 150), (35, 400)])
e("💔", lambda: [body((heart(1.04) & (poly([(-15, 400), (45, 150), (-50, 40), (45, -60), (-25, -400), (-900, -400), (-900, 400)]))).move(-24), "red"), body((heart(1.04) & poly([(35, 400), (95, 150), (0, 45), (95, -50), (25, -400), (900, -400), (900, 400)])).move(24), "red")])
flame = lambda k=1.0, x=0, y=0: curve((20, 325), (40, 200, 250, 130, 235, -90), (225, -250, 110, -325, 0, -325), (-130, -325, -235, -230, -235, -80), (-235, 20, -190, 90, -140, 140), (-125, 90, -100, 60, -70, 50), (-90, 170, -40, 270, 20, 325)).scale(k).move(x, y)
e("❤️‍🔥", lambda: [body(flame(1.05, 0, 10), "orange"), body(heart(0.62, 0, -95), "red", 34)])
e("❤️‍🩹", lambda: [body(heart(1.04), "red"), *bit(box(-250, -65, 250, 75, 60).rot(-28, 0, 0), "cream", 24), on(join(disc(x, y, 13) for x in (-28, 28) for y in (-24, 32)).rot(-28), "ink")])

# ================================================================ feelings
e("💋", lambda: [body(join(curve((-315, 20), (-200, 90, -120, 200, -60, 200), (-30, 200, -15, 175, 0, 160), (15, 175, 30, 200, 60, 200), (120, 200, 200, 90, 315, 20), (200, -60, 120, -200, 0, -200), (-120, -200, -200, -60, -315, 20))), "red"), on(line((-230, 20), (-100, 45, -60, 10, 0, 20), (60, 10, 100, 45, 230, 20), w=40), "wine")])
e("💯", lambda: [on(join(line((-265, 130), (-205, 190), (-230, -70), w=62), (ring(-55, 60, 100, 60).scale(0.75, 1.25, -55, 60)), ring(165, 90, 100, 60).scale(0.75, 1.25, 165, 90)), "red"), on(line((-260, -190), (240, -130), w=48) + line((-200, -280), (200, -230), w=44), "red")])
e("💢", lambda: [on(fan(line((60, 270), (60, 110, 110, 60, 270, 60), w=78), 4), "red")])
e("💥", lambda: [body(star(9, 330, 0.62).grow(6), "orange"), on(star(9, 190, 0.6), "yellow")])
e("💫", lambda: [body(star(5, 225, 0.48, x=70, y=70).grow(10), "yellow"), on(line((-130, 230), (-300, 150, -330, -90, -190, -210), (-90, -300, 60, -300, 160, -240), w=48), "orange")])
e("💦", lambda: [body(droplet(-150, -120, 105).rot(38, -150, -120), "sky"), body(droplet(60, 60, 115).rot(-20, 60, 60), "sky"), body(droplet(215, -190, 75).rot(-45, 215, -190), "sky", 34)])
e("💨", lambda: [body(join(disc(-200, 60, 105), disc(-150, -80, 100), disc(-40, 0, 120)), "pale"), text(join(line((110, 95), (310, 95), w=44), line((120, 0), (260, 0), w=44), line((60, -110), (300, -110), w=44)))])
e("🕳️", lambda: [body(disc(0, -40, 320, 165), "ink")])
bubble = lambda c, tail=-1: body(join(box(-315, -170, 315, 280, 130), shape((tail * 200, -130), (tail * 60, -130), (tail * 220, -290), r=14)), c)
e("💬", lambda: [bubble("white"), ink(disc(-140, 55, 38), disc(0, 55, 38), disc(140, 55, 38))])
e("🗨️", lambda: [bubble("sky")])
e("👁️‍🗨️", lambda: [bubble("white", 1), ink(curve((-230, 55), (-120, 215, 120, 215, 230, 55), (120, -105, -120, -105, -230, 55))), on(curve((-185, 55), (-95, 175, 95, 175, 185, 55), (95, -65, -95, -65, -185, 55)), "white"), on(disc(0, 55, 72), "blue"), ink(disc(0, 55, 34))])
e("🗯️", lambda: [body(star(11, 330, 0.72).scale(1, 0.85), "red")])
e("💭", lambda: [body(join(disc(-160, 90, 130), disc(0, 160, 145), disc(170, 90, 135), disc(-60, 20, 130), disc(90, 10, 130)), "white"), body(disc(-190, -180, 66), "white", 34), body(disc(-275, -285, 42), "white", 28)])
e("💤", lambda: [on(zed(-130, -140, 2.6), "blue"), on(zed(110, 60, 1.8), "blue"), on(zed(250, 220, 1.2), "blue")])
e("🫯", lambda: [body(join(disc(-110, -20, 140), disc(-215, 100, 95), disc(120, 40, 150), disc(235, -80, 95), disc(0, -110, 150)), "pale"), *[body(star(4, r, 0.4, x=x, y=y).grow(6), c, 22) for x, y, r, c in ((-60, 250, 100, "yellow"), (230, 235, 80, "red"), (-265, -210, 80, "red"), (200, -250, 80, "yellow"))], ink(spiral(-60, -10, 1.0, 26), line((90, 60), (170, -10), w=26), line((90, -10), (170, 60), w=26))])

# ================================================================ Unicode 18: a face with cracks
f("\U0001FAEB", ink(dots(60), smile(120, -80, 75)), ink(line((-60, 300), (-25, 210), (-80, 170), (-40, 110), w=20), line((-25, 210), (30, 180), w=18), line((300, 30), (215, 5), (235, -60), (160, -85), w=20), line((215, 5), (185, 45), w=18),
                                                        line((-215, -215), (-165, -160), (-205, -105), (-160, -70), w=20), line((60, -300), (45, -240), (85, -215), w=20)))
