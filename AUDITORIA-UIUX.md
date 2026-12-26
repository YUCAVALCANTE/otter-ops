# Auditoria de UI/UX · Otter.ops

Auditoria de 26/12/2026, antes do PR do jogo completo (branch `jogo-completo`), feita sobre as telas de verdade, além do teste automático de acessibilidade (`ACESSIBILIDADE.md`).

O critério foi o de sempre na Code Fauna: quem nunca geriu um projeto entende o que fazer em cada tela, alcança os botões com o dedo, lê sem esforço e acha no aparelho simulado a mesma lógica da ferramenta que vai usar no trabalho.

## Como foi feita

- **Capturas reais com Playwright** (Chromium), servindo o repositório com `python3 -m http.server`, em 8 combinações: computador (1280 × 900) e celular (390 × 844, toque, emulado); português e inglês; com e sem "reduzir movimento".
- **Fluxos**, cada um num navegador limpo ou com progresso semeado:
  1. primeira visita (capa, "Começar a jornada", abertura da missão);
  2. errar e pedir dica (Verificar sem responder, erro com a dica da Otter, dica 2, "Ver o raciocínio", acerto);
  3. trocar idioma no meio da missão;
  4. sair pelo ✕ e voltar no dia seguinte (Continuar);
  5. apagar o progresso (ajustes, confirmação, capa depois);
  6. terminar um mundo (última etapa do mundo 1, regra para o caderno, tela "aceso no porto", carta do porto e tela do mundo);
  7. laboratório: os dez aparelhos, antes e depois de resolver (sem movimento: rede, processo e fila);
  8. projeto final (abertura, primeiro passo, uma decisão, parecer da Mestra Iara);
  9. certificado sem login (mais selos e caderno).
- **Medições** em cada captura: altura da página e rolagem lateral; posição do aparelho do laboratório em relação à barra de baixo; tamanho dos alvos de toque no celular; percurso do Tab e do Enter nos dez aparelhos; balão da Otter (altura visível × altura do texto).
- **Onde estão as capturas**: 362 imagens na pasta de arquivos do projeto, em `otter-ops/auditoria/`, com o nome `{pc|cel}-{pt|en}-{mov|reduz}_NN-fluxo.webp` (as terminadas em `-inteira` são a página inteira). Junto delas, `notas.txt` (medições de cada captura) e `capturar.mjs` (o script que as tirou).

## O que está bom

- **Sensação de app**: barra de botões fixa embaixo, sempre com o mesmo lugar e os mesmos nomes ("Começar a missão", "Verificar", "Seguir"); barra de progresso da missão com passo em texto; ✕ com confirmação ("O que você já fez fica salvo").
- **Continuar funciona**: sair no meio e voltar abre a missão no mesmo passo, inclusive depois de trocar o idioma (conferido nas 8 combinações).
- **Erro bem tratado**: "Verificar" sem resposta avisa o que falta; o primeiro erro já traz a dica da Otter junto do retorno; as dicas seguem em degraus até "Ver o raciocínio"; o retorno diz o que fazer ("Ajuste e verifique de novo, ou peça mais uma dica").
- **Fim de mundo com comemoração**: lugar aceso na cena, XP, a fala do Davi, a próxima missão com nome e o lugar aceso na carta do porto.
- **Laboratório**: lista "O que fazer" que marca ao vivo, aviso de metas de cuidado, "Começar de novo", números em tabela; os dez aparelhos são resolvidos pelo teclado.
- **Apagar progresso** pede dois cliques e volta a capa para a primeira visita.
- **Certificado sem login**: sai com o nome digitado e as 36 missões, explica que é a conclusão das atividades (não diploma) e oferece o código de validação como opcional, pela conta.
- **Sem rolagem lateral e sem erro de JavaScript** em nenhum dos fluxos e tamanhos; reduzir movimento desliga as animações.

## Problemas encontrados

Nenhum de gravidade alta. Seis de gravidade média e nove de gravidade baixa.

### Para corrigir antes do PR

Todos pedem mudança de CSS, JS ou conteúdo, por isso ficaram descritos aqui e não corrigidos nesta rodada.

1. **[Média] O aparelho do laboratório começa abaixo da primeira tela.** Em toda etapa de laboratório, antes do aparelho vêm a cena ilustrada do mundo, o título, as fichas "O que fazer" e "Palavras do caso" e o balão da Otter.
   - Celular 390 × 844: a barra de baixo começa em y = 786 e o topo do aparelho fica entre y = 704 (linha) e y = 887 (processo); em 8 dos 10 aparelhos nada do aparelho aparece sem rolar (quadro 825, EAP 795, rede 779, equipes 879, riscos 755, processo 887, controle 748, fila 809, painel 779).
   - 320 × 640: barra em y = 582, aparelho entre y = 753 e y = 953.
   - Computador 1280 × 900: barra em y = 837, aparelho entre y = 723 e y = 814, ou seja, só 23 a 114 px dele aparecem (a etiqueta com o nome).
   - Capturas: `cel-pt-mov_33-lab-rede`, `cel-en-mov_42-lab-processo`, `pc-pt-mov_13-lab-quadro-antes`.
   - Sugestão: na etapa de laboratório, encolher ou tirar a cena ilustrada (no celular, pelo menos) e levar o aparelho para logo depois do título, ou rolar até ele ao abrir a etapa.
2. **[Média] Foco invisível nos botões "Conferir" do painel** (valor agregado: mundo 12 e projeto final). Em `css/lab.css`, a regra `.pn-planilha .lab-btn { … outline: 1px solid var(--marinho); outline-offset: -5px; … }` vem depois de `.lab :focus-visible` e tem a mesma especificidade, então o botão focado fica igual aos outros (1 px por dentro). Captura: `extra_foco-conferir-painel` (o primeiro "Conferir" está com o foco). WCAG 2.4.7. Sugestão: `.pn-planilha .lab-btn:focus-visible { outline: 3px solid var(--marinho); outline-offset: 3px; }`.
3. **[Média] Pergunta de classificar: o item errado só aparece pela cor.** Depois de verificar, `js/jogo/exercicios.js` (linha 115) põe a classe `errado` no `fieldset.item-cl`, que em `css/jogo.css` (linhas 436 e 1160) só ganha borda e fundo avermelhados. Não há símbolo nem texto junto do item, e o retorno diz "marcados em vermelho". Quem não distingue o vermelho, ou usa leitor de tela, não sabe qual item errou. Em telas mais baixas o item errado ainda fica fora da tela, porque a página rola até o retorno. Captura: `pc-pt-mov_09-erro-com-dica-inteira` (primeiro item). WCAG 1.4.1. Sugestão: um ✕ e o texto "na gaveta errada" (visível ou escondido para leitor de tela) no item, como já fazem as fichas de escolha, e trocar "marcados em vermelho" por "marcados com ✕".
4. **[Média] "Ver o raciocínio" fica cortado no balão, no computador.** A última dica vai para o balão da Otter, que tem `max-height` de 198 px em 1280 × 900 (158 px em 1280 × 720) e `overflow: auto`; o texto da missão 1 tem 328 px. O texto para no meio de uma linha, sem barra, sombra ou aviso de que continua: a pessoa lê só 60% do raciocínio (48% em 720 px). Captura: `pc-pt-mov_11-dica-raciocinio`. No celular o balão abre inteiro (`extra_cel-dica-2-no-balao`). Sugestão: pôr o raciocínio no cartão do retorno, como a primeira dica, ou deixar o balão crescer até a barra de baixo com um sinal de que continua.
5. **[Média] Projeto final com botões de outro jogo: "Começar o dia" e "Refazer o dia"** ("Start the day" e "Redo the day"). O projeto é "O atendimento do porto, antes e depois" e não fala de um dia. Ficam em `js/jogo/projeto.js`, linhas 32 e 89. Capturas: `cel-pt-mov_57-projeto-abertura`, `cel-pt-mov_60-projeto-parecer`, `pc-en-mov_52-projeto-parecer`. Sugestão: "Começar o projeto" / "Start the project" e "Refazer o projeto" / "Redo the project" (o `testes/jogo.mjs` procura o botão por "Começar", então continua passando).
6. **[Média] Nomes dos mundos em português diferentes entre o jogo e a ementa/aulas.** O jogo usa `NOME_MUNDO` de `js/jogo/i18n.js`: Escopo, Planejar, Cronograma, Recursos, Riscos, Ágil, Processos, Lean, Qualidade, Restrições, Mudança, Entrega. A ementa e as aulas usam `nome_pt` de `conteudo/site.json`: Escopo, **Etapas**, **Prazos**, **Equipe**, Riscos, Ágil, **Processo**, **Espera**, Qualidade, **Gargalo**, Mudança, Entrega. A pessoa joga o "Mundo 02 · Planejar" e a aula do mesmo mundo se chama "Etapas". Sugestão: escolher uma lista e usar nos dois lugares (de preferência gerando o `i18n.js` a partir do `site.json`).

### Baixa (pode ficar para depois)

1. **Não dá para trocar o idioma dentro da missão**: no modo foco, o topo só tem "‹ Code Fauna", a barra de progresso e o ✕. O caminho é ✕ → "Sair para o mapa" → PT/EN → "Continuar", que volta ao mesmo passo no outro idioma (conferido em todas as combinações). Funciona, mas pede três toques e uma confirmação de saída. Capturas `*_idioma-trocado-no-meio`, `*_capa-idioma-trocado` e `*_missao-retomada-no-outro-idioma`.
2. **Falas com linhas curtas no celular**: na abertura da missão, a coluna do retrato deixa cerca de 25 a 30 caracteres por linha no texto da fala, e a fala da Otter vira uma coluna longa (`cel-pt-mov_04-missao-abertura`).
3. **"Começar de novo" quebra em duas linhas** na barra do laboratório no celular (390 px), ao lado de "Dica", "Verificar" e da cabeça da Otter.
4. **Arte com texto em português na versão em inglês**: "ARMAZÉM 3", "BAÍA DE LUMA", "ESCOPO · REFORMA DO CAIS 3", "entra / fica fora", "CRONOGRAMA · CAIS 3", "COMO É · ATENDIMENTO NO BALCÃO" (`pc-en-mov_01`, `pc-en-mov_23`, `pc-en-mov_31`). Fica com a rodada de arte.
5. **Metas cumpridas riscadas**: na lista "O que fazer", a meta feita ganha a caixa marcada e também um risco sobre o texto, que fica difícil de reler (`pc-pt-mov_33-lab-rede-resolvido`).
6. **Certificado**: "Imprimir ou salvar em PDF" fica no fim da página, depois dos selos (y ≈ 1450 no computador).
7. **"‹ Code Fauna" no celular** tem 31 × 40 px: passa no mínimo do CI (24 px), mas fica abaixo da meta de 44 px.
8. **Cabeçalho do parecer no celular**: "CAPITANIA DO PORTO DE LUMA · FICHA DE PARECER", em letra mono maiúscula, quebra em três linhas apertadas (`cel-pt-mov_60-projeto-parecer`).
9. **Dica do quadro diz "Toque num cartão"** também no computador ("Toque num cartão (ou Tab e Enter)"); o texto vem da ajuda padrão do quadro em `js/jogo/laboratorio.js` (linha 217) e de `ferramentas/ato1.py` (linha 118); escrito com "Clique", a troca automática para "Toque" no celular (`praToque`) já cuidaria dos dois casos (`pc-pt-mov_13-lab-quadro-antes`).

## Resultado

Fluxos completos sem travar nas 8 combinações de tamanho, idioma e movimento; nenhuma rolagem lateral; nenhum erro de JavaScript; o teste automático de acessibilidade continua com zero problemas em 222 telas. Ficam abertas as seis pendências médias da seção "Para corrigir antes do PR", que pedem mudança de código ou conteúdo.
