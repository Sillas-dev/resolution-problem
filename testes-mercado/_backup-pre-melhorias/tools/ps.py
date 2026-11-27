#!/usr/bin/env python3
"""ps.py — apoio à skill /resolver-problema (somente stdlib).

Sessões, busca na wiki / TRIZ / casos, avisos de portão e fechamento de caso.
Regra de ouro: NUNCA escreve na wiki da Base de conhecimento; rascunhos vão para rascunhos-wiki/.

Ambiente: PS_ROOT (raiz do projeto) e PS_WIKI_DIR (wiki) sobrescrevem os padrões.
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
SEM_REGISTRO = "_(não registrado na sessão)_"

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
    def __init__(self, root=None, wiki=None):
        self.root = Path(root or os.environ.get("PS_ROOT") or DEFAULT_ROOT)
        env_wiki = os.environ.get("PS_WIKI_DIR")
        self.wiki = Path(wiki or env_wiki or self.root.parent / "Base de conhecimento" / "wiki")

    @property
    def sessoes(self): return self.root / "sessoes"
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
    slug = re.sub(r"[^a-z0-9]+", "-", fold(s)).strip("-")
    return (slug[:maxlen].strip("-")) or "sem-titulo"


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
            txt = set_fm(txt, "dominio_cynefin", v)
        elif k == "tags":
            lista = [t.strip() for t in v.split(",") if t.strip()]
            txt = set_fm(txt, "tags", "[" + ", ".join(lista) + "]")
        else:
            raise PsError(f"campo '{k}' não editável (use fase, status, dominio_cynefin, tags)")
    path.write_text(txt, encoding="utf-8")
    return path


# --------------------------------------------------------------------------- avisos (portões)

def _f(h2, h3=None):
    return lambda fm, body: is_filled(get_section(body, h2, h3))


# (fase, o que falta, risco de seguir assim, verificação)
PORTOES = [
    (0, "Resumo bruto do problema vazio",
     "o sintoma original se perde e a definição pode derivar sem âncora", _f("Resumo bruto")),
    (1, "Domínio Cynefin e modo de ação não registrados",
     "aplicar o método do domínio errado (ex.: analisar demais um problema Complexo)",
     lambda fm, body: bool(fm.get("dominio_cynefin")) and is_filled(get_section(body, "Fase 1"))),
    (2, "Declaração de necessidade vazia",
     "resolver o problema errado; solução embutida na pergunta", _f("Fase 2", "Declaração de necessidade")),
    (2, "Métrica e baseline vazios",
     "sem como provar melhora; qualquer resultado vira opinião", _f("Fase 2", "Métrica e baseline")),
    (3, "Causa-raiz adotada vazia",
     "tratar sintoma e o problema voltar", _f("Fase 3", "Causa-raiz adotada")),
    (3, "Hipóteses de causa vazias",
     "causa única forçada, sem alternativas testadas", _f("Fase 3", "Hipóteses de causa")),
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


def check_session(cfg: Cfg, ident: str) -> list[str]:
    """Lista avisos das fases <= fase atual. Nunca bloqueia (devolve só mensagens)."""
    path = find_session(cfg, ident)
    fm, body = split_fm(path.read_text(encoding="utf-8"))
    try:
        fase = int(fm.get("fase", 0))
    except ValueError:
        fase = 0
    return [f"AVISO Fase {f}: {msg}. Risco de seguir assim: {risco}."
            for f, msg, risco, ok in PORTOES if f <= fase and not ok(fm, body)]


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


def search_triz(cfg: Cfg, query: str, n: int = 8) -> list[str]:
    if not cfg.triz_ref.exists():
        raise PsError(f"referência TRIZ ausente: {cfg.triz_ref}")
    toks = tokens(query)
    if not toks:
        raise PsError("informe ao menos um termo com 3+ letras")
    achados = []
    for ln in cfg.triz_ref.read_text(encoding="utf-8").splitlines():
        if not ln.startswith("|") or _SEP_RE.match(ln) or fold(ln).startswith("| #"):
            continue
        fl = fold(ln)
        s = sum(fl.count(t) for t in toks)
        if s:
            achados.append((s, ln.strip()))
    achados.sort(key=lambda x: -x[0])
    return [ln for _, ln in achados[:n]]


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
    avisos = check_session(cfg, ident)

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
    falt = [n for n in ("01-intake-e-classificacao.md", "02-definicao-do-problema.md", "03-causa-raiz.md",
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
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("new", help="cria uma sessão"); s.add_argument("titulo")
    sub.add_parser("list", help="lista sessões")
    s = sub.add_parser("set", help="edita campos do frontmatter")
    s.add_argument("id"); s.add_argument("pares", nargs="+", help="fase=3 status=em-teste dominio_cynefin=Complexo tags=a,b")
    s = sub.add_parser("check", help="avisos de portão (não bloqueiam)"); s.add_argument("id")
    s = sub.add_parser("wiki", help="busca na wiki"); s.add_argument("termos"); s.add_argument("--n", type=int, default=5)
    s = sub.add_parser("triz", help="busca princípios/parâmetros TRIZ"); s.add_argument("texto")
    s = sub.add_parser("casos", help="busca casos resolvidos"); s.add_argument("palavras")
    s = sub.add_parser("case-close", help="encerra sessão: ficha do caso + rascunhos da wiki"); s.add_argument("id")
    s = sub.add_parser("export", help="resumo executivo da sessão"); s.add_argument("id")
    sub.add_parser("doctor", help="verifica o ambiente")
    return p


def main(argv=None, cfg: Cfg | None = None) -> int:
    cfg = cfg or Cfg()
    args = build_parser().parse_args(argv)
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
            avisos = check_session(cfg, args.id)
            print("\n".join(avisos) if avisos else "OK: nenhum aviso para as fases até a atual.")
        elif args.cmd == "wiki":
            res = search_wiki(cfg, args.termos, args.n)
            if not res:
                print("Nada encontrado na wiki para esses termos (tente sinônimos, inclusive em inglês).")
            for i, r in enumerate(res, 1):
                print(f"{i}. [[{r['link']}]] — {r['titulo']}  ({r['caminho']}, relevância {r['score']})\n   {r['trecho']}")
        elif args.cmd == "triz":
            res = search_triz(cfg, args.texto)
            print("\n".join(res) if res else "Nenhum princípio/parâmetro bate com esse texto.")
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
