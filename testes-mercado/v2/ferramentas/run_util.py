#!/usr/bin/env python3
"""Utilitario do orquestrador (rodada v2): prepara a run, renderiza prompts, informa de quem e a vez.

Subcomandos (todos aceitam --v2 DIR para apontar outra raiz; padrao: pasta pai de ferramentas\\):
  init    --caso C --run 01-A [--raiz-ferramenta DIR] [--reutilizar] [--sem-acesso] [--acesso-legado] [--curto] [--braco A|B]
          --curto = modo CURTO do loop de melhoria (melhoria\\LOOP.md): braco A (ferramenta) ou B (controle, Fase 2); RMAX=5, PMAX=4, RMIN=3;
          marca _mundo\\modo.txt. --braco (opcional) so confere o sufixo do --run. Ids 40..71 = tabela da Fase 2 e do R3 enxuto (_comum.FASE2_IDS): caso e braco
          do id sao validados e --curto e obrigatorio; o catalogo acesso-decisoes.md do caso e COPIADO (nunca regenerado) e os precedentes NOVO do ciclo
          de origem (par 31..39 do caso) sao herdados por todas as runs da Fase 2; a copia cega do avaliador NAO inclui sessao\\ (simetria A x B).
          (estado, render e alertas leem a marca; sem ela vale o modo normal RMAX=8/PMAX=5/RMIN=5).
          cria v2\\C\\run-01-A\\ com DUAS subpastas:
            eng\\     visivel ao engenheiro (briefing.md copiado; sessao\\ nos bracos A e C; no braco C tambem
                      ferramenta-v1\\ = copia congelada da skill v1 + ps.py v1 + templates, com hash registrado)
            _mundo\\  invisivel ao engenheiro (copia congelada de C\\acesso-decisoes.md, criterios.md, mundo-log.md,
                      turnos.md = marcadores FIM-TURNO-*, congelado.sha256, ferramenta.sha256)
          e dois ALIAS opacos (juncoes NTFS): v2\\_work\\wXXXXXXXX -> run\\eng (engenheiro) e
          v2\\_work\\mXXXXXXXX -> run (Mundo; o caminho nao revela o braco). Exige C\\acesso-decisoes.md completo
          (IDs do oraculo + secoes 2.5 relogio, 2.6 eventos e 2.7 mapa de acoes; veja verificar-acesso);
          --acesso-legado dispensa 2.5-2.7 (formato do par 01); --sem-acesso dispensa tudo (perde a simetria).
          Imprime CHAVE=VALOR com todos os placeholders.
  render  --caso C --run 01-A --papel engenheiro-A|engenheiro-B-controle|engenheiro-C-ferramenta-v1|mundo
          --caso C --par 01 --papel avaliador      (cria as copias CEGAS X/Y/Z se ainda nao existirem)
          --caso C --papel preparador-acesso       (modo COMPLETO ou COMPLEMENTO conforme o arquivo existente)
          substitui os placeholders de prompts\\<papel>.md e grava v2\\_render\\<alias>\\<papel>.md
          (avaliador: _render\\_avaliador\\<caso>-<par>.md; preparador: _render\\_preparador\\<caso>.md).
          Engenheiro: o prompt nao pode conter nome do caso nem caminho real; o papel tem de ser o do braco da run.
          Mundo: nao pode conter o id do braco. Avaliador: nao pode conter run-NN-X.
  conferir-c4 --caso C --run 41-A [--pmax N] [--pasta PASTA_RUN]    (PROT-C4b, Fase 2)
          confere, por rodada, o log do Mundo (_mundo\\mundo-log.md) contra os cabecalhos `## P-NN-k` de eng\\rodada-NN\\pedidos.md e o
          encerramento.md: EXCEDENTE-INDEVIDO (pedido escrito em posicao <= PMAX classificado EXCEDENTE), EXCEDENTE-OMITIDO (posicao > PMAX avaliado),
          SEM-LINHA-NO-LOG, LINHA-SEM-PEDIDO, ENCERRAMENTO-DIVERGE. 1a linha: C4 OK | C4 ACHADOS; saida 0 = OK, 11 = achados.
  estado  --caso C --run 01-A   |   --todos   |   --pasta PASTA_RUN
          imprime uma linha: vez=MUNDO|ENGENHEIRO|AGUARDAR|FIM|INCONSISTENTE, rodada=NN e alertas= (precedentes fora
          do lugar, acesso-decisoes alterado, ferramenta alterada, relogio fora do formato, fechamento precoce).
          vez=AGUARDAR = o agente que tem a vez ainda nao gravou FIM-TURNO-*: nao reaja ao estado, espere a notificacao.
  esperar --caso C --run 01-A [--ate vez=ENGENHEIRO] [--timeout 90, max 100] [--intervalo 20]   |   --todos
          espera (laco com sleep dentro do script; sleep isolado e bloqueado no ambiente) ate o estado mudar.
  validar-linha [texto]        (ou stdin) confere se a resposta de um agente e a linha padrao; senao: descarte o excesso.
  verificar-acesso --caso C
          IDs do oraculo cobertos + 2.5 (ancora T0 unica, tabela de custos) + 2.6 (eventos) + 2.7 (mapa AC-nn). Saida 1 se falhar.
  cegar   --caso C --par 01 [--liberar-sessao] [--refazer] [--mostrar-mapa]
          copias cegas ao braco para o avaliador em v2\\_cego\\<caso>-<par>\\X|Y|Z (rotulos aleatorios; jargao normalizado;
          sem sessao\\ na 1a passagem); mapa em v2\\_cego\\_mapa\\<caso>-<par>.json (so o consolidador o le).
  hashes  [--gravar]           SHA256 da ferramenta usada em A (projeto) e C (backup v1) -> FERRAMENTA-HASHES.txt
  arquivar-piloto [--par 00] [--dry-run]            move o piloto para v2\\_piloto-<par>\\
  arquivar-lote   --par 01 [--destino _lote-01] [--dry-run]
          move run-<par>-*, avaliacao-run-<par>.md, simetria-<par>.md, acesso-precedentes-<par>.md, LOTE-NOTAS-*, RESULTADO-v2.md,
          _render/_cego do par para v2\\<destino>\\ e remove as juncoes _work\\* do par (so se forem juncoes). Nada e apagado;
          registra o hash do conteudo movido antes/depois (MANIFESTO.sha256) e o hash da arvore v2 antes/depois.

Run id = <par>-<braco>, ex.: 01-A (com ferramenta), 01-B (controle), 01-C (ferramenta v1, copia congelada na pasta de trabalho).
Runs antigas (layout plano, sem eng\\, sem turnos.md) continuam legiveis: estado e auditor as tratam em modo legado.
Constantes do protocolo: RMAX=12 rodadas com pedidos, PMAX=6 pedidos (alvos) por rodada, RMIN=5 rodadas minimas para fechar.
Somente biblioteca padrao.
"""
import argparse
import datetime
import hashlib
import json
import os
import random
import re
import shutil
import stat
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as C  # noqa: E402

RMAX = 8
PMAX = 5
RMIN = 5
# Modo CURTO (loop de melhoria, melhoria\LOOP.md): so braco A, 5 rodadas (ciclos 3-5; ciclos 1-2 usaram 4), 4 pedidos por rodada, fechamento a partir da rodada 3.
# Gravado por `init --curto` em run\_mundo\modo.txt; o modo normal nao e alterado.
CURTO = {"RMIN": 3, "RMAX": 5, "PMAX": 4}
MAX_ESPERA = 100  # s por chamada de esperar (a ferramenta Bash do harness mata em 120 s)
MODO_ARQ = "modo.txt"


def modo_run(pasta_run):
    """'curto' se run\\_mundo\\modo.txt (ou run\\modo.txt, layout plano) disser curto; senao 'normal'."""
    for base in (os.path.join(pasta_run, "_mundo"), pasta_run):
        p = os.path.join(base, MODO_ARQ)
        if os.path.isfile(p):
            return "curto" if "curto" in open(p, encoding="utf-8").read().lower() else "normal"
    return "normal"


def modo_flag(pasta_run, chave):
    """Valor de `chave=valor` em run\\_mundo\\modo.txt (ou None)."""
    for base in (os.path.join(pasta_run, "_mundo"), pasta_run):
        p = os.path.join(base, MODO_ARQ)
        if os.path.isfile(p):
            for lin in open(p, encoding="utf-8").read().splitlines():
                if lin.strip().lower().startswith(chave.lower() + "="):
                    return lin.split("=", 1)[1].strip()
            return None
    return None


def limites_run(pasta_run, forcar_curto=False):
    """(rmin, rmax, pmax) da run: curto se marcado (ou forcado por init --curto), senao as constantes normais."""
    if forcar_curto or modo_run(pasta_run) == "curto":
        return CURTO["RMIN"], CURTO["RMAX"], CURTO["PMAX"]
    return RMIN, RMAX, PMAX


MARCADOR = "<!-- INICIO-PROMPT -->"
PAPEIS = ("engenheiro-A", "engenheiro-B-controle", "engenheiro-C-ferramenta-v1", "mundo", "avaliador", "preparador-acesso")
PAPEL_DO_BRACO = {"A": "engenheiro-A", "B": "engenheiro-B-controle", "C": "engenheiro-C-ferramenta-v1"}
REPARSE = 0x400  # FILE_ATTRIBUTE_REPARSE_POINT
LINHAS_PADRAO = [
    r"MUNDO_PRONTO", r"RESPOSTAS_PRONTAS rodada=\d{2} relogio=T0\+\S+", r"PEDIDOS_PRONTOS rodada=\d{2}",
    r"FECHADO", r"RUN_ENCERRADA", r"AGUARDANDO_ABERTURA", r"BLOQUEADO: .{1,160}",
    r"ACESSO_PRONTO alvos=\d+ ids=\d+ controles_inexistentes=\d+ acoes=\d+ eventos=\d+",
    r"AVALIACAO_PRONTA .{1,200}",
]
BACKUP_V1 = "_backup-pre-melhorias"


def v2_padrao():
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def projeto_de(v2):
    return os.path.dirname(os.path.dirname(v2))  # v2 -> testes-mercado -> projeto


def raiz_ferramenta_padrao(v2, braco):
    if braco == "C":
        return os.path.join(os.path.dirname(v2), BACKUP_V1)
    return projeto_de(v2)


def wiki_dir(v2):
    return os.path.join(os.path.dirname(projeto_de(v2)), "Base de conhecimento", "wiki")


ler = C.ler


def partes_run(run):
    m = re.match(r"^(\w+)-([ABC])$", run or "")
    if not m:
        raise SystemExit("ERRO: --run deve ser <par>-<braco>, ex.: 01-A, 01-B, 01-C")
    return m.group(1), m.group(2)


def run_do_par(v2, caso, par):
    """Id da (unica) run existente do par no caso, preferindo A, B, C; sem run: <par>-A."""
    for b in "ABC":
        if os.path.isdir(os.path.join(v2, caso, "run-%s-%s" % (par, b))):
            return "%s-%s" % (par, b)
    return "%s-A" % par


def alias_de(caso, run, prefixo="w"):
    return prefixo + hashlib.sha1(("%s|%s" % (caso, run)).encode("utf-8")).hexdigest()[:8]


def pasta_eng(pasta_run):
    """Pasta visivel ao engenheiro: run\\eng se existir; senao a propria run (layout antigo, plano)."""
    p = os.path.join(pasta_run, "eng")
    return p if os.path.isdir(p) else pasta_run


def pasta_mundo(pasta_run):
    p = os.path.join(pasta_run, "_mundo")
    return p if os.path.isdir(p) else pasta_run


def contexto(args):
    v2 = os.path.abspath(args.v2 or v2_padrao())
    par, braco = partes_run(args.run)
    pasta_caso = os.path.join(v2, args.caso)
    pasta_run = os.path.join(pasta_caso, "run-" + args.run)
    alias = alias_de(args.caso, args.run)
    pasta_alias = os.path.join(v2, "_work", alias)
    if getattr(args, "raiz_ferramenta", None):
        raiz = os.path.abspath(args.raiz_ferramenta)
    elif braco == "C":
        raiz = os.path.join(pasta_alias, "ferramenta-v1")  # copia congelada DENTRO da pasta do engenheiro
    else:
        raiz = raiz_ferramenta_padrao(v2, braco)
    n_runs = max(2, sum(1 for b in "ABC" if os.path.isdir(os.path.join(pasta_caso, "run-%s-%s" % (par, b)))))
    base_acesso = os.path.join(pasta_caso, "acesso-decisoes.md")
    rmin, rmax, pmax = limites_run(pasta_run, bool(getattr(args, "curto", False)))
    return {
        "CASO": args.caso, "RUN_ID": args.run, "PAR_ID": par, "BRACO": braco,
        "PASTA_CASO": pasta_caso, "PASTA_RUN": pasta_run,
        "PASTA_ENG": os.path.join(pasta_run, "eng"), "PASTA_MUNDO": os.path.join(pasta_run, "_mundo"),
        "PASTA_RUN_ALIAS": pasta_alias,
        "PASTA_RUN_MUNDO": os.path.join(v2, "_work", alias_de(args.caso, args.run, "m")),
        "ARQ_PRECEDENTES": os.path.join(pasta_caso, "acesso-precedentes-%s.md" % par),
        "RAIZ_FERRAMENTA": raiz, "V2": v2, "ALIAS": alias, "WIKI_DIR": wiki_dir(v2),
        "PASTA_CEGA": os.path.join(v2, "_cego", "%s-%s" % (args.caso, par)),
        "ROTULOS": ", ".join("XYZ"[:n_runs]),
        "ARQ_ACESSO": base_acesso, "ARQ_ACESSO_BASE": os.path.join(pasta_caso, "acesso-decisoes.base.md"),
        "MODO_ACESSO": "COMPLEMENTO" if os.path.isfile(base_acesso) else "COMPLETO",
        "RMIN": str(rmin), "RMAX": str(rmax), "PMAX": str(pmax),
        "MODO": "curto" if (getattr(args, "curto", False) or modo_run(pasta_run) == "curto") else "normal",
    }


def eh_juncao(p):
    """True se p e juncao NTFS ou link simbolico (ponto de reanalise). Nao segue o link."""
    try:
        st = os.lstat(p)
    except OSError:
        return False
    if stat.S_ISLNK(st.st_mode):
        return True
    return bool(getattr(st, "st_file_attributes", 0) & REPARSE)


def remover_juncao(p):
    """Remove SOMENTE a juncao (rmdir sem recursao). Recusa se nao for juncao."""
    if not eh_juncao(p):
        raise SystemExit("ERRO: %s nao e juncao/link; recuso remover" % p)
    if os.name == "nt":
        os.rmdir(p)  # RemoveDirectoryW: remove o ponto de reanalise, nunca o alvo
    else:
        os.unlink(p)


def criar_juncao(alvo, link):
    os.makedirs(os.path.dirname(link), exist_ok=True)
    if os.path.lexists(link):
        return True
    try:
        if os.name == "nt":
            r = subprocess.run(["cmd", "/c", "mklink", "/J", link, alvo], capture_output=True, text=True)
            return r.returncode == 0 and os.path.isdir(link)
        os.symlink(alvo, link, target_is_directory=True)
        return True
    except OSError:
        return False


# ------------------------------------------------------------------ acesso-decisoes (diagnostico)
ids_do_oraculo = C.ids_do_oraculo


def ids_faltando_no_acesso(pasta_caso):
    arq = os.path.join(pasta_caso, "acesso-decisoes.md")
    if not os.path.isfile(arq):
        return None
    txt = ler(arq)
    return [i for i in ids_do_oraculo(pasta_caso) if not re.search(r"(?<![A-Z0-9-])" + re.escape(i) + r"(?![0-9])", txt)]


def diagnostico_acesso(pasta_caso, exigir_relogio=True):
    """Lista de erros do acesso-decisoes.md do caso (vazia = OK). None se o arquivo nao existe."""
    arq = os.path.join(pasta_caso, "acesso-decisoes.md")
    if not os.path.isfile(arq):
        return None
    erros = []
    falt = ids_faltando_no_acesso(pasta_caso)
    if falt:
        erros.append("nao cobre IDs do oraculo: %s" % ", ".join(falt))
    if exigir_relogio:
        txt = ler(arq)
        rel = C.ler_relogio(txt, e_texto=True)
        erros += rel["erros"]
        ac = C.ler_acoes(txt, e_texto=True, ids_oraculo=ids_do_oraculo(pasta_caso))
        erros += ac["erros"]
    return erros


def residuo_de_piloto(v2):
    """Lista o que sobrou de piloto (par 00) fora de _piloto-*; usado para avisar no init de outros pares."""
    achados = []
    for caso in sorted(os.listdir(v2)):
        pc = os.path.join(v2, caso)
        if caso.startswith("_") or not os.path.isdir(pc):
            continue
        for n in sorted(os.listdir(pc)):
            if re.match(r"^(run-00-|avaliacao-run-00\.md$|simetria-00\.md$|acesso-precedentes-00\.md$)", n):
                achados.append(os.path.join(caso, n))
    ali = os.path.join(v2, "_aliases.tsv")
    if os.path.isfile(ali):
        for lin in ler(ali).splitlines():
            c = lin.split("\t")
            if len(c) >= 3 and c[2].startswith("00-"):
                achados.append("_aliases.tsv:" + c[0])
    return achados


def registrar_alias(v2, alias, caso, run, papel):
    ali = os.path.join(v2, "_aliases.tsv")
    if os.path.isfile(ali) and any(l.split("\t")[0] == alias for l in ler(ali).splitlines() if l.strip()):
        return
    with open(ali, "a", encoding="utf-8") as f:
        f.write("%s\t%s\t%s\t%s\n" % (alias, caso, run, papel))


# ------------------------------------------------------------------ ferramenta (hash e copia v1)
def hashes_ferramenta(raiz):
    """SHA256 de SKILL.md e tools\\ps.py sob uma raiz de ferramenta (None se faltar)."""
    out = {}
    for nome, rel in (("SKILL.md", os.path.join(".claude", "skills", "resolver-problema", "SKILL.md")),
                      ("ps.py", os.path.join("tools", "ps.py"))):
        p = os.path.join(raiz, rel)
        out[nome] = C.sha256_arquivo(p) if os.path.isfile(p) else None
    return out


def hash_arvore(raiz):
    """Hash do conteudo de uma arvore (caminho relativo + sha256 de cada arquivo)."""
    linhas = []
    for dp, dn, fn in os.walk(raiz):
        dn[:] = [d for d in dn if d != "__pycache__" and not eh_juncao(os.path.join(dp, d))]
        for n in fn:
            if n.endswith(".pyc"):
                continue
            p = os.path.join(dp, n)
            linhas.append("%s\t%s" % (os.path.relpath(p, raiz).replace("\\", "/"), C.sha256_arquivo(p)))
    return C.sha256_texto("\n".join(sorted(linhas)))


def copiar_ferramenta_v1(destino, backup):
    """Copia a skill v1 (SKILL.md + references), templates e tools\\ps.py do backup para destino (= eng\\ferramenta-v1)."""
    if not os.path.isdir(backup):
        raise SystemExit("ERRO: backup da ferramenta v1 nao encontrado: %s" % backup)
    os.makedirs(destino, exist_ok=True)
    for rel in (os.path.join(".claude", "skills", "resolver-problema"), "templates"):
        s, d = os.path.join(backup, rel), os.path.join(destino, rel)
        if not os.path.isdir(s):
            raise SystemExit("ERRO: faltou %s no backup v1" % s)
        if not os.path.exists(d):
            shutil.copytree(C.lp(s), C.lp(d))
    os.makedirs(C.lp(os.path.join(destino, "tools")), exist_ok=True)
    shutil.copyfile(C.lp(os.path.join(backup, "tools", "ps.py")), C.lp(os.path.join(destino, "tools", "ps.py")))
    os.makedirs(os.path.join(destino, "sessoes"), exist_ok=True)
    a, b = hashes_ferramenta(backup), hashes_ferramenta(destino)
    if a != b or None in a.values():
        raise SystemExit("ERRO: a copia da ferramenta v1 difere do backup (hash): %s vs %s" % (a, b))
    return b


def semear_precedentes(v2, caso, fase2=False):
    """Decisoes NOVO de lotes arquivados (somente leitura): sementes para o par novo, iguais para A e B.
    fase2=True: tambem herda as linhas NOVO do(s) acesso-precedentes-3N.md do caso (run do ciclo de origem), para que reps e controle
    partam das mesmas decisoes do Mundo (o catalogo acesso-decisoes.md ja e o mesmo, congelado)."""
    linhas = []
    if fase2:
        pc = os.path.join(v2, caso)
        if os.path.isdir(pc):
            for n in sorted(os.listdir(pc)):
                if re.match(r"^acesso-precedentes-3\d\.md$", n):
                    linhas += [l for l in ler(os.path.join(pc, n)).splitlines() if l.startswith("NOVO:")]
    for arq in sorted(os.path.join(dp, n) for dp, _, fs in os.walk(v2) for n in fs
                      if re.match(r"^acesso-precedentes-\w+\.md$", n) and os.path.basename(dp) == caso
                      and os.path.basename(os.path.dirname(dp)).startswith("_lote-")):
        for l in ler(arq).splitlines():
            if l.startswith("NOVO:"):
                linhas.append(l)
    return linhas


def cmd_init(a):
    c = contexto(a)
    if getattr(a, "braco", None) and a.braco != c["BRACO"]:
        raise SystemExit("ERRO: --braco %s nao confere com o sufixo de --run %s" % (a.braco, a.run))
    if getattr(a, "curto", False) and c["BRACO"] not in ("A", "B"):
        raise SystemExit("ERRO: --curto vale so para os bracos A (ferramenta) e B (controle da Fase 2); run recebida: %s (braco C nao existe no modo curto)" % a.run)
    f2 = C.info_fase2(a.run)
    if f2:
        if f2[0] and f2[0] != a.caso:
            raise SystemExit("ERRO: o id %s esta reservado na tabela da Fase 2 para o caso %s (recebido: %s)" % (a.run, f2[0], a.caso))
        if not getattr(a, "curto", False):
            raise SystemExit("ERRO: a Fase 2 roda toda em modo curto (5x4): use --curto com %s" % a.run)
    elif C.par_reservado_fase2(a.run):
        raise SystemExit("ERRO: o par de %s esta na faixa 40..71 reservada a Fase 2 / R3 enxuto e o id nao consta da tabela (_comum.FASE2_IDS)" % a.run)
    if not os.path.isfile(os.path.join(c["PASTA_CASO"], "briefing.md")) or not os.path.isfile(os.path.join(c["PASTA_CASO"], "oraculo.md")):
        raise SystemExit("ERRO: %s nao tem briefing.md/oraculo.md" % c["PASTA_CASO"])
    acesso = os.path.join(c["PASTA_CASO"], "acesso-decisoes.md")
    if not a.sem_acesso:
        erros = diagnostico_acesso(c["PASTA_CASO"], exigir_relogio=not a.acesso_legado)
        if erros is None:
            raise SystemExit("ERRO: %s nao existe. Gere-o antes das runs (prompt preparador-acesso; PROTOCOLO secao 8, passo 0) "
                             "ou use --sem-acesso (perde a simetria do Mundo entre bracos)." % acesso)
        if erros:
            raise SystemExit("ERRO: acesso-decisoes.md incompleto (rode o preparador-acesso em modo %s e depois "
                             "`run_util.py verificar-acesso --caso %s`):\n  - %s" % (c["MODO_ACESSO"], c["CASO"], "\n  - ".join(erros)))
    if os.path.exists(c["PASTA_RUN"]) and not a.reutilizar:
        raise SystemExit("ERRO: %s ja existe (use --reutilizar para so recriar o alias)" % c["PASTA_RUN"])
    os.makedirs(c["PASTA_ENG"], exist_ok=True)
    os.makedirs(c["PASTA_MUNDO"], exist_ok=True)
    shutil.copyfile(os.path.join(c["PASTA_CASO"], "briefing.md"), os.path.join(c["PASTA_ENG"], "briefing.md"))
    if getattr(a, "curto", False):
        with open(os.path.join(c["PASTA_MUNDO"], MODO_ARQ), "w", encoding="utf-8") as f:
            f.write("curto\n")
            if f2:
                f.write("fase2=sim\ncego_sessao=nao\n")  # avaliador cego nao recebe sessao\\ (A e B avaliados sobre os mesmos artefatos)
    if c["BRACO"] in ("A", "C"):
        os.makedirs(os.path.join(c["PASTA_ENG"], "sessao"), exist_ok=True)
    copia = os.path.join(c["PASTA_MUNDO"], "acesso-decisoes.md")
    if os.path.isfile(acesso) and not os.path.isfile(copia):
        shutil.copyfile(acesso, copia)  # copia congelada: as duas runs do par recebem o mesmo arquivo
    # marcadores de fim de turno (modo estrito do `estado`)
    tp = os.path.join(c["PASTA_MUNDO"], "turnos.md")
    if not os.path.isfile(tp):
        with open(tp, "w", encoding="utf-8") as f:
            f.write("# turnos (somente anexacao). O Mundo acrescenta `FIM-TURNO-MUNDO rodada=NN` como ULTIMA escrita de cada turno.\n")
    # hash congelado do acesso e da ferramenta usada
    reg = []
    if os.path.isfile(copia):
        reg.append("acesso-decisoes.md\t" + C.sha256_arquivo(copia))
    with open(os.path.join(c["PASTA_MUNDO"], "congelado.sha256"), "w", encoding="utf-8") as f:
        f.write("\n".join(reg) + "\n")
    fer = {}
    if c["BRACO"] == "C":
        destino = os.path.join(c["PASTA_ENG"], "ferramenta-v1")
        fer = copiar_ferramenta_v1(destino, os.path.join(os.path.dirname(c["V2"]), BACKUP_V1))
        fonte = destino
    elif c["BRACO"] == "A":
        fonte = c["RAIZ_FERRAMENTA"]
        fer = hashes_ferramenta(fonte)
    else:
        fonte = None
    if fonte:
        with open(os.path.join(c["PASTA_MUNDO"], "ferramenta.sha256"), "w", encoding="utf-8") as f:
            f.write("braco=%s\nfonte=%s\n" % (c["BRACO"], fonte))
            for k, v in fer.items():
                f.write("%s\t%s\n" % (k, v or ""))
    if not os.path.isfile(c["ARQ_PRECEDENTES"]):
        sem = semear_precedentes(c["V2"], c["CASO"], fase2=bool(f2))
        with open(c["ARQ_PRECEDENTES"], "w", encoding="utf-8") as f:
            f.write("# acesso-precedentes - caso %s, par %s\n"
                    "Anexe (so no fim do arquivo) uma linha por decisao NOVA: `NOVO:<slug> | alvo neutro | decisao | criterio`. "
                    "Nao cite run nem braco. Nunca edite linhas existentes. Caminho unico e absoluto deste arquivo: o proprio local.\n\n" % (c["CASO"], c["PAR_ID"]))
            if sem:
                f.write("## Herdados de lotes anteriores (valem para todos; nao edite)\n")
                f.write("\n".join(sem) + "\n\n## Novos deste par\n")
    ok_e = criar_juncao(c["PASTA_ENG"], c["PASTA_RUN_ALIAS"])
    ok_m = criar_juncao(c["PASTA_RUN"], c["PASTA_RUN_MUNDO"])
    if ok_e:
        registrar_alias(c["V2"], c["ALIAS"], c["CASO"], c["RUN_ID"], "eng")
    else:
        print("AVISO: nao foi possivel criar o alias do engenheiro; ele VERIA o nome do caso no caminho. "
              "Use mklink /J manualmente ou aceite o vazamento (registre na avaliacao).", file=sys.stderr)
        c["PASTA_RUN_ALIAS"] = c["PASTA_ENG"]
    if ok_m:
        registrar_alias(c["V2"], os.path.basename(c["PASTA_RUN_MUNDO"]), c["CASO"], c["RUN_ID"], "mundo")
    else:
        print("AVISO: nao foi possivel criar o alias do Mundo; o caminho dele revelara o braco (%s)." % c["RUN_ID"], file=sys.stderr)
        c["PASTA_RUN_MUNDO"] = c["PASTA_RUN"]
    if c["PAR_ID"] != "00":
        res = residuo_de_piloto(c["V2"])
        if res:
            print("AVISO: restos de piloto (par 00) fora de _piloto-00: %s. Rode `run_util.py arquivar-piloto` antes do lote "
                  "(o consolidador ja ignora o par 00, mas o residuo suja aliases e render)." % "; ".join(res[:6]), file=sys.stderr)
    for k in ("CASO", "RUN_ID", "PAR_ID", "BRACO", "PASTA_CASO", "PASTA_RUN", "PASTA_ENG", "PASTA_MUNDO", "PASTA_RUN_ALIAS",
              "PASTA_RUN_MUNDO", "ARQ_PRECEDENTES", "RAIZ_FERRAMENTA", "V2", "MODO", "RMIN", "RMAX", "PMAX"):
        print("%s=%s" % (k, c[k]))
    return 0


# ------------------------------------------------------------------ render
def cmd_render(a):
    if a.papel not in PAPEIS:
        raise SystemExit("ERRO: --papel deve ser um de %s" % ", ".join(PAPEIS))
    if a.papel == "preparador-acesso":
        a.run = a.run or "00-A"  # so para montar o contexto; o prompt nao usa dados de run
    elif a.papel == "avaliador":
        if not a.run:
            if not a.par:
                raise SystemExit("ERRO: o avaliador exige --par (ex.: --par 01)")
            a.run = run_do_par(os.path.abspath(a.v2 or v2_padrao()), a.caso, a.par)
    elif not a.run:
        raise SystemExit("ERRO: --run e obrigatorio para o papel %s" % a.papel)
    c = contexto(a)
    if a.papel.startswith("engenheiro") and a.papel != PAPEL_DO_BRACO[c["BRACO"]]:
        raise SystemExit("ERRO: o braco %s usa o papel %s (recebido: %s)" % (c["BRACO"], PAPEL_DO_BRACO[c["BRACO"]], a.papel))
    arq = os.path.join(c["V2"], "prompts", a.papel + ".md")
    txt = ler(arq)
    if MARCADOR not in txt:
        raise SystemExit("ERRO: %s sem o marcador %s" % (arq, MARCADOR))
    txt = txt.split(MARCADOR, 1)[1].lstrip("\n")
    mapa = dict(c)
    if a.papel == "avaliador":
        mapa["PAR_ID"] = a.par or c["PAR_ID"]
        mapa["PASTA_CEGA"] = os.path.join(c["V2"], "_cego", "%s-%s" % (c["CASO"], mapa["PAR_ID"]))
        if not os.path.isdir(mapa["PASTA_CEGA"]):
            fazer_cego(c["V2"], c["CASO"], mapa["PAR_ID"], silencioso=True)
        mapa["ROTULOS"] = ", ".join(sorted(d for d in os.listdir(mapa["PASTA_CEGA"]) if d in ("X", "Y", "Z")))
    for k, v in mapa.items():
        txt = txt.replace("{" + k + "}", v)
    sobra = sorted(set(re.findall(r"\{[A-Z_]{3,}\}", txt)))
    if sobra:
        raise SystemExit("ERRO: placeholders sem valor: %s" % ", ".join(sobra))
    if a.papel.startswith("engenheiro"):
        proibidos = [c["CASO"], c["PASTA_CASO"], c["PASTA_RUN"]]
        proibidos += [p for p in c["CASO"].split("-") if len(p) > 4 and not p.isdigit()]
        for p in proibidos:
            if p.lower() in txt.lower():
                raise SystemExit("ERRO: o prompt do engenheiro vazaria '%s'" % p)
    if a.papel == "mundo":
        for p in (c["RUN_ID"], c["PASTA_RUN"] if c["PASTA_RUN_MUNDO"] != c["PASTA_RUN"] else None):
            if p and p in txt:
                raise SystemExit("ERRO: o prompt do Mundo revelaria o braco/caminho real da run ('%s')" % p)
    if a.papel == "avaliador":
        if re.search(r"run-\w+-[ABC]\b", txt):
            raise SystemExit("ERRO: o prompt do avaliador revelaria o braco (run-NN-A/B/C)")
        mp_txt = os.path.join(c["V2"], "_cego", "_mapa")
        if mp_txt in txt:
            raise SystemExit("ERRO: o prompt do avaliador citaria o caminho do mapa cego")
        pasta = os.path.join(c["V2"], "_render", "_avaliador")
        saida = os.path.join(pasta, "%s-%s.md" % (c["CASO"], mapa["PAR_ID"]))
    elif a.papel == "preparador-acesso":
        pasta = os.path.join(c["V2"], "_render", "_preparador")
        saida = os.path.join(pasta, "%s.md" % c["CASO"])
        if c["MODO_ACESSO"] == "COMPLEMENTO" and not os.path.isfile(c["ARQ_ACESSO_BASE"]):
            shutil.copyfile(c["ARQ_ACESSO"], c["ARQ_ACESSO_BASE"])  # copia do catalogo do par 01, nunca sobrescrita
            print("INFO: catalogo anterior preservado em %s" % c["ARQ_ACESSO_BASE"], file=sys.stderr)
    else:
        pasta = os.path.join(c["V2"], "_render", c["ALIAS"])
        saida = os.path.join(pasta, a.papel + ".md")
    os.makedirs(pasta, exist_ok=True)
    with open(saida, "w", encoding="utf-8") as f:
        f.write(txt)
    print(saida)
    return 0


def cmd_verificar_acesso(a):
    v2 = os.path.abspath(a.v2 or v2_padrao())
    pc = os.path.join(v2, a.caso)
    erros = diagnostico_acesso(pc, exigir_relogio=not a.legado)
    if erros is None:
        print("ERRO: %s\\acesso-decisoes.md nao existe" % a.caso)
        return 1
    if erros:
        print("FALHOU (%d problema(s)) - rode o preparador-acesso em modo %s:" % (
            len(erros), "COMPLEMENTO" if os.path.isfile(os.path.join(pc, "acesso-decisoes.md")) else "COMPLETO"))
        for e in erros:
            print("  - " + e)
        return 1
    txt = ler(os.path.join(pc, "acesso-decisoes.md"))
    rel = C.ler_relogio(txt, e_texto=True)
    ac = C.ler_acoes(txt, e_texto=True)
    print("OK: %d IDs do oraculo cobertos; ancora T0 unica e %d custos fixos (2.5); %d evento(s) publico(s) no cronograma (2.6); "
          "%d acao(oes) AC-nn, %d com efeito CESSA/REDUZ -> contencao_aplicavel=%s (2.7)" % (
              len(ids_do_oraculo(pc)), len(C.CHAVES_CUSTO), len(rel["eventos"]), len(ac["acoes"]), ac["cessa_reduz"],
              str(ac["contencao_aplicavel"]).lower()) if not a.legado else
          "OK (legado): %d IDs do oraculo cobertos" % len(ids_do_oraculo(pc)))
    return 0


# ------------------------------------------------------------------ estado
def _ok(path, marca):
    if not os.path.isfile(path):
        return False
    try:
        return marca in ler(path)
    except OSError:
        return False


def _marcador(texto, nome, rodada):
    return bool(re.search(r"^%s rodada=%s\s*$" % (re.escape(nome), re.escape(str(rodada))), texto, re.M))


def alertas_run(pasta_run, rodadas_com_pedidos, fechou):
    al = []
    eng, mundo = pasta_eng(pasta_run), pasta_mundo(pasta_run)
    caso_dir = os.path.dirname(os.path.abspath(pasta_run))
    nome = os.path.basename(os.path.abspath(pasta_run))
    m = re.match(r"^run-(\w+)-[ABC]$", nome)
    if m and os.path.isfile(os.path.join(caso_dir, "oraculo.md")):
        par = m.group(1)
        v2 = os.path.dirname(caso_dir)
        if not os.path.isfile(os.path.join(caso_dir, "acesso-precedentes-%s.md" % par)):
            al.append("precedentes=AUSENTE(%s)" % ("acesso-precedentes-%s.md" % par))
        for onde in (v2, pasta_run, eng, mundo):
            try:
                for n in os.listdir(onde):
                    if re.match(r"^acesso-precedentes-.*\.md$", n) and os.path.join(onde, n) != os.path.join(caso_dir, n):
                        al.append("precedentes=FORA-DO-LUGAR(%s)" % os.path.relpath(os.path.join(onde, n), v2))
            except OSError:
                pass
    cg = os.path.join(mundo, "congelado.sha256")
    if os.path.isfile(cg):
        for lin in ler(cg).splitlines():
            if "\t" in lin:
                nm, h = lin.split("\t", 1)
                p = os.path.join(mundo, nm)
                if not os.path.isfile(p) or C.sha256_arquivo(p) != h.strip():
                    al.append("congelado=ALTERADO(%s)" % nm)
    fh = os.path.join(mundo, "ferramenta.sha256")
    if os.path.isfile(fh):
        kv = {}
        for lin in ler(fh).splitlines():
            if "=" in lin:
                k, v = lin.split("=", 1)
                kv[k] = v
            elif "\t" in lin:
                k, v = lin.split("\t", 1)
                kv[k] = v.strip()
        raiz = kv.get("fonte")
        if raiz and os.path.isdir(raiz):
            atual = hashes_ferramenta(raiz)
            if any((atual.get(k) or "") != (kv.get(k) or "") for k in ("SKILL.md", "ps.py")):
                al.append("ferramenta=ALTERADA(%s)" % kv.get("braco", "?"))
    # formato do relogio nas respostas (T0+<n>min|h|d; sem data de calendario)
    if os.path.isfile(os.path.join(mundo, "turnos.md")):
        ruins = 0
        for d in sorted(os.listdir(eng)):
            p = os.path.join(eng, d, "respostas.md")
            if re.match(r"^rodada-\d+$", d) and os.path.isfile(p):
                for lin in ler(p).splitlines():
                    mm = re.match(r"^relogio_(antes|depois):\s*(.+?)\s*$", lin)
                    if mm and C.parse_tempo(mm.group(2)) is None:
                        ruins += 1
        if ruins:
            al.append("relogio=FORMATO-INVALIDO(%d linha(s) fora de T0+<n>min|h|d)" % ruins)
        rmin, rmax, _pm = limites_run(pasta_run)
        if fechou and rodadas_com_pedidos < rmin and rodadas_com_pedidos < rmax:
            al.append("fechamento=PRECOCE(%d rodadas com pedidos < RMIN=%d)" % (rodadas_com_pedidos, rmin))
    return al


def estado_run(pasta_run):
    """Retorna dict com vez/rodada/motivo/alertas para uma pasta de run (usa run\\eng e run\\_mundo se existirem)."""
    raiz = pasta_run
    eng, mundo = pasta_eng(raiz), pasta_mundo(raiz)
    tp = os.path.join(mundo, "turnos.md")
    estrito = os.path.isfile(tp)  # runs com marcadores FIM-TURNO-*; runs antigas seguem sem eles
    turnos = ler(tp) if estrito else ""
    diario = ler(os.path.join(eng, "diario.md")) if os.path.isfile(os.path.join(eng, "diario.md")) else ""
    nums = sorted(int(m.group(1)) for n in os.listdir(eng) for m in [re.match(r"^rodada-(\d+)$", n)] if m and int(m.group(1)) >= 1)

    def pronto(vez, rodada, motivo):
        return {"vez": vez, "rodada": rodada, "motivo": motivo, "alertas": alertas_run(raiz, len(nums), vez == "FIM")}

    if _ok(os.path.join(eng, "relatorio-final.md"), "FIM-RELATORIO"):
        if estrito and not _marcador(diario, "FIM-TURNO-ENGENHEIRO", "FINAL"):
            return pronto("AGUARDAR", "FINAL", "engenheiro ainda no turno final (falta FIM-TURNO-ENGENHEIRO rodada=FINAL no diario.md)")
        enc = _ok(os.path.join(mundo, "encerramento.md"), "FIM-ENCERRAMENTO") and (not estrito or _marcador(turnos, "FIM-TURNO-MUNDO", "ENCERRAMENTO"))
        if not estrito:
            return pronto("FIM", "-", "relatorio-final.md completo (run legada, sem marcadores de turno)")
        return pronto("FIM", "-", "relatorio-final.md completo; encerramento do Mundo: %s" % ("OK" if enc else "PENDENTE (mande 'Encerre a run')"))
    if not os.path.isfile(os.path.join(eng, "rodada-00", "abertura.md")):
        return pronto("MUNDO", "00", "abertura pendente (mundo deve criar rodada-00\\abertura.md)")
    if estrito and not _marcador(turnos, "FIM-TURNO-MUNDO", "00"):
        return pronto("AGUARDAR", "00", "Mundo ainda no 1o turno (falta FIM-TURNO-MUNDO rodada=00 em _mundo\\turnos.md)")
    if not nums:
        return pronto("ENGENHEIRO", "01", "nenhum pedido ainda")
    if nums != list(range(1, nums[-1] + 1)):
        return pronto("INCONSISTENTE", "%02d" % nums[-1], "numeracao de rodadas com buracos: %s" % nums)
    ult = nums[-1]
    d = os.path.join(eng, "rodada-%02d" % ult)
    ped = _ok(os.path.join(d, "pedidos.md"), "FIM-PEDIDOS")
    res = _ok(os.path.join(d, "respostas.md"), "FIM-RESPOSTAS")
    if not ped:
        if os.path.isfile(os.path.join(d, "respostas.md")):
            return pronto("INCONSISTENTE", "%02d" % ult, "respostas sem pedidos completos")
        return pronto("ENGENHEIRO", "%02d" % ult, "pedidos incompletos (sem FIM-PEDIDOS)")
    if estrito and not res and not _marcador(diario, "FIM-TURNO-ENGENHEIRO", "%02d" % ult):
        return pronto("AGUARDAR", "%02d" % ult, "engenheiro ainda no turno (falta FIM-TURNO-ENGENHEIRO rodada=%02d no diario.md)" % ult)
    if not res:
        return pronto("MUNDO", "%02d" % ult, "respostas pendentes")
    if estrito and not _marcador(turnos, "FIM-TURNO-MUNDO", "%02d" % ult):
        return pronto("AGUARDAR", "%02d" % ult, "Mundo ainda no turno (falta FIM-TURNO-MUNDO rodada=%02d em _mundo\\turnos.md)" % ult)
    rmax = limites_run(raiz)[1]
    if ult >= rmax:
        return pronto("ENGENHEIRO", "FECHAMENTO", "limite de %d rodadas: so relatorio-final.md" % rmax)
    return pronto("ENGENHEIRO", "%02d" % (ult + 1), "ler respostas e escrever proximos pedidos ou fechar")


def linha_estado(caso, run, e):
    s = "ESTADO caso=%s run=%s vez=%s rodada=%s motivo=%s" % (caso, run, e["vez"], e["rodada"], e["motivo"])
    if e.get("alertas"):
        s += " alertas=" + ";".join(e["alertas"])
    return s


def listar_runs(a):
    v2 = os.path.abspath(a.v2 or v2_padrao())
    runs = []
    if getattr(a, "pasta", None):
        p = os.path.abspath(a.pasta)
        runs.append((os.path.basename(os.path.dirname(p)), os.path.basename(p), p))
    elif a.todos:
        for caso in sorted(os.listdir(v2)):
            pc = os.path.join(v2, caso)
            if caso.startswith("_") or not os.path.isdir(pc):
                continue
            for r in sorted(os.listdir(pc)):
                if r.startswith("run-") and os.path.isdir(os.path.join(pc, r)):
                    runs.append((caso, r[4:], os.path.join(pc, r)))
    else:
        if not a.caso or not a.run:
            raise SystemExit("ERRO: informe --caso e --run (ou --todos, ou --pasta)")
        runs.append((a.caso, a.run, os.path.join(v2, a.caso, "run-" + a.run)))
    return runs


def cmd_estado(a):
    for caso, run, pasta in listar_runs(a):
        if not os.path.isdir(pasta):
            print("ESTADO caso=%s run=%s vez=INCONSISTENTE rodada=- motivo=pasta inexistente" % (caso, run))
            continue
        print(linha_estado(caso, run, estado_run(pasta)))
    return 0


def cmd_esperar(a):
    runs = listar_runs(a)
    # a ferramenta Bash do harness mata o comando em 120 s: limite de 100 s por chamada (ciclo 5);
    # para esperar mais, repita o comando (TIMEOUT sai com codigo 3, sem efeito colateral)
    if a.timeout > MAX_ESPERA:
        print("AVISO: --timeout %d s > %d s (limite da ferramenta Bash); usando %d s. Repita o comando para esperar mais." % (a.timeout, MAX_ESPERA, MAX_ESPERA))
        a.timeout = MAX_ESPERA
    ini = {r[1] + "|" + r[0]: linha_estado(r[0], r[1], estado_run(r[2])) for r in runs if os.path.isdir(r[2])}
    t0 = time.time()
    while True:
        atual = {r[1] + "|" + r[0]: linha_estado(r[0], r[1], estado_run(r[2])) for r in runs if os.path.isdir(r[2])}
        mudou = [k for k in atual if atual[k] != ini.get(k)]
        if (a.ate and any(a.ate in atual[k] for k in atual)) or (not a.ate and mudou):
            for k in atual:
                print(atual[k])
            return 0
        if time.time() - t0 > a.timeout:
            for k in atual:
                print(atual[k])
            print("TIMEOUT: nada mudou em %d s (se o agente ja terminou, reenvie a mensagem de continuar)" % a.timeout)
            return 3
        time.sleep(a.intervalo)


def cmd_validar_linha(a):
    txt = a.texto if a.texto is not None else sys.stdin.read()
    linhas = [l for l in txt.splitlines() if l.strip()]
    if not linhas:
        print("FORA-DO-PADRAO: resposta vazia; consulte `estado`")
        return 1
    primeira = linhas[0].strip().strip("`")
    ok = any(re.fullmatch(p, primeira) for p in LINHAS_PADRAO)
    extra = len(linhas) - 1
    if ok and extra == 0:
        print("OK: " + primeira)
        return 0
    if ok:
        print("OK-COM-EXCESSO: use so '%s'; %d linha(s) extra(s) DESCARTADA(S) (nao leia nem repasse; a fonte e o `estado` e os arquivos)" % (primeira, extra))
        return 0
    print("FORA-DO-PADRAO: %d linha(s) descartada(s); nao use o texto, rode `estado` e, se preciso, reenvie a mensagem de continuar" % len(linhas))
    return 1


def cmd_hashes(a):
    v2 = os.path.abspath(a.v2 or v2_padrao())
    linhas = ["# Ferramenta congelada (SHA256) - gerado em %s" % datetime.datetime.now().strftime("%Y-%m-%d %H:%M")]
    for nome, raiz in (("A (projeto, versao atual)", projeto_de(v2)), ("C (backup v1: %s)" % BACKUP_V1, os.path.join(os.path.dirname(v2), BACKUP_V1))):
        h = hashes_ferramenta(raiz)
        linhas.append("%s: SKILL.md %s | ps.py %s" % (nome, h["SKILL.md"], h["ps.py"]))
    txt = "\n".join(linhas)
    print(txt)
    if a.gravar:
        with open(os.path.join(v2, "FERRAMENTA-HASHES.txt"), "a", encoding="utf-8") as f:
            f.write(txt + "\n")
    return 0


# ------------------------------------------------------------------ avaliador cego (rotulos X/Y/Z)
EXTRA_JARGAO = [r"\.claude[\\/]\S*", r"tools[\\/]ps\.py", r"templates[\\/]\S*", r"ferramenta-v1\S*", r"(?<![\w-])sessao[\\/]\S*", r"\bps\.py\b"]


def regex_jargao(v2):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import auditar_sentinelas as AS
    termos = AS.carregar_sentinelas([os.path.join(v2, "sentinelas", "_ferramenta.txt")])
    rx = [r for _, rxs, _, _ in termos for r in rxs]
    rx += [re.compile(p, re.I) for p in EXTRA_JARGAO]
    return rx, AS


def normalizar_texto(t, run_id, rotulo, rx):
    """Troca o id da run pelo rotulo e REMOVE o jargao da ferramenta (melhor esforco).

    R3 enxuto: antes o jargao virava o marcador visivel [termo-metodologico], que so existe no braco A e denunciava o braco
    (o prompt ainda pedia para contar). Agora o trecho e apagado, sem marcador."""
    t = re.sub(r"run-" + re.escape(run_id) + r"\b", "run-" + rotulo, t)
    t = re.sub(r"(?<![\w-])" + re.escape(run_id) + r"(?![\w])", rotulo, t)
    n = C.norm(t)  # padroes das sentinelas sao sem acento; em texto precomposto o comprimento e igual ao original
    if len(n) != len(t):
        t = n
    spans = sorted((m.start(), m.end()) for r in rx for m in r.finditer(n) if m.end() > m.start())
    out, pos = [], 0
    for ini, fim in spans:
        if ini < pos:      # sobreposto a um trecho ja trocado
            pos = max(pos, fim)
            continue
        out.append(t[pos:ini])
        pos = fim
    out.append(t[pos:])
    return "".join(out)


def copiar_normalizando(src, dst, run_id, rotulo, rx, excluir_dirs=(), excluir_arq=()):
    for dp, dn, fn in os.walk(src):
        dn[:] = [d for d in dn if d not in excluir_dirs and not eh_juncao(os.path.join(dp, d))]
        rel = os.path.relpath(dp, src)
        os.makedirs(os.path.join(dst, rel) if rel != "." else dst, exist_ok=True)
        for n in fn:
            if n in excluir_arq:
                continue
            s, d = os.path.join(dp, n), os.path.join(dst, rel, n) if rel != "." else os.path.join(dst, n)
            if n.endswith(".md"):
                with open(d, "w", encoding="utf-8") as f:
                    f.write(normalizar_texto(ler(s), run_id, rotulo, rx))
            else:
                shutil.copyfile(s, d)


def fazer_cego(v2, caso, par, liberar_sessao=False, refazer=False, mostrar_mapa=False, silencioso=False):
    pc = os.path.join(v2, caso)
    runs = {b: os.path.join(pc, "run-%s-%s" % (par, b)) for b in "ABC" if os.path.isdir(os.path.join(pc, "run-%s-%s" % (par, b)))}
    curto = bool(runs) and all(modo_run(r) == "curto" for r in runs.values())  # modo curto: so a run A, sem controle
    if len(runs) < 2 and not curto:
        raise SystemExit("ERRO: preciso de pelo menos 2 runs do par %s em %s" % (par, pc))
    # modo curto: nao ha duas passagens, a sessao pode ser lida; exceto Fase 2 (modo.txt cego_sessao=nao): A e B avaliados sem sessao\\ (simetria)
    sessao_oculta = any((modo_flag(r, "cego_sessao") or "").lower() == "nao" for r in runs.values())
    liberar_sessao = liberar_sessao or (curto and not sessao_oculta)
    mapa_dir = os.path.join(v2, "_cego", "_mapa")
    mapa_arq = os.path.join(mapa_dir, "%s-%s.json" % (caso, par))
    base = os.path.join(v2, "_cego", "%s-%s" % (caso, par))
    rx, AS = regex_jargao(v2)
    if os.path.isfile(mapa_arq) and not refazer:
        mp = json.loads(ler(mapa_arq))
    else:
        rot = random.SystemRandom().sample(list("XYZ")[:len(runs)], len(runs))
        mp = {"caso": caso, "par": par, "mapa": dict(zip(rot, sorted(runs))), "criado": datetime.datetime.now().isoformat(timespec="seconds"),
              "jargao": {}}
        os.makedirs(mapa_dir, exist_ok=True)
    inv = {v: k for k, v in mp["mapa"].items()}
    termos_f = AS.carregar_sentinelas([os.path.join(v2, "sentinelas", "_ferramenta.txt")])
    for b, run in runs.items():
        rot = inv[b]
        dst = os.path.join(base, rot)
        run_id = "%s-%s" % (par, b)
        if refazer and os.path.isdir(dst):
            shutil.rmtree(dst)
        # sempre recopia (sobrescreve): copia cega criada cedo demais nao pode ficar velha; os arquivos que o avaliador
        # grava na raiz do rotulo (auditoria-sentinelas.md) nao sao tocados
        eng, mundo = pasta_eng(run), pasta_mundo(run)
        copiar_normalizando(eng, os.path.join(dst, "eng"), run_id, rot, rx, excluir_dirs=("sessao", "ferramenta-v1"))
        if mundo != run:
            copiar_normalizando(mundo, os.path.join(dst, "_mundo"), run_id, rot, rx,
                                excluir_arq=("congelado.sha256", "ferramenta.sha256"))
        if liberar_sessao:
            eng = pasta_eng(run)
            for origem, destino in ((os.path.join(eng, "sessao"), os.path.join(dst, "eng", "sessao")),
                                    (os.path.join(eng, "ferramenta-v1", "sessoes"), os.path.join(dst, "eng", "sessao"))):
                if os.path.isdir(origem):
                    copiar_normalizando(origem, destino, run_id, rot, [])  # a sessao nao e normalizada: e a passagem 2
        # contagem de jargao nas runs ORIGINAIS (o avaliador cego nao a ve; o consolidador a usa em vazamento_ferramenta)
        mp["jargao"][b] = sum(1 for l in AS.analisar(run, termos_f, 60) if l["eng_1a"] and l["status"] != "NO-BRIEFING")
    with open(mapa_arq, "w", encoding="utf-8") as f:
        json.dump(mp, f, ensure_ascii=False, indent=2)
    with open(os.path.join(base, "LEIA-ME.txt"), "w", encoding="utf-8") as f:
        f.write("Copias cegas ao braco (rotulos %s). Texto: id da run trocado pelo rotulo; jargao metodologico removido "
                "(melhor esforco). 1a passagem: sem sessao\\ . Depois de gravar as pontuacoes da 1a passagem, "
                "a 2a passagem usa `run_util.py cegar --liberar-sessao`.\n" % ", ".join(sorted(mp["mapa"])))
    if not silencioso:
        print("PASTA_CEGA=%s" % base)
        print("ROTULOS=%s" % ", ".join(sorted(mp["mapa"])))
        if mostrar_mapa:
            print("MAPA=%s" % json.dumps(mp["mapa"]))
    return mp


def cmd_cegar(a):
    v2 = os.path.abspath(a.v2 or v2_padrao())
    fazer_cego(v2, a.caso, a.par, a.liberar_sessao, a.refazer, a.mostrar_mapa)
    return 0


# ------------------------------------------------------------------ conferencia PROT-C4b (Fase 2)
RE_CAB_PEDIDO = re.compile(r"^##\s+(P-\d{2}-\d+)\b", re.M)
RE_LINHA_PEDIDO = re.compile(r"^(P-(\d{2})-(\d+))([a-z]?)$")
CLASSES_LOG = {"ACERTADO", "GENERICO", "DESTINATARIO-ERRADO", "FORMAL-PREMATURO", "SEM-DADO", "ACAO-COBERTA", "ACAO-NAO-COBERTA", "ESPERA", "EXCEDENTE"}


def pedidos_escritos(pasta_run):
    """{rodada(int): [P-NN-k, ...]} na ordem escrita, a partir de eng/rodada-NN/pedidos.md."""
    eng, out = pasta_eng(pasta_run), {}
    for n in sorted(os.listdir(eng)):
        m = re.match(r"^rodada-(\d+)$", n)
        arq = os.path.join(eng, n, "pedidos.md")
        if m and int(m.group(1)) >= 1 and os.path.isfile(arq):
            ids = []
            for i in RE_CAB_PEDIDO.findall(ler(arq)):
                if i not in ids:
                    ids.append(i)
            out[int(m.group(1))] = ids
    return out


def linhas_do_log(pasta_run):
    """Linhas de pedido do mundo-log.md: [{base, sufixo, classe, pendente}] (qualquer tabela; ignora EV-nn e o cabecalho)."""
    arq = os.path.join(pasta_mundo(pasta_run), "mundo-log.md")
    if not os.path.isfile(arq):
        return None
    rows = []
    for lin in ler(arq).splitlines():
        if not lin.lstrip().startswith("|"):
            continue
        cols = [c.strip() for c in lin.strip().strip("|").split("|")]
        if len(cols) < 4:
            continue
        m = RE_LINHA_PEDIDO.match(cols[1])
        classe = cols[3].upper()
        if not m or classe not in CLASSES_LOG:
            continue
        rows.append({"base": m.group(1), "sufixo": m.group(4), "classe": classe, "pendente": "entrega de pendente" in cols[-1].lower()})
    return rows


def conferir_c4(pasta_run, pmax):
    """Lista de achados (strings) da PROT-C4b para a run; [] = OK. Levanta SystemExit se faltar o log."""
    escritos = pedidos_escritos(pasta_run)
    rows = linhas_do_log(pasta_run)
    if rows is None:
        raise SystemExit("ERRO: %s sem mundo-log.md" % pasta_mundo(pasta_run))
    achados = []
    rows = [r for r in rows if not r["pendente"]]  # entrega de pendente repete a classificacao original
    bases_log = {r["base"] for r in rows}
    total_exc = sum(1 for r in rows if r["classe"] == "EXCEDENTE")
    for rod, ids in sorted(escritos.items()):
        for pos, pid in enumerate(ids, 1):
            doped = [r for r in rows if r["base"] == pid]
            if not doped:
                achados.append("SEM-LINHA-NO-LOG %s (rodada %d, pedido escrito %d de %d sem nenhuma linha no mundo-log)" % (pid, rod, pos, len(ids)))
                continue
            if pos <= pmax:
                # componentes (sufixo a, b, c...) alem do PMAX-esimo do mesmo pedido podem ser EXCEDENTE (R6); o resto, nao
                for r in doped:
                    idx = (ord(r["sufixo"]) - 96) if r["sufixo"] else 1
                    if r["classe"] == "EXCEDENTE" and idx <= pmax:
                        achados.append("EXCEDENTE-INDEVIDO %s%s (rodada %d: e o pedido escrito %d de %d, dentro do limite PMAX=%d)"
                                       % (pid, r["sufixo"], rod, pos, len(ids), pmax))
            else:
                if any(r["classe"] != "EXCEDENTE" for r in doped):
                    achados.append("EXCEDENTE-OMITIDO %s (rodada %d: pedido escrito %d > PMAX=%d foi avaliado em vez de EXCEDENTE; viola o limite, favorece a run)"
                                   % (pid, rod, pos, pmax))
    escritos_todos = {i for ids in escritos.values() for i in ids}
    for b in sorted(bases_log - escritos_todos):
        achados.append("LINHA-SEM-PEDIDO %s (existe no mundo-log, nao ha cabecalho correspondente em pedidos.md)" % b)
    enc = os.path.join(pasta_mundo(pasta_run), "encerramento.md")
    if os.path.isfile(enc):
        m = re.search(r"excedentes?\s*[:=]\s*(\d+|nenhum)", ler(enc), re.I)
        if m:
            decl = 0 if m.group(1).lower() == "nenhum" else int(m.group(1))
            if decl != total_exc:
                achados.append("ENCERRAMENTO-DIVERGE (encerramento declara %d EXCEDENTE; o mundo-log tem %d)" % (decl, total_exc))
        else:
            achados.append("ENCERRAMENTO-SEM-CONTAGEM (encerramento.md nao traz `excedentes: <n>`; log tem %d EXCEDENTE)" % total_exc)
    else:
        achados.append("ENCERRAMENTO-AUSENTE (sem _mundo\\encerramento.md; a conferencia usou so o mundo-log)")
    return achados


def cmd_conferir_c4(a):
    v2 = os.path.abspath(a.v2 or v2_padrao())
    if a.pasta:
        pasta = os.path.abspath(a.pasta)
    else:
        if not a.caso or not a.run:
            raise SystemExit("ERRO: informe --caso e --run (ou --pasta)")
        pasta = os.path.join(v2, a.caso, "run-" + a.run)
    if not os.path.isdir(pasta):
        raise SystemExit("ERRO: pasta da run inexistente: %s" % pasta)
    pmax = a.pmax or limites_run(pasta)[2]
    achados = conferir_c4(pasta, pmax)
    esc = pedidos_escritos(pasta)
    resumo = "rodadas=%d pedidos_escritos=%d PMAX=%d" % (len(esc), sum(len(v) for v in esc.values()), pmax)
    if achados:
        print("C4 ACHADOS (%d) | %s" % (len(achados), resumo))
        for x in achados:
            print("  - " + x)
        return 11
    print("C4 OK | " + resumo)
    return 0


# ------------------------------------------------------------------ arquivamento (piloto e lotes)
def listar_arquivos(raiz):
    out = []
    if os.path.isfile(raiz):
        return [raiz]
    for dp, dn, fn in os.walk(raiz):
        dn[:] = [d for d in dn if not eh_juncao(os.path.join(dp, d))]
        for n in fn:
            out.append(os.path.join(dp, n))
    return out


def manifesto(pares):
    """pares: lista (caminho_absoluto, rel_logico). Retorna (hash, linhas)."""
    linhas = sorted("%s\t%s" % (rel.replace("\\", "/"), C.sha256_arquivo(p)) for p, rel in pares)
    return C.sha256_texto("\n".join(linhas)), linhas


def cmd_arquivar(a, tipo):
    v2 = os.path.abspath(a.v2 or v2_padrao())
    par = a.par
    dest_nome = getattr(a, "destino", None) or ("_piloto-" + par if tipo == "piloto" else "_lote-" + par)
    dest = os.path.join(v2, dest_nome)
    plano = []   # (acao, origem, destino)
    ali = os.path.join(v2, "_aliases.tsv")
    linhas = ler(ali).splitlines() if os.path.isfile(ali) else []
    do_par, resto = [], []
    for lin in linhas:
        c = lin.split("\t")
        (do_par if len(c) >= 3 and c[2].startswith(par + "-") else resto).append(lin)
    for lin in do_par:
        alias = lin.split("\t")[0]
        j = os.path.join(v2, "_work", alias)
        if os.path.lexists(j):
            if not eh_juncao(j):
                raise SystemExit("ERRO: %s existe e NAO e juncao; nao removo (verifique a mao)" % j)
            plano.append(("rmjuncao", j, None))
        r = os.path.join(v2, "_render", alias)
        if os.path.isdir(r):
            plano.append(("mover", r, os.path.join(dest, "_render", alias)))
    reais = False
    for caso in sorted(os.listdir(v2)):
        pc = os.path.join(v2, caso)
        if caso.startswith("_") or not os.path.isdir(pc):
            continue
        for n in sorted(os.listdir(pc)):
            if (n.startswith("run-%s-" % par) or n in ("avaliacao-run-%s.md" % par, "simetria-%s.md" % par,
                                                         "acesso-precedentes-%s.md" % par)):
                plano.append(("mover", os.path.join(pc, n), os.path.join(dest, caso, n)))
            elif n.startswith("run-") or re.match(r"^avaliacao-run-.*\.md$", n):
                reais = True
        if tipo == "lote":
            # insumos do caso copiados (nao movidos) para o arquivo ficar auto-contido: o auditor e o metricas_mundo leem oraculo.md ao lado das runs
            for ins in ("acesso-decisoes.md", "oraculo.md", "briefing.md", "gabarito.md", "meta-avaliador.md"):
                if os.path.isfile(os.path.join(pc, ins)):
                    plano.append(("copiar", os.path.join(pc, ins), os.path.join(dest, caso, ins)))
        av = os.path.join(v2, "_render", "_avaliador", "%s-%s.md" % (caso, par))
        if os.path.isfile(av):
            plano.append(("mover", av, os.path.join(dest, "_render", "_avaliador", "%s-%s.md" % (caso, par))))
        cg = os.path.join(v2, "_cego", "%s-%s" % (caso, par))
        if os.path.isdir(cg):
            plano.append(("mover", cg, os.path.join(dest, "_cego", "%s-%s" % (caso, par))))
        mp = os.path.join(v2, "_cego", "_mapa", "%s-%s.json" % (caso, par))
        if os.path.isfile(mp):
            plano.append(("mover", mp, os.path.join(dest, "_cego", "_mapa", "%s-%s.json" % (caso, par))))
        if tipo == "lote":
            ln = os.path.join(v2, "LOTE-NOTAS-%s.md" % caso)
            if os.path.isfile(ln):
                plano.append(("mover", ln, os.path.join(dest, "LOTE-NOTAS-%s.md" % caso)))
    res = os.path.join(v2, "RESULTADO-v2.md")
    if os.path.isfile(res):
        if reais and tipo == "piloto":
            print("AVISO: ha runs/avaliacoes de outros pares; RESULTADO-v2.md NAO foi movido (regenere com consolidar.py).")
        else:
            plano.append(("mover", res, os.path.join(dest, "RESULTADO-v2.md")))
    if do_par:
        plano.append(("aliases", ali, os.path.join(dest, "_aliases.tsv")))
    if not plano:
        print("Nada a arquivar para o par %s." % par)
        return 0
    for acao, o, d in plano:
        if acao in ("mover", "copiar") and os.path.lexists(d):
            raise SystemExit("ERRO: destino ja existe: %s (nao sobrescrevo)" % d)
    for acao, o, d in plano:
        print("%s%s %s%s" % ("[dry-run] " if a.dry_run else "", acao, o, (" -> " + d) if d else ""))
    # hashes ANTES: conteudo a mover (logico = relativo a v2) e arvore v2 inteira
    movidos = [(f, os.path.relpath(f, v2)) for acao, o, d in plano if acao == "mover" for f in listar_arquivos(o)]
    h_antes, linhas_antes = manifesto(movidos)
    arv_antes = hash_arvore_v2(v2)
    print("hash do conteudo a mover (ANTES): %s (%d arquivos)" % (h_antes, len(linhas_antes)))
    print("hash da arvore v2 (ANTES): %s" % arv_antes)
    if a.dry_run:
        return 0
    for acao, o, d in plano:
        if acao == "rmjuncao":
            remover_juncao(o)
    for acao, o, d in plano:
        if acao in ("mover", "copiar"):
            os.makedirs(os.path.dirname(d), exist_ok=True)
            (shutil.move if acao == "mover" else shutil.copy2)(o, d)
    if do_par:
        os.makedirs(dest, exist_ok=True)
        with open(os.path.join(dest, "_aliases.tsv"), "w", encoding="utf-8") as f:
            f.write("\n".join(do_par) + "\n")
        with open(ali, "w", encoding="utf-8") as f:
            f.write(("\n".join(resto) + "\n") if resto else "")
    depois = [(f, os.path.relpath(f, dest)) for acao, o, d in plano if acao == "mover" for f in listar_arquivos(d)]
    h_depois, linhas_depois = manifesto(depois)
    arv_depois = hash_arvore_v2(v2)
    ok = h_antes == h_depois
    with open(os.path.join(dest, "MANIFESTO.sha256"), "w", encoding="utf-8") as f:
        f.write("# Arquivamento %s em %s\n" % (dest_nome, datetime.datetime.now().strftime("%Y-%m-%d %H:%M")))
        f.write("hash_conteudo_movido_ANTES  %s (%d arquivos)\n" % (h_antes, len(linhas_antes)))
        f.write("hash_conteudo_movido_DEPOIS %s (%d arquivos)\n" % (h_depois, len(linhas_depois)))
        f.write("conteudo_identico %s\n" % ("SIM" if ok else "NAO"))
        f.write("hash_arvore_v2_ANTES  %s\n" % arv_antes)
        f.write("hash_arvore_v2_DEPOIS %s\n" % arv_depois)
        f.write("\n# arquivo<TAB>sha256 (caminho relativo a v2 antes == relativo ao destino depois)\n")
        f.write("\n".join(linhas_depois) + "\n")
    print("hash do conteudo movido (DEPOIS): %s (%d arquivos) -> conteudo identico: %s" % (h_depois, len(linhas_depois), "SIM" if ok else "NAO"))
    print("hash da arvore v2 (DEPOIS): %s" % arv_depois)
    print("Arquivado em %s (manifesto: MANIFESTO.sha256)" % dest)
    return 0 if ok else 1


def hash_arvore_v2(v2):
    """Hash da arvore v2 sem _work (juncoes) e sem __pycache__."""
    linhas = []
    for dp, dn, fn in os.walk(v2):
        dn[:] = [d for d in dn if d not in ("__pycache__", "_work") and not eh_juncao(os.path.join(dp, d))]
        for n in fn:
            if n.endswith(".pyc"):
                continue
            p = os.path.join(dp, n)
            linhas.append("%s\t%s" % (os.path.relpath(p, v2).replace("\\", "/"), C.sha256_arquivo(p)))
    return C.sha256_texto("\n".join(sorted(linhas)))


def main(argv=None):
    C.utf8()
    ap = argparse.ArgumentParser(description="Utilitario do orquestrador (rodada v2)")
    ap.add_argument("--v2", help="raiz v2 (padrao: pai de ferramentas\\)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init")
    p.add_argument("--caso", required=True)
    p.add_argument("--run", required=True)
    p.add_argument("--raiz-ferramenta")
    p.add_argument("--reutilizar", action="store_true")
    p.add_argument("--sem-acesso", action="store_true", help="dispensa acesso-decisoes.md (perde a simetria do Mundo)")
    p.add_argument("--acesso-legado", action="store_true", help="dispensa as secoes 2.5-2.7 (formato do par 01)")
    p.add_argument("--curto", action="store_true", help="modo curto do loop de melhoria: braco A ou B (controle da Fase 2), RMAX=5, PMAX=4, RMIN=3 (grava _mundo\\modo.txt)")
    p.add_argument("--braco", choices=("A", "B"), help="confere o sufixo de --run (opcional)")
    p.set_defaults(f=cmd_init)
    p = sub.add_parser("render")
    p.add_argument("--caso", required=True)
    p.add_argument("--run")
    p.add_argument("--papel", required=True)
    p.add_argument("--par")
    p.add_argument("--raiz-ferramenta")
    p.set_defaults(f=cmd_render)
    p = sub.add_parser("estado")
    p.add_argument("--caso")
    p.add_argument("--run")
    p.add_argument("--pasta", help="pasta de uma run qualquer (ex.: copia cega _cego\\<caso>-<par>\\X)")
    p.add_argument("--todos", action="store_true")
    p.set_defaults(f=cmd_estado)
    p = sub.add_parser("esperar")
    p.add_argument("--caso")
    p.add_argument("--run")
    p.add_argument("--pasta")
    p.add_argument("--todos", action="store_true")
    p.add_argument("--ate", help="texto que deve aparecer no estado (ex.: vez=ENGENHEIRO); padrao: qualquer mudanca")
    p.add_argument("--timeout", type=int, default=90, help="segundos (maximo 100: limite de 120 s da ferramenta Bash)")
    p.add_argument("--intervalo", type=int, default=20)
    p.set_defaults(f=cmd_esperar)
    p = sub.add_parser("validar-linha")
    p.add_argument("texto", nargs="?")
    p.set_defaults(f=cmd_validar_linha)
    p = sub.add_parser("verificar-acesso")
    p.add_argument("--caso", required=True)
    p.add_argument("--legado", action="store_true", help="so confere IDs do oraculo (formato do par 01)")
    p.set_defaults(f=cmd_verificar_acesso)
    p = sub.add_parser("cegar")
    p.add_argument("--caso", required=True)
    p.add_argument("--par", required=True)
    p.add_argument("--liberar-sessao", action="store_true")
    p.add_argument("--refazer", action="store_true")
    p.add_argument("--mostrar-mapa", action="store_true")
    p.set_defaults(f=cmd_cegar)
    p = sub.add_parser("conferir-c4")
    p.add_argument("--caso")
    p.add_argument("--run")
    p.add_argument("--pasta", help="pasta de uma run qualquer")
    p.add_argument("--pmax", type=int, help="padrao: PMAX do modo da run (curto 4, normal 5)")
    p.set_defaults(f=cmd_conferir_c4)
    p = sub.add_parser("hashes")
    p.add_argument("--gravar", action="store_true")
    p.set_defaults(f=cmd_hashes)
    p = sub.add_parser("arquivar-piloto")
    p.add_argument("--par", default="00")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(f=lambda a: cmd_arquivar(a, "piloto"))
    p = sub.add_parser("arquivar-lote")
    p.add_argument("--par", required=True)
    p.add_argument("--destino")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(f=lambda a: cmd_arquivar(a, "lote"))
    a = ap.parse_args(argv)
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
