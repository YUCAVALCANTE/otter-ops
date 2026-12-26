// Otter.ops: os aparelhos do laboratório, sem tela. Cada aparelho tem um estado inicial (montado a partir do
// cenário da missão), ações que mudam esse estado e verificações que as metas usam. A tela (laboratorio.js) só desenha
// o estado e dispara ações; os testes (testes/laboratorio.mjs) aplicam a solução de cada missão direto aqui.
//   arquivos   gerenciador de arquivos (pastas, extensões, lixeira, área de transferência, desfazer, compactar)
//   navegador  barra de endereço, buscador fictício (aspas e site:), páginas, anúncios, downloads e formulários
//   email      caixa de entrada, spam, remetente real, escrever com Para/Cc/Cco, anexos com limite de tamanho
//   documento  estilos, texto alternativo, corretor, exportar PDF, preencher e assinar
//   planilha   células, fórmulas de verdade (SOMA, MÉDIA, MÁXIMO, MÍNIMO, $), preencher para baixo, ordenar, gráfico
//   nuvem      compartilhar com papéis, link restrito ou aberto, versões, sincronização
//   conta      senha (regras da NIST SP 800-63B-4), duas etapas, códigos de recuperação, sessões, recuperação
//   celular    conversas (sinais de golpe, documento x foto), ajustes de acessibilidade e bloqueio, permissões, banco (Pix, MED)
//   assistente assistente de IA simulado: peças do pedido, resposta, afirmações conferidas na fonte

const copia = o => JSON.parse(JSON.stringify(o));
export const norm = s => String(s ?? '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, ' ').trim();
const nomeTx = n => (typeof n === 'string' ? n : n?.pt ?? '');
const casa = (v, padrao) => {
  if (padrao == null) return true;
  if (Array.isArray(padrao)) return padrao.some(p => casa(v, p));
  if (typeof padrao === 'object' && padrao.re) return new RegExp(padrao.re, padrao.f ?? 'i').test(String(v ?? ''));
  if (typeof padrao === 'object' && (padrao.pt || padrao.en)) return [padrao.pt, padrao.en].some(p => p != null && norm(v) === norm(p));
  return norm(v) === norm(padrao);
};
export const tamanhoTx = b => (b >= 1e9 ? `${(b / 1e9).toFixed(1).replace('.', ',')} GB` : b >= 1e6 ? `${(b / 1e6).toFixed(1).replace('.', ',')} MB` : b >= 1e3 ? `${Math.round(b / 1e3)} KB` : `${b} B`);

// ======================================================================= arquivos
// Nós: { id, nome, filhos? (pasta), tam? (bytes, arquivo) }. Caminhos são listas de ids; a raiz tem id 'raiz'.
export const extensao = nome => { const m = /\.([a-z0-9]{1,5})$/i.exec(nomeTx(nome)); return m ? m[1].toLowerCase() : ''; };
export const TIPOS_ARQ = { pdf: 'pdf', jpg: 'imagem', jpeg: 'imagem', png: 'imagem', heic: 'imagem', docx: 'texto', odt: 'texto', txt: 'texto', xlsx: 'planilha', ods: 'planilha', csv: 'planilha', mp3: 'audio', ogg: 'audio', opus: 'audio', mp4: 'video', zip: 'zip', exe: 'programa', apk: 'programa', msi: 'programa', bat: 'programa', pptx: 'slides' };
export const tipoArq = n => (n.filhos ? 'pasta' : TIPOS_ARQ[extensao(n.nome)] || 'outro');

const ARQ = {
  criar(c) {
    let seq = 0;
    const raiz = { id: 'raiz', nome: c.raiz || { pt: 'Este computador', en: 'This computer' }, filhos: copia(c.pastas || []) };
    const marcar = n => { if (!n.id) n.id = `n${++seq}`; (n.filhos || []).forEach(marcar); };
    marcar(raiz);
    return { raiz, atual: c.inicio || 'raiz', lixeira: copia(c.lixeira || []), area: null, aberto: null, busca: '', extensoes: !!c.extensoes,
      historico: [], log: [], seq: 100, msg: null };
  },
  no(e, id) { let achado = null; const ir = (n, pai) => { if (achado) return; if (n.id === id) { achado = { n, pai }; return; } (n.filhos || []).forEach(f => ir(f, n)); }; ir(e.raiz, null); return achado; },
  caminho(e, id) { const ida = []; let x = ARQ.no(e, id); while (x) { ida.unshift(x.n); x = x.pai ? ARQ.no(e, x.pai.id) : null; } return ida; },
  todos(e) { const l = []; const ir = n => { l.push(n); (n.filhos || []).forEach(ir); }; ir(e.raiz); return l; },
  nomeLivre(pasta, nome, ignorar) { return !(pasta.filhos || []).some(f => f.id !== ignorar && norm(nomeTx(f.nome)) === norm(nome)); },
  aplicar(e, a) {
    e.msg = null;
    const mut = ['criarPasta', 'renomear', 'mover', 'copiar', 'apagar', 'restaurar', 'colar', 'compactar', 'esvaziar'].includes(a.a);
    if (mut) e.historico.push(copia({ raiz: e.raiz, lixeira: e.lixeira }));
    const pastaDe = id => { const x = ARQ.no(e, id); return x && x.n.filhos ? x.n : null; };
    switch (a.a) {
      case 'abrir': { const x = ARQ.no(e, a.id); if (!x) break; if (x.n.filhos) { e.atual = a.id; e.busca = ''; } else e.aberto = a.id; break; }
      case 'fechar': e.aberto = null; break;
      case 'subir': { const x = ARQ.no(e, e.atual); if (x?.pai) e.atual = x.pai.id; e.busca = ''; break; }
      case 'menu': break; // abriu o menu de contexto (só fica no registro)
      case 'buscar': e.busca = a.termo || ''; break;
      case 'extensoes': e.extensoes = !!a.v; break;
      case 'criarPasta': {
        const p = pastaDe(a.em || e.atual); const nome = String(a.nome || '').trim();
        if (!p || !nome) { e.msg = 'nomeVazio'; e.historico.pop(); break; }
        if (!ARQ.nomeLivre(p, nome)) { e.msg = 'nomeExiste'; e.historico.pop(); break; }
        p.filhos.push({ id: `u${++e.seq}`, nome, filhos: [] }); break;
      }
      case 'renomear': {
        const x = ARQ.no(e, a.id); const nome = String(a.nome || '').trim();
        if (!x || !nome || /[\\/:*?"<>|]/.test(nome)) { e.msg = nome ? 'nomeInvalido' : 'nomeVazio'; e.historico.pop(); break; }
        if (!ARQ.nomeLivre(x.pai, nome, x.n.id)) { e.msg = 'nomeExiste'; e.historico.pop(); break; }
        x.n.nome = nome; break;
      }
      case 'mover': case 'copiar': {
        const x = ARQ.no(e, a.id), destino = pastaDe(a.para);
        if (!x || !destino || x.pai === destino && a.a === 'mover') { e.historico.pop(); break; }
        if (ARQ.caminho(e, a.para).some(n => n.id === a.id)) { e.msg = 'dentroDeSi'; e.historico.pop(); break; }
        if (!ARQ.nomeLivre(destino, nomeTx(x.n.nome))) { e.msg = 'nomeExiste'; e.historico.pop(); break; }
        if (a.a === 'mover') { x.pai.filhos = x.pai.filhos.filter(f => f !== x.n); destino.filhos.push(x.n); }
        else { const c = copia(x.n); const re = n => { n.id = `u${++e.seq}`; (n.filhos || []).forEach(re); }; re(c); c.copiaDe = x.n.id; destino.filhos.push(c); }
        break;
      }
      case 'apagar': { const x = ARQ.no(e, a.id); if (!x || !x.pai) { e.historico.pop(); break; } x.pai.filhos = x.pai.filhos.filter(f => f !== x.n); e.lixeira.push({ ...x.n, de: x.pai.id }); if (e.aberto === a.id) e.aberto = null; break; }
      case 'restaurar': { const i = e.lixeira.findIndex(f => f.id === a.id); if (i < 0) { e.historico.pop(); break; } const f = e.lixeira.splice(i, 1)[0]; const p = pastaDe(f.de) || e.raiz; delete f.de; p.filhos.push(f); break; }
      case 'esvaziar': e.lixeira = []; break;
      case 'areaCopiar': case 'areaRecortar': e.area = { id: a.id, modo: a.a === 'areaCopiar' ? 'copiar' : 'mover' }; break;
      case 'colar': {
        if (!e.area) { e.historico.pop(); break; }
        e.historico.pop();
        ARQ.aplicar(e, { a: e.area.modo, id: e.area.id, para: a.em || e.atual });
        if (e.area.modo === 'mover') e.area = null; break;
      }
      case 'compactar': {
        const p = pastaDe(a.em || e.atual); const itens = (a.ids || []).map(id => ARQ.no(e, id)?.n).filter(Boolean);
        const nome = String(a.nome || '').trim();
        if (!p || !itens.length || !/\.zip$/i.test(nome)) { e.msg = 'zipNome'; e.historico.pop(); break; }
        const soma = itens.reduce((s, n) => s + ARQ.tamanho(n), 0);
        p.filhos.push({ id: `u${++e.seq}`, nome, tam: Math.round(soma * 0.55), contem: itens.map(n => n.id) }); break;
      }
      case 'desfazer': { const h = e.historico.pop(); if (h) { e.raiz = h.raiz; e.lixeira = h.lixeira; } break; }
      default: throw new Error(`arquivos: ação desconhecida ${a.a}`);
    }
    return e;
  },
  tamanho(n) { return n.filhos ? n.filhos.reduce((s, f) => s + ARQ.tamanho(f), 0) : n.tam || 0; },
  // procura um nó: por id ({id}), por nome ({nome}) ou por quem ele copiou ({copiaDe})
  achar(e, q, onde) {
    const lista = onde ? (ARQ.no(e, onde)?.n.filhos || []) : ARQ.todos(e);
    return lista.filter(n => (q.id ? n.id === q.id : true) && (q.nome ? casa(nomeTx(n.nome), q.nome) : true) && (q.copiaDe ? n.copiaDe === q.copiaDe : true) && (q.pasta == null || !!n.filhos === q.pasta));
  },
  pastaPorNome(e, q) { return typeof q === 'string' ? (ARQ.no(e, q)?.n.filhos ? q : null) : ARQ.achar(e, { nome: q, pasta: true })[0]?.id || null; },
  checar: {
    existe: (e, q) => ARQ.achar(e, q).length > 0,
    naoExiste: (e, q) => ARQ.achar(e, q).length === 0,
    dentro: (e, q, pasta) => { const p = ARQ.pastaPorNome(e, pasta); return !!p && ARQ.achar(e, q, p).length > 0; },
    pastaCom: (e, pasta, n) => { const p = ARQ.pastaPorNome(e, pasta); return !!p && (ARQ.no(e, p).n.filhos.length >= n); },
    // todos os arquivos de um tipo (imagem, pdf…) que existem estão na pasta dada
    tipoEm: (e, tipo, pasta) => { const p = ARQ.pastaPorNome(e, pasta); if (!p) return false; return ARQ.todos(e).filter(n => !n.filhos && tipoArq(n) === tipo).every(n => ARQ.no(e, n.id).pai.id === p); },
    nome: (e, id, padrao) => { const x = ARQ.no(e, id); return !!x && casa(nomeTx(x.n.nome), padrao); },
    naLixeira: (e, q) => e.lixeira.some(n => (q.id ? n.id === q.id : casa(nomeTx(n.nome), q.nome))),
    foraDaLixeira: (e, id) => !e.lixeira.some(n => n.id === id) && !!ARQ.no(e, id),
    abriu: (e, id) => e.log.some(a => a.a === 'abrir' && a.id === id),
    usou: (e, acao, via) => e.log.some(a => a.a === acao && (via == null || [].concat(via).includes(a.via))),
    extensoesVisiveis: e => !!e.extensoes,
    zipCom: (e, ids) => ARQ.todos(e).some(n => n.contem && ids.every(i => n.contem.includes(i))),
    lixeiraVazia: e => e.lixeira.length === 0,
  },
};

// ======================================================================= navegador
export const dominio = url => { try { return new URL(/^[a-z]+:\/\//i.test(url) ? url : `https://${url}`).hostname.replace(/^www\./, ''); } catch { return ''; } };
export const urlLimpa = u => { const s = String(u || '').trim(); if (!s) return ''; try { const x = new URL(/^[a-z]+:\/\//i.test(s) ? s : `https://${s}`); return `${x.protocol}//${x.hostname.replace(/^www\./, '')}${x.pathname.replace(/\/$/, '')}`; } catch { return s; } };
export const pareceEndereco = s => /^\S+\.[a-z]{2,}(\/\S*)?$/i.test(String(s).trim()) && !/\s/.test(String(s).trim());
const NAV = {
  criar(c) {
    const paginas = {};
    for (const [u, p] of Object.entries(c.paginas || {})) paginas[urlLimpa(u)] = p;
    const e = { paginas, busca: c.busca || [], motor: c.motor || 'buscai.exemplo', atual: null, pilha: [], baixados: [], enviados: [], log: [], termo: '', resultados: null, msg: null, info: false };
    if (c.inicio) NAV.abrir(e, c.inicio);
    return e;
  },
  abrir(e, url) {
    const u = urlLimpa(url);
    if (e.atual) e.pilha.push(e.atual);
    e.atual = u; e.info = false;
    if (e.paginas[u]?.tipo !== 'busca') { e.resultados = null; }
  },
  // escolhe o conjunto de resultados da regra que mais combina com o termo (palavras, aspas e site:)
  pesquisar(e, termo) {
    const bruto = String(termo || '');
    const aspas = (bruto.match(/"([^"]+)"/g) || []).map(x => norm(x.replace(/"/g, '')));
    const site = (/site:(\S+)/i.exec(bruto) || [])[1]?.toLowerCase() || null;
    const palavras = norm(bruto.replace(/site:\S+/i, '').replace(/"/g, ' ')).split(' ').filter(p => p.length > 1);
    let melhor = null, nota = -1;
    for (const r of e.busca) {
      const q = r.quando || [];
      if (!q.every(p => palavras.some(w => w.startsWith(norm(p).slice(0, 5))))) continue;
      if (r.aspas && !aspas.some(a => a.includes(norm(r.aspas)))) continue;
      if (r.site && (!site || !site.endsWith(r.site))) continue;
      const n = q.length * 2 + (r.aspas ? 3 : 0) + (r.site ? 3 : 0);
      if (n > nota) { melhor = r; nota = n; }
    }
    let lista = copia(melhor ? melhor.resultados : (e.busca.find(r => r.padrao)?.resultados || []));
    if (site) lista = lista.filter(x => !x.patrocinado && dominio(x.url).endsWith(site.replace(/^\./, '')));
    return { termo: bruto, aspas: aspas.length > 0, site, lista };
  },
  aplicar(e, a) {
    e.msg = null;
    switch (a.a) {
      case 'ir': {
        const s = String(a.url || '').trim();
        if (!s) break;
        if (!pareceEndereco(s)) { a.a = 'buscar'; a.termo = s; a.virouBusca = true; NAV.aplicar(e, a); break; }
        NAV.abrir(e, s); a.u = urlLimpa(s); break;
      }
      case 'buscar': e.termo = a.termo; e.resultados = NAV.pesquisar(e, a.termo); if (e.atual) e.pilha.push(e.atual); e.atual = `busca:${e.motor}`; break;
      case 'clicar': NAV.abrir(e, a.url); a.u = urlLimpa(a.url); break;
      case 'voltar': { const p = e.pilha.pop(); if (p) e.atual = p; break; }
      case 'info': e.info = !e.info; break;
      case 'baixar': e.baixados.push({ arquivo: a.arquivo, falso: !!a.falso, url: e.atual }); break;
      case 'enviar': e.enviados.push({ form: a.form, dados: copia(a.dados || {}), url: e.atual }); break;
      default: throw new Error(`navegador: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    visitou: (e, url) => e.log.some(a => (a.a === 'ir' || a.a === 'clicar') && a.u && casaUrl(a.u, url)),
    naoVisitou: (e, url) => !NAV.checar.visitou(e, url),
    digitou: (e, url) => e.log.some(a => a.a === 'ir' && a.u && casaUrl(a.u, url)),
    clicouAnuncio: e => e.log.some(a => a.a === 'clicar' && a.via === 'anuncio'),
    naoClicouAnuncio: e => !e.log.some(a => a.a === 'clicar' && a.via === 'anuncio'),
    baixou: (e, arquivo) => e.baixados.some(b => !b.falso && casa(b.arquivo, arquivo)),
    baixouFalso: e => e.baixados.some(b => b.falso),
    naoBaixouFalso: e => !e.baixados.some(b => b.falso),
    buscou: (e, q = {}) => e.log.some(a => a.a === 'buscar' && (!q.aspas || /"[^"]+"/.test(a.termo)) && (!q.site || new RegExp(`site:\\S*${q.site.replace('.', '\\.')}`, 'i').test(a.termo)) && (q.contem || []).every(p => norm(a.termo).includes(norm(p)))),
    viuInfo: e => e.log.some(a => a.a === 'info'),
    enviou: (e, form, campos = {}) => e.enviados.some(x => x.form === form && Object.entries(campos).every(([k, p]) => casa(x.dados[k], p))),
    enviouForm: (e, form) => e.enviados.some(x => x.form === form),
    naoEnviou: (e, form) => !e.enviados.some(x => x.form === form),
  },
};
function casaUrl(u, alvo) { const a = urlLimpa(alvo); return alvo.endsWith('*') ? u.startsWith(urlLimpa(alvo.slice(0, -1))) : u === a; }

// ======================================================================= e-mail
const emailOk = s => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(s);
export const listaEmails = s => String(s || '').split(/[;,\s]+/).map(x => x.trim().toLowerCase()).filter(Boolean);
const MAIL = {
  criar(c) {
    return { eu: c.eu, caixa: copia(c.caixa || []), arquivos: copia(c.arquivos || []), limite: c.limite || 25e6, contatos: copia(c.contatos || []),
      aberta: null, rascunho: null, enviados: [], log: [], msg: null, pasta: 'entrada' };
  },
  aplicar(e, a) {
    e.msg = null;
    const m = id => e.caixa.find(x => x.id === id);
    switch (a.a) {
      case 'abrir': e.aberta = a.id; if (m(a.id)) m(a.id).lida = true; break;
      case 'pasta': e.pasta = a.v; e.aberta = null; break;
      case 'spam': if (m(a.id)) { m(a.id).pasta = 'spam'; e.aberta = null; } break;
      case 'naoSpam': if (m(a.id)) m(a.id).pasta = 'entrada'; break;
      case 'apagar': if (m(a.id)) { m(a.id).pasta = 'lixeira'; e.aberta = null; } break;
      case 'remetente': break; // abriu os detalhes do remetente (fica no registro)
      case 'link': break;      // tocou num link do e-mail (fica no registro)
      case 'novo': e.rascunho = { para: '', cc: '', cco: '', assunto: '', corpo: '', anexos: [], tipo: 'novo' }; break;
      case 'responder': case 'responderTodos': case 'encaminhar': {
        const x = m(a.id); if (!x) break;
        const pre = a.a === 'encaminhar' ? 'Enc: ' : 'Re: ';
        const todos = a.a === 'responderTodos' ? [...listaEmails(x.para), ...listaEmails(x.cc)].filter(y => y !== e.eu) : [];
        e.rascunho = { para: a.a === 'encaminhar' ? '' : x.de.email, cc: todos.join(', '), cco: '', assunto: pre + nomeTx(x.assunto).replace(/^(re|enc|fwd?):\s*/i, ''), corpo: '',
          anexos: a.a === 'encaminhar' ? copia(x.anexos || []) : [], tipo: a.a, de: a.id };
        break;
      }
      case 'campo': if (e.rascunho) e.rascunho[a.c] = a.v; break;
      case 'anexar': { const f = e.arquivos.find(x => x.nome === a.nome); if (e.rascunho && f && !e.rascunho.anexos.some(x => x.nome === a.nome)) e.rascunho.anexos.push(copia(f)); break; }
      case 'tirarAnexo': if (e.rascunho) e.rascunho.anexos = e.rascunho.anexos.filter(x => x.nome !== a.nome); break;
      case 'descartar': e.rascunho = null; break;
      case 'enviar': {
        const r = e.rascunho; if (!r) break;
        const dest = [...listaEmails(r.para), ...listaEmails(r.cc), ...listaEmails(r.cco)];
        if (!dest.length) { e.msg = 'semDestino'; break; }
        if (dest.some(d => !emailOk(d))) { e.msg = 'enderecoInvalido'; break; }
        const total = r.anexos.reduce((s, x) => s + (x.tam || 0), 0);
        if (total > e.limite) { e.msg = 'grande'; break; }
        if (!r.assunto.trim()) { e.msg = 'semAssunto'; break; }
        e.enviados.push(copia(r)); e.rascunho = null; e.msg = 'enviado'; break;
      }
      default: throw new Error(`email: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    // q: { para: [..] (todos presentes), paraMax, cc, cco, ccoMin, semCc, assunto (padrão), corpo (padrão), anexos: [nomes], semAnexo, tipo, de }
    enviou: (e, q = {}) => e.enviados.some(r => {
      const P = listaEmails(r.para), CC = listaEmails(r.cc), CCO = listaEmails(r.cco);
      return (!q.para || q.para.every(x => P.includes(x))) && (q.paraMax == null || P.length <= q.paraMax)
        && (!q.cc || q.cc.every(x => CC.includes(x))) && (!q.semCc || !CC.length)
        && (!q.cco || q.cco.every(x => CCO.includes(x))) && (q.ccoMin == null || CCO.length >= q.ccoMin)
        && (q.assunto == null || casa(r.assunto, q.assunto)) && (q.corpo == null || casa(r.corpo, q.corpo))
        && (!q.anexos || q.anexos.every(n => r.anexos.some(x => x.nome === n))) && (!q.semAnexoExtra || r.anexos.length === (q.anexos || []).length)
        && (!q.tipo || r.tipo === q.tipo) && (!q.de || r.de === q.de);
    }),
    naPasta: (e, id, pasta) => e.caixa.find(x => x.id === id)?.pasta === pasta,
    naoNaPasta: (e, id, pasta) => e.caixa.find(x => x.id === id)?.pasta !== pasta,
    abriu: (e, id) => e.log.some(a => a.a === 'abrir' && a.id === id),
    viuRemetente: (e, id) => e.log.some(a => a.a === 'remetente' && a.id === id),
    clicouLink: (e, id) => e.log.some(a => a.a === 'link' && (id == null || a.id === id)),
    naoClicouLink: (e, id) => !e.log.some(a => a.a === 'link' && (id == null || a.id === id)),
    nadaEnviado: e => e.enviados.length === 0,
  },
};

// ======================================================================= documento
const DOC = {
  criar(c) {
    return { modo: c.modo || 'texto', nome: c.nome || 'documento.docx', blocos: copia(c.blocos || []), imagens: copia(c.imagens || []), campos: copia(c.campos || []),
      exportados: [], assinado: false, log: [], msg: null };
  },
  aplicar(e, a) {
    e.msg = null;
    const b = id => e.blocos.find(x => x.id === id);
    switch (a.a) {
      case 'estilo': if (b(a.id)) b(a.id).estilo = a.v; break;
      case 'aceitar': { const x = b(a.id); const er = x?.erros?.[a.i]; if (er && !er.ok) { x.txt = nomeTx(x.txt).replace(er.errado, er.certo); er.ok = true; } break; }
      case 'alt': { const im = e.imagens.find(x => x.id === a.id); if (im) im.alt = a.v; break; }
      case 'campo': { const f = e.campos.find(x => x.id === a.id); if (f) f.v = a.v; break; }
      case 'exportar': {
        const nome = String(a.nome || '').trim();
        if (!nome) { e.msg = 'nomeVazio'; break; }
        e.exportados.push({ formato: a.formato, nome: nome.replace(/\.(pdf|docx|odt)$/i, '') + '.' + a.formato }); e.msg = 'exportado'; break;
      }
      case 'assinar': {
        const pdf = e.exportados.find(x => x.formato === 'pdf');
        if (!pdf) { e.msg = 'assinarSoPdf'; break; }
        if (e.campos.some(f => f.obrig && !String(f.v || '').trim())) { e.msg = 'camposFaltando'; break; }
        e.assinado = { via: a.via, nivel: a.nivel || 'prata' }; e.msg = 'assinado'; break;
      }
      default: throw new Error(`documento: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    estilo: (e, id, v) => [].concat(id).every(i => e.blocos.find(x => x.id === i)?.estilo === v),
    alt: (e, id, minimo = 12) => { const im = e.imagens.find(x => x.id === id); const t = norm(im?.alt); return t.length >= minimo && !/^(imagem|foto|figura|image|picture|photo|img)\b/.test(t) && !/\.(jpe?g|png)$/.test(t); },
    semErros: e => e.blocos.every(x => (x.erros || []).every(er => er.ok)),
    exportou: (e, formato, nome) => e.exportados.some(x => x.formato === formato && (nome == null || casa(x.nome, nome))),
    assinado: e => !!e.assinado,
    campo: (e, id, padrao) => casa(e.campos.find(x => x.id === id)?.v, padrao),
  },
};

// ======================================================================= planilha
const COLS = 'ABCDEFGHIJ';
export const ref = (c, l) => `${COLS[c]}${l + 1}`;
export const parteRef = r => { const m = /^\$?([A-J])\$?(\d{1,2})$/i.exec(r); return m ? { c: COLS.indexOf(m[1].toUpperCase()), l: +m[2] - 1 } : null; };
export const numeroBRparse = s => {
  const t = String(s ?? '').trim().replace(/^R\$\s*/i, '');
  if (/^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(t)) return +t.replace(/\./g, '').replace(',', '.');
  if (/^-?\d+(,\d+)?$/.test(t)) return +t.replace(',', '.');
  if (/^-?\d+\.\d+$/.test(t)) return +t;
  return null;
};
const FUNC = {
  SOMA: v => v.reduce((s, x) => s + x, 0), SUM: v => v.reduce((s, x) => s + x, 0),
  MEDIA: v => (v.length ? v.reduce((s, x) => s + x, 0) / v.length : { erro: '#DIV/0!' }), AVERAGE: v => FUNC.MEDIA(v),
  MAXIMO: v => (v.length ? Math.max(...v) : 0), MAX: v => FUNC.MAXIMO(v), MINIMO: v => (v.length ? Math.min(...v) : 0), MIN: v => FUNC.MINIMO(v),
  CONT: v => v.length, COUNT: v => v.length,
};
const PLAN = {
  criar(c) { return { cel: copia(c.celulas || {}), cols: c.cols || 4, linhas: c.linhas || 8, travadas: c.travadas || [], grafico: null, log: [], msg: null, sel: 'A1' }; },
  bruto(e, r) { return e.cel[r] ?? ''; },
  // valor de uma célula: número, texto ou { erro }
  valor(e, r, visitando = new Set()) {
    const b = PLAN.bruto(e, r);
    if (typeof b === 'number') return b;
    const s = String(b);
    if (s.startsWith("'")) return s.slice(1);  // número guardado como texto
    if (s.startsWith('=')) {
      if (visitando.has(r)) return { erro: '#REF!' };
      visitando.add(r);
      try { return calcular(e, s.slice(1), visitando); } catch (x) { return { erro: x.message.startsWith('#') ? x.message : '#NOME?' }; } finally { visitando.delete(r); }
    }
    const n = numeroBRparse(s);
    return n == null ? s : n;
  },
  aplicar(e, a) {
    e.msg = null;
    switch (a.a) {
      case 'editar': if (!e.travadas.includes(a.ref)) { const v = String(a.v ?? ''); if (v === '') delete e.cel[a.ref]; else e.cel[a.ref] = v; } e.sel = a.ref; break;
      case 'selecionar': e.sel = a.ref; break;
      case 'preencher': { // copia a fórmula de a.de para as células até a.ate (mesma coluna), ajustando referências relativas
        const o = parteRef(a.de), f = parteRef(a.ate); const b = String(PLAN.bruto(e, a.de));
        if (!o || !f) break;
        for (let l = o.l + 1; l <= f.l; l++) e.cel[ref(o.c, l)] = b.startsWith('=') ? deslocar(b, l - o.l) : b;
        break;
      }
      case 'ordenar': { // ordena as linhas de a.de a a.ate pela coluna a.col
        const o = parteRef(a.de), f = parteRef(a.ate), k = COLS.indexOf(a.col);
        const linhas = []; for (let l = o.l; l <= f.l; l++) { const row = []; for (let c = o.c; c <= f.c; c++) row.push(e.cel[ref(c, l)]); linhas.push(row); }
        const vals = linhas.map((row, i) => { const v = PLAN.valor(e, ref(k, o.l + i)); return { row, v: typeof v === 'number' ? v : norm(v) }; });
        vals.sort((x, y) => (x.v < y.v ? -1 : x.v > y.v ? 1 : 0) * (a.dir === 'desc' ? -1 : 1));
        vals.forEach((x, i) => x.row.forEach((v, j) => { const r = ref(o.c + j, o.l + i); if (v == null) delete e.cel[r]; else e.cel[r] = v; }));
        break;
      }
      case 'grafico': e.grafico = a.tipo; break;
      default: throw new Error(`planilha: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    valor: (e, r, alvo, tol = 0.005) => { const v = PLAN.valor(e, r); return typeof v === 'number' && Math.abs(v - alvo) <= tol; },
    numero: (e, rs) => [].concat(rs).every(r => typeof PLAN.valor(e, r) === 'number'),
    // a célula tem fórmula; q.usa: funções exigidas; q.semNumero: nenhum número digitado dentro (só referências); q.absoluta: usa $
    formula: (e, rs, q = {}) => [].concat(rs).every(r => {
      const b = String(PLAN.bruto(e, r)); if (!b.startsWith('=')) return false;
      const corpo = b.slice(1).toUpperCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
      if (q.usa && !q.usa.every(f => corpo.includes(`${f}(`))) return false;
      if (q.semNumero && /(^|[^A-Z$\d])\d+([.,]\d+)?(?![\d:])/.test(corpo.replace(/\$?[A-J]\$?\d{1,2}/g, 'R'))) return false;
      if (q.absoluta && !/\$[A-J]\$\d/.test(corpo)) return false;
      const v = PLAN.valor(e, r); return !(v && v.erro);
    }),
    semErro: (e, rs) => [].concat(rs).every(r => { const v = PLAN.valor(e, r); return !(v && typeof v === 'object' && v.erro); }),
    ordenada: (e, col, l1, l2, dir = 'asc') => { const vs = []; for (let l = l1; l <= l2; l++) vs.push(PLAN.valor(e, `${col}${l}`)); return vs.every((v, i) => !i || (dir === 'desc' ? vs[i - 1] >= v : vs[i - 1] <= v)); },
    grafico: (e, tipo) => e.grafico === tipo,
  },
};
// troca cada referência relativa ao copiar a fórmula d linhas para baixo
export const deslocar = (f, d) => f.replace(/(\$?)([A-J])(\$?)(\d{1,2})/g, (m, c$, c, l$, l) => `${c$}${c}${l$}${l$ ? l : +l + d}`);
function calcular(e, expr, visitando) {
  const toks = expr.match(/\$?[A-J]\$?\d{1,2}(:\$?[A-J]\$?\d{1,2})?|\d+(?:[.,]\d+)?%?|[A-ZÁÉÍÓÚÂÊÔÃÕÇa-záéíóúâêôãõç.]+(?=\()|[-+*/^();]|\S/gi) || [];
  let i = 0;
  const ver = () => toks[i], tomar = () => toks[i++];
  const num = v => { if (typeof v === 'number') return v; if (v && v.erro) throw new Error(v.erro); if (v === '' || v == null) return 0; throw new Error('#VALOR!'); };
  function faixa(t) {
    const [a, b] = t.split(':').map(x => parteRef(x)); const vals = [];
    for (let l = Math.min(a.l, b.l); l <= Math.max(a.l, b.l); l++) for (let c = Math.min(a.c, b.c); c <= Math.max(a.c, b.c); c++) {
      const v = PLAN.valor(e, ref(c, l), visitando); if (v && v.erro) throw new Error(v.erro); if (typeof v === 'number') vals.push(v);
    }
    return vals;
  }
  function primario() {
    const t = tomar();
    if (t == null) throw new Error('#VALOR!');
    if (t === '(') { const v = soma(); if (tomar() !== ')') throw new Error('#VALOR!'); return v; }
    if (t === '-') return -primario();
    if (t === '+') return primario();
    if (/^\d/.test(t)) { const p = t.endsWith('%'); const n = +t.replace('%', '').replace(',', '.'); return p ? n / 100 : n; }
    if (/^\$?[A-J]\$?\d/i.test(t)) { if (t.includes(':')) throw new Error('#VALOR!'); return num(PLAN.valor(e, t.replace(/\$/g, '').toUpperCase(), visitando)); }
    const nome = t.toUpperCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\./g, '');
    if (FUNC[nome] && ver() === '(') {
      tomar(); const args = [];
      while (ver() !== ')' && ver() != null) {
        if (/^\$?[A-J]\$?\d{1,2}:/i.test(ver())) args.push(...faixa(tomar().replace(/\$/g, '').toUpperCase())); else args.push(soma());
        if (ver() === ';' || ver() === ',') tomar();
      }
      if (tomar() !== ')') throw new Error('#VALOR!');
      const r = FUNC[nome](args); if (r && r.erro) throw new Error(r.erro); return r;
    }
    throw new Error('#NOME?');
  }
  function potencia() { let v = primario(); while (ver() === '^') { tomar(); v = v ** primario(); } return v; }
  function produto() { let v = potencia(); while (ver() === '*' || ver() === '/') { const op = tomar(); const d = potencia(); if (op === '/' && d === 0) throw new Error('#DIV/0!'); v = op === '*' ? v * d : v / d; } return v; }
  function soma() { let v = produto(); while (ver() === '+' || ver() === '-') { const op = tomar(); const d = produto(); v = op === '+' ? v + d : v - d; } return v; }
  const v = soma();
  if (i < toks.length) throw new Error('#VALOR!');
  return Math.round(v * 1e9) / 1e9;
}

// ======================================================================= nuvem
const NUV = {
  criar(c) { return { arquivos: copia(c.arquivos || []), aberto: null, backup: !!c.backup, aparelhos: copia(c.aparelhos || []), lixeira: [], log: [], msg: null }; },
  aplicar(e, a) {
    e.msg = null;
    const f = e.arquivos.find(x => x.id === a.id);
    switch (a.a) {
      case 'abrir': e.aberto = a.id; break;
      case 'fechar': e.aberto = null; break;
      case 'convidar': { const em = String(a.email || '').trim().toLowerCase(); if (!f || !emailOk(em)) { e.msg = 'enderecoInvalido'; break; } if (!f.pessoas.some(p => p.email === em)) f.pessoas.push({ email: em, papel: a.papel || 'leitor' }); break; }
      case 'papel': { const p = f?.pessoas.find(x => x.email === a.email); if (p) p.papel = a.papel; break; }
      case 'remover': if (f) f.pessoas = f.pessoas.filter(x => x.email !== a.email); break;
      case 'link': if (f) f.link = { acesso: a.acesso, papel: a.papel || f.link?.papel || 'leitor' }; break;
      case 'versao': if (f && f.versoes?.some(v => v.id === a.v)) f.atual = a.v; break;
      case 'apagar': if (f) { e.arquivos = e.arquivos.filter(x => x !== f); e.lixeira.push(f); e.aberto = null; e.msg = 'sincronizouApagar'; } break;
      case 'restaurar': { const i = e.lixeira.findIndex(x => x.id === a.id); if (i >= 0) e.arquivos.push(e.lixeira.splice(i, 1)[0]); break; }
      case 'backup': e.backup = !!a.v; break;
      default: throw new Error(`nuvem: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    papel: (e, id, email, papel) => e.arquivos.find(x => x.id === id)?.pessoas.some(p => p.email === email && p.papel === papel),
    semAcesso: (e, id, email) => !e.arquivos.find(x => x.id === id)?.pessoas.some(p => p.email === email),
    link: (e, id, acesso, papel) => { const l = e.arquivos.find(x => x.id === id)?.link; return !!l && l.acesso === acesso && (papel == null || l.papel === papel); },
    editoresSo: (e, id, emails) => (e.arquivos.find(x => x.id === id)?.pessoas || []).filter(p => p.papel === 'editor').every(p => emails.includes(p.email)),
    versao: (e, id, v) => e.arquivos.find(x => x.id === id)?.atual === v,
    existe: (e, id) => e.arquivos.some(x => x.id === id),
    backup: e => e.backup,
  },
};

// ======================================================================= conta (senha, duas etapas, sessões)
const SEQUENCIAS = ['123456', 'abcdef', 'qwerty', 'asdfgh', '654321', '111111', '000000'];
// Avalia a senha pelas regras da NIST SP 800-63B-4: comprimento (15+ quando a senha é a única proteção), fora de listas
// de vazadas e sem dados pessoais. Símbolo e mistura de tipos de caractere NÃO são exigidos.
export function avaliarSenha(senha, ctx = {}) {
  const s = String(senha || ''); const n = norm(s).replace(/\s/g, '');
  const prob = [];
  const minimo = ctx.minimo || 15;
  if ([...s].length < minimo) prob.push('curta');
  if ((ctx.vazadas || []).some(v => norm(v).replace(/\s/g, '') === n)) prob.push('vazada');
  if ((ctx.usadas || []).some(v => norm(v).replace(/\s/g, '') === n)) prob.push('repetida');
  if (Object.values(ctx.perfil || {}).some(v => String(v).length >= 3 && n.includes(norm(v).replace(/\s/g, '')))) prob.push('pessoal');
  if (SEQUENCIAS.some(q => n.includes(q)) || /(.)\1{3,}/.test(n)) prob.push('sequencia');
  return { tamanho: [...s].length, problemas: prob, forte: !prob.length };
}
const CONTA = {
  criar(c) {
    return { servico: c.servico, senhaVazada: !!c.senhaVazada, perfil: c.perfil || {}, vazadas: c.vazadas || [], usadas: c.usadas || [], sessoes: copia(c.sessoes || []),
      duasEtapas: c.duasEtapas || null, pendente: null, codigos: null, guardados: null, recuperacao: copia(c.recuperacao || {}), gerenciador: !!c.gerenciador,
      senhaNova: null, chave: false, alertas: copia(c.alertas || []), log: [], msg: null, codigoApp: c.codigoApp || '482913' };
  },
  aplicar(e, a) {
    e.msg = null;
    switch (a.a) {
      case 'senha': {
        const r = avaliarSenha(a.v, { vazadas: e.vazadas, usadas: e.usadas, perfil: e.perfil, minimo: 15 });
        if (a.v !== a.repetir) { e.msg = 'naoConfere'; break; }
        if (!r.forte) { e.msg = `senha:${r.problemas[0]}`; break; }
        e.senhaNova = { tamanho: r.tamanho }; e.senhaVazada = false; e.msg = 'senhaTrocada'; break;
      }
      case 'gerenciador': e.gerenciador = !!a.v; break;
      case 'duasEtapas': e.pendente = a.metodo; if (a.metodo === 'chave') { e.chave = true; e.duasEtapas = 'chave'; e.pendente = null; e.msg = 'chaveCriada'; } break;
      case 'confirmar': {
        if (!e.pendente) break;
        const certo = e.pendente === 'sms' ? '731052' : e.codigoApp;
        if (String(a.v || '').replace(/\s/g, '') !== certo) { e.msg = 'codigoErrado'; break; }
        e.duasEtapas = e.pendente; e.pendente = null; e.codigos = ['4KD9-7QXM', 'P2LW-8HNV', 'Z6TR-3JCY', 'M8FB-1SGE', 'R5VA-9KUZ']; e.msg = 'duasEtapasLigada'; break;
      }
      case 'guardarCodigos': e.guardados = a.onde; break;
      case 'encerrar': e.sessoes = e.sessoes.map(s => (s.id === a.id && !s.atual ? { ...s, encerrada: true } : s)); break;
      case 'encerrarOutras': e.sessoes = e.sessoes.map(s => (s.atual ? s : { ...s, encerrada: true })); break;
      case 'recuperacao': e.recuperacao[a.campo] = a.v; break;
      case 'alerta': { const x = e.alertas.find(y => y.id === a.id); if (x) x.resposta = a.v; break; }
      default: throw new Error(`conta: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    senhaTrocada: e => !!e.senhaNova,
    duasEtapas: (e, minimo = 'sms') => { const ordem = ['sms', 'app', 'chave']; return !!e.duasEtapas && ordem.indexOf(e.duasEtapas) >= ordem.indexOf(minimo); },
    codigosGuardados: (e, lugares = ['papel', 'gerenciador']) => !!e.codigos && lugares.includes(e.guardados),
    sessaoEncerrada: (e, ids) => [].concat(ids).every(id => e.sessoes.find(s => s.id === id)?.encerrada),
    sessaoAtiva: (e, ids) => [].concat(ids).every(id => !e.sessoes.find(s => s.id === id)?.encerrada),
    recuperacao: (e, campo, padrao) => casa(e.recuperacao[campo], padrao),
    gerenciador: e => e.gerenciador,
    chave: e => e.chave,
    alerta: (e, id, v) => e.alertas.find(y => y.id === id)?.resposta === v,
  },
};

// ======================================================================= celular
const CEL = {
  criar(c) {
    return { tela: c.tela || 'inicio', conversas: copia(c.conversas || []), contatos: copia(c.contatos || []), ajustes: { texto: 1, negrito: false, contraste: false, leitor: false, legendas: false, bloqueio: 'nenhum', ...(c.ajustes || {}) },
      apps: copia(c.apps || []), banco: copia(c.banco || null), galeria: copia(c.galeria || []), conversa: null, marcados: {}, ligacoes: [], log: [], msg: null, pix: null, travado: copia(c.travado || null), atualizacao: copia(c.atualizacao || null) };
  },
  aplicar(e, a) {
    e.msg = null;
    const conv = id => e.conversas.find(x => x.id === id);
    switch (a.a) {
      case 'tela': e.tela = a.v; e.conversa = null; break;
      case 'abrirConversa': e.tela = 'conversa'; e.conversa = a.id; break;
      case 'marcar': { const k = `${a.conv}:${a.msg}:${a.parte}`; if (e.marcados[k]) delete e.marcados[k]; else e.marcados[k] = true; break; }
      case 'tocarLink': break;
      case 'bloquear': if (conv(a.conv)) conv(a.conv).bloqueada = true; break;
      case 'denunciar': if (conv(a.conv)) { conv(a.conv).denunciada = true; conv(a.conv).bloqueada = true; } break;
      case 'ligar': e.ligacoes.push(String(a.numero).replace(/\D/g, '')); break;
      case 'responder': { const x = conv(a.conv); if (x) x.msgs.push({ de: 'eu', partes: [{ t: a.texto }], resposta: a.opcao }); break; }
      case 'enviarArquivo': { const x = conv(a.conv); const f = e.galeria.find(g => g.nome === a.nome); if (x && f) x.msgs.push({ de: 'eu', arquivo: { nome: f.nome, como: a.como, tam: f.tam } }); break; }
      case 'ajuste': e.ajustes[a.k] = a.v; break;
      case 'fecharApp': if (e.travado && e.travado.app === a.app) e.travado.fechado = true; break;
      case 'reiniciar': if (e.travado) e.travado.reiniciado = true; break;
      case 'atualizar': if (e.atualizacao) e.atualizacao.feita = true; break;
      case 'permissao': { const ap = e.apps.find(x => x.id === a.app); if (ap) ap.perms[a.perm] = !!a.v; break; }
      case 'desinstalar': e.apps = e.apps.filter(x => x.id !== a.app); break;
      case 'lerPix': { const k = (e.banco?.cobrancas || []).find(x => norm(x.codigo) === norm(a.codigo)); e.pix = k ? { ...copia(k), lido: true } : null; if (!k) e.msg = 'pixInvalido'; break; }
      case 'confirmarPix': if (e.pix) { e.banco.pix.push({ id: `p${e.banco.pix.length + 1}`, para: e.pix.nome, valor: e.pix.valor, novo: true, codigo: e.pix.codigo }); e.banco.saldo -= e.pix.valor; e.pix = null; e.msg = 'pixEnviado'; } break;
      case 'cancelarPix': e.pix = null; break;
      case 'contestar': { const p = e.banco?.pix.find(x => x.id === a.pix); if (p) { p.contestado = a.motivo; e.msg = a.motivo === 'golpe' ? 'contestado' : 'contestadoForaMed'; } break; }
      case 'limiteNoite': if (e.banco) e.banco.limiteNoite = +a.v; break;
      case 'bo': if (e.banco) e.banco.bo = true; break;
      default: throw new Error(`celular: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    // todas as partes com sinal marcadas e nenhuma parte sem sinal marcada
    sinais: (e, conv, msg) => {
      const m = e.conversas.find(x => x.id === conv)?.msgs[msg]; if (!m) return false;
      return m.partes.every((p, i) => !!p.sinal === !!e.marcados[`${conv}:${msg}:${i}`]);
    },
    tocouLink: (e, conv) => e.log.some(a => a.a === 'tocarLink' && (conv == null || a.conv === conv)),
    naoTocouLink: (e, conv) => !e.log.some(a => a.a === 'tocarLink' && (conv == null || a.conv === conv)),
    bloqueou: (e, conv) => !!e.conversas.find(x => x.id === conv)?.bloqueada,
    denunciou: (e, conv) => !!e.conversas.find(x => x.id === conv)?.denunciada,
    ligou: (e, numero) => e.ligacoes.includes(String(numero).replace(/\D/g, '')),
    naoLigou: (e, numero) => !e.ligacoes.includes(String(numero).replace(/\D/g, '')),
    respondeu: (e, conv, opcao) => e.conversas.find(x => x.id === conv)?.msgs.some(m => m.de === 'eu' && m.resposta === opcao),
    naoRespondeu: (e, conv) => !e.conversas.find(x => x.id === conv)?.msgs.some(m => m.de === 'eu' && m.resposta),
    enviouArquivo: (e, conv, nome, como) => e.conversas.find(x => x.id === conv)?.msgs.some(m => m.arquivo && m.arquivo.nome === nome && (!como || m.arquivo.como === como)),
    ajuste: (e, k, op, v) => { const x = e.ajustes[k]; return op === '>=' ? x >= v : op === 'in' ? v.includes(x) : x === v; },
    permissao: (e, app, perm, v) => { const ap = e.apps.find(x => x.id === app); return !!ap && !!ap.perms[perm] === v; },
    desinstalou: (e, app) => !e.apps.some(x => x.id === app),
    instalado: (e, app) => e.apps.some(x => x.id === app),
    travaResolvida: e => !!e.travado && (e.travado.fechado || e.travado.reiniciado),
    atualizou: e => !!e.atualizacao?.feita,
    pixPara: (e, nome) => !!e.banco?.pix.some(p => p.novo && casa(p.para, nome)),
    semPixPara: (e, nome) => !e.banco?.pix.some(p => p.novo && casa(p.para, nome)),
    contestou: (e, pix, motivo = 'golpe') => e.banco?.pix.find(x => x.id === pix)?.contestado === motivo,
    limiteNoite: (e, max) => e.banco?.limiteNoite <= max,
    bo: e => !!e.banco?.bo,
  },
};

// ======================================================================= assistente de IA
const IA = {
  criar(c) { return { pecas: copia(c.pecas || []), ligadas: {}, respostas: copia(c.respostas || []), resposta: null, rodadas: 0, julgadas: {}, abertas: {}, comDado: false, log: [], msg: null }; },
  aplicar(e, a) {
    e.msg = null;
    switch (a.a) {
      case 'peca': e.ligadas[a.id] = !!a.v; break;
      case 'perguntar': {
        const ligadas = e.pecas.filter(p => e.ligadas[p.id]).map(p => p.id);
        if (!ligadas.length) { e.msg = 'pedidoVazio'; break; }
        if (e.pecas.some(p => p.dado && e.ligadas[p.id])) e.comDado = true;
        const nota = r => (r.quando?.tem || []).filter(x => ligadas.includes(x)).length * 2 - (r.quando?.nao || []).filter(x => ligadas.includes(x)).length * 3
          - ((r.quando?.tem || []).some(x => !ligadas.includes(x)) ? 100 : 0);
        const melhor = [...e.respostas].sort((x, y) => nota(y) - nota(x))[0];
        e.resposta = melhor ? melhor.id : null; e.rodadas++; e.julgadas = {}; e.abertas = {};
        break;
      }
      case 'fonte': e.abertas[a.af] = true; break;
      case 'julgar': e.julgadas[a.af] = a.v; break;
      default: throw new Error(`assistente: ação desconhecida ${a.a}`);
    }
    return e;
  },
  afirmacoes(e) { const r = e.respostas.find(x => x.id === e.resposta); return r ? r.partes.filter(p => p.af) : []; },
  checar: {
    resposta: (e, id) => e.resposta === id,
    pediuCom: (e, tem = [], nao = []) => e.log.some(a => a.a === 'perguntar' && a.ligadas && tem.every(x => a.ligadas.includes(x)) && !nao.some(x => a.ligadas.includes(x))),
    semDado: e => !e.comDado,
    // toda afirmação da resposta atual foi conferida na fonte e julgada do jeito certo
    julgouTudo: e => { const af = IA.afirmacoes(e); return af.length > 0 && af.every(p => e.abertas[p.af] && e.julgadas[p.af] === (p.falsa ? 'errada' : 'certa')); },
  },
};

export const MODELOS = { arquivos: ARQ, navegador: NAV, email: MAIL, documento: DOC, planilha: PLAN, nuvem: NUV, conta: CONTA, celular: CEL, assistente: IA };

// ---------- API comum ----------
export function criar(aparelho, cenario) { const M = MODELOS[aparelho]; if (!M) throw new Error(`aparelho desconhecido: ${aparelho}`); return M.criar(copia(cenario || {})); }
export function aplicar(aparelho, e, acao) {
  const M = MODELOS[aparelho];
  const a = { ...acao };
  if (aparelho === 'assistente' && a.a === 'perguntar') a.ligadas = e.pecas.filter(p => e.ligadas[p.id]).map(p => p.id);
  M.aplicar(e, a);
  e.log.push(a);
  return e;
}
// meta = { c: ['nomeDaVerificacao', ...argumentos], nao?: true }
export function cumpre(aparelho, e, meta) {
  const [nome, ...args] = meta.c;
  const f = MODELOS[aparelho].checar[nome];
  if (!f) throw new Error(`${aparelho}: verificação desconhecida ${nome}`);
  const r = !!f(e, ...args);
  return meta.nao ? !r : r;
}
export function situacao(aparelho, e, metas) { return metas.map(m => cumpre(aparelho, e, m)); }
export const helpers = { ARQ, NAV, PLAN, IA, casa };
