"""Builds the Arbux symbols-in-sentences review page.
Run: python3 make_symbols_page.py <folder with the variable .woff2 files> <build label> <out.html>
Stops if any symbol in the fonts is missing from the sentences, or any sentence needs a character the fonts lack."""
import base64, html, os, sys, unicodedata
from fontTools.ttLib import TTFont

GROUPS = [
 ("Arrows", [
  "Drag left ← or right → to reorder, then ↑ up or ↓ down.",
  "Pan ↔ sideways or ↕ up and down with two fingers.",
  "Corners: ↖ top left, ↗ top right, ↘ bottom right, ↙ bottom left.",
  "Swap A⇄B, sort ⇅ by date, or follow the ⇢ dotted link.",
  "Draft ⇒ review ⇐ feedback ⟶ published ➡ archive.",
  "Expand ⤢ to fill the page, or ⤡ shrink it back.",
  "File → Export → PDF (3→4 pages), x→y, H→H.",
 ]),
 ("Circled numbers", [
  "Do ① first, then ② and ③ before lunch.",
  "Steps ④⑤⑥ need sign-off; ⑦, ⑧ and ⑨ do not.",
  "See notes ⑩ ⑪ ⑫ ⑬ and ⑭ on page 14.",
  "Items ⑮ to ⑳: ⑯, ⑰, ⑱ and ⑲ are done.",
 ]),
 ("Ticks, crosses and stars", [
  "✓ Saved, ✗ rejected, ✕ closed and ✖ deleted.",
  "☐ To do, ☑ done, ☒ cancelled: 3 of 12 left.",
  "Rated ★★★★☆ by 48 readers, ✦ new this week.",
  "Yes✓ No✗ OK ✓, (✓) and “✓” in quotes.",
 ]),
 ("Shapes", [
  "Open ▶ or close ▼ a branch, and go back ◀ any time.",
  "Sales ▲ 12% and costs ▽ 4%, target △ 15%.",
  "Small menus use ▾ and ▴ beside the label.",
  "Status: ● live, ◐ half done, ○ not started, ◌ hidden.",
  "Key: ■ owned, □ shared, ◆ milestone, ◇ decision, ◊ option.",
  "Pause ❚❚ here ─ thin rule ─ and ━ thick rule ━ there.",
 ]),
 ("App icons", [
  "⚠ Warning: battery low ⚡ plug in now.",
  "⌂ Home, ⌨ Keyboard, ✎ Edit, ✉ Mail and ⚑ Flag.",
  "⏰ Alarm at 7:30, ⏱ timer 05:00, ⏳ please wait.",
  "☀ Sunny, ☼ bright, ☁ cloudy, 24° by noon.",
  "I ♥ this ❤ song ♪ on repeat.",
  "Copy ⧉ the note or go ⛶ full screen.",
 ]),
 ("Maths in text", [
  "If a ≤ b and b ≥ c, then a ≠ c but a ≈ b.",
  "p ∧ q, p ∨ q, and 7 − 3 = 4, up to ∞.",
  "∑ of all, ∏ of all, √16, ∫ area, ∂y and ∆x.",
  "The value ⟦x⟧ sits inside double brackets.",
 ]),
 ("Everyday signs", [
  "ℹ Note № 8: © 2026 Arbux ® at 21° north.",
  "She said «stop» … then 9 ÷ 3 × 2 = 6 ± 1.",
 ]),
]
FACES = [("Arbux Sans", "ArbuxSans[opsz,wght]", "normal"), ("Arbux Sans", "ArbuxSans-Italic[opsz,wght]", "italic"),
         ("Arbux Mono", "ArbuxMono[opsz,wght]", "normal"), ("Arbux Mono", "ArbuxMono-Italic[opsz,wght]", "italic")]


def is_symbol(ch):
    return 0x2190 <= ord(ch) < 0xFB00 or ch in "ℹ№©®°«»…÷×±"


def main(folder, label, out):
    ff, text = "", "".join(s for _, ss in GROUPS for s in ss)
    for fam, name, style in FACES:
        path = os.path.join(folder, name + ".woff2")
        cmap = set(TTFont(path).getBestCmap())
        lacking = sorted({c for c in text if ord(c) not in cmap})
        unseen = [chr(u) for u in sorted(cmap) if is_symbol(chr(u)) and chr(u) not in text]
        if lacking or unseen:
            sys.exit(f"{name}: font lacks {lacking}; sentences miss {unseen}")
        b = base64.b64encode(open(path, "rb").read()).decode()
        ff += (f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b}) format('woff2');"
               f"font-style:{style};font-weight:200 800}}\n")
    body, n = [], 0
    for title, sents in GROUPS:
        rows = []
        for s in sents:
            n += 1
            big = "".join(
                f'<span class="s" role="button" tabindex="0" aria-pressed="false" data-r="{n}" '
                f'aria-label="{unicodedata.name(c).lower()}">{c}</span>' if is_symbol(c) else html.escape(c) for c in s)
            small = "".join(f'<p class="t" style="font-size:{px}px"><i>{px}</i>{html.escape(s)}</p>' for px in (16, 11, 8))
            rows.append(f'<article id="r{n}"><p class="t big">{big}</p><div class="small" aria-hidden="true">{small}</div></article>')
        body.append(f'<section><h2>{title}</h2>{"".join(rows)}</section>')
    count = len({c for c in text if is_symbol(c)})
    page = TEMPLATE.replace("COUNT", str(count)).replace("LABEL", html.escape(label)) \
        .replace("<!--ROWS-->", "\n".join(body)).replace("/*FF*/", ff, 1)
    open(out, "w").write(page)
    print("ok", count, "symbols,", n, "sentences,", len(page) // 1024, "KB")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arbux symbols in sentences</title>
<meta name="claude:search" content="A review page for the Arbux font symbols: arrows, circled numbers, ticks, shapes, app icons and maths signs shown inside ordinary sentences at 32, 16, 11 and 8 pixels. Tap a symbol to flag it, switch family, italic and weight in the bottom bar, then copy the list of flagged symbols. A type specimen and proofing sheet.">
<style>
/*FF*/
:root{color-scheme:light dark;--bg:light-dark(#fff,#121417);--ink:light-dark(#15181c,#eef0f2);--mute:light-dark(#5b6470,#9aa3ad);--acc:light-dark(#c93a22,#ff8068);--on:light-dark(#fff,#121417);--line:light-dark(#d9dce1,#353a40)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 'Arbux Sans',system-ui,sans-serif;overflow-x:clip;padding-bottom:140px}
header,main{max-width:1240px;margin:0 auto;padding:0 max(4vw,16px)}
header{padding-top:22px}h1{font-size:32px;line-height:1.1;margin:0 0 4px}header p{margin:0;color:var(--mute)}
h2{font-size:20px;margin:34px 0 0}
article{border-top:1px solid var(--line);padding:14px 0 12px}
.t{margin:0;overflow-wrap:break-word}
main .t{font-family:var(--fam),system-ui;font-weight:var(--wt);font-style:var(--st)}
.big{font-size:32px;line-height:1.45}
.small .t{line-height:1.5}.small{margin-top:6px}
.small i{display:inline-block;width:30px;font:13px/1 system-ui,sans-serif;color:var(--mute)}
.s{position:relative;cursor:pointer;border-radius:4px}
.s::after{content:"";position:absolute;inset:-4px -5px}
.s:hover{color:var(--acc)}
.s[aria-pressed=true]{background:var(--acc);color:var(--on)}
:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
nav{position:fixed;inset:auto 0 0;background:var(--bg);border-top:1px solid var(--line);padding:6px max(4vw,16px) calc(6px + env(safe-area-inset-bottom,0px))}
nav>div{max-width:1240px;margin:0 auto;display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center}
button,label.ck{font:600 15px/1 'Arbux Sans',system-ui,sans-serif;min-height:44px;padding:0 14px;border-radius:10px;border:1px solid var(--line);background:none;color:var(--ink);display:inline-flex;align-items:center;gap:8px;cursor:pointer}
button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
#copy{background:var(--acc);border-color:var(--acc);color:var(--on)}#copy:disabled{opacity:.55;cursor:default}
.w{display:flex;align-items:center;gap:8px;flex:1 1 170px;font-size:15px}.w input{flex:1;accent-color:var(--acc);min-height:44px}
#out{width:100%;font:16px/1.4 system-ui,sans-serif;height:90px;background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:8px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
</style></head><body>
<header><h1>Arbux symbols in sentences</h1><p>Tap any symbol that looks wrong, then copy your marks into the chat. Try weight 800 too, where small gaps can fill in. COUNT symbols, LABEL.</p></header>
<main id="m">
<!--ROWS-->
</main>
<nav aria-label="Review controls"><div>
<button id="mono" aria-pressed="false">Mono</button><button id="ital" aria-pressed="false">Italic</button>
<label class="w" for="wt">Weight <input id="wt" type="range" min="200" max="800" step="100" value="400"><span id="wr">400</span></label>
<button id="clear" hidden>Clear</button><button id="copy" disabled>Copy marks</button>
<textarea id="out" hidden readonly aria-label="Your marks, ready to copy"></textarea>
<span class="sr" role="status" id="say"></span>
</div></nav>
<script>
{
const $=i=>document.getElementById(i),K='arbux-symbols-marks';
// a mark is "character|family|style|weight|sentence", so the same symbol can be flagged in each style
let marks=new Set(),last=null;
try{marks=new Set(JSON.parse(localStorage.getItem(K)||'[]'))}catch(e){}
const on=i=>$(i).getAttribute('aria-pressed')==='true';
const face=()=>[on('mono')?'Mono':'Sans',on('ital')?'italic':'upright',$('wt').value].join('|');
const key=s=>[s.textContent,face(),s.dataset.r].join('|');
const syms=[...document.querySelectorAll('.s')];
function draw(){
 $('m').style.setProperty('--fam',on('mono')?"'Arbux Mono'":"'Arbux Sans'");
 $('m').style.setProperty('--st',on('ital')?'italic':'normal');$('m').style.setProperty('--wt',$('wt').value);
 $('wr').textContent=$('wt').value;
 syms.forEach(s=>s.setAttribute('aria-pressed',marks.has(key(s))));
 $('copy').disabled=!marks.size;$('copy').textContent=marks.size?'Copy '+marks.size+(marks.size>1?' marks':' mark'):'Copy marks';
 $('clear').hidden=!marks.size&&!last;$('clear').textContent=marks.size?'Clear':'Undo clear';
 $('out').hidden=true;
 try{localStorage.setItem(K,JSON.stringify([...marks]))}catch(e){}
}
const flip=s=>{const k=key(s);marks.has(k)?marks.delete(k):marks.add(k);last=null;draw()};
$('m').addEventListener('click',e=>{const s=e.target.closest('.s');if(s)flip(s)});
$('m').addEventListener('keydown',e=>{const s=e.target.closest('.s');if(s&&(e.key==='Enter'||e.key===' ')){e.preventDefault();flip(s)}});
for(const i of ['mono','ital'])$(i).addEventListener('click',()=>{$(i).setAttribute('aria-pressed',!on(i));draw()});
$('wt').addEventListener('input',draw);
$('clear').addEventListener('click',()=>{if(marks.size){last=marks;marks=new Set()}else{marks=last;last=null}draw()});
$('copy').addEventListener('click',async()=>{
 const by={};for(const k of marks){const [c,f,st,w,r]=k.split('|');(by[f+' '+st+' '+w]??=[]).push(c+' (sentence '+r+')')}
 const t='Symbols to fix (LABEL):\n'+Object.entries(by).map(([f,l])=>f+': '+l.join(', ')).join('\n');
 try{await navigator.clipboard.writeText(t);$('copy').textContent='Copied';$('say').textContent='Marks copied'}
 catch(e){$('out').hidden=false;$('out').value=t;$('out').select();$('say').textContent='Select and copy the text'}
});
draw();
}
</script></body></html>"""

if __name__ == "__main__":
    main(*sys.argv[1:4])
