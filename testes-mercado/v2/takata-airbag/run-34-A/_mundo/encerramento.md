# encerramento - par 34 (caso takata-airbag)

## Contagem por classificacao (componentes avaliados, 5 rodadas; entregas de pendentes a parte)
- ACERTADO: 13 (r1: 3; r2: 3; r3: 2; r4: 4; r5: 1)
- GENERICO: 2 (P-01-2a, P-03-2)
- SEM-DADO: 1 (P-05-3)
- ACAO-COBERTA: 1 (P-05-1b = AC-23)
- ACAO-NAO-COBERTA: 3 (P-02-1, P-03-1, P-05-1a)
- EXCEDENTE: 10 (r1: P-01-2b, P-01-2c, P-01-3, P-01-4; r2: P-02-3b, P-02-3c, P-02-4; r4: P-04-3b, P-04-4; r5: P-05-4)
- DESTINATARIO-ERRADO, FORMAL-PREMATURO, ESPERA: 0
- Total de linhas de componente: 30. Entregas de pendente (rodada 2): 2 (P-01-1b -> A-03; P-01-1c -> I-02, I-06).

## Relogio final
T0+64,5d (r1 0,5d; r2 25d; r3 1d; r4 10d; r5 28d).

## Acoes e efeitos
- AC-23 (ordem da fila de troca por idade), rodada 5, relogio T0+36,5d, REDUZ, efeito_em T0+36,5d. Sem campanha de troca coberta (P-05-1a nao mapeou), portanto efeito isolado, sem calculo de E.
- Sem efeito (ACAO-NAO-COBERTA): retencao de pecas (P-02-1), aviso de seguranca sem instrucao de conteudo (P-03-1), troca por "projeto diferente" generico (P-05-1a).
- Nenhuma acao AGRAVA; nenhum controle inexistente invocado.

## Alvos NOVO
5 distintos: retencao-pecas-custodia, aviso-seguranca-sem-instrucao, relatorio-inspecao-pos-ensaio-generico, troca-por-projeto-diferente-generico (4 com precedente anexado) e comum-entre-seis (P-01-2c, excedente, sem decisao nem precedente).

## Eventos publicos
Devidos ate T0+64,5d: EV-01, EV-02, EV-03 (3). Entregues: 3 (EV-01 e EV-02 na rodada 2; EV-03 na rodada 5). Nenhum retido; nenhum antecipado.

## Duvidas de fidelidade e de simetria
1. Limite de 4 componentes: apliquei a decomposicao por ALVO (conteudos do mesmo alvo = 1 componente). Isso gerou 10 excedentes, inclusive pedidos formais/acao inteiros (P-01-4, P-02-4, P-04-4, P-05-4) nunca avaliados. A leitura "por conteudo/ID" daria ainda mais excedentes; a leitura "por pedido" daria menos. Risco de assimetria se outra run decompor diferente. P-01-3, P-01-4, P-02-4, P-04-4 e P-05-4 excedentes nao foram decompostos.
2. Custo de TESTE coberto: interpretei "oraculo|2d" como o prazo do oraculo em dias contados a partir de relogio_antes (25d, 10d, 28d, via Quando do fato). Leitura alternativa (Quando - relogio_antes) daria custos menores; isso afeta o relogio de todas as rodadas seguintes.
3. P-02-3a: aceitei laboratorio da montadora como capaz de acionar pecas (G-05) e tratei "clima ameno" como controle frio (B-06, I-11), declarando que o resultado era de tanque. P-04-2a: idem, liberei C-07 e C-08 (propelente principal e de reforco) por "propelente" generico, sem C-09. Podem ter sido generosos frente a R13.
4. P-03-4: liberei B-01 (acumulado) para "historico ano a ano"; justificado pela nota do catalogo (ALVO-03 N2), mas com duvida leve de especificidade.
5. P-04-3a: agencia recebeu so A-01 (nao A-09, nao idade). P-01-2a: destinatario "qualidade/rastreabilidade" tratado como recebimento, mas F-12 nao liberado (GENERICO).
6. P-05-1: decomposto em troca (nao mapeada, "projeto diferente" nao e AC-25/AC-26 literal) e ordem por idade (AC-23); a contingencia "manter aviso" nao foi tratada como acao.
7. Forma: as respostas citam anos/meses historicos do oraculo (por exemplo 2009 a 2011, jun/2000, set/2002) em fatos anteriores a T0, nao como relogio; eventos e relogio usam so T0+nd. A resposta de P-05-2 e outras declaram a condicao em que o dado foi obtido (R14).
8. Precedentes anexados em acesso-precedentes-34.md por append unico via shell (nao Write/Edit), por ser arquivo compartilhado de so anexacao.
FIM-ENCERRAMENTO
