// Erzeugt druckfertige PDFs (105 x 216 mm inkl. 3 mm Beschnitt) und Vorschaubilder.
// Aufruf: node flyer/build.js
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 2 });
  for (const name of ['privat', 'gewerbe']) {
    const file = 'file://' + path.join(__dirname, name + '.html');
    await page.goto(file, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: path.join(__dirname, `flyer-${name}.pdf`), width: '105mm', height: '216mm', printBackground: true, preferCSSPageSize: true });
    await page.emulateMedia({ media: 'print' });
    const pages = await page.$$('.page');
    for (let i = 0; i < pages.length; i++) {
      await pages[i].screenshot({ path: path.join(__dirname, `vorschau-${name}-${i === 0 ? 'vorne' : 'hinten'}.png`) });
    }
    await page.emulateMedia({ media: 'screen' });
  }
  await browser.close();
})();
