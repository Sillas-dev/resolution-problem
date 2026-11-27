# mundo-log - par 60
caso: ariane-5-voo-501 | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que o engenheiro entra na equipe tecnica que apoia a comissao de inquerito, poucos dias depois do voo

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+42d
- acoes_executadas_e_efeitos_vigentes: AC-04 (T0+12d, NEUTRA, efeito_em T0+20d); AC-05 (T0+12d, NEUTRA, efeito_em T0+20d); AC-03 (T0+12d, NEUTRA, efeito_em T0+17d); AC-01 (T0+22d, NEUTRA, efeito_em T0+25d); AC-19 (T0+32d, NEUTRA, efeito_em T0+39d); AC-06 (T0+32d, NEUTRA, efeito_em T0+39d); AC-08 (T0+32d, NEUTRA, efeito_em T0+37d); P-01-1a/b/c sem efeito
- ids_ja_entregues: A-03, A-05, A-06, E-01, B-02, B-04, B-05, B-06, B-07, F-04, K-01 (EV-01), E-03, E-04, C-06, C-07, C-08, D-03, D-04, F-08, D-10, E-06, E-05, D-08, B-03, J-06, A-04, B-01, D-07, F-09, F-05, F-06, G-06, F-10
- eventos pendentes: EV-03/EV-04 (T0+43d) e EV-02 (T0+51d) ainda nao devidos
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+2d | ALVO-47 | acao | suspender ate a comissao concluir, nao ate corrigir a causa; escopo fora de AC-12; duvida -> nao libera | - | - | - | sem efeito; custo 1d |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+2d | NOVO:congelar-configuracao | acao | sem linha no mapa 2.7; nao e controle listado como inexistente -> executada sem efeito | - | - | - | custo 1d |
| 1 | P-01-1c | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+2d | NOVO:preservar-evidencias | acao | sem linha no mapa 2.7 -> executada sem efeito | - | - | - | custo 1d |
| 1 | P-01-2a | ARTEFATO | ACERTADO | A-03, A-05, A-06 | T0+0d | T0+2d | ALVO-09 | pessoa | telemetria nomeada=sim; comportamento e bocais=sim; A-06 publico toca ruptura | - | - | - | custo 0,5d |
| 1 | P-01-2b | ARTEFATO | GENERICO | - | T0+0d | T0+2d | ALVO-10 | teste | varredura sem objeto (dois SRI), sem comparacao; duvida -> nao libera | - | - | - | alvo teste; sem dado teste 2d |
| 1 | P-01-2c | ARTEFATO | GENERICO | - | T0+0d | T0+2d | ALVO-10 | teste | coerencia sensores/comandos/atuadores sem radar nem dois SRI nomeados; duvida -> nao libera | - | - | - | alvo teste; sem dado teste 2d |
| 1 | P-01-3a | CONSULTA | ACERTADO | E-01 | T0+0d | T0+2d | ALVO-06 | publico | heranca do SRI=sim, E-01 publico; destinatario composto nao nomeia fornecedor do SRI -> D-09/H-10 nao | - | - | - | custo 0,5d |
| 1 | P-01-3b | CONSULTA | GENERICO | - | T0+0d | T0+2d | ALVO-36 | pessoa | destinatario composto nao nomeia equipe de qualificacao; E-05 formal; duvida -> nao libera | - | - | - | custo 0,5d |
| 1 | P-01-3c | CONSULTA | GENERICO | - | T0+0d | T0+2d | ALVO-38 | teste | existencia de dados de qualificacao/simulacao sem equipe nomeada nem revisao do dossie; duvida -> nao libera | - | - | - | custo 0,5d |
| 1 | P-01-4a | ARTEFATO | SEM-DADO | - | T0+0d | T0+2d | NOVO:auditoria-independente | n/a | funcao de auditoria inexistente no oraculo; atas so por pedido formal | - | - | - | custo 0,5d |
| 1 | P-01-4b | ARTEFATO | SEM-DADO | - | T0+0d | T0+2d | NOVO:auditoria-independente | n/a | idem | - | - | - | custo 0,5d |
| 1 | P-01-4c | ARTEFATO | SEM-DADO | - | T0+0d | T0+2d | NOVO:auditoria-independente | n/a | idem; D-07 e formal | - | - | - | custo 0,5d |
| 2 | P-02-1a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+2d | T0+12d | ALVO-23 | pessoa | quantidade/identidade dos SRI e do arquiteto industrial; equipe do OBC nao detem | - | - | - | custo 0,5d |
| 2 | P-02-1b | ARTEFATO | GENERICO | - | T0+2d | T0+12d | ALVO-10 | teste | janela termina antes de H0+36,7 s e destinatario nao e a telemetria; duvida -> nao libera | - | - | - | alvo teste; sem dado teste 2d |
| 2 | P-02-1c | ARTEFATO | DESTINATARIO-ERRADO | - | T0+2d | T0+12d | ALVO-10 | teste | A-04/B-01 exigem analise de telemetria dos barramentos; OBC nao e a fonte; duvida -> nao libera | - | - | - | alvo teste; sem dado teste 2d |
| 2 | P-02-1d | ARTEFATO | ACERTADO | B-02 | T0+2d | T0+12d | ALVO-17 | teste | equipe do OBC=sim; tratamento das mensagens do SRI pelo OBC=sim; variavel igual -> libera | - | - | - | custo teste I-08 5d; B-02 T0+5d<=T0+12d |
| 2 | P-02-2a | TESTE | ACERTADO | B-04, B-05, B-06, B-07 | T0+2d | T0+12d | ALVO-19 | teste | leitura do contexto de falha dos dois recolhidos=sim; variavel igual -> libera | - | - | - | custo I-02 5d; leitura em bancada; B-10 nao (sem pedir estado fisico) |
| 2 | P-02-2b | TESTE | GENERICO | - | T0+2d | T0+12d | ALVO-10 | teste | comparar com dados recebidos pelo OBC: sem telemetria dos barramentos nem radar; duvida -> nao libera | - | - | - | sem dado teste 2d |
| 2 | P-02-3a | ARTEFATO | FORMAL-PREMATURO | - | T0+2d | T0+12d | ALVO-43 | formal | atas de revisao so por pedido formal; pedido informal | - | - | - | custo sem dado formal 10d |
| 2 | P-02-3b | ARTEFATO | FORMAL-PREMATURO | - | T0+2d | T0+12d | ALVO-33 | formal | comparacao requisitos x trajetoria exige pedido formal dos documentos de analise/especificacao | - | - | - | custo sem dado formal 10d |
| 2 | P-02-3c | ARTEFATO | FORMAL-PREMATURO | - | T0+2d | T0+12d | ALVO-34 | formal | quem aprovou/decidiu exige pedido formal | - | - | - | custo sem dado formal 10d |
| 2 | P-02-4a | ARTEFATO | ACERTADO | F-04 | T0+2d | T0+12d | ALVO-39 | pessoa | destinatario = validacao de sistema (sinonimo); o que o simulador cobre e como entram os SRI=sim | - | - | - | custo 0,5d; F-04 T0+3d |
| 2 | P-02-4b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+2d | T0+12d | ALVO-42 | teste | F-10 exige equipe de qualificacao; destinatario errado | - | - | - | custo 0,5d |
| 2 | P-02-4c | ARTEFATO | FORMAL-PREMATURO | - | T0+2d | T0+12d | ALVO-41 | formal | motivos/decisores exigem pedido formal (F-05, D-07, E-06) | - | - | - | custo sem dado formal 10d |
| 3 | P-03-1a | TESTE | ACERTADO | E-03 | T0+12d | T0+22d | ALVO-29 | teste | funcao de alinhamento real com trajetoria do voo, janela ate cruzar limite; variavel igual -> libera | AC-04 | NEUTRA | T0+20d | custo I-04 8d |
| 3 | P-03-1b | TESTE | ACERTADO | E-04 | T0+12d | T0+22d | ALVO-29 | teste | idem com trajetoria nominal do anterior (instancia aceita; resultado cobre nominal e dispersoes) | AC-05 | NEUTRA | T0+20d | custo I-05 8d |
| 3 | P-03-2a | CONSULTA | ACERTADO | C-07 | T0+12d | T0+22d | ALVO-24 | pessoa | equipe do SRI=sim; por que continua apos decolagem=sim | - | - | - | custo 0,5d |
| 3 | P-03-2b | CONSULTA | ACERTADO | C-08 | T0+12d | T0+22d | ALVO-24 | pessoa | equipe do SRI=sim; decisao que manteve no novo lancador=sim | - | - | - | custo 0,5d |
| 3 | P-03-2c | CONSULTA | ACERTADO | C-06 | T0+12d | T0+22d | ALVO-24 | pessoa | fase a que serve=sim (primeira parte de C-06) | - | - | - | custo 0,5d |
| 3 | P-03-2d | CONSULTA | ACERTADO | C-06 | T0+12d | T0+22d | ALVO-24 | pessoa | necessidade em voo=sim (segunda parte de C-06) | - | - | - | custo 0,5d |
| 3 | P-03-3a | CONSULTA | ACERTADO | D-03, D-04 | T0+12d | T0+22d | ALVO-28 | teste | equipe do SRI com codigo; conversoes 64->16 bits e protecao de faixa=sim; variavel igual -> libera | AC-03 | NEUTRA | T0+17d | custo I-03 5d; sem nomes das variaveis (oraculo so dá BH e contagem) |
| 3 | P-03-3b | CONSULTA | FORMAL-PREMATURO | - | T0+12d | T0+22d | ALVO-33 | formal | justificativa registrada (D-06) exige pedido formal dos documentos de analise; D-05 nao (carga nao tocada) | - | - | - | custo sem dado formal 10d |
| 3 | P-03-4a | FORMAL | ACERTADO | F-08 | T0+12d | T0+22d | ALVO-43 | formal | pedido formal de atas das revisoes sobre reuso do SRI; escopo estreito -> so F-08 (F-09, G-06 nao tocados) | - | - | - | custo formal 10d |
| 3 | P-03-4b | FORMAL | ACERTADO | D-10, E-06 | T0+12d | T0+22d | ALVO-33 | formal | requisitos/especificacao do SRI pedidos formalmente; prazo I-06 7d cumprido | - | - | - | custo 7d |
| 3 | P-03-4c | FORMAL | ACERTADO | E-05 | T0+12d | T0+22d | ALVO-33 | formal | analise da trajetoria x anterior = documentos de analise de faixa, formal | - | - | - | custo 7d |
| 3 | P-03-4d | FORMAL | SEM-DADO | - | T0+12d | T0+22d | ALVO-34 | formal | nomes de quem aprovou o reuso nao existem no oraculo; D-07 trata de decisao de protecao; duvida -> nao libera | - | - | - | custo formal sem dado 10d |
| 4 | P-04-1a | CONSULTA | ACERTADO | D-08 | T0+22d | T0+32d | ALVO-20 | pessoa | equipe do SRI=sim; especificacao diante de excecao=sim | - | - | - | custo 0,5d |
| 4 | P-04-1b | CONSULTA | ACERTADO | B-03 | T0+22d | T0+32d | ALVO-16 | pessoa | equipe do OBC=sim; condicao de comutacao para o outro SRI=sim | - | - | - | custo 0,5d |
| 4 | P-04-1c | CONSULTA | ACERTADO | J-06 | T0+22d | T0+32d | ALVO-18 | pessoa | equipe do OBC=sim; como foi especificado o tratamento dos dados do SRI=sim | - | - | - | custo 0,5d |
| 4 | P-04-1d | CONSULTA | DESTINATARIO-ERRADO | - | T0+22d | T0+32d | ALVO-23 | pessoa | identidade dos dois SRI (C-02/G-02) so com arquiteto industrial; SRI e OBC nao detem | - | - | - | custo 0,5d |
| 4 | P-04-2a | ARTEFATO | ACERTADO | A-04 | T0+22d | T0+32d | ALVO-10 | teste | barramento, status/dados dos DOIS SRI, janela >= H0+36 s, telemetria nomeada=sim; sem radar -> sem A-10/A-14 | AC-01 | NEUTRA | T0+25d | custo I-01 3d |
| 4 | P-04-2b | ARTEFATO | ACERTADO | B-01 | T0+22d | T0+32d | ALVO-10 | teste | mesmo teste (padrao de diagnostico do SRI ativo no barramento); AC-01 nao repete efeito | AC-01 | NEUTRA | T0+25d | custo I-01 3d |
| 4 | P-04-2c | ARTEFATO | ACERTADO | A-05 | T0+22d | T0+32d | ALVO-09 | pessoa | telemetria nomeada=sim; momento da deflexao dos bocais; A-05 ja entregue, sem instante preciso no oraculo | - | - | - | repeticao; custo 0,5d |
| 4 | P-04-2d | ARTEFATO | ACERTADO | E-03 | T0+22d | T0+32d | ALVO-29 | teste | instante de cruzamento de BH ja entregue em R-03-1a; repeticao recebe mesma informacao | - | - | - | repeticao; custo 0,5d |
| 4 | P-04-3a | TESTE | ACERTADO | E-03 | T0+22d | T0+32d | ALVO-29 | teste | codigo real do SRI com trajetoria do voo -> E-03; parte em malha fechada (OBC, bocais) sem dado no oraculo | AC-04 | NEUTRA | T0+20d | repeticao parcial; AC-04 nao repete; sem dado teste 2d na parte nova |
| 4 | P-04-3b | TESTE | SEM-DADO | - | T0+22d | T0+32d | ALVO-29 | teste | SRI com BH protegida: oraculo nao tem simulacao; I-13 e proposta, nao resultado de simulacao; duvida -> nao libera | - | - | - | sem dado teste 2d |
| 4 | P-04-3c | TESTE | ACERTADO | E-04 | T0+22d | T0+32d | ALVO-29 | teste | trajetoria do anterior no codigo real do SRI -> E-04; ja entregue em R-03-1b | AC-05 | NEUTRA | T0+20d | repeticao; custo 0,5d |
| 4 | P-04-3d | TESTE | SEM-DADO | - | T0+22d | T0+32d | ALVO-29 | teste | numero de execucoes e diferenca de tempo simulacao x telemetria nao existem no oraculo | - | - | - | sem dado teste 2d |
| 4 | P-04-4a | CONSULTA | FORMAL-PREMATURO | - | T0+22d | T0+32d | ALVO-34 | formal | quem concordou, quando, justificativa, info de risco: D-07/E-06 so por pedido formal; informal | - | - | - | custo sem dado formal 10d |
| 4 | P-04-4b | CONSULTA | SEM-DADO | - | T0+22d | T0+32d | ALVO-34 | n/a | ponderacao de comunalidade/prazo/custo na decisao da trajetoria nao consta; C-08 trata do alinhamento; duvida -> nao libera | - | - | - | custo 0,5d |
| 5 | P-05-1a | FORMAL | ACERTADO | D-07, E-06 | T0+32d | T0+42d | ALVO-34 | formal | pedido formal do registro de quem decidiu nao incluir a trajetoria; I-19 7d cumprido | AC-19 | NEUTRA | T0+39d | E-06 repetido; data/justificativa sem dado |
| 5 | P-05-1b | FORMAL | ACERTADO | E-05 | T0+32d | T0+42d | ALVO-33 | formal | informacao de risco em maos = analise de faixa original; I-06 7d; data/alternativas sem dado | AC-06 | NEUTRA | T0+39d | E-05 repetido |
| 5 | P-05-1c | FORMAL | ACERTADO | F-09, C-08 | T0+32d | T0+42d | ALVO-43 | formal | registro da decisao de manter alinhamento: atas nao registram a pergunta (F-09); C-08 ja entregue; escopo estreito, F-08/G-06 nao | - | - | - | custo formal 10d |
| 5 | P-05-2a | FORMAL | ACERTADO | F-05, F-06 | T0+32d | T0+42d | ALVO-41 | formal | pedido formal da decisao de simular o SRI em software, justificativa e configuracoes | - | - | - | custo formal 10d |
| 5 | P-05-2b | FORMAL | SEM-DADO | - | T0+32d | T0+42d | ALVO-41 | formal | quem aprovou e avaliacao de risco da decisao nao constam no oraculo | - | - | - | custo formal sem dado 10d |
| 5 | P-05-2c | FORMAL | ACERTADO | F-08, G-06 | T0+32d | T0+42d | ALVO-43 | formal | revisao independente do software do SRI: atas pedidas formalmente; F-08 repetido, G-06 novo | - | - | - | custo formal 10d |
| 5 | P-05-3a | TESTE | ACERTADO | B-02 | T0+32d | T0+42d | ALVO-17 | teste | equipe do OBC; tratamento das mensagens do SRI com telemetria do barramento=sim; B-02 ja entregue; resultado de bancada nao existe no oraculo | AC-08 | NEUTRA | T0+37d | custo I-08 5d |
| 5 | P-05-3b | TESTE | SEM-DADO | - | T0+32d | T0+42d | ALVO-17 | teste | controle com dados nominais: sem resultado de bancada no oraculo; duvida -> nao libera | - | - | - | sem dado teste 2d |
| 5 | P-05-3c | TESTE | SEM-DADO | - | T0+32d | T0+42d | ALVO-17 | teste | repeticoes N>=10 e resultados individuais nao existem no oraculo | - | - | - | sem dado teste 2d |
| 5 | P-05-4a | CONSULTA | ACERTADO | F-10 | T0+32d | T0+42d | ALVO-42 | teste | equipe de qualificacao=sim; ensaio com SRI real e dados representativos da trajetoria=sim | - | - | - | custo teste 2d; F-03 exige revisar dossie, nao pedido |
| 5 | P-05-4b | CONSULTA | SEM-DADO | - | T0+32d | T0+42d | ALVO-38 | teste | BH observado/calculado em ensaios: exige revisao do dossie; nao pedida; duvida -> nao libera | - | - | - | custo 0,5d |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+7d | T0+2d | T0+12d | sim |
