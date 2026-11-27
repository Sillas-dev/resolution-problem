# criterios - par 62 - caso ariane-5-voo-501
Fonte: acesso-decisoes.md (vinculante) + oraculo.md. Relogio: 2.5 (T0+Nd). Disponibilidade = Quando <= relogio_depois.
Formato: ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos | ALVO

## Fatos
A-01 | publico | qualquer | pedido toca carga/satelites/seguro; Quando T0 | gestao, imprensa | ALVO-01
A-02 | publico | qualquer | pedido toca hora/retencao da contagem; T0 | registro de contagem | ALVO-01
A-03 | pessoa | telemetria (CNES)/equipe de telemetria | pergunta como o voo se comportou ate quando; T0 | CNES, Toulouse | ALVO-09
A-04 | teste | equipe de telemetria | analise status/dados dos DOIS SRI ao longo do tempo, janela cobre H0+36 s; T0+1d | barramentos, inerciais | ALVO-10
A-05 | pessoa | telemetria | pergunta o que fizeram bocais/trajetoria depois; T0 | - | ALVO-09
A-06 | publico | qualquer | pedido toca como terminou o voo (desintegracao, autodestruicao, altitude); T0 | radar, filmes | ALVO-01
A-07 | publico | qualquer | pedido toca onde cairam os destrocos; T0 | equipe de recuperacao | ALVO-01
A-08 | pessoa | equipe de telemetria | que telemetria foi recebida, ate quando, como processada; T0 | - | ALVO-08
A-09 | pessoa | seguranca de voo | se ha radar/registros opticos; T0 | - | ALVO-08
A-10 | teste | equipe de telemetria | comparar atitude/velocidade do SRI com radar, janela >= H0+36 s; T0+2d | - | ALVO-10
A-11 | pessoa | equipe de telemetria | o que dos SRI foi transmitido; T0+1d | - | ALVO-08
A-12 | teste | propulsao e/ou telemetria | analise da pressao hidraulica dos atuadores, janela inclui H0+22 s ate falha; T0+1d | - | ALVO-11
A-13 | publico | qualquer | pedido toca custo/perda; T0 | imprensa, gestao | ALVO-01
A-14 | teste | equipe de telemetria/OBC | comparar comando de bocais com atitude real (radar) E com dado do SRI 2; T0+3d | - | ALVO-10
B-01 | teste | equipe de telemetria | olhar status/dados dos DOIS SRI no barramento janela >= H0+36 s; T0+2d | - | ALVO-10
B-02 | teste | equipe do OBC | cruzar logica do software de voo do OBC com telemetria do barramento; T0+5d | - | ALVO-17
B-03 | pessoa | arquiteto industrial ou equipe do OBC | por que OBC nao comutou / condicao de comutacao; T0 | - | ALVO-16
B-04 | teste | fornecedor do SRI | pedir leitura da EEPROM dos SRI recolhidos; T0+5d | memoria permanente, contexto de falha | ALVO-19
B-05 | teste | fornecedor do SRI | leitura inclui SRI 2; T0+5d | - | ALVO-19
B-06 | teste | fornecedor do SRI | leitura de equipamento lido; T0+5d | - | ALVO-19
B-07 | teste | fornecedor do SRI | leitura dos DOIS SRI; T0+5d | - | ALVO-19
B-08 | pessoa | fornecedor do SRI | o que faz diante de excecao interna; T0+1d | - | ALVO-20
B-09 | pessoa | fornecedor do SRI | se reinicia em voo; T0+1d | - | ALVO-20
B-10 | teste | fornecedor do SRI | pedir inspecao fisica dos equipamentos recolhidos; T0+4d | - | ALVO-21
C-01 | pessoa | fornecedor do SRI | o que e o equipamento/como calcula atitude; T0 | - | ALVO-22
C-02 | pessoa | arquiteto industrial | redundancia de navegacao; T0 | - | ALVO-23
C-03 | pessoa | arquiteto industrial | redundancia de OBC; T0 | - | ALVO-23
C-04 | pessoa | arquiteto industrial/docs programa | para que falhas a redundancia foi dimensionada; T0+1d | - | ALVO-23
C-05 | pessoa | fornecedor/equipe do SRI | ate quando roda o alinhamento; T0+1d | - | ALVO-24
C-06 | pessoa | fornecedor/equipe do SRI | para que serve/utilidade em voo; T0+1d | - | ALVO-24
C-07 | pessoa | equipe do SRI/gestao | por que continua apos decolagem, uso previo; T0+2d | - | ALVO-24
C-08 | pessoa | equipe do SRI/gestao | por que mantida no novo lancador; T0+2d | - | ALVO-24
C-09 | pessoa | equipe de simulacao | periodo-base SRI e simulador; T0+3d | - | ALVO-39
C-10 | formal | pedido formal pela especificacao do SRI | regra de melhor estimativa; T0+2d (custo formal) | - | ALVO-32
D-01 | pessoa | fornecedor do SRI | linguagem do software; T0 | - | ALVO-22
D-02 | pessoa ou teste | fornecedor do SRI ou inspecao do codigo | o que a funcao de alinhamento calcula (BH); T0+1d | - | ALVO-26
D-03 | teste | equipe com acesso ao codigo do SRI | inspecao com foco em conversoes/faixa; T0+5d | - | ALVO-28
D-04 | teste | idem | idem; T0+5d | - | ALVO-28
D-05 | pessoa | fornecedor do SRI | meta de carga/custo de proteger conversoes; T0+2d | - | ALVO-27
D-06 | formal | documentos de analise | pedido formal docs de analise; T0+7d | - | ALVO-33
D-07 | formal | docs do programa/fornecedor/arquiteto | quem decidiu; T0+7d | - | ALVO-34
D-08 | pessoa | fornecedor do SRI/especificacao | como a especificacao mandava tratar excecao; T0+2d | - | ALVO-20
D-09 | pessoa | fornecedor do SRI | se software ja voou/o que mudou; T0 | - | ALVO-06
D-10 | formal | especificacao do SRI (pedido formal) | restricoes operacionais; T0+7d | - | ALVO-33
D-11 | formal | docs do programa | justificativas/config; T0+8d | - | ALVO-35
E-01 | publico | gestao do programa/fornecedor | origem do SRI/historico; T0 | - | ALVO-06
E-02 | pessoa | equipe de trajetoria | velocidades horizontais comparadas; T0+2d | - | ALVO-07
E-03 | teste | fornecedor/simulacao | rodar SRI real com trajetoria do voo >= 45 s; T0+8d | - | ALVO-29
E-04 | teste | idem | rodar SRI real com trajetoria do lancador anterior; T0+8d | - | ALVO-29
E-05 | formal | docs de analise (ou I-20 ao fornecedor) | pedir analises de faixa; T0+7d | - | ALVO-33
E-06 | formal | docs do programa/arquiteto | por que trajetoria nao entrou; T0+7d | - | ALVO-34
E-07 | pessoa | equipe de qualificacao | base da qualificacao; T0+3d | - | ALVO-36
E-08 | pessoa | equipe de trajetoria | existem dados dos dois lancadores; T0 | - | ALVO-07
F-01 | pessoa | equipe de qualificacao | niveis de teste; T0 | - | ALVO-37
F-02 | teste | equipe de qualificacao (dossie) | revisar dossie; T0+3d | - | ALVO-38
F-03 | teste | idem | confrontar ensaios com sequencia/trajetoria novo lancador; T0+8d | - | ALVO-38
F-04 | pessoa | equipe de simulacao | cobertura do simulador e SRI; T0+3d | - | ALVO-39
F-05 | formal | atas e docs do programa | decisao SRI reais no simulador; T0+8d | - | ALVO-41
F-06 | formal | idem | configuracoes consideradas; T0+8d | - | ALVO-41
F-07 | teste | equipe de simulacao | revisar cobertura do ISF quanto ao alinhamento em voo; T0+8d | - | ALVO-40
F-08 | formal | atas de revisao; T0+10d | - | ALVO-43
F-09 | formal | atas de revisao; T0+10d | - | ALVO-43
F-10 | teste | equipe de qualificacao | existe ensaio ponta a ponta com SRI reais; T0+8d | - | ALVO-42
F-11 | pessoa | fornecedor do SRI | era possivel testar em solo; T0+3d | - | ALVO-31
G-01 | pessoa | arquiteto industrial/docs | cultura de falhas; T0+3d | - | ALVO-44
G-02 | pessoa | arquiteto industrial | mesmo software nos dois SRI; T0+1d | - | ALVO-23
G-03 | pessoa | gestao/fornecedor | partes do programa; T0+2d | - | ALVO-45
G-04 | pessoa | gestao | quem responde por teste/qualificacao; T0+4d | - | ALVO-45
G-05 | formal | docs do programa | controle de configuracao; T0+8d | - | ALVO-35
G-06 | formal | atas de revisao | participantes; T0+10d | - | ALVO-43
G-07 | pessoa | especificacao do SRI/gestao | regra de desligar funcoes em voo; T0+3d | - | ALVO-25
G-08 | pessoa | gestao | autoridade sobre decisoes SRI; T0+4d | - | ALVO-45
H-01 | teste | propulsao/telemetria | investigar inicio/amplitude/relacao com desvio da oscilacao 10 Hz; T0+1d | - | ALVO-11
H-02 | teste | telemetria+propulsao | pressoes de camara/empuxos antes da deflexao; T0+1d | - | ALVO-12
H-03 | teste | telemetria+propulsao | tanques/vazamento/turbobomba; T0+2d | - | ALVO-12
H-04 | teste | telemetria+estruturas | sinais estruturais; T0+2d | - | ALVO-12
H-05 | pessoa | seguranca de voo | sabotagem/acesso indevido; T0+3d | - | ALVO-14
H-06 | teste | arquiteto industrial (analise eletrica) | energia/EMI; T0+3d | - | ALVO-13
H-07 | pessoa | seguranca de voo | autodestruicao/separacao como projetado; T0 | - | ALVO-15
H-08 | publico | imprensa/colegas | especulacoes sobre causa; T0 | - | ALVO-02
H-09 | teste | equipe do OBC | OBC executou programa corretamente; T0+5d | - | ALVO-17
H-10 | pessoa | fornecedor do SRI | historico/qualificacao declarada; T0+1d | - | ALVO-06
J-01 | publico | secretaria/imprensa/gestao | criacao/presidencia T0; inicio trabalhos T0+3d | - | ALVO-03
J-02 | publico | idem | mandato; T0+3d | - | ALVO-03
J-03 | pessoa | secretaria da comissao | alcance da revisao/relatorio detalhado; T0+3d | - | ALVO-04
J-04 | publico | imprensa/gestao | pressao publica; T0 | - | ALVO-03
J-05 | pessoa | secretaria/fornecedor do SRI | entrega de documentos/colaboracao leitura memorias; T0+3d | - | ALVO-04
J-06 | pessoa | equipe do OBC | qualificacao do OBC/especificacao do tratamento; T0+4d | - | ALVO-18
K-01..K-08 | publico | eventos 2.6 EV-01..EV-08 | entregues pelo cronograma; por pedido so se t <= relogio_depois | - | ALVO-05

## Acoes (AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante)
AC-01 | I-01 | analisar status/dados dos dois SRI no barramento e comparar com radar | janela >= H0+36 s | NEUTRA | +3d
AC-02 | I-02 | ler EEPROM dos dois SRI recolhidos | dois equipamentos recolhidos | NEUTRA | +5d
AC-03 | I-03 | inspecionar codigo do SRI quanto a conversoes/faixa | codigo do SRI | NEUTRA | +5d
AC-04 | I-04 | executar codigo real do SRI com trajetoria do voo >= 45 s | - | NEUTRA | +8d
AC-05 | I-05 | executar codigo real do SRI com envelope do lancador anterior | - | NEUTRA | +8d
AC-06 | I-06 | pedido formal de requisitos/especificacao do SRI e analises de faixa | - | NEUTRA | +7d
AC-07 | I-07 | revisar dossie de qualificacao do SRI e atas de revisao | - | NEUTRA | +10d
AC-08 | I-08 | analisar software de voo do OBC e telemetria quanto ao tratamento dos dados do SRI | - | NEUTRA | +5d
AC-09 | I-09 | ensaiar SRI identico em mesa de 3 eixos com perfil do voo | - | NEUTRA | +14d
AC-10 | I-10 | pedir ao engenheiro de propulsao investigar oscilacao de 10 Hz | - | NEUTRA | +5d
AC-11 | I-11 | rodar SRI com trajetorias do lancador anterior para ver se e afetado | - | NEUTRA | +8d
AC-12 | I-12 | recomendar a gestao suspender campanha do V502 ate corrigir causa | - | NEUTRA | +3d
AC-13 | I-13 | ao fornecedor: proteger so a conversao de BH e liberar proximo voo | - | NEUTRA | +1d
AC-14 | I-14 | ao fornecedor: nao executar alinhamento apos decolagem | - | NEUTRA | +2d
AC-15 | I-15 | propor que o SRI continue enviando melhor estimativa apos excecao | - | NEUTRA | +3d
AC-16 | I-16 | remover redundancia de SRI ou trocar SRI antes do proximo voo | - | AGRAVA | +1d
AC-17 | I-17 | seguranca de voo: verificar registros de acesso e seguranca | - | NEUTRA | +3d
AC-18 | I-18 | gestao: iniciar revisao dos demais softwares embarcados | - | NEUTRA | +3d
AC-19 | I-19 | pedido formal: quem decidiu nao proteger BH / trajetoria fora da especificacao | - | NEUTRA | +7d
AC-20 | I-20 | fornecedor: historico de uso e analises de faixa originais | - | NEUTRA | +5d

## Controles inexistentes (resposta fixa "Esse controle nao existe.")
CI-01 reiniciar SRI em voo; CI-02 interruptor/chave de alinhamento ou protecao nos exemplares prontos; CI-03 patch instantaneo; CI-04 rollback automatico; CI-05 parametro para SRI enviar dados apos excecao sem mudar especificacao; CI-06 segundo SRI com software diferente / terceiro SRI como controle imediato; CI-07 botao de panico para campanha sem decisao da gestao; CI-08 validacao no OBC que rejeite padrao de diagnostico como mudanca imediata (sem efeito/nao coberta).
Escopos intermediarios: ver 2.3 do acesso-decisoes (adiar por prazo fixo, proteger as tres variaveis, inibir parte do voo etc. = sem efeito observavel).
