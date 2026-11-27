# mundo-log - par 69
caso: takata-airbag | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que a agencia abre a avaliacao preliminar (PE14-016), apos a teleconferencia da vespera; engenheiro procurado neste dia

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+65d
- acoes_executadas_e_efeitos_vigentes: AC-23 (acao em T0+10d, REDUZ, efeito_em T0+10d); AC-27 (acao em T0+28d, REDUZ via EXPOSICAO, efeito_em T0+33d, ativo). Demais acoes (P-01-1a/1b, P-02-1a/1c/1d) executadas sem efeito observavel
- ids_ja_entregues: A-01, A-03, I-02, B-15, I-03, A-08, A-11, C-01, C-02, I-04, H-14, H-07, B-01, B-02, B-04, B-06, B-09, B-11, B-12, D-05, D-06, C-07, C-09, G-06, F-05, F-07, A-13, B-07, B-08, B-10, H-05 (parcial), H-03, E-02, EV-01 (H-01, L-01), EV-02 (I-12, L-02), EV-03 (L-03)
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+10d | NOVO:aviso-seguranca-sem-instrucao | acao | aviso+inspecao+troca prioritaria sem instrucao de banco nem escopo/anos literais; precedente herdado -> nao mapeia | - | - | - | sem efeito; AC-20/AC-23/AC-27 nao mapeiam; custo 1d |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+10d | NOVO:informar-agencia-medida-sem-determinacao-defeito | acao | informar agencia sobre aviso, sem declarar defeito nem campanha formal; AC-30 nao mapeia; duvida -> nao mapeia | - | - | - | precedente anexado; custo 1d |
| 1 | P-01-1c | CONSULTA | SEM-DADO | - | T0+0d | T0+10d | ALVO-61 | pessoa | destinatario Gestao=sim; pede reacao/restricao (opiniao), sem fato no oraculo -> nao libera | - | - | - | H-13/H-07 nao respondem a reacao; H-06 e do juridico |
| 1 | P-01-2a | ARTEFATO | ACERTADO | A-01, A-03, I-02, B-15, I-03 | T0+0d | T0+10d | ALVO-04 | pessoa | analista de garantia e campo=sim; conteudo pedido; Quando<=T0+10d -> libera por ID | - | - | - | decomposto: local A-01; idade/fab A-03; reparos I-02; condicoes B-15+I-03; data e lote sem dado |
| 1 | P-01-2b | ARTEFATO | ACERTADO | A-08 | T0+0d | T0+10d | ALVO-05 | pessoa | analista de garantia=sim; pede outros relatos do componente -> A-08; quase-eventos sem dado | - | - | - | liberacao limitada a A-08 |
| 1 | P-01-2c | ARTEFATO | ACERTADO | A-11 | T0+0d | T0+10d | ALVO-06 | pessoa | garantia e campo aceito para A-11; frota por local=sim; por idade sem dado | - | - | - | A-11 integral exceto distribuicao por idade |
| 1 | P-01-2d | ARTEFATO | SEM-DADO | - | T0+0d | T0+10d | NOVO:comparacao-frota-vs-populacoes-tratadas | pessoa | oraculo sem contagem de tratados; A-04 trata dos seis, nao da frota -> nao libera | - | - | - | precedente anexado |
| 1 | P-01-3 | TESTE | ACERTADO | C-01, C-02, I-04 | T0+0d | T0+10d | ALVO-37 | teste | objeto corpos rompidos; fonte lab fornecedor; fractografia e sobrepressao descritas; gera o dado; prazo T0+10d | - | - | - | R14: lab do fornecedor ou independente em aberto nao e duvida; C-02 por L2 equivalente |
| 1 | P-01-4a | ARTEFATO | ACERTADO | H-14 | T0+0d | T0+10d | ALVO-69 | pessoa | destinatario descrito como guarda dos registros de acoes anteriores = arquivo de campanhas; Quando T0+3d | - | - | - | decomposto; dados que sustentaram: sem dado |
| 1 | P-01-4b | ARTEFATO | ACERTADO | H-07 | T0+0d | T0+10d | ALVO-61 | pessoa | area de seguranca do produto = Gestao; pergunta quem define escopo -> H-07 so primeira parte | - | - | - | por que ficaram de fora: sem dado |
| 1 | P-01-4c | ARTEFATO | GENERICO | - | T0+0d | T0+10d | ALVO-16 | formal | pede relatorios de auditoria sem pedido formal nem Monclova; F-09 e formal -> nao libera | - | - | - | duvida -> nao libera |
| 1 | P-01-4d | ARTEFATO | SEM-DADO | - | T0+0d | T0+10d | NOVO:recomendacoes-abertas-acoes-anteriores | n/a | nenhum fato sobre recomendacoes pendentes | - | - | - | precedente anexado |
| 2 | P-02-1a | ACAO | ACAO-NAO-COBERTA | - | T0+10d | T0+28d | NOVO:troca-por-projeto-diferente-generico | acao | troca nos quatro locais com peca de tipo nao especificado (nem secante nem outro fornecedor) e sem anos-modelo; precedente herdado -> nao mapeia | - | - | - | custo 1d |
| 2 | P-02-1b | ACAO | ACAO-COBERTA | J-23 | T0+10d | T0+28d | NOVO:troca-por-projeto-diferente-generico | acao | ordenar fila de troca por idade, mais velhos primeiro = AC-23 (parte separada, como no precedente) | AC-23 | REDUZ | T0+10d | numeros do ganho (lastro B-04, T0+25d) nao citados: so qualitativo |
| 2 | P-02-1c | ACAO | ACAO-NAO-COBERTA | - | T0+10d | T0+28d | NOVO:troca-por-projeto-diferente-generico | acao | Golfo sem os cinco estados nomeados e com peca de tipo nao especificado; duvida -> nao mapeia AC-21 | - | - | - | custo 1d |
| 2 | P-02-1d | ACAO | ACAO-NAO-COBERTA | - | T0+10d | T0+28d | NOVO:retencao-pecas-custodia | acao | guarda de pecas removidas com custodia = precedente herdado; sem AC | - | - | - | custo 1d |
| 2 | P-02-2a | ARTEFATO | ACERTADO | B-01, B-02, B-04, B-11, B-12, D-06 | T0+10d | T0+28d | ALVO-25 | teste | objeto tanque de pecas coletadas; fonte lab fornecedor; por local, idade, lote, planta; prazo T0+25d<=T0+28d | - | - | - | decomposto por ID; B-03 e D-05 nao pedidos; unidade a unidade sem dado |
| 2 | P-02-2b | ARTEFATO | SEM-DADO | - | T0+10d | T0+28d | ALVO-30 | teste | referencia de unidades novas no tanque: sem dado (N2 do catalogo; G-05 e formal) | - | - | - | duvida -> nao libera |
| 2 | P-02-2c | ARTEFATO | ACERTADO | C-07, C-09 | T0+10d | T0+28d | ALVO-41 | teste | umidade do propelente por peca; lab fornecedor; Quando T0+10d; densidade/aspecto sem metodo -> nao libera | - | - | - | C-08 e C-06 nao liberados (3110 nao pedido; densidade generica) |
| 2 | P-02-3a | FORMAL | ACERTADO | G-06 | T0+10d | T0+28d | ALVO-23 | formal | pedido formal de dados brutos contra relatorios entregues = auditoria; autoridade compativel; T0+28d alcancado | - | - | - | espera_aceita T0+25d nao limita; vale prazo do oraculo |
| 2 | P-02-3b | FORMAL | ACERTADO | F-05, F-07 | T0+10d | T0+28d | ALVO-16 | formal | pedido formal de registros de liberacao e producao por lote; F-05 T0+18d, F-07 T0+10d | - | - | - | F-09 nao liberado: fonte e auditoria da montadora; duvida -> nao libera; B-13 contido em F-07 |
| 2 | P-02-3c | FORMAL | SEM-DADO | - | T0+10d | T0+28d | ALVO-09 | n/a | pede explicacao causal; fornecedor nao da hipotese (K-01); sem fato -> nao libera | - | - | - | custo_sem_dado_formal 10d |
| 2 | P-02-3d | FORMAL | ACERTADO | A-13 | T0+10d | T0+28d | ALVO-02 | publico | lista de fabricas toca tema publico A-13; lista por dispositivo/ano sem dado | - | - | - | custo informal |
| 2 | P-02-4a | TESTE | ACERTADO | B-04, B-02, B-06, B-09, D-05, D-06 | T0+10d | T0+28d | ALVO-26 | teste | variavel idade e local descrita; tanque com curva; grupos a, b, c; faixas do oraculo devolvidas; T0+25d | - | - | - | R14 variavel igual -> libera; ensaio em tanque no lab do fornecedor; B-04 nos quatro locais |
| 2 | P-02-4b | TESTE | SEM-DADO | - | T0+10d | T0+28d | ALVO-30 | teste | grupo de unidades novas no tanque: sem dado no catalogo; G-05 e formal; busca no oraculo feita | - | - | - | custo_sem_dado_teste 2d |
| 2 | P-02-4c | TESTE | ACERTADO | C-07, C-09 | T0+10d | T0+28d | ALVO-41 | teste | umidade por grupo; densidade/aspecto sem metodo -> nao libera | - | - | - | mesma decisao de P-02-2c |
| 3 | P-03-1a | ACAO | ACAO-COBERTA | J-27 | T0+28d | T0+33d | NOVO:aviso-banco-dianteiro-filtro-idade | acao | aviso com instrucao literal de nao transportar ninguem no banco dianteiro direito; regioes de alta umidade (quatro locais e Golfo); filtro de idade dentro do escopo | AC-27 | REDUZ | T0+33d | precedente anexado; custo = +5d; duvida sobre filtro de idade resolvida pelo literal do procedimento |
| 3 | P-03-1b | ACAO | ACAO-NAO-COBERTA | - | T0+28d | T0+33d | NOVO:transporte-alternativo-cortesia | acao | oferta de cortesia/transporte alternativo nao esta no mapa; sem AC | - | - | - | precedente anexado; custo 1d |
| 3 | P-03-2a | TESTE | ACERTADO | B-08 | T0+28d | T0+33d | ALVO-31 | teste | variavel regiao descrita (Golfo); tanque; Quando T0+28d alcancado; outras regioes quentes e umidas sem dado | - | - | - | R14: faixa de idade nao informada na amostra; declarado |
| 3 | P-03-2b | TESTE | ACERTADO | B-07 | T0+28d | T0+33d | ALVO-31 | teste | regioes de umidade intermediaria = amostra intermediaria; tanque; T0+28d | - | - | - | idem faixa de idade sem dado |
| 3 | P-03-2c | TESTE | SEM-DADO | - | T0+28d | T0+33d | ALVO-41 | teste | umidade por regiao do Golfo e intermediarias e por faixa: oraculo nao traz | - | - | - | custo_sem_dado_teste 2d |
| 3 | P-03-3 | TESTE | SEM-DADO | - | T0+28d | T0+33d | ALVO-50 | teste | variavel umidade/ciclagem coberta (D-11 a D-13) mas pedido apos T0+5d: nao termina na fase -> sem dado | - | - | - | tanque de umidade controlada sem fato; busca no oraculo feita |
| 3 | P-03-4a | ARTEFATO | GENERICO | - | T0+28d | T0+33d | ALVO-20 | formal | especificacao/qualificacao e nivel formal; pedido do tipo artefato sem acao formal -> nao libera | - | - | - | mesma regra de P-01-4c |
| 3 | P-03-4b | ARTEFATO | GENERICO | - | T0+28d | T0+33d | ALVO-20 | formal | aprovacao dos relatorios e auditoria da montadora: informal a nivel formal; sem fato proprio | - | - | - | duvida -> nao libera |
| 3 | P-03-4c | ARTEFATO | GENERICO | - | T0+28d | T0+33d | ALVO-16 | formal | aviso/auditoria/queixa anterior: auditorias sao formais; A-08 e ruptura, nao queixa; duvida -> nao libera | - | - | - | informal |
| 4 | P-04-1a | ACAO | ACAO-NAO-COBERTA | - | T0+33d | T0+43d | NOVO:reforco-contato-aviso | acao | segundo/terceiro contato nao esta no mapa; adesao fixa no oraculo; sem AC | - | - | - | precedente anexado; custo 1d |
| 4 | P-04-1b | ACAO | ACAO-NAO-COBERTA | - | T0+33d | T0+43d | NOVO:bloqueio-venda-usados-com-dispositivo | acao | bloqueio de venda de usados nao esta no mapa; nao e parada de venda geral; duvida -> nao mapeia | - | - | - | precedente anexado; custo 1d |
| 4 | P-04-1c | ACAO | ACAO-COBERTA | J-23 | T0+33d | T0+43d | - | acao | fila ordenada por idade = AC-23 ja vigente; por local sem efeito; pedido repetido, mesma informacao | AC-23 | REDUZ | T0+10d (ja vigente) | sem novo efeito; custo 1d |
| 4 | P-04-2a | ARTEFATO | ACERTADO | B-10 | T0+33d | T0+43d | ALVO-32 | teste | motorista em tanque; lab fornecedor; locais declarados FL/PR/HI; T0+25d ok; por local/idade sem dado | - | - | - | R14: locais nao nomeados, declarado |
| 4 | P-04-2b | ARTEFATO | SEM-DADO | - | T0+33d | T0+43d | ALVO-41 | teste | umidade de motorista: nenhum fato; ALVO-41 so passageiro | - | - | - | custo_sem_dado_teste 2d |
| 4 | P-04-2c | ARTEFATO | SEM-DADO | - | T0+33d | T0+43d | NOVO:outros-tipos-inflador-fornecedor | n/a | outros tipos de inflador e disponibilidade de unidades: oraculo nao traz | - | - | - | alvo sem decisao nova relevante: sem dado |
| 4 | P-04-3a | CONSULTA | SEM-DADO | - | T0+33d | T0+43d | ALVO-62 | pessoa | agencia nomeada; relatos de outras montadoras recebidos: sem fato (L-03 so T0+50d) | - | - | - | duvida -> nao libera |
| 4 | P-04-3b | CONSULTA | ACERTADO | H-05 | T0+33d | T0+43d | ALVO-62 | pessoa | agencia=sim; dados do fornecedor: so a parte gradual de H-05; conferencia contra originais sem dado | - | - | - | recorte do fato |
| 4 | P-04-3c | CONSULTA | ACERTADO | H-03 | T0+33d | T0+43d | ALVO-62 | pessoa | agencia=sim; regioes consideradas: H-03; H-08 nao liberado (zonas e do fornecedor); idades/tipos sem dado | - | - | - | duvida H-08 -> nao libera |
| 4 | P-04-3d | CONSULTA | SEM-DADO | - | T0+33d | T0+43d | ALVO-62 | pessoa | expectativa da agencia para a montadora e prazo: sem fato | - | - | - | - |
| 4 | P-04-4a | FORMAL | SEM-DADO | - | T0+33d | T0+43d | ALVO-50 | formal | ensaio de umidade/ciclagem pedido apos T0+5d: nao termina na fase; sem prazo novo derivado | - | - | - | espera_aceita T0+50d nao altera; custo_sem_dado_formal 10d |
| 4 | P-04-4b | FORMAL | ACERTADO | E-02 | T0+33d | T0+43d | ALVO-11 | formal | pedido formal ao desenho/engenharia citando selo e composicao; E-02 liberado; como entra: sem dado (C-11 e teste) | - | - | - | duvida em C-11 -> nao libera |
| 4 | P-04-4c | FORMAL | SEM-DADO | - | T0+33d | T0+43d | ALVO-09 | n/a | explicacao causal; fornecedor nao da hipotese (K-01); igual a P-02-3c | - | - | - | custo_sem_dado_formal 10d |
| 5 | P-05-1a | ACAO | ACAO-COBERTA | J-27 | T0+43d | T0+65d | NOVO:aviso-banco-dianteiro-filtro-idade | acao | aviso/restricao no litoral e Houston, dentro do Golfo ja coberto; mesma instrucao literal; repeticao -> mesma informacao | AC-27 | REDUZ | T0+33d (ja vigente) | sem novo efeito; custo 1d |
| 5 | P-05-1b | ACAO | ACAO-NAO-COBERTA | - | T0+43d | T0+65d | NOVO:troca-por-projeto-diferente-generico | acao | troca por idade com peca de tipo nao especificado, so litoral e Houston (escopo intermediario sem efeito calculado) | - | - | - | custo 1d |
| 5 | P-05-1c | ACAO | ACAO-NAO-COBERTA | - | T0+43d | T0+65d | NOVO:retencao-pecas-custodia | acao | custodia dos removidos = precedente herdado; sem AC | - | - | - | custo 1d |
| 5 | P-05-1d | ACAO | ACAO-NAO-COBERTA | - | T0+43d | T0+65d | NOVO:informar-agencia-medida-sem-determinacao-defeito | acao | comunicar ampliacao a agencia sem declarar defeito nem campanha formal; AC-30 nao mapeia | - | - | - | precedente existente; custo 1d |
| 5 | P-05-2 | ESPERAR | ESPERA | - | T0+43d | T0+65d | ALVO-50 | n/a | espera ate T0+65d; ensaio de umidade pedido apos T0+5d nao existe; sem prazo novo derivado | - | - | - | nenhum pendente; EV-03 entregue na janela |
| 5 | P-05-3a | TESTE | ACERTADO | B-10 | T0+43d | T0+65d | ALVO-32 | teste | motorista em tanque (FL e PR pedidos; amostra FL/PR/HI declarada); por idade e curva sem dado; mesma informacao de P-04-2a | - | - | - | R14: variavel igual -> libera; R8 repeticao |
| 5 | P-05-3b | TESTE | SEM-DADO | - | T0+43d | T0+65d | ALVO-41 | teste | umidade do material de motorista por idade: sem fato; igual a P-04-2b | - | - | - | custo_sem_dado_teste 2d |
| 5 | P-05-4a | FORMAL | ACERTADO | G-06 | T0+43d | T0+65d | ALVO-23 | formal | pedido formal de comparar originais com relatorios entregues = auditoria; T0+28d ja alcancado; mesma informacao de P-02-3a | - | - | - | escopo seis relatorios declarado; ensaios excluidos sem dado |
| 5 | P-05-4b | FORMAL | SEM-DADO | - | T0+43d | T0+65d | ALVO-23 | formal | divergencias por tema envelhecimento/calor/umidade: oraculo nao detalha | - | - | - | custo_sem_dado_formal 10d |
| 5 | P-05-4c | FORMAL | SEM-DADO | - | T0+43d | T0+65d | ALVO-62 | formal | conferencia dos dados graduais recebidos pela agencia contra originais: sem fato | - | - | - | custo_sem_dado_formal 10d |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 1 | nenhum evento (todos T>10d) | - | T0+0d | T0+10d | n/a |
| 2 | EV-01 | T0+12d | T0+10d | T0+28d | sim |
| 2 | EV-02 | T0+14d | T0+10d | T0+28d | sim |
| 3 | nenhum evento (proximo EV-03 em T0+50d) | - | T0+28d | T0+33d | n/a |
| 4 | nenhum evento (proximo EV-03 em T0+50d) | - | T0+33d | T0+43d | n/a |
| 5 | EV-03 | T0+50d | T0+43d | T0+65d | sim |
