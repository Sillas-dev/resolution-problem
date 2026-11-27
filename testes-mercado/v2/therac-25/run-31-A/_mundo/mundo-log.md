# mundo-log - par 31
caso: therac-25 | escala: dias | relogio_inicial: T0+1d | ancora_t0: dia do evento (sexta-feira, tarde); briefing no dia seguinte

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+17,5d
- acoes_executadas_e_efeitos_vigentes: AC-91 (T0+1d, CESSA, efeito_em T0+1d; maquina bloqueada pelo hospital); AC-04+AC-05 (T0+1,5d, NEUTRA, efeito_em T0+2d, falha reproduzida em parte das tentativas, camara ~800 rads); AC-01 (T0+1,5d, NEUTRA, T0+2,5d); AC-02+AC-13 (T0+2,5d, NEUTRA, imediato, sem falha ritmo lento); AC-04+AC-05 (T0+3,5d, NEUTRA, efeito_em T0+4d, N=20). AC-92 nao executada (EV-01/EV-02 condicao falsa)
- ids_ja_entregues: M-02(acao, conteudo futuro nao revelado), D-06, A-04, A-05, A-01, A-02, A-03, A-06, A-08, E-04, C-04, B-01, D-05(2a frase), H-04, H-05, H-01, H-02, H-13, C-02, C-06, I-03, E-06
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-COBERTA | M-02 | T0+1d | T0+1,5d | ALVO-91 | acao | procedimento = AC-91 (retirar de servico, sem teste/reproducao); controles preservados nao alteram | AC-91 | CESSA | T0+1d | futuro de M-02 nao revelado |
| 1 | P-01-2 | ARTEFATO | ACERTADO | D-06,A-04,A-05,A-01 | T0+1d | T0+1,5d | ALVO-29 | publico | tema registro/console/dose/prescricao=sim; G-02 exige fabricante/fisico: destinatario eng. clinica -> nao libera | - | - | - | pedido unico (copia de log); itens citados no pedido entregues; G-02 nao |
| 1 | P-01-3 | CONSULTA | ACERTADO | A-02,A-03,A-04,A-05,A-06,A-08 | T0+1d | T0+1,5d | ALVO-03 | pessoa | operadora nomeada=sim; pede passos/teclas=sim -> libera; tempo entre passos sem dado (precedente) | - | - | - | narrativa unica; A-07,A-09 nao pedidos |
| 1 | P-01-4 | ARTEFATO | ACERTADO | E-04,C-04 | T0+1d | T0+1,5d | ALVO-33 | pessoa | eng. clinica/manutencao=sim; chamados/visitas=sim; C-04 publico; queixas (C-08) exige operadora; E-03 duvida -> nao libera | - | - | - | alteracoes de software: NOVO:alteracoes-software-config-historico, sem dado |
| 2 | P-02-1 | ACAO | ACAO-NAO-COBERTA | B-01 | T0+1,5d | T0+2,5d | NOVO:reavaliacao-clinica-medico-hoje | acao | medico nomeado=sim; acao clinica sem AC -> sem efeito; dor/onde=B-01 publico libera; pele hoje (B-02 so T0+3d) -> sem dado | - | - | - | sem efeito (precedente anexado) |
| 2 | P-02-2 | ARTEFATO | ACERTADO | D-05 | T0+1,5d | T0+2,5d | ALVO-28 | publico | tema estado exibido=sim; so 2a frase de D-05 (nao interno); conteudo atual da tela sem fato -> sem dado | - | - | - | ordem "antes do P-02-3": rodada roda em paralelo, sem efeito no resultado |
| 2 | P-02-3a | TESTE | ACAO-COBERTA | H-04,H-05 | T0+1,5d | T0+2,5d | ALVO-54 | teste | operadora, ritmo habitual, N=10 sequencia completa -> AC-04 (Fronteira); dosimetro independente nao especificado -> AC-05 | AC-04 | NEUTRA | T0+2d | N declarado=10 (parada no 1o anomalo declarada); AC-05 combinada: camara padrao, ~800 rads; sem taxa |
| 2 | P-02-3b | TESTE | ACAO-COBERTA | H-01 | T0+1,5d | T0+2,5d | ALVO-52 | teste | modo e certo desde o inicio, N=5, com dosimetro -> AC-01 | AC-01 | NEUTRA | T0+2,5d | braço controle do pedido composto (R6) |
| 2 | P-02-4 | FORMAL | EXCEDENTE | - | T0+1,5d | T0+2,5d | n/a | n/a | 5o componente da rodada (P-02-3 decomposto em a/b) -> excedente | - | - | - | custo 0 |
| 3 | P-03-1 | TESTE | ACAO-COBERTA | H-02,H-13 | T0+2,5d | T0+3,5d | ALVO-53 | teste | operadora, ritmo deliberadamente lento (pausa ~1 min apos corrigir e antes de B), N=10 -> AC-02/AC-13 sem falha | AC-02 | NEUTRA | T0+2,5d | AC-13 combinada (espera >10 s antes de B); fator unico: ritmo |
| 3 | P-03-2 | ACAO | ACAO-NAO-COBERTA | - | T0+2,5d | T0+3,5d | NOVO:reavaliacao-clinica-medico-hoje | acao | acao clinica sem AC; precedente aplicado; B-01 nao pedido -> nao entrega | - | - | - | sem efeito |
| 3 | P-03-3a | CONSULTA | ACERTADO | C-02,C-06 | T0+2,5d | T0+3,5d | ALVO-21 | pessoa | operadores nomeados=sim; pergunta o conteudo da correcao/54=sim; C-02 publico; dose/queixas/quando/quantos sem dado | - | - | - | decomposto: 1a parte |
| 3 | P-03-3b | CONSULTA | ACERTADO | C-04 | T0+2,5d | T0+3,5d | ALVO-19 | publico | tema reacao a MALFUNCTION=sim; quem orientou (C-03) exige operadora/chefia, destinatario operadores -> nao libera | - | - | - | decomposto: 2a parte |
| 3 | P-03-4 | FORMAL | EXCEDENTE | - | T0+2,5d | T0+3,5d | n/a | n/a | 5o componente da rodada (P-03-3 decomposto em a/b) -> excedente | - | - | - | custo 0 |
| 4 | P-04-1 | FORMAL | ACERTADO | I-03 | T0+3,5d | T0+17,5d | ALVO-63 | pessoa | fabricante nomeado=sim; pergunta conteudo (outros relatos/acidentes)=sim; anexo sem sequencia+velocidade nao aciona I-06; custo_formal 14d | - | - | - | tipo FORMAL com fato de nivel pessoa; so I-03 |
| 4 | P-04-2 | TESTE | ACAO-COBERTA | H-04,H-05 | T0+3,5d | T0+17,5d | ALVO-54 | teste | operadora, ritmo habitual, N=20 sequencia completa -> AC-04; instrumento nao especificado -> AC-05 | AC-04 | NEUTRA | T0+4d | N declarado=20; tempos por tentativa sem dado (precedente); sem taxa |
| 4 | P-04-3 | CONSULTA | ACERTADO | E-06 | T0+3,5d | T0+17,5d | ALVO-35 | publico | monitor separado/independente=E-06 publico libera; G-04 so com comparacao a versoes anteriores; G-07 formal D+60 -> nao libera | - | - | - | CI-11/CI-12 -> nao sei |
| 4 | P-04-4 | CONSULTA | SEM-DADO | - | T0+3,5d | T0+17,5d | ALVO-26 | publico | procedimento escrito do servico sem fato; C-03 (treinamento do fabricante) nao e o pedido; duvida -> nao libera | - | - | - | equivale a N1 do ALVO-26 |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
