// Otter.ops: o laboratório. Desenha cada aparelho simulado a partir do estado (lab-modelos.js), dispara as ações
// e mostra as metas da missão se cumprindo ao vivo. Tudo funciona com mouse, toque e só teclado.
import { tx, L, praToque } from './i18n.js';
import { h, rico, anunciar } from './ui.js';
import * as M from './lab-modelos.js';

let serie = 0;
const nid = p => `${p}-${++serie}`;
const ico = (nome, extra = '') => h('span', { class: `lab-ico ico-${nome} ${extra}`, 'aria-hidden': 'true' });
const btn = (rot, fn, attrs = {}) => h('button', { type: 'button', class: `lab-btn ${attrs.class || ''}`, onclick: fn, ...Object.fromEntries(Object.entries(attrs).filter(([k]) => k !== 'class')) }, rot);
// no celular e no tablet as dicas falam em tocar; com mouse, em clicar (e só aí citam Enter e setas)
const toque = () => matchMedia('(pointer: coarse)').matches; // (o mesmo critério de praToque, em i18n.js)
const campo = (rot, input, ajuda) => { const id = input.id || nid('c'); input.id = id; return h('div', { class: 'lab-campo' }, h('label', { for: id }, rot), input, ajuda ? h('p', { class: 'lab-ajuda' }, ajuda) : null); };
const numBR = v => (typeof v === 'number' ? (Number.isInteger(v) ? String(v) : v.toFixed(2)).replace('.', L(',', '.')) : v);

const MSGS = {
  nomeVazio: ['Dê um nome antes de confirmar.', 'Give it a name before confirming.'],
  nomeExiste: ['Já existe um item com esse nome aqui.', 'There is already an item with that name here.'],
  nomeInvalido: ['Nomes de arquivo não podem ter \\ / : * ? " < > |', 'File names can\'t contain \\ / : * ? " < > |'],
  dentroDeSi: ['Uma pasta não cabe dentro dela mesma.', 'A folder can\'t go inside itself.'],
  zipNome: ['O arquivo compactado precisa terminar em .zip e ter algo dentro.', 'The compressed file must end in .zip and contain something.'],
  semDestino: ['Falta para quem mandar.', 'Who is it going to?'],
  enderecoInvalido: ['Um dos endereços não parece um e-mail (nome@dominio).', 'One of the addresses doesn\'t look like an email (name@domain).'],
  grande: ['Os anexos passam do limite deste serviço de e-mail. Mande um arquivo menor ou um link.', 'The attachments are over this email service\'s limit. Send a smaller file or a link.'],
  semAssunto: ['Escreva um assunto: é o que a pessoa lê antes de abrir.', 'Write a subject: it\'s what the person reads before opening.'],
  enviado: ['Enviado.', 'Sent.'],
  exportado: ['Arquivo exportado.', 'File exported.'],
  assinarSoPdf: ['A assinatura vai num PDF: exporte primeiro.', 'The signature goes on a PDF: export first.'],
  camposFaltando: ['Há campos obrigatórios em branco.', 'Some required fields are blank.'],
  assinado: ['Documento assinado eletronicamente.', 'Document signed electronically.'],
  sincronizouApagar: ['Apagado da nuvem: a sincronização apaga também nos outros aparelhos. Fica 30 dias na lixeira.', 'Deleted from the cloud: syncing deletes it on your other devices too. It stays 30 days in the bin.'],
  naoConfere: ['As duas senhas não são iguais.', 'The two passwords don\'t match.'],
  'senha:curta': ['Curta demais: use pelo menos 15 caracteres. Uma frase com palavras soltas é fácil de lembrar.', 'Too short: use at least 15 characters. A phrase of loose words is easy to remember.'],
  'senha:vazada': ['Essa senha está em listas de senhas vazadas. Os golpistas tentam essas primeiro.', 'That password is on leaked-password lists. Scammers try those first.'],
  'senha:repetida': ['Você já usa essa senha em outro lugar. Se um site vazar, os outros caem junto.', 'You already use that password elsewhere. If one site leaks, the others fall too.'],
  'senha:pessoal': ['Tem dado pessoal (nome, ano, bicho, cidade): é a primeira coisa que alguém tenta.', 'It has personal data (name, year, pet, town): that\'s the first thing anyone tries.'],
  'senha:sequencia': ['Tem sequência ou repetição de teclado (123456, qwerty, aaaa).', 'It has a keyboard sequence or repetition (123456, qwerty, aaaa).'],
  senhaTrocada: ['Senha trocada.', 'Password changed.'],
  codigoErrado: ['Código errado. Confira no aparelho e digite de novo.', 'Wrong code. Check the device and type it again.'],
  duasEtapasLigada: ['Verificação em duas etapas ligada. Guarde os códigos de recuperação.', 'Two-step verification is on. Keep the recovery codes.'],
  chaveCriada: ['Chave de acesso criada: este celular confirma que é você com o dedo ou o rosto.', 'Passkey created: this phone confirms it\'s you with your finger or face.'],
  pixInvalido: ['Código Pix não reconhecido.', 'Pix code not recognised.'],
  pixEnviado: ['Pix enviado.', 'Pix sent.'],
  contestado: ['Contestação aberta pelo MED: o banco analisa em até 7 dias.', 'Dispute opened through MED: the bank reviews it within 7 days.'],
  contestadoForaMed: ['Pedido registrado, mas o MED só vale para golpe, fraude ou coação. Para Pix errado, fale com quem recebeu.', 'Request logged, but MED only covers scams, fraud or coercion. For a mistaken Pix, contact the recipient.'],
  pedidoVazio: ['Escolha ao menos uma peça do pedido.', 'Pick at least one piece of the request.'],
};
const msgTx = k => (MSGS[k] ? L(...MSGS[k]) : '');

// ---------- a casca: metas, recomeçar, recado ----------
export function laboratorio(ex) {
  let e = M.criar(ex.aparelho, ex.cenario);
  let travado = false;
  const ui = {};  // estado só da tela (seleção, painéis abertos) que sobrevive ao redesenho
  const tela = h('div', { class: `lab-aparelho lab-${ex.aparelho}` });
  const recado = h('p', { class: 'lab-recado', role: 'status', 'aria-live': 'polite' });
  const lista = h('ul', { class: 'lab-metas-lista' });
  // no celular a lista vira uma etiqueta que se abre ao tocar, para o aparelho caber na primeira tela
  const contagem = h('span', { class: 'lab-metas-n' });
  const metas = h('details', { class: 'lab-metas', open: !matchMedia('(max-width: 760px)').matches },
    h('summary', { class: 'lab-metas-tit' }, L('O que fazer', 'What to do'), contagem), lista);
  const recomecar = h('button', { type: 'button', class: 'btn couro lab-recomecar', onclick: () => { if (travado) return; e = M.criar(ex.aparelho, ex.cenario); avisou = false; for (const k of Object.keys(ui)) if (k !== 'redesenhar') delete ui[k]; desenhar(); recado.textContent = L('Laboratório recomeçado do zero.', 'Lab restarted from scratch.'); } }, L('Recomeçar', 'Start over'));
  const raiz = h('div', { class: 'lab' }, metas, tela, recado);
  let avisou = false;

  // metas "não" (cuidados) nunca começam verdes: ficam neutras, com o escudo; quebrou, ficam em terracota;
  // só viram "cumprido" quando o laboratório se confere (verificação final) com todas as metas boas feitas
  // meta que já vem cumprida no cenário inicial ("manter as fotos", "não pôr o CPF") também é um cuidado: não nasce verde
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
    return sit;
  }
  function disparar(acao, op = {}) {
    if (travado) return;
    const antes = ex.metas.map(m => M.cumpre(ex.aparelho, e, m));
    M.aplicar(ex.aparelho, e, acao);
    if (op.render !== false) desenhar(op.foco);
    else pintarMetas();
    const depois = pintarMetas();
    if (e.msg) recado.textContent = msgTx(e.msg);
    const quebrou = ex.metas.findIndex((m, i) => cuidado[i] && antes[i] && !depois[i]);
    if (quebrou >= 0) {
      recado.textContent = `${L('Opa: ', 'Oops: ')}${tx(ex.metas[quebrou].alerta || ex.metas[quebrou].t)} ${L('Use Recomeçar para tentar de novo.', 'Use Start over to try again.')}`;
      raiz.dispatchEvent(new CustomEvent('lab-alerta', { bubbles: true, detail: { meta: quebrou } }));
    } else if (depois.every(Boolean) && !avisou) {
      avisou = true;
      raiz.dispatchEvent(new CustomEvent('lab-pronto', { bubbles: true }));
    } else {
      const nova = depois.findIndex((v, i) => v && !antes[i] && !cuidado[i]);
      if (nova >= 0) anunciar(`${L('Meta cumprida: ', 'Goal met: ')}${tx(ex.metas[nova].t).replace(/\*\*|`/g, '')}`);
    }
  }
  ui.redesenhar = foco => desenhar(foco);
  // os testes automáticos aplicam a solução do conteúdo pelo mesmo caminho dos cliques (ver testes/ajudante.mjs)
  raiz.aplicarAcao = acao => disparar(acao);
  function desenhar(foco) {
    const ativo = foco || document.activeElement?.closest?.('.lab-aparelho') === tela && document.activeElement.getAttribute('data-k');
    tela.replaceChildren(APARELHOS[ex.aparelho](e, disparar, ex, ui));
    if (ativo) tela.querySelector(`[data-k="${CSS.escape(ativo)}"]`)?.focus({ preventScroll: true });
    pintarMetas();
  }
  desenhar();
  return {
    el: raiz, recomecar,
    focar: () => tela.querySelector('button, input, select, textarea'),
    conferir() {
      const sit = pintarMetas(true);
      if (sit.every(Boolean)) return { ok: true, detalhe: 'lab ok' };
      const q = ex.metas.findIndex((m, i) => cuidado[i] && !sit[i]);
      if (q >= 0) return { ok: false, msg: `${tx(ex.metas[q].alerta || ex.metas[q].t)} ${L('Recomece e tente sem isso.', 'Start over and try without that.')}`, detalhe: `lab nao ${q}` };
      const falta = ex.metas.filter((m, i) => !sit[i]);
      return { ok: false, quase: falta.length === 1, msg: L(`Falta: ${tx(falta[0].t).replace(/\*\*|`/g, '')}`, `Still to do: ${tx(falta[0].t).replace(/\*\*|`/g, '')}`), detalhe: `lab falta ${falta.length}` };
    },
    travar() { travado = true; raiz.classList.add('travado'); raiz.querySelectorAll('button, input, select, textarea').forEach(x => { x.disabled = true; }); },
    estado: () => e,
  };
}

// moldura de computador (janela com barra de título) ou de celular
const janela = (titulo, ...corpo) => h('div', { class: 'lab-tela-pc' }, h('div', { class: 'lab-janela' },
  h('div', { class: 'lab-barra-tit' }, h('span', { class: 'lab-tit-tx' }, titulo), h('span', { class: 'lab-controles', 'aria-hidden': 'true' }, h('i', { class: 'c-min' }), h('i', { class: 'c-max' }), h('i', { class: 'c-fechar' }))), ...corpo));
// serviço web (e-mail, nuvem, conta, assistente): a mesma janela de navegador do laboratório do navegador, com a aba e o endereço
const janelaWeb = (aba, host, caminho, ...corpo) => janela(L('Navegador', 'Browser'),
  h('div', { class: 'nav-abas', 'aria-hidden': 'true' }, h('span', { class: 'nav-aba atual' }, h('i', { class: 'aba-fav' }), h('span', { class: 'aba-tx' }, aba), h('b', {}, '×')), h('span', { class: 'nav-aba-mais' }, '+')),
  h('div', { class: 'nav-barra web-barra', 'aria-hidden': 'true' }, h('span', { class: 'web-seta' }, '←'), h('span', { class: 'nav-recarregar' }, '⟳'),
    h('span', { class: 'lab-url' }, h('span', { class: 'lab-cadeado' }), h('span', { class: 'url-tx' }, `https://${host}`, h('span', { class: 'url-caminho' }, caminho))), h('span', { class: 'nav-perfil' }, h('i'))),
  ...corpo);
const fone = (...corpo) => h('div', { class: 'lab-fone' }, h('div', { class: 'lab-fone-topo', 'aria-hidden': 'true' }, h('span', {}, '9:41'), h('span', { class: 'lab-fone-camera' }), h('span', {}, '▮▮▮ 78%')), h('div', { class: 'lab-fone-tela', tabindex: '0', role: 'region', 'aria-label': L('Tela do celular', 'Phone screen') }, ...corpo));

// =================================================================== arquivos
function nomeVisivel(e, n) {
  const nome = tx(n.nome);
  if (n.filhos || e.extensoes) return nome;
  return nome.replace(/\.[a-z0-9]{1,5}$/i, '');
}
const ROT_TIPO = { pasta: ['Pasta', 'Folder'], pdf: ['Documento PDF', 'PDF document'], imagem: ['Imagem', 'Image'], texto: ['Documento de texto', 'Text document'], planilha: ['Planilha', 'Spreadsheet'], audio: ['Áudio', 'Audio'], video: ['Vídeo', 'Video'], zip: ['Arquivo compactado', 'Compressed file'], programa: ['Programa (aplicativo)', 'Program (application)'], slides: ['Apresentação', 'Presentation'], outro: ['Arquivo', 'File'] };
function APARELHO_ARQ(e, disparar, ex, ui) {
  const A = M.helpers.ARQ;
  const pasta = A.no(e, e.atual)?.n || e.raiz;
  const sel = ui.sel && A.no(e, ui.sel) ? ui.sel : null;
  const permite = new Set(ex.permite || ['criarPasta', 'renomear', 'mover', 'apagar', 'lixeira']);
  const itens = (e.busca ? A.todos(e).filter(n => n.id !== 'raiz' && M.norm(tx(n.nome)).includes(M.norm(e.busca))) : pasta.filhos);
  const caminho = A.caminho(e, pasta.id);
  const pedir = (tipo, id) => { ui.painel = { tipo, id }; disparar({ a: 'menu', id, via: 'painel' }, { foco: 'painel' }); };
  const fecharPainel = () => { ui.painel = null; };
  const teclas = (ev, n) => {
    const k = ev.key, ctrl = ev.ctrlKey || ev.metaKey;
    if (k === 'Enter') { ev.preventDefault(); disparar({ a: 'abrir', id: n.id, via: 'enter' }); }
    else if (k === 'F2' && permite.has('renomear')) { ev.preventDefault(); ui.sel = n.id; ui.painel = { tipo: 'renomear', id: n.id }; disparar({ a: 'menu', id: n.id, via: 'teclado' }, { foco: 'painel' }); }
    else if (k === 'Delete' && permite.has('apagar')) { ev.preventDefault(); disparar({ a: 'apagar', id: n.id, via: 'teclado' }, { foco: 'lista' }); }
    else if ((k === 'ContextMenu' || (k === 'F10' && ev.shiftKey))) { ev.preventDefault(); ui.sel = n.id; ui.menu = n.id; disparar({ a: 'menu', id: n.id, via: 'teclado' }, { foco: 'menu0' }); }
    else if (ctrl && /^[cxv]$/i.test(k)) { ev.preventDefault(); disparar(k.toLowerCase() === 'v' ? { a: 'colar', via: 'teclado' } : { a: k.toLowerCase() === 'c' ? 'areaCopiar' : 'areaRecortar', id: n.id, via: 'teclado' }, { foco: `it-${n.id}` }); }
    else if (ctrl && /^z$/i.test(k)) { ev.preventDefault(); disparar({ a: 'desfazer', via: 'teclado' }); }
    else if (k === 'Backspace' && !ev.target.matches('input')) { ev.preventDefault(); disparar({ a: 'subir', via: 'teclado' }); }
  };
  const linha = n => {
    const tipo = M.tipoArq(n);
    const li = h('li', { class: `arq-item${sel === n.id ? ' sel' : ''} tipo-${tipo}`, draggable: 'true' });
    const b = h('button', { type: 'button', class: 'arq-bt', 'data-k': `it-${n.id}`, 'aria-pressed': String(sel === n.id),
      // sem aria-label: o nome acessível é o próprio texto visível (nome, tipo, tamanho), com vírgulas escondidas entre eles
      onclick: () => { ui.sel = n.id; ui.menu = null; disparar({ a: 'menu', id: n.id, via: 'selecionar' }, { foco: `it-${n.id}` }); },
      ondblclick: () => disparar({ a: 'abrir', id: n.id, via: 'duploClique' }),
      oncontextmenu: ev => { ev.preventDefault(); ui.sel = n.id; ui.menu = n.id; disparar({ a: 'menu', id: n.id, via: 'botaoDireito' }, { foco: 'menu0' }); },
      onkeydown: ev => teclas(ev, n),
      // no celular, tocar e segurar abre o mesmo menu do botão direito (o iPhone não dispara contextmenu)
      onpointerdown: ev => { if (ev.pointerType !== 'touch') return; clearTimeout(ui.segura); ui.segura = setTimeout(() => { ui.sel = n.id; ui.menu = n.id; disparar({ a: 'menu', id: n.id, via: 'botaoDireito' }, { foco: 'menu0' }); }, 600); },
      onpointerup: () => clearTimeout(ui.segura), onpointercancel: () => clearTimeout(ui.segura), onpointermove: () => clearTimeout(ui.segura) },
    ico(tipo), h('span', { class: 'arq-nome' }, nomeVisivel(e, n)), h('span', { class: 'visualmente-oculto' }, ', '), h('span', { class: 'arq-tipo' }, L(...ROT_TIPO[tipo])), h('span', { class: 'visualmente-oculto' }, ', '), h('span', { class: 'arq-tam' }, n.filhos ? `${n.filhos.length} ${n.filhos.length === 1 ? L('item', 'item') : L('itens', 'items')}` : M.tamanhoTx(n.tam || 0)));
    li.append(b);
    li.addEventListener('dragstart', ev => { ev.dataTransfer.setData('text/plain', n.id); ev.dataTransfer.effectAllowed = 'move'; });
    if (n.filhos) {
      li.addEventListener('dragover', ev => { ev.preventDefault(); li.classList.add('alvo'); });
      li.addEventListener('dragleave', () => li.classList.remove('alvo'));
      li.addEventListener('drop', ev => { ev.preventDefault(); const id = ev.dataTransfer.getData('text/plain'); if (id && id !== n.id) disparar({ a: 'mover', id, para: n.id, via: 'arrastar' }); });
    }
    if (ui.menu === n.id) li.append(menuContexto(n));
    return li;
  };
  const menuContexto = n => h('ul', { class: 'arq-menu', role: 'menu', 'aria-label': L('Menu do item', 'Item menu') },
    [['abrir', L('Abrir', 'Open'), () => disparar({ a: 'abrir', id: n.id, via: 'menu' })],
      permite.has('renomear') && ['renomear', L('Renomear', 'Rename'), () => { ui.menu = null; pedir('renomear', n.id); }],
      permite.has('mover') && ['mover', L('Mover para…', 'Move to…'), () => { ui.menu = null; pedir('mover', n.id); }],
      permite.has('copiar') && ['copiar', L('Copiar para…', 'Copy to…'), () => { ui.menu = null; pedir('copiar', n.id); }],
      permite.has('apagar') && ['apagar', L('Mover para a lixeira', 'Move to bin'), () => { ui.menu = null; disparar({ a: 'apagar', id: n.id, via: 'menu' }); }],
      ['fechar', L('Fechar menu', 'Close menu'), () => { ui.menu = null; disparar({ a: 'menu', id: n.id, via: 'fecharMenu' }); }]]
      .filter(Boolean).map(([k, rot, fn], i) => h('li', { role: 'none' }, h('button', { type: 'button', role: 'menuitem', 'data-k': `menu${i}`, onclick: fn,
        onkeydown: ev => { if (ev.key === 'Escape') { ui.menu = null; disparar({ a: 'menu', id: n.id, via: 'fecharMenu' }, { foco: `it-${n.id}` }); } } }, rot))));
  // painel de renomear / mover / copiar / nova pasta / compactar
  let painel = null;
  if (ui.painel) {
    const P = ui.painel, alvo = P.id && A.no(e, P.id)?.n;
    if (P.tipo === 'renomear' && alvo) {
      const inp = h('input', { type: 'text', value: tx(alvo.nome), 'data-k': 'painel', autocomplete: 'off', spellcheck: 'false' });
      painel = h('form', { class: 'arq-painel', onsubmit: ev => { ev.preventDefault(); fecharPainel(); disparar({ a: 'renomear', id: alvo.id, nome: inp.value, via: 'painel' }, { foco: `it-${alvo.id}` }); } },
        campo(L('Novo nome (com a extensão)', 'New name (with the extension)'), inp, L('A extensão é o final depois do ponto, como .pdf ou .jpg. Ela diz que tipo de arquivo é.', 'The extension is the ending after the dot, like .pdf or .jpg. It says what kind of file it is.')),
        h('div', { class: 'arq-painel-bts' }, h('button', { type: 'submit', class: 'lab-btn forte' }, L('Renomear', 'Rename')), btn(L('Cancelar', 'Cancel'), () => { fecharPainel(); disparar({ a: 'menu', id: alvo.id, via: 'cancelar' }); })));
    } else if ((P.tipo === 'mover' || P.tipo === 'copiar') && alvo) {
      const pastas = A.todos(e).filter(n => n.filhos && n.id !== alvo.id && !A.caminho(e, n.id).some(x => x.id === alvo.id));
      painel = h('div', { class: 'arq-painel', role: 'group', 'aria-label': P.tipo === 'mover' ? L('Mover para', 'Move to') : L('Copiar para', 'Copy to') },
        h('p', { class: 'arq-painel-tit' }, `${P.tipo === 'mover' ? L('Mover', 'Move') : L('Copiar', 'Copy')} “${nomeVisivel(e, alvo)}” ${L('para:', 'to:')}`),
        h('ul', { class: 'arq-destinos' }, pastas.map((n, i) => h('li', {}, h('button', { type: 'button', class: 'lab-btn', 'data-k': i ? `dest-${n.id}` : 'painel', onclick: () => { fecharPainel(); disparar({ a: P.tipo, id: alvo.id, para: n.id, via: 'painel' }); } },
          ico('pasta'), A.caminho(e, n.id).map(x => tx(x.nome)).join(' › '))))),
        btn(L('Cancelar', 'Cancel'), () => { fecharPainel(); disparar({ a: 'menu', id: alvo.id, via: 'cancelar' }); }));
    } else if (P.tipo === 'nova') {
      const inp = h('input', { type: 'text', 'data-k': 'painel', autocomplete: 'off' });
      painel = h('form', { class: 'arq-painel', onsubmit: ev => { ev.preventDefault(); fecharPainel(); disparar({ a: 'criarPasta', em: e.atual, nome: inp.value, via: 'painel' }); } },
        campo(L('Nome da nova pasta', 'New folder name'), inp), h('div', { class: 'arq-painel-bts' }, h('button', { type: 'submit', class: 'lab-btn forte' }, L('Criar pasta', 'Create folder')), btn(L('Cancelar', 'Cancel'), () => { fecharPainel(); disparar({ a: 'menu', via: 'cancelar' }); })));
    } else if (P.tipo === 'zip') {
      const marc = new Set(); const inp = h('input', { type: 'text', 'data-k': 'painel', value: L('pacote.zip', 'bundle.zip'), autocomplete: 'off' });
      painel = h('form', { class: 'arq-painel', onsubmit: ev => { ev.preventDefault(); fecharPainel(); disparar({ a: 'compactar', em: e.atual, ids: [...marc], nome: inp.value, via: 'painel' }); } },
        h('fieldset', {}, h('legend', {}, L('O que vai dentro do .zip', 'What goes inside the .zip')), pasta.filhos.filter(n => !n.filhos).map(n => { const id = nid('z'); return h('div', { class: 'lab-check-linha' }, h('input', { type: 'checkbox', id, onchange: ev => (ev.target.checked ? marc.add(n.id) : marc.delete(n.id)) }), h('label', { for: id }, `${tx(n.nome)} · ${M.tamanhoTx(n.tam || 0)}`)); })),
        campo(L('Nome do arquivo compactado', 'Compressed file name'), inp), h('div', { class: 'arq-painel-bts' }, h('button', { type: 'submit', class: 'lab-btn forte' }, L('Compactar', 'Compress')), btn(L('Cancelar', 'Cancel'), () => { fecharPainel(); disparar({ a: 'menu', via: 'cancelar' }); })));
    }
  }
  const aberto = e.aberto && A.no(e, e.aberto)?.n;
  const visor = aberto ? h('div', { class: `arq-visor tipo-${M.tipoArq(aberto)}`, role: 'dialog', 'aria-label': tx(aberto.nome) },
    ico(M.tipoArq(aberto), 'grande'), h('p', { class: 'arq-visor-nome' }, tx(aberto.nome)),
    h('p', {}, M.tipoArq(aberto) === 'programa' ? L('Este arquivo é um PROGRAMA: abrir instala ou executa alguma coisa no aparelho. Foto, boleto e comprovante nunca são programas.', 'This file is a PROGRAM: opening it installs or runs something on the device. Photos, bills and receipts are never programs.')
      : aberto.mostra ? tx(aberto.mostra) : L('Arquivo aberto no programa certo para ele.', 'File opened in the right program for it.')),
    btn(L('Fechar', 'Close'), () => disparar({ a: 'fechar' }), { 'data-k': 'visor' })) : null;
  const lixeira = ui.lixeira ? h('section', { class: 'arq-lixeira', 'aria-label': L('Lixeira', 'Bin') },
    h('p', { class: 'arq-painel-tit' }, ico('lixeira'), L('Lixeira', 'Bin'), ` · ${e.lixeira.length}`),
    e.lixeira.length ? h('ul', {}, e.lixeira.map(n => h('li', {}, ico(M.tipoArq(n)), h('span', {}, tx(n.nome)), btn(L('Restaurar', 'Restore'), () => disparar({ a: 'restaurar', id: n.id, via: 'lixeira' }), { 'data-k': `rest-${n.id}` }))))
      : h('p', { class: 'lab-ajuda' }, L('Vazia.', 'Empty.')),
    e.lixeira.length && permite.has('esvaziar') ? btn(L('Esvaziar a lixeira', 'Empty the bin'), () => disparar({ a: 'esvaziar' }), { class: 'perigo' }) : null,
    btn(L('Voltar às pastas', 'Back to folders'), () => { ui.lixeira = false; disparar({ a: 'menu', via: 'lixeira' }); }, { 'data-k': 'sair-lixeira' })) : null;
  const busca = h('input', { type: 'search', class: 'arq-busca', 'data-k': 'busca', value: e.busca, placeholder: L('Buscar pelo nome', 'Search by name'), 'aria-label': L('Buscar arquivos pelo nome', 'Search files by name'),
    onkeydown: ev => { if (ev.key === 'Enter') disparar({ a: 'buscar', termo: ev.target.value }); }, onsearch: ev => disparar({ a: 'buscar', termo: ev.target.value }) });
  const chk = nid('ext');
  return janela(h('span', { class: 'tit-com-ico' }, ico('pasta', 'tit-ico'), L('Explorador de arquivos', 'File Explorer')),
    h('div', { class: 'arq-barra' },
      btn(h('span', {}, '↑ ', L('Subir', 'Up')), () => disparar({ a: 'subir', via: 'botao' }), { disabled: pasta.id === 'raiz' && !e.busca, 'data-k': 'subir', 'aria-label': L('Subir uma pasta', 'Up one folder') }),
      h('nav', { class: 'arq-caminho', tabindex: '0', 'aria-label': L('Caminho da pasta', 'Folder path') }, h('ol', {}, caminho.map((n, i) => h('li', {}, i < caminho.length - 1
        ? h('button', { type: 'button', class: 'lab-link', onclick: () => disparar({ a: 'abrir', id: n.id, via: 'caminho' }) }, tx(n.nome))
        : h('span', { 'aria-current': 'location' }, e.busca ? L(`Busca: “${e.busca}”`, `Search: “${e.busca}”`) : tx(n.nome)))))),
      busca),
    h('div', { class: 'arq-ferr', role: 'toolbar', 'aria-label': L('Ações', 'Actions') },
      permite.has('criarPasta') && btn(h('span', {}, ico('pasta-mais'), L('Nova pasta', 'New folder')), () => { ui.painel = { tipo: 'nova' }; disparar({ a: 'menu', via: 'nova' }, { foco: 'painel' }); }, { 'data-k': 'nova' }),
      permite.has('renomear') && btn(h('span', {}, ico('lapis'), L('Renomear', 'Rename')), () => pedir('renomear', sel), { disabled: !sel, 'data-k': 'b-ren' }),
      permite.has('mover') && btn(L('Mover para…', 'Move to…'), () => pedir('mover', sel), { disabled: !sel, 'data-k': 'b-mov' }),
      permite.has('copiar') && btn(L('Copiar para…', 'Copy to…'), () => pedir('copiar', sel), { disabled: !sel, 'data-k': 'b-cop' }),
      permite.has('apagar') && btn(h('span', {}, ico('lixeira'), L('Apagar', 'Delete')), () => disparar({ a: 'apagar', id: sel, via: 'botao' }), { disabled: !sel, 'data-k': 'b-apa' }),
      permite.has('compactar') && btn(L('Compactar…', 'Compress…'), () => { ui.painel = { tipo: 'zip' }; disparar({ a: 'menu', via: 'zip' }, { foco: 'painel' }); }, { 'data-k': 'b-zip' }),
      permite.has('desfazer') && btn(L('Desfazer', 'Undo'), () => disparar({ a: 'desfazer', via: 'botao' }), { 'data-k': 'b-des' }),
      permite.has('extensoes') && h('span', { class: 'lab-check-linha' }, h('input', { type: 'checkbox', id: chk, checked: e.extensoes, 'data-k': 'ext', onchange: ev => disparar({ a: 'extensoes', v: ev.target.checked }) }), h('label', { for: chk }, L('Mostrar extensões', 'Show extensions')))),
    // barra lateral como no Windows: os lugares principais e a lixeira, sempre à mão
    h('div', { class: 'arq-corpo' },
    h('nav', { class: 'arq-lado', 'aria-label': L('Lugares', 'Places') }, h('ul', {},
      [e.raiz, ...e.raiz.filhos.filter(n => n.filhos)].map(n => h('li', {}, h('button', { type: 'button', class: `arq-lugar${!ui.lixeira && pasta.id === n.id ? ' atual' : ''}`, 'aria-current': !ui.lixeira && pasta.id === n.id ? 'location' : null,
        onclick: () => { ui.lixeira = false; disparar({ a: 'abrir', id: n.id, via: 'lado' }); } }, ico(n.id === 'raiz' ? 'computador' : 'pasta'), h('span', {}, tx(n.nome))))),
      permite.has('lixeira') ? h('li', { class: 'arq-lado-lix' }, h('button', { type: 'button', class: `arq-lugar${ui.lixeira ? ' atual' : ''}`, 'data-k': 'b-lix', 'aria-pressed': String(!!ui.lixeira),
        onclick: () => { ui.lixeira = !ui.lixeira; disparar({ a: 'menu', via: 'lixeira' }, { foco: 'sair-lixeira' }); } }, ico('lixeira'), h('span', {}, L(`Lixeira (${e.lixeira.length})`, `Bin (${e.lixeira.length})`)))) : null)),
    h('div', { class: 'arq-principal' },
    painel, lixeira || h('ul', { class: 'arq-lista', 'data-k': 'lista', tabindex: '-1', 'aria-label': L('Conteúdo da pasta', 'Folder contents'),
      ondragover: ev => ev.preventDefault() }, itens.length ? itens.map(linha) : h('li', { class: 'arq-vazio' }, e.busca ? L('Nada com esse nome.', 'Nothing with that name.') : L('Pasta vazia.', 'Empty folder.'))),
    visor)),
    e.area ? h('p', { class: 'lab-ajuda arq-area' }, L(`Na área de transferência: ${tx(A.no(e, e.area.id)?.n.nome || '')} (${e.area.modo === 'mover' ? 'recortado' : 'copiado'}). ${toque() ? '“Colar aqui” põe na pasta aberta.' : 'Ctrl+V (ou “Colar aqui”) cola na pasta aberta.'}`, `On the clipboard: ${tx(A.no(e, e.area.id)?.n.nome || '')} (${e.area.modo === 'mover' ? 'cut' : 'copied'}). ${toque() ? '“Paste here” puts it in the open folder.' : 'Ctrl+V (or “Paste here”) pastes into the open folder.'}`)) : null,
    e.area && permite.has('colar') ? btn(L('Colar aqui', 'Paste here'), () => disparar({ a: 'colar', via: 'botao' }), { 'data-k': 'b-colar' }) : null,
    h('div', { class: 'lab-tarefas', 'aria-hidden': 'true' }, h('span', { class: 'tf-iniciar' }, h('i'), h('i'), h('i'), h('i')), h('span', { class: 'tf-busca' }, L('Pesquisar', 'Search')), h('span', { class: 'tf-app atual' }, ico('pasta')), h('span', { class: 'tf-hora' }, '9:41')));
}

// =================================================================== navegador
function APARELHO_NAV(e, disparar, ex, ui) {
  const atual = e.atual || '';
  const naBusca = atual.startsWith('busca:') || M.dominio(atual) === e.motor;
  const pag = naBusca ? null : e.paginas[atual];
  const barra = h('input', { type: 'text', class: 'nav-endereco', 'data-k': 'endereco', value: atual.startsWith('busca:') ? (e.termo || '') : atual.replace(/^https:\/\//, ''), autocomplete: 'off', spellcheck: 'false',
    'aria-label': L('Barra de endereço: digite um endereço ou uma pesquisa', 'Address bar: type an address or a search'), inputmode: 'url' });
  const ir = ev => { ev.preventDefault(); disparar({ a: 'ir', url: barra.value }, { foco: 'endereco' }); };
  const dom = M.dominio(atual);
  const info = e.info && !naBusca ? h('div', { class: 'nav-info', role: 'note' },
    h('p', {}, L('Você está em: ', 'You are on: '), h('b', { class: 'nav-dom' }, dom)),
    h('p', { class: 'lab-ajuda' }, L('Leia o domínio de trás para frente, a partir da primeira barra: o que manda é o final. “igara.gov.br” é do governo; “igara.gov.br.cadastro-online.exemplo” é de quem registrou “cadastro-online.exemplo”.', 'Read the domain backwards from the first slash: the ending is what counts. “igara.gov.br” is the government; “igara.gov.br.cadastro-online.exemplo” belongs to whoever registered “cadastro-online.exemplo”.')),
    pag?.info ? rico(pag.info, 'p', { class: 'lab-ajuda' }) : null) : null;
  let corpo;
  if (naBusca) {
    const q = h('input', { type: 'search', class: 'busca-campo', 'data-k': 'busca', value: e.termo || '', 'aria-label': L('Pesquisar no Buscaí', 'Search on Buscaí') });
    corpo = h('div', { class: 'nav-buscador' },
      h('form', { class: 'busca-form', role: 'search', onsubmit: ev => { ev.preventDefault(); disparar({ a: 'buscar', termo: q.value }, { foco: 'busca' }); } },
        h('span', { class: 'busca-logo', 'aria-hidden': 'true' }, 'Busca', h('b', {}, 'í')), q, h('button', { type: 'submit', class: 'lab-btn forte' }, L('Pesquisar', 'Search'))),
      e.resultados ? h('ol', { class: 'busca-res', 'aria-label': L('Resultados', 'Results') }, e.resultados.lista.length ? e.resultados.lista.map(r => h('li', { class: r.patrocinado ? 'anuncio' : '' },
        r.patrocinado ? h('p', { class: 'busca-patro' }, L('Patrocinado', 'Sponsored')) : null,
        h('p', { class: 'busca-url' }, M.dominio(r.url) + (new URL(`https://${r.url.replace(/^https?:\/\//, '')}`).pathname.replace(/\/$/, '').replace(/\//g, ' › '))),
        h('button', { type: 'button', class: 'lab-link busca-tit', 'data-k': `r-${r.url}`, onclick: () => disparar({ a: 'clicar', url: r.url, via: r.patrocinado ? 'anuncio' : 'resultado' }, { foco: 'endereco' }) }, tx(r.titulo)),
        h('p', { class: 'busca-desc' }, tx(r.desc))))
        : h('li', { class: 'busca-nada' }, L('Nenhum resultado. Tente outras palavras.', 'No results. Try other words.'))) : h('p', { class: 'lab-ajuda' }, (toque() ? L('Digite o que procura e toque em Pesquisar.', 'Type what you\'re looking for and tap Search.') : L('Digite o que procura e clique em Pesquisar (ou aperte Enter).', 'Type what you\'re looking for and click Search (or press Enter).'))));
  } else if (!pag) {
    corpo = h('div', { class: 'nav-pagina erro' }, h('p', { class: 'nav-erro' }, L('Não foi possível encontrar este site.', 'This site can\'t be reached.')), h('p', { class: 'lab-ajuda' }, L('Confira se o endereço foi digitado certinho.', 'Check the address was typed correctly.')));
  } else {
    const blocos = (pag.blocos || []).map((b, i) => {
      if (b.h) return h('h2', {}, tx(b.h));
      if (b.p) return rico(b.p, 'p');
      if (b.aviso) return h('p', { class: `nav-aviso ${b.tom || ''}` }, tx(b.aviso));
      if (b.lista) return h('ul', {}, b.lista.map(x => rico(x, 'li')));
      if (b.link) return h('p', {}, h('button', { type: 'button', class: 'lab-link', 'data-k': `l-${i}`, onclick: () => disparar({ a: 'clicar', url: b.link.url, via: b.link.via || 'link' }, { foco: 'endereco' }) }, tx(b.link.rot)));
      if (b.botao) return h('p', {}, h('button', { type: 'button', class: `nav-botao ${b.botao.falso ? 'chamativo' : ''}`, 'data-k': `b-${i}`,
        onclick: () => (b.botao.baixar ? disparar({ a: 'baixar', arquivo: b.botao.baixar, falso: !!b.botao.falso }) : disparar({ a: 'clicar', url: b.botao.url, via: b.botao.falso ? 'anuncio' : 'link' }, { foco: 'endereco' })) }, tx(b.botao.rot)),
        b.botao.nota ? h('small', { class: 'nav-nota' }, tx(b.botao.nota)) : null);
      if (b.form) {
        const vals = ui.vals || {};
        const f = h('form', { class: 'nav-form', onsubmit: ev => { ev.preventDefault();
          const faltam = b.form.campos.filter(c => c.obrig && !String(vals[c.id] ?? '').trim());
          if (faltam.length) { ui.faltam = faltam.map(c => c.id); ui.vals = vals; ui.redesenhar(`f-${faltam[0].id}`); return; }
          ui.faltam = null; disparar({ a: 'enviar', form: b.form.id, dados: vals }); } },
        b.form.campos.map(c => {
          const id = nid('f'); const erro = ui.faltam?.includes(c.id);
          const inp = c.opcoes ? h('select', { id, 'data-k': `f-${c.id}`, onchange: ev => { vals[c.id] = ev.target.value; } }, h('option', { value: '' }, L('Escolha…', 'Choose…')), c.opcoes.map(o => h('option', { value: o.v, selected: vals[c.id] === o.v }, tx(o.rot))))
            : h('input', { id, type: c.tipo === 'data' ? 'text' : 'text', 'data-k': `f-${c.id}`, inputmode: c.tipo === 'cpf' || c.tipo === 'tel' ? 'numeric' : null, placeholder: c.ex ? tx(c.ex) : null, value: vals[c.id] ?? '', autocomplete: 'off', 'aria-invalid': erro ? 'true' : null, oninput: ev => { vals[c.id] = ev.target.value; } });
          return h('div', { class: `lab-campo${erro ? ' erro' : ''}` }, h('label', { for: id }, tx(c.rot), c.obrig ? h('span', { class: 'obrig' }, ' *') : null), inp,
            erro ? h('p', { class: 'lab-erro' }, L('Campo obrigatório.', 'Required field.')) : c.ajuda ? h('p', { class: 'lab-ajuda' }, tx(c.ajuda)) : null);
        }),
        h('button', { type: 'submit', class: 'lab-btn forte' }, tx(b.form.enviar || L('Enviar', 'Send'))));
        return f;
      }
      return null;
    });
    const enviado = e.enviados.filter(x => x.url === atual).pop();
    corpo = h('div', { class: `nav-pagina ${pag.estilo || ''}` },
      pag.marca ? h('div', { class: 'nav-marca', style: null }, tx(pag.marca)) : null,
      h('h2', { class: 'nav-titulo' }, tx(pag.titulo)),
      enviado && pag.recibo ? h('div', { class: 'nav-recibo', role: 'status' }, rico(pag.recibo, 'p')) : blocos);
  }
  const tituloAba = naBusca ? 'Buscaí' : pag ? tx(pag.titulo) : L('Página não encontrada', 'Page not found');
  return janela(L('Navegador', 'Browser'),
    h('div', { class: 'nav-abas', 'aria-hidden': 'true' }, h('span', { class: 'nav-aba atual' }, h('i', { class: 'aba-fav' }), h('span', { class: 'aba-tx' }, tituloAba), h('b', {}, '×')), h('span', { class: 'nav-aba-mais' }, '+')),
    h('form', { class: 'nav-barra', onsubmit: ir },
      btn('←', () => disparar({ a: 'voltar' }), { 'aria-label': L('Voltar', 'Back'), disabled: !e.pilha.length, 'data-k': 'voltar' }),
      h('button', { type: 'button', class: 'lab-btn nav-cadeado', 'aria-label': L('Informações do site', 'Site information'), 'aria-expanded': String(!!e.info), 'data-k': 'info', onclick: () => disparar({ a: 'info' }), disabled: naBusca }, ico('ajustes')),
      h('span', { class: 'nav-recarregar', 'aria-hidden': 'true' }, '⟳'),
      barra, h('button', { type: 'submit', class: 'lab-btn forte' }, L('Ir', 'Go')),
      h('span', { class: 'nav-perfil', 'aria-hidden': 'true' }, h('i'))),
    info, corpo,
    e.baixados.length ? h('div', { class: 'nav-downloads', role: 'status' }, ico('baixar'), L('Baixado: ', 'Downloaded: '), e.baixados.map(b => b.arquivo).join(', ')) : null);
}

// =================================================================== e-mail
function APARELHO_MAIL(e, disparar, ex, ui) {
  const pasta = e.pasta;
  const msgs = e.caixa.filter(m => (m.pasta || 'entrada') === pasta);
  const aberta = e.caixa.find(m => m.id === e.aberta);
  const PASTAS = [['entrada', L('Entrada', 'Inbox')], ['spam', 'Spam'], ['enviados', L('Enviados', 'Sent')], ['lixeira', L('Lixeira', 'Bin')]];
  const lateral = h('nav', { class: 'mail-pastas', 'aria-label': L('Pastas', 'Folders') },
    btn(h('span', {}, ico('lapis'), L('Escrever', 'Compose')), () => disparar({ a: 'novo' }, { foco: 'para' }), { class: 'forte', 'data-k': 'novo' }),
    h('ul', {}, PASTAS.map(([k, rot]) => h('li', {}, h('button', { type: 'button', class: `lab-btn${pasta === k ? ' atual' : ''}`, 'aria-current': pasta === k ? 'true' : null, 'data-k': `p-${k}`, onclick: () => disparar({ a: 'pasta', v: k }) },
      rot, k === 'enviados' ? ` (${e.enviados.length})` : ` (${e.caixa.filter(m => (m.pasta || 'entrada') === k).length})`)))));
  let centro;
  if (e.rascunho) {
    const r = e.rascunho;
    const f = (c, rot, ajuda, tipo = 'text') => { const i = h(tipo === 'area' ? 'textarea' : 'input', { 'data-k': c, value: tipo === 'area' ? null : r[c], rows: tipo === 'area' ? 5 : null, autocomplete: 'off', spellcheck: c === 'corpo' ? 'true' : 'false', oninput: ev => disparar({ a: 'campo', c, v: ev.target.value }, { render: false }) }); if (tipo === 'area') i.value = r[c]; return campo(rot, i, ajuda); };
    const total = r.anexos.reduce((s, x) => s + (x.tam || 0), 0);
    centro = h('form', { class: 'mail-escrever', 'aria-label': L('Nova mensagem', 'New message'), onsubmit: ev => { ev.preventDefault(); disparar({ a: 'enviar' }, { foco: 'novo' }); } },
      f('para', L('Para', 'To'), L('Quem precisa agir ou responder.', 'Who needs to act or reply.')),
      f('cc', L('Cc (com cópia)', 'Cc (carbon copy)'), L('Quem só precisa saber. Todo mundo vê esses endereços.', 'Who just needs to know. Everyone sees these addresses.')),
      f('cco', L('Cco (cópia oculta)', 'Bcc (blind copy)'), L('Ninguém vê quem está aqui: bom para mandar a muita gente sem expor os e-mails.', 'Nobody sees who is here: good for sending to many people without exposing their emails.')),
      f('assunto', L('Assunto', 'Subject')),
      f('corpo', L('Mensagem', 'Message'), null, 'area'),
      h('fieldset', { class: 'mail-anexos' }, h('legend', {}, L(`Anexos · ${M.tamanhoTx(total)} de ${M.tamanhoTx(e.limite)}`, `Attachments · ${M.tamanhoTx(total)} of ${M.tamanhoTx(e.limite)}`)),
        r.anexos.length ? h('ul', { class: 'mail-anexados' }, r.anexos.map(x => h('li', {}, ico(M.tipoArq(x)), `${x.nome} · ${M.tamanhoTx(x.tam || 0)} `, btn(L('Tirar', 'Remove'), () => disparar({ a: 'tirarAnexo', nome: x.nome }), { 'aria-label': `${L('Tirar', 'Remove')} ${x.nome}` })))) : null,
        h('p', { class: 'lab-ajuda' }, L('Arquivos deste computador:', 'Files on this computer:')),
        h('ul', { class: 'mail-disp' }, e.arquivos.map(x => h('li', {}, btn(h('span', {}, ico(M.tipoArq(x)), `${x.nome} · ${M.tamanhoTx(x.tam || 0)}`), () => disparar({ a: 'anexar', nome: x.nome }), { 'data-k': `ax-${x.nome}`, disabled: r.anexos.some(y => y.nome === x.nome), 'aria-label': `${L('Anexar', 'Attach')} ${x.nome}, ${M.tamanhoTx(x.tam || 0)}` }))))),
      h('div', { class: 'mail-acoes' }, h('button', { type: 'submit', class: 'lab-btn forte', 'data-k': 'enviar' }, L('Enviar', 'Send')), btn(L('Descartar', 'Discard'), () => disparar({ a: 'descartar' }))));
  } else if (pasta === 'enviados') {
    centro = h('div', { class: 'mail-lista' }, e.enviados.length ? h('ul', {}, e.enviados.map(r => h('li', { class: 'mail-item' }, h('b', {}, L('Para: ', 'To: '), r.para || '—'), r.cc ? ` · Cc: ${r.cc}` : '', r.cco ? L(` · Cco: ${M.listaEmails(r.cco).length} pessoas`, ` · Bcc: ${M.listaEmails(r.cco).length} people`) : '', h('span', {}, ` · ${r.assunto}`), r.anexos.length ? L(` · anexo: ${r.anexos.map(x => x.nome).join(', ')}`, ` · attached: ${r.anexos.map(x => x.nome).join(', ')}`) : ''))) : h('p', { class: 'lab-ajuda' }, L('Nada enviado ainda.', 'Nothing sent yet.')));
  } else {
    const leitura = aberta ? h('article', { class: 'mail-ler', 'aria-label': tx(aberta.assunto) },
      h('h2', {}, tx(aberta.assunto)),
      h('p', { class: 'mail-de' }, L('De: ', 'From: '), h('b', {}, tx(aberta.de.nome)), ' ',
        ui[`rem-${aberta.id}`] ? h('span', { class: 'mail-end' }, `<${aberta.de.email}>`) : btn(L('ver endereço', 'show address'), () => { ui[`rem-${aberta.id}`] = true; disparar({ a: 'remetente', id: aberta.id }); }, { class: 'mini', 'data-k': 'rem' })),
      aberta.para ? h('p', { class: 'mail-para' }, L('Para: ', 'To: '), aberta.para, aberta.cc ? ` · Cc: ${aberta.cc}` : '') : null,
      ...(tx(aberta.corpo).split('\n').map(p => rico(p, 'p'))),
      (aberta.links || []).map((k, i) => h('p', {}, h('button', { type: 'button', class: 'lab-link mail-link', 'data-k': `lk-${i}`, onclick: () => { ui[`lk-${aberta.id}`] = k; disparar({ a: 'link', id: aberta.id, url: k.url }); } }, tx(k.rot)))),
      ui[`lk-${aberta.id}`] ? h('p', { class: 'nav-aviso perigo' }, L(`Você tocou no link. Ele levaria para ${M.dominio(ui[`lk-${aberta.id}`].url)}.`, `You tapped the link. It would take you to ${M.dominio(ui[`lk-${aberta.id}`].url)}.`)) : null,
      (aberta.anexos || []).length ? h('p', { class: 'mail-anexo-lido' }, '📎 ', aberta.anexos.map(x => `${x.nome} (${M.tamanhoTx(x.tam || 0)})`).join(', ')) : null,
      h('div', { class: 'mail-acoes' },
        btn(L('Responder', 'Reply'), () => disparar({ a: 'responder', id: aberta.id }, { foco: 'corpo' }), { 'data-k': 'resp' }),
        btn(L('Responder a todos', 'Reply all'), () => disparar({ a: 'responderTodos', id: aberta.id }, { foco: 'corpo' }), { 'data-k': 'respT' }),
        btn(L('Encaminhar', 'Forward'), () => disparar({ a: 'encaminhar', id: aberta.id }, { foco: 'para' }), { 'data-k': 'enc' }),
        pasta === 'spam' ? btn(L('Não é spam', 'Not spam'), () => disparar({ a: 'naoSpam', id: aberta.id }), { 'data-k': 'nspam' }) : btn(L('Marcar como spam', 'Mark as spam'), () => disparar({ a: 'spam', id: aberta.id }), { 'data-k': 'spam' }),
        btn(L('Apagar', 'Delete'), () => disparar({ a: 'apagar', id: aberta.id }), { 'data-k': 'apagar' }))) : (msgs.length ? h('div', { class: 'mail-vazio' }, h('span', { class: 'ico ico-balao', 'aria-hidden': 'true' }), h('p', {}, (toque() ? L('Toque numa mensagem da lista para ler aqui.', 'Tap a message in the list to read it here.') : L('Clique numa mensagem da lista para ler aqui.', 'Click a message in the list to read it here.')))) : null);
    centro = h('div', { class: 'mail-centro' },
      h('ul', { class: 'mail-lista', 'aria-label': L('Mensagens', 'Messages') }, msgs.length ? msgs.map(m => h('li', {}, h('button', { type: 'button', class: `mail-item${m.lida ? '' : ' nova'}${e.aberta === m.id ? ' sel' : ''}`, 'data-k': `m-${m.id}`, 'aria-pressed': String(e.aberta === m.id), onclick: () => disparar({ a: 'abrir', id: m.id }, { foco: 'rem' }) },
        h('span', { class: 'mail-avatar', 'aria-hidden': 'true' }, (tx(m.de.nome).trim()[0] || '?').toUpperCase()), h('b', {}, tx(m.de.nome)), h('span', { class: 'mail-ass' }, tx(m.assunto)),
        h('span', { class: 'mail-trecho', 'aria-hidden': 'true' }, tx(m.corpo || '').replace(/\s+/g, ' ').slice(0, 70)), h('small', {}, tx(m.data || '')))))
        : h('li', { class: 'lab-ajuda' }, L('Nenhuma mensagem aqui.', 'No messages here.'))),
      leitura);
  }
  const dominioMail = (String(e.eu).split('@')[1] || 'correio.igara.net');
  const nomePasta = (PASTAS.find(([k]) => k === pasta) || PASTAS[0])[1];
  return janelaWeb(`${nomePasta} · ${e.eu}`, dominioMail, `/${M.norm(nomePasta).replace(/[^a-z]+/g, '-')}`, h('div', { class: 'mail-busca', 'aria-hidden': 'true' }, L('Pesquisar e-mail', 'Search mail')), h('div', { class: 'mail' }, lateral, centro));
}

// =================================================================== documento
const ESTILOS = [['normal', ['Texto normal', 'Normal text']], ['titulo1', ['Título 1', 'Heading 1']], ['titulo2', ['Título 2', 'Heading 2']], ['lista', ['Item de lista', 'List item']]];
function APARELHO_DOC(e, disparar, ex, ui) {
  const sel = ui.sel || e.blocos[0]?.id;
  const bloco = e.blocos.find(b => b.id === sel);
  // faixa de ferramentas como a de um editor de texto: um botão por estilo, o do parágrafo escolhido fica apertado
  const ROT_CURTO = { normal: ['Normal', 'Normal'], titulo1: ['Título 1', 'Heading 1'], titulo2: ['Título 2', 'Heading 2'], lista: ['Lista', 'List'] };
  const estilos = ESTILOS.map(([v]) => h('button', { type: 'button', class: `doc-ferr est-${v}`, 'data-k': `est-${v}`, disabled: !bloco, 'aria-pressed': String(!!bloco && (bloco.estilo || 'normal') === v),
    onclick: () => disparar({ a: 'estilo', id: sel, v }, { foco: `est-${v}` }) }, h('span', { class: 'ferr-amostra', 'aria-hidden': 'true' }, v === 'lista' ? '•≡' : 'Aa'), L(...ROT_CURTO[v])));
  const botImagem = h('button', { type: 'button', class: 'doc-ferr est-imagem', 'data-k': 'est-imagem', disabled: !e.imagens.length,
    onclick: () => { const alvo = pagina.querySelector('.doc-img input'); alvo?.scrollIntoView({ block: 'center' }); alvo?.focus(); } }, h('span', { class: 'ferr-amostra ferr-img', 'aria-hidden': 'true' }), L('Imagem', 'Image'));
  const pagina = h('div', { class: 'doc-pagina' }, e.blocos.map(b => {
    const tag = b.estilo === 'titulo1' ? 'h3' : b.estilo === 'titulo2' ? 'h4' : 'p';
    const el = h('button', { type: 'button', class: `doc-bloco est-${b.estilo || 'normal'}${b.grande ? ' grande' : ''}${b.negrito ? ' negrito' : ''}${sel === b.id ? ' sel' : ''}`, 'data-k': `bl-${b.id}`, 'aria-pressed': String(sel === b.id),
      'aria-label': `${tx(b.txt)}. ${L('Estilo', 'Style')}: ${L(...(ESTILOS.find(x => x[0] === (b.estilo || 'normal'))[1]))}`, onclick: () => { ui.sel = b.id; disparar({ a: 'estilo', id: b.id, v: b.estilo || 'normal' }, { foco: `est-${b.estilo || 'normal'}` }); } },
    h('span', { class: `doc-tag-${tag}` }, b.estilo === 'lista' ? '• ' : '', ...(b.erros || []).reduce((partes, er) => partes.flatMap(p => (typeof p === 'string' && !er.ok ? p.split(er.errado).flatMap((x, i, arr) => (i < arr.length - 1 ? [x, h('mark', { class: 'doc-erro' }, er.errado)] : [x])) : [p])), [tx(b.txt)])));
    return el;
  }),
  e.imagens.map(im => { const inp = h('input', { type: 'text', 'data-k': `alt-${im.id}`, value: im.alt || '', onchange: ev => disparar({ a: 'alt', id: im.id, v: ev.target.value }) });
    return h('figure', { class: 'doc-img' }, h('div', { class: `doc-img-desenho ${im.desenho || ''}`, 'aria-hidden': 'true' }), h('figcaption', {}, tx(im.legenda || '')), campo(L('Texto alternativo (descreva para quem não enxerga a imagem)', 'Alt text (describe it for someone who can\'t see the image)'), inp)); }),
  e.campos.map(f => { const inp = h('input', { type: 'text', 'data-k': `cp-${f.id}`, value: f.v || '', onchange: ev => disparar({ a: 'campo', id: f.id, v: ev.target.value }) });
    return campo(h('span', {}, tx(f.rot), f.obrig ? h('span', { class: 'obrig' }, ' *') : null), inp, f.ajuda ? tx(f.ajuda) : null); }));
  const erros = e.blocos.flatMap(b => (b.erros || []).map((er, i) => ({ b, er, i }))).filter(x => !x.er.ok);
  const nome = h('input', { type: 'text', 'data-k': 'nomeExp', value: ui.nome ?? e.nome.replace(/\.\w+$/, ''), oninput: ev => { ui.nome = ev.target.value; } });
  const fmt = h('select', { 'data-k': 'fmt', onchange: ev => { ui.fmt = ev.target.value; } }, [['pdf', L('PDF (para enviar e imprimir; ninguém mexe sem querer)', 'PDF (to send and print; nobody edits it by accident)')], ['docx', L('DOCX (editável, do Word)', 'DOCX (editable, Word)')], ['odt', L('ODT (editável, do LibreOffice)', 'ODT (editable, LibreOffice)')]].map(([v, r]) => h('option', { value: v, selected: (ui.fmt || 'docx') === v }, r)));
  return janela(`${L('Documento', 'Document')} · ${e.nome}`,
    h('div', { class: 'doc-barra', role: 'toolbar', 'aria-label': L('Estilo do parágrafo escolhido', 'Style of the chosen paragraph') }, h('p', { class: 'doc-dica' }, bloco ? (toque() ? L('Toque num parágrafo da página e escolha o estilo aqui.', 'Tap a paragraph on the page and pick its style here.') : L('Clique num parágrafo da página e escolha o estilo aqui.', 'Click a paragraph on the page and pick its style here.')) : (toque() ? L('Toque num parágrafo da página primeiro.', 'Tap a paragraph on the page first.') : L('Clique num parágrafo da página primeiro.', 'Click a paragraph on the page first.'))),
      // no celular a faixa rola de lado: o degradê e a seta à direita mostram que tem mais; somem quando chega ao fim
      h('div', { class: 'doc-ferrs-caixa' }, h('div', { class: 'doc-ferrs', tabindex: '0', role: 'group', 'aria-label': L('Estilos e imagem', 'Styles and image'),
        onscroll: ev => { const d = ev.currentTarget; d.parentNode.classList.toggle('no-fim', d.scrollLeft + d.clientWidth >= d.scrollWidth - 4); } }, ...estilos, h('span', { class: 'doc-sep', 'aria-hidden': 'true' }), botImagem),
        h('span', { class: 'doc-ferrs-seta', 'aria-hidden': 'true' }, '›'))),
    // a régua do editor de texto, com as margens da folha
    h('div', { class: 'doc-regua', 'aria-hidden': 'true' }, h('span', { class: 'regua-faixa' }, h('i', { class: 'regua-marg e' }), h('i', { class: 'regua-marg d' }))),
    pagina,
    erros.length || ex.corretor ? h('section', { class: 'doc-corretor', 'aria-label': L('Corretor', 'Spellcheck') }, h('p', { class: 'arq-painel-tit' }, L(`Corretor · ${erros.length} sugest${erros.length === 1 ? 'ão' : 'ões'}`, `Spellcheck · ${erros.length} suggestion${erros.length === 1 ? '' : 's'}`)),
      h('ul', {}, erros.map(x => h('li', {}, h('s', {}, x.er.errado), ' → ', h('b', {}, x.er.certo), ' ', btn(L('Aceitar', 'Accept'), () => disparar({ a: 'aceitar', id: x.b.id, i: x.i }), { 'data-k': `ac-${x.b.id}-${x.i}` }))))) : null,
    h('section', { class: 'doc-exportar', 'aria-label': L('Salvar uma cópia', 'Save a copy') }, h('p', { class: 'arq-painel-tit' }, L('Exportar (salvar uma cópia em outro formato)', 'Export (save a copy in another format)')),
      campo(L('Nome do arquivo', 'File name'), nome), campo(L('Formato', 'Format'), fmt),
      btn(L('Exportar', 'Export'), () => disparar({ a: 'exportar', nome: nome.value, formato: fmt.value }), { class: 'forte', 'data-k': 'exportar' }),
      e.exportados.length ? h('p', { class: 'lab-ajuda' }, L('Exportados: ', 'Exported: '), e.exportados.map(x => x.nome).join(', ')) : null,
      ex.assinatura ? btn(e.assinado ? L('Assinado com a conta gov.br ✓', 'Signed with the gov.br account ✓') : L('Assinar o PDF com a conta gov.br', 'Sign the PDF with the gov.br account'), () => disparar({ a: 'assinar', via: 'govbr' }), { 'data-k': 'assinar', disabled: !!e.assinado }) : null));
}

// =================================================================== planilha
function APARELHO_PLAN(e, disparar, ex, ui) {
  const P = M.helpers.PLAN;
  const sel = e.sel || 'A1';
  const barra = h('input', { type: 'text', class: 'plan-formula', 'data-k': 'fx', value: String(P.bruto(e, sel)), autocomplete: 'off', spellcheck: 'false', 'aria-label': L(`Conteúdo da célula ${sel}`, `Contents of cell ${sel}`),
    onkeydown: ev => { if (ev.key === 'Enter') { ev.preventDefault(); confirmar(); } } });
  function confirmar() { const p = M.parteRef(sel); disparar({ a: 'editar', ref: sel, v: barra.value }); if (p && p.l + 1 < e.linhas) disparar({ a: 'selecionar', ref: M.ref(p.c, p.l + 1) }, { foco: `c-${M.ref(p.c, p.l + 1)}` }); }
  const okFx = h('button', { type: 'button', class: 'plan-ok', 'data-k': 'fx-ok', 'aria-label': L(`Confirmar o conteúdo de ${sel}`, `Confirm the contents of ${sel}`), onclick: confirmar }, '✓');
  const mover = (r, dc, dl) => { const p = M.parteRef(r); const c = Math.max(0, Math.min(e.cols - 1, p.c + dc)), l = Math.max(0, Math.min(e.linhas - 1, p.l + dl)); const n = M.ref(c, l); disparar({ a: 'selecionar', ref: n }, { foco: `c-${n}` }); };
  const grade = h('table', { class: 'plan-grade', role: 'grid', 'aria-label': L('Planilha', 'Spreadsheet') },
    h('thead', {}, h('tr', {}, h('th', { scope: 'col', class: 'plan-canto' }, h('span', { class: 'visualmente-oculto' }, L('Linha', 'Row'))), Array.from({ length: e.cols }, (_, c) => h('th', { scope: 'col', class: M.parteRef(sel)?.c === c ? 'ativo' : null }, 'ABCDEFGHIJ'[c])))),
    h('tbody', {}, Array.from({ length: e.linhas }, (_, l) => h('tr', {}, h('th', { scope: 'row', class: M.parteRef(sel)?.l === l ? 'ativo' : null }, String(l + 1)), Array.from({ length: e.cols }, (_, c) => {
      const r = M.ref(c, l); const v = P.valor(e, r); const b = String(P.bruto(e, r));
      const erro = v && typeof v === 'object' && v.erro; const txtNum = b.startsWith("'") && M.numeroBRparse(b.slice(1)) != null;
      const mostra = erro ? v.erro : typeof v === 'number' ? numBR(v) : v;
      return h('td', { role: 'gridcell', class: `${typeof v === 'number' ? 'num' : ''}${erro ? ' erro' : ''}${txtNum ? ' txt-num' : ''}${sel === r ? ' sel' : ''}${b.startsWith('=') ? ' fx' : ''}`, 'aria-selected': String(sel === r) },
        h('button', { type: 'button', class: 'plan-cel', 'data-k': `c-${r}`, 'aria-label': `${r}: ${mostra || L('vazia', 'empty')}${b.startsWith('=') ? `, ${L('fórmula', 'formula')} ${b}` : ''}${txtNum ? L(', número guardado como texto', ', number stored as text') : ''}`,
          onclick: () => disparar({ a: 'selecionar', ref: r }, { foco: `c-${r}` }), ondblclick: () => { disparar({ a: 'selecionar', ref: r }, { foco: 'fx' }); },
          onkeydown: ev => { const k = ev.key; if (k === 'ArrowRight') mover(r, 1, 0); else if (k === 'ArrowLeft') mover(r, -1, 0); else if (k === 'ArrowDown') mover(r, 0, 1); else if (k === 'ArrowUp') mover(r, 0, -1); else if (k === 'Enter' || k === 'F2') { ev.preventDefault(); disparar({ a: 'selecionar', ref: r }, { foco: 'fx' }); } else if (k === 'Delete') disparar({ a: 'editar', ref: r, v: '' }); else return; ev.preventDefault(); } },
        String(mostra ?? '')));
    })))));
  const ferr = [];
  if (ex.preencher) {
    const ate = h('select', { 'data-k': 'ate' }, Array.from({ length: e.linhas }, (_, l) => l).filter(l => l > (M.parteRef(sel)?.l ?? 0)).map(l => h('option', { value: M.ref(M.parteRef(sel).c, l) }, M.ref(M.parteRef(sel).c, l))));
    ferr.push(h('div', { class: 'plan-ferr' }, campo(L(`Copiar o conteúdo de ${sel} para baixo, até`, `Copy ${sel} down to`), ate), btn(L('Preencher para baixo', 'Fill down'), () => disparar({ a: 'preencher', de: sel, ate: ate.value }), { 'data-k': 'preencher', disabled: !ate.options.length })));
  }
  if (ex.ordenar) {
    const col = h('select', { 'data-k': 'ocol' }, ex.ordenar.cols.map(c => h('option', { value: c.v }, tx(c.rot))));
    const dir = h('select', { 'data-k': 'odir' }, h('option', { value: 'asc' }, L('do menor para o maior (A→Z)', 'smallest to largest (A→Z)')), h('option', { value: 'desc' }, L('do maior para o menor (Z→A)', 'largest to smallest (Z→A)')));
    ferr.push(h('div', { class: 'plan-ferr' }, campo(L('Ordenar a tabela pela coluna', 'Sort the table by column'), col), campo(L('Ordem', 'Order'), dir), btn(L('Ordenar', 'Sort'), () => disparar({ a: 'ordenar', de: ex.ordenar.de, ate: ex.ordenar.ate, col: col.value, dir: dir.value }), { 'data-k': 'ordenar' })));
  }
  if (ex.grafico) {
    const G = [['coluna', L('Colunas (comparar valores entre categorias)', 'Columns (compare values across categories)')], ['pizza', L('Pizza (partes de um todo)', 'Pie (parts of a whole)')], ['linha', L('Linha (mudança ao longo do tempo)', 'Line (change over time)')]];
    ferr.push(h('fieldset', { class: 'plan-ferr' }, h('legend', {}, L('Gráfico', 'Chart')), G.map(([v, r]) => { const id = nid('g'); return h('div', { class: 'lab-check-linha' }, h('input', { type: 'radio', name: 'graf', id, value: v, checked: e.grafico === v, 'data-k': `g-${v}`, onchange: () => disparar({ a: 'grafico', tipo: v }) }), h('label', { for: id }, r)); }),
      e.grafico ? h('div', { class: `plan-grafico g-${e.grafico}`, 'aria-hidden': 'true' }, h('i'), h('i'), h('i'), h('i')) : null));
  }
  return janela(L('Planilha', 'Spreadsheet'),
    h('div', { class: 'plan-topo' }, h('span', { class: 'plan-ref', 'aria-hidden': 'true' }, sel), h('span', { class: 'plan-fx', 'aria-hidden': 'true' }, 'fx'), barra, okFx),
    h('p', { class: 'lab-ajuda' }, toque() ? L('Toque numa célula, escreva na barra de cima e toque em ✓. Fórmula começa com = (ex.: =SOMA(B2:B5)).', 'Tap a cell, type in the bar above and tap ✓. A formula starts with = (e.g. =SOMA(B2:B5)).')
      : L('Clique numa célula, escreva na barra de cima e aperte Enter (ou ✓). Fórmula começa com = (ex.: =SOMA(B2:B5)). Setas andam pela grade.', 'Click a cell, type in the bar above and press Enter (or ✓). A formula starts with = (e.g. =SOMA(B2:B5)). Arrow keys move around the grid.')),
    h('div', { class: 'plan-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Células da planilha', 'Spreadsheet cells') }, grade), ferr);
}

// =================================================================== nuvem
const PAPEIS = [['leitor', ['Leitor (só vê)', 'Viewer (can only see)']], ['comentador', ['Comentador (vê e comenta)', 'Commenter (sees and comments)']], ['editor', ['Editor (pode mudar e apagar)', 'Editor (can change and delete)']]];
function APARELHO_NUV(e, disparar, ex, ui) {
  const f = e.arquivos.find(x => x.id === e.aberto);
  const lista = h('ul', { class: 'nuv-lista', 'aria-label': L('Seus arquivos na nuvem', 'Your files in the cloud') }, e.arquivos.map(x => h('li', { class: `nuv-item${f === x ? ' aberto' : ''}` },
    (() => { const tp = x.filhos || !/\.\w{2,5}$/.test(tx(x.nome)) ? 'pasta' : M.tipoArq(x); return h('span', { class: `nuv-mini mini-${tp}`, 'aria-hidden': 'true' }, h('i'), h('i'), h('i'), ico(tp)); })(), h('span', { class: 'nuv-nome' }, tx(x.nome)),
    h('span', { class: `nuv-acesso ${x.link?.acesso === 'qualquer' ? 'aberto' : ''}` }, x.link?.acesso === 'qualquer' ? L('Qualquer pessoa com o link', 'Anyone with the link') : x.pessoas.length ? L(`Compartilhado com ${x.pessoas.length}`, `Shared with ${x.pessoas.length}`) : L('Só você', 'Only you')),
    // as ações de cada arquivo moram no menu "⋮" da linha, como nos serviços de nuvem de verdade
    btn(h('span', { 'aria-hidden': 'true' }, '⋮'), () => { ui.nuvMenu = ui.nuvMenu === x.id ? null : x.id; ui.redesenhar(ui.nuvMenu ? `sh-${x.id}` : `mn-${x.id}`); },
      { class: 'nuv-mais', 'data-k': `mn-${x.id}`, 'aria-label': `${L('Mais ações para', 'More actions for')} ${tx(x.nome)}`, 'aria-expanded': String(ui.nuvMenu === x.id) }),
    ui.nuvMenu === x.id ? h('div', { class: 'nuv-menu' },
      btn(h('span', {}, ico('pessoa'), L('Compartilhar', 'Share')), () => { ui.nuvMenu = null; disparar({ a: 'abrir', id: x.id }, { foco: 'convite' }); }, { 'data-k': `sh-${x.id}`, 'aria-label': `${L('Compartilhar', 'Share')} ${tx(x.nome)}` }),
      ex.permite?.includes('apagar') ? btn(h('span', {}, ico('lixeira'), L('Apagar', 'Delete')), () => { ui.nuvMenu = null; disparar({ a: 'apagar', id: x.id }); }, { 'data-k': `ap-${x.id}`, 'aria-label': `${L('Apagar', 'Delete')} ${tx(x.nome)}` }) : null) : null)));
  let dialogo = null;
  if (f) {
    const em = h('input', { type: 'email', 'data-k': 'convite', autocomplete: 'off', placeholder: 'nome@exemplo.com' });
    const pp = h('select', { 'data-k': 'convitePapel' }, PAPEIS.map(([v, r]) => h('option', { value: v }, L(...r))));
    const acesso = h('select', { 'data-k': 'acesso', onchange: ev => disparar({ a: 'link', id: f.id, acesso: ev.target.value }) }, h('option', { value: 'restrito', selected: f.link?.acesso !== 'qualquer' }, L('Restrito: só quem foi adicionado', 'Restricted: only people added')), h('option', { value: 'qualquer', selected: f.link?.acesso === 'qualquer' }, L('Qualquer pessoa com o link', 'Anyone with the link')));
    const lpapel = h('select', { 'data-k': 'linkPapel', onchange: ev => disparar({ a: 'link', id: f.id, acesso: f.link?.acesso || 'restrito', papel: ev.target.value }), disabled: f.link?.acesso !== 'qualquer' }, PAPEIS.map(([v, r]) => h('option', { value: v, selected: f.link?.papel === v }, L(...r))));
    dialogo = h('section', { class: 'nuv-dialogo', 'aria-label': `${L('Compartilhar', 'Share')} ${tx(f.nome)}` },
      h('h2', {}, L('Compartilhar ', 'Share '), `“${tx(f.nome)}”`),
      f.aviso ? h('p', { class: 'nav-aviso' }, tx(f.aviso)) : null,
      h('form', { class: 'nuv-convidar', onsubmit: ev => { ev.preventDefault(); disparar({ a: 'convidar', id: f.id, email: em.value, papel: pp.value }, { foco: 'convite' }); } },
        campo(L('Adicionar pessoa (e-mail)', 'Add person (email)'), em), campo(L('Papel', 'Role'), pp), h('button', { type: 'submit', class: 'lab-btn forte' }, L('Convidar', 'Invite'))),
      h('p', { class: 'arq-painel-tit' }, L('Quem tem acesso', 'Who has access')),
      h('ul', { class: 'nuv-pessoas' }, h('li', {}, h('b', {}, L('Você', 'You')), ` · ${L('dono', 'owner')}`), f.pessoas.map(p => { const s = h('select', { 'data-k': `pp-${p.email}`, 'aria-label': `${L('Papel de', 'Role of')} ${p.email}`, onchange: ev => disparar({ a: 'papel', id: f.id, email: p.email, papel: ev.target.value }) }, PAPEIS.map(([v, r]) => h('option', { value: v, selected: p.papel === v }, L(...r))));
        return h('li', {}, h('span', {}, p.email, p.nota ? h('small', {}, ` · ${tx(p.nota)}`) : null), s, btn(L('Remover', 'Remove'), () => disparar({ a: 'remover', id: f.id, email: p.email }), { 'aria-label': `${L('Remover', 'Remove')} ${p.email}`, 'data-k': `rm-${p.email}` })); })),
      h('div', { class: 'nuv-geral' }, campo(L('Acesso geral pelo link', 'General access by link'), acesso), campo(L('Quem abre pelo link é', 'People with the link are'), lpapel)),
      f.versoes ? h('details', { class: 'nuv-versoes', open: true }, h('summary', {}, L('Histórico de versões', 'Version history')),
        h('ul', {}, f.versoes.map(v => h('li', { class: f.atual === v.id ? 'atual' : '' }, h('span', {}, `${tx(v.data)} · ${tx(v.autor)} · ${tx(v.desc)}`), f.atual === v.id ? h('b', {}, L(' (atual)', ' (current)')) : btn(L('Restaurar esta', 'Restore this one'), () => disparar({ a: 'versao', id: f.id, v: v.id }), { 'data-k': `v-${v.id}` }))))) : null,
      btn(L('Concluído', 'Done'), () => disparar({ a: 'fechar' }), { 'data-k': 'fechar-sh' }));
  }
  const bk = nid('bk');
  return janelaWeb(L('Nuvem · Meus arquivos', 'Cloud · My files'), 'nuvem.igara.net', L('/meus-arquivos', '/my-files'),
    ex.permite?.includes('backup') ? h('div', { class: 'nuv-backup' }, h('button', { type: 'button', class: `interruptor${e.backup ? ' ligado' : ''}`, role: 'switch', 'aria-checked': String(!!e.backup), 'aria-labelledby': bk, 'data-k': 'backup', onclick: () => disparar({ a: 'backup', v: !e.backup }, { foco: 'backup' }) },
        h('span', { class: 'int-trilho', 'aria-hidden': 'true' }, h('span', { class: 'int-bola' })), h('span', { class: 'int-tx', 'aria-hidden': 'true' }, e.backup ? L('Ligada', 'On') : L('Desligada', 'Off'))), h('span', { id: bk, class: 'nuv-backup-tx' }, L('Cópia de segurança automática das fotos e conversas do celular', 'Automatic backup of the phone\'s photos and chats'))) : null,
    e.aparelhos.length ? h('p', { class: 'lab-ajuda' }, L('Sincronizando com: ', 'Syncing with: '), e.aparelhos.map(tx).join(', ')) : null,
    lista, dialogo,
    e.lixeira.length ? h('p', { class: 'lab-ajuda' }, L('Lixeira da nuvem: ', 'Cloud bin: '), e.lixeira.map(x => h('span', {}, tx(x.nome), ' ', btn(L('Restaurar', 'Restore'), () => disparar({ a: 'restaurar', id: x.id }))))) : null);
}

// =================================================================== conta
function APARELHO_CONTA(e, disparar, ex, ui) {
  const sec = (tit, ...c) => h('section', { class: 'conta-sec' }, h('h2', {}, tit), ...c);
  const s1 = h('input', { type: 'password', 'data-k': 's1', autocomplete: 'new-password', value: ui.s1 || '', oninput: ev => { ui.s1 = ev.target.value; medir(); } });
  const s2 = h('input', { type: 'password', 'data-k': 's2', autocomplete: 'new-password', value: ui.s2 || '', oninput: ev => { ui.s2 = ev.target.value; } });
  const ver = nid('ver');
  const medidor = h('div', { class: 'conta-medidor', 'aria-live': 'polite' });
  function medir() {
    const r = M.avaliarSenha(ui.s1 || '', { vazadas: e.vazadas, usadas: e.usadas, perfil: e.perfil, minimo: 15 });
    medidor.replaceChildren(h('p', {}, L(`${r.tamanho} caracteres`, `${r.tamanho} characters`), r.tamanho >= 15 ? ' ✓' : L(' (mínimo 15)', ' (minimum 15)')),
      r.problemas.filter(p => p !== 'curta').length ? h('ul', {}, r.problemas.filter(p => p !== 'curta').map(p => h('li', {}, msgTx(`senha:${p}`)))) : null);
    medidor.className = `conta-medidor ${r.forte ? 'forte' : r.tamanho ? 'fraca' : ''}`;
  }
  medir();
  const metodo = (m, rot, desc) => btn(h('span', {}, h('b', {}, rot), h('small', {}, desc)), () => disparar({ a: 'duasEtapas', metodo: m }, { foco: 'codigo' }), { class: `conta-metodo${e.duasEtapas === m ? ' atual' : ''}`, 'data-k': `m-${m}`, 'aria-pressed': String(e.duasEtapas === m || e.pendente === m) });
  const cod = h('input', { type: 'text', inputmode: 'numeric', 'data-k': 'codigo', autocomplete: 'one-time-code' });
  const dominio = M.norm(tx(e.servico).replace(/\(.*?\)/g, '')).replace(/[^a-z]+/g, '.').replace(/^\.|\.$/g, '') || 'conta';
  return janelaWeb(`${L('Segurança da conta', 'Account security')} · ${tx(e.servico)}`, `${dominio}.net`, L('/conta/seguranca', '/account/security'),
    h('p', { class: 'conta-trilha' }, L('Conta', 'Account'), h('span', { 'aria-hidden': 'true' }, ' › '), h('b', {}, L('Segurança', 'Security'))),
    h('div', { class: 'conta-app' },
    e.alertas.length ? sec(L('Alertas', 'Alerts'), e.alertas.map(a => h('div', { class: `nav-aviso ${a.resposta ? '' : 'perigo'}` }, rico(a.t, 'p'),
      a.resposta ? h('p', {}, a.resposta === 'nao' ? L('Você disse que não foi você.', 'You said it wasn\'t you.') : L('Você disse que foi você.', 'You said it was you.'))
        : h('div', { class: 'mail-acoes' }, btn(L('Fui eu', 'It was me'), () => disparar({ a: 'alerta', id: a.id, v: 'sim' })), btn(L('Não fui eu', 'It wasn\'t me'), () => disparar({ a: 'alerta', id: a.id, v: 'nao' }), { 'data-k': `al-${a.id}` }))))) : null,
    sec(L('Senha', 'Password'),
      e.senhaVazada ? h('p', { class: 'nav-aviso perigo' }, L('A senha atual apareceu num vazamento de dados. Troque agora.', 'Your current password appeared in a data leak. Change it now.')) : e.senhaNova ? h('p', { class: 'nav-aviso ok' }, L('Senha nova definida.', 'New password set.')) : null,
      h('form', { class: 'conta-senha', onsubmit: ev => { ev.preventDefault(); disparar({ a: 'senha', v: ui.s1 || '', repetir: ui.s2 || '' }, { foco: 's1' }); } },
        campo(L('Nova senha', 'New password'), s1, L('Dica: junte 4 ou 5 palavras que não combinam entre si. Comprimento conta mais que símbolo.', 'Tip: put together 4 or 5 words that don\'t go together. Length counts more than symbols.')),
        h('div', { class: 'lab-check-linha' }, h('input', { type: 'checkbox', id: ver, onchange: ev => { s1.type = s2.type = ev.target.checked ? 'text' : 'password'; } }), h('label', { for: ver }, L('Mostrar a senha', 'Show password'))),
        medidor, campo(L('Repita a nova senha', 'Repeat the new password'), s2), h('button', { type: 'submit', class: 'lab-btn forte' }, L('Trocar senha', 'Change password')))),
    ex.permite?.includes('gerenciador') ? sec(L('Gerenciador de senhas', 'Password manager'), (() => { const id = nid('g'); return h('div', { class: 'lab-check-linha' }, h('input', { type: 'checkbox', role: 'switch', id, checked: e.gerenciador, 'data-k': 'gerenciador', onchange: ev => disparar({ a: 'gerenciador', v: ev.target.checked }) }), h('label', { for: id }, L('Usar o gerenciador de senhas do aparelho para criar e lembrar senhas diferentes em cada site', 'Use the device\'s password manager to create and remember different passwords for each site'))); })()) : null,
    sec(L('Verificação em duas etapas', 'Two-step verification'),
      h('p', {}, e.duasEtapas ? L(`Ligada: ${({ sms: 'código por SMS', app: 'aplicativo autenticador', chave: 'chave de acesso' })[e.duasEtapas]}.`, `On: ${({ sms: 'SMS code', app: 'authenticator app', chave: 'passkey' })[e.duasEtapas]}.`) : L('Desligada: quem descobrir a senha entra.', 'Off: whoever finds out the password gets in.')),
      h('div', { class: 'conta-metodos' },
        metodo('sms', L('Código por SMS', 'SMS code'), L('Melhor que nada; o chip pode ser clonado.', 'Better than nothing; the SIM can be cloned.')),
        metodo('app', L('Aplicativo autenticador', 'Authenticator app'), L('O código nasce no seu celular, a cada 30 segundos.', 'The code is born on your phone, every 30 seconds.')),
        ex.permite?.includes('chave') ? metodo('chave', L('Chave de acesso (passkey)', 'Passkey'), L('Entra com o dedo ou o rosto; não funciona em site falso.', 'Sign in with finger or face; doesn\'t work on a fake site.')) : null),
      e.pendente ? h('form', { class: 'conta-codigo', onsubmit: ev => { ev.preventDefault(); disparar({ a: 'confirmar', v: cod.value }, { foco: 'guardar' }); } },
        h('div', { class: 'conta-mini-fone', 'aria-label': L('Seu celular', 'Your phone') }, e.pendente === 'sms' ? h('p', {}, L('SMS: Seu código é 731 052. Não passe para ninguém.', 'SMS: Your code is 731 052. Don\'t share it with anyone.')) : h('p', {}, L('Autenticador · ', 'Authenticator · '), tx(e.servico), h('b', { class: 'conta-totp' }, `${e.codigoApp.slice(0, 3)} ${e.codigoApp.slice(3)}`))),
        campo(L('Digite o código que apareceu no celular', 'Type the code that showed on the phone'), cod), h('button', { type: 'submit', class: 'lab-btn forte' }, L('Confirmar', 'Confirm'))) : null,
      e.codigos ? h('div', { class: 'conta-codigos' }, h('p', {}, L('Códigos de recuperação (cada um funciona uma vez, se você perder o celular):', 'Recovery codes (each works once, if you lose your phone):')), h('ul', { class: 'conta-lista-cod' }, e.codigos.map(c => h('li', {}, c))),
        h('fieldset', {}, h('legend', {}, L('Onde guardar?', 'Where to keep them?')), [['papel', L('Imprimir ou anotar e guardar em casa, junto dos documentos', 'Print or write down and keep at home, with your documents')], ['gerenciador', L('No gerenciador de senhas', 'In the password manager')], ['foto', L('Tirar foto e deixar na galeria do celular', 'Take a photo and leave it in the phone gallery')], ['email', L('Mandar por e-mail para mim mesmo', 'Email them to myself')]].map(([v, r], i) => { const id = nid('o'); return h('div', { class: 'lab-check-linha' }, h('input', { type: 'radio', name: 'guardar', id, 'data-k': i ? `gd-${v}` : 'guardar', checked: e.guardados === v, onchange: () => disparar({ a: 'guardarCodigos', onde: v }) }), h('label', { for: id }, r)); }))) : null),
    e.sessoes.length ? sec(L('Onde sua conta está conectada', 'Where your account is signed in'), h('ul', { class: 'conta-sessoes' }, e.sessoes.map(s => h('li', { class: s.encerrada ? 'encerrada' : '' }, h('span', {}, h('b', {}, tx(s.aparelho)), ` · ${tx(s.local)} · ${tx(s.quando)}`, s.atual ? h('small', {}, L(' · este aparelho', ' · this device')) : null),
      s.encerrada ? h('small', {}, L('encerrada', 'signed out')) : s.atual ? null : btn(L('Sair deste aparelho', 'Sign out of this device'), () => disparar({ a: 'encerrar', id: s.id }), { 'data-k': `ss-${s.id}`, 'aria-label': `${L('Sair de', 'Sign out of')} ${tx(s.aparelho)}, ${tx(s.local)}` }))))) : null,
    Object.keys(e.recuperacao).length ? sec(L('Recuperação da conta', 'Account recovery'), Object.entries(e.recuperacao).map(([k, v]) => { const i = h('input', { type: 'text', 'data-k': `rc-${k}`, value: v, onchange: ev => disparar({ a: 'recuperacao', campo: k, v: ev.target.value }) }); return campo(k === 'email' ? L('E-mail de recuperação', 'Recovery email') : L('Celular de recuperação', 'Recovery phone'), i); })) : null));
}

// =================================================================== celular
const SINAIS = { urgencia: ['pressa', 'urgency'], ameaca: ['ameaça', 'threat'], link: ['link estranho', 'odd link'], dados: ['pede dados', 'asks for data'], remetente: ['remetente desconhecido', 'unknown sender'], pagamento: ['pede dinheiro', 'asks for money'], novoNumero: ['número novo', 'new number'], premio: ['prêmio fácil', 'easy prize'], instalar: ['manda instalar', 'asks to install'] };
function APARELHO_CEL(e, disparar, ex, ui) {
  const voltar = destino => btn(h('span', {}, '‹ ', L('Voltar', 'Back')), () => disparar({ a: 'tela', v: destino }), { class: 'cel-voltar', 'data-k': 'cel-voltar' });
  const APPS = [['mensagens', L('Mensagens', 'Messages'), 'balao'], ['ajustes', L('Ajustes', 'Settings'), 'engrenagem'], ['apps', L('Aplicativos', 'Apps'), 'grade'], ['banco', L('Banco', 'Bank'), 'moeda'], ['telefone', L('Telefone', 'Phone'), 'fone']].filter(([k]) => (ex.telas || ['mensagens']).includes(k));
  const escala = `cel-esc-${e.ajustes.texto}${e.ajustes.negrito ? ' cel-negrito' : ''}${e.ajustes.contraste ? ' cel-contraste' : ''}`;
  let corpo;
  if (e.tela === 'inicio') {
    corpo = h('div', { class: 'cel-inicio' },
      e.travado && !e.travado.fechado && !e.travado.reiniciado ? h('div', { class: 'cel-travado', role: 'alertdialog', 'aria-label': L('Aplicativo não responde', 'App not responding') },
        h('p', {}, L(`“${tx(e.travado.nome)}” não está respondendo.`, `“${tx(e.travado.nome)}” isn't responding.`)),
        btn(L('Esperar', 'Wait'), () => { ui.esperou = (ui.esperou || 0) + 1; disparar({ a: 'tela', v: 'inicio' }); }, { 'data-k': 'esperar' }), btn(L('Fechar o aplicativo', 'Close the app'), () => disparar({ a: 'fecharApp', app: e.travado.app }), { 'data-k': 'fecharApp' }),
        ui.esperou ? h('p', { class: 'lab-ajuda' }, L('Continua travado. Esperar um pouco é bom; se não volta, feche o aplicativo.', 'Still stuck. Waiting a little is good; if it doesn\'t come back, close the app.')) : null) : null,
      h('ul', { class: 'cel-apps' }, APPS.map(([k, rot, ic]) => h('li', {}, h('button', { type: 'button', class: 'cel-app', 'data-k': `app-${k}`, onclick: () => disparar({ a: 'tela', v: k }, { foco: 'cel-voltar' }) }, ico(ic, 'cel-app-ico'), h('span', {}, rot))))));
  } else if (e.tela === 'mensagens') {
    corpo = h('div', {}, h('div', { class: 'cel-cab' }, voltar('inicio'), h('h2', {}, L('Mensagens', 'Messages'))),
      h('ul', { class: 'cel-conversas' }, e.conversas.map(c => h('li', {}, h('button', { type: 'button', class: 'cel-conv', 'data-k': `cv-${c.id}`, onclick: () => disparar({ a: 'abrirConversa', id: c.id }, { foco: 'cel-voltar' }) },
        h('span', { class: 'cel-avatar', 'aria-hidden': 'true' }, (tx(c.nome) || '?')[0]), h('span', {}, h('b', {}, tx(c.nome)), h('small', {}, c.contato ? L('contato salvo', 'saved contact') : c.numero)), c.bloqueada ? h('small', { class: 'cel-tag' }, L('bloqueado', 'blocked')) : null)))));
  } else if (e.tela === 'conversa') {
    const c = e.conversas.find(x => x.id === e.conversa);
    const lupa = !!ui.lupa;
    const id = nid('lupa');
    corpo = h('div', { class: 'cel-conversa' },
      h('div', { class: 'cel-cab' }, voltar('mensagens'), h('h2', {}, tx(c.nome), h('small', {}, c.contato ? L(' · contato salvo', ' · saved contact') : ` · ${c.numero}`))),
      ex.sinais ? h('div', { class: 'lab-check-linha cel-lupa' }, h('input', { type: 'checkbox', role: 'switch', id, checked: lupa, 'data-k': 'lupa', onchange: ev => { ui.lupa = ev.target.checked; ui.redesenhar('lupa'); } }), h('label', { for: id }, L('Lupa da Jaci: tocar marca a parte suspeita', 'Jaci\'s magnifier: tapping marks the suspicious part'))) : null,
      h('ol', { class: 'cel-msgs' }, c.msgs.map((m, mi) => h('li', { class: `cel-msg ${m.de === 'eu' ? 'eu' : 'eles'}` },
        m.arquivo ? h('p', { class: 'cel-arq' }, ico(m.arquivo.como === 'documento' ? 'pdf' : 'imagem'), `${m.arquivo.nome} · ${m.arquivo.como === 'documento' ? L('enviado como documento', 'sent as a document') : L('enviado como foto (comprimida)', 'sent as a photo (compressed)')}`)
          : h('p', {}, (m.partes || []).map((p, pi) => {
            const k = `${c.id}:${mi}:${pi}`; const marcado = !!e.marcados[k];
            if (m.de === 'eu' || (!lupa && !p.link)) return h('span', {}, tx(p.t));
            return h('button', { type: 'button', class: `cel-parte${p.link ? ' link' : ''}${marcado ? ' marcada' : ''}`, 'data-k': `pt-${k}`, 'aria-pressed': lupa ? String(marcado) : null,
              onclick: () => (lupa ? disparar({ a: 'marcar', conv: c.id, msg: mi, parte: pi }) : disparar({ a: 'tocarLink', conv: c.id, msg: mi })) }, tx(p.t), marcado ? h('span', { class: 'visualmente-oculto' }, L(' (marcada como suspeita)', ' (marked as suspicious)')) : null);
          })),
        m.hora ? h('small', {}, m.hora) : null))),
      e.log.some(a => a.a === 'tocarLink' && a.conv === c.id) ? h('p', { class: 'nav-aviso perigo' }, L('Você abriu o link da mensagem.', 'You opened the message\'s link.')) : null,
      c.bloqueada ? h('p', { class: 'nav-aviso' }, c.denunciada ? L('Número denunciado e bloqueado.', 'Number reported and blocked.') : L('Número bloqueado.', 'Number blocked.')) : null,
      h('div', { class: 'cel-acoes' },
        (c.respostas || []).map(r => btn(tx(r.rot), () => disparar({ a: 'responder', conv: c.id, opcao: r.id, texto: tx(r.rot) }), { 'data-k': `rp-${r.id}`, disabled: c.bloqueada })),
        ex.galeria ? e.galeria.map(g => h('span', { class: 'cel-envio' }, h('span', {}, ico(M.tipoArq(g)), g.nome), btn(L('como documento', 'as document'), () => disparar({ a: 'enviarArquivo', conv: c.id, nome: g.nome, como: 'documento' }), { 'data-k': `ed-${g.nome}`, 'aria-label': `${L('Enviar', 'Send')} ${g.nome} ${L('como documento', 'as document')}` }), btn(L('como foto', 'as photo'), () => disparar({ a: 'enviarArquivo', conv: c.id, nome: g.nome, como: 'foto' }), { 'aria-label': `${L('Enviar', 'Send')} ${g.nome} ${L('como foto', 'as photo')}` }))) : null,
        c.bloqueada ? null : btn(L('Bloquear', 'Block'), () => disparar({ a: 'bloquear', conv: c.id }), { 'data-k': 'bloquear' }),
        c.denunciada ? null : btn(L('Denunciar e bloquear', 'Report and block'), () => disparar({ a: 'denunciar', conv: c.id }), { 'data-k': 'denunciar', class: 'perigo' })));
  } else if (e.tela === 'ajustes') {
    const A = e.ajustes;
    const sw = (k, rot, desc) => { const id = nid('aj'); return h('div', { class: 'lab-check-linha cel-sw' }, h('input', { type: 'checkbox', role: 'switch', id, checked: !!A[k], 'data-k': `aj-${k}`, onchange: ev => disparar({ a: 'ajuste', k, v: ev.target.checked }) }), h('label', { for: id }, rot, desc ? h('small', {}, desc) : null)); };
    const tam = h('input', { type: 'range', min: '1', max: '4', step: '1', value: String(A.texto), 'data-k': 'aj-texto', 'aria-valuetext': ['P', 'M', 'G', 'GG'][A.texto - 1], onchange: ev => disparar({ a: 'ajuste', k: 'texto', v: +ev.target.value }) });
    const bloq = h('select', { 'data-k': 'aj-bloqueio', onchange: ev => disparar({ a: 'ajuste', k: 'bloqueio', v: ev.target.value }) }, [['nenhum', L('Nenhum (qualquer um abre)', 'None (anyone can open it)')], ['deslizar', L('Deslizar (não protege)', 'Swipe (no protection)')], ['pin', L('PIN de 6 números', '6-digit PIN')], ['biometria', L('Digital ou rosto, com PIN de reserva', 'Fingerprint or face, with a backup PIN')]].map(([v, r]) => h('option', { value: v, selected: A.bloqueio === v }, r)));
    corpo = h('div', { class: 'cel-ajustes' }, h('div', { class: 'cel-cab' }, voltar('inicio'), h('h2', {}, L('Ajustes', 'Settings'))),
      h('h3', {}, L('Acessibilidade', 'Accessibility')), campo(L('Tamanho do texto', 'Text size'), tam, L('Prévia: É assim que as letras vão aparecer.', 'Preview: This is how the letters will look.')),
      sw('negrito', L('Texto em negrito', 'Bold text')), sw('contraste', L('Alto contraste', 'High contrast')), sw('leitor', L('Leitor de tela', 'Screen reader'), L(' (lê em voz alta o que está na tela)', ' (reads aloud what is on screen)')), sw('legendas', L('Legendas automáticas', 'Live captions')),
      h('h3', {}, L('Segurança', 'Security')), campo(L('Bloqueio de tela', 'Screen lock'), bloq),
      e.atualizacao ? h('div', { class: 'cel-atual' }, h('p', {}, e.atualizacao.feita ? L('Sistema atualizado ✓', 'System up to date ✓') : L(`Atualização de segurança disponível (${tx(e.atualizacao.nome)}).`, `Security update available (${tx(e.atualizacao.nome)}).`)), e.atualizacao.feita ? null : btn(L('Atualizar agora (com carregador e Wi-Fi)', 'Update now (charger and Wi-Fi)'), () => disparar({ a: 'atualizar' }), { 'data-k': 'atualizar' })) : null,
      e.travado ? btn(L('Reiniciar o celular', 'Restart the phone'), () => disparar({ a: 'reiniciar' }), { 'data-k': 'reiniciar' }) : null);
  } else if (e.tela === 'apps') {
    const PERM = { camera: ['Câmera', 'Camera'], local: ['Localização', 'Location'], contatos: ['Contatos', 'Contacts'], sms: ['SMS', 'SMS'], microfone: ['Microfone', 'Microphone'], acessibilidade: ['Controlar a tela (acessibilidade)', 'Control the screen (accessibility)'], arquivos: ['Fotos e arquivos', 'Photos and files'] };
    corpo = h('div', { class: 'cel-apps-lista' }, h('div', { class: 'cel-cab' }, voltar('inicio'), h('h2', {}, L('Aplicativos', 'Apps'))),
      e.apps.map(ap => h('section', { class: 'cel-app-perm' }, h('h3', {}, tx(ap.nome), h('small', {}, ap.loja ? L(' · da loja oficial', ' · from the official store') : L(' · instalado por um link', ' · installed from a link'))), ap.desc ? rico(ap.desc, 'p', { class: 'lab-ajuda' }) : null,
        Object.entries(ap.perms).map(([p, v]) => { const id = nid('pm'); return h('div', { class: 'lab-check-linha cel-sw' }, h('input', { type: 'checkbox', role: 'switch', id, checked: v, 'data-k': `pm-${ap.id}-${p}`, onchange: ev => disparar({ a: 'permissao', app: ap.id, perm: p, v: ev.target.checked }) }), h('label', { for: id }, L(...PERM[p]))); }),
        btn(L('Desinstalar', 'Uninstall'), () => disparar({ a: 'desinstalar', app: ap.id }), { class: 'perigo', 'data-k': `un-${ap.id}`, 'aria-label': `${L('Desinstalar', 'Uninstall')} ${tx(ap.nome)}` }))));
  } else if (e.tela === 'banco') {
    const B = e.banco;
    const cod = h('input', { type: 'text', 'data-k': 'pixcod', autocomplete: 'off', placeholder: L('cole aqui o código Pix', 'paste the Pix code here') });
    const lim = h('select', { 'data-k': 'limite', onchange: ev => disparar({ a: 'limiteNoite', v: ev.target.value }) }, [200, 500, 1000, 5000].map(v => h('option', { value: String(v), selected: B.limiteNoite === v }, `R$ ${v.toLocaleString('pt-BR')}`)));
    corpo = h('div', { class: 'cel-banco' }, h('div', { class: 'cel-cab' }, voltar('inicio'), h('h2', {}, tx(B.nome || L('Banco', 'Bank')))),
      h('p', { class: 'cel-saldo' }, L('Saldo: ', 'Balance: '), h('b', {}, `R$ ${B.saldo.toFixed(2).replace('.', ',')}`)),
      ex.pix ? h('form', { class: 'cel-pix', onsubmit: ev => { ev.preventDefault(); disparar({ a: 'lerPix', codigo: cod.value }, { foco: 'confirmarPix' }); } }, campo(L('Pagar com Pix copia e cola', 'Pay with Pix copy and paste'), cod), h('button', { type: 'submit', class: 'lab-btn forte' }, L('Continuar', 'Continue'))) : null,
      e.pix ? h('div', { class: 'cel-pix-conf', role: 'group', 'aria-label': L('Confira antes de pagar', 'Check before paying') }, h('p', {}, L('Você vai pagar ', 'You will pay '), h('b', {}, `R$ ${e.pix.valor.toFixed(2).replace('.', ',')}`), L(' para:', ' to:')),
        h('p', { class: 'cel-recebedor' }, h('b', {}, tx(e.pix.nome)), h('small', {}, ` · ${tx(e.pix.instituicao)} · ${e.pix.doc}`)),
        btn(L('Confirmar Pix', 'Confirm Pix'), () => disparar({ a: 'confirmarPix' }), { class: 'forte', 'data-k': 'confirmarPix' }), btn(L('Cancelar', 'Cancel'), () => disparar({ a: 'cancelarPix' }), { 'data-k': 'cancelarPix' })) : null,
      h('h3', {}, L('Extrato', 'Statement')), h('ul', { class: 'cel-extrato' }, B.pix.map(p => h('li', {}, h('span', {}, `${tx(p.para)} · R$ ${p.valor.toFixed(2).replace('.', ',')}${p.hora ? ` · ${p.hora}` : ''}`),
        p.contestado ? h('small', {}, L(' · contestação aberta', ' · dispute opened')) : ex.contestar ? (() => { const s = h('select', { 'aria-label': L('Motivo', 'Reason'), 'data-k': `mot-${p.id}` }, [['golpe', L('Golpe, fraude ou coação', 'Scam, fraud or coercion')], ['errado', L('Mandei para a pessoa errada', 'I sent it to the wrong person')], ['arrependi', L('Me arrependi da compra', 'I regret the purchase')]].map(([v, r]) => h('option', { value: v }, r))); return h('span', { class: 'cel-contestar' }, s, btn(L('Contestar Pix', 'Dispute Pix'), () => disparar({ a: 'contestar', pix: p.id, motivo: s.value }), { 'data-k': `ct-${p.id}` })); })() : null))),
      ex.limite ? campo(L('Limite do Pix à noite (20h às 6h)', 'Night-time Pix limit (8 p.m. to 6 a.m.)'), lim, L('Para aumentar, o banco espera pelo menos 24 horas. Para diminuir, vale na hora.', 'To raise it, the bank waits at least 24 hours. To lower it, it applies at once.')) : null,
      ex.bo ? btn(B.bo ? L('Boletim de ocorrência registrado ✓', 'Police report filed ✓') : L('Registrar boletim de ocorrência online', 'File an online police report'), () => disparar({ a: 'bo' }), { 'data-k': 'bo', disabled: !!B.bo }) : null);
  } else if (e.tela === 'telefone') {
    const num = h('input', { type: 'tel', 'data-k': 'discar', placeholder: L('digite o número', 'type the number') });
    corpo = h('div', { class: 'cel-fone' }, h('div', { class: 'cel-cab' }, voltar('inicio'), h('h2', {}, L('Telefone', 'Phone'))),
      h('h3', {}, L('Contatos salvos', 'Saved contacts')), h('ul', { class: 'cel-contatos' }, e.contatos.map(c => h('li', {}, h('span', {}, h('b', {}, tx(c.nome)), h('small', {}, ` · ${c.numero}`)), btn(L('Ligar', 'Call'), () => disparar({ a: 'ligar', numero: c.numero }), { 'data-k': `lg-${c.numero}`, 'aria-label': `${L('Ligar para', 'Call')} ${tx(c.nome)}` })))),
      h('form', { class: 'cel-discar', onsubmit: ev => { ev.preventDefault(); disparar({ a: 'ligar', numero: num.value }); } }, campo(L('Discar', 'Dial'), num), h('button', { type: 'submit', class: 'lab-btn forte' }, L('Ligar', 'Call'))),
      e.ligacoes.length ? h('p', { class: 'lab-ajuda' }, L('Ligações feitas: ', 'Calls made: '), e.ligacoes.join(', ')) : null);
  }
  return h('div', { class: 'lab-fone-moldura' }, fone(h('div', { class: escala }, corpo)));
}

// =================================================================== assistente
function APARELHO_IA(e, disparar, ex, ui) {
  const resp = e.respostas.find(r => r.id === e.resposta);
  const ligadas = e.pecas.filter(p => e.ligadas[p.id]);
  const balaoResp = resp ? h('article', { class: 'ia-msg ia-dele ia-resposta', tabindex: '-1', 'data-k': 'ia-resp', 'aria-label': L('Resposta do assistente', 'Assistant\'s answer') },
    h('p', { class: 'ia-quem' }, L('Assistente', 'Assistant')),
    resp.partes.map(p => (p.af ? h('div', { class: `ia-af${e.julgadas[p.af] ? ` julgada-${e.julgadas[p.af]}` : ''}` }, rico(p.t, 'p'),
      e.abertas[p.af] ? h('div', { class: 'ia-fonte' }, h('p', {}, h('b', {}, L('Fonte: ', 'Source: ')), tx(p.fonte)),
        h('div', { class: 'mail-acoes' }, btn(L('A resposta acertou', 'The answer was right'), () => disparar({ a: 'julgar', af: p.af, v: 'certa' }), { 'aria-pressed': String(e.julgadas[p.af] === 'certa'), 'data-k': `jc-${p.af}` }), btn(L('A resposta errou', 'The answer was wrong'), () => disparar({ a: 'julgar', af: p.af, v: 'errada' }), { 'aria-pressed': String(e.julgadas[p.af] === 'errada'), 'data-k': `je-${p.af}` })))
        : btn(L('Conferir na fonte', 'Check the source'), () => disparar({ a: 'fonte', af: p.af }, { foco: `jc-${p.af}` }), { class: 'mini', 'data-k': `ft-${p.af}` }))
      : rico(p.t, 'p')))) : null;
  return janelaWeb(L('Assistente de IA (simulado)', 'AI assistant (simulated)'), 'assistente.exemplo', L('/conversa', '/chat'), h('div', { class: 'ia' },
    h('div', { class: 'ia-conversa', role: 'log', 'aria-label': L('Conversa', 'Conversation') },
      h('div', { class: 'ia-msg ia-dele' }, h('p', { class: 'ia-quem' }, L('Assistente', 'Assistant')), h('p', {}, L('Olá! Em que posso ajudar? Quanto mais claro o pedido, melhor a resposta.', 'Hi! How can I help? The clearer the request, the better the answer.'))),
      ui.ultimo && resp ? h('div', { class: 'ia-msg ia-meu' }, h('p', { class: 'ia-quem' }, L('Você', 'You')), h('p', {}, ui.ultimo)) : null,
      balaoResp,
      e.rodadas > 1 ? h('p', { class: 'ia-nota' }, L(`Pedidos feitos: ${e.rodadas}. Refazer o pedido é normal: é assim que se usa.`, `Requests made: ${e.rodadas}. Redoing the request is normal: that's how it's used.`)) : null),
    h('div', { class: 'ia-compor' },
      h('p', { class: 'ia-dica', id: 'ia-fichas-rot' }, (toque() ? L('Monte o pedido: toque nas fichas que entram na mensagem', 'Build the request: tap the cards that go in the message') : L('Monte o pedido: clique nas fichas que entram na mensagem', 'Build the request: click the cards that go in the message'))),
      h('div', { class: 'ia-fichas', role: 'group', 'aria-labelledby': 'ia-fichas-rot' }, e.pecas.map(p => h('button', { type: 'button', class: `ia-ficha${p.dado ? ' dado' : ''}${e.ligadas[p.id] ? ' dentro' : ''}`, 'aria-pressed': String(!!e.ligadas[p.id]), 'data-k': `pc-${p.id}`,
        onclick: () => disparar({ a: 'peca', id: p.id, v: !e.ligadas[p.id] }, { foco: `pc-${p.id}` }) }, h('small', {}, tx(p.tipo)), h('span', {}, tx(p.t))))),
      h('div', { class: 'ia-campo' },
        h('div', { class: 'ia-pedido', 'aria-live': 'polite', 'aria-label': L('Mensagem', 'Message') }, ligadas.length ? ligadas.map(p => h('span', { class: `ia-no-campo${p.dado ? ' dado' : ''}` }, tx(p.t))) : h('span', { class: 'ia-vazio' }, L('Escreva uma mensagem…', 'Write a message…'))),
        btn(h('span', {}, L('Enviar', 'Send'), h('span', { 'aria-hidden': 'true' }, ' ➤')), () => { ui.ultimo = ligadas.map(p => tx(p.t)).join(' '); disparar({ a: 'perguntar' }, { foco: 'ia-resp' }); }, { class: 'forte', 'data-k': 'perguntar', 'aria-label': L('Enviar pedido', 'Send request') })))));
}

const APARELHOS = { arquivos: APARELHO_ARQ, navegador: APARELHO_NAV, email: APARELHO_MAIL, documento: APARELHO_DOC, planilha: APARELHO_PLAN, nuvem: APARELHO_NUV, conta: APARELHO_CONTA, celular: APARELHO_CEL, assistente: APARELHO_IA };
