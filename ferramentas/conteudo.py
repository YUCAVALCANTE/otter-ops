"""Otter.ops: peças para escrever o conteúdo das missões em Python (PT e EN lado a lado).
Os arquivos ato1.py … ato4.py usam estas funções; gerar_conteudo.py junta tudo em conteudo/jogo.json."""

def L(pt, en):
    return {"pt": pt, "en": en}

# ---------- contextos ----------
def recibos(*itens):
    return {"tipo": "recibos", "itens": [{"rot": r, "val": v} for r, v in itens]}
def tabela(colunas, linhas, legenda=None):
    return {"tipo": "tabela", "colunas": colunas, "linhas": linhas, **({"legenda": legenda} if legenda else {})}
def nota(texto, titulo=None):
    return {"tipo": "nota", "texto": texto, **({"titulo": titulo} if titulo else {})}
def ficha(titulo, *linhas):
    return {"tipo": "ficha", "titulo": titulo, "linhas": [list(x) for x in linhas]}
def fluxo(colunas, legenda=None):
    """colunas = [[nó, nó], [nó], ...]; nó = L(...) ou (L(...), True) para destacar"""
    cols = [[{"t": n[0], "destaque": True} if isinstance(n, tuple) else {"t": n} for n in c] for c in colunas]
    return {"tipo": "fluxo", "colunas": cols, **({"legenda": legenda} if legenda else {})}

# ---------- exercícios ----------
def _base(tipo, enunciado, explica, pistas, contexto=None, **extra):
    assert len(pistas) == 2, enunciado
    d = {"tipo": tipo, "enunciado": enunciado, "explica": explica, "pistas": pistas}
    if contexto: d["contexto"] = contexto if isinstance(contexto, list) else [contexto]
    d.update({k: v for k, v in extra.items() if v is not None})
    return d

_giro = [0]

def _girar(opcoes):
    """Põe a certa numa posição que gira (A, B, C, A...), mantendo a ordem das erradas.
    Sem isso, quem escreve tende a pôr a certa sempre no começo."""
    certa = next(o for o in opcoes if o[1])
    erradas = [o for o in opcoes if not o[1]]
    alvo = _giro[0] % len(opcoes)
    _giro[0] += 1
    return erradas[:alvo] + [certa] + erradas[alvo:]

def escolha(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa, porque)]: exatamente uma certa; o porquê aparece quando a pessoa escolhe aquela ficha."""
    assert sum(1 for o in opcoes if o[1]) == 1, enunciado
    opcoes = _girar(opcoes)
    return _base("escolha", enunciado, explica, pistas, contexto, apoio=apoio,
                 opcoes=[{"texto": t, "certa": c, "porque": p} for t, c, p in opcoes])

def multipla(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa)]"""
    assert any(c for _, c in opcoes) and not all(c for _, c in opcoes), enunciado
    return _base("multipla", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c} for t, c in opcoes])

def classificar(enunciado, categorias, itens, explica, pistas, contexto=None, apoio=None):
    """categorias = [(id, nome)]; itens = [(texto, id)]"""
    ids = {c[0] for c in categorias}
    assert all(i[1] in ids for i in itens), enunciado
    return _base("classificar", enunciado, explica, pistas, contexto, apoio=apoio,
                 categorias=[{"id": i, "nome": n} for i, n in categorias], itens=[{"texto": t, "cat": c} for t, c in itens])

def ordenar(enunciado, itens, explica, pistas, contexto=None, apoio=None):
    """itens já na ordem certa; o jogo embaralha"""
    return _base("ordenar", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)

def meta(t, c, nao=False, alerta=None):
    """Uma meta do laboratório. c = [verificação, argumentos...] (ver js/jogo/lab-modelos.js, checar de cada aparelho).
    nao=True: a meta é NÃO deixar acontecer (começa cumprida e quebra se a pessoa fizer a coisa errada); alerta é o recado."""
    d = {"t": t, "c": c}
    if nao: d["nao"] = True
    if alerta: d["alerta"] = alerta
    return d

APARELHOS = {"quadro", "eap", "rede", "recursos", "riscos", "processo", "controle", "linha", "fila", "painel"}
OPCOES_LAB = {"permite", "mostrar", "ajuda"}

def lab(enunciado, aparelho, cenario, metas, solucao, explica, pistas, apoio=None, **opcoes):
    """Laboratório: um aparelho simulado (js/jogo/lab-modelos.js + laboratorio.js). cenario = estado inicial;
    metas = [meta(...)]; solucao = lista de ações que cumpre todas as metas (o CI aplica e confere; o cenário inicial
    não pode já cumprir todas). opcoes: botões e telas extras do aparelho (permite, telas, sinais, galeria...)."""
    assert aparelho in APARELHOS, aparelho
    assert set(opcoes) <= OPCOES_LAB, (enunciado, set(opcoes) - OPCOES_LAB)
    assert metas and solucao, enunciado
    return _base("lab", enunciado, explica, pistas, None, apoio=apoio, aparelho=aparelho, cenario=cenario, metas=metas, solucao=solucao, **opcoes)

def numero(enunciado, resposta, explica, pistas, contexto=None, unidade=None, tolerancia=0.05, rotulo=None, dica_erro=None, apoio=None):
    return _base("numero", enunciado, explica, pistas, contexto, apoio=apoio, resposta=resposta, unidade=unidade, tolerancia=tolerancia,
                 rotulo=rotulo, dicaErro=dica_erro)

def termo(t, d):
    return {"t": t, "d": d}

def missao(id, mundo, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, resumo=None, desafio=False, aparte=None):
    assert quem in ("otter", "davi", "iara")
    assert all(r["tipo"] == "escolha" for r in revisao) and revisao, id
    d = {"id": id, "mundo": mundo, "titulo": titulo, "quem": quem, "abertura": abertura, "ideia": ideia, "termos": termos,
         "etapas": etapas, "transf": transf, "regra": regra, "revisao": revisao}
    if resumo: d["resumo"] = resumo
    if desafio: d["desafio"] = True
    if aparte:  # uma fala curta de outro personagem na abertura (quem é dono do caso e ainda não apareceu)
        assert aparte[0] in ("otter", "davi", "iara") and aparte[0] != quem, id
        d["aparte"] = {"quem": aparte[0], "texto": aparte[1]}
    return d

# ---------- mundos e atos (a ordem e os atos vêm do GDD e de conteudo/site.json) ----------
ATOS = [
    {"nome": L("Descobrir", "Discover")},
    {"nome": L("Fundamentar", "Lay foundations")},
    {"nome": L("Investigar", "Investigate")},
    {"nome": L("Entregar", "Deliver")},
]
MUNDOS = [
    (1, "Scope", "alvo", L("Escopo e entregáveis", "Scope and deliverables")),
    (2, "Plan", "arvore", L("EAP e estimativas", "WBS and estimates")),
    (3, "Schedule", "calendario", L("Dependências e caminho crítico", "Dependencies and critical path")),
    (4, "Resources", "pessoas", L("Capacidade e alocação", "Capacity and allocation")),
    (5, "Risk", "escudo", L("Riscos e respostas", "Risks and responses")),
    (6, "Agile", "ciclo", L("Scrum, Kanban e adaptação", "Scrum, Kanban and adaptation")),
    (7, "Process", "fluxo", L("BPMN e fluxo de valor", "BPMN and value stream")),
    (8, "Lean", "seta", L("Desperdícios e fluxo", "Waste and flow")),
    (9, "Quality", "grafico", L("Variação e melhoria", "Variation and improvement")),
    (10, "Constraints", "funil", L("Gargalos e teoria das restrições", "Bottlenecks and theory of constraints")),
    (11, "Change", "pessoas2", L("Partes interessadas e mudanças", "Stakeholders and change")),
    (12, "Deliver", "bandeira", L("Indicadores e retrospectiva", "Indicators and retrospective")),
]
