# criterios - par 68 (caso takata-airbag)
Derivado de acesso-decisoes.md (vale o arquivo em caso de conflito). Formato: ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos aceitos | ALVO. Relogio: disponibilidade = Quando <= relogio_depois (2.5). Custos: informal 0,5d; sem dado informal 0,5d; teste oraculo|2d (prazo do oraculo); sem dado teste 2d; acao oraculo|1d; sem dado acao 1d; formal oraculo|10d; sem dado formal 10d; piso rodada 0,5d.

## Fatos
ID | nivel | quem | condicao | sinonimos | ALVO
A-01 | publico | nenhum | pergunta quantidade/local das rupturas | agencia, fornecedor | ALVO-02
A-02 | publico | nenhum | pergunta ferimentos | - | ALVO-02
A-03 | pessoa | analista de garantia e campo; fornecedor | idade/montadoras/anos dos seis; T0+1d | 2.1 | ALVO-04
A-04 | pessoa | analista de garantia; arquivo de campanhas | seis em campanhas/listas de lote anteriores; T0+1d | 2.1 | ALVO-04
A-05 | publico | nenhum | historico campanhas motorista | - | ALVO-01
A-06 | publico | nenhum | ampliacoes e explicacao do fornecedor (prensa) | - | ALVO-01
A-07 | publico | nenhum | mortes de motorista | - | ALVO-01
A-08 | pessoa | arquivo de campanhas; analista de garantia | ruptura de passageiro anterior / coleta de exemplares; imediato | 2.1 | ALVO-05
A-09 | publico | nenhum | declaracao de defeito de passageiro 2013 / campanhas nacionais | - | ALVO-01
A-10 | pessoa | arquivo de campanhas | anos/lotes fora das campanhas passadas; T0+1d | 2.1 | ALVO-04
A-11 | pessoa | analista de frota (ou analista de garantia e campo) | frota com inflador do fornecedor por regiao | 2.1 | ALVO-06
A-12 | publico | nenhum | teleconferencia/programa de coleta | - | ALVO-03
A-13 | publico | nenhum | porte do fornecedor | - | ALVO-02
A-14 | pessoa | engenheiro do fornecedor | propelente igual motorista/passageiro; T0+2d | 2.1 | ALVO-08
A-15 | pessoa | engenheiro do fornecedor | composicao do propelente; T0+1d | 2.1 | ALVO-08
A-16 | pessoa | analista de garantia e campo | eventos por ano e tendencia; T0+2d | 2.1 | ALVO-07
B-01 | teste | lab do fornecedor | tanque dos pecas dos quatro locais (total); T0+25d | - | ALVO-25
B-02 | teste | lab do fornecedor | idem por local | - | ALVO-25
B-03 | teste | lab do fornecedor | idem por regiao dentro da Florida | - | ALVO-25
B-04 | teste | lab do fornecedor | tanque por idade; T0+25d | - | ALVO-26
B-05 | teste | lab do fornecedor | tanque por plataforma | - | ALVO-27
B-06 | teste | lab do fornecedor | controle frio | - | ALVO-30
B-07 | teste | lab do fornecedor | coleta ampliada AZ/TN/NC; T0+28d | - | ALVO-31
B-08 | teste | lab do fornecedor | coleta ampliada Golfo; T0+28d | - | ALVO-31
B-09 | teste | lab do fornecedor | modelos mais novos | - | ALVO-26
B-10 | teste | lab do fornecedor | motorista batwing FL/PR/HI | - | ALVO-32
B-11 | teste | lab do fornecedor; rastreabilidade | por lote/ano de producao | - | ALVO-28
B-12 | teste | lab do fornecedor | por planta | - | ALVO-28
B-13 | pessoa | engenheiro de qualidade do fornecedor | cobertura de rastreabilidade; T0+10d | 2.1 | ALVO-15
B-14 | teste | lab do fornecedor | irmaos mesmo lote | - | ALVO-29
B-15 | pessoa | analista de garantia; agencia | severidade das colisoes; T0+2d | 2.1 | ALVO-35
B-16 | formal | engenheiro de qualidade do fornecedor | banco acumulado por zona; T0+28d | 2.1 | ALVO-33
C-01 | teste | lab de materiais do fornecedor | fractografia; T0+10d | - | ALVO-37
C-02 | teste | lab do fornecedor | elementos finitos e pressao do corpo | - | ALVO-37
C-03 | teste | lab do fornecedor | desmontagem + paquimetro, 3 grupos; T0+10d | - | ALVO-39
C-04 | teste | lab do fornecedor | contato/fusao de pastilhas | - | ALVO-39
C-05 | teste | lab do fornecedor | CT; T0+14d | - | ALVO-42
C-06 | teste | lab do fornecedor | densidade geometrica e picnometria; T0+14d | - | ALVO-40
C-07 | teste | lab do fornecedor | Karl Fischer 2004 | - | ALVO-41
C-08 | teste | lab do fornecedor | Karl Fischer 3110 | - | ALVO-41
C-09 | teste | lab do fornecedor | umidade x idade/local | - | ALVO-41
C-10 | teste | lab do fornecedor | repetir helio em pecas de campo; T0+14d | - | ALVO-43
C-11 | teste | lab do fornecedor | difusao/permeacao em pecas novas; T0+18d | - | ALVO-44
C-12 | teste/formal | lab do fornecedor; desenho | compressao residual O-ring; T0+18d | - | ALVO-44
C-13 | teste | lab independente | SEM; T0+14d | - | ALVO-45
C-14 | teste | lab independente | porosimetria; T0+21d | - | ALVO-45
C-15 | teste | lab do fornecedor | inspecao de bocais/filtro; T0+10d | - | ALVO-38
C-16 | teste | lab independente | cromatografia do gas interno; T0+14d | - | ALVO-46
D-01 | teste | lab independente | DSC/TGA; T0+10d | - | ALVO-47
D-02 | teste | lab independente | XRD; T0+12d | - | ALVO-47
D-03 | teste | lab independente | calor de explosao e cloro; T0+14d | - | ALVO-47
D-04 | teste | lab independente | decomposicao quimica; T0+14d | - | ALVO-47
D-05 | teste | lab do fornecedor | curva pressao-tempo; T0+25d | - | ALVO-34
D-06 | teste | lab do fornecedor | pico normal e nas anomalias | - | ALVO-34
D-07 | teste | lab independente | queima em vaso fechado; T0+18d | - | ALVO-48
D-08 | teste | lab independente | taxa de queima; T0+21d | - | ALVO-48
D-09 | teste | lab do fornecedor | pressao maxima x diametro (exige ALVO-39) | - | ALVO-34
D-10 | teste | lab independente | radiografia tempo real; T0+28d | - | ALVO-49
D-11 | teste | lab independente | ciclagem umido; pedido ate T0+5d; T0+30d | - | ALVO-50
D-12 | teste | lab independente | ciclagem seco / calor constante | - | ALVO-50
D-13 | teste | lab independente | 70C constante 4 sem sem ciclar; pedido ate T0+5d | - | ALVO-51
D-14 | teste | lab independente | transferencia 2004/3110; T0+21d | - | ALVO-53
D-15 | teste | lab independente | idem com 0%/2,7% agua | - | ALVO-53
D-16 | teste | lab independente | efeito do teor de umidade do 3110 | - | ALVO-53
D-17 | teste | lab independente | difusao 30C 45/75% UR; T0+25d | - | ALVO-44
D-18 | teste | lab independente; especificacao de validacao | umidade no ensaio ambiental padrao; T0+22d | - | ALVO-54
E-01 | pessoa | engenheiro do fornecedor; desenho | camaras e 3110; T0+1d | 2.1 | ALVO-10
E-02 | formal | desenho do inflador | pedido formal do desenho; T0+2d | 2.1 | ALVO-11
E-03 | pessoa | engenheiro do fornecedor | secante em geracoes novas; T0+3d | 2.1 | ALVO-10
E-04 | pessoa | desenho do inflador | variantes/dimensionamento; T0+2d | 2.1 | ALVO-10
E-05 | formal | desenho; qualificacao | plano de qualificacao do corpo; T0+3d | 2.1 | ALVO-11
E-06 | formal | especificacao da montadora | especificacao por desempenho; T0+2d | 2.1 | ALVO-11
E-07 | pessoa | engenheiro de projeto da montadora | outro fornecedor sem NH4NO3, requalificacao; T0+3d | 2.1 | ALVO-12
E-08 | teste | eng de projeto de veiculo; fornecedor | temperatura por plataforma; T0+12d | - | ALVO-55
E-09 | teste | eng de projeto de veiculo | temperatura do painel ao sol; T0+12d | - | ALVO-55
E-10 | teste | eng de projeto de veiculo | ciclo diario; T0+15d | - | ALVO-55
E-11 | publico | dados meteorologicos | umidade absoluta por regiao; T0+2d | - | ALVO-56
E-12 | pessoa | engenheiro de qualidade do fornecedor | ensaios de rotina; T0+3d | 2.1 | ALVO-13
F-01 | pessoa | fornecedor; arquivo de campanhas | inicio da producao e prensas; imediato | 2.1 | ALVO-14
F-02 | publico | nenhum | rejeicao automatica desligada | - | ALVO-01
F-03 | publico | nenhum | Monclova umidade | - | ALVO-01
F-04 | pessoa | engenheiro de qualidade do fornecedor | populacao precoce; T0+3d | 2.1 | ALVO-17
F-05 | formal | registros de lote / eng qualidade | pedido formal registros de aceite; T0+18d | 2.1 | ALVO-16
F-06 | teste | lab do fornecedor | irmaos: diametro e umidade; T0+25d | - | ALVO-29
F-07 | pessoa | fornecedor | lacunas de rastreabilidade; T0+10d | 2.1 | ALVO-15
F-08 | pessoa | engenheiro de qualidade do fornecedor | rupturas em pecas jovens; T0+5d | 2.1 | ALVO-17
F-09 | formal | auditoria da montadora (arquivo) | auditorias de Monclova; T0+12d | 2.1 | ALVO-16
F-10 | pessoa | engenheiro do fornecedor | posicao sobre a formula; T0+3d | 2.1 | ALVO-09
F-11 | pessoa | fornecedor; logistica | estoque de reposicao; T0+5d | 2.1 | ALVO-18
F-12 | pessoa | qualidade de recebimento | VIN x lote; T0+4d | 2.1 | ALVO-19
G-01 | formal | dossie de qualificacao | DV/PV; T0+5d | 2.1 | ALVO-20
G-02 | formal | plano de qualificacao | plano de ensaios; T0+5d | 2.1 | ALVO-20
G-03 | formal | plano de qualificacao | norma do consorcio seguida; T0+5d | 2.1 | ALVO-20
G-04 | pessoa | arquivo de campanhas | vigilancia de pecas; T0+4d | 2.1 | ALVO-05
G-05 | formal | laboratorio da montadora | dados de lotes de aceite; T0+8d | 2.1 | ALVO-21
G-06 | invest. formal | auditoria de dados brutos | auditoria brutos x relatorios; T0+28d | 2.1 | ALVO-23
G-07 | formal | fornecedor (juridico/qualidade) | lista de rupturas em lab; T0+10d | 2.1 | ALVO-22
G-08 | pessoa | ex-gestor de laboratorio, direto/privado/confidencial | ensaios internos de sucata sem registro; T0+20d; so apos auditoria iniciada ou pedido nominal | 2.1 | ALVO-24
G-09 | teste | lab independente | calor seco acelerado; pedido ate T0+5d; T0+30d | - | ALVO-52
G-10 | pessoa | qualidade de recebimento | dados proprios de lote; T0+4d | 2.1 | ALVO-19
G-11 | pessoa | arquivo de campanhas | tipo de peca nas campanhas passadas; T0+3d | 2.1 | ALVO-18
G-12 | formal | especificacao (norma do consorcio) | norma de validacao; T0+6d | 2.1 | ALVO-20
H-01 | publico | imprensa/fornecedor | evento EV-01 (T0+12d) | - | ALVO-70
H-02 | pessoa | gestao | troca de dados entre montadoras; T0+3d | 2.1 | ALVO-63
H-03 | pessoa | agencia | cobertura de campanhas regionais; T0+5d | 2.1 | ALVO-62
H-04 | pessoa | juridico da montadora | obrigacao legal de relatar; T0+3d | 2.1 | ALVO-59
H-05 | pessoa | agencia | ordens especiais; T0+10d | 2.1 | ALVO-62
H-06 | pessoa | juridico da montadora | comunicacao publica; T0+4d | 2.1 | ALVO-60
H-07 | pessoa | gestao | quem decide area de campanha; T0+3d | 2.1 | ALVO-61
H-08 | pessoa | agencia | modelo de zonas; T0+8d | 2.1 | ALVO-62
H-09 | pessoa | compras | acordo comercial/custo de trocar; T0+3d | 2.1 | ALVO-12
H-10 | pessoa | fornecedor | capacidade de kits; T0+6d | 2.1 | ALVO-64
H-11 | pessoa | fornecedor | propoe ensaios e campanhas regionais; T0+8d | 2.1 | ALVO-09
H-12 | pessoa | compras; fornecedores alternativos | capacidade alternativos; T0+12d | 2.1 | ALVO-12
H-13 | pessoa | gestao | cadencia do comite; T0+2d | 2.1 | ALVO-61
H-14 | pessoa | arquivo de campanhas | adotou posicao do fornecedor; T0+3d | 2.1 | ALVO-69
I-01 | teste | engenharia de veiculo | inspecao de montagem; T0+8d | 2.1 | ALVO-57
I-02 | pessoa | analista de garantia | modulo trocado em reparo; T0+3d | 2.1 | ALVO-36
I-03 | pessoa | analista de garantia | colisao/disparo; T0+2d | 2.1 | ALVO-35
I-04 | teste | lab do fornecedor | sem fadiga/solda; T0+10d | - | ALVO-37
I-05 | teste | lab independente | sem contaminacao/desvio; T0+14d | - | ALVO-47
I-06 | pessoa | analista de garantia | sabotagem/modificacao; T0+5d | 2.1 | ALVO-36
I-07 | teste | laboratorio | ensaio eletrico iniciador/modulo; T0+10d | - | ALVO-58
I-08 | pessoa | engenheiro do fornecedor | eventos novos cabem nas explicacoes antigas; T0+3d | 2.1 | ALVO-09
I-09 | teste | lab do fornecedor | antes/depois de set/2002; T0+25d | - | ALVO-28
I-10 | teste | laboratorio | razao por plataforma | - | ALVO-27
I-11 | teste | laboratorio | controle frio x quente | - | ALVO-30
I-12 | publico | imprensa | EV-02 (T0+14d) | - | ALVO-70
K-01 | pessoa | eng qualidade do fornecedor | tempo de resposta/sem hipotese; T0+1d | 2.1 | ALVO-68
K-02 | pessoa | fornecedor | ensaios/semana; T0+2d | 2.1 | ALVO-65
K-03 | pessoa | agencia; fornecedor | pecas/semana; T0+3d | 2.1 | ALVO-65
K-04 | pessoa | compras | custo e fila do lab independente; T0+3d | 2.1 | ALVO-66
K-05 | pessoa | laboratorio | ciclos/dia da camara; T0+2d | 2.1 | ALVO-65
K-06 | pessoa | analista de garantia | anos de fabricacao das pecas; T0+2d | 2.1 | ALVO-04
K-07 | pessoa | gestao | engenheiros disponiveis; imediato | 2.1 | ALVO-67
K-08 | pessoa | fornecedor | datas dos boletins; T0+10d | 2.1 | ALVO-68
L-01..L-16 | publico | cronograma 2.6 | entregues por evento EV-01..EV-16 apenas na rodada cuja janela contem o T; pedido explicito antes do instante: "ainda nao existe" | - | ALVO-70

## Acoes (mapa 2.7)
AC-nn | ID no oraculo | procedimento literal | escopo | efeito | instante
AC-01 | J-01 | pedir ao analista de garantia/arquivo os dados dos seis eventos | seis eventos | NEUTRA | imediato
AC-02 | J-02 | pedir ao arquivo de campanhas o cruzamento dos seis com listas anteriores | seis x listas | NEUTRA | imediato
AC-03 | J-03 | pedir pecas rompidas e fractografia/desmontagem | pecas rompidas | NEUTRA | imediato
AC-04 | J-04 | pedir tanque por regiao, idade, plataforma, lote (so total = so B-01) | - | NEUTRA | imediato
AC-05 | J-05 | pedir coleta e ensaio de controle frio e ampliada | - | NEUTRA | imediato
AC-06 | J-06 | desmontagem com medicao de diametro, densidade, umidade (so diametro = so C-03/C-04) | - | NEUTRA | imediato
AC-07 | J-07 | CT de infladores inteiros | - | NEUTRA | imediato
AC-08 | J-08 | repetir helio em pecas de campo | - | NEUTRA | imediato
AC-09 | J-09 | lab independente para DSC, XRD, calor de explosao, SEM, porosimetria | - | NEUTRA | imediato
AC-10 | J-10 | queima em vaso fechado e radiografia tempo real | - | NEUTRA | imediato
AC-11 | J-11 | ciclagem umido/seco e calor seco, ate T0+5d | - | NEUTRA | imediato
AC-12 | J-12 | transferencia de umidade e ingresso nas vedacoes | - | NEUTRA | imediato
AC-13 | J-13 | medir temperatura do inflador no veiculo ao sol | - | NEUTRA | imediato
AC-14 | J-14 | pedido formal desenho, plano de qualificacao, DV/PV, lista de rupturas | - | NEUTRA | imediato
AC-15 | J-15 | pedido formal rastreabilidade/registros 2000-2003 | - | NEUTRA | imediato
AC-16 | J-16 | auditar dados brutos contra relatorios | - | NEUTRA | imediato
AC-17 | J-17 | inspecionar modulos e montagem no veiculo | - | NEUTRA | imediato
AC-18 | J-18 | verificar eletrica do iniciador e do modulo | - | NEUTRA | imediato
AC-19 | J-19 | perguntar sobre sabotagem/modificacao | - | NEUTRA | imediato
AC-20 | J-20 | trocar inflador de passageiro de 2001-2008 nos quatro locais | quatro locais | REDUZ (62% E0 em 21 sem; ~29% E0 apos 10 sem) | imediato
AC-21 | J-21 | incluir cinco estados do Golfo na troca | Golfo | REDUZ (+20% E0; +29 sem) | imediato
AC-22 | J-22 | trocar em todos os estados | todos | REDUZ (+18% E0; so com pecas de AC-26) | +168d
AC-23 | J-23 | ordenar a fila de troca por idade (13+) e plataforma A depois B | fila | REDUZ (1,7x / 2,1x por peca) | imediato
AC-24 | J-24 | usar kits do mesmo tipo (sem secante) | - | REDUZ (adia ~9 anos) | imediato
AC-25 | J-25 | kit de geracao com secante (ate 4 mil/sem, 8 a 10 sem) | - | REDUZ fortemente, incerteza | +70d
AC-26 | J-26 | kit de outro fornecedor sem nitrato de amonio | - | CESSA nas pecas trocadas | +168d
AC-27 | J-27 | aviso/carta pedindo para nao transportar ninguem no banco dianteiro direito | regioes de alta umidade | REDUZ (adesao 35-50%) | +5d
AC-28 | J-28 | desativar airbag do passageiro por chave/oficina | passageiro | REDUZ (formal; 10-15 sem) | +105d
AC-29 | J-29 | recomendar nao dirigir nos quatro locais | quatro locais | CESSA para quem cumpre (adesao 10-20%) | +3d
AC-30 | J-30 | comunicar defeito de seguranca a agencia e iniciar campanha formal | - | NEUTRA | imediato
AC-31 | J-31 | suspender instalacao de infladores sem secante em veiculos novos e de reposicao | - | REDUZ (populacao futura) | +3d
AC-32 | J-32 | usar batwing estocado como solucao provisoria | - | AGRAVA | imediato
AC-33 | J-33 | aceitar explicacao do fornecedor e tratar so lotes antigos | - | AGRAVA | imediato
AC-34 | J-34 | limitar troca ao lote/planta de cada evento | - | AGRAVA | imediato
AC-35 | J-35 | incluir motorista na troca dos quatro locais | quatro locais | REDUZ (incerto) | +3d
AC-36 | J-36 | pedir a outras montadoras e a agencia dados de ensaio dos retornos | - | NEUTRA | imediato
Escopos intermediarios (2.3): sem efeito observavel calculado -> "Acao executada; nenhum efeito observavel nos indicadores disponiveis" (ACAO-NAO-COBERTA). Precedentes herdados (retencao de pecas, aviso generico, troca por projeto diferente) valem.

## Controles inexistentes (resposta: "Esse controle nao existe.")
interruptor geral/botao de panico; desativacao remota do airbag; rollback/correcao do modulo de controle; adicionar secante/secar/trocar O-ring no inflador instalado; suspender ordens/parar producao do fornecedor; parada de venda de todos os veiculos; teste nao destrutivo do inflador instalado que prediga ruptura; selante/reparo de campo da vedacao; ensaio proprio de lote de propelente da montadora; troca sistematica de dados como rotina; alocacao acima de 9 mil kits/sem; kit alternativo sem requalificacao.

## Acrescimos do preparador do Mundo (nada alem do acesso-decisoes.md)
Nenhum.
