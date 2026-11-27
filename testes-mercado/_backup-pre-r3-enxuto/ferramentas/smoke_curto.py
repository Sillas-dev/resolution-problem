#!/usr/bin/env python3
"""Smoke SINTETICO do MODO CURTO do harness v2 (loop de melhoria; sem agentes reais, pasta temporaria).

Reaproveita a arvore sintetica de smoke_v2.py (montar, simular_run, catalogo fictício) e confere:
  - init --curto aceita os bracos A e B (controle, Fase 2), recusa o C, e grava _mundo\\modo.txt; init normal nao grava;
  - limites: curto RMAX=5/PMAX=4/RMIN=3; normal RMAX=8/PMAX=5/RMIN=5 (placeholders do init e dos prompts renderizados);
  - estado: 3 rodadas fecham sem alerta PRECOCE no curto (e com alerta no normal); apos 5 rodadas, curto pede FECHAMENTO;
  - render do avaliador: {MODO} = curto/normal e a secao "Modo curto" presente no prompt.
NUNCA toca nas pastas reais. Uso:  python smoke_curto.py [--tmp DIR] [--manter]   (saida 0 = tudo certo)
"""
import argparse
import os
import shutil
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import smoke_v2 as S  # noqa: E402

ok, run, w, r_ = S.ok, S.run, S.w, S.r_


def kv(saida):
    d = {}
    for lin in saida.splitlines():
        if "=" in lin and not lin.startswith(" "):
            k, v = lin.split("=", 1)
            d[k.strip()] = v.strip()
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tmp")
    ap.add_argument("--manter", action="store_true")
    a = ap.parse_args()
    tmp = os.path.abspath(a.tmp or tempfile.mkdtemp(prefix="smoke_curto_"))
    os.makedirs(tmp, exist_ok=True)
    print("tmp:", tmp)
    v2, pc, _backup = S.montar(tmp)
    CASO = S.CASO
    w(os.path.join(pc, "acesso-decisoes.md"), S.ACESSO_BASE + S.SEC_25 + S.SEC_26 + S.SEC_27)
    rc, out, err = run(["run_util.py", "verificar-acesso", "--caso", CASO], v2)
    ok(rc == 0, "pre-condicao: catalogo sintetico completo: " + out[:160])

    print("[1] init --curto: bracos A e B (Fase 2), recusa C, marca modo.txt")
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "01-C", "--curto"], v2)
    ok(rc != 0 and "braco C" in (out + err), "init --curto recusa braco C: " + (out + err)[:160])
    ok(not os.path.exists(os.path.join(pc, "run-01-C")), "init --curto recusado nao cria a pasta da run")
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "01-A", "--curto"], v2)
    ok(rc == 0, "init --curto 01-A: " + (out + err)[:200])
    d = kv(out)
    ok((d.get("RMAX"), d.get("PMAX"), d.get("RMIN"), d.get("MODO")) == ("5", "4", "3", "curto"), "init imprime limites curtos: %s" % d)
    ok(os.path.isfile(os.path.join(pc, "run-01-A", "_mundo", "modo.txt")), "modo.txt gravado em _mundo")
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "02-A"], v2)
    ok(rc == 0, "init normal 02-A: " + (out + err)[:200])
    d = kv(out)
    ok((d.get("RMAX"), d.get("PMAX"), d.get("RMIN"), d.get("MODO")) == ("8", "5", "5", "normal"), "init normal mantem limites 8/5/5: %s" % d)
    ok(not os.path.exists(os.path.join(pc, "run-02-A", "_mundo", "modo.txt")), "modo normal nao grava modo.txt")

    print("[2] prompts renderizados")
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--run", "01-A", "--papel", "engenheiro-A"], v2)
    ok(rc == 0, "render engenheiro-A curto: " + (out + err)[:200])
    t = r_(out.strip())
    ok("no máximo 5 rodadas" in t and "até 4 alvos" in t and "pelo menos 3 rodadas" in t and "rodada 5" in t, "prompt do engenheiro (curto) com 5/4/3")
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--run", "02-A", "--papel", "engenheiro-A"], v2)
    t = r_(out.strip())
    ok(rc == 0 and "no máximo 8 rodadas" in t and "até 5 alvos" in t and "pelo menos 5 rodadas" in t, "prompt do engenheiro (normal) com 8/5/5")
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--run", "01-A", "--papel", "mundo"], v2)
    ok(rc == 0 and "limite: 5 rodadas, 4 pedidos por rodada" in r_(out.strip()), "prompt do Mundo (curto) com limite 5/4: " + (out + err)[:160])
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--run", "02-A", "--papel", "mundo"], v2)
    ok(rc == 0 and "limite: 8 rodadas, 5 pedidos por rodada" in r_(out.strip()), "prompt do Mundo (normal) com limite 8/5")

    print("[3] estado e alertas")
    S.simular_run(v2, "01-A", 3, "A")
    S.simular_run(v2, "02-A", 3, "A")
    rc, out_c, err = run(["run_util.py", "estado", "--caso", CASO, "--run", "01-A"], v2)
    rc, out_n, err = run(["run_util.py", "estado", "--caso", CASO, "--run", "02-A"], v2)
    ok("fechamento=PRECOCE" not in out_c, "curto: fechar na rodada 3 nao e precoce: " + out_c[:240])
    ok("fechamento=PRECOCE" in out_n, "normal: fechar na rodada 3 e precoce (RMIN=5): " + out_n[:240])
    # curto com 5 rodadas e sem relatorio: pede o fechamento; normal com 4 rodadas: segue para a rodada 05
    S.simular_run(v2, "03-A", 4, "A")  # par 03 em modo normal
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "04-A", "--curto"], v2)
    ok(rc == 0, "init --curto 04-A")
    S.simular_run(v2, "04-A", 5, "A")
    for par in ("04-A", "03-A"):
        os.remove(os.path.join(pc, "run-" + par, "eng", "relatorio-final.md"))
    rc, out_c, err = run(["run_util.py", "estado", "--caso", CASO, "--run", "04-A"], v2)
    rc, out_n, err = run(["run_util.py", "estado", "--caso", CASO, "--run", "03-A"], v2)
    ok("rodada=FECHAMENTO" in out_c and "limite de 5 rodadas" in out_c, "curto: apos 5 rodadas pede so o relatorio: " + out_c[:240])
    ok("rodada=05" in out_n, "normal: apos 4 rodadas segue para a rodada 05: " + out_n[:240])

    print("[4] avaliador")
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--par", "01", "--papel", "avaliador"], v2)
    ok(rc == 0, "render avaliador par 01: " + (out + err)[:240])
    t = r_(out.strip()) if rc == 0 else ""
    ok("Modo desta avaliação: `curto`" in t and "## 5. Modo curto" in t and "problema_pct" in t and "solucao_pct" in t, "avaliador (curto): modo e secao 5 presentes")
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "02-B"], v2)
    ok(rc == 0, "init normal 02-B (par 02 com controle)")
    S.simular_run(v2, "02-B", 3, "B")
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--par", "02", "--papel", "avaliador"], v2)
    t = r_(out.strip()) if rc == 0 else ""
    ok(rc == 0 and "Modo desta avaliação: `normal`" in t, "avaliador (normal par 02): " + (out + err)[:240])

    print("RESULTADO: %d verificacoes, %d falha(s)" % (S.total[0], len(S.falhas)))
    if not a.manter and not a.tmp:
        shutil.rmtree(tmp, ignore_errors=True)
    return 1 if S.falhas else 0


if __name__ == "__main__":
    sys.exit(main())
