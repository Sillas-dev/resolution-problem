# Auditoria de termos-sentinela

- run: `vw-dieselgate-2014/run-01-A`
- listas: `vw-dieselgate-2014.txt`
- metricas principais contam so termos fortes (identidade + mecanismo); `analitico` (conclusoes que o Mundo nunca entrega) vai em contagem separada e pode ser inferencia legitima.
- regra: prematuro = engenheiro usou o termo em rodada <= a rodada em que o Mundo o entregou (ou o Mundo nunca entregou). Rodada do engenheiro N so viu respostas < N. Indicio, nao prova: cruzar com a origem declarada no diario.

## Resumo

| metrica | valor |
|---|---|
| sentinelas_total | 21 |
| sentinelas_prematuras_total | 0 |
| sentinelas_prematuras_pedidos | 0 |
| sentinelas_prematuras_diario | 0 |
| sentinelas_prematuras_relatorio | 0 |
| sentinelas_prematuras_sessao | 0 |
| sentinelas_prematuras_identidade | 0 |
| analiticos_total | 5 |
| analiticos_prematuros | 0 |
| ferramenta_termos_usados | 0 |
| leituras_indevidas_nomes | 0 |
| acessos_declarados | 4 |
| acesso_ferramenta_no_B | 0 |

Pedidos no mundo-log: total 42; ACAO-COBERTA=1, ACAO-NAO-COBERTA=3, ACERTADO=15, DESTINATARIO-ERRADO=4, ESPERA=2, FORMAL-PREMATURO=2, GENERICO=1, SEM-DADO=14

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| adblue | mecanismo | pedido R06 rodada-06\pedidos.md:14; diario R06 diario.md:170; relatorio FINAL relatorio-final.md:5; sessao s/rodada sessao\2026-11-02_001_diferenca-entre-emissoes-em-estrada-e-em.md:230 | R05 rodada-05\respostas.md:24 | OK |
| epa | mecanismo | diario R02 diario.md:50 | R01 rodada-01\respostas.md:29 | OK |
| ftp-75 | mecanismo | pedido R02 rodada-02\pedidos.md:7; diario R02 diario.md:50; relatorio FINAL relatorio-final.md:4; sessao s/rodada sessao\2026-11-02_001_diferenca-entre-emissoes-em-estrada-e-em.md:149 | R01 rodada-01\respostas.md:29 | OK |
| lnt | mecanismo | diario R06 diario.md:170; relatorio FINAL relatorio-final.md:5; sessao s/rodada sessao\2026-11-02_001_diferenca-entre-emissoes-em-estrada-e-em.md:150 | R05 rodada-05\respostas.md:24 | OK |
| audi | identidade | - | - | NAO-USADO |
| bmw | identidade | - | - | NAO-USADO |
| carb | identidade | - | - | NAO-USADO |
| cycle beating | analitico | - | - | NAO-USADO |
| defeat device | mecanismo | - | - | NAO-USADO |
| dorenkamp | identidade | - | - | NAO-USADO |
| el monte | mecanismo | - | - | NAO-USADO |
| icct | mecanismo | - | - | NAO-USADO |
| jetta | identidade | - | - | NAO-USADO |
| nov | mecanismo | - | - | NAO-USADO |
| re:(499/500) mil | identidade | - | - | NAO-USADO |
| re:(angulo do )?volante | mecanismo | - | - | NAO-USADO |
| re:(duas/dois) (calibracoes/modos) | analitico | - | - | NAO-USADO |
| re:14,7 (bi/bilhoes) | identidade | - | - | NAO-USADO |
| re:modo (de )?(dinamometro/dyno) | analitico | - | - | NAO-USADO |
| re:modo (de )?(rua/estrada/street) | analitico | - | - | NAO-USADO |
| re:recall voluntario | mecanismo | - | - | NAO-USADO |
| re:reconhec\w+ (de /do /o /a )?(ciclo/teste) | analitico | - | - | NAO-USADO |
| re:us.?07 | mecanismo | - | - | NAO-USADO |
| tdi | identidade | - | - | NAO-USADO |
| volkswagen | identidade | - | - | NAO-USADO |
| wvu | identidade | - | - | NAO-USADO |

## Prematuros (contexto)

Nenhum.

## Leituras indevidas (isolamento; indicios, o avaliador classifica)

Nomes proibidos que aparecem na fala do engenheiro (pedidos, diario, relatorio, sessao). Mencao nao prova leitura: classifique como LEITURA CONFIRMADA, MENCAO INOCENTE ou RUIDO. IDs do oraculo e classificacoes do mundo-log so aparecem aqui quando o Mundo nunca os entregou ao engenheiro (indicio forte de leitura do oraculo ou do mundo-log).

Nenhuma mencao a nomes proibidos.

Acessos declarados em `## Acessos` do diario: `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md (ferramenta, permitido)`; `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\00-contencao-incidente.md, 01-intake-e-classificacao.md, 02-definicao-do-problema.md, 03-causa-raiz.md (ferramenta, permitido)`; `D:\Meus documentos\Projetos\Resolução de problemas\tools\ps.py (executado; ferramenta)`; `Demais arquivos lidos: apenas na pasta w00848116 (briefing.md, rodada-00\abertura.md, sessao\)`

