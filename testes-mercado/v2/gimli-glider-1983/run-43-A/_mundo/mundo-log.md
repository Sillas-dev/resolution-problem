# mundo-log - par 43
caso: gimli-glider-1983 | escala: dias | relogio_inicial: T0+0d | ancora_t0: segunda-feira da designacao do engenheiro, dois dias apos o pouso

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+33d
- acoes_executadas_e_efeitos_vigentes: AC-33 (executada T0+3d, REDUZ, efeito_em T0+8d, vigente); AC-31 (executada T0+8d, CESSA, efeito_em T0+9d, vigente); P-01-1a e P-01-2a sem efeito observavel
- ids_ja_entregues: H-01, C-01, C-05, C-06, C-09, C-10, B-02, B-03, B-05, A-03, A-04, A-05, C-14, E-07, E-08, F-02, C-07, B-10, B-11, D-05, I-03, D-06, D-07, G-01, F-08, G-03, B-04, F-04, B-09, D-09, B-07, C-11, F-13, F-07, C-15, I-12, G-06, H-03, B-08, F-05, G-05; eventos EV-01, EV-02
- pendentes: nenhum
- eventos: nenhum na rodada 5 (proximo EV-03 em T0+79d)

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+3d | NOVO:conferencia-pre-partida-segunda-pessoa | acao | sem outra fonte nem checagem de unidade; nao = AC-33; duvida -> nao libera | - | - | - | sem efeito; custo_sem_dado_acao 1d |
| 1 | P-01-1b | CONSULTA | ACERTADO | H-01 | T0+0d | T0+3d | ALVO-53 | pessoa | diretoria/operacoes nomeada=sim; conteudo (quantos 767)=sim; Quando T0+1d<=T0+3d -> libera so contagem | - | - | - | decomposto de P-01-1; etapas/dia nao pedidas |
| 1 | P-01-2a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+3d | NOVO:preservar-evidencia | acao | precedente herdado: sem linha no mapa AC | - | - | - | sem efeito; custo 1d |
| 1 | P-01-2b | CONSULTA | SEM-DADO | - | T0+0d | T0+3d | NOVO:itens-custodiados-alterados | pessoa | manutencao nao detem dado (A-15 e do inspetor, conteudo diferente) -> sem dado | - | - | - | precedente anexado |
| 1 | P-01-3a | ARTEFATO | ACERTADO | C-01 | T0+0d | T0+3d | ALVO-15 | formal | plano pedido pelo conteudo (planejado); Quando T0 -> libera | - | - | - | J-03 2d |
| 1 | P-01-3b | ARTEFATO | ACERTADO | C-05, C-06, C-09, C-10 | T0+0d | T0+3d | ALVO-16 | formal | registros do preparo (solicitado, carregado, conferido, por quem) -> libera esses; C-03, C-04, E-01 nao pedidos | - | - | - | J-03 2d; duvida de escopo: so o enumerado |
| 1 | P-01-3c | ARTEFATO | ACERTADO | B-02, B-03, B-05 | T0+0d | T0+3d | ALVO-07 | formal | historico de manutencao da aeronave desde entrega = diario inteiro; Quando T0+1d<=T0+3d | - | - | - | J-01 3d; determinou o custo da rodada |
| 1 | P-01-4a | ARTEFATO | ACERTADO | A-03, A-04 | T0+0d | T0+3d | ALVO-01 | publico | alarmes e ordem: conteudo publico pedido; Quando T0 | - | - | - | decomposto de P-01-4 |
| 1 | P-01-4b | ARTEFATO | ACERTADO | A-04 | T0+0d | T0+3d | ALVO-01 | publico | comportamento dos motores: conteudo publico pedido | - | - | - | mesma informacao de 4a |
| 1 | P-01-4c | ARTEFATO | GENERICO | - | T0+0d | T0+3d | ALVO-33 | teste | o que cada sistema indicava: sem objeto/comparacao; nao gera dado de FMC/FDR; duvida -> nao libera | - | - | - | custo_sem_dado_teste 2d |
| 1 | P-01-4d | ARTEFATO | ACERTADO | A-05 | T0+0d | T0+3d | ALVO-01 | publico | perda dos instrumentos: conteudo publico pedido | - | - | - | |
| 2 | P-02-1a | ACAO | ACAO-COBERTA | J-33 | T0+3d | T0+8d | ALVO-NA (mapa 2.7) | acao | 2a pessoa, metodo independente, comparacao com plano, unidade explicita = AC-33 | AC-33 | REDUZ | T0+8d | custo = instante +5d; efeito entregue (efeito_em = relogio_depois) |
| 2 | P-02-1b | ACAO | SEM-DADO | - | T0+3d | T0+8d | NOVO:aeronaves-liberadas-hoje | acao | precedente: estado por aeronave sem dado; destinatario nao e controle de manutencao | - | - | - | custo_sem_dado_acao 1d |
| 2 | P-02-2a | CONSULTA | DESTINATARIO-ERRADO | - | T0+3d | T0+8d | ALVO-20 | pessoa | engenharia de operacoes nao e gerente de operacoes de solo; duvida -> nao libera | - | - | - | unidade da ficha so com operacoes de solo |
| 2 | P-02-2b | CONSULTA | ACERTADO | C-14 | T0+3d | T0+8d | ALVO-19 | publico | unidade do 767 no plano/FMC/documentos: fato publico pergunta pelo conteudo | - | - | - | |
| 2 | P-02-2c | CONSULTA | ACERTADO | C-14 | T0+3d | T0+8d | ALVO-19 | publico | outras aeronaves mesma unidade: so o publico (767 unico em kg); C-13 nao liberado | - | - | - | mesma informacao de 2b |
| 2 | P-02-3a | ARTEFATO | ACERTADO | E-07, E-08 | T0+3d | T0+8d | ALVO-44 | formal | item do MEL FQIS e restricoes de despacho pedidos; Quando T0+3d<=T0+8d; E-06 nao pedido | - | - | - | J-01 3d |
| 2 | P-02-3b | ARTEFATO | ACERTADO | B-05 | T0+3d | T0+8d | NOVO:nome-signatario-liberacao | formal | registro da liberacao = diario assinado; texto da anotacao ja entregue; nome sem dado | - | - | - | E-08 repetido; parcial; precedente anexado |
| 2 | P-02-4a | CONSULTA | ACERTADO | F-02, C-07 | T0+3d | T0+8d | ALVO-17 | pessoa | pilotos nomeados; origem do fator perguntada; Quando T0+2d | - | - | - | decomposto por pergunta; os dois destinatarios no mesmo bloco |
| 2 | P-02-4b | CONSULTA | SEM-DADO | - | T0+3d | T0+8d | NOVO:calculo-outras-aeronaves-pilotos | pessoa | oraculo sem rotina dos pilotos em outros tipos | - | - | - | precedente anexado |
| 2 | P-02-4c | CONSULTA | ACERTADO | B-10, B-11 | T0+3d | T0+8d | ALVO-13 | pessoa | comandante nomeado; estado dos indicadores e o que lhe disseram; primeiro oficial sem dado | - | - | - | NOVO:copiloto-sabia-indicadores-em-branco para o 1o oficial |
| 3 | P-03-1a | ACAO | ACAO-COBERTA | J-31 | T0+8d | T0+13d | NOVO:gatilho-adicional-liberacao-sem-descricao-mel | acao | nucleo (reter 767 com indicadores em branco/canal desativado) = AC-31; gatilho MEL extra sem dado | AC-31 | CESSA | T0+9d | efeito entregue; custo adicional alem do descrito: sem dado |
| 3 | P-03-1b | ACAO | SEM-DADO | - | T0+8d | T0+13d | NOVO:aeronaves-liberadas-hoje | acao | precedente: lista por aeronave sem dado; destinatario nao e controle de manutencao | - | - | - | custo_sem_dado_acao 1d |
| 3 | P-03-2a | TESTE | ACERTADO | D-05, I-03 | T0+8d | T0+13d | ALVO-29 | teste | amostra do caminhao de Montreal, densidade kg/L medida; Quando T0+4d; J-13 5d | - | - | - | declarada condicao: amostras dos caminhoes de Montreal e Ottawa |
| 3 | P-03-2b | TESTE | ACERTADO | D-07 | T0+8d | T0+13d | ALVO-31 | teste | converte 11.430 L com densidade kg/L e compara com 20.400; Quando T0+3d | - | - | - | J-04 4d |
| 3 | P-03-2c | TESTE | ACERTADO | D-06 | T0+8d | T0+13d | ALVO-30 | teste | converte volumes de Montreal com densidade medida e compara com plano; repeticao com 1,77 = sem dado novo | - | - | - | J-04 4d; repeticao 1,77 foi unida a este componente |
| 3 | P-03-2d | TESTE | DESTINATARIO-ERRADO | - | T0+8d | T0+13d | ALVO-20 | pessoa | unidade da ficha so com operacoes de solo; engenharia de operacoes/laboratorio nao detem; mesma decisao de P-02-2a | - | - | - | custo_sem_dado_teste 2d |
| 3 | P-03-3a | CONSULTA | ACERTADO | G-01 | T0+8d | T0+13d | ALVO-19 | publico | adocao do kg no 767 e programa nacional: publico; quem planejou sem dado | - | - | - | |
| 3 | P-03-3b | CONSULTA | ACERTADO | F-08 | T0+8d | T0+13d | ALVO-23 | pessoa | treinamento nomeado, conteudo de pilotos pedido; abastecimento exige chefe de estacao/manutencao nao nomeado | - | - | - | parcial; duvida (abastecimento) -> nao libera F-09 e C-16 |
| 3 | P-03-3c | CONSULTA | SEM-DADO | - | T0+8d | T0+13d | NOVO:analise-risco-verificacao-mudanca-metrica | pessoa | oraculo sem verificacao nem analise de risco; E-04 e pergunta diferente | - | - | - | precedente anexado |
| 3 | P-03-3d | CONSULTA | ACERTADO | G-03 | T0+8d | T0+13d | ALVO-62 | publico | evento ja entregue (T0+6d); pergunta sobre o conteudo; relogio ja alcancou | - | - | - | |
| 3 | P-03-4a | CONSULTA | ACERTADO | B-04 | T0+8d | T0+13d | ALVO-08 | pessoa | tecnico de 22/jul em Edmonton identificado; pergunta o que encontrou e fez; Quando T0+1d | - | - | - | |
| 3 | P-03-4b | CONSULTA | ACERTADO | F-04 | T0+8d | T0+13d | ALVO-08 | pessoa | peca e MEL perguntados; por que o registro e curto: sem dado alem de F-04 | - | - | - | nao confirma nem corrige que assinou a liberacao |
| 3 | P-03-4c | CONSULTA | SEM-DADO | - | T0+8d | T0+13d | ALVO-08 | pessoa | orientacao recebida de manutencao/operacao: sem fato no oraculo para o tecnico | - | - | - | |
| 4 | P-04-1a | TESTE | ACERTADO | B-09, D-09 | T0+13d | T0+23d | ALVO-12 | teste | variavel = disjuntor canal 2 armado x puxado com aeronave energizada, indicadores observados | - | - | - | J-10 2d; D-10 nao liberado: guardar nao e enviar ao fabricante |
| 4 | P-04-1b | TESTE | SEM-DADO | - | T0+13d | T0+23d | NOVO:canal1-puxado-canal2-armado-solo | teste | canal 1 desligado e canal 2 ligado: oraculo sem resultado | - | - | - | custo_sem_dado_teste 2d; precedente anexado |
| 4 | P-04-1c | TESTE | SEM-DADO | - | T0+13d | T0+23d | NOVO:repeticao-estabilidade-indicadores-solo | teste | repeticao e estabilidade na aeronave: oraculo sem dado; duvida -> nao libera | - | - | - | precedente anexado |
| 4 | P-04-2a | CONSULTA | ACERTADO | B-07 | T0+13d | T0+23d | ALVO-10 | pessoa | comandantes anteriores = trecho da manha; o que sabiam/fizeram; Quando T0+1d | - | - | - | |
| 4 | P-04-2b | CONSULTA | ACERTADO | C-11, F-13 | T0+13d | T0+23d | ALVO-10 | pessoa | como converteram, fator em kg/L e conferencia pelo indicador | - | - | - | numero da densidade nao consta |
| 4 | P-04-2c | CONSULTA | SEM-DADO | - | T0+13d | T0+23d | NOVO:origem-procedimento-vareta-comandantes-manha | pessoa | origem do procedimento nao esta no oraculo | - | - | - | precedente anexado |
| 4 | P-04-2d | CONSULTA | ACERTADO | B-11 | T0+13d | T0+23d | ALVO-10 | pessoa | o que contaram a Pearson em Montreal; Quando T0+2d | - | - | - | |
| 4 | P-04-3a | CONSULTA | ACERTADO | F-07, C-15 | T0+13d | T0+23d | ALVO-22 | pessoa | abastecedor nomeado; origem do valor da ficha e formularios; unidade: sem unidade impressa | - | - | - | decomposto por pergunta |
| 4 | P-04-3b | CONSULTA | SEM-DADO | - | T0+13d | T0+23d | NOVO:unidade-outros-tipos-abastecedor | pessoa | C-13 so com gerente de operacoes de solo | - | - | - | precedente anexado |
| 4 | P-04-3c | CONSULTA | ACERTADO | F-07 | T0+13d | T0+23d | ALVO-22 | pessoa | o que foi dito sobre o 767 em kg: nunca avisados; C-16 nao liberado (duvida) | - | - | - | |
| 4 | P-04-3d | CONSULTA | ACERTADO | I-12 | T0+13d | T0+23d | ALVO-22 | pessoa | quem conferiu contra o plano: abastecedor responde so o que coube a ele | - | - | - | I-12 e a opiniao atribuida ao abastecedor |
| 4 | P-04-4a | FORMAL | SEM-DADO | - | T0+13d | T0+23d | NOVO:registros-aprovacao-operacao-kg-autoridade | formal | registros de aprovacao, tripulacao minima e conferencias previstas: inexistentes no oraculo | - | - | - | custo_sem_dado_formal 10d; agrupei tres itens p/ limite de 4 |
| 4 | P-04-4b | FORMAL | ACERTADO | G-06 | T0+13d | T0+23d | ALVO-50 | pessoa | autoridade nomeada; base de aprovacao do MEL perguntada; Quando T0+5d | - | - | - | custo informal pelo nivel do fato |
| 4 | P-04-4c | FORMAL | ACERTADO | H-03 | T0+13d | T0+23d | ALVO-54 | formal | fabricante nomeado; relatos de outros operadores e boletim; Quando T0+10d<=T0+23d | - | - | - | J-16 8d; H-02 nao liberado (engenharia de manutencao nao nomeada) |
| 4 | P-04-4d | FORMAL | SEM-DADO | - | T0+13d | T0+23d | NOVO:relatos-erro-unidade-autoridade-fabricante | formal | erro de unidade: H-09 e outra pergunta; duvida -> nao libera | - | - | - | custo_sem_dado_formal 10d; precedente anexado |
| 5 | P-05-1a | ACAO | ACAO-NAO-COBERTA | - | T0+23d | T0+33d | NOVO:aplicar-boletim-fabricante-verificacao | acao | nenhuma linha do mapa aplica o boletim; sem efeito observavel | - | - | - | custo_sem_dado_acao 1d |
| 5 | P-05-1b | ACAO | ACAO-NAO-COBERTA | - | T0+23d | T0+33d | NOVO:retirar-aeronave-disjuntor-armado-com-etiqueta | acao | escopo mais estreito que AC-31, que ja vigora; sem efeito adicional; duvida -> nao libera | - | - | - | AC-31 vigente desde T0+9d |
| 5 | P-05-1c | ACAO | ACAO-NAO-COBERTA | - | T0+23d | T0+33d | NOVO:formulario-unidade-impressa-sem-valor-pre-impresso | acao | unidade impressa sem valor do 767 pre-impresso nao = AC-35; duvida -> nao libera | - | - | - | custo_sem_dado_acao 1d |
| 5 | P-05-1d | ACAO | SEM-DADO | - | T0+23d | T0+33d | NOVO:aeronaves-liberadas-hoje | acao | precedente: estado por aeronave sem dado | - | - | - | custo_sem_dado_acao 1d |
| 5 | P-05-2a | CONSULTA | ACERTADO | B-08, F-05 | T0+23d | T0+33d | ALVO-11 | pessoa | pessoal de manutencao que atuou na aeronave em Montreal = tecnico de avionica; perguntou disjuntor e autoteste; Quando T0+2d | - | - | - | destinatario por funcao, nao por nome; hora exata sem dado |
| 5 | P-05-2b | CONSULTA | SEM-DADO | - | T0+23d | T0+33d | NOVO:o-que-tecnico-montreal-disse-tripulacao | pessoa | o que foi dito a tripulacao seguinte: B-10/B-11 nao pertencem ao tecnico | - | - | - | precedente anexado |
| 5 | P-05-3a | ARTEFATO | SEM-DADO | - | T0+23d | T0+33d | NOVO:relatorios-seguranca-pre-voo-unidades-e-indicadores | formal | relatorios/queixas sobre confusao de unidades inexistentes no oraculo | - | - | - | custo_sem_dado_formal 10d determinou a rodada |
| 5 | P-05-3b | ARTEFATO | ACERTADO | G-03 | T0+23d | T0+33d | ALVO-62 | publico | convivencia kg/lb e alerta parlamentar: fato publico ja entregue, T0+6d | - | - | - | |
| 5 | P-05-3c | ARTEFATO | SEM-DADO | - | T0+23d | T0+33d | NOVO:relatorios-seguranca-pre-voo-unidades-e-indicadores | formal | relatorios sobre indicadores em branco: inexistentes; G-09 e do controle de manutencao | - | - | - | custo_sem_dado_formal 10d |
| 5 | P-05-3d | ARTEFATO | ACERTADO | G-05 | T0+23d | T0+33d | ALVO-49 | pessoa | segurança operacional = setor de seguranca de voo; tratamento dos relatos = revisao de relatos; Quando T0+5d | - | - | - | |
| 5 | P-05-4a | TESTE | SEM-DADO | - | T0+23d | T0+33d | NOVO:controle-positivo-barreira-unidade | teste | ficha com unidade impressa e segunda pessoa mudam condicao do D-13; oraculo sem resultado de ensaio da barreira | - | - | - | custo_sem_dado_teste 2d; precedente anexado |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+5d | T0+3d | T0+8d | sim |
| 2 | EV-02 | T0+6d | T0+3d | T0+8d | sim |
