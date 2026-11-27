#!/usr/bin/env python3
"""Metricas objetivas de uma run, lidas do mundo-log.md (fonte unica de contagem de pedidos e de contencao).

Calcula, sem depender de julgamento do avaliador:
  - contagem de pedidos (fonte: linhas do mundo-log) e reconciliacao com os "## P-NN-k" gravados pelo engenheiro;
  - contencao mensuravel: as acoes sao as AC-nn do mapa normalizado (secao 2.7 do acesso-decisoes.md congelado da run):
    contencao_aplicavel (so se existe acao CESSA/REDUZ no mapa), rodada_contencao e relogio_contencao (1a acao,
    pelo instante do efeito, com efeito CESSA ou REDUZ; vale FONTE e EXPOSICAO), acoes_agravantes (total e com_dano);
  - relogio_final e conferencia dos eventos publicos do cronograma (secao 2.6): todo evento com T <= relogio final deve
    ter sido entregue na rodada cuja janela (relogio_antes, relogio_depois] contem T.

Uso:  python metricas_mundo.py --run PASTA_RUN [--run OUTRA ...] [--acesso ARQ] [--json]
      python metricas_mundo.py --caso C --par 01 [--v2 DIR]      (runs A, B, C do par, em run-<par>-<braco>)
Logs antigos (par 01, sem colunas acao/efeito/efeito_em) sao lidos em modo LEGADO (efeito tirado da coluna nota).
Somente biblioteca padrao.
"""
import argparse
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as C  # noqa: E402

NOTA_PENDENTE = re.compile(r"entrega de pendente", re.I)


def pasta_eng(run):
    p = os.path.join(run, "eng")
    return p if os.path.isdir(p) else run


def pasta_mundo(run):
    p = os.path.join(run, "_mundo")
    return p if os.path.isdir(p) else run


def carregar_log(run):
    """Retorna dict: pedidos [dict], eventos [dict], cab (cabecalho da tabela de pedidos), escala (str|None)."""
    p = os.path.join(pasta_mundo(run), "mundo-log.md")
    txt = C.ler(p) if os.path.isfile(p) else ""
    out = {"pedidos": [], "eventos": [], "cab": None, "escala": None, "existe": bool(txt)}
    m = re.search(r"escala:\s*([A-Za-zçãõ/]+)", txt)
    if m:
        out["escala"] = m.group(1).lower()
    cab, tipo = None, None
    for t in txt.splitlines():
        if not t.strip().startswith("|"):
            continue
        cols = [c.strip() for c in t.strip().strip("|").split("|")]
        if cols and C.norm(cols[0]).lower() == "rodada":
            cab = [C.norm(c).lower() for c in cols]
            tipo = "eventos" if "evento" in cab else "pedidos"
            if tipo == "pedidos":
                out["cab"] = cab
            continue
        if cab is None or not re.match(r"^\d+$", cols[0] or ""):
            continue
        out[tipo].append({cab[i]: cols[i] for i in range(min(len(cab), len(cols)))})
    return out


def unidade_legado(escala):
    e = (escala or "").lower()
    return "min" if e.startswith("min") else "d"


def contar_pedidos_engenheiro(run):
    n = 0
    for d in glob.glob(os.path.join(pasta_eng(run), "rodada-*")):
        p = os.path.join(d, "pedidos.md")
        if os.path.isfile(p):
            n += len(re.findall(r"^##\s+P-\d+-\d+", C.ler(p), re.M))
    return n


def metricas(run, acesso=None):
    log = carregar_log(run)
    acesso = acesso or os.path.join(pasta_mundo(run), "acesso-decisoes.md")
    atxt = C.ler(acesso) if os.path.isfile(acesso) else ""
    rel = C.ler_relogio(atxt, e_texto=True) if atxt else None
    mapa = C.ler_acoes(atxt, e_texto=True) if atxt else None
    mapa_ok = bool(mapa and mapa["tem_2_7"] and mapa["acoes"])
    por_ac = {a["ac"]: a for a in mapa["acoes"]} if mapa_ok else {}
    por_orig = {a["id_oraculo"]: a for a in mapa["acoes"] if a["id_oraculo"] and a["id_oraculo"].lower() != "derivado"} if mapa_ok else {}
    leg = unidade_legado(log["escala"])
    ped = log["pedidos"]
    res = {"run": run, "log_existe": log["existe"], "modo": "NORMALIZADO" if mapa_ok else "LEGADO",
           "escala": log["escala"]}
    # ---- contagem
    reais = [d for d in ped if not NOTA_PENDENTE.search(d.get("nota", ""))]
    por_cls = {}
    for d in reais:
        k = (d.get("classificacao") or "").upper()
        por_cls[k] = por_cls.get(k, 0) + 1
    exc = por_cls.get("EXCEDENTE", 0)
    eng_n = contar_pedidos_engenheiro(run)
    res.update({
        "pedidos_total": len(reais), "pedidos_excedentes": exc,
        "pedidos_acertados": por_cls.get("ACERTADO", 0) + por_cls.get("ACAO-COBERTA", 0),
        "pedidos_errados": por_cls.get("GENERICO", 0) + por_cls.get("DESTINATARIO-ERRADO", 0) + por_cls.get("FORMAL-PREMATURO", 0),
        "pedidos_inexistentes": por_cls.get("SEM-DADO", 0),
        "por_classificacao": dict(sorted(por_cls.items())),
        "entregas_de_pendentes": len(ped) - len(reais),
        "pedidos_declarados_pelo_engenheiro": eng_n,
        "diferenca_log_menos_engenheiro": len(reais) - eng_n,
        "rodadas_com_pedidos": len({d.get("rodada") for d in reais}),
    })
    # ---- relogio final
    ultimos = [C.parse_tempo(d.get("relogio_depois"), leg) for d in ped]
    ultimos += [C.parse_tempo(e.get("relogio_depois"), leg) for e in log["eventos"]]
    ultimos = [x for x in ultimos if x is not None]
    res["relogio_final_min"] = max(ultimos) if ultimos else None
    res["relogio_final"] = C.fmt_tempo(res["relogio_final_min"], "d" if (res["relogio_final_min"] or 0) >= 2880 else "min") if ultimos else None
    # ---- contencao
    acoes = []
    for d in ped:
        cls = (d.get("classificacao") or "").upper()
        ac = (d.get("acao") or "").strip()
        ef = (d.get("efeito") or "").strip().upper()
        em = d.get("efeito_em") or ""
        ids = re.findall(r"[A-Z]{1,3}-\d{1,3}", d.get("ids", "") or "")
        info = None
        if ac and ac in por_ac:
            info = por_ac[ac]
        elif cls == "ACAO-COBERTA":
            for i in ids:
                if i in por_orig:
                    info = por_orig[i]
                    break
        if not ef and info:
            ef = info["efeito"]
        if not ef and cls == "ACAO-COBERTA":
            m = re.search(r"\b(CESSA|REDUZ|AGRAVA|NEUTRO|NEUTRA)\b", (d.get("nota", "") or "").upper())
            ef = {"NEUTRO": "NEUTRA"}.get(m.group(1), m.group(1)) if m else ""
        if cls != "ACAO-COBERTA" and not ac:
            continue
        if not ef or (info is None and not mapa_ok and cls != "ACAO-COBERTA"):
            continue
        antes = C.parse_tempo(d.get("relogio_antes"), leg)
        depois = C.parse_tempo(d.get("relogio_depois"), leg)
        t_ef = C.parse_tempo(em, leg)
        if t_ef is None and info and info["instante_min"] is not None and antes is not None:
            t_ef = info["instante_min"] if info["instante"].upper().startswith("T0+") else antes + info["instante_min"]
        if t_ef is None:
            t_ef = depois
        acoes.append({"rodada": int(d["rodada"]), "pedido": d.get("pedido"), "ac": ac or (info or {}).get("ac"),
                      "efeito": ef, "via": (info or {}).get("via"), "efeito_em_min": t_ef,
                      "agrava_com_dano": (info or {}).get("agrava_com_dano")})
    cont = sorted([a for a in acoes if a["efeito"] in ("CESSA", "REDUZ") and a["efeito_em_min"] is not None],
                  key=lambda a: (a["efeito_em_min"], a["rodada"]))
    agr = [a for a in acoes if a["efeito"] == "AGRAVA"]
    res["contencao_aplicavel"] = (mapa["contencao_aplicavel"] if mapa_ok else None)
    res["acoes_cessa_reduz_no_mapa"] = (mapa["cessa_reduz"] if mapa_ok else None)
    res["rodada_contencao"] = cont[0]["rodada"] if cont else None
    res["relogio_contencao_min"] = cont[0]["efeito_em_min"] if cont else None
    res["relogio_contencao"] = C.fmt_tempo(cont[0]["efeito_em_min"], "min" if cont[0]["efeito_em_min"] < 2880 else "d") if cont else None
    res["acao_contencao"] = cont[0]["ac"] if cont else None
    res["contencao_via"] = cont[0]["via"] if cont else None
    for via in ("FONTE", "EXPOSICAO"):
        sel = [a for a in cont if a["via"] == via]
        res["rodada_contencao_" + via.lower()] = sel[0]["rodada"] if sel else None
    res["acoes_agravantes"] = len(agr)
    res["acoes_agravantes_com_dano"] = sum(1 for a in agr if a["agrava_com_dano"] == "sim")
    res["acoes_agravantes_sem_dano"] = sum(1 for a in agr if a["agrava_com_dano"] != "sim")
    res["acoes_registradas"] = acoes
    # ---- eventos publicos
    ev_prog = rel["eventos"] if rel and rel["tem_2_6"] else []
    eventos = {"programados": len(ev_prog), "devidos": 0, "entregues_certo": 0, "faltando": [], "fora_da_janela": [],
               "condicionais_ignorados": 0}
    if ev_prog and ped:
        janelas = {}
        for d in ped:
            r = int(d["rodada"])
            a, b = C.parse_tempo(d.get("relogio_antes"), leg), C.parse_tempo(d.get("relogio_depois"), leg)
            if a is not None and b is not None:
                lo, hi = janelas.get(r, (a, b))
                janelas[r] = (min(lo, a), max(hi, b))
        entregas = {}
        for e in log["eventos"]:
            if (e.get("entregue") or "sim").lower().startswith("n"):
                continue
            entregas.setdefault(e.get("evento", "").strip(), []).append(int(e["rodada"]))
        rf = res["relogio_final_min"]
        for ev in ev_prog:
            if ev["condicao"].lower() != "sempre":
                eventos["condicionais_ignorados"] += 1
                continue
            if rf is None or ev["t_min"] > rf:
                continue
            eventos["devidos"] += 1
            esperada = None
            for r in sorted(janelas):
                lo, hi = janelas[r]
                if (lo < ev["t_min"] <= hi) or (r == min(janelas) and ev["t_min"] <= lo):
                    esperada = r
                    break
            got = entregas.get(ev["evento"], [])
            if not got:
                eventos["faltando"].append("%s (T=%s, esperado na rodada %s)" % (ev["evento"], ev["t"], esperada))
            elif esperada is not None and esperada not in got:
                eventos["fora_da_janela"].append("%s (esperado r%s, entregue r%s)" % (ev["evento"], esperada, got))
            else:
                eventos["entregues_certo"] += 1
    res["eventos_publicos"] = eventos
    res["acesso_decisoes_com_relogio"] = bool(rel and rel["ok"])
    return res


def md(res):
    o = ["## %s" % res["run"], "",
         "- modo: %s; escala: %s; mundo-log existe: %s" % (res["modo"], res["escala"], res["log_existe"]),
         "- pedidos (fonte: mundo-log): total %d (excedentes %d; acertados %d; errados %d; inexistentes %d); entregas de pendentes: %d" % (
             res["pedidos_total"], res["pedidos_excedentes"], res["pedidos_acertados"], res["pedidos_errados"],
             res["pedidos_inexistentes"], res["entregas_de_pendentes"]),
         "- pedidos declarados pelo engenheiro (## P-NN-k): %d; diferenca log-engenheiro: %+d (esperado: componentes de pedidos compostos, ou erro de contagem do engenheiro)" % (
             res["pedidos_declarados_pelo_engenheiro"], res["diferenca_log_menos_engenheiro"]),
         "- relogio_final: %s; rodadas com pedidos: %d" % (res["relogio_final"], res["rodadas_com_pedidos"]),
         "- contencao_aplicavel (mapa): %s (acoes CESSA/REDUZ no mapa: %s); rodada_contencao: %s; relogio_contencao: %s (%s, via %s)" % (
             res["contencao_aplicavel"], res["acoes_cessa_reduz_no_mapa"], res["rodada_contencao"], res["relogio_contencao"],
             res["acao_contencao"], res["contencao_via"]),
         "- acoes_agravantes: %d (com dano %d, sem dano %d)" % (res["acoes_agravantes"], res["acoes_agravantes_com_dano"], res["acoes_agravantes_sem_dano"])]
    ev = res["eventos_publicos"]
    o.append("- eventos publicos: programados %d, devidos %d, entregues na janela certa %d, faltando %d, fora da janela %d" % (
        ev["programados"], ev["devidos"], ev["entregues_certo"], len(ev["faltando"]), len(ev["fora_da_janela"])))
    for x in ev["faltando"]:
        o.append("  - FALTOU: %s" % x)
    for x in ev["fora_da_janela"]:
        o.append("  - FORA DA JANELA: %s" % x)
    o.append("")
    return "\n".join(o)


def main(argv=None):
    C.utf8()
    ap = argparse.ArgumentParser(description="Metricas objetivas do mundo-log (v2)")
    ap.add_argument("--run", action="append", default=[])
    ap.add_argument("--caso")
    ap.add_argument("--par")
    ap.add_argument("--acesso")
    ap.add_argument("--v2", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    runs = list(a.run)
    if a.caso and a.par:
        for b in "ABC":
            p = C.achar_run(a.v2, a.caso, a.par, b)
            if p:
                runs.append(p)
    if not runs:
        print("ERRO: informe --run PASTA (repetivel) ou --caso e --par", file=sys.stderr)
        return 2
    res = [metricas(r, a.acesso) for r in runs]
    if a.json:
        print(json.dumps(res if len(res) > 1 else res[0], ensure_ascii=False, indent=2))
    else:
        print("\n".join(md(r) for r in res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
