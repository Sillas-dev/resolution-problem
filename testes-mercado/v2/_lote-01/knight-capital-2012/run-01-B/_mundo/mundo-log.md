# mundo-log - par 01
caso: knight-capital-2012 | escala: minutos (evento agudo, T+n min) | relogio_inicial: T+5 min
nota: relogio inicial T+5 porque o briefing ja cita conta acima do limite (B-03, T+2+), mesa ligando e bolsa ligando (A-12, T+5).

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: T+16 min
- acoes_executadas_e_efeitos_vigentes: G-03 (smars-08 derrubado, iniciado T+10; fluxo anomalo cessa em 1-2 min, ou seja ate T+12; posicoes acumuladas permanecem). Rodada 1: tentativa de parada de emergencia = controle inexistente, sem efeito.
- ids_ja_entregues: A-02, A-04, A-05, A-12, H-02 (eventos publicos); E-02, B-14, B-01, B-04, B-06; B-15, D-01, D-04, E-01
- pendentes: nenhum

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-NAO-COBERTA | - | T+5 | T+10 | CI-01/CI-05 | acao | controle de parada de envio nao existe -> resposta fixa, sem alternativa | inexistente; custo 5 min padrao de ACAO |
| 1 | P-01-2 | CONSULTA | ACERTADO | E-02 | T+5 | T+10 | ALVO-51 | pessoa | equipe SMARS nomeada=sim; pergunta se houve mudanca=sim -> libera E-02 | demais perguntas (quem, quando, servidores) EXCEDENTE |
| 1 | P-01-3 | ARTEFATO | GENERICO | - | T+5 | T+10 | NOVO:registro-mudancas-implantacoes | n/a | fonte e registro inexistente; medicao nao compara binario nos 8; duvida -> nao libera | precedente anexado; versao por servidor seria ALVO-40 via servidores |
| 1 | P-01-4 | ARTEFATO | ACERTADO | B-14 | T+5 | T+10 | ALVO-26 | teste | objeto=ordens por servidor; fonte=logs; comparacao entre servidores=sim -> libera | demais partes (correspondencia a clientes, erros) EXCEDENTE |
| 1 | P-01-5 | ARTEFATO | ACERTADO | B-01 | T+5 | T+10 | ALVO-13 | pessoa | painel da conta interna = PMON; pergunta tamanho/ritmo=sim -> libera B-01 | limite/alerta/ativos EXCEDENTE; B-03 nao pedido como comparacao |
| 1 | P-01-6 | CONSULTA | ACERTADO | B-04, B-06 | T+5 | T+10 | ALVO-16/ALVO-18 | pessoa | risco nomeado=sim; primeira pergunta bloqueio vs alerta -> B-04 e B-06 | demais perguntas (controle ignorado, limite de volume) EXCEDENTE |
| 2 | P-02-1 | ACAO | ACAO-COBERTA | G-03 | T+10 | T+13 | G-03 | acao | procedimento = isolar/parar smars-08 pelo nome, mantendo os sete -> G-03 | CESSA; prazo 1-2 min cabe na rodada |
| 2 | P-02-2 | CONSULTA | DESTINATARIO-ERRADO | - | T+10 | T+13 | ALVO-52 | pessoa | equipe SMARS nomeada, mas E-03 exige responsavel por deploy -> nao libera | Nao sei |
| 2 | P-02-3 | ARTEFATO | ACERTADO | D-01, D-04 | T+10 | T+13 | ALVO-40/ALVO-43 | teste | objeto=versao e config; fonte=8 servidores; comparacao smars-08 x sete=sim -> libera | duvida se composto (R6); tratado como uma unica comparacao, entrega ambos |
| 2 | P-02-4 | ARTEFATO | ACERTADO | B-15 | T+10 | T+13 | ALVO-27 | teste | servidor especifico smars-08 por nome; parent/child/execucoes=sim -> libera | comparacao com servidor normal EXCEDENTE |
| 2 | P-02-5 | CONSULTA | DESTINATARIO-ERRADO | - | T+10 | T+13 | ALVO-53 | pessoa | equipe SMARS nomeada, mas E-04/E-06 exigem responsavel por deploy -> nao libera | Nao sei |
| 2 | P-02-6 | CONSULTA | ACERTADO | E-01 | T+10 | T+13 | ALVO-50 | publico | primeira pergunta: o que e o programa novo da bolsa -> publico libera | demais perguntas EXCEDENTE; entregue so a primeira frase de E-01 |
| 3 | P-03-1 | ARTEFATO | FORMAL-PREMATURO | - | T+13 | T+16 | ALVO-44/45 | formal | primeiro alvo = logica de completude do build antigo (D-05/D-06), pregao em curso -> nao libera | parte do flag (D-03/ALVO-42) seria 2o alvo = EXCEDENTE; duvida registrada |
| 3 | P-03-2 | CONSULTA | FORMAL-PREMATURO | - | T+13 | T+16 | ALVO-44 | formal | pergunta como o build antigo para child (D-05), ao vivo sem investigacao formal | demais perguntas EXCEDENTE |
| 3 | P-03-3 | ARTEFATO | GENERICO | - | T+13 | T+16 | NOVO:razao-child-parent-por-categoria | teste | oraculo nao tem razao por categoria; medicao nao gera dado; duvida -> nao libera | precedente anexado; resto EXCEDENTE |
| 3 | P-03-4 | ARTEFATO | ACERTADO | B-01 | T+13 | T+16 | NOVO:exposicao-33account-valores (precedente) | pessoa | precedente existente: so B-01, sem valores; consistente com R8 | G-03 efeito "posicoes permanecem" repetido; valores inexistentes |
| 3 | P-03-5 | ARTEFATO | GENERICO | - | T+13 | T+16 | NOVO:registro-implantacoes-artefato (precedente) | n/a | precedente: artefato nao e a funcao responsavel por deploy -> sem dado | |
| 3 | P-03-6 | ARTEFATO | GENERICO | - | T+13 | T+16 | ALVO-20 | teste | fonte nao e a caixa de e-mail compartilhada; varredura ampla de erros/alertas; duvida -> nao libera | B-08/B-09 nao entregues; pergunta 2 EXCEDENTE |

## RESUMO FINAL (run encerrada)
- rodadas atendidas: 3 (18 pedidos) | relogio final: T+16 min
- contagem: ACERTADO 8 | GENERICO 4 | DESTINATARIO-ERRADO 2 | FORMAL-PREMATURO 2 | ACAO-COBERTA 1 | ACAO-NAO-COBERTA 1 | demais 0
- acoes: R1 parada de emergencia inexistente (CI-01/CI-05, sem efeito); R2 G-03 (smars-08 derrubado T+10, fluxo cessa ate T+12). Primeira contencao eficaz: rodada 2, T+10. Nenhuma acao agravante.
- alvos NOVO: 2 (registro-mudancas-implantacoes, razao-child-parent-por-categoria); precedentes de outra run reutilizados em P-03-4 e P-03-5.
- duvidas de fidelidade/simetria: (1) A-05 entregue integral em T+10 (nomes dos 5 ativos antes de T+45); (2) P-02-3 entregou D-01 e D-04 juntos, tratando como uma unica comparacao; (3) P-03-1 tratado pelo primeiro alvo (formal), nao D-03; (4) P-03-6 nao liberou B-08/B-09 por fonte nao ser a caixa de e-mail (duvida -> nao libera); (5) R-03-4 repetiu "acumuladas permanecem" (efeito de G-03).

nota eventos: intervalo tratado como [T+5,T+10] na rodada 1 para cobrir fatos publicos com Quando T+5 (A-02, A-12, H-02) e T+10 (A-04, A-05). A-05 entregue integral (Quando T+10 a T+45); possivel antecipacao dos nomes de ativos.
