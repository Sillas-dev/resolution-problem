#!/usr/bin/env python3
"""Utilitario do loop de melhoria continua (melhoria\\LOOP.md). Somente biblioteca padrao.

Subcomandos (todos aceitam --dir DIR ou env LOOP_DIR para apontar outra pasta melhoria\\; padrao: pai de ferramentas\\):
  estado                 imprime ciclo, caso, passo, versao, ultima acao, PROXIMA ACAO, pendencias e a regra de parada.
  registrar              acrescenta uma linha em placar.csv (e regenera a tabela de historico em ESTADO.md):
                         --ciclo N --caso C --versao V --problema P --solucao S [--rodadas R] [--pedidos Q]
                         [--mudanca ID|-] --decisao implementar|descartar|nenhuma|invalido [--substituir]
                         invalido = ciclo sem avaliacao confiavel (conta como ciclo gasto, nao entra nas medias).
  parada                 calcula a regra de parada sobre placar.csv; 1a linha = CONTINUAR | PARAR + motivo.
                         Saida 0 = CONTINUAR, 10 = PARAR.
  registrar-f2           Fase 2 (LOOP.md secao 8): acrescenta a linha de uma run de repeticao/controle em placar-fase2.csv:
                         --run 41-A [--caso C] --versao V --problema P --solucao S [--rodadas R] [--pedidos Q] [--observacao T] [--substituir]
                         (braco e rep vem da tabela de ids em testes-mercado\\v2\\ferramentas\\_comum.py; estatistica: variancia.py).
  avancar                passo+1 em ESTADO.md; depois do passo 7: se a regra de parada manda parar, status=PARADO;
                         senao ciclo+1, passo=1 e caso = proximo da fila. Opcoes: --acao TEXTO --pendencias TEXTO
                         --versao TEXTO --passo N (forca o passo) --caso C (forca o caso).
                         --fase2 avanca o passo da Fase 2 (chave fase2_passo do ESTADO.md; 1..5, depois `concluido`) em vez do passo do ciclo.

Fase 2: o ESTADO.md pode trazer `max_ciclos: 7` (limite de ciclos da regra de parada; padrao 5) e `meta_encerra: nao` (a meta 90/80 deixa de
encerrar o loop: a Fase 2 termina pelo limite de ciclos, LOOP.md secao 8). Sem essas chaves o comportamento e o de sempre.

Regra de parada (LOOP.md secao 3): meta = media das ULTIMAS 3 avaliacoes validas >= 90% (problema) E >= 80% (solucao),
com >= 3 ciclos validos; se a versao da ferramenta mudou dentro da janela, a avaliacao mais recente (versao vigente)
tambem precisa estar nas metas. Ou 5 ciclos concluidos (linhas distintas no placar, validas ou nao), o que vier primeiro.
"""
import argparse
import csv
import io
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)

META_PROBLEMA = 90.0
META_SOLUCAO = 80.0
JANELA = 3
MIN_CICLOS_META = 3
MAX_CICLOS = 5
COLUNAS = ["ciclo", "caso", "versao", "problema_pct", "solucao_pct", "rodadas", "pedidos", "mudanca_aplicada", "decisao"]
DECISOES = ("implementar", "descartar", "nenhuma", "invalido")
M_INI, M_FIM = "<!-- ESTADO -->", "<!-- /ESTADO -->"
H_INI, H_FIM = "<!-- HISTORICO -->", "<!-- /HISTORICO -->"

PASSOS = {
    1: "Teste curto do caso {caso}: `run_util.py init --caso {caso} --run {par}-A --curto`, render engenheiro-A e mundo, rodar ate FIM (max. 4 rodadas nos ciclos 1-2; 5 do ciclo 3 em diante).",
    2: "Validacao: `run_util.py render --caso {caso} --par {par} --papel avaliador` e lancar o avaliador cego (modo curto) -> problema_pct e solucao_pct.",
    3: "Analise: atribuir cada perda de nota a ferramenta, a Mundo/protocolo ou a ruido (LOOP.md passo 3).",
    4: "Decisao: implementar UMA mudanca isolada (backup, hash, teste unitario, CHANGELOG) ou descartar com motivo; depois `loop_util.py registrar`.",
    5: "Licoes: acrescentar linhas (licao | evidencia | acao) em docs\\LICOES-APRENDIDAS.md.",
    6: "Documentacao: VALIDACAO.md (linha do ciclo), FERRAMENTA.md (se a ferramenta mudou), PROCESSO-DE-MELHORIA.md se o processo mudou.",
    7: "Parada: `loop_util.py parada`; depois `loop_util.py avancar` (proximo ciclo ou PARADO).",
}


# ------------------------------------------------------------------ utilitarios
def pasta(a):
    return os.path.abspath(a.dir or os.environ.get("LOOP_DIR") or RAIZ)


def num(s):
    """'92', '92,5', '92.5', '92%' -> float; vazio/invalido -> None."""
    s = (s or "").strip().replace("%", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def fmt(x):
    return "n/a" if x is None else ("%.1f" % x).rstrip("0").rstrip(".")


def ler(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


def gravar(p, txt):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(txt)


# ------------------------------------------------------------------ placar
def ler_placar(d):
    p = os.path.join(d, "placar.csv")
    if not os.path.isfile(p):
        return []
    txt = ler(p).replace("\r\n", "\n")
    rows = []
    for r in csv.DictReader(io.StringIO(txt)):
        if not (r.get("ciclo") or "").strip():
            continue
        rows.append({c: (r.get(c) or "").strip() for c in COLUNAS})
    return sorted(rows, key=lambda r: (num(r["ciclo"]) or 0))


def gravar_placar(d, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(COLUNAS)
    for r in rows:
        w.writerow([r.get(c, "") for c in COLUNAS])
    gravar(os.path.join(d, "placar.csv"), buf.getvalue())


def validas(rows):
    out = []
    for r in rows:
        if r["decisao"] == "invalido":
            continue
        p, s = num(r["problema_pct"]), num(r["solucao_pct"])
        if p is not None and s is not None:
            out.append(dict(r, p=p, s=s))
    return out


F2_PASSOS = {
    1: "Fase 2, passo 1: campanha de repeticoes do caso ariane-5-voo-501 (ids 41-A, 44-A, 47-B): init --curto, render, conduzir (max. 2 runs em paralelo), avaliador cego por par, conferir-c4, registrar-f2.",
    2: "Fase 2, passo 2: campanha de repeticoes do caso takata-airbag (ids 42-A, 45-A, 48-B), mesmo roteiro.",
    3: "Fase 2, passo 3: campanha de repeticoes do caso gimli-glider-1983 (ids 43-A, 46-A, 49-B), mesmo roteiro.",
    4: "Fase 2, passo 4: analise da campanha: `variancia.py` (--versao F5 e sem filtro), `conferir-c4` das 9 runs, perdas recorrentes de tecnica/pedido formal; decidir o ajuste (uma mudanca isolada, F6) ou nenhum.",
    5: "Fase 2, passo 5: ajuste isolado da tecnica (backup em ferramenta-versoes, hashes, CHANGELOG, teste) ou descarte; depois `avancar` para o ciclo 6 (caso novo, F6) e o ciclo 7.",
}


def limites_parada(d):
    """(max_ciclos, meta_encerra) do ESTADO.md (chaves max_ciclos / meta_encerra); padrao (MAX_CICLOS, True)."""
    try:
        _, kv, _ = ler_estado(d)
    except SystemExit:
        return MAX_CICLOS, True
    mx = int(num(kv.get("max_ciclos")) or MAX_CICLOS)
    return mx, kv.get("meta_encerra", "sim").strip().lower() not in ("nao", "n\u00e3o", "no", "false")


def calcular_parada(rows, max_ciclos=MAX_CICLOS, meta_encerra=True):
    """Retorna dict: parar(bool), motivo, e as metricas usadas."""
    v = validas(rows)
    ciclos = len({r["ciclo"] for r in rows})
    janela = v[-JANELA:]
    info = {"ciclos": ciclos, "validos": len(v), "janela": [r["ciclo"] for r in janela],
            "media_problema": None, "media_solucao": None, "versao_vigente": None, "media_versao_vigente": None}
    if v:
        vig = v[-1]["versao"]
        info["versao_vigente"] = vig
        da_vig = [r for r in v if r["versao"] == vig]
        info["media_versao_vigente"] = (sum(r["p"] for r in da_vig) / len(da_vig), sum(r["s"] for r in da_vig) / len(da_vig), len(da_vig))
    if len(janela) >= JANELA and len(v) >= MIN_CICLOS_META:
        mp = sum(r["p"] for r in janela) / len(janela)
        ms = sum(r["s"] for r in janela) / len(janela)
        info["media_problema"], info["media_solucao"] = mp, ms
        meta = mp >= META_PROBLEMA and ms >= META_SOLUCAO
        mudou_versao = len({r["versao"] for r in janela}) > 1
        ultima_ok = janela[-1]["p"] >= META_PROBLEMA and janela[-1]["s"] >= META_SOLUCAO
        if meta and meta_encerra and (not mudou_versao or ultima_ok):
            info.update(parar=True, motivo="meta atingida: media das ultimas %d avaliacoes (ciclos %s) = problema %s%% (>= %s) e solucao %s%% (>= %s)"
                        % (JANELA, ",".join(info["janela"]), fmt(mp), fmt(META_PROBLEMA), fmt(ms), fmt(META_SOLUCAO)))
            return info
        if meta and meta_encerra and mudou_versao and not ultima_ok:
            info["nota"] = "medias na meta, mas a versao mudou na janela e a avaliacao mais recente (%s) esta abaixo da meta" % janela[-1]["ciclo"]
    if ciclos >= max_ciclos:
        info.update(parar=True, motivo="%d ciclos concluidos (limite %d)%s; medias da janela: problema %s%%, solucao %s%%"
                    % (ciclos, max_ciclos, " sem atingir a meta" if meta_encerra else " (meta nao encerra: Fase 2)",
                       fmt(info["media_problema"]), fmt(info["media_solucao"])))
        return info
    if len(v) < MIN_CICLOS_META:
        faltam = MIN_CICLOS_META - len(v)
        motivo = "meta so e avaliada com >= %d avaliacoes validas (tem %d; faltam %d); ciclos concluidos %d/%d" % (MIN_CICLOS_META, len(v), faltam, ciclos, max_ciclos)
    else:
        motivo = "medias da janela (ciclos %s): problema %s%% (meta %s), solucao %s%% (meta %s); ciclos concluidos %d/%d" % (
            ",".join(info["janela"]), fmt(info["media_problema"]), fmt(META_PROBLEMA), fmt(info["media_solucao"]), fmt(META_SOLUCAO), ciclos, max_ciclos)
        if info.get("nota"):
            motivo += "; " + info["nota"]
    info.update(parar=False, motivo=motivo)
    return info


def linha_parada(info):
    s = ("PARAR | " if info["parar"] else "CONTINUAR | ") + info["motivo"]
    mv = info.get("media_versao_vigente")
    det = "ciclos=%d validos=%d janela=[%s] media_problema=%s media_solucao=%s" % (
        info["ciclos"], info["validos"], ",".join(info["janela"]), fmt(info["media_problema"]), fmt(info["media_solucao"]))
    if mv:
        det += " versao_vigente=%s (n=%d: problema %s%%, solucao %s%%)" % (info["versao_vigente"], mv[2], fmt(mv[0]), fmt(mv[1]))
    return s + "\n" + det


# ------------------------------------------------------------------ ESTADO.md
def ler_estado(d):
    p = os.path.join(d, "ESTADO.md")
    if not os.path.isfile(p):
        raise SystemExit("ERRO: %s nao existe" % p)
    txt = ler(p)
    if M_INI not in txt or M_FIM not in txt:
        raise SystemExit("ERRO: ESTADO.md sem o bloco %s ... %s" % (M_INI, M_FIM))
    bloco = txt.split(M_INI, 1)[1].split(M_FIM, 1)[0]
    kv, ordem = {}, []
    for lin in bloco.splitlines():
        m = re.match(r"^([a-z0-9_]+):\s*(.*?)\s*$", lin)
        if m:
            kv[m.group(1)] = m.group(2)
            ordem.append(m.group(1))
    return txt, kv, ordem


def gravar_estado(d, txt, kv, ordem):
    chaves = ordem + [k for k in kv if k not in ordem]
    bloco = "\n" + "\n".join("%s: %s" % (k, kv[k]) for k in chaves) + "\n"
    pre, resto = txt.split(M_INI, 1)
    pos = resto.split(M_FIM, 1)[1]
    gravar(os.path.join(d, "ESTADO.md"), pre + M_INI + bloco + M_FIM + pos)


def regenerar_historico(d):
    p = os.path.join(d, "ESTADO.md")
    txt = ler(p)
    if H_INI not in txt or H_FIM not in txt:
        return
    linhas = ["", "| Ciclo | Caso | Versao | Problema % | Solucao % | Rodadas | Pedidos | Mudanca | Decisao |", "|---|---|---|---|---|---|---|---|---|"]
    for r in ler_placar(d):
        linhas.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % tuple(r[c] or "-" for c in COLUNAS))
    if len(linhas) == 3:
        linhas.append("| (nenhum ciclo concluido) | | | | | | | | |")
    pre, resto = txt.split(H_INI, 1)
    pos = resto.split(H_FIM, 1)[1]
    gravar(p, pre + H_INI + "\n".join(linhas) + "\n" + H_FIM + pos)


def par_do_ciclo(ciclo):
    return 30 + int(ciclo)


def proxima_acao(kv):
    if kv.get("status", "").startswith("PARADO"):
        return "Loop encerrado: ler `loop_util.py parada`, consolidar o resumo final em docs\\VALIDACAO.md secao 12 e avisar o usuario."
    f2 = int(num(kv.get("fase2_passo")) or 0)
    if f2 in F2_PASSOS:
        return F2_PASSOS[f2]
    passo = int(num(kv.get("passo")) or 1)
    return PASSOS[min(max(passo, 1), 7)].format(caso=kv.get("caso", "?"), par=par_do_ciclo(num(kv.get("ciclo")) or 1))


def fila_de(kv):
    return [x.strip() for x in kv.get("fila", "").split("|") if x.strip()]


# ------------------------------------------------------------------ subcomandos
def cmd_estado(a):
    d = pasta(a)
    _, kv, _ = ler_estado(d)
    mx, meta_enc = limites_parada(d)
    info = calcular_parada(ler_placar(d), mx, meta_enc)
    print("CICLO %s/%d | caso=%s | passo %s/7 | status=%s" % (kv.get("ciclo", "?"), mx, kv.get("caso", "?"), kv.get("passo", "?"), kv.get("status", "?")))
    if kv.get("fase2_passo"):
        print("FASE 2: passo %s | runs planejadas: %s" % (kv.get("fase2_passo"), kv.get("fase2_runs", "-")))
    print("versao: %s" % kv.get("versao", "?"))
    print("ultima_acao: %s" % kv.get("ultima_acao", "-"))
    f2_ativo = int(num(kv.get("fase2_passo")) or 0) in F2_PASSOS
    print("PROXIMA ACAO: %s" % (proxima_acao(kv) if f2_ativo else (kv.get("proxima_acao") or proxima_acao(kv))))
    print("pendencias: %s" % kv.get("pendencias", "nenhuma"))
    print("parada: %s" % linha_parada(info).replace("\n", "\n        "))
    return 0


def cmd_parada(a):
    mx, meta_enc = limites_parada(pasta(a))
    info = calcular_parada(ler_placar(pasta(a)), mx, meta_enc)
    print(linha_parada(info))
    return 10 if info["parar"] else 0


def cmd_registrar(a):
    d = pasta(a)
    if a.decisao not in DECISOES:
        raise SystemExit("ERRO: --decisao deve ser uma de %s" % ", ".join(DECISOES))
    p, s = num(a.problema), num(a.solucao)
    if a.decisao != "invalido":
        for nome, v in (("problema", p), ("solucao", s)):
            if v is None or not (0 <= v <= 100):
                raise SystemExit("ERRO: --%s deve ser um numero 0-100 (recebido: %r)" % (nome, getattr(a, nome)))
    rows = ler_placar(d)
    if any(r["ciclo"] == str(a.ciclo) for r in rows):
        if not a.substituir:
            raise SystemExit("ERRO: ciclo %s ja registrado em placar.csv (use --substituir)" % a.ciclo)
        rows = [r for r in rows if r["ciclo"] != str(a.ciclo)]
    rows.append({"ciclo": str(a.ciclo), "caso": a.caso, "versao": a.versao, "problema_pct": fmt(p) if p is not None else "",
                 "solucao_pct": fmt(s) if s is not None else "", "rodadas": str(a.rodadas or ""), "pedidos": str(a.pedidos or ""),
                 "mudanca_aplicada": a.mudanca or "-", "decisao": a.decisao})
    rows.sort(key=lambda r: (num(r["ciclo"]) or 0))
    gravar_placar(d, rows)
    regenerar_historico(d)
    print("OK: ciclo %s registrado (%d linha(s) no placar)" % (a.ciclo, len(rows)))
    print(linha_parada(calcular_parada(rows, *limites_parada(d))).splitlines()[0])
    return 0


def cmd_registrar_f2(a):
    d = pasta(a)
    try:
        import variancia as V
    except ImportError:
        sys.path.insert(0, AQUI)
        import variancia as V
    r = V.registrar_f2(d, a.run, a.caso, a.versao, a.problema, a.solucao, a.rodadas, a.pedidos, a.observacao, a.substituir, ciclo=a.ciclo)
    n = len(V.ler_placar_f2(d))
    print("OK: %s registrada (caso %s, braco %s, rep %s; %d linha(s) em placar-fase2.csv)" % (r["run"], r["caso"], r["braco"], r["rep"], n))
    return 0


def cmd_avancar(a):
    d = pasta(a)
    txt, kv, ordem = ler_estado(d)
    if a.acao:
        kv["ultima_acao"] = a.acao
    if a.pendencias is not None:
        kv["pendencias"] = a.pendencias
    if getattr(a, "fase2", False):
        f2 = int(num(kv.get("fase2_passo")) or 0)
        if f2 not in F2_PASSOS:
            raise SystemExit("ERRO: o ESTADO.md nao esta em passo da Fase 2 (fase2_passo=%r)" % kv.get("fase2_passo"))
        kv["fase2_passo"] = str(f2 + 1) if f2 < max(F2_PASSOS) else "concluido"
        kv["proxima_acao"] = proxima_acao(kv) if kv["fase2_passo"] != "concluido" else PASSOS[1].format(caso=kv.get("caso", "?"), par=par_do_ciclo((num(kv.get("ciclo")) or 0) + 1))
        gravar_estado(d, txt, kv, ordem)
        print("OK: fase2_passo=%s" % kv["fase2_passo"])
        print("PROXIMA ACAO: " + kv["proxima_acao"])
        return 0
    if a.versao:
        kv["versao"] = a.versao
    if a.caso:
        kv["caso"] = a.caso
    passo = int(num(kv.get("passo")) or 1)
    if kv.get("status", "").startswith("PARADO") and a.passo is None:
        print("INFO: loop ja esta PARADO; nada a avancar")
        return 0
    if a.passo is not None:
        if not 1 <= a.passo <= 7:
            raise SystemExit("ERRO: --passo deve ser 1..7")
        kv["passo"] = str(a.passo)
    elif passo < 7:
        kv["passo"] = str(passo + 1)
    else:
        info = calcular_parada(ler_placar(d), *limites_parada(d))
        if info["parar"]:
            kv["status"] = "PARADO"
            kv["passo"] = "7"
            kv["ultima_acao"] = (a.acao or "ciclo %s concluido" % kv.get("ciclo")) + " | " + info["motivo"]
        else:
            ciclo = int(num(kv.get("ciclo")) or 1) + 1
            kv["ciclo"] = str(ciclo)
            kv["passo"] = "1"
            fila = fila_de(kv)
            if not a.caso and ciclo <= len(fila):
                kv["caso"] = fila[ciclo - 1]
    kv["proxima_acao"] = proxima_acao(kv)
    gravar_estado(d, txt, kv, ordem)
    print("OK: ciclo %s passo %s status=%s caso=%s" % (kv.get("ciclo"), kv.get("passo"), kv.get("status"), kv.get("caso")))
    print("PROXIMA ACAO: " + kv["proxima_acao"])
    return 0


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Utilitario do loop de melhoria continua")
    ap.add_argument("--dir", help="pasta melhoria\\ (padrao: pai de ferramentas\\ ou env LOOP_DIR)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("estado").set_defaults(f=cmd_estado)
    sub.add_parser("parada").set_defaults(f=cmd_parada)
    p = sub.add_parser("registrar")
    p.add_argument("--ciclo", type=int, required=True)
    p.add_argument("--caso", required=True)
    p.add_argument("--versao", required=True)
    p.add_argument("--problema", default="")
    p.add_argument("--solucao", default="")
    p.add_argument("--rodadas", default="")
    p.add_argument("--pedidos", default="")
    p.add_argument("--mudanca", default="-")
    p.add_argument("--decisao", required=True)
    p.add_argument("--substituir", action="store_true")
    p.set_defaults(f=cmd_registrar)
    p = sub.add_parser("registrar-f2")
    p.add_argument("--run", required=True, help="id da run na tabela da Fase 2 (ex.: 41-A, 47-B)")
    p.add_argument("--caso", default="", help="opcional: vem da tabela (obrigatorio so para ids sem caso fixo, 56-B/57-B)")
    p.add_argument("--versao", required=True)
    p.add_argument("--problema", required=True)
    p.add_argument("--solucao", required=True)
    p.add_argument("--rodadas", default="")
    p.add_argument("--pedidos", default="")
    p.add_argument("--observacao", default="")
    p.add_argument("--ciclo", default="F2", help="coluna ciclo de placar-fase2.csv: F2 (campanha original, padrao) ou R3 (R3 enxuto)")
    p.add_argument("--substituir", action="store_true")
    p.set_defaults(f=cmd_registrar_f2)
    p = sub.add_parser("avancar")
    p.add_argument("--fase2", action="store_true", help="avanca fase2_passo (Fase 2) em vez do passo do ciclo")
    p.add_argument("--acao")
    p.add_argument("--pendencias")
    p.add_argument("--versao")
    p.add_argument("--passo", type=int)
    p.add_argument("--caso")
    p.set_defaults(f=cmd_avancar)
    a = ap.parse_args(argv)
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
