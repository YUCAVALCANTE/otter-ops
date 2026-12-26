"""Objetos da mesa do porto (atalhos da estante), ícones pequenos e os papéis do jogo (caderneta, certificado,
selos, 404, imagem de compartilhamento), todos no mesmo papel recortado sobre papelão."""
import math
from material import (camada, fino, p, mix, alfinete, barbante, fita, borda_papelao, carta_nautica, rosa_dos_ventos, guache,
                      pinceladas, MARINHO, AZUL, AMARELO, KRAFT, CARTA, SEPIA, KRAFT_ESC, KRAFT_CLARO, AZUL_CLARO, AZUL_ESC,
                      AMARELO_ESC, CREME, CINZA, LONTRA, LONTRA_ESC, LONTRA_CLARA)
import bichos

VB = (0, 0, 200, 200)
BARB = mix(KRAFT_CLARO, CARTA, .3)
SOMBRA = '<ellipse cx="100" cy="182" rx="{rx}" ry="8" fill="#17202e" opacity=".22" filter="url(#sombra)"/>'


def obj_revisao():
    """Relógio de maré de parede (revisão espaçada: volta e volta), com o ponteiro e as marés alta e baixa."""
    s = [SOMBRA.format(rx=62)]
    s.append(camada(f'<circle cx="100" cy="100" r="78" fill="{KRAFT}"/>', 3, "kra"))
    s.append(camada(f'<circle cx="100" cy="100" r="64" fill="{CREME}"/>', 2))
    s.append(camada(p("M42 112 C60 100 80 124 100 112 C120 100 140 124 158 112 C156 140 132 164 100 164 C68 164 44 140 42 112Z", AZUL), 1))
    for i in range(12):
        a = math.radians(i * 30)
        s.append(f'<line x1="{100 + math.sin(a) * 54:.1f}" y1="{100 - math.cos(a) * 54:.1f}" x2="{100 + math.sin(a) * 62:.1f}" y2="{100 - math.cos(a) * 62:.1f}" stroke="{MARINHO}" stroke-width="2.4"/>')
    s.append(camada(p("M97 100 L92 46 L100 36 L108 46 L103 100Z", MARINHO) + p("M100 98 L134 70 L138 76 Z", AMARELO_ESC), 3))
    s.append(alfinete(100, 100, AMARELO, 6))
    s.append(camada(p("M150 40 C170 50 178 74 172 96 L160 90 C164 74 158 58 144 50Z", AMARELO) + p("M156 98 L176 100 L168 82Z", AMARELO), 4))
    return "".join(s)


def obj_caderno():
    """Diário de bordo: caderno de capa azul-marinho com a âncora, elástico amarelo e marcador de barbante."""
    s = [SOMBRA.format(rx=70)]
    s.append(camada(f'<rect x="44" y="30" width="118" height="150" rx="6" fill="{CREME}"/>', 2))
    s.append(f'<g transform="rotate(-4 100 104)">' + camada(f'<rect x="36" y="26" width="122" height="152" rx="8" fill="{MARINHO}"/>'
             f'<rect x="36" y="26" width="16" height="152" fill="{mix(MARINHO, "#000000", .25)}"/>', 3)
             + camada(f'<rect x="64" y="52" width="74" height="30" fill="{CREME}"/>' + f'<text x="101" y="73" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="13" fill="{MARINHO}">DIÁRIO</text>', 4)
             + camada(p("M100 96 L100 150 M84 112 L116 112 M80 136 C84 150 116 150 120 136", "none", f' stroke="{AMARELO}" stroke-width="6" stroke-linecap="round"') + f'<circle cx="100" cy="92" r="7" fill="none" stroke="{AMARELO}" stroke-width="5"/>', 4)
             + camada(f'<rect x="140" y="26" width="8" height="152" fill="{AMARELO}"/>', 4) + "</g>")
    s.append(barbante("M120 176 C122 186 116 192 124 198", BARB, 2.4))
    return "".join(s)


def obj_selos():
    """Carimbo de madeira e a almofada de tinta azul, com uma folha de selos carimbados."""
    s = [SOMBRA.format(rx=74)]
    s.append(f'<g transform="rotate(6 80 130)">' + camada(f'<rect x="20" y="90" width="120" height="84" fill="{CREME}"/>', 2)
             + "".join(f'<circle cx="{48 + (i % 3) * 32}" cy="{112 + (i // 3) * 36}" r="12" fill="none" stroke="{AZUL_ESC}" stroke-width="2.4" opacity=".8"/>' for i in range(5)) + "</g>")
    s.append(camada(f'<rect x="96" y="132" width="88" height="40" rx="6" fill="{MARINHO}"/><rect x="104" y="138" width="72" height="26" rx="4" fill="{AZUL}"/>', 3))
    s.append(camada(f'<rect x="112" y="92" width="52" height="16" fill="{KRAFT_ESC}"/><rect x="128" y="38" width="20" height="56" rx="6" fill="{KRAFT}"/><circle cx="138" cy="34" r="16" fill="{AMARELO}"/>', 4, "kra"))
    return "".join(s)


def obj_teste():
    """Luneta (já sei um pouco: espiar adiante), de papelão enrolado com aros amarelos."""
    s = [SOMBRA.format(rx=76)]
    s.append(f'<g transform="rotate(-24 100 110)">')
    s.append(camada(f'<rect x="20" y="96" width="70" height="30" rx="4" fill="{MARINHO}"/>', 3))
    s.append(camada(f'<rect x="80" y="90" width="60" height="42" rx="4" fill="{KRAFT}"/>', 3, "kra"))
    s.append(camada(f'<rect x="132" y="82" width="50" height="58" rx="5" fill="{MARINHO}"/>', 3))
    s.append(camada(f'<rect x="84" y="88" width="8" height="46" fill="{AMARELO}"/><rect x="134" y="80" width="8" height="62" fill="{AMARELO}"/><rect x="176" y="80" width="8" height="62" fill="{AMARELO}"/>', 4))
    s.append(camada(f'<ellipse cx="186" cy="111" rx="6" ry="27" fill="{AZUL_CLARO}"/>', 4))
    s.append("</g>")
    return "".join(s)


def obj_certificado():
    """Carta do certificado enrolada, presa com fita amarela e o lacre de papel."""
    s = [SOMBRA.format(rx=72)]
    s.append(camada(f'<rect x="30" y="80" width="140" height="60" rx="30" fill="{CREME}"/>', 2))
    s.append(camada(f'<ellipse cx="164" cy="110" rx="12" ry="30" fill="{mix(CREME, KRAFT, .3)}"/><ellipse cx="164" cy="110" rx="5" ry="14" fill="{KRAFT_ESC}"/>', 3))
    s.append(camada(f'<rect x="88" y="78" width="16" height="64" fill="{AMARELO}"/>', 3))
    s.append(camada(p("M96 140 L84 182 L96 172 L106 184 L104 140Z", AMARELO_ESC), 2))
    s.append(camada(f'<circle cx="96" cy="112" r="20" fill="{MARINHO}"/>', 4) + rosa_dos_ventos(96, 112, 12, AMARELO, 0).replace('font-size="3"', 'font-size="0"'))
    return "".join(s)


def ic_cadeado():
    s = [SOMBRA.format(rx=46)]
    s.append(camada(p("M66 96 L66 70 C66 42 134 42 134 70 L134 96 L118 96 L118 72 C118 58 82 58 82 72 L82 96Z", mix(CINZA, MARINHO, .3)), 2))
    s.append(camada(f'<rect x="50" y="92" width="100" height="80" rx="10" fill="{AMARELO}"/>', 3))
    s.append(camada(p("M100 116 C110 116 112 130 104 134 L108 154 L92 154 L96 134 C88 130 90 116 100 116Z", MARINHO), 4))
    return "".join(s)


def ic_trilha():
    """Pegadas da lontra: almofada larga, cinco dedos com a membrana entre eles."""
    s = []
    for (x, y, a) in ((70, 140, -14), (128, 70, 10)):
        g = (f'<g transform="rotate({a} {x} {y})">'
             + p(f"M{x - 22} {y + 6} C{x - 24} {y - 14} {x + 24} {y - 14} {x + 22} {y + 6} C{x + 18} {y + 26} {x - 18} {y + 26} {x - 22} {y + 6}Z", LONTRA)
             + p(f"M{x - 30} {y - 12} C{x - 20} {y - 4} {x + 20} {y - 4} {x + 30} {y - 12} L{x + 22} {y - 26} L{x - 22} {y - 26}Z", mix(LONTRA, CARTA, .4))
             + "".join(f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="7" ry="9" fill="{LONTRA}"/>' for dx, dy in ((-30, -14), (-16, -30), (0, -34), (16, -30), (30, -14)))
             + "</g>")
        s.append(camada(g, 2))
    return "".join(s)


def ic_etiqueta():
    """Palavras do caso (glossário): etiqueta de bagagem de papel creme com o ilhós, o barbante e "Aa" escrito à mão."""
    s = [SOMBRA.format(rx=50)]
    tag = "M44 70 L70 44 L160 44 C166 44 170 48 170 54 L170 146 C170 152 166 156 160 156 L70 156 L44 130Z"
    s.append(barbante("M58 100 C34 96 20 70 30 40", BARB, 4))
    s.append(camada(p(tag, CREME), 3))
    s.append(camada(f'<path d="M44 70 L70 44 L70 156 L44 130Z" fill="{AMARELO}"/>', 3))
    s.append(f'<circle cx="58" cy="100" r="8" fill="{KRAFT_ESC}"/><circle cx="58" cy="100" r="4.5" fill="{CARTA}"/>')
    s.append(f'<text x="120" y="118" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="52" fill="{MARINHO}">Aa</text>')
    s.append(f'<line x1="88" y1="134" x2="152" y2="134" stroke="{AZUL}" stroke-width="3" stroke-linecap="round" opacity=".7"/>')
    return "".join(s)


def prateleira():
    s = [camada(f'<rect x="0" y="10" width="1600" height="40" fill="{KRAFT}"/>', 3, "kra")]
    s.append(borda_papelao(0, 48, 1600, 14, seed=31))
    for x in range(120, 1600, 330):
        s.append(camada(p(f"M{x} 62 L{x + 30} 62 L{x + 30} 86 C{x + 30} 70 {x + 10} 66 {x} 66Z", KRAFT_ESC), 2, "kra"))
    return "".join(s)


def caderneta():
    """O diário de bordo aberto (placar): duas páginas de papel com pauta e a lombada costurada com barbante."""
    s = ['<ellipse cx="280" cy="344" rx="260" ry="12" fill="#17202e" opacity=".22" filter="url(#sombra)"/>']
    s.append(camada(f'<rect x="10" y="14" width="540" height="326" rx="10" fill="{MARINHO}"/>', 3))
    for x0 in (24, 286):
        pauta = "".join(f'<line x1="{x0 + 14}" y1="{56 + i * 24}" x2="{x0 + 236}" y2="{56 + i * 24}" stroke="{AZUL_CLARO}" stroke-width="1"/>' for i in range(11))
        s.append(camada(f'<rect x="{x0}" y="24" width="250" height="306" fill="{CREME}"/>' + pauta, 2))
    s.append(f'<rect x="272" y="24" width="16" height="306" fill="#17202e" opacity=".14"/>')
    for y in range(44, 320, 40):
        s.append(barbante(f"M276 {y} L284 {y + 14}", BARB, 2.2))
    return "".join(s)


def caderneta_pagina():
    """O diário de bordo aberto: capa azul-marinho por trás, duas páginas creme com a dobra no meio, pauta azul,
    sem pauta (as linhas cortavam o texto) e a fita marcadora amarela saindo por baixo."""
    W, H = 1200, 800
    s = []
    capa = "M14 22 C300 8 900 8 1186 22 L1192 778 C900 792 300 792 8 778 Z"
    s.append(camada(p(capa, MARINHO), 3))
    # bloco de páginas (as folhas de baixo aparecem como finas camadas creme na borda)
    s.append(camada(p("M40 40 C320 30 560 34 600 52 C640 34 880 30 1160 40 L1166 760 C880 750 640 756 600 774 C560 756 320 750 34 760 Z", mix(CREME, KRAFT, .25)), 1))
    esq = "M46 46 C320 36 560 40 598 58 L598 766 C560 748 320 742 40 752 Z"
    dir_ = "M602 58 C640 40 880 36 1154 46 L1160 752 C880 742 640 748 602 766 Z"
    PAG = "#f9f1dc"
    # as páginas não passam pela luz das camadas (ficariam cinzentas): papel claro com grão e sombra própria
    s.append('<defs><filter id="pagf" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">'
             '<feTurbulence type="fractalNoise" baseFrequency="0.6 0.18" numOctaves="3" seed="7" result="n"/>'
             '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.27  0 0 0 0 0.18  -0.4 0 0 0 0.22" result="g"/>'
             '<feComposite in="g" in2="SourceAlpha" operator="in" result="g2"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="g2"/></feMerge>'
             '<feDropShadow dx="2" dy="3" stdDeviation="2.5" flood-color="#17202e" flood-opacity=".35"/></filter></defs>')
    s.append(f'<g filter="url(#pagf)">' + p(esq, PAG) + ''
                    + f'<rect x="440" y="46" width="160" height="720" fill="url(#dobraE)"/></g>')
    s.append(f'<g filter="url(#pagf)">' + p(dir_, PAG) + ''
                    + f'<rect x="600" y="46" width="160" height="720" fill="url(#dobraD)"/></g>')
    s.append('<defs><linearGradient id="dobraE" x1="0" x2="1"><stop offset="0" stop-color="#1e3553" stop-opacity="0"/><stop offset="1" stop-color="#1e3553" stop-opacity=".2"/></linearGradient>'
             '<linearGradient id="dobraD" x1="1" x2="0"><stop offset="0" stop-color="#1e3553" stop-opacity="0"/><stop offset="1" stop-color="#1e3553" stop-opacity=".2"/></linearGradient></defs>')
    # fita marcadora saindo por baixo do livro, na página da direita (não cobre o alto das páginas)
    s.append(camada(p("M1060 752 L1094 750 L1096 798 L1078 786 L1060 798 Z", AMARELO), 2))
    s.append(fita(70, 18, 140, 34, -8, seed=31) + fita(990, 20, 140, 34, 7, seed=32))
    return "".join(s)


def certificado_papel(W=1400, H=990):
    """O certificado: uma carta náutica nova, limpa (sem sondagens nem barbante por cima do texto), com a moldura graduada
    e a rosa dos ventos num canto longe dos medalhões (embaixo à esquerda). W, H = 990, 1400 dá a versão em pé, para o
    celular, sem a rosa (r7 item 11: no canto de cima ela ficava espremida, colada aos retratos)."""
    em_pe = H > W
    s = [carta_nautica(W, H, seed=14, grade=140, sondagens=0, rosa=None)]
    if not em_pe:
        s.append(rosa_dos_ventos(170, H - 170, 64, MARINHO, -6))  # longe dos medalhões da tripulação
    s.append(f'<rect x="60" y="60" width="{W - 120}" height="{H - 120}" fill="none" stroke="{MARINHO}" stroke-width="3"/>')
    s.append(f'<rect x="72" y="72" width="{W - 144}" height="{H - 144}" fill="none" stroke="{MARINHO}" stroke-width="1"/>')
    s.append(fita(20, 26, 160, 36, -16, seed=8) + fita(W - 180, 26, 160, 36, 14, seed=9))
    return "".join(s)


def assinatura_iara():
    """A assinatura da Mestra Iara em tinta azul-marinho: o I, o laço do a, o r e o a, e o traço embaixo."""
    d = ("M20 70 C26 40 30 22 34 14 M14 20 C24 16 36 14 46 16 M24 72 C34 70 40 64 46 56 C40 48 52 40 58 50 C60 58 54 66 50 62 "
         "C56 54 62 52 66 60 C70 50 78 46 84 52 C80 60 86 64 92 58 C96 50 106 46 110 56 C104 62 112 66 120 58 C124 52 128 54 130 60 "
         "M30 84 C70 78 120 74 168 70")
    return f'<g filter="url(#imp)"><path d="{d}" fill="none" stroke="{MARINHO}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></g>'


def selo_cera():
    """O selo do porto: roseta de papel amarelo recortada em bicos, disco azul-marinho com a âncora."""
    s = []
    bicos = ""
    for i in range(24):
        a0 = math.radians(i * 15); a1 = math.radians(i * 15 + 7.5)
        bicos += f"{'M' if i == 0 else 'L'}{100 + math.cos(a0) * 92:.1f} {100 + math.sin(a0) * 92:.1f} L{100 + math.cos(a1) * 78:.1f} {100 + math.sin(a1) * 78:.1f} "
    s.append(camada(p(bicos + "Z", AMARELO), 2))
    s.append(camada(f'<circle cx="100" cy="100" r="66" fill="{MARINHO}"/>', 3))
    s.append(camada(f'<circle cx="100" cy="100" r="56" fill="none" stroke="{AMARELO}" stroke-width="2"/>'
                    + p("M100 62 L100 140 M78 82 L122 82 M66 116 C72 140 128 140 134 116", "none", f' stroke="{AMARELO}" stroke-width="9" stroke-linecap="round"')
                    + f'<circle cx="100" cy="56" r="9" fill="none" stroke="{AMARELO}" stroke-width="6"/>', 4))
    return "".join(s)


def selo_dia():
    s = [camada(f'<circle cx="0" cy="0" r="30" fill="{AMARELO}"/>', 1)]
    s.append(f'<g filter="url(#imp)"><circle cx="0" cy="0" r="24" fill="none" stroke="{MARINHO}" stroke-width="3"/>'
             + p("M0 -14 L0 14 M-9 -6 L9 -6 M-14 4 C-12 16 12 16 14 4", "none", f' stroke="{MARINHO}" stroke-width="4" stroke-linecap="round"') + "</g>")
    return "".join(s)


def sem_saida(placa="FIM DO CAIS"):
    """404: o fim do cais na neblina. A placa diz que o caminho acaba ali (no idioma da página); a boia aponta de volta."""
    from cena import cais, faixa_agua, farol, gaivota, barquinho
    W, H = 1200, 600
    s = [carta_nautica(W, H, seed=40, grade=120, sondagens=30, borda=False)]
    s.append(camada(p(faixa_agua(-20, W + 20, 380, H + 20, AZUL_ESC, 8, 70, 1), AZUL_ESC), 1))
    # a ilhota de pedras de papelão onde o farol está fincado
    s.append(camada(p("M930 392 C950 352 990 336 1040 334 C1090 332 1130 350 1150 392Z", KRAFT_ESC), 2, "kra"))
    s.append(camada(p("M960 392 C972 366 1000 356 1030 358 C1012 372 1000 384 996 392Z", mix(KRAFT_ESC, SEPIA, .3)) + p("M1080 360 C1110 362 1132 378 1140 392 L1096 392 C1094 380 1088 368 1080 360Z", KRAFT), 3, "kra"))
    s.append(farol(1040, 346, 190, .8))
    s.append(camada(p(faixa_agua(-20, W + 20, 450, H + 20, AZUL, 12, 60, 2), AZUL), 3))
    s.append(cais(-20, 520, 360, 40, 14))
    # o cais termina em tábuas quebradas
    s.append(camada(p("M500 360 L540 352 L536 372 L560 366 L548 400 L500 400Z", KRAFT_ESC), 3, "kra"))
    # r6 item 3: a placa cresce para a direita a partir de uma borda fixa, longe dos bigodes e das patas da Otter
    # (o texto em inglês é mais longo e, centrado, cobria o bicho)
    pw = max(200, 18 * len(placa) + 24)
    esq = 318
    cx = esq + pw / 2
    s.append(camada(f'<rect x="{esq + pw * .4 - 5:.0f}" y="230" width="10" height="130" fill="{KRAFT_ESC}"/>', 2, "kra"))
    s.append(f'<g transform="rotate(-6 {cx:.0f} 230)">' + camada(f'<rect x="{esq}" y="200" width="{pw}" height="60" fill="{AMARELO}"/>'
             f'<text x="{cx:.0f}" y="240" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="26" fill="{MARINHO}">{placa}</text>', 3) + "</g>")
    s.append(gaivota(700, 140, 1.6) + gaivota(780, 190, 1.1))
    s.append(barquinho(760, 520, 1.0))
    # neblina: papel vegetal por cima
    s.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{CREME}" opacity=".18"/>')
    s.append(f'<g transform="translate(165 362) scale(.55) translate(-262 -402)">{bichos.otter("pensa")[0]}</g>')
    return "".join(s)


def capa():
    """Imagem de compartilhamento (1200x630): a maquete do porto com o nome do jogo numa etiqueta de papel."""
    import cena
    s = [f'<g transform="scale(.75) translate(0 -150)">{cena.porto(1600, 1000)}</g>']
    s.append(f'<g transform="rotate(-2 300 520)">' + camada(f'<rect x="60" y="470" width="470" height="120" fill="{CREME}"/>', 4)
             + f'<text x="90" y="545" font-family="Fraunces" font-weight="800" font-size="64" fill="{MARINHO}">Otter<tspan fill="{AMARELO_ESC}">.ops</tspan></text>'
             + f'<text x="92" y="576" font-family="Fraunces" font-weight="600" font-size="20" fill="{SEPIA}">gestão de projetos e processos, no porto</text>' + "</g>")
    s.append(fita(40, 456, 120, 30, -14, seed=21) + fita(440, 456, 120, 30, 12, seed=22))
    return "".join(s)


def icone_app(fundo=True):
    """Ícone do app: papel azul-marinho com a cabeça da lontra recortada."""
    s = []
    if fundo:
        s.append(camada(f'<rect x="0" y="0" width="200" height="200" fill="{MARINHO}"/>', 1))
        s.append(camada(f'<circle cx="100" cy="104" r="78" fill="{mix(AZUL_CLARO, CARTA, .35)}"/>', 2))
    cab, vb = bichos.otter_cabeca()
    s.append(f'<clipPath id="ic"><circle cx="100" cy="104" r="78"/></clipPath><g clip-path="url(#ic)"><g transform="translate(100 104) scale(.72) translate(-567 -185)">{cab}</g></g>')
    return "".join(s)


OBJETOS = {"revisao": obj_revisao, "caderno": obj_caderno, "selos": obj_selos, "teste": obj_teste, "certificado": obj_certificado}
ICONES = {"cadeado": ic_cadeado, "trilha": ic_trilha, "etiqueta": ic_etiqueta}
