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

# telas comuns de cada bicho: as poses do mesmo bicho ficam empilhadas no jogo e dividem a mesma moldura, com os pés
# na mesma linha e a MESMA escala (o CSS só troca a opacidade). (viewbox do desenho, largura de saída)
TELAS = {
    "otter": ((0, 52, 700, 356), 560),
    "davi": ((90, 116, 280, 262), 300),
    "iara": ((30, 196, 520, 380), 420),
}
POSES = {"otter": ("corpo", "aponta", "feliz", "pensa", "preocupa"), "davi": ("corpo", "feliz"), "iara": ("corpo", "feliz")}


def pecas_bichos():
    pcs = []
    for nome, ps in POSES.items():
        vb, w = TELAS[nome]
        h = round(w * vb[3] / vb[2])
        for pz in ps:
            pcs.append({"svg": getattr(bichos, nome)(pz)[0], "vb": vb, "w": w, "h": h, "saida": str(IMG / f"{nome}-{pz}.webp"), "q": 88})
    # piscar: a pose de corpo com o olho fechado, empilhada por cima e mostrada num instante
    vb, w = TELAS["otter"]
    bichos.OLHO_FECHADO = True
    pcs.append({"svg": bichos.otter("corpo")[0], "vb": vb, "w": w, "h": round(w * vb[3] / vb[2]), "saida": str(IMG / "otter-pisca.webp"), "q": 88})
    bichos.OLHO_FECHADO = False
    s, vb = bichos.otter_cabeca()
    pcs.append({"svg": s, "vb": vb, "w": 310, "h": round(310 * vb[3] / vb[2]), "saida": str(IMG / "otter-cabeca.webp")})
    return pcs


def retrato(nome, olhos="normal"):
    """Medalhão redondo de papel azul-claro recortado, com o bicho de perfil dentro e a borda de papelão.
    olhos: a reação da Otter (feliz, preocupado) para o medalhão do celular."""
    alvo = {"otter": (bichos.otter_cabeca(olhos), (436, 36, 270, 270)),
            "davi": (bichos.davi("corpo"), (160, 110, 200, 200)),
            "iara": (bichos.iara("corpo"), (270, 190, 260, 260))}[nome]
    (s, _), (x, y, w, h) = alvo
    cx, cy, r = x + w / 2, y + h / 2, w / 2 - 6
    fundo = M.mix(M.AZUL_CLARO, M.CARTA, .35)
    k = w / 230
    # a reação fica legível mesmo no medalhão pequeno do celular: brilhos amarelos de alegria, risquinhos de tensão na preocupação
    extra = ""
    if olhos == "feliz":
        estrela = lambda x, y, t: M.camada(f'<path d="M{x} {y - t} L{x + t * .3} {y - t * .3} L{x + t} {y} L{x + t * .3} {y + t * .3} L{x} {y + t} L{x - t * .3} {y + t * .3} L{x - t} {y} L{x - t * .3} {y - t * .3}Z" fill="{M.AMARELO}"/>', 3)
        extra = estrela(634, 96, 15) + estrela(664, 116, 10) + estrela(598, 78, 8)
    elif olhos == "preocupado":
        # três risquinhos de tensão acima da testa (preocupada); nada de gota azul, que lia como lágrima
        extra = M.camada("".join(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{M.MARINHO}" stroke-width="7" stroke-linecap="round"/>'
                                 for x0, y0, x1, y1 in ((520, 92, 512, 70), (548, 84, 548, 60), (576, 92, 586, 70))), 3)
    return (f'<clipPath id="rc"><circle cx="{cx}" cy="{cy}" r="{r - 3 * k}"/></clipPath>'
            + M.camada(f'<circle cx="{cx}" cy="{cy}" r="{r + 4 * k}" fill="{M.KRAFT}"/>', 2, "kra")
            + M.camada(f'<circle cx="{cx}" cy="{cy}" r="{r - 2 * k}" fill="{fundo}"/>', 1)
            + f'<g clip-path="url(#rc)">{s}{extra}</g>'), (x, y, w, h)


def pecas_retratos():
    pcs = []
    for nome in ("otter", "davi", "iara"):
        s, vb = retrato(nome)
        pcs.append({"svg": s, "vb": vb, "w": 256, "h": 256, "saida": str(IMG / f"retrato-{nome}.webp"), "seed": 3})
    for olhos, sufixo in (("feliz", "feliz"), ("preocupado", "preocupa")):
        s, vb = retrato("otter", olhos)
        pcs.append({"svg": s, "vb": vb, "w": 256, "h": 256, "saida": str(IMG / f"retrato-otter-{sufixo}.webp"), "seed": 3})
    return pcs


def pecas_cena():
    import cena
    return [{"svg": cena.porto(), "w": 1600, "h": 1000, "saida": str(IMG / "cena-fundo.webp"), "transparente": False, "q": 84},
            {"svg": cena.porto(800, 1000, celular=True), "w": 800, "h": 1000, "saida": str(IMG / "cena-fundo-cel.webp"), "transparente": False, "q": 84}]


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
            {"svg": O.sem_saida("END OF THE PIER"), "w": 1200, "h": 600, "saida": str(IMG / "sem-saida-en.webp"), "transparente": False, "q": 84},
            {"svg": O.certificado_papel(), "w": 1400, "h": 990, "saida": str(IMG / "certificado-papel.webp"), "transparente": False, "q": 84},
            {"svg": O.certificado_papel(990, 1400), "w": 990, "h": 1400, "saida": str(IMG / "certificado-papel-cel.webp"), "transparente": False, "q": 84},
            {"svg": O.assinatura_iara(), "vb": (0, 0, 180, 92), "w": 360, "h": 184, "saida": str(IMG / "assinatura-iara.webp")},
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
           f'<clipPath id="c"><circle cx="100" cy="104" r="78"/></clipPath><g clip-path="url(#c)"><g transform="translate(100 104) scale(.72) translate(-567 -185)">{chapado}</g></g></svg>')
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
