"""Material da arte do Otter.ops: diorama de papelão e papel recortado sobre carta náutica.

Tudo é SVG com filtros próprios do material (renderizado pelo Chromium, ver render.js):
- papel recortado (filtro "pap1..pap4"): corte de estilete levemente torto (feDisplacementMap), fibra do papel,
  leve curvatura da folha (feDiffuseLighting), fio de luz na borda cortada e sombra projetada na camada de baixo
  (quanto maior o número, mais alta a camada e mais longe a sombra);
- papelão ondulado ("kra1..kra3"): as nervuras do miolo aparecendo por baixo do papel kraft, pintas da polpa,
  e a borda cortada mostrando as ondinhas (borda_papelao);
- guache ("gua"): pincelada que não cobre tudo, com falhas e borda arrastada;
- fita crepe, alfinete, barbante e cola aparecendo;
- carta náutica: papel creme, grade, sondagens de profundidade, isóbatas, rosa dos ventos.
Nada de contorno preto: as peças se separam pela sombra entre camadas.
"""
import math
import random

# ---------------------------------------------------------------- paleta (6 cores do material)
MARINHO = "#1e3553"   # papel azul-marinho e guache escuro
AZUL = "#4f7fae"      # guache azul da água rasa
AMARELO = "#efb42f"   # papel e guache amarelo
KRAFT = "#c49a66"     # papelão
CARTA = "#efe5cb"     # papel da carta náutica
SEPIA = "#3a2a1f"     # tinta da carta (olhos, números, letras)
PALETA = {"marinho": MARINHO, "azul": AZUL, "amarelo": AMARELO, "kraft": KRAFT, "carta": CARTA, "sepia": SEPIA}


def mix(a, b, t):
    """Mistura de duas cores da paleta (os tons intermediários saem das mesmas tintas)."""
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(pa, pb))


# tons derivados
KRAFT_ESC = mix(KRAFT, SEPIA, .38)
KRAFT_CLARO = mix(KRAFT, CARTA, .45)
LONTRA = mix(KRAFT, SEPIA, .55)         # pelagem: kraft tingido de sépia
LONTRA_ESC = mix(KRAFT, SEPIA, .75)
LONTRA_CLARA = mix(KRAFT, CARTA, .62)   # garganta e peito
AZUL_CLARO = mix(AZUL, CARTA, .55)
AZUL_ESC = mix(AZUL, MARINHO, .5)
AMARELO_ESC = mix(AMARELO, KRAFT_ESC, .35)
CINZA = mix(CARTA, MARINHO, .32)        # plumagem cinza-parda do pelicano
CINZA_ESC = mix(CARTA, SEPIA, .55)
CREME = mix(CARTA, "#ffffff", .35)
FITA = "#e6d3a3"

FONTES = "/home/user/otter-ops/fontes"


# ---------------------------------------------------------------- filtros
def _filtro_papel(fid, sombra, seed, disp=3.2, textura="papel", relevo=2.2, x="-20%", y="-20%", w="140%", h="150%", brilho=.55, alma=.2):
    dx, dy, blur, op = sombra
    if textura == "feltro":
        # feltro: fibra curta e embaraçada em todas as direções, sem veio, e um pouco de penugem
        tex = (f'<feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="3" seed="{seed + 3}" result="fb"/>'
               f'<feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="{seed + 4}" result="mc"/>'
               '<feComposite in="fb" in2="mc" operator="arithmetic" k2="0.75" k3="0.25" result="mx"/>'
               '<feColorMatrix in="mx" type="matrix" values="0.34 0 0 0 0.74  0.34 0 0 0 0.74  0.34 0 0 0 0.74  0 0 0 0 1" result="fbg"/>')
    elif textura == "papel":
        # fibra comprida + grão + manchas largas de tingimento desigual
        tex = (f'<feTurbulence type="fractalNoise" baseFrequency="0.9 0.22" numOctaves="3" seed="{seed + 3}" result="fb"/>'
               f'<feTurbulence type="fractalNoise" baseFrequency="0.008" numOctaves="2" seed="{seed + 4}" result="mc"/>'
               '<feComposite in="fb" in2="mc" operator="arithmetic" k2="0.6" k3="0.4" result="mx"/>'
               '<feColorMatrix in="mx" type="matrix" values="0.26 0 0 0 0.79  0.26 0 0 0 0.79  0.26 0 0 0 0.79  0 0 0 0 1" result="fbg"/>')
    else:  # papelão: nervuras verticais do miolo + pintas da polpa
        tex = (f'<feTurbulence type="fractalNoise" baseFrequency="0.16 0.003" numOctaves="1" seed="{seed + 3}" result="nv"/>'
               f'<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="{seed + 9}" result="pt"/>'
               '<feComposite in="nv" in2="pt" operator="arithmetic" k2="0.7" k3="0.3" result="mx"/>'
               '<feColorMatrix in="mx" type="matrix" values="0.26 0 0 0 0.78  0.26 0 0 0 0.78  0.26 0 0 0 0.78  0 0 0 0 1" result="fbg"/>')
    return (f'<filter id="{fid}" filterUnits="userSpaceOnUse" x="-3000" y="-3000" width="8000" height="8000" color-interpolation-filters="sRGB">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="{seed}" result="tb"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="tb" scale="{disp}" xChannelSelector="R" yChannelSelector="G" result="c0"/>'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.45" numOctaves="1" seed="{seed + 1}" result="tb2"/>'
            f'<feDisplacementMap in="c0" in2="tb2" scale="{disp * .45:.1f}" xChannelSelector="R" yChannelSelector="G" result="corte"/>'
            + tex +
            '<feBlend in="corte" in2="fbg" mode="multiply" result="fib"/>'
            '<feComposite in="fib" in2="corte" operator="in" result="fib2"/>'
            f'<feGaussianBlur in="corte" stdDeviation="{relevo * 2.2:.1f}" result="bump"/>'
            f'<feDiffuseLighting in="bump" surfaceScale="{relevo:.1f}" diffuseConstant="1" lighting-color="#ffffff" result="luz">'
            '<feDistantLight azimuth="235" elevation="50"/></feDiffuseLighting>'
            '<feComponentTransfer in="luz" result="luz2"><feFuncR type="linear" slope="1.14"/><feFuncG type="linear" slope="1.14"/><feFuncB type="linear" slope="1.14"/></feComponentTransfer>'
            '<feBlend in="fib2" in2="luz2" mode="multiply" result="lum"/>'
            '<feComposite in="lum" in2="corte" operator="in" result="pintado"/>'
            # alma clara do papel aparecendo no corte (em volta toda) e fio de luz no lado de cima
            '<feMorphology in="corte" operator="erode" radius="1.1" result="er"/>'
            '<feComposite in="corte" in2="er" operator="out" result="alma"/>'
            f'<feFlood flood-color="#fff6e4" flood-opacity="{alma}"/><feComposite in2="alma" operator="in" result="alma2"/>'
            '<feOffset in="corte" dx="1.4" dy="1.7" result="desl"/>'
            '<feComposite in="corte" in2="desl" operator="out" result="borda"/>'
            f'<feFlood flood-color="#fffaf0" flood-opacity="{brilho}"/><feComposite in2="borda" operator="in" result="brilho"/>'
            f'<feGaussianBlur in="corte" stdDeviation="{blur}" result="sb"/>'
            f'<feOffset in="sb" dx="{dx}" dy="{dy}" result="so"/>'
            f'<feFlood flood-color="#17202e" flood-opacity="{op}"/><feComposite in2="so" operator="in" result="sombra"/>'
            '<feMerge><feMergeNode in="sombra"/><feMergeNode in="pintado"/><feMergeNode in="alma2"/><feMergeNode in="brilho"/></feMerge>'
            '</filter>')


def defs(seed=1):
    """Todos os filtros e padrões do material. Um <defs> por SVG."""
    f = []
    alturas = {1: (1.2, 1.8, 1.2, .38), 2: (2.6, 3.4, 2.4, .40), 3: (5, 6.5, 4.5, .38), 4: (9, 12, 8, .34)}
    for n, s in alturas.items():
        f.append(_filtro_papel(f"pap{n}", s, seed + n * 5))
        f.append(_filtro_papel(f"kra{n}", s, seed + n * 7, disp=1.8, textura="papelao", relevo=1.4))
        # feltro dos bichos: corte macio, sem o fio claro de papel na borda (que lia como costura)
        f.append(_filtro_papel(f"fel{n}", s, seed + n * 11, disp=2.6, textura="feltro", relevo=2.6, brilho=.1, alma=.06))
    # peças pequenas (olhos, bigodes): corte quase reto, sem curvatura
    f.append(_filtro_papel("fino", (0.8, 1, .7, .35), seed + 40, disp=0.9, relevo=0.6))
    # guache: pincelada que falha, borda arrastada
    f.append(f'<filter id="gua" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">'
             f'<feTurbulence type="fractalNoise" baseFrequency="0.02 0.07" numOctaves="3" seed="{seed + 50}" result="n"/>'
             '<feDisplacementMap in="SourceGraphic" in2="n" scale="16" xChannelSelector="R" yChannelSelector="G" result="d"/>'
             f'<feTurbulence type="fractalNoise" baseFrequency="0.012 0.2" numOctaves="3" seed="{seed + 51}" result="st"/>'
             '<feColorMatrix in="st" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  4.2 0 0 0 -1.35" result="m"/>'
             '<feComposite in="d" in2="m" operator="in" result="g"/>'
             f'<feTurbulence type="fractalNoise" baseFrequency="0.6" numOctaves="2" seed="{seed + 52}" result="gr"/>'
             '<feColorMatrix in="gr" type="matrix" values="0.1 0 0 0 0.86  0.1 0 0 0 0.86  0.1 0 0 0 0.86  0 0 0 0 1" result="grg"/>'
             '<feBlend in="g" in2="grg" mode="multiply" result="g2"/><feComposite in="g2" in2="g" operator="in"/>'
             '</filter>')
    # guache mais cheio (cobre mais, ainda com fio de falha)
    f.append(f'<filter id="gua2" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">'
             f'<feTurbulence type="fractalNoise" baseFrequency="0.03 0.09" numOctaves="3" seed="{seed + 60}" result="n"/>'
             '<feDisplacementMap in="SourceGraphic" in2="n" scale="10" xChannelSelector="R" yChannelSelector="G" result="d"/>'
             f'<feTurbulence type="fractalNoise" baseFrequency="0.015 0.3" numOctaves="2" seed="{seed + 61}" result="st"/>'
             '<feColorMatrix in="st" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  5 0 0 0 -1.2" result="m"/>'
             '<feComposite in="d" in2="m" operator="in"/>'
             '</filter>')
    # tinta de impressão da carta: traço fino que falha um pouco
    f.append(f'<filter id="imp" x="-2%" y="-2%" width="104%" height="104%">'
             f'<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="{seed + 70}" result="n"/>'
             '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 2.1" result="m"/>'
             '<feComposite in="SourceGraphic" in2="m" operator="in"/></filter>')
    # fita crepe: papel crepado, translúcido, com sombra rasa
    f.append(f'<filter id="fita" x="-20%" y="-40%" width="140%" height="180%" color-interpolation-filters="sRGB">'
             f'<feTurbulence type="fractalNoise" baseFrequency="0.02 0.5" numOctaves="2" seed="{seed + 80}" result="n"/>'
             '<feColorMatrix in="n" type="matrix" values="0.25 0 0 0 0.75  0.25 0 0 0 0.75  0.25 0 0 0 0.75  0 0 0 0 1" result="ng"/>'
             '<feBlend in="SourceGraphic" in2="ng" mode="multiply" result="b"/><feComposite in="b" in2="SourceGraphic" operator="in" result="c"/>'
             '<feGaussianBlur in="SourceAlpha" stdDeviation="1.2" result="sb"/><feOffset in="sb" dx="1" dy="1.5" result="so"/>'
             '<feFlood flood-color="#17202e" flood-opacity=".22"/><feComposite in2="so" operator="in" result="s"/>'
             '<feMerge><feMergeNode in="s"/><feMergeNode in="c"/></feMerge></filter>')
    # cola seca: brilho leitoso
    f.append('<filter id="cola" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="1.4"/></filter>')
    # sombra mole de objeto sobre a mesa
    f.append('<filter id="sombra" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>')
    # barbante: fibra torcida
    f.append('<filter id="barb" filterUnits="userSpaceOnUse" x="-3000" y="-3000" width="8000" height="8000" color-interpolation-filters="sRGB">'
             '<feGaussianBlur in="SourceAlpha" stdDeviation="1.6" result="sb"/><feOffset in="sb" dx="2.5" dy="3.5" result="so"/>'
             '<feFlood flood-color="#17202e" flood-opacity=".35"/><feComposite in2="so" operator="in" result="s"/>'
             '<feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    return "<defs>" + "".join(f) + "</defs>"


# ---------------------------------------------------------------- peças
def camada(conteudo, altura=2, mat="pap", extra=""):
    """Uma folha recortada (ou peça de papelão) numa altura do diorama."""
    return f'<g filter="url(#{mat}{altura})"{extra}>{conteudo}</g>'


def fino(conteudo):
    return f'<g filter="url(#fino)">{conteudo}</g>'


def guache(conteudo, opac=.9, cheio=False):
    return f'<g filter="url(#{"gua2" if cheio else "gua"})" opacity="{opac}">{conteudo}</g>'


def p(d, cor, extra=""):
    return f'<path d="{d}" fill="{cor}"{extra}/>'


def borda_papelao(x, y, w, h, passo=None, cor=KRAFT, seed=0):
    """A borda cortada do papelão ondulado: as duas capas e a onda do miolo, com o oco escuro entre elas."""
    passo = passo or max(6.0, h * 0.95)
    capa = max(1.2, h * 0.14)
    r = random.Random(seed)
    oco = mix(cor, SEPIA, .62)
    onda = mix(cor, CARTA, .15)
    pts = []
    n = int(w / (passo / 2)) + 2
    for i in range(n + 1):
        xx = x + i * passo / 2
        yy = y + capa + (h - 2 * capa) * (0.08 if i % 2 == 0 else 0.92) + r.uniform(-0.4, 0.4)
        pts.append((min(xx, x + w), yy))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(1, len(pts)):
        x0, y0 = pts[i - 1]; x1, y1 = pts[i]
        d += f" C{x0 + passo * .22:.1f} {y0:.1f} {x1 - passo * .22:.1f} {y1:.1f} {x1:.1f} {y1:.1f}"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{oco}"/>'
            f'<path d="{d}" fill="none" stroke="{onda}" stroke-width="{max(1.0, h * .13):.1f}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{capa:.1f}" fill="{onda}"/>'
            f'<rect x="{x}" y="{y + h - capa:.1f}" width="{w}" height="{capa:.1f}" fill="{onda}"/>')


def fita(x, y, w, h, ang=0, cor=FITA, seed=1):
    """Pedaço de fita crepe com as pontas rasgadas em zigue-zague."""
    r = random.Random(seed)
    d = f"M{x} {y}"
    d += f" L{x + w} {y}"
    k = 7
    for i in range(1, k + 1):
        d += f" L{x + w + r.uniform(-2.5, 2.5) * (w / 60):.1f} {y + h * i / k:.1f}"
    d += f" L{x} {y + h}"
    for i in range(k - 1, -1, -1):
        d += f" L{x + r.uniform(-2.5, 2.5) * (w / 60):.1f} {y + h * i / k:.1f}"
    d += "Z"
    cx, cy = x + w / 2, y + h / 2
    return f'<g transform="rotate({ang} {cx} {cy})" filter="url(#fita)"><path d="{d}" fill="{cor}" opacity=".88"/></g>'


def alfinete(x, y, cor=AMARELO, r=7, sombra=True):
    """Alfinete de mapa: cabeça de plástico com brilho e sombra caindo para a direita."""
    esc = mix(cor, SEPIA, .4)
    return ((f'<ellipse cx="{x + r * 1.3:.1f}" cy="{y + r * 1.5:.1f}" rx="{r * 1.1:.1f}" ry="{r * .6:.1f}" fill="#17202e" opacity=".2" filter="url(#cola)"/>' if sombra else "")
            + f'<line x1="{x}" y1="{y}" x2="{x + r * .5:.1f}" y2="{y + r * 1.2:.1f}" stroke="#9aa3ad" stroke-width="{r * .22:.1f}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{esc}"/>'
            f'<circle cx="{x - r * .12:.1f}" cy="{y - r * .12:.1f}" r="{r * .82:.1f}" fill="{cor}"/>'
            f'<circle cx="{x - r * .35:.1f}" cy="{y - r * .38:.1f}" r="{r * .28:.1f}" fill="#fff" opacity=".75"/>')


def barbante(d, cor="#d9483b", larg=2.6):
    """Barbante esticado entre alfinetes: fio com torção (tracejado em diagonal) e sombra."""
    claro = mix(cor, "#ffffff", .35)
    return (f'<g filter="url(#barb)"><path d="{d}" fill="none" stroke="{cor}" stroke-width="{larg}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{claro}" stroke-width="{larg * .45:.1f}" stroke-dasharray="{larg * .9:.1f} {larg * 1.3:.1f}" stroke-linecap="round"/></g>')


def cola(x, y, rx, ry):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fffdf2" opacity=".35" filter="url(#cola)"/>'


def pinceladas(x, y, w, h, cor, n=7, seed=1, larg=None, ang=-8, opac=.85):
    """Pinceladas de guache soltas (não cobrem tudo)."""
    r = random.Random(seed)
    larg = larg or h / n * 1.5
    s = []
    for i in range(n):
        yy = y + h * (i + .5) / n + r.uniform(-3, 3)
        x0 = x + r.uniform(0, w * .15); x1 = x + w - r.uniform(0, w * .2)
        s.append(f'<path d="M{x0:.1f} {yy:.1f} Q{(x0 + x1) / 2:.1f} {yy + r.uniform(-6, 6):.1f} {x1:.1f} {yy + r.uniform(-4, 4):.1f}" '
                 f'stroke="{cor}" stroke-width="{larg * r.uniform(.7, 1.1):.1f}" stroke-linecap="round" fill="none"/>')
    cx, cy = x + w / 2, y + h / 2
    return guache(f'<g transform="rotate({ang} {cx} {cy})">' + "".join(s) + "</g>", opac)


# ---------------------------------------------------------------- carta náutica
def rosa_dos_ventos(cx, cy, r, cor=MARINHO, rot=0):
    s = [f'<g transform="rotate({rot} {cx} {cy})" filter="url(#imp)">']
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{cor}" stroke-width="1.6"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r * .9:.1f}" fill="none" stroke="{cor}" stroke-width=".8"/>')
    for i in range(72):
        a = math.radians(i * 5)
        l = r * (.08 if i % 2 else .14) if i % 18 else r * .2
        s.append(f'<line x1="{cx + math.sin(a) * r * .9:.1f}" y1="{cy - math.cos(a) * r * .9:.1f}" x2="{cx + math.sin(a) * (r * .9 - l):.1f}" y2="{cy - math.cos(a) * (r * .9 - l):.1f}" stroke="{cor}" stroke-width=".8"/>')
    for i in range(8):
        a = math.radians(i * 45)
        L = r * (.78 if i % 2 == 0 else .48)
        wv = r * .1
        px, py = cx + math.sin(a) * L, cy - math.cos(a) * L
        lx, ly = cx + math.sin(a + math.pi / 2) * wv, cy - math.cos(a + math.pi / 2) * wv
        rx, ry = cx + math.sin(a - math.pi / 2) * wv, cy - math.cos(a - math.pi / 2) * wv
        s.append(f'<path d="M{cx} {cy} L{lx:.1f} {ly:.1f} L{px:.1f} {py:.1f}Z" fill="{cor}"/>')
        s.append(f'<path d="M{cx} {cy} L{rx:.1f} {ry:.1f} L{px:.1f} {py:.1f}Z" fill="none" stroke="{cor}" stroke-width=".9"/>')
    s.append(f'<text x="{cx}" y="{cy - r - 6:.1f}" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="{r * .26:.0f}" fill="{cor}">N</text>')
    s.append("</g>")
    return "".join(s)


def carta_nautica(w, h, seed=3, terra=None, rosa=None, grade=110, sondagens=60, cor_terra=None, borda=True):
    """O papel da carta: creme, grade de latitude e longitude, isóbatas tracejadas, números de profundidade
    e a moldura graduada em preto e branco. terra = lista de paths (área de terra, pintada em amarelo pálido)."""
    r = random.Random(seed)
    s = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="{CARTA}"/>']
    # manchas do papel envelhecido
    for i in range(8):
        s.append(f'<ellipse cx="{r.uniform(0, w):.0f}" cy="{r.uniform(0, h):.0f}" rx="{r.uniform(80, 260):.0f}" ry="{r.uniform(60, 200):.0f}" fill="{KRAFT}" opacity=".07" filter="url(#sombra)"/>')
    # água rasa: faixa azul clara junto à terra
    if terra:
        ct = cor_terra or mix(AMARELO, CARTA, .62)
        for d in terra:
            s.append(f'<path d="{d}" fill="none" stroke="{AZUL_CLARO}" stroke-width="46" stroke-linejoin="round" opacity=".55"/>')
            s.append(f'<path d="{d}" fill="none" stroke="{AZUL}" stroke-width="1.2" stroke-dasharray="2 5" opacity=".9" transform="translate(0 0)"/>')
        for d in terra:
            s.append(f'<path d="{d}" fill="{ct}" stroke="{SEPIA}" stroke-width="1.4"/>')
    g = [f'<g filter="url(#imp)" stroke="{MARINHO}" fill="none">']
    for x in range(grade, w, grade):
        g.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke-width=".7" opacity=".45"/>')
    for y in range(grade, h, grade):
        g.append(f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke-width=".7" opacity=".45"/>')
    # isóbatas
    for k in range(4):
        y0 = h * (.25 + k * .2)
        d = f"M-20 {y0:.0f}"
        for x in range(0, w + 120, 120):
            d += f" Q{x + 60} {y0 + r.uniform(-40, 40):.0f} {x + 120} {y0 + r.uniform(-25, 25):.0f}"
        g.append(f'<path d="{d}" stroke-width=".9" stroke-dasharray="1.5 4" opacity=".55"/>')
    g.append("</g>")
    s += g
    # sondagens (números de profundidade em itálico)
    t = [f'<g filter="url(#imp)" font-family="Fraunces" font-style="italic" font-weight="600" fill="{MARINHO}" opacity=".55">']
    for i in range(sondagens):
        n = r.choice(["3", "4", "5", "6", "7", "8", "9", "11", "12", "14", "16", "18", "21"])
        sub = r.choice(["", "", "₂", "₄", "₆"])
        t.append(f'<text x="{r.uniform(20, w - 30):.0f}" y="{r.uniform(30, h - 20):.0f}" font-size="{r.uniform(11, 15):.0f}">{n}{sub}</text>')
    t.append("</g>")
    s += t
    if rosa:
        s.append(rosa_dos_ventos(*rosa))
    if borda:
        # moldura graduada
        m = 14
        b = [f'<g filter="url(#imp)"><rect x="{m / 2}" y="{m / 2}" width="{w - m}" height="{h - m}" fill="none" stroke="{SEPIA}" stroke-width="1.4"/>']
        for x in range(m, w - m, 40):
            if (x // 40) % 2 == 0:
                b.append(f'<rect x="{x}" y="{m / 2 - 3}" width="40" height="6" fill="{SEPIA}"/><rect x="{x}" y="{h - m / 2 - 3}" width="40" height="6" fill="{SEPIA}"/>')
        for y in range(m, h - m, 40):
            if (y // 40) % 2 == 0:
                b.append(f'<rect x="{m / 2 - 3}" y="{y}" width="6" height="40" fill="{SEPIA}"/><rect x="{w - m / 2 - 3}" y="{y}" width="6" height="40" fill="{SEPIA}"/>')
        b.append("</g>")
        s += b
    return "".join(s)


# ---------------------------------------------------------------- documento
def svg(conteudo, w, h, vb=None, seed=1):
    vb = vb or (0, 0, w, h)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(str(v) for v in vb)}" width="{w}" height="{h}">'
            + defs(seed) + conteudo + "</svg>")


def html(svg_txt, fundo="transparent"):
    return ("<!doctype html><html><head><meta charset='utf-8'><style>"
            f"@font-face{{font-family:Fraunces;font-weight:600;src:url('file://{FONTES}/fraunces-latin-600-normal.woff2')}}"
            f"@font-face{{font-family:Fraunces;font-weight:800;src:url('file://{FONTES}/fraunces-latin-800-normal.woff2')}}"
            f"@font-face{{font-family:'Courier Prime';font-weight:700;src:url('file://{FONTES}/courier-prime-latin-700-normal.woff2')}}"
            f"@font-face{{font-family:Atkinson;font-weight:700;src:url('file://{FONTES}/atkinson-luma-700-normal.woff2')}}"
            f"html,body{{margin:0;background:{fundo};overflow:hidden}} svg{{display:block}}</style></head><body>"
            + svg_txt + "</body></html>")


# ---------------------------------------------------------------- recorte com franja (pelo e penugem)
import re as _re


def amostrar_path(d, passo=4.0):
    """Converte um path de comandos absolutos M, L, C, Q, Z numa lista de subcaminhos (listas de pontos)."""
    toks = _re.findall(r"[MLCQZ]|-?\d*\.?\d+(?:e-?\d+)?", d)
    subs, pts = [], []
    i = 0; cmd = None; cur = (0.0, 0.0); ini = cur
    def num():
        nonlocal i
        v = float(toks[i]); i += 1; return v
    while i < len(toks):
        t = toks[i]
        if t in "MLCQZ":
            cmd = t; i += 1
            if t == "Z":
                if pts:
                    subs.append(pts); pts = []
                cur = ini
                continue
        if cmd == "M":
            if pts:
                subs.append(pts)
            cur = (num(), num()); ini = cur; pts = [cur]; cmd = "L"
        elif cmd == "L":
            n = (num(), num())
            L = math.dist(cur, n); k = max(1, int(L / passo))
            pts += [(cur[0] + (n[0] - cur[0]) * j / k, cur[1] + (n[1] - cur[1]) * j / k) for j in range(1, k + 1)]
            cur = n
        elif cmd == "C":
            c1 = (num(), num()); c2 = (num(), num()); n = (num(), num())
            L = math.dist(cur, c1) + math.dist(c1, c2) + math.dist(c2, n); k = max(2, int(L / passo))
            for j in range(1, k + 1):
                u = j / k; a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; c = 3 * (1 - u) * u * u; e = u ** 3
                pts.append((a * cur[0] + b * c1[0] + c * c2[0] + e * n[0], a * cur[1] + b * c1[1] + c * c2[1] + e * n[1]))
            cur = n
        elif cmd == "Q":
            c1 = (num(), num()); n = (num(), num())
            L = math.dist(cur, c1) + math.dist(c1, n); k = max(2, int(L / passo))
            for j in range(1, k + 1):
                u = j / k
                pts.append(((1 - u) ** 2 * cur[0] + 2 * (1 - u) * u * c1[0] + u * u * n[0], (1 - u) ** 2 * cur[1] + 2 * (1 - u) * u * c1[1] + u * u * n[1]))
            cur = n
        else:
            i += 1
    if pts:
        subs.append(pts)
    return subs


def franja(d, amp=5.0, passo=7.0, seed=1, onde=None):
    """O mesmo recorte, mas cortado em franja (picotes de tesoura) — o pelo ou a penugem em papel.
    onde(x, y) -> 0..1 diz quanto franjar em cada ponto (None = em volta toda)."""
    r = random.Random(seed)
    saida = []
    for pts in amostrar_path(d, passo / 2):
        n = len(pts)
        if n < 3:
            continue
        # sentido de giro para saber o lado de fora
        area = sum(pts[k][0] * pts[(k + 1) % n][1] - pts[(k + 1) % n][0] * pts[k][1] for k in range(n))
        sgn = 1 if area > 0 else -1
        q = []
        prox = 0
        for k, (x, y) in enumerate(pts):
            xa, ya = pts[k - 1]; xb, yb = pts[(k + 1) % n]
            tx, ty = xb - xa, yb - ya; L = math.hypot(tx, ty) or 1
            nx, ny = ty / L * -sgn, -tx / L * -sgn
            f = 1.0 if onde is None else onde(x, y)
            if k >= prox:
                # um picote de tesoura: comprimento e espaço desiguais, às vezes um trecho liso
                a = amp * r.uniform(.35, 1.2) * f * (0 if r.random() < .18 else 1)
                prox = k + r.choice((2, 2, 3, 3, 4))
            else:
                a = 0
            q.append((x + nx * a - (tx / L) * abs(a) * .6, y + ny * a - (ty / L) * abs(a) * .6))
        saida.append("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in q) + "Z")
    return " ".join(saida)
