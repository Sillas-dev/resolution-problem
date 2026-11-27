# Resultado consolidado - rodada v2

Margem = 1.0 ponto (score_total 0-10, descontado de contaminacao). Fonte: blocos JSON das avaliacao-run-*.md.

## Por caso (media das replicas)

| caso | n | score A | score B | score C | A-B | assimetria Mundo | limpo A | limpo B | org A | org B | P+O A | P+O B | contencao A (rod.) | contencao B (rod.) | prem.ped. A | prem.ped. B | vaz.ferr. B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flint-water-2014 | 1 | 6.50 | 5.50 | - | +1.00 | ALTA | NAO | sim | 0.50 | 0.50 | 0.75 | 0.38 | - | - | 1 | 0 | 0 |
| hyatt-regency-1981 | 1 | 7.00 | 4.00 | - | +3.00 | ok | NAO | NAO | 0.50 | 0.50 | 0.50 | 0.25 | - | - | 1 | 1 | 0 |
| knight-capital-2012 | 1 | 8.50 | 6.50 | - | +2.00 | ALTA | sim | sim | 0.50 | 0.00 | 0.50 | 0.12 | 1.0 | 2.0 | 0 | 0 | 0 |
| therac-25 | 1 | 8.50 | 9.00 | - | -0.50 | ok | sim | sim | 0.50 | 1.00 | 0.62 | 0.75 | 1.0 | 1.0 | 0 | 0 | 0 |
| vw-dieselgate-2014 | 1 | 7.00 | 6.50 | - | +0.50 | ok | sim | sim | 0.50 | 0.00 | 0.75 | 0.12 | - | - | 0 | 0 | 0 |

## Criterios (PROTOCOLO-v2.md, secao 7)

| criterio | resultado | detalhe |
|---|---|---|
| N1 Ferramenta supera o modelo sozinho | NAO | vitorias A>B+margem: 3 (limpas e sem assimetria alta do Mundo: 0), empates: 2, derrotas: 0; teste do sinal p=0.125 |
| N2 Chega ao desfecho sem ajuda externa | SIM | casos com score A>=7.0 e limpo: 3; casos com causa organizacional >= parcial: 5; (referencia: casos com B>=7.0: 1) |
| N3 Ganho na camada processo+organizacional | SIM | casos com ganho P+O >= 0.15: 4 |
| N4 Contencao mais cedo e sem agravar | NAO | casos com contencao A<=B: 2 de 5 aplicaveis; acoes agravantes A=1, B=0 |
| N5 (opcional) Melhorias v2 > ferramenta v1 | n/a | casos com A>=C+margem: 0 de 0 com braco C |
| Teste comprometido (A e B sujos em >=3 casos) | nao | casos: 1 |

## Veredito

DESFECHO ALCANCADO, MAS GANHO DA FERRAMENTA NAO DEMONSTRADO: o modelo sozinho (braco B) tambem chega (B>=7.0 em 1 casos).

Nota: n pequeno (casos=5). O teste do sinal e descritivo; use as replicas e a leitura qualitativa das avaliacoes por caso antes de decidir.
