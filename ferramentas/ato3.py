"""Ato 3 · Investigar: mundos 7 (Process), 8 (Lean) e 9 (Quality). Operação do Balcão de cargas e passageiros do terminal."""
from conteudo import *

M = []

def _sem(n):
    """Rótulos neutros (1, 2, 3...) para semanas ou dias; o enunciado diz qual é a unidade."""
    return [str(i) for i in range(1, n + 1)]

def _tab_vsm():
    return tabela([L("Etapa", "Step"), L("Toque (min)", "Touch (min)"), L("Espera antes (min)", "Wait before (min)"), L("Tipo", "Type"), L("%C&A na saída", "%C&A at output")],
      [[L("Receber pedido no portal", "Receive portal order"), "2", "30", L("necessária", "necessary"), "80%"],
       [L("Redigitar no sistema", "Re-key into the system"), "5", "20", L("desperdício", "waste"), "95%"],
       [L("Conferir documentos", "Check documents"), "6", "40", L("necessária", "necessary"), "95%"],
       [L("Pesar e etiquetar a carga", "Weigh and label the cargo"), "8", "60", L("valor", "value"), "98%"],
       [L("Emitir conhecimento de embarque", "Issue bill of lading"), "4", "25", L("valor", "value"), "97%"],
       [L("Liberar ao barco", "Release to the boat"), "3", "15", L("valor", "value"), "100%"]],
      L("Medição de uma semana, médias por pedido.", "One week of measurement, averages per order."))

# ======================= Mundo 7 · Process =======================
M.append(missao("m07a", 7, L("O mapa do balcão", "Mapping the counter"), "otter",
  L("Primeiro dia no Terminal de passageiros. O balcão libera cerca de 140 cargas por dia e ninguém sabe dizer quanto tempo uma liberação leva de verdade. O Davi trouxe um mapa de 38 caixas em fila única, sem nenhuma decisão, com a transportadora desenhada como se fosse um setor do porto. A Otter dobra o mapa ao meio: “antes de desenhar, vamos combinar onde o processo começa, onde termina e quem recebe o resultado”.",
    "First day at the Passenger terminal. The counter releases about 140 cargo loads a day and nobody can say how long a release really takes. Davi brought a map of 38 boxes in a single line, with no decisions at all, and the haulier drawn as if it were a department of the port. Otter folds the map in half: “before we draw, let's agree where the process starts, where it ends and who receives the result”."),
  L("Mapear um processo começa por **delimitar**, não por desenhar caixas. O **SIPOC** cabe numa folha: **fornecedores** (S), **entradas** (I), o **processo** em 5 a 7 passos grandes (P), **saídas** (O) e **clientes** (C). Ele fixa o primeiro e o último passo e evita o mapa de 38 caixas: o **nível de detalhe** certo mostra decisões, esperas e passagens entre áreas, não cada clique.\n"
    "Depois vem o **BPMN 2.0**, a notação padrão de processos:\n"
    "- **Eventos** (círculos): de **início**, **intermediário** (esperar uma mensagem, um prazo) e de **fim**.\n"
    "- **Tarefas** (retângulos arredondados): trabalho feito por uma pessoa ou por um sistema.\n"
    "- **Gateways** (losangos): o **exclusivo** (X) escolhe um único caminho por uma condição (“documentação completa?”); o **paralelo** (+) abre todos os caminhos ao mesmo tempo e, na junção, **espera todos chegarem**.\n"
    "- **Piscina**: um participante, em geral uma organização (o porto, a transportadora). **Raia**: um papel ou área dentro da piscina (balcão, balança, financeiro).\n"
    "- **Fluxo de sequência** (seta cheia): a ordem do trabalho **dentro** de uma piscina; nunca cruza a borda dela. **Fluxo de mensagem** (seta tracejada): comunicação **entre** piscinas. O porto não manda na sequência de trabalho da transportadora: só troca mensagens com ela.\n"
    "Um detalhe que derruba profissional: ramos abertos por um gateway paralelo se fecham com outro **paralelo**. Fechados por um exclusivo, cada ramo passa sozinho e a tarefa seguinte acontece **duas vezes**, ou antes da hora.\n"
    "Desenhe primeiro o **como é**, observado no lugar e com os desvios reais, e só depois o **como será**. O mapa ideal desenhado na sala de reunião esconde justamente as esperas que você quer achar.",
    "Mapping a process starts with **scoping**, not drawing boxes. A **SIPOC** fits on one sheet: **suppliers**, **inputs**, the **process** in 5 to 7 big steps, **outputs** and **customers**. It pins the first and last step and prevents the 38-box map: the right **level of detail** shows decisions, waits and handoffs between areas, not every click.\n"
    "Then comes **BPMN 2.0**, the standard process notation:\n"
    "- **Events** (circles): **start**, **intermediate** (waiting for a message, a deadline) and **end**.\n"
    "- **Tasks** (rounded rectangles): work done by a person or a system.\n"
    "- **Gateways** (diamonds): the **exclusive** one (X) picks a single path by a condition (“documents complete?”); the **parallel** one (+) opens every path at once and, at the join, **waits for all of them to arrive**.\n"
    "- **Pool**: a participant, usually an organisation (the port, the haulier). **Lane**: a role or area inside the pool (counter, weighbridge, finance).\n"
    "- **Sequence flow** (solid arrow): the order of work **inside** a pool; it never crosses the pool's border. **Message flow** (dashed arrow): communication **between** pools. The port doesn't run the haulier's sequence of work: it only exchanges messages with it.\n"
    "A detail that trips up professionals: branches opened by a parallel gateway are closed by another **parallel** one. Closed by an exclusive one, each branch passes through on its own and the next task happens **twice**, or too early.\n"
    "Draw the **as-is** first, observed on site with the real deviations, and only then the **to-be**. The ideal map drawn in a meeting room hides exactly the waits you want to find."),
  [termo(L("SIPOC", "SIPOC"), L("Fornecedores, entradas, processo, saídas e clientes numa folha: delimita o processo antes de mapear.", "Suppliers, inputs, process, outputs and customers on one sheet: scopes the process before mapping.")),
   termo(L("Piscina e raia", "Pool and lane"), L("Piscina é um participante (uma organização); raia é um papel ou área dentro dele.", "A pool is a participant (an organisation); a lane is a role or area inside it.")),
   termo(L("Fluxo de sequência x fluxo de mensagem", "Sequence flow vs message flow"), L("Sequência ordena o trabalho dentro de uma piscina; mensagem liga piscinas diferentes.", "Sequence orders the work inside one pool; message links different pools.")),
   termo(L("Gateway exclusivo x paralelo", "Exclusive vs parallel gateway"), L("O exclusivo escolhe um caminho por condição; o paralelo abre todos e, na junção, espera todos.", "The exclusive one picks one path by condition; the parallel one opens all and, at the join, waits for all."))],
  [classificar(L("Antes do BPMN, a Otter pede o SIPOC da liberação de cargas. Onde entra cada item?", "Before the BPMN, Otter asks for the SIPOC of cargo release. Where does each item go?"),
     [("s", L("Fornecedor (S)", "Supplier (S)")), ("i", L("Entrada (I)", "Input (I)")), ("o", L("Saída (O)", "Output (O)")), ("c", L("Cliente (C)", "Customer (C)"))],
     [(L("Transportadora que envia o pedido pelo portal", "Haulier that sends the order through the portal"), "s"),
      (L("Nota fiscal e manifesto da carga", "Invoice and cargo manifest"), "i"),
      (L("Prefeitura de Luma, que publica a tabela de tarifas", "Luma City Hall, which publishes the tariff table"), "s"),
      (L("Tabela de tarifas vigente", "Current tariff table"), "i"),
      (L("Conhecimento de embarque emitido e carga liberada", "Bill of lading issued and cargo released"), "o"),
      (L("Comandante do barco que embarca a carga", "Skipper of the boat that loads the cargo"), "c"),
      (L("Dono da carga, que paga a tarifa e espera a entrega", "Cargo owner, who pays the tariff and awaits delivery"), "c")],
     L("Fornecedores e clientes são **quem**: organizações e pessoas nas pontas. Entradas e saídas são **o quê**: documentos, dados, a carga liberada. A Prefeitura fornece a tabela; a tabela é a entrada. Na vida real, a mesma transportadora costuma aparecer nas duas pontas (manda o pedido e recebe a liberação), e no SIPOC ela entra nas duas colunas. O SIPOC também fixa o primeiro passo (pedido recebido) e o último (carga liberada): tudo fora disso não entra no mapa.",
       "Suppliers and customers are **who**: organisations and people at the ends. Inputs and outputs are **what**: documents, data, the released cargo. City Hall supplies the table; the table is the input. In real life the same haulier often shows up at both ends (sends the order and receives the release), and in the SIPOC it goes in both columns. The SIPOC also pins the first step (order received) and the last (cargo released): anything outside that stays off the map."),
     [L("Pessoas e organizações ficam nas pontas; documentos e coisas ficam no meio.", "People and organisations sit at the ends; documents and things sit in the middle."),
      L("Pergunte: isso chega antes de o processo começar ou sai depois que ele termina? E é alguém ou algo?", "Ask: does this arrive before the process starts or leave after it ends? And is it someone or something?")]),
   escolha(L("No mapa do Davi, a transportadora é uma raia dentro da piscina do porto, e uma seta cheia vai de “Enviar documentos” (transportadora) direto para “Conferir documentos” (balcão). O que corrigir?", "On Davi's map, the haulier is a lane inside the port's pool, and a solid arrow goes from “Send documents” (haulier) straight to “Check documents” (counter). What needs fixing?"),
     [(L("Dar à transportadora uma piscina própria, ligada ao porto por fluxo de mensagem, pois o porto não controla a sequência dela", "Give the haulier its own pool, linked to the port by message flow, since the port doesn't control its sequence"), True,
       L("Isso: organizações diferentes são piscinas diferentes, e entre elas só passa mensagem. Na piscina do porto, a chegada do pedido vira um evento de início de mensagem.", "Right: different organisations are different pools, and only messages pass between them. In the port's pool, the order's arrival becomes a message start event.")),
      (L("Manter a raia e só trocar a seta cheia por tracejada, já que o fluxo de mensagem também serve para ligar raias da mesma piscina", "Keep the lane and just swap the solid arrow for a dashed one, since message flow also links lanes of the same pool"), False,
       L("Entre raias da mesma piscina usa-se fluxo de sequência: o trabalho é do mesmo participante. Mensagem é para quem está fora.", "Between lanes of the same pool you use sequence flow: the work belongs to the same participant. Messages are for outsiders.")),
      (L("Manter tudo e acrescentar um gateway exclusivo entre as duas tarefas, porque a transportadora pode mandar ou não os documentos", "Keep everything and add an exclusive gateway between the two tasks, because the haulier may or may not send the documents"), False,
       L("O gateway não conserta a notação: a seta cheia continua cruzando de uma organização para outra, como se o porto mandasse nela.", "The gateway doesn't fix the notation: the solid arrow still crosses from one organisation to another, as if the port ran it."))],
     L("A pergunta-chave é **quem controla a sequência**. Dentro do porto, o balcão passa trabalho para a balança por fluxo de sequência (mesma piscina, raias diferentes). A transportadora é outro participante: o porto só envia e recebe mensagens dela (pedido, pedido de complemento, aviso de liberação). Quando os detalhes internos dela não importam, a piscina pode ficar fechada (uma caixa vazia só com as mensagens).",
       "The key question is **who controls the sequence**. Inside the port, the counter hands work to the weighbridge by sequence flow (same pool, different lanes). The haulier is another participant: the port only sends and receives messages from it (order, request for missing documents, release notice). When its internal details don't matter, its pool can be collapsed (an empty box with just the messages)."),
     [L("A transportadora é uma área do porto ou outra organização?", "Is the haulier an area of the port or another organisation?"),
      L("Seta cheia não cruza a borda da piscina.", "A solid arrow doesn't cross a pool's border.")]),
   multipla(L("O pedido completo segue para dois ramos ao mesmo tempo: pesar a carga (balança) e emitir o boleto (financeiro). A carga só pode ser liberada com os dois prontos. Marque o que está certo no BPMN.", "A complete order goes down two branches at once: weigh the cargo (weighbridge) and issue the payment slip (finance). The cargo can only be released when both are done. Tick what is correct in BPMN."),
     [(L("Abrir os dois ramos com um gateway paralelo (+)", "Open both branches with a parallel gateway (+)"), True),
      (L("Fechar os ramos com outro gateway paralelo, que espera os dois chegarem antes de liberar", "Close the branches with another parallel gateway, which waits for both before releasing"), True),
      (L("Fechar com um gateway exclusivo (X) para simplificar: o primeiro ramo que terminar libera a carga", "Close with an exclusive gateway (X) to keep it simple: whichever branch finishes first releases the cargo"), False),
      (L("Se a conferência achar documento faltando, um gateway exclusivo desvia o pedido para “Pedir complemento”", "If the check finds a missing document, an exclusive gateway diverts the order to “Request missing documents”"), True),
      (L("Usar gateway paralelo na pergunta “documentação completa?”, já que existem duas respostas possíveis", "Use a parallel gateway for the question “documents complete?”, since there are two possible answers"), False)],
     L("Pergunta com condição (sim ou não) é **exclusivo**: só um caminho segue. Trabalho simultâneo é **paralelo**, e o que se abre em paralelo se fecha em paralelo. Com um exclusivo na junção, cada ramo chega sozinho e dispara “Liberar a carga”: a carga sai sem boleto ou é liberada duas vezes no sistema.",
       "A question with a condition (yes or no) is **exclusive**: only one path goes on. Simultaneous work is **parallel**, and what opens in parallel closes in parallel. With an exclusive gateway at the join, each branch arrives alone and triggers “Release cargo”: the cargo leaves without a slip, or is released twice in the system."),
     [L("Separe as perguntas com resposta (decisão) do trabalho que acontece ao mesmo tempo.", "Separate questions with an answer (decisions) from work that happens at the same time."),
      L("O que acontece na junção se ela não esperar o ramo mais lento?", "What happens at the join if it doesn't wait for the slower branch?")]),
   lab(L("Monte o “como é” da liberação na ordem real e ponha a pesagem e o boleto em paralelo, sem tirar a conferência", "Build the as-is release in its real order and put weighing and the payment slip in parallel, without removing the check"),
     "processo",
     {"unidade": "min",
      "piscinas": [{"id": "porto", "nome": L("Porto de Luma", "Port of Luma")}],
      "raias": [{"id": "balcao", "nome": L("Balcão", "Counter"), "piscina": "porto"},
                {"id": "balanca", "nome": L("Balança", "Weighbridge"), "piscina": "porto"},
                {"id": "financeiro", "nome": L("Financeiro", "Finance"), "piscina": "porto"}],
      "etapas": [
        {"id": "ini", "nome": L("Pedido chega pelo portal", "Order arrives via portal"), "raia": "balcao", "tipo": "evento_inicio", "tp": 0, "espera": 0},
        {"id": "conf", "nome": L("Conferir documentos", "Check documents"), "raia": "balcao", "tipo": "tarefa", "tp": 6, "espera": 10},
        {"id": "comp", "nome": L("Documentação completa?", "Documents complete?"), "raia": "balcao", "tipo": "gateway_exclusivo", "tp": 0, "espera": 0},
        {"id": "div", "nome": L("Divisão paralela", "Parallel split"), "raia": "balcao", "tipo": "gateway_paralelo", "tp": 0, "espera": 0},
        {"id": "pesar", "nome": L("Pesar a carga", "Weigh the cargo"), "raia": "balanca", "tipo": "tarefa", "tp": 8, "espera": 15},
        {"id": "boleto", "nome": L("Emitir boleto", "Issue payment slip"), "raia": "financeiro", "tipo": "tarefa", "tp": 4, "espera": 20},
        {"id": "jun", "nome": L("Junção paralela", "Parallel join"), "raia": "balcao", "tipo": "gateway_paralelo", "tp": 0, "espera": 0},
        {"id": "lib", "nome": L("Liberar a carga", "Release the cargo"), "raia": "balcao", "tipo": "tarefa", "tp": 3, "espera": 5},
        {"id": "fim", "nome": L("Carga liberada", "Cargo released"), "raia": "balcao", "tipo": "evento_fim", "tp": 0, "espera": 0}],
      "ordem": ["ini", "boleto", "conf", "pesar", "lib", "comp", "div", "jun", "fim"],
      "ordem_certa": ["ini", "conf", "comp", "div", "pesar", "boleto", "jun", "lib", "fim"],
      "pode_remover": ["conf"],
      "pode_paralelo": [["pesar", "boleto"]]},
     [meta(L("Pôr as etapas na **ordem real**, com os dois gateways paralelos em volta dos ramos", "Put the steps in their **real order**, with both parallel gateways around the branches"), ["ordemCerta"]),
      meta(L("Tempo de atravessamento (lead time) de até **50 min** (hoje, em fila única, passa de 70)", "Lead time of at most **50 min** (today, in a single line, it's over 70)"), ["leadAte", 50]),
      meta(L("Não tirar a **conferência de documentos**", "Don't remove the **document check**"), ["removido", "conf"], nao=True,
           alerta=L("sem conferência, o pedido incompleto só aparece na balança ou no barco: o tempo ganho volta como retrabalho.", "without the check, an incomplete order only shows up at the weighbridge or on the boat: the time saved comes back as rework."))],
     [{"a": "ordenar", "ordem": ["ini", "conf", "comp", "div", "pesar", "boleto", "jun", "lib", "fim"]}, {"a": "paralelo", "x": "pesar", "b": "boleto"}],
     L("Em fila única, o tempo de atravessamento soma tudo: 16 (conferir) + 23 (pesar) + 24 (boleto) + 8 (liberar) = **71 min**. Com pesagem e boleto em paralelo, a junção espera o ramo mais lento: 16 + máx(23; 24) + 8 = **48 min**. Tirar a conferência daria 55 min e ainda não chegaria lá; e o pedido incompleto seguiria em frente. Repare que agora o ramo do boleto (24 min) é que manda: encurtar a pesagem não muda mais nada.",
       "In a single line, lead time adds everything: 16 (check) + 23 (weigh) + 24 (slip) + 8 (release) = **71 min**. With weighing and the slip in parallel, the join waits for the slower branch: 16 + max(23; 24) + 8 = **48 min**. Removing the check would give 55 min and still not get there; and the incomplete order would carry on. Notice that the slip branch (24 min) now rules: shortening weighing changes nothing any more."),
     [L("Primeiro a ordem: o que precisa acontecer antes de saber se a documentação está completa? Onde ficam os dois gateways paralelos?", "Order first: what must happen before you know whether the documents are complete? Where do the two parallel gateways go?"),
      L("Depois, ponha “Pesar a carga” e “Emitir boleto” em paralelo e olhe o tempo de atravessamento: a junção conta o maior dos dois ramos.", "Then put “Weigh the cargo” and “Issue payment slip” in parallel and watch the lead time: the join counts the longer of the two branches.")],
     apoio=L("Convenção do aparelho: entre os dois gateways paralelos, liste primeiro o ramo da balança e depois o do financeiro.", "Device convention: between the two parallel gateways, list the weighbridge branch first and then the finance branch."),
     permite=["ordenar", "paralelo", "remover", "restaurar"])],
  escolha(L("Na Clínica do Bairro, o médico só revê o paciente quando o exame de sangue (laboratório da própria clínica) e o raio X (feito por um centro de imagem de outra empresa) estiverem prontos. Como fica no BPMN?", "At the Neighbourhood Clinic, the doctor only sees the patient again once the blood test (the clinic's own lab) and the X-ray (done by an imaging centre run by another company) are both ready. How does it look in BPMN?"),
     [(L("Gateway exclusivo abre os dois exames, já que cada paciente faz um de cada vez; o centro de imagem entra como mais uma raia da clínica", "An exclusive gateway opens both tests, since each patient does one at a time; the imaging centre goes in as one more lane of the clinic"), False,
       L("Os exames acontecem ao mesmo tempo e os dois são obrigatórios: isso é paralelo. E outra empresa não é raia da clínica.", "The tests happen at the same time and both are required: that's parallel. And another company isn't a lane of the clinic.")),
      (L("Gateway paralelo abre e fecha os dois exames; o centro de imagem é outra piscina e conversa com a clínica por fluxo de mensagem", "A parallel gateway opens and closes both tests; the imaging centre is another pool and talks to the clinic by message flow"), True,
       L("Isso: paralelo na abertura e na junção, e o laudo chega como mensagem de outro participante (um evento intermediário de mensagem na clínica).", "Right: parallel at the split and the join, and the report arrives as a message from another participant (an intermediate message event at the clinic).")),
      (L("Gateway paralelo abre os exames e um exclusivo fecha, para o médico atender assim que o primeiro resultado chegar; tudo na mesma piscina", "A parallel gateway opens the tests and an exclusive one closes them, so the doctor sees the patient as soon as the first result arrives; all in one pool"), False,
       L("Fechar com exclusivo faz a consulta acontecer com um resultado só, ou duas vezes. E o centro de imagem não é da clínica.", "Closing with an exclusive makes the appointment happen with only one result, or twice. And the imaging centre isn't part of the clinic."))],
     L("Mesmo raciocínio do balcão: trabalho simultâneo e obrigatório pede **paralelo na abertura e na junção**; outra organização é **outra piscina**, ligada por **mensagens** (pedido de exame, laudo).",
       "Same reasoning as the counter: simultaneous, required work calls for **parallel at the split and the join**; another organisation is **another pool**, linked by **messages** (test request, report)."),
     [L("Os dois exames são obrigatórios? Acontecem ao mesmo tempo?", "Are both tests required? Do they happen at the same time?"),
      L("O centro de imagem segue a sequência da clínica ou a dele?", "Does the imaging centre follow the clinic's sequence or its own?")]),
  L("Delimite com **SIPOC** e desenhe o **como é** no nível das decisões e passagens. Outra organização é **piscina** (só troca **mensagem**); área interna é **raia**. O que se abre em **paralelo** se fecha em paralelo.", "Scope with a **SIPOC** and draw the **as-is** at the level of decisions and handoffs. Another organisation is a **pool** (it only exchanges **messages**); an internal area is a **lane**. What opens in **parallel** closes in parallel."),
  [escolha(L("O que faz um gateway paralelo usado como junção?", "What does a parallel gateway do when used as a join?"),
     [(L("Deixa passar o primeiro ramo que chegar e descarta os outros, para o processo andar mais rápido", "Lets the first branch to arrive through and discards the others, so the process moves faster"), False, L("Isso descreveria um comportamento de corrida, não a junção paralela.", "That would describe a race, not a parallel join.")),
      (L("Escolhe um dos ramos de acordo com uma condição escrita na seta de saída", "Picks one of the branches according to a condition written on the outgoing arrow"), False, L("Escolher por condição é papel do gateway exclusivo.", "Choosing by condition is the exclusive gateway's job.")),
      (L("Espera todos os ramos que foram abertos chegarem e só então segue em frente", "Waits for every branch that was opened to arrive, and only then moves on"), True, L("Isso: ele sincroniza os ramos.", "Right: it synchronises the branches."))],
     L("A junção paralela sincroniza: o processo só continua quando todos os ramos abertos terminaram. Por isso o tempo de atravessamento conta o ramo mais lento.", "The parallel join synchronises: the process only continues when every opened branch is done. That's why lead time counts the slowest branch."),
     [L("Pense na carga que precisa de pesagem e boleto.", "Think of the cargo that needs weighing and a slip."), L("Junção paralela sincroniza.", "A parallel join synchronises.")]),
   escolha(L("Por que fazer o SIPOC antes do diagrama BPMN?", "Why do a SIPOC before the BPMN diagram?"),
     [(L("Para fixar começo, fim, entradas, saídas e clientes antes de escolher o nível de detalhe", "To pin the start, end, inputs, outputs and customers before choosing the level of detail"), True, L("Isso: ele delimita o que entra no mapa.", "Right: it scopes what goes on the map.")),
      (L("Porque o SIPOC já substitui o BPMN e dispensa desenhar gateways, raias e eventos", "Because the SIPOC replaces BPMN and makes drawing gateways, lanes and events unnecessary"), False, L("O SIPOC não mostra decisões nem passagens: ele só delimita.", "The SIPOC shows no decisions or handoffs: it only scopes.")),
      (L("Para listar cada clique dos atendentes e cronometrar quanto tempo leva cada um", "To list every click the attendants make and time how long each one takes"), False, L("Esse nível de detalhe é o erro do mapa de 38 caixas.", "That level of detail is the 38-box map's mistake."))],
     L("SIPOC delimita; BPMN detalha decisões, esperas e passagens dentro desses limites.", "SIPOC scopes; BPMN details decisions, waits and handoffs within those limits."),
     [L("O que o SIPOC tem de começo e fim?", "What does the SIPOC say about start and end?"), L("Ele vem antes do nível de detalhe.", "It comes before the level of detail.")])],
  resumo=L("O mapa de 38 caixas vira SIPOC e BPMN: piscinas, raias, gateways e um processo que finalmente cabe na parede.", "The 38-box map becomes a SIPOC and BPMN: pools, lanes, gateways and a process that finally fits on the wall."),
  aparte=("davi", L("Desenhei o processo inteiro: 38 caixinhas, da hora em que a Rosa liga o computador até o café da tarde!", "I drew the whole process: 38 little boxes, from when Rosa switches on her computer to the afternoon coffee!"))))

M.append(missao("m07b", 7, L("28 minutos de trabalho, 190 de espera", "28 minutes of work, 190 of waiting"), "davi",
  L("O Davi cronometrou cada etapa e somou: 28 minutos de trabalho por pedido. Ele já ia prometer “liberação em 30 minutos” à Cooperativa de Pescadores. A Otter pediu outra coisa: carimbar a hora em que cada pedido entra e sai de cada etapa, durante uma semana. A média de ponta a ponta deu 218 minutos. Para onde foram os outros 190?",
    "Davi timed every step and added them up: 28 minutes of work per order. He was about to promise the Fishers' Cooperative “release in 30 minutes”. Otter asked for something else: stamp the time each order enters and leaves each step, for one week. The end-to-end average came to 218 minutes. Where did the other 190 go?"),
  L("O **mapa do fluxo de valor** acompanha **um pedido** do começo ao fim e separa três tempos:\n"
    "- **Tempo de processo** (de toque): alguém está de fato trabalhando no pedido.\n"
    "- **Espera**: o pedido está parado numa pilha, numa fila do sistema, aguardando assinatura.\n"
    "- **Tempo de atravessamento** (lead time): do pedido do cliente até a entrega, isto é, processo + espera. É o que o cliente sente.\n"
    "Cada etapa é classificada do ponto de vista do cliente:\n"
    "- **Valor**: muda o serviço na direção do que o cliente quer, ele pagaria por isso e sai certo na primeira vez.\n"
    "- **Necessária sem valor**: exigida por lei, contrato ou controle de risco. Não se apaga; se reduz e se simplifica.\n"
    "- **Desperdício**: pode sumir sem que o cliente perca nada (redigitar, procurar, carimbar vias que ninguém lê).\n"
    "A **eficiência do ciclo do processo** = tempo das etapas de valor ÷ tempo de atravessamento. Em escritórios e balcões ela costuma ficar abaixo de 10%: quase todo o tempo é espera. Por isso, acelerar quem já trabalha rende pouco; atacar a espera rende muito. A eficiência é um diagnóstico, não uma meta: ela até cai quando o trabalho de valor fica mais rápido.\n"
    "A qualidade entra no mapa pelo **%C&A** (% completo e preciso): a fração dos pedidos que a etapa **seguinte** recebe sem precisar corrigir, completar ou perguntar. Quem mede é quem recebe. O **%C&A acumulado** é o produto dos %C&A de todas as etapas: a chance de um pedido atravessar o processo sem nenhuma correção. Seis etapas de 95% dão só 73,5%.\n"
    "Espera também aparece como **estoque**: pela Lei de Little, uma pilha de 24 pedidos numa etapa que despacha 12 por hora são 2 horas de espera.",
    "The **value stream map** follows **one order** from start to finish and separates three times:\n"
    "- **Process time** (touch time): someone is actually working on the order.\n"
    "- **Wait**: the order is sitting in a pile, in a system queue, awaiting a signature.\n"
    "- **Lead time**: from the customer's request to delivery, that is, process + wait. It's what the customer feels.\n"
    "Each step is classified from the customer's point of view:\n"
    "- **Value**: changes the service towards what the customer wants, they'd pay for it, and it comes out right first time.\n"
    "- **Necessary non-value**: required by law, contract or risk control. It isn't deleted; it's reduced and simplified.\n"
    "- **Waste**: can disappear without the customer losing anything (re-keying, searching, stamping copies nobody reads).\n"
    "**Process cycle efficiency** = time of value steps ÷ lead time. In offices and service counters it's usually below 10%: almost all the time is waiting. That's why speeding up people who are already working pays little; attacking waits pays a lot. Efficiency is a diagnosis, not a target: it even drops when value work gets faster.\n"
    "Quality enters the map through **%C&A** (percent complete and accurate): the share of orders the **next** step receives without having to correct, complete or ask. Whoever receives measures it. **Rolled %C&A** is the product of every step's %C&A: the chance an order crosses the process with no correction at all. Six steps at 95% give only 73.5%.\n"
    "Waiting also shows up as **inventory**: by Little's Law, a pile of 24 orders at a step that ships 12 per hour is 2 hours of waiting."),
  [termo(L("Tempo de atravessamento (lead time)", "Lead time"), L("Do pedido do cliente até a entrega: tempo de processo mais espera.", "From the customer's request to delivery: process time plus waiting.")),
   termo(L("Eficiência do ciclo do processo", "Process cycle efficiency"), L("Tempo das etapas de valor dividido pelo tempo de atravessamento.", "Time of value-adding steps divided by lead time.")),
   termo(L("%C&A", "%C&A"), L("Percentual do trabalho que a etapa seguinte recebe completo e preciso, sem correção.", "Share of work the next step receives complete and accurate, with no correction.")),
   termo(L("Necessária sem valor", "Necessary non-value"), L("Etapa que o cliente não paga, mas que lei, contrato ou risco exigem; reduz-se, não se apaga.", "A step the customer doesn't pay for but law, contract or risk require; reduce it, don't delete it."))],
  [numero(L("Com a medição da semana, qual é a **eficiência do ciclo** (tempo das etapas de valor ÷ tempo de atravessamento)? Responda em %, com uma casa decimal.", "With the week's measurement, what is the **process cycle efficiency** (time of value steps ÷ lead time)? Answer in %, to one decimal place."),
     6.9,
     L("Tempo de atravessamento = toque (2+5+6+8+4+3 = 28) + espera (30+20+40+60+25+15 = 190) = **218 min**. Etapas de valor: pesar (8) + emitir (4) + liberar (3) = **15 min**. Eficiência = 15 ÷ 218 = **6,9%**. Repare: mesmo usando os 28 minutos inteiros de toque, seriam 12,8%. A espera é 87% do tempo de atravessamento.",
       "Lead time = touch (2+5+6+8+4+3 = 28) + wait (30+20+40+60+25+15 = 190) = **218 min**. Value steps: weigh (8) + issue (4) + release (3) = **15 min**. Efficiency = 15 ÷ 218 = **6.9%**. Notice: even using all 28 touch minutes it would be 12.8%. Waiting is 87% of lead time."),
     [L("Primeiro some toque e espera de todas as etapas para achar o tempo de atravessamento.", "First add touch and wait for every step to get the lead time."),
      L("No numerador, só o toque das etapas marcadas como valor.", "In the numerator, only the touch time of steps marked as value.")],
     contexto=_tab_vsm(), unidade="%", tolerancia=0.1),
   numero(L("Pela mesma tabela, que porcentagem dos pedidos atravessa o processo inteiro **sem nenhuma correção** (%C&A acumulado)? Responda em %, com uma casa decimal.", "From the same table, what percentage of orders crosses the whole process **with no correction at all** (rolled %C&A)? Answer in %, to one decimal place."),
     68.6,
     L("%C&A acumulado = 0,80 × 0,95 × 0,95 × 0,98 × 0,97 × 1,00 = 0,686, ou **68,6%**. Quase um em cada três pedidos precisa de alguma correção no caminho. A pior etapa é a primeira (80%): o pedido já chega incompleto do portal. Arrumar a origem vale mais que conferir mais forte lá na frente.",
       "Rolled %C&A = 0.80 × 0.95 × 0.95 × 0.98 × 0.97 × 1.00 = 0.686, or **68.6%**. Almost one order in three needs some correction along the way. The worst step is the first one (80%): the order already arrives incomplete from the portal. Fixing the source is worth more than checking harder further on."),
     [L("A chance de passar limpo por todas as etapas é o produto das chances de cada uma.", "The chance of passing clean through every step is the product of each step's chance."),
      L("Multiplique os seis %C&A em forma decimal e converta para %.", "Multiply the six %C&A values as decimals and convert to %.")],
     contexto=_tab_vsm(), unidade="%", tolerancia=0.2),
   escolha(L("O Davi trouxe três propostas para encurtar a liberação. Qual ataca o tempo de atravessamento de verdade?", "Davi brought three proposals to shorten the release. Which one really attacks lead time?"),
     [(L("Balança nova (R$ 40.000) que baixa a pesagem de 8 para 5 min por carga, a etapa de valor mais longa do processo", "A new weighbridge (R$ 40,000) that cuts weighing from 8 to 5 min per load, the longest value step in the process"), False,
       L("Ganha 3 de 218 minutos (1,4%) e, de quebra, a eficiência cai para 5,6%, porque o tempo de valor diminuiu. A espera de 60 min antes da balança continua.", "It saves 3 of 218 minutes (1.4%) and, on top of that, efficiency drops to 5.6%, because value time shrank. The 60-minute wait before the weighbridge stays.")),
      (L("Integrar o portal ao sistema (R$ 12.000) para acabar com a redigitação, que tem 5 min de toque e 20 de espera", "Integrate the portal with the system (R$ 12,000) to end re-keying, which has 5 min of touch and 20 of waiting"), True,
       L("Isso: some uma etapa inteira, com sua fila: 218 → 193 min (−11%), e some uma fonte de erro (%C&A acumulado de 68,6% para 72,2%).", "Right: a whole step disappears, with its queue: 218 → 193 min (−11%), and a source of errors goes too (rolled %C&A from 68.6% to 72.2%).")),
      (L("Pedir a todos que trabalhem mais rápido e baixem o toque total de 28 para 20 minutos, sem custo nenhum", "Ask everyone to work faster and bring total touch time down from 28 to 20 minutes, at no cost"), False,
       L("No melhor caso tira 8 de 218 minutos, e pressa costuma baixar o %C&A, gerando mais retrabalho e mais espera.", "At best it removes 8 of 218 minutes, and rushing usually lowers %C&A, creating more rework and more waiting."))],
     L("Com 87% do tempo de atravessamento em espera, a alavanca é tirar **etapas e filas inteiras**, não espremer o toque. A redigitação é desperdício puro: não muda nada para o cliente, espera 20 minutos e ainda erra 5% das vezes.",
       "With 87% of lead time spent waiting, the lever is removing **whole steps and queues**, not squeezing touch time. Re-keying is pure waste: it changes nothing for the customer, waits 20 minutes and still gets 5% wrong."),
     [L("Quanto do tempo de atravessamento cada proposta remove de fato?", "How much of the lead time does each proposal really remove?"),
      L("Compare minutos de toque com minutos de espera que somem junto.", "Compare touch minutes with the waiting minutes that disappear along with them.")]),
   lab(L("Classifique as etapas e redesenhe a liberação: tire o desperdício e mantenha o que a lei exige", "Classify the steps and redesign the release: remove the waste and keep what the law requires"),
     "processo",
     {"unidade": "min",
      "raias": [{"id": "balcao", "nome": L("Balcão", "Counter")}, {"id": "conferencia", "nome": L("Conferência", "Checking")},
                {"id": "balanca", "nome": L("Balança", "Weighbridge")}, {"id": "financeiro", "nome": L("Financeiro", "Finance")}],
      "etapas": [
        {"id": "receber", "nome": L("Receber pedido no portal", "Receive portal order"), "raia": "balcao", "tipo": "tarefa", "ca": 0.80, "tipo_certo": "necessaria", "tp": 2, "espera": 30},
        {"id": "redigitar", "nome": L("Redigitar no sistema", "Re-key into the system"), "raia": "balcao", "tipo": "tarefa", "ca": 0.95, "tipo_certo": "desperdicio", "tp": 5, "espera": 20},
        {"id": "conferir", "nome": L("Conferir documentos (exigência legal)", "Check documents (legal requirement)"), "raia": "conferencia", "tipo": "tarefa", "ca": 0.95, "tipo_certo": "necessaria", "tp": 6, "espera": 40},
        {"id": "pesar", "nome": L("Pesar e etiquetar a carga", "Weigh and label the cargo"), "raia": "balanca", "tipo": "tarefa", "ca": 0.98, "tipo_certo": "valor", "tp": 8, "espera": 60},
        {"id": "emitir", "nome": L("Emitir conhecimento de embarque", "Issue bill of lading"), "raia": "financeiro", "tipo": "tarefa", "ca": 0.97, "tipo_certo": "valor", "tp": 4, "espera": 25},
        {"id": "liberar", "nome": L("Liberar ao barco", "Release to the boat"), "raia": "balcao", "tipo": "tarefa", "ca": 1.0, "tipo_certo": "valor", "tp": 3, "espera": 15}],
      "ordem": ["receber", "redigitar", "conferir", "pesar", "emitir", "liberar"],
      "pode_remover": ["redigitar", "conferir"]},
     [meta(L("Classificar cada etapa como **valor**, **necessária** ou **desperdício**", "Classify each step as **value**, **necessary** or **waste**"), ["classificouCerto"]),
      meta(L("Tempo de atravessamento (lead time) de até **200 min**", "Lead time of at most **200 min**"), ["leadAte", 200]),
      meta(L("Eficiência do ciclo de pelo menos **7,5%**", "Process cycle efficiency of at least **7.5%**"), ["eficienciaMin", 0.075]),
      meta(L("%C&A acumulado de pelo menos **70%**", "Rolled %C&A of at least **70%**"), ["caMin", 0.70]),
      meta(L("Não tirar a **conferência de documentos**, exigida por lei", "Don't remove the **document check**, required by law"), ["removido", "conferir"], nao=True,
           alerta=L("os números melhoraram, mas a conferência é exigência legal: sem ela, a primeira fiscalização para o porto.", "the numbers improved, but the check is a legal requirement: without it, the first inspection shuts the port down."))],
     [{"a": "classificar", "id": "receber", "tipo": "necessaria"}, {"a": "classificar", "id": "redigitar", "tipo": "desperdicio"},
      {"a": "classificar", "id": "conferir", "tipo": "necessaria"}, {"a": "classificar", "id": "pesar", "tipo": "valor"},
      {"a": "classificar", "id": "emitir", "tipo": "valor"}, {"a": "classificar", "id": "liberar", "tipo": "valor"},
      {"a": "remover", "id": "redigitar"}],
     L("Sem a redigitação: tempo de atravessamento 218 → **193 min**; eficiência 15 ÷ 193 = **7,8%**; %C&A acumulado 0,686 ÷ 0,95 = **72,2%**. Tirar a conferência no lugar da redigitação daria números ainda mais bonitos (172 min e 8,7%), e é justamente a armadilha: indicador melhor não autoriza cortar uma exigência legal. O próximo passo de verdade é a primeira etapa, com 80% de %C&A: um formulário de portal que não deixa o pedido sair incompleto.",
       "Without re-keying: lead time 218 → **193 min**; efficiency 15 ÷ 193 = **7.8%**; rolled %C&A 0.686 ÷ 0.95 = **72.2%**. Removing the check instead of the re-keying would give even prettier numbers (172 min and 8.7%), and that's exactly the trap: a better indicator doesn't authorise cutting a legal requirement. The real next step is the first one, at 80% %C&A: a portal form that won't let an incomplete order through."),
     [L("Valor é o que o cliente pagaria e que muda a carga ou o serviço. A conferência é cobrada por lei, não pelo cliente.", "Value is what the customer would pay for and what changes the cargo or service. The check is demanded by law, not by the customer."),
      L("Só uma etapa é desperdício puro. Tire só ela e confira os quatro números do painel.", "Only one step is pure waste. Remove only that one and check the four numbers on the panel.")],
     permite=["classificar", "remover", "restaurar"])],
  escolha(L("Na Construtora Ipê, o reembolso de despesas leva 9 dias corridos, mas somando o trabalho de todos dá 12 minutos. A gerente quer comprar um aplicativo que baixa o preenchimento de 10 para 6 minutos. O que você faria primeiro?", "At Ipê Builders, expense reimbursement takes 9 calendar days, but everyone's work adds up to 12 minutes. The manager wants to buy an app that cuts form-filling from 10 to 6 minutes. What would you do first?"),
     [(L("Comprar o aplicativo logo, porque o preenchimento é a maior parte do trabalho e o ganho de 40% aparece já no primeiro mês", "Buy the app straight away, because filling in is most of the work and the 40% gain shows up in the first month"), False,
       L("São 4 minutos num tempo de atravessamento de 9 dias. O trabalho não é o problema.", "That's 4 minutes in a 9-day lead time. The work isn't the problem.")),
      (L("Medir onde o pedido espera (aprovação, lote de pagamento, devoluções) com entrada e saída de cada etapa", "Measure where the request waits (approval, payment batch, returns) by stamping entry and exit at each step"), True,
       L("Isso: com 12 minutos de toque em 9 dias, a eficiência é menor que 0,1%. O tempo está nas filas, nos lotes e nas devoluções.", "Right: with 12 touch minutes in 9 days, efficiency is under 0.1%. The time is in queues, batches and returns.")),
      (L("Exigir que os aprovadores respondam em até um dia útil e punir quem atrasar, sem mexer no resto do processo", "Require approvers to answer within one working day and penalise late ones, without touching the rest of the process"), False,
       L("Pode até ajudar, mas é um palpite: sem medir, você não sabe se a espera está na aprovação, no lote semanal do pagamento ou nas devoluções.", "It might help, but it's a guess: without measuring, you don't know whether the wait is in approval, the weekly payment batch or returns."))],
     L("Mesmo raciocínio do balcão: quando o toque é minúsculo perto do tempo de atravessamento, **meça a espera etapa por etapa** antes de acelerar o trabalho.", "Same reasoning as the counter: when touch time is tiny next to lead time, **measure waiting step by step** before speeding up the work."),
     [L("Compare 12 minutos com 9 dias.", "Compare 12 minutes with 9 days."), L("Onde estão os outros 8,99 dias?", "Where are the other 8.99 days?")]),
  L("**Tempo de atravessamento = trabalho + espera**, e quase sempre a espera manda. Meça a **eficiência do ciclo** e o **%C&A acumulado** antes de acelerar quem já trabalha; necessária sem valor se reduz, não se corta.", "**Lead time = work + waiting**, and waiting almost always rules. Measure **process cycle efficiency** and **rolled %C&A** before speeding up people already working; necessary non-value is reduced, not cut."),
  [escolha(L("Quem informa o %C&A de uma etapa?", "Who reports a step's %C&A?"),
     [(L("A própria etapa, que sabe melhor do que ninguém se fez o trabalho completo", "The step itself, which knows better than anyone whether it did complete work"), False, L("Quem entrega tende a superestimar; o defeito aparece em quem recebe.", "Whoever delivers tends to overestimate; the defect shows up for whoever receives.")),
      (L("O cliente final, numa pesquisa de satisfação feita depois da entrega", "The end customer, in a satisfaction survey after delivery"), False, L("A pesquisa mede o resultado final, não a qualidade de cada passagem interna.", "The survey measures the end result, not the quality of each internal handoff.")),
      (L("A etapa seguinte, que recebe o trabalho e precisa ou não corrigir", "The next step, which receives the work and does or doesn't need to correct it"), True, L("Isso: quem recebe mede.", "Right: whoever receives measures."))],
     L("O %C&A é medido por quem recebe: é ali que se descobre o que faltou ou veio errado.", "%C&A is measured by whoever receives: that's where you find out what was missing or wrong."),
     [L("Onde o defeito aparece?", "Where does the defect show up?"), L("Na etapa seguinte.", "At the next step.")])],
  resumo=L("O Davi somou 28 minutos de trabalho; o pedido leva 218. O mapa do fluxo de valor mostra onde está a diferença.", "Davi added up 28 minutes of work; the order takes 218. The value stream map shows where the gap is.")))

M.append(missao("m07c", 7, L("Onde o pedido espera", "Where the order waits"), "otter",
  L("Com o mapa medido, a Otter marca de vermelho cada lugar onde o pedido fica parado. São cinco passagens de bastão entre áreas, e a maior espera nem é de trabalho: 45 minutos na pilha do supervisor, que dá visto em todos os pedidos desde uma fraude de R$ 80.000, três anos atrás. Nos últimos 12 meses, ele recusou 2 de 3.100 pedidos, ambos de carga declarada acima de R$ 50 mil. O Davi já tem uma solução: um sistema de prioridade para a pilha.",
    "With the measured map, Otter marks in red every place where the order sits still. There are five handoffs between areas, and the longest wait isn't even work: 45 minutes in the supervisor's pile, who signs off every order since an R$ 80,000 fraud three years ago. In the last 12 months, he rejected 2 out of 3,100 orders, both for cargo declared above R$ 50 thousand. Davi already has a solution: a priority system for the pile."),
  L("Espera sempre tem um endereço. As cinco causas mais comuns num balcão:\n"
    "- **Fila**: num certo momento chega mais trabalho do que a etapa dá conta. Cresce com a **utilização** e com a **variabilidade** das chegadas.\n"
    "- **Lote**: o pedido pronto espera os outros para seguir junto (a pilha de 10, o boleto impresso de hora em hora).\n"
    "- **Passagem de bastão**: cada troca de raia cria uma fila nova, perde informação e espalha a responsabilidade. Ninguém é dono do pedido inteiro.\n"
    "- **Aprovação de baixo risco**: um controle que barra 0,06% dos casos e atrasa 100% é um controle mal desenhado. A saída é **controle por exceção**: um gateway exclusivo manda para o visto só o que tem risco (carga acima de R$ 50 mil, carga perigosa) e o resto segue.\n"
    "- **Retrabalho**: o pedido volta para trás e entra de novo nas filas.\n"
    "A **Lei de Little** liga estoque e tempo: **L = λ × W**. Em **regime estável**, o tempo médio de espera W = pedidos na pilha ÷ vazão. Contar pilhas é um jeito barato de medir espera, mas a lei vale para médias, não para o pedido de hoje.\n"
    "Reduzir passagens com uma **célula** (quem confere e quem cobra sentam juntos no balcão) funciona, com um cuidado: a raia é um papel, e o trabalho precisa de capacidade. Mover tarefas para o balcão sem mover gente junto só muda a fila de lugar, e um balcão perto de 100% de ocupação forma fila sem fim.\n"
    "Comprar sistema para gerenciar uma pilha que não precisava existir é o erro mais caro: primeiro pergunte se a etapa precisa estar ali.",
    "Waiting always has an address. The five most common causes at a counter:\n"
    "- **Queue**: at some moment more work arrives than the step can handle. It grows with **utilisation** and with arrival **variability**.\n"
    "- **Batch**: a finished order waits for others to move on together (the pile of 10, the slips printed once an hour).\n"
    "- **Handoff**: each lane change creates a new queue, loses information and spreads responsibility. Nobody owns the whole order.\n"
    "- **Low-risk approval**: a control that stops 0.06% of cases and delays 100% is a badly designed control. The way out is **control by exception**: an exclusive gateway sends to sign-off only what carries risk (cargo above R$ 50 thousand, dangerous goods) and the rest goes on.\n"
    "- **Rework**: the order goes backwards and re-enters the queues.\n"
    "**Little's Law** links inventory and time: **L = λ × W**. In a **steady state**, the average wait W = orders in the pile ÷ throughput. Counting piles is a cheap way to measure waiting, but the law holds for averages, not for today's order.\n"
    "Cutting handoffs with a **cell** (whoever checks and whoever bills sit together at the counter) works, with one caveat: a lane is a role, and work needs capacity. Moving tasks to the counter without moving people along only relocates the queue, and a counter near 100% occupancy forms an endless queue.\n"
    "Buying a system to manage a pile that didn't need to exist is the costliest mistake: first ask whether the step needs to be there at all."),
  [termo(L("Passagem de bastão", "Handoff"), L("Troca de responsável entre etapas seguidas; cada uma cria fila e perde informação.", "A change of owner between consecutive steps; each one creates a queue and loses information.")),
   termo(L("Lei de Little", "Little's Law"), L("Em regime estável, estoque médio = vazão × tempo médio no sistema (L = λW).", "In a steady state, average inventory = throughput × average time in the system (L = λW).")),
   termo(L("Controle por exceção", "Control by exception"), L("Só os casos com risco passam pela verificação; o resto segue direto.", "Only risky cases go through the check; the rest flow straight on.")),
   termo(L("Célula de trabalho", "Work cell"), L("Pessoas de etapas seguidas trabalhando juntas, levando a capacidade com o trabalho.", "People from consecutive steps working together, taking capacity along with the work."))],
  [numero(L("Às 10h, a Otter conta 18 pedidos na pilha da conferência. Em regime estável, a conferência recebe e despacha 12 pedidos por hora. Quanto tempo, em média, um pedido espera nessa pilha? Responda em minutos.", "At 10 am, Otter counts 18 orders in the checking pile. In a steady state, checking receives and ships 12 orders per hour. On average, how long does an order wait in that pile? Answer in minutes."),
     90,
     L("Lei de Little: W = L ÷ λ = 18 ÷ 12 = 1,5 h = **90 minutos**. Contar a pilha em vários momentos do dia e dividir pela vazão dá uma boa estimativa da espera média sem cronometrar pedido por pedido. Se a pilha estiver crescendo (chega mais do que sai), o sistema não está em regime e a conta não vale.",
       "Little's Law: W = L ÷ λ = 18 ÷ 12 = 1.5 h = **90 minutes**. Counting the pile at several times of day and dividing by throughput gives a good estimate of average waiting without timing order by order. If the pile is growing (more arrives than leaves), the system isn't in a steady state and the formula doesn't hold."),
     [L("Estoque = vazão × tempo. Isole o tempo.", "Inventory = throughput × time. Isolate time."),
      L("Divida a pilha pela vazão por hora e converta horas em minutos.", "Divide the pile by the hourly throughput and convert hours to minutes.")],
     unidade="min", tolerancia=0.5),
   classificar(L("A equipe anotou o motivo de cada espera da semana. De que tipo é cada uma?", "The team noted the reason for each wait this week. What type is each one?"),
     [("fila", L("Fila", "Queue")), ("lote", L("Lote", "Batch")), ("passagem", L("Passagem de bastão", "Handoff")), ("retrab", L("Retrabalho", "Rework"))],
     [(L("Às 16h chegam três barcos juntos e o balcão acumula 25 pedidos", "At 4 pm three boats arrive together and the counter piles up 25 orders"), "fila"),
      (L("Caio só leva os pedidos ao financeiro quando junta 10", "Caio only takes orders to finance once he has 10"), "lote"),
      (L("O pedido conferido fica na bandeja até alguém da balança passar e pegar", "The checked order sits in the tray until someone from the weighbridge walks by and picks it up"), "passagem"),
      (L("O pedido volta da balança porque o peso declarado não bate com o manifesto", "The order comes back from the weighbridge because the declared weight doesn't match the manifest"), "retrab"),
      (L("Os boletos são impressos uma vez por hora, todos de uma vez", "Payment slips are printed once an hour, all at once"), "lote"),
      (L("A balança não sabe que o pedido está pronto porque ninguém avisou no sistema", "The weighbridge doesn't know the order is ready because nobody flagged it in the system"), "passagem"),
      (L("Entre 12h e 13h, só o Leo atende, e a média de chegada não muda", "Between 12 and 1 pm only Leo is serving, and the arrival rate doesn't change"), "fila")],
     L("Cada tipo tem um remédio diferente. **Fila**: capacidade e nivelamento das chegadas. **Lote**: lotes menores ou fluxo unitário. **Passagem**: menos trocas de raia, sinal claro de “pronto” (puxar em vez de esperar alguém passar). **Retrabalho**: atacar a causa na origem. Comprar um sistema de prioridade não resolve nenhum dos quatro.",
       "Each type has a different remedy. **Queue**: capacity and levelled arrivals. **Batch**: smaller batches or single-piece flow. **Handoff**: fewer lane changes, a clear “ready” signal (pull instead of waiting for someone to walk by). **Rework**: tackle the cause at the source. Buying a priority system fixes none of the four."),
     [L("Pergunte: o pedido está esperando capacidade, esperando outros pedidos, esperando alguém saber dele, ou voltou para trás?", "Ask: is the order waiting for capacity, waiting for other orders, waiting for someone to know about it, or did it go backwards?"),
      L("O almoço do Leo e os três barcos são o mesmo tipo: chega mais do que a etapa atende naquele momento.", "Leo's lunch and the three boats are the same type: more arrives than the step can serve at that moment.")]),
   lab(L("Tire o visto de rotina do caminho principal e reduza as passagens, sem tirar a conferência", "Take the routine sign-off out of the main path and cut handoffs, without removing the check"),
     "processo",
     {"unidade": "min",
      "piscinas": [{"id": "porto", "nome": L("Porto de Luma", "Port of Luma")}],
      "raias": [{"id": "balcao", "nome": L("Balcão (Rosa, Bia, Leo)", "Counter (Rosa, Bia, Leo)"), "piscina": "porto"},
                {"id": "supervisao", "nome": L("Supervisão", "Supervision"), "piscina": "porto"},
                {"id": "conferencia", "nome": L("Conferência", "Checking"), "piscina": "porto"},
                {"id": "balanca", "nome": L("Balança", "Weighbridge"), "piscina": "porto"},
                {"id": "financeiro", "nome": L("Financeiro (Caio)", "Finance (Caio)"), "piscina": "porto"}],
      "etapas": [
        {"id": "ini", "nome": L("Pedido chega", "Order arrives"), "raia": "balcao", "tipo": "evento_inicio", "tp": 0, "espera": 0},
        {"id": "receber", "nome": L("Receber pedido", "Receive order"), "raia": "balcao", "tipo": "tarefa", "tp": 2, "espera": 5},
        {"id": "visto", "nome": L("Visto do supervisor (todos os pedidos)", "Supervisor sign-off (every order)"), "raia": "supervisao", "tipo": "tarefa", "tp": 1, "espera": 45},
        {"id": "conferir", "nome": L("Conferir documentos", "Check documents"), "raia": "conferencia", "tipo": "tarefa", "tp": 6, "espera": 25},
        {"id": "pesar", "nome": L("Pesar a carga", "Weigh the cargo"), "raia": "balanca", "tipo": "tarefa", "tp": 8, "espera": 20},
        {"id": "boleto", "nome": L("Emitir boleto", "Issue payment slip"), "raia": "financeiro", "tipo": "tarefa", "tp": 4, "espera": 30},
        {"id": "liberar", "nome": L("Liberar a carga", "Release the cargo"), "raia": "balcao", "tipo": "tarefa", "tp": 3, "espera": 10},
        {"id": "fim", "nome": L("Carga liberada", "Cargo released"), "raia": "balcao", "tipo": "evento_fim", "tp": 0, "espera": 0}],
      "ordem": ["ini", "receber", "visto", "conferir", "pesar", "boleto", "liberar", "fim"],
      "pode_remover": ["visto", "conferir"]},
     [meta(L("Tempo de atravessamento (lead time) de até **120 min** no caminho principal", "Lead time of at most **120 min** on the main path"), ["leadAte", 120]),
      meta(L("No máximo **3 passagens** de bastão (hoje são 5)", "At most **3 handoffs** (today there are 5)"), ["passagensAte", 3]),
      meta(L("Não tirar a **conferência de documentos**", "Don't remove the **document check**"), ["removido", "conferir"], nao=True,
           alerta=L("a conferência é exigência legal; o visto de rotina é que não pegava nada.", "the check is a legal requirement; it was the routine sign-off that caught nothing."))],
     [{"a": "remover", "id": "visto"}, {"a": "mudarRaia", "id": "boleto", "raia": "balcao"}],
     L("Tirar o visto de rotina corta 46 minutos: 159 → **113 min**, e uma passagem (5 → 4). O visto não some do processo: vira um ramo de exceção, com gateway exclusivo, para carga acima de R$ 50 mil, exatamente onde estavam as 2 recusas do ano. Levar a emissão do boleto para o balcão (com o Caio junto) tira mais uma passagem (balança → balcão → balcão): **3 passagens**. Tirar a conferência não resolveria: são 31 min, 128 no total, e ela é obrigatória.",
       "Removing the routine sign-off cuts 46 minutes: 159 → **113 min**, plus one handoff (5 → 4). The sign-off doesn't vanish from the process: it becomes an exception branch, with an exclusive gateway, for cargo above R$ 50 thousand, exactly where the year's 2 rejections were. Moving slip issuing to the counter (with Caio coming along) removes another handoff (weighbridge → counter → counter): **3 handoffs**. Removing the check wouldn't work: it's 31 min, 128 in total, and it's mandatory."),
     [L("Qual etapa espera 45 minutos para pegar 2 casos em 3.100? Ela precisa estar no caminho de todos?", "Which step waits 45 minutes to catch 2 cases in 3,100? Does it need to be on everyone's path?"),
      L("Depois, conte as trocas de raia: qual tarefa perto do fim pode ser feita por quem já está no balcão?", "Then count lane changes: which task near the end can be done by whoever is already at the counter?")],
     permite=["remover", "restaurar", "mudarRaia"]),
  escolha(L("Para o boleto ser feito no balcão, quanto a ocupação do balcão muda? Hoje Rosa, Bia e Leo têm 420 minutos úteis cada e gastam 5 min por pedido; são 140 pedidos por dia; o boleto leva 4 min e hoje é do Caio, no financeiro.", "For the slip to be done at the counter, how does counter occupancy change? Today Rosa, Bia and Leo have 420 useful minutes each and spend 5 min per order; there are 140 orders a day; the slip takes 4 min and is currently Caio's job, in finance."),
     [(L("Mover só a tarefa: 140 × 9 = 1.260 min em 1.260 disponíveis, 100% de ocupação, mas sem custo extra de pessoal", "Move only the task: 140 × 9 = 1,260 min out of 1,260 available, 100% occupancy, but no extra staff cost"), False,
       L("A conta está certa e é justamente o problema: a 100%, qualquer variação vira fila que não para de crescer.", "The maths is right and that's exactly the problem: at 100%, any variation becomes a queue that keeps growing.")),
      (L("Mover a tarefa e o Caio juntos: 1.260 min em 1.680 disponíveis, 75% de ocupação, com folga para os picos", "Move the task and Caio together: 1,260 min out of 1,680 available, 75% occupancy, with slack for peaks"), True,
       L("Isso: a capacidade acompanha o trabalho. Hoje o balcão está em 700 ÷ 1.260 = 56%; com o boleto e o Caio, 75%.", "Right: capacity follows the work. Today the counter is at 700 ÷ 1,260 = 56%; with the slip and Caio, 75%.")),
      (L("Mover a tarefa e pedir que o balcão acelere de 9 para 7 min por pedido: 980 min, 78% de ocupação, sem mexer na equipe", "Move the task and ask the counter to speed up from 9 to 7 min per order: 980 min, 78% occupancy, without changing the team"), False,
       L("A ocupação parece boa no papel, mas depende de cortar 2 minutos por decreto; o mais provável é pressa, erro e retrabalho.", "Occupancy looks fine on paper, but it relies on cutting 2 minutes by decree; the likely result is rushing, errors and rework."))],
     L("Raia é papel; trabalho precisa de gente. Uma célula reduz passagens porque **junta as pessoas**, não porque empurra tarefas para quem está mais perto do cliente. Perto de 100% de ocupação, a fila explode (vamos medir isso no mundo das filas).",
       "A lane is a role; work needs people. A cell cuts handoffs because it **brings people together**, not because it pushes tasks onto whoever is closest to the customer. Near 100% occupancy, the queue explodes (we'll measure that in the queues world)."),
     [L("Calcule a carga diária do balcão depois da mudança e compare com o tempo disponível.", "Work out the counter's daily load after the change and compare it with the time available."),
      L("O que acontece com uma fila quando a ocupação chega a 100%?", "What happens to a queue when occupancy reaches 100%?")])],
  escolha(L("Na farmácia do Hospital Ribeirinho, toda receita espera a dupla checagem de um farmacêutico: em média 40 minutos. Em um ano, a checagem pegou erro em 0,1% das receitas, quase todos em medicamentos de alto risco (insulina, anticoagulantes). O que propor?", "At Riverside Hospital's pharmacy, every prescription waits for a pharmacist's double check: 40 minutes on average. In a year, the check caught errors in 0.1% of prescriptions, almost all for high-alert drugs (insulin, anticoagulants). What do you propose?"),
     [(L("Acabar com a dupla checagem de vez, já que ela pega erro em só 0,1% das receitas e atrasa todo mundo", "End the double check altogether, since it catches errors in only 0.1% of prescriptions and delays everyone"), False,
       L("Os poucos erros pegos são justamente os mais graves. Cortar o controle inteiro troca espera por risco.", "The few errors caught are precisely the most serious. Cutting the whole control swaps waiting for risk.")),
      (L("Manter a dupla checagem em 100% e contratar mais farmacêuticos para baixar a espera de 40 para 20 minutos", "Keep the double check at 100% and hire more pharmacists to bring the wait from 40 down to 20 minutes"), False,
       L("Reduz a fila, mas gasta capacidade cara checando receitas que quase nunca têm erro grave.", "It shortens the queue, but spends expensive capacity checking prescriptions that almost never have a serious error.")),
      (L("Dupla checagem obrigatória só para medicamentos de alto risco; nos demais, alerta do sistema e auditoria por amostra", "Mandatory double check only for high-alert drugs; for the rest, system alerts and sample audits"), True,
       L("Isso: controle por exceção, guiado pelo risco. O ramo de alto risco continua com 100% de checagem.", "Right: control by exception, driven by risk. The high-alert branch keeps 100% checking."))],
     L("Mesma lógica do visto do supervisor: o controle fica **onde está o risco**, num ramo de exceção, e o resto do fluxo deixa de esperar.", "Same logic as the supervisor's sign-off: the control stays **where the risk is**, in an exception branch, and the rest of the flow stops waiting."),
     [L("Onde estão os erros que a checagem pega?", "Where are the errors the check catches?"),
      L("Dá para manter o controle só naquele grupo?", "Can the control be kept for that group only?")]),
  L("Espera tem endereço: **fila, lote, passagem, aprovação e retrabalho**. Tire controles que não pegam nada (ou vire-os exceção) e reduza passagens, mas leve a **capacidade junto com o trabalho**.", "Waiting has an address: **queue, batch, handoff, approval and rework**. Remove controls that catch nothing (or turn them into exceptions) and cut handoffs, but move **capacity along with the work**."),
  [escolha(L("Quando a conta da Lei de Little (espera = pilha ÷ vazão) deixa de valer?", "When does Little's Law (wait = pile ÷ throughput) stop holding?"),
     [(L("Quando a pilha cresce o dia todo, porque chega mais do que sai", "When the pile grows all day, because more arrives than leaves"), True, L("Isso: a lei vale para médias em regime estável.", "Right: the law holds for averages in a steady state.")),
      (L("Quando os pedidos têm tempos de atendimento diferentes entre si", "When orders have different service times from each other"), False, L("A lei não exige tempos iguais: vale para médias de qualquer distribuição em regime estável.", "The law doesn't need equal times: it holds for averages of any distribution in a steady state.")),
      (L("Quando há mais de um atendente trabalhando na mesma etapa", "When more than one attendant works at the same step"), False, L("O número de atendentes não importa para a Lei de Little.", "The number of attendants doesn't matter for Little's Law."))],
     L("Little vale para **médias** num sistema **estável**. Se a pilha só cresce, não existe média estável para calcular.", "Little holds for **averages** in a **stable** system. If the pile only grows, there's no stable average to compute."),
     [L("O que a palavra “estável” exige da pilha?", "What does “steady state” require of the pile?"), L("Entra tanto quanto sai, em média.", "As much comes in as goes out, on average.")])],
  resumo=L("Cinco passagens e um visto que pegou 2 casos em 3.100: o pedido espera mais do que anda.", "Five handoffs and a sign-off that caught 2 cases in 3,100: the order waits more than it moves.")))

# ======================= Mundo 8 · Lean =======================
M.append(missao("m08a", 8, L("Oito desperdícios no armazém", "Eight wastes in the warehouse"), "otter",
  L("O Davi quer contratar mais um atendente para o Armazém (R$ 3.800 por mês): “vive lotado”. A Otter passa uma manhã lá com uma prancheta. O Leo andou 2,3 km procurando cargas sem endereço de prateleira. Cada pedido gera três vias impressas, e duas vão para uma caixa que ninguém abre. Às 9h não há ninguém no balcão; às 16h, fila na porta. A Rosa fez 11 horas extras na semana.",
    "Davi wants to hire another attendant for the Warehouse (R$ 3,800 a month): “it's always packed”. Otter spends a morning there with a clipboard. Leo walked 2.3 km looking for cargo with no shelf address. Every order produces three printed copies, and two go into a box nobody opens. At 9 am the counter is empty; at 4 pm, there's a queue out the door. Rosa did 11 hours of overtime that week."),
  L("O Lean olha o trabalho **do ponto de vista do cliente** e procura três inimigos, os **3M**:\n"
    "- **Muda** (desperdício): atividade que consome tempo e não acrescenta nada para o cliente. Em serviço, oito formas:\n"
    "  - **Transporte**: mover a coisa ou o documento (a pasta que vai e volta da balança).\n"
    "  - **Estoque**: trabalho parado (pilhas, caixas de entrada, pedidos aguardando lote).\n"
    "  - **Movimentação**: pessoas andando, procurando, alcançando.\n"
    "  - **Espera**: gente esperando o trabalho, ou trabalho esperando gente.\n"
    "  - **Superprocessamento**: fazer mais do que o cliente precisa (três vias, dupla assinatura sem risco).\n"
    "  - **Superprodução**: fazer antes ou mais do que foi pedido (boleto emitido antes da pesagem e depois cancelado).\n"
    "  - **Defeitos**: erro, correção, devolução.\n"
    "  - **Talento não aproveitado**: quem faz sabe onde dói e não é ouvido.\n"
    "- **Mura** (irregularidade): carga desigual no tempo ou no tipo. Manhã vazia e tarde lotada.\n"
    "- **Muri** (sobrecarga): pessoas ou equipamentos acima do limite razoável, como a hora extra da Rosa ou a balança que trava no pico.\n"
    "Os três andam juntos: a **mura** cria picos, o pico gera **muri**, e a sobrecarga produz **muda** (erro, fila, retrabalho). Cortar muda sem atacar a mura devolve o problema no próximo pico.\n"
    "Cuidado com a etapa **necessária sem valor**: a conferência de lacre exigida pela segurança portuária não é desperdício para apagar, é custo para simplificar. E contratar alguém para dar conta de desperdício só paga o desperdício com mais salário.",
    "Lean looks at work **from the customer's point of view** and hunts three enemies, the **3Ms**:\n"
    "- **Muda** (waste): activity that takes time and adds nothing for the customer. In services, eight forms:\n"
    "  - **Transport**: moving the thing or the document (the folder going back and forth to the weighbridge).\n"
    "  - **Inventory**: idle work (piles, inboxes, orders waiting for a batch).\n"
    "  - **Motion**: people walking, searching, reaching.\n"
    "  - **Waiting**: people waiting for work, or work waiting for people.\n"
    "  - **Over-processing**: doing more than the customer needs (three copies, double signatures with no risk).\n"
    "  - **Overproduction**: doing things earlier or in greater quantity than requested (a slip issued before weighing and then cancelled).\n"
    "  - **Defects**: errors, corrections, returns.\n"
    "  - **Unused talent**: the people doing the job know where it hurts and aren't heard.\n"
    "- **Mura** (unevenness): uneven load over time or by type. Empty morning, packed afternoon.\n"
    "- **Muri** (overburden): people or equipment pushed past a reasonable limit, like Rosa's overtime or the weighbridge freezing at peak.\n"
    "The three go together: **mura** creates peaks, the peak creates **muri**, and overburden produces **muda** (errors, queues, rework). Cutting muda without tackling mura brings the problem back at the next peak.\n"
    "Watch out for **necessary non-value** steps: the seal check required by port security isn't waste to delete, it's a cost to simplify. And hiring someone to keep up with waste just pays for the waste with more salary."),
  [termo(L("Muda", "Muda"), L("Desperdício: consome tempo e recursos sem acrescentar nada para o cliente.", "Waste: consumes time and resources without adding anything for the customer.")),
   termo(L("Mura", "Mura"), L("Irregularidade: carga desigual ao longo do tempo ou entre tipos de pedido.", "Unevenness: uneven load over time or across order types.")),
   termo(L("Muri", "Muri"), L("Sobrecarga de pessoas ou equipamentos além do limite razoável.", "Overburden of people or equipment beyond a reasonable limit.")),
   termo(L("Superprocessamento", "Over-processing"), L("Fazer mais do que o cliente precisa: vias, assinaturas, formatações sem uso.", "Doing more than the customer needs: copies, signatures, formatting nobody uses."))],
  [escolha(L("O balcão do Armazém fica quase vazio até as 11h; das 15h às 17h chegam 60% dos pedidos, a Rosa faz hora extra e os erros de digitação triplicam. Qual é a leitura Lean?", "The Warehouse counter is almost empty until 11 am; from 3 to 5 pm, 60% of orders arrive, Rosa works overtime and typing errors triple. What's the Lean reading?"),
     [(L("É muri: falta gente, e a solução é contratar o atendente extra para o turno da tarde", "It's muri: there aren't enough people, and the fix is hiring the extra attendant for the afternoon shift"), False,
       L("A sobrecarga é sintoma. A equipe passa a manhã ociosa: o total de capacidade dá conta, a distribuição é que não.", "The overburden is a symptom. The team sits idle all morning: total capacity is enough, the distribution isn't.")),
      (L("A mura (chegadas concentradas) gera muri (sobrecarga da tarde), que gera muda (erros e retrabalho)", "Mura (bunched arrivals) creates muri (afternoon overburden), which creates muda (errors and rework)"), True,
       L("Isso: atacar a irregularidade (janelas de agendamento, incentivo para a manhã) alivia a sobrecarga e os erros juntos.", "Right: tackling the unevenness (booking windows, morning incentives) relieves overburden and errors together.")),
      (L("É só muda de defeito: os erros de digitação são o problema e um treinamento de atenção resolve", "It's just defect muda: the typing errors are the problem and attention training solves it"), False,
       L("Os erros triplicam só no pico: a causa está na sobrecarga, não na falta de atenção da equipe.", "Errors triple only at the peak: the cause is overburden, not the team's lack of attention."))],
     L("Os 3M formam uma cadeia: **mura → muri → muda**. Quem corrige só o fim da cadeia (treinar, contratar) trata o sintoma; quem nivela a chegada mexe na causa.", "The 3Ms form a chain: **mura → muri → muda**. Fixing only the end of the chain (training, hiring) treats the symptom; levelling arrivals goes to the cause."),
     [L("Os erros aparecem o dia todo ou só num horário?", "Do the errors appear all day or only at one time?"),
      L("Qual dos três M vem primeiro na cadeia?", "Which of the three Ms comes first in the chain?")]),
   classificar(L("A prancheta da Otter tem estes achados. Que desperdício é cada um?", "Otter's clipboard has these findings. Which waste is each one?"),
     [("transp", L("Transporte", "Transport")), ("movim", L("Movimentação", "Motion")), ("superproc", L("Superprocessamento", "Over-processing")), ("superprod", L("Superprodução", "Overproduction"))],
     [(L("A pasta do pedido vai do balcão para a balança e volta, num carrinho", "The order folder goes from the counter to the weighbridge and back, on a trolley"), "transp"),
      (L("O Leo anda pelos corredores procurando a carga sem endereço de prateleira", "Leo walks the aisles looking for cargo with no shelf address"), "movim"),
      (L("Cada pedido sai em três vias carimbadas; duas nunca são consultadas", "Every order comes out in three stamped copies; two are never consulted"), "superproc"),
      (L("O boleto é emitido antes da pesagem e, em 30% dos casos, cancelado e refeito", "The slip is issued before weighing and, in 30% of cases, cancelled and redone"), "superprod"),
      (L("A Bia levanta e vai até a impressora do outro lado da sala a cada pedido", "Bia gets up and walks to the printer across the room for every order"), "movim"),
      (L("As cargas são pesadas e etiquetadas na véspera “para adiantar”; uma em cada quatro muda de barco e é refeita", "Cargo is weighed and labelled the day before “to get ahead”; one in four switches boats and is redone"), "superprod")],
     L("**Transporte** move a coisa; **movimentação** move a pessoa. **Superprocessamento** faz mais do que o cliente precisa em cada unidade (vias, carimbos); **superprodução** faz unidades antes ou além do pedido (boleto adiantado, pesagem na véspera). Superprodução é considerada a pior: gera estoque, esconde problemas e, aqui, também gera defeito (o boleto e a etiqueta refeitos).",
       "**Transport** moves the thing; **motion** moves the person. **Over-processing** does more than the customer needs on each unit (copies, stamps); **overproduction** makes units earlier or beyond demand (early slip, weighing the day before). Overproduction is considered the worst: it creates inventory, hides problems and, here, also creates defects (the redone slip and label)."),
     [L("Quem se mexe: a pessoa ou o objeto?", "Who moves: the person or the object?"),
      L("Superprocessamento é capricho a mais em cada unidade; superprodução é unidade a mais, ou antes da hora.", "Over-processing is extra polish on each unit; overproduction is extra units, or units made too early.")]),
   numero(L("Cada um dos 140 pedidos do dia gera duas vias extras, que ninguém consulta. Imprimir, separar e carimbar cada via extra leva 20 segundos. Com 22 dias úteis no mês, quantas horas por mês vão para essas vias? Responda com uma casa decimal.", "Each of the day's 140 orders produces two extra copies nobody consults. Printing, sorting and stamping each extra copy takes 20 seconds. With 22 working days a month, how many hours a month go into these copies? Answer to one decimal place."),
     34.2,
     L("140 × 2 × 20 s = 5.600 s por dia = 93,3 min. Em 22 dias: 2.053 min = **34,2 horas por mês**, quase uma semana inteira de trabalho de uma pessoa, sem contar papel e arquivo. Antes de contratar alguém, vale somar quanto da equipe atual está ocupado com desperdício.",
       "140 × 2 × 20 s = 5,600 s a day = 93.3 min. Over 22 days: 2,053 min = **34.2 hours a month**, almost a full working week for one person, not counting paper and filing. Before hiring anyone, it's worth adding up how much of the current team is busy with waste."),
     [L("Primeiro os segundos por dia: pedidos × vias × segundos.", "First the seconds per day: orders × copies × seconds."),
      L("Multiplique pelos dias úteis e divida por 3.600 para ter horas.", "Multiply by working days and divide by 3,600 to get hours.")],
     unidade="h", tolerancia=0.2),
   lab(L("Classifique as etapas da liberação no Armazém e tire os desperdícios, sem tocar na exigência de segurança", "Classify the Warehouse release steps and remove the waste, without touching the security requirement"),
     "processo",
     {"unidade": "min",
      "raias": [{"id": "balcao", "nome": L("Balcão", "Counter")}, {"id": "armazem", "nome": L("Armazém", "Warehouse")}, {"id": "balanca", "nome": L("Balança", "Weighbridge")}],
      "etapas": [
        {"id": "receber", "nome": L("Receber o pedido", "Receive the order"), "raia": "balcao", "tipo": "tarefa", "tipo_certo": "necessaria", "tp": 2, "espera": 5},
        {"id": "vias", "nome": L("Imprimir e carimbar 3 vias", "Print and stamp 3 copies"), "raia": "balcao", "tipo": "tarefa", "tipo_certo": "desperdicio", "tp": 3, "espera": 0},
        {"id": "procurar", "nome": L("Procurar a carga nos corredores", "Search the aisles for the cargo"), "raia": "armazem", "tipo": "tarefa", "tipo_certo": "desperdicio", "tp": 7, "espera": 0},
        {"id": "pesar", "nome": L("Pesar e etiquetar", "Weigh and label"), "raia": "balanca", "tipo": "tarefa", "tipo_certo": "valor", "tp": 8, "espera": 20},
        {"id": "lacre", "nome": L("Conferir lacre (segurança portuária)", "Check seal (port security)"), "raia": "armazem", "tipo": "tarefa", "tipo_certo": "necessaria", "tp": 3, "espera": 10},
        {"id": "emitir", "nome": L("Emitir conhecimento de embarque", "Issue bill of lading"), "raia": "balcao", "tipo": "tarefa", "tipo_certo": "valor", "tp": 4, "espera": 10},
        {"id": "liberar", "nome": L("Entregar a carga ao barco", "Hand the cargo to the boat"), "raia": "armazem", "tipo": "tarefa", "tipo_certo": "valor", "tp": 3, "espera": 5}],
      "ordem": ["receber", "vias", "procurar", "pesar", "lacre", "emitir", "liberar"],
      "pode_remover": ["vias", "procurar", "lacre"]},
     [meta(L("Classificar cada etapa como **valor**, **necessária** ou **desperdício**", "Classify each step as **value**, **necessary** or **waste**"), ["classificouCerto"]),
      meta(L("Tempo de atravessamento (lead time) de até **72 min**", "Lead time of at most **72 min**"), ["leadAte", 72]),
      meta(L("Eficiência do ciclo de pelo menos **20%**", "Process cycle efficiency of at least **20%**"), ["eficienciaMin", 0.20]),
      meta(L("Não tirar a **conferência de lacre**", "Don't remove the **seal check**"), ["removido", "lacre"], nao=True,
           alerta=L("o lacre é exigência de segurança: é necessária sem valor, para simplificar, nunca para apagar.", "the seal is a security requirement: necessary non-value, to simplify, never to delete."))],
     [{"a": "classificar", "id": "receber", "tipo": "necessaria"}, {"a": "classificar", "id": "vias", "tipo": "desperdicio"},
      {"a": "classificar", "id": "procurar", "tipo": "desperdicio"}, {"a": "classificar", "id": "pesar", "tipo": "valor"},
      {"a": "classificar", "id": "lacre", "tipo": "necessaria"}, {"a": "classificar", "id": "emitir", "tipo": "valor"},
      {"a": "classificar", "id": "liberar", "tipo": "valor"}, {"a": "remover", "id": "vias"}, {"a": "remover", "id": "procurar"}],
     L("Antes: tempo de atravessamento 80 min, eficiência 15 ÷ 80 = 18,8%. Sem as vias (superprocessamento) e sem a procura (movimentação, resolvida com endereço de prateleira): **70 min** e 15 ÷ 70 = **21,4%**. Tirar o lacre também “cumpre” tempo de atravessamento e eficiência (67 min, 22,4%) e é a armadilha do painel: indicador não distingue desperdício de exigência. “Remover” aqui quer dizer redesenhar o trabalho para que a etapa deixe de ser necessária, não mandar parar de procurar.",
       "Before: lead time 80 min, efficiency 15 ÷ 80 = 18.8%. Without the copies (over-processing) and without searching (motion, fixed with shelf addresses): **70 min** and 15 ÷ 70 = **21.4%**. Removing the seal check also “meets” lead time and efficiency (67 min, 22.4%) and that's the panel's trap: an indicator can't tell waste from a requirement. “Removing” here means redesigning the work so the step is no longer needed, not ordering people to stop searching."),
     [L("Pergunte de cada etapa: o cliente pagaria por isso? Se não, alguma regra exige?", "Ask of each step: would the customer pay for this? If not, does some rule require it?"),
      L("Duas etapas são desperdício puro. A terceira removível é exigência de segurança.", "Two steps are pure waste. The third removable one is a security requirement.")],
     permite=["classificar", "remover", "restaurar"])],
  escolha(L("A secretaria da Escola Estadual de Luma imprime o boletim dos 600 alunos todo bimestre; 40% nunca são retirados, porque as famílias já veem as notas no aplicativo. Que desperdício é esse, principalmente?", "Luma State School's office prints report cards for all 600 pupils every term; 40% are never collected, because families already see the grades on the app. What waste is this, mainly?"),
     [(L("Superprocessamento, porque o boletim impresso tem mais informação e formatação do que a família precisa", "Over-processing, because the printed report card has more information and formatting than the family needs"), False,
       L("Seria superprocessamento se cada boletim tivesse capricho a mais. O problema é imprimir boletins que ninguém pediu.", "It would be over-processing if each card had extra polish. The problem is printing cards nobody asked for.")),
      (L("Transporte, porque os boletins precisam ser levados da impressora até a secretaria e depois às salas", "Transport, because the cards have to be carried from the printer to the office and then to classrooms"), False,
       L("Há algum transporte, mas é consequência: o desperdício principal é produzir 240 boletins sem demanda.", "There's some transport, but it's a consequence: the main waste is producing 240 cards with no demand.")),
      (L("Superprodução, porque se produzem unidades além da demanda real, que viram estoque e depois lixo", "Overproduction, because units are made beyond real demand, becoming inventory and then rubbish"), True,
       L("Isso: imprimir só para quem pedir (produção puxada) acaba com o estoque de boletins.", "Right: printing only for those who ask (pull production) ends the stock of report cards."))],
     L("**Superprodução** é fazer mais ou antes do que o cliente pede. A saída Lean é **puxar**: produzir quando houver pedido.", "**Overproduction** is making more, or earlier, than the customer asks. The Lean way out is **pull**: produce when there's a request."),
     [L("O problema é cada boletim ou a quantidade de boletins?", "Is the problem each report card or the number of cards?"),
      L("Quantos foram pedidos de verdade?", "How many were actually requested?")]),
  L("Desperdício se vê **com os olhos do cliente**. **Muda, mura e muri** andam juntos: nivele a chegada antes de culpar ou contratar. Necessária sem valor se simplifica; não se apaga sem mudar a regra.", "Waste is seen **through the customer's eyes**. **Muda, mura and muri** go together: level arrivals before blaming or hiring. Necessary non-value is simplified; it isn't deleted without changing the rule."),
  [escolha(L("O que é mura?", "What is mura?"),
     [(L("Sobrecarga de pessoas e equipamentos além do limite razoável", "Overburden of people and equipment beyond a reasonable limit"), False, L("Isso é muri.", "That's muri.")),
      (L("Irregularidade da carga ao longo do tempo ou entre tipos de pedido", "Unevenness of load over time or across order types"), True, L("Isso: picos e vales, mistura desigual.", "Right: peaks and troughs, uneven mix.")),
      (L("Qualquer atividade que o cliente não pagaria, como redigitar e procurar", "Any activity the customer wouldn't pay for, like re-keying and searching"), False, L("Isso é muda.", "That's muda."))],
     L("Mura é irregularidade; muri é sobrecarga; muda é desperdício.", "Mura is unevenness; muri is overburden; muda is waste."),
     [L("Pense na manhã vazia e na tarde lotada.", "Think of the empty morning and the packed afternoon."), L("Irregular.", "Uneven.")])],
  resumo=L("Antes de contratar mais um atendente, uma manhã de prancheta no Armazém encontra 34 horas por mês de vias que ninguém lê.", "Before hiring another attendant, a morning with a clipboard in the Warehouse finds 34 hours a month of copies nobody reads.")))

M.append(missao("m08b", 8, L("Takt, lote e fluxo", "Takt, batch and flow"), "davi",
  L("O Davi tem um plano para o pico: “se todo mundo acelerar quando a fila crescer, damos conta”. A Otter prefere uma conta. O balcão abre 8 horas, com 60 minutos de pausas e reunião, e recebe 140 pedidos por dia. A conferência leva 4 minutos por pedido e o Caio leva os pedidos ao financeiro em pilhas de 10. E a Cooperativa de Pescadores traz 60% das cargas da semana na segunda de manhã.",
    "Davi has a plan for the peak: “if everyone speeds up when the queue grows, we'll cope”. Otter prefers a calculation. The counter opens 8 hours, with 60 minutes of breaks and meetings, and receives 140 orders a day. Checking takes 4 minutes per order and Caio takes orders to finance in piles of 10. And the Fishers' Cooperative brings 60% of the week's cargo on Monday morning."),
  L("Quatro tempos que todo mundo confunde:\n"
    "- **Takt** = tempo disponível ÷ demanda. É o **ritmo do cliente**: de quanto em quanto tempo, em média, chega um pedido. Não é velocidade de ninguém.\n"
    "- **Tempo de ciclo** (no Lean): de quanto em quanto tempo uma estação **entrega** um pedido. Com duas pessoas de 4 minutos cada, sai um pedido a cada 2 minutos.\n"
    "- **Tempo de processo** (de toque): quanto trabalho um pedido recebe. Os 4 minutos.\n"
    "- **Tempo de atravessamento** (lead time): do pedido à entrega, com todas as esperas.\n"
    "A regra do fluxo: **cada estação com tempo de ciclo abaixo do takt**, com folga. Se uma estação passa do takt, a fila antes dela cresce o dia todo, e “acelerar no pico” não é plano: é muri. Atenção: no Kanban, “tempo de ciclo” costuma significar do início ao fim de um item. Confira a definição antes de comparar números de equipes diferentes.\n"
    "**Lotes**: num lote de n pedidos, o último espera os outros n − 1 chegarem e depois espera o lote inteiro ser processado. O **fluxo unitário** (um pedido de cada vez) encurta o tempo de atravessamento e mostra o defeito no primeiro pedido, não no décimo. Lote só se justifica pelo custo de **preparação** (setup), como a caminhada até o financeiro; e a saída Lean é baixar o setup, não aumentar o lote.\n"
    "**Heijunka** é nivelar **volume e mix**: em vez de receber 60% na segunda, oferecer janelas de agendamento distribuídas na semana e intercalar tipos (pescado, carga seca, passageiros com bagagem) para o takt ficar estável. Nem tudo nivela: pescado não espera. Nivele o que é flexível e reserve capacidade para o que não é.\n"
    "O takt também é a base do **trabalho padronizado**, que vem na próxima missão.",
    "Four times everyone mixes up:\n"
    "- **Takt** = available time ÷ demand. It's the **customer's rhythm**: how often, on average, an order arrives. It isn't anyone's speed.\n"
    "- **Cycle time** (in Lean): how often a station **delivers** an order. With two people at 4 minutes each, an order comes out every 2 minutes.\n"
    "- **Process time** (touch time): how much work an order receives. The 4 minutes.\n"
    "- **Lead time**: from request to delivery, with all the waits.\n"
    "The flow rule: **every station's cycle time below takt**, with slack. If a station exceeds takt, the queue before it grows all day, and “speeding up at the peak” isn't a plan: it's muri. Note: in Kanban, “cycle time” usually means from start to finish of one item. Check the definition before comparing numbers from different teams.\n"
    "**Batches**: in a batch of n orders, the last one waits for the other n − 1 to arrive and then waits for the whole batch to be processed. **Single-piece flow** (one order at a time) shortens lead time and reveals a defect on the first order, not the tenth. A batch is only justified by **setup** cost, like the walk to finance; and the Lean way out is lowering setup, not enlarging the batch.\n"
    "**Heijunka** means levelling **volume and mix**: instead of receiving 60% on Monday, offering booking windows spread over the week and interleaving types (fish, dry cargo, passengers with luggage) so takt stays stable. Not everything levels: fish can't wait. Level what's flexible and reserve capacity for what isn't.\n"
    "Takt is also the basis of **standard work**, which comes in the next mission."),
  [termo(L("Takt", "Takt"), L("Tempo disponível dividido pela demanda: o ritmo em que o cliente pede.", "Available time divided by demand: the rhythm at which the customer orders.")),
   termo(L("Tempo de ciclo (Lean)", "Cycle time (Lean)"), L("Intervalo entre duas entregas seguidas de uma estação.", "Interval between two consecutive outputs of a station.")),
   termo(L("Fluxo unitário", "Single-piece flow"), L("Trabalhar e passar um pedido de cada vez, sem formar lote.", "Working on and passing one order at a time, without batching.")),
   termo(L("Heijunka", "Heijunka"), L("Nivelamento de volume e de mix da demanda ao longo do tempo.", "Levelling of demand volume and mix over time."))],
  [numero(L("O balcão abre 8 horas por dia, com 60 minutos de pausas e reunião, e recebe 140 pedidos por dia. Qual é o takt, em minutos por pedido? Responda com uma casa decimal.", "The counter opens 8 hours a day, with 60 minutes of breaks and meetings, and receives 140 orders a day. What is the takt, in minutes per order? Answer to one decimal place."),
     3.0,
     L("Tempo disponível = 480 − 60 = 420 min. Takt = 420 ÷ 140 = **3,0 min por pedido**, ou 20 pedidos por hora. Uma estação com ciclo de 4 minutos (uma conferente só) entrega 15 por hora: perde 5 pedidos por hora, e às 17h há 35 na pilha. Pausas e reuniões saem do tempo disponível; o tempo que se perde com problemas, não: ele é o que o fluxo precisa eliminar.",
       "Available time = 480 − 60 = 420 min. Takt = 420 ÷ 140 = **3.0 min per order**, or 20 orders an hour. A station with a 4-minute cycle (a single checker) delivers 15 an hour: it falls 5 behind every hour, and by 5 pm there are 35 in the pile. Breaks and meetings come out of available time; time lost to problems doesn't: that's what flow needs to remove."),
     [L("Tire do dia o tempo em que ninguém atende.", "Take out of the day the time when nobody is serving."),
      L("Divida os minutos disponíveis pelos pedidos do dia.", "Divide the available minutes by the day's orders.")],
     unidade="min", tolerancia=0.05),
   classificar(L("No relatório do Davi aparecem vários tempos. Qual é cada um?", "Davi's report shows several times. Which is each one?"),
     [("takt", L("Takt", "Takt")), ("ciclo", L("Tempo de ciclo", "Cycle time")), ("processo", L("Tempo de processo", "Process time")), ("lead", L("Tempo de atravessamento (lead time)", "Lead time"))],
     [(L("420 minutos disponíveis ÷ 140 pedidos = 3 min", "420 available minutes ÷ 140 orders = 3 min"), "takt"),
      (L("Com duas conferentes, sai um pedido conferido a cada 2 minutos", "With two checkers, a checked order comes out every 2 minutes"), "ciclo"),
      (L("A Bia gasta 4 minutos de mão em cada conferência", "Bia spends 4 hands-on minutes on each check"), "processo"),
      (L("Do envio pelo portal até o barco sair com a carga: 2 h 10 min", "From portal submission until the boat leaves with the cargo: 2 h 10 min"), "lead"),
      (L("A balança libera uma carga pesada a cada 2,5 minutos", "The weighbridge releases a weighed load every 2.5 minutes"), "ciclo"),
      (L("Na segunda, com 60% da semana, a demanda sobe e o ritmo do cliente cai para 1 min", "On Monday, with 60% of the week, demand rises and the customer's rhythm drops to 1 min"), "takt")],
     L("**Takt** vem da demanda; **tempo de ciclo** vem da estação (quantas pessoas, quanto trabalho); **tempo de processo** é o toque num pedido; **tempo de atravessamento** é a experiência do cliente, com esperas. Duas conferentes de 4 minutos têm processo 4 e ciclo 2. E a segunda-feira mostra a mura: o takt muda conforme o dia, e é isso que o heijunka tenta estabilizar.",
       "**Takt** comes from demand; **cycle time** comes from the station (how many people, how much work); **process time** is the touch on one order; **lead time** is the customer's experience, waits included. Two 4-minute checkers have process 4 and cycle 2. And Monday shows mura: takt changes by day, and that's what heijunka tries to stabilise."),
     [L("Pergunte: esse número vem da demanda, da estação ou de um pedido?", "Ask: does this number come from demand, from the station or from one order?"),
      L("Processo é trabalho num pedido; ciclo é o intervalo entre saídas da estação.", "Process is the work on one order; cycle is the interval between a station's outputs.")]),
   lab(L("Ponha todas as estações abaixo do takt de 3 min (20 pedidos por hora) com até R$ 6.000", "Get every station below the 3-minute takt (20 orders an hour) with at most R$ 6,000"),
     "linha",
     {"unidade": "pedidos/h", "demanda": 20, "horas": 7, "orcamento": 6000,
      "estacoes": [
        {"id": "triagem", "nome": L("Triagem", "Sorting"), "cap": 30},
        {"id": "conferencia", "nome": L("Conferência", "Checking"), "cap": 15, "melhorias": [
          {"id": "padrao", "nome": L("Trabalho padronizado com roteiro de conferência", "Standard work with a checking script"), "ganho": 6, "custo": 2000},
          {"id": "segunda", "nome": L("Contratar uma segunda conferente", "Hire a second checker"), "ganho": 15, "custo": 9000}]},
        {"id": "pesagem", "nome": L("Pesagem", "Weighing"), "cap": 24, "paradas": 0.25, "melhorias": [
          {"id": "calibrar", "nome": L("Padrão de calibração e manutenção semanal", "Calibration standard and weekly maintenance"), "ganho": 10, "custo": 3000}]},
        {"id": "emissao", "nome": L("Emissão", "Issuing"), "cap": 40, "melhorias": [
          {"id": "impressora", "nome": L("Impressora térmica mais rápida", "Faster thermal printer"), "ganho": 20, "custo": 6000}]}]},
     [meta(L("Vazão de pelo menos **20 pedidos/h** (todas as estações com ciclo ≤ 3 min)", "Throughput of at least **20 orders/h** (every station with cycle ≤ 3 min)"), ["vazaoMin", 20]),
      meta(L("Gastar no máximo **R$ 6.000**", "Spend at most **R$ 6,000**"), ["custoAte", 6000]),
      meta(L("Não gastar na **Emissão**, que já está bem abaixo do takt", "Don't spend on **Issuing**, which is already well below takt"), ["melhorou", "emissao"], nao=True,
           alerta=L("a Emissão já tem ciclo de 1,5 min; acelerar quem já está abaixo do takt não muda a vazão.", "Issuing already has a 1.5-minute cycle; speeding up a station already below takt doesn't change throughput."))],
     [{"a": "melhorar", "id": "conferencia", "m": "padrao"}, {"a": "melhorar", "id": "pesagem", "m": "calibrar"}],
     L("Em ciclos: triagem 60 ÷ 30 = 2 min; conferência 60 ÷ 15 = **4 min**; pesagem 24 × (1 − 0,25) = 18 por hora, **3,3 min**, por causa das paradas (mura da balança que trava); emissão 1,5 min. Duas passam do takt. O roteiro padronizado leva a conferência a 21/h (2,9 min) por R$ 2.000; o padrão de calibração leva a pesagem para acima de 20/h por R$ 3.000. Total **R$ 5.000** e vazão 20. A segunda conferente resolveria a conferência, mas estoura o orçamento sozinha (R$ 9.000).",
       "In cycles: sorting 60 ÷ 30 = 2 min; checking 60 ÷ 15 = **4 min**; weighing 24 × (1 − 0.25) = 18 an hour, **3.3 min**, because of stoppages (the freezing weighbridge's mura); issuing 1.5 min. Two exceed takt. The standard script takes checking to 21/h (2.9 min) for R$ 2,000; the calibration standard takes weighing above 20/h for R$ 3,000. Total **R$ 5,000** and throughput 20. A second checker would fix checking, but blows the budget on its own (R$ 9,000)."),
     [L("Converta cada capacidade em minutos por pedido (60 ÷ capacidade efetiva) e compare com 3. Lembre das paradas da pesagem.", "Convert each capacity into minutes per order (60 ÷ effective capacity) and compare with 3. Remember weighing's stoppages."),
      L("Duas estações passam do takt. Para cada uma, escolha a melhoria mais barata que resolve.", "Two stations exceed takt. For each one, pick the cheapest improvement that fixes it.")],
     permite=["melhorar", "desfazer"]),
   lab(L("Troque a pilha de 10 por fluxo unitário e veja o tempo de atravessamento cair", "Swap the pile of 10 for single-piece flow and watch lead time fall"),
     "processo",
     {"unidade": "min",
      "raias": [{"id": "balcao", "nome": L("Balcão", "Counter")}, {"id": "financeiro", "nome": L("Financeiro", "Finance")}],
      "etapas": [
        {"id": "receber", "nome": L("Receber o pedido", "Receive the order"), "raia": "balcao", "tipo": "tarefa", "tp": 2, "espera": 3},
        {"id": "conferir", "nome": L("Conferir documentos", "Check documents"), "raia": "balcao", "tipo": "tarefa", "tp": 4, "espera": 5},
        {"id": "boleto", "nome": L("Emitir boleto", "Issue payment slip"), "raia": "financeiro", "tipo": "tarefa", "tp": 3, "espera": 10},
        {"id": "liberar", "nome": L("Liberar a carga", "Release the cargo"), "raia": "balcao", "tipo": "tarefa", "tp": 3, "espera": 5}],
      "ordem": ["receber", "conferir", "boleto", "liberar"],
      "lote": {"n": 10, "max": 10, "intervalo": 3}},
     [meta(L("Lote de no máximo **2** pedidos", "Batch of at most **2** orders"), ["loteAte", 2]),
      meta(L("Tempo de atravessamento (lead time) de até **40 min** para o último pedido do lote", "Lead time of at most **40 min** for the last order in the batch"), ["leadAte", 40])],
     [{"a": "lote", "n": 1}],
     L("Com a pilha de 10 e um pedido a cada 3 minutos (o takt), o primeiro pedido espera 9 × 3 = **27 minutos** só para o lote se formar, antes de qualquer trabalho, e o último ainda espera o lote inteiro ser processado. Em fluxo unitário, o tempo de atravessamento volta aos 35 minutos do processo (5 + 9 + 13 + 8). O lote de 10 existia por causa da caminhada até o financeiro: o jeito Lean é baixar esse setup (boleto emitido no balcão, aviso no sistema), e não esconder a espera dentro de uma pilha.",
       "With the pile of 10 and one order every 3 minutes (the takt), the first order waits 9 × 3 = **27 minutes** just for the batch to form, before any work, and the last still waits for the whole batch to be processed. In single-piece flow, lead time drops back to the process's 35 minutes (5 + 9 + 13 + 8). The batch of 10 existed because of the walk to finance: the Lean way is to lower that setup (slip issued at the counter, a system notification), not to hide the wait inside a pile."),
     [L("Quanto tempo o primeiro pedido espera até a pilha ficar completa?", "How long does the first order wait until the pile is complete?"),
      L("Diminua o lote até o painel mostrar o tempo de atravessamento do processo sem a espera de formação.", "Shrink the batch until the panel shows the process lead time with no formation wait.")],
     permite=["lote"])],
  escolha(L("No Posto de Vacinação do bairro, 70% das pessoas chegam na segunda de manhã; o resto da semana a equipe fica ociosa e, na segunda, a espera passa de 2 horas. O que é heijunka nesse caso?", "At the neighbourhood Vaccination Post, 70% of people arrive on Monday morning; the rest of the week the team is idle and, on Monday, waits exceed 2 hours. What is heijunka in this case?"),
     [(L("Contratar dois vacinadores temporários só para as segundas de manhã, acompanhando o pico da demanda da semana", "Hire two temporary vaccinators just for Monday mornings, following the week's demand peak as it comes"), False,
       L("Isso persegue a demanda com capacidade: pode até ser necessário, mas não nivela nada.", "That chases demand with capacity: it may even be needed, but it levels nothing.")),
      (L("Abrir agendamento com vagas iguais por dia e intercalar tipos de vacina, mantendo uma reserva para urgências", "Open booking with equal slots per day and interleave vaccine types, keeping a reserve for urgent cases"), True,
       L("Isso: nivela volume e mix e preserva capacidade para o que não pode esperar.", "Right: it levels volume and mix and keeps capacity for what can't wait.")),
      (L("Pedir à equipe que trabalhe mais rápido às segundas e compense depois com folga na sexta-feira à tarde", "Ask the team to work faster on Mondays and make up for it later with Friday afternoon off"), False,
       L("Isso é muri na segunda: pressa e sobrecarga, com mais erro, e a irregularidade continua igual.", "That's Monday muri: rush and overburden, with more errors, and the unevenness stays the same."))],
     L("**Heijunka** ataca a mura na origem: distribui volume e mix ao longo do tempo. Contratar para o pico ou acelerar são respostas à irregularidade, não o nivelamento dela.", "**Heijunka** attacks mura at the source: it spreads volume and mix over time. Hiring for the peak or speeding up are responses to unevenness, not levelling of it."),
     [L("Qual opção mexe na chegada, e não na capacidade?", "Which option changes the arrivals, not the capacity?"),
      L("Nivelar é distribuir.", "Levelling is spreading out.")]),
  L("**Takt** é o ritmo do cliente: toda estação com **tempo de ciclo** abaixo dele, **lotes** do menor tamanho que o setup permite e chegada nivelada (**heijunka**). Acelerar no pico não é plano.", "**Takt** is the customer's rhythm: every station with **cycle time** below it, **batches** as small as setup allows and levelled arrivals (**heijunka**). Speeding up at the peak isn't a plan."),
  [escolha(L("Com a nova linha de balsas, a demanda sobe de 140 para 168 pedidos por dia, com os mesmos 420 minutos. O que acontece com o takt?", "With the new ferry line, demand rises from 140 to 168 orders a day, with the same 420 minutes. What happens to takt?"),
     [(L("Cai de 3,0 para 2,5 min: toda estação precisa entregar um pedido a cada 2,5 min ou menos", "It drops from 3.0 to 2.5 min: every station must deliver an order every 2.5 min or less"), True, L("Isso: 420 ÷ 168 = 2,5.", "Right: 420 ÷ 168 = 2.5.")),
      (L("Sobe de 3,0 para 3,6 min, porque cada pedido passa a ter mais tempo de atendimento", "It rises from 3.0 to 3.6 min, because each order gets more service time"), False, L("Mais demanda no mesmo tempo deixa o ritmo mais apertado, não mais folgado.", "More demand in the same time makes the rhythm tighter, not looser.")),
      (L("Continua em 3,0 min, porque o takt depende só do tempo de trabalho de cada atendente", "Stays at 3.0 min, because takt only depends on each attendant's working time"), False, L("O takt vem da demanda: muda quando ela muda.", "Takt comes from demand: it changes when demand does."))],
     L("Takt = tempo disponível ÷ demanda: 420 ÷ 168 = 2,5 min. A estação com ciclo de 2,9 min, que bastava, passa a formar fila.", "Takt = available time ÷ demand: 420 ÷ 168 = 2.5 min. The station with a 2.9-minute cycle, which used to be enough, now forms a queue."),
     [L("Refaça a divisão com a nova demanda.", "Redo the division with the new demand."), L("420 ÷ 168.", "420 ÷ 168.")])],
  resumo=L("Takt de 3 minutos, uma conferência de 4 e uma pilha de 10: a conta mostra por que acelerar no pico não é plano.", "A 3-minute takt, a 4-minute check and a pile of 10: the maths shows why speeding up at the peak isn't a plan.")))

M.append(missao("m08c", 8, L("Lean não é cortar gente", "Lean isn't cutting people"), "otter",
  L("Depois das primeiras melhorias, 18% dos 140 pedidos do dia ainda voltam por erro de cadastro: CNPJ errado, peso em branco. Cada devolução custa 8 minutos de retrabalho e 35 de espera para o cliente. O Davi já fez as contas da economia e quer dispensar o Leo. A Otter leva a equipe inteira ao balcão às 16h, no pico, e pergunta: “se a primeira melhoria custar o emprego de alguém, quem vai nos contar onde está a próxima?”.",
    "After the first improvements, 18% of the day's 140 orders still come back because of registration errors: wrong company number, blank weight. Each return costs 8 minutes of rework and 35 of waiting for the customer. Davi has already done the savings maths and wants to let Leo go. Otter takes the whole team to the counter at 4 pm, at the peak, and asks: “if the first improvement costs someone their job, who's going to tell us where the next one is?”."),
  L("Lean é um sistema de **melhoria contínua com respeito pelas pessoas**. Sem o segundo pedaço, o primeiro para: quem perde o colega na primeira rodada esconde o problema na segunda. A capacidade liberada vai para o crescimento (a nova linha de balsas vem aí), para a próxima melhoria ou para tirar a hora extra, não para o corte.\n"
    "As ferramentas, na ordem em que aparecem:\n"
    "- **Gemba**: o lugar onde o trabalho acontece. Problema se entende vendo, no horário em que dói, com quem faz.\n"
    "- **5 porquês**: perguntar “por quê?” até chegar a uma causa no **processo**. Não é uma cadeia única: cada porquê pode abrir dois ou três ramos, e cada ramo se confirma com dado. Se a resposta final é uma pessoa (“a Bia é desatenta”), a análise parou cedo: por que o processo deixa o erro passar?\n"
    "- **Poka-yoke** (à prova de erro): de **controle**, que impede o erro (o portal não aceita CNPJ com dígito inválido), ou de **alerta**, que avisa na hora (peso declarado 10% diferente do pesado). Cartaz e treinamento não são à prova de erro: dependem de atenção.\n"
    "- **PDCA**: planejar com hipótese e meta mensurável, fazer em pequena escala, checar com dado, agir (padronizar o que deu certo ou ajustar).\n"
    "- **A3**: o PDCA numa folha, nesta sequência: contexto, situação atual com dado, meta, análise de causa, contramedidas, plano e acompanhamento. Solução que aparece antes da causa é palpite.\n"
    "- **Kaizen**: melhoria pequena, frequente, feita por quem faz o trabalho.\n"
    "- **Trabalho padronizado**: o melhor jeito conhecido **hoje**, escrito por quem faz: sequência, tempo de cada passo comparado ao takt e o estoque mínimo entre etapas. Não é engessar. Sem padrão não dá para saber se uma mudança melhorou, e por isso o padrão é o ponto de partida do próximo kaizen.",
    "Lean is a system of **continuous improvement with respect for people**. Without the second part, the first one stops: whoever loses a colleague in round one hides the problem in round two. Freed capacity goes to growth (the new ferry line is coming), the next improvement or ending overtime, not to cuts.\n"
    "The tools, in the order they come up:\n"
    "- **Gemba**: the place where work happens. Problems are understood by seeing them, at the time they hurt, with the people doing the work.\n"
    "- **5 whys**: asking “why?” until you reach a cause in the **process**. It isn't a single chain: each why can open two or three branches, and each branch is confirmed with data. If the final answer is a person (“Bia is careless”), the analysis stopped too early: why does the process let the error through?\n"
    "- **Poka-yoke** (mistake-proofing): **control** types prevent the error (the portal won't accept a company number with an invalid check digit), **warning** types flag it on the spot (declared weight 10% off the weighed one). Posters and training aren't mistake-proofing: they rely on attention.\n"
    "- **PDCA**: plan with a hypothesis and a measurable target, do it on a small scale, check with data, act (standardise what worked or adjust).\n"
    "- **A3**: PDCA on one sheet, in this order: background, current condition with data, target, cause analysis, countermeasures, plan and follow-up. A solution that appears before the cause is a guess.\n"
    "- **Kaizen**: small, frequent improvement made by the people who do the work.\n"
    "- **Standard work**: the best known way **today**, written by those who do it: sequence, time per step compared with takt, and the minimum stock between steps. It isn't a straitjacket. Without a standard you can't tell whether a change improved anything, which is why the standard is the starting point for the next kaizen."),
  [termo(L("Gemba", "Gemba"), L("O lugar real onde o trabalho acontece; é lá que o problema se entende.", "The real place where work happens; that's where a problem is understood.")),
   termo(L("Poka-yoke", "Poka-yoke"), L("Dispositivo ou regra que impede o erro (controle) ou o denuncia na hora (alerta).", "A device or rule that prevents an error (control) or flags it on the spot (warning).")),
   termo(L("Trabalho padronizado", "Standard work"), L("O melhor jeito conhecido hoje, com sequência, tempo e estoque mínimo; base para melhorar.", "The best known way today, with sequence, timing and minimum stock; the basis for improving.")),
   termo(L("A3", "A3"), L("Uma folha que conduz o PDCA: situação atual com dado, causa, contramedidas e acompanhamento.", "One sheet that drives PDCA: current condition with data, cause, countermeasures and follow-up."))],
  [escolha(L("O Davi trouxe os 5 porquês do erro de CNPJ: o pedido voltou → porque o CNPJ estava errado → porque a Bia digitou errado → porque a Bia é desatenta → então, treinar a Bia. O que há de errado com essa análise?", "Davi brought the 5 whys for the company number error: the order came back → because the number was wrong → because Bia typed it wrong → because Bia is careless → so, train Bia. What's wrong with this analysis?"),
     [(L("Faltou chegar ao quinto porquê: com mais uma pergunta sobre a Bia, a análise estaria completa e o treinamento seria a ação certa", "It didn't reach the fifth why: with one more question about Bia, the analysis would be complete and training would be the right action"), False,
       L("O número 5 é uma referência, não a regra. O problema é a direção: a cadeia foi para uma pessoa em vez de ir para o processo.", "The number 5 is a guide, not the rule. The problem is the direction: the chain went to a person instead of the process.")),
      (L("Cadeia única que termina numa pessoa: faltam os ramos do processo (portal sem validação, cópia de pedidos antigos), conferidos com dado", "A single chain ending at a person: it lacks the process branches (portal with no validation, copying old orders), checked with data"), True,
       L("Isso: os erros vêm de vários atendentes e de pedidos feitos pelas transportadoras. A causa está no processo que deixa o erro passar.", "Right: the errors come from several attendants and from orders filed by hauliers. The cause is in the process that lets the error through.")),
      (L("Os 5 porquês não servem para erros de digitação, só para falhas de equipamento; aqui o certo seria um gráfico de Pareto", "The 5 whys don't work for typing errors, only for equipment failures; here a Pareto chart would be the right tool"), False,
       L("Os 5 porquês servem para qualquer problema. O Pareto ajuda a escolher qual problema atacar, não substitui a análise de causa.", "The 5 whys work for any problem. Pareto helps choose which problem to attack; it doesn't replace cause analysis."))],
     L("Bons 5 porquês são uma **árvore**: “por que o CNPJ errado chegou?” abre ramos (portal aceita texto livre; transportadora copia de pedido antigo; ninguém confere o dígito). Cada ramo se confirma com dado (o erro aparece com todos os atendentes?) e termina numa causa que um **poka-yoke** ou um padrão pode bloquear.",
       "Good 5 whys are a **tree**: “why did the wrong number get through?” opens branches (portal accepts free text; haulier copies from an old order; nobody checks the digit). Each branch is confirmed with data (does the error show up with every attendant?) and ends at a cause a **poka-yoke** or a standard can block."),
     [L("Onde termina a cadeia: num processo ou numa pessoa?", "Where does the chain end: at a process or at a person?"),
      L("O erro acontece só com a Bia?", "Does the error only happen with Bia?")]),
   classificar(L("A equipe listou ideias para não errar o cadastro. Quais são poka-yoke de verdade?", "The team listed ideas to stop registration errors. Which are real poka-yoke?"),
     [("controle", L("Poka-yoke de controle (impede)", "Control poka-yoke (prevents)")), ("alerta", L("Poka-yoke de alerta (avisa na hora)", "Warning poka-yoke (flags on the spot)")), ("nao", L("Não é à prova de erro (depende de atenção)", "Not mistake-proofing (relies on attention)"))],
     [(L("O portal não deixa enviar com CNPJ de dígito verificador inválido", "The portal won't submit with an invalid company number check digit"), "controle"),
      (L("O sistema mostra aviso amarelo se o peso declarado difere mais de 10% do pesado", "The system shows a yellow warning if declared weight differs from weighed weight by more than 10%"), "alerta"),
      (L("Cartaz no balcão: “CONFIRA O CNPJ!”", "A poster at the counter: “CHECK THE COMPANY NUMBER!”"), "nao"),
      (L("A balança só libera a etiqueta depois que o peso estabiliza", "The weighbridge only releases the label after the weight stabilises"), "controle"),
      (L("Treinamento anual de atenção para a equipe do balcão", "Annual attention training for the counter team"), "nao"),
      (L("A tela de documentos mostra “5 de 6 anexados” em vermelho até completar", "The documents screen shows “5 of 6 attached” in red until complete"), "alerta")],
     L("**Controle** torna o erro impossível (ou trava o processo até corrigir). **Alerta** deixa passar, mas denuncia no momento em que ainda é barato corrigir. Cartaz e treinamento podem ajudar, mas dependem de alguém lembrar no pico das 16h: não são à prova de erro. Comece pelo controle onde o erro é caro e frequente.",
       "**Control** makes the error impossible (or halts the process until it's fixed). **Warning** lets it through, but flags it at the moment it's still cheap to correct. Posters and training can help, but they rely on someone remembering at the 4 pm peak: they aren't mistake-proofing. Start with control where the error is costly and frequent."),
     [L("A pessoa consegue errar mesmo assim? Se não, é controle.", "Can the person still make the mistake? If not, it's control."),
      L("Se depende de alguém lembrar, não é poka-yoke.", "If it depends on someone remembering, it isn't poka-yoke.")]),
   numero(L("O teste do PDCA com duas transportadoras deu certo e, com a validação no portal, as devoluções caíram de 18% para 4% dos 140 pedidos do dia. Cada devolução custava 8 minutos de retrabalho. Quantos minutos de trabalho por dia foram liberados? Arredonde para inteiro.", "The PDCA test with two hauliers worked and, with portal validation, returns dropped from 18% to 4% of the day's 140 orders. Each return cost 8 minutes of rework. How many minutes of work per day were freed? Round to a whole number."),
     157,
     L("140 × (0,18 − 0,04) × 8 = 140 × 0,14 × 8 = 156,8 ≈ **157 minutos por dia**, pouco mais de um terço dos 420 minutos de uma pessoa. Não “sobra um Leo”: sobra capacidade para absorver o crescimento da nova linha de balsas, tirar a hora extra da Rosa e fazer o próximo kaizen. E o cliente ganha 35 minutos de espera a menos em cada devolução evitada.",
       "140 × (0.18 − 0.04) × 8 = 140 × 0.14 × 8 = 156.8 ≈ **157 minutes a day**, just over a third of one person's 420 minutes. There isn't “a spare Leo”: there's capacity to absorb growth from the new ferry line, end Rosa's overtime and run the next kaizen. And the customer saves 35 minutes of waiting on each return avoided."),
     [L("Quantas devoluções por dia deixaram de acontecer?", "How many returns a day stopped happening?"),
      L("Multiplique essa diferença pelos minutos de retrabalho de cada uma.", "Multiply that difference by the rework minutes of each.")],
     unidade="min", tolerancia=1),
   lab(L("Monte o A3 das devoluções por erro de cadastro: cada anotação na sua seção, e o que não é A3 fora dele", "Build the A3 for registration-error returns: each note in its section, and what isn't A3 left out"),
     "quadro",
     {"titulo": L("A3: pedidos devolvidos por erro de cadastro", "A3: orders returned for registration errors"), "modo": "livre",
      "colunas": [{"id": "pilha", "nome": L("Anotações soltas", "Loose notes")},
                  {"id": "atual", "nome": L("Situação atual (com dado)", "Current condition (with data)")},
                  {"id": "causa", "nome": L("Análise de causa", "Cause analysis")},
                  {"id": "contra", "nome": L("Contramedidas e teste", "Countermeasures and test")},
                  {"id": "acomp", "nome": L("Acompanhamento", "Follow-up")},
                  {"id": "fora", "nome": L("Fora do A3", "Not in the A3")}],
      "cartoes": [
        {"id": "c1", "texto": L("18% dos 140 pedidos do dia voltam por erro de cadastro (medido por 2 semanas)", "18% of the day's 140 orders come back for registration errors (measured over 2 weeks)"), "col": "pilha"},
        {"id": "c2", "texto": L("Cada devolução custa 8 min de retrabalho e 35 min de espera do cliente", "Each return costs 8 min of rework and 35 min of customer waiting"), "col": "pilha"},
        {"id": "c3", "texto": L("O portal aceita CNPJ em texto livre, sem conferir o dígito verificador", "The portal accepts the company number as free text, without checking the check digit"), "col": "pilha"},
        {"id": "c4", "texto": L("Transportadoras copiam peso e CNPJ de pedidos antigos (visto em 30 pedidos)", "Hauliers copy weight and company number from old orders (seen in 30 orders)"), "col": "pilha"},
        {"id": "c5", "texto": L("Validar o dígito e puxar os dados do cadastro no portal; testar com 2 transportadoras por 2 semanas", "Validate the digit and pull registration data into the portal; test with 2 hauliers for 2 weeks"), "col": "pilha"},
        {"id": "c6", "texto": L("Gráfico semanal da % devolvida, por causa, durante 8 semanas; dono: Bia", "Weekly chart of % returned, by cause, for 8 weeks; owner: Bia"), "col": "pilha"},
        {"id": "c7", "texto": L("Dispensar o Leo com a capacidade liberada", "Let Leo go with the freed capacity"), "col": "pilha"},
        {"id": "c8", "texto": L("A Bia é desatenta", "Bia is careless"), "col": "pilha"}]},
     [meta(L("Pôr na **situação atual** os fatos medidos do problema", "Put the problem's measured facts in **current condition**"), ["todosEm", {"c1": "atual", "c2": "atual"}]),
      meta(L("Pôr na **análise de causa** as causas confirmadas no processo", "Put the causes confirmed in the process in **cause analysis**"), ["todosEm", {"c3": "causa", "c4": "causa"}]),
      meta(L("Separar **contramedida com teste** de **acompanhamento**", "Separate **countermeasure with test** from **follow-up**"), ["todosEm", {"c5": "contra", "c6": "acomp"}]),
      meta(L("Deixar **fora do A3** o que é culpa ou corte, não causa nem contramedida", "Leave **out of the A3** what is blame or cuts, not cause or countermeasure"), ["todosEm", {"c7": "fora", "c8": "fora"}])],
     [{"a": "mover", "id": "c1", "col": "atual"}, {"a": "mover", "id": "c2", "col": "atual"}, {"a": "mover", "id": "c3", "col": "causa"}, {"a": "mover", "id": "c4", "col": "causa"},
      {"a": "mover", "id": "c5", "col": "contra"}, {"a": "mover", "id": "c6", "col": "acomp"}, {"a": "mover", "id": "c7", "col": "fora"}, {"a": "mover", "id": "c8", "col": "fora"}],
     L("O A3 conta uma história que se confere: **fato medido** (18%, 8 e 35 min) → **causa no processo**, com evidência (portal sem validação, cópia de pedidos antigos) → **contramedida testada em pequena escala** → **acompanhamento com dono e prazo**. “A Bia é desatenta” é culpa, não causa: não explica por que o erro aparece com todos. “Dispensar o Leo” não ataca causa nenhuma e mata o próximo A3.",
       "The A3 tells a story you can check: **measured fact** (18%, 8 and 35 min) → **cause in the process**, with evidence (portal without validation, copying old orders) → **countermeasure tested on a small scale** → **follow-up with an owner and a deadline**. “Bia is careless” is blame, not cause: it doesn't explain why the error shows up with everyone. “Let Leo go” attacks no cause at all and kills the next A3."),
     [L("Fato com número vai para a situação atual; explicação com evidência vai para a causa.", "A fact with a number goes in current condition; an explanation with evidence goes in cause."),
      L("Dois cartões não ajudam a resolver o problema: um aponta uma pessoa, o outro corta outra.", "Two cards don't help solve the problem: one points at a person, the other cuts another.")],
     permite=["mover"])],
  escolha(L("Na lavanderia do Hospital Ribeirinho, um kaizen da equipe reorganizou as máquinas e liberou 2 horas por dia de cada uma das 4 lavadeiras. A diretoria propõe cortar uma vaga. Qual resposta preserva a melhoria contínua?", "At Riverside Hospital's laundry, a team kaizen reorganised the machines and freed 2 hours a day for each of the 4 laundry workers. Management proposes cutting a post. Which answer preserves continuous improvement?"),
     [(L("Cortar a vaga logo, porque a economia comprova o valor do kaizen e justifica os próximos projetos de melhoria", "Cut the post straight away, because the savings prove the kaizen's value and justify the next improvement projects"), False,
       L("A equipe que fez a melhoria aprende que melhorar custa emprego. O próximo kaizen não acontece.", "The team that made the improvement learns that improving costs jobs. The next kaizen won't happen.")),
      (L("Redirecionar as horas para demanda reprimida (enxoval da nova ala) e para o próximo kaizen, combinado antes com a equipe", "Redirect the hours to pent-up demand (linen for the new wing) and the next kaizen, agreed with the team beforehand"), True,
       L("Isso: a capacidade liberada vira crescimento e mais melhoria, e a confiança da equipe se mantém.", "Right: freed capacity becomes growth and more improvement, and the team's trust holds.")),
      (L("Manter tudo como está e deixar as 8 horas livres sem destino, para não mexer no clima da equipe", "Keep everything as it is and leave the 8 freed hours unassigned, so as not to upset the team's mood"), False,
       L("Capacidade sem destino vira espera e o ganho evapora. O respeito está em usar bem as horas, com a equipe.", "Capacity with no purpose becomes waiting and the gain evaporates. Respect lies in using the hours well, with the team."))],
     L("Respeito pelas pessoas não é deixar tudo igual: é **dar destino à capacidade liberada** sem punir quem melhorou. Se uma redução de quadro for inevitável, ela se faz por saída natural, nunca como prêmio do kaizen.", "Respect for people isn't leaving everything the same: it's **giving freed capacity a purpose** without punishing those who improved. If a headcount reduction is unavoidable, it happens through natural attrition, never as the kaizen's reward."),
     [L("O que a equipe aprende com cada opção?", "What does the team learn from each option?"),
      L("Hora liberada sem destino vira o quê?", "What do freed hours with no purpose turn into?")]),
  L("Melhoria contínua mora no **gemba**, segue o **PDCA** e cabe num **A3**. Procure causas em **árvore** até o processo, blinde com **poka-yoke**, **padronize** o que funcionou e reinvista a capacidade liberada, sem cortar quem melhorou.", "Continuous improvement lives in the **gemba**, follows **PDCA** and fits on an **A3**. Look for causes as a **tree** down to the process, guard with **poka-yoke**, **standardise** what worked and reinvest freed capacity, without cutting those who improved."),
  [escolha(L("Por que o trabalho padronizado vem antes do próximo kaizen?", "Why does standard work come before the next kaizen?"),
     [(L("Porque, sem um jeito padrão de referência, não dá para saber se uma mudança melhorou ou só variou", "Because without a standard reference way, you can't tell whether a change improved things or just varied"), True, L("Isso: o padrão é a linha de base da melhoria.", "Right: the standard is the improvement's baseline.")),
      (L("Porque o padrão congela o processo e impede que alguém mude o jeito de trabalhar sem autorização", "Because the standard freezes the process and stops anyone changing the way of working without authorisation"), False, L("O padrão é o melhor jeito de hoje, feito para ser melhorado.", "The standard is today's best way, made to be improved.")),
      (L("Porque o padrão é escrito pela gerência e serve para cobrar produtividade individual da equipe", "Because the standard is written by management and serves to demand individual productivity from the team"), False, L("Quem escreve o padrão é quem faz, e ele não é ferramenta de cobrança.", "Whoever does the work writes the standard, and it isn't a tool for pressure."))],
     L("Sem padrão, cada um faz de um jeito e qualquer resultado pode ser variação. Com padrão, a mudança se testa contra uma referência.", "Without a standard, everyone does it their own way and any result could be variation. With a standard, change is tested against a reference."),
     [L("Como comparar antes e depois sem um “antes” estável?", "How do you compare before and after without a stable “before”?"), L("Padrão é linha de base.", "Standard is baseline.")])],
  resumo=L("O erro de cadastro cai de 18% para 4%, e a equipe descobre que a capacidade liberada não é para dispensar o Leo.", "Registration errors drop from 18% to 4%, and the team finds out that freed capacity isn't for letting Leo go."),
  aparte=("davi", L("Somando as vias que cortamos e as devoluções que vão sumir, sobra quase uma pessoa. Dispensamos o Leo e economizamos R$ 3.800 por mês!", "Adding up the copies we cut and the returns that will disappear, almost one person is spare. We let Leo go and save R$ 3,800 a month!"))))

# ======================= Mundo 9 · Quality =======================
LIB20 = [38, 44, 36, 42, 47, 39, 35, 41, 45, 37, 43, 40, 34, 76, 38, 44, 39, 36, 42, 52]  # tempo médio de liberação (min), dias 1 a 20
ERR_P = [9, 10, 8, 11, 9, 9, 11, 7, 18, 8, 14, 10, 10, 8, 9]                            # pedidos com erro por dia
VOL_P = [150, 180, 120, 200, 160, 140, 170, 130, 200, 150, 90, 160, 180, 140, 170]      # pedidos no dia
RECL = [33, 27, 35, 27, 32, 26, 34, 26, 32, 29, 32, 27, 38, 42, 39, 43, 39, 41, 38, 42]  # reclamações por semana
PASS = [3.0] * 12 + [4.0] * 8                                                           # mil passageiros por semana

M.append(missao("m09a", 9, L("Ruído ou sinal?", "Noise or signal?"), "otter",
  L("Na Balança e laboratório, a Otter abre a planilha dos últimos 20 dias de tempo médio de liberação. No dia 14 deu 76 minutos: o sistema de tarifas ficou duas horas fora do ar. Ontem, dia 20, deu 52, e o Davi já marcou um treinamento para todo mundo amanhã cedo. Antes de qualquer coisa, a Otter pergunta como o tempo é anotado. O Caio anota quando pega o papel; a Rosa, quando o cliente chega ao balcão.",
    "At the Weighbridge and lab, Otter opens the spreadsheet with the last 20 days of average release time. Day 14 hit 76 minutes: the tariff system was down for two hours. Yesterday, day 20, it was 52, and Davi has already booked training for everyone tomorrow morning. Before anything else, Otter asks how the time is recorded. Caio notes it when he picks up the paper; Rosa, when the customer reaches the counter."),
  L("Todo processo varia. A pergunta útil é **que tipo de variação** é essa:\n"
    "- **Causa comum**: o ruído do próprio sistema, muitas pequenas causas somadas. Fica dentro de uma faixa previsível. Reagir a cada ponto não ajuda; para melhorar, é preciso **mudar o sistema**.\n"
    "- **Causa especial**: algo identificável que mudou (sistema fora do ar, atendente novo, balança quebrada). Aparece como **sinal** e pede investigação daquele evento.\n"
    "O **gráfico de execução** põe os dados na ordem do tempo, com a mediana, e já mostra tendências. O **gráfico de controle de valores individuais (XmR)** acrescenta limites calculados dos próprios dados:\n"
    "- **Amplitude móvel** AM = |xᵢ − xᵢ₋₁|. Limites = média ± **2,66 × AM média** (2,66 = 3 ÷ 1,128, a constante que converte AM em desvio-padrão).\n"
    "- O gráfico de amplitudes tem limite superior 3,267 × AM média.\n"
    "- Use pelo menos 15 a 20 pontos e tire do cálculo os pontos com causa especial já conhecida, senão eles alargam os limites.\n"
    "**Limite de controle** é a **voz do processo**: o que ele entrega hoje. **Especificação ou meta** é a **voz do cliente**: o que se quer. Nunca desenhe a meta como se fosse limite. Um processo pode estar estável e, mesmo assim, estourar a meta com frequência: aí o problema é o sistema, e treinar todo mundo por causa de um dia não muda nada.\n"
    "Dois erros simétricos: tratar ruído como sinal (mexer à toa, o ajuste excessivo da próxima missão) e tratar sinal como ruído (perder o aviso).\n"
    "Antes do gráfico vem o dado. Sem **definição operacional** (o que conta, quando o relógio começa e para, quem registra, em que unidade), o gráfico desenha a diferença entre o Caio e a Rosa, não o processo.",
    "Every process varies. The useful question is **what kind of variation** it is:\n"
    "- **Common cause**: the system's own noise, many small causes added up. It stays within a predictable band. Reacting to each point doesn't help; to improve, you need to **change the system**.\n"
    "- **Special cause**: something identifiable that changed (system down, new attendant, broken weighbridge). It shows up as a **signal** and calls for investigating that event.\n"
    "A **run chart** puts the data in time order, with the median, and already shows trends. An **individuals control chart (XmR)** adds limits computed from the data itself:\n"
    "- **Moving range** MR = |xᵢ − xᵢ₋₁|. Limits = mean ± **2.66 × average MR** (2.66 = 3 ÷ 1.128, the constant that turns MR into a standard deviation).\n"
    "- The range chart has an upper limit of 3.267 × average MR.\n"
    "- Use at least 15 to 20 points and leave out of the calculation points with a known special cause, or they widen the limits.\n"
    "A **control limit** is the **voice of the process**: what it delivers today. A **specification or target** is the **voice of the customer**: what is wanted. Never draw the target as if it were a limit. A process can be stable and still miss the target often: then the problem is the system, and training everyone because of one day changes nothing.\n"
    "Two mirror-image mistakes: treating noise as a signal (tinkering for nothing, the over-adjustment of the next mission) and treating a signal as noise (missing the warning).\n"
    "Data comes before the chart. Without an **operational definition** (what counts, when the clock starts and stops, who records it, in what unit), the chart draws the difference between Caio and Rosa, not the process."),
  [termo(L("Causa comum", "Common cause"), L("Variação própria do sistema, dentro de limites previsíveis; só diminui mudando o sistema.", "The system's own variation, within predictable limits; it only shrinks by changing the system.")),
   termo(L("Causa especial", "Special cause"), L("Algo identificável que mudou e aparece como sinal no gráfico.", "Something identifiable that changed and shows up as a signal on the chart.")),
   termo(L("Limite de controle", "Control limit"), L("Faixa calculada dos dados (voz do processo); diferente de meta ou especificação (voz do cliente).", "A band computed from the data (voice of the process); different from a target or specification (voice of the customer).")),
   termo(L("Definição operacional", "Operational definition"), L("Regra exata de como medir: o que conta, início e fim, quem registra e unidade.", "The exact rule for measuring: what counts, start and end, who records, and unit."))],
  [escolha(L("Antes de montar o gráfico, a Otter descobriu que o Caio começa a contar o tempo quando pega o papel e a Rosa quando o cliente chega ao balcão. O que fazer?", "Before building the chart, Otter found that Caio starts timing when he picks up the paper and Rosa when the customer reaches the counter. What should be done?"),
     [(L("Montar o gráfico assim mesmo, porque com 20 dias de dados as diferenças entre os dois atendentes se compensam na média final", "Build the chart anyway, because with 20 days of data the differences between the two attendants cancel out in the final average"), False,
       L("Não se compensam: os dias com mais pedidos da Rosa vão parecer piores. O gráfico mostraria a escala de quem atendeu.", "They don't cancel out: days with more of Rosa's orders will look worse. The chart would show the staff rota.")),
      (L("Combinar uma definição operacional (o relógio começa no registro do pedido no sistema) e marcar a data da mudança na série", "Agree an operational definition (the clock starts when the order is logged in the system) and mark the date of the change in the series"), True,
       L("Isso: mesma regra para todos, de preferência um registro automático, e a troca marcada para não ser confundida com melhoria.", "Right: the same rule for everyone, preferably an automatic timestamp, and the switch marked so it isn't mistaken for an improvement.")),
      (L("Usar só os dados do Caio, que anota sempre do mesmo jeito, e descartar os da Rosa para o gráfico ficar limpo e comparável", "Use only Caio's data, since he always records the same way, and discard Rosa's so the chart looks clean and comparable"), False,
       L("Metade dos pedidos some e a definição do Caio nem é a que o cliente sente: o cliente começa a esperar quando chega.", "Half the orders vanish, and Caio's definition isn't even what the customer feels: the customer starts waiting on arrival."))],
     L("Dado confiável vem de uma **definição operacional** comum, de preferência registrada pelo sistema, e não pela memória. Quando a definição muda, a série ganha uma marca: senão, a mudança de régua parece mudança de processo.",
       "Reliable data comes from a shared **operational definition**, ideally recorded by the system rather than by memory. When the definition changes, the series gets a marker: otherwise, a change of ruler looks like a change of process."),
     [L("O que exatamente está sendo medido em cada caso?", "What exactly is being measured in each case?"),
      L("Quando começa a espera do ponto de vista do cliente?", "When does waiting start from the customer's point of view?")]),
   numero(L("Num gráfico XmR do tempo de pesagem, a média é 38 min e as amplitudes móveis de uma semana foram 4, 7, 5, 9, 3 e 8. Qual é o limite superior de controle? Responda em minutos, com uma casa decimal.", "On an XmR chart of weighing time, the mean is 38 min and one week's moving ranges were 4, 7, 5, 9, 3 and 8. What is the upper control limit? Answer in minutes, to one decimal place."),
     54.0,
     L("AM média = (4+7+5+9+3+8) ÷ 6 = 36 ÷ 6 = 6. LSC = 38 + 2,66 × 6 = 38 + 15,96 = **54,0 min** (e LIC = 38 − 15,96 = 22,0). Na prática, use 20 ou mais pontos: com seis amplitudes, os limites ainda são provisórios.",
       "Average MR = (4+7+5+9+3+8) ÷ 6 = 36 ÷ 6 = 6. UCL = 38 + 2.66 × 6 = 38 + 15.96 = **54.0 min** (and LCL = 38 − 15.96 = 22.0). In practice, use 20 or more points: with six ranges, the limits are still provisional."),
     [L("Comece pela média das amplitudes móveis.", "Start with the average of the moving ranges."),
      L("LSC = média + 2,66 × AM média.", "UCL = mean + 2.66 × average MR.")],
     unidade="min", tolerancia=0.1),
   classificar(L("Na reunião aparecem vários números com linha no gráfico. Quais são voz do processo e quais são voz do cliente?", "Several numbers with lines on the chart come up at the meeting. Which are the voice of the process and which the voice of the customer?"),
     [("processo", L("Voz do processo", "Voice of the process")), ("cliente", L("Voz do cliente (meta, especificação)", "Voice of the customer (target, specification)"))],
     [(L("Limite superior de 56 min, calculado dos dados dos 20 dias, sem o dia 14", "Upper limit of 56 min, computed from the 20 days of data, leaving out day 14"), "processo"),
      (L("Contrato com a Cooperativa: liberar em até 45 min", "Contract with the Cooperative: release within 45 min"), "cliente"),
      (L("Média de 40,6 min dos dias sem causa especial", "Mean of 40.6 min for days without a special cause"), "processo"),
      (L("Meta da diretoria: 90% das liberações em até 50 min", "Management target: 90% of releases within 50 min"), "cliente"),
      (L("Norma da balança: erro máximo de ±0,5% do peso", "Weighbridge standard: maximum error of ±0.5% of the weight"), "cliente"),
      (L("Limite inferior de 25 min, calculado dos mesmos dados", "Lower limit of 25 min, computed from the same data"), "processo")],
     L("Limites e média saem **dos dados**: dizem o que o processo faz. Meta, contrato e norma saem **de fora**: dizem o que alguém quer. Os dois se comparam (o processo é capaz de cumprir a meta?), mas nunca se trocam. Pôr a meta de 45 no lugar do limite faria metade dos dias normais virar “alarme”.",
       "Limits and mean come **from the data**: they say what the process does. Targets, contracts and standards come **from outside**: they say what someone wants. The two are compared (is the process capable of meeting the target?), but never swapped. Putting the 45 target in place of the limit would turn half the normal days into “alarms”."),
     [L("O número foi calculado dos dados ou decidido por alguém?", "Was the number computed from the data or decided by someone?"),
      L("Contrato, meta e norma vêm de fora do processo.", "Contracts, targets and standards come from outside the process.")]),
   lab(L("Monte o gráfico XmR dos 20 dias, separe o que é sinal do que é ruído e decida sobre o dia de ontem", "Build the XmR chart for the 20 days, separate signal from noise and decide about yesterday"),
     "controle",
     {"unidade": "min", "tipo_grafico": "i", "pontos": LIB20, "rotulos": _sem(20), "espec": {"lse": 45}, "nao_negativo": True, "especiais": [14]},
     [meta(L("Calcular os limites do gráfico", "Compute the chart's limits"), ["calculou"]),
      meta(L("Marcar como causa especial **só** o dia que tem sinal", "Mark as special cause **only** the day that shows a signal"), ["marcouCertas"]),
      meta(L("Decidir **não mexer** no processo por causa do dia de ontem", "Decide **not to tamper** with the process because of yesterday"), ["decidiu", "nao_mexer"]),
      meta(L("Não ajustar o processo inteiro por causa de um ponto", "Don't adjust the whole process because of one point"), ["decidiu", "ajustar"], nao=True,
           alerta=L("ajustar o processo por causa de um ponto dentro dos limites é reagir a ruído: a variação aumenta.", "adjusting the process because of a point within the limits is reacting to noise: variation increases."))],
     [{"a": "calcular"}, {"a": "marcar", "i": 14, "v": True}, {"a": "calcular"}, {"a": "decidir", "v": "nao_mexer"}],
     L("Com os 20 dias, a média é 42,4 e o LSC 67,6: o dia 14 (76 min, sistema fora do ar) está fora e é causa especial conhecida. Tirando-o do cálculo, média **40,6**, AM média 5,8 e limites **25,3 a 56,0 min**. Ontem (52) está dentro dos limites, sem sequência nem tendência: é ruído. Treinar todo mundo por causa dele não muda o sistema. O que o gráfico mostra é outra coisa: a meta de 45 fica dentro da faixa normal, então dias acima de 45 vão continuar acontecendo sem nada de especial. Isso é problema de **sistema** (capacidade), que se resolve redesenhando o processo, não reagindo a um dia.",
       "With all 20 days, the mean is 42.4 and the UCL 67.6: day 14 (76 min, system down) is outside and is a known special cause. Leaving it out of the calculation, mean **40.6**, average MR 5.8 and limits **25.3 to 56.0 min**. Yesterday (52) is within the limits, with no run or trend: it's noise. Training everyone because of it doesn't change the system. What the chart does show is something else: the 45 target sits inside the normal band, so days above 45 will keep happening with nothing special going on. That's a **system** problem (capability), solved by redesigning the process, not by reacting to one day."),
     [L("Calcule com todos os pontos e veja qual fica fora. Ele tem causa conhecida?", "Calculate with all the points and see which falls outside. Does it have a known cause?"),
      L("Marque só esse, recalcule e veja onde fica o dia 20. A linha da meta não é limite.", "Mark only that one, recalculate and see where day 20 lands. The target line isn't a limit.")],
     permite=["calcular", "marcar", "decidir"])],
  escolha(L("A Padaria Maré vendeu ontem 15% menos pão que a média, e o dono quer mudar a receita hoje mesmo. O gráfico XmR das vendas dos últimos 30 dias mostra o ponto de ontem dentro dos limites, sem sequência nem tendência. O que você diria?", "Maré Bakery sold 15% less bread than average yesterday, and the owner wants to change the recipe today. The XmR chart of the last 30 days of sales shows yesterday within the limits, with no run or trend. What would you say?"),
     [(L("Mudar a receita já, porque uma queda de 15% num dia só é grande demais para ser acaso", "Change the recipe now, because a 15% drop in a single day is too big to be chance"), False,
       L("“Grande” se mede contra os limites do próprio processo, e eles dizem que 15% está dentro do normal dessa padaria.", "“Big” is measured against the process's own limits, and they say 15% is within normal for this bakery.")),
      (L("Esperar mais três dias de queda antes de mexer na receita, só para garantir que não é sorte", "Wait for three more days of decline before touching the recipe, just to make sure it isn't luck"), False,
       L("Três dias não é uma regra de sinal. O critério é sair dos limites, 8 seguidos do mesmo lado ou 6 em tendência.", "Three days isn't a signal rule. The criterion is going outside the limits, 8 in a row on one side, or 6 trending.")),
      (L("É ruído: não reaja ao dia; se o objetivo é vender mais, mude o sistema e confira no gráfico se a média sobe", "It's noise: don't react to the day; if the goal is to sell more, change the system and check on the chart whether the mean rises"), True,
       L("Isso: um ponto dentro dos limites não explica nada. Melhorar é uma decisão sobre o sistema, avaliada pela série.", "Right: one point within the limits explains nothing. Improving is a decision about the system, judged by the series."))],
     L("Mesmo raciocínio do dia 20: dentro dos limites e sem padrão é **causa comum**. Mudanças podem ser boas ideias, mas como projeto de melhoria do sistema, não como reação a um ponto.", "Same reasoning as day 20: within the limits with no pattern is **common cause**. Changes may be good ideas, but as a system improvement project, not a reaction to one point."),
     [L("O que os limites dizem sobre o ponto de ontem?", "What do the limits say about yesterday's point?"),
      L("Reagir a ruído é o quê?", "What is reacting to noise?")]),
  L("Antes de reagir a um número, olhe a **série**. Dentro dos limites e sem padrão é ruído: mude o sistema, não reaja ao dia. Fora ou com padrão é sinal: investigue. **Limite** é voz do processo, **meta** é voz do cliente, e dado sem **definição operacional** não serve para nenhum dos dois.", "Before reacting to a number, look at the **series**. Within limits with no pattern is noise: change the system, don't react to the day. Outside or patterned is a signal: investigate. A **limit** is the voice of the process, a **target** the voice of the customer, and data without an **operational definition** serves neither."),
  [escolha(L("O processo está estável, mas 30% dos dias passam da meta do contrato. O que isso quer dizer?", "The process is stable, but 30% of days exceed the contract target. What does that mean?"),
     [(L("Que há causas especiais em 30% dos dias, e cada um desses dias precisa de uma investigação própria", "That there are special causes on 30% of days, and each of those days needs its own investigation"), False, L("Estável quer dizer sem sinais: esses dias são o ruído normal do sistema.", "Stable means no signals: those days are the system's normal noise.")),
      (L("Que o processo é previsível, mas não é capaz de cumprir a meta: é preciso mudar o sistema", "That the process is predictable but not capable of meeting the target: the system needs to change"), True, L("Isso: controle e capacidade são perguntas diferentes.", "Right: control and capability are different questions.")),
      (L("Que a meta deve virar o novo limite de controle, para o gráfico mostrar os dias que precisam de ação", "That the target should become the new control limit, so the chart shows the days that need action"), False, L("Meta nunca vira limite: o limite vem dos dados.", "A target never becomes a limit: limits come from the data."))],
     L("Estável é previsível, não necessariamente bom. Se a faixa normal passa da meta, a resposta é mudar o sistema.", "Stable means predictable, not necessarily good. If the normal band goes past the target, the answer is to change the system."),
     [L("Estável quer dizer sem o quê?", "Stable means without what?"), L("Controle x capacidade.", "Control vs capability.")])],
  resumo=L("Ontem a liberação levou 52 minutos e o Davi quer treinar todo mundo. O gráfico de controle diz que foi ruído; o dia 14 é que foi sinal.", "Yesterday release took 52 minutes and Davi wants to train everyone. The control chart says it was noise; day 14 was the signal."),
  aparte=("davi", L("Ontem a média foi 52 minutos, sete acima da meta! Já marquei treinamento para a equipe toda amanhã às 7h.", "Yesterday's average was 52 minutes, seven over the target! I've already booked training for the whole team tomorrow at 7 am."))))

M.append(missao("m09b", 9, L("Não mexa no ruído", "Don't touch the noise"), "davi",
  L("Todo dia de manhã, o Davi confere a balança com o peso-padrão de 1.000 kg. Se ontem deu +2 kg, ele tira 2 kg no ajuste; se deu −1, põe 1. Depois de um mês fazendo isso, a dispersão dos erros aumentou em vez de cair. No balcão, outra planilha: pedidos com erro por dia. O dia 9 bateu o recorde, 18 erros, e o Davi quer uma investigação só dele. A Otter pede que ele olhe também quantos pedidos houve em cada dia.",
    "Every morning, Davi checks the weighbridge with the 1,000 kg reference weight. If yesterday read +2 kg, he takes 2 kg off in the adjustment; if it read −1, he adds 1. After a month of this, the spread of errors grew instead of shrinking. At the counter, another spreadsheet: orders with errors per day. Day 9 set the record, 18 errors, and Davi wants an investigation just for it. Otter asks him to also look at how many orders there were each day."),
  L("**Ajuste excessivo** é corrigir o processo a cada ponto de ruído. Cada correção soma ao erro de amanhã o ruído de ontem, com sinal trocado: num processo estável, ajustar sempre pelo último desvio aumenta o desvio-padrão em cerca de 41% (fator √2), como no experimento do funil de Deming. Regra prática: **só se ajusta com sinal**.\n"
    "**Regras de sinal** usadas aqui (simplificadas das regras de Western Electric e de Nelson):\n"
    "- **1 ponto fora** dos limites de controle.\n"
    "- **8 seguidos** do mesmo lado da média.\n"
    "- **6 seguidos** subindo ou descendo.\n"
    "Mais regras pegam sinais menores, mas também dão mais alarme falso. Combine o conjunto antes de olhar o gráfico.\n"
    "**Gráficos por atributo** contam ocorrências e precisam do volume:\n"
    "- **p**: proporção de itens defeituosos (pedidos com erro ÷ pedidos). Limites por ponto: p̄ ± 3√(p̄(1 − p̄)/n). Dia com pouco volume tem faixa mais larga.\n"
    "- **u**: defeitos por unidade de exposição (reclamações por 1.000 passageiros). Limites: ū ± 3√(ū/n).\n"
    "Contagem não é taxa: o dia com mais erros pode simplesmente ser o dia com mais pedidos.\n"
    "**Capacidade** compara o processo com a especificação: **Cp** = (LSE − LIE) ÷ 6σ é o potencial, como se estivesse centrado; **Cpk** = menor entre (LSE − μ) e (μ − LIE), dividido por 3σ, é o real. Do XmR, σ ≈ AM média ÷ 1,128. Referência comum: Cpk ≥ 1,33. Atenção: **capacidade só vale com processo estável**. Num processo com sinais, a média e o σ de amanhã são desconhecidos, e o Cpk não prevê nada.",
    "**Over-adjustment** (tampering) is correcting the process at every point of noise. Each correction adds yesterday's noise, sign flipped, to tomorrow's error: in a stable process, always adjusting by the last deviation increases the standard deviation by about 41% (a factor of √2), as in Deming's funnel experiment. Rule of thumb: **only adjust on a signal**.\n"
    "**Signal rules** used here (simplified from the Western Electric and Nelson rules):\n"
    "- **1 point outside** the control limits.\n"
    "- **8 in a row** on the same side of the mean.\n"
    "- **6 in a row** rising or falling.\n"
    "More rules catch smaller signals, but also raise more false alarms. Agree the set before looking at the chart.\n"
    "**Attribute charts** count occurrences and need the volume:\n"
    "- **p**: proportion of defective items (orders with errors ÷ orders). Limits per point: p̄ ± 3√(p̄(1 − p̄)/n). A low-volume day has a wider band.\n"
    "- **u**: defects per unit of exposure (complaints per 1,000 passengers). Limits: ū ± 3√(ū/n).\n"
    "A count isn't a rate: the day with the most errors may simply be the day with the most orders.\n"
    "**Capability** compares the process with the specification: **Cp** = (USL − LSL) ÷ 6σ is the potential, as if centred; **Cpk** = the smaller of (USL − μ) and (μ − LSL), divided by 3σ, is the actual. From the XmR, σ ≈ average MR ÷ 1.128. A common reference: Cpk ≥ 1.33. Careful: **capability only holds for a stable process**. In a process with signals, tomorrow's mean and σ are unknown, and Cpk predicts nothing."),
  [termo(L("Ajuste excessivo", "Over-adjustment"), L("Corrigir o processo a cada ponto de ruído; aumenta a variação.", "Correcting the process at every point of noise; it increases variation.")),
   termo(L("Gráfico p e gráfico u", "p chart and u chart"), L("p: proporção de itens defeituosos; u: defeitos por unidade de exposição. Ambos com limites pelo volume.", "p: proportion of defective items; u: defects per unit of exposure. Both with limits based on volume.")),
   termo(L("Cp e Cpk", "Cp and Cpk"), L("Capacidade potencial (centrado) e real (com a média onde está); só valem com processo estável.", "Potential capability (centred) and actual (with the mean where it is); only valid for a stable process.")),
   termo(L("Regras de sinal", "Signal rules"), L("Critérios combinados antes: ponto fora, 8 do mesmo lado, 6 em tendência.", "Criteria agreed in advance: point outside, 8 on one side, 6 trending."))],
  [escolha(L("Depois de um mês ajustando a balança todo dia pelo erro do dia anterior, a dispersão aumentou. Por quê?", "After a month adjusting the weighbridge every day by the previous day's error, the spread grew. Why?"),
     [(L("Porque cada ajuste soma o ruído de ontem, com sinal trocado, ao ruído de hoje, e a variação cresce", "Because each adjustment adds yesterday's noise, sign flipped, to today's noise, and variation grows"), True,
       L("Isso: num processo estável, ajustar pelo último desvio aumenta o desvio-padrão em cerca de 41%.", "Right: in a stable process, adjusting by the last deviation raises the standard deviation by about 41%.")),
      (L("Porque o Davi ajustava pouco: se corrigisse o dobro do erro de cada dia, a balança voltaria ao zero mais depressa", "Because Davi adjusted too little: if he corrected double each day's error, the weighbridge would return to zero faster"), False,
       L("Corrigir o dobro piora ainda mais: o processo passa a oscilar de um lado para o outro.", "Correcting double makes it even worse: the process starts swinging from side to side.")),
      (L("Porque a balança estava com defeito desde o começo, e os ajustes diários apenas atrasaram a descoberta do problema", "Because the weighbridge was faulty from the start, and the daily adjustments only delayed discovering the problem"), False,
       L("Se houvesse defeito, apareceria como sinal. A dispersão cresceu justamente depois dos ajustes, que são a causa.", "If there were a fault, it would show as a signal. The spread grew precisely after the adjustments, which are the cause."))],
     L("Ruído não se corrige ponto a ponto. Ajuste só com **sinal** (ponto fora, sequência, tendência) ou com evidência de que a média saiu do lugar, e uma vez só, não todo dia.", "Noise isn't corrected point by point. Adjust only on a **signal** (point outside, run, trend) or with evidence that the mean has moved, and once, not every day."),
     [L("O erro de ontem diz alguma coisa sobre o erro de amanhã num processo estável?", "Does yesterday's error say anything about tomorrow's in a stable process?"),
      L("O ajuste mexe na média de amanhã com base num ruído que não se repete.", "The adjustment moves tomorrow's mean based on noise that won't repeat.")]),
   classificar(L("Com as regras combinadas (ponto fora, 8 do mesmo lado, 6 em tendência), o que é sinal e o que é ruído?", "With the agreed rules (point outside, 8 on one side, 6 trending), what is signal and what is noise?"),
     [("sinal", L("Sinal: investigar", "Signal: investigate")), ("ruido", L("Ruído: não reagir", "Noise: don't react"))],
     [(L("Um ponto acima do limite superior de controle", "One point above the upper control limit"), "sinal"),
      (L("8 semanas seguidas abaixo da média, todas dentro dos limites", "8 weeks in a row below the mean, all within the limits"), "sinal"),
      (L("6 dias seguidos subindo, todos dentro dos limites", "6 days in a row rising, all within the limits"), "sinal"),
      (L("O pior valor do mês, dentro dos limites e sem nenhum padrão", "The month's worst value, within the limits and with no pattern"), "ruido"),
      (L("3 pontos acima da média, depois 2 abaixo, depois 4 acima", "3 points above the mean, then 2 below, then 4 above"), "ruido"),
      (L("Um ponto acima da meta do contrato, mas dentro dos limites", "One point above the contract target, but within the limits"), "ruido")],
     L("Sequências e tendências são sinal mesmo **dentro** dos limites: 8 do mesmo lado por acaso acontece em menos de 1% das vezes. Já o pior valor do mês sempre existe, e passar da meta não é critério estatístico. Sinal para baixo (8 semanas abaixo) também se investiga: pode ser uma melhoria para aprender e padronizar, ou uma mudança na forma de medir.",
       "Runs and trends are signals even **within** the limits: 8 on one side by chance happens less than 1% of the time. The month's worst value, on the other hand, always exists, and exceeding a target isn't a statistical criterion. A downward signal (8 weeks below) is also investigated: it may be an improvement to learn from and standardise, or a change in how things are measured."),
     [L("Confira cada item contra as três regras, uma por uma.", "Check each item against the three rules, one by one."),
      L("Meta e “pior do mês” não estão em nenhuma das regras.", "Target and “worst of the month” aren't in any of the rules.")]),
   lab(L("Monte o gráfico p dos erros do balcão e descubra qual dia tem sinal de verdade", "Build the p chart of counter errors and find out which day really shows a signal"),
     "controle",
     {"unidade": L("proporção de pedidos com erro", "proportion of orders with errors"), "tipo_grafico": "p", "pontos": ERR_P, "volumes": VOL_P, "rotulos": _sem(15), "nao_negativo": True, "especiais": [11]},
     [meta(L("Calcular os limites do gráfico p", "Compute the p chart limits"), ["calculou"]),
      meta(L("Marcar como causa especial só o dia fora dos limites", "Mark as special cause only the day outside the limits"), ["marcouCertas"]),
      meta(L("Decidir **investigar** esse dia", "Decide to **investigate** that day"), ["decidiu", "investigar"]),
      meta(L("Não ajustar o processo inteiro (retreinar todos, trocar o formulário) por causa de um dia", "Don't adjust the whole process (retrain everyone, change the form) because of one day"), ["decidiu", "ajustar"], nao=True,
           alerta=L("um sinal pede investigação daquele evento, não uma mudança geral no processo.", "a signal calls for investigating that event, not a general change to the process."))],
     [{"a": "calcular"}, {"a": "marcar", "i": 11, "v": True}, {"a": "decidir", "v": "investigar"}],
     L("p̄ = 151 ÷ 2.340 = **6,5%**. O dia 9 tem o recorde de erros (18), mas também o maior volume (200 pedidos): 9,0%, com limite de 11,7% para n = 200. Está dentro. O dia 11 teve só 14 erros, mas em 90 pedidos: **15,6%**, acima do limite de 14,2% para n = 90. É ele o sinal. Investigando, a equipe acha a causa: foi o primeiro dia de um atendente temporário sem acompanhamento. A ação é sobre esse evento (acompanhar novatos no primeiro dia), não retreinar todo mundo.",
       "p̄ = 151 ÷ 2,340 = **6.5%**. Day 9 has the record error count (18), but also the highest volume (200 orders): 9.0%, with a limit of 11.7% for n = 200. It's inside. Day 11 had only 14 errors, but out of 90 orders: **15.6%**, above the 14.2% limit for n = 90. That's the signal. Investigating, the team finds the cause: it was the first day of a temporary attendant with no supervision. The action targets that event (shadowing newcomers on day one), not retraining everyone."),
     [L("Olhe a proporção de cada dia, não a contagem. Os limites mudam com o volume.", "Look at each day's proportion, not the count. The limits change with volume."),
      L("O dia com mais erros não é o que sai dos limites. Procure um dia com poucos pedidos.", "The day with the most errors isn't the one outside the limits. Look for a day with few orders.")],
     permite=["calcular", "marcar", "decidir"]),
   numero(L("A balança está estável há 25 dias, sem nenhum sinal. Na conferência com o peso-padrão de 1.000 kg, a especificação é erro de −6 a +6 kg. A média do erro é +1,5 kg e a AM média é 1,692 kg (σ = 1,692 ÷ 1,128). Qual é o Cpk? Responda com duas casas decimais.", "The weighbridge has been stable for 25 days, with no signal. When checked with the 1,000 kg reference weight, the specification is an error from −6 to +6 kg. The mean error is +1.5 kg and the average MR is 1.692 kg (σ = 1.692 ÷ 1.128). What is Cpk? Answer to two decimal places."),
     1.00,
     L("σ = 1,692 ÷ 1,128 = 1,5 kg. Cpk = menor entre (6 − 1,5) e (1,5 − (−6)), dividido por 3σ = 4,5 ÷ 4,5 = **1,00**. Já o Cp = 12 ÷ (6 × 1,5) = 1,33: a balança tem capacidade, mas está descentrada. Aqui cabe **um** ajuste, justificado por evidência (25 dias com média +1,5), que leva o Cpk para perto de 1,33. Isso é o oposto do ajuste diário: uma correção baseada na média estável, não no ruído de ontem.",
       "σ = 1.692 ÷ 1.128 = 1.5 kg. Cpk = the smaller of (6 − 1.5) and (1.5 − (−6)), divided by 3σ = 4.5 ÷ 4.5 = **1.00**. Cp, meanwhile, = 12 ÷ (6 × 1.5) = 1.33: the weighbridge has the capability, but it's off-centre. Here **one** adjustment is warranted, backed by evidence (25 days with a +1.5 mean), which brings Cpk close to 1.33. That's the opposite of daily adjustment: one correction based on the stable mean, not on yesterday's noise."),
     [L("Calcule σ e depois a distância da média até cada limite da especificação.", "Work out σ and then the distance from the mean to each specification limit."),
      L("Cpk usa a distância menor, dividida por 3σ.", "Cpk uses the smaller distance, divided by 3σ.")],
     tolerancia=0.02)],
  escolha(L("Na Panificadora Rio Claro, o peso do pão de forma deve ficar entre 490 e 510 g. O gráfico dos últimos 20 lotes mostra dois pontos fora dos limites (troca de farinha) e 7 lotes seguidos subindo. Um consultor calculou Cpk = 1,4 e disse que o processo é “capaz”. O que você responde?", "At Rio Claro Bakery, a loaf must weigh between 490 and 510 g. The chart for the last 20 batches shows two points outside the limits (a flour change) and 7 batches in a row rising. A consultant computed Cpk = 1.4 and said the process is “capable”. What's your answer?"),
     [(L("O Cpk de 1,4 está acima de 1,33, então o processo é capaz e os sinais podem ficar para depois", "A Cpk of 1.4 is above 1.33, so the process is capable and the signals can wait"), False,
       L("Com sinais, a média e o σ de amanhã são desconhecidos: o 1,4 descreve o passado, não prevê nada.", "With signals, tomorrow's mean and σ are unknown: the 1.4 describes the past and predicts nothing.")),
      (L("Capacidade só vale com processo estável: primeiro investigue a farinha e a tendência; depois recalcule", "Capability only holds for a stable process: first investigate the flour and the trend; then recalculate"), True,
       L("Isso: estabilizar vem antes de medir capacidade.", "Right: stabilise before measuring capability.")),
      (L("O certo é usar o Cp em vez do Cpk, porque o Cp não depende de onde a média está e aguenta os sinais", "The right move is to use Cp instead of Cpk, because Cp doesn't depend on where the mean is and copes with signals"), False,
       L("O Cp também supõe processo estável; ele só ignora o descentramento.", "Cp also assumes a stable process; it just ignores off-centring."))],
     L("**Primeiro controle, depois capacidade.** Um processo com causas especiais não tem um comportamento único para comparar com a especificação.", "**Control first, then capability.** A process with special causes has no single behaviour to compare with the specification."),
     [L("O que os dois pontos fora e a tendência dizem sobre a estabilidade?", "What do the two points outside and the trend say about stability?"),
      L("Cpk supõe o quê sobre o processo?", "What does Cpk assume about the process?")]),
  L("**Só ajuste com sinal**: ponto fora, 8 do mesmo lado ou 6 em tendência. Contagem não é taxa: use **p** ou **u** com o volume. **Cp e Cpk** só depois que o processo estiver estável.", "**Only adjust on a signal**: point outside, 8 on one side or 6 trending. A count isn't a rate: use **p** or **u** with the volume. **Cp and Cpk** only once the process is stable."),
  [escolha(L("As reclamações do terminal são contadas por semana, e o número de passageiros muda de uma semana para outra. Que gráfico usar?", "Terminal complaints are counted per week, and the number of passengers changes from week to week. Which chart should you use?"),
     [(L("Gráfico p, porque reclamação é sempre uma proporção de passageiros insatisfeitos", "p chart, because a complaint is always a proportion of dissatisfied passengers"), False, L("Um passageiro pode reclamar de mais de uma coisa: é contagem de ocorrências por exposição, não item defeituoso.", "One passenger can complain about more than one thing: it's a count of occurrences per exposure, not a defective item.")),
      (L("Gráfico u, com reclamações por 1.000 passageiros e limites ajustados ao volume de cada semana", "u chart, with complaints per 1,000 passengers and limits adjusted to each week's volume"), True, L("Isso: ocorrências por unidade de exposição.", "Right: occurrences per unit of exposure.")),
      (L("Gráfico XmR das contagens, porque o volume de passageiros não interfere no número de reclamações", "XmR chart of the counts, because passenger volume doesn't affect the number of complaints"), False, L("Interfere sim: mais passageiros, mais reclamações, mesmo com a mesma taxa.", "It does: more passengers, more complaints, even at the same rate."))],
     L("Ocorrências por exposição que varia: gráfico **u**. Proporção de itens defeituosos: gráfico **p**.", "Occurrences per varying exposure: **u** chart. Proportion of defective items: **p** chart."),
     [L("É item defeituoso ou ocorrência?", "Is it a defective item or an occurrence?"), L("O volume muda.", "The volume changes.")])],
  resumo=L("O Davi ajustava a balança todo dia e piorou tudo; e o dia com mais erros não era o dia com sinal.", "Davi adjusted the weighbridge every day and made everything worse; and the day with the most errors wasn't the day with the signal.")))

M.append(missao("m09c", 9, L("As reclamações subiram?", "Did complaints go up?"), "iara",
  L("A Mestra Iara põe um relatório na mesa. Nas semanas 1 a 12, o balcão recebeu em média 30 reclamações por semana; nas 8 semanas seguintes, sempre entre 38 e 43. A meta da Prefeitura é “no máximo 35”, a Associação dos Comerciantes do Cais já reclamou e o Davi quer trocar dois atendentes. Um detalhe no rodapé: a nova linha de balsas Luma–Ilha começou na semana 13. “O processo piorou? Quero gráfico, quero a causa principal e quero a limitação da sua conclusão.”",
    "Captain Iara puts a report on the table. In weeks 1 to 12, the counter received on average 30 complaints a week; in the following 8 weeks, always between 38 and 43. City Hall's target is “at most 35”, the Pier Traders' Association has already complained and Davi wants to replace two attendants. A detail in the footer: the new Luma–Island ferry line started in week 13. “Has the process got worse? I want a chart, I want the main cause and I want the limitation of your conclusion.”"),
  L("Uma investigação de qualidade bem feita segue o **DMAIC**:\n"
    "- **Definir**: o problema, o cliente, o escopo e a métrica, com definição operacional (o que conta como reclamação?).\n"
    "- **Medir**: montar a série, conferir a confiabilidade do dado e escolher a base dos limites (um período sem mudanças conhecidas).\n"
    "- **Analisar**: estabilidade, **normalização pelo volume**, estratificação, Pareto e causa.\n"
    "- **Melhorar**: contramedidas testadas em pequena escala (PDCA).\n"
    "- **Controlar**: padrão, novos limites, dono e acompanhamento.\n"
    "Três armadilhas deste caso:\n"
    "- **Sinal na contagem não é processo pior.** Oito semanas seguidas acima da média é sinal: algo mudou. Mas o quê? Se o volume de passageiros mudou, a contagem muda junto. O **gráfico u** (reclamações por 1.000 passageiros) responde se a taxa mudou.\n"
    "- **Meta não é limite.** “No máximo 35” é voz do cliente, escrita para outro volume. Com a taxa constante e mais passageiros, a meta em contagem vira impossível sem que nada tenha piorado. A meta precisa virar taxa.\n"
    "- **Pareto escolhe, Ishikawa explica.** O **Pareto** ordena as categorias e mostra as poucas que concentram o problema (o “80/20” é tendência, não lei; e a barra “outros” deve ser pequena). Ele pode ser feito **por contagem, por custo ou por gravidade**, e cada um responde uma pergunta diferente. O **Ishikawa** (espinha de peixe: método, mão de obra, máquina, material, medição, meio ambiente) se faz **só da maior barra**, e cada causa levantada é hipótese até ser confirmada com dado.\n"
    "Conclusão profissional sempre vem com **limitação**: reclamação registrada mede quem reclama, não todos os insatisfeitos, e muda se o canal de registro mudar.",
    "A well-run quality investigation follows **DMAIC**:\n"
    "- **Define**: the problem, the customer, the scope and the metric, with an operational definition (what counts as a complaint?).\n"
    "- **Measure**: build the series, check data reliability and pick the baseline for the limits (a period with no known changes).\n"
    "- **Analyse**: stability, **normalising by volume**, stratification, Pareto and cause.\n"
    "- **Improve**: countermeasures tested on a small scale (PDCA).\n"
    "- **Control**: standard, new limits, owner and follow-up.\n"
    "Three traps in this case:\n"
    "- **A signal in the count isn't a worse process.** Eight weeks in a row above the mean is a signal: something changed. But what? If passenger volume changed, the count changes with it. The **u chart** (complaints per 1,000 passengers) answers whether the rate changed.\n"
    "- **A target isn't a limit.** “At most 35” is the voice of the customer, written for a different volume. With a constant rate and more passengers, the target as a count becomes impossible without anything getting worse. The target needs to become a rate.\n"
    "- **Pareto chooses, Ishikawa explains.** **Pareto** ranks the categories and shows the few that concentrate the problem (“80/20” is a tendency, not a law; and the “other” bar should be small). It can be done **by count, by cost or by severity**, and each answers a different question. **Ishikawa** (fishbone: method, people, machine, material, measurement, environment) is done **only for the biggest bar**, and every cause raised is a hypothesis until confirmed with data.\n"
    "A professional conclusion always comes with a **limitation**: logged complaints measure who complains, not everyone dissatisfied, and they shift if the logging channel changes."),
  [termo(L("DMAIC", "DMAIC"), L("Definir, Medir, Analisar, Melhorar, Controlar: o roteiro de um projeto de melhoria.", "Define, Measure, Analyse, Improve, Control: the roadmap of an improvement project.")),
   termo(L("Gráfico u", "u chart"), L("Ocorrências por unidade de exposição, com limites que dependem do volume de cada período.", "Occurrences per unit of exposure, with limits that depend on each period's volume.")),
   termo(L("Pareto", "Pareto"), L("Barras em ordem decrescente que mostram as poucas categorias que concentram o problema.", "Bars in descending order showing the few categories that concentrate the problem.")),
   termo(L("Ishikawa", "Ishikawa"), L("Diagrama de causa e efeito (espinha de peixe); levanta hipóteses de causa para um efeito.", "Cause-and-effect (fishbone) diagram; raises cause hypotheses for one effect."))],
  [lab(L("Monte o gráfico XmR das reclamações por semana com a base certa e diga se há sinal", "Build the XmR chart of weekly complaints with the right baseline and say whether there's a signal"),
     "controle",
     {"unidade": L("reclamações por semana", "complaints per week"), "tipo_grafico": "i", "pontos": RECL, "rotulos": _sem(20), "base": [1, 20],
      "espec": {"lse": 35}, "nao_negativo": True, "especiais": list(range(13, 21))},
     [meta(L("Usar como base as semanas **1 a 12**, antes da mudança", "Use weeks **1 to 12**, before the change, as the baseline"), ["baseEntre", 1, 12]),
      meta(L("Calcular os limites", "Compute the limits"), ["calculou"]),
      meta(L("Marcar as semanas que formam o sinal", "Mark the weeks that form the signal"), ["marcouCertas"]),
      meta(L("Decidir **investigar**", "Decide to **investigate**"), ["decidiu", "investigar"]),
      meta(L("Não ajustar o processo (trocar atendentes) antes de saber a causa", "Don't adjust the process (replace attendants) before knowing the cause"), ["decidiu", "ajustar"], nao=True,
           alerta=L("o sinal diz que algo mudou, não o quê. Trocar atendentes agora é agir antes da análise.", "the signal says something changed, not what. Replacing attendants now is acting before the analysis."))],
     [{"a": "base", "ini": 1, "fim": 12}, {"a": "calcular"}] + [{"a": "marcar", "i": i, "v": True} for i in range(13, 21)] + [{"a": "decidir", "v": "investigar"}],
     L("Base nas semanas 1 a 12: média **30**, AM média **6** (66 ÷ 11), limites 30 ± 2,66 × 6 = **14,0 a 46,0**. Nenhuma semana passa de 46, mas as semanas 13 a 20 estão **todas acima da média**: 8 seguidas do mesmo lado é sinal. Usar as 20 semanas como base esconderia o sinal, porque os pontos novos puxariam a média e os limites para cima. A linha de 35 é a meta: está desenhada à parte e não entra no julgamento. O sinal manda investigar, não trocar gente.",
       "Baseline weeks 1 to 12: mean **30**, average MR **6** (66 ÷ 11), limits 30 ± 2.66 × 6 = **14.0 to 46.0**. No week goes above 46, but weeks 13 to 20 are **all above the mean**: 8 in a row on the same side is a signal. Using all 20 weeks as the baseline would hide the signal, because the new points would pull the mean and limits up. The 35 line is the target: it's drawn separately and plays no part in the judgement. The signal says investigate, not replace people."),
     [L("A base deve ser um período sem mudança conhecida. Quando começou a linha nova?", "The baseline should be a period with no known change. When did the new line start?"),
      L("Nenhum ponto fora não quer dizer nenhum sinal.", "No point outside doesn't mean no signal.")],
     permite=["base", "calcular", "marcar", "decidir"]),
   numero(L("Com a base das semanas 1 a 12, a taxa média é ū = 10 reclamações por 1.000 passageiros. Numa semana da linha nova, com 4.000 passageiros (n = 4, em milhares), qual é o limite superior do gráfico u? Responda com uma casa decimal.", "With the baseline of weeks 1 to 12, the average rate is ū = 10 complaints per 1,000 passengers. In a week of the new line, with 4,000 passengers (n = 4, in thousands), what is the u chart's upper limit? Answer to one decimal place."),
     14.7,
     L("LSC = ū + 3√(ū ÷ n) = 10 + 3 × √(10 ÷ 4) = 10 + 3 × 1,581 = **14,7** reclamações por 1.000. Nas semanas de 3.000 passageiros o limite era 15,5: com mais volume, a faixa aperta. As semanas 13 a 20 ficaram entre 9,5 e 10,75 por 1.000, bem dentro, alternando acima e abaixo de 10.",
       "UCL = ū + 3√(ū ÷ n) = 10 + 3 × √(10 ÷ 4) = 10 + 3 × 1.581 = **14.7** complaints per 1,000. In 3,000-passenger weeks the limit was 15.5: with more volume, the band tightens. Weeks 13 to 20 were between 9.5 and 10.75 per 1,000, well inside, alternating above and below 10."),
     [L("No gráfico u, o limite depende do volume da semana.", "On a u chart, the limit depends on the week's volume."),
      L("Divida ū por n, tire a raiz, multiplique por 3 e some a ū.", "Divide ū by n, take the square root, multiply by 3 and add ū.")],
     unidade=L("por 1.000", "per 1,000"), tolerancia=0.1),
   lab(L("Normalize pelo volume no gráfico u, decida sobre o processo e escolha onde atacar com o Pareto", "Normalise by volume on the u chart, decide about the process and choose where to attack with Pareto"),
     "controle",
     {"unidade": L("reclamações por 1.000 passageiros", "complaints per 1,000 passengers"), "tipo_grafico": "u", "pontos": RECL, "volumes": PASS, "rotulos": _sem(20),
      "base": [1, 12], "nao_negativo": True, "especiais": [],
      "pareto": [{"id": "cobranca", "nome": L("Cobrança errada", "Wrong charge"), "n": 30},
                 {"id": "informacao", "nome": L("Informação desencontrada", "Conflicting information"), "n": 45},
                 {"id": "outros", "nome": L("Outros", "Other"), "n": 15},
                 {"id": "espera", "nome": L("Espera no balcão", "Waiting at the counter"), "n": 150},
                 {"id": "bagagem", "nome": L("Bagagem danificada", "Damaged luggage"), "n": 60}],
      "vitais": ["espera"]},
     [meta(L("Calcular o gráfico u", "Compute the u chart"), ["calculou"]),
      meta(L("Decidir sobre o processo pela **taxa**, não pela contagem", "Decide about the process by the **rate**, not the count"), ["decidiu", "nao_mexer"]),
      meta(L("Não marcar nenhuma semana como causa especial no gráfico u", "Don't mark any week as a special cause on the u chart"), ["marcouCertas"]),
      meta(L("Ordenar o **Pareto** das 300 reclamações com motivo registrado nas semanas 13 a 20 (22 das 322 vieram sem motivo)", "Sort the **Pareto** of the 300 complaints with a logged reason in weeks 13 to 20 (22 of the 322 came with no reason)"), ["paretoOrdenado"]),
      meta(L("Marcar a categoria vital, a única que vai para o Ishikawa", "Mark the vital category, the only one that goes to the Ishikawa"), ["vitaisCertos"])],
     [{"a": "calcular"}, {"a": "decidir", "v": "nao_mexer"}, {"a": "ordenarPareto", "ordem": ["espera", "bagagem", "informacao", "cobranca", "outros"]}, {"a": "vital", "id": "espera", "v": True}],
     L("Na taxa, as semanas 1 a 12 ficam em torno de 10 por 1.000 (30 ÷ 3) e as semanas 13 a 20 também (9,5 a 10,75), alternando dos dois lados: **o processo não piorou**, só atende mais gente. Trocar atendentes seria mexer num processo estável. Isso não quer dizer “tudo bem”: 10 por 1.000 pode ser alto, e melhorar é projeto de sistema. O Pareto mostra por onde: **espera** = 150 de 300 (50%), bagagem 20%, informação 15%, cobrança 10%, outros 5%. O Ishikawa sai só da espera; misturar as cinco categorias num diagrama só dilui a análise. E as 22 reclamações sem motivo (7%) são um aviso de confiabilidade: o campo “motivo” precisa ser obrigatório.",
       "In the rate, weeks 1 to 12 sit around 10 per 1,000 (30 ÷ 3) and weeks 13 to 20 too (9.5 to 10.75), alternating on both sides: **the process hasn't got worse**, it just serves more people. Replacing attendants would be tampering with a stable process. That doesn't mean “all fine”: 10 per 1,000 may be high, and improving is a system project. The Pareto shows where: **waiting** = 150 of 300 (50%), luggage 20%, information 15%, charges 10%, other 5%. The Ishikawa comes from waiting only; mixing all five categories into one diagram dilutes the analysis. And the 22 complaints with no reason (7%) are a reliability warning: the “reason” field needs to be mandatory."),
     [L("No gráfico u, olhe se alguma semana sai dos limites ou forma sequência de um lado da média.", "On the u chart, check whether any week leaves the limits or forms a run on one side of the mean."),
      L("No Pareto, ordene do maior para o menor e deixe “Outros” no fim.", "In the Pareto, sort from largest to smallest and leave “Other” at the end.")],
     permite=["calcular", "marcar", "decidir", "ordenarPareto", "vital"]),
   escolha(L("Hora de responder à Mestra Iara. Qual relatório você entrega?", "Time to answer Captain Iara. Which report do you hand in?"),
     [(L("O processo piorou: 8 semanas seguidas acima da média é sinal. Proponho trocar os dois atendentes e manter a meta de 35 como limite. Limitação: falta saber quem estava de folga", "The process got worse: 8 weeks in a row above the mean is a signal. I propose replacing the two attendants and keeping the 35 target as the limit. Limitation: we don't know who was off"), False,
       L("O sinal é real, mas a causa é o volume: a taxa ficou estável. E meta não vira limite.", "The signal is real, but the cause is volume: the rate stayed stable. And a target doesn't become a limit.")),
      (L("A taxa ficou estável (cerca de 10 por 1.000); o aumento veio do volume. A meta deve virar taxa e a melhoria começa pela espera. Limitação: só medimos quem reclama", "The rate stayed stable (about 10 per 1,000); the rise came from volume. The target should become a rate and improvement starts with waiting. Limitation: we only measure who complains"), True,
       L("Isso: sinal explicado, processo estável na taxa, meta corrigida, prioridade pelo Pareto e a limitação dita. A bagagem merece ainda um olhar por custo.", "Right: signal explained, process stable in rate, target corrected, priority from Pareto and the limitation stated. Luggage still deserves a look by cost.")),
      (L("Nada mudou: nenhuma semana passou do limite de 46, então tudo é ruído e as reclamações estão sob controle, mesmo acima da meta. Limitação: só há 20 semanas", "Nothing changed: no week went past the 46 limit, so it's all noise and complaints are under control, even above target. Limitation: there are only 20 weeks"), False,
       L("Oito seguidas acima da média é sinal mesmo sem ponto fora. Algo mudou, e foi o volume.", "Eight in a row above the mean is a signal even with no point outside. Something changed, and it was volume."))],
     L("A resposta completa separa as três perguntas: **mudou?** (sim, sinal na contagem), **piorou?** (não, a taxa ficou estável), **o que fazer?** (meta em taxa, atacar a espera com Ishikawa e PDCA). E diz o que o dado não cobre: reclamação registrada não é satisfação, e por custo a bagagem (60 × R$ 250 = R$ 15.000 em indenizações) passa a espera (150 × R$ 40 = R$ 6.000 em vales).",
       "The complete answer separates three questions: **did it change?** (yes, a signal in the count), **did it get worse?** (no, the rate stayed stable), **what to do?** (target as a rate, attack waiting with Ishikawa and PDCA). And it says what the data doesn't cover: logged complaints aren't satisfaction, and by cost luggage (60 × R$ 250 = R$ 15,000 in compensation) overtakes waiting (150 × R$ 40 = R$ 6,000 in vouchers)."),
     [L("Separe: mudou? piorou? o que fazer?", "Separate: did it change? did it get worse? what to do?"),
      L("Uma das opções confunde sinal com piora; outra confunde nenhum ponto fora com nenhum sinal.", "One option confuses a signal with getting worse; another confuses no point outside with no signal.")])],
  ordenar(L("A Unidade de Saúde de Luma quer reduzir as quedas de pacientes internados. Ponha as etapas do projeto na ordem do DMAIC.", "Luma Health Unit wants to reduce falls among inpatients. Put the project's steps in DMAIC order."),
     [L("Definir: quedas por 1.000 pacientes-dia, o que conta como queda e quais alas entram", "Define: falls per 1,000 patient-days, what counts as a fall and which wards are in"),
      L("Medir: montar a série mensal, conferir se toda queda é registrada e escolher a base", "Measure: build the monthly series, check that every fall is logged and choose the baseline"),
      L("Analisar: gráfico u, Pareto por local e horário, Ishikawa das quedas no banheiro à noite", "Analyse: u chart, Pareto by place and time, Ishikawa of night-time bathroom falls"),
      L("Melhorar: testar barras de apoio e ronda noturna em uma ala por 6 semanas", "Improve: test grab bars and night rounds on one ward for 6 weeks"),
      L("Controlar: padronizar na unidade, novos limites no gráfico e um dono para acompanhar", "Control: standardise across the unit, new chart limits and an owner to follow up")],
     L("Definir fixa a métrica normalizada (por 1.000 pacientes-dia, porque a ocupação varia, como o volume de passageiros). Medir confere o dado antes de confiar nele. Analisar usa estabilidade, Pareto e Ishikawa da maior categoria. Melhorar testa pequeno. Controlar segura o ganho com padrão, limites novos e dono.",
       "Define fixes the normalised metric (per 1,000 patient-days, because occupancy varies, like passenger volume). Measure checks the data before trusting it. Analyse uses stability, Pareto and an Ishikawa of the biggest category. Improve tests small. Control holds the gain with a standard, new limits and an owner."),
     [L("Não se analisa o que não se mediu, e não se mede o que não se definiu.", "You can't analyse what you haven't measured, or measure what you haven't defined."),
      L("Testar em uma ala vem antes de padronizar na unidade inteira.", "Testing on one ward comes before standardising across the whole unit.")]),
  L("Sinal diz que **algo mudou**, não que **piorou**: normalize pelo volume (**gráfico u**) antes de concluir. **Meta não é limite.** **Pareto** escolhe a maior causa, **Ishikawa** explica só ela, e toda conclusão vem com sua **limitação**.", "A signal says **something changed**, not that **it got worse**: normalise by volume (**u chart**) before concluding. **A target isn't a limit.** **Pareto** picks the biggest cause, **Ishikawa** explains only that one, and every conclusion comes with its **limitation**."),
  [escolha(L("A Bia mostra outra conta: bagagem tem só 60 reclamações, mas cada uma custa R$ 250 de indenização (R$ 15.000); espera tem 150, a R$ 40 de vale cada (R$ 6.000). E agora?", "Bia shows another calculation: luggage has only 60 complaints, but each costs R$ 250 in compensation (R$ 15,000); waiting has 150, at R$ 40 in vouchers each (R$ 6,000). What now?"),
     [(L("O Pareto por contagem estava errado e deve ser descartado, porque só o Pareto por custo vale para decidir onde investir", "The count Pareto was wrong and should be discarded, because only the cost Pareto counts when deciding where to invest"), False, L("Os dois estão certos; respondem perguntas diferentes.", "Both are right; they answer different questions.")),
      (L("Os dois respondem perguntas diferentes: espera incomoda mais gente, bagagem custa mais. A decisão diz qual objetivo vem primeiro", "They answer different questions: waiting bothers more people, luggage costs more. The decision states which goal comes first"), True, L("Isso: Pareto por contagem, por custo ou por gravidade, com a escolha explícita.", "Right: Pareto by count, by cost or by severity, with the choice made explicit.")),
      (L("Somar contagem e custo num índice único ponderado, para o Pareto ter uma resposta só e acabar com a discussão", "Combine count and cost into a single weighted index, so the Pareto has just one answer and the discussion ends"), False, L("Um índice inventado esconde a escolha em vez de explicitá-la.", "An invented index hides the choice instead of making it explicit."))],
     L("Pareto pode ser por contagem, custo ou gravidade. Quando os rankings divergem, a decisão é sobre objetivos, e deve ser dita.", "Pareto can be by count, cost or severity. When the rankings disagree, the decision is about goals, and it should be stated."),
     [L("Cada lista responde a que pergunta?", "What question does each list answer?"), L("Contagem x custo.", "Count vs cost.")]),
   escolha(L("A Prefeitura pergunta por que a meta de 35 não aparece como limite vermelho no gráfico. O que responder?", "City Hall asks why the 35 target doesn't appear as a red limit on the chart. What do you answer?"),
     [(L("Porque a meta é a voz do cliente e o limite é a voz do processo; a meta aparece à parte, em taxa", "Because the target is the voice of the customer and the limit the voice of the process; the target appears separately, as a rate"), True, L("Isso: e em contagem ela nem faz sentido com o volume variando.", "Right: and as a count it doesn't even make sense with varying volume.")),
      (L("Porque a meta de 35 é baixa demais e o gráfico mostraria alarme falso toda semana desde a linha nova", "Because the 35 target is too low and the chart would show a false alarm every week since the new line"), False, L("O motivo não é o valor da meta: meta e limite são coisas diferentes, seja qual for o número.", "The reason isn't the target's value: target and limit are different things, whatever the number.")),
      (L("Porque o gráfico de controle não permite desenhar nenhuma linha além da média e dos dois limites", "Because a control chart doesn't allow drawing any line besides the mean and the two limits"), False, L("Pode-se desenhar a meta, desde que separada e identificada como meta.", "You can draw the target, as long as it's separate and labelled as a target."))],
     L("Limite vem dos dados; meta vem de fora. Os dois se comparam, nunca se trocam.", "Limits come from the data; targets come from outside. They're compared, never swapped."),
     [L("De onde vem cada linha?", "Where does each line come from?"), L("Voz do processo x voz do cliente.", "Voice of the process vs voice of the customer.")])],
  resumo=L("Oito semanas acima da média, uma meta estourada e uma linha de balsas nova: a Mestra Iara quer saber se o processo piorou de verdade.", "Eight weeks above the mean, a missed target and a new ferry line: Captain Iara wants to know whether the process really got worse."),
  desafio=True))
