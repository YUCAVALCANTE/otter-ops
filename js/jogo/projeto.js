// Otter.ops: projeto final. "O atendimento do porto, antes e depois": o porto de Luma planeja e melhora o balcão,
// passo a passo, com quatro laboratórios nos aparelhos e seis decisões; no fim, a Mestra Iara dá a nota (de 0 a 100, nas quatro
// dimensões da rubrica) com o comentário de cada passo. Os laboratórios são essenciais: sem eles, não há aprovação.
// Aprovado com a nota mínima, entra em missoes['projeto-final'] = { concluida, nota } (o banco confere no certificado).
import { t, tx, L, nomeMundo } from './i18n.js';
import { h, rico, fala, anunciar, limpar, rodape } from './ui.js';
import * as E from './estado.js';
import { abrirFoco } from './foco.js';
import { contexto, montarExercicio } from './exercicios.js';
import { iaraViva, baseGuia } from './mascote.js';
import { som } from './sons.js';
import { ev } from './metricas.js';
import { totalFeitas, feita, proximaMissao } from './progresso.js';
import { idsGanhas, novasDesde, avisoNovas } from './conquistas.js';

export function telaProjeto(C, raiz) {
  const P = C.projeto;
  if (totalFeitas(C) < C.ordem.length) { feiraFechada(C, raiz); return; }
  const F = abrirFoco(raiz, { rotuloFechar: L('Fechar o projeto', 'Close the project') });
  const vivo = iaraViva();
  const balao = h('div', { class: 'balao', role: 'status' });
  F.lado.append(baseGuia(balao, vivo, 'iara'));
  const dizer = txt => limpar(balao).append(rico(txt));
  const escolhas = [];
  const antes = idsGanhas(C, E.estado());
  let i = -1;
  function abertura() {
    F.progresso(0, { atual: 0, total: P.decisoes.length });
    limpar(F.corpo).append(h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, tx(P.titulo)),
      fala('iara', rico(P.cenario)),
      // como funciona, sem muro de texto: os dez passos em fichas (os laboratórios carimbados) e as três regras da nota
      h('section', { class: 'ideia pf-como' }, h('h2', {}, L('Como funciona', 'How it works')),
        h('ol', { class: 'pf-passos' }, P.decisoes.map((d, k) => h('li', { class: d.lab ? 'lab' : '' },
          h('span', { class: 'pf-n', 'aria-hidden': 'true' }, String(k + 1).padStart(2, '0')), h('span', { class: 'pf-tema' }, tx(d.tema)),
          d.lab ? h('span', { class: 'pf-lab' }, L('laboratório', 'lab')) : null))),
        h('ul', { class: 'pf-regras' },
          h('li', {}, h('b', {}, L('Nota de 0 a 100', 'Score from 0 to 100')), L('entendeu o caso, fez nos aparelhos, levou para situações novas e soube justificar.', 'understood the case, did it on the devices, carried it to new situations and justified it.')),
          h('li', {}, h('b', {}, L('Passa com 80 e os 4 laboratórios', 'Pass with 80 and the 4 labs')), L('um erro grave não se compensa com outros acertos.', 'a serious mistake is not offset by other right answers.')),
          h('li', {}, h('b', {}, L('Dá para refazer', 'You can redo it')), L('vale a melhor nota.', 'the best score counts.')))));
    dizer(L('Dez passos e nenhuma dica: hoje quem coordena é você. A Otter fica no cais; eu só observo e, no fim, dou o parecer.', 'Ten steps and no hints: today you are the one coordinating. Otter stays on the quay; I just watch and, at the end, give my assessment.'));
    limpar(F.botoes).append(h('button', { type: 'button', class: 'btn ouro', onclick: () => { i = 0; decisao(); } }, L('Começar o projeto', 'Start the project')));
    { F.corpo.querySelector('h1').focus({ preventScroll: true }); scrollTo({ top: 0 }); }
  }
  function decisao() {
    F.progresso(i / P.decisoes.length, { atual: i + 1, total: P.decisoes.length });
    const d = P.decisoes[i];
    const x = d.lab ? montarExercicio(d.lab) : montarExercicio({ tipo: 'escolha', enunciado: d.enunciado, opcoes: d.opcoes });
    const aviso = h('p', { class: 'retorno aviso', hidden: true, role: 'status' });
    limpar(F.corpo).append(h('p', { class: 'kicker' }, `${t('projeto')} · ${L('passo', 'step')} ${i + 1}/${P.decisoes.length} · ${tx(d.tema)}`),
      rico(d.enunciado, 'h1', { tabindex: '-1' }), (d.contexto || []).map(contexto), x.el, aviso);
    dizer(d.lab ? L('Faça no aparelho. Pode recomeçar quantas vezes quiser; quando a lista estiver toda marcada, registre.', 'Do it on the device. You can start over as often as you like; when the list is all ticked, record it.')
      : (d.fala || L('Pense no que o terminal vai precisar na alta temporada, não só hoje.', 'Think about what the terminal will need in high season, not just today.')));
    limpar(F.botoes).append(d.lab ? x.recomecar : null, h('button', { type: 'button', class: 'btn ouro', onclick: () => {
      if (d.lab) {
        const r = x.conferir();
        if (r.vazio) { aviso.hidden = false; aviso.textContent = r.vazio; return; }
        escolhas[i] = { lab: !!r.ok };
      } else {
        const marcada = [...F.corpo.querySelectorAll('input[type=radio]')].findIndex(r => r.checked);
        if (marcada < 0) { aviso.hidden = false; aviso.textContent = t('escolhaUma'); return; }
        escolhas[i] = marcada;
      }
      i++; i < P.decisoes.length ? decisao() : parecer();
    } }, d.lab ? L('Registrar o que fiz', 'Record what I did') : L('Registrar a decisão', 'Record the decision')));
    { F.corpo.querySelector('h1').focus({ preventScroll: true }); scrollTo({ top: 0 }); }
  }
  function parecer() {
    F.progresso(1, { atual: P.decisoes.length, total: P.decisoes.length, fim: true, concluido: L('Projeto entregue', 'Project delivered') });
    const pontos = (d, k) => (d.lab ? (escolhas[k].lab ? d.pontos : 0) : d.opcoes[escolhas[k]].pontos);
    const maximo = d => (d.lab ? d.pontos : Math.max(...d.opcoes.map(x => x.pontos)));
    const nota = P.decisoes.reduce((s, d, k) => s + pontos(d, k), 0);
    const essenciais = P.decisoes.every((d, k) => !d.essencial || pontos(d, k) === maximo(d));
    const aprovado = nota >= P.minimo && essenciais;
    ev('resposta', { licao: 'projeto-final', acertou: aprovado, detalhe: `nota ${nota}` });
    if (aprovado) {
      const m = E.missao('projeto-final');
      m.nota = Math.max(m.nota || 0, nota);
      E.concluirMissao('projeto-final');
      E.registrarAtividade(); E.salvar();
      som.fim(); vivo.reagir('feliz');
    } else vivo.reagir('pensa');
    const novas = novasDesde(C, E.estado(), antes);
    limpar(F.corpo).append(h('p', { class: 'kicker' }, t('projeto')),
      h('h1', { tabindex: '-1' }, aprovado ? L('A Mestra Iara aprovou o seu projeto', 'Captain Iara approved your project') : L('A Mestra Iara pediu ajustes', 'Captain Iara asked for changes')),
      h('p', { class: 'fim-xp' }, L(`Nota: ${nota} de 100 (mínimo ${P.minimo})`, `Score: ${nota} out of 100 (minimum ${P.minimo})`)),
      essenciais ? null : h('p', { class: 'retorno aviso' }, L('Os quatro laboratórios são essenciais e algum ainda não foi cumprido: sem eles, o projeto não é aprovado.', 'All four labs are essential and one is not met yet: without them, the project isn\'t approved.')),
      avisoNovas(novas),
      // o parecer é a ficha da capitã do porto: papel pautado, uma linha por decisão, e o carimbo da Mestra Iara no canto
      h('section', { class: `ficha-parecer${aprovado ? ' aprovado' : ''}`, 'aria-label': L('Parecer da Mestra Iara', 'Captain Iara\'s assessment') },
        h('header', { class: 'fp-cab' }, h('img', { src: 'img/retrato-iara.webp', alt: '', width: 256, height: 256 }),
          h('div', {}, h('p', { class: 'fp-rot' }, L('Prefeitura de Luma · Ficha de parecer', 'Luma City Hall · Assessment card')), h('p', { class: 'fp-quem' }, L('Avaliadora: Mestra Iara, capitã do porto, representa a Prefeitura de Luma, patrocinadora do projeto', 'Assessor: Captain Iara, harbour master, representing Luma City Hall, the project\'s sponsor')))),
        h('ol', { class: 'parecer' }, P.decisoes.map((d, k) => { const p = pontos(d, k), m = maximo(d); return h('li', { class: p === m ? 'cheio' : 'parcial' },
          h('p', { class: 'par-tit' }, h('span', { class: 'par-marca', 'aria-hidden': 'true' }, p === m ? '✓' : '~'), h('b', {}, tx(d.tema)), h('span', { class: 'par-pts' }, `${p}/${m}`)), rico(d.lab ? (p === m ? d.porque_ok : d.porque_nao) : d.opcoes[escolhas[k]].porque)); })),
        h('p', { class: 'fp-total' }, L(`Total: ${nota} de 100`, `Total: ${nota} out of 100`)),
        h('span', { class: 'fp-carimbo', 'aria-hidden': 'true' }, aprovado ? L('Aprovado', 'Approved') : L('Rever', 'Revise'))));
    dizer(aprovado ? L('Processo mapeado, riscos tratados, indicadores medidos antes e depois. O terminal está pronto para a temporada, e o porto de Luma tem mais uma pessoa que coordena.', 'Process mapped, risks handled, indicators measured before and after. The terminal is ready for the season, and Luma port has one more person who can coordinate.')
      : L('Leia o parecer de cada decisão e tente de novo. A nota que vale é a melhor.', 'Read the feedback on each decision and try again. Your best score is the one that counts.'));
    limpar(F.botoes).append(h('button', { type: 'button', class: 'btn couro', onclick: () => { escolhas.length = 0; abertura(); } }, L('Refazer o projeto', 'Redo the project')),
      aprovado ? h('a', { class: 'btn ouro', href: '#/certificado' }, t('certificado')) : null);
    { F.corpo.querySelector('h1').focus({ preventScroll: true }); scrollTo({ top: 0 }); }
    anunciar(F.corpo.querySelector('h1').textContent);
  }
  abertura();
}

// Em que mundo se aprende o que cada passo do dia pede (na ordem das decisões do projeto)
// cada passo do dia usa missões de mundos certos; juntos, os 10 passos passam pelos 12 mundos
// passos de ferramentas/projeto_final.py, na mesma ordem: 1 mapa como é → como será, 2 ler o mapa novo, 3 cronograma,
// 4 fornecedor atrasado, 5 riscos, 6 farmácia do posto, 7 indicadores antes e depois, 8 bônus da descarga,
// 9 por que não só mais um atendente, 10 parágrafo final do relatório
const MISSOES_DO_PASSO = [['m07a', 'm07b'], ['m07b', 'm08a'], ['m03a', 'm03b'], ['m03c', 'm02c'], ['m05a', 'm05b', 'm05c'], ['m10a', 'm08c', 'm06c'], ['m12b', 'm09a'], ['m12b', 'm12c'], ['m10c', 'm04a'], ['m12c', 'm11b', 'm01a']];
const mundoDe = id => Number(id.slice(1, 3));
// um mundo que aparece em dois passos ganha o número da missão, para os dois não parecerem repetidos
const REPETIDOS = (() => { const c = {}; MISSOES_DO_PASSO.forEach(ms => new Set(ms.map(mundoDe)).forEach(n => { c[n] = (c[n] || 0) + 1; })); return c; })();
function rotuloPasso(C, ms) {
  const porMundo = [];
  for (const id of ms) { const n = mundoDe(id); let g = porMundo.find(x => x.n === n); if (!g) porMundo.push(g = { n, ks: [], ids: [] }); g.ks.push('abc'.indexOf(id.slice(-1)) + 1); g.ids.push(id); }
  // uma etiqueta por mundo ("07 Jornada", com a missão quando o mundo aparece em dois passos)
  // a etiqueta de um mundo já feito ganha o ✓ (e o texto para leitor de tela); o ✓ só vem com o mundo inteiro feito,
  // antes disso a etiqueta mostra "1/3", como as bolinhas do mapa
  const etiqueta = g => { const mw = C.mundos[g.n - 1].missoes, nf = mw.filter(feita).length, ok = nf === mw.length;
    return h('span', { class: `fp-etq${ok ? ' feito' : ''}` },
    ok ? h('span', { class: 'fp-ok', 'aria-hidden': 'true' }, '✓ ') : null, h('b', {}, String(g.n).padStart(2, '0')), ` ${nomeMundo(g.n)}`,
    !ok && nf > 0 ? h('span', { class: 'fp-parcial' }, ` ${nf}/${mw.length}`) : null,
    REPETIDOS[g.n] > 1 && g.ks.length === 1 ? h('small', {}, L(` (missão ${g.ks[0]})`, ` (mission ${g.ks[0]})`)) : null,
    ok ? h('span', { class: 'visualmente-oculto' }, L(', feito', ', done')) : null); };
  return [h('span', { class: 'fp-rot' }, porMundo.length === 1 ? L('Mundo', 'World') : L('Mundos', 'Worlds')), ...porMundo.map(etiqueta)];
}
// Projeto ainda travado: o cais novo ainda em obra (a classe "feira" vem do motor), quanto falta e o que vai ser feito (sem abrir as decisões)
function feiraFechada(C, raiz) {
  const P = C.projeto;
  const feitas = totalFeitas(C), total = C.ordem.length, faltam = total - feitas;
  const proxima = proximaMissao(C);
  const regua = h('i');
  regua.style.setProperty('width', `${Math.max(3, (feitas / total) * 100).toFixed(1)}%`);
  limpar(raiz).append(h('div', { class: 'volume feira-pagina' },
    h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('section', { class: 'feira feira-grande travado', 'aria-labelledby': 'feira-t' },
      h('div', { class: 'feira-tx' },
        h('p', { class: 'kicker' }, t('projeto')),
        h('h1', { id: 'feira-t', tabindex: '-1' }, tx(P.titulo)),
        h('p', { class: 'feira-falta' }, L(`Faltam ${faltam} de ${total} missões para abrir.`, `${faltam} of ${total} missions to go before it opens.`)),
        h('div', { class: 'regua-nivel', role: 'img', 'aria-label': L(`${feitas} de ${total} missões feitas`, `${feitas} of ${total} missions done`) }, regua)),
      h('img', { class: 'feira-fig', src: 'img/iara-corpo.webp', alt: '', width: 420, height: 307 })),
    h('div', { class: 'feira-previa' },
      h('section', { class: 'folha feira-entrega' },
        h('h2', {}, L('O que você vai fazer', 'What you will do')),
        fala('iara', rico(P.cenario)),
        h('ol', { class: 'feira-passos' }, P.decisoes.map((d, i) => {
          // cada passo do dia usa o que um mundo ensina: a linha mostra qual, e fica marcada quando ele está feito
          const ms = MISSOES_DO_PASSO[i] || [];
          const pronto = ms.length && ms.every(feita);
          return h('li', { class: `passo-dia${pronto ? ' pronto' : ''}` },
            h('span', { class: 'fp-n', 'aria-hidden': 'true' }, String(i + 1).padStart(2, '0')),
            h('span', { class: 'fp-tema' }, tx(d.tema)),
            h('span', { class: 'fp-mundo' }, ms.length ? rotuloPasso(C, ms) : ''),
            h('span', { class: 'fp-estado' }, pronto ? L('pronto', 'ready') : L('falta', 'to do')));
        })),
        rico(P.como, 'p', { class: 'small' }))),
    h('p', { class: 'feira-acoes' },
      proxima ? h('a', { class: 'btn ouro', href: `#/missao/${proxima}` }, L('Ir para a próxima missão', 'Go to the next mission')) : null,
      h('a', { class: `btn ${proxima ? 'couro' : 'ouro'}`, href: '#/' }, t('voltarEstante'))),
    rodape()));
  raiz.querySelector('h1').focus();
}
