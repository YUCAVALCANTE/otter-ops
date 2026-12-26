"""Projeto final: O atendimento do porto, antes e depois. A Mestra Iara entrega a quem joga o atendimento de embarque do
Terminal de passageiros de Luma: mapear o processo como é e desenhar o como será, planejar a implantação, tratar os riscos
dela e escolher os indicadores que vão provar (ou não) a melhora.
GDD: planejar e melhorar uma operação de atendimento, com cronograma, mapa de processo, matriz de riscos e indicadores
antes/depois. Rubrica: Compreensão 20, Aplicação 30 (os quatro laboratórios), Transferência 30, Justificativa 20.
Aprovação com 80 E com os quatro laboratórios cumpridos (passos essenciais): erro grave não se compensa com outros acertos.
Contas conferidas em script: lead time 65 → 38 min, eficiência do ciclo 13,8% → 23,7%, %C&A 76,5% → 90%; caminho crítico
A-B-C-E-G-H = 32 dias (prazo 30), ótimo = comprimir E em 2 dias por R$ 3.000; exposição a riscos R$ 38.600 → R$ 20.900."""
from conteudo import L, lab, meta, tabela

def op(t, p, porque):
    return {"texto": t, "pontos": p, "porque": porque}

def girar(k, ops):
    melhor = max(ops, key=lambda o: o["pontos"])
    resto = [o for o in ops if o is not melhor]
    alvo = (k + 1) % len(ops)
    return resto[:alvo] + [melhor] + resto[alvo:]

def passo_lab(tema, enunciado, pontos, laboratorio, porque_ok, porque_nao):
    return {"tema": tema, "dimensao": "aplicacao", "essencial": True, "pontos": pontos, "enunciado": enunciado,
            "lab": laboratorio, "porque_ok": porque_ok, "porque_nao": porque_nao}

# ---------- 1. Mapa do processo: como é → como será (processo) ----------
RAIAS = [{"id": "atend", "nome": L("Atendimento", "Service desk")}, {"id": "super", "nome": L("Supervisão", "Supervisor")},
         {"id": "pesagem", "nome": L("Pesagem de bagagem", "Baggage weighing")}]
LAB_PROCESSO = lab(L("Corrija o mapa do embarque como é e transforme-o no como será: tempo de atravessamento de até 40 minutos e %C&A de pelo menos 85%, sem tirar o que é necessário", "Fix the as-is boarding map and turn it into the to-be: lead time of at most 40 minutes and %C&A of at least 85%, without removing what's necessary"),
  "processo",
  {"unidade": "min", "raias": RAIAS,
   "etapas": [
     {"id": "ini", "nome": L("Passageiro chega ao terminal", "Passenger arrives at the terminal"), "raia": "atend", "tipo": "evento_inicio", "tp": 0, "espera": 0},
     {"id": "t1", "nome": L("Triagem: qual guichê e o que falta", "Triage: which desk and what's missing"), "raia": "atend", "tipo": "tarefa", "tipo_certo": "necessaria", "tp": 2, "espera": 10, "ca": 0.9},
     {"id": "t2", "nome": L("Conferir documento e passagem", "Check ID and ticket"), "raia": "atend", "tipo": "tarefa", "tipo_certo": "valor", "tp": 4, "espera": 15},
     {"id": "t3", "nome": L("Levar a ficha ao supervisor para carimbo", "Take the form to the supervisor for a stamp"), "raia": "super", "tipo": "tarefa", "tipo_certo": "desperdicio", "tp": 1, "espera": 12},
     {"id": "t4", "nome": L("Redigitar os dados da ficha no sistema", "Retype the form data into the system"), "raia": "atend", "tipo": "tarefa", "tipo_certo": "desperdicio", "tp": 3, "espera": 0, "ca": 0.85},
     {"id": "t5", "nome": L("Pesar e etiquetar a bagagem", "Weigh and tag the baggage"), "raia": "pesagem", "tipo": "tarefa", "tipo_certo": "valor", "tp": 3, "espera": 8},
     {"id": "t6", "nome": L("Emitir o bilhete de embarque e cobrar o excesso", "Issue the boarding pass and charge excess"), "raia": "atend", "tipo": "tarefa", "tipo_certo": "valor", "tp": 2, "espera": 5},
     {"id": "fim", "nome": L("Passageiro liberado para o embarque", "Passenger cleared for boarding"), "raia": "atend", "tipo": "evento_fim", "tp": 0, "espera": 0}],
   "ordem": ["ini", "t1", "t2", "t3", "t4", "t6", "t5", "fim"],
   "ordem_certa": ["ini", "t1", "t2", "t3", "t4", "t5", "t6", "fim"],
   "pode_remover": ["t1", "t3", "t4"], "pode_paralelo": [["t2", "t5"]]},
  [meta(L("Pôr as etapas na **ordem certa** (o excesso de bagagem só se cobra depois de pesar)", "Put the steps in the **right order** (excess baggage can only be charged after weighing)"), ["ordemCerta"]),
   meta(L("Classificar cada tarefa: **valor**, **necessária** ou **desperdício**", "Classify each task: **value**, **necessary** or **waste**"), ["classificouCerto"]),
   meta(L("Tempo de atravessamento (lead time) de até **40 min**", "Lead time of at most **40 min**"), ["leadAte", 40]),
   meta(L("%C&A de pelo menos **85%** na saída", "%C&A of at least **85%** at the end"), ["caMin", 0.85]),
   meta(L("Não tirar a triagem", "Don't remove triage"), ["removido", "t1"], nao=True,
        alerta=L("sem triagem, passageiro sem documento chega ao guichê e volta para o fim da fila: a etapa é necessária, mesmo sem agregar valor.", "without triage, passengers without documents reach the desk and go back to the end of the queue: the step is necessary, even though it adds no value."))],
  [{"a": "ordenar", "ordem": ["ini", "t1", "t2", "t3", "t4", "t5", "t6", "fim"]},
   {"a": "classificar", "id": "t1", "tipo": "necessaria"}, {"a": "classificar", "id": "t2", "tipo": "valor"},
   {"a": "classificar", "id": "t3", "tipo": "desperdicio"}, {"a": "classificar", "id": "t4", "tipo": "desperdicio"},
   {"a": "classificar", "id": "t5", "tipo": "valor"}, {"a": "classificar", "id": "t6", "tipo": "valor"},
   {"a": "remover", "id": "t3"}, {"a": "remover", "id": "t4"}, {"a": "paralelo", "x": "t2", "b": "t5"}],
  L("Como é: 65 minutos de tempo de atravessamento para 9 de trabalho de valor (eficiência de 13,8%), quatro passagens de raia e %C&A de 76,5% (quase um em cada quatro bilhetes volta para correção). O carimbo do supervisor é uma restrição de política (vira conferência por amostragem) e a redigitação é retrabalho embutido (o formulário digital alimenta o sistema). Sem os dois, o tempo de atravessamento cai para 49 min. Pesar a bagagem **enquanto** o documento é conferido (paralelo) leva a 38 min, eficiência de 23,7% e %C&A de 90%. A triagem fica: não agrega valor, mas evita que o passageiro sem documento chegue ao guichê.",
    "As-is: 65 minutes of lead time for 9 of value work (13.8% efficiency), four lane handoffs and 76.5% %C&A (nearly one in four boarding passes goes back for correction). The supervisor's stamp is a policy constraint (it becomes sample checking) and retyping is built-in rework (the digital form feeds the system). Without both, lead time drops to 49 min. Weighing the baggage **while** the ID is checked (in parallel) brings it to 38 min, 23.7% efficiency and 90% %C&A. Triage stays: it adds no value, but stops passengers without documents from reaching the desk."),
  [L("Comece pela ordem e pela classificação. Depois veja quais etapas o passageiro não pagaria para ter.", "Start with the order and the classification. Then see which steps the passenger wouldn't pay for."),
   L("Tirar as duas etapas de desperdício não basta para os 40 minutos: o que pode acontecer ao mesmo tempo que a conferência?", "Removing the two waste steps isn't enough for 40 minutes: what can happen at the same time as the check?")])
# paralelo: no motor (js/jogo/lab-modelos.js) os dois ids vão em "x" e "b", porque a chave "a" já é o nome da ação

# ---------- 3. Cronograma da implantação (rede) ----------
TAREFAS = [
  {"id": "A", "nome": L("Diagnóstico: medir chegadas, tempos e esperas", "Diagnosis: measure arrivals, times and waits"), "dur": 5},
  {"id": "B", "nome": L("Desenhar o como será e o layout da fila única", "Design the to-be and the single-queue layout"), "dur": 4},
  {"id": "C", "nome": L("Comprar e instalar o sistema de senhas e o formulário digital", "Buy and install the ticket system and digital form"), "dur": 10, "comprimir": {"min": 8, "custoDia": 2500}},
  {"id": "D", "nome": L("Obra do layout: balcões e faixas", "Layout works: desks and lanes"), "dur": 8, "comprimir": {"min": 6, "custoDia": 1000}},
  {"id": "E", "nome": L("Treinar atendentes no sistema novo", "Train agents on the new system"), "dur": 5, "comprimir": {"min": 3, "custoDia": 1500}},
  {"id": "F", "nome": L("Comunicar passageiros, comerciantes e Cooperativa", "Communicate with passengers, traders and the Cooperative"), "dur": 6},
  {"id": "G", "nome": L("Piloto de uma semana", "One-week pilot"), "dur": 5, "comprimir": {"min": 4, "custoDia": 4000}},
  {"id": "H", "nome": L("Ajustes e passagem para a operação", "Adjustments and handover to operations"), "dur": 3}]
DEPS_CERTAS = [{"de": "A", "para": "B", "tipo": "TI", "def": 0}, {"de": "B", "para": "C", "tipo": "TI", "def": 0},
               {"de": "B", "para": "D", "tipo": "TI", "def": 0}, {"de": "C", "para": "E", "tipo": "TI", "def": 0},
               {"de": "B", "para": "F", "tipo": "TI", "def": 0}, {"de": "C", "para": "G", "tipo": "TI", "def": 0},
               {"de": "D", "para": "G", "tipo": "TI", "def": 0}, {"de": "E", "para": "G", "tipo": "TI", "def": 0},
               {"de": "G", "para": "H", "tipo": "TI", "def": 0}, {"de": "F", "para": "H", "tipo": "TI", "def": 0}]
# o plano do Davi: treinar logo depois do desenho, sem esperar o sistema chegar (falta C → E e o treino vem de B)
DEPS_DAVI = [d for d in DEPS_CERTAS if not (d["de"] == "C" and d["para"] == "E")] + [{"de": "B", "para": "E", "tipo": "TI", "def": 0}]
DEPS_CERTAS_FINAL = DEPS_CERTAS + [{"de": "B", "para": "E", "tipo": "TI", "def": 0}]

LAB_REDE = lab(L("Corrija o cronograma do Davi e faça a implantação caber nos 30 dias antes da alta temporada, pelo menor custo", "Fix Davi's schedule and fit the implementation into the 30 days before high season, at the lowest cost"),
  "rede",
  {"unidade": "dias", "tarefas": TAREFAS, "deps": DEPS_DAVI, "deps_certas": DEPS_CERTAS_FINAL, "prazo": 30, "multa_dia": 3000, "custo_base": 80000},
  [meta(L("Ligar o que falta: ninguém treina num sistema que ainda não chegou", "Link what's missing: nobody trains on a system that hasn't arrived"), ["depsCertas"]),
   meta(L("Terminar em até **30 dias**", "Finish within **30 days**"), ["fimAte", 30]),
   meta(L("Custo total de no máximo **R$ 83.000**", "Total cost of at most **R$ 83,000**"), ["custoAte", 83000]),
   meta(L("Marcar as tarefas **críticas** (nem mais, nem menos)", "Mark the **critical** tasks (no more, no fewer)"), ["marcouCriticas"]),
   meta(L("Comprimir só tarefas do caminho crítico", "Only crash tasks on the critical path"), ["comprimiuSoCriticas"])],
  [{"a": "ligar", "de": "C", "para": "E", "tipo": "TI", "def": 0}, {"a": "comprimir", "id": "E", "dias": 2},
   {"a": "marcarCritica", "id": "A", "v": True}, {"a": "marcarCritica", "id": "B", "v": True}, {"a": "marcarCritica", "id": "C", "v": True},
   {"a": "marcarCritica", "id": "E", "v": True}, {"a": "marcarCritica", "id": "G", "v": True}, {"a": "marcarCritica", "id": "H", "v": True}],
  L("O plano do Davi terminava em 27 dias porque punha o treino logo depois do desenho, antes de o sistema existir. Com C → E, o caminho crítico vira A-B-C-E-G-H = **32 dias**: 2 além do prazo, a R$ 3.000 por dia de fila na alta temporada. Comprimir o treino em 2 dias (duas turmas com instrutor extra) custa **R$ 3.000** e fecha em 30. Comprimir o sistema custaria R$ 5.000; a obra (D) é mais barata por dia, mas tem folga (7 dias antes da compressão, 5 depois): comprimir ali é dinheiro jogado fora.",
    "Davi's plan finished in 27 days because it put training right after design, before the system existed. With C → E, the critical path becomes A-B-C-E-G-H = **32 days**: 2 past the deadline, at R$ 3,000 per day of high-season queue. Crashing training by 2 days (two groups with an extra instructor) costs **R$ 3,000** and closes at 30. Crashing the system would cost R$ 5,000; the works (D) are cheaper per day, but have float (7 days before crashing, 5 after): crashing there is money thrown away."),
  [L("O treino precisa do sistema instalado. Ligue as duas tarefas e veja o fim mudar.", "Training needs the installed system. Link the two tasks and watch the end date move."),
   L("Compare o custo por dia das tarefas críticas que podem ser comprimidas com os R$ 3.000 por dia de atraso.", "Compare the cost per day of the critical tasks that can be crashed with the R$ 3,000 per day of delay.")],
  mostrar=["folgas", "custos"])

# ---------- 5. Riscos da implantação (riscos) ----------
LAB_RISCOS = lab(L("Monte o registro de riscos da implantação: classifique, ponha na matriz, responda, dê dono e baixe a exposição para até R$ 21.500", "Build the implementation risk register: classify, place on the matrix, respond, assign owners and bring exposure down to at most R$ 21,500"),
  "riscos",
  {"escala": 5, "orcamento": 10000, "itens": [
     {"id": "r1", "texto": L("O fornecedor pode atrasar a entrega do sistema de senhas", "The supplier may deliver the ticket system late"), "tipo_certo": "risco",
      "prob": 0.4, "valor": 24000, "p_certo": 3, "i_certo": 4, "respostas_ok": ["mitigar", "transferir"],
      "custos": {"mitigar": 2000, "transferir": 1500}, "efeito": {"mitigar": {"prob": 0.1}, "transferir": {"valor": 8000}}},
     {"id": "r2", "texto": L("Atendentes podem voltar ao jeito antigo no primeiro pico", "Agents may slip back to the old way at the first peak"), "tipo_certo": "risco",
      "prob": 0.6, "valor": 30000, "p_certo": 4, "i_certo": 4, "respostas_ok": ["mitigar"],
      "custos": {"mitigar": 4000}, "efeito": {"mitigar": {"prob": 0.15}}},
     {"id": "r3", "texto": L("Chuva forte pode alagar a área da fila externa durante a obra", "Heavy rain may flood the outdoor queue area during the works"), "tipo_certo": "risco",
      "prob": 0.3, "valor": 10000, "p_certo": 2, "i_certo": 2, "respostas_ok": ["aceitar", "mitigar"],
      "custos": {"mitigar": 3000}, "efeito": {"mitigar": {"prob": 0.1}}},
     {"id": "r4", "texto": L("A rampa do terminal foi reprovada na vistoria de ontem", "The terminal ramp failed yesterday's inspection"), "tipo_certo": "problema", "respostas_ok": ["resolver"]},
     {"id": "r5", "texto": L("A Cooperativa de Pescadores pode dividir o custo do totem se puder emitir guias nele", "The Fishers' Cooperative may share the kiosk cost if it can issue permits on it"), "tipo_certo": "oportunidade",
      "prob": 0.4, "valor": 8000, "p_certo": 3, "i_certo": 2, "respostas_ok": ["compartilhar"], "efeito": {"compartilhar": {"prob": 0.8}}},
     {"id": "r6", "texto": L("Uma queda de energia pode derrubar o sistema de senhas no dia da virada", "A power cut may bring down the ticket system on switchover day"), "tipo_certo": "risco",
      "prob": 0.2, "valor": 40000, "p_certo": 2, "i_certo": 5, "respostas_ok": ["mitigar", "transferir"],
      "custos": {"mitigar": 3000, "transferir": 2500}, "efeito": {"mitigar": {"prob": 0.05}, "transferir": {"valor": 15000}}},
     {"id": "r7", "texto": L("Uma norma estadual nova pode exigir identificação biométrica de todo passageiro", "A new state rule may require biometric ID for every passenger"), "tipo_certo": "risco",
      "p_certo": 2, "i_certo": 5, "respostas_ok": ["escalar"]}]},
  [meta(L("Classificar cada item: **risco**, **problema** ou **oportunidade**", "Classify each item: **risk**, **issue** or **opportunity**"), ["classificouCerto"]),
   meta(L("Pôr cada risco e a oportunidade na **matriz** (probabilidade e impacto)", "Place each risk and the opportunity on the **matrix** (probability and impact)"), ["avaliouCerto"]),
   meta(L("Dar a cada item uma **resposta** adequada", "Give each item a suitable **response**"), ["respostasOk"]),
   meta(L("Todo item com **dono**", "Every item with an **owner**"), ["todosComDono"]),
   meta(L("Exposição (VME residual das ameaças + custo das respostas) de até **R$ 21.500**", "Exposure (residual EMV of threats + response costs) of at most **R$ 21,500**"), ["exposicaoAte", 21500])],
  [{"a": "classificar", "id": "r1", "tipo": "risco"}, {"a": "classificar", "id": "r2", "tipo": "risco"}, {"a": "classificar", "id": "r3", "tipo": "risco"},
   {"a": "classificar", "id": "r4", "tipo": "problema"}, {"a": "classificar", "id": "r5", "tipo": "oportunidade"},
   {"a": "classificar", "id": "r6", "tipo": "risco"}, {"a": "classificar", "id": "r7", "tipo": "risco"},
   {"a": "avaliar", "id": "r1", "p": 3, "i": 4}, {"a": "avaliar", "id": "r2", "p": 4, "i": 4}, {"a": "avaliar", "id": "r3", "p": 2, "i": 2},
   {"a": "avaliar", "id": "r5", "p": 3, "i": 2}, {"a": "avaliar", "id": "r6", "p": 2, "i": 5}, {"a": "avaliar", "id": "r7", "p": 2, "i": 5},
   {"a": "responder", "id": "r1", "r": "mitigar"}, {"a": "responder", "id": "r2", "r": "mitigar"}, {"a": "responder", "id": "r3", "r": "aceitar"},
   {"a": "responder", "id": "r4", "r": "resolver"}, {"a": "responder", "id": "r5", "r": "compartilhar"}, {"a": "responder", "id": "r6", "r": "mitigar"},
   {"a": "responder", "id": "r7", "r": "escalar"},
   {"a": "dono", "id": "r1", "quem": "Otter"}, {"a": "dono", "id": "r2", "quem": "Otter"}, {"a": "dono", "id": "r3", "quem": "Davi"},
   {"a": "dono", "id": "r4", "quem": "Davi"}, {"a": "dono", "id": "r5", "quem": "Otter"}, {"a": "dono", "id": "r6", "quem": "Davi"},
   {"a": "dono", "id": "r7", "quem": "Iara"}],
  L("A rampa reprovada já aconteceu: é **problema**, e se resolve. A Cooperativa é **oportunidade** (compartilhar). A norma biométrica foge da alçada do projeto: **escalar** à Mestra Iara. A queda de energia tem probabilidade baixa, mas impacto 5: zona alta, e o nobreak com senha em papel de contingência (mitigar) custa R$ 3.000. A volta ao jeito antigo é o maior VME (R$ 18.000): mitigar com piloto, treino prático e atendentes no desenho. A chuva é baixa: aceitar, com reserva. Resultado: exposição de R$ 38.600 para R$ 20.900, gastando R$ 9.000 do orçamento de R$ 10.000. Transferir o atraso do fornecedor (multa no contrato) também cabe (R$ 21.200).",
    "The failed ramp has already happened: it's an **issue**, and gets resolved. The Cooperative is an **opportunity** (share). The biometric rule is beyond the project's authority: **escalate** to Captain Iara. The power cut has low probability but impact 5: high zone, and a UPS with paper tickets as a fallback (mitigate) costs R$ 3,000. Slipping back to the old way is the largest EMV (R$ 18,000): mitigate with a pilot, hands-on training and agents in the design. Rain is low: accept, with a reserve. Result: exposure from R$ 38,600 to R$ 20,900, spending R$ 9,000 of the R$ 10,000 budget. Transferring the supplier delay (a contract penalty) also fits (R$ 21,200)."),
  [L("Impacto: até R$ 5 mil = 1, até R$ 10 mil = 2, até R$ 20 mil = 3, até R$ 35 mil = 4, acima = 5. Probabilidade pelas faixas da matriz.", "Impact: up to R$ 5k = 1, up to R$ 10k = 2, up to R$ 20k = 3, up to R$ 35k = 4, above = 5. Probability by the matrix bands."),
   L("Gaste a reserva onde o VME é maior ou o impacto é catastrófico; o que não é da alçada do projeto sobe para quem decide.", "Spend the reserve where EMV is largest or impact is catastrophic; what's beyond the project's authority goes up to whoever decides.")],
  mostrar=["vme"])

# ---------- 7. Indicadores antes/depois (painel) ----------
LAB_PAINEL = lab(L("Monte o painel antes/depois do embarque: classifique os indicadores e escolha os 3 que a Mestra Iara vai acompanhar", "Build the boarding before/after dashboard: classify the indicators and pick the 3 Captain Iara will track"),
  "painel",
  {"modo": "indicadores", "escolher": 3, "indicadores": [
     {"id": "espera", "nome": L("Espera na fila no pico das 6h (min)", "Queue wait at the 6 a.m. peak (min)"), "tipo_certo": "consequente", "antes": 25, "depois": 9, "unidade": "min", "melhor": "menor"},
     {"id": "recl", "nome": L("Reclamações por 1.000 passageiros", "Complaints per 1,000 passengers"), "tipo_certo": "consequente", "antes": 12, "depois": 7, "melhor": "menor"},
     {"id": "refeitos", "nome": L("% de bilhetes refeitos por erro", "% of boarding passes redone due to errors"), "tipo_certo": "consequente", "antes": 23, "depois": 10, "unidade": "%", "melhor": "menor"},
     {"id": "prechk", "nome": L("% de passageiros com documento conferido antes do guichê", "% of passengers with ID checked before the desk"), "tipo_certo": "antecedente", "antes": 10, "depois": 60, "unidade": "%", "melhor": "maior"},
     {"id": "vazio", "nome": L("Minutos de guichê vazio no pico", "Minutes of empty desk at the peak"), "tipo_certo": "antecedente", "antes": 40, "depois": 5, "unidade": "min", "melhor": "menor"},
     {"id": "video", "nome": L("Visualizações do vídeo da inauguração", "Views of the opening video"), "tipo_certo": "vaidade", "antes": 0, "depois": 5200, "melhor": "maior"},
     {"id": "reunioes", "nome": L("Reuniões de melhoria realizadas", "Improvement meetings held"), "tipo_certo": "vaidade", "antes": 2, "depois": 14, "melhor": "maior"}]},
  [meta(L("Classificar cada indicador como antecedente, consequente ou vaidade", "Classify each indicator as leading, lagging or vanity"), ["classificouCerto"]),
   meta(L("Escolher **3** indicadores, nenhum de vaidade", "Pick **3** indicators, none of them vanity"), ["escolheuCertos"]),
   meta(L("O painel mostra a espera no pico melhorando entre antes e depois", "The dashboard shows peak wait improving between before and after"), ["melhorou", "espera"])],
  [{"a": "classificar", "id": "espera", "tipo": "consequente"}, {"a": "classificar", "id": "recl", "tipo": "consequente"},
   {"a": "classificar", "id": "refeitos", "tipo": "consequente"}, {"a": "classificar", "id": "prechk", "tipo": "antecedente"},
   {"a": "classificar", "id": "vazio", "tipo": "antecedente"}, {"a": "classificar", "id": "video", "tipo": "vaidade"},
   {"a": "classificar", "id": "reunioes", "tipo": "vaidade"},
   {"a": "escolher", "id": "espera", "v": True}, {"a": "escolher", "id": "refeitos", "v": True}, {"a": "escolher", "id": "prechk", "v": True}],
  L("Visualizações e reuniões contam atividade, não resultado: não mudam nenhuma decisão. Um trio forte junta o resultado que motivou o projeto (espera no pico), a qualidade que o processo novo prometeu (bilhetes refeitos, que no mapa era o %C&A) e um antecedente que avisa antes (documento conferido antes do guichê). Reclamações por 1.000 e guichê vazio também se defendem. E antes de dizer “melhorou”, os mesmos cuidados: mesma temporada, taxas e gráfico de controle.",
    "Views and meetings count activity, not results: they change no decision. A strong trio combines the outcome that motivated the project (peak wait), the quality the new process promised (redone passes, which on the map was %C&A) and a leading indicator that warns early (ID checked before the desk). Complaints per 1,000 and empty desk are defensible too. And before saying “it improved”, the same care: same season, rates and the control chart."),
  [L("Uma contagem de atividade muda alguma decisão sobre a fila?", "Does a count of activity change any decision about the queue?"),
   L("No trio, pelo menos um indicador que avisa antes e um que mostra o resultado.", "In the trio, at least one indicator that warns early and one that shows the outcome.")])

DECISOES = [
  passo_lab(L("Mapa: como é → como será", "Map: as-is → to-be"),
    L("A Mestra Iara entregou a você o atendimento de embarque do Terminal de passageiros. O Davi já desenhou o mapa do como é, com uma etapa fora de ordem. Corrija e desenhe o como será. Este passo é essencial.", "Captain Iara has handed you the Passenger Terminal's boarding service. Davi has already drawn the as-is map, with one step out of order. Fix it and design the to-be. This step is essential."),
    7, LAB_PROCESSO,
    L("Ordem certa, carimbo e redigitação fora, pesagem em paralelo com a conferência e triagem mantida: 38 minutos, 24% de eficiência e 90% de %C&A.", "The right order, stamp and retyping removed, weighing in parallel with the check and triage kept: 38 minutes, 24% efficiency and 90% %C&A."),
    L("O mapa ainda não chegou ao como será: confira a ordem (pesar antes de cobrar), as etapas que o passageiro não pagaria para ter e o que pode acontecer em paralelo, sem tirar a triagem.", "The map hasn't reached the to-be yet: check the order (weigh before charging), the steps the passenger wouldn't pay for and what can happen in parallel, without removing triage.")),
  {"tema": L("Ler o mapa novo", "Reading the new map"), "dimensao": "compreensao",
   "fala": L("Número bonito no mapa não basta. Me diga o que ele quer dizer.", "A nice number on the map isn't enough. Tell me what it means."),
   "enunciado": L("Com o como será, a eficiência do ciclo subiu de 14% para 24%. O Davi comemora e propõe: “ainda tem 76% de desperdício; vamos cortar mais etapas até chegar a 80%”. O que o mapa permite responder a ele?", "With the to-be, cycle efficiency rose from 14% to 24%. Davi celebrates and proposes: “there's still 76% waste; let's cut more steps until we reach 80%”. What does the map let you tell him?"),
   "opcoes": [
     op(L("Que o próximo corte é a triagem, a última etapa sem valor que sobrou no mapa, o que leva a eficiência do ciclo para perto de 30% sem gastar nada", "That the next cut is triage, the last non-value step left on the map, which takes cycle efficiency close to 30% without spending anything at all"), 3,
        L("A triagem é necessária: sem ela, quem chega sem documento só descobre no guichê e volta para a fila. A eficiência sobe no papel e a espera piora.", "Triage is necessary: without it, people arriving without documents only find out at the desk and go back to the queue. Efficiency rises on paper and waiting gets worse.")),
     op(L("Que o que sobra é quase todo fila, que não some tirando etapas: cai com capacidade e menos variação no guichê; 80% não é meta realista com fila", "That what's left is almost all queue, which removing steps won't fix: it falls with capacity and less desk variation; 80% isn't realistic"), 10,
        L("Isso: as etapas restantes são de valor ou necessárias. Os 76% são fila, e fila se trata com as alavancas de Kingman, não com tesoura.", "Right: the remaining steps are value or necessary. The 76% is queue, and queues are treated with Kingman's levers, not scissors.")),
     op(L("Que dá para cortar a conferência de documentos, que é a etapa com a maior espera do mapa e por isso a maior fonte de desperdício", "That the ID check can be cut, since it's the step with the longest wait on the map and therefore the biggest source of waste"), 0,
        L("A conferência é valor e obrigação legal. A espera na frente dela é fila, não a etapa em si: cortar a etapa é cortar o que o passageiro veio fazer.", "The check is value and a legal duty. The wait in front of it is queue, not the step itself: cutting the step means cutting what the passenger came to do."))]},
  passo_lab(L("Cronograma da implantação", "Implementation schedule"),
    L("O Davi fez o cronograma da implantação e garante: “27 dias, sobra folga antes da alta temporada”. O prazo é de 30 dias, e cada dia além custa R$ 3.000 de fila. Confira e ajuste. Este passo é essencial.", "Davi made the implementation schedule and promises: “27 days, with slack to spare before high season”. The deadline is 30 days, and each day over costs R$ 3,000 of queue. Check it and adjust. This step is essential."),
    8, LAB_REDE,
    L("Dependência do treino corrigida, caminho crítico de 32 dias identificado e comprimido no treino por R$ 3.000, fechando em 30 sem gastar fora do caminho crítico.", "Training dependency fixed, the 32-day critical path identified and crashed on training for R$ 3,000, closing at 30 without spending off the critical path."),
    L("O cronograma ainda não fecha: falta a dependência entre sistema e treino, ou a compressão foi cara demais, fora do caminho crítico, ou as críticas não batem.", "The schedule doesn't close yet: the dependency between system and training is missing, or the crashing was too expensive, off the critical path, or the critical tasks don't match.")),
  {"tema": L("E se o fornecedor atrasar?", "What if the supplier is late?"), "dimensao": "compreensao",
   "fala": L("E se o sistema de senhas chegar três dias depois? Não me diga que dá um jeito: me diga quanto custa.", "And if the ticket system arrives three days late? Don't tell me you'll manage: tell me what it costs."),
   "enunciado": L("Com o cronograma ajustado (fim em 30 dias, treino já no mínimo de 3 dias), o fornecedor avisa: o sistema de senhas (C) vai levar 13 dias, não 10. C pode ser comprimido até 8 dias, a R$ 2.500 por dia. A obra (D) custa R$ 1.000 por dia para comprimir. Cada dia além do prazo custa R$ 3.000. O que fazer?", "With the adjusted schedule (end at 30 days, training already at its 3-day minimum), the supplier warns: the ticket system (C) will take 13 days, not 10. C can be crashed down to 8 days, at R$ 2,500 a day. The works (D) cost R$ 1,000 a day to crash. Each day past the deadline costs R$ 3,000. What should you do?"),
   "opcoes": [
     op(L("Comprimir a obra (D) em 2 dias, que é a opção mais barata por dia, e aceitar o dia que sobrar de atraso", "Crash the works (D) by 2 days, the cheapest option per day, and accept whatever day of delay is left"), 0,
        L("D tem folga: comprimir não tira um dia do fim. São R$ 2.000 gastos e os 3 dias de atraso continuam.", "D has float: crashing it takes no day off the end. That's R$ 2,000 spent and the 3 days of delay remain.")),
     op(L("Aceitar os 3 dias de atraso, porque comprimir sempre sai mais caro que esperar e a alta temporada aguenta", "Accept the 3 days of delay, because crashing always costs more than waiting and high season can cope"), 4,
        L("Aqui não: 3 dias de atraso custam R$ 9.000, e recuperá-los custa menos. Aceitar atraso é certo só quando o dia de compressão passa do custo do dia de atraso.", "Not here: 3 days of delay cost R$ 9,000, and recovering them costs less. Accepting delay is right only when a crash day costs more than a delay day.")),
     op(L("Comprimir o sistema (C) de 13 para 10 dias: R$ 7.500, menos que os R$ 9.000 de 3 dias de atraso", "Crash the system (C) from 13 to 10 days: R$ 7,500, less than the R$ 9,000 of 3 days' delay"), 10,
        L("Isso: C está no caminho crítico, a compressão cabe no limite (10 ≥ 8) e cada dia custa R$ 2.500 < R$ 3.000.", "Right: C is on the critical path, the crash fits the limit (10 ≥ 8) and each day costs R$ 2,500 < R$ 3,000."))]},
  passo_lab(L("Riscos da implantação", "Implementation risks"),
    L("A Mestra Iara quer o registro de riscos da implantação antes de liberar o dinheiro: R$ 10.000 de orçamento para respostas. Este passo é essencial.", "Captain Iara wants the implementation risk register before releasing the money: R$ 10,000 of budget for responses. This step is essential."),
    8, LAB_RISCOS,
    L("Problema, oportunidade e riscos separados, matriz certa, respostas na alçada certa (inclusive escalar a norma), dono em tudo e exposição abaixo de R$ 21.500.", "Issue, opportunity and risks told apart, the matrix right, responses at the right level (including escalating the rule), owners on everything and exposure below R$ 21,500."),
    L("O registro ainda não está pronto: confira a classificação (o que já aconteceu?), a posição na matriz, as respostas (o que foge da alçada do projeto?), os donos e a exposição.", "The register isn't ready yet: check the classification (what has already happened?), the matrix position, the responses (what's beyond the project's authority?), the owners and the exposure.")),
  {"tema": L("A farmácia do posto de saúde", "The health centre pharmacy"), "dimensao": "transferencia",
   "fala": L("Agora longe do porto. Fila é fila, mas a causa de cada uma é dela.", "Now away from the port. A queue is a queue, but each one has its own cause."),
   "enunciado": L("A farmácia do posto de saúde de Luma tem 40 minutos de fila. A secretaria quer comprar um sistema de senhas eletrônico de R$ 60.000, “igual ao do porto”, e pede a sua opinião. Como você começaria?", "The Luma health centre pharmacy has a 40-minute queue. The department wants to buy an R$ 60,000 electronic ticket system, “like the port's”, and asks your opinion. How would you start?"),
   "opcoes": [
     op(L("Comprar o sistema de senhas, porque no porto ele organizou a fila, e com fila organizada e senha no painel as pessoas reclamam bem menos da espera", "Buy the ticket system, because at the port it organised the queue, and with an organised queue and tickets on a screen people complain far less about waiting"), 5,
        L("Senha organiza a fila, mas não aumenta a vazão. No porto, a espera caiu por causa do processo e do gargalo, não da senha em si.", "Tickets organise a queue, but don't raise throughput. At the port, waiting fell because of the process and the bottleneck, not the tickets themselves.")),
     op(L("Pôr meta de 5 minutos por atendimento no balcão da farmácia, com placar diário, para os atendentes acelerarem", "Set a 5-minute-per-service target at the pharmacy counter, with a daily scoreboard, so the staff speed up"), 0,
        L("É Goodhart de novo: atendimento pela metade, dúvida sobre o remédio e paciente voltando. A espera sobe.", "It's Goodhart again: half-done service, doubts about the medicine and patients coming back. Waiting rises.")),
     op(L("Medir o como é, achar onde a receita para (talvez a conferência do farmacêutico), explorar esse gargalo sem gastar e só então julgar o sistema", "Measure the as-is, find where the prescription stops (maybe the pharmacist's check), exploit that bottleneck without spending, then judge the system"), 15,
        L("Isso: o mesmo caminho do porto (mapa, gargalo, explorar antes de elevar), sem copiar a solução de lá.", "Right: the same path as at the port (map, bottleneck, exploit before elevating), without copying its solution."))]},
  passo_lab(L("Indicadores antes e depois", "Before and after indicators"),
    L("O salão de embarque novo funciona há um mês. A Mestra Iara quer três indicadores para acompanhar daqui em diante, e o Davi trouxe sete. Este passo é essencial.", "The new boarding hall has been running for a month. Captain Iara wants three indicators to track from now on, and Davi brought seven. This step is essential."),
    7, LAB_PAINEL,
    L("Antecedentes, consequentes e vaidade separados, e um trio sem vaidade que junta resultado e tendência.", "Leading, lagging and vanity told apart, and a vanity-free trio combining outcome and trend."),
    L("O painel ainda não serve para decidir: confira a classificação e tire a vaidade do trio.", "The dashboard isn't fit for deciding yet: check the classification and take vanity out of the trio.")),
  {"tema": L("O bônus da descarga", "The unloading bonus"), "dimensao": "transferencia",
   "fala": L("Quem é medido aprende rápido o que o número quer. Às vezes aprende demais.", "Whoever is measured learns fast what the number wants. Sometimes they learn too much."),
   "enunciado": L("A Cooperativa de Pescadores passou a dar bônus à equipe que descarrega o barco mais rápido. Em duas semanas, a descarga caiu de 35 para 22 minutos, mas as caixas recusadas no mercado por falta de gelo subiram de 2% para 9%. O que você recomenda à Cooperativa?", "The Fishers' Cooperative started paying a bonus to the crew that unloads a boat fastest. In two weeks, unloading fell from 35 to 22 minutes, but crates rejected at market for lack of ice rose from 2% to 9%. What do you recommend to the Cooperative?"),
   "opcoes": [
     op(L("Comemorar a descarga 37% mais rápida e tratar as recusas como variação das primeiras semanas, que deve voltar ao normal sozinha", "Celebrate 37% faster unloading and treat the rejections as early-week variation that should settle back to normal by itself within a month"), 0,
        L("As recusas subiram junto com o bônus: é sinal com causa provável, não ruído. E cada caixa recusada é pescado perdido.", "Rejections rose along with the bonus: it's a signal with a likely cause, not noise. And every rejected crate is lost fish.")),
     op(L("Medir tempo de descarga e % de caixas recusadas como par, premiar a Cooperativa toda pelo pescado aceito e ver onde o gelo ficou para trás", "Track unloading time and % of rejected crates as a pair, reward the whole Cooperative for accepted fish and find where the ice got skipped"), 15,
        L("Isso: par que se equilibra, meta no resultado que importa (pescado aceito) e investigação da causa, sem caça a culpados.", "Right: a balancing pair, a target on the outcome that matters (accepted fish) and looking for the cause, without hunting for culprits.")),
     op(L("Manter o bônus pela velocidade e acrescentar uma fiscalização surpresa do gelo, com multa para a equipe flagrada com caixas sem gelo suficiente", "Keep the speed bonus and add surprise ice inspections, with a fine for any crew caught with crates that don't have enough ice in them"), 6,
        L("Segura parte do estrago, mas mantém o incentivo errado e transforma a descarga num jogo de gato e rato.", "It contains some of the damage, but keeps the wrong incentive and turns unloading into a game of cat and mouse."))]},
  {"tema": L("Por que não só mais um atendente?", "Why not just one more agent?"), "dimensao": "justificativa",
   "fala": L("Explique para mim como se eu fosse a Prefeitura: por que não contratar e pronto?", "Explain it to me as if I were City Hall: why not just hire and be done?"),
   "enunciado": L("Na apresentação final, a Mestra Iara pergunta: “por que não colocaram simplesmente mais um atendente, em vez de mexer no processo inteiro?”. Qual justificativa você dá?", "At the final presentation, Captain Iara asks: “why didn't you just add one more agent, instead of changing the whole process?”. Which justification do you give?"),
   "opcoes": [
     op(L("Mais um atendente baixa a utilização, mas não tira o carimbo, a redigitação nem os bilhetes refeitos; o processo novo levou o tempo de atravessamento de 65 para 38 min e o erro de 23% para 10% sem custo fixo; se o pico estourar, elevamos com dado na mão", "One more agent lowers utilisation, but doesn't remove the stamp, the retyping or the redone passes; the new process took lead time from 65 to 38 min and errors from 23% to 10% with no fixed cost; if the peak overflows, we elevate with data in hand"), 10,
        L("Isso: compara as duas alavancas com números, mostra o que cada uma resolve e deixa a porta aberta para elevar depois de explorar.", "Right: it compares both levers with numbers, shows what each one fixes and leaves the door open to elevate after exploiting.")),
     op(L("Porque contratar é sempre mais caro do que qualquer mudança de processo, e o porto precisa economizar em pessoal neste ano", "Because hiring is always more expensive than any process change, and the port needs to save on staff this year"), 3,
        L("Nem sempre: às vezes a alavanca certa é capacidade. A justificativa precisa ser do caso, com números, não uma regra geral.", "Not always: sometimes the right lever is capacity. The justification must be about the case, with numbers, not a general rule.")),
     op(L("Porque o Lean proíbe aumentar o quadro de pessoal antes de eliminar todos os oito desperdícios do processo", "Because Lean forbids adding staff before eliminating all eight wastes from the process"), 0,
        L("Lean não proíbe nada disso e não é sobre cortar ou travar gente. A ordem certa (explorar antes de elevar) é um critério, não uma lei.", "Lean forbids nothing of the sort and isn't about cutting or freezing headcount. The right order (exploit before elevate) is a criterion, not a law."))]},
  {"tema": L("O parágrafo final do relatório", "The report's final paragraph"), "dimensao": "justificativa",
   "fala": L("Último passo. Escreva o que você assinaria daqui a seis meses.", "Last step. Write what you'd sign six months from now."),
   "enunciado": L("A Mestra Iara pede o parágrafo final do relatório, que vai para a Prefeitura e para a Associação. Qual você assina?", "Captain Iara asks for the report's final paragraph, which goes to City Hall and the Association. Which one do you sign?"),
   "opcoes": [
     op(L("“Projeto concluído com sucesso: a espera caiu 64% já no primeiro mês e o problema do embarque está resolvido. A equipe foi dissolvida e o processo não precisa mais de acompanhamento.”", "“Project successfully completed: waiting fell 64% in the very first month and the boarding problem is solved. The team has been disbanded and the process needs no further monitoring.”"), 2,
        L("Confunde entrega com benefício e solta o processo sem dono: em seis meses, ninguém saberá se a melhora se sustentou.", "It confuses delivery with benefit and lets the process go without an owner: in six months, nobody will know whether the improvement held.")),
     op(L("“Entregamos no prazo, com R$ 3.000 de compressão. O primeiro mês é promissor, mas só vira benefício se seguir fora da variação comum aos 3 e 6 meses. A Otter é dona do processo e do gráfico da espera; os riscos residuais seguem no registro da operação.”", "“We delivered on time, with R$ 3,000 of crashing. The first month is promising, but it only becomes a benefit if it stays outside common variation at 3 and 6 months. Otter owns the process and the wait chart; residual risks stay in the operations register.”"), 10,
        L("Isso: diz o que foi entregue, o que ainda não está provado, quem cuida e o que fica de risco. É um parágrafo que se sustenta daqui a seis meses.", "Right: it says what was delivered, what isn't proven yet, who looks after it and what risk remains. It's a paragraph that will still stand six months from now.")),
     op(L("“O projeto atrasou por culpa do fornecedor do sistema e de atendentes que demoraram a aprender. Mesmo assim, a espera caiu, o que mostra que o desenho estava certo desde o começo.”", "“The project ran late because of the system supplier and agents who were slow to learn. Even so, waiting fell, which shows the design was right from the start.”"), 0,
        L("Culpa no relatório esconde as causas no sistema e ensina a esconder erro. E o prazo foi cumprido com a compressão: a frase nem é verdadeira.", "Blame in the report hides causes in the system and teaches people to hide mistakes. And the deadline was met with crashing: the sentence isn't even true."))]},
]

for k, d in enumerate(DECISOES):
    if "opcoes" in d:
        d["opcoes"] = girar(k, d["opcoes"])

PROJETO = {
  "id": "projeto-final", "minimo": 80, "quem": "iara",
  "titulo": L("O atendimento do porto, antes e depois", "Port service, before and after"),
  "cenario": L("A Mestra Iara entregou a você o atendimento de embarque do Terminal de passageiros de Luma: 65 minutos entre chegar e embarcar, um carimbo que ninguém sabe para que serve e um em cada quatro bilhetes refeito. A alta temporada começa em 30 dias. Você vai mapear o processo como é e desenhar o como será, planejar a implantação, tratar os riscos dela e escolher os indicadores que vão dizer, com honestidade, se melhorou. No fim, ela dá o parecer.",
               "Captain Iara has handed you the boarding service at Luma's Passenger Terminal: 65 minutes between arriving and boarding, a stamp nobody can explain and one in four boarding passes redone. High season starts in 30 days. You'll map the process as it is and design the to-be, plan the implementation, deal with its risks and choose the indicators that will say, honestly, whether it improved. At the end, she gives her assessment."),
  "como": L("São dez passos: quatro laboratórios nos aparelhos (mapa do processo, cronograma, riscos e painel) e seis decisões. A nota, de 0 a 100, mede se você entendeu o caso, fez nos aparelhos, levou o que aprendeu para situações novas e soube justificar. Passa com 80 **e** com os quatro laboratórios cumpridos: um erro grave não se compensa com outros acertos. Dá para refazer, e vale a melhor nota.",
            "There are ten steps: four labs on the devices (process map, schedule, risks and dashboard) and six decisions. The score, from 0 to 100, measures whether you understood the case, did it on the devices, took what you learned to new situations and could justify it. You pass with 80 **and** all four labs met: a serious mistake isn't offset by other right answers. You can redo it, and your best score counts."),
  "decisoes": DECISOES,
}

_tot = sum(d.get("pontos") or max(o["pontos"] for o in d["opcoes"]) for d in DECISOES)
assert _tot == 100, _tot
_dims = {}
for d in DECISOES:
    _dims[d["dimensao"]] = _dims.get(d["dimensao"], 0) + (d.get("pontos") or max(o["pontos"] for o in d["opcoes"]))
assert _dims == {"compreensao": 20, "aplicacao": 30, "transferencia": 30, "justificativa": 20}, _dims
