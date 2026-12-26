"""Gera conteudo/jogo.json a partir de ferramentas/ato1.py … ato4.py e projeto_final.py.
Uso: python3 ferramentas/gerar_conteudo.py [--conferir]"""
import json, os, sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from conteudo import ATOS, MUNDOS
RAIZ = AQUI.parent
SITE = json.loads((RAIZ / "conteudo" / "site.json").read_text(encoding="utf-8"))

missoes = []
for n in [int(x) for x in os.environ.get("OTR_ATOS", "1,2,3,4").split(",")]:
    try:
        mod = __import__(f"ato{n}")
    except ModuleNotFoundError:
        continue
    missoes += mod.M
try:
    from projeto_final import PROJETO
except ModuleNotFoundError:
    PROJETO = None

ids = [m["id"] for m in missoes]
assert len(ids) == len(set(ids)), "ids repetidos"
mundos = []
for n, nome, icone, tema in MUNDOS:
    ms = [m["id"] for m in missoes if m["mundo"] == n]
    if not ms:
        continue
    assert len(ms) == 3 or '--rascunho' in sys.argv, (n, ms)
    s = SITE["mundos"][n - 1]
    mundos.append({"numero": n, "nome": nome, "icone": icone, "tema": tema, "ato": int(s["ato"]), "missao": s["missao"], "sabe": s["sabe"], "missoes": ms})
for m in missoes:
    assert m["id"] in [x for mu in mundos for x in mu["missoes"]]
dados = {"versao": 1, "atos": ATOS, "mundos": mundos, "ordem": [x for mu in mundos for x in mu["missoes"]],
         "missoes": {m["id"]: m for m in missoes}}
if PROJETO:
    dados["projeto"] = PROJETO
texto = json.dumps(dados, ensure_ascii=False, separators=(",", ":"))
arq = Path(os.environ["OTR_SAIDA"]) if os.environ.get("OTR_SAIDA") else RAIZ / "conteudo" / "jogo.json"
if "--conferir" in sys.argv:
    if not arq.exists() or arq.read_text(encoding="utf-8") != texto:
        sys.exit("conteudo/jogo.json desatualizado: rode python3 ferramentas/gerar_conteudo.py")
    print(f"conteudo/jogo.json em dia: {len(mundos)} mundos, {len(missoes)} missões.")
else:
    arq.write_text(texto, encoding="utf-8")
    print(f"conteudo/jogo.json gerado: {len(mundos)} mundos, {len(missoes)} missões, {len(texto) // 1024} KB.")
