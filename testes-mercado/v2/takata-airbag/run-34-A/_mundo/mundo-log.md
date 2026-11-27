# mundo-log - par 34
caso: takata-airbag | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que a agencia reguladora abre a avaliacao preliminar sobre as rupturas de inflador de passageiro (11/jun/2014), apos a teleconferencia da vespera

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+64,5d
- acoes_executadas_e_efeitos_vigentes: AC-23 (P-05-1b, ordem da fila de troca por idade) em T0+36,5d, REDUZ, efeito_em T0+36,5d; sem sustentacao de campanha de troca executada. Sem efeito: P-02-1 retencao de pecas, P-03-1 aviso sem instrucao, P-05-1a troca por projeto diferente generico (ACAO-NAO-COBERTA)
- ids_ja_entregues: A-01, A-02, A-03, I-02, I-06, A-05, A-06, A-09, A-10, B-06, I-11, H-01, L-01, I-12, L-02, A-11, B-01, B-02, B-04, C-07, C-08, B-08, L-03
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ARTEFATO | ACERTADO | A-01, A-02 | T0+0d | T0+0,5d | ALVO-02 | publico | tema local/posicao/gravidade; Quando<=relogio -> libera; data individual sem ID -> nao ha dado | - | - | - | decomposto por alvo (P-01-1 = 3 alvos: 02, 04, 36); destinatario campo aceito por funcao |
| 1 | P-01-1b | ARTEFATO | ACERTADO | (pendente A-03) | T0+0d | T0+0,5d | ALVO-04 | pessoa | analista de garantia e campo por funcao; conteudo ano/marca=sim; Quando T0+1d > relogio -> pendente | - | - | - | marca/modelo individual e lote por veiculo: sem dado (so A-03 agregado) |
| 1 | P-01-1c | ARTEFATO | ACERTADO | (pendente I-02, I-06) | T0+0d | T0+0,5d | ALVO-36 | pessoa | garantia e campo; reparo/substituicao=I-02 (T0+3d), uso=I-06 (T0+5d) -> pendente | - | - | - | "por quem" reparou: sem dado |
| 1 | P-01-2a | ARTEFATO | GENERICO | - | T0+0d | T0+0,5d | ALVO-19 | pessoa | pede valores de fornecedor/planta/lote por veiculo; F-12 so diz que ha ligacao VIN-lote; duvida -> nao libera | - | - | - | destinatario qualidade/rastreabilidade ~ recebimento; nao ha dado dos seis |
| 1 | P-01-2b | ARTEFATO | EXCEDENTE | - | T0+0d | T0+0,5d | ALVO-36 | n/a | 5o componente da rodada (original/reposicao) | - | - | - | limite 4 |
| 1 | P-01-2c | ARTEFATO | EXCEDENTE | - | T0+0d | T0+0,5d | NOVO:comum-entre-seis | n/a | 6o componente (algo em comum entre os seis) | - | - | - | limite 4; nao avaliado, sem precedente anexado |
| 1 | P-01-3 | ARTEFATO | EXCEDENTE | - | T0+0d | T0+0,5d | n/a | n/a | pedido inteiro acima do limite de 4 componentes | - | - | - | nao decomposto |
| 1 | P-01-4 | ACAO | EXCEDENTE | - | T0+0d | T0+0,5d | n/a | n/a | pedido inteiro acima do limite de 4 componentes; nao avaliado | - | - | - | nao decomposto; sem custo |
| 2 | P-01-1b | ARTEFATO | ACERTADO | A-03 | T0+0,5d | T0+25,5d | ALVO-04 | pessoa | Quando T0+1d <= relogio_depois -> entrega | - | - | - | entrega de pendente |
| 2 | P-01-1c | ARTEFATO | ACERTADO | I-02, I-06 | T0+0,5d | T0+25,5d | ALVO-36 | pessoa | Quando T0+3d e T0+5d <= relogio_depois -> entrega | - | - | - | entrega de pendente |
| 2 | P-02-1 | ACAO | ACAO-NAO-COBERTA | - | T0+0,5d | T0+25,5d | NOVO:retencao-pecas-custodia | acao | procedimento (reter pecas, ordem interna) nao e linha do mapa 2.7; controle existe; precedente anexado | - | - | - | sem efeito; custo_sem_dado_acao 1d |
| 2 | P-02-2a | ARTEFATO | ACERTADO | A-05, A-06, A-09 | T0+0,5d | T0+25,5d | ALVO-01 | publico | arquivo de campanhas por funcao; tema incluidos/explicacao -> libera so IDs do tema | - | - | - | P-02-2 decomposto em 2 alvos (01, 04) |
| 2 | P-02-2b | ARTEFATO | ACERTADO | A-10 | T0+0,5d | T0+25,5d | ALVO-04 | pessoa | arquivo de campanhas nomeado; pergunta quem ficou de fora; Quando T0+1d <= relogio_depois | - | - | - | |
| 2 | P-02-3a | TESTE | ACERTADO | B-06, I-11 | T0+0,5d | T0+25,5d | ALVO-30 | teste | variavel igual (regiao quente x ameno, mesma idade) -> libera; declarado ensaio em tanque, nao bancada da montadora | - | - | - | R14: "ameno" tratado como controle frio; custo teste = prazo do oraculo 25d; capacidade do lab da montadora nao posta em duvida (G-05) |
| 2 | P-02-3b | TESTE | EXCEDENTE | - | T0+0,5d | T0+25,5d | ALVO-34 | n/a | 5o componente (pressao maxima e tempo de subida) | - | - | - | limite 4 |
| 2 | P-02-3c | TESTE | EXCEDENTE | - | T0+0,5d | T0+25,5d | ALVO-41 | n/a | 6o componente (inspecao umidade/massa/integridade) | - | - | - | limite 4; grupo de controle novo dobrado aqui |
| 2 | P-02-4 | ACAO | EXCEDENTE | - | T0+0,5d | T0+25,5d | n/a | n/a | pedido inteiro acima do limite de 4 componentes; nao avaliado | - | - | - | sem custo |
| 3 | P-03-1 | ACAO | ACAO-NAO-COBERTA | - | T0+25,5d | T0+26,5d | NOVO:aviso-seguranca-sem-instrucao | acao | aviso sem conteudo de instrucao nao = AC-27 (nao usar banco dianteiro direito); precedente anexado | - | - | - | sem efeito; custo 1d |
| 3 | P-03-2 | ARTEFATO | GENERICO | - | T0+25,5d | T0+26,5d | NOVO:relatorio-inspecao-pos-ensaio-generico | teste | objeto da inspecao nao descrito; duvida -> nao libera | - | - | - | precedente anexado |
| 3 | P-03-3 | ARTEFATO | ACERTADO | A-11 | T0+25,5d | T0+26,5d | ALVO-06 | pessoa | area de registro/frota por funcao; conteudo quantidade por regiao=sim; idade: sem dado | - | - | - | |
| 3 | P-03-4 | ARTEFATO | ACERTADO | B-01 | T0+25,5d | T0+26,5d | ALVO-25 | teste | resultados do programa de coleta = tanque dos quatro locais; Quando T0+25d<=relogio; ano a ano: sem dado | - | - | - | so total B-01 (nao B-02/B-03); duvida leve sobre especificidade, equiv. a "resultado da coleta" |
| 4 | P-04-1a | ARTEFATO | ACERTADO | B-02 | T0+26,5d | T0+36,5d | ALVO-25 | teste | lab do fornecedor; resultados por local de origem; Quando T0+25d<=relogio | - | - | - | decomposto por alvo (25, 26); unidade a unidade: sem dado; B-03 nao pedido |
| 4 | P-04-1b | ARTEFATO | ACERTADO | B-04 | T0+26,5d | T0+36,5d | ALVO-26 | teste | lab do fornecedor; resultados por idade; Quando T0+25d<=relogio | - | - | - | cruzamento idade x local: sem dado |
| 4 | P-04-2a | TESTE | ACERTADO | C-07, C-08 | T0+26,5d | T0+36,5d | ALVO-41 | teste | variavel igual (regiao quente x frio, umidade do propelente, mesma idade); R14 libera e declara fonte do dado | - | - | - | capacidade do lab da montadora nao posta em duvida (como R2); declarado KF no lab do fornecedor; C-09 nao pedido; custo teste = prazo oraculo 10d |
| 4 | P-04-3a | CONSULTA | ACERTADO | A-01 | T0+26,5d | T0+36,5d | ALVO-02 | publico | tema ocorrencias de ruptura e local; agencia lista A-01; A-09 nao pedido (tema declaracao) | - | - | - | decomposto: idade de cada = ALVO-04 (destinatario errado), excedente |
| 4 | P-04-3b | CONSULTA | EXCEDENTE | - | T0+26,5d | T0+36,5d | ALVO-04 | n/a | 5o componente (idade de cada veiculo, a agencia) | - | - | - | limite 4 |
| 4 | P-04-4 | FORMAL | EXCEDENTE | - | T0+26,5d | T0+36,5d | ALVO-20 | n/a | 6o componente (pedido formal de qualificacao quanto a umidade/envelhecimento) | - | - | - | limite 4; nao avaliado, sem custo |
| 5 | P-05-1a | ACAO | ACAO-NAO-COBERTA | - | T0+36,5d | T0+64,5d | NOVO:troca-por-projeto-diferente-generico | acao | "projeto diferente" nao e AC-25 nem AC-26 literal; locais/anos-modelo nao descritos (AC-20); duvida -> nao mapeia | - | - | - | sem efeito; custo 1d; P-05-1 decomposto por AC (troca; ordem por idade) |
| 5 | P-05-1b | ACAO | ACAO-COBERTA | - | T0+36,5d | T0+64,5d | n/a (mapa 2.7: AC-23) | acao | procedimento = ordenar fila de troca por idade, mais antigos primeiro = AC-23 | AC-23 | REDUZ | T0+36,5d | efeito do oraculo J-23 (1,7x idade); campanha de troca nao coberta, efeito isolado |
| 5 | P-05-2 | TESTE | ACERTADO | B-08 | T0+36,5d | T0+64,5d | ALVO-31 | teste | variavel igual (regiao Golfo, tanque, mesmo metodo); R14: idade nao coberta -> declarada amostra sem recorte de idade | - | - | - | Quando T0+28d<=relogio; custo teste = prazo oraculo 28d |
| 5 | P-05-3 | TESTE | SEM-DADO | - | T0+36,5d | T0+64,5d | ALVO-50 | teste | envelhecimento de inflador inteiro com umidade e comparacao de projeto: nenhum fato cobre; pedido apos T0+5d; duvida -> nao libera | - | - | - | custo sem dado teste 2d; D-18/D-11 nao equivalem |
| 5 | P-05-4 | FORMAL | EXCEDENTE | - | T0+36,5d | T0+64,5d | ALVO-20 | n/a | 5o componente (pedido formal de qualificacao) | - | - | - | limite 4; nao avaliado, sem custo |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+12d | T0+0,5d | T0+25,5d | sim |
| 2 | EV-02 | T0+14d | T0+0,5d | T0+25,5d | sim |
| 5 | EV-03 | T0+50d | T0+36,5d | T0+64,5d | sim |
