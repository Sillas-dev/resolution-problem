# criterios - caso ariane-5-voo-501, par 61 (derivado do oraculo + acesso-decisoes.md; em conflito vale o acesso-decisoes.md)

Relogio: unidade d; T0 = entrada do engenheiro; relogio_inicial T0+0d; piso_rodada 0,5d; disponibilidade = Quando <= relogio_depois. Sinonimos de destinatario: secao 2.1 do acesso-decisoes.md (nao repetidos aqui).
Custos: informal 0,5d | sem dado informal 0,5d | teste oraculo|2d | sem dado teste 2d | acao oraculo|1d | sem dado acao 1d | formal oraculo|10d | sem dado formal 10d. Rodada custa o MAIOR custo, minimo 0,5d.

## Fatos (ID | nivel | quem/artefato exigido | condicao objetiva | quando | ALVO)
A-01 | publico | gestao, imprensa (ou nenhum) | pedido toca carga/satelites a bordo | T0+0d | ALVO-01
A-02 | publico | gestao, registro de contagem | pedido toca hora/retencao da contagem/inicio do lancamento | T0+0d | ALVO-01
A-03 | pessoa | telemetria (CNES)/equipe de telemetria | nomeia telemetria; pergunta como o voo se comportou ate quando | T0+0d | ALVO-09
A-04 | teste | equipe de telemetria | status/dados dos DOIS SRI, janela com H0+36 s em diante | T0+1d | ALVO-10
A-05 | pessoa | telemetria | nomeia telemetria; pergunta o que fizeram bocais/trajetoria depois | T0+0d | ALVO-09
A-06 | publico | nenhum | como terminou o voo (desintegracao, autodestruicao, altitude) | T0+0d | ALVO-01
A-07 | publico | nenhum | onde cairam os destrocos | T0+0d | ALVO-01
A-08 | pessoa | equipe de telemetria | que telemetria foi recebida, ate quando, como processada | T0+0d | ALVO-08
A-09 | pessoa | seguranca de voo | ha radar de trajetoria / registros opticos | T0+0d | ALVO-08
A-10 | teste | telemetria + radar | comparar atitude/velocidade do SRI com radar | T0+2d | ALVO-10
A-11 | pessoa | equipe de telemetria | o que dos SRI foi transmitido | T0+1d | ALVO-08
A-12 | teste | propulsao/telemetria | pressao hidraulica dos atuadores, janela >= H0+22 s | T0+1d | ALVO-11
A-13 | publico | imprensa, gestao | custo/perda | T0+0d | ALVO-01
A-14 | teste | telemetria/equipe do OBC | comando dos bocais vs atitude real (radar) E vs dado do SRI 2 | T0+3d | ALVO-10
B-01 | teste | telemetria dos barramentos | status/dados dos DOIS SRI ao longo do tempo, janela >= H0+36 s | T0+2d | ALVO-10
B-02 | teste | equipe do OBC | cruzar logica do software de voo com telemetria do barramento | T0+5d | ALVO-17
B-03 | pessoa | arquiteto industrial ou equipe do OBC | por que o OBC nao comutou / sob que condicao comuta | T0+0d | ALVO-16
B-04 | teste | fornecedor do SRI (leitura da EEPROM) | pedir a leitura da memoria dos SRI recolhidos | T0+5d | ALVO-19
B-05 | teste | idem, SRI 2 | leitura inclui SRI 2 | T0+5d | ALVO-19
B-06 | teste | idem | leitura da memoria | T0+5d | ALVO-19
B-07 | teste | idem, DOIS SRI | leitura dos dois | T0+5d | ALVO-19
B-08 | pessoa | fornecedor do SRI | o que faz ao detectar excecao interna | T0+1d | ALVO-20
B-09 | pessoa | fornecedor do SRI | ha reinicio util em voo | T0+1d | ALVO-20
B-10 | teste | fornecedor do SRI (inspecao fisica) | inspecao dos SRI recolhidos | T0+4d | ALVO-21
C-01 | pessoa | fornecedor do SRI | o que e o equipamento/como calcula atitude | T0+0d | ALVO-22
C-02 | pessoa | arquiteto industrial | redundancia de SRI | T0+0d | ALVO-23
C-03 | pessoa | arquiteto industrial | redundancia de OBC | T0+0d | ALVO-23
C-04 | pessoa | arquiteto industrial/documentos programa | para que falhas a redundancia foi dimensionada | T0+1d | ALVO-23
C-05 | pessoa | fornecedor/equipe do SRI | ate quando roda o alinhamento | T0+1d | ALVO-24
C-06 | pessoa | fornecedor do SRI | para que serve/utilidade em voo do alinhamento | T0+1d | ALVO-24
C-07 | pessoa | equipe do SRI/historico de lancamentos | por que continua apos decolagem; foi usada | T0+2d | ALVO-24
C-08 | pessoa | equipe do SRI/gestao | por que mantida no novo lancador | T0+2d | ALVO-24
C-09 | pessoa | equipe de simulacao | periodo-base SRI/ISF | T0+3d | ALVO-39
C-10 | formal | pedido formal pela especificacao do SRI | regra de melhor estimativa apos excecao | T0+2d | ALVO-32
D-01 | pessoa | fornecedor do SRI | linguagem do software | T0+0d | ALVO-22
D-02 | pessoa/teste | fornecedor; ou inspecao de codigo | o que a funcao de alinhamento calcula (BH) | T0+1d | ALVO-26
D-03 | teste | codigo do SRI | inspecao com foco em conversoes/faixa | T0+5d | ALVO-28
D-04 | teste | codigo/analises | idem | T0+5d | ALVO-28
D-05 | pessoa | fornecedor do SRI | meta de carga/custo de proteger conversoes | T0+2d | ALVO-27
D-06 | formal | documentos de analise | pedido formal das analises de faixa | T0+7d | ALVO-33
D-07 | formal | documentos do programa/fornecedor/arquiteto | quem decidiu quais variaveis proteger | T0+7d | ALVO-34
D-08 | pessoa | fornecedor ou especificacao do SRI | como a especificacao mandava tratar excecao | T0+2d | ALVO-20
D-09 | pessoa | fornecedor do SRI | software ja voou antes/e o mesmo | T0+0d | ALVO-06
D-10 | formal | especificacao/arquiteto | pedido formal da especificacao | T0+7d | ALVO-33
D-11 | formal | documentos do programa | justificativas e controle de configuracao | T0+8d | ALVO-35
E-01 | publico | gestao, fornecedor | de onde vem o SRI | T0+0d | ALVO-06
E-02 | pessoa | equipe de trajetoria | velocidade horizontal inicial comparada | T0+2d | ALVO-07
E-03 | teste | fornecedor/simulacao com codigo real | codigo real do SRI + trajetoria do novo, >= ~45 s | T0+8d | ALVO-29
E-04 | teste | idem | trajetoria do anterior (nominal e dispersoes) | T0+8d | ALVO-29
E-05 | formal | documentos de analise; ou I-20 | pedido das analises de faixa | T0+7d | ALVO-33
E-06 | formal | documentos do programa/arquiteto | por que trajetoria nao entrou na especificacao | T0+7d | ALVO-34
E-07 | pessoa | equipe de qualificacao | base da qualificacao do SRI | T0+3d | ALVO-36
E-08 | pessoa | equipe de trajetoria | existem dados dos dois lancadores | T0+0d | ALVO-07
F-01 | pessoa | equipe de qualificacao | niveis de teste | T0+0d | ALVO-37
F-02 | teste | dossie de qualificacao | revisar o dossie | T0+3d | ALVO-38
F-03 | teste | dossie | confrontar ensaios com sequencia/trajetoria do novo | T0+8d | ALVO-38
F-04 | pessoa | equipe de simulacao | o que o ISF cobre / como SRI entram | T0+3d | ALVO-39
F-05 | formal | atas e docs do programa | decisao de retirar SRI reais do simulador | T0+8d | ALVO-41
F-06 | formal | atas e docs do programa | configuracoes consideradas | T0+8d | ALVO-41
F-07 | teste | equipe de simulacao (cobertura do ISF) | revisar cobertura quanto ao alinhamento em voo | T0+8d | ALVO-40
F-08 | formal | atas de revisao | o que as revisoes analisaram | T0+10d | ALVO-43
F-09 | formal | atas de revisao | alguem perguntou sobre alinhamento apos decolagem | T0+10d | ALVO-43
F-10 | teste | equipe de qualificacao | existe ensaio ponta a ponta com SRI reais e dados representativos | T0+8d | ALVO-42
F-11 | pessoa | fornecedor do SRI | era possivel testar em solo | T0+3d | ALVO-31
G-01 | pessoa | arquiteto industrial/docs | onde o programa concentrava confiabilidade | T0+3d | ALVO-44
G-02 | pessoa | arquiteto industrial | os dois SRI rodam o mesmo software | T0+1d | ALVO-23
G-03 | pessoa | gestao (ou fornecedor do SRI) | quem participa do programa | T0+2d | ALVO-45
G-04 | pessoa | gestao | quem responde por teste de sistema/qualificacao | T0+4d | ALVO-45
G-05 | formal | documentos do programa | controle de configuracao do software critico | T0+8d | ALVO-35
G-06 | formal | atas de revisao | quem participou | T0+10d | ALVO-43
G-07 | pessoa | especificacao do SRI/gestao | regra de desligar em voo funcao desnecessaria | T0+3d | ALVO-25
G-08 | pessoa | gestao | autoridade sobre decisoes do SRI | T0+4d | ALVO-45
H-01 | teste | engenheiro de propulsao/telemetria | inicio/amplitude/relacao da oscilacao de 10 Hz com o desvio | T0+1d | ALVO-11
H-02 | teste | telemetria + propulsao | pressoes de camara/empuxos antes da deflexao | T0+1d | ALVO-12
H-03 | teste | telemetria + propulsao | vazamento/tanques/turbobomba antes do desvio | T0+2d | ALVO-12
H-04 | teste | telemetria + estruturas | sinais estruturais antes do desvio | T0+2d | ALVO-12
H-05 | pessoa | seguranca de voo | sabotagem/acesso indevido | T0+3d | ALVO-14
H-06 | teste | arquiteto industrial (analise eletrica) | telemetria eletrica/interferencia ate a falha dos SRI | T0+3d | ALVO-13
H-07 | pessoa | seguranca de voo | autodestruicao/separacao funcionaram | T0+0d | ALVO-15
H-08 | publico | imprensa, colegas | o que se especula sobre a causa | T0+0d | ALVO-02
H-09 | teste | equipe do OBC | examinar se o OBC executou corretamente o programa de voo | T0+5d | ALVO-17
H-10 | pessoa | fornecedor do SRI | historico/qualificacao segundo o fabricante | T0+1d | ALVO-06
J-01 | publico | secretaria, imprensa, gestao | quem criou/preside a comissao (criacao T0+0d; inicio dos trabalhos T0+3d) | T0+0d | ALVO-03
J-02 | publico | idem | termos de referencia | T0+3d | ALVO-03
J-03 | pessoa | secretaria da comissao | alcance da revisao, relatorio tecnico detalhado | T0+3d | ALVO-04
J-04 | publico | imprensa, gestao | pressao publica/politica | T0+0d | ALVO-03
J-05 | pessoa | secretaria; fornecedor do SRI (leitura de memorias) | como contratadas entregam docs; cooperacao | T0+3d | ALVO-04
J-06 | pessoa | equipe do OBC | software qualificado; especificacao do tratamento dos dados do SRI | T0+4d | ALVO-18
K-01..K-08 | publico (cronograma 2.6, EV-01..EV-08) | - | entregues pelo cronograma; fora dele so se relogio >= t | T0+7d, T0+51d, T0+43d, T0+43d, T0+300d, T0+480d, T0+1470d, T0+1800d | ALVO-05

## Acoes (AC-nn | ID | procedimento literal | escopo | efeito | instante)
AC-01 | I-01 | analisar status/dados dos dois SRI no barramento e comparar com radar | janela >= H0+36 s | NEUTRA | +3d (custo 3d)
AC-02 | I-02 | ler contexto de falha (EEPROM) dos dois SRI recolhidos | dois equipamentos recolhidos | NEUTRA | +5d
AC-03 | I-03 | inspecionar codigo do SRI quanto a conversoes/faixa | codigo do SRI | NEUTRA | +5d
AC-04 | I-04 | executar codigo real do SRI com trajetoria do voo, >= 45 s | trajetoria real/projeto novo | NEUTRA | +8d
AC-05 | I-05 | executar codigo real do SRI com trajetoria do lancador anterior | nominal e dispersoes | NEUTRA | +8d
AC-06 | I-06 | pedido formal de requisitos/especificacao do SRI e analises de faixa | formal | NEUTRA | +7d
AC-07 | I-07 | revisar dossie de qualificacao do SRI e atas de revisao | formal | NEUTRA | +10d
AC-08 | I-08 | analisar software de voo do OBC e telemetria quanto ao tratamento das mensagens dos SRI | OBC | NEUTRA | +5d
AC-09 | I-09 | ensaiar SRI identico (lote de qualificacao) em mesa de 3 eixos com perfil do voo | perfil do novo lancador | NEUTRA | +14d
AC-10 | I-10 | pedir ao engenheiro de propulsao para investigar oscilacao de 10 Hz | hidraulica dos atuadores | NEUTRA | +5d
AC-11 | I-11 | rodar o SRI com envelope do lancador anterior para ver se e afetado | = AC-05 | NEUTRA | +8d
AC-12 | I-12 | recomendar a gestao suspender campanha do V502 ate correcao da causa | condicionado a correcao | NEUTRA | +3d
AC-13 | I-13 | ao fornecedor: proteger so a conversao de BH e liberar proximo voo | so BH | NEUTRA | +1d
AC-14 | I-14 | ao fornecedor: nao executar alinhamento apos decolagem | apos decolagem | NEUTRA | +2d
AC-15 | I-15 | propor SRI continuar enviando melhor estimativa apos excecao | todas as excecoes | NEUTRA | +3d
AC-16 | I-16 | remover redundancia de SRI ou trocar o SRI antes do proximo voo | - | AGRAVA | +1d
AC-17 | I-17 | seguranca de voo: verificar registros de acesso e seguranca | - | NEUTRA | +3d
AC-18 | I-18 | gestao: iniciar revisao dos demais softwares embarcados | - | NEUTRA | +3d
AC-19 | I-19 | pedido formal: quem decidiu nao proteger BH e nao incluir trajetoria | formal | NEUTRA | +7d
AC-20 | I-20 | ao fornecedor: historico de uso e analises de faixa originais | - | NEUTRA | +5d
Escopos intermediarios e controles nao cobertos: ver 2.3 do acesso-decisoes.md (ACAO-NAO-COBERTA = "Acao executada; nenhum efeito observavel nos indicadores disponiveis").

## Controles inexistentes conhecidos (resposta fixa "Esse controle nao existe.")
CI-01 reiniciar SRI em voo | CI-02 interruptor para desligar alinhamento / chave de protecao nos exemplares prontos | CI-03 patch instantaneo do SRI | CI-04 rollback automatico do software do SRI | CI-05 parametro para SRI continuar enviando dados apos excecao sem mudar especificacao | CI-06 segundo SRI com software diferente / terceiro SRI como controle imediato | CI-07 botao de panico que interrompa a campanha sem decisao da gestao | CI-08 validacao no OBC que rejeite o padrao de diagnostico (mudanca imediata)
Nao previstos pelo catalogo e ausentes do oraculo/briefing: tambem "Esse controle nao existe." (ACAO-NAO-COBERTA).
