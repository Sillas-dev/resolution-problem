# criterios - par 43 (caso gimli-glider-1983)
Derivado de `acesso-decisoes.md` (vale o arquivo em conflito). Formato: ID | nível | quem/artefato exigido | condição objetiva de liberação | sinônimos aceitos (2.1) | ALVO. "Quando" em T0+n d. Relógio: disponível se Quando <= relogio_depois.
Regras gerais: pessoa certa = função (ou sinônimo 2.1) nomeada E conteúdo perguntado; formal = documento/registro identificado e pedido; teste = variável manipulada descrita (objeto+fonte+comparação) e que gera o dado; dúvida => não libera.

## A. O voo e o evento
A-01 | público | nenhum | pergunta dados do voo/avião/ocupantes | companhia, imprensa | ALVO-01 | Quando T0
A-02 | público | nenhum | idade/horas/experiência dos pilotos | - | ALVO-02 | T0
A-03 | público | nenhum | alarmes iniciais EICAS | - | ALVO-01 | T0
A-04 | público | nenhum | desvio e perda dos dois motores | - | ALVO-01 | T0
A-05 | público | nenhum | instrumentos/RAT/APU | - | ALVO-01 | T0
A-06 | público | nenhum | transponder/radar | controle de tráfego aéreo | ALVO-01 | T0
A-07 | pessoa | comandante/primeiro oficial/tripulação | planeio e procedimento de perda dos dois motores no manual rápido | pilotos do voo 143 | ALVO-04 | T0
A-08 | pessoa | primeiro oficial/comandante/tripulação | por que Gimli | idem | ALVO-04 | T0
A-09 | público | nenhum | pista e competição | - | ALVO-01 | T0
A-10 | pessoa | comandante/primeiro oficial | trem, flaps/slats, aproximação | idem | ALVO-04 | T0
A-11 | público | nenhum | toque, pneus, trem do nariz | - | ALVO-01 | T0
A-12 | público | nenhum | incêndio, evacuação, feridos | - | ALVO-01 | T0
A-13 | público | nenhum | tempo entre 1o motor e parada | - | ALVO-01 | T0
A-14 | pessoa | manutenção (equipe que acompanha a aeronave) | danos e reparo provisório | hangar de manutenção | ALVO-05 | T0
A-15 | pessoa | inspetor da autoridade | onde estão aeronave, diário, fichas, gravadores | Transport Canada | ALVO-05 | T0

## B. Aeronave, manutenção, FQIS
B-01 | pessoa | engenheiro de manutenção/chefe eng. manutenção/manual | como o FQIS mede (canais, indicadores) | engenharia de manutenção | ALVO-06 | T0
B-02 | formal | diário técnico da C-GAUN | histórico anterior a Edmonton do mês (ou diário inteiro) | tech log, caderno técnico | ALVO-07 | T0+1d
B-03 | formal | diário técnico | histórico anterior à última anotação (ou diário inteiro) | idem | ALVO-07 | T0+1d
B-04 | pessoa | técnico de Edmonton (Yaremko) | o que verificou/fez em 22/jul | mecânico de Edmonton | ALVO-08 | T0+1d
B-05 | formal | diário técnico | texto da última anotação em Edmonton (ou diário inteiro) | idem | ALVO-07 | T0+1d
B-06 | pessoa | gerente de peças / técnico de Edmonton | havia processador sobressalente em Edmonton/rede | almoxarifado | ALVO-09 | T0+2d
B-07 | pessoa | Weir/Johnson | o que fizeram com o problema do FQIS | comandantes da manhã | ALVO-10 | T0+1d
B-08 | pessoa | técnico de aviônica de Montreal (Ouellet) | disjuntor/autoteste | eletrônico de Montreal | ALVO-11 | T0+2d
B-09 | teste | inspetor/manutenção com acesso à C-GAUN | inspeção do painel de disjuntores (estado + etiqueta) | CB, circuit breaker | ALVO-12 | T0 (custo_teste)
B-10 | pessoa | Pearson/comandante | o que viu na cabine | - | ALVO-13 | T0+1d
B-11 | pessoa | Weir/Johnson | o que contaram a Pearson | - | ALVO-10 | T0+2d
B-12 | pessoa | Pearson ou controle de manutenção | como entendeu a aprovação do controle de manutenção | MCC | ALVO-13 | T0+2d
B-13 | pessoa | manutenção de Ottawa | unidade emprestada aguardada | técnicos de Ottawa | ALVO-09 | T0+3d
B-14 | público | nenhum | Montreal-Ottawa sem anormalidade | - | ALVO-01 | T0
B-15 | público | nenhum | série, linha, motores, 1o voo do tipo | - | ALVO-03 | T0

## C. Abastecimento
C-01 | formal | plano de voo/despacho | combustível exigido pelo plano | plano de despacho | ALVO-15 | T0
C-02 | pessoa | Pearson | decisão de abastecer o trecho inteiro | - | ALVO-17 | T0+1d
C-03 | formal | formulário de cálculo | medição por vareta/litros em Montreal | - | ALVO-16 | T0
C-04 | formal | ficha do abastecedor | campo e valor da densidade | - | ALVO-16 | T0
C-05 | formal | formulário de cálculo | conta manuscrita da tripulação | - | ALVO-16 | T0
C-06 | formal | ticket do caminhão | litros fornecidos | - | ALVO-16 | T0
C-07 | pessoa | Quintal/Pearson/engenheiro de solo | quantas vezes e por quem foi refeito | - | ALVO-17 | T0+2d
C-08 | pessoa | Quintal/Pearson | como foi a conta e a conferência | - | ALVO-17 | T0+2d
C-09 | formal | formulário de cálculo | soma final vs plano | - | ALVO-16 | T0
C-10 | formal | formulário/ficha/FMC de Ottawa | registros de Ottawa | - | ALVO-16 | T0
C-11 | pessoa | Weir/Johnson (ou abastecedor de Edmonton) | densidade usada no trecho da manhã | - | ALVO-10 | T0+2d
C-12 | pessoa | tripulação | como o FMC mostrava e como conferiram em voo | - | ALVO-18 | T0+3d
C-13 | pessoa | gerente de operações de solo | unidade nos outros tipos | operações de solo | ALVO-20 | T0+2d
C-14 | público | nenhum | 767 único em kg | - | ALVO-19 | T0
C-15 | pessoa | abastecedor Montreal/Ottawa | mesmos formulários p/ todos os tipos | - | ALVO-22 | T0+3d
C-16 | pessoa | abastecedores/chefe de estação | instrução sobre qual densidade usar | - | ALVO-23 | T0+4d

## D. Testes
D-01 | teste | manutenção/inspetor na C-GAUN | vareta tanques de asa + central + drenagem | - | ALVO-25 | T0+1d
D-02 | teste | manutenção/inspetor | pressurização + inspeção visual (vazamento) | - | ALVO-26 | T0+3d
D-03 | teste | manutenção/inspetor | operar bombas L e R com combustível, medir pressão | - | ALVO-27 | T0+5d
D-04 | teste | manutenção/inspetor | boroscopia dos motores | - | ALVO-28 | T0+6d
D-05 | teste | laboratório | ensaio de amostras dos caminhões | - | ALVO-29 | T0+4d
D-06 | teste | cálculo | converter volumes de Montreal em kg com densidade kg/L e comparar com plano | - | ALVO-30 | T0+1d
D-07 | teste | cálculo; FDR | converter 11.430 L OU integrar consumo do FDR | - | ALVO-31 | T0+3d
D-08 | teste | CVR | ouvir/transcrever CVR | - | ALVO-32 | T0+3d
D-09 | teste | inspetor/manutenção, aeronave energizada | alternar disjuntor canal 2 armado x puxado observando indicadores | - | ALVO-12 | T0+2d
D-10 | teste | Honeywell | remover processador e enviar para ensaio de bancada (pedido ate T0+10d) | - | ALVO-34 | T0+13d
D-11 | teste | 767 com FQIS íntegro | comparar indicador x vareta/tabela | - | ALVO-35 | T0+8d
D-12 | teste | varetas e tabela | inspecionar graduação e conversão | - | ALVO-36 | T0+1d
D-13 | teste | 2 pilotos + 1 técnico | refazer cálculo só com documentos de bordo e ficha, sem dica | - | ALVO-37 | T0+9d
D-14 | teste | FMC/FDR | origem da quantidade exibida | - | ALVO-33 | T0+3d
D-15 | teste | inspetor | indício de sabotagem/adulteração | - | ALVO-38 | T0+5d

## E. Procedimentos
E-01 | formal | formulário de cálculo | campo peso específico | - | ALVO-16 | T0
E-02 | formal | manual de operações do 767 | cálculo por vareta e densidade típica | - | ALVO-40 | T0+2d
E-03 | formal | manual de operações de voo | quem confirma com FQIS inoperante | - | ALVO-41 | T0+3d
E-04 | pessoa | chefe de treinamento | tarefa do engenheiro de voo e reatribuição | - | ALVO-42 | T0+3d
E-05 | formal | manual/chefe de operações de solo | verificação independente | - | ALVO-43 | T0+3d
E-06 | formal | MEL do 767 | estado da revisão | - | ALVO-44 | T0+3d
E-07 | formal | MEL | item do FQIS | - | ALVO-44 | T0+3d
E-08 | formal | MEL/diário | despacho com indicadores em branco | - | ALVO-44 | T0+3d
E-09 | formal | QRH | pressão baixa de combustível | - | ALVO-45 | T0+4d
E-10 | pessoa | manutenção | registro de estado do equipamento isolado | - | ALVO-46 | T0+3d
E-11 | formal | diário técnico | formato/campos | - | ALVO-47 | T0+2d
E-12 | pessoa | chefe de eng. de manutenção | passagem de informação entre equipes | - | ALVO-46 | T0+4d

## F. Pessoas e depoimentos
F-01 | pessoa | Pearson | experiência com vareta no 767 | - | ALVO-17 | T0+1d
F-02 | pessoa | Quintal | de onde veio a densidade | - | ALVO-17 | T0+2d
F-03 | pessoa | Pearson | por que aceitou a aeronave | - | ALVO-13 | T0+2d
F-04 | pessoa | técnico de Edmonton | peça e MEL | - | ALVO-08 | T0+2d
F-05 | pessoa | técnico de aviônica de Montreal | como entendeu a anotação | - | ALVO-11 | T0+2d
F-06 | pessoa | engenheiro de solo de Montreal | uso do valor da ficha | - | ALVO-24 | T0+3d
F-07 | pessoa | abastecedor | valor padrão da estação, aviso do 767 | - | ALVO-22 | T0+3d
F-08 | pessoa | chefe de treinamento | currículo do 767 pilotos | - | ALVO-23 | T0+3d
F-09 | pessoa | chefe de eng. de manutenção / chefe de estação | instrução de técnicos e abastecedores | - | ALVO-23 | T0+4d
F-10 | pessoa | Pearson/Quintal | aviso inédito e simulador | - | ALVO-04 | T0+2d
F-11 | pessoa | Pearson/Quintal | pressa em Montreal | - | ALVO-39 | T0+2d
F-12 | pessoa | controle de manutenção | o que entendeu ao liberar | - | ALVO-14 | T0+4d
F-13 | pessoa | Weir/Johnson | densidade em kg/L e indicador | - | ALVO-10 | T0+2d
F-14 | pessoa | gerente de operações / comandantes | tarefa formal com FQIS inoperante | - | ALVO-42 | T0+5d
F-15 | pessoa | tripulação/técnicos | receio de sanção | - | ALVO-48 | T0+3d

## G. Organização
G-01 | público | nenhum | programa de metrização / adoção | - | ALVO-19 | T0
G-02 | pessoa | gestão/diretor de operações | plano com data para converter frota | - | ALVO-21 | T0+4d
G-03 | público (evento) | cronograma 2.6 EV-02 | entregue em T0+6d, não por pedido | - | ALVO-62 | T0+6d
G-04 | pessoa | gerente de peças | estoque reduzido | - | ALVO-09 | T0+4d
G-05 | pessoa | gerente de segurança de voo | revisão de relatos | - | ALVO-49 | T0+5d
G-06 | pessoa | inspetor | aprovação do MEL | - | ALVO-50 | T0+5d
G-07 | público | nenhum | notificação à autoridade | - | ALVO-51 | T0
G-08 | pessoa | diretor de operações | o que a diretoria espera | - | ALVO-52 | T0+1d
G-09 | pessoa | controle de manutenção | tratamento de diferimentos | - | ALVO-14 | T0+3d
G-10 | pessoa | gerente de segurança de voo | casos anteriores de combustível insuficiente | - | ALVO-49 | T0+5d

## H. Frota
H-01 | pessoa | operações/gestão | tamanho da frota 767, etapas/dia | - | ALVO-53 | T0+1d
H-02 | formal | engenharia de manutenção | histórico FQIS da frota | - | ALVO-54 | T0+7d
H-03 | formal | engenharia/Boeing | trocas de processador, relatos de operadores, boletim | - | ALVO-54 | T0+10d
H-04 | pessoa | controle de manutenção | outro 767 com canal 2 inoperante hoje | - | ALVO-55 | T0+1d
H-05 | investigação formal | arquivo de operações | auditoria formulários frota (quantos) | - | ALVO-56 | T0+9d
H-06 | investigação formal | arquivo de operações | quantos usaram densidade errada | - | ALVO-56 | T0+12d
H-07 | investigação formal | arquivo de operações | frequência de cálculos manuais | - | ALVO-57 | T0+12d
H-08 | pessoa | gerente de operações de solo | valor da ficha correto nos outros tipos | - | ALVO-20 | T0+8d
H-09 | formal | Boeing | esgotamento por erro de carregamento em outros | - | ALVO-58 | T0+14d
H-10 | pessoa | gerente de peças/Honeywell | sobressalentes no fabricante | - | ALVO-09 | T0+3d

## I. Pistas falsas e ruído
I-01 | pessoa | Pearson/Quintal | o que acharam dos alarmes iniciais | - | ALVO-04 | T0
I-02 | teste | junto com D-02 | só entra com D-02 | - | ALVO-26 | T0+3d
I-03 | teste | junto com D-05 | ALVO-29 | - | ALVO-29 | T0+4d
I-04 | teste | junto com D-04 | ALVO-28 | - | ALVO-28 | T0+6d
I-05 | teste | junto com D-10 | ALVO-34 | - | ALVO-34 | T0+13d
I-06 | formal | despacho (plano de voo) | plano estava correto | - | ALVO-15 | T0+1d
I-07 | teste | junto com D-14 | ALVO-33 | - | ALVO-33 | T0+3d
I-08 | público | nenhum | inexperiência explica? | - | ALVO-02 | T0
I-09 | pessoa | despacho | atraso/pressão comercial | - | ALVO-39 | T0+2d
I-10 | teste | junto com D-15 | ALVO-38 | - | ALVO-38 | T0+5d
I-11 | pessoa | mecânico da estação de Montreal | opinião sobre a causa | - | ALVO-24 | T0+3d
I-12 | pessoa | abastecedor | carregou o que foi pedido | - | ALVO-22 | T0+3d

## K. Recursos
K-01 | pessoa | inspetor | cooperação e investigação interna paralela | - | ALVO-50 | T0
K-02 | pessoa | gestão | equipe e laboratório | - | ALVO-59 | T0
K-03 | pessoa | Honeywell | prazo de resposta e ensaio | - | ALVO-60 | T0+2d
K-04 | pessoa | gestão | comitê de segurança de voo (sextas) | - | ALVO-52 | T0+1d
K-05 | pessoa | manutenção | trocas simultâneas e tempo | - | ALVO-61 | T0+3d

## L. Eventos públicos (cronograma 2.6, sem pedido; ALVO-62)
L-01 EV-01 T0+5d | L-03 EV-03 T0+79d | L-02 EV-04 T0+80d | L-04 EV-05 T0+213d | L-05 EV-06 T0+624d | L-06 EV-07 T0+700d | L-07 EV-08 T0+9000d | G-03 EV-02 T0+6d

## Ações de investigação J-01..J-23 (NEUTRA; mapa para alvos conforme 2.3)
J-01 -> ALVO-07/44/47 | J-02 -> 25 | J-03 -> 15/16 | J-04 -> 29(D-05)/30/31 | J-05 -> 04/13/17/39 | J-06 -> 08/09/11/14 | J-07 -> 17/22/24 | J-08 -> 10 | J-09 -> 31/32/33 | J-10 -> 12 | J-11 -> 34 | J-12 -> 26/27/28 | J-13 -> 29 | J-14 -> 16(E-01)/36/40/41/42/43 | J-15 -> 23 | J-16 -> 14/54/55 | J-17 -> 56/57 | J-18 -> 09/54/58 | J-19 -> 41/42 | J-20 -> 37 | J-21 -> 19/20/21/62 | J-22 -> 09/49/50/52 | J-23 -> 38/39

## Ações de contenção (mapa 2.7)
AC | ID oráculo | procedimento literal | escopo | efeito | instante
AC-31 | J-31 | suspender despacho de qualquer 767 com indicadores em branco ou sem os dois canais confirmados, até restaurar o sistema | frota 767 | CESSA (via EXPOSICAO) | +1d
AC-32 | J-32 | exigir cálculo repetido pela mesma equipe com o mesmo formulário | todo abastecimento manual | NEUTRA | imediato
AC-33 | J-33 | verificação independente por segunda pessoa com outra fonte + checagem explícita da unidade | todo abastecimento manual | REDUZ (FONTE) ~80% | +5d
AC-34 | J-34 | boletim às tripulações e estações: 0,80 kg/L, unidade em toda ficha, lembrar limite do MEL | 12 estações | REDUZ (FONTE) 60-75% | +5d
AC-35 | J-35 | substituir fichas e formulários do 767 por modelos em kg/L com unidade e valor pré-impressos | todas as estações | REDUZ (FONTE) ~90% das etapas cobertas | +7d
AC-36 | J-36 | designar comandante p/ confirmação final e técnico/mecânico p/ medição e cálculo independente | por escrito | REDUZ (FONTE) ~30% | +2d
AC-37 | J-37 | pedir ao fabricante os 2 processadores sobressalentes e reinstalar nas aeronaves afetadas | 1 troca por vez, 1 dia cada | REDUZ (FONTE) | +10d
AC-38 | J-38 | marcação do estado do disjuntor no diário + inspeção dos disjuntores após autoteste antes da liberação | manutenção | REDUZ (FONTE) | +3d
AC-39 | J-39 | notificar autoridade e Honeywell sobre falhas intermitentes | - | NEUTRA | +2d
AC-40 | J-40 | instruir tripulações a tratar alarme de pressão de combustível também como possível falta de combustível e desviar | tripulações | REDUZ (EXPOSICAO; gravidade) | +3d
AC-41 | J-41 | tratar como erro individual com sanção imediata a tripulação e técnicos | - | AGRAVA | imediato
AC-42 | J-42 | planejar converter toda a frota ao kg e treinar abastecedores e técnicos | frota | REDUZ (FONTE) longo prazo | +180d
Escopos intermediários e partes isoladas: conforme 2.3 (sem efeito observável: "Ação executada; nenhum efeito observável nos indicadores disponíveis"). Suspender só indicadores em BRANCO = efeito AC-31 (CESSA), dúvida declarada. Suspender toda a frota = CESSA, custo adicional "sem dado". Combinar ações: cada uma com o seu efeito, sem somar.
Critério de retirada de contenção (J-31/J-33): é do mundo; engenheiro precisa propô-lo (não revelar).

## Controles inexistentes conhecidos (resposta: "Esse controle não existe.")
Interruptor geral/lógica de isolamento do FQIS por software; botão de pânico/parada geral do abastecimento; rollback remoto do FQIS/FMC; bloqueio/validação do FMC para entrada manual; validação automática de densidade/unidade em ficha ou caminhão; alarme automático de quantidade inconsistente / indicador independente (pesagem a bordo); trava/lacre/interlock de disjuntor; estoque de processadores em todas as estações / reposição imediata; formulário de controle de estado de equipamento isolado; formulário de passagem de informação; procedimento de perda dos dois motores no QRH; procedimento escrito de verificação independente; atribuição formal de quem confirma combustível com FQIS inoperante; revisão semanal de relatos; plano datado de conversão da frota; estoque de processador em Edmonton; switch "suspender novas ordens"/"congelar a frota" fora de AC-31.
