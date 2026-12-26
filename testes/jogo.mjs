// Joga o Otter.ops inteiro pela interface, no Chromium: as 36 missões em ordem (com cada tipo de exercício; os
// laboratórios de aparelhos simulados recebem a solução do conteúdo), erra de propósito para ver o retorno, usa as dicas,
// confere a carta do porto, o caderno, os selos, a revisão, o "Já sei um pouco", o projeto final e o certificado; também PT/EN e celular. Uso: node testes/jogo.mjs http://localhost:8765/
import { createRequire } from 'module';
import { C, CHAVE, jogarMissao, fazerProjeto, responder, botao } from './ajudante.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
let falhas = 0, oks = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };

const b = await chromium.launch();
const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'pt-BR' });
const p = await ctx.newPage();
const erros = [];
p.on('pageerror', e => erros.push(e.message));
p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|ERR_/.test(m.text())) erros.push(m.text()); });

// início
await p.goto(BASE);
await p.locator('.entrada h1').waitFor();
ok(await p.locator('.mapa-lugares .lugar[data-mundo]').count() === 12, 'mapa com 12 lugares');
ok(await p.locator('.mapa-lugares .lugar.fechado').count() === 11, 'só o primeiro lugar aberto no começo');
ok(await p.locator('.feira.travado').count() === 1, 'projeto final (a feira) no mapa, fechado');
await p.goto(`${BASE}#/projeto`);
await p.locator('.feira-grande h1').waitFor();
ok((await p.locator('.feira-falta').textContent()).includes('36'), 'a feira fechada diz quanto falta');
await p.goto(`${BASE}#/`);
await p.locator('.entrada h1').waitFor();
ok(await p.locator('.voltar-cf[href="/code-fauna/"]').count() === 1, 'botão de voltar à Code Fauna no topo');
ok(await p.locator('a[href="/code-fauna/privacidade/"]').count() === 1, 'link de privacidade no rodapé');

// primeira missão: errar, pedir dica, depois acertar
const m1 = C.missoes.m01a;
await p.goto(`${BASE}#/missao/m01a`);
await botao(p, 'Começar a missão').click();
await botao(p, 'Verificar').click();
ok(await p.locator('.retorno.aviso').count() === 1, 'verificar sem escolher avisa');
await responder(p, m1.etapas[0], false);
await botao(p, 'Verificar').click();
ok(await p.locator('.retorno.nao').count() === 1, 'resposta errada mostra o retorno de erro');
ok((await p.locator('.balao').textContent()).length > 10, 'a Otter dá a primeira dica sozinha depois do erro');
await p.locator('.piso-botoes .btn').first().click();
await p.locator('.piso-botoes .btn').first().click();
ok(await p.locator('.foco-corpo .raciocinio .rac-tit').count() === 1 && (await p.locator('.raciocinio').textContent()).length > 40, 'a última dica mostra o raciocínio inteiro na folha');
// sair no meio da missão pede confirmação; "continuar" fica na missão
await p.locator('.foco-fechar').click();
ok(await p.locator('dialog.sair-dialogo[open]').count() === 1, 'o ✕ no meio da missão pede confirmação');
await p.locator('dialog.sair-dialogo button', { hasText: 'Continuar na missão' }).click();
ok(await p.locator('dialog.sair-dialogo[open]').count() === 0 && /#\/missao\/m01a/.test(p.url()), 'continuar fecha o diálogo e fica na missão');

// todas as missões, em ordem
const tipos = new Set();
for (const id of C.ordem) {
  await jogarMissao(p, BASE, id, { aoExercicio: ex => tipos.add(ex.tipo) });
  // a última missão de um mundo abre a tela do lugar aceso; as outras, a de missão concluída
  { const t1 = await p.locator('.fim h1').textContent(); ok(id.endsWith('c') ? t1.endsWith('aceso no porto!') && await p.locator('.fim-mundo .fim-cena.acesa').count() === 1 : t1 === 'Missão concluída', `${id} concluída`); }
}
ok(['escolha', 'multipla', 'classificar', 'ordenar', 'lab', 'numero'].every(t => tipos.has(t)), `todos os tipos jogados (${[...tipos].join(', ')})`);
const st = await p.evaluate(k => JSON.parse(localStorage.getItem(k)), CHAVE);
ok(C.ordem.length === 36 && C.ordem.every(id => st.missoes[id]?.concluida), 'progresso salvo com as 36 missões');
ok(st.xp > 1000, `XP acumulado (${st.xp})`);

// mapa aceso, mundo, caderno
await p.goto(BASE);
await p.locator('.entrada h1').waitFor();
ok(await p.locator('.mapa-lugares .lugar.aceso').count() === 12, 'os 12 lugares acesos');
ok(await p.locator('.feira:not(.travado) a.btn.ouro[href="#/projeto"]').count() === 1, 'projeto final aberto');
await p.goto(`${BASE}#/mundo/5`);
await p.locator('.cap').first().waitFor();
ok(await p.locator('.cap.concluida').count() === 3, 'mundo 5 com as 3 missões concluídas');
await p.goto(`${BASE}#/diario`);
await p.locator('.caderno-dicas').waitFor();
ok(await p.locator('.caderno-dicas .cad-trecho').count() === 12 && await p.locator('.caderno-dicas .cad-dicas li').count() === 36, 'caderno com 12 trechos e 36 regras');

// projeto final e certificado
await fazerProjeto(p, BASE);
ok((await p.locator('.foco-corpo h1').textContent()).includes('aprovou'), 'projeto final aprovado com as melhores decisões');
await p.goto(`${BASE}#/conquistas`);
ok(await p.locator('.caderneta li.ganho').count() >= 6, 'selos ganhos');
await p.goto(`${BASE}#/certificado`);
await p.locator('.certificado').waitFor();
ok((await p.locator('.cert-texto').textContent()).includes('36 missões'), 'certificado com as 36 missões');

// revisão (fichas vencidas: volta a data de conclusão em 2 dias)
await p.evaluate(k => { const e = JSON.parse(localStorage.getItem(k)); for (const m of Object.values(e.missoes)) if (m.concluidaEm) m.concluidaEm -= 2 * 86400000; localStorage.setItem(k, JSON.stringify(e)); }, CHAVE);
await p.goto(`${BASE}#/revisao`); await p.reload();
await p.locator('.foco-corpo h1').waitFor();
ok(await p.locator('.foco-corpo .fichas label').count() >= 3, 'revisão mostra uma ficha');

// "Já sei um pouco" num navegador limpo libera o ato 2
const ctx2 = await b.newContext({ viewport: { width: 390, height: 844 }, locale: 'pt-BR', isMobile: true, hasTouch: true });
const q = await ctx2.newPage();
q.on('pageerror', e => erros.push(e.message));
await q.goto(`${BASE}#/diagnostico/2`);
const ato2 = C.mundos.filter(m => m.ato === 2);
for (const id of [0, 1, 2, 3].map(k => ato2[k % ato2.length].missoes[(k + Math.floor(k / ato2.length)) % 2])) {
  const ex = C.missoes[id].revisao[0];
  await q.locator('.foco-corpo .fichas label').nth(ex.opcoes.findIndex(o => o.certa)).click();
  await q.locator('.piso-botoes .btn').click();
}
await q.goto(BASE);
await q.locator('.entrada h1').waitFor();
ok(await q.locator('.lugar[data-mundo="4"] a[href="#/mundo/4"]').count() === 1, 'diagnóstico liberou o ato 2');
ok(await q.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'celular sem rolagem lateral');

// inglês
await q.goto(`${BASE}?lang=en`);
await q.locator('.entrada h1').waitFor();
ok(/Start|Continue/.test(await q.locator('.entrada .btn').textContent()), 'inglês pelo ?lang=en');
ok(await q.evaluate(() => document.documentElement.lang) === 'en', 'lang="en" no html');

ok(!erros.length, 'sem erros de JavaScript: ' + erros.join(' | '));
await b.close();
console.log(`jogo: ${oks} verificações certas, ${falhas} falhas`);
process.exit(falhas ? 1 : 0);
