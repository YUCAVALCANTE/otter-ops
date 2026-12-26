"""Página de prova do laboratório: um conteúdo de teste com uma missão por aparelho (casos do porto de Luma, com os
números conferidos na revisão do especialista), para ver cada aparelho na tela e testar a solução.

Uso:
  python3 ferramentas/exemplos_lab.py                      grava /tmp/otter-exemplos-lab.json (ou OTR_SAIDA)
  OTR_SAIDA=caminho.json python3 ferramentas/exemplos_lab.py
  python3 ferramentas/exemplos_lab.py --servir 8765 [x.json] serve o jogo em http://localhost:8765/ trocando
                                                           conteudo/jogo.json pelo conteúdo de teste (o arquivo do
                                                           repositório não é tocado)
  node testes/laboratorio.mjs /tmp/otter-exemplos-lab.json confere cenário, metas e solução de cada laboratório
  node ferramentas/capturas_lab.mjs                        tira as capturas (precisa do --servir rodando)
"""
import json, os, sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from conteudo import L, meta, lab, escolha, missao, termo, ATOS, MUNDOS

RAIZ = AQUI.parent
SAIDA = Path(os.environ.get("OTR_SAIDA") or "/tmp/otter-exemplos-lab.json")

def revisao():
    return [escolha(L("O laboratório desta página é só para testar a tela?", "Is this page's lab just for testing the screen?"),
                    [(L("Sim, é a página de prova", "Yes, it's the test page"), True, L("Isso.", "Right.")),
                     (L("Não", "No"), False, L("É, sim.", "It is."))],
                    L("Página de prova.", "Test page."), [L("Prova.", "Test."), L("Teste.", "Test.")])]

def transf():
    return escolha(L("Tudo certo no aparelho?", "All good on the device?"),
                   [(L("Sim", "Yes"), True, L("Ótimo.", "Great.")), (L("Não", "No"), False, L("Confira de novo.", "Check again."))],
                   L("É só a página de prova.", "Just the test page."), [L("Prova.", "Test."), L("Teste.", "Test.")])

def m(id, mundo, titulo, *etapas):
    return missao(id, mundo, titulo, "otter", L("Página de prova do laboratório.", "Lab test page."), L("Um aparelho por missão.", "One device per mission."),
                  [termo(L("Laboratório", "Lab"), L("Aparelho simulado.", "Simulated device."))], list(etapas), transf(),
                  L("Página de prova.", "Test page."), revisao())

P = lambda pt, en=None: L(pt, en or pt)

# ---------------------------------------------------------------- 1. quadro (Kanban do balcão e matriz de partes interessadas)
kanban = lab(
    L("O balcão de cargas puxa pedidos demais ao mesmo tempo. Ponha um limite de WIP na conferência e simule 10 dias.",
      "The cargo counter pulls too many orders at once. Put a WIP limit on checking and run 10 days."),
    "quadro",
    {"titulo": L("Kanban do balcão de cargas", "Cargo counter Kanban"), "modo": "kanban", "dias_sim": 10,
     "colunas": [{"id": "fila", "nome": L("A fazer", "To do")}, {"id": "conf", "nome": L("Conferir documentos", "Check documents"), "capacidade": 2},
                 {"id": "lib", "nome": L("Liberar a carga", "Release cargo"), "capacidade": 1}, {"id": "ok", "nome": L("Entregue", "Delivered")}],
     "cartoes": [{"id": f"p{i}", "texto": L(f"Pedido {i}: {d}", f"Order {i}: {e}"), "col": "fila", "dias": {"conf": 1, "lib": 1}}
                 for i, (d, e) in enumerate([("caixas de peixe", "fish crates"), ("bobinas de cabo", "cable reels"), ("sacos de café", "coffee sacks"),
                                             ("peças de motor", "engine parts"), ("mudança da família Sá", "the Sá family's move"), ("tambores de óleo", "oil drums"),
                                             ("frutas da ilha", "island fruit"), ("material da escola", "school supplies")], start=1)]},
    [meta(L("A coluna **Conferir documentos** tem limite de WIP de no máximo 2", "The **Check documents** column has a WIP limit of at most 2"), ["limiteAte", "conf", 2]),
     meta(L("Simule pelo menos 10 dias", "Run at least 10 days"), ["diasMin", 10]),
     meta(L("Tempo de ciclo médio de no máximo 4 dias", "Average cycle time of at most 4 days"), ["cicloMax", 4]),
     meta(L("Nenhum limite na coluna **Liberar a carga** (ela já faz um por dia)", "No limit on the **Release cargo** column (it already does one a day)"), ["semLimite", "lib"])],
    [{"a": "limite", "col": "conf", "n": 2}, {"a": "passarDias", "n": 10}],
    L("Com o limite, a conferência só puxa o que a liberação dá conta de levar: o tempo de ciclo cai de 5,5 para 4 dias, com a mesma vazão.",
      "With the limit, checking only pulls what release can carry on: cycle time falls from 5.5 to 4 days, same throughput."),
    [L("O limite fica no seletor embaixo do nome da coluna.", "The limit is in the selector under the column name."), L("Depois use “Passar 10 dias”.", "Then use “Run 10 days”.")],
    mostrar=["little"])

grade = lab(
    L("Classifique as partes interessadas da reforma do cais por poder e interesse, e decida o pedido de mudança depois de ver o impacto.",
      "Sort the dock refit stakeholders by power and interest, and decide the change request after seeing its impact."),
    "quadro",
    {"titulo": L("Partes interessadas do Cais 3", "Dock 3 stakeholders"), "modo": "grade", "grade": {"x": L("Poder", "Power"), "y": L("Interesse", "Interest")},
     "colunas": [{"id": "monte", "nome": L("Ainda sem lugar", "Not placed yet")}, {"id": "q-baixo-baixo", "nome": L("Monitorar", "Monitor")}, {"id": "q-baixo-alto", "nome": L("Manter informado", "Keep informed")},
                 {"id": "q-alto-baixo", "nome": L("Manter satisfeito", "Keep satisfied")}, {"id": "q-alto-alto", "nome": L("Gerenciar de perto", "Manage closely")}],
     "cartoes": [{"id": "capitania", "texto": L("Capitania do porto (aprova a obra)", "Harbour office (approves the work)"), "col": "monte"},
                 {"id": "pescadores", "texto": L("Pescadores que usam o cais todo dia", "Fishers who use the dock daily"), "col": "monte"},
                 {"id": "prefeitura", "texto": L("Prefeitura (licença, pouco envolvida)", "City hall (permit, little involved)"), "col": "monte"},
                 {"id": "turistas", "texto": L("Turistas de passagem", "Passing tourists"), "col": "monte"}],
     "mudancas": [{"id": "rampa", "texto": L("Os pescadores pedem uma rampa extra para os barcos pequenos.", "The fishers ask for an extra ramp for small boats."),
                   "impacto": L("+6 dias no caminho crítico e R$ 18.000; o orçamento não tem reserva para isso.", "+6 days on the critical path and R$ 18,000; the budget has no reserve for it.")}]},
    [meta(L("Cada parte no quadrante certo", "Each party in the right quadrant"), ["todosEm", {"capitania": "q-alto-alto", "pescadores": "q-baixo-alto", "prefeitura": "q-alto-baixo", "turistas": "q-baixo-baixo"}]),
     meta(L("Decida a rampa só depois de ver o impacto", "Decide the ramp only after seeing the impact"), ["decidiuDepoisDeVer", "rampa"]),
     meta(L("Adie a rampa para a próxima fase", "Defer the ramp to the next phase"), ["decidiu", "rampa", "adiar"])],
    [{"a": "mover", "id": "capitania", "col": "q-alto-alto"}, {"a": "mover", "id": "pescadores", "col": "q-baixo-alto"}, {"a": "mover", "id": "prefeitura", "col": "q-alto-baixo"},
     {"a": "mover", "id": "turistas", "col": "q-baixo-baixo"}, {"a": "verImpacto", "id": "rampa"}, {"a": "decidir", "id": "rampa", "v": "adiar"}],
    L("Poder alto e interesse alto pede contato de perto; mudança se decide com o impacto à vista.", "High power and interest needs close contact; a change is decided with the impact in view."),
    [L("Pegue um cartão e ponha no quadrante.", "Pick a card and put it in a quadrant."), L("“Ver impacto” antes de decidir.", "“See impact” before deciding.")])

# ---------------------------------------------------------------- 2. eap
eap = lab(
    L("Monte a EAP da reforma do Cais 3 orientada a entregas e estime os dois pacotes da estrutura.", "Build the deliverable-oriented WBS of the Dock 3 refit and estimate the two structure packages."),
    "eap",
    {"raiz": {"id": "cais", "nome": L("Cais 3 reformado", "Dock 3 refitted")},
     "pecas": [{"id": "estrutura", "nome": L("Estrutura recuperada", "Structure restored"), "tipo": "entrega", "pai_certo": "cais"},
               {"id": "pavimento", "nome": L("Pavimento novo", "New paving"), "tipo": "entrega", "pai_certo": "cais"},
               {"id": "luz", "nome": L("Iluminação do cais", "Dock lighting"), "tipo": "entrega", "pai_certo": "cais"},
               {"id": "estacas", "nome": L("Estacas trocadas", "Piles replaced"), "tipo": "pacote", "pai_certo": "estrutura"},
               {"id": "vigas", "nome": L("Vigas montadas", "Beams installed"), "tipo": "pacote", "pai_certo": "estrutura"},
               {"id": "piso", "nome": L("Piso assentado", "Deck laid"), "tipo": "pacote", "pai_certo": "pavimento"},
               {"id": "postes", "nome": L("Postes instalados", "Posts installed"), "tipo": "pacote", "pai_certo": "luz"},
               {"id": "capitania", "nome": L("Pintar o prédio da capitania", "Paint the harbour office"), "tipo": "fora"},
               {"id": "reuniao", "nome": L("Reunião semanal da equipe", "Weekly team meeting"), "tipo": "atividade"}],
     "nos": [{"id": "estrutura", "pai": "cais"}, {"id": "capitania", "pai": "cais"}],
     "estimar": ["estacas", "vigas"], "dados": {"estacas": {"o": 10, "m": 14, "p": 24}, "vigas": {"o": 6, "m": 8, "p": 16}}},
    [meta(L("Cada peça do projeto no lugar certo e o que não é do projeto fora da árvore", "Every project piece in place and what isn't project off the tree"), ["arvoreCerta"]),
     meta(L("Estime as estacas com o que a equipe disse", "Estimate the piles with what the team said"), ["estimativa", "estacas", {"o": 10, "m": 14, "p": 24}]),
     meta(L("Total PERT dos pacotes estimados entre 23,5 e 24,5 dias", "PERT total of the estimated packages between 23.5 and 24.5 days"), ["pertTotalEntre", 23.5, 24.5])],
    [{"a": "tirar", "id": "capitania"}, {"a": "colocar", "id": "pavimento", "pai": "cais"}, {"a": "colocar", "id": "luz", "pai": "cais"},
     {"a": "colocar", "id": "estacas", "pai": "estrutura"}, {"a": "colocar", "id": "vigas", "pai": "estrutura"}, {"a": "colocar", "id": "piso", "pai": "pavimento"},
     {"a": "colocar", "id": "postes", "pai": "luz"}, {"a": "estimar", "id": "estacas", "o": 10, "m": 14, "p": 24}, {"a": "estimar", "id": "vigas", "o": 6, "m": 8, "p": 16}],
    L("Estacas: (10 + 4×14 + 24) ÷ 6 = 15; vigas: (6 + 32 + 16) ÷ 6 = 9; total 24 dias.", "Piles: (10 + 4×14 + 24) ÷ 6 = 15; beams: (6 + 32 + 16) ÷ 6 = 9; total 24 days."),
    [L("Entregas embaixo do cais, pacotes embaixo das entregas.", "Deliverables under the dock, packages under deliverables."), L("PERT = (o + 4m + p) ÷ 6.", "PERT = (o + 4m + p) ÷ 6.")])

# ---------------------------------------------------------------- 3. rede (o caso do guindaste)
T = lambda id, pt, en, dur, **k: {"id": id, "nome": L(pt, en), "dur": dur, **k}
rede = lab(
    L("O guindaste das estacas atrasou 6 dias e o fim foi para 56. Multa e indireto custam R$ 7.000 por dia além do dia 50. Recupere o que compensa.",
      "The pile crane is 6 days late and the finish moved to 56. Penalty plus overhead cost R$ 7,000 a day past day 50. Recover what pays off."),
    "rede",
    {"unidade": "dias", "prazo": 50, "multa_dia": 5000, "indireto_dia": 2000,
     "tarefas": [T("A", "Mobilização", "Mobilisation", 5), T("B", "Demolição", "Demolition", 10), T("C", "Estacas (guindaste)", "Piles (crane)", 21, comprimir={"min": 18, "custoDia": 3000}),
                 T("D", "Encomenda de vigas", "Beam order", 20), T("E", "Montagem", "Assembly", 10, comprimir={"min": 7, "custoDia": 8000}), T("F", "Elétrica", "Electrical", 8),
                 T("G", "Pavimento", "Paving", 6, comprimir={"min": 4, "custoDia": 4000}), T("H", "Comissionamento", "Commissioning", 4)],
     "deps": [{"de": a, "para": b, "tipo": "TI", "def": 0} for a, b in [("A", "B"), ("B", "C"), ("A", "D"), ("C", "E"), ("D", "E"), ("B", "F"), ("E", "G"), ("G", "H"), ("F", "H")]],
     "opcoes": [{"id": "paralelo", "nome": L("Começar o pavimento 5 dias depois do início da montagem", "Start paving 5 days after assembly starts"),
                 "efeito": {"deps": [{"de": "E", "para": "G", "tipo": "II", "def": 5}]}, "custo": 12000,
                 "risco": L("40% de chance de retrabalho de R$ 30.000 (custo esperado R$ 12.000)", "40% chance of R$ 30,000 rework (expected cost R$ 12,000)")}]},
    [meta(L("Fim do projeto até o dia 51", "Project finish by day 51"), ["fimAte", 51]),
     meta(L("Custo total (compressões + multa e indireto) de no máximo R$ 24.000", "Total cost (crashing + penalty and overhead) of at most R$ 24,000"), ["custoAte", 24000]),
     meta(L("Comprima só tarefas do caminho crítico", "Crash only critical-path tasks"), ["comprimiuSoCriticas"]),
     meta(L("Não pague R$ 8.000 por dia na montagem quando o atraso custa R$ 7.000", "Don't pay R$ 8,000 a day on assembly when delay costs R$ 7,000"), ["comprimiu", "E"], nao=True),
     meta(L("Não aposte no paralelismo arriscado", "Don't bet on the risky fast-tracking"), ["opcao", "paralelo"], nao=True,
          alerta=L("o paralelismo tem 40% de chance de retrabalho de R$ 30.000.", "fast-tracking has a 40% chance of R$ 30,000 rework."))],
    [{"a": "comprimir", "id": "C", "dias": 3}, {"a": "comprimir", "id": "G", "dias": 2}],
    L("C −3 (R$ 9.000) e G −2 (R$ 8.000) levam o fim de 56 para 51 por R$ 17.000 e evitam R$ 35.000 de multa e indireto. O último dia não compensa: só a montagem encurtaria mais, a R$ 8.000 > R$ 7.000.",
      "C −3 (R$ 9,000) and G −2 (R$ 8,000) bring the finish from 56 to 51 for R$ 17,000 and avoid R$ 35,000 of penalty and overhead. The last day doesn't pay: only assembly could go shorter, at R$ 8,000 > R$ 7,000."),
    [L("Compressão só ajuda no caminho crítico.", "Crashing only helps on the critical path."), L("Compare o custo por dia com R$ 7.000.", "Compare the cost per day with R$ 7,000.")],
    mostrar=["folgas", "criticas", "custos"])

# ---------------------------------------------------------------- 4. recursos
recursos = lab(
    L("Davi pôs tudo no Rui. Redistribua a manutenção do cais sem sobrecarregar ninguém e termine até o dia 4.",
      "Davi put everything on Rui. Redistribute the dock maintenance without overloading anyone and finish by day 4."),
    "recursos",
    {"unidade": "dias", "dias": 8, "prazo": 4, "foco": 0.75,
     "pessoas": [{"id": "rui", "nome": "Rui", "cap": 8, "habilidades": ["solda"]}, {"id": "bia", "nome": "Bia", "cap": 8, "habilidades": ["elétrica"]},
                 {"id": "caio", "nome": "Caio", "cap": 8, "habilidades": ["solda", "elétrica"], "ausente": [1, 2]}],
     "tarefas": [{"id": "vigas", "nome": L("Solda das vigas", "Beam welding"), "dur": 3, "horas_dia": 6, "hab": "solda", "pessoa": "rui", "inicio": 1},
                 {"id": "guarda", "nome": L("Solda do guarda-corpo", "Railing welding"), "dur": 2, "horas_dia": 4, "hab": "solda", "pessoa": "rui", "inicio": 1},
                 {"id": "cabos", "nome": L("Passar os cabos", "Run the cables"), "dur": 2, "horas_dia": 5, "hab": "elétrica", "pessoa": "rui", "inicio": 1},
                 {"id": "teste", "nome": L("Teste das luzes", "Light test"), "dur": 1, "horas_dia": 4, "hab": "elétrica", "preds": ["vigas", "cabos"], "pessoa": "bia", "inicio": 4}]},
    [meta(L("Ninguém sobrecarregado (capacidade útil = 8 h × foco de 75% = 6 h)", "Nobody overloaded (usable capacity = 8 h × 75% focus = 6 h)"), ["semSobrecarga"]),
     meta(L("Cada tarefa com quem sabe fazer", "Each task with someone who has the skill"), ["habilidadesOk"]),
     meta(L("Tudo pronto até o dia 4", "Everything done by day 4"), ["fimAte", 4]),
     meta(L("Nenhuma tarefa começa antes das que ela espera", "No task starts before the ones it waits for"), ["predsOk"])],
    [{"a": "atribuir", "tarefa": "cabos", "pessoa": "bia"}, {"a": "atribuir", "tarefa": "guarda", "pessoa": "caio"}, {"a": "mover", "tarefa": "guarda", "inicio": 3}],
    L("A Bia passa os cabos; o Caio solda o guarda-corpo quando volta, nos dias 3 e 4, dentro da folga.", "Bia runs the cables; Caio welds the railing when he's back, on days 3 and 4, within the float."),
    [L("Olhe as barras vermelhas: é carga acima da linha amarela.", "Look at the red bars: load above the yellow line."), L("O Caio volta no dia 3.", "Caio is back on day 3.")])

# ---------------------------------------------------------------- 5. riscos
riscos = lab(
    L("Monte o registro de riscos da reforma: classifique, avalie, responda dentro do orçamento e dê um dono a cada item.",
      "Build the refit's risk register: classify, assess, respond within budget and give each item an owner."),
    "riscos",
    {"escala": 5, "orcamento": 10000, "donos": ["Otter", "Davi", "Iara"],
     "itens": [{"id": "guindaste", "texto": L("O guindaste alugado pode quebrar no meio das estacas", "The hired crane may break down mid-piling"), "tipo_certo": "risco",
                "prob": 0.3, "valor": 40000, "p_certo": 2, "i_certo": 4, "respostas_ok": ["mitigar", "transferir"], "custos": {"mitigar": 5000, "transferir": 8000},
                "efeito": {"mitigar": {"prob": 0.1}, "transferir": {"valor": 5000}}},
               {"id": "chuva", "texto": L("Chuva forte pode parar a concretagem por dois dias", "Heavy rain may stop concreting for two days"), "tipo_certo": "risco",
                "prob": 0.6, "valor": 10000, "p_certo": 4, "i_certo": 2, "respostas_ok": ["aceitar", "mitigar"], "custos": {"mitigar": 4000}, "efeito": {"mitigar": {"prob": 0.3}}},
               {"id": "desconto", "texto": L("O fornecedor pode dar desconto se comprarmos as vigas antes", "The supplier may give a discount if we buy the beams early"), "tipo_certo": "oportunidade",
                "prob": 0.5, "valor": 6000, "respostas_ok": ["explorar", "melhorar"], "custos": {"explorar": 1000}, "efeito": {"explorar": {"prob": 0.9}}},
               {"id": "rachada", "texto": L("Encontramos uma estaca rachada ontem", "We found a cracked pile yesterday"), "tipo_certo": "problema", "respostas_ok": ["resolver"]}]},
    [meta(L("Cada item classificado como risco, oportunidade ou problema", "Each item classed as risk, opportunity or issue"), ["classificouCerto"]),
     meta(L("Probabilidade e impacto das ameaças avaliados", "Probability and impact of the threats assessed"), ["avaliouCerto"]),
     meta(L("Uma resposta que faz sentido para cada item", "A sensible response for each item"), ["respostasOk"]),
     meta(L("Respostas dentro do orçamento de R$ 10.000", "Responses within the R$ 10,000 budget"), ["dentroOrcamento"]),
     meta(L("Exposição total de no máximo R$ 16.000", "Total exposure of at most R$ 16,000"), ["exposicaoAte", 16000]),
     meta(L("Todo item com um dono", "Every item with an owner"), ["todosComDono"])],
    [{"a": "classificar", "id": "guindaste", "tipo": "risco"}, {"a": "classificar", "id": "chuva", "tipo": "risco"}, {"a": "classificar", "id": "desconto", "tipo": "oportunidade"},
     {"a": "classificar", "id": "rachada", "tipo": "problema"}, {"a": "avaliar", "id": "guindaste", "p": 2, "i": 4}, {"a": "avaliar", "id": "chuva", "p": 4, "i": 2},
     {"a": "responder", "id": "guindaste", "r": "mitigar"}, {"a": "responder", "id": "chuva", "r": "aceitar"}, {"a": "responder", "id": "desconto", "r": "explorar"},
     {"a": "responder", "id": "rachada", "r": "resolver"}, {"a": "dono", "id": "guindaste", "quem": "Otter"}, {"a": "dono", "id": "chuva", "quem": "Davi"},
     {"a": "dono", "id": "desconto", "quem": "Iara"}, {"a": "dono", "id": "rachada", "quem": "Otter"}],
    L("Mitigar o guindaste (R$ 5.000) baixa o VME de R$ 12.000 para R$ 4.000; aceitar a chuva (VME R$ 6.000) sai mais barato que mitigar. Exposição: 4.000 + 6.000 + 5.000 + 1.000 (explorar o desconto) = R$ 16.000.",
      "Mitigating the crane (R$ 5,000) lowers its EMV from R$ 12,000 to R$ 4,000; accepting the rain (EMV R$ 6,000) is cheaper than mitigating. Exposure: 4,000 + 6,000 + 5,000 + 1,000 (exploiting the discount) = R$ 16,000."),
    [L("Problema já aconteceu; risco ainda não.", "An issue has happened; a risk hasn't yet."), L("VME = probabilidade × valor.", "EMV = probability × value.")])

# ---------------------------------------------------------------- 6. processo
E = lambda id, pt, en, raia, tipo="tarefa", tp=0, espera=0, **k: {"id": id, "nome": L(pt, en), "raia": raia, "tipo": tipo, "tp": tp, "espera": espera, **k}
processo = lab(
    L("O pedido de carga leva quase duas horas no balcão. Tire o que não agrega, faça em paralelo o que dá e corte passagens de bastão.",
      "A cargo order takes almost two hours at the counter. Remove what adds nothing, parallelise what you can and cut handoffs."),
    "processo",
    {"unidade": "min",
     "raias": [{"id": "cliente", "nome": L("Cliente", "Customer")}, {"id": "balcao", "nome": L("Balcão", "Counter")}, {"id": "conf", "nome": L("Conferência", "Checking")}, {"id": "caixa", "nome": L("Caixa", "Cashier")}],
     "etapas": [E("ini", "Chega com a carga", "Arrives with cargo", "cliente", "evento_inicio"),
                E("form", "Preenche o formulário", "Fills in the form", "cliente", tp=5, tipo_certo="necessaria"),
                E("entrega", "Entrega no balcão", "Hands in at counter", "balcao", tp=2, espera=15, tipo_certo="valor"),
                E("conf1", "Confere os documentos", "Checks documents", "conf", tp=4, espera=30, ca=0.8, tipo_certo="necessaria"),
                E("conf2", "Confere de novo", "Checks again", "conf", tp=4, espera=20, tipo_certo="desperdicio"),
                E("pag", "Paga a taxa", "Pays the fee", "caixa", tp=3, espera=10, tipo_certo="necessaria"),
                E("lib", "Libera a carga", "Releases cargo", "balcao", tp=5, espera=10, tipo_certo="valor"),
                E("fim", "Carga liberada", "Cargo released", "balcao", "evento_fim")],
     "ordem": ["ini", "form", "entrega", "conf1", "conf2", "pag", "lib", "fim"],
     "ordem_certa": ["ini", "form", "entrega", "conf1", "conf2", "pag", "lib", "fim"],
     "pode_remover": ["conf2"], "pode_paralelo": [["conf1", "pag"]]},
    [meta(L("Tempo de atravessamento (lead time) de no máximo 75 minutos", "Lead time of at most 75 minutes"), ["leadAte", 75]),
     meta(L("No máximo 3 passagens de bastão", "At most 3 handoffs"), ["passagensAte", 3]),
     meta(L("Classifique cada etapa: agrega valor, necessária ou desperdício", "Classify each step: adds value, necessary or waste"), ["classificouCerto"])],
    [{"a": "remover", "id": "conf2"}, {"a": "paralelo", "x": "conf1", "b": "pag"}, {"a": "mudarRaia", "id": "pag", "raia": "balcao"},
     {"a": "classificar", "id": "form", "tipo": "necessaria"}, {"a": "classificar", "id": "entrega", "tipo": "valor"}, {"a": "classificar", "id": "conf1", "tipo": "necessaria"},
     {"a": "classificar", "id": "conf2", "tipo": "desperdicio"}, {"a": "classificar", "id": "pag", "tipo": "necessaria"}, {"a": "classificar", "id": "lib", "tipo": "valor"}],
    L("Sem a segunda conferência o tempo de atravessamento cai de 108 para 84 min; pagando enquanto confere, para 71. Cobrar no balcão tira uma passagem.",
      "Without the second check lead time falls from 108 to 84 min; paying while checking, to 71. Charging at the counter removes a handoff."),
    [L("Quase todo o tempo é espera.", "Almost all the time is waiting."), L("Pagar não depende da conferência.", "Paying doesn't depend on checking.")],
    permite=["remover", "restaurar", "paralelo", "mudarRaia", "classificar"])

# ---------------------------------------------------------------- 7. controle (reclamações)
pontos = [32, 31, 36, 24, 32, 27, 36, 35, 26, 33, 24, 24, 38, 41, 39, 43, 40, 42, 38, 41]
controle = lab(
    L("As reclamações por semana subiram? Calcule os limites com as 12 primeiras semanas e marque o que é sinal de verdade.",
      "Have weekly complaints gone up? Compute the limits from the first 12 weeks and mark what is a real signal."),
    "controle",
    {"unidade": L("reclamações por semana", "complaints per week"), "tipo_grafico": "i", "pontos": pontos, "rotulos": [L(f"semana {i}", f"week {i}") for i in range(1, 21)],
     "espec": {"lse": 35}, "nao_negativo": True, "especiais": list(range(13, 21)),
     "pareto": [{"id": "bagagem", "nome": L("Bagagem", "Baggage"), "n": 60}, {"id": "outros", "nome": L("Outros", "Other"), "n": 15}, {"id": "espera", "nome": L("Espera", "Waiting"), "n": 150},
                {"id": "cobranca", "nome": L("Cobrança", "Billing"), "n": 30}, {"id": "info", "nome": L("Informação", "Information"), "n": 45}], "vitais": ["espera"]},
    [meta(L("Base nas semanas 1 a 12", "Baseline on weeks 1 to 12"), ["baseEntre", 1, 12]),
     meta(L("Limites calculados", "Limits computed"), ["calculou"]),
     meta(L("Marque as semanas do sinal (8 seguidas acima da média)", "Mark the signal weeks (8 in a row above the mean)"), ["marcouCertas"]),
     meta(L("Decida investigar a causa", "Decide to investigate the cause"), ["decidiu", "investigar"]),
     meta(L("Pareto em ordem, do maior para o menor", "Pareto in order, largest first"), ["paretoOrdenado"]),
     meta(L("Marque os poucos vitais", "Mark the vital few"), ["vitaisCertos"]),
     meta(L("Não ajuste o processo no susto", "Don't tweak the process in a panic"), ["naoAjustou"])],
    [{"a": "base", "ini": 1, "fim": 12}, {"a": "calcular"}] + [{"a": "marcar", "i": i, "v": True} for i in range(13, 21)] +
    [{"a": "decidir", "v": "investigar"}, {"a": "ordenarPareto", "ordem": ["espera", "bagagem", "info", "cobranca", "outros"]}, {"a": "vital", "id": "espera", "v": True}],
    L("Média 30, amplitude móvel média 6: limites 30 ± 2,66 × 6 = 14 a 46. Nenhum ponto fora, mas 8 semanas seguidas acima da média é sinal. A meta de 35 é do cliente, não um limite.",
      "Mean 30, average moving range 6: limits 30 ± 2.66 × 6 = 14 to 46. No point outside, but 8 weeks in a row above the mean is a signal. The target of 35 is the customer's, not a limit."),
    [L("Escolha a base e calcule.", "Choose the baseline and compute."), L("Regra: 8 seguidos do mesmo lado.", "Rule: 8 in a row on one side.")])

# ---------------------------------------------------------------- 8. linha (gargalo)
linha = lab(
    L("A linha de embarque recebe 36 passageiros por hora e só entrega 30. Ache o gargalo, melhore onde importa e simule um dia.",
      "The boarding line gets 36 passengers an hour and only delivers 30. Find the bottleneck, improve where it matters and simulate a day."),
    "linha",
    {"unidade": L("passageiros/h", "passengers/h"), "demanda": 36, "horas": 8, "semente": 7,
     "estacoes": [{"id": "triagem", "nome": L("Triagem", "Triage"), "cap": 60, "paradas": 0.1},
                  {"id": "pesagem", "nome": L("Pesagem", "Weighing"), "cap": 40, "melhorias": [{"id": "balanca", "nome": L("Balança nova", "New scale"), "ganho": 20, "custo": 20000}]},
                  {"id": "doc", "nome": L("Documentação", "Documents"), "cap": 36, "paradas": 1 / 6,
                   "melhorias": [{"id": "pausas", "nome": L("Cobrir as pausas (50 → 60 min por hora)", "Cover the breaks (50 → 60 min an hour)"), "paradas": 0, "custo": 0}]},
                  {"id": "inspecao", "nome": L("Inspeção", "Inspection"), "cap": 45}, {"id": "embarque", "nome": L("Embarque", "Boarding"), "cap": 50}]},
    [meta(L("Marque o gargalo", "Mark the bottleneck"), ["marcouGargalo"]),
     meta(L("Vazão de pelo menos 36 por hora", "Throughput of at least 36 an hour"), ["vazaoMin", 36]),
     meta(L("Simule um dia", "Simulate a day"), ["simulou"]),
     meta(L("Não gaste com a pesagem: ela não é o gargalo", "Don't spend on weighing: it isn't the bottleneck"), ["naoMelhorou", "pesagem"])],
    [{"a": "marcarGargalo", "id": "doc"}, {"a": "melhorar", "id": "doc", "m": "pausas"}, {"a": "simular"}],
    L("A documentação faz 36 por hora, mas para 10 de cada 60 minutos: 30 efetivos. Cobrir as pausas leva a 36 sem custo; a balança nova não muda a vazão.",
      "Documents does 36 an hour but stops 10 minutes in 60: 30 effective. Covering the breaks takes it to 36 at no cost; the new scale doesn't change throughput."),
    [L("Olhe a capacidade efetiva, não a nominal.", "Look at effective capacity, not nominal."), L("Explorar o gargalo antes de gastar.", "Exploit the bottleneck before spending.")])

# ---------------------------------------------------------------- 9. fila (balcão M/M/c)
fila = lab(
    L("O balcão recebe 50 pessoas por hora e cada atendimento leva 4 minutos. Quantos atendentes para a espera média ficar em até 4 minutos, gastando o mínimo?",
      "The counter gets 50 people an hour and each service takes 4 minutes. How many servers keep the average wait within 4 minutes, at the lowest cost?"),
    "fila",
    {"unidade": "min", "chegadas_h": 50, "atendimento_min": 4, "atendentes": 3, "alvo_min": 5, "custo_atendente_h": 40, "max_atendentes": 8, "filas": "unica",
     "melhorias": [{"id": "online", "nome": L("Formulário online antes de chegar", "Online form before arriving"), "atendimento_min": 3.5, "custo": 30}]},
    [meta(L("Fila estável (ocupação abaixo de 100%)", "Stable queue (utilisation below 100%)"), ["estavel"]),
     meta(L("Espera média na fila de no máximo 4 minutos", "Average queue wait of at most 4 minutes"), ["esperaAte", 4]),
     meta(L("Custo de no máximo R$ 160 por hora", "Cost of at most R$ 160 an hour"), ["custoAte", 160]),
     meta(L("Simule um dia para ver a fila de verdade", "Simulate a day to see the real queue"), ["simulou"])],
    [{"a": "atendentes", "n": 4}, {"a": "simular"}],
    L("Com 3 atendentes a ocupação é 111%: a fila cresce sem parar. Com 4, ρ = 0,83 e Wq ≈ 3,9 min; com 5, ρ = 0,67 e Wq ≈ 0,8 min, mas 25% mais caro.",
      "With 3 servers utilisation is 111%: the queue grows without end. With 4, ρ = 0.83 and Wq ≈ 3.9 min; with 5, ρ = 0.67 and Wq ≈ 0.8 min, but 25% dearer."),
    [L("μ = 60 ÷ 4 = 15 por hora por atendente.", "μ = 60 ÷ 4 = 15 an hour per server."), L("ρ = λ ÷ (c × μ).", "ρ = λ ÷ (c × μ).")])

# ---------------------------------------------------------------- 10. painel (valor agregado e indicadores)
painel = lab(
    L("No mês 4 da reforma: VP R$ 120.000, VA R$ 100.000, CR R$ 125.000, ONT R$ 300.000. Calcule os índices e a estimativa no término.",
      "In month 4 of the refit: PV R$ 120,000, EV R$ 100,000, AC R$ 125,000, BAC R$ 300,000. Work out the indices and the estimate at completion."),
    "painel",
    {"modo": "evm", "ont": 300000, "formula_ent": "idc", "campos": ["vc", "vpr", "idc", "idp", "ent", "vnt"],
     # curva S (lento, rápido, lento); o mês 4 é a data de status
     "periodos": [{"rot": L("m1", "m1"), "vp": 10000, "va": 8000, "cr": 10000}, {"rot": L("m2", "m2"), "vp": 35000, "va": 29000, "cr": 37000},
                  {"rot": L("m3", "m3"), "vp": 70000, "va": 58000, "cr": 73000}, {"rot": L("m4", "m4"), "vp": 120000, "va": 100000, "cr": 125000},
                  {"rot": L("m5", "m5"), "vp": 190000}, {"rot": L("m6", "m6"), "vp": 250000}, {"rot": L("m7", "m7"), "vp": 285000}, {"rot": L("m8", "m8"), "vp": 300000}]},
    [meta(L("IDC certo", "CPI right"), ["campoCerto", "idc"]), meta(L("IDP certo", "SPI right"), ["campoCerto", "idp"]),
     meta(L("ENT certo", "EAC right"), ["campoCerto", "ent"]), meta(L("Todos os campos certos", "All fields right"), ["todosCertos"])],
    [{"a": "preencher", "campo": "vc", "v": -25000}, {"a": "preencher", "campo": "vpr", "v": -20000}, {"a": "preencher", "campo": "idc", "v": 0.8},
     {"a": "preencher", "campo": "idp", "v": 0.83}, {"a": "preencher", "campo": "ent", "v": 375000}, {"a": "preencher", "campo": "vnt", "v": -75000}],
    L("IDC = 100 ÷ 125 = 0,80; IDP = 100 ÷ 120 ≈ 0,83; ENT = 300.000 ÷ 0,8 = R$ 375.000; VNT = −R$ 75.000.",
      "CPI = 100 ÷ 125 = 0.80; SPI = 100 ÷ 120 ≈ 0.83; EAC = 300,000 ÷ 0.8 = R$ 375,000; VAC = −R$ 75,000."),
    [L("IDC = VA ÷ CR.", "CPI = EV ÷ AC."), L("ENT = ONT ÷ IDC.", "EAC = BAC ÷ CPI.")])

indicadores = lab(
    L("Escolha 2 indicadores para o painel do balcão: nada de vaidade.", "Pick 2 indicators for the counter dashboard: no vanity."),
    "painel",
    {"modo": "indicadores", "escolher": 2,
     "indicadores": [{"id": "espera", "nome": L("Espera média no balcão", "Average wait at the counter"), "tipo_certo": "consequente", "antes": 12.8, "depois": 3.9, "unidade": "min", "melhor": "menor"},
                     {"id": "fila9", "nome": L("Pessoas na fila às 9h", "People queuing at 9am"), "tipo_certo": "antecedente", "antes": 14, "depois": 5, "melhor": "menor"},
                     {"id": "curtidas", "nome": L("Curtidas na página do porto", "Likes on the port's page"), "tipo_certo": "vaidade", "antes": 800, "depois": 1500, "melhor": "maior"}]},
    [meta(L("Classifique cada indicador", "Classify each indicator"), ["classificouCerto"]), meta(L("Escolha 2, sem vaidade", "Pick 2, no vanity"), ["escolheuCertos"]),
     meta(L("A espera melhorou", "The wait improved"), ["melhorou", "espera"])],
    [{"a": "classificar", "id": "espera", "tipo": "consequente"}, {"a": "classificar", "id": "fila9", "tipo": "antecedente"}, {"a": "classificar", "id": "curtidas", "tipo": "vaidade"},
     {"a": "escolher", "id": "espera", "v": True}, {"a": "escolher", "id": "fila9", "v": True}],
    L("A fila das 9h avisa antes; a espera mostra o resultado; curtidas não guiam decisão.", "The 9am queue warns early; the wait shows the result; likes guide nothing."),
    [L("Antecedente avisa antes.", "Leading warns early."), L("Vaidade não muda decisão.", "Vanity changes no decision.")])

MISSOES = [
    m("lab-quadro", 1, L("Quadro", "Board"), kanban, grade),
    m("lab-eap", 2, L("EAP", "WBS"), eap),
    m("lab-rede", 3, L("Rede", "Network"), rede),
    m("lab-recursos", 4, L("Recursos", "Resources"), recursos),
    m("lab-riscos", 5, L("Riscos", "Risks"), riscos),
    m("lab-processo", 6, L("Processo", "Process"), processo),
    m("lab-controle", 7, L("Controle", "Control"), controle),
    m("lab-linha", 8, L("Linha", "Line"), linha),
    m("lab-fila", 9, L("Fila", "Queue"), fila),
    m("lab-painel", 10, L("Painel", "Dashboard"), painel, indicadores),
]

def conteudo():
    mundos = []
    for n, nome, icone, tema in MUNDOS[:len(MISSOES)]:
        ms = [x["id"] for x in MISSOES if x["mundo"] == n]
        mundos.append({"numero": n, "nome": nome, "icone": icone, "tema": tema, "ato": (n - 1) // 3 + 1, "missao": tema, "sabe": [tema], "missoes": ms})
    return {"versao": 1, "atos": ATOS, "mundos": mundos, "ordem": [x["id"] for x in MISSOES], "missoes": {x["id"]: x for x in MISSOES}}

def servir(porta, arquivo=None):
    """Serve o repositório, mas responde conteudo/jogo.json com o conteúdo de teste (só nesta página de prova).
    Com um arquivo (ex.: o jogo.json gerado em /tmp), serve esse no lugar."""
    import http.server, functools
    dados = Path(arquivo).read_bytes() if arquivo else json.dumps(conteudo(), ensure_ascii=False).encode("utf-8")
    class H(http.server.SimpleHTTPRequestHandler):
        def do_GET(self):
            if self.path.split("?")[0].endswith("/conteudo/jogo.json"):
                self.send_response(200); self.send_header("Content-Type", "application/json; charset=utf-8"); self.send_header("Content-Length", str(len(dados)))
                self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(dados); return
            return super().do_GET()
        def log_message(self, *a): pass
    http.server.ThreadingHTTPServer(("127.0.0.1", porta), functools.partial(H, directory=str(RAIZ))).serve_forever()

if __name__ == "__main__":
    if "--servir" in sys.argv:
        i = sys.argv.index("--servir")
        porta = int(sys.argv[i + 1]) if len(sys.argv) > i + 1 else 8765
        arquivo = sys.argv[i + 2] if len(sys.argv) > i + 2 else None
        print(f"Página de prova do laboratório em http://localhost:{porta}/  (Ctrl+C para parar)")
        servir(porta, arquivo)
    else:
        SAIDA.write_text(json.dumps(conteudo(), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"Conteúdo de teste do laboratório gravado em {SAIDA}: {len(MISSOES)} missões.")
