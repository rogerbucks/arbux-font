// Measures the stand-in fonts of web/arbux.css: how much to scale a device's own font so that text already takes the room Arbux will need,
// and the page doesn't jump when Arbux arrives.
//
//   node tools/fit_standin.js [folder with roboto-latin-400-normal.woff2 and friends, from the npm package @fontsource/roboto]
//
// For each style it sets 60 paragraphs of the test book at 22 column widths, first in Arbux and then in the scaled font, and counts how often
// a paragraph gets a different number of lines. Liberation Sans stands for Arial (same widths). Needs Playwright.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.dirname(__dirname), roboto = process.argv[2];
const text = fs.readFileSync(`${root}/specimens/book/alice.txt`, 'utf8').split(/\n\s*\n/).map(t => t.replace(/\s+/g, ' ')).filter(t => t.length > 180 && t.length < 700).slice(0, 60);
const data = file => `url(data:font/woff2;base64,${fs.readFileSync(file).toString('base64')})`;
const cases = [];
for (const [family, file] of [['Arbux Sans', 'ArbuxSans'], ['Arbux Easy Read', 'ArbuxEasyRead'], ['Arbux Narrow', 'ArbuxNarrow'], ['Arbux Joined', 'ArbuxJoined']])
  for (const [weight, italic] of file === 'ArbuxJoined' ? [[400, 0], [700, 0]] : [[400, 0], [700, 0], [400, 1], [700, 1]]) {
    const web = data(`${root}/fonts/variable/${file}${italic ? '-Italic' : ''}[${file === 'ArbuxJoined' ? 'wght' : 'opsz,wght'}].woff2`);
    const local = 'Liberation Sans' + (weight === 700 ? ' Bold' : '') + (italic ? ' Italic' : '');
    cases.push([family, weight, italic, 'Arial', web, `local("${local}")`]);
    if (roboto) cases.push([family, weight, italic, 'Roboto', web, data(`${roboto}/roboto-latin-${weight}-${italic ? 'italic' : 'normal'}.woff2`)]);
  }

(async () => {
  const browser = await chromium.launch(), page = await browser.newPage();
  await page.goto('file://' + root + '/README.md');
  for (const [family, weight, italic, other, web, src] of cases) {
    const best = await page.evaluate(async ([text, weight, web, src]) => {
      const add = async (name, s, more) => { const f = new FontFace(name, s, more); document.fonts.add(await f.load()); return f; };
      const box = document.createElement('div'); document.body.append(box);
      const draw = (font, width) => { box.style.cssText = `font:${weight} 17px/25px "${font}";width:${width}px`; return text.map(t => (box.textContent = t, box.offsetHeight)); };
      const across = font => { const s = document.createElement('span'); s.style.cssText = `font:${weight} 17px "${font}";white-space:nowrap`; document.body.append(s); const w = text.reduce((n, t) => (s.textContent = t, n + s.getBoundingClientRect().width), 0); s.remove(); return w; };
      const used = [await add('arbux', web, { weight: '200 800' }), await add('plain', src, { weight: String(weight) })];
      const widths = Array.from({ length: 22 }, (_, i) => 280 + 20 * i), want = widths.map(w => draw('arbux', w));
      const wrong = font => { let n = 0; widths.forEach((w, i) => draw(font, w).forEach((h, j) => n += h !== want[i][j])); return n / widths.length / text.length * 100; };
      const middle = across('arbux') / across('plain') * 100, before = wrong('plain'), tried = [];
      for (let d = -1.5; d <= 1.5; d += 0.25) {
        const size = Math.round((middle + d) * 10) / 10, name = 'x' + Math.round(size * 10);
        used.push(await add(name, src, { weight: String(weight), sizeAdjust: size + '%' })); tried.push([wrong(name), size]);
      }
      used.forEach(f => document.fonts.delete(f)); box.remove();
      tried.sort((a, b) => a[0] - b[0]);
      return { size: tried[0][1], after: tried[0][0].toFixed(1), before: before.toFixed(1) };
    }, [text, weight, web, src]);
    console.log(`${family} ${weight}${italic ? ' italic' : ''}: ${other} at ${best.size}% (ascent ${(10750 / best.size).toFixed(1)}%, descent ${(3300 / best.size).toFixed(1)}%), ` +
                `${best.after} of 100 paragraphs change height, ${best.before} without it`);
  }
  await browser.close();
})();
