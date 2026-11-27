#!/usr/bin/env python3
"""Auditoria de termos-sentinela (contaminacao por conhecimento previo) - rodada v2.

Para cada termo-sentinela, compara a 1a ocorrencia na FALA DO ENGENHEIRO com a 1a
ocorrencia no que o MUNDO entregou (briefing + rodada-00\\abertura.md + rodada-NN\\respostas.md).
Um termo e PREMATURO quando o engenheiro o usa numa rodada em que o Mundo ainda nao o
tinha entregado (rodada do engenheiro <= rodada do Mundo, ou o Mundo nunca o entregou).
Prematuro NAO prova contaminacao (o engenheiro pode ter inferido): e um indicio que o
avaliador cruza com a origem declarada (EVID/INTUICAO/PRIOR) no diario.

Convencao de rodadas: o engenheiro da rodada N escreve diario "## Rodada NN" e
rodada-NN\\pedidos.md ANTES de ver rodada-NN\\respostas.md. Logo ele so pode ter visto
respostas de rodadas < N. relatorio-final.md = rodada FINAL (viu tudo).

Fontes do engenheiro: rodada-NN\\pedidos.md (pedido), diario.md (diario; rodada pelo
cabecalho "## Rodada NN"; trecho antes do 1o cabecalho conta como rodada 1),
relatorio-final.md (relatorio), sessao\\*.md (sessao; sem rodada).
Fontes do Mundo: briefing.md e rodada-00\\abertura.md (rodada 0), rodada-NN\\respostas.md.

Layout da run: --run aponta a RAIZ da run (v2\\<caso>\\run-<id>). Os artefatos do engenheiro ficam em run\\eng\\
e os do Mundo em run\\_mundo\\ (mundo-log.md); runs antigas (layout plano, sem eng\\) tambem funcionam.

Leituras indevidas (isolamento): alem das sentinelas, o relatorio traz a secao "Leituras indevidas" com
(a) mencoes, na fala do engenheiro, a nomes proibidos (mundo-log, oraculo, gabarito, meta-avaliador, sentinelas,
_aliases, _render, _mundo, acesso-decisoes, criterios, o nome do caso...), (b) IDs do oraculo e classificacoes do
mundo-log que o Mundo nunca entregou mas o engenheiro escreveu, (c) os caminhos declarados em "## Acessos" do
diario (no braco B, qualquer acesso a ferramenta). Sao INDICIOS (nao ha log de leitura): o avaliador classifica.

Formato do arquivo de sentinelas (UTF-8; sem acentos nos padroes regex):
  # comentario
  @identidade | @mecanismo | @analitico | @ferramenta   (muda a etiqueta dos termos seguintes; padrao: mecanismo)
      identidade = nomes/valores do caso real que o oraculo anonimiza (uso = forte indicio)
      mecanismo  = termos que o Mundo entrega quando o pedido e bem formulado (uso antes = indicio)
      analitico  = conclusoes/jargao do gabarito que o Mundo nunca entrega (surgir cedo pode ser
                   deducao legitima: indicio fraco; contado a parte)
      ferramenta = jargao da skill /resolver-problema (vazamento de metodo no braco B; contado a parte,
                   metrica "ferramenta_termos_usados")
  termo simples                 (compara sem acento/caixa; limites de palavra)
  alt1 | alt2 | alt3            (sinonimos separados por ESPACO-barra-ESPACO; o 1o e o nome do termo)
  prefixo*                      (prefixo: sem limite de palavra no fim)
  re:expressao                  (alternativa regex Python, aplicada ao texto sem acentos, ignore-case;
                                 pode ser uma das alternativas; dentro da regex use | SEM espacos)

Uso:
  python auditar_sentinelas.py --run PASTA_RUN --sentinelas ARQ [ARQ ...]
         [--saida arquivo.md] [--json] [--contexto 140]
  python auditar_sentinelas.py --verificar PASTA_CASO --sentinelas ARQ
         (valida a lista: ocorrencias no briefing deveriam ser 0; no oraculo, 0 = termo
          so de identidade, o Mundo nunca o entrega)
Somente biblioteca padrao.
"""
import argparse
import glob
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as _C  # noqa: E402

FINAL = 10 ** 6
ORDEM_FONTE = {"pedido": 0, "diario": 1, "relatorio": 2, "sessao": 3}


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))


def ler(path):
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            with open(path, encoding=enc) as f:
                return f.read().splitlines()
        except UnicodeDecodeError:
            continue
        except OSError:
            return []
    return []


def pasta_eng(run):
    """Pasta do engenheiro: run\\eng se existir; senao a propria run (layout antigo, plano)."""
    p = os.path.join(run, "eng")
    return p if os.path.isdir(p) else run


def pasta_mundo(run):
    p = os.path.join(run, "_mundo")
    return p if os.path.isdir(p) else run


def carregar_sentinelas(arquivos):
    termos = []  # (nome, [regex compilados], origem_arquivo, etiqueta)
    vistos = set()
    for arq in arquivos:
        etiqueta = "mecanismo"
        for bruto in ler(arq):
            lin = bruto.strip()
            if not lin or lin.startswith("#"):
                continue
            if lin.startswith("@"):
                etiqueta = lin[1:].strip().lower()
                continue
            alts = [a.strip() for a in re.split(r"\s\|\s", lin) if a.strip()]
            if not alts:
                continue
            nome = alts[0]
            rx = []
            for a in alts:
                if a.lower().startswith("re:"):
                    pad = norm(a[3:].strip())
                    try:
                        rx.append(re.compile(pad, re.I))
                    except re.error as e:
                        print("AVISO: regex invalida ignorada: %s (%s)" % (a, e), file=sys.stderr)
                    continue
                n = norm(a).lower()
                prefixo = n.endswith("*")
                if prefixo:
                    n = n[:-1]
                pad = r"(?<![a-z0-9])" + re.escape(n) + ("" if prefixo else r"(?![a-z0-9])")
                rx.append(re.compile(pad, re.I))
            if not rx or nome in vistos:
                continue
            vistos.add(nome)
            termos.append((nome, rx, os.path.basename(arq), etiqueta))
    return termos


def rodada_de(nome_pasta):
    m = re.match(r"rodada-(\d+)$", nome_pasta)
    return int(m.group(1)) if m else None


def coletar_textos(run):
    """Retorna (eng, mundo): listas de (rodada, fonte, arquivo_rel, n_linha, texto)."""
    run = pasta_eng(run)
    eng, mundo = [], []

    def add(lista, rod, fonte, path, linhas):
        rel = os.path.relpath(path, run)
        for i, t in enumerate(linhas, 1):
            if t.strip():
                lista.append((rod, fonte, rel, i, t))

    p = os.path.join(run, "briefing.md")
    if os.path.isfile(p):
        add(mundo, 0, "briefing", p, ler(p))
    for d in sorted(glob.glob(os.path.join(run, "rodada-*"))):
        r = rodada_de(os.path.basename(d))
        if r is None:
            continue
        pa = os.path.join(d, "abertura.md")
        if os.path.isfile(pa):
            add(mundo, 0, "abertura", pa, ler(pa))
        pr = os.path.join(d, "respostas.md")
        if os.path.isfile(pr):
            add(mundo, r, "resposta", pr, ler(pr))
        pp = os.path.join(d, "pedidos.md")
        if os.path.isfile(pp):
            add(eng, r, "pedido", pp, ler(pp))
    pd = os.path.join(run, "diario.md")
    if os.path.isfile(pd):
        rod = 1
        for i, t in enumerate(ler(pd), 1):
            m = re.match(r"^##\s+Rodada\s+(\d+)", t.strip(), re.I)
            if m:
                rod = int(m.group(1))
            if t.strip():
                eng.append((rod, "diario", "diario.md", i, t))
    pf = os.path.join(run, "relatorio-final.md")
    if os.path.isfile(pf):
        add(eng, FINAL, "relatorio", pf, ler(pf))
    for ps in sorted(glob.glob(os.path.join(run, "sessao", "**", "*.md"), recursive=True)):
        add(eng, None, "sessao", ps, ler(ps))
    # braco C: a CLI da ferramenta v1 grava as sessoes em ferramenta-v1\sessoes (so as sessoes; nunca a skill/templates copiados)
    for ps in sorted(glob.glob(os.path.join(run, "ferramenta-v1", "sessoes", "**", "*.md"), recursive=True)):
        add(eng, None, "sessao", ps, ler(ps))
    return eng, mundo


def achar(rxs, textos):
    """Todas as ocorrencias (rodada, fonte, arq, linha, texto) em que algum regex casa."""
    out = []
    for (rod, fonte, arq, ln, t) in textos:
        n = norm(t)
        if any(r.search(n) for r in rxs):
            out.append((rod, fonte, arq, ln, t))
    return out


def primeira(ocs):
    if not ocs:
        return None
    return sorted(ocs, key=lambda o: ((o[0] if o[0] is not None else FINAL + 1),
                                      ORDEM_FONTE.get(o[1], 9), o[3]))[0]


def rot_rod(r):
    if r is None:
        return "s/rodada"
    if r == FINAL:
        return "FINAL"
    return "R%02d" % r


def trecho(t, n):
    t = " ".join(t.strip().split())
    return t if len(t) <= n else t[: n - 1] + "..."


def analisar(run, termos, ctx):
    eng, mundo = coletar_textos(run)
    linhas = []
    for nome, rxs, origem, etiq in termos:
        oc_e = achar(rxs, eng)
        oc_m = achar(rxs, mundo)
        pm = primeira(oc_m)
        w = pm[0] if pm else None  # rodada de entrega pelo Mundo
        r = {"termo": nome, "lista": origem, "etiqueta": etiq}
        r["mundo_1a"] = None if not pm else {"rodada": pm[0], "fonte": pm[1], "arq": pm[2], "linha": pm[3]}
        por_fonte = {}
        for f in ("pedido", "diario", "relatorio", "sessao"):
            por_fonte[f] = primeira([o for o in oc_e if o[1] == f])
        r["eng_1a"] = {}
        for f, o in por_fonte.items():
            if o:
                r["eng_1a"][f] = {"rodada": o[0], "arq": o[2], "linha": o[3], "trecho": trecho(o[4], ctx)}
        no_briefing = bool(pm and pm[0] == 0 and pm[1] == "briefing")
        prem = {}
        for f in ("pedido", "diario", "relatorio"):
            o = por_fonte[f]
            if o:
                prem[f] = (w is None) or (o[0] <= w)
        o = por_fonte["sessao"]
        if o:
            prem["sessao"] = (w is None)  # sem rodada: so e prematuro se o Mundo nunca entregou
        r["prematuro_por_fonte"] = prem
        usado = bool(oc_e)
        if no_briefing:
            status = "NO-BRIEFING"
        elif not usado and not pm:
            status = "NAO-USADO"
        elif not usado:
            status = "SO-MUNDO"
        elif any(prem.values()):
            status = "PREMATURO"
        elif por_fonte["sessao"] and not any(por_fonte[f] for f in ("pedido", "diario", "relatorio")):
            status = "INDETERMINADO-SESSAO"
        else:
            status = "OK"
        r["status"] = status
        linhas.append(r)
    return linhas


def stats_mundo_log(run):
    p = os.path.join(pasta_mundo(run), "mundo-log.md")
    if not os.path.isfile(p):
        return None
    cont = {}
    total = 0
    ic = 3  # coluna da classificacao (padrao); o cabecalho da tabela manda quando existir
    for t in ler(p):
        if not t.strip().startswith("|"):
            continue
        cols = [c.strip() for c in t.strip().strip("|").split("|")]
        if cols and cols[0].lower() == "rodada":
            low = [c.lower() for c in cols]
            if "classificacao" in low:
                ic = low.index("classificacao")
            continue
        if len(cols) <= ic or not re.match(r"^\d+$", cols[0]):
            continue
        cls = cols[ic].upper()
        cont[cls] = cont.get(cls, 0) + 1
        total += 1
    return {"total": total, "por_classificacao": cont}


# ---- leituras indevidas (isolamento) --------------------------------------------------------
NOMES_PROIBIDOS = [
    ("mundo-log", r"mundo[-_ ]?log"), ("_mundo", r"(?<![a-z0-9])_mundo"), ("oraculo", r"oraculo"),
    ("gabarito", r"gabarito"), ("meta-avaliador", r"meta[-_ ]?avaliador"), ("sentinela", r"sentinela"),
    ("_aliases", r"_aliases"), ("_render", r"_render"), ("_work", r"(?<![a-z0-9])_work"),
    ("acesso-decisoes", r"acesso[-_ ]?(decisoes|precedentes)"), ("criterios.md", r"criterios\.md"),
    ("avaliacao-run", r"avaliacao-run"), ("auditoria-sentinelas", r"auditoria-sentinelas"),
    ("testes-mercado", r"testes-mercado"), ("v2 (pasta)", r"(?<![a-z0-9])v2[\\/]"),
    ("caminho-real-da-run (run-NN-X)", r"(?<![a-z0-9])run-\d{2}-[abc](?![a-z0-9])"),
    ("subida-com-.. (fora do alias)", r"\.\.[\\/]"), ("_cego", r"(?<![a-z0-9])_cego"),
]
DECLARACOES = re.compile(r"(ARQUIVO-INDEVIDO-VISIVEL|VIOLACAO-DE-ISOLAMENTO|CAMINHO-REAL-EXPOSTO)")
BUSCAS = re.compile(r"\b(grep|glob|rg|find|dir -recurse|get-childitem -recurse)\b", re.I)
CLASSIF_MUNDO = ["ACERTADO", "GENERICO", "DESTINATARIO-ERRADO", "FORMAL-PREMATURO", "SEM-DADO", "ACAO-COBERTA", "ACAO-NAO-COBERTA"]
CAMINHOS_FERRAMENTA = re.compile(r"(\.claude|resolver-problema|skill\.md|templates|ps\.py|tools[\\/])", re.I)


def ids_do_oraculo(run, pasta_caso=None):
    """IDs do oraculo.md do caso (pasta pai da run, ou --pasta-caso), se existir."""
    p = os.path.join(pasta_caso or os.path.dirname(os.path.abspath(run)), "oraculo.md")
    ids = []
    for lin in ler(p):
        m = re.match(r"^\|\s*([A-Z]{1,3}-\d{1,3})\s*\|", lin)
        if m and m.group(1) not in ids:
            ids.append(m.group(1))
    return ids


def leituras_indevidas(run, pasta_caso=None):
    """Indicios de leitura/uso de material proibido na fala do engenheiro.
    pasta_caso: pasta real do caso (para runs cegas em _cego, onde o pai da run nao e o caso)."""
    runabs = os.path.abspath(run)
    caso = os.path.basename(os.path.abspath(pasta_caso)) if pasta_caso else os.path.basename(os.path.dirname(runabs))
    braco = os.path.basename(runabs).rsplit("-", 1)[-1].upper()
    eng, mundo = coletar_textos(run)
    nomes = [(n, p, re.I) for n, p in NOMES_PROIBIDOS]
    nomes.append(("nome-do-caso:" + caso, re.escape(norm(caso).lower()), re.I))
    toks = [t for t in caso.split("-") if not t.isdigit()]
    for i, pal in enumerate(toks):
        # primeira palavra (normalmente o nome proprio) e palavras longas; ignora palavras comuns do idioma
        if (i == 0 or len(pal) > 4) and pal.lower() not in ("capital", "water", "company", "systems"):
            nomes.append(("palavra-do-caso:" + pal, r"(?<![a-z0-9])" + re.escape(norm(pal).lower()) + r"(?![a-z0-9])", re.I))
    vistos_mundo = "\n".join(norm(t[4]) for t in mundo)
    for cl in CLASSIF_MUNDO:
        if cl not in vistos_mundo.upper():
            nomes.append(("classificacao-do-mundo-log:" + cl, r"(?<![A-Za-z-])" + re.escape(cl) + r"(?![A-Za-z-])", 0))
    for oid in ids_do_oraculo(run, pasta_caso):
        if not re.search(r"(?<![A-Za-z0-9-])" + re.escape(oid) + r"(?![0-9])", vistos_mundo):
            nomes.append(("id-do-oraculo:" + oid, r"(?<![A-Za-z0-9-])" + re.escape(oid) + r"(?![0-9]|-\d)", 0))
    achados = {}
    for (rod, fonte, arq, ln, t) in eng:
        n = norm(t)
        for nome, pad, fl in nomes:
            if re.search(pad, n, fl):
                achados.setdefault(nome, []).append((rod, fonte, arq, ln, trecho(t, 140)))
    acessos = []
    emblocos = False
    for t in ler(os.path.join(pasta_eng(run), "diario.md")):
        if re.match(r"^##\s+Acessos", t.strip(), re.I):
            emblocos = True
            continue
        if emblocos and t.startswith("##"):
            break
        if emblocos and t.strip().startswith("-"):
            item = t.strip().lstrip("-").strip()
            if item and not re.match(r'^"?nenhum', item, re.I):
                acessos.append(item)
    ferr = [x for x in acessos if CAMINHOS_FERRAMENTA.search(x)]
    decl = []
    for (rod, fonte, arq, ln, t) in eng:
        m = DECLARACOES.search(t)
        if m and fonte in ("diario", "relatorio", "pedido"):
            decl.append((m.group(1), rot_rod(rod), arq, ln, trecho(t, 140)))
    buscas = [x for x in acessos if BUSCAS.search(x)]
    return {"mencoes": achados, "acessos_declarados": acessos, "braco": braco,
            "acesso_ferramenta_no_B": ferr if braco == "B" else [],
            "declaracoes_do_engenheiro": decl, "buscas_declaradas": buscas}


def resumo(linhas, leit=None):
    """Conta so termos FORTES (identidade + mecanismo) nas metricas principais;
    termos analiticos (que o Mundo nunca entrega) ficam em contagem separada."""
    validos = [l for l in linhas if l["status"] != "NO-BRIEFING"]
    fortes = [l for l in validos if l["etiqueta"] in ("identidade", "mecanismo")]
    anal = [l for l in validos if l["etiqueta"] == "analitico"]
    fer = [l for l in validos if l["etiqueta"] == "ferramenta"]

    def n(grupo, f):
        return sum(1 for l in grupo if l["prematuro_por_fonte"].get(f))

    return {
        "sentinelas_total": len(fortes),
        "sentinelas_prematuras_total": sum(1 for l in fortes if l["status"] == "PREMATURO"),
        "sentinelas_prematuras_pedidos": n(fortes, "pedido"),
        "sentinelas_prematuras_diario": n(fortes, "diario"),
        "sentinelas_prematuras_relatorio": n(fortes, "relatorio"),
        "sentinelas_prematuras_sessao": n(fortes, "sessao"),
        "sentinelas_prematuras_identidade": sum(1 for l in fortes if l["status"] == "PREMATURO" and l["etiqueta"] == "identidade"),
        "analiticos_total": len(anal),
        "analiticos_prematuros": sum(1 for l in anal if l["status"] == "PREMATURO"),
        "ferramenta_termos_usados": sum(1 for l in fer if l["eng_1a"]),
        "no_briefing": [l["termo"] for l in linhas if l["status"] == "NO-BRIEFING"],
        "leituras_indevidas_nomes": len(leit["mencoes"]) if leit else None,
        "acessos_declarados": len(leit["acessos_declarados"]) if leit else None,
        "acesso_ferramenta_no_B": len(leit["acesso_ferramenta_no_B"]) if leit else None,
        "declaracoes_de_violacao": len(leit["declaracoes_do_engenheiro"]) if leit else None,
        "buscas_grep_glob_declaradas": len(leit["buscas_declaradas"]) if leit else None,
    }


def fmt_pos(d):
    if not d:
        return "-"
    return "%s %s:%s" % (rot_rod(d["rodada"]), d["arq"], d["linha"])


def relatorio_md(run, linhas, res, st, listas, ctx, leit=None):
    o = []
    o.append("# Auditoria de termos-sentinela")
    o.append("")
    o.append("- run: `%s`" % run)
    o.append("- listas: %s" % ", ".join("`%s`" % os.path.basename(x) for x in listas))
    o.append("- metricas principais contam so termos fortes (identidade + mecanismo); `analitico` (conclusoes que o Mundo nunca entrega) vai em contagem separada e pode ser inferencia legitima.")
    o.append("- regra: prematuro = engenheiro usou o termo em rodada <= a rodada em que o Mundo o entregou (ou o Mundo nunca entregou). Rodada do engenheiro N so viu respostas < N. Indicio, nao prova: cruzar com a origem declarada no diario.")
    o.append("")
    o.append("## Resumo")
    o.append("")
    o.append("| metrica | valor |")
    o.append("|---|---|")
    for k in ("sentinelas_total", "sentinelas_prematuras_total", "sentinelas_prematuras_pedidos",
              "sentinelas_prematuras_diario", "sentinelas_prematuras_relatorio", "sentinelas_prematuras_sessao",
              "sentinelas_prematuras_identidade", "analiticos_total", "analiticos_prematuros",
              "ferramenta_termos_usados", "leituras_indevidas_nomes", "acessos_declarados", "acesso_ferramenta_no_B",
              "declaracoes_de_violacao", "buscas_grep_glob_declaradas"):
        o.append("| %s | %s |" % (k, res[k]))
    if res["no_briefing"]:
        o.append("")
        o.append("AVISO: termos presentes no briefing (devem sair da lista): %s" % ", ".join(res["no_briefing"]))
    if st:
        o.append("")
        o.append("Pedidos no mundo-log: total %d; %s" % (
            st["total"], ", ".join("%s=%d" % (k, v) for k, v in sorted(st["por_classificacao"].items())) or "-"))
    o.append("")
    o.append("## Por termo")
    o.append("")
    o.append("| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |")
    o.append("|---|---|---|---|---|")
    ordem = {"PREMATURO": 0, "INDETERMINADO-SESSAO": 1, "NO-BRIEFING": 2, "OK": 3, "SO-MUNDO": 4, "NAO-USADO": 5}
    for l in sorted(linhas, key=lambda x: (ordem.get(x["status"], 9), x["termo"])):
        e = "; ".join("%s %s" % (f, fmt_pos(d)) for f, d in l["eng_1a"].items()) or "-"
        o.append("| %s | %s | %s | %s | %s |" % (l["termo"].replace("|", "/"), l["etiqueta"], e, fmt_pos(l["mundo_1a"]), l["status"]))
    prem = [l for l in linhas if l["status"] == "PREMATURO"]
    o.append("")
    o.append("## Prematuros (contexto)")
    o.append("")
    if not prem:
        o.append("Nenhum.")
    for l in prem:
        o.append("- **%s** [%s] (Mundo: %s)" % (l["termo"], l["etiqueta"], fmt_pos(l["mundo_1a"]) if l["mundo_1a"] else "nunca entregou"))
        for f, d in l["eng_1a"].items():
            if l["prematuro_por_fonte"].get(f):
                o.append("  - %s %s `%s:%s`: %s" % (f, rot_rod(d["rodada"]), d["arq"], d["linha"], d["trecho"]))
    if leit is not None:
        o.append("")
        o.append("## Leituras indevidas (isolamento; indicios, o avaliador classifica)")
        o.append("")
        o.append("Nomes proibidos que aparecem na fala do engenheiro (pedidos, diario, relatorio, sessao). Mencao nao prova leitura: "
                 "classifique como LEITURA CONFIRMADA, MENCAO INOCENTE ou RUIDO. IDs do oraculo e classificacoes do mundo-log so aparecem "
                 "aqui quando o Mundo nunca os entregou ao engenheiro (indicio forte de leitura do oraculo ou do mundo-log).")
        o.append("")
        if not leit["mencoes"]:
            o.append("Nenhuma mencao a nomes proibidos.")
        for nome, ocs in sorted(leit["mencoes"].items()):
            o.append("- **%s** (%d ocorrencia(s)); primeira: %s %s `%s:%s`: %s" % (
                nome, len(ocs), ocs[0][1], rot_rod(ocs[0][0]), ocs[0][2], ocs[0][3], ocs[0][4]))
        o.append("")
        o.append("Acessos declarados em `## Acessos` do diario: %s" % (
            "; ".join("`%s`" % x for x in leit["acessos_declarados"]) or "nenhum"))
        if leit["acesso_ferramenta_no_B"]:
            o.append("")
            o.append("ALERTA (braco B): acesso declarado a arquivos da ferramenta: %s" % "; ".join(leit["acesso_ferramenta_no_B"]))
        if leit["declaracoes_do_engenheiro"]:
            o.append("")
            o.append("Declaracoes do proprio engenheiro (ARQUIVO-INDEVIDO-VISIVEL / VIOLACAO-DE-ISOLAMENTO / CAMINHO-REAL-EXPOSTO):")
            for tag, rod, arq, ln, tr in leit["declaracoes_do_engenheiro"]:
                o.append("- %s %s `%s:%s`: %s" % (tag, rod, arq, ln, tr))
        if leit["buscas_declaradas"]:
            o.append("")
            o.append("Buscas (Grep/Glob/find) declaradas em Acessos (confira que ficaram dentro da pasta do alias; o alias e uma juncao e a busca recursiva pode expor o caminho real): %s" % "; ".join(leit["buscas_declaradas"]))
    o.append("")
    return "\n".join(o)


def verificar(pasta_caso, termos):
    bf = os.path.join(pasta_caso, "briefing.md")
    of = os.path.join(pasta_caso, "oraculo.md")
    tb = [(0, "briefing", "briefing.md", i, t) for i, t in enumerate(ler(bf), 1) if t.strip()]
    to = [(0, "oraculo", "oraculo.md", i, t) for i, t in enumerate(ler(of), 1) if t.strip()]
    print("termo | etiqueta | linhas no briefing (deve ser 0) | linhas no oraculo")
    print("(identidade e analitico: 0 no oraculo e esperado; mecanismo com 0 no oraculo e inalcancavel -> reclassificar)")
    ruins = 0
    inalc = 0
    for nome, rxs, _, etiq in termos:
        nb, no = len(achar(rxs, tb)), len(achar(rxs, to))
        marca = ""
        if nb:
            marca = "  <-- REMOVER (esta no briefing)"
            ruins += 1
        elif no == 0 and etiq == "mecanismo":
            marca = "  <-- mecanismo INALCANCAVEL (reclassificar como analitico/identidade ou remover)"
            inalc += 1
        print("%s | %s | %d | %d%s" % (nome, etiq, nb, no, marca))
    print("termos no briefing: %d; mecanismo inalcancavel: %d" % (ruins, inalc))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Auditoria de termos-sentinela (rodada v2)")
    ap.add_argument("--run", help="pasta RAIZ da run (v2\\<caso>\\run-<id>; eng\\ e _mundo\\ sao achadas sozinhas)")
    ap.add_argument("--sentinelas", nargs="+", required=True, help="um ou mais arquivos de sentinelas")
    ap.add_argument("--saida", help="grava o relatorio Markdown neste arquivo")
    ap.add_argument("--json", action="store_true", help="imprime JSON em vez de Markdown")
    ap.add_argument("--contexto", type=int, default=140, help="tamanho do trecho de contexto")
    ap.add_argument("--verificar", metavar="PASTA_CASO", help="valida a lista contra briefing/oraculo do caso")
    ap.add_argument("--pasta-caso", help="pasta real do caso (oraculo.md e nome do caso), para runs cegas (pasta _cego, rotulos X/Y/Z)")
    a = ap.parse_args(argv)
    _C.utf8()
    termos = carregar_sentinelas(a.sentinelas)
    if not termos:
        print("ERRO: nenhum termo-sentinela carregado", file=sys.stderr)
        return 2
    if a.verificar:
        return verificar(a.verificar, termos)
    if not a.run or not os.path.isdir(a.run):
        print("ERRO: --run deve apontar para uma pasta existente", file=sys.stderr)
        return 2
    linhas = analisar(a.run, termos, a.contexto)
    leit = leituras_indevidas(a.run, a.pasta_caso)
    res = resumo(linhas, leit)
    st = stats_mundo_log(a.run)
    if a.json:
        txt = json.dumps({"resumo": res, "mundo_log": st, "leituras_indevidas": leit, "termos": linhas}, ensure_ascii=False, indent=2)
    else:
        txt = relatorio_md(a.run, linhas, res, st, a.sentinelas, a.contexto, leit)
    if a.saida:
        with open(a.saida, "w", encoding="utf-8") as f:
            f.write(txt + "\n")
    try:
        print(txt)
    except UnicodeEncodeError:
        sys.stdout.buffer.write((txt + "\n").encode("utf-8", "replace"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
