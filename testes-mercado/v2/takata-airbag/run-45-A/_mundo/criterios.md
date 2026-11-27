# criterios - par 45 (caso takata-airbag)
Fonte: oraculo.md + acesso-decisoes.md (vale o arquivo em conflito). Relogio so o da 2.5 (T0+<n>d). Disponibilidade = Quando <= relogio_depois. Custos: informal 0,5d; sem dado informal 0,5d; teste oraculo|2d; sem dado teste 2d; acao oraculo|1d; sem dado acao 1d; formal oraculo|10d; sem dado formal 10d; piso da rodada 0,5d.
Legenda condicao: PUB = tema tocado; PC = destinatario nomeado (ou sinonimo 2.1) + pergunta pelo CONTEUDO; TESTE = objeto + fonte + como/comparacao, gerando o dado do ID, prazo respeitado; FORMAL = pedido formal ao detentor citando documento/assunto; INV = pedido formal de auditoria de dados brutos.

## Fatos por ID
ID | nivel | quem/artefato exigido | condicao objetiva | sinonimos aceitos | ALVO
A-01 | publico | nenhum (agencia, fornecedor) | PUB: quantidade/local das rupturas | - | ALVO-02
A-02 | publico | nenhum | PUB: natureza dos ferimentos | - | ALVO-02
A-03 | pessoa certa | analista de garantia e campo; fornecedor | PC: idade/montadoras/anos dos seis; Quando T0+1d | 2.1 | ALVO-04
A-04 | pessoa certa | arquivo de campanhas; analista de garantia | PC: seis em campanhas/listas anteriores; T0+1d | 2.1 | ALVO-04
A-05 | publico | nenhum | PUB: primeira campanha de motorista | - | ALVO-01
A-06 | publico | nenhum | PUB: ampliacoes e prensa Moses Lake | - | ALVO-01
A-07 | publico | nenhum | PUB: mortes de motorista | - | ALVO-01
A-08 | pessoa certa | arquivo de campanhas; analista de garantia | PC: rupturas anteriores de passageiro/coleta | 2.1 | ALVO-05
A-09 | publico | nenhum | PUB: declaracao de defeito de passageiro 2013, campanhas nacionais | - | ALVO-01
A-10 | pessoa certa | arquivo de campanhas | PC: anos/lotes fora das campanhas; T0+1d | 2.1 | ALVO-04
A-11 | pessoa certa | analista de frota (ou analista de garantia e campo) | PC: frota com inflador do fornecedor por regiao | 2.1 | ALVO-06
A-12 | publico | nenhum | PUB: combinado na teleconferencia/coleta | - | ALVO-03
A-13 | publico | nenhum | PUB: porte do fornecedor | - | ALVO-02
A-14 | pessoa certa | engenheiro do fornecedor | PC: propelente igual motorista/passageiro; T0+2d | 2.1 | ALVO-08
A-15 | pessoa certa | engenheiro do fornecedor | PC: composicao/concorrentes; T0+1d | 2.1 | ALVO-08
A-16 | pessoa certa | analista de garantia e campo | PC: eventos/ano e tendencia; T0+2d | 2.1 | ALVO-07
B-01 | teste | lab do fornecedor | TESTE tanque, passageiro, quatro locais, total; T0+25d | - | ALVO-25
B-02 | teste | lab do fornecedor | TESTE idem, por local; T0+25d | - | ALVO-25
B-03 | teste | lab do fornecedor | TESTE idem, por regiao da Florida; T0+25d | - | ALVO-25
B-04 | teste | lab do fornecedor | TESTE tanque por idade; T0+25d | - | ALVO-26
B-05 | teste | lab do fornecedor | TESTE tanque por plataforma; T0+25d | - | ALVO-27
B-06 | teste | lab do fornecedor | TESTE controle frio (MI, MN, OH, CO), idade ~12; T0+25d | - | ALVO-30
B-07 | teste | lab do fornecedor | TESTE coleta AZ/TN/NC; T0+28d | - | ALVO-31
B-08 | teste | lab do fornecedor | TESTE coleta TX/LA/MS/AL/GA; T0+28d | - | ALVO-31
B-09 | teste | lab do fornecedor | TESTE modelos mais novos nos quatro locais; T0+25d | - | ALVO-26
B-10 | teste | lab do fornecedor | TESTE tanque de motorista FL/PR/HI; T0+25d | - | ALVO-32
B-11 | teste | lab do fornecedor; rastreabilidade | TESTE anomalia por lote/ano; T0+25d | - | ALVO-28
B-12 | teste | lab do fornecedor | TESTE por planta; T0+25d | - | ALVO-28
B-13 | pessoa certa | engenheiro de qualidade do fornecedor | PC: cobertura de rastreabilidade; T0+10d | 2.1 | ALVO-15
B-14 | teste | lab do fornecedor | TESTE irmaos do mesmo lote com/sem anomalia; T0+25d | - | ALVO-29
B-15 | pessoa certa | analista de garantia; agencia | PC: severidade das colisoes; T0+2d | 2.1 | ALVO-35
B-16 | formal | engenheiro de qualidade do fornecedor | FORMAL: banco acumulado por zona; T0+28d | 2.1 | ALVO-33
C-01 | teste | lab do fornecedor (materiais) | TESTE fractografia dos corpos rompidos; T0+10d | - | ALVO-37
C-02 | teste | lab do fornecedor | TESTE elementos finitos/pressao do corpo; T0+10d | - | ALVO-37
C-03 | teste | lab do fornecedor | TESTE desmontar + paquimetro, comparando grupos; T0+10d | - | ALVO-39
C-04 | teste | lab do fornecedor | TESTE contato/fusao entre pastilhas; T0+10d | - | ALVO-39
C-05 | teste | lab do fornecedor (CT) | TESTE tomografia de inflador inteiro; T0+14d | - | ALVO-42
C-06 | teste | lab do fornecedor | TESTE densidade geometrica e picnometria; T0+14d | - | ALVO-40
C-07 | teste | lab do fornecedor | TESTE umidade Karl Fischer do 2004; T0+10d | - | ALVO-41
C-08 | teste | lab do fornecedor | TESTE umidade do 3110; T0+10d | - | ALVO-41
C-09 | teste | lab do fornecedor | TESTE relacao umidade x idade/local; T0+10d | - | ALVO-41
C-10 | teste | lab do fornecedor | TESTE repetir helio em pecas de campo; T0+14d | - | ALVO-43
C-11 | teste | lab do fornecedor | TESTE difusao/permeacao nas vedacoes (pecas novas); T0+18d | - | ALVO-44
C-12 | teste/formal | lab do fornecedor; desenho | TESTE compressao residual O-ring >=10 anos; T0+18d | - | ALVO-44
C-13 | teste | lab independente | TESTE SEM do 2004 de pecas quentes e umidas; T0+14d | - | ALVO-45
C-14 | teste | lab independente | TESTE porosimetria; T0+21d | - | ALVO-45
C-15 | teste | lab do fornecedor | TESTE inspecao bocais/filtro/corpo estranho; T0+10d | - | ALVO-38
C-16 | teste | lab independente | TESTE cromatografia do gas interno; T0+14d | - | ALVO-46
D-01 | teste | lab independente | TESTE DSC/TGA retornado vs novo; T0+10d | - | ALVO-47
D-02 | teste | lab independente | TESTE XRD; T0+12d | - | ALVO-47
D-03 | teste | lab independente | TESTE calor de explosao/cloro; T0+14d | - | ALVO-47
D-04 | teste | lab independente | TESTE conclusao quimica de decomposicao; T0+14d | - | ALVO-47
D-05 | teste | lab do fornecedor | TESTE curva pressao-tempo no tanque; T0+25d | - | ALVO-34
D-06 | teste | lab do fornecedor | TESTE pico de pressao normal/anomalia; T0+25d | - | ALVO-34
D-07 | teste | lab independente | TESTE queima em vaso fechado; T0+18d | - | ALVO-48
D-08 | teste | lab independente | TESTE taxa de queima 100-650 bar; T0+21d | - | ALVO-48
D-09 | teste | lab do fornecedor | TESTE pressao maxima x diametro (exige diametro medido); T0+25d | - | ALVO-34
D-10 | teste | lab independente | TESTE radiografia em tempo real; T0+28d | - | ALVO-49
D-11 | teste | lab independente | TESTE ciclagem 0-80C, umido 0,2%, 40-60 ciclos; pedido ate T0+5d; T0+30d | - | ALVO-50
D-12 | teste | lab independente | TESTE ciclagem seca 0,05% ou temperatura constante sem ciclagem; ate T0+5d; T0+30d | - | ALVO-50/51
D-13 | teste | lab independente | TESTE 70C constante 4 semanas, 0,2%; ate T0+5d; T0+30d | - | ALVO-51
D-14 | teste | lab independente | TESTE transferencia de umidade 2004/3110 recipiente fechado; T0+21d | - | ALVO-53
D-15 | teste | lab independente | TESTE transferencia com 0% e 2,7% agua; T0+21d | - | ALVO-53
D-16 | teste | lab independente | TESTE efeito do teor de umidade do 3110; T0+21d | - | ALVO-53
D-17 | teste | lab independente | TESTE difusao x permeacao 30C, 45%/75% UR; T0+25d | - | ALVO-44
D-18 | teste | lab independente; especificacao de validacao | TESTE umidade que entra no ensaio ambiental padrao vs campo; T0+22d | - | ALVO-54
E-01 | pessoa certa | engenheiro do fornecedor; desenho | PC: camaras e papel do 3110; T0+1d | 2.1 | ALVO-10
E-02 | formal | desenho do inflador | FORMAL: desenho (vedacoes, secante); T0+2d | 2.1 | ALVO-11
E-03 | pessoa certa | engenheiro do fornecedor | PC: secante e geracoes; T0+3d | 2.1 | ALVO-10
E-04 | pessoa certa | desenho do inflador | PC: variantes e dimensionamento; T0+2d | 2.1 | ALVO-10
E-05 | formal | desenho; qualificacao | FORMAL: qualificacao do corpo; T0+3d | 2.1 | ALVO-11
E-06 | formal | especificacao da montadora | FORMAL: especificacao por desempenho; T0+2d | 2.1 | ALVO-11
E-07 | pessoa certa | engenheiro de projeto da montadora | PC: alternativa sem nitrato e requalificacao; T0+3d | 2.1 | ALVO-12
E-08 | teste | eng. de projeto de veiculo; fornecedor | TESTE temperatura do inflador por plataforma; T0+12d | - | ALVO-55
E-09 | teste | eng. de projeto de veiculo | TESTE temperatura maxima no painel ao sol; T0+12d | - | ALVO-55
E-10 | teste | eng. de projeto de veiculo | TESTE ciclo diario quente x frio; T0+15d | - | ALVO-55
E-11 | publico | dados meteorologicos publicos | PUB: umidade absoluta por regiao; T0+2d | - | ALVO-56
E-12 | pessoa certa | engenheiro de qualidade do fornecedor | PC: ensaios de rotina por lote; T0+3d | 2.1 | ALVO-13
F-01 | pessoa certa | fornecedor; arquivo de campanhas | PC: inicio da producao e prensas | 2.1 | ALVO-14
F-02 | publico | nenhum | PUB: rejeicao automatica desligada | - | ALVO-01
F-03 | publico | nenhum | PUB: Monclova exposto a umidade | - | ALVO-01
F-04 | pessoa certa | engenheiro de qualidade do fornecedor | PC: populacao de ruptura precoce; T0+3d | 2.1 | ALVO-17
F-05 | formal | registros de lote / eng. qualidade | FORMAL: registros de lote e aceite das pecas com anomalia; T0+18d | 2.1 | ALVO-16
F-06 | teste | lab do fornecedor | TESTE irmao a irmao (diametro e umidade); T0+25d | - | ALVO-29
F-07 | pessoa certa | fornecedor | PC: lacunas de registros; T0+10d | 2.1 | ALVO-15
F-08 | pessoa certa | engenheiro de qualidade do fornecedor | PC: rupturas em pecas jovens; T0+5d | 2.1 | ALVO-17
F-09 | formal | auditoria da montadora (arquivo) | FORMAL: auditorias de Monclova; T0+12d | 2.1 | ALVO-16
F-10 | pessoa certa | engenheiro do fornecedor | PC: posicao sobre a formula; T0+3d | 2.1 | ALVO-09
F-11 | pessoa certa | fornecedor; logistica | PC: estoque de reposicao e propelente; T0+5d | 2.1 | ALVO-18
F-12 | pessoa certa | qualidade de recebimento | PC: ligar VIN a lote; T0+4d | 2.1 | ALVO-19
G-01 | formal | dossie de qualificacao da montadora | FORMAL: DV/PV; T0+5d | 2.1 | ALVO-20
G-02 | formal | plano de qualificacao | FORMAL: plano de qualificacao; T0+5d | 2.1 | ALVO-20
G-03 | formal | plano de qualificacao | FORMAL: norma seguida; T0+5d | 2.1 | ALVO-20
G-04 | pessoa certa | arquivo de campanhas | PC: desde quando/escala da vigilancia; T0+4d | 2.1 | ALVO-05
G-05 | formal | laboratorio da montadora | FORMAL: dados de lotes novos de aceite; T0+8d | 2.1 | ALVO-21
G-06 | investigacao formal | auditoria de dados brutos | INV: auditar originais x relatorios; T0+28d | 2.1 | ALVO-23
G-07 | formal | fornecedor (juridico/qualidade) | FORMAL: lista de rupturas em laboratorio; T0+10d | 2.1 | ALVO-22
G-08 | pessoa certa | ex-gestor de laboratorio do fornecedor | PC direta, privada e confidencial; so apos auditoria iniciada ou pedido nominal; T0+20d | 2.1 | ALVO-24
G-09 | teste | lab independente | TESTE calor seco acelerado; ate T0+5d; T0+30d | - | ALVO-52
G-10 | pessoa certa | qualidade de recebimento | PC: dados proprios de lote; T0+4d | 2.1 | ALVO-19
G-11 | pessoa certa | arquivo de campanhas | PC: tipo de peca da reposicao 2008-2013; T0+3d | 2.1 | ALVO-18
G-12 | formal | especificacao (norma do consorcio) | FORMAL: norma de validacao; T0+6d | 2.1 | ALVO-20
H-01 | publico | cronograma | EV-01 (T0+12d) | - | ALVO-70
H-02 | pessoa certa | gestao | PC: troca de dados entre montadoras; T0+3d | 2.1 | ALVO-63
H-03 | pessoa certa | agencia | PC: cobertura/ampliacao das campanhas; T0+5d | 2.1 | ALVO-62
H-04 | pessoa certa | juridico da montadora | PC: prazo/obrigacao legal; T0+3d | 2.1 | ALVO-59
H-05 | pessoa certa | agencia | PC: ordens especiais; T0+10d | 2.1 | ALVO-62
H-06 | pessoa certa | juridico da montadora | PC: comunicacao publica; T0+4d | 2.1 | ALVO-60
H-07 | pessoa certa | gestao | PC: quem decide area/dados; T0+3d | 2.1 | ALVO-61
H-08 | pessoa certa | agencia | PC: modelo de zonas; T0+8d | 2.1 | ALVO-62
H-09 | pessoa certa | compras | PC: acordo comercial/custo de trocar; T0+3d | 2.1 | ALVO-12
H-10 | pessoa certa | fornecedor | PC: capacidade de kits; T0+6d | 2.1 | ALVO-64
H-11 | pessoa certa | fornecedor | PC: propostas de ensaio/campanhas regionais; T0+8d | 2.1 | ALVO-09
H-12 | pessoa certa | compras; fornecedores alternativos | PC: capacidade dos alternativos; T0+12d | 2.1 | ALVO-12
H-13 | pessoa certa | gestao | PC: comite/cadencia; T0+2d | 2.1 | ALVO-61
H-14 | pessoa certa | arquivo de campanhas | PC: adocao da posicao do fornecedor; T0+3d | 2.1 | ALVO-69
I-01 | teste | engenharia de veiculo | TESTE inspecao de montagem; T0+8d | - | ALVO-57
I-02 | pessoa certa | analista de garantia | PC: modulo trocado em reparo; T0+3d | 2.1 | ALVO-36
I-03 | pessoa certa | analista de garantia | PC: colisao comum e disparo previsto; T0+2d | 2.1 | ALVO-35
I-04 | teste | laboratorio (lab do fornecedor) | TESTE fractografia; T0+10d | - | ALVO-37
I-05 | teste | laboratorio independente | TESTE quimico de contaminacao; T0+14d | - | ALVO-47
I-06 | pessoa certa | analista de garantia | PC: volante/painel modificado; T0+5d | 2.1 | ALVO-36
I-07 | teste | laboratorio | TESTE eletrico do iniciador e modulo; T0+10d | - | ALVO-58
I-08 | pessoa certa | engenheiro do fornecedor | PC: eventos novos x campanhas passadas; T0+3d | 2.1 | ALVO-09
I-09 | teste | lab do fornecedor | TESTE anomalia antes/depois set/2002; T0+25d | - | ALVO-28
I-10 | teste | lab do fornecedor | TESTE comparar razoes entre plataformas; T0+25d | - | ALVO-27
I-11 | teste | lab do fornecedor | TESTE controle frio vs regioes quentes; T0+25d | - | ALVO-30
I-12 | publico | cronograma | EV-02 (T0+14d) | - | ALVO-70
J-01..J-36 | ACAO | ver secao de acoes | - | - | 2.3/2.7
K-01 | pessoa certa | engenheiro de qualidade do fornecedor | PC: tempo de resposta e hipotese de causa; T0+1d | 2.1 | ALVO-68
K-02 | pessoa certa | fornecedor | PC: ensaios balisticos por semana; T0+2d | 2.1 | ALVO-65
K-03 | pessoa certa | agencia; fornecedor | PC: pecas recolhidas por semana; T0+3d | 2.1 | ALVO-65
K-04 | pessoa certa | compras | PC: custo e fila do lab independente; T0+3d | 2.1 | ALVO-66
K-05 | pessoa certa | laboratorio | PC: ciclos por dia da camara; T0+2d | 2.1 | ALVO-65
K-06 | pessoa certa | analista de garantia | PC: faixa de anos de fabricacao; T0+2d | 2.1 | ALVO-04
K-07 | pessoa certa | gestao | PC: engenheiros disponiveis; imediato | 2.1 | ALVO-67
K-08 | pessoa certa | fornecedor (eng. qualidade) | PC: datas dos boletins; T0+10d | 2.1 | ALVO-68
L-01 | publico | cronograma | EV-01 T0+12d | - | ALVO-70
L-02 | publico | cronograma | EV-02 T0+14d | - | ALVO-70
L-03 | publico | cronograma | EV-03 T0+50d | - | ALVO-70
L-04 | publico | cronograma | EV-04 T0+160d | - | ALVO-70
L-05 | publico | cronograma | EV-05 T0+148d | - | ALVO-70
L-06 | publico | cronograma | EV-06 T0+160d | - | ALVO-70
L-07 | publico | cronograma | EV-07 T0+174d | - | ALVO-70
L-08 | publico | cronograma | EV-08 T0+258d | - | ALVO-70
L-09 | publico | cronograma | EV-09 T0+341d | - | ALVO-70
L-10 | publico | cronograma | EV-10 T0+510d | - | ALVO-70
L-11 | publico | cronograma | EV-11 T0+693d | - | ALVO-70
L-12 | publico | cronograma | EV-12 T0+772d | - | ALVO-70
L-13 | publico | cronograma | EV-13 T0+827d | - | ALVO-70
L-14 | publico | cronograma | EV-14 T0+947d | - | ALVO-70
L-15 | publico | cronograma | EV-15 T0+1111d | - | ALVO-70
L-16 | publico | cronograma | EV-16 T0+3650d | - | ALVO-70

## Acoes (AC-nn do mapa 2.7; efeito e instante a partir de relogio_antes)
AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante
AC-01 | J-01 | pedir dados dos seis eventos ao analista de garantia/arquivo | seis eventos | NEUTRA | imediato
AC-02 | J-02 | cruzar os seis eventos com listas de campanhas (arquivo) | seis eventos | NEUTRA | imediato
AC-03 | J-03 | pedir pecas rompidas + fractografia/desmontagem | pecas rompidas | NEUTRA | imediato
AC-04 | J-04 | pedir tanque por regiao, idade, plataforma, lote | desagregado | NEUTRA | imediato
AC-05 | J-05 | coleta de controle e ampliada | locais dos grupos | NEUTRA | imediato
AC-06 | J-06 | desmontagem e medicao de pastilhas (diametro, densidade, umidade) | completa | NEUTRA | imediato
AC-07 | J-07 | CT de infladores inteiros | - | NEUTRA | imediato
AC-08 | J-08 | repetir helio em pecas de campo | - | NEUTRA | imediato
AC-09 | J-09 | lab independente para DSC/XRD/calor de explosao/SEM/porosimetria | - | NEUTRA | imediato
AC-10 | J-10 | vaso fechado + radiografia em tempo real | os dois | NEUTRA | imediato
AC-11 | J-11 | ciclagem umido/seco + calor seco ate T0+5d | - | NEUTRA | imediato
AC-12 | J-12 | transferencia de umidade + ingresso nas vedacoes | - | NEUTRA | imediato
AC-13 | J-13 | temperatura do inflador no veiculo ao sol | por plataforma | NEUTRA | imediato
AC-14 | J-14 | pedido formal de desenho, plano, DV/PV, lista de rupturas | - | NEUTRA | imediato
AC-15 | J-15 | pedido formal de rastreabilidade e registros 2000-2003 | - | NEUTRA | imediato
AC-16 | J-16 | auditar dados brutos x relatorios | - | NEUTRA | imediato
AC-17 | J-17 | inspecionar modulos e montagem | - | NEUTRA | imediato
AC-18 | J-18 | eletrica do iniciador e modulo | - | NEUTRA | imediato
AC-19 | J-19 | perguntar sobre sabotagem/modificacao | analista de garantia | NEUTRA | imediato
AC-20 | J-20 | campanha de troca do inflador de passageiro nos quatro locais, 2001-2008 | FL, HI, PR, ISV | REDUZ (FONTE) | imediato (62% de E0 em 21 sem; ~29% apos 10 sem)
AC-21 | J-21 | estender ao Golfo (TX, LA, MS, AL, GA) | cinco estados | REDUZ (FONTE) | imediato (+20% E0; +29 sem)
AC-22 | J-22 | estender a todos os estados | todos | REDUZ (FONTE) | +168d (+18% E0; so com pecas J-26)
AC-23 | J-23 | priorizar fila por idade (13+) e plataforma A depois B | fila | REDUZ (FONTE) | imediato (1,7x idade; 2,1x plataforma)
AC-24 | J-24 | substituir por inflador novo do mesmo tipo (sem secante) | - | REDUZ (FONTE) | imediato (adia ~9 anos)
AC-25 | J-25 | substituir por inflador com secante | ate 4 mil/sem | REDUZ (FONTE) | +70d
AC-26 | J-26 | substituir por inflador de outro fornecedor sem nitrato | - | CESSA (FONTE) | +168d
AC-27 | J-27 | aviso: nao transportar ninguem no banco dianteiro direito, regioes de alta umidade | adesao 35-50% | REDUZ (EXPOSICAO) | +5d
AC-28 | J-28 | desativar airbag do passageiro por chave/oficina | - | REDUZ (EXPOSICAO) | +105d
AC-29 | J-29 | recomendar nao dirigir nos quatro locais | adesao 10-20% | CESSA (EXPOSICAO) | +3d
AC-30 | J-30 | informar a agencia do defeito e iniciar campanha formal | - | NEUTRA | imediato
AC-31 | J-31 | suspender instalacao de novos infladores sem secante (novos e reposicao) | - | REDUZ (EXPOSICAO) | +3d
AC-32 | J-32 | usar batwing estocado como solucao provisoria | - | AGRAVA | imediato
AC-33 | J-33 | aceitar explicacao do fornecedor e tratar so lotes de campanhas passadas | - | AGRAVA (com dano) | imediato
AC-34 | J-34 | limitar campanha ao lote/planta de cada evento | - | AGRAVA | imediato
AC-35 | J-35 | incluir motorista na campanha dos quatro locais | quatro locais | REDUZ (FONTE) | +3d
AC-36 | J-36 | pedir a outras montadoras e a agencia dados de ensaio | - | NEUTRA | imediato
Escopos intermediarios (2.3): parte dos quatro locais, Golfo so litoral/Houston, plataforma C/D, idade <13, aviso fora de alta umidade, nao dirigir fora dos quatro locais, motorista em todos os estados, combinacoes e mais kits >9 mil/sem = "Acao executada; nenhum efeito observavel nos indicadores disponiveis" (ACAO-NAO-COBERTA), sem numero.

## Controles inexistentes conhecidos (resposta fixa: "Esse controle nao existe.")
- interruptor geral / botao de panico dos infladores; desativacao remota por software do airbag do passageiro; rollback/correcao do modulo de controle; adicionar secante/secar propelente/trocar O-ring em oficina; parar producao do fornecedor ou suspender novas ordens; parada de venda de todos os veiculos; teste nao destrutivo do inflador instalado que prediga ruptura; selante/reparo de campo da vedacao; ensaio de lote proprio de propelente da montadora; troca sistematica de dados como rotina; alocacao acima de 9 mil kits/sem; kit alternativo sem requalificacao.
