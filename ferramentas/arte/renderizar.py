"""Gera toda a arte do Otter.ops em img/ (diorama de papelão e papel recortado sobre carta náutica, ver material.py).
Uso: python3 ferramentas/arte/renderizar.py [bichos retratos cena mapa lugares mundos icones objetos extras texturas selos marca]
(sem argumento: tudo). Precisa do Playwright com o Chromium (node) e do Pillow."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import material as M
import motor
import bichos

RAIZ = Path(__file__).resolve().parents[2]
IMG = RAIZ / "img"

# telas comuns de cada bicho: as poses do mesmo bicho ficam empilhadas no jogo, então dividem a mesma moldura,
# com os pés na mesma linha (o CSS só troca a opacidade)
TELAS = {
    "otter": ((0, 0, 560, 470), 560),
    "davi": ((0, 0, 320, 300), 300),
    "iara": ((0, 0, 560, 540), 420),
}


def no_quadro(fn_svg, quadro, margem_baixo=8):
    s, vb = fn_svg
    W, H = quadro[2], quadro[3]
    k = min(1.0, (W - 10) / vb[2], (H - margem_baixo - 4) / vb[3])
    return (f'<g transform="translate({W / 2} {H - margem_baixo}) scale({k:.4f}) translate({-vb[0] - vb[2] / 2} {-(vb[1] + vb[3])})">{s}</g>')


def pecas_bichos():
    pcs = []
    poses = {"otter": (bichos.otter, ("corpo", "feliz", "pensa")), "davi": (bichos.davi, ("corpo", "feliz")), "iara": (bichos.iara, ("corpo", "feliz"))}
    for nome, (fn, ps) in poses.items():
        vb, w = TELAS[nome]
        h = round(w * vb[3] / vb[2])
        for pz in ps:
            pcs.append({"svg": no_quadro(fn(pz), vb), "vb": vb, "w": w, "h": h, "saida": str(IMG / f"{nome}-{pz}.webp"), "q": 88})
    # piscar: a pose de corpo com o olho fechado, empilhada por cima e mostrada num instante
    vb, w = TELAS["otter"]
    bichos.OLHO_FECHADO = True
    pcs.append({"svg": no_quadro(bichos.otter("corpo"), vb), "vb": vb, "w": w, "h": round(w * vb[3] / vb[2]), "saida": str(IMG / "otter-pisca.webp"), "q": 88})
    bichos.OLHO_FECHADO = False
    s, vb = bichos.otter_cabeca()
    pcs.append({"svg": s, "vb": vb, "w": 310, "h": round(310 * vb[3] / vb[2]), "saida": str(IMG / "otter-cabeca.webp")})
    return pcs


def retrato(nome):
    """Medalhão redondo de papel azul-claro recortado, com o bicho de perfil dentro e a borda de papelão."""
    alvo = {"otter": (bichos.otter_cabeca(), (440, 120, 230, 230)),
            "davi": (bichos.davi("corpo"), (184, 128, 150, 150)),
            "iara": (bichos.iara("corpo"), (296, 142, 234, 234))}[nome]
    (s, _), (x, y, w, h) = alvo
    cx, cy, r = x + w / 2, y + h / 2, w / 2 - 6
    fundo = M.mix(M.AZUL_CLARO, M.CARTA, .35)
    return (f'<clipPath id="rc"><circle cx="{cx}" cy="{cy}" r="{r - 3}"/></clipPath>'
            + M.camada(f'<circle cx="{cx}" cy="{cy}" r="{r + 4}" fill="{M.KRAFT}"/>', 2, "kra")
            + M.camada(f'<circle cx="{cx}" cy="{cy}" r="{r - 2}" fill="{fundo}"/>', 1)
            + f'<g clip-path="url(#rc)">{s}</g>'), (x, y, w, h)


def pecas_retratos():
    pcs = []
    for nome in ("otter", "davi", "iara"):
        s, vb = retrato(nome)
        pcs.append({"svg": s, "vb": vb, "w": 256, "h": 256, "saida": str(IMG / f"retrato-{nome}.webp"), "seed": 3})
    return pcs


def pecas_cena():
    import cena
    return [{"svg": cena.porto(), "w": 1600, "h": 1000, "saida": str(IMG / "cena-fundo.webp"), "transparente": False, "q": 84},
            {"svg": cena.porto(800, 1400, celular=True), "w": 800, "h": 1400, "saida": str(IMG / "cena-fundo-cel.webp"), "transparente": False, "q": 84}]


def pecas_texturas():
    import interface
    pcs = []
    for nome, (fn, T) in interface.TILES.items():
        pcs.append({"svg": fn(), "w": T, "h": T, "saida": str(IMG / f"{nome}.webp"), "transparente": nome == "grao", "q": 82})
    pcs.append({"svg": interface.ondulado_tile(), "w": 48, "h": 14, "saida": str(IMG / "ondulado.webp"), "q": 90})
    pcs.append({"svg": M.fita(8, 8, 184, 36, 0, seed=5), "w": 200, "h": 52, "saida": str(IMG / "fita.webp"), "q": 88})
    pcs.append({"svg": M.alfinete(24, 22, M.AMARELO, 12, sombra=False), "w": 48, "h": 48, "saida": str(IMG / "alfinete.webp"), "q": 90})
    pcs.append({"svg": M.alfinete(24, 22, M.MARINHO, 12, sombra=False), "w": 48, "h": 48, "saida": str(IMG / "alfinete-azul.webp"), "q": 90})
    return pcs


def pecas_lugares():
    import lugares
    return [{"svg": fn(), "w": lugares.W, "h": lugares.H, "saida": str(IMG / f"lugar-{n:02d}.webp"), "transparente": False, "q": 82, "seed": n}
            for n, fn in lugares.LUGARES.items()]


def pecas_mundos():
    import predios
    return [{"svg": fn(), "vb": predios.VIEWBOX_ICONE, "w": 160, "h": 160, "saida": str(IMG / f"mundo-{n:02d}.webp"), "seed": n}
            for n, fn in predios.PREDIOS.items()]


def pecas_mapa():
    import mapa
    pcs = []
    for nome, fn in (("mapa-porto", mapa.mapa_computador), ("mapa-porto-cel", mapa.mapa_celular)):
        s, vb, _ = fn()
        pcs.append({"svg": s, "vb": vb, "w": vb[2], "h": vb[3], "saida": str(IMG / f"{nome}.webp"), "transparente": False, "q": 82})
    return pcs


def pecas_objetos():
    import objetos as O
    pcs = [{"svg": fn(), "vb": O.VB, "w": 320, "h": 320, "saida": str(IMG / f"obj-{n}.webp"), "seed": i} for i, (n, fn) in enumerate(O.OBJETOS.items())]
    pcs += [{"svg": fn(), "vb": O.VB, "w": 96, "h": 96, "saida": str(IMG / f"ic-{n}.webp")} for n, fn in O.ICONES.items()]
    pcs.append({"svg": O.prateleira(), "w": 1600, "h": 90, "saida": str(IMG / "prateleira.webp")})
    pcs.append({"svg": O.caderneta(), "w": 560, "h": 360, "saida": str(IMG / "caderneta.webp")})
    pcs.append({"svg": O.selo_dia(), "vb": (-40, -40, 80, 80), "w": 64, "h": 64, "saida": str(IMG / "selo-dia.webp")})
    return pcs


def pecas_extras():
    import objetos as O
    return [{"svg": O.sem_saida(), "w": 1200, "h": 600, "saida": str(IMG / "sem-saida.webp"), "transparente": False, "q": 84},
            {"svg": O.certificado_papel(), "w": 1400, "h": 990, "saida": str(IMG / "certificado-papel.webp"), "transparente": False, "q": 84},
            {"svg": O.selo_cera(), "vb": (0, 0, 200, 200), "w": 240, "h": 240, "saida": str(IMG / "selo-cera.webp")},
            {"svg": O.caderneta_pagina(), "w": 1200, "h": 800, "saida": str(IMG / "caderneta-pagina.webp"), "q": 86}]


def pecas_marca():
    import objetos as O
    pcs = [{"svg": O.capa(), "w": 1200, "h": 630, "saida": str(IMG / "og.jpg"), "transparente": False, "q": 86},
           {"svg": O.capa(), "w": 1200, "h": 630, "saida": str(IMG / "capa.png"), "transparente": False}]
    for nome, t in (("apple-touch-icon.png", 180), ("icone-192.png", 192), ("icone-512.png", 512), ("favicon-32.png", 32)):
        pcs.append({"svg": O.icone_app(), "vb": (0, 0, 200, 200), "w": t, "h": t, "saida": str(IMG / nome), "transparente": False})
    return pcs


def favicon_svg():
    """favicon.svg sem filtros (leve): o mesmo desenho em formas chapadas."""
    import bichos
    cab, vb = bichos.otter_cabeca()
    import re
    chapado = re.sub(r' filter="url\(#[a-z0-9]+\)"', "", cab)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" rx="36" fill="{M.MARINHO}"/>'
           f'<circle cx="100" cy="104" r="78" fill="{M.mix(M.AZUL_CLARO, M.CARTA, .35)}"/>'
           f'<clipPath id="c"><circle cx="100" cy="104" r="78"/></clipPath><g clip-path="url(#c)"><g transform="translate(-362 -70) scale(.85)">{chapado}</g></g></svg>')
    (IMG / "favicon.svg").write_text(svg)
    print("favicon.svg")


GRUPOS = {"objetos": pecas_objetos, "extras": pecas_extras, "marca": pecas_marca, "mundos": pecas_mundos, "mapa": pecas_mapa, "lugares": pecas_lugares, "bichos": pecas_bichos, "retratos": pecas_retratos, "cena": pecas_cena, "texturas": pecas_texturas}


def principal(nomes):
    pcs = []
    for n in nomes:
        pcs += GRUPOS[n]()
    # texturas pequenas renderizam sem super-amostragem (a emenda das bordas precisa do tamanho exato)
    tex = [p for p in pcs if Path(p["saida"]).stem in ("fita", "alfinete", "alfinete-azul") or Path(p["saida"]).stem in ("carta-tile", "papel-creme", "papel-marinho", "papel-amarelo", "papel-azul", "kraft", "grao", "ondulado")]
    resto = [p for p in pcs if p not in tex]
    if tex:
        motor.renderizar(tex, super_=1.0)
    if resto:
        motor.renderizar(resto, super_=1.5)
    for p in pcs:
        print(Path(p["saida"]).name, p["w"], "x", p["h"])


if __name__ == "__main__":
    nomes = sys.argv[1:] or list(GRUPOS) + ["favicon", "selos"]
    principal([n for n in nomes if n in GRUPOS])
    if "favicon" in nomes:
        favicon_svg()
    if "selos" in nomes:
        import subprocess
        subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "gerar_selos.py")], check=True)
