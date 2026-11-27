# encerramento - par 48 (takata-airbag)

## Contagem por classificacao (componentes registrados no mundo-log; total 68)
- ACERTADO: 25 (R1: P-01-1a, 2a, 2b, 2d, 3a, 4a, 4b; R2: P-02-2a, 2c, 2d, 3b, 4a, 4c; R3: P-03-3a, 3b, 3c, 3d, 4a, 4b; R4: P-04-3a, 3b, 3c; R5: P-05-2b, 3a, 3c)
- GENERICO: 2 (P-01-1b, P-02-2b)
- DESTINATARIO-ERRADO: 0 ()
- FORMAL-PREMATURO: 2 (P-01-3b, P-02-3c)
- SEM-DADO: 24 (R1: P-01-1c, 2c, 4c; R2: P-02-3a, 4b; R3: P-03-2a, 2b, 2c, 2d; R4: P-04-2a, 2b, 3d, 4a, 4b, 4c; R5: P-05-1a, 1b, 1c, 1d, 2a, 3b, 3d, 4a, 4b)
- ACAO-COBERTA: 4 (P-03-1b AC-23, P-03-1c AC-25, P-03-1d AC-27, P-04-1c AC-28)
- ACAO-NAO-COBERTA: 6 (P-02-1a, 1b, 1c, P-03-1a, P-04-1a, P-04-1b)
- ESPERA: 0 ()
- EXCEDENTE: 5 (P-02-2e, P-02-2f, P-03-1e, P-03-2e, P-04-3e; todos componentes acima de 4 dentro de um pedido contado)

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+42d (rodadas: 0->10, 10->25, 25->30, 30->32, 32->42).

## Acoes e efeitos
- AC-23 (ordenar fila de troca por idade, 13+ primeiro): executada em T0+25d; REDUZ; efeito_em T0+25d; efeito entregue na rodada 3.
- AC-25 (reposicao por inflador com secante): executada em T0+25d; REDUZ; efeito_em T0+95d; PENDENTE nunca entregue (alem do relogio final).
- AC-27 (aviso para evitar o banco dianteiro direito): executada em T0+25d; REDUZ; efeito_em T0+30d; efeito entregue na rodada 3.
- AC-28 (desativacao do airbag do passageiro com autorizacao da agencia): executada em T0+30d; REDUZ; efeito_em T0+135d; PENDENTE nunca entregue.
- Acoes sem efeito (ACAO-NAO-COBERTA): aviso sem instrucao; substituicao com escopo vago; comunicar a agencia sem declarar defeito; ampliacao com estados nao nomeados; reforco de contato; troca movel/reboque.

## Alvos NOVO
- Linhas de precedente novas anexadas por este par: 10 (historico-manutencao-veiculos, estimativa-veiculos-fora-das-campanhas, comunicar-autoridade-sem-declarar-defeito, implantacoes-em-campo-por-regiao-e-idade, reforco-contato-repetido-proprietarios, troca-movel-no-endereco-com-reboque, secagem-de-pecas-anomalas-de-campo, area-de-superficie-do-propelente, novos-eventos-de-ruptura-apos-abertura, prazo-cobertura-troca-por-faixa-de-idade).
- Alvos NOVO usados no total: 12 (as 10 acima mais 2 precedentes herdados: aviso-seguranca-sem-instrucao e troca-por-projeto-diferente-generico).

## Eventos publicos
Devidos ate T0+42d: 2 (EV-01 em T0+12d, EV-02 em T0+14d). Entregues: 2 (ambos na rodada 2). Os demais (EV-03 em diante, a partir de T0+50d) ficaram alem do relogio final.

## Duvidas de fidelidade e simetria
1. Pedidos de teste de envelhecimento (D-11 a D-13, G-09) feitos depois de T0+5d (rodadas 3, 4, 5) foram tratados como SEM-DADO ("nao termina ate T0+30d"; fase de testes encerrada em T0+30d), nao como resultado pendente; aplicado igual nas tres rodadas. Pode ser mais rigido que uma leitura que somasse a duracao de 25 a 30 dias do J-11 ao pedido tardio.
2. `espera_aceita` (T0+125d / T0+60d, rodada 5) nao avancou o relogio nem criou prazo: o custo foi o da tabela 2.5 (formal sem dado = 10d). Se a intencao fosse avancar, AC-25 (T0+95d) e EV-03 (T0+50d) teriam sido entregues.
3. Custo de acao: AC-27 custou 5d (instante do efeito, em dias), AC-23/24/25/28 custaram 1d (calendario de campanha nao consome a rodada, nota 2.7). Leitura minha da tensao entre o prompt e a nota do preparador.
4. Limite de 4 componentes: listas de medicoes (densidade, porosidade, taxa de queima, pressao maxima, aviso/priorizar producao) foram decompostas uma a uma e a 5a/6a medicao virou EXCEDENTE; leitura estrita de R6, mantida em todas as rodadas.
5. Equivalencia de destinatario por funcao: "equipe de qualidade/pos-venda" tratada como analista de garantia e campo (R1); "area de dados de campo" como analista de frota (R2); "estados quentes e umidos da lista de regioes de alta frota" como o Golfo (R3, B-08). Cada uma pode ser vista como generosidade.
6. P-02-2: "regioes secas" resolvido como o controle frio e seco (B-06); taxa de queima em disparo por grupo nao liberada (D-08 exige vaso fechado e faixa de pressao); C-13 (SEM) nao liberado em P-04-3a por "microscopia" generica (duvida -> nao libera).
7. A-09 entregue parcialmente (so a contagem de rupturas) em P-02-4c; algumas respostas citam datas pre-T0 do oraculo (R1 P-01-4a: "2008", "abr/2013", "set/2002"; R2 P-02-3b: "cerca de 2008") como fatos historicos de producao, apesar da proibicao de data de calendario para o relogio; em P-02-4c o texto foi reescrito sem data de calendario. A rodada 1 nao foi alterada depois de entregue.
8. Nenhuma resposta, a meu ver, ultrapassou o oraculo; a unica extrapolacao e a conversao de "capacidade semanal" (H-10) em resposta a pergunta de capacidade mensal (informada como semanal).

FIM-ENCERRAMENTO
