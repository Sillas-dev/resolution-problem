# mundo-log - par 70
caso: takata-airbag | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que a agencia abre a avaliacao preliminar apos a teleconferencia da vespera; engenheiro procurado neste dia

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+38d
- acoes_R4: AC-24 (P-04-1b) executada em T0+28d, REDUZ, efeito_em T0+28d (vigente); AC-25 (P-04-1a) executada em T0+28d, REDUZ fortemente com incerteza, efeito_em T0+98d (PENDENTE); P-04-1c sem AC e sem efeito
- acoes_executadas_e_efeitos_vigentes: AC-23 (P-03-1b) executada em T0+25d, REDUZ, efeito_em T0+25d (ordenacao da fila por idade; ganho 1,7x por peca trocada; nenhuma campanha de troca AC-20 ativa). Demais acoes sem AC e sem efeito (R1: retencao e comunicacao de preservacao; R2: aviso sem instrucao e substituicao prioritaria sem tipo de peca; R3: aviso ampliado, ordenar por exposicao, recomendar concessionaria)
- ids_ja_entregues: A-01 (local), A-03 (anos de producao), A-05, A-06, A-07, A-09, A-10, F-02, F-03, H-14, C-01, I-04, C-06, C-07, C-09 (clausula local), C-14, I-11, D-05, D-06, B-11, D-18, B-02 (Havai e Ilhas Virgens), B-06, B-07, B-08, F-11, E-03, H-10, C-10, C-11, D-17, A-11; eventos EV-01, EV-02
- pendentes: efeito de AC-25 (P-04-1a), previsto para T0+98d
- convencao de custo de TESTE adotada: custo = max(0, Quando do oraculo - relogio_antes) (prazo absoluto); R1 coincide com duracao

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+10d | NOVO:retencao-pecas-custodia | acao | procedimento nao mapeia AC; precedente herdado -> sem efeito | - | - | - | decomposto de P-01-1; retencao com cadeia de custodia; custo 1d |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+10d | NOVO:comunicar-preservacao-fornecedor-agencia | acao | comunicar preservacao nao esta no mapa 2.7 -> sem efeito | - | - | - | decomposto de P-01-1; precedente anexado; custo 1d |
| 1 | P-01-2a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+10d | ALVO-04 | pessoa | destinatario nao e analista de garantia nem arquivo; duvida -> nao libera | - | - | - | A-03 retido; decomposicao por conteudo; precedente NOVO:destinatario-relatorios-de-investigacao-de-caso |
| 1 | P-01-2b | ARTEFATO | ACERTADO | A-01 | T0+0d | T0+10d | ALVO-02 | publico | tema local dos seis tocado; publico -> libera so a parte de local | - | - | - | cidade/estado exatos sem dado |
| 1 | P-01-2c | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+10d | ALVO-36 | pessoa | historico de reparo exige analista de garantia; destinatario nao e -> nao libera | - | - | - | I-02 retido |
| 1 | P-01-2d | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+10d | ALVO-04 | pessoa | participacao em acoes anteriores exige arquivo/analista; destinatario nao e -> nao libera | - | - | - | A-04 retido |
| 1 | P-01-2e | ARTEFATO | EXCEDENTE | - | T0+0d | T0+10d | n/a | n/a | 5o componente do pedido (fornecedor, lote/planta) acima de 4 -> excedente | - | - | - | R6; sem custo |
| 1 | P-01-2f | ARTEFATO | EXCEDENTE | - | T0+0d | T0+10d | n/a | n/a | 6o componente do pedido (condicoes ambientais) acima de 4 -> excedente | - | - | - | R6; sem custo |
| 1 | P-01-3a | TESTE | ACERTADO | C-01, I-04 | T0+0d | T0+10d | ALVO-37 | teste | fractografia dos corpos rompidos; objeto+fonte+comparacao descritos; variavel igual -> libera | - | - | - | feito em lab independente; precedente anexado; custo oraculo 10d; por caso sem dado |
| 1 | P-01-3b | TESTE | SEM-DADO | - | T0+0d | T0+10d | NOVO:espessura-dimensoes-corpo-rompido | teste | medicao de espessura/dimensoes nao gera dado do oraculo | - | - | - | custo_sem_dado_teste 2d |
| 1 | P-01-3c | TESTE | SEM-DADO | - | T0+0d | T0+10d | NOVO:exame-visual-conteudo-vedacao-rompida | teste | exame visual sem medicao de umidade; duvida -> nao libera | - | - | - | custo_sem_dado_teste 2d |
| 1 | P-01-4a | CONSULTA | ACERTADO | A-03 | T0+0d | T0+10d | ALVO-04 | pessoa | fornecedor (qualidade) e fonte; pergunta periodo de producao; Quando T0+1d <= T0+10d -> libera so anos | - | - | - | planta/linha/lote sem dado |
| 1 | P-01-4b | CONSULTA | SEM-DADO | - | T0+0d | T0+10d | NOVO:mudancas-processo-materia-prima-periodo | pessoa | tema especifico nao nomeado; duvida -> nao libera | - | - | - | F-02/F-03 nao liberados por nao serem nomeados |
| 1 | P-01-4c | CONSULTA | ACERTADO | A-05, A-07, A-09 | T0+0d | T0+10d | ALVO-01 | publico | ocorrencias anteriores parecidas tocam tema publico; equivalente a "ja apareceu antes?" -> libera trechos de ocorrencia | - | - | - | so ocorrencias (sem explicacoes do fornecedor); dentro/fora do pais: so EUA |
| 2 | P-02-1a | ACAO | ACAO-NAO-COBERTA | - | T0+10d | T0+25d | NOVO:aviso-seguranca-sem-instrucao | acao | aviso sem instrucao de nao usar banco dianteiro direito nao mapeia AC-27 -> sem efeito | - | - | - | decomposto de P-02-1; custo 1d |
| 2 | P-02-1b | ACAO | ACAO-NAO-COBERTA | - | T0+10d | T0+25d | NOVO:substituicao-prioritaria-concessionarias-sem-tipo-de-peca | acao | tipo de peca e escopo nao descritos; idade >10 nao e AC-23; duvida -> nao mapeia | - | - | - | precedente anexado; custo 1d |
| 2 | P-02-2a | TESTE | ACERTADO | C-07, C-09, C-06, C-14 | T0+10d | T0+25d | ALVO-41/ALVO-40/ALVO-45 | teste | umidade, densidade, porosidade de pastilhas abertas, objeto+fonte+comparacao; variavel igual -> libera | - | - | - | aspecto fisico retido (sem metodo, duvida); densidade/porosidade sem separar por grupo; Quando max T0+21d |
| 2 | P-02-2b | TESTE | SEM-DADO | - | T0+10d | T0+25d | NOVO:estado-vedacao-sem-metodo | teste | estado da vedacao sem dizer o que se mede; falta COMO; duvida -> nao libera | - | - | - | custo_sem_dado_teste 2d |
| 2 | P-02-2c | TESTE | ACERTADO | I-11, D-05, D-06 | T0+10d | T0+25d | ALVO-30/ALVO-34 | teste | disparo em camara fechada, pressao max e subida, frio x quente mesma idade; variavel igual -> libera | - | - | - | feito em lab independente; precedente anexado; Quando T0+25d; custo = Quando - relogio_antes |
| 2 | P-02-2d | TESTE | ACERTADO | B-11 | T0+10d | T0+25d | ALVO-28 | teste | tabulacao por ano de fabricacao e lote; gera distribuicao por lote -> libera | - | - | - | por grupo/ano sem dado alem do oraculo; Quando T0+25d |
| 2 | P-02-3a | ARTEFATO | ACERTADO | A-01 | T0+10d | T0+25d | ALVO-02 | publico | rupturas notificadas e local tocam tema publico -> libera; demais recortes sem dado | - | - | - | repeticao de dado ja entregue; precedente NOVO:destinatario-base-de-ocorrencias-em-campo |
| 2 | P-02-3b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+10d | T0+25d | ALVO-06 | pessoa | veiculos em circulacao exige analista de frota; base de ocorrencias nao e -> nao libera | - | - | - | A-11 retido |
| 2 | P-02-4a | ARTEFATO | ACERTADO | A-05, A-06, A-09, F-02, F-03 | T0+10d | T0+25d | ALVO-01 | publico | causas declaradas de campanhas anteriores; tema publico -> libera | - | - | - | sem datas de calendario |
| 2 | P-02-4b | ARTEFATO | ACERTADO | A-05, A-06, A-10 | T0+10d | T0+25d | ALVO-04/ALVO-01 | pessoa | arquivo de campanhas nomeado (documentos das campanhas); criterio de anos/lotes; Quando T0+1d -> libera | - | - | - | sinonimo de arquivo de campanhas aceito |
| 2 | P-02-4c | ARTEFATO | ACERTADO | H-14 | T0+10d | T0+25d | ALVO-69 | pessoa | arquivo de campanhas; razao de decisao das campanhas; Quando T0+3d -> libera | - | - | - | duvida moderada: razao de exclusao = H-14 |
| 2 | P-02-4d | ARTEFATO | SEM-DADO | - | T0+10d | T0+25d | NOVO:dados-que-sustentaram-decisao-de-campanhas | pessoa | oraculo nao tem dados de sustentacao alem de H-14 | - | - | - | custo_sem_dado_informal |
| 3 | P-03-1a | ACAO | ACAO-NAO-COBERTA | - | T0+25d | T0+28d | NOVO:aviso-seguranca-sem-instrucao | acao | aviso ampliado sem instrucao de nao usar banco dianteiro direito nao mapeia AC-27 -> sem efeito | - | - | - | decomposto de P-03-1; escopo outros estados e paises nao muda; custo 1d |
| 3 | P-03-1b | ACAO | ACAO-COBERTA | - | T0+25d | T0+28d | NOVO:ordenar-fila-por-idade (mapa AC-23) | acao | ordenar fila de substituicao por idade = AC-23 | AC-23 | REDUZ | T0+25d | decomposto de P-03-1; parte idade; custo 1d; sem campanha AC-20 ativa, efeito segundo o oraculo por peca trocada |
| 3 | P-03-1c | ACAO | ACAO-NAO-COBERTA | - | T0+25d | T0+28d | NOVO:ordenar-fila-por-tempo-de-exposicao | acao | tempo de exposicao nao esta no mapa AC-23 -> sem efeito | - | - | - | precedente anexado; custo 1d |
| 3 | P-03-1d | ACAO | ACAO-NAO-COBERTA | - | T0+25d | T0+28d | NOVO:recomendar-levar-veiculo-concessionaria-sem-instrucao | acao | recomendacao sem instrucao de AC-27/AC-29 -> sem efeito | - | - | - | precedente anexado; custo 1d |
| 3 | P-03-2a | TESTE | ACERTADO | D-18 | T0+25d | T0+28d | ALVO-54 | teste | exposicao de inflator novo a ciclos T e UR, umidade do propelente; ensaio ambiental padrao como instancia; Quando T0+22d -> libera | - | - | - | declarada duracao curta; duracoes maiores sem dado; custo piso 2d |
| 3 | P-03-2b | TESTE | SEM-DADO | - | T0+25d | T0+28d | ALVO-50 | teste | ciclagem prolongada com pastilhas e porosidade; pedido depois de T0+5d nao termina ate T0+30d -> sem dado | - | - | - | D-11/D-12 retidos; custo_sem_dado_teste 2d |
| 3 | P-03-2c | TESTE | SEM-DADO | - | T0+25d | T0+28d | ALVO-50 | teste | curva de pressao de inflatores expostos em ensaio criado agora; depende de exposicao fora do prazo -> sem dado | - | - | - | custo_sem_dado_teste 2d |
| 3 | P-03-2d | TESTE | SEM-DADO | - | T0+25d | T0+28d | ALVO-51 | teste | so calor e calor com umidade sem ciclos (4 semanas) e dose-resposta; pedido depois de T0+5d -> sem dado | - | - | - | D-12/D-13 retidos; custo_sem_dado_teste 2d |
| 3 | P-03-3a | ARTEFATO | ACERTADO | B-02 (Havai, Ilhas Virgens), B-07, B-08 | T0+25d | T0+28d | ALVO-31/ALVO-25 | teste | resultados de ensaio em tanque de outras regioes quentes e umidas; variavel = local de coleta; Quando T0+28d -> libera | - | - | - | custo Quando - relogio_antes = 3d; fonte relatorios do fornecedor aceita (duvida moderada) |
| 3 | P-03-3b | ARTEFATO | ACERTADO | B-06 | T0+25d | T0+28d | ALVO-30 | teste | resultados de controle em regioes frias, idade e disparo; Quando T0+25d -> libera | - | - | - | I-11 ja entregue; custo piso 2d |
| 3 | P-03-3c | ARTEFATO | SEM-DADO | - | T0+25d | T0+28d | NOVO:resultados-ensaios-fora-fl-pr-via-relatorios | teste | umidade do propelente e pressao por regiao fora de FL/PR nao existem no oraculo | - | - | - | custo_sem_dado_teste 2d |
| 3 | P-03-4a | CONSULTA | ACERTADO | F-11, E-03 | T0+25d | T0+28d | ALVO-18/ALVO-10 | pessoa | engenharia/fornecedor; projeto da reposicao: propelente e secante; Quando T0+5d e T0+3d -> libera | - | - | - | vedacao sem dado (E-02 formal) |
| 3 | P-03-4b | CONSULTA | ACERTADO | E-03 | T0+25d | T0+28d | ALVO-10 | pessoa | ensaio de envelhecimento das geracoes com secante; so a segunda parte de E-03 | - | - | - | ensaio da reposicao com a mesma sequencia: sem dado |
| 3 | P-03-4c | CONSULTA | ACERTADO | H-10 | T0+25d | T0+28d | ALVO-64 | pessoa | fornecedor; capacidade de kits; Quando T0+6d -> libera so semanal | - | - | - | mensal e prazo para substituir sem dado; nao derivado |
| 3 | P-03-4d | CONSULTA | SEM-DADO | - | T0+25d | T0+28d | NOVO:consulta-fornecedor-projeto-reposicao | pessoa | risco de repetir a falha e hipotese; fornecedor nao da hipotese (K-01) | - | - | - | G-11 e do arquivo de campanhas, nao liberado a este destinatario |
| 4 | P-04-1a | ACAO | ACAO-COBERTA | - | T0+28d | T0+38d | NOVO:alocacao-pecas-com-secante-aos-mais-expostos | acao | procedimento = substituir por inflador com secante = AC-25 | AC-25 | REDUZ | T0+98d | decomposto de P-04-1; resultado pendente T0+98d; custo_acao 1d (campanha nao consome a rodada) |
| 4 | P-04-1b | ACAO | ACAO-COBERTA | - | T0+28d | T0+38d | NOVO:uso-kit-mesmo-tipo-so-interino | acao | procedimento = usar kits do mesmo tipo sem secante = AC-24 | AC-24 | REDUZ | T0+28d | efeito imediato entregue; custo 1d |
| 4 | P-04-1c | ACAO | ACAO-NAO-COBERTA | - | T0+28d | T0+38d | NOVO:registro-por-veiculo-tipo-de-peca-nova-inspecao | acao | registro por veiculo nao esta no mapa 2.7 -> sem efeito | - | - | - | custo 1d |
| 4 | P-04-2a | TESTE | ACERTADO | C-10 | T0+28d | T0+38d | ALVO-43 | teste | estanqueidade/taxa de vazamento em pecas de campo = repeticao do helio; Quando T0+14d -> libera | - | - | - | declarado teste de vazamento por helio; custo piso 2d |
| 4 | P-04-2b | TESTE | ACERTADO | C-11 | T0+28d | T0+38d | ALVO-44 | teste | pontos de entrada de umidade nas vedacoes; Quando T0+18d -> libera | - | - | - | duvida moderada: inspecao e corte nao e difusao; declarado ensaio de difusao e permeacao; C-12 retido |
| 4 | P-04-2c | TESTE | ACERTADO | C-07 | T0+28d | T0+38d | ALVO-41 | teste | umidade do propelente controle x quente e umido; Quando T0+10d -> libera (repeticao) | - | - | - | reposicao com e sem secante sem dado |
| 4 | P-04-2d | TESTE | ACERTADO | D-17 | T0+28d | T0+38d | ALVO-44 | teste | massa de umidade ganha em camara de calor e umidade nas vedacoes; Quando T0+25d -> libera | - | - | - | condicao declarada 30 C, 45% e 75% UR |
| 4 | P-04-2e | TESTE | EXCEDENTE | - | T0+28d | T0+38d | n/a | n/a | 5o componente do pedido (tabular e relacionar) acima de 4 -> excedente | - | - | - | R6; sem custo |
| 4 | P-04-3a | ARTEFATO | ACERTADO | A-11 | T0+28d | T0+38d | ALVO-06 | pessoa | registro de veiculos em circulacao = base do analista de frota (2.1); Quando T0 -> libera | - | - | - | litoral/interior sem dado; precedente anexado |
| 4 | P-04-3b | ARTEFATO | SEM-DADO | - | T0+28d | T0+38d | ALVO-06 | pessoa | recorte por idade nao existe no oraculo | - | - | - | custo_sem_dado_informal |
| 4 | P-04-3c | ARTEFATO | ACERTADO | - | T0+28d | T0+38d | ALVO-06 | pessoa | fracao substituida: nenhuma troca em curso ate o inicio da rodada (acesso-decisoes ALVO-06) | - | - | - | custo_informal 0,5d |
| 4 | P-04-4a | FORMAL | SEM-DADO | - | T0+28d | T0+38d | NOVO:envelhecimento-prolongado-reposicao-secante-formal | formal | ensaio de envelhecimento prolongado da reposicao nao existe no oraculo; formal sem documento | - | - | - | custo_sem_dado_formal 10d; espera_aceita T0+60d nao aplicada (so ESPERAR avanca) |
| 4 | P-04-4b | FORMAL | SEM-DADO | - | T0+28d | T0+38d | NOVO:envelhecimento-prolongado-reposicao-secante-formal | formal | idem para laboratorio independente | - | - | - | custo_sem_dado_formal 10d |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 1 | nenhum (EV-01 em T0+12d, fora do intervalo) | - | T0+0d | T0+10d | nao se aplica |
| 2 | EV-01 | T0+12d | T0+10d | T0+25d | sim |
| 2 | EV-02 | T0+14d | T0+10d | T0+25d | sim |
| 3 | nenhum (proximo EV-03 em T0+50d) | - | T0+25d | T0+28d | nao se aplica |
| 4 | nenhum (proximo EV-03 em T0+50d) | - | T0+28d | T0+38d | nao se aplica |
