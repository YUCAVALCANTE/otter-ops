"""Desenho estático (SVG) de uma rede de atividades para as aulas: o diagrama de rede (atividade no nó) e o
mini-Gantt com o prazo, no papel do laboratório (fichas creme, setas de barbante, caminho crítico em ferrugem).

Serve para qualquer caso com rede: recebe as tarefas ({id, nome, dur}), as dependências término-início
({de, para, def}) e o prazo, faz a ida e a volta do método do caminho crítico e devolve o HTML da figura.
Cada figura tem duas versões (deitada no computador, em pé no celular), um rótulo para leitor de tela e a
tabela com os mesmos números, para quem prefere ler.

    from rede_aula import cpm, figura_rede, figura_gantt
"""
import html


def e(s):
    return html.escape(str(s), quote=True)


def cpm(tarefas, deps):
    """Ida e volta. Só término-início (com defasagem). Devolve {id: {ic, fc, it, ft, folga}} e o fim do projeto."""
    ids = [t["id"] for t in tarefas]
    dur = {t["id"]: t["dur"] for t in tarefas}
    pred = {i: [] for i in ids}
    suc = {i: [] for i in ids}
    for d in deps:
        assert d.get("tipo", "TI") == "TI", "o desenho da aula só trata término-início"
        pred[d["para"]].append((d["de"], d.get("def", 0)))
        suc[d["de"]].append((d["para"], d.get("def", 0)))
    ordem, vistos = [], set()

    def visita(i):
        if i in vistos:
            return
        for p, _ in pred[i]:
            visita(p)
        vistos.add(i)
        ordem.append(i)
    for i in ids:
        visita(i)
    r = {i: {} for i in ids}
    for i in ordem:
        r[i]["ic"] = max([r[p]["fc"] + df for p, df in pred[i]] or [0])
        r[i]["fc"] = r[i]["ic"] + dur[i]
    fim = max(r[i]["fc"] for i in ids)
    for i in reversed(ordem):
        r[i]["ft"] = min([r[s]["it"] - df for s, df in suc[i]] or [fim])
        r[i]["it"] = r[i]["ft"] - dur[i]
        r[i]["folga"] = r[i]["it"] - r[i]["ic"]
    return r, fim, pred, suc


def _quebra(txt, n1, n2):
    """Quebra o nome em linhas: a primeira (ao lado da letra da tarefa) com até n1 caracteres, as outras com até n2.
    Se a primeira palavra não cabe ao lado da letra, o nome começa na linha de baixo (a primeira fica vazia)."""
    linhas, atual = [], ""
    for p in str(txt).split():
        lim = n1 if not linhas else n2
        if len(f"{atual} {p}".strip()) > lim:
            linhas.append(atual)
            atual = p
        else:
            atual = f"{atual} {p}".strip()
    if atual:
        linhas.append(atual)
    return linhas


def _niveis(ids, pred):
    nv = {}

    def n(i):
        if i not in nv:
            nv[i] = 1 + max([n(p) for p, _ in pred[i]] or [-1])
        return nv[i]
    for i in ids:
        n(i)
    return nv


def _faixas(ids, r, nv, suc):
    """Faixa de cada ficha: o caminho crítico na faixa 0; as outras na primeira faixa livre do nível dela até a
    coluna antes do sucessor mais distante (o barbante corre pela faixa da ficha de origem)."""
    ocup = {}
    fx = {}
    ultimo = max(nv.values())
    for i in sorted(ids, key=lambda i: (r[i]["folga"] != 0, nv[i])):
        ate = max([nv[s] - 1 for s, _ in suc[i]] or [ultimo])
        ate = max(ate, nv[i])
        k = 0 if r[i]["folga"] == 0 else 1
        while any(ocup.get((k, c)) for c in range(nv[i], ate + 1)):
            k += 1
        for c in range(nv[i], ate + 1):
            ocup[(k, c)] = i
        fx[i] = k
    return fx


def svg_rede(tarefas, deps, pref, deitada=True, rotulo=""):
    r, fim, pred, suc = cpm(tarefas, deps)
    ids = [t["id"] for t in tarefas]
    nome = {t["id"]: t["nome"] for t in tarefas}
    nv = _niveis(ids, pred)
    fx = _faixas(ids, r, nv, suc)
    ncol, nfx = max(nv.values()) + 1, max(fx.values()) + 1
    if deitada:
        W_, H_, GAP, GF, M = 114, 92, 26, 16, 10
    else:
        W_, H_, GAP, GF, M = 100, 104, 30, 7, 3
    pos = {}
    for i in ids:
        if deitada:
            pos[i] = (M + nv[i] * (W_ + GAP), M + 8 + fx[i] * (H_ + GF))
        else:
            pos[i] = (M + fx[i] * (W_ + GF), M + 8 + nv[i] * (H_ + GAP))
    if deitada:
        LW, LH = 2 * M + ncol * (W_ + GAP) - GAP, 2 * M + 8 + nfx * (H_ + GF) - GF
    else:
        LW, LH = 2 * M + nfx * (W_ + GF) - GF, 2 * M + 8 + ncol * (H_ + GAP) - GAP
    s = [f'<svg class="rd-svg" viewBox="0 0 {LW} {LH}" width="{LW}" height="{LH}" role="img" aria-label="{e(rotulo)}" focusable="false">',
         f'<defs><marker id="{pref}-p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         f'<path class="rd-ponta" d="M0 1 L10 5 L0 9 Z"/></marker>'
         f'<marker id="{pref}-pc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         f'<path class="rd-ponta critica" d="M0 1 L10 5 L0 9 Z"/></marker></defs>']
    # os barbantes primeiro (por baixo das fichas)
    fios = []
    for d in deps:
        a, b = d["de"], d["para"]
        crit = r[a]["folga"] == 0 and r[b]["folga"] == 0 and r[a]["fc"] + d.get("def", 0) == r[b]["ic"]
        ax, ay = pos[a]
        bx, by = pos[b]
        if deitada:
            x1, y1 = ax + W_, ay + H_ / 2
            x2, y2 = bx - 2, by + H_ / 2
            xg = x2 - GAP + 4
            dd = f"M{x1:.0f} {y1:.0f} L{xg:.0f} {y1:.0f}" if xg > x1 else f"M{x1:.0f} {y1:.0f}"
            xs = max(x1, xg)
            dd += f" C{xs + GAP * .55:.0f} {y1:.0f} {x2 - GAP * .55:.0f} {y2:.0f} {x2:.0f} {y2:.0f}"
        else:
            x1, y1 = ax + W_ / 2, ay + H_
            x2, y2 = bx + W_ / 2, by - 2
            yg = y2 - GAP + 4
            dd = f"M{x1:.0f} {y1:.0f} L{x1:.0f} {yg:.0f}" if yg > y1 else f"M{x1:.0f} {y1:.0f}"
            ys = max(y1, yg)
            dd += f" C{x1:.0f} {ys + GAP * .55:.0f} {x2:.0f} {y2 - GAP * .55:.0f} {x2:.0f} {y2:.0f}"
        c = " critica" if crit else ""
        fios.append(f'<path class="rd-fio{c}" d="{dd}" marker-end="url(#{pref}-p{"c" if crit else ""})"/>'
                    f'<path class="rd-fio-fiapo{c}" d="{dd}"/>')
    s += sorted(fios, key=lambda f: "critica" in f)
    c3 = (W_ * .3, W_ * .4, W_ * .3)
    for i in ids:
        x, y = pos[i]
        q = r[i]
        crit = q["folga"] == 0
        cl = " critica" if crit else ""
        g = [f'<g class="rd-no{cl}" transform="translate({x} {y})">',
             f'<rect class="rd-sombra" x="2" y="3" width="{W_}" height="{H_}" rx="2"/>',
             f'<rect class="rd-papel" width="{W_}" height="{H_}" rx="2"/>',
             f'<line class="rd-div" x1="0" y1="22" x2="{W_}" y2="22"/><line class="rd-div" x1="0" y1="{H_ - 22}" x2="{W_}" y2="{H_ - 22}"/>',
             f'<line class="rd-div fino" x1="{c3[0]:.1f}" y1="0" x2="{c3[0]:.1f}" y2="22"/><line class="rd-div fino" x1="{c3[0] + c3[1]:.1f}" y1="0" x2="{c3[0] + c3[1]:.1f}" y2="22"/>',
             f'<line class="rd-div fino" x1="{c3[0]:.1f}" y1="{H_ - 22}" x2="{c3[0]:.1f}" y2="{H_}"/><line class="rd-div fino" x1="{c3[0] + c3[1]:.1f}" y1="{H_ - 22}" x2="{c3[0] + c3[1]:.1f}" y2="{H_}"/>']
        if crit:
            g.append(f'<rect class="rd-folga-zero" x="{c3[0]:.1f}" y="{H_ - 22}" width="{c3[1]:.1f}" height="22"/>')
        mx = (c3[0] / 2, c3[0] + c3[1] / 2, W_ - c3[2] / 2)
        for k, v in enumerate((q["ic"], next(t["dur"] for t in tarefas if t["id"] == i), q["fc"])):
            g.append(f'<text class="rd-num{" dur" if k == 1 else ""}" x="{mx[k]:.1f}" y="16" text-anchor="middle">{v}</text>')
        for k, v in enumerate((q["it"], q["folga"], q["ft"])):
            g.append(f'<text class="rd-num{" folga" if k == 1 else ""}" x="{mx[k]:.1f}" y="{H_ - 6}" text-anchor="middle">{v}</text>')
        linhas = _quebra(nome[i], int((W_ - 30) / 6.1), int((W_ - 10) / 6.1))
        assert 38.5 + (len(linhas) - 1) * 12.5 <= H_ - 26, f"nome longo demais para a ficha: {nome[i]}"
        g.append(f'<rect class="rd-id" x="5" y="27" width="17" height="15" rx="1"/><text class="rd-id-t" x="13.5" y="38.5" text-anchor="middle">{e(i)}</text>')
        for k, ln in enumerate(linhas):
            if ln:
                g.append(f'<text class="rd-nome" x="{26 if k == 0 else 6}" y="{38.5 + k * 12.5:.1f}">{e(ln)}</text>')
        g.append("</g>")
        s += g
    s.append("</svg>")
    return "".join(s)


def svg_chave():
    """A ficha de legenda: o que cada casa quer dizer."""
    return ('<svg class="rd-chave" viewBox="0 0 300 104" width="300" height="104" aria-hidden="true" focusable="false">'
            '<g transform="translate(98 6)"><rect class="rd-sombra" x="2" y="3" width="104" height="92" rx="2"/><rect class="rd-papel" width="104" height="92" rx="2"/>'
            '<line class="rd-div" x1="0" y1="22" x2="104" y2="22"/><line class="rd-div" x1="0" y1="70" x2="104" y2="70"/>'
            '<line class="rd-div fino" x1="31.2" y1="0" x2="31.2" y2="22"/><line class="rd-div fino" x1="72.8" y1="0" x2="72.8" y2="22"/>'
            '<line class="rd-div fino" x1="31.2" y1="70" x2="31.2" y2="92"/><line class="rd-div fino" x1="72.8" y1="70" x2="72.8" y2="92"/>'
            '<text class="rd-num" x="15.6" y="16" text-anchor="middle">IC</text><text class="rd-num dur" x="52" y="16" text-anchor="middle">D</text><text class="rd-num" x="88.4" y="16" text-anchor="middle">FC</text>'
            '<text class="rd-nome" x="52" y="50" text-anchor="middle">tarefa</text>'
            '<text class="rd-num" x="15.6" y="86" text-anchor="middle">IT</text><text class="rd-num folga" x="52" y="86" text-anchor="middle">folga</text><text class="rd-num" x="88.4" y="86" text-anchor="middle">FT</text></g>'
            '<text class="rd-leg" x="92" y="12" text-anchor="end">início cedo</text><text class="rd-leg" x="92" y="26" text-anchor="end">duração (D)</text>'
            '<text class="rd-leg" x="208" y="12">fim cedo</text>'
            '<text class="rd-leg" x="92" y="84" text-anchor="end">início tarde</text><text class="rd-leg" x="92" y="98" text-anchor="end">folga total</text>'
            '<text class="rd-leg" x="208" y="84">fim tarde</text></svg>')


def svg_gantt(tarefas, deps, prazo, pref, largura=700, so_id=False, rotulo=""):
    r, fim, _, _ = cpm(tarefas, deps)
    ids = [t["id"] for t in tarefas]
    nome = {t["id"]: t["nome"] for t in tarefas}
    ate = max(fim, prazo)
    passo = 10 if ate > 30 else 5
    topo_esc = ((ate + passo - 1) // passo) * passo + (passo if ate % passo == 0 else 0)
    LBL = 112 if so_id else 196
    X0, X1 = LBL + 6, largura - 14
    esc = (X1 - X0) / topo_esc
    LIN, T = 26, 30
    H = T + len(ids) * LIN + (50 if fim != prazo else 34)
    X = lambda d: X0 + d * esc
    s = [f'<svg class="rd-svg rd-gantt" viewBox="0 0 {largura} {H}" width="{largura}" height="{H}" role="img" aria-label="{e(rotulo)}" focusable="false">',
         f'<defs><pattern id="{pref}-lst" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect class="rd-lista" width="4" height="8"/></pattern></defs>']
    # régua dos dias
    for d in range(0, topo_esc + 1, passo):
        s.append(f'<line class="rd-grade" x1="{X(d):.1f}" y1="{T - 6}" x2="{X(d):.1f}" y2="{T + len(ids) * LIN}"/>'
                 f'<text class="rd-eixo" x="{X(d):.1f}" y="{T - 10}" text-anchor="middle">{d}</text>')
    if fim > prazo:
        s.append(f'<rect class="rd-estouro" fill="url(#{pref}-lst)" x="{X(prazo):.1f}" y="{T - 6}" width="{X(fim) - X(prazo):.1f}" height="{len(ids) * LIN + 6}"/>')
    for k, i in enumerate(ids):
        q = r[i]
        y = T + k * LIN
        crit = q["folga"] == 0
        if so_id:  # celular: a letra e a primeira palavra do nome
            s.append(f'<rect class="rd-id" x="4" y="{y + 5}" width="20" height="16" rx="1"/><text class="rd-id-t" x="14" y="{y + 17}" text-anchor="middle">{e(i)}</text>'
                     f'<text class="rd-nome" x="30" y="{y + 17}">{e(str(nome[i]).split()[0])}</text>')
        else:
            s.append(f'<rect class="rd-id" x="4" y="{y + 5}" width="20" height="16" rx="1"/><text class="rd-id-t" x="14" y="{y + 17}" text-anchor="middle">{e(i)}</text>'
                     f'<text class="rd-nome" x="30" y="{y + 17}">{e(nome[i])}</text>')
        if q["folga"]:
            s.append(f'<rect class="rd-folga-barra" x="{X(q["fc"]):.1f}" y="{y + 10}" width="{X(q["ft"]) - X(q["fc"]):.1f}" height="6"/>')
        s.append(f'<rect class="rd-barra{" critica" if crit else ""}" x="{X(q["ic"]):.1f}" y="{y + 5}" width="{max(X(q["fc"]) - X(q["ic"]), 2):.1f}" height="16" rx="1"/>')
    yb = T + len(ids) * LIN
    # quando o fim cai no prazo, um rótulo só ("prazo e fim: dia 50"), sem pedaço solto de outra cor
    s.append(f'<line class="rd-prazo" x1="{X(prazo):.1f}" y1="{T - 6}" x2="{X(prazo):.1f}" y2="{yb + 6}"/>'
             f'<text class="rd-prazo-t" x="{X(prazo) - 4:.1f}" y="{yb + 22}" text-anchor="end">{"prazo e fim" if fim == prazo else "prazo"}: dia {prazo}</text>')
    # a linha do fim desce até a segunda linha de rótulos quando não coincide com o prazo
    if fim != prazo:
        s.append(f'<line class="rd-fim" x1="{X(fim):.1f}" y1="{T - 6}" x2="{X(fim):.1f}" y2="{yb + 26}"/>'
                 f'<text class="rd-fim-t" x="{min(X(fim) + 4, largura - 2) if fim < prazo else X(fim):.1f}" y="{yb + 38}" text-anchor="{"start" if fim < prazo else "end"}">fim: dia {fim}</text>')
    s.append("</svg>")
    return "".join(s)


def _tabela(tarefas, deps, unidade):
    r, fim, pred, _ = cpm(tarefas, deps)
    cc = ' class="critica"'
    lin = "".join(f'<tr{cc if r[t["id"]]["folga"] == 0 else ""}><th scope="row">{e(t["id"])} · {e(t["nome"])}</th>'
                  f'<td>{", ".join(p for p, _ in pred[t["id"]]) or "—"}</td><td>{t["dur"]}</td><td>{r[t["id"]]["ic"]}</td><td>{r[t["id"]]["fc"]}</td>'
                  f'<td>{r[t["id"]]["it"]}</td><td>{r[t["id"]]["ft"]}</td><td>{r[t["id"]]["folga"]}</td></tr>' for t in tarefas)
    return (f'<details class="rd-tabela"><summary>Ver os números em tabela</summary><div class="rd-rola" tabindex="0" role="region" aria-label="Tabela da rede">'
            f'<table><thead><tr><th scope="col">Tarefa</th><th scope="col">Depois de</th><th scope="col">Duração ({e(unidade)})</th><th scope="col">Início cedo</th>'
            f'<th scope="col">Fim cedo</th><th scope="col">Início tarde</th><th scope="col">Fim tarde</th><th scope="col">Folga total</th></tr></thead><tbody>{lin}</tbody></table></div></details>')


def resumo(tarefas, deps, prazo, unidade="dias"):
    r, fim, _, _ = cpm(tarefas, deps)
    crit = [t["id"] for t in tarefas if r[t["id"]]["folga"] == 0]
    folgas = "; ".join(f'{t["id"]} com folga de {r[t["id"]]["folga"]}' for t in tarefas if r[t["id"]]["folga"])
    situ = "no prazo" if fim == prazo else (f"{fim - prazo} {unidade} depois do prazo" if fim > prazo else f"{prazo - fim} {unidade} antes do prazo")
    return crit, fim, f'Caminho crítico {", ".join(crit)}; fim no dia {fim}, {situ} (dia {prazo}). {folgas.capitalize()}.' if folgas else ""


def figura_rede(tarefas, deps, prazo, pref, legenda, unidade="dias"):
    """Diagrama de rede + mini-Gantt com o prazo, numa figura só."""
    _, _, txt = resumo(tarefas, deps, prazo, unidade)
    return (f'<figure class="rd-fig">\n'
            f'        <div class="rd-cabeca">{svg_chave()}<p class="rd-ler"><span class="rd-li"><span class="rd-amostra critica" aria-hidden="true"></span> caminho crítico (folga zero)</span>'
            f' <span class="rd-li"><span class="rd-amostra" aria-hidden="true"></span> barbante: “só começa depois de”</span></p></div>\n'
            f'        <div class="rd-desenho rd-pc">{svg_rede(tarefas, deps, pref + "d", True, "Diagrama de rede. " + txt)}</div>\n'
            f'        <div class="rd-desenho rd-cel">{svg_rede(tarefas, deps, pref + "e", False, "Diagrama de rede. " + txt)}</div>\n'
            f'        <div class="rd-desenho rd-pc">{svg_gantt(tarefas, deps, prazo, pref + "g", 700, False, "Mini-Gantt. " + txt)}</div>\n'
            f'        <div class="rd-desenho rd-cel">{svg_gantt(tarefas, deps, prazo, pref + "h", 316, True, "Mini-Gantt. " + txt)}</div>\n'
            f'        <figcaption>{legenda}</figcaption>\n'
            f'        {_tabela(tarefas, deps, unidade)}\n'
            f'      </figure>')


def figura_gantt(tarefas, deps, prazo, pref, legenda, unidade="dias"):
    """Só o mini-Gantt com o prazo (para a mesma rede com uma duração trocada, por exemplo)."""
    _, _, txt = resumo(tarefas, deps, prazo, unidade)
    return (f'<figure class="rd-fig">\n'
            f'        <div class="rd-desenho rd-pc">{svg_gantt(tarefas, deps, prazo, pref + "g", 700, False, "Mini-Gantt. " + txt)}</div>\n'
            f'        <div class="rd-desenho rd-cel">{svg_gantt(tarefas, deps, prazo, pref + "h", 316, True, "Mini-Gantt. " + txt)}</div>\n'
            f'        <figcaption>{legenda}</figcaption>\n'
            f'        {_tabela(tarefas, deps, unidade)}\n'
            f'      </figure>')
