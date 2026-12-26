"""Os três bichos do porto de Luma, recortados em papel em camadas (cada peça é uma folha com sombra sobre a de trás).
Sem contorno: a anatomia aparece pelo recorte, pelas camadas e pela luz (luz de cima e da esquerda: o dorso tem uma tira
mais clara, a barriga uma folha mais escura por baixo). As marcas do pelo e da plumagem são folhas recortadas na forma
do corpo (clipPath), coladas por cima.

Referências de anatomia (fotos e fichas consultadas): Wikipedia/Animal Diversity Web/Otter Specialist Group (Lontra
longicaudis), Wikipedia e Animal Diversity Web (Pelecanus occidentalis), EcoRegistros e Wikipedia (Amazonetta brasiliensis).

- Otter: lontra-neotropical (Lontra longicaudis). Corpo baixo, comprido, cilíndrico e contínuo (sem corcunda, sem crina),
  pescoço tão grosso quanto a cabeça, cabeça larga e achatada, focinho rombudo com a almofada do nariz nua e escura,
  bigodes, orelhas pequenas e baixas, lábios e garganta creme-prateados bem marcados, patas curtas com membrana até a
  ponta dos dedos, cauda grossa na base afinando em cone. Traço de personagem: colete de operações azul-marinho com a
  faixa amarela e o apito amarelo no cordão.
- Davi: filhote de marreca-ananaí (Amazonetta brasiliensis). Penugem marrom-escura em cima, face e peito amarelo-palha,
  sobrancelha clara, faixa escura no olho e mancha na bochecha, manchas claras no dorso e na asa, bico LARGO e chato de
  pato (com a unha na ponta), pés palmados grandes de filhote, cauda curtinha empinada. Segura a prancheta.
- Mestra Iara: pelicano-pardo (Pelecanus occidentalis), plumagem de reprodução. Corpo pesado e inclinado, pescoço grosso
  dobrado em S (nuca castanho-escura, faixa branca na frente), cabeça branca com a coroa amarelada, bico longo e reto
  (≈ o comprimento do pescoço) com o gancho vermelho na ponta e a bolsa gular escura por baixo, pernas curtas e grossas,
  pés grandes com os quatro dedos unidos pela membrana. Traço de personagem: o lenço azul-marinho de capitã do porto.

ESCALA: quanto cada desenho vale em unidades da lontra (para as cenas porem os três na mesma escala: o filhote bem menor
que a lontra; o pelicano em pé com pouco mais que o dobro da altura dela, menor que qualquer prédio).
Cada função devolve (svg, viewbox).
"""
import math
from material import (franja, camada, fino, p, mix, MARINHO, AZUL, AMARELO, KRAFT, CARTA, SEPIA,
                      LONTRA, LONTRA_ESC, LONTRA_CLARA, KRAFT_ESC, KRAFT_CLARO, CINZA, CINZA_ESC, CREME, AMARELO_ESC,
                      AZUL_ESC, AZUL_CLARO)

ESCALA = {"otter": 1.0, "davi": .5, "iara": .92}
SOMBRA_CHAO = '<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#17202e" opacity=".22" filter="url(#sombra)"/>'
OLHO_FECHADO = False  # pose de piscar: o mesmo desenho com o olho fechado

LUZ = mix(LONTRA, KRAFT_CLARO, .14)        # tira de luz no dorso
SOMBRA_PELO = mix(LONTRA, SEPIA, .45)     # barriga e lado de baixo
_cid = [0]


def _novo_id(pref):
    _cid[0] += 1
    return f"{pref}{_cid[0]}"


def suave(pts, fechado=True, t=1 / 6):
    """Curva lisa (Catmull-Rom) pelos pontos. Ponto com terceiro valor 0 vira canto vivo."""
    P = [(q[0], q[1]) for q in pts]
    canto = [len(q) > 2 and q[2] == 0 for q in pts]
    n = len(P)
    d = f"M{P[0][0]:.1f} {P[0][1]:.1f}"
    rng = range(n) if fechado else range(n - 1)
    for i in rng:
        p0 = P[i - 1] if (fechado or i > 0) else P[i]
        p1, p2 = P[i], P[(i + 1) % n]
        p3 = P[(i + 2) % n] if (fechado or i + 2 < n) else p2
        k1 = 0 if canto[i] else t
        k2 = 0 if canto[(i + 1) % n] else t
        c1 = (p1[0] + (p2[0] - p0[0]) * k1, p1[1] + (p2[1] - p0[1]) * k1)
        c2 = (p2[0] - (p3[0] - p1[0]) * k2, p2[1] - (p3[1] - p1[1]) * k2)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + ("Z" if fechado else "")


def mover(pts, dx=0, dy=0):
    return [(q[0] + dx, q[1] + dy) + tuple(q[2:]) for q in pts]


def girar(pts, ang, cx, cy):
    a = math.radians(ang); c, s = math.cos(a), math.sin(a)
    return [(cx + (q[0] - cx) * c - (q[1] - cy) * s, cy + (q[0] - cx) * s + (q[1] - cy) * c) + tuple(q[2:]) for q in pts]


def recortado(clip_d, conteudo, alt=2, extra=""):
    """Folha colada por cima, recortada na forma da peça de baixo (marcas do pelo, colete, lenço)."""
    cid = _novo_id("rc")
    return f'<clipPath id="{cid}"><path d="{clip_d}"/></clipPath>' + camada(f'<g clip-path="url(#{cid})">{conteudo}</g>', alt, extra=extra)


def olho(cx, cy, r, cor=SEPIA, brilho=True, cls="olho", feliz=False, preocupado=False):
    if OLHO_FECHADO or feliz:
        k = -1 if feliz else 1   # feliz: arco para cima (olho sorrindo); piscando: arco para baixo
        return (f'<g class="{cls}"><path d="M{cx - r * 1.1:.1f} {cy + r * .2 * k:.1f} Q{cx} {cy - r * .9 * k:.1f} {cx + r * 1.1:.1f} {cy + r * .2 * k:.1f}" '
                f'fill="none" stroke="{cor}" stroke-width="{r * .55:.1f}" stroke-linecap="round"/></g>')
    s = f'<g class="{cls}"><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .92:.1f}" fill="{cor}"/>'
    if brilho:
        s += f'<circle cx="{cx - r * .3 + (r * .25 if preocupado else 0):.1f}" cy="{cy - r * .34:.1f}" r="{r * .32:.1f}" fill="#fffaf0"/>'
    return s + "</g>"


def faixa(d, cor, larg, extra=""):
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{larg}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


# ================================================================ OTTER (lontra-neotropical)
# silhueta de corpo + pescoço + cabeça + cauda numa peça só; o terceiro valor de cada ponto é o peso da cabeça
# (1 = cabeça, 0 = corpo) para baixar, erguer ou virar a cabeça sem emenda
_CORPO = [
    (652, 296, 1), (648, 282, 1), (630, 270, 1), (602, 260, 1), (570, 257, 1), (542, 262, .85), (508, 272, .45),
    (464, 279, .1), (410, 280, 0), (350, 278, 0), (292, 276, 0), (244, 282, 0), (206, 296, 0), (160, 318, 0),
    (108, 342, 0), (60, 364, 0), (18, 382, 0), (4, 389, 0), (14, 393, 0), (56, 384, 0), (110, 370, 0), (166, 360, 0),
    (214, 356, 0), (244, 368, 0), (300, 374, 0), (380, 374, 0), (440, 370, .05), (494, 360, .3), (536, 344, .6),
    (574, 330, .9), (604, 325, 1), (630, 318, 1), (646, 308, 1),
]
# a cabeça de perfil (usada também em pé, sentada e no busto): contorno de cima e de baixo
_CAB_CIMA = _CORPO[:7]
_CAB_BAIXO = _CORPO[29:]
# de quatro (lontra-neotropical em terra): dorso ARQUEADO em curva contínua do pescoço até a raiz da cauda (o ponto
# mais alto sobre o quadril), corpo cilíndrico e fundo, pescoço tão grosso quanto a cabeça, patas curtas por baixo do
# corpo, cauda grossa e musculosa na base afinando em cone, erguida do chão.
_DORSO = [(512, 268, .45), (478, 260, .12), (440, 252, 0), (396, 244, 0), (350, 237, 0), (306, 234, 0), (266, 236, 0),
          (234, 245, 0), (210, 259, 0), (194, 277, 0)]
_CAUDA_CIMA = [(178, 294, 0), (150, 308, 0), (120, 320, 0), (90, 329, 0), (62, 333, 0), (40, 333, 0), (30, 337, 0)]
_CAUDA_BAIXO = [(38, 344, 0), (64, 347, 0), (94, 347, 0), (124, 346, 0), (154, 346, 0), (182, 350, 0)]
_VENTRE = [(204, 348, 0), (238, 354, 0), (290, 358, 0), (360, 360, 0), (420, 357, 0), (462, 352, .05), (500, 345, .3),
           (538, 336, .6), (572, 328, .9)]
_QUATRO = _CAB_CIMA[:6] + _DORSO + _CAUDA_CIMA + _CAUDA_BAIXO + _VENTRE + _CAB_BAIXO[1:]
_NARIZ = [(636, 282), (649, 285), (656, 295), (651, 304), (639, 302), (634, 292)]


def _cab(pts, dx, dy, rot=0, piv=(500, 300), esc=1.0):
    """Aplica o deslocamento (o giro e a escala) da cabeça pelo peso de cada ponto."""
    out = []
    for q in pts:
        w = q[2] if len(q) > 2 else 1
        x, y = q[0], q[1]
        if esc != 1.0:
            k = 1 + (esc - 1) * w
            x, y = 520 + (x - 520) * k, 292 + (y - 292) * k
        if rot:
            a = math.radians(rot * w); c, s = math.cos(a), math.sin(a)
            x, y = piv[0] + (x - piv[0]) * c - (y - piv[1]) * s, piv[1] + (x - piv[0]) * s + (y - piv[1]) * c
        out.append((x + dx * w, y + dy * w))
    return out


def _pe_lontra(x, y, comp=40, cor=LONTRA, lado=1):
    """Pé palmado visto de lado: leque baixo, membrana até a ponta, dedos marcados e as garrinhas."""
    d = suave([(x - 6 * lado, y - 12), (x + comp * .45 * lado, y - 10), (x + comp * lado, y - 4), (x + (comp + 3) * lado, y),
               (x + comp * lado, y + 2, 0), (x - 8 * lado, y + 2, 0), (x - 10 * lado, y - 5)])
    dedos = "".join(f'<path d="M{x + comp * (.42 + k * .16) * lado:.1f} {y - 9 + k * 1.6:.1f} l{7 * lado} {6 - k}" stroke="{mix(cor, SEPIA, .55)}" stroke-width="1.2" fill="none" opacity=".75"/>' for k in range(4))
    garras = "".join(f'<path d="M{x + comp * (.55 + k * .15) * lado:.1f} {y + 1.5} l{3.5 * lado} 1.5" stroke="{SEPIA}" stroke-width="1.5" stroke-linecap="round"/>' for k in range(4))
    return p(d, cor) + dedos + garras


def _pata_aberta(x, y, ang=0, cor=LONTRA, r=13):
    """Mão de lontra aberta (acenando): palma redonda com quatro dedos curtos e as garrinhas, a membrana entre eles."""
    dedos = []
    for k, a in enumerate((-50, -18, 14, 44)):
        t = math.radians(a - 90)
        dx, dy = math.cos(t) * r * 1.05, math.sin(t) * r * 1.05
        dedos.append(f'<ellipse cx="{x + dx:.1f}" cy="{y + dy:.1f}" rx="{r * .36:.1f}" ry="{r * .5:.1f}" transform="rotate({a} {x + dx:.1f} {y + dy:.1f})" fill="{cor}"/>')
        gx, gy = x + math.cos(t) * r * 1.5, y + math.sin(t) * r * 1.5
        dedos.append(f'<path d="M{gx:.1f} {gy:.1f} l{math.cos(t) * 3:.1f} {math.sin(t) * 3:.1f}" stroke="{SEPIA}" stroke-width="1.6" stroke-linecap="round"/>')
    membrana = f'<path d="M{x - r * .8:.1f} {y - r * .5:.1f} Q{x} {y - r * 1.25:.1f} {x + r * .8:.1f} {y - r * .5:.1f} L{x} {y}Z" fill="{mix(cor, KRAFT_CLARO, .18)}"/>'
    palma = f'<ellipse cx="{x}" cy="{y}" rx="{r:.1f}" ry="{r * .9:.1f}" fill="{cor}"/><ellipse cx="{x}" cy="{y + r * .15:.1f}" rx="{r * .45:.1f}" ry="{r * .35:.1f}" fill="{mix(cor, SEPIA, .4)}" opacity=".7"/>'
    return f'<g transform="rotate({ang} {x} {y})">{membrana}{"".join(dedos)}{palma}</g>'


def _perna(pts, pe, cor, alt, sd):
    return camada(p(franja(suave(pts), 1.6, 6, sd), cor) + _pe_lontra(*pe, cor=cor), alt)


def _cabeca_detalhes(T, boca=False, olhos="normal", ouvido=True):
    """Nariz, olho, orelha, boca e bigodes da cabeça de perfil; T transforma um ponto (x, y) do desenho base."""
    s = []
    nar = [T(*q) for q in _NARIZ]
    s.append(fino(p(suave(nar), mix(SEPIA, "#000000", .2)) + f'<ellipse cx="{T(641, 288)[0]:.1f}" cy="{T(641, 288)[1]:.1f}" rx="4" ry="2" fill="#fffaf0" opacity=".4"/>'))
    if ouvido:
        ox, oy = T(546, 271)
        s.append(fino(f'<ellipse cx="{ox:.1f}" cy="{oy:.1f}" rx="9" ry="6.5" fill="{LONTRA_ESC}"/><ellipse cx="{ox + 1:.1f}" cy="{oy + 1:.1f}" rx="5" ry="3.4" fill="{SEPIA}" opacity=".55"/>'))
    ex, ey = T(598, 283)
    s.append(fino(olho(round(ex, 1), round(ey, 1), 4.8, feliz=(olhos == "feliz"), preocupado=(olhos == "preocupado"))))
    if olhos == "preocupado":
        a, b = T(589, 274), T(606, 278)
        s.append(fino(f'<path d="M{a[0]:.1f} {a[1] + 3:.1f} L{b[0]:.1f} {b[1] - 4:.1f}" stroke="{mix(SEPIA, LONTRA_ESC, .3)}" stroke-width="3.2" stroke-linecap="round"/>'))
    if boca:
        q = [T(*c) for c in ((641, 305), (626, 312), (606, 316), (618, 324), (636, 318))]
        s.append(fino(p(suave(q), mix(SEPIA, "#b0453a", .4)) + p(suave([T(632, 316), T(620, 320), T(630, 321)]), mix("#c97a6a", CARTA, .2))))
    else:
        a, b = T(641, 305), T(614, 311)
        s.append(fino(f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{(a[0] + b[0]) / 2:.1f} {b[1] + 1:.1f} {b[0]:.1f} {b[1]:.1f}" stroke="{SEPIA}" stroke-width="1.4" fill="none" opacity=".65"/>'))
    # bigodes: fios de linha creme saindo do coxim (almofada) do focinho
    b = []
    for (x0, y0, x1, y1, cx, cy) in ((632, 297, 690, 280, 662, 284), (634, 300, 696, 298, 666, 296), (632, 303, 690, 316, 662, 308),
                                     (628, 305, 676, 330, 652, 318), (630, 294, 678, 266, 654, 276)):
        A, B, Cc = T(x0, y0), T(x1, y1), T(cx, cy)
        b.append(f'<path d="M{A[0]:.1f} {A[1]:.1f} Q{Cc[0]:.1f} {Cc[1]:.1f} {B[0]:.1f} {B[1]:.1f}" stroke="{CREME}" stroke-width="1.3" fill="none" stroke-linecap="round" opacity=".95"/>')
    b += [f'<circle cx="{T(x, y)[0]:.1f}" cy="{T(x, y)[1]:.1f}" r="1.3" fill="{SEPIA}" opacity=".55"/>' for x, y in ((628, 296), (634, 299), (627, 301), (633, 303))]
    s.append(fino("".join(b)))
    return "".join(s)


def _apito(x, y, ang=0):
    """Apito amarelo de plástico pendurado no cordão."""
    return camada(f'<g transform="rotate({ang} {x} {y})"><rect x="{x - 3}" y="{y - 5}" width="22" height="10" rx="4" fill="{AMARELO}"/>'
                  f'<rect x="{x + 13}" y="{y - 5}" width="6" height="4" fill="{AMARELO_ESC}"/><circle cx="{x + 3}" cy="{y}" r="2.2" fill="{SEPIA}" opacity=".6"/>'
                  f'<circle cx="{x - 4}" cy="{y}" r="3" fill="none" stroke="{KRAFT_ESC}" stroke-width="1.5"/></g>', 2)


def _colete(clip_d, x0, x1, y0, y1, faixa_x, bolso=None, incl=14):
    """Colete de operações: folha azul-marinho recortada na forma do corpo (bordas inclinadas como um colete de verdade),
    com a faixa refletiva amarela e o bolso."""
    pol = f"M{x0 + incl} {y0} L{x1} {y0} L{x1 - incl} {y1} L{x0} {y1}Z"
    cont = (f'<path d="{pol}" fill="{MARINHO}"/>'
            f'<path d="M{faixa_x} {y0} l11 0 l{-incl * .5:.1f} {y1 - y0} l-11 0Z" fill="{AMARELO}"/>'
            f'<path d="M{faixa_x + 3.5} {y0} l4 0 l{-incl * .5:.1f} {y1 - y0} l-4 0Z" fill="{mix(AMARELO, CARTA, .5)}"/>')
    if bolso:
        bx, by = bolso
        cont += f'<rect x="{bx}" y="{by}" width="22" height="18" rx="2" fill="{AZUL_ESC}"/><rect x="{bx}" y="{by}" width="22" height="6" rx="2" fill="{mix(MARINHO, AZUL, .3)}"/>'
    return recortado(clip_d, cont, 2, ' class="colete"')


def otter(pose="corpo"):
    """corpo: de quatro, alerta. aponta: de quatro, uma pata da frente esticada apontando, boca falando.
    feliz: comemorando em pé nas patas de trás, braços para cima, boca aberta. pensa: sentada, pata no queixo.
    preocupa: agachada, barriga no chão, cabeça baixa, sobrancelha franzida."""
    if pose == "feliz":
        return _otter_em_pe()
    if pose == "pensa":
        return _otter_sentada()
    if pose == "preocupa":
        return _otter_sentada(preocupa=True)
    chao = 400
    aponta = pose == "aponta"
    hdx, hdy, hrot = (4, -14, -9) if aponta else (2, -14, -8)   # cabeça erguida, alerta (pescoço grosso para cima)
    corpo_pts = _cab(_QUATRO, hdx, hdy, hrot, esc=1.1)
    T = lambda x, y: _cab([(x, y, 1)], hdx, hdy, hrot, esc=1.1)[0]
    D = suave(corpo_pts)
    escuro = mix(LONTRA_ESC, SEPIA, .2)
    s = [SOMBRA_CHAO.format(cx=330, cy=chao + 2, rx=250, ry=11),
         # sombra de contato mais escura bem debaixo das patas e da barriga (o corpo tem peso)
         f'<ellipse cx="350" cy="{chao + 1}" rx="170" ry="6" fill="#17202e" opacity=".22" filter="url(#sombra)"/>']
    # patas do lado de lá (mais escuras, atrás do corpo), em pé debaixo do corpo
    pf = [(446, 320), (490, 322), (500, 352), (498, 388), (472, 392), (462, 362)]
    ph = [(196, 286), (262, 290), (284, 330), (276, 386), (248, 390), (232, 352), (200, 330)]
    s.append(_perna(mover(pf, -26, -2), (480 - 26, chao - 3, 32), escuro, 1, 3)
             + _perna(mover([(228, 306), (272, 300)] + ph[2:6] + [(226, 334)], -20, -2), (258 - 20, chao - 3, 36), escuro, 1, 4))
    # corpo inteiro (a cauda nasce do corpo, sem emenda), com picotes de pelo no lombo arqueado
    lombo = lambda x, y: .9 if (y < 262 and 170 < x < 520) else .22
    s.append(camada(p(franja(D, 2.0, 6.5, 5, lombo), LONTRA), 2, extra=' class="tronco"'))
    # volume: tira de luz ao longo do dorso arqueado; ventre e lado de baixo da cauda numa folha escura
    topo = _DORSO[1:-1]
    luz = p(suave(mover(topo, 0, 9) + list(reversed(mover(topo, 0, 30)))), LUZ)
    ventre = p(suave([(0, 372), (60, 350), (110, 334), (168, 312), (230, 326), (300, 336), (380, 338), (450, 332), (520, 322),
                      (560, 340), (560, 420), (0, 420)]), SOMBRA_PELO)
    s.append(recortado(D, luz + ventre, 1))
    # garganta e lábios creme-prateados, do lábio de cima até o peito
    bib = [T(646, 301), T(626, 306), T(600, 307), T(572, 312), (540 + hdx * .6, 318 + hdy * .6), (500, 330), (470, 344),
           (520, 360), (600, 340), T(660, 320)]
    s.append(recortado(D, p(suave(bib), LONTRA_CLARA), 2))
    # colete por cima dos ombros, apito no cordão
    s.append(_colete(D, 404, 504 + hdx * .4, 230, 380, 450, bolso=(466, 306)))
    a, b = T(520, 290), (512, 340)
    s.append(fino(f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{a[0] + 16:.1f} {(a[1] + b[1]) / 2:.1f} {b[0]:.1f} {b[1]:.1f}" stroke="{CREME}" stroke-width="2" fill="none"/>'))
    s.append(_apito(b[0], b[1] + 4, 70))
    # patas do lado de cá: ombro e coxa largos, pé palmado no chão
    if aponta:
        braco = [(444, 318), (486, 322), (532, 326), (574, 328), (586, 336), (576, 344), (530, 346), (488, 352), (456, 352)]
        mao = [(572, 324), (596, 324), (610, 330), (602, 339), (586, 342), (574, 340)]
        garras = "".join(f'<path d="M{x} {y} l4 0" stroke="{SEPIA}" stroke-width="1.5" stroke-linecap="round"/>' for x, y in ((608, 328), (609, 334)))
        s.append(camada(p(franja(suave(braco), 1.6, 6, 7), LONTRA) + p(suave(mao), LONTRA) + garras, 3))
    else:
        s.append(_perna(pf, (480, chao, 34), LONTRA, 3, 7))
    s.append(_perna(ph, (258, chao, 40), LONTRA, 3, 8))
    s.append(f'<g class="cabeca">{_cabeca_detalhes(T, boca=aponta)}</g>')
    return "".join(s), (0, 200, 700, 208)


def _em_pe(ang=0, esc=1.0, abaixa=0):
    """Silhueta em pé (tronco comprido, quadril largo, pescoço tão grosso quanto a cabeça) com a MESMA cabeça do desenho
    de quatro, e a função T que leva um ponto da cabeça base para cá. Quadril no chão em (262, 392)."""
    def T0(x, y):
        X, Y = x - 648 + 372, y - 297 + 112 + abaixa
        return X, 392 - (392 - Y) * esc
    a = math.radians(ang); c, sn = math.cos(a), math.sin(a)
    R = lambda q: (262 + (q[0] - 262) * c - (q[1] - 392) * sn, 392 + (q[0] - 262) * sn + (q[1] - 392) * c)
    E = lambda q: (q[0], 392 - (392 - q[1]) * esc)
    cima = [T0(*q[:2]) for q in _CAB_CIMA[:6]]
    baixo = [T0(*q[:2]) for q in _CAB_BAIXO]
    costas = [E(q) for q in ((256, 112), (248, 150), (242, 200), (236, 260), (230, 320), (232, 366), (258, 392))]
    frente = [E(q) for q in ((320, 390), (336, 350), (332, 290), (324, 230), (314, 180), (306, 150))]
    pts = [R(q) for q in cima + costas + frente + baixo]
    T = lambda x, y: R(T0(x, y))
    return pts, T, lambda q: R(E(q))


def _otter_em_pe():
    """Comemorando: em pé nas patas de trás (a lontra 'periscópio'), cauda de apoio no chão, braços para cima, boca aberta."""
    chao = 400
    s = [SOMBRA_CHAO.format(cx=230, cy=chao + 2, rx=200, ry=12)]
    cauda = [(252, 360), (196, 378), (130, 391), (62, 397), (30, 399), (64, 403), (150, 403), (236, 399), (276, 388)]
    s.append(camada(p(franja(suave(cauda), 1.6, 6, 31), LONTRA) + p(suave([(200, 392), (120, 399), (60, 401), (150, 402), (236, 399)]), SOMBRA_PELO, ' opacity=".8"'), 2))
    s.append(camada(_pe_lontra(244, chao - 2, 40, LONTRA_ESC), 1))
    pts, T, E = _em_pe()
    D = suave(pts)
    # braço de lá levantado, com volume (antebraço grosso) e a mão aberta acenando
    br2 = [(266, 206), (246, 172), (230, 140), (222, 118), (230, 108), (250, 112), (262, 134), (280, 166), (298, 196)]
    s.append(camada(p(franja(suave(br2), 1.4, 6, 33), LONTRA_ESC) + _pata_aberta(232, 102, -16, LONTRA_ESC, 13), 1))
    s.append(camada(p(franja(D, 1.8, 6.5, 32, lambda x, y: .2 if x > 300 else .9), LONTRA), 2, extra=' class="tronco"'))
    luz = f'<path d="{suave([(300, 80), (266, 92), (254, 150), (246, 240), (240, 370), (254, 370), (262, 240), (270, 150), (284, 100), (320, 88)])}" fill="{LUZ}"/>'
    sombra = f'<path d="{suave([(336, 260), (338, 392), (296, 400), (306, 330), (320, 260)])}" fill="{SOMBRA_PELO}"/>'
    s.append(recortado(D, luz + sombra, 1))
    bib = [T(652, 300), T(626, 306), T(600, 308), T(572, 314), (298, 150), (296, 190), (306, 236), (330, 262), (346, 250), (350, 120), (390, 112)]
    s.append(recortado(D, p(suave(bib), LONTRA_CLARA), 2))
    s.append(_colete(D, 226, 345, 172, 262, 302, bolso=(256, 214), incl=8))
    s.append(fino(f'<path d="M268 116 Q262 150 306 176" stroke="{CREME}" stroke-width="2" fill="none"/>'))
    s.append(_apito(306, 180, 80))
    s.append(camada(p(franja(suave([(270, 356), (306, 352), (320, 372), (316, 394), (276, 396), (264, 378)]), 1.4, 6, 34), LONTRA), 3))
    s.append(camada(_pe_lontra(286, chao, 46), 3))
    br = [(294, 194), (330, 176), (366, 160), (392, 148), (404, 154), (400, 170), (370, 186), (320, 214)]
    s.append(camada(p(franja(suave(br), 1.4, 6, 35), LONTRA) + _pata_aberta(404, 146, 40, LONTRA, 13), 3))
    s.append(f'<g class="cabeca">{_cabeca_detalhes(T, boca=True, olhos="feliz")}</g>')
    return "".join(s), (0, 60, 700, 348)


def _otter_sentada(preocupa=False):
    """pensa: sentada sobre o quadril, corpo inclinado para a frente, pata no queixo.
    preocupa: sentada encolhida, cabeça baixa, sobrancelha franzida, as duas patas juntas na frente do peito."""
    chao = 400
    s = [SOMBRA_CHAO.format(cx=230, cy=chao + 2, rx=210, ry=12)]
    cauda = [(240, 372), (180, 384), (110, 394), (40, 398), (20, 400), (50, 403), (140, 403), (230, 400), (270, 392)]
    if preocupa:   # cauda enrolada para perto do corpo
        cauda = [(240, 372), (200, 386), (160, 396), (130, 398), (120, 401), (140, 404), (200, 403), (250, 400), (276, 392)]
    s.append(camada(p(franja(suave(cauda), 1.6, 6, 41), LONTRA), 2))
    ang, esc, ab = (19, .74, 16) if preocupa else (13, .8, 4)
    pts, T, E = _em_pe(ang, esc, abaixa=ab)
    D = suave(pts)
    s.append(camada(p(franja(D, 1.8, 6.5, 42, lambda x, y: .2 if x > 330 else .9), LONTRA), 2, extra=' class="tronco"'))
    sombra = f'<path d="{suave([E(q) for q in ((336, 260), (338, 392), (296, 400), (306, 330), (320, 260))])}" fill="{SOMBRA_PELO}"/>'
    s.append(recortado(D, sombra, 1))
    bib = [T(652, 300), T(626, 306), T(600, 308), T(572, 314)] + [E(q) for q in ((298, 150), (296, 190), (306, 236), (330, 262), (360, 250), (360, 110))]
    s.append(recortado(D, p(suave(bib), LONTRA_CLARA), 2))
    s.append(_colete(D, 200, 420, E((300, 190))[1], E((300, 280))[1], E((300, 190))[0] + 10, bolso=None))
    s.append(camada(p(franja(suave([(268, 354), (310, 350), (328, 372), (324, 394), (276, 396), (262, 378)]), 1.4, 6, 43), LONTRA), 3))
    s.append(camada(_pe_lontra(300, chao, 44), 3))
    ombro = E((300, 214))
    if preocupa:
        maos = E((338, 236))
        braco = f"M{ombro[0]:.1f} {ombro[1]:.1f} Q{ombro[0] + 30:.1f} {ombro[1] + 26:.1f} {maos[0]:.1f} {maos[1]:.1f}"
        s.append(camada(faixa(braco.replace(f"M{ombro[0]:.1f}", f"M{ombro[0] - 18:.1f}"), LONTRA_ESC, 15), 2))
        s.append(camada(faixa(braco, LONTRA, 16) + p(suave([(maos[0] - 8, maos[1] - 6), (maos[0] + 8, maos[1] - 10), (maos[0] + 14, maos[1]), (maos[0] + 4, maos[1] + 9), (maos[0] - 8, maos[1] + 6)]), LONTRA), 3))
    else:
        q = T(606, 324)
        cotovelo = (q[0] + 16, ombro[1] + 12)
        braco = f"M{ombro[0]:.1f} {ombro[1]:.1f} Q{cotovelo[0]:.1f} {cotovelo[1]:.1f} {q[0] + 2:.1f} {q[1] + 10:.1f}"
        mao = [(q[0] - 8, q[1] + 10), (q[0] - 4, q[1] - 2), (q[0] + 8, q[1] - 4), (q[0] + 14, q[1] + 6), (q[0] + 6, q[1] + 14)]
        s.append(camada(faixa(braco, LONTRA, 16) + p(suave(mao), LONTRA), 3))
    s.append(f'<g class="cabeca">{_cabeca_detalhes(T, olhos="preocupado" if preocupa else "normal")}</g>')
    return "".join(s), (0, 60, 700, 348)


def otter_cabeca(olhos="normal"):
    """Busto de perfil para a direita (retrato e celular): cabeça larga e achatada, focinho rombudo, garganta creme,
    pescoço grosso, ombros com o colete e o apito. olhos="feliz" (olhos sorrindo e boca aberta) ou "preocupado"
    (sobrancelha franzida) dão as reações do medalhão no celular."""
    s = []
    T = lambda x, y: (x - 40, y - 150)
    cima = [T(*q[:2]) for q in _CAB_CIMA]
    baixo = [T(*q[:2]) for q in _CAB_BAIXO]
    busto = cima + [(430, 168), (404, 230), (388, 300), (382, 364, 0), (606, 364, 0), (592, 300), (566, 230), (546, 186)] + baixo
    D = suave(busto)
    s.append(camada(p(franja(D, 1.8, 6.5, 51, lambda x, y: .9 if y < 220 and x < 560 else .2), LONTRA), 2, extra=' class="tronco"'))
    luz = f'<path d="{suave([T(600, 271), T(560, 270), (446, 140), (418, 200), (400, 300), (414, 300), (432, 200), (462, 150), T(570, 276)])}" fill="{LUZ}"/>'
    s.append(recortado(D, luz, 1))
    bib = [T(652, 300), T(626, 306), T(600, 307), T(572, 314), (520, 186), (528, 236), (556, 290), (600, 330), (640, 330), T(670, 320)]
    s.append(recortado(D, p(suave(bib), LONTRA_CLARA), 2))
    s.append(_colete(D, 300, 640, 300, 370, 470, bolso=(420, 330), incl=20))
    s.append(fino(f'<path d="M466 134 Q450 210 510 252" stroke="{CREME}" stroke-width="2" fill="none"/>'))
    s.append(_apito(510, 256, 70))
    s.append(f'<g class="cabeca">{_cabeca_detalhes(T, boca=olhos == "feliz", olhos=olhos)}</g>')
    return "".join(s), (370, 100, 310, 262)


# ================================================================ DAVI (filhote de marreca-ananaí)
PENA = mix(KRAFT, SEPIA, .66)     # penugem marrom-escura
PENA2 = mix(KRAFT, SEPIA, .5)
FACE = mix(AMARELO, CARTA, .42)   # amarelo-palha
FACE_ESC = mix(FACE, KRAFT, .45)
PERNA_D = mix(mix(CINZA_ESC, KRAFT_ESC, .35), SEPIA, .25)   # pernas e pés cinza-oliva de filhote
BICO_D = mix(mix(MARINHO, SEPIA, .4), CINZA, .3)


def _prancheta(x, y, ang=-8, w=70, h=88):
    """A prancheta do Davi com o cronograma bonito demais (barras retas, tudo em dia)."""
    barras = "".join(f'<rect x="{x + 12 + k * 7}" y="{y + 26 + k * 11}" width="26" height="6" fill="{[AZUL, AMARELO, AZUL, AMARELO, AZUL][k]}"/>' for k in range(5))
    linhas = "".join(f'<line x1="{x + 8}" y1="{y + 23 + k * 11}" x2="{x + w - 8}" y2="{y + 23 + k * 11}" stroke="{AZUL_CLARO}" stroke-width=".8"/>' for k in range(6))
    corpo = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{KRAFT}"/>'
             f'<rect x="{x + 5}" y="{y + 10}" width="{w - 10}" height="{h - 15}" fill="{CREME}"/>' + linhas + barras
             + f'<rect x="{x + w / 2 - 14}" y="{y - 5}" width="28" height="12" rx="3" fill="{MARINHO}"/>')
    return f'<g transform="rotate({ang} {x + w / 2} {y + h / 2})">{camada(corpo, 3, "kra")}</g>'


def _pe_pato(x, y, k=1.0, cor=PERNA_D):
    """Pé palmado de pato visto de lado e um pouco de cima: três dedos em leque unidos pela membrana (mais clara), a
    borda da frente recortada entre os dedos, as unhinhas na ponta."""
    tips = [(x + 30 * k, y - 10), (x + 38 * k, y - 1), (x + 30 * k, y + 7)]
    heel = (x - 4, y - 3)
    d = (f"M{x - 8:.1f} {y - 8:.1f} L{tips[0][0]:.1f} {tips[0][1]:.1f} Q{x + 26 * k:.1f} {y - 3:.1f} {tips[1][0]:.1f} {tips[1][1]:.1f} "
         f"Q{x + 26 * k:.1f} {y + 1:.1f} {tips[2][0]:.1f} {tips[2][1]:.1f} L{x - 8:.1f} {y + 4:.1f} Q{x - 13:.1f} {y - 2:.1f} {x - 8:.1f} {y - 8:.1f}Z")
    web = p(d, mix(cor, "#c4895a", .42))
    dedos = "".join(f'<path d="M{heel[0]:.1f} {heel[1]:.1f} L{tx:.1f} {ty:.1f}" stroke="{cor}" stroke-width="2.2" stroke-linecap="round"/>'
                    f'<circle cx="{tx + 1.5 * k:.1f}" cy="{ty:.1f}" r="2" fill="{cor}"/>' for tx, ty in tips)
    return web + dedos + f'<ellipse cx="{x - 4}" cy="{y - 3}" rx="7" ry="5" fill="{cor}"/>'


def davi(pose="corpo"):
    """Em pé, de perfil para a direita: cabeça grande de filhote, corpo em ovo de penugem, bico largo e chato,
    pés palmados grandes, cauda curtinha empinada; segura a prancheta com a asa. feliz: asa para cima, bico aberto."""
    feliz = pose == "feliz"
    chao = 364
    s = [SOMBRA_CHAO.format(cx=205, cy=chao + 2, rx=95, ry=9)]
    # pernas curtas e grossas, pés palmados grandes
    s.append(camada(faixa("M192 318 L190 356", mix(PERNA_D, SEPIA, .3), 12) + _pe_pato(190, chao - 2, 1.2, mix(PERNA_D, SEPIA, .3)), 1))
    # corpo em ovo, mais alto na frente; a cauda curta empinada sai de trás
    corpo = [(124, 286), (130, 256), (152, 236), (190, 226), (232, 232), (262, 254), (270, 290), (254, 320), (216, 334), (170, 332), (138, 316)]
    cauda = [(132, 266), (118, 254), (112, 238), (120, 236), (132, 248), (146, 258)]
    s.append(camada(p(franja(suave(cauda), 3.4, 5, 60), PENA), 2))
    D = suave(corpo)
    s.append(camada(p(franja(D, 3.8, 5.5, 61), PENA), 2, extra=' class="tronco"'))
    # peito e barriga amarelo-palha; manchas claras do dorso; sombra da barriga
    marcas = (p(suave([(272, 250), (276, 300), (240, 336), (190, 340), (168, 318), (210, 312), (240, 290), (250, 262)]), FACE)
              + p(suave([(150, 314), (200, 330), (250, 326), (230, 350), (160, 350)]), mix(FACE_ESC, PENA, .2))
              + p(suave([(146, 262), (156, 254), (166, 258), (160, 268)]), FACE) + p(suave([(132, 296), (142, 290), (150, 298), (140, 304)]), FACE))
    s.append(recortado(D, marcas, 2))
    s.append(camada(faixa("M222 322 L226 357", PERNA_D, 13) + _pe_pato(228, chao, 1.3), 2))
    # asa curta de filhote com a mancha clara
    if feliz:
        asa = [(178, 262), (160, 236), (146, 206), (150, 198), (168, 214), (196, 246), (200, 268)]
    else:
        asa = [(156, 272), (176, 254), (210, 256), (232, 276), (222, 300), (190, 306), (164, 294)]
    s.append(camada(p(franja(suave(asa), 2.6, 5, 63), PENA2) + p(suave([(asa[2][0] - 4, asa[2][1] + 6), (asa[2][0] + 8, asa[2][1] + 4), (asa[2][0] + 8, asa[2][1] + 14), (asa[2][0] - 2, asa[2][1] + 14)]), FACE, ' opacity=".9"'), 3))
    # cabeça grande e redonda, sem "boné": a penugem escura do alto desce pela nuca e se desfaz em franja
    hx, hy = (0, 10) if feliz else (-6, 16)
    cab = mover([(204, 186), (210, 156), (236, 138), (266, 140), (290, 160), (294, 192), (280, 216), (252, 226), (222, 222), (206, 206)], hx, hy)
    DC = suave(cab)
    # a cabeça é uma peça só de penugem marrom (o alto e a nuca); a face amarelo-palha é colada por cima com a borda em
    # franja (penugem), então o marrom do alto é a própria cabeça, sem "capacete"
    s.append(camada(p(franja(DC, 2.8, 5, 64), PENA2), 3, extra=' class="cabeca-d"'))
    face = mover([(312, 166), (292, 168), (272, 162), (252, 164), (236, 174), (226, 192), (218, 214), (230, 240), (300, 240)], hx, hy)
    olho_lin = mover([(296, 186), (280, 179), (264, 177), (248, 180), (236, 188), (232, 196), (248, 191), (264, 190), (284, 192)], hx, hy)
    bochecha = mover([(244, 206), (256, 202), (264, 209), (252, 215)], hx, hy)
    s.append(recortado(DC, p(franja(suave(face), 2.4, 4.5, 65), FACE) + p(franja(suave(olho_lin), 1.4, 4.5, 66), PENA)
                       + p(franja(suave(bochecha), 1.2, 4, 67), mix(PENA, FACE, .35)), 3))
    ox, oy = 266 + hx, 183 + hy
    s.append(fino(olho(ox, oy, 5.2, feliz=feliz)))
    # bico CURTO e escuro de filhote: largo na base, ponta redonda com a unha um pouco mais clara
    bx, by = 290 + hx, 188 + hy
    BICO = mix(SEPIA, MARINHO, .25)
    if feliz:
        sup = [(bx - 3, by - 9), (bx + 12, by - 8), (bx + 24, by - 5), (bx + 29, by - 1), (bx + 26, by + 3), (bx + 12, by + 1), (bx - 3, by + 4)]
        inf = [(bx - 1, by + 7), (bx + 12, by + 9), (bx + 22, by + 11), (bx + 19, by + 16), (bx + 6, by + 15), (bx - 3, by + 13)]
        boca = f'<path d="M{bx} {by + 3} L{bx + 22} {by + 7} L{bx} {by + 11}Z" fill="{mix("#b0453a", SEPIA, .4)}"/>'
    else:
        sup = [(bx - 3, by - 9), (bx + 12, by - 8), (bx + 24, by - 5), (bx + 29, by), (bx + 26, by + 5), (bx + 12, by + 5), (bx - 3, by + 7)]
        inf = [(bx - 1, by + 7), (bx + 12, by + 8), (bx + 24, by + 7), (bx + 21, by + 12), (bx + 8, by + 13), (bx - 3, by + 12)]
        boca = ""
    unha = [(sup[3][0] - 5, sup[3][1] - 4), (sup[3][0] + 1, sup[3][1] - 1), (sup[3][0] - 1, sup[3][1] + 4), (sup[3][0] - 5, sup[3][1] + 3)]
    s.append(camada(boca + p(suave(inf), mix(BICO, CARTA, .12)) + p(suave(sup), BICO)
                    + p(suave(unha), mix(BICO, CARTA, .35))
                    + f'<ellipse cx="{bx + 8}" cy="{by - 3}" rx="2.2" ry="1.1" fill="#0e141c" opacity=".6"/>', 3))
    s.append(_prancheta(240, 250 if not feliz else 236, ang=-10 if not feliz else 10))
    return "".join(s), (90, 116, 280, 262)


# ================================================================ MESTRA IARA (pelicano-pardo)
PARDO = mix(CINZA, KRAFT, .32)
PARDO_ESC = mix(CINZA_ESC, SEPIA, .4)
NUCA = mix(KRAFT_ESC, SEPIA, .55)
BICO_I = mix(CINZA, mix(KRAFT_CLARO, "#d9a090", .4), .5)
BOLSA = mix(mix(CINZA_ESC, "#5d6b4e", .5), SEPIA, .2)   # bolsa gular: pele nua cinza-oliva escura
PERNA_I = mix(SEPIA, MARINHO, .35)


def _pe_pelicano(x, y, k=1.0, cor=PERNA_I):
    """Pé grande totipalmado (os quatro dedos unidos pela membrana), visto de lado e um pouco de cima: a membrana mais
    clara entre os dedos escuros, a borda da frente recortada entre eles."""
    tips = [(x + 46 * k, y - 13), (x + 58 * k, y - 4), (x + 54 * k, y + 4), (x + 40 * k, y + 8)]
    heel = (x - 6, y - 4)
    d = f"M{x - 18:.1f} {y - 10:.1f} L{tips[0][0]:.1f} {tips[0][1]:.1f}"
    for (ax, ay), (bx, by) in zip(tips, tips[1:]):
        d += f" Q{(ax + bx) / 2 - 9 * k:.1f} {(ay + by) / 2:.1f} {bx:.1f} {by:.1f}"
    d += f" L{x - 20:.1f} {y + 4:.1f} Q{x - 26:.1f} {y - 3:.1f} {x - 18:.1f} {y - 10:.1f}Z"
    web = p(d, mix(cor, mix(CINZA, KRAFT, .4), .5))
    dedos = "".join(f'<path d="M{heel[0]:.1f} {heel[1]:.1f} L{tx:.1f} {ty:.1f}" stroke="{cor}" stroke-width="3.6" stroke-linecap="round"/>' for tx, ty in tips)
    return web + dedos + f'<ellipse cx="{x - 8}" cy="{y - 4}" rx="13" ry="7" fill="{cor}"/>'


def iara(pose="corpo"):
    """Em pé de perfil, virada para a direita: corpo pesado inclinado, pescoço grosso dobrado em S, bico longo deitado
    sobre o peito com a bolsa gular por baixo (corpo); feliz: cabeça erguida, bico na horizontal, olho sorrindo e uma asa
    meio aberta, como quem aprova."""
    feliz = pose == "feliz"
    chao = 570
    # postura ereta e imponente: o corpo bem inclinado para cima (peito alto), não horizontal de ganso
    G = lambda pts: mover(girar(pts, -14, 236, 450), 10, -26)
    NY = -16 if feliz else -30   # pescoço e cabeça sobem junto com o peito
    s = [SOMBRA_CHAO.format(cx=250, cy=chao + 2, rx=170, ry=12)]
    # pernas curtas e grossas, pés grandes
    s.append(camada(faixa("M206 500 L202 552", PERNA_I, 22) + _pe_pelicano(200, chao - 2, .95, mix(PERNA_I, SEPIA, .4)), 1))
    # cauda curta escura
    s.append(camada(p(franja(suave(G([(118, 432), (82, 446), (58, 462), (64, 470), (100, 462), (130, 452)])), 3, 8, 71), PARDO_ESC), 1))
    # corpo pesado e inclinado (o peito mais alto)
    corpo = G(girar([(100, 452), (120, 412), (172, 384), (244, 374), (316, 384), (356, 414), (364, 456), (342, 494), (288, 514), (214, 516), (142, 500), (106, 478)], -22, 236, 450))
    D = suave(corpo)
    s.append(camada(p(franja(D, 3, 8, 72), PARDO), 2, extra=' class="tronco"'))
    s.append(recortado(D, p(suave(G([(120, 480), (220, 470), (330, 450), (360, 470), (300, 520), (140, 520)])), mix(PARDO_ESC, PARDO, .3))
                       + p(suave(G([(330, 400), (356, 430), (358, 470), (334, 470), (326, 430)])), mix(PARDO, SEPIA, .3)), 1))
    s.append(camada(faixa("M252 504 L258 552", PERNA_I, 22) + _pe_pelicano(256, chao, 1.0), 2))
    # asa dobrada: coberteiras cinza-prateadas com a borda clara, rêmiges pretas passando da cauda
    import random as _r
    rr = _r.Random(9)
    if feliz:
        asa = G([(132, 420), (150, 360), (200, 318), (260, 300), (300, 312), (316, 352), (300, 408), (240, 446), (170, 452)])
    else:
        asa = G(girar([(116, 440), (156, 404), (226, 392), (300, 404), (330, 432), (310, 466), (240, 482), (158, 476)], -22, 236, 450))
    prim = G([(150, 450), (100, 474), (60, 484), (90, 492), (170, 484), (240, 472)] if not feliz else [(160, 440), (110, 470), (70, 484), (100, 490), (180, 472)])
    s.append(camada(p(franja(suave(prim), 4, 12, 73), mix(SEPIA, MARINHO, .2)), 2))
    DA = suave(asa)
    penas = []
    xs = [a[0] for a in asa]; ys = [a[1] for a in asa]
    for fila, y0 in enumerate(range(int(min(ys)) + 10, int(max(ys)) - 4, 15)):
        x = min(xs) + rr.uniform(0, 12)
        while x < max(xs):
            wv = rr.uniform(24, 36); hv = rr.uniform(10, 14); yy = y0 + rr.uniform(-3, 3); inc = rr.uniform(4, 10)
            penas.append(p(f"M{x:.0f} {yy:.0f} C{x + wv * .25:.0f} {yy - 3:.0f} {x + wv * .8:.0f} {yy - 1:.0f} {x + wv:.0f} {yy + inc:.0f} "
                           f"C{x + wv * .7:.0f} {yy + hv + inc * .5:.0f} {x + wv * .25:.0f} {yy + hv:.0f} {x:.0f} {yy:.0f}Z",
                           mix(CINZA, CARTA if fila < 3 else PARDO_ESC, max(0, rr.uniform(.04, .22)) if fila < 3 else .12 * fila)))
            x += wv * rr.uniform(.7, .92)
    s.append(camada(p(franja(DA, 3.4, 11, 74), CINZA), 3, extra=' class="asa"'))
    s.append(recortado(DA, "".join(penas), 1))
    # pescoço grosso dobrado em S; a cabeça fica baixa, quase nos ombros
    if feliz:
        pesc = [(300, 384), (324, 346), (320, 310), (318, 282), (336, 256), (370, 252), (386, 276), (374, 310), (382, 348), (364, 392)]
        cx, cy = 360, 256
    else:
        pesc = [(300, 384), (322, 356), (320, 330), (318, 306), (336, 284), (370, 280), (386, 302), (376, 328), (384, 356), (364, 392)]
        cx, cy = 360, 286
    # a base do pescoço fica onde estava (no peito); o resto sobe NY, esticando o pescoço em S
    pesc = [(x, y + NY * max(0.0, min(1.0, (390 - y) / 90))) for x, y in pesc]
    cy += NY
    DP = suave(pesc)
    s.append(camada(p(franja(DP, 2.2, 7, 75), NUCA), 2, extra=' class="pescoco"'))
    s.append(recortado(DP, faixa(suave([(cx + 18, cy + 14), (cx + 12, cy + 50), (cx + 20, cy + 96), (cx + 8, cy + 140)], False), CREME, 9)
                       + p(suave([(cx - 10, cy + 116), (cx + 30, cy + 110), (cx + 30, cy + 150), (cx - 10, cy + 150)]), mix(AMARELO, CARTA, .55)), 2))
    # lenço de capitã: triângulo azul-marinho amarrado na base do pescoço, com a borda amarela
    lx, ly = (318, 350) if not feliz else (316, 342)
    s.append(camada(p(suave([(lx - 22, ly - 8), (lx + 56, ly - 14), (lx + 64, ly), (lx + 26, ly + 34, 0), (lx - 10, ly + 8)]), MARINHO)
                    + faixa(f"M{lx - 18} {ly - 4} L{lx + 58} {ly - 9}", AMARELO, 3) + f'<circle cx="{lx + 54}" cy="{ly - 4}" r="6" fill="{AZUL_ESC}"/>', 3))
    # cabeça branca, coroa amarelada; bico longo e reto (≈ o pescoço), gancho vermelho, bolsa gular escura por baixo
    g = [f'<g class="cabeca">']
    cab = [(cx - 26, cy - 2), (cx - 18, cy - 26), (cx + 4, cy - 34), (cx + 26, cy - 26), (cx + 34, cy - 6), (cx + 26, cy + 14), (cx, cy + 22), (cx - 20, cy + 14)]
    DCb = suave(cab)
    if feliz:
        ang = 4      # bico quase na horizontal
    else:
        ang = 34     # bico deitado sobre o peito
    L = 150
    bx0, by0 = cx + 24, cy - 2
    def R(dx, dy):
        a = math.radians(ang); c, sn = math.cos(a), math.sin(a)
        return (bx0 + dx * c - dy * sn, by0 + dx * sn + dy * c)
    sup = [R(-8, -12), R(L * .5, -9), R(L - 8, -6), R(L - 2, -1), R(L - 6, 4), R(L * .5, 4), R(-6, 8)]
    gancho = [R(L - 14, -6), R(L + 2, -6), R(L + 6, 2), R(L, 9), R(L - 4, 4), R(L - 12, 4)]
    bolsa = [R(-6, 6), R(L * .45, 4), R(L - 12, 5), R(L * .74, 20 if feliz else 17), R(L * .42, 36 if feliz else 30), R(L * .12, 30), R(0, 22)]
    rugas = "".join(f'<path d="M{R(L * a, 7)[0]:.1f} {R(L * a, 7)[1]:.1f} Q{R(L * (a - .04), 18)[0]:.1f} {R(L * (a - .04), 18)[1]:.1f} {R(L * (a - .1), 26 - a * 14)[0]:.1f} {R(L * (a - .1), 26 - a * 14)[1]:.1f}" '
                    f'stroke="{mix(BOLSA, CARTA, .35)}" stroke-width="1.3" fill="none" opacity=".7"/>' for a in (.25, .42, .58))
    g.append(camada(p(suave(bolsa), BOLSA) + rugas
                    + f'<path d="{suave(bolsa[2:6], False)}" fill="none" stroke="{mix(BOLSA, CARTA, .45)}" stroke-width="2" opacity=".8"/>', 2))
    g.append(camada(p(franja(DCb, 1.8, 6, 76), CREME)
                    + recortado_simples(DCb, p(suave([(cx - 30, cy - 10), (cx - 10, cy - 40), (cx + 30, cy - 34), (cx + 36, cy - 14), (cx + 6, cy - 22)]), mix(AMARELO, CARTA, .4))), 3))
    risco = f'<path d="M{R(2, 1)[0]:.1f} {R(2, 1)[1]:.1f} L{R(L - 10, 0)[0]:.1f} {R(L - 10, 0)[1]:.1f}" stroke="{mix(BICO_I, SEPIA, .4)}" stroke-width="1.4"/>'
    g.append(camada(p(suave(sup), BICO_I) + p(suave(gancho), mix(AMARELO_ESC, "#c4473a", .55)) + risco, 3))
    ox, oy = cx + 8, cy - 8
    if feliz:
        g.append(fino(f'<ellipse cx="{ox}" cy="{oy}" rx="8.5" ry="7" fill="{mix(CINZA, "#c98a7a", .4)}"/>' + olho(ox, oy + 1, 3.6, feliz=True)))
    else:
        g.append(fino(f'<ellipse cx="{ox}" cy="{oy}" rx="8.5" ry="7" fill="{mix(CINZA, "#c98a7a", .4)}"/><circle cx="{ox}" cy="{oy}" r="4.2" fill="{mix(CARTA, AMARELO, .35)}"/>'
                      f'<g class="olho"><circle cx="{ox + .6}" cy="{oy}" r="2.2" fill="{SEPIA}"/></g>'))
    g.append("</g>")
    s.append("".join(g))
    return "".join(s), (30, 196, 520, 380)


def recortado_simples(clip_d, conteudo):
    cid = _novo_id("rs")
    return f'<clipPath id="{cid}"><path d="{clip_d}"/></clipPath><g clip-path="url(#{cid})">{conteudo}</g>'
