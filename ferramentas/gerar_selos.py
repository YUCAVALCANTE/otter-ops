"""Otter.ops: gera os carimbos (selos de conquista) em img/selos/<id>.svg, no material da casa.

Cada selo é um carimbo de borracha batido no papel do caderno: borda serrilhada de selo postal, anel duplo,
um desenho só dele no meio (traço de lápis), tinta falhada (ruído que abre falhas), leve tremor, giro próprio e
uma segunda passada em ocre deslocada. Cores só da paleta (azul-marinho, azul e amarelo). Sem palavras: vale em PT e EN.
Uso: python3 ferramentas/gerar_selos.py [--conferir]"""
import math
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DEST = RAIZ / "img" / "selos"
AZUL, TIJOLO, OCRE = "#1e3553", "#375a80", "#efb42f"  # azul-marinho, azul do guache escuro, amarelo (paleta do porto)

# desenho de cada selo, em traço, numa caixa de 64 x 64 centrada em (32, 32)
DESENHOS = {
    # primeiro passo: a pegada da lontra (almofada larga e cinco dedos)
    "primeira": '<ellipse cx="32" cy="40" rx="12" ry="9"/><circle cx="16" cy="27" r="4" class="cheio"/><circle cx="24" cy="19" r="4" class="cheio"/>'
                '<circle cx="32" cy="16" r="4" class="cheio"/><circle cx="40" cy="19" r="4" class="cheio"/><circle cx="48" cy="27" r="4" class="cheio"/>',
    # parte 1, planejar a reforma: o cronograma com as barras
    "ato-1": '<rect x="8" y="10" width="48" height="44" rx="3"/><path d="M14 20 H30 M24 30 H42 M34 40 H50"/>',
    # parte 2, executar: o guindaste com a carga
    "ato-2": '<path d="M18 56 L26 14 L34 56 M14 14 H54 M22 34 H30"/><path d="M48 14 V30"/><rect x="42" y="30" width="12" height="9"/>',
    # parte 3, processo: o fluxo com o losango de decisão
    "ato-3": '<circle cx="10" cy="32" r="5"/><rect x="18" y="25" width="14" height="14" rx="2"/><path d="M15 32 H18 M32 32 H37"/><path d="M37 32 L45 24 L53 32 L45 40Z"/><path d="M45 40 V52 H56"/>',
    # parte 4, entregar: o mostrador do painel com o ponteiro alto
    "ato-4": '<path d="M8 44 A24 24 0 0 1 56 44"/><path d="M32 44 L46 26"/><circle cx="32" cy="44" r="3.5" class="cheio"/><path d="M14 52 H50"/>',
    # situação nova sem ajuda: a seta saindo do cais
    "transferir": '<path d="M8 40 H34 M12 40 V52 M28 40 V52"/><path d="M34 34 Q50 34 52 18"/><path d="M46 22 L52 16 L58 23"/>',
    # certeza calibrada: o mostrador com o ponteiro no meio
    "calibrado": '<path d="M10 42 A22 22 0 0 1 54 42"/><path d="M32 42 L41 25"/><circle cx="32" cy="42" r="3.5" class="cheio"/>'
                 '<path d="M14 33 l4 2 M22 24 l3 4 M32 20 v5 M42 24 l-3 4 M50 33 l-4 2"/>',
    # revisão em dia: o relógio de maré com a seta de volta
    "revisao": '<circle cx="32" cy="34" r="18"/><path d="M32 24 V34 L40 39"/><path d="M14 22 L14 12 M14 22 L24 22"/><path d="M18 42 Q25 38 32 42 T46 42"/>',
    # três dias seguidos: o calendário com três marcas
    "sequencia": '<rect x="10" y="14" width="44" height="38" rx="3"/><path d="M10 24 H54 M20 9 V18 M44 9 V18"/>'
                 '<path d="M17 38 l4 5 l6 -9 M29 38 l4 5 l6 -9 M41 38 l4 5 l6 -9"/>',
    # o atendimento do porto, antes e depois: a âncora
    "projeto": '<circle cx="32" cy="12" r="5"/><path d="M32 17 V54 M20 26 H44 M12 40 Q14 54 32 54 Q50 54 52 40"/>',
}
TINTA = {"primeira": AZUL, "ato-1": TIJOLO, "ato-2": AZUL, "ato-3": TIJOLO, "ato-4": AZUL,
         "transferir": TIJOLO, "calibrado": AZUL, "revisao": TIJOLO, "sequencia": AZUL, "projeto": TIJOLO}


def serrilha(cx, cy, r, dentes=36, prof=3.2):
    pts = []
    for i in range(dentes * 2):
        a = math.pi * 2 * i / (dentes * 2)
        rr = r if i % 2 == 0 else r - prof
        pts.append(f"{cx + rr * math.cos(a):.2f} {cy + rr * math.sin(a):.2f}")
    return "M" + " L".join(pts) + "Z"


def carimbo(sid, n):
    tinta = TINTA[sid]
    giro = [-9, 6, -4, 8, -7, 5, -10, 7, -5, 9][n % 10]
    semente = 11 + n * 7
    desenho = DESENHOS[sid]
    corpo = (f'<path d="{serrilha(60, 60, 54)}" fill="none" stroke-width="2.6"/>'
             f'<circle cx="60" cy="60" r="46" fill="none" stroke-width="3.6"/>'
             f'<circle cx="60" cy="60" r="41.5" fill="none" stroke-width="1.6"/>'
             f'<g transform="translate(23.2 23.2) scale(1.15)" fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{desenho}</g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">
<defs>
  <filter id="t{n}" x="-5%" y="-5%" width="110%" height="110%">
    <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="1" seed="{semente}" result="grao"/>
    <feDisplacementMap in="SourceGraphic" in2="grao" scale="1.3" xChannelSelector="R" yChannelSelector="G" result="tremido"/>
    <feTurbulence type="fractalNoise" baseFrequency=".07" numOctaves="2" seed="{semente + 3}" result="manchas"/>
    <feColorMatrix in="manchas" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 2.05" result="falhas"/>
    <feComposite in="tremido" in2="falhas" operator="in" result="falhado"/>
    <feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="1" seed="{semente + 5}" result="fino"/>
    <feColorMatrix in="fino" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.4 1.75" result="poros"/>
    <feComposite in="falhado" in2="poros" operator="in"/>
  </filter>
</defs>
<style>.cheio{{fill:currentColor}}</style>
<g transform="rotate({giro} 60 60)">
  <g color="{OCRE}" stroke="{OCRE}" opacity=".55" transform="translate(2.4 1.8)" filter="url(#t{n})">{corpo}</g>
  <g color="{tinta}" stroke="{tinta}" filter="url(#t{n})">{corpo}</g>
</g>
</svg>
'''


def main():
    conferir = "--conferir" in sys.argv
    DEST.mkdir(parents=True, exist_ok=True)
    diferentes = []
    for n, sid in enumerate(DESENHOS):
        alvo = DEST / f"{sid}.svg"
        novo = carimbo(sid, n)
        if conferir:
            if not alvo.exists() or alvo.read_text() != novo:
                diferentes.append(alvo.name)
        else:
            alvo.write_text(novo)
    if conferir:
        if diferentes:
            sys.exit(f"img/selos desatualizado: {', '.join(diferentes)} (rode python3 ferramentas/gerar_selos.py)")
        print("img/selos em dia.")
    else:
        print(f"{len(DESENHOS)} carimbos em img/selos/.")


if __name__ == "__main__":
    main()
