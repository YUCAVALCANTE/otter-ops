// Otter.ops: o laboratório. Desenha cada aparelho de gestão a partir do estado (lab-modelos.js), dispara as ações
// e mostra as metas da missão se cumprindo ao vivo. Tudo funciona com mouse, toque e só teclado: nada depende de
// arrastar (pegar um cartão é tocar nele e depois tocar em "Pôr aqui", ou escolher o destino numa lista).
// Os gráficos são SVG desenhados aqui, sempre com uma tabela dos mesmos números ao lado (para leitor de tela e para quem
// prefere ler os números). A página tem CSP sem estilo em linha: posições e giros vão por el.style.setProperty.
import { tx, L, praToque, ehToque } from './i18n.js';
import { h, s, rico, anunciar } from './ui.js';
import * as M from './lab-modelos.js';

let serie = 0;
const nid = p => `${p}-${++serie}`;
// botão de papelão. Quando há um rótulo mais longo que o texto visível, ele vai como continuação escondida do próprio texto
// (o nome acessível sempre começa pelo que está escrito no botão)
const btn = (rot, fn, attrs = {}) => {
  const { class: cls = '', 'aria-label': rotulo, ...resto } = attrs;
  const vis = typeof rot === 'string' ? rot : '';
  const extra = rotulo && vis ? h('span', { class: 'visualmente-oculto' }, rotulo.startsWith(vis) ? rotulo.slice(vis.length) : ` · ${rotulo}`) : null;
  return h('button', { type: 'button', class: `lab-btn ${cls}`, onclick: fn, 'aria-label': extra ? null : rotulo, ...resto }, rot, extra);
};
const estreito = () => matchMedia('(max-width: 600px)').matches;
const estilo = (el, props) => { for (const [k, v] of Object.entries(props)) el.style.setProperty(k, v); return el; };
// cada cartão de papel tem um giro pequeno e fixo (sai do id, para não pular a cada redesenho)
const giro = id => { let n = 0; for (const c of String(id)) n = (n * 31 + c.charCodeAt(0)) % 997; return `${((n % 7) - 3) * 0.45}deg`; };
const papel = (id, attrs, ...filhos) => estilo(h(attrs.tag || 'div', { ...attrs, tag: null, class: `lab-cartao ${attrs.class || ''}` }, ...filhos), { '--giro': giro(id) });

// números no jeito de cada idioma
const loc = () => L('pt-BR', 'en');
const fmt = (v, casas = 1) => (typeof v === 'number' && isFinite(v) ? v.toLocaleString(loc(), { maximumFractionDigits: casas, minimumFractionDigits: 0 }) : '—');
const fmtFixo = (v, casas = 2) => (typeof v === 'number' && isFinite(v) ? v.toLocaleString(loc(), { maximumFractionDigits: casas, minimumFractionDigits: casas }) : '—');
// "R$" nunca fica numa linha e o valor na outra (espaço inseparável)
const rs = v => (typeof v === 'number' && isFinite(v) ? `${v < 0 ? '−' : ''}R$\u00a0${Math.abs(Math.round(v)).toLocaleString(loc())}` : '—');
const pct = (v, casas = 0) => (typeof v === 'number' && isFinite(v) ? `${(v * 100).toLocaleString(loc(), { maximumFractionDigits: casas })}%` : '—');
// número digitado: em português "1.250,5"; em inglês "1,250.5" (e "1.142" é um vírgula cento e quarenta e dois)
const lerNum = s0 => {
  if (L('pt', 'en') === 'pt') return M.lerNumero(s0);
  let t = String(s0 ?? '').trim().replace(/\s|R\$|%/g, '').replace('−', '-');
  if (!t) return NaN;
  t = /,/.test(t) && /\./.test(t) ? t.replace(/,/g, '') : /,\d{3}(\D|$)/.test(t) ? t.replace(/,/g, '') : t.replace(',', '.');
  return parseFloat(t);
};
const un = (e, padrao) => tx(e.unidade) || padrao;

// as opções do laboratório: permite (botões), mostrar (painéis extras), ajuda (texto)
const pode = (ex, acao) => !ex.permite || ex.permite.includes(acao);
const usaMeta = (ex, ...nomes) => (ex.metas || []).some(m => nomes.includes(m.c[0]));
const mostra = (ex, k, ...metasQuePedem) => (ex.mostrar || []).includes(k) || usaMeta(ex, ...metasQuePedem);

// painel de números: etiquetas de papel com o valor grande e o nome embaixo
// Número que ainda não existe não vira um "—" solto: fica escrito "ainda não" (ou o texto do aparelho) a lápis.
// Com { cls: 'lousa' } o painel é a lousa do porto, com os números a giz.
const numeros = (titulo, itens, { cls = '', vazio } = {}) => h('section', { class: `lab-numeros ${cls}`, 'aria-label': titulo },
  h('h3', { class: 'lab-numeros-tit' }, titulo),
  h('dl', {}, itens.filter(Boolean).map(([rot, val, c]) => { const nada = val == null || val === '—';
    return h('div', { class: `lab-num ${c || ''}${nada ? ' sem-valor' : ''}` }, h('dt', {}, rot), h('dd', {}, nada ? (vazio || L('ainda não', 'not yet')) : val)); })));
// tabela com os números do gráfico (alternativa textual), recolhida para não pesar a tela
const tabelaAlt = (legenda, colunas, linhas, aberta = false) => h('details', { class: 'lab-tab-alt', open: aberta || null },
  h('summary', {}, L('Ver os números em tabela', 'See the numbers as a table')),
  h('div', { class: 'lab-tab-rolagem', tabindex: '0', role: 'region', 'aria-label': legenda },
    h('table', {}, h('caption', { class: 'visualmente-oculto' }, legenda), h('thead', {}, h('tr', {}, colunas.map(c => h('th', { scope: 'col' }, c)))),
      h('tbody', {}, linhas.map(l => h('tr', {}, l.map((c, k) => (k ? h('td', {}, c) : h('th', { scope: 'row' }, c)))))))));
// traço à mão: a linha é refeita em pedacinhos de ~16 px com um desvio pequeno e fixo (sai da posição, não do acaso),
// como nanquim passado com régua torta. Os vértices (os pontos dos dados) ficam exatamente no lugar.
const ruido = (i, k) => { const v = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return v - Math.floor(v) - 0.5; };
function tracoMao(pts, amp = 0.85) {
  const out = [pts[0]];
  for (let i = 1; i < pts.length; i++) {
    const [ax, ay] = pts[i - 1], [bx, by] = pts[i], len = Math.hypot(bx - ax, by - ay) || 1, n = Math.max(1, Math.round(len / 16));
    const nx = -(by - ay) / len, ny = (bx - ax) / len;
    for (let k = 1; k <= n; k++) { const f = k / n, o = k === n ? 0 : ruido(Math.round(ax + bx * f), Math.round(ay + by * f) + k) * 2 * amp; out.push([ax + (bx - ax) * f + nx * o, ay + (by - ay) * f + ny * o]); }
  }
  return out.map(([x0, y0], i) => `${i ? 'L' : 'M'}${x0.toFixed(1)},${y0.toFixed(1)}`).join(' ');
}
const A_MAO = /(^|\s)(ctl-|pn-|fila-curva|sim-|par-acum|par-80|lin-demanda|lin-ritmo|rec-cap)/;
// Item 13: o texto dos eixos tem tamanho fixo NA TELA (14 px no computador, 13 px no celular), por mais que o gráfico
// encolha ou estique com a viewBox. O CSS divide o tamanho pela escala do desenho (--esc-svg), medida aqui.
// No celular a largura do desenho acompanha a da tela, para a escala ficar perto de 1 e o resto do gráfico respirar.
const fsEixo = () => (estreito() ? 13 : 14);
// largura de um texto de eixo (fonte dos títulos, peso 800), para abrir a margem que ele pede
// no computador o desenho pode encolher até ~3/4 da viewBox (e o texto cresce na mesma proporção dentro dela)
const fsDesenho = () => (estreito() ? fsEixo() : fsEixo() / 0.75);
let tela0 = null;
const medeTx = (t, fs, peso = 800, fonte = '--titulo') => { try { tela0 = tela0 || document.createElement('canvas').getContext('2d'); tela0.font = `${peso} ${fs}px ${getComputedStyle(document.body).getPropertyValue(fonte).trim() || 'sans-serif'}`; return tela0.measureText(String(t)).width; } catch { return String(t).length * fs * 0.62; } };
const largSvg = (larga, folga = 96) => (estreito() ? Math.round(Math.max(210, Math.min(340, (window.innerWidth || 390) - folga))) : larga);
const medirSvg = svg => { const w = svg.getBoundingClientRect().width, vb = svg.viewBox?.baseVal; if (w && vb?.width) svg.style.setProperty('--esc-svg', (w / vb.width).toFixed(3)); };
let obsSvg = null;
const svgFig = (rotulo, w, hh, ...filhos) => {
  const svg = s('svg', { viewBox: `0 0 ${w} ${hh}`, class: 'lab-svg', role: 'img', 'aria-label': rotulo, preserveAspectRatio: 'xMidYMid meet' }, s('title', {}, rotulo), ...filhos);
  if (typeof ResizeObserver !== 'undefined') {
    obsSvg = obsSvg || new ResizeObserver(es => { for (const e0 of es) { if (!e0.target.isConnected) obsSvg.unobserve(e0.target); else medirSvg(e0.target); } });
    obsSvg.observe(svg);
  }
  // linhas e curvas dos dados viram traço à mão (a grade pontilhada fica reta, ao fundo)
  for (const el of svg.querySelectorAll('line, polyline')) {
    const cls = el.getAttribute('class') || '';
    if (!A_MAO.test(cls)) continue;
    const pts = el.tagName === 'line' ? [[+el.getAttribute('x1'), +el.getAttribute('y1')], [+el.getAttribute('x2'), +el.getAttribute('y2')]]
      : (el.getAttribute('points') || '').trim().split(/\s+/).map(p0 => p0.split(',').map(Number));
    if (pts.length < 2 || pts.some(p0 => p0.some(v => !isFinite(v)))) continue;
    el.replaceWith(s('path', { d: tracoMao(pts), class: cls }));
  }
  return svg;
};
const esc = (v, a, b, c, d) => (b === a ? c : c + ((v - a) / (b - a)) * (d - c));
// Item 17 (rodada 5): as marcas dos eixos caem em "passos bonitos" (1, 2 ou 5 × 10^n). O eixo começa e termina num
// múltiplo do passo, e fica com o menor passo que cabe em até maxInt intervalos (nada de 29/42/55/68).
function marcasBonitas(min, max, { maxInt = 5, inteiro = false } = {}) {
  if (!(max > min)) max = min + 1;
  for (let p = 10 ** Math.floor(Math.log10((max - min) / maxInt)); ; p *= 10) for (const f of [1, 2, 5]) {
    const passo = f * p;
    if (inteiro && passo < 1) continue;
    const a = Math.floor(min / passo + 1e-9) * passo, b = Math.ceil(max / passo - 1e-9) * passo, n = Math.round((b - a) / passo);
    if (n <= maxInt) return { min: a, max: b, passo, casas: Math.max(0, -Math.floor(Math.log10(passo) + 1e-9)), marcas: Array.from({ length: n + 1 }, (_, k) => +(a + k * passo).toFixed(10)) };
  }
}
// marcas de um eixo de contagem (pontos, dias): o 1 e os múltiplos de um passo bonito
const passoContagem = (n, quantas) => { const b = marcasBonitas(0, Math.max(1, n), { maxInt: quantas, inteiro: true }); return b.passo; };
// ---------- o material dos gráficos ----------
// Um SVG escondido, uma vez por página, guarda o que todos os gráficos usam: o recorte de papel (borda levemente
// irregular com feTurbulence + feDisplacementMap e a sombra de papel colado) e as texturas de papel (as mesmas de
// jogo.css) para pintar barras e áreas. O traço de nanquim das linhas é geométrico (tracoMao), sem filtro.
function garantirDefs() {
  if (typeof document === 'undefined' || document.getElementById('lab-defs')) return;
  const tex = (id, cor, img, tam = 320) => s('pattern', { id, patternUnits: 'userSpaceOnUse', width: tam, height: tam },
    s('rect', { width: tam, height: tam, fill: cor }), s('image', { href: img, width: tam, height: tam, preserveAspectRatio: 'none' }));
  const regiao = { filterUnits: 'userSpaceOnUse', x: -200, y: -200, width: 4000, height: 4000 };
  document.body.append(s('svg', { id: 'lab-defs', class: 'lab-defs', width: 0, height: 0, 'aria-hidden': 'true', focusable: 'false' }, s('defs', {},
    s('filter', { id: 'lab-recorte', ...regiao }, s('feTurbulence', { type: 'fractalNoise', baseFrequency: '0.045', numOctaves: 2, seed: 4, result: 'ruido' }),
      s('feDisplacementMap', { in: 'SourceGraphic', in2: 'ruido', scale: 1.8, xChannelSelector: 'R', yChannelSelector: 'G', result: 'papel' }),
      s('feDropShadow', { in: 'papel', dx: 1.2, dy: 2, stdDeviation: 0.9, 'flood-color': '#17202e', 'flood-opacity': 0.4 })),
    tex('lab-pap-azul', '#4f7fae', 'img/papel-azul.webp'), tex('lab-pap-amarelo', '#efb42f', 'img/papel-amarelo.webp'),
    tex('lab-pap-creme', '#f8f2e2', 'img/papel-creme.webp'), tex('lab-pap-marinho', '#1e3553', 'img/papel-marinho.webp'),
    tex('lab-pap-kraft', '#c49a66', 'img/kraft.webp'), tex('lab-pap-ferrugem', '#9c3a1e', 'img/grao.webp', 256),
    tex('lab-pap-ceu', '#9bbbd8', 'img/grao.webp', 256), tex('lab-pap-sepia', '#8f6c49', 'img/grao.webp', 256))));
}
// eixos riscados à mão: a linha de baixo e a da esquerda, em lápis
// Itens 25 e 26 (rodada 5): os eixos são retos, finos e em lápis claro, exatamente no zero. Tremidos e escuros, eles
// pareciam mais uma série de dados colada no zero, sem nome na legenda.
const eixosMao = (x0, y0, x1, y1) => s('g', { class: 'eixo-mao', 'aria-hidden': 'true' },
  s('path', { d: `M${x0},${y0 - 2} V${y1}` }), s('path', { d: `M${x0},${y1} H${x1}` }));
// rótulos de gráfico que nunca caem em cima de ponto, curva ou outro rótulo: tenta as posições na ordem e fica com a
// primeira livre (ou, se nenhuma estiver, com a que bate em menos coisas). A caixa ocupada entra nos obstáculos.
const caixaTx = (x, y, t, anc = 'start', fs = fsEixo()) => { const w = String(t).length * fs * 0.62, x0 = anc === 'end' ? x - w : anc === 'middle' ? x - w / 2 : x; return { x0, y0: y - fs * 0.9, x1: x0 + w, y1: y + fs * 0.3 }; };
const bate = (a, b, f = 2) => a.x0 < b.x1 + f && a.x1 > b.x0 - f && a.y0 < b.y1 + f && a.y1 > b.y0 - f;
const caixasPontos = (pts, r = 6) => pts.map(([x, y]) => ({ x0: x - r, y0: y - r, x1: x + r, y1: y + r }));
const caixasLinha = pts => { const cx = []; for (let i = 1; i < pts.length; i++) { const [ax, ay] = pts[i - 1], [bx, by] = pts[i]; const n = Math.max(1, Math.ceil(Math.hypot(bx - ax, by - ay) / 4)); for (let k = 0; k <= n; k++) { const x = ax + ((bx - ax) * k) / n, y = ay + ((by - ay) * k) / n; cx.push({ x0: x - 1.5, y0: y - 1.5, x1: x + 1.5, y1: y + 1.5 }); } } return cx; };
function rotuloLivre(cands, t, obst, lim, fs = fsEixo()) {
  let melhor = null, menor = Infinity;
  for (const c of cands) {
    const b = caixaTx(c.x, c.y, t, c.anc, fs);
    const fora = lim && (b.x0 < lim.x0 || b.x1 > lim.x1 || b.y0 < lim.y0 || b.y1 > lim.y1);
    const n = obst.filter(o => bate(b, o)).length + (fora ? 1000 : 0);
    if (n < menor) { menor = n; melhor = { ...c, caixa: b }; }
    if (!n) break;
  }
  obst.push(melhor.caixa);
  return melhor;
}
const rotuloEl = (pos, t, cls = '') => s('text', { x: pos.x, y: pos.y, class: `eixo-tx rot ${cls}`, 'text-anchor': pos.anc || 'start' }, t);
const vo = t => h('span', { class: 'visualmente-oculto' }, t);
// fichas de papel: escolher uma entre poucas opções tocando (ou Tab e Enter). Estilo "ficha" (etiqueta de papel),
// "carimbo" (respostas: mitigar, transferir…) ou "numero" (1 a 5 da matriz). O nome acessível é o próprio texto da ficha.
function fichas(rot, opcoes, valor, fn, k, { estilo = 'ficha', desmarca = false, rotVisivel = true, cls = '' } = {}) {
  const id = nid('g');
  return h('div', { class: `lab-escolha lab-escolha-${estilo} ${cls}` },
    h('span', { class: rotVisivel ? 'lab-escolha-rot' : 'visualmente-oculto', id }, rot),
    h('div', { class: 'lab-fichas', role: 'group', 'aria-labelledby': id },
      opcoes.map(([v, r, extra]) => { const on = valor != null && String(v) === String(valor);
        return h('button', { type: 'button', class: `lab-${estilo}${on ? ' on' : ''}`, 'aria-pressed': String(on), 'data-k': `${k}-${v}`, onclick: () => fn(on && desmarca ? '' : v) },
          h('span', { class: 'lab-ficha-tx' }, r), extra ? h('small', {}, extra) : null); })));
}
// as listas de escolha viraram fichas; a opção vazia ("ninguém", "escolha…") vira tocar de novo na ficha marcada para desmarcar
const seletor = (rot, opcoes, valor, fn, k) => fichas(rot, opcoes.filter(([v]) => v !== ''), valor === '' ? null : valor, fn, k, { desmarca: opcoes.some(([v]) => v === '') });
const carimbos = (rot, opcoes, valor, fn, k, op = {}) => fichas(rot, opcoes, valor, fn, k, { estilo: 'carimbo', ...op });
// botões − e + de papelão em volta de um número (WIP, dia de início, tamanho do lote, defasagem…)
function contador(rot, valor, fn, k, { min = 0, max = 99, passo = 1, mostrar = v => fmt(v), vazio = '—', inicio = null, ajuda } = {}) {
  const id = nid('ct');
  const v = valor == null || valor === '' || Number.isNaN(+valor) ? null : +valor;
  const ir = d => { const nv = v == null ? (inicio ?? min) : Math.min(max, Math.max(min, Math.round((v + d * passo) * 1000) / 1000)); if (nv === v) return; anunciar(`${rot}: ${mostrar(nv)}`); fn(nv); };
  const mm = (sinal, d, rotAcao) => h('button', { type: 'button', class: 'lab-mm', 'data-k': `${k}-${d < 0 ? 'menos' : 'mais'}`, disabled: (v != null && (d < 0 ? v <= min : v >= max)) || null, onclick: () => ir(d) },
    h('span', { 'aria-hidden': 'true' }, sinal), vo(`${rotAcao}: ${rot}`));
  return h('div', { class: 'lab-contador', role: 'group', 'aria-labelledby': id },
    h('span', { class: 'lab-escolha-rot', id }, rot),
    h('span', { class: 'lab-contador-in' }, mm('−', -1, L('Menos', 'Less')), h('span', { class: `lab-contador-v${v == null ? ' sem-valor' : ''}` }, v == null ? vazio : mostrar(v)), mm('+', 1, L('Mais', 'More'))),
    ajuda ? h('p', { class: 'lab-ajuda' }, ajuda) : null);
}
// alavanca de papelão (para valores em reais): arrastar, setas do teclado, ou os botões finos − e +
function alavanca(rot, valor, fn, k, { min = 0, max = 100, passo = 1, mostrar = v => fmt(v) } = {}) {
  const id = nid('al');
  const v = valor == null || Number.isNaN(+valor) ? null : +valor;
  const saida = h('span', { class: `lab-alavanca-v${v == null ? ' sem-valor' : ''}` }, v == null ? L('não definida', 'not set') : mostrar(v));
  const inp = h('input', { type: 'range', id, min, max, step: passo, value: v ?? min, 'data-k': k, 'aria-valuetext': v == null ? L('não definida', 'not set') : mostrar(v),
    oninput: ev => { saida.textContent = mostrar(+ev.target.value); saida.classList.remove('sem-valor'); }, onchange: ev => fn(+ev.target.value) });
  const mm = (sinal, d, rotAcao) => h('button', { type: 'button', class: 'lab-mm', 'data-k': `${k}-${d < 0 ? 'menos' : 'mais'}`, disabled: (v != null && (d < 0 ? v <= min : v >= max)) || null,
    onclick: () => { const nv = Math.min(max, Math.max(min, (v ?? 0) + d * passo)); anunciar(`${rot}: ${mostrar(nv)}`); fn(nv); } }, h('span', { 'aria-hidden': 'true' }, sinal), vo(`${rotAcao} ${mostrar(passo)}: ${rot}`));
  return h('div', { class: 'lab-alavanca' }, h('label', { for: id, class: 'lab-escolha-rot' }, rot), saida,
    h('span', { class: 'lab-alavanca-linha' }, mm('−', -1, L('Menos', 'Less')), inp, mm('+', 1, L('Mais', 'More'))));
}
// até onde vai a alavanca de reais: o dobro do maior valor que as metas citam (ou um padrão), arredondado
const escalaReais = (ex, verif, padrao) => { const nums = (ex.metas || []).filter(m => m.c[0] === verif).flatMap(m => m.c.slice(1).filter(x => typeof x === 'number'));
  const alvo = nums.length ? Math.max(...nums) * 2 : padrao; const p = 10 ** Math.floor(Math.log10(alvo)); return Math.ceil(alvo / p) * p; };
// passo "redondo" para uma alavanca que vai até max (100, 500, 1.000…)
const passoRedondo = (max, ex, verif) => {
  const a = max / 200; const p0 = 10 ** Math.floor(Math.log10(a || 1)); let passo = a / p0 >= 5 ? 5 * p0 : a / p0 >= 2 ? 2 * p0 : p0;
  // o passo tem de cair dentro de cada faixa que as metas pedem (ex.: reserva entre 17.800 e 17.800)
  const faixas = ex ? (ex.metas || []).filter(m => m.c[0] === verif).map(m => m.c.filter(x => typeof x === 'number').slice(-2)).filter(f => f.length === 2) : [];
  const cabe = q => faixas.every(([x, y]) => Math.floor(y / q) * q >= x);
  const desce = q => { const m = q / 10 ** Math.floor(Math.log10(q)); return m === 5 ? q * 0.4 : q / 2; }; // 1000 → 500 → 200 → 100 → 50…
  while (passo > 1 && !cabe(passo)) passo = desce(passo);
  return Math.max(1, Math.round(passo));
};
// número que é a resposta de uma conta (valor agregado): campo de papel com o botão de conferir ao lado (Enter também confere)
function campoNum(rot, valor, fn, k, { sufixo, largura = 'curto', ajuda } = {}) {
  const inp = h('input', { type: 'text', inputmode: 'decimal', autocomplete: 'off', 'data-k': k, value: valor ?? '', class: `lab-num-in ${largura}`,
    onkeydown: ev => { if (ev.key === 'Enter') { ev.preventDefault(); fn(inp.value); } } });
  const id = nid('n'); inp.id = id;
  return h('div', { class: 'lab-campo lab-campo-num' }, h('label', { for: id }, rot),
    h('span', { class: 'lab-num-linha' }, inp, sufixo ? h('span', { class: 'lab-sufixo' }, sufixo) : null, btn([L('Conferir', 'Check'), vo(`: ${rot}`)], () => fn(inp.value), { 'data-k': `${k}-ok` })),
    ajuda ? h('p', { class: 'lab-ajuda' }, ajuda) : null);
}
// "1 dia", "2 dias"; "1 min", "3 min"
const nUn = (n, unidade) => `${fmt(n)} ${Math.abs(n) === 1 ? String(unidade).replace(/s$/, '') : unidade}`;
const diasTx = n => L(`${fmt(n)} ${Math.abs(n) === 1 ? 'dia' : 'dias'}`, `${fmt(n)} ${Math.abs(n) === 1 ? 'day' : 'days'}`);
const sobeDesce = (rotulo, k, i, n, fn) => h('span', { class: 'lab-ordem' },
  btn(h('span', { 'aria-hidden': 'true' }, '▲'), () => fn(-1), { class: 'mini', disabled: i === 0 || null, 'aria-label': `${L('Subir', 'Move up')}: ${rotulo}`, 'data-k': `${k}-sobe` }),
  btn(h('span', { 'aria-hidden': 'true' }, '▼'), () => fn(1), { class: 'mini', disabled: i === n - 1 || null, 'aria-label': `${L('Descer', 'Move down')}: ${rotulo}`, 'data-k': `${k}-desce` }));
const trocar = (lista, i, d) => { const l = [...lista]; const j = i + d; if (j < 0 || j >= l.length) return l; [l[i], l[j]] = [l[j], l[i]]; return l; };

const MSGS = {
  limiteCheio: ['Essa coluna já está no limite de WIP: termine algo antes de puxar mais.', 'That column is at its WIP limit: finish something before pulling more.'],
  paiFora: ['Pendure primeiro a peça de cima na árvore.', 'Hang the parent piece on the tree first.'],
  dentroDeSi: ['Uma peça não cabe embaixo dela mesma.', 'A piece can\'t go under itself.'],
  estimativaInvalida: ['Confira: otimista ≤ mais provável ≤ pessimista, todos números.', 'Check: optimistic ≤ most likely ≤ pessimistic, all numbers.'],
  ligacaoInvalida: ['Escolha duas tarefas diferentes.', 'Pick two different tasks.'],
  ciclo: ['Essa ligação fecha um círculo (uma tarefa esperando ela mesma). Não foi feita.', 'That link closes a loop (a task waiting for itself). Not made.'],
  naoComprime: ['Essa tarefa não dá para comprimir.', 'That task can\'t be crashed.'],
  noMinimo: ['Essa tarefa já está na duração mínima.', 'That task is already at its minimum duration.'],
  semLigacao: ['Não há ligação entre essas tarefas.', 'There is no link between those tasks.'],
  respostaNaoCabe: ['Essa resposta não serve para esse tipo de item.', 'That response doesn\'t fit this kind of item.'],
  naoRemove: ['Essa etapa não dá para tirar.', 'That step can\'t be removed.'],
  naoJunta: ['Essas etapas não dá para juntar.', 'Those steps can\'t be merged.'],
  naoParalelo: ['Essas etapas não podem correr ao mesmo tempo.', 'Those steps can\'t run at the same time.'],
  basePequena: ['A base precisa de pelo menos dois pontos.', 'The baseline needs at least two points.'],
  numeroInvalido: ['Escreva um número (ex.: 0,92 ou 12500).', 'Type a number (e.g. 0.92 or 12500).'],
};
const msgTx = k => (MSGS[k] ? L(...MSGS[k]) : '');
// rodada 8, item 5: a instrução segue o jeito de mexer. No toque (pointer: coarse) some o caminho pelo teclado
// ("ou Tab e Enter"); com mouse e teclado, "toque num cartão" vira "clique num cartão" e a dica de teclado fica.
const praEntrada = o => {
  if (o == null || o === '') return o;
  if (ehToque()) return String(praToque(o)).replace(/\s*\((?:ou )?Tab (?:e|até) [^)]*\)/g, '').replace(/\s*\((?:or )?Tab (?:and|to) [^)]*\)/g, '');
  return tx(o).replace(/\b([Tt])oque (?=(?:num|numa|no|na|em)\b)/g, (m, t0) => (t0 === 'T' ? 'Clique ' : 'clique '))
    .replace(/\b([Tt])ap (?=(?:a|an|the|on)\b)/g, (m, t0) => (t0 === 'T' ? 'Click ' : 'click '));
};
// rótulo curto e completo do recado recolhido no celular: instrução ("Como fazer") ou dados do caso (números, réguas)
const rotuloFala = t => (/\d/.test(t) ? L('Dados do caso', 'Case data') : L('Como fazer', 'How to do it'));
// o recado da Otter na bancada quando o laboratório não traz uma ajuda própria
const FALAS = {
  quadro: ['Toque num cartão (ou Tab e Enter) para pegá-lo e depois em “Pôr aqui” na coluna certa. Errou? É só pegar de novo.', 'Tap a card (or Tab and Enter) to pick it up, then “Put here” on the right column. Wrong? Just pick it up again.'],
  eap: ['Pegue uma peça e escolha embaixo de quem ela fica. O que não é do projeto fica fora da árvore.', 'Pick a piece and choose what it hangs under. What isn\'t part of the project stays off the tree.'],
  rede: ['Mexa nas ligações e veja o fim do projeto e o caminho crítico mudarem.', 'Change the links and watch the finish and the critical path move.'],
  recursos: ['Escolha quem faz cada tarefa e em que dia começa, sem passar da capacidade de ninguém.', 'Choose who does each task and which day it starts, without overloading anyone.'],
  riscos: ['Abra uma linha do registro de cada vez e carimbe a sua decisão.', 'Open one register line at a time and stamp your decision.'],
  processo: ['Abra uma etapa de cada vez; o lead time e a eficiência mudam na hora.', 'Open one step at a time; lead time and efficiency change right away.'],
  controle: ['Primeiro os limites, depois os sinais: só então decida o que fazer.', 'Limits first, then the signals: only then decide what to do.'],
  linha: ['Ache a estação mais lenta: é ela que manda na vazão da linha.', 'Find the slowest station: it sets the line\'s throughput.'],
  fila: ['Mude o número de atendentes e as melhorias, e veja a espera.', 'Change the number of servers and the improvements, and watch the wait.'],
  painel: ['Faça as contas no papel e escreva cada resultado no seu campo.', 'Work out each sum on paper and write the result in its field.'],
  padrao: ['Faça no aparelho, com calma: a lista vai se marcando sozinha.', 'Do it on the device, calmly: the list ticks itself.'],
};

// ---------- a moldura: metas, começar de novo, recado ----------
export function laboratorio(ex) {
  garantirDefs();
  let e = M.criar(ex.aparelho, ex.cenario);
  let travado = false;
  const ui = {};  // estado só da tela (cartão pego, painel aberto) que sobrevive ao redesenho
  const tela = h('div', { class: `lab-aparelho lab-${ex.aparelho}` });
  const recado = h('p', { class: 'lab-recado', role: 'status', 'aria-live': 'polite' });
  const lista = h('ul', { class: 'lab-metas-lista' });
  // no celular a lista vira uma etiqueta que se abre ao tocar, para o aparelho caber na primeira tela
  const contagem = h('span', { class: 'lab-metas-n' });
  const metas = h('details', { class: 'lab-metas', open: !matchMedia('(max-width: 760px)').matches },
    h('summary', { class: 'lab-metas-tit' }, L('O que fazer', 'What to do'), contagem), lista);
  const recomecar = h('button', { type: 'button', class: 'btn couro lab-recomecar', onclick: () => { if (travado) return; bancada.classList.remove('feliz'); e = M.criar(ex.aparelho, ex.cenario); avisou = false; for (const k of Object.keys(ui)) if (k !== 'redesenhar') delete ui[k]; desenhar(); recado.textContent = L('Laboratório recomeçado do zero.', 'Lab restarted from scratch.'); } }, L('Começar de novo', 'Start over'));
  // a bancada: a Otter (e o Davi ou a Mestra Iara, quando o caso é deles) ao lado do aparelho, com o recado do laboratório
  const txEnun = tx(ex.enunciado) || '';
  const quem = /Davi/.test(txEnun) ? 'davi' : /Iara/.test(txEnun) ? 'iara' : null;
  const pose = n => h('img', { class: `lab-otter-${n}`, src: `img/otter-${n}.webp`, alt: '', width: 560, height: 470, decoding: 'async' });
  const bichos = h('div', { class: `lab-bichos${quem ? ` com-${quem}` : ''}`, 'aria-hidden': 'true' },
    h('div', { class: 'lab-otter' }, ['pensa', 'feliz'].map(pose)),
    quem ? h('div', { class: `lab-par lab-${quem}` }, ['corpo', 'feliz'].map(n => h('img', { class: `lab-par-${n}`, src: `img/${quem}-${n}.webp`, alt: '', width: quem === 'davi' ? 300 : 420, height: quem === 'davi' ? 281 : 405, decoding: 'async' }))) : null);
  const placar = h('p', { class: 'lab-fala-placar' });
  // Item 22 (rodada 5): no celular o recado da Otter vem recolhido num balão de uma linha (tocar abre o texto inteiro),
  // para o aparelho aparecer na primeira tela; no computador ele fica aberto, como antes
  const txFala = praEntrada(ex.ajuda) || praEntrada(L(...(FALAS[ex.aparelho] || FALAS.padrao)));
  // rodada 8, item 5: recolhido, o balão mostra um rótulo curto e inteiro; a frase completa aparece ao abrir
  const fala = matchMedia('(max-width: 600px)').matches
    ? h('details', { class: 'lab-fala recolhe' }, h('summary', { class: 'lab-fala-cab' }, h('span', { class: 'lab-fala-rot' }, rotuloFala(tx(txFala)))), rico(txFala, 'p', { class: 'lab-fala-tx' }), placar)
    : h('div', { class: 'lab-fala' }, rico(txFala, 'p', { class: 'lab-fala-tx' }), placar);
  const bancada = h('div', { class: 'lab-bancada' }, bichos, fala);
  const raiz = h('div', { class: `lab lab-de-${ex.aparelho}` }, metas, bancada, tela, recado);
  let avisou = false;

  // metas "não" (cuidados) nunca começam verdes: ficam neutras, com o escudo; quebrou, ficam em vermelho;
  // só viram "cumprido" quando o laboratório se confere com todas as metas boas feitas.
  // Meta que já vem cumprida no cenário inicial também é um cuidado: não nasce verde.
  const jaVemCumprida = M.situacao(ex.aparelho, M.criar(ex.aparelho, ex.cenario), ex.metas);
  const cuidado = ex.metas.map((m, i) => !!m.nao || !!jaVemCumprida[i]);
  function pintarMetas(fim = false) {
    const sit = M.situacao(ex.aparelho, e, ex.metas);
    const positivasOk = ex.metas.every((m, i) => cuidado[i] || sit[i]);
    const estado = (m, i) => !cuidado[i] ? (sit[i] ? 'feita' : '') : !sit[i] ? 'cuidado quebrada' : (fim && positivasOk) ? 'cuidado cumprida' : 'cuidado';
    lista.replaceChildren(...ex.metas.map((m, i) => { const c = estado(m, i); return h('li', { class: c },
      h('span', { class: 'lab-check', 'aria-hidden': 'true' }), rico(praToque(m.t), 'span'),
      h('span', { class: 'visualmente-oculto' }, c === 'feita' ? L(' (feito)', ' (done)') : c === 'cuidado cumprida' ? L(' (cuidado cumprido)', ' (care kept)') : c === 'cuidado quebrada' ? L(' (cuidado quebrado)', ' (care broken)') : cuidado[i] ? L(' (cuidado)', ' (careful)') : L(' (a fazer)', ' (to do)'))); }));
    const feitas = ex.metas.filter((m, i) => sit[i] && !cuidado[i]).length, total = cuidado.filter(c => !c).length;
    contagem.textContent = L(` · ${feitas} de ${total}`, ` · ${feitas} of ${total}`);
    const tudo = sit.every(Boolean), falta = total - feitas;
    placar.textContent = tudo ? L('Tudo certo na lista “O que fazer”.', 'Everything on the “What to do” list is done.')
      : falta === 0 ? L('As metas estão feitas; confira os cuidados.', 'The goals are done; check the cautions.')
      : L(`Falta${falta > 1 ? 'm' : ''} ${falta} ${falta > 1 ? 'itens' : 'item'} da lista.`, `${falta} item${falta > 1 ? 's' : ''} left on the list.`);
    bancada.classList.toggle('feliz', tudo);
    colarReais(lista);
    return sit;
  }
  function disparar(acao, op = {}) {
    if (travado) return;
    const antes = ex.metas.map(m => M.cumpre(ex.aparelho, e, m));
    M.aplicar(ex.aparelho, e, acao);
    if (op.render !== false) desenhar(op.foco);
    const depois = pintarMetas();
    recado.textContent = e.msg ? msgTx(e.msg) : '';
    const quebrou = ex.metas.findIndex((m, i) => cuidado[i] && antes[i] && !depois[i]);
    if (quebrou >= 0) {
      recado.textContent = `${L('Opa: ', 'Oops: ')}${tx(ex.metas[quebrou].alerta || ex.metas[quebrou].t)} ${L('Use “Começar de novo” para tentar outra vez.', 'Use “Start over” to try again.')}`;
      bancada.classList.add('preocupada'); setTimeout(() => bancada.classList.remove('preocupada'), 2400);
      raiz.dispatchEvent(new CustomEvent('lab-alerta', { bubbles: true, detail: { meta: quebrou } }));
    } else if (depois.every(Boolean) && !avisou) {
      avisou = true;
      raiz.dispatchEvent(new CustomEvent('lab-pronto', { bubbles: true }));
    } else {
      const nova = depois.findIndex((v, i) => v && !antes[i] && !cuidado[i]);
      if (nova >= 0) anunciar(`${L('Meta cumprida: ', 'Goal met: ')}${tx(ex.metas[nova].t).replace(/\*\*|`/g, '')}`);
    }
  }
  // os textos do conteúdo (metas, recado, nomes de melhorias) também não separam "R$" do valor
  const colarReais = (onde = raiz) => { const w = document.createTreeWalker(onde, NodeFilter.SHOW_TEXT); for (let n = w.nextNode(); n; n = w.nextNode()) if (/R\$ \d/.test(n.data)) n.data = n.data.replace(/R\$ (?=\d)/g, 'R$\u00a0'); };
  ui.redesenhar = foco => desenhar(foco);
  // os testes automáticos aplicam a solução do conteúdo pelo mesmo caminho dos cliques (ver testes/ajudante.mjs)
  raiz.aplicarAcao = acao => disparar(acao);
  function desenhar(foco) {
    const ativo = foco || (document.activeElement?.closest?.('.lab-aparelho') === tela && document.activeElement.getAttribute('data-k'));
    const abertos = [...tela.querySelectorAll('details[data-k]')].filter(d => d.open).map(d => d.getAttribute('data-k'));
    tela.replaceChildren(APARELHOS[ex.aparelho](e, disparar, ex, ui));
    abertos.forEach(k => { const d = tela.querySelector(`details[data-k="${CSS.escape(k)}"]`); if (d) d.open = true; });
    if (ativo) tela.querySelector(`[data-k="${CSS.escape(ativo)}"]`)?.focus({ preventScroll: true });
    pintarMetas();
    colarReais();
    if (raiz.isConnected) ui.medirLargura?.();
  }
  desenhar();
  // Ao abrir a etapa, o aparelho tem de aparecer na primeira tela. O CSS já encolhe o que vem antes dele; se ainda assim
  // ele ficou abaixo da dobra (título longo, tela baixa), a página desce só o necessário, sem tirar o título de vista.
  // O foco continua no título (o leitor de tela lê a tarefa primeiro); quem pediu menos movimento não vê animação.
  const mostrarAparelho = (tentativa = 0) => {
    if (!raiz.isConnected) { if (tentativa < 30) requestAnimationFrame(() => mostrarAparelho(tentativa + 1)); return; }
    const corpo = raiz.closest('.foco-corpo'), t1 = corpo?.querySelector('h1');
    if (!t1) return;
    const piso = document.querySelector('.piso-botoes')?.getBoundingClientRect().top || innerHeight;
    const cab = document.querySelector('.foco-topo');  // o cabeçalho só cobre o alto se ficar preso na tela
    const topo = cab && /sticky|fixed/.test(getComputedStyle(cab).position) ? cab.getBoundingClientRect().bottom : 0;
    const baixa = piso - topo < 600, q1 = t1.getBoundingClientRect();
    const quer = baixa ? 130 : Math.min(matchMedia('(max-width: 760px)').matches ? 200 : 340, (piso - topo) * 0.45);
    const falta = tela.getBoundingClientRect().top + quer - piso;
    // em tela baixa (320 x 640) o alto do título pode subir, mas a última linha dele continua à vista
    const desce = Math.min(falta, baixa ? q1.bottom - topo - 40 : q1.top - topo - 12);
    if (desce < 8) return;
    const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.classList.contains('sem-movimento');
    scrollBy({ top: desce, behavior: calmo ? 'auto' : 'smooth' });
  };
  requestAnimationFrame(() => requestAnimationFrame(() => mostrarAparelho()));
  // Item 21 (rodada 5): no computador o laboratório usa a largura toda. A folha passa por baixo da coluna do lado
  // (bilhetes "Palavras do caso" e "O que fazer"); a prancha ganha um recorte em L no canto de cima à direita, onde
  // os bilhetes ficam, e abaixo deles o aparelho se abre na largura inteira. O tamanho do recorte sai da posição medida
  // dos bilhetes (variáveis no .palco; o CSS em lab.css só liga isso quando há um laboratório na folha).
  const largo = matchMedia('(min-width: 1021px)');
  const medirLargura = () => {
    const palco = raiz.closest('.palco'), pr = tela.querySelector('.lab-prancha'), lado = palco?.querySelector(':scope > .foco-lado');
    if (!palco || !pr || !lado) return;
    if (!largo.matches) { ['--lab-recuo', '--lab-recuo-h'].forEach(v => palco.style.removeProperty(v)); return; }
    const ql = lado.getBoundingClientRect(), qp = pr.getBoundingClientRect();
    const w = Math.max(0, Math.round(qp.right - ql.left + 20)), hh = Math.max(0, Math.round(ql.bottom - qp.top + 20));
    palco.style.setProperty('--lab-recuo', `${w}px`); palco.style.setProperty('--lab-recuo-h', `${hh}px`);
    // rodada 8, item 5: nada de faixa vazia entre a etiqueta da prancha e o aparelho. Peças curtas (faixas de números,
    // a lousa) ficam à esquerda dos bilhetes, contornando o recorte. A primeira peça alta não desce mais para depois
    // dos bilhetes: ela começa no alto e só a parte que fica embaixo dos bilhetes se afasta deles (numa mesa de duas
    // colunas, a coluna da direita começa logo abaixo dos bilhetes; numa grade de cartões, as casas de baixo dos
    // bilhetes ficam vazias só na primeira linha).
    pr.style.removeProperty('--lab-flutua');
    pr.querySelectorAll('.lab-desce, .lab-vao').forEach(el => { el.classList.remove('lab-desce', 'lab-vao'); ['--lab-desce', '--vao-col', '--vao-h'].forEach(v => el.style.removeProperty(v)); });
    const filhos = [...pr.children].filter(c => !c.classList.contains('lab-prancha-tit'));
    const fimRecorte = qp.top + hh, xNota = ql.left - 8, topoFlutua = qp.top + (parseFloat(getComputedStyle(pr).paddingTop) || 0);
    const cheia = pr.clientWidth - (parseFloat(getComputedStyle(pr).paddingLeft) || 0) - (parseFloat(getComputedStyle(pr).paddingRight) || 0);
    const desviar = el => {
      const cs = getComputedStyle(el), q = el.getBoundingClientRect();
      const cols = cs.display.includes('grid') ? cs.gridTemplateColumns.split(' ').filter(v => /px$/.test(v)).map(parseFloat) : [];
      const kids = [...el.children].filter(k => getComputedStyle(k).display !== 'none');
      if (cols.length > 1 && kids.length <= cols.length) {
        // mesa: cada coluna é uma peça; a que fica embaixo dos bilhetes começa logo depois deles
        for (const k of kids) { const r = k.getBoundingClientRect(); if (r.right > xNota && r.top < fimRecorte) { k.classList.add('lab-desce'); k.style.setProperty('--lab-desce', `${Math.ceil(fimRecorte - r.top + 12)}px`); } }
        return;
      }
      if (cols.length > 1) {
        // grade de cartões: uma casa vazia (sem elemento, um ::before) ocupa as colunas de baixo dos bilhetes na 1ª linha
        const gap = parseFloat(cs.columnGap) || 0; let x = q.left + (parseFloat(cs.paddingLeft) || 0) + (parseFloat(cs.borderLeftWidth) || 0), col = cols.length;
        for (let i = 0; i < cols.length; i++) { if (x + cols[i] > xNota) { col = i; break; } x += cols[i] + gap; }
        const topo = q.top + (parseFloat(cs.paddingTop) || 0) + (parseFloat(cs.borderTopWidth) || 0);
        if (col < cols.length && col > 0 && topo < fimRecorte) { el.classList.add('lab-vao'); el.style.setProperty('--vao-col', String(col + 1)); el.style.setProperty('--vao-h', `${Math.ceil(fimRecorte - topo + 6)}px`); }
        return;
      }
      for (const k of kids) { const r = k.getBoundingClientRect(); if (r.bottom <= fimRecorte) continue; if (r.top < fimRecorte && r.right > xNota) desviar(k); break; }
    };
    let acima = topoFlutua;
    for (const c of filhos) {
      const q = c.getBoundingClientRect();
      if (q.bottom <= fimRecorte) { acima = q.bottom; continue; }
      if (q.top >= fimRecorte) break;
      // peça estreita (já contorna os bilhetes) e que passa pouco do recorte: fica como está
      if (q.width < cheia - 40 && q.bottom - fimRecorte < 100) break;
      pr.style.setProperty('--lab-flutua', `${Math.max(0, Math.round(acima - topoFlutua))}px`);
      desviar(c);
      break;
    }
  };
  ui.medirLargura = medirLargura;
  const esperarPalco = (n = 0) => {
    if (!raiz.isConnected) { if (n < 60) requestAnimationFrame(() => esperarPalco(n + 1)); return; }
    // rodada 7, item 7: no computador as "Palavras do caso" começam recolhidas ao lado do laboratório (abrem ao toque),
    // para a coluna do lado não empurrar o aparelho para baixo da dobra
    if (largo.matches) raiz.closest('.palco')?.querySelectorAll(':scope > .foco-lado details.nota-pal[open]').forEach(d => { d.open = false; });
    medirLargura();
    const lado = raiz.closest('.palco')?.querySelector(':scope > .foco-lado');
    if (lado && typeof ResizeObserver !== 'undefined') { const ob = new ResizeObserver(() => { if (!raiz.isConnected) { ob.disconnect(); return; } medirLargura(); }); ob.observe(lado); ob.observe(raiz); }
    largo.addEventListener?.('change', medirLargura);
  };
  requestAnimationFrame(() => esperarPalco());
  return {
    el: raiz, recomecar,
    focar: () => tela.querySelector('button, input, select, textarea'),
    conferir() {
      const sit = pintarMetas(true);
      if (sit.every(Boolean)) return { ok: true, detalhe: 'lab ok' };
      const q = ex.metas.findIndex((m, i) => cuidado[i] && !sit[i]);
      if (q >= 0) return { ok: false, msg: `${tx(ex.metas[q].alerta || ex.metas[q].t)} ${L('Comece de novo e tente sem isso.', 'Start over and try without that.')}`, detalhe: `lab nao ${q}` };
      const falta = ex.metas.filter((m, i) => !sit[i]);
      return { ok: false, quase: falta.length === 1, msg: L(`Falta: ${tx(falta[0].t).replace(/\*\*|`/g, '')}`, `Still to do: ${tx(falta[0].t).replace(/\*\*|`/g, '')}`), detalhe: `lab falta ${falta.length}` };
    },
    travar() {
      travado = true; raiz.classList.add('travado'); bancada.classList.add('feliz');
      // no celular o recado da Otter abre por cima do pé da tela: leva o "Tudo feito" para o alto, onde nada o cobre
      if (matchMedia('(max-width: 1020px)').matches) setTimeout(() => { const r = raiz.closest('.foco-corpo')?.querySelector('.retorno:not([hidden])'); r?.scrollIntoView({ block: 'start', behavior: 'auto' }); }, 60); raiz.querySelectorAll('.lab-aparelho button, .lab-aparelho input, .lab-aparelho select, .lab-aparelho textarea').forEach(x => { x.disabled = true; }); },
    estado: () => e,
  };
}

// a prancha de papelão onde cada aparelho é montado, com o título escrito numa tira de papel
const prancha = (titulo, ...corpo) => h('div', { class: 'lab-prancha' }, h('h2', { class: 'lab-prancha-tit' }, h('span', {}, titulo)), ...corpo);
const secao = (titulo, ...corpo) => h('section', { class: 'lab-secao' }, titulo ? h('h3', {}, titulo) : null, ...corpo);
// linha que abre e fecha (uma aberta de cada vez): o cabeçalho de papel mostra o resumo; aberta, traz as fichas e carimbos.
// Assim o registro de riscos e as etapas do processo cabem no celular sem virar uma parede de campos.
// `lado`: controles que ficam à vista mesmo com a linha fechada (fora do botão do cabeçalho, ao lado dele)
function sanfona(ui, grupo, id, { cls = '', cab, resumo, corpo, aberta0 = null, lado = null }) {
  ui.aberto = ui.aberto || {};
  if (!(grupo in ui.aberto)) ui.aberto[grupo] = aberta0;
  const on = ui.aberto[grupo] === id;
  const idc = `sf-${grupo}-${id}-corpo`;
  return papel(id, { tag: 'li', class: `lab-sanfona ${cls}${on ? ' aberta' : ''}${lado ? ' com-lado' : ''}` },
    h('button', { type: 'button', class: 'lab-sanfona-cab', 'aria-expanded': String(on), 'aria-controls': on ? idc : null, 'data-k': `sf-${grupo}-${id}`,
      onclick: () => { ui.aberto[grupo] = on ? null : id; ui.redesenhar(`sf-${grupo}-${id}`); } },
      h('span', { class: 'lab-sanfona-tit' }, cab), resumo && resumo.length ? h('span', { class: 'lab-sanfona-resumo' }, resumo) : null, h('span', { class: 'lab-sanfona-seta', 'aria-hidden': 'true' })),
    lado ? h('div', { class: 'lab-sanfona-lado' }, lado) : null,
    on ? h('div', { class: 'lab-sanfona-corpo', id: idc }, corpo()) : null);
}
const selo = (tx0, cls = '') => h('span', { class: `lab-selo ${cls}` }, tx0);

// =================================================================== quadro
function APARELHO_QUADRO(e, disparar, ex, ui) {
  const kanban = e.modo === 'kanban', grade = e.modo === 'grade';
  const trab = kanban ? e.colunas.slice(1, -1).map(c => c.id) : [];
  const nomeCol = c => tx(c.nome);
  const pego = ui.pego && e.cartoes.some(c => c.id === ui.pego) ? ui.pego : null;
  const marcas = ex.cenario.marcas || (kanban ? [{ k: 'classe', v: 'expresso', nome: { pt: 'Expresso (passa na frente)', en: 'Expedite (jumps the queue)' } }] : []);
  const moverPara = (id, col) => { ui.pego = null; disparar({ a: 'mover', id, col }, { foco: `cartao-${id}` }); };
  // o cartão pego abre embaixo dele um bilhete com os destinos (fichas com o nome de cada coluna) e as marcas
  const painelPego = () => { const cp = e.cartoes.find(c => c.id === pego);
    return h('div', { class: 'qd-pego-barra', role: 'group', 'aria-label': `${L('Cartão pego', 'Picked card')}: ${tx(cp.texto)}` },
      pode(ex, 'mover') ? fichas(L('Levar para', 'Take to'), e.colunas.filter(c => c.id !== cp.col).map(c => [c.id, `→ ${nomeCol(c)}`]), null, v => moverPara(cp.id, v), 'pego-col') : null,
      pode(ex, 'marcar') && marcas.length ? h('div', { class: 'lab-acoes' }, marcas.map(m => btn(tx(m.nome), () => disparar({ a: 'marcar', id: cp.id, k: m.k, v: cp[m.k] === m.v ? null : m.v }), { class: 'mini', 'aria-pressed': String(cp[m.k] === m.v), 'data-k': `marca-${m.k}-${m.v}` }))) : null,
      btn(L('Soltar o cartão', 'Put the card down'), () => { ui.pego = null; ui.redesenhar(`cartao-${cp.id}`); }, { class: 'mini', 'data-k': 'soltar' })); };
  const cartaoEl = c => {
    const resta = kanban && c.sim && trab.includes(c.col) ? c.sim.resta[c.col] : null;
    const idade = kanban && trab.includes(c.col) && e.dia ? e.dia - (c.sim?.inicio ?? 0) : null;
    return papel(c.id, { tag: 'li', class: `qd-cartao${pego === c.id ? ' pego' : ''}${c.classe ? ` classe-${c.classe}` : ''}` },
      h('button', { type: 'button', class: 'qd-pegar', 'data-k': `cartao-${c.id}`, 'aria-pressed': String(pego === c.id), disabled: !pode(ex, 'mover') && !marcas.length || null,
        onclick: () => { ui.pego = pego === c.id ? null : c.id; ui.redesenhar(`cartao-${c.id}`); } },
        h('span', { class: 'qd-texto' }, tx(c.texto)),
        c.detalhe ? h('span', { class: 'qd-detalhe' }, tx(c.detalhe)) : null,
        c.classe ? h('span', { class: 'qd-selo' }, c.classe) : null,
        resta != null ? h('span', { class: 'qd-resta' }, resta > 0 ? L(`faltam ${resta} d aqui`, `${resta} d left here`) : L('pronto, esperando vaga', 'done, waiting for space')) : null,
        idade != null ? h('span', { class: 'qd-idade' }, L(`idade ${idade} d`, `age ${idade} d`)) : null,
        h('span', { class: 'visualmente-oculto' }, pego === c.id ? L('. Pego: escolha para onde levar', '. Picked: choose where to take it') : L('. Pegar este cartão', '. Pick up this card'))));
  };
  const colEl = (col, extra = '') => {
    const cartoes = e.cartoes.filter(c => c.col === col.id).sort((a, b) => a._ordem - b._ordem);
    const ehTrab = trab.includes(col.id);
    const cheio = col.limite && cartoes.length >= col.limite;
    const tit = h('div', { class: 'qd-col-cab' }, h('h3', { class: 'qd-col-tit' }, nomeCol(col)),
      kanban && ehTrab ? h('p', { class: `qd-wip${cheio ? ' cheio' : ''}` }, col.limite ? L(`WIP ${cartoes.length} de ${col.limite}`, `WIP ${cartoes.length} of ${col.limite}`) : L(`WIP ${cartoes.length} · sem limite`, `WIP ${cartoes.length} · no limit`),
        col.capacidade ? L(` · faz ${col.capacidade}/dia`, ` · does ${col.capacidade}/day`) : '') : null,
      !ehTrab && col.limite ? h('p', { class: 'qd-wip' }, L(`limite ${col.limite}`, `limit ${col.limite}`)) : null);
    const por = pego && pode(ex, 'mover') && e.cartoes.find(c => c.id === pego).col !== col.id
      ? btn(L('Pôr aqui', 'Put here'), () => moverPara(pego, col.id), { class: 'qd-por forte', 'data-k': `por-${col.id}`, 'aria-label': `${L('Pôr aqui', 'Put here')}: ${nomeCol(col)}`, disabled: cheio || null }) : null;
    const lim = kanban && ehTrab && pode(ex, 'limite') ? contador(L(`Limite de WIP · ${nomeCol(col)}`, `WIP limit · ${nomeCol(col)}`), col.limite || 0,
      v => disparar({ a: 'limite', col: col.id, n: +v }), `lim-${col.id}`, { min: 0, max: 8, mostrar: v => (v ? String(v) : L('sem', 'none')) }) : null;
    return h('section', { class: `qd-col ${extra}${ehTrab ? ' trabalho' : ''}`, 'aria-label': nomeCol(col) }, tit, lim,
      h('ul', { class: 'qd-lista' }, cartoes.flatMap(c => [cartaoEl(c), c.id === pego ? h('li', { class: 'qd-pego-li' }, painelPego()) : null]), cartoes.length ? null : h('li', { class: 'qd-vazio' }, L('vazio', 'empty'))), por);
  };
  let quadro;
  if (grade) {
    const g = id => e.colunas.find(c => c.id === id) || { id, nome: id };
    const outras = e.colunas.filter(c => !/^q-/.test(c.id));
    quadro = h('div', { class: 'qd-grade-moldura' },
      outras.length ? h('div', { class: 'qd-monte' }, outras.map(c => colEl(c, 'monte'))) : null,
      h('div', { class: 'qd-grade' },
        h('p', { class: 'qd-eixo-y' }, h('span', {}, tx(e.grade?.y) || L('Interesse', 'Interest')), ' →'),
        h('div', { class: 'qd-quadrantes' }, ['q-baixo-alto', 'q-alto-alto', 'q-baixo-baixo', 'q-alto-baixo'].map(id => colEl(g(id), `quad ${id}`))),
        h('p', { class: 'qd-eixo-x' }, h('span', {}, tx(e.grade?.x) || L('Poder', 'Power')), ' →')));
  } else if (kanban) {
    // no Kanban a fila e o "Entregue" viram bandejas largas (em cima e embaixo) e as colunas de trabalho ficam lado a lado
    const meio = e.colunas.slice(1, -1);
    quadro = h('div', { class: 'qd-kanban' }, colEl(e.colunas[0], 'bandeja'),
      h('div', { class: `qd-colunas n${meio.length}` }, meio.map(c => colEl(c))), colEl(e.colunas.at(-1), 'bandeja entregue'));
  } else if (ex.cenario.cartoes.every(c => c.col === e.colunas[0].id) && e.colunas.length > 2) {
    // classificar: o monte de cartões fica numa bandeja larga em cima e as colunas de destino lado a lado embaixo
    quadro = h('div', { class: 'qd-kanban' }, colEl(e.colunas[0], 'bandeja monte'), h('div', { class: `qd-colunas n${e.colunas.length - 1}` }, e.colunas.slice(1).map(c => colEl(c))));
  } else quadro = h('div', { class: `qd-colunas n${e.colunas.length}` }, e.colunas.map(c => colEl(c)));
  const barraPego = null;

  // pedidos de mudança: ver o impacto antes de decidir
  const mudancas = e.mudancas.length ? secao(L('Pedidos de mudança', 'Change requests'), h('ul', { class: 'qd-mudancas' }, e.mudancas.map(m => papel(m.id, { tag: 'li', class: 'qd-mudanca' },
    h('p', { class: 'qd-texto' }, tx(m.texto)),
    e.vistos[m.id] ? h('p', { class: 'qd-impacto' }, h('strong', {}, L('Impacto: ', 'Impact: ')), tx(m.impacto))
      : pode(ex, 'verImpacto') ? btn(L('Ver impacto', 'See impact'), () => disparar({ a: 'verImpacto', id: m.id }, { foco: `dec-${m.id}-aprovar` }), { 'data-k': `imp-${m.id}` }) : null,
    pode(ex, 'decidir') ? carimbos(L('Decisão', 'Decision'), [['aprovar', L('Aprovar', 'Approve')], ['recusar', L('Recusar', 'Reject')], ['adiar', L('Adiar', 'Defer')]], e.decisoes[m.id],
      v => disparar({ a: 'decidir', id: m.id, v }), `dec-${m.id}`, { rotVisivel: false }) : null)))) : null;

  // simulação do Kanban
  let sim = null;
  if (kanban) {
    const k = M.kanbanMetricas(e);
    const nDias = e.diasSim;
    sim = h('div', { class: 'qd-sim' },
      h('div', { class: 'lab-acoes' },
        pode(ex, 'passarDia') ? btn(L('Passar 1 dia', 'Run 1 day'), () => disparar({ a: 'passarDia' }), { class: 'forte', 'data-k': 'dia1' }) : null,
        pode(ex, 'passarDias') ? btn(L(`Passar ${nDias} dias`, `Run ${nDias} days`), () => disparar({ a: 'passarDias', n: nDias }), { class: 'forte', 'data-k': 'diasN' }) : null,
        pode(ex, 'reiniciarSim') && e.dia ? btn(L('Voltar ao dia 0', 'Back to day 0'), () => disparar({ a: 'reiniciarSim' }), { 'data-k': 'dia0' }) : null),
      numeros(L(`Dia ${e.dia}`, `Day ${e.dia}`), [
        [L('Entregues', 'Delivered'), String(k.entregues)],
        [L('Vazão', 'Throughput'), e.dia ? L(`${fmt(k.vazao, 2)} por dia`, `${fmt(k.vazao, 2)} per day`) : '—'],
        [L('Tempo de atravessamento médio (lead time)', 'Average lead time'), k.lead != null ? diasTx((k.lead)) : '—'],
        [L('Tempo de ciclo médio', 'Average cycle time'), k.ciclo != null ? diasTx((k.ciclo)) : '—'],
        [L('Em andamento (WIP)', 'In progress (WIP)'), L(`${k.wipAgora} agora · máx. ${k.wipMax}`, `${k.wipAgora} now · max ${k.wipMax}`)],
        [L('Item mais velho em andamento', 'Oldest item in progress'), e.dia ? diasTx(k.idadeMax) : '—'],
        mostra(ex, 'little') && e.dia && k.vazao ? [L('Lei de Little: WIP médio ÷ vazão', 'Little\'s Law: average WIP ÷ throughput'), diasTx((k.wipMedio / k.vazao)), 'largo'] : null,
      ]),
      e.historico.length ? cfd(e) : null);
  }
  return prancha(tx(e.titulo) || L('Quadro', 'Board'),
    mudancas, quadro, barraPego, sim);
}
// diagrama de fluxo cumulativo: uma faixa por coluna, empilhadas de "Entregue" (embaixo) até a fila (em cima)
function cfd(e) {
  const W = largSvg(560), H = estreito() ? 190 : 210, m = { l: 34, r: 8, t: 10, b: 26 };
  const dias = [{ dia: 0, cols: e.inicioSim ? Object.fromEntries(e.colunas.map(c => [c.id, e.inicioSim.filter(x => x.col === c.id).length])) : {} }, ...e.historico];
  const cols = [...e.colunas].reverse();
  const eixoY = marcasBonitas(0, Math.max(1, ...dias.map(d => cols.reduce((s0, c) => s0 + (d.cols[c.id] || 0), 0))), { maxInt: 5, inteiro: true }), total = eixoY.max;
  const x = i => esc(i, 0, Math.max(1, dias.length - 1), m.l, W - m.r), y = v => esc(v, 0, total, H - m.b, m.t);
  const camadas = [];
  let base = dias.map(() => 0);
  cols.forEach((c, k) => {
    const topo = dias.map((d, i) => base[i] + (d.cols[c.id] || 0));
    const pts = [...topo.map((v, i) => `${x(i)},${y(v)}`), ...[...base].map((v, i) => [i, v]).reverse().map(([i, v]) => `${x(i)},${y(v)}`)].join(' ');
    camadas.push(s('polygon', { points: pts, class: `cfd-faixa f${k % 6}` }));
    base = topo;
  });
  const marcas = [];
  for (const v of eixoY.marcas) marcas.push(s('g', {}, s('line', { x1: m.l, x2: W - m.r, y1: y(v), y2: y(v), class: 'eixo-grade' }), s('text', { x: m.l - 5, y: y(v) + 4, class: 'eixo-tx', 'text-anchor': 'end' }, String(v))));
  const passo = passoContagem(dias.length - 1, 6);
  for (let i = 0; i < dias.length; i++) if (dias[i].dia % passo === 0) marcas.push(s('text', { x: x(i), y: H - 8, class: 'eixo-tx', 'text-anchor': 'middle' }, String(dias[i].dia)));
  const rot = L('Diagrama de fluxo cumulativo: cartões em cada coluna, dia a dia', 'Cumulative flow diagram: cards in each column, day by day');
  return h('figure', { class: 'lab-fig' }, h('figcaption', {}, L('Fluxo cumulativo (CFD)', 'Cumulative flow (CFD)')),
    h('div', { class: 'lab-carta' }, svgFig(rot, W, H, marcas, camadas, eixosMao(m.l, m.t, W - m.r, H - m.b))),
    h('ul', { class: 'lab-legenda' }, cols.map((c, k) => h('li', {}, h('i', { class: `cfd-cor f${k % 6}`, 'aria-hidden': 'true' }), tx(c.nome)))),
    tabelaAlt(rot, [L('Dia', 'Day'), ...e.colunas.map(c => tx(c.nome))], dias.map(d => [String(d.dia), ...e.colunas.map(c => String(d.cols[c.id] || 0))])));
}

// =================================================================== eap
function APARELHO_EAP(e, disparar, ex, ui) {
  const P = M.helpers.EAP;
  const nome = p => tx(p.nome);
  const pego = ui.pego && e.pecas.some(p => p.id === ui.pego) ? ui.pego : null;
  const soltas = e.pecas.filter(p => !P.naArvore(e, p.id));
  const pendurar = (id, pai) => { ui.pego = null; disparar({ a: 'colocar', id, pai }, { foco: `peca-${id}` }); };
  const alvoPor = (paiId, rotPai) => (pego && pego !== paiId && pode(ex, 'colocar') && e.nos[pego] !== paiId
    ? btn(L('Pôr aqui embaixo', 'Put under here'), () => pendurar(pego, paiId), { class: 'mini forte', 'data-k': `por-${paiId}`, 'aria-label': `${L('Pendurar', 'Hang')} ${nome(e.pecas.find(p => p.id === pego))} ${L('embaixo de', 'under')} ${rotPai}` }) : null);
  const ramo = paiId => {
    const filhos = P.filhos(e, paiId).filter(f => P.naArvore(e, f.id));
    return filhos.length ? h('ul', { class: 'eap-ramo' }, filhos.map(f => h('li', {},
      papel(f.id, { class: `eap-no${pego === f.id ? ' pego' : ''}` },
        h('button', { type: 'button', class: 'eap-pegar', 'data-k': `peca-${f.id}`, 'aria-pressed': String(pego === f.id), onclick: () => { ui.pego = pego === f.id ? null : f.id; ui.redesenhar(`peca-${f.id}`); },
 }, nome(f), vo(pego === f.id ? L('. Pega: escolha onde pendurar', '. Picked: choose where to hang it') : L('. Pegar para mudar de lugar', '. Pick up to move it'))),
        e.estimativas[f.id] ? h('span', { class: 'eap-pert' }, `PERT ${fmt(M.pert(e.estimativas[f.id]))}`) : null,
        alvoPor(f.id, nome(f)),
        pode(ex, 'tirar') ? btn(L('Tirar', 'Remove'), () => disparar({ a: 'tirar', id: f.id }, { foco: `peca-${f.id}` }), { class: 'mini', 'data-k': `tirar-${f.id}`, 'aria-label': `${L('Tirar da árvore', 'Take off the tree')}: ${nome(f)}` }) : null),
      ramo(f.id)))) : null;
  };
  const arvore = h('div', { class: 'eap-arvore' },
    h('div', { class: 'eap-raiz' }, papel(e.raiz.id, { class: 'eap-no raiz' }, h('strong', {}, tx(e.raiz.nome)), alvoPor(e.raiz.id, tx(e.raiz.nome)))),
    ramo(e.raiz.id));
  const monte = secao(L('Peças soltas', 'Loose pieces'), soltas.length ? h('ul', { class: 'eap-monte' }, soltas.map(p => papel(p.id, { tag: 'li', class: `eap-solta${pego === p.id ? ' pego' : ''}` },
    h('button', { type: 'button', class: 'eap-pegar', 'data-k': `peca-${p.id}`, 'aria-pressed': String(pego === p.id), disabled: !pode(ex, 'colocar') || null,
      onclick: () => { ui.pego = pego === p.id ? null : p.id; ui.redesenhar(`peca-${p.id}`); }, }, nome(p), vo(pego === p.id ? L('. Pega: escolha onde pendurar', '. Picked: choose where to hang it') : L('. Pegar', '. Pick up'))))))
    : h('p', { class: 'lab-ajuda' }, L('Todas as peças estão na árvore.', 'Every piece is on the tree.')));
  const pp = pego ? e.pecas.find(p => p.id === pego) : null;
  const destinos = [[e.raiz.id, tx(e.raiz.nome)], ...e.pecas.filter(p => p.id !== pego && P.naArvore(e, p.id)).map(p => [p.id, nome(p)])];
  const barra = pp ? h('div', { class: 'qd-pego-barra', role: 'group', 'aria-label': L('Peça pega', 'Picked piece') },
    h('p', {}, h('strong', {}, L('Pega: ', 'Picked: ')), nome(pp)),
    pode(ex, 'colocar') ? fichas(L('Pendurar embaixo de', 'Hang under'), destinos.filter(([id]) => id !== e.nos[pp.id]), null, v => pendurar(pp.id, v), 'pego-pai') : null,
    btn(L('Soltar a peça', 'Put the piece down'), () => { ui.pego = null; ui.redesenhar(`peca-${pp.id}`); }, { class: 'mini', 'data-k': 'soltar' })) : null;

  // estimativas de três pontos
  let est = null;
  if (e.estimar.length) {
    const t = M.eapTotais(e);
    const unEap = un(e, L('dias', 'days'));
    est = secao(L('Estimativas de três pontos', 'Three-point estimates'),
      h('ul', { class: 'eap-est' }, e.estimar.map(id => {
        const p = e.pecas.find(x => x.id === id) || { id, nome: id }; const v = e.estimativas[id] || {}; const d = e.dados[id];
        // as três fichas que a equipe falou (fora de ordem) e as três casas: otimista, mais provável, pessimista
        if (!ui.est) ui.est = {};
        const atual = ui.est[id]?.sujo ? ui.est[id] : (ui.est[id] = { ...v });
        const gravar = (k, val) => { atual[k] = val === '' ? undefined : +val; atual.sujo = true; if (['o', 'm', 'p'].every(q => atual[q] != null)) { atual.sujo = false; disparar({ a: 'estimar', id, o: atual.o, m: atual.m, p: atual.p }, { foco: `est-${id}-${k}-${val}` }); } else ui.redesenhar(`est-${id}-${k}-${val}`); };
        const valores = d ? [...new Set([d.o, d.m, d.p])].sort((a0, b0) => ((a0 * 7919 + id.length) % 11) - ((b0 * 7919 + id.length) % 11) || a0 - b0) : null;
        const casa = (k, rot) => (valores ? fichas(rot, valores.map(x => [x, fmt(x)]), atual[k], val => gravar(k, val), `est-${id}-${k}`, { estilo: 'numero', desmarca: true })
          : contador(rot, atual[k], val => gravar(k, val), `est-${id}-${k}`, { min: 0, max: 200, inicio: atual.m ?? 1 }));
        return papel(id, { tag: 'li', class: 'eap-est-linha' },
          h('p', { class: 'eap-est-nome' }, nome(p)),
          d ? h('p', { class: 'lab-ajuda' }, L(`A equipe falou ${valores.map(x => fmt(x)).join(', ')} (${unEap}). Ponha cada número na sua casa.`, `The team said ${valores.map(x => fmt(x)).join(', ')} (${unEap}). Put each number in its slot.`)) : null,
          pode(ex, 'estimar') ? h('div', { class: 'eap-est-campos' }, casa('o', L('Otimista', 'Optimistic')), casa('m', L('Mais provável', 'Most likely')), casa('p', L('Pessimista', 'Pessimistic'))) : null,
          e.estimativas[id] ? h('p', { class: 'eap-est-res' }, `PERT (o+4m+p)/6 = ${fmt(M.pert(v), 2)} · ${L('desvio', 'std dev')} (p−o)/6 = ${fmt(M.desvioPert(v), 2)}`) : null);
      })),
      numeros(L('Somando os pacotes estimados', 'Adding up the estimated packages'), [
        [L('Pacotes estimados', 'Packages estimated'), `${t.n} / ${e.estimar.length}`],
        [L('Total PERT', 'PERT total'), t.n ? fmt(t.total, 1) : '—'],
        [L('Desvio total √(Σ variâncias)', 'Total std dev √(Σ variances)'), t.n ? fmt(t.desvio, 2) : '—'],
        t.n ? [L('Faixa de ~95% (±2 desvios)', '~95% range (±2 std dev)'), `${fmt(t.total - 2 * t.desvio, 1)} a ${fmt(t.total + 2 * t.desvio, 1)}`, 'largo'] : null,
      ]));
  }
  const maxRes = escalaReais(ex, 'reservaEntre', 100000);
  const reservas = e.reservasLig && pode(ex, 'reserva') ? secao(L('Reservas', 'Reserves'), h('div', { class: 'lab-alavancas' },
    alavanca(L('Reserva de contingência (riscos conhecidos)', 'Contingency reserve (known risks)'), e.reservas.contingencia, v => disparar({ a: 'reserva', tipo: 'contingencia', v }), 'res-cont', { max: maxRes, passo: passoRedondo(maxRes, ex, 'reservaEntre'), mostrar: rs }),
    alavanca(L('Reserva gerencial (o que ninguém previu)', 'Management reserve (the unforeseen)'), e.reservas.gerencial, v => disparar({ a: 'reserva', tipo: 'gerencial', v }), 'res-ger', { max: maxRes, passo: passoRedondo(maxRes, ex, 'reservaEntre'), mostrar: rs }))) : null;
  return prancha(L('Estrutura analítica do projeto (EAP)', 'Work breakdown structure (WBS)'),
    h('div', { class: 'eap-mesa' }, arvore, monte), barra, est, reservas);
}

// =================================================================== rede
const TIPOS_DEP = () => ([['TI', L('término → início (TI)', 'finish → start (FS)')], ['II', L('início → início (II)', 'start → start (SS)')], ['TT', L('término → término (TT)', 'finish → finish (FF)')], ['IT', L('início → término (IT)', 'start → finish (SF)')]]);
const siglaDep = t => L(t, { TI: 'FS', II: 'SS', TT: 'FF', IT: 'SF' }[t] || t);
// o tipo escrito por extenso (lista de ligações, nome acessível das setas)
const tipoDepTx = t => ({ TI: L('termina → inicia', 'finish → start'), II: L('inicia → inicia', 'start → start'), TT: L('termina → termina', 'finish → finish'), IT: L('inicia → termina', 'start → finish') }[t] || t);
const defTx = d => (d ? L(`${d > 0 ? '+' : '−'}${Math.abs(d)} ${Math.abs(d) === 1 ? 'dia' : 'dias'}`, `${d > 0 ? '+' : '−'}${Math.abs(d)} ${Math.abs(d) === 1 ? 'day' : 'days'}`) : '');
// a chave das siglas, escrita uma vez embaixo do diagrama e da lista de ligações
const chaveSiglas = () => h('p', { class: 'rede-siglas' }, h('strong', {}, L('Tipos de ligação: ', 'Link types: ')),
  ['TI', 'II', 'TT', 'IT'].map((t, i) => h('span', {}, i ? ' · ' : '', h('b', {}, siglaDep(t)), ` = ${tipoDepTx(t)}`)),
  L('. Seta sem etiqueta: TI, sem espera. “+2” = espera de 2 dias; “−2” = antecipação.', '. Arrow with no tag: FS, no wait. “+2” = 2 days of wait; “−2” = lead.'));

// ---------- diagrama de rede (atividade no nó) ----------
// Cada tarefa é um cartão de papel com a chave clássica: em cima início cedo · duração · fim cedo, no meio o nome,
// embaixo início tarde · folga · fim tarde. As camadas descem pela ordem das dependências (a tarefa fica uma camada
// abaixo da mais funda das que vêm antes); ligação que pula camadas passa por um vão reservado nas camadas do meio,
// para o barbante nunca atravessar um cartão. Os cartões são HTML (botões de verdade, letra do tamanho da página);
// os barbantes são um SVG por baixo, redesenhado a partir da posição medida dos cartões.
function diagramaRede(e, r, { verCriticas, verFolgas, nova, tocar, rotNo, ligavel, unidade }) {
  const ts = r.tarefas, ids = ts.map(t => t.id), deps = r.deps.filter(d => ids.includes(d.de) && ids.includes(d.para));
  const camada = {};
  for (const id of r.ordem) camada[id] = Math.max(0, ...deps.filter(d => d.para === id).map(d => (camada[d.de] ?? 0) + 1));
  const nC = Math.max(0, ...Object.values(camada)) + 1;
  // nós de passagem (vãos) para as ligações longas
  const cam = Array.from({ length: nC }, () => []);
  ids.forEach(id => cam[camada[id]].push(id));
  const sobe = {}, desce = {}; // vizinhos de cada nó (reais e vãos) para ordenar as camadas
  const liga = (a, b) => { (desce[a] = desce[a] || []).push(b); (sobe[b] = sobe[b] || []).push(a); };
  const caminhos = deps.map((d, k) => {
    const pts = [d.de];
    for (let c = camada[d.de] + 1; c < camada[d.para]; c++) { const v = `~${k}~${c}`; cam[c].push(v); pts.push(v); }
    pts.push(d.para);
    for (let i = 1; i < pts.length; i++) liga(pts[i - 1], pts[i]);
    return { d, pts };
  });
  // ordem dentro da camada: média da posição dos vizinhos (algumas passadas para baixo e para cima)
  const pos = () => { const p = {}; cam.forEach(l => l.forEach((v, i) => { p[v] = i - (l.length - 1) / 2; })); return p; };
  for (let it = 0; it < 4; it++) {
    for (const [lista, viz] of [[cam.slice(1), sobe], [cam.slice(0, -1).reverse(), desce]]) for (const l of lista) {
      const p = pos(), chave = v => { const n = viz[v] || []; return n.length ? n.reduce((s0, u) => s0 + p[u], 0) / n.length : p[v]; };
      const k0 = Object.fromEntries(l.map(v => [v, chave(v)]));
      l.sort((a, b) => k0[a] - k0[b]);
    }
  }
  const crit = id => verCriticas && r.criticas.includes(id);
  // a ligação é crítica quando as duas pontas são críticas e ela é a que segura a data (sem folga entre elas)
  const apertada = d => { const t = d.tipo || 'TI', def = d.def || 0; const de = t === 'TI' || t === 'TT' ? r.EF[d.de] : r.ES[d.de], para = t === 'TI' || t === 'II' ? r.ES[d.para] : r.EF[d.para]; return Math.abs(de + def - para) < 1e-9; };
  const fioCrit = d => crit(d.de) && crit(d.para) && apertada(d);
  const dU = unidade === L('dias', 'days') ? L('d', 'd') : unidade;
  const no = t => {
    const c = crit(t.id), marco = !t.dur && !t.tirada;
    const cls = `rede-no${c ? ' critica' : ''}${marco ? ' marco' : ''}${t.tirada ? ' tirada' : ''}${nova.de === t.id ? ' origem' : ''}${nova.para === t.id ? ' destino' : ''}${nova.de && nova.de !== t.id && !nova.para ? ' alvo' : ''}`;
    const nome = h('span', { class: 'rede-no-nome' }, t.id !== tx(t.nome) ? h('b', { class: 'rede-no-id' }, t.id) : null, tx(t.nome), t.tirada ? L(' (cortada)', ' (cut)') : '');
    const cel = (rot, v, x = '') => h('span', { class: `rede-no-cel ${x}` }, vo(`, ${rot} `), v);
    const cedo = h('span', { class: 'rede-no-cedo' }, cel(L('início cedo', 'early start'), fmt(r.ES[t.id])), cel(L('dura', 'takes'), `${fmt(t.dur)} ${dU}`, 'dur'), cel(L('fim cedo', 'early finish'), fmt(r.EF[t.id])));
    const tarde = verFolgas ? h('span', { class: 'rede-no-tarde' }, cel(L('início tarde', 'late start'), fmt(r.LS[t.id])), cel('', L(`folga ${fmt(r.TF[t.id])}`, `float ${fmt(r.TF[t.id])}`), `folga${r.TF[t.id] > 0 ? ' tem' : ''}`), cel(L('fim tarde', 'late finish'), fmt(r.LF[t.id]))) : null;
    const filhos = [nome, cedo, tarde, c ? vo(L(', no caminho crítico', ', on the critical path')) : null];
    return ligavel ? h('button', { type: 'button', class: cls, 'data-k': `liga-${t.id}`, 'data-no': t.id, 'aria-pressed': nova.de === t.id || nova.para === t.id ? 'true' : 'false', onclick: () => tocar(t.id) }, ...filhos, vo(rotNo(t)))
      : h('div', { class: cls, 'data-no': t.id }, ...filhos);
  };
  const porId = Object.fromEntries(ts.map(t => [t.id, t]));
  const camadas = h('div', { class: 'rede-camadas' }, cam.map(l => h('div', { class: 'rede-camada' }, l.map(v => (porId[v] ? no(porId[v]) : h('span', { class: 'rede-vao', 'data-vao': v, 'aria-hidden': 'true' }))))));
  const svgId = nid('rd');
  const fios = s('svg', { class: 'rede-fios', 'aria-hidden': 'true', focusable: 'false' });
  const etiquetas = h('div', { class: 'rede-fios-tx', 'aria-hidden': 'true' });
  const caixa = h('div', { class: 'rede-diagrama' }, fios, etiquetas, camadas);
  const rolagem = h('div', { class: 'rede-rolagem' }, caixa);
  // desenha os barbantes a partir das posições medidas (e de novo a cada mudança de tamanho)
  const desenharFios = () => {
    if (!caixa.isConnected) return;
    const base = caixa.getBoundingClientRect(), W = caixa.scrollWidth, H = caixa.scrollHeight;
    if (!base.width) return;
    const ponto = (v, lado) => {
      const el = caixa.querySelector(porId[v] ? `[data-no="${CSS.escape(v)}"]` : `[data-vao="${CSS.escape(v)}"]`); if (!el) return null;
      const q = el.getBoundingClientRect(); return [q.left + q.width / 2 - base.left, (lado === 'cima' ? q.top : q.bottom) - base.top];
    };
    fios.setAttribute('viewBox', `0 0 ${W} ${H}`); fios.setAttribute('width', W); fios.setAttribute('height', H);
    const ponta = (id, cls) => s('marker', { id, viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 6, markerHeight: 6, orient: 'auto-start-reverse', markerUnits: 'strokeWidth' }, s('path', { d: 'M0,0 L10,5 L0,10 z', class: cls }));
    const filhos = [s('defs', {}, ponta(`${svgId}-p`, 'rede-ponta'), ponta(`${svgId}-pc`, 'rede-ponta critica'))];
    const tags = [];
    for (const { d, pts } of caminhos) {
      const ps = [];
      pts.forEach((v, i) => { if (i) ps.push(ponto(v, 'cima')); if (i < pts.length - 1) ps.push(ponto(v, 'baixo')); });
      if (ps.some(p0 => !p0)) continue;
      let dd = `M${ps[0][0].toFixed(1)},${ps[0][1].toFixed(1)}`;
      for (let i = 1; i < ps.length; i++) {
        const [x0, y0] = ps[i - 1], [x1, y1] = ps[i];
        if (i % 2 === 0) { dd += ` L${x1.toFixed(1)},${y1.toFixed(1)}`; continue; } // dentro do vão: reto para baixo
        const m = (y0 + y1) / 2; dd += ` C${x0.toFixed(1)},${m.toFixed(1)} ${x1.toFixed(1)},${m.toFixed(1)} ${x1.toFixed(1)},${(y1 - 1).toFixed(1)}`;
      }
      const c = fioCrit(d);
      filhos.push(s('path', { d: dd, class: `rede-fio${c ? ' critica' : ''}`, 'marker-end': `url(#${svgId}-${c ? 'pc' : 'p'})` }));
      if ((d.tipo || 'TI') !== 'TI' || d.def) {
        const [x0, y0] = ps[0], [x1, y1] = ps[1];
        tags.push(estilo(h('span', { class: `rede-fio-tag${c ? ' critica' : ''}` }, `${siglaDep(d.tipo || 'TI')}${d.def ? ` ${d.def > 0 ? '+' : '−'}${Math.abs(d.def)}` : ''}`), { left: `${((x0 + x1) / 2).toFixed(1)}px`, top: `${((y0 + y1) / 2).toFixed(1)}px` }));
      }
    }
    fios.replaceChildren(...filhos); etiquetas.replaceChildren(...tags);
    // só vira região rolável (com Tab) quando o diagrama não cabe na largura
    if (rolagem.scrollWidth > rolagem.clientWidth + 2) { rolagem.setAttribute('tabindex', '0'); rolagem.setAttribute('role', 'region'); rolagem.setAttribute('aria-label', L('Diagrama de rede (role para os lados)', 'Network diagram (scroll sideways)')); }
    else { rolagem.removeAttribute('tabindex'); rolagem.removeAttribute('role'); rolagem.removeAttribute('aria-label'); }
  };
  if (typeof ResizeObserver !== 'undefined') { const ob = new ResizeObserver(() => { if (!caixa.isConnected) { ob.disconnect(); return; } desenharFios(); }); ob.observe(caixa); }
  const esperar = (n = 0) => { if (caixa.isConnected) { desenharFios(); document.fonts?.ready?.then(desenharFios); } else if (n < 60) requestAnimationFrame(() => esperar(n + 1)); };
  requestAnimationFrame(() => esperar());
  // a chave do cartão, desenhada como um cartão de exemplo
  const chave = h('div', { class: 'rede-chave', 'aria-hidden': 'true' },
    h('span', { class: 'rede-no exemplo' }, h('span', { class: 'rede-no-nome' }, L('tarefa', 'task')),
      h('span', { class: 'rede-no-cedo' }, h('span', { class: 'rede-no-cel' }, L('início cedo', 'early start')), h('span', { class: 'rede-no-cel dur' }, L('duração', 'duration')), h('span', { class: 'rede-no-cel' }, L('fim cedo', 'early finish'))),
      verFolgas ? h('span', { class: 'rede-no-tarde' }, h('span', { class: 'rede-no-cel' }, L('início tarde', 'late start')), h('span', { class: 'rede-no-cel folga' }, L('folga', 'float')), h('span', { class: 'rede-no-cel' }, L('fim tarde', 'late finish'))) : null));
  const rotFig = L(`Diagrama de rede com ${ts.length} tarefas e ${deps.length} ligações: `, `Network diagram with ${ts.length} tasks and ${deps.length} links: `)
    + deps.map(d => `${tx(porId[d.de]?.nome)} → ${tx(porId[d.para]?.nome)} (${tipoDepTx(d.tipo || 'TI')}${d.def ? `, ${defTx(d.def)}` : ''})`).join('; ');
  const fig = h('figure', { class: 'lab-fig rede-fig' }, h('figcaption', {}, L('Diagrama de rede (atividade no nó)', 'Network diagram (activity on node)')),
    h('div', { class: 'lab-carta' }, vo(rotFig), rolagem),
    h('div', { class: 'rede-leg' }, chave,
      h('ul', { class: 'lab-legenda' },
        verCriticas ? h('li', {}, h('i', { class: 'leg-critica', 'aria-hidden': 'true' }), L('caminho crítico (folga 0: atrasou, o fim atrasa)', 'critical path (float 0: if it slips, the finish slips)')) : null,
        h('li', {}, h('i', { class: 'leg-fio', 'aria-hidden': 'true' }), L('seta = “só depois de”', 'arrow = “only after”')),
        verFolgas ? h('li', {}, h('i', { class: 'leg-folga', 'aria-hidden': 'true' }), L(`folga: quantos ${unidade} a tarefa pode atrasar sem mudar o fim`, `float: how many ${unidade} the task can slip without moving the finish`)) : null)),
    chaveSiglas());
  // com três ou mais cartões numa camada, o diagrama precisa da largura toda (o Gantt desce para baixo dele)
  fig.largo = Math.max(...cam.map(l => l.filter(v => porId[v]).length)) >= 3;
  return fig;
}
function APARELHO_REDE(e, disparar, ex, ui) {
  const r = M.calcular.rede(e);
  const nomeT = id => tx(e.tarefas.find(t => t.id === id)?.nome) || id;
  const unidade = un(e, L('dias', 'days'));
  if (r.ciclo) return prancha(L('Cronograma em rede', 'Network schedule'), h('p', { class: 'lab-erro' }, L('A rede tem um círculo de dependências: desfaça a última ligação.', 'The network has a dependency loop: undo the last link.')));
  const verCriticas = mostra(ex, 'criticas') || !usaMeta(ex, 'marcouCriticas');
  const verFolgas = mostra(ex, 'folgas');
  const escalaFim = Math.max(r.fim, e.prazo || 0, ...e.tarefas.map(t => r.LF[t.id] || 0)) || 1;
  // a régua vai sempre um pouco além do fim do projeto (e do prazo): nenhuma barra, folga ou marco encosta na borda
  const passoR = escalaFim > 120 ? 20 : escalaFim > 60 || (estreito() && escalaFim > 30) ? 10 : 5; // no celular, de 10 em 10 (as marcas não se encostam)
  const escala = Math.ceil((escalaFim + passoR * 0.25) / passoR) * passoR;
  const pc = v => `${(v / escala) * 100}%`;
  // Item 11: ligação nova sem formulário. Toca-se na barra da tarefa que vem antes (origem) e depois na da que depende
  // dela (destino); aí aparecem o carimbo do tipo e, à parte, a defasagem. Cada barra é um botão (Tab e Enter) com nome.
  ui.nova = ui.nova && 'para' in ui.nova && ui.nova.v2 ? ui.nova : { v2: true, de: null, para: null, tipo: 'TI', def: 0, defAnt: 0 };
  const nova = ui.nova;
  const ligarPelaBarra = pode(ex, 'ligar');
  const tocarBarra = id => {
    if (!nova.de) { nova.de = id; ui.redesenhar(`liga-${id}`); anunciar(praEntrada(L(`Origem: ${nomeT(id)}. Agora toque no cartão da tarefa que depende dela.`, `From: ${nomeT(id)}. Now tap the card of the task that depends on it.`))); return; }
    if (nova.de === id) { nova.de = null; nova.para = null; ui.redesenhar(`liga-${id}`); anunciar(L('Ligação nova desfeita.', 'New link cleared.')); return; }
    nova.para = id; ui.redesenhar(`nova-tipo-${nova.tipo}`);
    requestAnimationFrame(() => document.querySelector('[data-k="nova-ok"]')?.scrollIntoView({ block: 'nearest' }));
  };
  const rotBarra = t => nova.de === t.id ? L(`: origem da ligação nova (tocar de novo desfaz)`, `: start of the new link (tap again to clear)`)
    : nova.para === t.id ? L(`: destino da ligação nova`, `: end of the new link`)
    : nova.de ? L(`: ligar ${nomeT(nova.de)} → ${tx(t.nome)}`, `: link ${nomeT(nova.de)} → ${tx(t.nome)}`) : L(`: começar uma ligação a partir de ${tx(t.nome)}`, `: start a link from ${tx(t.nome)}`);
  const limpaNova = () => { nova.de = null; nova.para = null; nova.def = 0; nova.defAnt = 0; };
  const compositor = ligarPelaBarra ? h('div', { class: `rede-nova${nova.para ? ' pronta' : ''}`, role: 'group', 'aria-label': L('Ligação nova', 'New link') },
    h('p', { class: 'rede-passo' }, h('span', { class: 'rede-passo-n', 'aria-hidden': 'true' }, nova.para ? '3' : nova.de ? '2' : '1'),
      h('span', {}, !nova.de ? praEntrada(L('Ligação nova: no diagrama, toque no cartão da tarefa que vem antes (ou Tab até ele e Enter).', 'New link: in the diagram, tap the card of the task that comes first (or Tab to it and press Enter).'))
        : !nova.para ? [praEntrada(L('Agora toque no cartão da tarefa que depende de ', 'Now tap the card of the task that depends on ')), h('strong', {}, nomeT(nova.de)), '.']
          : [h('strong', {}, nomeT(nova.de)), ' → ', h('strong', {}, nomeT(nova.para)), L(': escolha o tipo e ligue.', ': choose the type and link.')])),
    nova.para ? carimbos(L('Tipo de dependência', 'Dependency type'), TIPOS_DEP(), nova.tipo, v => { nova.tipo = v; ui.redesenhar(`nova-tipo-${v}`); }, 'nova-tipo') : null,
    nova.para ? h('div', { class: 'rede-defasagem' }, contador(L('Defasagem', 'Lag'), nova.def, v => { nova.def = v; ui.redesenhar(`nova-def-${v > nova.defAnt ? 'mais' : 'menos'}`); nova.defAnt = v; }, 'nova-def',
      { min: -30, max: 30, mostrar: diasTx, ajuda: L('Dias de espera entre as duas; negativa = antecipação.', 'Days of wait between the two; negative = lead.') })) : null,
    nova.de ? h('div', { class: 'rede-nova-botoes' },
      nova.para ? btn(L(`Ligar ${nova.de} → ${nova.para}`, `Link ${nova.de} → ${nova.para}`), () => { const a = { a: 'ligar', de: nova.de, para: nova.para, tipo: nova.tipo, def: nova.def }; limpaNova(); disparar(a, { foco: `liga-${a.para}` }); }, { class: 'forte', 'data-k': 'nova-ok' }) : null,
      btn(L('Cancelar', 'Cancel'), () => { const id = nova.de; limpaNova(); ui.redesenhar(`liga-${id}`); }, { class: 'mini', 'data-k': 'nova-cancelar', 'aria-label': L('Cancelar a ligação nova', 'Cancel the new link') })) : null) : null;
  // Gantt: uma linha por tarefa (nome em HTML, barra em SVG), com a folga em tracejado e a linha do prazo
  const linhas = r.tarefas.map(t => {
    const crit = verCriticas && r.criticas.includes(t.id);
    const comp = e.compressao[t.id] || 0, max = M.helpers.REDE.maxCompressao(e, t.id);
    // a barra é uma tira de papel recortado com sombra; o marco, um losango inteiro de papel amarelo
    const barra = h('div', { class: 'gantt-faixa', 'aria-hidden': 'true' },
      e.prazo ? estilo(h('span', { class: 'gantt-prazo' }), { left: pc(e.prazo) }) : null,
      verFolgas && r.TF[t.id] > 0 ? estilo(h('span', { class: 'gantt-folga' }), { left: pc(r.EF[t.id]), width: pc(r.TF[t.id]) }) : null,
      t.dur > 0 ? estilo(h('span', { class: `gantt-barra${crit ? ' critica' : ''}${t.tirada ? ' tirada' : ''}` }), { left: pc(r.ES[t.id]), width: pc(t.dur) })
        : estilo(h('span', { class: 'gantt-marco' }), { left: pc(r.ES[t.id]) }));
    // item 24 (rodada 5): a linha do Gantt diz só o essencial; as datas cedo e tarde estão no diagrama e na tabela
    const info = [nUn(t.dur, unidade), verFolgas ? L(`folga ${fmt(r.TF[t.id])}`, `float ${fmt(r.TF[t.id])}`) : null].filter(Boolean);
    return h('li', { class: `gantt-linha${crit ? ' critica' : ''}` },
      h('div', { class: 'gantt-rot' }, h('span', { class: 'gantt-nome' }, t.id !== tx(t.nome) ? h('b', { class: 'gantt-id' }, t.id) : null, tx(t.nome), t.tirada ? L(' (cortada)', ' (cut)') : ''),
        h('span', { class: 'gantt-info' }, info.join(' · ')), crit ? h('span', { class: 'visualmente-oculto' }, L(', no caminho crítico', ', on the critical path')) : null),
      h('div', { class: 'gantt-trilho' }, estilo(barra, { '--passo': pc(passoR) })),
      h('div', { class: 'gantt-acoes' },
        max && pode(ex, 'comprimir') ? btn(L(`Comprimir 1 ${unidade.replace(/s$/, '')} (${rs(t.comprimir.custoDia)})`, `Crash 1 ${unidade.replace(/s$/, '')} (${rs(t.comprimir.custoDia)})`), () => disparar({ a: 'comprimir', id: t.id, dias: 1 }), { class: 'mini', disabled: comp >= max || null, 'data-k': `comp-${t.id}`, 'aria-label': `${L('Comprimir 1 dia', 'Crash 1 day')}: ${tx(t.nome)} (${comp}/${max})` }) : null,
        comp && pode(ex, 'descomprimir') ? btn(L(`Desfazer −${comp}`, `Undo −${comp}`), () => disparar({ a: 'descomprimir', id: t.id }), { class: 'mini', 'data-k': `desc-${t.id}`, 'aria-label': `${L('Desfazer compressão', 'Undo crashing')}: ${tx(t.nome)}` }) : null,
        pode(ex, 'marcarCritica') && (ex.permite || usaMeta(ex, 'marcouCriticas')) ? btn(L('É crítica', 'Critical'), () => disparar({ a: 'marcarCritica', id: t.id, v: !e.marcadas[t.id] }), { class: 'mini lab-marca', 'aria-pressed': String(!!e.marcadas[t.id]), 'data-k': `crit-${t.id}`, 'aria-label': `${L('É crítica', 'Critical')}: ${tx(t.nome)}` }) : null));
  });
  // régua: marcas de 10 em 10 numa linha; o prazo numa bandeirinha na linha de baixo (nunca em cima de uma marca)
  const regua = h('div', { class: 'gantt-regua', 'aria-hidden': 'true' },
    h('div', { class: 'gantt-marcas' }, Array.from({ length: Math.floor(escala / passoR) + 1 }, (_, i) => estilo(h('span', { class: i === 0 ? 'zero' : (i * passoR) / escala > 0.97 ? 'fim' : '' }, String(i * passoR)), { left: pc(i * passoR) }))),
    e.prazo ? h('div', { class: 'gantt-prazo-linha' }, estilo(h('span', { class: `prazo${e.prazo / escala > 0.6 ? ' a-esquerda' : ''}` }, L(`prazo: ${nUn(e.prazo, unidade)}`, `deadline: ${nUn(e.prazo, unidade)}`)), { left: pc(e.prazo) })) : null);
  const diagrama = diagramaRede(e, r, { verCriticas, verFolgas, nova, tocar: tocarBarra, rotNo: rotBarra, ligavel: ligarPelaBarra, unidade });
  const gantt = h('figure', { class: 'lab-fig gantt' }, h('figcaption', {}, L(`Cronograma (Gantt), em ${unidade}`, `Schedule (Gantt), in ${unidade}`)),
    h('div', { class: 'lab-carta' }, regua, h('ul', { class: 'gantt-lista' }, linhas)),
    h('ul', { class: 'lab-legenda' }, verCriticas ? h('li', {}, h('i', { class: 'leg-critica', 'aria-hidden': 'true' }), L('caminho crítico', 'critical path')) : null,
      verFolgas ? h('li', {}, h('i', { class: 'leg-folga', 'aria-hidden': 'true' }), L('folga', 'float')) : null, e.prazo ? h('li', {}, h('i', { class: 'leg-prazo', 'aria-hidden': 'true' }), L('prazo', 'deadline')) : null),
    tabelaAlt(L('Datas de cada tarefa', 'Dates of each task'), [L('Tarefa', 'Task'), L('Duração', 'Duration'), L('Início cedo', 'Early start'), L('Fim cedo', 'Early finish'), L('Início tarde', 'Late start'), L('Fim tarde', 'Late finish'), ...(verFolgas ? [L('Folga total', 'Total float'), L('Folga livre', 'Free float')] : []), ...(verCriticas ? [L('Crítica', 'Critical')] : [])],
      r.tarefas.map(t => [tx(t.nome), fmt(t.dur), fmt(r.ES[t.id]), fmt(r.EF[t.id]), fmt(r.LS[t.id]), fmt(r.LF[t.id]), ...(verFolgas ? [fmt(r.TF[t.id]), fmt(r.FF[t.id])] : []), ...(verCriticas ? [r.criticas.includes(t.id) ? L('sim', 'yes') : L('não', 'no')] : [])])));

  // ligações: o tipo escrito por extenso (a sigla vem entre parênteses e a chave fica logo acima da lista)
  const ligacoes = h('details', { class: 'lab-gaveta', 'data-k': 'gav-deps', open: (pode(ex, 'ligar') && (ex.permite || usaMeta(ex, 'ligado', 'depsCertas'))) || null },
    h('summary', {}, L(`Ligações entre tarefas (${e.deps.length})`, `Links between tasks (${e.deps.length})`)),
    h('ul', { class: 'rede-deps' }, e.deps.map(d => h('li', {}, h('span', { class: 'rede-dep-tx' }, h('span', { class: 'rede-dep-de' }, `${nomeT(d.de)} → ${nomeT(d.para)}`),
      h('small', {}, `${tipoDepTx(d.tipo)} (${siglaDep(d.tipo)})${d.def ? `, ${defTx(d.def)}` : ''}`)),
      pode(ex, 'paralelizar') && d.tipo === 'TI' && (ex.permite || usaMeta(ex, 'fimAte')) ? btn(L('Paralelizar', 'Fast-track'), () => { ui.par = `${d.de}>${d.para}`; ui.redesenhar(`par-def-${d.de}-${d.para}`); }, { class: 'mini', 'data-k': `par-${d.de}-${d.para}`, 'aria-label': `${L('Paralelizar', 'Fast-track')}: ${nomeT(d.de)} → ${nomeT(d.para)}` }) : null,
      ui.par === `${d.de}>${d.para}` ? h('div', { class: 'rede-par' }, contador(L('Começar quantos dias depois do início?', 'Start how many days after the start?'), ui.parDef ?? 0, v => { ui.parDef = v; ui.redesenhar(`par-def-${d.de}-${d.para}-${v > (ui.parAnt ?? 0) ? 'mais' : 'menos'}`); ui.parAnt = v; }, `par-def-${d.de}-${d.para}`, { min: 0, max: Math.max(1, (e.tarefas.find(t => t.id === d.de)?.dur || 10)), mostrar: diasTx }),
        btn(L('Paralelizar assim', 'Fast-track like this'), () => { const def = ui.parDef ?? 0; ui.par = null; ui.parDef = null; disparar({ a: 'paralelizar', de: d.de, para: d.para, def }); }, { class: 'mini forte', 'data-k': `par-ok-${d.de}-${d.para}` })) : null,
      pode(ex, 'desligar') ? btn(L('Desligar', 'Unlink'), () => disparar({ a: 'desligar', de: d.de, para: d.para }), { class: 'mini', 'data-k': `desl-${d.de}-${d.para}`, 'aria-label': `${L('Desligar', 'Unlink')}: ${nomeT(d.de)} → ${nomeT(d.para)}` }) : null))));

  const eventos = e.eventos.length ? secao(L('Notícias do cais', 'News from the dock'), h('ul', { class: 'lab-cartoes' }, e.eventos.map(ev => papel(ev.id, { tag: 'li', class: `rede-evento${e.ocorridos.includes(ev.id) ? ' feito' : ''}` },
    h('p', {}, tx(ev.texto)),
    e.ocorridos.includes(ev.id) ? h('p', { class: 'lab-ok' }, L('Já entrou no cronograma.', 'Already in the schedule.'))
      : pode(ex, 'evento') ? btn(L('Pôr no cronograma', 'Put in the schedule'), () => disparar({ a: 'evento', id: ev.id }), { class: 'forte', 'data-k': `ev-${ev.id}` }) : null)))) : null;
  const opcoes = e.opcoes.length ? secao(L('Opções para recuperar o prazo', 'Options to recover the deadline'), h('ul', { class: 'lab-cartoes' }, e.opcoes.map(o => {
    const on = e.aplicadas.includes(o.id);
    return papel(o.id, { tag: 'li', class: `rede-opcao${on ? ' feito' : ''}` }, h('p', { class: 'qd-texto' }, tx(o.nome)),
      h('p', { class: 'lab-ajuda' }, `${L('Custo', 'Cost')}: ${rs(o.custo || 0)}`, o.escopo ? L(' · corta escopo', ' · cuts scope') : ''),
      o.risco ? h('p', { class: 'rede-risco' }, h('strong', {}, L('Risco: ', 'Risk: ')), tx(o.risco)) : null,
      on ? (pode(ex, 'desfazerOpcao') ? btn(L('Desfazer', 'Undo'), () => disparar({ a: 'desfazerOpcao', id: o.id }), { 'data-k': `op-${o.id}` }) : null)
        : pode(ex, 'aplicarOpcao') ? btn(L('Aplicar', 'Apply'), () => disparar({ a: 'aplicarOpcao', id: o.id }), { class: 'forte', 'data-k': `op-${o.id}` }) : null);
  }))) : null;
  const registro = e.mudancas.length ? secao(L('Registro de mudanças', 'Change log'), h('ul', { class: 'lab-cartoes' }, e.mudancas.map(m => papel(m.id, { tag: 'li', class: e.registros.includes(m.id) ? 'feito' : '' },
    h('p', {}, tx(m.texto)), e.registros.includes(m.id) ? h('p', { class: 'lab-ok' }, L('Registrado', 'Logged'))
      : pode(ex, 'registrarMudanca') ? btn(L('Registrar', 'Log it'), () => disparar({ a: 'registrarMudanca', id: m.id }), { 'data-k': `reg-${m.id}` }) : null)))) : null;
  const custos = mostra(ex, 'custos', 'custoAte') || e.multa || e.indireto || e.opcoes.length || e.tarefas.some(t => t.comprimir);
  return prancha(L('Cronograma em rede', 'Network schedule'), eventos,
    numeros(L('O projeto agora', 'The project now'), [
      [L('Fim do projeto', 'Project finish'), nUn(r.fim, unidade), e.prazo != null && r.fim > e.prazo ? 'ruim' : ''],
      e.prazo != null ? [L('Prazo', 'Deadline'), nUn(e.prazo, unidade)] : null,
      e.prazo != null ? [L('Atraso', 'Delay'), r.atraso ? nUn(r.atraso, unidade) : L('nenhum', 'none'), r.atraso ? 'ruim' : 'bom'] : null,
      custos ? [L('Compressões', 'Crashing'), rs(r.custoComp)] : null,
      custos && e.opcoes.length ? [L('Opções', 'Options'), rs(r.custoOpc)] : null,
      custos && (e.multa || e.indireto) ? [L('Multa + indireto do atraso', 'Penalty + overhead of delay'), rs(r.custoAtraso + r.custoIndireto)] : null,
      custos ? [L('Custo total', 'Total cost'), rs(r.custo), 'forte'] : null,
      custos && e.orcamento != null ? [L('Orçamento', 'Budget'), rs(e.orcamento)] : null,
    ]),
    compositor, redeMesa(), ligacoes, opcoes, registro);
  // rodada 7, item 8: no computador, com o diagrama ao lado do Gantt, a chave do cartão e as legendas do diagrama
  // descem para baixo do Gantt, na coluna da direita: as duas colunas terminam perto uma da outra, sem vão de papelão
  function redeMesa() {
    if (diagrama.largo) return h('div', { class: 'rede-mesa empilha' }, diagrama, gantt);
    const extras = matchMedia('(min-width: 1021px)').matches ? [...diagrama.children].filter(c => !c.matches('figcaption, .lab-carta')) : [];
    return h('div', { class: 'rede-mesa' }, diagrama, h('div', { class: 'rede-direita' }, gantt, extras.length ? h('div', { class: 'rede-leg-lado' }, extras) : null));
  }
}

// =================================================================== recursos
function APARELHO_RECURSOS(e, disparar, ex, ui) {
  const r = M.calcular.recursos(e);
  const unidade = un(e, L('dias', 'days'));
  const nomeP = id => tx(e.pessoas.find(p => p.id === id)?.nome) || '—';
  const nDias = Math.max(e.dias, r.fim), largoRec0 = matchMedia('(min-width: 1021px)').matches;
  const W = estreito() ? largSvg(320, 133) : 290, H0 = 144, ml = 28, mr = 4, mt = 30, mb = 20;
  const graficoPessoa = (p, H = H0) => {
    const util = p.cap * e.foco, carga = r.carga[p.id];
    // rodada 7, item 11: o eixo vai até a carga mais alta de verdade, em marcas redondas (de capacidade útil em
    // capacidade útil quando ela é inteira: 0, 6, 12), e nenhuma barra bate no teto
    const pico = Math.max(util, ...carga.filter(Number.isFinite)) || 1;
    const eixoY = Number.isInteger(util) && util > 0 && pico / util <= 4
      ? { passo: util, max: Math.ceil(pico / util - 1e-9) * util }
      : marcasBonitas(0, pico, { maxInt: 4, inteiro: true });
    const maxY = eixoY.max, marcasY = Array.from({ length: Math.round(maxY / eixoY.passo) + 1 }, (_, k) => k * eixoY.passo);
    const bw = (W - ml - mr) / nDias;
    const y = v => esc(v, 0, maxY, H - mb, mt);
    const barras = Array.from({ length: nDias }, (_, i) => i + 1).map(d => {
      const aus = (p.ausente || []).includes(d), sobre = r.sobre[p.id].includes(d);
      return s('g', {}, aus ? s('rect', { x: ml + (d - 1) * bw, y: mt, width: bw, height: H - mb - mt, class: 'rec-ausente' }) : null,
        carga[d] ? s('rect', { x: ml + (d - 1) * bw + 1, y: y(carga[d]), width: Math.max(1, bw - 2), height: H - mb - y(carga[d]), class: `rec-barra${sobre ? ' sobre' : ''}` }) : null,
        // a barra que passa da capacidade diz quanto: o número fica escrito logo acima dela
        carga[d] && carga[d] > util ? s('text', { x: ml + (d - 0.5) * bw, y: y(carga[d]) - 3, class: 'eixo-tx alerta rec-valor', 'text-anchor': 'middle' }, fmt(carga[d])) : null,
        (d === 1 || d % 5 === 0) ? s('text', { x: ml + (d - 0.5) * bw, y: H - 5, class: 'eixo-tx', 'text-anchor': 'middle' }, String(d)) : null);
    });
    const rot = L(`Carga de ${tx(p.nome)} por dia, em horas; capacidade útil ${fmt(util)} h`, `${tx(p.nome)}'s load per day, in hours; usable capacity ${fmt(util)} h`);
    // item 27 (rodada 5): o eixo diz a unidade (h/dia) e a faixa de ausência tem nome na legenda da seção
    const svg = svgFig(rot, W, H, s('text', { x: 0, y: 12, class: 'eixo-tx eixo-un' }, L('h/dia', 'h/day')), eixosMao(ml, mt, W - mr, H - mb),
      marcasY.map(v => s('g', {}, v ? s('line', { x1: ml, x2: W - mr, y1: y(v), y2: y(v), class: 'eixo-grade' }) : null, s('text', { x: ml - 4, y: y(v) + 4, class: 'eixo-tx', 'text-anchor': 'end' }, fmt(v)))),
      s('line', { x1: ml, x2: W - mr, y1: y(util), y2: y(util), class: 'rec-cap' }), marcasY.includes(util) ? null : s('text', { x: ml - 4, y: y(util) + 4, class: 'eixo-tx', 'text-anchor': 'end' }, fmt(util)), barras);
    return { svg, rot, util, carga };
  };
  const pessoas = e.pessoas.map(p => {
    const { svg, rot, util, carga } = graficoPessoa(p);
    const tarefas = e.tarefas.filter(t => t.pessoa === p.id);
    // a ficha da pessoa respira: nome e capacidade no alto, o que sabe e as tarefas em selinhos, o gráfico no meio
    return papel(p.id, { class: `rec-pessoa${r.sobre[p.id].length ? ' sobre' : ''}` },
      h('h3', { class: 'rec-nome' }, tx(p.nome)),
      h('p', { class: 'rec-cap-tx' }, `${fmt(p.cap)} h/${L('dia', 'day')}${e.foco !== 1 ? ` × ${L('foco', 'focus')} ${fmt(e.foco, 2)} = ${fmt(util)} h ${L('úteis', 'usable')}` : ''}`,
        (p.ausente || []).length ? (p.ausente.length === 1 ? L(` · ausente no dia ${p.ausente[0]}`, ` · away on day ${p.ausente[0]}`) : L(` · ausente nos dias ${p.ausente.join(', ')}`, ` · away on days ${p.ausente.join(', ')}`)) : ''),
      h('div', { class: 'lab-carta' }, svg),
      h('p', { class: 'rec-sabe' }, h('span', { class: 'rec-rot' }, L('Sabe', 'Skills')), ...((p.habilidades || []).length ? p.habilidades.map(x0 => selo(x0)) : [selo('—')])),
      r.sobre[p.id].length ? h('p', { class: 'lab-erro' }, r.sobre[p.id].length === 1 ? L(`Sobrecarga no dia ${r.sobre[p.id][0]}`, `Overload on day ${r.sobre[p.id][0]}`) : L(`Sobrecarga nos dias ${r.sobre[p.id].join(', ')}`, `Overload on days ${r.sobre[p.id].join(', ')}`)) : null,
      h('p', { class: 'rec-tarefas' }, h('span', { class: 'rec-rot' }, L('Faz', 'Does')), ...(tarefas.length ? tarefas.map(t0 => selo(tx(t0.nome), 'on')) : [h('span', { class: 'lab-ajuda' }, L('sem tarefas', 'no tasks'))])),
      h('p', { class: 'lab-ajuda rec-util' }, L(`Utilização até o fim: ${pct(r.utilizacao[p.id])}`, `Utilisation to the end: ${pct(r.utilizacao[p.id])}`)),
      tabelaAlt(rot, [L('Dia', 'Day'), L('Horas', 'Hours'), L('Situação', 'Status')], Array.from({ length: nDias }, (_, i) => i + 1).map(d => [String(d), fmt(carga[d]), (p.ausente || []).includes(d) ? L('ausente', 'away') : r.sobre[p.id].includes(d) ? L('sobrecarga', 'overload') : 'ok'])));
  });
  const tarefas = h('ul', { class: 'rec-lista' }, e.tarefas.map(t => {
    const fimT = t.inicio + t.dur - 1;
    const habOk = !t.pessoa || (e.pessoas.find(p => p.id === t.pessoa)?.habilidades || []).includes(t.hab);
    return sanfona(ui, 'rec', t.id, { cls: `rec-tarefa${habOk ? '' : ' alerta'}`, aberta0: e.tarefas[0]?.id,
      cab: tx(t.nome),
      resumo: [selo(t.pessoa ? nomeP(t.pessoa) : L('sem ninguém', 'nobody'), t.pessoa ? 'on' : ''), selo(fimT === t.inicio ? L(`dia ${t.inicio}`, `day ${t.inicio}`) : L(`dias ${t.inicio}–${fimT}`, `days ${t.inicio}–${fimT}`)), !habOk ? selo(L('não sabe fazer', 'lacks the skill'), 'ruim') : null].filter(Boolean),
      corpo: () => { const ajudaT = h('p', { class: 'lab-ajuda' }, `${nUn(t.dur, unidade)} · ${fmt(t.horas_dia)} h/${L('dia', 'day')} · ${L('pede', 'needs')} ${t.hab}`, (t.preds || []).length ? ` · ${L('depois de', 'after')} ${t.preds.map(id => tx(e.tarefas.find(x => x.id === id)?.nome) || id).join(', ')}` : '', ` · ${L('folga', 'float')} ${diasTx(r.folga[t.id] ?? 0)}`);
        return [largoRec0 ? ajudaT : null,
        pode(ex, 'atribuir') ? fichas(L('Quem faz', 'Who does it'), e.pessoas.map(p => [p.id, tx(p.nome), (p.habilidades || []).includes(t.hab) ? null : L('não sabe', 'no skill')]), t.pessoa || null,
          v => disparar(v ? { a: 'atribuir', tarefa: t.id, pessoa: v } : { a: 'soltar', tarefa: t.id }), `pes-${t.id}`, { desmarca: pode(ex, 'soltar') }) : h('p', {}, L('Quem faz: ', 'Who: '), nomeP(t.pessoa)),
        // rodada 8, item 4: fora do computador a carga de quem faz a tarefa aparece logo abaixo da escolha de quem faz
        // (as fichas de todas as pessoas continuam depois da lista)
        !largoRec0 && t.pessoa && e.pessoas.some(p => p.id === t.pessoa) ? h('div', { class: 'rec-carga-tarefa' }, h('p', { class: 'rec-rot' }, L(`Carga de ${nomeP(t.pessoa)} por dia`, `${nomeP(t.pessoa)}'s load per day`)), h('div', { class: 'lab-carta' }, graficoPessoa(e.pessoas.find(p => p.id === t.pessoa), 112).svg)) : null,
        pode(ex, 'mover') ? contador(L('Começa no dia', 'Starts on day'), t.inicio, v => disparar({ a: 'mover', tarefa: t.id, inicio: v }), `ini-${t.id}`, { min: 1, max: Math.max(1, e.dias - t.dur + 1), mostrar: v => L(`dia ${v}`, `day ${v}`) }) : null,
        largoRec0 ? null : ajudaT
      ]; } });
  }));
  const numerosRec = numeros(L('O plano agora', 'The plan now'), [
      [L('Fim', 'Finish'), L(`dia ${r.fim}`, `day ${r.fim}`), e.prazo != null && r.fim > e.prazo ? 'ruim' : ''],
      e.prazo != null ? [L('Prazo', 'Deadline'), L(`dia ${e.prazo}`, `day ${e.prazo}`)] : null,
      [L('Pessoas sobrecarregadas', 'People overloaded'), String(Object.values(r.sobre).filter(l => l.length).length), Object.values(r.sobre).some(l => l.length) ? 'ruim' : 'bom'],
      e.foco !== 1 ? [L('Fator de foco', 'Focus factor'), pct(e.foco)] : null,
    ]);
  // rodada 8, item 4: fora do computador a lista de Tarefas (quem faz e em que dia) abre a prancha; o resumo do plano e
  // as fichas de carga de cada pessoa vêm depois dela
  if (!matchMedia('(min-width: 1021px)').matches) return prancha(L('Equipes e capacidade', 'Teams and capacity'), secao(L('Tarefas', 'Tasks'), tarefas), numerosRec, recMesa(true));
  return prancha(L('Equipes e capacidade', 'Teams and capacity'), numerosRec, recMesa());
  // rodada 7, item 8: no computador as fichas das pessoas ficam à esquerda e a coluna da direita leva as tarefas e,
  // embaixo delas, a legenda dos gráficos (assim as duas colunas terminam juntas, sem um vão de papelão);
  // no celular a legenda vem logo depois das fichas, para o primeiro gráfico aparecer na primeira tela
  function recMesa(soCarga = false) {
    const legenda = h('ul', { class: 'lab-legenda rec-legenda' }, h('li', {}, h('i', { class: 'leg-rec-barra', 'aria-hidden': 'true' }), L('horas no dia', 'hours that day')),
      h('li', {}, h('i', { class: 'leg-rec-sobre', 'aria-hidden': 'true' }), L('sobrecarga (com as horas)', 'overload (hours shown)')),
      h('li', {}, h('i', { class: 'leg-rec-cap', 'aria-hidden': 'true' }), L('capacidade útil', 'usable capacity')),
      e.pessoas.some(p => (p.ausente || []).length) ? h('li', {}, h('i', { class: 'leg-rec-ausente', 'aria-hidden': 'true' }), L('ausente', 'away')) : null);
    const largoRec = matchMedia('(min-width: 1021px)').matches;
    if (soCarga) return secao(L('Carga de cada pessoa', 'Each person\'s load'), h('div', { class: 'rec-pessoas' }, pessoas), legenda);
    return h('div', { class: 'rec-mesa' }, secao(L('Carga de cada pessoa', 'Each person\'s load'), h('div', { class: 'rec-pessoas' }, pessoas), largoRec ? null : legenda),
      h('div', { class: 'rec-direita' }, secao(L('Tarefas', 'Tasks'), tarefas), largoRec ? legenda : null));
  }
}

// =================================================================== riscos
const TIPOS_RISCO = () => ([['risco', L('Risco (ameaça)', 'Risk (threat)')], ['oportunidade', L('Oportunidade', 'Opportunity')], ['problema', L('Problema (já aconteceu)', 'Issue (already happened)')]]);
const NOMES_RESP = () => ({ evitar: L('Evitar', 'Avoid'), mitigar: L('Mitigar', 'Mitigate'), transferir: L('Transferir', 'Transfer'), escalar: L('Escalar', 'Escalate'), aceitar: L('Aceitar', 'Accept'),
  explorar: L('Explorar', 'Exploit'), melhorar: L('Melhorar', 'Enhance'), compartilhar: L('Compartilhar', 'Share'), resolver: L('Resolver', 'Resolve') });
// quem pode ser dono de uma linha do registro quando o cenário não diz: a equipe da obra do porto
const DONOS_PADRAO = ['Otter', 'Davi', 'Lia', 'Marta'];
// texto curto escrito à mão (o gatilho de um risco): fica guardado num bilhete; tocar em "Escrever" abre o campo
function campoTexto(rot, valor, fn, k, ui) {
  ui.escrevendo = ui.escrevendo || {};
  if (!ui.escrevendo[k]) return h('div', { class: 'lab-bilhete' }, h('span', { class: 'lab-escolha-rot' }, rot), valor ? h('span', { class: 'lab-bilhete-tx' }, `“${valor}”`) : null,
    btn(valor ? L('Reescrever', 'Rewrite') : L('Escrever', 'Write'), () => { ui.escrevendo[k] = true; ui.redesenhar(k); }, { class: 'mini', 'data-k': `${k}-abrir`, 'aria-label': `${valor ? L('Reescrever', 'Rewrite') : L('Escrever', 'Write')}: ${rot}` }));
  const id = nid('t');
  const inp = h('input', { type: 'text', id, value: valor ?? '', autocomplete: 'off', 'data-k': k, class: 'lab-num-in longo', onkeydown: ev => { if (ev.key === 'Enter') { ev.preventDefault(); salvar(); } } });
  const salvar = () => { ui.escrevendo[k] = false; fn(inp.value.trim()); };
  setTimeout(() => inp.isConnected && inp.focus(), 0);
  return h('div', { class: 'lab-campo lab-bilhete aberto' }, h('label', { for: id }, rot), h('span', { class: 'lab-num-linha' }, inp, btn([L('Guardar', 'Save'), vo(`: ${rot}`)], salvar, { class: 'mini forte', 'data-k': `${k}-ok` })));
}
const umaColuna = () => matchMedia('(max-width: 900px)').matches;
const NOME_ZONA = () => ({ alta: L('alta', 'high'), media: L('média', 'medium'), baixa: L('baixa', 'low') });
function APARELHO_RISCOS(e, disparar, ex, ui) {
  const R = M.helpers.RISCOS, c = M.calcular.riscos(e);
  const verVme = mostra(ex, 'vme', 'exposicaoAte');
  const n = e.escala;
  const num0 = id => e.itens.findIndex(x => x.id === id) + 1;
  // matriz probabilidade × impacto: zona escrita em cada casa (não só a cor) e os itens como alfinetes numerados
  const casas = [];
  for (let p = n; p >= 1; p--) for (let i = 1; i <= n; i++) {
    const z = M.zonaRisco(p, i, e.zonas);
    const aqui = e.itens.filter(x => R.pEf(x) === p && x.i === i);
    casas.push(h('div', { class: `rk-casa z-${z}`, role: 'img', 'aria-label': `${L('probabilidade', 'probability')} ${p}, ${L('impacto', 'impact')} ${i}: ${L('zona', 'zone')} ${NOME_ZONA()[z]}${aqui.length ? `; ${aqui.map(x => `${L('item', 'item')} ${num0(x.id)}: ${tx(x.texto)}`).join('; ')}` : ''}` },
      h('span', { class: 'rk-z', 'aria-hidden': 'true' }, NOME_ZONA()[z][0].toUpperCase()), aqui.map(x => h('span', { class: `rk-alfinete t-${R.tipoDe(x)}`, 'aria-hidden': 'true' }, String(num0(x.id))))));
  }
  // item 12: cada item avaliado é um alfinete com o MESMO número do registro, espetado na casa dele; os que ainda não têm
  // probabilidade e impacto esperam numa fila embaixo da matriz, também numerados. Num laboratório em que nenhum item
  // pode ganhar casa (só classificar ou só responder), a matriz não aparece: ela ficaria vazia com uma legenda que mente.
  const semCasa = e.itens.filter(x => x.tipo !== 'problema' && R.tipoDe(x) !== 'problema' && !(R.pEf(x) && x.i));
  const temMatriz = pode(ex, 'avaliar') || e.itens.some(x => x.i != null);
  const alfinete = x => h('span', { class: `rk-alfinete t-${R.tipoDe(x)}`, 'aria-hidden': 'true' }, String(num0(x.id)));
  const matriz = !temMatriz ? null : h('figure', { class: 'lab-fig rk-fig' }, h('figcaption', {}, L('Matriz de probabilidade e impacto', 'Probability and impact matrix')),
    h('div', { class: 'rk-matriz-moldura' }, h('p', { class: 'rk-eixo-y' }, L('Probabilidade →', 'Probability →')),
      h('div', { class: 'rk-matriz', role: 'group', 'aria-label': L('Matriz de riscos', 'Risk matrix') }, casas),
      h('div', { class: 'rk-num-x', 'aria-hidden': 'true' }, Array.from({ length: n }, (_, i) => h('span', {}, String(i + 1)))),
      h('p', { class: 'rk-eixo-x' }, L('Impacto →', 'Impact →'))),
    // item 29 (rodada 5): os alfinetes sem casa ficam todos numa linha só; a legenda começa pelo texto e mostra o exemplo depois
    semCasa.length ? h('p', { class: 'rk-fila' }, h('span', { class: 'rk-fila-rot' }, L('Ainda sem casa:', 'Not placed yet:')), h('span', { class: 'rk-fila-pinos' }, semCasa.map(alfinete)),
      vo(semCasa.map(x => `${num0(x.id)}. ${tx(x.texto)}`).join('; '))) : null,
    h('p', { class: 'lab-ajuda rk-leg' }, L('Cada alfinete numerado é o item de mesmo número no registro (exemplo: ', 'Each numbered pin is the item with the same number in the register (example: '),
      h('span', { class: 'rk-chave', 'aria-hidden': 'true' }, h('span', { class: 'rk-alfinete t-risco' }, '1')), vo(L('alfinete 1', 'pin 1')),
      L(' = item 1). Letra no canto da casa: A = zona alta, M = média, B = baixa.', ' = item 1). Corner letter: H = high zone, M = medium, L = low.')));
  const donos = e.donos ? e.donos.map(d => tx(d)) : DONOS_PADRAO;
  const itens = h('ol', { class: 'rk-itens' }, e.itens.map((x, k) => {
    const tipo = R.tipoDe(x), v = R.vme(x), v0 = R.vme(x, false);
    const resp = M.RESPOSTAS[pode(ex, 'classificar') && x.tipo_certo ? x.tipo : tipo] || []; // sem classificar no laboratório, vale o tipo do cenário
    const z = M.zonaRisco(R.pEf(x), x.i, e.zonas);
    const nomeTipo = Object.fromEntries(TIPOS_RISCO().map(([a0, b0]) => [a0, b0]));
    return sanfona(ui, 'rk', x.id, { cls: `rk-item t-${x.tipo || 'novo'}`, aberta0: e.itens[0]?.id,
      cab: [h('span', { class: 'rk-n', 'aria-hidden': 'true' }, `${k + 1}`), tx(x.texto)],
      resumo: [x.tipo ? selo(nomeTipo[x.tipo], 'on') : null, x.resposta ? selo(NOMES_RESP()[x.resposta], 'carimbado') : null, x.dono ? selo(`${L('dono', 'owner')}: ${x.dono}`) : null,
        z && (pode(ex, 'avaliar') || verVme) ? selo(`${L('zona', 'zone')} ${NOME_ZONA()[z]}`, `z-${z}`) : null].filter(Boolean),
      corpo: () => [
        typeof x.prob === 'number' || typeof x.valor === 'number' ? h('p', { class: 'lab-ajuda' }, typeof x.prob === 'number' ? `${L('chance', 'chance')} ${pct(x.prob)}` : '', typeof x.valor === 'number' ? ` · ${L('valor', 'value')} ${rs(Math.abs(x.valor))}` : '') : null,
        pode(ex, 'classificar') && x.tipo_certo ? carimbos(L('Isto é um…', 'This is a…'), TIPOS_RISCO(), x.tipo || null, v1 => v1 && disparar({ a: 'classificar', id: x.id, tipo: v1 }), `tipo-${x.id}`) : null,
        pode(ex, 'avaliar') && tipo !== 'problema' ? h('div', { class: 'rk-avaliar' },
          fichas(L('Probabilidade', 'Probability'), Array.from({ length: n }, (_, i) => [i + 1, String(i + 1)]), x.p ?? null, v1 => disparar({ a: 'avaliar', id: x.id, p: +v1, i: x.i ?? 1 }), `p-${x.id}`, { estilo: 'numero' }),
          fichas(L('Impacto', 'Impact'), Array.from({ length: n }, (_, i) => [i + 1, String(i + 1)]), x.i ?? null, v1 => disparar({ a: 'avaliar', id: x.id, p: x.p ?? R.pEf(x) ?? 1, i: +v1 }), `i-${x.id}`, { estilo: 'numero' })) : null,
        pode(ex, 'responder') && resp.length ? carimbos(L('Resposta', 'Response'), resp.map(r0 => [r0, NOMES_RESP()[r0], x.custos?.[r0] ? rs(x.custos[r0]) : null]), x.resposta || null, v1 => disparar({ a: 'responder', id: x.id, r: v1 || null }), `resp-${x.id}`, { desmarca: true }) : null,
        pode(ex, 'dono') && (ex.permite || usaMeta(ex, 'todosComDono')) ? fichas(L('Dono', 'Owner'), donos.map(d => [d, d]), x.dono || null, v1 => disparar({ a: 'dono', id: x.id, quem: v1 || null }), `dono-${x.id}`, { desmarca: true }) : null,
        pode(ex, 'gatilho') && ex.permite ? campoTexto(L('Gatilho (sinal de que vai acontecer)', 'Trigger (sign it\'s about to happen)'), x.gatilho, v1 => disparar({ a: 'gatilho', id: x.id, v: v1 }, { foco: `gat-${x.id}-abrir` }), `gat-${x.id}`, ui) : null,
        h('p', { class: 'rk-res' }, z ? `${L('Zona', 'Zone')} ${NOME_ZONA()[z]}` : (pode(ex, 'avaliar') ? L('Ainda não avaliado', 'Not assessed yet') : ''),
          verVme && v != null && tipo !== 'problema' ? `${z || pode(ex, 'avaliar') ? ' · ' : ''}VME ${rs(v0)}${x.resposta && v !== v0 ? ` → ${rs(v)} ${L('com a resposta', 'with the response')}` : ''}` : ''),
      ] });
  }));
  const lado = [verVme || e.orcamento != null ? numeros(L('Exposição', 'Exposure'), [
        verVme ? [L('VME das ameaças sem resposta', 'EMV of threats, no response'), rs(c.vmeInicial)] : null,
        verVme ? [L('VME residual das ameaças', 'Residual EMV of threats'), rs(c.vmeResidual)] : null,
        [L('Custo das respostas', 'Cost of responses'), rs(c.custoRespostas)],
        e.orcamento != null ? [L('Orçamento para respostas', 'Budget for responses'), rs(e.orcamento), c.custoRespostas > e.orcamento ? 'ruim' : ''] : null,
        verVme ? [L('Exposição total (|VME residual| + custo)', 'Total exposure (|residual EMV| + cost)'), rs(c.exposicao), 'forte'] : null,
        verVme && c.oportunidades ? [L('VME das oportunidades', 'EMV of opportunities'), rs(c.oportunidades)] : null,
      ]) : null,
    pode(ex, 'reserva') && (ex.permite || usaMeta(ex, 'reservaEntre')) ? (() => { const mx = escalaReais(ex, 'reservaEntre', Math.max(10000, Math.abs(c.vmeInicial || 0) * 1.5));
      return alavanca(L('Reserva de contingência', 'Contingency reserve'), e.reserva, v => disparar({ a: 'reserva', v }), 'reserva', { max: mx, passo: passoRedondo(mx, ex, 'reservaEntre'), mostrar: rs }); })() : null].filter(Boolean);
  const registro = secao(L('Registro', 'Register'), itens);
  // sem painel de exposição, o registro sobe para o lado da matriz (nada de meia prancha vazia)
  const titulo = matriz ? L('Registro e matriz de riscos', 'Risk register and matrix') : L('Registro de riscos', 'Risk register');
  if (!matriz) return prancha(titulo, lado.length ? h('div', { class: 'rk-lado rk-lado-largo' }, lado) : null, registro);
  // rodada 8: o registro (onde se avalia e carimba) vem antes do painel de exposição: no computador ele ocupa a coluna
  // ao lado da matriz; no celular vem logo depois da matriz
  return prancha(titulo,
    lado.length ? (matchMedia('(min-width: 1021px)').matches
      // no computador o painel de exposição fica embaixo da matriz (as duas colunas terminam perto uma da outra)
      ? h('div', { class: 'rk-mesa' }, h('div', { class: 'rk-lado' }, matriz, ...lado), h('div', { class: 'rk-lado' }, registro))
      // rodada 8, item 3: no celular (uma coluna só) o registro, com o primeiro risco aberto, vem antes da matriz, para os
      // botões de probabilidade e impacto aparecerem na primeira tela; a matriz mostra o resultado logo depois
      : umaColuna() ? h('div', { class: 'rk-mesa' }, registro, matriz, ...lado)
        : h('div', { class: 'rk-mesa' }, matriz, h('div', { class: 'rk-lado' }, registro, ...lado)))
      : h('div', { class: 'rk-mesa com-registro' }, ...(umaColuna() ? [registro, matriz] : [matriz, registro])));
}

// =================================================================== processo
const TIPOS_ETAPA = () => ([['valor', L('Agrega valor', 'Adds value')], ['necessaria', L('Necessária, sem valor', 'Necessary, no value')], ['desperdicio', L('Desperdício', 'Waste')]]);
function APARELHO_PROCESSO(e, disparar, ex, ui) {
  const P = M.helpers.PROCESSO, c = M.calcular.processo(e);
  const unidade = un(e, 'min');
  const nomeE = id => tx(P.etapa(e, id)?.nome) || id;
  const ativas = P.ativas(e);
  const juntadaEm = id => e.juntadas.find(([, b]) => b === id)?.[0];
  // diagrama com raias (BPMN simples): na tela larga as raias são faixas deitadas; no celular, colunas em pé
  // sempre em pé: raias são colunas e o pedido desce; etapas em paralelo ficam na mesma linha
  const vertical = true;
  const raias = e.raias;
  const nR = Math.max(1, raias.length);
  const posR = id => Math.max(0, raias.findIndex(r => r.id === id));
  const linhaDe = {};
  let nLinhas = 0;
  for (const x of ativas) {
    const par = e.paralelos.find(pp => pp.includes(x.id));
    const outro = par && (par[0] === x.id ? par[1] : par[0]);
    linhaDe[x.id] = outro != null && linhaDe[outro] != null ? linhaDe[outro] : nLinhas++;
  }
  // letra do diagrama: ~13 px na tela (o SVG é desenhado na largura em que vai aparecer)
  const larguraMax = estreito() ? Math.max(220, Math.min(360, (window.innerWidth || 390) - 88)) : 660;
  const faixa = Math.min(170, (larguraMax - 4) / nR);
  // na raia estreita (celular pequeno) a letra encolhe um pouco para a palavra mais comprida caber na coluna
  const palavras = [...ativas.map(x => nomeE(x.id)), ...raias.map(r0 => tx(r0.nome))].flatMap(t => String(t).split(/\s+/));
  const largPal = Math.max(1, ...palavras.map(w => medeTx(w, 14.5, 700, '--sans')));
  const fs = estreito() ? Math.max(11.5, Math.min(14.5, (14.5 * (faixa - 14)) / largPal)) : 14, lh = fs + 2;
  const maxCar = Math.max(7, Math.floor((faixa - 12) / (fs * 0.56)));
  // palavra que ainda assim não cabe é partida com hífen
  const parte = (w, max) => (w.length <= max + 1 ? [w] : [`${w.slice(0, max - 1)}-`, ...parte(w.slice(max - 1), max)]);
  const quebra = (t, max, nmax = 4) => { const pal = String(t).split(/\s+/).flatMap(w => parte(w, max)); const ls = ['']; for (const p of pal) { if ((ls.at(-1) + ' ' + p).trim().length > max && ls.at(-1)) ls.push(p); else ls[ls.length - 1] = (ls.at(-1) + ' ' + p).trim(); } return ls.length > nmax ? [...ls.slice(0, nmax - 1), `${ls.slice(nmax - 1).join(' ').slice(0, max - 1)}…`] : ls; };
  const ehTarefa = x => !(x.tipo || 'tarefa').startsWith('evento') && !(x.tipo || '').startsWith('gateway');
  const maxLinhas = Math.max(2, ...ativas.filter(ehTarefa).map(x => quebra(nomeE(x.id), maxCar).length));
  const raiaLinhas = Math.max(1, ...raias.map(r0 => quebra(tx(r0.nome), maxCar, 2).length));
  const cab = 10 + raiaLinhas * lh, alt = Math.max(34 + 2 * lh, maxLinhas * lh + 12), vao = 26;
  // cada linha tem a altura do que leva: evento e losango (com o nome embaixo, inteiro) ocupam menos que uma tarefa,
  // e assim as raias não sobram vazias embaixo
  // raia larga (computador): o nome do evento ou do losango vai ao lado dele, e a linha fica baixinha
  const aoLado = faixa >= 150, carLado = Math.max(7, Math.floor((faixa / 2 + 4) / (fs * 0.56)));
  const linhasDe = x => quebra(nomeE(x.id), aoLado ? carLado : maxCar, 5);
  const precisa = x => (ehTarefa(x) ? alt : aoLado ? Math.max(34, linhasDe(x).length * (lh - 1) + 8) : 32 + linhasDe(x).length * (lh - 1) + 6);
  const altLinha = Array.from({ length: Math.max(1, nLinhas) }, (_, r0) => Math.max(30, ...ativas.filter(x => linhaDe[x.id] === r0).map(precisa)));
  const topo = []; altLinha.reduce((y0, a0, i) => { topo[i] = y0; return y0 + a0 + vao; }, cab + vao / 2);
  const W = faixa * nR + 4, H = topo.at(-1) + altLinha.at(-1) + vao / 2 + 4;
  // duas etapas na mesma linha e na mesma raia: uma vai um pouco para cada lado
  const desvio = x => { const mesma = ativas.filter(y => linhaDe[y.id] === linhaDe[x.id] && y.raia === x.raia); return mesma.length > 1 ? (mesma.indexOf(x) - 0.5) * faixa * 0.45 : 0; };
  const centro = x => [faixa * posR(x.raia) + faixa / 2 + 2 + desvio(x), topo[linhaDe[x.id]] + altLinha[linhaDe[x.id]] / 2];
  const cimaDe = x => (ehTarefa(x) ? centro(x)[1] - alt / 2 : aoLado ? centro(x)[1] - 16 : topo[linhaDe[x.id]]);
  const baixoDe = x => (ehTarefa(x) ? centro(x)[1] + alt / 2 : aoLado ? centro(x)[1] + 14 : topo[linhaDe[x.id]] + precisa(x));
  const formas = ativas.map(x => {
    const [cx, cy] = centro(x), tipo = x.tipo || 'tarefa', y0 = topo[linhaDe[x.id]];
    const larg = faixa - 8;
    const linhasTx = ehTarefa(x) ? quebra(nomeE(x.id), maxCar) : linhasDe(x);
    let forma;
    const fy = aoLado && !ehTarefa(x) ? cy - 16 : y0; // no lado, a figura fica no meio da linha
    const fx = aoLado && !ehTarefa(x) ? cx - faixa / 2 + 26 : cx;
    if (tipo.startsWith('evento')) forma = s('circle', { cx: fx, cy: fy + 15, r: 13, class: `bp-evento ${tipo}` });
    else if (tipo.startsWith('gateway')) forma = s('g', {}, s('rect', { x: fx - 12, y: fy + 4, width: 24, height: 24, class: 'bp-gateway', transform: `rotate(45 ${fx} ${fy + 16})` }), s('text', { x: fx, y: fy + 22, class: 'bp-sinal', 'text-anchor': 'middle' }, tipo === 'gateway_paralelo' ? '+' : '×'));
    else forma = s('rect', { x: cx - larg / 2, y: cy - alt / 2, width: larg, height: alt, rx: 8, class: `bp-tarefa${e.paralelos.some(p => p.includes(x.id)) ? ' paralela' : ''}` });
    const rotulo = ehTarefa(x) ? s('text', { x: cx, y: cy - ((linhasTx.length - 1) * lh) / 2 + fs * 0.35, class: 'bp-tx', 'font-size': fs, 'text-anchor': 'middle' }, linhasTx.map((l, i) => s('tspan', { x: cx, dy: i ? lh : 0 }, l)))
      : aoLado ? s('text', { x: fx + 22, y: cy - ((linhasTx.length - 1) * (lh - 1)) / 2 + fs * 0.35, class: 'bp-tx', 'font-size': fs - 1 }, linhasTx.map((l, i) => s('tspan', { x: fx + 22, dy: i ? lh - 1 : 0 }, l)))
      : s('text', { x: cx, y: y0 + 32 + fs * 0.8, class: 'bp-tx', 'font-size': fs - 1, 'text-anchor': 'middle' }, linhasTx.map((l, i) => s('tspan', { x: cx, dy: i ? lh - 1 : 0 }, l)));
    return s('g', {}, forma, rotulo);
  });
  const setas = [];
  for (let r = 1; r < nLinhas; r++) {
    const de = ativas.filter(x => linhaDe[x.id] === r - 1), para = ativas.filter(x => linhaDe[x.id] === r);
    for (const a of de) for (const b of para) {
      const xDe = x => (aoLado && !ehTarefa(x) ? centro(x)[0] - faixa / 2 + 26 : centro(x)[0]);
      // item 18 (rodada 5): de evento ou losango com o nome ao lado, a seta desce reta (à esquerda do nome) até passar
      // do fim do nome, e só então faz a curva: nunca corre por baixo do rótulo
      const nA = aoLado && !ehTarefa(a) ? linhasDe(a).length : 0;
      const fimNome = nA ? centro(a)[1] + ((nA - 1) * (lh - 1)) / 2 + fs * 0.35 + 7 : -Infinity;
      const x1 = xDe(a), x2 = xDe(b), y0 = baixoDe(a), y1 = x1 !== x2 ? Math.max(y0, fimNome) : y0, y2 = cimaDe(b) - 2, meio = (y1 + y2) / 2;
      // ramos de um paralelo (abrindo ou juntando): saem e entram pelo lado do losango em ângulo reto, um barbante
      // para cada ramo, sem correrem um por cima do outro
      const gyDe = x => (aoLado ? centro(x)[1] : topo[linhaDe[x.id]] + 16);
      let d0;
      // o tronco horizontal passa abaixo do nome do losango que abre e acima do nome do que junta
      if (a.tipo === 'gateway_paralelo' && para.length > 1) { const yh = Math.min(y2 - 10, Math.max(baixoDe(a), aoLado ? gyDe(a) + 16 : baixoDe(a)) + 6); d0 = `M${x1},${aoLado ? gyDe(a) + 12 : baixoDe(a)} V${yh} H${x2} V${y2}`; }
      else if (b.tipo === 'gateway_paralelo' && de.length > 1) { const yj = cimaDe(b) - 10; d0 = `M${x1},${baixoDe(a)} V${yj} H${x2} V${cimaDe(b) - 2}`; }
      else d0 = `M${x1},${y0}${y1 > y0 ? ` L${x1},${y1}` : ''} C${x1},${meio} ${x2},${meio} ${x2},${y2}`;
      // rodada 7, item 9: todo fluxo de sequência é seta sólida (tracejado, em BPMN, é mensagem entre piscinas);
      // a passagem de bastão (troca de raia) ganha cor própria e um bastão no meio do caminho
      const troca = a.raia !== b.raia;
      setas.push(s('path', { d: d0, class: `bp-seta${troca ? ' passagem' : ''}`, 'marker-end': `url(#${troca ? 'bp-ponta-passa' : 'bp-ponta'})` }));
      if (troca) setas.push(s('rect', { x: x2 - 3.5, y: y2 - 22, width: 7, height: 13, rx: 3.5, class: 'bp-bastao' }));
    }
  }
  // Item 28 (rodada 5): os gateways com os ramos de verdade. A decisão (×) diz "sim" na seta que segue e tem o ramo
  // "não", que volta para a tarefa de antes (pedir o que falta e refazer). O paralelo (+) abre os ramos que estão lado a
  // lado e a junção os recebe. O que o mapa ainda tem de errado (decisão sem nada antes, paralelo que abre um caminho só,
  // paralelo que abre e não fecha) aparece escrito acima do desenho, como "mapa como está agora".
  const GUIA = 40; // calha à esquerda das raias, por onde passa o ramo "não"
  const fxDe = x => (aoLado && !ehTarefa(x) ? centro(x)[0] - faixa / 2 + 26 : centro(x)[0]);
  const ramos = [], avisosBp = [];
  let nParalelo = 0;
  ativas.forEach((x, i) => {
    if (x.tipo === 'gateway_exclusivo') {
      const antes = ativas.slice(0, i).reverse().find(ehTarefa);
      // "sim" em cada seta que sai da decisão
      const prox = ativas.filter(y => linhaDe[y.id] === linhaDe[x.id] + 1);
      if (prox.length) { const gx = fxDe(x), y0 = baixoDe(x); ramos.push(s('text', { x: gx - 6, y: y0 + 13, class: 'bp-ramo', 'text-anchor': 'end', 'font-size': fs - 1 }, L('sim', 'yes'))); }
      if (!antes) { avisosBp.push(L(`A decisão “${nomeE(x.id)}” não tem uma tarefa antes dela para decidir.`, `The decision “${nomeE(x.id)}” has no task before it to decide on.`)); return; }
      const [gx, gyc] = [fxDe(x), aoLado ? centro(x)[1] : topo[linhaDe[x.id]] + 16];
      const [tcx, tcy] = centro(antes), tl = tcx - (faixa - 8) / 2;
      const sai = Math.min(gx - 46, tl - 12, -GUIA + 12);
      ramos.push(s('path', { d: `M${gx - 12},${gyc} H${sai} V${tcy} H${tl - 2}`, class: 'bp-seta bp-nao', 'marker-end': 'url(#bp-ponta)' }),
        s('text', { x: (gx - 12 + sai) / 2, y: gyc - 6, class: 'bp-ramo nao', 'text-anchor': 'middle', 'font-size': fs - 1 }, L('não', 'no')));
    }
    if (x.tipo === 'gateway_paralelo') {
      const abre = nParalelo++ % 2 === 0, r0 = linhaDe[x.id];
      const vizinhos = ativas.filter(y => linhaDe[y.id] === r0 + (abre ? 1 : -1)).length;
      if (vizinhos < 2) avisosBp.push(abre ? L(`“${nomeE(x.id)}” abre um caminho só: as tarefas que correm juntas ficam lado a lado logo depois dele.`, `“${nomeE(x.id)}” opens a single path: the tasks that run together sit side by side right after it.`)
        : L(`“${nomeE(x.id)}” recebe um caminho só: a junção espera os ramos que a divisão abriu.`, `“${nomeE(x.id)}” receives a single path: the join waits for the branches the split opened.`));
    }
  });
  if (nParalelo % 2) avisosBp.push(L('Um gateway paralelo abre os ramos e nenhum outro os fecha.', 'A parallel gateway opens branches and none closes them.'));
  const faixas = raias.map((r0, k) => s('g', {}, vertical ? s('rect', { x: 2 + faixa * k, y: 0, width: faixa, height: H, class: `bp-raia r${k % 2}` }) : s('rect', { x: 0, y: 2 + faixa * k, width: W, height: faixa, class: `bp-raia r${k % 2}` }),
    vertical ? s('text', { x: 2 + faixa * k + faixa / 2, y: 6 + fs, class: 'bp-raia-tx', 'font-size': fs, 'text-anchor': 'middle' }, quebra(tx(r0.nome), maxCar, 2).map((l, i) => s('tspan', { x: 2 + faixa * k + faixa / 2, dy: i ? lh : 0 }, l))) : s('text', { x: 10, y: 2 + faixa * k + faixa / 2 + 5, class: 'bp-raia-tx' }, quebra(tx(r0.nome), 11).map((l, i) => s('tspan', { x: 10, dy: i ? 15 : 0 }, l)))));
  const rotDiag = L(`Mapa do processo com ${raias.length} raias e ${ativas.length} etapas, na ordem: `, `Process map with ${raias.length} lanes and ${ativas.length} steps, in order: `) + ativas.map(x => `${nomeE(x.id)} (${tx(raias[posR(x.raia)]?.nome)})`).join(', ');
  // rodada 8, item 2: no celular o mapa vem numa janela baixa (com "Ver o mapa inteiro"), para a lista de Etapas
  // começar na primeira tela logo depois dele; os erros de desenho e a legenda vêm depois das etapas
  const recolheMapa = estreito() && !ui.bpMapa;
  const diagrama = h('figure', { class: `lab-fig bp-fig${vertical ? ' vertical' : ''}${recolheMapa ? ' recolhida' : ''}` }, h('figcaption', { class: estreito() ? 'visualmente-oculto' : null }, L('Mapa do processo (raias)', 'Process map (swimlanes)')),
    h('div', { class: 'lab-carta' }, svgFig(rotDiag + (avisosBp.length ? `. ${L('Erros', 'Errors')}: ${avisosBp.join(' ')}` : ''), W + GUIA, H, s('defs', {}, s('marker', { id: 'bp-ponta', viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse' }, s('path', { d: 'M0,0 L10,5 L0,10 z', class: 'bp-ponta' })),
        s('marker', { id: 'bp-ponta-passa', viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 6, markerHeight: 6, orient: 'auto-start-reverse' }, s('path', { d: 'M0,0 L10,5 L0,10 z', class: 'bp-ponta passa' }))),
      s('g', { transform: `translate(${GUIA} 0)` }, faixas, setas, ramos, formas))),
    estreito() ? btn(ui.bpMapa ? L('Recolher o mapa', 'Fold the map') : L('Ver o mapa inteiro', 'See the whole map'), () => { ui.bpMapa = !ui.bpMapa; ui.redesenhar('bp-mapa'); }, { class: 'mini bp-mapa-btn', 'data-k': 'bp-mapa', 'aria-expanded': String(!!ui.bpMapa) }) : null);
  // o que o mapa ainda tem de errado e a legenda do desenho
  const extrasMapa = [avisosBp.length ? h('div', { class: 'bp-avisos' }, h('p', {}, h('strong', {}, L('Mapa como está agora, ainda com erros de desenho:', 'The map as it is now, still with drawing errors:'))), h('ul', {}, avisosBp.map(t => h('li', {}, t)))) : null,
    h('ul', { class: 'lab-legenda' }, h('li', {}, h('i', { class: 'leg-passagem', 'aria-hidden': 'true' }), L('passagem de bastão (troca de raia): seta sólida com o bastão', 'handoff (lane change): solid arrow with the baton')),
      ativas.some(x => x.tipo === 'gateway_exclusivo') ? h('li', {}, h('i', { class: 'leg-gw', 'aria-hidden': 'true' }, '×'), L('decisão: segue um caminho só (sim ou não)', 'decision: only one path goes on (yes or no)')) : null,
      ativas.some(x => x.tipo === 'gateway_paralelo') ? h('li', {}, h('i', { class: 'leg-gw', 'aria-hidden': 'true' }, '+'), L('paralelo: abre todos os ramos; na junção, espera todos', 'parallel: opens every branch; at the join, waits for all')) : null)];
  // linha do tempo do fluxo de valor: espera em cima, trabalho embaixo, uma coluna por etapa
  const blocos = c.blocos;
  const totalT = Math.max(1, c.lead);
  // rodada 7, item 10: cada etapa diz quanto espera (em cima, amarelo) e quanto é trabalhada (embaixo, azul), em
  // minutos escritos junto das barras; o número da etapa (o mesmo da lista "Etapas") fica embaixo da coluna dela, e
  // uma chave no pé soma o tempo de atravessamento; a frase abaixo do desenho dá os dois totais
  const Wl = estreito() ? largSvg(600, 70) : 580, Hl = 122, yE = 18, yT = 40, hb = 18;
  const xl = v => (v / totalT) * Wl;
  let xAc = 0; const inicioDe = {}, numerosEm = new Map();
  const nEtapa = id => ativas.findIndex(x => x.id === id) + 1;
  const rotMin = (cx, y, v, cls = '') => s('text', { x: cx, y, class: `eixo-tx vsm-min${cls}`, 'text-anchor': 'middle' }, fmt(v));
  const colunasVsm = blocos.map(b => {
    // a segunda etapa de um par em paralelo começa junto com a primeira (desenhada mais fina, por baixo)
    const par = e.paralelos.find(pp => pp.includes(b.id)), outro = par && (par[0] === b.id ? par[1] : par[0]);
    const segunda = !!outro && inicioDe[outro] != null; const ini = segunda ? inicioDe[outro] : xAc; inicioDe[b.id] = ini;
    const x0 = xl(ini), we = xl(b.espera), wt = xl(b.tp); xAc = Math.max(xAc, ini + b.espera + b.tp);
    const k0 = Math.round(ini * 1000);
    // etapa sem espera e sem trabalho (evento, losango) não ocupa tempo: não ganha coluna nem número
    if (!(b.espera + b.tp > 0)) return null;
    numerosEm.set(k0, { x: x0, w: Math.max(numerosEm.get(k0)?.w || 0, we + wt), n: [...(numerosEm.get(k0)?.n || []), nEtapa(b.id)] });
    const nome = s('title', {}, `${nEtapa(b.id)}. ${nomeE(b.id)}: ${L('espera', 'wait')} ${fmt(b.espera)} ${unidade}, ${L('trabalho', 'work')} ${fmt(b.tp)} ${unidade}`);
    if (segunda) return s('g', { opacity: 0.85 }, nome, we > 0 ? s('rect', { x: x0, y: yE + hb - 6, width: we, height: 6, class: 'vsm-espera' }) : null, wt > 0 ? s('rect', { x: x0 + we, y: yT + hb - 6, width: Math.max(1.5, wt), height: 6, class: 'vsm-trabalho' }) : null);
    return s('g', {}, nome, we > 0 ? s('rect', { x: x0, y: yE, width: we, height: hb, class: 'vsm-espera' }) : null, wt > 0 ? s('rect', { x: x0 + we, y: yT, width: Math.max(1.5, wt), height: hb, class: 'vsm-trabalho' }) : null,
      we > 0 ? rotMin(x0 + we / 2, yE - 4, b.espera) : null, wt > 0 ? rotMin(x0 + we + Math.max(1.5, wt) / 2, yT + hb + 12, b.tp) : null,
      s('line', { x1: x0, x2: x0, y1: yE - 2, y2: yT + hb + 16, class: 'vsm-divisa' }));
  });
  // o número da etapa vem num selo redondo, igual ao da lista "Etapas" (não se confunde com os minutos)
  const nums = [...numerosEm.values()].map(q => { const cx = Math.max(10, Math.min(Wl - 10, q.x + q.w / 2)), rx = q.n.length > 1 ? 7 + q.n.length * 6 : 9;
    return s('g', { class: 'vsm-selo' }, s('rect', { x: cx - rx, y: 76, width: rx * 2, height: 18, rx: 9 }), s('text', { x: cx, y: 89, 'text-anchor': 'middle' }, q.n.join('+'))); });
  const fimX = xl(xAc + (c.esperaLote || 0));
  const chave = s('g', { class: 'vsm-chave' }, s('path', { d: `M1,98 V103 H${fimX - 1} V98` }),
    s('text', { x: fimX / 2, y: 118, class: 'eixo-tx vsm-total', 'text-anchor': 'middle' }, L(`lead time ${fmt(c.lead)} ${unidade}`, `lead time ${fmt(c.lead)} ${unidade}`)));
  const vsm = svgFig(L(`Linha do tempo do fluxo de valor: espera e trabalho de cada etapa; lead time ${fmt(c.lead)} ${unidade}, tempo de processo ${fmt(c.tp)} ${unidade}`, `Value stream timeline: wait and work of each step; lead time ${fmt(c.lead)} ${unidade}, process time ${fmt(c.tp)} ${unidade}`), Wl, Hl,
    colunasVsm,
    c.esperaLote ? s('g', {}, s('rect', { x: xl(xAc), y: yE, width: xl(c.esperaLote), height: hb, class: 'vsm-lote' }), rotMin(xl(xAc) + xl(c.esperaLote) / 2, yE - 4, c.esperaLote)) : null,
    nums, chave);
  const linhaTempo = h('figure', { class: 'lab-fig' }, h('figcaption', {}, L('Onde o pedido passa o tempo', 'Where the order spends its time')),
    h('div', { class: 'lab-carta' }, vsm),
    h('p', { class: 'vsm-totais' }, L('Tempo de atravessamento (lead time): ', 'Lead time: '), h('strong', {}, `${fmt(c.lead)} ${unidade}`), ' · ', L('tempo de processo (trabalho): ', 'process time (work): '), h('strong', {}, `${fmt(c.tp)} ${unidade}`), ` (${pct(c.eficiencia, 1)})`),
    h('ul', { class: 'lab-legenda' }, h('li', {}, h('i', { class: 'leg-espera', 'aria-hidden': 'true' }), L(`esperando (${unidade})`, `waiting (${unidade})`)), h('li', {}, h('i', { class: 'leg-trabalho', 'aria-hidden': 'true' }), L(`sendo trabalhado (${unidade})`, `being worked on (${unidade})`)), h('li', {}, h('b', { class: 'vsm-n-leg', 'aria-hidden': 'true' }, '2'), L('número da etapa na lista “Etapas”', 'step number in the “Steps” list')), c.esperaLote ? h('li', {}, h('i', { class: 'leg-lote', 'aria-hidden': 'true' }), L('esperando o lote', 'waiting for the batch')) : null),
    tabelaAlt(L('Tempo de cada etapa', 'Time of each step'), [L('Etapa', 'Step'), L('Espera', 'Wait'), L('Trabalho', 'Work'), L('Raia', 'Lane'), '%C&A'],
      blocos.map(b => [nomeE(b.id) + e.juntadas.filter(([a]) => a === b.id).map(([, y]) => ` + ${nomeE(y)}`).join(''), `${fmt(b.espera)} ${unidade}`, `${fmt(b.tp)} ${unidade}`, tx(raias[posR(b.raia)]?.nome) || '—', pct(b.ca)])));
  const ordemAtiva = ativas.map(x => x.id);
  const nomeCls = Object.fromEntries(TIPOS_ETAPA());
  const lista = h('ol', { class: 'bp-lista' }, e.ordem.filter(id => !juntadaEm(id)).map(id => {
    const x = P.etapa(e, id), fora = e.removidas.includes(id), k = ordemAtiva.indexOf(id);
    const ordenavel = !fora && pode(ex, 'ordenar') && (ex.permite || e.ordemCerta);
    const nomeTudo = nomeE(id) + e.juntadas.filter(([a0]) => a0 === id).map(([, y]) => ` + ${nomeE(y)}`).join('');
    // rodada 8, item 4: ▲ ▼ ficam no cabeçalho da etapa, à vista com a linha fechada (no celular a etapa começa fechada)
    const mover = ordenavel ? sobeDesce(nomeE(id), `ord-${id}`, k, ordemAtiva.length, d => disparar({ a: 'ordenar', ordem: trocar(ordemAtiva, k, d) }, { foco: `ord-${id}-${d < 0 ? 'sobe' : 'desce'}` })) : null;
    return sanfona(ui, 'bp', id, { cls: `bp-item${fora ? ' fora' : ''}`, aberta0: estreito() ? null : e.ordem[0], lado: mover,
      cab: [h('span', { class: 'bp-n', 'aria-hidden': 'true' }, fora ? '–' : String(k + 1)), nomeTudo, fora ? L(' (tirada)', ' (removed)') : ''],
      resumo: [selo(`${L('espera', 'wait')} ${fmt(P.espera(e, x))} · ${L('trabalho', 'work')} ${fmt(x.tp || 0)} ${unidade}`),
        e.classes[id] ? selo(nomeCls[e.classes[id]], `carimbado c-${e.classes[id]}`) : null,
        pode(ex, 'mudarRaia') && (ex.permite || usaMeta(ex, 'passagensAte')) ? selo(tx(raias[posR(x.raia)]?.nome)) : null].filter(Boolean),
      corpo: () => [
        h('p', { class: 'lab-ajuda' }, `${L('raia', 'lane')}: ${tx(raias[posR(x.raia)]?.nome) || '—'}${x.ca != null ? ` · %C&A ${pct(x.ca)}` : ''}${x.estoque != null ? ` · ${L('estoque', 'stock')} ${fmt(x.estoque)}` : ''}`),
        ordenavel ? h('p', { class: 'bp-ordem lab-escolha-rot' }, L(`Posição ${k + 1} de ${ordemAtiva.length}: use ▲ ▼ ao lado do nome para mudar.`, `Position ${k + 1} of ${ordemAtiva.length}: use ▲ ▼ next to the name to change it.`)) : null,
        pode(ex, 'classificar') && x.tipo_certo ? carimbos(L('Esta etapa…', 'This step…'), TIPOS_ETAPA(), e.classes[id] || null, v => v && disparar({ a: 'classificar', id, tipo: v }), `cls-${id}`) : null,
        pode(ex, 'mudarRaia') && (ex.permite || usaMeta(ex, 'passagensAte')) ? fichas(L('Quem faz (raia)', 'Who does it (lane)'), raias.map(r0 => [r0.id, tx(r0.nome)]), x.raia, v => disparar({ a: 'mudarRaia', id, raia: v }), `raia-${id}`) : null,
        e.podeRemover.includes(id) && pode(ex, fora ? 'restaurar' : 'remover') ? h('div', { class: 'lab-acoes' }, btn(fora ? L('Pôr de volta', 'Put back') : L('Tirar do processo', 'Remove from process'), () => disparar({ a: fora ? 'restaurar' : 'remover', id }, { foco: `rem-${id}` }), { 'data-k': `rem-${id}`, class: `mini${fora ? '' : ' perigo'}`, 'aria-label': `${fora ? L('Pôr de volta', 'Put back') : L('Tirar do processo', 'Remove from process')}: ${nomeE(id)}` })) : null,
      ] });
  }));
  const pares = [...(pode(ex, 'juntar') ? e.podeJuntar.map(p => ['juntar', p]) : []), ...(pode(ex, 'paralelo') ? e.podeParalelo.map(p => ['paralelo', p]) : [])];
  const mudancas = pares.length ? secao(L('Mudanças possíveis', 'Possible changes'), h('ul', { class: 'lab-cartoes' }, pares.map(([tipo, [a, b]]) => {
    const feito = tipo === 'juntar' ? e.juntadas.some(([x, y]) => (x === a && y === b) || (x === b && y === a)) : e.paralelos.some(([x, y]) => (x === a && y === b) || (x === b && y === a));
    return papel(`${tipo}${a}${b}`, { tag: 'li', class: feito ? 'feito' : '' }, h('p', {}, tipo === 'juntar' ? L(`Juntar “${nomeE(a)}” e “${nomeE(b)}” numa etapa só`, `Merge “${nomeE(a)}” and “${nomeE(b)}” into one step`) : L(`Fazer “${nomeE(a)}” e “${nomeE(b)}” ao mesmo tempo`, `Do “${nomeE(a)}” and “${nomeE(b)}” at the same time`)),
      feito ? (pode(ex, 'restaurar') ? btn(L('Desfazer', 'Undo'), () => disparar({ a: 'restaurar', id: b }), { 'data-k': `${tipo}-${a}-${b}` }) : h('p', { class: 'lab-ok' }, L('Feito', 'Done')))
        : btn(tipo === 'juntar' ? L('Juntar', 'Merge') : L('Em paralelo', 'In parallel'), () => disparar({ a: tipo, x: a, b }), { class: 'forte', 'data-k': `${tipo}-${a}-${b}` }));
  }))) : null;
  const lote = e.loteCfg && pode(ex, 'lote') ? h('div', { class: 'lab-cartao bp-lote' }, contador(L('Tamanho do lote (pedidos juntos)', 'Batch size (orders together)'), e.lote, v => disparar({ a: 'lote', n: v }), 'lote', { min: 1, max: e.loteCfg.max ?? Math.max(10, e.loteCfg.n), mostrar: v => L(`${v} ${v === 1 ? 'pedido' : 'pedidos'}`, `${v} ${v === 1 ? 'order' : 'orders'}`) })) : null;
  // rodada 7, item 7: os números do pedido ficam no alto da coluna das etapas (ao lado do mapa no computador, logo
  // depois dele no celular), e o mapa abre a prancha
  const numerosBp = numeros(L('O pedido, de ponta a ponta', 'The order, end to end'), [
      [L('Tempo de atravessamento (lead time)', 'Lead time'), `${fmt(c.lead)} ${unidade}`, 'forte'],
      [L('Tempo de processo (trabalho)', 'Process time (work)'), `${fmt(c.tp)} ${unidade}`],
      [L('Tempo esperando', 'Time waiting'), `${fmt(c.espera)} ${unidade}`],
      [L('Eficiência do ciclo (valor ÷ lead time)', 'Process cycle efficiency (value ÷ lead time)'), pct(c.eficiencia, 1)],
      [L('Passagens de bastão', 'Handoffs'), String(c.passagens)],
      ativas.some(x => x.ca != null) ? [L('%C&A acumulado (sai certo de primeira)', 'Rolled %C&A (right first time)'), pct(c.ca)] : null,
      ativas.some(x => x.ca != null) ? [L('Pedidos com retrabalho em algum ponto', 'Orders reworked somewhere'), pct(c.retrabalho)] : null,
      e.loteCfg ? [L('Lote', 'Batch'), String(e.lote)] : null,
    ], { cls: 'bp-numeros' });
  return prancha(L('Mapa do processo e do fluxo de valor', 'Process and value stream map'),
    // rodada 8, item 2: a lista de Etapas (onde se reordena) abre a coluna da direita no computador; o resumo do pedido
    // vai para baixo do mapa, na coluna da esquerda. No celular as Etapas vêm logo depois do mapa.
    ...(matchMedia('(min-width: 1021px)').matches
      ? [h('div', { class: 'bp-mesa' }, h('div', { class: 'bp-esquerda' }, diagrama, ...extrasMapa, numerosBp, linhaTempo), h('div', { class: 'bp-controles' }, secao(L('Etapas', 'Steps'), lista), lote, mudancas))]
      : [h('div', { class: 'bp-mesa' }, diagrama, h('div', { class: 'bp-controles' }, secao(L('Etapas', 'Steps'), lista), lote, mudancas)), ...extrasMapa, numerosBp, linhaTempo]));
}

// =================================================================== controle
const DECISOES_CTRL = () => ([['investigar', L('Investigar a causa', 'Investigate the cause')], ['nao_mexer', L('Não mexer: é variação comum', 'Leave it: common-cause variation')], ['ajustar', L('Ajustar o processo agora', 'Adjust the process now')]]);
const NOMES_REGRA = () => ({ fora: L('ponto fora dos limites', 'point outside the limits'), lado: L('8 seguidos do mesmo lado da média', '8 in a row on one side of the mean'), sobe: L('6 seguidos subindo', '6 in a row rising'), desce: L('6 seguidos descendo', '6 in a row falling') });
function APARELHO_CONTROLE(e, disparar, ex, ui) {
  const c = M.calcular.controle(e);
  const vals = c.valores, n = vals.length, por = e.por;
  const rotPt = i => tx(e.rotulos[i]) || L(`ponto ${i + 1}`, `point ${i + 1}`);
  const lsc = i => (Array.isArray(c.lsc) ? c.lsc[i] : c.lsc), lic = i => (Array.isArray(c.lic) ? c.lic[i] : c.lic);
  const W = largSvg(620), H = estreito() ? 214 : 254, m = { l: 40, r: 10, t: 12, b: 34 };
  const cands = [...vals, ...(e.calculado ? [...vals.map((_, i) => lsc(i)), ...vals.map((_, i) => lic(i))] : []), e.espec?.lse, e.espec?.lie].filter(v => typeof v === 'number' && isFinite(v)).map(v => v * por);
  let yMin = Math.min(...cands), yMax = Math.max(...cands); const folga = (yMax - yMin) * 0.06 || 1; yMin = Math.max(e.naoNegativo || e.tipo !== 'i' ? 0 : -Infinity, yMin - folga); yMax += folga;
  const eixoY = marcasBonitas(yMin, yMax, { maxInt: 6 }); yMin = eixoY.min; yMax = eixoY.max;
  m.l = Math.max(m.l, Math.ceil(Math.max(...eixoY.marcas.map(v => medeTx(fmt(v, eixoY.casas), fsDesenho()))) + 10));
  const x = i => esc(i, 0, Math.max(1, n - 1), m.l, W - m.r), y = v => esc(v * por, yMin, yMax, H - m.b, m.t);
  const g = [];
  const [bi, bf] = e.base;
  // rodada 8, item 7: a base é uma chave fina sob o eixo X (do ponto bi ao bf), não um retângulo pintando o gráfico
  { const yb = H - m.b + 5, xa = x(bi - 1), xb = x(bf - 1); g.push(s('path', { d: `M${xa},${yb - 3} V${yb} H${xb} V${yb - 3}`, class: 'ctl-base' })); }
  for (const v of eixoY.marcas) { g.push(s('line', { x1: m.l, x2: W - m.r, y1: esc(v, yMin, yMax, H - m.b, m.t), y2: esc(v, yMin, yMax, H - m.b, m.t), class: 'eixo-grade' }), s('text', { x: m.l - 5, y: esc(v, yMin, yMax, H - m.b, m.t) + 4, class: 'eixo-tx', 'text-anchor': 'end' }, fmt(v, eixoY.casas))); }
  // rodada 7, item 12: as marcas do eixo X caem em números redondos (1, 5, 10, 15, 20), no celular e no computador
  const passoX = passoContagem(n, 5);
  for (let i = 0; i < n; i++) if (i === 0 || (i + 1) % passoX === 0) g.push(s('text', { x: x(i), y: H - 6, class: 'eixo-tx', 'text-anchor': 'middle' }, String(i + 1)));
  // a série vem antes dos rótulos: eles procuram lugar sem encostar em ponto nem em traço
  const ptsXY = vals.map((v, i) => [x(i), y(v)]);
  const obst = [...caixasPontos(ptsXY, 7), ...caixasLinha(ptsXY)];
  const lim = { x0: m.l + 2, y0: m.t - 2, x1: W - m.r, y1: H - m.b - 2 };
  const rotLinha = (yy, t0, cls) => { const p0 = rotuloLivre([{ x: W - m.r - 2, y: yy - 5, anc: 'end' }, { x: W - m.r - 2, y: yy + 15, anc: 'end' }, { x: m.l + 4, y: yy - 5 }, { x: m.l + 4, y: yy + 15 },
    { x: (m.l + W - m.r) / 2, y: yy - 5, anc: 'middle' }, { x: (m.l + W - m.r) / 2, y: yy + 15, anc: 'middle' }, { x: m.l + (W - m.l - m.r) * 0.25, y: yy - 5, anc: 'middle' }, { x: m.l + (W - m.l - m.r) * 0.75, y: yy + 15, anc: 'middle' }], t0, obst, lim);
    return rotuloEl(p0, t0, cls); };
  const rotulos = [];
  if (e.espec) for (const [k, rot] of [['lse', L('meta', 'target')], ['lie', L('meta', 'target')]]) if (typeof e.espec[k] === 'number') { g.push(s('line', { x1: m.l, x2: W - m.r, y1: y(e.espec[k]), y2: y(e.espec[k]), class: 'ctl-espec' })); rotulos.push([y(e.espec[k]), `${rot} ${fmt(e.espec[k] * por)}`, 'espec']); }
  if (e.calculado) {
    g.push(s('line', { x1: m.l, x2: W - m.r, y1: y(c.centro), y2: y(c.centro), class: 'ctl-centro' }));
    if (Array.isArray(c.lsc)) { g.push(s('polyline', { points: vals.map((_, i) => `${x(i)},${y(lsc(i))}`).join(' '), class: 'ctl-limite' }), s('polyline', { points: vals.map((_, i) => `${x(i)},${y(lic(i))}`).join(' '), class: 'ctl-limite' })); }
    else { g.push(s('line', { x1: m.l, x2: W - m.r, y1: y(c.lsc), y2: y(c.lsc), class: 'ctl-limite' }), s('line', { x1: m.l, x2: W - m.r, y1: y(c.lic), y2: y(c.lic), class: 'ctl-limite' })); }
    rotulos.unshift([y(lsc(0)), 'LSC', 'lim'], [y(lic(0)), 'LIC', 'lim']);
  }
  g.push(eixosMao(m.l, m.t, W - m.r, H - m.b));
  g.push(s('polyline', { points: ptsXY.map(p0 => p0.join(',')).join(' '), class: 'ctl-linha' }));
  vals.forEach((v, i) => { const mk = e.marcados.includes(i + 1); g.push(mk ? s('path', { d: `M${x(i) - 6},${y(v) - 6} l12,12 m0,-12 l-12,12`, class: 'ctl-marcado' }) : s('circle', { cx: x(i), cy: y(v), r: 4, class: 'ctl-ponto' })); });
  for (const [yy, t0, cls] of rotulos) g.push(rotLinha(yy, t0, cls));
  const nomeVal = e.tipo === 'i' ? (tx(e.unidade) || L('valor', 'value')) : e.tipo === 'u' ? L(`taxa${por !== 1 ? ` por ${fmt(por, 0)}` : ''}`, `rate${por !== 1 ? ` per ${fmt(por, 0)}` : ''}`) : L('proporção', 'proportion');
  const rot = L(`Gráfico de controle (${e.tipo === 'i' ? 'valores individuais' : e.tipo === 'u' ? 'u, taxa por unidade' : 'p, proporção'}) com ${n} pontos`, `Control chart (${e.tipo === 'i' ? 'individual values' : e.tipo === 'u' ? 'u, rate per unit' : 'p, proportion'}) with ${n} points`);
  const grafico = h('figure', { class: 'lab-fig' }, h('figcaption', {}, L(`Gráfico de controle · ${nomeVal}`, `Control chart · ${nomeVal}`)),
    h('div', { class: 'lab-carta' }, svgFig(rot, W, H, g)),
    h('ul', { class: 'lab-legenda' }, h('li', {}, h('i', { class: 'leg-base', 'aria-hidden': 'true' }), L(`base: pontos ${bi} a ${bf}`, `baseline: points ${bi} to ${bf}`)),
      e.calculado ? h('li', {}, h('i', { class: 'leg-limite', 'aria-hidden': 'true' }), L('limites de controle (voz do processo)', 'control limits (voice of the process)')) : null,
      e.espec ? h('li', {}, h('i', { class: 'leg-espec', 'aria-hidden': 'true' }), L('meta ou especificação (voz do cliente)', 'target or specification (voice of the customer)')) : null,
      e.marcados.length ? h('li', {}, h('i', { class: 'leg-marcado', 'aria-hidden': 'true' }), L('marcado como causa especial', 'marked as special cause')) : null),
    tabelaAlt(rot, [L('Ponto', 'Point'), nomeVal, ...(e.tipo !== 'i' ? [L('Contagem', 'Count'), L('Volume', 'Volume')] : [L('Amplitude móvel', 'Moving range')]), ...(e.calculado ? ['LIC', 'LSC'] : []), L('Marcado', 'Marked')],
      vals.map((v, i) => [rotPt(i), fmt(v * por, 2), ...(e.tipo !== 'i' ? [fmt(e.pontos[i]), fmt(e.volumes[i])] : [c.amplitudes[i] != null ? fmt(c.amplitudes[i], 2) : '—']), ...(e.calculado ? [fmt(lic(i) * por, 2), fmt(lsc(i) * por, 2)] : []), e.marcados.includes(i + 1) ? L('sim', 'yes') : ''])));
  const pontos = pode(ex, 'marcar') && (ex.permite || e.especiais) ? h('details', { class: 'lab-gaveta', 'data-k': 'gav-marcar', open: e.calculado || null }, h('summary', {}, L('Marcar pontos como causa especial', 'Mark points as special cause')),
    h('div', { class: 'ctl-pontos', role: 'group', 'aria-label': L('Pontos', 'Points') }, vals.map((v, i) => btn([h('b', {}, String(i + 1)), ' ', h('small', {}, fmt(v * por, 1)), vo(` · ${rotPt(i)}`)], () => disparar({ a: 'marcar', i: i + 1, v: !e.marcados.includes(i + 1) }), { class: 'mini ctl-pt', 'aria-pressed': String(e.marcados.includes(i + 1)), 'data-k': `pt-${i + 1}` })))) : null;
  if (ui.baseDe !== String(e.base)) { ui.base = [...e.base]; ui.baseDe = String(e.base); }
  const base = pode(ex, 'base') && (ex.permite || usaMeta(ex, 'baseEntre')) ? h('div', { class: 'lab-linha-campos' },
    contador(L('Base: do ponto', 'Baseline: from point'), ui.base[0], v => { ui.base[0] = v; ui.redesenhar(); }, 'base-ini', { min: 1, max: ui.base[1] - 1 }),
    contador(L('até o ponto', 'to point'), ui.base[1], v => { ui.base[1] = v; ui.redesenhar(); }, 'base-fim', { min: ui.base[0] + 1, max: n }),
    btn(L('Usar como base', 'Use as baseline'), () => disparar({ a: 'base', ini: ui.base[0], fim: ui.base[1] }), { 'data-k': 'base-ok' })) : null;
  const regrasEl = e.calculado && mostra(ex, 'regras') ? secao(L('Sinais pelas regras', 'Signals by the rules'), c.sinais.length ? h('ul', {}, c.sinais.map(sn => h('li', {}, `${NOMES_REGRA()[sn.regra]}: ${L('pontos', 'points')} ${sn.pontos[0]}–${sn.pontos.at(-1)}`))) : h('p', {}, L('Nenhum sinal.', 'No signals.'))) : null;
  let pareto = null;
  if (e.pareto.length) {
    const ordem = e.ordemPareto.map(id => e.pareto.find(p => p.id === id));
    const peso = p => M.helpers.CONTROLE.pesoPareto(e, p);
    const total = ordem.reduce((t, p) => t + peso(p), 0) || 1;
    const Wp = largSvg(560), Hp = 200, mp = { l: 40, r: Math.max(40, Math.ceil(medeTx('100%', fsDesenho()) + 8)), t: 12, b: 34 };
    const bw = (Wp - mp.l - mp.r) / ordem.length;
    const maxV = Math.max(...ordem.map(peso)) || 1;
    let ac = 0;
    const pts = [];
    const barras = ordem.map((p, k) => { ac += peso(p); const xx = mp.l + k * bw; pts.push(`${xx + bw / 2},${esc(ac / total, 0, 1, Hp - mp.b, mp.t)}`);
      return s('g', {}, s('rect', { x: xx + 3, y: esc(peso(p), 0, maxV, Hp - mp.b, mp.t), width: bw - 6, height: Hp - mp.b - esc(peso(p), 0, maxV, Hp - mp.b, mp.t), class: `par-barra${e.vitais.includes(p.id) ? ' vital' : ''}` }),
        s('text', { x: xx + bw / 2, y: Hp - mp.b + 14, class: 'eixo-tx', 'text-anchor': 'middle' }, String(k + 1))); });
    const rotP = L('Gráfico de Pareto: barras em ordem e linha do acumulado', 'Pareto chart: bars in order and cumulative line');
    ac = 0;
    pareto = secao(L('Pareto', 'Pareto'), h('figure', { class: 'lab-fig' },
      h('div', { class: 'lab-carta' }, svgFig(rotP, Wp, Hp, eixosMao(mp.l, mp.t, Wp - mp.r, Hp - mp.b), [0, 0.2, 0.4, 0.6, 0.8, 1].map(f => s('g', {}, s('line', { x1: mp.l, x2: Wp - mp.r, y1: esc(f, 0, 1, Hp - mp.b, mp.t), y2: esc(f, 0, 1, Hp - mp.b, mp.t), class: f === 0.8 ? 'par-80' : 'eixo-grade' }), s('text', { x: Wp - mp.r + 4, y: esc(f, 0, 1, Hp - mp.b, mp.t) + 4, class: 'eixo-tx' }, pct(f)))),
        barras, s('polyline', { points: pts.join(' '), class: 'par-acum' }), pts.map(p0 => { const [a0, b0] = p0.split(','); return s('circle', { cx: a0, cy: b0, r: 3.5, class: 'par-ponto' }); }))),
      tabelaAlt(rotP, ['#', L('Categoria', 'Category'), e.paretoPor === 'custo' ? L('Custo', 'Cost') : L('Qtd.', 'Count'), L('Acum.', 'Cum.')], ordem.map((p, k) => { ac += peso(p); return [String(k + 1), tx(p.nome), e.paretoPor === 'custo' ? rs(peso(p)) : fmt(peso(p)), pct(ac / total)]; }))),
      h('ol', { class: 'par-lista' }, ordem.map((p, k) => papel(p.id, { tag: 'li', class: e.vitais.includes(p.id) ? 'vital' : '' },
        h('span', { class: 'qd-texto' }, `${k + 1}. ${tx(p.nome)}`, h('small', {}, ` · ${e.paretoPor === 'custo' ? rs(peso(p)) : fmt(p.n)}`)),
        pode(ex, 'ordenarPareto') ? sobeDesce(tx(p.nome), `par-${p.id}`, k, ordem.length, d => disparar({ a: 'ordenarPareto', ordem: trocar(e.ordemPareto, k, d) }, { foco: `par-${p.id}-${d < 0 ? 'sobe' : 'desce'}` })) : null,
        pode(ex, 'vital') ? btn(L('Poucos vitais', 'Vital few'), () => disparar({ a: 'vital', id: p.id, v: !e.vitais.includes(p.id) }), { class: 'mini', 'aria-pressed': String(e.vitais.includes(p.id)), 'data-k': `vital-${p.id}`, 'aria-label': `${L('Poucos vitais', 'Vital few')}: ${tx(p.nome)}` }) : null))));
  }
  const temGrafico = n > 0;
  // rodada 8, itens 3 e 6: o botão "Calcular limites" fica dentro da lousa (no lugar de "falta calcular"); calculados,
  // os limites aparecem numa linha só no computador (LSC e LIC lado a lado, também no 2 × 2 do celular)
  const botaoCalc = pode(ex, 'calcular') ? btn(e.calculado ? L('Recalcular limites', 'Recalculate limits') : L('Calcular limites', 'Calculate limits'), () => disparar({ a: 'calcular' }), { class: `forte${e.calculado ? ' mini' : ''}`, 'data-k': 'calc' }) : null;
  let lousa = null;
  if (temGrafico) {
    const itensLousa = [
      [L('Média', 'Mean'), e.calculado ? fmt(c.centro * por, 2) : '—'],
      e.tipo === 'i' ? [L('Amplitude móvel média', 'Average moving range'), e.calculado ? fmt(c.amMedia, 2) : '—'] : null,
      [L('Limite superior (LSC)', 'Upper limit (UCL)'), e.calculado ? (Array.isArray(c.lsc) ? L('muda com o volume', 'varies with volume') : fmt(c.lsc * por, 2)) : '—'],
      [L('Limite inferior (LIC)', 'Lower limit (LCL)'), e.calculado ? (Array.isArray(c.lic) ? L('muda com o volume', 'varies with volume') : fmt(c.lic * por, 2)) : '—'],
      e.tipo === 'i' && e.calculado ? [L('LSC das amplitudes', 'UCL of ranges'), fmt(c.lscAm, 2)] : null,
    ].filter(Boolean);
    lousa = numeros(L('Lousa: voz do processo', 'Slate: voice of the process'), itensLousa, { cls: `lousa${e.calculado ? '' : ' vazia'}`, vazio: L('falta calcular', 'not worked out') });
    lousa.style.setProperty('--n-lousa', String(itensLousa.length));
    if (!e.calculado && botaoCalc) {
      lousa.querySelector('dl').replaceWith(h('div', { class: 'lousa-falta' },
        botaoCalc, h('p', {}, L(`Ainda sem média e limites: calcule com a base (pontos ${bi} a ${bf}).`, `No mean or limits yet: work them out from the baseline (points ${bi} to ${bf}).`))));
    } else if (botaoCalc) lousa.append(h('div', { class: 'lousa-acoes' }, botaoCalc));
  }
  return prancha(L('Gráfico de controle', 'Control chart'),
    lousa,
    temGrafico ? grafico : null,
    temGrafico ? base : null, temGrafico ? pontos : null, regrasEl,
    pode(ex, 'decidir') && (ex.permite || usaMeta(ex, 'decidiu', 'naoAjustou')) ? secao(L('O que fazer com o processo?', 'What to do with the process?'), carimbos(L('Decisão', 'Decision'), DECISOES_CTRL(), e.decisao, v => disparar({ a: 'decidir', v }), 'dec', { rotVisivel: false })) : null,
    pareto);
}

// =================================================================== linha
function APARELHO_LINHA(e, disparar, ex, ui) {
  const c = M.linhaCalc(e);
  const u = un(e, L('itens/h', 'items/h'));
  // item 15 (rodada 5): a margem da esquerda é medida pelo nome mais comprido, no tamanho que o texto tem no desenho
  // (no celular a escala fica perto de 1; no computador o desenho pode encolher até ~3/4, e o texto cresce na mesma
  // proporção); nome que não cabe em 45% da largura é abreviado com "…"
  const W = largSvg(600), linhaH = 34, fsN = fsDesenho(), cabeN = W * 0.45 - 12;
  const nomeEst = st => { let t0 = String(tx(st.nome)); if (medeTx(t0, fsN) <= cabeN) return t0; while (t0.length > 3 && medeTx(`${t0}…`, fsN) > cabeN) t0 = t0.slice(0, -1); return `${t0.trimEnd()}…`; };
  const m = { l: Math.max(estreito() ? 60 : 96, Math.ceil(Math.max(...e.estacoes.map(st => medeTx(nomeEst(st), fsN))) + 12)), r: 44, t: 8, b: 22 };
  const H = m.t + m.b + linhaH * e.estacoes.length;
  const maxV = Math.max(e.demanda, ...c.est.map(s0 => s0.cap), e.ritmo || 0) * 1.1;
  const x = v => esc(v, 0, maxV, m.l, W - m.r);
  // a linha da demanda (e a do tambor) são obstáculos: o número da barra procura um lado livre
  const obst = [{ x0: x(e.demanda) - 3, y0: m.t - 4, x1: x(e.demanda) + 3, y1: H - m.b + 4 }, ...(e.ritmo ? [{ x0: x(e.ritmo) - 3, y0: m.t - 4, x1: x(e.ritmo) + 3, y1: H - m.b + 4 }] : [])];
  e.estacoes.forEach((st, k) => { const y0 = m.t + k * linhaH; obst.push({ x0: m.l, y0: y0 + 6, x1: x(c.est[k].cap), y1: y0 + linhaH - 6 }); });
  const limL = { x0: m.l, y0: 0, x1: W - 2, y1: H };
  const barras = e.estacoes.map((st, k) => { const ef = c.est[k]; const y0 = m.t + k * linhaH, yt = y0 + linhaH / 2 + 5, fim = x(ef.cap);
    const lin = [x(e.demanda), e.ritmo ? x(e.ritmo) : -1].filter(v => v > fim - 2).sort((a, b) => a - b);
    const pos = rotuloLivre([{ x: fim + 5, y: yt }, ...lin.map(v => ({ x: v + 7, y: yt })), { x: fim - 5, y: y0 + 2, anc: 'end' }], fmt(ef.ef), obst, limL);
    return s('g', {}, s('text', { x: m.l - 6, y: yt, class: 'eixo-tx nome', 'text-anchor': 'end' }, nomeEst(st)),
      ef.paradas ? s('rect', { x: m.l, y: y0 + 6, width: fim - m.l, height: linhaH - 12, class: 'lin-perda' }) : null,
      s('rect', { x: m.l, y: y0 + 6, width: Math.max(1, x(ef.ef) - m.l), height: linhaH - 12, class: 'lin-cap' }),
      rotuloEl(pos, fmt(ef.ef))); });
  const rot = L(`Capacidade efetiva de cada estação comparada à demanda de ${fmt(e.demanda)} ${u}`, `Effective capacity of each station compared with demand of ${fmt(e.demanda)} ${u}`);
  const grafico = h('figure', { class: 'lab-fig' }, h('figcaption', {}, L(`Capacidade × demanda (${u})`, `Capacity × demand (${u})`)),
    h('div', { class: 'lab-carta' }, svgFig(rot, W, H, eixosMao(m.l, m.t - 2, W - m.r, H - m.b + 2), barras,
      s('line', { x1: x(e.demanda), x2: x(e.demanda), y1: m.t - 4, y2: H - m.b + 4, class: 'lin-demanda' }), s('text', { x: x(e.demanda), y: H - 6, class: 'eixo-tx demanda rot', 'text-anchor': 'middle' }, L(`demanda ${fmt(e.demanda)}`, `demand ${fmt(e.demanda)}`)),
      e.ritmo ? s('line', { x1: x(e.ritmo), x2: x(e.ritmo), y1: m.t - 4, y2: H - m.b + 4, class: 'lin-ritmo' }) : null)),
    h('ul', { class: 'lab-legenda' }, h('li', {}, h('i', { class: 'leg-cap', 'aria-hidden': 'true' }), L('capacidade efetiva', 'effective capacity')), c.est.some(s0 => s0.paradas) ? h('li', {}, h('i', { class: 'leg-perda', 'aria-hidden': 'true' }), L('perdida em paradas', 'lost to stoppages')) : null,
      h('li', {}, h('i', { class: 'leg-demanda', 'aria-hidden': 'true' }), L('demanda', 'demand')), e.ritmo ? h('li', {}, h('i', { class: 'leg-ritmo', 'aria-hidden': 'true' }), L('ritmo de liberação (tambor)', 'release pace (drum)')) : null),
    tabelaAlt(rot, [L('Estação', 'Station'), L('Capacidade', 'Capacity'), L('Paradas', 'Stoppages'), L('Efetiva', 'Effective'), L('Ocupação', 'Utilisation')], e.estacoes.map((st, k) => [tx(st.nome), fmt(c.est[k].cap), pct(c.est[k].paradas), fmt(c.est[k].ef), pct(c.utilizacao[st.id])])));
  const verMarcar = pode(ex, 'marcarGargalo') && (ex.permite || usaMeta(ex, 'marcouGargalo'));
  const estacoes = h('ol', { class: 'lin-estacoes' }, e.estacoes.map((st, k) => papel(st.id, { tag: 'li', class: `lin-estacao${e.marcado === st.id ? ' marcada' : ''}` },
    h('p', { class: 'qd-texto' }, tx(st.nome)),
    h('p', { class: 'lab-ajuda' }, `${fmt(c.est[k].cap)} ${u}${c.est[k].paradas ? L(` · para ${pct(c.est[k].paradas)} do tempo`, ` · stopped ${pct(c.est[k].paradas)} of the time`) : ''} · ${L('efetiva', 'effective')} ${fmt(c.est[k].ef)} · ${L('ocupada', 'busy')} ${pct(c.utilizacao[st.id])}`),
    verMarcar ? btn(L('É o gargalo', 'This is the bottleneck'), () => disparar({ a: 'marcarGargalo', id: st.id }), { class: 'mini', 'aria-pressed': String(e.marcado === st.id), 'data-k': `garg-${st.id}`, 'aria-label': `${L('Marcar como gargalo', 'Mark as bottleneck')}: ${tx(st.nome)}` }) : null,
    st.melhorias.length && pode(ex, 'melhorar') ? h('ul', { class: 'lin-melhorias' }, st.melhorias.map(mh => { const on = (e.feitas[st.id] || []).includes(mh.id);
      return h('li', {}, h('span', {}, tx(mh.nome), h('small', {}, ` · ${mh.ganho ? `+${fmt(mh.ganho)} ${u}` : ''}${mh.paradas != null ? `${mh.ganho ? ', ' : ''}${L('paradas', 'stoppages')} ${pct(mh.paradas)}` : ''} · ${rs(mh.custo || 0)}`)),
        btn(on ? L('Desfazer', 'Undo') : L('Fazer', 'Do it'), () => disparar(on ? { a: 'desfazer', id: st.id, m: mh.id } : { a: 'melhorar', id: st.id, m: mh.id }), { class: `mini${on ? '' : ' forte'}`, 'aria-pressed': String(on), 'data-k': `mel-${st.id}-${mh.id}`, 'aria-label': `${on ? L('Desfazer', 'Undo') : L('Fazer', 'Do')}: ${tx(mh.nome)}` })); })) : null)),
    verMarcar ? papel('mercado', { tag: 'li', class: `lin-estacao mercado${e.marcado === 'mercado' ? ' marcada' : ''}` }, h('p', { class: 'qd-texto' }, L('O mercado (a demanda)', 'The market (demand)')),
      h('p', { class: 'lab-ajuda' }, `${fmt(e.demanda)} ${u}`), btn(L('A restrição é a demanda', 'Demand is the constraint'), () => disparar({ a: 'marcarGargalo', id: 'mercado' }), { class: 'mini', 'aria-pressed': String(e.marcado === 'mercado'), 'data-k': 'garg-mercado' })) : null);
  const tambor = h('div', { class: 'lab-linha-campos' },
    pode(ex, 'ritmo') && (ex.permite || usaMeta(ex, 'ritmoNoGargalo')) ? h('div', { class: 'lab-cartao lin-tambor' }, contador(L('Ritmo de liberação (tambor)', 'Release pace (drum)'), e.ritmo, v => disparar({ a: 'ritmo', v: v || null }), 'ritmo',
      { min: 0, max: Math.ceil(e.demanda * 1.5), inicio: Math.round(e.demanda), mostrar: v => (v ? `${fmt(v)} ${u}` : L('libera tudo', 'releases all')), vazio: L('libera tudo', 'releases all'), ajuda: L('No zero, libera tudo o que chega.', 'At zero, it releases everything that arrives.') }),
      btn(L('Soltar o tambor', 'Release the drum'), () => disparar({ a: 'ritmo', v: null }), { class: 'mini', 'data-k': 'ritmo-sem', disabled: e.ritmo == null || null })) : null,
    pode(ex, 'pulmao') && (ex.permite || usaMeta(ex, 'simulou')) ? h('div', { class: 'lab-cartao lin-pulmao' }, seletor(L('Pulmão antes do gargalo', 'Buffer before the bottleneck'), [0, 0.5, 1, 2, 3, 4].map(v => [v, v ? L(`${fmt(v)} h de trabalho`, `${fmt(v)} h of work`) : L('nenhum', 'none')]), e.pulmao, v => disparar({ a: 'pulmao', n: +v }), 'pulmao')) : null);
  let sim = null;
  if (pode(ex, 'simular') && (ex.permite || usaMeta(ex, 'simulou') || e.estacoes.some(s0 => s0.paradas))) {
    const r = e.sim;
    let grafSim = null;
    if (r) {
      const Ws = largSvg(600), Hs = 170, ms = { l: 40, r: 10, t: 10, b: 40 };
      const eixoP = marcasBonitas(0, Math.max(1, r.horas.at(-1).produzido, e.horas * c.capGargalo), { maxInt: 4, inteiro: true }), maxP = eixoP.max;
      const xs = hh => esc(hh, 0, e.horas, ms.l, Ws - ms.r), ys = v => esc(v, 0, maxP, Hs - ms.b, ms.t);
      const linhaIdeal = s('line', { x1: xs(0), y1: ys(0), x2: xs(e.horas), y2: ys(e.horas * c.vazao), class: 'sim-ideal' });
      const linhaReal = s('polyline', { points: [`${xs(0)},${ys(0)}`, ...r.horas.map(hh => `${xs(hh.h)},${ys(hh.produzido)}`)].join(' '), class: 'sim-real' });
      const paradas = r.horas.flatMap(hh => hh.parada.map((p, k) => (p ? s('rect', { x: xs(hh.h - 1) + 1, y: Hs - ms.b + 12 + k * 4, width: Math.max(2, xs(1) - xs(0) - 2), height: 3, class: 'sim-parada' }) : null)));
      const rotS = L(`Simulação de ${e.horas} horas: peças prontas acumuladas`, `${e.horas}-hour simulation: cumulative finished items`);
      grafSim = h('figure', { class: 'lab-fig' }, h('figcaption', {}, rotS),
        h('div', { class: 'lab-carta' }, svgFig(rotS, Ws, Hs, eixosMao(ms.l, ms.t, Ws - ms.r, Hs - ms.b), eixoP.marcas.map(v => s('g', {}, s('line', { x1: ms.l, x2: Ws - ms.r, y1: ys(v), y2: ys(v), class: 'eixo-grade' }), s('text', { x: ms.l - 4, y: ys(v) + 4, class: 'eixo-tx', 'text-anchor': 'end' }, fmt(v, 0)))),
          r.horas.map(hh => s('text', { x: xs(hh.h), y: Hs - ms.b + 10, class: 'eixo-tx', 'text-anchor': 'middle' }, hh.h % 2 === 0 || e.horas <= 8 ? `${hh.h}h` : '')), linhaIdeal, linhaReal, paradas)),
        h('ul', { class: 'lab-legenda' }, h('li', {}, h('i', { class: 'leg-real', 'aria-hidden': 'true' }), L('prontas (simulado)', 'finished (simulated)')), h('li', {}, h('i', { class: 'leg-ideal', 'aria-hidden': 'true' }), L('sem paradas', 'with no stoppages')), h('li', {}, h('i', { class: 'leg-parada', 'aria-hidden': 'true' }), L('hora com parada (uma faixa por estação)', 'hour with a stoppage (one strip per station)'))),
        tabelaAlt(rotS, [L('Hora', 'Hour'), L('Prontas', 'Finished'), L('Na frente do gargalo', 'In front of the bottleneck'), L('Paradas', 'Stopped')], r.horas.map(hh => [String(hh.h), fmt(hh.produzido), fmt(hh.antesGargalo), hh.parada.map((p, k) => (p ? tx(e.estacoes[k].nome) : null)).filter(Boolean).join(', ') || '—'])));
    }
    sim = secao(L('Um dia de verdade (com paradas sorteadas)', 'A real day (with random stoppages)'),
      h('div', { class: 'lab-acoes' }, btn(r ? L('Simular de novo', 'Simulate again') : L('Simular o dia', 'Simulate the day'), () => disparar({ a: 'simular' }), { class: 'forte', 'data-k': 'simular' })),
      r ? numeros(L('Resultado da simulação', 'Simulation result'), [[L('Prontas no dia', 'Finished in the day'), fmt(r.produzido, 0)], [L('Vazão simulada', 'Simulated throughput'), `${fmt(r.vazao)} ${u}`],
        [L('Horas em que o gargalo parou', 'Hours the bottleneck stopped'), fmt(r.paradoGargalo, 0)], [L('Horas de gargalo sem material', 'Bottleneck hours without material'), fmt(r.horasFaltou, 1)]]) : null, grafSim);
  }
  // rodada 7, itens 7 e 8: no computador a faixa de números fica ao lado dos bilhetes (no recorte da prancha, sem vão
  // de papelão) e o gráfico vem logo depois, na largura toda; no celular o gráfico abre a prancha e os números vêm depois
  const numerosLin = numeros(L('A linha agora', 'The line now'), [
      [L('Vazão', 'Throughput'), `${fmt(c.vazao)} ${u}`, 'forte'],
      [L('Demanda', 'Demand'), `${fmt(e.demanda)} ${u}`],
      c.foraDeRegime ? [L('Estoque na frente do gargalo', 'Stock in front of the bottleneck'), L(`instável: o estoque cresce ${fmt(c.crescimento)} por hora (${fmt(c.estoque)} num turno de ${e.horas} h)`, `unstable: the stock grows ${fmt(c.crescimento)} per hour (${fmt(c.estoque)} in an ${e.horas}-hour shift)`), 'ruim largo']
        : [L('Estoque na frente do gargalo', 'Stock in front of the bottleneck'), L('não cresce', 'not growing'), 'bom'],
      c.foraDeRegime ? [L('Espera do último item do dia', 'Wait of the day\'s last item'), L(`${fmt(c.esperaUltimo)} h`, `${fmt(c.esperaUltimo)} h`)] : null,
      [L('Gasto com melhorias', 'Spent on improvements'), rs(c.custo)],
      e.orcamento != null ? [L('Orçamento', 'Budget'), rs(e.orcamento), c.custo > e.orcamento ? 'ruim' : ''] : null,
    ], { cls: 'lin-numeros' });
  // rodada 8, item 2: a lista de estações (onde se marca o gargalo e se fazem as melhorias) vem logo depois do resumo,
  // na primeira tela; o gráfico de capacidade × demanda vem depois dela e mostra o efeito de cada escolha
  return prancha(L('Linha com gargalo', 'Line with a bottleneck'),
    numerosLin, secao(L('Estações, em ordem', 'Stations, in order'), estacoes), grafico, tambor, sim);
}

// =================================================================== fila
function APARELHO_FILA(e, disparar, ex, ui) {
  const r = M.calcular.fila(e), p = r.p;
  const instavel = !r.estavel;
  const cont = h('div', { class: 'fila-contador' }, contador(L('Atendentes no balcão', 'Servers at the counter'), e.c, v => disparar({ a: 'atendentes', n: v }), 'at', { min: pode(ex, 'atendentes') ? 1 : e.c, max: pode(ex, 'atendentes') ? e.max : e.c, mostrar: v => L(`${v} ${v === 1 ? 'atendente' : 'atendentes'}`, `${v} ${v === 1 ? 'server' : 'servers'}`) }));
  // o balcão desenhado: atendentes atrás do balcão e a fila de gente recortada em papel (passageiros com mala,
  // estivadores de boné), em pé no tablado do cais, só para dar a ideia do tamanho da fila
  const W = largSvg(560), H = estreito() ? 96 : 108, chao = H - 12, esc0 = estreito() ? 1 : 1.3, sp = estreito() ? 22 : 30;
  const xBalcao = W - 78, livre = instavel ? 30 : 16; // no instável, a seta e o aviso ficam no alto, acima das cabeças
  const cabe = Math.max(1, Math.floor((xBalcao - 14 - livre) / sp));
  const naFila = instavel ? cabe : Math.min(cabe, Math.round(r.lq));
  const corpo = 'M-7,-29 Q0,-32 7,-29 L9.5,-13 L6,-13 L5.5,-9 L5,0 L1.2,0 L0.6,-11 L-0.6,-11 L-1.2,0 L-5,0 L-5.5,-9 L-6,-13 L-9.5,-13 Z';
  const gente = (k, x0, cls, escala = 1) => { const tipo = k % 3; // 0 passageira com mala, 1 estivador de boné, 2 passageiro com sacola
    return s('g', { class: `fila-pessoa ${cls} t${tipo}`, transform: `translate(${x0} ${chao}) scale(${escala})` },
      s('path', { d: corpo }), s('circle', { cx: 0, cy: -36, r: 6 }),
      tipo === 1 ? s('path', { class: 'bone', d: 'M-6.5,-38 Q0,-46 6.5,-38 L10,-37 L-6.5,-37 Z' }) : null,
      tipo === 0 ? s('g', { class: 'mala' }, s('rect', { x: 9, y: -13, width: 9, height: 12, rx: 1.5 }), s('path', { d: 'M11.5,-13 v-3 h4 v3', fill: 'none' })) : null,
      tipo === 2 ? s('rect', { class: 'mala', x: -14, y: -20, width: 6, height: 9, rx: 1 }) : null); };
  const nAt = Math.min(e.c, 4);
  const balcao = svgFig(instavel ? L('Balcão: a fila não para de crescer', 'Counter: the queue keeps growing') : L(`Balcão com ${e.c} atendentes e cerca de ${fmt(r.lq)} pessoas na fila, em média`, `Counter with ${e.c} servers and about ${fmt(r.lq)} people queuing on average`), W, H,
    s('rect', { x: 0, y: chao, width: W, height: H - chao, class: 'fila-tablado' }),
    Array.from({ length: nAt }, (_, k) => gente(1, xBalcao + 14 + k * (44 / Math.max(1, nAt - 1 || 1)), 'atendente', esc0)),
    s('rect', { x: xBalcao, y: chao - 34 * esc0 + 6, width: 70, height: 34 * esc0 - 6, class: 'fila-balcao' }), s('rect', { x: xBalcao - 3, y: chao - 34 * esc0, width: 76, height: 7, class: 'fila-balcao-tampo' }),
    e.c > nAt ? s('text', { x: xBalcao + 35, y: chao - 12, class: 'eixo-tx fila-n', 'text-anchor': 'middle' }, `×${e.c}`) : null,
    Array.from({ length: naFila }, (_, k) => gente(k, xBalcao - 16 - k * sp, 'cliente', esc0)),
    instavel ? s('g', { class: 'fila-cresce' }, s('text', { x: 10, y: 16, class: 'eixo-tx alerta rot' }, L('a fila só cresce', 'it keeps growing')),
      s('path', { d: `M${estreito() ? 150 : 210},${H - 12 - 48 * esc0 - 6} L14,${H - 12 - 48 * esc0 - 6} m8,-6 l-8,6 l8,6`, class: 'fila-seta' })) : null);
  // curva de espera × ocupação (com c atendentes): por que 90% ocupado é perigoso
  // item 16 (rodada 5): ocupação de 20 em 20% (40%, 60%, 80%, 100%: nada colado), espera em minutos com "min" escrito
  const Wc = largSvg(560), Hc = 200, mc = { l: 42, r: 22, t: 26, b: 30 };
  const pts = [];
  for (let rho = 0.3; rho <= 0.97 + 1e-9; rho += 0.01) { const q = M.filaMMc({ lambda: rho * e.c * (60 / p.atendimentoMin), atendimentoMin: p.atendimentoMin, c: e.c }); if (q.estavel) pts.push([rho, q.wqMin]); }
  const eixoW = marcasBonitas(0, Math.max(5, Math.min(60, pts.at(-1)?.[1] || 5)), { maxInt: 4, inteiro: true }), maxW = eixoW.max;
  const xc = v => esc(v, 0.3, 1, mc.l, Wc - mc.r), yc = v => esc(Math.min(v, maxW), 0, maxW, Hc - mc.b, mc.t);
  const rotC = L(`Espera média na fila conforme a ocupação, com ${e.c} atendentes e ${fmt(p.atendimentoMin)} min por atendimento`, `Average queue wait by utilisation, with ${e.c} servers and ${fmt(p.atendimentoMin)} min per service`);
  const curva = h('figure', { class: 'lab-fig' }, h('figcaption', {}, L('Espera (min) × ocupação', 'Wait (min) × utilisation')),
    h('div', { class: 'lab-carta' }, svgFig(rotC, Wc, Hc,
      [0.4, 0.6, 0.8, 1].map(v => s('g', {}, s('line', { x1: xc(v), x2: xc(v), y1: mc.t, y2: Hc - mc.b, class: 'eixo-grade' }), s('text', { x: xc(v), y: Hc - 10, class: 'eixo-tx', 'text-anchor': 'middle' }, pct(v)))),
      eixoW.marcas.map(v => s('g', {}, v ? s('line', { x1: mc.l, x2: Wc - mc.r, y1: yc(v), y2: yc(v), class: 'eixo-grade' }) : null, s('text', { x: mc.l - 5, y: yc(v) + 4, class: 'eixo-tx', 'text-anchor': 'end' }, fmt(v, 0)))),
      s('text', { x: mc.l + 5, y: mc.t - 8, class: 'eixo-tx eixo-un' }, 'min'),
      eixosMao(mc.l, mc.t, Wc - mc.r, Hc - mc.b),
      s('polyline', { points: pts.map(([a, b]) => `${xc(a)},${yc(b)}`).join(' '), class: 'fila-curva' }),
      (() => { // o "agora" procura lugar longe da curva
        const obstC = caixasLinha(pts.map(([a, b]) => [xc(a), yc(b)])), limC = { x0: mc.l + 2, y0: mc.t, x1: Wc - mc.r, y1: Hc - mc.b - 4 };
        if (r.estavel) { const cx = xc(Math.max(0.3, r.rho)), cy = yc(r.wqMin); obstC.push(...caixasPontos([[cx, cy]], 8));
          const t0 = L(`agora: ${pct(r.rho)}`, `now: ${pct(r.rho)}`);
          const pos = rotuloLivre([{ x: cx - 10, y: cy - 10, anc: 'end' }, { x: cx + 10, y: cy - 10 }, { x: cx - 10, y: cy + 20, anc: 'end' }, { x: cx + 10, y: cy + 20 }, { x: mc.l + 8, y: mc.t + 14 }], t0, obstC, limC);
          return s('g', {}, s('circle', { cx, cy, r: 6, class: 'fila-agora' }), rotuloEl(pos, t0)); }
        const t0 = L(`agora: ${pct(r.rho)}, instável →`, `now: ${pct(r.rho)}, unstable →`);
        const pos = rotuloLivre([{ x: mc.l + 8, y: mc.t + 14 }, { x: xc(0.6), y: mc.t + 14, anc: 'middle' }, { x: xc(0.75), y: mc.t + 30, anc: 'end' }], t0, obstC, limC);
        return rotuloEl(pos, t0, 'alerta'); })())),
    // item 26 (rodada 5): cada traço do gráfico tem nome
    h('ul', { class: 'lab-legenda' }, h('li', {}, h('i', { class: 'leg-fila-curva', 'aria-hidden': 'true' }), L(`espera média na fila com ${e.c} ${e.c === 1 ? 'atendente' : 'atendentes'}`, `average queue wait with ${e.c} ${e.c === 1 ? 'server' : 'servers'}`)),
      r.estavel ? h('li', {}, h('i', { class: 'leg-fila-agora', 'aria-hidden': 'true' }), L('agora (a ocupação de hoje)', 'now (today\'s utilisation)')) : null),
    tabelaAlt(rotC, [L('Ocupação', 'Utilisation'), L('Espera média (min)', 'Average wait (min)')], pts.filter((_, i) => i % 10 === 0 || i === pts.length - 1).map(([a, b]) => [pct(a), fmt(b, 1)])));
  const melhorias = e.melhorias.length && pode(ex, 'aplicar') ? secao(L('Melhorias possíveis', 'Possible improvements'), h('ul', { class: 'lab-cartoes' }, e.melhorias.map(mh => { const on = e.aplicadas.includes(mh.id);
    return papel(mh.id, { tag: 'li', class: on ? 'feito' : '' }, h('p', { class: 'qd-texto' }, tx(mh.nome)),
      h('p', { class: 'lab-ajuda' }, [mh.atendimento_min != null ? L(`atendimento ${fmt(mh.atendimento_min)} min`, `service ${fmt(mh.atendimento_min)} min`) : null, mh.chegadas_h != null ? L(`chegadas ${fmt(mh.chegadas_h)}/h`, `arrivals ${fmt(mh.chegadas_h)}/h`) : null, mh.custo ? `${rs(mh.custo)}/h` : null].filter(Boolean).join(' · ')),
      btn(on ? L('Desfazer', 'Undo') : L('Aplicar', 'Apply'), () => disparar(on ? { a: 'desfazer', m: mh.id } : { a: 'aplicar', m: mh.id }), { class: on ? '' : 'forte', 'aria-pressed': String(on), 'data-k': `mel-${mh.id}` })); }))) : null;
  const comparar = e.comparaFilas ? secao(L('Uma fila só ou uma fila por atendente?', 'One queue or one per server?'),
    pode(ex, 'filas') ? carimbos(L('Arrumação das filas', 'Queue layout'), [['unica', L('Fila única', 'Single queue')], ['separadas', L('Filas separadas', 'Separate queues')]], e.filas, v => disparar({ a: 'filas', v }), 'filas', { rotVisivel: false }) : null,
    tabelaAlt(L('Comparação das filas', 'Queue comparison'), [L('Arrumação', 'Layout'), L('Ocupação', 'Utilisation'), L('Espera média', 'Average wait')],
      [[L('Fila única', 'Single queue'), pct(r.unica.rho), r.unica.estavel ? `${fmt(r.unica.wqMin)} min` : L('instável', 'unstable')], [L(`${e.c} filas separadas`, `${e.c} separate queues`), pct(r.separadas.rho), r.separadas.estavel ? `${fmt(r.separadas.wqMin)} min` : L('instável', 'unstable')]], true)) : null;
  let sim = null;
  if (pode(ex, 'simular') && (ex.permite || usaMeta(ex, 'simulou'))) {
    const q = e.sim;
    let g = null;
    if (q) {
      const Ws = largSvg(560), Hs = 140, ms = { l: 34, r: 8, t: 8, b: 24 }, eixoQ = marcasBonitas(0, Math.max(4, q.filaMax), { maxInt: 4, inteiro: true }), mx = eixoQ.max;
      const bw = (Ws - ms.l - ms.r) / q.amostras.length;
      const rotS = L(`Um dia sorteado: pessoas na fila a cada 15 minutos, durante ${e.horas} horas`, `A random day: people queuing every 15 minutes, over ${e.horas} hours`);
      g = h('figure', { class: 'lab-fig' }, h('figcaption', {}, L('Fila ao longo do dia (simulado)', 'Queue through the day (simulated)')),
        h('div', { class: 'lab-carta' }, svgFig(rotS, Ws, Hs, eixosMao(ms.l, ms.t, Ws - ms.r, Hs - ms.b), eixoQ.marcas.map(v => s('g', {}, v ? s('line', { x1: ms.l, x2: Ws - ms.r, y1: esc(v, 0, mx, Hs - ms.b, ms.t), y2: esc(v, 0, mx, Hs - ms.b, ms.t), class: 'eixo-grade' }) : null, s('text', { x: ms.l - 4, y: esc(v, 0, mx, Hs - ms.b, ms.t) + 4, class: 'eixo-tx', 'text-anchor': 'end' }, String(v)))),
          q.amostras.map((a, i) => s('rect', { x: ms.l + i * bw + 0.5, y: esc(a.fila, 0, mx, Hs - ms.b, ms.t), width: Math.max(1, bw - 1), height: Hs - ms.b - esc(a.fila, 0, mx, Hs - ms.b, ms.t), class: 'fila-barra' })),
          q.amostras.filter(a => a.min % 120 === 0).map(a => s('text', { x: ms.l + (a.min / 15) * bw, y: Hs - 8, class: 'eixo-tx', 'text-anchor': 'middle' }, `${a.min / 60}h`)))),
        h('ul', { class: 'lab-legenda' }, h('li', {}, h('i', { class: 'leg-fila-barra', 'aria-hidden': 'true' }), L('pessoas na fila, a cada 15 minutos', 'people queuing, every 15 minutes'))),
        tabelaAlt(rotS, [L('Minuto', 'Minute'), L('Na fila', 'Queuing')], q.amostras.map(a => [String(a.min), String(a.fila)])));
    }
    sim = secao(L('Um dia sorteado', 'A random day'), h('div', { class: 'lab-acoes' }, btn(q ? L('Sortear outro dia igual', 'Run the same day again') : L('Simular o dia', 'Simulate the day'), () => disparar({ a: 'simular' }), { class: 'forte', 'data-k': 'simular' })),
      q ? numeros(L('No dia sorteado', 'On the random day'), [[L('Atendidos', 'Served'), String(q.atendidos)], [L('Espera média', 'Average wait'), `${fmt(q.esperaMedia)} min`], [L('Maior espera', 'Longest wait'), `${fmt(q.esperaMax)} min`], [L('Maior fila', 'Longest queue'), String(q.filaMax)],
        q.noAlvo != null ? [L(`Atendidos em até ${fmt(e.alvo)} min`, `Served within ${fmt(e.alvo)} min`), pct(q.noAlvo)] : null]) : null, g);
  }
  return prancha(L('Fila de atendimento', 'Service queue'),
    h('div', { class: 'fila-topo' }, cont, h('div', { class: 'lab-carta fila-desenho' }, balcao)),
    numeros(L('A fila em média (modelo M/M/c)', 'The queue on average (M/M/c model)'), [
      [L('Chegadas (λ)', 'Arrivals (λ)'), L(`${fmt(p.lambda)} por hora`, `${fmt(p.lambda)} per hour`)],
      [L('Atendimento', 'Service'), L(`${fmt(p.atendimentoMin)} min (μ = ${fmt(r.mu)}/h cada)`, `${fmt(p.atendimentoMin)} min (μ = ${fmt(r.mu)}/h each)`)],
      [L('Ocupação (ρ)', 'Utilisation (ρ)'), pct(r.rho), r.rho >= 1 ? 'ruim' : r.rho > 0.85 ? 'atencao' : ''],
      instavel ? [L('Espera na fila', 'Queue wait'), L('instável: a fila cresce sem parar', 'unstable: the queue grows without end'), 'ruim largo'] : [L('Espera média na fila (Wq)', 'Average queue wait (Wq)'), `${fmt(r.wqMin)} min`, 'forte'],
      instavel ? null : [L('Tempo no balcão (W = Wq + atendimento)', 'Time at the counter (W = Wq + service)'), `${fmt(r.wMin)} min`],
      instavel ? null : [L('Pessoas na fila (Lq = λ·Wq)', 'People queuing (Lq = λ·Wq)'), fmt(r.lq)],
      instavel ? null : [L('Pessoas no balcão (L = λ·W)', 'People at the counter (L = λ·W)'), fmt(r.l)],
      !instavel && r.nivel != null ? [L(`Atendidos em até ${fmt(e.alvo)} min`, `Served within ${fmt(e.alvo)} min`), pct(r.nivel)] : null,
      e.custoAtendente != null ? [L('Custo por hora', 'Cost per hour'), rs(r.custo), e.orcamento != null && r.custo > e.orcamento ? 'ruim' : ''] : null,
      e.orcamento != null ? [L('Orçamento por hora', 'Budget per hour'), rs(e.orcamento)] : null,
    ]),
    h('p', { class: 'lab-ajuda fila-supoe' }, L('O modelo supõe chegadas ao acaso (Poisson), atendimento de duração variável (exponencial) e ninguém desistindo da fila. Com ocupação de 100% ou mais não existe média: a fila só cresce.', 'The model assumes random arrivals (Poisson), variable service time (exponential) and nobody leaving the queue. At 100% utilisation or more there is no average: the queue just grows.')),
    curva, melhorias, comparar, sim);
}

// =================================================================== painel
const NOMES_CAMPO = { vc: ['VC · variação de custo (VA − CR)', 'CV · cost variance (EV − AC)'], vpr: ['VPR · variação de prazo (VA − VP)', 'SV · schedule variance (EV − PV)'], idc: ['IDC · índice de desempenho de custo (VA ÷ CR)', 'CPI · cost performance index (EV ÷ AC)'],
  idp: ['IDP · índice de desempenho de prazo (VA ÷ VP)', 'SPI · schedule performance index (EV ÷ PV)'], ent: ['ENT · estimativa no término', 'EAC · estimate at completion'], ept: ['EPT · estimativa para terminar (ENT − CR)', 'ETC · estimate to complete (EAC − AC)'],
  vnt: ['VNT · variação no término (ONT − ENT)', 'VAC · variance at completion (BAC − EAC)'], idpt: ['IDPT · índice para terminar ((ONT − VA) ÷ (ONT − CR))', 'TCPI · to-complete index ((BAC − EV) ÷ (BAC − AC))'] };
const FORMULA_ENT = { idc: ['ENT = ONT ÷ IDC (o desempenho de custo continua igual)', 'EAC = BAC ÷ CPI (cost performance carries on)'], atipico: ['ENT = CR + (ONT − VA) (o desvio foi atípico)', 'EAC = AC + (BAC − EV) (the variance was atypical)'], idc_idp: ['ENT = CR + (ONT − VA) ÷ (IDC × IDP)', 'EAC = AC + (BAC − EV) ÷ (CPI × SPI)'] };
const TIPOS_IND = () => ([['antecedente', L('Antecedente (avisa antes)', 'Leading (warns early)')], ['consequente', L('Consequente (mostra o resultado)', 'Lagging (shows the result)')], ['vaidade', L('Vaidade (bonito, não guia decisão)', 'Vanity (looks good, guides nothing)')]]);
function APARELHO_PAINEL(e, disparar, ex, ui) {
  const P = M.helpers.PAINEL;
  // rodada 8, item 1: a planilha (onde se escreve) vem na primeira tela junto com a Curva S. No computador: a faixa dos
  // dados ao lado dos bilhetes e, embaixo, a planilha à esquerda e o gráfico baixo (cerca de 220 px) à direita. No
  // celular: o gráfico baixo abre a prancha, a faixa dos dados vem logo depois e a planilha em seguida; a tabela dos
  // números do gráfico fica para o fim.
  const largoPn = matchMedia('(min-width: 1021px)').matches, curto = estreito();
  let evmEl = null;
  if (e.modo === 'evm') {
    // no celular a faixa dos dados também é a legenda da Curva S: a amostra do traço vem antes da sigla (o nome inteiro
    // continua lá para o leitor de tela)
    const comCurva = e.periodos.length > 0;
    const nomeDado = (ab, resto, cls) => (curto ? [comCurva && cls ? h('i', { class: `pn-amostra leg-${cls}`, 'aria-hidden': 'true' }) : null, ab, vo(` · ${resto}`)] : `${ab} · ${resto}`);
    const dados = numeros(L('Os dados do projeto', 'The project data'), [
      [L(nomeDado('VP', 'valor planejado', 'vp'), nomeDado('PV', 'planned value', 'vp')), rs(e.vp)], [L(nomeDado('VA', 'valor agregado', 'va'), nomeDado('EV', 'earned value', 'va')), rs(e.va)], [L(nomeDado('CR', 'custo real', 'cr'), nomeDado('AC', 'actual cost', 'cr')), rs(e.cr)], [L(nomeDado('ONT', 'orçamento no término'), nomeDado('BAC', 'budget at completion')), rs(e.ont)]], { cls: 'pn-dados' });
    const ajudaEnt = e.campos.includes('ent') ? [L('Para o ENT, use: ', 'For the EAC, use: '), L(...FORMULA_ENT[e.formula])] : null;
    // a planilha de papel pautado do escritório do porto: uma linha por conta, a resposta escrita na pauta
    const planilha = h('div', { class: 'pn-planilha' }, h('p', { class: 'pn-planilha-tit', 'aria-hidden': 'true' }, L('Planilha de valor agregado', 'Earned value worksheet')),
      h('ul', { class: 'pn-campos' }, e.campos.map(cp => { const v = e.valores[cp]; const ok = P.campoOk(e, cp);
        return h('li', { class: `pn-campo${v != null ? (ok ? ' ok' : ' nao') : ''}` },
          pode(ex, 'preencher') ? campoNum(L(...NOMES_CAMPO[cp]), v != null ? fmt(v, 4) : '', val => disparar({ a: 'preencher', campo: cp, v: lerNum(val) }), `cp-${cp}`, { largura: 'medio', ajuda: cp === 'ent' ? ajudaEnt : null }) : h('p', {}, L(...NOMES_CAMPO[cp])),
          v != null ? h('p', { class: ok ? 'lab-ok pn-confere' : 'lab-erro-tx pn-refaz' }, ok ? L('Confere', 'Checks out') : L('Ainda não confere: refaça a conta.', 'Doesn\'t check out yet: redo the sum.')) : null); })));
    let fig = null, legenda = null, tabela = null;
    if (e.periodos.length) {
      // item 25 (rodada 5): a escala vai até as curvas (não até o ONT); o ONT acima delas vira uma marca escrita no alto, à direita
      const maxSerie = Math.max(1, ...e.periodos.flatMap(p => [p.vp, p.va, p.cr].filter(v => typeof v === 'number')));
      const ontDentro = e.ont && e.ont <= maxSerie * 1.25;
      const n = e.periodos.length, eixoV = marcasBonitas(0, Math.max(maxSerie, ontDentro ? e.ont : 0) * 1.04, { maxInt: curto ? 4 : 5 }), maxV = eixoV.max;
      const rotV = v => (v ? fmt(v / 1000, Math.max(0, eixoV.casas - 3)) + L(' mil', 'k') : '0');
      const W = curto ? largSvg(580) : largoPn ? 460 : 640, H = curto ? 150 : largoPn ? 230 : 210, m = { l: Math.max(40, Math.ceil(Math.max(...eixoV.marcas.map(v => medeTx(rotV(v), fsDesenho()))) + 10)), r: 12, t: 12, b: 28 };
      const x = i => esc(i, 0, n - 1 || 1, m.l, W - m.r), y = v => esc(v, 0, maxV, H - m.b, m.t);
      const serie = (k, cls) => { const pts = e.periodos.map((p, i) => [i, p[k]]).filter(([, v]) => typeof v === 'number'); return pts.length ? s('polyline', { points: pts.map(([i, v]) => `${x(i)},${y(v)}`).join(' '), class: `pn-${cls}` }) : null; };
      const rot = L('Curva S: valor planejado, valor agregado e custo real acumulados por período', 'S-curve: cumulative planned value, earned value and actual cost by period');
      fig = h('figure', { class: 'lab-fig pn-fig' }, h('figcaption', { class: curto ? 'visualmente-oculto' : null }, L('Curva S (acumulado)', 'S-curve (cumulative)')),
        h('div', { class: 'lab-carta' }, svgFig(rot, W, H, eixosMao(m.l, m.t, W - m.r, H - m.b), eixoV.marcas.map(v => s('g', {}, s('line', { x1: m.l, x2: W - m.r, y1: y(v), y2: y(v), class: 'eixo-grade' }), s('text', { x: m.l - 5, y: y(v) + 4, class: 'eixo-tx', 'text-anchor': 'end' }, rotV(v)))),
          e.periodos.map((p, i) => s('text', { x: x(i), y: H - 8, class: 'eixo-tx', 'text-anchor': 'middle' }, tx(p.rot) || String(i + 1))),
          ontDentro ? s('line', { x1: m.l, x2: W - m.r, y1: y(e.ont), y2: y(e.ont), class: 'pn-ont' }) : null,
          ontDentro ? s('text', { x: W - m.r - 4, y: y(e.ont) - 6, class: 'eixo-tx rot pn-ont-tx', 'text-anchor': 'end' }, L(`ONT ${rotV(e.ont)}`, `BAC ${rotV(e.ont)}`)) : null,
          e.ont && !ontDentro ? s('text', { x: W - m.r - 4, y: m.t + 12, class: 'eixo-tx rot pn-ont-tx', 'text-anchor': 'end' }, L(`↑ ONT: ${rotV(e.ont)} (acima)`, `↑ BAC: ${rotV(e.ont)} (above)`)) : null,
          serie('vp', 'vp'), serie('va', 'va'), serie('cr', 'cr'))));
      // no celular a legenda é uma linha só (os nomes inteiros estão na faixa dos dados, para o leitor de tela também)
      legenda = curto ? h('ul', { class: 'lab-legenda pn-legenda curta' }, h('li', {}, h('i', { class: 'leg-ont', 'aria-hidden': 'true' }), L('ONT · orçamento no término', 'BAC · budget at completion')))
        : h('ul', { class: 'lab-legenda pn-legenda' }, h('li', {}, h('i', { class: 'leg-vp', 'aria-hidden': 'true' }), curto ? L('VP · planejado', 'PV · planned') : L('VP · valor planejado', 'PV · planned value')), h('li', {}, h('i', { class: 'leg-va', 'aria-hidden': 'true' }), curto ? L('VA · agregado', 'EV · earned') : L('VA · valor agregado', 'EV · earned value')), h('li', {}, h('i', { class: 'leg-cr', 'aria-hidden': 'true' }), curto ? L('CR · custo real', 'AC · actual cost') : L('CR · custo real', 'AC · actual cost')),
        e.ont && (ontDentro || !curto) ? h('li', {}, ontDentro ? h('i', { class: 'leg-ont', 'aria-hidden': 'true' }) : null, ontDentro ? (curto ? 'ONT' : L('ONT · orçamento no término', 'BAC · budget at completion')) : L(`ONT · orçamento no término: ${rs(e.ont)}, acima do topo do gráfico`, `BAC · budget at completion: ${rs(e.ont)}, above the top of the chart`)) : null);
      tabela = tabelaAlt(rot, [L('Período', 'Period'), L('VP', 'PV'), L('VA', 'EV'), L('CR', 'AC')], e.periodos.map((p, i) => [tx(p.rot) || String(i + 1), rs(p.vp), p.va != null ? rs(p.va) : '—', p.cr != null ? rs(p.cr) : '—']));
      if (largoPn) fig.append(legenda, tabela);
      else if (!curto || ontDentro) fig.append(legenda);
    }
    evmEl = largoPn ? [dados, h('div', { class: 'pn-mesa' }, planilha, fig)] : [fig, dados, planilha, tabela];
  }
  let inds = null;
  if (e.indicadores.length) {
    const fmtInd = (v, x) => (typeof v === 'number' ? `${fmt(v, 2)}${x.unidade ? ` ${tx(x.unidade)}` : ''}` : '—');
    inds = secao(L('Indicadores', 'Indicators'),
      e.escolher != null ? h('p', { class: 'lab-ajuda' }, L(`Escolha ${e.escolher} para o painel (${e.escolhidos.length} escolhidos).`, `Pick ${e.escolher} for the dashboard (${e.escolhidos.length} picked).`)) : null,
      h('ul', { class: 'lab-cartoes pn-inds' }, e.indicadores.map(x => {
        const depois = e.valores[x.id] ?? x.depois;
        const melhorou = typeof depois === 'number' && typeof x.antes === 'number' ? (x.melhor === 'menor' ? depois < x.antes : depois > x.antes) : null;
        return papel(x.id, { tag: 'li', class: `pn-ind${e.escolhidos.includes(x.id) ? ' escolhido' : ''}` },
          h('p', { class: 'qd-texto' }, tx(x.nome)),
          typeof x.antes === 'number' ? h('p', { class: 'pn-antes' }, `${L('antes', 'before')} ${fmtInd(x.antes, x)} → ${L('depois', 'after')} ${fmtInd(depois, x)}`,
            melhorou != null ? h('strong', { class: melhorou ? 'lab-ok' : 'lab-erro-tx' }, melhorou ? L(' · melhorou', ' · improved') : L(' · não melhorou', ' · did not improve')) : null, x.melhor ? h('small', {}, x.melhor === 'menor' ? L(' (menor é melhor)', ' (lower is better)') : L(' (maior é melhor)', ' (higher is better)')) : null) : null,
          pode(ex, 'classificar') && x.tipo_certo ? carimbos(L('Este indicador é…', 'This indicator is…'), TIPOS_IND(), e.classes[x.id] || null, v => v && disparar({ a: 'classificar', id: x.id, tipo: v }), `ind-${x.id}`) : null,
          e.escolher != null && pode(ex, 'escolher') ? btn(e.escolhidos.includes(x.id) ? L('No painel ✓', 'On the dashboard ✓') : L('Pôr no painel', 'Put on the dashboard'), () => disparar({ a: 'escolher', id: x.id, v: !e.escolhidos.includes(x.id) }), { class: 'mini', 'aria-pressed': String(e.escolhidos.includes(x.id)), 'data-k': `esc-${x.id}`, 'aria-label': `${L('Pôr no painel', 'Put on the dashboard')}: ${tx(x.nome)}` }) : null);
      })));
  }
  return prancha(e.modo === 'evm' ? L('Painel de valor agregado', 'Earned value dashboard') : L('Painel de indicadores', 'Indicator dashboard'), ...(evmEl || []), inds);
}

const APARELHOS = { quadro: APARELHO_QUADRO, eap: APARELHO_EAP, rede: APARELHO_REDE, recursos: APARELHO_RECURSOS, riscos: APARELHO_RISCOS, processo: APARELHO_PROCESSO, controle: APARELHO_CONTROLE, linha: APARELHO_LINHA, fila: APARELHO_FILA, painel: APARELHO_PAINEL };
