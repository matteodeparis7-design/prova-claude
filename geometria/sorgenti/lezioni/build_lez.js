// Assembla i capitoli (src/*.html), rende le formule con KaTeX e stampa il PDF A4.
const fs = require("fs");
const path = require("path");
const katex = require("katex");
const { chromium } = require("playwright");

const ROOT = __dirname;
const files = process.argv.slice(3);
const outPdf = process.argv[2];

function renderMath(src) {
  // un solo passaggio: \[...\] (display) oppure \(...\) (inline); l'output non viene riletto
  return src.replace(/\\\[([\s\S]+?)\\\]|\\\(([\s\S]+?)\\\)/g, (_, d, i) =>
    katex.renderToString(d !== undefined ? d : i,
      { displayMode: d !== undefined, throwOnError: true, strict: false, trust: true }));
}

const fontDir = path.join(ROOT, "node_modules/@fontsource");
const css = fs.readFileSync(path.join(ROOT, process.env.CSS || "style.css"), "utf8")
  .replaceAll("FONTDIR", "file://" + fontDir);
const katexCss = fs.readFileSync(path.join(ROOT, "node_modules/katex/dist/katex.min.css"), "utf8")
  .replaceAll("url(fonts/", "url(file://" + path.join(ROOT, "node_modules/katex/dist/fonts") + "/");

let body = files.map(f => renderMath(fs.readFileSync(path.join(ROOT, f), "utf8"))).join("\n");
body = body.replaceAll('src="fig/', 'src="file://' + (process.env.FIGDIR || path.join(ROOT, "fig")) + "/");

const html = `<!doctype html><html lang="it"><head><meta charset="utf-8">
<style>${katexCss}</style><style>${css}</style></head><body>${body}</body></html>`;
fs.writeFileSync(path.join(ROOT, process.env.OUTHTML || "out.html"), html);

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto("file://" + path.join(ROOT, process.env.OUTHTML || "out.html"));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: outPdf, format: "A4", printBackground: true,
    margin: { top: process.env.MT || "14mm", bottom: process.env.MB || "15mm", left: process.env.ML || "16mm", right: process.env.ML || "16mm" },
    displayHeaderFooter: true, headerTemplate: "<span></span>",
    footerTemplate: process.env.FOOTER ? '<div style="width:100%;padding:0 14mm;display:flex;justify-content:space-between;font-size:6.5pt;color:#888;font-family:sans-serif"><span>'+process.env.FOOTER+'</span><span><span class="pageNumber"></span>/<span class="totalPages"></span></span></div>' : '<div style="width:100%;text-align:center;font-size:8pt;color:#777;font-family:serif"><span class="pageNumber"></span></div>',
  });
  await browser.close();
  console.log("PDF scritto:", outPdf);
})();
