"""Texturas da interface (as telas de dentro usam o mesmo material da arte):
- carta-tile: a carta náutica que forra o fundo de todas as telas (grade, sondagens, isóbatas), emenda nas bordas;
- papel-creme / papel-marinho / papel-amarelo / kraft: folhas com fibra, emendam nas bordas (stitchTiles);
- ondulado: a borda do papelão cortado (ondinhas), para a espessura dos botões e das bases;
- grao: só o grão do papel, transparente, para pôr por cima de qualquer cor.
"""
import random
from material import (MARINHO, AZUL, AMARELO, KRAFT, CARTA, SEPIA, CREME, KRAFT_ESC, AZUL_CLARO, mix, borda_papelao)


def _tex(cor, T, freq="0.9 0.22", contraste=.28, nerv=False, seed=1, grao_so=False):
    nervuras = ""
    if nerv:
        nervuras = (f'<feTurbulence type="fractalNoise" baseFrequency="{8 / T:.4f} {1 / T:.4f}" numOctaves="1" seed="{seed + 5}" stitchTiles="stitch" result="nv"/>'
                    '<feComposite in="n" in2="nv" operator="arithmetic" k2="0.5" k3="0.5" result="n"/>')
    if grao_so:
        return (f'<filter id="t" x="0" y="0" width="100%" height="100%">'
                f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="3" seed="{seed}" stitchTiles="stitch" result="n"/>'
                f'<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.23  0 0 0 0 0.16  0 0 0 0 0.12  -0.9 0 0 0 0.5"/></filter>'
                f'<rect width="{T}" height="{T}" fill="#000" filter="url(#t)"/>')
    k = contraste
    return (f'<filter id="t" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="3" seed="{seed}" stitchTiles="stitch" result="n"/>'
            f'<feTurbulence type="fractalNoise" baseFrequency="{4 / T:.4f}" numOctaves="2" seed="{seed + 2}" stitchTiles="stitch" result="m"/>'
            '<feComposite in="n" in2="m" operator="arithmetic" k2="0.65" k3="0.35" result="n"/>' + nervuras +
            f'<feColorMatrix in="n" type="matrix" values="{k} 0 0 0 {1 - k * .62:.3f}  {k} 0 0 0 {1 - k * .62:.3f}  {k} 0 0 0 {1 - k * .62:.3f}  0 0 0 0 1" result="g"/>'
            '<feBlend in="SourceGraphic" in2="g" mode="multiply"/></filter>'
            f'<rect width="{T}" height="{T}" fill="{cor}" filter="url(#t)"/>')


def carta_tile(T=640, seed=4):
    """Carta náutica que emenda: grade alinhada às bordas, sondagens longe das bordas, isóbata que entra e sai na mesma altura."""
    r = random.Random(seed)
    s = [_tex(CARTA, T, contraste=.16, seed=seed)]
    g = [f'<g stroke="{MARINHO}" fill="none" opacity=".26">']
    for x in range(0, T + 1, 160):
        g.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{T}" stroke-width="1"/>')
    for y in range(0, T + 1, 160):
        g.append(f'<line x1="0" y1="{y}" x2="{T}" y2="{y}" stroke-width="1"/>')
    # marcas de minuto nas linhas
    for x in range(0, T, 160):
        for k in range(1, 8):
            g.append(f'<line x1="{x + k * 20}" y1="{160 * 2 - 4}" x2="{x + k * 20}" y2="{160 * 2 + 4}" stroke-width=".8"/>')
    g.append("</g>")
    s += g
    for y0, amp, sd in ((110, 34, 1), (430, 26, 2)):
        d = f"M0 {y0}"
        pts = [(T * i / 4, y0 + (r.uniform(-amp, amp) if 0 < i < 4 else 0)) for i in range(5)]
        for i in range(1, 5):
            d += f" Q{(pts[i - 1][0] + pts[i][0]) / 2:.0f} {pts[i - 1][1] + r.uniform(-amp, amp) * (0 if i in (1, 4) else 1):.0f} {pts[i][0]:.0f} {pts[i][1]:.0f}"
        s.append(f'<path d="{d}" stroke="{AZUL}" stroke-width="1.1" fill="none" stroke-dasharray="2 5" opacity=".55"/>')
    t = [f'<g font-family="Fraunces" font-style="italic" font-weight="600" fill="{MARINHO}" opacity=".36">']
    for _ in range(0):  # sem sondagens no papel de fundo: os números passavam por baixo dos textos
        n = r.choice(["3", "4", "5", "6", "7", "8", "9", "11", "12", "14", "16", "18"])
        t.append(f'<text x="{r.uniform(30, T - 50):.0f}" y="{r.uniform(40, T - 30):.0f}" font-size="{r.uniform(12, 15):.0f}">{n}</text>')
    t.append("</g>")
    s += t
    return "".join(s)


def ondulado_tile(w=48, h=14, cor=KRAFT):
    return borda_papelao(0, 0, w, h, passo=12, cor=cor, seed=2)


TILES = {
    "carta-tile": (carta_tile, 640),
    "papel-creme": (lambda: _tex(CREME, 320, contraste=.2, seed=11), 320),
    "papel-marinho": (lambda: _tex(MARINHO, 320, contraste=.42, seed=12), 320),
    "papel-amarelo": (lambda: _tex(AMARELO, 320, contraste=.25, seed=13), 320),
    "papel-azul": (lambda: _tex(AZUL, 320, contraste=.3, seed=15), 320),
    "kraft": (lambda: _tex(KRAFT, 320, contraste=.32, nerv=True, seed=14), 320),
    "grao": (lambda: _tex("#000", 256, freq="0.85 0.3", grao_so=True, seed=21), 256),
}
