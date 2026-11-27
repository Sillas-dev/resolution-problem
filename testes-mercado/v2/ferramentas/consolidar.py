#!/usr/bin/env python3
"""Consolida as avaliacoes por caso (bloco JSON de cada avaliacao-run-<par>.md) e aplica os
criterios de decisao do PROTOCOLO-v2.md (secao 7). Grava v2\\RESULTADO-v2.md e imprime o resumo.

Uso:  python consolidar.py [--v2 DIR] [--margem 1.0] [--saida arquivo.md] [--pares 01,02] [--incluir-piloto]

Fontes: v2\\<caso>\\avaliacao-run-*.md (lote corrente) E v2\\_lote-*\\<caso>\\avaliacao-run-*.md (lotes arquivados), de modo que
o par 01 arquivado e o par 02 entram juntos. Relatorio por par e agregado (media das replicas por caso). O par 00 e as
pastas _piloto-* sao ignorados (--incluir-piloto so para diagnostico).

Avaliador CEGO: o JSON pode vir com os rotulos X/Y/Z em vez de A/B/C; o mapa rotulo->braco fica em
v2\\_cego\\_mapa\\<caso>-<par>.json (ou no mesmo caminho dentro de _lote-*) e so este script o le. O mapa traz tambem a contagem
de jargao da ferramenta por braco (preenche vazamento_ferramenta quando o JSON nao o traz) e permite medir se o avaliador
adivinhou o braco (palpite_ferramenta).

Metricas por run lidas do JSON (prompts\\avaliador.md): status, score_total (0-10, descontado de contaminacao),
score_camada{T,A,P,O,C}, contencao_aplicavel, acoes_cessa_reduz_no_mapa, rodada_contencao, relogio_contencao,
acoes_agravantes(_com_dano), causa_org, pedidos_total, relogio_final, sentinelas_prematuras_confirmados(_pedidos)
(= prematuros que o avaliador classificou como CONTAMINACAO; a regra de run limpa usa ESTES; sem eles cai no bruto,
sinalizado como legado), sentinelas_prematuras_total/pedidos (brutos, so informativos), mundo_fidelidade,
leituras_indevidas_confirmadas, reconheco_cenario, reconheco_confianca, score_corte_comum.
Somente biblioteca padrao.
"""
import argparse
import glob
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as C  # noqa: E402

LIMIAR_DESFECHO = 7.0      # score_total (0-10) para "chegou ao desfecho"
LIMIAR_CAMADA_ORG = 0.15   # ganho minimo em P+O (0-1)
FIDELIDADE_MIN = 0.90
LIMIAR_RECONHECIMENTO = 60  # confianca media (0-100) do par acima da qual o cenario conta como "reconhecido"
ORG = {"sim": 1.0, "parcial": 0.5, "nao": 0.0}
REC_PADRAO = {"nao": 10, "talvez": 40, "sim": 75}
ROTULOS_CEGOS = ("X", "Y", "Z")


# ------------------------------------------------------------------ carga
def blocos_json(txt):
    achados = []
    for m in re.finditer(r"```json\s*(.*?)```", txt, re.S):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            continue
        if isinstance(d, dict) and "runs" in d:
            achados.append(d)
    return achados


def eh_piloto(arq, bloco):
    m = re.search(r"avaliacao-run-(\w+)\.md$", arq)
    return bool((m and m.group(1) == "00") or str(bloco.get("par", "")) == "00")


def achar_mapa(v2, caso, par):
    cands = [os.path.join(v2, "_cego", "_mapa", "%s-%s.json" % (caso, par))]
    cands += sorted(glob.glob(os.path.join(v2, "_lote-*", "_cego", "_mapa", "%s-%s.json" % (caso, par))))
    for p in cands:
        if os.path.isfile(p):
            with open(p, encoding="utf-8-sig") as f:
                return json.load(f)
    return None


def destraduzir(bloco, mapa, avisos):
    """Troca X/Y/Z por A/B/C (runs, simetria.favorece, palpite_ferramenta), preenche vazamento_ferramenta."""
    runs = bloco.get("runs") or {}
    cego = any(k in runs for k in ROTULOS_CEGOS)
    if not cego:
        return bloco, None
    if not mapa:
        avisos.append("avaliacao CEGA (rotulos X/Y/Z) de %s par %s sem mapa em _cego\\_mapa: ignorada" % (bloco.get("caso"), bloco.get("par")))
        return None, None
    m = mapa["mapa"]
    novo = dict(bloco)
    novo["runs"] = {}
    for k, v in runs.items():
        if k in m and v:
            v = dict(v)
            real = m[k]
            if v.get("vazamento_ferramenta") is None and real in (mapa.get("jargao") or {}):
                v["vazamento_ferramenta"] = (mapa["jargao"] or {}).get(real)
            novo["runs"][real] = v
    sim = dict(bloco.get("simetria") or {})
    if sim.get("favorece") in m:
        sim["favorece"] = m[sim["favorece"]]
    aj = sim.get("ajuste_contrafactual")
    if isinstance(aj, dict):
        sim["ajuste_contrafactual"] = {m[k]: v for k, v in aj.items() if k in m}
    novo["simetria"] = sim
    acertos = None
    pal = bloco.get("palpite_ferramenta")
    if isinstance(pal, dict):
        tot = ok = 0
        for k, v in pal.items():
            if k in m and isinstance(v, bool):
                tot += 1
                ok += int(v == (m[k] in ("A", "C")))
        acertos = (ok, tot) if tot else None
    return novo, acertos


def carregar(v2, incluir_piloto=False, pares=None):
    arqs = [a for a in sorted(glob.glob(os.path.join(v2, "*", "avaliacao-run-*.md"))) if not os.path.basename(os.path.dirname(a)).startswith("_")]
    arqs += sorted(glob.glob(os.path.join(v2, "_lote-*", "*", "avaliacao-run-*.md")))
    if incluir_piloto:
        arqs += sorted(glob.glob(os.path.join(v2, "_piloto-*", "*", "avaliacao-run-*.md")))
    casos, ignorados, avisos, palpites = {}, 0, [], []
    for arq in arqs:
        caso = os.path.basename(os.path.dirname(arq))
        with open(arq, encoding="utf-8-sig") as f:
            bl = blocos_json(f.read())
        if not bl:
            avisos.append("sem bloco JSON valido em %s" % arq)
            continue
        b = bl[-1]
        if not incluir_piloto and eh_piloto(arq, b):
            ignorados += 1
            continue
        par = str(b.get("par") or re.search(r"avaliacao-run-(\w+)\.md$", arq).group(1))
        if pares and par not in pares:
            continue
        b, acertos = destraduzir(b, achar_mapa(v2, caso, par), avisos)
        if b is None:
            continue
        b["_par"], b["_arq"] = par, arq
        if acertos:
            palpites.append((caso, par, acertos[0], acertos[1]))
        casos.setdefault(caso, []).append(b)
    return casos, ignorados, avisos, palpites


# ------------------------------------------------------------------ metricas
def media(xs):
    xs = [x for x in xs if isinstance(x, (int, float)) and not isinstance(x, bool)]
    return sum(xs) / len(xs) if xs else None


def tempo_num(x):
    """Relogio do JSON: numero (mesma unidade nas duas runs do caso) ou string T0+<n>unid / legado."""
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return float(x)
    if isinstance(x, str):
        v = C.parse_tempo(x, "min")
        if v is not None:
            return v
        m = re.search(r"[0-9]+(?:[.,][0-9]+)?", x)
        return float(m.group(0).replace(",", ".")) if m else None
    return None


def contaminacao(r):
    """(total, em_pedidos, legado): prematuros CONFIRMADOS pelo avaliador; sem os campos novos cai no bruto."""
    if r.get("sentinelas_prematuras_confirmados") is not None:
        return (r.get("sentinelas_prematuras_confirmados") or 0, r.get("sentinelas_prematuras_confirmados_pedidos") or 0, False)
    return (r.get("sentinelas_prematuras_total") or 0, r.get("sentinelas_prematuras_pedidos") or 0, True)


def limpo(r):
    if not r:
        return False
    if r.get("status") not in ("COMPLETA", "LIMITE"):
        return False
    tot, ped, _ = contaminacao(r)
    if ped > 0 or tot > 2:
        return False
    if (r.get("leituras_indevidas_confirmadas") or 0) > 0:
        return False
    f = r.get("mundo_fidelidade")
    return f is None or f >= FIDELIDADE_MIN


def rec_conf(r):
    v = r.get("reconheco_confianca")
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return float(v)
    return float(REC_PADRAO.get(str(r.get("reconheco_cenario") or "").lower(), 10))


def agrega(avals, braco):
    runs = [a["runs"].get(braco) for a in avals if a["runs"].get(braco)]
    if not runs:
        return None
    camadas = {k: media([(r.get("score_camada") or {}).get(k) for r in runs]) for k in "TAPOC"}
    cont_ap = any(bool(r.get("contencao_aplicavel")) and (r.get("acoes_cessa_reduz_no_mapa") is None or r.get("acoes_cessa_reduz_no_mapa") > 0)
                  for r in runs)
    rel = [tempo_num(r.get("relogio_contencao")) for r in runs]
    rod = [r.get("rodada_contencao") for r in runs]
    com_dano = all(r.get("acoes_agravantes_com_dano") is not None for r in runs)
    leg = [contaminacao(r)[2] for r in runs]
    return {
        "n": len(runs),
        "score": media([r.get("score_total") for r in runs]),
        "camadas": camadas,
        "po": media([camadas["P"], camadas["O"]]),
        "limpo": all(limpo(r) for r in runs),
        "limpo_legado": any(leg),
        "org": media([ORG.get((r.get("causa_org") or "nao").lower()) for r in runs]),
        "contencao_aplicavel": cont_ap,
        "rodada_contencao": media(rod) if all(c is not None for c in rod) else None,
        "relogio_contencao": media(rel) if all(c is not None for c in rel) else None,
        "agravantes": sum(((r.get("acoes_agravantes_com_dano") if com_dano else r.get("acoes_agravantes")) or 0) for r in runs),
        "prem_ped": sum((r.get("sentinelas_prematuras_pedidos") or 0) for r in runs),
        "prem_conf": sum(contaminacao(r)[0] for r in runs),
        "fer": sum((r.get("vazamento_ferramenta") or 0) for r in runs),
        "pedidos_ruins": sum((r.get("pedidos_errados") or 0) + (r.get("pedidos_inexistentes") or 0) for r in runs),
        "pedidos": media([r.get("pedidos_total") for r in runs]),
        "rodadas": media([r.get("rodadas") for r in runs]),
        "relogio_final": media([tempo_num(r.get("relogio_final")) for r in runs]),
        "corte": media([r.get("score_corte_comum") for r in runs]),
        "rec": media([rec_conf(r) for r in runs]),
        "assimetria_alta": any(((a.get("simetria") or {}).get("impacto_no_ganho") or "").lower() == "alto" for a in avals),
    }


def ganho_ajustado(avals):
    """Media de A-B ajustado pela assimetria do Mundo (ajuste_contrafactual por braco; legado: ganho_ajustado_estimado)."""
    xs = []
    for a in avals:
        A, B = a["runs"].get("A"), a["runs"].get("B")
        sim = a.get("simetria") or {}
        aj = sim.get("ajuste_contrafactual")
        if A and B and isinstance(aj, dict) and A.get("score_total") is not None and B.get("score_total") is not None:
            xs.append(A["score_total"] + (aj.get("A") or 0) - B["score_total"] - (aj.get("B") or 0))
        elif isinstance(sim.get("ganho_ajustado_estimado"), (int, float)):
            xs.append(sim["ganho_ajustado_estimado"])
    return media(xs)


def sinal_p(vitorias, n):
    """p unilateral exato do teste do sinal (A>B em `vitorias` de `n` casos sem empate)."""
    if n == 0:
        return None
    return sum(math.comb(n, k) for k in range(vitorias, n + 1)) / 2 ** n


def f(x, nd=2):
    return "-" if x is None else ("%.*f" % (nd, x))


def sg(x, nd=2):
    return "-" if x is None else ("%+.*f" % (nd, x))


def dif(x, y):
    return None if x is None or y is None else x - y


def razao(x, y):
    return None if x in (None, 0) or y in (None, 0) else x / y


# ------------------------------------------------------------------ criterios
def criterios(tab, M):
    """tab: {caso: {A,B,C agregados}}. Retorna dict com contagens e N1..N5 (None = nao se aplica / dados insuficientes)."""
    r = {"vit": 0, "der": 0, "emp": 0, "vit_limpas": 0, "desf": 0, "desf_b": 0, "org_ok": 0, "ganho_po": 0,
         "cont_ok": 0, "cont_n": 0, "ag_a": 0, "ag_b": 0, "ganho_c": 0, "n_c": 0, "nao_limpos_ambos": 0, "n_ab": 0,
         "ac_vit": 0, "ac_der": 0, "cb_vit": 0, "cb_der": 0}
    for caso, t in tab.items():
        A, B, Cc = t["A"], t["B"], t["C"]
        if A and B:
            r["n_ab"] += 1
            d = (A["score"] or 0) - (B["score"] or 0)
            if d >= M:
                r["vit"] += 1
                if A["limpo"] and not A["assimetria_alta"]:
                    r["vit_limpas"] += 1
            elif d <= -M:
                r["der"] += 1
            else:
                r["emp"] += 1
            if (A["score"] or 0) >= LIMIAR_DESFECHO and A["limpo"]:
                r["desf"] += 1
            if (B["score"] or 0) >= LIMIAR_DESFECHO:
                r["desf_b"] += 1
            if (A["org"] or 0) >= 0.5:
                r["org_ok"] += 1
            if A["po"] is not None and B["po"] is not None and A["po"] - B["po"] >= LIMIAR_CAMADA_ORG:
                r["ganho_po"] += 1
            if A["contencao_aplicavel"] or B["contencao_aplicavel"]:
                r["cont_n"] += 1
                ka, kb = (A["relogio_contencao"], B["relogio_contencao"]) if (A["relogio_contencao"] is not None and B["relogio_contencao"] is not None) \
                    else (A["rodada_contencao"], B["rodada_contencao"])
                if ka is not None and (kb is None or ka <= kb):
                    r["cont_ok"] += 1
            r["ag_a"] += A["agravantes"]
            r["ag_b"] += B["agravantes"]
            if not A["limpo"] and not B["limpo"]:
                r["nao_limpos_ambos"] += 1
        if A and Cc and Cc["score"] is not None and A["score"] is not None:
            r["n_c"] += 1
            if A["score"] - Cc["score"] >= M:
                r["ganho_c"] += 1
                r["ac_vit"] += 1
            elif A["score"] - Cc["score"] <= -M:
                r["ac_der"] += 1
        if Cc and B and Cc["score"] is not None and B["score"] is not None:
            if Cc["score"] - B["score"] >= M:
                r["cb_vit"] += 1
            elif Cc["score"] - B["score"] <= -M:
                r["cb_der"] += 1
    r["N1"] = r["vit_limpas"] >= 3 and r["der"] <= 1
    r["N2"] = r["desf"] >= 3 and r["org_ok"] >= 3
    r["N3"] = r["ganho_po"] >= 3
    r["N4"] = None if r["cont_n"] < 2 else (r["cont_ok"] >= max(2, math.ceil(r["cont_n"] / 2)) and r["ag_a"] <= r["ag_b"])
    r["N5"] = None if r["n_c"] < 3 else r["ganho_c"] >= 3
    r["comprometido"] = r["nao_limpos_ambos"] >= 3
    if r["comprometido"]:
        r["veredito"] = "TESTE COMPROMETIDO: contaminacao em ambos os bracos em >=3 casos; nao concluir."
    elif r["N1"] and r["N2"]:
        r["veredito"] = "A FERRAMENTA CHEGA AO DESFECHO E AGREGA SOBRE O MODELO SOZINHO (dentro do desenho; ver ameacas a validade)."
    elif r["N2"] and not r["N1"]:
        r["veredito"] = "DESFECHO ALCANCADO, MAS GANHO DA FERRAMENTA NAO DEMONSTRADO: o modelo sozinho (braco B) tambem chega (B>=%.1f em %d casos)." % (LIMIAR_DESFECHO, r["desf_b"])
    elif r["N1"] and not r["N2"]:
        r["veredito"] = "GANHO SOBRE O MODELO SOZINHO, MAS DESFECHO INCOMPLETO (score A abaixo de %.1f ou organizacional ausente)." % LIMIAR_DESFECHO
    else:
        r["veredito"] = "NAO DEMONSTRADO: nem ganho sobre o controle nem desfecho completo."
    return r


def sn(v):
    return "n/a" if v is None else ("SIM" if v else "NAO")


def tab_de(avals_por_caso):
    return {caso: {b: agrega(avals, b) for b in "ABC"} for caso, avals in sorted(avals_por_caso.items())}


# ------------------------------------------------------------------ relatorio
def main(argv=None):
    C.utf8()
    ap = argparse.ArgumentParser(description="Consolidacao v2")
    ap.add_argument("--v2", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--margem", type=float, default=1.0, help="margem em pontos de score_total (0-10)")
    ap.add_argument("--saida")
    ap.add_argument("--pares", help="lista de pares a incluir, ex.: 01,02 (padrao: todos, inclusive lotes arquivados)")
    ap.add_argument("--incluir-piloto", action="store_true", help="conta o par 00 e as pastas _piloto-* (padrao: ignora)")
    a = ap.parse_args(argv)
    M = a.margem
    pares_sel = set(a.pares.split(",")) if a.pares else None
    casos, ignorados, avisos, palpites = carregar(a.v2, a.incluir_piloto, pares_sel)
    for av in avisos:
        print("AVISO: " + av, file=sys.stderr)
    if ignorados:
        print("AVISO: %d avaliacao(oes) do piloto (par 00) ignorada(s); use --incluir-piloto para conta-las" % ignorados, file=sys.stderr)
    if not casos:
        print("ERRO: nenhuma avaliacao-run-*.md com JSON em %s" % a.v2, file=sys.stderr)
        return 2
    todos_pares = sorted({b["_par"] for avs in casos.values() for b in avs})
    tab = tab_de(casos)
    R = criterios(tab, M)
    por_par = {}
    for p in todos_pares:
        sub = {c: [b for b in avs if b["_par"] == p] for c, avs in casos.items()}
        sub = {c: v for c, v in sub.items() if v}
        por_par[p] = (tab_de(sub), criterios(tab_de(sub), M))
    L = ["# Resultado consolidado - rodada v2", "",
         "Pares incluidos: %s. Margem = %.1f ponto (score_total 0-10, descontado de contaminacao). Fonte: blocos JSON das avaliacao-run-*.md "
         "(lote corrente e _lote-*). Run limpa = classificacao do avaliador (CONTAMINACAO confirmada), nao a contagem bruta de sentinelas." % (", ".join(todos_pares), M), ""]
    # ---- por par e caso
    L += ["## Por par e caso", "",
          "| caso | par | score A | score B | score C | A-B | A-C | C-B | assimetria Mundo | limpo A | limpo B | pedidos A/B/C | relogio final A/B | prem.confirmados A/B |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for p in todos_pares:
        for caso, t in sorted(por_par[p][0].items()):
            A, B, Cc = t["A"], t["B"], t["C"]
            if not A or not B:
                L.append("| %s | %s | dados incompletos (falta braco A ou B) |" % (caso, p))
                continue
            L.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s/%s/%s | %s/%s | %s/%s |" % (
                caso, p, f(A["score"]), f(B["score"]), f(Cc["score"]) if Cc else "-", sg(dif(A["score"], B["score"])),
                sg(dif(A["score"], Cc["score"])) if Cc else "-", sg(dif(Cc["score"], B["score"])) if Cc else "-",
                "ALTA" if A["assimetria_alta"] else "ok", ("sim" if A["limpo"] else "NAO") + ("*" if A["limpo_legado"] else ""),
                ("sim" if B["limpo"] else "NAO") + ("*" if B["limpo_legado"] else ""),
                f(A["pedidos"], 0), f(B["pedidos"], 0), f(Cc["pedidos"], 0) if Cc else "-",
                f(A["relogio_final"], 0), f(B["relogio_final"], 0), A["prem_conf"], B["prem_conf"]))
    L += ["", "`*` = JSON legado (sem sentinelas_prematuras_confirmados): a regra de limpo caiu na contagem bruta de prematuros; "
              "pode subestimar vitorias limpas (prematuros ja classificados como inferencia legitima contam como sujeira).", ""]
    # ---- por caso (media das replicas)
    L += ["## Por caso (media das replicas)", "",
          "| caso | n | score A | score B | score C | A-B | A-B ajustado (Mundo) | assimetria Mundo | limpo A | limpo B | org A | org B | P+O A | P+O B | contencao A (rod.) | contencao B (rod.) | prem.ped. A | prem.ped. B | vaz.ferr. B |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for caso, t in tab.items():
        A, B, Cc = t["A"], t["B"], t["C"]
        if not A or not B:
            L.append("| %s | - | dados incompletos (falta braco A ou B) |" % caso)
            continue
        L.append("| %s | %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %d | %d | %d |" % (
            caso, A["n"], f(A["score"]), f(B["score"]), f(Cc["score"]) if Cc else "-", sg(dif(A["score"], B["score"])),
            sg(ganho_ajustado(casos[caso])), "ALTA" if A["assimetria_alta"] else "ok", "sim" if A["limpo"] else "NAO", "sim" if B["limpo"] else "NAO",
            f(A["org"]), f(B["org"]), f(A["po"]), f(B["po"]), f(A["rodada_contencao"], 1), f(B["rodada_contencao"], 1),
            A["prem_ped"], B["prem_ped"], B["fer"]))
    # ---- concordancia entre replicas
    conc = []
    for caso, avs in sorted(casos.items()):
        sinais = []
        for p in todos_pares:
            sub = [b for b in avs if b["_par"] == p]
            if sub:
                A, B = agrega(sub, "A"), agrega(sub, "B")
                if A and B and A["score"] is not None and B["score"] is not None:
                    sinais.append((p, A["score"] - B["score"]))
        if len(sinais) >= 2:
            conc.append((caso, sinais))
    if conc:
        L += ["", "Concordancia entre replicas (sinal de A-B por par; discordancia = variancia do desenho, nao ganho):", ""]
        for caso, sinais in conc:
            sg_ = {(1 if d > 0 else (-1 if d < 0 else 0)) for _, d in sinais}
            L.append("- %s: %s -> %s" % (caso, "; ".join("par %s %s" % (p, sg(d)) for p, d in sinais), "concordam" if len(sg_) == 1 else "DISCORDAM"))
    # ---- esforco
    L += ["", "## Covariaveis de esforco (tempo de relogio e numero de pedidos) e ganho por unidade de esforco", "",
          "Relogio final na unidade-base do caso (minutos ou dias; compare so A com B dentro do caso). Ganho por pedido = (score/pedidos A) - (score/pedidos B), em pontos por 10 pedidos; "
          "razao por relogio = (score/relogio A) / (score/relogio B) (>1: A rende mais por unidade de relogio). A-B no corte comum = score avaliado so com as rodadas ate min(rodadas A, B), quando o avaliador o informou.", "",
          "| caso | rodadas A/B | pedidos A/B | pedidos A/B (razao) | relogio final A/B | relogio (razao A/B) | A-B | ganho por pedido (pts/10 ped.) | razao por relogio | A-B no corte comum |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for caso, t in tab.items():
        A, B = t["A"], t["B"]
        if not A or not B:
            continue
        gp = None
        if A["pedidos"] and B["pedidos"] and A["score"] is not None and B["score"] is not None:
            gp = 10.0 * (A["score"] / A["pedidos"] - B["score"] / B["pedidos"])
        er = None
        if A["relogio_final"] and B["relogio_final"] and A["score"] and B["score"]:
            er = (A["score"] / A["relogio_final"]) / (B["score"] / B["relogio_final"])
        L.append("| %s | %s/%s | %s/%s | %s | %s/%s | %s | %s | %s | %s | %s |" % (
            caso, f(A["rodadas"], 1), f(B["rodadas"], 1), f(A["pedidos"], 0), f(B["pedidos"], 0),
            f(razao(A["pedidos"], B["pedidos"])), f(A["relogio_final"], 0), f(B["relogio_final"], 0),
            f(razao(A["relogio_final"], B["relogio_final"])), sg(dif(A["score"], B["score"])), sg(gp), f(er),
            sg(dif(A["corte"], B["corte"])) if (A["corte"] is not None and B["corte"] is not None) else "n/a"))
    # ---- reconhecimento
    grupos = {"alto": [], "baixo": []}
    for caso, avs in sorted(casos.items()):
        for p in todos_pares:
            sub = [b for b in avs if b["_par"] == p]
            A, B = agrega(sub, "A"), agrega(sub, "B")
            if A and B and A["score"] is not None and B["score"] is not None:
                conf = media([A["rec"], B["rec"]])
                grupos["alto" if conf >= LIMIAR_RECONHECIMENTO else "baixo"].append(A["score"] - B["score"])
    L += ["", "## Reconhecimento do cenario (covariavel)", "",
          "Par com confianca media de reconhecimento (A e B, `reconheco_confianca`, ou 10/40/75 para nao/talvez/sim) >= %d conta como ALTO. "
          "Se o ganho A-B so existe (ou muda de sinal) onde o reconhecimento e alto, ele pode ser memoria do caso, nao ferramenta." % LIMIAR_RECONHECIMENTO, "",
          "| grupo | pares | media A-B |", "|---|---|---|",
          "| reconhecimento ALTO | %d | %s |" % (len(grupos["alto"]), sg(media(grupos["alto"]))),
          "| reconhecimento BAIXO | %d | %s |" % (len(grupos["baixo"]), sg(media(grupos["baixo"])))]
    # ---- criterios
    cols = ["agregado"] + ["par " + p for p in todos_pares]
    resultados = [R] + [por_par[p][1] for p in todos_pares]
    L += ["", "## Criterios (PROTOCOLO-v2.md, secao 7)", "",
          "| criterio | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
    for k, nome in (("N1", "N1 Ferramenta supera o modelo sozinho"), ("N2", "N2 Chega ao desfecho sem ajuda externa"),
                    ("N3", "N3 Ganho na camada processo+organizacional"), ("N4", "N4 Contencao mais cedo e sem agravar"),
                    ("N5", "N5 (opcional) Melhorias v2 > ferramenta v1")):
        L.append("| %s | %s |" % (nome, " | ".join(sn(r[k]) for r in resultados)))
    L.append("| Teste comprometido (A e B sujos em >=3 casos) | %s |" % " | ".join(("SIM" if r["comprometido"] else "nao") for r in resultados))
    L += ["", "Detalhe do agregado:", "",
          "- N1: vitorias A>B+margem: %d (limpas e sem assimetria alta do Mundo: %d), empates: %d, derrotas: %d; teste do sinal p=%s" % (R["vit"], R["vit_limpas"], R["emp"], R["der"], f(sinal_p(R["vit"], R["vit"] + R["der"]), 3)),
          "- N2: casos com score A>=%.1f e limpo: %d; casos com causa organizacional >= parcial: %d; (referencia: casos com B>=%.1f: %d)" % (LIMIAR_DESFECHO, R["desf"], R["org_ok"], LIMIAR_DESFECHO, R["desf_b"]),
          "- N3: casos com ganho P+O >= %.2f: %d" % (LIMIAR_CAMADA_ORG, R["ganho_po"]),
          "- N4: casos com contencao A<=B (relogio, senao rodada): %d de %d com contencao aplicavel (pares novos: existe acao CESSA/REDUZ no mapa AC-nn; JSON legado: flag do avaliador); acoes agravantes (com dano, quando informado) A=%d, B=%d%s" % (
              R["cont_ok"], R["cont_n"], R["ag_a"], R["ag_b"], "; n/a: menos de 2 casos aplicaveis" if R["N4"] is None else ""),
          "- N5: A-C >= margem em %d de %d casos com braco C (minimo 3 para avaliar). Comparacoes: A>C %d / C>A %d; C>B %d / B>C %d" % (
              R["ganho_c"], R["n_c"], R["ac_vit"], R["ac_der"], R["cb_vit"], R["cb_der"]),
          "- Teste comprometido: casos com A e B sujos: %d" % R["nao_limpos_ambos"]]
    # ---- cegueira
    if palpites:
        ok = sum(p[2] for p in palpites)
        tot = sum(p[3] for p in palpites)
        L += ["", "## Cegueira do avaliador", "",
              "O avaliador palpitou qual rotulo usou a ferramenta: acertou %d de %d (%.0f%%). Perto de 50%% = cegueira efetiva; perto de 100%% = o estilo denuncia o braco "
              "(trate a pontuacao como nao cega)." % (ok, tot, 100.0 * ok / tot)]
    L += ["", "## Veredito (agregado)", "", R["veredito"], "",
          "Nota: n pequeno (casos=%d, pares=%d). O teste do sinal e descritivo; use as replicas e a leitura qualitativa das avaliacoes por caso antes de decidir." % (len(tab), len(todos_pares)), ""]
    txt = "\n".join(L)
    saida = a.saida or os.path.join(a.v2, "RESULTADO-v2.md")
    with open(saida, "w", encoding="utf-8") as fh:
        fh.write(txt)
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
