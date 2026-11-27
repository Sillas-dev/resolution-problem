#!/usr/bin/env python3
"""ps.py — apoio à skill /resolver-problema (somente stdlib).

Sessões, busca na wiki / TRIZ / casos, avisos de portão e fechamento de caso.
Regra de ouro: NUNCA escreve na wiki da Base de conhecimento; rascunhos vão para rascunhos-wiki/.

Ambiente: PS_ROOT (raiz do projeto), PS_WIKI_DIR (wiki) e PS_SESSOES_DIR (pasta das sessões; ou a flag
--dir) sobrescrevem os padrões. Use --dir/PS_SESSOES_DIR em simulações e testes para não poluir sessoes/.
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import shutil
import sys
import unicodedata
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parent.parent
STATUS_VALIDOS = ("aberta", "em-teste", "encerrada")
MODOS_VALIDOS = ("projeto", "incidente")
CONTENCAO_VALIDOS = ("nenhuma", "ativa", "concluida")
DOMINIOS = {"claro": "Claro", "complicado": "Complicado", "complexo": "Complexo",
            "caotico": "Caótico", "desordenado": "Desordenado"}
SEM_REGISTRO = "_(não registrado na sessão)_"
LIMITE_PEDIDOS_RODADA = 5   # pedidos por rodada de coleta (cada um com a hipótese que discrimina)
LIMITE_SEM_MUDAR = 4        # pedidos seguidos sem mudar o ranking de hipóteses antes de listar o que já existe

# Termo (sem acento, minúsculo) -> nome do arquivo da página de conceito na wiki (para [[wikilinks]]).
# Validado contra a wiki real em tests/test_ps.py.
METODOS_WIKI = {
    "cynefin": "Cynefin Framework",
    "safe-to-fail": "Cynefin Framework",
    "stacey": "Stacey Matrix",
    "systems thinking": "Systems Thinking",
    "pensamento sistemico": "Systems Thinking",
    "iceberg": "Systems Thinking",
    "reframing": "Systems Thinking",
    "arvore de problema": "Problem and Solution Trees",
    "problem and solution": "Problem and Solution Trees",
    "porques": "Problem and Solution Trees",
    "problem definition": "Problem Definition Process",
    "definicao do problema": "Problem Definition Process",
    "triz": "TRIZ",
    "oceano azul": "Estratégia do Oceano Azul",
    "errc": "Estratégia do Oceano Azul",
    "osborn": "Creative Problem Solving",
    "creative problem": "Creative Problem Solving",
    "how might we": "Creative Problem Solving",
    "creativity diamond": "Creativity Diamond",
    "design thinking": "Design Thinking",
    "journey": "Journey Mapping",
    "jornada": "Journey Mapping",
    "lean startup": "Lean Startup",
    "mvp": "Lean Startup",
    "pivot": "Lean Startup",
    "a/b": "AB Testing e Cultura de Experimentação",
    "ab test": "AB Testing e Cultura de Experimentação",
    "prototip": "Prototipagem Fidelidade e Exploração",
    "mago de oz": "Prototipagem Fidelidade e Exploração",
    "wizard of oz": "Prototipagem Fidelidade e Exploração",
    "payback": "Payback Period e Valor Presente Líquido (VPL)",
    "vpl": "Payback Period e Valor Presente Líquido (VPL)",
    "lean canvas": "Lean Canvas",
    "opportunity solution": "Opportunity Solution Trees",
    "desatar": "Framework Proprietario DESATAR (Sillas Cezar)",
}


class PsError(Exception):
    """Erro de uso (mensagem amigável, sem traceback)."""


class Cfg:
    def __init__(self, root=None, wiki=None, sessoes=None):
        self.root = Path(root or os.environ.get("PS_ROOT") or DEFAULT_ROOT)
        env_wiki = os.environ.get("PS_WIKI_DIR")
        self.wiki = Path(wiki or env_wiki or self.root.parent / "Base de conhecimento" / "wiki")
        alt = sessoes or os.environ.get("PS_SESSOES_DIR")
        self.sessoes_dir = Path(alt) if alt else None

    @property
    def sessoes(self): return self.sessoes_dir or self.root / "sessoes"
    @property
    def casos(self): return self.root / "casos"
    @property
    def templates(self): return self.root / "templates"
    @property
    def rascunhos(self): return self.root / "rascunhos-wiki"
    @property
    def skill_dir(self): return self.root / ".claude" / "skills" / "resolver-problema"
    @property
    def triz_ref(self): return self.skill_dir / "references" / "triz-40-principios.md"


# --------------------------------------------------------------------------- texto

def fold(s: str) -> str:
    """Minúsculas sem acentos, preservando o comprimento (1 char -> 1 char) para recortar trechos."""
    out = []
    for c in s:
        d = unicodedata.normalize("NFKD", c)
        base = next((x for x in d if not unicodedata.combining(x)), c)
        out.append(base.lower()[:1])
    return "".join(out)


def tokens(s: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9]+", fold(s)) if len(t) >= 3]


def slugify(s: str, maxlen: int = 50) -> str:
    """Slug ASCII; se passar de maxlen, corta na última fronteira de palavra (nunca no meio de uma)."""
    slug = re.sub(r"[^a-z0-9]+", "-", fold(s)).strip("-")
    if len(slug) > maxlen:
        if slug[maxlen] == "-":
            slug = slug[:maxlen]
        else:
            inteiras = slug[:maxlen].rsplit("-", 1)
            slug = inteiras[0] if len(inteiras) == 2 and inteiras[0] else slug[:maxlen]
    return slug.strip("-") or "sem-titulo"


def safe_filename(s: str) -> str:
    return re.sub(r'[\\/:*?"<>|]+', "", s).strip().rstrip(".") or "sem-titulo"


def snippet(text: str, ftext: str, term: str, antes: int = 70, depois: int = 150) -> str:
    i = ftext.find(term)
    if i < 0:
        i = 0
    trecho = text[max(0, i - antes): i + depois]
    return re.sub(r"\s+", " ", trecho).strip()


# --------------------------------------------------------------------------- frontmatter

FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?", re.S)


def parse_val(v: str):
    v = v.strip()
    if v.startswith("[") and v.endswith("]"):
        return [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1].replace('\\"', '"')
    return v


def split_fm(text: str):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "-", "#")):
            k, v = line.split(":", 1)
            fm[k.strip()] = parse_val(v)
    return fm, text[m.end():]


def set_fm(text: str, key: str, raw_value: str) -> str:
    """Atualiza (ou acrescenta) `key: raw_value` dentro do frontmatter, sem tocar no resto."""
    m = FM_RE.match(text)
    if not m:
        raise PsError("arquivo sem frontmatter")
    bloco = m.group(1)
    linha = f"{key}: {raw_value}"
    pat = re.compile(rf"^{re.escape(key)}:.*$", re.M)
    novo = pat.sub(lambda _: linha, bloco, count=1) if pat.search(bloco) else bloco + "\n" + linha
    return text[:m.start(1)] + novo + text[m.end(1):]


# --------------------------------------------------------------------------- seções

def split_blocks(text: str, level: int):
    pat = re.compile(rf"^#{{{level}}}[ \t]+(.+?)[ \t]*$", re.M)
    ms = list(pat.finditer(text))
    return [(m.group(1), text[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(text)])
            for i, m in enumerate(ms)]


def get_section(body: str, h2: str, h3: str | None = None) -> str:
    for titulo, bloco in split_blocks(body, 2):
        if fold(titulo).startswith(fold(h2)):
            if h3 is None:
                return bloco
            for t3, c3 in split_blocks(bloco, 3):
                if fold(t3).startswith(fold(h3)):
                    return c3
            return ""
    return ""


_SEP_RE = re.compile(r"^\|[\s:\-|]+\|?\s*$")


def clean(text: str) -> str:
    """Remove comentários HTML, bullets 'rótulo:' vazios e tabelas sem linha de dados preenchida."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    out, tabela = [], []

    def flush():
        if not tabela:
            return
        dados = [r for r in tabela if not _SEP_RE.match(r)][1:]
        if any(re.search(r"[^\s|]", r) for r in dados):
            out.extend(tabela)
        tabela.clear()

    for ln in text.splitlines():
        if ln.lstrip().startswith("|"):
            tabela.append(ln)
            continue
        flush()
        if re.match(r"^\s*[-*]\s+[^:\n]{1,90}:\s*$", ln) or re.match(r"^\s*[-*]\s*$", ln):
            continue
        out.append(ln)
    flush()
    return "\n".join(out).strip()


def is_filled(text: str) -> bool:
    return bool(clean(text))


def one_line(text: str, n: int = 160) -> str:
    t = re.sub(r"^\s*[-*]\s+", "", clean(text), flags=re.M)
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def kv_bullets(text: str) -> dict[str, str]:
    d = {}
    for ln in clean_keep_labels(text).splitlines():
        m = re.match(r"^\s*[-*]\s+([^:]+?)\s*:\s*(.*)$", ln)
        if m:
            d[fold(m.group(1))] = m.group(2).strip()
    return d


def clean_keep_labels(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


# --------------------------------------------------------------------------- sessões

def find_session(cfg: Cfg, ident: str) -> Path:
    alvo = ident.strip().replace("_", "-").lower()
    achados = []
    for p in sorted(cfg.sessoes.glob("*.md")):
        fm, _ = split_fm(p.read_text(encoding="utf-8"))
        sid = str(fm.get("id", "")).lower()
        if sid == alvo or p.stem.replace("_", "-").lower().startswith(alvo):
            achados.append(p)
    if not achados:
        raise PsError(f"sessão '{ident}' não encontrada em {cfg.sessoes}")
    if len(achados) > 1:
        raise PsError(f"'{ident}' é ambíguo: {', '.join(p.name for p in achados)}")
    return achados[0]


def new_session(cfg: Cfg, titulo: str, hoje: dt.date | None = None) -> Path:
    tpl = cfg.templates / "sessao.md"
    if not tpl.exists():
        raise PsError(f"template ausente: {tpl}")
    hoje = hoje or dt.date.today()
    cfg.sessoes.mkdir(parents=True, exist_ok=True)
    usados = [int(m.group(1)) for p in cfg.sessoes.glob(f"{hoje:%Y-%m-%d}_*.md")
              if (m := re.match(r"\d{4}-\d{2}-\d{2}_(\d+)_", p.name))]
    n = max(usados, default=0) + 1
    sid = f"{hoje:%Y-%m-%d}-{n:03d}"
    txt = (tpl.read_text(encoding="utf-8")
           .replace("{{id}}", sid)
           .replace("{{titulo}}", titulo.replace('"', '\\"').replace("\n", " "))
           .replace("{{data}}", f"{hoje:%Y-%m-%d}"))
    path = cfg.sessoes / f"{hoje:%Y-%m-%d}_{n:03d}_{slugify(titulo)}.md"
    path.write_text(txt, encoding="utf-8")
    return path


def list_sessions(cfg: Cfg) -> list[dict]:
    rows = []
    for p in sorted(cfg.sessoes.glob("*.md")):
        fm, _ = split_fm(p.read_text(encoding="utf-8"))
        rows.append({"id": fm.get("id", p.stem), "fase": fm.get("fase", "?"),
                     "status": fm.get("status", "?"), "titulo": fm.get("titulo", p.stem),
                     "arquivo": p})
    return rows


def norm_dominio(v: str) -> str:
    """Valida `dominio_cynefin`: um ou mais dos 5 domínios, separados por , ; / + > ou ->
    (ex.: 'complicado,caotico', 'complexo>complicado'). Devolve com a grafia canônica."""
    def canon(m):
        w = fold(m.group(0))
        if w not in DOMINIOS:
            raise PsError(f"domínio '{m.group(0)}' inválido; use {', '.join(DOMINIOS.values())} "
                          "(composto: separe por , ; / + > ou ->, ex.: complicado,caotico ou complexo>complicado)")
        return DOMINIOS[w]
    return re.sub(r"[^\s,;>/+\-]+", canon, v.strip())


def set_fields(cfg: Cfg, ident: str, pares: list[str]) -> Path:
    path = find_session(cfg, ident)
    txt = path.read_text(encoding="utf-8")
    for par in pares:
        if "=" not in par:
            raise PsError(f"use chave=valor (recebi '{par}')")
        k, v = (x.strip() for x in par.split("=", 1))
        if k == "fase":
            if v not in {str(i) for i in range(7)}:
                raise PsError("fase deve ser um número de 0 a 6")
            txt = set_fm(txt, "fase", v)
        elif k == "status":
            if v not in STATUS_VALIDOS:
                raise PsError(f"status deve ser um de: {', '.join(STATUS_VALIDOS)}")
            txt = set_fm(txt, "status", v)
        elif k == "dominio_cynefin":
            txt = set_fm(txt, "dominio_cynefin", norm_dominio(v))
        elif k == "modo":
            if v not in MODOS_VALIDOS:
                raise PsError(f"modo deve ser um de: {', '.join(MODOS_VALIDOS)}")
            txt = set_fm(txt, "modo", v)
        elif k == "contencao":
            v = fold(v)
            if v not in CONTENCAO_VALIDOS:
                raise PsError(f"contencao deve ser um de: {', '.join(CONTENCAO_VALIDOS)}")
            txt = set_fm(txt, "contencao", v)
        elif k == "tags":
            lista = [t.strip() for t in v.split(",") if t.strip()]
            txt = set_fm(txt, "tags", "[" + ", ".join(lista) + "]")
        else:
            raise PsError(f"campo '{k}' não editável (use fase, status, dominio_cynefin, modo, contencao, tags)")
    path.write_text(txt, encoding="utf-8")
    return path


# --------------------------------------------------------------------------- avisos (portões)

def _f(h2, h3=None):
    return lambda fm, body: is_filled(get_section(body, h2, h3))


def parse_table(text: str):
    """Primeira tabela markdown de `text` -> (cabeçalho dobrado, linhas de dados). Ignora comentários HTML."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    linhas = [ln.strip() for ln in text.splitlines() if ln.lstrip().startswith("|")]
    cel = lambda ln: [c.strip() for c in ln.strip().strip("|").split("|")]  # noqa: E731
    sep = next((i for i, ln in enumerate(linhas) if _SEP_RE.match(ln)), None)
    if sep is None or sep == 0:
        return [], []
    cab = [fold(c) for c in cel(linhas[sep - 1])]
    dados = [cel(ln) for i, ln in enumerate(linhas) if i != sep - 1 and not _SEP_RE.match(ln)]
    return cab, [r for r in dados if any(c for c in r)]


def _col(cab: list[str], chave: str, padrao: int | None = None):
    return next((i for i, c in enumerate(cab) if chave in c), padrao)


def _cel(row: list[str], idx) -> str:
    return row[idx].strip() if idx is not None and idx < len(row) else ""


def _hipoteses(body: str):
    cab, rows = parse_table(get_section(body, "Fase 3", "Hipóteses de causa"))
    return cab, [r for r in rows if _cel(r, 0)]


def _tem_numero(txt: str) -> bool:
    txt = clean(txt)
    if re.search(r"\d", txt):
        return True
    f = fold(txt)  # variante de investigação: "esperávamos X; aconteceu Y"
    return "esper" in f and bool(re.search(r"aconteceu|ocorreu|observad|houve", f))


def _camadas(body: str) -> int:
    sec = get_section(body, "Fase 3", "Causa-raiz adotada")
    if re.search(r"causa unica justificada[ \t]*:[ \t]*[^\s|]", fold(clean_keep_labels(sec))):
        return 99  # exceção declarada
    cab, rows = parse_table(sec)
    ic = _col(cab, "causa", 1)
    return len({(re.match(r"[a-z]+", fold(_cel(r, 0))) or re.match(r"", ""))[0]
                for r in rows if _cel(r, ic) and _cel(r, 0)})


def _contencoes(body: str):
    cab, rows = parse_table(get_section(body, "Contenção em curso"))
    return cab, [r for r in rows if _cel(r, 0)]


def _conteudo_fase(body: str, n: int) -> bool:
    chaves = {2: [("Fase 2", "Declaração de necessidade")],
              3: [("Fase 3", "Hipóteses de causa"), ("Fase 3", "Causa-raiz adotada")],
              4: [("Fase 4", "Opções"), ("Fase 4", "Solução")],
              5: [("Fase 5", "Experimentos"), ("Fase 5", "Resultados"), ("Fase 5", "Decisão")],
              6: [("Fase 6", "Resultado final"), ("Fase 6", "Monitoramento")]}
    return any(is_filled(get_section(body, h2, h3)) for h2, h3 in chaves[n])


def _bullet(sec: str, prefixo: str) -> str:
    """Valor do bullet 'rótulo: valor' cujo rótulo começa com `prefixo` ('' se ausente/vazio)."""
    return next((v for k, v in kv_bullets(sec).items() if v and k.startswith(fold(prefixo))), "")


def _pedidos(body: str):
    cab, rows = parse_table(get_section(body, "Fase 3", "Pedidos"))
    ip = _col(cab, "pedido", 1)
    return cab, [r for r in rows if _cel(r, ip)]


_NEGATIVO_RE = re.compile(r"negativ|nao reproduz|nao falhou|nao falharam|sem falha|\b0 falha|zero falha|nao ocorreu|nao se repet")
_PODER_RE = re.compile(r"\bn\s*=\s*\d|\b\d+\s*(x|vezes|tentativas?|ensaios?|repeticoes|execucoes|rodadas?)\b|\btaxa\b|\bpoder\b|fidelidade")


def _negativo_sem_poder(r: list[str], c) -> bool:
    """Linha de pedido cujo resultado é negativo (não reproduziu/não falhou) e que não declara N, taxa, poder nem fidelidade."""
    if not _NEGATIVO_RE.search(fold(c(r, "resultado", 6))):
        return False
    return not _PODER_RE.search(fold(" ".join([c(r, "pedido", 1), c(r, "resultado", 6), c(r, "aprendizado", 8)])))


def _pedidos_ok(body: str, quesito: str) -> bool:
    cab, rows = _pedidos(body)
    c = lambda r, chave, pad=None: _cel(r, _col(cab, chave, pad))  # noqa: E731
    if quesito == "hipotese":
        return all(c(r, "hipotese", 3) for r in rows)
    if quesito == "formal":  # pedido FORMAL precisa de 'existe? alternativa informal?'
        return all(c(r, "existe", 5) for r in rows if "formal" in fold(c(r, "fonte", 2)))
    if quesito == "rodada":
        por: dict = {}
        for r in rows:
            k = c(r, "rodada", 0)
            por[k] = por.get(k, 0) + 1
        return all(n <= LIMITE_PEDIDOS_RODADA for k, n in por.items() if k)
    if quesito == "aprendizado":
        ruim = re.compile(r"sem dado|errad|negad|inexist|nao existe|nao ha dado|nao havia")
        return all(c(r, "aprendizado", 8) for r in rows if ruim.search(fold(c(r, "resultado", 6))))
    if quesito == "negativo_sem_poder":  # C1: teste negativo precisa declarar N/taxa/fidelidade
        return not any(_negativo_sem_poder(r, c) for r in rows)
    if quesito == "estagnado":  # N pedidos seguidos (no fim) sem mudar o ranking
        seq = 0
        for r in reversed(rows):
            # B1: 'n/a' não é 'não mudou'; C1: negativo sem poder declarado não conta como 'sem mudar'
            if re.match(r"(nao|n)\b(?!/)", fold(c(r, "ranking", 7))) and not _negativo_sem_poder(r, c):
                seq += 1
            else:
                break
        existe = _bullet(get_section(body, "Fase 3", "Artefato discriminante"), "ja existe")
        return seq < LIMITE_SEM_MUDAR or bool(existe)
    raise ValueError(quesito)


def _opcoes_ok(body: str) -> bool:
    """Fase 4: ≥ 5 opções (bullets, itens numerados ou linhas de tabela) ou justificativa escrita."""
    sec = clean(get_section(body, "Fase 4", "Opções"))
    if not sec:
        return False
    itens = [ln for ln in sec.splitlines()
             if re.match(r"\s*([-*]|\d+[.)]|\|)\s*\S", ln) and not _SEP_RE.match(ln)]
    if itens and itens[0].lstrip().startswith("|"):
        itens = itens[1:]  # cabeçalho da tabela
    return len(itens) >= 5 or "justific" in fold(sec)


def _causa_na_com_confirmada(body: str) -> bool:
    """'Causa-raiz adotada: n/a' (texto fora da tabela) convivendo com hipótese confirmada ou camada [fato]."""
    sec = clean(get_section(body, "Fase 3", "Causa-raiz adotada"))
    livre = " ".join(ln for ln in sec.splitlines() if not ln.lstrip().startswith("|"))
    if not re.search(r"\bn/a\b|nenhuma (causa )?adotada|nao adotada", fold(livre)):
        return False
    cab, rows = _hipoteses(body)
    ist = _col(cab, "status", len(cab) - 1 if cab else None)
    return "[fato" in fold(sec) or any(fold(_cel(r, ist)).startswith("confirmad") for r in rows)


def _incidente(fm) -> bool:
    return fold(str(fm.get("modo", ""))) == "incidente"


def _contencao_sem(fm, body: str, chave: str) -> bool:
    """True se (em modo incidente) alguma contenção registrada não preenche a coluna `chave`."""
    if not _incidente(fm):
        return False
    cab, rows = _contencoes(body)
    return any(not _cel(r, _col(cab, chave)) for r in rows)


# (fase, o que falta, risco de seguir assim, verificação)
PORTOES = [
    (0, "Resumo bruto do problema vazio",
     "o sintoma original se perde e a definição pode derivar sem âncora", _f("Resumo bruto")),
    (0, "Contenção registrada sem critério de retirada",
     "a contenção vira solução definitiva sem decisão, ou nunca é retirada",
     lambda fm, body: all(_cel(r, _col(_contencoes(body)[0], "criterio", 4)) for r in _contencoes(body)[1])),
    (0, "contencao=ativa mas a seção 'Contenção em curso' está vazia",
     "ação de contenção sem dono, efeito colateral nem reversão registrados",
     lambda fm, body: fold(str(fm.get("contencao", ""))) != "ativa" or bool(_contencoes(body)[1])),
    (0, "Modo incidente: contenção sem 'pode agravar?' / aprovação de segurança (pré-mortem da ação)",
     "uma contenção que agrava o dano ou que testa um sistema de risco sem aprovação",
     lambda fm, body: not _contencao_sem(fm, body, "agravar")),
    (1, "Modo incidente sem contenção interina registrada (nem a justificativa de 'sem contenção possível') em 'Contenção em curso'",
     "investigar a fundo com o dano em curso; a contenção vem ANTES, com critério de retirada",
     lambda fm, body: not _incidente(fm) or is_filled(get_section(body, "Contenção em curso"))),
    (1, "Domínio Cynefin e modo de ação não registrados",
     "aplicar o método do domínio errado (ex.: analisar demais um problema Complexo)",
     lambda fm, body: bool(fm.get("dominio_cynefin")) and is_filled(get_section(body, "Fase 1"))),
    (2, "Declaração de necessidade vazia",
     "resolver o problema errado; solução embutida na pergunta", _f("Fase 2", "Declaração de necessidade")),
    (2, "Métrica e baseline vazios",
     "sem como provar melhora; qualquer resultado vira opinião",
     lambda fm, body: _incidente(fm) or is_filled(get_section(body, "Fase 2", "Métrica e baseline"))),
    (2, "Métrica e baseline sem valor numérico (nem a variante 'esperávamos × aconteceu')",
     "sem número não há como provar melhora nem comparar depois",
     lambda fm, body: _incidente(fm) or not is_filled(get_section(body, "Fase 2", "Métrica e baseline"))
     or _tem_numero(get_section(body, "Fase 2", "Métrica e baseline"))),
    (3, "Causa-raiz adotada vazia",
     "tratar sintoma e o problema voltar", _f("Fase 3", "Causa-raiz adotada")),
    (3, "Hipóteses de causa vazias",
     "causa única forçada, sem alternativas testadas", _f("Fase 3", "Hipóteses de causa")),
    (3, "Só 1 hipótese de causa registrada",
     "fechar cedo demais em uma causa e deixar escapar as outras barreiras (mantenha ≥ 2 vivas até refutar por dado)",
     lambda fm, body: len(_hipoteses(body)[1]) != 1),
    (3, "Hipótese sem 'o que refutaria'",
     "hipótese que nada refuta não é testável",
     lambda fm, body: all(_cel(r, _col(_hipoteses(body)[0], "refutaria", 2)) for r in _hipoteses(body)[1])),
    (3, "Causa-raiz adotada sem nenhum elo [fato]",
     "a causa ainda é hipótese: testar a solução vai testar também a causa",
     lambda fm, body: not is_filled(get_section(body, "Fase 3", "Causa-raiz adotada"))
     or "[fato" in fold(clean(get_section(body, "Fase 3", "Causa-raiz adotada")))),
    (3, "Causa-raiz única/sem camadas (use a tabela por camada: física · lógica/processo · organizacional, ou 'Causa única justificada:')",
     "falhas relevantes são multicausais; parar numa causa esconde barreiras e a camada organizacional",
     lambda fm, body: not is_filled(get_section(body, "Fase 3", "Causa-raiz adotada")) or _camadas(body) >= 2),
    (3, "'Itens não explicados' vazio (liste os fatos que a hipótese vigente não explica, ou 'Nenhum, porque ...')",
     "fechar a causa ignorando o que não encaixa (magnitude, tempo, o caso que não falhou)",
     lambda fm, body: not (is_filled(get_section(body, "Fase 3", "Hipóteses de causa"))
                           or is_filled(get_section(body, "Fase 3", "Causa-raiz adotada")))
     or is_filled(get_section(body, "Fase 3", "Itens não explicados"))),
    (3, "Hipótese(s) registrada(s) sem 'artefato discriminante' (a evidência de menor custo que as separa; peça primeiro o que já existe)",
     "hipótese errada segurada por pedidos que não a separam das outras; o artefato que decide nunca é pedido",
     lambda fm, body: not _hipoteses(body)[1]
     or bool(_bullet(get_section(body, "Fase 3", "Artefato discriminante"), "artefato discriminante"))),
    (3, "Pedido(s) sem a 'hipótese que discrimina'",
     "pedido que não separa hipóteses custa prazo e não muda o ranking", lambda fm, body: _pedidos_ok(body, "hipotese")),
    (3, "Pedido FORMAL sem 'existe? há alternativa informal?'",
     "pedido formal a algo que não existe custa semanas de relógio sem retorno",
     lambda fm, body: _pedidos_ok(body, "formal")),
    (3, f"Rodada com mais de {LIMITE_PEDIDOS_RODADA} pedidos (limite por rodada; cada um com a hipótese que discrimina)",
     "pedidos demais por rodada diluem o foco e elevam o custo", lambda fm, body: _pedidos_ok(body, "rodada")),
    (3, "Pedido errado/sem dado sem 'aprendizado' (qual premissa falhou: destinatário, artefato, formato, momento)",
     "o mesmo tipo de pedido errado se repete", lambda fm, body: _pedidos_ok(body, "aprendizado")),
    (3, f"{LIMITE_SEM_MUDAR}+ pedidos seguidos sem mudar o ranking e nenhum 'já existe e posso pedir de graça' registrado",
     "a hipótese vigente vira inércia; liste os artefatos existentes ainda não pedidos e pergunte ao usuário o que existe",
     lambda fm, body: _pedidos_ok(body, "estagnado")),
    (3, "Teste negativo sem N/poder declarado (N de tentativas, taxa possível, fidelidade da reprodução)",
     "'não reproduziu' sem poder não derruba hipótese: N zeros ⇒ taxa < ~3/N; escale N/ritmo ou mude o tipo de variação",
     lambda fm, body: _pedidos_ok(body, "negativo_sem_poder")),
    (3, "Modo incidente: 'Decisões fora da minha esfera' vazia (≥ 1 linha: quem mais viu, regulador, quem decide parar/avisar)",
     "a camada organizacional/regulatória fica sem dono nem evidência",
     lambda fm, body: not _incidente(fm) or is_filled(get_section(body, "Decisões fora"))),
    (3, "'Causa-raiz adotada' diz n/a mas há hipótese confirmada ou camada [fato] (decida: adote ou rebaixe)",
     "o relatório final contradiz o diário; ninguém decidiu a causa",
     lambda fm, body: not _causa_na_com_confirmada(body)),
    (4, "Critério de encerramento da investigação não registrado (o que mudaria a conclusão? já tenho? senão, o que falta pedir)",
     "encerrar por rito ou cedo demais (ou esperar sem limite)",
     lambda fm, body: is_filled(get_section(body, "Fase 3", "Critério de encerramento"))),
    (4, "Nenhuma opção registrada (≥ 5, incluindo 'eliminar' e 'não fazer nada') nem justificativa",
     "decidir sem comparar alternativas; em incidente, sem contramedida interina para operar com segurança",
     lambda fm, body: _opcoes_ok(body)),
    (4, "Solução escolhida vazia",
     "ir para teste sem decisão explícita sobre o que testar", _f("Fase 4", "Solução")),
    (5, "Nenhum experimento/protótipo registrado",
     "implantar sem aprendizado validado", _f("Fase 5", "Experimentos")),
    (5, "Decisão (perseverar/pivotar/parar) vazia",
     "o resultado do teste não vira decisão", _f("Fase 5", "Decisão")),
    (6, "Monitoramento vazio",
     "o problema pode voltar sem ninguém perceber", _f("Fase 6", "Monitoramento")),
    (6, "Resultado final vazio",
     "caso encerrado sem registrar o que aconteceu", _f("Fase 6", "Resultado final")),
]

_LOG_PENDENTE = re.compile(r"⚠|aviso|pendent")
_LOG_RESOLVIDO = re.compile(r"decisao|decidiu|resolvid|✔|✓|aceit")


def _log_pendencias(body: str) -> list[str]:
    log = clean_keep_labels(get_section(body, "Log de decis"))
    out = []
    for ln in log.splitlines():
        ln = re.sub(r"^\s*[-*]\s+", "", ln).strip()
        f = fold(ln)
        if ln and not _SEP_RE.match(ln) and _LOG_PENDENTE.search(f) and not _LOG_RESOLVIDO.search(f):
            out.append(ln)
    return out


def _fora_de_ordem(fm, body, fase) -> str | None:
    """Conteúdo de fase adiante do frontmatter `fase` (ou lacunas entre elas). Volta de fase registrada em
    'Ciclos de reabertura' ou 'Fase N retroativa/pulada' no Log é aceita."""
    mais_adiante = max((n for n in range(2, 7) if _conteudo_fase(body, n)), default=0)
    if mais_adiante <= fase or is_filled(get_section(body, "Ciclos de reabertura")):
        return None
    log = fold(get_section(body, "Log de decis"))
    lacunas = [n for n in range(max(fase, 1), mais_adiante)
               if n >= 2 and n > fase and not _conteudo_fase(body, n)
               and not re.search(rf"fase {n}[^\n]*(retroativ|pul|adiad)", log)]
    msg = f"frontmatter diz fase {fase}, mas há conteúdo da Fase {mais_adiante} (use ps.py set <id> fase=N)"
    if lacunas:
        msg += "; fases vazias no meio: " + ", ".join(map(str, lacunas))
    return msg


def _justificada(body: str, n: int) -> bool:
    """O Log registra que a Fase n foi pulada/dispensada/não se aplica (justificativa aceita no fechamento)."""
    return bool(re.search(rf"fase {n}[^\n]*(pul|dispens|n/a|nao se aplica|nao aplic|retroativ|adiad|justific)",
                          fold(get_section(body, "Log de decis"))))


def check_session(cfg: Cfg, ident: str, fechamento: bool = False) -> list[str]:
    """Lista avisos das fases <= fase atual, mais pendências do Log e fases fora de ordem.
    `fechamento` (ou status=encerrada) confere TODAS as fases como se fosse a 6; Fases 4–6 vazias
    passam se o Log as justifica ('Fase 5 dispensada: ...'). Nunca bloqueia (devolve só mensagens)."""
    path = find_session(cfg, ident)
    fm, body = split_fm(path.read_text(encoding="utf-8"))
    try:
        fase = fase_fm = int(fm.get("fase", 0))
    except ValueError:
        fase = fase_fm = 0
    fechando = fechamento or fold(str(fm.get("status", ""))) == "encerrada"
    if fechando:
        fase = 6
    avisos = [f"AVISO Fase {f}: {msg}. Risco de seguir assim: {risco}."
              for f, msg, risco, ok in PORTOES
              if f <= fase and not ok(fm, body) and not (fechando and f >= 4 and _justificada(body, f))]
    ordem = _fora_de_ordem(fm, body, fase_fm)
    if ordem:
        avisos.append(f"AVISO Ordem das fases: {ordem}. Risco de seguir assim: o fluxo perde a sequência "
                      "(registre a volta/salto em 'Ciclos de reabertura' ou no Log).")
    for ln in _log_pendencias(body):
        resumo = ln if len(ln) <= 90 else ln[:89].rstrip() + "…"
        avisos.append(f"AVISO Log: pendência sem decisão registrada — \"{resumo}\". Risco de seguir assim: "
                      "o aviso some do radar e o caso fecha com problema aberto (acrescente 'decisão: ...').")
    return avisos


def resumir_avisos(avisos: list[str]) -> str:
    """Saída curta do `check --resumo`: contagem por fase + 1 linha por aviso (sem o 'risco')."""
    if not avisos:
        return "OK: nenhum aviso."
    cont: dict = {}
    for a in avisos:
        m = re.match(r"AVISO (Fase \d+|Log|Ordem das fases)", a)
        cont[m.group(1) if m else "outro"] = cont.get(m.group(1) if m else "outro", 0) + 1
    topo = f"{len(avisos)} aviso(s): " + " · ".join(f"{k} ×{n}" for k, n in cont.items())
    linhas = []
    for a in avisos:
        corpo = a.split(". Risco de seguir assim")[0].removeprefix("AVISO ")
        linhas.append("- " + (corpo if len(corpo) <= 120 else corpo[:119].rstrip() + "…"))
    return topo + "\n" + "\n".join(linhas)


def registrar_check(cfg: Cfg, ident: str, avisos: list[str], fechamento: bool, hoje: dt.date | None = None) -> None:
    """Grava no topo do Log a execução do `check` (auditável). Evita as palavras que o próprio check
    lê como pendência ('aviso', 'pendente')."""
    hoje = hoje or dt.date.today()
    path = find_session(cfg, ident)
    txt = path.read_text(encoding="utf-8")
    m = re.search(r"^## Log de decis.*$", txt, re.M)
    if not m:
        raise PsError("sessão sem a seção 'Log de decisões e desvios'")
    cont: dict = {}
    for a in avisos:
        k = (re.match(r"AVISO (Fase \d+|Log|Ordem das fases)", a) or [None, "outro"])[1]
        cont[k] = cont.get(k, 0) + 1
    detalhe = ": " + ", ".join(f"{k} ×{n}" for k, n in cont.items()) if cont else " (limpo)"
    linha = f"- {hoje:%Y-%m-%d} · check{' de fechamento' if fechamento else ''} · {len(avisos)} alerta(s) de portão{detalhe}"
    path.write_text(txt[:m.end()] + "\n" + linha + txt[m.end():], encoding="utf-8")


# --------------------------------------------------------------------------- buscas

def _wiki_files(cfg: Cfg) -> list[Path]:
    arqs = []
    for sub in ("concepts", "sources", "projects"):
        d = cfg.wiki / sub
        if d.is_dir():
            arqs += sorted(d.rglob("*.md"))
    idx = cfg.wiki / "index.md"
    if idx.exists():
        arqs.append(idx)
    return arqs


def search_wiki(cfg: Cfg, query: str, n: int = 5) -> list[dict]:
    toks = tokens(query)
    if not toks:
        raise PsError("informe ao menos um termo com 3+ letras")
    if not cfg.wiki.is_dir():
        raise PsError(f"wiki não encontrada em {cfg.wiki} (defina PS_WIKI_DIR)")
    frase = fold(query).strip()
    res = []
    for p in _wiki_files(cfg):
        txt = p.read_text(encoding="utf-8", errors="replace")
        fm, _ = split_fm(txt)
        titulo = str(fm.get("title") or p.stem)
        ft = fold(txt)
        score = sum(min(ft.count(t), 15) for t in toks)
        score += sum(8 for t in toks if t in fold(titulo))
        tags = fold(" ".join(fm["tags"]) if isinstance(fm.get("tags"), list) else str(fm.get("tags", "")))
        score += sum(4 for t in toks if t in tags)
        if len(frase) > 3 and frase in ft:
            score += 10
        if score <= 0:
            continue
        alvo = frase if frase in ft else max(toks, key=ft.count)
        res.append({"score": score, "titulo": titulo, "link": p.stem,
                    "caminho": p.relative_to(cfg.wiki).as_posix(),
                    "trecho": snippet(txt, ft, alvo)})
    res.sort(key=lambda r: -r["score"])
    return res[:n]


# Radicais (sem acento, minúsculos, >= 4 letras) -> número do princípio / parâmetro TRIZ. [complementar]
# Ajuda a busca lexical a achar o princípio por sinônimos usados em software/processos/segurança.
TRIZ_SINONIMOS = {
    1: ("dividir", "segment", "modul", "fatiar", "especializ"),
    2: ("extrair", "extracao", "separar"),
    3: ("especific", "personaliz"),
    4: ("assimetr", "desigual"),
    5: ("combin", "unific", "agrupar", "consolid", "integra"),
    6: ("universal", "multifun", "polivalen"),
    7: ("aninha", "encapsul"),
    8: ("contrapeso", "compens", "equilibr", "balanc"),
    9: ("neutraliz", "contrabalan"),
    10: ("antecip", "preparar", "previa"),
    11: ("redundan", "reserva", "backup", "failsafe", "fail", "toleranc", "contingenc", "seguranc",
         "protecao", "defesa", "resilien", "sobressal", "folga", "falha"),
    13: ("inverter", "inversao", "oposto", "contrario"),
    15: ("dinamic", "flexib", "adaptav", "configur", "parametr", "ajustav"),
    16: ("parcial", "excessiv", "aproxim"),
    17: ("dimensao", "canal"),
    19: ("periodic", "ciclo", "lote", "janela", "pulso", "intermit", "rodizio"),
    20: ("ocios", "espera", "ocupad"),
    21: ("urgen", "rapido", "acelera", "pico"),
    22: ("beneficio", "aproveitar"),
    23: ("feedback", "realiment", "monitor", "alerta", "medir", "retorno", "controle"),
    24: ("mediador", "intermedi", "proxy", "interface", "adaptador", "gateway", "buffer"),
    25: ("autoserv", "automa", "sozinho", "autonom"),
    26: ("copia", "simul", "ensaio", "prototip", "replica", "sandbox", "homolog", "staging"),
    27: ("descart", "barato", "temporar", "provisor"),
    32: ("visib", "indicador", "sinaliz", "transpar", "painel", "visual", "status"),
    33: ("homogene", "padron", "uniform", "compatib", "unidade", "contrato"),
    34: ("renov", "rotacao", "expirar"),
    36: ("formaliz", "informal"),
    39: ("isolament", "isolar", "blindag", "protegid"),
    40: ("hibrid", "composto"),
}
TRIZ_PARAM_SINONIMOS = {
    1: ("carga", "demanda"),
    9: ("veloc", "rapid", "prazo", "latenc", "agilid"),
    11: ("pressao", "estress", "prazo", "tensao"),
    13: ("consist", "integrid", "estabil"),
    14: ("robust", "resist"),
    18: ("transpar", "visib"),
    24: ("comunica", "ruido", "distor"),
    25: ("espera", "retrabalh", "atraso", "prazo"),
    23: ("desperd", "custo", "insumo"),
    27: ("confiab", "rigor", "qualid", "seguranc", "falha", "robust"),
    28: ("indicador", "dado"),
    29: ("fidelid", "conform", "aderenc", "rigor"),
    30: ("risco", "interfer", "ameaca"),
    31: ("colateral", "novo problema"),
    33: ("facil", "usabil", "adocao"),
    34: ("reparo", "recuper", "conserto", "rollback"),
    35: ("flexib", "versatil", "adaptav"),
    36: ("complex",),
    37: ("detect", "enxerg", "observ", "monitor"),
    38: ("automa",),
    39: ("produtiv", "eficien", "rendimento"),
}
TRIZ_PONTO_DE_PARTIDA = (1, 10, 15, 23)  # leitura geral, usados quando nada bate (não derivados do texto)


def _triz_linhas(cfg: Cfg):
    """Gera (tipo, número, nome, descrição) das duas tabelas de triz-40-principios.md."""
    if not cfg.triz_ref.exists():
        raise PsError(f"referência TRIZ ausente: {cfg.triz_ref}")
    tipo = None
    for ln in cfg.triz_ref.read_text(encoding="utf-8").splitlines():
        if not ln.startswith("|") or _SEP_RE.match(ln):
            continue
        f = fold(ln)
        if f.startswith("| # |"):
            tipo = "Princípio" if "princ" in f else "Parâmetro"
            continue
        cel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if tipo and len(cel) >= 3 and cel[0].isdigit():
            yield tipo, int(cel[0]), cel[1], cel[2]


def search_triz(cfg: Cfg, query: str, n: int = 8) -> list[str]:
    """Princípios/parâmetros TRIZ que batem com o texto (lexical + sinônimos). Cada item traz número, NOME
    e a pergunta-guia/leitura. Vazio = nada bateu (o CLI mostra pontos de partida de leitura geral)."""
    toks = tokens(query)
    if not toks:
        raise PsError("informe ao menos um termo com 3+ letras")
    achados = []
    for tipo, num, nome, desc in _triz_linhas(cfg):
        fl = fold(f"{nome} {desc}")
        s = sum(fl.count(t) for t in toks)
        sin = TRIZ_SINONIMOS if tipo == "Princípio" else TRIZ_PARAM_SINONIMOS
        if any(tk.startswith(r) for r in sin.get(num, ()) for tk in toks):
            s += 3
        if s:
            achados.append((s, f"{tipo} {num} — {nome}: {desc}"))
    achados.sort(key=lambda x: -x[0])
    return [ln for _, ln in achados[:n]]


def triz_ponto_de_partida(cfg: Cfg) -> list[str]:
    return [f"Princípio {num} — {nome}: {desc}" for tipo, num, nome, desc in _triz_linhas(cfg)
            if tipo == "Princípio" and num in TRIZ_PONTO_DE_PARTIDA]


def search_casos(cfg: Cfg, query: str, n: int = 5) -> list[str]:
    toks = tokens(query)
    if not toks:
        raise PsError("informe ao menos um termo com 3+ letras")
    saidas = []
    for p in sorted(cfg.casos.glob("CASO-*.md")):
        txt = p.read_text(encoding="utf-8")
        ft = fold(txt)
        s = sum(min(ft.count(t), 10) for t in toks)
        if s:
            fm, _ = split_fm(txt)
            saidas.append((s, f"{fm.get('id', p.stem)} — {fm.get('titulo', '')} ({p.name})\n   "
                              + snippet(txt, ft, max(toks, key=ft.count))))
    saidas.sort(key=lambda x: -x[0])
    return [t for _, t in saidas[:n]]


# --------------------------------------------------------------------------- fechamento de caso

def _next_caso_num(cfg: Cfg) -> int:
    nums = [int(m.group(1)) for p in cfg.casos.glob("CASO-*.md")
            if (m := re.match(r"CASO-(\d+)", p.name))]
    idx = cfg.casos / "index.md"
    if idx.exists():
        nums += [int(x) for x in re.findall(r"^\|\s*CASO-(\d+)", idx.read_text(encoding="utf-8"), re.M)]
    return max(nums, default=0) + 1


def _unique(path: Path) -> Path:
    if not path.exists():
        return path
    i = 2
    while True:
        cand = path.with_name(f"{path.stem} ({i}){path.suffix}")
        if not cand.exists():
            return cand
        i += 1


def _metodos_linhas(texto: str) -> list[str]:
    return [re.sub(r"^\s*[-*]\s+", "", ln).strip() for ln in clean(texto).splitlines() if ln.strip()]


def _wikilinks(linhas: list[str]) -> list[str]:
    achados = []
    for ln in linhas:
        f = fold(ln)
        for termo, pagina in METODOS_WIKI.items():
            if termo in f and pagina not in achados:
                achados.append(pagina)
    return achados


def frase(text: str, n: int) -> str:
    """Primeira frase, em uma linha curta e terminada em pontuação (sem '..' nem '…' no meio de palavra)."""
    t = one_line(text, 10_000)
    t = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ý\"“])", t, maxsplit=1)[0]
    if len(t) > n:
        t = t[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return t if t.endswith((".", "…", "!", "?")) else t + "."


def _cell(s: str) -> str:
    return one_line(s, 90).replace("|", "/") or "—"


def case_close(cfg: Cfg, ident: str, hoje: dt.date | None = None) -> dict:
    hoje = hoje or dt.date.today()
    path = find_session(cfg, ident)
    txt = path.read_text(encoding="utf-8")
    fm, body = split_fm(txt)
    if fm.get("caso"):
        raise PsError(f"sessão já encerrada como {fm['caso']}")
    avisos = check_session(cfg, ident, fechamento=True)

    titulo = str(fm.get("titulo", path.stem))
    dominio = str(fm.get("dominio_cynefin", "")) or "—"
    tags = fm.get("tags") if isinstance(fm.get("tags"), list) else []
    campo = lambda h2, h3=None: clean(get_section(body, h2, h3))  # noqa: E731
    problema = campo("Fase 2", "Declaração de necessidade") or campo("Resumo bruto")
    contexto = campo("Contexto")
    causa = campo("Fase 3", "Causa-raiz adotada")
    solucao = campo("Fase 4", "Solução")
    teste = "\n\n".join(f"**{rotulo}:** {x}" for rotulo, x in (
        ("Experimento", campo("Fase 5", "Experimentos")), ("Resultados", campo("Fase 5", "Resultados")),
        ("Decisão", campo("Fase 5", "Decisão"))) if x)
    resultado = campo("Fase 6", "Resultado final")
    licoes = campo("Fase 6", "Lições")
    metodos = _metodos_linhas(get_section(body, "Fase 6", "Métodos usados"))
    wl = _wikilinks(metodos)

    cfg.casos.mkdir(parents=True, exist_ok=True)
    caso_id = f"CASO-{_next_caso_num(cfg):03d}"
    slug = slugify(titulo)

    # --- rascunhos da wiki (nunca escreve na wiki real)
    cfg.rascunhos.mkdir(parents=True, exist_ok=True)
    caso_titulo = f"Caso - {titulo}"
    proj = _unique(cfg.rascunhos / f"{safe_filename(caso_titulo)}.md")
    proj.write_text(_rascunho_caso(fm, titulo, caso_titulo, slug, dominio, tags, problema, contexto,
                                   causa, solucao, teste, resultado, licoes, metodos, wl, path.name, hoje),
                    encoding="utf-8")
    rascunhos = [proj]
    conc = _rascunho_conceito(cfg, body, caso_titulo, tags, hoje)
    if conc:
        rascunhos.append(conc)

    # --- ficha do caso
    tpl = (cfg.templates / "caso.md").read_text(encoding="utf-8")
    vazio = lambda s: s or SEM_REGISTRO  # noqa: E731
    subs = {
        "caso_id": caso_id, "titulo": titulo.replace('"', '\\"'), "sessao_id": str(fm.get("id", "")),
        "data": f"{hoje:%Y-%m-%d}", "dominio": dominio, "tags": "[" + ", ".join(tags) + "]",
        "problema": vazio(problema), "contexto": vazio(contexto), "causa": vazio(causa),
        "solucao": vazio(solucao), "teste": vazio(teste), "resultado": vazio(resultado),
        "licoes": vazio(licoes),
        "metodos": "\n".join(f"- {m}" for m in metodos) or SEM_REGISTRO,
        "rascunhos": "\n".join(f"- rascunhos-wiki/{r.name}" for r in rascunhos),
    }
    for k, v in subs.items():
        tpl = tpl.replace("{{" + k + "}}", v)
    caso_path = cfg.casos / f"{caso_id}_{slug}.md"
    caso_path.write_text(tpl, encoding="utf-8")

    # --- índice
    idx = cfg.casos / "index.md"
    linha = (f"| {caso_id} | {hoje:%Y-%m-%d} | {_cell(titulo)} | {_cell(dominio)} | {_cell(causa)} | "
             f"{_cell(solucao)} | {_cell(resultado)} | {_cell(', '.join(tags))} |\n")
    base = idx.read_text(encoding="utf-8") if idx.exists() else (
        "# Casos resolvidos\n\n| id | data | título | domínio Cynefin | causa-raiz | solução | resultado | tags |\n"
        "|---|---|---|---|---|---|---|---|\n")
    if not base.endswith("\n"):
        base += "\n"
    idx.write_text(base + linha, encoding="utf-8")

    # --- sessão
    novo = set_fm(set_fm(set_fm(txt, "status", "encerrada"), "fase", "6"), "caso", caso_id)
    path.write_text(novo, encoding="utf-8")
    return {"caso": caso_path, "caso_id": caso_id, "rascunhos": rascunhos, "avisos": avisos}


def _rascunho_caso(fm, titulo, caso_titulo, slug, dominio, tags, problema, contexto, causa, solucao,
                   teste, resultado, licoes, metodos, wl, arquivo_sessao, hoje) -> str:
    todas = list(dict.fromkeys(["caso", "resolucao-de-problemas", *tags] + ([slugify(dominio)] if dominio != "—" else [])))
    resumo = ["Caso de resolução de problemas" + (f" (domínio Cynefin: {dominio})" if dominio != "—" else "") + ".",
              f"Problema: {frase(problema, 220)}" if problema else f"Tema: {titulo}."]
    if causa:
        resumo.append(f"Causa-raiz: {frase(causa, 200)}")
    if solucao:
        resumo.append(f"Solução adotada: {frase(solucao, 200)}")
    if resultado:
        resumo.append(f"Resultado: {frase(resultado, 200)}")
    partes = [
        "---", f'title: "{caso_titulo.replace(chr(34), chr(39))}"', "type: project", "page_type: finding", f"project: {slug}",
        f"tags: [{', '.join(todas)}]", "status: draft", f"created: {hoje:%Y-%m-%d}",
        f"updated: {hoje:%Y-%m-%d}", "sources: []", "---", "", " ".join(resumo), "",
    ]
    for cab, conteudo in (("Contexto", contexto), ("Problema definido", problema), ("Causa-raiz", causa),
                          ("Solução e teste", "\n\n".join(x for x in (solucao, teste) if x)),
                          ("Resultado", resultado), ("Lições", licoes)):
        if conteudo:
            partes += [f"## {cab}", "", conteudo, ""]
    if metodos:
        partes += ["## Métodos aplicados", ""]
        partes += [f"- {m}" for m in metodos] + [""]
    if wl:
        partes += ["## Ver também", ""] + [f"- [[{p}]]" for p in wl] + [""]
    partes.append(f"<!-- Rascunho gerado por ps.py case-close a partir de sessoes/{arquivo_sessao}. "
                  "Revisar e remover este comentário ao promover para a wiki. -->")
    return "\n".join(partes) + "\n"


def _rascunho_conceito(cfg: Cfg, body: str, caso_titulo: str, tags: list, hoje) -> Path | None:
    kv = kv_bullets(get_section(body, "Fase 6", "Padrão novo"))
    pega = lambda prefixo: next((v for k, v in kv.items() if k.startswith(prefixo)), "")  # noqa: E731
    titulo, resumo = pega("titulo do conceito"), pega("resumo")
    if not (titulo and resumo):
        return None
    tipo = pega("tipo").lower()
    tipo = tipo if tipo in {"framework", "tactic", "technique", "signal", "model"} else "tactic"
    quando = pega("quando usar")
    partes = ["---", f'title: "{titulo.replace(chr(34), chr(39))}"', "type: concept", f"page_type: {tipo}",
              f"tags: [{', '.join(dict.fromkeys(['resolucao-de-problemas', *tags]))}]", "status: draft",
              f"created: {hoje:%Y-%m-%d}", f"updated: {hoje:%Y-%m-%d}", "sources: []", "---", "", resumo, ""]
    if quando:
        partes += ["## Details", "", f"Quando usar: {quando}", ""]
    partes += ["## Examples in use", "", f"- Aplicado em [[{caso_titulo}]].", "",
               "<!-- Rascunho gerado por ps.py case-close. Revisar, checar se já existe conceito equivalente "
               "na wiki (preferir editar/mesclar a criar) e remover este comentário ao promover. -->"]
    path = _unique(cfg.rascunhos / f"{safe_filename(titulo)}.md")
    path.write_text("\n".join(partes) + "\n", encoding="utf-8")
    return path


# --------------------------------------------------------------------------- export / doctor

def export_session(cfg: Cfg, ident: str) -> str:
    path = find_session(cfg, ident)
    fm, body = split_fm(path.read_text(encoding="utf-8"))
    linhas = [f"# Resumo executivo — {fm.get('titulo', path.stem)}", "",
              f"- Sessão: {fm.get('id')} · fase {fm.get('fase')} · status {fm.get('status')}",
              f"- Domínio Cynefin: {fm.get('dominio_cynefin') or '—'}", ""]
    for cab, h2, h3 in (("Problema", "Fase 2", "Declaração de necessidade"),
                        ("Métrica e baseline", "Fase 2", "Métrica e baseline"),
                        ("Causa-raiz", "Fase 3", "Causa-raiz adotada"),
                        ("Solução escolhida", "Fase 4", "Solução"),
                        ("Decisão do teste", "Fase 5", "Decisão"),
                        ("Resultado", "Fase 6", "Resultado final"),
                        ("Monitoramento", "Fase 6", "Monitoramento")):
        t = clean(get_section(body, h2, h3))
        if t:
            linhas += [f"## {cab}", t, ""]
    if not clean(get_section(body, "Fase 2", "Declaração de necessidade")):
        linhas += ["## Problema (resumo bruto)", clean(get_section(body, "Resumo bruto")) or "—", ""]
    avisos = check_session(cfg, ident)
    if avisos:
        linhas += ["## Avisos pendentes", *[f"- {a}" for a in avisos], ""]
    return "\n".join(linhas)


def doctor(cfg: Cfg) -> list[tuple[str, str]]:
    r = []
    ok = lambda c, a, b: r.append(("OK" if c else "FALHA", a if c else b))  # noqa: E731
    v = sys.version_info
    ok(v >= (3, 9), f"Python {v.major}.{v.minor}", f"Python {v.major}.{v.minor} (precisa 3.9+)")
    if cfg.wiki.is_dir():
        nc = len(list((cfg.wiki / "concepts").glob("*.md"))) if (cfg.wiki / "concepts").is_dir() else 0
        ns = len(list((cfg.wiki / "sources").glob("*.md"))) if (cfg.wiki / "sources").is_dir() else 0
        ok(nc > 0, f"Wiki em {cfg.wiki} ({nc} conceitos, {ns} fontes)", f"Wiki sem conceitos em {cfg.wiki}")
    else:
        ok(False, "", f"Wiki não encontrada em {cfg.wiki} (defina PS_WIKI_DIR)")
    ok((cfg.skill_dir / "SKILL.md").exists(), "Skill resolver-problema presente",
       f"SKILL.md ausente em {cfg.skill_dir}")
    refs = cfg.skill_dir / "references"
    falt = [n for n in ("00-contencao-incidente.md", "01-intake-e-classificacao.md", "02-definicao-do-problema.md", "03-causa-raiz.md",
                        "04-solucoes.md", "05-teste-e-validacao.md", "06-reter-e-aprender.md",
                        "seletor-de-metodos.md", "metodos-complementares.md", "triz-40-principios.md")
            if not (refs / n).exists()]
    ok(not falt, "Referências da skill completas", f"Referências ausentes: {', '.join(falt)}")
    falt = [n for n in ("sessao.md", "experimento.md", "caso.md") if not (cfg.templates / n).exists()]
    ok(not falt, "Templates presentes", f"Templates ausentes: {', '.join(falt)}")
    for d in (cfg.sessoes, cfg.casos, cfg.rascunhos):
        ok(d.is_dir() and os.access(d, os.W_OK), f"Pasta gravável: {d.name}/", f"Pasta ausente/sem escrita: {d}")
    pdf = cfg.wiki.parent / "raw" / "Artigos" / "TRIZ_Contradiction_Matrix.pdf"
    r.append(("OK" if pdf.exists() else "AVISO",
              "PDF da matriz TRIZ encontrado" if pdf.exists() else "PDF da matriz TRIZ não encontrado (só afeta a consulta à matriz 39×39)"))
    r.append(("OK" if shutil.which("pdftotext") else "AVISO",
              "pdftotext disponível" if shutil.which("pdftotext") else "pdftotext ausente (só afeta a leitura dos PDFs)"))
    return r


# --------------------------------------------------------------------------- CLI

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="ps.py", description="Apoio ao /resolver-problema")
    p.add_argument("--dir", default=None, help="pasta das sessões (padrão: sessoes/ ou env PS_SESSOES_DIR)")
    sub = p.add_subparsers(dest="cmd", required=True)
    # --dir também vale depois do subcomando (ps.py new "x" --dir pasta); SUPPRESS preserva o valor global
    dp = argparse.ArgumentParser(add_help=False)
    dp.add_argument("--dir", default=argparse.SUPPRESS, help="pasta das sessões (simulações/testes)")
    s = sub.add_parser("new", help="cria uma sessão", parents=[dp]); s.add_argument("titulo")
    sub.add_parser("list", help="lista sessões", parents=[dp])
    s = sub.add_parser("set", help="edita campos do frontmatter", parents=[dp])
    s.add_argument("id"); s.add_argument("pares", nargs="+", help="fase=3 status=em-teste dominio_cynefin=complicado,caotico modo=incidente contencao=ativa tags=a,b")
    s = sub.add_parser("check", help="avisos de portão (não bloqueiam)", parents=[dp]); s.add_argument("id")
    s.add_argument("--fechamento", action="store_true", help="confere todas as fases (use antes de encerrar)")
    s.add_argument("--resumo", action="store_true", help="saída curta: contagem por fase + 1 linha por aviso")
    s.add_argument("--registrar", action="store_true", help="grava no Log que o check foi rodado (auditável)")
    s = sub.add_parser("wiki", help="busca na wiki"); s.add_argument("termos"); s.add_argument("--n", type=int, default=5)
    s = sub.add_parser("triz", help="busca princípios/parâmetros TRIZ"); s.add_argument("texto")
    s = sub.add_parser("casos", help="busca casos resolvidos"); s.add_argument("palavras")
    s = sub.add_parser("case-close", help="encerra sessão: ficha do caso + rascunhos da wiki", parents=[dp]); s.add_argument("id")
    s = sub.add_parser("export", help="resumo executivo da sessão", parents=[dp]); s.add_argument("id")
    sub.add_parser("doctor", help="verifica o ambiente")
    return p


def main(argv=None, cfg: Cfg | None = None) -> int:
    cfg = cfg or Cfg()
    args = build_parser().parse_args(argv)
    if getattr(args, "dir", None):
        cfg.sessoes_dir = Path(args.dir)
    try:
        if args.cmd == "new":
            print(new_session(cfg, args.titulo))
        elif args.cmd == "list":
            rows = list_sessions(cfg)
            if not rows:
                print("Nenhuma sessão ainda. Use: python tools/ps.py new \"<título>\"")
            for r in rows:
                print(f"{r['id']}  fase {r['fase']}  {r['status']:<10}  {r['titulo']}")
        elif args.cmd == "set":
            print(set_fields(cfg, args.id, args.pares))
        elif args.cmd == "check":
            avisos = check_session(cfg, args.id, fechamento=args.fechamento)
            if args.resumo:
                print(resumir_avisos(avisos))
            else:
                print("\n".join(avisos) if avisos else "OK: nenhum aviso para as fases até a atual.")
            if args.registrar:
                registrar_check(cfg, args.id, avisos, args.fechamento)
        elif args.cmd == "wiki":
            res = search_wiki(cfg, args.termos, args.n)
            if not res:
                print("Nada encontrado na wiki para esses termos (tente sinônimos, inclusive em inglês).")
            for i, r in enumerate(res, 1):
                print(f"{i}. [[{r['link']}]] — {r['titulo']}  ({r['caminho']}, relevância {r['score']})\n   {r['trecho']}")
        elif args.cmd == "triz":
            res = search_triz(cfg, args.texto)
            if res:
                print("\n".join(res))
            else:
                print("Nenhum princípio/parâmetro bate com esse texto. Abstraia a contradição (parâmetros em "
                      "references/triz-40-principios.md, 2ª tabela) e tente de novo. Pontos de partida de leitura "
                      "geral (não derivados do seu texto):")
                print("\n".join(triz_ponto_de_partida(cfg)))
        elif args.cmd == "casos":
            res = search_casos(cfg, args.palavras)
            if res:
                print("\n".join(res))
            else:
                n = len(list(cfg.casos.glob("CASO-*.md")))
                print("Ainda não há casos registrados." if n == 0 else "Nenhum caso parecido com essas palavras.")
        elif args.cmd == "case-close":
            out = case_close(cfg, args.id)
            for a in out["avisos"]:
                print(a)
            print(f"{out['caso_id']} criado: {out['caso']}")
            for r in out["rascunhos"]:
                print(f"rascunho wiki: {r}")
            print("A wiki NÃO foi alterada. Para promover um rascunho, veja o README (seção 'Promover').")
        elif args.cmd == "export":
            print(export_session(cfg, args.id))
        elif args.cmd == "doctor":
            falhou = False
            for estado, msg in doctor(cfg):
                print(f"[{estado}] {msg}")
                falhou |= estado == "FALHA"
            return 1 if falhou else 0
    except PsError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
