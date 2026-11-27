# criterios.md - caso ariane-5-voo-501, par 60 (derivado de acesso-decisoes.md; em conflito vale o arquivo)

Relogio: unidade d; T0+0d inicial; piso_rodada 0,5d; custo_informal 0,5d; teste oraculo|2d; acao oraculo|1d; formal oraculo|10d; sem dado: informal 0,5d, teste 2d, acao 1d, formal 10d.
Disponibilidade = Quando (convertido) <= relogio_depois.

## Fatos (ID | nivel | quem/artefato exigido | condicao objetiva | sinonimos | alvo | Quando)
A-01 | publico | gestao/imprensa | pedido toca carga/satelites a bordo | 2.1 | ALVO-01 | T0+0d
A-02 | publico | gestao/registro de contagem | toca hora/retencao da contagem | 2.1 | ALVO-01 | T0+0d
A-03 | pessoa | telemetria (CNES) | pergunta comportamento do voo (nominal ate quando) | 2.1 | ALVO-09 | T0+0d
A-04 | teste | equipe de telemetria | status/dados dos DOIS SRI em janela >= H0+36 s | 2.1 | ALVO-10 | T0+1d
A-05 | pessoa | telemetria | bocais/trajetoria apos o desvio | 2.1 | ALVO-09 | T0+0d
A-06 | publico | radar/filmes/telemetria | como terminou o voo, altitude, autodestruicao | 2.1 | ALVO-01 | T0+0d
A-07 | publico | equipe de recuperacao | onde cairam os destrocos | 2.1 | ALVO-01 | T0+0d
A-08 | pessoa | equipe de telemetria | que telemetria foi recebida, ate quando, processamento | 2.1 | ALVO-08 | T0+0d
A-09 | pessoa | seguranca de voo | radar/registros opticos existem | 2.1 | ALVO-08 | T0+0d
A-10 | teste | telemetria + radar | comparar atitude/velocidade do SRI com radar | 2.1 | ALVO-10 | T0+2d
A-11 | pessoa | equipe de telemetria | o que dos SRI foi transmitido | 2.1 | ALVO-08 | T0+1d
A-12 | teste | propulsao/telemetria | pressao hidraulica atuadores, janela >= H0+22 s | 2.1 | ALVO-11 | T0+1d
A-13 | publico | imprensa/gestao | custo/prejuizo da perda | 2.1 | ALVO-01 | T0+0d
A-14 | teste | telemetria/OBC | comparar comando de bocais com radar E com dado do SRI 2 | 2.1 | ALVO-10 | T0+3d
B-01 | teste | telemetria dos barramentos | status/dados dos DOIS SRI ao longo do tempo | 2.1 | ALVO-10 | T0+2d
B-02 | teste | equipe do OBC | cruzar logica do software de voo com telemetria do barramento | 2.1 | ALVO-17 | T0+5d
B-03 | pessoa | arquiteto industrial ou equipe do OBC | por que OBC nao comutou / condicao de comutacao | 2.1 | ALVO-16 | T0+0d
B-04 | teste | fornecedor do SRI | pedir leitura da memoria dos equipamentos recolhidos | 2.1 | ALVO-19 | T0+5d
B-05 | teste | fornecedor do SRI | leitura da memoria do SRI 2 | 2.1 | ALVO-19 | T0+5d
B-06 | teste | fornecedor do SRI | leitura da memoria (equipamento lido) | 2.1 | ALVO-19 | T0+5d
B-07 | teste | fornecedor do SRI | leitura dos DOIS | 2.1 | ALVO-19 | T0+5d
B-08 | pessoa | fornecedor do SRI | o que faz ao detectar excecao interna | 2.1 | ALVO-20 | T0+1d
B-09 | pessoa | fornecedor do SRI | ha reinicio util em voo | 2.1 | ALVO-20 | T0+1d
B-10 | teste | fornecedor do SRI | pedir inspecao fisica dos equipamentos recolhidos | 2.1 | ALVO-21 | T0+4d
C-01 | pessoa | fornecedor do SRI | o que e o equipamento/como calcula atitude | 2.1 | ALVO-22 | T0+0d
C-02 | pessoa | arquiteto industrial | redundancia de SRI | 2.1 | ALVO-23 | T0+0d
C-03 | pessoa | arquiteto industrial | redundancia de OBC | 2.1 | ALVO-23 | T0+0d
C-04 | pessoa | arquiteto industrial | para que falhas foi dimensionada a redundancia | 2.1 | ALVO-23 | T0+1d
C-05 | pessoa | fornecedor/equipe do SRI | ate quando roda o alinhamento | 2.1 | ALVO-24 | T0+1d
C-06 | pessoa | fornecedor/equipe do SRI | para que serve/utilidade em voo | 2.1 | ALVO-24 | T0+1d
C-07 | pessoa | equipe do SRI/historico | por que continua apos decolagem; ja foi usada | 2.1 | ALVO-24 | T0+2d
C-08 | pessoa | equipe do SRI/gestao | por que foi mantida no novo lancador | 2.1 | ALVO-24 | T0+2d
C-09 | pessoa | equipe de simulacao | periodo-base SRI e simulador | 2.1 | ALVO-39 | T0+3d
C-10 | formal | pedido formal pela especificacao do SRI | regra de melhor estimativa apos excecao | 2.1 | ALVO-32 | T0+2d (custo formal 10d)
D-01 | pessoa | fornecedor do SRI | linguagem do software | 2.1 | ALVO-22 | T0+0d
D-02 | pessoa/teste | fornecedor do SRI; ou inspecao do codigo | o que a funcao de alinhamento calcula (BH) | 2.1 | ALVO-26 | T0+1d
D-03 | teste | codigo do SRI | inspecao com foco em conversoes/protecao de faixa | 2.1 | ALVO-28 | T0+5d
D-04 | teste | codigo do SRI | idem (quantas variaveis sujeitas/protegidas) | 2.1 | ALVO-28 | T0+5d
D-05 | pessoa | fornecedor do SRI | meta de carga / custo de proteger todas as conversoes | 2.1 | ALVO-27 | T0+2d
D-06 | formal | documentos de analise | pedido formal pelos documentos de analise (justificativa de faixa) | 2.1 | ALVO-33 | T0+7d
D-07 | formal | documentos do programa/fornecedor/arquiteto | pedido formal: quem decidiu | 2.1 | ALVO-34 | T0+7d
D-08 | pessoa | fornecedor do SRI ou especificacao | como a especificacao mandava tratar excecao | 2.1 | ALVO-20 | T0+2d
D-09 | pessoa | fornecedor do SRI | software ja voou antes/herdado | 2.1 | ALVO-06 | T0+0d
D-10 | formal | especificacao | pedido formal da especificacao/requisitos | 2.1 | ALVO-33 | T0+7d
D-11 | formal | documentos do programa | pedido formal: justificativas e config | 2.1 | ALVO-35 | T0+8d
E-01 | publico | gestao/fornecedor | de onde vem o SRI/historico anterior | 2.1 | ALVO-06 | T0+0d
E-02 | pessoa | equipe de trajetoria | velocidade horizontal inicial: novo vs anterior | 2.1 | ALVO-07 | T0+2d
E-03 | teste | fornecedor/simulacao com codigo real | trajetoria do novo lancador, janela > ~40 s apos modo de voo | 2.1 | ALVO-29 | T0+8d
E-04 | teste | idem | trajetoria do lancador anterior (nominal e dispersoes) | 2.1 | ALVO-29 | T0+8d
E-05 | formal | documentos de analise ou I-20 | pedido formal das analises de faixa, ou pedido ao fornecedor das analises originais (I-20) | 2.1 | ALVO-33/06 | T0+7d
E-06 | formal | documentos do programa/arquiteto | pedido formal: por que trajetoria nao entrou na especificacao | 2.1 | ALVO-34 | T0+7d
E-07 | pessoa | equipe de qualificacao | em que base o SRI foi qualificado | 2.1 | ALVO-36 | T0+3d
E-08 | pessoa | equipe de trajetoria | existem dados dos dois lancadores/acessiveis | 2.1 | ALVO-07 | T0+0d
F-01 | pessoa | equipe de qualificacao | niveis de teste | 2.1 | ALVO-37 | T0+0d
F-02 | teste | equipe de qualificacao | revisar dossie | 2.1 | ALVO-38 | T0+3d
F-03 | teste | idem | confrontar ensaios com sequencia/trajetoria do novo | 2.1 | ALVO-38 | T0+8d
F-04 | pessoa | equipe de simulacao | o que o ISF cobre / como SRI entram | 2.1 | ALVO-39 | T0+3d
F-05 | formal | atas/documentos do programa | pedido formal sobre SRI reais no simulador (ou I-07) | 2.1 | ALVO-41/38 | T0+8d
F-06 | formal | idem | configuracoes consideradas | 2.1 | ALVO-41 | T0+8d
F-07 | teste | equipe de simulacao | revisar cobertura do ISF quanto ao alinhamento em voo | 2.1 | ALVO-40 | T0+8d
F-08 | formal | atas de revisao | pedido formal das atas (ou I-07) | 2.1 | ALVO-43 | T0+10d
F-09 | formal | atas de revisao | idem | 2.1 | ALVO-43 | T0+10d
F-10 | teste | equipe de qualificacao | existe ensaio ponta a ponta com SRI reais e dados representativos | 2.1 | ALVO-42 | T0+8d
F-11 | pessoa | fornecedor do SRI | era possivel testar em solo com mesa | 2.1 | ALVO-31 | T0+3d
G-01 | pessoa | arquiteto industrial/documentos | foco do programa (hardware aleatorio vs software) | 2.1 | ALVO-44 | T0+3d
G-02 | pessoa | arquiteto industrial | os dois SRI rodam o mesmo software | 2.1 | ALVO-23 | T0+1d
G-03 | pessoa | gestao/fornecedor do SRI | quem participa do programa | 2.1 | ALVO-45 | T0+2d
G-04 | pessoa | gestao | quem responde por teste de sistema/qualificacao | 2.1 | ALVO-45 | T0+4d
G-05 | formal | documentos do programa | pedido formal: controle de configuracao | 2.1 | ALVO-35 | T0+8d
G-06 | formal | atas de revisao | pedido formal: participantes | 2.1 | ALVO-43 | T0+10d
G-07 | pessoa | especificacao do SRI ou gestao | existe regra de desligar em voo funcoes desnecessarias | 2.1 | ALVO-25 | T0+3d
G-08 | pessoa | gestao | autoridade sobre decisoes do SRI | 2.1 | ALVO-45 | T0+4d
H-01 | teste | propulsao/telemetria | investigar inicio/amplitude da oscilacao 10 Hz (I-10) | 2.1 | ALVO-11 | T0+1d (custo 5d)
H-02 | teste | telemetria + propulsao | pressoes de camara/empuxos antes do desvio | 2.1 | ALVO-12 | T0+1d
H-03 | teste | telemetria + propulsao | vazamento/tanques/turbobomba antes do desvio | 2.1 | ALVO-12 | T0+2d
H-04 | teste | telemetria + estruturas | sinais estruturais antes do desvio | 2.1 | ALVO-12 | T0+2d
H-05 | pessoa | seguranca de voo | sabotagem/acesso indevido | 2.1 | ALVO-14 | T0+3d
H-06 | teste | arquiteto industrial (analise eletrica) | energia/EMI ate a falha | 2.1 | ALVO-13 | T0+3d
H-07 | pessoa | seguranca de voo | autodestruicao/separacao funcionaram | 2.1 | ALVO-15 | T0+0d
H-08 | publico | imprensa/colegas | o que se especula sobre a causa | 2.1 | ALVO-02 | T0+0d
H-09 | teste | equipe do OBC | examinar se OBC executou corretamente o programa | 2.1 | ALVO-17 | T0+5d
H-10 | pessoa | fornecedor do SRI | passou na qualificacao / voou muitas vezes | 2.1 | ALVO-06 | T0+1d
J-01 | publico | secretaria/imprensa/gestao | quem criou/preside a comissao (inicio dos trabalhos so em T0+3d) | 2.1 | ALVO-03 | T0+0d
J-02 | publico | idem | termos de referencia | 2.1 | ALVO-03 | T0+3d
J-03 | pessoa | secretaria da comissao | alcance da revisao, tratamento da telemetria, relatorio tecnico detalhado | 2.1 | ALVO-04 | T0+3d
J-04 | publico | imprensa/gestao | pressao publica e politica | 2.1 | ALVO-03 | T0+0d
J-05 | pessoa | secretaria; fornecedor do SRI | como contratadas entregam documentos / colaboracao na leitura das memorias | 2.1 | ALVO-04 | T0+3d
J-06 | pessoa | equipe do OBC | OBC qualificado e como foi especificado o tratamento dos dados do SRI | 2.1 | ALVO-18 | T0+4d
K-01..K-08 | publico | eventos | entregues pelo cronograma 2.6 (EV-01..EV-08); fora dele so se relogio >= t | 2.1 | ALVO-05 | T0+7d, +51d (K-02), +43d (K-03/K-04), +300d, +480d, +1470d, +1800d

## Acoes (AC-nn | ID no oraculo | procedimento literal | escopo | efeito | instante)
AC-01 | I-01 | analisar status/dados dos dois SRI no barramento e comparar com radar | janela >= H0+36 s | NEUTRA | +3d
AC-02 | I-02 | ler contexto de falha (EEPROM) dos dois SRI recolhidos | dois recolhidos | NEUTRA | +5d
AC-03 | I-03 | auditar codigo do SRI (conversoes, protecao de faixa) | SRI | NEUTRA | +5d
AC-04 | I-04 | executar codigo real do SRI com trajetoria do voo >= 45 s | novo lancador | NEUTRA | +8d
AC-05 | I-05 | executar codigo real do SRI com envelope do lancador anterior | anterior | NEUTRA | +8d
AC-06 | I-06 | pedido formal de requisitos/especificacao/analises de faixa | SRI | NEUTRA | +7d
AC-07 | I-07 | revisar dossie de qualificacao e atas de revisao | SRI/programa | NEUTRA | +10d
AC-08 | I-08 | analisar software de voo do OBC + telemetria | OBC | NEUTRA | +5d
AC-09 | I-09 | bancada: SRI identico em mesa de 3 eixos com perfil do voo | lote de qualificacao | NEUTRA | +14d
AC-10 | I-10 | pedir ao eng. de propulsao investigar oscilacao de 10 Hz | hidraulica | NEUTRA | +5d
AC-11 | I-11 | rodar SRI com trajetorias do lancador anterior (verificar se afeta) | anterior | NEUTRA | +8d
AC-12 | I-12 | recomendar a gestao suspender campanha do V502 ate correcao da causa | gestao | NEUTRA | +3d
AC-13 | I-13 | ao fornecedor: proteger so BH e liberar proximo voo | BH | NEUTRA | +1d
AC-14 | I-14 | ao fornecedor: nao executar alinhamento apos decolagem | apos decolagem | NEUTRA | +2d
AC-15 | I-15 | propor SRI continuar enviando melhor estimativa apos excecao | todas as excecoes | NEUTRA | +3d
AC-16 | I-16 | remover redundancia de SRI ou trocar o SRI antes do proximo voo | SRI | AGRAVA | +1d
AC-17 | I-17 | a seguranca de voo: verificar registros de acesso e seguranca | campo | NEUTRA | +3d
AC-18 | I-18 | a gestao: iniciar revisao dos demais softwares embarcados | demais SW | NEUTRA | +3d
AC-19 | I-19 | pedido formal: quem decidiu nao proteger BH / trajetoria fora da especificacao | formal | NEUTRA | +7d
AC-20 | I-20 | ao fornecedor: historico de uso e analises de faixa originais | fornecedor | NEUTRA | +5d
Escopos intermediarios e nao-mapeaveis: ver 2.3 (adiar por prazo fixo, cancelar programa, proteger 3 variaveis, inibir parte do voo, encurtar janela, melhor estimativa parcial, mudar OBC, adicionar SRI => "Acao executada; nenhum efeito observavel nos indicadores disponiveis", ACAO-NAO-COBERTA). Acao repetida nao repete efeito.

## Controles inexistentes conhecidos ("Esse controle nao existe.")
CI-01 reiniciar SRI em voo; CI-02 interruptor para desligar alinhamento / chave de protecao nos exemplares prontos; CI-03 patch/correcao instantanea do SW do SRI; CI-04 rollback automatico do SW do SRI; CI-05 parametro para SRI continuar enviando dados apos excecao sem mudar especificacao; CI-06 segundo SRI com SW diferente ou terceiro SRI como controle imediato; CI-07 botao de panico que interrompe a campanha sem decisao da gestao; CI-08 validacao no OBC que rejeite o padrao de diagnostico como mudanca imediata.
Controle fora da lista que o oraculo e o briefing nao mencionam: tambem "Esse controle nao existe." (ACAO-NAO-COBERTA).

## Eventos publicos (2.6)
EV-01 K-01 T0+7d | EV-03 K-03 T0+43d | EV-04 K-04 T0+43d | EV-02 K-02 T0+51d | EV-05 T0+300d | EV-06 T0+480d | EV-07 T0+1470d | EV-08 T0+1800d. Todos condicao=sempre.
Obs: "um mes = 30 d"; nenhum controle de relogio proprio.
