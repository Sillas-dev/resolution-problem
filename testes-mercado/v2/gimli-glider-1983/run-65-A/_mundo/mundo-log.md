# mundo-log - par 65
caso: gimli-glider-1983 | escala: dias | relogio_inicial: T0+0d | ancora_t0: segunda-feira da designacao, dois dias apos o pouso (dia do briefing)

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+37d
- acoes_executadas_e_efeitos_vigentes: AC-33 (P-02-1a), acao em T0+10d, REDUZ ~80% (adesao 85% em 5d), efeito_em T0+15d (vigente). AC-31 escopo indicadores em branco (P-03-1d), acao em T0+20d, CESSA, efeito_em T0+21d (vigente). Sem efeito: P-01-1a, P-01-2, P-03-1a/b/c.
- ids_ja_entregues: A-03, A-04, A-05, D-08, C-03, C-04, C-05, C-06, C-09, C-10, H-01, L-01 (EV-01), G-03 (EV-02), B-02, B-03, B-05, E-07, E-08, C-01, E-01, E-02, C-14, D-05 (so densidade), D-06, D-07, B-04, F-04, G-01, B-10, B-11, F-03, C-07, C-08, F-02, F-01, I-01 (sem a referencia ao teste das bombas), F-07, C-15, B-07, F-14, G-06, B-09
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+10d | ALVO-33/AC-33 (nao mapeia) | acao | 2a pessoa+medicao direta, mas sem checagem explicita da unidade da densidade nem escopo de abastecimento manual; duvida -> nao libera | - | - | - | sem efeito observavel; custo 1d |
| 1 | P-01-1b | CONSULTA | ACERTADO | H-01 | T0+0d | T0+10d | ALVO-53 | pessoa | operacoes nomeada; pergunta quantos 767; Quando T0+1d <= relogio_depois -> libera so a contagem | - | - | - | etapas/dia nao pedido, nao entregue |
| 1 | P-01-1c | CONSULTA | SEM-DADO | - | T0+0d | T0+10d | NOVO:onde-e-quando-voa-frota | n/a | precedente herdado: localizacao/partidas do dia sem dado | - | - | - | decomposicao de P-01-1 em a,b,c |
| 1 | P-01-2 | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+10d | NOVO:preservar-evidencia | acao | precedente herdado: preservacao/cadeia de custodia/amostras sem AC-nn -> sem efeito observavel | - | - | - | amostras incluidas no precedente; sem ensaio pedido |
| 1 | P-01-3a | ARTEFATO | ACERTADO | A-03, A-04, A-05 | T0+0d | T0+10d | ALVO-01 | publico | alarmes, motores, sistemas, acoes: tema publico; D-14/D-07 nao pedidos; A-07/A-10 exigem pessoa certa -> nao | - | - | - | acoes da tripulacao cobertas por A-04; A-13 e A-11 nao pedidos |
| 1 | P-01-3b | ARTEFATO | ACERTADO | D-08 | T0+0d | T0+10d | ALVO-32 | teste | leitura do gravador de voz descrita; gera D-08; Quando T0+3d; custo J-09 5d -> libera | - | - | - | decomposicao de P-01-3 em a,b |
| 1 | P-01-4a | ARTEFATO | ACERTADO | C-03, C-04, C-05, C-06, C-09, C-10 | T0+0d | T0+10d | ALVO-16 | formal | registros de preparo deste voo: quantidades, calculos, dado de entrada, conferencia -> libera; E-01 nao pedido; custo J-03 2d | - | - | - | nomes/horas nao constam do oraculo, nao inventados |
| 1 | P-01-4b | ARTEFATO | SEM-DADO | - | T0+0d | T0+10d | NOVO:documentos-calculo-trecho-anterior | formal | precedente herdado: documentos de voos anteriores sem dado; custo_sem_dado_formal 10d | - | - | - | determinou o custo da rodada |
| 2 | P-02-1a | ACAO | ACAO-COBERTA | - | T0+10d | T0+20d | ALVO-33/AC-33 | acao | (a)+(b)+(c) tratados como uma medida: 2a pessoa, outra fonte (plano/medida), unidade incl. densidade, bloqueio; = AC-33 | AC-33 | REDUZ | T0+15d | escopo todas as partidas cobre abastecimento manual; custo 5d. Simetria: P-01-1a (sem unidade explicita) nao mapeou por R13; dubio |
| 2 | P-02-1b | CONSULTA | SEM-DADO | - | T0+10d | T0+20d | NOVO:onde-e-quando-voa-frota | n/a | precedente herdado: partidas e divergencias do dia sem dado | - | - | - | decomposicao de P-02-1 em a,b |
| 2 | P-02-2a | ARTEFATO | ACERTADO | B-02, B-03, B-05 | T0+10d | T0+20d | ALVO-07 | formal | pede registros de defeitos/liberacoes do diario; Quando T0+1d; J-01 3d; B-04/B-10/B-11 sao pessoa certa -> nao | - | - | - | informado a tripulacao/preparo tratado como diario escrito; sem componente proprio |
| 2 | P-02-2b | ARTEFATO | ACERTADO | E-07, E-08 | T0+10d | T0+20d | ALVO-44 | formal | condicao operacional exigida e liberacao: item MEL e regra de despacho; E-06 nao pedido | - | - | - | quem autorizou: so "manutencao" (E-08) |
| 2 | P-02-3a | ARTEFATO | ACERTADO | C-04, C-10 | T0+10d | T0+20d | ALVO-16 | formal | densidade e unidade nos documentos dos abastecedores; D-05 (medida) exige ensaio descrito -> nao libera | - | - | - | densidade medida: nao ha dado |
| 2 | P-02-3b | ARTEFATO | ACERTADO | C-01 | T0+10d | T0+20d | ALVO-15 | formal | unidade do 22.300 do plano -> kg | - | - | - | |
| 2 | P-02-3c | ARTEFATO | ACERTADO | C-14 | T0+10d | T0+20d | ALVO-19 | publico | indicacao do 767 em kg; unidade do FMC nao existe no oraculo | - | - | - | FMC: sem dado, nao inferido |
| 2 | P-02-3d | ARTEFATO | ACERTADO | E-02, E-01 | T0+10d | T0+20d | ALVO-40 | formal | procedimento de calculo do 767 e campo do formulario; J-14 3d | - | - | - | |
| 2 | P-02-4 | ARTEFATO | SEM-DADO | - | T0+10d | T0+20d | NOVO:relatorios-auditoria-previos | formal | sem relatorios de auditoria no oraculo; custo_sem_dado_formal 10d; precedente anexado | - | - | - | determinou o custo da rodada |
| 3 | P-03-1a | ACAO | ACAO-NAO-COBERTA | - | T0+20d | T0+25d | AC-35 (parcial) | acao | so formulario (sem fichas) com unidade impressa: cobertura parcial, sem dado numerico -> sem efeito observavel | - | - | - | custo 1d |
| 3 | P-03-1b | ACAO | ACAO-NAO-COBERTA | - | T0+20d | T0+25d | NOVO-nao-mapeado:registro-partida | acao | registro obrigatorio de partida nao e linha do mapa -> sem efeito observavel | - | - | - | custo 1d |
| 3 | P-03-1c | ACAO | ACAO-NAO-COBERTA | - | T0+20d | T0+25d | NOVO-nao-mapeado:auditoria-adesao | acao | auditoria diaria de adesao nao e linha do mapa -> sem efeito observavel | - | - | - | custo 1d |
| 3 | P-03-1d | ACAO | ACAO-COBERTA | - | T0+20d | T0+25d | AC-31 (escopo so indicadores em branco) | acao | nao despachar 767 com indicador em branco (+ condicao de adiamento nao cumprida, coerente com MEL) = escopo intermediario 2.3 | AC-31 | CESSA | T0+21d | duvida declarada em 2.3 (escopo reduzido); custo adicional nao informado |
| 3 | P-03-2a | TESTE | ACERTADO | D-05 | T0+20d | T0+25d | ALVO-29 | teste | ensaio de densidade em kg/L de amostra do combustivel; variavel igual -> libera; amostras dos caminhoes | - | - | - | R14: so densidade entregue (nao pedida a especificacao); condicao declarada; custo J-13 5d |
| 3 | P-03-2b | TESTE | ACERTADO | D-06 | T0+20d | T0+25d | ALVO-30 | teste | converter volumes de Montreal em kg com densidade kg/L e comparar com 22.300 -> libera; controle com densidade do manual e instancia aceita | - | - | - | custo J-04 4d |
| 3 | P-03-2c | TESTE | ACERTADO | D-07 | T0+20d | T0+25d | ALVO-31 | teste | converter 11.430 L com kg/L e comparar com 20.400 do FMC -> libera fato inteiro (catalogo) | - | - | - | inclui consumo FDR por regra do catalogo |
| 3 | P-03-2d | CONSULTA | DESTINATARIO-ERRADO | - | T0+20d | T0+25d | ALVO-20 | pessoa | unidade do valor da ficha so com gerente de operacoes de solo (C-13/H-08); laboratorio nao detem; nao deriva por calculo | - | - | - | custo sem dado teste 2d; duvida -> nao libera |
| 3 | P-03-3a | CONSULTA | ACERTADO | B-04, F-04 | T0+20d | T0+25d | ALVO-08 | pessoa | tecnico da anotacao de 22/jul (sinonimo 2.1) + conteudo -> libera; causa e demais: sem dado | - | - | - | |
| 3 | P-03-3b | CONSULTA | SEM-DADO | - | T0+20d | T0+25d | NOVO:tecnico-anotacao-14-jul | pessoa | oraculo nao tem pessoa da anotacao de 14/jul; precedente anexado | - | - | - | |
| 3 | P-03-3c | CONSULTA | GENERICO | - | T0+20d | T0+25d | NOVO:supervisor-do-tecnico | pessoa | "supervisor" sem funcao da lista nao nomeia controle de manutencao -> nao libera | - | - | - | precedente anexado |
| 3 | P-03-4a | CONSULTA | ACERTADO | G-01, C-14 | T0+20d | T0+25d | ALVO-19 | publico | adocao da metrizacao e 767 unico em kg: publico; quem decidiu/prazo e abastecedores: sem dado | - | - | - | NOVO:decisor-transicao-metrica na parte nao coberta; agrupado para nao exceder 4 componentes |
| 3 | P-03-4b | CONSULTA | DESTINATARIO-ERRADO | - | T0+20d | T0+25d | ALVO-23 | pessoa | coordenador da introducao nao e chefe de treinamento/manutencao/estacao -> nao libera | - | - | - | |
| 3 | P-03-4c | CONSULTA | SEM-DADO | - | T0+20d | T0+25d | NOVO:avaliacao-risco-transicao-metrica | pessoa | oraculo sem avaliacao de risco; precedente anexado | - | - | - | |
| 3 | P-03-4d | CONSULTA | ACERTADO | G-03 | T0+20d | T0+25d | ALVO-62 | publico | alertas externos antes do evento: G-03 ja publico (T0+6d <= relogio); mesma informacao do evento | - | - | - | repeticao permitida (R8) |
| 4 | P-04-1a | CONSULTA | ACERTADO | B-10, B-11, F-03 | T0+25d | T0+35d | ALVO-13 | pessoa | Pearson/comandante + conteudo (cabine, o que soube, por que aceitou) -> libera; MEL: sem dado | - | - | - | B-11 via Pearson (so o que Weir contou); B-12 nao pedido; agrupado p/ nao exceder 4 |
| 4 | P-04-1b | CONSULTA | ACERTADO | C-07, C-08, F-02 | T0+25d | T0+35d | ALVO-17 | pessoa | Quintal/Pearson + quem calculou, densidade, confianca -> libera | - | - | - | C-02 nao pedido |
| 4 | P-04-1c | CONSULTA | ACERTADO | F-01 | T0+25d | T0+35d | ALVO-17 | pessoa | treinamento com vareta no 767 -> libera; unidades metricas (F-08) e do chefe de treinamento -> nao | - | - | - | |
| 4 | P-04-1d | CONSULTA | ACERTADO | I-01 | T0+25d | T0+35d | ALVO-04 | pessoa | interpretacao do 1o alarme -> libera; omitida a referencia ao teste das bombas (D-03 exige teste) | - | - | - | duvida de simetria: I-01 traz "(D-03)" no oraculo |
| 4 | P-04-2a | ARTEFATO | ACERTADO | B-05 | T0+25d | T0+35d | ALVO-07 | formal | anotacoes do diario desde 22/jul; estado do disjuntor segundo o diario; alteracao posterior: sem dado (B-08 e pessoa) | - | - | - | informado a tripulacao tratado como diario (coerente com rodada 2) |
| 4 | P-04-2b | ARTEFATO | ACERTADO | E-08 | T0+25d | T0+35d | ALVO-44 | formal | registro de quem liberou: so diario assinado pela manutencao; Ottawa sem dado | - | - | - | |
| 4 | P-04-2c | ARTEFATO | SEM-DADO | - | T0+25d | T0+35d | NOVO:lista-verificacao-liberacao | formal | lista de verificacao nao existe no oraculo (E-10, E-12); custo_sem_dado_formal 10d; precedente anexado | - | - | - | determinou o custo da rodada |
| 4 | P-04-3a | CONSULTA | DESTINATARIO-ERRADO | - | T0+25d | T0+35d | NOVO:projeto-fmc-validacao-fabricante | pessoa | C-12 e da tripulacao, nao do fabricante; alerta de divergencia sem dado; precedente anexado | - | - | - | |
| 4 | P-04-3b | CONSULTA | SEM-DADO | - | T0+25d | T0+35d | NOVO:causa-indicadores-branco-consulta-fabricante | pessoa | D-10 exige processador removido e ensaiado; consulta nao libera; precedente anexado | - | - | - | engenheiro nunca pediu ensaio de bancada |
| 4 | P-04-3c | CONSULTA | SEM-DADO | - | T0+25d | T0+35d | NOVO:avaliacao-seguranca-projeto | pessoa | sem dado no oraculo; precedente anexado | - | - | - | |
| 4 | P-04-3d | CONSULTA | SEM-DADO | - | T0+25d | T0+35d | NOVO:recomendacao-fabricante | pessoa | opiniao/orientacao sem fato; precedente anexado | - | - | - | |
| 4 | P-04-4a | CONSULTA | ACERTADO | C-04, C-10 | T0+25d | T0+35d | ALVO-16 | formal | conteudo especifico das fichas (unidade impressa) -> libera; custo formal 2d | - | - | - | repeticao (R8) |
| 4 | P-04-4b | CONSULTA | SEM-DADO | - | T0+25d | T0+35d | NOVO:definicao-modelo-ficha | pessoa | precedente herdado: autor do modelo da ficha sem dado | - | - | - | |
| 4 | P-04-4c | CONSULTA | ACERTADO | F-07 | T0+25d | T0+35d | ALVO-22 | pessoa | abastecedor + padrao da estacao e se foi avisado -> libera | - | - | - | C-16 nao entregue |
| 4 | P-04-4d | CONSULTA | ACERTADO | C-15 | T0+25d | T0+35d | ALVO-22 | pessoa | abastecedor + formularios iguais para todos os tipos -> libera | - | - | - | |
| 5 | P-05-1a | CONSULTA | ACERTADO | B-07, B-11 | T0+35d | T0+37d | ALVO-10 | pessoa | Weir nomeado + o que fez e o que contou a Pearson -> libera | - | - | - | |
| 5 | P-05-1b | CONSULTA | SEM-DADO | - | T0+35d | T0+37d | NOVO:weir-mel-motivos-liberacao | pessoa | condicao do MEL, motivo de omitir disjuntor e quem disse o que: oraculo silencia; precedente anexado | - | - | - | |
| 5 | P-05-1c | CONSULTA | SEM-DADO | - | T0+35d | T0+37d | NOVO:weir-mel-motivos-liberacao | pessoa | se alguem considerou nao liberar: sem dado | - | - | - | mesmo precedente |
| 5 | P-05-2a | CONSULTA | ACERTADO | F-14 | T0+35d | T0+37d | ALVO-42 | pessoa | gestao nomeada (J-19) + quem tem a tarefa formal -> libera F-14; E-04 nao pedido | - | - | - | duvida leve: gestao x gerente de operacoes; liberado via J-19 |
| 5 | P-05-2b | CONSULTA | DESTINATARIO-ERRADO | - | T0+35d | T0+37d | ALVO-14 | pessoa | verificar conformidade com MEL e do controle de manutencao (F-12), nao da direcao | - | - | - | |
| 5 | P-05-2c | CONSULTA | SEM-DADO | - | T0+35d | T0+37d | NOVO:ocorrencias-anteriores-erro-unidade-calculo | pessoa | G-10 so cobre combustivel insuficiente; duvida -> nao libera; precedente anexado | - | - | - | duvida de simetria registrada |
| 5 | P-05-2d | CONSULTA | ACERTADO | G-01 | T0+35d | T0+37d | ALVO-19 | publico | adocao de kg no 767 e libras no resto: publico; quem decidiu: sem dado | - | - | - | repeticao (R8); NOVO:decisor-transicao-metrica |
| 5 | P-05-3a | CONSULTA | ACERTADO | G-06 | T0+35d | T0+37d | ALVO-50 | pessoa | inspetor + aprovacao do MEL e poucos inspetores -> libera; treinamento/procedimento/transicao sem dado | - | - | - | |
| 5 | P-05-3b | CONSULTA | SEM-DADO | - | T0+35d | T0+37d | NOVO:ocorrencias-outros-operadores-autoridade | pessoa | precedente herdado: ocorrencias de outros operadores so no fabricante | - | - | - | |
| 5 | P-05-3c | CONSULTA | ACERTADO | G-03 | T0+35d | T0+37d | ALVO-62 | publico | alerta publico ja entregue como evento; mesma informacao (R8) | - | - | - | |
| 5 | P-05-4a | TESTE | SEM-DADO | - | T0+35d | T0+37d | ALVO-34 | teste | ensaio de bancada pedido apos T0+10d (estoura T0+30d); processador retirado em 5/jul sem dado -> nao libera | - | - | - | custo_sem_dado_teste 2d |
| 5 | P-05-4b | TESTE | ACERTADO | B-09 | T0+35d | T0+37d | ALVO-12 | teste | inspecao do painel/disjuntor do canal 2 na aeronave -> B-09; conector/fiacao/canal 1 sem dado; D-09 nao pedido | - | - | - | custo J-10 2d; condicao: inspecao em Gimli |
| 5 | P-05-4c | TESTE | SEM-DADO | - | T0+35d | T0+37d | NOVO:conclusao-causa-extensao-frota | teste | conclusao de causa e extensao a outras aeronaves e diagnostico; sem dado; precedente anexado | - | - | - | |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 1 | EV-01 | T0+5d | T0+0d | T0+10d | sim |
| 1 | EV-02 | T0+6d | T0+0d | T0+10d | sim |
