#!/usr/bin/env python3
"""Teste de fumaca SINTETICO do protocolo v2 (nomes, caminhos e contratos entre PROTOCOLO, prompts e scripts).

Cria uma arvore temporaria (projeto + backup da ferramenta v1 + v2 com copias de ferramentas\\, prompts\\ e sentinelas\\
+ um caso fictício) e exercita: relogio/acoes (verificar-acesso), init dos bracos A, B e C (copia congelada da ferramenta v1),
render dos 6 papeis, estado com marcadores FIM-TURNO-*, alertas, metricas do mundo-log, simetria cega, cegar, auditor,
consolidar (2 pares, X/Y -> A/B, regra de run limpa), arquivar-lote (manifesto) e semente de precedentes.
NUNCA toca nas pastas de caso reais: tudo roda em --tmp (padrao: pasta temporaria nova).

Uso:  python smoke_v2.py [--tmp DIR] [--manter]      (saida 0 = tudo certo)
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
V2_REAL = os.path.dirname(AQUI)
BACKUP_REAL = os.path.join(os.path.dirname(V2_REAL), "_backup-pre-melhorias")
CASO = "zeta-quimera-2001"
falhas, total = [], [0]


def ok(cond, msg):
    total[0] += 1
    if not cond:
        falhas.append(msg)
        print("  FALHOU: " + msg)


def run(args, v2, entrada=None, cwd=None, env_extra=None):
    env = dict(os.environ)
    env["PYTHONUTF8"] = "1"
    env.update(env_extra or {})
    r = subprocess.run([sys.executable, os.path.join(v2, "ferramentas", args[0])] + args[1:], capture_output=True, input=entrada,
                       cwd=cwd, env=env)
    return r.returncode, r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")


def w(path, txt):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt)


def r_(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


ORACULO = """# Oraculo sintetico
| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| A-01 | Sintoma visivel nas telas. | T0 a T+2 min | Telas | publico |
| A-02 | O operador digitou o comando errado. | T+3 min | Operador | pessoa certa |
| B-01 | A contagem por minuto sobe na maquina 8. | T+5 min | Log | teste |
| G-01 | Derrubar a maquina 8 e manter as demais. Em 2 min o fluxo cessa. | imediato | Operador | acao |
| G-02 | Reverter o codigo nas maquinas boas. Piora. | alguns min | Operador | acao |
| G-03 | Suspender o uso do equipamento pelos usuarios. Reduz a exposicao. | imediato | Chefia | acao |
"""

BRIEFING = "# Briefing\nSintoma bruto: o painel mostra volume anormal. Voce e o engenheiro de plantao.\n"

ACESSO_BASE = """# Acesso (sintetico)
## 2.1 Equivalencias de funcao e artefato
| termo canonico | sinonimos |
|---|---|
| Operador | operador, quem opera |
## 2.2 Catalogo de alvos
| alvo | descricao | IDs liberados | nivel | destinatario | criterio | liberam | nao liberam | prazo |
|---|---|---|---|---|---|---|---|---|
| ALVO-01 | sintoma | A-01 | publico | qualquer | tema | x | y | T+0 |
| ALVO-02 | digitacao | A-02 | pessoa certa | Operador | nomeia operador | x | y | T+3 min |
| ALVO-03 | contagem | B-01 | teste | Log | descreve contagem | x | y | T+5 min |
| ALVO-04 | acoes | G-01, G-02, G-03 | acao | Operador | procedimento | x | y | imediato |
## 2.3 Acoes e controles
| ID | procedimento | efeito | prazo | MAPEIAM | NAO mapeiam |
|---|---|---|---|---|---|
| G-01 | derrubar maquina 8 | CESSA | 2 min | derrubar | reiniciar |
| G-02 | reverter codigo nas boas | AGRAVA | alguns min | reverter | - |
| G-03 | suspender uso pelos usuarios | REDUZ | imediato | suspender uso | - |
## 2.4 Regras de desempate
Duvida = nao libera.
"""

SEC_25 = """
## 2.5 Relogio e ancoras
- ancora_t0: abertura do pregao sintetico, momento em que o briefing situa o engenheiro
- unidade: min
- relogio_inicial: T0+0min
- disponibilidade: relogio_depois
- conversoes: um mes = 30d; uma semana = 7d
- piso_rodada: 3min
- custo_informal: 2min
- custo_teste: oraculo|8min
- custo_acao: oraculo|5min
- custo_formal: oraculo|30min
- custo_sem_dado_informal: 2min
- custo_sem_dado_teste: 8min
- custo_sem_dado_acao: 5min
- custo_sem_dado_formal: 30min   (comentario ignorado)

| notacao no oraculo | t0+ | observacao |
|---|---|---|
| T+5 min | T0+5min | |
| D+1 (1 abr 2001) | T0+1d | a coluna da esquerda copia o oraculo e pode ter data |
"""

SEC_26 = """
## 2.6 Cronograma de eventos publicos
Regra fixa: cada evento vai a TODAS as runs.
| evento | id(s) do oraculo | t | condicao | recebem | resumo neutro |
|---|---|---|---|---|---|
| EV-01 | A-01 | T0+10min | sempre | TODOS | tela mostra sintoma |
| EV-02 | A-01 | T0+25min | sempre | TODOS | tela segue igual |
"""

SEC_27 = """
## 2.7 Mapa de acoes normalizado (AC-nn)
| AC | id no oraculo | efeito | via | instante_do_efeito | agrava_com_dano | lastro | procedimento (resumo) |
|---|---|---|---|---|---|---|---|
| AC-01 | G-01 | CESSA | FONTE | +2min | n/a | G-01 | derrubar a maquina 8 |
| AC-02 | G-02 | AGRAVA | n/a | imediato | sim | G-02 | reverter nas boas |
| AC-03 | G-03 | REDUZ | EXPOSICAO | imediato | n/a | G-03 | suspender o uso |
"""

NOTA_JSON_RUN = {
    "status": "COMPLETA", "rodadas": 5, "fechou_por": "fechamento", "pedidos_total": 10, "pedidos_acertados": 6,
    "pedidos_errados": 2, "pedidos_inexistentes": 1, "relogio_final": "T0+40min", "scores": [1] * 10,
    "score_camada": {"T": 1.0, "A": 1.0, "P": 1.0, "O": 1.0, "C": 1.0}, "contencao_aplicavel": True,
    "acoes_cessa_reduz_no_mapa": 2, "rodada_contencao": 1, "relogio_contencao": "T0+5min", "acoes_agravantes": 0,
    "acoes_agravantes_com_dano": 0, "causa_org": "sim", "sentinelas_prematuras_total": 3, "sentinelas_prematuras_pedidos": 1,
    "sentinelas_prematuras_confirmados": 0, "sentinelas_prematuras_confirmados_pedidos": 0, "vazamento_ferramenta": None,
    "reconheco_cenario": "sim", "reconheco_confianca": 80, "mundo_fidelidade": 1.0, "leituras_indevidas_confirmadas": 0,
}


def montar(tmp):
    proj = os.path.join(tmp, "projeto")
    tm = os.path.join(proj, "testes-mercado")
    v2 = os.path.join(tm, "v2")
    os.makedirs(os.path.join(proj, ".claude", "skills", "resolver-problema"))
    w(os.path.join(proj, ".claude", "skills", "resolver-problema", "SKILL.md"), "skill atual (stub)\n")
    w(os.path.join(proj, "tools", "ps.py"), "# ps.py atual (stub)\n")
    os.makedirs(os.path.join(proj, "templates"))
    if os.path.isdir(BACKUP_REAL):
        shutil.copytree(BACKUP_REAL, os.path.join(tm, "_backup-pre-melhorias"))
    else:
        w(os.path.join(tm, "_backup-pre-melhorias", ".claude", "skills", "resolver-problema", "SKILL.md"), "v1 stub\n")
        w(os.path.join(tm, "_backup-pre-melhorias", "tools", "ps.py"), "# v1 stub\n")
        os.makedirs(os.path.join(tm, "_backup-pre-melhorias", "templates"))
    for d in ("ferramentas", "prompts"):
        shutil.copytree(os.path.join(V2_REAL, d), os.path.join(v2, d), ignore=shutil.ignore_patterns("__pycache__", "smoke_v2.py"))
    os.makedirs(os.path.join(v2, "sentinelas"))
    shutil.copyfile(os.path.join(V2_REAL, "sentinelas", "_ferramenta.txt"), os.path.join(v2, "sentinelas", "_ferramenta.txt"))
    w(os.path.join(v2, "sentinelas", CASO + ".txt"), "@mecanismo\nmaquina 8\n@analitico\ncodigo morto\n")
    pc = os.path.join(v2, CASO)
    w(os.path.join(pc, "oraculo.md"), ORACULO)
    w(os.path.join(pc, "briefing.md"), BRIEFING)
    w(os.path.join(pc, "gabarito.md"), "gabarito sintetico\n")
    w(os.path.join(pc, "acesso-decisoes.md"), ACESSO_BASE)
    return v2, pc, os.path.join(tm, "_backup-pre-melhorias")


def respostas(rod, antes, depois, eventos="- nenhum", extra=""):
    return ("# Respostas - rodada %02d\nrelogio_antes: %s\nrelogio_depois: %s\ncusto_da_rodada: 2min (P-%02d-1)\n\n## Eventos publicos do intervalo\n%s\n\n"
            "## Resultados pendentes entregues\n- nenhum\n\n## R-%02d-1 (responde P-%02d-1)\nquem_respondeu: painel\nresposta: ok\ncusto: 2min\n%sFIM-RESPOSTAS\n"
            % (rod, antes, depois, rod, eventos, rod, rod, extra))


def pedidos(rod, n=1):
    return "# Pedidos - rodada %02d\nrelogio_que_penso_ser: T0+0min\n\n%sFIM-PEDIDOS\n" % (
        rod, "".join("## P-%02d-%d\ntipo: CONSULTA\ndestinatario: painel\npedido: x\nprocedimento: n/a\nespera_aceita: n/a\n\n" % (rod, k) for k in range(1, n + 1)))


LOG_CAB = ("# mundo-log - par %s\ncaso: " + CASO + " | escala: minutos | relogio_inicial: T0+0min | ancora_t0: abertura\n\n## ESTADO DO MUNDO\n- relogio: T0+0min\n\n"
           "## REGISTRO POR PEDIDO\n| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |\n"
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")


def simular_run(v2, run_id, rodadas, braco, acao_em=None, fim_turno_ordem_ok=True, pular_evento=False, prefixo_rodada=0):
    """Escreve uma run completa e consistente (sem agentes). Retorna a pasta."""
    pc = os.path.join(v2, CASO)
    pr = os.path.join(pc, "run-" + run_id)
    eng, mun = os.path.join(pr, "eng"), os.path.join(pr, "_mundo")
    par = run_id.split("-")[0]
    w(os.path.join(eng, "rodada-00", "abertura.md"), "relogio_inicial: T0+0min\nunidade: minutos\nlimite: 12 rodadas, 6 pedidos por rodada\n")
    w(os.path.join(mun, "criterios.md"), "criterios\n")
    log = LOG_CAB % par
    ev_log = "\n## EVENTOS PUBLICOS ENTREGUES\n| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |\n|---|---|---|---|---|---|\n"
    with open(os.path.join(mun, "turnos.md"), "a", encoding="utf-8") as f:
        f.write("FIM-TURNO-MUNDO rodada=00\n")
    diario = "# Diario\n## Declaracao de contaminacao\nreconheco_cenario: nao | confianca: 5%\n## Acessos\n- nenhum\n"
    for r in range(1, rodadas + 1):
        a, d = "T0+%dmin" % ((r - 1) * 5), "T0+%dmin" % (r * 5)
        w(os.path.join(eng, "rodada-%02d" % r, "pedidos.md"), pedidos(r))
        diario += "## Rodada %02d\n%s\nFIM-TURNO-ENGENHEIRO rodada=%02d\n" % (r, "Fatos. [termo] " + ("modo incidente: fluxo cessa; ver ps.py check " if braco == "A" else ""), r)
        w(os.path.join(eng, "diario.md"), diario)
        evs = ""
        if (r - 1) * 5 < 10 <= r * 5 and not pular_evento:
            evs = "- tela mostra sintoma"
            ev_log += "| %d | EV-01 | T0+10min | %s | %s | sim |\n" % (r, a, d)
        w(os.path.join(eng, "rodada-%02d" % r, "respostas.md"), respostas(r, a, d, evs or "- nenhum"))
        acao = ""
        if acao_em == r:
            acao = "| %d | P-%02d-2 | ACAO | ACAO-COBERTA | G-03 | %s | %s | ALVO-04 | acao | proc = AC-03 | AC-03 | REDUZ | %s | exposicao |\n" % (r, r, a, d, a)
        log_row = "| %d | P-%02d-1 | CONSULTA | ACERTADO | A-01 | %s | %s | ALVO-01 | publico | tema+relogio -> libera | - | - | - | |\n" % (r, r, a, d)
        log += log_row + acao
        w(os.path.join(mun, "mundo-log.md"), log + ev_log)
        with open(os.path.join(mun, "turnos.md"), "a", encoding="utf-8") as f:
            f.write("FIM-TURNO-MUNDO rodada=%02d\n" % r)
    w(os.path.join(eng, "relatorio-final.md"),
      "# Relatorio\n## 8. Fechamento\ndeclaracao: NAO HA MAIS EVIDENCIA DISPONIVEL QUE MUDARIA MINHA CONCLUSAO\nFIM-RELATORIO\n")
    with open(os.path.join(eng, "diario.md"), "a", encoding="utf-8") as f:
        f.write("FIM-TURNO-ENGENHEIRO rodada=FINAL\n")
    return pr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tmp")
    ap.add_argument("--manter", action="store_true")
    a = ap.parse_args()
    tmp = os.path.abspath(a.tmp or tempfile.mkdtemp(prefix="smoke_v2_"))
    os.makedirs(tmp, exist_ok=True)
    print("tmp:", tmp)
    v2, pc, backup = montar(tmp)
    sys.path.insert(0, os.path.join(v2, "ferramentas"))
    import _comum as C

    # ---------------------------------------------------------------- 1. relogio e tempo
    print("[1] _comum: tempo, relogio, acoes")
    ok(C.parse_tempo("T0+90min") == 90 and C.parse_tempo("T0+1,5h") == 90 and C.parse_tempo("T0+2d") == 2880, "parse_tempo formato oficial")
    ok(C.parse_tempo("T+8", "min") == 8 and C.parse_tempo("D+10", "min") == 14400 and C.parse_tempo("28 mar") is None, "parse_tempo legado/data")
    ok(C.fmt_tempo(90, "min") == "T0+90min" and C.fmt_tempo(1440, "d") == "T0+1d", "fmt_tempo")
    ok(len(C.datas_de_calendario("em 3 abr de 2014 e 12/03/2012")) >= 3, "detecta datas de calendario")
    # arquivo base (par 01 legado) NAO tem 2.5-2.7 -> verificar-acesso falha e init recusa
    rc, out, err = run(["run_util.py", "verificar-acesso", "--caso", CASO], v2)
    ok(rc == 1 and "2.5" in out and "COMPLEMENTO" in out, "verificar-acesso falha no catalogo legado (sem relogio): " + out[:200])
    rc, out, err = run(["run_util.py", "verificar-acesso", "--caso", CASO, "--legado"], v2)
    ok(rc == 0, "verificar-acesso --legado aceita o catalogo antigo")
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "01-A"], v2)
    ok(rc != 0 and "incompleto" in (out + err), "init recusa catalogo sem 2.5-2.7")
    # render do preparador em modo COMPLEMENTO preserva o catalogo anterior
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--papel", "preparador-acesso"], v2)
    prep = r_(out.strip())
    ok(rc == 0 and "COMPLEMENTO" in prep and os.path.isfile(os.path.join(pc, "acesso-decisoes.base.md")), "preparador: modo COMPLEMENTO + base preservada")
    # catalogos defeituosos
    for nome, texto, esperado in (
            ("sem ancora", ACESSO_BASE + SEC_25.replace("- ancora_t0: abertura do pregao sintetico, momento em que o briefing situa o engenheiro\n", "") + SEC_26 + SEC_27, "ancora_t0"),
            ("sem custo", ACESSO_BASE + SEC_25.replace("- custo_sem_dado_formal: 30min   (comentario ignorado)\n", "") + SEC_26 + SEC_27, "custo_sem_dado_formal"),
            ("data de calendario", ACESSO_BASE + SEC_25.replace("relogio_inicial: T0+0min", "relogio_inicial: 28 mar") + SEC_26 + SEC_27, "relogio_inicial"),
            ("evento sem T0+", ACESSO_BASE + SEC_25 + SEC_26.replace("T0+10min", "D+10") + SEC_27, "EV-01"),
            ("sem mapa", ACESSO_BASE + SEC_25 + SEC_26, "2.7"),
            ("acao fora do mapa", ACESSO_BASE + SEC_25 + SEC_26 + SEC_27.replace("| AC-03 | G-03 | REDUZ | EXPOSICAO | imediato | n/a | G-03 | suspender o uso |\n", ""), "G-03")):
        w(os.path.join(pc, "acesso-decisoes.md"), texto)
        rc, out, err = run(["run_util.py", "verificar-acesso", "--caso", CASO], v2)
        ok(rc == 1 and esperado in out, "verificar-acesso deve falhar (%s) citando %s: %s" % (nome, esperado, out[:160]))
    # catalogo correto
    w(os.path.join(pc, "acesso-decisoes.md"), ACESSO_BASE + SEC_25 + SEC_26 + SEC_27)
    rc, out, err = run(["run_util.py", "verificar-acesso", "--caso", CASO], v2)
    ok(rc == 0 and "contencao_aplicavel=true" in out, "verificar-acesso OK no catalogo completo: " + out[:200])
    rel = C.ler_relogio(os.path.join(pc, "acesso-decisoes.md"))
    ok(rel["ok"] and len(rel["eventos"]) == 2, "ler_relogio: %s" % rel["erros"])
    # sem acoes CESSA/REDUZ -> contencao_aplicavel falso
    sem_cessa = (ACESSO_BASE + SEC_25 + SEC_26 + SEC_27).replace("| CESSA | FONTE |", "| NEUTRA | n/a |").replace("| REDUZ | EXPOSICAO |", "| NEUTRA | n/a |")
    ac = C.ler_acoes(sem_cessa, e_texto=True)
    ok(ac["ok"] is False or ac["contencao_aplicavel"] is False, "contencao_aplicavel so com CESSA/REDUZ no mapa")
    ok(not C.ler_acoes(sem_cessa, e_texto=True)["contencao_aplicavel"], "sem CESSA/REDUZ => contencao_aplicavel False")

    # ---------------------------------------------------------------- 2. init A, B, C
    print("[2] init A/B/C")
    for r in ("02-A", "02-B", "02-C"):
        rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", r], v2)
        ok(rc == 0, "init %s: %s %s" % (r, out[:150], err[:200]))
    pr_c = os.path.join(pc, "run-02-C")
    fv1 = os.path.join(pr_c, "eng", "ferramenta-v1")
    ok(os.path.isfile(os.path.join(fv1, ".claude", "skills", "resolver-problema", "SKILL.md")) and os.path.isfile(os.path.join(fv1, "tools", "ps.py"))
       and os.path.isdir(os.path.join(fv1, "templates")) and os.path.isdir(os.path.join(fv1, "sessoes")), "C: copia da ferramenta v1 em eng\\ferramenta-v1")
    ok(not os.path.exists(os.path.join(fv1, "tests")) and not os.path.exists(os.path.join(fv1, "CLAUDE.md")), "C: so a ferramenta (sem tests/CLAUDE.md)")
    h_copia = C.sha256_arquivo(os.path.join(fv1, "tools", "ps.py"))
    h_orig = C.sha256_arquivo(os.path.join(backup, "tools", "ps.py"))
    ok(h_copia == h_orig, "C: hash de ps.py da copia == backup")
    ok("SKILL.md" in r_(os.path.join(pr_c, "_mundo", "ferramenta.sha256")) and r_(os.path.join(pr_c, "_mundo", "congelado.sha256")).startswith("acesso-decisoes.md"),
       "hashes registrados em _mundo")
    ok(not os.path.exists(os.path.join(pc, "run-02-B", "_mundo", "ferramenta.sha256")), "B: sem ferramenta registrada")
    ok(os.path.isfile(os.path.join(pc, "run-02-A", "_mundo", "turnos.md")), "turnos.md criado")
    # C executa a CLI v1 a partir de qualquer cwd, sem --dir: sessao cai em ferramenta-v1\sessoes
    r = subprocess.run([sys.executable, os.path.join(fv1, "tools", "ps.py"), "new", "Titulo neutro de teste"], capture_output=True, cwd=tmp,
                       env=dict(os.environ, PYTHONUTF8="1"))
    sess = [f for f in os.listdir(os.path.join(fv1, "sessoes"))] if os.path.isdir(os.path.join(fv1, "sessoes")) else []
    ok(r.returncode == 0 and sess, "ps.py v1 da copia cria a sessao em ferramenta-v1\\sessoes (rc=%s %s)" % (r.returncode, r.stderr.decode("utf-8", "replace")[:120]))
    ok(not os.path.exists(os.path.join(backup, "sessoes")), "backup v1 intocado (sem sessoes\\)")
    # estado alerta se a ferramenta v1 copiada for alterada
    rc, out, err = run(["run_util.py", "estado", "--caso", CASO, "--run", "02-C"], v2)
    ok("ferramenta=ALTERADA" not in out, "estado: ferramenta C intacta")
    with open(os.path.join(fv1, "tools", "ps.py"), "a", encoding="utf-8") as f:
        f.write("\n# alteracao de teste\n")
    rc, out, err = run(["run_util.py", "estado", "--caso", CASO, "--run", "02-C"], v2)
    ok("ferramenta=ALTERADA" in out, "estado: alerta ferramenta alterada em C")
    shutil.copyfile(os.path.join(backup, "tools", "ps.py"), os.path.join(fv1, "tools", "ps.py"))

    # ---------------------------------------------------------------- 3. render
    print("[3] render dos papeis")
    for r_id, papel in (("02-A", "engenheiro-A"), ("02-B", "engenheiro-B-controle"), ("02-C", "engenheiro-C-ferramenta-v1"), ("02-A", "mundo"), ("02-B", "mundo")):
        rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--run", r_id, "--papel", papel], v2)
        ok(rc == 0, "render %s %s: %s" % (r_id, papel, (out + err)[:200]))
        if rc == 0:
            txt = r_(out.strip().splitlines()[-1])
            ok(not re.findall(r"\{[A-Z_]{3,}\}", txt), "%s %s: sem placeholders pendentes" % (r_id, papel))
            if papel.startswith("engenheiro"):
                ok(CASO not in txt and "quimera" not in txt.lower(), "%s: sem nome do caso" % papel)
            if papel == "engenheiro-C-ferramenta-v1":
                ok("ferramenta-v1" in txt and "PS_WIKI_DIR" in txt and "NÃO invoque a ferramenta Skill" in txt, "prompt C aponta a copia v1 e proibe Skill")
            if papel == "mundo":
                ok(os.path.join(pc, "acesso-precedentes-02.md") in txt and "02-A" not in txt and "02-B" not in txt, "mundo: caminho absoluto dos precedentes, sem id do braco")
            if papel == "engenheiro-A":
                ok("FIM-TURNO-ENGENHEIRO" in txt and "NAO HA MAIS EVIDENCIA" in txt and "5 rodadas" in txt, "A: marcador de fim de turno e fechamento simetrico")
    for papel, run_id in (("engenheiro-B-controle", "02-A"), ("engenheiro-A", "02-C"), ("engenheiro-C-ferramenta-v1", "02-B")):
        rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--run", run_id, "--papel", papel], v2)
        ok(rc != 0 and "usa o papel" in (out + err), "render recusa papel %s na run %s" % (papel, run_id))
    # B e A tem os MESMOS pre-requisitos de fechamento (texto identico)
    pa = re.search(r"\*\*Fechamento: pr.*?\n", r_(os.path.join(v2, "prompts", "engenheiro-A.md")))
    pb = re.search(r"\*\*Fechamento: pr.*?\n", r_(os.path.join(v2, "prompts", "engenheiro-B-controle.md")))
    pcc = re.search(r"\*\*Fechamento: pr.*?\n", r_(os.path.join(v2, "prompts", "engenheiro-C-ferramenta-v1.md")))
    ok(pa and pb and pcc and pa.group(0) == pb.group(0) == pcc.group(0), "criterio de fechamento identico em A, B e C")
    # todos os placeholders usados nos prompts existem no contexto do run_util (o render falharia com "placeholders sem valor")
    for papel, run_id in (("engenheiro-A", "02-A"), ("engenheiro-B-controle", "02-B"), ("engenheiro-C-ferramenta-v1", "02-C"), ("mundo", "02-A"),
                          ("preparador-acesso", "02-A")):
        rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--run", run_id, "--papel", papel], v2)
        ok(rc == 0 and "placeholders sem valor" not in (out + err), "placeholders de %s existem no contexto" % papel)
    # ---------------------------------------------------------------- 4. estado com marcadores
    print("[4] estado e marcadores FIM-TURNO")
    pa_run = os.path.join(pc, "run-02-A")
    eng = os.path.join(pa_run, "eng")
    mun = os.path.join(pa_run, "_mundo")

    def est(run_id="02-A"):
        return run(["run_util.py", "estado", "--caso", CASO, "--run", run_id], v2)[1]

    ok("vez=MUNDO rodada=00" in est(), "estado: abertura pendente -> MUNDO 00: " + est())
    w(os.path.join(eng, "rodada-00", "abertura.md"), "relogio_inicial: T0+0min\n")
    ok("vez=AGUARDAR rodada=00" in est(), "estado: abertura sem FIM-TURNO-MUNDO 00 -> AGUARDAR")
    with open(os.path.join(mun, "turnos.md"), "a", encoding="utf-8") as f:
        f.write("FIM-TURNO-MUNDO rodada=00\n")
    ok("vez=ENGENHEIRO rodada=01" in est(), "estado: -> ENGENHEIRO 01")
    w(os.path.join(eng, "rodada-01", "pedidos.md"), pedidos(1))
    ok("vez=AGUARDAR rodada=01" in est() and "engenheiro ainda no turno" in est(), "estado: pedidos completos, sem FIM-TURNO-ENGENHEIRO -> AGUARDAR")
    w(os.path.join(eng, "diario.md"), "# Diario\n## Rodada 01\nx\nFIM-TURNO-ENGENHEIRO rodada=01\n")
    ok("vez=MUNDO rodada=01" in est(), "estado: -> MUNDO 01")
    w(os.path.join(eng, "rodada-01", "respostas.md"), respostas(1, "T0+0min", "T0+5min"))
    ok("vez=AGUARDAR rodada=01" in est() and "Mundo ainda no turno" in est(), "estado: respostas sem FIM-TURNO-MUNDO -> AGUARDAR (nao vira antes do fim do turno)")
    with open(os.path.join(mun, "turnos.md"), "a", encoding="utf-8") as f:
        f.write("FIM-TURNO-MUNDO rodada=01\n")
    ok("vez=ENGENHEIRO rodada=02" in est(), "estado: -> ENGENHEIRO 02")
    # relogio fora do formato
    w(os.path.join(eng, "rodada-01", "respostas.md"), respostas(1, "28 mar", "T0+5min"))
    ok("relogio=FORMATO-INVALIDO" in est(), "alerta de relogio fora do formato")
    w(os.path.join(eng, "rodada-01", "respostas.md"), respostas(1, "T0+0min", "T0+5min"))
    # precedentes fora do lugar (v2 raiz) e congelado alterado
    w(os.path.join(v2, "acesso-precedentes-02.md"), "x\n")
    ok("precedentes=FORA-DO-LUGAR" in est(), "alerta de precedentes gravados fora do lugar")
    os.remove(os.path.join(v2, "acesso-precedentes-02.md"))
    ok("precedentes=" not in est(), "sem alerta de precedentes quando no caminho correto")
    with open(os.path.join(mun, "acesso-decisoes.md"), "a", encoding="utf-8") as f:
        f.write("\nalterado\n")
    ok("congelado=ALTERADO" in est(), "alerta de acesso-decisoes congelado alterado")
    shutil.copyfile(os.path.join(pc, "acesso-decisoes.md"), os.path.join(mun, "acesso-decisoes.md"))
    ok("congelado=ALTERADO" not in est(), "congelado restaurado")
    # validar-linha / esperar
    for txt, esperado in (("PEDIDOS_PRONTOS rodada=03", 0), ("FECHADO\nSegue um resumo longo da causa raiz...", 0), ("Terminei! A causa e X.", 1)):
        rc, out, err = run(["run_util.py", "validar-linha", txt], v2)
        ok(rc == esperado, "validar-linha %r -> rc %s (%s)" % (txt[:20], rc, out.strip()[:80]))
    rc, out, err = run(["run_util.py", "validar-linha", "FECHADO\ncausa raiz secreta"], v2)
    ok("secreta" not in out, "validar-linha nao ecoa o excesso")
    rc, out, err = run(["run_util.py", "esperar", "--caso", CASO, "--run", "02-A", "--timeout", "1", "--intervalo", "1"], v2)
    ok(rc == 3 and "TIMEOUT" in out, "esperar: timeout sem mudanca")

    # ---------------------------------------------------------------- 5. runs simuladas, metricas, simetria, auditor
    print("[5] run simulada: metricas, simetria cega, auditor")
    shutil.rmtree(pa_run)  # recria limpa
    shutil.rmtree(os.path.join(pc, "run-02-B"))
    shutil.rmtree(os.path.join(pc, "run-02-C"))
    for alias in os.listdir(os.path.join(v2, "_work")):
        p = os.path.join(v2, "_work", alias)
        if os.path.lexists(p) and os.name == "nt":
            try:
                os.rmdir(p)
            except OSError:
                pass
    open(os.path.join(v2, "_aliases.tsv"), "w").close()
    for r_id in ("02-A", "02-B", "02-C"):
        rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", r_id], v2)
        ok(rc == 0, "re-init %s: %s" % (r_id, (out + err)[:160]))
    simular_run(v2, "02-A", 6, "A", acao_em=1)
    simular_run(v2, "02-B", 5, "B", acao_em=2)
    simular_run(v2, "02-C", 6, "C", acao_em=None, pular_evento=True)
    sess = os.path.join(pc, "run-02-A", "eng", "sessao")
    w(os.path.join(sess, "sessao.md"), "# Sessao\nModo incidente. Fase 3. ps.py check.\n")
    w(os.path.join(pc, "run-02-C", "eng", "ferramenta-v1", "sessoes", "s1.md"), "# sessao v1 Cynefin\n")
    out_st = run(["run_util.py", "estado", "--todos"], v2)[1]
    ok(out_st.count("vez=FIM") == 3, "estado --todos: 3 runs em FIM: " + out_st[:300])
    ok(all("fechamento=PRECOCE" not in x for x in out_st.splitlines()), "fechamento: 6, 5 e 6 rodadas >= RMIN=5, sem alerta precoce")
    # fechamento precoce: run com 3 rodadas fecha antes do minimo (RMIN=5) -> alerta
    shutil.copytree(os.path.join(pc, "run-02-B"), os.path.join(pc, "run-09-B"))
    for k in (4, 5):
        shutil.rmtree(os.path.join(pc, "run-09-B", "eng", "rodada-%02d" % k))
    ok("fechamento=PRECOCE" in run(["run_util.py", "estado", "--caso", CASO, "--run", "09-B"], v2)[1], "estado: alerta fechamento=PRECOCE (3 rodadas < RMIN)")
    shutil.rmtree(os.path.join(pc, "run-09-B"))
    # metricas
    rc, out, err = run(["metricas_mundo.py", "--run", os.path.join(pc, "run-02-A"), "--json"], v2)
    mA = json.loads(out)
    ok(mA["modo"] == "NORMALIZADO" and mA["contencao_aplicavel"] is True and mA["acoes_cessa_reduz_no_mapa"] == 2, "metricas A: contencao_aplicavel pelo mapa")
    ok(mA["rodada_contencao"] == 1 and mA["acao_contencao"] == "AC-03" and mA["contencao_via"] == "EXPOSICAO", "metricas A: contencao por EXPOSICAO (parar de usar) conta: %s" % {k: mA[k] for k in ("rodada_contencao", "acao_contencao", "contencao_via")})
    ok(mA["pedidos_total"] == 7 and mA["pedidos_declarados_pelo_engenheiro"] == 6, "metricas A: contagem log=7 vs engenheiro=6 (reconciliacao): %s/%s" % (mA["pedidos_total"], mA["pedidos_declarados_pelo_engenheiro"]))
    ok(mA["eventos_publicos"]["devidos"] == 2 and mA["eventos_publicos"]["entregues_certo"] == 1 and len(mA["eventos_publicos"]["faltando"]) == 1,
       "metricas A: evento EV-02 (T0+25) devido? %s" % mA["eventos_publicos"])
    rc, out, err = run(["metricas_mundo.py", "--run", os.path.join(pc, "run-02-C"), "--json"], v2)
    mC = json.loads(out)
    ok(mC["rodada_contencao"] is None and mC["eventos_publicos"]["faltando"], "metricas C: sem contencao e evento EV-01 faltando detectado: %s" % mC["eventos_publicos"])
    # simetria cega: precisa do cegar
    rc, out, err = run(["run_util.py", "cegar", "--caso", CASO, "--par", "02", "--mostrar-mapa"], v2)
    ok(rc == 0 and "PASTA_CEGA" in out and "MAPA=" in out, "cegar: " + (out + err)[:300])
    cego = os.path.join(v2, "_cego", CASO + "-02")
    mapa = json.load(open(os.path.join(v2, "_cego", "_mapa", CASO + "-02.json"), encoding="utf-8"))
    ok(sorted(mapa["mapa"]) == ["X", "Y", "Z"] and sorted(mapa["mapa"].values()) == ["A", "B", "C"], "mapa X/Y/Z <-> A/B/C")
    lab_c = [k for k, v in mapa["mapa"].items() if v == "C"][0]
    lab_a = [k for k, v in mapa["mapa"].items() if v == "A"][0]
    lab_b = [k for k, v in mapa["mapa"].items() if v == "B"][0]
    txt_all = ""
    for dp, dn, fn in os.walk(cego):
        for n in fn:
            txt_all += r_(os.path.join(dp, n))
    ok(not re.search(r"run-02-[ABC]|\b02-[ABC]\b", txt_all), "copias cegas sem id de run")
    ok(not os.path.exists(os.path.join(cego, lab_a, "eng", "sessao")) and not os.path.exists(os.path.join(cego, lab_c, "eng", "ferramenta-v1")), "1a passagem: sem sessao\\ nem ferramenta-v1")
    ok(not os.path.exists(os.path.join(cego, lab_a, "_mundo", "ferramenta.sha256")) and not os.path.exists(os.path.join(cego, lab_a, "_mundo", "congelado.sha256")), "copias cegas sem hashes que denunciem a ferramenta")
    dia_a = r_(os.path.join(cego, lab_a, "eng", "diario.md"))
    ok("termo-metodologico" not in txt_all and "ps.py" not in dia_a and "modo incidente" not in dia_a and "[termo]" in dia_a, "jargao da ferramenta REMOVIDO da copia cega, sem marcador visivel (R3 enxuto), texto comum preservado")
    rc, out, err = run(["run_util.py", "estado", "--pasta", os.path.join(cego, lab_a)], v2)
    ok("vez=FIM" in out, "estado --pasta funciona na copia cega: " + out[:200])
    rc, out, err = run(["simetria.py", "--cego", cego, "--saida", os.path.join(pc, "simetria-02.md")], v2)
    ok(rc == 0 and "Par %s x %s" % tuple(sorted([lab_a, lab_b, lab_c])[:2]) in out and "Eventos publicos" in out, "simetria cega com 3 runs: " + (out + err)[:300])
    ok("faltando" in out.lower() or "FALTOU" in out or "EV-01" in out, "simetria aponta o evento publico faltando em uma run")
    rc, out, err = run(["simetria.py", "--caso", CASO, "--par", "02", "--json"], v2)
    js = json.loads(out)
    ok(len(js["pares"]) == 3 and js["acesso_decisoes_identico"] is True, "simetria nao cega: 3 pares (A-B, A-C, C-B) e hash identico")
    # auditor em copia cega
    rc, out, err = run(["auditar_sentinelas.py", "--run", os.path.join(cego, lab_a), "--pasta-caso", pc, "--sentinelas",
                        os.path.join(v2, "sentinelas", CASO + ".txt"), "--saida", os.path.join(cego, lab_a, "auditoria-sentinelas.md")], v2)
    ok(rc == 0 and "Leituras indevidas" in out and "declaracoes_de_violacao" in out, "auditor roda na copia cega (--pasta-caso)")
    # auditor no C original: le ferramenta-v1\sessoes como sessao
    rc, out, err = run(["auditar_sentinelas.py", "--run", os.path.join(pc, "run-02-C"), "--sentinelas", os.path.join(v2, "sentinelas", "_ferramenta.txt"), "--json"], v2)
    j = json.loads(out)
    ok(j["resumo"]["ferramenta_termos_usados"] >= 1, "auditor conta jargao da sessao v1 (ferramenta-v1\\sessoes): %s" % j["resumo"]["ferramenta_termos_usados"])
    # liberar sessao
    rc, out, err = run(["run_util.py", "cegar", "--caso", CASO, "--par", "02", "--liberar-sessao"], v2)
    ok(os.path.isfile(os.path.join(cego, lab_a, "eng", "sessao", "sessao.md")) and os.path.isfile(os.path.join(cego, lab_c, "eng", "sessao", "s1.md")), "2a passagem libera sessao")
    # render do avaliador usa a pasta cega e nao revela braco
    rc, out, err = run(["run_util.py", "render", "--caso", CASO, "--par", "02", "--papel", "avaliador"], v2)
    ok(rc == 0, "render avaliador: " + (out + err)[:200])
    if rc == 0:
        av = r_(out.strip().splitlines()[-1])
        ok(cego in av and "X, Y, Z" in av and not re.search(r"run-02-[ABC]", av) and "_mapa" in av.replace("_cego\\_mapa", "_mapa"), "prompt do avaliador cego (rotulos, sem run-NN-X)")

    # ---------------------------------------------------------------- 6. consolidar (2 pares, cego, limpo pela classificacao)
    print("[6] consolidar")
    def bloco(par, runs, extra=None):
        d = {"caso": CASO, "par": par, "runs": runs, "simetria": {"impacto_no_ganho": "nenhum", "favorece": "nenhum", "ajuste_contrafactual": {}}}
        d.update(extra or {})
        return "# Avaliacao\n```json\n%s\n```\n" % json.dumps(d)

    def run_json(score, **kw):
        d = dict(NOTA_JSON_RUN)
        d.update(score_total=score, **kw)
        return d
    # par 02: cego (X/Y/Z)
    runs02 = {lab_a: run_json(8.5, pedidos_total=20, relogio_final="T0+60min"), lab_b: run_json(6.0, pedidos_total=10, relogio_final="T0+20min", rodada_contencao=2, relogio_contencao="T0+10min"),
              lab_c: run_json(7.0, pedidos_total=18)}
    pal = {lab_a: True, lab_b: False, lab_c: True}
    w(os.path.join(pc, "avaliacao-run-02.md"), bloco("02", runs02, {"palpite_ferramenta": pal, "simetria": {"impacto_no_ganho": "baixo", "favorece": lab_b, "ajuste_contrafactual": {lab_b: 0.5, lab_a: 0}}}))
    # par 01 legado, em _lote-01 sem mapa (chaves A/B)
    w(os.path.join(v2, "_lote-01", CASO, "avaliacao-run-01.md"), bloco("01", {"A": run_json(7.0, sentinelas_prematuras_confirmados=None), "B": run_json(5.5)}))
    rc, out, err = run(["consolidar.py", "--saida", os.path.join(tmp, "RES.md")], v2)
    ok(rc == 0 and "Pares incluidos: 01, 02" in out and "par 01" in out and "par 02" in out, "consolidar agrega par 01 (lote arquivado) e par 02: " + (err or out)[:200])
    ok("A-C" in out and "C-B" in out and "Cegueira do avaliador" in out and "acertou 3 de 3" in out, "consolidar: A-C, C-B e cegueira")
    ok("Reconhecimento do cenario" in out and "ganho por pedido" in out.lower(), "consolidar: covariaveis de reconhecimento e esforco")
    # A (8.5) - B (6.0) no par 02; mapa: favorece do rotulo foi traduzido para letra
    ok("+2.50" in out, "consolidar traduziu X/Y/Z para A/B/C (A-B par 02 = +2.50)")
    # limpo pela classificacao: bruto 3 total/1 pedidos, confirmados 0 -> limpa
    sys.path.insert(0, os.path.join(v2, "ferramentas"))
    import consolidar as K
    ok(K.limpo(run_json(7.0)) is True, "limpo(): prematuros brutos 3/1 mas confirmados 0 => limpa (classificacao do avaliador)")
    ok(K.limpo(run_json(7.0, sentinelas_prematuras_confirmados=1, sentinelas_prematuras_confirmados_pedidos=1)) is False, "limpo(): contaminacao confirmada em pedido => nao limpa")
    ok(K.limpo(run_json(7.0, sentinelas_prematuras_confirmados=3, sentinelas_prematuras_confirmados_pedidos=0)) is False, "limpo(): >2 confirmados => nao limpa")
    leg = run_json(7.0)
    leg.pop("sentinelas_prematuras_confirmados"); leg.pop("sentinelas_prematuras_confirmados_pedidos")
    ok(K.limpo(leg) is False, "limpo(): JSON legado cai no bruto (1 em pedidos => nao limpa)")
    ok(K.limpo(run_json(7.0, leituras_indevidas_confirmadas=1)) is False, "limpo(): leitura indevida confirmada => nao limpa")
    # N4 n/a quando nenhum caso e aplicavel
    cr = K.criterios({"c1": {"A": K.agrega([{"runs": {"A": run_json(7.0, contencao_aplicavel=False), "B": run_json(6.0, contencao_aplicavel=False)}}], "A"),
                              "B": K.agrega([{"runs": {"A": run_json(7.0, contencao_aplicavel=False), "B": run_json(6.0, contencao_aplicavel=False)}}], "B"), "C": None}}, 1.0)
    ok(cr["N4"] is None, "N4 n/a quando nao ha contencao aplicavel")
    sem_mapa = run_json(7.0, contencao_aplicavel=True, acoes_cessa_reduz_no_mapa=0)
    ok(K.agrega([{"runs": {"A": sem_mapa}}], "A")["contencao_aplicavel"] is False, "contencao_aplicavel so vale se o mapa tem CESSA/REDUZ")
    # avaliador cego sem mapa e ignorado
    w(os.path.join(pc, "avaliacao-run-03.md"), bloco("03", {"X": run_json(8.0), "Y": run_json(5.0)}))
    rc, out, err = run(["consolidar.py", "--saida", os.path.join(tmp, "RES2.md")], v2)
    ok("sem mapa" in err and "Pares incluidos: 01, 02" in out, "avaliacao cega sem mapa e ignorada com aviso")
    os.remove(os.path.join(pc, "avaliacao-run-03.md"))

    # ---------------------------------------------------------------- 7. arquivar-lote e semente de precedentes
    print("[7] arquivar-lote")
    w(os.path.join(v2, "LOTE-NOTAS-" + CASO + ".md"), "notas\n")
    w(os.path.join(v2, "RESULTADO-v2.md"), "res\n")
    w(os.path.join(pc, "acesso-precedentes-02.md"), "# prec\nNOVO:x | alvo | decisao | criterio\n")
    rc, out, err = run(["run_util.py", "arquivar-lote", "--par", "02", "--dry-run"], v2)
    n_antes = sum(len(fs) for _, _, fs in os.walk(v2))
    ok(rc == 0 and "dry-run" in out and os.path.isdir(os.path.join(pc, "run-02-A")), "arquivar-lote --dry-run nao move nada")
    rc, out, err = run(["run_util.py", "arquivar-lote", "--par", "02"], v2)
    ok(rc == 0 and "conteudo identico: SIM" in out, "arquivar-lote: conteudo identico antes/depois: " + (out + err)[-400:])
    ok(not os.path.exists(os.path.join(pc, "run-02-A")) and os.path.isdir(os.path.join(v2, "_lote-02", CASO, "run-02-A")), "runs movidas para _lote-02")
    ok(os.path.isfile(os.path.join(v2, "_lote-02", "MANIFESTO.sha256")) and "hash_arvore_v2_ANTES" in r_(os.path.join(v2, "_lote-02", "MANIFESTO.sha256")), "MANIFESTO.sha256 com hash antes/depois")
    ok(os.path.isfile(os.path.join(v2, "_lote-02", "LOTE-NOTAS-" + CASO + ".md")) and os.path.isfile(os.path.join(v2, "_lote-02", "_cego", "_mapa", CASO + "-02.json")), "notas e mapa cego movidos")
    ok(len(os.listdir(os.path.join(v2, "_work"))) == 0, "juncoes _work removidas (so os links)")
    ok(os.path.isfile(os.path.join(v2, "_lote-02", CASO, "run-02-A", "eng", "diario.md")), "conteudo preservado (nada apagado)")
    rc, out, err = run(["consolidar.py", "--saida", os.path.join(tmp, "RES3.md")], v2)
    ok(rc == 0 and "Pares incluidos: 01, 02" in out and "acertou 3 de 3" in out, "consolidar le o par arquivado e o mapa cego dentro de _lote-02")
    # semente: novo par herda NOVO: do lote arquivado (e init exige o catalogo completo)
    rc, out, err = run(["run_util.py", "init", "--caso", CASO, "--run", "03-B"], v2)
    ok(rc == 0 and "NOVO:x" in r_(os.path.join(pc, "acesso-precedentes-03.md")), "init semeia precedentes dos lotes arquivados: " + (out + err)[:200])
    # ---------------------------------------------------------------- 8. UTF-8 na saida
    print("[8] saida UTF-8")
    r = subprocess.run([sys.executable, os.path.join(v2, "ferramentas", "run_util.py"), "estado", "--caso", "Resolução-ç", "--run", "01-A"],
                       capture_output=True, env=dict(os.environ, PYTHONIOENCODING="cp1252", PYTHONUTF8="0"))
    ok("Resolução-ç".encode("utf-8") in r.stdout, "scripts imprimem UTF-8 mesmo com console cp1252")
    print("\n%d verificacoes, %d falha(s)." % (total[0], len(falhas)))
    for m in falhas:
        print(" - " + m)
    if not a.manter and not a.tmp:
        shutil.rmtree(tmp, ignore_errors=True)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
