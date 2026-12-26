"""Check 5 for an overseas script: one page where a native reader taps whatever looks wrong, then copies the result.

    python3 tools/make_reader_page.py hebrew      # build/scripts/hebrew-reader-test.html (one file, fonts inside)
    python3 tools/make_reader_page.py small       # the same for all scripts in SMALL on one page, with a list to choose from
    python3 tools/make_reader_page.py ethiopic,canadian,yi      # the same for the scripts named: build/scripts/ethiopic-canadian-yi-reader-test.html

A script with many characters can say how to split them for its readers: READER = {title: characters} in its module.
"""
import base64, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from fontTools.ttLib import TTFont
import build_script as bs

GENESIS = "בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ׃ וְהָאָרֶץ הָיְתָה תֹהוּ וָבֹהוּ וְחֹשֶׁךְ עַל־פְּנֵי תְהוֹם וְרוּחַ אֱלֹהִים מְרַחֶפֶת עַל־פְּנֵי הַמָּיִם׃"
RIGHTS = "כל בני האדם נולדו בני חורין ושווים בערכם ובזכויותיהם. כולם חוננו בתבונה ובמצפון, לפיכך חובה עליהם לנהוג איש ברעהו ברוח של אחווה."
HY = "Բոլոր մարդիկ ծնվում են ազատ ու հավասար իրենց արժանապատվությամբ ու իրավունքներով։ Նրանք ունեն բանականություն ու խիղճ և միմյանց պետք է եղբայրաբար վերաբերվեն։"
KA = "ყველა ადამიანი იბადება თავისუფალი და თანასწორი თავისი ღირსებითა და უფლებებით. მათ მინიჭებული აქვთ გონება და სინდისი და ერთმანეთის მიმართ უნდა იქცეოდნენ ძმობის სულისკვეთებით."
KO = "모든 인간은 태어날 때부터 자유로우며 그 존엄과 권리에 있어 동등하다. 인간은 천부적으로 이성과 양심을 부여받았으며 서로 형제애의 정신으로 행동하여야 한다."
AR = "يولد جميع الناس أحرارًا متساوين في الكرامة والحقوق. وقد وهبوا عقلًا وضميرًا وعليهم أن يعامل بعضهم بعضًا بروح الإخاء."
AR_POINTS = "بِسْمِ اللَّهِ الرَّحْمٰنِ الرَّحِيمِ وُلِدَ النَّاسُ أَحْرَارًا مُتَسَاوِينَ فِي الكَرَامَةِ وَالحُقُوقِ"
FA = "تمام افراد بشر آزاد به دنیا می‌آیند و از لحاظ حیثیت و حقوق با هم برابرند. گل ژاله پنجره چاپ"
UR = "تمام انسان آزاد اور حقوق و عزت کے اعتبار سے برابر پیدا ہوئے ہیں۔ لڑکی ٹھنڈا ڈاک بڑے چھوٹے"
TH = "มนุษย์ ทั้งหลาย เกิดมา มีอิสระ และ เสมอภาค กัน ใน เกียรติศักดิ์ และ สิทธิ ต่าง มี เหตุผล และ มโนธรรม และ ควร ปฏิบัติ ต่อกัน ด้วย เจตนารมณ์ แห่ง ภราดรภาพ"
LO = "ມະນຸດ ທຸກຄົນ ເກີດມາ ມີກຽດ ສັກສີ ສິດທິ ເສລີພາບ ແລະ ຄວາມ ສະເໝີພາບ ເທົ່າທຽມກັນ ທຸກໆຄົນ ມີເຫດຜົນ ແລະ ຄວາມ ຄິດຄວາມເຫັນ ສ່ວນຕົວ"
HI = "सभी मनुष्यों को गौरव और अधिकारों के मामले में जन्मजात स्वतन्त्रता और समानता प्राप्त है। उन्हें बुद्धि और अन्तरात्मा की देन प्राप्त है और परस्पर उन्हें भाईचारे के भाव से बर्ताव करना चाहिए।"
SHAPE = "Is each letter the right shape? Does any look odd, childish or foreign?"
BOLD = "Same question. Look for gaps that close up."
ALIKE = "Tap a group if you had to look twice."
UNEVEN = "Tap any word that looks uneven, too tight or too loose."


def span(a, b): return [chr(u) for u in range(a, b + 1)]


OD = "ସମସ୍ତ ମନୁଷ୍ୟ ଜନ୍ମକାଳରୁ ସ୍ୱାଧୀନ ଏବଂ ମର୍ଯ୍ୟାଦା ଓ ଅଧିକାରରେ ସମାନ ସେମାନଙ୍କଠାରେ ବୁଦ୍ଧି ଓ ବିବେକ ନିହିତ ଅଛି ଏବଂ ସେମାନଙ୍କୁ ପରସ୍ପର ପ୍ରତି ଭ୍ରାତୃତ୍ୱ ମନୋଭାବରେ ବ୍ୟବହାର କରିବା ଉଚିତ"
GU = "સવારે અમે નદી કિનારે ફરવા ગયા. બજારમાં તાજાં શાકભાજી અને ફળ વેચાતાં હતાં. વરસાદ પડે તે પહેલાં બાળકો શાળાએથી ઘરે પાછાં આવ્યાં."
PA = "ਸਵੇਰੇ ਅਸੀਂ ਨਦੀ ਦੇ ਕੰਢੇ ਸੈਰ ਕਰਨ ਗਏ। ਬਾਜ਼ਾਰ ਵਿੱਚ ਤਾਜ਼ੀਆਂ ਸਬਜ਼ੀਆਂ ਅਤੇ ਫਲ ਵਿਕ ਰਹੇ ਸਨ। ਮੀਂਹ ਪੈਣ ਤੋਂ ਪਹਿਲਾਂ ਬੱਚੇ ਸਕੂਲ ਤੋਂ ਘਰ ਮੁੜ ਆਏ।"
BN = "সকালে নদীর ধারে হাঁটতে হাঁটতে আমরা গল্প করছিলাম। বাজারে তাজা মাছ, সবজি আর ফল বিক্রি হচ্ছিল। বৃষ্টি নামার আগে ছেলেমেয়েরা স্কুল থেকে বাড়ি ফিরল।"
TA = "காலையில் நாங்கள் ஆற்றங்கரையில் நடந்து சென்றோம். சந்தையில் புதிய காய்கறிகளும் பழங்களும் விற்றார்கள். மழை பெய்வதற்கு முன் குழந்தைகள் பள்ளியிலிருந்து வீடு திரும்பினார்கள்."
TE = "ఉదయం మేము నది ఒడ్డున నడవడానికి వెళ్ళాము. సంతలో తాజా కూరగాయలు, పండ్లు అమ్ముతున్నారు. వర్షం పడకముందే పిల్లలు బడి నుండి ఇంటికి తిరిగి వచ్చారు."
KN = "ಬೆಳಿಗ್ಗೆ ನಾವು ನದಿಯ ದಡದಲ್ಲಿ ನಡೆಯಲು ಹೋದೆವು. ಮಾರುಕಟ್ಟೆಯಲ್ಲಿ ತಾಜಾ ತರಕಾರಿ ಮತ್ತು ಹಣ್ಣುಗಳನ್ನು ಮಾರುತ್ತಿದ್ದರು. ಮಳೆ ಬರುವ ಮೊದಲು ಮಕ್ಕಳು ಶಾಲೆಯಿಂದ ಮನೆಗೆ ಮರಳಿದರು."
ML = "രാവിലെ ഞങ്ങൾ പുഴയുടെ തീരത്ത് നടക്കാൻ പോയി. ചന്തയിൽ പുതിയ പച്ചക്കറികളും പഴങ്ങളും വിൽക്കുന്നുണ്ടായിരുന്നു. മഴ പെയ്യുന്നതിന് മുമ്പ് കുട്ടികൾ സ്കൂളിൽ നിന്ന് വീട്ടിലേക്ക് മടങ്ങി."
SI = "සියලු මනුෂ්‍යයෝ නිදහස්ව උපත ලබා ඇත. ගරුත්වයෙන් හා අයිතිවාසිකම්වලින් සමාන වෙති. යුක්ති අයුක්ති පිළිබඳ හැඟීමෙන් හා හෘදය සාක්ෂියෙන් යුත් ඔවුන් ඔවුනොවුන්ට සැලකිය යුත්තේ සහෝදරත්වය පිළිබඳ හැඟීමෙනි."
SCRIPTS = {
    "sinhala": dict(name="Sinhala", lang="si", dir="ltr", own="කිසියම් අකුරක් හෝ වචනයක් වැරදි යැයි හැඟේ නම් එය තට්ටු කරන්න.", version="1", parts=[
        ("letters", "The letters", SHAPE, "big", list("අආඇඈඉඊඋඌඍඑඒඓඔඕඖකඛගඝඞඟචඡජඣඤඥඦටඨඩඪණඬතථදධනඳපඵබභමඹයරලවශෂසහළෆ") + ["අං", "අඃ"]),
        ("vowels", "Vowel signs", SHAPE, "mid", ["ක" + c for c in ["", *"ාැෑිීුූෘෙේෛොෝෞ්"]] + "රැ රෑ රු රූ ළු ළූ දු දූ තු ගු භු ශු ටි ටී චි වි වී ඩි ඩී ධි මි මී බි ණි ඛි ලු ලූ හු යි ම් ච් ව් ට් ඩ් ඵේ".split()),
        ("bold", "The letters in bold", BOLD, "big bold", list("අආඇඈඉඊඋඌඍඑඒඓඔඕඖකඛගඝඞඟචඡජඣඤඥඦටඨඩඪණඬතථදධනඳපඵබභමඹයරලවශෂසහළෆ")),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["හ භ ග ඟ", "න ත", "ඩ ඬ ඞ", "බ ඛ", "ච ව", "ප ජ ඡ", "ම ඹ ඔ", "එ ඵ ඒ", "ස ඝ ය ෂ", "ද ඳ", "උ ඌ", "ට ඨ", "ල ළ", "ඤ ඥ", "ක තා", "කි කී", "කු කූ"]),
        ("joined", "Joined letters", "Are these the forms you expect? Tap any that look wrong or old-fashioned.", "mid", "ක්‍ර ප්‍ර ත්‍ර ද්‍ර ග්‍ර ශ්‍ර බ්‍ර ක්‍රි ප්‍රි ක්‍ය ත්‍ය ද්‍ය න්‍ය ව්‍ය ධ්‍ය ශ්‍ය ර්‍ම ර්‍ය ර්‍ණ ක්‍ෂ ක්‍ව ත්‍ව ත්‍ථ න්‍ද න්‍ධ න්‍ථ න්‍ව ද්‍ධ ද්‍ව ඤ්‍ච".split()),
        ("text", "Normal reading size", UNEVEN, "text", SI.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", SI.split()),
        ("points", "Words with many signs", "Tap a word if a sign is missing, misplaced or touching.", "points", "ශ්‍රී ලංකාව විශ්වවිද්‍යාලය ප්‍රශ්නය ක්‍රීඩාව නුවරඑළිය පොළොන්නරුව අනුරාධපුරය කෞතුකාගාරය ගොවිතැන් සෞඛ්‍යය පුස්තකාලය රූපවාහිනිය කෑම මිතුරෝ".split()),
        ("mixed", "Beside English and numbers", "Does the Sinhala look the same size and weight as the English?", "text", ["කොළඹ", "Colombo", "සිංහල", "Sinhala", "2026", "පොත", "Book", "වතුර", "Water"]),
        ("digits", "Sinhala numbers and rare letters", "Few people use some of these. Tap any you know that look wrong.", "mid", list("෦෧෨෩෪෫෬෭෮෯") + [chr(u) for u in range(0x111E1, 0x111F5)] + ["ඎ", "ඏ", "ඐ", "කෲ", "කෟ", "කෳ", "කඁ", "෴"]),
    ]),
    "malayalam": dict(name="Malayalam", lang="ml", dir="ltr", own="ഏതെങ്കിലും അക്ഷരമോ വാക്കോ തെറ്റായി തോന്നിയാൽ അതിൽ തൊടുക.", version="1", parts=[
        ("letters", "The letters", SHAPE, "big", list("അആഇഈഉഊഋഎഏഐഒഓഔകഖഗഘങചഛജഝഞടഠഡഢണതഥദധനപഫബഭമയരറലളഴവശഷസഹൺൻർൽൾ") + ["അം", "അഃ"]),
        ("vowels", "Vowel signs", SHAPE, "mid", ["ക" + c for c in ["", *"ാിീുൂൃെേൈൊോൗ്"]] + "ഗി ചി ടീ ണു തു നൂ പു ബൃ മെ യേ രൈ റൊ ലോ ളി ഴു വി ശൂ ഷി സു ഹൃ ജു രൂ".split()),
        ("bold", "The letters in bold", BOLD, "big bold", list("അആഇഈഉഊഋഎഏഐഒഓഔകഖഗഘങചഛജഝഞടഠഡഢണതഥദധനപഫബഭമയരറലളഴവശഷസഹൺൻർൽൾ")),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["ര റ ന", "ത ന ന്ത", "വ പ ഖ", "ഭ ട", "ദ ഭ", "ധ ശ", "ഗ ശ", "ഡ ഢ", "യ ത", "സ ഡ", "എ ഏ", "ഉ ള", "ഇ ഉ", "ഒ ഓ", "ഘ ല", "ച ഛ", "ഹ പ", "ന ൻ", "ൽ ൾ", "ർ ൻ", "കു കൂ", "കെ കേ", "കി കീ"]),
        ("joined", "Joined letters", "Are these the forms you expect? Tap any that look wrong or old-fashioned.", "mid", "ക്ക ങ്ങ ച്ച ഞ്ഞ ട്ട ണ്ണ ത്ത ന്ന പ്പ മ്മ യ്യ ല്ല വ്വ ള്ള റ്റ ന്റ ങ്ക ഞ്ച ണ്ട ന്ത മ്പ ക്ഷ ജ്ഞ ദ്ദ ദ്ധ ബ്ബ സ്സ ശ്ച ന്ദ ന്ധ ന്മ സ്ഥ ക്ത ഗ്ന ഹ്മ പ്ര ത്ര ക്ര ശ്ര ക്യ ദ്യ ത്യ വ്യ സ്വ ത്വ ക്ല പ്ല ബ്ല സ്ത സ്ക ഷ്ട ഷ്ണ".split()),
        ("text", "Normal reading size", UNEVEN, "text", ML.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", ML.split()),
        ("points", "Words with many signs", "Tap a word if a sign is missing, misplaced or touching.", "points", "സ്വാതന്ത്ര്യം വിശ്വവിദ്യാലയം തിരുവനന്തപുരം കോഴിക്കോട് ശാസ്ത്രജ്ഞൻ കൃഷ്ണൻ ലക്ഷ്മി പുസ്തകം സൗന്ദര്യം മുഖ്യമന്ത്രി രാഷ്ട്രം ബ്രഹ്മം ദുഃഖം ഐശ്വര്യം ആഴ്ച പ്രപഞ്ചം വർഷം".split()),
        ("mixed", "Beside English and numbers", "Does the Malayalam look the same size and weight as the English?", "text", ["കേരളം", "Kerala", "മലയാളം", "Malayalam", "2026", "പുസ്തകം", "Book", "വെള്ളം", "Water"]),
        ("digits", "Malayalam numbers and rare letters", "Few people use some of these. Tap any you know that look wrong.", "mid", list("൦൧൨൩൪൫൬൭൮൯൰൱൲൳൴൵") + ["ഌ", "ൠ", "ൡ", "ഽ", "ൿ", "൹", "കൄ", "കൌ"]),
    ]),
    "kannada": dict(name="Kannada", lang="kn", dir="ltr", own="ಯಾವುದೇ ಅಕ್ಷರ ಅಥವಾ ಪದ ತಪ್ಪಾಗಿ ಕಂಡರೆ ಅದರ ಮೇಲೆ ಒತ್ತಿ.", version="1", parts=[
        ("letters", "The letters", SHAPE, "big", list("ಅಆಇಈಉಊಋಎಏಐಒಓಔಕಖಗಘಙಚಛಜಝಞಟಠಡಢಣತಥದಧನಪಫಬಭಮಯರಲಳವಶಷಸಹ") + ["ಕ್ಷ", "ಂ", "ಃ"]),
        ("vowels", "Vowel signs", SHAPE, "mid", ["ಕ" + c for c in ["", *"ಾಿೀುೂೃೆೇೈೊೋೌ್"]] + "ಗಿ ಚಿ ಜಿ ಟಿ ಣಿ ತಿ ದಿ ನಿ ಪಿ ಬಿ ಮಿ ಯಿ ರಿ ಲಿ ವಿ ಶಿ ಸಿ ಹಿ ಪು ಪೂ ಪೊ ಪೋ ಘಾ ಘೊ ಮೋ ಯೋ ಹಾ ಹೋ ಜು ವು".split()),
        ("bold", "The letters in bold", BOLD, "big bold", list("ಅಆಇಈಉಊಋಎಏಐಒಓಔಕಖಗಘಙಚಛಜಝಞಟಠಡಢಣತಥದಧನಪಫಬಭಮಯರಲಳವಶಷಸಹ") + ["ಕ್ಷ"]),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["ಪ ಷ ವ", "ಸ ನ", "ದ ಧ ಥ", "ಟ ಚ", "ಡ ಢ", "ಚ ಛ", "ಪ ಫ", "ಬ ಭ", "ರ ಠ", "ಲ ಅ", "ಒ ಓ ಔ", "ಎ ಏ", "ಇ ಞ", "ಉ ಊ", "ಕ ತ", "ಹ ಕ", "ಕಿ ಕೀ", "ಕೆ ಕೇ", "ಕೊ ಕೋ", "ಗ ೧", "ಮ ಯ", "ಪು ವು"]),
        ("joined", "Joined letters", "Are these the forms you expect? Tap any that look wrong or old-fashioned.", "mid", "ಕ್ಕ ಗ್ಗ ಚ್ಚ ಜ್ಜ ಟ್ಟ ಡ್ಡ ತ್ತ ದ್ದ ನ್ನ ಪ್ಪ ಬ್ಬ ಮ್ಮ ಯ್ಯ ಲ್ಲ ವ್ವ ಶ್ಶ ಸ್ಸ ಳ್ಳ ಣ್ಣ ಕ್ಷ ಜ್ಞ ಶ್ರ ತ್ರ ಪ್ರ ಕ್ರ ದ್ಯ ಕ್ಯ ಸ್ತ ಸ್ಥ ಷ್ಟ ಷ್ಣ ದ್ಧ ನ್ಯ ವ್ಯ ರ್ಮ ರ್ತ ರ್ಯ ಲ್ಪ ಸ್ಕ ಹ್ಮ ಸ್ತ್ರೀ ಕ್ಷ್ಮಿ".split()),
        ("text", "Normal reading size", UNEVEN, "text", KN.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", KN.split()),
        ("points", "Words with many signs", "Tap a word if a sign is missing, misplaced or touching.", "points", "ಸ್ವಾತಂತ್ರ್ಯ ವಿಶ್ವವಿದ್ಯಾಲಯ ಪ್ರಪಂಚ ವಿಜ್ಞಾನಿ ಕೃಷ್ಣ ಲಕ್ಷ್ಮಿ ಜ್ಞಾನ ಪುಸ್ತಕ ಮೈಸೂರು ಕೊಬ್ಬರಿ ಗೋದಾವರಿ ಸೌಂದರ್ಯ ಮುಖ್ಯಮಂತ್ರಿ ರಾಷ್ಟ್ರ ಅಂತಃಕರಣ ನಿಶ್ಶಬ್ದ ಬ್ರಹ್ಮ".split()),
        ("mixed", "Beside English and numbers", "Does the Kannada look the same size and weight as the English?", "text", ["ಬೆಂಗಳೂರು", "Bengaluru", "ಕನ್ನಡ", "Kannada", "2026", "ಪುಸ್ತಕ", "Book", "ನೀರು", "Water"]),
        ("digits", "Kannada numbers and rare letters", "Few people use some of these. Tap any you know that look wrong.", "mid", list("೦೧೨೩೪೫೬೭೮೯") + ["ಌ", "ೠ", "ೡ", "ಽ", "ಱ", "ೞ", "ಕೄ", "ಕಁ", "ೱ", "ೲ"]),
    ]),
    "telugu": dict(name="Telugu", lang="te", dir="ltr", own="ఏ అక్షరం లేదా పదం తప్పుగా కనిపిస్తే దానిపై నొక్కండి.", version="1", parts=[
        ("letters", "The letters", SHAPE, "big", list("అఆఇఈఉఊఋఎఏఐఒఓఔకఖగఘఙచఛజఝఞటఠడఢణతథదధనపఫబభమయరఱలళవశషసహ") + ["క్ష", "ం", "ః"]),
        ("vowels", "Vowel signs", SHAPE, "mid", ["క" + c for c in ["", *"ాిీుూృెేైొోౌ్"]] + "గి చి జి టి ణి తి ది ని పి బి మి యి రి లి వి శి సి హి పు పూ పొ పో ఘా ఘొ మో యో హా హో జు".split()),
        ("bold", "The letters in bold", BOLD, "big bold", list("అఆఇఈఉఊఋఎఏఐఒఓఔకఖగఘఙచఛజఝఞటఠడఢణతథదధనపఫబభమయరఱలళవశషసహ") + ["క్ష"]),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["ప ష వ", "స న", "ద ధ థ", "ట బ", "డ ఢ", "చ ఛ", "ప ఫ", "బ భ", "ర ఠ", "ల అ", "ఒ ఓ ఔ", "ఎ ఏ", "ఇ ఞ", "ఉ ఊ", "కి కీ", "కె కే", "కొ కో", "గ ౧", "ల ర", "మ య", "పు వు"]),
        ("joined", "Joined letters", "Are these the forms you expect? Tap any that look wrong or old-fashioned.", "mid", "క్క గ్గ చ్చ జ్జ ట్ట డ్డ త్త ద్ద న్న ప్ప బ్బ మ్మ య్య ర్ర ల్ల వ్వ శ్శ స్స ళ్ళ ణ్ణ క్ష జ్ఞ శ్ర త్ర ప్ర క్ర ద్య క్య స్త స్థ ష్ట ష్ణ ద్ధ న్య వ్య ర్మ ర్త ర్య ల్ప స్క హ్మ స్త్రీ క్ష్మి".split()),
        ("text", "Normal reading size", UNEVEN, "text", TE.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", TE.split()),
        ("points", "Words with many signs", "Tap a word if a sign is missing, misplaced or touching.", "points", "స్వాతంత్ర్యం విశ్వవిద్యాలయం ప్రపంచం శాస్త్రవేత్త కృష్ణుడు లక్ష్మి జ్ఞానం పుస్తకం మ్యూజియం కొబ్బరి గోదావరి సౌందర్యం ముఖ్యమంత్రి రాష్ట్రం అంతఃకరణ నిశ్శబ్దం బ్రహ్మ".split()),
        ("mixed", "Beside English and numbers", "Does the Telugu look the same size and weight as the English?", "text", ["హైదరాబాద్", "Hyderabad", "తెలుగు", "Telugu", "2026", "పుస్తకం", "Book", "నీళ్ళు", "Water"]),
        ("digits", "Telugu numbers and rare letters", "Few people use these. Tap any you know that look wrong.", "mid", list("౦౧౨౩౪౫౬౭౮౯") + ["ఌ", "ౠ", "ౡ", "ఽ", "ౘ", "ౙ", "ఴ", "కౄ", "కఁ"]),
    ]),
    "tamil": dict(name="Tamil", lang="ta", dir="ltr", own="எந்த எழுத்து அல்லது சொல் தவறாகத் தோன்றுகிறதோ, அதைத் தட்டவும்.", version="1", parts=[
        ("letters", "The letters", SHAPE, "big", list("அஆஇஈஉஊஎஏஐஒஓஔஃகஙசஞடணதநபமயரலவழளறனஜஶஷஸஹ") + ["க்ஷ", "ஸ்ரீ"]),
        ("vowels", "Vowel signs", SHAPE, "mid", ["க" + c for c in "ாிீுூெேைொோௌ்"] + ["டி", "டீ", "மி", "லீ", "ணை", "றா"]),
        ("bold", "The letters in bold", BOLD, "big bold", list("அஆஇஈஉஊஎஏஐஒஓஔஃகஙசஞடணதநபமயரலவழளறனஜஶஷஸஹ") + ["க்ஷ", "ஸ்ரீ"]),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["க த ச", "ந ர ற", "ன ண", "ல வ", "ள ன", "ம ழ", "ப ட ம", "எ ஏ", "ஒ ஓ", "உ ஊ", "இ ஞ", "ங ந", "கு டு", "று நு", "ஷ ஹ", "க ௧", "எ ௭", "அ ௮"]),
        ("joined", "Letters with u and uu", "Are these the forms you expect? Tap any that look wrong or old-fashioned.", "mid", [c + v for v in "ுூ" for c in "கஙசஞடணதநபமயரலவழளறனஜஷஸஹ"]),
        ("text", "Normal reading size", UNEVEN, "text", TA.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", TA.split()),
        ("points", "Words with many signs", "Tap a word if a sign is missing, misplaced or touching.", "points", "தமிழ்நாடு கூட்டுறவு சிறுத்தை மூங்கில் வீட்டுக்கு நூற்றாண்டு பௌர்ணமி ஞாயிறு எழுத்து புத்தகம் கிணற்றுநீர் ஜூலை ஹோட்டல் பஸ் லக்ஷ்மி ஊஞ்சல்".split()),
        ("mixed", "Beside English and numbers", "Does the Tamil look the same size and weight as the English?", "text", ["சென்னை", "Chennai", "தமிழ்", "Tamil", "2026", "புத்தகம்", "Book", "தண்ணீர்", "Water"]),
        ("old", "Old numbers and signs", "Few people use these. Tap any you know that look wrong.", "mid", span(0xBE6, 0xBFA)),
    ]),
    "odia": dict(name="Odia", lang="or", dir="ltr", own="ଯେଉଁ ଅକ୍ଷର କିମ୍ବା ଶବ୍ଦ ଭୁଲ ଲାଗୁଛି, ତା ଉପରେ ଟିପନ୍ତୁ।", version="1", parts=[
        ("letters", "The letters", SHAPE, "big", list("ଅଆଇଈଉଊଋଏଐଓଔକଖଗଘଙଚଛଜଝଞଟଠଡଢଣତଥଦଧନପଫବଭମଯରଲଳଶଷସହୱ") + ["ଡ଼", "ଢ଼", "ୟ", "କ୍ଷ", "ଜ୍ଞ"]),
        ("vowels", "Vowel signs and other signs", SHAPE, "mid", ["କ" + c for c in "ାିୀୁୂୃେୈୋୌଂଃଁ"] + ["କ୍", "ର୍କ", "ଧି", "ଖି", "ଥି", "ଯି", "ୱା", "।", "୰"]),
        ("bold", "The letters in bold", BOLD, "big bold", list("ଅଆଇଈଉଊଋଏଐଓଔକଖଗଘଙଚଛଜଝଞଟଠଡଢଣତଥଦଧନପଫବଭମଯରଲଳଶଷସହୱ") + ["ଡ଼", "ଢ଼", "ୟ", "କ୍ଷ", "ଜ୍ଞ"]),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["କ ଜ ଳ", "ଚ ର ଋ", "ଡ ଢ ତ", "ଉ ଊ", "ଇ ଈ ଭ", "ଲ ଳ", "ଦ ବ ୱ", "ଯ ୟ ପ", "ଷ ପ ଫ", "ଗ ଖ ଘ", "ଶ ଣ", "ଅ ଥ ଧ", "ନ ମ", "ଟ ଗ", "ଏ ଐ", "ଓ ଔ", "ଠ ୦", "୨ ୬ ୭"]),
        ("joined", "Joined letters", "Are these the forms you expect? Tap any that look wrong or old-fashioned.", "mid", "କ୍ଷ ଜ୍ଞ ଙ୍କ ଙ୍ଖ ଙ୍ଗ ଙ୍ଘ ଞ୍ଚ ଞ୍ଛ ଞ୍ଜ ଞ୍ଝ ଣ୍ଟ ଣ୍ଠ ଣ୍ଡ ଣ୍ଢ ନ୍ତ ନ୍ଥ ନ୍ଦ ନ୍ଧ ନ୍ନ ନ୍ମ ମ୍ପ ମ୍ଫ ମ୍ବ ମ୍ଭ ମ୍ମ କ୍ତ ତ୍ତ ତ୍ଥ ତ୍ମ ତ୍ନ ତ୍ସ ଦ୍ଦ ଦ୍ଧ ଦ୍ଭ ଦ୍ୱ ବ୍ଦ ବ୍ବ ଚ୍ଚ ଚ୍ଛ ଜ୍ଜ ଟ୍ଟ ଷ୍ଟ ଷ୍ଠ ଷ୍ଣ ସ୍ତ ସ୍ଥ ସ୍କ ସ୍ପ ଶ୍ଚ ହ୍ନ ହ୍ମ ଲ୍ଲ ପ୍ତ କ୍ର ତ୍ର ଦ୍ର ପ୍ର ଶ୍ର ସ୍ତ୍ର କ୍ୟ ଦ୍ୟ ର୍ମ".split()),
        ("text", "Normal reading size", UNEVEN, "text", OD.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", OD.split()),
        ("points", "Signs above and below", "Tap a word if a sign is missing, misplaced or touching.", "points", "ଓଡ଼ିଶା ଧର୍ମ ସୂର୍ଯ୍ୟ ବିଦ୍ୟାର୍ଥୀ ହିନ୍ଦୁସ୍ଥାନ ପ୍ରକୃତି କୃଷ୍ଣ କ୍ରୁଦ୍ଧ ମୈତ୍ରୀ କୌଣସି ପାଞ୍ଚ ଆଁ ଶକ୍ତି ବୁଦ୍ଧି ସ୍ତ୍ରୀ ବସ୍ତୁ ବନ୍ଧୁ ସ୍ପୃହା".split()),
        ("mixed", "Beside English and numbers", "Does the Odia look the same size and weight as the English?", "text", ["ଭୁବନେଶ୍ୱର", "Bhubaneswar", "ଓଡ଼ିଶା", "Odisha", "2026", "୦୧୨୩୪୫୬୭୮୯", "ବହି", "Book", "ପାଣି", "Water"]),
    ]),
    "gujarati": dict(name="Gujarati", lang="gu", dir="ltr", own="જે અક્ષર કે શબ્દ ખોટો લાગે તેના પર દબાવો.", version="1", parts=[
        ("letters", "The letters", SHAPE, "big", list("અઆઇઈઉઊઋએઐઓઔકખગઘઙચછજઝઞટઠડઢણતથદધનપફબભમયરલળવશષસહ") + ["ક્ષ", "જ્ઞ"]),
        ("vowels", "Vowel signs and other signs", SHAPE, "mid", ["ક" + c for c in "ાિીુૂૃેૈોૌૅૉંઃ"] + ["ક્", "ર્ક", "રુ", "રૂ", "જા", "જી", "હૃ", "દૃ", "ઍ", "ઑ", "ૐ", "૱"]),
        ("bold", "The letters in bold", BOLD, "big bold", list("અઆઇઈઉઊઋએઐઓઔકખગઘઙચછજઝઞટઠડઢણતથદધનપફબભમયરલળવશષસહ") + ["ક્ષ", "જ્ઞ"]),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["ક ફ", "ઘ ધ દ", "ય ચ થ", "ડ ટ ઠ ઢ", "ગ ણ ળ", "ન ત મ", "શ સ ર", "ખ બ ભ", "પ ષ વ", "ઇ ઈ છ", "ઉ ઊ", "જ ઝ ઞ", "હ હૃ", "૨ ર", "૬ ૭ ૯"]),
        ("joined", "Joined letters", "Are these the forms you expect? Tap any that look wrong or old-fashioned.", "mid", "ક્ષ જ્ઞ ત્ર શ્ર દ્ર પ્ર ક્ર ટ્ર ત્ત દ્દ દ્ધ દ્વ દ્મ દ્ય હ્મ હ્ય હ્ન હ્વ હ્ર ન્ન ગ્ન શ્વ શ્ચ ટ્ટ ઠ્ઠ ડ્ડ ક્ત ક્ય જ્ય સ્ત ન્ત મ્મ લ્લ ષ્ટ સ્ત્ર".split()),
        ("text", "Normal reading size", UNEVEN, "text", GU.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", GU.split()),
        ("points", "Signs above and below", "Tap a word if a sign is missing, misplaced or touching.", "points", "ગુજરાતી કર્યું ધર્મ સૂર્ય વિદ્યાર્થી હિન્દુસ્તાન પ્રકૃતિ કૃષ્ણ ચોંટેલું ઊંચું પાંચ મૈત્રી કૌટુંબિક કૉલેજ કૅમેરા શક્તિ બુદ્ધિ સ્ત્રી".split()),
        ("mixed", "Beside English and numbers", "Does the Gujarati look the same size and weight as the English?", "text", ["અમદાવાદ", "Ahmedabad", "ગુજરાત", "Gujarat", "2026", "૦૧૨૩૪૫૬૭૮૯", "પુસ્તક", "Book", "પાણી", "Water"]),
    ]),
    "punjabi": dict(name="Punjabi", lang="pa", dir="ltr", own="ਜਿਹੜਾ ਅੱਖਰ ਜਾਂ ਸ਼ਬਦ ਗ਼ਲਤ ਲੱਗੇ, ਉਸ ਨੂੰ ਦਬਾਓ।", version="1", parts=[
        ("letters", "The letters", SHAPE, "big", list("ੳਅੲਸਹਕਖਗਘਙਚਛਜਝਞਟਠਡਢਣਤਥਦਧਨਪਫਬਭਮਯਰਲਵੜ") + ["ਸ਼", "ਖ਼", "ਗ਼", "ਜ਼", "ਫ਼", "ਲ਼"]),
        ("vowels", "Vowels and signs", SHAPE, "mid", list("ਅਆਇਈਉਊਏਐਓਔ") + ["ਸ" + c for c in "ਾਿੀੁੂੇੈੋੌੰਂੱ"] + ["ੴ", "।"]),
        ("bold", "The letters in bold", BOLD, "big bold", list("ੳਅੲਸਹਕਖਗਘਙਚਛਜਝਞਟਠਡਢਣਤਥਦਧਨਪਫਬਭਮਯਰਲਵੜ") + ["ਸ਼", "ਖ਼", "ਗ਼", "ਜ਼", "ਫ਼", "ਲ਼"]),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["ਪ ਧ ਥ ਖ", "ਮ ਸ", "ਰ ਗ ਹ ਚ", "ਵ ਞ ਛ", "ਡ ਤ ੜ ਙ", "ਨ ਠ ਲ", "ਟ ਣ ੲ", "ਦ ਢ ਫ", "ਕ ਭ", "ਜ ਸ", "ਬ ਯ", "ਅ ਘ"]),
        ("joined", "Small letters below", "Are these the forms you expect? Tap any that look wrong or old-fashioned.", "mid", "ਪ੍ਰ ਸ੍ਰ ਕ੍ਰ ਗ੍ਰ ਤ੍ਰ ਬ੍ਰ ਨ੍ਹ ਮ੍ਹ ਲ੍ਹ ੜ੍ਹ ਰ੍ਹ ਸ੍ਵ".split()),
        ("text", "Normal reading size", UNEVEN, "text", PA.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", PA.split()),
        ("points", "Signs above and below", "Tap a word if a sign is missing, misplaced or touching.", "points", "ਪੰਜਾਬੀ ਗੁਰਮੁਖੀ ਪੁੱਤਰ ਕੁੰਜੀ ਸਿੱਖ ਉਨ੍ਹਾਂ ਪੜ੍ਹਨਾ ਗ੍ਰੰਥ ਪ੍ਰੇਮ ਨੂੰ ਮੈਂ ਕਿਉਂ ਦੋਸਤ ਚੌਲ਼ ਖ਼ੁਸ਼ ਫ਼ੈਸਲਾ ਜ਼ਿੰਦਗੀ".split()),
        ("mixed", "Beside English and numbers", "Does the Punjabi look the same size and weight as the English?", "text", ["ਅੰਮ੍ਰਿਤਸਰ", "Amritsar", "ਪੰਜਾਬ", "Punjab", "2026", "੦੧੨੩੪੫੬੭੮੯", "ਕਿਤਾਬ", "Book", "ਪਾਣੀ", "Water"]),
        ("others", "Scripture (only if you read it)", "Tap any that look wrong.", "mid", "ੴ ਸਤਿ ਨਾਮੁ ਕਰਤਾ ਪੁਰਖੁ ਨਿਰਭਉ ਨਿਰਵੈਰੁ ਸ੍ਯ ਦ੍ਯ ਸੵ".split()),
    ]),
    "bengali": dict(name="Bengali", lang="bn", dir="ltr", own="যে অক্ষর বা শব্দ ভুল মনে হয়, তার উপর চাপ দিন।", version="1", parts=[
        ("letters", "Vowels and consonants", SHAPE, "big", list("অআইঈউঊঋএঐওঔকখগঘঙচছজঝঞটঠডঢণতথদধনপফবভমযরলশষসহ") + ["ড়", "ঢ়", "য়", "ৎ"]),
        ("vowels", "Vowel signs and other signs", SHAPE, "mid", ["ক" + c for c in "ািীুূৃেৈোৌংঃঁ"] + ["ক্", "ক্য", "ক্র", "র্ক", "গু", "শু", "হু", "হৃ", "রু", "রূ", "৳", "।"]),
        ("bold", "The letters in bold", BOLD, "big bold", list("অআইঈউঊঋএঐওঔকখগঘঙচছজঝঞটঠডঢণতথদধনপফবভমযরলশষসহ") + ["ড়", "ঢ়", "য়", "ৎ"]),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["ব র ক", "ঘ য ষ ফ", "খ থ ধ", "ড ঙ ভ", "ঢ ঠ ট", "ন ল ণ", "ম স", "প গ শ", "অ জ আ", "ও ত", "এ ঞ", "কং কৎ", "কু কূ"]),
        ("joined", "Joined letters", "Are these the forms you expect? Tap any that look wrong or old-fashioned.", "mid", "ক্ক ক্ত ক্ষ ক্ষ্ম ক্স গ্ধ ঙ্ক ঙ্গ চ্চ চ্ছ জ্জ জ্ঞ ঞ্চ ঞ্জ ট্ট ণ্ড ণ্ট ত্ত ত্থ ত্র দ্দ দ্ধ দ্ব দ্ভ ন্ট ন্ড ন্ত ন্ত্র ন্থ ন্দ ন্দ্র ন্ধ ন্ন প্ত প্র ব্দ ভ্র ম্প ম্ব ম্ভ ম্ম ল্প ল্ল শ্চ শ্র ষ্ট ষ্ঠ ষ্ণ স্ক স্ত স্ত্র স্থ স্প হ্ন হ্ম হ্ল".split()),
        ("text", "Normal reading size", UNEVEN, "text", BN.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", BN.split()),
        ("points", "Signs above and below", "Tap a word if a sign is missing, misplaced or touching.", "points", "চাঁদ পাঁচ দাঁড়িয়ে পড়াশোনা গাঢ় সময় বর্ষা কর্তৃপক্ষ সূর্য পূর্ণিমা মূল্য বন্ধু গুরু হৃদয় কৃষ্ণ সংখ্যা দুঃখ সৌন্দর্য বৈশাখ".split()),
        ("mixed", "Beside English and numbers", "Does the Bengali look the same size and weight as the English?", "text", ["নমস্কার", "Hello", "ঢাকা", "Dhaka", "2026", "০১২৩৪৫৬৭৮৯", "বই", "Book", "জল", "Water"]),
        ("others", "Assamese (only if you read it)", "Tap any that look wrong.", "mid", "ৰ ৱ অসমীয়া ভাষাৰ গুৱাহাটী ব্ৰহ্মপুত্ৰ আৰু কৰিবলৈ".split()),
    ]),
    "hindi": dict(name="Hindi", lang="hi", dir="ltr", own="जो भी अक्षर या शब्द ग़लत लगे, उस पर टैप करें।", version="1", parts=[
        ("letters", "Vowels and consonants", SHAPE, "big", list("अआइईउऊऋएऐओऔकखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ") + ["क्ष", "त्र", "ज्ञ", "श्र"]),
        ("vowels", "Vowel signs and other signs", SHAPE, "mid", ["क" + c for c in "ािीुूृेैॉोौंँः"] + ["क़", "ख़", "ग़", "ज़", "ड़", "ढ़", "फ़", "ॐ", "।", "॥"]),
        ("bold", "The letters in bold", BOLD, "big bold", list("अआइईउऊऋएऐओऔकखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ")),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["घ ध", "भ म", "थ य", "ब व", "प ष फ", "ट ठ ढ द", "ड ङ इ", "ख र व", "श भ", "न त", "ज ञ", "ए प", "६ ई"]),
        ("joined", "Joined letters", "Are these the forms you expect? Tap any that look wrong or old-fashioned.", "mid", "क्या क्र क्त ग्न च्च च्छ ज्य ट्ट ट्ठ ड्ड त्त त्य द्द द्ध द्म द्य द्र द्व न्न न्ह प्र ब्द भ्य म्ह ल्ल व्य श्च श्व ष्ट ष्ठ स्त स्र ह्न ह्म ह्य ह्र ह्व हृ रु रू र्क र्थी ट्र ड्र".split()),
        ("text", "Normal reading size", UNEVEN, "text", HI.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", HI.split()),
        ("points", "Signs above and below", "Tap a word if a sign is missing, misplaced or touching.", "points", "हिन्दी विद्यार्थी शक्ति स्त्रियों दुनिया वर्षों शर्तें पूर्ति ज़रूरत फ़िल्म लड़की पढ़ाई पाँच ढूँढ राष्ट्र कृष्ण गुरु शुरू".split()),
        ("mixed", "Beside English and numbers", "Does the Hindi look the same size and weight as the English?", "text", ["नमस्ते", "Hello", "दिल्ली", "Delhi", "2026", "०१२३४५६७८९", "किताब", "Book", "पानी", "Water"]),
        ("others", "Marathi, Nepali and Sanskrit (only if you read them)", "Tap any that look wrong.", "mid", "महाराष्ट्र आहे दुसऱ्या काळा ऑफिस नेपाली भएको हुन्छ धर्मक्षेत्रे कुरुक्षेत्रे सञ्जय गङ्गा विष्णुः ॠ ऌ ऽ".split()),
    ]),
    "thai": dict(name="Thai", lang="th", dir="ltr", own="แตะตัวอักษรหรือคำใดก็ได้ที่ดูไม่ถูกต้อง", version="1", parts=[
        ("letters", "The consonants", SHAPE, "big", span(0xE01, 0xE2E)),
        ("vowels", "Vowels and signs", SHAPE, "mid", ["กะ", "กา", "กิ", "กี", "กึ", "กื", "กุ", "กู", "เก", "แก", "โก", "ใก", "ไก", "กำ", "กั", "ก็", "ก่", "ก้", "ก๊", "ก๋", "ก์", "ฤ", "ฤๅ", "ฦ", "ๆ", "ฯ"]),
        ("bold", "The consonants in bold", BOLD, "big bold", span(0xE01, 0xE2E)),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["ก ถ ภ", "ข ฃ บ", "ช ซ", "ค ฅ ศ", "ด ต ค", "ฎ ฏ", "ผ ฝ พ ฟ", "ท ฑ", "ธ ร ฐ", "น ม", "ล ส", "ว ง จ", "อ ฮ", "ฆ ม", "ฒ ฌ ณ"]),
        ("text", "Normal reading size", UNEVEN, "text", TH.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", TH.split()),
        ("points", "Stacked signs", "Tap a word if a sign is missing, misplaced or touching.", "points", "ที่ ซึ้ง ปู่ ปี่ ป้า ฝั่ง ฟ้า น้ำ ผึ้ง ญี่ปุ่น ฐานุ กฎุมพี เกี๊ยะ ก๋วยเตี๋ยว เปิ้ล".split()),
        ("mixed", "Beside English and numbers", "Does the Thai look the same size and weight as the English?", "text", ["สวัสดี", "Hello", "กรุงเทพ", "Bangkok", "2026", "๑๒๓๔๕๖๗๘๙๐", "หนังสือ", "Book", "น้ำ", "Water"]),
    ]),
    "lao": dict(name="Lao", lang="lo", dir="ltr", own="ແຕະຕົວອັກສອນ ຫຼື ຄຳໃດກໍໄດ້ ທີ່ເບິ່ງແລ້ວບໍ່ຖືກຕ້ອງ", version="1", parts=[
        ("letters", "The consonants", SHAPE, "big", list("ກຂຄງຈສຊຍດຕຖທນບປຜຝພຟມຢຣລວຫອຮໜໝ")),
        ("vowels", "Vowels and signs", SHAPE, "mid", ["ກະ", "ກັ", "ກາ", "ກິ", "ກີ", "ກຶ", "ກື", "ກຸ", "ກູ", "ເກ", "ແກ", "ໂກ", "ໃກ", "ໄກ", "ກົ", "ກໍ", "ກຳ", "ກຽ", "ກຼ", "ກ່", "ກ້", "ກ໊", "ກ໋", "ກ໌", "ໆ", "ຯ"]),
        ("bold", "The consonants in bold", BOLD, "big bold", list("ກຂຄງຈສຊຍດຕຖທນບປຜຝພຟມຢຣລວຫອຮໜໝ")),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["ກ ຖ", "ຂ ຊ", "ຄ ດ ຕ", "ຍ ບ ຢ ປ", "ຜ ຝ", "ພ ຟ", "ນ ມ", "ທ ຫ", "ຣ ຮ", "ລ ສ", "ວ ອ ຈ", "ໃ ໄ ໂ"]),
        ("text", "Normal reading size", UNEVEN, "text", LO.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", LO.split()),
        ("points", "Stacked signs", "Tap a word if a sign is missing, misplaced or touching.", "points", "ນ້ຳ ຫຼື ຫຼັງ ຫຼິ້ນ ໜຶ່ງ ໝູ່ ຢູ່ ຝົນ ປີ້ ຟ້າ ເຟີ້ ໃຫຍ່ ເຮືອ ປື້ມ ບໍ່ ຂີ້".split()),
        ("mixed", "Beside English and numbers", "Does the Lao look the same size and weight as the English?", "text", ["ສະບາຍດີ", "Hello", "ວຽງຈັນ", "Vientiane", "2026", "໐໑໒໓໔໕໖໗໘໙", "ປື້ມ", "Book", "ນ້ຳ", "Water"]),
        ("old", "Letters for Pali and Sanskrit (only if you know them)", "Added to Unicode in 2019.", "mid", list("ຆຉຌຎຏຐຑຒຓຘຠຨຩຬ")),
    ]),
    "hebrew": dict(
    version="2", name="Hebrew", lang="he", dir="rtl", own="הקישו על כל אות או מילה שנראית לכם לא תקינה.",
    parts=[  # id, heading, note, style, items
        ("letters", "The alphabet", "Is each letter the right shape? Does any look odd, childish or foreign?", "big", list("אבגדהוזחטיכךלמםנןסעפףצץקרשת")),
        ("bold", "The alphabet in bold", "Same question. Look for gaps that close up.", "big bold", list("אבגדהוזחטיכךלמםנןסעפףצץקרשת")),
        ("alike", "Letters that are easy to mix up", "Tap a group if you had to look twice.", "mid", ["ב כ פ", "ד ר ך", "ה ח ת", "ו ז י ן", "ס ם", "ט מ", "ג נ", "ע צ ץ"]),
        ("text", "Normal reading size", "Tap any word that looks uneven, too tight or too loose.", "text", RIGHTS.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", RIGHTS.split()),
        ("points", "Vowel points", "Tap a word if a point is missing, misplaced or touching.", "points", GENESIS.split()),
        ("mixed", "Beside English and numbers", "Does the Hebrew look the same size and weight as the English?", "text", ["שלום", "Hello", "ירושלים", "Jerusalem", "2026", "ספר", "Book", "מים", "Water"]),
    ]),
    "armenian": dict(name="Armenian", lang="hy", dir="ltr", own="Հպեք ցանկացած տառի կամ բառի, որը ձեզ սխալ է թվում։", version="1", parts=[
        ("letters", "Small letters", SHAPE, "big", span(0x561, 0x587)),
        ("caps", "Capitals", SHAPE, "big", span(0x531, 0x556)),
        ("bold", "Small letters in bold", BOLD, "big bold", span(0x561, 0x587)),
        ("capsbold", "Capitals in bold", BOLD, "big bold", span(0x531, 0x556)),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["ո ռ ր", "ե է", "ծ ձ ճ", "զ գ ղ", "ս տ ա", "ն մ և", "Ձ Զ Չ", "Յ Ց", "Ո Ռ Ր", "Դ Ղ", "Ն Մ Ս"]),
        ("text", "Normal reading size", UNEVEN, "text", HY.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", HY.split()),
        ("signs", "Punctuation", "Is each sign the right shape and in the right place?", "points", ["Ի՞նչ", "Այո՛", "Ո՜հ", "խիղճ՝", "ազատ։", "«Հայաստան»", "1000֏"]),
        ("mixed", "Beside English and numbers", "Does the Armenian look the same size and weight as the English?", "text", ["Բարև", "Hello", "Երևան", "Yerevan", "2026", "Գիրք", "Book", "Ջուր", "Water"]),
    ]),
    "georgian": dict(name="Georgian", lang="ka", dir="ltr", own="შეეხეთ ნებისმიერ ასოს ან სიტყვას, რომელიც არასწორად გეჩვენებათ.", version="1", parts=[
        ("letters", "The alphabet", SHAPE, "big", span(0x10D0, 0x10F0)),
        ("bold", "The alphabet in bold", BOLD, "big bold", span(0x10D0, 0x10F0)),
        ("caps", "Mtavruli, the capital style for headings", SHAPE, "big", span(0x1C90, 0x1CB0)),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["კ პ ვ", "გ ვ", "უ ე", "ხ ნ წ", "მ შ", "ლ დ ღ", "თ ო რ", "ჰ პ", "ბ ზ", "ც კ", "ქ ძ", "ჯ ჭ"]),
        ("text", "Normal reading size", UNEVEN, "text", KA.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", KA.split()),
        ("heading", "A heading in Mtavruli", UNEVEN, "points", ["".join(chr(ord(c) + 0xBC0) for c in w) for w in "საქართველოს დედაქალაქი თბილისი".split()]),
        ("mixed", "Beside English and numbers", "Does the Georgian look the same size and weight as the English?", "text", ["გამარჯობა", "Hello", "თბილისი", "Tbilisi", "2026", "წიგნი", "Book", "წყალი", "Water"]),
        ("old", "Church alphabets (only if you read them)", "Asomtavruli capitals first, then Nuskhuri.", "mid", span(0x10A0, 0x10C5) + span(0x2D00, 0x2D25)),
    ]),
    "korean": dict(name="Korean", lang="ko", dir="ltr", own="이상해 보이는 글자나 단어를 눌러 주세요.", version="1", parts=[
        ("letters", "The basic letters", SHAPE, "big", list("ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎㅏㅑㅓㅕㅗㅛㅜㅠㅡㅣㅐㅔ")),
        ("open", "Syllables without a bottom letter", "Is each letter the right size and in the right place in its square?", "big", list("가나다라마바사아자차카타파하고노도로모보소오조초코토포호구누두루무부수우주추쿠투푸후거너더러머버서어저처커터퍼허과외위의")),
        ("closed", "Syllables with a bottom letter", "Same question.", "big", list("한글강산물꽃집밥국말눈손발봄김박정최윤권원웃흥혁현옷빵땅")),
        ("crowded", "Crowded syllables", "Is any one hard to make out?", "big", list("뷁꿻뚫읽값없앉많삶밟훑읊잃닭흙쌓뺐쨌꽤뛰쐐홱퀭훼봬")),
        ("bold", "In bold", BOLD, "big bold", list("한글강산물꽃집밥국말훈민정음읽값없많를빨쨌뛰")),
        ("alike", "Syllables that are easy to mix up", ALIKE, "mid", ["골 글 굴", "돌 들 둘", "교 고", "폐 페", "개 게", "애 에", "푹 폭", "응 용 융", "홍 흥", "쯤 픔", "찔 필", "울 을", "훈 흔", "댁 덱"]),
        ("text", "Normal reading size", UNEVEN, "text", KO.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", KO.split()),
        ("mixed", "Beside English and numbers", "Does the Korean look the same size and weight as the English?", "text", ["안녕하세요", "Hello", "서울", "Seoul", "2026", "책", "Book", "물", "Water"]),
        ("old", "Old letters (only if you know them)", "Letters from before modern spelling.", "mid", list("ㆍㅿㆁㆆㅸㅹㆄㅱㆅㅥㅦㅴㅵ")),
    ]),
    "arabic": dict(name="Arabic", lang="ar", dir="rtl", own="اضغط على أي حرف أو كلمة تبدو لك غير صحيحة.", version="1", parts=[
        ("letters", "The alphabet", SHAPE, "big", list("ابتثجحخدذرزسشصضطظعغفقكلمنهويءأإآؤئةى")),
        ("forms", "Joined letters: start, middle and end", "Does each letter join smoothly and keep its right shape?", "mid", [f"{c}\u0640{c}\u0640{c}" for c in "بجسصطعفقكلمنهي"] + ["لا", "لأ", "لإ", "لآ"]),
        ("bold", "The alphabet in bold", BOLD, "big bold", list("ابتثجحخدذرزسشصضطظعغفقكلمنهويءأإآؤئةى")),
        ("alike", "Letters that are easy to mix up", ALIKE, "mid", ["ب ت ث ن ي", "ج ح خ", "د ذ ر ز", "س ش", "ص ض ط ظ", "ع غ ء", "ف ق", "ك ل", "ه ة", "و ؤ", "ي ى ئ"]),
        ("text", "Normal reading size", UNEVEN, "text", AR.split()),
        ("small", "Small text", "Tap any word that is hard to read.", "small", AR.split()),
        ("points", "Vowel marks", "Tap a word if a mark is missing, misplaced or touching.", "points", AR_POINTS.split()),
        ("mixed", "Beside English and numbers", "Does the Arabic look the same size and weight as the English?", "text", ["مرحبا", "Hello", "القاهرة", "Cairo", "2026", "٢٠٢٦", "كتاب", "Book", "ماء", "Water"]),
        ("persian", "Persian (only if you read it)", UNEVEN, "text", FA.split() + ["۱۲۳۴۵۶۷۸۹۰"]),
        ("urdu", "Urdu (only if you read it)", "This is the plain, level style and not the sloping Nastaliq style. Tap any word that looks wrong for that style.", "text", UR.split()),
    ])}

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>%(name)s reader test</title>
<meta name="claude:search" content="A one-page reading test for the %(name)s letters of the Arbux font. A native reader taps any letter or word that looks wrong, answers three short questions, then copies the result to send back. White page with a deep blue heading; large letter tiles and sample text.">
<style>
@font-face{font-family:Arbux;src:url(data:font/woff2;base64,%(latin)s);font-weight:200 800}
@font-face{font-family:ArbuxNew;src:url(data:font/woff2;base64,%(font)s);font-weight:200 800}
:root{color-scheme:light dark;--bg:light-dark(#fff,#10131f);--ink:light-dark(#14172b,#f1f2fa);--soft:light-dark(#5a5f7a,#a9aec8);--line:light-dark(#d5d8e6,#383d57);--head:#1c2a7a;--bad:light-dark(#d3222a,#ff7a78);--badbg:light-dark(#ffe3e2,#4a1a22);--act:light-dark(#1c2a7a,#c3ccff);--acton:light-dark(#fff,#10131f)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Arbux,ArbuxNew,system-ui,sans-serif;font-optical-sizing:auto;overflow-x:clip}
header{background:var(--head);color:#fff}header,main{padding:32px max(16px,calc(50vw - 480px))}
h1{font-size:clamp(30px,6vw,46px);line-height:1.08;margin:0 0 12px;font-weight:600}h2{font-size:22px;line-height:1.25;margin:0 0 2px}
header p{margin:0 0 6px;max-width:38em}header [lang]{font-size:21px;text-align:start}
section{padding:0 0 36px}section>p{margin:0 0 14px;color:var(--soft)}
.set{display:flex;flex-wrap:wrap}
.set button{font:inherit;color:inherit;background:none;border:1px solid transparent;border-radius:8px;cursor:pointer;padding:2px 5px;min-height:44px}
.big button{font-size:56px;line-height:1.3;min-width:84px;border-color:var(--line);margin:4px}.bold button{font-weight:800}
.mid button{font-size:40px;line-height:1.3;padding:4px 18px;border-color:var(--line);margin:4px}
.text button{font-size:22px}.small button{font-size:12px;min-width:32px}.points button{font-size:34px;line-height:1.9}
.set button:hover{border-color:var(--soft)}button:focus-visible,select:focus-visible,textarea:focus-visible,input:focus-visible{outline:3px solid var(--act);outline-offset:2px}
.set button[aria-pressed=true]{background:var(--badbg);border-color:var(--bad);color:var(--bad)}
label{display:block;margin:0 0 16px;font-weight:600}select,textarea,input{display:block;width:100%%;max-width:36em;margin-top:4px;font:inherit;font-weight:400;color:inherit;background:var(--bg);border:1px solid var(--soft);border-radius:8px;padding:10px;min-height:44px}
textarea{min-height:110px}.act{font:inherit;font-weight:600;background:var(--act);color:var(--acton);border:0;border-radius:8px;padding:12px 22px;min-height:48px;cursor:pointer}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;border:1px solid var(--line);border-radius:8px;padding:14px;margin:16px 0}
</style></head><body>
<header><h1>Does this %(name)s look right?</h1>
<p>Tap any letter or word that looks wrong to you. Tap again to undo. It takes about five minutes.</p>
<p lang="%(lang)s" dir="%(dir)s">%(own)s</p></header>
<main><div id="parts"></div>
<section><h2>Overall</h2><p>A few quick answers, then copy the result.</p>
<label for="natural">Does it look like it was made by someone who reads %(name)s?<select id="natural"><option value="">Choose one</option><option>Yes, fully</option><option>Mostly</option><option>Not really</option><option>No</option></select></label>
<label for="use">Would you read a long page in it?<select id="use"><option value="">Choose one</option><option>Yes</option><option>With some changes</option><option>No</option></select></label>
<label for="note">What should change?<textarea id="note"></textarea></label>
<label for="who">Your background (optional), for example "native reader" or "type designer"<input id="who"></label></section>
<section><h2>Send it back</h2><p>Copy this text and send it to the person who gave you the link. Nothing is sent by itself.</p>
<button class="act" id="copy">Copy my answers</button> <span id="said" role="status"></span>
<pre id="out"></pre></section></main>
<script>{
const parts=%(parts)s, KEY='arbux-reader-%(name)s', $=i=>document.getElementById(i), fields=['natural','use','note','who'];
let st={bad:{},f:{}};
const load=()=>{try{return JSON.parse(localStorage.getItem(KEY))}catch{return null}};
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(st))}catch{}};
$('parts').innerHTML=parts.map(([id,h,n,c,items])=>`<section><h2>${h}</h2><p>${n}</p><div class="set ${c}" lang="%(lang)s" dir="%(dir)s">${items.map((t,i)=>`<button id="${id}-${i}" aria-pressed="false">${t}</button>`).join('')}</div></section>`).join('');
const report=()=>{
  const L=['%(name)s reader test, preview %(version)s'];
  for(const [id,h,,,items] of parts){const b=items.map((t,i)=>st.bad[id+'-'+i]?`${t} (${i+1})`:'').filter(Boolean);L.push(`${h}: ${b.length?b.join(', '):'nothing marked'}`)}
  L.push('Made by a reader of the script: '+(st.f.natural||'no answer'),'Would read a long page: '+(st.f.use||'no answer'),'Changes: '+(st.f.note||'none given'),'Background: '+(st.f.who||'not given'));
  return L.join('\n')};
const show=()=>{for(const b of document.querySelectorAll('.set button'))b.setAttribute('aria-pressed',!!st.bad[b.id]);for(const i of fields)if($(i).value!==(st.f[i]||''))$(i).value=st.f[i]||'';$('out').textContent=report()};
const start=d=>{const s=d&&d.bad?d:load();if(s&&s.bad&&s.f)st=s;show()};
$('parts').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(st.bad[b.id])delete st.bad[b.id];else st.bad[b.id]=1;save();show()});
for(const i of fields)$(i).addEventListener('input',()=>{st.f[i]=$(i).value;save();$('out').textContent=report()});
$('copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(report());$('said').textContent='Copied. Now paste it into a message.'}catch{getSelection().selectAllChildren($('out'));$('said').textContent='Press copy on your device: the text is selected.'}});
const hot=window.claude&&window.claude.hot;
if(hot&&hot.snapshot)hot.snapshot(()=>st);
if(hot&&hot.ready)hot.ready(start);else start();
}</script></body></html>
"""


# Scripts drawn with tools/alphabet.py share one page: their parts come from the script module. {script: language code}
SMALL = {"cherokee": "chr", "lisu": "lis", "osage": "osa", "deseret": "en-Dsrt", "shavian": "en-Shaw", "olchiki": "sat", "tifinagh": "zgh",
         "osmanya": "so-Osma", "sorasompeng": "srb", "mro": "mro", "wancho": "nnp", "toto": "txo", "bassavah": "bsq", "nagmundari": "unr",
         "elbasan": "sq-Elba", "warangciti": "hoc", "sunuwar": "suz", "paucinhau": "ctd-Pauc", "vai": "vai", "thaana": "dv", "nko": "nqo", "adlam": "ff-Adlm", "rohingya": "rhg-Rohg", "newtailue": "khb-Talu", "taiviet": "blt-Tavt", "sundanese": "su-Sund", "limbu": "lif-Limb", "meeteimayek": "mni-Mtei", "lepcha": "lep-Lepc", "cham": "cja-Cham", "mandaic": "mid-Mand", "batak": "btk-Batk", "yezidi": "kmr-Yezi", "tangsa": "nst-Tnsa", "pahawh": "hmn-Hmng", "nyiakeng": "hmn-Hmnp", "sylotinagri": "syl-Sylo", "saurashtra": "saz", "gunjala": "gon-Gong", "masaram": "gon-Gonm", "chakma": "ccp", "todhri": "sq-Todr",
         "medefaidrin": "mis-Medf", "taile": "tdd",
         "kayahli": "eky", "rejang": "rej", "buginese": "bug", "tagalog": "tl-Tglg", "hanunoo": "hnn", "buhid": "bku", "tagbanwa": "tbw"} | bs.LANGS


def alike(script, c, n=12):
    """The pairs of letters that are hardest to tell apart at 12px in Arbux Regular."""
    import numpy as np
    import qa_script as qa
    L = c["letters"]; a = qa._images(qa.Face(f"{bs.OUT}/{bs.family(script).replace(' ', '')}[opsz,wght].ttf", 400, 12), L, c["ref"], 12)[:, 0].reshape(len(L), -1)
    a = a - a.mean(1, keepdims=True); a /= np.linalg.norm(a, axis=1, keepdims=True); near = np.triu(a @ a.T, 1)
    return [f"{L[i]} {L[j]}" for i, j in zip(*np.unravel_index(np.argsort(-near, axis=None)[:n], near.shape))]


def name(script):
    """The script's name for its readers. READER_NAME in the module gives one that is too long for the font's own name."""
    import importlib
    return getattr(importlib.import_module(f"script_{script}"), "READER_NAME", bs.family(script)[6:-8])


def small_parts(script):
    import importlib
    import qa_script as qa
    m = importlib.import_module(f"script_{script}"); c = qa.config(script); every = [chr(u) for u, _ in m.LETTERS.values() if u]
    text = c["pointed"].split(); groups = getattr(m, "READER", None)
    if groups:                      # a large script: a part for each language or kind, so that nobody has to judge signs they never use
        made_up = "Many of these words are made up, to show every sign beside others: judge only the look."
        parts = [part for i, (title, L) in enumerate(groups.items()) for part in ((f"group{i}", title, SHAPE + " Skip a part that you don't read.", "mid", list(L)), (f"bold{i}", f"{title}, in bold", BOLD, "mid bold", list(L)))]
        return parts + [("alike", "Signs that are easy to mix up", ALIKE, "mid", alike(script, c)), ("text", "Normal reading size", UNEVEN + " " + made_up, "text", text[:70]), ("small", "Small text", "Tap any word that is hard to read.", "small", text[:70])]
    rest = [x for x in every if x not in c["letters"]]
    parts = [("letters", "The letters", SHAPE, "big", c["letters"]), ("bold", "The letters in bold", BOLD, "big bold", c["letters"])]
    if rest:
        parts.append(("rest", "Small letters, signs and rare characters", SHAPE, "mid", rest))
    parts += [("alike", "Letters that are easy to mix up", ALIKE, "mid", alike(script, c)),
              ("text", "Normal reading size", UNEVEN + " Some sample words may be misspelled: judge only the look.", "text", text), ("small", "Small text", "Tap any word that is hard to read.", "small", text)]
    return parts


def line(script):
    """Line height that keeps letters with long tails, such as Balinese, out of the row below."""
    g = TTFont(f"{bs.OUT}/{bs.family(script).replace(' ', '')}[opsz,wght].ttf"); hh, box, up = g["hhea"], g["glyf"], g["head"].unitsPerEm; used = [box[n] for n in set(g.getBestCmap().values())]
    over = max(hh.descent - min(getattr(b, "yMin", 0) for b in used), max(getattr(b, "yMax", 0) for b in used) - hh.ascent)
    return round(max(1.3, (hh.ascent - hh.descent + 2 * over) / up), 2)


def small(scripts=SMALL, out="small", title="the smaller scripts"):
    """One page for several scripts: the page for one script, with a list at the top. The address ends in #cherokee and so on."""
    b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode(); font = lambda s: f"{bs.OUT}/{bs.family(s).replace(' ', '')}[opsz,wght].woff2"
    every = {s: dict(name=name(s), lang=l, dir="rtl" if s in bs.RTL else "ltr", version="1", line=line(s), parts=small_parts(s)) for s, l in scripts.items()}
    page = PAGE % dict(name="SCRIPT", latin=b64(f"{bs.bv.ROOT}/fonts/variable/ArbuxSans[opsz,wght].woff2"), font="FONT", lang="LANG", dir="DIR", own="", version="VERSION", parts="PARTS")

    def swap(a, b):
        nonlocal page
        assert a in page, a; page = page.replace(a, b)
    swap("<title>SCRIPT reader test", f"<title>Arbux reader test: {title}"); swap("for the SCRIPT letters", f"for {title}")
    swap("@font-face{font-family:ArbuxNew;src:url(data:font/woff2;base64,FONT);font-weight:200 800}", "\n".join(f"@font-face{{font-family:Arbux-{s};src:url(data:font/woff2;base64,{b64(font(s))});font-weight:200 800}}" for s in scripts))
    swap("Arbux,ArbuxNew,", "Arbux,var(--new),"); swap('<p lang="LANG" dir="DIR"></p>', '<label for="pick">Script<select id="pick"></select></label>')
    swap("Does this SCRIPT look right?", 'Does this <span class="nm"></span> look right?'); swap("someone who reads SCRIPT?", 'someone who reads <span class="nm"></span>?')
    swap("const parts=PARTS, KEY='arbux-reader-SCRIPT',", f"const ALL={json.dumps(every, ensure_ascii=False)};let key=ALL[location.hash.slice(1)]?location.hash.slice(1):Object.keys(ALL)[0],now=ALL[key];const")
    swap("(KEY)", "('arbux-reader-'+now.name)"); swap("(KEY,", "('arbux-reader-'+now.name,")
    swap("$('parts').innerHTML=parts.map(", "const draw=()=>{now=ALL[key];document.body.style.setProperty('--new','Arbux-'+key);document.body.style.setProperty('--line-height',now.line);for(const n of document.querySelectorAll('.nm'))n.textContent=now.name;$('pick').value=key;$('parts').innerHTML=now.parts.map(")
    swap('lang="LANG" dir="DIR"', 'lang="${now.lang}" dir="${now.dir}"'); swap("</section>`).join('');", "</section>`).join('')};")
    swap("'SCRIPT reader test, preview VERSION'", "now.name+' reader test, preview '+now.version"); swap("of parts)", "of now.parts)")
    swap("const start=d=>{", "$('pick').innerHTML=Object.keys(ALL).map(k=>`<option value=\"${k}\">${ALL[k].name}</option>`).join('');$('pick').addEventListener('change',e=>{key=e.target.value;st={bad:{},f:{}};draw();start()});draw();\nconst start=d=>{")
    swap("hot.snapshot(()=>st)", "hot.snapshot(()=>({...st,key}))"); swap("const s=d&&d.bad?d:load();", "if(d&&ALL[d.key]){key=d.key;draw()}const s=d&&d.bad?d:load();")
    swap("header p{", "header select{background:#fff;color:#14172b;max-width:20em}header p{")
    swap(".big button{font-size:56px;line-height:1.3;", ".big button{font-size:56px;line-height:var(--line-height);"); swap(".mid button{font-size:40px;line-height:1.3;", ".mid button{font-size:40px;line-height:var(--line-height);")
    if out != "small":
        swap('Does this <span class="nm"></span> look right?', 'Do these <span class="nm"></span> letters look right?'); swap("It takes about five minutes.", "There are many signs, so do only the parts you read.")
        swap("</title>", f'</title><meta name="claude:search" content="A test page for people who read {title}. They tap letters or words that look wrong in the Arbux preview fonts, answer three short questions and copy the result to send back.">')
    out = f"{bs.OUT}/{out}-reader-test.html"; open(out, "w", encoding="utf8").write(page); print(out, len(page) // 1024, "KB")


def main(script):
    c = SCRIPTS[script]; b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
    font = f"{bs.OUT}/{bs.family(script).replace(' ', '')}[opsz,wght].woff2"
    html = PAGE % dict(c, latin=b64(f"{bs.bv.ROOT}/fonts/variable/ArbuxSans[opsz,wght].woff2"), font=b64(font),
                       parts=json.dumps(c["parts"], ensure_ascii=False))
    out = f"{bs.OUT}/{script}-reader-test.html"; open(out, "w", encoding="utf8").write(html); print(out, len(html) // 1024, "KB")


if __name__ == "__main__":
    if "," in sys.argv[1]:
        some = sys.argv[1].split(","); names = [name(s) for s in some]
        small({s: SMALL[s] for s in some}, "-".join(some), ", ".join(names[:-1]) + " and " + names[-1])
    else:
        small() if sys.argv[1] == "small" else main(sys.argv[1])
