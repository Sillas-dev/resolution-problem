#!/usr/bin/env python3
"""Checagem de simetria do Mundo entre bracos (rodada v2, defeito D4).

Compara o registro por pedido dos `_mundo\\mundo-log.md` de cada par de runs (A x B e, se houver braco C, A x C e C x B):
pedidos que o Mundo mapeou ao MESMO alvo (coluna `alvo`, codigo ALVO-NN do acesso-decisoes.md) devem ter o mesmo nivel,
a mesma classificacao e o mesmo conjunto de IDs liberados. Divergencia = indicio de que o Mundo tratou de forma diferente
pedidos equivalentes (o avaliador decide se e legitima). Tambem: alvos que so um braco pediu, acoes (AC-nn, efeito, relogio),
proporcao de alvos `NOVO:`, se os Mundos receberam o mesmo acesso-decisoes.md (hash) e, desde a v2.1, a conferencia dos
EVENTOS PUBLICOS do cronograma fixo (todo evento devido deve ter sido entregue, na janela certa, em todas as runs).

Uso:  python simetria.py --caso CASO --par 01 [--v2 DIR] [--json] [--saida arquivo.md]
      python simetria.py --cego PASTA_CEGA [--json] [--saida arquivo.md]     (avaliador cego: runs X, Y, Z)
Formato do mundo-log (cabecalho manda; minimas: rodada, pedido, tipo, classificacao, ids, alvo; opcionais: nivel,
relogio_antes, relogio_depois, criterio, acao, efeito, efeito_em, nota; tabela de eventos: rodada, evento, ...).
Somente biblioteca padrao.
"""
import argparse
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as C  # noqa: E402
import metricas_mundo as MM  # noqa: E402


def sha(path):
    try:
        return C.sha256_arquivo(path)[:16]
    except OSError:
        return None


def pasta_mundo(run):
    return MM.pasta_mundo(run)


def carregar_log(run):
    """(linhas de pedidos, cabecalho)."""
    d = MM.carregar_log(run)
    return d["pedidos"], d["cab"]


def ids_de(s):
    return frozenset(re.findall(r"[A-Z]{1,3}-\d{1,3}", s or ""))


def assinatura(d):
    return (d.get("nivel", "").lower(), d.get("classificacao", "").upper(), ids_de(d.get("ids", "")))


def comparar(logs):
    """logs: {rotulo: [dict]}. Retorna estrutura de resultado."""
    por_alvo = {}
    for b, linhas in logs.items():
        for d in linhas:
            alvo = (d.get("alvo") or "").strip().upper()
            if not alvo or alvo in ("-", "N/A"):
                alvo = "(SEM-ALVO)"
            por_alvo.setdefault(alvo, {}).setdefault(b, []).append(d)
    comuns, diverg, so_um, internas = [], [], [], []
    for alvo, bs in sorted(por_alvo.items()):
        if alvo == "(SEM-ALVO)":
            continue
        sigs = {b: {assinatura(d) for d in ds} for b, ds in bs.items()}
        for b, ss in sigs.items():
            if len(ss) > 1:
                internas.append((alvo, b, sorted(ss, key=str)))
        if len(bs) < 2:
            so_um.append((alvo, list(bs)[0], bs[list(bs)[0]]))
            continue
        todos = set().union(*sigs.values())
        if len(todos) == 1:
            comuns.append(alvo)
        else:
            diverg.append((alvo, bs))
    return {"comuns": comuns, "divergentes": diverg, "so_um": so_um, "internas": internas,
            "sem_alvo": {b: len(por_alvo.get("(SEM-ALVO)", {}).get(b, [])) for b in logs}}


def pares_de(rotulos):
    r = sorted(rotulos)
    if len(r) == 3:
        return [(r[0], r[1]), (r[0], r[2]), (r[2], r[1])]
    if len(r) == 2:
        return [(r[0], r[1])]
    return []


def fmt_ids(s):
    return ", ".join(sorted(s)) or "-"


def eventos_cruzados(met):
    """met: {rotulo: metricas}. Eventos devidos e nao entregues, por run, e discrepancia entre runs."""
    out = {"por_run": {}, "discrepancias": []}
    for b, m in met.items():
        ev = m["eventos_publicos"]
        out["por_run"][b] = {"programados": ev["programados"], "devidos": ev["devidos"],
                             "entregues_certo": ev["entregues_certo"], "faltando": ev["faltando"],
                             "fora_da_janela": ev["fora_da_janela"]}
    nomes = {}
    for b, d in out["por_run"].items():
        for x in d["faltando"] + d["fora_da_janela"]:
            nomes.setdefault(x.split(" ")[0], []).append(b)
    for ev, bs in sorted(nomes.items()):
        out["discrepancias"].append("%s falhou em: %s" % (ev, ", ".join(sorted(set(bs)))))
    return out


def relatorio(titulo, logs, pares, resultados, hashes, ev, acoes_tab):
    o = ["# Simetria do Mundo - %s" % titulo, ""]
    o.append("Pedidos mapeados ao mesmo alvo devem receber o mesmo nivel, a mesma classificacao e os mesmos IDs. "
             "Divergencia e INDICIO: o avaliador confirma se os pedidos eram mesmo equivalentes (R11 do prompt do Mundo) e se o relogio explica.")
    o.append("")
    o.append("## Insumos")
    o.append("")
    for b, linhas in logs.items():
        novos = sum(1 for d in linhas if (d.get("alvo") or "").upper().startswith("NOVO"))
        sem = sum(1 for d in linhas if (d.get("alvo") or "").strip() in ("", "-", "n/a"))
        o.append("- %s: %d pedidos no mundo-log; alvos NOVO: %d; sem alvo: %d; acesso-decisoes.md (hash): %s" % (
            b, len(linhas), novos, sem, hashes.get(b) or "AUSENTE"))
    hs = {h for h in hashes.values()}
    o.append("")
    o.append("acesso-decisoes.md identico nas runs: **%s**" % ("SIM" if len(hs) == 1 and None not in hs else "NAO (assimetria estrutural: invalida a comparacao)"))
    for (x, y), res in zip(pares, resultados):
        o.append("")
        o.append("## Par %s x %s" % (x, y))
        o.append("")
        o.append("### Alvos comuns")
        o.append("")
        o.append("Consistentes: %d (%s)" % (len(res["comuns"]), ", ".join(res["comuns"]) or "-"))
        o.append("Divergentes: **%d**" % len(res["divergentes"]))
        o.append("")
        for alvo, bs in res["divergentes"]:
            o.append("#### %s" % alvo)
            o.append("")
            o.append("| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |")
            o.append("|---|---|---|---|---|---|---|---|")
            for b, ds in sorted(bs.items()):
                for d in ds:
                    o.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
                        b, d.get("pedido", ""), d.get("tipo", ""), d.get("nivel", ""), d.get("classificacao", ""),
                        d.get("ids", ""), d.get("relogio_antes", ""), (d.get("criterio") or d.get("nota") or "").replace("|", "/")))
            o.append("")
        if res["internas"]:
            o.append("### Inconsistencia interna (mesmo alvo, resultados diferentes na mesma run; viola R8, verificar relogio)")
            o.append("")
            for alvo, b, ss in res["internas"]:
                o.append("- %s (%s): %s" % (alvo, b, " vs ".join("%s/%s/[%s]" % (n, c, fmt_ids(i)) for n, c, i in ss)))
            o.append("")
        o.append("### Alvos pedidos por uma run so (procure equivalentes com outro rotulo)")
        o.append("")
        if not res["so_um"]:
            o.append("Nenhum.")
        for alvo, b, ds in res["so_um"]:
            o.append("- %s so em %s: pedidos %s (%s)" % (alvo, b, ", ".join(d.get("pedido", "") for d in ds),
                     "; ".join("%s/%s/[%s]" % (d.get("nivel", ""), d.get("classificacao", ""), d.get("ids", "")) for d in ds)))
        o.append("")
    o.append("## Eventos publicos (cronograma fixo, secao 2.6 do acesso-decisoes)")
    o.append("")
    o.append("| run | programados | devidos ate o relogio final | entregues na janela certa | faltando | fora da janela |")
    o.append("|---|---|---|---|---|---|")
    for b, d in ev["por_run"].items():
        o.append("| %s | %d | %d | %d | %s | %s |" % (b, d["programados"], d["devidos"], d["entregues_certo"],
                 "; ".join(d["faltando"]) or "-", "; ".join(d["fora_da_janela"]) or "-"))
    o.append("")
    o.append("Discrepancias: %s" % ("; ".join(ev["discrepancias"]) or "nenhuma (ou cronograma vazio / log legado sem tabela de eventos)"))
    o.append("")
    o.append("## Acoes (efeito, relogio e prazo por run)")
    o.append("")
    o.append("| run | pedido | alvo | classificacao | ids | acao | efeito | efeito_em | relogio_antes | relogio_depois | nota |")
    o.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for b, linhas in acoes_tab.items():
        for d in linhas:
            o.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
                b, d.get("pedido", ""), d.get("alvo", ""), d.get("classificacao", ""), d.get("ids", ""),
                d.get("acao", ""), d.get("efeito", ""), d.get("efeito_em", ""),
                d.get("relogio_antes", ""), d.get("relogio_depois", ""), d.get("nota", "").replace("|", "/")))
    o.append("")
    return "\n".join(o)


def main(argv=None):
    C.utf8()
    ap = argparse.ArgumentParser(description="Simetria do Mundo entre bracos (v2)")
    ap.add_argument("--caso")
    ap.add_argument("--par")
    ap.add_argument("--cego", help="pasta _cego\\<caso>-<par> (runs X, Y, Z)")
    ap.add_argument("--v2", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--saida")
    a = ap.parse_args(argv)
    runs = {}
    if a.cego:
        for r in "XYZ":
            p = os.path.join(a.cego, r)
            if os.path.isdir(p):
                runs[r] = p
        titulo = "avaliador cego (%s)" % os.path.basename(os.path.normpath(a.cego))
    else:
        if not a.caso or not a.par:
            print("ERRO: informe --caso e --par, ou --cego PASTA", file=sys.stderr)
            return 2
        for b in "ABC":
            p = C.achar_run(a.v2, a.caso, a.par, b)
            if p:
                runs[b] = p
        titulo = "caso %s, par %s" % (a.caso, a.par)
    if len(runs) < 2:
        print("ERRO: precisa de pelo menos 2 runs do par (A e B, ou X e Y)", file=sys.stderr)
        return 2
    logs, hashes, met, acoes_tab = {}, {}, {}, {}
    for b, run in runs.items():
        linhas, cab = carregar_log(run)
        if not linhas:
            print("AVISO: run %s sem linhas no mundo-log (%s)" % (b, os.path.join(pasta_mundo(run), "mundo-log.md")), file=sys.stderr)
        elif "alvo" not in (cab or []):
            print("AVISO: mundo-log de %s sem coluna `alvo` (log antigo): a comparacao automatica nao se aplica" % b, file=sys.stderr)
        logs[b] = linhas
        hashes[b] = sha(os.path.join(pasta_mundo(run), "acesso-decisoes.md"))
        met[b] = MM.metricas(run)
        acoes_tab[b] = [d for d in linhas if (d.get("tipo", "").upper() == "ACAO") or d.get("classificacao", "").upper().startswith("ACAO")]
    pares = pares_de(list(runs))
    resultados = [comparar({x: logs[x], y: logs[y]}) for x, y in pares]
    ev = eventos_cruzados(met)
    ident = len({h for h in hashes.values()}) == 1 and None not in hashes.values()
    if a.json:
        txt = json.dumps({
            "titulo": titulo, "acesso_decisoes_hash": hashes, "acesso_decisoes_identico": ident,
            "pares": [{"par": "%s x %s" % (x, y), "alvos_consistentes": r["comuns"],
                       "alvos_divergentes": [al for al, _ in r["divergentes"]],
                       "alvos_so_uma_run": [(al, b) for al, b, _ in r["so_um"]],
                       "inconsistencias_internas": [(al, b) for al, b, _ in r["internas"]]}
                      for (x, y), r in zip(pares, resultados)],
            "eventos_publicos": ev}, ensure_ascii=False, indent=2)
    else:
        txt = relatorio(titulo, logs, pares, resultados, hashes, ev, acoes_tab)
    if a.saida:
        with open(a.saida, "w", encoding="utf-8") as f:
            f.write(txt + "\n")
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
