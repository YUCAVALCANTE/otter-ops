// Auditoria de acessibilidade do Otter.ops: axe-core (WCAG 2.0, 2.1 e 2.2, A e AA, mais boas práticas) em todas
// as telas (início, mundo, caderno, selos, certificado, revisão, diagnóstico, projeto final, cada tipo de pergunta e os
// dez aparelhos de gestão simulados), no computador (1280 × 900), no iPhone 13 e em 320 px, em português e inglês; também confere
// rolagem lateral, alvos de toque de pelo menos 24 px e o modo sem movimento. O jogo só entra com zero problemas.
// Uso: node testes/acessibilidade.mjs http://localhost:8765/
import fs from 'fs';
import { createRequire } from 'module';
import { C, CHAVE, responder, botao } from './ajudante.mjs';
const require = createRequire(import.meta.url);
const { chromium, devices } = require('playwright');
const AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');

// progresso semeado: tudo concluído há dois dias (a revisão tem fichas e todas as telas abrem)
const dia = 86400000;
const SEMENTE = { v: 1, ajustes: { textoMaior: false, contraste: false, animacoes: null, sons: false, metricas: true }, licoes: {}, dias: [], meta: { porSemana: 3 },
  revisao: {}, revisoes: [], antesVisto: true, diagnostico: false, xp: 400,
  missoes: Object.fromEntries(C.ordem.map(id => [id, { etapas: { 0: { pista: 0, demo: false } }, transf: null, concluida: true, concluidaEm: Date.now() - 2 * dia, passo: 0, previsoes: {}, erros: [] }])) };

// uma missão por tipo de exercício e um laboratório por aparelho simulado, para auditar cada tela de pergunta
const alvos = [];
for (const tipo of ['escolha', 'multipla', 'classificar', 'ordenar', 'numero']) {
  for (const id of C.ordem) {
    const k = C.missoes[id].etapas.findIndex(e => e.tipo === tipo);
    if (k >= 0) { alvos.push({ tipo, id, k }); break; }
  }
}
const aparelhos = new Set();
for (const id of C.ordem) C.missoes[id].etapas.forEach((e, k) => {
  if (e.tipo === 'lab' && !aparelhos.has(e.aparelho)) { aparelhos.add(e.aparelho); alvos.push({ tipo: 'lab', nome: `aparelho ${e.aparelho}`, id, k }); }
});
if (aparelhos.size !== 10) { console.log(`✗ esperava 10 aparelhos simulados, achei ${aparelhos.size}`); process.exitCode = 1; }
const ULTIMA = C.ordem[C.ordem.length - 1];

let problemas = 0;
async function auditar(p, nome) {
  await p.waitForTimeout(250);
  await p.addScriptTag({ content: AXE });
  const r = await p.evaluate(() => axe.run({ runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] }));
  const extra = await p.evaluate(() => {
    const out = [];
    if (document.documentElement.scrollWidth > innerWidth + 1) out.push(`rolagem lateral (${document.documentElement.scrollWidth}px)`);
    document.querySelectorAll('a, button, select, input:not(.visualmente-oculto), label.ficha, label.gaveta-op, label.regra, label.cz').forEach(el => {
      const q = el.getBoundingClientRect(), cs = getComputedStyle(el);
      if (!q.width || !q.height || cs.visibility === 'hidden' || el.closest('p, li.cap-tit, dd, .cert-verifique')) return;
      if (q.width < 24 || q.height < 24) out.push(`alvo pequeno (${Math.round(q.width)}×${Math.round(q.height)}): ${(el.textContent || el.getAttribute('aria-label') || el.className).trim().slice(0, 40)}`);
    });
    return out;
  });
  for (const v of r.violations) { problemas++; console.log(`✗ ${nome}: ${v.id} (${v.impact}) → ${v.nodes.slice(0, 3).map(n => n.target.join(' ')).join(' | ')}`); }
  for (const x of extra) { problemas++; console.log(`✗ ${nome}: ${x}`); }
  if (!r.violations.length && !extra.length) console.log(`✓ ${nome}`);
}

const b = await chromium.launch();
const telas = [['computador', { viewport: { width: 1280, height: 900 } }], ['iPhone 13', devices['iPhone 13']], ['320 px', { viewport: { width: 320, height: 640 } }]];
for (const [rot, disp] of telas) {
  for (const lang of ['pt', 'en']) {
    const ctx = await b.newContext({ ...disp, bypassCSP: true, locale: lang === 'pt' ? 'pt-BR' : 'en-GB', reducedMotion: lang === 'pt' ? 'reduce' : 'no-preference' });
    // a 404 usa caminhos absolutos (/otter-ops/...), como no GitHub Pages; aqui o servidor serve o repositório na raiz
    await ctx.route(/\/otter-ops\//, r => r.continue({ url: r.request().url().replace('/otter-ops/', '/') }));
    const p = await ctx.newPage();
    await p.addInitScript(([s, l, k]) => { if (!localStorage.getItem(k)) { localStorage.setItem(k, s); localStorage.setItem('code-fauna-idioma', l); } }, [JSON.stringify(SEMENTE), lang, CHAVE]);
    const n = t => `${rot} ${lang} · ${t}`;
    let vez = 0;
    const ir = async hash => { const m = hash.match(/missao\/(\w+)/); if (m) await p.evaluate(([id, k]) => { const e = JSON.parse(localStorage.getItem(k)); if (e?.missoes?.[id]) { e.missoes[id].passo = 0; localStorage.setItem(k, JSON.stringify(e)); } }, [m[1], CHAVE]).catch(() => {}); await p.goto(`${BASE}?a=${++vez}${hash}`); await p.locator('main h1, .foco-corpo h1').first().waitFor(); };
    await ir('#/'); await auditar(p, n('início'));
    await p.locator('.topo-acoes .botao-icone:not(.conta-btn)').first().click(); await p.locator('dialog.ajustes').waitFor(); await auditar(p, n('ajustes')); await p.keyboard.press('Escape');
    await ir('#/mundo/7'); await auditar(p, n('mundo aberto'));
    await ir('#/diario'); await auditar(p, n('caderno'));
    await ir('#/conquistas'); await auditar(p, n('selos'));
    await ir('#/certificado'); await auditar(p, n('certificado'));
    await ir('#/revisao'); await auditar(p, n('revisão'));
    await ir('#/diagnostico'); await auditar(p, n('já sei um pouco'));
    await ir('#/projeto'); await auditar(p, n('projeto final'));
    // o projeto passo a passo: o primeiro passo é um laboratório
    await p.locator('.piso-botoes .btn').last().click(); await p.locator('.foco-corpo .lab').waitFor(); await auditar(p, n('projeto final, passo 1'));
    // a feira fechada (projeto ainda travado): tira uma missão do estado e volta com ela depois
    const marcar = v => p.evaluate(([k, id, v]) => { const e = JSON.parse(localStorage.getItem(k)); e.missoes[id].concluida = v; localStorage.setItem(k, JSON.stringify(e)); }, [CHAVE, ULTIMA, v]);
    await marcar(false); await ir('#/projeto'); await auditar(p, n('feira fechada'));
    await marcar(true);
    if (lang === 'pt') {
      // páginas estáticas: ementa, aulas e 404 (leitura sem JavaScript, SEO)
      for (const [cam, nome] of [['ementa/', 'ementa'], ['aulas/', 'índice das aulas'], ['aulas/01/', 'aula do mundo 1'], ['aulas/10/', 'aula do mundo 10'], ['404.html', 'página 404']]) {
        await p.goto(BASE + cam); await p.locator('h1').first().waitFor(); await auditar(p, n(nome));
      }
      await ir('#/missao/m01a'); await auditar(p, n('abertura da missão'));
      for (const a of alvos) {
        const mi = C.missoes[a.id], nome = a.nome || a.tipo;
        await ir(`#/missao/${a.id}`);
        await p.locator('.piso-botoes .btn').last().click();
        for (let k = 0; k < a.k; k++) { await responder(p, mi.etapas[k]); if (mi.etapas[k].tipo !== 'lab') await botao(p, 'Verificar').click(); await p.locator('.retorno.ok').waitFor({ timeout: 4000 }).catch(() => { throw new Error(`${a.id} etapa ${k + 1}`); }); await botao(p, 'Seguir').click(); }
        await auditar(p, n(`pergunta (${nome})`));
        // "Verificar" antes de responder: no laboratório diz o que ainda falta, nas outras pede uma resposta
        await botao(p, 'Verificar').click(); await auditar(p, n(`aviso (${nome})`));
        await botao(p, 'Dica').click();
        await responder(p, mi.etapas[a.k]);
        if (a.tipo !== 'lab') await botao(p, 'Verificar').click();
        await p.locator('.retorno.ok').waitFor();
        await auditar(p, n(`acerto (${nome})`));
      }
      // erro, regra para o diário e fim
      await ir('#/missao/m01a'); await p.locator('.piso-botoes .btn').last().click();
      await responder(p, C.missoes.m01a.etapas[0], false); await botao(p, 'Verificar').click(); await auditar(p, n('erro'));
    }
    await ctx.close();
  }
}
await b.close();
console.log(problemas ? `\n${problemas} problema(s).` : '\nNenhum problema encontrado.');
process.exit(problemas ? 1 : 0);
