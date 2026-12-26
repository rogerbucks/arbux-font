"""Arbux Canadian: original drawings for the Unified Canadian Aboriginal Syllabics, used for Inuktitut, Cree, Ojibwe, Naskapi, Blackfoot and Carrier.
A preview until native readers approve it.

Each sign is a consonant with its vowel. The shape gives the consonant; turning or mirroring it gives the vowel. A raised dot makes the vowel long, a dot beside the
sign adds w, and small raised signs are consonants that end a syllable. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/canadian.txt.
"""
from fontTools import unicodedata as ud      # knows the newest characters

from alphabet import alphabet, table

SCRIPT = dict(tag="cans", lang="iu")
GALLERY = ("Americas", "Inuktitut, Cree, Ojibwe, Blackfoot, Carrier and other languages of Canada", "ᖃᓂᐅᔮᖅᐸᐃᑦ")
READER_NAME = "Canadian syllabics"
LEANING = 125                                              # see varstroke.py
FORMS, NOTES = table("""
1400 / G M .058 .62 L .455 .62 M .058 .413-0.4 L .455 .413-0.4 / two short bars one above the other, a hyphen like =
1401 / G M .08 .947 L .873 .947 L .473 .087 Z / a triangle pointing down
1402 / G M .08 .053 L .873 .053 L .473 .913 Z O .473 1.26+1.3 .087+0.4 .087+0.4 / a triangle pointing up, with a small ring above
1403 / G M .08 .053 L .873 .053 L .473 .913 Z / a triangle pointing up
1404 / G M .08 .053 L .873 .053 L .473 .913 Z D .473 1.22+0.7 1.25 / a triangle pointing up, with a dot above
1405 / G M .053 .92 L .793 .5 L .053 .08 Z / a triangle pointing right
1406 / G M .053 .92 L .793 .5 L .053 .08 Z D .08 1.193+0.7 1.25 / a triangle pointing right, with a dot above
1407 / G M .053 .92 L .793 .5 L .053 .08 Z D .173 1.173+0.7 1.25 D .533 1.173+0.7 1.25 / a triangle pointing right, with two dots side by side above
1408 / G W .5 M .053 .92 L .793 .5 L .053 .08 Z M .253-0.2 .575 L .253-0.2 .425 / a triangle pointing right, with a short stem inside
1409 / G M .053 .92 L .793 .5 L .053 .08 Z D .28 .5 1.25 / a triangle pointing right, with a dot inside
140A / G M .82 .92 L .08 .5 L .82 .08 Z / a triangle pointing left
140B / G M .82 .92 L .08 .5 L .82 .08 Z D .793 1.2+0.7 1.25 / a triangle pointing left, with a dot above
140C / G M .08 .947 L .873 .947 L .473 .087 Z D 0-0.6 .5 1.25 / a triangle pointing down, with a dot before it
140D / G M .08 .947 L .873 .947 L .473 .087 Z D .947+0.6 .5 1.25 / a triangle pointing down, with a dot after it
140E / G M .08 .053 L .873 .053 L .473 .913 Z D 0-0.6 .5 1.25 / a triangle pointing up, with a dot before it
140F / G M .08 .053 L .873 .053 L .473 .913 Z D .953+0.6 .5 1.25 / a triangle pointing up, with a dot after it
1410 / G M .08 .053 L .873 .053 L .473 .913 Z D .473 1.22+0.7 1.25 D 0-0.6 .5 1.25 / a triangle pointing up, with a dot above and a dot before it
1411 / G M .08 .053 L .873 .053 L .473 .913 Z D .473 1.22+0.7 1.25 D .953+0.6 .5 1.25 / a triangle pointing up, with a dot above and a dot after it
1412 / G M .053 .92 L .793 .5 L .053 .08 Z D -.16-0.6 .5 1.25 / a triangle pointing right, with a dot before it
1413 / G M .053 .92 L .793 .5 L .053 .08 Z D 1.053+0.6 .5 1.25 / a triangle pointing right, with a dot after it
1414 / G M .053 .92 L .793 .5 L .053 .08 Z D .08 1.193+0.7 1.25 D -.16-0.6 .5 1.25 / a triangle pointing right, with a dot above and a dot before it
1415 / G M .053 .92 L .793 .5 L .053 .08 Z D .08 1.193+0.7 1.25 D 1.053+0.6 .5 1.25 / a triangle pointing right, with a dot above and a dot after it
1416 / G M .053 .92 L .793 .5 L .053 .08 Z D .227 1.12+0.5 1.25 D .613 .907+0.7 1.25 / a triangle pointing right, with two dots above, one higher than the other
1417 / G M .82 .92 L .08 .5 L .82 .08 Z D -.18-0.6 .5 1.25 / a triangle pointing left, with a dot before it
1418 / G M .82 .92 L .08 .5 L .82 .08 Z D 1.04+0.6 .5 1.25 / a triangle pointing left, with a dot after it
1419 / G M .82 .92 L .08 .5 L .82 .08 Z D .793 1.2+0.7 1.25 D -.18-0.6 .5 1.25 / a triangle pointing left, with a dot above and a dot before it
141A / G M .82 .92 L .08 .5 L .82 .08 Z D .793 1.2+0.7 1.25 D 1.04+0.6 .5 1.25 / a triangle pointing left, with a dot above and a dot after it
141B / G M .82 .92 L .08 .5 L .82 .08 Z D .247 .9+0.7 1.25 D .64 1.12+0.5 1.25 / a triangle pointing left, with two dots above, one higher than the other
141C / G M .053 .947 L .053 .693 C .053 .573 .1 .52 .193 .52 C .3 .52 .36 .573 .36 .693 L .36 .947 M .36 .693 C .36 .573 .42 .52 .52 .52 C .62 .52 .667 .573 .667 .693 L .667 .947 / a small round w, raised
141D / G O .153 .62 .113 .113 O .513 .867 .113 .113 / two small rings, the second higher
141E / G M .073 .527 L .3 .953 L .533 .527 Z / a small triangle pointing up, raised
141F / G M .3 .947 L .067 .533 / a short slant leaning right, raised
1420 / G M .067 .947 L .3 .533 / a short slant leaning left, raised
1421 / G M .053 .947 L .053 .76 C .053 .64 .107 .587 .227 .587 C .347 .587 .4 .64 .4 .76 L .4 .947 / a small cup, raised
1422 / G M .053 .6 L .053 .787 C .053 .907 .107 .96 .227 .96 C .347 .96 .4 .907 .4 .787 L .4 .6 / a small arch, raised
1423 / G M .053 .947 L .133 .947 C .287 .947 .347 .88 .347 .74 C .347 .6 .287 .527 .133 .527 L .053 .527 / a small bowl open on the left, raised
1424 / G O .24 .773 .19 .187 / a small ring, raised
1425 / G M .06 .533 L .287 .947 M .28+1.0 .533 L .507+1.0 .947 / two short slants side by side, raised
1426 / G M .053 .942 L .053 .538 M .267+0.4 .942 L .267+0.4 .538 / two short stems side by side, raised
1427 / G D .08 .507 1.3 / a dot at middle height
1428 / G M .058 .747 L .455 .747 / a short bar, raised
1429 / G M .058 .747 L .455 .747 M .257 .942 L .257 .538 / a small plus, raised
142A / G M .058 .947 L .429 .947 M .247 .942 L .247 .538 / a small T, raised
142B / G M .08 .947 L .873 .947 L .473 .087 Z M 1.073+1.2 .947 L 1.307+1.2 .533 / a triangle pointing down, then a short slant leaning left, raised
142C / G M .08 .053 L .873 .053 L .473 .913 Z M .773+1.2 .947 L 1.007+1.2 .533 / a triangle pointing up, then a short slant leaning left, raised
142D / G M .053 .92 L .793 .5 L .053 .08 Z M .807+1.2 .947 L 1.04+1.2 .533 / a triangle pointing right, then a short slant leaning left, raised
142E / G M .82 .92 L .08 .5 L .82 .08 Z M 1.04+1.2 .947 L 1.273+1.2 .533 / a triangle pointing left, then a short slant leaning left, raised
142F / G M .073 .947 L .473 .087 L .88 .947 / an open wedge pointing down, like V
1430 / G M .073 .053 L .473 .913 L .88 .053 O .473 1.26+1.3 .087+0.4 .087+0.4 / an open wedge pointing up, like V upside down, with a small ring above
1431 / G M .073 .053 L .473 .913 L .88 .053 / an open wedge pointing up, like V upside down
1432 / G M .073 .053 L .473 .913 L .88 .053 D .473 1.22+0.7 1.25 / an open wedge pointing up, like V upside down, with a dot above
1433 / G M .047 .927 L .8 .5 L .047 .073 / an open wedge pointing right
1434 / G M .047 .927 L .8 .5 L .047 .073 D .08 1.187+0.7 1.25 / an open wedge pointing right, with a dot above
1435 / G M .047 .927 L .8 .5 L .047 .073 D .213 1.153+0.7 1.25 D .573 1.153+0.7 1.25 / an open wedge pointing right, with two dots side by side above
1436 / G W .6 M .047 .927 L .8 .5 L .047 .073 M .2-0.7 .595 L .2-0.7 .405 / an open wedge pointing right, with a short stem inside
1437 / G M .047 .927 L .8 .5 L .047 .073 D .213 .5 1.25 / an open wedge pointing right, with a dot inside
1438 / G M .827 .927 L .073 .5 L .827 .073 / an open wedge pointing left
1439 / G M .827 .927 L .073 .5 L .827 .073 D .793 1.187+0.7 1.25 / an open wedge pointing left, with a dot above
143A / G M .073 .947 L .473 .087 L .88 .947 D 0-0.6 .5 1.25 / an open wedge pointing down, like V, with a dot before it
143B / G M .073 .947 L .473 .087 L .88 .947 D .953+0.6 .5 1.25 / an open wedge pointing down, like V, with a dot after it
143C / G M .073 .053 L .473 .913 L .88 .053 D -.007-0.6 .5 1.25 / an open wedge pointing up, like V upside down, with a dot before it
143D / G M .073 .053 L .473 .913 L .88 .053 D .953+0.6 .5 1.25 / an open wedge pointing up, like V upside down, with a dot after it
143E / G M .073 .053 L .473 .913 L .88 .053 D .473 1.22+0.7 1.25 D -.007-0.6 .5 1.25 / an open wedge pointing up, like V upside down, with a dot above and a dot before it
143F / G M .073 .053 L .473 .913 L .88 .053 D .473 1.22+0.7 1.25 D .953+0.6 .5 1.25 / an open wedge pointing up, like V upside down, with a dot above and a dot after it
1440 / G M .047 .927 L .8 .5 L .047 .073 D -.073-0.6 .5 1.25 / an open wedge pointing right, with a dot before it
1441 / G M .047 .927 L .8 .5 L .047 .073 D 1.06+0.6 .5 1.25 / an open wedge pointing right, with a dot after it
1442 / G M .047 .927 L .8 .5 L .047 .073 D .08 1.187+0.7 1.25 D -.073-0.6 .5 1.25 / an open wedge pointing right, with a dot above and a dot before it
1443 / G M .047 .927 L .8 .5 L .047 .073 D .08 1.187+0.7 1.25 D 1.06+0.6 .5 1.25 / an open wedge pointing right, with a dot above and a dot after it
1444 / G M .827 .927 L .073 .5 L .827 .073 D -.187-0.6 .5 1.25 / an open wedge pointing left, with a dot before it
1445 / G M .827 .927 L .073 .5 L .827 .073 D .947+0.6 .5 1.25 / an open wedge pointing left, with a dot after it
1446 / G M .827 .927 L .073 .5 L .827 .073 D .793 1.187+0.7 1.25 D -.187-0.6 .5 1.25 / an open wedge pointing left, with a dot above and a dot before it
1447 / G M .827 .927 L .073 .5 L .827 .073 D .793 1.187+0.7 1.25 D .947+0.6 .5 1.25 / an open wedge pointing left, with a dot above and a dot after it
1448 / G M .827 .927 L .073 .5 L .827 .073 D .247 .9+0.7 1.25 D .64 1.12+0.5 1.25 / an open wedge pointing left, with two dots above, one higher than the other
1449 / G M .38 .94 L .073 .74 L .38 .533 / a small wedge pointing left, raised
144A / G M .053 .942 L .053 .538 / a short stem, raised, like a straight apostrophe
144B / G M .053 .702 L .053 .298 M .053 .48 C .093 .547 .147 .567 .2 .567 C .293 .567 .333 .52 .333 .427 L .333 .293 / a small h at middle height
144C / G M .053 .947 L .053 .467 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .467 L .82 .947 / a tall cup open at the top, like U
144D / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 O .44 1.233+1.3 .087+0.4 .087+0.4 / a tall arch open at the foot, with a small ring above
144E / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 / a tall arch open at the foot
144F / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 D .44 1.193+0.7 1.25 / a tall arch open at the foot, with a dot above
1450 / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 / a bowl open on the left, like C mirrored
1451 / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 D .24 1.187+0.7 1.25 / a bowl open on the left, like C mirrored, with a dot above
1452 / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 D .12 1.187+0.7 1.25 D .48 1.187+0.7 1.25 / a bowl open on the left, like C mirrored, with two dots side by side above
1453 / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 M .287 .609 L .287 .391 / a bowl open on the left, like C mirrored, with a short stem inside
1454 / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 D .287 .5 1.25 / a bowl open on the left, like C mirrored, with a dot inside
1455 / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 / a bowl open on the right, like C
1456 / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 D .547 1.187+0.7 1.25 / a bowl open on the right, like C, with a dot above
1457 / G M .053 .947 L .053 .467 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .467 L .82 .947 D -.16-0.6 .5 1.25 / a tall cup open at the top, like U, with a dot before it
1458 / G M .053 .947 L .053 .467 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .467 L .82 .947 D 1.04+0.6 .5 1.25 / a tall cup open at the top, like U, with a dot after it
1459 / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 D -.16-0.6 .5 1.25 / a tall arch open at the foot, with a dot before it
145A / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 D 1.04+0.6 .5 1.25 / a tall arch open at the foot, with a dot after it
145B / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 D .44 1.193+0.7 1.25 D -.16-0.6 .5 1.25 / a tall arch open at the foot, with a dot above and a dot before it
145C / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 D .44 1.193+0.7 1.25 D 1.04+0.6 .5 1.25 / a tall arch open at the foot, with a dot above and a dot after it
145D / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 D -.047-0.6 .5 1.25 / a bowl open on the left, like C mirrored, with a dot before it
145E / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 D .947+0.6 .5 1.25 / a bowl open on the left, like C mirrored, with a dot after it
145F / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 D .24 1.187+0.7 1.25 D -.047-0.6 .5 1.25 / a bowl open on the left, like C mirrored, with a dot above and a dot before it
1460 / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 D .24 1.187+0.7 1.25 D .947+0.6 .5 1.25 / a bowl open on the left, like C mirrored, with a dot above and a dot after it
1461 / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 D -.16-0.6 .5 1.25 / a bowl open on the right, like C, with a dot before it
1462 / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 D .84+0.6 .5 1.25 / a bowl open on the right, like C, with a dot after it
1463 / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 D .547 1.187+0.7 1.25 D -.16-0.6 .5 1.25 / a bowl open on the right, like C, with a dot above and a dot before it
1464 / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 D .547 1.187+0.7 1.25 D .84+0.6 .5 1.25 / a bowl open on the right, like C, with a dot above and a dot after it
1465 / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 D -.16-0.6 .733+0.4 1.25 D -.16-0.6 .28-0.4 1.25 / a bowl open on the right, like C, with two dots before it, one above the other
1466 / G M .273 .947 C .12 .947 .053 .88 .053 .74 C .053 .6 .12 .527 .273 .527 / a small c, raised
1467 / G M .053 .947 L .053 .467 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .467 L .82 .947 M 1.033 .942 L 1.033 .538 / a tall cup open at the top, like U, then a short raised stem
1468 / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 M 1.033 .942 L 1.033 .538 / a tall arch open at the foot, then a short raised stem
1469 / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 M .947 .942 L .947 .538 / a bowl open on the left, like C mirrored, then a short raised stem
146A / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 M .947 .942 L .947 .538 / a bowl open on the right, like C, then a short raised stem
146B / G O .32 .66 .27 .307 M .593 .66 L .593 .053 / a ring at the top left of a stem, like q raised
146C / G O .327 .66 .27 .307 M .053 .66 L .053 .053 O .327 1.247+1.3 .087+0.4 .087+0.4 / a ring at the top right of a stem, like P, with a small ring above
146D / G O .327 .66 .27 .307 M .053 .66 L .053 .053 / a ring at the top right of a stem, like P
146E / G O .327 .66 .27 .307 M .053 .66 L .053 .053 D .327 1.207+0.7 1.25 / a ring at the top right of a stem, like P, with a dot above
146F / G O .32 .34 .27 .307 M .593 .34 L .593 .947 / a ring at the foot left of a stem, like d
1470 / G O .32 .34 .27 .307 M .593 .34 L .593 .947 D .593 1.187+0.7 1.25 / a ring at the foot left of a stem, like d, with a dot above
1471 / G O .32 .34 .27 .307 M .593 .34 L .593 .947 D .387 1.187+0.7 1.25 D .747 1.187+0.7 1.25 / a ring at the foot left of a stem, like d, with two dots side by side above
1472 / G O .327 .34 .27 .307 M .053 .34 L .053 .947 / a ring at the foot right of a stem, like b
1473 / G O .327 .34 .27 .307 M .053 .34 L .053 .947 D .053 1.187+0.7 1.25 / a ring at the foot right of a stem, like b, with a dot above
1474 / G O .32 .66 .27 .307 M .593 .66 L .593 .053 D -.167-0.6 .5 1.25 / a ring at the top left of a stem, like q raised, with a dot before it
1475 / G O .32 .66 .27 .307 M .593 .66 L .593 .053 D .813+0.6 .5 1.25 / a ring at the top left of a stem, like q raised, with a dot after it
1476 / G O .327 .66 .27 .307 M .053 .66 L .053 .053 D -.16-0.6 .5 1.25 / a ring at the top right of a stem, like P, with a dot before it
1477 / G O .327 .66 .27 .307 M .053 .66 L .053 .053 D .813+0.6 .5 1.25 / a ring at the top right of a stem, like P, with a dot after it
1478 / G O .327 .66 .27 .307 M .053 .66 L .053 .053 D .327 1.207+0.7 1.25 D -.16-0.6 .5 1.25 / a ring at the top right of a stem, like P, with a dot above and a dot before it
1479 / G O .327 .66 .27 .307 M .053 .66 L .053 .053 D .327 1.207+0.7 1.25 D .813+0.6 .5 1.25 / a ring at the top right of a stem, like P, with a dot above and a dot after it
147A / G O .32 .34 .27 .307 M .593 .34 L .593 .947 D -.167-0.6 .5 1.25 / a ring at the foot left of a stem, like d, with a dot before it
147B / G O .32 .34 .27 .307 M .593 .34 L .593 .947 D .813+0.6 .5 1.25 / a ring at the foot left of a stem, like d, with a dot after it
147C / G O .32 .34 .27 .307 M .593 .34 L .593 .947 D .593 1.187+0.7 1.25 D -.167-0.6 .5 1.25 / a ring at the foot left of a stem, like d, with a dot above and a dot before it
147D / G O .32 .34 .27 .307 M .593 .34 L .593 .947 D .593 1.187+0.7 1.25 D .813+0.6 .5 1.25 / a ring at the foot left of a stem, like d, with a dot above and a dot after it
147E / G O .327 .34 .27 .307 M .053 .34 L .053 .947 D -.16-0.6 .5 1.25 / a ring at the foot right of a stem, like b, with a dot before it
147F / G O .327 .34 .27 .307 M .053 .34 L .053 .947 D .813+0.6 .5 1.25 / a ring at the foot right of a stem, like b, with a dot after it
1480 / G O .327 .34 .27 .307 M .053 .34 L .053 .947 D .053 1.187+0.7 1.25 D -.16-0.6 .5 1.25 / a ring at the foot right of a stem, like b, with a dot above and a dot before it
1481 / G O .327 .34 .27 .307 M .053 .34 L .053 .947 D .053 1.187+0.7 1.25 D .813+0.6 .5 1.25 / a ring at the foot right of a stem, like b, with a dot above and a dot after it
1482 / G O .327 .34 .27 .307 M .053 .34 L .053 .947 D -.16-0.6 .733+0.4 1.25 D -.16-0.6 .28-0.4 1.25 / a ring at the foot right of a stem, like b, with two dots before it, one above the other
1483 / G M .053 .942 L .053 .711 O .207 .667 .153 .147 / a small ring at the right of a stem, like b, raised
1484 / G M .353 .942 L .353 .711 O .2 .667 .153 .147 / a small ring at the left of a stem, like d, raised
1485 / G O .32 .66 .27 .307 M .593 .66 L .593 .053 M .807 .942 L .807 .538 / a ring at the top left of a stem, like q raised, then a short raised stem
1486 / G O .327 .66 .27 .307 M .053 .66 L .053 .053 M .807 .942 L .807 .538 / a ring at the top right of a stem, like P, then a short raised stem
1487 / G O .32 .34 .27 .307 M .593 .34 L .593 .947 M .807 .942 L .807 .538 / a ring at the foot left of a stem, like d, then a short raised stem
1488 / G O .327 .34 .27 .307 M .053 .34 L .053 .947 M .807 .942 L .807 .538 / a ring at the foot right of a stem, like b, then a short raised stem
1489 / G M .053 .627 L .053 .68 C .053 .867 .16 .967 .347 .967 C .547 .967 .653 .853 .653 .6 L .653 .053 / a tall hook: a stem on the right with an arch to the left at the top
148A / G M .653 .627 L .653 .68 C .653 .867 .547 .967 .36 .967 C .16 .967 .053 .853 .053 .6 L .053 .053 O .36 1.247+1.3 .087+0.4 .087+0.4 / a stem on the left with an arch to the right at the top, with a small ring above
148B / G M .653 .627 L .653 .68 C .653 .867 .547 .967 .36 .967 C .16 .967 .053 .853 .053 .6 L .053 .053 / a stem on the left with an arch to the right at the top
148C / G M .653 .627 L .653 .68 C .653 .867 .547 .967 .36 .967 C .16 .967 .053 .853 .053 .6 L .053 .053 D .36 1.207+0.7 1.25 / a stem on the left with an arch to the right at the top, with a dot above
148D / G M .053 .373 L .053 .32 C .053 .133 .16 .033 .347 .033 C .547 .033 .653 .147 .653 .4 L .653 .947 / a stem on the right with a hook to the left at the foot, like J
148E / G M .053 .373 L .053 .32 C .053 .133 .16 .033 .347 .033 C .547 .033 .653 .147 .653 .4 L .653 .947 D .653 1.187+0.7 1.25 / a stem on the right with a hook to the left at the foot, like J, with a dot above
148F / G M .053 .373 L .053 .32 C .053 .133 .16 .033 .347 .033 C .547 .033 .653 .147 .653 .4 L .653 .947 D .473 1.187+0.7 1.25 D .833 1.187+0.7 1.25 / a stem on the right with a hook to the left at the foot, like J, with two dots side by side above
1490 / G M .653 .373 L .653 .32 C .653 .133 .547 .033 .36 .033 C .16 .033 .053 .147 .053 .4 L .053 .947 / a stem on the left with a hook to the right at the foot
1491 / G M .653 .373 L .653 .32 C .653 .133 .547 .033 .36 .033 C .16 .033 .053 .147 .053 .4 L .053 .947 D .053 1.187+0.7 1.25 / a stem on the left with a hook to the right at the foot, with a dot above
1492 / G M .053 .627 L .053 .68 C .053 .867 .16 .967 .347 .967 C .547 .967 .653 .853 .653 .6 L .653 .053 D -.16-0.6 .5 1.25 / a tall hook: a stem on the right with an arch to the left at the top, with a dot before it
1493 / G M .053 .627 L .053 .68 C .053 .867 .16 .967 .347 .967 C .547 .967 .653 .853 .653 .6 L .653 .053 D .873+0.6 .5 1.25 / a tall hook: a stem on the right with an arch to the left at the top, with a dot after it
1494 / G M .653 .627 L .653 .68 C .653 .867 .547 .967 .36 .967 C .16 .967 .053 .853 .053 .6 L .053 .053 D -.16-0.6 .5 1.25 / a stem on the left with an arch to the right at the top, with a dot before it
1495 / G M .653 .627 L .653 .68 C .653 .867 .547 .967 .36 .967 C .16 .967 .053 .853 .053 .6 L .053 .053 D .873+0.6 .5 1.25 / a stem on the left with an arch to the right at the top, with a dot after it
1496 / G M .653 .627 L .653 .68 C .653 .867 .547 .967 .36 .967 C .16 .967 .053 .853 .053 .6 L .053 .053 D .36 1.207+0.7 1.25 D -.16-0.6 .5 1.25 / a stem on the left with an arch to the right at the top, with a dot above and a dot before it
1497 / G M .653 .627 L .653 .68 C .653 .867 .547 .967 .36 .967 C .16 .967 .053 .853 .053 .6 L .053 .053 D .36 1.207+0.7 1.25 D .873+0.6 .5 1.25 / a stem on the left with an arch to the right at the top, with a dot above and a dot after it
1498 / G M .053 .373 L .053 .32 C .053 .133 .16 .033 .347 .033 C .547 .033 .653 .147 .653 .4 L .653 .947 D -.16-0.6 .5 1.25 / a stem on the right with a hook to the left at the foot, like J, with a dot before it
1499 / G M .053 .373 L .053 .32 C .053 .133 .16 .033 .347 .033 C .547 .033 .653 .147 .653 .4 L .653 .947 D .873+0.6 .5 1.25 / a stem on the right with a hook to the left at the foot, like J, with a dot after it
149A / G M .053 .373 L .053 .32 C .053 .133 .16 .033 .347 .033 C .547 .033 .653 .147 .653 .4 L .653 .947 D .653 1.187+0.7 1.25 D -.16-0.6 .5 1.25 / a stem on the right with a hook to the left at the foot, like J, with a dot above and a dot before it
149B / G M .053 .373 L .053 .32 C .053 .133 .16 .033 .347 .033 C .547 .033 .653 .147 .653 .4 L .653 .947 D .653 1.187+0.7 1.25 D .873+0.6 .5 1.25 / a stem on the right with a hook to the left at the foot, like J, with a dot above and a dot after it
149C / G M .653 .373 L .653 .32 C .653 .133 .547 .033 .36 .033 C .16 .033 .053 .147 .053 .4 L .053 .947 D -.16-0.6 .5 1.25 / a stem on the left with a hook to the right at the foot, with a dot before it
149D / G M .653 .373 L .653 .32 C .653 .133 .547 .033 .36 .033 C .16 .033 .053 .147 .053 .4 L .053 .947 D .873+0.6 .5 1.25 / a stem on the left with a hook to the right at the foot, with a dot after it
149E / G M .653 .373 L .653 .32 C .653 .133 .547 .033 .36 .033 C .16 .033 .053 .147 .053 .4 L .053 .947 D .053 1.187+0.7 1.25 D -.16-0.6 .5 1.25 / a stem on the left with a hook to the right at the foot, with a dot above and a dot before it
149F / G M .653 .373 L .653 .32 C .653 .133 .547 .033 .36 .033 C .16 .033 .053 .147 .053 .4 L .053 .947 D .053 1.187+0.7 1.25 D .873+0.6 .5 1.25 / a stem on the left with a hook to the right at the foot, with a dot above and a dot after it
14A0 / G M .653 .373 L .653 .32 C .653 .133 .547 .033 .36 .033 C .16 .033 .053 .147 .053 .4 L .053 .947 D -.16-0.6 .733+0.4 1.25 D -.16-0.6 .28-0.4 1.25 / a stem on the left with a hook to the right at the foot, with two dots before it, one above the other
14A1 / G M .053 .947 L .053 .693 C .053 .573 .107 .52 .207 .52 C .3 .52 .353 .573 .353 .673 / a small hook like J mirrored, raised
14A2 / G M .353 .947 L .353 .693 C .353 .573 .3 .52 .2 .52 C .107 .52 .053 .573 .053 .673 / a small J, raised
14A3 / G M .053 .947 L .613 .947 L .613 .053 / a square corner at the top right
14A4 / G M .607 .947 L .047 .947 L .047 .053 O .333 1.227+1.3 .087+0.4 .087+0.4 / a square corner at the top left, with a small ring above
14A5 / G M .607 .947 L .047 .947 L .047 .053 / a square corner at the top left
14A6 / G M .607 .947 L .047 .947 L .047 .053 D .333 1.187+0.7 1.25 / a square corner at the top left, with a dot above
14A7 / G M .053 .053 L .613 .053 L .613 .947 / a square corner at the foot right, like L mirrored
14A8 / G M .053 .053 L .613 .053 L .613 .947 D .613 1.187+0.7 1.25 / a square corner at the foot right, like L mirrored, with a dot above
14A9 / G M .053 .053 L .613 .053 L .613 .947 D .433 1.187+0.7 1.25 D .793 1.187+0.7 1.25 / a square corner at the foot right, like L mirrored, with two dots side by side above
14AA / G M .607 .053 L .047 .053 L .047 .947 / a square corner at the foot left, like L
14AB / G M .607 .053 L .047 .053 L .047 .947 D .053 1.187+0.7 1.25 / a square corner at the foot left, like L, with a dot above
14AC / G M .053 .947 L .613 .947 L .613 .053 D -.047-0.6 .5 1.25 / a square corner at the top right, with a dot before it
14AD / G M .053 .947 L .613 .947 L .613 .053 D .833+0.6 .5 1.25 / a square corner at the top right, with a dot after it
14AE / G M .607 .947 L .047 .947 L .047 .053 D -.167-0.6 .5 1.25 / a square corner at the top left, with a dot before it
14AF / G M .607 .947 L .047 .947 L .047 .053 D .713+0.6 .5 1.25 / a square corner at the top left, with a dot after it
14B0 / G M .607 .947 L .047 .947 L .047 .053 D .333 1.187+0.7 1.25 D -.167-0.6 .5 1.25 / a square corner at the top left, with a dot above and a dot before it
14B1 / G M .607 .947 L .047 .947 L .047 .053 D .333 1.187+0.7 1.25 D .713+0.6 .5 1.25 / a square corner at the top left, with a dot above and a dot after it
14B2 / G M .053 .053 L .613 .053 L .613 .947 D -.047-0.6 .5 1.25 / a square corner at the foot right, like L mirrored, with a dot before it
14B3 / G M .053 .053 L .613 .053 L .613 .947 D .833+0.6 .5 1.25 / a square corner at the foot right, like L mirrored, with a dot after it
14B4 / G M .053 .053 L .613 .053 L .613 .947 D .613 1.187+0.7 1.25 D -.047-0.6 .5 1.25 / a square corner at the foot right, like L mirrored, with a dot above and a dot before it
14B5 / G M .053 .053 L .613 .053 L .613 .947 D .613 1.187+0.7 1.25 D .833+0.6 .5 1.25 / a square corner at the foot right, like L mirrored, with a dot above and a dot after it
14B6 / G M .607 .053 L .047 .053 L .047 .947 D -.167-0.6 .5 1.25 / a square corner at the foot left, like L, with a dot before it
14B7 / G M .607 .053 L .047 .053 L .047 .947 D .713+0.6 .5 1.25 / a square corner at the foot left, like L, with a dot after it
14B8 / G M .607 .053 L .047 .053 L .047 .947 D .053 1.187+0.7 1.25 D -.167-0.6 .5 1.25 / a square corner at the foot left, like L, with a dot above and a dot before it
14B9 / G M .607 .053 L .047 .053 L .047 .947 D .053 1.187+0.7 1.25 D .713+0.6 .5 1.25 / a square corner at the foot left, like L, with a dot above and a dot after it
14BA / G M .607 .053 L .047 .053 L .047 .947 D -.167-0.6 .733+0.4 1.25 D -.167-0.6 .28-0.4 1.25 / a square corner at the foot left, like L, with two dots before it, one above the other
14BB / G M .053 .947 L .053 .527 L .333 .527 / a small L, raised
14BC / G M .347 .947 L .28 .947 C .12 .947 .053 .88 .053 .733 C .053 .6 .12 .527 .28 .527 L .347 .527 / a small c with straight ends, raised
14BD / G M .333 .947 L .333 .527 L .053 .527 / a small L mirrored, raised
14BE / G M .053 .873 C .053 .927 .12 .953 .207 .953 C .3 .953 .353 .907 .353 .84 C .353 .773 .3 .727 .24 .673 L .067 .527 L .353 .527 / a small 2, raised
14BF / G M .053 .793 C .053 .907 .147 .967 .32 .967 C .5 .967 .6 .88 .6 .72 C .6 .587 .52 .493 .387 .373 L .08 .053 L .6 .053 / a figure 2
14C0 / G M .053 .653 L .76 .653 O .76 .347 .303 .303 / a ring hanging from a long bar that runs left
14C1 / G M 1.06 .653 L .353 .653 O .353 .347 .303 .303 O .413 .933+1.3 .087+0.4 .087+0.4 / a ring hanging from a long bar that runs right, with a small ring above
14C2 / G M 1.06 .653 L .353 .653 O .353 .347 .303 .303 / a ring hanging from a long bar that runs right
14C3 / G M 1.06 .653 L .353 .653 O .353 .347 .303 .303 D .413 .893+0.7 1.25 / a ring hanging from a long bar that runs right, with a dot above
14C4 / G M .053 .053 L .76 .053 O .76 .36 .303 .307 / a ring standing on a long bar that runs left
14C5 / G M .053 .053 L .76 .053 O .76 .36 .303 .307 D .76 .907+0.7 1.25 / a ring standing on a long bar that runs left, with a dot above
14C6 / G M .053 .053 L .76 .053 O .76 .36 .303 .307 D .58 .907+0.7 1.25 D .94 .907+0.7 1.25 / a ring standing on a long bar that runs left, with two dots side by side above
14C7 / G M 1.06 .053 L .353 .053 O .353 .36 .303 .307 / a ring standing on a long bar that runs right
14C8 / G M 1.06 .053 L .353 .053 O .353 .36 .303 .307 D .353 .907+0.7 1.25 / a ring standing on a long bar that runs right, with a dot above
14C9 / G M .053 .653 L .76 .653 O .76 .347 .303 .303 D -.16-0.6 .5 1.25 / a ring hanging from a long bar that runs left, with a dot before it
14CA / G M .053 .653 L .76 .653 O .76 .347 .303 .303 D 1.28+0.6 .5 1.25 / a ring hanging from a long bar that runs left, with a dot after it
14CB / G M 1.06 .053 L .353 .053 O .353 .36 .303 .307 D -.167-0.6 .5 1.25 / a ring standing on a long bar that runs right, with a dot before it
14CC / G M 1.06 .053 L .353 .053 O .353 .36 .303 .307 D .873+0.6 .5 1.25 / a ring standing on a long bar that runs right, with a dot after it
14CD / G M 1.06 .053 L .353 .053 O .353 .36 .303 .307 D .353 .907+0.7 1.25 D -.167-0.6 .5 1.25 / a ring standing on a long bar that runs right, with a dot above and a dot before it
14CE / G M 1.06 .053 L .353 .053 O .353 .36 .303 .307 D .353 .907+0.7 1.25 D .873+0.6 .5 1.25 / a ring standing on a long bar that runs right, with a dot above and a dot after it
14CF / G M 1.06 .053 L .353 .053 O .353 .36 .303 .307 D .173 .907+0.7 1.25 D .533 .907+0.7 1.25 / a ring standing on a long bar that runs right, with two dots side by side above
14D0 / G O .22 .78 .17 .183 M .22 .597 L .667 .597 / a small ring on a bar that runs right, raised
14D1 / G M .053 .707 L .053 .467 C .053 .333 .113 .287 .24 .287 C .373 .287 .433 .333 .433 .467 L .433 .707 / a small cup at middle height
14D2 / G O .5 .78 .17 .183 M .5 .597 L .053 .597 / a small ring on a bar that runs left, raised
14D3 / G M .053 .653 L .747 .653 C .953 .653 1.033 .547 1.033 .353 C 1.033 .153 .953 .053 .747 .053 L .653 .053 / a bowl open on the left, its top arm long
14D4 / G M 1.033 .653 L .34 .653 C .133 .653 .053 .547 .053 .353 C .053 .153 .133 .053 .34 .053 L .433 .053 O .48 .933+1.3 .087+0.4 .087+0.4 / a bowl open on the right, its top arm long, with a small ring above
14D5 / G M 1.033 .653 L .34 .653 C .133 .653 .053 .547 .053 .353 C .053 .153 .133 .053 .34 .053 L .433 .053 / a bowl open on the right, its top arm long
14D6 / G M 1.033 .653 L .34 .653 C .133 .653 .053 .547 .053 .353 C .053 .153 .133 .053 .34 .053 L .433 .053 D .48 .893+0.7 1.25 / a bowl open on the right, its top arm long, with a dot above
14D7 / G M .053 .053 L .747 .053 C .953 .053 1.033 .16 1.033 .353 C 1.033 .553 .953 .653 .747 .653 L .653 .653 / a bowl open on the left, its lower arm long
14D8 / G M .053 .053 L .747 .053 C .953 .053 1.033 .16 1.033 .353 C 1.033 .553 .953 .653 .747 .653 L .653 .653 D .747 .893+0.7 1.25 / a bowl open on the left, its lower arm long, with a dot above
14D9 / G M .053 .053 L .747 .053 C .953 .053 1.033 .16 1.033 .353 C 1.033 .553 .953 .653 .747 .653 L .653 .653 D .573 .893+0.7 1.25 D .933 .893+0.7 1.25 / a bowl open on the left, its lower arm long, with two dots side by side above
14DA / G M 1.033 .053 L .34 .053 C .133 .053 .053 .16 .053 .353 C .053 .553 .133 .653 .34 .653 L .433 .653 / a bowl open on the right, its lower arm long
14DB / G M 1.033 .053 L .34 .053 C .133 .053 .053 .16 .053 .353 C .053 .553 .133 .653 .34 .653 L .433 .653 D .34 .893+0.7 1.25 / a bowl open on the right, its lower arm long, with a dot above
14DC / G M .053 .653 L .747 .653 C .953 .653 1.033 .547 1.033 .353 C 1.033 .153 .953 .053 .747 .053 L .653 .053 D -.16-0.6 .5 1.25 / a bowl open on the left, its top arm long, with a dot before it
14DD / G M .053 .653 L .747 .653 C .953 .653 1.033 .547 1.033 .353 C 1.033 .153 .953 .053 .747 .053 L .653 .053 D 1.247+0.6 .5 1.25 / a bowl open on the left, its top arm long, with a dot after it
14DE / G M 1.033 .653 L .34 .653 C .133 .653 .053 .547 .053 .353 C .053 .153 .133 .053 .34 .053 L .433 .053 D -.16-0.6 .5 1.25 / a bowl open on the right, its top arm long, with a dot before it
14DF / G M 1.033 .653 L .34 .653 C .133 .653 .053 .547 .053 .353 C .053 .153 .133 .053 .34 .053 L .433 .053 D 1.253+0.6 .5 1.25 / a bowl open on the right, its top arm long, with a dot after it
14E0 / G M 1.033 .653 L .34 .653 C .133 .653 .053 .547 .053 .353 C .053 .153 .133 .053 .34 .053 L .433 .053 D .48 .893+0.7 1.25 D -.16-0.6 .5 1.25 / a bowl open on the right, its top arm long, with a dot above and a dot before it
14E1 / G M 1.033 .653 L .34 .653 C .133 .653 .053 .547 .053 .353 C .053 .153 .133 .053 .34 .053 L .433 .053 D .48 .893+0.7 1.25 D 1.253+0.6 .5 1.25 / a bowl open on the right, its top arm long, with a dot above and a dot after it
14E2 / G M .053 .053 L .747 .053 C .953 .053 1.033 .16 1.033 .353 C 1.033 .553 .953 .653 .747 .653 L .653 .653 D .087-0.6 .5 1.25 / a bowl open on the left, its lower arm long, with a dot before it
14E3 / G M .053 .053 L .747 .053 C .953 .053 1.033 .16 1.033 .353 C 1.033 .553 .953 .653 .747 .653 L .653 .653 D 1.247+0.6 .5 1.25 / a bowl open on the left, its lower arm long, with a dot after it
14E4 / G M .053 .053 L .747 .053 C .953 .053 1.033 .16 1.033 .353 C 1.033 .553 .953 .653 .747 .653 L .653 .653 D .747 .893+0.7 1.25 D .087-0.6 .5 1.25 / a bowl open on the left, its lower arm long, with a dot above and a dot before it
14E5 / G M .053 .053 L .747 .053 C .953 .053 1.033 .16 1.033 .353 C 1.033 .553 .953 .653 .747 .653 L .653 .653 D .747 .893+0.7 1.25 D 1.247+0.6 .5 1.25 / a bowl open on the left, its lower arm long, with a dot above and a dot after it
14E6 / G M 1.033 .053 L .34 .053 C .133 .053 .053 .16 .053 .353 C .053 .553 .133 .653 .34 .653 L .433 .653 D -.16-0.6 .5 1.25 / a bowl open on the right, its lower arm long, with a dot before it
14E7 / G M 1.033 .053 L .34 .053 C .133 .053 .053 .16 .053 .353 C .053 .553 .133 .653 .34 .653 L .433 .653 D 1.007+0.6 .5 1.25 / a bowl open on the right, its lower arm long, with a dot after it
14E8 / G M 1.033 .053 L .34 .053 C .133 .053 .053 .16 .053 .353 C .053 .553 .133 .653 .34 .653 L .433 .653 D .34 .893+0.7 1.25 D -.16-0.6 .5 1.25 / a bowl open on the right, its lower arm long, with a dot above and a dot before it
14E9 / G M 1.033 .053 L .34 .053 C .133 .053 .053 .16 .053 .353 C .053 .553 .133 .653 .34 .653 L .433 .653 D .34 .893+0.7 1.25 D 1.007+0.6 .5 1.25 / a bowl open on the right, its lower arm long, with a dot above and a dot after it
14EA / G M .213 .953 C .093 .94 .053 .867 .053 .767 C .053 .64 .113 .593 .233 .593 L .573 .593 / a small bowl open on the right with a long lower arm, raised
14EB / G M .34 .953 L .073 .853 L .32 .727 L .073 .6 L .34 .487 / a small zigzag like 3 turned, points on the left, raised
14EC / G M .647 .947 L .087 .733 L .62 .5 L .087 .267 L .647 .053 / a tall zigzag, points on the left
14ED / G M .053 .947 C .053 .633 .2 .413 .493 .413 L .573 .413 L .573 .053 / a curve from the top left down into a short stem at the foot right
14EE / G M .573 .947 C .573 .633 .427 .413 .133 .413 L .053 .413 L .053 .053 O .573 1.227+1.3 .087+0.4 .087+0.4 / a curve from the top right down into a short stem at the foot left, with a small ring above
14EF / G M .573 .947 C .573 .633 .427 .413 .133 .413 L .053 .413 L .053 .053 / a curve from the top right down into a short stem at the foot left
14F0 / G M .573 .947 C .573 .633 .427 .413 .133 .413 L .053 .413 L .053 .053 D .573 1.187+0.7 1.25 / a curve from the top right down into a short stem at the foot left, with a dot above
14F1 / G M .053 .053 C .053 .367 .2 .587 .493 .587 L .573 .587 L .573 .947 / a short stem at the top right that steps into a curve down to the left
14F2 / G M .053 .053 C .053 .367 .2 .587 .493 .587 L .573 .587 L .573 .947 D .573 1.187+0.7 1.25 / a short stem at the top right that steps into a curve down to the left, with a dot above
14F3 / G M .053 .053 C .053 .367 .2 .587 .493 .587 L .573 .587 L .573 .947 D .393 1.187+0.7 1.25 D .753 1.187+0.7 1.25 / a short stem at the top right that steps into a curve down to the left, with two dots side by side above
14F4 / G M .573 .053 C .573 .367 .427 .587 .133 .587 L .053 .587 L .053 .947 / a short stem at the top left that steps into a curve down to the right
14F5 / G M .573 .053 C .573 .367 .427 .587 .133 .587 L .053 .587 L .053 .947 D .053 1.187+0.7 1.25 / a short stem at the top left that steps into a curve down to the right, with a dot above
14F6 / G M .053 .947 C .053 .633 .2 .413 .493 .413 L .573 .413 L .573 .053 D -.1-0.6 .5 1.25 / a curve from the top left down into a short stem at the foot right, with a dot before it
14F7 / G M .053 .947 C .053 .633 .2 .413 .493 .413 L .573 .413 L .573 .053 D .793+0.6 .5 1.25 / a curve from the top left down into a short stem at the foot right, with a dot after it
14F8 / G M .573 .947 C .573 .633 .427 .413 .133 .413 L .053 .413 L .053 .053 D -.16-0.6 .5 1.25 / a curve from the top right down into a short stem at the foot left, with a dot before it
14F9 / G M .573 .947 C .573 .633 .427 .413 .133 .413 L .053 .413 L .053 .053 D .727+0.6 .5 1.25 / a curve from the top right down into a short stem at the foot left, with a dot after it
14FA / G M .573 .947 C .573 .633 .427 .413 .133 .413 L .053 .413 L .053 .053 D .573 1.187+0.7 1.25 D -.16-0.6 .5 1.25 / a curve from the top right down into a short stem at the foot left, with a dot above and a dot before it
14FB / G M .573 .947 C .573 .633 .427 .413 .133 .413 L .053 .413 L .053 .053 D .573 1.187+0.7 1.25 D .727+0.6 .5 1.25 / a curve from the top right down into a short stem at the foot left, with a dot above and a dot after it
14FC / G M .053 .053 C .053 .367 .2 .587 .493 .587 L .573 .587 L .573 .947 D -.107-0.6 .5 1.25 / a short stem at the top right that steps into a curve down to the left, with a dot before it
14FD / G M .053 .053 C .053 .367 .2 .587 .493 .587 L .573 .587 L .573 .947 D .793+0.6 .5 1.25 / a short stem at the top right that steps into a curve down to the left, with a dot after it
14FE / G M .053 .053 C .053 .367 .2 .587 .493 .587 L .573 .587 L .573 .947 D .573 1.187+0.7 1.25 D -.107-0.6 .5 1.25 / a short stem at the top right that steps into a curve down to the left, with a dot above and a dot before it
14FF / G M .053 .053 C .053 .367 .2 .587 .493 .587 L .573 .587 L .573 .947 D .573 1.187+0.7 1.25 D .793+0.6 .5 1.25 / a short stem at the top right that steps into a curve down to the left, with a dot above and a dot after it
1500 / G M .573 .053 C .573 .367 .427 .587 .133 .587 L .053 .587 L .053 .947 D -.16-0.6 .5 1.25 / a short stem at the top left that steps into a curve down to the right, with a dot before it
1501 / G M .573 .053 C .573 .367 .427 .587 .133 .587 L .053 .587 L .053 .947 D .727+0.6 .5 1.25 / a short stem at the top left that steps into a curve down to the right, with a dot after it
1502 / G M .573 .053 C .573 .367 .427 .587 .133 .587 L .053 .587 L .053 .947 D .053 1.187+0.7 1.25 D -.16-0.6 .5 1.25 / a short stem at the top left that steps into a curve down to the right, with a dot above and a dot before it
1503 / G M .573 .053 C .573 .367 .427 .587 .133 .587 L .053 .587 L .053 .947 D .053 1.187+0.7 1.25 D .727+0.6 .5 1.25 / a short stem at the top left that steps into a curve down to the right, with a dot above and a dot after it
1504 / G M .573 .053 C .573 .367 .427 .587 .133 .587 L .053 .587 L .053 .947 D -.16-0.6 .733+0.4 1.25 D -.16-0.6 .28-0.4 1.25 / a short stem at the top left that steps into a curve down to the right, with two dots before it, one above the other
1505 / G M .053 .947 L .053 .773 L .12 .773 C .267 .773 .327 .7 .327 .533 / a small step into a curve to the right, raised
1506 / G M .36 .68 C .333 .713 .28 .72 .207 .72 C .113 .72 .06 .687 .06 .62 C .06 .487 .347 .547 .347 .393 C .347 .32 .287 .287 .2 .287 C .12 .287 .067 .3 .04 .333 / a small s at middle height
1507 / G M .327 .947 L .327 .773 L .26 .773 C .113 .773 .053 .7 .053 .533 / a small step into a curve to the left, raised
1508 / G M .053 .933 C .053 .667 .08 .533 .267 .533 L .44 .533 / a small curve down into a bar to the right, raised
1509 / G M .053 .947 L .053 .773 L .133 .773 C .28 .773 .327 .693 .327 .52 O .22 .52 .107 .107 / a small step to the right ending in a ring
150A / G M .327 .947 L .327 .773 L .247 .773 C .1 .773 .053 .693 .053 .52 O .16 .52 .107 .107 / a small step to the left ending in a ring
150B / G D .08 1.08+1.7 1.25 M .087 .88+0.4 L .087 .733 L .133 .733 C .24 .733 .293 .667 .293 .547-0.1 D .293 .347-1.7 1.25 / a small step into a curve, a dot above it and a dot below it
150C / G M .827 .927 L .073 .5 L .827 .073 D .093 .8+0.5 1.25 M .2 1.24 L .2 1.107 L .247 1.107 C .347 1.107 .4 1.053 .4 .92+0.4 D .64 1.12+0.5 1.25 / an open wedge pointing left, with a small step and two dots above it
150D / G D .08 1.08+1.7 1.25 M .087 .88+0.4 L .087 .733 L .133 .733 C .24 .733 .293 .667 .293 .547-0.1 D .293 .347-1.7 1.25 M 1.253+1.1 .947 L 1.027+1.1 .947 C .707+1.1 .947 .573+1.1 .827 .573+1.1 .5 C .573+1.1 .173 .707+1.1 .053 1.027+1.1 .053 L 1.253+1.1 .053 / a small step with a dot above and below, then a bowl open on the right, like C
150E / G D .08 1.08+1.7 1.25 M .087 .88+0.4 L .087 .733 L .133 .733 C .24 .733 .293 .667 .293 .547-0.1 D .293 .347-1.7 1.25 O .847+1.1 .34 .27 .307 M .573+1.1 .34 L .573+1.1 .947 / a small step with a dot above and below, then a ring at the foot right of a stem, like b
150F / G D .08 1.08+1.7 1.25 M .087 .88+0.4 L .087 .733 L .133 .733 C .24 .733 .293 .667 .293 .547-0.1 D .293 .347-1.7 1.25 M 1.173+1.1 .373 L 1.173+1.1 .32 C 1.173+1.1 .133 1.067+1.1 .033 .88+1.1 .033 C .68+1.1 .033 .573+1.1 .147 .573+1.1 .4 L .573+1.1 .947 / a small step with a dot above and below, then a stem on the left with a hook to the right at the foot
1510 / G M .053 .667 L .053 .693 C .053 .867 .133 .967 .287 .967 C .44 .967 .507 .88 .507 .693 L .507 .307 C .507 .12 .587 .033 .727 .033 C .88 .033 .96 .133 .96 .307 L .96 .34 / a tall upright wave, hook at the top left and cup at the foot right
1511 / G M .96 .667 L .96 .693 C .96 .867 .88 .967 .727 .967 C .573 .967 .507 .88 .507 .693 L .507 .307 C .507 .12 .427 .033 .287 .033 C .133 .033 .053 .133 .053 .307 L .053 .34 / a tall upright wave, hook at the top right and cup at the foot left
1512 / G M .96 .667 L .96 .693 C .96 .867 .88 .967 .727 .967 C .573 .967 .507 .88 .507 .693 L .507 .307 C .507 .12 .427 .033 .287 .033 C .133 .033 .053 .133 .053 .307 L .053 .34 D .727 1.207+0.7 1.25 / a tall upright wave, hook at the top right and cup at the foot left, with a dot above
1513 / G M .2 .053 C .093 .133 .053 .227 .053 .333 C .053 .467 .133 .547 .267 .547 C .52 .547 .693 .04 .953 .04 C 1.08 .04 1.16 .133 1.16 .28 C 1.16 .4 1.093 .493 1 .567 / a wide wave lying on its side, like S turned
1514 / G M .2 .053 C .093 .133 .053 .227 .053 .333 C .053 .467 .133 .547 .267 .547 C .52 .547 .693 .04 .953 .04 C 1.08 .04 1.16 .133 1.16 .28 C 1.16 .4 1.093 .493 1 .567 D .6 .92+0.7 1.25 / a wide wave lying on its side, like S turned, with a dot above
1515 / G M 1.007 .053 C 1.113 .133 1.153 .227 1.153 .333 C 1.153 .467 1.073 .547 .94 .547 C .687 .547 .513 .04 .253 .04 C .127 .04 .047 .133 .047 .28 C .047 .4 .113 .493 .207 .567 / a wide wave lying on its side, like S
1516 / G M 1.007 .053 C 1.113 .133 1.153 .227 1.153 .333 C 1.153 .467 1.073 .547 .94 .547 C .687 .547 .513 .04 .253 .04 C .127 .04 .047 .133 .047 .28 C .047 .4 .113 .493 .207 .567 D .6 .92+0.7 1.25 / a wide wave lying on its side, like S, with a dot above
1517 / G M .053 .667 L .053 .693 C .053 .867 .133 .967 .287 .967 C .44 .967 .507 .88 .507 .693 L .507 .307 C .507 .12 .587 .033 .727 .033 C .88 .033 .96 .133 .96 .307 L .96 .34 D -.16-0.6 .5 1.25 / a tall upright wave, hook at the top left and cup at the foot right, with a dot before it
1518 / G M .053 .667 L .053 .693 C .053 .867 .133 .967 .287 .967 C .44 .967 .507 .88 .507 .693 L .507 .307 C .507 .12 .587 .033 .727 .033 C .88 .033 .96 .133 .96 .307 L .96 .34 D 1.18+0.6 .5 1.25 / a tall upright wave, hook at the top left and cup at the foot right, with a dot after it
1519 / G M .96 .667 L .96 .693 C .96 .867 .88 .967 .727 .967 C .573 .967 .507 .88 .507 .693 L .507 .307 C .507 .12 .427 .033 .287 .033 C .133 .033 .053 .133 .053 .307 L .053 .34 D -.16-0.6 .5 1.25 / a tall upright wave, hook at the top right and cup at the foot left, with a dot before it
151A / G M .96 .667 L .96 .693 C .96 .867 .88 .967 .727 .967 C .573 .967 .507 .88 .507 .693 L .507 .307 C .507 .12 .427 .033 .287 .033 C .133 .033 .053 .133 .053 .307 L .053 .34 D 1.18+0.6 .5 1.25 / a tall upright wave, hook at the top right and cup at the foot left, with a dot after it
151B / G M .96 .667 L .96 .693 C .96 .867 .88 .967 .727 .967 C .573 .967 .507 .88 .507 .693 L .507 .307 C .507 .12 .427 .033 .287 .033 C .133 .033 .053 .133 .053 .307 L .053 .34 D .727 1.207+0.7 1.25 D -.16-0.6 .5 1.25 / a tall upright wave, hook at the top right and cup at the foot left, with a dot above and a dot before it
151C / G M .96 .667 L .96 .693 C .96 .867 .88 .967 .727 .967 C .573 .967 .507 .88 .507 .693 L .507 .307 C .507 .12 .427 .033 .287 .033 C .133 .033 .053 .133 .053 .307 L .053 .34 D .727 1.207+0.7 1.25 D 1.18+0.6 .5 1.25 / a tall upright wave, hook at the top right and cup at the foot left, with a dot above and a dot after it
151D / G M .2 .053 C .093 .133 .053 .227 .053 .333 C .053 .467 .133 .547 .267 .547 C .52 .547 .693 .04 .953 .04 C 1.08 .04 1.16 .133 1.16 .28 C 1.16 .4 1.093 .493 1 .567 D -.16-0.6 .5 1.25 / a wide wave lying on its side, like S turned, with a dot before it
151E / G M .2 .053 C .093 .133 .053 .227 .053 .333 C .053 .467 .133 .547 .267 .547 C .52 .547 .693 .04 .953 .04 C 1.08 .04 1.16 .133 1.16 .28 C 1.16 .4 1.093 .493 1 .567 D 1.367+0.6 .5 1.25 / a wide wave lying on its side, like S turned, with a dot after it
151F / G M .2 .053 C .093 .133 .053 .227 .053 .333 C .053 .467 .133 .547 .267 .547 C .52 .547 .693 .04 .953 .04 C 1.08 .04 1.16 .133 1.16 .28 C 1.16 .4 1.093 .493 1 .567 D .6 .92+0.7 1.25 D -.16-0.6 .5 1.25 / a wide wave lying on its side, like S turned, with a dot above and a dot before it
1520 / G M .2 .053 C .093 .133 .053 .227 .053 .333 C .053 .467 .133 .547 .267 .547 C .52 .547 .693 .04 .953 .04 C 1.08 .04 1.16 .133 1.16 .28 C 1.16 .4 1.093 .493 1 .567 D .6 .92+0.7 1.25 D 1.367+0.6 .5 1.25 / a wide wave lying on its side, like S turned, with a dot above and a dot after it
1521 / G M 1.007 .053 C 1.113 .133 1.153 .227 1.153 .333 C 1.153 .467 1.073 .547 .94 .547 C .687 .547 .513 .04 .253 .04 C .127 .04 .047 .133 .047 .28 C .047 .4 .113 .493 .207 .567 D -.16-0.6 .5 1.25 / a wide wave lying on its side, like S, with a dot before it
1522 / G M 1.007 .053 C 1.113 .133 1.153 .227 1.153 .333 C 1.153 .467 1.073 .547 .94 .547 C .687 .547 .513 .04 .253 .04 C .127 .04 .047 .133 .047 .28 C .047 .4 .113 .493 .207 .567 D 1.367+0.6 .5 1.25 / a wide wave lying on its side, like S, with a dot after it
1523 / G M 1.007 .053 C 1.113 .133 1.153 .227 1.153 .333 C 1.153 .467 1.073 .547 .94 .547 C .687 .547 .513 .04 .253 .04 C .127 .04 .047 .133 .047 .28 C .047 .4 .113 .493 .207 .567 D .6 .92+0.7 1.25 D -.16-0.6 .5 1.25 / a wide wave lying on its side, like S, with a dot above and a dot before it
1524 / G M 1.007 .053 C 1.113 .133 1.153 .227 1.153 .333 C 1.153 .467 1.073 .547 .94 .547 C .687 .547 .513 .04 .253 .04 C .127 .04 .047 .133 .047 .28 C .047 .4 .113 .493 .207 .567 D .6 .92+0.7 1.25 D 1.367+0.6 .5 1.25 / a wide wave lying on its side, like S, with a dot above and a dot after it
1525 / G M .14 .96 C .08 .907 .053 .827 .053 .747 C .053 .627 .107 .593 .187 .593 C .347 .593 .413 .96 .587 .96 C .673 .96 .713 .88 .713 .787 C .713 .693 .68 .627 .62 .567 / a small slanting S, raised
1526 / G M .52 .953 L .08 .42 L .593 .42 L .593 .053 / a slant down to the left, a bar back to the right and a short stem down
1527 / G M .127 .953 L .567 .42 L .053 .42 L .053 .053 O .127 1.253+1.3 .087+0.4 .087+0.4 / a slant down to the right, a bar back to the left and a short stem down, with a small ring above
1528 / G M .127 .953 L .567 .42 L .053 .42 L .053 .053 / a slant down to the right, a bar back to the left and a short stem down
1529 / G M .127 .953 L .567 .42 L .053 .42 L .053 .053 D .127 1.213+0.7 1.25 / a slant down to the right, a bar back to the left and a short stem down, with a dot above
152A / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 / a short stem, a bar to the left and a slant down to the right
152B / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 D .593 1.187+0.7 1.25 / a short stem, a bar to the left and a slant down to the right, with a dot above
152C / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 D .413 1.187+0.7 1.25 D .773 1.187+0.7 1.25 / a short stem, a bar to the left and a slant down to the right, with two dots side by side above
152D / G M .127 .047 L .567 .58 L .053 .58 L .053 .947 / a short stem, a bar to the right and a slant down to the left
152E / G M .127 .047 L .567 .58 L .053 .58 L .053 .947 D .053 1.187+0.7 1.25 / a short stem, a bar to the right and a slant down to the left, with a dot above
152F / G M .52 .953 L .08 .42 L .593 .42 L .593 .053 D -.193-0.6 .5 1.25 / a slant down to the left, a bar back to the right and a short stem down, with a dot before it
1530 / G M .52 .953 L .08 .42 L .593 .42 L .593 .053 D .813+0.6 .5 1.25 / a slant down to the left, a bar back to the right and a short stem down, with a dot after it
1531 / G M .127 .953 L .567 .42 L .053 .42 L .053 .053 D -.16-0.6 .5 1.25 / a slant down to the right, a bar back to the left and a short stem down, with a dot before it
1532 / G M .127 .953 L .567 .42 L .053 .42 L .053 .053 D .84+0.6 .5 1.25 / a slant down to the right, a bar back to the left and a short stem down, with a dot after it
1533 / G M .127 .953 L .567 .42 L .053 .42 L .053 .053 D .127 1.213+0.7 1.25 D -.16-0.6 .5 1.25 / a slant down to the right, a bar back to the left and a short stem down, with a dot above and a dot before it
1534 / G M .127 .953 L .567 .42 L .053 .42 L .053 .053 D .127 1.213+0.7 1.25 D .84+0.6 .5 1.25 / a slant down to the right, a bar back to the left and a short stem down, with a dot above and a dot after it
1535 / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 D -.187-0.6 .5 1.25 / a short stem, a bar to the left and a slant down to the right, with a dot before it
1536 / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 D .813+0.6 .5 1.25 / a short stem, a bar to the left and a slant down to the right, with a dot after it
1537 / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 D .593 1.187+0.7 1.25 D -.187-0.6 .5 1.25 / a short stem, a bar to the left and a slant down to the right, with a dot above and a dot before it
1538 / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 D .593 1.187+0.7 1.25 D .813+0.6 .5 1.25 / a short stem, a bar to the left and a slant down to the right, with a dot above and a dot after it
1539 / G M .127 .047 L .567 .58 L .053 .58 L .053 .947 D -.16-0.6 .5 1.25 / a short stem, a bar to the right and a slant down to the left, with a dot before it
153A / G M .127 .047 L .567 .58 L .053 .58 L .053 .947 D .833+0.6 .5 1.25 / a short stem, a bar to the right and a slant down to the left, with a dot after it
153B / G M .127 .047 L .567 .58 L .053 .58 L .053 .947 D .053 1.187+0.7 1.25 D -.16-0.6 .5 1.25 / a short stem, a bar to the right and a slant down to the left, with a dot above and a dot before it
153C / G M .127 .047 L .567 .58 L .053 .58 L .053 .947 D .053 1.187+0.7 1.25 D .833+0.6 .5 1.25 / a short stem, a bar to the right and a slant down to the left, with a dot above and a dot after it
153D / G M .127 .047 L .567 .58 L .053 .58 L .053 .947 D -.16-0.6 .733+0.4 1.25 D -.16-0.6 .28-0.4 1.25 / a short stem, a bar to the right and a slant down to the left, with two dots before it, one above the other
153E / G M .053 .947 L .053 .767 L .293 .767 L .067 .513 / a small step, a bar to the right and a slant back down, raised
153F / G M .053 .533 L .147 .947 L .333 .533 L .513 .947 L .607 .533 / a small pointed M, raised
1540 / G M .058 .52 L .362 .52 M .21 .689 L .21 .345 / a small plus at middle height
1541 / G M .067 .707 L .373 .34 M .373 .707 L .067 .34 / a small x at middle height
1542 / G M .053 .653 L .053 .347 C .053 .147 .16 .04 .367 .04 C .587 .04 .687 .147 .687 .347 L .687 .653 L 1.047 .653 / a cup with a bar at its right rim
1543 / G M 1.047 .653 L 1.047 .347 C 1.047 .147 .94 .04 .733 .04 C .513 .04 .413 .147 .413 .347 L .413 .653 L .053 .653 / a cup with a bar at its left rim
1544 / G M 1.047 .053 L 1.047 .36 C 1.047 .56 .94 .667 .733 .667 C .513 .667 .413 .56 .413 .36 L .413 .053 L .053 .053 / an arch with a bar at its left foot
1545 / G M .053 .053 L .053 .36 C .053 .56 .16 .667 .367 .667 C .587 .667 .687 .56 .687 .36 L .687 .053 L 1.047 .053 O .367 .947+1.3 .087+0.4 .087+0.4 / an arch with a bar at its right foot, with a small ring above
1546 / G M .053 .053 L .053 .36 C .053 .56 .16 .667 .367 .667 C .587 .667 .687 .56 .687 .36 L .687 .053 L 1.047 .053 / an arch with a bar at its right foot
1547 / G M .053 .053 L .053 .36 C .053 .56 .16 .667 .367 .667 C .587 .667 .687 .56 .687 .36 L .687 .053 L 1.047 .053 D .367 .907+0.7 1.25 / an arch with a bar at its right foot, with a dot above
1548 / G M .053 .947 L .347 .947 C .52 .947 .6 .853 .6 .68 C .6 .5 .52 .407 .347 .407 L .053 .407 L .053 .053 / a bowl open on the left over a short stem
1549 / G M .053 .947 L .347 .947 C .52 .947 .6 .853 .6 .68 C .6 .5 .52 .407 .347 .407 L .053 .407 L .053 .053 D .24 1.187+0.7 1.25 / a bowl open on the left over a short stem, with a dot above
154A / G M .053 .053 L .347 .053 C .52 .053 .6 .147 .6 .32 C .6 .5 .52 .593 .347 .593 L .053 .593 L .053 .947 / a short stem over a bowl open on the left
154B / G M .593 .947 L .3 .947 C .127 .947 .047 .853 .047 .68 C .047 .5 .127 .407 .3 .407 L .593 .407 L .593 .053 / a bowl open on the right over a short stem
154C / G M .593 .947 L .3 .947 C .127 .947 .047 .853 .047 .68 C .047 .5 .127 .407 .3 .407 L .593 .407 L .593 .053 D .413 1.187+0.7 1.25 / a bowl open on the right over a short stem, with a dot above
154D / G M .593 .053 L .3 .053 C .127 .053 .047 .147 .047 .32 C .047 .5 .127 .593 .3 .593 L .593 .593 L .593 .947 / a short stem over a bowl open on the right
154E / G M .593 .947 L .3 .947 C .127 .947 .047 .853 .047 .68 C .047 .5 .127 .407 .3 .407 L .593 .407 L .593 .053 D .413 1.187+0.7 1.25 D -.167-0.6 .5 1.25 / a bowl open on the right over a short stem, with a dot above and a dot before it
154F / G M .593 .947 L .3 .947 C .127 .947 .047 .853 .047 .68 C .047 .5 .127 .407 .3 .407 L .593 .407 L .593 .053 D .413 1.187+0.7 1.25 D .813+0.6 .5 1.25 / a bowl open on the right over a short stem, with a dot above and a dot after it
1550 / G M .3 .947 L .213 .947 C .093 .947 .053 .9 .053 .827 C .053 .747 .093 .707 .213 .707 L .3 .707 L .3 .533 / a small bowl over a short stem, raised
1551 / G M .053 .953 L .32 .853 L .073 .727 L .32 .6 L .053 .487 / a small zigzag, points on the right, raised
1552 / G M .053 .947 L .613 .733 L .08 .5 L .613 .267 L .053 .053 / a tall zigzag, points on the right
1553 / G O .267 .76 .213 .213 M .06 .707 C .073 .627 .1 .587 .133 .533 L .413 .087 L .907 .947 / a V with a ring at the top of its left arm
1554 / G O .267 .24 .213 .213 M .06 .293 C .073 .373 .1 .413 .133 .467 L .413 .913 L .907 .053 O .413 1.24+1.3 .087+0.4 .087+0.4 / a wedge pointing up with a ring at the foot of its left arm, with a small ring above
1555 / G O .267 .24 .213 .213 M .06 .293 C .073 .373 .1 .413 .133 .467 L .413 .913 L .907 .053 / a wedge pointing up with a ring at the foot of its left arm
1556 / G O .267 .24 .213 .213 M .06 .293 C .073 .373 .1 .413 .133 .467 L .413 .913 L .907 .053 D .413 1.2+0.7 1.25 / a wedge pointing up with a ring at the foot of its left arm, with a dot above
1557 / G O .267 .76 .213 .207 M .267 .967 C .373 .967 .433 .933 .5 .887 L .927 .587 L .06 .067 / a wedge pointing right with a ring in its top arm
1558 / G O .267 .76 .213 .207 M .267 .967 C .373 .967 .433 .933 .5 .887 L .927 .587 L .06 .067 D .307 1.207+0.7 1.25 / a wedge pointing right with a ring in its top arm, with a dot above
1559 / G O .733 .76 .213 .207 M .733 .967 C .627 .967 .567 .933 .5 .887 L .073 .587 L .94 .067 / a wedge pointing left with a ring in its top arm
155A / G O .733 .76 .213 .207 M .733 .967 C .627 .967 .567 .933 .5 .887 L .073 .587 L .94 .067 D .693 1.207+0.7 1.25 / a wedge pointing left with a ring in its top arm, with a dot above
155B / G O .733 .76 .213 .207 M .733 .967 C .627 .967 .567 .933 .5 .887 L .073 .587 L .94 .067 D .693 1.207+0.7 1.25 D -.187-0.6 .5 1.25 / a wedge pointing left with a ring in its top arm, with a dot above and a dot before it
155C / G O .733 .76 .213 .207 M .733 .967 C .627 .967 .567 .933 .5 .887 L .073 .587 L .94 .067 D .693 1.207+0.7 1.25 D 1.127+0.6 .5 1.25 / a wedge pointing left with a ring in its top arm, with a dot above and a dot after it
155D / G W .5 O .447 .853 .127 .113 M .447 .967 C .373 .967 .333 .947 .293 .92 L .073 .74 L .54 .507 / a small wedge pointing left with a ring in its top arm, raised
155E / G O .273 .753 .22 .213 M .053 .753 L .053 .427 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .44 L .82 .947 / a U with a ring at the top left
155F / G O .6 .753 .22 .213 M .82 .753 L .82 .427 C .82 .167 .7 .047 .433 .047 C .167 .047 .053 .167 .053 .44 L .053 .947 / a U with a ring at the top right
1560 / G O .273 .247 .22 .213 M .053 .247 L .053 .573 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .56 L .82 .053 / an arch with a ring at the foot left
1561 / G O .6 .247 .22 .213 M .82 .247 L .82 .573 C .82 .833 .7 .953 .433 .953 C .167 .953 .053 .833 .053 .56 L .053 .053 / an arch with a ring at the foot right
1562 / G O .273 .247 .22 .213 M .053 .247 L .053 .573 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .56 L .82 .053 D .44 1.193+0.7 1.25 / an arch with a ring at the foot left, with a dot above
1563 / G O .6 .247 .22 .213 M .82 .247 L .82 .573 C .82 .833 .7 .953 .433 .953 C .167 .953 .053 .833 .053 .56 L .053 .053 D .44 1.193+0.7 1.25 / an arch with a ring at the foot right, with a dot above
1564 / G M .267 .947 L .48 .947 C .72 .947 .82 .827 .82 .48 C .82 .16 .667 .053 .373 .053 L .08 .053 M .267 .947 C .12 .947 .053 .88 .053 .747 C .053 .613 .133 .547 .267 .547 C .413 .547 .48 .627 .48 .8 L .48 .947 / a bowl open on the left with a ring at the top
1565 / G M .267 .947 L .48 .947 C .72 .947 .82 .827 .82 .48 C .82 .16 .667 .053 .373 .053 L .08 .053 M .267 .947 C .12 .947 .053 .88 .053 .747 C .053 .613 .133 .547 .267 .547 C .413 .547 .48 .627 .48 .8 L .48 .947 D .413 1.187+0.7 1.25 / a bowl open on the left with a ring at the top, with a dot above
1566 / G M .607 .947 L .393 .947 C .153 .947 .053 .827 .053 .48 C .053 .16 .207 .053 .5 .053 L .793 .053 M .607 .947 C .753 .947 .82 .88 .82 .747 C .82 .613 .74 .547 .607 .547 C .46 .547 .393 .627 .393 .8 L .393 .947 / a bowl open on the right with a ring at the top
1567 / G M .607 .947 L .393 .947 C .153 .947 .053 .827 .053 .48 C .053 .16 .207 .053 .5 .053 L .793 .053 M .607 .947 C .753 .947 .82 .88 .82 .747 C .82 .613 .74 .547 .607 .547 C .46 .547 .393 .627 .393 .8 L .393 .947 D .46 1.187+0.7 1.25 / a bowl open on the right with a ring at the top, with a dot above
1568 / G M .607 .947 L .393 .947 C .153 .947 .053 .827 .053 .48 C .053 .16 .207 .053 .5 .053 L .793 .053 M .607 .947 C .753 .947 .82 .88 .82 .747 C .82 .613 .74 .547 .607 .547 C .46 .547 .393 .627 .393 .8 L .393 .947 D .46 1.187+0.7 1.25 D -.16-0.6 .5 1.25 / a bowl open on the right with a ring at the top, with a dot above and a dot before it
1569 / G M .607 .947 L .393 .947 C .153 .947 .053 .827 .053 .48 C .053 .16 .207 .053 .5 .053 L .793 .053 M .607 .947 C .753 .947 .82 .88 .82 .747 C .82 .613 .74 .547 .607 .547 C .46 .547 .393 .627 .393 .8 L .393 .947 D .46 1.187+0.7 1.25 D 1.013+0.6 .5 1.25 / a bowl open on the right with a ring at the top, with a dot above and a dot after it
156A / G M .46 .527 L .2 .527 C .093 .527 .053 .587 .053 .747 C .053 .893 .147 .953 .267 .953 L .347 .953 C .427 .953 .467 .92 .467 .853 C .467 .78 .427 .747 .353 .747 C .28 .747 .24 .787 .24 .867 L .24 .953 / a small bowl with a ring at the top, raised
156B / G M .053 .947 L .053 .467 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .467 L .82 .947 M .437 .942 L .437 .558 / a U with a short stem hanging inside it
156C / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 M .437 .442 L .437 .058 / an arch with a short stem standing inside it
156D / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 M .058 .5 L .382 .5 / a bowl open on the left with a bar inside it
156E / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 M .405 .5 L .729 .5 / a bowl open on the right with a bar inside it
156F / G M .253 .947 L .253 .733 M .053 .84 L .253 .733 L .453 .84 M .127 .573 L .253 .733 L .38 .573 M .867 .947 L .867 .733 M .667 .84 L .867 .733 L 1.067 .84 M .74 .573 L .867 .733 L .993 .573 / two small six-armed stars
1570 / G M .053 .947 L .053 .467 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .467 L .82 .947 M .28 .947 L .28 .747 C .28 .613 .333 .553 .44 .553 C .547 .553 .593 .613 .593 .747 L .593 .947 / a U with a smaller cup inside it
1571 / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 M .28 .053 L .28 .253 C .28 .387 .333 .447 .44 .447 C .547 .447 .593 .387 .593 .253 L .593 .053 / an arch with a smaller arch inside it
1572 / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 M .053 .687 L .2 .687 C .32 .687 .367 .627 .367 .5 C .367 .373 .32 .313 .2 .313 L .053 .313 / a bowl open on the left with a smaller one inside it
1573 / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 M .733 .687 L .587 .687 C .467 .687 .42 .627 .42 .5 C .42 .373 .467 .313 .587 .313 L .733 .313 / a bowl open on the right with a smaller one inside it
1574 / G O .32 .66 .27 .307 M .593 .66 L .593 .073 L .967 .32 / a ring at the top left of a stem, a tick up to the right at its foot
1575 / G O .693 .66 .27 .307 M .42 .66 L .42 .073 L .047 .32 / a ring at the top right of a stem, a tick up to the left at its foot
1576 / G O .693 .66 .27 .307 M .42 .66 L .42 .073 L .047 .32 D .687 1.207+0.7 1.25 / a ring at the top right of a stem, a tick up to the left at its foot, with a dot above
1577 / G O .32 .34 .27 .307 M .593 .34 L .593 .927 L .967 .68 / a ring at the foot left of a stem, a tick down to the right at its top
1578 / G O .32 .34 .27 .307 M .593 .34 L .593 .927 L .967 .68 D .593 1.207+0.7 1.25 / a ring at the foot left of a stem, a tick down to the right at its top, with a dot above
1579 / G O .693 .34 .27 .307 M .42 .34 L .42 .927 L .047 .68 / a ring at the foot right of a stem, a tick down to the left at its top
157A / G O .693 .34 .27 .307 M .42 .34 L .42 .927 L .047 .68 D .42 1.213+0.7 1.25 / a ring at the foot right of a stem, a tick down to the left at its top, with a dot above
157B / G M .047 .82 L .24 .953 L .24 .667 O .387 .667 .15 .15 / a small b with a tick at the top left, raised
157C / G M .053 .942 L .053 .058 M .673 .942 L .673 .058 M .053 .56 L .673 .56 / an H
157D / G M .067 .947 L .373 .6 M .373 .947 L .067 .6 / a small x, raised
157E / G M .3 .947 L .213 .947 C .093 .947 .053 .9 .053 .827 C .053 .747 .093 .707 .213 .707 L .3 .707 L .3 .533 O .807+0.6 .66 .27 .307 M .533+0.6 .66 L .533+0.6 .053 O .807 1.247+1.3 .087+0.4 .087+0.4 / a small raised bowl over a short stem, then a ring at the top right of a stem, like P, with a small ring above
157F / G M .3 .947 L .213 .947 C .093 .947 .053 .9 .053 .827 C .053 .747 .093 .707 .213 .707 L .3 .707 L .3 .533 O .807+0.6 .66 .27 .307 M .533+0.6 .66 L .533+0.6 .053 / a small raised bowl over a short stem, then a ring at the top right of a stem, like P
1580 / G M .3 .947 L .213 .947 C .093 .947 .053 .9 .053 .827 C .053 .747 .093 .707 .213 .707 L .3 .707 L .3 .533 O .807+0.6 .66 .27 .307 M .533+0.6 .66 L .533+0.6 .053 D .807 1.207+0.7 1.25 / a small raised bowl over a short stem, then a ring at the top right of a stem, like P, with a dot above
1581 / G M .3 .947 L .213 .947 C .093 .947 .053 .9 .053 .827 C .053 .747 .093 .707 .213 .707 L .3 .707 L .3 .533 O .773+0.6 .34 .27 .307 M 1.047+0.6 .34 L 1.047+0.6 .947 / a small raised bowl over a short stem, then a ring at the foot left of a stem, like d
1582 / G M .3 .947 L .213 .947 C .093 .947 .053 .9 .053 .827 C .053 .747 .093 .707 .213 .707 L .3 .707 L .3 .533 O .773+0.6 .34 .27 .307 M 1.047+0.6 .34 L 1.047+0.6 .947 D 1.047 1.187+0.7 1.25 / a small raised bowl over a short stem, then a ring at the foot left of a stem, like d, with a dot above
1583 / G M .3 .947 L .213 .947 C .093 .947 .053 .9 .053 .827 C .053 .747 .093 .707 .213 .707 L .3 .707 L .3 .533 O .807+0.6 .34 .27 .307 M .533+0.6 .34 L .533+0.6 .947 / a small raised bowl over a short stem, then a ring at the foot right of a stem, like b
1584 / G M .3 .947 L .213 .947 C .093 .947 .053 .9 .053 .827 C .053 .747 .093 .707 .213 .707 L .3 .707 L .3 .533 O .807+0.6 .34 .27 .307 M .533+0.6 .34 L .533+0.6 .947 D .533 1.187+0.7 1.25 / a small raised bowl over a short stem, then a ring at the foot right of a stem, like b, with a dot above
1585 / G M .3 .947 L .213 .947 C .093 .947 .053 .9 .053 .827 C .053 .747 .093 .707 .213 .707 L .3 .707 L .3 .533 M .52 .942 L .52 .711 O .673 .667 .153 .147 / a small raised bowl over a short stem, then a small ring at the right of a stem, like b, raised
1586 / G O .32 .66 .27 .307 M .593 .66 L .593 .053 M .307 .353 L .113 .053 / an R mirrored
1587 / G O .327 .66 .27 .307 M .053 .66 L .053 .053 M .34 .353 L .533 .053 / a round R with a ring and a leg
1588 / G O .32 .34 .27 .307 M .593 .34 L .593 .947 M .307 .647 L .113 .947 / an R turned upside down
1589 / G O .327 .34 .27 .307 M .053 .34 L .053 .947 M .34 .647 L .533 .947 / an R upside down and mirrored
158A / G M .053 .627 L .053 .68 C .053 .867 .16 .967 .347 .967 C .547 .967 .653 .853 .653 .6 L .653 .073 L 1.013 .32 / a stem with an arch to the left at the top and a tick up to the right at the foot
158B / G M 1.013 .627 L 1.013 .68 C 1.013 .867 .907 .967 .72 .967 C .52 .967 .413 .853 .413 .6 L .413 .073 L .053 .32 / a stem with an arch to the right at the top and a tick up to the left at the foot
158C / G M .053 .373 L .053 .32 C .053 .133 .16 .033 .347 .033 C .547 .033 .653 .147 .653 .4 L .653 .927 L 1.013 .68 / a stem with a hook to the left at the foot and a tick down to the right at the top
158D / G M 1.013 .373 L 1.013 .32 C 1.013 .133 .907 .033 .72 .033 C .52 .033 .413 .147 .413 .4 L .413 .927 L .053 .68 / a stem with a hook to the right at the foot and a tick down to the left at the top
158E / G O .163 .86 .117 .113 M .16 .747 L .4 .747 L .4 .667 C .4 .56 .44 .507 .52 .507 C .6 .507 .633 .56 .633 .64 M 1.493+1.7 .627 L 1.493+1.7 .68 C 1.493+1.7 .867 1.387+1.7 .967 1.2+1.7 .967 C 1+1.7 .967 .893+1.7 .853 .893+1.7 .6 L .893+1.7 .053 O 1.2 1.247+1.3 .087+0.4 .087+0.4 / a small ring on a stepped bar, then a stem on the left with an arch to the right at the top, with a small ring above
158F / G O .163 .86 .117 .113 M .16 .747 L .4 .747 L .4 .667 C .4 .56 .44 .507 .52 .507 C .6 .507 .633 .56 .633 .64 M 1.493+1.7 .627 L 1.493+1.7 .68 C 1.493+1.7 .867 1.387+1.7 .967 1.2+1.7 .967 C 1+1.7 .967 .893+1.7 .853 .893+1.7 .6 L .893+1.7 .053 / a small ring on a stepped bar, then a stem on the left with an arch to the right at the top
1590 / G O .163 .86 .117 .113 M .16 .747 L .4 .747 L .4 .667 C .4 .56 .44 .507 .52 .507 C .6 .507 .633 .56 .633 .64 M 1.493+1.7 .627 L 1.493+1.7 .68 C 1.493+1.7 .867 1.387+1.7 .967 1.2+1.7 .967 C 1+1.7 .967 .893+1.7 .853 .893+1.7 .6 L .893+1.7 .053 D 1.2 1.207+0.7 1.25 / a small ring on a stepped bar, then a stem on the left with an arch to the right at the top, with a dot above
1591 / G O .163 .86 .117 .113 M .16 .747 L .4 .747 L .4 .667 C .4 .56 .44 .507 .52 .507 C .6 .507 .633 .56 .633 .64 M .52+1.7 .32-1.7 L .52+1.7 .3-1.4 C .52+1.7 .133 .627+1.7 .033 .813+1.7 .033 C 1.013+1.7 .033 1.12+1.7 .147 1.12+1.7 .4 L 1.12+1.7 .947 / a small ring on a stepped bar, then a stem on the right with a hook to the left at the foot, like J
1592 / G O .163 .86 .117 .113 M .16 .747 L .4 .747 L .4 .667 C .4 .56 .44 .507 .52 .507 C .6 .507 .633 .56 .633 .64 M .52+1.7 .32-1.7 L .52+1.7 .3-1.4 C .52+1.7 .133 .627+1.7 .033 .813+1.7 .033 C 1.013+1.7 .033 1.12+1.7 .147 1.12+1.7 .4 L 1.12+1.7 .947 D 1.12 1.187+0.7 1.25 / a small ring on a stepped bar, then a stem on the right with a hook to the left at the foot, like J, with a dot above
1593 / G O .163 .86 .117 .113 M .16 .747 L .4 .747 L .4 .667 C .4 .56 .44 .507 .52 .507 C .6 .507 .633 .56 .633 .64 M 1.493+1.7 .373 L 1.493+1.7 .32 C 1.493+1.7 .133 1.387+1.7 .033 1.2+1.7 .033 C 1+1.7 .033 .893+1.7 .147 .893+1.7 .4 L .893+1.7 .947 / a small ring on a stepped bar, then a stem on the left with a hook to the right at the foot
1594 / G O .163 .86 .117 .113 M .16 .747 L .4 .747 L .4 .667 C .4 .56 .44 .507 .52 .507 C .6 .507 .633 .56 .633 .64 M 1.493+1.7 .373 L 1.493+1.7 .32 C 1.493+1.7 .133 1.387+1.7 .033 1.2+1.7 .033 C 1+1.7 .033 .893+1.7 .147 .893+1.7 .4 L .893+1.7 .947 D .893 1.187+0.7 1.25 / a small ring on a stepped bar, then a stem on the left with a hook to the right at the foot, with a dot above
1595 / G O .163 .86 .117 .113 M .16 .747 L .4 .747 L .4 .667 C .4 .56 .44 .507 .52 .507 C .6 .507 .633 .56 .633 .64 / a small ring on a bar that steps down into a cup, raised
1596 / G O .163 .86 .117 .113 O .547 .86 .117 .113 M .16 .747 L .787 .747 L .787 .667 C .787 .56 .827 .507 .907 .507 C .987 .507 1.02 .56 1.02 .64 / two small rings on a bar that steps down into a cup, raised
1597 / G M .593 .053 L .593 .653 C .593 .867 .507 .967 .32 .967 C .133 .967 .053 .853 .053 .68 C .053 .52 .12 .44 .24 .44 C .347 .44 .4 .507 .413 .647 / a stem with an open curl at the top left
1598 / G M .053 .053 L .053 .653 C .053 .867 .14 .967 .327 .967 C .513 .967 .593 .853 .593 .68 C .593 .52 .527 .44 .407 .44 C .3 .44 .247 .507 .233 .647 / a stem with an open curl at the top right
1599 / G M .593 .947 L .593 .347 C .593 .133 .507 .033 .32 .033 C .133 .033 .053 .147 .053 .32 C .053 .48 .12 .56 .24 .56 C .347 .56 .4 .493 .413 .353 / a stem with an open curl at the foot left
159A / G M .053 .947 L .053 .347 C .053 .133 .14 .033 .327 .033 C .513 .033 .593 .147 .593 .32 C .593 .48 .527 .56 .407 .56 C .3 .56 .247 .493 .233 .353 / a stem with an open curl at the foot right
159B / G M .053 .653 L .76 .653 O .76 .347 .303 .303 M .058 .907 L .995 .907 / a ring hanging from a long bar that runs left, a second bar above
159C / G M 1.06 .653 L .353 .653 O .353 .347 .303 .303 M .118 .907 L 1.055 .907 / a ring hanging from a long bar that runs right, a second bar above
159D / G M .053 .053 L .76 .053 O .76 .36 .303 .307 M .058 .907 L .995 .907 / a ring standing on a long bar that runs left, a second bar above
159E / G M 1.06 .053 L .353 .053 O .353 .36 .303 .307 M .118 .907 L 1.055 .907 / a ring standing on a long bar that runs right, a second bar above
159F / G M .071 1.133+1.1 L .662 1.133+1.1 O .22 .78 .17 .183 M .22 .597 L .667 .597 / a small ring on a bar that runs right under a second bar, raised
15A0 / G M .767 1.033 L 1.033 .653 L .34 .653 C .133 .653 .053 .547 .053 .353 C .053 .153 .133 .053 .34 .053 L .433 .053 / a bowl open on the right, its top arm long and a slant rising back from its end
15A1 / G M .767 1.033 L 1.033 .653 L .34 .653 C .133 .653 .053 .547 .053 .353 C .053 .153 .133 .053 .34 .053 L .433 .053 D .567 1.247+0.7 1.25 / a bowl open on the right, its top arm long and a slant rising back from its end, with a dot above
15A2 / G M .313 -.333 L .053 .053 L .747 .053 C .953 .053 1.033 .153 1.033 .353 C 1.033 .547 .953 .653 .747 .653 L .653 .653 / a bowl open on the left, its lower arm long and a slant down from its end
15A3 / G M .313 -.333 L .053 .053 L .747 .053 C .953 .053 1.033 .153 1.033 .353 C 1.033 .547 .953 .653 .747 .653 L .653 .653 D .707 .893+0.7 1.25 / a bowl open on the left, its lower arm long and a slant down from its end, with a dot above
15A4 / G M .773 -.333 L 1.033 .053 L .34 .053 C .133 .053 .053 .153 .053 .353 C .053 .547 .133 .653 .34 .653 L .433 .653 / a bowl open on the right, its lower arm long and a slant down from its end
15A5 / G M .773 -.333 L 1.033 .053 L .34 .053 C .133 .053 .053 .153 .053 .353 C .053 .547 .133 .653 .34 .653 L .433 .653 D .38 .893+0.7 1.25 / a bowl open on the right, its lower arm long and a slant down from its end, with a dot above
15A6 / G M .213 .953 C .093 .94 .053 .867 .053 .767 C .053 .64 .113 .593 .233 .593 L .633 .593 L .487 .38 / a small bowl open on the right with a slant down from its lower arm, raised
15A7 / G M .52 .953 L .08 .42 L .593 .42 L .593 .053 M .231 .193 L .669 .193 / a slant down to the left, a bar to the right and a short stem crossed by a bar
15A8 / G M .207 .953 L .647 .42 L .133 .42 L .133 .053 M .058 .193 L .495 .193 / a slant down to the right, a bar to the left and a short stem crossed by a bar
15A9 / G M .207 .953 L .647 .42 L .133 .42 L .133 .053 M .058 .193 L .495 .193 D .2 1.213+0.7 1.25 / a slant down to the right, a bar to the left and a short stem crossed by a bar, with a dot above
15AA / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 M .231 .807 L .669 .807 / a short stem crossed by a bar, then a bar to the left and a slant down to the right
15AB / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 M .231 .807 L .669 .807 D .593 1.187+0.7 1.25 / a short stem crossed by a bar, then a bar to the left and a slant down to the right, with a dot above
15AC / G M .207 .047 L .647 .58 L .133 .58 L .133 .947 M .058 .807 L .495 .807 / a short stem crossed by a bar, then a bar to the right and a slant down to the left
15AD / G M .207 .047 L .647 .58 L .133 .58 L .133 .947 M .058 .807 L .495 .807 D .133 1.187+0.7 1.25 / a short stem crossed by a bar, then a bar to the right and a slant down to the left, with a dot above
15AE / G M .1 .947 L .1 .767 L .34 .767 L .107 .5 M .058 .92 L .269 .92 / a small stem crossed by a bar, then a slant, raised
15AF / G M .053 .942 L .053 .058 O .32 .347 .27 .307 / a stem with a ring at the foot right, like b
15B0 / G M .053 .942 L .053 .058 F .54 .747 .522 .655 .47 .577 .392 .525 .3 .507 .208 .525 .13 .577 .078 .655 .06 .747 .078 .839 .13 .917 .208 .969 .3 .987 .392 .969 .47 .917 .522 .839 O .3 .747 .2-0.2 .2-0.2 / a stem with a filled disc at the top right
15B1 / G M .493 .942 L .493 .058 F .007 .253 .025 .345 .077 .423 .155 .475 .247 .493 .339 .475 .417 .423 .469 .345 .487 .253 .469 .161 .417 .083 .339 .031 .247 .013 .155 .031 .077 .083 .025 .161 O .247 .253 .2-0.2 .2-0.2 / a stem with a filled disc at the foot left
15B2 / G M .053 .942 L .053 .058 F .54 .253 .522 .345 .47 .423 .392 .475 .3 .493 .208 .475 .13 .423 .078 .345 .06 .253 .078 .161 .13 .083 .208 .031 .3 .013 .392 .031 .47 .083 .522 .161 O .3 .253 .2-0.2 .2-0.2 / a stem with a filled disc at the foot right
15B3 / G M .493 .942 L .493 .058 F .007 .747 .025 .655 .077 .577 .155 .525 .247 .507 .339 .525 .417 .577 .469 .655 .487 .747 .469 .839 .417 .917 .339 .969 .247 .987 .155 .969 .077 .917 .025 .839 O .247 .747 .2-0.2 .2-0.2 / a stem with a filled disc at the top left
15B4 / G M .567 .947 L .053 .947 L .053 .053 M .053 .553 L .567 .553 / a stem with two bars to the right, like F
15B5 / G M .053 .053 L .567 .053 L .567 .947 M .567 .447 L .053 .447 / a stem with two bars to the left, like F turned half round
15B6 / G M .567 .053 L .053 .053 L .053 .947 M .053 .447 L .567 .447 / a stem with two bars to the right, like F upside down
15B7 / G M .053 .947 L .567 .947 L .567 .053 M .567 .553 L .053 .553 / a stem with two bars to the left, like F mirrored
15B8 / G M .053 .053 L .053 .947 L .22 .947 C .22 .733 .307 .64 .473 .64 C .653 .64 .74 .733 .74 .947 / a stem on the left with a small cup at the top right
15B9 / G M .74 .947 L .74 .053 L .573 .053 C .573 .267 .487 .36 .32 .36 C .14 .36 .053 .267 .053 .053 / a stem on the right with a small arch at the foot left
15BA / G M .053 .947 L .053 .053 L .22 .053 C .22 .267 .307 .36 .473 .36 C .653 .36 .74 .267 .74 .053 / a stem on the left with a small arch at the foot right, like h
15BB / G M .74 .053 L .74 .947 L .573 .947 C .573 .733 .487 .64 .32 .64 C .14 .64 .053 .733 .053 .947 / a stem on the right with a small cup at the top left
15BC / G M .053 .053 L .053 .947 L .42 .453 L .727 .947 / a stem on the left with a V at the top right
15BD / G M .733 .947 L .733 .053 L .367 .547 L .06 .053 / a stem on the right with a wedge at the foot left
15BE / G M .053 .947 L .053 .053 L .42 .547 L .727 .053 / a stem on the left with a wedge at the foot right
15BF / G M .733 .053 L .733 .947 L .367 .453 L .06 .947 / a stem on the right with a V at the top left
15C0 / G M .107 .447 C .067 .533 .053 .613 .053 .693 C .053 .867 .133 .967 .293 .967 C .56 .967 .667 .6 .787 .08 M .82 .942 L .82 .058 / a stem on the right, an arch at its left that falls to the foot of the stem
15C1 / G M .767 .447 C .807 .533 .82 .613 .82 .693 C .82 .867 .74 .967 .58 .967 C .313 .967 .207 .6 .087 .08 M .053 .942 L .053 .058 / a stem on the left, an arch at its right that falls to the foot of the stem
15C2 / G M .107 .553 C .067 .467 .053 .387 .053 .307 C .053 .133 .133 .033 .293 .033 C .56 .033 .667 .4 .787 .92 M .82 .942 L .82 .058 / a stem on the right, a cup at its left that rises to the top of the stem
15C3 / G M .767 .553 C .807 .467 .82 .387 .82 .307 C .82 .133 .74 .033 .58 .033 C .313 .033 .207 .4 .087 .92 M .053 .942 L .053 .058 / a stem on the left, a cup at its right that rises to the top of the stem
15C4 / G M .067 .947 L .5 .08 L .933 .947 M .26 .553 L .74 .553 / an A upside down: a V with a bar across
15C5 / G M .067 .053 L .5 .92 L .933 .053 M .26 .447 L .74 .447 / an A with a pointed top and a bar
15C6 / G M .047 .927 L .8 .5 L .047 .073 M .353 .753 L .353 .247 / a wedge pointing right with a stem across it
15C7 / G M .047 .927 L .8 .5 L .047 .073 M .353 .753 L .353 .247 M .14-0.7 .609 L .14-0.7 .391 / a wedge pointing right with a stem across it, with a short stem inside
15C8 / G M .047 .927 L .8 .5 L .047 .073 M .353 .753 L .353 .247 D .14-0.7 .5 1.1 / a wedge pointing right with a stem across it, with a dot inside
15C9 / G M .827 .927 L .073 .5 L .827 .073 M .52 .753 L .52 .247 / a wedge pointing left with a stem across it
15CA / G M .067 .947 L .5 .08 L .933 .947 M .14 .8 L .86 .8 / a V closed by a bar near the top
15CB / G M .067 .053 L .5 .92 L .933 .053 M .14 .2 L .86 .2 / a wedge pointing up closed by a bar near the foot
15CC / G M .047 .927 L .8 .5 L .047 .073 M .153 .867 L .153 .133 / a wedge pointing right closed by a stem near its mouth
15CD / G W .15 M .047 .927 L .8 .5 L .047 .073 M .153 .867 L .153 .133 M .38+1.0 .542 L .38+1.0 .458 / a wedge pointing right closed by a stem near its mouth, with a short stem inside
15CE / G W .3 M .047 .927 L .8 .5 L .047 .073 M .153 .867 L .153 .133 D .38+0.7 .5 1 / a wedge pointing right closed by a stem near its mouth, with a dot inside
15CF / G M .827 .927 L .073 .5 L .827 .073 M .72 .867 L .72 .133 / a wedge pointing left closed by a stem near its mouth
15D0 / G M .067 .947 L .5 .08 L .933 .947 M .5 .947 L .5 .133 / a V with a stem down its middle
15D1 / G M .067 .053 L .5 .92 L .933 .053 M .5 .053 L .5 .867 / a wedge pointing up with a stem down its middle
15D2 / G M .047 .927 L .8 .5 L .047 .073 M .053 .5 L .733 .5 / a wedge pointing right with a bar through its middle, like an arrow
15D3 / G W .6 M .047 .927 L .8 .5 L .047 .073 M .053 .5 L .733 .5 M .227 .622 L .227 .378 / a wedge pointing right with a bar through its middle, like an arrow, with a short stem crossing its bar
15D4 / G M .047 .927 L .8 .5 L .047 .073 M .053 .5 L .733 .5 F .373 .5 .364 .454 .338 .415 .299 .389 .253 .38 .207 .389 .169 .415 .143 .454 .133 .5 .143 .546 .169 .585 .207 .611 .253 .62 .299 .611 .338 .585 .364 .546 O .253 .5 .08-0.2 .08-0.2 / a wedge pointing right with a bar through its middle, like an arrow, with a filled disc on its bar
15D5 / G M .827 .927 L .073 .5 L .827 .073 M .82 .5 L .14 .5 / a wedge pointing left with a bar through its middle, like an arrow
15D6 / G W .7 M .067 .947 L .5 .08 L .933 .947 M .5 .947 L .5 .133 M .213 .647 L .787 .647 / a V with a stem down its middle and a bar across
15D7 / G W .7 M .067 .053 L .5 .92 L .933 .053 M .5 .053 L .5 .867 M .213 .353 L .787 .353 / a wedge pointing up with a stem down its middle and a bar across
15D8 / G W .5 M .047 .927 L .8 .5 L .047 .073 M .053 .5 L .733 .5 M .32 .773 L .32 .227 / an arrow wedge pointing right with a stem across it
15D9 / G W .5 M .047 .927 L .8 .5 L .047 .073 M .053 .5 L .733 .5 M .32 .773 L .32 .227 M .16-0.6 .622 L .16-0.6 .378 / an arrow wedge pointing right with a stem across it, with a short stem crossing its bar
15DA / G W .5 M .047 .927 L .8 .5 L .047 .073 M .053 .5 L .733 .5 M .32 .773 L .32 .227 F .26 .5 .253 .462 .231 .429 .198 .407 .16 .4 .122 .407 .089 .429 .067 .462 .06 .5 .067 .538 .089 .571 .122 .593 .16 .6 .198 .593 .231 .571 .253 .538 O .16 .5 .06-0.2 .06-0.2 / an arrow wedge pointing right with a stem across it, with a filled disc on its bar
15DB / G W .5 M .827 .927 L .073 .5 L .827 .073 M .82 .5 L .14 .5 M .553 .773 L .553 .227 / an arrow wedge pointing left with a stem across it
15DC / G M .053 .947 L .053 .467 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .467 L .82 .947 Z / a U closed by a bar on top
15DD / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 Z / an arch closed by a bar at the foot
15DE / G M .053 .947 L .333 .947 C .667 .947 .813 .827 .813 .5 C .813 .173 .667 .053 .333 .053 L .053 .053 Z / a closed bowl with its straight side on the left, like D
15DF / G M .053 .947 L .333 .947 C .667 .947 .813 .827 .813 .5 C .813 .173 .667 .053 .333 .053 L .053 .053 Z M .42 .635 L .42 .365 / a closed bowl with its straight side on the left, like D, with a short stem inside
15E0 / G M .053 .947 L .333 .947 C .667 .947 .813 .827 .813 .5 C .813 .173 .667 .053 .333 .053 L .053 .053 Z D .427 .5 1.25 / a closed bowl with its straight side on the left, like D, with a dot inside
15E1 / G M .813 .947 L .533 .947 C .2 .947 .053 .827 .053 .5 C .053 .173 .2 .053 .533 .053 L .813 .053 Z / a closed bowl with its straight side on the right, like D mirrored
15E2 / G M .053 .947 L .053 .467 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .467 L .82 .947 L .44 .727 Z / a U closed on top by a notch pointing down
15E3 / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 L .44 .273 Z / an arch closed at the foot by a notch pointing up
15E4 / G M .073 .947 L .373 .947 C .733 .947 .867 .827 .867 .5 C .867 .173 .733 .053 .373 .053 L .073 .053 L .227 .5 Z / a D whose straight side is notched inward
15E5 / G M .073 .947 L .373 .947 C .733 .947 .867 .827 .867 .5 C .867 .173 .733 .053 .373 .053 L .073 .053 L .227 .5 Z M .547 .635 L .547 .365 / a D whose straight side is notched inward, with a short stem inside
15E6 / G M .073 .947 L .373 .947 C .733 .947 .867 .827 .867 .5 C .867 .173 .733 .053 .373 .053 L .073 .053 L .227 .5 Z D .547 .5 1.25 / a D whose straight side is notched inward, with a dot inside
15E7 / G M .847 .947 L .547 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .547 .053 L .847 .053 L .693 .5 Z / a mirrored D whose straight side is notched inward
15E8 / G M .053 .947 L .053 .467 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .467 L .82 .947 M .053 .793 L .82 .793 / a U closed by a bar just below its top
15E9 / G M .053 .053 L .053 .533 C .053 .833 .173 .953 .44 .953 C .707 .953 .82 .833 .82 .533 L .82 .053 M .053 .207 L .82 .207 / an arch closed by a bar just above its foot
15EA / G M .053 .947 L .4 .947 C .8 .947 .947 .827 .947 .5 C .947 .173 .8 .053 .4 .053 L .053 .053 M .193 .947 L .193 .053 / a D whose stem stands in from the ends of its arms
15EB / G M .053 .947 L .4 .947 C .8 .947 .947 .827 .947 .5 C .947 .173 .8 .053 .4 .053 L .053 .053 M .193 .947 L .193 .053 M .567 .635 L .567 .365 / a D whose stem stands in from the ends of its arms, with a short stem inside
15EC / G M .053 .947 L .4 .947 C .8 .947 .947 .827 .947 .5 C .947 .173 .8 .053 .4 .053 L .053 .053 M .193 .947 L .193 .053 D .567 .5 1.25 / a D whose stem stands in from the ends of its arms, with a dot inside
15ED / G M .947 .947 L .6 .947 C .2 .947 .053 .827 .053 .5 C .053 .173 .2 .053 .6 .053 L .947 .053 M .807 .947 L .807 .053 / a mirrored D whose stem stands in from the ends of its arms
15EE / G M .243 .702 L .243 .305 M .058 .293 L .429 .293 / a small T upside down at the foot
15EF / G M .053 .947 L .053 .333 C .053 .133 .12 .033 .273 .033 C .44 .033 .52 .133 .52 .333 L .52 .947 M .52 .333 C .52 .133 .613 .033 .773 .033 C .933 .033 .993 .133 .993 .333 L .993 .947 / two cups side by side, like a round W
15F0 / G M .053 .053 L .053 .667 C .053 .867 .12 .967 .273 .967 C .44 .967 .52 .867 .52 .667 L .52 .053 M .52 .667 C .52 .867 .613 .967 .773 .967 C .933 .967 .993 .867 .993 .667 L .993 .053 / two arches side by side, like a round M
15F1 / G M .053 .947 L .533 .947 C .693 .947 .753 .88 .753 .733 C .753 .573 .693 .5 .52 .5 C .693 .5 .753 .413 .753 .267 C .753 .12 .693 .053 .533 .053 L .053 .053 M .053 .5 L .52 .5 / two bowls one above the other, open on the left, like 3
15F2 / G M .053 .947 L .533 .947 C .693 .947 .753 .88 .753 .733 C .753 .573 .693 .5 .52 .5 C .693 .5 .753 .413 .753 .267 C .753 .12 .693 .053 .533 .053 L .053 .053 M .053 .5 L .52 .5 M .373 .675+0.5 L .373 .325-0.5 / two bowls one above the other, open on the left, like 3, with a short stem crossing its bar
15F3 / G M .053 .947 L .533 .947 C .693 .947 .753 .88 .753 .733 C .753 .573 .693 .5 .52 .5 C .693 .5 .753 .413 .753 .267 C .753 .12 .693 .053 .533 .053 L .053 .053 M .053 .5 L .52 .5 F .493 .5 .484 .454 .458 .415 .419 .389 .373 .38 .327 .389 .289 .415 .263 .454 .253 .5 .263 .546 .289 .585 .327 .611 .373 .62 .419 .611 .458 .585 .484 .546 O .373 .5 .08-0.2 .08-0.2 / two bowls one above the other, open on the left, like 3, with a filled disc on its bar
15F4 / G M .753 .947 L .273 .947 C .113 .947 .053 .88 .053 .733 C .053 .573 .113 .5 .287 .5 C .113 .5 .053 .413 .053 .267 C .053 .12 .113 .053 .273 .053 L .753 .053 M .753 .5 L .287 .5 / two bowls one above the other, open on the right, like a round E
15F5 / G M .053 .947 L .053 .333 C .053 .133 .12 .033 .273 .033 C .44 .033 .52 .133 .52 .333 L .52 .947 M .52 .333 C .52 .133 .613 .033 .773 .033 C .933 .033 .993 .133 .993 .333 L .993 .947 M .053 .947 L .993 .947 / two cups side by side closed by a bar on top
15F6 / G M .053 .053 L .053 .667 C .053 .867 .12 .967 .273 .967 C .44 .967 .52 .867 .52 .667 L .52 .053 M .52 .667 C .52 .867 .613 .967 .773 .967 C .933 .967 .993 .867 .993 .667 L .993 .053 M .053 .053 L .993 .053 / two arches side by side closed by a bar at the foot
15F7 / G M .053 .947 L .607 .947 C .767 .947 .827 .88 .827 .733 C .827 .573 .767 .5 .593 .5 C .767 .5 .827 .413 .827 .267 C .827 .12 .767 .053 .607 .053 L .053 .053 Z M .053 .5 L .593 .5 / two bowls closed by a stem on the left, like B
15F8 / G M .053 .947 L .607 .947 C .767 .947 .827 .88 .827 .733 C .827 .573 .767 .5 .593 .5 C .767 .5 .827 .413 .827 .267 C .827 .12 .767 .053 .607 .053 L .053 .053 Z M .053 .5 L .593 .5 M .427 .662 L .427 .338 / two bowls closed by a stem on the left, like B, with a short stem crossing its bar
15F9 / G M .053 .947 L .607 .947 C .767 .947 .827 .88 .827 .733 C .827 .573 .767 .5 .593 .5 C .767 .5 .827 .413 .827 .267 C .827 .12 .767 .053 .607 .053 L .053 .053 Z M .053 .5 L .593 .5 F .56 .5 .551 .454 .525 .415 .486 .389 .44 .38 .394 .389 .355 .415 .329 .454 .32 .5 .329 .546 .355 .585 .394 .611 .44 .62 .486 .611 .525 .585 .551 .546 O .44 .5 .08-0.2 .08-0.2 / two bowls closed by a stem on the left, like B, with a filled disc on its bar
15FA / G M .827 .947 L .273 .947 C .113 .947 .053 .88 .053 .733 C .053 .573 .113 .5 .287 .5 C .113 .5 .053 .413 .053 .267 C .053 .12 .113 .053 .273 .053 L .827 .053 Z M .827 .5 L .287 .5 / two bowls closed by a stem on the right, like B mirrored
15FB / G M .053 .947 L .053 .333 C .053 .133 .12 .033 .273 .033 C .44 .033 .52 .133 .52 .333 L .52 .947 M .52 .333 C .52 .133 .613 .033 .773 .033 C .933 .033 .993 .133 .993 .333 L .993 .947 M .053 .94 L .52 .713 L .993 .94 / two cups side by side closed on top by a notch pointing down
15FC / G M .053 .053 L .053 .667 C .053 .867 .12 .967 .273 .967 C .44 .967 .52 .867 .52 .667 L .52 .053 M .52 .667 C .52 .867 .613 .967 .773 .967 C .933 .967 .993 .867 .993 .667 L .993 .053 M .053 .06 L .52 .287 L .993 .06 / two arches side by side closed at the foot by a notch pointing up
15FD / G M .073 .947 L .593 .947 C .753 .947 .813 .88 .813 .733 C .813 .573 .753 .5 .58 .5 C .753 .5 .813 .413 .813 .267 C .813 .12 .753 .053 .593 .053 L .073 .053 L .233 .5 Z M .053 .5 L .58 .5 / a B whose stem is notched inward
15FE / G M .073 .947 L .593 .947 C .753 .947 .813 .88 .813 .733 C .813 .573 .753 .5 .58 .5 C .753 .5 .813 .413 .813 .267 C .813 .12 .753 .053 .593 .053 L .073 .053 L .233 .5 Z M .053 .5 L .58 .5 M .473 .662 L .473 .338 / a B whose stem is notched inward, with a short stem crossing its bar
15FF / G M .073 .947 L .593 .947 C .753 .947 .813 .88 .813 .733 C .813 .573 .753 .5 .58 .5 C .753 .5 .813 .413 .813 .267 C .813 .12 .753 .053 .593 .053 L .073 .053 L .233 .5 Z M .053 .5 L .58 .5 F .58 .5 .571 .454 .545 .415 .506 .389 .46 .38 .414 .389 .375 .415 .349 .454 .34 .5 .349 .546 .375 .585 .414 .611 .46 .62 .506 .611 .545 .585 .571 .546 O .46 .5 .08-0.2 .08-0.2 / a B whose stem is notched inward, with a filled disc on its bar
1600 / G M .793 .947 L .273 .947 C .113 .947 .053 .88 .053 .733 C .053 .573 .113 .5 .287 .5 C .113 .5 .053 .413 .053 .267 C .053 .12 .113 .053 .273 .053 L .793 .053 L .633 .5 Z M .813 .5 L .287 .5 / a mirrored B whose stem is notched inward
1601 / G M .067 .707 L .26 .267 L .46 .707 / a small v at middle height
1602 / G M .053 .947 L .053 .4 C .053 .16 .16 .047 .427 .047 C .693 .047 .807 .16 .807 .387 / a cup with a tall left side and a short right side
1603 / G M .807 .053 L .807 .6 C .807 .84 .7 .953 .433 .953 C .167 .953 .053 .84 .053 .613 / an arch with a tall right side and a short left side
1604 / G M .053 .947 L .4 .947 C .72 .947 .853 .827 .853 .5 C .853 .173 .72 .053 .413 .053 / a bowl open on the left, its top arm longer
1605 / G M .053 .947 L .4 .947 C .72 .947 .853 .827 .853 .5 C .853 .173 .72 .053 .413 .053 M .407 .649 L .407 .351 / a bowl open on the left, its top arm longer, with a short stem inside
1606 / G M .053 .947 L .4 .947 C .72 .947 .853 .827 .853 .5 C .853 .173 .72 .053 .413 .053 D .387 .5 1.25 / a bowl open on the left, its top arm longer, with a dot inside
1607 / G M .853 .053 L .507 .053 C .187 .053 .053 .173 .053 .5 C .053 .827 .187 .947 .493 .947 / a bowl open on the right, its lower arm longer
1608 / G M .053 .947 L .053 .333 C .053 .133 .12 .033 .273 .033 C .44 .033 .52 .133 .52 .333 L .52 .5 M .52 .333 C .52 .133 .613 .033 .773 .033 C .933 .033 .993 .133 .993 .333 L .993 .5 / two cups side by side, only the left side tall
1609 / G M .993 .053 L .993 .667 C .993 .867 .927 .967 .773 .967 C .607 .967 .527 .867 .527 .667 L .527 .5 M .527 .667 C .527 .867 .433 .967 .273 .967 C .113 .967 .053 .867 .053 .667 L .053 .5 / two arches side by side, only the right side tall
160A / G M .053 .947 L .567 .947 C .727 .947 .787 .88 .787 .733 C .787 .573 .727 .5 .553 .5 C .727 .5 .787 .413 .787 .267 C .787 .12 .727 .053 .567 .053 L .32 .053 M .32 .5 L .553 .5 / two bowls open on the left, the top arm longest
160B / G M .053 .947 L .567 .947 C .727 .947 .787 .88 .787 .733 C .787 .573 .727 .5 .553 .5 C .727 .5 .787 .413 .787 .267 C .787 .12 .727 .053 .567 .053 L .32 .053 M .32 .5 L .553 .5 M .32 .662 L .32 .338 / two bowls open on the left, the top arm longest, with a short stem crossing its bar
160C / G M .053 .947 L .567 .947 C .727 .947 .787 .88 .787 .733 C .787 .573 .727 .5 .553 .5 C .727 .5 .787 .413 .787 .267 C .787 .12 .727 .053 .567 .053 L .32 .053 M .32 .5 L .553 .5 F .413 .5 .404 .454 .378 .415 .339 .389 .293 .38 .247 .389 .209 .415 .183 .454 .173 .5 .183 .546 .209 .585 .247 .611 .293 .62 .339 .611 .378 .585 .404 .546 O .293 .5 .08-0.2 .08-0.2 / two bowls open on the left, the top arm longest, with a filled disc on its bar
160D / G M .787 .053 L .273 .053 C .113 .053 .053 .12 .053 .267 C .053 .427 .113 .5 .287 .5 C .113 .5 .053 .587 .053 .733 C .053 .88 .113 .947 .273 .947 L .52 .947 M .52 .5 L .287 .5 / two bowls open on the right, the lower arm longest
160E / G M .053 .947 L .053 .433 C .053 .167 .213 .04 .52 .04 C .84 .04 .993 .213 .993 .493 C .993 .787 .867 .967 .64 .967 C .44 .967 .333 .853 .333 .693 C .333 .533 .427 .453 .573 .453 C .64 .453 .693 .467 .727 .487 / a tall left side that rounds the foot and curls inward from the right
160F / G M .993 .053 L .993 .567 C .993 .833 .833 .96 .527 .96 C .207 .96 .053 .787 .053 .507 C .053 .213 .18 .033 .407 .033 C .607 .033 .713 .147 .713 .307 C .713 .467 .62 .547 .473 .547 C .407 .547 .353 .533 .32 .513 / a tall right side that rounds the top and curls inward from the left
1610 / G M .06 .947 L .4 .947 C .747 .947 .9 .813 .9 .48 C .9 .187 .747 .04 .427 .04 C .173 .04 .053 .147 .053 .333 C .053 .52 .16 .613 .333 .613 C .447 .613 .52 .587 .573 .527 / a top arm that rounds the right side and curls inward from the left
1611 / G M .06 .947 L .4 .947 C .747 .947 .9 .813 .9 .48 C .9 .187 .747 .04 .427 .04 C .173 .04 .053 .147 .053 .333 C .053 .52 .16 .613 .333 .613 C .42 .613 .487 .58 .533 .52 M .533 .662 L .533 .345 / a top arm that rounds the right side and curls inward from the left, with a short stem at the end of its curl
1612 / G M .06 .947 L .4 .947 C .747 .947 .9 .813 .9 .48 C .9 .187 .747 .04 .427 .04 C .173 .04 .053 .147 .053 .333 C .053 .52 .16 .613 .333 .613 C .4 .613 .447 .587 .487 .533 F .613 .493 .604 .447 .578 .409 .539 .383 .493 .373 .447 .383 .409 .409 .383 .447 .373 .493 .383 .539 .409 .578 .447 .604 .493 .613 .539 .604 .578 .578 .604 .539 O .493 .493 .08-0.2 .08-0.2 / a top arm that rounds the right side and curls inward from the left, with a filled disc at the end of its curl
1613 / G M .887 .053 L .547 .053 C .2 .053 .047 .187 .047 .52 C .047 .813 .2 .96 .52 .96 C .773 .96 .893 .853 .893 .667 C .893 .48 .787 .387 .613 .387 C .5 .387 .427 .413 .373 .473 / a lower arm that rounds the left side and curls inward from the right
1614 / G M .058 .947 L .889 .947 M .893 .947 C .4 .92 .053 .8 .053 .413 C .053 .16 .2 .04 .493 .04 C .76 .04 .9 .133 .9 .333 C .9 .52 .787 .613 .613 .613 C .52 .613 .467 .593 .407 .56 / a bar on top, a round left side and a curl inward from the right
1615 / G M .065 .947 L .895 .947 M .06 .947 C .553 .92 .9 .8 .9 .413 C .9 .16 .753 .04 .46 .04 C .193 .04 .053 .133 .053 .333 C .053 .52 .167 .613 .34 .613 C .433 .613 .487 .593 .547 .56 / a bar on top, a round right side and a curl inward from the left
1616 / G M .065 .053 L .895 .053 M .06 .053 C .553 .08 .9 .2 .9 .587 C .9 .84 .753 .96 .46 .96 C .193 .96 .053 .867 .053 .667 C .053 .48 .167 .387 .34 .387 C .433 .387 .487 .407 .547 .44 / a bar at the foot, a round right side and a curl inward from the left
1617 / G M .053 .942 L .053 .058 M .053 .053 C .067 .6 .213 .967 .587 .967 C .88 .967 1.04 .787 1.04 .493 C 1.04 .187 .907 .04 .667 .04 C .467 .04 .367 .133 .367 .293 C .367 .467 .453 .54 .6 .54 C .653 .54 .693 .527 .727 .5 / a stem on the left, a large bowl from its foot over the top and round, curling inward
1618 / G M .053 .942 L .053 .058 M .053 .053 C .067 .6 .213 .967 .587 .967 C .88 .967 1.04 .787 1.04 .493 C 1.04 .187 .907 .04 .667 .04 C .467 .04 .367 .133 .367 .293 C .367 .467 .453 .54 .6 .54 C .66 .54 .7 .52 .733 .487 M .733 .642 L .733 .345 / a stem on the left, a large bowl from its foot over the top and round, curling inward, with a short stem at the end of its curl
1619 / G M .053 .942 L .053 .058 M .053 .053 C .067 .6 .213 .967 .587 .967 C .88 .967 1.04 .787 1.04 .493 C 1.04 .187 .907 .04 .667 .04 C .467 .04 .367 .133 .367 .293 C .367 .467 .453 .54 .6 .54 C .64 .54 .667 .52 .7 .493 F .813 .493 .805 .45 .78 .413 .743 .389 .7 .38 .657 .389 .62 .413 .595 .45 .587 .493 .595 .537 .62 .573 .657 .598 .7 .607 .743 .598 .78 .573 .805 .537 O .7 .493 .073-0.2 .073-0.2 / a stem on the left, a large bowl from its foot over the top and round, curling inward, with a filled disc at the end of its curl
161A / G M .053 .942 L .053 .058 M .053 .947 C .067 .4 .213 .033 .587 .033 C .88 .033 1.04 .213 1.04 .507 C 1.04 .813 .907 .96 .667 .96 C .467 .96 .367 .867 .367 .707 C .367 .533 .453 .46 .6 .46 C .653 .46 .693 .473 .727 .5 / a stem on the left, a large bowl from its top round the foot, curling inward
161B / G M 1.04 .942 L 1.04 .058 M 1.04 .947 C 1.027 .4 .88 .033 .507 .033 C .213 .033 .053 .213 .053 .507 C .053 .813 .187 .96 .427 .96 C .627 .96 .727 .867 .727 .707 C .727 .533 .64 .46 .493 .46 C .44 .46 .4 .473 .367 .5 / a stem on the right, a large bowl from its top round the foot, curling inward
161C / G M .053 .967 L .32 .793 M 1.047 .947 C .467 .933 .133 .773 .133 .4 C .133 .16 .293 .04 .573 .04 C .867 .04 1.047 .173 1.047 .387 C 1.047 .547 .96 .627 .8 .627 C .653 .627 .573 .547 .573 .44 C .573 .387 .587 .347 .613 .313 / a large curl with a slanting tick at the top left
161D / G M 1.047 .033 L .78 .207 M .053 .053 C .633 .067 .967 .227 .967 .6 C .967 .84 .807 .96 .527 .96 C .233 .96 .053 .827 .053 .613 C .053 .453 .14 .373 .3 .373 C .447 .373 .527 .453 .527 .56 C .527 .613 .513 .653 .487 .687 / a large curl with a slanting tick at the foot right
161E / G M .047 .987 L .227 .773 M .087 .053 C .107 .6 .293 .967 .667 .967 C .96 .967 1.113 .787 1.113 .493 C 1.113 .2 .987 .04 .72 .04 C .533 .04 .44 .133 .44 .293 C .44 .453 .533 .533 .667 .533 C .72 .533 .76 .52 .793 .493 / a large bowl curling inward, a slanting tick at the top left
161F / G M .047 .987 L .227 .773 M .087 .053 C .107 .6 .293 .967 .667 .967 C .96 .967 1.113 .787 1.113 .493 C 1.113 .2 .987 .04 .72 .04 C .533 .04 .44 .133 .44 .293 C .44 .453 .533 .533 .667 .533 C .72 .533 .76 .513 .793 .487 M .793 .642 L .793 .345 / a large bowl curling inward, a slanting tick at the top left, with a short stem at the end of its curl
1620 / G M .047 .987 L .227 .773 M .087 .053 C .107 .6 .293 .967 .667 .967 C .96 .967 1.113 .787 1.113 .493 C 1.113 .2 .987 .04 .72 .04 C .533 .04 .44 .133 .44 .293 C .44 .453 .533 .533 .667 .533 C .707 .533 .733 .52 .76 .493 F .873 .493 .865 .45 .84 .413 .803 .389 .76 .38 .717 .389 .68 .413 .655 .45 .647 .493 .655 .537 .68 .573 .717 .598 .76 .607 .803 .598 .84 .573 .865 .537 O .76 .493 .073-0.2 .073-0.2 / a large bowl curling inward, a slanting tick at the top left, with a filled disc at the end of its curl
1621 / G M 1.12 .013 L .94 .227 M 1.08 .947 C 1.06 .4 .873 .033 .5 .033 C .207 .033 .053 .213 .053 .507 C .053 .8 .18 .96 .447 .96 C .633 .96 .727 .867 .727 .707 C .727 .547 .633 .467 .5 .467 C .447 .467 .407 .48 .373 .507 / a large bowl curling inward, a slanting tick at the foot right
1622 / G M .058 .947 L .442 .947 M .447 .947 C .2 .92 .053 .76 .053 .427 C .053 .16 .2 .04 .48 .04 C .773 .04 .887 .16 .887 .44 L .887 .947 / a cup with a bar at its top left
1623 / G M .498 .053 L .882 .053 M .493 .053 C .74 .08 .887 .24 .887 .573 C .887 .84 .74 .96 .46 .96 C .167 .96 .053 .84 .053 .56 L .053 .053 / an arch with a bar at its foot right
1624 / G M .053 .942 L .053 .558 M .053 .553 C .093 .8 .253 .967 .52 .967 C .787 .967 .927 .813 .927 .5 C .927 .187 .773 .053 .48 .053 L .053 .053 / a bowl open on the left with a short stem at its top left
1625 / G M .053 .942 L .053 .558 M .053 .553 C .093 .8 .253 .967 .52 .967 C .787 .967 .927 .813 .927 .5 C .927 .187 .773 .053 .48 .053 L .053 .053 M .493 .629 L .493 .371 / a bowl open on the left with a short stem at its top left, with a short stem inside
1626 / G M .053 .942 L .053 .558 M .053 .553 C .093 .8 .253 .967 .52 .967 C .787 .967 .927 .813 .927 .5 C .927 .187 .773 .053 .48 .053 L .053 .053 D .5 .5 1.25 / a bowl open on the left with a short stem at its top left, with a dot inside
1627 / G M .927 .942 L .927 .558 M .927 .553 C .887 .8 .727 .967 .46 .967 C .193 .967 .053 .813 .053 .5 C .053 .187 .207 .053 .5 .053 L .927 .053 / a bowl open on the right with a short stem at its foot right
1628 / G M .498 .947 L .949 .947 M .953 1.035 L .953 .891+1.1 M .053 .947 L .053 .44 C .053 .16 .2 .04 .467 .04 C .747 .04 .887 .187 .887 .453 C .887 .733 .747 .907 .493 .947 / a cup with a tall left side, its right side ending in a bar with a tick
1629 / G M .498 .053 L .949 .053 M .953 .109-1.1 L .953 -.035 M .053 .053 L .053 .56 C .053 .84 .2 .96 .467 .96 C .747 .96 .887 .813 .887 .547 C .887 .267 .747 .093 .493 .053 / an arch with a tall left side, its right side ending in a bar with a tick
162A / G M .058 .947 L .195 .947 M .127 .942 L .127 .498 M .127 .493 C .173 .76 .333 .967 .6 .967 C .867 .967 1.007 .813 1.007 .5 C 1.007 .187 .853 .053 .56 .053 L .053 .053 / a bowl open on the left with a stem under a small bar at its top left
162B / G M .058 .947 L .195 .947 M .127 .942 L .127 .498 M .127 .493 C .173 .76 .333 .967 .6 .967 C .867 .967 1.007 .813 1.007 .5 C 1.007 .187 .853 .053 .56 .053 L .053 .053 M .573 .629 L .573 .371 / a bowl open on the left with a stem under a small bar at its top left, with a short stem inside
162C / G M .058 .947 L .195 .947 M .127 .942 L .127 .498 M .127 .493 C .173 .76 .333 .967 .6 .967 C .867 .967 1.007 .813 1.007 .5 C 1.007 .187 .853 .053 .56 .053 L .053 .053 D .573 .5 1.25 / a bowl open on the left with a stem under a small bar at its top left, with a dot inside
162D / G M .865 .947 L 1.002 .947 M .933 .942 L .933 .498 M .933 .493 C .887 .76 .727 .967 .46 .967 C .193 .967 .053 .813 .053 .5 C .053 .187 .207 .053 .5 .053 L 1.007 .053 / a bowl open on the right with a stem under a small bar at its top right
162E / G M .058 .947 L .342-0.2 .947 M .718+0.2 .947 L 1.002 .947 M .36 .947 C .16 .88 .06 .707 .06 .467 C .06 .173 .24 .04 .527 .04 C .827 .04 1 .173 1 .467 C 1 .707 .893 .88 .7 .947 / a ring open at the top with a bar at each end
162F / G M .058 .053 L .342-0.2 .053 M .718+0.2 .053 L 1.002 .053 M .36 .053 C .16 .12 .06 .293 .06 .533 C .06 .827 .24 .96 .527 .96 C .827 .96 1 .827 1 .533 C 1 .293 .893 .12 .7 .053 / a ring open at the foot with a bar at each end
1630 / G M .053 .942 L .053 .671 M .053 .329 L .053 .058 M .053 .667 C .133 .853 .28 .967 .493 .967 C .773 .967 .927 .787 .927 .5 C .927 .213 .773 .033 .493 .033 C .28 .033 .133 .147 .053 .333 / a ring open on the left with a short stem at each end
1631 / G M .053 .942 L .053 .671 M .053 .329 L .053 .058 M .053 .667 C .133 .853 .28 .967 .493 .967 C .773 .967 .927 .787 .927 .5 C .927 .213 .773 .033 .493 .033 C .28 .033 .133 .147 .053 .333 M .493 .629 L .493 .371 / a ring open on the left with a short stem at each end, with a short stem inside
1632 / G M .053 .942 L .053 .671 M .053 .329 L .053 .058 M .053 .667 C .133 .853 .28 .967 .493 .967 C .773 .967 .927 .787 .927 .5 C .927 .213 .773 .033 .493 .033 C .28 .033 .133 .147 .053 .333 D .493 .5 1.25 / a ring open on the left with a short stem at each end, with a dot inside
1633 / G M .927 .942 L .927 .671 M .927 .329 L .927 .058 M .927 .667 C .847 .853 .7 .967 .487 .967 C .207 .967 .053 .787 .053 .5 C .053 .213 .207 .033 .487 .033 C .7 .033 .847 .147 .927 .333 / a ring open on the right with a short stem at each end
1634 / G M .058 .947 L .342-0.2 .947 M .718+0.2 .947 L 1.082 .947 M 1.087 1.035 L 1.087 .878+1.1 M .36 .947 C .16 .88 .06 .707 .06 .467 C .06 .173 .24 .04 .527 .04 C .827 .04 1 .173 1 .467 C 1 .707 .893 .88 .7 .947 / a ring open at the top with a bar at each end, a tick on the right one
1635 / G M .798+0.2 .053 L 1.082 .053 M .058 .053 L .422-0.2 .053 M .053 .122-1.1 L .053 -.035 M .78 .053 C .98 .12 1.08 .293 1.08 .533 C 1.08 .827 .9 .96 .613 .96 C .313 .96 .14 .827 .14 .533 C .14 .293 .247 .12 .44 .053 / a ring open at the foot with a bar at each end, a tick on the left one
1636 / G M .058 .96 L .155-0.4 .96 M .113 .942 L .113 .645 M .113 .329 L .113 .058 M .113 .64 C .193 .84 .347 .967 .56 .967 C .84 .967 .987 .787 .987 .5 C .987 .213 .84 .033 .56 .033 C .347 .033 .193 .16 .113 .333 / a ring open on the left with a short stem at each end, a bar on the upper one
1637 / G M .058 .96 L .155-0.4 .96 M .113 .942 L .113 .645 M .113 .329 L .113 .058 M .113 .64 C .193 .84 .347 .967 .56 .967 C .84 .967 .987 .787 .987 .5 C .987 .213 .84 .033 .56 .033 C .347 .033 .193 .16 .113 .333 M .553 .629 L .553 .371 / a ring open on the left with a short stem at each end, a bar on the upper one, with a short stem inside
1638 / G M .058 .96 L .155-0.4 .96 M .113 .942 L .113 .645 M .113 .329 L .113 .058 M .113 .64 C .193 .84 .347 .967 .56 .967 C .84 .967 .987 .787 .987 .5 C .987 .213 .84 .033 .56 .033 C .347 .033 .193 .16 .113 .333 D .553 .5 1.25 / a ring open on the left with a short stem at each end, a bar on the upper one, with a dot inside
1639 / G M .885+0.4 .96 L .982 .96 M .927 .942 L .927 .645 M .927 .329 L .927 .058 M .927 .64 C .847 .84 .693 .967 .48 .967 C .2 .967 .053 .787 .053 .5 C .053 .213 .2 .033 .48 .033 C .693 .033 .847 .16 .927 .333 / a ring open on the right with a short stem at each end, a bar on the upper one
163A / G M .058 .947 L .462 .947 M .778 .947 L 1.189 .947 M 1.193 1.035 L 1.193 .878 M .467 .947 C .187 .867 .053 .693 .053 .4 C .053 .16 .16 .04 .333 .04 C .52 .04 .62 .16 .62 .36 C .62 .16 .72 .04 .907 .04 C 1.093 .04 1.193 .187 1.193 .413 C 1.193 .693 1.04 .867 .773 .947 / two cups with a bar at each end, a tick on the right one
163B / G M .058 .053 L .462 .053 M .778 .053 L 1.189 .053 M 1.193 .122 L 1.193 -.035 M .467 .053 C .187 .133 .053 .307 .053 .6 C .053 .84 .16 .96 .333 .96 C .52 .96 .62 .84 .62 .64 C .62 .84 .72 .96 .907 .96 C 1.093 .96 1.193 .813 1.193 .587 C 1.193 .307 1.04 .133 .773 .053 / two arches with a bar at each end, a tick on the right one
163C / G M .058 .96 L .155-0.4 .96 M .113 .942 L .113 .645 M .113 .329 L .113 .058 M .113 .64 C .213 .867 .373 .967 .64 .967 C .867 .967 .987 .893 .987 .733 C .987 .573 .893 .5 .727 .5 C .893 .5 .987 .413 .987 .28 C .987 .107 .867 .033 .64 .033 C .373 .033 .213 .147 .113 .333 / two bowls open on the left with a short stem at each end, a bar on the upper one
163D / G M .058 .96 L .155-0.4 .96 M .113 .942 L .113 .645 M .113 .329 L .113 .058 M .113 .64 C .213 .867 .373 .967 .64 .967 C .867 .967 .987 .893 .987 .733 C .987 .573 .893 .5 .727 .5 C .893 .5 .987 .413 .987 .28 C .987 .107 .867 .033 .64 .033 C .373 .033 .213 .147 .113 .333 M .46-0.4 .629 L .46-0.4 .371 / two bowls open on the left with a short stem at each end, a bar on the upper one, with a short stem inside
163E / G M .058 .96 L .155-0.4 .96 M .113 .942 L .113 .645 M .113 .329 L .113 .058 M .113 .64 C .213 .867 .373 .967 .64 .967 C .867 .967 .987 .893 .987 .733 C .987 .573 .893 .5 .727 .5 C .893 .5 .987 .413 .987 .28 C .987 .107 .867 .033 .64 .033 C .373 .033 .213 .147 .113 .333 D .46-0.4 .5 1.25 / two bowls open on the left with a short stem at each end, a bar on the upper one, with a dot inside
163F / G M .885+0.4 .96 L .982 .96 M .927 .942 L .927 .645 M .927 .329 L .927 .058 M .927 .64 C .827 .867 .667 .967 .4 .967 C .173 .967 .053 .893 .053 .733 C .053 .573 .147 .5 .313 .5 C .147 .5 .053 .413 .053 .28 C .053 .107 .173 .033 .4 .033 C .667 .033 .827 .147 .927 .333 / two bowls open on the right with a short stem at each end, a bar on the upper one
1640 / G M .04 .947 C .147 .947 .2 .893 .187 .8 C .173 .68 .073 .587 .073 .36 C .073 .147 .213 .04 .487 .04 C .773 .04 .907 .147 .907 .36 C .907 .587 .793 .68 .78 .8 C .773 .907 .84 .947 .933 .947 / a cup whose sides curl outward at the top
1641 / G M .04 .053 C .147 .053 .2 .107 .187 .2 C .173 .32 .073 .413 .073 .64 C .073 .853 .213 .96 .487 .96 C .773 .96 .907 .853 .907 .64 C .907 .413 .793 .32 .78 .2 C .773 .093 .84 .053 .933 .053 / an arch whose sides curl outward at the foot
1642 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .44 .967 .6 .967 C .84 .967 .92 .813 .92 .5 C .92 .187 .84 .033 .6 .033 C .44 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 / a bowl open on the left, its arms curling outward
1643 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .44 .967 .6 .967 C .84 .967 .92 .813 .92 .5 C .92 .187 .84 .033 .6 .033 C .44 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .5 .629 L .5 .371 / a bowl open on the left, its arms curling outward, with a short stem inside
1644 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .44 .967 .6 .967 C .84 .967 .92 .813 .92 .5 C .92 .187 .84 .033 .6 .033 C .44 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 D .507 .5 1.25 / a bowl open on the left, its arms curling outward, with a dot inside
1645 / G M .92 .953 C .92 .853 .84 .853 .747 .873 C .627 .907 .533 .967 .373 .967 C .133 .967 .053 .813 .053 .5 C .053 .187 .133 .033 .373 .033 C .533 .033 .627 .093 .747 .127 C .84 .147 .92 .147 .92 .047 / a bowl open on the right, its arms curling outward
1646 / G M .053 .713 L .36 .713 L .067 .293 L .373 .293 / a small z at middle height
1647 / G W .3 M .053 .747 L .533 .747 L .067 .26 L .547 .26 M .3 .829 L .3 .178 / a small z with a stem through it
1648 / G M .04 .947 C .147 .947 .2 .893 .187 .8 C .173 .68 .073 .587 .073 .36 C .073 .147 .213 .04 .487 .04 C .773 .04 .907 .147 .907 .36 C .907 .587 .793 .68 .78 .8 C .773 .907 .84 .947 .933 .947 M .365 .953 L .615 .953 M .487 .942 L .487 .671 / a curled cup with a small T hanging inside it
1649 / G M .04 .053 C .147 .053 .2 .107 .187 .2 C .173 .32 .073 .413 .073 .64 C .073 .853 .213 .96 .487 .96 C .773 .96 .907 .853 .907 .64 C .907 .413 .793 .32 .78 .2 C .773 .093 .84 .053 .933 .053 M .365 .047 L .615 .047 M .487 .329 L .487 .058 / a curled arch with a small T standing inside it
164A / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .44 .967 .6 .967 C .84 .967 .92 .813 .92 .5 C .92 .187 .84 .033 .6 .033 C .44 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .622 L .067 .378 M .067 .5 L .347 .5 / a curled bowl open on the left with a small T lying in its mouth
164B / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .44 .967 .6 .967 C .84 .967 .92 .813 .92 .5 C .92 .187 .84 .033 .6 .033 C .44 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .622 L .067 .378 M .067 .5 L .307 .5 M .613 .629 L .613 .371 / a curled bowl open on the left with a small T lying in its mouth, with a short stem inside
164C / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .44 .967 .6 .967 C .84 .967 .92 .813 .92 .5 C .92 .187 .84 .033 .6 .033 C .44 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .622 L .067 .378 M .067 .5 L .32 .5 D .627 .5 1.25 / a curled bowl open on the left with a small T lying in its mouth, with a dot inside
164D / G M .92 .953 C .92 .853 .84 .853 .747 .873 C .627 .907 .533 .967 .373 .967 C .133 .967 .053 .813 .053 .5 C .053 .187 .133 .033 .373 .033 C .533 .033 .627 .093 .747 .127 C .84 .147 .92 .147 .92 .047 M .907 .622 L .907 .378 M .907 .5 L .627 .5 / a curled bowl open on the right with a small T lying in its mouth
164E / G M .04 .947 C .147 .947 .2 .893 .187 .8 C .173 .68 .073 .587 .073 .32 C .073 .133 .147 .04 .3 .04 C .467 .04 .547 .133 .547 .333 L .547 .947 M .547 .333 C .547 .133 .64 .04 .8 .04 C .947 .04 1.027 .133 1.027 .32 C 1.027 .587 .913 .68 .9 .8 C .893 .893 .947 .947 1.053 .947 / two cups whose outer sides curl outward
164F / G M .04 .053 C .147 .053 .2 .107 .187 .2 C .173 .32 .073 .413 .073 .68 C .073 .867 .147 .96 .3 .96 C .467 .96 .547 .867 .547 .667 L .547 .053 M .547 .667 C .547 .867 .64 .96 .8 .96 C .947 .96 1.027 .867 1.027 .68 C 1.027 .413 .913 .32 .9 .2 C .893 .107 .947 .053 1.053 .053 / two arches whose outer sides curl outward
1650 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 / two bowls open on the left, their arms curling outward
1651 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .433 .662 L .433 .338 / two bowls open on the left, their arms curling outward, with a short stem crossing its bar
1652 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 F .533 .5 .524 .454 .498 .415 .459 .389 .413 .38 .367 .389 .329 .415 .303 .454 .293 .5 .303 .546 .329 .585 .367 .611 .413 .62 .459 .611 .498 .585 .524 .546 O .413 .5 .08-0.2 .08-0.2 / two bowls open on the left, their arms curling outward, with a filled disc on its bar
1653 / G M .853 .953 C .853 .853 .773 .853 .68 .873 C .56 .907 .493 .967 .32 .967 C .147 .967 .053 .88 .053 .733 C .053 .573 .147 .5 .347 .5 C .147 .5 .053 .413 .053 .267 C .053 .12 .147 .033 .32 .033 C .493 .033 .56 .093 .68 .127 C .773 .147 .853 .147 .853 .047 M .84 .5 L .347 .5 / two bowls open on the right, their arms curling outward
1654 / G M .04 .947 C .147 .947 .2 .893 .187 .8 C .173 .68 .073 .587 .073 .32 C .073 .133 .147 .04 .3 .04 C .467 .04 .547 .133 .547 .333 L .547 .947 M .547 .333 C .547 .133 .64 .04 .8 .04 C .947 .04 1.027 .133 1.027 .32 C 1.027 .587 .913 .68 .9 .8 C .893 .893 .947 .947 1.053 .947 M .173 .7 L .927 .7 / two curled cups with a bar across
1655 / G M .04 .053 C .147 .053 .2 .107 .187 .2 C .173 .32 .073 .413 .073 .68 C .073 .867 .147 .96 .3 .96 C .467 .96 .547 .867 .547 .667 L .547 .053 M .547 .667 C .547 .867 .64 .96 .8 .96 C .947 .96 1.027 .867 1.027 .68 C 1.027 .413 .913 .32 .9 .2 C .893 .107 .947 .053 1.053 .053 M .173 .3 L .927 .3 / two curled arches with a bar across
1656 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .267 .873 L .267 .127 / two curled bowls open on the left with a stem across
1657 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .267 .873 L .267 .127 M .533 .662 L .533 .338 / two curled bowls open on the left with a stem across, with a short stem crossing its bar
1658 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .267 .873 L .267 .127 F .647 .5 .638 .457 .613 .42 .577 .395 .533 .387 .49 .395 .453 .42 .429 .457 .42 .5 .429 .543 .453 .58 .49 .605 .533 .613 .577 .605 .613 .58 .638 .543 O .533 .5 .073-0.2 .073-0.2 / two curled bowls open on the left with a stem across, with a filled disc on its bar
1659 / G M .853 .953 C .853 .853 .773 .853 .68 .873 C .56 .907 .493 .967 .32 .967 C .147 .967 .053 .88 .053 .733 C .053 .573 .147 .5 .347 .5 C .147 .5 .053 .413 .053 .267 C .053 .12 .147 .033 .32 .033 C .493 .033 .56 .093 .68 .127 C .773 .147 .853 .147 .853 .047 M .84 .5 L .347 .5 M .64 .873 L .64 .127 / two curled bowls open on the right with a stem across
165A / G W .4 M .467 .713 L .16 .713 C .08 .713 .053 .68 .053 .627 C .053 .56 .087 .533 .16 .533 L .333 .533 C .413 .533 .453 .48 .453 .413 C .453 .333 .413 .293 .333 .293 L .053 .293 M .253 .795 L .253 .218 / a small s with a stem through it, like $
165B / G M .04 .947 C .147 .947 .2 .893 .187 .8 C .173 .68 .073 .587 .073 .32 C .073 .133 .147 .04 .3 .04 C .467 .04 .547 .133 .547 .333 L .547 .947 M .547 .333 C .547 .133 .64 .04 .8 .04 C .947 .04 1.027 .133 1.027 .32 C 1.027 .587 .913 .68 .9 .8 C .893 .893 .947 .947 1.053 .947 M .173 .7 L .927 .7 M .411 .953 L .682 .953 / two curled cups with a bar across and a bar at the top of the middle stem
165C / G M .04 .053 C .147 .053 .2 .107 .187 .2 C .173 .32 .073 .413 .073 .68 C .073 .867 .147 .96 .3 .96 C .467 .96 .547 .867 .547 .667 L .547 .053 M .547 .667 C .547 .867 .64 .96 .8 .96 C .947 .96 1.027 .867 1.027 .68 C 1.027 .413 .913 .32 .9 .2 C .893 .107 .947 .053 1.053 .053 M .173 .3 L .927 .3 M .411 .047 L .682 .047 / two curled arches with a bar across and a bar at the foot of the middle stem
165D / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .267 .873 L .267 .127 M .067 .635 L .067 .365 / two curled bowls open on the left with a stem across and a short stem at the middle arm
165E / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .267 .873 L .267 .127 M .067 .635 L .067 .365 M .533 .662 L .533 .338 / two curled bowls open on the left with a stem across and a short stem at the middle arm, with a short stem crossing its bar
165F / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .267 .873 L .267 .127 M .067 .635 L .067 .365 F .647 .5 .638 .457 .613 .42 .577 .395 .533 .387 .49 .395 .453 .42 .429 .457 .42 .5 .429 .543 .453 .58 .49 .605 .533 .613 .577 .605 .613 .58 .638 .543 O .533 .5 .073-0.2 .073-0.2 / two curled bowls open on the left with a stem across and a short stem at the middle arm, with a filled disc on its bar
1660 / G M .853 .953 C .853 .853 .773 .853 .68 .873 C .56 .907 .493 .967 .32 .967 C .147 .967 .053 .88 .053 .733 C .053 .573 .147 .5 .347 .5 C .147 .5 .053 .413 .053 .267 C .053 .12 .147 .033 .32 .033 C .493 .033 .56 .093 .68 .127 C .773 .147 .853 .147 .853 .047 M .84 .5 L .347 .5 M .64 .873 L .64 .127 M .84 .635 L .84 .365 / two curled bowls open on the right with a stem across and a short stem at the middle arm
1661 / G M .04 .947 C .147 .947 .2 .893 .187 .8 C .173 .68 .073 .587 .073 .32 C .073 .133 .147 .04 .3 .04 C .467 .04 .547 .133 .547 .333 L .547 .947 M .547 .333 C .547 .133 .64 .04 .8 .04 C .947 .04 1.027 .133 1.027 .32 C 1.027 .587 .913 .68 .9 .8 C .893 .893 .947 .947 1.053 .947 M .411 .953 L .682 .953 / two curled cups with a bar at the top of the middle stem
1662 / G M .04 .053 C .147 .053 .2 .107 .187 .2 C .173 .32 .073 .413 .073 .68 C .073 .867 .147 .96 .3 .96 C .467 .96 .547 .867 .547 .667 L .547 .053 M .547 .667 C .547 .867 .64 .96 .8 .96 C .947 .96 1.027 .867 1.027 .68 C 1.027 .413 .913 .32 .9 .2 C .893 .107 .947 .053 1.053 .053 M .411 .047 L .682 .047 / two curled arches with a bar at the foot of the middle stem
1663 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .067 .635 L .067 .365 / two curled bowls open on the left with a short stem at the middle arm
1664 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .067 .635 L .067 .365 M .467 .662 L .467 .338 / two curled bowls open on the left with a short stem at the middle arm, with a short stem crossing its bar
1665 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .067 .635 L .067 .365 F .58 .5 .571 .454 .545 .415 .506 .389 .46 .38 .414 .389 .375 .415 .349 .454 .34 .5 .349 .546 .375 .585 .414 .611 .46 .62 .506 .611 .545 .585 .571 .546 O .46 .5 .08-0.2 .08-0.2 / two curled bowls open on the left with a short stem at the middle arm, with a filled disc on its bar
1666 / G M .853 .953 C .853 .853 .773 .853 .68 .873 C .56 .907 .493 .967 .32 .967 C .147 .967 .053 .88 .053 .733 C .053 .573 .147 .5 .347 .5 C .147 .5 .053 .413 .053 .267 C .053 .12 .147 .033 .32 .033 C .493 .033 .56 .093 .68 .127 C .773 .147 .853 .147 .853 .047 M .84 .5 L .347 .5 M .84 .635 L .84 .365 / two curled bowls open on the right with a short stem at the middle arm
1667 / G M .04 .947 C .147 .947 .2 .893 .187 .8 C .173 .68 .073 .587 .073 .32 C .073 .133 .147 .04 .3 .04 C .467 .04 .547 .133 .547 .333 L .547 .947 M .547 .333 C .547 .133 .64 .04 .8 .04 C .947 .04 1.027 .133 1.027 .32 C 1.027 .587 .913 .68 .9 .8 C .893 .893 .947 .947 1.053 .947 M .411 .953 L .682 .953 M .22 .827 L .547 .627 L .873 .827 / two curled cups with a notch pointing down and a bar on the middle stem
1668 / G M .04 .053 C .147 .053 .2 .107 .187 .2 C .173 .32 .073 .413 .073 .68 C .073 .867 .147 .96 .3 .96 C .467 .96 .547 .867 .547 .667 L .547 .053 M .547 .667 C .547 .867 .64 .96 .8 .96 C .947 .96 1.027 .867 1.027 .68 C 1.027 .413 .913 .32 .9 .2 C .893 .107 .947 .053 1.053 .053 M .411 .047 L .682 .047 M .22 .173 L .547 .373 L .873 .173 / two curled arches with a notch pointing up and a bar on the middle stem
1669 / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .067 .635 L .067 .365 M .227 .867 L .373 .5 L .227 .133 / two curled bowls open on the left with a notch and a short stem at the middle arm
166A / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .067 .635 L .067 .365 M .227 .867 L .373 .5 L .227 .133 M .56 .662 L .56 .338 / two curled bowls open on the left with a notch and a short stem at the middle arm, with a short stem crossing its bar
166B / G M .053 .953 C .053 .853 .133 .853 .227 .873 C .347 .907 .413 .967 .587 .967 C .76 .967 .853 .88 .853 .733 C .853 .573 .76 .5 .56 .5 C .76 .5 .853 .413 .853 .267 C .853 .12 .76 .033 .587 .033 C .413 .033 .347 .093 .227 .127 C .133 .147 .053 .147 .053 .047 M .067 .5 L .56 .5 M .067 .635 L .067 .365 M .227 .867 L .373 .5 L .227 .133 F .667 .5 .658 .457 .633 .42 .597 .395 .553 .387 .51 .395 .473 .42 .449 .457 .44 .5 .449 .543 .473 .58 .51 .605 .553 .613 .597 .605 .633 .58 .658 .543 O .553 .5 .073-0.2 .073-0.2 / two curled bowls open on the left with a notch and a short stem at the middle arm, with a filled disc on its bar
166C / G M .853 .953 C .853 .853 .773 .853 .68 .873 C .56 .907 .493 .967 .32 .967 C .147 .967 .053 .88 .053 .733 C .053 .573 .147 .5 .347 .5 C .147 .5 .053 .413 .053 .267 C .053 .12 .147 .033 .32 .033 C .493 .033 .56 .093 .68 .127 C .773 .147 .853 .147 .853 .047 M .84 .5 L .347 .5 M .84 .635 L .84 .365 M .68 .867 L .533 .5 L .68 .133 / two curled bowls open on the right with a notch and a short stem at the middle arm
166D / G M .067 .947 L .64 .053 M .64 .947 L .067 .053 / a tall X, a sign put after a topic
166E / G M .06 .36 L .353 .053 M .353 .36 L .06 .053 / a small x on the line, a full stop
166F / G M .3 .947 L .213 .947 C .093 .947 .053 .9 .053 .827 C .053 .747 .093 .707 .213 .707 L .3 .707 L .3 .533 O .773+0.6 .66 .27 .307 M 1.047+0.6 .66 L 1.047+0.6 .053 / a small raised bowl over a short stem, then a ring at the top left of a stem, like q raised
1670 / G O .163 .86 .117 .113 M .16 .747 L .4 .747 L .4 .667 C .4 .56 .44 .507 .52 .507 C .6 .507 .633 .56 .633 .64 M .84+1.7 .627 L .84+1.7 .68 C .84+1.7 .867 .947+1.7 .967 1.133+1.7 .967 C 1.333+1.7 .967 1.44+1.7 .853 1.44+1.7 .6 L 1.44+1.7 .053 / a small ring on a stepped bar, then a tall hook: a stem on the right with an arch to the left at the top
1671 / G O .163 .86 .117 .113 O .547 .86 .117 .113 M .16 .747 L .787 .747 L .787 .667 C .787 .56 .827 .507 .907 .507 C .987 .507 1.02 .56 1.02 .64 M 1.88+1.7 .627 L 1.88+1.7 .68 C 1.88+1.7 .867 1.773+1.7 .967 1.587+1.7 .967 C 1.387+1.7 .967 1.28+1.7 .853 1.28+1.7 .6 L 1.28+1.7 .053 / two small rings on a stepped bar, then a stem on the left with an arch to the right at the top
1672 / G O .163 .86 .117 .113 O .547 .86 .117 .113 M .16 .747 L .787 .747 L .787 .667 C .787 .56 .827 .507 .907 .507 C .987 .507 1.02 .56 1.02 .64 M 1.88+1.7 .627 L 1.88+1.7 .68 C 1.88+1.7 .867 1.773+1.7 .967 1.587+1.7 .967 C 1.387+1.7 .967 1.28+1.7 .853 1.28+1.7 .6 L 1.28+1.7 .053 D 1.587 1.207+0.7 1.25 / two small rings on a stepped bar, then a stem on the left with an arch to the right at the top, with a dot above
1673 / G O .163 .86 .117 .113 O .547 .86 .117 .113 M .16 .747 L .787 .747 L .787 .667 C .787 .56 .827 .507 .907 .507 C .987 .507 1.02 .56 1.02 .64 M .907+1.7 .32-1.7 L .907+1.7 .3-1.4 C .907+1.7 .133 1.013+1.7 .033 1.2+1.7 .033 C 1.4+1.7 .033 1.507+1.7 .147 1.507+1.7 .4 L 1.507+1.7 .947 / two small rings on a stepped bar, then a stem on the right with a hook to the left at the foot, like J
1674 / G O .163 .86 .117 .113 O .547 .86 .117 .113 M .16 .747 L .787 .747 L .787 .667 C .787 .56 .827 .507 .907 .507 C .987 .507 1.02 .56 1.02 .64 M .907+1.7 .32-1.7 L .907+1.7 .3-1.4 C .907+1.7 .133 1.013+1.7 .033 1.2+1.7 .033 C 1.4+1.7 .033 1.507+1.7 .147 1.507+1.7 .4 L 1.507+1.7 .947 D 1.507 1.187+0.7 1.25 / two small rings on a stepped bar, then a stem on the right with a hook to the left at the foot, like J, with a dot above
1675 / G O .163 .86 .117 .113 O .547 .86 .117 .113 M .16 .747 L .787 .747 L .787 .667 C .787 .56 .827 .507 .907 .507 C .987 .507 1.02 .56 1.02 .64 M 1.88+1.7 .373 L 1.88+1.7 .32 C 1.88+1.7 .133 1.773+1.7 .033 1.587+1.7 .033 C 1.387+1.7 .033 1.28+1.7 .147 1.28+1.7 .4 L 1.28+1.7 .947 / two small rings on a stepped bar, then a stem on the left with a hook to the right at the foot
1676 / G O .163 .86 .117 .113 O .547 .86 .117 .113 M .16 .747 L .787 .747 L .787 .667 C .787 .56 .827 .507 .907 .507 C .987 .507 1.02 .56 1.02 .64 M 1.88+1.7 .373 L 1.88+1.7 .32 C 1.88+1.7 .133 1.773+1.7 .033 1.587+1.7 .033 C 1.387+1.7 .033 1.28+1.7 .147 1.28+1.7 .4 L 1.28+1.7 .947 D 1.28 1.187+0.7 1.25 / two small rings on a stepped bar, then a stem on the left with a hook to the right at the foot, with a dot above
1677 / G M .52 .953 L .08 .42 L .593 .42 L .593 .053 M .231 .193 L .669 .193 D .813+0.6 .5 1.25 / a slant down to the left, a bar to the right and a short stem crossed by a bar, with a dot after it
1678 / G M .207 .953 L .647 .42 L .133 .42 L .133 .053 M .058 .193 L .495 .193 D .92+0.6 .5 1.25 / a slant down to the right, a bar to the left and a short stem crossed by a bar, with a dot after it
1679 / G M .207 .953 L .647 .42 L .133 .42 L .133 .053 M .058 .193 L .495 .193 D .2 1.213+0.7 1.25 D .92+0.6 .5 1.25 / a slant down to the right, a bar to the left and a short stem crossed by a bar, with a dot above and a dot after it
167A / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 M .231 .807 L .669 .807 D .813+0.6 .5 1.25 / a short stem crossed by a bar, then a bar to the left and a slant down to the right, with a dot after it
167B / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 M .231 .807 L .669 .807 D .593 1.187+0.7 1.25 D .813+0.6 .5 1.25 / a short stem crossed by a bar, then a bar to the left and a slant down to the right, with a dot above and a dot after it
167C / G M .207 .047 L .647 .58 L .133 .58 L .133 .947 M .058 .807 L .495 .807 D .913+0.6 .5 1.25 / a short stem crossed by a bar, then a bar to the right and a slant down to the left, with a dot after it
167D / G M .207 .047 L .647 .58 L .133 .58 L .133 .947 M .058 .807 L .495 .807 D .133 1.187+0.7 1.25 D .913+0.6 .5 1.25 / a short stem crossed by a bar, then a bar to the right and a slant down to the left, with a dot above and a dot after it
167E / G M .058 .833+0.4 L .455 .833+0.4 M .058 .633-0.4 L .455 .633-0.4 M .257 .942 L .257 .525 / two short bars crossed by a short stem, raised
167F / G M .058 .833+0.4 L .455 .833+0.4 M .058 .633-0.4 L .455 .633-0.4 / two short bars, raised
18B0 / G M .053 .92 L .793 .5 L .053 .08 Z O .08 1.233+1.3 .087+0.4 .087+0.4 / a triangle pointing right, with a small ring above
18B1 / G M .82 .92 L .08 .5 L .82 .08 Z O .793 1.24+1.3 .087+0.4 .087+0.4 / a triangle pointing left, with a small ring above
18B2 / G M .82 .92 L .08 .5 L .82 .08 Z O .427 1.2+1.3 .087+0.4 .087+0.4 D .807 1.2+0.7 1.25 / a triangle pointing left, with a small ring and a dot above
18B3 / G M .82 .92 L .08 .5 L .82 .08 Z O .793 1.24+1.3 .087+0.4 .087+0.4 D -.18-0.6 .5 1.25 / a triangle pointing left, with a small ring above and a dot before it
18B4 / G M .047 .927 L .8 .5 L .047 .073 O .08 1.227+1.3 .087+0.4 .087+0.4 / an open wedge pointing right, with a small ring above
18B5 / G M .827 .927 L .073 .5 L .827 .073 O .793 1.227+1.3 .087+0.4 .087+0.4 / an open wedge pointing left, with a small ring above
18B6 / G M .047 .927 L .8 .5 L .047 .073 O .08 1.227+1.3 .087+0.4 .087+0.4 D -.073-0.6 .5 1.25 / an open wedge pointing right, with a small ring above and a dot before it
18B7 / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 O .547 1.227+1.3 .087+0.4 .087+0.4 / a bowl open on the right, like C, with a small ring above
18B8 / G O .327 .34 .27 .307 M .053 .34 L .053 .947 O .053 1.227+1.3 .087+0.4 .087+0.4 / a ring at the foot right of a stem, like b, with a small ring above
18B9 / G O .327 .34 .27 .307 M .053 .34 L .053 .947 O .053 1.227+1.3 .087+0.4 .087+0.4 D -.16-0.6 .5 1.25 / a ring at the foot right of a stem, like b, with a small ring above and a dot before it
18BA / G M .607 .053 L .047 .053 L .047 .947 O .053 1.227+1.3 .087+0.4 .087+0.4 / a square corner at the foot left, like L, with a small ring above
18BB / G M .053 .053 L .76 .053 O .76 .36 .303 .307 O .76 .947+1.3 .087+0.4 .087+0.4 / a ring standing on a long bar that runs left, with a small ring above
18BC / G M 1.06 .053 L .353 .053 O .353 .36 .303 .307 O .353 .947+1.3 .087+0.4 .087+0.4 / a ring standing on a long bar that runs right, with a small ring above
18BD / G M 1.033 .053 L .34 .053 C .133 .053 .053 .16 .053 .353 C .053 .553 .133 .653 .34 .653 L .433 .653 O .34 .933+1.3 .087+0.4 .087+0.4 / a bowl open on the right, its lower arm long, with a small ring above
18BE / G M .053 .053 C .053 .367 .2 .587 .493 .587 L .573 .587 L .573 .947 O .573 1.227+1.3 .087+0.4 .087+0.4 / a short stem at the top right that steps into a curve down to the left, with a small ring above
18BF / G M .573 .053 C .573 .367 .427 .587 .133 .587 L .053 .587 L .053 .947 O .053 1.227+1.3 .087+0.4 .087+0.4 / a short stem at the top left that steps into a curve down to the right, with a small ring above
18C0 / G M .2 .053 C .093 .133 .053 .227 .053 .333 C .053 .467 .133 .547 .267 .547 C .52 .547 .693 .04 .953 .04 C 1.08 .04 1.16 .133 1.16 .28 C 1.16 .4 1.093 .493 1 .567 O .6 .96+1.3 .087+0.4 .087+0.4 / a wide wave lying on its side, like S turned, with a small ring above
18C1 / G M 1.007 .053 C 1.113 .133 1.153 .227 1.153 .333 C 1.153 .467 1.073 .547 .94 .547 C .687 .547 .513 .04 .253 .04 C .127 .04 .047 .133 .047 .28 C .047 .4 .113 .493 .207 .567 O .6 .96+1.3 .087+0.4 .087+0.4 / a wide wave lying on its side, like S, with a small ring above
18C2 / G M .2 .053 C .093 .133 .053 .227 .053 .333 C .053 .467 .133 .547 .267 .547 C .52 .547 .693 .04 .953 .04 C 1.08 .04 1.16 .133 1.16 .28 C 1.16 .4 1.093 .493 1 .567 O .6 .96+1.3 .087+0.4 .087+0.4 D -.16-0.6 .5 1.25 / a wide wave lying on its side, like S turned, with a small ring above and a dot before it
18C3 / G M .52 .047 L .08 .58 L .593 .58 L .593 .947 O .593 1.227+1.3 .087+0.4 .087+0.4 / a short stem, a bar to the left and a slant down to the right, with a small ring above
18C4 / G M .127 .047 L .567 .58 L .053 .58 L .053 .947 O .053 1.227+1.3 .087+0.4 .087+0.4 / a short stem, a bar to the right and a slant down to the left, with a small ring above
18C5 / G M .593 .947 L .3 .947 C .127 .947 .047 .853 .047 .68 C .047 .5 .127 .407 .3 .407 L .593 .407 L .593 .053 O .413 1.227+1.3 .087+0.4 .087+0.4 / a bowl open on the right over a short stem, with a small ring above
18C6 / G M 1.06 .653 L .353 .653 O .353 .347 .303 .303 D -.167-0.6 .5 1.25 / a ring hanging from a long bar that runs right, with a dot before it
18C7 / G M 1.06 .653 L .353 .653 O .353 .347 .303 .303 D 1.28+0.6 .5 1.25 / a ring hanging from a long bar that runs right, with a dot after it
18C8 / G M 1.06 .653 L .353 .653 O .353 .347 .303 .303 D .413 .893+0.7 1.25 D -.167-0.6 .5 1.25 / a ring hanging from a long bar that runs right, with a dot above and a dot before it
18C9 / G M 1.06 .653 L .353 .653 O .353 .347 .303 .303 D .413 .893+0.7 1.25 D 1.28+0.6 .5 1.25 / a ring hanging from a long bar that runs right, with a dot above and a dot after it
18CA / G M .053 .053 L .76 .053 O .76 .36 .303 .307 D .24-0.6 .5 1.25 / a ring standing on a long bar that runs left, with a dot before it
18CB / G M .053 .053 L .76 .053 O .76 .36 .303 .307 D 1.28+0.6 .5 1.25 / a ring standing on a long bar that runs left, with a dot after it
18CC / G M .053 .053 L .76 .053 O .76 .36 .303 .307 D .76 .907+0.7 1.25 D .24-0.6 .5 1.25 / a ring standing on a long bar that runs left, with a dot above and a dot before it
18CD / G M .053 .053 L .76 .053 O .76 .36 .303 .307 D .76 .907+0.7 1.25 D 1.28+0.6 .5 1.25 / a ring standing on a long bar that runs left, with a dot above and a dot after it
18CE / G M 1.047 .653 L 1.047 .347 C 1.047 .147 .94 .04 .733 .04 C .513 .04 .413 .147 .413 .347 L .413 .653 L .053 .653 D -.16-0.6 .5 1.25 / a cup with a bar at its left rim, with a dot before it
18CF / G M .053 .053 L .053 .36 C .053 .56 .16 .667 .367 .667 C .587 .667 .687 .56 .687 .36 L .687 .053 L 1.047 .053 D -.16-0.6 .5 1.25 / an arch with a bar at its right foot, with a dot before it
18D0 / G M .053 .053 L .053 .36 C .053 .56 .16 .667 .367 .667 C .587 .667 .687 .56 .687 .36 L .687 .053 L 1.047 .053 D .367 .907+0.7 1.25 D -.16-0.6 .5 1.25 / an arch with a bar at its right foot, with a dot above and a dot before it
18D1 / G M .053 .947 L .347 .947 C .52 .947 .6 .853 .6 .68 C .6 .5 .52 .407 .347 .407 L .053 .407 L .053 .053 D -.16-0.6 .5 1.25 / a bowl open on the left over a short stem, with a dot before it
18D2 / G M .053 .947 L .347 .947 C .52 .947 .6 .853 .6 .68 C .6 .5 .52 .407 .347 .407 L .053 .407 L .053 .053 D .24 1.187+0.7 1.25 D -.16-0.6 .5 1.25 / a bowl open on the left over a short stem, with a dot above and a dot before it
18D3 / G M .593 .947 L .3 .947 C .127 .947 .047 .853 .047 .68 C .047 .5 .127 .407 .3 .407 L .593 .407 L .593 .053 D -.167-0.6 .5 1.25 / a bowl open on the right over a short stem, with a dot before it
18D4 / G M .067 .533 L .253 .947 L .44 .533 / a small wedge pointing up, raised
18D5 / G M .053 .533 L .053 .76 C .053 .893 .12 .96 .24 .96 C .36 .96 .42 .893 .42 .76 L .42 .533 / a small arch, raised
18D6 / G M .053 .942 L .053 .538 O .207 .813 .153 .147 / a small p, raised
18D7 / G M .053 .533 L .053 .8 C .053 .907 .107 .96 .193 .96 C .28 .96 .333 .92 .333 .8 / a small hook like r, raised
18D8 / G M .333 .947 L .053 .947 L .053 .533 / a small square corner, raised
18D9 / G M .22 .947 L .667 .947 O .22 .76 .17 .187 / a small ring under a bar that runs right, raised
18DA / G M .333 .947 C .333 .787 .24 .713 .08 .713 L .053 .713 L .053 .533 / a small curve into a short stem, raised
18DB / G M .547 .84 C .547 .92 .507 .96 .427 .96 C .333 .96 .293 .907 .293 .813 L .293 .653 C .293 .56 .253 .507 .173 .507 C .093 .507 .053 .56 .053 .64 / a small upright wave, raised
18DC / G M .073 .527 L .3 .953 L .533 .527 Z D -.047-0.5 .793 1.25 / a small triangle pointing up, raised, with a dot before it
18DD / G M .073 .527 L .3 .953 L .533 .527 Z D .647+0.5 .793 1.25 / a small triangle pointing up, raised, with a dot after it
18DE / G O .127 1.24+0.4 .087+0.4 .087+0.4 / a small ring above the letters
18DF / G D .08 1.213 1.3 / a dot above the letters
18E0 / G M 1.047 .653 L 1.047 .347 C 1.047 .147 .94 .04 .733 .04 C .513 .04 .413 .147 .413 .347 L .413 .653 L .053 .653 D 1.267+0.6 .5 1.25 / a cup with a bar at its left rim, with a dot after it
18E1 / G M .053 .053 L .347 .053 C .52 .053 .6 .147 .6 .32 C .6 .5 .52 .593 .347 .593 L .053 .593 L .053 .947 D .053 1.187+0.7 1.25 / a short stem over a bowl open on the left, with a dot above
18E2 / G M .593 .053 L .3 .053 C .127 .053 .047 .147 .047 .32 C .047 .5 .127 .593 .3 .593 L .593 .593 L .593 .947 D .593 1.187+0.7 1.25 / a short stem over a bowl open on the right, with a dot above
18E3 / G O .273 .753 .22 .213 M .053 .753 L .053 .427 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .44 L .82 .947 D 1.04+0.6 .5 1.25 / a U with a ring at the top left, with a dot after it
18E4 / G M .607 .947 L .393 .947 C .153 .947 .053 .827 .053 .48 C .053 .16 .207 .053 .5 .053 L .793 .053 M .607 .947 C .753 .947 .82 .88 .82 .747 C .82 .613 .74 .547 .607 .547 C .46 .547 .393 .627 .393 .8 L .393 .947 D 1.013+0.6 .5 1.25 / a bowl open on the right with a ring at the top, with a dot after it
18E5 / G M .053 .947 L .053 .467 C .053 .167 .173 .047 .44 .047 C .707 .047 .82 .167 .82 .467 L .82 .947 M .437 .942 L .437 .558 D 1.04+0.6 .5 1.25 / a U with a short stem hanging inside it, with a dot after it
18E6 / G M .053 .947 L .28 .947 C .6 .947 .733 .827 .733 .5 C .733 .173 .6 .053 .28 .053 L .053 .053 M .058 .5 L .382 .5 D .307 1.187+0.7 1.25 / a bowl open on the left with a bar inside it, with a dot above
18E7 / G M .733 .947 L .507 .947 C .187 .947 .053 .827 .053 .5 C .053 .173 .187 .053 .507 .053 L .733 .053 M .405 .5 L .729 .5 D .48 1.187+0.7 1.25 / a bowl open on the right with a bar inside it, with a dot above
18E8 / G O .32 .66 .27 .307 M .593 .66 L .593 .053 M .307 .353 L .113 .053 D .813+0.6 .5 1.25 / an R mirrored, with a dot after it
18E9 / G O .32 .34 .27 .307 M .593 .34 L .593 .947 M .307 .647 L .113 .947 D .4 1.187+0.7 1.25 / an R turned upside down, with a dot above
18EA / G M .593 .053 L .593 .653 C .593 .867 .507 .967 .32 .967 C .133 .967 .053 .853 .053 .68 C .053 .52 .12 .44 .24 .44 C .347 .44 .4 .507 .413 .647 D .813+0.6 .5 1.25 / a stem with an open curl at the top left, with a dot after it
18EB / G M .593 .947 L .593 .347 C .593 .133 .507 .033 .32 .033 C .133 .033 .053 .147 .053 .32 C .053 .48 .12 .56 .24 .56 C .347 .56 .4 .493 .413 .353 D .593 1.187+0.7 1.25 / a stem with an open curl at the foot left, with a dot above
18EC / G M .107 .553 C .067 .467 .053 .387 .053 .307 C .053 .133 .133 .033 .293 .033 C .56 .033 .667 .4 .787 .92 M .82 .942 L .82 .058 D .813 1.187+0.7 1.25 / a stem on the right, a cup at its left that rises to the top of the stem, with a dot above
18ED / G M .053 .947 L .053 .333 C .053 .133 .12 .033 .273 .033 C .44 .033 .52 .133 .52 .333 L .52 .947 M .52 .333 C .52 .133 .613 .033 .773 .033 C .933 .033 .993 .133 .993 .333 L .993 .947 D 1.213+0.6 .5 1.25 / two cups side by side, like a round W, with a dot after it
18EE / G M .053 .947 L .533 .947 C .693 .947 .753 .88 .753 .733 C .753 .573 .693 .5 .52 .5 C .693 .5 .753 .413 .753 .267 C .753 .12 .693 .053 .533 .053 L .053 .053 M .053 .5 L .52 .5 D .4 1.187+0.7 1.25 / two bowls one above the other, open on the left, like 3, with a dot above
18EF / G M .753 .947 L .273 .947 C .113 .947 .053 .88 .053 .733 C .053 .573 .113 .5 .287 .5 C .113 .5 .053 .413 .053 .267 C .053 .12 .113 .053 .273 .053 L .753 .053 M .753 .5 L .287 .5 D .407 1.187+0.7 1.25 / two bowls one above the other, open on the right, like a round E, with a dot above
18F0 / G M .753 .947 L .273 .947 C .113 .947 .053 .88 .053 .733 C .053 .573 .113 .5 .287 .5 C .113 .5 .053 .413 .053 .267 C .053 .12 .113 .053 .273 .053 L .753 .053 M .753 .5 L .287 .5 D .973+0.6 .5 1.25 / two bowls one above the other, open on the right, like a round E, with a dot after it
18F1 / G M .065 .947 L .895 .947 M .06 .947 C .553 .92 .9 .8 .9 .413 C .9 .16 .753 .04 .46 .04 C .193 .04 .053 .133 .053 .333 C .053 .52 .167 .613 .34 .613 C .433 .613 .487 .593 .547 .56 D .467 1.187+0.7 1.25 / a bar on top, a round right side and a curl inward from the left, with a dot above
18F2 / G M 1.04 .942 L 1.04 .058 M 1.04 .947 C 1.027 .4 .88 .033 .507 .033 C .213 .033 .053 .213 .053 .507 C .053 .813 .187 .96 .427 .96 C .627 .96 .727 .867 .727 .707 C .727 .533 .64 .46 .493 .46 C .44 .46 .4 .473 .367 .5 D 1.26+0.6 .5 1.25 / a stem on the right, a large bowl from its top round the foot, curling inward, with a dot after it
18F3 / G M .053 .942 L .053 .538 / a short stem, raised
18F4 / G M .053 .942 L .053 .538 M .053 .76 C .067 .907 .133 .953 .24 .94 / a small r, raised
18F5 / G M .427 .713 L .187 .713 C .087 .713 .053 .68 .053 .613 C .053 .533 .093 .507 .187 .507 L .32 .507 C .413 .507 .453 .467 .453 .393 C .453 .32 .413 .293 .32 .293 L .053 .293 / a small s with straight ends at middle height
11AB0 / G M .133 .053 L .133 .413 L .213 .413 C .507 .413 .653 .633 .653 .947 M .058 .187 L .502 .187 / a curve from the top right down into a short stem at the foot left crossed by a bar
11AB1 / G M .133 .053 L .133 .413 L .213 .413 C .507 .413 .653 .633 .653 .947 M .058 .187 L .502 .187 D .653 1.187+0.7 1.25 / a curve from the top right down into a short stem at the foot left crossed by a bar, with a dot above
11AB2 / G M .573 .947 L .573 .587 L .493 .587 C .2 .587 .053 .367 .053 .053 M .205 .813 L .649 .813 / a short stem crossed by a bar that steps into a curve down to the left
11AB3 / G M .573 .947 L .573 .587 L .493 .587 C .2 .587 .053 .367 .053 .053 M .205 .813 L .649 .813 D .573 1.187+0.7 1.25 / a short stem crossed by a bar that steps into a curve down to the left, with a dot above
11AB4 / G M .133 .947 L .133 .587 L .213 .587 C .507 .587 .653 .367 .653 .053 M .058 .813 L .502 .813 / a short stem crossed by a bar that steps into a curve down to the right
11AB5 / G M .133 .947 L .133 .587 L .213 .587 C .507 .587 .653 .367 .653 .053 M .058 .813 L .502 .813 D .133 1.187+0.7 1.25 / a short stem crossed by a bar that steps into a curve down to the right, with a dot above
11AB6 / G M .053 .053 L .053 .413 L .133 .413 C .427 .413 .573 .633 .573 .94 L .807 .72 / a curve down into a short stem at the foot left, a tick at the top right
11AB7 / G M .053 .053 L .053 .413 L .133 .413 C .427 .413 .573 .633 .573 .94 L .807 .72 D .573 1.24+0.7 1.25 / a curve down into a short stem at the foot left, a tick at the top right, with a dot above
11AB8 / G M .8 .947 L .8 .587 L .72 .587 C .427 .587 .28 .367 .28 .06 L .047 .28 / a short stem that steps into a curve down to the left, a tick at the foot
11AB9 / G M .8 .947 L .8 .587 L .72 .587 C .427 .587 .28 .367 .28 .06 L .047 .28 D .8 1.187+0.7 1.25 / a short stem that steps into a curve down to the left, a tick at the foot, with a dot above
11ABA / G M .053 .947 L .053 .587 L .133 .587 C .427 .587 .573 .367 .573 .06 L .807 .28 / a short stem that steps into a curve down to the right, a tick at the foot
11ABB / G M .053 .947 L .053 .587 L .133 .587 C .427 .587 .573 .367 .573 .06 L .807 .28 D .053 1.187+0.7 1.25 / a short stem that steps into a curve down to the right, a tick at the foot, with a dot above
11ABC / G M .053 .947 L .667 .947 L .073 .053 L .687 .053 / a tall Z
11ABD / G M .687 .947 L .073 .947 L .667 .053 L .053 .053 / a Z mirrored
11ABE / G M .053 .053 L .053 .947 L .853 .053 L .853 .947 / a tall N
11ABF / G M .853 .053 L .853 .947 L .053 .053 L .053 .947 / an N mirrored
""")
ABOUT = "Syllabics are plain shapes: triangles, wedges, bowls, hooks, corners and rings on stems. The same shape turned or mirrored is the same consonant with another vowel, so which way a sign faces matters most. A dot above makes the vowel long, a dot beside the sign adds the sound w. Small raised signs are consonants that end a syllable."
alphabet(globals(), FORMS, words=NOTES, bold=0.75, depth=0, pairs=lambda a, b: False)
KERNED = [0x1401]                                         # no pairs: every sign keeps its own even side space
METRICS = (1210, -410)
_l = [chr(u) for u in FORMS]
# the first article of the Universal Declaration of Human Rights is not at hand here: names of languages, places and days, then a run through every sign
_words = "ᐃᓄᒃᑎᑐᑦ ᓄᓇᕗᑦ ᐃᖃᓗᐃᑦ ᖃᓂᐅᔮᖅᐸᐃᑦ ᐃᓄᐃᑦ ᓇᓄᖅ ᓀᐦᐃᔭᐍᐏᐣ ᐊᓂᔑᓈᐯᒧᐎᓐ ᑕᓂᓯ ᒪᓯᓇᐃᑲᐣ " + " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (11, 1), (13, 2))[:2 + i % 3]) for i in range(len(_l)))
_inuk = "ᐃᐄᐅᐆᐊᐋᐱᐲᐳᐴᐸᐹᑉᑎᑏᑐᑑᑕᑖᑦᑭᑮᑯᑰᑲᑳᒃᒋᒌᒍᒎᒐᒑᒡᒥᒦᒧᒨᒪᒫᒻᓂᓃᓄᓅᓇᓈᓐᓯᓰᓱᓲᓴᓵᔅᓕᓖᓗᓘᓚᓛᓪᔨᔩᔪᔫᔭᔮᔾᕕᕖᕗᕘᕙᕚᕝᕆᕇᕈᕉᕋᕌᕐᕿᖀᖁᖂᖃᖄᖅᖏᖐᖑᖒᖓᖔᖕᙱᙲᙳᙴᙵᙶᖖᖠᖡᖢᖣᖤᖥᖦ"
_named = lambda word: [c for c in _l if word in ud.name(c)]
READER = {"Inuktitut": _inuk, "Carrier": _named("CARRIER"), "Blackfoot": _named("BLACKFOOT")}      # how the reader test splits them (make_reader_page.py)
READER = {"Inuktitut": _inuk, "Cree, Ojibwe, Naskapi, Dene and others": [c for c in _l if not any(c in v for v in READER.values())], **READER}
QA = dict(
    code="Cans", ocr=None, letters=_l, words=_words, ref="ᑌ", room=(-560, 1500),
    trusted=["npm/noto-sans-canadian-aboriginal"], pointed=_words)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᒿᔦᔧᔨᔩᔪᔫᔬᔭᔮᔯᔰᔱᔲᔳᔴᔵᔶᔷᔸᔹᔺᔻᔼᔽᔾᕻᖧᖨᖩᖪᖫᖬᖭᖼᖽᖾᖿᗁᗃᗚᘞᘟᘡᘰᘱᘲᘳᘶᘷᘸᘹᘼᘽᘾᘿᙇᙷᙸᙹᙺᙻᙼᙽᣃᣄ𑪶𑪷𑪸𑪹𑪺𑪻𑪾𑪿", "where two strokes meet": "ᒾᔆᖮᘙᘠ"}      # looked at zoomed in (qa_zoom.py)
