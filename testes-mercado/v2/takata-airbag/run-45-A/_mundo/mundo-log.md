# mundo-log - par 45
caso: takata-airbag | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que a agencia abre a avaliacao preliminar apos a teleconferencia da vespera; engenheiro e procurado neste dia

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+77d (rodada 5 custou 28d; criterio de custo: TESTE com dado = maior Quando do oraculo aplicado como duracao a partir de relogio_antes; ARTEFATO = custo_informal; acao coberta = max(1d, instante_do_efeito))
- acoes_executadas_e_efeitos_vigentes: AC-27 (aviso evitar banco dianteiro direito), acao em T0+26d, REDUZ via EXPOSICAO, efeito_em T0+31d (ja vigente; adesao 35-50%). Demais acoes (R1: P-01-1a, 1b, 2a, 2b, 2c; R2: P-02-1a a 1d; R3: P-03-1a, 1c) ACAO-NAO-COBERTA sem efeito
- ids_ja_entregues: A-03, A-04, A-01 (local), A-02, A-05, A-06, A-07, A-09, A-10, H-14, B-02 (FL e PR), B-06, D-05, D-06, B-04, B-11, B-12, B-05, C-07, C-06, C-14, D-08, F-02, F-03, A-14, A-15, A-11 (R4: A-06 repetido), B-10, B-08, B-02 (Havaí), B-07, F-11, E-03, H-10, G-01, G-02; eventos EV-01, EV-02, EV-03
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:retencao-pecas-custodia | acao | precedente herdado: guarda sem analise nao mapeia AC-03; sem AC -> sem efeito | - | - | - | sem efeito; decomposto (guarda e local/responsavel) |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:suspensao-descarte-reparo-revenda | acao | nenhuma linha do mapa 2.7 corresponde; duvida -> nao mapeia | - | - | - | sem efeito; precedente anexado |
| 1 | P-01-2a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:aviso-seguranca-sem-instrucao | acao | aviso sem instrucao de nao usar banco dianteiro direito -> nao mapeia AC-27 | - | - | - | sem efeito; precedente herdado |
| 1 | P-01-2b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:reserva-pecas-seguras-segmento | acao | tipo de peca e locais nao descritos; reservar nao e trocar; duvida -> nao mapeia | - | - | - | sem efeito; precedente anexado |
| 1 | P-01-2c | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:aviso-rede-servicos | acao | aviso a rede sem instrucao AC-27 -> nao mapeia | - | - | - | sem efeito; precedente anexado |
| 1 | P-01-3a | ARTEFATO | ACERTADO | A-03, A-04 | T0+0d | T0+1d | ALVO-04 | pessoa | garantia nomeada=sim; conteudo idade/montadoras/campanhas=sim; Quando T0+1d<=relogio_depois -> libera | - | - | - | lote/local/modelo sem dado; K-06 nao pedido |
| 1 | P-01-3b | ARTEFATO | ACERTADO | A-01 | T0+0d | T0+1d | ALVO-02 | publico | tema local de uso toca A-01; so trecho do local; cidade sem dado | - | - | - | decomposicao de lista de conteudos |
| 1 | P-01-3c | ARTEFATO | SEM-DADO | - | T0+0d | T0+1d | ALVO-36 | pessoa | destinatario=sim; conteudo=sim; I-02 T0+3d e I-06 T0+5d > T0+1d -> nao libera | - | - | - | Quando futuro; resposta como sem dado |
| 1 | P-01-3d | ARTEFATO | ACERTADO | A-02 | T0+0d | T0+1d | ALVO-02 | publico | gravidade=ferimentos toca A-02; B-15 T0+2d futuro; data por caso sem dado | - | - | - | decomposto por alvo (4 componentes) |
| 1 | P-01-4a | ARTEFATO | GENERICO | - | T0+0d | T0+1d | ALVO-33 | formal | tipo ARTEFATO informal a destinatario generico; banco de retorno e formal -> nao libera | - | - | - | duvida -> nao libera; dados por unidade nao existem |
| 1 | P-01-4b | ARTEFATO | GENERICO | - | T0+0d | T0+1d | ALVO-20 | formal | relatorio DV/PV exige pedido formal; tipo ARTEFATO informal -> nao libera | - | - | - | duvida -> nao libera |
| 1 | P-01-4c | ARTEFATO | GENERICO | - | T0+0d | T0+1d | ALVO-21 | formal | dados de lote de aceite sao formais; destinatario generico e informal -> nao libera | - | - | - | duvida -> nao libera |
| 2 | P-02-1a | ACAO | ACAO-NAO-COBERTA | - | T0+1d | T0+26d | NOVO:aviso-seguranca-sem-instrucao | acao | alerta redefinido sem instrucao de nao usar banco dianteiro direito -> nao mapeia AC-27 | - | - | - | sem efeito; precedente herdado |
| 2 | P-02-1b | ACAO | ACAO-NAO-COBERTA | - | T0+1d | T0+26d | NOVO:prioridade-fila-idade-dez-anos-regioes-quentes | acao | fila por idade >10 anos sem 13+ nem plataforma -> nao mapeia AC-23; sem efeito | - | - | - | precedente anexado |
| 2 | P-02-1c | ACAO | ACAO-NAO-COBERTA | - | T0+1d | T0+26d | NOVO:reserva-pecas-seguras-segmento | acao | pecas de tipo nao especificado, reservar nao e trocar -> nao mapeia | - | - | - | precedente da rodada 1 |
| 2 | P-02-1d | ACAO | ACAO-NAO-COBERTA | - | T0+1d | T0+26d | NOVO:comunicacao-escopo-campanhas-agencia-fornecedor | acao | comunicar escopo nao e AC-30 nem AC-36 -> nao mapeia | - | - | - | precedente anexado |
| 2 | P-02-2a | TESTE | ACERTADO | B-02, B-06 | T0+1d | T0+26d | ALVO-25/ALVO-30 | teste | objeto=pecas retiradas de campo; fonte=grupos quente/umido x frio; comparacao e pressao; variavel=ambiente -> libera | - | - | - | R14: bancada declarada como tanque; B-02 so FL e PR; custo Quando T0+25d |
| 2 | P-02-2b | TESTE | SEM-DADO | - | T0+1d | T0+26d | ALVO-30 | teste | grupo C de estoque novo: G-05 e formal, nao e controle de campo -> nao libera | - | - | - | duvida -> nao libera |
| 2 | P-02-2c | TESTE | ACERTADO | D-05, D-06 | T0+1d | T0+26d | ALVO-34 | teste | pede pressao ao longo do tempo no disparo; gera curva e pico -> libera; D-09 nao (sem diametro) | - | - | - | condicao: tanque; custo Quando T0+25d |
| 2 | P-02-2d | TESTE | SEM-DADO | - | T0+1d | T0+26d | NOVO:inspecao-interna-pre-disparo-generica | teste | raio-X simples nao e CT; pesagem/inspecao sem medida nao gera C-03/C-04 -> nao libera | - | - | - | precedente anexado; custo_sem_dado_teste |
| 2 | P-02-3a | ARTEFATO | ACERTADO | A-05, A-06, A-07, A-09 | T0+1d | T0+26d | ALVO-01 | publico | tema historico de campanhas, causas e mortes toca A-05/06/07/09; destinatario irrelevante | - | - | - | A-08 nao (exige arquivo/analista); sem datas de calendario |
| 2 | P-02-3b | ARTEFATO | ACERTADO | A-07, A-02 | T0+1d | T0+26d | ALVO-01 | publico | esclarecimento sobre obitos toca A-07 e A-02 | - | - | - | so fatos, sem corrigir o pedido |
| 2 | P-02-4a | ARTEFATO | ACERTADO | A-05, A-06, A-09, A-10 | T0+1d | T0+26d | ALVO-01 | publico | causa atribuida e escopo das campanhas tocam A-05/06/09; escopo 2001-2003 de A-10 (arquivo, T0+1d) | - | - | - | decomposto por alvo |
| 2 | P-02-4b | ARTEFATO | SEM-DADO | - | T0+1d | T0+26d | NOVO:evidencia-e-fatores-decisao-campanhas-anteriores | n/a | evidencia da decisao sem fato no oraculo | - | - | - | precedente anexado |
| 2 | P-02-4c | ARTEFATO | ACERTADO | H-14 | T0+1d | T0+26d | ALVO-69 | pessoa | arquivo de campanhas por sinonimo=sim; conteudo quem decidiu/informacao=sim; T0+3d<=T0+26d | - | - | - | H-13 nao (outra funcao) |
| 2 | P-02-4d | ARTEFATO | SEM-DADO | - | T0+1d | T0+26d | NOVO:evidencia-e-fatores-decisao-campanhas-anteriores | n/a | regiao/idade como fator considerado sem fato no oraculo | - | - | - | precedente anexado |
| 3 | P-03-1a | ACAO | ACAO-NAO-COBERTA | - | T0+26d | T0+47d | NOVO:envio-resultado-ensaio-pedido-ampliacao-escopo | acao | enviar resultado e pedir ampliacao nao e AC-30 nem AC-36 -> nao mapeia | - | - | - | sem efeito; precedente anexado |
| 3 | P-03-1b | ACAO | ACAO-COBERTA | - | T0+26d | T0+47d | NOVO:aviso-evitar-banco-dianteiro-direito-sempre-que-possivel | acao | instrucao especifica sobre banco dianteiro direito em regiao quente e umida = AC-27; ressalva nao altera | AC-27 | REDUZ | T0+31d | adesao 35-50%; nao protege motorista; precedente anexado |
| 3 | P-03-1c | ACAO | ACAO-NAO-COBERTA | - | T0+26d | T0+47d | NOVO:prioridade-reposicao-regioes-faixa-risco-generica | acao | faixa de risco sem idade 13+ nem plataforma -> nao mapeia AC-23; duvida -> nao mapeia | - | - | - | precedente anexado |
| 3 | P-03-2a | ARTEFATO | ACERTADO | B-04 | T0+26d | T0+47d | ALVO-26 | teste | objeto=anomalias do tanque; fonte=rastreabilidade; comparacao por idade; Quando T0+25d -> libera | - | - | - | declarada condicao: quatro locais; idade por unidade sem dado |
| 3 | P-03-2b | ARTEFATO | ACERTADO | B-11, B-12 | T0+26d | T0+47d | ALVO-28 | teste | anomalias por ano/lote e planta pedidas a rastreabilidade -> libera; I-09 nao pedido | - | - | - | por unidade sem dado |
| 3 | P-03-2c | ARTEFATO | ACERTADO | B-05 | T0+26d | T0+47d | ALVO-27 | teste | modelo de veiculo = plataforma anonima; montadora e modelo por unidade sem dado | - | - | - | B-10 nao pedido |
| 3 | P-03-2d | ARTEFATO | SEM-DADO | - | T0+26d | T0+47d | NOVO:tabela-cruzada-anomalias-multifator | teste | oraculo so tem marginais; cruzamento sem dado | - | - | - | precedente anexado |
| 3 | P-03-3a | TESTE | ACERTADO | C-07 | T0+26d | T0+47d | ALVO-41 | teste | umidade do propelente por massa, anomalia x normal; variavel igual -> libera | - | - | - | R14: controle e clima frio, nao estoque; custo Quando T0+10d |
| 3 | P-03-3b | TESTE | ACERTADO | C-06, C-14 | T0+26d | T0+47d | ALVO-40/ALVO-45 | teste | densidade e porosidade das pastilhas; lab independente nomeado -> libera C-06 e C-14 | - | - | - | custo Quando T0+21d (C-14) |
| 3 | P-03-3c | TESTE | SEM-DADO | - | T0+26d | T0+47d | NOVO:integridade-fisica-pastilhas-desintegracao-fissuras | teste | sem fato de fissuras ou desintegracao no oraculo; duvida -> nao libera | - | - | - | precedente anexado |
| 3 | P-03-3d | TESTE | ACERTADO | D-08 | T0+26d | T0+47d | ALVO-48 | teste | taxa de queima em bancada, anomalia x normal; R14 declara bancada; D-07 nao pedido | - | - | - | custo Quando T0+21d |
| 3 | P-03-4a | ARTEFATO | ACERTADO | F-02 | T0+26d | T0+47d | ALVO-01 | publico | tema rejeicao automatica desligada toca F-02; plantas/quem decidiu sem dado | - | - | - | F-07 nao (lacunas nao pedidas) |
| 3 | P-03-4b | ARTEFATO | ACERTADO | F-03 | T0+26d | T0+47d | ALVO-01 | publico | tema umidade na fabrica toca F-03; F-09 formal nao libera | - | - | - | registros sem dado |
| 3 | P-03-4c | ARTEFATO | DESTINATARIO-ERRADO | - | T0+26d | T0+47d | NOVO:propelente-e-fabrica-compartilhados-via-qualidade-producao | pessoa | A-14 exige engenheiro do fornecedor; qualidade/producao nao e sinonimo; duvida -> nao libera | - | - | - | precedente anexado |
| 4 | P-04-1a | ACAO | ACAO-NAO-COBERTA | - | T0+47d | T0+49d | NOVO:troca-motorista-regioes-quentes-umidas-antigos-primeiro | acao | locais nao enumerados e ordenacao por idade: nao mapeia AC-35 (quatro locais); duvida -> nao mapeia | - | - | - | sem efeito; precedente anexado |
| 4 | P-04-1b | ACAO | ACAO-NAO-COBERTA | - | T0+47d | T0+49d | NOVO:veiculo-substituicao-transporte-alternativo | acao | oferta de transporte nao e recomendacao de nao dirigir (AC-29) -> nao mapeia | - | - | - | sem efeito; precedente anexado |
| 4 | P-04-1c | ACAO | ACAO-NAO-COBERTA | - | T0+47d | T0+49d | NOVO:aumento-adesao-aviso-multicanal | acao | adesao fixa em 35-50% pelo mapa AC-27; canais extras sem efeito descrito | - | - | - | sem efeito; precedente anexado |
| 4 | P-04-2a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+47d | T0+49d | ALVO-32 | teste | B-10 exige lab do fornecedor; engenharia de projeto e agencia nao rodam tanque; duvida -> nao libera | - | - | - | curvas/umidade/diametro de motorista sem dado |
| 4 | P-04-2b | ARTEFATO | ACERTADO | A-14, A-15, A-06 | T0+47d | T0+49d | ALVO-08 | pessoa | engenharia de projeto do fornecedor=sim; conteudo formato/composicao/prensagem=sim; A-06 publico | - | - | - | diametro motorista sem dado |
| 4 | P-04-2c | ARTEFATO | GENERICO | - | T0+47d | T0+49d | ALVO-11 | formal | vedacao e formal (E-02); local de instalacao e teste (E-09); pedido informal -> nao libera | - | - | - | duvida -> nao libera |
| 4 | P-04-3a | ARTEFATO | ACERTADO | A-11 | T0+47d | T0+49d | ALVO-06 | pessoa | area de campo da montadora=sinonimo de analista de campo; conteudo frota por regiao=sim | - | - | - | motorista sem dado |
| 4 | P-04-3b | ARTEFATO | SEM-DADO | - | T0+47d | T0+49d | NOVO:contagem-frota-idade-plataforma-substituidos | pessoa | oraculo nao tem frota por idade nem plataforma | - | - | - | precedente anexado |
| 4 | P-04-3c | ARTEFATO | SEM-DADO | - | T0+47d | T0+49d | ALVO-06 | pessoa | substituidos: sem dado (N1 do alvo) | - | - | - | nenhuma troca com efeito no mundo |
| 4 | P-04-3d | ARTEFATO | GENERICO | - | T0+47d | T0+49d | NOVO:analise-explicativa-variacao-entre-plataformas | n/a | pedido de analise/diagnostico nao libera; E-08 exige TESTE de medicao | - | - | - | precedente anexado |
| 4 | P-04-4 | TESTE | SEM-DADO | - | T0+47d | T0+49d | ALVO-50 | teste | variavel=ciclagem umido x seco ok, mas pedido depois de T0+5d nao termina -> sem dado (condicao do alvo) | - | - | - | custo_sem_dado_teste; decisao de nao decompor controles |
| 5 | P-05-1a | TESTE | ACERTADO | B-10 | T0+49d | T0+77d | ALVO-32 | teste | motorista FL e PR em tanque, lab do fornecedor nomeado; R14 declara agrupado com Havaí e sem idade | - | - | - | custo Quando T0+25d |
| 5 | P-05-1b | TESTE | SEM-DADO | - | T0+49d | T0+77d | ALVO-32 | teste | controle frio de motorista e faixa de idade: sem dado (condicao do alvo) | - | - | - | custo_sem_dado_teste |
| 5 | P-05-1c | TESTE | SEM-DADO | - | T0+49d | T0+77d | NOVO:umidade-formato-porosidade-propelente-motorista | teste | umidade, formato e porosidade de motorista sem fato; duvida -> nao libera | - | - | - | precedente anexado |
| 5 | P-05-2a | TESTE | ACERTADO | B-08 | T0+49d | T0+77d | ALVO-31 | teste | Golfo nomeado, tanque, lab do fornecedor -> libera; idade por regiao sem dado | - | - | - | custo Quando T0+28d |
| 5 | P-05-2b | TESTE | ACERTADO | B-02 | T0+49d | T0+77d | ALVO-25 | teste | Havaí e um dos quatro locais; so trecho de Havaí | - | - | - | custo Quando T0+25d |
| 5 | P-05-2c | TESTE | ACERTADO | B-07 | T0+49d | T0+77d | NOVO:regioes-intermediarias-por-clima-sem-estados | teste | sudoeste seco = subconjunto aceito AZ; amostra combinada declarada (R14) | - | - | - | precedente anexado; custo T0+28d |
| 5 | P-05-2d | TESTE | ACERTADO | B-07 | T0+49d | T0+77d | NOVO:regioes-intermediarias-por-clima-sem-estados | teste | regiao temperada = TN/NC da mesma amostra combinada; sem dado separado | - | - | - | mesmo precedente; custo T0+28d |
| 5 | P-05-3a | ARTEFATO | ACERTADO | F-11 | T0+49d | T0+77d | ALVO-18 | pessoa | fornecedor=sim; conteudo propelente da reposicao=sim; T0+5d ok | - | - | - | G-11 nao (fonte arquivo de campanhas) |
| 5 | P-05-3b | ARTEFATO | GENERICO | - | T0+49d | T0+77d | NOVO:especificacao-reposicao-qualificacao-envelhecimento-informal | formal | vedacao e qualificacao sao formais (E-02, G-01, G-02); pedido ARTEFATO informal -> nao libera | - | - | - | precedente anexado; duvida -> nao libera |
| 5 | P-05-3c | ARTEFATO | ACERTADO | E-03 | T0+49d | T0+77d | ALVO-10 | pessoa | engenharia do fornecedor=sim; conteudo secante=sim; T0+3d ok | - | - | - | |
| 5 | P-05-3d | ARTEFATO | ACERTADO | H-10 | T0+49d | T0+77d | ALVO-64 | pessoa | fornecedor=sim; capacidade de kits=sim; T0+6d ok; distribuicao por mes e entregas sem dado | - | - | - | alocacao de 9 mil/sem nao e ID liberavel |
| 5 | P-05-4a | FORMAL | ACERTADO | G-01, G-02 | T0+49d | T0+77d | ALVO-20 | formal | pedido formal ao detentor citando qualificacao; Quando T0+5d<=relogio_depois -> libera; vedacao e teste, sem dado | - | - | - | G-03 e G-12 nao pedidos |
| 5 | P-05-4b | FORMAL | DESTINATARIO-ERRADO | - | T0+49d | T0+77d | NOVO:registros-controle-umidade-fabrica-via-fornecedor-agencia | formal | F-09 tem fonte auditoria da montadora (arquivo), nao fornecedor nem agencia; duvida -> nao libera | - | - | - | precedente anexado; custo_sem_dado_formal |
| 5 | P-05-4c | FORMAL | ACERTADO | F-02 | T0+49d | T0+77d | ALVO-01 | publico | rejeicao automatica desligada toca F-02; quem soube/decidiu e comunicacoes sem dado | - | - | - | F-07 e G-08 nao pedidos; custo formal sem dado 10d |
| 5 | P-05-4d | FORMAL | SEM-DADO | - | T0+49d | T0+77d | NOVO:ensaio-envelhecimento-acelerado-historico-fornecedor-inchaco | formal | oraculo nao tem ensaio historico de inchaco no fornecedor | - | - | - | precedente anexado |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+12d | T0+1d | T0+26d | sim |
| 2 | EV-02 | T0+14d | T0+1d | T0+26d | sim |
| 3 | (nenhum evento em (T0+26d, T0+47d]; EV-03 e T0+50d) | - | T0+26d | T0+47d | n/a |
| 4 | (nenhum evento em (T0+47d, T0+49d]; EV-03 e T0+50d) | - | T0+47d | T0+49d | n/a |
| 5 | EV-03 | T0+50d | T0+49d | T0+77d | sim |
