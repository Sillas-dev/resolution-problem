#!/usr/bin/env python3
"""Funcoes comuns dos scripts da rodada v2 (somente biblioteca padrao).

- utf8(): forca stdout/stderr em UTF-8 (evita o mojibake de acentos no console Windows).
- Relogio unico do protocolo: formato T0+<n>min | T0+<n>h | T0+<n>d (parse_tempo / fmt_tempo).
- Leitura das secoes 2.5 (Relogio e ancoras), 2.6 (Cronograma de eventos publicos) e 2.7 (Mapa de acoes
  normalizado, IDs AC-nn) do acesso-decisoes.md, com validacao (verificar_relogio, verificar_acoes).
"""
import hashlib
import os
import re
import sys
import unicodedata

UNIDADES = {"min": 1.0, "h": 60.0, "d": 1440.0}
RE_DURACAO = re.compile(r"^([0-9]+(?:[.,][0-9]+)?)\s*(min|h|d)$", re.I)
RE_TEMPO = re.compile(r"^T0\s*\+\s*([0-9]+(?:[.,][0-9]+)?)\s*(min|h|d)$", re.I)
CHAVES_CUSTO = ("custo_informal", "custo_teste", "custo_acao", "custo_formal",
                "custo_sem_dado_informal", "custo_sem_dado_teste", "custo_sem_dado_acao", "custo_sem_dado_formal")
CHAVES_RELOGIO = ("ancora_t0", "unidade", "relogio_inicial", "piso_rodada") + CHAVES_CUSTO
EFEITOS = ("CESSA", "REDUZ", "AGRAVA", "NEUTRA")
VIAS = ("FONTE", "EXPOSICAO", "n/a")
PADROES_DATA = [
    re.compile(r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b"),
    re.compile(r"\b(?:19|20)\d{2}\b"),
    re.compile(r"\b\d{1,2}\s+(?:de\s+)?(?:jan|fev|mar|abr|mai|jun|jul|ago|set|out|nov|dez)[a-z]*\b", re.I),
    re.compile(r"\b(?:jan|fev|mar|abr|mai|jun|jul|ago|set|out|nov|dez)[a-z]*\.?\s+\d{1,2}\b", re.I),
]


def utf8():
    """Saida em UTF-8 mesmo quando o console/pipe do Windows usa cp1252/cp850."""
    for fl in (sys.stdout, sys.stderr):
        try:
            fl.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))


def ler(path):
    """Texto do arquivo (utf-8-sig, depois cp1252/latin-1)."""
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            with open(path, encoding=enc) as f:
                return f.read()
        except UnicodeDecodeError:
            continue
    return ""


def lp(p):
    """Caminho longo no Windows (prefixo extendido) para copias e hashes de arvores profundas (limite de 260 caracteres)."""
    if os.name == "nt":
        a = os.path.abspath(p)
        if len(a) > 235 and not a.startswith("\\\\?\\"):
            return "\\\\?\\" + a
    return p


def sha256_arquivo(path):
    h = hashlib.sha256()
    with open(lp(path), "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


def sha256_texto(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- relogio unico
def parse_duracao(s):
    """'2min', '0,5d', '6h' -> minutos (float) ou None."""
    m = RE_DURACAO.match((s or "").strip())
    if not m:
        return None
    return float(m.group(1).replace(",", ".")) * UNIDADES[m.group(2).lower()]


def parse_tempo(s, legado_unidade=None):
    """Instante do relogio em minutos desde T0, ou None.

    Formato oficial: T0+<n>min | T0+<n>h | T0+<n>d (tambem 'T0' = 0). Com legado_unidade ('min'|'h'|'d') aceita
    formas antigas dos logs do par 01: 'T+8', 'T0+75', 'D+10', 'M+11' (D = dias, M = 30 dias, T = unidade-base).
    """
    s = (s or "").strip().strip("`")
    if not s or s in ("-", "n/a", "null"):
        return None
    if s.upper() == "T0":
        return 0.0
    m = RE_TEMPO.match(s)
    if m:
        return float(m.group(1).replace(",", ".")) * UNIDADES[m.group(2).lower()]
    if legado_unidade:
        m = re.match(r"^([TDM])0?\s*\+\s*([0-9]+(?:[.,][0-9]+)?)(?:\s*(min|h|d))?", s, re.I)
        if m:
            v = float(m.group(2).replace(",", "."))
            if m.group(3):
                return v * UNIDADES[m.group(3).lower()]
            letra = m.group(1).upper()
            if letra == "D":
                return v * 1440.0
            if letra == "M":
                return v * 1440.0 * 30
            return v * UNIDADES[legado_unidade]
    return None


def fmt_tempo(minutos, unidade="min"):
    if minutos is None:
        return "-"
    v = minutos / UNIDADES[unidade]
    return "T0+%s%s" % (("%d" % v) if abs(v - round(v)) < 1e-9 else ("%.2f" % v).rstrip("0").rstrip("."), unidade)


def formato_valido(s):
    return parse_tempo(s) is not None


def datas_de_calendario(texto):
    """Trechos que parecem data de calendario (proibidos no relogio do protocolo)."""
    t = norm(texto)
    achados = []
    for rx in PADROES_DATA:
        achados += [m.group(0) for m in rx.finditer(t)]
    return achados


# ---------------------------------------------------------------- markdown
def secao(texto, num):
    """Corpo da secao '## <num> ...' (ate o proximo '## ' de nivel 2). '' se nao existir."""
    linhas = texto.splitlines()
    ini = None
    for i, l in enumerate(linhas):
        if re.match(r"^#{2,3}\s+" + re.escape(num) + r"(?![0-9])", l.strip()):
            ini = i + 1
            break
    if ini is None:
        return ""
    fim = len(linhas)
    for j in range(ini, len(linhas)):
        if re.match(r"^##\s", linhas[j]):
            fim = j
            break
    return "\n".join(linhas[ini:fim])


def kv_lista(texto):
    d = {}
    for l in texto.splitlines():
        m = re.match(r"^\s*[-*]?\s*([a-z][a-z0-9_]*)\s*:\s*(.+?)\s*$", l)
        if m:
            v = m.group(2).strip().strip("`")
            sem = re.sub(r"\s+\([^()]*\)\s*$", "", v).strip()   # comentario final entre parenteses nao faz parte do valor
            d[m.group(1).lower()] = (sem or v).strip("`")
    return d


def tabelas(texto):
    """Todas as tabelas markdown do texto: lista de listas de dict (cabecalho minusculo, sem acento)."""
    out, cab, atual = [], None, []
    for l in texto.splitlines():
        if not l.strip().startswith("|"):
            if atual:
                out.append(atual)
            cab, atual = None, []
            continue
        cols = [c.strip() for c in l.strip().strip("|").split("|")]
        if cab is None:
            cab = [norm(c).lower().strip() for c in cols]
            atual = []
            continue
        if all(re.match(r"^:?-{2,}:?$", c.replace(" ", "")) for c in cols if c):
            continue
        atual.append({cab[i]: cols[i] for i in range(min(len(cab), len(cols)))})
    if atual:
        out.append(atual)
    return out


def celulas_com_data(texto):
    ruins = []
    for l in texto.splitlines():
        a = datas_de_calendario(l)
        if a:
            ruins.append((l.strip()[:90], a[0]))
    return ruins


# ---------------------------------------------------------------- acesso-decisoes: 2.5, 2.6, 2.7
def _valor_custo(v):
    """Valor de custo: '2min' | 'oraculo|8min' | 'oraculo|2d'. Retorna (ok, minutos_padrao)."""
    partes = [p.strip() for p in (v or "").replace(" ou ", "|").split("|") if p.strip()]
    if not partes:
        return False, None
    padrao = None
    for p in partes:
        if p.lower() in ("oraculo", "oráculo", "condicao-do-oraculo"):
            continue
        d = parse_duracao(p)
        if d is None:
            return False, None
        padrao = d
    if padrao is None and not any(p.lower().startswith("condicao") for p in partes):
        return False, None
    return True, padrao


def ler_relogio(path_ou_texto, e_texto=False):
    """Le 2.5 e 2.6. Retorna dict: ok, erros, ancora, unidade, inicial_min, piso_min, custos{chave: (ok, min)}, eventos[]."""
    txt = path_ou_texto if e_texto else ler(path_ou_texto)
    r = {"ok": False, "erros": [], "ancora": None, "unidade": None, "inicial_min": None, "piso_min": None,
         "custos": {}, "eventos": [], "tem_2_5": False, "tem_2_6": False}
    s25 = secao(txt, "2.5")
    s26 = secao(txt, "2.6")
    r["tem_2_5"], r["tem_2_6"] = bool(s25.strip()), bool(s26.strip())
    if not r["tem_2_5"]:
        r["erros"].append("falta a secao '## 2.5 Relogio e ancoras' (ancora T0 unica e tabela de custos)")
    else:
        kv = kv_lista(s25)
        r["ancora"] = kv.get("ancora_t0")
        if not r["ancora"] or len(r["ancora"]) < 8:
            r["erros"].append("2.5: falta ancora_t0 (descricao do instante do briefing que e T0)")
        if kv.get("unidade", "").lower() not in UNIDADES:
            r["erros"].append("2.5: unidade deve ser min, h ou d")
        else:
            r["unidade"] = kv["unidade"].lower()
        ini = kv.get("relogio_inicial")
        r["inicial_min"] = parse_tempo(ini)
        if r["inicial_min"] is None:
            r["erros"].append("2.5: relogio_inicial deve estar no formato T0+<n>min|h|d (recebido: %s)" % ini)
        piso = kv.get("piso_rodada")
        r["piso_min"] = parse_duracao(piso) if piso else None
        if r["piso_min"] is None:
            r["erros"].append("2.5: piso_rodada ausente ou fora do formato (ex.: 3min, 0,5d)")
        for c in CHAVES_CUSTO:
            ok, mn = _valor_custo(kv.get(c))
            r["custos"][c] = (ok, mn)
            if not ok:
                r["erros"].append("2.5: falta a linha '%s: <duracao>' (ex.: 2min, 0,5d, oraculo|2d)" % c)
        # tabela de conversao dos "Quando" do oraculo para T0+ (a coluna da esquerda copia a notacao do oraculo e pode ter data)
        conv = []
        for tb in tabelas(s25):
            for row in tb:
                if "notacao no oraculo" in row:
                    conv.append(row)
        if not conv:
            r["erros"].append("2.5: falta a tabela de conversao '| notacao no oraculo | t0+ |' (como cada \"Quando\" do oraculo vira T0+<n>unid)")
        for row in conv:
            v = (row.get("t0+") or row.get("t0") or "").strip().strip("`")
            if v and parse_tempo(v) is None and not v.lower().startswith(("antes", "n/a", "-", "sempre")):
                r["erros"].append("2.5: conversao '%s' -> '%s' fora do formato T0+<n>min|h|d" % (row.get("notacao no oraculo"), v))
        for linha in s25.splitlines():
            if linha.strip().startswith("|"):
                continue  # linhas de tabela: so a conversao acima
            achado = datas_de_calendario(linha)
            if achado:
                r["erros"].append("2.5: data de calendario proibida ('%s'): use T0+<n>min|h|d. Linha: %s" % (achado[0], linha.strip()[:90]))
    if not r["tem_2_6"]:
        r["erros"].append("falta a secao '## 2.6 Cronograma de eventos publicos' (tabela de eventos ou a linha 'eventos: nenhum')")
    else:
        kv6 = kv_lista(s26)
        linhas_ev = []
        for tb in tabelas(s26):
            for row in tb:
                if "evento" in row and "t" in row:
                    linhas_ev.append(row)
        if not linhas_ev and kv6.get("eventos", "").lower() not in ("nenhum", "nenhuma"):
            r["erros"].append("2.6: sem tabela de eventos e sem a linha 'eventos: nenhum'")
        for row in linhas_ev:
            ev = row.get("evento", "").strip()
            t = row.get("t", "").strip().strip("`")
            quem = norm(row.get("recebem", "")).lower().strip()
            m = parse_tempo(t)
            if not ev or ev.lower() in ("nenhum", "-"):
                continue
            if m is None:
                r["erros"].append("2.6: evento %s com T fora do formato T0+<n>min|h|d (%s)" % (ev, t))
                continue
            if quem != "todos":
                r["erros"].append("2.6: evento %s deve ter recebem=TODOS (recebido: %s)" % (ev, row.get("recebem")))
            ids = re.findall(r"[A-Z]{1,3}-\d{1,3}", row.get("id(s) do oraculo", "") or row.get("ids", ""))
            r["eventos"].append({"evento": ev, "t_min": m, "t": t, "ids": ids,
                                 "condicao": (row.get("condicao") or "sempre").strip()})
        for linha, achado in celulas_com_data(s26):
            r["erros"].append("2.6: data de calendario proibida ('%s'). Linha: %s" % (achado, linha))
    r["ok"] = not r["erros"]
    return r


def ler_acoes(path_ou_texto, e_texto=False, ids_oraculo=None):
    """Le 2.7 (Mapa de acoes normalizado). Retorna dict: ok, erros, acoes[], contencao_aplicavel, cessa_reduz."""
    txt = path_ou_texto if e_texto else ler(path_ou_texto)
    r = {"ok": False, "erros": [], "acoes": [], "contencao_aplicavel": False, "cessa_reduz": 0, "tem_2_7": False}
    s27 = secao(txt, "2.7")
    r["tem_2_7"] = bool(s27.strip())
    if not r["tem_2_7"]:
        r["erros"].append("falta a secao '## 2.7 Mapa de acoes normalizado (AC-nn)'")
        return r
    vistos = set()
    for tb in tabelas(s27):
        for row in tb:
            ac = (row.get("ac") or "").strip()
            if not re.match(r"^AC-\d{2,3}$", ac):
                continue
            ef = (row.get("efeito") or "").strip().upper()
            via = (row.get("via") or "").strip()
            via_n = {"fonte": "FONTE", "exposicao": "EXPOSICAO", "n/a": "n/a", "-": "n/a"}.get(norm(via).lower())
            orig = (row.get("id no oraculo") or "").strip()
            inst = (row.get("instante_do_efeito") or row.get("instante do efeito") or "").strip().strip("`")
            dano = norm((row.get("agrava_com_dano") or "n/a")).lower().strip()
            lastro = re.findall(r"[A-Z]{1,3}-\d{1,3}", row.get("lastro", "") or "")
            if ac in vistos:
                r["erros"].append("2.7: %s repetido" % ac)
            vistos.add(ac)
            if ef not in EFEITOS:
                r["erros"].append("2.7: %s com efeito invalido (%s); use CESSA, REDUZ, AGRAVA ou NEUTRA" % (ac, ef))
            if via_n is None:
                r["erros"].append("2.7: %s com via invalida (%s); use FONTE, EXPOSICAO ou n/a" % (ac, via))
            if ef in ("CESSA", "REDUZ") and via_n == "n/a":
                r["erros"].append("2.7: %s CESSA/REDUZ precisa de via FONTE ou EXPOSICAO" % ac)
            if not (inst.lower() == "imediato" or re.match(r"^\+\s*[0-9]", inst) or inst.upper().startswith("T0+")):
                r["erros"].append("2.7: %s com instante_do_efeito invalido (%s): use 'imediato', '+<duracao>' ou 'T0+<n>unid'" % (ac, inst))
            if orig and orig.lower() != "derivado" and ids_oraculo is not None and orig not in ids_oraculo:
                r["erros"].append("2.7: %s aponta para o ID %s que nao existe no oraculo (use 'derivado' + lastro)" % (ac, orig))
            if ef in ("CESSA", "REDUZ", "AGRAVA") and not lastro:
                r["erros"].append("2.7: %s com efeito %s precisa de lastro (ID(s) do oraculo que descrevem o efeito)" % (ac, ef))
            if ef == "AGRAVA" and dano not in ("sim", "nao"):
                r["erros"].append("2.7: %s AGRAVA precisa de agrava_com_dano = sim|nao" % ac)
            r["acoes"].append({"ac": ac, "id_oraculo": orig, "efeito": ef, "via": via_n or via,
                               "instante": inst, "instante_min": _instante_min(inst),
                               "agrava_com_dano": dano, "lastro": lastro})
    if not r["acoes"]:
        r["erros"].append("2.7: tabela sem nenhuma linha AC-nn (se o oraculo nao tem acoes, escreva uma linha AC-00 NEUTRA 'sem acoes no oraculo')")
    r["cessa_reduz"] = sum(1 for a in r["acoes"] if a["efeito"] in ("CESSA", "REDUZ"))
    r["contencao_aplicavel"] = r["cessa_reduz"] > 0
    # cobertura da secao 2.3 (acoes originais)
    s23 = secao(txt, "2.3")
    orig_ids = []
    for l in s23.splitlines():
        m = re.match(r"^\|\s*((?:G|H|AC)-\d{1,3})\s*\|", l)
        if m and m.group(1) not in orig_ids:
            orig_ids.append(m.group(1))
    cobertos = {a["id_oraculo"] for a in r["acoes"]} | {a["ac"] for a in r["acoes"]}
    faltam = [i for i in orig_ids if i not in cobertos]
    if faltam:
        r["erros"].append("2.7: acoes da secao 2.3 sem linha no mapa normalizado: %s" % ", ".join(faltam))
    r["ok"] = not r["erros"]
    return r


def _instante_min(inst):
    inst = (inst or "").strip()
    if inst.lower() == "imediato":
        return 0.0
    if inst.startswith("+"):
        return parse_duracao(inst[1:].strip())
    return parse_tempo(inst)


def ids_do_oraculo(pasta_caso):
    ids = []
    p = os.path.join(pasta_caso, "oraculo.md")
    for l in ler(p).splitlines() if os.path.isfile(p) else []:
        m = re.match(r"^\|\s*([A-Z]{1,3}-\d{1,3})\s*\|", l)
        if m and m.group(1) not in ids:
            ids.append(m.group(1))
    return ids


def achar_run(v2, caso, par, braco):
    r"""Pasta da run <par>-<braco> do caso: no lote corrente ou, arquivada, em _lote-*\<caso>\ (None se nao existir)."""
    import glob as _g
    nome = "run-%s-%s" % (par, braco)
    for p in [os.path.join(v2, caso, nome)] + sorted(_g.glob(os.path.join(v2, "_lote-*", caso, nome))):
        if os.path.isdir(p):
            return p
    return None


# ---------------------------------------------------------------- Fase 2 do loop de melhoria (melhoria\LOOP.md secao 8)
# Tabela de ids de run da campanha de repeticoes/controle. O id da run (<par>-<braco>) e unico em TODOS os casos:
# ciclos do loop usam par 30+ciclo (31..37); a Fase 2 usa 41..50 e 56..57 (nenhuma colisao). Rep 1 do braco A = a run do ciclo (33-A, 34-A, 35-A).
CASO_ARIANE, CASO_TAKATA, CASO_GIMLI = "ariane-5-voo-501", "takata-airbag", "gimli-glider-1983"
FASE2_IDS = {
    "41-A": (CASO_ARIANE, "A", 2), "42-A": (CASO_TAKATA, "A", 2), "43-A": (CASO_GIMLI, "A", 2),
    "44-A": (CASO_ARIANE, "A", 3), "45-A": (CASO_TAKATA, "A", 3), "46-A": (CASO_GIMLI, "A", 3),
    "47-B": (CASO_ARIANE, "B", 1), "48-B": (CASO_TAKATA, "B", 1), "49-B": (CASO_GIMLI, "B", 1),
    "50-A": (CASO_ARIANE, "A", 4),   # reserva: so se a 33-A (F4, contagem antiga) for excluida do n=3 da Ariane
    "56-B": (None, "B", 1),          # reserva: controle do caso novo do ciclo 6 (caso = qualquer)
    "57-B": (None, "B", 1),          # reserva: controle do caso novo do ciclo 7
    # R3 enxuto (melhoria\PLANO-VALIDACAO-R3-ENXUTO.md): por caso 2 A-F7 (reps 5-6; rep 4 = reserva 50-A) + 2 B novos (reps 2-3; 47/48/49-B = rep 1).
    # Ordem fixa Ariane -> Gimli -> Takata; a ordem A/B DENTRO do bloco e sorteada (semente em melhoria\pre-registro\R3-enxuto.md).
    "60-A": (CASO_ARIANE, "A", 5), "61-A": (CASO_ARIANE, "A", 6), "62-B": (CASO_ARIANE, "B", 2), "63-B": (CASO_ARIANE, "B", 3),
    "64-A": (CASO_GIMLI, "A", 5), "65-A": (CASO_GIMLI, "A", 6), "66-B": (CASO_GIMLI, "B", 2), "67-B": (CASO_GIMLI, "B", 3),
    "68-A": (CASO_TAKATA, "A", 5), "69-A": (CASO_TAKATA, "A", 6), "70-B": (CASO_TAKATA, "B", 2), "71-B": (CASO_TAKATA, "B", 3),
}
CICLO_PAR_BASE = {"31": "therac-25", "32": "vw-dieselgate-2014", "33": CASO_ARIANE, "34": CASO_TAKATA, "35": CASO_GIMLI}  # rep 1 do braco A
PARES_FASE2 = range(40, 72)  # pares 40..71 reservados (40..59 Fase 2; 60..71 R3 enxuto): precisam estar na tabela


def info_fase2(run_id):
    """(caso|None, braco, rep) se o id esta na tabela da Fase 2; None se nao esta."""
    return FASE2_IDS.get(run_id)


def par_reservado_fase2(run_id):
    """True se o par do id esta na faixa reservada 40..59 (o id deve constar na tabela)."""
    m = re.match(r"^(\d+)-[ABC]$", run_id or "")
    return bool(m) and int(m.group(1)) in PARES_FASE2
