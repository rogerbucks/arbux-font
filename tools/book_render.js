// Draws pages of the test book in Chromium for qa_book.py.
// node tools/book_render.js jobs.json   (needs Playwright; jobs: [{html, out, scale}])
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  // no hinting and sub-pixel letter positions, which is how Macs and iPhones draw text
  const browser = await chromium.launch({ args: ['--font-render-hinting=none', '--enable-font-subpixel-positioning', '--disable-lcd-text'] });
  for (const job of jobs) {
    const page = await browser.newPage({ viewport: { width: 1400, height: 900 }, deviceScaleFactor: job.scale });
    await page.goto('file://' + job.html);
    await page.evaluate(() => document.fonts.ready);
    const info = [];
    const secs = await page.$$('section');
    for (let i = 0; i < secs.length; i++) {
      await secs[i].screenshot({ path: `${job.out}-${String(i).padStart(3, '0')}.png` });
      info.push(await secs[i].evaluate(s => {
        // lines and how full they are, from the paragraphs only
        let lines = 0, chars = 0;
        for (const p of s.querySelectorAll('p:not(.verse)')) {
          const h = parseFloat(getComputedStyle(p).lineHeight), n = Math.round(p.getBoundingClientRect().height / h);
          if (n > 1) { lines += n - 0.5; chars += p.textContent.length; }
        }
        return { height: s.getBoundingClientRect().height, lines, chars,
                 lineHeight: parseFloat(getComputedStyle(s).lineHeight) };
      }));
    }
    fs.writeFileSync(job.out + '.json', JSON.stringify(info));
    await page.close();
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
