"""Checks 1 to 4 for an overseas script preview (docs/overseas-scripts.md). Check 5 is native readers.

    python3 tools/qa_script.py hebrew [--quick] [--only 1|2|3|4]

1 Complete   every character Unicode lists for the script is in the font
2 Reading    Tesseract reads pages of Arbux without being told the text; trusted fonts read the same pages for comparison
3 Shape      each letter against the same letter in trusted fonts: number of parts and holes, and which letter it is closest to.
             The trusted fonts are only measured. No outline is copied from them.
4 Real text  words shaped with HarfBuzz: right font, right order, marks attached, nothing touching or cut off

Needs: apt-get install tesseract-ocr tesseract-ocr-{heb,hye,kat,kor,ara} culmus hunspell-he aspell aspell-hy fonts-dejavu fonts-freefont-ttf fonts-bpg-georgian hunspell-ko fonts-nanum
       fonts-unfonts-core fonts-baekmuk fonts-noto-core fonts-vazirmatn
"""
import argparse, collections, glob, os, random, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import skia
import uharfbuzz as hb
from fontTools import unicodedata as ud
from fontTools.ttLib import TTFont
from scipy import ndimage
import build_script as bs

CULMUS = "/usr/share/fonts/truetype/culmus/"
FREE = "/usr/share/fonts/truetype/"
NPM = f"{bs.bv.ROOT}/build/trusted/"          # fonts that are not packaged: tools/get_trusted.sh fetches them
BPG = FREE + "fonts-bpg-georgian/BPG_"
KS = [bytes([a, b]).decode("euc_kr") for a in range(0xB0, 0xC9) for b in range(0xA1, 0xFF)]       # the 2,350 syllables of the Korean standard
NANUM = FREE + "nanum/Nanum"


def lookalikes(c):
    """Syllables that differ from c in one letter: the ones a wrong drawing would be taken for."""
    s = ord(c) - 0xAC00; i, v, t = s // 588, s % 588 // 28, s % 28; at = lambda i, v, t: chr(0xAC00 + i * 588 + v * 28 + t)
    return [q for q in {at(i, v, t), *(at(k, v, t) for k in range(19)), *(at(i, k, t) for k in range(21)), *(at(i, v, k) for k in range(28))} if q in KSET]


KSET = set(KS)
JOINED = (".init", ".medi", ".linit", ".lmedi", ".half")         # letter forms that join the next letter
LAO = [chr(u) for u in (*range(0xE81, 0xEAF), 0xEB0, 0xEB2, 0xEBD, *range(0xEC0, 0xEC5), 0xEDC, 0xEDD) if ud.category(chr(u)) != "Cn"]
MARKS_TH = "ัิีึืฺุู็่้๊๋์ํ๎ำ"
THAI = [chr(u) for u in (*range(0xE01, 0xE31), 0xE32, *range(0xE40, 0xE46))]
DEVA = [chr(u) for u in (*range(0x905, 0x90C), 0x90F, 0x910, 0x911, 0x913, 0x914, *range(0x915, 0x929), *range(0x92A, 0x931), 0x932, 0x933, *range(0x935, 0x93A))]
BENG = [chr(u) for u in (*range(0x985, 0x98C), 0x98F, 0x990, 0x993, 0x994, *range(0x995, 0x9A9), *range(0x9AA, 0x9B1), 0x9B2, *range(0x9B6, 0x9BA), 0x9CE, 0x9DC, 0x9DD, 0x9DF)]
GURU = [chr(u) for u in (0xA05, 0xA06, 0xA07, 0xA08, 0xA09, 0xA0A, 0xA0F, 0xA10, 0xA13, 0xA14, *range(0xA15, 0xA29), *range(0xA2A, 0xA31), 0xA32, 0xA35, 0xA38, 0xA39, 0xA5C, 0xA72, 0xA73)]
GUJR = [chr(u) for u in (*range(0xA85, 0xA8C), 0xA8D, 0xA8F, 0xA90, 0xA91, 0xA93, 0xA94, *range(0xA95, 0xAA9), *range(0xAAA, 0xAB1), 0xAB2, 0xAB3, *range(0xAB5, 0xABA))]
ORYA = [chr(u) for u in (*range(0xB05, 0xB0C), 0xB0F, 0xB10, 0xB13, 0xB14, *range(0xB15, 0xB29), *range(0xB2A, 0xB31), 0xB32, 0xB33, *range(0xB36, 0xB3A), 0xB5C, 0xB5D, 0xB5F, 0xB71)]
TAML = [chr(u) for u in (*range(0xB85, 0xB8B), *range(0xB8E, 0xB91), *range(0xB92, 0xB95), 0xB95, 0xB99, 0xB9A, 0xB9C, 0xB9E, 0xB9F, 0xBA3, 0xBA4, *range(0xBA8, 0xBAB), *range(0xBAE, 0xBBA))]
TELU = [chr(u) for u in (*range(0xC05, 0xC0C), 0xC0E, 0xC0F, 0xC10, 0xC12, 0xC13, 0xC14, *range(0xC15, 0xC29), *range(0xC2A, 0xC34), *range(0xC35, 0xC3A))]
KNDA = [chr(u) for u in (*range(0xC85, 0xC8C), 0xC8E, 0xC8F, 0xC90, 0xC92, 0xC93, 0xC94, *range(0xC95, 0xCA9), *range(0xCAA, 0xCB4), *range(0xCB5, 0xCBA))]
MLYM = [chr(u) for u in (*range(0xD05, 0xD0D), 0xD0E, 0xD0F, 0xD10, 0xD12, 0xD13, 0xD14, *range(0xD15, 0xD29), *range(0xD2A, 0xD3A), *range(0xD7A, 0xD80))]
SINH = [chr(u) for u in (*range(0xD85, 0xD97), *range(0xD9A, 0xDB2), *range(0xDB3, 0xDBC), 0xDBD, *range(0xDC0, 0xDC7))]
SCRIPTS = {"sinhala": dict(
    code="Sinh", ocr="sin", again=True, letters=SINH, words="tesseract:sin", ref="ප", joined=False, bases=SINH[18:],
    trusted=[NPM + f for f in ("noto-sans-sinhala.ttf", "noto-serif-sinhala.ttf", "abhaya-libre.ttf")] + [FREE + "sinhala/lklug.ttf"],
    marks=[*"ාැෑිීුූෘෙේෛොෝෞ්ංඃ", "්‍ර", "්‍ය", "්‍රි", "්‍යා"], room=(-800, 1330),
    # The start of the Universal Declaration of Human Rights in Sinhala, and words with every letter and sign
    pointed="සියලු මනුෂ්‍යයෝ නිදහස්ව උපත ලබා ඇත ගරුත්වයෙන් හා අයිතිවාසිකම්වලින් සමාන වෙති යුක්ති අයුක්ති පිළිබඳ හැඟීමෙන් හා හෘදය සාක්ෂියෙන් යුත් ඔවුන් ඔවුනොවුන්ට සැලකිය යුත්තේ සහෝදරත්වය පිළිබඳ හැඟීමෙනි "
            "අම්මා ආදරය ඇඳ ඈත ඉර ඊයේ උදය ඌරා ඍෂි එළදෙන ඒක ඓතිහාසික ඔරලෝසුව ඕලු ඖෂධ කපුටා ඛනිජ ගඟ ඝන සංඛ්‍යාව චන්ද්‍රයා ඡන්දය ජලය ඤාණය ප්‍රඥාව ටකරම් කණිටුව පාඨය ඩිංගිත්ත මූඪ කණුව හඬ තාත්තා කථාව දරුවා ධනය නගරය හඳ පොත ඵලය බල්ලා භාෂාව "
            "මල අඹ යතුර රජ ලංකාව වතුර ශබ්දය ක්‍ෂය සිංහල හතර එළිය ෆෝනය ශ්‍රී ක්‍රමය ධර්මය ධර්‍මය සූර්‍යයා බුද්‍ධ විද්‍යාව විද්‍යාලය කෘෂි පෘථිවිය දූවිලි රූපය රැය රෑ කුළු කළුව ළමයා ළූ දුව ලූනු ගුරු තුන භූමිය ශූර කෞතුක දෛවය වෛද්‍ය දුඃඛ ෆාමසිය ටිකට් ගීත මී රතිඤ්ඤ ඥාති තත්‍ත්‍වය න්‍යාය ඉන්‍ද්‍රිය ත්‍රිකෝණ ෴"),
    "malayalam": dict(
    code="Mlym", ocr="mal", again=True, letters=MLYM, words="tesseract:mal", ref="പ", joined=False, bases=MLYM[14:50],
    trusted=[NPM + f for f in ("noto-sans-malayalam.ttf", "noto-serif-malayalam.ttf", "manjari.ttf", "baloo-chettan-2.ttf", "anek-malayalam.ttf")] + [FREE + f for f in ("lohit-malayalam/Lohit-Malayalam.ttf", "malayalam/Rachana-Regular.ttf")],
    marks=[*"ാിീുൂൃെേൈൊോൌൗ്ംഃ", "്ര", "്യ", "്വ", "്ല", "്യാ", "്രി"], room=(-800, 1330),
    # The start of the Universal Declaration of Human Rights in Malayalam, and words with every letter and sign
    pointed="മനുഷ്യരെല്ലാവരും തുല്യാവകാശങ്ങളോടും അന്തസ്സോടും സ്വാതന്ത്ര്യത്തോടുംകൂടി ജനിച്ചിട്ടുള്ളവരാണ് അന്യോന്യം ഭ്രാതൃഭാവത്തോടെ പെരുമാറുവാനാണ് മനുഷ്യന്ന് വിവേകബുദ്ധിയും മനസ്സാക്ഷിയും സിദ്ധമായിരിക്കുന്നത് "
            "അമ്മ ആന ഇല ഈച്ച ഉപ്പ് ഊഞ്ഞാൽ ഋഷി എലി ഏണി ഐക്യം ഒട്ടകം ഓണം ഔഷധം കൃഷ്ണൻ ഖേദം ഗംഗ ഘടികാരം മാങ്ങ ചങ്ങല ഛായ ജ്ഞാനം ഝടുതി കഞ്ഞി മഞ്ചാടി അഞ്ജലി കുട്ടി പീഠം ഡബ്ബ ഢക്ക കണ്ണ് വണ്ടി പത്ത് കഥ മുദ്ര ധനം നന്ദി പന്ത് ബന്ധം ഫലം പുസ്തകം ഭാഷ പമ്പ യാത്ര "
            "രാജ്യം പറ്റ കാറ്റ് എന്റെ വെള്ളം പുഴ വാഴപ്പഴം ശ്രീ പക്ഷി രാഷ്ട്രം സ്ഥലം ബ്രഹ്മം ഹൃദയം ക്ലാസ്സ് പ്ലാവ് വിദ്യാർത്ഥി അവൾ അവർ പെൺകുട്ടി മൗനം ദുഃഖം സൌഖ്യം ആത്മാവ് ഉത്സവം രത്നം ഗ്ലാസ് ശക്തി അഗ്നി വിശ്വാസം ആശ്ചര്യം ശബ്ദം കൽപ്പന ഗോൾഡ് ൦൧൨൩൪൫൬൭൮൯"),
    "kannada": dict(
    code="Knda", ocr="kan", again=True, letters=KNDA, words="tesseract:kan", ref="ಬ", joined=False, bases=KNDA[13:],
    trusted=[NPM + f for f in ("noto-sans-kannada.ttf", "noto-serif-kannada.ttf", "baloo-tamma-2.ttf", "anek-kannada.ttf")] + [FREE + f for f in ("lohit-kannada/Lohit-Kannada.ttf", "Gubbi/Gubbi.ttf", "Navilu/Navilu.ttf")],
    marks=[*"ಾಿೀುೂೃೆೇೈೊೋೌ್ಂಃ", "್ರ", "್ಯ", "್ವ", "್ತ", "್ಲ", "್ರಿ", "್ಯಾ"], room=(-800, 1330), touch="ಷ್ಯ",      # also touches in the trusted fonts
    # The start of the Universal Declaration of Human Rights in Kannada, and words with every letter and sign
    pointed="ಎಲ್ಲಾ ಮಾನವರೂ ಸ್ವತಂತ್ರರಾಗಿಯೇ ಜನಿಸಿದ್ದಾರೆ ಹಾಗೂ ಘನತೆ ಮತ್ತು ಹಕ್ಕುಗಳಲ್ಲಿ ಸಮಾನರಾಗಿದ್ದಾರೆ ವಿವೇಕ ಮತ್ತು ಅಂತಃಕರಣಗಳನ್ನು ಪಡೆದವರಾದ್ದರಿಂದ ಅವರು ಪರಸ್ಪರ ಸಹೋದರ ಭಾವದಿಂದ ವರ್ತಿಸಬೇಕು "
            "ಕನ್ನಡ ಅಮ್ಮ ಆನೆ ಇಲಿ ಈಜು ಉಪ್ಪು ಊಟ ಋಷಿ ಎಲೆ ಏಣಿ ಐದು ಒಂಟೆ ಓಟ ಔಷಧಿ ಕ್ಷಮಿಸು ಜ್ಞಾನ ಶ್ರೀ ತ್ರಿಕೋನ ಸ್ತ್ರೀ ವಿದ್ಯಾರ್ಥಿ ಘಂಟೆ ಛತ್ರಿ ಝರಿ ಙ ಞ ಟೊಮೆಟೊ ಠೀವಿ ಡಬ್ಬ ಢಂಗುರ ಹಣ್ಣು ಥಳಕು ಧನಸ್ಸು ಫಲ ಬೊಂಬೆ ಭಾಷೆ ಮೊಸರು ಮೋಡ ಯೋಗ ರೈಲು ಱ ೞ ಲಕ್ಷ್ಮಿ ಹಳ್ಳಿ ವೈದ್ಯ ಶಾಸ್ತ್ರ ಷಟ್ಕೋನ ಹೋಟೆಲ್ ಬೆಂಗಳೂರು ಕೃಷ್ಣ ಮುಖ್ಯ ಅಗ್ನಿ ಹುಚ್ಚು ಮಜ್ಜಿಗೆ ಚಿಟ್ಟೆ ಗುಡ್ಡ ಎರಡು ಕಷ್ಟ ಬ್ರಹ್ಮ ಸೌಖ್ಯ ಕಾಫಿ ಫೋಟೋ ವೊ ಸೂರ್ಯ ಧರ್ಮ ೦೧೨೩೪೫೬೭೮೯ ಽ"),
    "telugu": dict(
    code="Telu", ocr="tel", again=True, letters=TELU, words="tesseract:tel", ref="బ", joined=False, bases=TELU[13:],
    trusted=[NPM + f for f in ("noto-sans-telugu.ttf", "hind-guntur.ttf", "mandali.ttf", "anek-telugu.ttf", "baloo-tammudu-2.ttf", "noto-serif-telugu.ttf")] + [FREE + f for f in ("lohit-telugu/Lohit-Telugu.ttf", "fonts-telu-extra/Pothana2000.ttf")],
    marks=[*"ాిీుూృెేైొోౌ్ంః", "్ర", "్య", "్వ", "్త", "్ల", "్రి", "్యా"], room=(-800, 1330), touch="ష్[యవ]|షృ|స్కా|క్ష్మి",      # joined groups that also touch in the trusted fonts
    # The start of the Universal Declaration of Human Rights in Telugu, and words with every letter and sign
    pointed="ప్రతిపత్తిస్వత్వముల విషయమున మానవులెల్లరును జన్మతః స్వతంత్రులును సమానులును నగుదురు వారు వివేదన అంతఃకరణ సంపన్నులగుటచే పరస్పరము భ్రాతృభావముతో వర్తింపవలయును "
            "తెలుగు అమ్మ ఆవు ఇల్లు ఈగ ఉడుత ఊయల ఋషి ఎలుక ఏనుగు ఐదు ఒంటె ఓడ ఔషధం క్షమించు జ్ఞానం శ్రీ త్రికోణం స్త్రీ విద్యార్థి ఘంట ఛత్రం ఝాన్సీ ఞ ఙ టమాటా ఠీవి డబ్బు ఢంకా కణ్ణు థియేటర్ ధనుస్సు ఫలం బొమ్మ భాష మొక్క మోటు యోగం రైలు ఱంపం లక్ష్మి పళ్ళు వైద్యుడు శాస్త్రం షాపు పొయ్యి పోలీసు సౌకర్యం హోటల్ హైదరాబాద్ కృష్ణ ముఖ్యం అగ్ని పుచ్చకాయ మజ్జిగ చిట్టి గడ్డి రెండు పిల్ల గుర్రం నిశ్శబ్దం కష్టం బ్రహ్మ ౦౧౨౩౪౫౬౭౮౯ ఽ"),
    "tamil": dict(
    code="Taml", ocr="tam", again=True, letters=TAML, words="tesseract:tam", ref="ப", joined=False, bases=TAML[12:],
    trusted=[FREE + f for f in ("noto/NotoSansTamil-Regular.ttf", "noto/NotoSerifTamil-Regular.ttf", "lohit-tamil/Lohit-Tamil.ttf", "samyak-fonts/Samyak-Tamil.ttf")] + [NPM + f for f in ("hind-madurai.ttf", "mukta-malar.ttf", "catamaran.ttf", "baloo-thambi-2.ttf")],
    marks=[*"ாிீுூெேைொோௌ்"], room=(-620, 1330),
    # The start of the Universal Declaration of Human Rights in Tamil, and words with every letter and sign
    pointed="மனிதப் பிறிவியினர் சகலரும் சுதந்திரமாகவே பிறக்கின்றனர் அவர்கள் மதிப்பிலும் உரிமைகளிலும் சமமானவர்கள் அவர்கள் நியாயத்தையும் மனச்சாட்சியையும் இயற்பண்பாகப் பெற்றவர்கள் அவர்கள் ஒருவருடனொருவர் சகோதர உணர்வுப் பாங்கில் நடந்துகொள்ளல் வேண்டும் "
            "தமிழ் அம்மா ஆடு இலை ஈட்டி உலகம் ஊஞ்சல் எறும்பு ஏணி ஐந்து ஒட்டகம் ஓடம் ஔவை அஃது இஃது குடும்பம் கூடை சுவை சூரியன் ஞானம் நுங்கு நூல் பூனை புலி முயல் மூக்கு யுகம் யூகம் ருசி ரூபாய் வுவூ வீடு வானம் மழை பழுது வாழூர் களுக்கு உள்ளூர் காற்று ஆறூர் மணு கண்ணூர் பனு எனூர் பலூன் சொல்லுங்கள் "
            "ஜன்னல் ஜூன் ஜுலை ஷாஜகான் ஸ்ரீ ஶ்ரீ ஹரி ஹூக்ளி க்ஷத்திரியர் பக்ஷி வருஷம் விஷூ ஸ்தலம் பஸ்ஸு கிணறு நீலம் டிசம்பர் டீ நாடு வீட்டூர் பாட்டி மொழி யோகா கௌதமர் செய்தி பேருந்து பையன் ௐ ௦௧௨௩௪௫௬௭௮௯ ௰௱௲ ௳௴௵௶௷௸௹௺"),
    "odia": dict(
    code="Orya", ocr="ori", again=True, small=[11.5, 12, 12.5], taught=("Lohit-Odia", "Samyak-Oriya", "utkal"),      # the recogniser learned Odia from these fonts: printed, but not the pass mark
    letters=ORYA, words="tesseract:ori", ref="ନ", joined=False, hanging=True, bases=[c for c in ORYA[11:] if ord(c) not in (0xB5C, 0xB5D)],
    trusted=[FREE + f for f in ("noto/NotoSansOriya-Regular.ttf", "lohit-oriya/Lohit-Odia.ttf", "samyak-fonts/Samyak-Oriya.ttf", "fonts-orya-extra/utkal.ttf")] + [NPM + f for f in ("anek-odia.ttf", "baloo-bhaina-2.ttf")],
    marks=[*"ାିୀୁୂୃେୈୋୌଂଁଃ଼୍", *(v + "ଂ" for v in "ାିୀୁେୋ"), *(v + "ଁ" for v in "ାିୁେ"), "୍ର", "୍ୟ", "୍ୱ", "୍ମ", "୍ତ", "୍ୟା", "୍ରି", "୍ରୀ", "୍ରେ", "୍ରୋ", "୍ରୁ", "୍ୟୁ"], room=(-850, 1330),
    # The start of the Universal Declaration of Human Rights in Odia, and words with every sign
    pointed="ସମସ୍ତ ମନୁଷ୍ୟ ଜନ୍ମକାଳରୁ ସ୍ୱାଧୀନ ଏବଂ ମର୍ଯ୍ୟାଦା ଓ ଅଧିକାରରେ ସମାନ ସେମାନଙ୍କଠାରେ ବୁଦ୍ଧି ଓ ବିବେକ ନିହିତ ଅଛି ଏବଂ ସେମାନଙ୍କୁ ପରସ୍ପର ପ୍ରତି ଭ୍ରାତୃତ୍ୱ ମନୋଭାବରେ ବ୍ୟବହାର କରିବା ଉଚିତ "
            "ଓଡ଼ିଆ ଓଡ଼ିଶା କ୍ଷମା ଜ୍ଞାନ ତ୍ରିଶ ଶ୍ରୀ ଚନ୍ଦ୍ର ବିଦ୍ୟା ଉଦ୍ୟାନ ସିଦ୍ଧ ଦ୍ୱାର ପଦ୍ମ ଚିହ୍ନ ବ୍ରହ୍ମା ହୃଦୟ ଋତୁ ଊର୍ମି ଈଶ୍ୱର ଐତିହାସିକ ଔଷଧ ଆଖି ଇଟା ଝିଅ ଘଣ୍ଟା ଅଣ୍ଡା କଣ୍ଠ ଫଳ ବଙ୍ଗଳା ଶଙ୍ଖ ପଞ୍ଚମ ଅଞ୍ଜଳି ବାଞ୍ଛା ଉତ୍ତର ଉତ୍ସବ ଆତ୍ମା ରତ୍ନ ଅନ୍ଧ ଚମ୍ପା ଆରମ୍ଭ ସମ୍ବାଦ ସମ୍ମାନ କୃଷ୍ଣ କଷ୍ଟ ସ୍ତ୍ରୀ ସ୍ଥାନ ଗ୍ରାମ ଧର୍ମ ସୂର୍ଯ୍ୟ କୌଶଳ ବୈଶାଖ ଢେଙ୍କାନାଳ ଗଢ଼ ପାହାଡ଼ ଦୁଃଖ ଚାନ୍ଦ ଡଙ୍ଗା ଠାକୁର ଥଣ୍ଡା ଯାତ୍ରା ୦୧୨୩୪୫୬୭୮୯"),
    "gujarati": dict(
    code="Gujr", ocr="guj", again=True, letters=GUJR, words="/usr/share/hunspell/gu_IN.dic", ref="ન", joined=False, hanging=True, bases=GUJR[13:],
    trusted=[FREE + f for f in ("noto/NotoSansGujarati-Regular.ttf", "lohit-gujarati/Lohit-Gujarati.ttf", "noto/NotoSerifGujarati-Regular.ttf", "samyak-fonts/Samyak-Gujarati.ttf")],
    marks=[*"ાિીુૂૃેૈોૌૅૉંઃ઼્", *(v + "ં" for v in "ાિીુૂેૈો"), "્ર", "્ય", "્વ", "્મ", "્ત", "્યા", "્રિ", "્રી", "્રે", "્રો", "્રુ", "્યું"], room=(-700, 1330),
    # The start of the Universal Declaration of Human Rights in Gujarati, and words with every sign
    pointed="પ્રતિષ્ઠા અને અધિકારોની દૃષ્ટિએ સર્વ માનવો જન્મથી સ્વતંત્ર અને સમાન હોય છે તેમનામાં વિચારશક્તિ અને અંતઃકરણ હોય છે અને તેમણે પરસ્પર બંધુત્વની ભાવનાથી વર્તવું જોઇએ "
            "ગુજરાતી ક્ષમા જ્ઞાન ત્રણ શ્રી દ્રાક્ષ વિદ્યા ઉદ્યોગ સિદ્ધ દ્વાર પદ્મ ચિહ્ન બ્રહ્મા હૃદય રુચિ રૂપ જાજમ જીવન સત્તા પટ્ટી ચિઠ્ઠી હડ્ડી ઋતુ ઊંટ ઈંટ ઍપલ ઑફિસ ઐતિહાસિક ઔષધ ઓગણીસ ઝાડ ઠંડી ઢોલ થાળી ધનુષ ફળ ભાષા ળ ષટ્કોણ કૅમેરા કૉલેજ ધર્મ સૂર્ય કર્યું ડ્રેસ ટ્રેન કૃપા ઘડિયાળ વાઙ્મય ચઞ્ચુ ૐ ૦૧૨૩૪૫૬૭૮૯"),
    "punjabi": dict(
    code="Guru", ocr="pan", again=True, letters=GURU, words="tesseract:pan", ref="ਸ", joined=False, hanging=True, bases=[c for c in GURU[10:] if c not in "ੲੳ"],
    trusted=[FREE + f for f in ("noto/NotoSansGurmukhi-Regular.ttf", "lohit-punjabi/Lohit-Gurmukhi.ttf", "fonts-guru-extra/Saab.ttf", "noto/NotoSerifGurmukhi-Regular.ttf")],
    marks=[*"ਾਿੀੁੂੇੈੋੌੰੱਂ਼੍", *(v + "ਂ" for v in "ਾੀੇੈੋੌ"), *(v + "ੰ" for v in "ਿੁੂ"), *(v + "ੱ" for v in "ਿੁੇ"), "੍ਰ", "੍ਹ", "੍ਵ", "੍ਯ", "੍ਰਿ", "੍ਰੀ", "੍ਰੇ", "੍ਹੇ", "੍ਰੋ", "੍ਰੁ"], room=(-700, 1330),
    # The start of the Universal Declaration of Human Rights in Punjabi, and words with every sign
    pointed="ਸਾਰਾ ਮਨੁੱਖੀ ਪਰਿਵਾਰ ਆਪਣੀ ਮਹਿਮਾ ਸ਼ਾਨ ਅਤੇ ਹੱਕਾਂ ਦੇ ਪੱਖੋਂ ਜਨਮ ਤੋਂ ਹੀ ਆਜ਼ਾਦ ਹੈ ਅਤੇ ਸੁਤੇ ਸਿੱਧ ਸਾਰੇ ਲੋਕ ਬਰਾਬਰ ਹਨ। ਉਨ੍ਹਾਂ ਸਭਨਾ ਨੂੰ ਤਰਕ ਅਤੇ ਜ਼ਮੀਰ ਦੀ ਸੌਗਾਤ ਮਿਲੀ ਹੋਈ ਹੈ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਭਰਾਤਰੀਭਾਵ ਦੀ ਭਾਵਨਾ ਰਖਦਿਆਂ ਆਪਸ ਵਿਚ ਵਿਚਰਣਾ ਚਾਹੀਦਾ ਹੈ। "
            "ਪੰਜਾਬੀ ਗੁਰਮੁਖੀ ਪ੍ਰੇਮ ਸ੍ਰੀ ਕ੍ਰਿਪਾ ਗ੍ਰੰਥ ਪੜ੍ਹਨਾ ਚੜ੍ਹਦੀ ਕਲ੍ਹ ਉਨ੍ਹਾਂ ਸ੍ਵਰ ਸ੍ਵੈ ਫ਼ਸਲ ਖ਼ਬਰ ਗ਼ਲਤ ਜ਼ਿੰਦਗੀ ਗਿੱਲ਼ੀ ਤਲ਼ਾ ਬੱਚਾ ਚਿੱਠੀ ਪੁੱਤਰ ਕੁੰਜੀ ਊਠ ਔਰਤ ਐਨਕ ਓਹਲਾ ਏਕਤਾ ਇੱਟ ਈਦ ਆਂਡਾ ਘੋੜਾ ਝੰਡਾ ਞਾਣ ਙ ਛੱਤ ਡਾਢਾ ਠੰਢ ਥੈਲਾ ਫੁੱਲ ਭੈਣ ਯਾਦ ਵੇਲਾ ੴ ਸਤਿ ਨਾਮੁ ੦੧੨੩੪੫੬੭੮੯"),
    "bengali": dict(
    code="Beng", ocr="ben", again=True, letters=BENG, words="/usr/share/hunspell/bn_BD.dic", ref="ন", joined=False, hanging=True, bases=BENG[11:-4],
    trusted=[FREE + f for f in ("noto/NotoSansBengali-Regular.ttf", "lohit-bengali/Lohit-Bengali.ttf", "freefont/FreeSans.ttf", "fonts-beng-extra/Mukti.ttf", "noto/NotoSerifBengali-Regular.ttf")],
    marks=[*"ািীুূৃেৈোৌ্ংঃঁ", *(v + "ঁ" for v in "ািুূেো"), *(v + "ং" for v in "িুে"), "্র", "্য", "্ব", "্ম", "্রু", "্যা", "্রি"], room=(-700, 1330),
    # The start of the Universal Declaration of Human Rights in Bengali and Assamese, and words with joined letters
    pointed="সমস্ত মানুষ স্বাধীনভাবে সমান মর্যাদা এবং অধিকার নিয়ে জন্মগ্রহণ করে। তাঁদের বিবেক এবং বুদ্ধি আছে সুতরাং সকলেরই একে অপরের প্রতি ভ্রাতৃত্বসুলভ মনোভাব নিয়ে আচরণ করা উচিত। "
            "জন্মগতভাবে সকলো মানুহ মৰ্যদা আৰু অধিকাৰত সমান আৰু স্বতন্ত্ৰ। তেওঁলোকৰ বিবেক আছে বুদ্ধি আছে। "
            "ক্ষমা জ্ঞান বিজ্ঞান ত্রিশ শ্রেষ্ঠ রাষ্ট্র স্ত্রী মন্ত্রী চন্দ্র ইচ্ছা উচ্চ লজ্জা উজ্জ্বল উত্তর তত্ত্ব শুদ্ধ বিদ্যালয় দ্বারা পদ্ম উদ্ভব চট্টগ্রাম ঠাণ্ডা কণ্ঠ ঘণ্টা শান্ত বন্ধু আনন্দ অন্ধ জন্ম সম্ভব সম্পূর্ণ লম্বা আম্মা "
            "রক্ত শক্তি অক্টোবর ধাক্কা বাক্স মুগ্ধ অগ্নি যুগ্ম অঙ্ক শঙ্খ সঙ্গে সঙ্ঘ পঞ্চাশ বাঞ্ছা ব্যঞ্জন সপ্তাহ গল্প কল্পনা উল্কা পাল্লা পাল্টা নিশ্চয় প্রশ্ন বিশ্ব কষ্ট পৃষ্ঠা কৃষ্ণ শুষ্ক গ্রীষ্ম স্কুল স্থান স্পষ্ট স্মৃতি স্নান "
            "ব্রাহ্মণ চিহ্ন অপরাহ্ণ আহ্বান হৃদয় গুরু শুরু রূপ হুকুম কিন্তু বস্তু কর্ম সূর্য বর্ষা অর্থ বড় আষাঢ় পাঁচ চাঁদ দুঃখ বাংলা উৎসব ০১২৩৪৫৬৭৮৯"),
    "hindi": dict(
    code="Deva", ocr="hin", letters=DEVA, words="/usr/share/hunspell/hi_IN.dic", ref="न", joined=False, hanging=True, bases=DEVA[11:],
    trusted=[FREE + f for f in ("noto/NotoSansDevanagari-Regular.ttf", "lohit-devanagari/Lohit-Devanagari.ttf", "freefont/FreeSans.ttf", "fonts-deva-extra/kalimati.ttf", "noto/NotoSerifDevanagari-Regular.ttf")],
    marks=[*"ािीुूृॄॅॆेैॉॊोौ्ंँः़", *(v + "ं" for v in "ािीुूृेैोौॅॉ"), *(v + "ँ" for v in "ाुूे"), "़ु", "़ू", "़े", "्र", "्य", "्त", "्क", "्म", "्रु", "॒", "॑", "ु॒", "े॑"], room=(-620, 1330),
    # The start of the Universal Declaration of Human Rights in Hindi, Marathi, Nepali and Sanskrit, and words with joined letters
    pointed="सभी मनुष्यों को गौरव और अधिकारों के मामले में जन्मजात स्वतन्त्रता और समानता प्राप्त है। उन्हें बुद्धि और अन्तरात्मा की देन प्राप्त है और परस्पर उन्हें भाईचारे के भाव से बर्ताव करना चाहिये। "
            "सर्व मानवी व्यक्ति जन्मतः स्वतंत्र आहेत व त्यांना समान प्रतिष्ठा व समान अधिकार आहेत सबै व्यक्तिहरू जन्मजात स्वतन्त्र हुन् ती सबैको समान अधिकार र महत्व छ सर्वे मानवाः स्वतन्त्राः समुत्पन्नाः वर्तन्ते अपि च गौरवदृशा अधिकारदृशा च समानाः एव वर्तन्ते "
            "क्षेत्र ज्ञान त्रिशूल श्रीमान राष्ट्र ट्रक ड्रम विद्यालय द्वारा उद्देश्य पद्म चिह्न ब्राह्मण आह्वान प्रह्लाद ह्रदय हृदय रुपया रूप मिट्टी चिट्ठी अड्डा बुड्ढा शङ्कर गङ्गा उद्घाटन उद्भव अद्भुत शुद्ध कर्म वर्षों धर्मों लड़का पढ़ाई ज़रूर फ़ौज़ क़लम ख़ुद ग़ज़ल ०१२३४५६७८९ ॐ"),
    "lao": dict(
    code="Laoo", ocr="lao", letters=[c for c in LAO if c not in "ຆຉຌຎຏຐຑຒຓຘຠຨຩຬ"], words="/usr/share/hunspell/lo_LA.dic", ref="ບ", joined=False,      # the letters for Pali and Sanskrit, new in 2019, are in few fonts
    bases=[c for c in LAO if ud.name(c).startswith("LAO LETTER") or c in "ໜໝ"],
    trusted=[FREE + f for f in ("noto/NotoLoopedLao-Regular.ttf", "lao/Phetsarath_OT.ttf", "noto/NotoSansLao-Regular.ttf", "noto/NotoSerifLao-Regular.ttf")],
    marks=[*"ັິີຶື຺ຸູົຼ່້໊໋໌ໍ໎ຳ", *(v + t for v in "ັິີຶືົ" for t in "່້໊໋"), *(v + t for v in "ຸູ" for t in "່້໊໋"), "ຼົ", "ຼີ", "ຼື່", "ຼັ້", "່ຳ", "້ຳ"], room=(-600, 1400),
    # The start of the Universal Declaration of Human Rights, and words with every kind of stack
    pointed="ມະນຸດທຸກຄົນເກີດມາມີກຽດສັກສີ ສິດທິ ເສລີພາບ ແລະຄວາມສະເໝີພາບເທົ່າທຽມກັນ ທຸກໆຄົນມີເຫດຜົນແລະຄວາມຄິດຄວາມເຫັນສ່ວນຕົວ "
            "ນ້ຳ ຫຼື ຫຼັງ ຫຼິ້ນ ໜຶ່ງ ໝູ່ ຢູ່ ຝົນ ປີ້ ຟ້າ ເຟີ້ ໃຫຍ່ ໄກ່ ໂຮງຮຽນ ເຮືອ ເບຍ ເຢັນ ປື້ມ ໐໑໒໓໔໕໖໗໘໙ ໆ ຯ"),
    "thai": dict(
    code="Thai", ocr="tha", letters=THAI, words="/usr/share/hunspell/th_TH.dic", ref="บ", joined=False, bases=THAI[:46],
    trusted=[FREE + f for f in ("noto/NotoLoopedThai-Regular.ttf", "tlwg/Loma.ttf", "tlwg/Garuda.ttf", "tlwg/Norasi.ttf", "tlwg/Laksaman.ttf")],
    marks=[*MARKS_TH, *(v + t for v in "ัิีึื" for t in "่้๊๋"), *(v + t for v in "ุู" for t in "่้๊๋"), "ิ์", "ุ์", "่ำ", "้ำ"], room=(-600, 1400),
    # The start of the Universal Declaration of Human Rights, and words with every kind of stack
    pointed="มนุษย์ทั้งหลายเกิดมามีอิสระและเสมอภาคกันในเกียรติศักดิ์และสิทธิ ต่างมีเหตุผลและมโนธรรม และควรปฏิบัติต่อกันด้วยเจตนารมณ์แห่งภราดรภาพ "
            "ฟ้าผ่า ฝั่ง ปู่ ปี่ ป้า ที่ ซึ้ง ญี่ปุ่น ฐานุ กฎุมพี น้ำ ย่ำ ฟื้น เกี๊ยะ ก๋วยเตี๋ยว เปิ้ล ฤๅษี ใหญ่ ไม้ ก็ เป็น ๑๒๓๔๕๖๗๘๙๐ ๆ ฯ"),
    "arabic": dict(
    code="Arab", ocr="ara", letters=[chr(u) for u in (*range(0x621, 0x63B), *range(0x641, 0x64B))], words="tesseract:ara", ref="ب",
    trusted=[FREE + f for f in ("noto/NotoSansArabic-Regular.ttf", "vazirmatn/Vazirmatn-Regular.ttf", "noto/NotoKufiArabic-Regular.ttf", "noto/NotoNaskhArabic-Regular.ttf", "dejavu/DejaVuSans.ttf")],
    marks=[*range(0x64B, 0x653), 0x670], room=(-740, 1375),                 # the line of Noto Sans Arabic
    # The start of the Universal Declaration of Human Rights, and lines of Persian and Urdu
    pointed="يُولَدُ جَمِيعُ النَّاسِ أَحْرَارًا وَمُتَسَاوِينَ فِي الكَرَامَةِ وَالحُقُوقِ، وَقَدْ وُهِبُوا عَقْلًا وَضَمِيرًا وَعَلَيْهِمْ أَنْ يُعَامِلَ بَعْضُهُمْ بَعْضًا بِرُوحِ الإِخَاءِ "
            "تمام ابنای بشر آزاد به دنیا می‌آیند و از لحاظ حیثیت و حقوق با هم برابرند گچ پژوهش "
            "تمام انسان آزاد اور حقوق و عزت کے اعتبار سے برابر پیدا ہوئے ہیں ٹھیک ڈاکٹر لڑکی"),
    "korean": dict(
    code="Hang", ocr="kor", small=[11, 11.5, 12, 12.5, 13], letters=KS, words="nfc:/usr/share/hunspell/ko.dic", ref="가", rivals=lookalikes,
    trusted=[NANUM + "Gothic.ttf", NANUM + "SquareRoundR.ttf", NANUM + "Myeongjo.ttf", FREE + "unfonts-core/UnDotum.ttf", FREE + "baekmuk/dotum.ttf"],
    pointed="모든 인간은 태어날 때부터 자유로우며 그 존엄과 권리에 있어 동등하다 인간은 천부적으로 이성과 양심을 부여받았으며 서로 형제애의 정신으로 행동하여야 한다"),
    "georgian": dict(
    code="Geor", ocr="kat", letters=[chr(u) for u in range(0x10D0, 0x10F1)], words="tesseract:kat", ref="ი",
    trusted=[FREE + "dejavu/DejaVuSans.ttf", FREE + "dejavu/DejaVuSerif.ttf", FREE + "freefont/FreeSans.ttf", BPG + "Sans_Medium_GPL&GNU.ttf", BPG + "Ingiri_GPL&GNU.ttf"],
    pointed="ყველა ადამიანი იბადება თავისუფალი და თანასწორი თავისი ღირსებითა და უფლებებით მათ მინიჭებული აქვთ გონება და სინდისი და ერთმანეთის მიმართ უნდა იქცეოდნენ ძმობის სულისკვეთებით"),
    "armenian": dict(
    code="Armn", ocr="hye", letters=[chr(u) for u in (*range(0x531, 0x557), *range(0x561, 0x587))], words="aspell:hy", ref="\u0578", 
    trusted=[FREE + f for f in ("dejavu/DejaVuSans.ttf", "dejavu/DejaVuSerif.ttf", "freefont/FreeSans.ttf", "freefont/FreeSerif.ttf")],
    pointed="Բոլոր մարդիկ ծնվում են ազատ ու հավասար իրենց արժանապատվությամբ ու իրավունքներով։ Նրանք ունեն բանականություն ու խիղճ՝ միմյանց պետք է եղբայրաբար վերաբերվեն։"),
    "hebrew": dict(
    code="Hebr", ocr="heb", letters=[chr(u) for u in range(0x5D0, 0x5EB)], words="/usr/share/hunspell/he_IL.dic",
    trusted=[CULMUS + f for f in ("SimpleCLM-Medium.ttf", "MiriamCLM-Book.ttf", "NachlieliCLM-Light.otf", "FrankRuehlCLM-Medium.ttf",
                                  "DavidCLM-Medium.otf", "HadasimCLM-Regular.ttf")],
    # The start of Genesis, with vowel points (public domain), for the marks
    pointed="בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ׃ וְהָאָרֶץ הָיְתָה תֹהוּ וָבֹהוּ וְחֹשֶׁךְ עַל־פְּנֵי תְהוֹם וְרוּחַ אֱלֹהִים מְרַחֶפֶת עַל־פְּנֵי הַמָּיִם׃ "
            "וַיֹּאמֶר אֱלֹהִים יְהִי אוֹר וַיְהִי־אוֹר׃ וַיַּרְא אֱלֹהִים אֶת־הָאוֹר כִּי־טוֹב וַיַּבְדֵּל אֱלֹהִים בֵּין הָאוֹר וּבֵין הַחֹשֶׁךְ׃")}


def config(script):
    """The checks' settings: in SCRIPTS, or for the smaller scripts QA in script_<name>.py. A trusted font is a path under /usr/share/fonts/truetype, or npm/<name>."""
    if script in SCRIPTS:
        return SCRIPTS[script]
    import importlib
    c = dict(importlib.import_module(f"script_{script}").QA)
    every = [NPM + f[4:] + ".ttf" if f.startswith("npm/") else FREE + f for f in c["trusted"]]; here = [f for f in every if os.path.exists(f)]
    c["every_trusted"] = every; c["trusted"] = here or every         # compare with the fonts that could be fetched; with none, the check stops
    if here and here != every:
        print("not compared with, because the font is not here:", ", ".join(os.path.basename(f) for f in every if f not in here), file=sys.stderr)
    return c


class Face:
    """A font at one weight and size, drawn with HarfBuzz and Skia."""

    def __init__(self, path, wght=None, opsz=None):
        self.hb = hb.Font(hb.Face(hb.Blob.from_file_path(path))); self.upem = self.hb.face.upem
        self.names = TTFont(path).getGlyphOrder()
        if wght:
            self.hb.set_variations({"wght": wght, "opsz": opsz or 16})
        self.cache = {}

    def path(self, gid):
        if gid not in self.cache:
            p = skia.Path()
            fn = hb.DrawFuncs()
            fn.set_move_to_func(lambda x, y, d: p.moveTo(x, y)); fn.set_line_to_func(lambda x, y, d: p.lineTo(x, y))
            fn.set_quadratic_to_func(lambda a, b, x, y, d: p.quadTo(a, b, x, y))
            fn.set_cubic_to_func(lambda a, b, c, e, x, y, d: p.cubicTo(a, b, c, e, x, y)); fn.set_close_path_func(lambda d: p.close())
            self.hb.draw_glyph(gid, fn, None); self.cache[gid] = p
        return self.cache[gid]

    def shape(self, text):
        """[(glyph id, cluster, x, y)] and the width, in font units."""
        b = hb.Buffer(); b.add_str(text); b.guess_segment_properties()
        if b.script == "Hung":                              # HarfBuzz leaves the direction open, because old texts run both ways
            b.direction = "rtl"
        hb.shape(self.hb, b)
        x, out = 0, []
        for g, p in zip(b.glyph_infos, b.glyph_positions):
            out.append((g.codepoint, g.cluster, x + p.x_offset, p.y_offset)); x += p.x_advance
        return out, x

    def whole(self, text):
        """The drawing of one letter. Some published fonts put a letter together from two parts, such as ii from i and a length mark: both count."""
        run = self.shape(text)[0]; circle = self.hb.get_nominal_glyph(0x25CC)
        if len(run) == 1 or not all(g for g, *_ in run) or circle in [g for g, *_ in run]:
            return self.path(run[0][0])
        p = skia.Path()
        for g, _, x, y in run:
            p.addPath(self.path(g), x, y)
        return p

    def draw(self, c, text, right, y, px):
        run, w = self.shape(text); s = px / self.upem
        for g, _, gx, gy in run:
            c.save(); c.translate(right + (gx - w) * s, y - gy * s); c.scale(s, -s)
            c.drawPath(self.path(g), skia.Paint(AntiAlias=True)); c.restore()


def complete(cfg, path):
    want = {ord(c) for c in cfg.get("wanted", ())} or {u for u in range(0x110000) if ud.script(chr(u)) == cfg["code"] and ud.category(chr(u)) not in ("Cn", "Co")}
    miss = want - set(TTFont(path).getBestCmap())
    print(f"1 complete: {len(want) - len(miss)} of {len(want)} characters", "PASS" if not miss else "missing " + " ".join(f"{u:04X}" for u in sorted(miss)))
    return not miss


def word_list(cfg, n):
    good = set(cfg["letters"]) | set("".join(cfg["marks"]) if cfg.get("joined") is False else "")
    if re.search(r"^[^/:]+$", cfg["words"]):              # no word list is published: the words themselves
        return cfg["words"].split()
    if cfg["words"].startswith("aspell:"):
        text = subprocess.run(["aspell", "-d", cfg["words"][7:], "--encoding=utf-8", "dump", "master"], capture_output=True).stdout.decode("utf8", "ignore")
    elif cfg["words"].startswith("tesseract:"):       # no Georgian spelling list is packaged; every font reads the same words, so the comparison is fair
        with tempfile.TemporaryDirectory() as d:
            data = glob.glob(f"/usr/share/tesseract-ocr/*/tessdata/{cfg['words'][10:]}.traineddata")[0]
            subprocess.run(["combine_tessdata", "-u", data, f"{d}/x."], capture_output=True, check=True)
            subprocess.run(["dawg2wordlist", f"{d}/x.lstm-unicharset", f"{d}/x.lstm-word-dawg", f"{d}/w"], capture_output=True, check=True)
            text = open(f"{d}/w", encoding="utf8").read()
    elif cfg["words"].startswith("nfc:"):              # stored as separate letters
        text = ud.normalize("NFC", open(cfg["words"][4:], encoding="utf8").read())
    else:
        text = open(cfg["words"], encoding="utf8").read()
    ws = {l.split("/")[0].strip() for l in text.splitlines()}
    ws = sorted(w for w in ws if 2 <= len(w) <= 9 and set(w) <= good)
    return random.Random(7).sample(ws, min(n, len(ws)))


def distance(a, b):
    """Edit steps from a to b, as [(wanted, read)]."""
    D = np.zeros((len(a) + 1, len(b) + 1), int); D[:, 0] = range(len(a) + 1); D[0] = range(len(b) + 1)
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            D[i, j] = min(D[i - 1, j] + 1, D[i, j - 1] + 1, D[i - 1, j - 1] + (a[i - 1] != b[j - 1]))
    out, i, j = [], len(a), len(b)
    while i or j:
        if i and j and D[i, j] == D[i - 1, j - 1] + (a[i - 1] != b[j - 1]):
            if a[i - 1] != b[j - 1]:
                out.append((a[i - 1], b[j - 1]))
            i -= 1; j -= 1
        elif i and D[i, j] == D[i - 1, j] + 1:
            out.append((a[i - 1], "")); i -= 1
        else:
            out.append(("", b[j - 1])); j -= 1
    return out


def ocr(cfg, face, words, px, zoom):
    """Misread letters per 1,000, and what they were read as. zoom: how much the page is enlarged before reading (below 0: one line only). cfg "leading": line height for every font, for scripts with deep stacks."""
    alone, zoom = zoom < 0, abs(zoom)
    lines = [" ".join(words[i:i + 7]) for i in range(0, len(words), 7)]
    W, lh = int(max(face.shape(l)[1] for l in lines) * px / face.upem + px * 4), int(px * cfg.get("leading", 1.8))
    s = skia.Surface(W, lh * len(lines) + lh); c = s.getCanvas(); c.clear(skia.ColorWHITE)
    for i, l in enumerate(lines):
        face.draw(c, l, W - px * 2, lh * (i + 1), px)
    im = s.makeImageSnapshot()
    if zoom != 1:
        im = im.resize(int(W * zoom), int(im.height() * zoom), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    with tempfile.NamedTemporaryFile(suffix=".png") as f:
        im.save(f.name, skia.kPNG)
        t = subprocess.run(["tesseract", f.name, "-", "-l", cfg["ocr"], "--psm", "7" if alone else "6", "--dpi", "300"], capture_output=True, text=True, env={**os.environ, "OMP_THREAD_LIMIT": "1"}).stdout
    got = [" ".join(l.split()) for l in t.splitlines() if l.strip()]
    good = set(cfg["letters"]) | set("".join(cfg["marks"]) if cfg.get("joined") is False else "") | {"\u09bc", "\u09d7"}
    split = (lambda t: ud.normalize("NFD", t)) if cfg["code"] == "Beng" else str      # a letter with a dot can be written as one character or two
    if cfg["code"] == "Mlym":                              # a final consonant can also be written as a letter and the no-vowel sign, and the recogniser does
        final = str.maketrans({"ൺ": "ണ്", "ൻ": "ന്", "ർ": "ര്", "ൽ": "ല്", "ൾ": "ള്", "ൿ": "ക്"}); split = lambda t: t.translate(final)
    keep = lambda t: "".join(ch for ch in split(t).replace("\u0E33", "\u0E4D\u0E32").replace("\u0EB3", "\u0ECD\u0EB2").replace("ໜ", "ຫນ").replace("ໝ", "ຫມ") if ch in good)
    bad = []; lost = lambda d: sum(1 for _, x in d if not x) > 3
    if len(got) == len(lines):
        for a, b in zip(lines, got):
            d = distance(keep(a), keep(b))
            if cfg.get("again") and lost(d) and " " in a:
                d = min([d, [e for w in a.split() for e in ocr(cfg, face, [w], px, -zoom)[1]]], key=len)
            bad += d
    elif cfg.get("again") and (not alone or " " in lines[0]):        # Bengali: whole lines go missing at every size, so read line by line, and a line with a gap word by word
        bad = [b for l in (lines if len(lines) > 1 else lines[0].split()) for b in ocr(cfg, face, l.split(), px, -zoom)[1]]
    elif not alone:                                        # it lost or split a line of the page: read line by line, at three sizes, because it also loses single lines at random
        bad = [b for l in lines for b in min((ocr(cfg, face, l.split(), px, -zoom * f)[1] for f in (1, 0.75, 1.5)), key=len)]
    else:
        bad = distance(keep("".join(lines)), keep("".join(got)))
    return 1000 * len(bad) / len(keep("".join(lines))), bad


def _ocr_job(j):
    (script, path, wght, opsz, words, px, zoom) = j
    return ocr(config(script), Face(path, wght, opsz), words, px, zoom)


def _images(face, letters, ref, px, own=False):
    """Every letter as gray pixels with letters of one height (0.72 px size), each at four places between two pixels.
    own (own_box in a script's QA): the reference letter's own box gives the size and the foot, for scripts whose published font sets its letters off the baseline."""
    b = face.path(face.shape(ref)[0][0][0]).computeTightBounds(); foot = b.top() if own else 0; k = 0.72 * px / (b.bottom() - foot); n = int(px * 2.4); out = []
    for c in letters:
        p = face.whole(c); r = p.computeTightBounds(); row = []
        for sx, sy in ((0, 0), (.5, 0), (0, .5), (.5, .5)):
            s = skia.Surface(n, n); g = s.getCanvas(); g.translate(n // 2 + sx, round(n * .68) + sy); g.scale(k, -k); g.translate(-(r.left() + r.right()) / 2, -foot)
            g.drawPath(p, skia.Paint(AntiAlias=True)); a = s.makeImageSnapshot().toarray()[:, :, 3].astype("f4"); row.append(a)
        out.append(row)
    return np.array(out)


def twins(cfg):
    """Pairs of letters that every trusted font draws alike, such as the Javanese digits that are also letters. Taking one for the other is no mistake.
    A small letter that repeats its own capital, as c does with C, counts as one too: only its size tells them apart, and the letters beside it show that."""
    L = cfg["letters"]; out = None
    for t in cfg["trusted"]:
        v = _images(Face(t), L, cfg.get("ref", "\u05D1"), 40, cfg.get("own_box"))[:, 0].reshape(len(L), -1); v = v - v.mean(1)[:, None]; v /= np.maximum(np.linalg.norm(v, axis=1), 1e-6)[:, None]
        m = v @ v.T; at = {c: i for i, c in enumerate(L)}
        for c, i in at.items():
            k = at.get(c.swapcase(), i); m[i, k] = 1 if m[i, k] > 0.8 else m[i, k]
        i, j = np.nonzero(np.triu(m > 0.985, 1)); pairs = {frozenset((L[a], L[b])) for a, b in zip(i, j)}; out = pairs if out is None else out & pairs
    return out


def matching(cfg, path):
    """For scripts that no text recogniser knows. Every letter is drawn small, softened, and matched against every letter of a trusted font.
    Passes when Arbux Regular is misread no more often than the trusted fonts are by one another (or than 1 letter in 20 with one trusted font)."""
    L = cfg["letters"]; sizes = (12, 16, 40); T = cfg["trusted"]; short = lambda f: os.path.basename(f).split(".")[0]
    held = lambda f: _images(Face(f), L, cfg["ref"], 40, cfg.get("own_box")).any((1, 2, 3)) & (lambda cmap: np.array([all(ord(x) in cmap for x in c) for c in L]))(TTFont(f).getBestCmap()); has = {f: held(f) for f in [path, *T]}      # a font is not asked about a letter it lacks
    other = {c for cs in cfg.get("differs", ()) for c in cs}; has.update({f: has[f] & np.array([c not in other for c in L]) for f in T})      # nor about one it draws in another style: differs in a script's QA is {letters: why}
    same = twins(cfg); who = [(f"Arbux {w}", path, w) for w in (200, 400, 700, 800)] + [(short(f), f, None) for f in T]; rate = {}; wrong = {w[0]: collections.Counter() for w in who}
    for px in sizes:
        soft = lambda a: ndimage.gaussian_filter(a, (0,) * (a.ndim - 2) + (px / 16,) * 2)
        flat = lambda a: (lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-6))(a.reshape(*a.shape[:-2], -1) - a.mean((-1, -2))[..., None])
        plate = {f: flat(np.array([soft(_images(Face(f), L, cfg["ref"], px, cfg.get("own_box"))[:, i]) for i in range(4)])) for f in T}
        for name, f, w in who:
            me = flat(soft(_images(Face(f, w, max(5, min(72, px))), L, cfg["ref"], px, cfg.get("own_box"))[:, 0])); got = []
            for t in T:
                if t == f:
                    continue
                score = np.max([me @ q.T for q in plate[t]], axis=0); score[:, ~has[t]] = -9; best = score.argmax(1); best[~(has[f] & has[t])] = np.nonzero(~(has[f] & has[t]))[0]; best = np.array([i if frozenset((L[i], L[j])) in same else j for i, j in enumerate(best)]); got.append(np.sum(best != np.arange(len(L))) / max(1, np.sum(has[f] & has[t])) * 1000)
                wrong[name].update((L[i], L[j]) for i, j in enumerate(best) if i != j)
            rate.setdefault(name, []).append(np.mean(got) if got else None)
    print(f"2 matching (no text recogniser knows this script): letters per 1,000 that look most like another letter of a trusted font, {len(L)} letters, at " + ", ".join(f"{p}px" for p in sizes))
    for name, r in rate.items():
        print(f"  {name:22}" + "".join(f"{x:8.1f}" if x is not None else "       -" for x in r) + "   " + "  ".join(f"{a}>{b} {k}" for (a, b), k in wrong[name].most_common(8)))
    rest = [r for n, r in rate.items() if not n.startswith("Arbux") and r[0] is not None]
    ref = np.median(rest, axis=0) if rest else [50 - 3 / 1.25] * 3; ok = all(a <= max(b * 1.25, b + 1000 / len(L) + 1) for a, b in zip(rate["Arbux 400"], ref))
    print("  Regular against " + ("the middle trusted font" if rest else "the fixed limit") + ":", "PASS" if ok else "FAIL", [round(float(x), 1) for x in ref])
    return ok


def reading(script, cfg, path, n):
    if not cfg.get("ocr"):
        if len(cfg["letters"]) > 3000:
            print("2 reading: no word list uses mainly these characters. Check 3 compares each one with its closest look-alikes"); return True
        return matching(cfg, path)
    from multiprocessing import Pool
    words = word_list(cfg, n); sizes = [(12, 4), (16, 3), (40, 1)]; near = cfg.get("small", [12])       # sizes that count together as 12px
    who = [(f"Arbux {w}", path, w) for w in (200, 400, 700, 800)] + [(os.path.basename(f).split(".")[0], f, None) for f in cfg["trusted"]]
    jobs = [(script, f, w, max(5, min(72, px)), words, px, z) for _, f, w in who for px, z in sizes]
    more = [(script, f, w, px, words, px, 4) for _, f, w in who for px in near if px != 12]
    with Pool() as pool:
        res = pool.map(_ocr_job, jobs + more, chunksize=1)
    k = len(more) // len(who)
    for i in range(len(who) if k else 0):                  # 12px: the average with its neighbours
        same = [res[i * len(sizes)], *res[len(jobs) + i * k:len(jobs) + (i + 1) * k]]; res[i * len(sizes)] = (sum(x[0] for x in same) / len(same), same[0][1])
    print(f"2 reading: misread letters per 1,000, {len(words)} dictionary words, at " + ", ".join(f"{p}px" for p, _ in sizes) + (f" (12px is the average of {near[0]} to {near[-1]}px)" if k else ""))
    rate = {}
    for i, (name, _, w) in enumerate(who):
        r = res[i * len(sizes):(i + 1) * len(sizes)]; rate[name] = [x[0] for x in r]
        mix = collections.Counter(b for x in r for b in x[1]).most_common(6)
        print(f"  {name:22}" + "".join(f"{x[0]:8.1f}" for x in r) + "   " + "  ".join(f"{a or '+'}>{b or '-'} {k}" for (a, b), k in mix))
    ref = np.median([v for k, v in rate.items() if not k.startswith("Arbux") and k not in cfg.get("taught", ())], axis=0)
    ok = all(a <= max(b * 1.25, b + 3) for a, b in zip(rate["Arbux 400"], ref))
    print("  Regular against the middle trusted font" + (" the recogniser did not learn from" if "taught" in cfg else "") + ":", "PASS" if ok else "FAIL", [round(x, 1) for x in ref])
    return ok


def rasters(face, letters, ref, square=False, n=128, pad=0, common=()):
    """{letter: its ink on a grid}. Scaled so a letter of normal height (ref) fills 60% (45% where capitals are taller), and so that
    capitals and small letters each have the same middle width in every font: a narrower design is not a wrong letter. pad: more room on every side, for scripts whose letters reach far beyond the line.
    common: the letters that every font has, for that middle width."""
    path = {c: face.whole(c) for c in letters}; box = {c: p.computeTightBounds() for c, p in path.items()}
    if square:                                             # every font's square, the edges only one syllable in ten passes, on the same frame
        x0, y0, x1, y1 = (np.percentile([getattr(b, side)() for b in box.values()], p) for side, p in (("left", 10), ("top", 10), ("right", 90), ("bottom", 90))); out = {}
        for c in letters:
            s = skia.Surface(n, n); g = s.getCanvas(); g.translate(n * 0.1, n * 0.9); g.scale(n * 0.8 / (x1 - x0), -n * 0.8 / (y1 - y0)); g.translate(-x0, -y0)
            g.drawPath(path[c], skia.Paint(AntiAlias=True)); out[c] = s.makeImageSnapshot().toarray()[:, :, 3] > 100
        return out
    b = box[ref]; high = b.bottom() - b.top(); tall = ref == "ප"; k = n * (0.45 if any(c.isupper() for c in letters) else 0.5 if tall else 0.6) / high; out = {}
    wide = {up: np.median([box[c].width() for c in common or letters if c.isupper() == up] or [1]) for up in (True, False)}
    for c in letters:
        r = box[c]; kx = k * high * (1.15 if c.isupper() else 0.9) / wide[c.isupper()]
        s = skia.Surface(n + 2 * pad, n + 2 * pad); g = s.getCanvas(); g.translate(pad, pad); g.translate(n / 2, n * (0.76 if tall else 0.72)); g.scale(kx, -k); g.translate(-(r.left() + r.right()) / 2, -b.top())
        g.drawPath(path[c], skia.Paint(AntiAlias=True)); out[c] = s.makeImageSnapshot().toarray()[:, :, 3] > 100
    return out


def topo(a):
    lab, parts = ndimage.label(a, np.ones((3, 3))); sizes = ndimage.sum(a, lab, range(1, parts + 1))
    bg, nb = ndimage.label(~np.pad(a, 1))
    return int((np.atleast_1d(sizes) > 6).sum()), sum(1 for i in range(2, nb + 1) if (bg == i).sum() > 6)


def compare(L, mine, others, rivals=None, holes=False, near=1.0, same=()):
    """{letter: why it looks unlike the same letter in the other fonts}. rivals(l): the letters it could be taken for, or all.
    holes: count holes only. In Korean it is a matter of style whether the letters of a syllable touch.
    near: how much closer the wrong letter must be. Below 1, a tie does not count."""
    field = lambda a: ndimage.distance_transform_edt(~a).astype("f4")
    far = lambda v: np.partition(v, k := int(len(v) * 0.93))[k] if len(v) else 99
    # In a crowded square a whole missing stroke hardly moves the average, but the worst 7% of the ink shows it at once
    apart = (lambda a, b: max(far(a), far(b)) + (a.mean() + b.mean()) / 2) if holes else (lambda a, b: (a.mean() + b.mean()) / 2)
    F = [{m: field(o[m]) for m in L if m in o} for o in others]; spots = [{m: np.flatnonzero(o[m]) for m in L if m in o} for o in others]; out = {}
    for l in L:
        if l not in mine or not any(l in o for o in others):
            continue                                   # nothing to compare with
        a = mine[l]; fa = field(a).ravel(); at = np.flatnonzero(a); why = []
        kind = (lambda q: topo(q)[1]) if holes else topo; votes = collections.Counter(kind(o[l]) for o in others if l in o); t = kind(a)
        if t not in votes:
            why.append(f"parts/holes {t}, trusted {dict(votes)}")
        d = {m: np.median(v) for m in (rivals(l) if rivals else L) if (v := [apart(fa[p[m]], f[m].ravel()[at]) for p, f in zip(spots, F) if m in p and len(p[m])])}
        best = min(d, key=d.get)
        if l in d and best != l and d[best] < d[l] * near and frozenset((l, best)) not in same:
            why.append(f"closest to {best} ({d[best]:.2f}), itself {d[l]:.2f}")
        if why:
            out[l] = "; ".join(why)
    return out


def shapes_many(cfg, path):
    """The shape check for thousands of characters: each is held against the same one and its 8 closest rivals in every trusted font, one character at a time."""
    from multiprocessing import get_context
    global _one
    L = cfg["letters"]; near = cfg["rivals"]; faces = [Face(path, 400, 16)] + [Face(f) for f in cfg["trusted"]]; n = 96; frames = []
    for f in faces:                                        # the square that nearly all characters of this font fill, as in rasters()
        box = [f.path(f.shape(c)[0][0][0]).computeTightBounds() for c in L[::25]]
        frames.append([np.percentile([getattr(b, side)() for b in box], q) for side, q in (("left", 10), ("top", 10), ("right", 90), ("bottom", 90))])
    if cfg.get("charts"):                                  # rare Chinese: two national forms from Unicode's charts stand in for the fonts that lack these characters
        import han_charts
        held = han_charts.forms(set(L)); pics = [{c: v[k] > 110 for c, v in held.items() if len(v) > k} for k in (0, 1)]; faces += [p for p in pics if p]
        for p in faces[len(frames):]:
            box = [(x.min(), y.min(), x.max(), y.max()) for c in list(p)[::25] for y, x in [np.nonzero(p[c])]]; frames.append([np.percentile([b[i] for b in box], q) for i, q in enumerate((10, 10, 90, 90))])

    def ink(k, c):
        f = faces[k]; x0, y0, x1, y1 = frames[k]
        if isinstance(f, dict):
            if c not in f:
                return None
            at = lambda a, b, size: np.clip(np.round(a + (np.arange(n) / n - 0.1) / 0.8 * (b - a)), 0, size - 1).astype(int); p = f[c]; return p[np.ix_(at(y0, y1, p.shape[0]), at(x0, x1, p.shape[1]))]
        g = f.shape(c)[0][0][0]
        if not g:
            return None
        s = skia.Surface(n, n); d = s.getCanvas(); d.translate(n * 0.1, n * 0.9); d.scale(n * 0.8 / (x1 - x0), -n * 0.8 / (y1 - y0)); d.translate(-x0, -y0)
        d.drawPath(f.path(g), skia.Paint(AntiAlias=True)); f.cache.clear(); return s.makeImageSnapshot().toarray()[:, :, 3] > 100
    field = lambda a: ndimage.distance_transform_edt(~a).astype("f4")
    far = lambda v: np.partition(v, k := int(len(v) * 0.93))[k] if len(v) else 99

    def one(c):
        R = near(c)[:9]; A = {(k, m): ink(k, m) for k in range(len(faces)) for m in (R if k else [c])}; F = {k: field(a) for k, a in A.items() if a is not None}; out = []
        for me in range(len(faces)):                        # ours, then each trusted font against the others
            a, fa = A[me, c], F.get((me, c)); others = [k for k in range(1, len(faces)) if k != me]
            if a is None:
                out.append(None); continue
            d = {}
            for m in R:
                v = [max(far(x), far(y)) + (x.mean() + y.mean()) / 2 for k in others if A[k, m] is not None for x, y in [(fa[A[k, m]], F[k, m][a])]]
                if v:
                    d[m] = np.median(v)
            best = min(d, key=d.get) if c in d else c; out.append(best if best != c else "")
        return c, out
    _one = one
    with get_context("fork").Pool() as pool:
        res = pool.map(_one_job, L, chunksize=40)
    odd = [(c, o[0]) for c, o in res if o[0]]; usual = [sum(bool(o[k]) for _, o in res) for k in range(1, len(faces))]; seen = [sum(o[k] is not None for _, o in res) for k in range(1, len(faces))]
    print(f"3 shape: characters that look more like another one than like themselves in the trusted fonts\n  " + " ".join(f"{c}>{b}" for c, b in odd))
    print(f"  Arbux {len(odd)} of {len(L)}, each trusted font against the rest " + ", ".join(f"{u} of {s}" for u, s in zip(usual, seen)))
    return len(odd) / len(L) > np.median([u / s for u, s in zip(usual, seen) if s])


def _one_job(c): return _one(c)


def shapes(cfg, path):
    """Passes when no more letters stand out than in a trusted font held against the others, which is what taste alone does."""
    if len(cfg["letters"]) > 3000:
        return shapes_many(cfg, path)
    L = cfg["letters"]; ref = cfg.get("ref", "\u05D1")
    near = cfg.get("rivals"); h = near is not None
    pad = cfg.get("pad", 0); same = twins(cfg) if not h else ()
    cmaps = [TTFont(f).getBestCmap() for f in cfg["trusted"]]; other = {c for cs in cfg.get("differs", ()) for c in cs}; held = [{l for l in L if all(ord(x) in m for x in l) and l not in other} for m in cmaps]
    common = [l for l in L if all(l in k for k in held)]; kw = dict(square=h, pad=pad, common=common)
    refs = [{l: a for l, a in rasters(Face(f), L, ref, **kw).items() if l in k} for f, k in zip(cfg["trusted"], held)]; me = rasters(Face(path, 400, 16), L, ref, **kw)
    alone = [l for l in L if not any(l in q for q in refs) and l not in other]
    for cs, why in cfg.get("differs", {}).items():
        print("  not compared:", " ".join(cs), "-", why)
    if alone:
        print("  not compared, because no trusted font has them:", " ".join(alone))
    jobs = [(L, me, refs, near, h, 1.0, same)] + [(L, q, refs[:i] + refs[i + 1:], near, h, 1.0, same) for i, q in enumerate(refs)]
    if len(L) > 200:
        from multiprocessing import Pool
        with Pool() as pool:
            odd, *usual = pool.starmap(compare, jobs, chunksize=1)
    else:
        odd, *usual = [compare(*j) for j in jobs]
    usual = [len(u) for u in usual]
    print("3 shape: letters to look at" + (f" ({len(same)} pairs are the same shape in every trusted font: " + " ".join(sorted("".join(sorted(p)) for p in same)) + ")" if same else ""))
    for l, why in list(odd.items())[:60]:
        print(f"  {l} {ud.name(l)}: {why}")
    print(f"  {len(L) - len(odd)} of {len(L)} match in parts, holes and nearest letter; standing out: Arbux {len(odd)}, each trusted font against the rest {usual}")
    if len(refs) == 1:                                     # one font can't show whether a small ring that closes is taste or a mistake: only the nearest letter counts
        odd = [l for l, why in odd.items() if "closest" in why]; print(f"  one trusted font: {len(odd)} closest to another letter, at most 1 in 20 allowed ({len(L) // 20})"); return len(odd) > len(L) // 20
    return len(odd) > np.median(usual)


def simple(p):
    """The shape without overlaps, or as it is where Skia gives up."""
    try:
        return skia.Simplify(p) or p
    except RuntimeError:
        return p


def min_gap(a, b, step=4):
    """Smallest distance between two shapes, in font units (measured on a grid of `step`)."""
    r, q = a.computeTightBounds(), b.computeTightBounds()
    x0, y0 = min(r.left(), q.left()), min(r.top(), q.top()); W, H = (int(max(r.right(), q.right()) - x0) // step + 3, int(max(r.bottom(), q.bottom()) - y0) // step + 3)
    ink = []
    for p in (a, b):
        s = skia.Surface(W, H); c = s.getCanvas(); c.scale(1 / step, 1 / step); c.translate(step - x0, step - y0); c.drawPath(p, skia.Paint())
        ink.append(s.makeImageSnapshot().toarray()[:, :, 3] > 127)
    return ndimage.distance_transform_edt(~ink[0])[ink[1]].min() * step


def squares(path, limit=25):
    """Korean: the letters inside a syllable must stay apart. Every pair of parts that meet, at the weights and sizes below."""
    from script_korean import SYLLABLES
    meet = {}
    for cp, p in SYLLABLES.items():
        for i in range(len(p)):
            for q in p[i + 1:]:
                meet.setdefault((p[i], q), chr(cp))
    bad = collections.defaultdict(dict)
    for w, o in ((200, 16), (400, 16), (800, 16), (800, 5)):
        f = Face(path, w, o); full = {n: i for i, n in enumerate(f.names)}
        step = 5; ink = {}
        for n in {x for k in meet for x in k}:
            s = skia.Surface(190, 200); c = s.getCanvas(); c.scale(1 / step, 1 / step); c.translate(15, 110); c.drawPath(f.path(full[n]), skia.Paint())
            ink[n] = s.makeImageSnapshot().toarray()[:, :, 3] > 127
        far = {n: ndimage.distance_transform_edt(~a).astype("f4") for n, a in ink.items()}
        for (a, b), c in meet.items():
            g = far[a][ink[b]].min() * step
            if g < limit:
                bad[c][f"{w}/{o}"] = round(float(g))
    print(f"  letters inside syllables: {len(meet)} meeting pairs, 4 weights and sizes,", "all clear" if not bad else f"{len(bad)} closer than {limit} units: " + "  ".join(f"{c} {v}" for c, v in list(bad.items())[:40]))
    return not bad


def _look_job(job): return _look(job)


def crossing(path, words):
    """The words in which a published font also draws one letter or sign through another."""
    f = Face(path); k = 1000 / f.upem; out = set()
    for t in set(words):
        ink = []
        for g, _, x, y in f.shape(t)[0]:
            m = skia.Matrix(); m.setScale(k, k); m.preTranslate(x, y); p = skia.Path(f.path(g)); p.transform(m); ink.append(simple(p))
        for i, a in enumerate(ink):
            for b in ink[i + 1:]:
                if skia.Rect.Intersects(a.computeTightBounds(), b.computeTightBounds()):
                    q = skia.Op(a, b, skia.kIntersect_PathOp)
                    if q and not q.isEmpty() and q.computeTightBounds().width() * q.computeTightBounds().height() > 60 ** 2:      # a whole crossing, not the foot of a stem
                        out.add(t)
    return out


def real_text(cfg, path, n, script=None, at=((200, 16), (400, 16), (400, 5), (800, 16), (800, 5)), found=None):
    """at: weights and sizes to look at. found: a dictionary that gets the faulty words of each kind (tools/fit_overseas.py)."""
    attached = getattr(__import__(f"script_{script}"), "ATTACHED", set()) if script else set()      # signs that run on from their letter's stem
    TT = TTFont(path); marks = {g for g, k in TT["GDEF"].table.GlyphClassDef.classDefs.items() if k == 3} if "GDEF" in TT and TT["GDEF"].table.GlyphClassDef else set()
    bad = collections.Counter(); ex = {}
    heb = cfg["code"] == "Hebr"; rtl = script in bs.RTL; combos, L = [], cfg["letters"][::max(1, len(cfg["letters"]) // 76)]
    pts = [0x5B0, 0x5B1, 0x5B2, 0x5B3, 0x5B4, 0x5B5, 0x5B6, 0x5B7, 0x5B8, 0x5B9, 0x5BB, 0x5BC]
    full = [] if not heb else [l for l in cfg["letters"] if l not in "ךםןףץ"]            # end-of-word letters: only final kaf takes points, and only two
    combos = [l + chr(v) for l in full for v in pts] + [l + "\u05BC" + chr(v) for l in full for v in pts[:-1]]
    combos += ["ך" + d + v for d in ("", "\u05BC") for v in "\u05B0\u05B8" if heb]
    pairs = [a + b for a in L for b in L if not (a.islower() and b.isupper())]
    combos += ["ש" + d + chr(v) for d in "\u05C1\u05C2" for v in pts if heb]
    forms = (("{}", ""),) if cfg.get("joined") is False else (("{}", ""), ("ب{}", ""), ("ب{}", "ب"), ("{}", "ب"))
    combos += [f.format(l) + (v if isinstance(v, str) else chr(v)) + e for l in cfg.get("bases", cfg["letters"]) for v in cfg.get("marks", ()) for f, e in forms]      # each letter in each form, with each mark
    words = cfg["pointed"].split() + word_list(cfg, n) + combos + pairs
    near = set(pairs); low, high = cfg.get("room", (-400, 1200))
    if script == "sinhala":
        import script_sinhala; attached = script_sinhala.ATTACHED
    if cfg.get("hanging"):
        import importlib
        mod = importlib.import_module(f"script_{script}"); attached = getattr(mod, "ATTACHED", set()); under = {(w, o): getattr(mod, "height", lambda p: p.CAP)(bs.params(w, o)) * 0.80 for w in (200, 400, 800) for o in (5, 16)}
    cross = crossing(cfg["trusted"][0], words) if cfg.get("as_published") else set()      # scripts whose deep letters run through what stands below them, in published fonts too
    slab = lambda top: skia.Path().addRect(skia.Rect.MakeLTRB(-9e3, -3e3, 9e3, top))
    def look(job):                                          # one weight and size, a quarter of the words
        (w, o), part = job; bad = collections.Counter(); ex = {}; f = Face(path, w, o)
        for t in words[part::4]:
            run, _ = f.shape(t); cl = [c for _, c, _, _ in run]
            meets = cfg.get("touch") and re.search(cfg["touch"], t) or t in cross
            note = lambda k: k in ("letters touch", "mark touches letter", *cfg.get("may_meet", ())) and meets or (bad.update([k]), ex.setdefault(k, []).append((t, w, o)))
            if any(g == 0 for g, *_ in run):
                note("missing glyph")
            if cl != sorted(cl, reverse=rtl):
                note("wrong direction")
            ink = []
            for g, _, x, y in run:
                m = skia.Matrix(); m.setTranslate(x, y); p = skia.Path(f.path(g)); p.transform(m)
                ink.append((f.names[g] in marks, simple(p), g))
            if cfg.get("hanging"):                         # the headline joins the letters on purpose: look at what is under it
                top = under[w, o]; ink = [(m, (p if m else simple(skia.Op(p, slab(top), skia.kIntersect_PathOp) or skia.Path())), g) for m, p, g in ink]
            if cfg.get("midline"):                         # Ogham: the line runs through the letters on purpose. Look at the strokes above and below it
                q = bs.params(w, o); y = q.W / 2 + (cfg["midline"] - 0.06) / 0.88 * (q.cap - q.W); h = 0.62 * q.W; band = skia.Path().addRect(skia.Rect.MakeLTRB(-9e3, y - h, 9e3, y + h))
                whole = skia.Path()
                for _, i, _ in ink:
                    whole = skia.Op(whole, i, skia.kUnion_PathOp) or whole
                b = whole.computeTightBounds(); line = skia.Path().addRect(skia.Rect.MakeLTRB(b.left() + 60, y - 3, b.right() - 60, y + 3)); gap = skia.Op(line, whole, skia.kDifference_PathOp)
                if not re.search(cfg.get("line_ends", "$^"), t) and gap and not gap.isEmpty():      # and at the line itself: it must run on without a break
                    note("broken line")
                ink = [(m, simple(skia.Op(p, band, skia.kDifference_PathOp) or skia.Path()), g) for m, p, g in ink]
            solid = [i for i, x in enumerate(ink) if not x[0]]; joins = {(i, j) for i, j in zip(solid, solid[1:]) if f.names[ink[j][2]].endswith(JOINED + (".low",)) or cfg.get("ltr") and f.names[ink[i][2]].endswith(JOINED) or f.names[ink[i][2]].endswith((".half", "eyelash")) or "joins" in cfg and cfg["joins"](f.names[ink[i][2]], f.names[ink[j][2]])}      # these two are one stroke
            joins |= {(i, k) for i, j, k in zip(solid, solid[1:], solid[2:]) if f.names[ink[j][2]] == "conn" and {(i, j), (j, k)} <= joins}      # a plain piece of line between two joined letters
            if t in near and not joins and len(ink) > 1:                           # two letters: their ink must stay clearly apart
                gap = min_gap(ink[0][1], ink[1][1])
                if gap < (30 if cfg.get("hanging") else 45):
                    note("letters closer than 45 units")
            for i, (ma, pa, ga) in enumerate(ink):
                b = pa.computeTightBounds()
                if b.bottom() > high or b.top() < low:
                    note("outside the line")
                for j, (mb, pb, gb) in enumerate(ink[i + 1:], i + 1):
                    if (i, j) in joins or f.names[gb].endswith(".join") or mb and not ma and f.names[gb] in attached and i == max(s for s in solid if s < j):
                        continue                               # one stroke, or a sign that hangs on its letter's stem
                    if skia.Rect.Intersects(b, pb.computeTightBounds()):
                        q = skia.Op(pa, pb, skia.kIntersect_PathOp)
                        hung = mb and ma and j == i + 1 and attached and ({f.names[ga], f.names[gb]} <= attached if cfg.get("hanging") else {f.names[ga], f.names[gb]} & attached)      # a sign on the foot of a low letter: only the joint may meet
                        if q and not q.isEmpty() and q.computeTightBounds().width() * q.computeTightBounds().height() > (170 ** 2 if hung else 60):
                            note("mark touches letter" if ma != mb else "marks touch" if ma else "letters touch")
        return bad, ex
    global _look
    _look = look
    from multiprocessing import get_context
    with get_context("fork").Pool() as pool:
        for b, e in pool.imap(_look_job, [(wo, k) for wo in at for k in range(4)], chunksize=1):
            bad.update(b)
            for k, v in e.items():
                ex.setdefault(k, []).extend(v)
    if found is not None:
        found.update(ex); return not bad
    if cross:
        print(f"  {len(cross)} words left out of the touching check: a published font also draws one part through another there")
    print(f"4 real text: {len(words)} words and letter-and-point pairs, 5 weights and sizes:", "PASS" if not bad else dict(bad))
    for k, v in ex.items():
        print(f"  {k}: " + "  ".join(f"{t} ({' '.join('%04X' % ord(c) for c in t)}) {w}/{o}" for t, w, o in v[:14]))
    return not bad and (cfg["code"] != "Hang" or squares(path))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("script"); ap.add_argument("--quick", action="store_true")
    ap.add_argument("--only", type=int, choices=(1, 2, 3, 4)); a = ap.parse_args()
    cfg = config(a.script); path = bs.font_path(a.script); n = 140 if a.quick else 700
    checks = {1: lambda: complete(cfg, path), 2: lambda: reading(a.script, cfg, path, n), 3: lambda: not shapes(cfg, path), 4: lambda: real_text(cfg, path, n, a.script)}
    r = {k: f() for k, f in checks.items() if a.only in (None, k)}
    print("RESULT: " + (f"check {a.only or '1 to 4'}: pass" if all(r.values()) else "needs a look: check " + ", ".join(str(k) for k, x in r.items() if not x)))
    return 0 if all(r.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
