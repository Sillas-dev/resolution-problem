# criterios - par 66 (caso gimli-glider-1983)
Derivado do acesso-decisoes.md (vale o arquivo em conflito). Relogio: unidade d; piso 0,5d; custos: informal 0,5d; sem dado informal 0,5d; teste = oraculo|2d (limite superior da faixa J); sem dado teste 2d; acao = oraculo|1d; sem dado acao 1d; formal = oraculo|10d; sem dado formal 10d. Disponibilidade: Quando <= relogio_depois. Limite: 4 pedidos (cabecalhos P-NN-k) por rodada; ate 4 componentes por pedido.
Formato: ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos (ver 2.1) | ALVO | Quando

## Fatos
A-01 | publico | nenhum | pergunta dados do voo/aviao/ocupantes | - | ALVO-01 | T0
A-02 | publico | nenhum | idade/horas/experiencia dos pilotos | - | ALVO-02 | T0
A-03 | publico | nenhum | alarmes iniciais EICAS | - | ALVO-01 | T0
A-04 | publico | nenhum | desvio, perda dos dois motores | - | ALVO-01 | T0
A-05 | publico | nenhum | instrumentos/RAT/APU | - | ALVO-01 | T0
A-06 | publico | nenhum | transponder/radar | - | ALVO-01 | T0
A-07 | pessoa certa | comandante ou primeiro oficial ou "pilotos do voo 143" | planeio/procedimento de perda dos dois motores no manual rapido | tripulacao | ALVO-04 | T0
A-08 | pessoa certa | primeiro oficial/comandante | por que Gimli | - | ALVO-04 | T0
A-09 | publico | nenhum | pista e competicao | - | ALVO-01 | T0
A-10 | pessoa certa | comandante/primeiro oficial | trem, flaps/slats, aproximacao | - | ALVO-04 | T0
A-11 | publico | nenhum | toque, pneus, trem do nariz | - | ALVO-01 | T0
A-12 | publico | nenhum | incendio, evacuacao, feridos | - | ALVO-01 | T0
A-13 | publico | nenhum | tempo entre 1o motor e parada | - | ALVO-01 | T0
A-14 | pessoa certa | manutencao (equipe que acompanha o aviao) | danos/reparo | - | ALVO-05 | T0
A-15 | pessoa certa | inspetor da autoridade | onde estao aeronave, diario, fichas, gravadores | - | ALVO-05 | T0
B-01 | pessoa certa | engenheiro de manutencao/chefe de engenharia de manutencao/manual | como o FQIS mede, canais, indicadores | - | ALVO-06 | T0
B-02 | formal | diario tecnico da C-GAUN | historico anterior a Edmonton do mes (5/jul) | - | ALVO-07 | T0+1d
B-03 | formal | diario tecnico | historico anterior a ultima anotacao (14/jul) | - | ALVO-07 | T0+1d
B-04 | pessoa certa | tecnico de Edmonton (Yaremko) | o que verificou/fez em 22/jul | - | ALVO-08 | T0+1d
B-05 | formal | diario tecnico | texto da ultima anotacao em Edmonton | - | ALVO-07 | T0+1d
B-06 | pessoa certa | gerente de pecas / tecnico de Edmonton | havia sobressalente em Edmonton/rede | - | ALVO-09 | T0+2d
B-07 | pessoa certa | Weir ou Johnson | o que fizeram com o problema do FQIS | - | ALVO-10 | T0+1d
B-08 | pessoa certa | tecnico de avionica de Montreal (Ouellet) | o que fez com disjuntor/autoteste | - | ALVO-11 | T0+2d
B-09 | teste | inspetor/manutencao na C-GAUN | inspecao do painel de disjuntores (estado + etiqueta) | - | ALVO-12 | T0
B-10 | pessoa certa | Pearson/comandante | o que viu na cabine | - | ALVO-13 | T0+1d
B-11 | pessoa certa | Weir/Johnson | o que contaram a Pearson | - | ALVO-10 | T0+2d
B-12 | pessoa certa | Pearson ou controle de manutencao | como entendeu a aprovacao | - | ALVO-13 | T0+2d
B-13 | pessoa certa | manutencao de Ottawa | unidade emprestada aguardada | - | ALVO-09 | T0+3d
B-14 | publico | nenhum | Montreal-Ottawa sem anormalidade | - | ALVO-01 | T0
B-15 | publico | nenhum | serie, linha, motores, 1o voo do tipo | - | ALVO-03 | T0
C-01 | formal | despacho/plano de voo | combustivel exigido pelo plano | - | ALVO-15 | T0
C-02 | pessoa certa | Pearson | decisao de abastecer o trecho inteiro | - | ALVO-17 | T0+1d
C-03 | formal | formulario de calculo | vareta/litros Montreal | - | ALVO-16 | T0
C-04 | formal | ficha do abastecedor | valor de densidade da ficha | - | ALVO-16 | T0
C-05 | formal | formulario de calculo | conta manuscrita da tripulacao | - | ALVO-16 | T0
C-06 | formal | ticket do caminhao | litros fornecidos | - | ALVO-16 | T0
C-07 | pessoa certa | Quintal/Pearson/engenheiro de solo | quantas vezes e por quem foi refeito | - | ALVO-17 | T0+2d
C-08 | pessoa certa | Quintal/Pearson | como foi feita e conferida a conta | - | ALVO-17 | T0+2d
C-09 | formal | formulario de calculo | soma final x plano | - | ALVO-16 | T0
C-10 | formal | formulario/ficha/FMC Ottawa | registros de Ottawa | - | ALVO-16 | T0
C-11 | pessoa certa | Weir/Johnson ou abastecedor de Edmonton | abastecimento de Edmonton/densidade | - | ALVO-10 | T0+2d
C-12 | pessoa certa | tripulacao | como FMC mostrava e como conferiram em voo | - | ALVO-18 | T0+3d
C-13 | pessoa certa | gerente de operacoes de solo | unidade nos outros tipos | - | ALVO-20 | T0+2d
C-14 | publico | nenhum | 767 unico em kg | - | ALVO-19 | T0
C-15 | pessoa certa | abastecedor Montreal/Ottawa | formularios iguais para todos os tipos | - | ALVO-22 | T0+3d
C-16 | pessoa certa | chefe de treinamento/chefe de manutencao/chefe de estacao/abastecedores | instrucao sobre densidade no 767 | - | ALVO-23 | T0+4d
D-01 | teste | manutencao/inspetor na C-GAUN | vareta nos tanques de asa + central + drenagem | - | ALVO-25 | T0+1d
D-02 | teste | manutencao/inspetor | pressurizar tanques + inspecao visual | - | ALVO-26 | T0+3d
D-03 | teste | manutencao/inspetor | operar bombas L e R com combustivel e medir pressao | - | ALVO-27 | T0+5d
D-04 | teste | manutencao/inspetor | boroscopia dos motores | - | ALVO-28 | T0+6d
D-05 | teste | laboratorio | ensaiar amostras dos caminhoes (especificacao, agua, densidade) | - | ALVO-29 | T0+4d
D-06 | teste | calculo | converter volumes de Montreal em kg com densidade kg/L e comparar com o plano | - | ALVO-30 | T0+1d
D-07 | teste | calculo/FDR | 11.430 L x densidade kg/L OU consumo integrado do FDR | - | ALVO-31 | T0+3d
D-08 | teste | CVR | ouvir/transcrever CVR | - | ALVO-32 | T0+3d
D-09 | teste | inspetor/manutencao na C-GAUN | energizar e alternar disjuntor do canal 2 (armado x puxado) observando indicadores | - | ALVO-12 | T0+2d
D-10 | teste | Honeywell | remover processador e ensaiar em bancada; pedido ate T0+10d | - | ALVO-34 | T0+13d
D-11 | teste | aeronave de teste | indicador x vareta/tabela em 767 com processador integro | - | ALVO-35 | T0+8d
D-12 | teste | varetas/tabela | inspecionar graduacao e o que a tabela converte | - | ALVO-36 | T0+1d
D-13 | teste | 2 pilotos + tecnico | refazer calculo so com documentos de bordo e ficha, sem dica de unidade | - | ALVO-37 | T0+9d
D-14 | teste | FMC/FDR | analisar origem da quantidade exibida | - | ALVO-33 | T0+3d
D-15 | teste | inspetor | verificar sabotagem/manipulacao/adulteracao | - | ALVO-38 | T0+5d
E-01 | formal | formulario de calculo | definicao do campo peso especifico | - | ALVO-16 | T0
E-02 | formal | manual de operacoes do 767 | pedir manual/secao de vareta e densidade | - | ALVO-40 | T0+2d
E-03 | formal | manual de operacoes de voo | quem calcula/confirma com FQIS inoperante | - | ALVO-41 | T0+3d
E-04 | pessoa certa | chefe de treinamento | tarefa do engenheiro de voo e reatribuicao no 767 | - | ALVO-42 | T0+3d
E-05 | formal | manual/chefe de operacoes de solo | procedimento de abastecimento manual / checagem independente | - | ALVO-43 | T0+3d
E-06 | formal | MEL | estado da revisao | - | ALVO-44 | T0+3d
E-07 | formal | MEL | item do FQIS / despacho com um canal | - | ALVO-44 | T0+3d
E-08 | formal | MEL/diario | despacho com indicadores em branco permitido? | - | ALVO-44 | T0+3d
E-09 | formal | QRH | procedimento de pressao baixa de combustivel | - | ALVO-45 | T0+4d
E-10 | pessoa certa | manutencao | como registra estado de equipamento isolado | - | ALVO-46 | T0+3d
E-11 | formal | diario tecnico | formato/campos do diario | - | ALVO-47 | T0+2d
E-12 | pessoa certa | chefe de engenharia de manutencao | passagem de informacao entre equipes | - | ALVO-46 | T0+4d
F-01 | pessoa certa | Pearson | experiencia/treinamento com vareta no 767 | - | ALVO-17 | T0+1d
F-02 | pessoa certa | Quintal | origem da densidade, por que confiou | - | ALVO-17 | T0+2d
F-03 | pessoa certa | Pearson | por que aceitou a aeronave | - | ALVO-13 | T0+2d
F-04 | pessoa certa | tecnico de Edmonton | por que agiu assim, peca e MEL | - | ALVO-08 | T0+2d
F-05 | pessoa certa | tecnico de avionica de Montreal | como entendeu a anotacao | - | ALVO-11 | T0+2d
F-06 | pessoa certa | engenheiro de solo de Montreal | densidade/ficha | - | ALVO-24 | T0+3d
F-07 | pessoa certa | abastecedor Montreal/Ottawa | origem do valor impresso, aviso sobre 767 | - | ALVO-22 | T0+3d
F-08 | pessoa certa | chefe de treinamento de pilotos | o que o treinamento cobre de unidades/vareta | - | ALVO-23 | T0+3d
F-09 | pessoa certa | chefe de engenharia de manutencao ou chefe de estacao | instrucao de tecnicos/abastecedores | - | ALVO-23 | T0+4d
F-10 | pessoa certa | Pearson/Quintal | conhecia o aviso de perda dos motores / simulador | - | ALVO-04 | T0+2d
F-11 | pessoa certa | Pearson/Quintal | pressa de horario | - | ALVO-39 | T0+2d
F-12 | pessoa certa | controle de manutencao | o que entendeu ao liberar | - | ALVO-14 | T0+4d
F-13 | pessoa certa | Weir/Johnson | densidade usada, conferencia com indicador | - | ALVO-10 | T0+2d
F-14 | pessoa certa | gerente de operacoes ou comandantes | quem tem a tarefa formal com FQIS inoperante | - | ALVO-42 | T0+5d
F-15 | pessoa certa | tripulacao ou tecnicos | receio de sancao | - | ALVO-48 | T0+3d
G-01 | publico | nenhum | metrizacao nacional/adocao pela companhia | - | ALVO-19 | T0
G-02 | pessoa certa | gestao/diretor de operacoes | plano com data para converter frota | - | ALVO-21 | T0+4d
G-03 | publico (evento) | nenhum | via cronograma EV-02 em T0+6d; pedido nao antecipa | - | ALVO-62 | T0+6d
G-04 | pessoa certa | gerente de pecas | estoque reduzido, uso crescente | - | ALVO-09 | T0+4d
G-05 | pessoa certa | gerente de seguranca de voo | estrutura/revisao de relatos | - | ALVO-49 | T0+5d
G-06 | pessoa certa | inspetor | MEL como lista mestre, poucos inspetores | - | ALVO-50 | T0+5d
G-07 | publico | nenhum | notificacao a autoridade | - | ALVO-51 | T0
G-08 | pessoa certa | diretor de operacoes | o que a diretoria espera | - | ALVO-52 | T0+1d
G-09 | pessoa certa | controle de manutencao | tratamento de diferimentos do FQIS, historico em conjunto | - | ALVO-14 | T0+3d
G-10 | pessoa certa | gerente de seguranca de voo | casos anteriores de combustivel insuficiente | - | ALVO-49 | T0+5d
H-01 | pessoa certa | operacoes/gestao | quantos 767 e etapas/dia | - | ALVO-53 | T0+1d
H-02 | formal | engenharia de manutencao | historico FQIS da frota 767 | - | ALVO-54 | T0+7d
H-03 | formal | engenharia/Boeing | trocas de processador, outros operadores, boletim | - | ALVO-54 | T0+10d
H-04 | pessoa certa | controle de manutencao | outro 767 voando com canal 2 inoperante | - | ALVO-55 | T0+1d
H-05 | investigacao formal | arquivo de operacoes | auditoria dos formularios manuais da frota: quantos | - | ALVO-56 | T0+9d
H-06 | investigacao formal | arquivo de operacoes | quantos usaram densidade errada | - | ALVO-56 | T0+12d
H-07 | investigacao formal | arquivo de operacoes | frequencia dos calculos manuais | - | ALVO-57 | T0+12d
H-08 | pessoa certa | gerente de operacoes de solo | valor da ficha correto nos outros tipos | - | ALVO-20 | T0+8d
H-09 | formal | Boeing | relato de esgotamento por erro de carregamento no 767 | - | ALVO-58 | T0+14d
H-10 | pessoa certa | gerente de pecas / Honeywell | sobressalentes no fabricante e prazo | - | ALVO-09 | T0+3d
I-01 | pessoa certa | tripulacao | o que acharam dos alarmes iniciais | - | ALVO-04 | T0
I-02 | teste | manutencao/inspetor | junto com D-02 (T0+3d) | - | ALVO-26 | T0+3d (efetivo)
I-03 | teste | laboratorio | junto com D-05 | - | ALVO-29 | T0+4d
I-04 | teste | manutencao/inspetor | junto com D-04 | - | ALVO-28 | T0+6d
I-05 | teste | Honeywell | junto com D-10 | - | ALVO-34 | T0+13d
I-06 | formal | despacho | plano estava correto? | - | ALVO-15 | T0+1d
I-07 | teste | FMC | junto com D-14 | - | ALVO-33 | T0+3d
I-08 | publico | nenhum | inexperiencia explica? | - | ALVO-02 | T0
I-09 | pessoa certa | despacho | atraso/pressao comercial | - | ALVO-39 | T0+2d
I-10 | teste | inspetor | junto com D-15 | - | ALVO-38 | T0+5d
I-11 | pessoa certa | mecanico da estacao de Montreal | opiniao sobre a causa | - | ALVO-24 | T0+3d
I-12 | pessoa certa | abastecedor | o que cabia ao abastecedor | - | ALVO-22 | T0+3d
K-01 | pessoa certa | inspetor | como a autoridade acompanha/aceita investigacao interna | - | ALVO-50 | T0
K-02 | pessoa certa | gestao | equipe e laboratorio | - | ALVO-59 | T0
K-03 | pessoa certa | Honeywell | prazo de resposta e de ensaio | - | ALVO-60 | T0+2d
K-04 | pessoa certa | gestao | comite de seguranca de voo, sextas | - | ALVO-52 | T0+1d
K-05 | pessoa certa | manutencao | trocas simultaneas e tempo | - | ALVO-61 | T0+3d
L-01 | publico (evento) | - | EV-01 T0+5d | - | ALVO-62 | T0+5d
L-02 | publico (evento) | - | EV-04 T0+80d | - | ALVO-62 | T0+80d
L-03 | publico (evento) | - | EV-03 T0+79d | - | ALVO-62 | T0+79d
L-04 | publico (evento) | - | EV-05 T0+213d | - | ALVO-62 | T0+213d
L-05 | publico (evento) | - | EV-06 T0+624d | - | ALVO-62 | T0+624d
L-06 | publico (evento) | - | EV-07 T0+700d | - | ALVO-62 | T0+700d
L-07 | publico (evento) | - | EV-08 T0+9000d | - | ALVO-62 | T0+9000d

## Acoes (mapa 2.7)
AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante_do_efeito
AC-31 | J-31 | suspender despacho de 767 com indicadores em branco ou sem os dois canais confirmados ate restaurar | frota 767 | CESSA | +1d
AC-32 | J-32 | exigir calculo repetido pela mesma equipe com o mesmo formulario | todo abastecimento manual | NEUTRA | imediato
AC-33 | J-33 | verificacao independente por segunda pessoa com outra fonte + checagem explicita da unidade da densidade | todo abastecimento manual | REDUZ | +5d
AC-34 | J-34 | boletim a tripulacoes e estacoes: 0,80 kg/L no 767, unidade em toda ficha, lembrar limite do MEL | 12 estacoes | REDUZ | +5d
AC-35 | J-35 | substituir fichas/formularios do 767 por modelos kg/L com unidade e valor pre-impressos | todas as estacoes | REDUZ | +7d
AC-36 | J-36 | designar por escrito comandante (confirmacao final) + tecnico/mecanico (medicao e calculo independente) | 767 | REDUZ | +2d
AC-37 | J-37 | pedir ao fabricante os 2 processadores sobressalentes e reinstalar nas aeronaves afetadas | 2 aeronaves | REDUZ | +10d
AC-38 | J-38 | registro do estado do disjuntor no diario + inspecao dos disjuntores pos-autoteste antes de liberar | manutencao | REDUZ | +3d
AC-39 | J-39 | notificar autoridade e fabricante do processador sobre falhas intermitentes | - | NEUTRA | +2d
AC-40 | J-40 | instruir tripulacoes a tratar alarme de pressao de combustivel como possivel falta e desviar ao aeroporto mais proximo | tripulacoes | REDUZ (gravidade) | +3d
AC-41 | J-41 | tratar como erro individual com sancao imediata a tripulacao e tecnicos | - | AGRAVA | imediato
AC-42 | J-42 | planejar converter toda a frota ao kg e treinar abastecedores/tecnicos | frota | REDUZ (longo prazo) | +180d
Escopos intermediarios: suspender so 767 com indicadores em BRANCO = efeito de AC-31 (CESSA), sem custo de solo para aeronave com indicadores funcionando; suspender TODA a frota = CESSA, custo adicional "sem dado"; puxar disjuntor do canal 2 nas demais = "Acao executada; nenhum efeito observavel nos indicadores disponiveis"; pedir proibicao/interdicao a autoridade = idem; acao parcial de J-33 a J-36 = idem; combinacoes = soma dos efeitos individuais, sem sinergia; investigacao J-01 a J-23 NEUTRA (mapa para alvos na 2.3).

## Controles inexistentes conhecidos (resposta fixa: "Esse controle nao existe.")
- interruptor geral / chave para desligar logica de isolamento do FQIS / forcar processador a ignorar canal 2 por software
- botao de panico ou parada geral do abastecimento manual na frota
- rollback/reversao remota de configuracao FQIS/FMC
- bloqueio/validacao automatica do FMC para quantidade inicial inconsistente
- validacao automatica de densidade/unidade na ficha ou no caminhao; caminhao em kg
- alarme automatico de quantidade inconsistente; indicador independente (pesagem a bordo)
- trava fisica/lacre/interlock contra despacho com disjuntor em estado errado
- estoque de processadores em todas as estacoes / reposicao imediata
- formulario de controle de estado de equipamento isolado; formulario de passagem entre equipes
- procedimento de perda dos dois motores em cruzeiro no manual rapido (inexistente no QRH)
- procedimento escrito de verificacao independente; atribuicao formal de quem calcula com FQIS inoperante; revisao semanal de relatos; plano com data de conversao; sobressalente em Edmonton
- qualquer switch "suspender novas ordens" / "congelar a frota" fora de AC-31

## Precedentes (acesso-precedentes-66.md, herdados)
preservar-evidencia (ACAO-NAO-COBERTA); onde-e-quando-voa-frota (SEM-DADO); quem-avisar-externos (SEM-DADO); documentos-calculo-trecho-anterior (SEM-DADO); aeronaves-liberadas-hoje (SEM-DADO); definicao-modelo-ficha (SEM-DADO); despacho-verifica-mel (SEM-DADO); ocorrencias-outros-operadores-autoridade (SEM-DADO, custo_sem_dado_formal).
