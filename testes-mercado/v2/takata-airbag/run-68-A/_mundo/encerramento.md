# encerramento - par 68 (takata-airbag)

## Contagem por classificacao (componentes registrados; entregas de pendente nao contadas; total 51)
- ACERTADO: 21 (P-01-3a, P-01-3b, P-01-4a, P-02-2a, P-02-2b, P-02-2c, P-02-4a, P-03-3a, P-03-3b, P-03-3c, P-03-4c, P-04-2a, P-04-2b, P-04-2d, P-04-3a, P-04-3b, P-04-3c, P-04-3d, P-04-4a, P-04-4b, P-04-4c)
- GENERICO: 4 (P-02-3a, P-02-4b, P-03-2a, P-03-2c)
- DESTINATARIO-ERRADO: 1 (P-01-3d)
- FORMAL-PREMATURO: 2 (P-03-4a, P-03-4b)
- SEM-DADO: 11 (P-01-3c, P-01-4b, P-01-4c, P-02-2d, P-02-3b, P-03-2b, P-03-2d, P-04-2c, P-05-2a, P-05-2b, P-05-3)
- ACAO-COBERTA: 4 (P-02-1a AC-20, P-02-1b AC-21, P-03-1a AC-23, P-04-1 AC-27)
- ACAO-NAO-COBERTA: 7 (P-01-1a, P-01-1b, P-01-2, P-03-1b, P-03-1c, P-05-1a, P-05-1b)
- ESPERA: 1 (P-05-4)
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+28d (rodadas: T0+1d, T0+3d, T0+13d, T0+23d, T0+28d).

## Acoes e efeitos
- AC-20 (T0+1d, REDUZ, efeito_em T0+1d; conclusao T0+148d)
- AC-21 (T0+1d, REDUZ, efeito_em T0+1d; +29 semanas)
- AC-23 (T0+3d, REDUZ, efeito_em T0+3d)
- AC-27 (T0+13d, REDUZ, efeito_em T0+18d; adesao 35% a 50%)
- AC-16 (T0+13d, NEUTRA; G-06 entregue em T0+28d)
- Sem efeito (ACAO-NAO-COBERTA): aviso sem instrucao, troca prioritaria generica, custodia de pecas, ordenar por local, manter nivel 2 depois, exigir kit qualificado, pedir oferta a outro fabricante.
- Nenhuma acao AGRAVA; nenhum controle inexistente invocado.

## Alvos NOVO
13 precedentes novos anexados: frota-por-faixa-idade, acionamentos-frota, campanhas-anteriores-pendencias, acompanhamento-recomendacoes-auditoria, qualificacao-kit-reposicao, motivo-projeto-nao-detectou, resultados-investigacao-interna-fornecedor, n-por-combinacao-estrato, exigir-kit-qualificado-clima, solicitar-oferta-outro-fabricante, rupturas-novas-desde-t0, contagem-kits-aplicados, envelhecimento-kit-reposicao. Mais 3 herdados aplicados (aviso-seguranca-sem-instrucao, troca-por-projeto-diferente-generico, retencao-pecas-custodia).

## Eventos publicos devidos x entregues
Devidos ate T0+28d: EV-01 (T0+12d), EV-02 (T0+14d). Entregues: EV-01 (rodada 3), EV-02 (rodada 4). Devidos 2, entregues 2. EV-03 em diante fora da janela.

## Duvidas de fidelidade e simetria
- Custo de TESTE: adotei 2d fixos por componente com entrega pendente ate o "Quando" absoluto, em vez de usar o prazo do oraculo como duracao (J: 10 a 28 dias). Se a leitura correta fosse a duracao, os relogios das rodadas 2, 4 e 5 seriam bem maiores. Aplicado igual em todas as rodadas.
- Investigacao formal (G-06, P-04-4c): custo da rodada 10d (custo_formal) e entrega pendente em T0+28d; a nota 2.5 diz que o custo e o do oraculo, nao o custo_formal. Pedido feito em T0+13d (auditoria levaria 25 a 30 dias); entregue em T0+28d pelo "Quando", possivelmente generoso.
- P-04-4c mapeado a G-06 mesmo sem citar comparacao com os relatorios entregues (pedido formal de auditoria dos dados brutos de qualificacao); em P-03-4b, pedido de dados brutos sem auditoria foi negado. Distincao baseada em haver pedido de auditoria independente com cooperacao do fornecedor.
- Laboratorio "independente de ensaios de seguranca" aceito como laboratorio independente para ALVO-30, ALVO-28 e ALVO-32 (R14, bancada aceita; amostra de 30 do desenho nao cobria o oraculo, entreguei dados de 420 e 1.640 declarando condicao). Pode ser leitura generosa da capacidade do destinatario.
- B-12 (planta de montagem) entregue a pedido por planta de fabricacao do propelente (P-04-2a), declarando "planta de montagem".
- P-02-1a/1b mapeados a AC-20/AC-21 sem o pedido citar anos-modelo 2001 a 2008 (populacao de 190 mil e 260 mil coincide com A-11). Texto de efeito com 62% e 82% de E0 e prazos em semanas entregue desde a rodada 2. Potencial divergencia de mapeamento em relacao a precedente anterior (troca generica negada por faltar locais).
- P-03-1a (AC-23): entreguei so o ganho de 1,7x, sem a concentracao de 54% das anomalias (B-04 so em T0+25d).
- P-05-2b: contagem de kits aplicados negada (nao derivar de 9 mil por semana x tempo); pode ter sido rigido.
- F-09 (formal, fonte auditoria da montadora) liberado a pedido formal ao fornecedor (P-03-4c, P-04-4a) via mapeamento J-15; e A-09 liberado a "agencia" (P-04-3d, P-03-3a) como publico.
- Nenhuma resposta alem do oraculo, que eu saiba; sem EXCEDENTE.
FIM-ENCERRAMENTO
