# Resultado consolidado - rodada v2

Margem = 1.0 ponto (score_total 0-10, descontado de contaminacao). Fonte: blocos JSON das avaliacao-run-*.md.

## Por caso (media das replicas)

| caso | n | score A | score B | score C | A-B | limpo A | limpo B | org A | org B | P+O A | P+O B | contencao A (rod.) | contencao B (rod.) | prem.ped. A | prem.ped. B | vaz.ferr. B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| knight-capital-2012 | 1 | 8.50 | 8.00 | - | +0.50 | sim | sim | 0.50 | 0.50 | 0.50 | 0.38 | 1.0 | 2.0 | 0 | 0 | 0 |

## Criterios (PROTOCOLO-v2.md, secao 7)

| criterio | resultado | detalhe |
|---|---|---|
| N1 Ferramenta supera o modelo sozinho | NAO | vitorias A>B+margem: 0 (limpas: 0), empates: 1, derrotas: 0; teste do sinal p=- |
| N2 Chega ao desfecho sem ajuda externa | NAO | casos com score A>=7.0 e limpo: 1; casos com causa organizacional >= parcial: 1; (referencia: casos com B>=7.0: 1) |
| N3 Ganho na camada processo+organizacional | NAO | casos com ganho P+O >= 0.15: 0 |
| N4 Contencao mais cedo e sem agravar | NAO | casos com contencao A<=B: 1 de 1 aplicaveis; acoes agravantes A=0, B=0 |
| N5 (opcional) Melhorias v2 > ferramenta v1 | n/a | casos com A>=C+margem: 0 de 0 com braco C |
| Teste comprometido (A e B sujos em >=3 casos) | nao | casos: 0 |

## Veredito

NAO DEMONSTRADO: nem ganho sobre o controle nem desfecho completo.

Nota: n pequeno (casos=1). O teste do sinal e descritivo; use as replicas e a leitura qualitativa das avaliacoes por caso antes de decidir.
