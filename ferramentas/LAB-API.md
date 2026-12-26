# Laboratório do Otter.ops: aparelhos, ações e verificações

Contrato entre o conteúdo (`ferramentas/ato*.py`, `projeto_final.py`) e o motor (`js/jogo/lab-modelos.js`, desenhado por
`js/jogo/laboratorio.js`). Todo texto visível é `L(pt, en)`. Um laboratório no conteúdo:

```python
lab(enunciado, "rede", cenario, [meta(L(...), ["fimAte", 40]), ...], solucao=[{"a": "comprimir", "id": "t5", "dias": 2}, ...], explica, pistas, **opcoes)
```

- `meta(texto, [verificacao, *args], nao=False, alerta=None)`: `nao=True` = meta de cuidado (começa cumprida e quebra se a pessoa fizer a coisa errada).
- O CI (`testes/laboratorio.mjs`) confere que o cenário inicial NÃO cumpre todas as metas, que as metas `nao` começam cumpridas e que a `solucao` cumpre todas.
- Números são didáticos e redondos. Dinheiro em reais inteiros (R$). Tempo em dias (projeto) ou minutos/horas (operação), dito no cenário (`unidade`).
- Nomes desta tabela são fixos: o motor pode acrescentar, nunca renomear.

## 1. `quadro`: quadro de cartões em colunas (escopo, mudanças, Kanban, partes interessadas, retrospectiva)
Cenário: `{titulo, modo: "livre"|"kanban"|"grade", colunas: [{id, nome, limite?, capacidade?}], cartoes: [{id, texto, col, detalhe?, dias?, classe?}], grade?: {x: L, y: L}, mudancas?: [{id, texto, impacto: L}], dias_sim?: n}`
- `livre`: arrastar cartões entre colunas (classificar). `grade`: 4 colunas com ids `q-baixo-baixo`, `q-baixo-alto`, `q-alto-baixo`, `q-alto-alto` (x-y: poder-interesse etc.), desenhadas como matriz 2x2.
- `kanban`: colunas em ordem do fluxo; a primeira é a fila "A fazer" (pedido já feito) e a última é "Entregue". Cada cartão tem `dias` = dias de trabalho em CADA coluna de trabalho (número ou {col: n}); cada coluna de trabalho tem `capacidade` (cartões trabalhados por dia) e `limite` (WIP, opcional). `passarDia` avança um dia: cada coluna trabalha até `capacidade` cartões (1 dia de trabalho cada); cartão com trabalho zerado passa para a próxima coluna se ela tiver vaga (respeita `limite`); a primeira coluna puxa da fila (coluna "A fazer") só se houver vaga. Registra dia do pedido (entrada na fila), do início (saída da fila) e da entrega. Lead time = entrega − pedido; tempo de ciclo = entrega − início; idade do item = dias desde o início para os ainda em andamento.
- `mudancas`: pedidos de mudança mostrados como cartões com botão "Ver impacto" e decisão.

Ações: `mover{id, col}`, `limite{col, n}` (n=0 tira o limite), `passarDia{}`, `passarDias{n}`, `reiniciarSim{}`, `marcar{id, k, v}` (ex.: k="classe", v="expresso"), `verImpacto{id}`, `decidir{id, v}` (v = "aprovar"|"recusar"|"adiar").
Verificações: `em(id, col)`, `todosEm({id: col, ...})`, `limiteAte(col, n)` (tem limite e é ≤ n), `semLimite(col)`, `vazaoMin(x)` (entregues/dias simulados), `leadMax(x)` (lead time médio dos entregues, em dias), `cicloMax(x)` (tempo de ciclo médio), `idadeMax(x)`, `wipMax(x)` (máximo de cartões em andamento num dia), `diasMin(n)` (simulou pelo menos n dias), `entreguesMin(n)`, `decidiu(id, v)`, `viuImpacto(id)`, `decidiuDepoisDeVer(id)`, `marcado(id, k, v)`.

## 2. `eap`: estrutura analítica do projeto e estimativas
Cenário: `{raiz: {id, nome}, pecas: [{id, nome, tipo: "entrega"|"pacote"|"atividade"|"fora", pai_certo?}], nos?: [{id, pai}], estimar?: [ids], dados?: {id: {o, m, p}}, reservas?: true}`
Ações: `colocar{id, pai}`, `tirar{id}`, `estimar{id, o, m, p}`, `reserva{tipo: "contingencia"|"gerencial", v}`.
Calcula: PERT `(o+4m+p)/6`, desvio `(p-o)/6`, total dos pacotes estimados, desvio total `sqrt(soma das variâncias)`.
Verificações: `pai(id, pai)`, `fora(id)` (não está na árvore), `arvoreCerta()` (toda peça com `pai_certo` está nele e as sem `pai_certo` estão fora), `semTipo(tipo)` (nenhuma peça desse tipo na árvore), `estimou(id)`, `estimativa(id, {o?, m?, p?})`, `pertTotalEntre(a, b)`, `reservaEntre(tipo, a, b)`.

## 3. `rede`: cronograma em rede (método do caminho crítico)
Cenário: `{unidade: "dias", tarefas: [{id, nome, dur, marco?: true, comprimir?: {min, custoDia}}], deps: [{de, para, tipo: "TI"|"II"|"TT"|"IT", def: 0}], deps_certas?: [...], prazo, multa_dia?, indireto_dia?, orcamento?, custo_base?, opcoes?: [{id, nome: L, efeito: {dur?: {id: novaDur}, deps?: [...], tira?: [ids]}, custo, risco?: L, escopo?: true}], eventos?: [{id, texto: L, dur: {id: novaDur}}], mudancas_registro?: [{id, texto: L, certo: bool}]}`
- TI = término-início, II = início-início, TT = término-término, IT = início-término; `def` = defasagem em dias (negativa = antecipação).
- Ida e volta calculadas a cada ação (a volta parte do fim cedo do projeto): início/fim cedo e tarde, folga total e livre (respeitando o tipo de dependência) de cada tarefa, fim do projeto, tarefas críticas = folga total mínima. Custo total = custo_base + compressões + opções + (multa_dia + indireto_dia) × dias além do prazo (indireto também por dia de duração se informado).
Ações: `ligar{de, para, tipo, def}`, `desligar{de, para}`, `comprimir{id, dias}` (reduz a duração até `comprimir.min`, custo `custoDia` por dia), `descomprimir{id}`, `paralelizar{de, para, def}` (troca a dependência TI por II com defasagem), `aplicarOpcao{id}`, `desfazerOpcao{id}`, `evento{id}`, `marcarCritica{id, v}`, `registrarMudanca{id}`.
Verificações: `ligado(de, para, tipo?)`, `depsCertas()`, `fimAte(n)`, `custoAte(v)`, `marcouCriticas()` (marcadas = críticas de verdade, nem mais nem menos), `opcao(id)`, `comprimiu(id)`, `comprimiuSoCriticas()` (cada compressão foi feita numa tarefa crítica no momento em que foi feita), `registrou(id)`, `registrouCerta()` (registrou ao menos uma e só as `certo`).

## 4. `recursos`: equipes e capacidade (gráfico de Gantt por pessoa)
Cenário: `{unidade: "dias", dias: N, prazo, foco?: 0.75, pessoas: [{id, nome, cap: horas/dia, habilidades: [..], ausente?: [dias]}], tarefas: [{id, nome, dur, horas_dia, hab, preds?: [ids], pessoa?, inicio?}]}`
- Cada tarefa ocupa `dur` dias seguidos a partir de `inicio`, pedindo `horas_dia` da pessoa por dia. Capacidade diária útil = cap × foco (fator de foco). Carga diária por pessoa = soma das horas das tarefas no dia; sobrecarga = carga > capacidade útil ou trabalho em dia ausente. Mostra a folga de cada tarefa (para suavizar dentro dela) e o fim.
Ações: `atribuir{tarefa, pessoa}`, `mover{tarefa, inicio}`, `soltar{tarefa}`.
Verificações: `semSobrecarga()`, `fimAte(n)`, `habilidadesOk()`, `atribuido(t, p)`, `predsOk()`, `todasAtribuidas()`, `maxTarefas(p, n)`, `utilizacaoAte(p, x)` (fração da capacidade usada até o fim).

## 5. `riscos`: registro e matriz de riscos
Cenário: `{escala: 5, zonas?: {alta: [[p,i],...], ...} (padrão abaixo), orcamento?, itens: [{id, texto, tipo_certo?: "risco"|"problema"|"oportunidade", prob?: 0-1, valor?: R$, p_certo?, i_certo?, respostas_ok?: [..], custos?: {resposta: R$}, efeito?: {resposta: {prob?, valor?}}}]}`
- Matriz p × i (1 a 5). Zona padrão: alta se p·i ≥ 15 OU i = 5 com p ≥ 2; média se p·i 6 a 14 OU i = 5 com p = 1; baixa no resto (impacto catastrófico nunca cai em baixa). `prob` 0-1 vira p por faixas: ≤0,1→1, ≤0,3→2, ≤0,5→3, ≤0,7→4, >0,7→5. VME = prob × valor: negativo para ameaça, positivo para oportunidade (com a resposta aplicada, usa `efeito`). Exposição total = soma dos VME residuais das ameaças + custo das respostas.
- Respostas: ameaça `evitar`, `mitigar`, `transferir`, `escalar`, `aceitar` (ativa ou passiva); oportunidade `explorar`, `melhorar`, `compartilhar`, `escalar`, `aceitar`; problema `resolver`.
Ações: `classificar{id, tipo}`, `avaliar{id, p, i}`, `responder{id, r}`, `dono{id, quem}`, `gatilho{id, v}`, `reserva{v}`.
Verificações: `classificouCerto()`, `avaliouCerto()` (p e i iguais a `p_certo`/`i_certo` com tolerância 1), `zona(id, z)`, `resposta(id, r)`, `respostasOk()` (todo item com `respostas_ok` respondido dentro dela), `dentroOrcamento()`, `reservaEntre(a, b)`, `todosComDono()`, `exposicaoAte(v)` (VME residual das ameaças + custo das respostas, em valor absoluto).

## 6. `processo`: mapa do processo e do fluxo de valor (BPMN simples)
Cenário: `{unidade: "min", piscinas?: [{id, nome}], raias: [{id, nome, piscina?}], etapas: [{id, nome, raia, tipo: "evento_inicio"|"evento_intermediario"|"evento_fim"|"tarefa"|"gateway_exclusivo"|"gateway_paralelo", ca?: 0-1 (% completo e preciso na saída), tipo_certo?: "valor"|"necessaria"|"desperdicio", tp, espera}], ordem: [ids], ordem_certa?: [ids], pode_remover?: [ids], pode_juntar?: [[a, b]], pode_paralelo?: [[a, b]], lote?: {n, max}}`
- Lead time = soma de (espera + tp) das etapas ativas; etapas em paralelo contam o maior dos dois ramos; com `lote` de n pedidos, a espera de formação do lote soma (n − 1) × intervalo entre pedidos (`lote.intervalo`, min) e o tempo de processo do lote vale tp × n para o último pedido. Estoque vira tempo pela Lei de Little (estoque ÷ demanda). %C&A acumulado = produto dos `ca`; retrabalho esperado aparece no painel. Tempo de processo = soma de tp. Eficiência do ciclo = tempo de processo de valor / lead time. Passagens = trocas de raia entre etapas seguidas.
Ações: `ordenar{ordem}`, `classificar{id, tipo}`, `remover{id}`, `restaurar{id}`, `juntar{a, b}`, `paralelo{a, b}`, `lote{n}`, `mudarRaia{id, raia}`.
Verificações: `ordemCerta()`, `classificouCerto()`, `leadAte(x)`, `eficienciaMin(x)` (0 a 1), `passagensAte(n)`, `removido(id)`, `presente(id)`, `loteAte(n)`, `caMin(x)`.

## 7. `controle`: gráfico de controle e Pareto
Cenário: `{unidade, tipo_grafico?: "i"|"u"|"p", pontos: [números], volumes?: [números] (para u/p: taxa = ponto/volume), rotulos?: [..], base?: [ini, fim], espec?: {lie?, lse?} (meta/especificação: desenhada à parte, nunca como limite), nao_negativo?: true, especiais?: [índices], pareto?: [{id, nome, n, custo?}], vitais?: [ids]}`
- Gráfico de valores individuais (XmR): AM = |xᵢ − xᵢ₋₁| (n−1 amplitudes); LSC/LIC = média ± 2,66 × AM média sobre a base escolhida, sem os pontos já marcados como causa especial; LIC truncado em 0 se `nao_negativo`; gráfico de amplitudes com LSC = 3,267 × AM média. Gráfico u/p: limites por ponto com o volume. Regras Western Electric: ponto fora dos limites; 8 seguidos do mesmo lado da média; 6 seguidos subindo ou descendo.
Ações: `base{ini, fim}`, `calcular{}`, `marcar{i, v}` (v=true marca o ponto como causa especial), `decidir{v}` (v = "investigar"|"nao_mexer"|"ajustar"), `ordenarPareto{ordem}`, `vital{id, v}`.
Verificações: `calculou()`, `baseEntre(ini, fim)`, `marcouCertas()` (marcados = `especiais`), `decidiu(v)`, `naoAjustou()`, `paretoOrdenado()`, `vitaisCertos()`.

## 8. `linha`: fluxo com gargalo (teoria das restrições)
Cenário: `{unidade: "itens/h", demanda, horas, estacoes: [{id, nome, cap, paradas?: 0-1, melhorias?: [{id, nome: L, ganho, custo}]}], orcamento?, ritmo?, pulmao?, semente?}`
- Capacidade efetiva = cap × (1 − paradas). Vazão = mínimo entre demanda, ritmo de liberação (se houver) e a menor capacidade efetiva. Se a demanda é menor que todas as capacidades, a restrição é o MERCADO (resposta "mercado" em `marcarGargalo`). Estoque antes do gargalo cresce (liberação − cap do gargalo) × horas quando a liberação passa dela: o painel diz "fora de regime: estoque crescendo" e mostra a espera do último item (estoque ÷ vazão), sem chamar de média. `simular` roda hora a hora com paradas aleatórias determinísticas (semente) nas estações com `paradas`: o pulmão antes do gargalo absorve as paradas de quem vem antes; sem pulmão, o gargalo fica parado e perde vazão.
Ações: `marcarGargalo{id}`, `melhorar{id, m}` (aplica a melhoria `m` da estação), `desfazer{id, m}`, `ritmo{v}` (tambor: ritmo de liberação), `pulmao{n}` (horas de pulmão antes do gargalo), `simular{}`.
Verificações: `marcouGargalo()` (marcou a de menor capacidade efetiva atual, ou "mercado" quando a demanda é a restrição), `vazaoMin(x)`, `custoAte(v)`, `estoqueAte(n)`, `ritmoNoGargalo()` (ritmo ≈ cap do gargalo, ±10%), `melhorou(id)`, `naoMelhorou(id)`, `simulou()`.

## 9. `fila`: fila de atendimento (M/M/c)
Cenário: `{unidade: "min", chegadas_h, atendimento_min, atendentes, alvo_min?, filas?, custo_atendente_h?, orcamento_h?, max_atendentes?, melhorias?: [{id, nome: L, atendimento_min?, chegadas_h?, custo?}]}`
- μ = 60/atendimento_min por atendente (por hora); utilização ρ = λ/(c·μ); espera média na fila Wq por Erlang C (convertida para minutos); nível de serviço = % atendidos em até `alvo_min` (P(Wq ≤ t) = 1 − C·e^(−(cμ−λ)t)); tempo no sistema W = Wq + 1/μ; Lq = λ·Wq e L = λ·W (Little). ρ ≥ 1 = indefinido: fila cresce sem parar (mostrar "instável", nunca um número). O painel avisa as suposições: chegadas aleatórias (Poisson), atendimento exponencial, ninguém desiste. Opção `filas: "unica"|"separadas"` compara fila única para c atendentes x c filas M/M/1 com λ/c cada.
Ações: `atendentes{n}`, `aplicar{m}`, `desfazer{m}`, `simular{}`.
Verificações: `estavel()`, `nivelServicoMin(x)` (0 a 1), `utilizacaoAte(x)`, `utilizacaoMin(x)`, `esperaAte(min)`, `custoAte(v)`, `aplicou(m)`, `simulou()`.

## 10. `painel`: valor agregado e indicadores
Cenário: `{modo: "evm"|"indicadores", vp?, va?, cr?, ont?, formula_ent?: "idc"|"atipico"|"idc_idp", campos?: ["vc", "vpr", "idc", "idp", "ent", "ept", "vnt", "idpt"], indicadores?: [{id, nome: L, tipo_certo?: "antecedente"|"consequente"|"vaidade", antes?, depois?, unidade?, melhor?: "menor"|"maior"}], escolher?: n}`
- EVM: VC = VA − CR; VPR = VA − VP; IDC = VA/CR; IDP = VA/VP; ENT conforme `formula_ent` (ONT/IDC; CR + (ONT − VA); CR + (ONT − VA)/(IDC×IDP)); EPT = ENT − CR; VNT = ONT − ENT; IDPT = (ONT − VA)/(ONT − CR) (siglas PT do PMBOK; EN: CV, SV, CPI, SPI, BAC, EAC, ETC, VAC, TCPI). Curva S (VP, VA, CR por período) se o cenário trouxer `periodos: [{vp, va, cr}]`.
Ações: `preencher{campo, v}`, `classificar{id, tipo}`, `escolher{id, v}`.
Verificações: `campoCerto(campo)` (±2%), `todosCertos()`, `classificouCerto()`, `escolheuCertos()` (escolheu exatamente `escolher` indicadores, nenhum de vaidade), `melhorou(id)`.

## Opções do laboratório (`**opcoes` em `lab(...)`)
`permite=[ações]` limita os botões mostrados; `mostrar=[...]` liga painéis extras (ex.: "folgas", "custos", "vme", "little"); `ajuda=L(...)` texto curto ao lado do aparelho.

## Notas do motor (o que o motor acrescentou; nada acima foi renomeado nem removido)
- Posições de pontos no `controle` (`base`, `marcar{i}`, `especiais`) contam a partir de 1, como aparecem no gráfico (semana 1, semana 2…).
- `processo`: em `juntar` e `paralelo` a primeira etapa vai em `x` (o campo `a` já é o nome da ação): `{"a": "juntar", "x": "e3", "b": "e4"}`; `de` ou `id` também valem.
  Cenário pode ter `demanda` (pedidos por minuto) e etapas com `estoque`: a espera vira estoque ÷ demanda (Little). `lote` aceita `intervalo` (min entre pedidos) e `etapas` (ids processados em lote; sem isso, todas as tarefas).
- `rede`: `indireto_por_duracao: true` cobra o indireto por dia de duração do projeto (sem isso, só por dia além do prazo, junto com a multa). A compressão máxima é `dur − comprimir.min` do cenário (vale mesmo depois de um `evento` mudar a duração).
- `quadro`: cenário pode ter `marcas: [{k, v, nome: L}]` (botões de `marcar` no cartão pego); no Kanban o padrão é a classe "expresso", que passa na frente na fila e no trabalho.
- `riscos`: cenário pode ter `donos: [nomes]` (vira lista de escolha em `dono`). O custo de todas as respostas (também das oportunidades) entra na exposição.
- `controle`: `por` (multiplica a taxa para mostrar, ex.: 1000 = por mil) e `pareto_por: "custo"` (Pareto pelo custo × quantidade).
- `linha`: melhoria pode ter `paradas` (nova fração de paradas) além de `ganho`.
- `fila`: ação acrescentada `filas{v}` (v = "unica"|"separadas"); `horas` e `semente` controlam o dia simulado; `custo` das melhorias é por hora, como o do atendente.
- `painel`: `periodos` são valores ACUMULADOS (curva S), com `rot` opcional; sem `vp/va/cr` no topo, valem os do último período que tem `va`. `melhorou(id)` usa o valor preenchido com `preencher{campo: id}` se houver, senão `depois`.
- Opção `mostrar`: `folgas` e `criticas` (rede), `custos` (rede), `vme` (riscos), `little` (quadro), `regras` (controle: lista os sinais das regras). Quando uma meta usa a verificação que precisa do painel (ex.: `custoAte`, `exposicaoAte`), ele aparece sozinho. Sem `permite`, botões que só servem a uma verificação aparecem quando alguma meta usa essa verificação.
- Página de prova: `python3 ferramentas/exemplos_lab.py --servir 8765` e `node ferramentas/capturas_lab.mjs`.
- `linha`: com a liberação acima do gargalo, o painel escreve "instável: o estoque cresce N por hora (X num turno de H h)" (mesmo vocabulário do `fila`, "instável: a fila cresce sem parar"); a regra do cálculo não mudou.
- `rede` (só desenho): além do Gantt, o aparelho mostra o diagrama de rede (atividade no nó: início/fim cedo e duração em cima, início/fim tarde e folga embaixo quando `folgas` está ligado; caminho crítico em ferrugem quando as críticas estão à vista). A ligação nova (`ligar`) se faz tocando nos cartões do diagrama (botões, também por Tab e Enter). O tipo da ligação aparece por extenso ("termina → inicia (TI)") com a chave das siglas.
- `processo` (só desenho): o mapa lê os gateways na ordem das etapas. Exclusivo: "sim" na seta que segue e ramo "não" de volta para a tarefa anterior. Paralelo: o primeiro abre e o seguinte junta; os ramos são as etapas lado a lado (as que estão em `paralelo`). Quando o desenho ainda tem erro (decisão sem tarefa antes, paralelo que abre ou junta um caminho só, paralelo sem par), o aparelho escreve "Mapa como está agora, ainda com erros de desenho" acima do mapa.
