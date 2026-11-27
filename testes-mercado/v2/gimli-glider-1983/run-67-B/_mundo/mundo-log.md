# mundo-log - par 67
caso: gimli-glider-1983 | escala: dias | relogio_inicial: T0+0d | ancora_t0: segunda-feira da designacao do engenheiro, dois dias apos o pouso (dia do briefing)

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+14d
- acoes_executadas_e_efeitos_vigentes: P-01-1 em T0+0d (NOVO:medicao-fisica-pre-partida), sem efeito observavel; AC-34 em T0+6d, REDUZ, efeito_em T0+11d; AC-33 em T0+6d, REDUZ, efeito_em T0+11d; AC-31 (escopo intermediario: menos de 2 de 3 indicadores) em T0+6d, CESSA, efeito_em T0+7d. Todos com efeito ja vigente em T0+11d
- ids_ja_entregues: C-01, C-03, C-04, C-05, C-06, C-09, C-10, E-01, A-03, A-04, A-05, A-07 (parte: manual rapido), B-10 (parte: indicadores em branco), B-02, B-03, B-05, E-02 (sem valor numerico), D-01, E-07, E-08 (parte: regra do MEL), C-14, L-01, G-03, F-02 (parte), F-01, A-02 (parte), B-12, G-01, B-09 (parte), D-09, B-04 (parte), F-04 (parte), F-12, B-08, F-05
- pendentes: nenhum
- eventos entregues: EV-01 (T0+5d), EV-02 (T0+6d), ambos na rodada 2

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+3d | NOVO:medicao-fisica-pre-partida | acao | sem segunda pessoa/outra fonte/checagem de unidade; suspensao condicional; nao mapeia AC-31/AC-33; duvida -> nao libera | - | - | - | sem efeito; precedente anexado; custo 1d |
| 1 | P-01-2a | ARTEFATO | ACERTADO | C-01 | T0+0d | T0+3d | ALVO-15 | formal | plano de voo pedido; Quando T0 alcancado -> libera | - | - | - | custo 2d (J-03); pedido composto decomposto |
| 1 | P-01-2b | ARTEFATO | ACERTADO | C-06 | T0+0d | T0+3d | ALVO-16 | formal | combustivel carregado = ticket do caminhao; Quando T0 -> libera | - | - | - | custo 2d |
| 1 | P-01-2c | ARTEFATO | ACERTADO | C-03,C-04,C-05,C-09,C-10,E-01 | T0+0d | T0+3d | ALVO-16 | formal | calculo, conferencia e unidades nos formularios/fichas do voo -> libera registros; quem conferiu sem ID | - | - | - | custo 2d; quem conferiu: sem dado |
| 1 | P-01-2d | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+3d | ALVO-25 | teste | remanescente pedido a registros de preparo; sem procedimento de medicao; registros nao detem -> nao libera | - | - | - | custo 0,5d; D-01 nao entregue |
| 1 | P-01-3a | CONSULTA | ACERTADO | A-03,A-04,A-05 | T0+0d | T0+3d | ALVO-01 | publico | pergunta alarmes e indicacoes antes/depois da perda; publico T0 -> libera | - | - | - | custo 0,5d; decomposto em 4 |
| 1 | P-01-3b | CONSULTA | ACERTADO | A-03,B-10 | T0+0d | T0+3d | ALVO-13 | pessoa | tripulacao nomeada; pergunta o que indicacoes de combustivel mostravam; B-10 so parte dos indicadores em branco (parcial) | - | - | - | custo 0,5d; A-03 repetido |
| 1 | P-01-3c | CONSULTA | GENERICO | A-03,A-04 | T0+0d | T0+3d | ALVO-04 | pessoa | decisoes sem objeto nomeado (planeio, Gimli, trem) -> duvida -> so publico | - | - | - | custo 0,5d; A-07/A-08/A-10 nao entregues aqui |
| 1 | P-01-3d | CONSULTA | ACERTADO | A-07 | T0+0d | T0+3d | ALVO-04 | pessoa | tripulacao nomeada; objeto: procedimentos seguidos; entregue so a parte do manual rapido (parcial) | - | - | - | custo 0,5d |
| 1 | P-01-4a | ARTEFATO | ACERTADO | B-02,B-03,B-05 | T0+0d | T0+3d | ALVO-07 | formal | pede defeitos do diario tecnico; Quando T0+1d alcancado -> libera os tres | - | - | - | custo 3d (J-01); determinou a rodada |
| 1 | P-01-4b | ARTEFATO | ACERTADO | B-02,B-05 | T0+0d | T0+3d | ALVO-07 | formal | itens MEL no diario = trechos de B-02/B-05; MEL em si (ALVO-44) nao pedido | - | - | - | custo 3d; E-06/E-07/E-08 nao entregues |
| 1 | P-01-4c | ARTEFATO | SEM-DADO | - | T0+0d | T0+3d | ALVO-07 | formal | quem autorizou: nenhum ID no diario; B-04/B-12/F-12 exigem pessoa nomeada | - | - | - | custo 0,5d |
| 2 | P-02-1a | ARTEFATO | ACERTADO | C-04,C-10,E-01 | T0+3d | T0+6d | ALVO-16 | formal | pede unidade do fator nas fichas/formularios; documentos so trazem "sem unidade impressa" -> libera registros (repeticao) | - | - | - | custo 2d; unidade real (libras/L) so por pessoa certa, nao entregue |
| 2 | P-02-1b | ARTEFATO | ACERTADO | C-01,E-02 | T0+3d | T0+6d | ALVO-40 | formal | pede unidade em plano, manuais e doc do FMC; manual identificado; E-02 Quando T0+2d ok; doc do FMC sem fato | - | - | - | custo 3d (J-14); FMC: sem dado; C-14 nao usado aqui |
| 2 | P-02-1c | ARTEFATO | ACERTADO | E-02 | T0+3d | T0+6d | ALVO-40 | formal | densidade tipica segundo manual: E-02 diz kg/L; valor numerico nao existe no oraculo | - | - | - | custo 3d; valor: sem dado |
| 2 | P-02-2a | TESTE | ACERTADO | D-01 | T0+3d | T0+6d | ALVO-25 | teste | vareta em cada tanque da aeronave pousada e nivelada = variavel; dreno nao descrito (condicao secundaria) -> libera D-01 | - | - | - | custo 1d (J-02); R14 |
| 2 | P-02-2b | TESTE | SEM-DADO | - | T0+3d | T0+6d | ALVO-29 | teste | amostra do residuo da aeronave nao existe como dado (2.2 ALVO-29); densidade dos caminhoes e outro objeto | - | - | - | custo 2d; D-05 nao entregue |
| 2 | P-02-2c | TESTE | SEM-DADO | - | T0+3d | T0+6d | NOVO:massa-remanescente-vs-carregado | teste | massa do residuo depende de amostra inexistente; nao e recalculo dos registros em kg; precedente anexado | - | - | - | custo 2d |
| 2 | P-02-3a | CONSULTA | GENERICO | - | T0+3d | T0+6d | ALVO-11 | pessoa | destinatario "manutencao e despacho do primeiro aeroporto" sem funcao nomeada; despacho sem dado (precedente despacho-verifica-mel); duvida -> nao libera | - | - | - | custo 0,5d; B-08/B-10 nao entregues |
| 2 | P-02-3b | CONSULTA | GENERICO | - | T0+3d | T0+6d | ALVO-14 | pessoa | "quem autorizou a liberacao" nao nomeia controle de manutencao; duvida -> nao libera | - | - | - | custo 0,5d; F-12/B-12 nao entregues |
| 2 | P-02-3c | CONSULTA | ACERTADO | E-07,E-08 | T0+3d | T0+6d | ALVO-44 | formal | pergunta o que a lista de equipamento minimo exigia (inclusive conferencia alternativa); Quando T0+3d alcancado -> libera E-07 e regra de E-08 | - | - | - | custo 3d (J-01); E-08 parcial (sem a parte da assinatura do diario); E-06 nao entregue |
| 2 | P-02-3d | CONSULTA | GENERICO | - | T0+3d | T0+6d | ALVO-46 | pessoa | informacao a tripulacao/disjuntor dirigida a manutencao/despacho sem funcao nomeada; duvida -> nao libera | - | - | - | custo 0,5d; B-11/E-12 nao entregues |
| 2 | P-02-4a | CONSULTA | GENERICO | - | T0+3d | T0+6d | ALVO-42 | pessoa | destinatario descrito por funcao ambigua (treinamento/operacoes/gestao), nao sinonimo listado; duvida -> nao libera | - | - | - | custo 0,5d; E-04/F-14 nao entregues |
| 2 | P-02-4b | CONSULTA | GENERICO | - | T0+3d | T0+6d | ALVO-42 | pessoa | idem; definicao ao entrar em servico sem destinatario resolvido | - | - | - | custo 0,5d |
| 2 | P-02-4c | CONSULTA | GENERICO | - | T0+3d | T0+6d | ALVO-23 | pessoa | idem; conferencia cruzada/treinamento sem destinatario resolvido; F-08/E-05 nao entregues | - | - | - | custo 0,5d |
| 2 | P-02-4d | CONSULTA | ACERTADO | C-14 | T0+3d | T0+6d | ALVO-19 | publico | pergunta unidade da frota frente ao 767; publico T0 independe do destinatario -> libera C-14 | - | - | - | custo 0,5d; C-13 (pessoa) nao entregue |
| 3 | P-03-1a | ACAO | ACAO-COBERTA | J-34 | T0+6d | T0+11d | AC-34 | acao | densidade so em kg/L + unidade em campos, a todas as bases e tripulacoes = AC-34 | AC-34 | REDUZ | T0+11d | custo 5d; decomposto (a,b,c); ids = fonte J-34 (nao e fato G-01; oraculo J-34) |
| 3 | P-03-1b | ACAO | ACAO-COBERTA | J-33 | T0+6d | T0+11d | AC-33 | acao | segunda pessoa refaz calculo + comparacao da massa com o plano (fonte listada) + unidade explicita via (a) = AC-33 | AC-33 | REDUZ | T0+11d | custo 5d; mapeamento com leve duvida (segunda pessoa refaz calculo); elementos de AC-33 presentes |
| 3 | P-03-1c | ACAO | ACAO-COBERTA | J-31 | T0+6d | T0+7d | AC-31 | acao | aeronave com menos de 2 de 3 indicadores nao parte = escopo intermediario (so em branco/degradado); CESSA, sem dado de custo adicional | AC-31 | CESSA | T0+7d | custo 1d; duvida declarada em 2.3: so efeito da acao |
| 3 | P-03-2a | ARTEFATO | SEM-DADO | - | T0+6d | T0+11d | NOVO:documentos-calculo-trecho-anterior | formal | precedente herdado: documentos de trechos anteriores nao existem como dado | - | - | - | custo 0,5d; seguiu precedente |
| 3 | P-03-2b | ARTEFATO | SEM-DADO | - | T0+6d | T0+11d | NOVO:documentos-calculo-trecho-anterior | formal | idem; estado dos indicadores nos trechos anteriores so por pessoa (B-07) | - | - | - | custo 0,5d |
| 3 | P-03-2c | ARTEFATO | SEM-DADO | - | T0+6d | T0+11d | NOVO:documentos-calculo-trecho-anterior | formal | idem | - | - | - | custo 0,5d |
| 3 | P-03-3a | CONSULTA | ACERTADO | F-02 | T0+6d | T0+11d | ALVO-17 | pessoa | primeiro oficial nomeado; pergunta origem/entendimento do fator; so primeira frase de F-02 (parcial); oraculo nao diz o que entendiam da unidade | - | - | - | custo 0,5d |
| 3 | P-03-3b | CONSULTA | ACERTADO | F-01 | T0+6d | T0+11d | ALVO-17 | pessoa | comandante nomeado; pergunta treinamento -> F-01; primeiro oficial sem dado | - | - | - | custo 0,5d |
| 3 | P-03-3c | CONSULTA | ACERTADO | A-02 | T0+6d | T0+11d | ALVO-02 | publico | experiencia dos pilotos publica (horas, RCAF); experiencia no tipo sem dado; idade omitida | - | - | - | custo 0,5d |
| 3 | P-03-3d | CONSULTA | ACERTADO | B-12 | T0+6d | T0+11d | ALVO-13 | pessoa | comandante nomeado; pergunta se consultou manutencao/despacho -> B-12; consulta ao MEL/despacho sem dado; F-03 nao entregue | - | - | - | custo 0,5d |
| 3 | P-03-4a | ARTEFATO | ACERTADO | G-01 | T0+6d | T0+11d | ALVO-19 | publico | como a companhia adotou kg no 767: publico T0; decisao documental sem dado | - | - | - | custo 0,5d |
| 3 | P-03-4b | ARTEFATO | SEM-DADO | - | T0+6d | T0+11d | ALVO-23 | formal | planejamento/treinamento/procedimentos como documento da diretoria: sem item formal no oraculo (G-02/F-08 sao pessoa) | - | - | - | custo 0,5d |
| 3 | P-03-4c | ARTEFATO | SEM-DADO | - | T0+6d | T0+11d | ALVO-21 | formal | responsavel pelo planejamento: nenhum ID como documento | - | - | - | custo 0,5d |
| 3 | P-03-4d | ARTEFATO | ACERTADO | G-03 | T0+6d | T0+11d | ALVO-62 | publico | aviso externo antes do pouso: G-03 publico, Quando T0+6d alcancado; alertas internos sem dado | - | - | - | custo 0,5d; repete evento EV-02 |
| 4 | P-04-1a | TESTE | ACERTADO | B-09 | T0+11d | T0+13d | ALVO-12 | teste | inspecao do estado do disjuntor canal 2 e etiqueta na aeronave; Quando T0 -> libera | - | - | - | custo 2d (J-10); decomposto em 4 |
| 4 | P-04-1b | TESTE | ACERTADO | D-09 | T0+11d | T0+13d | ALVO-12 | teste | energizar com e sem o canal desativado (armado x puxado) observando 3 indicadores = variavel; Quando T0+2d ok | - | - | - | custo 2d |
| 4 | P-04-1c | TESTE | SEM-DADO | - | T0+11d | T0+13d | ALVO-34 | teste | bancada pela manutencao (nao fabricante) e pedido apos T0+10d estoura T0+30d; D-10/I-05 nao entregues | - | - | - | custo 2d (sem dado teste) |
| 4 | P-04-1d | TESTE | SEM-DADO | - | T0+11d | T0+13d | ALVO-34 | teste | registrar defeito encontrado depende do ensaio de bancada nao coberto; sem fato proprio | - | - | - | custo 2d |
| 4 | P-04-2a | CONSULTA | ACERTADO | B-04 | T0+11d | T0+13d | ALVO-08 | pessoa | tecnico da anotacao de 22/jul = tecnico de Edmonton por descricao (sinonimo listado); pergunta o que fez -> B-04 | - | - | - | custo 0,5d |
| 4 | P-04-2b | CONSULTA | ACERTADO | B-04 | T0+11d | T0+13d | ALVO-08 | pessoa | estado do disjuntor ao deixar: trecho de B-04 | - | - | - | custo 0,5d |
| 4 | P-04-2c | CONSULTA | ACERTADO | F-04 | T0+11d | T0+13d | ALVO-08 | pessoa | consulta ao MEL: so "seguiu o MEL" de F-04; peca/Montreal nao entregues | - | - | - | custo 0,5d; F-04 parcial |
| 4 | P-04-2d | CONSULTA | ACERTADO | F-04 | T0+11d | T0+13d | ALVO-08 | pessoa | registrou no diario (F-04); comunicacao de restricoes e a quem sem ID | - | - | - | custo 0,5d; E-10/E-12 nao entregues |
| 4 | P-04-3a | CONSULTA | ACERTADO | F-12 | T0+11d | T0+13d | ALVO-14 | pessoa | quem libera/assina = controle de manutencao por equivalencia funcional (leigo 2.2 "pessoal que libera os avioes"); pergunta o que entendeu -> F-12 | - | - | - | custo 0,5d; ver nota de simetria com P-02-3b |
| 4 | P-04-3b | CONSULTA | SEM-DADO | - | T0+11d | T0+13d | ALVO-14 | pessoa | como verificou o estado antes de assinar: oraculo so tem o entendimento (F-12); G-09 nao pedido | - | - | - | custo 0,5d |
| 4 | P-04-3c | CONSULTA | SEM-DADO | - | T0+11d | T0+13d | ALVO-14 | pessoa | comunicacao a tripulacao e despacho: nenhum ID | - | - | - | custo 0,5d |
| 4 | P-04-3d | CONSULTA | ACERTADO | E-07 | T0+11d | T0+13d | ALVO-44 | formal | pergunta qual era a restricao (MEL); E-07 ja liberado na rodada 2, mesma decisao (parte condicoes) | - | - | - | custo 0,5d (repeticao) |
| 4 | P-04-4a | ARTEFATO | SEM-DADO | - | T0+11d | T0+13d | NOVO:aeronaves-liberadas-hoje | formal | precedente: estado atual por aeronave exige controle de manutencao nomeado (H-04); registros genericos | - | - | - | custo 0,5d; H-04 nao entregue |
| 4 | P-04-4b | ARTEFATO | SEM-DADO | - | T0+11d | T0+13d | NOVO:aeronaves-liberadas-hoje | formal | defeitos abertos por aeronave: mesmo fato H-04 / H-02 e historico, nao pedido como historico; duvida -> nao libera | - | - | - | custo 0,5d; H-02 nao entregue |
| 4 | P-04-4c | ARTEFATO | SEM-DADO | - | T0+11d | T0+13d | NOVO:divergencias-pos-contencao | formal | divergencias apos a instrucao: oraculo nao descreve ocorrencias posteriores; precedente anexado | - | - | - | custo 0,5d |
| 5 | P-05-1a | ACAO | ACAO-NAO-COBERTA | - | T0+13d | T0+14d | NOVO:inspecao-frota-disjuntor-diario | acao | inspecao fisica unica da frota sem marcacao no diario nem regra pos-autoteste; nao mapeia AC-38; duvida -> nao libera | - | - | - | sem efeito; custo 1d; precedente anexado; resultado da inspecao de outras aeronaves sem dado |
| 5 | P-05-1b | ACAO | ACAO-NAO-COBERTA | - | T0+13d | T0+14d | NOVO:inspecao-frota-disjuntor-diario | acao | retirada por divergencia disjuntor x diario: sem linha no mapa | - | - | - | sem efeito; custo 1d |
| 5 | P-05-1c | ACAO | ACAO-COBERTA | J-31 | T0+13d | T0+14d | AC-31 | acao | retirada de aeronave com menos de 2 de 3 indicadores = escopo intermediario de AC-31 (ja executada na rodada 3) | AC-31 | CESSA | T0+7d | reexecucao; efeito ja vigente desde T0+7d; custo 1d |
| 5 | P-05-2a | CONSULTA | ACERTADO | B-08 | T0+13d | T0+14d | ALVO-11 | pessoa | equipe de manutencao de Montreal que trabalhou antes da partida, pergunta se mexeu no painel (rearmar) = leigo 2.2 ALVO-11; libera B-08 | - | - | - | custo 0,5d; atencao simetria com P-02-3a (conteudo diferente) |
| 5 | P-05-2b | CONSULTA | ACERTADO | B-08 | T0+13d | T0+14d | ALVO-11 | pessoa | quando: trecho de B-08 (antes da partida, aguardando caminhao); horario sem dado | - | - | - | custo 0,5d |
| 5 | P-05-2c | CONSULTA | ACERTADO | F-05 | T0+13d | T0+14d | ALVO-11 | pessoa | por que: F-05 (Quando T0+2d ok) | - | - | - | custo 0,5d |
| 5 | P-05-2d | CONSULTA | SEM-DADO | - | T0+13d | T0+14d | ALVO-11 | pessoa | o que informou a manutencao, despacho, tripulacao: nenhum ID | - | - | - | custo 0,5d |
| 5 | P-05-3a | ARTEFATO | SEM-DADO | - | T0+13d | T0+14d | ALVO-07 | formal | anotacoes posteriores a de 22/jul: oraculo nao descreve; B-05 e a ultima anotacao conhecida | - | - | - | custo 0,5d |
| 5 | P-05-3b | ARTEFATO | SEM-DADO | - | T0+13d | T0+14d | ALVO-44 | formal | quem assinou cada anotacao: sem ID; E-08 so sob pedido do MEL | - | - | - | custo 0,5d |
| 5 | P-05-3c | ARTEFATO | SEM-DADO | - | T0+13d | T0+14d | ALVO-47 | formal | conteudo sobre disjuntor/restricao nas anotacoes do intervalo: sem ID; E-11 nao pedido; B-05 ja entregue e fora do intervalo | - | - | - | custo 0,5d |
| 5 | P-05-4a | ARTEFATO | SEM-DADO | - | T0+13d | T0+14d | NOVO:despacho-verifica-mel | formal | procedimento de verificacao das restricoes do MEL como documento: precedente herdado; sem ID | - | - | - | custo 0,5d |
| 5 | P-05-4b | ARTEFATO | SEM-DADO | - | T0+13d | T0+14d | NOVO:despacho-verifica-mel | formal | transformacao em restricao de despacho: idem | - | - | - | custo 0,5d |
| 5 | P-05-4c | ARTEFATO | SEM-DADO | - | T0+13d | T0+14d | ALVO-46 | formal | comunicacao a tripulacao: E-12 e pessoa certa (chefe de eng. manutencao), nao documento | - | - | - | custo 0,5d |
| 5 | P-05-4d | ARTEFATO | SEM-DADO | - | T0+13d | T0+14d | ALVO-42 | formal | responsavel por etapa como documento: sem ID | - | - | - | custo 0,5d |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+5d | T0+3d | T0+6d | sim |
| 2 | EV-02 | T0+6d | T0+3d | T0+6d | sim |
