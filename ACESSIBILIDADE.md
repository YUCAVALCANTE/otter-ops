# Acessibilidade · Otter.ops

Meta: WCAG 2.2 nível AA, no jogo, nas aulas, na ementa e na página 404. O público é quem está começando em gestão de projetos e processos, muitas vezes pelo celular: letra grande, alvos grandes, nenhuma pressa e os números de cada gráfico também em tabela fazem parte do desenho, não são um modo à parte.

Este documento conta como a acessibilidade foi conferida e o que ainda falta. **Não é uma declaração de conformidade.**

## Como foi feita

Auditoria de 26/12/2026, na branch `jogo-completo`.

- **Teste automático** (`testes/acessibilidade.mjs`, roda no CI em todo pull request): axe-core 4 com as regras WCAG 2.0, 2.1 e 2.2 (A e AA) e as boas práticas, em três tamanhos: computador (1280 × 900), iPhone 13 emulado e 320 px de largura.
  - Em português com "reduzir movimento" e em inglês com animação, em cada tamanho: início com a carta do porto, ajustes, tela de mundo, caderno, selos, certificado, revisão, "Já sei um pouco", projeto final (abertura e primeiro passo, que é um laboratório) e o projeto ainda fechado.
  - Em português, em cada tamanho: abertura de missão, ementa, índice das aulas, aulas dos mundos 1 e 10, página 404, cada tipo de pergunta (escolha, múltipla, classificar, ordenar e número) e **os dez aparelhos do laboratório** (quadro, estrutura analítica, rede/caminho crítico, equipes, riscos, processo/BPMN, controle/Pareto, linha/gargalo, fila M/M/c e painel/valor agregado), cada um em três estados: antes de responder, com o aviso de "Verificar" sem resposta e com o acerto. Também a tela de erro.
  - O teste falha se o conteúdo deixar de ter os dez aparelhos.
  - Resultado: **222 telas, zero problemas.**
- **Ementa** (`testes/ementa.mjs`): o mesmo axe em 12 combinações (computador, celular e 320 px; PT e EN; com e sem movimento), com a pergunta de exemplo jogada até o fim e nenhum arquivo faltando. Resultado: zero problemas.
- **Jogo inteiro** (`testes/jogo.mjs`): joga as 36 missões e o projeto final pela interface e confere, no celular, que não há rolagem lateral; confere o botão "‹ Code Fauna" no topo e o link de privacidade no rodapé.

## O que o teste automático confere

- Todas as regras do axe dos níveis A e AA (contraste, nomes acessíveis, rótulos de formulário, ordem dos títulos, regiões, `lang`, ARIA válido, alvos de toque do WCAG 2.2 e as demais) e as boas práticas (um `<h1>`, marcos, títulos em ordem).
- Rolagem lateral: nenhuma tela pode ser mais larga que a janela, inclusive em 320 px.
- Alvos de toque de pelo menos 24 × 24 px em todo botão, link, campo e ficha visível (o mínimo do CI; a meta de projeto no celular é 44 px).
- Que as telas abrem no modo "reduzir movimento" sem erro.

## O que foi conferido à mão

- **Teclado nos dez aparelhos**, no computador: em cada aparelho, o Tab percorre os controles na ordem visual (30 a 66 paradas por aparelho) e o Enter aciona a ação (pegar e levar cartão no quadro, colocar peça na EAP, desligar ligação na rede, atribuir tarefa nas equipes, classificar risco, juntar ou pôr em paralelo no processo, calcular limites no controle, aplicar melhoria na linha, mudar atendentes na fila, preencher e conferir no painel). Todas as paradas têm contorno de foco visível, **menos os botões "Conferir" do painel** (veja abaixo).
- **Reduzir movimento**: com a preferência do sistema ligada, a página recebe a classe `sem-movimento` e nenhuma animação fica rodando na capa; o ajuste "Animações" também desliga o movimento sem depender do sistema. As capturas da auditoria de UI/UX foram tiradas com e sem a preferência.
- **Cor nunca como único sinal**: metas do laboratório têm caixa marcada e texto escondido para leitor de tela ("feito", "cuidado cumprido", "cuidado quebrado"); retornos de erro e acerto têm título em texto. Exceção encontrada: o item errado na pergunta de classificar (veja abaixo).
- **Gráficos**: os gráficos dos aparelhos (Gantt, controle, Pareto, linha, fila, curva S) trazem "Ver os números em tabela".
- **Falas** da Otter, da Mestra Iara e do laboratório ficam em `role="status"`: o leitor de tela ouve mesmo quando, no celular, o balão está recolhido na cabeça da Otter.
- Capturas reais de todos os fluxos no computador (1280 × 900) e no celular (390 × 844), em PT e EN: veja `AUDITORIA-UIUX.md`.

## O que o jogo faz

- **Tudo pelo teclado**, inclusive os aparelhos simulados; diálogos (ajustes, sair da missão) abrem com o foco dentro, fecham com Esc e devolvem o foco ao botão que os abriu.
- **Ajustes guardados no navegador**: texto maior, contraste alto, animações (segue o "reduzir movimento" do sistema), sons e métricas anônimas.
- **Sem limite de tempo**, sem ranking e sem perder nada por ficar dias sem jogar. "Começar de novo" zera o aparelho quantas vezes a pessoa quiser.
- **Linguagem simples**: cada termo técnico explicado na hora ("Palavras do caso"), dicas em degraus e a explicação de cada alternativa.
- **Fontes legíveis e locais**: Atkinson Hyperlegible no texto, Fraunces nos títulos e Courier Prime nos cabeçalhos das fichas e no código.
- **Aulas sem JavaScript** (`aulas/`): o conteúdo de cada mundo em HTML puro, para quem usa leitor de tela, navegador antigo ou internet fraca.
- Imagens decorativas com `alt=""`; a carta do porto tem cada lugar com nome, parte e situação em texto.

## Problemas conhecidos (abertos)

- **Foco invisível nos botões "Conferir" do painel** (valor agregado, mundo 12 e projeto final): a regra `.pn-planilha .lab-btn` em `css/lab.css` repõe um contorno de 1 px e anula o contorno de foco de 3 px. Critério 2.4.7 (Foco visível).
- **Pergunta de classificar**: o item na gaveta errada é marcado só com borda e fundo avermelhados, sem símbolo nem texto junto do item (o texto do retorno diz "marcados em vermelho"). Critério 1.4.1 (Uso de cor).

Os dois estão descritos em `AUDITORIA-UIUX.md`, na seção "Para corrigir antes do PR".

## O que ainda falta

Os testes automáticos e a conferência à mão pegam boa parte dos problemas, mas não todos. Antes de declarar conformidade, o jogo precisa ser testado:

- com **leitores de tela de verdade** (NVDA e JAWS no Windows, VoiceOver no Mac e no iPhone, TalkBack no Android), principalmente nos aparelhos do laboratório, que têm muitos controles por tela;
- por **pessoas do público**, inclusive com baixa visão, pouca prática com computador e quem usa só o teclado;
- em **celulares reais** (a auditoria usou emulação do iPhone 13 e de 390 px), com zoom de 200% e com o tamanho de letra do sistema aumentado.

Encontrou uma barreira? Abra uma issue contando o aparelho, o navegador e a tela.
