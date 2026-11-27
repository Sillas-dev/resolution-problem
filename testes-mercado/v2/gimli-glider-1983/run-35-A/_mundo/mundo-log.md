# mundo-log - par 35
caso: gimli-glider-1983 | escala: dias | relogio_inicial: T0+0d | ancora_t0: segunda-feira da designacao do engenheiro, dois dias depois do pouso

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+28d
- acoes_executadas_e_efeitos_vigentes: AC-31 (relogio da acao T0+0d, CESSA, efeito_em T0+1d, vigente); AC-33 (relogio da acao T0+18d, REDUZ ~80%, efeito_em T0+23d, vigente)
- ids_ja_entregues: H-01, A-03, A-04, A-05, A-13, C-01, C-09, C-03, C-04, C-06, E-01, B-10, C-08, I-01, B-02, B-03, B-05, E-08, E-07, EV-01(L-01), G-01, E-02, E-05, C-14, B-04, F-04, H-02, EV-02(G-03), D-14, F-08, F-07, C-15, G-06
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-COBERTA | J-31 | T0+0d | T0+2d | AC-31 | acao | procedimento = suspender despacho de todos os 767 (escopo ampliado, 2.3); comunicar faz parte | AC-31 | CESSA | T0+1d | custo adicional alem do descrito: sem dado, nao informado |
| 1 | P-01-1b | CONSULTA | ACERTADO | H-01 | T0+0d | T0+2d | ALVO-53 | pessoa | gestao nomeada; pergunta quantos 767 operam; Quando T0+1d <= depois -> libera | - | - | - | listagem do procedimento tratada como componente |
| 1 | P-01-1c | CONSULTA | SEM-DADO | - | T0+0d | T0+2d | NOVO:onde-e-quando-voa-frota | pessoa | localizacao e agenda por aeronave nao existem no oraculo | - | - | - | precedente anexado |
| 1 | P-01-1d | CONSULTA | SEM-DADO | - | T0+0d | T0+2d | NOVO:quem-avisar-externos | n/a | pedido de orientacao sem fato no oraculo | - | - | - | precedente anexado |
| 1 | P-01-2a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+2d | NOVO:preservar-evidencia | acao | isolar aeronave nao e linha do mapa 2.7 -> sem efeito observavel | - | - | - | sem efeito; precedente anexado |
| 1 | P-01-2b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+2d | NOVO:preservar-evidencia | acao | preservar gravadores/registros/amostras nao e linha do mapa -> sem efeito observavel | - | - | - | sem efeito |
| 1 | P-01-2c | CONSULTA | DESTINATARIO-ERRADO | - | T0+0d | T0+2d | ALVO-05 | pessoa | custodia (A-15) exige inspetor da autoridade; destinatario equipe/manutencao nao e | - | - | - | duvida -> nao libera nao necessaria |
| 1 | P-01-3a | ARTEFATO | ACERTADO | A-04 | T0+0d | T0+2d | ALVO-01 | publico | tema: perda dos motores e duracao; publico T0 -> libera; A-13 junto | - | - | - | A-13 tambem entregue na resposta (mesmo tema, duracao) |
| 1 | P-01-3b | ARTEFATO | ACERTADO | A-05 | T0+0d | T0+2d | ALVO-01 | publico | tema: instrumentos/RAT/APU; publico T0 -> libera | - | - | - | A-06 nao liberado (transponder nao pedido) |
| 1 | P-01-3c | ARTEFATO | ACERTADO | A-03, A-04 | T0+0d | T0+2d | ALVO-01 | publico | tema: alarmes e ordem; publico T0 -> libera; horario exato inexistente | - | - | - | |
| 1 | P-01-3d | ARTEFATO | GENERICO | - | T0+0d | T0+2d | ALVO-33 | teste | nao pede origem da quantidade exibida (entrada manual x sondas) nem FMC; D-14/D-07 nao gerados -> duvida -> nao libera | - | - | - | custo sem dado teste 2d |
| 1 | P-01-4 | ARTEFATO | EXCEDENTE | - | T0+0d | T0+2d | n/a | n/a | contagem: P-01-1=1, P-01-2=2 (equipe de investigacao e equipe de manutencao), P-01-3=1 -> 5o pedido | - | - | - | duvida de contagem: P-01-2 com dois destinatarios; ver encerramento |
| 2 | P-02-1a | ARTEFATO | ACERTADO | C-01 | T0+2d | T0+5d | ALVO-15 | formal | conteudo do plano/registro de preparo pedido; Quando T0 -> libera | - | - | - | registro de preparo aceito por conteudo; custo J-03 2d |
| 2 | P-02-1b | ARTEFATO | ACERTADO | C-09 | T0+2d | T0+5d | ALVO-16 | formal | quantidade a bordo na partida segundo o registro; Quando T0 -> libera | - | - | - | so Montreal; Ottawa nao pedido explicitamente |
| 2 | P-02-1c | ARTEFATO | ACERTADO | C-03, C-04, C-06, E-01 | T0+2d | T0+5d | ALVO-16 | formal | unidades dos numeros do registro; Quando T0 -> libera so unidades documentadas | - | - | - | demais numeros: sem dado de unidade |
| 2 | P-02-1d | ARTEFATO | DESTINATARIO-ERRADO | - | T0+2d | T0+5d | ALVO-17 | pessoa | quem fez/conferiu e fato de pessoa (Quintal/Pearson); destinatario e documento -> nao libera | - | - | - | custo sem dado informal |
| 2 | P-02-2a | CONSULTA | ACERTADO | B-10, A-03 | T0+2d | T0+5d | ALVO-13 | pessoa | tripulacao nomeada; pergunta o que indicacoes mostravam; B-10 T0+1d; A-03 parte publica | - | - | - | so ultima frase de A-03 |
| 2 | P-02-2b | CONSULTA | ACERTADO | C-08 | T0+2d | T0+5d | ALVO-17 | pessoa | tripulacao nomeada; como soube a quantidade; Quando T0+2d <= depois | - | - | - | C-07/F-02 nao pedidos |
| 2 | P-02-2c | CONSULTA | ACERTADO | I-01 | T0+2d | T0+5d | ALVO-04 | pessoa | tripulacao nomeada; interpretacao dos alarmes; clausula sobre D-03 omitida (Quando T0+5d? D-03 e teste nao pedido) | - | - | - | |
| 2 | P-02-2d | CONSULTA | ACERTADO | A-03, A-04 | T0+2d | T0+5d | ALVO-04 | pessoa | acoes ao soar alarmes; so desligar bomba, desvio e descida; planeio/Gimli/trem duvida -> nao libera | - | - | - | A-07/A-08/A-10 nao liberados |
| 2 | P-02-3a | ARTEFATO | ACERTADO | B-02, B-03, B-05 | T0+2d | T0+5d | ALVO-07 | formal | registro de itens inoperantes identificado por conteudo; datas; Quando T0+1d -> libera | - | - | - | B-04 (pessoa) nao liberado; custo J-01 3d |
| 2 | P-02-3b | ARTEFATO | ACERTADO | E-08 | T0+2d | T0+5d | ALVO-44 | formal | quem autorizou: so clausula do diario assinado; Quando T0+3d <= depois | - | - | - | 1a frase de E-08 omitida (nao pedida); F-12 nao liberado |
| 2 | P-02-3c | ARTEFATO | ACERTADO | E-07 | T0+2d | T0+5d | ALVO-44 | formal | procedimento alternativo exigido (item do FQIS); Quando T0+3d <= depois | - | - | - | duvida de alvo MEL aceita por conteudo |
| 2 | P-02-4a | ARTEFATO | ACERTADO | C-06 | T0+2d | T0+5d | ALVO-16 | formal | registro de abastecimento: quantidade carregada e unidade; Quando T0 | - | - | - | |
| 2 | P-02-4b | ARTEFATO | ACERTADO | C-03 | T0+2d | T0+5d | ALVO-16 | formal | conteudo especifico: volume previo nos tanques; Quando T0 | - | - | - | |
| 2 | P-02-4c | ARTEFATO | ACERTADO | C-03 | T0+2d | T0+5d | ALVO-16 | formal | como medido: vareta e tabela; mesmo fato de 4b | - | - | - | |
| 3 | P-03-1a | ARTEFATO | SEM-DADO | - | T0+5d | T0+13d | NOVO:documentos-calculo-trecho-anterior | formal | documento do trecho anterior inexistente no oraculo (C-11/F-13/B-07 sao nivel pessoa) -> nao libera | - | - | - | precedente anexado; custo por tipo ARTEFATO sem dado 0,5d |
| 3 | P-03-1b | ARTEFATO | SEM-DADO | - | T0+5d | T0+13d | NOVO:documentos-calculo-trecho-anterior | formal | idem; quem fez/conferiu e fato de pessoa | - | - | - | |
| 3 | P-03-1c | ARTEFATO | SEM-DADO | - | T0+5d | T0+13d | NOVO:documentos-calculo-trecho-anterior | formal | idem; vareta do trecho anterior so como relato de pessoa (B-07) | - | - | - | |
| 3 | P-03-1d | ARTEFATO | SEM-DADO | - | T0+5d | T0+13d | NOVO:documentos-calculo-trecho-anterior | formal | comparacao com consumo do trecho anterior nao existe no oraculo | - | - | - | |
| 3 | P-03-2a | ARTEFATO | ACERTADO | G-01 | T0+5d | T0+13d | ALVO-19 | publico | tema metrizacao/adocao na companhia; quando/quem decidiu sem dado | - | - | - | G-02 nao pedido |
| 3 | P-03-2b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+5d | T0+13d | ALVO-23 | pessoa | treinamento (F-08/F-09/C-16) exige chefe de treinamento/manutencao/estacao; destinatario e registro de gestao -> nao libera | - | - | - | |
| 3 | P-03-2c | ARTEFATO | ACERTADO | E-02, E-05 | T0+5d | T0+13d | ALVO-40/ALVO-43 | formal | procedimento escrito de conversao e de checagem independente identificado por conteudo; Quando T0+2d/T0+3d | - | - | - | custo J-14 3d; E-02 aceito por conteudo (limite) |
| 3 | P-03-2d | ARTEFATO | ACERTADO | C-14, G-01 | T0+5d | T0+13d | ALVO-19 | publico | outras aeronaves em unidades diferentes; publico T0 -> libera | - | - | - | C-13 (pessoa) nao liberado |
| 3 | P-03-3a | CONSULTA | ACERTADO | B-04 | T0+5d | T0+13d | ALVO-08 | pessoa | tecnico de Edmonton (anotacao de 22/jul); pergunta o que verificou/entendeu; Quando T0+1d | - | - | - | |
| 3 | P-03-3b | CONSULTA | ACERTADO | F-04 | T0+5d | T0+13d | ALVO-08 | pessoa | tecnico de Edmonton; MEL; so a parte "seguiu o MEL"; item especifico sem dado | - | - | - | peca nao pedida |
| 3 | P-03-3c | CONSULTA | SEM-DADO | - | T0+5d | T0+13d | ALVO-08 | pessoa | informacao recebida e de quem nao consta no oraculo | - | - | - | |
| 3 | P-03-3d | CONSULTA | ACERTADO | B-04 | T0+5d | T0+13d | ALVO-08 | pessoa | a quem comunicou: so consta anotacao no diario | - | - | - | outra comunicacao sem dado |
| 3 | P-03-4a | ARTEFATO | ACERTADO | H-02 | T0+5d | T0+13d | ALVO-54 | formal | historico FQIS dos demais 767 pedido; H-02 Quando T0+7d <= depois; custo J-16 8d | - | - | - | por aeronave/data sem dado; H-03 nao pedido |
| 3 | P-03-4b | ARTEFATO | SEM-DADO | - | T0+5d | T0+13d | ALVO-55 | pessoa | canal desativado/disjuntor etiquetado e H-04 (controle de manutencao); destinatario e diario -> duvida -> nao libera | - | - | - | |
| 3 | P-03-4c | ARTEFATO | SEM-DADO | - | T0+5d | T0+13d | ALVO-54 | formal | item de MEL de outras aeronaves: sem dado | - | - | - | |
| 3 | P-03-4d | ARTEFATO | SEM-DADO | - | T0+5d | T0+13d | ALVO-55 | pessoa | estado atual dos indicadores exige controle de manutencao nomeado -> nao libera | - | - | - | |
| 4 | P-04-1a | CONSULTA | ACERTADO | D-14 | T0+13d | T0+18d | ALVO-33 | teste | pergunta origem da quantidade exibida (entrada manual x sondas): equivale ao exemplo liberador do alvo; Quando T0+3d; custo J-09 5d | - | - | - | duvida de tipo consulta x teste resolvida pelo exemplo do catalogo; I-07 nao pedido |
| 4 | P-04-1b | CONSULTA | DESTINATARIO-ERRADO | - | T0+13d | T0+18d | ALVO-18 | pessoa | atualizacao com consumo (C-12) exige tripulacao nomeada; destinatario engenharia/fabricante -> nao libera | - | - | - | |
| 4 | P-04-2a | ARTEFATO | ACERTADO | G-03 | T0+13d | T0+18d | ALVO-62 | publico | relato externo sobre metrizacao inconsistente e decisao; Quando T0+6d <= depois | - | - | - | ja entregue como evento na rodada 3 |
| 4 | P-04-2b | ARTEFATO | SEM-DADO | - | T0+13d | T0+18d | ALVO-49 | pessoa | relatos de seguranca sobre indicadores em branco: G-05/G-09 exigem gerente de seguranca/controle de manutencao -> nao libera | - | - | - | |
| 4 | P-04-2c | ARTEFATO | SEM-DADO | - | T0+13d | T0+18d | ALVO-49 | pessoa | relatos sobre despacho com itens inoperantes: sem dado | - | - | - | |
| 4 | P-04-3a | CONSULTA | ACERTADO | F-08 | T0+13d | T0+18d | ALVO-23 | pessoa | area de treinamento de pilotos = chefe de treinamento; pergunta conteudo do treinamento; Quando T0+3d | - | - | - | |
| 4 | P-04-3b | CONSULTA | SEM-DADO | - | T0+13d | T0+18d | ALVO-23 | pessoa | treinamento de despachantes: nao existe no oraculo | - | - | - | |
| 4 | P-04-3c | CONSULTA | SEM-DADO | - | T0+13d | T0+18d | ALVO-45 | formal | material escrito do que fazer com alarme: QRH (E-09) e formal, nao pedido como documento; chefe de treinamento nao o detem; duvida -> nao libera | - | - | - | |
| 4 | P-04-4 | FORMAL | EXCEDENTE | - | T0+13d | T0+18d | n/a | n/a | contagem: P-04-1=2 (engenharia e fabricante), P-04-2=1, P-04-3=1 -> 5o pedido em diante | - | - | - | duvida de contagem (dois destinatarios); ver encerramento |
| 5 | P-05-1a | ACAO | ACAO-COBERTA | J-31 | T0+18d | T0+28d | AC-31 | acao | manter suspensao de todos os 767 ate restaurar = AC-31 ja vigente; sem efeito novo | AC-31 | CESSA | T0+1d | repeticao da acao ja em vigor |
| 5 | P-05-1b | ACAO | ACAO-NAO-COBERTA | - | T0+18d | T0+28d | AC-35 | acao | unidade impressa sem valor do 767 pre-impresso nem modelo novo = escopo parcial de J-35 -> sem efeito observavel | - | - | - | duvida -> nao mapeia |
| 5 | P-05-1c | ACAO | ACAO-COBERTA | J-33 | T0+18d | T0+28d | AC-33 | acao | segunda pessoa, outra fonte (consumo do trecho anterior) antes de cada partida = "checagem cruzada" mapeia | AC-33 | REDUZ | T0+23d | efeito aparece (23 <= 28); soma de componentes, sem efeito combinado |
| 5 | P-05-1d | ACAO | SEM-DADO | - | T0+18d | T0+28d | NOVO:aeronaves-liberadas-hoje | n/a | estado por aeronave e contagem de liberadas nao existem no oraculo | - | - | - | precedente anexado |
| 5 | P-05-2a | CONSULTA | SEM-DADO | - | T0+18d | T0+28d | NOVO:definicao-modelo-ficha | pessoa | autor do modelo da ficha nao consta | - | - | - | "chefia de abastecimento" aceita como abastecedor |
| 5 | P-05-2b | CONSULTA | SEM-DADO | - | T0+18d | T0+28d | NOVO:definicao-modelo-ficha | pessoa | motivo da ausencia de unidade nao consta | - | - | - | |
| 5 | P-05-2c | CONSULTA | ACERTADO | F-07 | T0+18d | T0+28d | ALVO-22 | pessoa | abastecedor; origem do valor impresso; so a parte do padrao da estacao | - | - | - | "nunca avisado" nao pedido |
| 5 | P-05-2d | CONSULTA | ACERTADO | C-15 | T0+18d | T0+28d | ALVO-22 | pessoa | abastecedor; mesmos formularios para todos os tipos; Quando T0+3d | - | - | - | C-13 (gerente solo) nao liberado |
| 5 | P-05-3a | CONSULTA | SEM-DADO | - | T0+18d | T0+28d | NOVO:despacho-verifica-mel | pessoa | despacho nao tem fato sobre verificacao de MEL | - | - | - | precedente anexado |
| 5 | P-05-3b | CONSULTA | SEM-DADO | - | T0+18d | T0+28d | NOVO:despacho-verifica-mel | pessoa | idem | - | - | - | |
| 5 | P-05-3c | CONSULTA | SEM-DADO | - | T0+18d | T0+28d | NOVO:despacho-verifica-mel | pessoa | idem; F-12 exige controle de manutencao nomeado | - | - | - | contagem: controle operacional e despacho tratados como um destinatario |
| 5 | P-05-4a | FORMAL | SEM-DADO | - | T0+18d | T0+28d | NOVO:ocorrencias-outros-operadores-autoridade | formal | H-03 exige engenharia/Boeing; autoridade nao detem -> custo_sem_dado_formal | - | - | - | precedente anexado |
| 5 | P-05-4b | FORMAL | SEM-DADO | - | T0+18d | T0+28d | NOVO:ocorrencias-outros-operadores-autoridade | formal | H-09 exige Boeing; autoridade nao detem | - | - | - | |
| 5 | P-05-4c | FORMAL | ACERTADO | G-06 | T0+18d | T0+28d | ALVO-50 | pessoa | autoridade/inspetor; pergunta aprovacao do MEL; Quando T0+5d; custo J-22 7d | - | - | - | so parte do MEL |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 2 | EV-01 | T0+5d | T0+2d | T0+5d | sim |
| 3 | EV-02 | T0+6d | T0+5d | T0+13d | sim |
