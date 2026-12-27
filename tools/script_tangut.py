"""Arbux Tangut: original drawings for the script of the Tangut empire in north-west China, 11th to 16th century. A preview until specialists approve it.

882 components are drawn by hand (tools/signs/tangut_parts.txt); the characters are put together from them (tangut_a.txt, tangut_b.txt). Read with tools/signs.py:
a box of 0 to 100, y down. Every character fills the same square, as in Chinese. What each must look like: docs/scripts/tangut.txt.
"""
from signs import samples, square_script

SCRIPT = dict(tag="tang", lang="txg-Tang", name="Tangut")
GALLERY = ("East Asia", None, None)
ABOUT = "Tangut characters look like dense Chinese characters, but none is the same. Each fills one square box, and is put together from components, which are listed here too under 18800 to 18D7F and are named in the words of each character."
FORMS = square_script(globals(), "tangut", width=(1.2, .5))
_l, _words = samples(FORMS)
QA = dict(code="Tang", codes="16FE0 17000-18AFF 18D00-18D20 18D80-18DF2", scale=(0, 1000), ocr=None, by_strokes=True, letters=_l, words=_words, ref=_l[0], trusted=["npm/noto-serif-tangut"], pointed=_words, room=(-400, 1200))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𖿠𗁺𗅪𗆩𗆿𗇍𗇏𗇖𗇢𗇥𗇭𗈜𗈼𗉈𗋿𗌁𗎢𗎳𗐊𗐐𗑝𗑺𗒠𗒹𗓀𗓂𗓋𗔂𗔬𗔴𗔼𗕍𗕯𗕴𗕵𗖄𗖊𗖿𗗑𗙞𗚘𗚚𗚳𗜆𗜠𗞅𗞉𗞐𗞕𗟍𗟑𗟕𗟿𗤫𗥴𗦡𗦣𗦽𗩋𗪄𗪥𗫨𗬔𗭓𗱂𗱙𗱚𗱟𗱪𗱯𗱳𗱴𗱹𗱺𗲃𗲇𗲊𗲌𗲍𗲔𗲕𗲙𗲚𗲡𗲣𗲧𗲪𗲱𗲳𗲶𗲻𗴎𗴐𗴟𗴪𗴬𗵒𗵪𗵵𗶖𗶞𗶮𗶾𗷎𗷾𗸑𗸠𗹜𗹟𗹦𗺁𗻓𗻵𗼦𗼿𗽒𗽞𗽮𗾄𗾕𗿉𗿠𗿯𘀭𘀮𘃪𘃾𘅵𘆇𘇰𘈚𘈟𘊂𘊙𘋃𘍊𘎆𘎈𘎉𘎊𘎋𘎍𘎏𘑅𘑊𘑞𘑿𘒙𘓁𘓜𘓡𘔞𘔡𘔯𘕥𘕦𘖘𘖝𘖞𘖟𘖤𘖦𘖧𘖭𘖮𘖱𘗂𘗖𘗣𘗬𘘴𘙘𘙼𘚋𘚐𘚑𘚒𘚨𘚶𘛏𘛶𘛷𘛹𘛻𘛼𘜌𘝃𘝜𘝵𘞀𘞊𘞝𘞽𘞿𘟜𘟦𘟪𘟱𘟿𘠄𘠅𘠛𘠜𘠝𘠟𘠠𘠡𘠣𘠤𘠳𘡑𘡒𘡔𘡕𘡗𘡘𘡙𘡟𘡦𘡲𘢓𘢜𘢝𘢟𘢫𘢬𘢭𘢳𘢴𘢵𘢷𘢹𘢺𘢼𘢽𘢾𘢿𘣀𘣁𘣂𘣃𘣄𘣅𘣣𘣧𘣨𘣪𘣫𘣬𘣭𘤐𘤠𘤦𘤫𘤬𘤭𘤮𘤯𘤵𘤽𘥀𘥁𘥆𘥇𘥊𘥋𘥌𘥍𘥎𘥏𘥐𘥑𘥓𘥔𘥖𘥗𘥟𘥠𘥮𘥴𘥾𘦊𘦐𘦔𘦯𘦰𘦱𘦲𘦳𘦴𘦼𘧋𘧌𘧍𘧎𘧏𘧐𘧑𘧓𘧔𘧕𘧖𘧚𘧞𘧭𘧮𘧻𘨊𘨍𘨛𘨜𘨝𘨟𘨠𘨡𘨢𘨮𘨴𘨵𘨷𘨸𘨹𘨺𘨻𘨼𘨽𘨾𘨿𘩀𘩉𘩊𘩌𘩎𘩏𘩖𘩚𘩝𘩠𘩡𘩨𘩲𘩴𘪂𘪃𘪈𘪉𘪊𘪋𘪌𘪍𘪎𘪏𘪐𘪒𘪓𘪔𘪕𘪖𘪗𘪝𘪡𘪤𘪭𘪲𘪳𘪴𘪵𘪶𘪸𘪹𘪺𘪻𘪽𘪾𘪿𘫀𘫂𘫅𘫉𘫋𘫍𘫏𘫐𘫑𘫖𘫠𘫢𘫣𘫤𘫱𘫴𘫵𘫻𘴟𘶄𘶅𘶇𘶋𘶍𘶐𘶖𘶙𘶚𘶛𘶜𘶟𘶤𘶪𘶫𘶬𘶭𘶳𘶺𘶽𘷃𘷅𘷇𘷊𘷍𘷑𘷓𘷔𘷗𘷘𘷜𘷝𘷡𘷦𘷨𘷮𘷲", "where two strokes meet": "𗀬𗀭𗀾𗂳𗂴𗃎𗃏𗃓𗃝𗃸𗃻𗄀𗄓𗄣𗅍𗅰𗅶𗅼𗅽𗇜𗇻𗈵𗊳𗊶𗋞𗌠𗍔𗍢𗐅𗐎𗐦𗐧𗐼𗑛𗒊𗓩𗔁𗔑𗔙𗔢𗔪𗔭𗔯𗔷𗔹𗕗𗕮𗗈𗘂𗘵𗙤𗚂𗚬𗛕𗜄𗞋𗞜𗞢𗞦𗞨𗞻𗞽𗞿𗟔𗟖𗟟𗥨𗧡𗬡𗭂𗭪𗯈𗱀𗱗𗲎𗲸𗲽𗴾𗵫𗵮𗵯𗵱𗵲𗶲𗷑𗷔𗷕𗹬𗺃𗺥𗻤𗻩𗻳𗽀𗽴𗽽𗾀𗾆𘀂𘁉𘂖𘂙𘂿𘃆𘃮𘅼𘆺𘇕𘇱𘇲𘇳𘇴𘇵𘇶𘈭𘈱𘊀𘌊𘎅𘎌𘎎𘎐𘎑𘎒𘎞𘎩𘎬𘏂𘏡𘏤𘐋𘒀𘒅𘒔𘒟𘔅𘔈𘕒𘕭𘕼𘖡𘖣𘖩𘖪𘖬𘖯𘖰𘖲𘖴𘖵𘖶𘖷𘖸𘖹𘖺𘖻𘖼𘖽𘖾𘖿𘗀𘗁𘗃𘗄𘗅𘗆𘗇𘗈𘗉𘗊𘗋𘗌𘗍𘗎𘗏𘗡𘗴𘘐𘘑𘘒𘘓𘘔𘘕𘘖𘘗𘘘𘛪𘛵𘜲𘜸𘜹𘝖𘝤𘞐𘞠𘞸𘞹𘞺𘞻𘟅𘟆𘟊𘟋𘟍𘟎𘟐𘟑𘟒𘟝𘟞𘟟𘟤𘟧𘟨𘟩𘟫𘟬𘟶𘟷𘥕𘨐𘨳𘩄𘩓𘩔𘩣𘪄𘪘𘪧𘪯𘪰𘫒𘫓𘫔𘫘𘫛𘫜𘫝𘫟𘫦𘫧𘫨𘫪𘫫𘫬𘫭𘫮𘫯𘫰𘫳𘶏"}      # looked at zoomed in (qa_zoom.py)
