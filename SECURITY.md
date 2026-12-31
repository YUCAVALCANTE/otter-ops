# Segurança

Encontrou uma falha? Não abra uma issue pública. Use **Security → Report a vulnerability** neste repositório no GitHub (aviso privado).

## O que o jogo faz para se proteger

- **Conta a partir da segunda missão.** Sem conta, o progresso fica só no navegador (localStorage, chave `otter-ops:v1`) e nada de login é carregado. Com conta (Google, GitHub ou Microsoft, pelo Supabase com PKCE), cada pessoa só lê e grava a própria linha em `progresso_ops` (RLS). Apagar a conta apaga tudo (`apagar_minha_conta`).
- **Certificado conferido no servidor**: o código `CF-OTR-…` é emitido por uma função do banco que lê o progresso salvo e exige as 36 missões e o projeto final (mínimo 37); o navegador não grava na tabela de certificados. Sem conta, o certificado sai sem código e diz que só o emitido pela conta é validável.
- **Métricas anônimas**: só eventos (missão aberta, etapa concluída), nunca o que a pessoa digita. Nada é enviado com o ajuste "Métricas anônimas" desligado, nem com Do Not Track ou Global Privacy Control ligados.
- **Aparelhos só simulados**: os dez aparelhos de gestão (quadro, EAP, rede, equipes, riscos, processo, controle, linha, fila e painel) são modelos em JavaScript dentro da página (`js/jogo/lab-modelos.js`). Nada do que se faz neles sai da página, e as contas são feitas pelo próprio motor, sem `eval` nem `new Function`.
- **Conteúdo fictício**: o porto, as pessoas e as instituições do jogo são inventados.
- **Content Security Policy** em todas as páginas: nenhum script ou estilo inline, tudo servido do próprio site; conexões só com o Supabase e o contador GoatCounter.
- **Biblioteca de login versionada** (`js/vendor/supabase.js`, supabase-js 2.119.2), conferida por SHA-256 no CI (`testes/conta.mjs`). Fontes locais.
- **CI só de leitura** (`permissions: contents: read`), checkout fixado por hash e sem credenciais persistidas; teste de segurança comum da Code Fauna (`seguranca.yml`, que chama `YUCAVALCANTE/code-fauna/.github/workflows/seguranca-comum.yml`): chave secreta no código, tabela sem RLS e página sem CSP barram o PR.
- **Branch main protegida** por ruleset (`docs/github/ruleset-otter-ops.json`): PR obrigatório, check `conteudo` verde, sem force push e sem exclusão.
