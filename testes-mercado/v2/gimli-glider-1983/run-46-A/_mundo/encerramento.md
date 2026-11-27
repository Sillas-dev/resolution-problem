# encerramento - par 46 (caso gimli-glider-1983)

## Contagem por classificacao (componentes registrados; 61 linhas)
- ACERTADO: 34 (P-01-3a, P-01-3b, P-01-4a, P-01-4b, P-01-4c, P-01-4d, P-02-2a, P-02-2b, P-02-2d, P-02-3a, P-02-3b, P-02-3c, P-02-3d, P-02-4b, P-02-4c, P-03-2a, P-03-2b, P-03-2c, P-03-3a, P-03-3b, P-03-3d, P-03-4a, P-03-4b, P-03-4d, P-04-1, P-04-2, P-04-3a, P-04-3b, P-04-4c, P-05-1a, P-05-1d, P-05-2a, P-05-4c, P-05-4d)
- GENERICO: 0 ()
- DESTINATARIO-ERRADO: 2 (P-02-4a, P-03-4c)
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 18 (P-01-3c, P-01-3d, P-02-2c, P-02-4d, P-03-1b, P-03-3c, P-04-3c, P-04-3d, P-04-4a, P-04-4b, P-05-1b, P-05-1c, P-05-2b, P-05-2c, P-05-3a, P-05-3b, P-05-4a, P-05-4b)
- ACAO-COBERTA: 3 (P-02-1 AC-33, P-03-1a AC-31, P-03-1c AC-32)
- ACAO-NAO-COBERTA: 2 (P-01-1, P-01-2)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+12,5d (rodada 1: T0+1d; 2: T0+6d; 3: T0+7d; 4: T0+12d; 5: T0+12,5d).

## Acoes e efeitos
- AC-33 (P-02-1, emitida em T0+1d): REDUZ, efeito_em T0+6d, entregue na rodada 2.
- AC-31 (P-03-1a, emitida em T0+6d): CESSA, efeito_em T0+7d, entregue na rodada 3.
- AC-32 (P-03-1c, emitida em T0+6d): NEUTRA, imediato.
- Sem efeito observavel: P-01-1 (parte isolada de AC-33, sem checagem explicita da unidade) e P-01-2 (preservacao de evidencia, precedente herdado).
- Resultados pendentes: nenhum ao fim da rodada 5.

## Alvos NOVO
15 slugs novos anexados como alvo de componente (mais 2 herdados usados: preservar-evidencia, aeronaves-liberadas-hoje) e 1 slug anexado por componente que ja liberava fato (comandante-sabia-restricao-mel, parte MEL de P-03-4a). Total de 16 linhas anexadas em "Novos deste par".

## Eventos publicos devidos x entregues
Devidos no intervalo (0, 12,5d]: EV-01 (T0+5d) e EV-02 (T0+6d). Entregues: 2 (ambos na rodada 2). EV-03 a EV-08 (T0+79d em diante) fora do alcance do relogio.

## Duvidas de fidelidade e de simetria
1. P-01-1 (ACAO-NAO-COBERTA) vs P-02-1 (ACAO-COBERTA): a diferenca decisiva foi a clausula explicita de unidade da densidade e o "fator documentado" (segunda fonte) no segundo pedido. Ha risco de leitura mais rigida do que o mapa (a segunda frase de "MAPEIAM" de AC-33 nao cita a unidade); apliquei R13 (duvida -> nao libera) na rodada 1 e aceitei o conjunto completo na 2.
2. P-03-1c: assinatura de segunda pessoa na mesma folha tratada como AC-32 (NEUTRA), conforme a coluna "NAO mapeiam" de AC-33; custo informado 0d (imediato), sem efeito sobre o custo da rodada.
3. Custo por tipo declarado: pedidos ARTEFATO cujo fato esta em nivel formal ou teste foram cobrados a custo_informal (0,5d), pela regra literal da secao 4 (tipo do pedido). Isso torna a leitura de documentos/FDR mais barata do que o prazo do oraculo (J-03, J-09); pode ter beneficiado quem escolhe o tipo ARTEFATO. A disponibilidade respeitou sempre o Quando.
4. Liberacao parcial em TESTE (P-04-1: so a densidade de D-05; P-04-2: so a vareta de D-01, sem o residuo drenado) e recusa de D-14 em P-05-4c (pedido leu a sequencia da quantidade, nao a origem): decididos por R13/R2; um critério mais generoso poderia ter liberado D-05 inteiro, I-03 e D-14.
5. P-05-3a: ALVO-45 manda tratar "existe procedimento de perda dos dois motores?" como A-07 (pessoa certa dos pilotos); respondi "Nao ha dado disponivel" ao QRH mesmo sabendo que o procedimento nao existe (E-09/A-07). Resposta fiel ao catalogo, mas pode parecer menos informativa do que a realidade do oraculo.
6. P-02-3c e P-03-4b: destinatarios "area de procedimentos e treinamento de voo" e "gerencia de seguranca operacional/manutencao" aceitos como sinonimos obvios de chefe de treinamento, gerente de manutencao; vigencia da 2.1 sem listagem exata.
7. I-01 liberado sem a referencia a D-03 (T0+5d) na rodada 1, antes do teste das bombas; nenhuma resposta ultrapassou o oraculo, salvo comentario "Nao ha dado" sobre valor em libras por litro (P-04-1), que e abstencao, nao invencao.
FIM-ENCERRAMENTO
