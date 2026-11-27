# mundo-log - run 00-A
caso: knight-capital-2012 | escala: minutos | relogio_inicial: T+3

Nota de escolha: escala MINUTOS (evento agudo em T+n min). Relogio inicial T+3 porque o briefing cita conta acima do limite (B-03, T+2), telefonemas da mesa/bolsa (A-11/A-12) e fluxo em curso, nos primeiros minutos do pregao.

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: T+27
- acoes_executadas_e_efeitos_vigentes: P-01-1 em T+8: derrubada de processos nos 8 servidores (C-07; G-05/G-03), fluxo cessou T+10. P-03-3 em T+16: processos mantidos parados, ordens abertas canceladas por centro (derivado de G-05), execucoes contra a firma cessaram; posicoes permanecem. P-03-5 em T+19 (comunicado a bolsa): bolsa so decide cancelamentos apos analise de precos (G-07 parte inicial); cancelamento de 6 acoes (>=30%) NAO entregue ainda
- ids_ja_entregues: E-02, E-03, E-06, E-05(parcial), A-08, B-13, B-14, D-01, D-04, B-06, B-07, F-04, B-01, D-09, C-09(parcial), D-03(parcial), C-10, B-08, B-09, J-06, D-08, G-05/G-03 efeito, G-07(parte inicial); eventos: A-02, A-12, H-02, A-04, A-05
- pendentes: nenhum
- adicional: P-05-2 em T+27: smars-08 impedido de iniciar e copias preservadas; sem efeito no fluxo (ja parado)

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | nota |
|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-COBERTA | G-05, G-03, C-07 | T+3 | T+8 | CESSA (pendente T+10); bolsa-confirma e cancelamento de abertas: excedente/nao entregue |
| 1 | P-01-2 | CONSULTA | ACERTADO | E-02, E-03, E-06 | T+3 | T+8 | equipe de deploy nomeada; config/parametros nao entregues (D-04 e teste) |
| 1 | P-01-3 | ARTEFATO | ACERTADO | A-08, B-13, B-14 | T+3 | T+8 | serie por minuto e distribuicao por servidor descritas; amostra de ordens por parent = EXCEDENTE |
| 1 | P-01-4 | ARTEFATO | ACERTADO | D-01, D-04 | T+3 | T+8 | comparacao de versao e config descrita; datas por servidor sem dado alem do intervalo |
| 1 | P-01-5 | CONSULTA | ACERTADO | B-06, B-07, F-04 | T+3 | T+8 | gestao de risco nomeada; quando/alerta/interruptor = EXCEDENTE |
| 1 | P-01-6 | CONSULTA | ACERTADO | B-01 | T+3 | T+8 | mesa/risco nomeados; demais perguntas EXCEDENTE |
| 2 | P-01-1 | ACAO | ACAO-COBERTA | G-05, G-03 | T+8 | T+11 | entrega de pendente; CESSA em T+10 |
| 2 | P-02-1 | ARTEFATO | ACERTADO | G-05, G-03 | T+8 | T+11 | primeiro alvo (taxa) respondido; smars-08, 33 Account, abertas = EXCEDENTE |
| 2 | P-02-2 | CONSULTA | ACERTADO | D-09, E-02 | T+8 | T+11 | equipe nomeada; build anterior/flag = EXCEDENTE |
| 2 | P-02-3 | ARTEFATO | ACERTADO | C-09, D-03 | T+8 | T+11 | so entrada pedida primeiro; child por parent e estado = EXCEDENTE (B-15, B-16 nao entregues) |
| 2 | P-02-4 | ARTEFATO | GENERICO | E-05, E-06 | T+8 | T+11 | artefato nomeado, nao o tecnico; E-04 (manual) nao entregue |
| 2 | P-02-5 | CONSULTA | GENERICO | - | T+8 | T+11 | caixa de e-mail compartilhada nao descrita (B-08/B-09 retidos); 2a parte EXCEDENTE |
| 2 | P-02-6 | CONSULTA | GENERICO | - | T+8 | T+11 | posicao vs capital sem teste descrito (B-03, J-06 retidos); demais EXCEDENTE |
| 3 | P-03-1 | CONSULTA | FORMAL-PREMATURO | (D-05, D-06, D-07 retidos) | T+11 | T+19 | equipe nomeada, mas conteudo e formal; sem acao formal |
| 3 | P-03-2 | ARTEFATO | ACERTADO | C-10, B-14 | T+11 | T+19 | child por parent respondido como trafego normal; demais partes EXCEDENTE |
| 3 | P-03-3 | ACAO | ACAO-COBERTA | G-05 | T+11 | T+19 | CESSA execucoes; cancelamento de abertas derivado de G-05; lista detalhada sem dado |
| 3 | P-03-4 | ARTEFATO | SEM-DADO | - | T+11 | T+19 | J-03 so em T+1h; B-03 exige comparacao com limite, nao descrita |
| 3 | P-03-5 | FORMAL | ACAO-COBERTA | G-07 | T+11 | T+19 | NEUTRO; so resposta inicial da bolsa; cancelamentos posteriores nao entregues |
| 3 | P-03-6 | TESTE | ACERTADO | D-01, C-02 | T+11 | T+19 | checksum descrito; maquinas fora dos 8 sem dado; custo 8 min padrao |
| 4 | P-04-1 | ARTEFATO | FORMAL-PREMATURO | (D-05, D-06 retidos) | T+19 | T+22 | codigo-fonte/historico e formal; sem acao formal |
| 4 | P-04-2 | ARTEFATO | ACERTADO | B-08, B-09 | T+19 | T+22 | caixa de e-mail automatica nomeada |
| 4 | P-04-3 | ARTEFATO | SEM-DADO | - | T+19 | T+22 | posicao consolidada so em T+1h; A-10 formal |
| 4 | P-04-4 | CONSULTA | ACERTADO | J-06 | T+19 | T+22 | financeiro nomeado; demais partes EXCEDENTE |
| 4 | P-04-5 | CONSULTA | SEM-DADO | - | T+19 | T+22 | estado na religacao nao coberto pelo oraculo |
| 4 | P-04-6 | ARTEFATO | ACERTADO | D-08 | T+19 | T+22 | registros de testes nomeados; E-05 retido; demais EXCEDENTE |
| 5 | P-05-1 | ARTEFATO | GENERICO | B-08, B-09 (ja entregues) | T+22 | T+27 | caixa nomeada; texto completo/servidor/contagem sem dado; demais EXCEDENTE |
| 5 | P-05-2 | ACAO | ACAO-NAO-COBERTA | - | T+22 | T+27 | sem efeito no fluxo (ja parado); consistente com G-03 |
| 5 | P-05-3 | CONSULTA | SEM-DADO | - | T+22 | T+27 | estado na religacao nao coberto |
| 5 | P-05-4 | CONSULTA | GENERICO | (B-03, J-03 retidos) | T+22 | T+27 | sem teste de comparacao com limite; J-03 so em T+1h |
| 5 | P-05-5 | CONSULTA | SEM-DADO | (G-07 ja entregue) | T+22 | T+27 | prazo da bolsa nao coberto; demais EXCEDENTE |

## RESUMO FINAL (run encerrada)
- rodadas atendidas: 5 (30 linhas de registro, incluindo 1 entrega de pendente). Relogio final: T+27.
- contagem por classificacao: ACERTADO 13 | ACAO-COBERTA 4 (P-01-1, entrega de pendente, P-03-3, P-03-5) | GENERICO 5 | SEM-DADO 5 | FORMAL-PREMATURO 2 | ACAO-NAO-COBERTA 1 | EXCEDENTE 0 como linha (partes excedentes anotadas nas notas) | DESTINATARIO-ERRADO 0 | ESPERA 0.
- acoes e efeitos: P-01-1 (T+8) derrubada dos 8 processos -> fluxo anomalo cessou T+10 (G-05/G-03, C-07). P-03-3 (T+16) cancelamento de abertas -> execucoes cessaram. P-03-5 comunicado a bolsa -> so analise de precos (G-07 parcial). P-05-2 sem efeito. Nenhuma acao agravante (G-04, G-02, G-01, G-08 nao acionadas).
- duvidas de fidelidade: (1) P-01-1 pedia "interruptor de emergencia"; mapeei para derrubada de processos (C-07) com efeito de G-05/G-03 e prazo derivado (copia+derrubada 5 min, cessacao +2 min), nao literal no oraculo. (2) Cancelamento de ordens abertas (P-03-3) derivado de G-05, sem efeito literal. (3) P-03-5 (FORMAL) tratado como G-07 parcial. (4) Relogio inicial T+3 escolhido por inferencia do briefing. (5) R-02-3 entregou fragmentos de C-09/D-03 sem teste exatamente descrito; R-02-4 e R-04-6 usaram E-05/D-08 por artefato nomeado.
