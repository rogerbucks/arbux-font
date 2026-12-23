// Compares Arbux Sans line width with Inter, the Mac system font and Helvetica, and draws the picture.
// Usage: node measure_sizing.js <ArbuxSans VF .woff2> <Inter-Regular .otf> <output.png>
// Needs Playwright with Chromium. Mac widths come from sizing-mac-widths.json (see sizing-mac-snippet.js).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const [arbux, inter, output] = process.argv.slice(2);
if (!output) {
  console.error('Usage: node measure_sizing.js <ArbuxSans.woff2> <Inter-Regular.otf> <output.png>');
  process.exit(1);
}
const read = (name) => JSON.parse(fs.readFileSync(path.join(__dirname, name), 'utf8'));
const TEXTS = read('sizing-texts.json');
const MAC = read('sizing-mac-widths.json');
const SIZES = [8, 10, 12, 14, 16, 18, 20, 24];
const dataUrl = (file) => 'data:font/x;base64,' + fs.readFileSync(file).toString('base64');
const FACES = `@font-face{font-family:AX;src:url(${dataUrl(arbux)});font-weight:200 800}
@font-face{font-family:IN;src:url(${dataUrl(inter)})}`;

/** Text widths in em for each font, text and size. */
async function measure(page) {
  await page.setContent(`<style>${FACES}
    span{white-space:nowrap;position:absolute;text-rendering:geometricPrecision}</style><body>`);
  return page.evaluate(async ({ TEXTS, SIZES }) => {
    const out = {};
    for (const font of ['AX', 'IN']) {
      await document.fonts.load('16px ' + font);
      out[font] = {};
      for (const key in TEXTS) {
        out[font][key] = {};
        for (const size of SIZES) {
          const e = document.createElement('span');
          e.style.font = `${size}px ${font}`;
          e.textContent = TEXTS[key];
          document.body.append(e);
          out[font][key][size] = e.getBoundingClientRect().width / size;
          e.remove();
        }
      }
    }
    return out;
  }, { TEXTS, SIZES });
}

function chart(series) {
  const x = (s) => 60 + (s - 8) * 48;
  const y = (v) => 270 - v * 10;
  let g = '';
  for (const v of [0, 5, 10, 15, 20]) {
    g += `<line x1="60" x2="828" y1="${y(v)}" y2="${y(v)}" stroke="#e4e3df"/>
      <text x="50" y="${y(v) + 4}" text-anchor="end">${v ? `+${v}%` : 'same'}</text>`;
  }
  for (const s of SIZES) g += `<text x="${x(s)}" y="292" text-anchor="middle">${s}px</text>`;
  for (const { name, color, values, labelDy } of series) {
    const at16 = values[SIZES.indexOf(16)];
    const last = values[values.length - 1];
    g += `<polyline fill="none" stroke="${color}" stroke-width="2"
      points="${values.map((v, i) => `${x(SIZES[i])},${y(v)}`).join(' ')}"/>`;
    values.forEach((v, i) => {
      g += `<circle cx="${x(SIZES[i])}" cy="${y(v)}" r="4.5" fill="${color}" stroke="#fff" stroke-width="2"/>`;
    });
    g += `<text x="842" y="${y(last) + 4}" class="n">vs ${name} <tspan class="v">+${Math.round(last)}%</tspan></text>
      <text x="${x(16)}" y="${y(at16) + labelDy}" text-anchor="middle" class="v">+${Math.round(at16)}%</text>`;
  }
  return `<svg width="1080" height="305">${g}</svg>`;
}

function pageHtml(series) {
  const sample = (font, lineHeight, title) => `<div style="width:515px"><div class="t">${title}</div>
    <div style="font:16px/${lineHeight} ${font}">${TEXTS.prose}</div></div>`;
  return `<style>${FACES}
    body{margin:0;padding:32px 40px;background:#fff;color:#222;font:14px IN;width:1080px}
    h2{font:600 22px AX;margin:0 0 4px}.s{color:#666;margin:0 0 14px}
    svg text{font:13px IN;fill:#666}svg .n{fill:#222}svg .v{font-weight:700;fill:#222}
    .r{display:grid;grid-template-columns:repeat(2,max-content);gap:24px 50px}
    .t{font:12px IN;color:#666;margin-bottom:6px}</style>
    <h2>How much wider Arbux runs</h2>
    <p class="s">Extra line width for the same paragraph at the same text size, regular weight</p>
    ${chart(series)}
    <h2 style="margin-top:26px">Recommended reading text: 16px, line height 1.6</h2>
    <p class="s">The same paragraph in the same 515px column</p>
    <div class="r">${sample('AX', 1.6, 'Arbux 16px, line height 1.6')}${sample('IN', 1.5, 'Inter 16px, line height 1.5')}</div>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1160, height: 800 }, deviceScaleFactor: 2 });
  const widths = await measure(page);
  const wider = (other, key) => SIZES.map((s) => 100 * (widths.AX[key][s] / other[key][s] - 1));
  const others = { 'Mac system font': MAC['system-ui'], Inter: widths.IN, Helvetica: MAC.Helvetica };
  for (const key in TEXTS) {
    console.log(`\n${key}: how much wider Arbux is`);
    const rows = {};
    SIZES.forEach((s, i) => {
      rows[s + 'px'] = Object.fromEntries(
        Object.entries(others).map(([name, o]) => [name, `+${wider(o, key)[i].toFixed(1)}%`]));
    });
    console.table(rows);
  }
  await page.setContent(pageHtml([
    { name: 'Helvetica', color: '#257de0', values: wider(others.Helvetica, 'prose'), labelDy: -11 },
    { name: 'Mac system font', color: '#f47230', values: wider(others['Mac system font'], 'prose'), labelDy: 20 },
    { name: 'Inter', color: '#00b894', values: wider(others.Inter, 'prose'), labelDy: -11 },
  ]));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  await page.screenshot({ path: output, fullPage: true });
  await browser.close();
})();
