"""Write specimens/kerning.html: review page for letter pairs. Tap a pair to flag it."""
import base64, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b64 = base64.b64encode(open(f"{ROOT}/build/var/ArbuxSans[opsz,wght].woff2", "rb").read()).decode()

UC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LC = "abcdefghijklmnopqrstuvwxyz"
GROUPS = [
    ("Capitals: diagonals and overhangs",
     "AV AW AY AT AO AC AG AQ AU VA WA YA TA LT LV LW LY LO FA PA KO RO RT RV RW RY "
     "OA OV OW OX OY OT DA DV DW DY XO TO YO VO WO BV BY BA EO CO GO SO JA UA AJ LJ TJ"),
    ("Capital then lowercase",
     "Ta Te To Tr Tu Ty Tw Tc Ts Va Ve Vo Vu Vy Wa We Wo Wr Wy Ya Ye Yo Yu Ly Lu Fa Fe Fo Fr Pa Pe Po "
     "Ka Ke Ko Ku Ky Ra Re Ro Ry Av Aw Ay Au Ha Ho He Hn Hl Oa Ox Oy Ja Jo Ca Ce Co Cy Sy Sa Xa Xo Xe Ga Go Ba Bo"),
    ("Lowercase",
     "av aw ay ka ke ko ky rv ry ra re ro rt rn rm rs rx rg r. ve vo va vy we wo wa wy ye yo ya yv xo xe xa "
     "ko kx kv ok ox oy ov ow ex ev ey ew ty tv tw ft fo fa fe ff fj fl ft f. gj gy jj oj ij dj lo ol lt tl "
     "il li ll lj ce co cy sa so sy zo oz az za ze"),
    ("Punctuation",
     "T. T, P. P, F. F, V. V, W. W, Y. Y, r. r, y. y, v. v, w. w, f. f, 7. 7, L' L\" 'A \"A A' A\" 's 'd 'o \"o "
     "o. o, n. n, e. e, a. a, k. x. z. 1. 4. 6. 9. o: o; o! o? (o (T (V (j o) T) l) .\" ,\" .' ,'"),
    ("Figures",
     "10 11 12 13 14 15 16 17 18 19 20 21 31 41 51 61 71 81 91 70 74 47 72 27 77 44 1. 7. 4, 1st 2nd 3rd 4th L1 T7 Y7"),
]

html = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arbux Sans kerning review</title>
<meta name="claude:search" content="A kerning review sheet for an original rounded sans-serif font. Hundreds of letter pairs, capitals, lowercase, punctuation and figures, each shown between neutral letters in large type. Tapping a pair flags it as too loose or too tight and builds a list to copy back.">
<style>
@font-face{font-family:'Arbux Sans';src:url(data:font/woff2;base64,B64) format('woff2');font-weight:200 800}
:root{color-scheme:light dark;--bg:light-dark(#fff,#121417);--ink:light-dark(#15181c,#eef0f2);--mute:light-dark(#5b6470,#9aa3ad);--acc:#e8553d;--blu:#2f6fd6;--soft:light-dark(#f6f7f9,#1c1f23);--line:light-dark(#d9dce1,#353a40)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 'Arbux Sans',system-ui,sans-serif;overflow-x:clip}
.band{padding:clamp(20px,3vw,40px) max(4vw,16px)}.wrap{max-width:1240px;margin:0 auto}
header{background:var(--acc);color:#fff}
h1{font-size:clamp(30px,5vw,48px);line-height:1.05;margin:0 0 10px;font-weight:700}header p{margin:0;max-width:70ch;font-size:17px}
h2{font-size:22px;margin:26px 0 8px;font-weight:600}
.ctl{display:flex;flex-wrap:wrap;gap:6px 18px;align-items:center;margin:0 calc(-1*max(4vw,16px));padding:8px max(4vw,16px);position:sticky;top:0;z-index:5;background:var(--bg);box-shadow:0 6px 12px -10px rgba(0,0,0,.4)}
.ctl label{display:flex;gap:8px;align-items:center;flex:1 1 220px;font-size:15px}
input[type=range]{flex:1;accent-color:var(--acc);min-height:44px}
.read{font-weight:700;min-width:7ch}
.seg{display:flex;gap:4px}.seg button{font:inherit;font-size:15px;min-height:40px;padding:4px 12px;border-radius:10px;border:2px solid var(--line);background:var(--bg);color:var(--ink);cursor:pointer}
.seg button[aria-pressed=true]{border-color:var(--ink);font-weight:700}
.seg .lo[aria-pressed=true]{background:var(--acc);border-color:var(--acc);color:#fff}.seg .ti[aria-pressed=true]{background:var(--blu);border-color:var(--blu);color:#fff}
:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.grid{display:flex;flex-wrap:wrap;gap:6px}
.p{font:inherit;color:var(--ink);background:var(--soft);border:2px solid transparent;border-radius:10px;padding:2px 10px;cursor:pointer;white-space:pre;line-height:1.3;min-height:44px}
.p .ctx{color:var(--mute)}
.p.lo{border-color:var(--acc);background:light-dark(#fff1ec,#2a1c18)}.p.ti{border-color:var(--blu);background:light-dark(#edf3fd,#18202c)}
.p.lo::after{content:' loose';font-size:12px;color:var(--acc)}.p.ti::after{content:' tight';font-size:12px;color:var(--blu)}
.out{margin-top:10px;display:flex;gap:10px;align-items:flex-start;flex-wrap:wrap}
textarea{flex:1 1 420px;min-height:70px;font:15px/1.4 ui-monospace,monospace;padding:8px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink)}
.out button{font:inherit;font-size:15px;min-height:40px;padding:4px 16px;border-radius:10px;border:0;background:var(--acc);color:#fff;cursor:pointer}
.note{color:var(--mute);font-size:15px;margin:4px 0 0}
</style></head><body>
<header class="band"><div class="wrap">
<h1>Kerning review</h1>
<p>Each pair sits between neutral letters (H for capitals, n for lowercase) so you judge it against normal spacing. Pick "Too loose" or "Too tight", then tap any pairs that look wrong. Copy the list at the bottom and paste it to me.</p>
</div></header>
<section class="band"><div class="wrap">
<div class="ctl">
<div class="seg" role="group" aria-label="Flag mode"><button class="lo" id="mlo" aria-pressed="true">Too loose</button><button class="ti" id="mti" aria-pressed="false">Too tight</button></div>
<label for="w">Weight <input id="w" type="range" min="200" max="800" value="400"></label><span class="read" id="wr"></span>
<label for="s">Size <input id="s" type="range" min="12" max="96" value="40"></label><span class="read" id="sr"></span>
<label style="flex:0 0 auto"><input type="checkbox" id="ctx" checked> Neutral letters</label>
</div>
<div id="groups"></div>
<h2>Your list</h2>
<div class="out"><textarea id="list" readonly aria-label="Flagged pairs" placeholder="Tap pairs above to add them here"></textarea><button id="copy" type="button">Copy</button></div>
<p class="note">Flags note the weight you were viewing, since bold and light are kerned separately.</p>
</div></section>
<script>
{
const GROUPS=GROUPS_JSON;
const $=i=>document.getElementById(i);let mode='lo';const flags=new Map();
const isUp=c=>c>='A'&&c<='Z'||c>='0'&&c<='9';
GROUPS.forEach(([title,pairs])=>{const h=document.createElement('h2');h.textContent=title;$('groups').appendChild(h);
 const g=document.createElement('div');g.className='grid';$('groups').appendChild(g);
 pairs.split(' ').filter(Boolean).forEach(pr=>{const b=document.createElement('button');b.className='p';b.type='button';b.dataset.pair=pr;
  const lc=ch=>ch>='a'&&ch<='z'?'nn':'HH',cl=lc(pr[0]),cr=lc(pr[pr.length-1]);
  b.innerHTML='<span class="ctx">'+cl+'</span>'+pr.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'<span class="ctx">'+cr+'</span>';
  b.setAttribute('aria-label','pair '+pr);
  b.addEventListener('click',()=>{const key=pr+' @'+$('w').value;const cur=b.classList.contains(mode);b.classList.remove('lo','ti');
   for(const k of [...flags.keys()])if(k.startsWith(pr+' @'))flags.delete(k);
   if(!cur){b.classList.add(mode);flags.set(key,mode==='lo'?'too loose':'too tight')}
   $('list').value=[...flags].map(([k,v])=>k.replace(' @',' (weight ')+'): '+v).join('\n')});
  g.appendChild(b)})});
function upd(){const w=$('w').value,s=$('s').value;$('wr').textContent=w;$('sr').textContent=s+'px';
 $('groups').style.fontWeight=w;document.querySelectorAll('.p').forEach(p=>p.style.fontSize=s+'px');
 document.querySelectorAll('.ctx').forEach(c=>c.style.display=$('ctx').checked?'':'none')}
for(const i of ['w','s','ctx'])$(i).addEventListener('input',upd);
$('mlo').onclick=()=>{mode='lo';$('mlo').setAttribute('aria-pressed','true');$('mti').setAttribute('aria-pressed','false')};
$('mti').onclick=()=>{mode='ti';$('mti').setAttribute('aria-pressed','true');$('mlo').setAttribute('aria-pressed','false')};
$('copy').onclick=async()=>{const t=$('list');t.select();try{await navigator.clipboard.writeText(t.value);$('copy').textContent='Copied'}catch(e){document.execCommand('copy');$('copy').textContent='Selected, press Cmd+C'}setTimeout(()=>$('copy').textContent='Copy',2000)};
upd();
}
</script></body></html>"""
import json
html = html.replace("B64", b64, 1).replace("GROUPS_JSON", json.dumps(GROUPS))
open(f"{ROOT}/specimens/kerning.html", "w").write(html)
print("ok", len(html))
