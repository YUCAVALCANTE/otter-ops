"""Otter.ops: gera os carimbos (selos de conquista) em img/selos/<id>.svg, no material da casa.

Cada selo é um carimbo de borracha batido no papel do caderno: borda serrilhada de selo postal, anel duplo,
um desenho só dele no meio (traço de lápis), tinta falhada (ruído que abre falhas), leve tremor, giro próprio e
uma segunda passada em ocre deslocada. Cores só da paleta (terracota, sálvia, ocre). Sem palavras: vale em PT e EN.
Uso: python3 ferramentas/gerar_selos.py [--conferir]"""
import math
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DEST = RAIZ / "img" / "selos"
AZUL, TIJOLO, OCRE = "#3f6b4c", "#a6492a", "#e2a84b"  # sálvia escura, terracota escura, ocre

# desenho de cada selo, em traço, numa caixa de 64 x 64 centrada em (32, 32)
DESENHOS = {
    # primeiro passo: a pegada da capivara
    "primeira": '<ellipse cx="32" cy="40" rx="11" ry="9"/><circle cx="19" cy="25" r="4.5" class="cheio"/><circle cx="28" cy="19" r="4.5" class="cheio"/>'
                '<circle cx="38" cy="19" r="4.5" class="cheio"/><circle cx="46" cy="26" r="4.5" class="cheio"/>',
    # parte 1, descobrir: o monitor ligado
    "ato-1": '<rect x="10" y="12" width="44" height="30" rx="3"/><path d="M26 50 H38 M32 42 V50"/><path d="M18 22 H34 M18 29 H42"/>',
    # parte 2, praticar: o envelope com o clipe do anexo
    "ato-2": '<rect x="9" y="18" width="40" height="28" rx="2"/><path d="M9 20 L29 34 L49 20"/><path d="M50 10 V34 Q50 40 45 40 Q40 40 40 34 V16"/>',
    # parte 3, investigar: a lupa sobre a mensagem
    "ato-3": '<rect x="8" y="12" width="32" height="22" rx="3"/><path d="M14 20 H32 M14 26 H26"/><circle cx="40" cy="40" r="10"/><path d="M47 47 L56 56"/>',
    # parte 4, entregar: o cadeado fechado com o visto
    "ato-4": '<rect x="14" y="28" width="36" height="26" rx="4"/><path d="M21 28 V20 Q21 9 32 9 Q43 9 43 20 V28"/><path d="M24 41 L30 47 L41 35"/>',
    # situação nova sem ajuda: a seta saindo da casa
    "transferir": '<path d="M10 30 L24 18 L38 30 V50 H10Z"/><path d="M20 50 V38 H28 V50"/><path d="M34 40 Q48 40 50 24"/><path d="M44 28 L50 22 L56 29"/>',
    # certeza calibrada: o mostrador com o ponteiro no meio
    "calibrado": '<path d="M10 42 A22 22 0 0 1 54 42"/><path d="M32 42 L41 25"/><circle cx="32" cy="42" r="3.5" class="cheio"/>'
                 '<path d="M14 33 l4 2 M22 24 l3 4 M32 20 v5 M42 24 l-3 4 M50 33 l-4 2"/>',
    # revisão em dia: o relógio de parede com a seta de volta
    "revisao": '<circle cx="32" cy="34" r="18"/><path d="M32 24 V34 L40 39"/><path d="M14 22 L14 12 M14 22 L24 22"/>',
    # três dias seguidos: o calendário com três marcas
    "sequencia": '<rect x="10" y="14" width="44" height="38" rx="3"/><path d="M10 24 H54 M20 9 V18 M44 9 V18"/>'
                 '<path d="M17 38 l4 5 l6 -9 M29 38 l4 5 l6 -9 M41 38 l4 5 l6 -9"/>',
    # dia digital completo: a tangerina da Capybara
    "projeto": '<circle cx="32" cy="36" r="17"/><path d="M32 19 Q30 12 26 10"/><path d="M33 18 Q42 10 50 15 Q44 22 33 19Z" class="cheio"/>'
               '<path d="M25 33 Q27 29 31 29"/>',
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
