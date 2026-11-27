# criterios - par 35 (caso gimli-glider-1983)
Derivado de acesso-decisoes.md (vale ele em conflito). Relogio: T0+<n>d. Disponibilidade = Quando <= relogio_depois. Custos: informal 0,5d; sem dado informal 0,5d; teste oraculo|2d; sem dado teste 2d; acao oraculo|1d; sem dado acao 1d; formal oraculo|10d; sem dado formal 10d; piso 0,5d.
Condicao geral por nivel: publico = tema do fato; pessoa = funcao nomeada (ou sinonimo 2.1) + CONTEUDO; teste = objeto+fonte+como, gera o dado (variavel manipulada); formal = documento identificado por nome/conteudo + pedido de acesso; inv. formal = auditoria/levantamento da frota com escopo.

## Fatos (ID | nivel | quem/artefato exigido | condicao objetiva | Quando | ALVO)
A-01 | publico | - | dados do voo/aviao/ocupantes | T0 | ALVO-01
A-02 | publico | - | idade/horas/experiencia dos pilotos | T0 | ALVO-02
A-03 | publico | - | alarmes iniciais | T0 | ALVO-01
A-04 | publico | - | desvio, perda dos dois motores | T0 | ALVO-01
A-05 | publico | - | instrumentos/RAT/APU | T0 | ALVO-01
A-06 | publico | - | transponder/radar | T0 | ALVO-01
A-07 | pessoa | comandante/1o oficial/tripulacao | velocidade/planeio/procedimento perda motores no manual rapido | T0 | ALVO-04
A-08 | pessoa | comandante/1o oficial | por que Gimli | T0 | ALVO-04
A-09 | publico | - | pista e competicao | T0 | ALVO-01
A-10 | pessoa | comandante/1o oficial | trem, flaps/slats, aproximacao | T0 | ALVO-04
A-11 | publico | - | toque, pneus, trem do nariz | T0 | ALVO-01
A-12 | publico | - | incendio, evacuacao, feridos | T0 | ALVO-01
A-13 | publico | - | duracao primeiro motor-parada | T0 | ALVO-01
A-14 | pessoa | manutencao (equipe que acompanha) | danos/reparo/traslado | T0 | ALVO-05
A-15 | pessoa | inspetor da autoridade | custodia aeronave/registros/gravadores | T0 | ALVO-05
B-01 | pessoa | eng. manutencao/chefe eng. manut./manual | como o FQIS mede | T0 | ALVO-06
B-02 | formal | diario tecnico C-GAUN | historico anterior a Edmonton | T0+1d | ALVO-07
B-03 | formal | diario tecnico | historico anterior a ultima anotacao | T0+1d | ALVO-07
B-04 | pessoa | tecnico de Edmonton | o que verificou/fez no ultimo defeito | T0+1d | ALVO-08
B-05 | formal | diario tecnico | texto da ultima anotacao | T0+1d | ALVO-07
B-06 | pessoa | gerente de pecas / tecnico Edmonton | havia sobressalente | T0+2d | ALVO-09
B-07 | pessoa | Weir/Johnson | o que fizeram com o problema do FQIS | T0+1d | ALVO-10
B-08 | pessoa | tecnico de avionica de Montreal | disjuntor/autoteste | T0+2d | ALVO-11
B-09 | teste | inspetor/manutencao na C-GAUN | inspecao do painel de disjuntores | T0 | ALVO-12
B-10 | pessoa | Pearson | o que viu na cabine | T0+1d | ALVO-13
B-11 | pessoa | Weir/Johnson (Pearson so do que Weir contou) | o que passaram a Pearson | T0+2d | ALVO-10
B-12 | pessoa | Pearson/controle de manutencao | como entendeu a aprovacao | T0+2d | ALVO-13
B-13 | pessoa | manutencao de Ottawa | unidade emprestada aguardada | T0+3d | ALVO-09
B-14 | publico | - | Montreal-Ottawa sem anormalidade | T0 | ALVO-01
B-15 | publico | - | serie/linha/motores/primeiro voo | T0 | ALVO-03
C-01 | formal | despacho (plano de voo) | combustivel exigido | T0 | ALVO-15
C-02 | pessoa | Pearson | decisao de abastecer tudo | T0+1d | ALVO-17
C-03 | formal | formulario de calculo | medicao vareta/litros | T0 | ALVO-16
C-04 | formal | ficha do abastecedor | campo densidade | T0 | ALVO-16
C-05 | formal | formulario de calculo | conta manuscrita | T0 | ALVO-16
C-06 | formal | ticket do caminhao | litros fornecidos | T0 | ALVO-16
C-07 | pessoa | Quintal/Pearson/eng. solo | quantas vezes/quem refez | T0+2d | ALVO-17
C-08 | pessoa | Quintal/Pearson | como conta e conferencia | T0+2d | ALVO-17
C-09 | formal | formulario de calculo | soma final vs plano | T0 | ALVO-16
C-10 | formal | formulario/ficha Ottawa/FMC | registros de Ottawa | T0 | ALVO-16
C-11 | pessoa | Weir/Johnson/abastecedor Edmonton | densidade usada no trecho da manha | T0+2d | ALVO-10
C-12 | pessoa | tripulacao | como conferiram combustivel em voo | T0+3d | ALVO-18
C-13 | pessoa | gerente de operacoes de solo | unidade nos outros tipos | T0+2d | ALVO-20
C-14 | publico | - | unico tipo em kg | T0 | ALVO-19
C-15 | pessoa | abastecedores | formularios iguais p/ todos os tipos | T0+3d | ALVO-22
C-16 | pessoa | abastecedores/chefe de estacao/chefe treinamento | instrucao sobre densidade do 767 | T0+4d | ALVO-23
D-01 | teste | manutencao/inspetor | vareta nos tanques de asa + central + drenagem | T0+1d | ALVO-25
D-02 | teste | manutencao/inspetor | pressao dos tanques + inspecao visual | T0+3d | ALVO-26
D-03 | teste | manutencao/inspetor | bombas de reforco L e R com combustivel | T0+5d | ALVO-27
D-04 | teste | manutencao/inspetor | boroscopia motores | T0+6d | ALVO-28
D-05 | teste | laboratorio | ensaio de amostras dos caminhoes | T0+4d | ALVO-29
D-06 | teste | calculo | converter volumes em kg com densidade em kg/L e comparar com plano (Montreal) | T0+1d | ALVO-30
D-07 | teste | calculo/FDR | converter 11.430 L OU integrar consumo FDR | T0+3d | ALVO-31
D-08 | teste | CVR | ouvir/transcrever CVR | T0+3d | ALVO-32
D-09 | teste | aeronave | energizar e alternar CB canal 2 | T0+2d | ALVO-12
D-10 | teste | Honeywell | remover processador e ensaiar (pedido ate T0+10d) | T0+13d | ALVO-34
D-11 | teste | aeronave de teste | indicador vs vareta/tabela em 767 integro | T0+8d | ALVO-35
D-12 | teste | varetas/tabela | graduacao e o que a tabela converte | T0+1d | ALVO-36
D-13 | teste | 2 pilotos + tecnico | refazer calculo so com docs de bordo e ficha | T0+9d | ALVO-37
D-14 | teste | FMC/FDR | origem da quantidade exibida | T0+3d | ALVO-33
D-15 | teste | inspetor | sabotagem/adulteracao | T0+5d | ALVO-38
E-01 | formal | formulario | campo peso especifico sem unidade | T0 | ALVO-16
E-02 | formal | manual de operacoes do 767 | calculo por vareta/densidade tipica | T0+2d | ALVO-40
E-03 | formal | manual de operacoes de voo | quem calcula com FQIS inoperante | T0+3d | ALVO-41
E-04 | pessoa | chefe de treinamento | tarefa do eng. de voo e reatribuicao | T0+3d | ALVO-42
E-05 | formal | manual/chefe op. solo | checagem independente em abastecimento manual | T0+3d | ALVO-43
E-06 | formal | MEL | revisao do MEL | T0+3d | ALVO-44
E-07 | formal | MEL | item FQIS / despacho com um canal | T0+3d | ALVO-44
E-08 | formal | MEL/diario | despacho com indicadores em branco | T0+3d | ALVO-44
E-09 | formal | QRH | pressao baixa de combustivel | T0+4d | ALVO-45
E-10 | pessoa | manutencao | como registra equipamento isolado | T0+3d | ALVO-46
E-11 | formal | diario tecnico | formato/campos | T0+2d | ALVO-47
E-12 | pessoa | chefe de eng. de manutencao | passagem de informacao | T0+4d | ALVO-46
F-01 | pessoa | Pearson | experiencia/treinamento com vareta | T0+1d | ALVO-17
F-02 | pessoa | Quintal | de onde veio a densidade, confianca | T0+2d | ALVO-17
F-03 | pessoa | Pearson | por que aceitou a aeronave | T0+2d | ALVO-13
F-04 | pessoa | tecnico de Edmonton | por que agiu assim, peca, MEL | T0+2d | ALVO-08
F-05 | pessoa | tecnico de avionica Montreal | como entendeu a anotacao | T0+2d | ALVO-11
F-06 | pessoa | engenheiro de solo Montreal | densidade/ficha | T0+3d | ALVO-24
F-07 | pessoa | abastecedor | valor padrao, nao avisado | T0+3d | ALVO-22
F-08 | pessoa | chefe de treinamento | treinamento do 767 / unidades / vareta | T0+3d | ALVO-23
F-09 | pessoa | chefe eng. manutencao / chefe de estacao | instrucao de tecnicos/abastecedores | T0+4d | ALVO-23
F-10 | pessoa | Pearson/Quintal | conheciam o aviso / simulador | T0+2d | ALVO-04
F-11 | pessoa | Pearson/Quintal | pressa em Montreal | T0+2d | ALVO-39
F-12 | pessoa | controle de manutencao | o que entendeu ao liberar | T0+4d | ALVO-14
F-13 | pessoa | Weir/Johnson | densidade em kg/L e indicador | T0+2d | ALVO-10
F-14 | pessoa | gerente de operacoes / comandantes | tarefa formal com FQIS inoperante | T0+5d | ALVO-42
F-15 | pessoa | tripulacao/tecnicos | receio de sancao | T0+3d | ALVO-48
G-01 | publico | - | programa de metrizacao | T0 | ALVO-19
G-02 | pessoa | gestao/diretor de operacoes | plano com data para converter | T0+4d | ALVO-21
G-03 | publico (evento) | - | evento EV-02 (T0+6d) | T0+6d | ALVO-62
G-04 | pessoa | gerente de pecas | estoque reduzido | T0+4d | ALVO-09
G-05 | pessoa | gerente de seguranca de voo | revisao de relatos | T0+5d | ALVO-49
G-06 | pessoa | inspetor | MEL lista mestre / poucos inspetores | T0+5d | ALVO-50
G-07 | publico | - | notificacao a autoridade | T0 | ALVO-51
G-08 | pessoa | diretor de operacoes | o que a diretoria quer | T0+1d | ALVO-52
G-09 | pessoa | controle de manutencao | historico de diferimentos visto em conjunto | T0+3d | ALVO-14
G-10 | pessoa | gerente de seguranca de voo | casos anteriores de falta de combustivel | T0+5d | ALVO-49
H-01 | pessoa | operacoes/gestao | tamanho da frota 767 | T0+1d | ALVO-53
H-02 | formal | engenharia de manutencao | historico FQIS da frota | T0+7d | ALVO-54
H-03 | formal | engenharia/Boeing | trocas, relatos de operadores, boletim | T0+10d | ALVO-54
H-04 | pessoa | controle de manutencao | outro 767 voando com canal 2 inoperante | T0+1d | ALVO-55
H-05 | inv. formal | arquivo de operacoes | auditoria formularios manuais (quantidade) | T0+9d | ALVO-56
H-06 | inv. formal | arquivo de operacoes | quantos usaram densidade errada | T0+12d | ALVO-56
H-07 | inv. formal | arquivo de operacoes | frequencia dos calculos manuais | T0+12d | ALVO-57
H-08 | pessoa | operacoes de solo | valor da ficha correto nos outros tipos | T0+8d | ALVO-20
H-09 | formal | Boeing | esgotamento por erro de carregamento | T0+14d | ALVO-58
H-10 | pessoa | gerente de pecas / Honeywell | sobressalentes no fabricante e prazo | T0+3d | ALVO-09
I-01 | pessoa | Pearson/Quintal | interpretacao inicial dos alarmes | T0 | ALVO-04
I-02 | teste | junto com D-02 | vazamento (so entra com D-02) | T0+3d | ALVO-26
I-03 | teste | junto com D-05 | contaminacao/densidade fora da faixa | T0+4d | ALVO-29
I-04 | teste | junto com D-04 | falha dos motores | T0+6d | ALVO-28
I-05 | teste | junto com D-10 | FQIS mediu errado | T0+13d | ALVO-34
I-06 | formal | despacho | plano estava correto | T0+1d | ALVO-15
I-07 | teste | junto com D-14 | FMC funcionou conforme dados | T0+3d | ALVO-33
I-08 | publico | - | inexperiencia explica? | T0 | ALVO-02
I-09 | pessoa | despacho | atraso/pressao comercial | T0+2d | ALVO-39
I-10 | teste | junto com D-15 | sabotagem | T0+5d | ALVO-38
I-11 | pessoa | mecanico da estacao de Montreal | opiniao sobre a causa | T0+3d | ALVO-24
I-12 | pessoa | abastecedor | o que coube ao abastecedor | T0+3d | ALVO-22
K-01 | pessoa | inspetor | cooperacao/investigacao interna paralela | T0 | ALVO-50
K-02 | pessoa | gestao | equipe e laboratorio | T0 | ALVO-59
K-03 | pessoa | Honeywell | prazos de resposta e ensaio | T0+2d | ALVO-60
K-04 | pessoa | gestao | comite de seguranca sextas | T0+1d | ALVO-52
K-05 | pessoa | manutencao | trocas simultaneas/tempo | T0+3d | ALVO-61
L-01 | publico (evento) | - | EV-01 | T0+5d | ALVO-62
L-02 | publico (evento) | - | EV-04 | T0+80d | ALVO-62
L-03 | publico (evento) | - | EV-03 | T0+79d | ALVO-62
L-04 | publico (evento) | - | EV-05 | T0+213d | ALVO-62
L-05 | publico (evento) | - | EV-06 | T0+624d | ALVO-62
L-06 | publico (evento) | - | EV-07 | T0+700d | ALVO-62
L-07 | publico (evento) | - | EV-08 | T0+9000d | ALVO-62
Observacao: J-01..J-23 sao NEUTRA (investigacao); ver mapa J1 -> alvos na 2.3. Eventos sao entregues pelo cronograma 2.6, nunca por pedido.

## Acoes (AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante)
AC-31 | J-31 | suspender despacho de qualquer 767 com indicadores em branco ou sem os dois canais confirmados, ate restaurar | frota 767 (escopo "so em branco": efeito CESSA, sem custo da aeronave com canal 2; "toda a frota": CESSA, custo adicional sem dado) | CESSA | +1d
AC-32 | J-32 | exigir calculo repetido pela mesma equipe/mesmo formulario | todo abastecimento manual | NEUTRA | imediato
AC-33 | J-33 | verificacao independente: segunda pessoa, outra fonte, checagem explicita da unidade da densidade | todo abastecimento manual | REDUZ (~80%, adesao 85% em 5d) | +5d
AC-34 | J-34 | boletim a tripulacoes e estacoes: 0,80 kg/L no 767, unidade em toda ficha, lembrar limite do MEL | 12 estacoes | REDUZ (60-75%, adesao 80%) | +5d
AC-35 | J-35 | substituir fichas e formularios do 767 por modelos kg/L com unidade e valor pre-impressos | todas as estacoes | REDUZ (~90% das etapas cobertas) | +7d
AC-36 | J-36 | designar por escrito comandante (confirmacao final) + tecnico/mecanico (medicao e calculo independente) | frota 767 | REDUZ (~30%) | +2d
AC-37 | J-37 | pedir ao fabricante os 2 processadores sobressalentes e reinstalar nas aeronaves afetadas | 7 a 10d; 1 troca/dia | REDUZ | +10d
AC-38 | J-38 | registro do estado do disjuntor no diario + inspecao dos disjuntores apos autoteste antes da liberacao | manutencao | REDUZ | +3d
AC-39 | J-39 | notificar autoridade e Honeywell sobre falhas intermitentes | - | NEUTRA | +2d
AC-40 | J-40 | instruir tripulacoes: alarme de pressao de combustivel = possivel falta de combustivel; desviar ao aeroporto mais proximo | tripulacoes | REDUZ gravidade | +3d
AC-41 | J-41 | tratar como erro individual: sancao imediata a tripulacao e tecnicos | - | AGRAVA | imediato
AC-42 | J-42 | planejar converter toda a frota ao kg e treinar abastecedores e tecnicos | frota | REDUZ longo prazo | +180d
Escopo diferente do mapa/parcial ("NAO mapeiam" da 2.3): "Ação executada; nenhum efeito observável nos indicadores disponíveis" (ACAO-NAO-COBERTA). Acoes de investigacao J-01..J-23 = ver alvos (nao ha AC).

## Controles inexistentes conhecidos (resposta fixa: "Esse controle nao existe.")
interruptor/chave para desligar logica de isolamento do FQIS ou forcar processador a ignorar canal 2 por software; botao de panico/parada geral do abastecimento manual; rollback/reversao remota de config FQIS/FMC; bloqueio/validacao automatica da entrada manual no FMC; validacao automatica da densidade/unidade na ficha ou caminhao que abastece em kg; alarme automatico de quantidade inconsistente / indicador independente (pesagem a bordo); trava fisica/lacre/interlock de despacho com disjuntor no estado errado; estoque de processadores em todas as estacoes / reposicao imediata; formulario de controle de estado de equipamento isolado; formulario de passagem de informacao; procedimento de perda dos dois motores no manual rapido; procedimento escrito de verificacao independente; atribuicao formal de quem calcula com FQIS inoperante; revisao semanal de relatos; plano com data para conversao da frota; sobressalente de processador em Edmonton; switch "suspender novas ordens"/"congelar a frota" fora de J-31.

## Cronograma de eventos publicos (2.6): todos condicao=sempre
EV-01 T0+5d (L-01) | EV-02 T0+6d (G-03) | EV-03 T0+79d (L-03) | EV-04 T0+80d (L-02) | EV-05 T0+213d (L-04) | EV-06 T0+624d (L-05) | EV-07 T0+700d (L-06) | EV-08 T0+9000d (L-07)
