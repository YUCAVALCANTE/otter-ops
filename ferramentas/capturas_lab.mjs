// Capturas da página de prova do laboratório: cada aparelho no computador (1280×900) e no celular (390×844),
// antes e depois da solução do conteúdo de teste (ferramentas/exemplos_lab.py). Também confere rolagem lateral,
// alvos pequenos e erros no console.
// Uso: python3 ferramentas/exemplos_lab.py --servir 8765 &   e depois   node ferramentas/capturas_lab.mjs [pasta] [base]
import { createRequire } from 'module';
import { mkdirSync, readFileSync } from 'fs';
import { execFileSync } from 'child_process';
const { chromium } = createRequire(import.meta.url)('playwright');
const PASTA = (process.argv[2] || '/mnt/project-files/otter-ops/lab/').replace(/\/?$/, '/');
const BASE = (process.argv[3] || 'http://localhost:8765/').replace(/\/?$/, '/');
const SO = process.env.SO ? process.env.SO.split(',') : null; // SO=rede,fila: só esses aparelhos
mkdirSync(PASTA, { recursive: true });
execFileSync('python3', [new URL('./exemplos_lab.py', import.meta.url).pathname], { env: { ...process.env, OTR_SAIDA: '/tmp/otter-exemplos-lab.json' } });
const C = JSON.parse(readFileSync('/tmp/otter-exemplos-lab.json', 'utf8'));
const estado = { v: 1, ajustes: { textoMaior: false, contraste: false, animacoes: null, sons: false, metricas: false }, missoes: Object.fromEntries(C.ordem.map(id => [id, { pulada: true, etapas: {}, passo: 0 }])),
  licoes: {}, dias: [], meta: { porSemana: 0 }, revisao: {}, revisoes: [], antesVisto: true, diagnostico: true, xp: 0 };

const b = await chromium.launch();
const problemas = [];
const tiradas = [];
for (const [disp, vp] of [['pc', { width: 1280, height: 900 }], ['cel', { width: 390, height: 844 }], ['cel320', { width: 320, height: 640 }]]) {
  const ctx = await b.newContext({ viewport: vp, locale: 'pt-BR', reducedMotion: 'reduce', ...(disp !== 'pc' ? { hasTouch: true, isMobile: true, deviceScaleFactor: 2 } : {}) });
  await ctx.addInitScript(([k, v]) => { localStorage.setItem(k, v); }, ['otter-ops:v1', JSON.stringify(estado)]);
  const p = await ctx.newPage();
  p.on('pageerror', e => problemas.push(`${disp}: erro ${e.message}`));
  p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|ERR_|supabase|goatcounter/i.test(m.text())) problemas.push(`${disp}: console ${m.text()}`); });
  for (const id of C.ordem) {
    const mi = C.missoes[id];
    for (const [k, ex] of mi.etapas.entries()) {
      if (ex.tipo !== 'lab' || (SO && !SO.includes(ex.aparelho))) continue;
      const nome = `${ex.aparelho}${k ? `-${k + 1}` : ''}`;
      await p.goto(`${BASE}?t=${Date.now()}#/missao/${id}`);
      await p.locator('.piso-botoes .btn', { hasText: 'Começar a missão' }).click();
      for (let j = 0; j < k; j++) {
        await p.locator('.foco-corpo .lab').waitFor();
        await p.locator('.foco-corpo .lab').evaluate((el, sol) => { for (const a of sol) el.aplicarAcao(a); }, mi.etapas[j].solucao);
        await p.locator('.retorno.ok').waitFor({ timeout: 4000 });
        await p.locator('.piso-botoes .btn', { hasText: 'Seguir' }).click();
      }
      await p.locator('.foco-corpo .lab').waitFor();
      await p.waitForTimeout(250);
      // rolagem lateral e alvos de toque pequenos
      const med = await p.evaluate(() => {
        const larg = document.documentElement.scrollWidth - document.documentElement.clientWidth;
        const peq = [];
        document.querySelectorAll('.lab-aparelho button, .lab-aparelho select, .lab-aparelho input, .lab-aparelho summary').forEach(el => {
          const r = el.getBoundingClientRect(); if (r.width && (r.width < 44 || r.height < 44) && el.type !== 'checkbox') peq.push(`${(el.textContent || el.getAttribute('aria-label') || el.tagName).trim().slice(0, 30)} ${Math.round(r.width)}×${Math.round(r.height)}`);
        });
        const largos = [...document.querySelectorAll('.lab-aparelho *')].filter(el => el.getBoundingClientRect().right > document.documentElement.clientWidth + 1).slice(0, 3).map(el => el.className?.baseVal ?? el.className);
        return { larg, peq: [...new Set(peq)].slice(0, 6), largos };
      });
      if (med.larg > 0) problemas.push(`${disp} ${nome}: rolagem lateral de ${med.larg}px (${med.largos.join(', ')})`);
      if (disp !== 'pc' && med.peq.length) problemas.push(`${disp} ${nome}: alvos pequenos: ${med.peq.join('; ')}`);
      if (disp !== 'cel320') { await p.screenshot({ path: `${PASTA}${nome}-${disp}-antes.png`, fullPage: true }); tiradas.push(`${nome}-${disp}-antes.png`); }
      await p.locator('.foco-corpo .lab').evaluate((el, sol) => { for (const a of sol) el.aplicarAcao(a); }, ex.solucao);
      const certo = await p.locator('.retorno.ok').waitFor({ timeout: 4000 }).then(() => true).catch(() => false);
      if (!certo) problemas.push(`${disp} ${nome}: a solução não deu "Tudo feito"`);
      // a captura do "depois" mostra o aparelho com a solução (o retorno fica embaixo)
      await p.locator('.foco-corpo .lab').scrollIntoViewIfNeeded();
      if (disp !== 'cel320') { await p.screenshot({ path: `${PASTA}${nome}-${disp}-depois.png`, fullPage: true }); tiradas.push(`${nome}-${disp}-depois.png`); }
      else {
        const larg = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
        if (larg > 0) problemas.push(`${disp} ${nome}: rolagem lateral depois da solução (${larg}px)`);
      }
    }
  }
  await ctx.close();
}
await b.close();
console.log(`${tiradas.length} capturas em ${PASTA}`);
if (problemas.length) { console.log(problemas.map(x => `• ${x}`).join('\n')); process.exitCode = 1; }
