"""Arbux Jurchen: original drawings for the script of the Jurchen language of north-east China, 12th to 15th century. A preview until specialists approve it.

Drawn with tools/signs.py from tools/signs/jurchen.txt, a box of 0 to 100 with y down. Every character fills the same square, as in Chinese.
No printed type design exists to compare with: the strokes were read from four handwritten books (scans by Andrew West) and from the Unicode 18 chart, and turned into even,
upright strokes. Where they differ, the chart decides.
What each must look like: docs/scripts/jurchen.txt.
"""
from signs import samples, square_script

SCRIPT = dict(tag="jurc", lang="juc-Jurc", name="Jurchen")
GALLERY = ("East Asia", None, None)
ABOUT = "Jurchen characters look like simple Chinese characters. Each fills one square box, with level bars and upright stems. Handwritten books differ in small strokes. The last 51 are the radicals the characters are sorted by: parts, smaller than a whole character."
FORMS = square_script(globals(), "jurchen")
_l, _words = samples(FORMS)
QA = dict(code="Jurc", codes="18E00-19191 191A0-191D2", scale=(0, 1000), ocr=None, chart="18E00 191A0", by_strokes=True, letters=_l, words=_words, ref=_l[0], trusted=["jurchen/JurchenBerlin.ttf", "jurchen/JurchenTianyige.ttf", "jurchen/JurchenToyoBunko.ttf", "jurchen/JurchenBeijing.ttf"], pointed=_words, room=(-400, 1200))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𘸏𘸕𘸖𘸚𘸛𘸧𘸨𘸮𘸲𘸺𘸻𘸾𘸿𘹁𘹄𘹅𘹈𘹉𘹢𘹩𘹳𘹶𘹿𘺃𘺆𘺜𘺨𘺪𘺻𘺽𘻓𘻖𘻜𘻟𘻢𘻤𘻥𘻲𘻳𘻶𘻸𘻹𘼄𘼅𘼆𘼇𘼋𘼟𘼠𘼡𘼪𘼫𘼭𘼮𘼯𘼱𘼲𘼳𘼴𘼵𘼷𘼹𘼻𘼼𘽏𘽔𘽹𘾛𘾲𘾳𘾶𘾺𘾽𘿁𘿂𘿄𘿊𘿎𘿏𘿐𘿓𘿙𘿥𘿩𘿪𘿫𘿷𘿹𙀁𙀣𙀮𙀸𙁄𙁉𙁊𙁙𙁥𙁭𙂆𙂇𙂒𙂓𙂔𙂗𙂘𙂚𙂢𙂣𙂱𙂲𙂸𙃍𙃔𙃕𙃗𙃘𙃙𙃚𙃛𙃜𙃝𙃞𙃟𙃢𙃣𙃤𙃥𙃦𙃨𙃩𙃬𙃮𙄅𙄍𙄜𙄪𙄫𙄮𙄯𙄱𙄳𙅍𙅵𙅽𙅾𘸑𘸙𘸜𘸢𘸦𘸷𘸸𘸼𘸽𘹀𘹂𘹃𘹆𘹊𘹋𘹌𘹍𘹎𘹜𘹪𘹫𘹭𘹽𘺅𘺇𘺟𘺥𘺳𘺸𘻑𘻘𘻞𘻻𘼛𘼬𘼶𘼸𘼺𘽂𘽙𘽥𘽧𘽨𘽿𘾨𘿋𘿔𘿨𘿵𙀀𙀉𙀏𙀖𙀞𙁐𙁛𙁱𙁴𙁸𙂅𙂑𙂕𙂖𙂙𙂺𙃖𙃠𙃡𙃧𙃫𙄥𙄶𙄾𙅃𙅅𙅔𙅨𙅩𙅿𙆡𙆢𙆧𙆷𙇃𙇈𙇉𙇊𘸶𘺝𘻵𘽊𙀃𙀪𙅕𙇁", "where two strokes meet": "𘺱𘺲𘺴𘺵𘺶𘺷𘻄𘼌𘼰𙃪𙄭"}      # looked at zoomed in (qa_zoom.py)
