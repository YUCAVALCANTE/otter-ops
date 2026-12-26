"""Gera o index.html do jogo: a casca que o JavaScript preenche, com texto estático para busca (o que o curso ensina, para
quem é e a lista dos 12 mundos e das 36 missões), JSON-LD de curso e CSP sem script inline. Uso: python3 ferramentas/gerar_pagina.py [--conferir]"""
import html, json, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo" / "jogo.json").read_text(encoding="utf-8"))
S = json.loads((RAIZ / "conteudo" / "site.json").read_text(encoding="utf-8"))
NOMES = [m.get("nome_pt", m["nome"]) for m in S["mundos"]]
e = lambda s: html.escape(str(s), quote=False)
URL = "https://yucavalcante.com/otter-ops/"
TITULO = "Curso de gestão de projetos grátis, do zero · Otter.ops"
DESC = ("Curso de gestão de projetos e processos grátis, do zero e jogando: escopo, cronograma, riscos, Scrum, Kanban, "
        "Lean e gargalos num porto simulado.")
assert len(TITULO) <= 60 and len(DESC) <= 155, (len(TITULO), len(DESC))
n_missoes = len(C["ordem"])
ld = {"@context": "https://schema.org", "@type": "Course", "name": "Otter.ops · Curso de gestão de projetos e processos grátis",
      "description": ("Gestão de projetos e processos do zero, jogando, no porto fictício de Luma: escopo e entregáveis, EAP e estimativas, "
                      "cronograma e caminho crítico, equipes e capacidade, riscos, Scrum e Kanban, mapa de processo (BPMN) e fluxo de valor, Lean, "
                      "variação e gráfico de controle, teoria das restrições e filas, partes interessadas e gestão de mudanças, indicadores e encerramento. "
                      "Gratuito, em português e inglês."),
      "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "url": URL, "image": URL + "img/og.jpg", "educationalLevel": "Iniciante",
      "teaches": S["seo"]["ensina"],
      "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
      "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "PT18H"},
      "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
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
<title>{e(TITULO)}</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#efe5cb">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}">
<link rel="alternate" hreflang="en" href="{URL}?lang=en">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(TITULO)}">
<meta property="og:description" content="Gestão de projetos e processos do zero, grátis e jogando: planeje a reforma do cais e melhore o balcão do porto de Luma com a lontra Otter.">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="fontes/fraunces-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fontes/atkinson-luma-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/jogo.css?v=22">
<link rel="stylesheet" href="css/lab.css?v=21">
<link rel="modulepreload" href="js/jogo/app.js">
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="carregando">
    <h1>Otter.ops: curso de gestão de projetos grátis, do zero e jogando</h1>
    <p>Aprenda gestão de projetos e processos do zero no porto de Luma, com a lontra Otter (coordenadora do porto), o Davi (um filhote de marreca-ananaí, assistente de projetos) e a Mestra Iara (a pelicano capitã do porto). Nos dois primeiros atos você planeja a reforma do Cais 3: escopo, EAP, cronograma e caminho crítico, equipes, riscos e o jeito ágil de trabalhar. Nos dois últimos melhora o balcão de cargas e passageiros: mapa do processo, Lean, variação, gargalo, filas, mudança com as pessoas e indicadores. São 12 mundos e {n_missoes} missões, com um laboratório de 10 aparelhos de gestão simulados (quadro, EAP, rede, equipes, riscos, processo, controle, linha, fila e painel) e um projeto final que vale certificado. Grátis, sem instalar nada, em português e inglês. Para quem coordena qualquer tipo de trabalho, sem pré-requisito. Abrindo o porto…</p>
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
