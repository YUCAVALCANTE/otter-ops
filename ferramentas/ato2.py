"""Ato 2 · Fundamentar: mundos 4 (Resources), 5 (Risk) e 6 (Agile).
Mundos 4 e 5 seguem a Reforma do Cais 3; no mundo 6 o porto começa a olhar o Balcão de cargas e passageiros."""
from conteudo import *

M = []

# ======================= Mundo 4 · Resources (Alojamento das turmas) =======================

def turma_da_solda():
    """Laboratório da m04a: 10 dias, fator de foco 0,75 (8 h de contrato viram 6 h úteis)."""
    return {"unidade": "dias", "dias": 10, "prazo": 10, "foco": 0.75,
        "pessoas": [
            {"id": "marta", "nome": "Marta", "cap": 8, "habilidades": ["solda", "inspeção"]},
            {"id": "ibere", "nome": "Iberê", "cap": 8, "habilidades": ["solda"]},
            {"id": "josue", "nome": "Josué", "cap": 8, "habilidades": ["solda", "pintura"], "ausente": [1, 2, 3, 4, 5]},
            {"id": "caio", "nome": "Caio", "cap": 8, "habilidades": ["apoio"]}],
        "tarefas": [
            {"id": "t1", "nome": L("Soldar vigas, lote 1", "Weld beams, batch 1"), "dur": 4, "horas_dia": 6, "hab": "solda", "pessoa": "marta", "inicio": 1},
            {"id": "t2", "nome": L("Soldar vigas, lote 2", "Weld beams, batch 2"), "dur": 4, "horas_dia": 6, "hab": "solda", "pessoa": "marta", "inicio": 1},
            {"id": "t3", "nome": L("Inspecionar soldas, lote 1", "Inspect welds, batch 1"), "dur": 2, "horas_dia": 3, "hab": "inspeção", "preds": ["t1"], "pessoa": "marta", "inicio": 5},
            {"id": "t5", "nome": L("Inspecionar soldas, lote 2", "Inspect welds, batch 2"), "dur": 2, "horas_dia": 3, "hab": "inspeção", "preds": ["t2"], "pessoa": "caio", "inicio": 5},
            {"id": "t4", "nome": L("Pintura anticorrosiva", "Anti-corrosion paint"), "dur": 3, "horas_dia": 6, "hab": "pintura", "preds": ["t3", "t5"], "pessoa": "josue", "inicio": 5}]}

M.append(missao("m04a", 4, L("Horas no papel, horas de verdade", "Hours on paper, hours for real"), "otter",
  L("O Davi fechou o plano da Turma da Solda para as 24 vigas do Cais 3: 4 soldadores × 8 horas × 20 dias úteis = 640 horas, exatamente as 640 horas que o pacote pede. A Otter abre o calendário do Alojamento das turmas: o Josué tem 5 dias de férias marcadas, todos param 1 dia para o treinamento obrigatório de trabalho em altura e, no último mês, ninguém soldou mais de 6 horas num dia de 8. “O que acontece se essas horas não existirem?”, ela pergunta.",
    "Davi has closed the Welding Crew plan for the 24 beams of Pier 3: 4 welders × 8 hours × 20 working days = 640 hours, exactly the 640 hours the work package needs. Otter opens the calendar at the Crew Lodge: Josué has 5 days of leave booked, everyone stops for 1 day of mandatory work-at-height training and, last month, nobody welded more than 6 hours in an 8-hour day. “What happens if those hours don't exist?”, she asks."),
  L("Um plano de recursos começa separando três números que vivem sendo confundidos:\n"
    "- **Disponibilidade**: as horas em que a pessoa está de fato no projeto. Já desconta férias, feriados, treinamentos e a parte do tempo que ela dá a outro trabalho.\n"
    "- **Capacidade**: quanto trabalho do projeto cabe nessas horas. Ninguém produz em 100% do tempo presente: há reunião de segurança, deslocamento até a ponta do cais, busca de material, espera pelo guindaste. O **fator de foco** (em obra e escritório, algo entre 0,6 e 0,8) converte presença em produção: **capacidade = disponibilidade × fator de foco**.\n"
    "- **Esforço**: as horas de trabalho que o pacote exige (pessoa-hora). Esforço não é **duração**: 640 h de esforço com 4 pessoas não cabem em 20 dias se cada uma rende 6 h por dia, e algumas tarefas nem se dividem entre pessoas.\n"
    "Com esses números se calcula a **utilização** = carga planejada ÷ capacidade. Ela mede o quanto o plano depende de tudo dar certo. Planejar perto de 100% parece eficiente, mas não sobra espaço para a solda reprovada ou a manhã de chuva, e cada variação vira atraso; perto de 100% as filas crescem muito depressa (você vai medir isso no mundo 10). Para trabalho variável, planos sérios miram algo entre 70% e 85%.\n"
    "Recurso não é só gente: **equipamentos** (guindaste, balsa), **materiais** e **espaço** (só cabe uma turma na laje por vez) também têm capacidade e calendário próprios.\n"
    "Por fim, o fator de foco não é nota de preguiça: é uma medida do **sistema de trabalho**. Para aumentá-lo, tire o que rouba foco (material que não chegou, reunião sem pauta, espera por liberação) em vez de exigir mais horas das mesmas pessoas.",
    "A resource plan starts by separating three numbers that are constantly mixed up:\n"
    "- **Availability**: the hours a person is actually on the project. It already takes out leave, public holidays, training and the share of time they give to other work.\n"
    "- **Capacity**: how much project work fits into those hours. Nobody produces during 100% of the time they're present: there's the safety briefing, the walk to the end of the pier, fetching material, waiting for the crane. The **focus factor** (on sites and in offices, somewhere between 0.6 and 0.8) turns presence into output: **capacity = availability × focus factor**.\n"
    "- **Effort**: the work hours the package requires (person-hours). Effort is not **duration**: 640 h of effort with 4 people won't fit in 20 days if each one delivers 6 h a day, and some tasks can't even be split between people.\n"
    "From these you get **utilisation** = planned load ÷ capacity. It measures how much the plan depends on everything going right. Planning close to 100% looks efficient, but it leaves no room for the failed weld or the rainy morning, so every variation becomes delay; near 100%, queues grow very fast (you'll measure that in world 10). For variable work, serious plans aim somewhere between 70% and 85%.\n"
    "Resources aren't only people: **equipment** (crane, barge), **materials** and **space** (only one crew fits on the deck slab at a time) have their own capacity and calendar too.\n"
    "Finally, the focus factor is not a laziness score: it measures the **work system**. To raise it, remove what steals focus (material that hasn't arrived, meetings without an agenda, waiting for sign-off) instead of demanding more hours from the same people."),
  [termo(L("Disponibilidade", "Availability"), L("Horas em que a pessoa ou o equipamento está de fato no projeto, já sem férias, feriados e treinamentos.", "Hours a person or piece of equipment is actually on the project, with leave, holidays and training already removed.")),
   termo(L("Fator de foco", "Focus factor"), L("Fração do tempo presente que vira trabalho do projeto; capacidade = disponibilidade × fator de foco.", "Share of present time that becomes project work; capacity = availability × focus factor.")),
   termo(L("Esforço x duração", "Effort vs duration"), L("Esforço é pessoa-hora de trabalho; duração é tempo de calendário. Mais gente pode encurtar a duração, mas não muda o esforço (e às vezes o aumenta).", "Effort is person-hours of work; duration is calendar time. More people may shorten duration but don't change effort (and sometimes increase it).")),
   termo(L("Utilização", "Utilisation"), L("Carga planejada ÷ capacidade. Perto de 100%, qualquer variação vira atraso.", "Planned load ÷ capacity. Near 100%, any variation turns into delay."))],
  [numero(L("Calcule a **capacidade real** da Turma da Solda no período, em horas. Use os dados da ficha.", "Work out the Welding Crew's **real capacity** for the period, in hours. Use the data on the card."),
     426,
     L("Primeiro a disponibilidade: 4 soldadores × 20 dias = 80 pessoa-dias; menos 5 dias de férias do Josué e 4 pessoa-dias de treinamento (1 dia × 4 pessoas) = 71 pessoa-dias × 8 h = **568 h disponíveis**. Depois o foco: 568 × 0,75 = **426 h**. O pacote pede 640 h: faltam 214 h, e o plano do Davi tinha utilização de 640 ÷ 426 ≈ 150%. O plano não estava apertado: era impossível desde o primeiro dia.",
       "Availability first: 4 welders × 20 days = 80 person-days; minus Josué's 5 days of leave and 4 person-days of training (1 day × 4 people) = 71 person-days × 8 h = **568 available hours**. Then focus: 568 × 0.75 = **426 h**. The package needs 640 h: 214 h are missing, and Davi's plan had a utilisation of 640 ÷ 426 ≈ 150%. The plan wasn't tight: it was impossible from day one."),
     [L("Comece pelos pessoa-dias que existem de verdade: quem está ausente e quando?", "Start with the person-days that really exist: who is absent, and when?"),
      L("O treinamento tira 1 dia de cada uma das 4 pessoas. Só depois de ter as horas disponíveis aplique o fator de foco.", "Training takes 1 day from each of the 4 people. Only once you have the available hours, apply the focus factor.")],
     contexto=ficha(L("Turma da Solda · próximo período", "Welding Crew · next period"),
       (L("Soldadores", "Welders"), "4"), (L("Jornada", "Working day"), L("8 h", "8 h")), (L("Dias úteis", "Working days"), "20"),
       (L("Férias do Josué", "Josué's leave"), L("5 dias", "5 days")), (L("Treinamento obrigatório", "Mandatory training"), L("1 dia, todos", "1 day, everyone")),
       (L("Fator de foco medido no mês passado", "Focus factor measured last month"), "0,75")),
     unidade=L("horas", "hours"), tolerancia=2),
   classificar(L("A Otter listou tudo que mexe nas horas da turma. Onde cada coisa entra na conta?", "Otter listed everything that affects the crew's hours. Where does each item go in the calculation?"),
     [("disp", L("Tira disponibilidade (a pessoa não está)", "Reduces availability (the person isn't there)")),
      ("foco", L("Tira foco (está, mas não produz no pacote)", "Reduces focus (there, but not producing on the package)")),
      ("esforco", L("É esforço do pacote (entra na estimativa)", "Is package effort (goes into the estimate)"))],
     [(L("Férias do Josué", "Josué's leave"), "disp"),
      (L("Feriado do aniversário de Luma", "Luma's anniversary holiday"), "disp"),
      (L("Dia inteiro de treinamento de trabalho em altura", "Full day of work-at-height training"), "disp"),
      (L("Reunião diária de segurança, 20 minutos", "Daily safety briefing, 20 minutes"), "foco"),
      (L("Caminhar do alojamento à ponta do cais com o equipamento", "Walking from the lodge to the end of the pier with the kit"), "foco"),
      (L("Esperar o guindaste liberar a próxima viga", "Waiting for the crane to release the next beam"), "foco"),
      (L("Ensaio de líquido penetrante previsto no pacote de solda", "Dye-penetrant testing included in the welding package"), "esforco"),
      (L("Soldar as emendas das vigas", "Welding the beam joints"), "esforco")],
     L("**Disponibilidade** some quando a pessoa não está: férias, feriado, treinamento de dia inteiro. **Foco** some quando ela está, mas o tempo não vira trabalho do pacote: briefing, deslocamento, espera. O ensaio previsto no pacote é **esforço**: precisa estar na estimativa, senão o plano “esquece” uma parte do trabalho. Separar as três coisas mostra onde agir: foco se melhora mudando o sistema (o guindaste agendado), disponibilidade se negocia no calendário.",
       "**Availability** goes when the person isn't there: leave, holiday, a full day of training. **Focus** goes when they're there but the time doesn't become package work: briefing, walking, waiting. The testing included in the package is **effort**: it must be in the estimate, or the plan “forgets” part of the work. Separating the three shows where to act: focus improves by changing the system (a scheduled crane), availability is negotiated on the calendar."),
     [L("Pergunte: a pessoa está no canteiro nessa hora?", "Ask: is the person on site at that time?"),
      L("Se está, pergunte: esse tempo produz algo que o pacote entrega ou é exigido pelo pacote?", "If so, ask: does that time produce something the package delivers or requires?")]),
   escolha(L("Faltam 214 horas. O Davi propõe: “é só pedir 10 horas por dia para todo mundo”. O que a Otter deve levar para a reunião?", "214 hours are missing. Davi suggests: “just ask everyone for 10 hours a day”. What should Otter take to the meeting?"),
     [(L("Mostrar a lacuna de 214 h, recuperar antes o foco perdido (material separado na véspera, guindaste agendado) e só então escolher entre mais um soldador ou mais dias", "Show the 214 h gap, first recover lost focus (material laid out the day before, crane booked), and only then choose between one more welder or more days"), True,
       L("Isso: primeiro se recupera capacidade sem custo de pessoas, depois se decide com números. Um soldador a mais desde o início evita a rampa de aprendizagem no fim.", "Right: first recover capacity at no people cost, then decide with numbers. An extra welder from the start avoids the learning ramp at the end.")),
      (L("Horas extras para todos: 4 pessoas × 2 h × 20 dias = 160 h, o resto se recupera no fim com a equipe já no ritmo, e hora extra não depende de ninguém de fora da turma", "Overtime for everyone: 4 people × 2 h × 20 days = 160 h, the rest is recovered at the end with the crew already up to pace, and overtime depends on nobody outside the crew"), False,
       L("Fadiga reduz o fator de foco justamente nas horas extras, piora a qualidade da solda e a segurança em altura; e 160 h nem cobrem os 214.", "Fatigue lowers the focus factor precisely in the extra hours, harms weld quality and safety at height; and 160 h don't even cover the 214.")),
      (L("Refazer a conta com fator de foco 1,0, já que no papel as 8 horas são pagas e a turma tem obrigação contratual de cumprir a jornada inteira", "Redo the sum with a focus factor of 1.0, since on paper the 8 hours are paid and the crew is contractually bound to the full working day"), False,
       L("Trocar o número não muda a realidade: o fator 0,75 foi medido. O plano ficaria bonito e o atraso apareceria no canteiro.", "Changing the number doesn't change reality: 0.75 was measured. The plan would look nice and the delay would show up on site."))],
     L("Uma lacuna de capacidade se trata em ordem: deixar o número visível, recuperar foco perdido (o mais barato), e só então comprar capacidade (gente ou prazo). Hora extra sistemática é a opção mais cara e a que menos entrega por hora.",
       "A capacity gap is handled in order: make the number visible, recover lost focus (the cheapest), and only then buy capacity (people or time). Routine overtime is the most expensive option and delivers the least per hour."),
     [L("O que se perde de produção quando as pessoas estão cansadas?", "What output is lost when people are tired?"),
      L("Procure a opção que trata a causa (foco perdido) antes de comprar mais horas.", "Look for the option that treats the cause (lost focus) before buying more hours.")]),
   lab(L("Conserte o plano do Davi: ninguém acima da capacidade útil (6 h por dia), cada tarefa com quem sabe fazer e tudo pronto até o dia 10", "Fix Davi's plan: nobody above useful capacity (6 h a day), each task with someone who can do it, and everything done by day 10"),
     "recursos", turma_da_solda(),
     [meta(L("Ninguém **sobrecarregado** (nem trabalhando em dia de férias)", "Nobody **overloaded** (nor working on a leave day)"), ["semSobrecarga"]),
      meta(L("Cada tarefa com alguém que tem a **habilidade**", "Each task with someone who has the **skill**"), ["habilidadesOk"]),
      meta(L("**Precedências** respeitadas (pintura só depois das inspeções)", "**Precedences** respected (paint only after the inspections)"), ["predsOk"]),
      meta(L("Tudo pronto até o **dia 10**", "Everything done by **day 10**"), ["fimAte", 10]),
      meta(L("A Marta com **utilização** de no máximo 85%", "Marta at no more than 85% **utilisation**"), ["utilizacaoAte", "marta", 0.85])],
     [{"a": "atribuir", "tarefa": "t2", "pessoa": "ibere"}, {"a": "atribuir", "tarefa": "t5", "pessoa": "marta"}, {"a": "mover", "tarefa": "t4", "inicio": 7}],
     L("O plano tinha três erros típicos. A Marta soldava os dois lotes ao mesmo tempo (12 h num dia de 6 úteis): o lote 2 vai para o Iberê. A inspeção do lote 2 estava com o Caio, que não é inspetor: volta para a Marta, que faz as duas inspeções em paralelo com 3 + 3 = 6 h, exatamente a capacidade útil. E a pintura começava no dia 5, com o Josué de férias até o dia 5 e antes de as inspeções terminarem (elas ocupam os dias 5 e 6): ela vai para o dia 7 e termina no dia 9. A Marta fica com 36 h em 9 dias de 6 h úteis, cerca de 67%: sobra fôlego para uma solda refeita.",
       "The plan had three typical errors. Marta was welding both batches at once (12 h in a 6-useful-hour day): batch 2 goes to Iberê. Batch 2 inspection was with Caio, who isn't an inspector: it goes back to Marta, who does both inspections in parallel at 3 + 3 = 6 h, exactly her useful capacity. And painting started on day 5, with Josué on leave until day 5 and before the inspections ended (they take days 5 and 6): it moves to day 7 and ends on day 9. Marta ends up with 36 h over 9 days of 6 useful hours, about 67%: there's breathing room for a redone weld."),
     [L("Olhe primeiro a barra de carga da Marta e as habilidades de cada um.", "Look first at Marta's load bar and at each person's skills."),
      L("Só o Josué pinta, e ele volta de férias no dia 6; as inspeções terminam no dia 6. Quem mais solda além da Marta?", "Only Josué paints, and he's back from leave on day 6; the inspections end on day 6. Who else welds besides Marta?")],
     permite=["atribuir", "mover", "soltar"], mostrar=["folgas"],
     ajuda=L("Capacidade útil = 8 h × fator de foco 0,75 = 6 h por dia. O dia 1 é o primeiro dia do plano; uma tarefa de 4 dias que começa no dia 1 ocupa os dias 1 a 4.", "Useful capacity = 8 h × focus factor 0.75 = 6 h a day. Day 1 is the first day of the plan; a 4-day task starting on day 1 takes days 1 to 4."))],
  escolha(L("Na biblioteca municipal de Luma, a coordenadora planejou digitalizar 6.000 páginas com 2 bolsistas: 4 h por dia × 25 dias × 30 páginas por hora = 6.000. Qual pergunta testa o plano primeiro?", "At Luma's public library, the coordinator plans to scan 6,000 pages with 2 student assistants: 4 h a day × 25 days × 30 pages an hour = 6,000. Which question tests the plan first?"),
     [(L("Quantas dessas horas são de digitalização de verdade, com semana de provas, scanner dividido com o arquivo e páginas frágeis e lentas?", "How many of those hours are real scanning, with exam week, a scanner shared with the archive and slow, fragile pages?"), True,
       L("Isso: é a pergunta de disponibilidade (provas), de recurso compartilhado (scanner) e de foco e variação (páginas frágeis).", "Right: it's the question about availability (exams), a shared resource (the scanner) and focus and variation (fragile pages).")),
      (L("Qual é o formato de arquivo mais leve para guardar as 6.000 páginas digitalizadas sem perder a legibilidade dos documentos antigos?", "What's the lightest file format to store the 6,000 scanned pages without losing the legibility of the old documents?"), False,
       L("Formato importa depois; não mexe na conta de horas que sustenta o prazo.", "Format matters later; it doesn't touch the hour count that the deadline rests on.")),
      (L("Se seria mais rápido contratar uma empresa com um scanner de alimentação automática, que digitaliza centenas de páginas por hora", "Whether it would be faster to hire a firm with an automatic-feed scanner that does hundreds of pages an hour"), False,
       L("Pode ser uma alternativa, mas antes é preciso saber se o plano atual fecha. Papel frágil, aliás, costuma não aguentar alimentador automático.", "It might be an alternative, but first you need to know whether the current plan adds up. Fragile paper, by the way, often can't take an automatic feeder."))],
     L("A conta “pessoas × horas × ritmo” supõe disponibilidade e foco de 100% e ritmo constante. A primeira pergunta é sempre: quantas dessas horas existem e viram trabalho?",
       "The “people × hours × rate” sum assumes 100% availability and focus and a constant rate. The first question is always: how many of those hours exist and become work?"),
     [L("Qual parte da conta parece certa demais?", "Which part of the sum looks too perfect?"),
      L("Pense em calendário, em recurso dividido e em ritmo que varia.", "Think of the calendar, a shared resource and a rate that varies.")]),
  L("Planeje com **capacidade** (disponibilidade × fator de foco), não com horas de contrato, e deixe folga: um plano a 100% de utilização transforma qualquer variação em atraso.",
    "Plan with **capacity** (availability × focus factor), not contract hours, and leave slack: a plan at 100% utilisation turns any variation into delay."),
  [escolha(L("Um time tem fator de foco 0,7. O que isso quer dizer?", "A team has a focus factor of 0.7. What does that mean?"),
     [(L("De cada 10 horas presentes, cerca de 7 viram trabalho do projeto; o resto vai para reuniões, deslocamentos, esperas e passagens de turno", "Out of every 10 hours present, about 7 become project work; the rest goes on meetings, travel, waiting and shift handovers on site"), True,
       L("Isso: é a conversão de presença em capacidade.", "Right: it converts presence into capacity.")),
      (L("O time trabalha 70% do tempo e descansa 30%, o que indica pouca dedicação e pede uma conversa individual com cada pessoa", "The team works 70% of the time and rests 30%, which signals low commitment and calls for a one-to-one with each person"), False,
       L("Fator de foco mede o sistema (esperas, reuniões, deslocamentos), não o esforço pessoal.", "The focus factor measures the system (waiting, meetings, travel), not personal effort.")),
      (L("O time entregou 70% do escopo previsto até agora e precisa acelerar para cumprir o prazo final do projeto", "The team has delivered 70% of the planned scope so far and needs to speed up to meet the final deadline"), False,
       L("Isso seria avanço físico, outra medida.", "That would be physical progress, a different measure."))],
     L("Capacidade = disponibilidade × fator de foco.", "Capacity = availability × focus factor."),
     [L("O fator converte o quê em quê?", "The factor converts what into what?"), L("Presença em produção.", "Presence into output.")])],
  resumo=L("640 horas no papel, 426 na vida real: disponibilidade, fator de foco e utilização.", "640 hours on paper, 426 in real life: availability, focus factor and utilisation."),
  aparte=("davi", L("Mas fecha certinho! 640 de 640!", "But it adds up perfectly! 640 out of 640!"))))

def frentes_do_ibere():
    """Laboratório da m04b: o único soldador de solda submersa em duas frentes. Sem recursos, o fim seria o dia 12."""
    return {"unidade": "dias", "dias": 16, "prazo": 12, "foco": 0.75,
        "pessoas": [
            {"id": "concreto", "nome": L("Turma do Concreto", "Concrete Crew"), "cap": 8, "habilidades": ["concreto"]},
            {"id": "ibere", "nome": "Iberê", "cap": 8, "habilidades": ["solda submersa", "solda"]},
            {"id": "marta", "nome": "Marta", "cap": 8, "habilidades": ["solda", "inspeção"]}],
        "tarefas": [
            {"id": "a", "nome": L("A · Montar a ensecadeira", "A · Build the cofferdam"), "dur": 3, "horas_dia": 6, "hab": "concreto", "pessoa": "concreto", "inicio": 1},
            {"id": "b", "nome": L("B · Soldar estacas metálicas (submersa)", "B · Weld steel piles (underwater)"), "dur": 4, "horas_dia": 6, "hab": "solda submersa", "preds": ["a"], "pessoa": "ibere", "inicio": 4},
            {"id": "c", "nome": L("C · Reforçar defensas (submersa)", "C · Reinforce fenders (underwater)"), "dur": 3, "horas_dia": 6, "hab": "solda submersa", "preds": ["a"], "pessoa": "ibere", "inicio": 4},
            {"id": "d", "nome": L("D · Concretar a laje", "D · Pour the deck slab"), "dur": 4, "horas_dia": 6, "hab": "concreto", "preds": ["b"], "pessoa": "concreto", "inicio": 8},
            {"id": "e", "nome": L("E · Instalar guarda-corpo", "E · Install the guardrail"), "dur": 2, "horas_dia": 6, "hab": "solda", "preds": ["c"], "pessoa": "marta", "inicio": 7},
            {"id": "h", "nome": L("H · Calçada de acesso", "H · Access walkway"), "dur": 2, "horas_dia": 4, "hab": "concreto", "pessoa": "concreto", "inicio": 9},
            {"id": "f", "nome": L("F · Comissionamento", "F · Commissioning"), "dur": 1, "horas_dia": 6, "hab": "inspeção", "preds": ["d", "e"], "pessoa": "marta", "inicio": 12}]}

M.append(missao("m04b", 4, L("Um soldador, duas frentes", "One welder, two fronts"), "davi",
  L("No cronograma do Davi, a ponta do Cais 3 termina no dia 12: depois da ensecadeira (3 dias), as estacas (4 dias) e as defensas (3 dias) começam juntas no dia 4. O diagrama de rede está certo. O problema é que as duas são solda submersa, e o Alojamento das turmas tem um único soldador certificado para isso: o Iberê. Para completar, a calçada de acesso caiu na mesma semana da laje, e a Turma do Concreto é uma só.",
    "In Davi's schedule, the end of Pier 3 finishes on day 12: after the cofferdam (3 days), the piles (4 days) and the fenders (3 days) start together on day 4. The network diagram is correct. The trouble is that both are underwater welding, and the Crew Lodge has a single welder certified for it: Iberê. On top of that, the access walkway landed in the same week as the deck slab, and there's only one Concrete Crew."),
  L("O caminho crítico do mundo 3 supõe recursos infinitos. Quando um recurso é escasso, o cronograma precisa de mais uma rodada:\n"
    "- **Superalocação**: alguém (ou um equipamento) com mais carga do que capacidade num período. O **histograma de recursos** mostra a barra acima da linha.\n"
    "- **Suavização de recursos**: mover tarefas **só dentro da folga** (livre ou total). O fim do projeto e o caminho crítico não mudam; em compensação, nem sempre resolve tudo.\n"
    "- **Nivelamento de recursos**: quando a folga não basta, a tarefa espera o recurso ficar livre. O fim pode andar e, o mais importante, **o caminho crítico muda**: passa a incluir uma ligação de recurso (o Iberê termina B e só então começa C) que não existe no diagrama de rede. Uma tarefa que era crítica pode ganhar folga, e outra que tinha folga vira crítica.\n"
    "- **A ordem importa**: qual tarefa vai primeiro no recurso disputado? Compare as alternativas; dar prioridade à que alimenta a cadeia mais longa costuma ser a melhor aposta, mas confira a conta.\n"
    "A **corrente crítica** (Eliyahu Goldratt, 1997) leva isso a sério: é a cadeia mais longa considerando dependências de tarefa **e** de recurso. O método também propõe:\n"
    "- estimar cada tarefa sem a gordura individual (perto do provável) e juntar parte da segurança num **pulmão do projeto**, no fim;\n"
    "- pôr **pulmões de convergência** onde cadeias não críticas alimentam a corrente;\n"
    "- acompanhar o projeto pelo **consumo do pulmão** em relação ao avanço da corrente, e não pela data de cada tarefa;\n"
    "- evitar multitarefa nos recursos da corrente.\n"
    "Alternativas ao atraso existem (outra pessoa com a habilidade, hora extra pontual, mudar o método), e cada uma tem custo e risco.",
    "The critical path from world 3 assumes unlimited resources. When a resource is scarce, the schedule needs one more pass:\n"
    "- **Over-allocation**: someone (or some equipment) loaded beyond capacity in a period. The **resource histogram** shows the bar above the line.\n"
    "- **Resource smoothing**: moving tasks **only within their float** (free or total). The project end and the critical path don't change; on the other hand, it doesn't always fix everything.\n"
    "- **Resource levelling**: when float isn't enough, the task waits for the resource to be free. The end may move and, most importantly, **the critical path changes**: it now includes a resource link (Iberê finishes B and only then starts C) that doesn't exist in the network diagram. A task that was critical may gain float, and one that had float becomes critical.\n"
    "- **Order matters**: which task goes first on the contested resource? Compare the alternatives; prioritising the one that feeds the longest chain is usually the best bet, but check the numbers.\n"
    "**Critical chain** (Eliyahu Goldratt, 1997) takes this seriously: it is the longest chain considering task **and** resource dependencies. The method also proposes:\n"
    "- estimating each task without individual padding (close to the likely value) and pooling part of the safety in a **project buffer** at the end;\n"
    "- placing **feeding buffers** where non-critical chains join the chain;\n"
    "- tracking the project by **buffer consumption** against chain progress, rather than by each task's date;\n"
    "- avoiding multitasking on chain resources.\n"
    "Alternatives to delay exist (another person with the skill, one-off overtime, changing the method), and each one has a cost and a risk."),
  [termo(L("Suavização de recursos", "Resource smoothing"), L("Mover tarefas dentro da folga para tirar picos de carga, sem mudar o fim nem o caminho crítico.", "Moving tasks within float to remove load peaks, without changing the end or the critical path.")),
   termo(L("Nivelamento de recursos", "Resource levelling"), L("Ajustar datas pela disponibilidade do recurso, mesmo além da folga; pode atrasar o fim e muda o caminho crítico.", "Adjusting dates to resource availability, even beyond float; may delay the end and changes the critical path.")),
   termo(L("Corrente crítica", "Critical chain"), L("A cadeia mais longa considerando dependências de tarefa e de recurso, protegida por pulmões em vez de folgas em cada tarefa.", "The longest chain considering task and resource dependencies, protected by buffers rather than padding in each task.")),
   termo(L("Pulmão do projeto", "Project buffer"), L("Segurança agregada no fim da corrente crítica; o consumo dele mostra a saúde do prazo.", "Pooled safety at the end of the critical chain; its consumption shows the health of the deadline."))],
  [lab(L("Tire as sobrecargas com o menor fim possível. Davi prometeu o dia 12; descubra o que é de fato alcançável", "Remove the over-allocations with the earliest possible finish. Davi promised day 12; find out what's actually achievable"),
     "recursos", frentes_do_ibere(),
     [meta(L("Ninguém **sobrecarregado**", "Nobody **over-allocated**"), ["semSobrecarga"]),
      meta(L("**Precedências** respeitadas", "**Precedences** respected"), ["predsOk"]),
      meta(L("Cada tarefa com quem tem a **habilidade**", "Each task with someone who has the **skill**"), ["habilidadesOk"]),
      meta(L("Fim no **dia 13**, o melhor possível com um único Iberê", "Finish on **day 13**, the best possible with a single Iberê"), ["fimAte", 13])],
     [{"a": "mover", "tarefa": "h", "inicio": 4}, {"a": "mover", "tarefa": "c", "inicio": 8}, {"a": "mover", "tarefa": "e", "inicio": 11}, {"a": "mover", "tarefa": "f", "inicio": 13}],
     L("Duas sobrecargas, dois remédios. A calçada (H) não alimenta nada e tem folga: basta passá-la para os dias 4 e 5, quando a Turma do Concreto está livre (**suavização**, o fim não muda). O Iberê não cabe nas duas frentes: as estacas (B) vão primeiro porque alimentam a laje, a cadeia mais longa; as defensas (C) esperam até o dia 8, o guarda-corpo vai para o dia 11 e o comissionamento para o dia 13 (**nivelamento**). Fim: dia 13. O caminho crítico agora é A → B → (Iberê) → C → E → F, e a laje, que era crítica, ganhou 1 dia de folga.",
       "Two over-allocations, two remedies. The walkway (H) feeds nothing and has float: just move it to days 4 and 5, when the Concrete Crew is free (**smoothing**, the end doesn't change). Iberê can't cover both fronts: the piles (B) go first because they feed the slab, the longest chain; the fenders (C) wait until day 8, the guardrail moves to day 11 and commissioning to day 13 (**levelling**). Finish: day 13. The critical path is now A → B → (Iberê) → C → E → F, and the slab, which was critical, gained 1 day of float."),
     [L("Resolva primeiro a sobrecarga que tem folga para isso. Depois decida quem vai primeiro no Iberê.", "First fix the over-allocation that has float for it. Then decide who goes first on Iberê."),
      L("Se B esperar C, a laje atrasa junto. Teste C depois de B e empurre o que depende de C.", "If B waits for C, the slab slips with it. Try C after B and push what depends on C.")],
     permite=["mover", "atribuir"], mostrar=["folgas"],
     ajuda=L("Capacidade útil: 6 h por dia. O dia 1 é o primeiro dia do plano; uma tarefa de 4 dias que começa no dia 4 ocupa os dias 4 a 7 e a seguinte pode começar no dia 8.", "Useful capacity: 6 h a day. Day 1 is the first day of the plan; a 4-day task starting on day 4 takes days 4 to 7, and the next one can start on day 8.")),
   numero(L("O Davi insiste: “as defensas (C) são mais curtas, então deviam ir primeiro no Iberê”. Com C antes de B e todo o resto o mais cedo possível, em que dia termina o projeto?", "Davi insists: “the fenders (C) are shorter, so they should go first on Iberê”. With C before B and everything else as early as possible, on what day does the project finish?"),
     15,
     L("C ocupa o Iberê do dia 4 ao 6; B só começa no dia 7 e termina no 10; a laje (D), que depende de B, vai do dia 11 ao 14; o comissionamento fica no **dia 15**. O guarda-corpo fica pronto no dia 8 e espera à toa. A regra “mais curta primeiro” é boa para reduzir espera média numa fila, mas no cronograma o que manda é qual tarefa alimenta a cadeia mais longa. Dois dias de diferença, só pela ordem.",
       "C takes Iberê from day 4 to 6; B can only start on day 7 and ends on 10; the slab (D), which depends on B, runs from day 11 to 14; commissioning is on **day 15**. The guardrail is ready on day 8 and sits idle. “Shortest first” is a good rule to cut average waiting in a queue, but in a schedule what matters is which task feeds the longest chain. Two days' difference, just from the order."),
     [L("Desenhe a linha do Iberê: C, depois B. O que vem atrás de B?", "Draw Iberê's line: C, then B. What follows B?"),
      L("B termina no 10; some a laje (4 dias) e o comissionamento (1 dia).", "B ends on 10; add the slab (4 days) and commissioning (1 day).")],
     unidade=L("dia", "day"), tolerancia=0),
   classificar(L("Cada ação abaixo mexe no cronograma. Qual é o nome certo de cada uma?", "Each action below changes the schedule. What's the right name for each?"),
     [("suav", L("Suavização (dentro da folga)", "Smoothing (within float)")), ("nivel", L("Nivelamento (o recurso manda, o fim pode andar)", "Levelling (the resource rules, the end may move)")),
      ("compr", L("Compressão de cronograma (outro assunto)", "Schedule compression (a different topic)"))],
     [(L("Passar a calçada do dia 9 para o dia 4, onde ela ainda tem folga", "Moving the walkway from day 9 to day 4, where it still has float"), "suav"),
      (L("Atrasar a pintura 2 dias, sem passar da folga livre dela", "Delaying the painting by 2 days, without exceeding its free float"), "suav"),
      (L("Fazer as defensas só depois que o Iberê terminar as estacas, levando o fim de 12 para 13", "Doing the fenders only after Iberê finishes the piles, moving the end from 12 to 13"), "nivel"),
      (L("Empurrar a concretagem porque o pátio de armação só comporta uma turma, mesmo sem folga", "Pushing the pour because the rebar yard only holds one crew, even with no float"), "nivel"),
      (L("Pagar hora extra à Turma do Concreto para a laje sair em 3 dias em vez de 4", "Paying the Concrete Crew overtime so the slab takes 3 days instead of 4"), "compr"),
      (L("Começar o guarda-corpo antes de as defensas terminarem, aceitando risco de retrabalho", "Starting the guardrail before the fenders finish, accepting rework risk"), "compr")],
     L("**Suavização** respeita a folga e não mexe no fim. **Nivelamento** obedece ao recurso, mesmo que o fim ande e o caminho crítico mude (inclusive por espaço físico, que também é recurso). Hora extra para encurtar uma tarefa é **compressão** (crashing) e começar antes do fim da predecessora é **paralelismo** (fast tracking): as duas técnicas de compressão de cronograma do mundo 3.",
       "**Smoothing** respects float and leaves the end alone. **Levelling** obeys the resource, even if the end moves and the critical path changes (including physical space, which is also a resource). Overtime to shorten a task is **crashing** and starting before the predecessor ends is **fast tracking**: the two schedule compression techniques from world 3."),
     [L("A pergunta-chave: a ação respeita a folga ou não?", "The key question: does the action respect float or not?"),
      L("Se a ação gasta dinheiro ou aceita risco para encurtar, ela é do mundo 3.", "If the action spends money or accepts risk to shorten things, it belongs to world 3.")]),
   escolha(L("O Davi leu sobre corrente crítica e propõe: “mantemos as estimativas de cada tarefa com a folga de segurança de sempre e ainda colocamos 10 dias de pulmão no fim”. O que está errado?", "Davi read about critical chain and suggests: “we keep each task's estimate with the usual safety margin and also add 10 days of buffer at the end”. What's wrong?"),
     [(L("Conta a segurança duas vezes: o método tira a gordura de cada tarefa e junta só parte dela no pulmão, porque segurança agregada precisa de menos dias", "It counts safety twice: the method strips each task's padding and pools only part of it in the buffer, because pooled safety needs fewer days"), True,
       L("Isso: variações de tarefas diferentes se compensam em parte, então um pulmão agregado protege o fim com menos dias. E a gordura em cada tarefa tende a ser gasta (Parkinson).", "Right: variations in different tasks partly cancel out, so a pooled buffer protects the end with fewer days. And padding in each task tends to get used up (Parkinson).")),
      (L("Nada de errado: quanto mais segurança, melhor, e o pulmão no fim é uma garantia extra que só é usada se as folgas das tarefas se esgotarem", "Nothing's wrong: the more safety the better, and the buffer at the end is an extra guarantee used only if the task margins run out"), False,
       L("Segurança em excesso alonga o prazo prometido e é consumida pela lei de Parkinson e pela síndrome do estudante, sem proteger melhor.", "Excess safety stretches the promised date and gets eaten by Parkinson's law and student syndrome, without protecting any better.")),
      (L("O pulmão deveria ficar no começo do projeto, antes da primeira tarefa, para absorver os atrasos de mobilização antes que eles contaminem o resto do cronograma", "The buffer should sit at the start of the project, before the first task, to absorb mobilisation delays before they spread to the rest of the schedule"), False,
       L("O pulmão do projeto fica no fim da corrente; onde cadeias laterais entram na corrente vão os pulmões de convergência.", "The project buffer sits at the end of the chain; feeding buffers go where side chains join it."))],
     L("Corrente crítica: estimativas enxutas por tarefa, segurança agregada em pulmões (do projeto e de convergência) e gestão pelo consumo do pulmão. Somar a gordura de sempre e ainda um pulmão é só um cronograma mais longo.",
       "Critical chain: lean estimates per task, safety pooled in buffers (project and feeding) and management by buffer consumption. Adding the usual padding plus a buffer is just a longer schedule."),
     [L("Onde fica a segurança em cada abordagem?", "Where does the safety sit in each approach?"),
      L("Por que a soma das folgas individuais é maior do que a segurança que o conjunto precisa?", "Why is the sum of individual margins bigger than the safety the whole needs?")])],
  escolha(L("Na feira de ciências da escola de Luma, o único técnico de som precisa montar o auditório (3 h, palestra às 16 h) e o palco externo (4 h, show às 19 h). Os dois estavam marcados para as 12 h. Qual é a leitura certa?", "At the Luma school science fair, the only sound technician must set up the auditorium (3 h, talk at 4 pm) and the outdoor stage (4 h, show at 7 pm). Both were scheduled for noon. What's the right reading?"),
     [(L("O palco tem folga: depois do auditório (12 h às 15 h), o palco cabe das 15 h às 19 h, mas fica sem margem nenhuma e passa a ser o trecho crítico do dia", "The stage has float: after the auditorium (noon to 3 pm), the stage fits from 3 pm to 7 pm, but with no margin at all and it becomes the day's critical stretch"), True,
       L("Isso: a suavização resolve, mas consome toda a folga; qualquer atraso no auditório agora atinge o show.", "Right: smoothing solves it, but uses up all the float; any delay in the auditorium now hits the show.")),
      (L("Como cada montagem tem folga separadamente, o técnico pode fazer as duas ao mesmo tempo, alternando de hora em hora entre o auditório e o palco", "Since each setup has float separately, the technician can do both at once, switching every hour between the auditorium and the stage"), False,
       L("Folga de cada tarefa não soma capacidade; alternar ainda acrescenta troca de contexto e atrasa as duas.", "Each task's float doesn't add capacity; switching adds context-switching too and delays both.")),
      (L("O palco deve ir primeiro porque é a montagem mais longa, e a palestra pode atrasar meia hora, já que o público do auditório costuma chegar depois do horário", "The stage should go first because it's the longer setup, and the talk can start half an hour late, since the auditorium audience usually turns up after the advertised time"), False,
       L("Palco primeiro (12 h às 16 h) estoura a palestra das 16 h. “Mais longa primeiro” não é critério: o critério é prazo e folga.", "Stage first (noon to 4 pm) misses the 4 pm talk. “Longest first” isn't a criterion: deadlines and float are."))],
     L("Com recurso único, a sequência é decidida pelo prazo e pela folga, e o resultado precisa ser recalculado: a folga consumida transforma o que era tranquilo em crítico.",
       "With a single resource, the sequence is decided by deadlines and float, and the result must be recalculated: consumed float turns what was relaxed into critical."),
     [L("Faça a conta das duas ordens possíveis.", "Work out both possible orders."),
      L("Depois de escolher a ordem, quanta folga sobrou?", "Once you've picked the order, how much float is left?")]),
  L("Cronograma que ignora recursos é desejo: depois de nivelar, **recalcule o caminho crítico**, porque ele passa a incluir as passagens de recurso.",
    "A schedule that ignores resources is a wish: after levelling, **recalculate the critical path**, because it now includes the resource hand-offs."),
  [escolha(L("Qual é a diferença essencial entre suavização e nivelamento de recursos?", "What's the essential difference between resource smoothing and resource levelling?"),
     [(L("A suavização fica dentro da folga e não muda o fim; o nivelamento obedece ao recurso e pode mudar o fim e o caminho crítico", "Smoothing stays within float and keeps the end; levelling obeys the resource and may move the end and the critical path"), True,
       L("Isso.", "Right.")),
      (L("A suavização é feita pelo gerente do projeto e o nivelamento pelo gerente funcional, que é quem controla as pessoas da equipe", "Smoothing is done by the project manager and levelling by the functional manager, who controls the team's people"), False,
       L("Não é questão de quem faz, e sim de respeitar ou não a folga.", "It's not about who does it, but about whether float is respected.")),
      (L("A suavização vale para equipamentos e o nivelamento para pessoas, porque só as pessoas têm férias e jornada máxima de trabalho", "Smoothing applies to equipment and levelling to people, because only people have holidays and a maximum number of working hours"), False,
       L("Os dois valem para qualquer recurso; guindaste também tem manutenção e calendário.", "Both apply to any resource; cranes have maintenance and calendars too."))],
     L("Folga respeitada = suavização. Recurso manda, fim pode andar = nivelamento.", "Float respected = smoothing. Resource rules, end may move = levelling."),
     [L("O que acontece com o fim do projeto em cada uma?", "What happens to the project end in each?"), L("Pense na palavra folga.", "Think of the word float.")])],
  resumo=L("O Iberê não se divide: nivelar, recalcular o caminho crítico e conhecer a corrente crítica.", "Iberê can't be split: level, recalculate the critical path and meet the critical chain.")))

def quatro_frentes_da_lia():
    """Laboratório da m04c: a engenheira Lia é a única topógrafa e o Davi pôs as cinco frentes com ela, todas no dia 1."""
    return {"unidade": "dias", "dias": 8, "prazo": 6, "foco": 0.75,
        "pessoas": [
            {"id": "lia", "nome": "Lia", "cap": 8, "habilidades": ["topografia", "inspeção", "elétrica", "solda"]},
            {"id": "rui", "nome": "Rui", "cap": 8, "habilidades": ["elétrica"]},
            {"id": "tome", "nome": "Tomé", "cap": 8, "habilidades": ["solda", "inspeção"]},
            {"id": "nara", "nome": "Nara", "cap": 8, "habilidades": ["solda"]}],
        "tarefas": [
            {"id": "t1", "nome": L("Levantamento topográfico do cais", "Topographic survey of the pier"), "dur": 3, "horas_dia": 6, "hab": "topografia", "pessoa": "lia", "inicio": 1},
            {"id": "t2", "nome": L("Inspeção das soldas da laje", "Inspection of the slab welds"), "dur": 2, "horas_dia": 6, "hab": "inspeção", "pessoa": "lia", "inicio": 1},
            {"id": "t3", "nome": L("Ligação elétrica dos postes", "Electrical hook-up of the lamp posts"), "dur": 3, "horas_dia": 6, "hab": "elétrica", "pessoa": "lia", "inicio": 1},
            {"id": "t4", "nome": L("Solda dos guarda-corpos", "Welding the guardrails"), "dur": 3, "horas_dia": 6, "hab": "solda", "pessoa": "lia", "inicio": 1},
            {"id": "t5", "nome": L("Marcação do eixo das defensas", "Setting out the fender axis"), "dur": 2, "horas_dia": 6, "hab": "topografia", "preds": ["t1"], "pessoa": "lia", "inicio": 1}]}

M.append(missao("m04c", 4, L("Mais gente, mais rápido?", "More people, faster?"), "otter",
  L("A laje do Cais 3 está 2 semanas atrasada e o Davi tem duas ideias. Primeira: trazer 3 pessoas da Cooperativa de Pescadores para somar aos 5 da Turma do Concreto nas últimas duas semanas. Segunda: deixar a engenheira Lia “tocando tudo ao mesmo tempo”: topografia, inspeção de solda, elétrica e guarda-corpo, para nenhuma frente ficar parada. A Otter pergunta quanto tempo cada pessoa nova leva para render e quem vai ensiná-las.",
    "Pier 3's deck slab is 2 weeks late and Davi has two ideas. First: bring in 3 people from the Fishers' Cooperative to join the Concrete Crew's 5 for the last two weeks. Second: leave engineer Lia “running everything at once”: surveying, weld inspection, electrics and guardrail, so no front sits idle. Otter asks how long each new person takes to become productive, and who's going to teach them."),
  L("Três armadilhas de recursos que parecem boas ideias:\n"
    "- **Multitarefa e troca de contexto**: três trabalhos de 10 dias feitos em sequência entregam nos dias 10, 20 e 30 (média 20). Intercalados, os três saem perto do dia 30, e cada troca custa (retomar, lembrar onde parou, montar o equipamento de novo). Com 20% de perda nas trocas, os três terminam por volta do dia 37,5. **Terminar antes de começar** encurta cada entrega sem ninguém trabalhar mais.\n"
    "- **Lei de Brooks** (Fred Brooks, 1975, sobre software): pôr gente num projeto atrasado o atrasa mais. As causas valem fora do software: **rampa de aprendizagem** (quem ensina são justamente os mais produtivos), **canais de comunicação** que crescem como n(n−1)/2, e **trabalho indivisível** ou limitado por espaço (a cura do concreto não acelera com mais gente; só cabem 6 pessoas no pátio de armação). Não é lei da física: gente experiente, que entra cedo, numa frente independente e divisível, ajuda de verdade.\n"
    "- **Pessoa-chave**: quando só uma pessoa sabe fazer algo, ela vira o gargalo do projeto e um risco (o **fator ônibus** é 1). A **matriz de habilidades** (pessoas × habilidades, com níveis como aprende, faz com apoio, faz sozinho, ensina) mostra isso antes que vire crise.\n"
    "Respostas para a pessoa-chave: tirar dela tudo o que outros podem fazer, **parear** para formar uma segunda pessoa, documentar o jeito de fazer e proteger o tempo dela das interrupções. Recurso escasso se usa só onde ele é insubstituível.",
    "Three resource traps that look like good ideas:\n"
    "- **Multitasking and context switching**: three 10-day jobs done in sequence deliver on days 10, 20 and 30 (average 20). Interleaved, all three come out near day 30, and every switch costs something (picking up again, remembering where you were, setting up the kit again). With 20% lost to switching, all three finish around day 37.5. **Finish before you start** shortens every delivery without anyone working harder.\n"
    "- **Brooks's law** (Fred Brooks, 1975, about software): adding people to a late project makes it later. The causes hold outside software: the **learning ramp** (the people who teach are precisely the most productive), **communication channels** that grow as n(n−1)/2, and **indivisible work** or work limited by space (concrete curing doesn't speed up with more people; only 6 people fit in the rebar yard). It's not a law of physics: experienced people, joining early, on an independent, divisible front, really do help.\n"
    "- **Key person**: when only one person can do something, they become the project's bottleneck and a risk (the **bus factor** is 1). A **skills matrix** (people × skills, with levels such as learning, does with support, does alone, teaches) shows this before it becomes a crisis.\n"
    "Responses to a key person: take away everything others can do, **pair** to train a second person, document how it's done and shield their time from interruptions. A scarce resource is used only where it can't be replaced."),
  [termo(L("Troca de contexto", "Context switching"), L("Tempo perdido ao alternar entre trabalhos: retomar, relembrar, remontar. Multitarefa atrasa todas as entregas.", "Time lost when switching between jobs: resuming, recalling, setting up again. Multitasking delays every delivery.")),
   termo(L("Lei de Brooks", "Brooks's law"), L("Adicionar pessoas a um projeto atrasado tende a atrasá-lo mais, por rampa de aprendizagem, comunicação e trabalho indivisível.", "Adding people to a late project tends to make it later, through the learning ramp, communication and indivisible work.")),
   termo(L("Matriz de habilidades", "Skills matrix"), L("Quadro pessoas × habilidades com o nível de cada um; revela pessoas-chave e onde formar substitutos.", "A people × skills grid with each person's level; reveals key people and where to train back-ups.")),
   termo(L("Fator ônibus", "Bus factor"), L("Quantas pessoas precisariam faltar de repente para o trabalho parar. Fator 1 é um risco.", "How many people would have to suddenly disappear for the work to stop. A factor of 1 is a risk."))],
  [lab(L("Redistribua as frentes da Lia: ela fica só com o que ninguém mais faz, cada tarefa com quem sabe, e tudo pronto até o dia 5", "Redistribute Lia's fronts: she keeps only what nobody else can do, each task with someone who can, and everything done by day 5"),
     "recursos", quatro_frentes_da_lia(),
     [meta(L("Ninguém **sobrecarregado**", "Nobody **overloaded**"), ["semSobrecarga"]),
      meta(L("Cada tarefa com quem tem a **habilidade**", "Each task with someone who has the **skill**"), ["habilidadesOk"]),
      meta(L("A Lia com **no máximo 2 tarefas**", "Lia with **at most 2 tasks**"), ["maxTarefas", "lia", 2]),
      meta(L("**Precedências** respeitadas (a marcação depende do levantamento)", "**Precedences** respected (setting out depends on the survey)"), ["predsOk"]),
      meta(L("Tudo pronto até o **dia 5**", "Everything done by **day 5**"), ["fimAte", 5])],
     [{"a": "atribuir", "tarefa": "t2", "pessoa": "tome"}, {"a": "atribuir", "tarefa": "t3", "pessoa": "rui"}, {"a": "atribuir", "tarefa": "t4", "pessoa": "nara"}, {"a": "mover", "tarefa": "t5", "inicio": 4}],
     L("A matriz de habilidades mostra a pessoa-chave: só a Lia faz topografia. Então ela fica com o levantamento (dias 1 a 3) e a marcação, que depende dele (dias 4 e 5). O resto sai dela: inspeção para o Tomé, elétrica para o Rui, guarda-corpo para a Nara. Tudo termina no dia 5. Note o que a matriz também diz: o fator ônibus da topografia é 1. A próxima marcação deveria ser feita em par, com a Lia ensinando alguém.",
       "The skills matrix reveals the key person: only Lia does surveying. So she keeps the survey (days 1 to 3) and the setting out, which depends on it (days 4 and 5). The rest leaves her: inspection to Tomé, electrics to Rui, guardrail to Nara. Everything finishes on day 5. Notice what the matrix also says: surveying has a bus factor of 1. The next setting out should be done in pairs, with Lia teaching someone."),
     [L("Comece pelo que só a Lia sabe fazer. O resto tem outro dono possível?", "Start with what only Lia can do. Does the rest have another possible owner?"),
      L("Confira as habilidades de Tomé, Rui e Nara. A marcação só começa quando o levantamento termina.", "Check Tomé's, Rui's and Nara's skills. Setting out only starts when the survey ends.")],
     permite=["atribuir", "mover", "soltar"],
     ajuda=L("Capacidade útil: 6 h por dia. O dia 1 é o primeiro dia do plano; uma tarefa de 3 dias que começa no dia 1 ocupa os dias 1 a 3.", "Useful capacity: 6 h a day. Day 1 is the first day of the plan; a 3-day task starting on day 1 takes days 1 to 3.")),
   numero(L("A Turma do Concreto tem 5 pessoas. Com as 3 da Cooperativa, quantos **canais de comunicação** possíveis passam a existir entre as 8 pessoas?", "The Concrete Crew has 5 people. With the 3 from the Cooperative, how many possible **communication channels** exist among the 8 people?"),
     28,
     L("Canais = n(n−1)/2. Com 5 pessoas: 5 × 4 / 2 = 10. Com 8: 8 × 7 / 2 = **28**. A equipe cresceu 60%, os canais cresceram 180%. Nem todo canal vira conversa, mas cada pessoa nova precisa saber o que as outras estão fazendo, e o alinhamento passa a custar horas que antes iam para a laje.",
       "Channels = n(n−1)/2. With 5 people: 5 × 4 / 2 = 10. With 8: 8 × 7 / 2 = **28**. The crew grew 60%, the channels grew 180%. Not every channel becomes a conversation, but every new person needs to know what the others are doing, and alignment starts costing hours that used to go into the slab."),
     [L("Cada par de pessoas é um canal. Quantos pares existem entre 8 pessoas?", "Each pair of people is a channel. How many pairs are there among 8 people?"),
      L("Use n(n−1)/2.", "Use n(n−1)/2.")],
     unidade=L("canais", "channels"), tolerancia=0),
   escolha(L("O que falta na laje: 7 dias de cura do concreto, a armação da última faixa (o pátio comporta 6 pessoas) e, em paralelo, a calçada de acesso, que ninguém começou. Onde as 3 pessoas da Cooperativa ajudam mais?", "What's left on the slab: 7 days of concrete curing, the rebar for the last strip (the yard holds 6 people) and, in parallel, the access walkway, which nobody has started. Where do the 3 people from the Cooperative help most?"),
     [(L("Na calçada, uma frente independente e divisível, com um veterano passando o serviço no primeiro dia; a armação e a cura ficam com quem já está nelas", "On the walkway, an independent and divisible front, with a veteran briefing them on day one; the rebar and the curing stay with those already on them"), True,
       L("Isso: frente independente evita disputar espaço e conversa com a turma da laje, e a rampa de aprendizagem não cai no caminho crítico.", "Right: an independent front avoids competing for space and conversation with the slab crew, and the learning ramp doesn't land on the critical path.")),
      (L("Na armação da última faixa, porque mais gente amarrando ferro termina antes e o pátio, com um pouco de organização, comporta mais do que as 6 pessoas previstas", "On the rebar for the last strip, because more people tying steel finish sooner and the yard, with a little organisation, holds more people than the 6 planned"), False,
       L("O pátio é o limite físico; gente além dele atrapalha, e os veteranos param para ensinar justo no caminho crítico.", "The yard is the physical limit; people beyond it get in the way, and the veterans stop to teach right on the critical path.")),
      (L("Na cura do concreto, revezando a molhagem da laje em turnos, para que o concreto atinja a resistência em menos dos 7 dias previstos", "On the concrete curing, taking turns wetting the slab in shifts, so the concrete reaches strength in fewer than the 7 planned days"), False,
       L("A cura é química e indivisível: molhar direito é necessário, mas mais gente não encurta os 7 dias.", "Curing is chemical and indivisible: proper wetting is needed, but more people don't shorten the 7 days."))],
     L("A Lei de Brooks é uma tendência, não uma proibição. Gente nova rende onde o trabalho se divide, há espaço, a frente é independente e alguém que não está no caminho crítico pode orientar.",
       "Brooks's law is a tendency, not a ban. New people pay off where the work splits, there's space, the front is independent and someone off the critical path can guide them."),
     [L("Em qual das três frentes mais mãos realmente encurtam o tempo?", "On which of the three fronts do more hands really shorten the time?"),
      L("Descarte o que é indivisível e o que já está no limite de espaço.", "Rule out what's indivisible and what's already at its space limit.")]),
   multipla(L("Em quais condições pôr mais pessoas num trabalho atrasado **tende a ajudar**? Marque todas.", "Under which conditions does adding people to a late job **tend to help**? Tick all."),
     [(L("O trabalho se divide em partes independentes", "The work splits into independent parts"), True),
      (L("As pessoas novas já têm experiência nesse tipo de serviço", "The new people already have experience in this kind of work"), True),
      (L("Elas entram cedo, com tempo para a rampa de aprendizagem", "They join early, with time for the learning ramp"), True),
      (L("O que falta é uma espera fixa, como cura ou secagem", "What's left is a fixed wait, such as curing or drying"), False),
      (L("O espaço físico de trabalho já está lotado", "The physical workspace is already full"), False),
      (L("Quem vai ensinar é a pessoa-chave do caminho crítico", "The person who will teach is the key person on the critical path"), False)],
     L("Ajuda: trabalho divisível, gente experiente, entrada cedo. Atrapalha: espera fixa (nenhuma mão acelera), espaço lotado e treinamento feito justamente por quem segura o caminho crítico, que é a forma mais cara de ensinar.",
       "Helps: divisible work, experienced people, joining early. Hurts: fixed waits (no hand speeds them up), a full workspace and training done by exactly the person holding the critical path, the most expensive way to teach."),
     [L("Pense nas três causas da Lei de Brooks: rampa, comunicação e indivisibilidade.", "Think of the three causes behind Brooks's law: ramp, communication and indivisibility."),
      L("Cada condição falsa piora uma dessas três causas.", "Each false condition worsens one of those three causes.")])],
  escolha(L("Num escritório de contabilidade, a contadora sênior está com 5 declarações abertas ao mesmo tempo, cada uma com cerca de 2 dias de trabalho. Os clientes ligam todo dia perguntando. O que mais reduz o tempo de espera dos clientes?", "In an accounting office, the senior accountant has 5 tax returns open at once, each about 2 days of work. Clients call every day asking. What cuts clients' waiting time the most?"),
     [(L("Fechar uma declaração por vez, na ordem combinada: a primeira sai em 2 dias, não em 10, e as trocas de contexto somem", "Close one return at a time, in the agreed order: the first comes out in 2 days, not 10, and all the costly context switches disappear"), True,
       L("Isso: em sequência as entregas saem nos dias 2, 4, 6, 8 e 10 (média 6); intercaladas, todas perto do 10 ou depois.", "Right: in sequence deliveries come on days 2, 4, 6, 8 and 10 (average 6); interleaved, all near day 10 or later.")),
      (L("Trabalhar um pouco em cada uma todos os dias, para que todos os clientes vejam avanço e ninguém se sinta esquecido pelo escritório", "Work a little on each every day, so every client sees progress and nobody feels forgotten by the office"), False,
       L("Avanço visível não é entrega: todas terminam juntas, perto do fim, e cada troca ainda custa tempo.", "Visible progress isn't delivery: they all finish together, near the end, and every switch costs time.")),
      (L("Contratar um auxiliar temporário para dividir cada declaração ao meio entre os dois e entregar tudo na metade do tempo", "Hire a temporary assistant to split each return in half between the two of them, so the whole batch is delivered in half the time"), False,
       L("Dividir uma declaração exige passar contexto, conferir o trabalho do outro e ensinar: é a Lei de Brooks no escritório.", "Splitting a return means handing over context, checking the other's work and teaching: Brooks's law in the office."))],
     L("Menos trabalho em andamento por pessoa encurta o tempo de cada entrega. É a mesma ideia que o Kanban vai formalizar no mundo 6.",
       "Less work in progress per person shortens each delivery's time. It's the same idea Kanban will formalise in world 6."),
     [L("Quando sai a primeira declaração em cada jeito de trabalhar?", "When does the first return come out under each way of working?"),
      L("Compare a média dos dias de entrega.", "Compare the average delivery day.")]),
  L("Antes de pôr gente nova, pergunte se o trabalho se divide, quem vai ensinar e quantas conversas a mais isso cria; antes de dividir alguém em quatro frentes, **termine uma**.",
    "Before adding new people, ask whether the work splits, who'll teach and how many extra conversations it creates; before splitting someone across four fronts, **finish one**."),
  [escolha(L("Por que a pessoa-chave é ao mesmo tempo gargalo e risco?", "Why is a key person both a bottleneck and a risk?"),
     [(L("Tudo que só ela sabe fazer espera na fila dela, e se ela faltar esse trabalho para por completo", "Everything only she can do queues up for her, and if she's away that work stops completely"), True,
       L("Isso: fator ônibus 1.", "Right: bus factor 1.")),
      (L("Porque ela costuma ganhar mais que os outros, e o custo do projeto sobe toda vez que ela é alocada numa tarefa", "Because she usually earns more than the others, and project cost rises every time she's assigned to a task"), False,
       L("O problema não é o salário, é a dependência.", "The issue isn't salary, it's dependency.")),
      (L("Porque pessoas muito experientes tendem a resistir a mudanças de plano e atrasam as decisões da equipe toda", "Because very experienced people tend to resist plan changes and slow down the whole team's decisions"), False,
       L("Isso é um estereótipo, não a mecânica do gargalo.", "That's a stereotype, not the mechanics of a bottleneck."))],
     L("A matriz de habilidades mostra a dependência; pareamento e documentação a reduzem.", "The skills matrix shows the dependency; pairing and documentation reduce it."),
     [L("O que acontece com o trabalho dela quando ela está ocupada?", "What happens to her work when she's busy?"), L("E quando ela não vem?", "And when she doesn't show up?")])],
  resumo=L("Mais gente nem sempre acelera, multitarefa atrasa tudo e a pessoa-chave precisa de um substituto.", "More people don't always speed things up, multitasking delays everything and the key person needs a back-up."),
  aparte=("davi", L("Com 8 pessoas a laje sai na metade do tempo, né?", "With 8 people the slab takes half the time, right?"))))

# ======================= Mundo 5 · Risk (Farol) =======================

REGUA_IMPACTO = L("Régua de impacto do Cais 3: 1 = até R$ 5 mil · 2 = até R$ 20 mil · 3 = até R$ 50 mil · 4 = até R$ 150 mil · 5 = acima de R$ 150 mil ou risco à vida. Probabilidade: até 10% = 1 · até 30% = 2 · até 50% = 3 · até 70% = 4 · acima = 5.",
                  "Pier 3 impact scale: 1 = up to R$ 5k · 2 = up to R$ 20k · 3 = up to R$ 50k · 4 = up to R$ 150k · 5 = above R$ 150k or risk to life. Probability: up to 10% = 1 · up to 30% = 2 · up to 50% = 3 · up to 70% = 4 · above = 5.")

def registro_do_davi():
    """Laboratório da m05a: o registro mistura riscos, problemas e oportunidades, e ninguém é dono de nada."""
    return {"escala": 5, "itens": [
        {"id": "r1", "texto": L("Devido às cheias de março, o rio pode passar da cota 4,5 m e alagar o canteiro, parando a concretagem", "Because of the March floods, the river may rise above the 4.5 m mark and flood the site, halting the concrete pour"), "tipo_certo": "risco"},
        {"id": "p1", "texto": L("A bomba de drenagem queimou hoje cedo e a ensecadeira está acumulando água", "The drainage pump burned out this morning and the cofferdam is filling with water"), "tipo_certo": "problema", "respostas_ok": ["resolver"]},
        {"id": "r2", "texto": L("Se a galvanização do Estaleiro Maré Alta tiver fila, as vigas podem chegar 10 dias atrasadas", "If Maré Alta Shipyard's galvanising line has a queue, the beams may arrive 10 days late"), "tipo_certo": "risco"},
        {"id": "o1", "texto": L("Se vigas e guarda-corpos forem pedidos juntos até o dia 15, o Estaleiro pode dar 10% de desconto", "If beams and guardrails are ordered together by the 15th, the Shipyard may give a 10% discount"), "tipo_certo": "oportunidade"},
        {"id": "p2", "texto": L("A Prefeitura avisou ontem que a licença de ocupação da calçada só sai no mês que vem", "City Hall said yesterday that the walkway occupation permit won't come until next month"), "tipo_certo": "problema", "respostas_ok": ["resolver"]},
        {"id": "o2", "texto": L("A Associação dos Comerciantes pode patrocinar a iluminação se o cais tiver pontos de energia para as barracas", "The Traders' Association may sponsor the lighting if the pier has power points for the stalls"), "tipo_certo": "oportunidade"},
        {"id": "r3", "texto": L("A locadora pode pedir o guindaste de volta em abril, quando começa a safra no porto vizinho", "The hire company may recall the crane in April, when the harvest season starts at the neighbouring port"), "tipo_certo": "risco"}]}

M.append(missao("m05a", 5, L("O que pode acontecer, e o que já aconteceu", "What might happen, and what already has"), "otter",
  L("No Farol, o Davi mostra o registro de riscos da temporada de chuvas: “chuva”, “fornecedor”, “atraso”, “a bomba de drenagem queimou hoje” e “tudo pode dar errado”. Cinco linhas, nenhum dono, nenhuma data. A Otter lembra que a temporada vai de março a maio e que, nos últimos 10 anos, o rio passou da cota 4,5 m em 3 deles. Antes de discutir quanto cada coisa pesa, é preciso escrever direito o que pode acontecer.",
    "At the Lighthouse, Davi shows the rainy-season risk register: “rain”, “supplier”, “delay”, “the drainage pump burned out today” and “anything can go wrong”. Five lines, no owner, no dates. Otter points out that the season runs from March to May and that, in the last 10 years, the river rose above the 4.5 m mark in 3 of them. Before arguing about how much each thing weighs, what might happen has to be written down properly."),
  L("Um **risco** é um evento ou condição incerta que, se ocorrer, afeta pelo menos um objetivo do projeto (prazo, custo, qualidade, segurança). Ele tem dois sentidos:\n"
    "- **ameaça**, se o efeito é negativo;\n"
    "- **oportunidade**, se é positivo (um desconto, uma verba, uma técnica mais rápida). Oportunidade também se gerencia, senão ela passa.\n"
    "Um **problema** (issue) já aconteceu: não tem probabilidade, tem solução, prazo e dono, e vai para o registro de problemas. Risco que se materializa vira problema.\n"
    "Para escrever um risco que dê para gerenciar, use **causa, evento e efeito**: “Devido a [causa conhecida], pode ocorrer [evento incerto], o que levaria a [efeito nos objetivos]”. “Chuva” não é risco, é causa; “atraso” não é risco, é efeito. O **registro de riscos** guarda, para cada um: descrição, probabilidade, impacto, **dono** (uma pessoa, não “a equipe”), resposta, **gatilho** (o sinal de que está para acontecer) e situação.\n"
    "Nem toda incerteza cabe numa linha de evento:\n"
    "- **Variabilidade**: a produtividade da Turma do Concreto oscila entre 18 e 26 m³ por dia. Não “acontece ou não”: sempre varia. Trata-se com estimativa de três pontos, reservas e pulmões.\n"
    "- **Ambiguidade**: a portaria nova da Capitania pede “sinalização adequada” sem dizer qual. Trata-se com consulta, protótipo, decisão registrada e elaboração progressiva.\n"
    "- **Riscos emergentes** (os desconhecidos): ninguém consegue listá-los; contra eles valem a reserva gerencial e a capacidade de reagir (resiliência).\n"
    "Por fim, há os **riscos individuais** e o **risco geral do projeto**: a exposição do projeto inteiro, que é mais do que a soma das linhas.",
    "A **risk** is an uncertain event or condition that, if it occurs, affects at least one project objective (schedule, cost, quality, safety). It comes in two directions:\n"
    "- a **threat**, if the effect is negative;\n"
    "- an **opportunity**, if it's positive (a discount, a grant, a faster technique). Opportunities need managing too, or they slip away.\n"
    "An **issue** has already happened: it has no probability, it has a fix, a deadline and an owner, and it goes on the issue log. A risk that materialises becomes an issue.\n"
    "To write a risk you can manage, use **cause, event and effect**: “Because of [known cause], [uncertain event] may occur, which would lead to [effect on objectives]”. “Rain” isn't a risk, it's a cause; “delay” isn't a risk, it's an effect. The **risk register** keeps, for each one: description, probability, impact, **owner** (one person, not “the team”), response, **trigger** (the signal that it's about to happen) and status.\n"
    "Not all uncertainty fits on an event line:\n"
    "- **Variability**: the Concrete Crew's output swings between 18 and 26 m³ a day. It doesn't “happen or not”: it always varies. It's handled with three-point estimates, reserves and buffers.\n"
    "- **Ambiguity**: the Harbour Office's new rule asks for “adequate signage” without saying which. It's handled with consultation, prototypes, recorded decisions and progressive elaboration.\n"
    "- **Emergent risks** (the unknowns): nobody can list them; what protects against them is the management reserve and the ability to react (resilience).\n"
    "Finally, there are **individual risks** and **overall project risk**: the exposure of the whole project, which is more than the sum of the lines."),
  [termo(L("Risco", "Risk"), L("Evento ou condição incerta que, se ocorrer, afeta um objetivo; pode ser ameaça ou oportunidade.", "An uncertain event or condition that, if it occurs, affects an objective; can be a threat or an opportunity.")),
   termo(L("Problema", "Issue"), L("Algo que já aconteceu e precisa de solução; não se gerencia com probabilidade.", "Something that has already happened and needs a fix; not managed with probability.")),
   termo(L("Causa, evento, efeito", "Cause, event, effect"), L("Forma de escrever o risco: devido a uma causa, pode ocorrer um evento, levando a um efeito nos objetivos.", "A way of writing a risk: because of a cause, an event may occur, leading to an effect on objectives.")),
   termo(L("Incerteza não-evento", "Non-event uncertainty"), L("Variabilidade (o valor sempre oscila) e ambiguidade (não se sabe o que vale); pedem tratamento diferente do registro de eventos.", "Variability (the value always swings) and ambiguity (it's unclear what applies); they need different handling from the event register."))],
  [lab(L("Arrume o registro: classifique cada linha, dê um dono a cada uma e trate os problemas como problemas", "Fix the register: classify each line, give each one an owner and treat the issues as issues"),
     "riscos", registro_do_davi(),
     [meta(L("Cada linha classificada como **risco**, **problema** ou **oportunidade**", "Each line classified as **risk**, **issue** or **opportunity**"), ["classificouCerto"]),
      meta(L("Todas as linhas com um **dono**", "Every line with an **owner**"), ["todosComDono"]),
      meta(L("Os problemas com a resposta **resolver**", "The issues with the response **resolve**"), ["respostasOk"])],
     [{"a": "classificar", "id": "r1", "tipo": "risco"}, {"a": "classificar", "id": "p1", "tipo": "problema"}, {"a": "classificar", "id": "r2", "tipo": "risco"},
      {"a": "classificar", "id": "o1", "tipo": "oportunidade"}, {"a": "classificar", "id": "p2", "tipo": "problema"}, {"a": "classificar", "id": "o2", "tipo": "oportunidade"},
      {"a": "classificar", "id": "r3", "tipo": "risco"},
      {"a": "dono", "id": "r1", "quem": "Lia"}, {"a": "dono", "id": "p1", "quem": "Marta"}, {"a": "dono", "id": "r2", "quem": "Davi"},
      {"a": "dono", "id": "o1", "quem": "Davi"}, {"a": "dono", "id": "p2", "quem": "Otter"}, {"a": "dono", "id": "o2", "quem": "Otter"},
      {"a": "dono", "id": "r3", "quem": "Lia"},
      {"a": "responder", "id": "p1", "r": "resolver"}, {"a": "responder", "id": "p2", "r": "resolver"}],
     L("A bomba queimada e a licença atrasada **já aconteceram**: são problemas, com dono e solução hoje, não probabilidade. Cheia, fila na galvanização e guindaste chamado de volta são **ameaças**; desconto e patrocínio são **oportunidades**, que também precisam de dono, senão o prazo do dia 15 passa sem ninguém agir. Note que cada linha boa diz a causa e o efeito, o que permite pensar numa resposta.",
       "The burned-out pump and the delayed permit **have already happened**: they're issues, with an owner and a fix today, not a probability. Flood, galvanising queue and crane recall are **threats**; discount and sponsorship are **opportunities**, which also need an owner, or the 15th will pass with nobody acting. Notice that each good line states the cause and the effect, which makes it possible to think of a response."),
     [L("Pergunte de cada linha: isso já aconteceu ou ainda pode acontecer?", "Ask of each line: has this already happened, or might it still happen?"),
      L("Se pode acontecer, o efeito é bom ou ruim para o projeto? Dono é uma pessoa com nome.", "If it might happen, is the effect good or bad for the project? An owner is a person with a name.")],
     permite=["classificar", "dono", "responder", "gatilho"]),
   classificar(L("A Otter separou as incertezas do Cais 3. Que tipo é cada uma?", "Otter sorted Pier 3's uncertainties. What type is each one?"),
     [("risco", L("Risco (evento que pode ocorrer)", "Risk (event that may occur)")), ("var", L("Variabilidade (sempre oscila)", "Variability (always swings)")),
      ("amb", L("Ambiguidade (não se sabe o que vale)", "Ambiguity (unclear what applies)")), ("prob", L("Problema (já aconteceu)", "Issue (already happened)"))],
     [(L("A produtividade da Turma do Concreto vai de 18 a 26 m³ por dia", "The Concrete Crew's output ranges from 18 to 26 m³ a day"), "var"),
      (L("O prazo de entrega do aço varia de 6 a 11 dias a cada pedido", "Steel delivery time varies from 6 to 11 days per order"), "var"),
      (L("A portaria da Capitania pede “sinalização adequada” sem dizer qual", "The Harbour Office rule asks for “adequate signage” without saying which"), "amb"),
      (L("Ninguém sabe se a Associação dos Comerciantes quer o cais aberto à noite", "Nobody knows whether the Traders' Association wants the pier open at night"), "amb"),
      (L("O Estaleiro pode atrasar as vigas se a galvanização tiver fila", "The Shipyard may delay the beams if galvanising has a queue"), "risco"),
      (L("A Prefeitura pode liberar verba extra para a iluminação", "City Hall may release extra funds for lighting"), "risco"),
      (L("A betoneira quebrou ontem e a concretagem foi suspensa", "The concrete mixer broke yesterday and the pour was suspended"), "prob")],
     L("**Variabilidade** não acontece ou deixa de acontecer: sempre oscila, e se trata com faixas de estimativa e pulmões. **Ambiguidade** é não saber o que vale (requisito ou regra sem definição) e se trata perguntando, prototipando e registrando a decisão. **Risco** é evento incerto, ameaça (fila na galvanização) ou oportunidade (verba). **Problema** é o que já ocorreu. Escrever “a produtividade pode variar, probabilidade 50%” no registro esconde a incerteza em vez de tratá-la.",
       "**Variability** doesn't happen or not happen: it always swings, and it's handled with estimate ranges and buffers. **Ambiguity** is not knowing what applies (an undefined requirement or rule) and is handled by asking, prototyping and recording the decision. **Risk** is an uncertain event, threat (galvanising queue) or opportunity (funds). **Issue** is what already happened. Writing “output may vary, probability 50%” in the register hides the uncertainty instead of handling it."),
     [L("Faz sentido perguntar “qual a probabilidade de acontecer?”. Se não faz, não é evento.", "Does it make sense to ask “what's the probability of it happening?”. If not, it's not an event."),
      L("Oscilar sempre é uma coisa; não saber qual regra vale é outra.", "Always swinging is one thing; not knowing which rule applies is another.")]),
   escolha(L("Qual destas linhas está escrita de um jeito que permite gerenciar o risco?", "Which of these lines is written in a way that lets you manage the risk?"),
     [(L("Devido à cheia de março, o rio pode passar da cota 4,5 m e alagar o canteiro, parando a concretagem por até 10 dias", "Because of the March flood, the river may rise above 4.5 m and flood the site, halting the pour for up to 10 days"), True,
       L("Isso: causa conhecida (cheia), evento incerto (passar da cota) e efeito medido (10 dias sem concretar). Dá para pensar em gatilho (a régua) e em resposta.", "Right: known cause (flood), uncertain event (passing the mark) and measured effect (10 days without pouring). You can think of a trigger (the gauge) and a response.")),
      (L("Risco de chuva forte no canteiro do Cais 3 durante a temporada, com possível prejuízo de prazo e de custo para a obra", "Risk of heavy rain on the Pier 3 site during the season, with possible schedule and cost losses for the works as a whole"), False,
       L("Chuva é causa, não evento, e “prejuízo de prazo e custo” não mede nada: não dá para dizer o que fazer nem quando.", "Rain is a cause, not an event, and “schedule and cost losses” measures nothing: you can't say what to do or when.")),
      (L("Atraso de 10 dias na concretagem da laje do Cais 3 por causa das chuvas fortes de março e abril, na temporada de cheias", "A 10-day delay in pouring Pier 3's slab because of the heavy rains expected in March and April, during the flood season"), False,
       L("Está escrito como fato consumado (e é só o efeito). Ou é um problema, ou falta o evento incerto que levaria a ele.", "It's written as a done deal (and is only the effect). Either it's an issue, or the uncertain event leading to it is missing."))],
     L("Causa, evento e efeito tornam o risco gerenciável: a causa mostra onde prevenir, o evento mostra o gatilho, o efeito mede o impacto.",
       "Cause, event and effect make a risk manageable: the cause shows where to prevent, the event shows the trigger, the effect measures the impact."),
     [L("Procure as três partes: causa, evento incerto, efeito medido.", "Look for the three parts: cause, uncertain event, measured effect."),
      L("Desconfie de frases que só nomeiam um fenômeno ou que já dão como certo.", "Be wary of lines that only name a phenomenon or treat it as certain.")])],
  escolha(L("A comissão do festival de música da praça de Luma montou o registro de riscos. Qual linha está no lugar errado?", "The Luma square music festival committee built its risk register. Which line is in the wrong place?"),
     [(L("O patrocinador principal confirmou ontem que vai cortar metade da verba prometida para o palco e para o som", "The main sponsor confirmed yesterday that it will cut half of the funds promised for the stage and the sound system"), True,
       L("Isso: já aconteceu. É um problema, que pede decisão agora (outro patrocínio, palco menor), não probabilidade.", "Right: it already happened. It's an issue that needs a decision now (another sponsor, a smaller stage), not a probability.")),
      (L("Se a previsão de chuva passar de 60% na véspera, o público pode cair pela metade e a venda de comida também", "If the rain forecast exceeds 60% the day before, attendance may halve and so may food sales"), False,
       L("É um risco bem escrito, com gatilho (previsão acima de 60%) e efeito.", "It's a well-written risk, with a trigger (forecast above 60%) and an effect.")),
      (L("Uma rádio regional pode transmitir o show ao vivo se a comissão enviar a programação até a sexta-feira", "A regional radio station may broadcast the show live if the committee sends the line-up by Friday"), False,
       L("É uma oportunidade, e tem até prazo para agir.", "It's an opportunity, and it even has a deadline to act on."))],
     L("O registro de riscos é para o que pode acontecer, ameaças e oportunidades. O que já aconteceu vai para o registro de problemas, com dono e prazo.",
       "The risk register is for what might happen, threats and opportunities. What has already happened goes on the issue log, with an owner and a deadline."),
     [L("Qual linha não tem incerteza nenhuma?", "Which line has no uncertainty at all?"),
      L("Olhe o tempo verbal de cada uma.", "Look at the tense of each one.")]),
  L("Escreva risco como **causa, evento e efeito**, com um dono; o que já aconteceu é **problema**, e incerteza que não é evento (variabilidade, ambiguidade) pede outro tratamento.",
    "Write a risk as **cause, event and effect**, with an owner; what has already happened is an **issue**, and uncertainty that isn't an event (variability, ambiguity) needs different handling."),
  [escolha(L("Um risco se materializou. O que acontece com ele?", "A risk has materialised. What happens to it?"),
     [(L("Vira um problema: sai a probabilidade, entram a solução, o prazo e o dono, e se aplica o plano de contingência, se havia um pronto", "It becomes an issue: probability goes, the fix, deadline and owner come in, and the contingency plan kicks in if one was ready beforehand"), True,
       L("Isso.", "Right.")),
      (L("Continua no registro de riscos com probabilidade 100%, para que o histórico da análise fique completo e comparável", "It stays in the risk register with 100% probability, so the analysis history remains complete and comparable"), False,
       L("Probabilidade 100% é um problema com outro nome; ele precisa de ação, não de análise.", "100% probability is an issue under another name; it needs action, not analysis.")),
      (L("Sai do registro, porque risco que aconteceu mostra que a análise falhou e deve ser refeita do zero pela equipe inteira do projeto", "It leaves the register, because a risk that happened shows the analysis failed and must be redone from scratch by the whole team"), False,
       L("Um risco acontecer não prova que a análise falhou: probabilidade não é promessa.", "A risk happening doesn't prove the analysis failed: probability isn't a promise."))],
     L("Risco que acontece vira problema; a lição vai para as lições aprendidas.", "A risk that happens becomes an issue; the lesson goes into lessons learned."),
     [L("Ainda existe incerteza?", "Is there still uncertainty?"), L("O que ele precisa agora é de análise ou de ação?", "Does it now need analysis or action?")])],
  resumo=L("O registro do Davi tinha “chuva” e “atraso”: aprender a escrever risco, problema e oportunidade.", "Davi's register said “rain” and “delay”: learning to write risk, issue and opportunity."),
  aparte=("iara", L("“Chuva” não é risco. E se chover, quem faz o quê?", "“Rain” isn't a risk. And if it rains, who does what?"))))

def matriz_da_temporada():
    """Laboratório da m05b: cinco ameaças com probabilidade e valor; a régua está na ajuda."""
    return {"escala": 5, "itens": [
        {"id": "cheia", "texto": L("Cheia excepcional passa da ensecadeira e destrói fôrmas, material e parte da estaca já cravada", "An exceptional flood overtops the cofferdam and destroys formwork, material and part of the driven piles"), "tipo_certo": "risco", "prob": 0.15, "valor": 200000, "p_certo": 2, "i_certo": 5},
        {"id": "vigas", "texto": L("Fila na galvanização atrasa as vigas do Estaleiro em 10 dias", "A galvanising queue delays the Shipyard's beams by 10 days"), "tipo_certo": "risco", "prob": 0.4, "valor": 40000, "p_certo": 3, "i_certo": 3},
        {"id": "chuvisco", "texto": L("Pancadas curtas param a concretagem por meio dia", "Short showers halt the pour for half a day"), "tipo_certo": "risco", "prob": 0.8, "valor": 4000, "p_certo": 5, "i_certo": 1},
        {"id": "capitania", "texto": L("A Capitania exige sinalização náutica nova antes da inauguração", "The Harbour Office requires new navigation signage before the opening"), "tipo_certo": "risco", "prob": 0.6, "valor": 100000, "p_certo": 4, "i_certo": 4},
        {"id": "guindaste", "texto": L("O guindaste quebra e fica uma semana parado", "The crane breaks down and is out for a week"), "tipo_certo": "risco", "prob": 0.25, "valor": 30000, "p_certo": 2, "i_certo": 3}]}

TABELA_ESTACAS = tabela(
    [L("Opção", "Option"), L("Custo certo", "Certain cost"), L("Chance de chuva forte", "Chance of heavy rain"), L("Perda se chover forte", "Loss if heavy rain"), L("Pior caso", "Worst case")],
    [[L("A · Concretar em março sem proteção", "A · Pour in March unprotected"), "R$ 0", "40%", "R$ 50.000", "R$ 50.000"],
     [L("B · Concretar em março com lona, bombas e drenagem", "B · Pour in March with tarps, pumps and drainage"), "R$ 17.000", "40%", "R$ 10.000", "R$ 27.000"],
     [L("C · Adiar para abril (10 dias × R$ 2.000 de custo indireto)", "C · Postpone to April (10 days × R$ 2,000 indirect cost)"), "R$ 20.000", "10%", "R$ 50.000", "R$ 70.000"]],
    L("Concretagem das estacas do Cais 3. Limite de risco da Prefeitura: nenhuma perda isolada acima de R$ 30.000 sem aprovação dela.", "Pier 3 pile pour. City Hall risk threshold: no single loss above R$ 30,000 without its approval."))

M.append(missao("m05b", 5, L("Quanto pesa cada risco", "How much each risk weighs"), "davi",
  L("O Davi deu nota “média” para todos os riscos da temporada, “para ninguém se assustar”. Agora a Otter precisa decidir como concretar as estacas: em março sem proteção, em março com lona, bombas e drenagem (R$ 17.000), ou adiando para abril, com 10 dias de custo indireto a R$ 2.000. Chove forte em 40% dos marços e em 10% dos abris. E a Prefeitura deixou um recado: nenhuma perda isolada acima de R$ 30.000 sem aprovação dela.",
    "Davi rated every risk for the season “medium”, “so nobody panics”. Now Otter has to decide how to pour the piles: in March unprotected, in March with tarps, pumps and drainage (R$ 17,000), or postponing to April, with 10 days of indirect cost at R$ 2,000. Heavy rain falls in 40% of Marches and 10% of Aprils. And City Hall left a note: no single loss above R$ 30,000 without its approval."),
  L("Avaliar risco é dar a cada um um peso comparável:\n"
    "- **Probabilidade e impacto** em escala de 1 a 5, com uma **régua definida antes** (impacto em R$, em dias, em segurança, em imagem). Sem régua, cada um usa a sua e a nota vira opinião.\n"
    "- A **matriz** cruza as duas e pinta zonas de prioridade. Cuidado: a escala é **ordinal**. 4 × 2 e 2 × 4 dão 8, mas não são o mesmo risco; multiplicar posições é uma aproximação. E impacto **catastrófico** (vida, perda do cais) merece atenção mesmo com probabilidade baixa, por isso a matriz do Cais 3 nunca deixa impacto 5 na zona baixa.\n"
    "- **Valor monetário esperado** (VME) = probabilidade × impacto em R$. Ele permite comparar e somar riscos e dimensionar a reserva de contingência de muitos riscos juntos. Mas **o VME não é o que se vai perder**: num risco isolado se perde zero ou o valor cheio.\n"
    "- **Árvore de decisão**: um quadrado para cada decisão, um círculo para cada acaso, resultados nas pontas. Calcule o VME de cada ramo de trás para a frente (custo certo + probabilidade × perda) e compare.\n"
    "E quem decide não é só a conta:\n"
    "- **Apetite a risco** é o quanto a organização aceita buscar ou suportar, em termos qualitativos (“baixo apetite para segurança e para a data de inauguração; moderado para custo”).\n"
    "- **Limite de risco** é a medida concreta que traduz o apetite: “nenhuma perda isolada acima de R$ 30.000 sem aprovação”. Uma opção com VME um pouco melhor pode ser recusada porque o pior caso dela passa do limite.\n"
    "Quando os VME estão próximos, a diferença está dentro da margem de erro das estimativas; aí o pior caso e o limite costumam decidir.",
    "Assessing risk means giving each one a comparable weight:\n"
    "- **Probability and impact** on a 1 to 5 scale, with a **scale defined in advance** (impact in R$, in days, in safety, in reputation). Without one, everyone uses their own and the rating becomes opinion.\n"
    "- The **matrix** crosses the two and paints priority zones. Careful: the scale is **ordinal**. 4 × 2 and 2 × 4 both give 8 but aren't the same risk; multiplying positions is an approximation. And **catastrophic** impact (life, loss of the pier) deserves attention even at low probability, which is why the Pier 3 matrix never puts impact 5 in the low zone.\n"
    "- **Expected monetary value** (EMV) = probability × impact in R$. It lets you compare and add up risks and size the contingency reserve for many risks together. But **EMV isn't what you'll lose**: on a single risk you lose zero or the full amount.\n"
    "- **Decision tree**: a square for each decision, a circle for each chance event, outcomes at the tips. Work out each branch's EMV from back to front (certain cost + probability × loss) and compare.\n"
    "And the sum isn't the only judge:\n"
    "- **Risk appetite** is how much the organisation is willing to pursue or bear, in qualitative terms (“low appetite for safety and for the opening date; moderate for cost”).\n"
    "- **Risk threshold** is the concrete measure that turns appetite into a line: “no single loss above R$ 30,000 without approval”. An option with a slightly better EMV can be rejected because its worst case crosses the threshold.\n"
    "When EMVs are close, the difference sits within the estimates' margin of error; then the worst case and the threshold usually decide."),
  [termo(L("Valor monetário esperado (VME)", "Expected monetary value (EMV)"), L("Probabilidade × impacto em R$. Serve para comparar e somar riscos; não é o valor que se vai perder.", "Probability × impact in R$. Used to compare and add up risks; not the amount you'll lose.")),
   termo(L("Árvore de decisão", "Decision tree"), L("Diagrama de decisões e acasos; o VME de cada ramo, calculado de trás para a frente, mostra a melhor opção pela média.", "A diagram of decisions and chance events; each branch's EMV, worked back to front, shows the best option on average.")),
   termo(L("Apetite a risco", "Risk appetite"), L("Quanto risco a organização aceita buscar ou suportar, dito em termos qualitativos.", "How much risk the organisation is willing to pursue or bear, stated qualitatively.")),
   termo(L("Limite de risco", "Risk threshold"), L("Medida concreta acima da qual um risco não é aceito sem decisão superior.", "A concrete measure above which a risk isn't accepted without a higher-level decision."))],
  [lab(L("Refaça a matriz do Davi com a régua do Cais 3: avalie a probabilidade e o impacto de cada ameaça", "Redo Davi's matrix with the Pier 3 scale: assess the probability and impact of each threat"),
     "riscos", matriz_da_temporada(),
     [meta(L("Probabilidade e impacto de acordo com a **régua**", "Probability and impact in line with the **scale**"), ["avaliouCerto"]),
      meta(L("A **cheia excepcional** na zona alta, apesar da probabilidade baixa", "The **exceptional flood** in the high zone, despite its low probability"), ["zona", "cheia", "alta"]),
      meta(L("As **pancadas curtas** na zona baixa, apesar de quase certas", "The **short showers** in the low zone, despite being almost certain"), ["zona", "chuvisco", "baixa"])],
     [{"a": "avaliar", "id": "cheia", "p": 2, "i": 5}, {"a": "avaliar", "id": "vigas", "p": 3, "i": 3}, {"a": "avaliar", "id": "chuvisco", "p": 5, "i": 1},
      {"a": "avaliar", "id": "capitania", "p": 4, "i": 4}, {"a": "avaliar", "id": "guindaste", "p": 2, "i": 3}],
     L("Com régua, as notas deixam de ser opinião. A cheia (15%, R$ 200 mil) dá 2 × 5 = 10, mas fica na zona alta porque impacto catastrófico não cai em zona baixa. As pancadas (80%, R$ 4 mil) dão 5 × 1 = 5: quase certas e pequenas, cabem numa reserva. Compare os VME: Capitania R$ 60 mil, cheia R$ 30 mil, vigas R$ 16 mil, guindaste R$ 7,5 mil, pancadas R$ 3,2 mil. A cheia e as vigas têm notas parecidas (10 e 9) e VME bem diferentes: a matriz ordena, o VME mede.",
       "With a scale, ratings stop being opinion. The flood (15%, R$ 200k) gives 2 × 5 = 10, but it sits in the high zone because catastrophic impact never falls into the low zone. The showers (80%, R$ 4k) give 5 × 1 = 5: almost certain and small, they fit in a reserve. Compare the EMVs: Harbour Office R$ 60k, flood R$ 30k, beams R$ 16k, crane R$ 7.5k, showers R$ 3.2k. Flood and beams have similar ratings (10 and 9) and very different EMVs: the matrix ranks, the EMV measures."),
     [L("Converta a probabilidade pela faixa e o valor pela régua de impacto, um item por vez.", "Convert the probability by band and the value by the impact scale, one item at a time."),
      L("R$ 200 mil está acima de R$ 150 mil. 15% está na faixa até 30%.", "R$ 200k is above R$ 150k. 15% is in the up-to-30% band.")],
     permite=["avaliar"], mostrar=["vme"], ajuda=REGUA_IMPACTO),
   numero(L("Na árvore de decisão das estacas, qual é o **VME da opção B** (lona, bombas e drenagem)? Digite o valor em reais, sem sinal.", "In the pile-pour decision tree, what is the **EMV of option B** (tarps, pumps and drainage)? Enter the amount in reais, without a sign."),
     21000,
     L("Custo certo de R$ 17.000 mais o acaso: 40% × R$ 10.000 = R$ 4.000. VME de B = **−R$ 21.000**. Para comparar: A = 40% × 50.000 = −R$ 20.000; C = 20.000 + 10% × 50.000 = −R$ 25.000. Pela média, A ganha de B por R$ 1.000, uma diferença menor que a incerteza de qualquer uma dessas estimativas.",
       "Certain cost of R$ 17,000 plus the chance branch: 40% × R$ 10,000 = R$ 4,000. EMV of B = **−R$ 21,000**. For comparison: A = 40% × 50,000 = −R$ 20,000; C = 20,000 + 10% × 50,000 = −R$ 25,000. On average, A beats B by R$ 1,000, a difference smaller than the uncertainty in any of these estimates."),
     [L("O VME de um ramo soma o que é certo e o que é provável.", "A branch's EMV adds what's certain and what's probable."),
      L("17.000 + 0,4 × 10.000.", "17,000 + 0.4 × 10,000.")],
     contexto=TABELA_ESTACAS, unidade="R$", tolerancia=0),
   escolha(L("Com a tabela e o limite da Prefeitura, qual opção a Otter deve recomendar?", "Given the table and City Hall's threshold, which option should Otter recommend?"),
     [(L("B: o VME é só R$ 1.000 pior que o de A, mas o pior caso fica em R$ 27.000, dentro do limite; A tem 40% de chance de uma perda de R$ 50.000", "B: its EMV is only R$ 1,000 worse than A's, but its worst case stays at R$ 27,000, within the threshold; A has a 40% chance of a R$ 50,000 loss"), True,
       L("Isso: o VME orienta, o limite decide. Uma chance de 40% de estourar o limite não é aceitável sem aprovação, e a diferença de VME é ruído.", "Right: EMV guides, the threshold decides. A 40% chance of crossing the threshold isn't acceptable without approval, and the EMV gap is noise.")),
      (L("A: tem o melhor VME das três opções, e decisão de risco bem-feita sempre escolhe o maior valor esperado, sem deixar o medo entrar no cálculo da decisão", "A: it has the best EMV of the three, and a sound risk decision always picks the highest expected value, without letting fear into the calculation"), False,
       L("VME é média de muitas repetições; aqui há uma só concretagem, e 40% de chance de perder R$ 50 mil passa do limite que a organização definiu.", "EMV is an average over many repetitions; here there's a single pour, and a 40% chance of losing R$ 50k crosses the threshold the organisation set.")),
      (L("C: adiar para abril reduz a chance de chuva forte de 40% para 10%, e a opção com menor probabilidade de dar errado é sempre a mais segura", "C: postponing to April cuts the chance of heavy rain from 40% to 10%, and the option least likely to go wrong is always the safest"), False,
       L("C tem o pior VME e o pior caso (R$ 70 mil). Olhar só a probabilidade ignora o custo certo do atraso.", "C has the worst EMV and the worst case (R$ 70k). Looking only at probability ignores the certain cost of the delay."))],
     L("Árvore de decisão dá o VME de cada caminho; apetite e limite de risco dizem quais caminhos são aceitáveis. Com VME próximos, decide o pior caso.",
       "A decision tree gives each path's EMV; risk appetite and threshold say which paths are acceptable. With close EMVs, the worst case decides."),
     [L("Compare o pior caso de cada opção com o limite.", "Compare each option's worst case with the threshold."),
      L("R$ 1.000 de diferença no VME é muito ou pouco perto das incertezas?", "Is R$ 1,000 of EMV difference a lot or a little given the uncertainties?")],
     contexto=TABELA_ESTACAS),
   multipla(L("Quais afirmações sobre matriz e VME são verdadeiras? Marque todas.", "Which statements about the matrix and EMV are true? Tick all."),
     [(L("Dois riscos com nota 8 (4 × 2 e 2 × 4) podem ter VME muito diferentes", "Two risks rated 8 (4 × 2 and 2 × 4) can have very different EMVs"), True),
      (L("Impacto catastrófico merece atenção mesmo com probabilidade baixa", "Catastrophic impact deserves attention even at low probability"), True),
      (L("Somar os VME de vários riscos ajuda a dimensionar a reserva de contingência", "Adding the EMVs of several risks helps size the contingency reserve"), True),
      (L("Um VME de R$ 21.000 é quanto a obra vai perder com a chuva", "An EMV of R$ 21,000 is how much the works will lose to rain"), False),
      (L("Risco na zona baixa da matriz pode sair do registro", "A risk in the matrix's low zone can be removed from the register"), False),
      (L("Nota 3 × 4 = 12 pode ser somada com outras notas como se fossem reais", "A 3 × 4 = 12 rating can be added to other ratings as if they were reais"), False)],
     L("A matriz ordena com escala ordinal: serve para priorizar, não para somar. O VME soma, mas é média: num evento único se perde zero ou o valor cheio. Risco baixo continua no registro, monitorado, porque probabilidade e impacto mudam ao longo do projeto.",
       "The matrix ranks on an ordinal scale: it's for prioritising, not adding. EMV adds up, but it's an average: on a single event you lose zero or the full amount. A low risk stays on the register, monitored, because probability and impact change during the project."),
     [L("Pense em qual número é medida (reais) e qual é posição (nota).", "Think about which number is a measure (reais) and which is a position (rating)."),
      L("O que o VME representa num evento que só acontece uma vez?", "What does EMV represent for an event that happens only once?")])],
  escolha(L("A padaria da praça decide se compra um gerador de R$ 6.000. Falta luz por um dia inteiro em 20% dos anos, e isso estraga R$ 25.000 de massa e freezer. A dona diz que uma perda acima de R$ 10.000 fecha a padaria. O que fazer?", "The square's bakery is deciding whether to buy a R$ 6,000 generator. A full-day power cut happens in 20% of years and spoils R$ 25,000 of dough and freezer stock. The owner says a loss above R$ 10,000 would close the bakery. What to do?"),
     [(L("Comprar: sem gerador o VME é R$ 5.000, um pouco melhor, mas há 20% de chance de uma perda que fecha a padaria, acima do limite que a dona definiu", "Buy it: without a generator the EMV is R$ 5,000, slightly better, but there's a 20% chance of a loss that closes the bakery, above the owner's threshold"), True,
       L("Isso: o limite traduz o apetite dela. VME melhor não compensa um pior caso inaceitável.", "Right: the threshold expresses her appetite. A better EMV doesn't make up for an unacceptable worst case.")),
      (L("Não comprar: o VME sem gerador (R$ 5.000) é menor que o custo do gerador (R$ 6.000), e decisões racionais seguem o valor esperado sempre, sem exceção", "Don't buy: the EMV without a generator (R$ 5,000) is less than the generator's cost (R$ 6,000), and rational decisions follow expected value without exception"), False,
       L("Valor esperado é boa régua para muitos eventos pequenos; para um evento que pode fechar o negócio, o limite manda.", "Expected value is a good yardstick for many small events; for one that can close the business, the threshold rules.")),
      (L("Esperar a primeira falta de luz para decidir, porque só depois de acontecer uma vez se sabe a probabilidade real e o tamanho do prejuízo", "Wait for the first power cut before deciding, because only after it happens once do you know the real probability and size of the loss"), False,
       L("Esperar é aceitar passivamente um risco cujo pior caso ela mesma disse que não aguenta.", "Waiting is passively accepting a risk whose worst case she herself said she can't bear."))],
     L("A conta do VME vem primeiro; o limite de risco filtra as opções cujo pior caso é inaceitável.", "The EMV sum comes first; the risk threshold filters out options whose worst case is unacceptable."),
     [L("Calcule o VME sem gerador e compare o pior caso com o limite.", "Work out the EMV without a generator and compare the worst case with the threshold."),
      L("20% × 25.000 = 5.000. E o pior caso?", "20% × 25,000 = 5,000. And the worst case?")]),
  L("A matriz **ordena**, o VME **mede**, e o **limite de risco** decide quais opções são aceitáveis: com VME próximos, olhe o pior caso.",
    "The matrix **ranks**, EMV **measures**, and the **risk threshold** decides which options are acceptable: with close EMVs, look at the worst case."),
  [escolha(L("Qual é a diferença entre apetite e limite de risco?", "What's the difference between risk appetite and risk threshold?"),
     [(L("Apetite é a disposição geral, dita em palavras; limite é a medida concreta que diz até onde se aceita sem decisão superior", "Appetite is the general disposition, in words; threshold is the concrete measure of how far is acceptable without a higher decision"), True,
       L("Isso.", "Right.")),
      (L("Apetite vale para oportunidades e limite vale para ameaças, porque só as ameaças podem causar perdas que precisam de um teto", "Appetite applies to opportunities and threshold applies to threats, because only threats can cause losses that need a fixed ceiling"), False,
       L("Os dois valem para ameaças e oportunidades.", "Both apply to threats and opportunities.")),
      (L("Apetite é definido pela equipe do projeto e limite pelo fornecedor, que é quem arca com as perdas previstas em contrato", "Appetite is set by the project team and threshold by the supplier, who bears the losses set out in the contract"), False,
       L("Os dois vêm da organização e das partes interessadas que bancam o projeto.", "Both come from the organisation and the stakeholders funding the project."))],
     L("Apetite em palavras, limite em números.", "Appetite in words, threshold in numbers."),
     [L("Qual dos dois dá para medir?", "Which of the two can be measured?"), L("Lembre do recado da Prefeitura.", "Remember City Hall's note.")])],
  resumo=L("Tudo “médio” não ajuda ninguém: régua, matriz, VME, árvore de decisão e limite de risco.", "Everything “medium” helps nobody: scale, matrix, EMV, decision tree and risk threshold.")))

def respostas_da_temporada():
    """Laboratório da m05c: orçamento de R$ 15.000 para respostas.
    Sem respostas: exposição = 24.000 + 16.000 + 1.800 + 12.000 = R$ 53.800.
    Solução: mitigar a cheia (8.000 + 8.000), mitigar as vigas (5.000 + 8.000), aceitar as pancadas (1.800), escalar a regra
    da Prefeitura (sai da exposição do projeto) e explorar o desconto (2.000) = R$ 32.800; respostas custam R$ 15.000.
    Transferir a cheia daria 6.000 + 12.000 (o seguro não cobre os R$ 40.000 do atraso) = R$ 34.800, acima da meta."""
    return {"escala": 5, "orcamento": 15000, "itens": [
        {"id": "cheia", "texto": L("Devido às cheias de março, o rio pode passar da cota 4,5 m e alagar o canteiro: R$ 40 mil em material e R$ 40 mil em atraso", "Because of the March floods, the river may pass the 4.5 m mark and flood the site: R$ 40k in material and R$ 40k in delay"), "tipo_certo": "risco",
         "prob": 0.3, "valor": 80000, "respostas_ok": ["mitigar", "transferir"], "custos": {"mitigar": 8000, "transferir": 6000},
         "efeito": {"mitigar": {"prob": 0.1}, "transferir": {"valor": 40000}}},
        {"id": "vigas", "texto": L("Se a galvanização do Estaleiro tiver fila, as vigas chegam 10 dias atrasadas", "If the Shipyard's galvanising has a queue, the beams arrive 10 days late"), "tipo_certo": "risco",
         "prob": 0.4, "valor": 40000, "respostas_ok": ["mitigar"], "custos": {"mitigar": 5000, "evitar": 30000},
         "efeito": {"mitigar": {"prob": 0.2}, "evitar": {"prob": 0}}},
        {"id": "pancadas", "texto": L("Pancadas curtas param a concretagem por algumas horas", "Short showers halt the pour for a few hours"), "tipo_certo": "risco",
         "prob": 0.6, "valor": 3000, "respostas_ok": ["aceitar"]},
        {"id": "regra", "texto": L("A Prefeitura pode mudar o regulamento do terminal e exigir embarque coberto: decisão fora da autoridade do projeto", "City Hall may change the terminal rules and require covered boarding: a decision outside the project's authority"), "tipo_certo": "risco",
         "prob": 0.2, "valor": 60000, "respostas_ok": ["escalar"], "custos": {"escalar": 0}, "efeito": {"escalar": {"prob": 0}}},
        {"id": "desconto", "texto": L("O Estaleiro pode dar 10% de desconto (R$ 20 mil) se vigas e guarda-corpos forem pedidos juntos até o dia 15", "The Shipyard may give a 10% discount (R$ 20k) if beams and guardrails are ordered together by the 15th"), "tipo_certo": "oportunidade",
         "prob": 0.5, "valor": 20000, "respostas_ok": ["explorar", "melhorar"], "custos": {"explorar": 2000, "melhorar": 0},
         "efeito": {"explorar": {"prob": 1}, "melhorar": {"prob": 0.8}}}]}

M.append(missao("m05c", 5, L("Responder sem exagerar", "Responding without overdoing it"), "otter",
  L("Com a matriz pronta, o Davi quer “mitigar tudo”: ensecadeira mais alta, seguro, vigas de outro fornecedor e lona para cada chuvisco. A soma passa de R$ 60 mil, e o orçamento de respostas é R$ 15.000. A Otter pede uma resposta proporcional para cada linha, um dono com nome, um gatilho que avise a hora de agir e uma reserva para o que sobrar. E lembra que uma das ameaças nem é do projeto para resolver.",
    "With the matrix done, Davi wants to “mitigate everything”: a higher cofferdam, insurance, beams from another supplier and tarps for every shower. The total tops R$ 60k, and the response budget is R$ 15,000. Otter asks for a proportionate response for each line, an owner with a name, a trigger that signals when to act and a reserve for what's left. And she points out that one of the threats isn't even the project's to solve."),
  L("Cada risco recebe uma **estratégia de resposta** proporcional ao que ele pesa.\n"
    "Para **ameaças**:\n"
    "- **Escalar**: a ameaça está fora da autoridade ou do escopo do projeto (uma regra da Prefeitura); passa a ser gerida por quem pode decidir, e o projeto deixa de acompanhá-la.\n"
    "- **Evitar**: mudar o plano para eliminar a ameaça ou isolar o objetivo dela.\n"
    "- **Transferir**: passar o impacto financeiro e a gestão para um terceiro (seguro, contrato). Cuidado: transfere-se o dinheiro, não o evento nem o atraso.\n"
    "- **Mitigar**: reduzir probabilidade ou impacto.\n"
    "- **Aceitar**: ativamente (reserva e plano de contingência prontos) ou passivamente (só registrar e revisar).\n"
    "Para **oportunidades**: **escalar**, **explorar** (garantir que aconteça), **compartilhar** (dividir com quem pode capturá-la melhor), **melhorar** (aumentar probabilidade ou benefício) e **aceitar**.\n"
    "Toda resposta tem um **dono** (uma pessoa) e, quando cabe, um **gatilho**: o sinal concreto de que o risco está para acontecer (“régua do rio acima de 4,2 m”).\n"
    "Depois da resposta sobram duas coisas:\n"
    "- **Risco residual**: o que fica depois da resposta (os 10% de chance que a ensecadeira não elimina).\n"
    "- **Risco secundário**: o risco novo que a própria resposta cria (a ensecadeira mais alta estreita o canal da Cooperativa).\n"
    "A **reserva de contingência**, dentro da linha de base de custos, cobre os riscos identificados que foram aceitos ou que sobraram como residuais (a soma dos VME residuais é um bom ponto de partida). A **reserva gerencial**, fora da linha de base, cobre o que ninguém identificou e é liberada pelo patrocinador.\n"
    "Regra de proporção: uma resposta vale a pena quando reduz a exposição mais do que custa, ou quando é exigida pelo limite de risco.",
    "Each risk gets a **response strategy** proportionate to its weight.\n"
    "For **threats**:\n"
    "- **Escalate**: the threat is outside the project's authority or scope (a City Hall rule); it's handed to whoever can decide, and the project stops tracking it.\n"
    "- **Avoid**: change the plan to remove the threat or shield the objective from it.\n"
    "- **Transfer**: shift the financial impact and its management to a third party (insurance, contract). Careful: you transfer the money, not the event or the delay.\n"
    "- **Mitigate**: reduce probability or impact.\n"
    "- **Accept**: actively (reserve and contingency plan ready) or passively (just record and review).\n"
    "For **opportunities**: **escalate**, **exploit** (make sure it happens), **share** (split it with whoever can best capture it), **enhance** (raise probability or benefit) and **accept**.\n"
    "Every response has an **owner** (one person) and, where it fits, a **trigger**: the concrete signal that the risk is about to happen (“river gauge above 4.2 m”).\n"
    "After the response, two things remain:\n"
    "- **Residual risk**: what's left after the response (the 10% chance the cofferdam doesn't remove).\n"
    "- **Secondary risk**: the new risk the response itself creates (the higher cofferdam narrows the Cooperative's channel).\n"
    "The **contingency reserve**, inside the cost baseline, covers identified risks that were accepted or remain as residuals (the sum of residual EMVs is a good starting point). The **management reserve**, outside the baseline, covers what nobody identified and is released by the sponsor.\n"
    "Proportion rule: a response is worth it when it cuts exposure by more than it costs, or when the risk threshold demands it."),
  [termo(L("Escalar", "Escalate"), L("Passar a ameaça ou oportunidade a quem tem autoridade sobre ela, fora do projeto; o projeto deixa de acompanhá-la.", "Hand a threat or opportunity to whoever has authority over it, outside the project; the project stops tracking it.")),
   termo(L("Gatilho", "Trigger"), L("Sinal concreto e observável de que o risco está para acontecer e a resposta deve começar.", "A concrete, observable signal that the risk is about to happen and the response should start.")),
   termo(L("Risco residual", "Residual risk"), L("O que sobra do risco depois da resposta.", "What remains of the risk after the response.")),
   termo(L("Risco secundário", "Secondary risk"), L("Risco novo criado pela própria resposta; precisa de registro, dono e resposta.", "A new risk created by the response itself; needs recording, an owner and a response."))],
  [lab(L("Escolha uma resposta para cada linha dentro dos R$ 15.000, dê donos, defina o gatilho da cheia e separe a reserva de contingência", "Choose a response for each line within R$ 15,000, assign owners, set the flood trigger and set aside the contingency reserve"),
     "riscos", respostas_da_temporada(),
     [meta(L("Cada linha com uma resposta **adequada** ao tipo e ao dono do problema", "Each line with a response **suited** to its type and to who owns the problem"), ["respostasOk"]),
      meta(L("Respostas dentro do **orçamento** de R$ 15.000", "Responses within the R$ 15,000 **budget**"), ["dentroOrcamento"]),
      meta(L("**Exposição** (VME residual das ameaças + custo das respostas) até R$ 33.000", "**Exposure** (residual threat EMV + response cost) up to R$ 33,000"), ["exposicaoAte", 33000]),
      meta(L("Todas as linhas com **dono**", "Every line with an **owner**"), ["todosComDono"]),
      meta(L("**Reserva de contingência** entre R$ 16.000 e R$ 19.000", "**Contingency reserve** between R$ 16,000 and R$ 19,000"), ["reservaEntre", 16000, 19000])],
     [{"a": "responder", "id": "cheia", "r": "mitigar"}, {"a": "responder", "id": "vigas", "r": "mitigar"}, {"a": "responder", "id": "pancadas", "r": "aceitar"},
      {"a": "responder", "id": "regra", "r": "escalar"}, {"a": "responder", "id": "desconto", "r": "explorar"},
      {"a": "dono", "id": "cheia", "quem": "Lia"}, {"a": "dono", "id": "vigas", "quem": "Davi"}, {"a": "dono", "id": "pancadas", "quem": "Marta"},
      {"a": "dono", "id": "regra", "quem": "Otter"}, {"a": "dono", "id": "desconto", "quem": "Davi"},
      {"a": "gatilho", "id": "cheia", "v": "4,2 m"},
      {"a": "reserva", "v": 17800}],
     L("A cheia: mitigar custa R$ 8.000 e leva o VME de R$ 24.000 para R$ 8.000; o seguro custa menos (R$ 6.000), mas só cobre o material, e os R$ 40.000 do atraso continuam com o projeto (VME residual R$ 12.000). As vigas: inspeção na fábrica e marcos semanais (R$ 5.000) cortam a chance pela metade; trocar de fornecedor por R$ 30.000 estoura o orçamento. As pancadas pesam R$ 1.800: aceitar e cobrir com reserva. A regra da Prefeitura não é decisão do projeto: escalar. O desconto: R$ 2.000 de sinal garantem R$ 20.000. Total de respostas: R$ 15.000; exposição: R$ 32.800. A reserva cobre os residuais: 8.000 + 8.000 + 1.800 = R$ 17.800.",
       "The flood: mitigating costs R$ 8,000 and takes the EMV from R$ 24,000 to R$ 8,000; insurance costs less (R$ 6,000), but only covers material, and the R$ 40,000 of delay stays with the project (residual EMV R$ 12,000). The beams: factory inspection and weekly milestones (R$ 5,000) halve the chance; switching supplier for R$ 30,000 blows the budget. The showers weigh R$ 1,800: accept and cover with the reserve. City Hall rule isn't the project's decision: escalate. The discount: R$ 2,000 down payment secures R$ 20,000. Total responses: R$ 15,000; exposure: R$ 32,800. The reserve covers the residuals: 8,000 + 8,000 + 1,800 = R$ 17,800."),
     [L("Para cada ameaça, compare quanto a resposta custa com quanto ela reduz o VME. O seguro cobre o atraso?", "For each threat, compare what the response costs with how much it cuts the EMV. Does the insurance cover the delay?"),
      L("Quem decide o regulamento do terminal? A reserva é a soma dos VME que sobram depois das respostas.", "Who decides the terminal rules? The reserve is the sum of the EMVs left after the responses.")],
     permite=["responder", "dono", "gatilho", "reserva"], mostrar=["vme"]),
   numero(L("Na cheia (30% de chance, impacto de R$ 80.000), a ensecadeira mais alta custa R$ 8.000 e baixa a chance para 10%. Quanto essa resposta reduz a exposição, **já descontado o custo dela**?", "For the flood (30% chance, R$ 80,000 impact), the higher cofferdam costs R$ 8,000 and lowers the chance to 10%. How much does this response cut exposure, **after deducting its cost**?"),
     8000,
     L("VME antes: 0,3 × 80.000 = R$ 24.000. Depois: 0,1 × 80.000 = R$ 8.000. Redução de R$ 16.000, menos os R$ 8.000 da resposta = **R$ 8.000** de ganho líquido. O seguro, para comparar: VME residual 0,3 × 40.000 = 12.000, mais 6.000 de prêmio = 18.000, ganho líquido de só R$ 6.000 e o atraso continua. Quando a resposta custa mais do que reduz, ela só se justifica pelo limite de risco.",
       "EMV before: 0.3 × 80,000 = R$ 24,000. After: 0.1 × 80,000 = R$ 8,000. A R$ 16,000 reduction, minus the R$ 8,000 response = **R$ 8,000** net gain. Insurance, for comparison: residual EMV 0.3 × 40,000 = 12,000, plus 6,000 premium = 18,000, a net gain of only R$ 6,000 and the delay remains. When a response costs more than it saves, only the risk threshold can justify it."),
     [L("Calcule o VME antes e depois da resposta.", "Work out the EMV before and after the response."),
      L("Ganho líquido = (VME antes − VME depois) − custo.", "Net gain = (EMV before − EMV after) − cost.")],
     unidade="R$", tolerancia=0),
   classificar(L("O Davi listou o que pretende fazer. Qual estratégia de resposta é cada ação?", "Davi listed what he plans to do. Which response strategy is each action?"),
     [("evitar", L("Evitar", "Avoid")), ("mitigar", L("Mitigar", "Mitigate")), ("transferir", L("Transferir", "Transfer")), ("escalar", L("Escalar", "Escalate")),
      ("aceitar", L("Aceitar (ativamente)", "Accept (actively)")), ("explorar", L("Explorar", "Exploit")), ("compartilhar", L("Compartilhar", "Share"))],
     [(L("Trocar a concretagem das estacas no rio por estacas pré-moldadas feitas em galpão", "Replace pouring the piles in the river with precast piles made in a shed"), "evitar"),
      (L("Inspecionar as vigas na fábrica do Estaleiro e combinar marcos semanais de produção", "Inspect the beams at the Shipyard's factory and agree weekly production milestones"), "mitigar"),
      (L("Contratar seguro de equipamento para o guindaste alugado", "Take out equipment insurance for the hired crane"), "transferir"),
      (L("Avisar a Prefeitura de que a dragagem do canal, que é responsabilidade dela, pode atrasar a inauguração", "Tell City Hall that dredging the channel, which is its responsibility, may delay the opening"), "escalar"),
      (L("Separar R$ 2.000 e combinar que, se chover, a turma faz a armação no galpão coberto", "Set aside R$ 2,000 and agree that, if it rains, the crew does rebar in the covered shed"), "aceitar"),
      (L("Pagar R$ 2.000 de sinal para garantir o desconto de 10% do Estaleiro", "Pay a R$ 2,000 deposit to lock in the Shipyard's 10% discount"), "explorar"),
      (L("Fechar parceria: a Associação dos Comerciantes paga a iluminação e ganha pontos de energia para as barracas", "Close a partnership: the Traders' Association pays for the lighting and gets power points for the stalls"), "compartilhar")],
     L("**Evitar** muda o plano para que a ameaça não alcance o objetivo (sem concretagem no rio, a cheia não destrói o concreto fresco). **Mitigar** reduz probabilidade ou impacto. **Transferir** passa o prejuízo financeiro a um terceiro. **Escalar** entrega a quem tem autoridade. **Aceitar ativamente** é ter reserva e plano prontos. Nas oportunidades, **explorar** garante que aconteça e **compartilhar** divide com quem pode capturar melhor o benefício.",
       "**Avoid** changes the plan so the threat can't reach the objective (no pouring in the river, so the flood can't destroy fresh concrete). **Mitigate** cuts probability or impact. **Transfer** shifts the financial loss to a third party. **Escalate** hands it to whoever has authority. **Accept actively** means having a reserve and plan ready. For opportunities, **exploit** makes sure it happens and **share** splits it with whoever can best capture the benefit."),
     [L("Primeiro separe: a ação trata uma ameaça ou uma oportunidade?", "First sort: does the action deal with a threat or an opportunity?"),
      L("Pergunte se a ação elimina, reduz, repassa, entrega para cima ou só prepara a reação.", "Ask whether the action eliminates, reduces, passes on, hands upward or just prepares the reaction.")]),
   escolha(L("A ensecadeira mais alta reduz a chance de alagar de 30% para 10%, mas estreita o canal por onde os barcos da Cooperativa de Pescadores chegam ao mercado. Como isso entra no registro?", "The higher cofferdam cuts the chance of flooding from 30% to 10%, but narrows the channel the Fishers' Cooperative boats use to reach the market. How does this go on the register?"),
     [(L("Os 10% que sobram são o risco residual; o canal estreito é um risco secundário, com dono e resposta próprios, como sinalização e horários de passagem", "The remaining 10% is the residual risk; the narrow channel is a secondary risk, with its own owner and response, such as signage and passage times"), True,
       L("Isso: residual é o que a resposta não elimina; secundário é o que a resposta cria. Os dois são registrados.", "Right: residual is what the response doesn't remove; secondary is what the response creates. Both are recorded.")),
      (L("Os 10% que sobram são o risco secundário; o canal estreito é assunto da Cooperativa, porque o projeto não é dono do canal nem dos barcos que passam por ele", "The remaining 10% is the secondary risk; the narrow channel is the Cooperative's business, since the project owns neither the channel nor the boats"), False,
       L("Os nomes estão trocados, e o efeito sobre a Cooperativa foi causado pelo projeto: é dele registrar e responder.", "The names are swapped, and the effect on the Cooperative was caused by the project: it's the project's to record and respond to.")),
      (L("A cheia sai do registro porque foi mitigada, e o canal estreito só entra se algum pescador reclamar formalmente à Capitania", "The flood leaves the register because it was mitigated, and the narrow channel only goes in if a fisher formally complains to the Harbour Office"), False,
       L("Mitigar não zera o risco; e esperar a reclamação transforma um risco previsível num problema com parte interessada.", "Mitigating doesn't zero the risk; and waiting for a complaint turns a foreseeable risk into a stakeholder issue."))],
     L("Toda resposta deixa um residual e pode criar um secundário. Os dois voltam para o ciclo: avaliar, responder, dar dono.",
       "Every response leaves a residual and may create a secondary risk. Both go back into the cycle: assess, respond, assign an owner."),
     [L("Um dos dois já existia antes da resposta; o outro nasceu dela.", "One of the two existed before the response; the other was born from it."),
      L("Quem causou o efeito sobre a Cooperativa?", "Who caused the effect on the Cooperative?")])],
  escolha(L("A equipe do novo aplicativo da biblioteca de Luma percebe que a Secretaria de Administração pode mudar a política de dados pessoais da Prefeitura, o que obrigaria a refazer o cadastro de leitores. Qual resposta faz sentido?", "The team building Luma library's new app realises the Administration Department may change City Hall's personal data policy, which would force a redo of reader registration. Which response makes sense?"),
     [(L("Escalar para a Secretaria, que tem autoridade sobre a política, e registrar no projeto a dependência e a data-limite da decisão", "Escalate to the Department, which has authority over the policy, and record the dependency and the decision deadline in the project"), True,
       L("Isso: o projeto não decide a política; quem decide precisa saber do impacto e do prazo.", "Right: the project doesn't decide the policy; whoever does needs to know the impact and the deadline.")),
      (L("Mitigar escrevendo uma política de dados própria do aplicativo, mais rígida que a atual, para não depender da decisão da Secretaria", "Mitigate by writing the app's own data policy, stricter than the current one, so the project no longer depends on the Department's decision"), False,
       L("O projeto não tem autoridade para criar política paralela; o risco de conflito com a regra oficial aumenta.", "The project has no authority to create a parallel policy; the risk of clashing with the official rule grows.")),
      (L("Transferir contratando um seguro de responsabilidade civil que cubra multas por descumprimento da política de dados da Prefeitura", "Transfer by taking out a liability insurance policy that covers any fines for breaching City Hall's current personal data policy"), False,
       L("Seguro não refaz o cadastro nem resolve a dependência; e multa por descumprimento não é o risco descrito.", "Insurance doesn't redo the registration or solve the dependency; and a fine for non-compliance isn't the risk described."))],
     L("Escalar é a resposta quando a decisão está fora da autoridade do projeto. Escalar não é empurrar: é entregar a quem pode decidir, com o impacto e o prazo explicados.",
       "Escalate when the decision is outside the project's authority. Escalating isn't passing the buck: it's handing it to whoever can decide, with the impact and deadline explained."),
     [L("Quem tem autoridade sobre a política de dados?", "Who has authority over the data policy?"),
      L("Alguma das respostas tenta resolver algo que não é do projeto?", "Does any of the responses try to solve something that isn't the project's?")]),
  L("Resposta proporcional, com **dono** e **gatilho**: compare o custo com a redução do VME, escale o que não é seu e registre o **residual** e o **secundário**.",
    "A proportionate response, with an **owner** and a **trigger**: compare the cost with the EMV reduction, escalate what isn't yours and record the **residual** and **secondary** risks."),
  [escolha(L("Qual a diferença entre reserva de contingência e reserva gerencial?", "What's the difference between contingency reserve and management reserve?"),
     [(L("A de contingência cobre riscos identificados, dentro da linha de base de custos; a gerencial cobre o imprevisto, fora dela, com o patrocinador", "Contingency covers identified risks, inside the cost baseline; management covers the unforeseen, outside it, held by the sponsor"), True,
       L("Isso.", "Right.")),
      (L("A de contingência é usada pela equipe sem pedir a ninguém; a gerencial só pode ser usada para pagar horas extras dos gerentes do projeto e da obra", "Contingency is used by the team without asking anyone; management can only be used to pay the overtime of the project and site managers"), False,
       L("A gerencial não tem nada a ver com horas de gerentes; é para riscos não identificados.", "Management reserve has nothing to do with managers' hours; it's for unidentified risks.")),
      (L("As duas são a mesma reserva com nomes diferentes: contingência no vocabulário de obra e gerencial no vocabulário de escritório e de diretoria", "Both are the same reserve with different names: contingency in construction jargon and management in office and boardroom jargon"), False,
       L("São reservas diferentes, com donos e propósitos diferentes.", "They're different reserves, with different owners and purposes."))],
     L("Contingência: riscos conhecidos, dentro da linha de base. Gerencial: desconhecidos, fora dela.", "Contingency: known risks, inside the baseline. Management: unknowns, outside it."),
     [L("Qual das duas cobre o que ninguém listou?", "Which one covers what nobody listed?"), L("Qual está dentro da linha de base de custos?", "Which one is inside the cost baseline?")])],
  resumo=L("Mitigar tudo estoura o orçamento: respostas proporcionais, escalar, gatilho, residual e secundário.", "Mitigating everything blows the budget: proportionate responses, escalation, triggers, residual and secondary risks."),
  aparte=("iara", L("Quem foi avisado? E quando a régua subir, quem liga para quem?", "Who was told? And when the gauge rises, who calls whom?"))))

# ======================= Mundo 6 · Agile (Sala do quadro) =======================

def papeis_do_scrum():
    """Laboratório da m06a: quadro livre para separar as responsabilidades do Guia do Scrum 2020."""
    cartoes = [
        ("c1", L("Ordenar o Backlog do Produto", "Order the Product Backlog"), "po"),
        ("c2", L("Definir e comunicar a Meta do Produto", "Develop and communicate the Product Goal"), "po"),
        ("c3", L("Representar as necessidades das partes interessadas no Backlog do Produto", "Represent stakeholders' needs in the Product Backlog"), "po"),
        ("c4", L("Criar o plano da Sprint (o Backlog da Sprint)", "Create the Sprint plan (the Sprint Backlog)"), "dev"),
        ("c5", L("Escolher quanto do Backlog cabe na Sprint", "Select how much of the Backlog fits in the Sprint"), "dev"),
        ("c6", L("Adaptar o plano todo dia rumo à Meta da Sprint", "Adapt the plan each day towards the Sprint Goal"), "dev"),
        ("c7", L("Garantir a qualidade seguindo a Definição de Pronto", "Instil quality by following the Definition of Done"), "dev"),
        ("c8", L("Ajudar o time a se autogerenciar e a focar em Incrementos de valor", "Coach the team in self-management and in focusing on valuable Increments"), "sm"),
        ("c9", L("Causar a remoção de impedimentos ao progresso do time", "Cause the removal of impediments to the team's progress"), "sm"),
        ("c10", L("Ajudar a organização a entender e aplicar o empirismo", "Help the organisation understand and apply empiricism"), "sm")]
    return {"titulo": L("Quem responde por quê?", "Who is accountable for what?"), "modo": "livre",
        "colunas": [{"id": "pilha", "nome": L("Lista do Davi", "Davi's list")}, {"id": "po", "nome": "Product Owner"},
                    {"id": "dev", "nome": "Developers"}, {"id": "sm", "nome": "Scrum Master"}],
        "cartoes": [{"id": i, "texto": t, "col": "pilha"} for i, t, _ in cartoes]}, {i: c for i, _, c in cartoes}

_PAPEIS, _PAPEIS_CERTO = papeis_do_scrum()

M.append(missao("m06a", 6, L("Scrum de verdade, não de crachá", "Real Scrum, not just the badge"), "davi",
  L("O porto vai criar o painel digital de embarque do Cais 3: horários, atrasos e avisos de cheia para os passageiros. Ninguém sabe ao certo o que eles mais precisam ver, e o Davi já desenhou o “Scrum” do time de 7 pessoas: Sprints de 6 semanas, um comitê de três diretores como Product Owner, o Scrum Master distribuindo as tarefas na Daily e uma Revisão só no fim, “com tudo pronto”. A Otter abre o Guia do Scrum na Sala do quadro.",
    "The port is building Pier 3's digital boarding display: timetables, delays and flood warnings for passengers. Nobody knows for sure what they most need to see, and Davi has already designed the 7-person team's “Scrum”: 6-week Sprints, a committee of three directors as Product Owner, the Scrum Master handing out tasks at the Daily and a single Review at the end, “with everything done”. Otter opens the Scrum Guide in the Board Room."),
  L("Scrum é um arcabouço leve para gerar valor em problemas complexos. Ele se apoia no **empirismo** (decidir pelo que se observa: **transparência**, **inspeção** e **adaptação**) e no pensamento lean. Seus **valores** são compromisso, foco, abertura, respeito e coragem. O Guia do Scrum 2020 define:\n"
    "- Um único **Time Scrum**, pequeno (em geral 10 pessoas ou menos), sem sub-times nem hierarquia, com três **responsabilidades**: o **Product Owner** maximiza o valor do produto e gere o Backlog do Produto (é uma pessoa, não um comitê); os **Developers** criam o plano da Sprint, garantem a qualidade e adaptam o plano a cada dia; o **Scrum Master** responde pela eficácia do time e pelo empirismo, como líder que serve, não como chefe.\n"
    "- Cinco **eventos**: a **Sprint** (no máximo um mês) é o contêiner dos outros quatro. **Planejamento da Sprint**: por que, o quê e como; até 8 h para uma Sprint de um mês. **Daily Scrum**: 15 minutos, dos Developers, para inspecionar o avanço rumo à Meta da Sprint. **Revisão da Sprint**: até 4 h, com partes interessadas, para inspecionar o resultado e adaptar o Backlog. **Retrospectiva da Sprint**: até 3 h, para melhorar o jeito de trabalhar.\n"
    "- Três **artefatos**, cada um com seu **compromisso**: Backlog do Produto → **Meta do Produto**; Backlog da Sprint → **Meta da Sprint**; Incremento → **Definição de Pronto**.\n"
    "- **Refinamento** é atividade contínua, não evento.\n"
    "E a **velocidade** (pontos por Sprint), que o Guia nem cita? Ela serve para o próprio time prever. Pontos são relativos a cada time; comparar times ou cobrar mais pontos só ensina a inflar estimativas (lei de Goodhart). Velocidade **não mede produtividade nem valor**.",
    "Scrum is a lightweight framework for generating value in complex problems. It rests on **empiricism** (deciding based on what's observed: **transparency**, **inspection** and **adaptation**) and lean thinking. Its **values** are commitment, focus, openness, respect and courage. The 2020 Scrum Guide defines:\n"
    "- A single, small **Scrum Team** (typically 10 people or fewer), with no sub-teams or hierarchy and three **accountabilities**: the **Product Owner** maximises the product's value and manages the Product Backlog (one person, not a committee); the **Developers** create the Sprint plan, instil quality and adapt the plan each day; the **Scrum Master** is accountable for the team's effectiveness and for empiricism, as a servant leader, not a boss.\n"
    "- Five **events**: the **Sprint** (one month at most) is the container for the other four. **Sprint Planning**: why, what and how; up to 8 h for a one-month Sprint. **Daily Scrum**: 15 minutes, for the Developers, to inspect progress towards the Sprint Goal. **Sprint Review**: up to 4 h, with stakeholders, to inspect the outcome and adapt the Backlog. **Sprint Retrospective**: up to 3 h, to improve the way of working.\n"
    "- Three **artefacts**, each with its **commitment**: Product Backlog → **Product Goal**; Sprint Backlog → **Sprint Goal**; Increment → **Definition of Done**.\n"
    "- **Refinement** is an ongoing activity, not an event.\n"
    "And **velocity** (points per Sprint), which the Guide doesn't even mention? It helps the team itself forecast. Points are relative to each team; comparing teams or demanding more points only teaches people to inflate estimates (Goodhart's law). Velocity **measures neither productivity nor value**."),
  [termo(L("Empirismo", "Empiricism"), L("Decidir com base no que se observa: transparência, inspeção e adaptação.", "Deciding based on what is observed: transparency, inspection and adaptation.")),
   termo(L("Responsabilidades (Scrum)", "Accountabilities (Scrum)"), L("Product Owner, Developers e Scrum Master: o que cada um responde dentro de um único Time Scrum.", "Product Owner, Developers and Scrum Master: what each is accountable for within a single Scrum Team.")),
   termo(L("Compromissos dos artefatos", "Artefact commitments"), L("Meta do Produto (Backlog do Produto), Meta da Sprint (Backlog da Sprint) e Definição de Pronto (Incremento).", "Product Goal (Product Backlog), Sprint Goal (Sprint Backlog) and Definition of Done (Increment).")),
   termo(L("Velocidade", "Velocity"), L("Pontos concluídos por Sprint; ferramenta de previsão do próprio time, não medida de produtividade.", "Points completed per Sprint; a forecasting tool for the team itself, not a productivity measure."))],
  [lab(L("Separe as responsabilidades do Time Scrum segundo o Guia de 2020", "Sort the Scrum Team's accountabilities according to the 2020 Guide"),
     "quadro", _PAPEIS,
     [meta(L("O que é do **Product Owner** no lugar certo", "What belongs to the **Product Owner** in the right place"), ["todosEm", {k: v for k, v in _PAPEIS_CERTO.items() if v == "po"}]),
      meta(L("O que é dos **Developers** no lugar certo", "What belongs to the **Developers** in the right place"), ["todosEm", {k: v for k, v in _PAPEIS_CERTO.items() if v == "dev"}]),
      meta(L("O que é do **Scrum Master** no lugar certo", "What belongs to the **Scrum Master** in the right place"), ["todosEm", {k: v for k, v in _PAPEIS_CERTO.items() if v == "sm"}])],
     [{"a": "mover", "id": k, "col": v} for k, v in _PAPEIS_CERTO.items()],
     L("O **Product Owner** cuida do **porquê** e do **quê**: Meta do Produto, ordem do Backlog, necessidades das partes interessadas. Os **Developers** cuidam do **como** e de **quanto** cabe: eles escolhem o trabalho da Sprint, fazem o plano, adaptam todo dia e respondem pela qualidade do Incremento. O **Scrum Master** não distribui tarefas: ele ensina autogestão, faz os impedimentos serem removidos e ajuda a organização inteira a trabalhar de forma empírica.",
       "The **Product Owner** looks after the **why** and the **what**: Product Goal, Backlog order, stakeholders' needs. The **Developers** look after the **how** and **how much** fits: they select the Sprint's work, make the plan, adapt it every day and are accountable for the Increment's quality. The **Scrum Master** doesn't hand out tasks: they teach self-management, get impediments removed and help the whole organisation work empirically."),
     [L("Pergunte de cada cartão: é sobre valor e ordem, sobre fazer e planejar, ou sobre ajudar o time e a organização a funcionar?", "Ask of each card: is it about value and order, about doing and planning, or about helping the team and organisation work?"),
      L("Quem escolhe quanto cabe na Sprint são os que vão fazer o trabalho.", "Those who select how much fits in the Sprint are the people who'll do the work.")],
     permite=["mover"]),
   multipla(L("Quais itens do plano do Davi **contrariam** o Guia do Scrum 2020? Marque todos.", "Which items in Davi's plan **contradict** the 2020 Scrum Guide? Tick all."),
     [(L("Sprints de 6 semanas, para dar tempo de fazer tudo", "6-week Sprints, to allow time to do everything"), True),
      (L("Um comitê de três diretores fazendo o papel de Product Owner", "A committee of three directors acting as Product Owner"), True),
      (L("Na Daily, o Scrum Master distribui as tarefas do dia", "At the Daily, the Scrum Master hands out the day's tasks"), True),
      (L("Revisão da Sprint só no fim do projeto, com o painel pronto", "Sprint Review only at the end of the project, with the display finished"), True),
      (L("Refinamento contínuo do Backlog, sem ser um evento", "Ongoing Backlog refinement, not as an event"), False),
      (L("Meta da Sprint definida no Planejamento da Sprint", "Sprint Goal set at Sprint Planning"), False),
      (L("Um time de 7 pessoas, sem sub-times nem hierarquia", "A 7-person team, with no sub-teams or hierarchy"), False)],
     L("Sprint tem **no máximo um mês**: ciclos longos atrasam a inspeção e aumentam o risco. O Product Owner é **uma pessoa**; o comitê pode influenciar, mas por meio dela. A Daily é **dos Developers**, que se autogerenciam. A Revisão acontece **em toda Sprint**: é ela que transforma o painel num aprendizado contínuo com os passageiros. Refinamento contínuo, Meta da Sprint no Planejamento e time pequeno sem hierarquia estão de acordo com o Guia.",
       "A Sprint lasts **one month at most**: long cycles delay inspection and raise risk. The Product Owner is **one person**; a committee can influence, but through them. The Daily belongs to **the Developers**, who self-manage. The Review happens **every Sprint**: it's what turns the display into continuous learning with passengers. Ongoing refinement, a Sprint Goal set at Planning and a small team without hierarchy all match the Guide."),
     [L("Confira duração da Sprint, quem é o Product Owner, de quem é a Daily e quando acontece a Revisão.", "Check Sprint length, who the Product Owner is, whose Daily it is and when the Review happens."),
      L("Três dos itens descrevem exatamente o que o Guia pede.", "Three of the items describe exactly what the Guide asks for.")]),
   numero(L("O Backlog do painel tem 120 pontos. Nas últimas 5 Sprints o time fez 18, 22, 20, 15 e 25 pontos. Usando a **menor** velocidade observada (o cenário pessimista), quantas Sprints faltam? Arredonde para cima.", "The display Backlog has 120 points. Over the last 5 Sprints the team did 18, 22, 20, 15 and 25 points. Using the **lowest** observed velocity (the pessimistic case), how many Sprints are left? Round up."),
     8,
     L("120 ÷ 15 = 8 Sprints. Com a média (20) seriam 6; com a melhor (25), 4,8, ou seja, 5. A previsão honesta é uma **faixa**: de 5 a 8 Sprints, provavelmente perto de 6, e ela vale para este time, com este Backlog, enquanto o Backlog não mudar (e ele vai mudar, porque cada Revisão ensina algo).",
       "120 ÷ 15 = 8 Sprints. With the average (20) it would be 6; with the best (25), 4.8, so 5. The honest forecast is a **range**: 5 to 8 Sprints, probably around 6, and it holds for this team, with this Backlog, while the Backlog doesn't change (and it will, because every Review teaches something)."),
     [L("Divida o Backlog pela menor velocidade.", "Divide the Backlog by the lowest velocity."),
      L("120 ÷ 15. Não existe meia Sprint.", "120 ÷ 15. There's no such thing as half a Sprint.")],
     unidade=L("Sprints", "Sprints"), tolerancia=0),
   escolha(L("O Davi quer dar um bônus ao time com a maior velocidade: o time do painel fez 40 pontos e o time da bilheteria, 25. O que a Otter responde?", "Davi wants to give a bonus to the team with the highest velocity: the display team did 40 points and the ticketing team, 25. What does Otter answer?"),
     [(L("Pontos são a régua de cada time; comparar ou premiar ensina a inflar estimativas, e o que interessa é o Incremento pronto e o valor para o passageiro", "Points are each team's own yardstick; comparing or rewarding them teaches inflation, and what counts is the done Increment and its value to passengers"), True,
       L("Isso: quando a medida vira meta, deixa de medir (Goodhart). Na Sprint seguinte, os dois times estariam “fazendo” 60 pontos sem entregar nada a mais.", "Right: when a measure becomes a target, it stops measuring (Goodhart). Next Sprint, both teams would be “doing” 60 points without delivering anything more.")),
      (L("Concordar, desde que os dois times usem a mesma tabela de pontos, assinada pelo Scrum Master, para que a comparação fique justa entre eles", "Agree, as long as both teams use the same points table, signed off by the Scrum Master, so the comparison between them is fair"), False,
       L("Padronizar pontos não os transforma em medida de valor; e o incentivo para inflar continua.", "Standardising points doesn't turn them into a measure of value; and the incentive to inflate remains.")),
      (L("Concordar, mas dividir os pontos pelo número de pessoas de cada time, porque assim a comparação mede a produtividade por pessoa de forma objetiva e justa", "Agree, but divide each team's points by its headcount, because then the comparison measures productivity per person in a way that is objective and fair"), False,
       L("Dividir uma unidade relativa por pessoas dá outra unidade relativa. Continua sem medir valor nem produtividade.", "Dividing a relative unit by people gives another relative unit. It still measures neither value nor productivity."))],
     L("Velocidade ajuda o próprio time a prever. Para avaliar resultado, olhe Incrementos prontos, valor percebido pelas partes interessadas, tempo até a entrega e qualidade.",
       "Velocity helps the team itself forecast. To judge outcomes, look at done Increments, value perceived by stakeholders, time to delivery and quality."),
     [L("O que acontece com uma medida quando ela vira meta?", "What happens to a measure when it becomes a target?"),
      L("Um ponto do time do painel vale o mesmo esforço que um ponto do time da bilheteria?", "Is a display-team point worth the same effort as a ticketing-team point?")])],
  escolha(L("Uma ONG de Luma desenvolve um aplicativo de doações com Scrum. No meio da Sprint, cuja meta é “doação pelo celular funcionando”, a diretora pede para trocar tudo por um relatório urgente para um patrocinador. O que o Guia indica?", "A Luma charity is building a donations app with Scrum. Mid-Sprint, with the goal “mobile donations working”, the director asks to drop everything for an urgent report for a sponsor. What does the Guide indicate?"),
     [(L("A Meta da Sprint não muda no meio da Sprint; o pedido vai ao Product Owner ordenar no Backlog, e só ele pode cancelar a Sprint se a meta perder o sentido", "The Sprint Goal doesn't change mid-Sprint; the request goes to the Product Owner to order in the Backlog, and only they can cancel the Sprint if the goal is obsolete"), True,
       L("Isso: a meta dá foco; o escopo pode ser renegociado com o Product Owner, mas sem pôr a meta em risco. Cancelar é prerrogativa do Product Owner.", "Right: the goal gives focus; scope can be renegotiated with the Product Owner, but without endangering the goal. Cancelling is the Product Owner's call.")),
      (L("Trocar a Meta da Sprint na próxima Daily, já que o Scrum valoriza a adaptação e a diretora é a pessoa com mais autoridade na organização", "Change the Sprint Goal at the next Daily, since Scrum values adaptation and the director is the person with the most authority in the organisation"), False,
       L("Adaptar não é trocar a meta no meio: isso destrói o foco e a previsibilidade. E autoridade hierárquica não substitui o Product Owner.", "Adapting isn't swapping the goal midway: that destroys focus and predictability. And hierarchical authority doesn't replace the Product Owner.")),
      (L("O Scrum Master decide sozinho se o relatório entra na Sprint, porque é ele quem protege o time e responde pela aplicação correta do Scrum na organização", "The Scrum Master decides alone whether the report enters the Sprint, because they protect the team and are accountable for Scrum being applied correctly across the organisation"), False,
       L("O Scrum Master ajuda todos a entender as regras, mas a ordem do trabalho é do Product Owner.", "The Scrum Master helps everyone understand the rules, but the order of work belongs to the Product Owner."))],
     L("A Sprint protege uma meta por um período curto. Mudanças de prioridade passam pelo Product Owner e pelo Backlog; se a meta perder o sentido, o Product Owner cancela a Sprint.",
       "The Sprint protects a goal for a short period. Priority changes go through the Product Owner and the Backlog; if the goal loses its meaning, the Product Owner cancels the Sprint."),
     [L("Quem ordena o trabalho no Scrum?", "Who orders the work in Scrum?"),
      L("O que dá foco a uma Sprint, e quem pode encerrá-la antes da hora?", "What gives a Sprint focus, and who can end it early?")]),
  L("Scrum é **empirismo** com um time, três responsabilidades, cinco eventos e três compromissos; velocidade serve para o time prever, **nunca** para comparar times.",
    "Scrum is **empiricism** with one team, three accountabilities, five events and three commitments; velocity is for the team to forecast, **never** to compare teams."),
  [escolha(L("Qual é o compromisso ligado ao Incremento?", "Which commitment goes with the Increment?"),
     [(L("A Definição de Pronto", "The Definition of Done"), True, L("Isso: só é Incremento o que atende à Definição de Pronto.", "Right: only what meets the Definition of Done is an Increment.")),
      (L("A Meta da Sprint em andamento", "The Goal of the current Sprint"), False, L("A Meta da Sprint é o compromisso do Backlog da Sprint.", "The Sprint Goal is the Sprint Backlog's commitment.")),
      (L("A Meta do Produto", "The Product Goal"), False, L("A Meta do Produto é o compromisso do Backlog do Produto.", "The Product Goal is the Product Backlog's commitment."))],
     L("Backlog do Produto → Meta do Produto; Backlog da Sprint → Meta da Sprint; Incremento → Definição de Pronto.", "Product Backlog → Product Goal; Sprint Backlog → Sprint Goal; Increment → Definition of Done."),
     [L("Qual compromisso diz quando algo está terminado?", "Which commitment says when something is finished?"), L("Pense em qualidade.", "Think of quality.")])],
  resumo=L("O Scrum do Davi tinha crachá e não tinha empirismo: responsabilidades, eventos, compromissos e o lugar da velocidade.", "Davi's Scrum had the badges but no empiricism: accountabilities, events, commitments and where velocity belongs.")))

PEDIDOS_ESPECIAIS = [
    L("Cadastro da transportadora Rio Claro", "Registering the Rio Claro haulier"),
    L("Autorização: carga de cal (perigosa)", "Permit: lime cargo (hazardous)"),
    L("Embarque de 40 cabeças de gado", "Shipping 40 head of cattle"),
    L("Renovação de crachá de estivador", "Renewing a docker's pass"),
    L("Carga de botijões de gás", "Load of gas cylinders"),
    L("Segunda via de manifesto de carga", "Duplicate cargo manifest"),
    L("Autorização de mudança residencial por balsa", "Permit for a house move by barge"),
    L("Cadastro da cooperativa de artesãs", "Registering the craftswomen's cooperative"),
    L("Liberação de equipamento hospitalar", "Release of hospital equipment"),
    L("Transporte de bateria de lítio", "Lithium battery transport"),
    L("Carga de adubo a granel", "Bulk fertiliser load"),
    L("Embarque de mudas para o viveiro", "Shipping seedlings to the nursery")]

def quadro_de_pedidos():
    """Laboratório da m06b: 10 pedidos especiais na fila; aprovação faz 1 por dia (gargalo).
    Sem limites: os 10 começam no dia 1, WIP chega a 10 e o tempo de ciclo médio dos entregues em 10 dias é 5,5.
    Com limite 2 na análise e 2 na aprovação: WIP máximo 4, tempo de ciclo cerca de 3,5, vazão igual (0,8 por dia)."""
    return {"titulo": L("Pedidos especiais do balcão", "Counter special requests"), "modo": "kanban",
        "colunas": [{"id": "fila", "nome": L("Pedidos", "Requests")},
                    {"id": "analise", "nome": L("Análise", "Review"), "capacidade": 2},
                    {"id": "aprov", "nome": L("Aprovação", "Approval"), "capacidade": 1},
                    {"id": "ok", "nome": L("Entregue", "Delivered")}],
        "cartoes": [{"id": f"p{i + 1}", "texto": PEDIDOS_ESPECIAIS[i], "col": "fila", "dias": {"analise": 1, "aprov": 1}} for i in range(10)]}

TABELA_MONTE_CARLO = tabela(
    [L("Semanas para terminar", "Weeks to finish"), L("Simulações", "Simulations"), L("Acumulado", "Cumulative")],
    [["4", "94", "9,4%"], ["5", "565", "65,9%"], ["6", "311", "97,0%"], ["7", "29", "99,9%"], ["8", "1", "100%"]],
    L("1.000 simulações para os 20 pedidos restantes, sorteando a vazão semanal das últimas 10 semanas: 3, 5, 4, 6, 2, 5, 4, 3, 5, 4 (média 4,1).",
      "1,000 simulations for the 20 remaining requests, drawing weekly throughput from the last 10 weeks: 3, 5, 4, 6, 2, 5, 4, 3, 5, 4 (average 4.1)."))

M.append(missao("m06b", 6, L("O quadro que puxa", "The board that pulls"), "otter",
  L("Antes de reabrir o Balcão de cargas e passageiros, o porto começou a receber pedidos especiais: cadastro de transportadoras, carga perigosa, embarque de gado. O quadro do Davi tem 14 cartões “em andamento” e ninguém sabe dizer quando algum vai sair. A aprovação, que só a Rosa pode assinar, faz um pedido por dia. A Associação dos Comerciantes quer saber quando os 20 pedidos dela ficam prontos.",
    "Before reopening the Cargo and Passenger Counter, the port started receiving special requests: haulier registrations, hazardous cargo, cattle shipments. Davi's board has 14 cards “in progress” and nobody can say when any of them will come out. Approval, which only Rosa can sign, handles one request a day. The Traders' Association wants to know when its 20 requests will be ready."),
  L("O **Kanban** (Kanban Guide, 2020) é uma estratégia para otimizar o fluxo de valor com um sistema **puxado** e visual. Tem três práticas: definir e visualizar o fluxo (onde o trabalho começa e termina, as etapas, as políticas), gerenciar ativamente os itens em andamento e melhorar o fluxo. Quatro medidas mínimas:\n"
    "- **WIP**: itens começados e não terminados.\n"
    "- **Vazão**: itens terminados por unidade de tempo.\n"
    "- **Tempo de ciclo**: do início ao fim de um item. (O tempo de atravessamento, o lead time da prática, conta desde o pedido.)\n"
    "- **Idade do item**: há quanto tempo um item em andamento começou. É o alarme mais cedo: não precisa esperar terminar para ver que empacou.\n"
    "O **limite de WIP** cria o sistema puxado: só se começa algo quando algo termina. Ele **não cria capacidade**: a vazão continua limitada pelo gargalo. O que muda é onde o trabalho espera: na fila, antes do compromisso, onde ainda dá para repriorizar, e não no meio do caminho, envelhecendo.\n"
    "A **Lei de Little** liga as três: **tempo de ciclo médio = WIP médio ÷ vazão média**. Vale para médias, num sistema estável (entra mais ou menos o que sai, e o que entra termina). Serve para entender e dimensionar, não para prever um item.\n"
    "O **diagrama de fluxo cumulativo** desenha uma faixa por etapa: a distância vertical é o WIP, a horizontal é aproximadamente o tempo no sistema; faixa alargando é trabalho acumulando.\n"
    "Para prever sem estimar item por item, usa-se **previsão por vazão**: a **simulação de Monte Carlo** sorteia, semana a semana, uma vazão já observada, até acabar o trabalho; repete milhares de vezes e conta em quantas terminou até cada data. O resultado é uma probabilidade (“97% até 6 semanas”), não uma data única. Do histórico de tempos de ciclo sai o **nível de serviço esperado**: “85% dos pedidos saem em até 6 dias”.",
    "**Kanban** (Kanban Guide, 2020) is a strategy for optimising the flow of value with a visual, **pull** system. It has three practices: defining and visualising the workflow (where work starts and ends, the stages, the policies), actively managing items in progress and improving the workflow. Four minimum measures:\n"
    "- **WIP**: items started and not finished.\n"
    "- **Throughput**: items finished per unit of time.\n"
    "- **Cycle time**: from start to finish of an item. (Lead time, common in practice, counts from the request.)\n"
    "- **Work item age**: how long ago an in-progress item started. It's the earliest alarm: you don't have to wait for it to finish to see it's stuck.\n"
    "The **WIP limit** creates the pull system: you only start something when something finishes. It **doesn't create capacity**: throughput is still limited by the bottleneck. What changes is where work waits: in the queue, before commitment, where it can still be reprioritised, rather than midway, ageing.\n"
    "**Little's law** links the three: **average cycle time = average WIP ÷ average throughput**. It holds for averages, in a stable system (roughly as much comes in as goes out, and what comes in gets finished). It's for understanding and sizing, not for predicting a single item.\n"
    "The **cumulative flow diagram** draws one band per stage: vertical distance is WIP, horizontal is roughly time in the system; a widening band is work piling up.\n"
    "To forecast without estimating item by item, use **throughput forecasting**: a **Monte Carlo simulation** draws, week by week, a throughput already observed until the work runs out; it repeats thousands of times and counts how many finished by each date. The result is a probability (“97% within 6 weeks”), not a single date. Cycle-time history gives the **service level expectation**: “85% of requests leave within 6 days”."),
  [termo(L("Limite de WIP", "WIP limit"), L("Máximo de itens em andamento numa etapa; cria o sistema puxado. Não aumenta a capacidade do gargalo.", "Maximum items in progress at a stage; creates the pull system. Doesn't increase bottleneck capacity.")),
   termo(L("Idade do item", "Work item age"), L("Tempo desde o início de um item que ainda não terminou; alarme precoce de item empacado.", "Time since an unfinished item started; an early alarm for a stuck item.")),
   termo(L("Lei de Little", "Little's law"), L("Tempo de ciclo médio = WIP médio ÷ vazão média, para médias em sistema estável.", "Average cycle time = average WIP ÷ average throughput, for averages in a stable system.")),
   termo(L("Simulação de Monte Carlo", "Monte Carlo simulation"), L("Sortear muitas vezes vazões já observadas para obter a probabilidade de terminar até cada data.", "Drawing observed throughputs many times to get the probability of finishing by each date."))],
  [lab(L("Simule 10 dias do quadro. Ponha limites de WIP para que nada envelheça no meio do caminho, sem perder vazão", "Simulate 10 days of the board. Set WIP limits so nothing ages midway, without losing throughput"),
     "quadro", quadro_de_pedidos(),
     [meta(L("Limite de WIP de no máximo 2 na **Análise**", "WIP limit of at most 2 in **Review**"), ["limiteAte", "analise", 2]),
      meta(L("Limite de WIP de no máximo 2 na **Aprovação**", "WIP limit of at most 2 in **Approval**"), ["limiteAte", "aprov", 2]),
      meta(L("Simular pelo menos **10 dias**", "Simulate at least **10 days**"), ["diasMin", 10]),
      meta(L("**Tempo de ciclo** médio de até 4 dias", "Average **cycle time** of up to 4 days"), ["cicloMax", 4]),
      meta(L("No máximo **4 itens em andamento** em qualquer dia", "At most **4 items in progress** on any day"), ["wipMax", 4]),
      meta(L("**Vazão** de pelo menos 0,8 pedido por dia", "**Throughput** of at least 0.8 requests a day"), ["vazaoMin", 0.8])],
     [{"a": "limite", "col": "analise", "n": 2}, {"a": "limite", "col": "aprov", "n": 2}, {"a": "passarDias", "n": 10}],
     L("Sem limite, os 10 pedidos entram na Análise no primeiro dia: o quadro fica cheio, todos envelhecem juntos e o tempo de ciclo médio vai a 5,5 dias. Com limite 2 na Análise e 2 na Aprovação, só entra quem tem vaga: no máximo 4 em andamento e tempo de ciclo perto de 3,5 dias. Repare no que **não** mudou: a vazão (0,8 por dia, presa à Rosa, que aprova 1 por dia) e o tempo de atravessamento de quem pediu no dia 0. O limite não criou capacidade; ele tirou a espera do meio do caminho e a pôs na fila, onde ainda dá para mudar a ordem.",
       "Without limits, all 10 requests enter Review on day one: the board fills up, they all age together and average cycle time reaches 5.5 days. With a limit of 2 in Review and 2 in Approval, only items with a free slot get in: at most 4 in progress and cycle time near 3.5 days. Notice what **didn't** change: throughput (0.8 a day, tied to Rosa, who approves 1 a day) and the lead time for those who asked on day 0. The limit created no capacity; it took the waiting out of the middle and put it in the queue, where the order can still change."),
     [L("Rode 10 dias sem limite e veja a idade dos cartões. Depois reinicie a simulação e teste limites.", "Run 10 days with no limits and look at the cards' ages. Then restart the simulation and try limits."),
      L("A Aprovação faz 1 por dia. Quantos itens precisam estar na frente dela para ela nunca ficar parada?", "Approval does 1 a day. How many items need to be ahead of it so it's never idle?")],
     permite=["limite", "passarDia", "passarDias", "reiniciarSim"], mostrar=["little"]),
   numero(L("O quadro de manutenção do porto entrega em média 4,5 itens por semana. A Otter quer tempo de ciclo médio de 2 semanas. Pela Lei de Little, qual deve ser o **WIP médio** do quadro?", "The port's maintenance board delivers 4.5 items a week on average. Otter wants an average cycle time of 2 weeks. By Little's law, what should the board's **average WIP** be?"),
     9,
     L("Tempo de ciclo = WIP ÷ vazão, então WIP = tempo de ciclo × vazão = 2 × 4,5 = **9 itens**. Hoje o quadro tem 18: com a mesma vazão, o tempo de ciclo médio é 4 semanas. Baixar o WIP para 9 encurta o ciclo sem ninguém trabalhar mais rápido, desde que o sistema esteja estável e os itens que saem do andamento esperem na fila, não sumam.",
       "Cycle time = WIP ÷ throughput, so WIP = cycle time × throughput = 2 × 4.5 = **9 items**. The board has 18 today: with the same throughput, average cycle time is 4 weeks. Bringing WIP down to 9 shortens the cycle without anyone working faster, provided the system is stable and the items taken out of progress wait in the queue rather than vanish."),
     [L("Reorganize a Lei de Little para isolar o WIP.", "Rearrange Little's law to isolate WIP."),
      L("WIP = tempo de ciclo × vazão.", "WIP = cycle time × throughput.")],
     unidade=L("itens", "items"), tolerancia=0),
   escolha(L("Com o resultado das simulações, o que a Otter deve dizer à Associação dos Comerciantes sobre os 20 pedidos?", "Given the simulation results, what should Otter tell the Traders' Association about the 20 requests?"),
     [(L("“Até 6 semanas, com cerca de 97% de chance; em 5 semanas a chance é de uns 66%. Atualizamos a previsão toda semana com a vazão nova.”", "“Within 6 weeks, with about a 97% chance; within 5 weeks the chance is around 66%. We'll update the forecast every week with the new throughput.”"), True,
       L("Isso: previsão como probabilidade, com o nível de confiança à vista e a promessa de atualizar. Quem ouve pode decidir quanto risco aceita.", "Right: a forecast as a probability, with the confidence level in plain sight and a promise to update. The listener can decide how much risk to accept.")),
      (L("“Em 5 semanas, porque 20 dividido pela vazão média de 4,1 dá 4,9, e a média é a melhor estimativa que existe para qualquer previsão do futuro.”", "“In 5 weeks, because 20 divided by the average throughput of 4.1 gives 4.9, and the average is the best possible estimate for any forecast of the future.”"), False,
       L("Prometer pela média dá cerca de 66% de chance de cumprir: uma em cada três vezes a promessa falha.", "Promising on the average gives about a 66% chance of keeping it: one time in three the promise fails.")),
      (L("“Em 4,88 semanas: a simulação é matemática, então podemos dar uma data exata e cobrar da equipe o cumprimento dela.”", "“In 4.88 weeks: the simulation is mathematical, so we can give an exact date and hold the team to it.”"), False,
       L("Precisão falsa: a simulação produz uma distribuição, não uma data. E transformar a previsão em cobrança faz a equipe esconder o atraso.", "False precision: the simulation produces a distribution, not a date. And turning the forecast into a demand makes the team hide delays."))],
     L("Monte Carlo transforma o histórico de vazão em probabilidades. A previsão vale enquanto o futuro se parecer com as semanas sorteadas; por isso se atualiza a cada semana.",
       "Monte Carlo turns throughput history into probabilities. The forecast holds while the future resembles the sampled weeks; that's why it's updated every week."),
     [L("Leia a coluna acumulada: qual é a chance de terminar em 5 semanas? E em 6?", "Read the cumulative column: what's the chance of finishing in 5 weeks? And in 6?"),
      L("Uma boa previsão diz a data e a confiança.", "A good forecast states the date and the confidence.")],
     contexto=TABELA_MONTE_CARLO),
   multipla(L("Quais leituras do quadro e do diagrama de fluxo cumulativo estão certas? Marque todas.", "Which readings of the board and the cumulative flow diagram are right? Tick all."),
     [(L("A distância vertical entre a linha de chegada e a de saída é o WIP", "The vertical distance between the arrivals and departures lines is the WIP"), True),
      (L("Uma faixa que alarga semana a semana mostra trabalho acumulando naquela etapa", "A band that widens week by week shows work piling up at that stage"), True),
      (L("Um pedido com 9 dias de idade, quando o nível de serviço é 85% em 6 dias, pede ação já", "A request 9 days old, when the service level is 85% within 6 days, calls for action now"), True),
      (L("A Lei de Little prevê o tempo de ciclo de cada pedido individual", "Little's law predicts the cycle time of each individual request"), False),
      (L("Pôr limite de WIP aumenta a capacidade da etapa gargalo", "Setting a WIP limit increases the bottleneck stage's capacity"), False),
      (L("Linha de saída reta e horizontal no diagrama indica um fluxo saudável", "A flat, horizontal departures line on the diagram shows healthy flow"), False)],
     L("No diagrama de fluxo cumulativo, vertical é WIP e horizontal é tempo; faixa que alarga é fila crescendo; linha de saída horizontal quer dizer que **nada está sendo entregue**. A idade do item é o sinal mais cedo: um pedido que já passou do nível de serviço precisa de alguém olhando hoje. Little fala de médias, e limite de WIP não cria capacidade.",
       "On the cumulative flow diagram, vertical is WIP and horizontal is time; a widening band is a growing queue; a horizontal departures line means **nothing is being delivered**. Work item age is the earliest signal: a request already past the service level needs someone looking at it today. Little speaks of averages, and a WIP limit creates no capacity."),
     [L("No diagrama, o que cada eixo mede?", "On the diagram, what does each axis measure?"),
      L("Little vale para médias. O que o limite de WIP muda, e o que ele não muda?", "Little holds for averages. What does a WIP limit change, and what doesn't it?")])],
  escolha(L("Uma oficina de bicicletas tem 30 bicicletas desmontadas e termina, em média, 10 por dia. O dono promete “pronta amanhã” a todo cliente e vive pedindo desculpas. O que resolve?", "A bike workshop has 30 bikes taken apart and finishes 10 a day on average. The owner promises “ready tomorrow” to every customer and keeps apologising. What fixes it?"),
     [(L("Limitar as bicicletas em conserto a cerca de 10, deixar as outras na fila sem desmontar e prometer prazos tirados do histórico, não do desejo", "Limit bikes under repair to about 10, leave the others in the queue without taking them apart and promise times taken from history, not wishes"), True,
       L("Isso: com 30 em andamento e vazão 10, o tempo médio é 3 dias (Little). Limitando o WIP, quem entra sai mais rápido, e a fila deixa claro o que esperar.", "Right: with 30 in progress and throughput of 10, average time is 3 days (Little). Limiting WIP, whoever goes in comes out faster, and the queue makes clear what to expect.")),
      (L("Desmontar todas as bicicletas assim que chegam, para adiantar o diagnóstico e mostrar ao cliente que o serviço já começou", "Take every bike apart as soon as it arrives, to get ahead on diagnosis and show the customer the work has started"), False,
       L("Isso aumenta o WIP e o tempo de ciclo: começar não é terminar, e bicicleta desmontada ocupa espaço e atenção.", "That raises WIP and cycle time: starting isn't finishing, and a dismantled bike takes up space and attention.")),
      (L("Prometer “pronta amanhã” só aos clientes mais antigos e fiéis, e aos novos dizer que depende, para não perder ninguém para a oficina concorrente", "Promise “ready tomorrow” only to long-standing, loyal customers, and tell new ones it depends, so as not to lose anyone to the rival workshop down the road"), False,
       L("Escolher a quem mentir não muda a vazão nem o tempo de ciclo; só espalha a frustração de outro jeito.", "Choosing whom to mislead changes neither throughput nor cycle time; it just spreads the frustration differently."))],
     L("Little: tempo médio = WIP ÷ vazão = 30 ÷ 10 = 3 dias. Menos trabalho começado, mais entrega por item; e a promessa sai do histórico.",
       "Little: average time = WIP ÷ throughput = 30 ÷ 10 = 3 days. Less work started, faster delivery per item; and the promise comes from history."),
     [L("Aplique a Lei de Little aos números da oficina.", "Apply Little's law to the workshop's numbers."),
      L("Começar mais cedo encurta ou alonga o tempo de cada bicicleta?", "Does starting earlier shorten or lengthen each bike's time?")]),
  L("Limite o **WIP** para puxar o trabalho, vigie a **idade** dos itens e preveja com o histórico de **vazão** como probabilidade, nunca como data única.",
    "Limit **WIP** to pull the work, watch item **age** and forecast with **throughput** history as a probability, never a single date."),
  [escolha(L("Por que limitar o WIP reduz o tempo de ciclo mesmo sem aumentar a vazão?", "Why does limiting WIP reduce cycle time even without increasing throughput?"),
     [(L("Pela Lei de Little: com a mesma vazão, menos itens em andamento significam menos tempo médio de cada um dentro do sistema", "By Little's law: with the same throughput, fewer items in progress mean less average time for each inside the system"), True,
       L("Isso.", "Right.")),
      (L("Porque as pessoas trabalham mais rápido quando veem menos cartões no quadro e se sentem menos pressionadas pela quantidade de trabalho", "Because people work faster when they see fewer cards on the board and feel less pressured by the sheer amount of work ahead"), False,
       L("Pode até acontecer, mas não é o mecanismo: a conta funciona com a mesma velocidade.", "It may happen, but it's not the mechanism: the sum works at the same speed.")),
      (L("Porque o limite elimina os pedidos de menor valor, que saem do quadro e deixam de contar no cálculo do tempo médio", "Because the limit eliminates lower-value requests, which leave the board and no longer count in the average time calculation"), False,
       L("O limite não descarta pedidos; eles esperam na fila, antes de começar.", "The limit doesn't discard requests; they wait in the queue, before starting."))],
     L("Tempo de ciclo médio = WIP médio ÷ vazão média.", "Average cycle time = average WIP ÷ average throughput."),
     [L("Qual fórmula liga WIP, vazão e tempo?", "Which formula links WIP, throughput and time?"), L("Mantenha a vazão fixa e reduza o WIP.", "Hold throughput fixed and reduce WIP.")])],
  resumo=L("14 cartões em andamento e nenhuma previsão: limite de WIP, idade do item, Lei de Little e Monte Carlo.", "14 cards in progress and no forecast: WIP limits, work item age, Little's law and Monte Carlo."),
  aparte=("davi", L("Mas se todos estão em andamento, todos estão andando, não?", "But if they're all in progress, they're all progressing, right?"))))

def quadro_do_balcao():
    """Laboratório da m06c: 12 pedidos; documentos e vistoria levam 2 dias (gargalo com 2 pessoas = 1 pedido por dia).
    Sem limites: WIP 12 e idade 11. Limites 1/1/1: a vistoria fica sem trabalho e a vazão cai para cerca de 0,33.
    Limites 2/3/2: vazão cerca de 0,67, WIP até 7, idade até 6 em todas as ordens de processamento conferidas."""
    return {"titulo": L("Balcão: pedidos especiais", "Counter: special requests"), "modo": "kanban",
        "colunas": [{"id": "fila", "nome": L("Pedidos", "Requests")},
                    {"id": "triagem", "nome": L("Triagem", "Triage"), "capacidade": 2},
                    {"id": "docs", "nome": L("Documentos e vistoria", "Documents and inspection"), "capacidade": 2},
                    {"id": "lib", "nome": L("Liberação", "Release"), "capacidade": 2},
                    {"id": "ok", "nome": L("Entregue", "Delivered")}],
        "cartoes": [{"id": f"c{i + 1}", "texto": PEDIDOS_ESPECIAIS[i], "col": "fila", "dias": {"triagem": 1, "docs": 2, "lib": 1},
                     **({"detalhe": L("Peixe resfriado da Cooperativa: precisa embarcar hoje", "The Cooperative's chilled fish: must ship today")} if i == 2 else {}),
                     **({"detalhe": L("O navio zarpa no dia 20; depois disso a autorização não vale nada", "The ship sails on the 20th; after that the permit is worthless")} if i == 7 else {})}
                    for i in range(12)]}

M.append(missao("m06c", 6, L("Desafio: o jeito de trabalhar do balcão", "Challenge: how the counter should work"), "iara",
  L("A Mestra Iara chama todos à Sala do quadro. O balcão vai atender por dia uns 300 pedidos de rotina, de minutos cada; por semana, uns 15 pedidos especiais de vários dias e 2 ou 3 urgências (carga perecível que precisa embarcar em horas), além de autorizações com data de navio. Em paralelo, o porto quer um sistema novo de senhas e agendamento, que ninguém sabe ainda como deve ser. O Davi propõe “Scrum puro: Sprints de duas semanas para tudo”. A Iara não quer um rótulo: quer a justificativa.",
    "Captain Iara calls everyone to the Board Room. Each day the counter will handle around 300 routine requests, minutes each; each week, around 15 special requests lasting several days and 2 or 3 urgent ones (perishable cargo that must ship within hours), plus permits tied to a ship's date. Meanwhile, the port wants a new ticketing and booking system that nobody yet knows how it should look. Davi proposes “pure Scrum: two-week Sprints for everything”. Iara doesn't want a label: she wants the reasoning."),
  L("Escolher um jeito de trabalhar é casar o método com a **natureza do trabalho**, não com a moda. Perguntas que decidem: que incerteza existe (no quê fazer, no como fazer)? Como a demanda chega? Quanto custa esperar? Com que frequência é preciso inspecionar com quem usa?\n"
    "- **Preditivo** (plano detalhado, linha de base, marcos): bom quando o escopo é estável e mudar sai caro, como a obra física do novo balcão, com projeto aprovado e contrato fechado.\n"
    "- **Scrum**: bom para criar um **produto** sob incerteza, quando dá para proteger uma Meta da Sprint por algumas semanas e inspecionar um Incremento com os usuários. Num **balcão de operação**, Scrum puro costuma ser escolha ruim: a demanda chega a toda hora, a prioridade muda no mesmo dia, e uma meta de duas semanas vira ficção quando boa parte do trabalho ainda nem chegou.\n"
    "- **Kanban**: bom para **fluxo contínuo** de itens variados. Limites de WIP, nível de serviço esperado e **cadências** (repor a fila, revisar o fluxo, olhar riscos) dão previsibilidade sem fingir que a demanda é planejável.\n"
    "- **Classes de serviço** (do Método Kanban, de David Anderson; o Kanban Guide não as define) são políticas para custos de atraso diferentes: **expresso** (custo alto e imediato: fura a fila, com limite próprio, de preferência um por vez, porque atrasa os outros), **data fixa** (perde o valor depois de uma data: começa a tempo, nem cedo nem tarde), **padrão** (o custo cresce aos poucos: primeiro a entrar, primeiro a sair) e **intangível** (não dói hoje, mas vira urgência se ignorada, como atualizar o manual).\n"
    "- **Híbrido** não é ficar no meio: é usar cada abordagem onde ela se paga, e saber dizer por quê.\n"
    "Toda previsão por fluxo (Little, Monte Carlo, nível de serviço) tem uma **limitação**: supõe que o futuro se parece com o passado medido. Na cheia, com regra nova ou com equipe nova, refaça com dados novos.",
    "Choosing a way of working means matching the method to the **nature of the work**, not to fashion. Deciding questions: what uncertainty exists (in what to do, in how to do it)? How does demand arrive? How much does waiting cost? How often do you need to inspect with users?\n"
    "- **Predictive** (detailed plan, baseline, milestones): good when scope is stable and change is expensive, like the physical build of the new counter, with an approved design and a fixed-price contract.\n"
    "- **Scrum**: good for creating a **product** under uncertainty, when you can protect a Sprint Goal for a few weeks and inspect an Increment with users. At an **operations counter**, pure Scrum is usually a poor choice: demand arrives all the time, priorities change within the day, and a two-week goal becomes fiction when much of the work hasn't even arrived yet.\n"
    "- **Kanban**: good for a **continuous flow** of varied items. WIP limits, a service level expectation and **cadences** (replenishing the queue, reviewing the flow, looking at risks) give predictability without pretending demand can be planned.\n"
    "- **Classes of service** (from the Kanban Method, by David Anderson; the Kanban Guide doesn't define them) are policies for different costs of delay: **expedite** (high, immediate cost: jumps the queue, with its own limit, ideally one at a time, because it delays the others), **fixed date** (loses its value after a date: starts in time, neither early nor late), **standard** (cost grows gradually: first in, first out) and **intangible** (doesn't hurt today, but becomes urgent if ignored, like updating the manual).\n"
    "- **Hybrid** isn't sitting in the middle: it's using each approach where it pays off, and being able to say why.\n"
    "Every flow-based forecast (Little, Monte Carlo, service level) has a **limitation**: it assumes the future resembles the measured past. In a flood, with a new rule or a new team, redo it with fresh data."),
  [termo(L("Classe de serviço", "Class of service"), L("Política de atendimento ligada ao custo do atraso: expresso, data fixa, padrão ou intangível (Método Kanban).", "A service policy tied to the cost of delay: expedite, fixed date, standard or intangible (Kanban Method).")),
   termo(L("Nível de serviço esperado", "Service level expectation"), L("Previsão tirada do histórico: “85% dos pedidos saem em até X dias”.", "A forecast drawn from history: “85% of requests leave within X days”.")),
   termo(L("Cadência", "Cadence"), L("Encontro com ritmo fixo para repor a fila, revisar o fluxo ou os riscos, sem amarrar o trabalho a um lote.", "A meeting at a fixed rhythm to replenish the queue, review flow or risks, without tying the work to a batch.")),
   termo(L("Abordagem híbrida", "Hybrid approach"), L("Combinar preditivo, Scrum e Kanban, cada um onde se paga, com justificativa explícita.", "Combining predictive, Scrum and Kanban, each where it pays off, with explicit reasoning."))],
  [escolha(L("Qual proposta a Mestra Iara aprova? Repare na justificativa, não só no nome.", "Which proposal does Captain Iara approve? Look at the reasoning, not just the name."),
     [(L("Kanban na operação, com limites de WIP, classes de serviço e nível de serviço medido; Sprints só no sistema de senhas, onde há um produto incerto para inspecionar com os usuários", "Kanban for operations, with WIP limits, classes of service and a measured service level; Sprints only for the ticketing system, where there's an uncertain product to inspect with users"), True,
       L("Aprovada: cada parte do trabalho recebe o método que combina com a demanda e a incerteza dela, e a justificativa diz isso.", "Approved: each part of the work gets the method that matches its demand and uncertainty, and the reasoning says so.")),
      (L("Kanban na operação e Sprints no sistema de senhas, porque é o modelo das organizações mais modernas do setor e o time vai parecer mais ágil para a Prefeitura e para os comerciantes", "Kanban for operations and Sprints for the ticketing system, because it's the model of the sector's most modern organisations and the team will look more agile to City Hall and the traders"), False,
       L("O desenho é o mesmo da proposta aprovada, mas a justificativa é imagem. Na primeira dificuldade, ninguém vai saber por que manter ou mudar.", "The design is the same as the approved one, but the reasoning is image. At the first difficulty, nobody will know why to keep or change it.")),
      (L("Scrum puro para tudo: Sprints de duas semanas com Meta da Sprint para o balcão, e as urgências esperam a próxima Sprint para não quebrar o compromisso do time", "Pure Scrum for everything: two-week Sprints with a Sprint Goal for the counter, and urgent items wait for the next Sprint so as not to break the team's commitment"), False,
       L("Peixe resfriado não espera duas semanas. Num fluxo contínuo e urgente, a Meta da Sprint vira ficção ou vira desculpa para não atender.", "Chilled fish can't wait two weeks. In a continuous, urgent flow, the Sprint Goal becomes fiction or an excuse not to serve.")),],
     L("O rótulo vale pouco. A justificativa boa liga o método à forma como a demanda chega (contínua e com urgências, na operação), à incerteza (alta no produto novo) e ao custo do atraso (classes de serviço).",
       "The label is worth little. Good reasoning links the method to how demand arrives (continuous and with urgent items, in operations), to uncertainty (high in the new product) and to the cost of delay (classes of service)."),
     [L("Duas propostas têm o mesmo desenho. O que as diferencia?", "Two proposals have the same design. What sets them apart?"),
      L("Pergunte a cada proposta: o que acontece com o peixe que precisa embarcar hoje?", "Ask each proposal: what happens to the fish that must ship today?")]),
   lab(L("Monte o quadro dos pedidos especiais: classes de serviço nos pedidos que pedem, limites de WIP que não deixem nada envelhecer nem deixem a vistoria parada, e 12 dias simulados", "Set up the special requests board: classes of service on the requests that need them, WIP limits that let nothing age and don't leave inspection idle, and 12 simulated days"),
     "quadro", quadro_do_balcao(),
     [meta(L("O peixe resfriado (c3) marcado como **expresso**", "The chilled fish (c3) marked as **expedite**"), ["marcado", "c3", "classe", "expresso"]),
      meta(L("A autorização do navio do dia 20 (c8) marcada como **data fixa**", "The permit for the ship on the 20th (c8) marked as **fixed date**"), ["marcado", "c8", "classe", "data_fixa"]),
      meta(L("Simular pelo menos **12 dias**", "Simulate at least **12 days**"), ["diasMin", 12]),
      meta(L("**Vazão** de pelo menos 0,6 pedido por dia", "**Throughput** of at least 0.6 requests a day"), ["vazaoMin", 0.6]),
      meta(L("No máximo **7 itens em andamento** em qualquer dia", "At most **7 items in progress** on any day"), ["wipMax", 7]),
      meta(L("Nenhum item em andamento com **idade** acima de 6 dias", "No item in progress **older** than 6 days"), ["idadeMax", 6])],
     [{"a": "marcar", "id": "c3", "k": "classe", "v": "expresso"}, {"a": "marcar", "id": "c8", "k": "classe", "v": "data_fixa"},
      {"a": "limite", "col": "triagem", "n": 2}, {"a": "limite", "col": "docs", "n": 3}, {"a": "limite", "col": "lib", "n": 2},
      {"a": "passarDias", "n": 12}],
     L("Sem limites, os 12 pedidos começam juntos e envelhecem até 11 dias. Limites de 1 em cada etapa parecem disciplina, mas deixam Documentos e vistoria, que leva 2 dias e tem 2 pessoas, sem trabalho na frente: a vazão cai pela metade. Limites de 2, 3 e 2 mantêm o gargalo sempre ocupado e o resto enxuto. As classes de serviço viram política: o peixe fura a fila (e o quadro mostra quem ele atrasou), a autorização com data começa a tempo de sair antes do dia 20.",
       "Without limits, all 12 requests start together and age up to 11 days. Limits of 1 at every stage look like discipline, but leave Documents and inspection, which takes 2 days and has 2 people, with no work in front of it: throughput halves. Limits of 2, 3 and 2 keep the bottleneck always busy and the rest lean. Classes of service become policy: the fish jumps the queue (and the board shows whom it delayed), the dated permit starts in time to leave before the 20th."),
     [L("Teste limites bem apertados e veja o que acontece com a vazão.", "Try very tight limits and see what happens to throughput."),
      L("A etapa mais lenta precisa de trabalho esperando na frente dela.", "The slowest stage needs work waiting in front of it.")],
     permite=["marcar", "limite", "passarDia", "passarDias", "reiniciarSim"], mostrar=["little"]),
   classificar(L("Que classe de serviço cabe em cada pedido do balcão?", "Which class of service fits each counter request?"),
     [("expresso", L("Expresso", "Expedite")), ("data_fixa", L("Data fixa", "Fixed date")), ("padrao", L("Padrão", "Standard")), ("intangivel", L("Intangível", "Intangible"))],
     [(L("Carga de peixe resfriado que precisa embarcar hoje", "Chilled fish cargo that must ship today"), "expresso"),
      (L("Socorro: remédio para a ilha isolada pela cheia", "Emergency: medicine for the island cut off by the flood"), "expresso"),
      (L("Autorização para o navio que zarpa no dia 20", "Permit for the ship sailing on the 20th"), "data_fixa"),
      (L("Renovação da licença sanitária, que vence em 30 dias", "Renewing the health licence, which expires in 30 days"), "data_fixa"),
      (L("Cadastro de nova transportadora", "Registering a new haulier"), "padrao"),
      (L("Segunda via de comprovante de embarque", "Duplicate boarding receipt"), "padrao"),
      (L("Atualizar o manual de procedimentos do balcão", "Updating the counter's procedures manual"), "intangivel"),
      (L("Trocar a impressora de etiquetas que falha uma vez por semana", "Replacing the label printer that fails once a week"), "intangivel")],
     L("A classe vem do **custo do atraso**. Expresso: alto e imediato (o peixe estraga, a ilha fica sem remédio). Data fixa: o valor cai a zero numa data conhecida, então o pedido começa a tempo, não antes. Padrão: o custo cresce aos poucos, e a ordem de chegada é justa. Intangível: hoje não dói, mas a impressora que falha toda semana e o manual desatualizado viram urgência se ninguém reservar capacidade para eles.",
       "The class comes from the **cost of delay**. Expedite: high and immediate (the fish spoils, the island has no medicine). Fixed date: value drops to zero on a known date, so the request starts in time, not earlier. Standard: cost grows gradually, and arrival order is fair. Intangible: it doesn't hurt today, but the printer that fails every week and the outdated manual become urgent if nobody reserves capacity for them."),
     [L("Pergunte de cada pedido: quanto custa esperar um dia?", "Ask of each request: how much does waiting one day cost?"),
      L("Separe o que perde valor de uma vez numa data do que perde aos poucos.", "Separate what loses value all at once on a date from what loses it gradually.")]),
   escolha(L("O Davi quer pôr uma placa no balcão: “Pedidos especiais: 85% em até 8 dias”, calculada com os tempos de ciclo dos últimos 3 meses. Qual limitação precisa acompanhar essa promessa?", "Davi wants a sign at the counter: “Special requests: 85% within 8 days”, worked out from the last 3 months' cycle times. Which limitation must go with that promise?"),
     [(L("Vale enquanto demanda e jeito de trabalhar se parecerem com os desses 3 meses; na cheia ou com regra nova, refaz-se, e os 15% acima de 8 dias pedem uma política", "It holds while demand and ways of working resemble those 3 months; in a flood or under a new rule it's redone, and the 15% beyond 8 days need a policy"), True,
       L("Isso: o nível de serviço é uma previsão empírica, com validade e uma cauda que precisa de tratamento (vigiar a idade, escalar).", "Right: the service level is an empirical forecast, with a shelf life and a tail that needs handling (watching age, escalating).")),
      (L("Nenhuma: 85% é um resultado estatístico calculado com dados reais, então vale para qualquer período, inclusive para a temporada de cheias", "None: 85% is a statistical result calculated from real data, so it holds for any period, including the flood season"), False,
       L("Dado real do passado não garante o futuro; a cheia muda a demanda e o tempo de vistoria.", "Real data from the past doesn't guarantee the future; the flood changes demand and inspection time.")),
      (L("Ela só vale se cada pedido for estimado em pontos na chegada, porque sem estimativa individual não há como saber de verdade quanto tempo cada pedido vai levar", "It only holds if each request is estimated in points on arrival, because without individual estimates there's no way to know how long a request takes"), False,
       L("O nível de serviço vem do histórico do fluxo, justamente sem estimar item por item.", "The service level comes from flow history, precisely without estimating item by item."))],
     L("Previsões por fluxo são poderosas e baratas, mas supõem que o futuro se parece com a amostra. Diga a validade, vigie a idade dos itens e recalcule quando o contexto mudar.",
       "Flow forecasts are powerful and cheap, but they assume the future resembles the sample. State the shelf life, watch item age and recalculate when the context changes."),
     [L("De onde veio o número, e o que precisa continuar igual para ele valer?", "Where did the number come from, and what must stay the same for it to hold?"),
      L("E os outros 15%?", "And the other 15%?")])],
  escolha(L("A Prefeitura vai construir a rampa de acessibilidade do terminal: projeto aprovado, norma técnica fixa, licitação com preço fechado e prazo de 4 meses. Qual abordagem a Iara aprovaria para essa obra?", "City Hall will build the terminal's accessibility ramp: approved design, fixed technical standard, fixed-price tender and a 4-month deadline. Which approach would Iara approve for this build?"),
     [(L("Preditiva, com linha de base, marcos e controle de mudanças: o escopo é estável, mudar sai caro e o contrato já fixa o que será entregue", "Predictive, with a baseline, milestones and change control: scope is stable, change is costly and the contract already fixes the deliverable"), True,
       L("Isso: sem incerteza de produto a descobrir, o valor do ciclo curto de inspeção é pequeno, e o custo de mudar concreto é alto.", "Right: with no product uncertainty to discover, the value of a short inspection cycle is small, and the cost of changing concrete is high.")),
      (L("Scrum, com Sprints de duas semanas e Revisões com os usuários, porque abordagens ágeis entregam valor mais cedo em qualquer tipo de projeto", "Scrum, with two-week Sprints and Reviews with users, because agile approaches deliver value earlier on any kind of project"), False,
       L("“Qualquer tipo de projeto” é dogma: meia rampa não é um Incremento utilizável, e a norma já diz o que ela precisa ser.", "“Any kind of project” is dogma: half a ramp isn't a usable Increment, and the standard already says what it must be.")),
      (L("Kanban, com limite de WIP nas frentes da obra, porque obra é um fluxo contínuo de tarefas e o quadro dá mais transparência que o cronograma", "Kanban, with WIP limits on the work fronts, because construction is a continuous flow of tasks and a board is more transparent than a schedule"), False,
       L("Uma obra única com sequência técnica e prazo contratual pede cronograma e caminho crítico; um quadro pode ajudar no dia a dia, mas não substitui o plano.", "A one-off build with a technical sequence and a contractual deadline needs a schedule and a critical path; a board can help day to day, but doesn't replace the plan."))],
     L("Sem dogma: preditivo é a escolha certa quando o escopo é estável e mudar é caro. O mesmo critério que tira o Scrum puro do balcão tira o ágil da rampa.",
       "No dogma: predictive is the right choice when scope is stable and change is expensive. The same criterion that rules pure Scrum out of the counter rules agile out of the ramp."),
     [L("Há incerteza sobre o que entregar?", "Is there uncertainty about what to deliver?"),
      L("Quanto custa mudar depois de feito?", "How much does it cost to change once built?")]),
  L("Escolha o método pela **natureza do trabalho** (demanda, incerteza, custo do atraso) e diga a **limitação** de cada previsão; o rótulo não justifica nada.",
    "Choose the method by the **nature of the work** (demand, uncertainty, cost of delay) and state each forecast's **limitation**; the label justifies nothing."),
  [escolha(L("O que um item expresso custa ao resto do quadro?", "What does an expedite item cost the rest of the board?"),
     [(L("Ele fura a fila e ocupa capacidade, então o tempo de ciclo dos outros cresce; por isso se limita a quantidade de expressos ao mesmo tempo", "It jumps the queue and takes capacity, so everyone else's cycle time grows; that's why the number of simultaneous expedites is limited"), True,
       L("Isso: expresso tem custo; sem limite, tudo vira urgente e nada é.", "Right: expedite has a cost; without a limit, everything becomes urgent and nothing is.")),
      (L("Nada: o expresso usa uma raia separada no quadro, então não divide atendentes nem tempo com os pedidos de nenhuma das outras classes de serviço", "Nothing: the expedite item uses a separate lane on the board, so it shares neither attendants nor time with requests from any of the other classes"), False,
       L("Raia separada no desenho não cria gente nova; quem atende o expresso deixa outro pedido parado.", "A separate lane on the drawing doesn't create new people; whoever serves the expedite leaves another request waiting.")),
      (L("Só custa se o expresso for mais demorado que os outros pedidos; se for rápido, a passagem dele pela fila é neutra para o fluxo", "It only costs if the expedite item takes longer than the others; if it's quick, its passage through the queue is neutral for the flow"), False,
       L("Mesmo rápido, ele interrompe quem estava trabalhando e empurra a fila; a troca de contexto também custa.", "Even if quick, it interrupts whoever was working and pushes the queue back; the context switch costs too."))],
     L("Expresso compra velocidade para um item com o tempo dos outros. Use com política e limite.", "Expedite buys speed for one item with everyone else's time. Use it with a policy and a limit."),
     [L("De onde sai a capacidade que o expresso usa?", "Where does the capacity the expedite uses come from?"), L("O que acontece se metade dos pedidos virar expresso?", "What happens if half the requests become expedite?")])],
  resumo=L("Scrum puro num balcão? A Mestra Iara premia a justificativa: Kanban com classes de serviço, Sprints onde há produto incerto e a limitação de toda previsão.", "Pure Scrum at a counter? Captain Iara rewards the reasoning: Kanban with classes of service, Sprints where there's an uncertain product and the limitation of every forecast."),
  desafio=True,
  aparte=("davi", L("Scrum é o mais famoso, então é o melhor, não é?", "Scrum is the most famous, so it's the best, isn't it?"))))
