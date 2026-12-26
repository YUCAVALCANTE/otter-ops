"""Os três bichos do porto de Luma, recortados em papel em camadas (cada peça do corpo é uma folha com sombra
sobre a de trás). Sem contorno: a anatomia aparece pelo recorte, pelas camadas e pela luz.

- Otter: lontra-neotropical (Lontra longicaudis). Corpo longo e cilíndrico, cabeça larga e achatada, focinho curto e
  largo com a almofada do nariz preta e nua, orelhas pequenas e redondas, pescoço tão grosso quanto a cabeça,
  pernas curtas (as de trás mais longas), pés de cinco dedos com membrana até a ponta, cauda grossa na base e
  cônica até a ponta; dorso marrom-escuro, lábio e garganta creme-prateados.
- Davi: filhote de marreca-ananaí (Amazonetta brasiliensis). Penugem marrom-escura por cima, face e peito amarelados
  com a faixa escura do olho, bico curto cinza-escuro, pés e dedos com membrana; asa curta de filhote.
- Mestra Iara: pelicano-pardo (Pelecanus occidentalis). Corpo cinza-pardo com as penas das costas debruadas de claro,
  cabeça branca com a coroa amarelada, nuca e pescoço castanho-escuros (plumagem de reprodução), bico comprido e
  achatado com o gancho na ponta, bolsa gular escura sob o bico, pernas curtas e pretas com os quatro dedos unidos.
Cada função devolve (svg, viewbox).
"""
from material import (franja, camada, fino, guache, p, mix, alfinete, MARINHO, AZUL, AMARELO, KRAFT, CARTA, SEPIA,
                      LONTRA, LONTRA_ESC, LONTRA_CLARA, KRAFT_ESC, KRAFT_CLARO, CINZA, CINZA_ESC, CREME, AMARELO_ESC,
                      AZUL_ESC, AZUL_CLARO)

SOMBRA_CHAO = '<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#17202e" opacity=".22" filter="url(#sombra)"/>'


OLHO_FECHADO = False  # para a pose de piscar (mesmo desenho, só o olho vira uma linha curva)


def olho(cx, cy, r, cor=SEPIA, brilho=True, cls="olho"):
    if OLHO_FECHADO:
        return (f'<g class="{cls}"><path d="M{cx - r * 1.05:.1f} {cy - r * .1:.1f} Q{cx} {cy + r * .75:.1f} {cx + r * 1.05:.1f} {cy - r * .1:.1f}" '
                f'fill="none" stroke="{cor}" stroke-width="{r * .5:.1f}" stroke-linecap="round"/></g>')
    s = f'<g class="{cls}"><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .9:.1f}" fill="{cor}"/>'
    if brilho:
        s += f'<circle cx="{cx - r * .3:.1f}" cy="{cy - r * .32:.1f}" r="{r * .3:.1f}" fill="#fffaf0"/>'
    return s + "</g>"


# ================================================================ OTTER (lontra-neotropical)
def _lontra_cabeca(boca_aberta=False):
    """Cabeça de perfil virada para a direita, origem livre (coordenadas do desenho em pé)."""
    s = []
    cabeca = ("M462 152 C478 124 518 110 556 113 C586 116 606 126 619 138 C628 146 631 156 625 164 "
              "C613 173 592 177 572 177 C548 181 520 187 498 191 C480 188 466 172 462 152Z")
    coroa = "M470 140 C492 118 528 110 560 114 C584 117 600 124 612 134 C590 128 566 126 540 129 C515 132 490 140 470 152Z"
    labio = ("M625 160 C612 173 590 179 570 179 C552 182 534 186 516 190 C530 196 552 196 572 192 "
             "C590 189 606 184 614 178 C620 174 625 168 625 160Z")
    if boca_aberta:
        labio = ("M625 160 C612 171 590 175 570 176 C556 177 545 179 535 182 C552 190 575 194 598 190 "
                 "C612 186 622 176 625 160Z")
    s.append(camada(p(cabeca, LONTRA) + p(coroa, LONTRA_ESC, ' opacity=".75"'), 3))
    s.append(camada(p(labio, LONTRA_CLARA), 3))
    if boca_aberta:
        s.append(fino(p("M600 178 C590 186 570 190 548 186 C566 182 584 180 600 178Z", mix(SEPIA, "#b0453a", .35))))
    # orelha pequena e redonda, baixa e para trás
    s.append(fino(p("M496 132 C494 120 506 112 516 116 C524 120 522 132 514 136 C506 139 498 138 496 132Z", LONTRA_ESC)
                  + p("M501 130 C501 122 509 118 514 121 C518 125 515 131 509 133Z", SEPIA, ' opacity=".7"')))
    # nariz: almofada preta e nua na ponta do focinho
    s.append(fino(p("M612 141 C622 136 632 142 631 151 C630 158 621 159 615 155 C609 151 607 145 612 141Z", SEPIA)
                  + '<ellipse cx="619" cy="143" rx="4" ry="2" fill="#fffaf0" opacity=".45"/>'))
    s.append(fino(olho(566, 135, 6.2)))
    # bigodes: fios de linha creme saindo do focinho
    b = []
    for (x0, y0, x1, y1, cx, cy) in ((598, 160, 662, 146, 632, 148), (600, 164, 666, 164, 634, 160), (598, 168, 658, 182, 630, 172),
                                     (592, 166, 646, 192, 620, 180), (596, 158, 650, 130, 625, 140)):
        b.append(f'<path d="M{x0} {y0} Q{cx} {cy} {x1} {y1}" stroke="{CREME}" stroke-width="1.5" fill="none" stroke-linecap="round"/>')
    # vibrissas pretas pontuando o lábio
    b += [f'<circle cx="{x}" cy="{y}" r="1.4" fill="{SEPIA}" opacity=".6"/>' for x, y in ((596, 160), (602, 163), (594, 167), (601, 168))]
    s.append(fino("".join(b)))
    return "".join(s)


def _pe_palmado(x, y, comp=46, cor=LONTRA, lado=1):
    """Pé com cinco dedos e membrana até a ponta (visto de lado: leque baixo com as garras)."""
    c = cor
    d = (f"M{x} {y - 14} C{x + 6 * lado} {y - 16} {x + comp * .55 * lado:.0f} {y - 10} {x + comp * lado} {y - 3} "
         f"C{x + (comp + 4) * lado} {y} {x + comp * lado} {y + 2} {x + (comp - 6) * lado} {y + 2} L{x - 8 * lado} {y + 2} "
         f"C{x - 12 * lado} {y - 2} {x - 8 * lado} {y - 12} {x} {y - 14}Z")
    dedos = "".join(f'<path d="M{x + comp * (.38 + k * .15) * lado:.0f} {y - 8 + k * 1.5:.1f} l{8 * lado} {5 - k}" stroke="{mix(c, SEPIA, .6)}" stroke-width="1.3" fill="none" opacity=".7"/>' for k in range(4))
    garras = "".join(f'<path d="M{x + comp * (.5 + k * .14) * lado:.0f} {y + 1} l{4 * lado} 2" stroke="{SEPIA}" stroke-width="1.6" stroke-linecap="round"/>' for k in range(4))
    return p(d, c) + dedos + garras


def _pelo(d, cor, alt=2, amp=3.2, seed=1, onde=None, extra=""):
    """Peça de pelagem: o recorte em franja fina (picotes de tesoura) no lugar da borda lisa."""
    return camada(p(franja(d, amp, 6.5, seed, onde), cor, extra), alt)


def otter(pose="corpo"):
    """pose: corpo (em pé, alerta), feliz (de pé nas patas de trás, patas da frente para cima), pensa (sentada, pata no queixo)."""
    if pose == "feliz":
        return _otter_em_pe()
    if pose == "pensa":
        return _otter_sentada()
    s = [SOMBRA_CHAO.format(cx=300, cy=322, rx=280, ry=12)]
    chao = 320
    # pernas do lado de lá (mais escuras, atrás do corpo)
    pe = f"M412 226 C418 204 452 200 466 218 C474 232 468 256 464 274 C462 288 462 298 464 {chao - 12} L472 {chao - 8} L436 {chao - 8} C432 296 426 280 420 266 C412 254 408 240 412 226Z"
    ph = f"M168 214 C176 186 226 180 246 202 C258 218 252 244 242 264 C236 278 234 292 236 {chao - 14} L242 {chao - 8} L206 {chao - 8} C202 294 194 280 182 268 C170 256 162 236 168 214Z"
    s.append(f'<g transform="translate(26 0)">' + camada(p(pe, LONTRA_ESC) + _pe_palmado(452, chao - 2, 40, LONTRA_ESC), 1) + "</g>"
             + f'<g transform="translate(22 0)">' + camada(p(ph, LONTRA_ESC) + _pe_palmado(222, chao - 2, 44, LONTRA_ESC), 1) + "</g>")
    # corpo + cauda numa peça só (a cauda nasce do corpo, sem emenda); picotes de pelo no lombo e na barriga
    corpo = ("M470 150 C430 128 360 112 290 116 C220 120 165 140 135 168 C100 198 56 240 14 270 "
             "C9 274 14 279 23 276 C70 260 115 240 142 230 C172 240 212 248 262 248 C322 248 380 246 420 238 "
             "C456 230 486 212 500 192 C505 176 495 160 470 150Z")
    lombo = lambda x, y: 1.0 if (130 < x < 470) else .25
    s.append(_pelo(corpo, LONTRA, 2, 2.4, 3, lombo, ' class="tronco"'))
    # dorso mais escuro, cortado em franja por cima da peça do corpo
    dorso = ("M468 150 C430 130 360 114 290 118 C220 122 166 142 137 170 C104 199 62 238 22 266 "
             "C70 246 112 222 150 200 C200 178 270 166 340 164 C400 162 440 164 470 168Z")
    s.append(_pelo(dorso, LONTRA_ESC, 2, 2.2, 5))
    # peito e barriga claros (a garganta creme desce pelo peito)
    peito = "M512 186 C496 212 460 232 420 240 C390 246 360 248 330 248 C370 238 410 224 440 206 C468 190 490 176 506 166Z"
    s.append(_pelo(peito, LONTRA_CLARA, 2, 2.6, 7))
    # pernas do lado de cá: ombro e coxa largos que somem no corpo, punho, pé palmado
    pf = f"M386 232 C390 204 430 196 450 214 C462 228 458 250 452 270 C448 284 448 296 452 {chao - 12} L460 {chao - 6} L422 {chao - 6} C418 300 414 284 408 268 C400 254 384 250 386 232Z"
    ph2 = f"M138 214 C146 182 202 174 226 196 C242 212 238 240 228 262 C222 276 220 290 222 {chao - 14} L230 {chao - 6} L192 {chao - 6} C188 296 180 280 166 266 C150 252 132 236 138 214Z"
    s.append(_pelo(pf, LONTRA, 3, 2.4, 9) + _pelo(ph2, LONTRA, 3, 2.4, 11)
             + camada(_pe_palmado(442, chao, 44) + _pe_palmado(210, chao, 48), 3, extra=' class="pernas"'))
    s.append(f'<g class="cabeca">{_lontra_cabeca()}</g>')
    return "".join(s), (0, 80, 680, 260)


def _cabeca_em_pe(tx, ty, rot, boca=False):
    """A mesma cabeça da lontra posta no alto do tronco erguido."""
    return f'<g class="cabeca"><g transform="translate({tx} {ty}) rotate({rot} 540 160)">{_lontra_cabeca(boca_aberta=boca)}</g></g>'


def _tronco_erguido(dx=0, inclina=0):
    """Tronco da lontra em pé: cilindro comprido, pescoço tão largo quanto a cabeça, quadril mais largo."""
    tronco = ("M318 170 C334 204 338 250 334 300 C330 350 322 392 302 426 C288 450 262 464 234 462 "
              "C204 458 186 432 182 398 C176 342 184 276 198 224 C206 192 220 166 240 152 C264 138 302 146 318 170Z")
    dorso = ("M240 152 C220 166 206 192 198 224 C184 276 176 342 182 398 C186 432 204 458 234 462 "
             "C214 440 206 400 206 350 C206 290 214 232 232 192 C242 172 254 158 272 148Z")
    garganta = ("M324 180 C336 214 338 262 332 318 C326 362 316 398 298 424 C278 436 256 432 248 414 "
                "C262 384 268 332 268 282 C268 238 274 204 290 180 C300 168 316 168 324 180Z")
    g = f'<g transform="translate({dx} 0) rotate({inclina} 256 460)">'
    g += _pelo(tronco, LONTRA, 2, 3.0, 21, None, ' class="tronco"') + _pelo(dorso, LONTRA_ESC, 2, 3.6, 22) + _pelo(garganta, LONTRA_CLARA, 2, 2.4, 23)
    return g + "</g>"


def _otter_em_pe():
    """De pé nas patas de trás (a lontra 'periscópio'), patas da frente erguidas, boca aberta de alegria."""
    s = [SOMBRA_CHAO.format(cx=230, cy=482, rx=170, ry=12)]
    chao = 480
    cauda = "M226 392 C186 418 128 450 60 468 C48 472 50 481 62 481 C132 481 208 472 268 446Z"
    s.append(_pelo(cauda, LONTRA, 2, 2.6, 31))
    s.append(camada(p(f"M266 384 C296 394 304 432 294 462 L300 {chao - 6} L264 {chao - 6} C264 452 252 422 250 398Z", LONTRA_ESC)
                    + _pe_palmado(278, chao - 2, 40, LONTRA_ESC), 1))
    s.append(_tronco_erguido())
    s.append(_pelo(f"M222 366 C264 370 284 416 272 456 L276 {chao - 4} L234 {chao - 4} C236 444 220 414 206 392 C200 380 208 366 222 366Z", LONTRA, 3, 2.4, 33)
             + camada(_pe_palmado(252, chao, 46), 3))

    def braco(ox, oy, cor, alt, sd):
        d = (f"M{ox} {oy} C{ox + 26} {oy - 6} {ox + 50} {oy - 30} {ox + 58} {oy - 62} C{ox + 62} {oy - 74} {ox + 56} {oy - 82} {ox + 46} {oy - 78} "
             f"C{ox + 38} {oy - 58} {ox + 20} {oy - 42} {ox - 6} {oy - 28} C{ox - 14} {oy - 16} {ox - 8} {oy - 2} {ox} {oy}Z")
        mao = (f"M{ox + 44} {oy - 72} C{ox + 42} {oy - 88} {ox + 52} {oy - 96} {ox + 58} {oy - 94} C{ox + 62} {oy - 100} {ox + 70} {oy - 98} {ox + 70} {oy - 90} "
               f"C{ox + 76} {oy - 90} {ox + 78} {oy - 82} {ox + 72} {oy - 74} C{ox + 66} {oy - 66} {ox + 52} {oy - 62} {ox + 44} {oy - 72}Z")
        garras = "".join(f'<path d="M{ox + gx} {oy + gy} l{dx} {dy}" stroke="{SEPIA}" stroke-width="1.6" stroke-linecap="round"/>'
                         for gx, gy, dx, dy in ((56, -95, -1, -4), (64, -99, 0, -4), (71, -92, 2, -3), (76, -84, 3, -2)))
        return _pelo(d, cor, alt, 2.0, sd) + camada(p(mao, cor) + garras, alt)
    s.append(braco(300, 318, LONTRA_ESC, 2, 34))
    s.append(_cabeca_em_pe(-238, -2, -8, boca=True))
    s.append(braco(280, 332, LONTRA, 3, 35))
    return "".join(s), (20, 50, 440, 450)


def _otter_sentada():
    """Sentada sobre a cauda, corpo um pouco curvado, uma pata no queixo e a cabeça inclinada: pensando."""
    s = [SOMBRA_CHAO.format(cx=230, cy=482, rx=190, ry=12)]
    chao = 480
    cauda = "M214 428 C170 446 110 460 40 468 C28 470 28 480 40 481 C120 484 196 480 250 468Z"
    s.append(_pelo(cauda, LONTRA, 2, 2.6, 41))
    s.append(camada(p(f"M284 412 C314 420 326 448 320 {chao - 8} L274 {chao - 8} C266 452 266 432 266 418Z", LONTRA_ESC) + _pe_palmado(296, chao - 2, 42, LONTRA_ESC), 1))
    s.append(_tronco_erguido(dx=4, inclina=4))
    s.append(_pelo(f"M236 398 C280 400 302 432 296 {chao - 4} L248 {chao - 4} C240 452 226 432 218 416 C214 404 224 396 236 398Z", LONTRA, 3, 2.4, 43)
             + camada(_pe_palmado(264, chao, 46), 3))
    s.append(_cabeca_em_pe(-236, 14, 9))
    # pata da frente dobrada até o queixo
    braco = "M262 276 C294 280 318 258 328 230 C332 218 342 212 350 216 C358 220 356 232 348 240 C338 264 314 294 272 302 C260 302 254 284 262 276Z"
    mao = "M340 218 C338 204 348 194 358 196 C368 196 374 206 370 216 C366 224 354 228 344 226Z"
    garras = "".join(f'<path d="M{x} {y} l3 -3" stroke="{SEPIA}" stroke-width="1.6" stroke-linecap="round"/>' for x, y in ((358, 196), (366, 200), (370, 208)))
    s.append(_pelo(braco, LONTRA, 4, 2.0, 44) + camada(p(mao, LONTRA) + garras, 4))
    return "".join(s), (20, 60, 440, 440)


def otter_cabeca():
    """Cabeça e ombros, de perfil para a direita (para o celular e o retrato)."""
    s = []
    ombro = "M380 340 C390 260 430 210 480 196 C520 186 560 196 590 220 C620 246 640 290 646 340Z"
    s.append(_pelo(ombro, LONTRA, 2, 3, 51) + _pelo("M380 340 C390 260 430 210 480 196 C452 222 432 270 428 340Z", LONTRA_ESC, 2, 3, 52))
    s.append(_pelo("M512 340 C516 290 536 250 566 226 C600 236 632 286 640 340Z", LONTRA_CLARA, 2, 2.4, 53))
    s.append(f'<g class="cabeca"><g transform="translate(-10 40)">{_lontra_cabeca()}</g></g>')
    return "".join(s), (370, 120, 310, 220)


# ================================================================ DAVI (filhote de marreca-ananaí)
def _prancheta(x, y, ang=-8, w=74, h=92):
    """A prancheta do Davi com o cronograma bonito demais (barras retas, tudo em dia)."""
    barras = "".join(f'<rect x="{x + 12 + k * 7}" y="{y + 26 + k * 12}" width="{26}" height="6" fill="{[AZUL, AMARELO, AZUL, AMARELO, AZUL][k]}"/>' for k in range(5))
    linhas = "".join(f'<line x1="{x + 8}" y1="{y + 23 + k * 12}" x2="{x + w - 8}" y2="{y + 23 + k * 12}" stroke="{AZUL_CLARO}" stroke-width=".8"/>' for k in range(6))
    corpo = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{KRAFT}"/>'
             f'<rect x="{x + 5}" y="{y + 10}" width="{w - 10}" height="{h - 15}" fill="{CREME}"/>' + linhas + barras
             + f'<path d="M{x + w - 22} {y + h - 18} l5 5 l10 -12" stroke="{AZUL_ESC}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
             + f'<rect x="{x + w / 2 - 14}" y="{y - 5}" width="28" height="12" rx="3" fill="{MARINHO}"/>')
    return f'<g transform="rotate({ang} {x + w / 2} {y + h / 2})">{camada(corpo, 3, "kra")}</g>'


def davi(pose="corpo"):
    """Filhote de marreca-ananaí em pé, de perfil para a direita: cabeça grande de filhote, corpo em ovo, penugem
    em franja, faixa escura atravessando o olho, bico curto e chato, pés palmados; segura a prancheta."""
    feliz = pose == "feliz"
    s = [SOMBRA_CHAO.format(cx=200, cy=372, rx=110, ry=10)]
    chao = 370
    PENA = mix(KRAFT, SEPIA, .62)    # penugem marrom-escura do dorso
    PENA2 = mix(KRAFT, SEPIA, .45)
    FACE = mix(AMARELO, CARTA, .4)   # face e peito amarelo-palha do filhote
    PERNA = mix(MARINHO, SEPIA, .45) # pés escuros de filhote
    pernas = (f'<path d="M188 318 L184 {chao - 8} M216 318 L222 {chao - 8}" stroke="{PERNA}" stroke-width="7" stroke-linecap="round" fill="none"/>'
              + p(f"M168 {chao} C170 {chao - 10} 180 {chao - 12} 186 {chao - 10} C196 {chao - 12} 204 {chao - 6} 208 {chao}Z", PERNA)
              + p(f"M208 {chao} C212 {chao - 10} 222 {chao - 12} 228 {chao - 10} C238 {chao - 12} 246 {chao - 6} 250 {chao}Z", PERNA)
              + "".join(f'<path d="M{x} {chao} l{dx} -7" stroke="{mix(PERNA, CARTA, .3)}" stroke-width="1" opacity=".6"/>' for x, dx in ((178, 6), (192, 2), (220, 6), (234, 2))))
    s.append(camada(pernas, 1))
    # corpo em ovo, mais alto na frente, com o tufo da cauda atrás
    corpo = ("M118 286 C110 252 132 226 170 220 C214 212 258 228 266 262 C274 300 248 330 204 332 "
             "C166 334 126 318 118 286Z M126 270 C110 266 100 258 96 248 C110 248 124 252 134 258Z")
    s.append(camada(p(franja(corpo, 4.2, 6, 61), PENA), 2, extra=' class="tronco"'))
    # peito e barriga amarelo-palha
    s.append(camada(p(franja("M266 262 C272 300 246 330 204 332 C178 334 158 324 146 308 C178 312 214 302 238 284 C252 272 260 262 266 262Z", 3.6, 6, 62), FACE), 2))
    # manchas claras no dorso (o desenho típico do filhote de pato)
    s.append(fino(p("M150 252 C158 244 170 244 174 252 C170 260 158 262 150 252Z", FACE, ' opacity=".9"')
                  + p("M120 286 C126 280 136 280 138 288 C134 294 124 294 120 286Z", FACE, ' opacity=".9"')))
    if feliz:
        asa = "M174 266 C158 258 144 240 142 222 C158 226 178 242 198 256 C194 266 184 270 174 266Z"
    else:
        asa = "M148 270 C162 252 196 248 222 262 C236 272 230 294 212 302 C190 310 160 300 148 270Z"
    s.append(camada(p(franja(asa, 3.2, 6, 63), PENA2), 3))
    # cabeça grande e redonda (proporção de filhote), coroa escura, face amarela
    s.append('<g transform="translate(-6 30)">')
    cab = "M198 176 C192 140 216 116 250 118 C284 120 304 146 298 178 C294 206 268 222 242 220 C216 218 202 200 198 176Z"
    coroa = "M204 156 C206 130 228 116 252 118 C276 120 294 134 298 152 C284 145 266 142 248 143 C230 144 216 148 204 156Z"
    nuca = "M200 166 C196 186 202 204 218 214 C214 196 214 180 222 166Z"
    s.append(camada(p(franja(cab, 2.6, 5.5, 64), FACE) + p(franja(coroa, 2.6, 5.5, 65), PENA) + p(nuca, PENA), 3, extra=' class="cabeca-d"'))
    # faixa escura do olho (do bico até a nuca) e mancha escura da bochecha
    s.append(fino(p("M294 170 C284 168 274 167 264 168 C254 169 244 172 234 177 C246 176 256 175 266 174 C276 173 286 173 294 174Z", PENA)
))
    s.append(fino(olho(272, 166, 5.4, cls="olho")))
    # bico curto e chato, cinza-escuro, com a unha clara na ponta
    bico = "M294 168 C306 164 320 165 330 170 C335 173 333 178 326 178 C314 180 302 180 294 178Z"
    s.append(camada(p(bico, mix(MARINHO, SEPIA, .5)) + '<path d="M298 174 L328 174" stroke="#0e141c" stroke-width="1" opacity=".5"/>'
                    + p("M325 168 C331 168 335 172 333 176 C330 176 327 174 325 168Z", CINZA)
                    + '<ellipse cx="306" cy="170" rx="2.4" ry="1.2" fill="#0e141c" opacity=".6"/>', 3))
    s.append("</g>")
    s.append(_prancheta(236, 244 if not feliz else 214, ang=-10 if not feliz else 12))
    return "".join(s), (80, 120, 300, 270)


# ================================================================ MESTRA IARA (pelicano-pardo)
def iara(pose="corpo"):
    """Pelicano-pardo em pé de perfil, virado para a direita: corpo pesado e baixo, pescoço grosso em S,
    bico comprido deitado sobre o peito (corpo) ou erguido de satisfação (feliz)."""
    feliz = pose == "feliz"
    s = [SOMBRA_CHAO.format(cx=240, cy=572, rx=190, ry=12)]
    chao = 570
    PERNA = mix(SEPIA, MARINHO, .3)
    PARDO = mix(CINZA, KRAFT, .3)
    PARDO_ESC = mix(CINZA_ESC, SEPIA, .35)
    NUCA = mix(KRAFT_ESC, SEPIA, .5)
    BRANCO = CREME
    COROA = mix(AMARELO, CARTA, .4)
    BICO = mix(CINZA, KRAFT_CLARO, .5)
    BOLSA = mix(SEPIA, MARINHO, .25)
    # pernas curtas e grossas; pés grandes com os quatro dedos unidos pela membrana
    pernas = (f'<path d="M222 500 L216 {chao - 12} M268 500 L276 {chao - 12}" stroke="{PERNA}" stroke-width="17" stroke-linecap="round" fill="none"/>'
              + p(f"M176 {chao} C184 {chao - 18} 202 {chao - 20} 216 {chao - 16} C232 {chao - 20} 248 {chao - 12} 252 {chao}Z", PERNA)
              + p(f"M240 {chao} C248 {chao - 18} 266 {chao - 20} 280 {chao - 16} C296 {chao - 20} 312 {chao - 12} 316 {chao}Z", PERNA)
              + "".join(f'<path d="M{x} {chao} l{dx} -12" stroke="{mix(PERNA, CARTA, .3)}" stroke-width="1.2" opacity=".6"/>' for x, dx in ((196, 10), (214, 4), (232, -4), (262, 10), (280, 4), (298, -4))))
    s.append(camada(pernas, 1))
    # cauda curta escura
    s.append(camada(p(franja("M110 430 C80 440 56 454 40 470 C66 472 96 464 124 452Z", 3, 8, 71), PARDO_ESC), 1))
    # corpo pesado e comprido, peito para a frente
    corpo = "M96 436 C104 386 166 352 240 348 C312 344 366 370 372 424 C378 470 340 508 268 512 C186 516 90 486 96 436Z"
    s.append(camada(p(franja(corpo, 3.6, 8, 72), PARDO), 2, extra=' class="tronco"'))
    # rêmiges escuras (primárias passando da cauda)
    prim = "M150 450 C120 466 80 478 46 482 C80 492 140 492 200 478 C250 468 290 470 320 460 C280 488 200 500 140 486Z"
    s.append(camada(p(franja(prim, 5, 14, 73), PARDO_ESC), 2))
    # asa dobrada: coberteiras cinza-prateadas, cada pena com a borda clara
    asa = "M120 410 C150 370 236 356 300 376 C334 388 346 418 326 446 C296 476 210 482 146 462 C116 452 106 430 120 410Z"
    import random as _r
    rr = _r.Random(9)
    penas = []
    for fila, (y0, x0, x1) in enumerate(((386, 160, 296), (410, 140, 318), (436, 156, 318))):
        x = x0 + rr.uniform(0, 10)
        while x < x1:
            wv = rr.uniform(22, 38); hv = rr.uniform(9, 14); yy = y0 + rr.uniform(-4, 4); inc = rr.uniform(4, 12)
            penas.append(p(f"M{x:.0f} {yy:.0f} C{x + wv * .25:.0f} {yy - 3:.0f} {x + wv * .8:.0f} {yy - 1:.0f} {x + wv:.0f} {yy + inc:.0f} "
                           f"C{x + wv * .7:.0f} {yy + hv + inc * .5:.0f} {x + wv * .25:.0f} {yy + hv:.0f} {x:.0f} {yy:.0f}Z",
                           mix(CINZA, CARTA, rr.uniform(.05, .3) - fila * .06)))
            penas.append(f'<path d="M{x + 3:.0f} {yy + 2:.0f} C{x + wv * .4:.0f} {yy + 2:.0f} {x + wv * .8:.0f} {yy + 3:.0f} {x + wv - 2:.0f} {yy + inc:.0f}" stroke="{PARDO_ESC}" stroke-width="1" fill="none" opacity=".45"/>')
            x += wv * rr.uniform(.7, .95)
    s.append(camada(p(franja(asa, 4, 12, 74), CINZA), 3, extra=' class="asa"'))
    s.append(fino("".join(penas)))
    # pescoço grosso em S: nuca castanho-escura, frente branca
    if feliz:
        pesc = "M294 386 C328 354 330 316 322 288 C314 258 318 230 340 210 L390 218 C370 238 364 262 372 290 C384 330 384 368 356 408Z"
        frente = "M374 226 L390 218 C370 238 364 262 372 290 C384 330 384 368 356 408 C364 368 362 330 356 302 C350 274 352 246 374 226Z"
        cabeca_t = "translate(-2 54)"
    else:
        pesc = "M290 388 C328 356 336 320 326 292 C318 266 322 244 344 226 L394 236 C374 254 370 276 378 300 C390 336 384 374 356 410Z"
        frente = "M378 244 L394 236 C374 254 370 276 378 300 C390 336 384 374 356 410 C364 370 364 334 358 306 C352 280 356 258 378 244Z"
        cabeca_t = "translate(6 76)"
    s.append(camada(p(franja(pesc, 2.6, 7, 75), NUCA) + p(frente, BRANCO, ' opacity=".96"'), 2, extra=' class="pescoco"'))
    cab = "M326 128 C326 104 348 88 372 90 C398 92 412 110 410 132 C408 152 390 164 370 164 C346 164 326 150 326 128Z"
    coroa = "M330 116 C336 98 358 88 378 90 C396 92 408 104 410 118 C394 110 374 106 356 110 C346 112 338 114 330 116Z"
    if feliz:
        bico = "M398 116 C442 92 502 66 544 50 C552 48 556 54 550 58 C514 84 456 118 406 142Z"
        gancho = "M542 50 C552 46 560 50 556 58 C554 62 548 62 546 58 C550 56 550 52 542 50Z"
        bolsa = "M406 142 C454 122 502 92 540 64 C524 98 484 138 444 154 C424 160 406 156 406 142Z"
        olho_xy = (380, 120)
        risco = f'<path d="M404 138 C442 120 492 90 542 56" stroke="{mix(BICO, SEPIA, .4)}" stroke-width="1.6" fill="none"/>'
    else:
        bico = "M400 124 C442 132 492 160 524 198 C530 204 526 210 520 208 C484 184 438 162 398 148Z"
        gancho = "M520 198 C530 202 532 212 524 216 C518 218 514 212 518 208 C522 208 522 202 520 198Z"
        bolsa = "M398 148 C438 164 478 188 516 210 C484 216 442 204 416 186 C400 174 394 160 398 148Z"
        olho_xy = (380, 122)
        risco = f'<path d="M402 136 C442 146 488 172 520 204" stroke="{mix(BICO, SEPIA, .4)}" stroke-width="1.6" fill="none"/>'
    s.append(f'<g transform="{cabeca_t}" class="cabeca">')
    s.append(camada(p(bolsa, BOLSA) + f'<path d="{bolsa}" fill="none" stroke="{mix(BOLSA, CARTA, .25)}" stroke-width="1" opacity=".5" transform="translate(2 -2)"/>', 2))
    s.append(camada(p(franja(cab, 2.0, 6, 76), BRANCO) + p(coroa, COROA), 3))
    s.append(camada(p(bico, BICO) + p(gancho, mix(AMARELO_ESC, "#c4473a", .5)) + risco, 3))
    ox, oy = olho_xy
    s.append(fino(f'<ellipse cx="{ox}" cy="{oy}" rx="9" ry="7.5" fill="{mix(CINZA, "#c98a7a", .4)}"/>'
                  f'<circle cx="{ox}" cy="{oy}" r="4.4" fill="{mix(CARTA, AMARELO, .3)}"/><g class="olho"><circle cx="{ox + .5}" cy="{oy}" r="2.4" fill="{SEPIA}"/></g>'))
    s.append("</g>")
    return "".join(s), (30, 110, 550, 475)
