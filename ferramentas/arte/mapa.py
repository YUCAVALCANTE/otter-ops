"""O mapa do porto de Luma: a carta náutica da baía aberta na mesa, com as 12 peças da maquete (predios.py) em pé
sobre ela e a rota de barbante entre alfinetes ligando um lugar ao outro. A baía corta o mapa no meio: a rota
atravessa a água de barca (barbante tracejado). Os pontos devolvidos são os alfinetes da rota (onde o jogo põe o rótulo)."""
import random
from material import (camada, fino, p, mix, alfinete, barbante, fita, guache, pinceladas, rosa_dos_ventos, carta_nautica,
                      MARINHO, AZUL, AMARELO, KRAFT, CARTA, SEPIA, KRAFT_ESC, KRAFT_CLARO, AZUL_CLARO, AZUL_ESC, AMARELO_ESC, CREME, CINZA)
import predios
from cena import barco, barquinho, peixe, gaivota, coqueiro, BARB

TERRA = mix(AMARELO, CARTA, .6)


def _predio(n, x, y, k=.82):
    """A peça n com a base logo acima do alfinete (x, y)."""
    return f'<g transform="translate({x - 100 * k:.1f} {y - 186 * k:.1f}) scale({k})">{predios.PREDIOS[n]()}</g>'


def _rota(pts, agua=None):
    """Barbante de alfinete em alfinete; os trechos sobre a água vão tracejados (rota da barca)."""
    s = []
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + (14 if i % 2 else -14)
        d = f"M{x0} {y0} Q{mx} {my} {x1} {y1}"
        if agua and i == agua:
            s.append(f'<path d="{d}" stroke="{CREME}" stroke-width="3" stroke-dasharray="10 9" fill="none" stroke-linecap="round" filter="url(#barb)"/>')
        else:
            s.append(barbante(d, BARB, 3))
    return "".join(s)


def _cartela(x, y, w, h, titulo, sub):
    return (camada(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{CREME}"/>'
                   f'<rect x="{x + 6}" y="{y + 6}" width="{w - 12}" height="{h - 12}" fill="none" stroke="{MARINHO}" stroke-width="1.4"/>', 2)
            + f'<text x="{x + w / 2}" y="{y + h * .5}" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="{h * .3:.0f}" letter-spacing="3" fill="{MARINHO}">{titulo}</text>'
            + f'<text x="{x + w / 2}" y="{y + h * .78}" text-anchor="middle" font-family="Fraunces" font-weight="600" font-size="{h * .15:.0f}" letter-spacing="1.5" fill="{SEPIA}">{sub}</text>')


def _escala(x, y):
    s = "".join(f'<rect x="{x + i * 30}" y="{y}" width="30" height="7" fill="{SEPIA if i % 2 == 0 else CREME}" stroke="{SEPIA}" stroke-width="1"/>' for i in range(5))
    return f'<g filter="url(#imp)">{s}<text x="{x}" y="{y + 22}" font-family="Fraunces" font-weight="600" font-size="12" fill="{SEPIA}">0</text><text x="{x + 150}" y="{y + 22}" text-anchor="end" font-family="Fraunces" font-weight="600" font-size="12" fill="{SEPIA}">500 m</text></g>'


def mapa_computador():
    W, H = 1600, 1294
    pc = [[12.77, 28.16], [12.77, 55.13], [12.77, 82.11], [34.26, 82.11], [34.26, 55.13], [34.26, 28.16], [64.26, 28.16], [64.26, 55.13], [64.26, 82.11], [87.23, 82.11], [87.23, 55.13], [87.23, 28.16]]
    pts = [(round(x / 100 * W), round(y / 100 * H)) for x, y in pc]
    # a baía entra pelo meio, de cima a baixo (o mar fica embaixo)
    esq = f"M-20 -20 L{W * .47:.0f} -20 C{W * .45:.0f} 200 {W * .43:.0f} 420 {W * .455:.0f} 640 C{W * .47:.0f} 860 {W * .44:.0f} 1080 {W * .45:.0f} {H + 20} L-20 {H + 20}Z"
    dir_ = f"M{W + 20} -20 L{W * .55:.0f} -20 C{W * .565:.0f} 220 {W * .58:.0f} 440 {W * .555:.0f} 660 C{W * .535:.0f} 880 {W * .565:.0f} 1100 {W * .55:.0f} {H + 20} L{W + 20} {H + 20}Z"
    s = [carta_nautica(W, H, seed=8, terra=[esq, dir_], cor_terra=TERRA, grade=130, sondagens=40, rosa=None)]
    s.insert(0, f'<rect width="{W}" height="{H}" fill="{CARTA}"/>')
    agua = f'<path d="M{W * .4:.0f} -20 L{W * .6:.0f} -20 L{W * .6:.0f} {H + 20} L{W * .4:.0f} {H + 20}Z" fill="{mix(AZUL_CLARO, CARTA, .35)}"/>'
    s.append(agua)
    for d in (esq, dir_):
        s.append(f'<path d="{d}" fill="none" stroke="{AZUL}" stroke-width="30" opacity=".35"/>')
        s.append(f'<path d="{d}" fill="{TERRA}" stroke="{SEPIA}" stroke-width="1.6"/>')
    # relevo da terra: poucas manchas de guache amarelo
    s.append(pinceladas(40, 120, 600, 1000, mix(AMARELO, CARTA, .25), n=5, seed=2, larg=40, opac=.25, ang=-4))
    s.append(pinceladas(930, 120, 620, 1000, mix(AMARELO, CARTA, .25), n=5, seed=3, larg=40, opac=.25, ang=4))
    # grade da carta por cima da terra também
    s.append(f'<g stroke="{MARINHO}" opacity=".22">' + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke-width=".8"/>' for x in range(130, W, 130)) + "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke-width=".8"/>' for y in range(130, H, 130)) + "</g>")
    # água da baía: pinceladas de guache azul na vertical, que não cobrem tudo
    s.append(guache("".join(f'<path d="M{x} 60 Q{x + 18} {H / 2} {x - 6} {H - 60}" stroke="{AZUL}" stroke-width="10" fill="none" stroke-linecap="round"/>' for x in (740, 790, 840, 880)), .4))
    s.append(rosa_dos_ventos(W * .5, H * .1, 56, MARINHO, -6))
    r = random.Random(4)
    s.append(f'<g font-family="Fraunces" font-style="italic" font-weight="600" fill="{MARINHO}" opacity=".5">' + "".join(f'<text x="{r.uniform(690, 880):.0f}" y="{r.uniform(220, 1120):.0f}" font-size="14">{r.choice(["4", "6", "7", "9", "11", "12"])}</text>' for _ in range(16)) + "</g>")
    for i, (x, y) in enumerate(((60, 640), (110, 1130), (250, 300), (560, 1150), (430, 690), (1080, 650), (1530, 640), (1480, 1150), (1050, 1150), (1200, 300))):
        s.append(coqueiro(x, y, 1.1, seed=i))
    s.append(f'<g stroke="{SEPIA}" stroke-width="1.4" stroke-dasharray="6 5" fill="none" opacity=".45"><path d="M0 470 C200 440 400 520 640 470"/><path d="M960 820 C1150 860 1350 790 1600 830"/></g>')
    s.append(barco(705, 760, .6))
    s.append(barquinho(800, 1060, .7))
    s.append(peixe(760, 560, .8, -40))
    s.append(_cartela(560, 1160, 480, 100, "BAÍA DE LUMA", "carta do porto · sondagens em metros"))
    s.append(_escala(1240, 1230))
    s.append(fita(-10, 14, 130, 30, -18, seed=1) + fita(W - 120, 14, 130, 30, 16, seed=2) + fita(-10, H - 50, 130, 30, 14, seed=3) + fita(W - 120, H - 48, 130, 30, -12, seed=4))
    s.append(_rota(pts, agua=5))
    for i, (x, y) in enumerate(pts):
        s.append(_predio(i + 1, x, y - 20))
    s.append("".join(alfinete(x, y, AMARELO if i < 6 else MARINHO, 9) for i, (x, y) in enumerate(pts)))
    return "".join(s), (0, 0, W, H), {i + 1: pt for i, pt in enumerate(pts)}


def mapa_celular():
    W, H = 800, 1871
    cel = [[17.44, 15.13], [50.0, 15.13], [82.56, 15.13], [82.56, 37.72], [50.0, 37.72], [17.44, 37.72], [17.44, 67.76], [50.0, 67.76], [82.56, 67.76], [82.56, 90.79], [50.0, 90.79], [17.44, 90.79]]
    pts = [(round(x / 100 * W), round(y / 100 * H)) for x, y in cel]
    cima = f"M-20 -20 L{W + 20} -20 L{W + 20} {H * .47:.0f} C600 {H * .45:.0f} 420 {H * .5:.0f} 200 {H * .465:.0f} C120 {H * .455:.0f} 40 {H * .47:.0f} -20 {H * .48:.0f}Z"
    baixo = f"M-20 {H + 20} L{W + 20} {H + 20} L{W + 20} {H * .555:.0f} C620 {H * .54:.0f} 420 {H * .575:.0f} 220 {H * .55:.0f} C120 {H * .54:.0f} 40 {H * .56:.0f} -20 {H * .555:.0f}Z"
    s = [carta_nautica(W, H, seed=9, terra=[cima, baixo], cor_terra=TERRA, grade=120, sondagens=26)]
    s.insert(0, f'<rect width="{W}" height="{H}" fill="{CARTA}"/>')
    s.append(f'<rect x="-20" y="{H * .42:.0f}" width="{W + 40}" height="{H * .18:.0f}" fill="{mix(AZUL_CLARO, CARTA, .35)}"/>')
    for d in (cima, baixo):
        s.append(f'<path d="{d}" fill="none" stroke="{AZUL}" stroke-width="26" opacity=".35"/>')
        s.append(f'<path d="{d}" fill="{TERRA}" stroke="{SEPIA}" stroke-width="1.6"/>')
    s.append(pinceladas(30, 80, 740, 700, mix(AMARELO, CARTA, .25), n=4, seed=2, larg=40, opac=.25, ang=-3))
    s.append(pinceladas(30, 1100, 740, 700, mix(AMARELO, CARTA, .25), n=4, seed=3, larg=40, opac=.25, ang=3))
    s.append(f'<g stroke="{MARINHO}" opacity=".22">' + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke-width=".8"/>' for x in range(120, W, 120)) + "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke-width=".8"/>' for y in range(120, H, 120)) + "</g>")
    s.append(pinceladas(60, 900, 680, 110, AZUL, n=4, seed=5, larg=8, ang=0, opac=.4))
    s.append(barco(520, 960, .5) + barquinho(150, 990, .55))
    for i, (x, y) in enumerate(((60, 520), (740, 560), (380, 820), (60, 1300), (740, 1290), (400, 1560))):
        s.append(coqueiro(x, y, .9, seed=i))
    s.append(rosa_dos_ventos(W * .86, H * .515, 34, MARINHO, -6))
    s.append(fita(-10, 10, 110, 26, -18, seed=1) + fita(W - 100, 10, 110, 26, 16, seed=2))
    s.append(_rota(pts, agua=5))
    for i, (x, y) in enumerate(pts):
        s.append(_predio(i + 1, x, y - 18, .7))
    s.append("".join(alfinete(x, y, AMARELO if i < 6 else MARINHO, 8) for i, (x, y) in enumerate(pts)))
    return "".join(s), (0, 0, W, H), {i + 1: pt for i, pt in enumerate(pts)}
