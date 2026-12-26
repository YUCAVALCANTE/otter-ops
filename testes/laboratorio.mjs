// Confere cada laboratório do conteúdo sem navegador: o cenário inicial não cumpre as metas, as metas "não deixar
// acontecer" começam cumpridas, e a solução escrita no conteúdo cumpre todas. Também testa peças do motor
// (fórmulas da planilha, avaliação de senha, busca com aspas e site:).
// Uso: node testes/laboratorio.mjs
import { readFileSync } from 'node:fs';
import * as M from '../js/jogo/lab-modelos.js';

const C = JSON.parse(readFileSync(process.argv[2] || new URL('../conteudo/jogo.json', import.meta.url), 'utf8'));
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

// ---------- peças do motor ----------
const ok = (cond, msg) => { if (!cond) erro('motor', msg); };
{
  const e = M.criar('planilha', { celulas: { B2: '10', B3: '20,5', B4: "'30", C2: '2', C3: '3' } });
  const v = r => M.MODELOS.planilha.valor(e, r);
  M.aplicar('planilha', e, { a: 'editar', ref: 'B5', v: '=SOMA(B2:B4)' }); ok(v('B5') === 30.5, 'SOMA ignora número guardado como texto');
  M.aplicar('planilha', e, { a: 'editar', ref: 'D2', v: '=B2*C2+$B$2' }); M.aplicar('planilha', e, { a: 'preencher', de: 'D2', ate: 'D3' });
  ok(e.cel.D3 === '=B3*C3+$B$2' && v('D3') === 71.5, 'preencher para baixo ajusta só a referência relativa');
  M.aplicar('planilha', e, { a: 'editar', ref: 'E2', v: '=B2/0' }); ok(v('E2').erro === '#DIV/0!', 'divisão por zero');
  M.aplicar('planilha', e, { a: 'editar', ref: 'E3', v: '=MÉDIA(B2:B3)' }); ok(v('E3') === 15.25, 'MÉDIA com acento');
  M.aplicar('planilha', e, { a: 'editar', ref: 'E4', v: '=10%*B2' }); ok(v('E4') === 1, 'porcentagem');
  ok(M.cumpre('planilha', e, { c: ['formula', 'E3', { usa: ['MEDIA'], semNumero: true }] }), 'fórmula só com referências');
  ok(!M.cumpre('planilha', e, { c: ['formula', 'E4', { semNumero: true }] }), 'fórmula com número digitado');
}
{
  const r = M.avaliarSenha('Antonio1958!', { perfil: { nome: 'Antônio', ano: '1958' } });
  ok(!r.forte && r.problemas.includes('curta') && r.problemas.includes('pessoal'), 'senha curta e pessoal');
  ok(M.avaliarSenha('jabuti pandeiro chuva no telhado', {}).forte, 'frase-senha longa sem símbolo é forte (NIST)');
  ok(M.avaliarSenha('senha123456789012', {}).problemas.includes('sequencia'), 'sequência');
}
{
  const e = M.criar('navegador', { busca: [{ quando: ['posto'], resultados: [{ url: 'anuncio.com', patrocinado: true }, { url: 'saude.igara.gov.br' }, { url: 'igara-gov.site' }] }] });
  M.aplicar('navegador', e, { a: 'ir', url: 'posto de saúde site:gov.br' });
  ok(e.resultados.lista.length === 1 && e.resultados.lista[0].url === 'saude.igara.gov.br', 'site:gov.br filtra pelo final do domínio e tira anúncios');
  ok(M.dominio('https://igara.gov.br.cadastro-online.exemplo/beneficio') === 'igara.gov.br.cadastro-online.exemplo', 'domínio completo');
}

if (falhas) { console.error(`\n${falhas} problema(s) em ${labs} laboratórios.`); process.exit(1); }
console.log(`Laboratórios em ordem: ${labs} conferidos (cenário inicial, metas e solução), motor testado.`);
