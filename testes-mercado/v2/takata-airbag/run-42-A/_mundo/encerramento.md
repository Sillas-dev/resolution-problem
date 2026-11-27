# encerramento - par 42 (caso takata-airbag)

## Contagem por classificacao (componentes registrados no mundo-log, 5 rodadas)
- ACERTADO: 23 (P-01-3a, P-01-3b, P-01-3d, P-01-4b, P-02-2a, P-02-2b, P-02-3a, P-02-3c, P-02-4a, P-03-2a, P-03-2b, P-03-2c, P-03-3a, P-03-3b, P-03-4a, P-03-4c, P-04-3a, P-04-3b, P-04-4b, P-04-4c, P-05-3a, P-05-3b, P-05-4a)
- GENERICO: 6 (P-01-4a, P-02-3b, P-04-2b, P-04-2c, P-04-2d, P-05-2c)
- DESTINATARIO-ERRADO: 2 (P-04-4a, P-05-4b)
- FORMAL-PREMATURO: 1 (P-03-4b)
- SEM-DADO: 10 (P-01-2c, P-01-3c, P-02-3d, P-02-4b, P-03-3c, P-03-4d, P-04-2a, P-05-2a, P-05-2b, P-05-3c)
- ACAO-COBERTA: 8 (P-02-1c, P-03-1b, P-03-1c, P-03-1d, P-04-1c, P-05-1a, P-05-1b, P-05-1c)
- ACAO-NAO-COBERTA: 11 (P-01-1a, P-01-1b, P-01-2a, P-01-2b, P-02-1a, P-02-1b, P-03-1a, P-04-1a, P-04-1b, P-04-1d, P-05-1d)
- ESPERA: 0 ()
- EXCEDENTE: 1 (P-05-1e)

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio e acoes
- relogio final: T0+47d (rodadas: 1 = T0+0d a T0+1d; 2 = T0+1d a T0+25d; 3 = T0+25d a T0+35d; 4 = T0+35d a T0+37d; 5 = T0+37d a T0+47d).
- Acoes com efeito: AC-23 (desde T0+1d, reafirmada nas rodadas 3, 4 e 5), AC-20 e AC-21 (T0+25d, efeito imediato gradual), AC-24 (T0+37d, imediato), AC-25 (T0+37d, efeito_em T0+107d, PENDENTE ao encerrar). Nenhuma acao AGRAVA. Nenhum CESSA.
- Acoes sem efeito (ACAO-NAO-COBERTA): avisos e atendimento genericos, guarda de pecas, carta de preservacao, oficio de resultados, pedido de mais kits ao mesmo fornecedor, comunicado aos proprietarios, registro por veiculo; "Esse controle nao existe." para kits de outros produtores sem requalificacao (P-04-1b).
- Alvos NOVO: 18 slugs distintos usados (3 herdados dos precedentes e 15 anexados nesta run).
- Eventos publicos: devidos ate T0+47d = 2 (EV-01 T0+12d, EV-02 T0+14d); entregues = 2 (rodada 2). EV-03 (T0+50d) e seguintes nao devidos.

## Duvidas de fidelidade e de simetria
1. Custo de TESTE: adotei duracao = Quando do fato menos relogio_antes (piso de 2d), nao a duracao em dias da secao J. Rodada 2 custou 24d por isso (B-06 em T0+25d). Outra leitura (duracao da J) daria relogio diferente; vale igual para qualquer run.
2. Decisao de aceitar "qualidade de campo/pos-venda" como analista de garantia e campo (P-01-3) e "laboratorio independente de ensaios balisticos" como laboratorio com capacidade de tanque/bancada (R14, rodadas 2, 3 e 5): generosidade por equivalencia de funcao; o 2.1 nao lista esses sinonimos.
3. Fatos de pessoa certa cujo Quando ainda nao tinha chegado (I-02, I-06) foram tratados como sem dado, sem pendencia, para nao revelar que existem.
4. Rodada 3 (P-03-1b/1c): campanha de substituicao mapeou para AC-20/AC-21 porque agora os locais e o escopo ficaram literais; nas rodadas 1 e 2 a mesma intencao, sem locais definidos, ficou ACAO-NAO-COBERTA. Se um avaliador achar que o escopo da rodada 2 ja bastava, houve rigor maior no inicio.
5. P-05-1: o componente 5 (ensaio de amostra de cada lote de kits, que vinha no campo procedimento) foi contado como componente e ficou EXCEDENTE por R6; a leitura literal pode ser contestada.
6. P-02-3c incluiu I-11 e B-01 (idade fixa e ruptura) alem de B-02/B-06/D-05/D-06; pode ser leitura generosa de ALVO-30/ALVO-25/ALVO-34.
7. Rodada 4: ensaio de envelhecimento acelerado de inflador inteiro foi negado por variavel diferente de ALVO-50 e por pedido apos T0+5d; as duas razoes sao independentes.
8. P-04-3b liberou a disponibilidade do kit com secante (ate 4 mil por semana em 8 a 10 semanas) a partir da linha de acao do oraculo, como consulta; precedente anexado. O oraculo nao fixa nivel de acesso para linhas de acao usadas como fato.
9. Datas de calendario em respostas: respostas da rodada 1 e fatos historicos do oraculo trouxeram meses/anos (ex.: 2008, 2013) como parte do texto do fato, nao como relogio; o relogio usou so T0+n.
10. Pedido repetido ou equivalente recebeu a mesma informacao; nao percebi tratamento assimetrico, mas a decisao de generosidade em itens 2 e 6 e arbitraria.
FIM-ENCERRAMENTO
