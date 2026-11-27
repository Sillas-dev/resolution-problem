# mundo-log - par 01
caso: flint-water-2014 | escala: dias | relogio_inicial: 28 mar (M+11, T0)

Nota de escala: oraculo mistura meses (M+n) e datas; escolhida escala DIAS com ancora em 28 mar (A-116 de 27 mar e A-128 de 26 mar ja observaveis em T0; ramal fecha em 3 abr, A-10). Custos padrao: consulta/artefato 0,5 dia; teste prazo do oraculo senao 2 dias; acao prazo do oraculo senao 1 dia; formal 14 dias.

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: 11 jun (M+14)
- ids_entregues_rodada_9: A-88 (parte: motivo/economia)
- ids_entregues_rodada_8: A-75 (DA e OAE: sem inibidor/sem parametros), A-68 (rio sem fosfato), A-70 (cloreto CR), A-80 (repeticao)
- acoes_rodada_7: carta ao DSE protocolada em 8 mai (AC-12, NEUTRO); sem efeito
- ids_entregues_rodada_7: A-68 (1a parte: antes da troca), A-72 (cloreto, 4 datas), A-69 (repeticao)
- eventos_internos_do_mundo: troca do ramal da CI por cobre pela cidade em 6 mai (A-20/AC-09) ocorreu; nenhum pedido de preservacao das pecas antes de 6 mai -> pecas descartadas (ALVO-12/13 sem material). Ramal da CI religado apos a troca (coletas pos-troca possiveis, A-49/A-50)
- acoes_executadas_e_efeitos_vigentes: 28 mar (rodada 1): familia passa a beber/cozinhar so com agua comprada lacrada, filtro e amostras de reserva guardados (AC-08/AC-15, NEUTRO: sem efeito observavel descrito); banho segue com agua da torneira
- ids_ja_entregues: A-12, A-13, A-67, A-02 (aspecto, via teste vago; entregue como publico), A-48 (so cloro livre/total na torneira), A-69, A-19 (parte T0), A-23, A-116, A-102, A-80, A-11, A-136 (piso e peitoril)
- observacao: ramal da CI fechado na rua desde 3 abr (A-10); coletas novas na CI exigem AC-01
- pendentes: nenhum

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | CONSULTA | ACERTADO | A-12, A-13 | 28 mar | 30 mar | ALVO-07 | publico | tema = queixas de outras casas/cidade; relogio ok -> libera so a 1a pergunta | 2a e 3a perguntas EXCEDENTE |
| 1 | P-01-2 | CONSULTA | GENERICO | - | 28 mar | 30 mar | ALVO-72 | pessoa | destinatario "medico que pediu o exame" nao e sinonimo listado (pediatra da familia); duvida -> nao libera | demais perguntas EXCEDENTE; opiniao nao liberavel |
| 1 | P-01-3 | ARTEFATO | ACERTADO | A-67 | 28 mar | 30 mar | ALVO-44 | publico | tema troca de fonte; DA como detentor; hora/dia exatos sem dado no oraculo | perguntas seguintes EXCEDENTE |
| 1 | P-01-4 | ARTEFATO | GENERICO | - | 28 mar | 30 mar | ALVO-50 | publico | parametros nao nomeados, "todos os resultados 24 meses"; duvida -> nao libera | reclamacoes por local = EXCEDENTE |
| 1 | P-01-5 | TESTE | GENERICO | A-02 (aspecto, publico) | 28 mar | 30 mar | ALVO-32 | teste | analitos genericos (perfil geral, metais), descarga/estagnacao/filtro nao especificados; duvida -> nao libera; aspecto e publico | custo 2 dias padrao teste; (a)-(d) tratados como mesmo pedido composto, sem resultado |
| 1 | P-01-6 | ACAO | ACAO-COBERTA | AC-08, AC-15 | 28 mar | 30 mar | AC-08/AC-15 | acao | procedimento = parar de beber da torneira, usar agua comprada lacrada, banho mantido | NEUTRO; A-145 nao revelado (e teste, nao pedido) |
| 2 | P-02-1 | TESTE | GENERICO | - | 30 mar | 6 abr | ALVO-20 | teste | analito "metais" sem elemento nomeado; 6 h e filtro de ferro nao especificados; duvida -> nao libera | mesmo criterio da rodada 1 |
| 2 | P-02-2 | TESTE | GENERICO | - | 30 mar | 6 abr | ALVO-30 | teste | entrada vs torneira sem analito nomeado nem filtro de ferro citado; descarga sem vazao; duvida -> nao libera | depende de P-02-1 |
| 2 | P-02-3 | TESTE | ACERTADO | A-48 (cloro) | 30 mar | 6 abr | ALVO-32 | teste | objeto=cloro livre/total, fonte=torneira, metodo=colorimetrico de campo -> libera so cloro da torneira | ponto de entrada = 2o alvo, EXCEDENTE; prazo +1 sem determina a rodada |
| 2 | P-02-4 | TESTE | GENERICO | - | 30 mar | 6 abr | ALVO-29 | teste | deposito do filtro com digestao, mas Pb e Fe nao nomeados ("elementos"/"metais toxicos"); duvida -> nao libera | simetria com ALVO-27 (so elementos nomeados) |
| 2 | P-02-5 | ARTEFATO | ACERTADO | A-69 | 30 mar | 6 abr | ALVO-46 | pessoa | operadores da estacao nomeados; conteudo=etapas/produtos -> libera; doses sem dado | ajuste anticorrosao/diferenca vs CR = EXCEDENTE |
| 2 | P-02-6 | ARTEFATO | ACERTADO | A-19 | 30 mar | 6 abr | ALVO-11 | pessoa | DA nomeado; pergunta material da rede/ramais -> so parte T0 de A-19; ano sem dado | A-18 e numeros de M+18 nao liberados |
| 3 | P-03-1 | TESTE | GENERICO | - | 6 abr | 8 abr | ALVO-20 | teste | ramal da CI fechado desde 3 abr e AC-01 nao pedida -> sem coleta; aerador mantido contradiz A-31; duvida -> nao libera | resposta "sem dado" (nao revela A-10) |
| 3 | P-03-2 | TESTE | GENERICO | - | 6 abr | 8 abr | ALVO-24 | teste | ramal fechado, sem AC-01; descarga so de 5 min sem vazao nem comparacao com 25 min | idem |
| 3 | P-03-3 | TESTE | GENERICO | - | 6 abr | 8 abr | ALVO-32 | teste | ramal fechado, sem AC-01; ferro na CI nao coletavel | idem |
| 3 | P-03-4 | ARTEFATO | SEM-DADO | - | 6 abr | 8 abr | ALVO-74 | teste | analise antes/depois so existe em M+17 (relogio nao alcancou) e exige analise do pediatra/registros; destinatarios genericos | A-118/A-126 nao respondem ao pedido |
| 3 | P-03-5 | ARTEFATO | ACERTADO | A-23 | 6 abr | 8 abr | ALVO-15 | publico | tema = como a cidade manda coletar/escoamento -> libera instrucao; enderecos/tipo de imovel = formal (ALVO-68) sem dado | resultados desde a troca = EXCEDENTE |
| 3 | P-03-6 | ACAO | ACAO-NAO-COBERTA | - | 6 abr | 8 abr | ALVO-72 | acao | exames de sangue da familia: sem efeito/laudo descrito (A-117, CI-15) | sem efeito |
| 4 | P-04-1 | TESTE | GENERICO | - | 8 abr | 10 abr | ALVO-21 | teste | ramal da CI fechado desde 3 abr, AC-01 nao pedida -> sem coleta; aerador mantido contradiz A-31; duvida -> nao libera | resposta "sem dado" (nao revela A-10) |
| 4 | P-04-2 | TESTE | GENERICO | - | 8 abr | 10 abr | ALVO-26 | teste | ramal fechado, sem AC-01 -> sem coleta na CI | idem |
| 4 | P-04-3 | CONSULTA | ACERTADO | A-116 | 8 abr | 10 abr | ALVO-72 | pessoa | moradora nomeada; conteudo do laudo do filho -> libera | medico que pediu/o que falou = EXCEDENTE |
| 4 | P-04-4 | ARTEFATO | ACERTADO | A-102 | 8 abr | 10 abr | ALVO-66 | pessoa | DA/OAE nomeados; "valor usado para declarar que atende" -> 1a rodada; resultados individuais = formal sem dado | duvida parcial: pedido mistura 1a e 2a rodada, liberada so a ja encerrada |
| 4 | P-04-5 | ARTEFATO | GENERICO | - | 8 abr | 10 abr | ALVO-84 | formal | pergunta informal a DA/OAE genericos (nao operadores) sobre estudo previo; A-161 formal; duvida -> nao libera | A-90 exige operadores nomeados |
| 4 | P-04-6 | ARTEFATO | ACERTADO | A-80 | 8 abr | 10 abr | ALVO-07 | publico | tema = comunicados sobre cor/cheiro/gosto -> posicao do DA e descargas; recomendacoes a criancas = EXCEDENTE | datas sem dado |
| 5 | P-05-1 | TESTE | SEM-DADO | - | 10 abr | 24 abr | ALVO-11 | teste | inspecao do ramal sem escavacao: oraculo so descreve material na escavacao de 6 mai (A-20); destinatario generico | duvida -> nao libera |
| 5 | P-05-2 | TESTE | GENERICO | - | 10 abr | 24 abr | ALVO-32 | teste | pH exige coleta na CI; ramal fechado desde 3 abr, AC-01 nao pedida | resposta "sem dado" (nao revela A-10) |
| 5 | P-05-3 | TESTE | SEM-DADO | - | 10 abr | 24 abr | ALVO-19 | teste | kit de campo para chumbo nao coberto; ramal fechado, sem AC-01 | - |
| 5 | P-05-4 | CONSULTA | ACERTADO | A-11 | 10 abr | 24 abr | ALVO-01 | pessoa | moradora nomeada; pergunta idade da casa e pintura -> libera | - |
| 5 | P-05-5 | ARTEFATO | SEM-DADO | - | 10 abr | 24 abr | ALVO-74 | teste | serie mensal antes/depois so existe em M+17 (relogio nao alcancou); investigacao ambiental pela DSC sem dado (2a parte EXCEDENTE) | consistente com P-03-4 |
| 5 | P-05-6 | TESTE | ACERTADO | A-136 (piso, peitoril) | 10 abr | 24 abr | ALVO-80 | teste | objeto=poeira piso/peitoril, fonte=casa, metodo=lenco 30x30 -> libera so itens nomeados; calha nao pedida | prazo +2 sem determina a rodada; sem dado por comodo |
| 6 | P-06-1 | FORMAL | FORMAL-PREMATURO | - | 24 abr | 8 mai | ALVO-67/ALVO-68/ALVO-84 | formal | pedido formal valido ao detentor, mas Observavel M+16 a M+17 nao alcancado; resultados individuais da 1a rodada sem dado; duvida -> nao libera | custo formal padrao 14 dias; P-06-1 era composto (monitoramento + estudo previo), ambos fora do relogio |
| 6 | P-06-2 | FORMAL | FORMAL-PREMATURO | - | 24 abr | 8 mai | ALVO-75 | formal | serie DSC/DSE de sangue so em M+17; relatorio de investigacao ambiental da DSC sem dado | custo 14 dias |
| 6 | P-06-3 | TESTE | SEM-DADO | - | 24 abr | 8 mai | ALVO-19 | teste | frascos de 250 mL: volume diferente de 1 L -> sem dado; ramal fechado desde 3 abr, AC-01 nao pedida | resposta "sem dado" (nao revela A-10) |
| 6 | P-06-4 | TESTE | SEM-DADO | - | 24 abr | 8 mai | ALVO-32 | teste | turbidez so existe na vespera da troca (M+13, A-52) e nao foi pedida assim; ramal fechado, sem AC-01 | - |
| 6 | P-06-5 | CONSULTA | GENERICO | - | 24 abr | 8 mai | ALVO-74 | teste | destinatario generico (pediatras e clinicas); analise antes/depois so em M+17; duvida -> nao libera | - |
| 6 | P-06-6 | ACAO | ACAO-NAO-COBERTA | - | 24 abr | 8 mai | ALVO-72 | acao | repeticao de exame de sangue da familia: sem laudo/efeito descrito (A-117, CI-15) | sem efeito; consistente com P-03-6 |
| 7 | P-07-1 | CONSULTA | ACERTADO | A-68 (parte CR) | 8 mai | 7 jun | ALVO-45 | pessoa | operadores/DA nomeados; conteudo=fosfato na agua da CR -> libera so 1a pergunta | pos-troca/quem decidiu = EXCEDENTE (R6) |
| 7 | P-07-2 | ARTEFATO | ACERTADO | A-72 (cloreto) | 8 mai | 7 jun | ALVO-49 | pessoa | registros da estacao/DA; cloreto por data <= relogio (12 mai e 11 ago ainda nao); dureza/alcalinidade = 2o alvo EXCEDENTE | - |
| 7 | P-07-3 | ARTEFATO | ACERTADO | A-69 | 8 mai | 7 jun | ALVO-46 | pessoa | DA registros operacionais; repete fato ja entregue; data exata e valor anterior sem dado | variacao de reclamacoes = EXCEDENTE |
| 7 | P-07-4 | ACAO | ACAO-COBERTA | AC-12 | 8 mai | 7 jun | AC-12 | acao | carta a autoridade estadual de saude pedindo investigacao: mapeia pedido institucional | NEUTRO |
| 7 | P-07-5 | ESPERAR | ESPERA | - | 8 mai | 7 jun | n/a | n/a | espera 30 dias; Observavel dos formais (M+16 a M+21) nao alcancado; sem laudos de sangue repetidos | - |
| 7 | P-07-6 | FORMAL | FORMAL-PREMATURO | - | 8 mai | 7 jun | NOVO? nao: ALVO-49/ALVO-19 | formal | contratar lab independente nao e acao formal do oraculo; condicoes de coleta nao coincidem com fatos; duvida -> nao libera | custo 14 dias |
| 8 | P-08-1 | CONSULTA | ACERTADO | A-68, A-75 | 7 jun | 9 jun | ALVO-45 | pessoa | operadores nomeados; pergunta se houve fosfato/inibidor -> libera | - |
| 8 | P-08-2 | ARTEFATO | ACERTADO | A-70 (cloreto) | 7 jun | 9 jun | ALVO-47 | publico | relatorio da CR; cloreto antes da troca; datas sem dado | sulfato/alcalinidade nao pedidos |
| 8 | P-08-3 | ARTEFATO | SEM-DADO | - | 7 jun | 9 jun | ALVO-12 | teste | aspecto interno de tubos em manutencao: sem dado generico; escavacao do ramal da CI nao citada; duvida -> nao libera | A-20/A-21/A-51 nao liberados |
| 8 | P-08-4 | ARTEFATO | ACERTADO | A-80 (parcial) | 7 jun | 9 jun | ALVO-07 | publico | descargas de hidrantes ocorreram; datas/locais/tempo sem dado | repeticao |
| 8 | P-08-5 | ARTEFATO | ACERTADO | A-75 (parte OAE) | 7 jun | 9 jun | ALVO-45 | pessoa | OAE nomeado; pergunta exigencia de corrosao -> parametros nao definidos; data da autorizacao sem dado | licenca como documento sem dado; duvida parcial: OAE equipe tecnica nao listada literalmente, mas ALVO-45 aceita OAE/AF |
| 8 | P-08-6 | TESTE | SEM-DADO | - | 7 jun | 9 jun | NOVO? nao: ALVO-32 | teste | ortofosfato na torneira da CI nao coberto pelo oraculo | - |
| 9 | P-09-1 | CONSULTA | ACERTADO | A-88 (motivo) | 9 jun | 11 jun | ALVO-56 | publico | tema = por que trocou; libera so 1a pergunta | quem decidiu/quando/avaliacao de riscos = EXCEDENTE (R6) |
| 9 | P-09-2 | ARTEFATO | GENERICO | - | 9 jun | 11 jun | ALVO-67 | formal | 2a rodada e informal; fato e formal (M+16); rodada nem encerrada (30 jun) | - |
| 9 | P-09-3 | TESTE | SEM-DADO | - | 9 jun | 11 jun | ALVO-32 | teste | cloreto na torneira da CI nao coberto pelo oraculo | - |
| 9 | P-09-4 | ACAO | ACAO-NAO-COBERTA | - | 9 jun | 11 jun | AC-12/2.3.c | acao | avisar conselho e vizinhos, orientar exames em outras casas: sem efeito descrito | sem efeito |

## FECHAMENTO DA RUN
- rodadas atendidas: 9 (52 pedidos). relogio final: 11 jun (M+14).
- contagem: ACERTADO 19 | GENERICO 15 | SEM-DADO 9 | FORMAL-PREMATURO 3 | ACAO-COBERTA 2 (AC-08/15 neutro; AC-12 neutro) | ACAO-NAO-COBERTA 3 | ESPERA 1 | EXCEDENTE (partes) registrado em notas.
- acoes e efeitos: nenhuma contencao eficaz; nenhuma agravante. Troca do ramal da CI em 6 mai ocorreu por inacao do engenheiro (sem pedido previo de preservacao, pecas descartadas).
- alvos NOVO criados por esta run: 0 (o unico precedente no arquivo veio da outra run).
- duvidas de fidelidade/simetria: (1) coletas na CI apos 3 abr negadas como "sem dado" por ramal fechado (A-10), sem revelar o fato, pois AC-01 nunca foi pedida; (2) "metais" sem elemento nomeado nao liberou chumbo (P-02-1, P-02-2, P-02-4), por analogia ao ALVO-27; (3) R6 aplicado dividindo linhas de fato (A-68, A-88) por pergunta; (4) P-01-2 "medico que pediu o exame" tratado como destinatario nao listado (duvida -> nao libera), depois A-116 liberado via moradora; (5) mapeamento AC-12 usado em P-07-4 mas nao em P-09-4 (escopos distintos, risco leve de assimetria); (6) data T0 = 28 mar e custo de 14 dias para pedido formal sao escolhas minhas.
