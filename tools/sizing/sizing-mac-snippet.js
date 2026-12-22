// Measures the real Mac system font and Helvetica. Paste into the console of a Chromium browser on a Mac,
// with TEXTS set to the contents of sizing-texts.json. Save the printed JSON as sizing-mac-widths.json.
// Widths are in em (pixels divided by font size).
const TEXTS = { /* contents of sizing-texts.json */ };
const out = {};
for (const family of ['system-ui', 'Helvetica']) {
  out[family] = {};
  for (const key in TEXTS) {
    out[family][key] = {};
    for (const size of [8, 10, 12, 13, 14, 15, 16, 17, 18, 20, 24, 32]) {
      const e = document.createElement('span');
      e.style.cssText = 'all:initial;position:absolute;white-space:nowrap;text-rendering:geometricPrecision';
      e.style.fontFamily = family;
      e.style.fontSize = size + 'px';
      e.textContent = TEXTS[key];
      document.body.append(e);
      out[family][key][size] = +(e.getBoundingClientRect().width / size).toFixed(4);
      e.remove();
    }
  }
}
console.log(JSON.stringify(out));
