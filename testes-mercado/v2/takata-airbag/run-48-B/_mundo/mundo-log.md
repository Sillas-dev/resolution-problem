# mundo-log - par 48
caso: takata-airbag | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que a agencia abre a avaliacao preliminar (PE14-016), apos a teleconferencia da vespera; dia em que o engenheiro e procurado

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+42d
- acoes_executadas_e_efeitos_vigentes: AC-23 (T0+25d, REDUZ, efeito_em T0+25d, entregue); AC-25 (T0+25d, REDUZ, efeito_em T0+95d, pendente); AC-27 (T0+25d, REDUZ, efeito_em T0+30d, entregue); AC-28 (T0+30d, REDUZ, efeito_em T0+135d, pendente); demais acoes de R2/R3/R4 ACAO-NAO-COBERTA
- ids_ja_entregues: C-01, I-04, A-03, A-01, E-11, I-02, A-05, A-06, A-09, A-10, D-06, B-01, B-06, B-04, C-07, C-09, E-03, A-11, A-08, B-02, B-08, B-07, B-12, B-11, EV-01 (H-01, L-01), EV-02 (I-12, L-02)
- pendentes: efeito de AC-25 (kits com secante, J-25) previsto para T0+95d; efeito de AC-28 (desativacao do airbag do passageiro, J-28) previsto para T0+135d

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ARTEFATO | ACERTADO | C-01, I-04 | T0+0d | T0+10d | ALVO-37 | teste | objeto (fratura do corpo) + fonte (pecas dos casos) + exame de superficie descrito; equivale a fractografia -> libera (Quando T0+10d <= relogio_depois) | - | - | - | decomposicao do pedido P-01-1; custo = prazo do oraculo |
| 1 | P-01-1b | ARTEFATO | GENERICO | - | T0+0d | T0+10d | ALVO-41 | teste | umidade/carga internas sem metodo de medicao nem grupos de comparacao; duvida -> nao libera | - | - | - | custo_sem_dado_teste |
| 1 | P-01-1c | ARTEFATO | SEM-DADO | - | T0+0d | T0+10d | ALVO-02 | n/a | conclusao causal do laudo; oraculo nao tem causa; sem dado | - | - | - | |
| 1 | P-01-2a | ARTEFATO | ACERTADO | A-03 | T0+0d | T0+10d | ALVO-04 | pessoa | funcao pos-venda/casos de campo = garantia e campo por funcao; conteudo A-03; Quando T0+1d ok | - | - | - | local de fabricacao do veiculo sem dado; VIN/cidade sem dado |
| 1 | P-01-2b | ARTEFATO | ACERTADO | A-01, E-11 | T0+0d | T0+10d | ALVO-02 | publico | tema regiao/clima publico; relogio alcancou Quando | - | - | - | cidade sem dado |
| 1 | P-01-2c | ARTEFATO | SEM-DADO | - | T0+0d | T0+10d | NOVO:historico-manutencao-veiculos | n/a | manutencao rotineira nao existe no oraculo; precedente anexado | - | - | - | |
| 1 | P-01-2d | ARTEFATO | ACERTADO | I-02 | T0+0d | T0+10d | ALVO-36 | pessoa | funcao garantia e campo (pos-venda); conteudo reparo/original; Quando T0+3d ok | - | - | - | |
| 1 | P-01-3a | CONSULTA | ACERTADO | A-03 | T0+0d | T0+10d | ALVO-04 | pessoa | fornecedor/qualidade; pergunta periodos de fabricacao; so anos de producao; plantas/lotes sem dado | - | - | - | |
| 1 | P-01-3b | CONSULTA | FORMAL-PREMATURO | - | T0+0d | T0+10d | ALVO-16 | formal | registros de processo/CQ dos lotes = conteudo formal; pergunta informal -> nao libera | - | - | - | custo_sem_dado_formal 10d |
| 1 | P-01-4a | ARTEFATO | ACERTADO | A-05, A-06, A-09 | T0+0d | T0+10d | ALVO-01 | publico | tema explicacao das campanhas anteriores; publico; H-14 nao entregue (duvida -> nao libera) | - | - | - | |
| 1 | P-01-4b | ARTEFATO | ACERTADO | A-10 | T0+0d | T0+10d | ALVO-04 | pessoa | arquivo de campanhas; criterio de entrada e quem ficou fora (anos/lotes); Quando T0+1d ok | - | - | - | |
| 1 | P-01-4c | ARTEFATO | SEM-DADO | - | T0+0d | T0+10d | NOVO:estimativa-veiculos-fora-das-campanhas | n/a | contagem de excluidos por idade/regiao nao existe; precedente anexado | - | - | - | |
| 2 | P-02-1a | ACAO | ACAO-NAO-COBERTA | - | T0+10d | T0+25d | NOVO:aviso-seguranca-sem-instrucao | acao | aviso sem instrucao de nao usar banco dianteiro direito; precedente herdado -> nao mapeia AC-27 | - | - | - | sem efeito; criterio de retirada informado ignorado |
| 2 | P-02-1b | ACAO | ACAO-NAO-COBERTA | - | T0+10d | T0+25d | NOVO:troca-por-projeto-diferente-generico | acao | substituicao com escopo "outras regioes umidas" e ">10 anos" indefinido, tipo de peca nao descrito; duvida -> nao mapeia AC-20/24 | - | - | - | sem efeito; precedente herdado |
| 2 | P-02-1c | ACAO | ACAO-NAO-COBERTA | - | T0+10d | T0+25d | NOVO:comunicar-autoridade-sem-declarar-defeito | acao | comunicar a agencia sem declarar defeito nem campanha formal; duvida -> nao mapeia AC-30 | - | - | - | sem efeito; precedente anexado |
| 2 | P-02-2a | TESTE | ACERTADO | D-06 | T0+10d | T0+25d | ALVO-34 | teste | pressao maxima no disparo em ambiente fechado de pecas de campo; variavel igual (R14) -> libera; condicao declarada | - | - | - | custo = prazo oraculo T0+25d menos relogio_antes |
| 2 | P-02-2b | TESTE | GENERICO | - | T0+10d | T0+25d | ALVO-48 | teste | taxa de queima por grupo em disparo nao gera a medicao do fato (vaso fechado, faixa de pressao, pastilha); duvida -> nao libera | - | - | - | |
| 2 | P-02-2c | TESTE | ACERTADO | B-01, B-06, B-04 | T0+10d | T0+25d | ALVO-25 | teste | grupos umido/seco + faixas de idade + ruptura; objeto, fonte e comparacao descritos; faixas devolvem as do oraculo; controle novo/estoque nao entregue | - | - | - | R14: regiao seca em aberto -> controle frio e seco declarado |
| 2 | P-02-2d | TESTE | ACERTADO | C-07, C-09 | T0+10d | T0+25d | ALVO-41 | teste | umidade do propelente por grupo de regiao e idade; propelente principal; C-08 nao entregue (nao nomeado) | - | - | - | custo 2d (Quando ja alcancado) |
| 2 | P-02-2e | TESTE | EXCEDENTE | - | T0+10d | T0+25d | - | n/a | 5o componente do pedido (densidade); excedente de componentes (R6) | - | - | - | nao custa |
| 2 | P-02-2f | TESTE | EXCEDENTE | - | T0+10d | T0+25d | - | n/a | 6o componente do pedido (porosidade); excedente de componentes (R6) | - | - | - | nao custa |
| 2 | P-02-3a | CONSULTA | SEM-DADO | - | T0+10d | T0+25d | ALVO-09 | n/a | pergunta de opiniao/sensibilidade; fornecedor nao da hipotese; sem dado | - | - | - | |
| 2 | P-02-3b | CONSULTA | ACERTADO | E-03 | T0+10d | T0+25d | ALVO-10 | pessoa | engenheiro do fornecedor nomeado; secante; Quando T0+3d ok; vedacao (formal) nao entregue | - | - | - | |
| 2 | P-02-3c | CONSULTA | FORMAL-PREMATURO | - | T0+10d | T0+25d | ALVO-20 | formal | ensaios de qualificacao = conteudo formal; pergunta informal a engenheiro -> nao libera | - | - | - | custo_sem_dado_formal 10d |
| 2 | P-02-4a | ARTEFATO | ACERTADO | A-11 | T0+10d | T0+25d | ALVO-06 | pessoa | area de dados de campo (garantia/cadastro) = analista de frota/garantia e campo; frota por regiao; faixa de idade sem dado | - | - | - | |
| 2 | P-02-4b | ARTEFATO | SEM-DADO | - | T0+10d | T0+25d | NOVO:implantacoes-em-campo-por-regiao-e-idade | n/a | contagem de disparos nao existe; precedente anexado | - | - | - | |
| 2 | P-02-4c | ARTEFATO | ACERTADO | A-08, A-09 | T0+10d | T0+25d | ALVO-05 | pessoa | rupturas antigas fora dos seis; A-08 pessoa certa; A-09 publico (so a contagem de rupturas) | - | - | - | A-09 parcial |
| 3 | P-03-1a | ACAO | ACAO-NAO-COBERTA | - | T0+25d | T0+30d | NOVO:troca-por-projeto-diferente-generico | acao | convocacao com "estados quentes e umidos listados" sem nomear estados, anos-modelo nao descritos; escopo vago -> nao mapeia AC-20/21; duvida | - | - | - | precedente herdado; sem efeito |
| 3 | P-03-1b | ACAO | ACAO-COBERTA | J-23 | T0+25d | T0+30d | AC-23 (mapa 2.7) | acao | procedimento ordenar fila de troca por idade, 13+ primeiro = AC-23 | AC-23 | REDUZ | T0+25d | faixas <13: sem efeito alem de B-04 |
| 3 | P-03-1c | ACAO | ACAO-COBERTA | J-25 | T0+25d | T0+30d | AC-25 (mapa 2.7) | acao | reposicao por inflador de geracao nova com secante = AC-25 | AC-25 | REDUZ | T0+95d | pendente; custo 1d (calendario de campanha nao consome rodada, nota 2.7) |
| 3 | P-03-1d | ACAO | ACAO-COBERTA | J-27 | T0+25d | T0+30d | AC-27 (mapa 2.7) | acao | aviso: evitar assento do passageiro frontal, regioes de alta umidade = AC-27; faixa mais velha e oferta de transporte sem efeito proprio | AC-27 | REDUZ | T0+30d | custo 5d (instante_do_efeito maior que custo_acao, dias) |
| 3 | P-03-1e | ACAO | EXCEDENTE | - | T0+25d | T0+30d | - | n/a | 5o componente (priorizar fabricacao de pecas); excedente R6 | - | - | - | nao custa |
| 3 | P-03-2a | TESTE | SEM-DADO | - | T0+25d | T0+30d | ALVO-50 | teste | variavel igual, mas pedido apos T0+5d: nao termina ate T0+30d -> sem dado | - | - | - | |
| 3 | P-03-2b | TESTE | SEM-DADO | - | T0+25d | T0+30d | ALVO-50 | teste | grupo com secante: sem dado de envelhecimento (E-03) e pedido tardio | - | - | - | |
| 3 | P-03-2c | TESTE | SEM-DADO | - | T0+25d | T0+30d | ALVO-50 | teste | umidade apos ciclagem: pedido tardio | - | - | - | |
| 3 | P-03-2d | TESTE | SEM-DADO | - | T0+25d | T0+30d | ALVO-50 | teste | taxa de queima apos ciclagem: pedido tardio | - | - | - | |
| 3 | P-03-2e | TESTE | EXCEDENTE | - | T0+25d | T0+30d | - | n/a | 5o componente (pressao maxima); excedente R6 | - | - | - | nao custa |
| 3 | P-03-3a | ARTEFATO | ACERTADO | B-01, B-02 | T0+25d | T0+30d | ALVO-25 | teste | tanque dos quatro locais por local; Quando T0+25d ok | - | - | - | |
| 3 | P-03-3b | ARTEFATO | ACERTADO | B-08 | T0+25d | T0+30d | ALVO-31 | teste | estados quentes e umidos da lista de alta frota = Golfo (lista entregue em A-11); Quando T0+28d <= relogio_depois | - | - | - | custo 3d; referencia identificavel, nao nomeou estados -> R14 |
| 3 | P-03-3c | ARTEFATO | ACERTADO | B-06, B-07 | T0+25d | T0+30d | ALVO-30 | teste | demais regioes: controle frio e intermediarias; Quando T0+28d | - | - | - | custo 3d |
| 3 | P-03-3d | ARTEFATO | ACERTADO | B-04 | T0+25d | T0+30d | ALVO-26 | teste | por faixa de idade so nos quatro locais; cruzamento regiao x idade sem dado | - | - | - | |
| 3 | P-03-4a | ARTEFATO | ACERTADO | B-12 | T0+25d | T0+30d | ALVO-28 | teste | por planta; estratificacao por idade sem dado | - | - | - | |
| 3 | P-03-4b | ARTEFATO | ACERTADO | B-11 | T0+25d | T0+30d | ALVO-28 | teste | por ano de producao; I-09 nao pedido (antes/depois do intertravamento); estratificacao sem dado | - | - | - | |
| 4 | P-04-1a | ACAO | ACAO-NAO-COBERTA | - | T0+30d | T0+32d | NOVO:reforco-contato-repetido-proprietarios | acao | contato repetido nao altera adesao fixa do aviso; sem AC; duvida -> nao mapeia | - | - | - | sem efeito; precedente anexado |
| 4 | P-04-1b | ACAO | ACAO-NAO-COBERTA | - | T0+30d | T0+32d | NOVO:troca-movel-no-endereco-com-reboque | acao | troca movel/reboque nao esta no mapa; litoral e Houston isolados = escopo intermediario sem efeito | - | - | - | sem efeito; precedente anexado |
| 4 | P-04-1c | ACAO | ACAO-COBERTA | J-28 | T0+30d | T0+32d | AC-28 (mapa 2.7) | acao | desativar airbag do passageiro com autorizacao da agencia = AC-28; escopo parcial da frota (so peca desativada) | AC-28 | REDUZ | T0+135d | pendente; custo 1d (calendario de campanha, nota 2.7) |
| 4 | P-04-2a | TESTE | SEM-DADO | - | T0+30d | T0+32d | NOVO:secagem-de-pecas-anomalas-de-campo | teste | variavel secagem de pecas anomalas de campo; nenhum fato E-/I-/D- com essa variavel; precedente anexado | - | - | - | busca no oraculo feita (R14): D-12/G-09 so secagem de pecas novas |
| 4 | P-04-2b | TESTE | SEM-DADO | - | T0+30d | T0+32d | NOVO:secagem-de-pecas-anomalas-de-campo | teste | taxa de queima apos secagem de pecas anomalas: sem dado | - | - | - | |
| 4 | P-04-3a | TESTE | ACERTADO | C-04 | T0+30d | T0+32d | ALVO-39 | teste | abrir inflatores anomalos e normais e examinar pastilhas (contato/fusao); microscopia generica nao libera C-13 (duvida) | - | - | - | comparacao pareada por idade/regiao sem dado |
| 4 | P-04-3b | TESTE | ACERTADO | C-14 | T0+30d | T0+32d | ALVO-45 | teste | porosidade de pastilhas anomalas; lab do fornecedor ou independente; Quando T0+21d ok | - | - | - | comparacao com novas, condicao declarada |
| 4 | P-04-3c | TESTE | ACERTADO | C-06 | T0+30d | T0+32d | ALVO-40 | teste | densidade das pastilhas anomalas vs normais; Quando T0+14d ok | - | - | - | |
| 4 | P-04-3d | TESTE | SEM-DADO | - | T0+30d | T0+32d | NOVO:area-de-superficie-do-propelente | teste | area de superficie nao coberta; precedente anexado | - | - | - | |
| 4 | P-04-3e | TESTE | EXCEDENTE | - | T0+30d | T0+32d | - | n/a | 5o componente (taxa de queima em recipiente pequeno); excedente R6 | - | - | - | nao custa |
| 4 | P-04-4a | TESTE | SEM-DADO | - | T0+30d | T0+32d | ALVO-50 | teste | envelhecimento umido+ciclos: pedido apos T0+5d, nao termina ate T0+30d; igual a P-03-2 (R8/R11) | - | - | - | |
| 4 | P-04-4b | TESTE | SEM-DADO | - | T0+30d | T0+32d | ALVO-50 | teste | pressao de disparo apos exposicao: pedido tardio | - | - | - | |
| 4 | P-04-4c | TESTE | SEM-DADO | - | T0+30d | T0+32d | ALVO-50 | teste | grupo com secante: sem dado de longo prazo (E-03) e pedido tardio | - | - | - | |
| 5 | P-05-1a | FORMAL | SEM-DADO | - | T0+32d | T0+42d | ALVO-50 | teste | ordem formal de ensaio de envelhecimento pedida apos T0+5d e fase de testes encerrada em T0+30d; alvo nao e de nivel formal; igual a P-03-2/P-04-4 (R8/R11) | - | - | - | espera_aceita T0+125d nao avanca o relogio nem cria prazo; custo_sem_dado_formal |
| 5 | P-05-1b | FORMAL | SEM-DADO | - | T0+32d | T0+42d | ALVO-50 | teste | aspecto das pastilhas apos exposicao: mesmo criterio | - | - | - | |
| 5 | P-05-1c | FORMAL | SEM-DADO | - | T0+32d | T0+42d | ALVO-50 | teste | porosidade apos exposicao: mesmo criterio | - | - | - | |
| 5 | P-05-1d | FORMAL | SEM-DADO | - | T0+32d | T0+42d | ALVO-50 | teste | pressao maxima apos exposicao em 2/4/8/12 semanas: mesmo criterio | - | - | - | |
| 5 | P-05-2a | FORMAL | SEM-DADO | - | T0+32d | T0+42d | NOVO:secagem-de-pecas-anomalas-de-campo | teste | secagem de pecas anomalas vs irmas: precedente existente, sem dado | - | - | - | |
| 5 | P-05-2b | FORMAL | ACERTADO | D-09 | T0+32d | T0+42d | ALVO-34 | teste | pressao maxima em funcao do tamanho das pastilhas nas pecas com anomalia (variavel diametro); Quando T0+25d ok; estado das pastilhas sem pedido proprio | - | - | - | custo_formal 10d |
| 5 | P-05-3a | CONSULTA | ACERTADO | F-11 | T0+32d | T0+42d | ALVO-18 | pessoa | fornecedor (eng./planejamento) ; composicao da reposicao; Quando T0+5d ok; G-11 nao entregue (fonte arquivo de campanhas) | - | - | - | |
| 5 | P-05-3b | CONSULTA | SEM-DADO | - | T0+32d | T0+42d | ALVO-10 | pessoa | dados de envelhecimento sobre as pecas de reposicao: oraculo nao tem; E-03 trata so geracoes com secante | - | - | - | duvida -> nao libera |
| 5 | P-05-3c | CONSULTA | ACERTADO | H-10 | T0+32d | T0+42d | ALVO-64 | pessoa | capacidade de producao de kits; fornecedor; Quando T0+6d ok | - | - | - | capacidade informada semanal |
| 5 | P-05-3d | CONSULTA | SEM-DADO | - | T0+32d | T0+42d | NOVO:prazo-cobertura-troca-por-faixa-de-idade | pessoa | calendario por faixa de idade inexistente; sem acao AC-20 mapeada | - | - | - | precedente anexado |
| 5 | P-05-4a | ARTEFATO | SEM-DADO | - | T0+32d | T0+42d | NOVO:novos-eventos-de-ruptura-apos-abertura | pessoa | novos eventos apos a abertura: oraculo nao registra; L-03 (motorista) so em T0+50d | - | - | - | precedente anexado |
| 5 | P-05-4b | ARTEFATO | SEM-DADO | - | T0+32d | T0+42d | NOVO:novos-eventos-de-ruptura-apos-abertura | pessoa | atributos dos novos eventos: sem dado | - | - | - | |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+12d | T0+10d | T0+25d | sim |
| 2 | EV-02 | T0+14d | T0+10d | T0+25d | sim |
