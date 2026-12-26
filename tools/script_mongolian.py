"""Mongolian (with Todo, Sibe, Manchu and the letters for Tibetan and Sanskrit), an Arbux original. Written down the page: like every Mongolian font, this one is drawn
lying on its side, with the line of the writing (the spine) running to the right, and the browser or app turns it. Letters join along the spine.

A letter is a row of parts: "crown tooth" is the opening stroke and one tooth. One unit is 100 font units, x runs along the spine, which lies at y 4.
  PARTS   name / width / where the spine runs, from:to (j: only when a letter comes before) / strokes in the commands of tools/alphabet.py / in words
  FORMS   parts : code point and position (i alone, I first, M middle, F last; 1 to 4: asked for with a variation selector), for every letter that uses the drawing.
          part@x,y is laid over the letter there and takes no room
The rules at the end choose the form while you type."""
import re
import skia
from skeleton import S, Dot
import alphabet as A

SCRIPT = dict(tag="mong", lang="mn-Mong", name="Mongolian")
GALLERY = ("East Asia", "Mongolian, Manchu, Sibe, Oirat", "ᠮᠣᠩᠭᠣᠯ")
SPINE = 4

PARTS = """
crown / 4.95 / 4.2: / M .15 5.95 C 1.1 6.35 2.2 6.3 2.35 4.7 L 2.68 1.0 M 2.58 2.1 C 2.72 3.4 3.3 4 4.2 4 / an opening stroke that hooks at the top and comes down
crown_ / 6.9 / 4.2: / M .15 5.95 C 1.1 6.35 2.2 6.3 2.35 4.7 L 2.68 1.0 M 2.58 2.1 C 2.72 3.4 3.3 4 4.2 4 / an opening stroke that hooks at the top and comes down
tooth / 2.8 / 0: / M .4 4 L .5 1.0 / a short tooth
tooth_ / 3.6 / 0: / M .4 4 L .5 1.0 / a short tooth
gap / 1.6 / 0: / 
lead / 1.1 / 0: / 
bartooth / 5.3 / 0: / M 2.8 4 L 2.85 1.0 / a bar with a short tooth
shin / 3.5 / 0: / M .4 4 L 2.05 -.45 / a long slanting stroke
lshin / 4.55 / 0: / M .4 4 L 1.4 1.1 C 2 -.6 2.6 -.95 3.85 -.85 L 3.95 -.3 / a long slanting stroke with an upturned foot
tailup / 4.6 / 0:.2 / M 0 4 L .4 4 L .4 3.2 C .4 2 1.2 1.1 2.4 1.0 C 2.3 4 2.5 6 3.55 8.3 / a bowl that ends in a long stroke up
drop / 3.4 / 0:1.5 / M 1.5 4 C 2.9 4 3.1 2.9 2.7 2.1 C 2.2 1.1 .8 .1 .9 -2.4 / a tail that swings down
curl / 2.4 / 0:.7 / M .7 4 C 2 4 2.1 3 1.7 1.7 / a small curl down at the end
hook / 3.95 / j:.4 / M 1.7 .55 C 1 1.8 .4 2.7 .4 4.3 C .4 6 1.3 6.85 2.35 6.85 C 3.7 6.85 4.2 5.6 4.25 3.64-3.6 / a tall arch open below
hookdrop / 6.2 / j:.4 / M 1.7 1.2 C .8 2.2 .4 3 .4 4.3 C .4 6 1.5 6.9 3 6.9 C 4.8 6.9 5.8 5.7 5.8 4 C 5.8 1.6 2.9 0 3 -2.4 / an arch that ends in a long tail down
hookv / 7 / j:.4 / M 1.5 .8 C .8 2 .4 3 .4 4.3 C .4 6 1.2 6.85 2.2 6.85 C 3.5 6.85 3.9 5.4 4.1 3.6 C 4.2 2.4 4.6 1.5 5.4 1.2 C 5.6 3.2 6.2 5 7.2 6.5 / an arch that ends in a tick up
bow / 5.6 / 0: / M .8 4 C .1 2.8 .3 .75 2.05 .75 C 3.9 .75 4 2.6 3.35 4 / a round loop under the line
bowbow / 4.9 / 0: / M .8 4 C .1 2.8 .3 .75 2.05 .75 C 3.9 .75 4 2.6 3.35 4 / a round loop under the line
bowend / 4.4 / 0:2.8 / M .8 4 C .1 2.8 .3 .75 2.05 .75 C 3.9 .75 4 2.6 3.45 4 L 2.6 4 / a round loop under the line
ba / 5.1 /  / M 5.45 3.64-3.6 C 5.4 6 4.6 7.35 3.1 7.35 C 1.3 7.35 .4 5.8 .4 3.7 C .4 1.7 1 .75 2.2 .75 C 3.8 .75 4.1 2.2 3.7 4 L .4 4 / a loop under the line with a tall arch over it
badrop / 7.3 /  / M 4.2 -2.4 C 4.1 0 6.9 1.6 6.9 4.2 C 6.9 6.4 5.6 7.4 3.8 7.4 C 1.6 7.4 .4 5.9 .4 3.7 C .4 1.7 1 .75 2.2 .75 C 3.8 .75 4.1 2.2 3.7 4 L .4 4 / a loop with a tall arch that ends in a tail
pa / 5.1 /  / M 5.45 3.64-3.6 C 5.4 6 4.6 7.35 3.1 7.35 C 1.3 7.35 .4 5.9 .4 4 L 3.6 4 C 4 2.2 3.7 1.05 2.3 1 C 1.6 .95 1 1 .3 .6 / an open loop under the line with a tall arch over it
padrop / 7.3 /  / M 4.2 -2.4 C 4.1 0 6.9 1.6 6.9 4.2 C 6.9 6.4 5.6 7.4 3.8 7.4 C 1.6 7.4 .4 5.9 .4 4 L 3.6 4 C 4 2.2 3.7 1.05 2.3 1 C 1.6 .95 1 1 .3 .6 / an open loop with an arch that ends in a tail
arch / 7.6 / 5: / M 0 4 L .6 4 C 1.4 4 1.7 2.8 1.85 1.0 M .95 3.9 C .95 5.8 1.8 6.9 3 6.9 C 4.5 6.9 5.15 5.6 5.1 3.6 L 5 1.0 / a tall arch on two legs
maflag / 0 /  / M 0 4 L -.05 6.95 M -.4 6.75 C .5 7.1 1.3 7 2.3 7.35 / a flag to the right on top
laflag / 0 /  / M 0 4 L .45 6.95 M -1.9 7.25 C -1 6.85 -.2 6.95 .8 6.95 / a flag to the left on top
matail / 4.6 / 0:.5 / M 0 6.8 C .8 6.6 1.5 6.7 2.2 7 M .5 6.6 C .3 3 .8 1.3 2.8 1.2 C 2.9 3.6 3.2 5.5 4.3 7.2 / a bowl with a flag
latail / 4 / 0:.4 / M .4 4.3 C .3 2.4 1 1 2.5 .9 C 2.4 3.5 2.5 5.3 3.1 7 L 1.4 7 C .8 7 .4 7.1 0 7.4 / a closed bowl with a flag
sa / 6.6 / 3.6: / M .1 4 C 1.2 3.7 1.7 4.2 2 5.4 L 2.6 7.2 L 4.4 .9 / a sharp peak
sashort / 3.2 /  / M .1 4 C 1.2 3.7 1.7 4.2 2 5.4 L 2.6 7.2 L 3.5 3.7 / a short sharp peak
sam / 5.9 / j:.6 2.7: / M .45 .9 C .4 4 1 6 2.1 7.2 C 2.1 4.6 2.8 2.6 3.7 .9 / a sharp peak
samshort / 2.5 / j:.6 / M .45 .9 C .4 4 1 6 2.1 7.2 C 2.2 5.6 2.4 4.8 2.9 3.7
safin / 6.4 / j:.6 / M .45 .9 C .4 4 1 6 2.1 7.2 C 2.1 4.6 2.7 2.8 3.9 1.3 C 4.2 3.5 4.9 5.1 6 6.4 / a peak and a tick up
satail / 4.6 / 0:.2 / M 0 4 L .4 4 L .4 3.4 C .4 2.2 1 1.6 1.7 1.3 C 1.9 3.5 2.6 5.1 3.8 6.4 / a tick up
ta / 6.3 / 0: / M .4 4 C 0 5.6 .3 7.3 2 7.35 C 3.6 7.4 4.1 6 4.1 4 L 4.3 1.0 / a loop on the line and a stem below
under / 6.2 / 0: / M .4 4 L 1.5 1.1 C 2.1 -.5 2.6 -1.05 3.6 -1.05 C 4.7 -1.05 5.2 -.3 5.2 .6 C 5.2 1.7 4.5 2.35 3.5 2.35 C 2.5 2.35 1.8 1.8 1.6 .9 / a slanting stroke that closes in a loop below
under2 / 6.2 / 0: / M .4 4 C .9 1.6 1.6 -.3 3 -2.2 M 3.1 -.75 C 4.3 -.8 4.9 0 4.9 .8 C 4.9 1.7 4.2 2.25 3.3 2.25 C 2.2 2.25 1.7 1.6 1.7 .6 C 1.7 -.2 2.2 -.75 3.1 -.75 / a long slanting stroke through a loop below
cha / 5.3 / 0: / M 3 4 C 2.9 2.9 3.4 2.1 3.4 1 L 1.2 1 C .8 1 .5 .8 .2 .55 / a short stem with a bar to the left
jm / 5.3 / 0: / M 3.3 4 C 3.3 2.4 2.8 1.9 1.7 1.3 C 1.1 1 .6 .6 .2 .1 / a stem that sweeps to the left
jmup / 6.4 / 0: / M 3.1 6.3 C 3.5 5.6 3.5 4.8 3.5 4 C 3.4 2.4 2.8 1.9 1.7 1.3 C 1.1 1 .6 .6 .2 .1 / a stem through the line that sweeps to the left
ya / 3.6 / 0: / M .4 4 L 2.1 .5 L .4 -.7 / a slanting stroke that turns back to the left
ra / 3.6 / 0: / M .4 4 L 2.3 -.45 M 1.6 1.2 L .4 -.45 / a slanting stroke with two feet
hookra / 3.95 / j:.5 / M 2.6 .5 C 1.5 2.1 .5 3 .5 4.5 C .5 6.1 1.35 6.85 2.4 6.85 C 3.7 6.85 4.2 5.6 4.25 3.64-3.6 M 1.45 2.15 L -.1 .5 / a tall arch with two feet
fatail / 0 /  / M 0 0 C -.6 -.7 -.6 -1.6 0 -2.4 / a small tail below the loop
ka / 3.95 / j:.4 / M .4 1 L .4 4.3 C .4 6 1.3 6.85 2.35 6.85 C 3.7 6.85 4.2 5.6 4.25 3.64-3.6 M .5 3.4 C .8 2.4 1.4 1.5 2.2 .7 / a tall arch with a leg inside
kadrop / 6.2 / j:.4 / M .4 1 L .4 4.3 C .4 6 1.5 6.9 3 6.9 C 4.8 6.9 5.8 5.7 5.8 4 C 5.8 1.6 2.9 0 3 -2.4 M .5 3.4 C .8 2.5 1.4 1.8 2.2 1.1 / a tall arch with a leg inside and a tail
kav / 7 / j:.4 / M .4 1 L .4 4.3 C .4 6 1.2 6.85 2.2 6.85 C 3.5 6.85 3.9 5.4 4.1 3.6 C 4.2 2.4 4.6 1.5 5.4 1.2 C 5.6 3.2 6.2 5 7.2 6.5 M .5 3.4 C .8 2.4 1.4 1.5 2.2 .7 / a tall arch with a leg inside and a tick up
kbar / 0 /  / M .4 4 L 2.4 4 / a short bar inside the arch
tsa / 6.8 / 0: / M 3.5 4 C 3.2 2.6 3.1 1.5 3.4 .3 M 3.3 1.05 L 1.2 1.05 C .8 1.05 .5 .85 .1 .6 O 4.4 -.3 1.05 1.05 / a short stem with a bar to the left and a ring at its foot
za / 6 / 0: / M 3.4 4 C 3 2.5 2.9 1.6 3.1 .5 C 3.3 -.7 4 -.95 5.4 -.85 L 5.5 -.3 M 3.1 1.1 L 1.2 1.1 C .8 1.1 .5 .9 .1 .65 / a short stem with a bar to the left and an upturned foot
haa / 5.4 / j:.2 2.9: / M 0 4 L .4 4 C .4 1.6 .9 0 1.9 -1.4 L 3.95 -.5 C 3 1.1 2.7 2.4 2.7 4 L 3.3 4 / a slanting box open at the top
zra / 8 / 6.9: / M 4.8 -.2 C 4 -1.05 2 -1 1.2 .6 C .2 2.4 .2 5 1 6.3 C 1.8 7.6 3.7 7.7 4.7 6.6 C 5.3 5.9 5.4 5 5.45 4 L 5.6 1.0 M 2.6 5.5 C 3.6 5.9 4.9 5.8 5.4 4.6 M 5.5 2.1 C 5.65 3.4 6.1 4 6.9 4 / a large open ring around an opening stroke
up / 2.8 / 0: / M .5 4 L .5 6.4 / a short stroke up from the line
upend / 1.4 / 0:1.1 / M .5 4 L .5 6.4 / a short stroke up from the line
te / 4.9 / 0: / M .4 4 L .4 2.4 C .4 1.3 1 1 2 1 L 2.9 1 C 3.3 1 3.6 .8 3.9 .5 / a stroke down that turns to the right
te_ / 3.4 / 0: / M .4 4 L .4 2.4 C .4 1.3 1 1 2 1 L 2.9 1 C 3.3 1 3.6 .8 3.9 .5 / a stroke down that turns to the right
teend / 4.4 / 0:3.7 / M .4 4 L .4 2.4 C .4 1.3 1 1 2 1 L 2.9 1 C 3.3 1 3.6 .8 3.9 .5 / a stroke down that turns to the right
tid / 4 /  / M .4 1 L .4 6.9 C 2.6 6.9 3.4 5.3 3.4 3.8 C 3.4 2.6 3 1.9 2.4 1.1 / an upright with a large bow to the right
ti / 5.6 / 0:.2 2.9: / M 0 4 L .4 4 L .4 2.4 C .4 1.3 1 1 2 1 L 3 1 C 3.4 1 3.8 .8 4.1 .5 M 3.2 4 L 2.65 4 L 2.65 1 / a stroke down that turns to the right under a second stem
to / 5.7 / 0: / M .4 4 L .4 2.4 C .4 1.4 1 1.1 2 .9 L 3.6 .5 L 3.6 4 / a box under the line
toend / 4.4 / 0:3.6 / M .4 4 L .4 2.4 C .4 1.4 1 1.1 2 .9 L 3.6 .5 L 3.6 4 / a box under the line
tick / 0 /  / M 0 .3 L .8 -1.4 / a short slanting stroke below
uptick / 0 /  / M -.7 6.4 L .3 4.2 / a short slanting stroke above
tpa / 5.6 / .4:1.8 / M .4 7 L .4 1.1 L 3.3 1.1 C 2.3 2.3 1.8 3.2 1.8 4.6 C 1.8 6.2 2.7 6.9 3.8 6.9 C 5.2 6.9 5.8 5.6 5.9 3.64-3.6 / an upright with a foot and an arch
tpadrop / 7.8 / .4:1.8 / M .4 7 L .4 1.1 L 3.3 1.1 C 2.3 2.3 1.8 3.2 1.8 4.6 C 1.8 6.2 3 6.9 4.4 6.9 C 6.4 6.9 7.2 5.6 7.2 4 C 7.2 1.8 4.4 0 4.5 -2.4 / an upright with a foot and an arch that ends in a tail
tpb / 8 / 0:3.9 / M 1.9 4 L 1.9 1.4 M 1 1.4 L 5.4 1.4 C 4.4 2.5 3.9 3.4 3.9 4.6 C 3.9 6.2 4.9 6.9 6 6.9 C 7.5 6.9 8.1 5.6 8.3 3.64-3.6 / a short stem on a foot, with an arch
below / 0 /  / M 0 0 L 1.2 0 C 2.1 0 2.3 -.6 2 -1.5 / a small hook below
tma / 5 /  / M 4.4 7 C 3.2 5.2 2.6 3 2.7 1.1 C 1.1 1.2 .4 2.4 .4 4 C .4 5.6 1.1 6.4 2.1 6.35 C 2.8 6.3 3.2 5.7 3.4 4.8 / a bowl closed by a long stroke up
loopt / 6.1 / 3.7: / M 2.8 1.2 C 2.1 2.2 1.4 3 .4 3.9 C .3 5.8 .7 6.85 2 6.85 C 3.4 6.85 3.8 5.4 3.7 4 C 3.6 2.9 3.3 2 2.8 1.2 / a pointed drop above the line
tda / 5.1 / 0: / M .4 4 L 1.35 -.5 L 3.25 .6 L 1.8 4 / a slanting box under the line
tdaend / 4.6 / 0:4 / M .4 4 L 1.35 -.5 L 3.25 .6 L 1.8 4 / a slanting box under the line
tdaleg / 5.1 / 0: / M .4 4 L 2 -1.9 M 1.45 .1 L 3.2 .9 L 1.8 4 / a slanting box with a long leg
daleg / 0 /  / M 3.2 .6 L 5.2 .6 / a short bar to the right at the foot
ttsa / 5.5 / 0: / M 3.7 4 C 3.7 2.5 3.1 2.1 2.2 1.6 M 3.62 3.2 C 3.4 2.3 2.6 1.9 1.8 1.2 O 1.35 .1 1.0 1.05 / a stem that sweeps to a small ring
tja / 5.3 / 0: / M 3.2 4 C 3.1 2.9 3.6 2.1 3.6 1.1 L 1.9 1.1 C .8 1.1 .4 .6 .4 -.05 C .4 -.8 .9 -1.1 1.9 -1.1 L 3.1 -1.15 C 3.6 -1.2 3.9 -1.3 4.2 -1.6 / a stem that winds like the letter S
twa / 6.1 / 0: / M .4 4 L 1.7 .2 O 3.35 .4 1.6 1.55 / a slanting stroke with a round ring at its foot
tka / 4.3 / j:.8 / M .3 1.35 L 2.2 1.35 C 1.1 2.5 .7 3.3 .7 4.5 C .7 6.1 1.6 6.85 2.6 6.85 C 4 6.85 4.5 5.6 4.6 3.64-3.6 / an arch with a foot to the left
tkadrop / 6.5 / j:.8 / M .3 1.35 L 2.2 1.35 C 1.1 2.5 .7 3.3 .7 4.5 C .7 6.1 1.8 6.9 3.3 6.9 C 5.1 6.9 6.1 5.7 6.1 4 C 6.1 1.6 3.2 0 3.3 -2.4 / an arch with a foot to the left and a tail
tnia / 8.3 / 5.4: / M .4 4 L 3.3 4 C 4 2.4 3.6 .8 2.2 .8 C .9 .8 .4 2.4 .4 4.1 C .4 6.3 1.4 7.35 2.9 7.35 C 4.7 7.35 5.4 5.7 5.3 3.8 C 5.2 2 4.5 .9 3.9 -.4 L 5.9 -.4 / a large loop and an arch that crosses the line to a foot
tdza / 4.3 / 0: / M 2.8 4 L 2.8 6.6 L .4 6.6 L .4 3 C .4 .5 1 -.7 2.2 -.8 C 2.7 -.85 3.2 -.85 3.4 -.2 / a small box on the line over a long hook
sie / 5.7 / 0: / M 3.5 4 C 3.2 3 3.3 2 3.5 1.2 L 3.6 -.8 L 1.7 -.8 C 1.2 -.8 1 -1 .7 -1.25 M 3.5 1.3 L 1.2 1.3 C .7 1.3 .4 1.1 0 .85 / a stem with two bars to the left
sie2 / 5.7 / 0: / M 3.4 4 C 3.1 3 3.2 2.1 3.3 1.3 L 1.2 1.3 C .7 1.3 .4 1.1 0 .85 M 2.1 1.3 L 2.4 -.8 L 1.2 -.8 C .8 -.8 .5 -1 .2 -1.25 / a stem with two bars to the left, the lower one set in
vee / 0 /  / M -.75 6.7 L -.1 4.2 M .75 6.7 L .1 4.2 / a small V on top
slash / 0 /  / M -.45 -.62 L .45 .62 / a short slanting dot
diag / 0 /  / M -1.1 .9 L 1 -.8 / a slanting dash
ring / 0 /  / W .6 O 0 0 .95 .95 / a small ring
mga / 5.4 /  / M 5.7 3.64-3.6 C 5.7 5.7 5.2 7.2 3.8 7.2 C 3 7.2 2.6 6.9 2.3 6.3 M .4 4 L 3.7 4 C 4.1 2.2 3.8 .75 2.2 .75 C 1 .75 .4 1.7 .4 3.7 C .4 5.6 .6 7.2 1.5 7.2 C 1.9 7.2 2.1 6.8 2.3 6.3 / a loop with a double arch over it
pta / 7.2 / 0: / M 2.4 4 C 1.8 4.6 1.1 5 .4 5.4 C .7 6.6 1.4 7.1 2.6 7.1 C 4.2 7.1 4.8 5.8 4.8 4 L 4.9 1.0 / a pointed loop on the line and a stem below
sja / 3.8 / 0: / M 2.5 4 C 2.6 2.3 2.3 1.1 .7 .4 / a short stem that sweeps to the left
hda / 4.4 / 1.1: / M .3 7.3 C 1 7.2 1.1 6.5 1.1 5.5 L 1.1 2.5 C 1.1 .3 1.8 -.3 3.4 -.3 L 3.6 .4 / a tall stem through the line with an upturned foot
hdam / 5.4 / 0: / M .4 7.3 C 1.3 7.2 1.6 6.5 1.6 5.5 L 1.6 2.5 C 1.6 .3 2.3 -.3 4 -.3 L 4.2 .4
topbar / 0 /  / M -1.9 7.2 L 1.9 7.2 / a bar across the top
stick / 0 /  / M 0 7.2 L 0 8.8 / a short stick on top
post / 2.9 / 0: / M .4 7 L .4 1 / an upright through the line
tra / 6 / 0: / M .4 4 L 2.2 -1.4 M 1.2 1.75 L 2.9 1.75 C 4.4 1.75 4.6 .7 4.2 -.7 / a slanting stroke with a small bow beside it
anus / 5.3 /  / O 1.5 4 1.35 1.35 M 2.7 7.2 C 5.4 6 5.4 2.4 3 .9 / a ring with a large bow to its right
bigring / 5 /  / O 2.3 4 2.0 2.05 / a large ring
tworings / 7.3 /  / O 1.8 4 1.6 1.7 O 5.1 4 1.6 1.7 / two rings side by side
zigzag / 8.6 /  / M 2 6.7 L .4 4 L 2 1.4 L 5 6.7 M 2 6.7 L 5 1.4 L 8 6.9 / two crossed diamonds, the second open
damaru / 6.3 /  / M .4 .8 L .4 6.9 L 5.6 .8 L 5.6 6.9 Z / two uprights joined by a cross
three / 4.3 /  / M .1 6.6 C .9 7.5 3.6 7.6 3.5 5.6 C 3.4 4.3 2.4 4 .6 4 M 1.8 4 C 3.5 4 3.8 3 3.7 2.3 C 3.5 .5 1.2 .4 .1 1.5 / like the figure 3
threeback / 4.3 /  / M 3.9 6.6 C 3.1 7.5 .4 7.6 .5 5.6 C .6 4.3 1.6 4 3.4 4 M 2.2 4 C .5 4 .2 3 .3 2.3 C .5 .5 2.8 .4 3.9 1.5 / like the figure 3 turned round
aliend / 5.2 / 0:4.3 / M 4 4 L 4.7 4 L 4 2.1 / a bar that ends in a slanting stroke down
cee / 4.2 / j:.4 / M 3.4 1.7 C 3.3 1 2.7 .95 2 1 C .9 1.1 .4 2.3 .4 4 C .4 5.9 1.2 6.95 2.4 6.95 C 3.9 6.95 4.4 5.6 4.5 3.64-3.6 / a tall arch that curls in at its foot
agca / 5.6 / 0: / M 3.6 4 C 3.3 3 3.2 2.1 3.4 1.2 L 1.3 1.2 C .8 1.2 .4 1 0 .75 M 3.4 1.2 C 4.2 .5 4.4 -.2 4.1 -.8 C 3.7 -1.5 2.7 -1.5 2.3 -.8 / a stem with a bar to the left and a curl at its foot
agtta / 5.3 / 0: / M 1.1 4 L 3.4 1.2 L 1.9 -.4 L .3 2 / a slanting stroke that turns back in a sharp V
bowv / 8.3 / 0: / M .8 4 C .1 2.8 .3 .75 2.05 .75 C 3.9 .75 4 2.6 3.45 4 L 4.9 .7 L 5.4 .7 L 6.9 4 / a round loop and a V under the line
agdda / 6.1 / 0: / M .4 4 C 1 1.5 1.6 -1.1 3 -1.1 C 4.5 -1.1 4.5 0 3.7 .9 C 3 1.7 3 2.6 3.8 2.6 L 4.7 2.5 / a slanting stroke that winds up into a curl
agnna / 4.9 / 0: / M .4 4 C 1 2 1.5 .9 2.7 0 D 3 -.2 2 / a slanting stroke that ends in a dot
agtear / 5.1 / 0: / M .4 4 C .9 1.6 1 -.2 2.5 -.25 C 3.9 -.3 3.8 1.2 3.3 2 C 2.9 2.7 2.2 3.1 1.6 4 / a narrow drop under the line
agda / 5.1 / 0: / M .4 4 L 1.35 -.5 L 3.35 .6 L 2.7 1.9 / a slanting stroke that turns back up in a hook
agpa / 5.1 /  / M 5.45 3.64-3.6 C 5.4 6 4.6 7.35 3.1 7.35 C 1.3 7.35 .4 5.9 .4 4 L 3.6 4 C 4.1 2.2 3.8 .8 2.2 .8 C 1.2 .8 .7 1.3 .5 2.1 / a tall arch over an open ring
agpadrop / 7.3 /  / M 4.2 -2.4 C 4.1 0 6.9 1.6 6.9 4.2 C 6.9 6.4 5.6 7.4 3.8 7.4 C 1.6 7.4 .4 5.9 .4 4 L 3.6 4 C 4.1 2.2 3.8 .8 2.2 .8 C 1.2 .8 .7 1.3 .5 2.1 / a tall arch over an open ring, with a tail
agpb / 7 / 0:3 / M .6 1.4 L 4.5 1.4 C 3.5 2.5 3 3.4 3 4.6 C 3 6.2 4 6.9 5.1 6.9 C 6.6 6.9 7.2 5.6 7.3 3.64-3.6 / two bars and an arch
agpha / 5.1 /  / M 5.45 3.64-3.6 C 5.4 6 4.6 7.35 3.1 7.35 C 1.3 7.35 .4 5.9 .4 4 L 3.6 4 C 4 2.2 3.3 1.5 2.2 1.4 C 1 1.3 .4 .9 .4 0 C .4 -.8 1.2 -1 2.1 -1 C 3 -1 3.5 -1.1 3.9 -1.5 / a tall arch over a stroke that winds like the letter S
agzha / 8 / 6.9: / M 4.6 .3 C 3.8 -1 2.2 -.95 1.3 .6 C .2 2.4 .2 5 1 6.3 C 1.8 7.6 3.7 7.7 4.6 6.2 C 5.4 4.8 5.4 3 5.55 1.0 M 5.5 2.1 C 5.65 3.4 6.1 4 6.9 4 / a large open ring and a stem
agza / 5.7 / 0: / M 3.6 4 C 3.2 2.9 3.4 1.6 3.3 .3 C 3.2 -.6 2.6 -.8 1.9 -.8 C 1.2 -.8 .8 -1 .5 -1.3 M 3.4 1.3 L 1.2 1.3 C .7 1.3 .4 1.1 0 .85 / a stem with a bar to the left and a sweep to the left at its foot
agah / 8.4 / 4.8: / M 1.2 .5 C .2 2.3 .2 4.4 .8 5.7 C 1.7 7.5 4.3 7.6 5.3 5.9 C 6 4.7 6.3 3 5.8 1.9 C 5.2 .5 3 .4 2.8 2.2 C 2.7 3.5 3.6 4 4.8 4 / a large bow that curls in to a ring on the line
lean / 4.4 / 1.05: / M .4 6.5 L 1.7 .9 / a slanting stem through the line
halfu / 4 /  / M .5 4 C .5 2.7 1 1.6 1.8 .7 L 2.2 .7 L 3.1 4 Z / a small triangle that points down
halfufin / 4.4 /  / M .5 4 L 3.7 5.7 L 3.7 2.3 Z / a small triangle that points to the left
halfya / 4.5 / 1.5: / M 1.5 4 C 1.4 2.3 .9 1 0 -.4 L 2.2 -.4 / a stem that sweeps to a foot
halfyafin / 3.6 /  / M .4 4.36+3 C .4 2.3 -.1 .9 -1 -.3 C 1.7 -.3 3.2 1.7 3.2 4.1 C 3.2 5.4 2.7 6.3 2 7.1 / a stem that sweeps to a foot inside a large bow
halfyafin2 / 4 /  / M .4 7 L .4 1.1 C 2.6 1.3 3.5 2.6 3.5 4.2 C 3.5 5.4 3 6.3 2.5 7 / an upright closed by a large bow
khook / 3.95 / j:.4 / M 1.7 .7 C 1 1.8 .4 2.6 .4 4 C .4 5.4 1.3 6.15 2.35 6.15 C 3.6 6.15 4.1 5.2 4.2 3.64-3.6 / an arch open below
lahigh / 0 /  / M 0 5 L .5 8.2 M -1.9 8.55 C -1 8.15 -.2 8.25 .85 8.25 / a flag to the left on top
halfyam / 3.3 / 0: / M .5 4 C .4 2.3 -.1 1 -1 -.4 L 1.2 -.4 / a stem that sweeps to a foot
bo / 8.8 / 7: / M .4 4 L 7 4 M 2 .75 C .9 .75 .4 1.7 .4 3.7 C .4 5.9 1.6 7.4 3.7 7.4 C 5.8 7.4 7 5.9 7 3.7 C 7 1.7 6.6 .75 5.4 .75 C 4.4 .75 3.7 1.4 3.7 2.4 C 3.7 1.4 3 .75 2 .75 M 3.7 2.2 L 3.7 4
bof / 7.4 /  / M .4 4 L 7 4 M 2 .75 C .9 .75 .4 1.7 .4 3.7 C .4 5.9 1.6 7.4 3.7 7.4 C 5.8 7.4 7 5.9 7 3.7 C 7 1.7 6.6 .75 5.4 .75 C 4.4 .75 3.7 1.4 3.7 2.4 C 3.7 1.4 3 .75 2 .75 M 3.7 2.2 L 3.7 4
bos / 8 / 7: / M .4 4 L 7 4 M 2 .75 C .9 .75 .4 1.7 .4 3.7 C .4 5.9 1.6 7.4 3.7 7.4 C 5.8 7.4 7 5.9 7 3.7 C 7 1.7 6.6 .75 5.4 .75 C 4.4 .75 3.7 1.4 3.7 2.4 C 3.7 1.4 3 .75 2 .75 M 3.7 2.2 L 3.7 4
po / 8.8 / 7: / M .4 4 L 7 4 M .3 .6 C .9 1 1.4 1 2 1 C 3.1 1 3.7 1.4 3.7 2.6 L 3.7 4 M .4 4 C .4 6 1.6 7.4 3.7 7.4 C 5.8 7.4 7 5.9 7 3.7 C 7 1.7 6.6 .75 5.4 .75 C 4.4 .75 3.7 1.4 3.7 2.4
pof / 7.4 /  / M .4 4 L 7 4 M .3 .6 C .9 1 1.4 1 2 1 C 3.1 1 3.7 1.4 3.7 2.6 L 3.7 4 M .4 4 C .4 6 1.6 7.4 3.7 7.4 C 5.8 7.4 7 5.9 7 3.7 C 7 1.7 6.6 .75 5.4 .75 C 4.4 .75 3.7 1.4 3.7 2.4
pos / 8 / 7: / M .4 4 L 7 4 M .3 .6 C .9 1 1.4 1 2 1 C 3.1 1 3.7 1.4 3.7 2.6 L 3.7 4 M .4 4 C .4 6 1.6 7.4 3.7 7.4 C 5.8 7.4 7 5.9 7 3.7 C 7 1.7 6.6 .75 5.4 .75 C 4.4 .75 3.7 1.4 3.7 2.4
qo / 8.5 / j:.4 6.7: / M 1.7 .7 C 1 1.8 .4 2.7 .4 4.1 C .4 6.1 1.6 7.2 3.6 7.2 C 5.6 7.2 6.7 5.8 6.7 3.7 C 6.7 1.7 6.1 .75 4.9 .75 C 3.7 .75 3.2 1.6 3.2 2.5 C 3.2 3.1 3.4 3.6 3.55 4 L 6.7 4
qof / 7.1000000000000005 / j:.4 / M 1.7 .7 C 1 1.8 .4 2.7 .4 4.1 C .4 6.1 1.6 7.2 3.6 7.2 C 5.6 7.2 6.7 5.8 6.7 3.7 C 6.7 1.7 6.1 .75 4.9 .75 C 3.7 .75 3.2 1.6 3.2 2.5 C 3.2 3.1 3.4 3.6 3.55 4 L 6.7 4
qos / 7.7 / j:.4 6.7: / M 1.7 .7 C 1 1.8 .4 2.7 .4 4.1 C .4 6.1 1.6 7.2 3.6 7.2 C 5.6 7.2 6.7 5.8 6.7 3.7 C 6.7 1.7 6.1 .75 4.9 .75 C 3.7 .75 3.2 1.6 3.2 2.5 C 3.2 3.1 3.4 3.6 3.55 4 L 6.7 4
ko / 8.5 / j:.4 6.7: / M .4 1 L .4 4.1 C .4 6.1 1.6 7.2 3.6 7.2 C 5.6 7.2 6.7 5.8 6.7 3.7 C 6.7 1.7 6.1 .75 4.9 .75 C 3.7 .75 3.2 1.6 3.2 2.5 C 3.2 3.1 3.4 3.6 3.55 4 L 6.7 4 M .5 3.4 C .8 2.4 1.4 1.5 2.2 .7
kof / 7.1000000000000005 / j:.4 / M .4 1 L .4 4.1 C .4 6.1 1.6 7.2 3.6 7.2 C 5.6 7.2 6.7 5.8 6.7 3.7 C 6.7 1.7 6.1 .75 4.9 .75 C 3.7 .75 3.2 1.6 3.2 2.5 C 3.2 3.1 3.4 3.6 3.55 4 L 6.7 4 M .5 3.4 C .8 2.4 1.4 1.5 2.2 .7
kos / 7.7 / j:.4 6.7: / M .4 1 L .4 4.1 C .4 6.1 1.6 7.2 3.6 7.2 C 5.6 7.2 6.7 5.8 6.7 3.7 C 6.7 1.7 6.1 .75 4.9 .75 C 3.7 .75 3.2 1.6 3.2 2.5 C 3.2 3.1 3.4 3.6 3.55 4 L 6.7 4 M .5 3.4 C .8 2.4 1.4 1.5 2.2 .7
mahigh / 0 /  / M -1.6 6.5 L -1.9 8.5 M -2.25 8.3 C -1.3 8.6 -.4 8.55 .6 8.9
lahigher / 0 /  / M -1 6.2 C -.8 7 -.4 7.6 -.15 8.5 M -2.7 8.8 C -1.8 8.4 -1 8.5 .2 8.5
conn / 1.3 / 0: /
"""
FORMS_ = """
crown tailup : 1820i
crown drop : 1820i1 1821i 185Di
drop : 1820i2,F1 1821i1,F1 185DF3
crown tooth : 1820I 1821I1 1887I
crown : 1820I1 1821I 1828I1,i1 185DI
tooth : 1820M 1821M 1828M 185DM1 1887M
tooth tooth : 1820M1 182CM3 182DM3 1863M 1874M
tailup : 1820F 1821F 1828F 185DF1
crown hook : 1822i 185Ei 1873i
hook : 1822i1,F 1835i1,F1 185Ei1,F 1873i1,F 1836F
hook slash@1.9,-1.3 : 1822i2
crown shin : 1822I 1845I1 185EI 1873I 1888I
shin : 1822I1,M 1835I,i 1836I1,M1,i1 1855I,M,F,i 186AI,i 1845M3 185EM 1873M 1888M
tooth shin : 1822M1 185EM1 1873M2
shin shin : 1822M2 1836M2 1873M1
crown bowend : 1823i 1824i 1849i1
crown bow : 1823I 1824I 1849I
bow : 1823M 1824M,I1 1825M 1826M,I1 1838M1 1847M2 1849M 1860M1
tooth bow : 1823M1 1824M1 1849M1
ba : 1823F 1824F,i1 1825F 1826F,i2 1838F1 1847F1 1849F 1860F1 182Ai,I,M 184Bi,I,M
bowend : 1823F1 1824F1 1825F2 1826F2 1849F1 1860F3
ba slash@2.9,-1.3 : 1824i2 1826i3
crown bow curl : 1825i 1826i 1861i
crown ba : 1825i1 1826i1 1849i
crown bow shin : 1825I 1826I 1861I
bow shin : 1825M1 1826M1 1861M
tooth bow shin : 1825M2 1826M2
bow curl : 1825F1 1826F1 1861F
crown lshin curl : 1827i
crown lshin : 1827I
lshin : 1827M 1838M,i,I 1876M1,i1,I1
lshin curl : 1827F 1838F
crown slash@2.8,-1.1 : 1828i,I
bartooth slash@2.9,-1.1 : 1828i2,I2
tooth slash@.8,-1.1 : 1828M1
tooth_ slash@.5,-1.1 slash@2.7,-1.4 : 1828M3 1863M1
tailup slash@2.4,-1.2 : 1828F1
tailup slash@1.2,-1.3 slash@3.4,-1.6 : 1828F3 1863F
tooth khook : 1829i,I,M 184Ai,I,M 1862i,I,M
tooth shin drop : 1829F
badrop : 182AF
bow drop : 182AF1 184BF
pa : 182Bi,I,M
padrop : 182BF
arch : 182Ci,I 182Di1,I1 1863i,I 1874i,I
arch slash@2.0,-1.2 slash@3.9,-1.4 : 182Ci1,I1 182Di,I
khook : 182Ci2,I2,M 182Di2,I2,M 184Ei1,I1,M2 1863i1,I1,M2 1874i1,I1,M2 1889i,I,M
khook slash@.7,-1.5 slash@2.8,-1.5 : 182Ci4,I4,M4 182Di4,I4,M4 1874i2,I2,M4
tooth tooth slash@.7,-1.1 slash@3.6,-1.1 : 182CM1 182DM1 184DM 1874M1
tooth tailup : 182CF 182DF1
tooth tailup slash@2.8,-1.1 slash@5.2,-1.3 : 182CF1 182DF3
shin drop : 182DF
crown maflag@2.3,0 : 182Ei,I 184Fi,I
tooth_ maflag@.5,0 : 182EM 184FM
matail : 182EF
crown lahigh@2.4,0 : 182Fi,I
bartooth laflag@2.8,0 : 182Fi1,I1
tooth_ laflag@.5,0 : 182FM
latail : 182FF
sa : 1830i,I 1831i1,I1
sam : 1830M 1831M1
safin : 1830F
satail : 1830F1
sam curl : 1830F2
sa slash@2.4,9.15 slash@4.6,9.15 : 1831i,I
sam slash@1.6,9.15 slash@3.8,9.15 : 1831M
safin slash@1.6,9.15 slash@3.8,9.15 : 1831F
ta : 1832i,I,M1 1833i1,I 1868i,I2
under : 1832M 1833M1,i,I1 1868M3
ta curl : 1832F
bow tooth : 1833M 1868M2
bow tailup : 1833F 1868F
under curl : 1833F1
lead cha : 1834i,I
cha : 1834M
cha curl : 1834F
jm : 1835M 1854M,i,I
jm curl : 1835F 1854F
ya : 1836i,I,M
ra : 1837i,I,M 1875i,I,M
hookra : 1837F 1858i,I,M,F
ba fatail@2.1,.6 : 1839i,I,M
badrop fatail@2.1,.6 : 1839F
ka : 183Ai,I,M
kadrop : 183AF
kav : 183AF1
hook kbar@0,0 : 183Bi,I,M 184Di1,I1,M1
hookdrop kbar@0,0 : 183BF 184DF
lead tsa : 183Ci,I
tsa : 183CM
tsa curl : 183CF
lead za : 183Di,I
za : 183DM
za curl : 183DF
crown haa : 183Ei,I 1859i,I
haa : 183EM 1841i,I,M,F
haa curl : 183EF
zra : 183Fi,I,M
zra curl : 183FF
crown lahigh@2.4,0 haa : 1840i,I
tooth laflag@.5,0 haa : 1840M,F
bowbow bow : 1842i,I,M,F
up : 1843i,I,M
upend : 1843F
crown teend : 1844i
crown te : 1844I
te : 1844M
tooth te : 1844M1
teend : 1844F
crown tid : 1845i
crown ti : 1845I
ti : 1845M
tooth ti : 1845M1
tid : 1845F
crown toend : 1846i
crown to : 1846I
to : 1846M
tooth to : 1846M1
toend : 1846F
crown ba tick@7.45,.6 : 1847i
crown bowend tick@7.45,.6 : 1847i1
crown bow tick@7.45,.6 : 1847I
bow tick@2.5,.6 : 1847M
tooth bow tick@5.3,.6 : 1847M1
ba tick@2.5,.6 : 1847F
bowend tick@2.5,.6 : 1847F2
crown toend uptick@6.35,0 : 1848i
crown to uptick@6.35,0 : 1848I
to uptick@1.4,0 : 1848M
tooth to uptick@4.2,0 : 1848M2
toend uptick@1.4,0 : 1848F
tooth te_ drop : 184AF
tpa : 184Ci,I,M
tpb : 184Ci1,I1,M1
tpadrop : 184CF
crown tooth slash@2.8,-1.2 slash@5.6,-1.2 : 184Di,I
crown tooth ring@4.3,-.9 : 184Ei,I
tooth tooth ring@1.95,-.9 : 184EM
tooth tooth below@.6,-.7 : 184EM1
tooth tailup below@.6,-.7 : 184EF
tma : 184FF
loopt : 1850i,I,M
loopt curl : 1850F
tda : 1851i,I,M
tdaend : 1851F
lead ttsa : 1852i,I
ttsa : 1852M
ttsa curl : 1852F
lead tja : 1853i,I
tja : 1853M
tja curl : 1853F
twa : 1856i,I,M
twa curl : 1856F
tka : 1857i,I,M
tkadrop : 1857F
tooth haa : 1859M
tooth haa curl : 1859F
tnia : 185Ai,I,M,F
tdza : 185Bi,I,M
tdza curl : 185BF
sie : 185Ci,I,M
sie2 : 185Ci1,I1,M1
sie curl : 185CF
sie2 curl : 185CF1
tooth slash@.9,6.0 : 185DM
tailup slash@.9,6.6 : 185DF
drop slash@.9,6.0 : 185DF2
tooth vee@.6,0 : 185Fi,I,M
tailup vee@.4,0 : 185FF
crown bowend slash@7.35,6.0 : 1860i
crown bow slash@7.35,6.0 : 1860I
bow slash@2.4,6.0 : 1860M
ba slash@1.6,8.9 : 1860F
bowend slash@2.4,6.0 : 1860F2
tooth tooth drop : 1862F
arch slash@6.8,6.0 : 1864i,I,M3
hook slash@2.5,8.6 : 1864i1,I1,M1
tooth tooth slash@3.5,6.0 : 1864M,F
arch ring@7.0,6.3 : 1865i,I
hook ring@2.4,9 : 1865i1,I1,M1
tooth tooth ring@3.1,6.4 : 1865M,F
mga : 1866i,I,M,F
sa diag@1.6,1.6 : 1867i,I
sam diag@2.2,-1.55 : 1867M
safin diag@2.2,-1.55 : 1867F
pta : 1868i1,I
under2 : 1868M
ta slash@5.8,6.2 : 1869i,I
pta slash@6.1,6.2 : 1869i1,I1
under2 slash@2.8,6.1 : 1869i2,I3,M1
under slash@2.8,6.1 : 1869M,F
sja : 186AM,F
hda : 186Bi,I 1876i,I
hdam : 186BM,F 1876M,F
ka slash@2.5,8.7 : 186Ci,I,M
ka tooth curl slash@2.5,8.7 : 186CF
ka ring@2.4,9 : 186Di,I,M,F
sa topbar@2.6,0 stick@2.6,0 : 186Ei,I
sam topbar@2.1,0 stick@2.1,0 : 186EM,F
sa topbar@2.6,0 : 186Fi,I
sashort topbar@2.6,0 : 186FI1
sam topbar@2.1,0 : 186FM,F
samshort topbar@2.1,0 : 186FM1
post : 1870i,I,M,F
lead cha ring@3.2,6.4 : 1871i,I
cha ring@2.1,6.4 : 1871M,F
shin ring@1.6,6.3 : 1872i,I,M,F 1877i,I
curl : 1873F1
tooth tailup slash@2.8,-1 slash@5.2,-1.3 : 1874F
hookdrop : 1874F1
hookdrop slash@.9,.3 slash@3.2,1.3 : 1874F2
tra : 1875i1,I1,M1
ra curl : 1875F
jm ring@2.1,6.4 : 1877M
jm curl ring@2.1,6.4 : 1877F
lead cha slash@2.1,6.4 slash@4.5,6.4 : 1878i,I
cha slash@1.0,6.4 slash@3.4,6.4 : 1878M
cha curl slash@1.0,6.4 slash@3.4,6.4 : 1878F
anus : 1880i,I,M,F
bigring : 1880i1,I1,M1,F1
tworings : 1881i,I,M,F
zigzag : 1881i1,I1,M1,F1
damaru : 1882i,I,M,F
three : 1883i,I,M,F
threeback : 1884i,I,M,F
crown aliend : 1887i
aliend : 1887F
crown cee : 1888i
cee : 1888F 1897i,I,M,F 18A8i2,I2,M2
hookv : 1889F
crown khook slash@2.8,-1.1 : 188Ai,I
tooth khook slash@.8,-1.1 : 188AM
tooth hookdrop slash@.8,-1.1 : 188AF
agca : 188Bi,I,M
agca curl : 188BF
agtta : 188Ci,I,M
agtta curl : 188CF
bowv : 188Di,I,M,F
agdda : 188Ei,I,M
agdda curl : 188EF
agnna : 188Fi,I,M
agnna curl : 188FF
agtear : 1890i,I,M
agtear curl : 1890F
agda : 1891i,I,M
agda curl : 1891F
agpa : 1892i,I,M
agpb : 1892i1,I1,M1
agpadrop : 1892F
agpha : 1893i,I,M,F
sam slash@1,-1.2 slash@3.2,-1.2 : 1894i,I,M 18A2M
safin slash@1,-1.2 slash@3.2,-1.2 : 1894F 18A2F
agzha : 1895i,I,M,F
agza : 1896i,I,M
agza curl : 1896F
tda daleg@0,0 : 1898i,I,F,M
agah : 1899i,I,M,F
arch slash@6.8,6.4 ring@9.4,6.4 : 189Ai,I,M1
tooth tooth slash@1.6,6.2 ring@4.1,6.3 : 189AM,F
crown_ ring@5.3,1.6 : 189Bi,I
tooth_ gap ring@3.1,1.6 : 189BM,F
sa topbar@2.6,0 ring@2.6,9.55 : 189Ci,I
sam topbar@2.1,0 ring@2.1,9.55 : 189CM,F
sa gap topbar@2.6,0 ring@6.7,6.3 : 189Di,I
sam gap topbar@2.1,0 ring@6.2,6.3 : 189DM,F
lean ring@2.9,6.4 : 189Ei,I
jmup ring@5.0,6.4 : 189EM
jmup curl ring@5.0,6.4 : 189EF
shin gap ring@1.2,6.4 ring@4.2,6.4 : 189Fi,I
jm gap ring@2.0,6.4 ring@5.0,6.4 : 189FM,F
tda slash@2,6.1 : 18A0i,I,M
tdaleg slash@2,6.1 : 18A0i1,I1,M1
tda curl slash@2,6.1 : 18A0F
ta gap slash@6.2,6.4 ring@8.8,6.4 : 18A1i,I
pta gap slash@6.8,6.4 ring@9.4,6.4 : 18A1i1,I1
under slash@1.5,6.2 ring@4.1,6.3 : 18A1M,F
under2 slash@1.5,6.2 ring@4.1,6.3 : 18A1M1
sa slash@1.6,-1.2 slash@3.8,-1.2 : 18A2i,I
lean : 18A3i,I
jmup : 18A3M,F
sa diag@1.6,1.6 ring@2.6,9.55 : 18A4i,I
sa topbar@2.6,0 diag@1.6,1.6 ring@2.6,9.55 : 18A4i1,I1
sam diag@2.2,-1.55 ring@2.1,9.55 : 18A4M,F
sam topbar@2.1,0 diag@2.2,-1.55 ring@2.1,9.55 : 18A4M1
sa ring@2.6,9.55 : 18A5i,I
sam ring@2.1,9.55 : 18A5M,F
halfu : 18A6i,I,M
halfufin : 18A6F
halfya : 18A7i,I
halfyam : 18A7M
halfyafin : 18A7F
halfyafin2 : 18A7F1
ba ring@7.2,6.6 : 18A8i
cee ring@6.1,6.6 : 18A8i1
ba gap ring@7.2,6.6 : 18A8I,M,F
cee gap ring@6.1,6.6 : 18A8I1,M1
crown_ lahigh@2.4,0 ring@4.7,6.4 : 18AAi,I
tooth_ gap laflag@.5,0 ring@3.2,6.4 : 18AAM,F
"""
JOINED_ = """
bo 182A 1823,1824,1825,1826
po 182B 1823,1824,1825,1826
bo 1839 1823,1824,1825,1826 fatail@2.1,.6
qo 182C 1825,1826
qo 182D 1825,1826
ko 183A 1823,1824,1825,1826
qo 183B 1823,1824,1825,1826 kbar@0,0
bo 184B 1849
bo 182A 1861
po 182B 1861
qo 1863 1860
qo 1864 1860 slash@3.6,8.7
qo 1865 1860 ring@3.6,9.2
qo 1874 1860
bo 182A 1860 slash@3.7,8.8
po 182B 1860 slash@3.7,8.8
"""                                                         # round letter + round vowel, drawn in one sweep: drawing, first letter, vowels, what is added
SIGNS = """
1800 / birga / M 2.4 2.1 C 1.6 2.3 1.4 3.2 1.4 4 C 1.4 5 2 5.7 3 5.7 C 4.2 5.7 4.8 4.8 4.8 3.6 C 4.8 2 3.6 .4 2.5 -.9 / a small hook that curls in at the top, with a tail: opens a text
1801 / ellipsis / D 1.6 4 1.3 D 4.1 4 1.3 D 6.6 4 1.3 D 9.1 4 1.3 / four dots in a row
1802 / comma / D 1.6 4 1.3 / one dot
1803 / full stop / D 1.6 4 1.3 D 4.2 4 1.3 / two dots, one after the other
1804 / colon / D 1.6 5.35 1.3 D 1.6 2.65 1.3 / two dots side by side
1805 / four dots / D 1.6 4 1.3 D 3.2 6 1.3 D 4.8 4 1.3 D 3.2 2 1.3 / four dots in a diamond: ends a passage
1806 / todo soft hyphen / M 1 4 L 5.2 4 / a short bar on the line of the writing
1807 / sibe syllable boundary marker / M 0 4 L 3.1 4 M .5 4 L .6 1 / a bar with one tooth
1808 / manchu comma / M 1 5.7 C 2 5.7 2.6 5 2.6 4 C 2.6 3 2 2.3 1 2.3 / a small bow that opens to the start of the line
1809 / manchu full stop / M 1 5.7 C 2 5.7 2.6 5 2.6 4 C 2.6 3 2 2.3 1 2.3 M 4.1 5.7 C 5.1 5.7 5.7 5 5.7 4 C 5.7 3 5.1 2.3 4.1 2.3 / two small bows, one after the other
1810 / zero / O 2.8 3.6 2.05 3.24 / a tall ring
1811 / one / M .7 .36 L 2.2 .36 C 4 .36 4.8 1.6 4.8 3.8 C 4.8 5.9 3.9 6.8 2.7 6.8 C 1.3 6.8 .6 5.9 .6 4.7 C .6 3.6 1.3 3 2.7 3.05 / like the figure 9 with its ring left open
1812 / two / M 1.4 0 C .8 1.5 .8 3 .8 3.9 C .8 6 1.7 6.8 2.9 6.8 C 4.3 6.8 5 5.9 5 4.4 C 5 2.9 4.3 1.5 3.6 .36 L 5.8 .36 / a tall arch with a foot to the right
1813 / three / M 1.4 0 C .8 1.5 .8 3 .8 3.9 C .8 6 1.6 6.8 2.7 6.8 C 4 6.8 4.6 5.9 4.6 4.2 C 4.6 2.6 4.3 1.2 3.9 0 M 4.3 5.6 C 4.7 6.4 5.2 6.8 5.8 6.8 C 7.1 6.8 7.8 5.8 7.8 4.4 C 7.8 2.9 7.1 1.5 6.4 .36 L 8.6 .36 / two tall arches, the second with a foot to the right
1814 / four / M 2 7 C 3.2 5.5 4.5 4 4.5 2.5 C 4.5 1 3.7 .36 2.7 .36 C 1.6 .36 .9 1.1 .9 2.2 C .9 3.4 1.5 4 2.3 4.6 / a drop, open at its left shoulder
1815 / five / M 1.2 3.2 C .4 1.5 .8 .36 1.7 .36 C 2.9 .36 3.1 2 3.4 3.6 L 4.3 6.8 L 6.7 0 / a hook that climbs to a peak, with a long slope down
1816 / six / M 4.8 6.8 L 3.4 6.8 C 1.4 6.8 .7 5.4 .7 3.6 C .7 1.6 1.4 .36 2.9 .36 C 4.3 .36 5 1.2 5 2.3 C 5 3.3 4.2 3.7 2.8 3.7 M 2.8 5.2 L 2.8 2.2 / like the figure 6 with a small upright inside
1817 / seven / M .9 6.3 C 1.5 6.8 2.2 6.8 2.9 6.8 C 4.8 6.8 5.4 5.3 5.4 3.6 C 5.4 1.5 5 .36 4 .36 C 3 .36 2.9 1.2 2.9 2 C 2.9 3.2 2.7 3.9 1.9 3.9 C 1 3.9 .8 2.9 .8 1.9 C .8 1.1 .9 .6 1 0 / a large bow that ends in a smaller arch
1818 / eight / M 3.1 7 C 2 4.9 1.2 2.6 .9 .36 L 4.2 .36 C 4.2 1.5 4.3 2.2 4.6 3 / a slanting stroke, a foot, and a short stroke up
1819 / nine / M 3.2 0 C 1.6 1.7 .8 3 .8 4.6 C .8 6 1.6 6.8 2.6 6.8 C 3.7 6.8 4.3 6.1 4.3 5.2 C 4.3 4.3 3.8 3.8 3 3 L 4.9 3 / a hook that curls back to a short foot
11660 / birga with ornament / =B 0 0 =P 5.7 5.8 4.2 / the opening hook with one bow
11661 / rotated birga / =R 0 0 / the opening hook lying down
11662 / double birga with ornament / =w .75 =H 0 2.2 .75 =B 0 -1 .75 =P 4.5 6.9 3.5 =P 4.5 3.4 3.5 / two opening hooks, one on the other, with two bows
11663 / triple birga with ornament / =w .62 =H 0 3.9 .6 =H 0 1.5 .6 =B 0 -.9 .6 =P 3.7 7.3 2.4 =P 3.7 4.9 2.4 =P 3.7 2.5 2.4 / three opening hooks, one on the other, with three bows
11664 / birga with double ornament / =B 0 0 =P 5.6 5.8 4.2 =P 7.4 5.8 4.2 / the opening hook with two bows
11665 / rotated birga with ornament / =R 0 0 =P 8.6 5.6 3.9 / the lying hook with a bow
11666 / rotated birga with double ornament / =R 0 0 =P 8.6 5.6 3.9 =P 10.3 5.6 3.9 / the lying hook with two bows
11667 / inverted birga / =I 0 0 / the opening hook upside down
11668 / inverted birga with double ornament / =I 0 0 =P 6.3 3.5 4.1 =P 8 3.5 4.1 / the opening hook upside down with two bows
11669 / swirl birga / =W 0 0 / two hooks that curl round each other
1166A / swirl birga with ornament / =W 0 0 =P 7.2 5.6 5.4 / two hooks that curl round each other, with a bow
1166B / swirl birga with double ornament / =W 0 0 =P 7.2 5.6 5.4 =P 8.9 5.6 5.4 / two hooks that curl round each other, with two bows
1166C / turned swirl birga with double ornament / =Q 2.2 5.6 5.4 =Q 3.9 5.6 5.4 =W 3.4 0 / two hooks that curl round each other, after two bows
"""
OPENING = {                                                 # the parts of the opening signs, see _ornament
    "B": "M 2.4 2.1 C 1.6 2.3 1.4 3.2 1.4 4 C 1.4 5 2 5.7 3 5.7 C 4.2 5.7 4.8 4.8 4.8 3.6 C 4.8 2 3.6 .4 2.5 -.9",
    "H": "M 2.6 3 C 1.8 2.9 1.4 3.4 1.4 4 C 1.4 5 2 5.7 3 5.7 C 4.2 5.7 4.8 4.8 4.8 3.9 C 4.8 3 4.3 2.4 3.6 1.9",
    "R": "M 1 4.4 C 2.6 3 4.4 2 5.8 2 C 7 2 7.7 2.7 7.7 3.6 C 7.7 4.7 6.9 5.4 5.9 5.4 C 5 5.4 4.4 4.9 4 4.2",
    "I": "M 2.6 5.9 C 3.9 4.7 5.2 3.1 5.2 1.6 C 5.2 .2 4.4 -.5 3.2 -.5 C 2 -.5 1.4 .3 1.4 1.2 C 1.4 2.3 2.3 2.9 3.2 3.4",
    "W": "M 2.5 5.7 C 1.3 4.4 1.3 3 1.3 2.4 C 1.3 .9 1.8 .2 2.9 .2 C 3.9 .2 4.4 .7 4.4 1.7 M 3.2 3.3 C 2.9 4.6 3.6 5.5 4.6 5.5 C 5.9 5.5 6.5 4.6 6.5 3.4 C 6.5 2 6 .9 5.4 0",
    "V": "M 1.35 .1 C 1.35 -.5 1.1 -.8 .75 -.8 C .25 -.8 0 -.3 0 .3 C 0 1 .4 1.5 1 1.5 C 1.8 1.5 2.1 1 2.45 .5 M 3.7 0 C 3.7 -.55 3.5 -.8 3.2 -.8 C 2.7 -.8 2.45 -.3 2.45 .3 C 2.45 1 2.85 1.5 3.45 1.5 C 4.6 1.5 5.1 .2 5.45 -.8 L 6.35 1.5",
}


class Box(A.K):
    """One unit is 100 font units. Bold letters are a little wider, and their left edge stays where it is."""

    def __init__(self, P, x0=0, y0=0, size=1.0):
        super().__init__(P, P.cap); self.b = y0 * 100; self.h = 100 * size; self.q = 100 * size * (1 + self.up * 0.0012); self.x0 = x0; self.dot = 0.5 * P.W * 1.18

    def x(self, v): return self.x0 + self.up * 0.38 + v * self.q


LIGHT = 0.78                                                # the share of the bold weight that the letters keep
_parts = {n: (float(w), [tuple(s.split(":")) for s in bars.split()], cmd) for n, w, bars, cmd in (re.split(r"\s*/\s*", l)[:4] for l in PARTS.strip().split("\n"))}
_words = {c[0]: c[4] if len(c) > 4 else "" for c in (re.split(r"\s*/\s*", l) for l in PARTS.strip().split("\n"))}


def _spine(P, a, b):
    s = S(a, SPINE * 100).L(b, SPINE * 100); s.wf = (P.W - (1 - LIGHT) * max(0, P.W - 72)) / P.W; return s


def compose(P, text, before, after):
    """A letter from its parts: (strokes, how many of them are the letter without its spine, its left and right edge if it joins there)."""
    k = Box(P); q = k.q; x = 0.0; bars, body = [], []
    for i, word in enumerate(text.split()):
        name, _, at = word.partition("@"); w, spans, cmd = _parts[name]
        if at:
            dx, dy = map(float, at.split(",")); body += A.draw(Box(P, dx * q, dy), cmd, LIGHT); continue
        body += A.draw(Box(P, x * q), cmd, LIGHT) if cmd else []
        for a, b in spans:
            if a == "j" and not (before or i):
                continue
            a = 0 if a == "j" else .4 if a == "0" and not (before or i) and cmd.startswith("M .4 4") else float(a); b = float(b) if b else w; shift = lambda v: x * q + v * q + (k.up * 0.38 if 0 < v < w else 0)
            bars.append([shift(a), shift(b)])
        x += w
    end = x * q; line = []
    for a, b in sorted(bars):
        if line and a <= line[-1][1] + 1:
            line[-1][1] = max(b, line[-1][1])
        else:
            line.append([a, b])
    last = max((i for i, l in enumerate(line) if abs(l[1] - end) < 1), default=None)
    if last is not None and not after:                      # nothing follows: the spine stops just past the last stroke
        line[last][1] -= 45
    if last is not None and after:
        line[last][1] += 6                                  # neighbours overlap a little, so that no seam shows
    if before and line and line[0][0] == 0:
        line[0][0] = -6
    return [_spine(P, a, b) for a, b in line] + body, len(line), 0 if before else None, end if after else None


def _ornament(P, text):
    """Signs that don't join. =B x y size: an opening hook, one of OPENING. =P x y height: a bow that curves to the right, =Q to the left. =w: thinner strokes from here on."""
    out, weight = [], 1
    for m in re.finditer(r"=(\w)((?: -?[\d.]+)+)|([^=]+)", text):
        if m[3]:
            out += A.draw(Box(P), m[3], LIGHT); continue
        x, *z = map(float, m[2].split()); k = Box(P)
        if m[1] == "w":
            weight = x; continue
        y, *z = z
        if m[1] in "PQ":
            d = 1 if m[1] == "P" else -1; h = z[0]; st = A.draw(k, f"M {x} {y} C {x + d} {y - h * .25} {x + d} {y - h * .75} {x} {y - h}", LIGHT)
        else:
            size = z[0] if z else 1; b = Box(P, x * k.q, y, size); st = A.draw(b, OPENING[m[1]], LIGHT)
        for s in st:
            s.wf *= weight
        out += st
    return out


LETTERS, WORDS, _bodies = {}, {}, {}
KIND = {"i": ("isol", 0, 0), "I": ("init", 0, 1), "M": ("medi", 1, 1), "F": ("fina", 1, 0)}
_form, _text_of = {}, {}                                    # {(code, position, number): glyph}, {glyph: parts}


def _add(name, u, text, before, after):
    def form(P):
        st, n, xl, xr = compose(P, text, before, after); return st, dict(xl=xl, xr=xr)
    LETTERS[name] = (u, form); _bodies[name] = lambda P: compose(P, text, before, after)[0]; _text_of[name] = text


for _line in FORMS_.strip().split("\n"):
    _text, _users = _line.split(" : ")
    for _u in _users.split():
        _code = int(_u[:4], 16); _made = {}
        for _f in _u[4:].split(","):
            _tag, _b, _a = KIND[_f[0]]; _n = int(_f[1:] or 0)
            if _f == "i":                                   # the shape a letter has on its own is the one in the character map
                _g = f"uni{_code:04X}"; _add(_g, _code, _text, _b, _a)
            elif (_b, _a) in _made:
                _g = _made[_b, _a]
            else:
                _g = _made[_b, _a] = f"uni{_code:04X}.{_tag}{_n or ''}"; _add(_g, None, _text, _b, _a)
            _form[_code, _f[0], _n] = _g
CODES = sorted({c for c, _, _ in _form})


def in_words(text):
    """The parts of a letter in plain words: "a short tooth, twice, then ..."."""
    out = []
    for w in (w.partition("@")[0] for w in text.split()):
        if _words[w] and out and out[-1][0] == _words[w]:
            out[-1][1] += 1
        elif _words[w]:
            out.append([_words[w], 1])
    return ", then ".join(s + ("" if n == 1 else ", twice") for s, n in out)


for _u in CODES:
    WORDS[_u] = in_words(_text_of[f"uni{_u:04X}"])


def form(u, kind, n=0):
    """The glyph of a letter: the plain form of that position if it has no such variant."""
    return _form.get((u, kind, n)) or _form.get((u, kind, 0)) or f"uni{u:04X}"


for _g, _t, _b, _a in [("conn", "conn", 1, 1), ("uni1828.mvs", "tailup slash@5.3,1.8", 1, 0), ("uni185D.bow", "tooth drop", 1, 0), ("uni185D.round", "tooth drop slash@-1.6,8.7", 1, 0), ("uni185D.roundm", "tooth slash@-1.6,8.7", 1, 1), ("uni182E.bow", "tooth_ mahigh@0,0", 1, 1), ("uni182F.bow", "tooth_ lahigher@0,0", 1, 1),
                       *((f"uni{u:04X}.bow", t, 1, 0) for t, us in (("tooth drop", (0x1820, 0x1821)), ("shin curl", (0x1822, 0x185E, 0x1873))) for u in us)]:
    _add(_g, None, _t, _b, _a)
_round = {}                                                 # {(first letter's glyph, vowel's glyph): the two in one}
for _line in JOINED_.strip().split("\n"):
    _d, _c, _vs, *_more = _line.split(); _c = int(_c, 16)
    for _v in (int(v, 16) for v in _vs.split(",")):
        for _k in "IM":
            for _k2, _n in (("M", 0), ("M", 1), ("F", 0), ("F", 1), ("F", 2)):
                _g2 = _form.get((_v, _k2, _n)); _t2 = _text_of.get(_g2, "").split()
                if _n and not _g2 or _t2[:1] == ["tooth"]:
                    continue
                _t = " ".join([_d + "f" if _k2 == "F" and "curl" not in _t2 else _d + "s" if "curl" in _t2 else _d, *(w for w in _t2 if w in ("shin", "curl")), *_more])
                for _m in {form(_c, _k, n) for n in range(4) if _text_of[form(_c, _k, n)].split()[0] in ("ba", "pa", "hook", "khook", "ka")}:
                    _name = f"{_m}_{_g2[3:]}".replace(".init", ".i").replace(".medi", ".m").replace(".fina", ".f"); _name = _name.replace(".", "", 1) if _name.count(".") > 1 else _name
                    if (_m, _g2) not in _round:
                        _add(_name, None, _t, _k == "M", _k2 == "M"); _round[_m, _g2] = _name

for _line in SIGNS.strip().split("\n"):                      # punctuation, digits and opening signs: they stand alone
    _c, _name, _cmd, _words = re.split(r" / ", _line); _c = int(_c, 16); WORDS[_c] = _words
    LETTERS[f"uni{_c:04X}"] = (_c, lambda P, t=_cmd: (_ornament(P, t), dict(xl=None, xr=None))); _bodies[f"uni{_c:04X}"] = lambda P, t=_cmd: _ornament(P, t)
_add("uni180A", 0x180A, "conn", 1, 1); WORDS[0x180A] = "a bar on the line that makes a join longer"
for _c, _t, _w in ((0x1885, "=w .74 =V -5.6 10.4", "two small curls and a tick, above the letter"), (0x1886, "=w .58 =V -5.6 10.2 .75 =V -5.6 12.8 .75 =V -5.6 15.4 .75", "three rows of two small curls and a tick, above the letter"), (0x18A9, "M -3 -2.6 L -1.6 -2.6 C -.6 -2.6 -.4 -3.2 -.7 -4", "a small hook below the letter")):     # signs over or under the letter before them
    WORDS[_c] = _w; LETTERS[f"uni{_c:04X}"] = (_c, lambda P, t=_t: (_ornament(P, t), dict(xl=0, xr=0))); _bodies[f"uni{_c:04X}"] = lambda P, t=_t: _ornament(P, t)
AS_TYPED = True                                             # the published font keeps another form under the bare code of 126 letters: describe the letter that a reader sees
JOINERS = (0x180B, 0x180C, 0x180D, 0x180E, 0x180F, 0x202F)

# Which form a letter takes in a word. One rule a line: letters, position, the variant it takes | letters just before _ letters just after.
VOWELS = dict(V="1820 1821 1822 1823 1824 1825 1826 1827 1843 1844 1845 1846 1847 1848 1849 185D 185E 185F 1860 1861 1873", TODO="1820 1843 1844 1845 1846 1847 1848 1849", SIBE="1820 1823 185D 185E 185F 1860 1861 1873",
              A="1820 1823 1824", E="1821 1825 1826 1827", MVS="180E", NNBSP="202F")
RULES_ = """
1828 M1 | _ V
1828 F.mvs | _ MVS
1831 I1 | _ 1822
1831 M1 | _ 1822
1832 M1 | _ -1820 1821 1822 1823 1824 1825 1826
1833 M1 | _ V
1833 I1 | NNBSP _
1835 F1 | _ MVS
1838 F1 | _ MVS
1820 i2 | MVS _
1821 i1 | MVS _
1820 i2 | NNBSP _
1821 i1 | NNBSP _
1820 I1 | NNBSP _
1822 i1 | NNBSP _
1822 I1 | NNBSP _
1824 i1 | NNBSP _
1824 I1 | NNBSP _
1826 i2 | NNBSP _
1826 I1 | NNBSP _
1836 I1 | NNBSP _ 1822
1822 M2 | 1820 1821 1823 1824 1825 1826 1827 _
1845 M1 | TODO _
1847 M2 | 1847 _
1847 F1 | 1847 _
1849 F1 | 1857 1858 _
184D I1 | _ 1844 1845 1848 1849
184D M1 | _ 1844 1845 1848 1849
184E I1 | _ 1844 1845 1848 1849
184E M2 | _ 1844 1845 1848 1849
184E M1 | TODO _ -TODO
185D M1 | SIBE 1868 1869 _
185D F1 | SIBE 1868 1869 _
1860 M1 | SIBE 1868 1869 _
1860 F1 | SIBE 1868 1869 _
185E M1 | SIBE _
1873 M1 | SIBE _
1863 M1 | _ -V
1863 I1 | _ 185D 185E 1860 1873
1863 M2 | _ 185D 185E 1860 1873
1864 I1 | _ 185D 185E 1860 1873
1864 M1 | _ 185D 185E 1860 1873
1865 I1 | _ 185D 185E 1860 1873
1865 M1 | _ 185D 185E 1860 1873
1868 I2 | _ 1820 1823 185E 1873
1868 M3 | _ 1820 1823 185E 1873
1868 M2 | _ -V
1869 I1 | _ 185D 1860 1861
1869 M1 | _ 185D 1860 1861
186F I1 | _ 185E
186F M1 | _ 185E
1874 I1 | _ 185D 1860 1873
1874 M2 | _ 185D 1860 1873
1874 M1 | 1820 1823 1860 1873 _ -V
1874 M2 | 185D 1861 _ -V
1874 F1 | 185D 1861 _
1876 I1 | _ 1823 1860 1861 1873
1876 M1 | _ 1823 1860 1861 1873
182C I2 | _ -A
182D I2 | _ -A
1824 I1 | _ 1824
1826 I1 | _ 1826
182D F3 | _ MVS
"""
_hudum = range(0x1820, 0x1843); _glyphs = {u: sorted({g for (c, _, _), g in _form.items() if c == u} | {f"uni{u:04X}"}) for u in CODES}
_glyphs.update({0x180E: ["uni180E"], 0x202F: ["uni202F"]}); _glyphs[0x1828].append("uni1828.mvs")


def _class(words):
    """The glyphs of a list of letters and group names; a list that starts with - means every other letter."""
    no = words.startswith("-"); us = [int(w, 16) for x in words.lstrip("-").split() for w in VOWELS.get(x, x).split()]
    return "[" + " ".join(g for u in (us if not no else [c for c in CODES if c not in us]) for g in _glyphs[u]) + "]"


def _rules():
    L, n = [], 0
    vs = {1: "uni180B", 2: "uni180C", 3: "uni180D", 4: "uni180F"}
    for tag, kind in (("init", "I"), ("medi", "M"), ("fina", "F")):
        L += [f"feature {tag} {{"] + [f" sub uni{u:04X} by {form(u, kind)};" for u in CODES if form(u, kind) != f"uni{u:04X}"] + [f"}} {tag};"]
    L += ["feature rclt {", " lookup ASKED {"]               # a form asked for with a variation selector
    for u in CODES:
        for k in "iIMF":
            L += [f"  sub {form(u, k)} {v} by {form(u, k, i)};" for i, v in vs.items()] if k == "i" or form(u, k) != form(u, "i") else []
    L += [" } ASKED;"]

    def rule(a, g, b, h, ignore=()):
        nonlocal n; n += 1
        L.extend([f" lookup R{n} {{", *(f"  ignore sub {x} {g}' {y};" for x, y in ignore), f"  sub {a} {g}' {b} by {h};", f" }} R{n};"])
    first = "[" + " ".join(sorted({form(u, k, i) for u in CODES if u not in set(map(lambda x: int(x, 16), VOWELS["V"].split())) for k, i in (("I", 0), ("I", 1), ("I", 2))})) + "]"
    for u, k, i in ((0x1825, "M", 1), (0x1826, "M", 1), (0x1823, "F", 1), (0x1824, "F", 1), (0x1825, "F", 1), (0x1826, "F", 1), (0x1860, "F", 2)):      # the first syllable of a word
        rule(first, form(u, k), "", form(u, k, i))
    for line in RULES_.strip().split("\n"):
        head, ctx = line.split(" | "); u, v = head.split(); u = int(u, 16); a, b = (" " + ctx + " ").split(" _ "); a, b = a.strip(), b.strip()
        h = f"uni{u:04X}.mvs" if v.endswith("mvs") else form(u, v[0], int(v[1:]))
        if h != form(u, v[0]):
            a = _class(a) if a else ""
            if v == "M2" and u == 0x1822:                   # the long forms of oe and ue already hold an i
                a = a.replace("uni1825.medi1 ", "").replace("uni1826.medi1 ", "")
            rule(a, form(u, v[0]), _class(b) if b else "", h)
    # q and g: two teeth in words with a, o, u; a bow in words with e, oe, ue. i and the consonants between don't count.
    back, front = _class("A"), _class("E"); mid = "[" + " ".join(g for u in _hudum if u not in (0x1820, 0x1821, 0x1823, 0x1824, 0x1825, 0x1826, 0x1827) for g in _glyphs[u]) + "]"
    vowel = "[" + _class("A")[1:-1] + " " + _class("E")[1:-1] + "]"
    for u, before_vowel in ((0x182C, 3), (0x182D, 1)):
        g = form(u, "M"); rule("", g, back, form(u, "M", before_vowel))
        for k in range(5):
            rule(" ".join([back] + [mid] * k), g, "", form(u, "M", 3), [("", front)])
        for k in range(1, 5):
            rule("", g, " ".join([mid] * k + [back]), form(u, "M", 3), [(" ".join([front] + [mid] * j), "") for j in range(4)])
    for k in range(5):
        rule(" ".join([back] + [mid] * k), form(0x182D, "F"), "", form(0x182D, "F", 1))
    # after a letter that ends in a bow the next one starts from the end of that bow
    ends = {n.split()[0] for n in ("hook", "khook", "ba", "pa", "ka", "hookra", "tka", "tpa", "tpb", "mga", "cee", "agpa", "agpb", "agpha")}
    parts = lambda g: [w for w in _text_of.get(g, "").split() if "@" not in w or w.split("@")[0] in ("maflag", "laflag")]
    bowed = "[" + " ".join(g for g in LETTERS if parts(g) and [w for w in parts(g) if "@" not in w][-1] in ends and LETTERS[g][1] and _joins[g][1]) + "]"
    for u in (0x1820, 0x1821, 0x185D, 0x1822, 0x185E, 0x1873):
        for i in (0, 1):
            if form(u, "F", i) in LETTERS and (not i or form(u, "F", i) != form(u, "F")):
                rule("[" + " ".join(g for g in bowed[1:-1].split() if g[3:7] not in ("1829", "184A", "1862")) + "]", form(u, "F", i), "", f"uni{u:04X}.bow")
    wide = _class("182A 182B 1866"); rule(wide, form(0x185D, "M"), "", "uni185D.roundm"); rule(wide, "uni185D.bow", "", "uni185D.round"); rule(bowed, form(0x185D, "M"), "", form(0x185D, "M", 1))
    rule(bowed, form(0x182E, "M"), "", "uni182E.bow"); rule(bowed, form(0x182F, "M"), "", "uni182F.bow")
    L += [" lookup ROUND {"] + [f"  sub {a} {b} by {c};" for (a, b), c in _round.items()] + [" } ROUND;"]
    high = "[" + " ".join(g for g in LETTERS if parts(g) and _joins[g][0] and (parts(g)[0] in UP)) + "]"
    flagged = [g for g in LETTERS if _joins.get(g, (0, 0))[1] and any(w.split("@")[0] in ("maflag", "laflag", "lahigh") for w in _text_of[g].split())]; flags = "[" + " ".join(g for g in flagged if "laflag" in _text_of[g] and _joins[g][0]) + "]"
    spaced = sorted({*bowed[1:-1].split(), *flagged})
    L += ["} rclt;", "lookup SPACED {"] + [f" sub {g} by {g} conn;" for g in spaced] + ["} SPACED;", "feature rclt {", " lookup APART {", f"  sub {bowed}' lookup SPACED {high};", f"  sub [{' '.join(flagged)}]' lookup SPACED {flags};", " } APART;", "} rclt;"]
    return "\n".join(L) + "\nfeature dist {\n pos uni202F 260;\n} dist;\n"


UP = "hook khook hookdrop hookv hookra ba badrop pa padrop ta pta loopt ka kadrop kav tka tkadrop tnia tdza mga cee agpa agpadrop agpha agzha zra agah matail latail bo po qo ko bof pof qof kof bos pos qos kos".split()
_joins = {"conn": (1, 1), "uni180A": (1, 1)}; _joins.update({g: ((lambda e: (e["xl"] is not None, e["xr"] is not None))(LETTERS[g][1](__import__("build_script").params(400, 16))[1])) for g in _text_of})
FEATURES = _rules()

MARKS, COMPOSED, SIDES, KERNED, TUCK = {}, {}, {}, [], {}
BARE = {n: n for n in LETTERS}; WIDE = {"-"}; GROUPS = {}; KERN_TO = None
kern_group = lambda name: None
bare = lambda name, P: _bodies[name](P)
height = lambda P: P.cap
zone = lambda name, P: ((-100, 750), 1.25)
METRICS = (1120, -420)

ABOUT = """Mongolian is written down the page. This font is drawn lying on its side, so "up" and "below" here are right and left on the page. The letters hang on a line, the
spine, and join along it. Each letter has a shape for the start, the middle and the end of a word; the shape alone is described here."""
_first = {}; [_first.setdefault(_text_of[f"uni{u:04X}"], u) for u in CODES]
_l = [chr(u) for u in _first.values()]   # one letter for each shape: several alphabets share a shape
_h = "ᠠᠡᠢᠣᠤᠥᠦ"; _c = "ᠨᠪᠬᠭᠮᠯᠰᠱᠲᠳᠴᠵᠶᠷ"
_made = " ".join("".join(_c[(i * a + b) % 14] + (_h[i % 5] if a != 3 else _h[(i * 3 + b) % 7]) for a, b in ((1, 0), (3, 5), (5, 1))[:2 + i % 2]) + ["", "ᠨ", "ᠭ", "ᠯ"][i % 4] for i in range(120))
_text = """ᠮᠣᠩᠭᠣᠯ ᠪᠢᠴᠢᠭ ᠤᠯᠤᠰ ᠰᠠᠶᠢᠨ ᠴᠠᠭᠠᠨ ᠬᠦᠮᠦᠨ ᠡᠷᠲᠡ ᠤᠷᠢᠳᠠ ᠲᠩᠷᠢ ᠭᠡᠷᠡᠯ ᠬᠠᠭᠠᠨ ᠨᠣᠮ ᠪᠣᠯᠪᠠ ᠬᠥᠪᠡᠭᠦᠨ ᠪᠠᠭᠠᠲᠤᠷ ᠠᠬ᠎ᠠ ᠪᠠᠶᠢᠨ᠎ᠠ ᠮᠠᠨᠵᡠ ᡤᡳᠰᡠᠨ ᠠᠪᡴᠠ ᡥᡝᡵᡤᡝᠨ ᡤᡠᡵᡠᠨ ᠰᡞᠪᡝ ᡐᡆᡑᡆ ᡋᡅᡔᡅᡎ"""
_pairs = _text.replace("\n", " ") + " " + _made
QA = dict(
    code="Mong", ocr=None, letters=_l, words=_pairs, ref="ᠰ", marks=[], joined=False,
    joins=lambda a, b: bool(_joins.get(a, (0, 0))[1] and _joins.get(b, (0, 0))[0]), trusted=["npm/noto-sans-mongolian"], pointed=_pairs, room=(-460, 1700))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᠢᠵᠶᡕᡪᠸᡶᠯᠰᠱᢤᢥᠳᠷᡵᡌᡑᡖᡗᡚᡧᡲᡷᢂᢇᢈᢗᢨᢎᢑᢒᢔᢢᢘᢟᢠᢦᢧ᠒᠙", "where two strokes meet": "ᠬᠭᡣᡴᠮᡏᠯᠽᡀᡇᡗᡟᡤᡥᡬᢃᢏᢖᢚᢪ᠓𑙣"}      # looked at zoomed in (qa_zoom.py)
