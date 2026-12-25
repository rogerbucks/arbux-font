"""Check 5 for an overseas script: one page where a native reader taps whatever looks wrong, then copies the result.

    python3 tools/make_reader_page.py hebrew      # build/scripts/hebrew-reader-test.html (one file, fonts inside)
"""
import base64, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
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
SHAPE = "Is each letter the right shape? Does any look odd, childish or foreign?"
BOLD = "Same question. Look for gaps that close up."
ALIKE = "Tap a group if you had to look twice."
UNEVEN = "Tap any word that looks uneven, too tight or too loose."


def span(a, b): return [chr(u) for u in range(a, b + 1)]


SCRIPTS = {"hebrew": dict(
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
.big button{font-size:56px;line-height:1.3;width:84px;border-color:var(--line);margin:4px}.bold button{font-weight:800}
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


def main(script):
    c = SCRIPTS[script]; b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
    font = f"{bs.OUT}/{bs.family(script).replace(' ', '')}[opsz,wght].woff2"
    html = PAGE % dict(c, latin=b64(f"{bs.bv.ROOT}/fonts/variable/ArbuxSans[opsz,wght].woff2"), font=b64(font),
                       parts=json.dumps(c["parts"], ensure_ascii=False))
    out = f"{bs.OUT}/{script}-reader-test.html"; open(out, "w", encoding="utf8").write(html); print(out, len(html) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1])
