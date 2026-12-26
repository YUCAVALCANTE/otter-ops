"""Ato 1 · Descobrir: mundos 1 (Scope), 2 (Plan) e 3 (Schedule). Projeto: Reforma do Cais 3, Porto de Luma."""
from conteudo import *

M = []

# ---------- peças reaproveitadas ----------
# EAP do Cais 3 (mundo 2): peças e árvore certa
def pecas_eap(extra=None):
    p = [
        {"id": "plataforma", "nome": L("Plataforma de 80 m", "80 m deck"), "tipo": "entrega", "pai_certo": "cais3"},
        {"id": "eletrica", "nome": L("Rede elétrica e iluminação", "Power and lighting"), "tipo": "entrega", "pai_certo": "cais3"},
        {"id": "acessos", "nome": L("Rampa e acessos", "Ramp and access"), "tipo": "entrega", "pai_certo": "cais3"},
        {"id": "gestao", "nome": L("Gerenciamento do projeto", "Project management"), "tipo": "entrega", "pai_certo": "cais3"},
        {"id": "demolicao", "nome": L("Demolição do deck antigo", "Old deck demolition"), "tipo": "pacote", "pai_certo": "plataforma"},
        {"id": "estacas", "nome": L("Estacas", "Piles"), "tipo": "pacote", "pai_certo": "plataforma"},
        {"id": "vigas", "nome": L("Vigas e laje", "Beams and slab"), "tipo": "pacote", "pai_certo": "plataforma"},
        {"id": "cabos", "nome": L("Cabos e quadros elétricos", "Cables and switchboards"), "tipo": "pacote", "pai_certo": "eletrica"},
        {"id": "postes", "nome": L("Postes e luminárias", "Poles and lamps"), "tipo": "pacote", "pai_certo": "eletrica"},
        {"id": "rampa", "nome": L("Rampa acessível e guarda-corpos", "Accessible ramp and guardrails"), "tipo": "pacote", "pai_certo": "acessos"},
        {"id": "relatorios", "nome": L("Relatórios, medições e reuniões", "Reports, progress measurement and meetings"), "tipo": "pacote", "pai_certo": "gestao"},
    ]
    return p + (extra or [])

def nos_eap_certos():
    return [{"id": x["id"], "pai": x["pai_certo"]} for x in pecas_eap()]

RAIZ_CAIS = {"id": "cais3", "nome": L("Reforma do Cais 3", "Pier 3 renovation")}

# rede do Cais 3 (mundo 3), números da revisão do especialista
def tarefas_cais(dur=None, comprimir=None):
    base = [
        ("A", "Mobilização do canteiro", "Site mobilisation", 5),
        ("B", "Demolição do deck antigo", "Old deck demolition", 10),
        ("C", "Cravação das estacas (guindaste)", "Pile driving (crane)", 15),
        ("D", "Encomenda e fabricação das vigas", "Beam order and fabrication", 20),
        ("E", "Montagem das vigas e laje", "Beam and slab assembly", 10),
        ("F", "Rede elétrica", "Power network", 8),
        ("G", "Pavimento e sinalização", "Paving and markings", 6),
        ("H", "Comissionamento e prova de carga", "Commissioning and load test", 4),
    ]
    out = []
    for i, pt, en, d in base:
        t = {"id": i, "nome": L(pt, en), "dur": (dur or {}).get(i, d)}
        if comprimir and i in comprimir:
            t["comprimir"] = comprimir[i]
        out.append(t)
    return out

def deps_cais(sem=()):
    lista = [("A", "B"), ("B", "C"), ("A", "D"), ("C", "E"), ("D", "E"), ("B", "F"), ("E", "G"), ("G", "H"), ("F", "H")]
    return [{"de": a, "para": b, "tipo": "TI", "def": 0} for a, b in lista if (a, b) not in sem]


# ======================= Mundo 1 · Scope (Capitania) =======================
M.append(missao("m01a", 1, L("Por que este projeto existe?", "Why does this project exist?"), "otter",
  L("A Prefeitura de Luma aprovou R$ 1,2 milhão para reformar o Cais 3, interditado para barcos acima de 20 toneladas desde março. Davi passou a noite escrevendo o “termo de abertura”: três páginas de tarefas, de “demolir o deck” a “comprar parafusos”. A Otter leu tudo e fez só duas perguntas: “por que estamos fazendo isso?” e “como vamos saber que acabou?”. Sem essas respostas, ninguém na Capitania sabe dizer se a reforma deu certo.",
    "Luma City Hall approved R$ 1.2 million to renovate Pier 3, closed to boats over 20 tonnes since March. Davi spent the night writing the “project charter”: three pages of tasks, from “demolish the deck” to “buy bolts”. Otter read it all and asked just two questions: “why are we doing this?” and “how will we know it's finished?”. Without those answers, nobody at the Harbour Office can say whether the renovation worked."),
  L("Um **projeto** é um esforço **temporário** para criar um resultado **único**: tem começo, fim e um objetivo que, uma vez alcançado, encerra o trabalho. Uma **operação** é o trabalho contínuo e repetitivo que mantém o porto funcionando todo dia. Reformar o Cais 3 é projeto; atender as cargas no cais depois da reforma é operação. Os dois se encontram na **passagem para a operação**: o projeto só termina bem quando quem vai usar o resultado o recebe e consegue tocá-lo.\n"
    "Todo projeto nasce de um **termo de abertura**, assinado pelo **patrocinador** (quem paga e responde pelo resultado). O termo **autoriza** o projeto e dá ao gerente autoridade para usar recursos. Um bom termo traz:\n"
    "- a **justificativa de negócio**: o problema ou a oportunidade, em números, e o benefício esperado;\n"
    "- o **objetivo mensurável**: o que muda, quanto, até quando e com quanto dinheiro;\n"
    "- os **entregáveis principais**, os **marcos resumidos**, o **orçamento resumido**, os riscos de alto nível e os **critérios de sucesso**.\n"
    "**Entregável** é um resultado verificável, que se descreve com substantivo: plataforma reconstruída, laudo aprovado. **Atividade** é o trabalho que produz o entregável, descrito com verbo: demolir, concretar, alugar. O termo fala de entregáveis; as atividades vão para o cronograma, depois.\n"
    "A justificativa não é enfeite de capa. Ela é a régua de todas as decisões seguintes: se o benefício deixar de existir no meio do caminho (por exemplo, a Cooperativa muda de porto), o projeto deve ser revisto ou encerrado. Projeto que não se paga é só gasto organizado.",
    "A **project** is a **temporary** effort to create a **unique** result: it has a start, an end and an objective that, once reached, closes the work. An **operation** is the ongoing, repetitive work that keeps the port running every day. Renovating Pier 3 is a project; handling cargo on the pier after the renovation is operations. The two meet at the **transition to operations**: a project only ends well when whoever will use the result receives it and can run it.\n"
    "Every project is born from a **project charter**, signed by the **sponsor** (who pays and answers for the result). The charter **authorises** the project and gives the manager authority to use resources. A good charter includes:\n"
    "- the **business case**: the problem or opportunity, in numbers, and the expected benefit;\n"
    "- the **measurable objective**: what changes, by how much, by when and for how much money;\n"
    "- the **main deliverables**, **summary milestones**, **summary budget**, high-level risks and **success criteria**.\n"
    "A **deliverable** is a verifiable result, described with a noun: rebuilt deck, approved report. An **activity** is the work that produces the deliverable, described with a verb: demolish, pour, hire. The charter talks about deliverables; activities go into the schedule, later.\n"
    "The business case isn't cover decoration. It is the yardstick for every later decision: if the benefit disappears halfway (say, the Cooperative moves to another port), the project should be reviewed or closed. A project that doesn't pay off is just organised spending."),
  [termo(L("Termo de abertura", "Project charter"), L("Documento assinado pelo patrocinador que autoriza o projeto, nomeia o gerente e resume justificativa, objetivo, entregáveis, marcos e orçamento.", "Document signed by the sponsor that authorises the project, names the manager and summarises business case, objective, deliverables, milestones and budget.")),
   termo(L("Justificativa de negócio", "Business case"), L("O porquê do projeto em números: o problema ou a oportunidade e o benefício esperado comparado ao custo.", "The project's why, in numbers: the problem or opportunity and the expected benefit compared with the cost.")),
   termo(L("Entregável", "Deliverable"), L("Resultado verificável que o projeto entrega (substantivo). A atividade é o trabalho que o produz (verbo).", "Verifiable result the project delivers (a noun). The activity is the work that produces it (a verb).")),
   termo(L("Patrocinador", "Sponsor"), L("Quem financia o projeto, responde pelo benefício e decide o que está acima da autoridade do gerente.", "Whoever funds the project, answers for the benefit and decides what is above the manager's authority."))],
  [classificar(L("A Capitania tem muito trabalho na fila. O que é projeto e o que é operação?", "The Harbour Office has a lot of work queued. What is a project and what is operations?"),
     [("proj", L("Projeto (temporário, resultado único)", "Project (temporary, unique result)")), ("oper", L("Operação (contínua, repetitiva)", "Operations (ongoing, repetitive)"))],
     [(L("Reformar o Cais 3 para barcos de 60 t", "Renovate Pier 3 for 60 t boats"), "proj"),
      (L("Pesar os contêineres na balança, todos os dias", "Weigh containers on the scale, every day"), "oper"),
      (L("Implantar pela primeira vez o agendamento de atracação", "Roll out berth booking for the first time"), "proj"),
      (L("Dragagem de manutenção feita todo ano no mesmo trecho, pela mesma equipe e com o mesmo método", "Maintenance dredging done every year on the same stretch, by the same crew, with the same method"), "oper"),
      (L("Conferir a documentação de cada carga no balcão", "Check each cargo's paperwork at the counter"), "oper"),
      (L("Organizar a cerimônia de inauguração do cais reformado", "Organise the opening ceremony of the renovated pier"), "proj"),
      (L("Treinar as equipes no novo processo de embarque, uma única vez, antes da reabertura", "Train crews on the new boarding process, once, before reopening"), "proj")],
     L("O teste é: **tem fim e um resultado que não existia?** Então é projeto. Se repete do mesmo jeito sem data para acabar, é operação, mesmo que seja grande e cara como a dragagem anual. O treinamento único é projeto; quando virar rotina para cada novato, passa a ser operação.",
       "The test is: **does it have an end and a result that didn't exist before?** Then it's a project. If it repeats the same way with no end date, it's operations, even when it's big and expensive like the yearly dredging. The one-off training is a project; once it becomes routine for every new hire, it turns into operations."),
     [L("Pergunte: quando isso termina, alguma coisa nova passou a existir?", "Ask: when this ends, does something new exist?"),
      L("Repetição com o mesmo método e sem data de fim indica operação, por maior que seja.", "Repetition with the same method and no end date points to operations, however big.")]),
   lab(L("Arrume o rascunho do Davi: separe justificativa, objetivo, entregáveis e as atividades que nem deviam estar no termo", "Sort Davi's draft: separate business case, objective, deliverables and the activities that shouldn't even be in the charter"),
     "quadro",
     {"titulo": L("Termo de abertura do Cais 3: rascunho do Davi", "Pier 3 charter: Davi's draft"), "modo": "livre",
      "colunas": [{"id": "rascunho", "nome": L("Rascunho do Davi", "Davi's draft")},
                  {"id": "just", "nome": L("Justificativa de negócio", "Business case")},
                  {"id": "obj", "nome": L("Objetivo mensurável", "Measurable objective")},
                  {"id": "entr", "nome": L("Entregável", "Deliverable")},
                  {"id": "ativ", "nome": L("Atividade: vai para o cronograma", "Activity: goes into the schedule")}],
      "cartoes": [
        {"id": "c1", "col": "rascunho", "texto": L("Desde março o Cais 3 só recebe barcos de até 20 t; a Cooperativa desvia descargas e perde R$ 40.000 por mês", "Since March Pier 3 only takes boats up to 20 t; the Cooperative diverts landings and loses R$ 40,000 a month")},
        {"id": "c2", "col": "rascunho", "texto": L("Reparos emergenciais no deck velho custam R$ 8.000 por mês à Capitania", "Emergency repairs on the old deck cost the Harbour Office R$ 8,000 a month")},
        {"id": "c3", "col": "rascunho", "texto": L("Reabrir o Cais 3 para barcos de até 60 t até 30/11, gastando no máximo R$ 1,2 milhão", "Reopen Pier 3 for boats up to 60 t by 30 Nov, spending at most R$ 1.2 million")},
        {"id": "c4", "col": "rascunho", "texto": L("Plataforma de concreto de 80 m reconstruída", "80 m concrete deck rebuilt")},
        {"id": "c5", "col": "rascunho", "texto": L("Laudo de prova de carga aprovado pela Capitania", "Load test report approved by the Harbour Office")},
        {"id": "c6", "col": "rascunho", "texto": L("Rede elétrica e iluminação do cais instaladas", "Pier power and lighting installed")},
        {"id": "c7", "col": "rascunho", "texto": L("Demolir o deck de madeira antigo", "Demolish the old timber deck")},
        {"id": "c8", "col": "rascunho", "texto": L("Alugar o guindaste das estacas", "Hire the pile crane")},
        {"id": "c9", "col": "rascunho", "texto": L("Reunir a Turma da Solda na segunda às 7h", "Gather the Welding Crew on Monday at 7 am")}]},
     [meta(L("A **justificativa** tem os dois fatos em reais (c1, c2)", "The **business case** holds both facts in reais (c1, c2)"), ["todosEm", {"c1": "just", "c2": "just"}]),
      meta(L("O **objetivo** diz o quê, quanto, até quando e com quanto dinheiro", "The **objective** says what, how much, by when and for how much money"), ["em", "c3", "obj"]),
      meta(L("Os três **entregáveis** estão juntos", "The three **deliverables** are together"), ["todosEm", {"c4": "entr", "c5": "entr", "c6": "entr"}]),
      meta(L("As **atividades** saíram do termo e esperam o cronograma", "The **activities** left the charter and wait for the schedule"), ["todosEm", {"c7": "ativ", "c8": "ativ", "c9": "ativ"}])],
     [{"a": "mover", "id": "c1", "col": "just"}, {"a": "mover", "id": "c2", "col": "just"}, {"a": "mover", "id": "c3", "col": "obj"},
      {"a": "mover", "id": "c4", "col": "entr"}, {"a": "mover", "id": "c5", "col": "entr"}, {"a": "mover", "id": "c6", "col": "entr"},
      {"a": "mover", "id": "c7", "col": "ativ"}, {"a": "mover", "id": "c8", "col": "ativ"}, {"a": "mover", "id": "c9", "col": "ativ"}],
     L("Das nove linhas do Davi, só duas explicam **por que** gastar R$ 1,2 milhão (R$ 48.000 por mês perdidos ou gastos à toa), uma diz **o que é sucesso** e três descrevem **o que será entregue e verificado**. As outras três são atividades: importantes, mas detalhe de execução. Num termo de abertura, elas escondem o que a Mestra Iara precisa ver para assinar.",
       "Of Davi's nine lines, only two explain **why** spend R$ 1.2 million (R$ 48,000 a month lost or wasted), one says **what success is** and three describe **what will be delivered and checked**. The other three are activities: important, but execution detail. In a charter, they hide what Captain Iara needs to see before signing."),
     [L("Verbo no começo costuma ser atividade; substantivo verificável costuma ser entregável.", "A verb up front usually means activity; a verifiable noun usually means deliverable."),
      L("Só uma linha tem prazo e teto de gasto juntos. As linhas com “R$ por mês” são o porquê.", "Only one line has a deadline and a spending cap together. The “R$ a month” lines are the why.")],
     permite=["mover"], ajuda=L("Toque num cartão (ou Tab e Enter) para pegá-lo e escolha em “Levar para” a coluna certa. Errou? É só pegar o cartão de novo.", "Tap a card (or Tab and Enter) to pick it up and choose the right column under “Take to”. Wrong? Just pick the card up again.")),
   numero(L("Com o cais reaberto, a Cooperativa volta a faturar os R$ 40.000 mensais e a Capitania deixa de gastar R$ 8.000 por mês em reparos. A reforma custa R$ 1.200.000. Em quantos meses de operação o benefício paga o investimento (payback simples, sem juros)? Responda em meses inteiros.", "With the pier reopened, the Cooperative earns back its R$ 40,000 a month and the Harbour Office stops spending R$ 8,000 a month on repairs. The renovation costs R$ 1,200,000. After how many months of operation does the benefit pay back the investment (simple payback, no interest)? Answer in whole months."),
     25, L("Benefício mensal = 40.000 + 8.000 = **R$ 48.000**. Payback = 1.200.000 ÷ 48.000 = **25 meses**. Dois cuidados de profissional: o relógio só começa quando o cais reabre (com 6 meses de obra, são 31 meses a partir de hoje), e o payback simples ignora o valor do dinheiro no tempo. Ele serve para comparar e para alertar, não para decidir sozinho.",
       "Monthly benefit = 40,000 + 8,000 = **R$ 48,000**. Payback = 1,200,000 ÷ 48,000 = **25 months**. Two professional caveats: the clock only starts when the pier reopens (with 6 months of works, that's 31 months from today), and simple payback ignores the time value of money. It's good for comparing and warning, not for deciding on its own."),
     [L("Some os dois benefícios mensais antes de dividir.", "Add both monthly benefits before dividing."),
      L("Investimento ÷ benefício por mês.", "Investment ÷ benefit per month.")],
     unidade=L("meses", "months"), tolerancia=0.01),
   escolha(L("Davi propôs três redações para o objetivo do termo. Qual deixa a Mestra Iara verificar, no fim, se o projeto deu certo?", "Davi drafted three wordings for the charter's objective. Which one lets Captain Iara check, at the end, whether the project succeeded?"),
     [(L("Reabrir o Cais 3 para barcos de até 60 t até 30/11, gastando no máximo R$ 1,2 milhão", "Reopen Pier 3 for boats up to 60 t by 30 Nov, spending at most R$ 1.2 million"), True,
       L("Isso: tem o resultado (60 t), o prazo e o teto de custo. Dá para responder sim ou não no último dia.", "Right: it has the result (60 t), the deadline and the cost cap. You can answer yes or no on the last day.")),
      (L("Modernizar o Cais 3 com a melhor qualidade possível, para orgulho de todo o Porto de Luma", "Modernise Pier 3 with the best possible quality, to the pride of the whole Port of Luma"), False,
       L("“Melhor qualidade possível” não tem fim nem medida: qualquer resultado pode ser chamado de sucesso ou de fracasso.", "“Best possible quality” has no end and no measure: any result can be called a success or a failure.")),
      (L("Demolir o deck velho, cravar estacas novas, montar as vigas e entregar a obra até novembro", "Demolish the old deck, drive new piles, assemble the beams and hand over the works by November"), False,
       L("É uma lista de atividades. Dá para fazer tudo isso e o cais ainda não aguentar 60 t: o objetivo é o resultado, não o trabalho.", "That's a list of activities. You could do all of it and the pier still not hold 60 t: the objective is the result, not the work."))],
     L("Objetivo bom é **verificável**: diz o que muda, quanto, até quando e com quanto dinheiro. Se duas pessoas podem discordar sobre se foi atingido, ele ainda não está pronto para o termo.",
       "A good objective is **verifiable**: it says what changes, by how much, by when and for how much money. If two people could disagree on whether it was met, it isn't ready for the charter yet."),
     [L("Imagine o dia 30/11: qual frase permite dizer “sim, conseguimos” sem discussão?", "Picture 30 Nov: which sentence lets you say “yes, we did it” without argument?"),
      L("Procure resultado, prazo e teto de custo na mesma frase.", "Look for result, deadline and cost cap in the same sentence.")])],
  escolha(L("Uma clínica de bairro quer “informatizar o atendimento”. O diretor mandou a lista dos 12 computadores a comprar e pediu para começar na segunda. O que um bom gerente pede antes de começar?", "A neighbourhood clinic wants to “computerise patient service”. The director sent a list of 12 computers to buy and asked to start on Monday. What does a good manager ask for before starting?"),
     [(L("Um cronograma detalhado, dia a dia, de cada técnico que vai instalar as máquinas, para não perder tempo", "A detailed day-by-day schedule for each technician installing the machines, so no time is wasted"), False,
       L("Cronograma detalhado vem depois. Sem saber o porquê, você pode instalar tudo no prazo e não resolver nada.", "A detailed schedule comes later. Without knowing why, you can install everything on time and solve nothing.")),
      (L("O porquê em números e um objetivo verificável, como baixar a espera de 50 para 20 minutos até junho, assinado por quem patrocina", "The why in numbers and a verifiable objective, like cutting the wait from 50 to 20 minutes by June, signed by the sponsor"), True,
       L("Isso: com justificativa e objetivo medidos, dá para decidir se 12 computadores são a resposta, ou se o problema é outro.", "Right: with a measured case and objective, you can decide whether 12 computers are the answer, or whether the problem is something else.")),
      (L("Três orçamentos de fornecedores de computador, com prazo de entrega e garantia, já que a compra é a maior parte do custo do projeto", "Three quotes from computer suppliers, with delivery times and warranty, since the purchase is the biggest part of the project's cost"), False,
       L("Cotar é útil, mas pressupõe que comprar é a solução. A lista de compras não diz o que precisa melhorar.", "Quoting helps, but it assumes buying is the solution. A shopping list doesn't say what needs to improve."))],
     L("Uma lista de compras não é um termo de abertura. Antes de qualquer tarefa: **por que** (justificativa em números), **o que é sucesso** (objetivo verificável) e **quem autoriza** (patrocinador).",
       "A shopping list isn't a charter. Before any task: **why** (business case in numbers), **what success is** (verifiable objective) and **who authorises** (sponsor)."),
     [L("O que faz alguém dizer, em junho, que o projeto valeu a pena?", "What would make someone say in June that the project was worth it?"),
      L("Computador é meio; espera menor é fim.", "Computers are the means; a shorter wait is the end.")]),
  L("Antes da primeira tarefa, o termo de abertura responde: **por que** (justificativa em números), **o que é sucesso** (objetivo verificável) e **quem autoriza** (patrocinador). Atividade fica para o cronograma.",
    "Before the first task, the charter answers: **why** (business case in numbers), **what success is** (verifiable objective) and **who authorises** (sponsor). Activities wait for the schedule."),
  [escolha(L("No quarto mês da reforma, a Cooperativa anuncia que vai trocar de porto de vez. O que a justificativa de negócio pede?", "In the fourth month of works, the Cooperative announces it is moving to another port for good. What does the business case call for?"),
     [(L("Terminar a obra do jeito planejado, porque o termo já foi assinado e mudar agora seria perder o que já foi gasto", "Finish the works as planned, because the charter is signed and changing now would waste what's already spent"), False,
       L("O dinheiro já gasto não volta em nenhum cenário. A decisão olha o que ainda falta gastar contra o benefício que ainda existe.", "Money already spent won't come back in any scenario. The decision weighs what's left to spend against the benefit that still exists.")),
      (L("Levar o caso ao patrocinador para rever ou encerrar o projeto, já que o principal benefício deixou de existir", "Take the case to the sponsor to review or close the project, since the main benefit no longer exists"), True,
       L("Isso: a justificativa é conferida ao longo do projeto. Sem benefício, continuar é desperdício, e quem decide é o patrocinador.", "Right: the business case is checked throughout the project. With no benefit, carrying on is waste, and the sponsor decides.")),
      (L("Acelerar a obra para terminar antes que a Cooperativa vá embora e assim manter a receita prometida", "Speed up the works to finish before the Cooperative leaves and so keep the promised revenue"), False,
       L("A Cooperativa já decidiu sair. Acelerar gasta mais para entregar um benefício que não vai acontecer.", "The Cooperative has already decided to leave. Speeding up spends more to deliver a benefit that won't happen."))],
     L("A justificativa de negócio vale o projeto inteiro, não só na assinatura. Mudou o benefício, o patrocinador decide se o projeto continua, muda ou para. Ignore o custo já afundado.",
       "The business case holds for the whole project, not only at signing. If the benefit changes, the sponsor decides whether the project continues, changes or stops. Ignore sunk cost."),
     [L("O dinheiro gasto até aqui volta se você parar? E se continuar?", "Does the money spent so far come back if you stop? And if you carry on?"),
      L("Quem decide o que está acima da autoridade do gerente?", "Who decides what is above the manager's authority?")])],
  resumo=L("Davi escreveu um termo de abertura de três páginas de tarefas; a Otter pergunta por que o projeto existe.", "Davi wrote a three-page charter full of tasks; Otter asks why the project exists."),
  aparte=("iara", L("Quem assina o termo sou eu, em nome da Prefeitura, que paga a reforma. Termo sem justificativa é lista de compras: quero o porquê, em reais, antes de assinar.", "I'm the one who signs the charter, on behalf of City Hall, which pays for the refit. A charter without a business case is a shopping list: I want the why, in reais, before I sign."))))

M.append(missao("m01b", 1, L("Pronto é o quê?", "What does “done” mean?"), "davi",
  L("Davi escreveu o escopo do Cais 3 numa linha só: “cais forte, bonito e bem iluminado”. A Cooperativa de Pescadores leu e entendeu “cabem dois barcos de 60 t ao mesmo tempo”; a Prefeitura entendeu “com rampa para cadeira de rodas”; a Turma do Concreto entendeu “igual ao de antes, só que novo”. Três leitores, três obras diferentes, e um orçamento só. A Otter devolveu o papel: “Davi, no último dia, como a Mestra Iara vai saber se está pronto?”.",
    "Davi wrote Pier 3's scope in a single line: “strong, good-looking, well-lit pier”. The Fishers' Cooperative read it as “two 60 t boats fit at once”; City Hall read “with a wheelchair ramp”; the Concrete Crew read “same as before, just new”. Three readers, three different builds, and one budget. Otter handed the paper back: “Davi, on the last day, how will Captain Iara know it's done?”."),
  L("Um **requisito** é uma necessidade de alguém: “atracar dois barcos de 60 t ao mesmo tempo”. O **escopo** é a resposta do projeto: os entregáveis escolhidos para atender aos requisitos aprovados. Nem todo requisito vira escopo, e todo item do escopo precisa vir de algum requisito. A **matriz de rastreabilidade** liga cada requisito a quem o pediu, ao entregável que o atende e ao teste que prova isso. Requisito sem entregável é lacuna (ou exclusão a escrever); entregável sem requisito é enfeite.\n"
    "A **declaração do escopo** detalha o que o termo resumiu:\n"
    "- **Critérios de aceite**: como provar que está pronto. Bom critério é **mensurável** e tem **método**: “iluminância média de 20 lux, medida com luxímetro em 10 pontos, nenhum abaixo de 10”. “Bem iluminado” não é critério.\n"
    "- **Exclusões**: o que o projeto **não** faz, por escrito. Evitam o “achei que estava incluído” no dia da entrega.\n"
    "- **Premissas**: o que se assume verdadeiro sem certeza (“o Estaleiro Maré Alta entrega as vigas em 20 dias”). Toda premissa tem dono e data para ser confirmada, porque premissa falsa vira risco.\n"
    "- **Restrições**: limites impostos de fora, que a equipe não escolhe (teto de R$ 1,2 milhão, inauguração em 30/11, obra só das 7h às 18h por lei municipal).\n"
    "Declaração do escopo, EAP e dicionário da EAP formam a **linha de base do escopo**: a referência contra a qual todo pedido de mudança será comparado. Escopo vago não protege ninguém: nem o cliente, que não sabe o que vai receber, nem a equipe, que não sabe quando parar.",
    "A **requirement** is someone's need: “berth two 60 t boats at the same time”. The **scope** is the project's answer: the deliverables chosen to meet the approved requirements. Not every requirement becomes scope, and every scope item must trace back to some requirement. The **traceability matrix** links each requirement to who asked for it, to the deliverable that meets it and to the test that proves it. A requirement with no deliverable is a gap (or an exclusion to write down); a deliverable with no requirement is decoration.\n"
    "The **scope statement** details what the charter summarised:\n"
    "- **Acceptance criteria**: how to prove it's done. A good criterion is **measurable** and has a **method**: “average illuminance of 20 lux, measured with a light meter at 10 points, none below 10”. “Well-lit” is not a criterion.\n"
    "- **Exclusions**: what the project does **not** do, in writing. They prevent “I thought that was included” on handover day.\n"
    "- **Assumptions**: what is taken as true without certainty (“Maré Alta Shipyard delivers the beams in 20 days”). Every assumption has an owner and a date to be confirmed, because a false assumption becomes a risk.\n"
    "- **Constraints**: limits imposed from outside that the team doesn't choose (R$ 1.2 million cap, opening on 30 Nov, works only 7 am to 6 pm by city law).\n"
    "Scope statement, WBS and WBS dictionary make up the **scope baseline**: the reference every change request will be compared against. Vague scope protects nobody: not the client, who doesn't know what they'll get, nor the team, who doesn't know when to stop."),
  [termo(L("Requisito", "Requirement"), L("Necessidade ou condição pedida por uma parte interessada. Só vira escopo quando um entregável aprovado a atende.", "A need or condition asked for by a stakeholder. It only becomes scope when an approved deliverable meets it.")),
   termo(L("Critério de aceite", "Acceptance criterion"), L("Condição mensurável, com método de verificação, que o entregável precisa cumprir para ser aceito.", "Measurable condition, with a verification method, that the deliverable must meet to be accepted.")),
   termo(L("Premissa x restrição", "Assumption vs constraint"), L("Premissa: algo dado como verdadeiro sem certeza. Restrição: limite imposto que a equipe não escolhe.", "Assumption: something taken as true without certainty. Constraint: an imposed limit the team doesn't choose.")),
   termo(L("Matriz de rastreabilidade", "Traceability matrix"), L("Tabela que liga cada requisito a quem pediu, ao entregável que o atende e ao teste que o comprova.", "Table linking each requirement to who asked, to the deliverable that meets it and to the test that proves it."))],
  [classificar(L("Davi juntou tudo numa página só. Separe em premissa, restrição, exclusão e critério de aceite.", "Davi put everything on one page. Sort it into assumption, constraint, exclusion and acceptance criterion."),
     [("prem", L("Premissa", "Assumption")), ("rest", L("Restrição", "Constraint")), ("excl", L("Exclusão", "Exclusion")), ("crit", L("Critério de aceite", "Acceptance criterion"))],
     [(L("O Estaleiro Maré Alta entrega as vigas em até 20 dias após o pedido", "Maré Alta Shipyard delivers the beams within 20 days of the order"), "prem"),
      (L("O Cais 2 continua operando e absorve os barcos desviados durante a obra", "Pier 2 keeps operating and takes the diverted boats during the works"), "prem"),
      (L("Orçamento máximo de R$ 1,2 milhão aprovado pela Prefeitura", "Maximum budget of R$ 1.2 million approved by City Hall"), "rest"),
      (L("Barulho de obra só das 7h às 18h, por lei municipal", "Construction noise only from 7 am to 6 pm, by city law"), "rest"),
      (L("Dragagem do canal e reforma do Cais 2 não fazem parte deste projeto", "Channel dredging and the Pier 2 renovation are not part of this project"), "excl"),
      (L("Cobertura contra chuva na área de embarque fica para uma fase futura", "A rain canopy over the boarding area is left for a future phase"), "excl"),
      (L("Iluminância média de 20 lux em 10 pontos medidos, nenhum abaixo de 10 lux", "Average illuminance of 20 lux over 10 measured points, none below 10 lux"), "crit"),
      (L("Na prova de carga com 60 t, flecha máxima de 16 mm no vão de 8 m", "In the 60 t load test, maximum deflection of 16 mm on the 8 m span"), "crit")],
     L("**Premissa** é aposta: alguém precisa confirmar se o Estaleiro cumpre 20 dias e se o Cais 2 aguenta a demanda. **Restrição** vem de fora e não se negocia dentro do projeto. **Exclusão** é escopo negado por escrito. **Critério de aceite** tem número e método. Repare que a premissa do Estaleiro é exatamente o tipo de coisa que, no mundo 3, vai mexer no caminho crítico.",
       "An **assumption** is a bet: someone has to confirm whether the Shipyard meets 20 days and whether Pier 2 can take the demand. A **constraint** comes from outside and isn't negotiated inside the project. An **exclusion** is scope denied in writing. An **acceptance criterion** has a number and a method. Note that the Shipyard assumption is exactly the kind of thing that, in world 3, will move the critical path."),
     [L("Pergunte: isso é algo que achamos que vai acontecer, ou algo que nos obrigam a respeitar?", "Ask: is this something we think will happen, or something we're forced to respect?"),
      L("Critério de aceite sempre tem número e jeito de medir. Exclusão sempre diz “não faz parte”.", "An acceptance criterion always has a number and a way to measure. An exclusion always says “not part of this”.")]),
   lab(L("Monte a rastreabilidade: ligue cada requisito ao entregável que o atende e separe o que não tem entregável", "Build the traceability: link each requirement to the deliverable that meets it and set aside what has none"),
     "quadro",
     {"titulo": L("Requisitos x entregáveis do Cais 3", "Pier 3 requirements vs deliverables"), "modo": "livre",
      "colunas": [{"id": "req", "nome": L("Requisitos recebidos", "Requirements received")},
                  {"id": "plat", "nome": L("Plataforma de 80 m", "80 m deck")},
                  {"id": "rampa", "nome": L("Rampa e acessos", "Ramp and access")},
                  {"id": "elet", "nome": L("Rede elétrica e iluminação", "Power and lighting")},
                  {"id": "lacuna", "nome": L("Sem entregável: incluir ou excluir por escrito", "No deliverable: include or exclude in writing")}],
      "cartoes": [
        {"id": "r1", "col": "req", "texto": L("Atracar dois barcos de 60 t ao mesmo tempo", "Berth two 60 t boats at the same time"), "detalhe": L("Cooperativa de Pescadores", "Fishers' Cooperative")},
        {"id": "r2", "col": "req", "texto": L("Ir de cadeira de rodas do portão até o barco", "Go by wheelchair from the gate to the boat"), "detalhe": L("Prefeitura de Luma", "Luma City Hall")},
        {"id": "r3", "col": "req", "texto": L("Ligar a câmara fria dos barcos durante a noite", "Plug in the boats' cold rooms overnight"), "detalhe": L("Cooperativa de Pescadores", "Fishers' Cooperative")},
        {"id": "r4", "col": "req", "texto": L("Enxergar o piso e as bordas do cais à noite", "See the deck surface and edges at night"), "detalhe": L("Capitania", "Harbour Office")},
        {"id": "r5", "col": "req", "texto": L("Vender peixe direto no cais, em bancas fixas", "Sell fish straight on the pier, from fixed stalls"), "detalhe": L("Associação dos Comerciantes do Cais", "Pier Traders' Association")},
        {"id": "r6", "col": "req", "texto": L("Aguentar empilhadeira de 5 t descarregando caixas", "Bear a 5 t forklift unloading crates"), "detalhe": L("Cooperativa de Pescadores", "Fishers' Cooperative")},
        {"id": "r7", "col": "req", "texto": L("Cobertura contra chuva na área de embarque", "Rain canopy over the boarding area"), "detalhe": L("Associação dos Comerciantes do Cais", "Pier Traders' Association")}]},
     [meta(L("Os requisitos de **carga** estão na plataforma", "The **load** requirements sit with the deck"), ["todosEm", {"r1": "plat", "r6": "plat"}]),
      meta(L("O requisito de **acessibilidade** está na rampa", "The **accessibility** requirement sits with the ramp"), ["em", "r2", "rampa"]),
      meta(L("Energia e iluminação estão com a rede elétrica", "Power and lighting sit with the power network"), ["todosEm", {"r3": "elet", "r4": "elet"}]),
      meta(L("O que **nenhum entregável atende** ficou visível como lacuna", "What **no deliverable meets** is visible as a gap"), ["todosEm", {"r5": "lacuna", "r7": "lacuna"}])],
     [{"a": "mover", "id": "r1", "col": "plat"}, {"a": "mover", "id": "r6", "col": "plat"}, {"a": "mover", "id": "r2", "col": "rampa"},
      {"a": "mover", "id": "r3", "col": "elet"}, {"a": "mover", "id": "r4", "col": "elet"}, {"a": "mover", "id": "r5", "col": "lacuna"},
      {"a": "mover", "id": "r7", "col": "lacuna"}],
     L("Cinco requisitos têm dono no escopo; dois não têm. As bancas de peixe e a cobertura **não estão no projeto**, e isso não é defeito: é decisão que precisa ser tomada pelo patrocinador e escrita, como inclusão (com dinheiro e prazo) ou como exclusão. O perigo é deixá-las no limbo: no dia da entrega, a Associação vai cobrar o que achou que viria.",
       "Five requirements have an owner in the scope; two don't. The fish stalls and the canopy **aren't in the project**, and that isn't a flaw: it's a decision the sponsor must take and write down, either as an inclusion (with money and time) or as an exclusion. The danger is leaving them in limbo: on handover day, the Association will claim what it thought was coming."),
     [L("Para cada cartão, pergunte: qual destes entregáveis, se for bem feito, resolve isso?", "For each card, ask: which of these deliverables, done well, solves this?"),
      L("A empilhadeira pesa sobre o piso. Bancas e cobertura não cabem em nenhum dos três entregáveis.", "The forklift weighs on the deck. Stalls and canopy don't fit any of the three deliverables.")],
     permite=["mover"]),
   numero(L("A norma de projeto adotada pela Capitania aceita a plataforma se a flecha (quanto a viga verga) na prova de carga não passar de L/500, onde L é o vão entre apoios. O vão do Cais 3 é de 8 m. Qual é a flecha máxima admitida, em milímetros?", "The design rule adopted by the Harbour Office accepts the deck if the deflection (how much the beam sags) in the load test doesn't exceed L/500, where L is the span between supports. Pier 3's span is 8 m. What is the maximum allowed deflection, in millimetres?"),
     16, L("8 m = 8.000 mm; 8.000 ÷ 500 = **16 mm**. É assim que “forte” vira critério de aceite: carga definida (60 t), grandeza medida (flecha), limite (16 mm) e método (prova de carga com relógio comparador). Se a medição der 14 mm, aceita; 17 mm, recusa, sem discussão de gosto.",
       "8 m = 8,000 mm; 8,000 ÷ 500 = **16 mm**. That's how “strong” becomes an acceptance criterion: defined load (60 t), measured quantity (deflection), limit (16 mm) and method (load test with a dial gauge). If the reading is 14 mm, accept; 17 mm, reject, with no argument about taste."),
     [L("Passe o vão para milímetros antes de dividir.", "Convert the span to millimetres before dividing."),
      L("8 m são 8.000 mm.", "8 m is 8,000 mm.")],
     unidade="mm", tolerancia=0.01),
   multipla(L("Quais destes são critérios de aceite que a Mestra Iara consegue verificar sem depender da opinião de ninguém?", "Which of these are acceptance criteria Captain Iara can check without depending on anyone's opinion?"),
     [(L("Rampa com inclinação de no máximo 8,33%, medida com nível digital em três trechos", "Ramp with a slope of at most 8.33%, measured with a digital level on three sections"), True),
      (L("Tomadas de 380 V em 6 cabeços, testadas com carga de 10 kW por 1 hora cada", "380 V sockets at 6 bollards, tested with a 10 kW load for 1 hour each"), True),
      (L("Acabamento de primeira linha, aprovado pela equipe de obra", "Top-quality finish, approved by the works team"), False),
      (L("Cais moderno, que valorize a imagem do Porto de Luma", "A modern pier that enhances the Port of Luma's image"), False),
      (L("Nenhuma fissura maior que 0,3 mm na laje, verificada com fissurômetro após 28 dias", "No crack wider than 0.3 mm in the slab, checked with a crack gauge after 28 days"), True)],
     L("Os três critérios certos têm **grandeza, limite e método**. “Primeira linha” e “moderno” dependem de gosto; pior, o primeiro é aprovado pela própria equipe que fez a obra. Critério de aceite bom é aquele em que duas pessoas que medem chegam ao mesmo veredito.",
       "The three right criteria have a **quantity, a limit and a method**. “Top quality” and “modern” depend on taste; worse, the first is approved by the very team that did the work. A good acceptance criterion is one where two people measuring reach the same verdict."),
     [L("Procure número e jeito de medir em cada frase.", "Look for a number and a way to measure in each sentence."),
      L("Se quem avalia pode ter opinião diferente, não é critério.", "If the assessor could hold a different opinion, it isn't a criterion.")])],
  escolha(L("Uma gráfica vai imprimir 5.000 cartilhas para a festa da cidade. O pedido diz só “impressão de boa qualidade”. Qual critério de aceite evita a briga na entrega?", "A print shop will print 5,000 booklets for the town festival. The order only says “good-quality printing”. Which acceptance criterion avoids a fight at delivery?"),
     [(L("Cores fiéis ao arquivo enviado, papel de boa gramatura e acabamento caprichado em todas as cartilhas, a critério do responsável pela festa", "Colours true to the file sent, good-weight paper and a careful finish on every single booklet, at the discretion of the festival organiser"), False,
       L("“Bom” e “caprichado” continuam sendo opinião, e “a critério de” transforma a entrega em negociação.", "“Good” and “careful” are still opinion, and “at the discretion of” turns delivery into a negotiation.")),
      (L("50 cartilhas sorteadas, conferidas contra a prova aprovada: nenhuma página faltando e no máximo 2 com defeito de cor ou corte", "50 randomly drawn booklets, checked against the approved proof: no missing pages and at most 2 with colour or trimming defects"), True,
       L("Isso: amostra, referência (a prova aprovada), defeitos definidos e limite. Qualquer um que conferir chega ao mesmo resultado.", "Right: a sample, a reference (the approved proof), defined defects and a limit. Anyone checking reaches the same result.")),
      (L("Imprimir na melhor máquina da gráfica, com tinta importada e papel mais grosso que o normal", "Print on the shop's best machine, with imported ink and thicker-than-usual paper"), False,
       L("Isso descreve o meio, não o resultado. Dá para usar a melhor máquina e entregar páginas trocadas.", "That describes the means, not the result. You can use the best machine and still deliver pages out of order."))],
     L("Critério de aceite descreve o **resultado verificável**, não o esforço: amostra, referência, defeito definido e limite. Vale para cartilha, cais ou software.",
       "An acceptance criterion describes the **verifiable result**, not the effort: sample, reference, defined defect and limit. It works for booklets, piers or software."),
     [L("Qual opção dá o mesmo veredito para o cliente e para a gráfica?", "Which option gives the same verdict for the client and the print shop?"),
      L("Desconfie de “a critério de alguém”.", "Be wary of “at someone's discretion”.")]),
  L("Requisito é o pedido; escopo é a resposta. Cada requisito aprovado tem um **entregável** e um **critério de aceite com número e método**; o que fica de fora vira **exclusão por escrito**.",
    "A requirement is the ask; scope is the answer. Each approved requirement has a **deliverable** and an **acceptance criterion with a number and a method**; what's left out becomes a **written exclusion**."),
  [escolha(L("A premissa “o Estaleiro entrega as vigas em 20 dias” está no escopo. O que um gerente experiente faz com ela?", "The assumption “the Shipyard delivers the beams in 20 days” is in the scope. What does an experienced manager do with it?"),
     [(L("Dá um dono e uma data para confirmá-la e a acompanha como possível risco do projeto", "Gives it an owner and a date to confirm it and tracks it as a possible project risk"), True,
       L("Isso: premissa não confirmada é incerteza. Se o Estaleiro disser 27 dias, você quer saber hoje, não no dia 20.", "Right: an unconfirmed assumption is uncertainty. If the Shipyard says 27 days, you want to know today, not on day 20.")),
      (L("Trata como restrição fixa do projeto, já que o fornecedor foi escolhido e assinou o pedido de compra", "Treats it as a fixed project constraint, since the supplier was chosen and signed the purchase order"), False,
       L("Assinar o pedido não torna o prazo certo. Restrição é limite imposto; premissa é aposta que pode falhar.", "Signing the order doesn't make the date certain. A constraint is an imposed limit; an assumption is a bet that can fail.")),
      (L("Tira do documento, porque escopo deve conter só o que é certo e premissas só confundem o leitor", "Removes it from the document, because scope should only hold what's certain and assumptions just confuse readers"), False,
       L("Esconder a premissa não a torna verdadeira: só faz a surpresa chegar sem aviso.", "Hiding the assumption doesn't make it true: it just makes the surprise arrive unannounced."))],
     L("Premissas são escritas justamente para serem **testadas**: dono, data de confirmação e, se falharem, entram no registro de riscos.",
       "Assumptions are written down precisely so they can be **tested**: owner, confirmation date and, if they fail, they go into the risk register."),
     [L("Premissa é certeza ou aposta?", "Is an assumption a certainty or a bet?"),
      L("O que acontece com o cronograma se a aposta falhar?", "What happens to the schedule if the bet fails?")])],
  resumo=L("“Cais forte, bonito e bem iluminado”: três leitores, três obras. Davi aprende a escrever critérios de aceite.", "“Strong, good-looking, well-lit pier”: three readers, three builds. Davi learns to write acceptance criteria.")))

M.append(missao("m01c", 1, L("Só mais uma coisinha", "Just one more little thing"), "otter",
  L("Faltam quatro meses de obra e chegaram três pedidos na mesma semana. A Associação dos Comerciantes do Cais quer um quiosque de peixe; a Capitania publicou uma norma que exige guarda-corpo de 1,10 m; e a Cooperativa perguntou se, “já que a obra está aí”, dava para pintar o Cais 2. Davi respondeu “claro!” aos três no corredor e, por conta própria, trocou as luminárias do projeto por um modelo colorido com controle por aplicativo, “que vai ficar lindo nas fotos”. A Otter puxou o quadro do escopo: “o que acontece com o prazo e com o dinheiro se dissermos sim para tudo?”.",
    "Four months of works to go, and three requests arrived in the same week. The Pier Traders' Association wants a fish kiosk; the Harbour Office published a rule requiring 1.10 m guardrails; and the Cooperative asked whether, “since the works are on anyway”, Pier 2 could be painted too. Davi said “sure!” to all three in the corridor and, on his own, swapped the project's lamps for a colourful app-controlled model “that'll look great in photos”. Otter pulled up the scope board: “what happens to the schedule and the money if we say yes to everything?”."),
  L("Escopo muda, e isso é normal. O problema é **como** muda.\n"
    "- **Aumento descontrolado do escopo** (*scope creep*): pedidos que entram aos poucos, aceitos sem análise, sem dinheiro e sem prazo. Cada um parece pequeno; juntos, estouram o projeto.\n"
    "- **Banho de ouro** (*gold plating*): a própria equipe acrescenta o que ninguém pediu, achando que agrada. Custa tempo, cria risco (luminária nova, fornecedor novo, peça que ninguém testou) e não gera benefício reconhecido.\n"
    "- **Mudança controlada**: o pedido é registrado, tem o impacto analisado e é decidido por quem tem autoridade.\n"
    "A **análise de impacto** vem antes de qualquer sim. Ela responde:\n"
    "- **Prazo**: a mudança mexe em tarefa do caminho crítico ou cabe na folga?\n"
    "- **Custo** e **recursos**: quanto, e quem deixa de fazer outra coisa?\n"
    "- **Qualidade e risco**: o que pode dar errado de novo?\n"
    "- **Objetivo**: a mudança serve à justificativa do termo de abertura?\n"
    "Com isso na mão, há três respostas honestas: **aprovar** (e atualizar a linha de base, o orçamento e o cronograma), **recusar** (explicando por quê e, se couber, para onde o pedido deve ir) ou **adiar** para uma fase ou projeto seguinte. Exigência legal ou de segurança costuma ser aprovada mesmo cara, porque sem ela o entregável não é aceito. O gerente **recomenda**; quem **decide** é o patrocinador ou o comitê de mudanças, conforme o tamanho do impacto.\n"
    "O “sim” mais caro é o informal: entra sem verba, não aparece no cronograma e só se descobre no fim, quando não dá mais para negociar.",
    "Scope changes, and that's normal. The problem is **how** it changes.\n"
    "- **Scope creep**: requests that sneak in bit by bit, accepted without analysis, money or time. Each looks small; together they blow up the project.\n"
    "- **Gold plating**: the team itself adds what nobody asked for, thinking it'll please. It costs time, creates risk (new lamp, new supplier, untested part) and brings no recognised benefit.\n"
    "- **Controlled change**: the request is logged, its impact analysed, and it's decided by whoever holds the authority.\n"
    "The **impact analysis** comes before any yes. It answers:\n"
    "- **Schedule**: does the change touch a critical-path task or fit within float?\n"
    "- **Cost** and **resources**: how much, and who stops doing something else?\n"
    "- **Quality and risk**: what new thing can go wrong?\n"
    "- **Objective**: does the change serve the charter's business case?\n"
    "With that in hand, there are three honest answers: **approve** (and update the baseline, budget and schedule), **reject** (explaining why and, where it fits, where the request should go instead) or **defer** to a later phase or project. Legal or safety requirements are usually approved even when costly, because without them the deliverable won't be accepted. The manager **recommends**; the sponsor or change board **decides**, depending on the size of the impact.\n"
    "The most expensive “yes” is the informal one: it comes in unfunded, never shows on the schedule and is only discovered at the end, when there's nothing left to negotiate."),
  [termo(L("Aumento descontrolado do escopo", "Scope creep"), L("Acréscimos que entram aos poucos sem análise de impacto nem ajuste de prazo e custo.", "Additions that creep in without impact analysis or schedule and cost adjustment.")),
   termo(L("Banho de ouro", "Gold plating"), L("Extras que a equipe acrescenta por conta própria, sem pedido do cliente nem aprovação.", "Extras the team adds on its own, with no client request or approval.")),
   termo(L("Análise de impacto", "Impact analysis"), L("Avaliação de prazo, custo, recursos, qualidade, risco e aderência ao objetivo antes de decidir uma mudança.", "Assessment of schedule, cost, resources, quality, risk and fit with the objective before deciding a change.")),
   termo(L("Linha de base", "Baseline"), L("Versão aprovada do escopo, do cronograma e do custo. Só muda por mudança aprovada.", "Approved version of scope, schedule and cost. It only changes through an approved change."))],
  [classificar(L("Na reforma, coisas novas aparecem toda semana. Classifique cada caso.", "During the works, new things turn up every week. Classify each case."),
     [("creep", L("Aumento descontrolado (pedido aceito sem análise)", "Scope creep (request accepted without analysis)")),
      ("ouro", L("Banho de ouro (a equipe inventou)", "Gold plating (the team made it up)")),
      ("ctrl", L("Mudança controlada", "Controlled change")),
      ("nao", L("Não é mudança: já estava no escopo", "Not a change: it was already in scope"))],
     [(L("O fiscal da Prefeitura pediu no canteiro mais dois bancos no cais e a Turma do Concreto já fez", "City Hall inspector asked on site for two more benches and the Concrete Crew already made them"), "creep"),
      (L("Davi trocou as luminárias por um modelo colorido com aplicativo, sem ninguém pedir", "Davi swapped the lamps for an app-controlled colourful model, without anyone asking"), "ouro"),
      (L("A Turma da Solda fez o guarda-corpo em aço inox “porque fica mais bonito”, no lugar do galvanizado especificado", "The Welding Crew made the guardrail in stainless steel “because it looks nicer”, instead of the specified galvanised"), "ouro"),
      (L("O guarda-corpo de 1,10 m da norma nova foi registrado, teve o impacto calculado e o patrocinador aprovou", "The new rule's 1.10 m guardrail was logged, its impact calculated and the sponsor approved it"), "ctrl"),
      (L("A Cooperativa perguntou se as tomadas de 380 V previstas no projeto vão ficar perto dos cabeços", "The Cooperative asked whether the 380 V sockets already in the design will be near the bollards"), "nao"),
      (L("Davi prometeu à Associação, por mensagem, uma pia para lavar peixe no fim do cais", "Davi promised the Association, by text, a fish-washing sink at the end of the pier"), "creep")],
     L("A diferença está em **quem originou** e **se passou por análise**. Pedido de fora aceito sem análise é **aumento descontrolado**, mesmo que pequeno. Extra que a própria equipe inventou é **banho de ouro**, mesmo que pareça presente. Pedido registrado, analisado e decidido é **mudança controlada**. E pergunta sobre algo que já está no escopo é só esclarecimento: responda e siga.",
       "The difference lies in **who originated it** and **whether it went through analysis**. An outside request accepted without analysis is **scope creep**, however small. An extra the team itself made up is **gold plating**, even if it looks like a gift. A request logged, analysed and decided is a **controlled change**. And a question about something already in scope is just clarification: answer and move on."),
     [L("Primeiro: quem teve a ideia, o cliente ou a equipe?", "First: whose idea was it, the client's or the team's?"),
      L("Depois: alguém mediu prazo e custo antes de fazer?", "Then: did anyone measure time and cost before doing it?")]),
   lab(L("Tire do escopo o que ninguém pediu e decida os três pedidos, sempre depois de ver o impacto", "Take out of scope what nobody asked for and decide the three requests, always after seeing the impact"),
     "quadro",
     {"titulo": L("Escopo do Cais 3 e pedidos de mudança", "Pier 3 scope and change requests"), "modo": "livre",
      "colunas": [{"id": "base", "nome": L("Escopo aprovado (linha de base)", "Approved scope (baseline)")},
                  {"id": "fora", "nome": L("Fora do escopo (registrado)", "Out of scope (logged)")}],
      "cartoes": [
        {"id": "s1", "col": "base", "texto": L("Plataforma de 80 m para barcos de 60 t", "80 m deck for 60 t boats")},
        {"id": "s2", "col": "base", "texto": L("Rampa acessível e guarda-corpos", "Accessible ramp and guardrails")},
        {"id": "s3", "col": "base", "texto": L("Rede elétrica e iluminação conforme o projeto aprovado", "Power and lighting as per the approved design")},
        {"id": "s4", "col": "base", "texto": L("Luminárias coloridas com controle por aplicativo", "Colourful app-controlled lamps"), "detalhe": L("Troca feita pelo Davi; ninguém pediu", "Swap made by Davi; nobody asked")},
        {"id": "s5", "col": "fora", "texto": L("Reforma do Cais 2", "Pier 2 renovation")}],
      "mudancas": [
        {"id": "quiosque", "texto": L("Associação dos Comerciantes: quiosque de venda de peixe no cais", "Pier Traders' Association: fish-selling kiosk on the pier"),
         "impacto": L("+R$ 90.000 e +12 dias: a fundação do quiosque precisa do mesmo guindaste das estacas, que está no caminho crítico. Não serve ao objetivo do termo (reabrir para barcos de 60 t). A Prefeitura tem verba própria para quiosques no ano que vem, quando o cais já estiver pronto.",
                      "+R$ 90,000 and +12 days: the kiosk foundation needs the same crane as the piles, which is on the critical path. It doesn't serve the charter's objective (reopen for 60 t boats). City Hall has its own kiosk budget next year, when the pier will be finished.")},
        {"id": "guarda", "texto": L("Capitania: guarda-corpo de 1,10 m (norma nova, obrigatória a partir de outubro)", "Harbour Office: 1.10 m guardrail (new rule, mandatory from October)"),
         "impacto": L("+R$ 18.000 e +2 dias na serralheria, que tem 6 dias de folga: a data final não muda. Sem ele, o laudo da Capitania não sai e o cais não reabre. O patrocinador já indicou que cobre o valor com a reserva gerencial.",
                      "+R$ 18,000 and +2 days in the metalwork, which has 6 days of float: the end date doesn't move. Without it, the Harbour Office report won't be issued and the pier won't reopen. The sponsor has already said the money will come from the management reserve.")},
        {"id": "pintura", "texto": L("Cooperativa: “já que a obra está aí”, pintar o Cais 2", "Cooperative: “since the works are on anyway”, paint Pier 2"),
         "impacto": L("+R$ 40.000 e a mesma equipe de pintura do Cais 3. É manutenção de rotina de outro cais, já prevista no orçamento de operação da Capitania; não tem relação com o objetivo deste projeto.",
                      "+R$ 40,000 and the same painting crew as Pier 3. It's routine maintenance of another pier, already in the Harbour Office operating budget; it has nothing to do with this project's objective.")}]},
     [meta(L("O banho de ouro saiu da linha de base", "The gold plating left the baseline"), ["em", "s4", "fora"]),
      meta(L("Ver o impacto do **quiosque** antes de decidir", "See the **kiosk** impact before deciding"), ["decidiuDepoisDeVer", "quiosque"]),
      meta(L("Quiosque: **adiado** para depois da reabertura", "Kiosk: **deferred** until after reopening"), ["decidiu", "quiosque", "adiar"]),
      meta(L("Guarda-corpo da norma: **aprovado**", "Guardrail required by the rule: **approved**"), ["decidiu", "guarda", "aprovar"]),
      meta(L("Pintura do Cais 2: **recusada** e encaminhada à manutenção", "Pier 2 painting: **rejected** and sent to maintenance"), ["decidiu", "pintura", "recusar"])],
     [{"a": "mover", "id": "s4", "col": "fora"},
      {"a": "verImpacto", "id": "quiosque"}, {"a": "decidir", "id": "quiosque", "v": "adiar"},
      {"a": "verImpacto", "id": "guarda"}, {"a": "decidir", "id": "guarda", "v": "aprovar"},
      {"a": "verImpacto", "id": "pintura"}, {"a": "decidir", "id": "pintura", "v": "recusar"}],
     L("Três pedidos, três respostas diferentes, e todas com motivo. O **guarda-corpo** custa, mas é condição para o cais ser aceito e cabe na folga: aprovar. O **quiosque** é uma boa ideia no lugar errado: disputa o guindaste do caminho crítico e tem verba própria depois, então adiar. A **pintura do Cais 2** é operação de outro cais: recusar aqui e encaminhar para quem cuida da manutenção. E as luminárias coloridas voltam a ser o que estava aprovado: ninguém pediu, ninguém testou, ninguém pagou.",
       "Three requests, three different answers, each with a reason. The **guardrail** costs money, but it's a condition for the pier to be accepted and fits within float: approve. The **kiosk** is a good idea in the wrong place: it competes for the critical-path crane and has its own funding later, so defer. **Painting Pier 2** is operations for another pier: reject here and send it to whoever runs maintenance. And the colourful lamps go back to what was approved: nobody asked, nobody tested, nobody paid."),
     [L("Abra o impacto de cada pedido e procure três coisas: caminho crítico, objetivo do termo e se é obrigatório.", "Open each request's impact and look for three things: critical path, charter objective and whether it's mandatory."),
      L("O que é exigido para o cais ser aceito entra; o que é de outro cais vai para outro orçamento; o que é bom mas atrapalha agora espera.", "What's required for the pier to be accepted goes in; what belongs to another pier goes to another budget; what's good but gets in the way now waits.")],
     permite=["mover", "verImpacto", "decidir"]),
   numero(L("Ao longo da obra, Davi aprovou no corredor sete “coisinhas” de R$ 22.000 cada, sem registrar. A linha de base de custo era de R$ 1.200.000. Em quantos por cento o custo estourou só por causa delas? Responda com uma casa decimal.", "Over the works, Davi approved seven “little things” in the corridor at R$ 22,000 each, without logging them. The cost baseline was R$ 1,200,000. By what percentage did cost overrun because of them alone? Answer to one decimal place."),
     12.8, L("7 × 22.000 = R$ 154.000; 154.000 ÷ 1.200.000 = 0,1283, ou **12,8%**. Nenhuma das sete parecia grande (menos de 2% cada), e é por isso que o aumento descontrolado é perigoso: ninguém vê o total até a conta chegar. Registrar cada pedido faz a soma aparecer enquanto ainda dá para escolher.",
       "7 × 22,000 = R$ 154,000; 154,000 ÷ 1,200,000 = 0.1283, or **12.8%**. None of the seven looked big (under 2% each), which is exactly why scope creep is dangerous: nobody sees the total until the bill comes. Logging each request makes the sum visible while there's still a choice."),
     [L("Some as sete coisinhas primeiro.", "Add up the seven little things first."),
      L("Divida o total pela linha de base e multiplique por 100.", "Divide the total by the baseline and multiply by 100.")],
     unidade="%", tolerancia=0.01),
   escolha(L("O secretário da Prefeitura encontra a Otter no cais: “dá para pôr o quiosque, né? É coisinha”. O que ela responde?", "City Hall secretary runs into Otter on the pier: “you can fit the kiosk in, right? It's a small thing”. What does she answer?"),
     [(L("“Dá sim, a gente encaixa.” Recusar um pedido da Prefeitura, que é a patrocinadora, cria atrito desnecessário", "“Sure, we'll fit it in.” Refusing City Hall, which is the project's sponsor, only creates needless friction"), False,
       L("Sim de corredor é aumento descontrolado. Até o patrocinador precisa ver o impacto antes de decidir, para decidir de verdade.", "A corridor yes is scope creep. Even the sponsor needs to see the impact before deciding, so the decision is real.")),
      (L("“Vou registrar o pedido e trazer o impacto em prazo, custo e risco até sexta, para o senhor decidir”", "“I'll log the request and bring you its impact on time, cost and risk by Friday, for you to decide”"), True,
       L("Isso: não diz sim nem não no corredor. Registra, analisa e devolve a decisão para quem tem autoridade, com informação.", "Right: no yes or no in the corridor. Log, analyse and hand the decision back to whoever holds authority, with information.")),
      (L("“Não dá: o escopo foi assinado e não muda mais até o fim do projeto, sejam quais forem os motivos”", "“No: the scope is signed and won't change until the project ends, whatever the reasons”"), False,
       L("Escopo congelado não existe. Recusar sem analisar é tão ruim quanto aceitar sem analisar: você pode estar recusando algo que vale a pena.", "Frozen scope doesn't exist. Rejecting without analysis is as bad as accepting without it: you may be turning down something worthwhile."))],
     L("A resposta profissional a um pedido é **processo**, não humor: registrar, analisar o impacto e levar a decisão a quem tem autoridade. Nem o sim automático nem o não automático.",
       "The professional answer to a request is **process**, not mood: log it, analyse the impact and take the decision to whoever has authority. Neither an automatic yes nor an automatic no."),
     [L("Qual resposta evita decidir sem números?", "Which answer avoids deciding without numbers?"),
      L("O gerente recomenda; quem decide?", "The manager recommends; who decides?")])],
  escolha(L("Na reforma da cozinha de um restaurante, o eletricista instala por conta própria quatro tomadas extras, “de presente, sem cobrar”. Por que isso ainda é um problema?", "During a restaurant kitchen refit, the electrician installs four extra sockets on his own, “as a gift, free of charge”. Why is that still a problem?"),
     [(L("Porque o dono do restaurante vai se acostumar e pedir mais presentes nas próximas obras com o mesmo eletricista", "Because the restaurant owner will get used to it and ask for more gifts on future jobs with the same electrician"), False,
       L("Pode até acontecer, mas não é o problema central. O risco está na obra de agora.", "That might happen, but it isn't the core problem. The risk is in the current job.")),
      (L("Não é problema: se não custou nada ao cliente, o escopo não mudou e não há o que registrar ou avisar", "It isn't a problem: if it cost the client nothing, the scope didn't change and there's nothing to log or report"), False,
       L("Custou tempo, e o escopo mudou sim: há quatro pontos que ninguém projetou nem vai inspecionar.", "It cost time, and scope did change: there are four outlets nobody designed or will inspect.")),
      (L("Porque consome tempo, pode sobrecarregar o circuito previsto e fica fora da inspeção e do projeto aprovado", "Because it uses time, may overload the planned circuit and sits outside the inspection and the approved design"), True,
       L("Isso: banho de ouro tem custo escondido (tempo) e risco escondido (circuito não dimensionado, item não testado).", "Right: gold plating has a hidden cost (time) and a hidden risk (unsized circuit, untested item)."))],
     L("**Banho de ouro** não é generosidade: é escopo não aprovado. Mesmo “de graça”, gasta tempo, cria risco e foge do que será verificado na aceitação.",
       "**Gold plating** isn't generosity: it's unapproved scope. Even “for free”, it uses time, creates risk and escapes what will be checked at acceptance."),
     [L("“Sem cobrar” quer dizer “sem custo e sem risco”?", "Does “free of charge” mean “no cost and no risk”?"),
      L("Quem dimensionou esse circuito para as tomadas novas?", "Who sized that circuit for the new sockets?")]),
  L("Nenhum sim antes da **análise de impacto** (prazo, custo, risco, objetivo). O gerente recomenda, quem tem autoridade decide, e mudança aprovada **atualiza a linha de base**.",
    "No yes before the **impact analysis** (schedule, cost, risk, objective). The manager recommends, whoever has authority decides, and an approved change **updates the baseline**."),
  [escolha(L("O patrocinador aprovou o guarda-corpo da norma nova. Qual é o passo seguinte?", "The sponsor approved the new rule's guardrail. What's the next step?"),
     [(L("Atualizar a linha de base do escopo, do custo e do cronograma e avisar quem é afetado", "Update the scope, cost and schedule baselines and tell whoever is affected"), True,
       L("Isso: sem atualizar a linha de base, o projeto passa a ser medido contra um plano que não existe mais.", "Right: without updating the baseline, the project gets measured against a plan that no longer exists.")),
      (L("Mandar a Turma da Solda começar já e deixar a papelada para o fim, quando sobrar tempo", "Tell the Welding Crew to start now and leave the paperwork for the end, when there's time"), False,
       L("Papelada no fim é como mudança invisível: o custo aparece como estouro sem explicação.", "Paperwork at the end is like an invisible change: the cost shows up as an unexplained overrun.")),
      (L("Tirar o valor da verba de outro entregável, para que o orçamento total aprovado não precise mudar", "Take the money from another deliverable's budget, so the total approved budget doesn't have to change"), False,
       L("Isso esconde a mudança e deixa outro entregável sem dinheiro. Mudança aprovada se paga com a reserva gerencial ou com orçamento novo, liberados pelo patrocinador e registrados na linha de base.", "That hides the change and starves another deliverable. An approved change is paid from the management reserve or new budget, released by the sponsor and recorded in the baseline."))],
     L("Mudança aprovada **entra na linha de base** e é **comunicada**. Só assim o desempenho continua sendo medido contra o plano certo.",
       "An approved change **goes into the baseline** and is **communicated**. Only then is performance still measured against the right plan."),
     [L("Contra o que o progresso é medido depois da mudança?", "What is progress measured against after the change?"),
      L("Quem precisa saber que o guarda-corpo mudou?", "Who needs to know the guardrail changed?")])],
  resumo=L("Três pedidos na mesma semana e um “claro!” no corredor: a Otter ensina a ver o impacto antes do sim.", "Three requests in one week and a “sure!” in the corridor: Otter teaches seeing the impact before saying yes.")))


# ======================= Mundo 2 · Plan (Sala de plantas) =======================
M.append(missao("m02a", 2, L("A árvore de entregas", "The tree of deliverables"), "otter",
  L("Na Sala de plantas, Davi pregou na parede a “EAP” do Cais 3: um ramo para a plataforma, outro para a elétrica e, pendurados neles, cartões soltos como “Ligar para o Estaleiro Maré Alta”. Lá no alto, a “Pintura do Cais 2”, que ninguém aprovou. A Otter tirou um alfinete e perguntou: “onde está a rampa que a Prefeitura exigiu? E o trabalho de gerenciar a obra, quem paga?”. O que não está na árvore não tem dono, nem custo, nem prazo.",
    "In the Plan Room, Davi pinned Pier 3's “WBS” to the wall: one branch for the deck, another for the power and, hanging from them, loose cards like “Call Maré Alta Shipyard”. Right at the top, “Pier 2 painting”, which nobody approved. Otter pulled out a pin and asked: “where's the ramp City Hall required? And the work of managing the project, who pays for it?”. Whatever isn't on the tree has no owner, no cost and no date."),
  L("A **estrutura analítica do projeto (EAP)** decompõe o **escopo total** em partes menores, em níveis, até chegar a pedaços que dá para estimar, atribuir e acompanhar.\n"
    "- **Orientada a entregas**: cada elemento é um resultado (substantivo), não um departamento nem uma ação. “Plataforma de 80 m”, não “Turma do Concreto” nem “concretar”.\n"
    "- **Regra dos 100%**: os filhos de um elemento somam exatamente 100% do trabalho do pai. Nada a menos (falta a rampa? falta o gerenciamento do projeto?) e nada a mais (a pintura do Cais 2 não é escopo). Vale para trabalho e também para custo.\n"
    "- **Pacote de trabalho**: o nível mais baixo de cada ramo. É onde se estima custo e duração, se dá um responsável e se mede o avanço. Regra prática: pequeno o bastante para estimar com confiança e acompanhar entre duas medições; grande o bastante para não virar lista de tarefas.\n"
    "- **Conta de controle**: um ponto da EAP onde o custo e o prazo de vários pacotes são acompanhados juntos, com um responsável.\n"
    "- **Dicionário da EAP**: a ficha de cada elemento (código como 1.2, descrição, critério de aceite, responsável, premissas, estimativas e marcos). É ele que transforma o nome de uma caixinha em um compromisso.\n"
    "As **atividades** saem dos pacotes depois, no cronograma: “ligar para o Estaleiro” é um passo dentro do pacote Vigas e laje, não um galho da árvore. E nem tudo precisa estar detalhado no primeiro dia: o que está longe e incerto pode ficar num nível mais alto e ser detalhado quando chegar perto (**planejamento em ondas sucessivas**).",
    "The **work breakdown structure (WBS)** breaks the **total scope** into smaller parts, level by level, until it reaches pieces you can estimate, assign and track.\n"
    "- **Deliverable-oriented**: each element is a result (a noun), not a department or an action. “80 m deck”, not “Concrete Crew” or “pour concrete”.\n"
    "- **100% rule**: an element's children add up to exactly 100% of the parent's work. Nothing missing (no ramp? no project management?) and nothing extra (Pier 2 painting isn't scope). It applies to work and to cost too.\n"
    "- **Work package**: the lowest level of each branch. That's where cost and duration are estimated, an owner is named and progress is measured. Rule of thumb: small enough to estimate confidently and track between two measurements; big enough not to become a task list.\n"
    "- **Control account**: a WBS point where the cost and schedule of several packages are tracked together, with one person responsible.\n"
    "- **WBS dictionary**: the record for each element (code like 1.2, description, acceptance criterion, owner, assumptions, estimates and milestones). It's what turns a box's name into a commitment.\n"
    "**Activities** come out of the packages later, in the schedule: “call the Shipyard” is a step inside the Beams and slab package, not a branch of the tree. And not everything must be detailed on day one: what's far off and uncertain can stay at a higher level and be detailed as it gets closer (**rolling wave planning**)."),
  [termo(L("EAP", "WBS"), L("Decomposição hierárquica do escopo total do projeto em entregas e pacotes de trabalho.", "Hierarchical breakdown of the project's total scope into deliverables and work packages.")),
   termo(L("Regra dos 100%", "100% rule"), L("Os filhos de um elemento da EAP somam exatamente todo o trabalho do pai: nada a mais, nada a menos.", "The children of a WBS element add up to exactly all of the parent's work: nothing more, nothing less.")),
   termo(L("Pacote de trabalho", "Work package"), L("Nível mais baixo da EAP, onde se estima custo e duração, se atribui um responsável e se mede o avanço.", "Lowest WBS level, where cost and duration are estimated, an owner assigned and progress measured.")),
   termo(L("Dicionário da EAP", "WBS dictionary"), L("Ficha de cada elemento da EAP: código, descrição, critério de aceite, responsável, premissas, estimativas e marcos.", "Record for each WBS element: code, description, acceptance criterion, owner, assumptions, estimates and milestones."))],
  [lab(L("Conserte a EAP do Davi: tire o que não é escopo nem entrega e complete a árvore pela regra dos 100%", "Fix Davi's WBS: remove what isn't scope or a deliverable and complete the tree using the 100% rule"),
     "eap",
     {"raiz": RAIZ_CAIS,
      "pecas": pecas_eap([
        {"id": "ligar", "nome": L("Ligar para o Estaleiro Maré Alta", "Call Maré Alta Shipyard"), "tipo": "atividade"},
        {"id": "reunir", "nome": L("Reunir a Turma da Solda às 7h", "Gather the Welding Crew at 7 am"), "tipo": "atividade"},
        {"id": "pintura", "nome": L("Pintura do Cais 2", "Pier 2 painting"), "tipo": "fora"}]),
      "nos": [{"id": "plataforma", "pai": "cais3"}, {"id": "eletrica", "pai": "cais3"}, {"id": "demolicao", "pai": "plataforma"},
              {"id": "estacas", "pai": "plataforma"}, {"id": "ligar", "pai": "plataforma"}, {"id": "cabos", "pai": "eletrica"},
              {"id": "pintura", "pai": "cais3"}]},
     [meta(L("Nenhuma **atividade** pendurada na árvore", "No **activity** hanging on the tree"), ["semTipo", "atividade"]),
      meta(L("O que não foi aprovado fica **fora** da EAP", "What wasn't approved stays **out** of the WBS"), ["fora", "pintura"]),
      meta(L("O **gerenciamento do projeto** tem o seu pacote", "**Project management** has its own package"), ["pai", "relatorios", "gestao"]),
      meta(L("Árvore completa: cada entrega e pacote no lugar certo (regra dos 100%)", "Complete tree: every deliverable and package in the right place (100% rule)"), ["arvoreCerta"])],
     [{"a": "tirar", "id": "ligar"}, {"a": "tirar", "id": "pintura"},
      {"a": "colocar", "id": "acessos", "pai": "cais3"}, {"a": "colocar", "id": "gestao", "pai": "cais3"},
      {"a": "colocar", "id": "vigas", "pai": "plataforma"}, {"a": "colocar", "id": "postes", "pai": "eletrica"},
      {"a": "colocar", "id": "rampa", "pai": "acessos"}, {"a": "colocar", "id": "relatorios", "pai": "gestao"}],
     L("A árvore do Davi falhava pelos dois lados da regra dos 100%: tinha **a mais** (pintura do Cais 2, que não é escopo, e uma ligação telefônica, que é atividade) e **a menos** (a rampa exigida pela Prefeitura, as vigas, os postes e todo o gerenciamento do projeto). Reuniões, medições e relatórios também são trabalho e custam dinheiro: se não estão na EAP, aparecem depois como estouro sem dono.",
       "Davi's tree failed on both sides of the 100% rule: it had **too much** (Pier 2 painting, which isn't scope, and a phone call, which is an activity) and **too little** (City Hall's required ramp, the beams, the poles and all of project management). Meetings, measurements and reports are work too and cost money: if they're not in the WBS, they show up later as an ownerless overrun."),
     [L("Primeiro tire o que é verbo (atividade) e o que ninguém aprovou. Depois procure a entrega que falta no primeiro nível.", "First remove what's a verb (activity) and what nobody approved. Then look for the missing first-level deliverable."),
      L("Faltam duas entregas no primeiro nível: a rampa e o gerenciamento. Cada uma tem um pacote embaixo.", "Two first-level deliverables are missing: the ramp and management. Each has one package underneath.")],
     permite=["colocar", "tirar"], ajuda=L("Toque numa peça para pegá-la e depois em “Pôr aqui embaixo” no galho onde ela fica. Para tirar uma peça da árvore, use “Tirar”.", "Tap a piece to pick it up, then “Put under here” on the branch it belongs to. To take a piece off the tree, use “Remove”.")),
   numero(L("A entrega “Plataforma de 80 m” tem orçamento de R$ 720.000. Os pacotes já estimados são: Demolição R$ 90.000, Estacas R$ 310.000 e Prova de carga e laudo R$ 40.000. Pela regra dos 100%, quanto pode custar o pacote Vigas e laje, que é o único que falta? Responda em reais.", "The “80 m deck” deliverable has a budget of R$ 720,000. Packages already estimated: Demolition R$ 90,000, Piles R$ 310,000 and Load test and report R$ 40,000. By the 100% rule, how much can the Beams and slab package cost, the only one left? Answer in reais."),
     280000, L("720.000 − (90.000 + 310.000 + 40.000) = **R$ 280.000**. A regra dos 100% vale para dinheiro também: a soma dos filhos é o pai. Se o orçamentista de Vigas e laje voltar com R$ 330.000, não dá para “achar” os R$ 50.000 dentro da plataforma: ou outro pacote encolhe, ou o pai muda por decisão registrada.",
       "720,000 − (90,000 + 310,000 + 40,000) = **R$ 280,000**. The 100% rule works for money too: the children add up to the parent. If the Beams and slab estimator comes back with R$ 330,000, you can't “find” the R$ 50,000 inside the deck: either another package shrinks or the parent changes by a recorded decision."),
     [L("Some os três pacotes conhecidos.", "Add up the three known packages."),
      L("O que falta para chegar aos R$ 720.000 é o último pacote.", "What's missing to reach R$ 720,000 is the last package.")],
     unidade="R$", tolerancia=0.001),
   multipla(L("Davi vai escrever a ficha do pacote 1.2 Estacas no dicionário da EAP. O que deve estar nela?", "Davi will write the record for package 1.2 Piles in the WBS dictionary. What should be in it?"),
     [(L("Descrição do trabalho: 24 estacas de concreto, profundidade de 18 m", "Description of work: 24 concrete piles, 18 m deep"), True),
      (L("Critério de aceite: ensaio de carga em 2 estacas, recalque até 10 mm", "Acceptance criterion: load test on 2 piles, settlement up to 10 mm"), True),
      (L("Responsável, premissas (guindaste disponível no dia 15) e estimativa de custo e duração", "Owner, assumptions (crane available on day 15) and cost and duration estimate"), True),
      (L("A escala diária de cada operário, hora a hora, durante a cravação", "Each worker's daily roster, hour by hour, during driving"), False),
      (L("A ata completa de todas as reuniões em que as estacas foram discutidas", "The full minutes of every meeting where the piles were discussed"), False)],
     L("O dicionário diz **o que é** o pacote, **como será aceito**, **quem responde**, **em que se apoia** e **quanto deve custar e durar**. Escala hora a hora é detalhe de execução (cronograma e alocação), e atas ficam no registro do projeto. Com o dicionário, duas pessoas que leem “Estacas” entendem o mesmo trabalho.",
       "The dictionary says **what** the package is, **how it'll be accepted**, **who answers for it**, **what it rests on** and **how much it should cost and take**. An hour-by-hour roster is execution detail (schedule and allocation), and minutes belong in the project records. With the dictionary, two people reading “Piles” understand the same work."),
     [L("O dicionário define o pacote; não registra o dia a dia.", "The dictionary defines the package; it doesn't record day-to-day life."),
      L("Pense: o que alguém precisa saber para orçar e aceitar as estacas?", "Think: what would someone need to know to estimate and accept the piles?")]),
   escolha(L("Davi quer quebrar a EAP até o nível de “apertar cada parafuso da rampa”, já no primeiro mês. A rampa só começa daqui a cinco meses e o projeto dela ainda vai mudar. O que a Otter sugere?", "Davi wants to break the WBS down to “tighten each ramp bolt”, already in month one. The ramp only starts five months from now and its design will still change. What does Otter suggest?"),
     [(L("Detalhar já até o último parafuso, porque quanto mais fino o detalhe desde o início, mais precisa a estimativa e menor o risco do projeto", "Detail it now down to the last bolt, because the finer the detail, the more accurate the estimate and the lower the risk"), False,
       L("Detalhar o que ainda vai mudar é retrabalho garantido, e a precisão é falsa: o projeto da rampa nem está fechado.", "Detailing what will still change is guaranteed rework, and the accuracy is fake: the ramp design isn't even settled.")),
      (L("Deixar a rampa no nível de pacote, com estimativa por faixa, e detalhar quando o projeto dela estiver fechado e o início se aproximar", "Keep the ramp at package level, with a range estimate, and detail it once its design is settled and the start draws near"), True,
       L("Isso: planejamento em ondas sucessivas. Detalha-se o que está perto e firme; o que está longe fica num nível que ainda permite estimar.", "Right: rolling wave planning. You detail what's near and firm; what's far stays at a level that still allows estimating.")),
      (L("Tirar a rampa da EAP por enquanto e só incluir quando faltar um mês para começar a obra dela", "Take the ramp out of the WBS for now and only add it a month before its work starts"), False,
       L("Tirar quebra a regra dos 100%: a rampa é escopo e precisa de verba e dono desde já, mesmo sem detalhe.", "Removing it breaks the 100% rule: the ramp is scope and needs funding and an owner now, even without detail."))],
     L("Decompõe-se até onde dá para **estimar e atribuir com confiança**. O que está longe e incerto fica num nível mais alto e é detalhado depois, sem sair da árvore.",
       "Break it down as far as you can **estimate and assign with confidence**. What's far off and uncertain stays at a higher level and gets detailed later, without leaving the tree."),
     [L("Faz sentido detalhar o que ainda vai mudar?", "Does it make sense to detail what will still change?"),
      L("A rampa precisa continuar na árvore? Em que nível?", "Does the ramp need to stay on the tree? At what level?")])],
  escolha(L("A escola municipal montou a EAP da Feira de Ciências com três ramos: “Segunda”, “Terça” e “Quarta”, cada um com a lista do que fazer no dia. O que está errado?", "The town school built its Science Fair WBS with three branches: “Monday”, “Tuesday” and “Wednesday”, each listing what to do that day. What's wrong?"),
     [(L("Nada: organizar por dia facilita a vida da equipe e é só um jeito diferente de desenhar a mesma EAP", "Nothing: organising by day makes the team's life easier and is just another way to draw the same WBS"), False,
       L("Por dia é cronograma, não EAP. Uma entrega que atravessa os três dias (a divulgação, por exemplo) fica espalhada e sem dono.", "By day is a schedule, not a WBS. A deliverable spanning all three days (publicity, say) ends up scattered and ownerless.")),
      (L("Faltam mais dias: uma feira de três dias precisa de pelo menos cinco ramos, contando montagem e desmontagem", "Days are missing: a three-day fair needs at least five branches, counting set-up and tear-down"), False,
       L("Acrescentar dias não resolve: continua sendo uma lista no tempo, sem as entregas.", "Adding days doesn't fix it: it's still a list over time, without the deliverables.")),
      (L("Está organizada pelo tempo; deveria ser por entregas, como estandes montados, júri e premiação, divulgação e gestão da feira", "It's organised by time; it should be by deliverables, like stands set up, judging and awards, publicity and fair management"), True,
       L("Isso: entregas primeiro, com dono e critério de aceite. Os dias entram depois, no cronograma.", "Right: deliverables first, with an owner and acceptance criterion. Days come in later, in the schedule."))],
     L("EAP responde **o que** será entregue; o cronograma responde **quando**. Misturar os dois esconde entregas e deixa trabalho sem dono.",
       "A WBS answers **what** will be delivered; the schedule answers **when**. Mixing them hides deliverables and leaves work ownerless."),
     [L("“Segunda” é uma entrega ou um momento?", "Is “Monday” a deliverable or a moment?"),
      L("Quem é dono da divulgação, que acontece nos três dias?", "Who owns publicity, which happens on all three days?")]),
  L("A EAP decompõe **entregas**, não tarefas nem dias, e obedece à **regra dos 100%**: nada a mais, nada a menos, gerenciamento incluído. Estima-se e atribui-se no **pacote de trabalho**.",
    "The WBS breaks down **deliverables**, not tasks or days, and obeys the **100% rule**: nothing more, nothing less, management included. Estimating and assigning happen at the **work package**."),
  [escolha(L("Qual destas situações quebra a regra dos 100%?", "Which of these situations breaks the 100% rule?"),
     [(L("A plataforma tem quatro pacotes e a soma das estimativas deles é igual ao orçamento da plataforma", "The deck has four packages and their estimates add up to the deck's budget"), False,
       L("Aqui os filhos somam exatamente o pai: é a regra funcionando.", "Here the children add up exactly to the parent: that's the rule working.")),
      (L("O pacote de rampa ainda não foi detalhado em atividades porque o projeto dela só fecha daqui a três meses", "The ramp package isn't broken into activities yet because its design only closes in three months"), False,
       L("Isso é planejamento em ondas sucessivas: o pacote está na árvore, só não foi detalhado.", "That's rolling wave planning: the package is on the tree, just not detailed yet.")),
      (L("A EAP tem plataforma, elétrica e rampa, mas ninguém pôs ali as reuniões, medições e relatórios da obra", "The WBS has deck, power and ramp, but nobody put the works' meetings, measurements and reports there"), True,
       L("Isso: gerenciar o projeto é trabalho do projeto. Fora da EAP, vira custo sem dono.", "Right: managing the project is project work. Outside the WBS, it becomes ownerless cost."))],
     L("A regra dos 100% falha quando falta trabalho (muitas vezes, o próprio gerenciamento) ou quando sobra o que não é escopo.",
       "The 100% rule fails when work is missing (often management itself) or when non-scope work is added."),
     [L("Procure trabalho real que ficou sem lugar na árvore.", "Look for real work left without a place on the tree."),
      L("Gerenciar a obra também consome horas e dinheiro.", "Managing the works also takes hours and money.")]),
   escolha(L("Em que nível da EAP se estima custo e duração e se nomeia um responsável?", "At which WBS level are cost and duration estimated and an owner named?"),
     [(L("No pacote de trabalho, o nível mais baixo de cada ramo", "At the work package, the lowest level of each branch"), True,
       L("Isso: o pacote é a unidade de estimativa, de responsabilidade e de medição do avanço.", "Right: the package is the unit of estimating, ownership and progress measurement.")),
      (L("Na raiz da árvore, porque o patrocinador aprova o projeto inteiro de uma vez só", "At the root of the tree, because the sponsor approves the whole project at once"), False,
       L("A raiz recebe a soma; estimar só no topo é estimativa análoga, grossa demais para controlar.", "The root gets the sum; estimating only at the top is analogous estimating, too coarse to control.")),
      (L("Em cada atividade do cronograma, já que é ali que as pessoas efetivamente trabalham no dia a dia", "At each schedule activity, since that's where people actually work day to day"), False,
       L("Atividades ajudam a montar a estimativa do pacote, mas responsabilidade e controle ficam no pacote.", "Activities help build the package estimate, but ownership and control sit at the package."))],
     L("**Pacote de trabalho**: onde se estima, se atribui e se mede. As atividades detalham o pacote no cronograma.",
       "**Work package**: where you estimate, assign and measure. Activities detail the package in the schedule."),
     [L("Qual é a menor caixinha da árvore?", "What's the smallest box on the tree?"),
      L("Atividade é do cronograma, não da EAP.", "Activities belong to the schedule, not the WBS.")])],
  resumo=L("A EAP do Davi tinha pintura do Cais 2 e telefonema, mas não tinha rampa nem gerenciamento: a Otter aplica a regra dos 100%.", "Davi's WBS had Pier 2 painting and a phone call, but no ramp or management: Otter applies the 100% rule.")))

M.append(missao("m02b", 2, L("Quanto tempo, de verdade?", "How long, really?"), "davi",
  L("Davi estimou a plataforma em 35 dias: 10 de demolição, 15 de estacas e 10 de vigas e laje. “Peguei o número mais provável de cada um”, explicou, orgulhoso. A Otter abriu o caderno da reforma do Cais 1, de 2019: a demolição lá levou 17 dias por causa de ferragem escondida no deck, e uma estaca quebrou na cravação. Ela devolveu o caderno: “Davi, 35 é o dia em que tudo dá certo ao mesmo tempo. Qual é a chance disso?”.",
    "Davi estimated the deck at 35 days: 10 for demolition, 15 for piles and 10 for beams and slab. “I took the most likely number for each”, he explained, proudly. Otter opened the 2019 Pier 1 renovation notebook: demolition there took 17 days because of rebar hidden in the deck, and one pile broke during driving. She handed the notebook back: “Davi, 35 is the day everything goes right at once. What are the odds of that?”."),
  L("Quatro técnicas, cada uma com sua hora:\n"
    "- **Análoga** (de cima para baixo): parte de um projeto parecido (“o Cais 1 levou 9 meses”). Rápida e barata, boa no começo, quando quase nada está definido; erra muito se os projetos forem menos parecidos do que parecem.\n"
    "- **Paramétrica**: taxa × quantidade (“meio dia por estaca × 24 estacas = 12 dias”). Boa quando a relação é estável e medida em dados reais.\n"
    "- **Bottom-up** (de baixo para cima): estima cada pacote da EAP e soma. Mais precisa e mais cara; exige a EAP pronta.\n"
    "- **Três pontos**: para cada pacote, otimista **o**, mais provável **m** e pessimista **p**. Na distribuição **beta (PERT)**, média = (o + 4m + p) ÷ 6; na **triangular**, (o + m + p) ÷ 3, que pesa mais os extremos. O desvio padrão é aproximado por (p − o) ÷ 6.\n"
    "Três verdades que separam o amador do profissional:\n"
    "- Prazo de obra tem **cauda longa**: dá para atrasar muito mais do que adiantar. Por isso a média fica acima do mais provável, e somar só os “mais prováveis” dá um total otimista.\n"
    "- Para tarefas em **sequência no mesmo caminho**, as médias se somam e as **variâncias** (desvio²) se somam; os desvios não. Isso supõe tarefas independentes e não vale para caminhos que correm em paralelo.\n"
    "- Estimativa honesta é uma **faixa com nível de confiança**. Aproximando por uma curva normal, a média dá cerca de 50% de chance, média + 1 desvio cerca de 84% e média + 2 desvios cerca de 98%. No início do projeto, uma estimativa de ordem de grandeza costuma ter faixa de −25% a +75%; perto da execução, uma estimativa definitiva fica entre −5% e +10%.",
    "Four techniques, each with its moment:\n"
    "- **Analogous** (top-down): starts from a similar project (“Pier 1 took 9 months”). Quick and cheap, good early on, when almost nothing is defined; very wrong if the projects are less alike than they look.\n"
    "- **Parametric**: rate × quantity (“half a day per pile × 24 piles = 12 days”). Good when the relationship is stable and measured on real data.\n"
    "- **Bottom-up**: estimates each WBS package and adds them up. More accurate and more expensive; needs the WBS ready.\n"
    "- **Three-point**: for each package, optimistic **o**, most likely **m** and pessimistic **p**. With the **beta (PERT)** distribution, mean = (o + 4m + p) ÷ 6; with the **triangular**, (o + m + p) ÷ 3, which weighs the extremes more. Standard deviation is approximated by (p − o) ÷ 6.\n"
    "Three truths that separate amateurs from professionals:\n"
    "- Construction durations have a **long tail**: you can run much later than early. So the mean sits above the most likely, and adding only the “most likely” values gives an optimistic total.\n"
    "- For tasks in **sequence on the same path**, means add up and **variances** (deviation²) add up; deviations don't. This assumes independent tasks and doesn't hold for paths running in parallel.\n"
    "- An honest estimate is a **range with a confidence level**. Approximating with a normal curve, the mean gives about a 50% chance, mean + 1 deviation about 84% and mean + 2 deviations about 98%. Early in a project, a rough order of magnitude estimate typically ranges from −25% to +75%; close to execution, a definitive estimate sits between −5% and +10%."),
  [termo(L("Estimativa de três pontos", "Three-point estimate"), L("Usa otimista, mais provável e pessimista. PERT (beta): (o + 4m + p) ÷ 6; triangular: (o + m + p) ÷ 3.", "Uses optimistic, most likely and pessimistic. PERT (beta): (o + 4m + p) ÷ 6; triangular: (o + m + p) ÷ 3.")),
   termo(L("Estimativa paramétrica", "Parametric estimate"), L("Taxa histórica × quantidade, como dias por estaca × número de estacas.", "Historical rate × quantity, like days per pile × number of piles.")),
   termo(L("Variância", "Variance"), L("Desvio padrão ao quadrado. Em tarefas em sequência e independentes, as variâncias se somam; os desvios não.", "Standard deviation squared. For independent tasks in sequence, variances add up; deviations don't.")),
   termo(L("Nível de confiança", "Confidence level"), L("Chance estimada de terminar até um valor. Uma estimativa honesta diz a faixa e a confiança.", "Estimated chance of finishing by a given value. An honest estimate states the range and the confidence."))],
  [classificar(L("Cada pessoa da Capitania estimou de um jeito. Qual técnica cada uma usou?", "Each person at the Harbour Office estimated differently. Which technique did each use?"),
     [("analoga", L("Análoga", "Analogous")), ("param", L("Paramétrica", "Parametric")), ("bottom", L("Bottom-up", "Bottom-up")), ("tres", L("Três pontos", "Three-point"))],
     [(L("“O Cais 1, parecido com este, levou 9 meses; o Cais 3 deve levar uns 9 também”", "“Pier 1, similar to this one, took 9 months; Pier 3 should take about 9 as well”"), "analoga"),
      (L("“São 24 estacas e cravamos 2 por dia, em média: 12 dias de cravação”", "“There are 24 piles and we drive 2 a day on average: 12 days of driving”"), "param"),
      (L("“Somei a estimativa de cada pacote da EAP: dá R$ 1.052.000”", "“I added up each WBS package's estimate: it comes to R$ 1,052,000”"), "bottom"),
      (L("“Demolição: 8 dias se tudo correr bem, 10 o normal, 18 se achar ferragem”", "“Demolition: 8 days if all goes well, 10 normally, 18 if we hit rebar”"), "tres"),
      (L("“Pavimento: R$ 95 por metro quadrado × 800 m²”", "“Paving: R$ 95 per square metre × 800 m²”"), "param"),
      (L("“A reforma do cais de outra cidade custou R$ 1,1 milhão; deve ficar por aí”", "“Another town's pier renovation cost R$ 1.1 million; it should be about that”"), "analoga")],
     L("**Análoga** compara com um projeto inteiro parecido. **Paramétrica** usa uma taxa medida vezes uma quantidade. **Bottom-up** soma os pacotes da EAP. **Três pontos** assume que há incerteza e mede a faixa. Num projeto bem conduzido, as técnicas se combinam: análoga para o termo de abertura, bottom-up com três pontos quando a EAP está pronta.",
       "**Analogous** compares with a whole similar project. **Parametric** uses a measured rate times a quantity. **Bottom-up** adds up the WBS packages. **Three-point** assumes there's uncertainty and measures the range. In a well-run project, techniques combine: analogous for the charter, bottom-up with three points once the WBS is ready."),
     [L("Procure: comparação com outro projeto, taxa × quantidade, soma de partes ou três cenários.", "Look for: comparison with another project, rate × quantity, sum of parts or three scenarios."),
      L("“Por metro quadrado” e “por dia” denunciam a paramétrica.", "“Per square metre” and “per day” give away parametric.")]),
   lab(L("Estime os três pacotes da plataforma com três pontos, usando o caderno do Cais 1", "Estimate the three deck packages with three points, using the Pier 1 notebook"),
     "eap",
     {"raiz": RAIZ_CAIS, "pecas": pecas_eap(), "nos": nos_eap_certos(), "estimar": ["demolicao", "estacas", "vigas"],
      "dados": {"demolicao": {"o": 8, "m": 10, "p": 18}, "estacas": {"o": 12, "m": 15, "p": 24}, "vigas": {"o": 9, "m": 10, "p": 17}}},
     [meta(L("Demolição: o = 8, m = 10, p = 18 dias", "Demolition: o = 8, m = 10, p = 18 days"), ["estimativa", "demolicao", {"o": 8, "m": 10, "p": 18}]),
      meta(L("Estacas: o = 12, m = 15, p = 24 dias", "Piles: o = 12, m = 15, p = 24 days"), ["estimativa", "estacas", {"o": 12, "m": 15, "p": 24}]),
      meta(L("Vigas e laje: o = 9, m = 10, p = 17 dias", "Beams and slab: o = 9, m = 10, p = 17 days"), ["estimativa", "vigas", {"o": 9, "m": 10, "p": 17}]),
      meta(L("O total PERT da plataforma aparece no painel: 38 dias", "The deck's PERT total shows on the panel: 38 days"), ["pertTotalEntre", 37.9, 38.1])],
     [{"a": "estimar", "id": "demolicao", "o": 8, "m": 10, "p": 18}, {"a": "estimar", "id": "estacas", "o": 12, "m": 15, "p": 24},
      {"a": "estimar", "id": "vigas", "o": 9, "m": 10, "p": 17}],
     L("PERT de cada pacote: demolição (8 + 40 + 18) ÷ 6 = **11**; estacas (12 + 60 + 24) ÷ 6 = **16**; vigas e laje (9 + 40 + 17) ÷ 6 = **11**. Total **38 dias**, 3 a mais que os 35 do Davi, só porque o pessimista de cada pacote está mais longe do provável que o otimista. Desvios: 1,67, 2 e 1,33; variâncias 2,78 + 4 + 1,78 = 8,56; desvio total = √8,56 ≈ **2,9 dias**. Somar os desvios daria 5, exagerando a incerteza: num caminho, os atrasos de um pacote às vezes são compensados por folgas de outro.",
       "PERT for each package: demolition (8 + 40 + 18) ÷ 6 = **11**; piles (12 + 60 + 24) ÷ 6 = **16**; beams and slab (9 + 40 + 17) ÷ 6 = **11**. Total **38 days**, 3 more than Davi's 35, only because each package's pessimistic value is further from the likely one than the optimistic is. Deviations: 1.67, 2 and 1.33; variances 2.78 + 4 + 1.78 = 8.56; total deviation = √8.56 ≈ **2.9 days**. Adding deviations would give 5, overstating uncertainty: on a path, one package's delays are sometimes offset by another's slack."),
     [L("O caderno do Cais 1 dá os três pontos de cada pacote na própria meta: é só lançar.", "The Pier 1 notebook gives each package's three points right in the goal: just enter them."),
      L("Depois de lançar os três, confira no painel o total PERT e o desvio total.", "After entering all three, check the PERT total and total deviation on the panel.")],
     permite=["estimar"]),
   numero(L("A plataforma tem média PERT de 38 dias e desvio total de cerca de 2,925 dias. Aproximando por uma curva normal, qual prazo dá cerca de 84% de chance de terminar a tempo (média + 1 desvio)? Responda em dias, com uma casa decimal.", "The deck has a PERT mean of 38 days and a total deviation of about 2.925 days. Approximating with a normal curve, what duration gives about an 84% chance of finishing on time (mean + 1 deviation)? Answer in days, to one decimal place."),
     40.9, L("38 + 2,925 = 40,925, ou **40,9 dias**. Agora compare as promessas possíveis: 35 dias (o do Davi) fica abaixo da média e tem bem menos de 50% de chance; 38 dias, cerca de 50%; 41 dias, cerca de 84%. Qual prometer não é conta: depende do custo de atrasar (multa, reputação) e de quanta reserva o patrocinador aceita pagar. E a aproximação normal é só isso, uma aproximação: com cauda longa, o risco do lado pessimista é um pouco maior do que ela mostra.",
       "38 + 2.925 = 40.925, or **40.9 days**. Now compare the possible promises: 35 days (Davi's) sits below the mean, with well under a 50% chance; 38 days, about 50%; 41 days, about 84%. Which to promise isn't arithmetic: it depends on the cost of being late (penalty, reputation) and how much reserve the sponsor will pay for. And the normal approximation is just that, an approximation: with a long tail, the pessimistic-side risk is a bit larger than it shows."),
     [L("84% corresponde a uma vez o desvio acima da média.", "84% matches one deviation above the mean."),
      L("Some a média e o desvio total.", "Add the mean and the total deviation.")],
     unidade=L("dias", "days"), tolerancia=0.003),
   escolha(L("A Prefeitura quer uma data para anunciar a reabertura. Davi propõe dizer “35 dias de plataforma”. O que a Otter leva à Mestra Iara?", "City Hall wants a date to announce the reopening. Davi suggests saying “35 days of deck work”. What does Otter take to Captain Iara?"),
     [(L("“35 dias, como o Davi calculou, porque prometer um número maior desanima a equipe e ela trabalha mais devagar”", "“35 days, as Davi worked out, because promising a bigger number demotivates the team and it works slower”"), False,
       L("35 é a soma dos mais prováveis: tem menos de 50% de chance. Prometer isso é planejar o atraso.", "35 is the sum of the most likely values: under a 50% chance. Promising it is planning to be late.")),
      (L("“Média de 38 dias; com cerca de 84% de confiança, até 41. A data a anunciar depende de quanto risco a Prefeitura aceita correr”", "“Mean of 38 days; with about 84% confidence, up to 41. The date to announce depends on how much risk City Hall will accept”"), True,
       L("Isso: faixa, confiança e a decisão devolvida a quem assume o risco. É assim que estimativa vira compromisso consciente.", "Right: range, confidence and the decision handed back to whoever bears the risk. That's how an estimate becomes an informed commitment.")),
      (L("“56 dias, a soma dos pessimistas de cada pacote, para garantir à Prefeitura e à Cooperativa que nunca vamos atrasar nem um dia”", "“56 days, the sum of each package's pessimistic value, to assure City Hall and the Cooperative we'll never be a single day late”"), False,
       L("A chance de tudo dar errado ao mesmo tempo é pequeníssima. Prometer o pior caso de cada pacote infla o prazo e, pela Lei de Parkinson, o trabalho tende a ocupá-lo.", "The chance of everything going wrong at once is tiny. Promising each package's worst case inflates the duration and, by Parkinson's law, work tends to fill it."))],
     L("Estimativa profissional = **faixa + confiança**. Escolher o ponto da faixa é decisão de risco, de quem patrocina, não do estimador.",
       "A professional estimate = **range + confidence**. Choosing the point in the range is a risk decision, the sponsor's, not the estimator's."),
     [L("Qual opção diz quanto de chance cada data tem?", "Which option says how likely each date is?"),
      L("Somar todos os otimistas ou todos os pessimistas descreve um mundo que quase nunca acontece.", "Adding all the optimistic or all the pessimistic values describes a world that almost never happens.")])],
  escolha(L("Uma equipe de TI estima a migração de um sistema: otimista 4, mais provável 6 e pessimista 20 semanas. O gerente quer dizer à diretoria “seis semanas”. Qual é a melhor resposta?", "An IT team estimates a system migration: optimistic 4, most likely 6 and pessimistic 20 weeks. The manager wants to tell the board “six weeks”. What's the best answer?"),
     [(L("Seis semanas, porque é o valor mais provável e a diretoria precisa de um número simples para decidir", "Six weeks, because it's the most likely value and the board needs a simple number to decide"), False,
       L("Com pessimista de 20, a cauda é longa: o mais provável fica bem abaixo da média.", "With a pessimistic 20, the tail is long: the most likely value sits well below the mean.")),
      (L("Vinte semanas, porque prometer o pior caso protege a equipe de qualquer surpresa durante a migração", "Twenty weeks, because promising the worst case protects the team from any surprise during the migration"), False,
       L("O pior caso é raro e caro de prometer; além disso, prazo folgado tende a ser todo consumido.", "The worst case is rare and costly to promise; besides, slack deadlines tend to be fully used up.")),
      (L("Média PERT de 8 semanas, desvio de cerca de 2,7; dizer “8 a 11 semanas” e investigar o que levaria aos 20", "PERT mean of 8 weeks, deviation of about 2.7; say “8 to 11 weeks” and investigate what would lead to 20"), True,
       L("Isso: (4 + 24 + 20) ÷ 6 = 8 e (20 − 4) ÷ 6 ≈ 2,7. E um pessimista tão distante é um risco a tratar, não só um número.", "Right: (4 + 24 + 20) ÷ 6 = 8 and (20 − 4) ÷ 6 ≈ 2.7. And such a distant pessimistic value is a risk to deal with, not just a number."))],
     L("Quando o pessimista está muito longe do provável, a média sobe e a faixa abre. Comunique faixa e confiança, e trate a causa da cauda como risco.",
       "When the pessimistic value is far from the likely one, the mean rises and the range widens. Communicate range and confidence, and treat the cause of the tail as a risk."),
     [L("Calcule a média PERT antes de escolher.", "Work out the PERT mean before choosing."),
      L("Um pessimista três vezes maior que o provável diz alguma coisa sobre o risco.", "A pessimistic value three times the likely one says something about risk.")]),
  L("Estimativa honesta é **faixa com confiança**, não chute único. Em sequência, somam-se médias e **variâncias**; o ponto da faixa a prometer é decisão de risco do patrocinador.",
    "An honest estimate is a **range with confidence**, not a single guess. In sequence, means and **variances** add up; which point of the range to promise is the sponsor's risk decision."),
  [escolha(L("Por que, ao somar pacotes em sequência, se somam as variâncias e não os desvios padrão?", "Why, when adding packages in sequence, do you add variances and not standard deviations?"),
     [(L("Porque é raro todos os pacotes atrasarem no máximo ao mesmo tempo; somar desvios exageraria a incerteza total", "Because it's rare for all packages to run at their worst at once; adding deviations would overstate total uncertainty"), True,
       L("Isso: variações independentes se compensam em parte. A raiz da soma das variâncias mede isso.", "Right: independent variations partly cancel out. The root of the sum of variances captures that.")),
      (L("Porque a variância é sempre menor que o desvio padrão, então o total fica mais otimista e o prazo, mais curto", "Because variance is always smaller than standard deviation, so the total gets more optimistic and the duration shorter"), False,
       L("Variância é o desvio ao quadrado: para desvios maiores que 1, é maior. O motivo é estatístico, não um truque para encurtar prazo.", "Variance is deviation squared: for deviations above 1, it's bigger. The reason is statistical, not a trick to shorten durations.")),
      (L("Porque o PMBOK proíbe somar desvios padrão em qualquer situação, mesmo em caminhos paralelos do cronograma", "Because the PMBOK forbids adding standard deviations in any situation, even on parallel schedule paths"), False,
       L("Não é proibição de norma, é estatística. E em caminhos paralelos nem as variâncias se somam: lá o problema é a convergência.", "It's not a rule ban, it's statistics. And on parallel paths not even variances add: there the issue is convergence."))],
     L("Em sequência e com independência: médias somam, variâncias somam, desvio total = √(soma das variâncias).",
       "In sequence and independent: means add, variances add, total deviation = √(sum of variances)."),
     [L("Qual é a chance de os três pacotes darem o pior caso juntos?", "What's the chance of all three packages hitting their worst case together?"),
      L("Atraso num pacote às vezes é compensado em outro.", "A delay in one package is sometimes offset in another.")])],
  resumo=L("Davi somou os “mais prováveis” e chegou a 35 dias; o caderno do Cais 1 diz que a chance disso é pequena.", "Davi added up the “most likely” values and got 35 days; the Pier 1 notebook says the odds of that are slim.")))

M.append(missao("m02c", 2, L("Reserva à vista, não escondida", "Reserves in plain sight, not hidden"), "otter",
  L("O plano do Davi para o Cais 3 cabe numa folha: R$ 1.052.000, seis meses e nenhum real de folga. “Se ninguém atrasar, ainda sobra dinheiro”, ele garante. A Otter pergunta o que acontece se chover forte em setembro, como em três dos últimos dez anos. Davi pensa e confessa que não precisa se preocupar: cada chefe de turma já pôs 20% a mais na própria estimativa, “por garantia”, sem contar a ninguém. A Mestra Iara quer o orçamento na mesa até sexta, com as reservas à vista.",
    "Davi's plan for Pier 3 fits on one sheet: R$ 1,052,000, six months and not a single real of slack. “If nobody's late, there'll even be money left over”, he promises. Otter asks what happens if it rains hard in September, as in three of the last ten years. Davi thinks and admits there's no need to worry: every crew chief already added 20% to their own estimate, “just in case”, without telling anyone. Captain Iara wants the budget on the table by Friday, with the reserves in plain sight."),
  L("Planos falham por **vieses previsíveis**, não por azar:\n"
    "- **Falácia do planejamento**: estimar o próprio projeto pelo cenário ideal, mesmo sabendo que projetos parecidos atrasaram. Antídoto: a **visão de fora** (como foram os últimos dez cais?).\n"
    "- **Ancoragem**: o primeiro número dito contamina todos os seguintes (“o chefe falou 8 dias”).\n"
    "- **Lei de Parkinson**: o trabalho se expande até ocupar o tempo disponível. Folga escondida em cada tarefa é consumida, e o atraso de uma não é compensado pela sobra de outra.\n"
    "- **Síndrome do estudante**: com folga, começa-se tarde; quando surge o imprevisto, a folga já foi gasta.\n"
    "A resposta é tirar a margem de dentro das tarefas e colocá-la **à vista**, com regra de uso:\n"
    "- **Reserva de contingência**: para riscos **identificados** (incógnitas conhecidas: chuva, atraso das vigas, solo pior). Calculada a partir dos riscos, por exemplo pela soma dos valores monetários esperados (probabilidade × impacto). Faz parte da **linha de base dos custos**; o gerente a usa quando o risco acontece.\n"
    "- **Reserva gerencial**: para o que **ninguém previu** (incógnitas desconhecidas). Fica **fora** da linha de base, mas **dentro do orçamento**; usá-la exige o patrocinador e muda a linha de base.\n"
    "Assim: estimativas dos pacotes + contingência = **linha de base dos custos**; + reserva gerencial = **orçamento do projeto**.\n"
    "Distribuída no tempo e acumulada, a linha de base desenha a **curva S**: começa devagar (mobilização), acelera no meio (estacas e vigas) e achata no fim (acabamento e testes). Ela é a régua do avanço: sem ela, “já gastamos 60%” não diz se isso é bom ou ruim.",
    "Plans fail through **predictable biases**, not bad luck:\n"
    "- **Planning fallacy**: estimating your own project by the ideal scenario, even knowing similar projects ran late. Antidote: the **outside view** (how did the last ten piers go?).\n"
    "- **Anchoring**: the first number spoken contaminates all the rest (“the chief said 8 days”).\n"
    "- **Parkinson's law**: work expands to fill the time available. Slack hidden in each task gets consumed, and one task's delay isn't offset by another's surplus.\n"
    "- **Student syndrome**: with slack, people start late; when the surprise comes, the slack is already gone.\n"
    "The answer is to take the margin out of the tasks and put it **in plain sight**, with rules for using it:\n"
    "- **Contingency reserve**: for **identified** risks (known unknowns: rain, beam delay, worse soil). Calculated from the risks, for example as the sum of expected monetary values (probability × impact). It's part of the **cost baseline**; the manager uses it when the risk occurs.\n"
    "- **Management reserve**: for what **nobody foresaw** (unknown unknowns). It sits **outside** the baseline but **inside the budget**; using it requires the sponsor and changes the baseline.\n"
    "So: package estimates + contingency = **cost baseline**; + management reserve = **project budget**.\n"
    "Spread over time and accumulated, the baseline draws the **S-curve**: slow start (mobilisation), steep middle (piles and beams), flat end (finishing and tests). It's the yardstick for progress: without it, “we've spent 60%” doesn't say whether that's good or bad."),
  [termo(L("Reserva de contingência", "Contingency reserve"), L("Dinheiro ou tempo para riscos identificados. Faz parte da linha de base; o gerente a administra.", "Money or time for identified risks. Part of the baseline; the manager administers it.")),
   termo(L("Reserva gerencial", "Management reserve"), L("Dinheiro para o imprevisível. Fora da linha de base e dentro do orçamento; liberada pelo patrocinador.", "Money for the unforeseeable. Outside the baseline and inside the budget; released by the sponsor.")),
   termo(L("Linha de base dos custos", "Cost baseline"), L("Estimativas dos pacotes + reserva de contingência, distribuídas no tempo. Desenha a curva S.", "Package estimates + contingency reserve, spread over time. It draws the S-curve.")),
   termo(L("Lei de Parkinson", "Parkinson's law"), L("O trabalho se expande até ocupar o tempo disponível; folga escondida tende a ser consumida.", "Work expands to fill the time available; hidden slack tends to be consumed."))],
  [classificar(L("Na reunião de planejamento, ouviram-se estas frases. Qual viés aparece em cada uma?", "At the planning meeting, these lines were heard. Which bias shows up in each?"),
     [("falacia", L("Falácia do planejamento", "Planning fallacy")), ("ancora", L("Ancoragem", "Anchoring")), ("parkinson", L("Lei de Parkinson", "Parkinson's law")), ("estudante", L("Síndrome do estudante", "Student syndrome"))],
     [(L("“Os outros cais atrasaram, mas este é diferente: agora a equipe é boa”", "“The other piers ran late, but this one's different: the team is good now”"), "falacia"),
      (L("“O chefe disse uns 8 dias; vou pôr 9, para não parecer que discordo”", "“The chief said about 8 days; I'll put 9, so it doesn't look like I disagree”"), "ancora"),
      (L("“Davi falou 35 dias na primeira reunião; toda revisão desde então fica entre 34 e 37”", "“Davi said 35 days at the first meeting; every revision since stays between 34 and 37”"), "ancora"),
      (L("“A elétrica tinha 12 dias e terminou em 12, mesmo sendo trabalho de 8”", "“The electrics had 12 days and finished in 12, even though it was 8 days' work”"), "parkinson"),
      (L("“Temos folga na rampa, então a turma só começa na última semana possível”", "“We have float on the ramp, so the crew only starts in the last possible week”"), "estudante"),
      (L("“Não precisa olhar o histórico de chuva: este ano o tempo vai ajudar”", "“No need to look at the rain history: the weather will help this year”"), "falacia")],
     L("**Falácia do planejamento** ignora a visão de fora (“este é diferente”). **Ancoragem** gira em torno do primeiro número dito. **Parkinson** consome o prazo disponível, mesmo quando o trabalho cabia em menos. **Síndrome do estudante** adia o início até a folga acabar. Os dois últimos explicam por que folga escondida em cada tarefa não protege o projeto: ela some sem ninguém ver.",
       "The **planning fallacy** ignores the outside view (“this one's different”). **Anchoring** circles around the first number spoken. **Parkinson** uses up the available time, even when the work fitted in less. **Student syndrome** delays the start until the slack is gone. The last two explain why slack hidden in each task doesn't protect the project: it vanishes unseen."),
     [L("Há um primeiro número contaminando a frase? É ancoragem.", "Is a first number contaminating the line? That's anchoring."),
      L("Prazo todo usado é Parkinson; começar tarde de propósito é síndrome do estudante.", "Time fully used is Parkinson; starting late on purpose is student syndrome.")]),
   lab(L("Tire a folga escondida da árvore, reestime a elétrica pelo histórico e monte as duas reservas à vista", "Take the hidden slack off the tree, re-estimate the electrics from history and set up both reserves in plain sight"),
     "eap",
     {"raiz": RAIZ_CAIS,
      "pecas": pecas_eap([{"id": "folga20", "nome": L("Folga de 20% embutida pelos chefes de turma", "20% slack built in by the crew chiefs"), "tipo": "fora"}]),
      "nos": nos_eap_certos() + [{"id": "folga20", "pai": "cais3"}],
      "estimar": ["cabos"], "dados": {"cabos": {"o": 6, "m": 8, "p": 16}}, "reservas": True},
     [meta(L("A folga escondida saiu da EAP", "The hidden slack left the WBS"), ["fora", "folga20"]),
      meta(L("Cabos e quadros pelo histórico: o = 6, m = 8, p = 16 dias", "Cables and switchboards from history: o = 6, m = 8, p = 16 days"), ["estimativa", "cabos", {"o": 6, "m": 8, "p": 16}]),
      meta(L("Reserva de **contingência** = soma dos valores esperados dos riscos: R$ 48.000", "**Contingency** reserve = sum of the risks' expected values: R$ 48,000"), ["reservaEntre", "contingencia", 48000, 48000]),
      meta(L("Reserva **gerencial** = 5% da linha de base dos custos (R$ 1.100.000): R$ 55.000", "**Management** reserve = 5% of the cost baseline (R$ 1,100,000): R$ 55,000"), ["reservaEntre", "gerencial", 55000, 55000])],
     [{"a": "tirar", "id": "folga20"}, {"a": "estimar", "id": "cabos", "o": 6, "m": 8, "p": 16},
      {"a": "reserva", "tipo": "contingencia", "v": 48000}, {"a": "reserva", "tipo": "gerencial", "v": 55000}],
     L("Riscos identificados: chuva forte (30% × R$ 60.000 = **18.000**), atraso das vigas (20% × R$ 50.000 = **10.000**) e solo pior nas estacas (25% × R$ 80.000 = **20.000**). Contingência = **R$ 48.000**. Linha de base = 1.052.000 + 48.000 = **R$ 1.100.000**; gerencial = 5% disso = **R$ 55.000**; orçamento = **R$ 1.155.000**, dentro do teto de R$ 1,2 milhão. A elétrica sai de 8 dias (a âncora do chefe) para média PERT de (6 + 32 + 16) ÷ 6 = **9**. Repare: a contingência não cobre todos os riscos ao mesmo tempo (isso daria R$ 190.000). Ela é dimensionada para a carteira de riscos, apostando que nem todos acontecem.",
       "Identified risks: heavy rain (30% × R$ 60,000 = **18,000**), beam delay (20% × R$ 50,000 = **10,000**) and worse soil for the piles (25% × R$ 80,000 = **20,000**). Contingency = **R$ 48,000**. Baseline = 1,052,000 + 48,000 = **R$ 1,100,000**; management = 5% of that = **R$ 55,000**; budget = **R$ 1,155,000**, within the R$ 1.2 million cap. The electrics go from 8 days (the chief's anchor) to a PERT mean of (6 + 32 + 16) ÷ 6 = **9**. Note: contingency doesn't cover every risk at once (that would be R$ 190,000). It's sized for the risk portfolio, betting that not all of them happen."),
     [L("A folga embutida não é entrega: tire-a da árvore. Para a contingência, multiplique probabilidade por impacto em cada risco e some.", "Built-in slack isn't a deliverable: take it off the tree. For contingency, multiply probability by impact for each risk and add up."),
      L("Riscos: 30% de R$ 60.000, 20% de R$ 50.000, 25% de R$ 80.000. A gerencial é 5% de R$ 1.100.000.", "Risks: 30% of R$ 60,000, 20% of R$ 50,000, 25% of R$ 80,000. Management is 5% of R$ 1,100,000.")],
     permite=["tirar", "estimar", "reserva"],
     ajuda=L("Riscos do Cais 3: chuva forte 30% × R$ 60.000; atraso das vigas 20% × R$ 50.000; solo pior 25% × R$ 80.000. Pacotes somam R$ 1.052.000. Política da Prefeitura: reserva gerencial de 5% da linha de base.",
             "Pier 3 risks: heavy rain 30% × R$ 60,000; beam delay 20% × R$ 50,000; worse soil 25% × R$ 80,000. Packages add up to R$ 1,052,000. City Hall policy: management reserve of 5% of the baseline.")),
   numero(L("A linha de base dos custos (R$ 1.100.000) foi distribuída por mês, em milhares de reais: 80, 150, 260, 300, 200 e 110. Pela curva S, quanto deveria ter sido gasto até o fim do mês 4? Responda em reais.", "The cost baseline (R$ 1,100,000) was spread by month, in thousands of reais: 80, 150, 260, 300, 200 and 110. According to the S-curve, how much should have been spent by the end of month 4? Answer in reais."),
     790000, L("80 + 150 + 260 + 300 = **R$ 790.000**, ou 72% da linha de base. É isso que torna a curva útil: se no fim do mês 4 a obra gastou R$ 600.000, isso pode ser economia ou atraso, e só comparando com o trabalho realmente feito (o valor agregado, no mundo 12) dá para saber. O formato em S vem do ritmo da obra: pouco gasto na mobilização, pico com estacas e vigas, cauda no acabamento.",
       "80 + 150 + 260 + 300 = **R$ 790,000**, or 72% of the baseline. That's what makes the curve useful: if by the end of month 4 the works spent R$ 600,000, that could be savings or delay, and only by comparing with the work actually done (earned value, in world 12) can you tell. The S shape comes from the works' rhythm: little spending at mobilisation, a peak with piles and beams, a tail at finishing."),
     [L("A curva S é acumulada: some mês a mês.", "The S-curve is cumulative: add month by month."),
      L("Some os quatro primeiros meses e passe de milhares para reais.", "Add the first four months and convert from thousands to reais.")],
     unidade="R$", tolerancia=0.001),
   escolha(L("No mês 5, um vazamento de óleo de um barco vizinho, que ninguém tinha previsto, contamina o canteiro: limpeza de R$ 30.000. De onde sai o dinheiro e quem decide?", "In month 5, an oil leak from a neighbouring boat, which nobody had foreseen, contaminates the site: R$ 30,000 clean-up. Where does the money come from and who decides?"),
     [(L("Da reserva de contingência, pelo próprio gerente, porque é para isso que serve qualquer reserva que o projeto tenha", "From the contingency reserve, by the manager alone, because that's what any project reserve is for"), False,
       L("A contingência foi calculada para chuva, vigas e solo. Gastá-la num imprevisto deixa esses riscos descobertos.", "Contingency was sized for rain, beams and soil. Spending it on a surprise leaves those risks uncovered.")),
      (L("Da reserva gerencial, com aprovação do patrocinador, e a linha de base dos custos é atualizada", "From the management reserve, with the sponsor's approval, and the cost baseline is updated"), True,
       L("Isso: imprevisto é incógnita desconhecida. A gerencial existe para isso, e usá-la passa pelo patrocinador.", "Right: a surprise is an unknown unknown. The management reserve exists for this, and using it goes through the sponsor.")),
      (L("Dos 20% que os chefes de turma já tinham embutido nas próprias estimativas, que estão sobrando nos pacotes", "From the 20% the crew chiefs had already built into their estimates, which is sitting in the packages"), False,
       L("Folga escondida não é reserva: ninguém sabe quanto sobrou, e pela Lei de Parkinson provavelmente já foi consumida.", "Hidden slack isn't a reserve: nobody knows how much is left, and by Parkinson's law it has probably been used up."))],
     L("Risco identificado que acontece: **contingência**, pelo gerente. Imprevisto que ninguém mapeou: **gerencial**, pelo patrocinador, com atualização da linha de base.",
       "An identified risk that occurs: **contingency**, by the manager. A surprise nobody mapped: **management reserve**, by the sponsor, with the baseline updated."),
     [L("O vazamento estava no registro de riscos?", "Was the leak in the risk register?"),
      L("Qual reserva fica fora da linha de base e precisa de quem está acima do gerente?", "Which reserve sits outside the baseline and needs someone above the manager?")])],
  escolha(L("Uma ONG organiza um mutirão para reformar uma creche em 10 fins de semana. Cada coordenador de equipe acrescentou, por conta própria, um fim de semana “de segurança” no seu pedaço. O que a coordenação deveria fazer?", "A charity organises a volunteer drive to refurbish a nursery over 10 weekends. Each team coordinator added, on their own, one “safety” weekend to their part. What should the coordination do?"),
     [(L("Manter as margens individuais, já que cada coordenador conhece melhor o seu pedaço da obra e sabe exatamente o quanto vai precisar", "Keep the individual margins, since each coordinator knows their own part of the work best and knows exactly how much they'll need"), False,
       L("Margens espalhadas somam muito e, pela Lei de Parkinson, tendem a ser consumidas mesmo sem necessidade.", "Scattered margins add up to a lot and, by Parkinson's law, tend to be used even when not needed.")),
      (L("Tirar as margens das partes, estimar com faixa e criar uma reserva única, visível, ligada aos riscos (chuva, doações atrasadas)", "Take the margins out of the parts, estimate with ranges and create one visible reserve tied to the risks (rain, late donations)"), True,
       L("Isso: reserva agregada é menor que a soma das margens e protege o projeto todo, porque nem todo risco acontece.", "Right: a pooled reserve is smaller than the sum of the margins and protects the whole project, because not every risk occurs.")),
      (L("Cortar as margens e não pôr nada no lugar, para pressionar as equipes a trabalhar mais rápido e cumprir os 10", "Cut the margins and put nothing in their place, to push the teams to work faster and hit the 10"), False,
       L("Sem reserva, qualquer chuva vira atraso. O problema não era ter margem, era escondê-la.", "With no reserve, any rain becomes a delay. The problem wasn't having margin, it was hiding it."))],
     L("Margem escondida em cada parte é consumida; margem **agregada e à vista**, ligada a riscos, protege o todo com menos tempo e dinheiro.",
       "Margin hidden in each part gets used up; margin **pooled and visible**, tied to risks, protects the whole with less time and money."),
     [L("Se todos os coordenadores usarem a margem, quantos fins de semana sobram?", "If every coordinator uses their margin, how many weekends are left?"),
      L("Nem todo risco acontece ao mesmo tempo.", "Not every risk happens at once.")]),
  L("Margem não se esconde nas tarefas: vira **reserva de contingência** (riscos conhecidos, na linha de base, com o gerente) e **reserva gerencial** (imprevistos, fora da linha de base, com o patrocinador). A linha de base no tempo é a **curva S**.",
    "Margin isn't hidden in tasks: it becomes **contingency reserve** (known risks, in the baseline, with the manager) and **management reserve** (surprises, outside the baseline, with the sponsor). The baseline over time is the **S-curve**."),
  [escolha(L("Qual destas afirmações sobre o orçamento do Cais 3 está correta?", "Which of these statements about Pier 3's budget is correct?"),
     [(L("Orçamento = linha de base dos custos + reserva gerencial; a linha de base já inclui a contingência", "Budget = cost baseline + management reserve; the baseline already includes contingency"), True,
       L("Isso: R$ 1.052.000 + 48.000 = 1.100.000 (linha de base); + 55.000 = 1.155.000 (orçamento).", "Right: R$ 1,052,000 + 48,000 = 1,100,000 (baseline); + 55,000 = 1,155,000 (budget).")),
      (L("Linha de base = soma dos pacotes; as duas reservas ficam fora dela e são controladas pelo patrocinador", "Baseline = sum of the packages; both reserves sit outside it and are controlled by the sponsor"), False,
       L("A contingência fica dentro da linha de base e é administrada pelo gerente; só a gerencial fica fora.", "Contingency sits inside the baseline and is administered by the manager; only the management reserve sits outside.")),
      (L("Orçamento = soma dos pacotes; reservas são tiradas do lucro da empreiteira caso algo dê errado na obra", "Budget = sum of the packages; reserves come out of the contractor's profit if something goes wrong on site"), False,
       L("Reserva é parte do orçamento do projeto, planejada e aprovada; não é sacrifício improvisado de alguém.", "A reserve is part of the project budget, planned and approved; it isn't someone's improvised sacrifice."))],
     L("Pacotes + contingência = linha de base dos custos. Linha de base + gerencial = orçamento.", "Packages + contingency = cost baseline. Baseline + management reserve = budget."),
     [L("Qual reserva o gerente administra sozinho?", "Which reserve does the manager administer alone?"),
      L("Monte a soma em duas camadas.", "Build the sum in two layers.")])],
  resumo=L("Cada chefe de turma escondeu 20% de folga; a Otter troca as margens escondidas por reservas à vista e uma curva S.", "Every crew chief hid 20% slack; Otter swaps hidden margins for visible reserves and an S-curve."),
  aparte=("iara", L("Folga que ninguém vê, ninguém controla. Quero as reservas no papel, com nome e regra.", "Slack nobody sees, nobody controls. I want the reserves on paper, with a name and a rule."))))


# ======================= Mundo 3 · Schedule (Canteiro do Cais 3) =======================
def tarefas_laje():
    return [
        {"id": "os", "nome": L("Ordem de serviço", "Notice to proceed"), "dur": 0, "marco": True},
        {"id": "t1", "nome": L("Escoramento", "Shoring"), "dur": 4},
        {"id": "t2", "nome": L("Demolição da laje velha", "Old slab demolition"), "dur": 10},
        {"id": "t3", "nome": L("Concretagem da laje nova", "New slab pour"), "dur": 3},
        {"id": "t4", "nome": L("Desforma", "Formwork removal"), "dur": 2},
        {"id": "t5", "nome": L("Passagem dos cabos", "Cable pulling"), "dur": 6},
        {"id": "t6", "nome": L("Inspeção elétrica", "Electrical inspection"), "dur": 3},
        {"id": "lib", "nome": L("Laje liberada", "Slab released"), "dur": 0, "marco": True},
    ]

def _d(de, para, tipo="TI", df=0):
    return {"de": de, "para": para, "tipo": tipo, "def": df}

M.append(missao("m03a", 3, L("Quem espera por quem", "Who waits for whom"), "davi",
  L("Davi montou o cronograma da laje do Cais 3 em fila indiana: cada tarefa começa quando a anterior termina, 26 dias no total. Parece prudente, mas está errado nos dois sentidos. A Turma do Concreto avisou que o concreto precisa de 7 dias de cura antes da desforma, e o Davi pôs a desforma no dia seguinte à concretagem. Ao mesmo tempo, a demolição pode começar 2 dias depois do início do escoramento, sem esperar ele acabar. A Otter resumiu: “o plano está lento onde dava para sobrepor e rápido onde o concreto não deixa”.",
    "Davi built the Pier 3 slab schedule in single file: each task starts when the previous one ends, 26 days in total. It looks prudent, but it's wrong both ways. The Concrete Crew warned that concrete needs 7 days of curing before formwork comes off, and Davi put formwork removal the day after the pour. Meanwhile, demolition can start 2 days after shoring starts, without waiting for it to finish. Otter summed it up: “the plan is slow where things could overlap and fast where the concrete won't allow it”."),
  L("O cronograma em rede (método do diagrama de precedência) põe as tarefas em caixas e as **dependências** em setas. São quatro tipos:\n"
    "- **Término-início (TI)**: B só começa quando A termina. O mais comum: concretar depois de demolir.\n"
    "- **Início-início (II)**: B só começa depois que A começa. Demolir pode começar quando o escoramento já começou.\n"
    "- **Término-término (TT)**: B só termina depois que A termina. A inspeção elétrica só pode acabar depois que os cabos acabarem.\n"
    "- **Início-término (IT)**: B só termina depois que A começa. Raro: o cais velho só para de operar quando a balsa provisória começa a operar.\n"
    "A **defasagem** (espera) é um tempo obrigatório entre as duas pontas da seta, sem trabalho e sem recurso: os 7 dias de cura são TI com defasagem de +7. Uma **antecipação** é defasagem negativa: TI com −2 permite começar o pavimento 2 dias antes do fim da montagem.\n"
    "Nem toda seta é igual em força:\n"
    "- **Obrigatória**: vem da física ou do contrato (não se monta viga sem estaca).\n"
    "- **Arbitrária** (preferencial): é costume ou boa prática; pode ser revista quando é preciso ganhar tempo.\n"
    "- **Externa**: depende de alguém de fora (licença ambiental, entrega do Estaleiro).\n"
    "**Marcos** são eventos de duração zero (ordem de serviço, laje liberada): não consomem tempo, mas marcam compromissos e pontos de controle. **Restrições de data** vêm de fora: “não iniciar antes de 10/03” (a licença só sai então), “terminar até 30/11” (inauguração marcada). Use poucas: cada restrição força datas e pode esconder a folga real que a rede calcularia.",
    "A network schedule (precedence diagramming method) puts tasks in boxes and **dependencies** on arrows. There are four types:\n"
    "- **Finish-to-start (FS)**: B starts only when A finishes. The most common: pour after demolishing.\n"
    "- **Start-to-start (SS)**: B starts only after A starts. Demolition can start once shoring has started.\n"
    "- **Finish-to-finish (FF)**: B finishes only after A finishes. The electrical inspection can only end after the cables are done.\n"
    "- **Start-to-finish (SF)**: B finishes only after A starts. Rare: the old pier only stops operating when the temporary ferry starts operating.\n"
    "A **lag** is a mandatory wait between the two ends of the arrow, with no work and no resource: the 7 days of curing are FS with a +7 lag. A **lead** is a negative lag: FS with −2 lets paving start 2 days before assembly finishes.\n"
    "Not every arrow is equally strong:\n"
    "- **Mandatory**: comes from physics or contract (no beams without piles).\n"
    "- **Discretionary** (preferential): habit or good practice; it can be revisited when time must be gained.\n"
    "- **External**: depends on someone outside (environmental permit, Shipyard delivery).\n"
    "**Milestones** are zero-duration events (notice to proceed, slab released): they take no time but mark commitments and control points. **Date constraints** come from outside: “start no earlier than 10 Mar” (the permit only comes then), “finish by 30 Nov” (opening is booked). Use few: each constraint forces dates and can hide the real float the network would calculate."),
  [termo(L("TI, II, TT, IT", "FS, SS, FF, SF"), L("Tipos de dependência: término-início, início-início, término-término e início-término.", "Dependency types: finish-to-start, start-to-start, finish-to-finish and start-to-finish.")),
   termo(L("Defasagem e antecipação", "Lag and lead"), L("Defasagem: espera obrigatória sem trabalho entre tarefas (como a cura). Antecipação: defasagem negativa, sobreposição.", "Lag: mandatory wait with no work between tasks (like curing). Lead: negative lag, overlap.")),
   termo(L("Marco", "Milestone"), L("Evento de duração zero que marca um compromisso ou ponto de controle.", "Zero-duration event marking a commitment or control point.")),
   termo(L("Dependência arbitrária", "Discretionary dependency"), L("Sequência escolhida por costume ou boa prática, não por necessidade; pode ser revista.", "Sequence chosen by habit or good practice, not necessity; it can be revisited."))],
  [classificar(L("Que tipo de dependência descreve cada caso do canteiro?", "Which dependency type describes each site case?"),
     [("TI", L("Término-início (TI)", "Finish-to-start (FS)")), ("II", L("Início-início (II)", "Start-to-start (SS)")),
      ("TT", L("Término-término (TT)", "Finish-to-finish (FF)")), ("IT", L("Início-término (IT)", "Start-to-finish (SF)"))],
     [(L("A montagem das vigas só começa quando a cravação das estacas termina", "Beam assembly only starts when pile driving finishes"), "TI"),
      (L("A topografia acompanha a cravação: só pode começar quando a primeira estaca começar", "Surveying follows the driving: it can only start when the first pile starts"), "II"),
      (L("O “como construído” só pode ser concluído depois que a montagem for concluída", "The as-built drawings can only be completed after assembly is completed"), "TT"),
      (L("A vigilância noturna do canteiro só pode terminar quando o portão eletrônico começar a funcionar", "Night security on site can only end when the electronic gate starts working"), "IT"),
      (L("A pintura de sinalização vem depois do pavimento, com 3 dias de espera para secar", "Marking paint comes after paving, with a 3-day wait to dry"), "TI"),
      (L("A limpeza final só termina 1 dia depois de acabar o comissionamento", "Final cleaning only finishes 1 day after commissioning ends"), "TT")],
     L("Leia **qual ponta controla qual**. “Só começa quando termina” é TI; “só começa quando começa” é II; “só termina quando termina” é TT; e “só termina quando o outro começa” é IT, típico de troca de turno ou de sistema (o velho só sai quando o novo entra). A espera de secagem não muda o tipo: é TI com defasagem.",
       "Read **which end controls which**. “Starts only when it finishes” is FS; “starts only when it starts” is SS; “finishes only when it finishes” is FF; and “finishes only when the other starts” is SF, typical of shift or system changeovers (the old one leaves only when the new one comes in). The drying wait doesn't change the type: it's FS with a lag."),
     [L("Sublinhe as duas palavras: começa/termina de quem espera e começa/termina de quem manda.", "Underline both words: start/finish of the waiting task and start/finish of the controlling task."),
      L("Quando algo velho só pode parar depois que o novo começa, é início-término.", "When something old can only stop after the new one starts, it's start-to-finish.")]),
   lab(L("Conserte as dependências do Davi: sobreponha o que pode, respeite a cura e a inspeção, e veja o fim mudar", "Fix Davi's dependencies: overlap what can overlap, respect curing and inspection, and watch the end date change"),
     "rede",
     {"unidade": "dias", "tarefas": tarefas_laje(), "prazo": 24,
      "deps": [_d("os", "t1"), _d("t1", "t2"), _d("t2", "t3"), _d("t3", "t4"), _d("t3", "t5"), _d("t5", "t6"), _d("t4", "lib"), _d("t6", "lib")],
      "deps_certas": [_d("os", "t1"), _d("t1", "t2", "II", 2), _d("t2", "t3"), _d("t3", "t4", "TI", 7), _d("t3", "t5"), _d("t5", "t6", "TT", 2), _d("t4", "lib"), _d("t6", "lib")]},
     [meta(L("Demolição começa 2 dias depois do **início** do escoramento (II +2)", "Demolition starts 2 days after shoring **starts** (SS +2)"), ["ligado", "t1", "t2", "II"]),
      meta(L("Inspeção termina 2 dias depois do **fim** dos cabos (TT +2)", "Inspection finishes 2 days after cables **finish** (FF +2)"), ["ligado", "t5", "t6", "TT"]),
      meta(L("Todas as dependências como a obra exige, incluindo os 7 dias de cura", "All dependencies as the works require, including the 7 curing days"), ["depsCertas"]),
      meta(L("Laje liberada até o dia 24", "Slab released by day 24"), ["fimAte", 24])],
     [{"a": "desligar", "de": "t1", "para": "t2"}, {"a": "ligar", "de": "t1", "para": "t2", "tipo": "II", "def": 2},
      {"a": "desligar", "de": "t3", "para": "t4"}, {"a": "ligar", "de": "t3", "para": "t4", "tipo": "TI", "def": 7},
      {"a": "desligar", "de": "t5", "para": "t6"}, {"a": "ligar", "de": "t5", "para": "t6", "tipo": "TT", "def": 2}],
     L("Com as setas certas, o fim passa de 26 para **24 dias**, e o motivo é instrutivo. A sobreposição (II +2) adianta tudo em 2 dias; a inspeção em TT corre junto com os cabos. Mas a cura de 7 dias, que o Davi tinha esquecido, empurra a desforma para os dias 22 a 24 e **entra no caminho crítico**: a tarefa mais demorada do fim da obra é uma espera em que ninguém trabalha. O plano do Davi tinha mais dias e, mesmo assim, era fisicamente impossível.",
       "With the right arrows, the end moves from 26 to **24 days**, and the reason is instructive. The overlap (SS +2) brings everything forward 2 days; the FF inspection runs alongside the cables. But the 7-day cure Davi had forgotten pushes formwork removal to days 22 to 24 and **joins the critical path**: the longest stretch at the end of the works is a wait where nobody works. Davi's plan had more days and was still physically impossible."),
     [L("Três setas estão erradas: escoramento → demolição, concretagem → desforma e cabos → inspeção.", "Three arrows are wrong: shoring → demolition, pour → formwork removal and cables → inspection."),
      L("Desligue cada uma e ligue de novo com o tipo e a defasagem certos: II +2, TI +7 e TT +2.", "Unlink each one and link it again with the right type and lag: SS +2, FS +7 and FF +2.")],
     permite=["ligar", "desligar"], mostrar=["folgas"]),
   numero(L("A montagem das vigas termina no fim do dia 30. O pavimento (6 dias) pode começar com antecipação de 2 dias em relação ao fim da montagem (TI −2). O comissionamento (4 dias) vem depois do pavimento, com defasagem de 3 dias para a tinta de sinalização secar (TI +3). Em que dia termina o comissionamento?", "Beam assembly finishes at the end of day 30. Paving (6 days) can start with a 2-day lead on the end of assembly (FS −2). Commissioning (4 days) follows paving, with a 3-day lag for the marking paint to dry (FS +3). On what day does commissioning finish?"),
     41, L("Pavimento: começa em 30 − 2 = 28 e termina em 28 + 6 = **34**. Comissionamento: começa em 34 + 3 = 37 e termina em 37 + 4 = **41**. A antecipação ganhou 2 dias; a defasagem custou 3. Repare que nenhuma das duas tem gente trabalhando: elas só mexem em **quando** o trabalho pode acontecer.",
       "Paving: starts at 30 − 2 = 28 and finishes at 28 + 6 = **34**. Commissioning: starts at 34 + 3 = 37 and finishes at 37 + 4 = **41**. The lead gained 2 days; the lag cost 3. Note that neither has anyone working: they only change **when** work can happen."),
     [L("Antecipação subtrai do fim do predecessor; defasagem soma.", "A lead subtracts from the predecessor's finish; a lag adds."),
      L("Calcule primeiro quando o pavimento termina.", "First work out when paving finishes.")],
     unidade=L("dia", "day"), tolerancia=0.01),
   multipla(L("A Otter quer saber quais setas do Cais 3 dá para rever se for preciso ganhar tempo. Quais destas dependências são arbitrárias (preferenciais)?", "Otter wants to know which Pier 3 arrows could be revisited if time must be gained. Which of these dependencies are discretionary (preferential)?"),
     [(L("A elétrica só começa depois de toda a demolição, “porque sempre fizemos assim”", "Electrics only start after all of demolition, “because we've always done it that way”"), True),
      (L("A encomenda das vigas só sai depois da mobilização do canteiro, por hábito do almoxarifado", "The beam order only goes out after site mobilisation, out of storeroom habit"), True),
      (L("A montagem das vigas só começa depois que as estacas estão cravadas", "Beam assembly only starts after the piles are driven"), False),
      (L("A desforma só depois de 7 dias de cura do concreto", "Formwork removal only after 7 days of concrete curing"), False),
      (L("A obra no rio só começa depois que a licença ambiental for emitida", "River works only start after the environmental permit is issued"), False)],
     L("Estacas antes das vigas e cura antes da desforma são **obrigatórias**: física. A licença é **externa**: não depende da equipe. Já “sempre fizemos assim” e “hábito do almoxarifado” são **arbitrárias**: foram escolhas e podem ser desfeitas. É nelas que se procura tempo de graça antes de pagar hora extra, como você vai ver na próxima missão.",
       "Piles before beams and curing before formwork removal are **mandatory**: physics. The permit is **external**: it doesn't depend on the team. But “we've always done it that way” and “storeroom habit” are **discretionary**: they were choices and can be undone. That's where you look for free time before paying overtime, as you'll see in the next mission."),
     [L("Pergunte de cada seta: é a física, a lei, ou só um costume?", "Ask of each arrow: is it physics, law, or just habit?"),
      L("Licença é externa, não arbitrária: a equipe não decide quando sai.", "A permit is external, not discretionary: the team doesn't decide when it comes.")])],
  escolha(L("Um hospital vai trocar a ala de emergência antiga por uma nova. Por segurança, a ala antiga só pode encerrar o atendimento quando a nova começar a atender. Qual dependência liga as duas?", "A hospital is replacing its old emergency wing with a new one. For safety, the old wing can only stop seeing patients once the new one starts seeing them. Which dependency links the two?"),
     [(L("Término-início: a nova ala só começa a atender depois que a antiga termina de vez, para não haver duas equipes", "Finish-to-start: the new wing only starts once the old one has fully finished, so there aren't two teams"), False,
       L("Isso deixaria um buraco sem emergência entre o fim de uma e o início da outra: exatamente o que se quer evitar.", "That would leave a gap with no emergency service between one ending and the other starting: exactly what must be avoided.")),
      (L("Início-término: o término da ala antiga depende do início da ala nova", "Start-to-finish: the old wing's finish depends on the new wing's start"), True,
       L("Isso: o fim de uma está preso ao começo da outra. É o caso clássico de troca sem interrupção.", "Right: one's end is tied to the other's start. It's the classic no-interruption changeover.")),
      (L("Início-início: as duas alas precisam começar a funcionar juntas, no mesmo dia, com as mesmas equipes", "Start-to-start: both wings must start operating together, on the same day, with the same teams"), False,
       L("A ala antiga já está funcionando; o que importa é quando ela pode parar, ou seja, o término dela.", "The old wing is already running; what matters is when it can stop, that is, its finish."))],
     L("Quando o **fim** de algo depende do **começo** de outra coisa, a dependência é **início-término**. Rara, mas essencial em trocas de turno, de sistema e de instalação.",
       "When the **end** of something depends on the **start** of something else, the dependency is **start-to-finish**. Rare, but essential in shift, system and facility changeovers."),
     [L("De qual ala estamos controlando o fim?", "Which wing's end are we controlling?"),
      L("E o que precisa acontecer antes desse fim: o começo ou o fim da outra?", "And what must happen before that end: the other's start or finish?")]),
  L("Cada seta tem **tipo** (TI, II, TT, IT) e pode ter **defasagem** ou **antecipação**. Respeite as obrigatórias, desconfie das arbitrárias e use **marcos** para compromissos.",
    "Every arrow has a **type** (FS, SS, FF, SF) and may have a **lag** or **lead**. Respect the mandatory ones, question the discretionary ones and use **milestones** for commitments."),
  [escolha(L("Por que os 7 dias de cura do concreto entram como defasagem, e não como uma tarefa da Turma do Concreto?", "Why do the 7 concrete curing days go in as a lag rather than as a Concrete Crew task?"),
     [(L("Porque durante a cura ninguém trabalha nem é alocado: é só tempo que precisa passar antes da desforma", "Because during curing nobody works or is allocated: it's just time that must pass before formwork removal"), True,
       L("Isso: defasagem é espera sem recurso. Como tarefa, ela prenderia a Turma do Concreto à toa.", "Right: a lag is a wait with no resource. As a task, it would tie up the Concrete Crew for nothing.")),
      (L("Porque defasagem não aparece no caminho crítico e, assim, a cura não atrasa o fim da obra", "Because lags don't show on the critical path, so curing doesn't delay the end of the works"), False,
       L("Defasagem pode estar no caminho crítico: no laboratório, a cura empurrou a liberação da laje.", "A lag can be on the critical path: in the lab, curing pushed back the slab release.")),
      (L("Porque o software de cronograma não aceita tarefas com mais de 5 dias seguidos sem nenhum recurso alocado", "Because scheduling software doesn't accept tasks over 5 days in a row with no resource allocated"), False,
       L("Não é limitação de ferramenta: é a natureza da cura, que é tempo, não trabalho.", "It isn't a tool limitation: it's the nature of curing, which is time, not work."))],
     L("**Defasagem** representa tempo que precisa passar sem trabalho (cura, secagem, prazo legal). Pode, sim, estar no caminho crítico.",
       "A **lag** represents time that must pass without work (curing, drying, legal waiting period). It can indeed be on the critical path."),
     [L("Alguém trabalha enquanto o concreto cura?", "Does anyone work while the concrete cures?"),
      L("Espera também empurra datas.", "Waiting also pushes dates.")])],
  resumo=L("O cronograma em fila indiana do Davi era lento onde dava para sobrepor e esquecia os 7 dias de cura do concreto.", "Davi's single-file schedule was slow where it could overlap and forgot the concrete's 7 curing days.")))

M.append(missao("m03b", 3, L("O caminho que não pode atrasar", "The path that can't slip"), "otter",
  L("A rede completa do Cais 3 tem oito tarefas e termina no dia 50, exatamente no prazo da inauguração. Hoje cedo o Estaleiro Maré Alta avisou que as vigas vão levar 27 dias em vez de 20. Davi entrou em pânico (“atrasou uma semana inteira!”) e já quer pagar hora extra para a turma das estacas. A Otter pediu calma: “antes de gastar um real, descubra se as vigas estavam no caminho crítico, quanta folga elas tinham, e se aquela seta da encomenda precisa mesmo estar ali”.",
    "Pier 3's full network has eight tasks and ends on day 50, exactly on the opening deadline. This morning Maré Alta Shipyard said the beams will take 27 days instead of 20. Davi panicked (“we've lost a whole week!”) and already wants to pay the pile crew overtime. Otter asked for calm: “before spending a single real, find out whether the beams were on the critical path, how much float they had, and whether that order arrow really needs to be there”."),
  L("O **método do caminho crítico** faz duas passadas pela rede:\n"
    "- **Ida**: para cada tarefa, o **início cedo** é o maior **fim cedo** entre os predecessores (todos precisam ter terminado), e fim cedo = início cedo + duração. O maior fim cedo é o fim do projeto.\n"
    "- **Volta**: partindo do fim do projeto, o **fim tarde** de cada tarefa é o menor **início tarde** entre os sucessores, e início tarde = fim tarde − duração.\n"
    "Com as duas passadas:\n"
    "- **Folga total** = início tarde − início cedo: quanto a tarefa pode atrasar **sem atrasar o projeto**.\n"
    "- **Folga livre** = início cedo do sucessor − fim cedo da tarefa: quanto ela pode atrasar **sem atrasar ninguém**. É sempre menor ou igual à folga total.\n"
    "- **Caminho crítico**: a sequência de tarefas com folga total mínima (zero, quando a volta parte do fim cedo). Qualquer atraso nele atrasa o projeto, dia por dia. Pode haver mais de um.\n"
    "O que o profissional sabe e o iniciante esquece:\n"
    "- A folga é do **caminho**, não da tarefa: se a primeira tarefa de uma cadeia gasta a folga, as seguintes ficam sem.\n"
    "- O caminho crítico **muda** quando as durações mudam. Atraso maior que a folga transforma um caminho folgado em crítico, e o antigo crítico ganha folga. Recalcule a cada notícia.\n"
    "- Caminhos **quase críticos** (folga de 1 ou 2 dias) merecem quase a mesma atenção.\n"
    "- Quanto mais caminhos **convergem** numa tarefa, maior a chance de ela começar tarde: basta um deles atrasar.\n"
    "- Antes de comprar tempo, procure tempo de graça: uma **dependência arbitrária** desfeita pode encurtar o caminho sem custo.",
    "The **critical path method** makes two passes through the network:\n"
    "- **Forward pass**: for each task, the **early start** is the largest **early finish** among its predecessors (all must be done), and early finish = early start + duration. The largest early finish is the project end.\n"
    "- **Backward pass**: starting from the project end, each task's **late finish** is the smallest **late start** among its successors, and late start = late finish − duration.\n"
    "With both passes:\n"
    "- **Total float** = late start − early start: how much the task can slip **without delaying the project**.\n"
    "- **Free float** = successor's early start − the task's early finish: how much it can slip **without delaying anyone**. Always less than or equal to total float.\n"
    "- **Critical path**: the chain of tasks with minimum total float (zero, when the backward pass starts from the early finish). Any delay on it delays the project, day for day. There can be more than one.\n"
    "What professionals know and beginners forget:\n"
    "- Float belongs to the **path**, not the task: if the first task in a chain uses the float, the next ones have none.\n"
    "- The critical path **moves** when durations change. A delay bigger than the float turns a slack path critical, and the old critical path gains float. Recalculate with every piece of news.\n"
    "- **Near-critical** paths (1 or 2 days of float) deserve almost the same attention.\n"
    "- The more paths **converge** on a task, the likelier it starts late: one of them slipping is enough.\n"
    "- Before buying time, look for free time: undoing a **discretionary dependency** can shorten the path at no cost."),
  [termo(L("Caminho crítico", "Critical path"), L("Sequência de tarefas com folga total mínima; define o fim do projeto.", "Chain of tasks with minimum total float; it sets the project end.")),
   termo(L("Folga total", "Total float"), L("Quanto uma tarefa pode atrasar sem atrasar o fim do projeto: início tarde − início cedo.", "How much a task can slip without delaying the project end: late start − early start.")),
   termo(L("Folga livre", "Free float"), L("Quanto uma tarefa pode atrasar sem atrasar o início cedo de nenhum sucessor.", "How much a task can slip without delaying any successor's early start.")),
   termo(L("Ida e volta", "Forward and backward pass"), L("Ida calcula inícios e fins cedo; volta calcula os tardios. A diferença é a folga.", "The forward pass works out early starts and finishes; the backward pass, late ones. The difference is float."))],
  [ordenar(L("Ponha em ordem os passos para achar o caminho crítico de uma rede", "Put in order the steps to find a network's critical path"),
     [L("Listar as tarefas, as durações e as dependências", "List the tasks, durations and dependencies"),
      L("Na ida, calcular início e fim cedo, usando o maior fim cedo dos predecessores", "On the forward pass, work out early start and finish, using the largest predecessor early finish"),
      L("Tomar o maior fim cedo como fim do projeto", "Take the largest early finish as the project end"),
      L("Na volta, calcular fim e início tarde, usando o menor início tarde dos sucessores", "On the backward pass, work out late finish and start, using the smallest successor late start"),
      L("Calcular a folga total de cada tarefa (início tarde − início cedo)", "Calculate each task's total float (late start − early start)"),
      L("Marcar como críticas as tarefas de folga mínima e recalcular a cada mudança", "Mark the minimum-float tasks as critical and recalculate with every change")],
     L("Sem a ida não há fim do projeto; sem o fim, a volta não tem de onde partir; sem as duas, não há folga. E o último passo é o que mais se esquece: o caminho crítico é uma foto do momento, não uma etiqueta permanente.",
       "Without the forward pass there's no project end; without the end, the backward pass has nowhere to start; without both, there's no float. And the last step is the one most often forgotten: the critical path is a snapshot, not a permanent label."),
     [L("A volta precisa de um ponto de partida que só a ida fornece.", "The backward pass needs a starting point only the forward pass provides."),
      L("Folga é a diferença entre o tardio e o cedo, então vem depois das duas passadas.", "Float is the difference between late and early, so it comes after both passes.")]),
   numero(L("Na rede original do Cais 3 (A Mobilização 5; B Demolição 10 após A; C Estacas 15 após B; D Vigas 20 após A; E Montagem 10 após C e D; F Elétrica 8 após B; G Pavimento 6 após E; H Comissionamento 4 após G e F), o fim é o dia 50. Se as vigas passarem a levar 27 dias, sem mudar nenhuma seta, em que dia o projeto termina?", "In Pier 3's original network (A Mobilisation 5; B Demolition 10 after A; C Piles 15 after B; D Beams 20 after A; E Assembly 10 after C and D; F Electrics 8 after B; G Paving 6 after E; H Commissioning 4 after G and F), the end is day 50. If the beams now take 27 days, with no arrow changed, on what day does the project end?"),
     52, L("Antes: D ia de 5 a 25, mas E só começava no 30 (esperando as estacas), então D tinha **5 dias de folga total**. Com 27 dias, D termina no 32: 7 de atraso − 5 de folga = **2 dias** a mais. E vai de 32 a 42, G de 42 a 48, H de 48 a **52**. O caminho crítico mudou: agora é A, D, E, G, H, e as estacas ganharam 2 dias de folga. Ou seja: a hora extra que o Davi queria nas estacas seria dinheiro jogado fora.",
       "Before: D ran from 5 to 25, but E only started on 30 (waiting for the piles), so D had **5 days of total float**. At 27 days, D ends on 32: 7 days late − 5 of float = **2 days** extra. E runs 32 to 42, G 42 to 48, H 48 to **52**. The critical path moved: it's now A, D, E, G, H, and the piles gained 2 days of float. In other words: the overtime Davi wanted on the piles would be money thrown away."),
     [L("Calcule a folga total das vigas na rede original: quando E podia começar e quando D terminava?", "Work out the beams' total float in the original network: when could E start and when did D finish?"),
      L("Só o atraso que passa da folga empurra o fim.", "Only the delay beyond the float pushes the end.")],
     unidade=L("dia", "day"), tolerancia=0.01),
   lab(L("As vigas levam 27 dias. Recupere o dia 50 sem gastar nada, revendo uma seta arbitrária, e marque o caminho crítico que resulta", "The beams take 27 days. Win back day 50 without spending anything, by revisiting a discretionary arrow, and mark the resulting critical path"),
     "rede",
     {"unidade": "dias", "tarefas": tarefas_cais({"D": 27}), "deps": deps_cais(), "deps_certas": deps_cais(sem={("A", "D")}), "prazo": 50},
     [meta(L("A encomenda das vigas não espera a mobilização do canteiro: o projeto delas já está aprovado", "The beam order doesn't wait for site mobilisation: their design is already approved"), ["depsCertas"]),
      meta(L("Fim do projeto até o dia 50", "Project end by day 50"), ["fimAte", 50]),
      meta(L("Marcar como críticas exatamente as tarefas sem folga, nem mais nem menos", "Mark as critical exactly the zero-float tasks, no more, no less"), ["marcouCriticas"])],
     [{"a": "desligar", "de": "A", "para": "D"},
      {"a": "marcarCritica", "id": "A", "v": True}, {"a": "marcarCritica", "id": "B", "v": True}, {"a": "marcarCritica", "id": "C", "v": True},
      {"a": "marcarCritica", "id": "E", "v": True}, {"a": "marcarCritica", "id": "G", "v": True}, {"a": "marcarCritica", "id": "H", "v": True}],
     L("A seta A → D era **arbitrária**: o almoxarifado só fazia pedidos com o canteiro montado, mas as vigas são fabricadas no Estaleiro, não no cais. Sem ela, a encomenda sai no dia 0, as vigas chegam no 27 e a montagem começa no 30, quando as estacas terminam. Fim no **dia 50**, custo zero. O caminho crítico volta a ser **A, B, C, E, G, H**, e as vigas ficam com só **3 dias de folga**: um caminho quase crítico, que merece telefonema semanal ao Estaleiro.",
       "Arrow A → D was **discretionary**: the storeroom only placed orders once the site was set up, but the beams are fabricated at the Shipyard, not on the pier. Without it, the order goes out on day 0, the beams arrive on day 27 and assembly starts on 30, when the piles finish. End on **day 50**, zero cost. The critical path goes back to **A, B, C, E, G, H**, and the beams keep only **3 days of float**: a near-critical path that deserves a weekly call to the Shipyard."),
     [L("Qual seta liga duas tarefas que não precisam uma da outra? Pense em onde as vigas são feitas.", "Which arrow links two tasks that don't need each other? Think about where the beams are made."),
      L("Depois de mudar a rede, olhe a coluna de folga total: marque só quem tem zero.", "After changing the network, look at the total float column: mark only those with zero.")],
     permite=["ligar", "desligar", "marcarCritica"], mostrar=["folgas"]),
   escolha(L("Davi dividiu a elétrica em duas tarefas: Cabos (5 dias) e depois Quadros (3 dias), ambas fora do caminho crítico. Os Cabos têm folga total de 23 dias e folga livre de 0. A turma dos cabos quer começar 3 dias mais tarde. O que acontece?", "Davi split the electrics into two tasks: Cables (5 days) then Switchboards (3 days), both off the critical path. Cables have 23 days of total float and 0 free float. The cable crew wants to start 3 days late. What happens?"),
     [(L("Nada muda para ninguém, porque 3 dias é bem menos que os 23 de folga total que a tarefa tem", "Nothing changes for anyone, because 3 days is far less than the task's 23 days of total float"), False,
       L("O fim do projeto não muda, mas com folga livre zero o sucessor sente o atraso na hora.", "The project end doesn't move, but with zero free float the successor feels the delay immediately.")),
      (L("O projeto inteiro atrasa 3 dias, porque a folga livre igual a zero significa que os Cabos estão no caminho crítico", "The whole project slips 3 days, because a free float of zero means the Cables task is sitting right on the critical path"), False,
       L("Folga livre zero não é caminho crítico: quem define criticidade é a folga total, e ela é de 23.", "Zero free float isn't the critical path: total float defines criticality, and it's 23.")),
      (L("O fim do projeto não muda, mas os Quadros começam 3 dias depois e a cadeia fica com 20 dias de folga, não 23", "The project end doesn't move, but Switchboards start 3 days later and the chain is left with 20 days of float, not 23"), True,
       L("Isso: a folga é do caminho. Os Cabos gastaram 3 dias dela, e os Quadros herdam o que sobrou.", "Right: float belongs to the path. Cables used 3 days of it, and Switchboards inherit what's left."))],
     L("**Folga livre** protege o vizinho; **folga total** protege o projeto. Gastar folga total numa tarefa tira folga de todas as que vêm depois no mesmo caminho: avise quem vem depois.",
       "**Free float** protects the neighbour; **total float** protects the project. Spending total float on one task takes float from every later task on the same path: tell whoever comes next."),
     [L("Quem começa logo depois dos Cabos?", "Who starts right after the Cables?"),
      L("Folga livre zero quer dizer que o sucessor começa assim que a tarefa termina.", "Zero free float means the successor starts as soon as the task finishes.")])],
  escolha(L("Na mudança de uma biblioteca, a caminhonete das estantes atrasa 3 dias. O transporte das estantes tinha folga total de 5 dias e folga livre de 1 dia. O que acontece?", "In a library move, the shelving van is 3 days late. Shelf transport had 5 days of total float and 1 day of free float. What happens?"),
     [(L("A data da reinauguração atrasa 2 dias, que é a diferença entre o atraso e a folga livre da tarefa", "The reopening date slips 2 days, the difference between the delay and the task's free float"), False,
       L("A folga livre protege só o sucessor imediato. Quem protege a data final é a folga total, que é de 5.", "Free float only protects the immediate successor. Total float protects the end date, and it's 5.")),
      (L("A reinauguração não muda, mas a montagem das estantes começa 2 dias mais tarde e precisa ser avisada", "The reopening doesn't move, but shelf assembly starts 2 days later and needs to be told"), True,
       L("Isso: 3 dias cabem nos 5 de folga total, mas passam 2 do que a folga livre protegia. O sucessor sente.", "Right: 3 days fit within the 5 of total float, but exceed free float by 2. The successor feels it.")),
      (L("Nada muda para ninguém, porque o atraso de 3 dias é menor que a folga total de 5 dias da tarefa", "Nothing changes for anyone, because the 3-day delay is less than the task's 5 days of total float"), False,
       L("A data final fica, mas a montagem precisa ser reprogramada: a folga livre era só 1.", "The end date holds, but assembly must be rescheduled: free float was only 1."))],
     L("Atraso ≤ folga livre: ninguém sente. Entre a livre e a total: o sucessor sente, o projeto não. Acima da total: o projeto atrasa.",
       "Delay ≤ free float: nobody feels it. Between free and total: the successor feels it, the project doesn't. Above total: the project slips."),
     [L("Compare o atraso com cada uma das duas folgas.", "Compare the delay with each of the two floats."),
      L("Qual folga protege o vizinho e qual protege a data final?", "Which float protects the neighbour and which protects the end date?")]),
  L("O **caminho crítico** é o de folga total mínima, e ele **muda** quando as durações mudam: recalcule a cada notícia, procure tempo de graça nas setas arbitrárias e só então pense em gastar.",
    "The **critical path** is the one with minimum total float, and it **moves** when durations change: recalculate with every piece of news, look for free time in discretionary arrows and only then think about spending."),
  [escolha(L("Por que pagar hora extra numa tarefa fora do caminho crítico não adianta o fim do projeto?", "Why doesn't paying overtime on a task off the critical path bring the project end forward?"),
     [(L("Porque o fim é definido pelo caminho sem folga; encurtar uma tarefa que já tem folga só aumenta essa folga", "Because the end is set by the path with no float; shortening a task that already has float just adds to that float"), True,
       L("Isso: a tarefa folgada termina antes e fica esperando do mesmo jeito. O dinheiro vira folga, não prazo.", "Right: the slack task finishes earlier and waits just the same. The money turns into float, not time.")),
      (L("Porque hora extra sempre gera retrabalho, e o retrabalho acaba consumindo todo o tempo que seria ganho", "Because overtime always causes rework, and the rework ends up eating all the time that would be gained"), False,
       L("Hora extra pode gerar retrabalho, mas o motivo aqui é outro: a tarefa simplesmente não manda no fim.", "Overtime can cause rework, but the reason here is different: the task simply doesn't drive the end.")),
      (L("Porque tarefas fora do caminho crítico não podem ser aceleradas por regra de contrato com as empreiteiras", "Because tasks off the critical path can't be sped up under the contractors' terms"), False,
       L("Não há regra assim: dá para acelerar, só não serve para nada enquanto a tarefa tiver folga.", "There's no such rule: you can speed them up, it just achieves nothing while the task has float."))],
     L("Só encurta o projeto quem está no caminho crítico. E, ao encurtá-lo, confira se outro caminho virou crítico.",
       "Only the critical path shortens the project. And when you shorten it, check whether another path became critical."),
     [L("Quem define o dia do fim?", "Who sets the end day?"),
      L("O que acontece com uma tarefa folgada que termina mais cedo?", "What happens to a slack task that finishes earlier?")])],
  resumo=L("As vigas atrasaram 7 dias e o Davi quer hora extra nas estacas; a Otter recalcula o caminho crítico e acha tempo de graça.", "The beams slipped 7 days and Davi wants overtime on the piles; Otter recalculates the critical path and finds free time.")))

M.append(missao("m03c", 3, L("O guindaste atrasou", "The crane is late"), "iara",
  L("Dia 15 da obra. A empresa do guindaste avisou que a máquina das estacas chega com 6 dias de atraso: a cravação passa de 15 para 21 dias, e o fim, do dia 50 para o 56. O contrato com a Prefeitura cobra multa de R$ 5.000 por dia depois do dia 50, e cada dia a mais de canteiro custa R$ 2.000 de custo indireto (vigilância, aluguel de contêineres, energia, encarregado). Davi já ligou para todas as turmas pedindo hora extra “em tudo”. A Mestra Iara reuniu a equipe no Canteiro do Cais 3: “cada real gasto precisa salvar mais do que custa. Quero a conta, quero o caminho crítico, e quero que me digam o que vocês não conseguem garantir”.",
    "Day 15 of the works. The crane company said the pile machine will arrive 6 days late: driving goes from 15 to 21 days, and the end from day 50 to 56. The contract with City Hall charges a R$ 5,000 penalty per day after day 50, and each extra day on site costs R$ 2,000 in indirect costs (security, container hire, power, foreman). Davi has already called every crew asking for overtime “on everything”. Captain Iara gathered the team at the Pier 3 site: “every real spent has to save more than it costs. I want the numbers, I want the critical path, and I want you to tell me what you can't guarantee”."),
  L("Recuperar prazo tem nome geral: **compressão de cronograma**. São duas técnicas e duas saídas honestas.\n"
    "- **Compressão** (*crashing*): pôr mais recurso numa tarefa **crítica** (turno extra, segundo equipamento). Custa dinheiro. Compare o **custo por dia** com o que **um dia de atraso** custa: multa + custo indireto. Comprima do mais barato para o mais caro, um dia de cada vez, e **recalcule o caminho crítico** a cada passo: ele pode mudar, e comprimir tarefa que ganhou folga é dinheiro jogado fora. Toda tarefa tem um limite: depois de certo ponto, mais gente atrapalha.\n"
    "- **Paralelismo** (*fast tracking*): sobrepor tarefas que eram em sequência (TI vira II com defasagem). Custa pouco em dinheiro, mas compra **risco**: retrabalho, se a tarefa de cima mudar depois que a de baixo começou. Avalie pelo **valor esperado** (probabilidade × custo, incluindo o tempo perdido) e pelo **pior caso**.\n"
    "- **Corte de escopo**: entregar menos, só com aprovação do patrocinador e **registro formal** da mudança na linha de base. Nunca o que afeta segurança ou um critério de aceite obrigatório.\n"
    "- **Aceitar o atraso**: quando recuperar o próximo dia custa mais do que pagar por ele, aceitar e comunicar cedo é a decisão certa. Nem todo atraso compensa recuperar.\n"
    "O **custo indireto** é o que corre todo dia enquanto o projeto existe, mesmo sem multa: por isso um dia ganho vale mais do que parece. E o **custo direto** de cada compressão sobe à medida que se espreme a tarefa: os primeiros dias costumam ser os mais baratos.\n"
    "Por fim, a pergunta da Mestra Iara não é retórica: todo plano de recuperação tem uma **limitação** que precisa ser dita em voz alta, antes de virar surpresa.",
    "Recovering time has a general name: **schedule compression**. There are two techniques and two honest ways out.\n"
    "- **Crashing**: adding resources to a **critical** task (extra shift, a second machine). It costs money. Compare the **cost per day** with what **one day of delay** costs: penalty + indirect cost. Crash from cheapest to dearest, one day at a time, and **recalculate the critical path** at each step: it can move, and crashing a task that has gained float is money thrown away. Every task has a limit: past a certain point, more people get in the way.\n"
    "- **Fast tracking**: overlapping tasks that were in sequence (FS becomes SS with a lag). It costs little money, but buys **risk**: rework, if the upstream task changes after the downstream one has started. Assess it by **expected value** (probability × cost, including lost time) and by the **worst case**.\n"
    "- **Scope cut**: delivering less, only with the sponsor's approval and a **formal record** of the change in the baseline. Never anything affecting safety or a mandatory acceptance criterion.\n"
    "- **Accepting the delay**: when recovering the next day costs more than paying for it, accepting and communicating early is the right call. Not every delay is worth recovering.\n"
    "**Indirect cost** is what runs every day the project exists, even without a penalty: that's why a day gained is worth more than it seems. And the **direct cost** of each compression rises as you squeeze the task: the first days are usually the cheapest.\n"
    "Finally, Captain Iara's question isn't rhetorical: every recovery plan has a **limitation** that must be said out loud before it becomes a surprise."),
  [termo(L("Compressão (crashing)", "Crashing"), L("Acrescentar recurso a uma tarefa crítica para encurtá-la, pagando por dia ganho.", "Adding resources to a critical task to shorten it, paying per day gained.")),
   termo(L("Paralelismo (fast tracking)", "Fast tracking"), L("Sobrepor tarefas que eram em sequência; ganha tempo em troca de risco de retrabalho.", "Overlapping tasks that were in sequence; gains time in exchange for rework risk.")),
   termo(L("Custo indireto", "Indirect cost"), L("Custo que corre por dia de projeto (canteiro, vigilância, supervisão), independente do trabalho feito.", "Cost that runs per project day (site, security, supervision), regardless of work done.")),
   termo(L("Valor esperado", "Expected value"), L("Média ponderada pelas probabilidades: soma de probabilidade × resultado de cada cenário.", "Probability-weighted average: the sum of probability × outcome for each scenario."))],
  [classificar(L("A lista de “acelerações” do Davi chegou. Com um dia de atraso custando R$ 7.000, classifique cada uma.", "Davi's list of “speed-ups” arrived. With a day of delay costing R$ 7,000, classify each one."),
     [("sim", L("Compensa (crítica e mais barata que um dia de atraso)", "Worth it (critical and cheaper than a day of delay)")),
      ("caro", L("Não compensa (crítica, mas mais cara que um dia de atraso)", "Not worth it (critical, but dearer than a day of delay)")),
      ("inutil", L("Não adianta (fora do caminho crítico)", "Pointless (off the critical path)"))],
     [(L("Segundo turno na cravação das estacas: até 3 dias, R$ 3.000 por dia", "Second shift on pile driving: up to 3 days, R$ 3,000 per day"), "sim"),
      (L("Turma extra no pavimento: até 2 dias, R$ 4.000 por dia", "Extra crew on paving: up to 2 days, R$ 4,000 per day"), "sim"),
      (L("Segundo guindaste na montagem das vigas: até 3 dias, R$ 8.000 por dia", "Second crane on beam assembly: up to 3 days, R$ 8,000 per day"), "caro"),
      (L("Hora extra na rede elétrica: até 3 dias, R$ 1.500 por dia", "Overtime on the power network: up to 3 days, R$ 1,500 per day"), "inutil"),
      (L("Frete expresso das vigas do Estaleiro: 4 dias a menos por R$ 12.000", "Express freight for the Shipyard beams: 4 days less for R$ 12,000"), "inutil")],
     L("Com a cravação em 21 dias, o caminho crítico é A, B, C, E, G, H. A elétrica tem 29 dias de folga e as vigas, 11: acelerá-las só aumenta folga, por mais barato que pareça (a elétrica é a mais barata da lista e a mais inútil). Entre as críticas, estacas (R$ 3.000) e pavimento (R$ 4.000) custam menos que os R$ 7.000 de um dia de atraso; a montagem (R$ 8.000) custa mais e perde dinheiro.",
       "With driving at 21 days, the critical path is A, B, C, E, G, H. Electrics have 29 days of float and the beams 11: speeding them up only adds float, however cheap it looks (electrics are the cheapest item and the most pointless). Among the critical ones, piles (R$ 3,000) and paving (R$ 4,000) cost less than the R$ 7,000 of a day of delay; assembly (R$ 8,000) costs more and loses money."),
     [L("Primeiro pergunte se a tarefa está no caminho crítico; só depois olhe o preço.", "First ask whether the task is on the critical path; only then look at the price."),
      L("Um dia de atraso custa multa + indireto.", "A day of delay costs penalty + indirect.")]),
   numero(L("Davi propõe paralelizar: começar o pavimento 5 dias depois do início da montagem (II +5), sem custo direto, ganhando 5 dias (fim no 51). Mas há 40% de chance de retrabalho: R$ 30.000 e mais 4 dias de obra (fim no 55). Um dia além do 50 custa R$ 7.000. Qual é o custo esperado dessa opção, somando atraso e retrabalho? Responda em reais.", "Davi proposes fast tracking: start paving 5 days after assembly starts (SS +5), at no direct cost, gaining 5 days (end on 51). But there's a 40% chance of rework: R$ 30,000 plus 4 more days of works (end on 55). A day past 50 costs R$ 7,000. What's the expected cost of this option, adding delay and rework? Answer in reais."),
     30200, L("Se der certo (60%): 1 dia de atraso = R$ 7.000. Se der retrabalho (40%): R$ 30.000 + 5 dias de atraso × 7.000 = R$ 65.000. Valor esperado = 0,6 × 7.000 + 0,4 × 65.000 = 4.200 + 26.000 = **R$ 30.200**. A compressão de estacas e pavimento custa R$ 17.000 + 1 dia de atraso (R$ 7.000) = R$ 24.000, **com certeza**. O paralelismo “de graça” sai mais caro na média e, no pior caso, custa R$ 65.000. Não fazer nada custa R$ 42.000.",
       "If it works (60%): 1 day late = R$ 7,000. If there's rework (40%): R$ 30,000 + 5 days late × 7,000 = R$ 65,000. Expected value = 0.6 × 7,000 + 0.4 × 65,000 = 4,200 + 26,000 = **R$ 30,200**. Crashing piles and paving costs R$ 17,000 + 1 day late (R$ 7,000) = R$ 24,000, **for certain**. The “free” fast track is dearer on average and, in the worst case, costs R$ 65,000. Doing nothing costs R$ 42,000."),
     [L("Monte os dois cenários com o custo total de cada um (atraso + retrabalho).", "Build both scenarios with each one's total cost (delay + rework)."),
      L("No cenário ruim, o fim vai para o dia 55.", "In the bad scenario, the end moves to day 55.")],
     unidade="R$", tolerancia=0.001),
   lab(L("Desafio: com as estacas em 21 dias, traga o fim o mais perto possível do dia 50 gastando só onde cada dia ganho vale mais do que custa", "Challenge: with piles at 21 days, bring the end as close to day 50 as possible, spending only where each day gained is worth more than it costs"),
     "rede",
     {"unidade": "dias", "prazo": 50, "multa_dia": 5000, "indireto_dia": 2000,
      "tarefas": tarefas_cais({"C": 21}, comprimir={"C": {"min": 18, "custoDia": 3000}, "G": {"min": 4, "custoDia": 4000}, "E": {"min": 7, "custoDia": 8000}}),
      "deps": deps_cais(),
      "opcoes": [{"id": "paralelo", "nome": L("Paralelizar: pavimento começa 5 dias após o início da montagem (II +5)", "Fast track: paving starts 5 days after assembly starts (SS +5)"),
                  "efeito": {"deps": [{"de": "E", "para": "G", "tipo": "II", "def": 5}]}, "custo": 0,
                  "risco": L("40% de chance de retrabalho: R$ 30.000 e mais 4 dias de obra.", "40% chance of rework: R$ 30,000 and 4 more days of works.")}]},
     [meta(L("Fim do projeto até o dia 51", "Project end by day 51"), ["fimAte", 51]),
      meta(L("Comprimir só tarefas que estavam no caminho crítico na hora da compressão", "Crash only tasks that were on the critical path at the time"), ["comprimiuSoCriticas"]),
      meta(L("Não comprimir a montagem: R$ 8.000 por dia para evitar R$ 7.000", "Don't crash assembly: R$ 8,000 a day to avoid R$ 7,000"), ["comprimiu", "E"], nao=True,
           alerta=L("cada dia de montagem comprimida custa R$ 8.000 e evita só R$ 7.000 de multa e indireto: a obra perde R$ 1.000 por dia ganho.", "each day of crashed assembly costs R$ 8,000 and avoids only R$ 7,000 of penalty and indirect cost: the project loses R$ 1,000 per day gained.")),
      meta(L("Não apostar o prazo no paralelismo arriscado", "Don't bet the deadline on the risky fast track"), ["opcao", "paralelo"], nao=True,
           alerta=L("o paralelismo parece de graça, mas o custo esperado é R$ 30.200 contra R$ 24.000 da compressão, e o pior caso chega a R$ 65.000.", "fast tracking looks free, but its expected cost is R$ 30,200 against R$ 24,000 for crashing, and the worst case reaches R$ 65,000.")),
      meta(L("Marcar o caminho crítico depois da recuperação", "Mark the critical path after the recovery"), ["marcouCriticas"])],
     [{"a": "comprimir", "id": "C", "dias": 3}, {"a": "comprimir", "id": "G", "dias": 2},
      {"a": "marcarCritica", "id": "A", "v": True}, {"a": "marcarCritica", "id": "B", "v": True}, {"a": "marcarCritica", "id": "C", "v": True},
      {"a": "marcarCritica", "id": "E", "v": True}, {"a": "marcarCritica", "id": "G", "v": True}, {"a": "marcarCritica", "id": "H", "v": True}],
     L("Estacas −3 dias (R$ 9.000) e pavimento −2 dias (R$ 8.000): **R$ 17.000** gastos para evitar **R$ 35.000** de multa e indireto. Fim no **dia 51**. Depois disso, o caminho continua A, B, C, E, G, H, e a única compressão que sobra é a montagem, a R$ 8.000 por dia, para evitar R$ 7.000: o último dia **não compensa**. Custo total da recuperação: 17.000 + 7.000 do dia que fica = R$ 24.000, contra R$ 42.000 de não fazer nada.",
       "Piles −3 days (R$ 9,000) and paving −2 days (R$ 8,000): **R$ 17,000** spent to avoid **R$ 35,000** of penalty and indirect cost. End on **day 51**. After that, the path is still A, B, C, E, G, H, and the only compression left is assembly, at R$ 8,000 a day, to avoid R$ 7,000: the last day **isn't worth it**. Total recovery cost: 17,000 + 7,000 for the day that remains = R$ 24,000, against R$ 42,000 for doing nothing."),
     [L("Compare o preço de cada dia comprimido com R$ 7.000, do mais barato para o mais caro.", "Compare each crashed day's price with R$ 7,000, cheapest first."),
      L("Quando a próxima compressão custar mais do que evita, pare.", "When the next compression costs more than it avoids, stop.")],
     permite=["comprimir", "descomprimir", "aplicarOpcao", "desfazerOpcao", "marcarCritica"], mostrar=["folgas", "custos"]),
   escolha(L("A Mestra Iara aceita o plano, mas pergunta: “e o dia 51? Qual é a limitação que vocês precisam me dizer?”. Qual resposta mostra domínio do problema?", "Captain Iara accepts the plan, but asks: “and day 51? What's the limitation you need to tell me?”. Which answer shows command of the problem?"),
     [(L("“Comprimimos também a montagem em 1 dia e fechamos no dia 50, custe o que custar: o contrato é o contrato, e prazo não se negocia”", "“We also crash assembly by 1 day and finish on day 50, whatever it costs: a contract is a contract, and deadlines aren't negotiable”"), False,
       L("Gastar R$ 8.000 para evitar R$ 7.000 é perder dinheiro por orgulho. O contrato prevê a multa justamente como preço do atraso.", "Spending R$ 8,000 to avoid R$ 7,000 is losing money out of pride. The contract sets the penalty precisely as the price of delay.")),
      (L("“Não garantimos o dia 50: o último dia custa mais do que evita. Ou aceitamos 1 dia (R$ 7.000), ou a senhora aprova um corte registrado”", "“We can't guarantee day 50: the last day costs more than it saves. Either we accept 1 day (R$ 7,000), or you approve a recorded scope cut”"), True,
       L("Isso: diz a limitação, mostra a conta e devolve ao patrocinador a decisão que é dele. Corte sem registro, nunca.", "Right: it states the limitation, shows the numbers and hands the sponsor the decision that's theirs. A cut without a record, never.")),
      (L("“Pedimos à Turma do Concreto para encurtar o comissionamento em 1 dia, sem avisar a Prefeitura; com sorte, ninguém vai notar a diferença”", "“We quietly ask the Concrete Crew to cut commissioning by 1 day, without telling City Hall; with any luck, nobody will ever notice the difference”"), False,
       L("Comissionamento inclui a prova de carga, que é critério de aceite e de segurança. Corte calado é a pior saída possível.", "Commissioning includes the load test, an acceptance and safety criterion. A silent cut is the worst possible way out."))],
     L("Saber **onde parar** é parte da solução. Quando o próximo dia custa mais do que vale, a resposta honesta é aceitar o atraso ou propor um corte **formal**, e dizer isso antes que vire surpresa.",
       "Knowing **where to stop** is part of the solution. When the next day costs more than it's worth, the honest answer is to accept the delay or propose a **formal** cut, and to say so before it becomes a surprise."),
     [L("Quanto custa o último dia, e quanto ele evita?", "How much does the last day cost, and how much does it avoid?"),
      L("Quem decide corte de escopo?", "Who decides a scope cut?")])],
  escolha(L("Um festival de música está 3 dias atrasado na montagem do palco, que é crítica. Cada dia de atraso custa R$ 3.000. Acelerar a montagem custa R$ 2.000 pelo primeiro dia, R$ 2.500 pelo segundo e R$ 3.500 pelo terceiro. Qual plano custa menos no total?", "A music festival is 3 days behind on stage assembly, which is critical. Each day of delay costs R$ 3,000. Speeding up assembly costs R$ 2,000 for the first day, R$ 2,500 for the second and R$ 3,500 for the third. Which plan costs least in total?"),
     [(L("Acelerar os 3 dias e cumprir a data, gastando R$ 8.000, porque atrasar um festival sempre custa mais do que parece", "Speed up all 3 days and keep the date, spending R$ 8,000, because delaying a festival always costs more than it seems"), False,
       L("2.000 + 2.500 + 3.500 = R$ 8.000, mais do que os R$ 7.500 do plano de 2 dias. O terceiro dia custa R$ 3.500 para evitar R$ 3.000.", "2,000 + 2,500 + 3,500 = R$ 8,000, more than the R$ 7,500 of the 2-day plan. The third day costs R$ 3,500 to avoid R$ 3,000.")),
      (L("Acelerar 2 dias (R$ 4.500) e aceitar 1 dia de atraso (R$ 3.000): R$ 7.500 no total", "Speed up 2 days (R$ 4,500) and accept 1 day of delay (R$ 3,000): R$ 7,500 in total"), True,
       L("Isso: cada dia é comprado só enquanto custa menos que R$ 3.000. O terceiro não compensa.", "Right: each day is bought only while it costs less than R$ 3,000. The third isn't worth it.")),
      (L("Não acelerar nada e aceitar os 3 dias, R$ 9.000, porque qualquer aceleração traz risco de acidente no palco", "Speed up nothing and accept the 3 days, R$ 9,000, because any speed-up brings a risk of accidents on stage"), False,
       L("Risco de segurança importa, mas o enunciado não o indica; pela conta, dois dias valem a pena.", "Safety risk matters, but nothing here signals it; by the numbers, two days are worth it."))],
     L("Compre dias **enquanto** o custo marginal for menor que o custo de um dia de atraso, do mais barato para o mais caro. O resto, aceite e comunique.",
       "Buy days **while** the marginal cost is below the cost of one day of delay, cheapest first. Accept and communicate the rest."),
     [L("Compare cada dia, um por um, com R$ 3.000.", "Compare each day, one by one, with R$ 3,000."),
      L("Some o custo das acelerações com o dos dias de atraso que sobram.", "Add the speed-up cost to the cost of the remaining days of delay.")]),
  L("Comprima **só o caminho crítico**, do mais barato para o mais caro, **enquanto** o dia custar menos que multa + indireto; paralelismo se avalia pelo valor esperado e pelo pior caso; o que não compensa, **aceite ou corte com registro**, e diga a limitação.",
    "Crash **only the critical path**, cheapest first, **while** a day costs less than penalty + indirect; judge fast tracking by expected value and worst case; what isn't worth it, **accept or cut with a record**, and state the limitation."),
  [escolha(L("Depois de comprimir as estacas em 3 dias, o que é obrigatório fazer antes da próxima compressão?", "After crashing the piles by 3 days, what must be done before the next compression?"),
     [(L("Recalcular o caminho crítico, porque ele pode ter mudado e a próxima tarefa pode ter ganhado folga", "Recalculate the critical path, because it may have moved and the next task may have gained float"), True,
       L("Isso: cada compressão muda a rede. Comprimir sem recalcular é como pagar por folga.", "Right: every compression changes the network. Crashing without recalculating is like paying for float.")),
      (L("Comprimir as outras tarefas na mesma proporção, para manter o cronograma equilibrado entre as turmas", "Crash the other tasks in the same proportion, to keep the schedule balanced across crews"), False,
       L("Equilíbrio entre turmas não é critério: só importa a tarefa crítica mais barata no momento.", "Balance across crews isn't a criterion: only the cheapest critical task at that moment matters.")),
      (L("Pedir ao patrocinador nova aprovação do termo de abertura, já que o cronograma foi alterado", "Ask the sponsor to re-approve the charter, since the schedule was changed"), False,
       L("O termo não muda por uma compressão dentro do objetivo. A linha de base do custo e do prazo é que é atualizada, se aprovada.", "The charter doesn't change for a compression within the objective. The cost and schedule baselines are updated, if approved."))],
     L("Uma compressão de cada vez, recalculando o caminho crítico entre elas.", "One compression at a time, recalculating the critical path in between."),
     [L("A rede é a mesma depois da compressão?", "Is the network the same after the compression?"),
      L("Tarefa que ganhou folga ainda merece dinheiro?", "Does a task that gained float still deserve money?")]),
   escolha(L("Por que o paralelismo “sem custo direto” pode ser a opção mais cara?", "Why can fast tracking “at no direct cost” be the most expensive option?"),
     [(L("Porque o fornecedor sempre cobra uma taxa escondida quando duas turmas trabalham no mesmo trecho ao mesmo tempo", "Because the supplier always charges a hidden fee when two crews work on the same stretch at once"), False,
       L("Não há taxa escondida no caso. O custo vem do risco de retrabalho, não de uma cobrança.", "There's no hidden fee here. The cost comes from rework risk, not a charge.")),
      (L("Porque troca dinheiro por risco: o retrabalho provável, com custo e dias perdidos, pode superar o preço da compressão", "Because it trades money for risk: likely rework, with cost and lost days, can exceed the price of crashing"), True,
       L("Isso: no Cais 3, R$ 30.200 esperados contra R$ 24.000 certos, e um pior caso de R$ 65.000.", "Right: on Pier 3, R$ 30,200 expected against R$ 24,000 certain, and a worst case of R$ 65,000.")),
      (L("Porque paralelizar tarefas obriga a parar o caminho crítico inteiro até que as duas turmas terminem juntas", "Because overlapping tasks forces the whole critical path to stop until both crews finish together"), False,
       L("Paralelizar não para nada; ao contrário, sobrepõe. O problema é o que acontece se a tarefa de cima mudar.", "Fast tracking stops nothing; it overlaps. The problem is what happens if the upstream task changes."))],
     L("Paralelismo compra tempo com **risco**. Avalie pelo valor esperado e pelo pior caso, não pelo custo direto.", "Fast tracking buys time with **risk**. Judge it by expected value and worst case, not by direct cost."),
     [L("O que acontece se a montagem mudar com o pavimento já começado?", "What happens if assembly changes once paving has started?"),
      L("Lembre do valor esperado que você calculou.", "Remember the expected value you calculated.")])],
  resumo=L("Desafio do ato: o guindaste atrasou 6 dias e a Mestra Iara quer a conta, o caminho crítico e a limitação dita em voz alta.", "Act challenge: the crane is 6 days late and Captain Iara wants the numbers, the critical path and the limitation said out loud."),
  desafio=True))
