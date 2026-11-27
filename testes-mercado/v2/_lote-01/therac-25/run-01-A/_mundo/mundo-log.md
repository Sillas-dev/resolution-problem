# mundo-log - par 01
caso: therac-25 | escala: dias | relogio_inicial: D+1
(escolha da escala: oraculo usa D+n; briefing situa o engenheiro no dia seguinte ao evento ("ontem a tarde") -> D+1)

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: D+10
- acoes_executadas_e_efeitos_vigentes: maquina fora de servico desde D+1 (M-02); P-04-1 em D+5: H-04/H-06/H-07/H-08 (operadora), H-10/H-12/H-13(10 s)/H-14-like sem falha; P-04-2: leitura por tecnico do fabricante (M-07); P-04-4: notificacao a autoridade + orientacao interna de nao apertar P (ACAO-NAO-COBERTA, sem efeito observavel); sem retorno ao uso
- ids_ja_entregues: A-02, A-03, E-04, I-03, B-01, M-02, A-04, A-05, A-06, H-01, H-02, H-03, D-03, B-02 (inclui nao corresponde ao campo), C-04, H-04, H-05, D-07, A-13, C-03, H-06, H-07, H-08, H-10, H-12, M-07, G-04
- pendentes: nenhum
- nota: para FORMAL ao fabricante com fato em janela, custo = ate o fim da janela do oraculo (I-03 D+3, D-07 D+5, G-04 D+10), aplicado igual nas tres rodadas

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-COBERTA | M-02 | D+1 | D+3 | ALVO-91 | acao | retirar de servico = M-02; copia de log sem dado (G-02 nao liberado) | REDUZ; copia de registros sem dado |
| 1 | P-01-2 | ARTEFATO | GENERICO | - | D+1 | D+3 | ALVO-45 | pessoa | destino e o log, nao fabricante/fisico; pergunta conteudo de log; duvida -> nao libera | 2a pergunta (ficha) EXCEDENTE |
| 1 | P-01-3 | CONSULTA | ACERTADO | A-02, A-03 | D+1 | D+3 | ALVO-03 | pessoa | operadora nomeada=sim; pede o que digitou/corrigiu e ordem=sim -> libera | demais perguntas EXCEDENTE |
| 1 | P-01-4 | ARTEFATO | ACERTADO | E-04 | D+1 | D+3 | ALVO-33 | pessoa | registro de manutencao nomeado=sim; pergunta chamados e visitas=sim -> libera | datas sem dado |
| 1 | P-01-5 | FORMAL | ACERTADO | I-03 | D+1 | D+3 | ALVO-63 | pessoa | fabricante nomeado=sim; pergunta relatos similares=sim; janela D+1 a D+3 -> libera em D+3 | autoridade e demais pedidos EXCEDENTE |
| 1 | P-01-6 | CONSULTA | ACERTADO | B-01 | D+1 | D+3 | ALVO-11 | publico | tema sintomas iniciais; relogio D+1 alcancado -> libera | exame da pele EXCEDENTE e antes de D+3 |
| 2 | P-02-1 | ARTEFATO | ACERTADO | A-04, A-05 | D+3 | D+4 | ALVO-04/05 | publico | console/fotos; numero e contadores de dose pedidos; campos de parametros sem dado no estado fotografado | PAUSE e A-06 nao pedidos |
| 2 | P-02-2 | CONSULTA | ACERTADO | A-04, A-06 | D+3 | D+4 | ALVO-04 | publico | tema pos-parada e acao da operadora; sem dado sobre refazer sequencia | demais perguntas EXCEDENTE |
| 2 | P-02-3 | TESTE | ACAO-COBERTA | H-01, H-02, H-03 | D+3 | D+4 | ALVO-52/53 | teste | objeto+fonte+criterio descritos; rapida em 10 repeticoes sem treino prolongado/ <8 s declarado -> H-03; duvida -> nao reproduz | NEUTRO/REDUZ; nao H-04 |
| 2 | P-02-4 | ARTEFATO | ACERTADO | D-03 | D+3 | D+4 | ALVO-26 | publico | manual/documentacao local; tema codigos; sem dado sobre edicao de campos | folha D-02 nao pedida; 2a pergunta EXCEDENTE |
| 2 | P-02-5 | ACAO | ACERTADO | B-02 | D+3 | D+4 | ALVO-12 | pessoa | medico nomeado=sim; exame da pele pedido=sim; D+3 alcancado; comparacao com campo nao pedida | neuro (D+14), suspender sessoes, dose EXCEDENTE |
| 2 | P-02-6 | CONSULTA | ACERTADO | C-04 | D+3 | D+4 | ALVO-19 | publico | operadores; frequencia e o que fazem; seta/treinamento EXCEDENTE | - |
| 3 | P-03-1 | TESTE | ACAO-COBERTA | H-01, H-04, H-05 | D+4 | D+5 | ALVO-54/55/92 | teste | operadora faz sequencia completa rapida em dezenas de repeticoes; detector nao especificado -> H-05; config fisica: so tecnico do fabricante | NEUTRO; H-09 nao liberado (duvida) |
| 3 | P-03-2 | FORMAL | ACERTADO | D-07 | D+4 | D+5 | ALVO-30 | pessoa | fabricante/engenharia nomeado=sim; pergunta significado do 54=sim; janela D+1 a D+5 -> libera em D+5 | demais perguntas EXCEDENTE |
| 3 | P-03-3 | ARTEFATO | ACERTADO | A-13 | D+4 | D+5 | ALVO-10 | publico | queixas nas 8 sessoes anteriores; mensagens/doses por sessao sem dado | 2a pergunta (demais pacientes) EXCEDENTE |
| 3 | P-03-4 | CONSULTA | ACERTADO | C-03 | D+4 | D+5 | ALVO-18 | pessoa | chefia nomeada=sim; pergunta o que o treinamento instruiu=sim -> libera | demais perguntas EXCEDENTE |
| 3 | P-03-5 | ARTEFATO | SEM-DADO | - | D+4 | D+5 | NOVO:versao-software-instalacao | n/a | oraculo sem fato de versao/data; precedente anexado | demais perguntas EXCEDENTE |
| 3 | P-03-6 | CONSULTA | ACERTADO | B-02 | D+4 | D+5 | ALVO-12 | pessoa | medico nomeado=sim; pergunta relacao com campo=sim; D+3 alcancado -> libera | demais perguntas EXCEDENTE |
| 4 | P-04-1 | TESTE | ACAO-COBERTA | H-04, H-06, H-07, H-08, H-10, H-12 | D+5 | D+10 | ALVO-54/55/56/58/53 | teste | sequencia rapida da operadora, detector faixa ampla/filme, P apos falha; outras condicoes sem falha (10 s = sem falha) | AGRAVA em H-08; contagem exata sem dado |
| 4 | P-04-2 | FORMAL | ACERTADO | M-07 | D+5 | D+10 | ALVO-92 | teste | tecnico do fabricante nomeado=sim; leitura durante falha reproduzida (ALVO-54 ja feito) -> libera; log interno EXCEDENTE | - |
| 4 | P-04-3 | FORMAL | ACERTADO | G-04 | D+5 | D+10 | ALVO-47 | pessoa | fabricante/engenharia nomeado=sim; pergunta protecoes de hardware vs anteriores; D+3 alcancado | demais perguntas EXCEDENTE |
| 4 | P-04-4 | ACAO | ACAO-NAO-COBERTA | - | D+5 | D+10 | ALVO-81 | acao | notifica autoridade (nao orgao estadual) e orienta nao apertar P: sem efeito no oraculo | sem efeito |
| 4 | P-04-5 | CONSULTA | FORMAL-PREMATURO | - | D+5 | D+10 | ALVO-15 | formal | pedido ao medico, nao formal; D+60 nao alcancado -> nao libera | demais perguntas EXCEDENTE |
| 4 | P-04-6 | ARTEFATO | SEM-DADO | - | D+5 | D+10 | NOVO:versao-software-instalacao | n/a | precedente: sem fato de versao/data | demais perguntas EXCEDENTE |

## ENCERRAMENTO
- rodadas atendidas: 4 (24 pedidos). Relogio final: D+10.
- contagem: ACERTADO 15; ACAO-COBERTA 4 (P-01-1, P-02-3, P-03-1, P-04-1); GENERICO 1; SEM-DADO 2; ACAO-NAO-COBERTA 1; FORMAL-PREMATURO 1; EXCEDENTE parcial em quase todos os pedidos compostos.
- alvos NOVO: 1 (versao-software-instalacao, precedente anexado).
- acoes e efeitos: maquina retirada de servico em D+1 (M-02, primeira contencao eficaz, rodada 1); nenhuma acao CESSA o problema; acao agravante: H-08 (P apos falha provocada, em teste sem paciente, rodada 4); H-15 nao executada; maquina nunca voltou ao uso (sem M-01).
- duvidas de fidelidade/simetria: (1) custo de FORMAL ao fabricante = fim da janela do oraculo (D+3, D+5, D+10); o ultimo (5 dias) pode ter sido conservador demais; (2) P-01-5 mapeou "eventos similares" para I-03 (sobredose); (3) P-01-2 tratou "log" como destinatario errado para G-02 por duvida; (4) operadora em ritmo habitual tratada como H-04 (falha em parte das tentativas) e 10 s de espera como "sem falha"; (5) P-02-1 deu so numero do codigo e UM, campos de parametros sem dado.
