"""Gera o index.html do jogo: a casca que o JavaScript preenche, com texto estático para busca (a lista dos 12 mundos
e das 36 missões), JSON-LD de curso e CSP sem script inline. Uso: python3 ferramentas/gerar_pagina.py [--conferir]"""
import html, json, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo" / "jogo.json").read_text(encoding="utf-8"))
NOMES = ["Começar", "Arquivos", "Internet", "E-mail", "Documentos", "Planilhas", "Nuvem", "Senhas", "Serviços", "Golpes", "Checar", "IA"]
e = lambda s: html.escape(str(s), quote=False)
URL = "https://yucavalcante.com/otter-ops/"
DESC = ("Jogue o Otter.ops: curso de informática básica grátis, do zero, para quem nunca usou ou tem medo de errar: "
        "mouse e teclado, arquivos e pastas, internet e pesquisa, e-mail e anexo, PDF, planilha, nuvem, senhas, gov.br e Pix, golpes, checagem de notícias e IA, em aparelhos simulados. Sem instalar nada e sem conta.")
ld = {"@context": "https://schema.org", "@type": "Course", "name": "Otter.ops · Curso de informática básica grátis",
      "description": "Informática básica e vida digital segura do zero, jogando, em computador e celular simulados: mouse, toque e teclado, arquivos e pastas, navegador e pesquisa, e-mail e anexos, documentos e PDF, planilhas, nuvem e compartilhamento, senhas e verificação em duas etapas, serviços públicos digitais e Pix, golpes digitais, checagem de informação e uso responsável de IA. Gratuito, em português e inglês.",
      "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "url": URL, "image": URL + "img/og.jpg", "educationalLevel": "Iniciante",
      "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "PT14H"},
      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL", "category": "Free"},
      "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']} · {NOMES[m['numero'] - 1]}", "description": m["tema"]["pt"]} for m in C["mundos"]]}
lista = "\n".join(
    f'      <li><a href="aulas/{m["numero"]:02d}/">Mundo {m["numero"]} · {e(NOMES[m["numero"] - 1])} · {e(m["tema"]["pt"])}</a>: '
    + "; ".join(e(C["missoes"][i]["titulo"]["pt"]) for i in m["missoes"]) + "</li>" for m in C["mundos"])
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com; object-src 'none'; base-uri 'self'; form-action 'none'")
pagina = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>Curso de informática básica grátis, jogando · Otter.ops</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#f3efe4">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}">
<link rel="alternate" hreflang="en" href="{URL}?lang=en">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<meta property="og:type" content="website">
<meta property="og:title" content="Otter.ops · informática básica, jogando">
<meta property="og:description" content="Informática básica do zero, grátis e sem pressa: computador, celular, e-mail, gov.br, Pix e golpes, em aparelhos simulados, com a capivara Capybara.">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="fontes/fraunces-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fontes/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/jogo.css?v=16">
<link rel="stylesheet" href="css/lab.css?v=13">
<link rel="modulepreload" href="js/jogo/app.js">
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="carregando">
    <h1>Otter.ops: curso de informática básica grátis, jogando</h1>
    <p>Aprenda informática do zero na vila de Igará, com a capivara Capybara, o Seu Tonho (uma preguiça aposentada) e a Jaci (a tamanduá-bandeira bibliotecária). Doze mundos, 36 missões, um laboratório com computador, navegador, e-mail, planilha e celular de mentirinha, onde errar não custa nada, e um projeto final: um dia digital inteiro, do site oficial à conta protegida. Abrindo o telecentro…</p>
    <ol>
{lista}
    </ol>
    <noscript><p>O jogo precisa de JavaScript ligado. / The game needs JavaScript enabled. <a href="ementa/">Ver a ementa / See the syllabus</a> · <a href="aulas/">Ler as aulas / Read the lessons</a></p></noscript>
  </div>
</main>
<div id="anuncio" class="visualmente-oculto" aria-live="polite"></div>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''
arq = RAIZ / "index.html"
if "--conferir" in sys.argv:
    if not arq.exists() or arq.read_text(encoding="utf-8") != pagina:
        sys.exit("index.html desatualizado: rode python3 ferramentas/gerar_pagina.py")
    print("index.html em dia.")
else:
    arq.write_text(pagina, encoding="utf-8")
    print("index.html gerado.")
