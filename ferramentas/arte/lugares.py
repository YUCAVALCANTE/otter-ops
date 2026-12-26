"""Os 12 lugares do porto de Luma, cada um uma caixa de diorama (1200x480) no mesmo material:
fundo de carta náutica, peças de papelão e papel recortado em camadas, alfinetes, barbante e fita crepe.
Cada lugar mostra o assunto do mundo (escopo, plano, cronograma, recursos, riscos, ágil, processo, Lean,
qualidade, gargalo, mudança, entrega)."""
import math
import random
from material import (camada, fino, guache, p, mix, fita, alfinete, barbante, cola, borda_papelao, pinceladas,
                      carta_nautica, rosa_dos_ventos, MARINHO, AZUL, AMARELO, KRAFT, CARTA, SEPIA, KRAFT_ESC, KRAFT_CLARO,
                      AZUL_CLARO, AZUL_ESC, AMARELO_ESC, CREME, CINZA, CINZA_ESC)
from cena import (conteiner, guindaste, farol, cais, cabeco, faixa_agua, barco, canto_amassado, armazem, terminal, BARB)

W, H = 1200, 480
RECORTE = (0, 0, W, H)
CHAO = 400


def txt(x, y, t, tam=18, cor=MARINHO, peso=800, anc="middle", fam="Fraunces", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anc}" font-family="{fam}" font-weight="{peso}" font-size="{tam}" fill="{cor}"{extra}>{t}</text>'


def caixa(seed, parede=None, janela=None):
    """Fundo comum: a carta náutica forrando a parede do fundo da caixa, o chão de papelão com a borda ondulada."""
    s = [carta_nautica(W, H, seed=seed, grade=100, sondagens=26, borda=False)]
    if parede:
        s.append(camada(f'<rect x="-20" y="-20" width="{W + 40}" height="{CHAO + 20}" fill="{parede}"/>', 1))
    if janela:
        x, y, w, h = janela
        s.append(camada(f'<rect x="{x - 10}" y="{y - 10}" width="{w + 20}" height="{h + 20}" fill="{KRAFT}"/>', 2, "kra"))
        s.append(janela_mar(x, y, w, h, seed))
    return "".join(s)


def janela_mar(x, y, w, h, seed=1):
    """A vista da janela: céu de papel com nuvem recortada, a ponta de terra com o farolzinho, três faixas de mar
    recortado em ondas (do fundo mais claro à frente mais escura) com os riscos de espuma, um barquinho de papel e uma
    gaivota; os caixilhos de papelão dividem o vidro."""
    from cena import barquinho
    cid = f"jan{seed}"
    r = random.Random(seed)
    v = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{mix(AZUL_CLARO, CARTA, .45)}"/>']
    # nuvem
    nx, ny = x + w * .26, y + h * .2
    v.append(camada(p(f"M{nx - 30} {ny + 8} C{nx - 30} {ny - 6} {nx - 14} {ny - 10} {nx - 6} {ny - 4} C{nx} {ny - 18} {nx + 24} {ny - 16} {nx + 26} {ny - 2} C{nx + 40} {ny - 2} {nx + 42} {ny + 8} {nx + 34} {ny + 10}Z", CREME), 1))
    # terra ao fundo com o farolzinho listrado
    tx0 = x + w * .58
    v.append(camada(p(f"M{tx0} {y + h * .55} C{tx0 + 20} {y + h * .44} {tx0 + 60} {y + h * .42} {x + w + 10} {y + h * .46} L{x + w + 10} {y + h * .6} L{tx0} {y + h * .6}Z", mix(KRAFT_CLARO, AZUL_CLARO, .3)), 1, "kra"))
    fx, fy = x + w * .8, y + h * .44
    v.append(camada(f'<rect x="{fx - 5}" y="{fy - 34}" width="10" height="34" fill="{CREME}"/><rect x="{fx - 5}" y="{fy - 26}" width="10" height="6" fill="{MARINHO}"/>'
                    f'<rect x="{fx - 5}" y="{fy - 14}" width="10" height="6" fill="{MARINHO}"/><path d="M{fx - 7} {fy - 34} L{fx} {fy - 42} L{fx + 7} {fy - 34}Z" fill="{MARINHO}"/>', 1))
    # mar em três faixas recortadas, com espuma
    for k, (yy, cor, amp) in enumerate(((.56, mix(AZUL, AZUL_CLARO, .55), 3), (.68, AZUL, 4), (.82, AZUL_ESC, 5))):
        v.append(camada(p(faixa_agua(x - 10, x + w + 10, y + h * yy, y + h + 10, cor, amp, 26 + k * 6, seed + k), cor), 1 + (k > 0)))
        if k < 2:
            v.append(pinceladas(x + 10, y + h * (yy + .05), w - 20, 10, CREME, n=2, seed=seed + 10 + k, larg=2.4, ang=0, opac=.55))
    # barquinho entre a segunda e a terceira faixa e a gaivota no céu
    v.insert(-1, barquinho(x + w * .36, y + h * .82, .34, AMARELO))
    gx, gy = x + w * .62, y + h * .24
    v.append(f'<path d="M{gx - 10} {gy} Q{gx - 5} {gy - 6} {gx} {gy} Q{gx + 5} {gy - 6} {gx + 10} {gy}" stroke="{MARINHO}" stroke-width="2" fill="none" stroke-linecap="round"/>')
    out = f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})">{"".join(v)}</g>'
    # caixilhos
    out += camada(f'<rect x="{x + w / 2 - 4}" y="{y}" width="8" height="{h}" fill="{KRAFT}"/><rect x="{x}" y="{y + h * .38 - 4}" width="{w}" height="8" fill="{KRAFT}"/>', 2, "kra")
    return out


def chao(cor=KRAFT, y=CHAO):
    tabuas = "".join(f'<line x1="0" y1="{y + 10 + i * 14}" x2="{W}" y2="{y + 10 + i * 14}" stroke="{KRAFT_ESC}" stroke-width="1.2" opacity=".45"/>' for i in range(4))
    return camada(f'<rect x="-20" y="{y}" width="{W + 40}" height="{H - y + 20}" fill="{cor}"/>' + tabuas, 3, "kra") + borda_papelao(-20, y - 8, W + 40, 10, seed=4)


def mesa(x, y, w, h=16, pes=True):
    s = []
    if pes:
        s.append(camada(f'<rect x="{x + 16}" y="{y + h}" width="14" height="{CHAO - y - h + 4}" fill="{KRAFT_ESC}"/>'
                        f'<rect x="{x + w - 30}" y="{y + h}" width="14" height="{CHAO - y - h + 4}" fill="{KRAFT_ESC}"/>', 2, "kra"))
    s.append(camada(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{KRAFT}"/>', 3, "kra"))
    s.append(borda_papelao(x, y + h - 6, w, 7, seed=x))
    return "".join(s)


def quadro(x, y, w, h, cor=CREME, moldura=KRAFT):
    return (camada(f'<rect x="{x - 8}" y="{y - 8}" width="{w + 16}" height="{h + 16}" fill="{moldura}"/>', 2, "kra")
            + camada(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cor}"/>', 1))


def bilhete(x, y, w, h, cor=CREME, ang=0, conteudo="", pino=AMARELO):
    cx, cy = x + w / 2, y + h / 2
    return (f'<g transform="rotate({ang} {cx} {cy})">' + camada(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cor}"/>' + conteudo, 2)
            + alfinete(cx, y + 8, pino, 6) + "</g>")


def linhas(x, y, w, n, passo=10, cor=AZUL, larg=3):
    r = random.Random(int(x + y))
    return "".join(f'<rect x="{x}" y="{y + i * passo}" width="{w * r.uniform(.5, 1):.0f}" height="{larg}" fill="{cor}" opacity=".7"/>' for i in range(n))


def cones(xs, y=CHAO):
    return "".join(camada(f'<path d="M{x - 14} {y} L{x} {y - 40} L{x + 14} {y}Z" fill="{AMARELO}"/><rect x="{x - 9}" y="{y - 24}" width="18" height="7" fill="{MARINHO}"/>', 3) for x in xs)


# ------------------------------------------------------------------ 01 Capitania: escopo
def lugar_01():
    s = [caixa(11, parede=mix(CREME, KRAFT_CLARO, .3), janela=(80, 70, 220, 170))]
    # o quadro do escopo: o que entra (alfinetes amarelos) e o que fica fora (fora da linha de barbante)
    s.append(quadro(380, 50, 440, 250))
    s.append(txt(600, 86, "ESCOPO · REFORMA DO CAIS 3", 18))
    s.append(barbante("M600 100 L600 290", BARB, 2))
    s.append(txt(490, 120, "entra", 15, AZUL_ESC, 600) + txt(710, 120, "fica fora", 15, AZUL_ESC, 600))
    for i in range(3):
        s.append(bilhete(410, 135 + i * 52, 160, 40, CREME if i % 2 else mix(AMARELO, CREME, .5), -2 + i * 1.5, linhas(420, 155 + i * 52, 130, 2, 10, MARINHO, 3)))
    for i in range(2):
        s.append(bilhete(640, 140 + i * 60, 150, 42, mix(AZUL_CLARO, CREME, .4), 2 - i * 2, linhas(650, 160 + i * 60, 120, 2, 10, MARINHO, 3), MARINHO))
    s.append(chao())
    # mesa baixa da capitania com o carimbo e o livro, no meio, embaixo do quadro: o canto da esquerda fica livre para o
    # Davi (faixa da pergunta) e o da direita para quem conduz o mundo, os dois de pé no chão, sem passar por baixo de nada
    s.append(mesa(440, 334, 250))
    s.append(camada(f'<rect x="466" y="304" width="110" height="30" fill="{MARINHO}"/><rect x="472" y="310" width="98" height="6" fill="{CREME}"/>', 3))
    s.append(camada(f'<rect x="626" y="296" width="26" height="22" fill="{KRAFT_ESC}"/><rect x="618" y="316" width="42" height="18" fill="{AMARELO}"/>', 3))
    s.append(camada(f'<rect x="404" y="322" width="6" height="78" fill="{SEPIA}"/><path d="M404 324 L356 336 L404 350Z" fill="{AMARELO}"/>', 2))
    s.append(fita(380, 32, 80, 22, -12, seed=1) + fita(760, 30, 80, 22, 10, seed=2))
    return "".join(s)


# ------------------------------------------------------------------ 03 Canteiro do Cais 3: cronograma e caminho crítico
def lugar_03():
    """Ao ar livre, no próprio cais: a placa da obra com o cronograma fincada no deque, o guindaste, o andaime e os cones;
    atrás, a baía e o céu da carta; na frente, a água batendo nas estacas."""
    from cena import sol, nuvem
    s = [caixa(33)]
    s.append(sol(1080, 70, .55))
    s.append(camada(p(nuvem(760, 70, .7), CREME), 2))
    # a baía ao fundo, com a outra margem de papelão
    s.append(camada(p("M-20 250 C200 226 420 238 640 230 C860 222 1020 236 1220 228 L1220 300 L-20 300Z", KRAFT_CLARO), 1, "kra"))
    s.append(camada(p(faixa_agua(-20, W + 20, 292, 340, MARINHO, 5, 80, 3), MARINHO), 1))
    s.append(barco(980, 300, .28))
    # deque do cais (tábuas de papelão) e a água na frente, batendo nas estacas
    s.append(cais(-20, W + 20, 336, 64, 12))
    s.append(camada(p(faixa_agua(-20, W + 20, 430, H + 20, AZUL, 10, 60, 5), AZUL), 4))
    # a placa da obra: o cronograma (Gantt) num painel de compensado em dois postes
    s.append(camada(f'<rect x="120" y="230" width="12" height="130" fill="{KRAFT_ESC}"/><rect x="510" y="230" width="12" height="130" fill="{KRAFT_ESC}"/>', 2, "kra"))
    s.append(quadro(70, 40, 500, 210))
    s.append(txt(320, 70, "CRONOGRAMA · CAIS 3", 18))
    for k in range(8):
        s.append(f'<line x1="{110 + k * 58}" y1="84" x2="{110 + k * 58}" y2="240" stroke="{AZUL_CLARO}" stroke-width="1"/>')
    barras = [(110, 92, 116, AZUL), (226, 118, 96, AMARELO), (226, 144, 174, AZUL), (322, 170, 136, AMARELO), (458, 196, 86, MARINHO), (400, 222, 58, AZUL_CLARO)]
    for x, y, w, c in barras:
        s.append(camada(f'<rect x="{x}" y="{y}" width="{w}" height="18" fill="{c}"/>', 2))
    s.append(barbante("M226 101 L226 127 M322 127 L322 179 M458 179 L458 205", mix(AMARELO_ESC, SEPIA, .2), 2.2))
    s.append("".join(alfinete(x, y, MARINHO, 5) for x, y in ((226, 101), (322, 127), (458, 179))))
    s.append(fita(80, 26, 70, 20, -10, seed=3) + fita(490, 24, 70, 20, 12, seed=4))
    # o guindaste do canteiro no deque, com o contêiner no gancho; andaime na beira; cones e o contêiner esperando
    s.append(guindaste(880, 352, 300, 190, .8))
    and_ = "".join(f'<rect x="{640 + i * 40}" y="214" width="6" height="140" fill="{SEPIA}"/>' for i in range(4))
    and_ += "".join(f'<rect x="636" y="{222 + j * 44}" width="132" height="6" fill="{SEPIA}"/>' for j in range(3))
    s.append(camada(and_, 2))
    s.append(conteiner(1010, 300, 120, 54, AMARELO, 3))
    s.append(cones((610, 790, 980), 354))
    s.append(fita(-10, 448, 110, 26, 8, seed=5) + fita(1100, 450, 110, 26, -8, seed=6))
    return "".join(s)


def nota(x, y, w=40, h=30, cor=AMARELO, ang=0):
    return f'<g transform="rotate({ang} {x + w / 2} {y + h / 2})">' + camada(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cor}"/>' + linhas(x + 5, y + 8, w - 12, 2, 8, MARINHO, 2.4), 2) + "</g>"


def armario(x, y, w, h, n=3, cor=MARINHO):
    s = camada(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cor}"/>' + "".join(
        f'<rect x="{x + 6 + i * (w - 6) / n:.0f}" y="{y + 8}" width="{(w - 6) / n - 6:.0f}" height="{h - 16}" fill="{mix(cor, CARTA, .15)}"/>'
        f'<rect x="{x + 10 + i * (w - 6) / n:.0f}" y="{y + 24}" width="{(w - 6) / n - 14:.0f}" height="3" fill="{mix(cor, "#000000", .3)}"/>'
        f'<rect x="{x + (i + 1) * (w - 6) / n - 8:.0f}" y="{y + h / 2}" width="3" height="12" fill="{AMARELO}"/>' for i in range(n)), 2)
    return s


# ------------------------------------------------------------------ 02 Sala de plantas: EAP e estimativas
def lugar_02():
    s = [caixa(22, parede=mix(AZUL_CLARO, CREME, .45))]
    # EAP: cartões ligados por barbante numa árvore orientada a entregas
    s.append(quadro(60, 36, 560, 260, CREME))
    s.append(txt(340, 66, "EAP · CAIS 3", 18))
    topo_ = (300, 82); nivel1 = [(110, 160), (250, 160), (390, 160), (530, 160)]
    for x, y in nivel1:
        s.append(barbante(f"M{topo_[0] + 40} {topo_[1] + 30} L{x + 40} {y}", BARB, 1.6))
    for i, (x, y) in enumerate(nivel1):
        for k in range(2):
            s.append(barbante(f"M{x + 40} {y + 30} L{x + 10 + k * 50} {y + 70}", BARB, 1.2))
    s.append(bilhete(topo_[0], topo_[1], 80, 32, AMARELO, -1, linhas(topo_[0] + 10, topo_[1] + 12, 60, 2, 8, MARINHO, 2.6)))
    for i, (x, y) in enumerate(nivel1):
        s.append(bilhete(x, y, 80, 30, mix(AZUL_CLARO, CREME, .3), (-2, 1.5, -1, 2)[i], linhas(x + 10, y + 12, 60, 2, 8, MARINHO, 2.4), MARINHO))
        for k in range(2):
            s.append(nota(x - 10 + k * 50, y + 70, 40, 24, mix(AMARELO, CREME, .45), (k * 4 - 2)))
    s.append(fita(70, 20, 80, 22, -10, seed=5) + fita(540, 22, 80, 22, 8, seed=6))
    s.append(chao())
    # mesa de desenho com a planta azul e a régua, curta, entre o quadro e o cartaz: o canto da direita fica livre para a
    # Otter, de pé no chão (nada de passar por baixo da mesa)
    s.append(mesa(556, 304, 200))
    s.append(f'<g transform="rotate(-3 640 284)">' + camada(f'<rect x="570" y="262" width="150" height="40" fill="{AZUL}"/>'
             + "".join(f'<line x1="{576 + i * 16}" y1="266" x2="{576 + i * 16}" y2="298" stroke="{AZUL_CLARO}" stroke-width=".7"/>' for i in range(9))
             + f'<path d="M580 292 L620 292 L620 274 L670 274 L670 286 L712 286" stroke="{CREME}" stroke-width="2.4" fill="none"/>', 3) + "</g>")
    s.append(camada(f'<rect x="640" y="294" width="100" height="10" fill="{AMARELO}"/>' + "".join(f'<line x1="{644 + i * 8}" y1="294" x2="{644 + i * 8}" y2="{300 if i % 2 else 303}" stroke="{SEPIA}" stroke-width="1"/>' for i in range(12)), 4))
    # cartaz das três estimativas: otimista, mais provável, pessimista
    s.append(quadro(700, 60, 420, 150, CREME))
    s.append(txt(910, 90, "OTIMISTA · PROVÁVEL · PESSIMISTA", 14, AZUL_ESC, 800))
    for i, (w, c) in enumerate(((120, AMARELO), (190, AZUL), (330, MARINHO))):
        s.append(camada(f'<rect x="730" y="{108 + i * 30}" width="{w}" height="18" fill="{c}"/>', 2))
    s.append(camada(f'<rect x="724" y="262" width="26" height="42" fill="{KRAFT_ESC}"/>' + f'<rect x="728" y="240" width="7" height="30" rx="3.5" fill="{CREME}"/><rect x="738" y="234" width="7" height="34" rx="3.5" fill="{AZUL_CLARO}"/>', 3, "kra"))
    return "".join(s)


# ------------------------------------------------------------------ 04 Alojamento das turmas: recursos e capacidade
def lugar_04():
    s = [caixa(44, parede=mix(KRAFT_CLARO, CREME, .4))]
    s.append(quadro(60, 40, 470, 250, CREME))
    s.append(txt(295, 70, "TURMAS · SEMANA 12", 18))
    dias = ["SEG", "TER", "QUA", "QUI", "SEX"]
    for i, d in enumerate(dias):
        s.append(txt(170 + i * 76, 96, d, 12, AZUL_ESC, 800))
    for j in range(4):
        s.append(f'<line x1="90" y1="{110 + j * 42}" x2="510" y2="{110 + j * 42}" stroke="{AZUL_CLARO}" stroke-width="1"/>')
        s.append(camada(f'<path d="M100 {128 + j * 42} C100 {116 + j * 42} 118 {116 + j * 42} 118 {128 + j * 42}Z" fill="{[AMARELO, AZUL, AMARELO, AZUL_ESC][j]}"/>', 2))
    # alfinetes de tarefa por pessoa e dia; quarta-feira da segunda turma superlotada
    import random as _r
    rr = _r.Random(4)
    for j in range(4):
        for i in range(5):
            n = 3 if (j == 1 and i == 2) else rr.choice((1, 1, 2))
            for k in range(n):
                s.append(alfinete(150 + i * 76 + k * 13, 124 + j * 42 - (k % 2) * 6, AMARELO if n < 3 else MARINHO, 5))
    s.append(camada(f'<circle cx="320" cy="164" r="26" fill="none" stroke="{MARINHO}" stroke-width="3"/>', 1))
    s.append(fita(70, 24, 80, 22, -10, seed=7) + fita(450, 26, 80, 22, 10, seed=8))
    s.append(chao())
    s.append(armario(620, 150, 300, 250, 4, MARINHO))
    # cabides com os capacetes amarelos
    s.append(camada(f'<rect x="950" y="150" width="200" height="10" fill="{KRAFT_ESC}"/>', 2, "kra"))
    s.append(camada("".join(p(f"M{x - 20} 192 C{x - 20} 166 {x + 20} 166 {x + 20} 192Z", AMARELO) + f'<rect x="{x - 26}" y="190" width="52" height="6" fill="{AMARELO_ESC}"/>' for x in (985, 1050, 1115)), 3))
    s.append(mesa(940, 330, 210))
    s.append(camada(f'<rect x="970" y="304" width="60" height="26" fill="{AZUL}"/><rect x="1050" y="310" width="70" height="20" fill="{CREME}"/>', 3))
    return "".join(s)


# ------------------------------------------------------------------ 05 Farol: riscos
def lugar_05():
    s = [caixa(55)]
    # mar e pedras ao pé do farol
    s.append(camada(p(faixa_agua(-20, W + 20, 330, H + 20, AZUL_ESC, 10, 60, 2), AZUL_ESC), 1))
    # a pedra é larga e de topo chato: o Davi (na faixa da pergunta) pisa nela, longe das listras do farol, que fica na ponta
    s.append(camada(p("M-20 400 C40 352 200 346 330 356 C390 362 410 420 420 500 L-20 500Z", KRAFT_ESC), 2, "kra"))
    s.append(farol(46, 366, 300, 1.05))
    # quadro da matriz de risco pregado num cavalete
    s.append(camada(f'<rect x="520" y="300" width="10" height="120" fill="{KRAFT_ESC}"/><rect x="800" y="300" width="10" height="120" fill="{KRAFT_ESC}"/>', 2, "kra"))
    s.append(quadro(470, 40, 400, 270, CREME))
    s.append(txt(670, 70, "MATRIZ DE RISCOS", 18))
    cores = [[mix(AMARELO, CREME, .6), AMARELO, AMARELO_ESC], [mix(AZUL_CLARO, CREME, .4), mix(AMARELO, CREME, .6), AMARELO], [mix(AZUL_CLARO, CREME, .2), mix(AZUL_CLARO, CREME, .4), mix(AMARELO, CREME, .6)]]
    for j in range(3):
        for i in range(3):
            s.append(camada(f'<rect x="{540 + i * 92}" y="{86 + j * 68}" width="88" height="64" fill="{cores[j][i]}"/>', 1))
    s.append(txt(510, 190, "probabilidade", 12, AZUL_ESC, 600, extra=' transform="rotate(-90 510 190)"'))
    s.append(txt(676, 300, "impacto", 12, AZUL_ESC, 600))
    for x, y, c in ((720, 110, MARINHO), (640, 180, AMARELO), (600, 250, MARINHO), (700, 240, AMARELO)):
        s.append(alfinete(x, y, c, 7))
    # nuvem de tempestade de papel pendurada, com raio recortado; boia salva-vidas
    s.append(f'<line x1="1040" y1="0" x2="1040" y2="60" stroke="{BARB}" stroke-width="1.4"/>')
    s.append(camada(p("M960 110 C950 80 990 62 1010 76 C1020 46 1074 46 1080 80 C1110 76 1124 108 1100 120Z", mix(MARINHO, CINZA, .5)), 3))
    s.append(camada(p("M1036 118 L1018 160 L1036 158 L1024 196 L1062 146 L1044 148 L1058 118Z", AMARELO), 3))
    s.append(camada(f'<circle cx="1010" cy="300" r="56" fill="{CREME}"/><circle cx="1010" cy="300" r="28" fill="{AZUL_ESC}"/>'
                    + "".join(p(f"M{1010 + 56 * __import__('math').cos(a):.1f} {300 + 56 * __import__('math').sin(a):.1f} L{1010 + 28 * __import__('math').cos(a):.1f} {300 + 28 * __import__('math').sin(a):.1f} L{1010 + 28 * __import__('math').cos(a + .5):.1f} {300 + 28 * __import__('math').sin(a + .5):.1f} L{1010 + 56 * __import__('math').cos(a + .5):.1f} {300 + 56 * __import__('math').sin(a + .5):.1f}Z", AMARELO) for a in (0.3, 1.87, 3.44, 5.01)), 3))
    s.append(camada(f'<circle cx="1010" cy="300" r="28" fill="{AZUL_ESC}"/>', 3))
    # o trapiche de madeira na direita: a Otter pisa nele, nunca em cima da água
    s.append(cais(740, W + 20, 384, 30, 10))
    s.append(fita(480, 24, 80, 22, -8, seed=9) + fita(790, 24, 80, 22, 10, seed=10))
    return "".join(s)


# ------------------------------------------------------------------ 06 Sala do quadro: ágil (Scrum e Kanban)
def lugar_06():
    s = [caixa(66, parede=mix(KRAFT_CLARO, CREME, .45), janela=(990, 60, 170, 150))]
    s.append(quadro(60, 36, 860, 300, CREME))
    cols = ["A FAZER", "FAZENDO", "REVISÃO", "FEITO"]
    for i, c in enumerate(cols):
        x = 70 + i * 212
        s.append(txt(x + 106, 66, c, 15, AZUL_ESC, 800))
        if i:
            s.append(f'<line x1="{x}" y1="48" x2="{x}" y2="326" stroke="{AZUL_CLARO}" stroke-width="2"/>')
    import random as _r
    rr = _r.Random(6)
    for i, n in enumerate((5, 3, 2, 4)):
        for k in range(n):
            col, lin = k % 2, k // 2
            s.append(nota(84 + i * 212 + col * 96, 84 + lin * 78, 84, 62, (AMARELO, mix(AMARELO, CREME, .4), AZUL_CLARO)[rr.randrange(3)], rr.uniform(-4, 4)))
    s.append(camada(f'<rect x="434" y="50" width="54" height="20" fill="{MARINHO}"/>' + txt(461, 65, "WIP 3", 12, CREME), 3))
    s.append(fita(70, 20, 80, 22, -10, seed=11) + fita(840, 20, 80, 22, 10, seed=12))
    s.append(chao())
    # banquinhos em roda para a reunião em pé
    for x in (980, 1070):
        s.append(camada(f'<rect x="{x}" y="330" width="60" height="12" fill="{AMARELO}"/><rect x="{x + 8}" y="342" width="8" height="58" fill="{KRAFT_ESC}"/><rect x="{x + 44}" y="342" width="8" height="58" fill="{KRAFT_ESC}"/>', 3))
    s.append(camada(f'<rect x="1000" y="240" width="110" height="80" fill="{CREME}"/>' + txt(1055, 262, "SPRINT 4", 13, MARINHO) + "".join(f'<rect x="{1010 + i * 14}" y="272" width="10" height="10" fill="{AMARELO if i < 4 else AZUL_CLARO}"/>' for i in range(7)), 2))
    return "".join(s)


# ------------------------------------------------------------------ 07 Terminal de passageiros: processo (BPMN)
def lugar_07():
    s = [caixa(77, parede=mix(CREME, AZUL_CLARO, .2))]
    s.append(quadro(50, 30, 700, 250, CREME))
    s.append(txt(400, 58, "COMO É · ATENDIMENTO NO BALCÃO", 16))
    # raias
    for j in range(2):
        s.append(f'<line x1="60" y1="{150 + j * 70}" x2="740" y2="{150 + j * 70}" stroke="{AZUL_CLARO}" stroke-width="1.4"/>')
    s.append(camada(f'<circle cx="100" cy="115" r="18" fill="none" stroke="{MARINHO}" stroke-width="3"/>', 1))
    tarefas = [(150, 95, "senha"), (290, 165, "conferir"), (520, 95, "pagar"), (600, 235, "embarcar")]
    for x, y, t in tarefas:
        s.append(camada(f'<rect x="{x}" y="{y}" width="110" height="42" rx="8" fill="{mix(AMARELO, CREME, .5)}"/>', 2) + txt(x + 55, y + 27, t, 14, MARINHO, 600))
    s.append(camada(p("M440 116 L466 90 L492 116 L466 142Z", AZUL_CLARO) + txt(466, 121, "×", 16, MARINHO), 2))
    s.append(camada(f'<circle cx="720" cy="256" r="16" fill="none" stroke="{MARINHO}" stroke-width="5"/>', 1))
    s.append(barbante("M118 115 L150 115 M260 116 L290 186 M400 186 L440 116 M492 116 L520 116 M630 116 C700 116 560 236 600 256 M710 256 L704 256", BARB, 2))
    s.append(fita(60, 14, 80, 22, -10, seed=13) + fita(670, 14, 80, 22, 10, seed=14))
    s.append(chao())
    # balcão com o guichê e a fila de malas esperando
    s.append(terminal(820, CHAO, 340, 190))
    for i, (x, c) in enumerate(((260, AMARELO), (330, AZUL), (390, AMARELO_ESC), (450, MARINHO))):
        s.append(camada(f'<rect x="{x}" y="{CHAO - 50 - i * 3}" width="44" height="{50 + i * 3}" rx="5" fill="{c}"/><rect x="{x + 14}" y="{CHAO - 60 - i * 3}" width="16" height="12" rx="4" fill="none" stroke="{SEPIA}" stroke-width="3"/>', 3, "kra"))
    s.append(camada(f'<rect x="620" y="300" width="8" height="100" fill="{SEPIA}"/><rect x="760" y="300" width="8" height="100" fill="{SEPIA}"/>', 2) + barbante("M624 306 Q694 330 764 306", mix(AMARELO_ESC, SEPIA, .2), 3))
    return "".join(s)


# ------------------------------------------------------------------ 08 Armazém: Lean e desperdícios
def lugar_08():
    s = [caixa(88, parede=KRAFT_CLARO)]
    s.append(camada(f'<rect x="-20" y="-20" width="{W + 40}" height="{CHAO + 20}" fill="{KRAFT}"/>' + "".join(f'<rect x="{i * 22}" y="0" width="7" height="{CHAO}" fill="{KRAFT_ESC}" opacity=".3"/>' for i in range(56)), 1, "kra"))
    # estantes com caixas: a da esquerda arrumada, a da direita com estoque parado empilhado até o teto
    for ex in (60, 760):
        s.append(camada("".join(f'<rect x="{ex}" y="{110 + j * 96}" width="380" height="10" fill="{MARINHO}"/>' for j in range(3)) + f'<rect x="{ex}" y="60" width="10" height="340" fill="{MARINHO}"/><rect x="{ex + 370}" y="60" width="10" height="340" fill="{MARINHO}"/>', 2))
    for j in range(3):
        for i in range(4):
            s.append(conteiner(80 + i * 88, 50 + j * 96, 70, 58, (AMARELO, AZUL, KRAFT, AMARELO)[(i + j) % 4], 3))
    import random as _r
    rr = _r.Random(8)
    for j in range(3):
        for i in range(7):
            s.append(conteiner(772 + i * 50 + rr.uniform(-6, 6), 40 + j * 96 + rr.uniform(-8, 4), 46, 68, (KRAFT, KRAFT_ESC, AMARELO_ESC)[rr.randrange(3)], 3))
    s.append(f'<g transform="rotate(-4 960 40)">' + camada(f'<rect x="880" y="22" width="170" height="34" fill="{CREME}"/>' + txt(965, 46, "estoque parado", 16, MARINHO), 4) + "</g>")
    s.append(f'<g transform="rotate(3 260 34)">' + camada(f'<rect x="190" y="18" width="150" height="34" fill="{AMARELO}"/>' + txt(265, 42, "5S · no lugar", 16, MARINHO), 4) + "</g>")
    s.append(chao())
    # carrinho de palete no meio
    s.append(camada(f'<rect x="520" y="370" width="160" height="14" fill="{KRAFT_ESC}"/><rect x="530" y="384" width="140" height="8" fill="{KRAFT_ESC}"/>', 3, "kra"))
    s.append(conteiner(540, 316, 120, 54, AZUL, 4))
    s.append(camada(f'<rect x="676" y="300" width="8" height="80" fill="{AMARELO_ESC}"/><circle cx="690" cy="392" r="9" fill="{SEPIA}"/>', 4))
    return "".join(s)


# ------------------------------------------------------------------ 09 Balança e laboratório: qualidade e variação
def lugar_09():
    s = [caixa(99, parede=mix(CREME, AZUL_CLARO, .25))]
    s.append(quadro(50, 34, 620, 250, CREME))
    s.append(txt(360, 62, "GRÁFICO DE CONTROLE · PESO DA CARGA", 16))
    s.append(barbante("M80 100 L640 100", AZUL_ESC, 2) + barbante("M80 236 L640 236", AZUL_ESC, 2))
    s.append(f'<line x1="80" y1="168" x2="640" y2="168" stroke="{AZUL}" stroke-width="1.6" stroke-dasharray="8 6"/>')
    s.append(txt(652, 104, "LSC", 11, AZUL_ESC, 800, "start") + txt(652, 240, "LIC", 11, AZUL_ESC, 800, "start"))
    import random as _r
    rr = _r.Random(3)
    pts = [(100 + i * 36, 168 + rr.uniform(-40, 40)) for i in range(15)]
    pts[11] = (pts[11][0], 86)
    s.append(barbante("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts), MARINHO, 1.6))
    s.append("".join(alfinete(x, y, MARINHO if i != 11 else AMARELO, 5 if i != 11 else 8) for i, (x, y) in enumerate(pts)))
    s.append(fita(60, 18, 80, 22, -10, seed=15) + fita(590, 18, 80, 22, 10, seed=16))
    # Pareto em barras de papel
    s.append(quadro(740, 60, 400, 200, CREME))
    s.append(txt(940, 88, "PARETO · RECLAMAÇÕES", 14, AZUL_ESC))
    for i, hh in enumerate((130, 86, 44, 26, 14)):
        s.append(camada(f'<rect x="{770 + i * 72}" y="{246 - hh}" width="56" height="{hh}" fill="{AMARELO if i < 2 else AZUL_CLARO}"/>', 2))
    s.append(barbante("M798 160 Q900 100 1100 98", MARINHO, 1.4))
    s.append(chao())
    # bancada com a balança e os frascos de amostra
    s.append(mesa(160, 320, 520))
    s.append(camada(f'<rect x="200" y="300" width="130" height="20" fill="{MARINHO}"/><rect x="258" y="244" width="12" height="56" fill="{MARINHO}"/>', 3))
    s.append(camada(f'<circle cx="264" cy="236" r="28" fill="{CREME}"/><line x1="264" y1="236" x2="278" y2="218" stroke="{SEPIA}" stroke-width="2.4"/>', 4))
    s.append(conteiner(222, 262, 46, 38, AMARELO, 4))
    for i in range(4):
        s.append(camada(f'<rect x="{400 + i * 56}" y="{276}" width="34" height="44" rx="6" fill="{mix(AZUL_CLARO, CREME, .3)}"/><rect x="{400 + i * 56}" y="{296 - i * 4}" width="34" height="{24 + i * 4}" rx="4" fill="{(AMARELO, AMARELO_ESC, AZUL, AMARELO)[i]}"/>', 3))
    return "".join(s)


# ------------------------------------------------------------------ 10 Esteira e guichês: gargalo e filas
def lugar_10():
    s = [caixa(110, parede=mix(KRAFT_CLARO, CREME, .3))]
    # painel de senhas
    s.append(camada(f'<rect x="900" y="40" width="240" height="100" fill="{MARINHO}"/>', 2))
    s.append(txt(1020, 82, "SENHA 047", 26, AMARELO) + txt(1020, 118, "guichê 2 · espera 38 min", 14, CREME, 600))
    s.append(chao())
    # esteira longa: caixas espaçadas antes, empilhadas na frente do posto estreito (o gargalo), poucas depois
    s.append(camada(f'<rect x="20" y="290" width="1120" height="18" rx="9" fill="{SEPIA}"/>' + "".join(f'<circle cx="{34 + i * 26}" cy="299" r="5" fill="{CINZA}"/>' for i in range(43))
                    + "".join(f'<rect x="{60 + i * 180}" y="308" width="10" height="92" fill="{SEPIA}"/>' for i in range(7)), 2))
    for x in (40, 160, 270, 370):
        s.append(conteiner(x, 248, 54, 42, AMARELO, 3))
    for i in range(6):
        s.append(conteiner(430 + i * 34, 248 - (i % 2) * 40, 52, 42, (AMARELO, KRAFT, AZUL)[i % 3], 3))
    s.append(camada(f'<rect x="650" y="140" width="80" height="150" fill="{CREME}"/><rect x="660" y="170" width="60" height="60" fill="{mix(MARINHO, SEPIA, .4)}"/><rect x="640" y="130" width="100" height="16" fill="{MARINHO}"/>', 3))
    s.append(f'<g transform="rotate(-3 690 110)">' + camada(f'<rect x="630" y="94" width="120" height="30" fill="{AMARELO}"/>' + txt(690, 115, "gargalo", 16, MARINHO), 4) + "</g>")
    for x in (860, 1060):
        s.append(conteiner(x, 248, 54, 42, AZUL, 3))
    s.append(barbante("M740 230 C800 200 900 210 960 236", BARB, 2))
    return "".join(s)


# ------------------------------------------------------------------ 11 Praça do mercado: mudança e partes interessadas
def lugar_11():
    s = [caixa(121)]
    s.append(barbante("M0 40 Q300 110 600 50 Q900 110 1200 40", BARB, 1.6))
    s.append(camada("".join(p(f"M{x} {44 + abs((x % 600) - 300) * .12:.0f} l14 26 l14 -26Z", AMARELO if i % 2 == 0 else AZUL) for i, x in enumerate(range(30, 1180, 60))), 2))
    s.append(chao(mix(KRAFT, CREME, .2)))
    # barracas
    for k, (x, cor) in enumerate(((40, AMARELO), (840, AZUL))):
        s.append(camada(f'<rect x="{x + 20}" y="210" width="280" height="190" fill="{KRAFT_CLARO}"/><rect x="{x + 10}" y="300" width="300" height="20" fill="{KRAFT}"/>', 2, "kra"))
        lis = "".join(f'<rect x="{x + i * 40}" y="160" width="20" height="50" fill="{CREME}"/>' for i in range(8))
        s.append(camada(f'<rect x="{x}" y="160" width="320" height="50" fill="{cor}"/>' + lis + "".join(f'<path d="M{x + i * 40} 210 q20 18 40 0Z" fill="{cor if i % 2 == 0 else CREME}"/>' for i in range(8)), 3))
        s.append(camada("".join(f'<circle cx="{x + 50 + i * 36}" cy="290" r="13" fill="{(AMARELO, AMARELO_ESC, CREME, AMARELO, AMARELO_ESC, CREME, AMARELO)[i]}"/>' for i in range(7)), 3))
    # cavalete com o mapa de partes interessadas (poder x interesse)
    s.append(camada(f'<path d="M470 400 L520 120 M730 400 L680 120 M600 400 L600 130" stroke="{KRAFT_ESC}" stroke-width="10"/>', 2, "kra"))
    s.append(quadro(450, 90, 300, 220, CREME))
    s.append(f'<line x1="600" y1="100" x2="600" y2="300" stroke="{AZUL_CLARO}" stroke-width="2"/><line x1="460" y1="200" x2="740" y2="200" stroke="{AZUL_CLARO}" stroke-width="2"/>')
    s.append(txt(530, 120, "manter satisfeito", 11, AZUL_ESC, 600) + txt(670, 120, "envolver de perto", 11, AZUL_ESC, 600)
             + txt(530, 292, "monitorar", 11, AZUL_ESC, 600) + txt(670, 292, "manter informado", 11, AZUL_ESC, 600))
    for x, y, c in ((660, 150, MARINHO), (700, 170, AMARELO), (520, 160, AMARELO), (680, 250, MARINHO), (510, 260, MARINHO), (560, 240, AMARELO)):
        s.append(alfinete(x, y, c, 7))
    # megafone num poste
    s.append(camada(f'<rect x="790" y="60" width="8" height="340" fill="{SEPIA}"/>', 2) + camada(p("M796 70 L846 50 L846 104 L796 88Z", MARINHO), 3))
    return "".join(s)


# ------------------------------------------------------------------ 12 Mirante da inauguração: entrega e encerramento
def lugar_12():
    s = [caixa(132)]
    s.append(camada(p(faixa_agua(-20, W + 20, 250, H + 20, AZUL, 8, 60, 3), AZUL), 1))
    s.append(barco(40, 336, .7))
    s.append(cais(560, W + 20, 290, 40, 12, estacas=False))
    s.append(guindaste(900, 300, 220, 200, .6, carga=False))
    s.append(chao())
    # painel de indicadores do encerramento (antes e depois)
    s.append(quadro(60, 40, 440, 230, CREME))
    s.append(txt(280, 70, "ANTES · DEPOIS", 18))
    for i, (a, d) in enumerate(((150, 70), (120, 160), (90, 140))):
        y = 96 + i * 54
        s.append(camada(f'<rect x="100" y="{y}" width="{a}" height="16" fill="{AZUL_CLARO}"/><rect x="100" y="{y + 20}" width="{d}" height="16" fill="{AMARELO}"/>', 2))
    s.append(camada(f'<path d="M340 230 A70 70 0 0 1 480 230Z" fill="{mix(AZUL_CLARO, CREME, .3)}"/><path d="M410 230 L456 186" stroke="{MARINHO}" stroke-width="4"/>', 2))
    s.append(fita(70, 24, 80, 22, -10, seed=17) + fita(420, 24, 80, 22, 10, seed=18))
    # a fita da inauguração entre dois postes, com o laço; bandeirolas
    s.append(camada(f'<rect x="560" y="250" width="12" height="150" fill="{MARINHO}"/><rect x="1080" y="250" width="12" height="150" fill="{MARINHO}"/>', 3))
    s.append(camada(p("M566 300 C700 320 940 290 1086 304 L1086 318 C940 306 700 334 566 314Z", AMARELO) + p("M820 300 l-26 46 l26 -14 l26 14Z", AMARELO_ESC) + f'<circle cx="820" cy="308" r="14" fill="{AMARELO_ESC}"/>', 4))
    s.append(barbante("M560 256 Q830 300 1090 256", BARB, 1.4))
    s.append(camada("".join(p(f"M{x} {262 + (1 - ((x - 560) / 265 - 1) ** 2) * 26:.0f} l12 22 l12 -22Z", AMARELO if i % 2 == 0 else CREME) for i, x in enumerate(range(580, 1080, 50))), 3))
    return "".join(s)


LUGARES = {1: lugar_01, 2: lugar_02, 3: lugar_03, 4: lugar_04, 5: lugar_05, 6: lugar_06, 7: lugar_07, 8: lugar_08, 9: lugar_09, 10: lugar_10, 11: lugar_11, 12: lugar_12}
