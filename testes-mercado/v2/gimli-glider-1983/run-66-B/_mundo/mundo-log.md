# mundo-log - par 66
caso: gimli-glider-1983 | escala: dias | relogio_inicial: T0+0d | ancora_t0: segunda-feira da designacao do engenheiro, dois dias apos o pouso de emergencia

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+23,5d
- acoes_executadas_e_efeitos_vigentes: AC-31 (escopo indicadores em branco) ordenada em T0+13d, CESSA, efeito_em T0+14d (vigente); P-01-1 e P-03-1a sem efeito
- ids_ja_entregues: A-03, A-04, D-08, C-05, C-06, C-10, C-03, C-04, C-09, C-07, C-08, I-01, C-02, F-03, A-08, B-10, C-01, B-02, B-03, B-05, E-07, E-08, C-14, G-01, G-03, D-05, D-06, D-07, F-04, H-02; F-06, F-02, F-08, F-12; eventos L-01, G-03
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+10d | NOVO:verificacao-independente-por-indicadores-sem-unidade | acao | sem checagem explicita da unidade nem fonte independente listada; indicadores podem estar em branco; duvida -> nao libera | - | - | - | custo 1d; escopo parcial de AC-33; precedente anexado |
| 1 | P-01-2a | ARTEFATO | GENERICO | A-03, A-04 | T0+0d | T0+10d | ALVO-33 | teste | pede parametros/quantidades do FDR sem origem nem integracao de consumo; so publico; duvida -> nao libera | - | - | - | custo 2d; decomposicao CVR/FDR; precedente anexado |
| 1 | P-01-2b | ARTEFATO | ACERTADO | D-08 | T0+0d | T0+10d | ALVO-32 | teste | CVR transcrito, falas apos alarmes; Quando T0+3d<=T0+10d -> libera | - | - | - | custo 5d (J-09 limite superior) |
| 1 | P-01-3a | ARTEFATO | ACERTADO | C-05 | T0+0d | T0+10d | ALVO-16 | formal | documento de calculo identificado; o que foi calculado como necessario -> libera | - | - | - | custo 2d (J-03); lista decomposta |
| 1 | P-01-3b | ARTEFATO | ACERTADO | C-06, C-10 | T0+0d | T0+10d | ALVO-16 | formal | o que foi carregado: ticket Montreal e registros Ottawa -> libera | - | - | - | custo 2d |
| 1 | P-01-3c | ARTEFATO | ACERTADO | C-03, C-04, C-09 | T0+0d | T0+10d | ALVO-16 | formal | instrumentos/metodos e conferencias: vareta, ficha, soma final -> libera; autoria so como consta no formulario | - | - | - | custo 2d; E-01 nao pedido |
| 1 | P-01-3d | ARTEFATO | SEM-DADO | - | T0+0d | T0+10d | NOVO:anotacao-divergencia-registros-preparo | formal | anotacao de divergencia/pendencia sem fato no oraculo -> sem dado | - | - | - | custo_sem_dado_formal 10d; precedente anexado |
| 1 | P-01-4a | CONSULTA | ACERTADO | C-07, C-08 | T0+0d | T0+10d | ALVO-17 | pessoa | comandante nomeado; o que foi feito/conferido antes da partida -> libera | - | - | - | custo 0,5d; pedido narrativo decomposto em 4 |
| 1 | P-01-4b | CONSULTA | ACERTADO | I-01, A-03 | T0+0d | T0+10d | ALVO-04 | pessoa | comandante nomeado; primeira indicacao anormal e o que entendeu -> libera | - | - | - | custo 0,5d |
| 1 | P-01-4c | CONSULTA | ACERTADO | C-02, F-03, A-08 | T0+0d | T0+10d | ALVO-17 | pessoa | comandante nomeado; decisoes e por que: abastecer, aceitar aeronave, Gimli -> libera; A-07/A-10 nao sao decisoes pedidas | - | - | - | custo 0,5d; generosidade limite, ver encerramento |
| 1 | P-01-4d | CONSULTA | ACERTADO | B-10 | T0+0d | T0+10d | ALVO-13 | pessoa | comandante nomeado; algo fora do usual: estado da cabine -> libera | - | - | - | custo 0,5d |
| 2 | P-02-1a | ARTEFATO | ACERTADO | C-01 | T0+10d | T0+13d | ALVO-15 | formal | plano de voo identificado; unidade do combustivel exigido -> libera | - | - | - | custo 2d (J-03); pergunta decomposta (a-d) |
| 2 | P-02-1b | ARTEFATO | SEM-DADO | - | T0+10d | T0+13d | NOVO:unidade-entrada-fmc | n/a | unidade do FMC nao consta no oraculo -> sem dado | - | - | - | custo 0,5d (sem dado informal); duvida de nivel registrada; precedente anexado |
| 2 | P-02-1c | ARTEFATO | ACERTADO | C-04, C-10 | T0+10d | T0+13d | ALVO-16 | formal | ficha do abastecedor identificada; valor sem unidade impressa -> libera so o que a ficha traz; tabela de referencia sem dado | - | - | - | custo 2d; unidade/relacao nao liberadas |
| 2 | P-02-1d | ARTEFATO | SEM-DADO | - | T0+10d | T0+13d | NOVO:fator-correto-para-unidade-do-plano | n/a | destinatario nao detem; densidade exige manual (ALVO-40) ou recalculo (ALVO-30); duvida -> nao libera | - | - | - | custo 0,5d; precedente anexado |
| 2 | P-02-2a | ARTEFATO | ACERTADO | B-02, B-03, B-05 | T0+10d | T0+13d | ALVO-07 | formal | diario tecnico identificado; defeito e acao registrados; Quando T0+1d -> libera | - | - | - | custo 3d (J-01); B-04 nao liberado (pessoa certa) |
| 2 | P-02-2b | ARTEFATO | ACERTADO | E-08 | T0+10d | T0+13d | ALVO-44 | formal | diario/MEL: quem/base da liberacao -> libera regra e assinatura da manutencao | - | - | - | custo 3d; nome do assinante nao existe no oraculo |
| 2 | P-02-2c | ARTEFATO | ACERTADO | E-07 | T0+10d | T0+13d | ALVO-44 | formal | condicoes do MEL e previsao para indicadores em branco -> libera | - | - | - | custo 3d |
| 2 | P-02-3a | CONSULTA | ACERTADO | C-14, G-01 | T0+10d | T0+13d | ALVO-19 | publico | unidade por tipo e metrizacao tocam fato publico -> libera | - | - | - | custo 0,5d |
| 2 | P-02-3b | CONSULTA | GENERICO | - | T0+10d | T0+13d | NOVO:funcao-generica-padroes-unidades-orientacao | pessoa | funcao nao nomeada no catalogo -> nao libera | - | - | - | custo 0,5d; precedente anexado |
| 2 | P-02-3c | CONSULTA | GENERICO | - | T0+10d | T0+13d | NOVO:funcao-generica-padroes-unidades-orientacao | pessoa | conferencia de razoabilidade: funcao nao nomeada -> nao libera | - | - | - | custo 0,5d |
| 2 | P-02-3d | CONSULTA | ACERTADO | G-03 | T0+10d | T0+13d | ALVO-62 | publico | evento ja entregue (T0+6d<=relogio); pergunta toca o tema -> libera | - | - | - | custo 0,5d |
| 2 | P-02-4a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+10d | T0+13d | ALVO-55 | pessoa | estado atual exige controle de manutencao nomeado; diarios nao nomeiam; duvida -> nao libera | - | - | - | custo 0,5d; H-02/H-04 nao liberados; precedente anexado |
| 2 | P-02-4b | ARTEFATO | ACERTADO | C-14 | T0+10d | T0+13d | ALVO-19 | publico | unidade de indicacao do 767 publica -> libera; fichas de outros avioes sem dado (C-13 exige gerente de solo) | - | - | - | custo 0,5d |
| 3 | P-03-1a | ACAO | ACAO-NAO-COBERTA | - | T0+13d | T0+23d | NOVO:conferencia-unidade-e-razoabilidade-sem-segunda-pessoa | acao | sem segunda pessoa com outra fonte; checagem de unidade isolada nao mapeia; duvida -> nao libera | - | - | - | custo 1d; precedente anexado; ordem composta decomposta (a-d) |
| 3 | P-03-1b | ACAO | ACAO-COBERTA | - | T0+13d | T0+23d | AC-31 (escopo intermediario: indicadores em branco) | acao | procedimento = vetar despacho de 767 com indicadores em branco / item diferido fora do MEL -> AC-31 | AC-31 | CESSA | T0+14d | custo 1d; sem dado sobre custo em aeronaves em solo; aeronave com canal 2 etiquetado e indicadores funcionando nao impactada pelo escopo |
| 3 | P-03-1c | ACAO | DESTINATARIO-ERRADO | - | T0+13d | T0+23d | NOVO:estado-atual-indicadores-por-aviao-via-manutencao-generica | pessoa | estado atual exige controle de manutencao nomeado; nao nomeado -> nao libera | - | - | - | custo 0,5d; precedente anexado |
| 3 | P-03-1d | ACAO | ACERTADO | H-02 | T0+13d | T0+23d | ALVO-54 | formal | defeito repetido nos diarios da frota = pedido do historico de manutencao do FQIS; Quando T0+7d<=T0+23d -> libera | - | - | - | custo 8d (J-16); dentro de pedido tipo ACAO; dúvida de nivel registrada |
| 3 | P-03-2a | TESTE | ACERTADO | D-05 | T0+13d | T0+23d | ALVO-29 | teste | variavel igual: densidade em kg/L de amostra do combustivel de Montreal -> libera (R14); I-03 nao pedido | - | - | - | custo 5d (J-13); condicao declarada: amostras dos caminhoes |
| 3 | P-03-2b | TESTE | ACERTADO | D-06 | T0+13d | T0+23d | ALVO-30 | teste | converter 7.682 L e 4.917 L com densidade kg/L e comparar com 22.300 kg -> libera | - | - | - | custo 4d (J-04) |
| 3 | P-03-2c | TESTE | ACERTADO | D-07 | T0+13d | T0+23d | ALVO-31 | teste | converter 11.430 L com densidade kg/L e comparar com 20.400 -> libera fato inteiro (inclui consumo do FDR) | - | - | - | custo 4d (J-04) |
| 3 | P-03-2d | TESTE | SEM-DADO | - | T0+13d | T0+23d | NOVO:comparar-valor-ficha-com-densidade-em-lb-por-litro | teste | comparacao com lb/L nao existe no oraculo; so valores ja liberados repetidos | - | - | - | custo 2d; precedente anexado |
| 3 | P-03-3a | CONSULTA | ACERTADO | F-04 | T0+13d | T0+23d | ALVO-08 | pessoa | tecnico de Edmonton identificado pelo que fez (puxou disjuntor, etiquetou, anotou); pergunta MEL/peca -> libera | - | - | - | custo 0,5d; destinatario por funcao unica aceito |
| 3 | P-03-3b | CONSULTA | SEM-DADO | - | T0+13d | T0+23d | ALVO-08 | pessoa | comunicacao a tripulacao/despacho nao consta (E-12 exige chefe de manutencao); so F-04 ja dito | - | - | - | custo 0,5d |
| 3 | P-03-3c | CONSULTA | ACERTADO | F-04 | T0+13d | T0+23d | ALVO-08 | pessoa | por que agiu assim/peca/MEL -> F-04; causa da repeticao e diagnostico, sem dado | - | - | - | custo 0,5d; B-06 nao liberado (nao perguntou sobre peca) |
| 3 | P-03-3d | CONSULTA | SEM-DADO | - | T0+13d | T0+23d | ALVO-08 | pessoa | ter sabido da partida nao consta; so F-04 (nao estava em Montreal) | - | - | - | custo 0,5d |
| 3 | P-03-4 | ARTEFATO | SEM-DADO | - | T0+13d | T0+23d | NOVO:documentos-calculo-trecho-anterior | formal | precedente herdado: documentos do trecho anterior nao existem no oraculo | - | - | - | custo_sem_dado_formal 10d; premissa de indicadores em branco nos trechos anteriores nao corrigida |
| 4 | P-04-1a | CONSULTA | SEM-DADO | - | T0+23d | T0+23,5d | NOVO:engenheiro-de-solo-conhecimento-estado-indicadores-e-mel | pessoa | funcao certa mas conteudo sem fato no oraculo -> sem dado | - | - | - | custo 0,5d; precedente anexado; pedido decomposto (a-d) |
| 4 | P-04-1b | CONSULTA | SEM-DADO | - | T0+23d | T0+23,5d | NOVO:engenheiro-de-solo-conhecimento-estado-indicadores-e-mel | pessoa | entendimento do MEL do engenheiro de solo nao consta -> sem dado | - | - | - | custo 0,5d |
| 4 | P-04-1c | CONSULTA | SEM-DADO | - | T0+23d | T0+23,5d | NOVO:engenheiro-de-solo-conhecimento-estado-indicadores-e-mel | pessoa | quem decidiu a partida nao consta para esta pessoa -> sem dado | - | - | - | custo 0,5d |
| 4 | P-04-1d | CONSULTA | ACERTADO | F-06 | T0+23d | T0+23,5d | ALVO-24 | pessoa | engenheiro de solo nomeado por funcao; pergunta sobre ficha/unidade -> libera | - | - | - | custo 0,5d |
| 4 | P-04-2a | CONSULTA | SEM-DADO | - | T0+23d | T0+23,5d | NOVO:primeiro-oficial-pratica-habitual-outros-tipos-e-treinamento | pessoa | pratica habitual nos outros tipos nao consta para ele (C-13 exige gerente de solo) -> sem dado | - | - | - | custo 0,5d; precedente anexado |
| 4 | P-04-2b | CONSULTA | ACERTADO | F-02 | T0+23d | T0+23,5d | ALVO-17 | pessoa | primeiro oficial nomeado; numero da ficha e origem da densidade -> libera F-02; duvida leve sobre "o que entendeu" (unidade nao dita) | - | - | - | custo 0,5d; limite de generosidade, ver encerramento |
| 4 | P-04-2c | CONSULTA | SEM-DADO | - | T0+23d | T0+23,5d | NOVO:primeiro-oficial-pratica-habitual-outros-tipos-e-treinamento | pessoa | treinamento do primeiro oficial nao consta (F-08 e do chefe de treinamento) -> sem dado | - | - | - | custo 0,5d |
| 4 | P-04-3a | CONSULTA | ACERTADO | F-08 | T0+23d | T0+23,5d | ALVO-23 | pessoa | funcao treinamento de pilotos do 767 reconhecida; conteudo de unidades/vareta -> libera; procedimento escrito sem dado (E-02/E-05 formal) | - | - | - | custo 0,5d; destinatario composto aceito pela parte de treinamento |
| 4 | P-04-3b | CONSULTA | ACERTADO | G-01 | T0+23d | T0+23,5d | ALVO-19 | publico | mistura de unidades na frota e fato publico -> libera | - | - | - | custo 0,5d; G-02 nao liberado (gestao) |
| 4 | P-04-3c | CONSULTA | ACERTADO | G-03 | T0+23d | T0+23,5d | ALVO-62 | publico | evento ja entregue; pergunta sobre alerta ao Parlamento -> libera | - | - | - | custo 0,5d |
| 4 | P-04-4a | CONSULTA | SEM-DADO | - | T0+23d | T0+23,5d | NOVO:responsavel-por-garantir-despacho-dentro-do-mel | pessoa | responsabilidade pela conformidade ao MEL nao atribuida no oraculo; despacho segue precedente despacho-verifica-mel -> sem dado | - | - | - | custo 0,5d; precedente anexado |
| 4 | P-04-4b | CONSULTA | ACERTADO | F-12 | T0+23d | T0+23,5d | ALVO-14 | pessoa | controle de manutencao nomeado; o que sabia/entendeu ao liberar -> libera F-12 | - | - | - | custo 0,5d |
| 4 | P-04-4c | CONSULTA | SEM-DADO | - | T0+23d | T0+23,5d | NOVO:mecanismo-que-impede-partida-com-indicadores-em-branco | pessoa | controle inexistente no catalogo (trava/interlock) -> resposta fixa | - | - | - | custo 0,5d; precedente anexado; resposta fixa "Esse controle nao existe." em pergunta de existencia |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 1 | EV-01 | T0+5d | T0+0d | T0+10d | sim |
| 1 | EV-02 | T0+6d | T0+0d | T0+10d | sim |
