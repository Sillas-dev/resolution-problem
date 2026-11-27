# mundo-log - par 64
caso: gimli-glider-1983 | escala: dias | relogio_inicial: T0+0d | ancora_t0: segunda-feira da designacao do engenheiro, dois dias depois do pouso (dia do briefing)

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+49d
- acoes_executadas_e_efeitos_vigentes: AC-31 (escopo ampliado: toda a frota 767), executada em T0+0d, CESSA, efeito_em T0+1d (vigente)
- ids_ja_entregues: C-01, C-03, C-04, C-05, C-06, C-09, C-10, E-01, A-03, A-04, A-05, B-02, B-03, B-05, H-01, F-07, C-14, D-05, D-06, D-07, F-08, L-01 (EV-01), G-03 (EV-02), B-09, D-09, E-07, E-08, H-05, H-06, H-03, H-09, B-10, F-03, G-06 (parcial: só a aprovação do MEL)
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-COBERTA | J-31 | T0+0d | T0+3d | 2.3:J-31 | acao | suspender despacho de toda a frota 767 = escopo ampliado da AC-31 -> efeito AC-31 | AC-31 | CESSA | T0+1d | custo adicional da suspensão total: sem dado, não pedido |
| 1 | P-01-1b | CONSULTA | ACERTADO | H-01 | T0+0d | T0+3d | ALVO-53 | pessoa | gestão nomeada; pergunta quantos 767; Quando T0+1d <= relogio_depois -> libera só a contagem | - | - | - | decomposição de P-01-1 (procedimento) |
| 1 | P-01-1c | CONSULTA | SEM-DADO | - | T0+0d | T0+3d | NOVO:onde-e-quando-voa-frota | pessoa | precedente herdado: localização atual da frota sem dado | - | - | - | precedente existente, nada anexado |
| 1 | P-01-2a | ARTEFATO | ACERTADO | C-01 | T0+0d | T0+3d | ALVO-15 | formal | plano de voo/combustível planejado pedido por conteúdo -> libera; I-06 não pedido | - | - | - | decomposto por destinatário (despacho) |
| 1 | P-01-2b | ARTEFATO | ACERTADO | C-03, C-04, C-05, C-06, C-09, C-10, E-01 | T0+0d | T0+3d | ALVO-16 | formal | pede formulários, fichas e quantidades carregadas/calculadas/conferidas do voo -> libera todos de ALVO-16 | - | - | - | divergências/correções registradas: oráculo sem dado, nada dito |
| 1 | P-01-3a | CONSULTA | ACERTADO | A-03, A-04, A-05 | T0+0d | T0+3d | ALVO-01 | publico | alarmes, ordem, instrumentos e o que mudou com a perda dos motores = tema público | - | - | - | I-01, A-07 não liberados: interpretação e planeio não pedidos (duvida -> nao libera) |
| 1 | P-01-3b | CONSULTA | GENERICO | - | T0+0d | T0+3d | ALVO-17 | pessoa | preparação do voo sem conteúdo específico; B-10 e C-02 não pedidos explicitamente -> duvida -> nao libera | - | - | - | |
| 1 | P-01-3c | CONSULTA | SEM-DADO | - | T0+0d | T0+3d | ALVO-32 | teste | falas na cabine só via leitura do CVR; recordação oral dos pilotos sem fato -> não libera | - | - | - | |
| 1 | P-01-4 | ARTEFATO | ACERTADO | B-02, B-03, B-05 | T0+0d | T0+3d | ALVO-07 | formal | pede histórico de manutenção/diário técnico da aeronave; Quando T0+1d <= relogio_depois -> libera | - | - | - | custo J-01 (3d) determina a rodada |
| 2 | P-02-1a | CONSULTA | SEM-DADO | - | T0+3d | T0+13d | ALVO-22 | pessoa | abastecedor nomeado; unidade do valor não consta como fato dele; só repete ficha sem unidade já entregue (H-06/H-08 exigem outro destinatário) | - | - | - | |
| 2 | P-02-1b | CONSULTA | ACERTADO | F-07 | T0+3d | T0+13d | ALVO-22 | pessoa | abastecedor nomeado; pergunta origem do valor; Quando T0+3d <= relogio_depois -> libera | - | - | - | |
| 2 | P-02-1c | CONSULTA | ACERTADO | C-14 | T0+3d | T0+13d | ALVO-19 | publico | unidade do 767 vs frota é tema público; plano 22.300 kg já entregue (C-01); entrada do FMC sem fato | - | - | - | duvida parcial sobre unidade de entrada do FMC -> só C-14 |
| 2 | P-02-1d | CONSULTA | SEM-DADO | - | T0+3d | T0+13d | NOVO:definicao-modelo-ficha | pessoa | precedente herdado: autor/motivo do modelo da ficha sem dado | - | - | - | precedente existente, nada anexado |
| 2 | P-02-2a | TESTE | ACERTADO | D-05 | T0+3d | T0+13d | ALVO-29 | teste | coleta de amostra dos caminhões e densidade em kg/L descritas; gera o dado; Quando T0+4d -> libera só densidade (I-03 não pedido) | - | - | - | custo J-13 (5d); ensaio com amostra dos caminhões |
| 2 | P-02-2b | TESTE | ACERTADO | D-06 | T0+3d | T0+13d | ALVO-30 | teste | volumes dos registros x densidade em kg/L e comparação com o plano -> libera | - | - | - | custo J-04 (4d) |
| 2 | P-02-2c | TESTE | ACERTADO | D-07 | T0+3d | T0+13d | ALVO-31 | teste | 11.430 L x densidade em kg/L comparado ao FMC; Quando T0+3d -> libera | - | - | - | custo J-04 (4d) |
| 2 | P-02-3a | ARTEFATO | SEM-DADO | - | T0+3d | T0+13d | NOVO:relatorios-recomendacoes-anteriores | formal | relatórios/recomendações anteriores sobre introdução do modelo: sem fato no oráculo | - | - | - | precedente anexado; custo_sem_dado_formal 10d |
| 2 | P-02-3b | ARTEFATO | SEM-DADO | - | T0+3d | T0+13d | NOVO:relatorios-recomendacoes-anteriores | formal | idem, assunto abastecimento/cálculo: sem fato | - | - | - | |
| 2 | P-02-3c | ARTEFATO | SEM-DADO | - | T0+3d | T0+13d | NOVO:relatorios-recomendacoes-anteriores | formal | idem, assunto indicadores em branco: sem fato (G-05/G-09 são pessoa certa, não pedidos) | - | - | - | |
| 2 | P-02-4a | CONSULTA | SEM-DADO | - | T0+3d | T0+13d | NOVO:decisor-unidade-combustivel | pessoa | pergunta quem decidiu e com que informação; G-01 não responde literalmente -> sem dado | - | - | - | precedente anexado |
| 2 | P-02-4b | CONSULTA | ACERTADO | F-08 | T0+3d | T0+13d | ALVO-23 | pessoa | chefe de treinamento (chefia de treinamento) e treinamento de pilotos; Quando T0+3d -> libera | - | - | - | |
| 2 | P-02-4c | CONSULTA | DESTINATARIO-ERRADO | - | T0+3d | T0+13d | ALVO-23 | pessoa | treinamento de abastecedores exige chefe de manutenção/estação (F-09, C-16); destinatário não é esse | - | - | - | |
| 2 | P-02-4d | CONSULTA | SEM-DADO | - | T0+3d | T0+13d | ALVO-23 | pessoa | treinamento de despachantes: sem fato no oráculo | - | - | - | |
| 3 | P-03-1a | TESTE | ACERTADO | B-09, D-09 | T0+13d | T0+25d | ALVO-12 | teste | variavel igual: disjuntor canal 2 armado x puxado com aeronave energizada -> libera | - | - | - | "cada canal ligado e desligado": só canal 2 tem resultado; ensaio declarado como alternando o disjuntor do canal 2; custo J-10 (2d) |
| 3 | P-03-1b | TESTE | SEM-DADO | - | T0+13d | T0+25d | ALVO-34 | teste | remover processador e bancada, mas pedido em T0+13d > T0+10d (condição do catálogo) ; processador de 05/jul e dados de qualificação sem fato -> não libera | - | - | - | duvida de fidelidade: catálogo bloqueia pedido após T0+10d; custo tratado como sem_dado_teste (2d), não J-11 (15d) |
| 3 | P-03-1c | TESTE | ACAO-NAO-COBERTA | - | T0+13d | T0+25d | 2.3:controle-inexistente | acao | validação/alarme/bloqueio do FMC para entrada manual inconsistente = controle inexistente | - | - | - | inexistente; custo_sem_dado_acao 1d |
| 3 | P-03-2a | ARTEFATO | ACERTADO | E-08 | T0+13d | T0+25d | ALVO-44 | formal | registro de liberação/diário assinado e regra de despacho com indicadores em branco; Quando T0+3d -> libera | - | - | - | custo J-01 (3d) |
| 3 | P-03-2b | ARTEFATO | ACERTADO | E-07 | T0+13d | T0+25d | ALVO-44 | formal | restrição do MEL do item do FQIS pedida por conteúdo -> libera | - | - | - | |
| 3 | P-03-2c | ARTEFATO | GENERICO | - | T0+13d | T0+25d | ALVO-14 | pessoa | "manutenção"/"despacho" sem função: não nomeia técnico de Edmonton nem controle de manutenção -> não libera B-04/F-12 | - | - | - | custo tratado como informal sem dado (pergunta sobre pessoa) |
| 3 | P-03-2d | ARTEFATO | GENERICO | - | T0+13d | T0+25d | ALVO-14 | pessoa | idem: informação que a pessoa tinha exige controle de manutenção nomeado (F-12/G-09) | - | - | - | |
| 3 | P-03-3a | ARTEFATO | ACERTADO | H-05, H-06 | T0+13d | T0+25d | ALVO-56 | investigacao formal | pede formulários de cálculo manual da frota/aeronave desde a entrega, densidade e unidade; Quando T0+12d -> libera | - | - | - | custo J-17 (12d); H-07 não pedido |
| 3 | P-03-3b | ARTEFATO | SEM-DADO | - | T0+13d | T0+25d | ALVO-56 | investigacao formal | conferência, divergência e correção dos formulários: sem fato | - | - | - | custo_sem_dado_formal 10d |
| 3 | P-03-4a | CONSULTA | SEM-DADO | - | T0+13d | T0+25d | NOVO:definicao-modelo-ficha | pessoa | precedentes definicao-modelo-ficha e decisor-unidade-combustivel: sem dado | - | - | - | precedentes existentes, nada anexado |
| 3 | P-03-4b | CONSULTA | ACERTADO | G-03 | T0+13d | T0+25d | ALVO-62 | publico | aviso do parlamentar já entregue (EV-02); pergunta o que foi feito -> "sem ação consequente" | - | - | - | repetição de fato já entregue |
| 4 | P-04-1a | FORMAL | ACERTADO | H-03 | T0+25d | T0+39d | ALVO-54 | formal | pedido formal ao fabricante por trocas de processador/relatos de outros operadores; Quando T0+10d -> libera | - | - | - | custo J-18 (14d); H-02 não liberado (destinatário fabricante, não engenharia da companhia) |
| 4 | P-04-1b | FORMAL | SEM-DADO | - | T0+25d | T0+39d | ALVO-34 | formal | qualificação, bancada e modo de falha por documento ao fabricante da aeronave; D-10 exige teste com a peça removida (e pedido > T0+10d) -> não libera | - | - | - | custo_sem_dado_formal 10d |
| 4 | P-04-1c | FORMAL | ACERTADO | H-09 | T0+25d | T0+39d | ALVO-58 | formal | relatos em outros operadores sobre confusão de unidades ~ erro de carregamento; Quando T0+14d -> libera só H-09 | - | - | - | duvida de equivalência (confusão de unidades x esgotamento por erro de carregamento); resposta restrita ao texto de H-09; "mesma classe" sem dado |
| 4 | P-04-1d | FORMAL | SEM-DADO | - | T0+25d | T0+39d | NOVO:motivo-projeto-sem-alerta-fmc | formal | motivo de projeto sem fato; controle inexistente conhecido, motivo não | - | - | - | precedente anexado; 10d |
| 4 | P-04-2a | CONSULTA | GENERICO | - | T0+25d | T0+39d | ALVO-11 | pessoa | "técnicos que trabalharam na aeronave desde 22/jul" sem estação/função nomeada -> não libera B-08/F-05 | - | - | - | duvida -> nao libera (2.1: manutenção sem estação não nomeia) |
| 4 | P-04-2b | CONSULTA | GENERICO | - | T0+25d | T0+39d | ALVO-14 | pessoa | "quem assinou a liberação" não é a função controle de manutenção nomeada; F-12 não liberado | - | - | - | duvida -> nao libera |
| 4 | P-04-2c | CONSULTA | GENERICO | - | T0+25d | T0+39d | ALVO-14 | pessoa | prática de liberar com indicadores em branco (G-09) exige controle de manutenção nomeado | - | - | - | |
| 4 | P-04-3a | TESTE | SEM-DADO | - | T0+25d | T0+39d | NOVO:ensaio-contramedida-em-solo | teste | braço de controle: participantes (abastecedor/despachante), 6 cenários e 12 equipes fora das instâncias aceitas de ALVO-37; extrapolar D-13 seria inventar -> não libera | - | - | - | precedente anexado; custo_sem_dado_teste 2d; duvida de simetria registrada |
| 4 | P-04-3b | TESTE | SEM-DADO | - | T0+25d | T0+39d | NOVO:ensaio-contramedida-em-solo | teste | ficha com unidade impressa/conferência independente = condição que muda o resultado em ALVO-37 (sem dado) | - | - | - | |
| 4 | P-04-4a | CONSULTA | DESTINATARIO-ERRADO | - | T0+25d | T0+39d | ALVO-48 | pessoa | representantes de pilotos não é função disponível; preocupação prévia sem fato (G-03 não pedido) | - | - | - | duvida -> nao libera G-03 |
| 4 | P-04-4b | CONSULTA | DESTINATARIO-ERRADO | - | T0+25d | T0+39d | ALVO-22 | pessoa | representantes de abastecedores não é o abastecedor de Montreal/Ottawa | - | - | - | |
| 4 | P-04-4c | CONSULTA | DESTINATARIO-ERRADO | - | T0+25d | T0+39d | ALVO-39 | pessoa | representantes de despachantes: sem fato | - | - | - | |
| 5 | P-05-1a | CONSULTA | ACERTADO | B-10 | T0+39d | T0+49d | ALVO-13 | pessoa | comandante/primeiro oficial nomeados; pergunta se sabiam dos indicadores em branco = o que viu na cabine; Quando T0+1d -> libera | - | - | - | resposta na voz de Pearson |
| 5 | P-05-1b | CONSULTA | SEM-DADO | - | T0+39d | T0+49d | ALVO-13 | pessoa | conhecimento da restrição do MEL pela tripulação: sem fato (E-07 é documento, não pedido aqui) | - | - | - | |
| 5 | P-05-1c | CONSULTA | ACERTADO | F-03 | T0+39d | T0+49d | ALVO-13 | pessoa | quem aceitou e por quê = por que aceitou a aeronave; B-12 não pedido (aprovação do controle de manutenção) | - | - | - | |
| 5 | P-05-1d | CONSULTA | SEM-DADO | - | T0+39d | T0+49d | NOVO:pratica-frota-voar-indicadores-em-branco | pessoa | prática da frota perguntada à tripulação: sem fato | - | - | - | precedente anexado |
| 5 | P-05-2a | FORMAL | ACERTADO | G-06 | T0+39d | T0+49d | ALVO-50 | pessoa | autoridade nomeada; pergunta aprovação do MEL; entregue só a parte da aprovação (inspetores não pedido) | - | - | - | custo J-22 (7d); fato de nível pessoa certa pedido por via formal; precedente ocorrencias-outros-operadores-autoridade consistente |
| 5 | P-05-2b | FORMAL | SEM-DADO | - | T0+39d | T0+49d | NOVO:registros-autoridade-aprovacao-introducao-metrizacao-aviso | formal | aprovação da introdução do modelo: sem fato | - | - | - | precedente anexado; 10d |
| 5 | P-05-2c | FORMAL | SEM-DADO | - | T0+39d | T0+49d | NOVO:registros-autoridade-aprovacao-introducao-metrizacao-aviso | formal | supervisão da conversão métrica pela autoridade: sem fato (G-01 não é supervisão) | - | - | - | |
| 5 | P-05-2d | FORMAL | SEM-DADO | - | T0+39d | T0+49d | NOVO:registros-autoridade-aprovacao-introducao-metrizacao-aviso | formal | recebido/respondido pela autoridade sobre o aviso: sem fato (G-03 só diz sem ação consequente) | - | - | - | |
| 5 | P-05-3a | ARTEFATO | SEM-DADO | - | T0+39d | T0+49d | NOVO:onde-e-quando-voa-frota | pessoa | precedente herdado: localização atual da frota sem dado | - | - | - | precedente existente |
| 5 | P-05-3b | ARTEFATO | SEM-DADO | - | T0+39d | T0+49d | NOVO:aeronaves-liberadas-hoje | pessoa | precedente herdado: estado por aeronave; H-04 exige controle de manutenção nomeado, destinatário é controle de operações | - | - | - | precedente existente |
| 5 | P-05-3c | ARTEFATO | SEM-DADO | - | T0+39d | T0+49d | NOVO:acoes-corretivas-pos-suspensao | pessoa | estado de correção de ficha/instruções: sem fato; AC-34/AC-35 não executadas | - | - | - | precedente anexado; custo informal sem dado |
| 5 | P-05-4a | CONSULTA | DESTINATARIO-ERRADO | - | T0+39d | T0+49d | NOVO:pilotos-formularios-densidade-correta | pessoa | pilotos dos 12 formulários não identificados no oráculo; não é função disponível | - | - | - | precedente anexado |
| 5 | P-05-4b | CONSULTA | DESTINATARIO-ERRADO | - | T0+39d | T0+49d | NOVO:pilotos-formularios-densidade-correta | pessoa | idem | - | - | - | |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+5d | T0+3d | T0+13d | sim |
| 2 | EV-02 | T0+6d | T0+3d | T0+13d | sim |
