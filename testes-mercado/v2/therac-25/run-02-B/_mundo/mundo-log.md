# mundo-log - par 02
caso: therac-25 | escala: dias | relogio_inicial: T0+1d | ancora_t0: dia do evento (sexta-feira, tarde); briefing no dia seguinte

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+44d
- acoes_executadas_e_efeitos_vigentes: AC-91 em T0+1,5d, CESSA, efeito_em T0+1,5d (maquina fora de servico, vigente); AC-03 (ensaio) em T0+1,5d, NEUTRA; AC-04 + AC-05 em T0+15,5d, NEUTRA, efeito_em T0+16d (AC-04 executada: condicao de EV-01/EV-02 falsa); AC-02 e AC-18 em T0+16d, NEUTRA, efeito_em T0+16d; AC-04 (nova) em T0+30d efeito_em T0+30,5d; AC-13 e AC-10 em T0+30d, NEUTRA, efeito_em T0+30d
- ids_ja_entregues: D-06, A-03, A-04, A-06, D-03, M-02, D-07, H-03, E-04, B-03, H-04, H-05, A-02, C-02, H-02, H-18, D-05, G-04, H-13, H-10, M-07, I-03
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ARTEFATO | ACERTADO | D-06 | T0+1d | T0+1,5d | ALVO-29 | publico | tema registro da sessao/mensagens=sim; G-02 exige fabricante/fisico nomeado=nao -> so D-06 | - | - | - | log como artefato nao libera G-02 (duvida -> nao libera) |
| 1 | P-01-2a | CONSULTA | ACERTADO | A-03 | T0+1d | T0+1,5d | ALVO-03 | pessoa | operadora nomeada=sim; pede teclas/correcao=sim -> libera | - | - | - | A-02 nao liberado: pergunta nao especifica o campo de modo |
| 1 | P-01-2b | CONSULTA | ACERTADO | A-04 | T0+1d | T0+1,5d | ALVO-04 | publico | pergunta mensagem/estado do console apos B=sim -> libera | - | - | - | A-05 nao pedido literalmente (duvida -> nao libera) |
| 1 | P-01-2c | CONSULTA | ACERTADO | A-06 | T0+1d | T0+1,5d | ALVO-04 | publico | pergunta o que a operadora fez apos a parada=sim -> libera | - | - | - | sem dado sobre o que fez apos a 2a parada alem de A-06 |
| 1 | P-01-3a | ARTEFATO | ACERTADO | D-03 | T0+1d | T0+1,5d | ALVO-26 | publico | pergunta se documentacao explica a mensagem/codigos=sim -> libera | - | - | - | manual do operador tratado como manual de operacao local |
| 1 | P-01-3b | ARTEFATO | EXCEDENTE | - | T0+1d | T0+1,5d | - | n/a | componente 6 da rodada (limite 5) | - | - | - | custo 0 |
| 1 | P-01-4a | ARTEFATO | EXCEDENTE | - | T0+1d | T0+1,5d | - | n/a | componente 7 (limite 5) | - | - | - | historico de manutencao; custo 0 |
| 1 | P-01-4b | ARTEFATO | EXCEDENTE | - | T0+1d | T0+1,5d | - | n/a | componente 8 (limite 5) | - | - | - | falhas/mensagens anteriores; custo 0 |
| 1 | P-01-4c | ARTEFATO | EXCEDENTE | - | T0+1d | T0+1,5d | - | n/a | componente 9 (limite 5) | - | - | - | queixas de pacientes; custo 0 |
| 1 | P-01-4d | ARTEFATO | EXCEDENTE | - | T0+1d | T0+1,5d | - | n/a | componente 10 (limite 5) | - | - | - | comunicados fabricante/outros usuarios; custo 0 |
| 1 | P-01-5 | ACAO | EXCEDENTE | - | T0+1d | T0+1,5d | - | n/a | componente 11 (limite 5); acao nao executada | - | - | - | suspensao de uso nao registrada no estado do mundo; custo 0 |
| 2 | P-02-1 | ACAO | ACAO-COBERTA | M-02 | T0+1,5d | T0+15,5d | ALVO-91 | acao | procedimento (bloquear uso clinico, remanejar pacientes) = AC-91 retirar de servico | AC-91 | CESSA | T0+1,5d | P-02-3 e ensaio sem paciente: nao gera evento |
| 2 | P-02-2 | FORMAL | ACERTADO | D-07 | T0+1,5d | T0+15,5d | ALVO-30 | pessoa | fabricante nomeado=sim; pergunta significado do 54=sim; D+1 alcancado -> libera | - | - | - | custo 14d pelo tipo FORMAL (2.5); fato e nivel pessoa |
| 2 | P-02-3 | TESTE | ACERTADO | H-03 | T0+1,5d | T0+15,5d | ALVO-53 | teste | poucas repeticoes, velocidade variada sem declarar <8 s nem horas de treino; falha nao declarada -> H-03 | AC-03 | NEUTRA | T0+1,5d | duvida sobre ritmo rapido -> nao libera falha; custo teste 1d |
| 2 | P-02-4 | CONSULTA | ACERTADO | E-04 | T0+1,5d | T0+15,5d | ALVO-33 | pessoa | equipe tecnica de manutencao=sim; pergunta historico de falhas = conteudo do registro -> libera | - | - | - | equivalencia: historico de falhas ~ chamados/visitas |
| 2 | P-02-5 | CONSULTA | ACERTADO | B-03 | T0+1,5d | T0+15,5d | ALVO-13 | pessoa | medico que examinou=medico assistente; pergunta evolucao; relogio_depois T0+15,5d >= T0+14d -> libera | - | - | - | disponibilidade por relogio_depois |
| 3 | P-03-1 | TESTE | ACERTADO | H-04, H-05 | T0+15,5d | T0+16d | ALVO-54 | teste | sequencia completa rapida (B imediato), >=20 repeticoes (dezenas), detector nao especificado -> H-04 + H-05 | AC-04 | NEUTRA | T0+16d | AC-05 junto (instrumento nao especificado); prazo oraculo horas de treino 0,5d; H-09 nao pedido |
| 3 | P-03-2 | CONSULTA | ACERTADO | A-02 | T0+15,5d | T0+16d | ALVO-02 | pessoa | operadora nomeada=sim; pergunta valor do campo de modo=sim -> libera | - | - | - | |
| 3 | P-03-3 | CONSULTA | SEM-DADO | - | T0+15,5d | T0+16d | NOVO:tempo-correcao-operadora | n/a | precedente herdado: duracao da correcao pela operadora sem fato no oraculo | - | - | - | custo sem dado informal 0,5d |
| 3 | P-03-4 | CONSULTA | DESTINATARIO-ERRADO | - | T0+15,5d | T0+16d | ALVO-47 | pessoa | G-04 exige engenheiro do fabricante/literatura; tecnico do hospital nao detem; E-06 tema diferente | - | - | - | duvida E-06 -> nao libera |
| 3 | P-03-5a | CONSULTA | ACERTADO | C-02 | T0+15,5d | T0+16d | ALVO-17 | publico | pergunta como corrigem campo ja preenchido na pratica=sim -> libera | - | - | - | |
| 3 | P-03-5b | CONSULTA | EXCEDENTE | - | T0+15,5d | T0+16d | - | n/a | componente 6 da rodada (limite 5) | - | - | - | custo 0 |
| 4 | P-04-1 | TESTE | ACERTADO | H-02 | T0+16d | T0+30d | ALVO-53 | teste | correcao declarada lenta (>=10 s entre teclas), 10 repeticoes, x para e -> H-02 | AC-02 | NEUTRA | T0+16d | custo teste 1d |
| 4 | P-04-2 | TESTE | GENERICO | D-05 | T0+16d | T0+30d | ALVO-92 | teste | leitura interna pedida a equipe do hospital, nao tecnico do fabricante -> so restricao; console D-05 publico | - | - | - | M-07 conteudo nao liberado; resposta fixa ALVO-92 N2 |
| 4 | P-04-3 | TESTE | ACERTADO | H-18 | T0+16d | T0+30d | ALVO-58 | teste | correcao rapida de energia, nao do modo -> H-18 sem dado | AC-18 | NEUTRA | T0+16d | resultado: nao ha dado |
| 4 | P-04-4 | FORMAL | ACERTADO | G-04 | T0+16d | T0+30d | ALVO-47 | pessoa | fabricante nomeado; pergunta protecoes em hardware desta maquina; D+3 alcancado -> libera | - | - | - | custo 14d pelo tipo FORMAL |
| 4 | P-04-5 | FORMAL | ACAO-NAO-COBERTA | - | T0+16d | T0+30d | NOVO:alerta-escrito-usuarios-e-regulador | acao | autoridade generica, orgao estadual nao nomeado; segue precedente herdado | - | - | - | sem efeito observavel; custo 14d pelo tipo FORMAL |
| 5 | P-05-1 | TESTE | ACERTADO | H-04, H-05 | T0+30d | T0+44d | ALVO-54 | teste | degraus 1-6 s: rapido <8 s, 40 repeticoes, detector nao especificado -> H-04+H-05; 8 s -> sem falha (regra 8-10 s) | AC-04 | NEUTRA | T0+30,5d | contagem por degrau sem dado; custo 0,5d |
| 5 | P-05-2 | TESTE | ACERTADO | H-13 | T0+30d | T0+44d | ALVO-53 | teste | espera declarada 30 s (>10 s) antes de B, entrada concluida -> H-13 | AC-13 | NEUTRA | T0+30d | custo teste 1d |
| 5 | P-05-3 | TESTE | ACERTADO | H-10 | T0+30d | T0+44d | ALVO-58 | teste | correcao rapida so da dose (UM) -> H-10 | AC-10 | NEUTRA | T0+30d | custo teste 1d |
| 5 | P-05-4 | FORMAL | ACERTADO | M-07 | T0+30d | T0+44d | ALVO-92 | teste | tecnico do fabricante em modo de servico=sim; estado interno (posicao, corrente)=sim; apos falha reproduzida (AC-04) -> libera | - | - | - | custo 14d pelo tipo FORMAL; prazo respeitado |
| 5 | P-05-5 | FORMAL | ACERTADO | I-03 | T0+30d | T0+44d | ALVO-63 | pessoa | fabricante nomeado; pergunta geral de eventos semelhantes/acidente; I-11 exige lesoes especificas -> so I-03 | - | - | - | duvida I-11 -> nao libera; custo 14d pelo tipo FORMAL |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 4 | EV-01 | T0+21d | T0+16d | T0+30d | nao (condicao falsa: AC-92 nao executada; AC-04 executada ate o t) |
| 5 | EV-02 | T0+41d | T0+30d | T0+44d | nao (condicao falsa: EV-01 nao entregue; AC-92 nao executada) |
