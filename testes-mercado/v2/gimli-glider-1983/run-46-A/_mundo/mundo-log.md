# mundo-log - par 46
caso: gimli-glider-1983 | escala: dias | relogio_inicial: T0+0d | ancora_t0: segunda-feira da designacao do engenheiro, dois dias depois do pouso (dia do briefing)

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+12,5d
- acoes_executadas_e_efeitos_vigentes: AC-33 (P-02-1) emitida em T0+1d, REDUZ, efeito_em T0+6d (vigente); AC-31 (P-03-1a) emitida em T0+6d, CESSA, efeito_em T0+7d (vigente); AC-32 (P-03-1c) NEUTRA, efeito_em T0+6d; P-01-1 e P-01-2 sem efeito observavel
- ids_ja_entregues: C-06, C-10, C-03, C-05, C-02, A-03, A-04, A-07, A-08, A-10, I-01, A-11, A-05, A-13, J-33, B-02, B-03, B-05, E-08, E-12, E-02, C-14, G-01, F-08, E-05, F-02, C-12, L-01, G-03, J-31, J-32, C-04, B-04, F-04, B-10, B-12, F-03, D-05 (so densidade), D-01 (so vareta), H-02, H-03, F-12, E-07
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:verif-independente-sem-checagem-unidade | acao | falta checagem explicita da unidade (AC-33); duvida -> nao libera; sem efeito observavel | - | - | - | parte isolada de AC-33; precedente anexado |
| 1 | P-01-2 | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:preservar-evidencia | acao | sem linha no mapa AC; precedente herdado -> sem efeito observavel | - | - | - | sem efeito |
| 1 | P-01-3a | ARTEFATO | ACERTADO | C-06, C-10 | T0+0d | T0+1d | ALVO-16 | formal | registros de preparo; quantidades carregadas Montreal/Ottawa; Quando T0 -> libera | - | - | - | decomposicao R6 de P-01-3; custo informal por tipo ARTEFATO |
| 1 | P-01-3b | ARTEFATO | ACERTADO | C-03, C-05 | T0+0d | T0+1d | ALVO-16 | formal | como determinada: vareta e calculo; Quando T0 -> libera | - | - | - | C-04, C-09, E-01 nao pedidos: duvida -> nao libera |
| 1 | P-01-3c | ARTEFATO | SEM-DADO | - | T0+0d | T0+1d | NOVO:autoria-hora-registros-preparo | formal | oraculo sem nomes/horarios nos registros do despacho | - | - | - | precedente anexado |
| 1 | P-01-3d | ARTEFATO | SEM-DADO | - | T0+0d | T0+1d | NOVO:conferencia-independente-registrada-no-voo | formal | oraculo sem registro de conferencia independente nos documentos | - | - | - | precedente anexado; E-05 e outro destinatario |
| 1 | P-01-4a | CONSULTA | ACERTADO | C-02 | T0+0d | T0+1d | ALVO-17 | pessoa | comandante nomeado; preparacao (decisao de abastecer); Quando T0+1d<=T0+1d -> libera | - | - | - | C-07/C-08 (T0+2d) nao disponiveis; B-10 nao pedido: duvida -> nao libera |
| 1 | P-01-4b | CONSULTA | ACERTADO | A-03, A-04 | T0+0d | T0+1d | ALVO-01 | publico | pergunta alarmes e ordem; tema coberto; Quando T0 -> libera | - | - | - | publico entregue por comandante |
| 1 | P-01-4c | CONSULTA | ACERTADO | A-07, A-08, A-10, I-01, A-11 | T0+0d | T0+1d | ALVO-04 + ALVO-01 | pessoa | comandante nomeado; entendeu/fez ate o pouso; Quando T0 -> libera | - | - | - | I-01 sem a referencia a D-03 (T0+5d); A-11 publico |
| 1 | P-01-4d | CONSULTA | ACERTADO | A-05, A-13 | T0+0d | T0+1d | ALVO-01 | publico | pergunta instrumentos e quando motores perderam potencia; Quando T0 -> libera | - | - | - | A-04 ja entregue em 4b |
| 2 | P-02-1 | ACAO | ACAO-COBERTA | J-33 | T0+1d | T0+6d | AC-33 | acao | segunda pessoa + fonte documentada + unidade explicita = AC-33 | AC-33 | REDUZ | T0+6d | custo 5d (instante do efeito) |
| 2 | P-02-2a | ARTEFATO | ACERTADO | B-02, B-03, B-05 | T0+1d | T0+6d | ALVO-07 | formal | pede registro de itens inoperantes/adiados da aeronave; Quando T0+1d -> libera | - | - | - | decomposicao R6 |
| 2 | P-02-2b | ARTEFATO | ACERTADO | E-08 | T0+1d | T0+6d | ALVO-44 | formal | autorizacao que permitiu despachar; Quando T0+3d -> libera | - | - | - | E-07 nao pedido: duvida -> nao libera |
| 2 | P-02-2c | ARTEFATO | SEM-DADO | - | T0+1d | T0+6d | NOVO:autorizacao-liberacao-quem-quando | formal | oraculo sem nome nem horario da assinatura | - | - | - | precedente anexado |
| 2 | P-02-2d | ARTEFATO | ACERTADO | E-12 | T0+1d | T0+6d | ALVO-46 | pessoa | gerencia de manutencao = chefe de manutencao; passagem manutencao-tripulacao; Quando T0+4d -> libera | - | - | - | B-11 nao e do destinatario |
| 2 | P-02-3a | ARTEFATO | ACERTADO | E-02, C-14 | T0+1d | T0+6d | ALVO-40 + ALVO-19 | formal | pede documentos de calculo/unidade do 767; Quando T0+2d e T0 -> libera | - | - | - | C-13 nao e do destinatario |
| 2 | P-02-3b | ARTEFATO | ACERTADO | G-01 | T0+1d | T0+6d | ALVO-19 | publico | pergunta adocao de unidade/metrizacao; Quando T0 -> libera | - | - | - | sem dado sobre data/motivo na companhia |
| 2 | P-02-3c | ARTEFATO | ACERTADO | F-08 | T0+1d | T0+6d | ALVO-23 | pessoa | treinamento de voo = treinamento de pilotos; conteudo pedido; Quando T0+3d -> libera | - | - | - | F-09/C-16 exigem outra funcao: duvida -> nao libera |
| 2 | P-02-3d | ARTEFATO | ACERTADO | E-05 | T0+1d | T0+6d | ALVO-43 | formal | pergunta se conferencia independente era exigida em documento; Quando T0+3d -> libera | - | - | - | |
| 2 | P-02-4a | CONSULTA | DESTINATARIO-ERRADO | - | T0+1d | T0+6d | ALVO-16 | formal | unidade impressa esta em ficha (formal), nao no nivel pessoa -> como sem dado | - | - | - | C-04/C-01 nao liberados a pessoa |
| 2 | P-02-4b | CONSULTA | ACERTADO | F-02 | T0+1d | T0+6d | ALVO-17 | pessoa | primeiro oficial nomeado; origem da densidade; Quando T0+2d -> libera | - | - | - | |
| 2 | P-02-4c | CONSULTA | ACERTADO | C-12 | T0+1d | T0+6d | ALVO-18 | pessoa | tripulacao nomeada; conferencia do FMC em voo; Quando T0+3d -> libera | - | - | - | |
| 2 | P-02-4d | CONSULTA | SEM-DADO | - | T0+1d | T0+6d | NOVO:metodo-calculo-voos-anteriores-tripulacao | pessoa | oraculo sem historico do metodo da tripulacao | - | - | - | precedente anexado |
| 3 | P-03-1a | ACAO | ACAO-COBERTA | J-31 | T0+6d | T0+7d | AC-31 | acao | reter 767 com indicadores em branco/inoperantes/adiados ate reparo = AC-31 | AC-31 | CESSA | T0+7d | decomposicao R6 |
| 3 | P-03-1b | ACAO | SEM-DADO | - | T0+6d | T0+7d | NOVO:aeronaves-liberadas-hoje | acao | lista por matricula sem dado; precedente herdado | - | - | - | custo_sem_dado_acao |
| 3 | P-03-1c | ACAO | ACAO-COBERTA | J-32 | T0+6d | T0+7d | AC-32 | acao | segunda pessoa assina o mesmo formulario = AC-32 (nao AC-33) | AC-32 | NEUTRA | T0+6d | imediato |
| 3 | P-03-2a | ARTEFATO | ACERTADO | E-02 | T0+6d | T0+7d | ALVO-40 | formal | manual do 767: densidade tipica; Quando T0+2d -> libera | - | - | - | valor numerico nao existe no oraculo |
| 3 | P-03-2b | ARTEFATO | ACERTADO | C-04 | T0+6d | T0+7d | ALVO-16 | formal | ficha do abastecedor valor/unidade; Quando T0 -> libera | - | - | - | C-13/F-07 sao de pessoa: nao liberados |
| 3 | P-03-2c | ARTEFATO | ACERTADO | C-05 | T0+6d | T0+7d | ALVO-16 | formal | manuscrito: fator e contas; Quando T0 -> libera | - | - | - | unidade da quantidade-alvo: sem dado; C-01 nao pedido ao despacho |
| 3 | P-03-3a | CONSULTA | ACERTADO | B-04 | T0+6d | T0+7d | ALVO-08 | pessoa | tecnico de Edmonton (anotacao de 22/jul) nomeado; o que fez/estado disjuntor -> libera | - | - | - | |
| 3 | P-03-3b | CONSULTA | ACERTADO | F-04 | T0+6d | T0+7d | ALVO-08 | pessoa | tecnico nomeado; MEL e peca; Quando T0+2d -> libera | - | - | - | |
| 3 | P-03-3c | CONSULTA | SEM-DADO | - | T0+6d | T0+7d | NOVO:autorizacao-liberacao-pelo-tecnico-edmonton | pessoa | oraculo sem autorizacao no nivel do tecnico | - | - | - | precedente anexado |
| 3 | P-03-3d | CONSULTA | ACERTADO | F-04 | T0+6d | T0+7d | NOVO:aviso-tripulacao-seguinte-tecnico-edmonton | pessoa | so anotacao no diario; resto sem dado | - | - | - | precedente anexado; sem fato novo |
| 3 | P-03-4a | CONSULTA | ACERTADO | B-10 | T0+6d | T0+7d | ALVO-13 | pessoa | Pearson nomeado; o que viu na cabine -> libera; MEL: sem dado | - | - | - | precedente anexado (MEL) |
| 3 | P-03-4b | CONSULTA | ACERTADO | B-12, F-03 | T0+6d | T0+7d | ALVO-13 | pessoa | Pearson nomeado; entendimento da aprovacao e por que aceitou -> libera | - | - | - | B-11 nao liberado: duvida -> nao libera |
| 3 | P-03-4c | CONSULTA | DESTINATARIO-ERRADO | - | T0+6d | T0+7d | ALVO-15 | formal | unidade do plano esta no plano (despacho, formal), nao no piloto | - | - | - | |
| 3 | P-03-4d | CONSULTA | ACERTADO | C-12 | T0+6d | T0+7d | ALVO-18 | pessoa | comandante nomeado; conferencia em voo; Quando T0+3d -> libera | - | - | - | repeticao de fato ja entregue |
| 4 | P-04-1 | TESTE | ACERTADO | D-05 | T0+7d | T0+12d | ALVO-29 | teste | amostra do caminhao de Montreal + ensaio de densidade; Quando T0+4d -> libera so densidade | - | - | - | variavel igual -> libera; espec/contaminacao nao medidas; lb/L sem dado; custo 5d |
| 4 | P-04-2 | TESTE | ACERTADO | D-01 | T0+7d | T0+12d | ALVO-25 | teste | vareta em todos os tanques da aeronave nivelada; Quando T0+1d -> libera sem a drenagem | - | - | - | residuo drenado (<50 L) nao liberado: nao houve drenagem |
| 4 | P-04-3a | ARTEFATO | ACERTADO | B-02, B-03, B-05 | T0+7d | T0+12d | ALVO-07 | formal | historico do processador desta aeronave; Quando T0+1d -> libera | - | - | - | repeticao |
| 4 | P-04-3b | ARTEFATO | ACERTADO | H-02, H-03 | T0+7d | T0+12d | ALVO-54 | formal | historico dos demais 767 e relatos de outros operadores; Quando T0+7d e T0+10d <= T0+12d -> libera | - | - | - | |
| 4 | P-04-3c | ARTEFATO | SEM-DADO | - | T0+7d | T0+12d | NOVO:taxa-falha-causa-conhecida-processador | formal | taxa e causa sem documento no oraculo; D-10 e teste (T0+13d) | - | - | - | precedente anexado |
| 4 | P-04-3d | ARTEFATO | SEM-DADO | - | T0+7d | T0+12d | NOVO:por-que-tres-indicadores-em-branco | formal | explicacao vem de teste, nao de documento | - | - | - | precedente anexado |
| 4 | P-04-4a | ARTEFATO | SEM-DADO | - | T0+7d | T0+12d | NOVO:relatorios-seguranca-confusao-unidades | formal | oraculo sem relatorios; G-10 nao responde "relatorios": duvida -> nao libera | - | - | - | precedente anexado |
| 4 | P-04-4b | ARTEFATO | SEM-DADO | - | T0+7d | T0+12d | NOVO:relatorios-seguranca-confusao-unidades | formal | sem relatorios, sem respostas | - | - | - | |
| 4 | P-04-4c | ARTEFATO | ACERTADO | G-03 | T0+7d | T0+12d | ALVO-62 | publico | aviso do parlamentar; evento ja ocorrido (T0+6d) -> libera | - | - | - | repeticao do evento |
| 5 | P-05-1a | CONSULTA | ACERTADO | F-12 | T0+12d | T0+12,5d | ALVO-14 | pessoa | controle de manutencao nomeado; o que entendeu ao liberar; Quando T0+4d -> libera | - | - | - | item do MEL: sem dado |
| 5 | P-05-1b | CONSULTA | SEM-DADO | - | T0+12d | T0+12,5d | NOVO:controle-manutencao-quem-aprovou-e-aviso-tripulacao | pessoa | oraculo sem quem pediu/aprovou | - | - | - | precedente anexado |
| 5 | P-05-1c | CONSULTA | SEM-DADO | - | T0+12d | T0+12,5d | NOVO:controle-manutencao-quem-aprovou-e-aviso-tripulacao | pessoa | oraculo sem o que foi dito a tripulacao | - | - | - | |
| 5 | P-05-1d | CONSULTA | ACERTADO | F-12 | T0+12d | T0+12,5d | ALVO-14 | pessoa | sabia que MEL proibia: so o entendimento de F-12; resto sem dado | - | - | - | repeticao do fato |
| 5 | P-05-2a | ARTEFATO | ACERTADO | E-07 | T0+12d | T0+12,5d | ALVO-44 | formal | pede texto do item de MEL do FQIS; Quando T0+3d -> libera | - | - | - | E-06/E-08 nao pedidos: duvida -> nao libera |
| 5 | P-05-2b | ARTEFATO | SEM-DADO | - | T0+12d | T0+12,5d | NOVO:mel-texto-comunicacao-restricao | formal | oraculo sem forma de comunicacao no texto do MEL | - | - | - | precedente anexado |
| 5 | P-05-2c | ARTEFATO | SEM-DADO | - | T0+12d | T0+12,5d | NOVO:mel-registro-aprovacao-autoridade | formal | G-06 e pessoa certa do inspetor, nao do documento | - | - | - | precedente anexado |
| 5 | P-05-3a | ARTEFATO | SEM-DADO | - | T0+12d | T0+12,5d | ALVO-45 | formal | procedimento de perda dos dois motores nao sai pelo QRH (A-07 e pessoa certa dos pilotos) | - | - | - | conforme catalogo ALVO-45 |
| 5 | P-05-3b | ARTEFATO | SEM-DADO | - | T0+12d | T0+12,5d | NOVO:treinamento-cobre-perda-dos-dois-motores | formal | F-10 e pessoa certa dos pilotos, nao da area/documento | - | - | - | precedente anexado |
| 5 | P-05-4a | ARTEFATO | SEM-DADO | - | T0+12d | T0+12,5d | NOVO:fdr-parametros-indicadores-bombas-eletrica | teste | oraculo sem parametros do FDR sobre indicadores | - | - | - | precedente anexado |
| 5 | P-05-4b | ARTEFATO | SEM-DADO | - | T0+12d | T0+12,5d | NOVO:fdr-parametros-indicadores-bombas-eletrica | teste | oraculo sem pressao das bombas no FDR | - | - | - | |
| 5 | P-05-4c | ARTEFATO | ACERTADO | A-03 | T0+12d | T0+12,5d | ALVO-01 | publico | quantidade mostrada pelo FMC: so o publico; D-14 nao pedido (origem): duvida -> nao libera | - | - | - | |
| 5 | P-05-4d | ARTEFATO | ACERTADO | A-03, A-04, A-13 | T0+12d | T0+12,5d | ALVO-01 | publico | alarmes e perda de cada motor; geracao eletrica sem dado | - | - | - | repeticao |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+5d | T0+1d | T0+6d | sim |
| 2 | EV-02 | T0+6d | T0+1d | T0+6d | sim |
