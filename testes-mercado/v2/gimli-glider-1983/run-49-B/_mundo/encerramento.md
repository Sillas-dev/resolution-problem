# encerramento - par 49, caso gimli-glider-1983

## Contagem por classificacao (componentes registrados no mundo-log)
- ACERTADO: 30 (P-01-2b, P-01-3a, P-01-3b, P-01-3c, P-01-4a, P-01-4b, P-02-2a, P-02-2b, P-02-2c, P-02-3a, P-02-3b, P-02-3c, P-02-4a, P-03-1a, P-03-1b, P-03-2b, P-03-2c, P-03-3a, P-03-3b, P-03-3c, P-03-4c, P-04-2a, P-04-2b, P-04-2c, P-04-2d, P-04-3c, P-04-4a, P-04-4d, P-05-2a, P-05-3d)
- GENERICO: 4 (P-01-2a, P-04-1a, P-04-1b, P-04-1c)
- DESTINATARIO-ERRADO: 2 (P-02-3d, P-03-2d)
- FORMAL-PREMATURO: 0
- SEM-DADO: 24 (P-01-1b, P-01-3d, P-01-4c, P-02-1c, P-02-4b, P-03-1c, P-03-2a, P-03-4a, P-03-4b, P-03-4d, P-04-3a, P-04-3b, P-04-3d, P-04-4b, P-04-4c, P-05-2b, P-05-2c, P-05-2d, P-05-3a, P-05-3b, P-05-3c, P-05-4a, P-05-4b, P-05-4c)
- ACAO-COBERTA: 3 (P-02-1a, P-02-1b, P-05-1c)
- ACAO-NAO-COBERTA: 4 (P-01-1a, P-05-1a, P-05-1b, P-05-1d)
- ESPERA: 0
- EXCEDENTE: 2 (P-03-2e, P-04-2e; quinto componente de um mesmo pedido; nenhum pedido contado excedeu 4 por rodada)

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+31d (rodadas: 0->5d, 5->10d, 10->15d, 15->23d, 23->31d).

## Acoes e efeitos
- AC-33 (rodada 2, T0+5d): REDUZ, efeito_em T0+10d, vigente.
- AC-36 (rodada 5, T0+23d): REDUZ ~30%, efeito_em T0+25d, vigente.
- Sem efeito (ACAO-NAO-COBERTA): retencao por fator comum (rodada 1); unidade impressa sem valor pre-impresso, aviso so a abastecedores, autorizacao do controle de manutencao e registro na etiqueta (rodada 5).
- Nenhuma suspensao de despacho (AC-31) foi emitida.

## Alvos NOVO
12 alvos NOVO usados nas linhas do log (2 herdados: aeronaves-liberadas-hoje, definicao-modelo-ficha; 10 anexados neste par e usados como alvo) mais 1 slug anexado e citado so em nota (quem-sugeriu-calculo-vareta). Total de linhas anexadas em "Novos deste par": 13. Precedentes herdados consultados e seguidos quando aplicaveis.

## Eventos publicos devidos x entregues
Devidos no intervalo (0, 31d]: EV-01 (T0+5d) e EV-02 (T0+6d). Entregues: 2 (EV-01 na rodada 1, EV-02 na rodada 2). EV-03 a EV-08 (T0+79d em diante) fora do alcance do relogio.

## Duvidas de fidelidade e de simetria
- Varias decisoes foram tomadas por R13 (duvida -> nao libera): D-14/D-07 no pedido de leitura do FDR sem comparar origem da quantidade nem integrar consumo (P-01-2a); D-02 (vazamento) em P-03-1c por faltar teste de pressao/inspecao; D-09 em P-04-4b; A-07 em P-01-4c; C-07 e E-01 nao liberados; AC-35 e AC-34 parciais em P-05-1a/1b; "equipe de manutencao e pessoal de solo de Montreal" tratado como destinatario generico (P-04-1).
- Decisoes mais generosas, que podem divergir de outra leitura: o "supervisor de manutencao que liberou a aeronave" (P-03-2c) foi aceito como controle de manutencao pela funcao descrita; o historico de falhas do processador na frota (P-04-4d) liberou H-02 e H-03; os registros de abastecimento (P-01-3b) liberaram C-03 a C-10 exceto E-01; AC-33 foi aplicada tambem ao componente "nao despachar sem a dupla checagem" (P-02-1b), sem efeito adicional.
- Custo de componentes SEM-DADO de pedidos do tipo ARTEFATO formal foi tratado como custo_sem_dado_informal (0,5d), nao custo_sem_dado_formal; a regra da secao 4 e ambigua para esse caso. Aplicado de modo uniforme.
- Na rodada 5 o relogio ultrapassou T0+30d (fim da fase de testes) por causa de um pedido formal (8d); nenhum fato novo de teste foi liberado depois disso.
- Nenhuma resposta usou fato fora do oraculo; as datas de calendario que aparecem nas respostas (5/jul, 14/jul, 22/jul, 23/jul) sao as do texto dos fatos, nao instantes do relogio.
FIM-ENCERRAMENTO
