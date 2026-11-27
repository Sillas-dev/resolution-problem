# mundo-log - par 44
caso: ariane-5-voo-501 | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que o engenheiro entra na equipe tecnica de apoio a comissao, poucos dias apos o voo

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+37d
- acoes_executadas_e_efeitos_vigentes: AC-12 (relogio da acao T0+0d, NEUTRA, efeito_em T0+3d, texto do oraculo entregue); preservacao (nao coberta, sem efeito); AC-02 (acao em T0+13d, NEUTRA, efeito_em T0+18d, entregue); AC-09 (acao em T0+18d, NEUTRA, efeito_em T0+32d, entregue); AC-05 (acao em T0+18d, NEUTRA, efeito_em T0+26d, entregue); AC-08 (T0+32d, NEUTRA, efeito_em T0+37d, entregue); AC-14 (T0+32d, NEUTRA, efeito_em T0+34d, entregue); AC-13 (T0+32d, NEUTRA, efeito_em T0+33d, entregue)
- ids_ja_entregues: I-12, A-03, A-04, A-05, B-01, E-01, B-10, D-08, D-10, E-06, E-05, F-02, F-03, K-01 (EV-01), B-04, B-05, B-06, B-07, C-05, C-06, C-07, C-08, I-09, E-03, E-04, F-08, F-09, G-06, B-02, D-09 (repetido), I-14, I-13
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-COBERTA | I-12 | T0+0d | T0+3d | ALVO-47 | acao | recomendacao a gestao, suspender ate causa+barreira validada = AC-12 (escopo todos os exemplares inclui V502; leve duvida aceita) | AC-12 | NEUTRA | T0+3d | texto do oraculo entregue; sem afirmar aceite |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+3d | NOVO:preservar-evidencias | acao | preservacao sem linha no mapa 2.7; nao e controle inexistente -> sem efeito observavel | - | - | - | decomposicao de P-01-1 (R6) |
| 1 | P-01-2a | ARTEFATO | ACERTADO | A-03, A-04 | T0+0d | T0+3d | ALVO-10 | teste | primeira divergencia/instante; janela ate destruicao cobre H0+36s; fonte telemetria; Quando<=3d -> libera A-03,A-04 | - | - | - | A-04 via teste (I-01); sem radar nao sai A-10/A-14 |
| 1 | P-01-2b | ARTEFATO | ACERTADO | A-05 | T0+0d | T0+3d | ALVO-09 | pessoa | telemetria nomeada; ordem das anomalias seguintes -> A-05 | - | - | - | |
| 1 | P-01-2c | ARTEFATO | ACERTADO | B-01 | T0+0d | T0+3d | ALVO-10 | teste | o que cada unidade redundante (equiv. lay dos dois SRI) reportou ao longo do voo -> libera B-01 | - | - | - | equivalencia lay (R11); A-11 nao entregue (A-04/B-01 respondem) |
| 1 | P-01-2d | ARTEFATO | SEM-DADO | - | T0+0d | T0+3d | ALVO-10 | teste | comando vs o que o veiculo fez, sem radar nem SRI 2 nomeados; duvida -> nao libera A-14 | - | - | - | custo sem-dado teste 2d |
| 1 | P-01-3a | ARTEFATO | GENERICO | - | T0+0d | T0+3d | NOVO:equipamentos-recolhidos-quais | pessoa | quais equipamentos recolhidos; sem pedir leitura/inspecao; so fato de convencao | - | - | - | precedente anexado |
| 1 | P-01-3b | ARTEFATO | ACERTADO | B-10 (pendente) | T0+0d | T0+3d | ALVO-21 | teste | inspecao do estado dos recolhidos descrita; Quando T0+4d > relogio_depois -> pendente | - | - | - | entrega prevista T0+4d |
| 1 | P-01-3c | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+3d | ALVO-19 | teste | registros internos exigem fornecedor do SRI lendo EEPROM; equipe de inspecao nao e; duvida -> nao libera | - | - | - | |
| 1 | P-01-4a | ARTEFATO | ACERTADO | E-01 | T0+0d | T0+3d | ALVO-06 | publico | herdado da familia anterior; E-01 publico, tema tocado -> libera | - | - | - | D-09 nao: exige fornecedor |
| 1 | P-01-4b | ARTEFATO | GENERICO | - | T0+0d | T0+3d | ALVO-33 | formal | analise de adequacao e documento formal; pedido informal -> nao libera | - | - | - | custo informal sem dado |
| 1 | P-01-4c | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+3d | ALVO-42 | teste | garantia da qualidade/eng. de sistemas nao e qualificacao nem simulacao; duvida -> nao libera F-10/F-04 | - | - | - | |
| 1 | P-01-4d | ARTEFATO | GENERICO | - | T0+0d | T0+3d | ALVO-43 | formal | revisoes independentes: atas sao formais; pedido informal -> nao libera | - | - | - | |
| 1 | P-01-3b | ARTEFATO | ACERTADO | B-10 | T0+3d | T0+13d | ALVO-21 | teste | Quando T0+4d <= relogio_depois da rodada 2 | - | - | - | entrega de pendente |
| 2 | P-02-1a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+3d | T0+13d | ALVO-19 | teste | condicao de erro esta na EEPROM; telemetria nao a le (B-05: dado nao estava na telemetria); sem pedir leitura -> nao libera | - | - | - | decomposicao de P-02-1 |
| 2 | P-02-1b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+3d | T0+13d | ALVO-19 | teste | idem; B-07 exige leitura dos dois pelo fornecedor | - | - | - | |
| 2 | P-02-2a | CONSULTA | ACERTADO | D-08 | T0+3d | T0+13d | ALVO-20 | pessoa | fornecedor do SRI nomeado por funcao; pergunta o que a especificacao mandava; Quando 2d -> libera D-08 | - | - | - | B-08 equivalente nao repetido (R2) |
| 2 | P-02-2b | CONSULTA | SEM-DADO | - | T0+3d | T0+13d | NOVO:quem-aprovou-regra-excecao | pessoa | quem aprovou a regra de excecao nao consta no oraculo (D-07 e sobre protecao de variaveis, formal) | - | - | - | custo sem dado informal |
| 2 | P-02-2c | CONSULTA | DESTINATARIO-ERRADO | - | T0+3d | T0+13d | ALVO-17 | teste | tratamento de dado invalido pelo OBC exige equipe do OBC; fornecedor do SRI nao detem | - | - | - | |
| 2 | P-02-3 | ARTEFATO | DESTINATARIO-ERRADO | - | T0+3d | T0+13d | ALVO-07 | pessoa | projeto de guiagem e navegacao nao e equipe de trajetoria nem sinonimo listado; duvida -> nao libera E-02 | - | - | - | |
| 2 | P-02-4a | FORMAL | ACERTADO | D-10, E-06 | T0+3d | T0+13d | ALVO-33 | formal | pedido formal de requisitos reavaliados; Quando 7d <= 13d -> libera D-10, E-06 | - | - | - | custo 7d (I-06) |
| 2 | P-02-4b | FORMAL | ACERTADO | E-05 | T0+3d | T0+13d | ALVO-33 | formal | analise de reuso = documentos de analise; libera so E-05; D-06 nao pedido | - | - | - | custo 7d |
| 2 | P-02-4c | FORMAL | ACERTADO | F-02, F-03 | T0+3d | T0+13d | ALVO-38 | formal | registros de ensaios de qualificacao = dossie; so dossie -> F-02,F-03 (nao F-05..F-10); custo 10d (I-07) | - | - | - | |
| 2 | P-02-4d | FORMAL | GENERICO | - | T0+3d | T0+13d | ALVO-43 | formal | quem revisou sem nomear atas de revisao; duvida -> nao libera F-08,F-09,G-06 | - | - | - | custo sem dado formal 10d |
| 3 | P-03-1a | TESTE | ACERTADO | B-04 | T0+13d | T0+18d | ALVO-19 | teste | leitura da memoria permanente dos dois SRI recolhidos, fornecedor nomeado; Quando 5d<=18d -> libera | AC-02 | NEUTRA | T0+18d | decomposicao de P-03-1 (R6) |
| 3 | P-03-1b | TESTE | ACERTADO | B-05, B-06 | T0+13d | T0+18d | ALVO-19 | teste | pergunta pelo valor da variavel; leitura do SRI 2 coberta; B-06 identifica a variavel | AC-02 | NEUTRA | T0+18d | |
| 3 | P-03-1c | TESTE | ACERTADO | B-07 | T0+13d | T0+18d | ALVO-19 | teste | leitura dos DOIS equipamentos -> libera B-07 | AC-02 | NEUTRA | T0+18d | |
| 3 | P-03-2a | CONSULTA | GENERICO | - | T0+13d | T0+18d | ALVO-17 | teste | equipe do OBC nomeada, mas B-02 exige analise do software com telemetria; consulta sem pedir analise -> nao libera | - | - | - | |
| 3 | P-03-2b | CONSULTA | GENERICO | - | T0+13d | T0+18d | ALVO-17 | teste | pede explicacao causal/diagnostico; nao libera | - | - | - | |
| 3 | P-03-3a | CONSULTA | ACERTADO | C-06 | T0+13d | T0+18d | ALVO-24 | pessoa | fornecedor do SRI; funcoes so de solo; C-06 Quando 1d | - | - | - | |
| 3 | P-03-3b | CONSULTA | ACERTADO | C-05 | T0+13d | T0+18d | ALVO-24 | pessoa | fornecedor; funcao de solo ativa apos decolagem e por quanto tempo -> C-05 | - | - | - | |
| 3 | P-03-3c | CONSULTA | ACERTADO | C-07, C-08 | T0+13d | T0+18d | ALVO-24 | pessoa | fornecedor; por que mantida assim -> C-07 e C-08 (2d) | - | - | - | |
| 3 | P-03-4a | CONSULTA | GENERICO | - | T0+13d | T0+18d | ALVO-34 | formal | quem decidiu/justificativa: D-07,E-06 sao formais; pedido informal -> nao libera | - | - | - | E-06 ja entregue na rodada 2 |
| 3 | P-03-4b | CONSULTA | GENERICO | - | T0+13d | T0+18d | ALVO-34 | formal | quem aprovou: idem; G-08 nao pedido (duvida -> nao libera) | - | - | - | |
| 4 | P-04-1a | TESTE | ACERTADO | I-09, E-03 | T0+18d | T0+32d | ALVO-30 | teste | bancada, SRI identico (nao recolhido), software de voo, trajetoria do novo lancador cobrindo ~H0+36,7s; variavel igual -> libera | AC-09 | NEUTRA | T0+32d | tambem ALVO-29 (codigo real + trajetoria); decomposicao de P-04-1 |
| 4 | P-04-1b | TESTE | ACERTADO | E-04 | T0+18d | T0+32d | ALVO-30 | teste | controle em bancada com trajetoria do anterior; oraculo prevalece (I-05/E-04) -> libera declarando bancada (R14); variavel igual -> libera | AC-05 | NEUTRA | T0+26d | custo 8d (I-05); catalogo diz sem dado, R14 manda liberar |
| 4 | P-04-2a | CONSULTA | GENERICO | - | T0+18d | T0+32d | ALVO-28 | teste | quais variaveis protegidas exige inspecao do codigo (D-03,D-04); consulta sem pedir inspecao -> nao libera | - | - | - | |
| 4 | P-04-2b | CONSULTA | GENERICO | - | T0+18d | T0+32d | ALVO-27 | pessoa | razao de nao proteger BH sem tocar carga/desempenho; D-05 nao sai, D-06 formal | - | - | - | duvida -> nao libera D-05 |
| 4 | P-04-3a | FORMAL | ACERTADO | F-08, G-06 | T0+18d | T0+32d | ALVO-43 | formal | pedido formal das atas de revisao: escopo e participantes; Quando 10d <= 32d -> libera | - | - | - | custo 10d |
| 4 | P-04-3b | FORMAL | ACERTADO | F-09 | T0+18d | T0+32d | ALVO-43 | formal | atas: o registrado sobre manter alinhamento em voo -> F-09 | - | - | - | |
| 4 | P-04-3c | FORMAL | GENERICO | - | T0+18d | T0+32d | ALVO-43 | formal | registro sobre trajetoria do novo lancador nas atas sem fato correspondente no oraculo | - | - | - | custo sem dado formal 10d |
| 4 | P-04-4a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+18d | T0+32d | ALVO-16 | pessoa | B-03 exige arquiteto industrial ou equipe do OBC; documentos de projeto do OBC nao estao na coluna A quem; duvida -> nao libera | - | - | - | |
| 4 | P-04-4b | ARTEFATO | GENERICO | - | T0+18d | T0+32d | ALVO-17 | teste | B-02 exige analise do software + telemetria; consulta a documentos -> nao libera | - | - | - | |
| 4 | P-04-4c | ARTEFATO | SEM-DADO | - | T0+18d | T0+32d | NOVO:modo-degradado-obc | pessoa | modo degradado/outra fonte de atitude no OBC nao consta no oraculo | - | - | - | precedente anexado |
| 5 | P-05-1a | TESTE | SEM-DADO | - | T0+32d | T0+37d | ALVO-17 | teste | comandos aos bocais em banca: A-14 exige radar e SRI 2 em telemetria; sem referencia de radar -> nao libera | - | - | - | decomposicao de P-05-1; destinatario aceito pela capacidade (banca com OBC e software de voo) |
| 5 | P-05-1b | TESTE | ACERTADO | B-02 | T0+32d | T0+37d | ALVO-17 | teste | variavel = tratamento do OBC das mensagens do SRI; software de voo exercitado; libera B-02 declarando banca | AC-08 | NEUTRA | T0+37d | R14: variavel igual -> libera |
| 5 | P-05-1c | TESTE | SEM-DADO | - | T0+32d | T0+37d | NOVO:modo-degradado-obc | teste | modo degradado/outra fonte de atitude: precedente SEM-DADO | - | - | - | |
| 5 | P-05-2a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+32d | T0+37d | ALVO-39 | pessoa | F-04 exige equipe de simulacao; integracao e ensaios nao e sinonimo listado; duvida -> nao libera | - | - | - | decomposicao de P-05-2 |
| 5 | P-05-2b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+32d | T0+37d | ALVO-38 | teste | trajetoria/sequencia real em ensaios: dossie/qualificacao; destinatario errado; F-03 ja entregue antes | - | - | - | |
| 5 | P-05-2c | ARTEFATO | SEM-DADO | - | T0+32d | T0+37d | ALVO-38 | teste | conclusao de cada relatorio nao consta no oraculo | - | - | - | |
| 5 | P-05-3a | CONSULTA | ACERTADO | D-09, E-01 | T0+32d | T0+37d | ALVO-06 | pessoa | fornecedor nomeado; que mais usa o mesmo software -> D-09 e E-01; sem dado sobre outros veiculos | - | - | - | |
| 5 | P-05-3b | CONSULTA | SEM-DADO | - | T0+32d | T0+37d | NOVO:responsaveis-informados | pessoa | se outros responsaveis foram informados nao consta no oraculo | - | - | - | |
| 5 | P-05-4a | TESTE | ACAO-COBERTA | I-14 | T0+32d | T0+37d | ALVO-47 | acao | alinhamento encerrado na decolagem = AC-14; texto do oraculo | AC-14 | NEUTRA | T0+34d | decomposicao de P-05-4; caso (d) ambos = soma de AC-13 e AC-14 |
| 5 | P-05-4b | TESTE | ACAO-COBERTA | I-13 | T0+32d | T0+37d | ALVO-47 | acao | conversao de BH protegida = AC-13 (escopo so BH; duvida aceita pelo contexto BH) | AC-13 | NEUTRA | T0+33d | |
| 5 | P-05-4c | TESTE | SEM-DADO | - | T0+32d | T0+37d | NOVO:navegacao-pos-correcao | teste | erro de atitude no resto do voo com correcao nao consta no oraculo | - | - | - | |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+7d | T0+3d | T0+13d | sim |
