"""Os 12 lugares do porto como peças da maquete (ícone de cada mundo e casinhas do mapa): cada um é um prédio
de papel recortado em cima de uma base de papelão com a borda ondulada. Caixa 200x200, chão em y=166."""
import math
from material import (camada, fino, p, mix, alfinete, barbante, borda_papelao, MARINHO, AZUL, AMARELO, KRAFT, CARTA,
                      SEPIA, KRAFT_ESC, KRAFT_CLARO, AZUL_CLARO, AZUL_ESC, AMARELO_ESC, CREME, CINZA)

VIEWBOX_ICONE = (0, 0, 200, 200)
CH = 166
BARB = mix(KRAFT_CLARO, CARTA, .3)


def base(x0=14, x1=186):
    return (f'<ellipse cx="100" cy="{CH + 18}" rx="{(x1 - x0) / 2 + 4}" ry="7" fill="#17202e" opacity=".22" filter="url(#sombra)"/>'
            + camada(f'<rect x="{x0}" y="{CH}" width="{x1 - x0}" height="10" fill="{KRAFT}"/>', 2, "kra")
            + borda_papelao(x0, CH + 9, x1 - x0, 8, passo=8, seed=x0))


def telhado(x, y, w, h, cor=MARINHO, beiral=8):
    return p(f"M{x - beiral} {y} L{x + w / 2} {y - h} L{x + w + beiral} {y}Z", cor)


def janelas(x, y, n, w=14, h=16, passo=22, cor=AZUL_ESC):
    return "".join(f'<rect x="{x + i * passo}" y="{y}" width="{w}" height="{h}" fill="{cor}"/>' for i in range(n))


def placa(x, y, t, w=None, cor=CREME, tinta=MARINHO, tam=11):
    w = w or len(t) * tam * .68 + 12
    return (camada(f'<rect x="{x - w / 2}" y="{y - tam}" width="{w}" height="{tam + 6}" fill="{cor}"/>', 2)
            + f'<text x="{x}" y="{y + 1}" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="{tam}" fill="{tinta}">{t}</text>')


def p01():  # Capitania
    s = [base()]
    s.append(camada(f'<rect x="40" y="96" width="104" height="70" fill="{CREME}"/>' + janelas(52, 112, 4, 14, 18, 22) + f'<rect x="84" y="140" width="18" height="26" fill="{MARINHO}"/>', 2))
    s.append(camada(telhado(40, 96, 104, 40), 3))
    s.append(fino(f'<rect x="156" y="40" width="4" height="126" fill="{SEPIA}"/>'))
    s.append(camada(p("M160 42 L196 52 L160 64Z", AMARELO), 2))
    return "".join(s)


def p02():  # Sala de plantas
    s = [base()]
    s.append(camada(f'<rect x="30" y="80" width="140" height="86" fill="{KRAFT_CLARO}"/>', 2, "kra"))
    s.append(camada(f'<rect x="30" y="72" width="140" height="12" fill="{MARINHO}"/>', 3))
    # janela grande com a planta azul (blueprint) do cais
    s.append(camada(f'<rect x="44" y="94" width="112" height="52" fill="{AZUL}"/>'
                    + "".join(f'<line x1="{50 + i * 12}" y1="98" x2="{50 + i * 12}" y2="142" stroke="{AZUL_CLARO}" stroke-width=".7"/>' for i in range(9))
                    + f'<path d="M54 132 L80 132 L80 110 L120 110 L120 126 L148 126" stroke="{CREME}" stroke-width="2.2" fill="none"/>', 1))
    s.append(camada(f'<rect x="120" y="146" width="40" height="10" rx="5" fill="{CREME}"/><rect x="132" y="138" width="34" height="9" rx="4.5" fill="{mix(AZUL_CLARO, CREME, .4)}"/>', 3))
    return "".join(s)


def p03():  # Canteiro do Cais 3
    s = [base()]
    tira = lambda x0, y0, x1, y1, w=6: (lambda a: f"M{x0 - math.sin(a) * w / 2:.1f} {y0 + math.cos(a) * w / 2:.1f} L{x1 - math.sin(a) * w / 2:.1f} {y1 + math.cos(a) * w / 2:.1f} L{x1 + math.sin(a) * w / 2:.1f} {y1 - math.cos(a) * w / 2:.1f} L{x0 + math.sin(a) * w / 2:.1f} {y0 - math.cos(a) * w / 2:.1f}Z")(math.atan2(y1 - y0, x1 - x0))
    t = [tira(60, 166, 84, 52, 8), tira(108, 166, 88, 52, 8), tira(66, 120, 102, 120, 5), tira(40, 50, 176, 50, 8), tira(70, 140, 100, 100, 4)]
    s.append(camada(" ".join(p(x, AMARELO) for x in t), 3))
    s.append(camada(f'<rect x="30" y="40" width="24" height="20" fill="{MARINHO}"/><rect x="74" y="58" width="22" height="18" fill="{MARINHO}"/>', 4))
    s.append(barbante("M160 54 L160 96", BARB, 1.4))
    s.append(camada(f'<rect x="140" y="96" width="40" height="24" fill="{AZUL_ESC}"/>', 4, "kra"))
    s.append(camada(f'<path d="M132 166 L142 140 L152 166Z" fill="{AMARELO}"/><rect x="137" y="150" width="10" height="5" fill="{MARINHO}"/>', 3))
    s.append(alfinete(84, 52, MARINHO, 4) + alfinete(176, 50, AMARELO, 4))
    return "".join(s)


def p04():  # Alojamento das turmas
    s = [base()]
    s.append(camada(f'<rect x="26" y="98" width="148" height="68" fill="{mix(AZUL_CLARO, CREME, .3)}"/>' + janelas(36, 112, 6, 14, 14, 22, MARINHO), 2))
    s.append(camada(p("M18 98 L40 70 L160 70 L182 98Z", AZUL_ESC), 3))
    # capacetes amarelos pendurados no varal
    s.append(barbante("M30 146 L170 146", BARB, 1.2))
    s.append(camada("".join(p(f"M{x - 11} {150} C{x - 11} {136} {x + 11} {136} {x + 11} {150}Z", AMARELO) + f'<rect x="{x - 14}" y="149" width="28" height="4" fill="{AMARELO_ESC}"/>' for x in (54, 90, 126, 156)), 3))
    return "".join(s)


def p05():  # Farol
    s = [base(50, 150)]
    s.append(camada(p("M64 166 C70 150 90 146 100 148 C116 146 132 152 138 166Z", KRAFT_ESC), 1, "kra"))
    w0, w1, top = 44, 28, 54
    faixas = ""
    for i in range(4):
        y0 = 156 - (102 * (i * 2 + 1) / 8); y1 = 156 - (102 * (i * 2 + 2) / 8)
        lx = lambda yy: w0 / 2 + (w1 / 2 - w0 / 2) * (156 - yy) / 102
        faixas += f'<path d="M{100 - lx(y0):.1f} {y0:.1f} L{100 - lx(y1):.1f} {y1:.1f} L{100 + lx(y1):.1f} {y1:.1f} L{100 + lx(y0):.1f} {y0:.1f}Z" fill="{MARINHO}"/>'
    s.append(camada(p(f"M{100 - w0 / 2} 156 L{100 - w1 / 2} {top} L{100 + w1 / 2} {top} L{100 + w0 / 2} 156Z", CREME) + faixas, 2))
    s.append(camada(f'<rect x="78" y="{top - 6}" width="44" height="8" fill="{MARINHO}"/><rect x="88" y="{top - 30}" width="24" height="24" fill="{AMARELO}"/>'
                    f'<path d="M84 {top - 30} L100 {top - 44} L116 {top - 30}Z" fill="{MARINHO}"/>', 3))
    s.append(f'<g opacity=".4">{camada(p(f"M112 {top - 18} L196 {top - 44} L196 {top + 6}Z", mix(AMARELO, CREME, .4)), 1)}</g>')
    return "".join(s)


def p06():  # Sala do quadro (kanban)
    s = [base()]
    s.append(camada(f'<rect x="22" y="70" width="156" height="96" fill="{KRAFT}"/>', 2, "kra"))
    s.append(camada(f'<rect x="32" y="80" width="136" height="76" fill="{CREME}"/>', 1))
    for i in range(3):
        s.append(f'<line x1="{32 + (i + 1) * 136 / 3:.0f}" y1="84" x2="{32 + (i + 1) * 136 / 3:.0f}" y2="152" stroke="{AZUL_CLARO}" stroke-width="1.2"/>')
    notas = [(38, 88, AMARELO), (38, 112, AZUL_CLARO), (38, 134, AMARELO), (84, 92, AMARELO), (84, 118, AZUL_CLARO), (130, 96, mix(AMARELO, CREME, .4))]
    s.append(camada("".join(f'<rect x="{x}" y="{y}" width="28" height="18" fill="{c}"/>' for x, y, c in notas), 2))
    s.append(placa(100, 62, "QUADRO", 70))
    return "".join(s)


def p07():  # Terminal de passageiros
    s = [base()]
    s.append(camada(f'<rect x="26" y="88" width="148" height="78" fill="{CREME}"/><rect x="26" y="88" width="148" height="12" fill="{AZUL}"/>', 2))
    s.append(camada(p("M18 88 L100 58 L182 88Z", MARINHO), 3))
    s.append(camada(f'<rect x="40" y="118" width="120" height="30" fill="{mix(MARINHO, SEPIA, .35)}"/>', 1))
    lis = "".join(f'<rect x="{40 + i * 15}" y="106" width="7.5" height="14" fill="{CREME}"/>' for i in range(8))
    fest = "".join(f'<path d="M{40 + i * 15} 120 q7.5 8 15 0Z" fill="{AMARELO if i % 2 == 0 else CREME}"/>' for i in range(8))
    s.append(camada(f'<rect x="40" y="106" width="120" height="14" fill="{AMARELO}"/>' + lis + fest, 3))
    s.append(camada(f'<rect x="36" y="146" width="128" height="7" fill="{KRAFT}"/>', 3, "kra"))
    return "".join(s)


def p08():  # Armazém
    s = [base()]
    s.append(camada(f'<rect x="28" y="84" width="144" height="82" fill="{KRAFT}"/>' + "".join(f'<rect x="{32 + i * 9}" y="88" width="3" height="78" fill="{KRAFT_ESC}" opacity=".35"/>' for i in range(16)), 2, "kra"))
    s.append(camada(p("M18 88 C50 52 150 52 182 88 L182 96 L18 96Z", MARINHO), 3))
    s.append(camada(f'<rect x="70" y="112" width="60" height="54" fill="{mix(MARINHO, SEPIA, .4)}"/>', 1))
    s.append(camada(f'<rect x="76" y="140" width="24" height="26" fill="{AMARELO}"/><rect x="104" y="128" width="20" height="38" fill="{AZUL}"/>', 2, "kra"))
    s.append(placa(100, 108, "3", 22, tam=12))
    return "".join(s)


def p09():  # Balança e laboratório
    s = [base()]
    s.append(camada(f'<rect x="96" y="80" width="78" height="86" fill="{CREME}"/>' + janelas(106, 96, 2, 18, 16, 30), 2))
    s.append(camada(p("M90 80 L135 56 L180 80Z", AZUL_ESC), 3))
    # gráfico de controle na parede do laboratório
    s.append(camada(f'<rect x="104" y="124" width="62" height="32" fill="{mix(AMARELO, CREME, .6)}"/>'
                    f'<line x1="106" y1="130" x2="164" y2="130" stroke="{AZUL_ESC}" stroke-width="1" stroke-dasharray="3 2"/><line x1="106" y1="150" x2="164" y2="150" stroke="{AZUL_ESC}" stroke-width="1" stroke-dasharray="3 2"/>'
                    f'<path d="M108 142 L116 136 L124 144 L132 138 L140 141 L148 135 L156 143 L162 139" stroke="{MARINHO}" stroke-width="1.6" fill="none"/>', 3))
    # balança de plataforma com o mostrador
    s.append(camada(f'<rect x="20" y="150" width="70" height="16" fill="{MARINHO}"/><rect x="48" y="98" width="8" height="52" fill="{MARINHO}"/>', 2))
    s.append(camada(f'<circle cx="52" cy="96" r="20" fill="{CREME}"/><line x1="52" y1="96" x2="62" y2="84" stroke="{SEPIA}" stroke-width="2"/>', 3))
    s.append(camada(f'<rect x="30" y="126" width="30" height="24" fill="{AMARELO}"/>', 3, "kra"))
    return "".join(s)


def p10():  # Esteira e guichês
    s = [base()]
    s.append(camada(f'<rect x="120" y="74" width="56" height="92" fill="{CREME}"/><rect x="128" y="96" width="40" height="26" fill="{mix(MARINHO, SEPIA, .35)}"/>', 2))
    s.append(camada(f'<rect x="114" y="66" width="68" height="12" fill="{MARINHO}"/>', 3))
    s.append(placa(148, 140, "2", 20, tam=12))
    # esteira com caixas em fila, a da frente esperando no guichê
    s.append(camada(f'<rect x="18" y="132" width="104" height="10" rx="5" fill="{SEPIA}"/>' + "".join(f'<circle cx="{26 + i * 15}" cy="137" r="3" fill="{CINZA}"/>' for i in range(7))
                    + f'<rect x="28" y="142" width="6" height="24" fill="{SEPIA}"/><rect x="104" y="142" width="6" height="24" fill="{SEPIA}"/>', 2))
    s.append(camada("".join(f'<rect x="{x}" y="{132 - h}" width="22" height="{h}" fill="{c}"/>' for x, h, c in ((24, 20, AMARELO), (50, 26, AZUL), (78, 18, AMARELO), (100, 22, KRAFT))), 3, "kra"))
    return "".join(s)


def p11():  # Praça do mercado
    s = [base()]
    for k, (x, cor) in enumerate(((24, AMARELO), (110, AZUL))):
        s.append(camada(f'<rect x="{x + 6}" y="112" width="58" height="54" fill="{KRAFT_CLARO}"/><rect x="{x + 4}" y="136" width="62" height="8" fill="{KRAFT}"/>', 2, "kra"))
        lis = "".join(f'<rect x="{x + i * 14}" y="96" width="7" height="18" fill="{CREME}"/>' for i in range(5))
        s.append(camada(f'<rect x="{x}" y="96" width="70" height="18" fill="{cor}"/>' + lis + "".join(f'<path d="M{x + i * 14} 114 q7 7 14 0Z" fill="{cor if i % 2 == 0 else CREME}"/>' for i in range(5)), 3))
        s.append(camada("".join(f'<circle cx="{x + 18 + i * 12}" cy="132" r="5" fill="{[AMARELO, AMARELO_ESC, CREME, AMARELO][i]}"/>' for i in range(4)), 3))
    # alto-falante do aviso da mudança
    s.append(fino(f'<rect x="98" y="40" width="4" height="72" fill="{SEPIA}"/>'))
    s.append(camada(p("M100 44 L128 32 L128 62 L100 52Z", MARINHO), 3))
    return "".join(s)


def p12():  # Mirante da inauguração
    s = [base()]
    s.append(camada(f'<rect x="76" y="70" width="10" height="96" fill="{KRAFT_ESC}"/><rect x="114" y="70" width="10" height="96" fill="{KRAFT_ESC}"/>'
                    f'<path d="M80 160 L120 100 M120 160 L80 100" stroke="{KRAFT_ESC}" stroke-width="5"/>', 2, "kra"))
    s.append(camada(f'<rect x="64" y="60" width="72" height="14" fill="{KRAFT}"/>', 3, "kra"))
    s.append(camada(p("M60 60 L100 30 L140 60Z", MARINHO), 3))
    # bandeirolas e a fita da inauguração
    s.append(barbante("M20 70 Q60 92 100 74 Q140 92 180 70", BARB, 1.2))
    s.append(camada("".join(p(f"M{x} {y} l7 13 l7 -13Z", AMARELO if i % 2 == 0 else AZUL) for i, (x, y) in enumerate(((26, 74), (44, 81), (62, 84), (130, 84), (148, 81), (166, 74)))), 2))
    s.append(camada(p("M30 140 C70 132 130 150 170 140 L170 148 C130 158 70 140 30 148Z", AMARELO) + p("M96 136 l-8 18 l8 -6 l8 6Z", AMARELO_ESC), 3))
    return "".join(s)


PREDIOS = {1: p01, 2: p02, 3: p03, 4: p04, 5: p05, 6: p06, 7: p07, 8: p08, 9: p09, 10: p10, 11: p11, 12: p12}
NOMES = {1: "Capitania", 2: "Sala de plantas", 3: "Canteiro do Cais 3", 4: "Alojamento das turmas", 5: "Farol", 6: "Sala do quadro",
         7: "Terminal de passageiros", 8: "Armazém", 9: "Balança e laboratório", 10: "Esteira e guichês", 11: "Praça do mercado", 12: "Mirante da inauguração"}
