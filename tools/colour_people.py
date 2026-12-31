"""Arbux Colour: hands, body parts and people.

People are put together from parts: person() is a head and shoulders, figure() a whole body from its joints. "m", "w" and "p" (man,
woman, neither) change the hair only. Default skin is yellow; "skin" and "skinb" take the skin tones.
"""
from colour_kit import (EMOJI, above, at, below, bit, body, box, curve, disc, droplet, e, fan, heart, join, left, line, mini, mirrored,
                        moved, on, poly, rect, recolour, right, ring, shape, sized, star, text, turned)
import colour_food, colour_nature, colour_objects, colour_smileys, colour_travel  # noqa: F401, E401  (props use their emoji)

both = lambda a: a + a.mirror()
ink = lambda *a: on(join(a), "ink")
white = lambda *a: on(join(a), "white")
d = lambda ch, *p: e(ch, lambda: [q() if callable(q) else q for q in p])
dotsat = lambda r, *ps: join(disc(x, y, r) for x, y in ps)
prop = lambda ch, k, x, y, deg=0: mini(turned(EMOJI[ch](), deg), k, x, y)          # another emoji, held or worn
skin = lambda a, rim=28: body(a, "skin", rim)

# ================================================================ hands: palm towards us, fingers up
XS = (-126, -42, 42, 126)


def hand(up=(1, 1, 1, 1), thumb="out", spread=0, across=False):
    """up: how far each finger is raised (0 folded, 1 straight). thumb: out, in (over folded fingers) or up."""
    a = box(-170, -300, 170, 30, 90); H = (215, 270, 260, 190)
    for x, u, h in zip(XS, up, H):
        if u:
            a = a + line((x, -60), (x + (x * spread), 40 + h * u), w=78)
        else:
            a = a + line((x, -40), (x, 20), w=82)
    if thumb == "out":
        a = a + line((120, -190), (285, -20), w=80)
    if thumb == "up":
        a = a + line((-130, -150), (-290, 40), w=80)
    p = [skin(a)]
    folded = [i for i, u in enumerate(up) if not u]
    if folded:
        p.append(ink(*[line(((XS[i] + XS[i + 1]) / 2, 20), ((XS[i] + XS[i + 1]) / 2, -90), w=18) for i in folded if i + 1 in folded], line((XS[folded[0]] - 30, -100), (XS[folded[-1]] + 30, -100), w=18)))
    if thumb == "in":
        p += bit(line((150, -190), (-50, -110), w=82), "skin", 20)
    return p


motion = lambda *arcs: text(join(line(*[at(r, a, x, y) for a in range(a0, a1 + 1, 10)], w=30) for x, y, r, a0, a1 in arcs))
d("✋", lambda: hand()); d("🤚", lambda: [*mirrored(hand()), ink(*[line((x, 0), (x, -40), w=18) for x in (-84, 0, 84)])])
d("🖐️", lambda: hand(spread=0.75)); d("👋", lambda: [*turned(sized(hand(spread=0.3), 0.9), 18), motion((0, 0, 325, 150, 180), (0, 0, 325, 330, 350))])
d("🖖", lambda: [skin(join(box(-170, -300, 170, 30, 90), line((-126, -60), (-215, 235), w=78), line((-45, -60), (-125, 290), w=78), line((45, -60), (125, 290), w=78), line((126, -60), (215, 235), w=78), line((120, -190), (290, -60), w=78)))])
side = lambda: [skin(join(box(-330, -100, -60, 130, 60), line((-120, 80), (60, 150), (150, 90), w=80), line((-100, 40), (300, 20), w=78), line((-100, -20), (310, -55), w=74), line((-100, -70), (230, -120), w=70))), ink(line((-20, 0), (230, -14), w=18))]
d("🫱", side); d("🫲", lambda: mirrored(side()))
flat_ = lambda: [skin(join(box(-310, -60, -60, 120, 70), line((-100, 70), (150, 60), (300, -20), w=92), line((-60, 60), (60, 160), w=74), line((-100, 0), (120, -10), (230, -80), w=80)))]
d("🫳", flat_); d("🫴", lambda: [skin(join(box(-310, -120, -60, 60, 70), line((-100, -60), (150, -70), (310, 0), w=92), line((-60, 0), (60, 100), w=74), line((-100, 0), (120, 0), (230, 60), w=78)))])
push = lambda: [*moved(mini(mirrored(hand()), 0.88), -30, 0), text(join(line((x, 150), (x, -90), w=32) for x in (205, 290)))]
d("🫷", push); d("🫸", lambda: mirrored(push()))
d("👌", lambda: [skin(join(box(-60, -310, 170, 20, 80), line((-10, -60), (-10, 300), w=78), line((75, -60), (100, 290), w=76), line((140, -80), (195, 210), w=74), ring(-125, 0, 95, 78))), ink(line((-10, -40), (-60, -110), w=18))])
d("🤌", lambda: [skin(join(line((0, -300), (0, -120), w=150), curve((-75, -190), (-240, -90, -190, 60, -120, 130), (-70, 270), (70, 270), (150, 130), (230, 40, 200, -110, 75, -190)))), ink(line((-20, 235), (-60, 80), w=18), line((30, 235), (80, 80), w=18)), *bit(line((-130, -60), (-60, 70), (0, 235), w=76), "skin", 20)])
d("🤏", lambda: [skin(join(box(-20, -310, 230, 30, 90), line((20, -20), (-90, 160), (-190, 140), w=80), line((20, -120), (-170, -40), w=80))), ink(line((70, 0), (190, 0), w=18), line((70, -70), (190, -70), w=18), line((70, -140), (190, -140), w=18))])
d("✌️", lambda: hand((1, 1, 0, 0), "in", 0.6)); d("🤟", lambda: hand((1, 0, 0, 1), "out")); d("🤘", lambda: hand((1, 0, 0, 1), "in")); d("🤙", lambda: hand((1, 0, 0, 0), "out", 0.7))
d("🤞", lambda: [skin(join(box(-170, -300, 170, 30, 90), line((-110, -40), (20, 290), w=78), line((42, -40), (42, 20), w=82), line((126, -40), (126, 20), w=82))), *bit(line((0, -40), (-90, 280), w=78), "skin", 20), ink(line((84, 20), (84, -90), w=18), line((12, -100), (150, -100), w=18)), *bit(line((150, -190), (-50, -110), w=82), "skin", 20)])
d("🫰", lambda: [skin(join(box(-60, -310, 190, 60, 90), line((40, 0), (-110, 210), w=80), line((-20, -100), (-10, 230), w=80))), ink(line((60, -20), (165, -20), w=18), line((60, -100), (165, -100), w=18)), on(heart(0.2, -150, 310 - 20), "red")])
point = lambda deg=0: turned([skin(join(box(-150, -300, 170, 30, 80), line((-100, -40), (-100, 285), w=86), line((-120, -120), (-215, -60), w=74))), ink(*[line((x, 0), (x, -90), w=18) for x in (40, 105)], line((-30, 0), (-30, -100), w=18))], deg)
d("👆", point); d("👉", lambda: mirrored(point(90))); d("👈", lambda: point(90)); d("👇", lambda: point(180))
d("☝️", lambda: mirrored(hand((0, 0, 0, 1), "in"))); d("🖕", lambda: hand((0, 1, 0, 0), "in"))
d("🫵", lambda: [skin(join(box(-190, -230, 230, 170, 100), line((-110, -110), (-270, 50), w=84))), ink(*[line((80, y), (185, y), w=18) for y in (75, -20, -115)]), *bit(disc(-50, 10, 112, 118), "skin", 22), ink(line((-100, 40), (-90, 85, -10, 85, 0, 40), w=16))])
thumb = lambda: [body(box(-325, -260, -190, 60, 20), "blue", 30), skin(join(box(-220, -260, 200, 60, 70), line((-120, 20), (-10, 140), (0, 270), w=100))), ink(line((60, -25), (190, -25), w=18), line((60, -105), (190, -105), w=18), line((60, -185), (175, -185), w=18))]
d("👍", thumb); d("👎", lambda: [(p[0], p[1].flip(), *p[2:]) for p in thumb()])
fist = lambda: [skin(join(box(-200, -310, 200, 200, 90))), ink(*[line((x, 150), (x, 0), w=18) for x in (-90, 0, 90)], line((-160, -10), (160, -10), w=18)), *bit(line((170, -120), (-60, -80), w=92), "skin", 20)]
d("✊", fist); d("👊", lambda: [skin(box(-240, -200, 240, 190, 110)), ink(*[line((x, 145), (x, 10), w=18) for x in (-105, 0, 105)], line((-190, 0), (190, 0), w=18)), *bit(line((170, -110), (-80, -90), w=88), "skin", 20)])
side_fist = lambda: [skin(join(box(-250, -180, 130, 180, 90), box(60, -130, 325, 110, 40))), ink(*[line((-205, y), (-60, y), w=18) for y in (85, 0, -85)]), *bit(line((60, 110), (-90, 60), w=80), "skin", 20)]
d("🤛", side_fist); d("🤜", lambda: mirrored(side_fist()))
d("👏", lambda: [*moved(turned(mini(mirrored(hand()), 0.82), 25), 70, -10), *moved(turned(mini(hand(), 0.82), 32), -60, -50), motion((0, 60, 300, 55, 75), (0, 60, 300, 85, 95))])
d("🙌", lambda: [*moved(mini(mirrored(hand(spread=0.2)), 0.62), -170, -60), *moved(mini(hand(spread=0.2), 0.62), 170, -60), text(line((0, 160), (0, 300), w=32) + both(line((50, 200), (90, 310), w=30)))])
d("🫶", lambda: [skin(both(join(line((250, -300), (190, -60), w=150), line((200, -60), (210, 170, 120, 270, 0, 130), w=88), line((170, -70), (0, -160), w=80)))), ink(line((0, 175), (0, 100), w=18), line((0, -130), (0, -190), w=18))])
d("👐", lambda: [*moved(turned(mini(hand(spread=0.25), 0.68), 25), -165, 0), *moved(turned(mini(mirrored(hand(spread=0.25)), 0.68), -25), 165, 0)])
d("🤲", lambda: [*moved(turned(mini(mirrored(hand(spread=0.1)), 0.78), 6), -142, -10), *moved(turned(mini(hand(spread=0.1), 0.78), -6), 142, -10)])
d("🤝", lambda: [body(join(box(-330, -170, -150, 150, 50), line((-180, 60), (40, 90), (160, 0), w=130), *[line((-60, -20), (x, y), w=78) for x, y in ((20, -190), (100, -160), (170, -110))]), "skin", 28), body(join(box(150, -170, 330, 150, 50), line((190, 40), (40, 90), (-90, -20), w=100), line((190, 0), (180, -60), w=150)), "skinb", 28), ink(line((20, -110), (60, -160), w=18), line((90, -80), (130, -130), w=18))])
palms = lambda: [*moved(turned([skin(join(line((8, -200), (4, -30), w=150), line((-26, -60), (-14, 292), w=92), line((40, -70), (44, 150), w=78))), ink(line((26, 40), (22, 190), w=16)), body(box(-88, -320, 104, -195, 16), "blue", 26)], 8), 98, -10)]
# Two hands that meet at the fingertips, with air between the palms (Roger, 2026-12-31): pressed flat they looked like one blade
d("🙏", lambda: [*mirrored(palms()), *palms(), ink(line((0, 262), (0, 40), w=18))])
d("✍️", lambda: [*moved(turned(mini(EMOJI["🖊️"](), 0.8), -8), -40, 40), skin(join(box(-60, -260, 260, 20, 100), line((40, 0), (-90, -50), w=80), line((20, -100), (-110, -130), w=80))), ink(line((60, -20), (150, -60), w=18)), text(line((-310, -290), (-180, -290), w=34))])
d("💅", lambda: [*moved(turned([skin(join(box(-170, -260, 170, 0, 80), *[line((x, -40), (x, 180), w=80) for x in XS])), on(join(box(x - 26, 110, x + 26, 205, 24) for x in XS), "pink")], 20), -40, -40), *moved(turned([body(box(-40, 0, 40, 170, 10), "dark", 24), body(line((0, 0), (0, -60), w=50), "pink", 14)], -30), 200, 190)])
d("🤳", lambda: [skin(join(line((310, -310), (150, -60), w=150), line((130, -60), (-20, 60), w=170))), *moved(turned(mini(EMOJI["📱"](), 0.62), 20), -110, 110), *bit(join(line((40, 0), (-60, -30), w=66), line((80, 80), (-20, 60), w=66)), "skin", 18)])
d("💪", lambda: [skin(join(line((-150, 230), (-240, -80), w=140), curve((-300, -120), (-330, -290, 60, -330, 310, -230), (330, -60, 180, 130, 30, 40), (-60, -10, -160, 60, -200, 40)), box(-190, 150, 20, 310, 60))), ink(line((-110, -90), (-60, -60, 0, -60, 40, -100), w=22), line((-60, 220), (10, 220), w=18))])
d("🦾", lambda: recolour([body(p[1], "grey", p[3]) if p[0] == "body" else p for p in EMOJI["💪"]()]) + [ink(line((-300, -90), (-170, -50), w=22)), on(disc(110, -120, 44), "red")])
leg = lambda c: [body(join(line((-110, 300), (80, 60), (20, -240), w=170), line((20, -240), (-180, -260), w=130)), c, 34)]
d("🦵", lambda: leg("skin")); d("🦿", lambda: [body(join(line((-110, 290), (80, 60), w=170)), "grey", 34), body(line((80, 40), (30, -220), w=90), "grey", 28), body(join(line((40, -260), (-180, -270), w=100)), "dark", 28), on(disc(70, 55, 44), "red")])
d("🦶", lambda: [skin(join(line((60, 310), (60, -120), w=190), curve((-30, 0), (-150, -90, -320, -140, -310, -250), (-300, -300), (150, -300), (170, -200, 150, -80, 150, 0)))), ink(*[line((x, -250), (x, -210), w=18) for x in (-240, -180, -120)])])
ear_ = lambda: [skin(curve((-120, 60), (-190, 300, 210, 420, 230, 110), (240, -30, 100, -60, 80, -160), (60, -330, -150, -340, -170, -200))), ink(line((-40, 80), (-60, 240, 130, 250, 120, 110), (110, 30, 30, 20, 20, -60), w=26), line((-60, -120), (0, -130, 20, -80, -20, -40), w=26))]
d("👂", ear_); d("🦻", lambda: [*ear_(), body(line((-90, 60), (-170, 180), (-120, 300), w=80), "sky", 22)])
d("👃", lambda: [skin(curve((-10, 310), (60, 310), (60, 100, 90, 0, 200, -90), (290, -230, 150, -290, 60, -240), (-10, -290, -90, -280, -110, -230), (-250, -290, -290, -120, -170, -60), (-60, 40, -20, 160, -10, 310))), ink(line((-110, -170), (-70, -140), w=26), line((90, -140), (130, -170), w=26))])
d("🧠", lambda: [body(join(disc(-140, 100, 150), disc(30, 160, 150), disc(180, 60, 135), disc(-190, -50, 125), disc(150, -80, 130), disc(-20, 0, 200), line((60, -120), (90, -270), w=110)), "rose"), on(line((-90, 230), (-60, 130), (-160, 60), w=24) + line((90, 220), (60, 100), (170, 60), w=24) + line((-220, -60), (-100, -40), (-60, -120), w=24) + line((0, 30), (120, -20), (190, -70), w=24), "wine")])
d("🫀", lambda: [body(join(line((60, 140), (60, 280), w=88), line((-70, 160), (-90, 270), w=80)), "blue", 26), body(line((-10, 120), (0, 310, 150, 310, 220, 210), w=88), "red", 26), body(curve((-180, 170), (-20, 210, 240, 200, 250, 0), (250, -170, 80, -300, 0, -320), (-150, -230, -330, 60, -180, 170)), "red"), on(line((-60, 100), (20, 0, 0, -100, 60, -170), w=28) + line((10, -20), (110, 20), w=24), "wine")])
d("🫁", lambda: [text(line((0, 320), (0, 110), w=54) + both(line((0, 120), (90, 20), w=40))), body(both(curve((90, 220), (190, 200, 310, -40, 310, -240), (300, -310, 200, -290, 70, -190), (50, -60, 40, 200, 90, 220))), "rose"), on(both(line((110, 40), (200, -40), (220, -140), w=22) + line((160, 0), (130, -110), w=22)), "wine")])
d("🦷", lambda: [body(curve((0, 210), (150, 310, 290, 220, 250, 20), (210, -120, 220, -320, 120, -310), (60, -300, 70, -110, 0, -110), (-70, -110, -60, -300, -120, -310), (-220, -320, -210, -120, -250, 20), (-290, 220, -150, 310, 0, 210)), "white"), on(line((-160, 120), (-150, 170, -120, 190, -90, 190), w=30), "sky")])
d("🦴", lambda: turned([body(join(line((-190, 0), (190, 0), w=130), *[disc(x, y, 90) for x in (-230, 230) for y in (-68, 68)]), "cream")], 40))
eye = lambda x, w=140, h=210, look=-30, c="white": [body(disc(x, 0, w, h), c), ink(disc(x + look, -10, 52, 80))]
d("👀", lambda: [*eye(-160), *eye(160)])
d("👁️", lambda: [body(curve((-325, 0), (-170, 260, 170, 260, 325, 0), (170, -260, -170, -260, -325, 0)), "white"), on(disc(0, 0, 135), "blue"), ink(disc(0, 0, 66)), white(disc(-40, 45, 24))])
d("👅", lambda: [body(curve((-190, 300), (190, 300), (190, -60), (180, -330, -180, -330, -190, -60)), "red"), on(line((0, 240), (0, -120), w=28), "wine")])
lips = lambda: curve((-315, 30), (-200, 100, -120, 200, -60, 200), (-30, 200, -15, 175, 0, 160), (15, 175, 30, 200, 60, 200), (120, 200, 200, 100, 315, 30), (200, -80, 120, -210, 0, -210), (-120, -210, -200, -80, -315, 30))
d("👄", lambda: [body(lips(), "red"), white(curve((-190, 30), (-100, 70, 100, 70, 190, 30), (100, -50, -100, -50, -190, 30)))])
d("🫦", lambda: [body(lips(), "red"), ink(curve((-200, 30), (-100, 60, 100, 60, 200, 30), (100, -30, -100, -30, -200, 30))), white(box(-120, -20, 120, 52, 10)), ink(line((0, 40), (0, -10), w=14), line((-60, 40), (-60, -10), w=14), line((60, 40), (60, -10), w=14))])
d("👣", lambda: [q for x, y in ((-150, 60), (150, -60)) for q in [body(join(disc(x, y + 60, 95, 120), disc(x + (10 if x < 0 else -10), y - 150, 72, 80), line((x, y), (x, y - 140), w=100)), "brown", 34), text(dotsat(24, *[(x + i * 45, y + 205 + 20 * (1 - abs(i))) for i in (-1.6, -0.6, 0.6, 1.6)]))]])
d("🫆", lambda: [text(join(*[line((-r, -160 + r * 0.3), (-r, 60), (-r, 60 + r * 1.35, r, 60 + r * 1.35, r, 60), (r, -230 + r * 0.7), w=30) for r in (62, 124, 186, 248)], line((0, 60), (0, -250), w=30)))])
d("🗣️", lambda: [text(curve((-40, 300), (-230, 310, -320, 140, -270, 0), (-250, -80, -260, -200, -290, -310), (20, -310), (20, -210), (100, -220, 130, -190, 110, -110), (110, -40), (160, -20), (90, 90), (110, 230, 30, 300, -40, 300)) + line((190, 40), (300, 90), w=44) + line((200, -50), (320, -50), w=44) + line((190, -140), (300, -190), w=44))])
bust = lambda c, x=0, k=1.0: mini([body(join(disc(0, 120, 160)), c), body(curve((-280, -310), (-280, 30, 280, 30, 280, -310)), c)], k, x)
d("👤", lambda: bust("grey")); d("👥", lambda: [*bust("dark", 110, 0.85), *bust("grey", -80, 0.9)])
d("🫂", lambda: [body(join(disc(120, 150, 125), curve((-60, -310), (-60, 20, 310, 60, 310, -310))), "sky"), body(join(disc(-110, 130, 125), curve((-310, -310), (-310, 40, 60, 20, 60, -310))), "blue"), body(line((-150, -90), (170, -110), w=90), "blue", 26)])

# ================================================================ head and shoulders
HX, HY, HR = 0, 75, 178


def person(k="p", top="blue", hair="hair", face="smile", style=None, collar=None, front=(), behind=()):
    """Head and shoulders. style: bald, curly, bun, none (a hat follows), else by k."""
    st = style or {"m": "short", "w": "long", "p": "bob"}[k]
    p = [*behind]
    if st in ("long", "none") and k == "w" or st == "long":
        p.append(body(join(box(-255, -190, 255, 312, 225), rect(-254, -190, 254, 80)), hair, 28))
    elif st == "bob" or (st == "none" and k == "p"):
        p.append(body(box(-252, -80, 252, 318, 225), hair, 26))
    elif st == "curly":
        p.append(body(join(disc(*at(165, a, 0, 110), 92) for a in range(-20 if k != "m" else 0, 201 if k != "m" else 181, 40 if k != "m" else 45)), hair, 24))
    elif st == "bun":
        p.append(body(disc(0, 285, 70), hair, 32))
    p += [body(curve((-290, -325), (-290, -60, -120, -95, 0, -95), (120, -95, 290, -60, 290, -325)), top, 36)]
    if collar:
        p.append(on(shape((-80, -135), (80, -135), (0, -235), r=4), collar))
    p += [body(disc(HX, HY, HR, HR + 6), "skin", 24 if st in ("bob", "long", "curly", "none") else 36)]
    if st in ("short", "bun"):
        p.append(body((disc(0, 88, 190) & above(150)) + (both(rect(140, 90, 184, 170)) & disc(0, 88, 190)), hair, 30))
    elif st == "long":
        p.append(body(both(curve((0, 275), (110, 285, 190, 200, 188, 80), (120, 100, 40, 160, 0, 215))), hair, 20))
    elif st == "bob":
        p.append(body(curve((-190, 90), (-190, 330, 190, 330, 190, 90), (120, 120, 60, 170, 30, 210), (-40, 150, -120, 130, -190, 90)), hair, 20))
    elif st == "curly":
        p.append(body(join(disc(x, 225 - abs(x) * 0.18, 58) for x in (-120, -40, 40, 120)), hair, 26))
    p += FACES[face]() if isinstance(face, str) else list(face)
    return [*p, *front]


eyes_ = lambda y=65, r=17, h=24: both(disc(68, y, r, h))
FACES = {
    "smile": lambda: [ink(eyes_(), line((-52, -8), (-25, -42, 25, -42, 52, -8), w=22))],
    "sad": lambda: [ink(eyes_(50), both(line((40, 100), (95, 85), w=18)), line((-48, -40), (-25, -5, 25, -5, 48, -40), w=22))],
    "cross": lambda: [ink(eyes_(50), both(line((38, 85), (100, 108), w=22)), line((-45, -30), (45, -30), w=22))],
    "shut": lambda: [ink(both(line((40, 70), (55, 45, 85, 45, 100, 70), w=20)), line((-45, -12), (-22, -40, 22, -40, 45, -12), w=22))],
    "open": lambda: [ink(eyes_(), curve((-50, 0), (50, 0), (45, -65, -45, -65, -50, 0)))],
    "eyes": lambda: [ink(eyes_())],
    "none": lambda: [],
}
MW = {"m": "\u200d♂️", "w": "\u200d♀️"}


def trio(ch, fn):
    """An emoji with its man and woman versions."""
    e(ch, lambda: fn("p"))
    for k, s in MW.items():
        e(ch + s, lambda k=k: fn(k))


def job(tool, fn):
    for c, k in (("🧑", "p"), ("👨", "m"), ("👩", "w")):
        e(c + "\u200d" + tool, lambda k=k: fn(k))


d("🧑", lambda: person("p", "teal")); d("👨", lambda: person("m")); d("👩", lambda: person("w", "purple"))
trio("👱", lambda k: person(k, "teal", "gold"))
beard = lambda c="hair": [body(both(curve((0, -10), (60, 25, 110, 30, 150, 85), (182, 90), (190, -60, 110, -150, 0, -150))), c, 28), on(line((-38, -38), (-15, -62, 15, -62, 38, -38), w=20), "white")]
trio("🧔", lambda k: person("m" if k != "w" else "w", "blue" if k == "m" else "green", face="eyes", front=beard()))
for tool, st, c in (("🦰", None, "orange"), ("🦱", "curly", "hair"), ("🦳", None, "pale"), ("🦲", "bald", "hair")):
    job(tool, lambda k, st=st, c=c: person(k, {"m": "blue", "w": "purple", "p": "teal"}[k], c, style=st))
child = lambda k, c, st=None: [*mini(person(k, c, style=st), 0.92, 0, -10)]
d("👶", lambda: [body(disc(0, 0, 260, 250), "skin"), body(both(disc(260, -10, 50)), "skin", 28), body(disc(0, -20, 265, 245), "skin"), on(line((0, 215), (60, 190, 40, 130, -10, 150), w=30), "hair"), ink(both(disc(100, -20, 24, 32))), *bit(disc(0, -120, 60), "sky", 20), white(disc(0, -120, 20))])
d("🧒", lambda: child("p", "yellow")); d("👦", lambda: child("m", "green"))
pigtails = lambda: [body(both(disc(250, -10, 70, 100)), "hair", 30), on(both(disc(200, 60, 26)), "red")]
d("👧", lambda: [*pigtails(), *mini(person("p", "red"), 0.92, 0, -10)])
wrinkle = ink(both(line((105, 10), (125, -10), w=14)))
d("🧓", lambda: person("p", "green", "pale", front=[wrinkle])); d("👴", lambda: person("m", "brown", "pale", style="bald", front=[body(both(disc(175, 90, 42, 62)), "pale", 24), wrinkle]))
d("👵", lambda: person("w", "wine", "pale", style="bun", front=[text(both(ring(70, 62, 48, 16)) + line((-20, 66), (20, 66), w=14)), wrinkle]))
arm = lambda *pts, c="skin", w=96: body(line(*pts, w=w), c, 24)
trio("🙍", lambda k: person(k, "purple", face="sad")); trio("🙎", lambda k: person(k, "orange", face="cross"))
trio("🙅", lambda k: person(k, "red", face="cross", front=[arm((-270, -290), (120, -110)), arm((270, -290), (-120, -110))]))
trio("🙆", lambda k: person(k, "green", face="smile", behind=[body(line((-250, -230), (-310, 80), (-60, 290), w=90), "skin", 22), body(line((250, -230), (310, 80), (60, 290), w=90), "skin", 22)]))
trio("💁", lambda k: person(k, "pink", front=[arm((250, -290), (290, -110)), arm((290, -110), (230, -70), w=84)])); trio("🙋", lambda k: person(k, "blue", face="open", front=[body(line((265, -290), (270, 40), w=100), "blue", 24), arm((270, 90), (270, 170), w=110)]))
trio("🧏", lambda k: person(k, "teal", front=[arm((270, -290), (255, -60), (195, 50), w=78)]))
trio("🙇", lambda k: [body(curve((-300, -310), (-300, -60, 300, -60, 300, -310)), "navy"), *mini(person(k, "navy", face="shut")[:-1], 0.85, 0, -90), ink(both(line((35, -60), (50, -80, 75, -80, 90, -60), w=18))), arm((-290, -300), (-130, -270), w=80), arm((290, -300), (130, -270), w=80)])
trio("🤦", lambda k: person(k, "orange", face=[ink(line((-48, -45), (-25, -12, 25, -12, 48, -45), w=22))], front=[arm((275, -290), (200, -40), w=88), *bit(box(-95, 15, 215, 165, 60), "skin", 22), ink(line((-70, 115), (60, 115), w=16), line((-70, 65), (60, 65), w=16))]))
# Open hands held up on both sides (Roger, 2026-12-31): without fingers they looked like bars
shrug_hand = lambda: [arm((236, -300), (262, -175), w=76), skin(join(line((225, -112), (280, -120), w=84), line((262, -112), (330, -52), w=48), line((250, -104), (296, -18), w=48), line((222, -100), (236, -10), w=48), line((216, -112), (178, -52), w=46)), 20)]
trio("🤷", lambda k: person(k, "yellow", face=[ink(eyes_(60), line((-42, -26), (42, -26), w=22), both(line((44, 134), (98, 120), w=18)))], front=[*mirrored(shrug_hand()), *shrug_hand()]))

# ---------------------------------------------------------------- jobs: clothes, a hat, or a tool in the corner
corner = lambda ch, k=0.42, x=205, y=-190, deg=0: prop(ch, k, x, y, deg)
lapels = lambda c="white", tie="red": [on(shape((-85, -132), (85, -132), (0, -290), r=4), c), on(shape((-18, -150), (18, -150), (24, -262), (-24, -262), r=6), tie)]
hard_hat = lambda c: [body(join(curve((-190, 130), (-190, 350, 190, 350, 190, 130)), box(-230, 100, 230, 175, 36)), c, 32), on(rect(-24, 190, 24, 268), "white")]
job("⚕️", lambda k: person(k, "white", front=[text(line((-110, -120), (-110, -230), (60, -230), (60, -200), w=26)), on(line((190, -190), (190, -280), w=36) + line((145, -235), (235, -235), w=36), "red")]))
job("🎓", lambda k: person(k, "navy", front=[body(box(-180, 150, 180, 230, 20), "dark", 28), body(shape((0, 330), (260, 240), (0, 150), (-260, 240), r=12), "dark", 28), on(line((190, 230), (215, 100), w=28), "yellow")]))
job("🏫", lambda k: person(k, "green", behind=[body(box(-330, -120, 330, 325, 20), "forest", 30), white(line((-250, 220), (-190, 220), w=20), line((-250, 150), (-200, 150), w=20), line((220, 230), (270, 170), w=20))]))
job("⚖️", lambda k: person(k, "ink", front=[body(both(join(disc(x, y, 62) for x, y in ((195, 180), (215, 80), (205, -20)))) + join(disc(x, 270, 62) for x in (-110, 0, 110)), "white", 24)]))
job("🌾", lambda k: person(k, "blue", front=[body(disc(0, 180, 300, 62), "gold", 28), body(curve((-150, 180), (-140, 370, 140, 370, 150, 180)), "gold", 28), *corner("🌾", 0.4, 235, -170)]))
job("🍳", lambda k: person(k, "white", front=[body(join(box(-150, 160, 150, 260, 16), disc(-110, 275, 72), disc(0, 295, 80), disc(110, 275, 72)), "white", 30), ink(dotsat(14, (-40, -190), (40, -190), (-40, -260), (40, -260)))]))
job("🔧", lambda k: person(k, "blue", front=[body(join(curve((-190, 160), (-190, 340, 190, 340, 190, 160)), box(-60, 130, 240, 185, 24)), "blue", 30), *corner("🔧", 0.45, 215, -190)]))
job("🏭", lambda k: person(k, "grey", face="none", front=[body(box(-150, -70, 150, 170, 50), "dark", 28), on(box(-100, 40, 100, 120, 14), "sky"), *corner("🔥", 0.34, 230, -200)]))
job("💼", lambda k: person(k, "dark", front=[*lapels()])); job("🔬", lambda k: person(k, "white", front=[text(both(ring(70, 62, 50, 20)) + line((-20, 66), (20, 66), w=18)), *corner("🧪", 0.48, 215, -180)]))
job("💻", lambda k: person(k, "purple", front=[body(box(-220, -320, 220, -100, 30), "grey", 30), white(disc(0, -210, 28))])); job("🎤", lambda k: person(k, "pink", {"m": "purple", "w": "red", "p": "blue"}[k], face="open", front=[*corner("🎤", 0.55, 175, -150)]))
job("🎨", lambda k: person(k, "white", front=[body(join(disc(-20, 230, 200, 75), line((0, 290), (10, 325), w=40)).rot(10), "red", 30), *corner("🖌️", 0.5, 225, -170)]))
cap = lambda c, badge="gold": [body(join(shape((-210, 270), (210, 270), (170, 170), (-170, 170), r=24)), c, 28), body(box(-180, 120, 180, 190, 26), "ink", 26), on(disc(0, 235, 26), badge)]
job("✈️", lambda k: person(k, "navy", front=[*lapels("white", "ink"), *cap("navy")]))
job("🚀", lambda k: [body(disc(0, 45, 315, 300), "white"), *person(k, "white"), on(line((-150, -230), (-70, -230), w=44), "blue"), on(line((70, -230), (150, -230), w=44), "red")])
job("🚒", lambda k: person(k, "orange", front=[*hard_hat("red"), on(line((-240, -240), (240, -240), w=34), "yellow")]))
trio("👮", lambda k: person(k, "blue", front=[*cap("blue"), on(star(5, 48, 0.5, x=120, y=-220), "yellow")]))
trio("🕵️", lambda k: person(k, "tan", front=[body(join(disc(0, 170, 270, 52)), "brown", 28), body(curve((-160, 180), (-140, 350, 140, 350, 160, 180)), "brown", 28), *corner("🔍", 0.45, 190, -160)]))
trio("💂", lambda k: person(k, "red", front=[body(curve((-190, 100), (-230, 420, 230, 420, 190, 100), (120, 140, -120, 140, -190, 100)), "ink", 26), on(dotsat(18, (0, -170), (0, -230), (0, -290)), "gold")]))
d("🥷", lambda: [body(curve((-290, -325), (-290, -60, -120, -95, 0, -95), (120, -95, 290, -60, 290, -325)), "ink", 36), body(line((170, -200), (300, 250), w=62), "grey", 18), body(disc(0, 85, 195, 200), "ink"), *bit(box(-150, 40, 150, 140, 50), "skin", 1), ink(eyes_(88), both(line((35, 125), (100, 140), w=18)))])
trio("👷", lambda k: person(k, "orange", front=[*hard_hat("yellow"), on(both(rect(60, -290, 110, -120)), "yellow")]))
crown = [body(shape((-160, 290), (-80, 210), (0, 310), (80, 210), (160, 290), (140, 150), (-140, 150), r=12), "gold", 24), on(disc(0, 190, 22), "red")]
d("🫅", lambda: person("p", "purple", front=crown)); d("🤴", lambda: person("m", "red", front=crown)); d("👸", lambda: person("w", "pink", front=crown))
trio("👳", lambda k: person("m" if k != "w" else k, "teal", style="none" if k != "w" else None, face="smile", front=[body(join(disc(0, 200, 205, 125)), "purple" if k == "p" else "orange", 32), ink(line((-150, 160), (0, 280), w=20), line((150, 160), (-20, 250), w=20)), *bit(disc(0, 215, 30), "red", 12)]))
d("👲", lambda: person("m", "red", front=[body(curve((-185, 130), (-185, 340, 185, 340, 185, 130)), "ink", 28), on(disc(0, 285, 28), "red")]))
d("🧕", lambda: [body(join(disc(0, 80, 240, 240), curve((-290, -325), (-290, 60, 290, 60, 290, -325))), "purple"), on(disc(0, 60, 150, 160), "skin"), ink(eyes_(55), line((-48, -15), (-22, -45, 22, -45, 48, -15), w=22)), ink(line((-150, -110), (0, -190), (180, -120), w=20))])
trio("🤵", lambda k: person(k, "ink", front=[on(shape((-85, -132), (85, -132), (0, -290), r=4), "white"), on(both(shape((0, -150), (55, -120), (55, -185), r=4)), "red")]))
trio("👰", lambda k: person(k, "white", behind=[body(curve((0, 325), (270, 325, 310, 0, 325, -320), (-325, -320), (-310, 0, -270, 325, 0, 325)), "white", 30)], front=[on(join(disc(x, 235 - abs(x) * 0.25, 34) for x in (-90, -30, 30, 90)), "pink")]))
baby = lambda x, y: [body(disc(x, y, 105, 78), "sky", 22), body(disc(x - 45, y + 30, 58), "skin", 20)]
belly = lambda k, c: [*mini(person(k, c), 0.78, -30, 90), body(join(curve((-190, -110), (-200, -325), (200, -325), (230, -260, 220, -100, 100, -90))), c, 32), arm((-150, -140), (60, -230), w=70)]
d("🤰", lambda: belly("w", "pink")); d("🫃", lambda: belly("m", "blue")); d("🫄", lambda: belly("p", "teal"))
d("🤱", lambda: person("w", "teal", face="shut", front=[*baby(20, -200), arm((-250, -290), (120, -275), w=76)]))
job("🍼", lambda k: person(k, "yellow", face="shut", front=[*baby(-20, -210), *prop("🍼", 0.32, 160, -130, 50)]))
d("👼", lambda: [body(both(curve((150, -100), (240, 120, 330, 100, 335, 160), (340, -60, 320, -220, 160, -260))), "white", 32), *mini(person("p", "white", "gold", style="curly", face="shut"), 0.85, 0, -40), body(disc(0, 285, 150, 45) - disc(0, 285, 95, 16), "yellow", 14)])
santa = [body(join(curve((-190, 170), (-150, 340, 60, 370, 210, 260), (170, 170)), line((190, 270), (250, 180), w=70)), "red", 28), body(box(-215, 120, 215, 200, 38), "white", 26), body(disc(255, 160, 50), "white", 22)]
white_beard = [body(both(curve((0, -10), (60, 25, 110, 30, 150, 85), (185, 90), (210, -100, 120, -230, 0, -230))), "white", 28), on(line((-38, -38), (-15, -62, 15, -62, 38, -38), w=20), "red")]
d("🎅", lambda: person("m", "red", face="eyes", front=[*white_beard, *santa])); d("🤶", lambda: person("w", "red", "pale", front=[text(both(ring(70, 62, 46, 16)) + line((-20, 66), (20, 66), w=14)), *santa])); d("🧑‍🎄", lambda: person("p", "red", front=santa))
mask_ = lambda c: [on(both(disc(70, 65, 68, 46)) + rect(-60, 45, 60, 85), c), white(both(disc(68, 65, 30, 26))), ink(both(disc(68, 65, 14, 18)))]
trio("🦸", lambda k: person(k, "blue", behind=[body(shape((-180, -60), (180, -60), (325, -325), (-325, -325), r=10), "red", 32)], front=[*mask_("red"), on(star(5, 62, 0.5, y=-215), "yellow")]))
trio("🦹", lambda k: person(k, "purple", face="cross", behind=[body(shape((-180, 0), (180, 0), (325, -325), (-325, -325), r=10), "green", 32)], front=[*mask_("green"), on(poly([(-20, -160), (30, -160), (5, -205), (40, -205), (-25, -290), (-5, -225), (-40, -225)]), "yellow")]))
trio("🧙", lambda k: person(k, "purple", "pale" if k == "m" else "hair", face="eyes" if k == "m" else "smile", front=[*(white_beard if k == "m" else []), body(shape((0, 325), (185, 170), (-185, 170), r=10), "purple", 28), body(disc(0, 165, 260, 46), "purple", 26), on(star(5, 36, 0.5, x=0, y=230), "yellow")]))
trio("🧚", lambda k: person(k, "green", "gold", behind=[body(both(join(disc(240, 60, 90, 170).rot(-25, 240, 60), disc(240, -180, 85, 100))), "sky", 30)], front=[on(star(5, 50, 0.5, x=0, y=250), "yellow")]))
trio("🧛", lambda k: person(k, "ink", "ink", face="eyes", behind=[body(both(shape((60, -60), (260, 80), (300, -325), (0, -325), r=12)), "red", 30)], front=[ink(line((-55, -20), (55, -20), w=20)), white(both(shape((20, -24), (42, -24), (31, -62), r=3))), on(shape((-60, -132), (60, -132), (0, -250), r=4), "white")]))
trio("🧝", lambda k: person(k, "green", "gold", behind=[body(both(shape((150, 90), (320, 180), (170, 0), r=14)), "skin", 26)]))
trio("🧞", lambda k: recolour(person(k, "purple", "ink", style={"p": "bun", "m": "bald", "w": "long"}[k], front=[on(line((-180, -230), (180, -230), w=34), "gold"), *([body(shape((-40, -120), (40, -120), (0, -200), r=10), "ink", 16)] if k == "m" else [])]), skin="sky"))
trio("🧟", lambda k: recolour(person(k, "brown", "dark", face="none", front=[white(both(disc(68, 65, 38))), ink(both(disc(68, 65, 14)), line((-60, -40), (-30, -10), (0, -40), (30, -10), (60, -40), w=18), line((60, 150), (120, 120), w=16))]), skin="lime"))
d("🧌", lambda: [body(both(shape((150, 90), (325, 190), (190, -20), r=14)), "green", 28), *recolour(person("m", "brown", "forest", style="curly", face="eyes", front=[ink(line((-70, -30), (70, -30), w=22)), white(both(shape((30, -30), (62, -30), (46, 25), r=4))), *bit(disc(0, 20, 50, 40), "lime", 16)]), skin="green")])
d("🫈", lambda: [body(join(disc(0, 60, 250, 260), curve((-300, -325), (-300, 0, 300, 0, 300, -325)), *[shape((x - 30, -300), (x + 30, -300), (x, -330), r=4) for x in (-200, 0, 200)]), "brown"), on(disc(0, 50, 145, 125), "tan"), ink(eyes_(75), disc(0, 25, 26, 18), line((-50, -25), (50, -25), w=20)), ink(*[line((x, -140), (x - 14, -200), w=20) for x in (-150, -50, 50, 150)])])
MER = {"p": ("orange", "teal"), "m": ("hair", "blue"), "w": ("red", "green")}
trio("🧜", lambda k: figure("w" if k == "w" else k, (-20, 210), ((-10, 95), (0, 10)), [[(0, 90), (120, 40), (160, 140)], [(-20, 90), (-140, 30), (-110, -50)]], [], top=None, hair=MER[k][0], hr=94, extra=[
    body(join(curve((-72, 0), (-110, -150, -40, -250, 110, -235), (150, -230), (170, -190), (60, -190, 60, -80, 72, 0)), shape((130, -215), (300, -120), (270, -215), (310, -310), r=16)), MER[k][1], 24),
    white(line((-50, -70), (-20, -95, 10, -95, 35, -70), w=16), line((-50, -135), (-20, -160, 10, -160, 35, -135), w=16)), *([on(both(disc(32, 55, 26)).move(-6), "purple")] if k == "w" else [])]))
trio("💆", lambda k: person(k, "mint", face="shut", front=[body(both(join(box(120, 170, 290, 280, 50), *[line((160, y), (70, y - 10), w=42) for y in (195, 240)])), "skin", 24)]))
trio("💇", lambda k: person(k, "sky", front=[text(line((130, 190), (300, 270), w=34) + line((140, 270), (300, 190), w=34)), on(disc(300, 290, 30) + disc(300, 170, 30), "red")]))
trio("🧖", lambda k: person(k, "white", face="shut", front=[body(join(disc(0, 230, 195, 95), disc(60, 290, 60)), "white", 30), text(both(line((275, -60), (240, 0, 310, 60, 275, 130), w=28)))]))
d("🧑‍🩰", lambda: figure("p", head=(0, 215), torso=((0, 100), (0, -30)), arms=[[(0, 80), (-150, 180), (-90, 310)], [(0, 80), (150, 180), (90, 310)]], legs=[[(0, -60), (0, -310)], [(0, -60), (200, -130), (30, -200)]], top="pink", low="pink", extra=[body(shape((-60, -10), (60, -10), (190, -110), (-190, -110), r=16), "pink", 26)]))


# ================================================================ whole bodies
def figure(k="p", head=(0, 210), torso=((0, 90), (0, -70)), arms=(), legs=(), top="blue", low="navy", hr=88, shoes="ink", extra=(), under=(), w=130, skin_="skin", bare=False, hair="hair"):
    """A small body: lines from joint to joint, a head, hair by k. bare: arms and legs in skin."""
    limb = lambda pts, c, w: body(line(*pts, w=w), c, 20)
    hx, hy = head; p = [*under]
    if k == "w":
        p.append(body(join(disc(hx, hy, hr + 14), line((hx + 40, hy), (hx + hr + 14, hy - 70), w=70)), hair, 22))
    for l in legs:
        p.append(limb(l, skin_ if bare else low, 78))
        if not bare and shoes:
            p.append(on(disc(*l[-1], 26), shoes))
    if len(arms) > 1:
        p.append(limb(arms[1], skin_, 66))
    p.append(body(line(*torso, w=w), top if top else skin_, 24))
    if arms:
        p.append(limb(arms[0], skin_, 66))
    p.append(body(disc(hx, hy, hr), skin_, 24))
    H = disc(hx, hy, hr + 2)
    p.append(body(H & above(hy + 22) if k == "m" else (H & above(hy + 8)) + (H & right(hx + 30)) if k == "w" else (H & above(hy + 12)) + (H & right(hx + 48)), hair, 16))
    return [*p, *extra]


def way(ch, fn, both_ways=True):
    """An emoji with its man, woman and facing-right versions."""
    trio(ch, fn)
    if both_ways:
        for s, k in (("", "p"), ("\u200d♂️", "m"), ("\u200d♀️", "w")):
            e(ch + s + "\u200d➡️", lambda k=k: mirrored(fn(k)))


def aid(tool, fn):
    job(tool, fn)
    for c, k in (("🧑", "p"), ("👨", "m"), ("👩", "w")):
        e(c + "\u200d" + tool + "\u200d➡️", lambda k=k: mirrored(fn(k)))


way("🚶", lambda k: figure(k, (0, 225), ((0, 100), (10, -50)), [[(0, 90), (-90, -10), (-130, 0)], [(0, 90), (100, 0), (80, -60)]], [[(10, -60), (100, -180), (170, -290)], [(0, -60), (-60, -180), (-110, -300)]]))
way("🏃", lambda k: figure(k, (-70, 220), ((-50, 100), (20, -40)), [[(-50, 90), (-170, 30), (-240, 110)], [(-40, 90), (90, 60), (140, -30)]], [[(20, -50), (160, -90), (270, -30)], [(10, -50), (-120, -130), (-90, -290)]], top="red"))
trio("🧍", lambda k: figure(k, (0, 225), ((0, 100), (0, -50)), [[(-60, 90), (-110, -70)], [(60, 90), (110, -70)]], [[(-36, -60), (-40, -295)], [(36, -60), (40, -295)]], top="green"))
way("🧎", lambda k: figure(k, (-10, 200), ((0, 80), (20, -90)), [[(0, 70), (-60, -40), (-90, -100)]], [[(20, -110), (-130, -130), (-120, -290)], [(30, -110), (30, -290), (220, -290)]], top="orange"))
aid("🦯", lambda k: figure(k, (40, 225), ((40, 100), (50, -50)), [[(40, 90), (-60, 20), (-130, 30)]], [[(50, -60), (130, -180), (190, -290)], [(40, -60), (-10, -180), (-40, -300)]], top="teal", under=[text(line((-130, 40), (-290, -300), w=34))]))
chair = lambda powered: [text(line((150, 110), (150, -80), w=40) + line((190, 120), (150, 120), w=36) + line((-60, -100), (-170, -230), (-240, -230), w=34)), *([body(box(-60, -190, 170, -90, 24), "dark", 24), *[q for x in (-30, 130) for q in (body(disc(x, -240, 72), "dark", 22), on(disc(x, -240, 26), "grey"))]] if powered else [text(ring(70, -140, 145, 36)), body(disc(-150, -270, 42), "dark", 16)])]
for tool, pw in (("🦼", True), ("🦽", False)):
    aid(tool, lambda k, pw=pw: figure(k, (40, 235), ((60, 110), (80, -30)), [[(50, 90), (-20, 10), (-80, 10)]], [[(80, -50), (-90, -50), (-150, -200)]], top="blue" if pw else "red", under=chair(pw)))
d("💃", lambda: figure("w", (-20, 225), ((-10, 110), (10, 0)), [[(0, 100), (140, 170), (100, 300)], [(-20, 100), (-160, 60), (-240, 130)]], [[(10, -60), (-50, -200), (-60, -300)], [(20, -60), (120, -200), (140, -290)]], top="red", bare=True, extra=[body(shape((-50, 20), (60, 20), (240, -170), (120, -210), (-20, -160), (-150, -220), r=18), "red", 28)]))
d("🕺", lambda: figure("m", (0, 220), ((0, 100), (0, -40)), [[(0, 90), (130, 150), (220, 290)], [(-10, 90), (-120, 0), (-60, -60)]], [[(10, -50), (150, -140), (190, -290)], [(-10, -50), (-60, -170), (-120, -295)]], top="purple", low="purple"))
d("🕴️", lambda: figure("m", (0, 235), ((0, 110), (0, -40)), [[(-60, 100), (-110, -50)], [(60, 100), (110, -50)]], [[(-34, -50), (-34, -225)], [(34, -50), (34, -225)]], top="ink", low="ink", extra=[on(shape((-26, 140), (26, 140), (0, 60), r=4), "white"), body(disc(0, 285, 125, 28) + box(-70, 280, 70, 335, 20), "ink", 14), text(disc(0, -310, 130, 18))]))
bunny = lambda k, s: recolour(figure(k, (s * 0, 170), ((0, 60), (0, -70)), [[(0, 50), (-90, -20), (-40, -70)]], [[(-30, -80), (-30, -300)], [(30, -80), (60, -300)]], top="pink", low="ink", under=[body(both(disc(38, 285, 26, 62)), "ink", 12)]), **({"skin": "skinb"} if s else {}))
trio("👯", lambda k: [*moved(bunny(k, 1), 135), *moved(mirrored(bunny(k, 0)), -135)])
trio("🧗", lambda k: figure(k, (0, 190), ((20, 80), (60, -60)), [[(20, 80), (-130, 130), (-190, 270)], [(30, 80), (60, 200), (0, 310)]], [[(60, -70), (-80, -110), (-120, -220)], [(70, -70), (90, -200), (0, -290)]], top="green", under=[body(shape((-325, 325), (-210, 325), (-170, 100), (-120, -60), (-130, -325), (-325, -325), r=10), "grey", 32)]))
d("🤺", lambda: figure("p", (-20, 215), ((0, 100), (30, -50)), [[(0, 90), (-130, 80)], [(10, 90), (140, 130), (190, 250)]], [[(30, -60), (190, -160), (290, -290)], [(20, -60), (-120, -130), (-130, -295)]], top="white", low="white", under=[text(line((-130, 80), (-330, 120), w=26))], extra=[body(disc(-20, 215, 92), "dark", 20), white(line((-60, 215), (10, 215), w=14), line((-60, 245), (10, 245), w=14), line((-60, 185), (10, 185), w=14))]))
d("🏇", lambda: [*mini(EMOJI["🐎"](), 0.95, 20, -50), *moved(mini(figure("p", (0, 220), ((20, 110), (60, 0)), [[(20, 100), (-90, 40)]], [[(60, -10), (-50, -60), (20, -160)]], top="red", low="white", extra=[body(disc(0, 235, 92) & above(225), "blue", 16)]), 0.72), 30, 160)])
skis = lambda: text(line((-300, -290), (250, -220), w=36))
d("⛷️", lambda: figure("p", (-60, 220), ((-40, 110), (30, -30)), [[(-40, 100), (-150, 40)], [(-30, 100), (60, 30), (130, 60)]], [[(30, -40), (-60, -130), (0, -230)], [(40, -40), (-10, -140), (70, -230)]], top="blue", under=[turned([text(line((-290, -240), (290, -240), w=40))], -8)[0], text(line((-150, 40), (-60, -220), w=22) + line((130, 60), (240, -170), w=22))], extra=[on(line((-140, 235), (20, 235), w=34), "ink")]))
d("🏂", lambda: figure("p", (0, 220), ((0, 110), (20, -30)), [[(0, 100), (-140, 80), (-220, 130)], [(10, 100), (150, 70), (220, 130)]], [[(20, -40), (-90, -110), (-80, -220)], [(30, -40), (110, -120), (90, -200)]], top="orange", under=[body(line((-240, -270), (240, -220), w=80), "purple", 18)], extra=[on(line((-76, 235), (76, 235), w=34), "ink")]))
trio("🏌️", lambda k: figure(k, (-20, 210), ((0, 90), (30, -50)), [[(0, 80), (90, 30), (130, 110)], [(10, 80), (70, 60), (130, 110)]], [[(20, -60), (-40, -180), (-50, -295)], [(40, -60), (110, -180), (110, -295)]], top="red", under=[text(line((130, 110), (260, 300), (310, 260), w=26)), on(disc(-220, -290, 30), "grey")]))
wave_ = lambda y=-250: body(curve((-330, y), (-200, y + 90, -130, y - 60, 0, y), (130, y + 60, 200, y - 60, 330, y), (330, -330), (-330, -330)), "blue", 28)
trio("🏄", lambda k: figure(k, (-10, 220), ((0, 110), (20, -20)), [[(0, 100), (-130, 110), (-230, 60)], [(10, 100), (140, 90), (230, 130)]], [[(20, -30), (-90, -80), (-100, -175)], [(30, -30), (110, -90), (100, -165)]], top="yellow", bare=True, under=[wave_(-270), body(line((-250, -205), (250, -175), w=74), "orange", 18)]))
trio("🚣", lambda k: figure(k, (20, 190), ((30, 80), (50, -80)), [[(30, 70), (-90, 0)]], [], top="red", extra=[body(shape((-310, -90), (310, -90), (220, -250), (-220, -250), r=18), "brown", 32), body(line((-20, 60), (-190, -290), w=54), "tan", 12), wave_(-280)]))
trio("🏊", lambda k: figure(k, (-70, 60), ((30, -90), (200, -140)), [[(20, -50), (0, 170), (-190, 190)]], [], top=None, extra=[wave_(-90)]))
ball = lambda x, y, r=66: [body(disc(x, y, r), "orange", 18), ink(line((x - r + 20, y), (x + r - 20, y), w=12), line((x, y + r - 20), (x, y - r + 20), w=12))]
trio("⛹️", lambda k: figure(k, (20, 220), ((20, 100), (30, -50)), [[(20, 90), (-100, 40), (-170, -20)], [(30, 90), (120, 30), (90, -40)]], [[(40, -60), (130, -170), (120, -295)], [(20, -60), (-30, -180), (-20, -300)]], top="blue", under=ball(-200, -200)))
trio("🏋️", lambda k: figure(k, (0, 165), ((0, 50), (0, -80)), [[(-50, 50), (-170, 90), (-150, 260)], [(50, 50), (170, 90), (150, 260)]], [[(-30, -90), (-110, -180), (-90, -300)], [(30, -90), (110, -180), (90, -300)]], top="red", under=[text(line((-280, 285), (280, 285), w=34)), body(both(box(215, 175, 285, 330, 20) + box(265, 210, 325, 330, 20)), "dark", 18)]))
bike_ = lambda c: [text(ring(-190, -170, 110, 36) + ring(190, -170, 110, 36)), on(line((-190, -170), (-100, 0), (90, 0), (0, -170), (-190, -170), w=32) + line((190, -170), (80, 20), w=32), c)]
rider = lambda k, top: figure(k, (-60, 240), ((-20, 130), (70, 20)), [[(-20, 120), (-90, 40), (-130, 30)]], [[(70, 10), (-20, -50), (10, -170)]], top=top, hr=80)
trio("🚴", lambda k: [*bike_("red"), *rider(k, "blue"), body(disc(-60, 250, 84) & above(258), "yellow", 14)]); trio("🚵", lambda k: [body(shape((-330, -325), (-330, -290), (330, -200), (330, -325), r=4), "green", 20), *moved(turned([*bike_("orange"), *rider(k, "green"), body(disc(-60, 250, 84) & above(258), "red", 14)], 8), 0, 20)])
trio("🤸", lambda k: turned(figure(k, (0, 200), ((0, 90), (0, -60)), [[(-20, 90), (-150, 190), (-190, 300)], [(20, 90), (150, 190), (190, 300)]], [[(-20, -70), (-150, -170), (-240, -260)], [(20, -70), (150, -170), (240, -260)]], top="yellow"), 200))
wrestler = lambda k, s: recolour(figure(k, (-30, 130), ((50, 60), (150, -60)), [[(50, 60), (-60, 20), (-130, 40)]], [[(150, -70), (80, -190), (110, -300)], [(160, -70), (230, -180), (230, -300)]], top="red" if s else "blue", low="red" if s else "blue"), **({"skin": "skinb"} if s else {}))
trio("🤼", lambda k: [*moved(wrestler(k, 1), 70, 0), *moved(mirrored(wrestler(k, 0)), -70, 20)])
trio("🤽", lambda k: figure(k, (0, 90), ((0, -40), (0, -180)), [[(20, -20), (160, 70), (170, 190)], [(-30, -40), (-170, -60)]], [], top="blue", under=[body(disc(200, 255, 68), "yellow", 18)], extra=[wave_(-130)]))
trio("🤾", lambda k: figure(k, (-20, 180), ((0, 60), (30, -70)), [[(0, 60), (130, 120), (110, 230)], [(0, 60), (-150, 90)]], [[(40, -80), (170, -150), (270, -110)], [(20, -80), (-60, -190), (-150, -290)]], top="green", under=ball(130, 275, 58)))
trio("🤹", lambda k: figure(k, (0, 110), ((0, 0), (0, -120)), [[(-40, 0), (-150, -90), (-200, 10)], [(40, 0), (150, -90), (200, 10)]], [[(-30, -130), (-50, -305)], [(30, -130), (50, -305)]], top="purple", under=[body(disc(x, y, 56), c, 18) for x, y, c in ((-200, 120, "red"), (0, 275, "yellow"), (200, 120, "blue"))]))
trio("🧘", lambda k: figure(k, (0, 210), ((0, 90), (0, -100)), [[(-50, 80), (-160, -60), (-230, -130)], [(50, 80), (160, -60), (230, -130)]], [[(-40, -130), (-240, -210), (30, -260)], [(40, -130), (240, -210), (-30, -260)]], top="purple", low="purple", shoes=None))
d("🛀", lambda: [*moved(mini(person("p", "sky", face="shut"), 0.6), -130, 90), *moved(EMOJI["🛁"](), 0, -10)[1:]])
d("🛌", lambda: [text(line((-310, 180), (-310, -290), w=50) + line((310, -60), (310, -290), w=50)), body(box(-290, -230, 300, -70, 30), "white", 30), body(disc(-190, 0, 100, 95), "skin", 28), on((disc(-190, 0, 72, 67) & above(20)), "hair"), ink(line((-215, -20), (-195, -30), w=14), line((-170, -30), (-150, -20), w=14)), body(curve((-90, -80), (-60, 60, 200, 60, 300, -20), (300, -210), (-90, -210)), "blue", 32)])

# ================================================================ two people and families
two = lambda a, b, dx=165, k=0.72, y=-20: [*mini(a, k, -dx, y), *mini(recolour(b, skin="skinb"), k, dx, y)]
TOP = {"m": "blue", "w": "purple", "p": "teal"}; TOP2 = {"m": "green", "w": "red", "p": "orange"}


def stand(k, s):
    f = figure(k, (0, 225), ((0, 100), (0, -50)), [[(-50, 90), (-105, -60)], [(50, 90), (130, -50)]], [[(-34, -60), (-36, -295)], [(34, -60), (36, -295)]], top=(TOP2 if s else TOP)[k])
    return recolour(f, skin="skinb") if s else f


for ch, a, b in (("🧑‍🤝‍🧑", "p", "p"), ("👭", "w", "w"), ("👫", "w", "m"), ("👬", "m", "m")):
    d(ch, lambda a=a, b=b: [*moved(stand(a, 0), -130), *moved(mirrored(stand(b, 1)), 130)])
couple = lambda a, b, *p: [*two(person(a, TOP[a]), person(b, TOP2[b])), *p]
KISS = lambda a, b: couple(a, b, body(heart(0.28, 0, 235), "red", 22), *mini([on(lips(), "red")], 0.2, 0, 60))
LOVE = lambda a, b: couple(a, b, body(heart(0.42, 0, 215), "red", 26))
for ch, a, b in (("💏", "p", "p"), ("👩‍❤️‍💋‍👨", "w", "m"), ("👨‍❤️‍💋‍👨", "m", "m"), ("👩‍❤️‍💋‍👩", "w", "w")):
    d(ch, lambda a=a, b=b: KISS(a, b))
for ch, a, b in (("💑", "p", "p"), ("👩‍❤️‍👨", "w", "m"), ("👨‍❤️‍👨", "m", "m"), ("👩‍❤️‍👩", "w", "w")):
    d(ch, lambda a=a, b=b: LOVE(a, b))
WHO = {"👨": "m", "👩": "w", "🧑": "p"}; KID = {"👦": ("m", "green"), "👧": ("g", "red"), "🧒": ("p", "yellow")}


def family(adults, kids):
    def f():
        p = []; n = len(adults)
        for i, a in enumerate(adults):
            p += mini(person(a, (TOP2 if i else TOP)[a]), 0.62, (0 if n == 1 else (-150, 150)[i]), 120)
        for i, c in enumerate(kids):
            k, col = KID[c]; x = 0 if len(kids) == 1 else (-120, 120)[i]
            p += mini(([*pigtails()] if k == "g" else []) + person("p" if k == "g" else k, col), 0.46, x, -170)
        return p
    return f


e("👪", family("mw", "👦"))
for row in ("👨👩👦", "👨👩👧", "👨👩👧👦", "👨👩👦👦", "👨👩👧👧", "👨👨👦", "👨👨👧", "👨👨👧👦", "👨👨👦👦", "👨👨👧👧", "👩👩👦", "👩👩👧", "👩👩👧👦", "👩👩👦👦", "👩👩👧👧", "👨👦", "👨👦👦", "👨👧",
            "👨👧👦", "👨👧👧", "👩👦", "👩👦👦", "👩👧", "👩👧👦", "👩👧👧", "🧑🧑🧒", "🧑🧑🧒🧒", "🧑🧒", "🧑🧒🧒"):
    e("\u200d".join(row), family([WHO[c] for c in row if c in WHO], [c for c in row if c in KID]))

# ================================================================ Unicode 18: a thumb to the side
FOLDED = ((-112, 235), (-10, 282), (92, 272), (188, 220))             # the four fingers: left edge and top
side_thumb = lambda: [skin(join(curve((-150, -60), (-190, 20, -280, 0, -318, 55), (-330, 130, -230, 140, -90, 110), (300, 110), (330, -60, 230, -150, 225, -200), (225, -325), (-90, -325), (-90, -200, -110, -120, -150, -60)),
                                *[box(x - 18, 0, x + 140, h + 18, 76) for x, h in FOLDED])),
                      *[p for x, h in FOLDED for p in bit(box(x, 10, x + 122, h, 60), "skin", 14)],
                      ink(line((-40, -5), (30, -25, 60, -60, 65, -110), w=18))]
d("\U0001FAF9", side_thumb); d("\U0001FAFA", lambda: mirrored(side_thumb()))
