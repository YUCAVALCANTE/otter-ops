"""Leva os SVGs do material ao disco: escreve um HTML por peça, chama o Chromium (render.js) e salva em webp/png/jpg."""
import json
import re
import subprocess
from pathlib import Path
from PIL import Image

import material as M

AQUI = Path(__file__).resolve().parent
TMP = Path("/tmp/otr-arte")


def renderizar(pecas, super_=1.5):
    """pecas: lista de dicts {svg (conteúdo sem <svg>), vb (x,y,w,h), w, h (saída), saida, transparente, fundo, q}.
    Pinta em super_ vezes o tamanho e reduz: o corte fica nítido e o grão fino."""
    TMP.mkdir(parents=True, exist_ok=True)
    tarefas = []
    for i, pc in enumerate(pecas):
        W = int(round(pc["w"] * super_)); H = int(round(pc["h"] * super_))
        s = M.svg(pc["svg"], W, H, vb=pc.get("vb") or (0, 0, pc["w"], pc["h"]), seed=pc.get("seed", 1))
        nome = re.sub(r"[^a-z0-9-]", "_", Path(pc["saida"]).stem.lower()) + f"-{i}"
        h = TMP / f"{nome}.html"
        h.write_text(M.html(s, pc.get("fundo", "transparent")))
        tarefas.append({"html": str(h), "png": str(TMP / f"{nome}.png"), "w": W, "h": H,
                        "transparente": pc.get("transparente", True)})
    lista = TMP / "tarefas.json"
    lista.write_text(json.dumps(tarefas))
    subprocess.run(["node", str(AQUI / "render.js"), str(lista)], check=True, cwd=str(AQUI))
    for pc, t in zip(pecas, tarefas):
        im = Image.open(t["png"])
        im = im.resize((pc["w"], pc["h"]), Image.LANCZOS)
        out = Path(pc["saida"]); out.parent.mkdir(parents=True, exist_ok=True)
        ext = out.suffix.lower()
        if ext == ".webp":
            im.save(out, "WEBP", quality=pc.get("q", 86), method=6)
        elif ext in (".jpg", ".jpeg"):
            im.convert("RGB").save(out, "JPEG", quality=pc.get("q", 88), optimize=True, progressive=True)
        else:
            im.save(out, "PNG", optimize=True)
    return [p["saida"] for p in pecas]
