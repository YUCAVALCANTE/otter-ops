// Otter.ops: abertura do jogo, rotas e telas do porto de Luma (início na maquete do porto, carta do porto, mundo, caderno, selos).
// Rotas: #/  #/mundo/N  #/missao/ID  #/revisao  #/diagnostico[/N]  #/projeto  #/diario  #/conquistas  #/certificado
import { aindaFechada } from './cuidados.js';
import { t, tx, L, getLang, setLang, idiomaInicial, nomeMundo } from './i18n.js';
import { h, rico, anunciar, limpar, rodape, cliqueSeparado } from './ui.js';
import * as E from './estado.js';
import { capyVivo } from './mascote.js';
import { icone } from './icones.js';
import { ligarSons, vozLigada, vozDoBicho } from './sons.js';
import { andarNoMapa } from './caminho.js';
import { telaMissao } from './missao.js';
import { telaRevisao, itensDevidos } from './revisao.js';
import { telaDiagnostico } from './diagnostico.js';
import { telaProjeto } from './projeto.js';
import { telaCertificado } from './certificado.js';
import { calcularConquistas, selo } from './conquistas.js';
import { fecharFoco } from './foco.js';
import { situacao, mundoLiberado, feitasNoMundo, proximaMissao, totalFeitas, dominio } from './progresso.js';
import { iniciarMetricas } from './metricas.js';
import { iniciarConta, botaoConta, usuario, telaDeConsulta } from './conta.js';

const raiz = document.getElementById('app');
const topo = document.getElementById('topo');
let C = null;

// clicar no bicho, em qualquer tela: ele dá um pulinho e fala
document.addEventListener('click', e => {
  const b = e.target.closest?.('.capy-vivo, .marco-anda');
  if (!b) return;
  if (!document.documentElement.classList.contains('sem-movimento')) b.animate?.([{ transform: 'translateY(0)' }, { transform: 'translateY(-7%)' }, { transform: 'translateY(0)' }], { duration: 420, easing: 'ease-out', composite: 'add' });
  vozDoBicho();
});

const viajante = () => h('span', { class: 'marco-anda', 'aria-hidden': 'true' }, h('img', { src: 'img/otter-corpo.webp', alt: '', width: 560, height: 285 })); // quem anda pelo mapa até o mundo da vez
// ---------- ajustes visuais ----------
function aplicarAjustes() {
  const a = E.estado().ajustes;
  ligarSons(a.sons !== false, a.somBicho ?? a.sons !== false); // quem já jogava sem som continua sem som
  document.documentElement.classList.toggle('texto-maior', !!a.textoMaior);
  document.documentElement.classList.toggle('contraste', !!a.contraste);
  const reduz = a.animacoes === false || (a.animacoes == null && matchMedia('(prefers-reduced-motion: reduce)').matches);
  document.documentElement.classList.toggle('sem-movimento', reduz);
}

function abrirAjustes() {
  const voltar = document.activeElement;
  const a = E.estado().ajustes;
  const fechar = () => { dlg.close(); dlg.remove(); voltar?.focus?.(); };
  const alternar = (chave, rot, desc) => {
    const id = `aj-${chave}`;
    const c = h('input', { type: 'checkbox', id, role: 'switch', onchange: () => { if (chave === 'sons') E.ajustar('somBicho', vozLigada()); E.ajustar(chave, c.checked); aplicarAjustes(); if (chave === 'somBicho') vozDoBicho(); } });
    c.checked = chave === 'animacoes' ? !document.documentElement.classList.contains('sem-movimento') : chave === 'somBicho' ? vozLigada() : a[chave] !== false && !!a[chave];
    return h('div', { class: 'aj-linha' }, h('label', { for: id }, rot), c, desc ? h('p', { class: 'small' }, desc) : null);
  };
  let confirmar = false; const separado = cliqueSeparado();
  const apagar = h('button', { type: 'button', class: 'btn perigo', onclick: e => {
    if (!separado(e)) return;
    if (!confirmar) { confirmar = true; apagar.textContent = t('apagarQ'); return; }
    E.limparProgresso(usuario()?.id); anunciar(t('apagado')); fechar(); rota();
  } }, usuario() ? L('Apagar meu progresso neste aparelho e na conta', 'Delete my progress on this device and in the account') : t('apagar'));
  const dlg = h('dialog', { class: 'ajustes', 'aria-labelledby': 'aj-t' },
    h('div', { class: 'aj-cab' }, h('h2', { id: 'aj-t' }, t('ajustes')), h('button', { type: 'button', class: 'botao-icone', 'aria-label': t('fechar'), onclick: fechar }, '✕')),
    h('div', { class: 'aj-linha' }, h('span', { id: 'aj-idioma' }, t('idioma')),
      h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'aj-idioma' }, ['pt', 'en'].map(l => h('button', { type: 'button', 'aria-pressed': String(getLang() === l), onclick: () => { trocarIdioma(l); fechar(); } }, l === 'pt' ? 'Português' : 'English')))),
    alternar('textoMaior', t('textoMaior')), alternar('contraste', t('contraste')), alternar('animacoes', t('animacoes')), alternar('sons', L('Sons do jogo', 'Game sounds')), alternar('somBicho', L('Som do bicho', 'Animal sounds')),
    alternar('metricas', t('metricas'), t('metricasTx')), h('hr'), apagar);
  dlg.addEventListener('cancel', e => { e.preventDefault(); fechar(); });
  document.body.append(dlg);
  dlg.showModal();
}

function trocarIdioma(l) {
  setLang(l, true);
  document.title = t('titulo');
  const u = new URL(location.href); u.searchParams.delete('lang'); history.replaceState(null, '', u);
  rota();
}

// ---------- topo ----------
function montarTopo() {
  limpar(topo).append(h('div', { class: 'topo-in' },
    h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': t('voltarCf') }, h('span', { 'aria-hidden': 'true' }, '‹'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
    h('a', { class: 'marca', href: '#/' }, 'Otter', h('b', {}, '.ops')),
    h('nav', { class: 'topo-acoes', 'aria-label': L('Atalhos', 'Shortcuts') },
      h('div', { class: 'lang', role: 'group', 'aria-label': L('Idioma', 'Language') }, ['pt', 'en'].map(l => h('button', { type: 'button', lang: l, 'aria-pressed': String(getLang() === l), 'aria-label': l === 'pt' ? 'PT, Português' : 'EN, English', onclick: () => { if (getLang() !== l) trocarIdioma(l); } }, l.toUpperCase()))),
      h('button', { type: 'button', class: 'botao-icone', 'aria-label': t('ajustes'), onclick: abrirAjustes }, icone('engrenagem')),
      botaoConta())));
}

// ---------- início: a maquete do porto com a Otter, o placar, a carta do porto e a estante ----------
function telaInicio() {
  const st = E.estado();
  const prox = proximaMissao(C);
  const nv = E.nivel();
  const novo = !Object.keys(st.missoes).length;
  const proxDef = prox && C.missoes[prox];
  // a entrada é a maquete do porto: o bilhete com o título fica ao lado, a Otter no cais; a carta vem logo abaixo
  const vivo = capyVivo({ classe: 'no-tapete' });
  setTimeout(() => vivo.reagir(novo ? null : 'feliz'), 600);
  const entrada = h('section', { class: 'entrada', 'aria-labelledby': 'titulo' },
    h('picture', { class: 'entrada-cena' }, h('source', { media: '(max-width: 760px)', srcset: 'img/cena-fundo-cel.webp', width: 800, height: 1000 }),
      h('img', { src: 'img/cena-fundo.webp', width: 1600, height: 1000, alt: '', fetchpriority: 'high' })),
    vivo.el,
    h('div', { class: 'entrada-bilhete' },
      h('p', { class: 'kicker' }, L('Gestão de projetos e processos, no\u00a0porto', 'Project and process management, at the port')),
      h('h1', { id: 'titulo', tabindex: '-1' }, 'Otter', h('span', {}, '.ops')),
      h('p', { class: 'slogan' }, t('slogan')),
      h('p', { class: 'lead' }, t('lead')),
      h('p', { class: 'lead-curto' }, t('leadCurto')),
      proxDef && !novo ? h('p', { class: 'proxima-missao' }, h('span', {}, t('proximaMissao')), ' ', tx(proxDef.titulo)) : null,
      proxDef ? h('a', { class: 'btn ouro grande', href: `#/missao/${prox}` }, novo ? t('comecar') : t('continuar'))
        : C.projeto && !st.missoes[C.projeto.id]?.concluida ? h('a', { class: 'btn ouro grande', href: '#/projeto' }, t('projeto'))
          : h('a', { class: 'btn ouro grande', href: '#/certificado' }, t('certificado')),
      novo ? h('p', { class: 'small' }, t('primeiraVez'), ' ', h('a', { href: '#/diagnostico' }, t('jaSei'))) : null));
  const meta = st.meta?.porSemana || 0;
  const nivelFrac = nv.prox ? Math.max(0, Math.min(1, ((st.xp || 0) - nv.atual) / (nv.prox - nv.atual))) : 1;
  const nivelBarra = h('i');
  nivelBarra.style.width = `${(nivelFrac * 100).toFixed(0)}%`;
  if (nivelFrac <= 0) nivelBarra.classList.add('vazia'); // pelo CSSOM: a CSP não deixa atributo style
  // a caderneta: na página da esquerda os números; na da direita a semana, com um selo carimbado em cada dia de estudo
  const hj = E.hoje(), ini = E.inicioDaSemana(hj), estudados = new Set(st.dias || []);
  const SEM = getLang() === 'pt' ? ['seg', 'ter', 'qua', 'qui', 'sex', 'sáb', 'dom'] : ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  const semana = h('ol', { class: 'semana', 'aria-label': L(`Esta semana: ${E.diasNaSemana()} dia(s) de estudo`, `This week: ${E.diasNaSemana()} study day(s)`) },
    SEM.map((nome, i) => h('li', { class: `${estudados.has(ini + i) ? 'feito' : ''}${ini + i === hj ? ' hoje' : ''}`, 'aria-hidden': 'true' },
      h('span', { class: 'dia-casa' }, estudados.has(ini + i) ? h('img', { src: 'img/selo-dia.webp', alt: '', width: 64, height: 64 }) : null), h('span', { class: 'dia-nome' }, nome))));
  const placar = h('section', { class: 'placar caderneta', 'aria-label': L('Seu placar', 'Your score') },
    h('div', { class: 'cad-pag cad-esq' },
    h('dl', {},
      h('div', {}, h('dt', {}, t('xp')), h('dd', {}, String(st.xp || 0))),
      h('div', {}, h('dt', {}, t('nivel')), h('dd', {}, `${nv.n}`, h('small', {}, t(`nivelNome${nv.n}`)))),
      h('div', {}, h('dt', {}, t('sequencia')), h('dd', {}, String(E.sequencia())))),
    h('div', { class: 'regua-bloco' },
      h('p', { class: 'regua-rot', id: 'regua-rot' }, nv.prox ? L(`${(st.xp || 0) - nv.atual}/${nv.prox - nv.atual} XP · faltam ${nv.prox - (st.xp || 0)} para o nível ${nv.n + 1}`, `${(st.xp || 0) - nv.atual}/${nv.prox - nv.atual} XP · ${nv.prox - (st.xp || 0)} to level ${nv.n + 1}`) : L('Nível máximo', 'Top level')),
      h('div', { class: 'regua-nivel', role: 'progressbar', 'aria-labelledby': 'regua-rot', 'aria-valuemin': '0', 'aria-valuemax': '100', 'aria-valuenow': String(Math.round(nivelFrac * 100)) }, nivelBarra)),
    ),
    h('div', { class: 'cad-pag cad-dir' },
      h('p', { class: 'cad-tit' }, L('Esta semana', 'This week')), semana,
    totalFeitas(C) === 0 ? h('p', { class: 'small meta-depois' }, L('Depois da primeira missão, você pode escolher uma meta de dias por semana.', 'After your first mission, you can pick a weekly goal.')) :
    h('div', { class: 'meta' }, h('span', { id: 'meta-rot' }, L('Meta da semana: quantos dias você quer estudar?', 'Weekly goal: how many days do you want to study?')),
      h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'meta-rot' }, [2, 3, 5].map(n => h('button', { type: 'button', 'aria-pressed': String(meta === n), onclick: () => { E.definirMeta(meta === n ? 0 : n); rota(); } }, L(`${n} dias`, `${n} days`)))),
      h('p', { class: 'small' }, meta ? t('metaDias', { a: Math.min(E.diasNaSemana(), meta), b: meta }) : L('Nenhuma meta escolhida ainda.', 'No goal chosen yet.')))));
  const dev = itensDevidos(C).length;
  const conq = calcularConquistas(C, st);
  // a estante do escritório do porto: lombadas de caderno, cada uma um atalho
  const pasta = (href, ic, rot, sub) => h('li', {}, h('a', { class: 'pasta', href }, h('span', { class: 'pasta-obj' }, h('img', { src: `img/obj-${ic}.webp`, alt: '', width: '320', height: '320', loading: 'lazy', decoding: 'async' })), h('span', { class: 'pasta-tx' }, h('b', {}, rot), h('small', {}, sub))));
  const arquivo = h('nav', { class: 'arquivo', 'aria-label': t('gavetas') }, h('img', { class: 'arquivo-iara', src: 'img/iara-corpo.webp', alt: '', width: 420, height: 405, loading: 'lazy' }), h('ul', {},
    pasta('#/revisao', 'revisao', t('revisao'), dev ? t('revisaoTx', { n: dev }) : t('revisaoNada')),
    pasta('#/diario', 'caderno', t('diario'), t('diarioTx', { n: totalFeitas(C) })),
    pasta('#/conquistas', 'selos', t('conquistas'), t('conquistasTx', { a: conq.filter(c => c.ganha).length, b: conq.length })),
    pasta('#/diagnostico', 'teste', t('jaSei'), t('jaSeiTx')),
    pasta('#/certificado', 'certificado', t('certificado'), t('certificadoTx', { a: totalFeitas(C), b: C.ordem.length }))));
  // antes da primeira missão, números zerados não ajudam: a caderneta vira uma linha e o mapa vem logo depois da capa
  const placarNovo = h('p', { class: 'placar-novo' }, h('img', { src: 'img/selo-dia.webp', alt: '', width: 64, height: 64 }),
    h('b', {}, `${t('nivel')} ${nv.n} · ${t(`nivelNome${nv.n}`)}`), ' ', L('Sua caderneta ganha selos a cada dia de estudo.', 'Your notebook gets a stamp for each study day.'));
  limpar(raiz).append(h('div', { class: 'casa' }, entrada, mapaPorto(), totalFeitas(C) === 0 ? placarNovo : placar, arquivo, rodape()));
  const vez = proximaMissao(C);
  andarNoMapa(raiz.querySelector('.marco-anda'), [...raiz.querySelectorAll('[data-mundo]')].map(el => ({ id: el.dataset.mundo, el })), String(vez ? C.missoes[vez].mundo : ''));
}

// ---------- a carta do porto de Luma: cada mundo é um lugar do cais, ligado ao próximo pela rota ----------
// posições em % da pintura (ferramentas/arte/mapa.py, posicoes()): computador 1600 × 1648, celular 800 × 1648.
// Quatro faixas de terra, uma por parte, com os lugares na ordem de leitura; entre as faixas a rota vai de barca.
const LUGARES = {
  pc: [[27, 15.9], [56, 15.9], [85, 15.9], [27, 41.5], [56, 41.5], [85, 41.5], [27, 67.11], [56, 67.11], [85, 67.11], [27, 92.72], [56, 92.72], [85, 92.72]],
  cel: [[18, 15.9], [50, 15.9], [82, 15.9], [18, 41.5], [50, 41.5], [82, 41.5], [18, 67.11], [50, 67.11], [82, 67.11], [18, 92.72], [50, 92.72], [82, 92.72]],
};

function mapaPorto() {
  const projetoFeito = C.projeto && E.estado().missoes[C.projeto.id]?.concluida;
  const tudo = totalFeitas(C) >= C.ordem.length;
  const prox = proximaMissao(C);
  const lugares = C.mundos.map((m, i) => {
    const lib = mundoLiberado(C, m);
    const f = feitasNoMundo(m), n = m.missoes.length;
    const estado = !lib ? 'fechado' : f === n ? 'aceso' : prox && m.missoes.includes(prox) ? 'agora' : 'aberto';
    const li = h('li', { class: `lugar ${estado}`, 'data-mundo': m.numero });
    const [x, y] = LUGARES.pc[i], [xc, yc] = LUGARES.cel[i];
    for (const [k, v] of Object.entries({ '--x': `${x}%`, '--y': `${y}%`, '--xc': `${xc}%`, '--yc': `${yc}%` })) li.style.setProperty(k, v);
    const oculto = lib ? t('missoesDe', { a: f, b: n }) : t('travado', { n: String(m.numero - 1).padStart(2, '0') });
    const corpo = [
      h('span', { class: 'lg-placa' }, h('span', { class: 'lg-n', 'aria-hidden': 'true' }, String(m.numero).padStart(2, '0')), h('span', { class: 'lg-nome' }, nomeMundo(m.numero)),
        // fechado: um cadeado de papel na placa (o lugar abre quando o anterior acende)
        lib ? null : h('img', { class: 'lg-cadeado', src: 'img/ic-cadeado.webp', alt: '', width: 96, height: 96 })),
      h('span', { class: 'lg-bolinhas', 'aria-hidden': 'true' }, m.missoes.map((_, k) => h('i', { class: k < f ? 'cheia' : '' }))),
      estado === 'agora' ? h('span', { class: 'lg-aqui', 'aria-hidden': 'true' }, L('você está aqui', 'you are here')) : null,
      h('span', { class: 'visualmente-oculto' }, `${i % 3 === 0 ? `${t('ato', { n: m.ato })}, ${tx(C.atos[m.ato - 1].nome)}. ` : ''}${t('mundo', { n: String(m.numero).padStart(2, '0') })}: ${tx(m.tema)}. ${oculto}`)];
    if (estado === 'agora') li.append(viajante());
    li.append(lib ? h('a', { href: `#/mundo/${m.numero}` }, corpo) : h('span', { class: 'lg-in', 'aria-disabled': 'true' }, corpo));
    return li;
  });
  const partes = C.atos.map((a, k) => h('li', { class: `parte parte-${k + 1}` }, h('b', {}, t('ato', { n: k + 1 })), ' ', tx(a.nome)));
  // o projeto final é a inauguração do cais novo: aparece embaixo da carta, com a rota que sai do lugar 12
  const faltam = C.ordem.length - totalFeitas(C);
  const projeto = C.projeto ? h('div', { class: `feira${tudo ? '' : ' travado'}${projetoFeito ? ' completo' : ''}` },
    h('img', { class: 'feira-fig', src: 'img/davi-feliz.webp', alt: '', width: 300, height: 281 }),
    h('div', { class: 'feira-tx' },
      h('p', { class: 'kicker' }, t('projeto')), h('p', { class: 'feira-tit' }, tx(C.projeto.titulo)),
      h('p', { class: 'small' }, tudo ? L('Os 12 lugares estão acesos: o cais novo já pode ser inaugurado.', 'All 12 places are lit: the new pier can now open.')
        : L(`Abre quando as ${C.ordem.length} missões estiverem concluídas. Faltam ${faltam}.`, `Opens when all ${C.ordem.length} missions are complete. ${faltam} to go.`))),
    tudo ? h('a', { class: 'btn ouro', href: '#/projeto' }, projetoFeito ? t('jogarDeNovo') : t('comecarMissao'))
      : h('a', { class: 'link-seta', href: '#/projeto' }, L('Ver o que vem', 'See what\'s coming'), h('span', { 'aria-hidden': 'true' }, ' →'))) : null;
  return h('section', { class: 'mapa-sec', 'aria-labelledby': 'mapa-t' },
    h('h2', { id: 'mapa-t' }, t('estante')), h('p', { class: 'sub' }, t('estanteTx')), h('p', { class: 'sub-curto' }, t('estanteCurto')),
    h('div', { class: 'mapa' },
      h('ol', { class: 'partes', 'aria-hidden': 'true' }, partes),
      h('picture', {}, h('source', { media: '(max-width: 760px)', srcset: 'img/mapa-porto-cel.webp', width: 800, height: 1648 }),
        h('img', { class: 'mapa-fundo', src: 'img/mapa-porto.webp', width: 1600, height: 1648, alt: L('Carta náutica da baía de Luma montada em papel: quatro faixas de cais, uma por parte, com três lugares cada, na ordem de leitura, ligados por uma rota de barbante; entre uma faixa e a outra a rota atravessa o canal de barca.', 'Nautical chart of Luma bay built in paper: four strips of quay, one per part, with three places each in reading order, linked by a string route; between strips the route crosses the channel by ferry.') })),
      h('ol', { class: 'mapa-lugares' }, lugares)),
    projeto);
}

// ---------- um mundo: o lugar do porto, com as três missões ----------
function telaMundo(n) {
  const m = C.mundos[n - 1];
  if (!m || !mundoLiberado(C, m)) { if (m) aindaFechada(); location.replace('#/'); return; }
  const ato = C.atos[m.ato - 1];
  limpar(raiz).append(h('div', { class: 'volume' },
    h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('div', { class: 'mundo-aberto' },
      // o lugar pintado por dentro, com quem conduz o mundo; o bilhete com o nome fica preso por cima, como na entrada
      h('section', { class: 'mundo-cena' },
        h('img', { class: 'mundo-lugar', src: `img/lugar-${String(m.numero).padStart(2, '0')}.webp`, alt: '', width: 1200, height: 480 }),
        (() => { const q = C.missoes[m.missoes[0]].quem || 'otter'; const [w, ht] = { otter: [560, 285], davi: [300, 281], iara: [420, 307] }[q] || [560, 285];
          return h('img', { class: `mundo-fig ${q}`, src: `img/${q}-corpo.webp`, alt: '', width: w, height: ht }); })(),
        h('div', { class: 'mundo-bilhete' },
          h('p', { class: 'kicker' }, `${t('ato', { n: m.ato })} · ${tx(ato.nome)} · ${t('mundo', { n: String(m.numero).padStart(2, '0') })}`),
          h('h1', { tabindex: '-1' }, nomeMundo(m.numero), h('small', {}, tx(m.tema))),
          (() => { const ld = rico(m.missao, 'p', { class: 'lead' }); ld.prepend(h('b', {}, L('Objetivo: ', 'Goal: '))); return ld; })())),
      // as três missões são placas de madeira fincadas na trilha; a fechada mostra um cadeado e o que a abre
      h('section', { class: 'mundo-missoes', 'aria-labelledby': 'sum-t' },
        h('h2', { id: 'sum-t', class: 'trilha-tit' }, L('A trilha deste lugar', 'This place\'s trail')),
        h('ol', { class: 'sumario' }, m.missoes.map((id, i) => {
          const mi = C.missoes[id], sit = situacao(C, id);
          const d = dominio(C, id);
          return h('li', { class: `cap ${sit}` },
            h('span', { class: 'cap-n', 'aria-hidden': 'true' }, String(i + 1)),
            h('div', { class: 'cap-tx' },
              h('p', { class: 'cap-tit' }, tx(mi.titulo), mi.desafio ? h('span', { class: 'tag' }, t('desafioAto')) : null),
              h('p', { class: 'cap-sit' }, sit === 'travada' ? L('Fechada', 'Locked') : t(sit),
                d ? h('span', { class: `cap-dom d${d}` }, ' · ', t(`nivel${d}`)) : null)),
            sit === 'travada' ? h('span', { class: 'cap-trava' }, h('img', { src: 'img/ic-cadeado.webp', alt: '', width: 96, height: 96 }), L('Abre depois da anterior', 'Opens after the previous one'))
              : h('a', { class: `btn ${sit === 'concluida' ? 'couro' : 'ouro'} mini`, href: `#/missao/${id}`, 'aria-label': `${t(sit === 'concluida' ? 'jogarDeNovo' : sit === 'emAndamento' ? 'retomar' : 'jogar')}: ${tx(mi.titulo)}` },
                t(sit === 'concluida' ? 'jogarDeNovo' : sit === 'emAndamento' ? 'retomar' : 'jogar')));
        }))),
      h('section', { class: 'mundo-sabe folha' }, h('h2', {}, t('vaiSaber')), rico(m.sabe))),
    rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- caderno: as dicas das missões concluídas, uma página por mundo ----------
function telaDiario() {
  const feitas = C.ordem.filter(id => E.estado().missoes[id]?.concluida);
  limpar(raiz).append(h('div', { class: 'volume' },
    h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('article', { class: 'diario' }, h('h1', { tabindex: '-1' }, t('diario')),
      h('p', { class: 'sub' }, L('Cada missão concluída deixa a sua dica anotada aqui, para consultar quando precisar.', 'Each mission you complete leaves its tip written here, to look up whenever you need.')),
      // o caderno aberto, como a caderneta dos selos: cada mundo é um trecho da página, com a vinheta do lugar e as dicas
      // escritas embaixo (nada de sanfona para abrir). No computador são duas páginas; no celular, uma página com a lombada.
      feitas.length ? (() => {
        const mundos = C.mundos.filter(m => m.missoes.some(id => feitas.includes(id)));
        const trecho = (m, ids, cont) => { const nn = String(m.numero).padStart(2, '0');
          return h('section', { class: cont ? 'cad-cont' : 'cad-trecho', 'aria-labelledby': cont ? null : `cad-${nn}`, 'aria-label': cont ? `${nn} · ${nomeMundo(m.numero)}` : null },
            h(cont ? 'p' : 'h2', { id: cont ? null : `cad-${nn}`, class: 'cad-trecho-tit', 'aria-hidden': cont ? 'true' : null }, h('img', { class: 'dica-vinheta', src: `img/mundo-${nn}.webp`, alt: '', width: 64, height: 64 }),
              h('span', {}, h('b', {}, `${nn} · ${nomeMundo(m.numero)}`), h('small', {}, tx(m.tema)))),
            h('ul', { class: 'cad-dicas' }, ids.map(id => h('li', {}, h('b', {}, tx(C.missoes[id].titulo)), rico(C.missoes[id].regra, 'span'))))); };
        // as duas páginas ficam equilibradas: a quebra cai entre duas dicas (um mundo pode continuar na página da direita,
        // com o título repetido), contando o título de cada trecho e a nota da Otter no pé da página da direita
        const notaOtter = () => h('figure', { class: 'cad-otter', 'aria-hidden': 'true' }, h('img', { src: 'img/otter-pensa.webp', alt: '', width: 560, height: 285 }),
          h('figcaption', {}, L('Antes do desafio de cada parte, eu releio as dicas dela. Funciona.', 'Before each part\'s challenge, I reread its tips. It works.')));
        // no celular o caderno não vira uma tira comprida: uma página só, cada mundo numa aba de papel que abre e fecha
        // (o último mundo feito já vem aberto) e a Otter com a nota no alto da página
        if (matchMedia('(max-width: 860px)').matches) {
          return h('div', { class: 'caderneta caderno-dicas cad-uma' }, h('div', { class: 'cad-folha' }, notaOtter(),
            mundos.map((m, k) => { const nn = String(m.numero).padStart(2, '0');
              return h('details', { class: 'cad-aba', open: k === mundos.length - 1 ? '' : null },
                h('summary', { class: 'cad-trecho-tit' }, h('img', { class: 'dica-vinheta', src: `img/mundo-${nn}.webp`, alt: '', width: 64, height: 64 }),
                  h('span', {}, h('b', {}, `${nn} · ${nomeMundo(m.numero)}`), h('small', {}, tx(m.tema)))),
                h('ul', { class: 'cad-dicas' }, m.missoes.filter(id => feitas.includes(id)).map(id => h('li', {}, h('b', {}, tx(C.missoes[id].titulo)), rico(C.missoes[id].regra, 'span'))))); })));
        }
        const itens = mundos.flatMap(m => m.missoes.filter(id => feitas.includes(id)).map(id => ({ m, id })));
        const peso = (lista, comOtter) => lista.reduce((s, it, k) => s + 1 + (k === 0 || lista[k - 1].m !== it.m ? .7 : 0), 0) + (comOtter ? 2.2 : 0);
        let corte = 0, melhor = Infinity;
        for (let k = 0; k <= itens.length; k++) { const d = Math.abs(peso(itens.slice(0, k)) - peso(itens.slice(k), true)); if (d < melhor) { melhor = d; corte = k; } }
        const pagina = (lista, continua) => { const out = []; lista.forEach((it, k) => { if (k === 0 || lista[k - 1].m !== it.m) out.push({ m: it.m, ids: [], cont: k === 0 && continua }); out[out.length - 1].ids.push(it.id); }); return out.map(g => trecho(g.m, g.ids, g.cont)); };
        const esq = itens.slice(0, corte), dir = itens.slice(corte);
        return h('div', { class: 'caderneta caderno-dicas' },
          h('div', { class: 'cad-folha' }, pagina(esq, false)),
          h('div', { class: 'cad-folha' }, pagina(dir, esq.length > 0 && dir.length > 0 && esq[esq.length - 1].m === dir[0].m),
            // a Otter tem um motivo para estar aqui: lembra de reler as dicas da parte antes do desafio
            notaOtter()));
      })()
        : h('div', { class: 'vazio folha' }, h('img', { src: 'img/otter-pensa.webp', alt: '', width: 560, height: 285 }),
          h('p', {}, L('O caderno ainda está em branco. Cada missão concluída deixa aqui a sua dica.', 'The notebook is still blank. Each mission you complete leaves its tip here.')))),
    rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- selos: pintados no papel; ganham cor quando você conquista ----------
function telaConquistas() {
  const lista = calcularConquistas(C, E.estado());
  const n = lista.filter(c => c.ganha).length;
  limpar(raiz).append(h('div', { class: 'volume' },
    h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('article', { class: 'selos-pag' },
      h('div', { class: 'selos-cab' },
        h('div', {}, h('h1', { tabindex: '-1' }, t('conquistas')),
          h('p', { class: 'sub' }, L('Selos por coisas que o jogo consegue ver você fazer. Não liberam nada: só marcam o papel.', 'Badges for things the game can see you do. They unlock nothing: they just mark the paper.'))),
        h('p', { class: 'selos-conta' }, h('b', {}, `${n}/${lista.length}`), h('span', {}, L('selos ganhos', 'badges earned')))),
      // a caderneta aberta: cada selo ganho é um carimbo meio torto na página; o que falta é só o contorno a lápis
      (() => {
        const item = c => h('li', { class: `cad-selo${c.ganha ? ' ganho' : ' falta'}` },
          h('span', { class: 'cad-carimbo' }, selo(c, c.ganha)),
          h('span', { class: 'cad-tx' }, h('b', { class: 'selo-nome' }, L(c.nome.pt, c.nome.en)), h('small', {}, L(c.desc.pt, c.desc.en)),
            h('small', { class: 'selo-prog' }, c.ganha ? L('Ganho', 'Earned') : L(`Até agora: ${c.a} de ${c.b}`, `So far: ${c.a} of ${c.b}`))));
        const meio = Math.ceil(lista.length / 2);
        return h('div', { class: 'caderneta' },
          h('ul', { class: 'cad-folha' }, lista.slice(0, meio).map(item)),
          h('ul', { class: 'cad-folha' }, lista.slice(meio).map(item)));
      })()),
    rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- roteador ----------
function rota() {
  if (!C) return;
  document.querySelectorAll('dialog[open]').forEach(d => { if (!d.classList.contains('ajustes')) return; });
  const [, tela, arg] = (location.hash || '#/').replace(/^#/, '').split('/');
  fecharFoco();
  montarTopo();
  document.title = t('titulo');
  if (tela === 'missao') telaMissao(C, raiz, arg);
  else if (tela === 'mundo') telaMundo(+arg);
  else if (tela === 'revisao') telaRevisao(C, raiz);
  else if (tela === 'diagnostico') telaDiagnostico(C, raiz, arg ? +arg : null);
  else if (tela === 'projeto') telaProjeto(C, raiz);
  else if (tela === 'diario') telaDiario();
  else if (tela === 'conquistas') telaConquistas();
  else if (tela === 'certificado') { limpar(raiz); telaCertificado(C, raiz); raiz.querySelector('h1')?.focus(); }
  else { telaInicio(); if (rota.vezes++) raiz.querySelector('h1')?.focus(); else scrollTo(0, 0); }
}
rota.vezes = 0;

async function iniciar() {
  E.carregar();
  setLang(idiomaInicial(), true); // guarda o idioma resolvido: a 404 e os outros jogos da Code Fauna abrem no mesmo
  aplicarAjustes();
  matchMedia('(prefers-reduced-motion: reduce)').addEventListener?.('change', aplicarAjustes);
  try {
    const r = await fetch('conteudo/jogo.json?v=1');
    C = await r.json();
  } catch {
    limpar(raiz).append(h('p', { class: 'erro-carga' }, t('erroCarregar')));
    return;
  }
  addEventListener('hashchange', rota);
  iniciarMetricas();
  rota();
  if (!E.armazenamentoOk()) anunciar(t('semArmazenamento'));
  const aoMudarConta = () => { if (!document.body.classList.contains('em-foco')) rota(); else montarTopo(); };
  // Chegou progresso da conta ou de outra aba: a tela não é refeita por baixo de quem está respondendo, escrevendo ou navegando nela.
  let quem = usuario()?.id;
  const semAtrapalhar = () => {
    const trocou = quem !== usuario()?.id, foco = document.activeElement, campos = 'input, textarea, select, [contenteditable="true"]';
    quem = usuario()?.id;
    const ocupada = raiz.contains(foco) && (trocou ? foco.matches(campos) : foco !== raiz && !foco.matches('h1'));
    if (ocupada || (!trocou && (!telaDeConsulta() || raiz.querySelector('input[type="text"], textarea, [contenteditable="true"]')))) { montarTopo(); return; }
    const y = scrollY; aoMudarConta(); if (!trocou) scrollTo(0, y);
  };
  E.quandoVierDeFora(() => { aplicarAjustes(); semAtrapalhar(); });
  iniciarConta(semAtrapalhar);
}
iniciar();
