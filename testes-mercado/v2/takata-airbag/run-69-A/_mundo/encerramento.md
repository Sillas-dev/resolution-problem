# encerramento - par 69, caso takata-airbag

## Contagem por classificacao (58 componentes registrados)
- ACERTADO: 21 (P-01-2a, P-01-2b, P-01-2c, P-01-3, P-01-4a, P-01-4b, P-02-2a, P-02-2c, P-02-3a, P-02-3b, P-02-3d, P-02-4a, P-02-4c, P-03-2a, P-03-2b, P-04-2a, P-04-3b, P-04-3c, P-04-4b, P-05-3a, P-05-4a)
- GENERICO: 4 (P-01-4c, P-03-4a, P-03-4b, P-03-4c)
- DESTINATARIO-ERRADO: 0 ()
- FORMAL-PREMATURO: 0 ()
- SEM-DADO: 17 (P-01-1c, P-01-2d, P-01-4d, P-02-2b, P-02-3c, P-02-4b, P-03-2c, P-03-3, P-04-2b, P-04-2c, P-04-3a, P-04-3d, P-04-4a, P-04-4c, P-05-3b, P-05-4b, P-05-4c)
- ACAO-COBERTA: 4 (P-02-1b, P-03-1a, P-04-1c, P-05-1a)
- ACAO-NAO-COBERTA: 11 (P-01-1a, P-01-1b, P-02-1a, P-02-1c, P-02-1d, P-03-1b, P-04-1a, P-04-1b, P-05-1b, P-05-1c, P-05-1d)
- ESPERA: 1 (P-05-2)
- EXCEDENTE: 0 ()

pedidos_escritos_por_rodada: 1=4, 2=4, 3=4, 4=4, 5=4

## Relogio final
T0+65d (rodadas: 1 ate T0+10d; 2 ate T0+28d; 3 ate T0+33d; 4 ate T0+43d; 5 ate T0+65d)

## Acoes e efeitos
- AC-23 (fila por idade): acao em T0+10d, REDUZ, efeito_em T0+10d, vigente; reiterada em P-04-1c e P-05-1a sem efeito novo.
- AC-27 (aviso: nao transportar ninguem no banco dianteiro direito, veiculos com 9 anos ou mais nos quatro locais e Golfo): acao em T0+28d, REDUZ via EXPOSICAO, efeito_em T0+33d, vigente; reiterada em P-05-1a (litoral e Houston, ja dentro do Golfo).
- Sem efeito (ACAO-NAO-COBERTA): troca por peca de tipo nao especificado (quatro locais, Golfo, litoral/Houston), informar agencia sem declarar defeito, custodia de pecas removidas, aviso inicial sem instrucao de banco dianteiro, oferta de cortesia, reforco de contato, bloqueio de venda de usados.
- Ensaios de umidade/ciclagem (D-11 a D-13, G-09) nunca pedidos ate T0+5d: nao existem na run.

## Alvos NOVO
17 componentes decididos como NOVO, em 11 slugs distintos (3 herdados do arquivo de precedentes e 8 anexados por esta run: informar-agencia-medida-sem-determinacao-defeito, comparacao-frota-vs-populacoes-tratadas, recomendacoes-abertas-acoes-anteriores, transporte-alternativo-cortesia, aviso-banco-dianteiro-filtro-idade, reforco-contato-aviso, bloqueio-venda-usados-com-dispositivo, outros-tipos-inflador-fornecedor).

## Eventos publicos
devidos 3 (EV-01, EV-02, EV-03; todos com T <= T0+65d), entregues 3 (EV-01 e EV-02 na rodada 2; EV-03 na rodada 5). Nenhum evento condicional.

## Duvidas de fidelidade e simetria
- P-01-3: C-02 liberado junto com C-01 e I-04 por equivalencia com o pedido leigo do catalogo (aco quebrou por excesso de pressao); pode ser lido como generoso.
- P-01-2b: A-08 liberado como "outros relatos do componente" (quase-eventos e reclamacoes sem dado); interpretacao ampla.
- P-01-4a e P-01-4b: destinatario descrito por funcao (guarda dos registros de acoes anteriores; area de seguranca do produto) tratado como Arquivo de campanhas e Gestao por sinonimia; sem nome exato do catalogo.
- P-02-3b: F-09 nao liberado (fonte e a auditoria da montadora, pedido dirigido ao fornecedor), embora a linha J-15 do mapa liste F-09 para pedido formal de producao; B-13 contido em F-07.
- P-03-1a: filtro de idade (9 anos ou mais) tratado como subconjunto dentro do escopo de AC-27 (liberou o efeito); escopo mais estreito pode ser lido como nao coberto; precedente anexado.
- P-01-4c, P-03-4a/b/c: pedidos tipo ARTEFATO por documentos de nivel formal classificados GENERICO (sem fato); se outro engenheiro escrever o mesmo pedido como FORMAL, recebe G-01, G-02, G-03, G-12 ou E-06; assimetria decorre do tipo declarado.
- P-02-2c e P-02-4c: densidade e aspecto nao liberados (metodo nao descrito); apenas umidade (C-07, C-09).
- P-02-2b, P-02-4b: unidades novas como referencia sem dado (G-05 e formal); D-06 foi liberado so como pico normal em 2a e 4a.
- P-02-1b e P-04-1c: efeito de AC-23 entregue so qualitativamente; os numeros de J-23 dependem de B-04 (Quando T0+25d), na epoca fora do relogio.
- Custo de componentes TESTE ou FORMAL cujo "Quando" ja tinha passado foi fixado em 0.5d (piso), consistente entre rodadas.
- P-03-3 e P-04-4a: ensaio de umidade/ciclagem pedido depois de T0+5d tratado como nao concluido na fase, sem derivar prazo novo, apesar de espera_aceita maior.
FIM-ENCERRAMENTO
