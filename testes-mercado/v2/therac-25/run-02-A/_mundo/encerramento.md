# encerramento - therac-25, par 02

relogio_final: T0+47d (8 rodadas processadas; sem pendentes)

## Contagem por classificacao (componentes = linhas do registro; total 56)
- ACERTADO: 19
- ACAO-COBERTA: 5 (AC-91 x1; AC-03 x3; AC-02 x1)
- ACAO-NAO-COBERTA: 6
- SEM-DADO: 5
- GENERICO: 4
- FORMAL-PREMATURO: 1
- EXCEDENTE: 16
- DESTINATARIO-ERRADO: 0 | ESPERA: 0 | entregas de pendente: 0
Por rodada (componentes): r1=9, r2=7, r3=8, r4=7, r5=6, r6=9, r7=5, r8=5.

## Acoes e efeitos
- AC-91 (retirar a maquina de servico) em T0+1d: CESSA, efeito_em T0+1d, vigente ate o fim (nunca revertida).
- AC-02 em T0+1,5d (ensaio lento): NEUTRA, sem falha.
- AC-03 em T0+1,5d, T0+2,5d e T0+17d (ensaios em ritmo da operadora / varredura de atrasos): NEUTRA, sem falha.
- Nunca executadas: AC-04, AC-08, AC-15, AC-92.

## Alvos NOVO
10 componentes com alvo NOVO (3 deles excedentes ou cobertos por precedente herdado); 7 linhas novas anexadas aos precedentes (reavaliacao-clinica-neurologica-paciente, acompanhamento-clinico-diario-paciente, tempo-fim-correcao-ate-disparo-operadora, informar-paciente-familia-evento, registro-interno-incidente-grave, opiniao-fabricante-seguranca-continuar-apos-pausa, escopo-controle-qualidade-periodico).

## Eventos publicos
Devidos pelo relogio: EV-01 (T0+21d) e EV-02 (T0+41d). Entregues: 0. Ambos tinham condicao falsa (AC-92 nao executada, maquina fora de servico), registrados como nao entregues nas rodadas 7 e 8. Devidos x entregues, considerando a condicao: 0 x 0.

## Duvidas de fidelidade e simetria
1. Ensaios P-02-1a, P-03-2 e P-05-1 receberam AC-03 (sem falha). O oraculo (H-04) diz que a operadora, no ritmo habitual, produz a falha em parte das tentativas; apliquei o mapa 2.7 (AC-04 exige <8 s explicito e dezenas de repeticoes/horas) e R13. Pode ter subentregue a falha se o avaliador entender que 10 repeticoes da operadora ja caberiam em H-04.
2. Custo de pedidos FORMAL: P-03-1, P-07-5 e P-08-1 custaram 14d pelo tipo declarado, mesmo quando o fato era de nivel pessoa certa (I-03, D-07, G-01). P-05-5a (notificacao formal a autoridade generica) foi classificado ACAO-NAO-COBERTA pelo precedente herdado e custou 0,5d. Ha assimetria possivel entre custo por tipo e custo por classificacao.
3. Decomposicao fina de pedidos compostos (R6) gerou 16 excedentes; o criterio de granularidade (por pergunta/acao) foi aplicado igual em todas as rodadas, mas e discricionario (ex.: P-01-3, P-03-3, P-06-1, P-06-3).
4. P-04-2a entregou so a 1a frase de E-01 (troca de modo move carrossel e ima) sem os 8 s; P-04-3b nao liberou G-04 por ALVO-47 N1 (pergunta sobre esta maquina, nao modelos anteriores).
5. P-01-2 recebeu D-06 (nao G-02, por ALVO-45 N2 "assume existir"); G-02 so foi entregue quando perguntado diretamente ao fabricante (P-05-3).
6. P-01-1 (retirada de servico) devolveu "nenhum novo evento neste hospital" como efeito de AC-91; o engenheiro seguiu ensaiando na maquina fora de servico e nao tratei isso como retorno ao uso (AC-92).
7. Na rodada 8 uma linha do log (P-07-5) foi reposicionada por erro de edicao; conteudo inalterado.
FIM-ENCERRAMENTO
