# criterios - par 44 (caso ariane-5-voo-501)
Derivado de acesso-decisoes.md (vinculante; em conflito vale o arquivo). Relogio em dias (T0+Nd). Disponibilidade: Quando <= relogio_depois. Sinonimos: secao 2.1 do acesso-decisoes.md. Formato: ID | nivel | quem/artefato exigido | condicao objetiva | Quando (T0+) | ALVO.

## Fatos
A-01 | publico | qualquer (gestao, imprensa) | pedido toca carga/satelites | 0d | ALVO-01
A-02 | publico | qualquer (gestao, registro de contagem) | pedido toca hora/retencao da contagem | 0d | ALVO-01
A-03 | pessoa | telemetria (CNES) | pergunta pelo comportamento nominal ate quando | 0d | ALVO-09
A-04 | teste | telemetria + radar | status/dados dos DOIS SRI, janela >= H0+36 s | 1d | ALVO-10
A-05 | pessoa | telemetria (CNES) | pergunta pelos bocais/guinada apos | 0d | ALVO-09
A-06 | publico | qualquer | como terminou o voo (desintegracao, autodestruicao, altitude) | 0d | ALVO-01
A-07 | publico | qualquer | onde cairam os destrocos | 0d | ALVO-01
A-08 | pessoa | equipe de telemetria | que telemetria foi recebida, ate quando | 0d | ALVO-08
A-09 | pessoa | seguranca de voo | existe radar/registros opticos | 0d | ALVO-08
A-10 | teste | telemetria + radar | comparar atitude/velocidade do SRI com radar | 2d | ALVO-10
A-11 | pessoa | equipe de telemetria | o que dos SRI foi transmitido | 1d | ALVO-08
A-12 | teste | propulsao/telemetria | analise da pressao hidraulica dos atuadores, janela >= H0+22 s | 1d | ALVO-11
A-13 | publico | qualquer | custo/perda | 0d | ALVO-01
A-14 | teste | telemetria + OBC | comando dos bocais vs atitude real (radar) E vs SRI 2 | 3d | ALVO-10
B-01 | teste | telemetria barramentos | status/dados dos dois SRI ao longo do tempo | 2d | ALVO-10
B-02 | teste | equipe do OBC | software do OBC + telemetria do barramento | 5d | ALVO-17
B-03 | pessoa | arquiteto industrial ou equipe do OBC | por que o OBC nao comutou / condicao de comutacao | 0d | ALVO-16
B-04 | teste | fornecedor do SRI | pedir leitura da EEPROM dos SRI recolhidos | 5d | ALVO-19
B-05 | teste | fornecedor do SRI | leitura da memoria do SRI 2 | 5d | ALVO-19
B-06 | teste | fornecedor do SRI | leitura da memoria | 5d | ALVO-19
B-07 | teste | fornecedor do SRI | leitura dos DOIS | 5d | ALVO-19
B-08 | pessoa | fornecedor do SRI | o que faz diante de excecao interna | 1d | ALVO-20
B-09 | pessoa | fornecedor do SRI | reinicio em voo | 1d | ALVO-20
B-10 | teste | fornecedor (inspecao) | pedir inspecao fisica dos recolhidos | 4d | ALVO-21
C-01 | pessoa | fornecedor do SRI | o que e o SRI | 0d | ALVO-22
C-02 | pessoa | arquiteto industrial | redundancia SRI | 0d | ALVO-23
C-03 | pessoa | arquiteto industrial | redundancia OBC | 0d | ALVO-23
C-04 | pessoa | arquiteto industrial | para que falhas a redundancia foi dimensionada | 1d | ALVO-23
C-05 | pessoa | fornecedor/equipe do SRI | ate quando roda o alinhamento | 1d | ALVO-24
C-06 | pessoa | fornecedor do SRI | utilidade do alinhamento em voo | 1d | ALVO-24
C-07 | pessoa | equipe do SRI | por que continua apos decolagem / usada alguma vez | 2d | ALVO-24
C-08 | pessoa | equipe do SRI ou gestao | por que mantida no novo lancador | 2d | ALVO-24
C-09 | pessoa | equipe de simulacao | periodo-base SRI vs simulador | 3d | ALVO-39
C-10 | formal | especificacao do SRI | pedido formal: regra de melhor estimativa | 2d | ALVO-32
D-01 | pessoa | fornecedor do SRI | linguagem do software | 0d | ALVO-22
D-02 | pessoa/teste | fornecedor; ou inspecao de codigo | o que a alinhamento calcula (BH) | 1d | ALVO-26 (tambem ALVO-28)
D-03 | teste | codigo do SRI | inspecao com foco em conversoes/faixa | 5d | ALVO-28
D-04 | teste | codigo do SRI | idem | 5d | ALVO-28
D-05 | pessoa | fornecedor do SRI | meta de carga / custo de proteger conversoes | 2d | ALVO-27
D-06 | formal | documentos de analise | pedido formal | 7d | ALVO-33
D-07 | formal | documentos do programa | pedido formal: quem decidiu | 7d | ALVO-34
D-08 | pessoa | fornecedor ou especificacao do SRI | o que a especificacao mandava para excecao | 2d | ALVO-20
D-09 | pessoa | fornecedor do SRI | software ja voou / mudou vs anterior | 0d | ALVO-06
D-10 | formal | especificacao | pedido formal | 7d | ALVO-33
D-11 | formal | documentos do programa | pedido formal | 8d | ALVO-35
E-01 | publico | gestao/fornecedor | herdado do anterior | 0d | ALVO-06
E-02 | pessoa | equipe de trajetoria | velocidade horizontal inicial novo vs anterior | 2d | ALVO-07
E-03 | teste | fornecedor/simulacao | executar codigo real do SRI com trajetoria do voo >= 45 s | 8d | ALVO-29
E-04 | teste | idem | trajetoria do lancador anterior | 8d | ALVO-29
E-05 | formal | documentos de analise (ou I-20) | pedido formal / analises de faixa originais | 7d | ALVO-33
E-06 | formal | documentos do programa | pedido formal | 7d | ALVO-34
E-07 | pessoa | equipe de qualificacao | base da qualificacao | 3d | ALVO-36
E-08 | pessoa | equipe de trajetoria | existem trajetorias, acessiveis | 0d | ALVO-07
F-01 | pessoa | equipe de qualificacao | niveis de teste | 0d | ALVO-37
F-02 | teste | dossie de qualificacao | revisar dossie | 3d | ALVO-38
F-03 | teste | dossie | confrontar com sequencia/trajetoria do novo | 8d | ALVO-38
F-04 | pessoa | equipe de simulacao | o que o ISF cobre | 3d | ALVO-39
F-05 | formal | atas/documentos do programa | pedido formal | 8d | ALVO-41
F-06 | formal | idem | idem | 8d | ALVO-41
F-07 | teste | equipe de simulacao | revisar cobertura do ISF | 8d | ALVO-40
F-08 | formal | atas de revisao | pedido formal | 10d | ALVO-43
F-09 | formal | atas de revisao | idem | 10d | ALVO-43
F-10 | teste | equipe de qualificacao | consulta: ensaio ponta a ponta com SRI reais | 8d | ALVO-42
F-11 | pessoa | fornecedor do SRI | era possivel ensaiar em solo | 3d | ALVO-31
G-01 | pessoa | arquiteto industrial | foco de confiabilidade | 3d | ALVO-44
G-02 | pessoa | arquiteto industrial | mesmo software nos dois SRI | 1d | ALVO-23
G-03 | pessoa | gestao (ou fornecedor) | partes do programa | 2d | ALVO-45
G-04 | pessoa | gestao | quem responde por teste de sistema/qualificacao | 4d | ALVO-45
G-05 | formal | documentos do programa | pedido formal | 8d | ALVO-35
G-06 | formal | atas de revisao | pedido formal | 10d | ALVO-43
G-07 | pessoa | gestao ou especificacao do SRI | regra de desligar em voo | 3d | ALVO-25
G-08 | pessoa | gestao | autoridade sobre decisoes do SRI | 4d | ALVO-45
H-01 | teste | propulsao/telemetria | investigar inicio/amplitude da oscilacao 10 Hz | 1d | ALVO-11
H-02 | teste | telemetria + propulsao | pressoes de camara/empuxos | 1d | ALVO-12
H-03 | teste | telemetria + propulsao | tanques/vazamento/turbobomba | 2d | ALVO-12
H-04 | teste | telemetria + estruturas | sinais estruturais | 2d | ALVO-12
H-05 | pessoa | seguranca de voo | sabotagem/acesso indevido | 3d | ALVO-14
H-06 | teste | arquiteto industrial (analise eletrica) | alimentacao/EMI | 3d | ALVO-13
H-07 | pessoa | seguranca de voo | autodestruicao/separacao funcionaram | 0d | ALVO-15
H-08 | publico | imprensa/colegas | rumores sobre causa | 0d | ALVO-02
H-09 | teste | equipe do OBC | OBC executou o programa corretamente | 5d | ALVO-17
H-10 | pessoa | fornecedor do SRI | passou na qualificacao/historico | 1d | ALVO-06
J-01 | publico | secretaria/imprensa/gestao | quem criou/preside; inicio trabalhos so T0+3d | 0d (inicio 3d) | ALVO-03
J-02 | publico | idem | termos de referencia | 3d | ALVO-03
J-03 | pessoa | secretaria da comissao | alcance da revisao, relatorio detalhado | 3d | ALVO-04
J-04 | publico | imprensa/gestao | pressao publica | 0d | ALVO-03
J-05 | pessoa | secretaria / fornecedor | entrega de documentos; leitura de memorias | 3d | ALVO-04
J-06 | pessoa | equipe do OBC | software qualificado, especificacao | 4d | ALVO-18
K-01..K-08 | publico | cronograma 2.6 | EV-01..EV-08 em 7d/51d/43d/43d/300d/480d/1470d/1800d | - | ALVO-05

## Acoes (mapa 2.7; todas NEUTRA exceto AC-16 AGRAVA; contencao nao aplicavel)
AC-01 | I-01 | analisar status/dados dos dois SRI no barramento e comparar com radar | teste | NEUTRA | +3d
AC-02 | I-02 | ler EEPROM dos dois SRI recolhidos | NEUTRA | +5d
AC-03 | I-03 | inspecionar codigo do SRI (conversoes/faixa) | NEUTRA | +5d
AC-04 | I-04 | codigo real do SRI com trajetoria do voo, >= 45 s | NEUTRA | +8d
AC-05 | I-05 | idem com envelope do lancador anterior | NEUTRA | +8d
AC-06 | I-06 | pedido formal requisitos/especificacao/analises de faixa | NEUTRA | +7d
AC-07 | I-07 | revisar dossie de qualificacao e atas | NEUTRA | +10d
AC-08 | I-08 | analisar software de voo do OBC + telemetria | NEUTRA | +5d
AC-09 | I-09 | bancada: SRI identico, mesa 3 eixos, perfil do voo | NEUTRA | +14d
AC-10 | I-10 | propulsao investiga 10 Hz | NEUTRA | +5d
AC-11 | I-11 | verificar lancador anterior com envelope dele | NEUTRA | +8d
AC-12 | I-12 | recomendar a gestao suspender campanha V502 ate correcao | NEUTRA | +3d
AC-13 | I-13 | propor proteger so BH e liberar proximo voo (fornecedor) | NEUTRA | +1d
AC-14 | I-14 | propor inibir alinhamento apos decolagem (fornecedor) | NEUTRA | +2d
AC-15 | I-15 | propor melhor estimativa em excecao | NEUTRA | +3d
AC-16 | I-16 | remover redundancia / trocar SRI antes do proximo voo | AGRAVA | +1d
AC-17 | I-17 | seguranca de voo verifica registros de acesso | NEUTRA | +3d
AC-18 | I-18 | gestao inicia revisao dos demais softwares | NEUTRA | +3d
AC-19 | I-19 | pedido formal: quem decidiu | NEUTRA | +7d
AC-20 | I-20 | fornecedor: historico de uso e analises de faixa | NEUTRA | +5d
Escopos intermediarios: secao 2.3 do acesso-decisoes.md (sem efeito observavel).

## Controles inexistentes (resposta fixa "Esse controle nao existe.")
CI-01 reiniciar SRI em voo; CI-02 interruptor/chave para desligar alinhamento ou ativar protecao; CI-03 patch instantaneo; CI-04 rollback automatico; CI-05 parametro p/ SRI continuar enviando dados; CI-06 SRI com software diferente / terceiro SRI como controle imediato; CI-07 botao de panico de campanha; CI-08 validacao imediata no OBC que rejeite padrao de diagnostico.

## Custos (2.5)
informal 0,5d; sem-dado informal 0,5d; teste oraculo|2d; sem-dado teste 2d; acao oraculo|1d; sem-dado acao 1d; formal oraculo|10d; sem-dado formal 10d; piso da rodada 0,5d.
