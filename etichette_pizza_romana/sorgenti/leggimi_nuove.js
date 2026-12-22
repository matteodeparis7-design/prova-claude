// LEGGIMI per lo zip delle pizze nuove (Boscaiola, Napoli), stesso testo del LEGGIMI principale.
const path = require('path');
const { chromium } = require(process.env.PW || 'playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(__dirname, 'istruzioni_nuove.html')); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: process.argv[2], format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
