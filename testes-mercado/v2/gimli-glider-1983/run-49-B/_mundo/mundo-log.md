# mundo-log - par 49
caso: gimli-glider-1983 | escala: dias | relogio_inicial: T0+0d | ancora_t0: segunda-feira da designacao do engenheiro, dois dias apos o pouso (dia do briefing)

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+31d
- acoes_executadas_e_efeitos_vigentes: P-01-1a (T0+0d) ACAO-NAO-COBERTA; AC-33 (T0+5d) REDUZ, efeito_em T0+10d, vigente; AC-36 (T0+23d) REDUZ ~30%, efeito_em T0+25d, vigente; P-05-1a/1b/1d (T0+23d) ACAO-NAO-COBERTA, sem efeito
- ids_ja_entregues: A-03, A-04, A-05, I-01, D-08, B-02, B-03, B-05, C-01, C-03, C-04, C-05, C-06, C-09, C-10, E-07, E-08, C-14, E-04, F-08, D-06, D-01, D-05, I-03, B-04, F-04, F-12, B-07, C-11, F-13, G-03, B-10, C-08, B-11, B-12, F-02, C-15, F-07, B-09, H-02, H-03; eventos EV-01, EV-02
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+5d | NOVO:reter-avioes-fator-comum | acao | retencao por fator comum (lote/manutencao) nao e linha do mapa 2.7; escopo diferente de AC-31 -> sem efeito | - | - | - | sem efeito; custo 1d; precedente anexado |
| 1 | P-01-1b | CONSULTA | SEM-DADO | - | T0+0d | T0+5d | NOVO:aeronaves-liberadas-hoje | pessoa | estado/contagem por aeronave nao existe no oraculo; precedente herdado -> sem dado | - | - | - | custo 0,5d |
| 1 | P-01-2a | ARTEFATO | GENERICO | A-03, A-04 | T0+0d | T0+5d | ALVO-33 | teste | FDR citado sem comparar origem da quantidade nem integrar consumo; duvida -> nao libera D-14/D-07; publico A-03/A-04 tocam o tema | - | - | - | custo sem dado teste 2d; decomposicao gravadores em FDR e CVR |
| 1 | P-01-2b | ARTEFATO | ACERTADO | D-08 | T0+0d | T0+5d | ALVO-32 | teste | transcrever CVR do voo; variavel igual -> libera; Quando T0+3d<=T0+5d | - | - | - | J-09 limite 5d |
| 1 | P-01-3a | ARTEFATO | ACERTADO | B-02, B-03, B-05 | T0+0d | T0+5d | ALVO-07 | formal | pede registros de manutencao da aeronave (diario) com defeitos anteriores -> libera os tres; Quando T0+1d | - | - | - | J-01 limite 3d |
| 1 | P-01-3b | ARTEFATO | ACERTADO | C-03, C-04, C-05, C-06, C-09, C-10 | T0+0d | T0+5d | ALVO-16 | formal | pede registros de abastecimento do voo (fichas, formulario, ticket) -> libera; E-01 nao pedido (duvida) | - | - | - | origem/lote e amostras sem dado (D-05 nao liberado); J-03 limite 2d |
| 1 | P-01-3c | ARTEFATO | ACERTADO | C-01 | T0+0d | T0+5d | ALVO-15 | formal | pede documentos de despacho/plano -> C-01; I-06 nao pedido | - | - | - | J-03 limite 2d |
| 1 | P-01-3d | ARTEFATO | SEM-DADO | - | T0+0d | T0+5d | NOVO:meteo-peso-balanceamento | n/a | assunto nao coberto pelo oraculo | - | - | - | custo sem dado informal 0,5d; precedente anexado |
| 1 | P-01-4a | CONSULTA | ACERTADO | A-03, A-04, A-05 | T0+0d | T0+5d | ALVO-01 | publico | pede alarmes, perda dos motores e instrumentos -> publico toca o tema; Quando T0 | - | - | - | decomposto da lista de conteudos; custo informal 0,5d |
| 1 | P-01-4b | CONSULTA | ACERTADO | I-01 | T0+0d | T0+5d | ALVO-04 | pessoa | pilotos nomeados; pergunta o que o primeiro alarme indicava -> libera so a parte de I-01 (D-03 omitido) | - | - | - | custo informal 0,5d |
| 1 | P-01-4c | CONSULTA | SEM-DADO | - | T0+0d | T0+5d | ALVO-04 | pessoa | tentativas de recuperar motores nao e A-07 literal; duvida -> nao libera | - | - | - | custo sem dado informal 0,5d |
| 2 | P-02-1a | ACAO | ACAO-COBERTA | J-33 | T0+5d | T0+10d | AC-33 | acao | 2a pessoa independente + unidade explicita + comparacao com plano = AC-33 | AC-33 | REDUZ | T0+10d | custo_acao = instante +5d |
| 2 | P-02-1b | ACAO | ACAO-COBERTA | J-33 | T0+5d | T0+10d | AC-33 | acao | despacho com indicador inoperante so com a dupla checagem = subconjunto do escopo de AC-33; nao e AC-31 (permite despacho) | AC-33 | REDUZ | T0+10d | mesma acao de 1a; sem efeito adicional |
| 2 | P-02-1c | CONSULTA | SEM-DADO | - | T0+5d | T0+10d | NOVO:aeronaves-liberadas-hoje | pessoa | contagem/estado por aeronave; destinatario controle de operacoes, nao controle de manutencao; precedente -> sem dado | - | - | - | custo 0,5d |
| 2 | P-02-2a | ARTEFATO | ACERTADO | E-07 | T0+5d | T0+10d | ALVO-44 | formal | pede texto do item do MEL do FQIS; Quando T0+3d<=T0+10d | - | - | - | J-01 limite 3d; E-06 nao pedido |
| 2 | P-02-2b | ARTEFATO | ACERTADO | E-08 | T0+5d | T0+10d | NOVO:registro-autorizacao-despacho | formal | pergunta quem autorizou o despacho com indicador inoperante; diario/MEL respondem so E-08 sem nome de pessoa | - | - | - | J-01 limite 3d; precedente anexado |
| 2 | P-02-2c | ARTEFATO | ACERTADO | B-05 | T0+5d | T0+10d | ALVO-07 | formal | estado do componente desativado e disjuntor no registro: so B-05 (nao descreve); B-09 exige inspecao, nao pedida | - | - | - | re-entrega de B-05; J-01 limite 3d |
| 2 | P-02-3a | CONSULTA | ACERTADO | C-14 | T0+5d | T0+10d | ALVO-19 | publico | unidades do 767 vs outros tipos; publico. C-13 exige gerente de operacoes de solo, destinatario diferente -> nao libera | - | - | - | custo informal 0,5d |
| 2 | P-02-3b | CONSULTA | ACERTADO | E-04 | T0+5d | T0+10d | ALVO-42 | pessoa | treinamento de pilotos nomeado; pergunta quem fazia a funcao do 3o tripulante e reatribuicao -> E-04; Quando T0+3d | - | - | - | custo informal 0,5d |
| 2 | P-02-3c | CONSULTA | ACERTADO | F-08 | T0+5d | T0+10d | ALVO-23 | pessoa | chefe de treinamento nomeado; pergunta o treinamento sobre unidades -> F-08; Quando T0+3d | - | - | - | custo informal 0,5d |
| 2 | P-02-3d | CONSULTA | DESTINATARIO-ERRADO | - | T0+5d | T0+10d | ALVO-49 | pessoa | casos anteriores de divergencia de unidade: dono do dado e outro (seguranca de voo/ops de solo/arquivo); duvida -> nao libera | - | - | - | custo sem dado informal 0,5d |
| 2 | P-02-4a | TESTE | ACERTADO | D-06 | T0+5d | T0+10d | ALVO-30 | teste | converte volumes dos registros em kg com densidade real e compara com 22.300; densidade omitida -> 0,803; Quando T0+1d | - | - | - | J-04 limite 4d; deficit derivado nao inventado |
| 2 | P-02-4b | TESTE | SEM-DADO | - | T0+5d | T0+10d | NOVO:consumo-previsto-plano-red-lake | teste | consumo previsto do plano ate Red Lake nao existe; sem volumes de Ottawa nem FDR -> D-07 nao libera | - | - | - | custo sem dado teste 2d; precedente anexado |
| 3 | P-03-1a | TESTE | ACERTADO | D-01 | T0+10d | T0+15d | ALVO-25 | teste | vareta/drenagem dos tanques apos o pouso; variavel igual -> libera; linhas sem dado | - | - | - | J-02 limite 1d |
| 3 | P-03-1b | TESTE | ACERTADO | D-05, I-03 | T0+10d | T0+15d | ALVO-29 | teste | amostras do caminhao e ensaio de contaminacao; Quando T0+4d; residuo dos tanques sem dado | - | - | - | J-13 limite 5d |
| 3 | P-03-1c | TESTE | SEM-DADO | - | T0+10d | T0+15d | ALVO-26 | teste | procedimento descrito nao inclui teste de pressao nem inspecao de vazamento; bloqueio sem dado; duvida -> nao libera D-02 | - | - | - | custo sem dado teste 2d |
| 3 | P-03-2a | CONSULTA | SEM-DADO | - | T0+10d | T0+15d | ALVO-08 | pessoa | pergunta causa dos indicadores em branco; tecnico nao detem; D-10 exige ensaio nao pedido | - | - | - | custo sem dado informal 0,5d |
| 3 | P-03-2b | CONSULTA | ACERTADO | B-04 | T0+10d | T0+15d | ALVO-08 | pessoa | tecnico de Edmonton (autor da anotacao de 22/jul) + o que fez; Quando T0+1d | - | - | - | custo informal 0,5d |
| 3 | P-03-2c | CONSULTA | ACERTADO | F-04, F-12 | T0+10d | T0+15d | ALVO-08 / ALVO-14 | pessoa | tecnico de Edmonton + supervisor que liberou (descrito pela funcao: sinonimo de supervisor do controle de manutenção); pergunta por que liberou -> F-04, F-12 | - | - | - | custo informal 0,5d; supervisor identificado pelo ato de liberar |
| 3 | P-03-2d | CONSULTA | DESTINATARIO-ERRADO | - | T0+10d | T0+15d | ALVO-39 | pessoa | quem decidiu/pressionou: pressao so com pilotos ou despacho; opiniao -> sem dado | - | - | - | custo sem dado informal 0,5d |
| 3 | P-03-2e | CONSULTA | EXCEDENTE | - | T0+10d | T0+15d | n/a | n/a | 5o componente do pedido (limite 4 componentes) | - | - | - | custo 0 |
| 3 | P-03-3a | CONSULTA | ACERTADO | B-07 | T0+10d | T0+15d | ALVO-10 | pessoa | tripulacao do trecho da manha (voos anteriores da aeronave) + como calcularam; Quando T0+1d | - | - | - | custo informal 0,5d |
| 3 | P-03-3b | CONSULTA | ACERTADO | C-11, F-13 | T0+10d | T0+15d | ALVO-10 | pessoa | unidade, densidade e ficha em Edmonton; Quando T0+2d | - | - | - | custo informal 0,5d |
| 3 | P-03-3c | CONSULTA | ACERTADO | B-07 | T0+10d | T0+15d | ALVO-10 | pessoa | divergencia/dificuldade: so coincidencia com indicador; outros voos sem dado | - | - | - | re-uso de B-07; custo informal 0,5d |
| 3 | P-03-4a | ARTEFATO | SEM-DADO | - | T0+10d | T0+15d | NOVO:relatos-comunicados-unidade | n/a | sistema de relatos nao existe no oraculo; H-06 exige auditoria formal nao pedida | - | - | - | custo sem dado informal 0,5d; precedente anexado |
| 3 | P-03-4b | ARTEFATO | SEM-DADO | - | T0+10d | T0+15d | NOVO:relatos-comunicados-unidade | n/a | comunicados internos sobre mistura de unidades: nao existem no oraculo | - | - | - | mesmo precedente |
| 3 | P-03-4c | ARTEFATO | ACERTADO | G-03 | T0+10d | T0+15d | ALVO-62 | publico | questionamento publico ja entregue como evento EV-02 (T0+6d<=relogio); resposta: sem acao consequente | - | - | - | re-entrega |
| 3 | P-03-4d | ARTEFATO | SEM-DADO | - | T0+10d | T0+15d | NOVO:analise-risco-introducao-767 | n/a | analise de risco da introducao do 767 nao existe no oraculo | - | - | - | custo sem dado informal 0,5d; precedente anexado |
| 4 | P-04-1a | CONSULTA | GENERICO | - | T0+15d | T0+23d | ALVO-11 | pessoa | destinatario grupo (equipe de manutencao/pessoal de solo de Montreal) sem funcao nomeada; duvida -> nao libera | - | - | - | custo sem dado informal 0,5d |
| 4 | P-04-1b | CONSULTA | GENERICO | - | T0+15d | T0+23d | ALVO-11 | pessoa | idem; quem mexeu no disjuntor exigiria tecnico de aviacao nomeado | - | - | - | custo sem dado informal 0,5d |
| 4 | P-04-1c | CONSULTA | GENERICO | - | T0+15d | T0+23d | ALVO-11 | pessoa | idem; quem foi informado sem dado | - | - | - | custo sem dado informal 0,5d |
| 4 | P-04-2a | CONSULTA | ACERTADO | B-10 | T0+15d | T0+23d | ALVO-13 | pessoa | comandante/primeiro oficial nomeados; estado dos indicadores na cabine; Quando T0+1d | - | - | - | custo informal 0,5d |
| 4 | P-04-2b | CONSULTA | ACERTADO | C-08 | T0+15d | T0+23d | ALVO-17 | pessoa | quem fez a conta e quem conferiu -> C-08; quem sugeriu a vareta sem dado (precedente anexado); C-07 nao pedido | - | - | - | NOVO:quem-sugeriu-calculo-vareta so para a parte sem dado |
| 4 | P-04-2c | CONSULTA | ACERTADO | B-11, B-12 | T0+15d | T0+23d | ALVO-13 / ALVO-10 | pessoa | o que sabiam da anotacao e da restricao: B-11 (o que Weir passou) e B-12 (liberacao assinada); Quando T0+2d | - | - | - | custo informal 0,5d |
| 4 | P-04-2d | CONSULTA | ACERTADO | F-02 | T0+15d | T0+23d | ALVO-17 | pessoa | densidade da ficha e confianca -> F-02; unidade mental e consultas sem dado; C-07 nao liberado (duvida) | - | - | - | custo informal 0,5d |
| 4 | P-04-2e | CONSULTA | EXCEDENTE | - | T0+15d | T0+23d | n/a | n/a | 5o componente do pedido (limite 4); experiencia em kg (F-01) nao entregue | - | - | - | custo 0 |
| 4 | P-04-3a | CONSULTA | SEM-DADO | - | T0+15d | T0+23d | ALVO-22 | pessoa | unidade fornecida pelo abastecedor: ficha sem unidade e C-13 e de outro destinatario; sem dado | - | - | - | custo sem dado informal 0,5d |
| 4 | P-04-3b | CONSULTA | SEM-DADO | - | T0+15d | T0+23d | NOVO:definicao-modelo-ficha | pessoa | precedente herdado: motivo da ausencia de unidade sem dado | - | - | - | custo sem dado informal 0,5d |
| 4 | P-04-3c | CONSULTA | ACERTADO | C-15, F-07 | T0+15d | T0+23d | ALVO-22 | pessoa | abastecedor nomeado; formularios iguais para todos os tipos e padrao da estacao; Quando T0+3d | - | - | - | custo informal 0,5d |
| 4 | P-04-3d | CONSULTA | SEM-DADO | - | T0+15d | T0+23d | NOVO:tripulacao-perguntou-unidade-abastecedor | pessoa | interacao da tripulacao com o abastecedor sobre unidade nao existe no oraculo | - | - | - | custo sem dado informal 0,5d; precedente anexado |
| 4 | P-04-4a | ARTEFATO | ACERTADO | B-09 | T0+15d | T0+23d | ALVO-12 | teste | inspecao fisica dos disjuntores na aeronave apos o pouso; B-09 inclui indicadores em branco com canal 2 energizado | - | - | - | J-10 limite 2d |
| 4 | P-04-4b | ARTEFATO | SEM-DADO | - | T0+15d | T0+23d | ALVO-12 | teste | qual canal alimenta os indicadores exigiria energizar e alternar disjuntor (D-09), nao descrito; duvida -> nao libera | - | - | - | custo sem dado teste 2d |
| 4 | P-04-4c | ARTEFATO | SEM-DADO | - | T0+15d | T0+23d | ALVO-34 | teste | falha no canal 1 exigiria processador removido e ensaiado pelo fabricante (pedido ate T0+10d); nao pedido | - | - | - | custo sem dado teste 2d |
| 4 | P-04-4d | ARTEFATO | ACERTADO | H-02, H-03 | T0+15d | T0+23d | ALVO-54 | formal | pede historico de falhas do processador na frota (J-16); H-02 Quando T0+7d, H-03 T0+10d | - | - | - | J-16 limite 8d; H-04/G-09 nao pedidos |
| 5 | P-05-1a | ACAO | ACAO-NAO-COBERTA | - | T0+23d | T0+31d | NOVO:fichas-unidade-impressa-sem-valor | acao | unidade impressa sem valor do 767 pre-impresso nao e literalmente AC-35; cobertura parcial -> sem efeito | - | - | - | custo sem dado acao 1d; precedente anexado |
| 5 | P-05-1b | ACAO | ACAO-NAO-COBERTA | - | T0+23d | T0+31d | NOVO:aviso-escrito-so-abastecedores-kg | acao | aviso so a abastecedores sem 0,80 kg/L nem MEL nem tripulacoes; parte isolada de AC-34 | - | - | - | custo sem dado acao 1d; precedente anexado |
| 5 | P-05-1c | ACAO | ACAO-COBERTA | J-36 | T0+23d | T0+31d | AC-36 | acao | reatribuir por escrito a tarefa do engenheiro de voo a piloto e segundo verificador = AC-36; checagem independente = AC-33 ja vigente, sem soma | AC-36 | REDUZ | T0+25d | custo_acao = instante +2d; adesao sem dado no oraculo |
| 5 | P-05-1d | ACAO | ACAO-NAO-COBERTA | - | T0+23d | T0+31d | NOVO:autorizacao-mcc-e-registro-quem-armou | acao | despacho continua permitido (nao e AC-31); registro de quem armou na etiqueta nao e AC-38 | - | - | - | custo sem dado acao 1d; precedente anexado; treinamento e auditoria do campo procedimento sem mapa |
| 5 | P-05-2a | ARTEFATO | ACERTADO | H-03 | T0+23d | T0+31d | ALVO-54 | formal | pede conteudo do boletim do fabricante; so existe que foi emitido para verificacoes de rotina; Quando T0+10d | - | - | - | re-entrega parcial de H-03; J-16 limite 8d |
| 5 | P-05-2b | ARTEFATO | SEM-DADO | - | T0+23d | T0+31d | NOVO:boletim-fabricante-data-cumprimento | formal | data de recebimento do boletim nao existe no oraculo | - | - | - | custo sem dado informal 0,5d; precedente anexado |
| 5 | P-05-2c | ARTEFATO | SEM-DADO | - | T0+23d | T0+31d | NOVO:boletim-fabricante-data-cumprimento | formal | cumprimento do boletim na frota nao existe no oraculo | - | - | - | mesmo precedente |
| 5 | P-05-2d | ARTEFATO | SEM-DADO | - | T0+23d | T0+31d | NOVO:boletim-fabricante-data-cumprimento | formal | momento em que a companhia soube dos relatos de outros operadores nao existe no oraculo | - | - | - | mesmo precedente |
| 5 | P-05-3a | ARTEFATO | SEM-DADO | - | T0+23d | T0+31d | NOVO:entradas-diario-intervalo-23jul | formal | entradas/ordens do intervalo existem so como relato de pessoas; B-05 e anteriores fora do intervalo | - | - | - | custo sem dado informal 0,5d; precedente anexado |
| 5 | P-05-3b | ARTEFATO | SEM-DADO | - | T0+23d | T0+31d | NOVO:entradas-diario-intervalo-23jul | formal | quem estava em Montreal: nao consta de documento; B-08 e pessoa certa | - | - | - | mesmo precedente |
| 5 | P-05-3c | ARTEFATO | SEM-DADO | - | T0+23d | T0+31d | NOVO:entradas-diario-intervalo-23jul | formal | atuacao sobre disjuntores no intervalo: B-08 e pessoa certa (tecnico de aviônica), nao documento | - | - | - | mesmo precedente |
| 5 | P-05-3d | ARTEFATO | ACERTADO | E-08 | T0+23d | T0+31d | ALVO-44 | formal | assinatura de liberacao no diario; so o fato de ter sido assinado pela manutencao; sem nome | - | - | - | re-entrega parcial; J-01 limite 3d |
| 5 | P-05-4a | TESTE | SEM-DADO | - | T0+23d | T0+31d | ALVO-34 | teste | ensaio de bancada do processador pedido apos T0+10d: estoura fase de testes (T0+30d) | - | - | - | custo sem dado teste 2d |
| 5 | P-05-4b | TESTE | SEM-DADO | - | T0+23d | T0+31d | ALVO-34 | teste | idem; canal 1 | - | - | - | custo sem dado teste 2d |
| 5 | P-05-4c | TESTE | SEM-DADO | - | T0+23d | T0+31d | ALVO-34 | teste | idem; processador de outras aeronaves sem dado | - | - | - | custo sem dado teste 2d |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 1 | EV-01 | T0+5d | T0+0d | T0+5d | sim |
| 2 | EV-02 | T0+6d | T0+5d | T0+10d | sim |
