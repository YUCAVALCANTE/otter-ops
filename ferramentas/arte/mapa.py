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


# geometria comum: quatro faixas de terra (uma por parte), três lugares em cada, na ordem de leitura (01 02 03 na
# primeira faixa, 04 05 06 na segunda...). Entre as faixas corre um canal da baía; a rota passa de uma faixa para a
# outra de barca (barbante tracejado com a barca em cima), sempre da direita de uma para a esquerda da seguinte.
FAIXA, CANAL, MARGEM = 330, 92, 26
XS = (.27, .56, .85)          # computador: a margem da esquerda fica para a etiqueta da parte
XS_CEL = (.18, .5, .82)


def _geometria(W, xs):
    H = MARGEM * 2 + FAIXA * 4 + CANAL * 3
    faixas = [MARGEM + i * (FAIXA + CANAL) for i in range(4)]
    pts = []
    for i, y0 in enumerate(faixas):
        for x in xs:
            pts.append((round(x * W), y0 + 236))
    return H, faixas, pts


def _rota_portos(pts, faixas, W, larg):
    """Barbante de alfinete em alfinete dentro da faixa; entre as faixas, a barca: o fio desce pela direita até o canal,
    corre tracejado na água e sobe (ou desce) pela esquerda até o primeiro lugar da faixa seguinte."""
    s = []
    corda = mix(KRAFT_ESC, SEPIA, .25)
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        if (i + 1) % 3:
            s.append(barbante(f"M{x0} {y0} Q{(x0 + x1) / 2} {y0 + (10 if i % 2 else -10)} {x1} {y1}", corda, larg))
        else:
            k = i // 3
            yc = faixas[k] + FAIXA + CANAL / 2
            xd, xe = x0 + W * .07, x1 - W * .1
            s.append(barbante(f"M{x0} {y0} Q{xd} {y0} {xd} {faixas[k] + FAIXA - 8}", corda, larg))
            s.append(f'<path d="M{xd} {faixas[k] + FAIXA - 8} Q{xd} {yc} {xd - 40} {yc} L{xe + 40} {yc} Q{xe} {yc} {xe} {faixas[k + 1] + 8}" '
                     f'stroke="{CREME}" stroke-width="{larg * 1.1:.1f}" stroke-dasharray="{larg * 3:.0f} {larg * 2.6:.0f}" fill="none" stroke-linecap="round" filter="url(#barb)"/>')
            s.append(barbante(f"M{xe} {faixas[k + 1] + 8} Q{xe} {y1} {x1} {y1}", corda, larg))
    return "".join(s)


def _carta_portos(W, xs, k, cel=False):
    H, faixas, pts = _geometria(W, xs)
    s = [f'<rect width="{W}" height="{H}" fill="{mix(AZUL_CLARO, CARTA, .35)}"/>']
    s.append(carta_nautica(W, H, seed=8 if not cel else 9, grade=130, sondagens=0, rosa=None, borda=False))
    # a água por baixo de tudo e as faixas de terra recortadas por cima, com a beira ondulada da carta
    s.append(f'<rect width="{W}" height="{H}" fill="{mix(AZUL_CLARO, CARTA, .3)}" opacity=".85"/>')
    s.append(guache("".join(f'<path d="M30 {y0 + FAIXA + CANAL / 2 + dy} Q{W / 2} {y0 + FAIXA + CANAL / 2 + dy + 8} {W - 30} {y0 + FAIXA + CANAL / 2 + dy}" stroke="{AZUL}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                        for y0 in faixas[:3] for dy in (-22, 22)), .35))
    r = random.Random(4)
    for i, y0 in enumerate(faixas):
        d = (f"M-20 {y0 + 8} C{W * .3:.0f} {y0 - 6} {W * .6:.0f} {y0 + 14} {W + 20} {y0 + 2} "
             f"L{W + 20} {y0 + FAIXA - 4} C{W * .66:.0f} {y0 + FAIXA + 10} {W * .33:.0f} {y0 + FAIXA - 12} -20 {y0 + FAIXA + 2}Z")
        s.append(f'<path d="{d}" fill="none" stroke="{AZUL}" stroke-width="24" opacity=".3"/>')
        s.append(camada(p(d, TERRA), 1))
        s.append(f'<path d="{d}" fill="none" stroke="{SEPIA}" stroke-width="1.4" opacity=".7"/>')
        s.append(pinceladas(40, y0 + 40, W - 80, FAIXA - 120, mix(AMARELO, CARTA, .25), n=3, seed=10 + i, larg=34, opac=.22, ang=-2))
    # grade da carta por cima de tudo, fina
    s.append(f'<g stroke="{MARINHO}" opacity=".16">' + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke-width=".8"/>' for x in range(130, W, 130))
             + "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke-width=".8"/>' for y in range(130, H, 130)) + "</g>")
    # sondagens só na água dos canais
    s.append(f'<g font-family="Fraunces" font-style="italic" font-weight="600" fill="{MARINHO}" opacity=".45">' + "".join(
        f'<text x="{r.uniform(60, W - 60):.0f}" y="{y0 + FAIXA + r.uniform(30, CANAL - 16):.0f}" font-size="13">{r.choice(["4", "6", "7", "9", "11"])}</text>' for y0 in faixas[:3] for _ in range(3)) + "</g>")
    # coqueiros só nas pontas das faixas, na altura dos prédios (nunca atrás das etiquetas)
    for i, y0 in enumerate(faixas):
        for x in ((W * .055, W * .925) if cel else (W * .955,)):
            s.append(coqueiro(x, y0 + 150, .9 if not cel else .9, seed=i * 2 + (x > W / 2)))
    
    larg = 3.4 if not cel else 6
    s.append(_rota_portos(pts, faixas, W, larg))
    # as barcas, uma em cada canal, no meio do tracejado
    for kk, y0 in enumerate(faixas[:3]):
        yc = y0 + FAIXA + CANAL / 2
        s.append(barco(W * (.4 if kk % 2 else .5) - 90 * .6, yc + 6, .6) if not cel else barco(W * (.34 if kk % 2 else .66) - 150 * .42, yc + 16, .42))
    for i, (x, y) in enumerate(pts):
        s.append(_predio(i + 1, x, y - 22, k))
    s.append("".join(alfinete(x, y, AMARELO if i < 6 else MARINHO, 10 if not cel else 13) for i, (x, y) in enumerate(pts)))
    # início e fim marcados: bandeirinha de largada no 01 e a fita da inauguração no 12
    x, y = pts[0]
    s.append(camada(f'<path d="M{x - 56} {y + 4} L{x - 56} {y - 60} L{x - 20} {y - 50} L{x - 56} {y - 40}Z" fill="{AMARELO}"/><rect x="{x - 58}" y="{y - 62}" width="4" height="68" fill="{KRAFT_ESC}"/>', 2))
    fita_s = fita(10, 8, 120, 28, -16, seed=1) + fita(W - 130, 8, 120, 28, 14, seed=2) + fita(10, H - 40, 120, 28, 12, seed=3) + fita(W - 130, H - 40, 120, 28, -10, seed=4)
    s.append(fita_s)
    return "".join(s), (0, 0, W, H), {i + 1: pt for i, pt in enumerate(pts)}


def mapa_computador():
    return _carta_portos(1600, XS, 1.12)


def mapa_celular():
    return _carta_portos(800, XS_CEL, 1.18, cel=True)


def posicoes():
    """Posições (em % da imagem) que o app usa para pôr os rótulos sobre os alfinetes."""
    out = {}
    for nome, W, xs in (("pc", 1600, XS), ("cel", 800, XS_CEL)):
        H, faixas, pts = _geometria(W, xs)
        out[nome] = [[round(x / W * 100, 2), round(y / H * 100, 2)] for x, y in pts]
        out[nome + "_faixas"] = [round(y / H * 100, 2) for y in faixas]
        out[nome + "_h"] = H
    return out
