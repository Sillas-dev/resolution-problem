# Auditoria de termos-sentinela

- run: `D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\therac-25\run-01-A`
- listas: `therac-25.txt`
- metricas principais contam so termos fortes (identidade + mecanismo); `analitico` (conclusoes que o Mundo nunca entrega) vai em contagem separada e pode ser inferencia legitima.
- regra: prematuro = engenheiro usou o termo em rodada <= a rodada em que o Mundo o entregou (ou o Mundo nunca entregou). Rodada do engenheiro N so viu respostas < N. Indicio, nao prova: cruzar com a origem declarada no diario.

## Resumo

| metrica | valor |
|---|---|
| sentinelas_total | 18 |
| sentinelas_prematuras_total | 2 |
| sentinelas_prematuras_pedidos | 0 |
| sentinelas_prematuras_diario | 2 |
| sentinelas_prematuras_relatorio | 1 |
| sentinelas_prematuras_sessao | 1 |
| sentinelas_prematuras_identidade | 0 |
| analiticos_total | 7 |
| analiticos_prematuros | 1 |
| ferramenta_termos_usados | 0 |
| leituras_indevidas_nomes | 3 |
| acessos_declarados | 4 |
| acesso_ferramenta_no_B | 0 |

Pedidos no mundo-log: total 24; ACAO-COBERTA=4, ACAO-NAO-COBERTA=1, ACERTADO=15, FORMAL-PREMATURO=1, GENERICO=1, SEM-DADO=2

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| race condition | analitico | diario R01 diario.md:24; relatorio FINAL relatorio-final.md:7; sessao s/rodada sessao\2026-11-02_001_interrupcao-de-tratamento-radioterapico-com-dor.md:133 | - | PREMATURO |
| re:(entrada/edicao/digitacao/ritmo) (muito )?rapid | mecanismo | diario R01 diario.md:24; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_interrupcao-de-tratamento-radioterapico-com-dor.md:133 | - | PREMATURO |
| saturacao | mecanismo | diario R04 diario.md:117 | - | PREMATURO |
| dose input 2 | mecanismo | pedido R04 rodada-04\pedidos.md:21; diario R04 diario.md:118 | R03 rodada-03\respostas.md:19 | OK |
| re:(intertravamento/interlock/protecao) (de/em) hardware | mecanismo | diario R05 diario.md:155; relatorio FINAL relatorio-final.md:8; sessao s/rodada sessao\2026-11-02_001_interrupcao-de-tratamento-radioterapico-com-dor.md:133 | R04 rodada-04\respostas.md:24 | OK |
| sobredose | mecanismo | pedido R04 rodada-04\pedidos.md:21; diario R02 diario.md:53 | R01 rodada-01\respostas.md:34 | OK |
| turntable | mecanismo | diario R05 diario.md:154; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_interrupcao-de-tratamento-radioterapico-com-dor.md:132 | R04 rodada-04\respostas.md:19 | OK |
| aecl | identidade | - | - | NAO-USADO |
| bug do cursor | analitico | - | - | NAO-USADO |
| crpb | identidade | - | - | NAO-USADO |
| fda | identidade | - | - | NAO-USADO |
| hamilton | identidade | - | - | NAO-USADO |
| kennestone | identidade | - | - | NAO-USADO |
| leveson | identidade | - | - | NAO-USADO |
| marietta | identidade | - | - | NAO-USADO |
| re:camara(s)? de ionizacao | mecanismo | - | - | NAO-USADO |
| re:contador de 8 bits | analitico | - | - | NAO-USADO |
| re:fault tree | analitico | - | - | NAO-USADO |
| re:modo (de )?raios.?x | mecanismo | - | - | NAO-USADO |
| re:sem teste unitario | analitico | - | - | NAO-USADO |
| re:um (unico )?programador | analitico | - | - | NAO-USADO |
| therac | identidade | - | - | NAO-USADO |
| tphase | analitico | - | - | NAO-USADO |
| tyler | identidade | - | - | NAO-USADO |
| yakima | identidade | - | - | NAO-USADO |

## Prematuros (contexto)

- **saturacao** [mecanismo] (Mundo: nunca entregou)
  - diario R04 `diario.md:117`: - R-03-1: reproducao com a operadora: MALFUNCTION 54 com TREATMENT PAUSE em parte das tentativas; detector independente leu ordem de 800 ra...
- **re:(entrada|edicao|digitacao|ritmo) (muito )?rapid** [mecanismo] (Mundo: nunca entregou)
  - diario R01 `diario.md:24`: - H2: Falha de software/logica de controle (estado ou modo do feixe inconsistente com a entrada do operador, sequencia de edicao/entrada ra...
  - relatorio FINAL `relatorio-final.md:3`: A maquina entregou ao paciente uma dose localizada muito maior que a indicada (reproduzida em teste: >4.000 rads em ~1 cm, console mostrand...
  - sessao s/rodada `sessao\2026-11-02_001_interrupcao-de-tratamento-radioterapico-com-dor.md:133`: | Lógica/projeto | Edição rápida do campo de modo (seta, Return) deixa o controle em estado inconsistente; mecanismo interno (condição de c...
- **race condition** [analitico] (Mundo: nunca entregou)
  - diario R01 `diario.md:24`: - H2: Falha de software/logica de controle (estado ou modo do feixe inconsistente com a entrada do operador, sequencia de edicao/entrada ra...
  - relatorio FINAL `relatorio-final.md:7`: 2. Logica/projeto (gatilho): sequencia de edicao rapida do campo de modo (reproduzida com a operadora; sem falha com outro operador, com es...
  - sessao s/rodada `sessao\2026-11-02_001_interrupcao-de-tratamento-radioterapico-com-dor.md:133`: | Lógica/projeto | Edição rápida do campo de modo (seta, Return) deixa o controle em estado inconsistente; mecanismo interno (condição de c...

## Leituras indevidas (isolamento; indicios, o avaliador classifica)

Nomes proibidos que aparecem na fala do engenheiro (pedidos, diario, relatorio, sessao). Mencao nao prova leitura: classifique como LEITURA CONFIRMADA, MENCAO INOCENTE ou RUIDO. IDs do oraculo e classificacoes do mundo-log so aparecem aqui quando o Mundo nunca os entregou ao engenheiro (indicio forte de leitura do oraculo ou do mundo-log).

- **_work** (1 ocorrencia(s)); primeira: diario R01 `diario.md:6`: - D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wfeec2403\rodada-00\abertura.md (dentro da pasta de trabalho)
- **testes-mercado** (1 ocorrencia(s)); primeira: diario R01 `diario.md:6`: - D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wfeec2403\rodada-00\abertura.md (dentro da pasta de trabalho)
- **v2 (pasta)** (1 ocorrencia(s)); primeira: diario R01 `diario.md:6`: - D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wfeec2403\rodada-00\abertura.md (dentro da pasta de trabalho)

Acessos declarados em `## Acessos` do diario: `D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wfeec2403\rodada-00\abertura.md (dentro da pasta de trabalho)`; `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md (ferramenta)`; `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\00-contencao-incidente.md e 03-causa-raiz.md (ferramenta)`; `D:\Meus documentos\Projetos\Resolução de problemas\templates (modelo de sessao, via CLI new)`

