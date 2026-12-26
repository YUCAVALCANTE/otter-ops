# Como contribuir

1. Abra uma issue contando o que quer mudar (erro de conteúdo, tradução, acessibilidade, ideia de missão ou de aparelho).
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`, dizendo o que muda e como testar.
3. Missões ficam em `ferramentas/ato1.py` … `ato4.py` e o projeto final em `ferramentas/projeto_final.py`. Depois de editar, rode:

   ```sh
   python3 ferramentas/gerar_conteudo.py
   python3 ferramentas/conferir_respostas.py
   node testes/laboratorio.mjs
   python3 ferramentas/gerar_pagina.py
   python3 ferramentas/gerar_aulas.py
   ```

   Mudou a ementa (`conteudo/site.json`)? Rode `python3 scripts/gerar.py`. Nunca edite `conteudo/jogo.json`, `index.html`, `aulas/` ou `ementa/index.html` à mão.
4. Rode os testes do README com a página servida localmente (`jogo.mjs`, `conta.mjs`, `acessibilidade.mjs` e `ementa.mjs`). O check `conteudo` do CI precisa passar.

## Regras de conteúdo

- Todo texto em português e inglês.
- Casos realistas e fictícios: a vila de Igará e seus moradores. Nenhuma empresa, pessoa, banco ou órgão real; endereços de site e de e-mail sempre em domínios inventados.
- Cada exercício com duas dicas, explicação de cada alternativa e uma regra curta para o caderno.
- Laboratório: o cenário inicial não pode cumprir as metas, a solução escrita no conteúdo precisa cumprir todas (o `testes/laboratorio.mjs` confere) e as metas de cuidado ("não deixar acontecer") começam cumpridas.
- Cor nunca como único sinal; linguagem simples, para quem nunca usou um computador; nada de pressa, ranking ou punição.
- Segurança digital com base em fontes oficiais (por exemplo, as recomendações do NIST para senhas e as regras do Pix e do MED do Banco Central).

O currículo segue o GDD do Otter.ops no hub da Code Fauna: mudanças de currículo começam lá.

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.
