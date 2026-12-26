// Otter.ops: os aparelhos do laboratório, sem tela. Cada aparelho tem um estado inicial (montado a partir do
// cenário da missão), ações que mudam esse estado e verificações que as metas usam. A tela (laboratorio.js) só desenha
// o estado e dispara ações; os testes (testes/laboratorio.mjs) aplicam a solução de cada missão direto aqui.
// O contrato (nomes de ações, verificações e campos do cenário) está em ferramentas/LAB-API.md.
//   quadro     cartões em colunas: classificar, matriz 2x2, Kanban simulado dia a dia (WIP, vazão, lead time), mudanças
//   eap        estrutura analítica do projeto e estimativas de três pontos (PERT), reservas
//   rede       cronograma em rede: ida e volta, folgas, caminho crítico, compressão, paralelismo, custo do atraso
//   recursos   pessoas x tarefas por dia (Gantt por pessoa): carga, sobrecarga, habilidades, fator de foco
//   riscos     registro e matriz de riscos: zona, valor monetário esperado, respostas, dono, reserva
//   processo   mapa do processo e do fluxo de valor: lead time, eficiência do ciclo, passagens, lote, %C&A
//   controle   gráfico de controle (XmR, u, p), regras de causa especial e Pareto
//   linha      linha com gargalo (teoria das restrições), com simulação hora a hora de paradas (semente fixa)
//   fila       fila M/M/c (Erlang C): utilização, espera, nível de serviço, Little
//   painel     valor agregado (EVM) e indicadores
// Tudo aqui é puro e determinístico: o mesmo cenário e as mesmas ações dão sempre o mesmo estado.

const copia = o => JSON.parse(JSON.stringify(o));
export const norm = s => String(s ?? '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, ' ').trim();
const num = (v, padrao = 0) => (typeof v === 'number' && isFinite(v) ? v : padrao);
const soma = l => l.reduce((s, x) => s + x, 0);
const media = l => (l.length ? soma(l) / l.length : NaN);
const perto = (a, b, tol = 1e-9) => Math.abs(a - b) <= tol;
// número escrito por gente: "0,83", "375.000", "R$ 1.250,50", "0.83" ou "12,500" (milhar em inglês)
export function lerNumero(v) {
  if (typeof v === 'number') return v;
  let t = String(v ?? '').trim().replace(/\s|R\$|%/g, '').replace('−', '-');
  if (!t) return NaN;
  if (/,\d{1,2}$/.test(t) || (/,/.test(t) && /\./.test(t) && t.lastIndexOf(',') > t.lastIndexOf('.'))) t = t.replace(/\./g, '').replace(',', '.');
  else if (/^-?\d{1,3}(\.\d{3})+$/.test(t)) t = t.replace(/\./g, '');
  else t = t.replace(/,/g, /,\d{3}(\D|$)/.test(t) ? '' : '.');
  return parseFloat(t);
}
const mesmoConjunto = (a, b) => a.length === b.length && a.every(x => b.includes(x));

// gerador pseudoaleatório com semente (mulberry32): as "paradas aleatórias" saem sempre iguais para a mesma semente
export function gerador(semente = 1) {
  let t = (semente >>> 0) || 1;
  return () => { t = (t + 0x6D2B79F5) >>> 0; let r = Math.imul(t ^ (t >>> 15), 1 | t); r ^= r + Math.imul(r ^ (r >>> 7), 61 | r); return ((r ^ (r >>> 14)) >>> 0) / 4294967296; };
}

// ======================================================================= quadro
// Colunas e cartões. No modo kanban a primeira coluna é a fila (pedido feito) e a última é "Entregue"; as do meio são
// colunas de trabalho, cada uma com capacidade (cartões trabalhados por dia) e, se quiser, limite de WIP.
const colunasTrabalho = e => e.colunas.slice(1, -1).map(c => c.id);
const trabalhoEm = (cartao, col) => (typeof cartao.dias === 'number' ? cartao.dias : cartao.dias && typeof cartao.dias === 'object' ? num(cartao.dias[col], 0) : 1);
const naColuna = (e, col) => e.cartoes.filter(c => c.col === col);
const vaga = (e, col) => { const c = e.colunas.find(x => x.id === col); return !c?.limite || naColuna(e, col).length < c.limite; };
// quem é trabalhado ou anda primeiro: expresso antes, depois quem chegou antes na coluna
const prioridade = (a, b) => (Number(b.classe === 'expresso') - Number(a.classe === 'expresso')) || (a._ordem - b._ordem);

export function kanbanMetricas(e) {
  const trab = colunasTrabalho(e);
  const entregues = e.cartoes.filter(c => c.sim?.entrega != null);
  const andamento = e.cartoes.filter(c => trab.includes(c.col));
  const lead = entregues.map(c => c.sim.entrega - c.sim.pedido);
  const ciclo = entregues.map(c => c.sim.entrega - c.sim.inicio);
  const idades = andamento.map(c => e.dia - num(c.sim?.inicio, 0));
  const wipAgora = andamento.length;
  return {
    dia: e.dia, entregues: entregues.length, vazao: e.dia ? entregues.length / e.dia : 0,
    lead: lead.length ? media(lead) : null, ciclo: ciclo.length ? media(ciclo) : null,
    idadeMax: idades.length ? Math.max(...idades) : 0, wipAgora,
    wipMax: e.historico.length ? Math.max(...e.historico.map(h => h.wip)) : wipAgora,
    wipMedio: e.historico.length ? media(e.historico.map(h => h.wip)) : wipAgora,
  };
}

const QUADRO = {
  criar(c) {
    const colunas = copia(c.colunas || []);
    if (c.modo === 'grade' && !colunas.length) ['q-baixo-baixo', 'q-baixo-alto', 'q-alto-baixo', 'q-alto-alto'].forEach(id => colunas.push({ id, nome: id }));
    let ordem = 0;
    const cartoes = copia(c.cartoes || []).map(x => ({ ...x, _ordem: ordem++ }));
    const e = { titulo: c.titulo, modo: c.modo || 'livre', colunas, cartoes, grade: c.grade, mudancas: copia(c.mudancas || []), diasSim: c.dias_sim || 10,
      vistos: {}, decisoes: {}, viuAntes: {}, dia: 0, historico: [], inicioSim: null, seq: ordem, log: [], msg: null };
    QUADRO.prepararSim(e);
    return e;
  },
  // registro da simulação de cada cartão: pedido (entrou na fila), início (saiu da fila), entrega e trabalho que falta
  prepararSim(e) {
    if (e.modo !== 'kanban') return;
    const trab = colunasTrabalho(e), fila = e.colunas[0]?.id, fim = e.colunas.at(-1)?.id;
    for (const c of e.cartoes) {
      const resta = Object.fromEntries(trab.map(col => [col, trabalhoEm(c, col)]));
      c.sim = { pedido: 0, inicio: c.col === fila ? null : 0, entrega: null, resta, antes: c.col === fim };
    }
  },
  passarDia(e) {
    const trab = colunasTrabalho(e), fila = e.colunas[0].id, fim = e.colunas.at(-1).id;
    if (e.dia === 0 && !e.inicioSim) e.inicioSim = copia(e.cartoes);
    e.dia++;
    // 1) a primeira coluna de trabalho puxa da fila, se tiver vaga (o pedido já estava feito)
    const primeira = trab[0];
    if (primeira) {
      for (const c of naColuna(e, fila).sort(prioridade)) {
        if (!vaga(e, primeira)) break;
        c.col = primeira; c._ordem = ++e.seq; c.sim.inicio = e.dia - 1;
      }
    }
    // 2) cada coluna trabalha até a sua capacidade (um dia de trabalho por cartão)
    for (const col of trab) {
      const cap = num(e.colunas.find(x => x.id === col).capacidade, 1);
      naColuna(e, col).filter(c => c.sim.resta[col] > 0).sort(prioridade).slice(0, cap).forEach(c => { c.sim.resta[col]--; });
    }
    // 3) o que ficou pronto anda para a próxima coluna, de trás para a frente (puxar: abre vaga antes de pedir)
    for (let k = trab.length - 1; k >= 0; k--) {
      const col = trab[k], prox = k + 1 < trab.length ? trab[k + 1] : fim;
      for (const c of naColuna(e, col).filter(x => x.sim.resta[col] <= 0).sort(prioridade)) {
        if (prox !== fim && !vaga(e, prox)) break;
        c.col = prox; c._ordem = ++e.seq;
        if (prox === fim) c.sim.entrega = e.dia;
      }
    }
    e.historico.push({ dia: e.dia, wip: e.cartoes.filter(c => trab.includes(c.col)).length,
      cols: Object.fromEntries(e.colunas.map(col => [col.id, naColuna(e, col.id).length])) });
  },
  aplicar(e, a) {
    e.msg = null;
    const cartao = id => e.cartoes.find(c => c.id === id);
    switch (a.a) {
      case 'mover': {
        const c = cartao(a.id); if (!c || !e.colunas.some(x => x.id === a.col) || c.col === a.col) break;
        if (!vaga(e, a.col)) { e.msg = 'limiteCheio'; break; }
        c.col = a.col; c._ordem = ++e.seq;
        if (e.modo === 'kanban' && c.sim) { // mover à mão no Kanban: quem sai da fila começa agora
          if (a.col !== e.colunas[0].id && c.sim.inicio == null) c.sim.inicio = e.dia;
          if (a.col === e.colunas.at(-1).id && c.sim.entrega == null && !c.sim.antes) c.sim.entrega = e.dia;
        }
        break;
      }
      case 'limite': { const col = e.colunas.find(x => x.id === a.col); if (!col) break; if (a.n > 0) col.limite = a.n; else delete col.limite; break; }
      case 'passarDia': if (e.modo !== 'kanban') break; QUADRO.passarDia(e); break;
      case 'passarDias': if (e.modo !== 'kanban') break; for (let i = 0; i < Math.max(1, Math.min(60, a.n || 1)); i++) QUADRO.passarDia(e); break;
      case 'reiniciarSim':
        if (e.inicioSim) { e.cartoes = copia(e.inicioSim); }
        e.inicioSim = null; e.dia = 0; e.historico = []; QUADRO.prepararSim(e); break;
      case 'marcar': { const c = cartao(a.id); if (c) c[a.k] = a.v; break; }
      case 'verImpacto': if (e.mudancas.some(m => m.id === a.id)) e.vistos[a.id] = true; break;
      case 'decidir': if (!e.mudancas.some(m => m.id === a.id)) break; e.decisoes[a.id] = a.v; e.viuAntes[a.id] = !!e.vistos[a.id]; break;
      default: throw new Error(`quadro: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    em: (e, id, col) => e.cartoes.find(c => c.id === id)?.col === col,
    todosEm: (e, mapa) => Object.entries(mapa).every(([id, col]) => e.cartoes.find(c => c.id === id)?.col === col),
    limiteAte: (e, col, n) => { const c = e.colunas.find(x => x.id === col); return !!c?.limite && c.limite <= n; },
    semLimite: (e, col) => !e.colunas.find(x => x.id === col)?.limite,
    vazaoMin: (e, x) => e.dia > 0 && kanbanMetricas(e).vazao >= x - 1e-9,
    leadMax: (e, x) => { const m = kanbanMetricas(e); return m.lead != null && m.lead <= x + 1e-9; },
    cicloMax: (e, x) => { const m = kanbanMetricas(e); return m.ciclo != null && m.ciclo <= x + 1e-9; },
    idadeMax: (e, x) => e.dia > 0 && kanbanMetricas(e).idadeMax <= x,
    wipMax: (e, x) => kanbanMetricas(e).wipMax <= x,
    diasMin: (e, n) => e.dia >= n,
    entreguesMin: (e, n) => kanbanMetricas(e).entregues >= n,
    decidiu: (e, id, v) => e.decisoes[id] === v,
    viuImpacto: (e, id) => !!e.vistos[id],
    decidiuDepoisDeVer: (e, id) => !!e.decisoes[id] && !!e.viuAntes[id],
    marcado: (e, id, k, v) => e.cartoes.find(c => c.id === id)?.[k] === v,
  },
};

// ======================================================================= eap
export const pert = ({ o, m, p }) => (o + 4 * m + p) / 6;
export const desvioPert = ({ o, p }) => (p - o) / 6;
export const triangular = ({ o, m, p }) => (o + m + p) / 3;
export function eapTotais(e) {
  const est = Object.entries(e.estimativas).filter(([, v]) => v && [v.o, v.m, v.p].every(x => typeof x === 'number'));
  const total = soma(est.map(([, v]) => pert(v)));
  const desvio = Math.sqrt(soma(est.map(([, v]) => desvioPert(v) ** 2)));
  return { n: est.length, total, desvio };
}
const EAP = {
  criar(c) {
    const nos = {};
    for (const n of c.nos || []) nos[n.id] = n.pai;
    return { raiz: copia(c.raiz || { id: 'raiz', nome: '' }), pecas: copia(c.pecas || []), nos, estimar: c.estimar || [], dados: copia(c.dados || {}),
      estimativas: {}, reservasLig: !!c.reservas, reservas: {}, log: [], msg: null };
  },
  // a peça está na árvore e o caminho dela chega na raiz
  naArvore(e, id) { let x = id, n = 0; while (x !== e.raiz.id) { if (!(x in e.nos) || n++ > 99) return false; x = e.nos[x]; } return true; },
  filhos(e, pai) { return e.pecas.filter(p => e.nos[p.id] === pai); },
  aplicar(e, a) {
    e.msg = null;
    switch (a.a) {
      case 'colocar': {
        if (!e.pecas.some(p => p.id === a.id)) break;
        if (a.pai !== e.raiz.id && !EAP.naArvore(e, a.pai)) { e.msg = 'paiFora'; break; }
        // não dá para pendurar uma peça embaixo dela mesma (ou de um filho dela)
        let x = a.pai; while (x && x !== e.raiz.id) { if (x === a.id) { e.msg = 'dentroDeSi'; return e; } x = e.nos[x]; }
        e.nos[a.id] = a.pai; break;
      }
      case 'tirar': { const ir = id => { delete e.nos[id]; EAP.filhos(e, id).forEach(f => ir(f.id)); }; ir(a.id); break; }
      case 'estimar': {
        const v = { o: +a.o, m: +a.m, p: +a.p };
        if (![v.o, v.m, v.p].every(n => isFinite(n) && n >= 0) || !(v.o <= v.m && v.m <= v.p)) { e.msg = 'estimativaInvalida'; break; }
        e.estimativas[a.id] = v; break;
      }
      case 'reserva': if (!['contingencia', 'gerencial'].includes(a.tipo)) break; e.reservas[a.tipo] = Math.max(0, +a.v || 0); break;
      default: throw new Error(`eap: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    pai: (e, id, pai) => e.nos[id] === pai && EAP.naArvore(e, id),
    fora: (e, id) => !EAP.naArvore(e, id),
    arvoreCerta: e => e.pecas.every(p => (p.pai_certo ? e.nos[p.id] === p.pai_certo && EAP.naArvore(e, p.id) : !EAP.naArvore(e, p.id))),
    semTipo: (e, tipo) => !e.pecas.some(p => p.tipo === tipo && EAP.naArvore(e, p.id)),
    estimou: (e, id) => !!e.estimativas[id],
    estimativa: (e, id, q) => { const v = e.estimativas[id]; return !!v && ['o', 'm', 'p'].every(k => q[k] == null || perto(v[k], q[k])); },
    pertTotalEntre: (e, a, b) => { const t = eapTotais(e); return t.n > 0 && t.total >= a - 1e-9 && t.total <= b + 1e-9; },
    reservaEntre: (e, tipo, a, b) => { const v = e.reservas[tipo]; return v != null && v >= a && v <= b; },
  },
};

// ======================================================================= rede (CPM)
// tarefas = [{id, dur}], deps = [{de, para, tipo, def}]. Devolve início/fim cedo e tarde, folgas, críticas e fim.
export function cpm(tarefas, deps) {
  const ids = tarefas.map(t => t.id), dur = Object.fromEntries(tarefas.map(t => [t.id, num(t.dur)]));
  const ds = deps.filter(d => ids.includes(d.de) && ids.includes(d.para)).map(d => ({ ...d, tipo: d.tipo || 'TI', def: num(d.def) }));
  // ordem topológica (Kahn); se sobrar alguém, há um ciclo
  const grau = Object.fromEntries(ids.map(i => [i, 0])); ds.forEach(d => { grau[d.para]++; });
  const fila = ids.filter(i => !grau[i]), ordem = [];
  while (fila.length) { const i = fila.shift(); ordem.push(i); ds.filter(d => d.de === i).forEach(d => { if (!--grau[d.para]) fila.push(d.para); }); }
  if (ordem.length < ids.length) return { ciclo: true };
  const ES = {}, EF = {};
  for (const i of ordem) {
    let es = 0;
    for (const d of ds.filter(x => x.para === i)) {
      const a = d.de;
      es = Math.max(es, d.tipo === 'TI' ? EF[a] + d.def : d.tipo === 'II' ? ES[a] + d.def : d.tipo === 'TT' ? EF[a] + d.def - dur[i] : ES[a] + d.def - dur[i]);
    }
    ES[i] = es; EF[i] = es + dur[i];
  }
  const fim = ids.length ? Math.max(...ids.map(i => EF[i])) : 0;
  const LS = {}, LF = {};
  for (const i of [...ordem].reverse()) {
    let lf = fim;
    for (const d of ds.filter(x => x.de === i)) {
      const b = d.para;
      lf = Math.min(lf, d.tipo === 'TI' ? LS[b] - d.def : d.tipo === 'II' ? LS[b] - d.def + dur[i] : d.tipo === 'TT' ? LF[b] - d.def : LF[b] - d.def + dur[i]);
    }
    LF[i] = lf; LS[i] = lf - dur[i];
  }
  const TF = {}, FF = {};
  for (const i of ids) {
    TF[i] = LS[i] - ES[i];
    const suc = ds.filter(x => x.de === i);
    FF[i] = suc.length ? Math.min(...suc.map(d => { const b = d.para; return d.tipo === 'TI' ? ES[b] - d.def - EF[i] : d.tipo === 'II' ? ES[b] - d.def - ES[i] : d.tipo === 'TT' ? EF[b] - d.def - EF[i] : EF[b] - d.def - ES[i]; })) : fim - EF[i];
    FF[i] = Math.max(0, FF[i]);
  }
  const minTF = ids.length ? Math.min(...ids.map(i => TF[i])) : 0;
  const criticas = ids.filter(i => perto(TF[i], minTF));
  return { ES, EF, LS, LF, TF, FF, fim, criticas, ordem };
}

const REDE = {
  criar(c) {
    const tarefas = copia(c.tarefas || []);
    return { unidade: c.unidade || 'dias', tarefas, deps: copia(c.deps || []).map(d => ({ tipo: 'TI', def: 0, ...d })), depsCertas: c.deps_certas ? copia(c.deps_certas) : null,
      prazo: c.prazo, multa: num(c.multa_dia), indireto: num(c.indireto_dia), indiretoPorDuracao: !!c.indireto_por_duracao, orcamento: c.orcamento, custoBase: num(c.custo_base),
      opcoes: copia(c.opcoes || []), eventos: copia(c.eventos || []), mudancas: copia(c.mudancas_registro || []),
      compressao: {}, compLog: [], aplicadas: [], ocorridos: [], marcadas: {}, registros: [], log: [], msg: null };
  },
  // a rede "de verdade" agora: eventos, opções e compressões por cima do cenário (assim desfazer é só tirar da lista)
  efetiva(e) {
    const dur = Object.fromEntries(e.tarefas.map(t => [t.id, t.dur]));
    const tiradas = new Set();
    for (const id of e.ocorridos) Object.assign(dur, e.eventos.find(x => x.id === id)?.dur || {});
    let deps = e.deps.map(d => ({ ...d }));
    for (const id of e.aplicadas) {
      const ef = e.opcoes.find(o => o.id === id)?.efeito || {};
      Object.assign(dur, ef.dur || {});
      for (const nd of ef.deps || []) { deps = deps.filter(d => !(d.de === nd.de && d.para === nd.para)); deps.push({ tipo: 'TI', def: 0, ...nd }); }
      (ef.tira || []).forEach(t => tiradas.add(t));
    }
    for (const [id, dias] of Object.entries(e.compressao)) if (dur[id] != null) dur[id] = Math.max(0, dur[id] - dias);
    tiradas.forEach(t => { dur[t] = 0; }); // tarefa cortada vira um marco de duração zero (a rede continua ligada)
    const tarefas = e.tarefas.map(t => ({ ...t, dur: dur[t.id], tirada: tiradas.has(t.id) }));
    return { tarefas, deps };
  },
  maxCompressao(e, id) { const t = e.tarefas.find(x => x.id === id); return t?.comprimir ? Math.max(0, t.dur - num(t.comprimir.min, t.dur)) : 0; },
  calc(e) {
    const { tarefas, deps } = REDE.efetiva(e);
    const r = cpm(tarefas, deps);
    if (r.ciclo) return { ciclo: true, tarefas, deps };
    const atraso = e.prazo != null ? Math.max(0, r.fim - e.prazo) : 0;
    const custoComp = soma(Object.entries(e.compressao).map(([id, d]) => d * num(e.tarefas.find(t => t.id === id)?.comprimir?.custoDia)));
    const custoOpc = soma(e.aplicadas.map(id => num(e.opcoes.find(o => o.id === id)?.custo)));
    const custoAtraso = e.multa * atraso + (e.indiretoPorDuracao ? 0 : e.indireto * atraso);
    const custoIndireto = e.indiretoPorDuracao ? e.indireto * r.fim : 0;
    const custo = e.custoBase + custoComp + custoOpc + custoAtraso + custoIndireto;
    return { ...r, tarefas, deps, atraso, custoComp, custoOpc, custoAtraso, custoIndireto, custo };
  },
  aplicar(e, a) {
    e.msg = null;
    const existe = id => e.tarefas.some(t => t.id === id);
    switch (a.a) {
      case 'ligar': {
        if (!existe(a.de) || !existe(a.para) || a.de === a.para) { e.msg = 'ligacaoInvalida'; break; }
        const antes = e.deps;
        e.deps = e.deps.filter(d => !(d.de === a.de && d.para === a.para)).concat({ de: a.de, para: a.para, tipo: a.tipo || 'TI', def: num(+a.def) });
        if (REDE.calc(e).ciclo) { e.deps = antes; e.msg = 'ciclo'; }
        break;
      }
      case 'desligar': e.deps = e.deps.filter(d => !(d.de === a.de && d.para === a.para)); break;
      case 'comprimir': {
        const max = REDE.maxCompressao(e, a.id);
        if (!max) { e.msg = 'naoComprime'; break; }
        const critica = REDE.calc(e).criticas?.includes(a.id) || false;
        const novo = Math.min(max, num(e.compressao[a.id]) + Math.max(1, num(+a.dias, 1)));
        if (novo === num(e.compressao[a.id])) { e.msg = 'noMinimo'; break; }
        e.compressao[a.id] = novo; e.compLog.push({ id: a.id, critica }); break;
      }
      case 'descomprimir': delete e.compressao[a.id]; e.compLog = e.compLog.filter(x => x.id !== a.id); break;
      case 'paralelizar': {
        const d = e.deps.find(x => x.de === a.de && x.para === a.para);
        if (!d) { e.msg = 'semLigacao'; break; }
        d.tipo = 'II'; d.def = num(+a.def); break;
      }
      case 'aplicarOpcao': if (e.opcoes.some(o => o.id === a.id) && !e.aplicadas.includes(a.id)) e.aplicadas.push(a.id); break;
      case 'desfazerOpcao': e.aplicadas = e.aplicadas.filter(x => x !== a.id); break;
      case 'evento': if (e.eventos.some(x => x.id === a.id) && !e.ocorridos.includes(a.id)) e.ocorridos.push(a.id); break;
      case 'marcarCritica': if (a.v) e.marcadas[a.id] = true; else delete e.marcadas[a.id]; break;
      case 'registrarMudanca': if (e.mudancas.some(m => m.id === a.id) && !e.registros.includes(a.id)) e.registros.push(a.id); break;
      default: throw new Error(`rede: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    ligado: (e, de, para, tipo) => e.deps.some(d => d.de === de && d.para === para && (tipo == null || d.tipo === tipo)),
    depsCertas: e => {
      if (!e.depsCertas) return false;
      const chave = d => `${d.de}>${d.para}:${d.tipo || 'TI'}:${num(d.def)}`;
      return mesmoConjunto(e.deps.map(chave), e.depsCertas.map(chave));
    },
    fimAte: (e, n) => { const r = REDE.calc(e); return !r.ciclo && r.fim <= n; },
    custoAte: (e, v) => { const r = REDE.calc(e); return !r.ciclo && r.custo <= v; },
    marcouCriticas: e => { const r = REDE.calc(e); return !r.ciclo && mesmoConjunto(Object.keys(e.marcadas), r.criticas); },
    opcao: (e, id) => e.aplicadas.includes(id),
    comprimiu: (e, id) => num(e.compressao[id]) > 0,
    comprimiuSoCriticas: e => e.compLog.length > 0 && e.compLog.every(x => x.critica),
    registrou: (e, id) => e.registros.includes(id),
    registrouCerta: e => e.registros.length > 0 && e.registros.every(id => e.mudancas.find(m => m.id === id)?.certo),
  },
};

// ======================================================================= recursos
const RECURSOS = {
  criar(c) {
    const tarefas = copia(c.tarefas || []);
    // sem início dado, cada tarefa começa no primeiro dia depois das predecessoras (dias contados a partir de 1)
    const fimDe = {};
    const ini = t => { if (fimDe[t.id] != null) return fimDe[t.id]; const p = (t.preds || []).map(id => tarefas.find(x => x.id === id)).filter(Boolean);
      if (t.inicio == null) t.inicio = p.length ? Math.max(...p.map(x => ini(x))) + 1 : 1; fimDe[t.id] = t.inicio + t.dur - 1; return fimDe[t.id]; };
    tarefas.forEach(ini);
    return { unidade: c.unidade || 'dias', dias: c.dias || Math.max(10, ...tarefas.map(t => t.inicio + t.dur - 1)), prazo: c.prazo, foco: c.foco ?? 1,
      pessoas: copia(c.pessoas || []), tarefas, log: [], msg: null };
  },
  calc(e) {
    const fimT = t => t.inicio + t.dur - 1;
    const fim = e.tarefas.length ? Math.max(...e.tarefas.map(fimT)) : 0;
    const carga = {}, sobre = {};
    for (const p of e.pessoas) {
      carga[p.id] = Array.from({ length: Math.max(e.dias, fim) + 1 }, () => 0);
      sobre[p.id] = [];
    }
    for (const t of e.tarefas) if (t.pessoa && carga[t.pessoa]) for (let d = t.inicio; d <= fimT(t); d++) carga[t.pessoa][d] += t.horas_dia;
    for (const p of e.pessoas) {
      const util = p.cap * e.foco;
      carga[p.id].forEach((h, d) => { if (d > 0 && (h > util + 1e-9 || (h > 0 && (p.ausente || []).includes(d)))) sobre[p.id].push(d); });
    }
    // folga livre de cada tarefa: quantos dias ela pode andar sem empurrar a sucessora nem o fim
    const folga = {};
    for (const t of e.tarefas) {
      const suc = e.tarefas.filter(x => (x.preds || []).includes(t.id));
      folga[t.id] = Math.max(0, (suc.length ? Math.min(...suc.map(x => x.inicio)) - 1 : Math.max(fim, num(e.prazo, fim))) - fimT(t));
    }
    const utilizacao = {};
    for (const p of e.pessoas) {
      const diasUteis = Array.from({ length: fim }, (_, i) => i + 1).filter(d => !(p.ausente || []).includes(d)).length;
      const cap = p.cap * e.foco * diasUteis;
      utilizacao[p.id] = cap ? soma(carga[p.id]) / cap : 0;
    }
    return { fim, carga, sobre, folga, utilizacao };
  },
  aplicar(e, a) {
    e.msg = null;
    const t = e.tarefas.find(x => x.id === a.tarefa);
    switch (a.a) {
      case 'atribuir': if (t && e.pessoas.some(p => p.id === a.pessoa)) t.pessoa = a.pessoa; break;
      case 'mover': if (t) t.inicio = Math.max(1, Math.min(Math.max(e.dias, 1) - t.dur + 1, Math.round(+a.inicio || 1))); break;
      case 'soltar': if (t) delete t.pessoa; break;
      default: throw new Error(`recursos: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    semSobrecarga: e => Object.values(RECURSOS.calc(e).sobre).every(l => !l.length),
    fimAte: (e, n) => RECURSOS.calc(e).fim <= n,
    habilidadesOk: e => e.tarefas.every(t => !t.pessoa || (e.pessoas.find(p => p.id === t.pessoa)?.habilidades || []).includes(t.hab)),
    atribuido: (e, t, p) => e.tarefas.find(x => x.id === t)?.pessoa === p,
    predsOk: e => e.tarefas.every(t => (t.preds || []).every(id => { const p = e.tarefas.find(x => x.id === id); return !p || t.inicio >= p.inicio + p.dur; })),
    todasAtribuidas: e => e.tarefas.every(t => !!t.pessoa),
    maxTarefas: (e, p, n) => e.tarefas.filter(t => t.pessoa === p).length <= n,
    utilizacaoAte: (e, p, x) => RECURSOS.calc(e).utilizacao[p] <= x + 1e-9,
  },
};

// ======================================================================= riscos
// probabilidade 0-1 em faixas de 1 a 5; zona pela regra do contrato (impacto catastrófico nunca cai em baixa)
export const faixaProb = pr => (pr <= 0.1 ? 1 : pr <= 0.3 ? 2 : pr <= 0.5 ? 3 : pr <= 0.7 ? 4 : 5);
export function zonaRisco(p, i, zonas) {
  if (p == null || i == null) return null;
  if (zonas) for (const [z, casas] of Object.entries(zonas)) if (casas.some(([a, b]) => a === p && b === i)) return z;
  if (p * i >= 15 || (i === 5 && p >= 2)) return 'alta';
  if (p * i >= 6 || (i === 5 && p === 1)) return 'media';
  return 'baixa';
}
export const RESPOSTAS = { risco: ['evitar', 'mitigar', 'transferir', 'escalar', 'aceitar'], oportunidade: ['explorar', 'melhorar', 'compartilhar', 'escalar', 'aceitar'], problema: ['resolver'] };
const RISCOS = {
  criar(c) {
    const itens = copia(c.itens || []).map(x => ({ ...x, tipo: x.tipo ?? (x.tipo_certo ? null : 'risco'), p: x.p ?? null, i: x.i ?? null, resposta: x.resposta ?? null, dono: x.dono ?? null, gatilho: x.gatilho ?? '' }));
    return { escala: c.escala || 5, zonas: c.zonas || null, orcamento: c.orcamento, itens, reserva: null, donos: c.donos || null, log: [], msg: null };
  },
  tipoDe: x => x.tipo || x.tipo_certo || 'risco',
  pEf: x => x.p ?? (typeof x.prob === 'number' ? faixaProb(x.prob) : null),
  // valor esperado do item (com a resposta aplicada, se houver): negativo para ameaça, positivo para oportunidade
  vme(x, comResposta = true) {
    if (typeof x.prob !== 'number' || typeof x.valor !== 'number') return null;
    const ef = comResposta && x.resposta ? x.efeito?.[x.resposta] || {} : {};
    const pr = ef.prob ?? x.prob, v = Math.abs(ef.valor ?? x.valor);
    const sinal = RISCOS.tipoDe(x) === 'oportunidade' ? 1 : -1;
    return sinal * pr * v;
  },
  custoResp: x => (x.resposta ? num(x.custos?.[x.resposta]) : 0),
  calc(e) {
    const ameacas = e.itens.filter(x => RISCOS.tipoDe(x) === 'risco');
    const vmeResidual = soma(ameacas.map(x => num(RISCOS.vme(x))));
    const vmeInicial = soma(ameacas.map(x => num(RISCOS.vme(x, false))));
    const custoRespostas = soma(e.itens.map(RISCOS.custoResp));
    return { vmeResidual, vmeInicial, custoRespostas, exposicao: Math.abs(vmeResidual) + custoRespostas,
      oportunidades: soma(e.itens.filter(x => RISCOS.tipoDe(x) === 'oportunidade').map(x => num(RISCOS.vme(x)))) };
  },
  aplicar(e, a) {
    e.msg = null;
    const x = e.itens.find(i => i.id === a.id);
    switch (a.a) {
      case 'classificar': if (x) { x.tipo = a.tipo; if (x.resposta && !RESPOSTAS[a.tipo]?.includes(x.resposta)) x.resposta = null; } break;
      case 'avaliar': if (x) { x.p = Math.max(1, Math.min(e.escala, Math.round(+a.p))); x.i = Math.max(1, Math.min(e.escala, Math.round(+a.i))); } break;
      case 'responder': {
        if (!x) break;
        const ok = RESPOSTAS[RISCOS.tipoDe(x)] || [];
        if (a.r && !ok.includes(a.r)) { e.msg = 'respostaNaoCabe'; break; }
        x.resposta = a.r || null; break;
      }
      case 'dono': if (x) x.dono = a.quem || null; break;
      case 'gatilho': if (x) x.gatilho = String(a.v || ''); break;
      case 'reserva': e.reserva = Math.max(0, +a.v || 0); break;
      default: throw new Error(`riscos: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    classificouCerto: e => e.itens.every(x => !x.tipo_certo || x.tipo === x.tipo_certo),
    avaliouCerto: e => e.itens.every(x => (x.p_certo == null || (x.p != null && Math.abs(x.p - x.p_certo) <= 1)) && (x.i_certo == null || (x.i != null && Math.abs(x.i - x.i_certo) <= 1))),
    zona: (e, id, z) => { const x = e.itens.find(i => i.id === id); return !!x && zonaRisco(RISCOS.pEf(x), x.i, e.zonas) === z; },
    resposta: (e, id, r) => e.itens.find(i => i.id === id)?.resposta === r,
    respostasOk: e => e.itens.every(x => !x.respostas_ok || x.respostas_ok.includes(x.resposta)),
    dentroOrcamento: e => e.orcamento == null || RISCOS.calc(e).custoRespostas <= e.orcamento,
    reservaEntre: (e, a, b) => e.reserva != null && e.reserva >= a && e.reserva <= b,
    todosComDono: e => e.itens.every(x => !!x.dono),
    exposicaoAte: (e, v) => RISCOS.calc(e).exposicao <= v + 1e-9,
  },
};

// ======================================================================= processo
const PROCESSO = {
  criar(c) {
    return { unidade: c.unidade || 'min', piscinas: copia(c.piscinas || []), raias: copia(c.raias || []), etapas: copia(c.etapas || []),
      ordem: copia(c.ordem || (c.etapas || []).map(x => x.id)), ordemCerta: c.ordem_certa || null, podeRemover: c.pode_remover || [], podeJuntar: c.pode_juntar || [],
      podeParalelo: c.pode_paralelo || [], loteCfg: c.lote ? copia(c.lote) : null, lote: c.lote?.n ?? 1, demanda: c.demanda,
      removidas: [], juntadas: [], paralelos: [], classes: {}, log: [], msg: null };
  },
  par: (lista, a, b) => lista.some(([x, y]) => (x === a && y === b) || (x === b && y === a)),
  etapa: (e, id) => e.etapas.find(x => x.id === id),
  // espera da etapa: com estoque e demanda, estoque ÷ demanda (Lei de Little); senão, a informada
  espera(e, x) { return x.estoque != null && e.demanda ? x.estoque / e.demanda : num(x.espera); },
  ativas(e) { return e.ordem.filter(id => !e.removidas.includes(id) && !e.juntadas.some(([, b]) => b === id)).map(id => PROCESSO.etapa(e, id)).filter(Boolean); },
  calc(e) {
    const ativas = PROCESSO.ativas(e);
    const extra = id => { const j = e.juntadas.filter(([a]) => a === id).map(([, b]) => PROCESSO.etapa(e, b)); return j; };
    // cada etapa ativa com as que foram juntadas nela: tempos somados, uma espera só (a passagem sumiu)
    const blocos = ativas.map(x => { const j = extra(x.id); return { id: x.id, raia: x.raia, tp: num(x.tp) + soma(j.map(y => num(y.tp))), espera: PROCESSO.espera(e, x),
      ca: [x, ...j].reduce((m, y) => m * (y.ca ?? 1), 1), valorTp: [x, ...j].filter(y => (y.tipo_certo ?? 'valor') === 'valor' && (y.tipo || 'tarefa') === 'tarefa').reduce((s, y) => s + num(y.tp), 0) }; });
    const por = Object.fromEntries(blocos.map(b => [b.id, b]));
    let lead = 0;
    const contados = new Set();
    for (const b of blocos) {
      if (contados.has(b.id)) continue;
      const par = e.paralelos.find(([x, y]) => x === b.id || y === b.id);
      if (par) { const outro = por[par[0] === b.id ? par[1] : par[0]]; if (outro) { lead += Math.max(b.espera + b.tp, outro.espera + outro.tp); contados.add(outro.id); contados.add(b.id); continue; } }
      lead += b.espera + b.tp; contados.add(b.id);
    }
    // lote: o último pedido do lote espera o lote se formar e o lote inteiro ser processado
    let esperaLote = 0;
    if (e.loteCfg && e.lote > 1) {
      const alvo = e.loteCfg.etapas || blocos.filter(b => (PROCESSO.etapa(e, b.id).tipo || 'tarefa') === 'tarefa').map(b => b.id);
      const tpLote = soma(blocos.filter(b => alvo.includes(b.id)).map(b => b.tp));
      esperaLote = (e.lote - 1) * num(e.loteCfg.intervalo) + (e.lote - 1) * tpLote;
      lead += esperaLote;
    }
    const tp = soma(blocos.map(b => b.tp)), tpValor = soma(blocos.map(b => b.valorTp));
    const espera = lead - tp;
    let passagens = 0;
    for (let k = 1; k < blocos.length; k++) if (blocos[k].raia !== blocos[k - 1].raia) passagens++;
    const ca = blocos.reduce((m, b) => m * b.ca, 1);
    return { lead, tp, tpValor, espera, esperaLote, eficiencia: lead ? tpValor / lead : 0, passagens, ca, retrabalho: 1 - ca, blocos };
  },
  aplicar(e, a) {
    e.msg = null;
    switch (a.a) {
      case 'ordenar': {
        const ids = (a.ordem || []).filter(id => PROCESSO.etapa(e, id));
        const resto = e.ordem.filter(id => !ids.includes(id));
        e.ordem = [...ids, ...resto]; break;
      }
      case 'classificar': if (PROCESSO.etapa(e, a.id)) e.classes[a.id] = a.tipo; break;
      case 'remover': if (!e.podeRemover.includes(a.id)) { e.msg = 'naoRemove'; break; } if (!e.removidas.includes(a.id)) e.removidas.push(a.id); break;
      case 'restaurar': e.removidas = e.removidas.filter(x => x !== a.id); e.juntadas = e.juntadas.filter(([x, y]) => x !== a.id && y !== a.id); e.paralelos = e.paralelos.filter(([x, y]) => x !== a.id && y !== a.id); break;
      case 'juntar': {
        if (!PROCESSO.par(e.podeJuntar, a.x, a.b)) { e.msg = 'naoJunta'; break; }
        if (!e.juntadas.some(([x, y]) => (x === a.x && y === a.b) || (x === a.b && y === a.x))) e.juntadas.push([a.x, a.b]);
        break;
      }
      case 'paralelo': {
        if (!PROCESSO.par(e.podeParalelo, a.x, a.b)) { e.msg = 'naoParalelo'; break; }
        if (!PROCESSO.par(e.paralelos, a.x, a.b)) e.paralelos.push([a.x, a.b]); break;
      }
      case 'lote': { const max = e.loteCfg?.max ?? 50; e.lote = Math.max(1, Math.min(max, Math.round(+a.n || 1))); break; }
      case 'mudarRaia': { const x = PROCESSO.etapa(e, a.id); if (x && e.raias.some(r => r.id === a.raia)) x.raia = a.raia; break; }
      default: throw new Error(`processo: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    ordemCerta: e => { if (!e.ordemCerta) return false; const ativas = PROCESSO.ativas(e).map(x => x.id); const certa = e.ordemCerta.filter(id => ativas.includes(id)); return certa.length === ativas.length && certa.every((id, k) => id === ativas[k]); },
    classificouCerto: e => e.etapas.every(x => !x.tipo_certo || e.classes[x.id] === x.tipo_certo),
    leadAte: (e, x) => PROCESSO.calc(e).lead <= x + 1e-9,
    eficienciaMin: (e, x) => PROCESSO.calc(e).eficiencia >= x - 1e-9,
    passagensAte: (e, n) => PROCESSO.calc(e).passagens <= n,
    removido: (e, id) => e.removidas.includes(id),
    presente: (e, id) => !e.removidas.includes(id),
    loteAte: (e, n) => e.lote <= n,
    caMin: (e, x) => PROCESSO.calc(e).ca >= x - 1e-9,
  },
};
// ======================================================================= controle
export const D2 = 2.66, D4 = 3.267;
// gráfico de valores individuais: limites pela média e pela amplitude móvel média da base, sem os pontos marcados
export function xmr(pontos, { base, especiais = [], naoNegativo = false } = {}) {
  const [ini, fim] = base || [1, pontos.length];
  const dentro = i => i + 1 >= ini && i + 1 <= fim && !especiais.includes(i + 1);
  const usados = pontos.map((v, i) => [v, i]).filter(([, i]) => dentro(i));
  const centro = media(usados.map(([v]) => v));
  const am = [];
  for (let i = 1; i < pontos.length; i++) if (dentro(i) && dentro(i - 1)) am.push(Math.abs(pontos[i] - pontos[i - 1]));
  const amMedia = media(am);
  let lic = centro - D2 * amMedia;
  if (naoNegativo) lic = Math.max(0, lic);
  return { centro, amMedia, lsc: centro + D2 * amMedia, lic, lscAm: D4 * amMedia, amplitudes: pontos.map((v, i) => (i ? Math.abs(v - pontos[i - 1]) : null)) };
}
// gráficos por atributo: taxa por unidade (u) ou proporção (p); limites mudam com o volume de cada ponto
export function atributo(tipo, pontos, volumes, { base, especiais = [] } = {}) {
  const [ini, fim] = base || [1, pontos.length];
  const idx = pontos.map((_, i) => i).filter(i => i + 1 >= ini && i + 1 <= fim && !especiais.includes(i + 1));
  const centro = soma(idx.map(i => pontos[i])) / soma(idx.map(i => volumes[i]));
  const taxas = pontos.map((v, i) => v / volumes[i]);
  const lim = volumes.map(n => (tipo === 'p' ? 3 * Math.sqrt(centro * (1 - centro) / n) : 3 * Math.sqrt(centro / n)));
  return { centro, taxas, lsc: lim.map(l => (tipo === 'p' ? Math.min(1, centro + l) : centro + l)), lic: lim.map(l => Math.max(0, centro - l)) };
}
// regras de causa especial (Western Electric): fora dos limites, 8 do mesmo lado, 6 subindo ou descendo
export function regras(valores, centro, lsc, lic) {
  const L = i => (Array.isArray(lsc) ? lsc[i] : lsc), I = i => (Array.isArray(lic) ? lic[i] : lic);
  const sinais = [];
  valores.forEach((v, i) => { if (v > L(i) + 1e-9 || v < I(i) - 1e-9) sinais.push({ regra: 'fora', i: i + 1, pontos: [i + 1] }); });
  for (let i = 0; i + 8 <= valores.length; i++) {
    const s = valores.slice(i, i + 8);
    if (s.every(v => v > centro) || s.every(v => v < centro)) sinais.push({ regra: 'lado', i: i + 8, pontos: s.map((_, k) => i + k + 1) });
  }
  for (let i = 0; i + 6 <= valores.length; i++) {
    const s = valores.slice(i, i + 6);
    const sobe = s.every((v, k) => !k || v > s[k - 1]), desce = s.every((v, k) => !k || v < s[k - 1]);
    if (sobe || desce) sinais.push({ regra: sobe ? 'sobe' : 'desce', i: i + 6, pontos: s.map((_, k) => i + k + 1) });
  }
  return sinais;
}
const CONTROLE = {
  criar(c) {
    return { unidade: c.unidade, tipo: c.tipo_grafico || 'i', pontos: copia(c.pontos || []), volumes: copia(c.volumes || []), rotulos: copia(c.rotulos || []),
      base: c.base ? copia(c.base) : [1, (c.pontos || []).length], espec: c.espec || null, naoNegativo: !!c.nao_negativo, especiais: c.especiais || null,
      por: c.por || 1, pareto: copia(c.pareto || []), paretoPor: c.pareto_por || 'n', ordemPareto: (c.pareto || []).map(x => x.id), vitaisCertos: c.vitais || null,
      vitais: [], marcados: [], calculado: false, decisao: null, ajustou: false, log: [], msg: null };
  },
  calc(e) {
    if (e.tipo === 'i') {
      const r = xmr(e.pontos, { base: e.base, especiais: e.marcados, naoNegativo: e.naoNegativo });
      return { ...r, valores: e.pontos, sinais: regras(e.pontos, r.centro, r.lsc, r.lic) };
    }
    const r = atributo(e.tipo, e.pontos, e.volumes, { base: e.base, especiais: e.marcados });
    return { ...r, valores: r.taxas, sinais: regras(r.taxas, r.centro, r.lsc, r.lic) };
  },
  pesoPareto: (e, x) => (e.paretoPor === 'custo' ? num(x.custo) * (x.n ?? 1) : num(x.n)),
  aplicar(e, a) {
    e.msg = null;
    switch (a.a) {
      case 'base': { const n = e.pontos.length; const ini = Math.max(1, Math.min(n, Math.round(+a.ini))), fim = Math.max(1, Math.min(n, Math.round(+a.fim)));
        if (fim - ini < 1) { e.msg = 'basePequena'; break; } e.base = [ini, fim]; break; }
      case 'calcular': e.calculado = true; break;
      case 'marcar': { const i = Math.round(+a.i); if (i < 1 || i > e.pontos.length) break; e.marcados = e.marcados.filter(x => x !== i); if (a.v) e.marcados.push(i); e.marcados.sort((x, y) => x - y); break; }
      case 'decidir': e.decisao = a.v; if (a.v === 'ajustar') e.ajustou = true; break;
      case 'ordenarPareto': { const ids = (a.ordem || []).filter(id => e.pareto.some(x => x.id === id)); e.ordemPareto = [...ids, ...e.ordemPareto.filter(id => !ids.includes(id))]; break; }
      case 'vital': e.vitais = e.vitais.filter(x => x !== a.id); if (a.v) e.vitais.push(a.id); break;
      default: throw new Error(`controle: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    calculou: e => e.calculado,
    baseEntre: (e, ini, fim) => e.base[0] === ini && e.base[1] === fim,
    marcouCertas: e => !!e.especiais && mesmoConjunto(e.marcados, e.especiais),
    decidiu: (e, v) => e.decisao === v,
    naoAjustou: e => !e.ajustou,
    paretoOrdenado: e => { const p = e.ordemPareto.map(id => CONTROLE.pesoPareto(e, e.pareto.find(x => x.id === id))); return p.length > 1 && p.every((v, k) => !k || v <= p[k - 1]); },
    vitaisCertos: e => !!e.vitaisCertos && mesmoConjunto(e.vitais, e.vitaisCertos),
  },
};

// ======================================================================= linha (teoria das restrições)
export function linhaCalc(e) {
  const capEf = s => {
    const ms = (e.feitas[s.id] || []).map(m => s.melhorias.find(x => x.id === m)).filter(Boolean);
    const cap = s.cap + soma(ms.map(m => num(m.ganho)));
    const par = ms.reduce((p, m) => (m.paradas != null ? m.paradas : p), num(s.paradas));
    return { cap, paradas: par, ef: cap * (1 - par) };
  };
  const est = e.estacoes.map(s => ({ id: s.id, ...capEf(s) }));
  const menor = est.reduce((m, s) => (!m || s.ef < m.ef ? s : m), null);
  const minCap = menor ? menor.ef : Infinity;
  const liberacao = e.ritmo ?? e.demanda;
  const vazao = Math.min(e.demanda, liberacao, minCap);
  const restricao = e.demanda < minCap - 1e-9 && (e.ritmo == null || e.ritmo >= e.demanda) ? 'mercado' : menor?.id;
  // o que chega ao gargalo: a liberação, limitada por quem vem antes dele
  const k = e.estacoes.findIndex(s => s.id === menor?.id);
  const chegada = Math.min(liberacao, ...est.slice(0, Math.max(0, k)).map(s => s.ef));
  const crescimento = Math.max(0, chegada - minCap);
  const estoque = crescimento * e.horas;
  const custo = soma(e.estacoes.flatMap(s => (e.feitas[s.id] || []).map(m => num(s.melhorias.find(x => x.id === m)?.custo))));
  return { est, gargalo: menor?.id, capGargalo: minCap, vazao, restricao, liberacao, chegada, crescimento, estoque, foraDeRegime: crescimento > 1e-9,
    esperaUltimo: crescimento > 1e-9 && vazao ? estoque / vazao : 0, custo, utilizacao: Object.fromEntries(est.map(s => [s.id, s.ef ? Math.min(1, vazao / s.ef) : 0])) };
}
// hora a hora: cada estação com paradas fica parada naquela hora com a probabilidade dada (sorteio com semente)
export function linhaSimular(e) {
  const c = linhaCalc(e), sorteio = gerador(e.semente);
  const g = e.estacoes.findIndex(s => s.id === c.gargalo);
  const alvo = e.pulmao ? e.pulmao * c.capGargalo : 0;
  const buf = e.estacoes.map((_, k) => (k === g ? alvo : 0)); // estoque na frente de cada estação
  const horas = [];
  let produzido = 0, paradoGargalo = 0, faltou = 0;
  for (let h = 1; h <= e.horas; h++) {
    const base = e.ritmo ?? e.demanda;
    // corda: com pulmão, libera o ritmo mais o que falta para o pulmão voltar ao tamanho combinado
    const emCurso = soma(buf.slice(0, g + 1));
    buf[0] += e.pulmao ? Math.max(0, base + Math.max(0, alvo - emCurso)) : base;
    const parada = [];
    for (let k = 0; k < e.estacoes.length; k++) {
      const s = c.est[k];
      const parou = s.paradas > 0 && sorteio() < s.paradas;
      parada.push(parou);
      const feito = parou ? 0 : Math.min(buf[k], s.cap);
      if (k === g) { if (parou) paradoGargalo++; else if (buf[k] < s.cap - 1e-9) faltou += (s.cap - buf[k]) / s.cap; }
      buf[k] -= feito;
      if (k + 1 < e.estacoes.length) buf[k + 1] += feito; else produzido += feito;
    }
    horas.push({ h, produzido, antesGargalo: buf[g], parada });
  }
  return { produzido, vazao: produzido / e.horas, estoqueFinal: buf[g], paradoGargalo, horasFaltou: faltou, horas };
}
const LINHA = {
  criar(c) {
    return { unidade: c.unidade || 'itens/h', demanda: c.demanda, horas: c.horas || 8, estacoes: copia(c.estacoes || []).map(s => ({ melhorias: [], ...s })), orcamento: c.orcamento,
      ritmo: c.ritmo ?? null, pulmao: c.pulmao ?? 0, semente: c.semente ?? 7, feitas: {}, marcado: null, sim: null, log: [], msg: null };
  },
  aplicar(e, a) {
    e.msg = null;
    switch (a.a) {
      case 'marcarGargalo': e.marcado = a.id; break;
      case 'melhorar': { const s = e.estacoes.find(x => x.id === a.id); if (!s || !s.melhorias.some(m => m.id === a.m)) break; e.feitas[a.id] = [...new Set([...(e.feitas[a.id] || []), a.m])]; e.sim = null; break; }
      case 'desfazer': e.feitas[a.id] = (e.feitas[a.id] || []).filter(m => m !== a.m); e.sim = null; break;
      case 'ritmo': e.ritmo = a.v == null || a.v === '' || +a.v <= 0 ? null : +a.v; e.sim = null; break;
      case 'pulmao': e.pulmao = Math.max(0, +a.n || 0); e.sim = null; break;
      case 'simular': e.sim = linhaSimular(e); break;
      default: throw new Error(`linha: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    marcouGargalo: e => e.marcado != null && e.marcado === linhaCalc(e).restricao,
    vazaoMin: (e, x) => linhaCalc(e).vazao >= x - 1e-9,
    custoAte: (e, v) => linhaCalc(e).custo <= v,
    estoqueAte: (e, n) => linhaCalc(e).estoque <= n + 1e-9,
    ritmoNoGargalo: e => { const c = linhaCalc(e); return e.ritmo != null && Math.abs(e.ritmo - c.capGargalo) <= 0.1 * c.capGargalo + 1e-9; },
    melhorou: (e, id) => (e.feitas[id] || []).length > 0,
    naoMelhorou: (e, id) => !(e.feitas[id] || []).length,
    simulou: e => !!e.sim,
  },
};

// ======================================================================= fila (M/M/c)
// Erlang C: probabilidade de esperar com c atendentes, chegada λ e atendimento μ (por hora cada um)
export function erlangC(c, lambda, mu) {
  const a = lambda / mu, rho = a / c;
  if (rho >= 1) return 1;
  let termo = 1, s = 1; // soma de a^k/k! para k < c
  for (let k = 1; k < c; k++) { termo *= a / k; s += termo; }
  const ultimo = termo * a / c / (1 - rho); // a^c/c! × 1/(1−ρ)
  return ultimo / (s + ultimo);
}
// tudo da fila: λ por hora, atendimento em minutos, c atendentes, alvo em minutos
export function filaMMc({ lambda, atendimentoMin, c, alvoMin }) {
  const mu = 60 / atendimentoMin, rho = lambda / (c * mu);
  if (rho >= 1 - 1e-12) return { mu, rho, estavel: false };
  const C = erlangC(c, lambda, mu);
  const wq = C / (c * mu - lambda); // horas
  const w = wq + 1 / mu;
  const r = { mu, rho, estavel: true, C, wqMin: wq * 60, wMin: w * 60, lq: lambda * wq, l: lambda * w };
  if (alvoMin != null) r.nivel = 1 - C * Math.exp(-(c * mu - lambda) * (alvoMin / 60));
  return r;
}
const FILA = {
  criar(c) {
    return { unidade: c.unidade || 'min', chegadas: c.chegadas_h, atendimento: c.atendimento_min, c: c.atendentes, alvo: c.alvo_min, filas: c.filas || 'unica',
      comparaFilas: !!c.filas, custoAtendente: c.custo_atendente_h, orcamento: c.orcamento_h, max: c.max_atendentes || 10, horas: c.horas || 8, semente: c.semente ?? 11,
      melhorias: copia(c.melhorias || []), aplicadas: [], sim: null, log: [], msg: null };
  },
  // parâmetros com as melhorias aplicadas (a última que mexe num valor vale)
  params(e) {
    let lambda = e.chegadas, at = e.atendimento;
    for (const id of e.aplicadas) { const m = e.melhorias.find(x => x.id === id); if (m?.chegadas_h != null) lambda = m.chegadas_h; if (m?.atendimento_min != null) at = m.atendimento_min; }
    return { lambda, atendimentoMin: at, c: e.c, alvoMin: e.alvo };
  },
  calc(e) {
    const p = FILA.params(e);
    const unica = filaMMc(p);
    const separadas = filaMMc({ lambda: p.lambda / p.c, atendimentoMin: p.atendimentoMin, c: 1, alvoMin: p.alvoMin });
    const r = e.filas === 'separadas' ? separadas : unica;
    const custo = num(e.custoAtendente) * e.c + soma(e.aplicadas.map(id => num(e.melhorias.find(x => x.id === id)?.custo)));
    return { ...r, p, unica, separadas, custo };
  },
  aplicar(e, a) {
    e.msg = null;
    switch (a.a) {
      case 'atendentes': e.c = Math.max(1, Math.min(e.max, Math.round(+a.n || 1))); e.sim = null; break;
      case 'aplicar': if (e.melhorias.some(m => m.id === a.m) && !e.aplicadas.includes(a.m)) e.aplicadas.push(a.m); e.sim = null; break;
      case 'desfazer': e.aplicadas = e.aplicadas.filter(x => x !== a.m); e.sim = null; break;
      case 'filas': if (['unica', 'separadas'].includes(a.v)) e.filas = a.v; e.sim = null; break;
      case 'simular': e.sim = filaSimular(e); break;
      default: throw new Error(`fila: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    estavel: e => FILA.calc(e).estavel,
    nivelServicoMin: (e, x) => { const r = FILA.calc(e); return r.estavel && r.nivel != null && r.nivel >= x - 1e-9; },
    utilizacaoAte: (e, x) => FILA.calc(e).rho <= x + 1e-9,
    utilizacaoMin: (e, x) => FILA.calc(e).rho >= x - 1e-9,
    esperaAte: (e, m) => { const r = FILA.calc(e); return r.estavel && r.wqMin <= m + 1e-9; },
    custoAte: (e, v) => FILA.calc(e).custo <= v,
    aplicou: (e, m) => e.aplicadas.includes(m),
    simulou: e => !!e.sim,
  },
};
// um dia de balcão sorteado (chegadas de Poisson, atendimento exponencial, semente fixa), para ver a fila de verdade
export function filaSimular(e) {
  const { lambda, atendimentoMin, c } = FILA.params(e);
  const sorteio = gerador(e.semente), expo = taxa => -Math.log(1 - sorteio()) / taxa;
  const fimMin = e.horas * 60, chegadas = [];
  for (let t = expo(lambda / 60); t < fimMin; t += expo(lambda / 60)) chegadas.push(t);
  const separadas = e.filas === 'separadas';
  const livre = Array.from({ length: c }, () => 0);
  const esperas = [], saidas = [];
  chegadas.forEach((t, n) => {
    const k = separadas ? n % c : livre.indexOf(Math.min(...livre));
    const comeca = Math.max(t, livre[k]);
    esperas.push(comeca - t);
    livre[k] = comeca + expo(1 / atendimentoMin);
    saidas.push(comeca);
  });
  // tamanho da fila a cada 15 minutos: quem chegou e ainda não começou a ser atendido
  const amostras = [];
  for (let m = 0; m <= fimMin; m += 15) amostras.push({ min: m, fila: chegadas.filter((t, i) => t <= m && saidas[i] > m).length });
  return { atendidos: chegadas.length, esperaMedia: esperas.length ? media(esperas) : 0, esperaMax: esperas.length ? Math.max(...esperas) : 0,
    filaMax: Math.max(0, ...amostras.map(a => a.fila)), amostras, noAlvo: e.alvo != null && esperas.length ? esperas.filter(w => w <= e.alvo).length / esperas.length : null };
}

// ======================================================================= painel (valor agregado e indicadores)
export const CAMPOS_EVM = ['vc', 'vpr', 'idc', 'idp', 'ent', 'ept', 'vnt', 'idpt'];
export function evm({ vp, va, cr, ont, formula = 'idc' }) {
  const idc = va / cr, idp = va / vp;
  const ent = formula === 'atipico' ? cr + (ont - va) : formula === 'idc_idp' ? cr + (ont - va) / (idc * idp) : ont / idc;
  return { vc: va - cr, vpr: va - vp, idc, idp, ent, ept: ent - cr, vnt: ont - ent, idpt: (ont - va) / (ont - cr) };
}
const PAINEL = {
  criar(c) {
    // a data de status é o último período que já tem valor agregado (os seguintes só têm o plano)
    const ultimo = [...(c.periodos || [])].reverse().find(p => typeof p.va === 'number') || {};
    return { modo: c.modo || 'evm', vp: c.vp ?? ultimo.vp, va: c.va ?? ultimo.va, cr: c.cr ?? ultimo.cr, ont: c.ont, formula: c.formula_ent || 'idc',
      campos: c.campos || CAMPOS_EVM, periodos: copia(c.periodos || []), indicadores: copia(c.indicadores || []), escolher: c.escolher ?? null,
      valores: {}, classes: {}, escolhidos: [], log: [], msg: null };
  },
  certos: e => (e.modo === 'evm' && [e.vp, e.va, e.cr, e.ont].every(x => typeof x === 'number') ? evm({ vp: e.vp, va: e.va, cr: e.cr, ont: e.ont, formula: e.formula }) : {}),
  campoOk(e, campo) {
    const certo = PAINEL.certos(e)[campo], v = e.valores[campo];
    if (typeof certo !== 'number' || typeof v !== 'number') return false;
    return Math.abs(v - certo) <= Math.max(0.02 * Math.abs(certo), 0.005);
  },
  aplicar(e, a) {
    e.msg = null;
    switch (a.a) {
      case 'preencher': { const v = lerNumero(a.v);
        if (!isFinite(v)) { e.msg = 'numeroInvalido'; delete e.valores[a.campo]; break; } e.valores[a.campo] = v; break; }
      case 'classificar': if (e.indicadores.some(x => x.id === a.id)) e.classes[a.id] = a.tipo; break;
      case 'escolher': e.escolhidos = e.escolhidos.filter(x => x !== a.id); if (a.v) e.escolhidos.push(a.id); break;
      default: throw new Error(`painel: ação desconhecida ${a.a}`);
    }
    return e;
  },
  checar: {
    campoCerto: (e, campo) => PAINEL.campoOk(e, campo),
    todosCertos: e => e.campos.every(c => PAINEL.campoOk(e, c)),
    classificouCerto: e => e.indicadores.every(x => !x.tipo_certo || e.classes[x.id] === x.tipo_certo),
    escolheuCertos: e => e.escolher != null && e.escolhidos.length === e.escolher && e.escolhidos.every(id => e.indicadores.find(x => x.id === id)?.tipo_certo !== 'vaidade'),
    melhorou: (e, id) => {
      const x = e.indicadores.find(i => i.id === id); if (!x) return false;
      const depois = e.valores[id] ?? x.depois; if (typeof depois !== 'number' || typeof x.antes !== 'number') return false;
      return x.melhor === 'menor' ? depois < x.antes : depois > x.antes;
    },
  },
};

export const MODELOS = { quadro: QUADRO, eap: EAP, rede: REDE, recursos: RECURSOS, riscos: RISCOS, processo: PROCESSO, controle: CONTROLE, linha: LINHA, fila: FILA, painel: PAINEL };

// ---------- API comum ----------
export function criar(aparelho, cenario) { const M = MODELOS[aparelho]; if (!M) throw new Error(`aparelho desconhecido: ${aparelho}`); return M.criar(copia(cenario || {})); }
export function aplicar(aparelho, e, acao) {
  const M = MODELOS[aparelho];
  if (!M) throw new Error(`aparelho desconhecido: ${aparelho}`);
  const a = { ...acao };
  // no processo, "juntar" e "paralelo" levam {a: etapa1, b: etapa2} no contrato, mas "a" é o nome da ação:
  // o conteúdo escreve {"a": "juntar", "x": "e3", "b": "e4"} ("de" ou "id" também valem no lugar de "x")
  if (aparelho === 'processo' && (a.a === 'juntar' || a.a === 'paralelo')) a.x = a.x ?? a.de ?? a.id;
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
// cálculos que a tela usa para mostrar os números do aparelho
export const calcular = {
  quadro: kanbanMetricas, eap: eapTotais, rede: e => REDE.calc(e), recursos: e => RECURSOS.calc(e), riscos: e => RISCOS.calc(e),
  processo: e => PROCESSO.calc(e), controle: e => CONTROLE.calc(e), linha: linhaCalc, fila: e => FILA.calc(e), painel: e => PAINEL.certos(e),
};
export const helpers = { QUADRO, EAP, REDE, RECURSOS, RISCOS, PROCESSO, CONTROLE, LINHA, FILA, PAINEL };
