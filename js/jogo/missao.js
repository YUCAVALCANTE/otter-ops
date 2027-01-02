// Otter.ops: uma missão inteira em tela focada.
// Abertura (o caso e a ideia) → etapas → caso novo (transferência) → regra para o diário → resultado.
import { aindaFechada } from './cuidados.js';
import { t, tx, L, nomeMundo, praToque } from './i18n.js';
import { h, rico, ricoBlocos, fala, anunciar, limpar } from './ui.js';
import * as E from './estado.js';
import { abrirFoco } from './foco.js';
import { montarExercicio, contexto } from './exercicios.js';
import { capyVivo } from './mascote.js';
import { som, vozDoBicho } from './sons.js';
import { ev } from './metricas.js';
import { dominio, liberada } from './progresso.js';

// falas da Otter no acerto: nenhuma repete o “Isso!” do título nem o começo da explicação
const FALAS_OK = [
  () => L('Boa! Guarde esse porquê: ele volta nas próximas missões.', 'Nice! Keep that reason in mind: it comes back in later missions.'),
  () => L('Mandou bem. Leia o porquê na ficha e siga.', 'Well done. Read the reason on the card and carry on.'),
  () => L('É por aí. Esse raciocínio serve para qualquer cais.', 'That\'s the way. This reasoning works on any pier.'),
];
import { idsGanhas, novasDesde, avisoNovas } from './conquistas.js';

const XP_ETAPA = 10, XP_TRANSF = 20, XP_MISSAO = 25;

// Nas perguntas de resposta pronta, chutar até acertar não dá a marca máxima. Onde se monta, roda ou escreve, tentar faz parte e não conta.
const RESPOSTA = ['escolha', 'multipla', 'classificar', 'ordenar', 'numero'];

export function telaMissao(C, raiz, id) {
  const mi = C.missoes[id];
  if (!mi || !liberada(C, id)) { if (mi) aindaFechada(); location.replace('#/'); return; }
  const mundo = C.mundos[mi.mundo - 1];
  const posNoMundo = mundo.missoes.indexOf(id) + 1;
  const reg = E.missao(id);
  const passos = ['abertura', ...mi.etapas.map((_, i) => i), 'transf', 'regra'];
  const total = passos.length;
  let passo = Math.min(reg.passo || 0, total - 1);
  const retomou = passo > 0;
  const ganhasAntes = idsGanhas(C, E.estado());
  let xpGanho = 0;
  const F = abrirFoco(raiz, {});
  const vivo = capyVivo({ classe: 'no-palco' });
  const reagir = tipo => vivo.reagir(tipo);
  const balao = h('div', { class: 'balao', role: 'status' });
  // ao lado: as palavras do caso (fichinhas presas com alfinete) e, embaixo delas, a Otter com o balão.
  // Davi e a Mestra Iara falam dentro da folha, com o retrato ao lado da fala, quando o caso é deles.
  const etiquetas = h('div', { class: 'etiquetas', role: 'region', tabindex: '0', 'aria-label': L('Palavras do caso', 'Words in this case') });
  // só as palavras da etapa atual (as que aparecem no enunciado, nas opções ou na ficha); duas à vista e o resto num "+N".
  // No celular a lista vira uma barra recolhida "Palavras do caso · N", que abre ao toque.
  const textoDe = ex => { try { return JSON.stringify(ex).toLowerCase(); } catch { return ''; } };
  // raízes de 5 letras das palavras de um termo; palavras genéricas (teste, código, baseado) não ligam um termo a uma etapa
  const GENERICAS = new Set(['arqui', 'files', 'compu', 'celul', 'phone']);
  const raiz4 = w => w.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9 ]/g, ' ').split(/\s+/).filter(p => p.length > 3).map(p => p.slice(0, 5)).filter(p => !GENERICAS.has(p));
  const notaTermos = (mostrar, ex) => {
    limpar(etiquetas); limpar(ladoMetas);
    const todos = mi.termos || [];
    if (!mostrar || !todos.length) return;
    let lista = todos;
    if (ex) {
      const alvo = textoDe(ex).normalize('NFD').replace(/[\u0300-\u036f]/g, '');
      // palavras curtas (Cc, Cco, PDF) só valem inteiras; as longas, pela raiz de 5 letras
      const curtas = w => w.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').split(/[^a-z0-9]+/).filter(p => p.length >= 2 && p.length <= 3);
      const temCurta = (p, txt) => new RegExp(`(^|[^a-z0-9])${p}([^a-z0-9]|$)`).test(txt);
      const casa = (tm, txt) => { const r = raiz4(tx(tm.t)), c = curtas(tx(tm.t)); return (r.length || c.length) && r.every(p => txt.includes(p)) && c.every(p => temCurta(p, txt)); };
      lista = todos.filter(tm => casa(tm, alvo));
      // o termo que aparece no próprio enunciado vem primeiro: é a palavra-chave do caso
      const enun = textoDe([ex.enunciado, (ex.metas || []).map(m => m.t)]).normalize('NFD').replace(/[\u0300-\u036f]/g, '');
      lista.sort((a, b) => Number(casa(b, enun)) - Number(casa(a, enun)));
      // nenhum termo inteiro na etapa: vale o que tem ao menos uma palavra dela ("valor-limite" numa pergunta sobre fronteiras e valores)
      if (!lista.length) lista = todos.filter(tm => raiz4(tx(tm.t)).some(p => alvo.includes(p)));
      if (!lista.length && ex.tipo === 'lab') lista = todos; // no laboratório as palavras do caso servem ao aparelho inteiro
      if (!lista.length) return;
    }
    const ficha = tm => h('div', { class: 'etiqueta' }, h('dt', {}, tx(tm.t)), h('dd', {}, rico(tm.d, 'span')));
    const vistas = lista.slice(0, 2), resto = lista.slice(2);
    const corpo = h('div', { class: 'nota-corpo' }, h('dl', { class: 'nota-termos' }, vistas.map(ficha)),
      resto.length ? h('details', { class: 'nota-mais' }, h('summary', {}, `+${resto.length} ${L(resto.length > 1 ? 'palavras' : 'palavra', resto.length > 1 ? 'words' : 'word')}`), h('dl', { class: 'nota-termos' }, resto.map(ficha))) : null);
    const caixa = h('details', { class: 'nota-pal' }, h('summary', { class: 'nota-tit aba-papel' }, h('img', { class: 'nota-iara', src: 'img/ic-etiqueta.webp', alt: '', width: 96, height: 96 }), L('Palavras do caso', 'Words in this case'), h('span', { class: 'nota-n' }, ` · ${lista.length}`)), corpo);
    if (!matchMedia('(max-width: 1020px)').matches) { caixa.open = true; etiquetas.append(caixa); return; }
    // no celular a barra recolhida fica no pé da folha, como na arte aprovada (a folha é montada logo depois desta chamada)
    caixa.classList.add('no-pe');
    // a pergunta e as alternativas vêm primeiro; as palavras do caso ficam logo depois delas, antes da certeza e do retorno
    queueMicrotask(() => { if (!F.corpo.isConnected) return; const antes = F.corpo.querySelector('.certeza'); if (antes) { antes.before(caixa); return; } let ap = F.corpo.querySelector('.lab-metas') || F.corpo.querySelector('h1'); if (ap && ap.parentElement.classList.contains('enunciado-com')) ap = ap.parentElement; if (ap) ap.after(caixa); else F.corpo.append(caixa); });
  };
  // no celular a Otter aparece só de cabeça e ombros, sentada na barra de botões; tocar nela abre o recado
  // o medalhão mostra a reação dela (feliz no acerto, preocupada no erro): o CSS troca o retrato pela classe da Otter viva
  const cabeca = h('button', { type: 'button', class: 'otter-cabeca', 'aria-label': L('Ouvir a Otter', 'Hear Otter') }, h('img', { class: 'oc-base', src: 'img/retrato-otter.webp', alt: '', width: '256', height: '256' }),
    ['feliz', 'preocupa'].map(r => h('img', { class: `oc-${r}`, src: `img/retrato-otter-${r}.webp`, alt: '', width: '256', height: '256' })));
  const base = h('div', { class: 'lado-base' }, balao, vivo.el, cabeca);
  // no computador, a lista "O que fazer" do laboratório sobe para a coluna do lado: o aparelho cabe inteiro na primeira tela
  const ladoMetas = h('div', { class: 'lado-metas' });
  F.lado.append(etiquetas, ladoMetas, base);
  let conferirAtual = null;
  // o laboratório avisa: todas as metas cumpridas (confere sozinho, sem um "Verificar" burocrático) ou uma meta de cuidado quebrou
  F.corpo.addEventListener('lab-pronto', () => { if (conferirAtual) conferirAtual(); });
  F.corpo.addEventListener('lab-alerta', e => {
    const ex = F.corpo._ex; const m = ex && ex.metas && ex.metas[e.detail.meta];
    dizer(m && m.alerta ? L(`Opa: ${tx(m.alerta)} Sem pressa: aperte Recomeçar e tente de novo.`, `Oops: ${tx(m.alerta)} No rush: press Start over and try again.`) : L('Opa, essa não era para fazer. Aperte Recomeçar e tente de novo.', 'Oops, that wasn\'t meant to happen. Press Start over and try again.'));
    reagir('pensa');
  });
  ev('licao_inicio', { licao: id });

  // a mesma trilha em todas as telas da missão: mundo, missão e, nos desafios, a marca de desafio
  // fora da abertura (onde o título da missão já é o h1), a trilha leva o nome da missão: é o mesmo das aulas e da tela do mundo
  // linha de contexto em pedaços que não quebram por dentro: no celular o nome da missão desce para uma linha só dele
  const nb = x => x.replace(/ /g, '\u00a0');
  const kicker = (comTitulo = true) => h('p', { class: 'kicker kicker-missao' },
    h('span', { class: 'kk' }, nb(t('mundo', { n: String(mundo.numero).padStart(2, '0') })), h('span', { class: 'kk-nome' }, nb(` · ${nomeMundo(mundo.numero)}`))), ' ',
    h('span', { class: 'kk-sep', 'aria-hidden': 'true' }, '· '), h('span', { class: 'kk' }, nb(`${L('missão', 'mission')} ${posNoMundo}${mi.desafio ? ` · ${t('desafioAto')}` : ''}`)),
    comTitulo ? h('span', { class: 'kk-tit' }, h('span', { class: 'kk-sep', 'aria-hidden': 'true' }, ' · '), tx(mi.titulo)) : null);
  // calmo = fala de abertura: no celular ela não cobre o aparelho; fica guardada e a Otter mostra um sinal de recado (tocar abre)
  const dizer = (txt, calmo) => {
    base.classList.remove('sem-fala'); limpar(balao).append(typeof txt === 'string' ? h('p', {}, txt) : rico(txt));
    if (calmo === 'sempre' || (calmo && empilhado.matches)) { clearTimeout(recolher); base.classList.add('recolhido', 'tem-recado'); anunciar(balao.textContent); return; }
    base.classList.remove('tem-recado'); mostrarBalao();
  };
  const calar = () => { limpar(balao); base.classList.add('sem-fala'); };
  // no celular a Otter fica presa embaixo; ao rolar a página o balão recolhe para não cobrir o texto,
  // e volta quando ele tem algo novo a dizer (ou quando você toca nele)
  let rolagem = scrollY, rolandoSozinho = 0;
  // no celular o balão fica por cima da página: fala o tempo de ler e recolhe sozinho (tocar na Otter mostra de novo)
  const celular = matchMedia('(max-width: 760px)');
  const empilhado = matchMedia('(max-width: 1020px)');
  let recolher = null;
  function mostrarBalao() {
    base.classList.remove('recolhido'); rolagem = scrollY;
    clearTimeout(recolher);
    if (!celular.matches) return;
    const letras = balao.textContent.length;
    recolher = setTimeout(() => base.classList.add('recolhido'), Math.min(14000, Math.max(4500, 1500 + letras * 55)));
  }
  balao.addEventListener('pointerdown', () => clearTimeout(recolher));
  const aoRolar = () => {
    if (!base.isConnected) { removeEventListener('scroll', aoRolar); return; }
    if (Date.now() < rolandoSozinho) { rolagem = scrollY; return; }   // a rolagem foi do próprio jogo, não sua
    if (Math.abs(scrollY - rolagem) > 60) base.classList.add('recolhido');
  };
  addEventListener('scroll', aoRolar, { passive: true });
  const tocar = () => { base.classList.remove('tem-recado'); if (base.classList.contains('recolhido') || !empilhado.matches) mostrarBalao(); else base.classList.add('recolhido'); };
  vivo.el.addEventListener('click', tocar); cabeca.addEventListener('click', tocar);
  const botao = (rot, cls, fn, attrs = {}) => h('button', { type: 'button', class: `btn ${cls || ''}`, onclick: fn, ...attrs }, rot);

  function ir(n) {
    passo = n;
    E.salvarPasso(id, Math.min(passo, total - 1));
    F.progresso(passo / total, { atual: passo + 1, total });
    som.pagina();
    const p = passos[passo];
    F.pedirConfirmacao(p !== 'abertura');
    if (p === 'abertura') return abertura();
    if (p === 'transf') return exercicio(mi.transf, true);
    if (p === 'regra') return regra();
    return exercicio(mi.etapas[p], false, p);
  }
  function focarTitulo() { const t1 = F.corpo.querySelector('h1'); if (t1) { t1.focus({ preventScroll: true }); scrollTo({ top: 0 }); } }

  function abertura() {
    limpar(F.corpo).append(
      kicker(false),
      h('h1', { tabindex: '-1' }, tx(mi.titulo)),
      fala(mi.quem || 'otter', rico(mi.abertura)),
      mi.desafio && mi.quem !== 'iara' ? fala('iara', L('Este é o desafio da parte. Antes de cada clique, pergunte: de onde veio isso, e como eu confiro? Daqui eu só observo.', 'This is the part\'s challenge. Before each click, ask: where did this come from, and how do I check? From here I only watch.')) : null,
      mi.aparte ? fala(mi.aparte.quem, rico(mi.aparte.texto)) : null,
      h('section', { class: 'ideia' }, h('h2', {}, t('ideia')), ricoBlocos(mi.ideia)),
      // no celular a coluna do lado fica embaixo: lá as palavras do caso também aparecem dentro da folha
      mi.termos?.length ? h('section', { class: 'termos so-cel' }, h('h2', {}, t('termos')),
        h('dl', {}, mi.termos.map(x => h('div', { class: 'termo' }, h('dt', {}, tx(x.t)), h('dd', {}, rico(x.d, 'span')))))) : null);
    // no computador as palavras do caso ficam na coluna do lado, como nas perguntas, e a Otter aponta para elas
    const largo = !matchMedia('(max-width: 1020px)').matches;
    notaTermos(largo);
    dizer(retomou && passo === 0 ? t('retomando') : largo && mi.termos?.length ? L('As palavras novas do caso estão aqui em cima. Quando terminar de ler, comece.', 'The case\'s new words are up here. When you finish reading, start.') : L('Quando terminar de ler, comece.', 'When you finish reading, start.'), true);
    limpar(F.botoes).append(botao(t('comecarMissao'), 'ouro', () => ir(1)));
    focarTitulo();
  }

  function exercicio(ex, transf, indice) {
    notaTermos(true, ex);
    reagir('aponta');
    const x = montarExercicio(ex);
    const retorno = h('div', { class: 'retorno', hidden: true });
    let chutes = 0, pista = 0, demo = false, resolvido = false, certeza = null;
    const npistas = (ex.pistas || []).length;
    // no laboratório a pergunta de certeza sai: a lista de metas mostra o resultado a cada ação
    F.corpo._ex = ex;
    const certezaEl = (ex.tipo !== 'lab') ? h('fieldset', { class: 'certeza' }, h('legend', {}, t('certeza')),
      ...[1, 2, 3].map(n => { const idc = `cz-${n}`; const r = h('input', { type: 'radio', name: 'certeza', id: idc, value: String(n), class: 'visualmente-oculto', onchange: () => { certeza = n; } }); return h('label', { for: idc, class: 'cz' }, r, h('span', {}, t(`certeza${n}`))); })) : null;
    limpar(F.corpo).append(
      // uma faixa do lugar pintado no alto da folha (no computador) e, quando a pergunta fala do Davi ou da Mestra Iara, o retrato de quem é
      // a faixa do lugar não fica vazia: quem está no caso (o Davi com a prancheta ou a Mestra Iara) aparece ali, no próprio lugar
      (() => { const txe = tx(ex.enunciado); const q = /Iara/.test(txe) && !/Davi/.test(txe) ? 'iara' : 'davi';
        const [w, ht] = q === 'iara' ? [420, 307] : [300, 281];
        return h('figure', { class: `faixa-cena com-${q}`, 'aria-hidden': 'true' },
          h('img', { class: 'faixa-lugar', src: `img/lugar-${String(mundo.numero).padStart(2, '0')}.webp`, alt: '', width: 1200, height: 480 }),
          h('img', { class: 'faixa-bicho', src: `img/${q}-corpo.webp`, alt: '', width: w, height: ht })); })(),
      transf ? h('p', { class: 'kicker' }, t('casoNovo')) : kicker(),
      rico(ex.enunciado, 'h1', { tabindex: '-1' }),
      transf ? h('p', { class: 'sub' }, t('casoNovoTx')) : null,
      ex.apoio ? rico(ex.apoio, 'p', { class: 'apoio' }) : null,
      (ex.contexto || []).map(contexto),
      x.el, certezaEl, retorno);
    limpar(ladoMetas);
    if (ex.tipo === 'lab' && !empilhado.matches) { const mt = x.el.querySelector('.lab-metas'); if (mt) { mt.open = true; ladoMetas.append(mt); } }
    // a pergunta de certeza só aparece depois que a pessoa mexe na resposta (uma coisa de cada vez)
    if (certezaEl) {
      certezaEl.hidden = true;
      const revelar = () => { if (!certezaEl.hidden || resolvido) return; certezaEl.hidden = false; mostrarRetorno(certezaEl); };
      ['change', 'input', 'click'].forEach(ev => x.el.addEventListener(ev, () => setTimeout(revelar, 0)));
    }
    dizer(ex.fala || (transf ? L('Caso novo. Mesma ideia, outro lugar.', 'New case. Same idea, different place.') : ex.tipo === 'lab' ? L('Faça no aparelho, com calma. A lista “O que fazer” vai se marcando sozinha. Errou? Recomeçar zera tudo.', 'Do it on the device, calmly. The “What to do” list ticks itself. Made a slip? Start over resets everything.') : (ex.tipo === 'numero' ? L('Faça a conta no papel antes de digitar: liste os valores e conte.', 'Work it out on paper before typing: list the values and count them.') : ex.tipo === 'ordenar' ? L('Pense na ordem em que as coisas acontecem de verdade.', 'Think about the order things really happen in.') : ex.tipo === 'classificar' ? L('Um item de cada vez: em que gaveta ele cabe?', 'One item at a time: which drawer does it fit?') : L('Escolha com calma; dá para tentar de novo.', 'Take your time; you can try again.'))), ex.tipo === 'lab' ? 'sempre' : true);

    const bDica = botao(t('pedirDica'), 'couro', () => {
      if (pista < npistas) {
        pista++;
        dizer(ex.tipo === 'lab' ? praToque(ex.pistas[pista - 1]) : ex.pistas[pista - 1]);
        bDica.textContent = pista < npistas ? `${t('pedirDica')} (${pista + 1}/${npistas + 1})` : t('exemplo');
        reagir('pensa');
      } else {
        demo = true;
        // o raciocínio é comprido: vai inteiro para a folha, logo acima do retorno (no balão ele ficava cortado)
        const rac = h('section', { class: 'raciocinio', 'aria-label': t('exemplo') }, h('p', { class: 'rac-tit' }, t('exemplo')),
          ricoBlocos(ex.tipo === 'lab' ? praToque(ex.explica) : ex.explica, { class: 'explica' }));
        retorno.before(rac);
        dizer(L('Deixei o raciocínio inteiro na folha, logo abaixo da pergunta.', 'I left the full reasoning on the page, just below the question.'), true);
        mostrarRetorno(rac);
        bDica.disabled = true;
      }
      anunciar(balao.textContent);
    });
    const bVer = botao(t('verificar'), 'ouro', conferir);
    conferirAtual = ex.tipo === 'lab' ? conferir : null;
    // no laboratório, Recomeçar fica na barra de baixo, entre a dica e o Verificar (que diz o que ainda falta)
    limpar(F.botoes).append(bDica, ex.tipo === 'lab' ? x.recomecar : null, bVer);
    focarTitulo();

    function conferir() {
      if (resolvido) return;
      const r = x.conferir();
      retorno.hidden = false;
      if (r.vazio) { limpar(retorno).append(h('p', { class: 'retorno-tit' }, r.vazio)); retorno.className = 'retorno aviso'; retorno.setAttribute('role', 'status'); anunciar(r.vazio); return; }
      const chave = `${id}.${transf ? 'T' : indice + 1}`;
      ev('resposta', { licao: id, exercicio: chave, acertou: !!r.ok, detalhe: r.detalhe });
      if (certeza) E.registrarPrevisao(id, transf ? 'transf' : indice, { certeza, acertou: !!r.ok });
      if (r.ok) {
        resolvido = true;
        x.travar();
        // depois de acertar, a certeza fica marcada e travada; se a pessoa não escolheu, o bloco sai
        if (certezaEl) { if (certeza) certezaEl.querySelectorAll('input').forEach(i => { i.disabled = true; }); else certezaEl.hidden = true; }
        const primeira = transf ? !reg.transf : !reg.etapas[indice];
        E.registrarEtapa(id, indice, { pista, demo, transf, erro: chutes });
        if (primeira) { const g = (transf ? XP_TRANSF : XP_ETAPA) / (demo ? 2 : 1); xpGanho += g; E.ganharXp(g); }
        retorno.className = 'retorno ok'; retorno.setAttribute('role', 'status');
        const resumo = null;
        limpar(retorno).append(
          h('p', { class: 'retorno-tit' }, ex.tipo === 'lab' ? L('Tudo feito no aparelho', 'All done on the device') : t('certo')),
          certeza === 3 ? h('p', { class: 'calibra' }, t('calibrou')) : null,
          r.porque ? rico(r.porque) : null, ricoBlocos(ex.tipo === 'lab' ? praToque(ex.explica) : ex.explica, { class: 'explica' }));
        dizer(ex.falaOk || (ex.tipo === 'lab' ? L('Feito, e do jeito certo. Leia por que funciona e siga.', 'Done, and the right way. Read why it works and carry on.') : FALAS_OK[((Number(indice) || 0) + (transf ? 1 : 0)) % FALAS_OK.length]()), true);
        reagir('feliz'); som.certo();
        limpar(F.botoes).append(botao(t('seguir'), 'ouro', () => ir(passo + 1)));
        F.botoes.querySelector('button').focus();
        mostrarRetorno(retorno);
        anunciar(`${t('certo')} ${retorno.textContent}`);
      } else {
        if (RESPOSTA.includes(ex.tipo)) chutes++;
        if (r.porque || r.msg) E.registrarErro(id, r.detalhe || '');
        retorno.className = 'retorno nao'; retorno.setAttribute('role', 'alert');
        // no erro, o retorno e a primeira dica ficam juntos, no mesmo papel: nada de procurar a dica em outro canto da tela
        const darDica = pista === 0 && npistas;
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, r.quase ? t('quase') : t('ainda')),
          certeza === 3 ? h('p', { class: 'calibra' }, t('surpresa')) : null,
          r.porque ? rico(r.porque) : null, r.msg ? h('p', {}, r.msg) : null,
          darDica ? h('div', { class: 'retorno-dica' }, h('p', { class: 'rd-tit' }, L('Dica da Otter', 'Otter\'s hint')), rico(ex.tipo === 'lab' ? praToque(ex.pistas[0]) : ex.pistas[0])) : null,
          h('p', { class: 'small' }, L('Ajuste e verifique de novo, ou peça mais uma dica.', 'Adjust and check again, or ask for another hint.')));
        reagir('murcha'); som.erro();
        mostrarRetorno(retorno);
        dizer(darDica ? L('Quase lá. Deixei uma dica junto do retorno.', 'Nearly there. I left a hint with the feedback.') : L('Sem pressa. Releia o retorno e tente de novo.', 'No rush. Read the feedback and try again.'), true);
        if (darDica) { pista = 1; bDica.textContent = pista < npistas ? `${t('pedirDica')} (${pista + 1}/${npistas + 1})` : t('exemplo'); }
      }
    }
  }

  // no celular, o retorno e a Otter ficam abaixo da pergunta: rola até eles, acima do piso de botões
  function mostrarRetorno(el) {
    rolandoSozinho = Date.now() + 900;
    el.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }

  function regra() {
    limpar(ladoMetas);
    limpar(F.corpo).append(kicker(), h('h1', { tabindex: '-1' }, t('regraDiario')),
      h('div', { class: 'lamina-regra' }, h('p', { class: 'lr-tit' }, tx(mi.titulo)), rico(mi.regra, 'p', { class: 'lr-regra' })));
    dizer(L('Essa vai para o diário. Você vai precisar dela.', 'This one goes in the journal. You\'ll need it.'));
    reagir('feliz');
    limpar(F.botoes).append(botao(L('Anotar e concluir', 'Write it down and finish'), 'ouro', concluir));
    focarTitulo();
  }

  function concluir() {
    const primeira = !E.estado().missoes[id]?.concluida;
    E.concluirMissao(id);
    F.pedirConfirmacao(false);
    if (primeira) { xpGanho += XP_MISSAO; E.ganharXp(XP_MISSAO); }
    ev('licao_fim', { licao: id });
    F.progresso(1, { atual: total, total, fim: true });
    som.fim();
    setTimeout(() => { if (F.corpo.isConnected && F.corpo.querySelector('.fim-cena')) vozDoBicho(); }, 2100); // depois da música, o bicho comemora
    const d = dominio(C, id);
    const novas = novasDesde(C, E.estado(), ganhasAntes);
    const idx = C.ordem.indexOf(id);
    const prox = C.ordem[idx + 1];
    const projetoAberto = !prox && C.projeto;
    // o lugar do mundo no porto de Luma: aceso quando as três missões estão feitas, com a Otter comemorando
    const feitasMundo = mundo.missoes.filter(m => E.estado().missoes[m]?.concluida).length;
    const mundoFeito = feitasMundo === mundo.missoes.length;
    const faltamMundo = mundo.missoes.length - feitasMundo;
    const nn = String(mundo.numero).padStart(2, '0');
    const fichaDoMundo = () => h('div', { class: `vitoria${mundoFeito ? '' : ' meio'}` },
      h('div', { class: 'lugar-ganho' }, h('img', { class: 'fg-icone', src: `img/mundo-${nn}.webp`, alt: '', width: 96, height: 96 }),
        h('span', { class: 'fg-n' }, nn), h('span', { class: 'fg-nome' }, nomeMundo(mundo.numero)),
        h('span', { class: 'fg-cont', 'aria-hidden': 'true' }, mundo.missoes.map((m, k) => h('i', { class: k < feitasMundo ? 'cheia' : '' })))),
      h('p', { class: 'vitoria-tx' }, mundoFeito ? L(`As ${mundo.missoes.length} missões de ${nomeMundo(mundo.numero)} estão feitas.`, `All ${mundo.missoes.length} ${nomeMundo(mundo.numero)} missions are done.`) : L(`${nomeMundo(mundo.numero)}: ${feitasMundo} de ${mundo.missoes.length} missões. ${faltamMundo === 1 ? 'Falta uma' : `Faltam ${faltamMundo}`} para acender o lugar no mapa.`, `${nomeMundo(mundo.numero)}: ${feitasMundo} of ${mundo.missoes.length} missions. ${faltamMundo} more to light the place up on the map.`)));
    // a festa no próprio lugar: o lugar do mundo com papel picado caindo, o Davi comemorando e, quando o lugar acende,
    // a Mestra Iara também vem ver (a Otter comemora na coluna do lado, como sempre)
    const papelPicado = () => h('span', { class: 'confete', 'aria-hidden': 'true' }, Array.from({ length: 14 }, () => h('i')));
    const cenaFim = () => h('figure', { class: `fim-cena lugar-${nn}${mundoFeito ? ' acesa' : ''}`, 'aria-hidden': 'true' },
      h('img', { class: 'fc-lugar', src: `img/lugar-${nn}.webp`, alt: '', width: 1200, height: 480 }),
      papelPicado(),
      mundoFeito ? h('img', { class: 'fc-iara', src: 'img/iara-feliz.webp', alt: '', width: 420, height: 307 }) : null,
      h('img', { class: 'fc-davi', src: 'img/davi-feliz.webp', alt: '', width: 300, height: 281 }),
      mundoFeito ? h('span', { class: 'fc-placa' }, L(`Mundo ${nn} aceso`, `World ${nn} lit`)) : null);
    limpar(etiquetas); limpar(ladoMetas); // no fim da missão as palavras do caso já não servem: sobra a Otter comemorando
    const marca = h('div', { class: `fim-marca d${d}` }, h('p', { class: 'fim-nivel' }, t('fimNivel', { n: t(`nivel${d}`) })), h('p', { class: 'small' }, t(`nivelExp${d}`)));
    limpar(F.corpo).append(h('div', { class: `fim${mundoFeito ? ' fim-mundo' : ''}` },
      cenaFim(),
      h('p', { class: 'kicker' }, L(`Missão ${mundo.missoes.indexOf(id) + 1} · `, `Mission ${mundo.missoes.indexOf(id) + 1} · `), tx(mi.titulo)),
      h('h1', { tabindex: '-1' }, mundoFeito ? L(`${nomeMundo(mundo.numero)} aceso no porto!`, `${nomeMundo(mundo.numero)} lit up in the port!`) : t('fimTitulo')),
      h('p', { class: 'fim-xp' }, xpGanho ? t('fimXp', { n: xpGanho }) : L('Sem XP novo: esta você já tinha feito.', 'No new XP: you had done this one before.')),
      // o selo novo vem logo depois do XP, à vista na primeira tela, antes de qualquer outra coisa
      avisoNovas(novas),
      fichaDoMundo(),
      mundoFeito ? h('p', { class: 'fim-davi' }, h('b', {}, 'Davi: '), L('“Três de três! Vou pregar a ficha no quadro do porto.”', '“Three out of three! I\'ll pin the card on the port board.”')) : null,
      marca));
    const falaFim = mundoFeito ? (prox ? (() => { const mp = C.mundos.find(w => w.missoes.includes(prox)); const np = String(mp.numero).padStart(2, '0'); return L(`Mundo ${nn} completo. A próxima parada é o Mundo ${np}, ${nomeMundo(mp.numero)}: “${tx(C.missoes[prox].titulo)}”.`, `World ${nn} complete. The next stop is World ${np}, ${nomeMundo(mp.numero)}: “${tx(C.missoes[prox].titulo)}”.`); })() : L('Os 12 lugares do porto de Luma estão acesos. O projeto final está aberto.', 'All 12 places in Luma port are lit. The final project is open.')) : (() => {
      // o balão comenta o conteúdo da missão (o progresso do lugar já está na ficha logo acima)
      const nomes = (mi.termos || []).slice(0, 3).map(tm => tx(tm.t));
      if (!nomes.length) return L('Anotei tudo no caderno. Dá para rever quando quiser.', 'I wrote it all in the notebook. You can review it any time.');
      const lista = (ult, e) => nomes.length === 1 ? nomes[0] : `${nomes.slice(0, -1).join(', ')} ${e} ${nomes[nomes.length - 1]}`;
      return L(`Entrou no caderno: ${lista(0, 'e')}. Esses termos voltam nas próximas missões.`, `Into the notebook: ${lista(0, 'and')}. These terms come back in later missions.`);
    })();
    dizer(falaFim);
    // no celular a fala do fim vira uma linha da própria folha e o balão some (uma fala só, não duas iguais)
    base.classList.add('fala-na-folha');
    F.corpo.querySelector('.fim').append(h('p', { class: 'fim-prox' }, h('b', {}, 'Otter: '), falaFim));
    reagir('feliz');
    limpar(F.botoes).append(
      botao(t('paraEstante'), 'couro', () => { location.hash = '#/'; }),
      prox ? botao(t('proxima'), 'ouro', () => { location.hash = `#/missao/${prox}`; }) : projetoAberto ? botao(t('projeto'), 'ouro', () => { location.hash = '#/projeto'; }) : null);
    focarTitulo();
    anunciar(`${t('fimTitulo')}. ${xpGanho ? t('fimXp', { n: xpGanho }) : ''}`);
  }

  ir(passo);
}
