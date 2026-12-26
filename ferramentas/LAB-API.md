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
- `kanban`: colunas em ordem do fluxo; a última é "Entregue". Cada cartão tem `dias` de trabalho; cada coluna de trabalho tem `capacidade` (cartões trabalhados por dia) e `limite` (WIP, opcional). `passarDia` avança um dia: cada coluna trabalha até `capacidade` cartões (1 dia de trabalho cada); cartão com trabalho zerado passa para a próxima coluna se ela tiver vaga (respeita `limite`); a primeira coluna puxa da fila (coluna "A fazer") só se houver vaga. Registra dia de entrada e de entrega de cada cartão.
- `mudancas`: pedidos de mudança mostrados como cartões com botão "Ver impacto" e decisão.

Ações: `mover{id, col}`, `limite{col, n}` (n=0 tira o limite), `passarDia{}`, `passarDias{n}`, `reiniciarSim{}`, `marcar{id, k, v}` (ex.: k="classe", v="expresso"), `verImpacto{id}`, `decidir{id, v}` (v = "aprovar"|"recusar"|"adiar").
Verificações: `em(id, col)`, `todosEm({id: col, ...})`, `limiteAte(col, n)` (tem limite e é ≤ n), `semLimite(col)`, `vazaoMin(x)` (entregues/dias simulados), `leadMax(x)` (lead time médio dos entregues, em dias), `wipMax(x)` (máximo de cartões em andamento num dia), `diasMin(n)` (simulou pelo menos n dias), `entreguesMin(n)`, `decidiu(id, v)`, `viuImpacto(id)`, `decidiuDepoisDeVer(id)`, `marcado(id, k, v)`.

## 2. `eap`: estrutura analítica do projeto e estimativas
Cenário: `{raiz: {id, nome}, pecas: [{id, nome, tipo: "entrega"|"pacote"|"atividade"|"fora", pai_certo?}], nos?: [{id, pai}], estimar?: [ids], dados?: {id: {o, m, p}}, reservas?: true}`
Ações: `colocar{id, pai}`, `tirar{id}`, `estimar{id, o, m, p}`, `reserva{tipo: "contingencia"|"gerencial", v}`.
Calcula: PERT `(o+4m+p)/6`, desvio `(p-o)/6`, total dos pacotes estimados, desvio total `sqrt(soma das variâncias)`.
Verificações: `pai(id, pai)`, `fora(id)` (não está na árvore), `arvoreCerta()` (toda peça com `pai_certo` está nele e as sem `pai_certo` estão fora), `semTipo(tipo)` (nenhuma peça desse tipo na árvore), `estimou(id)`, `estimativa(id, {o?, m?, p?})`, `pertTotalEntre(a, b)`, `reservaEntre(tipo, a, b)`.

## 3. `rede`: cronograma em rede (método do caminho crítico)
Cenário: `{unidade: "dias", tarefas: [{id, nome, dur, comprimir?: {min, custoDia}}], deps: [{de, para, tipo: "TI"|"II"|"TT", def: 0}], deps_certas?: [...], prazo, orcamento?, custo_base?, opcoes?: [{id, nome: L, efeito: {dur?: {id: novaDur}, deps?: [...], tira?: [ids]}, custo, risco?: L, escopo?: true}], eventos?: [{id, texto: L, dur: {id: novaDur}}], mudancas_registro?: [{id, texto: L, certo: bool}]}`
- TI = término-início, II = início-início, TT = término-término; `def` = defasagem em dias.
- Ida e volta calculadas a cada ação: início/fim cedo e tarde, folga total e livre de cada tarefa, fim do projeto, tarefas críticas (folga total 0).
Ações: `ligar{de, para, tipo, def}`, `desligar{de, para}`, `comprimir{id, dias}` (reduz a duração até `comprimir.min`, custo `custoDia` por dia), `descomprimir{id}`, `paralelizar{de, para, def}` (troca a dependência TI por II com defasagem), `aplicarOpcao{id}`, `desfazerOpcao{id}`, `evento{id}`, `marcarCritica{id, v}`, `registrarMudanca{id}`.
Verificações: `ligado(de, para, tipo?)`, `depsCertas()`, `fimAte(n)`, `custoAte(v)`, `marcouCriticas()` (marcadas = críticas de verdade, nem mais nem menos), `opcao(id)`, `comprimiu(id)`, `comprimiuSoCriticas()`, `registrou(id)`, `registrouCerta()` (registrou ao menos uma e só as `certo`).

## 4. `recursos`: equipes e capacidade (gráfico de Gantt por pessoa)
Cenário: `{unidade: "dias", dias: N, prazo, pessoas: [{id, nome, cap: horas/dia, habilidades: [..], ausente?: [dias]}], tarefas: [{id, nome, horas, hab, preds?: [ids], pessoa?, inicio?}]}`
- Cada tarefa ocupa a pessoa por `ceil(horas/cap)` dias úteis a partir de `inicio` (pula dias ausentes). Carga diária por pessoa; sobrecarga = duas tarefas no mesmo dia (ou horas > cap).
Ações: `atribuir{tarefa, pessoa}`, `mover{tarefa, inicio}`, `soltar{tarefa}`.
Verificações: `semSobrecarga()`, `fimAte(n)`, `habilidadesOk()`, `atribuido(t, p)`, `predsOk()`, `todasAtribuidas()`, `maxTarefas(p, n)`, `utilizacaoAte(p, x)` (fração da capacidade usada até o fim).

## 5. `riscos`: registro e matriz de riscos
Cenário: `{escala: 5, orcamento?, itens: [{id, texto, tipo_certo?: "risco"|"problema"|"oportunidade", prob?: 0-1, valor?: R$, p_certo?, i_certo?, respostas_ok?: [..], custos?: {resposta: R$}, efeito?: {resposta: {prob?, valor?}}}]}`
- Matriz p × i (1 a 5). Zona: alta se p·i ≥ 15, média se 6 a 14, baixa se ≤ 5. Valor monetário esperado (VME) = prob × valor (com a resposta aplicada, usa `efeito`).
- Respostas: ameaça `evitar`, `mitigar`, `transferir`, `aceitar` (ativa ou passiva); oportunidade `explorar`, `melhorar`, `compartilhar`, `aceitar`; problema `resolver`.
Ações: `classificar{id, tipo}`, `avaliar{id, p, i}`, `responder{id, r}`, `dono{id, quem}`, `gatilho{id, v}`, `reserva{v}`.
Verificações: `classificouCerto()`, `avaliouCerto()` (p e i iguais a `p_certo`/`i_certo` com tolerância 1), `zona(id, z)`, `resposta(id, r)`, `respostasOk()` (todo item com `respostas_ok` respondido dentro dela), `dentroOrcamento()`, `reservaEntre(a, b)`, `todosComDono()`, `vmeTotalAte(v)`.

## 6. `processo`: mapa do processo e do fluxo de valor (BPMN simples)
Cenário: `{unidade: "min", raias: [{id, nome}], etapas: [{id, nome, raia, tipo: "evento"|"tarefa"|"decisao", tipo_certo?: "valor"|"necessaria"|"desperdicio", tp, espera}], ordem: [ids], ordem_certa?: [ids], pode_remover?: [ids], pode_juntar?: [[a, b]], pode_paralelo?: [[a, b]], lote?: {n, max}}`
- Lead time = soma de (espera + tp) das etapas ativas; etapas em paralelo contam o maior dos dois ramos; `lote` multiplica a espera de lote. Tempo de processo = soma de tp. Eficiência do ciclo = tempo de processo de valor / lead time. Passagens = trocas de raia entre etapas seguidas.
Ações: `ordenar{ordem}`, `classificar{id, tipo}`, `remover{id}`, `restaurar{id}`, `juntar{a, b}`, `paralelo{a, b}`, `lote{n}`, `mudarRaia{id, raia}`.
Verificações: `ordemCerta()`, `classificouCerto()`, `leadAte(x)`, `eficienciaMin(x)` (0 a 1), `passagensAte(n)`, `removido(id)`, `presente(id)`, `loteAte(n)`.

## 7. `controle`: gráfico de controle e Pareto
Cenário: `{unidade, pontos: [números], rotulos?: [..], base?: [ini, fim], espec?: {lie?, lse?}, especiais?: [índices], pareto?: [{id, nome, n}], vitais?: [ids]}`
- Gráfico de valores individuais: média e limites por amplitude móvel (LSC/LIC = média ± 2,66 × AM média), calculados sobre a base escolhida. Sinais: ponto fora dos limites; 8 seguidos do mesmo lado da média; 6 seguidos subindo ou descendo.
Ações: `base{ini, fim}`, `calcular{}`, `marcar{i, v}` (v=true marca o ponto como causa especial), `decidir{v}` (v = "investigar"|"nao_mexer"|"ajustar"), `ordenarPareto{ordem}`, `vital{id, v}`.
Verificações: `calculou()`, `baseEntre(ini, fim)`, `marcouCertas()` (marcados = `especiais`), `decidiu(v)`, `naoAjustou()`, `paretoOrdenado()`, `vitaisCertos()`.

## 8. `linha`: fluxo com gargalo (teoria das restrições)
Cenário: `{unidade: "itens/h", demanda, horas, estacoes: [{id, nome, cap, melhorias?: [{id, nome: L, ganho, custo}]}], orcamento?, ritmo?, pulmao?}`
- Vazão = mínimo entre demanda, ritmo de liberação (se houver) e a menor capacidade. Estoque antes do gargalo cresce (liberação − cap do gargalo) × horas quando a liberação passa da capacidade dele. Lead time pela Lei de Little (estoque ÷ vazão).
Ações: `marcarGargalo{id}`, `melhorar{id, m}` (aplica a melhoria `m` da estação), `desfazer{id, m}`, `ritmo{v}` (tambor: ritmo de liberação), `pulmao{n}` (horas de pulmão antes do gargalo), `simular{}`.
Verificações: `marcouGargalo()` (marcou a de menor capacidade atual), `vazaoMin(x)`, `custoAte(v)`, `estoqueAte(n)`, `ritmoNoGargalo()` (ritmo ≈ cap do gargalo, ±10%), `melhorou(id)`, `naoMelhorou(id)`, `simulou()`.

## 9. `fila`: fila de atendimento (M/M/c)
Cenário: `{unidade: "min", chegadas_h, atendimento_min, atendentes, custo_atendente_h?, orcamento_h?, max_atendentes?, melhorias?: [{id, nome: L, atendimento_min?, chegadas_h?, custo?}]}`
- μ = 60/atendimento_min por atendente; utilização ρ = λ/(c·μ); espera média na fila Wq por Erlang C; tempo no sistema W = Wq + 1/μ; Lq = λ·Wq e L = λ·W (Little). ρ ≥ 1 = fila cresce sem parar (mostrar "instável").
Ações: `atendentes{n}`, `aplicar{m}`, `desfazer{m}`, `simular{}`.
Verificações: `estavel()`, `utilizacaoAte(x)`, `utilizacaoMin(x)`, `esperaAte(min)`, `custoAte(v)`, `aplicou(m)`, `simulou()`.

## 10. `painel`: valor agregado e indicadores
Cenário: `{modo: "evm"|"indicadores", vp?, va?, cr?, onc?, campos?: ["cv", "sv", "idc", "idp", "ent", "epc", "vnt"], indicadores?: [{id, nome: L, tipo_certo?: "antecedente"|"consequente"|"vaidade", antes?, depois?, unidade?, melhor?: "menor"|"maior"}], escolher?: n}`
- EVM: VC = VA − CR; VPr = VA − VP; IDC = VA/CR; IDP = VA/VP; ENT = ONC/IDC; EPC = ENT − CR; VNT = ONC − ENT (siglas em PT do PMBOK; EN: CV, SV, CPI, SPI, EAC, ETC, VAC).
Ações: `preencher{campo, v}`, `classificar{id, tipo}`, `escolher{id, v}`.
Verificações: `campoCerto(campo)` (±2%), `todosCertos()`, `classificouCerto()`, `escolheuCertos()` (escolheu exatamente `escolher` indicadores, nenhum de vaidade), `melhorou(id)`.

## Opções do laboratório (`**opcoes` em `lab(...)`)
`permite=[ações]` limita os botões mostrados; `mostrar=[...]` liga painéis extras (ex.: "folgas", "custos", "vme", "little"); `ajuda=L(...)` texto curto ao lado do aparelho.
