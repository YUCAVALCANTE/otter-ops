"""A maquete do porto de Luma: diorama de mesa em papelão e papel recortado, com a carta náutica da baía
pregada atrás como fundo e outra carta embaixo, na mesa. Cais, guindaste, armazém, balcão do terminal, farol, água.
Defeitos de propósito: corte de estilete torto, cola aparecendo, fita crepe, canto do papelão amassado."""
import math
import random
from material import (camada, fino, guache, p, mix, fita, alfinete, barbante, cola, borda_papelao, pinceladas, franja,
                      carta_nautica, rosa_dos_ventos, MARINHO, AZUL, AMARELO, KRAFT, CARTA, SEPIA, KRAFT_ESC, KRAFT_CLARO,
                      AZUL_CLARO, AZUL_ESC, AMARELO_ESC, CREME, CINZA)
import bichos

BARB = mix(KRAFT_CLARO, CARTA, .3)   # barbante cru


def por(fn_svg, x, y, k):
    """Põe um bicho (svg, viewbox) na cena com os pés em (x, y), na escala k."""
    s, vb = fn_svg
    return f'<g transform="translate({x} {y}) scale({k}) translate({-vb[0] - vb[2] / 2} {-(vb[1] + vb[3])})">{s}</g>'


def onda_topo(x0, x1, y, amp=10, passo=70, seed=1):
    r = random.Random(seed)
    d = f"M{x0} {y}"
    x = x0
    while x < x1:
        nx = x + passo * r.uniform(.8, 1.2)
        d += f" Q{(x + nx) / 2:.0f} {y - amp * r.uniform(.6, 1.3):.0f} {nx:.0f} {y + r.uniform(-2, 2):.0f}"
        x = nx
    return d


def faixa_agua(x0, x1, y, fundo, cor, amp=10, passo=70, seed=1):
    return onda_topo(x0, x1, y, amp, passo, seed) + f" L{x1} {fundo} L{x0} {fundo}Z"


def nuvem(cx, cy, k=1.0, seed=1):
    d = (f"M{cx - 90 * k} {cy + 20 * k} C{cx - 100 * k} {cy - 10 * k} {cx - 60 * k} {cy - 26 * k} {cx - 40 * k} {cy - 14 * k} "
         f"C{cx - 30 * k} {cy - 50 * k} {cx + 20 * k} {cy - 56 * k} {cx + 34 * k} {cy - 22 * k} C{cx + 60 * k} {cy - 36 * k} {cx + 96 * k} {cy - 14 * k} {cx + 92 * k} {cy + 20 * k}Z")
    return d


def farol(x, base, alt=230, k=1.0):
    """Farol listrado azul-marinho e creme, com a lanterna amarela e o facho de papel translúcido."""
    w0, w1 = 70 * k, 46 * k
    top = base - alt
    s = []
    torre = f"M{x - w0 / 2} {base} L{x - w1 / 2} {top} L{x + w1 / 2} {top} L{x + w0 / 2} {base}Z"
    faixas = ""
    for i in range(4):
        y0 = base - alt * (i * 2 + 1) / 8; y1 = base - alt * (i * 2 + 2) / 8
        def lx(yy): return (w0 / 2) + (w1 / 2 - w0 / 2) * (base - yy) / alt
        faixas += f'<path d="M{x - lx(y0):.1f} {y0:.1f} L{x - lx(y1):.1f} {y1:.1f} L{x + lx(y1):.1f} {y1:.1f} L{x + lx(y0):.1f} {y0:.1f}Z" fill="{MARINHO}"/>'
    s.append(camada(p(torre, CREME) + faixas, 2))
    # galeria e lanterna
    s.append(camada(f'<rect x="{x - 36 * k}" y="{top - 8 * k}" width="{72 * k}" height="{10 * k}" fill="{MARINHO}"/>'
                    f'<rect x="{x - 20 * k}" y="{top - 44 * k}" width="{40 * k}" height="{36 * k}" fill="{AMARELO}"/>'
                    f'<path d="M{x - 26 * k} {top - 44 * k} L{x} {top - 66 * k} L{x + 26 * k} {top - 44 * k}Z" fill="{MARINHO}"/>', 3))
    # facho: papel vegetal amarelo, translúcido
    s.append(f'<g opacity=".38">{camada(p(f"M{x + 14 * k} {top - 26 * k} L{x + 260 * k} {top - 120 * k} L{x + 250 * k} {top + 30 * k}Z", mix(AMARELO, CREME, .4)), 1)}</g>')
    return "".join(s)


def guindaste(x, chao, alt=330, braco=360, k=1.0, carga=True):
    """Guindaste de pórtico do cais em tiras de papel amarelo: duas pernas em A, treliça, cabine, lança sobre a água,
    cabo de barbante com o gancho e um contêiner. Alfinetes nas juntas."""
    s = []
    top = chao - alt
    tiras = []
    def tira(x0, y0, x1, y1, w=10):
        ang = math.atan2(y1 - y0, x1 - x0); dx = math.sin(ang) * w / 2; dy = -math.cos(ang) * w / 2
        return f"M{x0 - dx:.1f} {y0 - dy:.1f} L{x1 - dx:.1f} {y1 - dy:.1f} L{x1 + dx:.1f} {y1 + dy:.1f} L{x0 + dx:.1f} {y0 + dy:.1f}Z"
    pe1, pe2 = x - 110 * k, x + 110 * k
    tiras += [tira(pe1, chao, x - 40 * k, top, 18 * k), tira(pe2, chao, x + 40 * k, top, 18 * k)]
    # travessas e diagonais da treliça
    for f in (.3, .62):
        y = chao - alt * f
        xl = pe1 + (x - 40 * k - pe1) * f; xr = pe2 + (x + 40 * k - pe2) * f
        tiras.append(tira(xl, y, xr, y, 10 * k))
    tiras.append(tira(pe1 + 20 * k, chao - alt * .3, x + 22 * k, chao - alt * .62, 7 * k))
    tiras.append(tira(pe2 - 20 * k, chao - alt * .3, x - 22 * k, chao - alt * .62, 7 * k))
    # lança horizontal comprida, com treliça
    lx0, lx1 = x - 130 * k, x + braco * k
    tiras.append(tira(lx0, top, lx1, top, 16 * k))
    tiras.append(tira(lx0, top + 34 * k, lx1 - 40 * k, top + 34 * k, 8 * k))
    xx = lx0
    i = 0
    while xx < lx1 - 60 * k:
        nx = xx + 42 * k
        tiras.append(tira(xx, top + (34 * k if i % 2 else 0), nx, top + (0 if i % 2 else 34 * k), 6 * k))
        xx = nx; i += 1
    s.append(camada(" ".join(p(t, AMARELO) for t in tiras), 3))
    # contrapeso e cabine
    s.append(camada(f'<rect x="{lx0 - 10 * k}" y="{top - 20 * k}" width="{70 * k}" height="{52 * k}" fill="{MARINHO}"/>'
                    f'<rect x="{x - 30 * k}" y="{top + 40 * k}" width="{64 * k}" height="{50 * k}" fill="{MARINHO}"/>'
                    f'<rect x="{x - 20 * k}" y="{top + 50 * k}" width="{40 * k}" height="{20 * k}" fill="{AZUL_CLARO}"/>', 4))
    js = [(x - 40 * k, top), (x + 40 * k, top), (lx1 - 6 * k, top), (pe1 + 20 * k, chao - alt * .3), (pe2 - 20 * k, chao - alt * .3)]
    s.append("".join(alfinete(a, b, MARINHO if i % 2 else AMARELO, 5 * k) for i, (a, b) in enumerate(js)))
    if carga:
        cx = lx1 - 40 * k
        cy = top + 140 * k
        s.append(barbante(f"M{cx} {top + 6 * k} L{cx} {cy - 30 * k}", BARB, 2.2 * k))
        s.append(fino(f'<path d="M{cx} {cy - 30 * k} q-8 10 0 16 q8 6 6 -4" stroke="{SEPIA}" stroke-width="{2.6 * k}" fill="none"/>'))
        s.append(barbante(f"M{cx} {cy - 18 * k} L{cx - 44 * k} {cy} M{cx} {cy - 18 * k} L{cx + 44 * k} {cy}", BARB, 1.6 * k))
        s.append(conteiner(cx - 60 * k, cy, 120 * k, 54 * k, AZUL_ESC, 4))
    return "".join(s)


def conteiner(x, y, w, h, cor, alt=3):
    nerv = "".join(f'<rect x="{x + 6 + i * (w - 12) / 9:.1f}" y="{y + 4}" width="{(w - 12) / 18:.1f}" height="{h - 8}" fill="{mix(cor, SEPIA, .3)}" opacity=".55"/>' for i in range(10))
    return camada(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cor}"/>' + nerv
                  + f'<rect x="{x}" y="{y}" width="{w}" height="{h * .12:.1f}" fill="{mix(cor, CARTA, .25)}"/>', alt, "kra")


def armazem(x, base, w=330, h=220, numero="3"):
    """Armazém do cais em papelão: parede de chapa ondulada, telhado azul-marinho em arco, portão aberto com caixas."""
    s = []
    topo = base - h
    parede = f'<rect x="{x}" y="{topo}" width="{w}" height="{h}" fill="{KRAFT}"/>'
    chapas = "".join(f'<rect x="{x + 6 + i * 14}" y="{topo + 6}" width="5" height="{h - 6}" fill="{KRAFT_ESC}" opacity=".35"/>' for i in range(int(w / 14)))
    s.append(camada(parede + chapas, 2, "kra"))
    telhado = f"M{x - 18} {topo + 6} C{x + w * .25} {topo - 70} {x + w * .75} {topo - 70} {x + w + 18} {topo + 6} L{x + w + 18} {topo + 22} L{x - 18} {topo + 22}Z"
    s.append(camada(p(telhado, MARINHO) + "".join(f'<path d="M{x + w * f:.0f} {topo - 46 + abs(f - .5) * 80:.0f} L{x + w * f:.0f} {topo + 20}" stroke="{AZUL_ESC}" stroke-width="3"/>' for f in (.12, .28, .44, .6, .76, .9)), 3))
    # borda do papelão mostrando as ondinhas, onde o telhado foi cortado
    s.append(borda_papelao(x - 18, topo + 22, w + 36, 9, seed=3))
    porta_x = x + w * .3
    s.append(camada(f'<rect x="{porta_x}" y="{base - 130}" width="{w * .4}" height="130" fill="{mix(MARINHO, SEPIA, .4)}"/>', 1))
    s.append(conteiner(porta_x + 14, base - 46, 54, 46, AMARELO, 2))
    s.append(conteiner(porta_x + 74, base - 70, 40, 70, AZUL, 2))
    # etiqueta de papel com o nome, colada torta (a cola aparece)
    s.append(cola(x + w * .5, topo + 52, 70, 20))
    s.append(f'<g transform="rotate(-2.5 {x + w * .5} {topo + 50})">' + camada(
        f'<rect x="{x + w * .5 - 78}" y="{topo + 32}" width="156" height="40" fill="{CREME}"/>'
        f'<text x="{x + w * .5}" y="{topo + 61}" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="25" fill="{MARINHO}">ARMAZÉM {numero}</text>', 3) + "</g>")
    return "".join(s)


def terminal(x, base, w=300, h=190):
    """Terminal de passageiros com o balcão: toldo listrado, guichê aberto com a placa, fila de bancos."""
    s = []
    topo = base - h
    s.append(camada(f'<rect x="{x}" y="{topo}" width="{w}" height="{h}" fill="{CREME}"/>'
                    f'<rect x="{x}" y="{topo}" width="{w}" height="22" fill="{AZUL}"/>', 2))
    s.append(camada(f'<path d="M{x - 12} {topo - 20} L{x + w / 2} {topo - 64} L{x + w + 12} {topo - 20} L{x + w + 12} {topo} L{x - 12} {topo}Z" fill="{MARINHO}"/>', 3))
    # guichê: janela com o balcão
    gx = x + 40
    s.append(camada(f'<rect x="{gx}" y="{topo + 50}" width="{w - 80}" height="76" fill="{mix(MARINHO, SEPIA, .35)}"/>', 1))
    # toldo listrado amarelo e creme, recortado em festão
    tw = w - 50
    tx = x + 25
    lis = "".join(f'<rect x="{tx + i * tw / 8:.1f}" y="{topo + 34}" width="{tw / 16:.1f}" height="30" fill="{CREME}"/>' for i in range(8))
    fest = "".join(f'<path d="M{tx + i * tw / 8:.1f} {topo + 64} q{tw / 16:.1f} 16 {tw / 8:.1f} 0Z" fill="{AMARELO if i % 2 == 0 else CREME}"/>' for i in range(8))
    s.append(camada(f'<rect x="{tx}" y="{topo + 34}" width="{tw}" height="30" fill="{AMARELO}"/>' + lis + fest, 3))
    # balcão
    s.append(camada(f'<rect x="{gx - 10}" y="{topo + 120}" width="{w - 60}" height="16" fill="{KRAFT}"/>', 3, "kra"))
    s.append(borda_papelao(gx - 10, topo + 136, w - 60, 7, seed=8))
    s.append(f'<g transform="rotate(1.8 {x + w / 2} {topo + 11})">' + camada(
        f'<text x="{x + w / 2}" y="{topo + 18}" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="17" letter-spacing="3" fill="{CREME}">TERMINAL</text>', 1) + "</g>")
    # porta
    s.append(camada(f'<rect x="{x + w - 66}" y="{base - 52}" width="40" height="52" fill="{MARINHO}"/>', 1))
    return "".join(s)


def capitania(x, base, k=1.0):
    """Capitania dos portos: casinha branca de telhado azul com o mastro e a bandeira amarela."""
    s = []
    w, h = 130 * k, 80 * k
    s.append(camada(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{CREME}"/>'
                    + "".join(f'<rect x="{x + 16 * k + i * 38 * k}" y="{base - h + 22 * k}" width="{20 * k}" height="{24 * k}" fill="{AZUL_ESC}"/>' for i in range(3)), 2))
    s.append(camada(f'<path d="M{x - 10 * k} {base - h} L{x + w / 2} {base - h - 44 * k} L{x + w + 10 * k} {base - h}Z" fill="{MARINHO}"/>', 3))
    mx = x + w + 30 * k
    s.append(fino(f'<rect x="{mx}" y="{base - h - 90 * k}" width="{4 * k}" height="{h + 90 * k}" fill="{SEPIA}"/>'))
    s.append(camada(f'<path d="M{mx + 4 * k} {base - h - 88 * k} L{mx + 52 * k} {base - h - 76 * k} L{mx + 4 * k} {base - h - 62 * k}Z" fill="{AMARELO}"/>', 2))
    return "".join(s)


def barco(x, y, k=1.0):
    """Barca de passageiros: casco azul-marinho, cabine creme com janelinhas, chaminé amarela."""
    s = []
    casco = f"M{x} {y} L{x + 300 * k} {y} C{x + 290 * k} {y + 30 * k} {x + 270 * k} {y + 50 * k} {x + 240 * k} {y + 56 * k} L{x + 30 * k} {y + 56 * k} C{x + 16 * k} {y + 40 * k} {x + 6 * k} {y + 20 * k} {x} {y}Z"
    s.append(camada(f'<rect x="{x + 60 * k}" y="{y - 70 * k}" width="{170 * k}" height="{72 * k}" fill="{CREME}"/>'
                    + "".join(f'<rect x="{x + 74 * k + i * 30 * k}" y="{y - 56 * k}" width="{18 * k}" height="{18 * k}" rx="{9 * k}" fill="{AZUL}"/>' for i in range(5))
                    + f'<rect x="{x + 150 * k}" y="{y - 112 * k}" width="{30 * k}" height="{44 * k}" fill="{AMARELO}"/>'
                    + f'<rect x="{x + 150 * k}" y="{y - 112 * k}" width="{30 * k}" height="{9 * k}" fill="{MARINHO}"/>', 2))
    s.append(camada(p(casco, MARINHO) + f'<rect x="{x + 10 * k}" y="{y + 10 * k}" width="{284 * k}" height="{6 * k}" fill="{AMARELO}"/>', 3))
    return "".join(s)


def cais(x0, x1, topo, alt=56, frente=16, estacas=True):
    """Laje do cais em papelão: tampo com tábuas riscadas, a borda cortada com as ondinhas, estacas na água."""
    s = []
    if estacas:
        est = "".join(f'<rect x="{x}" y="{topo + alt}" width="22" height="120" fill="{KRAFT_ESC}"/>' for x in range(x0 + 40, x1, 150))
        s.append(camada(est, 1, "kra"))
    tampo = f'<rect x="{x0}" y="{topo}" width="{x1 - x0}" height="{alt}" fill="{KRAFT}"/>'
    tabuas = "".join(f'<line x1="{x0}" y1="{topo + 8 + i * 12}" x2="{x1}" y2="{topo + 8 + i * 12}" stroke="{KRAFT_ESC}" stroke-width="1.2" opacity=".5"/>' for i in range(int(alt / 12)))
    s.append(camada(tampo + tabuas, 3, "kra"))
    s.append(borda_papelao(x0, topo + alt, x1 - x0, frente, seed=11))
    return "".join(s)


def cabeco(x, y, k=1.0):
    return camada(f'<rect x="{x - 9 * k}" y="{y - 22 * k}" width="{18 * k}" height="{22 * k}" fill="{MARINHO}"/>'
                  f'<ellipse cx="{x}" cy="{y - 22 * k}" rx="{14 * k}" ry="{6 * k}" fill="{MARINHO}"/>', 3)


def canto_amassado(x, y, w, h):
    """Canto do papelão amassado: a dobra levantada com o vinco e a sombra por baixo."""
    return (f'<path d="M{x + w} {y} L{x + w} {y + h} L{x} {y + h}Z" fill="#17202e" opacity=".25" filter="url(#sombra)"/>'
            + camada(p(f"M{x + w} {y} L{x + w * .2} {y + h * .9} L{x} {y + h} L{x + w * .15} {y + h * .3}Z", KRAFT_CLARO)
                     + f'<path d="M{x + w} {y} L{x + w * .2} {y + h * .9}" stroke="{KRAFT_ESC}" stroke-width="1.4" opacity=".7"/>', 2, "kra"))


def sol(x, y, k=1.0):
    raios = ""
    for i in range(14):
        a = math.radians(i * 360 / 14 + 6)
        r0, r1, wd = 54 * k, (86 if i % 2 else 100) * k, .16
        raios += (f"M{x + math.cos(a - wd) * r0:.1f} {y + math.sin(a - wd) * r0:.1f} L{x + math.cos(a) * r1:.1f} {y + math.sin(a) * r1:.1f} "
                  f"L{x + math.cos(a + wd) * r0:.1f} {y + math.sin(a + wd) * r0:.1f}Z ")
    return (camada(p(raios, AMARELO_ESC), 1) + camada(f'<circle cx="{x}" cy="{y}" r="{60 * k}" fill="{AMARELO}"/>', 2)
            + camada(f'<circle cx="{x}" cy="{y}" r="{40 * k}" fill="{mix(AMARELO, CREME, .3)}"/>', 1)
            + alfinete(x + 92 * k, y + 30 * k, MARINHO, 6))


def gaivota(x, y, k=1.0):
    """Gaivota de papel dobrado pendurada por linha."""
    d = f"M{x - 34 * k} {y} C{x - 22 * k} {y - 16 * k} {x - 8 * k} {y - 12 * k} {x} {y + 2 * k} C{x + 8 * k} {y - 12 * k} {x + 22 * k} {y - 16 * k} {x + 34 * k} {y} C{x + 20 * k} {y - 6 * k} {x + 8 * k} {y - 2 * k} {x} {y + 8 * k} C{x - 8 * k} {y - 2 * k} {x - 20 * k} {y - 6 * k} {x - 34 * k} {y}Z"
    return f'<line x1="{x}" y1="0" x2="{x}" y2="{y}" stroke="{BARB}" stroke-width="1.2"/>' + camada(p(d, CREME) + p(f"M{x - 2 * k} {y + 4 * k} L{x + 6 * k} {y + 6 * k} L{x - 2 * k} {y + 8 * k}Z", AMARELO_ESC), 3)


def peixe(x, y, k=1.0, ang=-30, cor=None):
    cor = cor or mix(CINZA, AZUL_CLARO, .4)
    d = f"M{x - 30 * k} {y} C{x - 14 * k} {y - 14 * k} {x + 14 * k} {y - 12 * k} {x + 26 * k} {y} C{x + 14 * k} {y + 10 * k} {x - 14 * k} {y + 12 * k} {x - 30 * k} {y}Z M{x - 26 * k} {y} L{x - 44 * k} {y - 12 * k} L{x - 42 * k} {y + 12 * k}Z"
    return f'<g transform="rotate({ang} {x} {y})">' + camada(p(d, cor) + f'<circle cx="{x + 16 * k}" cy="{y - 3 * k}" r="{2.2 * k}" fill="{SEPIA}"/>', 3) + "</g>"


def barquinho(x, y, k=1.0, cor=None):
    """Barquinho de papel dobrado (origami), com as dobras marcadas."""
    cor = cor or AMARELO
    casco = f"M{x - 60 * k} {y - 20 * k} L{x + 60 * k} {y - 20 * k} L{x + 40 * k} {y + 10 * k} L{x - 40 * k} {y + 10 * k}Z"
    vela = f"M{x - 34 * k} {y - 20 * k} L{x} {y - 74 * k} L{x + 34 * k} {y - 20 * k}Z"
    return camada(p(vela, mix(cor, CREME, .3)) + f'<path d="M{x} {y - 74 * k} L{x} {y - 20 * k}" stroke="{AMARELO_ESC}" stroke-width="1.2" opacity=".6"/>', 2) + camada(p(casco, cor) + f'<path d="M{x - 40 * k} {y + 10 * k} L{x - 20 * k} {y - 20 * k} M{x + 40 * k} {y + 10 * k} L{x + 20 * k} {y - 20 * k}" stroke="{AMARELO_ESC}" stroke-width="1.2" opacity=".6"/>', 3)


def coqueiro(x, y, k=1.0, seed=1):
    """Coqueiro de papel: tronco de tiras de kraft e folhas recortadas em franja."""
    r = random.Random(seed)
    tronco = f"M{x - 4 * k} {y} C{x - 2 * k} {y - 30 * k} {x + 6 * k} {y - 50 * k} {x + 10 * k} {y - 70 * k} L{x + 16 * k} {y - 69 * k} C{x + 12 * k} {y - 48 * k} {x + 6 * k} {y - 28 * k} {x + 5 * k} {y}Z"
    folhas = ""
    tx, ty = x + 13 * k, y - 70 * k
    for a in (-160, -125, -90, -55, -20, 15):
        import math as _m
        ra = _m.radians(a + r.uniform(-8, 8)); L = 34 * k
        ex, ey = tx + _m.cos(ra) * L, ty + _m.sin(ra) * L * .7 + 10 * k
        folhas += f"M{tx:.1f} {ty:.1f} Q{(tx + ex) / 2:.1f} {min(ty, ey) - 14 * k:.1f} {ex:.1f} {ey:.1f} Q{(tx + ex) / 2:.1f} {min(ty, ey) - 4 * k:.1f} {tx:.1f} {ty + 4 * k:.1f}Z "
    return camada(p(tronco, KRAFT_ESC), 2, "kra") + camada(p(franja(folhas, 2.2 * k, 5, seed), mix(AZUL_ESC, KRAFT_ESC, .35)), 3)


def mesa_base(w, h, y):
    """A borda da base de papelão da maquete e a mesa embaixo (com a outra carta náutica)."""
    s = [f'<rect x="0" y="{y + 16}" width="{w}" height="{h - y}" fill="{mix(CARTA, KRAFT, .25)}"/>']
    s.append(f'<g filter="url(#imp)" stroke="{MARINHO}" opacity=".35">' + "".join(f'<line x1="{x}" y1="{y + 16}" x2="{x + (x - w / 2) * .25:.0f}" y2="{h}" stroke-width="1"/>' for x in range(0, w + 1, 120)) + "</g>")
    s.append(f'<rect x="0" y="{y + 16}" width="{w}" height="18" fill="#17202e" opacity=".28" filter="url(#sombra)"/>')
    s.append(borda_papelao(-10, y, w + 20, 16, seed=21))
    return "".join(s)


def porto(w=1600, h=1000, com_bichos=True, celular=False):
    """A maquete inteira. No celular (800x1400) a mesma maquete recomposta na vertical."""
    s = []
    # 1. a carta náutica da baía pregada atrás, como céu do diorama
    terra = [f"M-20 {h * .12} C{w * .08} {h * .1} {w * .16} {h * .2} {w * .13} {h * .3} C{w * .1} {h * .38} {w * .02} {h * .4} -20 {h * .42}Z",
             f"M{w + 20} {h * .2} C{w * .93} {h * .2} {w * .88} {h * .28} {w * .9} {h * .36} C{w * .92} {h * .42} {w * .97} {h * .42} {w + 20} {h * .44}Z"]
    s.append(carta_nautica(w, h, seed=5, terra=terra, rosa=(w * .36, h * .13, 50 if not celular else 44, MARINHO, -8), grade=120, sondagens=70))
    # título de carta no canto
    s.append(f'<g filter="url(#imp)" font-family="Fraunces" fill="{SEPIA}"><text x="{w * .5}" y="{h * .06:.0f}" text-anchor="middle" font-weight="800" font-size="{20 if not celular else 18}" letter-spacing="4" opacity=".7">BAÍA DE LUMA</text>'
             f'<text x="{w * .5}" y="{h * .06 + 20:.0f}" text-anchor="middle" font-weight="600" font-size="12" letter-spacing="2" opacity=".6">sondagens em metros</text></g>')
    s.append(fita(-10, 18, 120, 28, -24, seed=1) + fita(w - 110, 16, 120, 28, 22, seed=2))
    # sol de papel amarelo com os raios recortados, alfinetado na ponta de um raio
    sx, sy = (w * .7, h * .13) if not celular else (w * .78, h * .1)
    s.append(sol(sx, sy, 1.0 if not celular else .8))
    # nuvens penduradas por linha
    for gx, gy, gk in (((w * .47, h * .2, 1.7), (w * .55, h * .27, 1.2)) if not celular else ((w * .5, h * .2, 1.4),)):
        s.append(gaivota(gx, gy, gk))
    for cx, cy, k, sd in ((w * .18, h * .16, 1.0, 1), (w * .6, h * .1, .8, 2)) if not celular else ((w * .25, h * .08, .8, 1),):
        s.append(f'<line x1="{cx}" y1="0" x2="{cx}" y2="{cy - 40 * k}" stroke="{BARB}" stroke-width="1.4"/>')
        s.append(camada(p(nuvem(cx, cy, k), CREME), 3))
    if celular:
        s.append(_porto_celular(w, h, com_bichos))
        return "".join(s)
    # a rota do dia marcada na carta com barbante e alfinetes (capitania -> canal -> terminal -> farol), com bandeirinhas numeradas
    pts = [(150, 330), (400, 232), (640, 196), (960, 214), (1240, 250), (1392, 206)]
    s.append(barbante("M" + " L".join(f"{x} {y}" for x, y in pts), BARB, 2.4))
    for i, (x, y) in enumerate(pts):
        s.append(camada(f'<path d="M{x} {y} L{x} {y - 34} L{x + 26} {y - 27} L{x} {y - 20}" fill="{AMARELO if i % 2 == 0 else CREME}"/>'
                        f'<text x="{x + 9}" y="{y - 23}" font-family="Fraunces" font-weight="800" font-size="11" fill="{MARINHO}">{i + 1}</text>', 1))
        s.append(alfinete(x, y, MARINHO if i % 2 == 0 else AMARELO, 6))
    # 2. morros de papelão ao fundo
    morro = f"M-20 560 C120 470 260 440 420 470 C560 500 640 440 800 450 C980 460 1100 420 1260 400 C1400 380 1500 420 1620 440 L1620 620 L-20 620Z"
    s.append(camada(p(morro, KRAFT_CLARO), 1, "kra"))
    s.append(pinceladas(60, 470, 500, 70, mix(AMARELO, KRAFT_CLARO, .3), n=4, seed=3, opac=.6))
    s.append(pinceladas(1180, 410, 380, 60, mix(AMARELO, KRAFT_CLARO, .3), n=3, seed=4, opac=.6))
    s.append(capitania(80, 480, .9))
    s.append(farol(1430, 430, 240, 1.0))
    # 3. prédios
    s.append(armazem(220, 600))
    s.append(terminal(1060, 600))
    # 4. a água: faixas de papel azul com o recorte das ondas, a barca entre elas
    s.append(camada(p(faixa_agua(-20, 1620, 660, 1020, MARINHO, 6, 90, 1), MARINHO), 1))
    s.append(camada(p(faixa_agua(-20, 1620, 740, 1020, AZUL_ESC, 12, 80, 2), AZUL_ESC), 2))
    s.append(barco(1040, 760, 1.0))
    s.append(camada(p(faixa_agua(-20, 1620, 808, 1020, AZUL, 14, 70, 3), AZUL), 3))
    s.append(pinceladas(100, 830, 1400, 60, mix(AZUL, CREME, .4), n=4, seed=7, larg=6, ang=0, opac=.55))
    s.append(camada(p(faixa_agua(-20, 1620, 900, 1020, mix(AZUL, AZUL_CLARO, .5), 12, 60, 4), mix(AZUL, AZUL_CLARO, .5)), 4))
    s.append(pinceladas(60, 920, 1500, 60, CREME, n=3, seed=8, larg=5, ang=0, opac=.5))
    s.append(peixe(330, 880, 1.0, -35) + peixe(390, 846, .8, -60, mix(AMARELO_ESC, CINZA, .4)))
    s.append(barquinho(760, 900, .9))
    # boia
    s.append(camada(f'<path d="M520 820 L540 770 L560 820Z" fill="{AMARELO}"/><rect x="528" y="788" width="24" height="8" fill="{MARINHO}"/>', 3))
    # 5. guindaste sobre o cais
    s.append(guindaste(760, 610, 340, 270))
    # 6. o cais (do armazém até o terminal)
    s.append(cais(-20, 1620, 600, 50, 15))
    s.append(cabeco(140, 606) + cabeco(980, 606) + cabeco(1480, 606))
    # caixas e contêineres empilhados no cais
    s.append(conteiner(560, 552, 90, 50, AMARELO, 3) + conteiner(574, 506, 70, 46, MARINHO, 3))
    # 8. os bichos no cais
    if com_bichos:
        s.append(por(bichos.iara("corpo"), 450, 618, .6))
        s.append(por(bichos.otter("corpo"), 850, 620, .78))
        s.append(por(bichos.davi("corpo"), 1250, 618, .7))
    # 9. defeitos da maquete: fita segurando a água, cola, canto amassado
    s.append(mesa_base(w, h, 952))
    s.append(fita(30, 930, 110, 26, 6, seed=3) + fita(1460, 932, 120, 26, -8, seed=4))
    s.append(cola(1018, 612, 22, 6) + cola(214, 598, 18, 5))
    s.append(canto_amassado(w - 90, 882, 90, 70))
    return "".join(s)


def _porto_celular(w, h, com_bichos):
    """Maquete no celular (800x1400): farol e armazém atrás, guindaste no meio, cais com os bichos e a água embaixo."""
    s = []
    morro = f"M-20 640 C120 560 260 540 400 560 C560 580 680 520 820 520 L820 760 L-20 760Z"
    s.append(camada(p(morro, KRAFT_CLARO), 1, "kra"))
    s.append(pinceladas(40, 560, 360, 60, mix(AMARELO, KRAFT_CLARO, .3), n=3, seed=3, opac=.6))
    s.append(farol(660, 560, 220, .9))
    s.append(armazem(30, 840, 300, 210))
    s.append(terminal(470, 840, 300, 180))
    s.append(camada(p(faixa_agua(-20, 820, 900, 1420, MARINHO, 6, 80, 1), MARINHO), 1))
    s.append(camada(p(faixa_agua(-20, 820, 1000, 1420, AZUL_ESC, 12, 70, 2), AZUL_ESC), 2))
    s.append(barco(420, 1030, .9))
    s.append(camada(p(faixa_agua(-20, 820, 1080, 1420, AZUL, 14, 60, 3), AZUL), 3))
    s.append(pinceladas(40, 1110, 720, 60, mix(AZUL, CREME, .4), n=3, seed=7, larg=6, ang=0, opac=.55))
    s.append(camada(p(faixa_agua(-20, 820, 1200, 1420, mix(AZUL, AZUL_CLARO, .5), 12, 60, 4), mix(AZUL, AZUL_CLARO, .5)), 4))
    s.append(pinceladas(30, 1230, 740, 60, CREME, n=3, seed=8, larg=5, ang=0, opac=.5))
    s.append(guindaste(330, 850, 330, 260, .9))
    s.append(cais(-20, 820, 840, 50, 15))
    s.append(cabeco(60, 846) + cabeco(760, 846))
    pts = [(560, 980), (600, 700), (420, 560), (180, 690)]
    s.append(barbante("M" + " L".join(f"{x} {y}" for x, y in pts), BARB, 2.4))
    s.append("".join(alfinete(x, y, AMARELO if i % 2 == 0 else MARINHO, 7) for i, (x, y) in enumerate(pts)))
    if com_bichos:
        s.append(por(bichos.iara("corpo"), 160, 858, .46))
        s.append(por(bichos.davi("corpo"), 650, 858, .55))
    s.append(peixe(160, 1170, .9, -35) + barquinho(330, 1290, .8))
    s.append(mesa_base(w, h, 1350))
    s.append(fita(20, 1326, 110, 26, 6, seed=3) + fita(680, 1330, 120, 26, -8, seed=4))
    s.append(canto_amassado(w - 80, 1280, 80, 64))
    return "".join(s)
