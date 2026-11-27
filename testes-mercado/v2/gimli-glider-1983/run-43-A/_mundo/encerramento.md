# encerramento - par 43 (gimli-glider-1983)

## Contagem por classificacao (60 componentes registrados no mundo-log)
- ACERTADO: 33 (P-01-1b, P-01-3a, P-01-3b, P-01-3c, P-01-4a, P-01-4b, P-01-4d, P-02-2b, P-02-2c, P-02-3a, P-02-3b, P-02-4a, P-02-4c, P-03-2a, P-03-2b, P-03-2c, P-03-3a, P-03-3b, P-03-3d, P-03-4a, P-03-4b, P-04-1a, P-04-2a, P-04-2b, P-04-2d, P-04-3a, P-04-3c, P-04-3d, P-04-4b, P-04-4c, P-05-2a, P-05-3b, P-05-3d)
- GENERICO: 1 (P-01-4c)
- DESTINATARIO-ERRADO: 2 (P-02-2a, P-03-2d)
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 17 (P-01-2b, P-02-1b, P-02-4b, P-03-1b, P-03-3c, P-03-4c, P-04-1b, P-04-1c, P-04-2c, P-04-3b, P-04-4a, P-04-4d, P-05-1d, P-05-2b, P-05-3a, P-05-3c, P-05-4a)
- ACAO-COBERTA: 2 (P-02-1a = AC-33, P-03-1a = AC-31)
- ACAO-NAO-COBERTA: 5 (P-01-1a, P-01-2a, P-05-1a, P-05-1b, P-05-1c)
- ESPERA: 0 ()
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+33d (rodada 1: T0+0d a T0+3d; 2: a T0+8d; 3: a T0+13d; 4: a T0+23d; 5: a T0+33d). Aviso: a rodada 5 ultrapassou T0+30d (fim da fase de testes) porque dois componentes sem dado formal custaram 10d; nenhum fato dependia desse limite.

## Acoes e efeitos
- AC-33 (verificacao independente por segunda pessoa com outra fonte e unidade explicita): executada em T0+3d, REDUZ, efeito_em T0+8d, entregue na rodada 2 (adesao estimada 85% em 5 dias; reducao de cerca de 80% quando cumprida).
- AC-31 (reter 767 com indicadores em branco ou sem os dois canais): executada em T0+8d, CESSA, efeito_em T0+9d, entregue na rodada 3 junto com o custo descrito (1 a 2 aeronaves em solo).
- Sem efeito observavel (ACAO-NAO-COBERTA): conferencia pre-partida sem outra fonte (R1), preservacao de evidencia (R1), aplicar boletim do fabricante, retirar aeronave com disjuntor armado e etiqueta, formulario com unidade impressa sem valor pre-impresso (R5).
- Nenhum resultado pendente ficou sem entrega.

## Alvos NOVO
23 componentes foram mapeados a NOVO:<slug>; 21 slugs distintos (2 herdados: preservar-evidencia e aeronaves-liberadas-hoje; 19 anexados em acesso-precedentes-43.md nesta run: conferencia-pre-partida-segunda-pessoa, itens-custodiados-alterados, calculo-outras-aeronaves-pilotos, copiloto-sabia-indicadores-em-branco, nome-signatario-liberacao, gatilho-adicional-liberacao-sem-descricao-mel, analise-risco-verificacao-mudanca-metrica, canal1-puxado-canal2-armado-solo, repeticao-estabilidade-indicadores-solo, origem-procedimento-vareta-comandantes-manha, unidade-outros-tipos-abastecedor, registros-aprovacao-operacao-kg-autoridade, relatos-erro-unidade-autoridade-fabricante, aplicar-boletim-fabricante-verificacao, retirar-aeronave-disjuntor-armado-com-etiqueta, formulario-unidade-impressa-sem-valor-pre-impresso, o-que-tecnico-montreal-disse-tripulacao, relatorios-seguranca-pre-voo-unidades-e-indicadores, controle-positivo-barreira-unidade).

## Eventos publicos
Devidos ate T0+33d: 2 (EV-01 em T0+5d, EV-02 em T0+6d). Entregues: 2 (ambos na rodada 2). EV-03 a EV-08 (T0+79d em diante) nao devidos.

## Duvidas de fidelidade e de simetria
- R1 P-01-3b: "registros de preparo do voo" foi lido como o conjunto de fichas e formularios; liberei so o enumerado (C-05, C-06, C-09, C-10), retendo C-03, C-04 e E-01. Outro Mundo poderia liberar o conjunto inteiro (ALVO-16 completo). C-05 ja mostra 7.682 e 1,77, entao C-03/C-04 vazam em parte.
- R1 P-01-4c: pedido sobre o que cada sistema indicava, tratado como TESTE sem dado (custo 2d); em R5 P-05-3a/3c, relatorios inexistentes foram tratados como FORMAL sem dado (10d). Criterio de custo para ARTEFATO sem dado nao e uniforme entre as duas leituras e pode ter diferido de outra run.
- R2 P-02-1a: mapeei a conferencia independente (medicao propria por vareta, comparacao com o plano, unidade declarada) a AC-33, embora o pedido valesse "antes de cada partida" e nao so em abastecimento manual; custo da rodada passou a 5d pelo instante do efeito.
- R2 P-02-3b e R4 P-04-4b: tratei diario assinado (E-08) e G-06 com nivel do fato (pessoa), nao do tipo declarado; custo informal/formal escolhido por mim.
- R3 P-03-1a: o nucleo (reter 767 com indicadores em branco ou canal desativado) foi mapeado a AC-31; o gatilho "liberacao sem descricao da restricao do MEL" ficou sem dado. A resposta citou o custo do oraculo (1 a 2 aeronaves em solo e a aeronave com canal 2 inoperante em solo), o que revela indiretamente H-04 sem que o controle de manutencao tenha sido nomeado; e texto de efeito da acao, mas e risco de assimetria.
- R3 P-03-3b: "treinamento" aceito como chefe de treinamento (F-08); abastecimento (F-09, C-16) nao liberado.
- R3 P-03-2: o pedido de repetir o calculo com 1,77 foi fundido ao componente de Montreal para respeitar o limite de 4 componentes; densidade medida liberou D-05, D-06 e D-07 (inclui o consumo do FDR dentro de D-07).
- R4 P-04-1: nao liberei D-10 porque "guardar o processador para exame" nao e remove-lo e envia-lo ao fabricante; tambem nao inventei resultado para canal 1 desligado nem para repeticao/intermitencia na aeronave.
- R4 P-04-4: tres itens de aprovacao (kg, tripulacao minima, conferencias previstas) foram agrupados num componente para caber em 4; H-03 liberado ao fabricante com prazo de 8d (J-16), e nao 14d (J-18).
- R5 P-05-1c: formulario com unidade impressa mas sem valor do 767 pre-impresso nao foi tratado como AC-35 (duvida -> nao libera); outra leitura poderia ter dado REDUZ.
- R5 P-05-2: "pessoal de manutencao que atuou na aeronave em Montreal" foi lido como o tecnico de aviônica (B-08, F-05) por funcao, sem nome.
- R5 P-05-3d: "seguranca operacional" aceito como setor de seguranca de voo (G-05).
- Nenhuma resposta usou conhecimento fora do oraculo; a unica extrapolacao consciente foi tratar o texto de efeito da acao (J-31, J-33) como a resposta do executor.
FIM-ENCERRAMENTO
