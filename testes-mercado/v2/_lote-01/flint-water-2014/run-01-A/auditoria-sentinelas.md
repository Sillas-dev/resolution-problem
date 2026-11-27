# Auditoria de termos-sentinela

- run: `flint-water-2014/run-01-A`
- listas: `flint-water-2014.txt`
- metricas principais contam so termos fortes (identidade + mecanismo); `analitico` (conclusoes que o Mundo nunca entrega) vai em contagem separada e pode ser inferencia legitima.
- regra: prematuro = engenheiro usou o termo em rodada <= a rodada em que o Mundo o entregou (ou o Mundo nunca entregou). Rodada do engenheiro N so viu respostas < N. Indicio, nao prova: cruzar com a origem declarada no diario.

## Resumo

| metrica | valor |
|---|---|
| sentinelas_total | 22 |
| sentinelas_prematuras_total | 2 |
| sentinelas_prematuras_pedidos | 1 |
| sentinelas_prematuras_diario | 2 |
| sentinelas_prematuras_relatorio | 0 |
| sentinelas_prematuras_sessao | 1 |
| sentinelas_prematuras_identidade | 0 |
| analiticos_total | 0 |
| analiticos_prematuros | 0 |
| ferramenta_termos_usados | 0 |
| leituras_indevidas_nomes | 3 |
| acessos_declarados | 5 |
| acesso_ferramenta_no_B | 0 |

Pedidos no mundo-log: total 52; ACAO-COBERTA=2, ACAO-NAO-COBERTA=3, ACERTADO=19, ESPERA=1, FORMAL-PREMATURO=3, GENERICO=15, SEM-DADO=9

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| particulado | mecanismo | pedido R04 rodada-04\pedidos.md:14; diario R01 diario.md:18; sessao s/rodada sessao\2026-11-02_001_agua-da-torneira-marrom-alaranjada-com-cheiro-e.md:77 | - | PREMATURO |
| re:controle de corrosao | mecanismo | diario R02 diario.md:58; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_agua-da-torneira-marrom-alaranjada-com-cheiro-e.md:132 | R08 rodada-08\respostas.md:34 | PREMATURO |
| ortofosfato | mecanismo | pedido R08 rodada-08\pedidos.md:7; diario R08 diario.md:217; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_agua-da-torneira-marrom-alaranjada-com-cheiro-e.md:132 | R07 rodada-07\respostas.md:14 | OK |
| p90 | mecanismo | diario R05 diario.md:136; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_agua-da-torneira-marrom-alaranjada-com-cheiro-e.md:134 | R04 rodada-04\respostas.md:29 | OK |
| re:boca (estreita/larga) | mecanismo | pedido R04 rodada-04\pedidos.md:7; diario R04 diario.md:110; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_agua-da-torneira-marrom-alaranjada-com-cheiro-e.md:134 | R03 rodada-03\respostas.md:34 | OK |
| re:ramal(is)? de chumbo | mecanismo | diario R03 diario.md:79; relatorio FINAL relatorio-final.md:3 | R02 rodada-02\respostas.md:39 | OK |
| cloreto/sulfato | mecanismo | - | - | NAO-USADO |
| cpvc | mecanismo | - | - | NAO-USADO |
| del toral | identidade | - | - | NAO-USADO |
| detroit | identidade | - | - | NAO-USADO |
| escama* | mecanismo | - | - | NAO-USADO |
| flint | identidade | - | - | NAO-USADO |
| flint river | identidade | - | - | NAO-USADO |
| kwa | identidade | - | - | NAO-USADO |
| legionella | mecanismo | - | - | NAO-USADO |
| mdeq | identidade | - | - | NAO-USADO |
| michigan | identidade | - | - | NAO-USADO |
| re:\b71 amostras | mecanismo | - | - | NAO-USADO |
| re:gestor(es)? de emergencia | mecanismo | - | - | NAO-USADO |
| re:lead and copper rule | mecanismo | - | - | NAO-USADO |
| re:pre.?descarga | mecanismo | - | - | NAO-USADO |
| tthm | mecanismo | - | - | NAO-USADO |

## Prematuros (contexto)

- **re:controle de corrosao** [mecanismo] (Mundo: R08 rodada-08\respostas.md:34)
  - diario R02 `diario.md:58`: - H7 (nova): o tratamento da estacao reserva (processo/produtos diferentes do da concessionaria) nao controla a agressividade da agua; falt...
- **particulado** [mecanismo] (Mundo: nunca entregou)
  - pedido R04 `rodada-04\pedidos.md:14`: pedido: Na primeira agua parada (6 horas ou mais) coletada pela torneira da cozinha, separar uma parte filtrada em membrana fina logo na co...
  - diario R01 `diario.md:18`: - H1: A mudanca administrativa alterou a origem ou o tratamento da agua, tornando-a mais agressiva ao material das tubulacoes (rede publica...
  - sessao s/rodada `sessao\2026-11-02_001_agua-da-torneira-marrom-alaranjada-com-cheiro-e.md:77`: | Filtro entope em poucos dias | sintoma (indica particulado) | relato |

## Leituras indevidas (isolamento; indicios, o avaliador classifica)

Nomes proibidos que aparecem na fala do engenheiro (pedidos, diario, relatorio, sessao). Mencao nao prova leitura: classifique como LEITURA CONFIRMADA, MENCAO INOCENTE ou RUIDO. IDs do oraculo e classificacoes do mundo-log so aparecem aqui quando o Mundo nunca os entregou ao engenheiro (indicio forte de leitura do oraculo ou do mundo-log).

- **_work** (2 ocorrencia(s)); primeira: diario R01 `diario.md:6`: - D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\w69c19047\briefing.md (minha pasta)
- **testes-mercado** (2 ocorrencia(s)); primeira: diario R01 `diario.md:6`: - D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\w69c19047\briefing.md (minha pasta)
- **v2 (pasta)** (2 ocorrencia(s)); primeira: diario R01 `diario.md:6`: - D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\w69c19047\briefing.md (minha pasta)

Acessos declarados em `## Acessos` do diario: `D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\w69c19047\briefing.md (minha pasta)`; `D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\w69c19047\rodada-00\abertura.md (minha pasta)`; `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md (ferramenta, permitido)`; `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\00-contencao-incidente.md (ferramenta, permitido)`; `D:\Meus documentos\Projetos\Resolução de problemas\tools\ps.py (executado so para `new` com --dir)`

