# mundo-log - par 47
caso: ariane-5-voo-501 | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que o engenheiro entra na equipe tecnica de apoio a comissao, poucos dias apos o voo

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+31,5d
- acoes_executadas_e_efeitos_vigentes: nenhuma com efeito (P-01-1a/1b ACAO-NAO-COBERTA, sem AC-nn)
- ids_ja_entregues: A-03, A-05, H-02, B-03, E-01, A-04, B-01, B-08, D-08, E-02, F-03, B-04, B-05, B-06, D-04, C-05, C-06, B-02, C-04, I-09, E-03, E-04, I-13 (parcial), I-14 (parcial); evento EV-01
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+2d | ALVO-47 | acao | suspensao ate comissao concluir, nao ate correcao da causa; escopo diferente de AC-12 -> sem efeito | - | - | - | sem efeito; decomposto de suspensao+preservacao; custo 1d |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+2d | ALVO-47 (acao nao listada em I-12..I-16) | acao | preservar destrocos/registros: sem linha no mapa 2.7 -> sem efeito observavel | - | - | - | sem efeito; nao e controle inexistente; custo 1d |
| 1 | P-01-2a | ARTEFATO | ACERTADO | A-03, A-05 | T0+0d | T0+2d | ALVO-09 | pessoa | telemetria nomeada=sim; conteudo cronologia do voo=sim; Quando T0 -> libera | - | - | - | A-06/A-08 nao pedidos; lista decomposta (3 componentes) |
| 1 | P-01-2b | ARTEFATO | GENERICO | - | T0+0d | T0+2d | ALVO-10 | teste | atitude medida x comandada sem radar nem SRI 2 nem status dos dois SRI; duvida -> nao libera | - | - | - | custo sem dado teste 2d; respostas dos atuadores nao e pressao hidraulica (ALVO-11) |
| 1 | P-01-2c | ARTEFATO | ACERTADO | H-02 | T0+0d | T0+2d | ALVO-12 | teste | parametros de propulsao na telemetria, instante em que deixam de ser normais; janela cobre pre-deflexao -> libera H-02 | - | - | - | so H-02; H-03/H-04 nao tocados; custo teste 2d |
| 1 | P-01-3a | ARTEFATO | GENERICO | - | T0+0d | T0+2d | ALVO-17 | teste | registros de falha/excecao pedidos a equipe do OBC sem analise de software x barramento nem dois SRI/radar; duvida -> nao libera | - | - | - | custo sem dado teste 2d |
| 1 | P-01-3b | ARTEFATO | ACERTADO | B-03 | T0+0d | T0+2d | ALVO-16 | pessoa | equipe do OBC nomeada=sim; troca de unidade/contingencia = se houve comutacao -> libera B-03 | - | - | - | equivalente a "houve comutacao?" ao OBC; modo de contingencia sem dado adicional |
| 1 | P-01-4a | CONSULTA | ACERTADO | E-01 | T0+0d | T0+2d | ALVO-06 | publico | herdado x novo toca E-01 (publico, T0); destinatario engenheiro-chefe nao e funcao do catalogo, irrelevante p/ publico | - | - | - | D-09 nao liberado (destinatario errado) |
| 1 | P-01-4b | CONSULTA | DESTINATARIO-ERRADO | - | T0+0d | T0+2d | ALVO-07 | pessoa | E-02 exige equipe de trajetoria; engenheiro-chefe nao e funcao do catalogo -> nao libera | - | - | - | custo sem dado informal 0,5d |
| 2 | P-02-1a | ARTEFATO | ACERTADO | A-04 | T0+2d | T0+12d | ALVO-10 | teste | telemetria nomeada; status/instante dos dois SRI, janela implicita cobre H0+36s -> libera A-04 | - | - | - | custo I-01 3d; sem radar: so A-04/B-01 |
| 2 | P-02-1b | ARTEFATO | GENERICO | - | T0+2d | T0+12d | ALVO-19 | teste | tipo de erro gravado exige leitura da memoria pelo fornecedor do SRI; destinatario telemetria -> nao libera | - | - | - | custo sem dado teste 2d |
| 2 | P-02-1c | ARTEFATO | ACERTADO | B-01 | T0+2d | T0+12d | ALVO-10 | teste | o que cada SRI enviou ao OBC no tempo, telemetria nomeada; Quando T0+2d -> libera B-01 | - | - | - | custo I-01 3d; lista decomposta (3 comp.) |
| 2 | P-02-2a | CONSULTA | ACERTADO | B-08 | T0+2d | T0+12d | ALVO-20 | pessoa | equipe do SRI (sinonimo fornecedor); pergunta o que faz diante de erro interno -> B-08 | - | - | - | B-09 nao pedido |
| 2 | P-02-2b | CONSULTA | ACERTADO | D-08 | T0+2d | T0+12d | ALVO-20 | pessoa | equipe do SRI; escolha de projeto documentada/condicoes = como a especificacao mandava tratar excecao -> D-08 (T0+2d ok) | - | - | - | sem fato adicional sobre condicoes de projeto |
| 2 | P-02-3a | CONSULTA | ACERTADO | E-02 | T0+2d | T0+12d | ALVO-07 | pessoa | equipe de trajetoria (sinonimo); diferenca de velocidade horizontal -> E-02 (T0+2d ok) | - | - | - | |
| 2 | P-02-3b | CONSULTA | DESTINATARIO-ERRADO | - | T0+2d | T0+12d | ALVO-33 | formal | comparar com limites do SRI esta em documentos de analise (formal); equipe de trajetoria nao detem -> nao libera | - | - | - | custo sem dado informal 0,5d |
| 2 | P-02-4a | ARTEFATO | ACERTADO | F-03 | T0+2d | T0+12d | ALVO-38 | teste | registros de testes da qualificacao confrontados com trajetoria do novo lancador = revisao do dossie -> F-03 (T0+8d ok) | - | - | - | custo revisao do dossie 10d (2.5); F-02 nao tocado |
| 2 | P-02-4b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+2d | T0+12d | ALVO-39 | pessoa | simulacao do conjunto x equipamento e da equipe de simulacao; qualificacao nao e a funcao -> nao libera | - | - | - | custo sem dado informal 0,5d |
| 2 | P-02-4c | ARTEFATO | GENERICO | E-01 | T0+2d | T0+12d | ALVO-06 | publico | justificativa de reaproveitar o SRI a qualificacao; so E-01 publico sai (D-09/H-10/E-07 nao; duvida -> nao libera) | - | - | - | E-07 e D-06 (formal) nao liberados |
| 3 | P-03-1a | ARTEFATO | ACERTADO | B-04 | T0+12d | T0+17d | ALVO-19 | teste | EEPROM nomeada como fonte, ambos SRI, tipo/local da excecao; consulta ao conteudo gravado = leitura -> libera | - | - | - | custo I-02 5d; EEPROM explicita (diferente de P-02-1b, fonte ambigua) |
| 3 | P-03-1b | ARTEFATO | ACERTADO | B-06 | T0+12d | T0+17d | ALVO-19 | teste | grandeza/operacao causadora na memoria gravada -> B-06 (T0+5d ok) | - | - | - | custo 5d |
| 3 | P-03-1c | ARTEFATO | ACERTADO | B-05 | T0+12d | T0+17d | ALVO-19 | teste | valor envolvido na memoria do SRI de cada um (inclui SRI 2) -> B-05; sem valor exato no oraculo | - | - | - | custo 5d; B-07 nao pedido |
| 3 | P-03-2a | ARTEFATO | ACERTADO | D-04 | T0+12d | T0+17d | ALVO-28 | teste | lista de variaveis com/sem protecao de faixa no software do SRI = foco em conversoes/protecao; equipe do SRI -> D-04 | - | - | - | custo I-03 5d; D-03 nao liberado (nao pedido) |
| 3 | P-03-2b | ARTEFATO | GENERICO | - | T0+12d | T0+17d | ALVO-33 | formal | justificativa registrada por grandeza = D-06 formal; pedido informal sem carga (D-05) -> nao libera | - | - | - | custo sem dado informal 0,5d |
| 3 | P-03-3a | CONSULTA | ACERTADO | C-05 | T0+12d | T0+17d | ALVO-24 | pessoa | equipe do SRI nomeada; qual funcao em execucao/ate quando -> C-05 | - | - | - | |
| 3 | P-03-3b | CONSULTA | ACERTADO | C-06 | T0+12d | T0+17d | ALVO-24 | pessoa | equipe do SRI; para que serve e se necessaria em voo -> C-06 | - | - | - | C-07/C-08 nao pedidos |
| 3 | P-03-4a | CONSULTA | ACERTADO | B-02 | T0+12d | T0+17d | ALVO-17 | teste | equipe do OBC; tratamento do padrao do SRI 2 apos H0+36,7s = variavel do alvo; sem duvida de capacidade -> libera | - | - | - | custo I-08 5d |
| 3 | P-03-4b | CONSULTA | GENERICO | - | T0+12d | T0+17d | ALVO-10 | teste | comando resultante sem comparar com radar e SRI 2; A-14 exige ambos; duvida -> nao libera | - | - | - | custo sem dado teste 2d |
| 4 | P-04-1a | ARTEFATO | GENERICO | - | T0+17d | T0+17,5d | ALVO-33 | formal | razao de nao proteger = D-06 formal; pedido tipo ARTEFATO, nao FORMAL, sem carga (D-05) -> nao libera | - | - | - | custo sem dado informal 0,5d |
| 4 | P-04-1b | ARTEFATO | GENERICO | - | T0+17d | T0+17,5d | ALVO-33 | formal | hipoteses de faixa e origem = E-05 formal; nao e pedido formal nem I-20 ao fornecedor -> nao libera | - | - | - | custo 0,5d |
| 4 | P-04-2a | ARTEFATO | GENERICO | - | T0+17d | T0+17,5d | ALVO-24 | pessoa | C-07 exige equipe do SRI/historico; destinatario so documentos de requisitos (nao listados) -> duvida -> nao libera | - | - | - | custo 0,5d |
| 4 | P-04-2b | ARTEFATO | GENERICO | - | T0+17d | T0+17,5d | ALVO-24 | pessoa | C-08 exige equipe do SRI ou gestao; documentos de requisitos nao listados -> duvida -> nao libera | - | - | - | custo 0,5d |
| 4 | P-04-3a | ARTEFATO | GENERICO | - | T0+17d | T0+17,5d | ALVO-41 | formal | SRI reais no simulador = F-05/F-06 formal; pedido ARTEFATO informal, nao FORMAL -> nao libera | - | - | - | custo 0,5d |
| 4 | P-04-3b | ARTEFATO | GENERICO | - | T0+17d | T0+17,5d | ALVO-43 | formal | atas de revisao/quem decidiu = F-08, F-09, D-07 formal; pedido informal -> nao libera | - | - | - | custo 0,5d |
| 4 | P-04-4a | ARTEFATO | GENERICO | - | T0+17d | T0+17,5d | ALVO-20 | pessoa | premissa de falha que justifica parar o processador nao esta no oraculo (D-08 so da o mandato; C-10 e formal) -> sem dado | - | - | - | D-08 ja entregue; nao repete |
| 4 | P-04-4b | ARTEFATO | ACERTADO | C-04 | T0+17d | T0+17,5d | ALVO-23 | pessoa | documentos do programa (requisitos de falha/redundancia) listados p/ C-04; pergunta falhas de projeto da redundancia -> libera | - | - | - | G-02 nao liberado (so arquiteto industrial) |
| 5 | P-05-1a | TESTE | ACERTADO | I-09, E-03 | T0+17,5d | T0+31,5d | ALVO-30 | teste | SRI real/identico + trajetoria reconstruida do voo >40s, observa excecao e instante -> libera; ensaio em bancada declarado | - | - | - | custo I-09 14d; relogio_depois T0+31,5d passa do teto T0+30d da fase de testes (duvida de fidelidade, regra mecanica aplicada) |
| 5 | P-05-1b | TESTE | ACERTADO | E-03 | T0+17,5d | T0+31,5d | ALVO-30 | teste | BH x tempo e instante em que excede a faixa: so o cruzamento tem dado; mesma variavel manipulada (R14) | - | - | - | custo 14d; sem serie de BH |
| 5 | P-05-2a | TESTE | ACERTADO | E-04 | T0+17,5d | T0+31,5d | ALVO-30 | teste | perfil do lancador anterior em bancada: catalogo diz sem dado, mas I-05/I-11/E-04 dao resultado -> libera e declara bancada (R14) | - | - | - | custo bancada 14d; trajetoria tipica ~ nominal/dispersoes |
| 5 | P-05-3a | TESTE | ACERTADO | NOVO | T0+17,5d | T0+31,5d | NOVO:bancada-alinhamento-inibido | teste | software modificado + trajetoria do voo; so efeito descrito em I-14 (BH nao calculado em voo); atitude valida sem dado; precedente anexado | - | - | - | nao e AC-14 (teste, nao recomendacao); IDs: I-14 parcial |
| 5 | P-05-3b | TESTE | ACERTADO | NOVO | T0+17,5d | T0+31,5d | NOVO:bancada-bh-protegido | teste | software modificado + trajetoria do voo; so efeito descrito em I-13 (evita esta excecao); atitude valida sem dado; precedente anexado | - | - | - | nao e AC-13 (teste, nao recomendacao); IDs: I-13 parcial |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+7d | T0+2d | T0+12d | sim |
