const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
 await p.goto('file://'+path.join(__dirname,'entwuerfe.html'),{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
 const s = await p.$$('.page'); const n=['A','B','C'];
 for (let i=0;i<s.length;i++) await s[i].screenshot({path:path.join(__dirname,`richtung-${n[i]}.png`)});
 await b.close(); })();
