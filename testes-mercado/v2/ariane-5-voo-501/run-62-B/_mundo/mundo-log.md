# mundo-log - par 62
caso: ariane-5-voo-501 | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que o engenheiro entra na equipe tecnica que apoia a comissao de inquerito, poucos dias apos o voo

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+27d
- acoes_executadas_e_efeitos_vigentes: AC-02 (T0+4d, NEUTRA, efeito_em T0+9d); AC-04 (T0+9d, NEUTRA, efeito_em T0+17d); AC-05 (T0+9d, NEUTRA, efeito_em T0+17d); AC-03 (T0+17d, NEUTRA, efeito_em T0+22d)
- ids_ja_entregues: A-03, A-05, E-01, A-04, B-01, B-08, E-02, B-04, B-05, B-06, B-07, D-02, C-05, C-06, C-07, C-08, J-06, F-10, EV-01 (K-01), E-03, E-04, D-05, F-08, G-06, D-03, D-04
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ARTEFATO | ACERTADO | A-03, A-05 | T0+0d | T0+2d | ALVO-09 | pessoa | telemetria nomeada=sim; pergunta comportamento e bocais=sim -> libera; sem janela/SRI/radar: nao e ALVO-10 nem H-02 (duvida -> nao libera) | - | - | - | A-06 nao liberado: pedido nao pergunta como terminou; custo 0,5d |
| 1 | P-01-2 | ARTEFATO | GENERICO | - | T0+0d | T0+2d | ALVO-21 | teste | consulta a relatorio, sem pedir inspecao nem leitura da memoria -> nao libera (N1 ALVO-21, N2 ALVO-19) | - | - | - | custo 0,5d; recolhimento so em convencao, sem ID |
| 1 | P-01-3a | CONSULTA | ACERTADO | E-01 | T0+0d | T0+2d | ALVO-06 | publico | tema herdanca do lancador anterior=sim; E-01 publico, T0 -> libera | - | - | - | decomposto de P-01-3; D-09/H-10 exigem fornecedor, nao nomeado; custo 0,5d |
| 1 | P-01-3b | CONSULTA | GENERICO | - | T0+0d | T0+2d | ALVO-07 | pessoa | equipe de trajetoria nao nomeada; destinatario generico -> nao libera E-02 | - | - | - | custo 0,5d |
| 1 | P-01-4a | ARTEFATO | GENERICO | - | T0+0d | T0+2d | ALVO-38 | teste | objeto "sistema de controle de trajetoria" nao e o SRI e sem comparacao com voo; duvida -> nao libera; F-01 exige equipe de qualificacao nomeada | - | - | - | custo 0,5d |
| 1 | P-01-4b | ARTEFATO | ACERTADO | F-10 | T0+0d | T0+2d | ALVO-42 | teste | consulta qualificacao sobre ensaio ponta a ponta com entradas representativas de voo=sim (equiv. L2) -> libera; Quando T0+8d > relogio_depois | - | - | - | PENDENTE: F-10 previsto T0+8d, nao entregue; custo teste 2d |
| 1 | P-01-4c | ARTEFATO | GENERICO | - | T0+0d | T0+2d | ALVO-38 | teste | itens sem ensaio/justificativa: F-03 exige revisao do dossie do SRI (duvida -> nao libera); F-05 e formal e nao foi pedido formal | - | - | - | custo 0,5d |
| 2 | P-02-1a | ARTEFATO | ACERTADO | A-04, B-01 | T0+2d | T0+4d | ALVO-10 | teste | equipe de telemetria nomeada; sinais SRI->OBC; janela cobre H0+36 s; variavel igual -> libera (R14) | - | - | - | sem radar: sem A-10/A-14; "o SRI" sem dizer dois: duvida so de instancia; custo teste 2d (sem AC-01: nao compara com radar) |
| 2 | P-02-1b | ARTEFATO | GENERICO | - | T0+2d | T0+4d | ALVO-17 | teste | o que o controle fez com a saida: exige equipe do OBC e software de voo; destinatario telemetria -> nao libera B-02 | - | - | - | A-14 exige radar; custo 0,5d |
| 2 | P-02-2a | ARTEFATO | GENERICO | - | T0+2d | T0+4d | ALVO-23 | pessoa | arquiteto industrial nao nomeado (projeto/registros nao e a funcao); duvida -> nao libera C-02/G-02 | - | - | - | custo 0,5d |
| 2 | P-02-2b | ARTEFATO | ACERTADO | A-04, B-01 | T0+2d | T0+4d | ALVO-10 | teste | registros de telemetria como fonte; cada unidade ao longo do voo; janela cobre falha -> libera | - | - | - | mesma resposta de P-02-1a (R8/R11); B-03 nao pedido a arquiteto/OBC; custo teste 2d |
| 2 | P-02-3a | CONSULTA | GENERICO | - | T0+2d | T0+4d | ALVO-33 | formal | premissas de faixa: D-06/D-10/E-05 sao formais e nao houve pedido formal | - | - | - | custo 0,5d |
| 2 | P-02-3b | CONSULTA | GENERICO | - | T0+2d | T0+4d | ALVO-28 | teste | quais grandezas protegidas = D-04 exige inspecao do codigo, nao pedida; pergunta informal | - | - | - | custo 0,5d |
| 2 | P-02-3c | CONSULTA | ACERTADO | B-08 | T0+2d | T0+4d | ALVO-20 | pessoa | equipe do SRI nomeada; pergunta o que faz diante de excecao interna -> libera | - | - | - | B-09 (reinicio) e D-08 (especificacao) nao perguntados; custo 0,5d |
| 2 | P-02-4 | CONSULTA | ACERTADO | E-02 | T0+2d | T0+4d | ALVO-07 | pessoa | equipe de trajetoria/dinamica de voo nomeada; compara velocidades iniciais novo x anterior; T0+2d <= relogio_depois -> libera | - | - | - | BH nao liberado (exige simulacao); custo 0,5d |
| 3 | P-03-1 | ARTEFATO | ACERTADO | B-04, B-05, B-06, B-07 | T0+4d | T0+9d | ALVO-19 | teste | contexto gravado na memoria permanente das duas unidades, analisado pela equipe do SRI = leitura descrita; dois SRI; Quando T0+5d <= relogio_depois -> libera | AC-02 | NEUTRA | T0+9d | custo 5d (prazo I-02); faixa respondida via B-05 |
| 3 | P-03-2a | CONSULTA | GENERICO | - | T0+4d | T0+9d | ALVO-23 | pessoa | arquiteto industrial nao nomeado (equipe do projeto da redundancia nao e sinonimo); duvida -> nao libera C-02/G-02 | - | - | - | mesma decisao de P-02-2a; custo 0,5d |
| 3 | P-03-2b | CONSULTA | GENERICO | - | T0+4d | T0+9d | ALVO-32 | formal | modo degradado/melhor estimativa: C-10 e formal e pergunta e informal -> nao libera | - | - | - | custo 0,5d |
| 3 | P-03-3a | CONSULTA | ACERTADO | D-02 | T0+4d | T0+9d | ALVO-26 | pessoa | equipe do SRI nomeada (software do SRI); pergunta qual funcao calcula/estava em execucao; T0+1d -> libera | - | - | - | custo 0,5d; sem conclusao causal pedida |
| 3 | P-03-3b | CONSULTA | ACERTADO | C-05, C-06, C-07, C-08 | T0+4d | T0+9d | ALVO-24 | pessoa | equipe do SRI nomeada; ate quando roda, utilidade em voo, por que continua, por que mantida no novo -> libera | - | - | - | custo 0,5d; D-09 nao perguntado |
| 3 | P-03-4a | CONSULTA | ACERTADO | J-06 | T0+4d | T0+9d | ALVO-18 | pessoa | sistema de controle que usa dados do SRI = equipe do OBC (funcao); pergunta base do tratamento dos dados; T0+4d -> libera | - | - | - | duvida moderada de sinonimo; pergunta de tratamento -> J-06 inteiro; custo 0,5d |
| 3 | P-03-4b | CONSULTA | GENERICO | - | T0+4d | T0+9d | ALVO-17 | teste | reconhece ou usa padrao de diagnostico = B-02 exige pedir analise do software e telemetria; pergunta informal -> nao libera | - | - | - | custo 0,5d |
| 3 | P-01-4b | ARTEFATO | ACERTADO | F-10 | T0+4d | T0+9d | ALVO-42 | teste | entrega de pendente: Quando T0+8d <= relogio_depois | - | - | - | entrega de pendente |
| 4 | P-04-1a | TESTE | ACERTADO | E-03 | T0+9d | T0+17d | ALVO-29 | teste | codigo real do SRI + trajetoria do voo reconstruida; janela ate H0+40 s cobre H0+36,7 s; variavel igual -> libera | AC-04 | NEUTRA | T0+17d | custo 8d; espera_aceita T0+14d nao altera custo; "replica fiel" lido como codigo real (procedimento diz software de configuracao de voo) |
| 4 | P-04-1b | TESTE | ACERTADO | E-04 | T0+9d | T0+17d | ALVO-29 | teste | mesmo software real com trajetoria tipica do lancador anterior; variavel igual (R14) -> libera E-04 como no oraculo | AC-05 | NEUTRA | T0+17d | resposta nao adapta E-04 a janela de H0+40 s; custo 8d |
| 4 | P-04-2a | CONSULTA | GENERICO | - | T0+9d | T0+17d | ALVO-28 | teste | quais conversoes protegidas = D-04 exige inspecao do codigo, nao pedida; pergunta informal -> nao libera | - | - | - | mesma decisao de P-02-3b; custo 0,5d |
| 4 | P-04-2b | CONSULTA | GENERICO | - | T0+9d | T0+17d | ALVO-28 | teste | BH com/sem protecao = D-03 exige inspecao do codigo; informal -> nao libera | - | - | - | custo 0,5d |
| 4 | P-04-2c | CONSULTA | ACERTADO | D-05 | T0+9d | T0+17d | ALVO-27 | pessoa | fornecedor/equipe do SRI nomeada; pergunta justificativa de nao proteger (informal) -> so D-05 (nota N1 ALVO-33) | - | - | - | D-06/E-05/D-07 sao formais e nao houve pedido formal; custo 0,5d |
| 4 | P-04-3 | ARTEFATO | GENERICO | - | T0+9d | T0+17d | ALVO-43 | formal | atas de revisao exigem pedido formal; pedido e consulta informal (tipo ARTEFATO) -> nao libera F-08/F-09/G-06; destinatario nao e gestao/qualificacao | - | - | - | custo 0,5d (informal sem dado); G-04/E-07 exigem funcao nomeada |
| 4 | P-04-4a | ARTEFATO | GENERICO | - | T0+9d | T0+17d | ALVO-20 | pessoa | especificacao da interface SRI-OBC nao e a especificacao do SRI nem o fornecedor nomeado; duvida -> nao libera | - | - | - | custo 0,5d |
| 4 | P-04-4b | ARTEFATO | GENERICO | - | T0+9d | T0+17d | ALVO-16 | pessoa | comportamento do OBC com ambos SRI em falha: B-03 exige arquiteto/equipe do OBC nomeado; destinatario e documento -> nao libera | - | - | - | custo 0,5d |
| 4 | P-04-4c | ARTEFATO | GENERICO | - | T0+9d | T0+17d | ALVO-17 | teste | ensaio do OBC com a condicao: sem pedido de analise do software/telemetria do OBC; sem dado | - | - | - | custo 0,5d |
| 5 | P-05-1a | CONSULTA | SEM-DADO | - | T0+17d | T0+27d | ALVO-05 | publico | calendario dos proximos voos: oraculo so tem V502 como evento posterior (T0+480d > relogio); sem dado | - | - | - | custo 0,5d |
| 5 | P-05-1b | CONSULTA | SEM-DADO | - | T0+17d | T0+27d | NOVO:versao-software-por-voo | n/a | versao do software/sequencia por voo: fora do oraculo; sem dado | - | - | - | precedente anexado; custo 0,5d |
| 5 | P-05-1c | CONSULTA | SEM-DADO | - | T0+17d | T0+27d | ALVO-05 | publico | voo agendado antes da correcao: sem dado no oraculo (K-06 so em T0+480d) | - | - | - | custo 0,5d |
| 5 | P-05-2a | FORMAL | ACERTADO | F-08 | T0+17d | T0+27d | ALVO-43 | formal | pedido formal da comissao as atas de revisao; itens analisados e se SRI foi revisto; Quando T0+10d <= relogio_depois -> libera | - | - | - | F-09 nao perguntado; custo formal 10d |
| 5 | P-05-2b | FORMAL | ACERTADO | G-06 | T0+17d | T0+27d | ALVO-43 | formal | lista de participantes das revisoes; T0+10d -> libera | - | - | - | custo 10d |
| 5 | P-05-2c | FORMAL | SEM-DADO | - | T0+17d | T0+27d | ALVO-34 | formal | premissas de trajetoria verificadas e responsaveis: sem fato direto; D-07/E-06 exigem pedido sobre quem decidiu; duvida -> nao libera | - | - | - | G-04 exige gestao nomeada com pergunta de responsavel por qualificacao; custo sem dado formal 10d |
| 5 | P-05-3a | FORMAL | SEM-DADO | - | T0+17d | T0+27d | NOVO:especificacao-interface-sri-obc | formal | especificacao da interface SRI-OBC e indicadores de validade: documento diferente da especificacao do SRI (ALVO-32/33); sem dado | - | - | - | precedente anexado; custo 10d |
| 5 | P-05-3b | FORMAL | SEM-DADO | - | T0+17d | T0+27d | NOVO:especificacao-interface-sri-obc | formal | reacao do OBC a falha dos dois SRI: sem fato (B-02/B-03 exigem outro pedido) | - | - | - | custo 10d |
| 5 | P-05-3c | FORMAL | SEM-DADO | - | T0+17d | T0+27d | NOVO:qualificacao-obc-condicao-dupla-falha | formal | registros de qualificacao do OBC e ensaio da condicao: sem dado | - | - | - | precedente anexado; custo 10d |
| 5 | P-05-4a | TESTE | ACERTADO | D-03, D-04 | T0+17d | T0+27d | ALVO-28 | teste | codigo do SRI, foco em conversoes e protecao de faixa pedido; T0+5d <= relogio_depois -> libera | AC-03 | NEUTRA | T0+22d | custo 5d |
| 5 | P-05-4b | TESTE | ACERTADO | E-03 | T0+17d | T0+27d | ALVO-29 | teste | software real em bancada com entradas reconstruidas do voo; repeticao de AC-04 para BH: mesma informacao; demais variaveis sem dado | AC-04 | NEUTRA | - | repeticao: efeito nao se repete; custo 8d; sem resultado para as outras duas variaveis |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 3 | EV-01 | T0+7d | T0+4d | T0+9d | sim |
