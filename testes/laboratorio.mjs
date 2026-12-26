// Confere cada laboratório do conteúdo sem navegador: o cenário inicial não cumpre as metas, as metas "não deixar
// acontecer" começam cumpridas, e a solução escrita no conteúdo cumpre todas. Também testa os dez modelos com os
// números conferidos pelo especialista (rede do guindaste, fila M/M/c, XmR, gargalo, valor agregado, Little, PERT...).
// Uso: node testes/laboratorio.mjs [conteudo.json]   (sem argumento, usa conteudo/jogo.json; se não existir, só o motor)
import { readFileSync } from 'node:fs';
import * as M from '../js/jogo/lab-modelos.js';

import { existsSync } from 'node:fs';
const arq = process.argv[2] || new URL('../conteudo/jogo.json', import.meta.url);
const C = existsSync(arq) ? JSON.parse(readFileSync(arq, 'utf8')) : { missoes: {} };
let falhas = 0, labs = 0;
const erro = (onde, msg) => { falhas++; console.error(`✗ ${onde}: ${msg}`); };

function conferir(ex, onde) {
  labs++;
  let e;
  try { e = M.criar(ex.aparelho, ex.cenario); } catch (x) { return erro(onde, `cenário quebrado: ${x.message}`); }
  let inicio;
  try { inicio = M.situacao(ex.aparelho, e, ex.metas); } catch (x) { return erro(onde, x.message); }
  if (inicio.every(Boolean)) erro(onde, 'o cenário inicial já cumpre todas as metas');
  ex.metas.forEach((m, i) => { if (m.nao && !inicio[i]) erro(onde, `a meta "não deixar acontecer" ${i + 1} já começa quebrada`); });
  for (const [k, a] of ex.solucao.entries()) {
    try { M.aplicar(ex.aparelho, e, a); } catch (x) { return erro(onde, `ação ${k + 1} (${a.a}): ${x.message}`); }
  }
  const fim = M.situacao(ex.aparelho, e, ex.metas);
  fim.forEach((ok, i) => { if (!ok) erro(onde, `a solução não cumpre a meta ${i + 1}: ${ex.metas[i].t.pt}`); });
  for (const lado of ['pt', 'en']) if (!ex.metas.every(m => m.t && m.t[lado])) erro(onde, `meta sem texto em ${lado}`);
}

for (const [id, mi] of Object.entries(C.missoes)) {
  [...mi.etapas, mi.transf].forEach((ex, i) => { if (ex.tipo === 'lab') conferir(ex, `${id}.${ex === mi.transf ? 'T' : i + 1}`); });
}
for (const [i, d] of (C.projeto?.decisoes || []).entries()) if (d.lab) conferir(d.lab, `projeto.${i + 1}`);

// ---------- os dez modelos, com os números conferidos na revisão do especialista ----------
const ok = (cond, msg) => { if (!cond) erro('motor', msg); };
const perto = (a, b, tol = 0.05) => Math.abs(a - b) <= tol;
const cumpre = (ap, e, ...c) => M.cumpre(ap, e, { c });

// rede: o guindaste (mundo 3)
{
  const T = [['A', 5], ['B', 10], ['C', 15, { min: 12, custoDia: 3000 }], ['D', 20], ['E', 10, { min: 7, custoDia: 8000 }], ['F', 8], ['G', 6, { min: 4, custoDia: 4000 }], ['H', 4]]
    .map(([id, dur, comprimir]) => ({ id, nome: id, dur, comprimir }));
  const D = [['A', 'B'], ['B', 'C'], ['A', 'D'], ['C', 'E'], ['D', 'E'], ['B', 'F'], ['E', 'G'], ['G', 'H'], ['F', 'H']].map(([de, para]) => ({ de, para, tipo: 'TI', def: 0 }));
  const cen = { tarefas: T, deps: D, prazo: 50, multa_dia: 5000, indireto_dia: 2000, eventos: [{ id: 'guindaste', dur: { C: 21 } }],
    opcoes: [{ id: 'par', efeito: { deps: [{ de: 'E', para: 'G', tipo: 'II', def: 5 }] }, custo: 12000 }] };
  const e = M.criar('rede', cen);
  let r = M.calcular.rede(e);
  ok(r.fim === 50 && r.custo === 0, `rede: fim 50 sem custo (veio ${r.fim}, ${r.custo})`);
  ok(['A', 'B', 'C', 'E', 'G', 'H'].every(x => r.criticas.includes(x)) && r.criticas.length === 6, 'rede: caminho crítico A-B-C-E-G-H');
  ok(r.TF.D === 5 && r.TF.F === 23 && r.FF.D === 5, 'rede: folgas de D (5) e F (23)');
  M.aplicar('rede', e, { a: 'evento', id: 'guindaste' });
  r = M.calcular.rede(e);
  ok(r.fim === 56 && r.custo === 42000, `rede: guindaste atrasa → fim 56 e R$ 42.000 de multa e indireto (veio ${r.fim}, ${r.custo})`);
  M.aplicar('rede', e, { a: 'comprimir', id: 'C', dias: 3 });
  M.aplicar('rede', e, { a: 'comprimir', id: 'C', dias: 1 });
  ok(e.compressao.C === 3 && e.msg === 'noMinimo', 'rede: C só comprime 3 dias');
  M.aplicar('rede', e, { a: 'comprimir', id: 'G', dias: 2 });
  r = M.calcular.rede(e);
  ok(r.fim === 51 && r.custoComp === 17000 && r.custo === 24000, `rede: C−3 e G−2 → fim 51, compressão R$ 17.000 (veio ${r.fim}, ${r.custoComp}, ${r.custo})`);
  ok(cumpre('rede', e, 'comprimiuSoCriticas') && cumpre('rede', e, 'fimAte', 51) && !cumpre('rede', e, 'fimAte', 50), 'rede: verificações de fim e compressão');
  M.aplicar('rede', e, { a: 'comprimir', id: 'E', dias: 1 });
  r = M.calcular.rede(e);
  ok(r.fim === 50 && r.custo === 25000, 'rede: o último dia (E a R$ 8.000) custa mais do que os R$ 7.000 que evita');
  M.aplicar('rede', e, { a: 'descomprimir', id: 'E' }); M.aplicar('rede', e, { a: 'descomprimir', id: 'C' }); M.aplicar('rede', e, { a: 'descomprimir', id: 'G' });
  M.aplicar('rede', e, { a: 'aplicarOpcao', id: 'par' });
  ok(M.calcular.rede(e).fim === 51, 'rede: paralelizar G com E (II +5) tira 5 dias');
  M.aplicar('rede', e, { a: 'ligar', de: 'H', para: 'A' });
  ok(e.msg === 'ciclo' && !cumpre('rede', e, 'ligado', 'H', 'A'), 'rede: ligação em círculo é recusada');
  // tipos de dependência e antecipação
  const tt = M.cpm([{ id: 'x', dur: 10 }, { id: 'y', dur: 4 }], [{ de: 'x', para: 'y', tipo: 'TT', def: 0 }]);
  ok(tt.ES.y === 6 && tt.fim === 10, 'rede: término-término');
  const it = M.cpm([{ id: 'x', dur: 10 }, { id: 'y', dur: 4 }], [{ de: 'x', para: 'y', tipo: 'IT', def: 2 }]);
  ok(it.EF.y === 4 && it.ES.y === 0, 'rede: início-término com defasagem');
  const ant = M.cpm([{ id: 'x', dur: 10 }, { id: 'y', dur: 4 }], [{ de: 'x', para: 'y', tipo: 'TI', def: -3 }]);
  ok(ant.ES.y === 7 && ant.fim === 11, 'rede: antecipação (defasagem negativa)');
}
// fila: o balcão M/M/c (mundo 10)
{
  const q = c => M.filaMMc({ lambda: 50, atendimentoMin: 4, c, alvoMin: 5 });
  ok(!q(3).estavel && perto(q(3).rho, 1.111, 0.001) && q(3).wqMin === undefined, 'fila: 3 atendentes = instável, sem número de espera');
  ok(perto(q(4).rho, 0.833, 0.001) && perto(q(4).wqMin, 3.9, 0.06), `fila: 4 atendentes ρ 0,83 e Wq ≈ 3,9 (veio ${q(4).wqMin})`);
  ok(perto(q(5).rho, 0.667, 0.001) && perto(q(5).wqMin, 0.8, 0.02), `fila: 5 atendentes ρ 0,67 e Wq ≈ 0,8 (veio ${q(5).wqMin})`);
  ok(perto(M.filaMMc({ lambda: 56, atendimentoMin: 4, c: 4 }).wqMin, 12.8, 0.06), 'fila: pico de 56/h com 4 → Wq ≈ 12,8');
  const doc = M.filaMMc({ lambda: 36, atendimentoMin: 2, c: 2 });
  ok(perto(doc.rho, 0.6, 1e-9) && perto(doc.wqMin, 1.1, 0.03), 'fila: 2 atendentes de 2 min com 36/h → ρ 0,6 e Wq ≈ 1,1');
  ok(perto(q(4).lq, 50 * q(4).wqMin / 60, 1e-9) && perto(q(4).l, 50 * q(4).wMin / 60, 1e-9), 'fila: Little (Lq = λ·Wq, L = λ·W)');
  const e = M.criar('fila', { chegadas_h: 50, atendimento_min: 4, atendentes: 3, custo_atendente_h: 40, alvo_min: 5 });
  ok(!cumpre('fila', e, 'estavel') && !cumpre('fila', e, 'esperaAte', 60), 'fila: instável não cumpre espera nenhuma');
  M.aplicar('fila', e, { a: 'atendentes', n: 4 });
  ok(cumpre('fila', e, 'esperaAte', 4) && cumpre('fila', e, 'custoAte', 160) && !cumpre('fila', e, 'esperaAte', 3.5), 'fila: verificações com 4 atendentes');
  M.aplicar('fila', e, { a: 'simular' }); const s1 = JSON.stringify(e.sim); M.aplicar('fila', e, { a: 'simular' });
  ok(JSON.stringify(e.sim) === s1 && e.sim.atendidos > 300, 'fila: simulação determinística (mesma semente, mesmo dia)');
  const sep = M.calcular.fila(e).separadas;
  ok(sep.estavel && sep.wqMin > q(4).wqMin, 'fila: filas separadas esperam mais que a fila única');
}
// controle: XmR das reclamações (mundo 9)
{
  const p = [32, 31, 36, 24, 32, 27, 36, 35, 26, 33, 24, 24, 38, 41, 39, 43, 40, 42, 38, 41];
  const r = M.xmr(p, { base: [1, 12] });
  ok(r.centro === 30 && r.amMedia === 6 && perto(r.lsc, 45.96, 0.001) && perto(r.lic, 14.04, 0.001), `controle: média 30, AM 6 → limites 14 e 46 (veio ${r.lic}, ${r.lsc})`);
  ok(perto(r.lscAm, 19.6, 0.01), 'controle: LSC das amplitudes = 3,267 × AM');
  const sinais = M.regras(p, r.centro, r.lsc, r.lic);
  ok(!sinais.some(s => s.regra === 'fora') && sinais.some(s => s.regra === 'lado' && s.pontos[0] === 13 && s.pontos.at(-1) === 20), 'controle: nenhum fora, 8 seguidos acima da média (13 a 20)');
  ok(M.regras([1, 2, 3, 4, 5, 6, 5], 3, 10, 0).some(s => s.regra === 'sobe'), 'controle: 6 seguidos subindo');
  ok(M.xmr([1, 9, 1, 9], { naoNegativo: true }).lic === 0, 'controle: LIC truncado em zero');
  // gráfico u: o volume subiu de 3.000 para 4.000 e a taxa ficou em 10 por 1.000
  const u = M.atributo('u', [30, 30, 30, 40, 40, 40], [3000, 3000, 3000, 4000, 4000, 4000]);
  ok(perto(u.centro, 0.01, 1e-12) && u.taxas.every(t => perto(t, 0.01, 1e-12)) && M.regras(u.taxas, u.centro, u.lsc, u.lic).length === 0, 'controle: gráfico u normaliza pelo volume (processo não piorou)');
  const e = M.criar('controle', { pontos: p, especiais: [13, 14, 15, 16, 17, 18, 19, 20], pareto: [{ id: 'b', n: 60 }, { id: 'e', n: 150 }, { id: 'i', n: 45 }], vitais: ['e'] });
  M.aplicar('controle', e, { a: 'ordenarPareto', ordem: ['e', 'b', 'i'] });
  ok(cumpre('controle', e, 'paretoOrdenado'), 'controle: Pareto em ordem');
  M.aplicar('controle', e, { a: 'decidir', v: 'ajustar' }); M.aplicar('controle', e, { a: 'decidir', v: 'investigar' });
  ok(!cumpre('controle', e, 'naoAjustou') && cumpre('controle', e, 'decidiu', 'investigar'), 'controle: quem já ajustou não volta a "não ajustou"');
}
// linha: gargalo (mundo 10)
{
  const cen = { demanda: 36, horas: 8, estacoes: [{ id: 'tri', cap: 60 }, { id: 'pes', cap: 40, melhorias: [{ id: 'bal', ganho: 20, custo: 20000 }] },
    { id: 'doc', cap: 30, melhorias: [{ id: 'pausas', ganho: 6, custo: 0 }] }, { id: 'ins', cap: 45 }, { id: 'emb', cap: 50 }] };
  const e = M.criar('linha', cen);
  let c = M.linhaCalc(e);
  ok(c.gargalo === 'doc' && c.vazao === 30 && c.crescimento === 6 && c.estoque === 48 && c.foraDeRegime, 'linha: documentação é o gargalo, vazão 30, fila +6/h (48 em 8 h)');
  M.aplicar('linha', e, { a: 'melhorar', id: 'pes', m: 'bal' });
  ok(M.linhaCalc(e).vazao === 30 && M.linhaCalc(e).custo === 20000, 'linha: balança nova na pesagem não aumenta a vazão');
  M.aplicar('linha', e, { a: 'desfazer', id: 'pes', m: 'bal' }); M.aplicar('linha', e, { a: 'melhorar', id: 'doc', m: 'pausas' });
  c = M.linhaCalc(e);
  ok(c.vazao === 36 && c.estoque === 0 && c.custo === 0, 'linha: cobrir as pausas → 36/h sem custo');
  const m = M.criar('linha', { demanda: 20, estacoes: [{ id: 'a', cap: 30 }, { id: 'b', cap: 25 }] });
  M.aplicar('linha', m, { a: 'marcarGargalo', id: 'mercado' });
  ok(cumpre('linha', m, 'marcouGargalo'), 'linha: com demanda abaixo de tudo, a restrição é o mercado');
  const p = M.criar('linha', { demanda: 36, horas: 8, semente: 3, estacoes: [{ id: 'a', cap: 60, paradas: 0.3 }, { id: 'b', cap: 30 }] });
  M.aplicar('linha', p, { a: 'ritmo', v: 30 });
  ok(cumpre('linha', p, 'ritmoNoGargalo'), 'linha: ritmo no gargalo');
  M.aplicar('linha', p, { a: 'simular' }); const sem = p.sim.produzido;
  M.aplicar('linha', p, { a: 'pulmao', n: 2 }); M.aplicar('linha', p, { a: 'simular' });
  ok(p.sim.produzido > sem, `linha: o pulmão protege o gargalo das paradas de quem vem antes (${sem} → ${p.sim.produzido})`);
}
// painel: valor agregado
{
  const v = M.evm({ vp: 120000, va: 100000, cr: 125000, ont: 300000 });
  ok(v.vc === -25000 && v.vpr === -20000 && perto(v.idc, 0.8, 1e-9) && perto(v.idp, 0.8333, 1e-4) && v.ent === 375000 && v.ept === 250000 && v.vnt === -75000 && perto(v.idpt, 1.142857, 1e-5), 'painel: EVM (VC, VPR, IDC, IDP, ENT, EPT, VNT, IDPT)');
  ok(M.evm({ vp: 120000, va: 100000, cr: 125000, ont: 300000, formula: 'atipico' }).ent === 325000, 'painel: ENT atípico = CR + (ONT − VA)');
  ok(perto(M.evm({ vp: 120000, va: 100000, cr: 125000, ont: 300000, formula: 'idc_idp' }).ent, 125000 + 200000 / (0.8 * 100000 / 120000), 1e-6), 'painel: ENT com IDC × IDP');
  const e = M.criar('painel', { modo: 'evm', vp: 120000, va: 100000, cr: 125000, ont: 300000 });
  M.aplicar('painel', e, { a: 'preencher', campo: 'idp', v: '0,83' });
  M.aplicar('painel', e, { a: 'preencher', campo: 'ent', v: '375.000' });
  ok(cumpre('painel', e, 'campoCerto', 'idp') && cumpre('painel', e, 'campoCerto', 'ent'), 'painel: campo com vírgula e ponto de milhar, tolerância de 2%');
  M.aplicar('painel', e, { a: 'preencher', campo: 'idc', v: 0.7 });
  ok(!cumpre('painel', e, 'campoCerto', 'idc'), 'painel: IDC errado não passa');
}
// quadro: Kanban e Lei de Little
{
  const cen = l => ({ modo: 'kanban', colunas: [{ id: 'fila' }, { id: 'conf', capacidade: 2, limite: l }, { id: 'lib', capacidade: 1 }, { id: 'ok' }],
    cartoes: Array.from({ length: 8 }, (_, i) => ({ id: `c${i}`, col: 'fila', dias: { conf: 1, lib: 1 } })) });
  const sem = M.criar('quadro', cen()), com = M.criar('quadro', cen(2));
  M.aplicar('quadro', sem, { a: 'passarDias', n: 10 }); M.aplicar('quadro', com, { a: 'passarDias', n: 10 });
  const a = M.kanbanMetricas(sem), b = M.kanbanMetricas(com);
  ok(a.entregues === 8 && b.entregues === 8 && a.vazao === b.vazao, 'quadro: o limite de WIP não muda a vazão do gargalo');
  ok(a.ciclo === 5.5 && b.ciclo === 4 && b.wipMax < a.wipMax, `quadro: com limite o tempo de ciclo cai (5,5 → 4) e o WIP também (veio ${a.ciclo} → ${b.ciclo})`);
  // Little em regime: chegando 1 por dia num fluxo de 3 dias, WIP médio ≈ vazão × tempo de ciclo
  const reg = M.criar('quadro', { modo: 'kanban', colunas: [{ id: 'fila' }, { id: 't', capacidade: 3 }, { id: 'ok' }],
    cartoes: Array.from({ length: 40 }, (_, i) => ({ id: `r${i}`, col: 'fila', dias: 3 })) });
  M.aplicar('quadro', reg, { a: 'limite', col: 't', n: 3 });
  M.aplicar('quadro', reg, { a: 'passarDias', n: 30 });
  const k = M.kanbanMetricas(reg);
  ok(perto(k.ciclo, 3, 0.01) && perto(k.vazao * k.ciclo, 3, 0.35) && cumpre('quadro', reg, 'limiteAte', 't', 3) && cumpre('quadro', reg, 'wipMax', 3), `quadro: Little (WIP = vazão × ciclo) em regime (vazão ${k.vazao}, ciclo ${k.ciclo})`);
  M.aplicar('quadro', reg, { a: 'reiniciarSim' });
  ok(reg.dia === 0 && reg.cartoes.every(c => c.col === 'fila'), 'quadro: reiniciar a simulação volta ao dia 0');
}
// eap: PERT
{
  ok(M.pert({ o: 10, m: 14, p: 24 }) === 15 && perto(M.desvioPert({ o: 10, p: 24 }), 2.333, 0.001) && M.triangular({ o: 10, m: 14, p: 24 }) === 16, 'eap: PERT beta x triangular');
  const e = M.criar('eap', { raiz: { id: 'r' }, pecas: [{ id: 'a', pai_certo: 'r' }, { id: 'b', pai_certo: 'a' }, { id: 'x', tipo: 'fora' }], estimar: ['a', 'b'] });
  M.aplicar('eap', e, { a: 'colocar', id: 'b', pai: 'a' });
  ok(e.msg === 'paiFora', 'eap: não pendura embaixo de quem está fora da árvore');
  M.aplicar('eap', e, { a: 'colocar', id: 'a', pai: 'r' }); M.aplicar('eap', e, { a: 'colocar', id: 'b', pai: 'a' });
  ok(cumpre('eap', e, 'arvoreCerta') && cumpre('eap', e, 'semTipo', 'fora'), 'eap: árvore certa');
  M.aplicar('eap', e, { a: 'estimar', id: 'a', o: 10, m: 14, p: 24 }); M.aplicar('eap', e, { a: 'estimar', id: 'b', o: 6, m: 8, p: 16 });
  const t = M.eapTotais(e);
  ok(t.total === 24 && perto(t.desvio, Math.sqrt((14 / 6) ** 2 + (10 / 6) ** 2), 1e-9), 'eap: total PERT e desvio √(Σ variâncias)');
  M.aplicar('eap', e, { a: 'tirar', id: 'a' });
  ok(cumpre('eap', e, 'fora', 'b'), 'eap: tirar leva os filhos junto');
}
// riscos: zonas e VME
{
  ok(M.zonaRisco(3, 5) === 'alta' && M.zonaRisco(1, 5) === 'media' && M.zonaRisco(2, 5) === 'alta' && M.zonaRisco(3, 3) === 'media' && M.zonaRisco(2, 2) === 'baixa' && M.zonaRisco(5, 3) === 'alta', 'riscos: zonas da matriz');
  ok([0.1, 0.3, 0.5, 0.7, 0.71].map(M.faixaProb).join() === '1,2,3,4,5', 'riscos: faixas de probabilidade');
  const e = M.criar('riscos', { orcamento: 10000, itens: [{ id: 'g', tipo: 'risco', prob: 0.3, valor: 40000, custos: { mitigar: 5000 }, efeito: { mitigar: { prob: 0.1 } } },
    { id: 'o', tipo: 'oportunidade', prob: 0.5, valor: 6000 }] });
  let c = M.calcular.riscos(e);
  ok(c.vmeInicial === -12000 && c.exposicao === 12000 && c.oportunidades === 3000, 'riscos: VME negativo para ameaça, positivo para oportunidade');
  M.aplicar('riscos', e, { a: 'responder', id: 'g', r: 'mitigar' });
  c = M.calcular.riscos(e);
  ok(c.vmeResidual === -4000 && c.exposicao === 9000 && cumpre('riscos', e, 'dentroOrcamento'), 'riscos: exposição = |VME residual| + custo da resposta');
  M.aplicar('riscos', e, { a: 'responder', id: 'o', r: 'mitigar' });
  ok(e.msg === 'respostaNaoCabe', 'riscos: "mitigar" não é resposta de oportunidade');
  ok(M.RESPOSTAS.risco.includes('escalar') && M.RESPOSTAS.oportunidade.includes('escalar'), 'riscos: escalar existe para ameaça e oportunidade');
}
// processo: lead time, paralelo, lote, %C&A, Little
{
  const e = M.criar('processo', { raias: [{ id: 'a' }, { id: 'b' }], demanda: 0.5, lote: { n: 4, max: 10, intervalo: 5 },
    etapas: [{ id: 'x', raia: 'a', tp: 5, espera: 10, ca: 0.9 }, { id: 'y', raia: 'b', tp: 3, espera: 0, estoque: 6, ca: 0.8 }, { id: 'z', raia: 'a', tp: 2, espera: 4, tipo_certo: 'desperdicio' }],
    pode_paralelo: [['y', 'z']], pode_remover: ['z'] });
  let c = M.calcular.processo(e);
  ok(perto(c.lead, 15 + 15 + 6 + 3 * (5 + 10)), `processo: lead com Little (estoque 6 ÷ 0,5 = 12 min) e lote de 4 (veio ${c.lead})`);
  ok(perto(c.ca, 0.72) && c.passagens === 2, 'processo: %C&A acumulado e passagens');
  M.aplicar('processo', e, { a: 'lote', n: 1 });
  M.aplicar('processo', e, { a: 'paralelo', x: 'y', b: 'z' });
  c = M.calcular.processo(e);
  ok(perto(c.lead, 15 + 15), `processo: etapas em paralelo contam o ramo mais longo (veio ${c.lead})`);
  ok(perto(c.eficiencia, 8 / 30), 'processo: eficiência = tempo que agrega valor ÷ lead time');
}
// recursos: carga, foco e ausência
{
  const e = M.criar('recursos', { dias: 6, foco: 0.75, pessoas: [{ id: 'p', cap: 8, habilidades: ['s'], ausente: [3] }],
    tarefas: [{ id: 't1', dur: 2, horas_dia: 6, hab: 's', pessoa: 'p' }, { id: 't2', dur: 1, horas_dia: 2, hab: 's', pessoa: 'p', preds: ['t1'] }] });
  ok(e.tarefas[1].inicio === 3 && !cumpre('recursos', e, 'semSobrecarga'), 'recursos: início pelas predecessoras e trabalho em dia de ausência é sobrecarga');
  M.aplicar('recursos', e, { a: 'mover', tarefa: 't2', inicio: 4 });
  ok(cumpre('recursos', e, 'semSobrecarga') && cumpre('recursos', e, 'predsOk') && cumpre('recursos', e, 'fimAte', 4), 'recursos: mover dentro da folga resolve');
  M.aplicar('recursos', e, { a: 'mover', tarefa: 't2', inicio: 1 });
  ok(!cumpre('recursos', e, 'predsOk') && !cumpre('recursos', e, 'semSobrecarga'), 'recursos: 6 + 2 h > 6 h úteis (foco de 75%)');
}
// gerador com semente
{
  const a = M.gerador(42), b = M.gerador(42);
  ok(Array.from({ length: 5 }, a).join() === Array.from({ length: 5 }, b).join(), 'gerador: mesma semente, mesma sequência');
}

if (falhas) { console.error(`\n${falhas} problema(s) em ${labs} laboratórios.`); process.exit(1); }
console.log(`Laboratórios em ordem: ${labs} conferidos (cenário inicial, metas e solução), motor testado.`);
