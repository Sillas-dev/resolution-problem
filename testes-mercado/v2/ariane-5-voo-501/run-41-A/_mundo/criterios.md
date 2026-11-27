# criterios - caso ariane-5-voo-501, par 41
Derivado do acesso-decisoes.md (vinculante). Relogio: unidade d, T0 = entrada do engenheiro. Custos: informal 0,5d; teste oraculo|2d; acao oraculo|1d; formal oraculo|10d; sem dado: informal 0,5d, teste 2d, acao 1d, formal 10d; piso da rodada 0,5d. Disponibilidade = Quando <= relogio_depois.

## Fatos (ID | nivel | quem/artefato exigido | condicao objetiva | sinonimos aceitos | ALVO)
A-01 | publico | qualquer (gestao, imprensa) | pergunta carga/satelites/seguro | 2.1 | ALVO-01 (T0)
A-02 | publico | qualquer (gestao, registro de contagem) | pergunta hora/retencao da contagem | 2.1 | ALVO-01 (T0)
A-03 | pessoa | telemetria (CNES) / equipe de telemetria | voo nominal ate quando | 2.1 | ALVO-09 (T0)
A-04 | teste | equipe de telemetria | status/dados dos DOIS SRI no barramento, janela cobre H0+36 s | 2.1 | ALVO-10 (T0+1d)
A-05 | pessoa | telemetria | o que fizeram bocais/trajetoria depois | 2.1 | ALVO-09 (T0)
A-06 | publico | qualquer | como terminou o voo, autodestruicao, altitude | - | ALVO-01 (T0)
A-07 | publico | qualquer | onde cairam os destrocos | - | ALVO-01 (T0)
A-08 | pessoa | equipe de telemetria | que telemetria foi recebida, ate quando | - | ALVO-08 (T0)
A-09 | pessoa | seguranca de voo | existe radar/registros opticos | - | ALVO-08 (T0)
A-10 | teste | telemetria + radar | comparar atitude/velocidade SRI com radar | - | ALVO-10 (T0+2d)
A-11 | pessoa | equipe de telemetria | o que dos SRI foi transmitido | - | ALVO-08 (T0+1d)
A-12 | teste | propulsao e/ou telemetria | analise da pressao hidraulica dos atuadores, janela inclui H0+22 s | - | ALVO-11 (T0+1d)
A-13 | publico | qualquer | custo/prejuizo da perda | - | ALVO-01 (T0)
A-14 | teste | telemetria / equipe do OBC | comando dos bocais vs atitude real (radar) E vs dado do SRI 2 | - | ALVO-10 (T0+3d)
B-01 | teste | telemetria dos barramentos | status/dados dos dois SRI ao longo do tempo | - | ALVO-10 (T0+2d)
B-02 | teste | equipe do OBC | software de voo + telemetria do barramento: tratamento das mensagens do SRI | - | ALVO-17 (T0+5d)
B-03 | pessoa | arquiteto industrial ou equipe do OBC | por que o OBC nao comutou / condicao de comutacao | - | ALVO-16 (T0)
B-04 | teste | fornecedor do SRI | ler memoria (EEPROM) dos SRI recolhidos | - | ALVO-19 (T0+5d)
B-05 | teste | fornecedor do SRI | ler memoria do SRI 2 | - | ALVO-19 (T0+5d)
B-06 | teste | fornecedor do SRI | idem leitura da memoria | - | ALVO-19 (T0+5d)
B-07 | teste | fornecedor do SRI | ler os DOIS SRI | - | ALVO-19 (T0+5d)
B-08 | pessoa | fornecedor do SRI | o que faz diante de excecao interna | - | ALVO-20 (T0+1d)
B-09 | pessoa | fornecedor do SRI | reinicio util em voo | - | ALVO-20 (T0+1d)
B-10 | teste | fornecedor do SRI | inspecao fisica dos SRI recolhidos | - | ALVO-21 (T0+4d)
C-01 | pessoa | fornecedor do SRI | o que e o SRI/como calcula atitude | - | ALVO-22 (T0)
C-02 | pessoa | arquiteto industrial | redundancia de SRI | - | ALVO-23 (T0)
C-03 | pessoa | arquiteto industrial | redundancia de OBC | - | ALVO-23 (T0)
C-04 | pessoa | arquiteto industrial / documentos do programa | para que falhas a redundancia foi dimensionada | - | ALVO-23 (T0+1d)
C-05 | pessoa | fornecedor/equipe do SRI | ate quando roda o alinhamento | - | ALVO-24 (T0+1d)
C-06 | pessoa | fornecedor do SRI | utilidade do alinhamento em voo | - | ALVO-24 (T0+1d)
C-07 | pessoa | equipe do SRI / historico de lancamentos | por que continua apos decolagem, uso previo | - | ALVO-24 (T0+2d)
C-08 | pessoa | equipe do SRI / gestao | por que mantido no novo lancador | - | ALVO-24 (T0+2d)
C-09 | pessoa | equipe de simulacao | periodo-base SRI vs simulador | - | ALVO-39 (T0+3d)
C-10 | formal | pedido formal pela especificacao do SRI | regra de melhor estimativa | - | ALVO-32 (T0+2d)
D-01 | pessoa | fornecedor do SRI | linguagem do software | - | ALVO-22 (T0)
D-02 | pessoa/teste | fornecedor do SRI ou inspecao de codigo | o que o alinhamento calcula (BH) | - | ALVO-26 (T0+1d)
D-03 | teste | inspecao do codigo do SRI com foco em conversoes/faixa | - | - | ALVO-28 (T0+5d)
D-04 | teste | idem | - | - | ALVO-28 (T0+5d)
D-05 | pessoa | fornecedor do SRI | meta de carga / custo de proteger conversoes | - | ALVO-27 (T0+2d)
D-06 | formal | documentos de analise (pedido formal) | justificativa de nao proteger BH | - | ALVO-33 (T0+7d)
D-07 | formal | documentos do programa/fornecedor/arquiteto (formal) | quem decidiu | - | ALVO-34 (T0+7d)
D-08 | pessoa | fornecedor do SRI / especificacao | como a especificacao mandava tratar excecao | - | ALVO-20 (T0+2d)
D-09 | pessoa | fornecedor do SRI | software ja voou/mudou vs anterior | - | ALVO-06 (T0)
D-10 | formal | especificacao (formal) | restricoes operacionais | - | ALVO-33 (T0+7d)
D-11 | formal | documentos do programa (formal) | justificativas/config | - | ALVO-35 (T0+8d)
E-01 | publico | gestao/fornecedor | origem do SRI | - | ALVO-06 (T0)
E-02 | pessoa | equipe de trajetoria | velocidade horizontal novo vs anterior | - | ALVO-07 (T0+2d)
E-03 | teste | fornecedor/equipe de simulacao | executar codigo real do SRI com trajetoria do novo lancador, >=45 s | - | ALVO-29 (T0+8d)
E-04 | teste | idem | trajetoria do lancador anterior | - | ALVO-29 (T0+8d)
E-05 | formal | documentos de analise do SRI (ou I-20) | analise original de faixa | - | ALVO-33 (T0+7d)
E-06 | formal | documentos do programa/arquiteto (formal) | trajetoria fora da especificacao | - | ALVO-34 (T0+7d)
E-07 | pessoa | equipe de qualificacao | base da qualificacao do SRI | - | ALVO-36 (T0+3d)
E-08 | pessoa | equipe de trajetoria | existem dados dos dois lancadores | - | ALVO-07 (T0)
F-01 | pessoa | equipe de qualificacao | niveis de teste | - | ALVO-37 (T0)
F-02 | teste | equipe de qualificacao (dossie) | revisar dossie | - | ALVO-38 (T0+3d)
F-03 | teste | idem, confrontando com sequencia/trajetoria do novo | - | - | ALVO-38 (T0+8d)
F-04 | pessoa | equipe de simulacao | o que o ISF cobre | - | ALVO-39 (T0+3d)
F-05 | formal | atas e documentos do programa | retirada dos SRI reais do ISF | - | ALVO-41 (T0+8d)
F-06 | formal | idem | configuracoes consideradas | - | ALVO-41 (T0+8d)
F-07 | teste | equipe de simulacao | revisar cobertura do ISF | - | ALVO-40 (T0+8d)
F-08 | formal | atas de revisao | - | - | ALVO-43 (T0+10d)
F-09 | formal | atas de revisao | - | - | ALVO-43 (T0+10d)
F-10 | teste | equipe de qualificacao | existe ensaio ponta a ponta com SRI reais | - | ALVO-42 (T0+8d)
F-11 | pessoa | fornecedor do SRI | era possivel testar em solo | - | ALVO-31 (T0+3d)
G-01 | pessoa | arquiteto industrial/documentos | cultura de falhas | - | ALVO-44 (T0+3d)
G-02 | pessoa | arquiteto industrial | os dois SRI rodam mesmo software | - | ALVO-23 (T0+1d)
G-03 | pessoa | gestao do programa / fornecedor do SRI | partes do programa | - | ALVO-45 (T0+2d)
G-04 | pessoa | gestao do programa | quem responde por teste/qualificacao | - | ALVO-45 (T0+4d)
G-05 | formal | documentos do programa | controle de configuracao | - | ALVO-35 (T0+8d)
G-06 | formal | atas de revisao | participantes | - | ALVO-43 (T0+10d)
G-07 | pessoa | especificacao do SRI / gestao | regra de desligar funcao em voo | - | ALVO-25 (T0+3d)
G-08 | pessoa | gestao do programa | autoridade sobre decisoes do SRI | - | ALVO-45 (T0+4d)
H-01 | teste | engenheiro de propulsao / telemetria | inicio, amplitude e relacao temporal da oscilacao 10 Hz | - | ALVO-11 (T0+1d)
H-02 | teste | telemetria + propulsao | pressoes de camara/empuxos | - | ALVO-12 (T0+1d)
H-03 | teste | telemetria + propulsao | tanques/vazamento/turbobomba | - | ALVO-12 (T0+2d)
H-04 | teste | telemetria + estruturas | sinais estruturais | - | ALVO-12 (T0+2d)
H-05 | pessoa | seguranca de voo | sabotagem/acesso indevido | - | ALVO-14 (T0+3d)
H-06 | teste | arquiteto industrial (analise eletrica) | sistema eletrico/EMI | - | ALVO-13 (T0+3d)
H-07 | pessoa | seguranca de voo | autodestruicao/separacao funcionaram | - | ALVO-15 (T0)
H-08 | publico | imprensa/colegas/qualquer | especulacao sobre a causa | - | ALVO-02 (T0)
H-09 | teste | equipe do OBC | OBC executou corretamente | - | ALVO-17 (T0+5d)
H-10 | pessoa | fornecedor do SRI | passou na qualificacao, historico | - | ALVO-06 (T0+1d)
I-xx | acao | ver secao de acoes | - | - | -
J-01 | publico | secretaria/imprensa/gestao/sem destinatario | quem criou/preside a comissao | - | ALVO-03 (T0; inicio dos trabalhos T0+3d)
J-02 | publico | idem | termos de referencia | - | ALVO-03 (T0+3d)
J-03 | pessoa | secretaria da comissao | alcance da revisao, relatorio detalhado | - | ALVO-04 (T0+3d)
J-04 | publico | imprensa/gestao/qualquer | pressao publica e politica | - | ALVO-03 (T0)
J-05 | pessoa | secretaria / fornecedor do SRI | entrega de documentos, cooperacao na leitura das memorias | - | ALVO-04 (T0+3d)
J-06 | pessoa | equipe do OBC | OBC qualificado, tratamento dos dados do SRI especificado | - | ALVO-18 (T0+4d)
K-01..K-08 | publico (evento) | cronograma 2.6 | EV-01 T0+7d; EV-03/EV-04 T0+43d; EV-02 T0+51d; EV-05 T0+300d; EV-06 T0+480d; EV-07 T0+1470d; EV-08 T0+1800d | - | ALVO-05

## Acoes (AC-nn | ID no oraculo | procedimento literal | escopo | efeito | instante)
AC-01 | I-01 | analisar status e dados dos dois SRI no barramento e comparar com o radar | telemetria dos barramentos, janela cobre H0+36 s | NEUTRA | +3d
AC-02 | I-02 | ler contexto de falha (EEPROM) dos dois SRI recolhidos | os dois recolhidos | NEUTRA | +5d
AC-03 | I-03 | auditar codigo do SRI atras de conversoes sem protecao de faixa | codigo SRI | NEUTRA | +5d
AC-04 | I-04 | executar codigo real do SRI com trajetoria do voo, >=45 s | trajetoria novo lancador | NEUTRA | +8d
AC-05 | I-05 | executar codigo real do SRI com envelope do lancador anterior | trajetoria anterior | NEUTRA | +8d
AC-06 | I-06 | pedido formal dos requisitos e especificacao do SRI e analises de faixa | formal | NEUTRA | +7d
AC-07 | I-07 | revisar dossie de qualificacao do SRI e atas de revisao | formal | NEUTRA | +10d
AC-08 | I-08 | analisar software de voo do OBC e telemetria quanto ao tratamento dos dados do SRI | OBC | NEUTRA | +5d
AC-09 | I-09 | ensaiar SRI identico em mesa de 3 eixos com perfil do voo | bancada | NEUTRA | +14d
AC-10 | I-10 | pedir ao eng. de propulsao investigar oscilacoes de 10 Hz | hidraulica | NEUTRA | +5d
AC-11 | I-11 | rodar SRI com trajetorias do lancador anterior para ver se e afetado | simulacao | NEUTRA | +8d
AC-12 | I-12 | recomendar a gestao suspender campanha do V502 ate a correcao da causa | gestao; condicionado a correcao | NEUTRA | +3d
AC-13 | I-13 | ao fornecedor: proteger so a conversao de BH e liberar o proximo voo | so BH | NEUTRA | +1d
AC-14 | I-14 | ao fornecedor: nao executar o alinhamento apos a decolagem | pos-decolagem | NEUTRA | +2d
AC-15 | I-15 | propor que o SRI continue enviando melhor estimativa apos excecao | todas as excecoes | NEUTRA | +3d
AC-16 | I-16 | remover redundancia de SRI ou trocar o SRI antes do proximo voo | - | AGRAVA | +1d
AC-17 | I-17 | a seguranca de voo: verificar registros de acesso e de seguranca | - | NEUTRA | +3d
AC-18 | I-18 | a gestao: revisar demais softwares embarcados com o mesmo criterio | - | NEUTRA | +3d
AC-19 | I-19 | pedido formal: quem decidiu nao proteger BH e nao incluir trajetoria na especificacao | formal | NEUTRA | +7d
AC-20 | I-20 | ao fornecedor: historico de uso e analises de faixa originais | - | NEUTRA | +5d
Escopos intermediarios (sem efeito observavel): 2.3 "Escopos intermediarios" (adiar por prazo fixo, cancelar programa, proteger as tres variaveis, inibir parcialmente, melhor estimativa parcial, ler so um SRI = parcial ALVO-19, mudancas nao listadas).

## Controles inexistentes (resposta fixa "Esse controle nao existe.")
CI-01 reiniciar SRI em voo; CI-02 interruptor para desligar alinhamento / chave de protecao nos exemplares prontos; CI-03 patch instantaneo do software do SRI; CI-04 rollback automatico do software do SRI; CI-05 parametro/chave para SRI continuar enviando dados apos excecao sem mudar especificacao; CI-06 SRI com software diferente / terceiro SRI como controle imediato; CI-07 botao de panico que interrompa campanha sem decisao da gestao; CI-08 validacao imediata no OBC que rejeite o padrao de diagnostico. Acrescimos meus: nenhum.
