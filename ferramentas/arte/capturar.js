// Capturas das telas do jogo para a revisão de arte (computador 1280x900 e celular 390x844).
// Uso: node capturar.js roteiro.json pasta-saida [conteudo.json]
// roteiro: [{nome, hash, estado?: {missoes:{id:{concluida:true}}...}, passos?: [{clicar: seletor} | {esperar: ms} | {rolar: y}], pagina?: bool}]
// O conteúdo pode vir de um arquivo fora do repositório (o jogo.json provisório não fica commitado).
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const [roteiroArq, saida, conteudo] = process.argv.slice(2);
  const roteiro = JSON.parse(fs.readFileSync(roteiroArq, 'utf8'));
  const base = process.env.OTR_URL || 'http://127.0.0.1:8765/';
  fs.mkdirSync(saida, { recursive: true });
  const browser = await chromium.launch();
  for (const [disp, vp] of [['pc', { width: 1280, height: 900 }], ['cel', { width: 390, height: 844, isMobile: true, hasTouch: true, deviceScaleFactor: 2 }]]) {
    if (process.env.OTR_SO && process.env.OTR_SO !== disp) continue;
    for (const r of roteiro) {
      const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, isMobile: !!vp.isMobile, hasTouch: !!vp.hasTouch, deviceScaleFactor: vp.deviceScaleFactor || 1, reducedMotion: 'reduce' });
      if (conteudo) await ctx.route('**/conteudo/jogo.json*', rt => rt.fulfill({ path: conteudo, contentType: 'application/json' }));
      await ctx.route('**/code-fauna/**', rt => rt.fulfill({ body: '', contentType: 'text/javascript' }));
      const est = Object.assign({ v: 1, ajustes: { animacoes: false, sons: false, metricas: false }, missoes: {}, licoes: {}, dias: [], meta: { porSemana: 0 }, revisao: {}, revisoes: [], antesVisto: true, diagnostico: false, xp: 0 }, r.estado || {});
      await ctx.addInitScript(e => { try { if (!sessionStorage.getItem('otr-ini')) { localStorage.setItem('otter-ops:v1', e); sessionStorage.setItem('otr-ini', '1'); } } catch {} }, JSON.stringify(est));
      const pg = await ctx.newPage();
      pg.on('pageerror', e => console.error(r.nome, disp, 'ERRO', e.message));
      await pg.goto(base + (r.arquivo || '') + (r.hash || '#/'));
      await pg.waitForTimeout(700);
      for (const p of r.passos || []) {
        try {
          if (p.clicar) { await pg.locator(p.clicar).first().click({ timeout: 3000 }); await pg.waitForTimeout(p.depois || 350); }
          if (p.esperar) await pg.waitForTimeout(p.esperar);
          if (p.rolar != null) { await pg.evaluate(y => scrollTo(0, y), p.rolar); await pg.waitForTimeout(200); }
          if (p.ate) { await pg.locator(p.ate).first().scrollIntoViewIfNeeded(); await pg.waitForTimeout(200); }
          if (p.js) { await pg.evaluate(p.js); await pg.waitForTimeout(250); }
        } catch (e) { console.error(r.nome, disp, 'passo falhou', JSON.stringify(p), e.message.split('\n')[0]); }
      }
      await pg.evaluate(() => document.fonts.ready);
      await pg.waitForTimeout(300);
      await pg.screenshot({ path: path.join(saida, `${r.nome}-${disp}.png`), fullPage: !!r.pagina });
      await ctx.close();
      process.stdout.write('.');
    }
  }
  await browser.close();
  process.stdout.write('\n');
})();
