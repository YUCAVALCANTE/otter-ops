#!/usr/bin/env python3
"""Gera as páginas estáticas das aulas do Otter.ops (SEO e leitura sem JavaScript).

aulas/index.html lista os 12 mundos; aulas/NN/index.html traz, para cada mundo, as três missões com o caso,
a ideia central, as palavras do caso, a regra que vai para o caderno e um exercício com a resposta comentada
(a pergunta de revisão da missão), mais o botão para jogar a aula.
O conteúdo vem de conteudo/jogo.json (gerado por ferramentas/gerar_conteudo.py).

    python3 ferramentas/gerar_aulas.py             # grava aulas/ e imprime as URLs para o sitemap
    python3 ferramentas/gerar_aulas.py --conferir  # falha se alguma página estiver desatualizada (CI)
"""
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
URL = "https://yucavalcante.com/otter-ops/"
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://*.goatcounter.com; object-src 'none'; base-uri 'self'; form-action 'none'")


def e(s):
    return html.escape(str(s), quote=True)


def rico(s):
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", e(s))
    s = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", s)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", s)


def aparte_html(mi):
    a = mi.get("aparte")
    if not a:
        return ""
    return (f'<div class="caso-fala">\n        <img class="caso-retrato" src="../../img/retrato-{e(a["quem"])}.webp" alt="" width="88" height="88">\n'
            f'        <p class="caso"><span class="caso-quem">{QUEM.get(a["quem"], "Otter")}</span> {rico(a["texto"]["pt"])}</p>\n      </div>')


def blocos_html(s):
    """Linhas que começam com "- " viram lista; as outras, parágrafos (o mesmo do jogo)."""
    out, ul = [], []
    for ln in str(s).split("\n"):
        if ln.startswith("- "):
            ul.append(f"<li>{rico(ln[2:])}</li>"); continue
        if ul: out.append('<ul class="lista-ideia">' + "".join(ul) + "</ul>"); ul = []
        if ln.strip(): out.append(f"<p>{rico(ln)}</p>")
    if ul: out.append('<ul class="lista-ideia">' + "".join(ul) + "</ul>")
    return "\n      ".join(out)


# r6 item 18: missões com caso em rede ganham o desenho da rede (atividade no nó, caminho crítico em ferrugem) e o
# mini-Gantt com o prazo. Os números saem do próprio laboratório da missão (conteudo/jogo.json); "dur" troca uma
# duração para mostrar o estado que o texto descreve, e "fim" confere que o desenho bate com o texto do caso.
REDES = {
    "m03b": {"dur": {"D": 20}, "fim": 50, "rede": True,
             "legenda": "A rede original do Cais 3, antes da notícia das vigas. A ida dá o fim no dia 50, igual ao prazo; a volta mostra "
                        "o caminho crítico A, B, C, E, G, H. As vigas (D) têm 5 dias de folga: com 27 dias em vez de 20, passam 2 dias da folga "
                        "e o fim vai para o dia 52. A elétrica (F) tem 23 dias de folga."},
    "m03c": {"fim": 56,
             "legenda": "O guindaste atrasou: a cravação (C) passa de 15 para 21 dias e, como C está no caminho crítico, o fim vai do dia 50 "
                        "para o 56. A faixa listrada são os 6 dias depois do prazo, cada um com R$ 5.000 de multa e R$ 2.000 de custo indireto."},
}


def figura_caso(mid, mi):
    cfg = REDES.get(mid)
    if not cfg:
        return ""
    import rede_aula as RA
    cen = next(et["cenario"] for et in mi["etapas"] if et.get("aparelho") == "rede")
    tarefas = [{"id": t["id"], "nome": t["nome"]["pt"], "dur": cfg.get("dur", {}).get(t["id"], t["dur"])} for t in cen["tarefas"]]
    deps = cen["deps"]
    _, fim, _, _ = RA.cpm(tarefas, deps)
    assert fim == cfg["fim"], f"{mid}: o desenho da rede termina no dia {fim}, o texto diz {cfg['fim']}"
    f = RA.figura_rede if cfg.get("rede") else RA.figura_gantt
    return f(tarefas, deps, cen["prazo"], mid, e(cfg["legenda"]), cen.get("unidade", "dias"))


def plano(s):
    return re.sub(r"`([^`]+)`", r"\1", re.sub(r"\*\*([^*]+)\*\*", r"\1", str(s)))


def cabeca(titulo, descricao, url, nivel, ld):
    r = "../" * nivel
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{e(titulo)}</title>
<meta name="description" content="{e(descricao)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#efe5cb">
<link rel="icon" href="{r}img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{r}img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="preload" href="{r}fontes/fraunces-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}fontes/atkinson-luma-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="article">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(descricao)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{r}css/jogo.css?v=24">
<link rel="stylesheet" href="{r}css/aula.css?v=10">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1).replace("</", "<\\/")}
</script>
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body class="aula">
<a class="pular" href="#aula">Pular para o conteúdo</a>
<header class="topo">
  <div class="topo-in">
    <a class="voltar-cf" href="/code-fauna/" aria-label="Voltar para a Code Fauna"><span aria-hidden="true">‹</span><span class="vt" aria-hidden="true"> Code Fauna</span></a>
    <a class="marca" href="{r}">Otter<b>.ops</b></a>
    <nav class="topo-acoes" aria-label="Atalhos"><span class="lang lang-aula" role="group" aria-label="Idioma / Language"><span class="lang-atual" aria-current="true">PT</span><a lang="en" href="{r}ementa/?lang=en" aria-label="EN, English: course syllabus">EN</a></span><a class="btn ouro mini" href="{r}">Jogar</a></nav>
  </div>
</header>
'''


# r6 item 16: o mesmo slogan do jogo, da ementa e do README
SLOGAN = "Planeje. Melhore. Entregue."
RODAPE = '''<footer class="rodape">
  <p class="slogan">''' + SLOGAN + '''</p>
  <p>Otter.ops faz parte da <a href="/code-fauna/">Code Fauna</a>: jogos educacionais gratuitos e de código aberto. Conteúdo sob CC BY-NC-SA 4.0. O porto de Luma, seus personagens, empresas e números são fictícios, feitos para ensinar.</p>
  <p class="links"><a href="/code-fauna/">Todos os jogos da Code Fauna</a> <a href="/otter-ops/ementa/">Ementa</a> <a href="https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/otter-ops.md">Documento de design (GDD)</a> <a href="https://github.com/YUCAVALCANTE/otter-ops">Código no GitHub</a> <a href="/code-fauna/privacidade/">Privacidade</a> <a href="/code-fauna/termos/">Termos de uso</a></p>
</footer>
</body>
</html>
'''


def curso():
    return {"@type": "Course", "name": "Otter.ops · Curso de gestão de projetos e processos grátis", "url": URL,
            "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"}}


NOME_MUNDO = [m.get("nome_pt", m["nome"]) for m in json.loads((RAIZ / "conteudo/site.json").read_text(encoding="utf-8"))["mundos"]]
# a Mestra Iara tem uma descrição só, igual no jogo (certificado e parecer), na ementa e aqui
IARA = "capitã do porto, representa a Prefeitura de Luma, patrocinadora do projeto"
QUEM = {"otter": "Otter, a coordenadora do porto", "davi": "Davi, assistente de projetos", "iara": "Mestra Iara, " + IARA}
LETRAS = "ABCDEF"


def exercicio_html(mi, k):
    """A pergunta de revisão da missão, legível sem JavaScript: alternativas em lista e a resposta comentada num bloco que abre."""
    ex = (mi.get("revisao") or [None])[0]
    if not ex or ex.get("tipo") != "escolha":
        return ""
    ops = "".join(f'<li><span class="letra">{LETRAS[i]})</span> {rico(o["texto"]["pt"])}</li>' for i, o in enumerate(ex["opcoes"]))
    certa = next(i for i, o in enumerate(ex["opcoes"]) if o["certa"])
    porque = ex["opcoes"][certa].get("porque", {}).get("pt", "")
    return f'''<div class="exercicio-aula">
        <h3>Exercício</h3>
        <p>{rico(ex["enunciado"]["pt"])}</p>
        <ol class="alternativas">{ops}</ol>
        <details class="resposta-aula"><summary>Ver a resposta comentada</summary><p><strong>Resposta: {LETRAS[certa]}.</strong> {rico(porque)} {rico(ex["explica"]["pt"])}</p></details>
      </div>'''


def pagina_mundo(C, m):
    n = m["numero"]
    url = f"{URL}aulas/{n:02d}/"
    titulo = f'{m["tema"]["pt"]}: aula grátis com exercícios'
    desc = f'Aula grátis do Otter.ops, mundo {n:02d}: {m["sabe"]["pt"]} Três situações do porto de Luma, com a ideia, as palavras do caso, a regra e um exercício comentado.'
    termos = [plano(t["t"]["pt"] if isinstance(t["t"], dict) else t["t"]) for mid in m["missoes"] for t in C["missoes"][mid].get("termos", [])]
    ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": plano(m["tema"]["pt"]), "description": desc, "url": url,
           "inLanguage": "pt-BR", "isAccessibleForFree": True, "learningResourceType": ["Lesson", "Game"], "educationalLevel": "Iniciante",
           "teaches": termos, "image": URL + "img/og.jpg", "isPartOf": curso(), "license": "https://creativecommons.org/licenses/by-nc-sa/4.0/"},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Code Fauna", "item": "https://yucavalcante.com/code-fauna/"},
              {"@type": "ListItem", "position": 2, "name": "Otter.ops", "item": URL},
              {"@type": "ListItem", "position": 3, "name": "Aulas", "item": URL + "aulas/"},
              {"@type": "ListItem", "position": 4, "name": plano(m["tema"]["pt"]), "item": url}]}]
    blocos = []
    for k, mid in enumerate(m["missoes"]):
        mi = C["missoes"][mid]
        ts = "\n".join(f'          <div><dt>{e(t["t"]["pt"] if isinstance(t["t"], dict) else t["t"])}</dt><dd>{rico(t["d"]["pt"])}</dd></div>' for t in mi.get("termos", []))
        blocos.append(f'''    <section class="pagina capitulo" aria-labelledby="c{k}">
      <p class="kicker">Missão {n:02d}.{k + 1}</p>
      <h2 id="c{k}">{e(mi["titulo"]["pt"])}</h2>
      <div class="caso-fala">
        <img class="caso-retrato" src="../../img/retrato-{e(mi.get("quem") or "otter")}.webp" alt="" width="88" height="88">
        <p class="caso"><span class="caso-quem">{QUEM.get(mi.get("quem"), "Otter")}</span> {rico(mi["abertura"]["pt"])}</p>
      </div>
      {aparte_html(mi)}
      <h3>A ideia</h3>
      {blocos_html(mi["ideia"]["pt"])}
      {figura_caso(mid, mi)}
      {f'<h3 id="t{k}">Palavras do caso</h3>{chr(10)}        <dl class="termos">{chr(10)}{ts}{chr(10)}        </dl>' if ts else ""}
      <p class="regra-aula"><span>Para o caderno:</span> {rico(mi["regra"]["pt"])}</p>
      {exercicio_html(mi, k)}
      <details class="em-ingles"><summary>Resumo em inglês</summary><p lang="en">{e(mi["titulo"]["en"])}. {rico(mi["regra"]["en"])}</p></details>
    </section>''')
    # sumário fixo à direita no computador largo: as três missões e as palavras do caso (a coluna não fica sozinha à esquerda)
    sum_m = "".join(f'<li><a href="#c{k}"><span>{n:02d}.{k + 1}</span> {e(C["missoes"][mid]["titulo"]["pt"])}</a></li>' for k, mid in enumerate(m["missoes"]))
    sum_t = "".join(f'<li><a href="#t{k}">{e(t["t"]["pt"] if isinstance(t["t"], dict) else t["t"])}</a></li>' for k, mid in enumerate(m["missoes"]) for t in C["missoes"][mid].get("termos", []))
    sumario = (f'  <nav class="aula-sumario" aria-label="Nesta aula">\n    <div class="sumario-folha">\n      <p class="kicker">Nesta aula</p>\n      <ol class="sumario-missoes">{sum_m}</ol>\n'
               f'      <p class="kicker">Palavras do caso</p>\n      <ul class="sumario-termos">{sum_t}</ul>\n      <p><a class="btn ouro mini" href="../../#/mundo/{n}">Jogar esta aula</a></p>\n    </div>\n  </nav>\n')
    ant = f'<a href="../{n - 1:02d}/">‹ Mundo {n - 1:02d}</a>' if n > 1 else '<span></span>'
    prox = f'<a href="../{n + 1:02d}/">Mundo {n + 1:02d} ›</a>' if n < len(C["mundos"]) else '<a href="../../#/projeto">Projeto final ›</a>'
    return cabeca(titulo, desc, url, 2, ld) + f'''<main id="aula" class="aula-in com-sumario">
{sumario}  <nav class="trilha" aria-label="Você está em"><a href="../../">Otter.ops</a> › <a href="../">Aulas</a> › Mundo {n:02d}</nav>
  <img class="aula-cena cena-{n:02d}" src="../../img/lugar-{n:02d}.webp" alt="" width="1200" height="480">
  <header class="aula-topo">
    <p class="kicker">Aula grátis · Mundo {n:02d} · {NOME_MUNDO[n - 1]}</p>
    <h1>{e(m["tema"]["pt"])}</h1>
    <p class="sub">Ao final, você sabe {e(m["sabe"]["pt"])[0].lower()}{e(m["sabe"]["pt"])[1:]}</p>
    <p><a class="btn ouro" href="../../#/mundo/{n}">Jogar esta aula</a></p>
  </header>
{chr(10).join(blocos)}
  <nav class="vizinhos" aria-label="Outros mundos">{ant} {prox}</nav>
</main>
''' + RODAPE


def pagina_indice(C):
    url = URL + "aulas/"
    titulo = "Aulas grátis de gestão de projetos e processos · Otter.ops"
    desc = "As 12 aulas do Otter.ops para ler sem instalar nada: escopo, EAP e estimativas, caminho crítico, equipes, riscos, Scrum e Kanban, mapa do processo, Lean, variação, gargalos e filas, mudança com as pessoas e indicadores."
    ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": titulo, "url": url, "itemListElement": [
        {"@type": "ListItem", "position": m["numero"], "url": f'{URL}aulas/{m["numero"]:02d}/', "name": plano(m["tema"]["pt"])} for m in C["mundos"]]}]
    atos = []
    for a, ato in enumerate(C["atos"], 1):
        itens = "\n".join(f'        <li><a href="{m["numero"]:02d}/"><img class="num" src="../img/mundo-{m["numero"]:02d}.webp" alt="" width="64" height="64"> <span><span class="ind-nome">Mundo {m["numero"]} · {NOME_MUNDO[m["numero"] - 1]}</span><br><strong>{e(m["tema"]["pt"])}</strong><br>{e(m["sabe"]["pt"])}</span></a></li>'
                          for m in C["mundos"] if m["ato"] == a)
        atos.append(f'    <section class="pagina capitulo" aria-labelledby="a{a}">\n      <h2 id="a{a}">Parte {a} · {e(ato["nome"]["pt"])}</h2>\n      <ol class="indice">\n{itens}\n      </ol>\n    </section>')
    return cabeca(titulo, desc, url, 1, ld) + f'''<main id="aula" class="aula-in">
  <nav class="trilha" aria-label="Você está em"><a href="../">Otter.ops</a> › Aulas</nav>
  <img class="aula-cena cena-porto" src="../img/cena-fundo.webp" alt="" width="1600" height="1000">
  <header class="aula-topo">
    <p class="kicker">Curso grátis · 12 mundos · 36 missões</p>
    <h1>Aulas de gestão de projetos e processos</h1>
    <p class="slogan">{SLOGAN}</p>
    <p class="sub">{e(desc)} Cada aula resume o que o jogo ensina e traz exercícios com resposta comentada; para praticar no laboratório, com dicas e revisão, jogue.</p>
    <p class="quem-aula"><b>Quem está no porto:</b> {QUEM["otter"]}; {QUEM["davi"]}; e a {QUEM["iara"]}.</p>
    <p><a class="btn ouro" href="../">Jogar o Otter.ops</a> <a class="btn couro" href="../ementa/">Ver a ementa</a></p>
  </header>
{chr(10).join(atos)}
</main>
''' + RODAPE


def arquivos():
    C = json.loads((RAIZ / "conteudo/jogo.json").read_text(encoding="utf-8"))
    out = {RAIZ / "aulas/index.html": pagina_indice(C)}
    for m in C["mundos"]:
        out[RAIZ / f'aulas/{m["numero"]:02d}/index.html'] = pagina_mundo(C, m)
    return out, C


def main():
    conferir = "--conferir" in sys.argv
    arqs, C = arquivos()
    ruins = []
    for p, txt in arqs.items():
        if conferir:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                ruins.append(str(p.relative_to(RAIZ)))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    if conferir:
        if ruins:
            print("Páginas de aula desatualizadas (rode python3 ferramentas/gerar_aulas.py):", *ruins, sep="\n  ")
            sys.exit(1)
        print("páginas de aula em dia")
    else:
        print("URLs para o sitemap:", URL, URL + "ementa/", URL + "aulas/", *[f'{URL}aulas/{m["numero"]:02d}/' for m in C["mundos"]], sep="\n  ")


if __name__ == "__main__":
    main()
