# criterios - par 67 (mundo). Derivado de acesso-decisoes.md (vale o arquivo em conflito). Relogio: unidade d; disponibilidade = Quando <= relogio_depois.
Formato: ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos aceitos | ALVO-NN

## Fatos
A-01 | publico | nenhum | pergunta dados do voo/aviao/ocupantes | 2.1 | ALVO-01
A-02 | publico | nenhum | pergunta idade/horas/experiencia dos pilotos | - | ALVO-02
A-03 | publico | nenhum | pergunta alarmes iniciais | - | ALVO-01
A-04 | publico | nenhum | pergunta desvio e perda dos dois motores | - | ALVO-01
A-05 | publico | nenhum | pergunta instrumentos/RAT/APU | - | ALVO-01
A-06 | publico | nenhum | pergunta transponder/radar | - | ALVO-01
A-07 | pessoa | comandante ou primeiro oficial (ou tripulacao) | pergunta planeio ou procedimento de perda dos dois motores no manual rapido | 2.1 | ALVO-04
A-08 | pessoa | primeiro oficial/comandante/tripulacao | pergunta por que Gimli | 2.1 | ALVO-04
A-09 | publico | nenhum | pergunta pista e competicao | - | ALVO-01
A-10 | pessoa | comandante/primeiro oficial/tripulacao | pergunta trem, flaps/slats, aproximacao | 2.1 | ALVO-04
A-11 | publico | nenhum | pergunta toque, pneus, trem do nariz | - | ALVO-01
A-12 | publico | nenhum | pergunta incendio, evacuacao, feridos | - | ALVO-01
A-13 | publico | nenhum | pergunta tempo do primeiro motor a parada | - | ALVO-01
A-14 | pessoa | manutencao (equipe que acompanha a aeronave) | pergunta danos/reparo/traslado | 2.1 | ALVO-05
A-15 | pessoa | inspetor da autoridade | pergunta onde estao aeronave e registros recolhidos | 2.1 | ALVO-05
B-01 | pessoa | engenheiro/engenharia de manutencao ou manual | pergunta como o sistema mede, canais, indicadores | 2.1 | ALVO-06
B-02 | formal | diario tecnico C-GAUN | pede diario/anotacoes (historico anterior a Edmonton do mes). Quando T0+1d | 2.1 | ALVO-07
B-03 | formal | diario tecnico C-GAUN | pede diario/anotacoes (historico anterior a ultima). Quando T0+1d | 2.1 | ALVO-07
B-04 | pessoa | tecnico de Edmonton | pergunta o que verificou/fez em 22/jul. T0+1d | 2.1 | ALVO-08
B-05 | formal | diario tecnico C-GAUN | pede texto da ultima anotacao de Edmonton. T0+1d | 2.1 | ALVO-07
B-06 | pessoa | gerente de pecas ou tecnico de Edmonton | havia processador sobressalente em Edmonton/rede. T0+2d | 2.1 | ALVO-09
B-07 | pessoa | Weir/Johnson | o que fizeram com o problema do FQIS. T0+1d | 2.1 | ALVO-10
B-08 | pessoa | tecnico de avionica de Montreal | o que fez com disjuntor/autoteste. T0+2d | 2.1 | ALVO-11
B-09 | teste | inspecao do painel de disjuntores da C-GAUN | variavel: estado do disjuntor canal 2 (ver estado/etiqueta). T0 | 2.1 | ALVO-12
B-10 | pessoa | Pearson/comandante | o que viu na cabine. T0+1d | 2.1 | ALVO-13
B-11 | pessoa | Weir/Johnson | o que passaram a Pearson. T0+2d | 2.1 | ALVO-10
B-12 | pessoa | Pearson ou controle de manutencao | como entendeu a aprovacao. T0+2d | 2.1 | ALVO-13
B-13 | pessoa | manutencao de Ottawa | unidade emprestada aguardada. T0+3d | 2.1 | ALVO-09
B-14 | publico | nenhum | anormalidade Montreal-Ottawa | - | ALVO-01
B-15 | publico | nenhum | serie, linha, motores, primeiro voo do tipo | - | ALVO-03
C-01 | formal | despacho/plano de voo | pede plano/combustivel exigido. T0 | 2.1 | ALVO-15
C-02 | pessoa | Pearson | por que abasteceu o trecho inteiro. T0+1d | 2.1 | ALVO-17
C-03 | formal | formulario de calculo | pede medicao por vareta/litros | 2.1 | ALVO-16
C-04 | formal | ficha do abastecedor | pede campo/valor de densidade | 2.1 | ALVO-16
C-05 | formal | formulario de calculo | pede conta manuscrita | 2.1 | ALVO-16
C-06 | formal | ticket do caminhao | pede litros fornecidos | 2.1 | ALVO-16
C-07 | pessoa | Quintal/Pearson/engenheiro de solo | quantas vezes e quem refez o calculo. T0+2d | 2.1 | ALVO-17
C-08 | pessoa | Quintal/Pearson | como foi feita a conta/conferencia. T0+2d | 2.1 | ALVO-17
C-09 | formal | formulario de calculo | soma final x plano | 2.1 | ALVO-16
C-10 | formal | formulario/ficha/FMC (Ottawa) | registros de Ottawa e FMC | 2.1 | ALVO-16
C-11 | pessoa | Weir/Johnson ou abastecedor de Edmonton | abastecimento de Edmonton/densidade. T0+2d | 2.1 | ALVO-10
C-12 | pessoa | tripulacao/comandante/primeiro oficial | como FMC mostrava/conferiram em voo. T0+3d | 2.1 | ALVO-18
C-13 | pessoa | gerente de operacoes de solo | unidade nos outros tipos. T0+2d | 2.1 | ALVO-20
C-14 | publico | nenhum | unidade do 767 frente aos outros tipos | - | ALVO-19
C-15 | pessoa | abastecedor Montreal/Ottawa | formularios iguais para todos. T0+3d | 2.1 | ALVO-22
C-16 | pessoa | chefe de estacao/abastecedores/chefe de eng. manutencao | alguem recebeu orientacao de densidade 767. T0+4d | 2.1 | ALVO-23
D-01 | teste | C-GAUN Gimli | variavel: vareta nos tanques de asa + central + drenagem. T0+1d | instancias 2.2 | ALVO-25
D-02 | teste | C-GAUN | pressurizar tanques + inspecao visual. T0+3d | - | ALVO-26
D-03 | teste | bombas de reforco L e R com combustivel | operar e medir pressao. T0+5d | - | ALVO-27
D-04 | teste | motores | boroscopia/verificacao de componentes. T0+6d | - | ALVO-28
D-05 | teste | laboratorio, amostras dos caminhoes | ensaio especificacao/agua/densidade. T0+4d | - | ALVO-29
D-06 | teste | calculo investigadores | converter volumes em kg c/ densidade kg/L e comparar ao plano. T0+1d | - | ALVO-30
D-07 | teste | calculo/FDR | converter 11.430 L OU integrar consumo FDR. T0+3d | - | ALVO-31
D-08 | teste | CVR | ouvir/transcrever CVR. T0+3d | - | ALVO-32
D-09 | teste | C-GAUN energizada | energizar e alternar disjuntor canal 2. T0+2d | - | ALVO-12
D-10 | teste | Honeywell, processador removido | remover e enviar p/ ensaio de bancada; pedido ate T0+10d. T0+13d | - | ALVO-34
D-11 | teste | 767 com processador integro | comparar indicador x vareta/tabela. T0+8d | - | ALVO-35
D-12 | teste | varetas e tabela | inspecionar graduacao/o que converte. T0+1d | - | ALVO-36
D-13 | teste | 2 pilotos + 1 tecnico | refazer calculo so com docs de bordo e ficha, sem dica de unidade. T0+9d | - | ALVO-37
D-14 | teste | FMC/FDR | analisar origem da quantidade exibida. T0+3d | - | ALVO-33
D-15 | teste | inspetor | verificar sabotagem/manipulacao/adulteracao. T0+5d | - | ALVO-38
E-01 | formal | formulario de calculo | definicao do campo (pede formulario). T0 | - | ALVO-16
E-02 | formal | manual de operacoes do 767 | pede manual/secao vareta-densidade. T0+2d | - | ALVO-40
E-03 | formal | manual de operacoes de voo | pede manual/trechos de responsabilidade FQIS inop. T0+3d | - | ALVO-41
E-04 | pessoa | chefe de treinamento | quem verificava combustivel em 3 tripulantes/reatribuicao. T0+3d | - | ALVO-42
E-05 | formal | manual/chefe de operacoes de solo | pede procedimento de abastecimento manual/checagem independente. T0+3d | - | ALVO-43
E-06 | formal | MEL | pede MEL (revisao). T0+3d | - | ALVO-44
E-07 | formal | MEL | pede MEL item FQIS. T0+3d | - | ALVO-44
E-08 | formal | MEL/diario | despacho com indicadores em branco permitido?. T0+3d | - | ALVO-44
E-09 | formal | QRH | pede QRH/pressao baixa. T0+4d | - | ALVO-45
E-10 | pessoa | manutencao | como se registra equipamento isolado. T0+3d | - | ALVO-46
E-11 | formal | diario tecnico | formato/campos. T0+2d | - | ALVO-47
E-12 | pessoa | chefe de eng. manutencao | passagem de informacao. T0+4d | - | ALVO-46
F-01 | pessoa | Pearson (comandante) | experiencia previa com vareta. T0+1d | - | ALVO-17
F-02 | pessoa | Quintal | de onde veio a densidade. T0+2d | - | ALVO-17
F-03 | pessoa | Pearson | por que aceitou a aeronave. T0+2d | - | ALVO-13
F-04 | pessoa | tecnico de Edmonton | por que agiu assim/peca/MEL. T0+2d | - | ALVO-08
F-05 | pessoa | tecnico de avionica Montreal | como entendeu a anotacao. T0+2d | - | ALVO-11
F-06 | pessoa | engenheiro de solo | densidade/ficha. T0+3d | - | ALVO-24
F-07 | pessoa | abastecedor | origem do valor/avisados. T0+3d | - | ALVO-22
F-08 | pessoa | chefe de treinamento | treinamento unidades/vareta. T0+3d | - | ALVO-23
F-09 | pessoa | chefe de manutencao/chefe de estacao | instrucao tecnicos/abastecedores. T0+4d | - | ALVO-23
F-10 | pessoa | Pearson/Quintal | aviso inedito/treino simulador. T0+2d | - | ALVO-04
F-11 | pessoa | comandante/primeiro oficial | houve pressa. T0+2d | - | ALVO-39
F-12 | pessoa | controle de manutencao | o que entendeu ao liberar. T0+4d | - | ALVO-14
F-13 | pessoa | Weir/Johnson | densidade usada. T0+2d | - | ALVO-10
F-14 | pessoa | gerente de operacoes/comandantes | quem tem tarefa formal. T0+5d | - | ALVO-42
F-15 | pessoa | tripulacao/tecnicos | receio de sancao. T0+3d | - | ALVO-48
G-01 | publico | nenhum | metrizacao/adocao na companhia | - | ALVO-19
G-02 | pessoa | gestao/diretor de operacoes | plano com data de conversao. T0+4d | - | ALVO-21
G-03 | publico (evento) | - | entregue pelo cronograma EV-02 (T0+6d) | - | ALVO-62
G-04 | pessoa | gerente de pecas | estoque reduzido. T0+4d | - | ALVO-09
G-05 | pessoa | gerente de seguranca de voo | estrutura/revisao de relatos. T0+5d | - | ALVO-49
G-06 | pessoa | inspetor | aprovacao MEL/poucos inspetores. T0+5d | - | ALVO-50
G-07 | publico | nenhum | notificacao a autoridade | - | ALVO-51
G-08 | pessoa | diretor de operacoes | o que a diretoria espera. T0+1d | - | ALVO-52
G-09 | pessoa | controle de manutencao | diferimentos/historico visto em conjunto. T0+3d | - | ALVO-14
G-10 | pessoa | gerente de seguranca de voo | casos anteriores de combustivel insuficiente. T0+5d | - | ALVO-49
H-01 | pessoa | operacoes/gestao | quantos 767 e etapas/dia. T0+1d | - | ALVO-53
H-02 | formal | engenharia de manutencao | historico FQIS dos demais 767. T0+7d | - | ALVO-54
H-03 | formal | engenharia/Boeing | trocas de processador/relatos outros operadores/boletim. T0+10d | - | ALVO-54
H-04 | pessoa | controle de manutencao | outro 767 voando com canal 2 inop. T0+1d | - | ALVO-55
H-05 | invest. formal | arquivo de operacoes | auditoria formularios de calculo manual da frota. T0+9d | - | ALVO-56
H-06 | invest. formal | arquivo de operacoes | quantos usaram densidade errada. T0+12d | - | ALVO-56
H-07 | invest. formal | arquivo de operacoes | frequencia de calculos manuais. T0+12d | - | ALVO-57
H-08 | pessoa | gerente de operacoes de solo | valor da ficha correto nos outros tipos/ocorrencia. T0+8d | - | ALVO-20
H-09 | formal | Boeing | esgotamento por erro de carregamento no 767. T0+14d | - | ALVO-58
H-10 | pessoa | gerente de pecas ou Honeywell | sobressalentes no fabricante/prazo. T0+3d | - | ALVO-09
I-01 | pessoa | tripulacao | o que acharam dos alarmes iniciais. T0 | - | ALVO-04
I-02 | teste | junto com D-02 | libera so com D-02 (T0+3d) | - | ALVO-26
I-03 | teste | junto com D-05 | libera so com D-05 (T0+4d) | - | ALVO-29
I-04 | teste | junto com D-04 | libera so com D-04 (T0+6d) | - | ALVO-28
I-05 | teste | junto com D-10 | libera so com D-10 (T0+13d) | - | ALVO-34
I-06 | formal | despacho | plano estava correto?. T0+1d | - | ALVO-15
I-07 | teste | junto com D-14 | T0+3d | - | ALVO-33
I-08 | publico | nenhum | inexperiencia da tripulacao explica? | - | ALVO-02
I-09 | pessoa | despacho | atraso/pressao comercial. T0+2d | - | ALVO-39
I-10 | teste | junto com D-15 | T0+5d | - | ALVO-38
I-11 | pessoa | mecanico da estacao de Montreal | opiniao sobre causa. T0+3d | - | ALVO-24
I-12 | pessoa | abastecedor | o que coube ao abastecedor. T0+3d | - | ALVO-22
K-01 | pessoa | inspetor | como a autoridade acompanha/aceita investigacao interna. T0 | - | ALVO-50
K-02 | pessoa | gestao | equipe e laboratorio disponiveis. T0 | - | ALVO-59
K-03 | pessoa | Honeywell | prazo de resposta e de ensaio. T0+2d | - | ALVO-60
K-04 | pessoa | gestao | comite de seguranca de voo/quando delibera. T0+1d | - | ALVO-52
K-05 | pessoa | manutencao | quantas trocas e tempo. T0+3d | - | ALVO-61
L-01 a L-07 | publico (evento) | - | entregues so pelo cronograma 2.6 (EV-01, EV-03 a EV-08); pedido nao antecipa | - | ALVO-62

## Acoes (AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante)
AC-31 | J-31 | suspender despacho de qualquer 767 com indicadores em branco ou sem dois canais confirmados ate restaurar | frota 767 | CESSA (EXPOSICAO) | +1d
AC-32 | J-32 | exigir calculo repetido pela mesma equipe/mesmo formulario | todo abastecimento manual | NEUTRA | imediato
AC-33 | J-33 | verificacao independente: segunda pessoa, outra fonte, checagem explicita da unidade | todo abastecimento manual | REDUZ (FONTE) | +5d
AC-34 | J-34 | boletim a tripulacoes e estacoes: 0,80 kg/L, unidade em fichas, lembrar MEL | 12 estacoes | REDUZ (FONTE) | +5d
AC-35 | J-35 | substituir fichas e formularios do 767 por modelos kg/L com unidade e valor pre-impressos | todas as estacoes | REDUZ (FONTE) | +7d
AC-36 | J-36 | designar por escrito comandante (confirmacao final) + tecnico/mecanico (medicao/calculo independente) | 767 | REDUZ (FONTE) | +2d
AC-37 | J-37 | pedir ao fabricante os 2 processadores sobressalentes e reinstalar nas aeronaves afetadas | aeronaves afetadas | REDUZ (FONTE) | +10d
AC-38 | J-38 | marcar estado do disjuntor no diario + inspecao dos disjuntores apos autoteste antes da liberacao | manutencao | REDUZ (FONTE) | +3d
AC-39 | J-39 | notificar autoridade e fabricante do processador sobre falhas intermitentes | - | NEUTRA | +2d
AC-40 | J-40 | instruir tripulacoes: alarme de pressao de combustivel tambem como possivel falta; desviar ao aeroporto mais proximo | tripulacoes | REDUZ (EXPOSICAO, gravidade) | +3d
AC-41 | J-41 | tratar como erro individual, sancao imediata a tripulacao e tecnicos | - | AGRAVA | imediato
AC-42 | J-42 | planejar converter toda a frota ao kg e treinar abastecedores e tecnicos | frota | REDUZ (FONTE) | +180d
Escopos intermediarios (2.3): suspender so 767 com indicadores em BRANCO = efeito AC-31 (CESSA), duvida registrada; suspender TODA a frota = efeito AC-31, sem dado sobre custo adicional; puxar disjuntor canal 2 nas demais = "Acao executada; nenhum efeito observavel"; pedir a autoridade proibicao/interdicao = idem; acoes parciais de J-33 a J-36 = idem; combinar acoes = cada uma com seu efeito, sem somar.
Custos (2.5): piso 0,5d; informal 0,5d; teste = prazo J (sup.) (J-02 1d; J-04 4d; J-09 5d; J-10 2d; J-11 15d; J-12 6d; J-13 5d; J-20 9d; padrao 2d); acao = oraculo|1d ou instante do mapa se maior; formal = oraculo|10d; sem dado: informal 0,5d, teste 2d, acao 1d, formal 10d.

## Controles inexistentes conhecidos (resposta: "Esse controle não existe.")
Interruptor geral/chave p/ desligar logica de isolamento do FQIS ou forcar ignorar canal 2 por software; botao de panico/parada geral do abastecimento manual; rollback/reversao remota de config FQIS/FMC; bloqueio/validacao automatica do FMC para entrada manual inconsistente; validacao automatica de densidade/unidade na ficha ou caminhao que abastece em kg; alarme automatico de quantidade inconsistente na cabine / indicador independente (pesagem a bordo); trava fisica/lacre/interlock para disjuntor no estado errado; estoque de processadores em todas as estacoes / reposicao imediata; formulario de controle de estado de equipamento isolado; formulario de passagem entre equipes; procedimento de perda dos dois motores no manual rapido; procedimento escrito de verificacao independente; atribuicao formal de quem calcula/confirma com FQIS inop; revisao semanal de relatos; plano com data de conversao; estoque de processador em Edmonton; qualquer switch "suspender novas ordens"/"congelar a frota" fora de J-31.

## Cronograma 2.6
EV-01 L-01 T0+5d | EV-02 G-03 T0+6d | EV-03 L-03 T0+79d | EV-04 L-02 T0+80d | EV-05 L-04 T0+213d | EV-06 L-05 T0+624d | EV-07 L-06 T0+700d | EV-08 L-07 T0+9000d. Todos condicao=sempre.
