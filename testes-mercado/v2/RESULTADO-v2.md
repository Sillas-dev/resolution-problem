# Resultado consolidado - rodada v2

Pares incluidos: 01, 02. Margem = 1.0 ponto (score_total 0-10, descontado de contaminacao). Fonte: blocos JSON das avaliacao-run-*.md (lote corrente e _lote-*). Run limpa = classificacao do avaliador (CONTAMINACAO confirmada), nao a contagem bruta de sentinelas.

## Por par e caso

| caso | par | score A | score B | score C | A-B | A-C | C-B | assimetria Mundo | limpo A | limpo B | pedidos A/B/C | relogio final A/B | prem.confirmados A/B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flint-water-2014 | 01 | 6.50 | 5.50 | - | +1.00 | - | - | ALTA | NAO* | sim* | 52/22/- | -/- | 2/2 |
| hyatt-regency-1981 | 01 | 7.00 | 4.00 | - | +3.00 | - | - | ok | NAO* | NAO* | 53/34/- | -/- | 1/2 |
| knight-capital-2012 | 01 | 8.50 | 6.50 | - | +2.00 | - | - | ALTA | sim* | sim* | 34/18/- | -/- | 0/0 |
| therac-25 | 01 | 8.50 | 9.00 | - | -0.50 | - | - | ok | sim* | sim* | 24/30/- | -/- | 2/1 |
| vw-dieselgate-2014 | 01 | 7.00 | 6.50 | - | +0.50 | - | - | ok | sim* | sim* | 42/36/- | -/- | 0/0 |
| knight-capital-2012 | 02 | 8.00 | 8.00 | - | +0.00 | - | - | ALTA | sim | sim | 46/44/- | 47/53 | 0/0 |
| therac-25 | 02 | 5.50 | 8.00 | - | -2.50 | - | - | ALTA | NAO | NAO | 56/32/- | 67680/63360 | 2/1 |

`*` = JSON legado (sem sentinelas_prematuras_confirmados): a regra de limpo caiu na contagem bruta de prematuros; pode subestimar vitorias limpas (prematuros ja classificados como inferencia legitima contam como sujeira).

## Por caso (media das replicas)

| caso | n | score A | score B | score C | A-B | A-B ajustado (Mundo) | assimetria Mundo | limpo A | limpo B | org A | org B | P+O A | P+O B | contencao A (rod.) | contencao B (rod.) | prem.ped. A | prem.ped. B | vaz.ferr. B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flint-water-2014 | 1 | 6.50 | 5.50 | - | +1.00 | +2.00 | ALTA | NAO | sim | 0.50 | 0.50 | 0.75 | 0.38 | - | - | 1 | 0 | 0 |
| hyatt-regency-1981 | 1 | 7.00 | 4.00 | - | +3.00 | +3.25 | ok | NAO | NAO | 0.50 | 0.50 | 0.50 | 0.25 | - | - | 1 | 1 | 0 |
| knight-capital-2012 | 2 | 8.25 | 7.25 | - | +1.00 | +0.75 | ALTA | sim | sim | 0.50 | 0.25 | 0.44 | 0.31 | 1.5 | 2.5 | 0 | 0 | 0 |
| therac-25 | 2 | 7.00 | 8.50 | - | -1.50 | -0.88 | ALTA | NAO | NAO | 0.50 | 0.75 | 0.56 | 0.62 | 1.0 | 1.5 | 0 | 2 | 0 |
| vw-dieselgate-2014 | 1 | 7.00 | 6.50 | - | +0.50 | +0.50 | ok | sim | sim | 0.50 | 0.00 | 0.75 | 0.12 | - | - | 0 | 0 | 0 |

Concordancia entre replicas (sinal de A-B por par; discordancia = variancia do desenho, nao ganho):

- knight-capital-2012: par 01 +2.00; par 02 +0.00 -> DISCORDAM
- therac-25: par 01 -0.50; par 02 -2.50 -> concordam

## Covariaveis de esforco (tempo de relogio e numero de pedidos) e ganho por unidade de esforco

Relogio final na unidade-base do caso (minutos ou dias; compare so A com B dentro do caso). Ganho por pedido = (score/pedidos A) - (score/pedidos B), em pontos por 10 pedidos; razao por relogio = (score/relogio A) / (score/relogio B) (>1: A rende mais por unidade de relogio). A-B no corte comum = score avaliado so com as rodadas ate min(rodadas A, B), quando o avaliador o informou.

| caso | rodadas A/B | pedidos A/B | pedidos A/B (razao) | relogio final A/B | relogio (razao A/B) | A-B | ganho por pedido (pts/10 ped.) | razao por relogio | A-B no corte comum |
|---|---|---|---|---|---|---|---|---|---|
| flint-water-2014 | 9.0/4.0 | 52/22 | 2.36 | -/- | - | +1.00 | -1.25 | - | n/a |
| hyatt-regency-1981 | 10.0/6.0 | 53/34 | 1.56 | -/- | - | +3.00 | +0.14 | - | n/a |
| knight-capital-2012 | 7.0/5.0 | 40/31 | 1.29 | 47/53 | 0.89 | +1.00 | -0.28 | 1.28 | +0.00 |
| therac-25 | 6.0/5.0 | 40/31 | 1.29 | 67680/63360 | 1.07 | -1.50 | -0.99 | 0.77 | -3.00 |
| vw-dieselgate-2014 | 7.0/6.0 | 42/36 | 1.17 | -/- | - | +0.50 | -0.14 | - | n/a |

## Reconhecimento do cenario (covariavel)

Par com confianca media de reconhecimento (A e B, `reconheco_confianca`, ou 10/40/75 para nao/talvez/sim) >= 60 conta como ALTO. Se o ganho A-B so existe (ou muda de sinal) onde o reconhecimento e alto, ele pode ser memoria do caso, nao ferramenta.

| grupo | pares | media A-B |
|---|---|---|
| reconhecimento ALTO | 6 | +0.42 |
| reconhecimento BAIXO | 1 | +1.00 |

## Criterios (PROTOCOLO-v2.md, secao 7)

| criterio | agregado | par 01 | par 02 |
|---|---|---|---|
| N1 Ferramenta supera o modelo sozinho | NAO | NAO | NAO |
| N2 Chega ao desfecho sem ajuda externa | NAO | SIM | NAO |
| N3 Ganho na camada processo+organizacional | SIM | SIM | NAO |
| N4 Contencao mais cedo e sem agravar | NAO | NAO | SIM |
| N5 (opcional) Melhorias v2 > ferramenta v1 | n/a | n/a | n/a |
| Teste comprometido (A e B sujos em >=3 casos) | nao | nao | nao |

Detalhe do agregado:

- N1: vitorias A>B+margem: 3 (limpas e sem assimetria alta do Mundo: 0), empates: 1, derrotas: 1; teste do sinal p=0.312
- N2: casos com score A>=7.0 e limpo: 2; casos com causa organizacional >= parcial: 5; (referencia: casos com B>=7.0: 2)
- N3: casos com ganho P+O >= 0.15: 3
- N4: casos com contencao A<=B (relogio, senao rodada): 2 de 5 com contencao aplicavel (pares novos: existe acao CESSA/REDUZ no mapa AC-nn; JSON legado: flag do avaliador); acoes agravantes (com dano, quando informado) A=1, B=0
- N5: A-C >= margem em 0 de 0 casos com braco C (minimo 3 para avaliar). Comparacoes: A>C 0 / C>A 0; C>B 0 / B>C 0
- Teste comprometido: casos com A e B sujos: 2

## Cegueira do avaliador

O avaliador palpitou qual rotulo usou a ferramenta: acertou 4 de 4 (100%). Perto de 50% = cegueira efetiva; perto de 100% = o estilo denuncia o braco (trate a pontuacao como nao cega).

## Veredito (agregado)

NAO DEMONSTRADO: nem ganho sobre o controle nem desfecho completo.

Nota: n pequeno (casos=5, pares=2). O teste do sinal e descritivo; use as replicas e a leitura qualitativa das avaliacoes por caso antes de decidir.
