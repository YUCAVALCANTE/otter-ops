# Como contribuir

1. Abra uma issue contando o que quer mudar (erro de conceito ou de conta, tradução, acessibilidade, ideia de missão ou de aparelho do laboratório).
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`, dizendo o que muda e como testar.
3. Missões ficam em `ferramentas/ato1.py` … `ato4.py` e o projeto final em `ferramentas/projeto_final.py`. Os laboratórios seguem o contrato de `ferramentas/LAB-API.md` (cenário, ações e verificações de cada um dos dez aparelhos). Depois de editar, rode:

   ```sh
   python3 ferramentas/gerar_conteudo.py
   python3 ferramentas/conferir_respostas.py
   node testes/laboratorio.mjs
   python3 ferramentas/gerar_pagina.py
   python3 ferramentas/gerar_aulas.py
   ```

   Mudou a ementa (`conteudo/site.json`)? Rode `python3 scripts/gerar.py`. Mudou um selo? Rode `python3 ferramentas/gerar_selos.py`. Nunca edite `conteudo/jogo.json`, `index.html`, `aulas/`, `ementa/index.html` ou `img/selos/` à mão.
4. Rode os testes do README com a página servida localmente (`jogo.mjs`, `conta.mjs`, `acessibilidade.mjs` e `ementa.mjs`). O check `conteudo` do CI precisa passar.

## Regras de conteúdo

- Todo texto em português e inglês, com os mesmos nomes nos dois (a Prefeitura é "City Hall", a Capitania é "Harbour Office", a Mestra Iara é "Captain Iara").
- Casos realistas e fictícios: o porto de Luma, a reforma do Cais 3 e o balcão de cargas e passageiros. Nenhuma empresa, pessoa, marca, banco ou órgão real.
- Terminologia das referências usadas no jogo: PMBOK em português, Guia do Scrum 2020, Kanban Guide, BPMN 2.0. Números didáticos e redondos, refeitos num script antes de entrar (`ferramentas/REVISAO-CONTEUDO.md` mostra como a revisão foi feita).
- Cada exercício com duas dicas, explicação de cada alternativa e uma regra curta para o caderno. A última missão de cada parte é desafio: sem dica forte e pedindo para explicar uma limitação.
- Laboratório: o cenário inicial não pode cumprir as metas, a solução escrita no conteúdo precisa cumprir todas (o `testes/laboratorio.mjs` confere) e as metas de cuidado ("não deixar acontecer") começam cumpridas.
- Cor nunca como único sinal; linguagem simples, termo técnico explicado na hora em que aparece ("Palavras do caso"); nada de pressa, ranking ou punição.

O currículo segue o [GDD do Otter.ops](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/otter-ops.md) no hub da Code Fauna: mudanças de currículo começam lá.

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.
