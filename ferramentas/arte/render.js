// Renderiza SVGs (gerados pelos módulos Python desta pasta) em PNG com o Chromium do Playwright.
// Uso: node render.js tarefas.json   (lista de {html, png, w, h, transparente})
// Os filtros SVG (feTurbulence, feDisplacementMap, feDiffuseLighting) fazem o material: papel, papelão e guache.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const tarefas = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const t of tarefas) {
    await page.setViewportSize({ width: t.w, height: t.h });
    await page.goto('file://' + path.resolve(t.html));
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: t.png, omitBackground: !!t.transparente, type: 'png', clip: { x: 0, y: 0, width: t.w, height: t.h } });
    process.stdout.write('.');
  }
  await browser.close();
  process.stdout.write('\n');
})();
