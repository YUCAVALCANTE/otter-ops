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

from material import camada as _camada


def camada(conteudo, altura=2, mat="fel", extra=""):
    """Os bichos são de feltro recortado (macio, sem o fio claro de papel na borda); o papelão continua papelão."""
    return _camada(conteudo, altura, "fel" if mat in ("pap", "fel") else mat, extra)


ESCALA = {"otter": 1.0, "davi": .5, "iara": 1.22}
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


def olho(cx, cy, r, cor=SEPIA, brilho=True, cls="olho", feliz=False, preocupado=False, aro=None, kb=.32):
    """Olho de papel. aro: uma folhinha mais clara atrás do olho (separa o olho escuro do pelo escuro quando o bicho
    aparece pequeno, ~90 px). kb: tamanho do brilho (um brilho grande lê como olho vivo mesmo com 2 px)."""
    if OLHO_FECHADO or feliz:
        k = -1 if feliz else 1   # feliz: arco para cima (olho sorrindo); piscando: arco para baixo
        return (f'<g class="{cls}"><path d="M{cx - r * 1.1:.1f} {cy + r * .2 * k:.1f} Q{cx} {cy - r * .9 * k:.1f} {cx + r * 1.1:.1f} {cy + r * .2 * k:.1f}" '
                f'fill="none" stroke="{cor}" stroke-width="{r * .55:.1f}" stroke-linecap="round"/></g>')
    s = f'<g class="{cls}">'
    if aro:
        s += f'<ellipse cx="{cx}" cy="{cy}" rx="{r * 1.32:.1f}" ry="{r * 1.24:.1f}" fill="{aro}"/>'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .92:.1f}" fill="{cor}"/>'
    if brilho:
        s += f'<circle cx="{cx - r * .3 + (r * .25 if preocupado else 0):.1f}" cy="{cy - r * .34:.1f}" r="{r * kb:.1f}" fill="#fffaf0"/>'
    return s + "</g>"


def faixa(d, cor, larg, extra=""):
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{larg}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


# ================================================================ peças comuns
def _tubo(juntas, cap0=True, cap1=True):
    """Membro articulado: juntas [(x, y, r)] do ombro (ou quadril) até o pulso; o contorno passa a r de cada junta,
    então o cotovelo e o joelho aparecem como dobra e o membro afina até a mão."""
    n = len(juntas)
    esq, dir_ = [], []
    for i, (x, y, r) in enumerate(juntas):
        xa, ya = juntas[max(0, i - 1)][:2]
        xb, yb = juntas[min(n - 1, i + 1)][:2]
        tx, ty = xb - xa, yb - ya
        L = math.hypot(tx, ty) or 1
        nx, ny = -ty / L, tx / L
        esq.append((x + nx * r, y + ny * r))
        dir_.append((x - nx * r, y - ny * r))
    (x0, y0, r0), (x1, y1, _) = juntas[0], juntas[1]
    L = math.hypot(x1 - x0, y1 - y0) or 1
    ini = [(x0 - (x1 - x0) / L * r0 * .9, y0 - (y1 - y0) / L * r0 * .9)] if cap0 else []
    (xa, ya, _), (xb, yb, rb) = juntas[-2], juntas[-1]
    L = math.hypot(xb - xa, yb - ya) or 1
    fim = [(xb + (xb - xa) / L * rb * .9, yb + (yb - ya) / L * rb * .9)] if cap1 else []
    return suave(ini + esq + fim + list(reversed(dir_)))


def _pe_palmado(x, y, comp, cor, lado=1, dedos=5, abre=None, membrana=None, unha=SEPIA):
    """Pé palmado pousado no chão, visto de lado e um pouco de cima (para a membrana aparecer): o calcanhar em (x, y),
    os dedos em leque para o lado `lado`, a membrana mais clara entre eles com a borda recortada em arco, as unhas."""
    abre = comp * .34 if abre is None else abre
    membrana = membrana or mix(cor, KRAFT_CLARO, .55)
    pontas = []
    for k in range(dedos):
        t = k / (dedos - 1)
        pontas.append((x + lado * comp * (.80 + .2 * math.sin(math.pi * t)), y - abre * (1 - t) + 1))
    cx, cy = x + lado * comp * .32, y - abre * .45   # meio da palma
    d = f"M{x - lado * comp * .16:.1f} {y - abre * .62:.1f} L{pontas[0][0]:.1f} {pontas[0][1]:.1f}"
    for (ax, ay), (bx, by) in zip(pontas, pontas[1:]):
        mx, my = (ax + bx) / 2, (ay + by) / 2
        d += f" Q{mx + (cx - mx) * .28:.1f} {my + (cy - my) * .28:.1f} {bx:.1f} {by:.1f}"
    d += f" L{x + lado * comp * .4:.1f} {y + 1.5:.1f} L{x - lado * comp * .12:.1f} {y + 1.5:.1f} Q{x - lado * comp * .24:.1f} {y - abre * .3:.1f} {x - lado * comp * .16:.1f} {y - abre * .62:.1f}Z"
    w = max(2.2, comp * .085)
    raios = "".join(f'<path d="M{cx:.1f} {cy:.1f} L{tx - lado * 2:.1f} {ty:.1f}" stroke="{mix(cor, SEPIA, .25)}" stroke-width="{w:.1f}" stroke-linecap="round"/>' for tx, ty in pontas)
    unhas = "".join(f'<path d="M{tx - lado:.1f} {ty:.1f} l{lado * comp * .07:.1f} {.6:.1f}" stroke="{unha}" stroke-width="{max(1.3, w * .6):.1f}" stroke-linecap="round"/>' for tx, ty in pontas)
    palma = f'<ellipse cx="{x + lado * comp * .1:.1f}" cy="{y - abre * .32:.1f}" rx="{comp * .3:.1f}" ry="{abre * .42:.1f}" fill="{cor}"/>'
    return p(d, membrana) + raios + palma + unhas


# ================================================================ OTTER (lontra-neotropical)
# A lontra é montada em peças (cauda, pernas de lá, tronco com o pescoço, pernas de cá, cabeça), como um boneco de papel
# articulado: o tronco é fundo no peito e largo nos ombros, as patas têm ombro/coxa, cotovelo/joelho e o pé palmado.
# A cabeça é UMA só, desenhada num sistema local (origem na nuca, de perfil para a direita) e posta em cada pose.
_CAB = [(-8, -16), (2, -29), (20, -37), (42, -39), (62, -35), (77, -27), (89, -19), (97, -13), (102, -6), (102, 2),
        (97, 8), (86, 13), (70, 18), (52, 25), (34, 31), (14, 33), (-4, 28), (-10, 8)]
_CAB_K = 1.2   # cabeça um pouco maior que a anatômica: o rosto precisa ler com o bicho a 90 px


def _T_cab(ox, oy, ang=0, k=_CAB_K):
    a = math.radians(ang); c, s = math.cos(a), math.sin(a)
    return lambda x, y: (ox + (x * c - y * s) * k, oy + (x * s + y * c) * k)


def _otter_cabeca_svg(T, olhos="normal", boca=False, alt=3):
    """A cabeça larga e achatada, focinho rombudo, orelha pequena e baixa, garganta clara CURTA (só lábios, queixo e o
    alto da garganta), o coxim do nariz escuro e os bigodes."""
    s = []
    o = suave([T(*q) for q in [(4, -26), (10, -37), (20, -39), (26, -28)]])
    s.append(camada(p(o, LONTRA_ESC) + p(suave([T(*q) for q in [(10, -28), (13, -34), (19, -34), (22, -28)]]), SEPIA, ' opacity=".5"'), alt - 1))
    D = suave([T(*q) for q in _CAB])
    (gx1, gy1), (gx2, gy2) = T(40, -40), T(40, 34)
    # lábio claro fino só junto da boca e, sob o queixo, uma mancha CURTA e LARGA que não passa da linha do maxilar
    # (uma faixa fina do focinho ao peito vira "graveto na boca" quando a lontra é pequena na cena)
    clara = [(104, 2), (94, 4), (82, 6), (70, 4), (56, 2), (42, 5), (32, 12), (28, 22), (30, 44), (106, 44)]
    lab = p(suave([T(*q) for q in clara]), LONTRA_CLARA)
    s.append(camada(_pelo(D, gx1, gy1, gx2, gy2, amp=.6, sd=77) + recortado_simples(D, lab), alt, extra=' class="cabeca-o"'))
    # o rosto é pensado para ler a 90 px: coxim do nariz grande e quase preto, olho escuro grande com brilho e um aro
    # de pelo mais claro em volta (separa o olho do pelo escuro), boca em traço grosso sobre o lábio creme
    nar = [T(*q) for q in [(88, -16), (101, -14), (107, -5), (105, 4), (96, 3), (88, -6)]]
    s.append(fino(p(suave(nar), mix(SEPIA, "#000000", .35)) + f'<circle cx="{T(99, -9)[0]:.1f}" cy="{T(99, -9)[1]:.1f}" r="2.2" fill="#fffaf0" opacity=".45"/>'))
    ex, ey = T(62, -15)
    s.append(fino(olho(round(ex, 1), round(ey, 1), 8.2, cor=mix(SEPIA, "#000000", .3), feliz=(olhos == "feliz"), preocupado=(olhos == "preocupado"),
                       aro=mix(LONTRA, LONTRA_CLARA, .55), kb=.4)))
    if olhos == "preocupado":
        # sobrancelha franzida bem marcada: sobe para o meio da testa (preocupação, não raiva nem choro)
        a, b = T(48, -30), T(74, -34)
        s.append(fino(f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{(a[0] + b[0]) / 2:.1f} {(a[1] + b[1]) / 2 + 4:.1f} {b[0]:.1f} {b[1]:.1f}" stroke="{mix(SEPIA, "#000000", .2)}" stroke-width="5.2" fill="none" stroke-linecap="round"/>'))
    if boca:
        q = [T(*c) for c in ((101, 6), (84, 10), (66, 12), (76, 25), (96, 18))]
        s.append(fino(p(suave(q), mix(SEPIA, "#8a2e26", .45)) + p(suave([T(90, 16), T(78, 20), T(88, 21)]), mix("#c97a6a", CARTA, .2))))
    else:
        # boca fechada: um traço grosso; o canto sobe (atenta, de bem) ou desce um pouco (preocupada)
        a, b = T(101, 6), T(70, 11)
        canto = (b[0], b[1] + 4) if olhos == "preocupado" else (b[0] - 2, b[1] - 4)
        s.append(fino(f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{(a[0] + b[0]) / 2:.1f} {b[1] + 3:.1f} {b[0]:.1f} {b[1]:.1f} L{canto[0]:.1f} {canto[1]:.1f}" stroke="{mix(SEPIA, "#000000", .3)}" stroke-width="3.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'))
    b = []
    for (x0, y0, x1, y1, cx, cy) in ((90, -3, 140, -18, 116, -14), (92, 0, 146, 0, 120, -2), (90, 3, 140, 16, 116, 8),
                                     (86, 5, 128, 28, 108, 18), (88, -6, 130, -32, 110, -22)):
        A, B, Cc = T(x0, y0), T(x1, y1), T(cx, cy)
        b.append(f'<path d="M{A[0]:.1f} {A[1]:.1f} Q{Cc[0]:.1f} {Cc[1]:.1f} {B[0]:.1f} {B[1]:.1f}" stroke="{CREME}" stroke-width="1.3" fill="none" stroke-linecap="round" opacity=".95"/>')
    b += [f'<circle cx="{T(x, y)[0]:.1f}" cy="{T(x, y)[1]:.1f}" r="1.3" fill="{SEPIA}" opacity=".55"/>' for x, y in ((86, -4), (91, -1), (85, 1), (90, 3))]
    s.append(fino("".join(b)))
    return f'<g class="cabeca">{"".join(s)}</g>'


def _apito(x, y, ang=0):
    """Apito amarelo de plástico pendurado no cordão: grande e com o contorno azul-marinho para continuar visível com
    o bicho pequeno (a peça aparece em todas as poses, no peito)."""
    return camada(f'<g transform="rotate({ang} {x} {y})"><rect x="{x - 4}" y="{y - 9}" width="38" height="18" rx="7" fill="{AMARELO}" stroke="{MARINHO}" stroke-width="3"/>'
                  f'<rect x="{x + 22}" y="{y - 9}" width="11" height="7" rx="1.5" fill="{AMARELO_ESC}" stroke="{MARINHO}" stroke-width="2.4"/>'
                  f'<circle cx="{x + 7}" cy="{y}" r="3.6" fill="{MARINHO}"/>'
                  f'<circle cx="{x - 8}" cy="{y}" r="4.4" fill="none" stroke="{MARINHO}" stroke-width="2.4"/></g>', 2)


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


def _gr(x1, y1, x2, y2, cores):
    """Degradê do volume (luz de cima e da esquerda): o feltro fica mais claro no dorso e mais escuro na barriga sem
    nenhuma emenda. Devolve (defs, fill)."""
    gid = _novo_id("gr")
    n = len(cores) - 1
    st = "".join(f'<stop offset="{k / n:.2f}" stop-color="{c}"/>' for k, c in enumerate(cores))
    return (f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient>', f"url(#{gid})")


def _pelo(d, x1, y1, x2, y2, base=None, amp=.7, sd=1, cores=None):
    """Peça de feltro da lontra com o degradê do volume e um picote bem leve na borda."""
    base = base or LONTRA
    df, fill = _gr(x1, y1, x2, y2, cores or [mix(base, LUZ, .9), base, mix(base, SOMBRA_PELO, .9)])
    return df + p(franja(d, amp, 6, sd) if amp else d, fill)


def _membro(juntas, cor, alt, sd, pe=None, franjar=1.2):
    """Perna (ou braço) de papel: o tubo articulado com picote leve e, se houver, o pé palmado (x, y, comp)."""
    xs = [j[0] for j in juntas]; ys = [j[1] for j in juntas]
    s = _pelo(_tubo(juntas), min(xs) - 30, min(ys) - 30, max(xs) + 20, max(ys) + 10, base=cor, amp=franjar * .5, sd=sd)
    if pe:
        x, y, comp = pe[:3]
        s = _pe_palmado(x, y, comp, cor, lado=pe[3] if len(pe) > 3 else 1) + s
    return camada(s, alt)


def _mao(x, y, ang, cor, r=9, aponta=False):
    """Mão de lontra fechada (oval com os dedinhos e as garras); aponta: o dedo da frente esticado."""
    g = f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.25:.1f}" ry="{r:.1f}" fill="{cor}"/>'
    for k in range(3):
        g += f'<path d="M{x + r * .9:.1f} {y - r * .5 + k * r * .5:.1f} l3.5 .5" stroke="{SEPIA}" stroke-width="1.5" stroke-linecap="round"/>'
    if aponta:
        g += f'<path d="M{x + r * .6:.1f} {y - r * .55:.1f} L{x + r * 2.4:.1f} {y - r * .7:.1f} L{x + r * 2.5:.1f} {y - r * .1:.1f} L{x + r * .6:.1f} {y + r * .1:.1f}Z" fill="{cor}"/>'
        g += f'<path d="M{x + r * 2.45:.1f} {y - r * .42:.1f} l3.5 0" stroke="{SEPIA}" stroke-width="1.6" stroke-linecap="round"/>'
    return f'<g transform="rotate({ang} {x} {y})">{g}</g>'


def otter(pose="corpo"):
    """corpo: de quatro, alerta. aponta: de quatro, a pata da frente dobrada no cotovelo apontando, boca falando.
    feliz: comemorando em pé nas patas de trás, braços para cima, boca aberta. pensa: sentada, pata no queixo.
    preocupa: sentada encolhida, cabeça baixa, sobrancelha franzida."""
    if pose == "feliz":
        return _otter_em_pe()
    if pose in ("pensa", "preocupa"):
        return _otter_sentada(preocupa=pose == "preocupa")
    chao = 400
    aponta = pose == "aponta"
    esc = mix(LONTRA_ESC, SEPIA, .15)
    s = [SOMBRA_CHAO.format(cx=330, cy=chao + 2, rx=260, ry=11),
         f'<ellipse cx="370" cy="{chao + 1}" rx="170" ry="6" fill="#17202e" opacity=".22" filter="url(#sombra)"/>']
    # cauda: grossa e musculosa na base (nasce do quadril sem degrau), afinando em cone até a ponta arredondada
    cauda = [(236, 262), (196, 282), (154, 306), (116, 332), (86, 356), (62, 374), (50, 382), (58, 386), (92, 376), (130, 360),
             (172, 348), (210, 340), (240, 338)]
    s.append(camada(_pelo(suave(cauda), 0, 270, 0, 380, amp=0, sd=30), 2))
    # pernas de lá (mais escuras, atrás do corpo)
    s.append(_membro([(240, 304, 34), (256, 348, 17), (230, 386, 11)], esc, 1, 31, (222, chao - 3, 54)))
    s.append(_membro([(470, 304, 24), (458, 352, 14), (470, 386, 11)], esc, 1, 32, (462, chao - 3, 40)))
    # tronco com o pescoço: ombros altos e peito fundo na frente, cintura um pouco recolhida, quadril redondo; dorso sem
    # corcunda; pescoço tão grosso quanto a cabeça
    tronco = [(576, 262), (550, 248), (512, 238), (474, 236), (430, 242), (380, 248), (330, 248), (280, 244), (240, 248),
              (210, 262), (194, 290), (200, 322), (226, 342), (280, 346), (340, 348), (400, 352), (446, 364), (486, 370),
              (522, 360), (552, 342), (576, 320), (592, 296)]
    D = suave(tronco)
    s.append(camada(_pelo(D, 0, 236, 0, 372, amp=.8, sd=33), 2, extra=' class="tronco"'))
    # colete nos ombros, cordão e apito
    s.append(_colete(D, 410, 516, 226, 376, 458, bolso=(474, 300)))
    hx, hy, hang = (556, 282, -10) if aponta else (554, 282, -6)
    T = _T_cab(hx, hy, hang)
    a = T(14, 20)
    s.append(fino(f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{a[0] - 4:.1f} 328 520 342" stroke="{CREME}" stroke-width="2" fill="none"/>'))
    s.append(_apito(518, 346, 70))
    # pernas de cá: ombro largo e coxa grossa, cotovelo e joelho, pé palmado no chão
    s.append(_membro([(238, 298, 42), (264, 346, 19), (240, 386, 12)], LONTRA, 3, 34, (234, chao, 60)))
    if aponta:
        # braço dobrado no cotovelo: o úmero desce para a frente, o antebraço sobe até a mão que aponta
        s.append(camada(_pelo(_tubo([(492, 298, 32), (512, 350, 16), (560, 352, 12), (586, 346, 10)]), 460, 270, 600, 370, amp=.6, sd=35)
                        + _mao(590, 343, -8, LONTRA, 9, aponta=True), 3))
    else:
        s.append(_membro([(492, 298, 32), (482, 352, 16), (496, 386, 12)], LONTRA, 3, 35, (492, chao, 44)))
    s.append(_otter_cabeca_svg(T, boca=aponta))
    return "".join(s), (0, 200, 700, 208)


def _otter_em_pe():
    """Comemorando: em pé nas patas de trás (a lontra 'periscópio'), cauda levantada, braços CURTOS (lontra não tem
    braço comprido): cotovelo junto do peito e as duas patas abertas na altura do rosto, boca aberta."""
    chao = 400
    esc = mix(LONTRA_ESC, SEPIA, .15)
    s = [SOMBRA_CHAO.format(cx=290, cy=chao + 2, rx=110, ry=11)]
    # cauda levantada: grossa na base, sobe em curva para trás e afina até a ponta
    s.append(camada(_pelo(_tubo([(276, 378, 24), (228, 372, 20), (178, 352, 15), (140, 318, 10), (122, 284, 7), (124, 262, 5)]), 100, 250, 290, 400, sd=30), 2))
    s.append(camada(_pe_palmado(256, chao - 3, 52, esc), 1))
    # braço de lá (mais escuro): curto, cotovelo junto do peito, pata aberta à altura do rosto, atrás da nuca
    s.append(camada(_pelo(_tubo([(292, 176, 17), (268, 184, 13), (252, 146, 10)]), 230, 120, 300, 200, base=esc, sd=32) + _pata_aberta(250, 132, -24, esc, 13), 1))
    tronco = [(300, 112), (280, 138), (264, 186), (254, 250), (250, 316), (256, 366), (280, 394), (334, 394), (356, 366),
              (362, 312), (356, 250), (346, 196), (338, 150), (330, 120)]
    D = suave(tronco)
    s.append(camada(_pelo(D, 250, 200, 370, 260, amp=.8, sd=33), 2, extra=' class="tronco"'))
    s.append(_colete(D, 240, 370, 178, 268, 318, bolso=(272, 222), incl=8))
    T = _T_cab(306, 112, -16)
    s.append(fino(f'<path d="M{T(14, 20)[0]:.1f} {T(14, 20)[1]:.1f} Q292 170 292 200" stroke="{CREME}" stroke-width="2" fill="none"/>'))
    s.append(_apito(298, 204, 90))
    # coxa e pé de cá
    s.append(camada(_pe_palmado(304, chao, 58, LONTRA) + _pelo(suave([(278, 330), (330, 326), (352, 352), (346, 392), (290, 396), (272, 366)]), 270, 320, 350, 400, sd=34), 3))
    s.append(_otter_cabeca_svg(T, boca=True, olhos="feliz"))
    # braço de cá: ombro, cotovelo junto do peito, antebraço curto subindo; a pata aberta fica à frente e abaixo do
    # queixo, sem tocar o focinho (a silhueta mostra focinho e pata separados)
    s.append(camada(_pelo(_tubo([(330, 172, 17), (360, 194, 13), (414, 160, 10)]), 320, 140, 440, 210, sd=35) + _pata_aberta(428, 146, 40, LONTRA, 14), 3))
    # em pé ela é alta: a pose inteira encolhe 8% a partir dos pés para a cabeça e os bigodes caberem na moldura comum
    return f'<g transform="translate(300 {chao}) scale(.92) translate(-300 {-chao})">{"".join(s)}</g>', (0, 60, 700, 348)


def _otter_sentada(preocupa=False):
    """pensa: sentada sobre o quadril, tronco fundo e peito largo, pescoço curto, pata no queixo.
    preocupa: sentada encolhida, cabeça baixa, sobrancelha franzida, as duas patas juntas na frente do peito."""
    chao = 400
    esc = mix(LONTRA_ESC, SEPIA, .15)
    s = [SOMBRA_CHAO.format(cx=250, cy=chao + 2, rx=200, ry=12)]
    cauda = [(236, 366), (180, 382), (110, 393), (44, 398), (24, 400), (54, 403), (140, 403), (230, 401), (262, 392)]
    if preocupa:   # cauda enrolada para perto do corpo
        cauda = [(236, 366), (200, 384), (160, 395), (128, 398), (118, 401), (140, 404), (200, 403), (250, 401), (270, 392)]
    s.append(camada(_pelo(suave(cauda), 0, 366, 0, 404, amp=0), 2))
    # o tronco sentado é uma pera larga: quadril no chão, peito fundo e ombros logo abaixo da cabeça (pescoço curto)
    if preocupa:
        tronco = [(318, 200), (290, 216), (264, 254), (246, 306), (240, 356), (252, 392), (300, 398), (370, 396), (384, 362),
                  (382, 318), (378, 278), (372, 244), (358, 214)]
        T = _T_cab(318, 206, 12, 1.2)   # cabeça só um pouco inclinada: o rosto (olho, focinho, boca) fica à vista
    else:
        tronco = [(314, 166), (286, 186), (264, 234), (248, 296), (240, 352), (252, 392), (300, 398), (372, 396), (386, 360),
                  (384, 312), (378, 262), (370, 218), (354, 180)]
        T = _T_cab(306, 172, -24, 1.2)   # cabeça inclinada para cima, olhando o alto
    D = suave(tronco)
    s.append(camada(_pelo(D, 240, 200, 390, 330, amp=.8, sd=42), 2, extra=' class="tronco"'))
    yc = 228 if preocupa else 210
    s.append(_colete(D, 230, 400, yc, yc + 74, 330, bolso=None, incl=8))
    # coxa grossa e pé palmado de cá, apoiado no chão à frente
    s.append(camada(_pe_palmado(340, chao, 58, LONTRA) + _pelo(suave([(292, 340), (346, 330), (380, 354), (378, 392), (310, 398), (288, 372)]), 290, 330, 380, 400, sd=43), 3))
    if preocupa:
        # as duas patas torcendo-se juntas BAIXO, na frente da barriga (longe do rosto): o braço de lá atrás do de cá
        s.append(camada(_pelo(_tubo([(326, 252, 16), (334, 300, 12), (370, 324, 9)]), 310, 240, 390, 330, base=esc, sd=44) + _mao(376, 322, 10, esc, 8), 2))
        s.append(camada(_pelo(_tubo([(316, 258, 19), (324, 314, 13), (364, 336, 10)]), 300, 240, 390, 340, sd=45) + _mao(370, 336, 16, LONTRA, 9), 3))
    else:
        # pata encostada na garganta, ABAIXO do maxilar e longe do focinho: em tamanho pequeno a silhueta mostra o
        # focinho livre e a pata separada (pata no focinho lia como choro ou comendo)
        q = T(72, 30)
        s.append(camada(_pelo(_tubo([(322, 226, 19), (356, 286, 13), (q[0] + 6, q[1] + 14, 10)]), 300, 190, 400, 300, sd=45)
                        + _mao(q[0] + 4, q[1] + 8, -62, LONTRA, 9), 3))
    # cordão e apito por cima do braço (o apito pende solto no peito e fica sempre à vista)
    a = T(14, 20)
    ax, ay = (334, 268) if preocupa else (350, 206)
    s.append(fino(f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{ax - 12} {ay - 30} {ax} {ay - 8}" stroke="{CREME}" stroke-width="2" fill="none"/>'))
    s.append(_apito(ax, ay, 90))
    s.append(_otter_cabeca_svg(T, olhos="preocupado" if preocupa else "normal"))
    return "".join(s), (0, 60, 700, 348)


def otter_cabeca(olhos="normal"):
    """Busto de perfil para a direita (retrato e celular): a mesma cabeça larga e achatada das poses, pescoço grosso,
    ombros com o colete e o apito. olhos="feliz" (olhos sorrindo e boca aberta) ou "preocupado" (sobrancelha franzida)
    dão as reações do medalhão no celular."""
    s = []
    T = _T_cab(522, 156, -4, 1.04)
    busto = [(534, 128), (506, 142), (474, 186), (450, 250), (436, 320), (430, 366, 0), (650, 366, 0), (642, 320), (626, 262),
             (612, 220), (600, 190)]
    D = suave(busto)
    s.append(camada(_pelo(D, 420, 140, 640, 340, amp=.8, sd=51), 2, extra=' class="tronco"'))
    s.append(_colete(D, 400, 670, 270, 370, 536, bolso=(574, 304), incl=20))
    s.append(fino(f'<path d="M{T(14, 22)[0]:.1f} {T(14, 22)[1]:.1f} Q536 230 580 250" stroke="{CREME}" stroke-width="2" fill="none"/>'))
    s.append(_apito(580, 254, 70))
    s.append(_otter_cabeca_svg(T, boca=olhos == "feliz", olhos=olhos))
    return "".join(s), (370, 100, 310, 262)


# ================================================================ DAVI (filhote de marreca-ananaí)
PENA = mix(KRAFT, SEPIA, .62)     # penugem marrom-escura
PENA2 = mix(KRAFT, SEPIA, .5)
FACE = mix(AMARELO, CARTA, .38)   # amarelo-palha
FACE_ESC = mix(FACE, KRAFT, .45)
PES_D = mix(CINZA_ESC, "#2b2f36", .55)    # pés e pernas cinza-escuros, como no filhote de verdade
BICO_D = mix(mix(SEPIA, MARINHO, .3), CINZA_ESC, .25)


def _prancheta(x, y, ang=-8, w=64, h=80):
    """A prancheta do Davi com o cronograma bonito demais (barras retas, tudo em dia)."""
    barras = "".join(f'<rect x="{x + 10 + k * 6}" y="{y + 24 + k * 10}" width="24" height="6" fill="{[AZUL, AMARELO, AZUL, AMARELO, AZUL][k]}"/>' for k in range(5))
    linhas = "".join(f'<line x1="{x + 7}" y1="{y + 21 + k * 10}" x2="{x + w - 7}" y2="{y + 21 + k * 10}" stroke="{AZUL_CLARO}" stroke-width=".8"/>' for k in range(6))
    corpo = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{KRAFT}"/>'
             f'<rect x="{x + 5}" y="{y + 10}" width="{w - 10}" height="{h - 15}" fill="{CREME}"/>' + linhas + barras
             + f'<rect x="{x + w / 2 - 13}" y="{y - 5}" width="26" height="12" rx="3" fill="{MARINHO}"/>')
    return f'<g transform="rotate({ang} {x + w / 2} {y + h / 2})">{camada(corpo, 3, "kra")}</g>'


def _circulo(cx, cy, rx, ry, n=14, ang0=0):
    return [(cx + rx * math.cos(math.radians(ang0 + 360 * k / n)), cy + ry * math.sin(math.radians(ang0 + 360 * k / n))) for k in range(n)]


def davi(pose="corpo"):
    """Patinho de penugem em pé, de perfil para a direita: cabeça redonda (coroa de penugem marrom com a borda em franja,
    listra ocular escura atrás do olho), bico de pato chato e proporcional, corpo em ovo, perninhas curtas e grossas com os pés
    palmados cinza-escuros, a asinha segurando a prancheta. feliz: cabeça erguida, bico aberto, a outra asa acenando."""
    feliz = pose == "feliz"
    chao = 364
    s = [SOMBRA_CHAO.format(cx=205, cy=chao + 2, rx=90, ry=9)]
    esc = mix(PES_D, SEPIA, .3)
    # perna e pé de lá
    s.append(camada(faixa("M186 330 L184 354", esc, 11) + _pe_palmado(180, chao - 3, 34, esc, dedos=3, abre=12, unha=mix(esc, SEPIA, .5)), 1))
    if feliz:   # a prancheta fica presa pela asa de lá, por trás do corpo
        s.append(_prancheta(226, 258, ang=6))
        s.append(camada(p(suave([(232, 286), (246, 280), (254, 292), (240, 298)]), PENA2), 3))
    # rabinho empinado
    s.append(camada(p(franja(suave([(140, 278), (124, 262), (120, 250), (130, 252), (146, 264), (152, 276)]), 2, 5, 60), PENA), 2))
    corpo = [(128, 300), (134, 268), (156, 246), (192, 236), (232, 240), (262, 258), (274, 290), (264, 322), (230, 340), (186, 343), (148, 330)]
    D = suave(corpo)
    s.append(camada(_pelo(D, 0, 236, 0, 344, base=PENA, amp=1.3, sd=61, cores=[mix(PENA, KRAFT, .25), PENA, mix(PENA, SEPIA, .3)]), 2, extra=' class="tronco"'))
    marcas = (p(franja(suave([(278, 262), (282, 300), (256, 334), (206, 344), (180, 336), (214, 322), (244, 300), (256, 270)]), 1.6, 5, 62), FACE)
              + p(suave([(166, 256), (178, 250), (186, 258), (176, 266)]), FACE) + p(suave([(140, 290), (150, 284), (158, 292), (148, 298)]), FACE))
    s.append(recortado(D, marcas, 2))
    # perna e pé de cá: curtinhos e grossos, membrana entre os três dedos
    s.append(camada(faixa("M216 332 L214 357", PES_D, 12) + _pe_palmado(210, chao, 38, PES_D, dedos=3, abre=13, unha=mix(PES_D, SEPIA, .5)), 2))
    if not feliz:
        s.append(_prancheta(232, 250, ang=-8))
    # asinha curta de filhote: segura a prancheta pela borda (a ponta da asa por cima da prancheta)
    if feliz:
        # asas ABERTAS para os lados (de alegria): a de lá aparece por trás das costas, a de cá aberta para a frente
        s.insert(3, camada(p(franja(suave([(168, 262), (146, 238), (124, 214), (116, 222), (124, 248), (144, 274), (160, 282)]), 1.8, 5, 66), PENA2), 1))
        asa = [(212, 268), (240, 256), (270, 238), (296, 226), (302, 236), (288, 256), (258, 278), (226, 290)]
    else:
        asa = [(186, 270), (210, 258), (238, 264), (258, 280), (262, 294), (248, 298), (222, 292), (196, 286)]
    s.append(camada(p(franja(suave(asa), 1.8, 5, 63), PENA2) + p(suave([(asa[2][0] - 6, asa[2][1] + 4), (asa[2][0] + 4, asa[2][1] + 4), (asa[2][0], asa[2][1] + 12), (asa[2][0] - 8, asa[2][1] + 10)]), FACE, ' opacity=".9"'), 3))
    # cabeça redonda: a base é a face amarelo-palha; o boné de penugem marrom cobre o alto e desce pela nuca
    ang = -10 if feliz else 0
    G = lambda pts: girar(pts, ang, 222, 232)
    cx, cy = 236, 210
    cab = G(_circulo(cx, cy, 36, 34, 16))
    DC = suave(cab)
    # a coroa de penugem desce em franja macia de feltro (sem borda dura de boné) e para bem acima do olho
    bone = G([(cx - 50, cy - 50), (cx + 40, cy - 50), (cx + 36, cy - 26), (cx + 20, cy - 19), (cx + 2, cy - 15), (cx - 16, cy - 6), (cx - 30, cy + 22), (cx - 50, cy + 40)])
    # listra ocular escura e fina que sai de TRÁS do olho para a nuca (o desenho do filhote de Amazonetta) e a mancha
    # (a mancha da bochecha ficou de fora: pequena, lia como boca aberta); fica dentro da cabeça, na mesma folha de feltro
    lst = G([(cx + 4, cy + 3), (cx - 8, cy + 4), (cx - 22, cy + 7), (cx - 36, cy + 9)])
    listra = (f'<path d="M{lst[0][0]:.1f} {lst[0][1]:.1f} Q{lst[1][0]:.1f} {lst[1][1] - 1:.1f} {lst[2][0]:.1f} {lst[2][1]:.1f} T{lst[3][0]:.1f} {lst[3][1]:.1f}" '
              f'stroke="{mix(PENA, SEPIA, .45)}" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
    s.append(camada(p(franja(DC, 1.6, 5, 64), FACE) + recortado_simples(DC, listra + p(franja(suave(bone), 3.2, 3.2, 65), PENA)), 3, extra=' class="cabeca-d"'))
    ox, oy = G([(cx + 15, cy + 1)])[0]
    # olho grande, escuro, com brilho bem visível (lê como olho vivo mesmo a 52 px)
    s.append(fino(olho(round(ox, 1), round(oy, 1), 7.4, cor=mix(SEPIA, "#000000", .35), kb=.42)))
    # bico de pato: chato, largo, ponta arredondada com a unha mais clara, a narina; ~ metade da cabeça
    bx, by = cx + 32, cy + 6
    # bico de pato numa peça só: a testa desce reta para o bico, o dorso do bico um pouco côncavo, a ponta larga e
    # redonda com a unha; a linha da boca separa a mandíbula de baixo (fininha)
    sup = [(bx - 6, by - 9), (bx + 8, by - 6), (bx + 20, by - 5), (bx + 30, by - 4), (bx + 35, by), (bx + 33, by + 5), (bx + 20, by + 5), (bx + 6, by + 6), (bx - 6, by + 7)]
    if feliz:
        inf = [(bx - 4, by + 8), (bx + 10, by + 12), (bx + 24, by + 15), (bx + 22, by + 19), (bx + 8, by + 17), (bx - 4, by + 13)]
        boca = f'<path d="M{bx - 4} {by + 4} L{bx + 26} {by + 6} L{bx + 22} {by + 15} L{bx - 4} {by + 11}Z" fill="{mix("#b0453a", SEPIA, .4)}"/>'
    else:
        inf = [(bx - 4, by + 6), (bx + 12, by + 7), (bx + 30, by + 6), (bx + 26, by + 10), (bx + 8, by + 11), (bx - 4, by + 10)]
        boca = ""
    unha = [(bx + 29, by - 4), (bx + 35, by), (bx + 33, by + 5), (bx + 29, by + 4)]
    cor_b = mix(BICO_D, CINZA, .25)
    bico = (boca + p(suave(inf), mix(cor_b, SEPIA, .2)) + p(suave(sup), cor_b) + p(suave(unha), mix(cor_b, CARTA, .4))
            + f'<path d="M{bx - 4} {by + 6} Q{bx + 14} {by + 7.5} {bx + 32} {by + 5}" stroke="{mix(cor_b, SEPIA, .6)}" stroke-width="1.2" fill="none"/>'
            + f'<ellipse cx="{bx + 8}" cy="{by - 3}" rx="2.4" ry="1.1" fill="#0e141c" opacity=".55"/>')
    s.append(camada(f'<g transform="rotate({ang} 222 232)">{bico}</g>', 3))
    return "".join(s), (90, 116, 280, 262)


# ================================================================ MESTRA IARA (pelicano-pardo)
PARDO = mix(CINZA, KRAFT, .32)
PARDO_ESC = mix(CINZA_ESC, SEPIA, .4)
NUCA = mix(KRAFT_ESC, SEPIA, .55)
BICO_I = mix(CINZA, mix(KRAFT_CLARO, "#d9a090", .4), .5)
BOLSA = mix(mix(CINZA_ESC, "#5d6b4e", .5), SEPIA, .2)   # bolsa gular: pele nua cinza-oliva escura
PERNA_I = mix(CINZA_ESC, "#262a30", .55)   # pernas e pés cinza-escuros (não pretos)


def _pe_pelicano(x, y, k=1.0, cor=PERNA_I):
    """Pé grande totipalmado: os QUATRO dedos (o hálux também, virado para dentro) unidos pela membrana até as unhas,
    visto de lado e um pouco de cima. A membrana é uma folha mais clara com a borda em arcos entre os dedos."""
    return _pe_palmado(x, y, 66 * k, cor, dedos=4, abre=22 * k, membrana=mix(cor, mix(CINZA, CARTA, .4), .62), unha=mix(cor, "#000000", .45))


def _perna_pelicano(x, y, chao, k=1.0, cor=PERNA_I):
    """Perna curta de pelicano: a coxa fica escondida nas penas; o que aparece é a tíbia curta descendo para TRÁS até o
    tornozelo (a 'dobra' que se vê é o tornozelo, que aponta para trás) e o tarso curto e grosso descendo para a frente
    até o pé. Fina perto do corpo, sem joelho de mamífero."""
    tz = (x - 14 * k, y + 34 * k)          # tornozelo, recuado
    pe = (x + 2 * k, chao - 6 * k)         # onde o tarso encontra o pé
    perna = p(_tubo([(x, y, 10 * k), (tz[0], tz[1], 8 * k), (pe[0], pe[1], 7 * k)]), cor)
    junta = f'<ellipse cx="{tz[0]:.1f}" cy="{tz[1]:.1f}" rx="{8.5 * k:.1f}" ry="{7.5 * k:.1f}" fill="{mix(cor, "#000000", .12)}"/>'
    return _pe_pelicano(pe[0] - 8 * k, chao, k, cor) + perna + junta


def _pena(bx, by, tx, ty, larg, cor, borda=None):
    """Uma pena de papel: lâmina comprida da base (bx, by) à ponta (tx, ty), ponta arredondada, com a raque clara."""
    L = math.hypot(tx - bx, ty - by) or 1
    ux, uy = (tx - bx) / L, (ty - by) / L
    nx, ny = -uy, ux
    w = larg / 2
    pts = [(bx + nx * w * .7, by + ny * w * .7), (bx + ux * L * .5 + nx * w, by + uy * L * .5 + ny * w),
           (tx - ux * w * .6 + nx * w * .7, ty - uy * w * .6 + ny * w * .7), (tx, ty),
           (tx - ux * w * .6 - nx * w * .7, ty - uy * w * .6 - ny * w * .7), (bx + ux * L * .5 - nx * w, by + uy * L * .5 - ny * w),
           (bx - nx * w * .7, by - ny * w * .7)]
    raque = f'<path d="M{bx:.1f} {by:.1f} L{tx - ux * 6:.1f} {ty - uy * 6:.1f}" stroke="{borda or mix(cor, CARTA, .35)}" stroke-width="1.1" opacity=".7"/>'
    return p(suave(pts), cor, f' stroke="{mix(cor, SEPIA, .35)}" stroke-width=".9"') + raque


def _asa_iara(G, aberta=False, escura=False, leque=0):
    """Asa dobrada em camadas de papel: as rêmiges primárias (as mais escuras e compridas) por baixo, as secundárias,
    as coberteiras grandes e, por cima, o ombro liso cinza-prateado. Cada fileira é uma folha com a própria sombra."""
    s = []
    ab = -10 if aberta else 0
    prim = mix(SEPIA, MARINHO, .25)
    sec = mix(PARDO_ESC, CINZA_ESC, .3)
    cob = mix(CINZA, PARDO, .35)
    omb = mix(CINZA, CARTA, .25)
    if escura:   # a asa de lá, na sombra do corpo
        prim, sec, cob, omb = (mix(c, SEPIA, .42) for c in (prim, sec, cob, omb))
    # primárias: 4 penas compridas que passam da cauda (leque > 0: a asa aberta, as pontas se separam em leque)
    s.append(camada("".join(_pena(*G([(260 - k * 6, 440 + k * 6 + ab)])[0], *G([(60 + k * 16 + k * leque * .3, 462 + k * (7 + leque) - leque * 2 + ab)])[0], 16, mix(prim, SEPIA, k * .05)) for k in range(5)), 2))
    # secundárias: 6 penas largas em leque
    s.append(camada("".join(_pena(*G([(320 - k * 8, 426 + k * 5 + ab)])[0], *G([(130 + k * 16, 446 + k * (7 + leque * .6) + ab)])[0], 18, mix(sec, prim, (k % 2) * .12)) for k in range(7)), 2))
    # coberteiras grandes: fileira mais curta e mais clara, a borda de cada pena aparece
    s.append(camada("".join(_pena(*G([(340 - k * 8, 410 + k * 4 + ab)])[0], *G([(206 + k * 14, 428 + k * 6 + ab)])[0], 16, mix(cob, sec, .08 + (k % 2) * .14)) for k in range(7)), 3))
    # ombro (coberteiras pequenas): folha lisa cinza-prateada
    om = G([(350, 404), (318, 396), (270, 400), (232, 414), (222, 430), (262, 432), (310, 428), (352, 422)])
    if aberta:
        om = [(x, y - 8) for x, y in om]
    s.append(camada(p(franja(suave(om), 1.6, 8, 74), omb), 3, extra=' class="asa"'))
    return "".join(s)


def iara(pose="corpo"):
    """Em pé de perfil, virada para a direita: corpo pesado, atarracado e quase horizontal, pernas curtas e grossas,
    pescoço grosso dobrado em S, bico longo deitado sobre o peito com a bolsa gular por baixo (corpo); feliz: cabeça
    erguida e pescoço esticado, bico entreaberto mostrando a bolsa gular, olho sorrindo e as duas asas meio abertas."""
    feliz = pose == "feliz"
    chao = 570
    G = lambda pts: mover(girar(pts, -6, 250, 450), 0, 0)
    s = [SOMBRA_CHAO.format(cx=250, cy=chao + 2, rx=170, ry=12)]
    # perna de lá: curta, recuada sob o corpo, mais escura
    s.append(camada(_perna_pelicano(222, 498, chao - 3, .92, mix(PERNA_I, "#000000", .25)), 1))
    # cauda curta escura
    s.append(camada(p(franja(suave(G([(126, 438), (92, 446), (70, 458), (76, 468), (108, 464), (134, 456)])), 2.4, 8, 71), PARDO_ESC), 1))
    # perna de cá: atrás da barriga (a coxa fica escondida nas penas, só o tornozelo e o tarso aparecem)
    s.append(camada(_perna_pelicano(268, 500, chao, 1.0), 2))
    corpo = G([(116, 452), (138, 414), (188, 392), (260, 384), (328, 392), (374, 418), (392, 456), (376, 494), (322, 514), (240, 520), (168, 510), (128, 488)])
    D = suave(corpo)
    s.append(camada(_pelo(D, 0, 384, 0, 520, base=PARDO, amp=2.2, sd=72, cores=[mix(PARDO, CARTA, .15), PARDO, mix(PARDO_ESC, PARDO, .3)]), 2, extra=' class="tronco"'))
    if feliz:
        # asas abertas de alegria, uma de cada lado do corpo: a de lá (mais escura e menor) sai do ombro de lá, por trás das
        # costas, e sobe para trás; a de cá sai do ombro de cá, que aparece redondo por cima do corpo, e abre em leque
        # para trás, quase na horizontal. As duas não saem mais do mesmo ponto nem se empilham.
        s.insert(2, f'<g transform="translate(306 402) rotate(80) scale(.74) translate(-338 -414)">{_asa_iara(G, escura=True, leque=8)}</g>')
        s.append(f'<g transform="translate(330 430) rotate(30) translate(-338 -414)">{_asa_iara(G, aberta=True, leque=9)}</g>')
        omb = mix(CINZA, CARTA, .25)
        ombro = suave([(300, 418), (318, 402), (346, 400), (366, 412), (366, 436), (346, 450), (316, 450), (298, 436)])
        s.append(camada(p(franja(ombro, 1.4, 7, 77), omb) + f'<path d="M306 440 Q330 452 360 438" stroke="{mix(omb, PARDO_ESC, .45)}" stroke-width="1.6" fill="none" opacity=".7"/>', 3, extra=' class="asa"'))
    else:
        s.append(_asa_iara(G))
    # pescoço grosso dobrado em S; a cabeça fica baixa, perto dos ombros
    if feliz:
        pesc = [(318, 410), (334, 366), (330, 318), (326, 270), (342, 240), (376, 236), (392, 262), (384, 310), (392, 362), (380, 414)]
        cx, cy = 362, 244
    else:
        pesc = [(318, 410), (334, 380), (328, 350), (324, 322), (342, 296), (376, 292), (392, 316), (382, 344), (392, 376), (380, 414)]
        cx, cy = 366, 298
    DP = suave(pesc)
    s.append(camada(p(franja(DP, 1.8, 7, 75), NUCA), 2, extra=' class="pescoco"'))
    s.append(recortado(DP, faixa(suave([(cx + 18, cy + 14), (cx + 12, cy + 50), (cx + 20, cy + 96), (cx + 8, cy + 140)], False), CREME, 9)
                       + p(suave([(cx - 10, 380), (cx + 30, 374), (cx + 30, 418), (cx - 10, 418)]), mix(AMARELO, CARTA, .55)), 2))
    # lenço de capitã: triângulo azul-marinho amarrado na base do pescoço, com a borda amarela
    lx, ly = 326, 384
    s.append(camada(p(suave([(lx - 22, ly - 8), (lx + 56, ly - 14), (lx + 64, ly), (lx + 26, ly + 34, 0), (lx - 10, ly + 8)]), MARINHO)
                    + faixa(f"M{lx - 18} {ly - 4} L{lx + 58} {ly - 9}", AMARELO, 3) + f'<circle cx="{lx + 54}" cy="{ly - 4}" r="6" fill="{AZUL_ESC}"/>', 3))
    # cabeça branca, coroa amarelada; bico longo e reto (≈ o pescoço), gancho vermelho, bolsa gular escura por baixo
    g = ['<g class="cabeca">']
    cab = [(cx - 26, cy - 2), (cx - 18, cy - 26), (cx + 4, cy - 34), (cx + 26, cy - 26), (cx + 34, cy - 6), (cx + 26, cy + 14), (cx, cy + 22), (cx - 20, cy + 14)]
    DCb = suave(cab)
    ang = -8 if feliz else 34
    L = 140 if feliz else 150
    bx0, by0 = cx + 24, cy - 2

    def R(dx, dy, extra=0):
        a = math.radians(ang + extra); c, sn = math.cos(a), math.sin(a)
        return (bx0 + dx * c - dy * sn, by0 + dx * sn + dy * c)
    abre = 11 if feliz else 0   # feliz: a mandíbula de baixo (com a bolsa) desce, o bico fica entreaberto
    sup = [R(-8, -12), R(L * .5, -9), R(L - 8, -6), R(L - 2, -1), R(L - 6, 4), R(L * .5, 4), R(-6, 8)]
    gancho = [R(L - 14, -6), R(L + 2, -6), R(L + 6, 2), R(L, 9), R(L - 4, 4), R(L - 12, 4)]
    B = lambda dx, dy: R(dx, dy, abre)
    bolsa = [B(-6, 6), B(L * .45, 4), B(L - 12, 5), B(L * .74, 22 if feliz else 17), B(L * .42, 44 if feliz else 30), B(L * .12, 34 if feliz else 30), B(0, 22)]
    boca_aberta = ""
    if feliz:   # o céu da boca à mostra entre as duas mandíbulas, e a borda clara da mandíbula de baixo
        boca_aberta = (p(suave([R(-2, 4), R(L * .5, 3), R(L - 14, 4), B(L - 14, 5), B(L * .5, 6), B(-2, 8)]), mix(mix("#b0453a", SEPIA, .5), BOLSA, .35))
                       + f'<path d="M{B(-4, 6)[0]:.1f} {B(-4, 6)[1]:.1f} L{B(L - 10, 5)[0]:.1f} {B(L - 10, 5)[1]:.1f}" stroke="{BICO_I}" stroke-width="5" stroke-linecap="round"/>')
    rugas = "".join(f'<path d="M{B(L * a, 7)[0]:.1f} {B(L * a, 7)[1]:.1f} Q{B(L * (a - .04), 18)[0]:.1f} {B(L * (a - .04), 18)[1]:.1f} {B(L * (a - .1), 26 - a * 14)[0]:.1f} {B(L * (a - .1), 26 - a * 14)[1]:.1f}" '
                    f'stroke="{mix(BOLSA, CARTA, .35)}" stroke-width="1.3" fill="none" opacity=".7"/>' for a in (.25, .42, .58))
    g.append(camada(boca_aberta + p(suave(bolsa), BOLSA) + rugas
                    + f'<path d="{suave(bolsa[2:6], False)}" fill="none" stroke="{mix(BOLSA, CARTA, .45)}" stroke-width="2" opacity=".8"/>', 2))
    g.append(camada(p(franja(DCb, 1.4, 6, 76), CREME)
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
