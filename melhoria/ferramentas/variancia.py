#!/usr/bin/env python3
"""Variancia e diferenca A-B do loop de melhoria, Fase 2 (melhoria\\LOOP.md secao 8). Somente biblioteca padrao.

Le melhoria\\placar.csv (runs dos ciclos: braco A, rep 1, run = 30+ciclo, ex. ciclo 3 = 33-A) e melhoria\\placar-fase2.csv
(colunas ciclo,caso,braco,rep,run,versao,problema_pct,solucao_pct,rodadas,pedidos,observacao) e imprime, por caso e braco e por metrica
(problema_pct, solucao_pct): n, media, desvio-padrao amostral, min, max, media+-dp/raiz(n); depois a diferenca A-B por caso e a agregada
(media das diferencas dos casos +- dp/raiz(k)). "n insuficiente" quando n < 3 em um grupo (ou B com n < 2, ou menos de 3 casos na agregada).

Uso:
  python variancia.py [--dir DIR] [--metrica problema|solucao|ambas] [--versao F5] [--caso C] [--sem-ciclo] [--todos-casos]
    --versao V       so linhas com essa versao da ferramenta (ex.: F5 exclui a 33-A, que foi F4); sem o filtro, grupos com versoes misturadas sao avisados
    --ciclo-f2 C     so as linhas de placar-fase2.csv com ciclo C (R3 = R3 enxuto, avaliador corrigido; F2 = campanha original)
    --sem-ciclo      ignora placar.csv (so as runs da Fase 2)
    --todos-casos    inclui no placar.csv os casos que nao tem linha na Fase 2 (padrao: so os casos da campanha)
  Registro de linhas: loop_util.py registrar-f2 (usa registrar_f2 deste modulo).
Tabela de ids de run (par/braco/rep): testes-mercado\\v2\\ferramentas\\_comum.py (FASE2_IDS); resumo em melhoria\\LOOP.md secao 8.
"""
import argparse
import csv
import importlib.util
import io
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)  # melhoria\
COLUNAS_F2 = ["ciclo", "caso", "braco", "rep", "run", "versao", "problema_pct", "solucao_pct", "rodadas", "pedidos", "observacao"]
MIN_N = 3
METRICAS = {"problema": "problema_pct", "solucao": "solucao_pct"}


# ------------------------------------------------------------------ utilitarios
def num(s):
    s = (str(s) if s is not None else "").strip().replace("%", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def fmt(x, casas=1):
    return "n/a" if x is None else ("%.*f" % (casas, x))


def pasta(a_dir=None):
    return os.path.abspath(a_dir or os.environ.get("LOOP_DIR") or RAIZ)


def ler_csv(p):
    if not os.path.isfile(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        txt = f.read().replace("\r\n", "\n")
    return [{k: (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(io.StringIO(txt))]


def tabela_ids():
    """FASE2_IDS de _comum.py (fonte unica); None se o harness nao for achado (a validacao de ids e entao dispensada)."""
    alvo = os.path.join(os.path.dirname(RAIZ), "testes-mercado", "v2", "ferramentas", "_comum.py")
    if not os.path.isfile(alvo):
        return None
    spec = importlib.util.spec_from_file_location("_comum_fase2", alvo)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return dict(mod.FASE2_IDS)


# ------------------------------------------------------------------ placar-fase2.csv
def ler_placar_f2(d):
    rows = ler_csv(os.path.join(d, "placar-fase2.csv"))
    return [{c: r.get(c, "") for c in COLUNAS_F2} for r in rows if r.get("run")]


def gravar_placar_f2(d, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(COLUNAS_F2)
    for r in rows:
        w.writerow([r.get(c, "") for c in COLUNAS_F2])
    with open(os.path.join(d, "placar-fase2.csv"), "w", encoding="utf-8", newline="") as f:
        f.write(buf.getvalue())


def registrar_f2(d, run, caso, versao, problema, solucao, rodadas="", pedidos="", observacao="", substituir=False, ciclo="F2", tabela="auto"):
    """Acrescenta (ou substitui) a linha da run em placar-fase2.csv. braco e rep vem da tabela de ids. Retorna a linha."""
    tab = tabela_ids() if tabela == "auto" else tabela
    p, s = num(problema), num(solucao)
    for nome, v in (("problema", p), ("solucao", s)):
        if v is None or not (0 <= v <= 100):
            raise SystemExit("ERRO: --%s deve ser um numero 0-100 (recebido: %r)" % (nome, problema if nome == "problema" else solucao))
    if not versao:
        raise SystemExit("ERRO: --versao e obrigatoria (ex.: F5)")
    braco, rep = run[-1:] if run[-2:-1] == "-" else "", None
    if tab is not None:
        info = tab.get(run)
        if not info:
            raise SystemExit("ERRO: run %r fora da tabela da Fase 2 (ids: %s). Runs dos ciclos (31..37-A) vao em placar.csv via `registrar`."
                             % (run, ", ".join(sorted(tab))))
        if info[0] and caso and info[0] != caso:
            raise SystemExit("ERRO: a run %s pertence ao caso %s na tabela (recebido: %s)" % (run, info[0], caso))
        caso = caso or info[0]
        braco, rep = info[1], info[2]
    if not caso:
        raise SystemExit("ERRO: --caso e obrigatorio (a tabela nao fixa o caso desta run)")
    if rep is None:
        raise SystemExit("ERRO: sem a tabela de ids nao e possivel inferir a repeticao de %s" % run)
    rows = ler_placar_f2(d)
    # chave = (run, ciclo): a reavaliacao cega do R3 enxuto (ciclo "R3") convive com a nota antiga da mesma run (ciclo "F2")
    if any(r["run"] == run and r["ciclo"] == str(ciclo) for r in rows):
        if not substituir:
            raise SystemExit("ERRO: run %s (ciclo %s) ja registrada em placar-fase2.csv (use --substituir)" % (run, ciclo))
        rows = [r for r in rows if not (r["run"] == run and r["ciclo"] == str(ciclo))]
    nova = {"ciclo": str(ciclo), "caso": caso, "braco": braco, "rep": str(rep), "run": run, "versao": versao,
            "problema_pct": fmt(p).rstrip("0").rstrip("."), "solucao_pct": fmt(s).rstrip("0").rstrip("."),
            "rodadas": str(rodadas or ""), "pedidos": str(pedidos or ""), "observacao": observacao or ""}
    rows.append(nova)
    rows.sort(key=lambda r: (r["caso"], r["braco"], num(r["rep"]) or 0, r["ciclo"]))
    gravar_placar_f2(d, rows)
    return nova


# ------------------------------------------------------------------ carga de pontos
def carregar_pontos(d, incluir_ciclo=True, todos_casos=False, versao=None, ciclo_f2=None):
    """Lista de dicts {caso, braco, rep, run, versao, problema_pct, solucao_pct, origem} (so linhas com os dois numeros).

    ciclo_f2: so as linhas de placar-fase2.csv com esse valor na coluna `ciclo` (ex.: "R3" = dados do R3 enxuto, avaliador corrigido;
    "F2" = campanha original). versao: o filtro vale so para o braco A; o braco B (controle) nao usa a ferramenta e passa sempre."""
    pts = []
    f2 = ler_placar_f2(d)
    if ciclo_f2:
        f2 = [r for r in f2 if r["ciclo"] == ciclo_f2]
    casos_f2 = {r["caso"] for r in f2}
    for r in f2:
        pts.append({"caso": r["caso"], "braco": r["braco"], "rep": r["rep"], "run": r["run"], "versao": r["versao"],
                    "problema_pct": num(r["problema_pct"]), "solucao_pct": num(r["solucao_pct"]), "origem": "fase2"})
    if incluir_ciclo:
        for r in ler_csv(os.path.join(d, "placar.csv")):
            if r.get("decisao") == "invalido" or not (r.get("ciclo") or "").strip().isdigit():
                continue
            if not todos_casos and r.get("caso") not in casos_f2:
                continue
            pts.append({"caso": r["caso"], "braco": "A", "rep": "1", "run": "%d-A" % (30 + int(r["ciclo"])), "versao": r.get("versao", ""),
                        "problema_pct": num(r.get("problema_pct")), "solucao_pct": num(r.get("solucao_pct")), "origem": "ciclo"})
    if versao:
        pts = [p for p in pts if p["braco"] == "B" or p["versao"] == versao]
    return pts


# ------------------------------------------------------------------ estatistica
def estat(vals):
    n = len(vals)
    if n == 0:
        return {"n": 0, "media": None, "dp": None, "min": None, "max": None, "sem": None}
    m = sum(vals) / n
    dp = math.sqrt(sum((v - m) ** 2 for v in vals) / (n - 1)) if n >= 2 else None
    return {"n": n, "media": m, "dp": dp, "min": min(vals), "max": max(vals), "sem": (dp / math.sqrt(n)) if dp is not None else None}


def agrupar(pts, chave):
    g = {}
    for p in pts:
        if p[chave] is not None:
            g.setdefault((p["caso"], p["braco"]), []).append(p)
    return g


def diferenca(ea, eb):
    """A-B por caso: (dif, erro_padrao|None, aviso). Erro = sqrt(sdA^2/nA + sdB^2/nB); com B n=1 so a parte do A (aviso)."""
    if not ea["n"] or not eb["n"]:
        return None, None, "falta braco"
    dif = ea["media"] - eb["media"]
    termos, aviso = [], []
    if ea["dp"] is not None:
        termos.append(ea["dp"] ** 2 / ea["n"])
    if eb["dp"] is not None:
        termos.append(eb["dp"] ** 2 / eb["n"])
    se = math.sqrt(sum(termos)) if termos else None
    if ea["n"] < MIN_N:
        aviso.append("n insuficiente (A n=%d<%d)" % (ea["n"], MIN_N))
    if eb["n"] < 2:
        aviso.append("n insuficiente (B n=%d: sem dp)" % eb["n"])
    elif eb["n"] < MIN_N:
        aviso.append("n insuficiente (B n=%d<%d)" % (eb["n"], MIN_N))
    return dif, se, "; ".join(aviso)


def relatorio(pts, metricas):
    out = []
    for nome in metricas:
        chave = METRICAS[nome]
        out.append("== %s ==" % chave)
        g = agrupar(pts, chave)
        out.append("%-22s %-5s %3s %7s %7s %7s %7s  %-16s %s" % ("caso", "braco", "n", "media", "dp", "min", "max", "media+-dp/rn", "runs / aviso"))
        est = {}
        for (caso, braco), lst in sorted(g.items()):
            e = estat([p[chave] for p in lst])
            est[(caso, braco)] = e
            avisos = []
            if e["n"] < MIN_N:
                avisos.append("n insuficiente (n=%d<%d)" % (e["n"], MIN_N))
            vers = sorted({p["versao"] for p in lst})
            if len(vers) > 1:
                avisos.append("versoes mistas: %s" % "/".join(vers))
            out.append("%-22s %-5s %3d %7s %7s %7s %7s  %-16s %s" % (
                caso, braco, e["n"], fmt(e["media"]), fmt(e["dp"]), fmt(e["min"]), fmt(e["max"]),
                "%s+-%s" % (fmt(e["media"]), fmt(e["sem"])) if e["sem"] is not None else "%s+-n/a" % fmt(e["media"]),
                ",".join(p["run"] for p in lst) + ("  [" + "; ".join(avisos) + "]" if avisos else "")))
        casos = sorted({c for c, _ in est})
        difs = []
        out.append("-- diferenca A-B (pontos percentuais; erro = sqrt(dpA^2/nA + dpB^2/nB)) --")
        tem_b = False
        for caso in casos:
            ea, eb = est.get((caso, "A")), est.get((caso, "B"))
            if not ea or not eb:
                continue
            tem_b = True
            dif, se, av = diferenca(ea, eb)
            if dif is not None:
                difs.append(dif)
            out.append("%-22s A-B = %s%s%s" % (caso, ("%+.1f" % dif) if dif is not None else "n/a",
                                               (" +- %.1f" % se) if se is not None else " +- n/a", ("  [" + av + "]") if av else ""))
        if not tem_b:
            out.append("(sem runs de controle B registradas)")
        else:
            ed = estat(difs)
            av = "" if ed["n"] >= MIN_N else "  [n insuficiente: %d caso(s) com A e B, minimo %d]" % (ed["n"], MIN_N)
            out.append("%-22s A-B = %s +- %s  (media das diferencas dos casos, dp/raiz(k), k=%d)%s" % (
                "AGREGADO", ("%+.1f" % ed["media"]) if ed["media"] is not None else "n/a", fmt(ed["sem"]), ed["n"], av))
        out.append("")
    return "\n".join(out)


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Variancia e diferenca A-B (Fase 2 do loop de melhoria)")
    ap.add_argument("--dir", help="pasta melhoria\\ (padrao: pai de ferramentas\\ ou env LOOP_DIR)")
    ap.add_argument("--metrica", choices=("problema", "solucao", "ambas"), default="ambas")
    ap.add_argument("--versao", help="so linhas dessa versao da ferramenta (ex.: F5)")
    ap.add_argument("--caso", help="so este caso (ex.: takata-airbag)")
    ap.add_argument("--ciclo-f2", help="so as linhas de placar-fase2.csv com este ciclo (R3 = R3 enxuto; F2 = campanha original)")
    ap.add_argument("--sem-ciclo", action="store_true", help="ignora placar.csv")
    ap.add_argument("--todos-casos", action="store_true", help="inclui casos do placar.csv sem linha na Fase 2")
    a = ap.parse_args(argv)
    d = pasta(a.dir)
    pts = carregar_pontos(d, not a.sem_ciclo, a.todos_casos, a.versao, a.ciclo_f2)
    if a.caso:
        pts = [p for p in pts if p["caso"] == a.caso]
    if not pts:
        print("Sem pontos (placar-fase2.csv vazio ou filtros excluem tudo).")
        return 0
    metr = ["problema", "solucao"] if a.metrica == "ambas" else [a.metrica]
    print("pontos: %d (fase2=%d, ciclos=%d)%s" % (len(pts), sum(1 for p in pts if p["origem"] == "fase2"), sum(1 for p in pts if p["origem"] == "ciclo"),
                                                 "  filtro versao=%s" % a.versao if a.versao else ""))
    print(relatorio(pts, metr))
    return 0


if __name__ == "__main__":
    sys.exit(main())
