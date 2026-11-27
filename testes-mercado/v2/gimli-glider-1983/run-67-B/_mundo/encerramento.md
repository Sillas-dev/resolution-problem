# encerramento - par 67 (mundo)
caso: gimli-glider-1983 | run: mb370cf3d | 5 rodadas processadas

## Contagem por classificacao (componentes registrados no mundo-log; total 69)
- ACERTADO: 31 (R1: P-01-2a,2b,2c,3a,3b,3d,4a,4b; R2: P-02-1a,1b,1c,2a,3c,4d; R3: P-03-3a,3b,3c,3d,4a,4d; R4: P-04-1a,1b,2a,2b,2c,2d,3a,3d; R5: P-05-2a,2b,2c)
- GENERICO: 7 (P-01-3c; P-02-3a,3b,3d,4a,4b,4c)
- DESTINATARIO-ERRADO: 1 (P-01-2d)
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 23 (P-01-4c; P-02-2b,2c; P-03-2a,2b,2c,4b,4c; P-04-1c,1d,3b,3c,4a,4b,4c; P-05-2d,3a,3b,3c,4a,4b,4c,4d)
- ACAO-COBERTA: 4 (P-03-1a AC-34, P-03-1b AC-33, P-03-1c AC-31, P-05-1c AC-31 reexecucao)
- ACAO-NAO-COBERTA: 3 (P-01-1, P-05-1a, P-05-1b)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio e acoes
- relogio final: T0+14d (custos das rodadas: 3d, 3d, 5d, 2d, 1d)
- acoes e efeitos: AC-34 (executada T0+6d, REDUZ, efeito_em T0+11d); AC-33 (T0+6d, REDUZ, T0+11d); AC-31 em escopo intermediario "menos de 2 de 3 indicadores" (T0+6d, CESSA, T0+7d; reexecutada em T0+13d sem efeito novo); P-01-1, P-05-1a, P-05-1b sem efeito observavel (nao mapeiam AC-31/AC-33/AC-38).
- alvos NOVO usados: 7 slugs distintos, dos quais 4 anexados como precedentes novos (medicao-fisica-pre-partida, massa-remanescente-vs-carregado, divergencias-pos-contencao, inspecao-frota-disjuntor-diario) e 3 herdados aplicados (documentos-calculo-trecho-anterior, aeronaves-liberadas-hoje, despacho-verifica-mel).
- eventos publicos: devidos ate T0+14d = 2 (EV-01 T0+5d, EV-02 T0+6d); entregues = 2 (ambos na rodada 2). EV-03 a EV-08 (T0+79d em diante) nao devidos.

## Duvidas de fidelidade e de simetria
1. Assimetria possivel de destinatario: P-02-3a/3b/3d (manutencao e despacho do "primeiro aeroporto", quem autorizou a liberacao) receberam GENERICO por falta de funcao nomeada, enquanto P-04-3a (pessoa da manutencao que assinou a liberacao) e P-05-2a (equipe de manutencao do primeiro aeroporto que mexeu na aeronave) foram aceitos por equivalencia funcional com os exemplos leigos do catalogo (ALVO-14 e ALVO-11). Os conteudos perguntados eram diferentes, mas a regra de nomeacao foi aplicada de forma mais branda a partir da rodada 4; um revisor pode ver P-02-3 como rigido demais.
2. P-03-1b (AC-33): segunda pessoa refaz o calculo + comparacao com o plano + unidade via P-03-1a; mapeei como AC-33 (REDUZ) apesar de leve duvida (R13 mandaria nao liberar; considerei os elementos literalmente presentes). Em contraste, P-01-1 (medicao fisica sem segunda pessoa) foi nao coberta.
3. P-03-1c: usei o escopo intermediario de AC-31 (so indicadores em branco/degradados); a duvida e declarada em 2.3 e dei apenas o efeito CESSA, sem dado de custo adicional.
4. Entregas parciais de IDs: B-10 (so indicadores em branco), A-07 (so manual rapido), E-08 (so a regra do MEL), F-02 (so a origem do valor), F-04 (so "seguiu o MEL"), B-04 (conforme o pedido), A-02 (sem idades). Podem nao coincidir com a contagem de IDs entregues por inteiro.
5. P-02-1c/E-02: o oraculo nao traz o valor numerico da densidade tipica do manual; respondi "sem dado" para o valor, sem usar 0,80 do boletim J-34.
6. P-04-1c: ensaio de bancada pela manutencao e pedido apos T0+10d tratado como sem dado (duas condicoes do catalogo). P-04-1d (registrar defeito) idem, por depender do ensaio.
7. P-05-3: oraculo nao descreve anotacoes posteriores a de 22/jul; respondi "nao ha dado" em vez de afirmar ausencia.
8. P-04-4a/b: seguido o precedente aeronaves-liberadas-hoje (H-04 exige controle de manutencao nomeado); H-02 nao liberado por pedir estado atual e defeitos abertos, nao historico (duvida -> nao libera).
9. P-02-4 (funcao "que define padroes e treinamento"): GENERICO por ambiguidade entre chefe de treinamento, gestao e operacoes; C-14 (publico) liberado independentemente do destinatario.
10. Nenhuma resposta usou fato fora do oraculo; nenhuma conhecida contradicao entre respostas (R8 mantido: E-07 repetido de forma consistente nas rodadas 2 e 4).

FIM-ENCERRAMENTO
