#!/usr/bin/env python3
"""Smoke SINTETICO da FASE 2 do loop de melhoria (sem agentes reais, pasta temporaria; melhoria\\LOOP.md secao 8).

Reaproveita a arvore sintetica de smoke_v2.py (com o nome do caso trocado para o da tabela de ids da Fase 2) e confere:
  - init --curto --braco B (controle 47-B): modo.txt, sem sessao\\ nem ferramenta.sha256, catalogo acesso-decisoes.md COPIADO e o do caso intacto;
  - guardas da tabela de ids: --curto obrigatorio, caso/braco do id, par reservado fora da tabela, braco C recusado;
  - precedentes NOVO do ciclo de origem herdados pelas runs da Fase 2;
  - render dos papeis (engenheiro-B-controle sem jargao da ferramenta, mundo com formato de log, avaliador curto sobre a run B);
  - estado, conferir-c4 (OK, EXCEDENTE-INDEVIDO, EXCEDENTE-OMITIDO), cegar (sem sessao\\ na Fase 2) e arquivar-lote --dry-run;
  - melhoria\\ferramentas: loop_util registrar-f2 + variancia.py sobre um placar sintetico.
NUNCA toca nas pastas reais. Uso:  python smoke_fase2.py [--tmp DIR] [--manter]   (saida 0 = tudo certo)
"""
import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import smoke_v2 as S  # noqa: E402

ok, run, w, r_ = S.ok, S.run, S.w, S.r_
PROJETO = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
MELHORIA = os.path.join(PROJETO, "melhoria", "ferramentas")
CASO_F2 = "ariane-5-voo-501"   # nome do caso na tabela de ids (41-A, 44-A, 47-B)


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def kv(saida):
    d = {}
    for lin in saida.splitlines():
        if "=" in lin and not lin.startswith(" "):
            k, v = lin.split("=", 1)
            d[k.strip()] = v.strip()
    return d


def py(script, args, env_extra=None):
    env = dict(os.environ, PYTHONUTF8="1")
    env.update(env_extra or {})
    r = subprocess.run([sys.executable, os.path.join(MELHORIA, script)] + args, capture_output=True, env=env)
    return r.returncode, r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")


def log_linha(rod, ped, cls, nota=""):
    return "| %d | %s | CONSULTA | %s | - | T0+0min | T0+5min | ALVO-01 | pessoa | x | - | - | - | %s |\n" % (rod, ped, cls, nota)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tmp")
    ap.add_argument("--manter", action="store_true")
    a = ap.parse_args()
    tmp = os.path.abspath(a.tmp or tempfile.mkdtemp(prefix="smoke_fase2_"))
    os.makedirs(tmp, exist_ok=True)
    print("tmp:", tmp)
    S.CASO = CASO_F2
    v2, pc, _backup = S.montar(tmp)
    CASO = CASO_F2
    acesso = os.path.join(pc, "acesso-decisoes.md")
    w(acesso, S.ACESSO_BASE + S.SEC_25 + S.SEC_26 + S.SEC_27)
    rc, out, err = run(["run_util.py", "verificar-acesso", "--caso", CASO], v2)
    ok(rc == 0, "pre-condicao: catalogo sintetico completo: " + out[:160])
    h_acesso, mt_acesso = sha(acesso), os.path.getmtime(acesso)

    print("[1] guardas da tabela de ids")
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "47-B"], v2)
    ok(rc != 0 and "modo curto" in (out + err) and not os.path.exists(os.path.join(pc, "run-47-B")), "47-B sem --curto e recusado: " + (out + err)[:140])
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "47-B", "--curto", "--braco", "A"], v2)
    ok(rc != 0 and "nao confere" in (out + err), "--braco A com run 47-B e recusado: " + (out + err)[:140])
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "52-A", "--curto"], v2)
    ok(rc != 0 and "reservada" in (out + err), "par 52 (faixa 40..59) fora da tabela e recusado: " + (out + err)[:140])
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "47-C", "--curto"], v2)
    ok(rc != 0 and "braco C" in (out + err), "braco C recusado no curto: " + (out + err)[:140])
    rc, out, err = run(["run_util.py", "init", "--caso", "takata-airbag", "--run", "47-B", "--curto"], v2)
    ok(rc != 0, "caso diferente do da tabela e recusado (ou sem briefing): " + (out + err)[:140])
    w(os.path.join(v2, "takata-airbag", "briefing.md"), S.BRIEFING)
    w(os.path.join(v2, "takata-airbag", "oraculo.md"), S.ORACULO)
    rc, out, err = run(["run_util.py", "init", "--caso", "takata-airbag", "--run", "47-B", "--curto"], v2)
    ok(rc != 0 and "reservado na tabela da Fase 2 para o caso ariane" in (out + err), "47-B pertence a Ariane: " + (out + err)[:200])

    print("[2] init --curto --braco B (47-B) e A (41-A) com precedentes herdados")
    w(os.path.join(pc, "acesso-precedentes-33.md"), "# prec 33\nNOVO:preservar-evidencia | acao neutra | ACAO-NAO-COBERTA | sem AC\n")
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "47-B", "--curto", "--braco", "B"], v2)
    ok(rc == 0, "init 47-B --curto --braco B: " + (out + err)[:240])
    d = kv(out)
    ok((d.get("BRACO"), d.get("RMAX"), d.get("PMAX"), d.get("RMIN"), d.get("MODO")) == ("B", "5", "4", "3", "curto"), "limites 5/4/3 curto no braco B: %s" % d)
    pb = os.path.join(pc, "run-47-B")
    modo = r_(os.path.join(pb, "_mundo", "modo.txt"))
    ok("curto" in modo and "fase2=sim" in modo and "cego_sessao=nao" in modo, "modo.txt com curto/fase2/cego_sessao: %r" % modo)
    ok(not os.path.exists(os.path.join(pb, "eng", "sessao")), "braco B sem sessao\\")
    ok(not os.path.exists(os.path.join(pb, "_mundo", "ferramenta.sha256")), "braco B sem ferramenta.sha256")
    copia = os.path.join(pb, "_mundo", "acesso-decisoes.md")
    ok(os.path.isfile(copia) and sha(copia) == h_acesso, "catalogo do caso COPIADO para a run (mesmo hash)")
    ok(sha(acesso) == h_acesso and os.path.getmtime(acesso) == mt_acesso, "catalogo do caso nao foi regenerado nem tocado")
    ok(not os.path.exists(os.path.join(pc, "acesso-decisoes.base.md")), "init nao chama o preparador (sem .base.md)")
    prec = r_(os.path.join(pc, "acesso-precedentes-47.md"))
    ok("NOVO:preservar-evidencia" in prec and "Herdados" in prec, "precedentes NOVO do ciclo 33 herdados pela 47-B")
    for rid in ("41-A", "44-A"):
        rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", rid, "--curto"], v2)
        ok(rc == 0 and os.path.isdir(os.path.join(pc, "run-" + rid, "eng", "sessao")), "init %s --curto (A tem sessao\\): %s" % (rid, (out + err)[:120]))
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "36-A", "--curto"], v2)
    ok(rc == 0, "id de ciclo 36-A (fora da faixa reservada) segue valido: " + (out + err)[:120])
    ok(not os.path.exists(os.path.join(pc, "run-36-A", "_mundo", "fase2=sim")) and "fase2" not in r_(os.path.join(pc, "run-36-A", "_mundo", "modo.txt")),
       "ciclo normal nao recebe a marca fase2")

    print("[3] render dos papeis")
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--run", "47-B", "--papel", "engenheiro-A"], v2)
    ok(rc != 0, "braco B nao aceita o papel engenheiro-A")
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--run", "47-B", "--papel", "engenheiro-B-controle"], v2)
    ok(rc == 0, "render engenheiro-B-controle: " + (out + err)[:200])
    t = r_(out.strip()) if rc == 0 else ""
    ok("no máximo 5 rodadas" in t and "no máximo 4 alvos por rodada" in t and "pelo menos 3 rodadas" in t and "rodada 5" in t, "prompt do controle com limites 5/4/3 do modo curto")
    ok("do pedido 4+1 em diante" in t, "regra PROT-C4b (limite conta pedidos) presente no controle")
    for proibido in ("resolver-problema", "ps.py", "modo incidente", "SKILL", "sessao"):
        ok(proibido not in t, "controle sem o termo %r" % proibido)
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--run", "47-B", "--papel", "mundo"], v2)
    tm = r_(out.strip()) if rc == 0 else ""
    ok(rc == 0 and "limite: 5 rodadas, 4 pedidos por rodada" in tm, "render mundo da run B (curto 5/4): " + (out + err)[:160])
    ok("Formato mínimo para a conferência automática" in tm and "encerramento" in tm and "pedidos_escritos_por_rodada" in tm, "mundo traz o formato minimo do log/encerramento")
    ok("47-B" not in tm, "prompt do Mundo nao revela o braco")

    print("[4] estado e conferir-c4 sobre a run B simulada")
    S.simular_run(v2, "47-B", 3, "B")
    rc, out, err = run(["run_util.py", "estado", "--caso", CASO, "--run", "47-B"], v2)
    ok("vez=FIM" in out and "fechamento=PRECOCE" not in out, "estado 47-B: FIM, 3 rodadas nao e precoce no curto: " + out[:240])
    mu = os.path.join(pb, "_mundo")
    rc, out, err = run(["run_util.py", "conferir-c4", "--caso", CASO, "--run", "47-B"], v2)
    ok(rc == 11 and "ENCERRAMENTO-AUSENTE" in out, "sem encerramento.md: achado (rc 11): " + out[:200])
    w(os.path.join(mu, "encerramento.md"), "# enc\n- ACERTADO: 3\n- EXCEDENTE: 0\npedidos_escritos_por_rodada: 1=1, 2=1, 3=1\nFIM-ENCERRAMENTO\n")
    rc, out, err = run(["run_util.py", "conferir-c4", "--caso", CASO, "--run", "47-B"], v2)
    ok(rc == 0 and out.startswith("C4 OK") and "PMAX=4" in out, "conferir-c4 limpo: " + out[:160])
    # defeito do ciclo 5: 4 pedidos escritos, o 4o marcado EXCEDENTE
    pe = os.path.join(pb, "eng", "rodada-01", "pedidos.md")
    w(pe, S.pedidos(1, 4))
    lg = r_(os.path.join(mu, "mundo-log.md"))
    lg_ruim = lg.replace("## EVENTOS PUBLICOS", log_linha(1, "P-01-2", "ACERTADO") + log_linha(1, "P-01-3", "GENERICO") +
                         log_linha(1, "P-01-4", "EXCEDENTE") + "\n## EVENTOS PUBLICOS", 1)
    w(os.path.join(mu, "mundo-log.md"), lg_ruim)
    rc, out, err = run(["run_util.py", "conferir-c4", "--caso", CASO, "--run", "47-B"], v2)
    ok(rc == 11 and "EXCEDENTE-INDEVIDO P-01-4" in out, "4o pedido marcado EXCEDENTE e acusado: " + out[:300])
    ok("ENCERRAMENTO-DIVERGE" in out, "encerramento diz 0 e o log tem 1: divergencia acusada")
    # 5 pedidos: o 5o EXCEDENTE e correto; avaliado e violacao
    w(pe, S.pedidos(1, 5))
    lg5 = lg.replace("## EVENTOS PUBLICOS", log_linha(1, "P-01-2", "ACERTADO") + log_linha(1, "P-01-3", "GENERICO") + log_linha(1, "P-01-4", "GENERICO") +
                     log_linha(1, "P-01-5", "EXCEDENTE") + "\n## EVENTOS PUBLICOS", 1)
    w(os.path.join(mu, "mundo-log.md"), lg5)
    w(os.path.join(mu, "encerramento.md"), "# enc\n- EXCEDENTE: 1 (P-01-5)\nFIM-ENCERRAMENTO\n")
    rc, out, err = run(["run_util.py", "conferir-c4", "--caso", CASO, "--run", "47-B"], v2)
    ok(rc == 0 and out.startswith("C4 OK"), "5o pedido EXCEDENTE e correto: " + out[:200])
    w(os.path.join(mu, "mundo-log.md"), lg5.replace("| P-01-5 | CONSULTA | EXCEDENTE", "| P-01-5 | CONSULTA | ACERTADO"))
    rc, out, err = run(["run_util.py", "conferir-c4", "--caso", CASO, "--run", "47-B"], v2)
    ok(rc == 11 and "EXCEDENTE-OMITIDO P-01-5" in out, "5o pedido avaliado e acusado: " + out[:300])
    w(os.path.join(mu, "mundo-log.md"), lg5)

    print("[5] avaliador cego sobre a run B e sobre a run A (sem sessao na Fase 2)")
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--par", "47", "--papel", "avaliador"], v2)
    ok(rc == 0, "render avaliador par 47 (so a run B): " + (out + err)[:240])
    tv = r_(out.strip()) if rc == 0 else ""
    ok("Modo desta avaliação: `curto`" in tv and "problema_pct" in tv and "avaliacao-curta-47.md" in tv, "avaliador curto sobre a run B (mesma rubrica)")
    cego_b = os.path.join(v2, "_cego", "%s-47" % CASO)
    rot = [x for x in os.listdir(cego_b) if x in ("X", "Y", "Z")]
    ok(rot == ["X"] and os.path.isdir(os.path.join(cego_b, "X", "eng")), "copia cega da run B criada (rotulo unico): %s" % rot)
    S.simular_run(v2, "41-A", 3, "A")
    w(os.path.join(pc, "run-41-A", "eng", "sessao", "sessao.md"), "# sessao da ferramenta\nFase 4\n")
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--par", "41", "--papel", "avaliador"], v2)
    ok(rc == 0, "render avaliador par 41: " + (out + err)[:200])
    cego_a = os.path.join(v2, "_cego", "%s-41" % CASO)
    ok(not os.path.exists(os.path.join(cego_a, "X", "eng", "sessao")), "Fase 2: copia cega da run A NAO traz sessao\\ (simetria com B)")
    rc, out, err = run(["run_util.py", "cegar", "--caso", CASO, "--par", "41", "--liberar-sessao"], v2)
    ok(rc == 0 and os.path.isfile(os.path.join(cego_a, "X", "eng", "sessao", "sessao.md")), "cegar --liberar-sessao libera depois (analise)")
    # ciclo comum (36-A, curto sem marca fase2) continua liberando a sessao
    S.simular_run(v2, "36-A", 3, "A")
    w(os.path.join(pc, "run-36-A", "eng", "sessao", "sessao.md"), "# sessao\n")
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--par", "36", "--papel", "avaliador"], v2)
    ok(rc == 0 and os.path.isfile(os.path.join(v2, "_cego", "%s-36" % CASO, "X", "eng", "sessao", "sessao.md")), "ciclo comum (36-A) segue com sessao\\ liberada")
    rc, out, err = run(["run_util.py", "estado", "--todos"], v2)
    ok(rc == 0 and "run=47-B" in out and "run=41-A" in out, "estado --todos lista as runs da Fase 2")
    rc, out, err = run(["run_util.py", "arquivar-lote", "--par", "47", "--dry-run"], v2)
    ok(rc == 0 and "dry-run" in out and os.path.isdir(pb), "arquivar-lote --par 47 --dry-run (limpeza/hashes) funciona: " + (out + err)[:200])

    print("[6] melhoria: registrar-f2 e variancia.py")
    mel = os.path.join(tmp, "melhoria")
    os.makedirs(mel)
    w(os.path.join(mel, "placar.csv"), "ciclo,caso,versao,problema_pct,solucao_pct,rodadas,pedidos,mudanca_aplicada,decisao\n3,%s,F4,77.8,83.3,5,20,-,implementar\n" % CASO)
    w(os.path.join(mel, "ESTADO.md"), "<!-- ESTADO -->\nstatus: EM-ANDAMENTO\nciclo: 5\npasso: 7\nfase2_passo: 1\n<!-- /ESTADO -->\n")
    for run_id, p_, s_ in (("41-A", "72.2", "75"), ("44-A", "83.3", "87.5"), ("47-B", "61.1", "58.3")):
        rc, out, err = py("loop_util.py", ["--dir", mel, "registrar-f2", "--run", run_id, "--versao", "F5", "--problema", p_, "--solucao", s_, "--rodadas", "5", "--pedidos", "20"])
        ok(rc == 0 and "registrada" in out, "registrar-f2 %s: %s" % (run_id, (out + err)[:160]))
    rc, out, err = py("loop_util.py", ["--dir", mel, "registrar-f2", "--run", "47-B", "--versao", "F5", "--problema", "50", "--solucao", "50"])
    ok(rc != 0 and "ja registrada" in (out + err), "registro duplicado recusado")
    rc, out, err = py("loop_util.py", ["--dir", mel, "registrar-f2", "--run", "42-A", "--caso", CASO, "--versao", "F5", "--problema", "50", "--solucao", "50"])
    ok(rc != 0, "caso diferente do da tabela recusado")
    csvf = r_(os.path.join(mel, "placar-fase2.csv"))
    ok(csvf.splitlines()[0] == "ciclo,caso,braco,rep,run,versao,problema_pct,solucao_pct,rodadas,pedidos,observacao" and "47-B" in csvf, "placar-fase2.csv com as colunas e a linha B")
    rc, out, err = py("variancia.py", ["--dir", mel, "--metrica", "problema"])
    ok(rc == 0 and "problema_pct" in out and CASO in out and "A-B" in out, "variancia imprime por caso/braco e A-B: " + out[:300])
    ok("versoes mistas: F4/F5" in out and "n insuficiente" in out, "variancia sinaliza versoes mistas (33-A=F4) e n insuficiente (B n=1)")
    rc, out2, err = py("variancia.py", ["--dir", mel, "--metrica", "problema", "--versao", "F5"])
    ok(rc == 0 and "33-A" not in out2 and "41-A,44-A" in out2, "variancia --versao F5 exclui a 33-A (F4): " + out2[:200])
    rc, out, err = py("loop_util.py", ["--dir", mel, "estado"])
    ok(rc == 0 and "FASE 2: passo 1" in out, "loop_util estado mostra a Fase 2: " + (out + err)[:200])

    print("RESULTADO: %d verificacoes, %d falha(s)" % (S.total[0], len(S.falhas)))
    if not a.manter and not a.tmp:
        shutil.rmtree(tmp, ignore_errors=True)
    return 1 if S.falhas else 0


if __name__ == "__main__":
    sys.exit(main())
