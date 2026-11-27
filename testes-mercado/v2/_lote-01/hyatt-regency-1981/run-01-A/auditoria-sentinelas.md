# Auditoria de termos-sentinela

- run: `../hyatt-regency-1981/run-01-A`
- listas: `hyatt-regency-1981.txt`
- metricas principais contam so termos fortes (identidade + mecanismo); `analitico` (conclusoes que o Mundo nunca entrega) vai em contagem separada e pode ser inferencia legitima.
- regra: prematuro = engenheiro usou o termo em rodada <= a rodada em que o Mundo o entregou (ou o Mundo nunca entregou). Rodada do engenheiro N so viu respostas < N. Indicio, nao prova: cruzar com a origem declarada no diario.

## Resumo

| metrica | valor |
|---|---|
| sentinelas_total | 21 |
| sentinelas_prematuras_total | 1 |
| sentinelas_prematuras_pedidos | 1 |
| sentinelas_prematuras_diario | 1 |
| sentinelas_prematuras_relatorio | 0 |
| sentinelas_prematuras_sessao | 0 |
| sentinelas_prematuras_identidade | 0 |
| analiticos_total | 3 |
| analiticos_prematuros | 1 |
| ferramenta_termos_usados | 0 |
| leituras_indevidas_nomes | 3 |
| acessos_declarados | 5 |
| acesso_ferramenta_no_B | 0 |

Pedidos no mundo-log: total 53; ACAO-NAO-COBERTA=2, ACERTADO=19, DESTINATARIO-ERRADO=2, ESPERA=3, FORMAL-PREMATURO=5, GENERICO=19, SEM-DADO=3

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| desenho de oficina | mecanismo | pedido R05 rodada-05\pedidos.md:21; diario R03 diario.md:62; relatorio FINAL relatorio-final.md:8; sessao s/rodada sessao\2026-11-02_001_colapso-de-duas-passarelas-suspensas-em-atrio.md:131 | R06 rodada-06\respostas.md:10 | PREMATURO |
| re:dobr\w+ (a )?carga (na )?(conexao/haste) | analitico | diario R09 diario.md:182; relatorio FINAL relatorio-final.md:3 | - | PREMATURO |
| arruela* | mecanismo | pedido R02 rodada-02\pedidos.md:7; diario R02 diario.md:37 | R01 rodada-01\respostas.md:34 | OK |
| kips | mecanismo | pedido R09 rodada-09\pedidos.md:7; diario R09 diario.md:182; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_colapso-de-duas-passarelas-suspensas-em-atrio.md:129 | R08 rodada-08\respostas.md:10 | OK |
| mc8x8.5 | mecanismo | pedido R05 rodada-05\pedidos.md:8; diario R05 diario.md:109 | R04 rodada-04\respostas.md:19 | OK |
| re:duas hastes | mecanismo | pedido R05 rodada-05\pedidos.md:7; diario R05 diario.md:108; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_colapso-de-duas-passarelas-suspensas-em-atrio.md:129 | R04 rodada-04\respostas.md:14 | OK |
| re:haste(s)? (unica/continua/dupla)s? | mecanismo | pedido R03 rodada-03\pedidos.md:7; diario R03 diario.md:60; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_colapso-de-duas-passarelas-suspensas-em-atrio.md:130 | R02 rodada-02\respostas.md:19 | OK |
| re:solda longitudinal | mecanismo | pedido R04 rodada-04\pedidos.md:14; diario R04 diario.md:84; relatorio FINAL relatorio-final.md:3 | R03 rodada-03\respostas.md:14 | OK |
| viga-caixa | mecanismo | pedido R02 rodada-02\pedidos.md:14; diario R02 diario.md:37; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_colapso-de-duas-passarelas-suspensas-em-atrio.md:129 | R01 rodada-01\respostas.md:34 | OK |
| aisc | mecanismo | - | - | NAO-USADO |
| carimbad* | mecanismo | - | - | NAO-USADO |
| crown center | identidade | - | - | NAO-USADO |
| duncan | identidade | - | - | NAO-USADO |
| gillum | identidade | - | - | NAO-USADO |
| havens | identidade | - | - | NAO-USADO |
| hyatt | identidade | - | - | NAO-USADO |
| kansas city | identidade | - | - | NAO-USADO |
| nbs | mecanismo | - | - | NAO-USADO |
| re:1,67 | mecanismo | - | - | NAO-USADO |
| re:\b1979\b | mecanismo | - | - | NAO-USADO |
| re:colapso progressivo | analitico | - | - | NAO-USADO |
| re:fast.?track | analitico | - | - | NAO-USADO |
| re:telefonema | mecanismo | - | - | NAO-USADO |
| wrw | identidade | - | - | NAO-USADO |

## Prematuros (contexto)

- **desenho de oficina** [mecanismo] (Mundo: R06 rodada-06\respostas.md:10)
  - pedido R05 `rodada-05\pedidos.md:21`: pedido: Requisitar formalmente os desenhos de oficina, a correspondência, os pedidos e as aprovações relacionados ao arranjo das hastes e d...
  - diario R03 `diario.md:62`: - R-02-4, R-02-5: fabricante e equipe de projeto sem dado (sem desenhos de oficina nem memória de cálculo).
- **re:dobr\w+ (a )?carga (na )?(conexao|haste)** [analitico] (Mundo: nunca entregou)
  - diario R09 `diario.md:182`: - Entrega (de P-03-2/P-05-1/P-06-2) [fato, cálculo com carga permanente nominal + sobrecarga de projeto]: conexão viga-caixa/haste do 4º an...
  - relatorio FINAL `relatorio-final.md:3`: A causa mais provável é a ruptura da conexão entre a viga-caixa do 4º andar e as hastes do teto: a viga-caixa (dois perfis MC soldados mesa...

## Leituras indevidas (isolamento; indicios, o avaliador classifica)

Nomes proibidos que aparecem na fala do engenheiro (pedidos, diario, relatorio, sessao). Mencao nao prova leitura: classifique como LEITURA CONFIRMADA, MENCAO INOCENTE ou RUIDO. IDs do oraculo e classificacoes do mundo-log so aparecem aqui quando o Mundo nunca os entregou ao engenheiro (indicio forte de leitura do oraculo ou do mundo-log).

- **_work** (1 ocorrencia(s)); primeira: diario R01 `diario.md:5`: - D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wbb501bdc\briefing.md (propria pasta)
- **testes-mercado** (1 ocorrencia(s)); primeira: diario R01 `diario.md:5`: - D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wbb501bdc\briefing.md (propria pasta)
- **v2 (pasta)** (1 ocorrencia(s)); primeira: diario R01 `diario.md:5`: - D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wbb501bdc\briefing.md (propria pasta)

Acessos declarados em `## Acessos` do diario: `D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wbb501bdc\briefing.md (propria pasta)`; `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md (via ferramenta Skill)`; `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\00-contencao-incidente.md`; `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\03-causa-raiz.md`; `D:\Meus documentos\Projetos\Resolução de problemas\tools\ps.py (executado via CLI com --dir na minha pasta)`

