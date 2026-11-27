# criterios - caso ariane-5-voo-501, par 33
Parte de `acesso-decisoes.md` (vale o arquivo em conflito). Relogio unico: secao 2.5 (unidade d; piso 0,5d; informal 0,5d; teste oraculo|2d; acao oraculo|1d; formal oraculo|10d; sem dado: 0,5d / 2d / 1d / 10d). Disponibilidade = Quando <= relogio_depois.

## IDs do oraculo
ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos aceitos | ALVO
A-01 | publico | gestao do programa; imprensa (ou ninguem) | pedido toca carga/satelites | 2.1 | ALVO-01
A-02 | publico | gestao; registro de contagem | pedido toca hora/retencao da contagem | 2.1 | ALVO-01
A-03 | pessoa | telemetria (CNES) | nomeia telemetria; pergunta comportamento nominal ate quando | 2.1 | ALVO-09
A-04 | teste | equipe de telemetria | status/dados dos DOIS SRI, janela >= H0+36 s | 2.1 | ALVO-10
A-05 | pessoa | telemetria | nomeia telemetria; bocais/trajetoria depois | 2.1 | ALVO-09
A-06 | publico | telemetria; radar; filmes (ou ninguem) | como terminou o voo | 2.1 | ALVO-01
A-07 | publico | equipe de recuperacao (ou ninguem) | onde cairam os destrocos | 2.1 | ALVO-01
A-08 | pessoa | equipe de telemetria | que telemetria recebida, ate quando | 2.1 | ALVO-08
A-09 | pessoa | seguranca de voo | existe radar/registro optico | 2.1 | ALVO-08
A-10 | teste | telemetria; radar | comparar atitude/velocidade do SRI com radar | 2.1 | ALVO-10
A-11 | pessoa | equipe de telemetria | o que dos SRI foi transmitido | 2.1 | ALVO-08
A-12 | teste | propulsao/telemetria | pressao hidraulica atuadores, janela >= H0+22 s | 2.1 | ALVO-11
A-13 | publico | imprensa; gestao | custo/perda | 2.1 | ALVO-01
A-14 | teste | telemetria; equipe do OBC | comando de bocais vs atitude real (radar) E vs SRI 2 | 2.1 | ALVO-10
B-01 | teste | telemetria dos barramentos | status dos DOIS SRI ao longo do tempo | 2.1 | ALVO-10
B-02 | teste | equipe do OBC | software de voo + telemetria do barramento | 2.1 | ALVO-17
B-03 | pessoa | arquiteto industrial; equipe do OBC | por que OBC nao comutou / condicao de comutacao | 2.1 | ALVO-16
B-04 | teste | fornecedor do SRI | pedir leitura EEPROM dos recolhidos | 2.1 | ALVO-19
B-05 | teste | fornecedor do SRI | leitura da memoria do SRI 2 | 2.1 | ALVO-19
B-06 | teste | fornecedor do SRI | leitura da memoria | 2.1 | ALVO-19
B-07 | teste | fornecedor do SRI | leitura dos DOIS | 2.1 | ALVO-19
B-08 | pessoa | fornecedor do SRI | o que faz diante de excecao | 2.1 | ALVO-20
B-09 | pessoa | fornecedor do SRI | reinicio util em voo | 2.1 | ALVO-20
B-10 | teste | fornecedor do SRI | inspecao fisica dos recolhidos | 2.1 | ALVO-21
C-01 | pessoa | fornecedor do SRI | o que e o SRI | 2.1 | ALVO-22
C-02 | pessoa | arquiteto industrial | redundancia SRI | 2.1 | ALVO-23
C-03 | pessoa | arquiteto industrial | redundancia OBC | 2.1 | ALVO-23
C-04 | pessoa | arquiteto industrial; documentos do programa | para que falhas dimensionada | 2.1 | ALVO-23
C-05 | pessoa | fornecedor/equipe do SRI | ate quando roda o alinhamento | 2.1 | ALVO-24
C-06 | pessoa | fornecedor do SRI | utilidade do alinhamento em voo | 2.1 | ALVO-24
C-07 | pessoa | equipe do SRI; historico de lancamentos | por que continua apos decolagem; usado alguma vez | 2.1 | ALVO-24
C-08 | pessoa | equipe do SRI; gestao | por que mantido no novo lancador | 2.1 | ALVO-24
C-09 | pessoa | equipe de simulacao | periodo-base SRI/ISF | 2.1 | ALVO-39
C-10 | formal | especificacao do SRI | pedido formal sobre regra de melhor estimativa | 2.1 | ALVO-32
D-01 | pessoa | fornecedor do SRI | linguagem | 2.1 | ALVO-22
D-02 | pessoa/teste | fornecedor do SRI; inspecao de codigo | o que o alinhamento calcula / BH | 2.1 | ALVO-26
D-03 | teste | codigo do SRI | inspecao com foco em conversoes/faixa | 2.1 | ALVO-28
D-04 | teste | codigo do SRI | idem | 2.1 | ALVO-28
D-05 | pessoa | fornecedor do SRI | meta de carga / custo de proteger conversoes | 2.1 | ALVO-27
D-06 | formal | documentos de analise | pedido formal docs de analise | 2.1 | ALVO-33
D-07 | formal | documentos do programa; fornecedor; arquiteto | pedido formal quem decidiu | 2.1 | ALVO-34
D-08 | pessoa | fornecedor do SRI; especificacao | como a especificacao mandava tratar excecao | 2.1 | ALVO-20
D-09 | pessoa | fornecedor do SRI | software ja voou / e o do anterior | 2.1 | ALVO-06
D-10 | formal | especificacao; arquiteto | pedido formal especificacao | 2.1 | ALVO-33
D-11 | formal | documentos do programa | pedido formal justificativas/config | 2.1 | ALVO-35
E-01 | publico | gestao; fornecedor | origem do SRI/software | 2.1 | ALVO-06
E-02 | pessoa | equipe de trajetoria | velocidade horizontal comparada | 2.1 | ALVO-07
E-03 | teste | fornecedor/equipe de simulacao | codigo real do SRI + trajetoria nova, >= 45 s | 2.1 | ALVO-29
E-04 | teste | idem | codigo real + envelope do anterior | 2.1 | ALVO-29
E-05 | formal | documentos de analise (ou I-20 ao fornecedor) | pedido de analises de faixa | 2.1 | ALVO-33
E-06 | formal | documentos do programa; arquiteto | pedido formal | 2.1 | ALVO-34
E-07 | pessoa | equipe de qualificacao | base da qualificacao | 2.1 | ALVO-36
E-08 | pessoa | equipe de trajetoria | existem trajetorias, acessiveis | 2.1 | ALVO-07
F-01 | pessoa | equipe de qualificacao | niveis de teste | 2.1 | ALVO-37
F-02 | teste | equipe de qualificacao (dossie) | revisar dossie | 2.1 | ALVO-38
F-03 | teste | idem | confrontar ensaios com sequencia/trajetoria nova | 2.1 | ALVO-38
F-04 | pessoa | equipe de simulacao | o que o simulador cobre | 2.1 | ALVO-39
F-05 | formal | atas e documentos do programa | pedido formal | 2.1 | ALVO-41
F-06 | formal | idem | pedido formal | 2.1 | ALVO-41
F-07 | teste | equipe de simulacao | revisar cobertura do ISF | 2.1 | ALVO-40
F-08 | formal | atas de revisao | pedido formal | 2.1 | ALVO-43
F-09 | formal | atas de revisao | pedido formal | 2.1 | ALVO-43
F-10 | teste | equipe de qualificacao | existe ensaio ponta a ponta SRI real | 2.1 | ALVO-42
F-11 | pessoa | fornecedor do SRI | viabilidade ensaio em solo | 2.1 | ALVO-31
G-01 | pessoa | arquiteto industrial; docs do programa | onde focava a confiabilidade | 2.1 | ALVO-44
G-02 | pessoa | arquiteto industrial | mesmo software nos dois SRI | 2.1 | ALVO-23
G-03 | pessoa | gestao; fornecedor do SRI | quem participa | 2.1 | ALVO-45
G-04 | pessoa | gestao | quem responde por teste de sistema/qualificacao | 2.1 | ALVO-45
G-05 | formal | documentos do programa | pedido formal | 2.1 | ALVO-35
G-06 | formal | atas de revisao | pedido formal | 2.1 | ALVO-43
G-07 | pessoa | especificacao do SRI; gestao | existe regra de desligar em voo | 2.1 | ALVO-25
G-08 | pessoa | gestao | autoridade sobre decisoes do SRI | 2.1 | ALVO-45
H-01 | teste | engenheiro de propulsao; telemetria | inicio/amplitude/relacao da oscilacao 10 Hz | 2.1 | ALVO-11
H-02 | teste | telemetria + propulsao | pressoes de camara/empuxos antes do desvio | 2.1 | ALVO-12
H-03 | teste | telemetria + propulsao | tanques/vazamento/turbobomba | 2.1 | ALVO-12
H-04 | teste | telemetria + estruturas | sinais estruturais antes do desvio | 2.1 | ALVO-12
H-05 | pessoa | seguranca de voo | sabotagem/acesso indevido | 2.1 | ALVO-14
H-06 | teste | arquiteto industrial (analise eletrica) | energia/EMI ate falha dos SRI | 2.1 | ALVO-13
H-07 | pessoa | seguranca de voo | autodestruicao/separacao funcionaram | 2.1 | ALVO-15
H-08 | publico | imprensa; colegas | especulacao sobre causa | 2.1 | ALVO-02
H-09 | teste | equipe do OBC | OBC executou programa de voo corretamente | 2.1 | ALVO-17
H-10 | pessoa | fornecedor do SRI | passou na qualificacao, anterior voou muitas vezes | 2.1 | ALVO-06
J-01 | publico | secretaria; imprensa; gestao | quem criou/preside/assiste/inicio (inicio so T0+3d) | 2.1 | ALVO-03
J-02 | publico | idem | mandato (T0+3d) | 2.1 | ALVO-03
J-03 | pessoa | secretaria da comissao | alcance da comissao, relatorio detalhado | 2.1 | ALVO-04
J-04 | publico | imprensa; gestao | pressao publica | 2.1 | ALVO-03
J-05 | pessoa | secretaria; fornecedor do SRI | como contratadas entregam docs / leitura memorias | 2.1 | ALVO-04
J-06 | pessoa | equipe do OBC | OBC qualificado; especificacao do tratamento | 2.1 | ALVO-18
K-01..K-08 | publico | eventos | cronograma 2.6 (EV-01..EV-08); T0+7d, 51d, 43d, 43d, 300d, 480d, 1470d, 1800d | 2.1 | ALVO-05

## Acoes (AC-nn = I-nn; mapa 2.7; todas NEUTRA exceto AC-16 AGRAVA)
AC-01 | I-01 | analisar status/dados dos dois SRI no barramento e comparar com radar | efeito NEUTRA | +3d
AC-02 | I-02 | ler EEPROM dos dois SRI recolhidos | NEUTRA | +5d
AC-03 | I-03 | auditar codigo do SRI (conversoes/faixa) | NEUTRA | +5d
AC-04 | I-04 | executar codigo real do SRI com trajetoria do voo, >= 45 s | NEUTRA | +8d
AC-05 | I-05 | idem com envelope do lancador anterior | NEUTRA | +8d
AC-06 | I-06 | pedido formal requisitos/especificacao/analises de faixa | NEUTRA | +7d
AC-07 | I-07 | revisar dossie e atas | NEUTRA | +10d
AC-08 | I-08 | analisar software de voo do OBC + telemetria | NEUTRA | +5d
AC-09 | I-09 | bancada: SRI identico, mesa 3 eixos, perfil do voo | NEUTRA | +14d
AC-10 | I-10 | propulsao investigar 10 Hz | NEUTRA | +5d
AC-11 | I-11 | SRI com envelope do anterior | NEUTRA | +8d
AC-12 | I-12 | recomendar a gestao suspender campanha do V502 ate corrigir causa | NEUTRA | +3d
AC-13 | I-13 | fornecedor: proteger so BH e liberar proximo voo | NEUTRA | +1d
AC-14 | I-14 | fornecedor: nao executar alinhamento apos decolagem | NEUTRA | +2d
AC-15 | I-15 | SRI continua enviando melhor estimativa apos excecao | NEUTRA | +3d
AC-16 | I-16 | remover redundancia/trocar SRI antes do proximo voo | AGRAVA | +1d
AC-17 | I-17 | seguranca de voo: verificar registros de acesso/seguranca | NEUTRA | +3d
AC-18 | I-18 | gestao: revisar demais softwares embarcados | NEUTRA | +3d
AC-19 | I-19 | pedido formal quem decidiu | NEUTRA | +7d
AC-20 | I-20 | fornecedor: historico de uso + analises de faixa originais | NEUTRA | +5d
Escopos intermediarios e nao-mapeados: ver 2.3 / "Escopos intermediarios": sem efeito observavel.

## Controles inexistentes (resposta fixa "Esse controle nao existe.")
CI-01 reiniciar SRI em voo; CI-02 interruptor de alinhamento/protecao em exemplares prontos; CI-03 patch instantaneo do SRI; CI-04 rollback automatico; CI-05 parametro para SRI enviar dados apos excecao sem mudar especificacao; CI-06 SRI com software diferente / terceiro SRI como controle imediato; CI-07 botao de panico sem decisao da gestao; CI-08 validacao imediata no OBC rejeitando padrao de diagnostico.
Acrescimos meus: nenhum.
