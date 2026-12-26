# Revisão de conteúdo

Escopo: conceitos, fórmulas, números (refeitos em script), terminologia (PMBOK em português, Guia do Scrum 2020, Kanban Guide, BPMN 2.0), inglês, alternativas, dicas, coerência entre missões, travessão, menções a IA e marcas reais em `ato1.py`, `ato2.py`, `ato3.py`, `ato4.py` e `projeto_final.py`.

Contas conferidas sem erro: payback, flecha, aumento de escopo, EAP, PERT e desvio padrão, reservas e curva S, redes e folgas (m03a a m03c), compressão e paralelismo, nivelamento (m04a e m04b), canais de comunicação, VME e árvore de decisão, exposição a riscos, velocidade, Little, Monte Carlo, eficiência do ciclo e %C&A (m07 e projeto final), takt e lote, XmR com e sem o dia 14 (42,4 / 67,6 e 40,6 / 5,8 / 25,3 a 56,0), gráfico p (11,7% e 14,2%; dia 11 em 15,6%), gráfico u (14,7 e 15,5), Cpk e Cp, Pareto, Erlang C (4 atendentes: 3,9 min e 71%; 5: 96%; pico de 56/h: 12,8 min; aplicativo: 1,5 min e 90%; totem: 93%; M/M/3: 7 min), Kingman 2,25, valor agregado e cronograma agregado (m12a), retorno de 13 meses (m12c), caminho crítico de 32 dias e compressão de R$ 3.000, exposição de R$ 38.600 para R$ 20.900 (projeto final).

Não havia travessão, nem menção a IA, no texto que o aluno vê.

## Correções

1. **m01c, laboratório (impacto do guarda-corpo) e pergunta de revisão (porquê da opção errada)**
   - Estava: "Cabe na verba de imprevistos já aprovada" e "A verba de imprevistos existe justamente para isso". Em inglês: "contingency money".
   - Ficou: "O patrocinador já indicou que cobre o valor com a reserva gerencial" e "Mudança aprovada se paga com a reserva gerencial ou com orçamento novo, liberados pelo patrocinador e registrados na linha de base". O inglês foi ajustado igual.
   - Por quê: a contingência serve a riscos identificados. Uma mudança de escopo aprovada é paga pela reserva gerencial ou por aumento de orçamento, com aprovação do patrocinador, e atualiza a linha de base dos custos. O texto antigo ensinava o contrário do que a m04 ensina.

2. **m02b, ideia (estimativa paramétrica)**
   - Estava: "1,5 dia por estaca × 24 estacas".
   - Ficou: "meio dia por estaca × 24 estacas = 12 dias".
   - Por quê: 1,5 × 24 dá 36 dias, o que contradiz os 15 dias de cravação da mesma missão e o item "cravamos 2 por dia: 12 dias".

3. **m05a, ideia (riscos emergentes)**
   - Estava: "ninguém consegue listá-los; protegem a reserva gerencial e a capacidade de reagir".
   - Ficou: "contra eles valem a reserva gerencial e a capacidade de reagir (resiliência)".
   - Por quê: o sentido estava invertido. São a reserva e a resiliência que protegem contra os riscos emergentes. O inglês já estava certo e foi só reescrito para soar mais natural.

4. **m06a, transferência (ONG de doações)**
   - Estava: meta "doação por Pix funcionando" / "Pix donations working".
   - Ficou: "doação pelo celular funcionando" / "mobile donations working".
   - Por quê: marca real.

5. **m11c, pergunta (pedido no meio da Sprint)**
   - Estava: "tela de pagamento por Pix" / "Pix payment screen".
   - Ficou: "tela de pagamento instantâneo pelo celular" / "instant mobile payment screen".
   - Por quê: marca real.

6. **ato2, ato4 e projeto final, textos em inglês**
   - Estava: "Mestra Iara" em 18 trechos do ato 4, 8 do projeto final e 3 do ato 2 (inclusive o cartão "Mestra Iara, harbour master").
   - Ficou: "Captain Iara".
   - Por quê: o ato 1, o ato 3 e a interface (`i18n.js`) chamam a personagem de "Captain Iara" em inglês.

7. **ato2 e ato3, textos em inglês (Prefeitura)**
   - Estava: "City Council" (15 vezes) e "the Council".
   - Ficou: "City Hall".
   - Por quê: o ato 1, o ato 4 e o projeto final usam "City Hall". "City Council" é a Câmara, outro órgão. Junto com isso, "the City Hall" virou "City Hall", sem artigo, como no resto do jogo.

8. **ato2, textos em inglês (Capitania)**
   - Estava: "Harbour Authority" (5 vezes).
   - Ficou: "Harbour Office".
   - Por quê: o ato 1 usa "Harbour Office" 12 vezes.

9. **m09c, abertura em inglês**
   - Estava: "Quayside Traders' Association" e "The Council's target".
   - Ficou: "Pier Traders' Association" e "City Hall's target".
   - Por quê: são os nomes usados no resto do jogo.

10. **m09b, ideia (regras de sinal)**
    - Estava: "(Western Electric, simplificadas)".
    - Ficou: "(simplificadas das regras de Western Electric e de Nelson)". O inglês foi ajustado igual.
    - Por quê: "6 seguidos subindo ou descendo" é regra de Nelson, não de Western Electric.

11. **m09a, classificação (voz do processo)**
    - Estava: "Limite superior de 56 min, calculado dos últimos 20 dias".
    - Ficou: "calculado dos dados dos 20 dias, sem o dia 14". O inglês foi ajustado igual.
    - Por quê: com os 20 dias, o limite superior dá 67,6. Os 56 saem dos 19 dias sem a causa especial, como diz o próprio laboratório.

12. **m07b, explicação do laboratório**
    - Estava: "Tirar a conferência daria números ainda mais bonitos (172 min e 8,7%)".
    - Ficou: "Tirar a conferência no lugar da redigitação daria...". O inglês foi ajustado igual.
    - Por quê: os 172 min e 8,7% valem para tirar a conferência em vez da redigitação, não além dela. A frase antiga dava a entender outra conta.

13. **m10c, ideia (Kingman)**
    - Estava: "Pela aproximação de Kingman, espera na fila ≈ V × U × T".
    - Ficou: "Pela aproximação de Kingman (feita para um atendente; com vários, vale como tendência)...". O inglês foi ajustado igual.
    - Por quê: a fórmula é para um servidor. A missão a aplica a um salão com 4 atendentes.

14. **m12c, explicação do laboratório**
    - Estava: "três semanas de salão não provam nada sobre seis meses".
    - Ficou: "as primeiras semanas de salão não provam nada sobre seis meses". O inglês foi ajustado igual.
    - Por quê: a mesma missão fala em "primeira semana" do salão, no dia da inauguração. "Três semanas" não aparece em outro lugar.

15. **Projeto final, explicação do laboratório de cronograma**
    - Estava: "a obra (D) ... tem 5 dias de folga".
    - Ficou: "tem folga (7 dias antes da compressão, 5 depois)". O inglês foi ajustado igual.
    - Por quê: com C → E ligado e sem compressão, a folga de D é 7 dias. Ela só cai para 5 depois de comprimir o treino. Quem confere no aparelho via 7 e achava que o texto estava errado.

## Pontos que ficaram para decisão

- **m12b e m12c, ordem no tempo**: a m12b se passa "três meses depois da inauguração", e a m12c, que vem depois dela, se passa no dia da inauguração. Para corrigir, é preciso reescrever uma das aberturas, o que mexe na narrativa. Não alterei.
- **Patrocinador**: na m01c, a Prefeitura é a patrocinadora. Em outras missões, as decisões de patrocinador são levadas à Mestra Iara. Não achei contradição explícita, mas vale uma frase que diga que a Iara representa a Prefeitura no projeto.
- **Afirmações datadas**: não há números do PMBOK 7 ou 8 no texto do aluno. A menção ao "Kanban Guide, 2020" (três práticas, quatro medidas) deve ser conferida na revisão periódica, caso saia uma versão nova do guia.
