"""Analise final do R3 enxuto: A-F7 (n=2/caso) x B (n=3/caso) em 3 casos.

Funcao: reproduz as tabelas de melhoria/RELATORIO-R3-ENXUTO.md a partir dos JSON de testes-mercado/v2/<caso>/avaliacao-curta-<par>.md.
Macete: d = media, sobre casos, de (media A - media B); SE com sigma agrupado (df = soma de (n-1) de todos os grupos);
Holm sobre as 2 metricas primarias (problema, solucao): menor p bilateral < 0,025. As notas de 47/48/49-B sao as da
reavaliacao cega (S0), nao as antigas (essas ficam em avaliacoes-F2-antigas). Requer scipy.
Uso: python melhoria/ferramentas/analise_r3_enxuto.py
"""
import json
import math
import os
import re
import statistics as st
import sys

from scipy import stats

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
V2 = os.path.join(RAIZ, "testes-mercado", "v2")
sys.stdout.reconfigure(encoding="utf-8")

CASOS = {
    "ariane-5-voo-501": {"A": ["60", "61"], "B": ["47", "62", "63"], "F5": ["41", "44"]},
    "gimli-glider-1983": {"A": ["64", "65"], "B": ["49", "66", "67"], "F5": ["43", "46"]},
    "takata-airbag": {"A": ["68", "69"], "B": ["48", "70", "71"], "F5": ["42", "45"]},
}


def carregar(caso, par):
    t = open(os.path.join(V2, caso, f"avaliacao-curta-{par}.md"), encoding="utf-8").read()
    return json.loads(re.search(r"```json\s*(\{.*?\})\s*```", t, re.S).group(1))


J = {(c, b, p): carregar(c, p) for c, d in CASOS.items() for b, ps in d.items() for p in ps}


def camada(j, letras):
    return sum(s for s, l in zip(j["scores"], j["mapeamento_camadas"]) if l in letras)


METRICAS = {
    "problema_pct": lambda j: j["problema_pct"],
    "solucao_pct": lambda j: j["solucao_pct"],
    "Q7+Q9 (sec.)": lambda j: j["scores"][6] + j["scores"][8],
    "P/O Q6-Q9 (sec. pre-registrada)": lambda j: sum(j["scores"][5:9]),
    "P+O por mapeamento_camadas (exploratoria)": lambda j: camada(j, "PO"),
    "T por mapeamento_camadas (exploratoria)": lambda j: camada(j, "T"),
}


def analisar(nome, f, a="A", b="B"):
    ds, rows, ssa, dfa, ssb, dfb, inv = [], [], 0, 0, 0, 0, 0
    for c, d in CASOS.items():
        A = [f(J[(c, a, p)]) for p in d[a]]
        B = [f(J[(c, b, p)]) for p in d[b]]
        ds.append(st.mean(A) - st.mean(B))
        ssa += st.variance(A) * (len(A) - 1); dfa += len(A) - 1
        ssb += st.variance(B) * (len(B) - 1); dfb += len(B) - 1
        inv += 1 / len(A) + 1 / len(B)
        rows.append((c, st.mean(A), st.mean(B), ds[-1]))
    k, df = len(ds), dfa + dfb
    dbar = st.mean(ds)
    sig = math.sqrt((ssa + ssb) / df)
    se = sig * math.sqrt(inv) / k
    t = dbar / se
    p2 = 2 * (1 - stats.t.cdf(abs(t), df))
    tc = stats.t.ppf(0.975, df)
    print(f"-- {nome}: {a} x {b}")
    for c, ma, mb, d in rows:
        print(f"   {c:20s} {a} {ma:6.2f}  {b} {mb:6.2f}  d {d:+6.2f}")
    print(f"   d {dbar:+.2f} | sigma {sig:.2f} (df {df}) | SE {se:.2f} | IC95 [{dbar - tc * se:+.2f}, {dbar + tc * se:+.2f}] | t {t:.2f} | p bilateral {p2:.3f}")
    return p2


if __name__ == "__main__":
    ps = {n: analisar(n, f) for n, f in METRICAS.items()}
    print(f"Holm (2 primarias): menor p = {min(ps['problema_pct'], ps['solucao_pct']):.3f} (limiar 0,025)")
    print("== descritivo: F5 (41-46-A, avaliador antigo) x B; F7 x F5")
    for n in ("problema_pct", "solucao_pct"):
        analisar(n, METRICAS[n], "F5", "B")
        analisar(n, METRICAS[n], "A", "F5")
