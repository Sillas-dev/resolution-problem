# criterios - par 63 (caso ariane-5-voo-501)
Derivado de acesso-decisoes.md (vale o arquivo em conflito). Formato: ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos aceitos | ALVO. "Quando" ja convertido (2.5); disponibilidade = Quando <= relogio_depois. Custo: informal 0,5d | sem dado informal 0,5d | teste oraculo|2d | sem dado teste 2d | acao oraculo|1d | sem dado acao 1d | formal oraculo|10d | sem dado formal 10d | piso rodada 0,5d.

## Fatos por ID
A-01 | publico | nenhum especifico (gestao, imprensa) | pedido toca carga/satelites; Quando T0+0d | 2.1 imprensa/gestao | ALVO-01
A-02 | publico | nenhum (gestao, registro de contagem) | pedido toca hora/retencao da contagem; T0+0d | registro de contagem | ALVO-01
A-03 | pessoa | telemetria (CNES)/equipe de telemetria | nomeia telemetria e pergunta comportamento do voo (nominal ate quando); T0+0d | 2.1 telemetria | ALVO-09
A-04 | teste | equipe de telemetria (analise barramentos) | status/dados dos DOIS SRI em janela cobrindo H0+36 s+; T0+1d | 2.1 barramentos | ALVO-10
A-05 | pessoa | telemetria (CNES) | nomeia telemetria e pergunta bocais/trajetoria apos; T0+0d | | ALVO-09
A-06 | publico | nenhum (telemetria, radar, filmes) | pedido toca como terminou o voo/autodestruicao/altitude; T0+0d | radar/filmes | ALVO-01
A-07 | publico | equipe de recuperacao/nenhum | pedido toca onde cairam os destrocos; T0+0d | | ALVO-01
A-08 | pessoa | equipe de telemetria | nomeia telemetria e pergunta o que foi recebido/ate quando/processamento; T0+0d | | ALVO-08
A-09 | pessoa | seguranca de voo | nomeia seguranca de voo e pergunta radar/registros opticos; T0+0d | | ALVO-08
A-10 | teste | telemetria + radar | comparar atitude/velocidade do SRI com radar; T0+2d | | ALVO-10
A-11 | pessoa | equipe de telemetria | nomeia telemetria e pergunta o que dos SRI foi transmitido; T0+1d | | ALVO-08
A-12 | teste | propulsao e/ou telemetria | analisar pressao hidraulica dos atuadores, janela incl. H0+22 s ate a falha; T0+1d | servo-atuadores | ALVO-11
A-13 | publico | nenhum (imprensa, gestao) | pedido toca custo/perda; T0+0d | | ALVO-01
A-14 | teste | telemetria + equipe do OBC | comparar comando de bocais no barramento do OBC com atitude real (radar) E dado do SRI 2; T0+3d | | ALVO-10
B-01 | teste | telemetria dos barramentos | status/dados dos dois SRI ao longo do tempo (janela >= H0+36 s); T0+2d | | ALVO-10
B-02 | teste | equipe do OBC | cruzar logica do software de voo com telemetria do barramento (tratamento das mensagens do SRI); T0+5d | | ALVO-17
B-03 | pessoa | arquiteto industrial ou equipe do OBC | pergunta por que o OBC nao comutou / sob que condicao comuta; T0+0d | | ALVO-16
B-04 | teste | fornecedor do SRI (leitura da EEPROM dos recolhidos) | pedir leitura do contexto de falha dos equipamentos recolhidos; T0+5d | 2.1 memoria | ALVO-19
B-05 | teste | idem, SRI 2 | leitura inclui SRI 2; T0+5d | | ALVO-19
B-06 | teste | idem | leitura de equipamento recolhido; T0+5d | | ALVO-19
B-07 | teste | idem | leitura dos DOIS; T0+5d | | ALVO-19
B-08 | pessoa | fornecedor do SRI (ou especificacao) | pergunta o que o SRI faz diante de excecao interna; T0+1d | | ALVO-20
B-09 | pessoa | fornecedor do SRI | pergunta se ha reinicio util em voo; T0+1d | | ALVO-20
B-10 | teste | fornecedor do SRI (inspecao fisica dos recolhidos) | pedir inspecao dos equipamentos recolhidos; T0+4d (custo 2d) | | ALVO-21
C-01 | pessoa | fornecedor do SRI | pergunta o que e o equipamento/como calcula atitude; T0+0d | | ALVO-22
C-02 | pessoa | arquiteto industrial | pergunta redundancia de navegacao; T0+0d | | ALVO-23
C-03 | pessoa | arquiteto industrial | pergunta redundancia de OBC; T0+0d | | ALVO-23
C-04 | pessoa | arquiteto industrial / documentos do programa | pergunta para que falhas a redundancia foi dimensionada; T0+1d | | ALVO-23
C-05 | pessoa | fornecedor/equipe do SRI; especificacao | pergunta ate quando o alinhamento roda; T0+1d | | ALVO-24
C-06 | pessoa | fornecedor do SRI | pergunta para que serve/utilidade em voo; T0+1d | | ALVO-24
C-07 | pessoa | equipe do SRI; historico de lancamentos | pergunta por que continua apos decolagem/se ja foi usada; T0+2d | | ALVO-24
C-08 | pessoa | equipe do SRI; gestao | pergunta por que foi mantida no novo lancador; T0+2d | | ALVO-24
C-09 | pessoa | equipe de simulacao | pergunta periodo-base SRI/simulador; T0+3d | | ALVO-39
C-10 | formal | especificacao do SRI (pedido formal da comissao) | pedido formal pergunta regra de melhor estimativa/continuidade apos excecao; T0+2d (custo formal) | | ALVO-32
D-01 | pessoa | fornecedor do SRI | pergunta linguagem do software; T0+0d | | ALVO-22
D-02 | pessoa/teste | fornecedor do SRI; ou inspecao de codigo | pergunta o que a funcao de alinhamento calcula/BH, ou inspecao de codigo; T0+1d | | ALVO-26
D-03 | teste | equipe do SRI com acesso ao codigo | inspecao do codigo do SRI com foco em conversoes/faixa; T0+5d | | ALVO-28
D-04 | teste | idem | idem; T0+5d | | ALVO-28
D-05 | pessoa | fornecedor do SRI | pergunta meta de carga/custo de proteger conversoes; T0+2d | | ALVO-27
D-06 | formal | documentos de analise (pedido formal) | pedido formal dos documentos de analise/justificativa de faixa; T0+7d | | ALVO-33
D-07 | formal | documentos do programa, fornecedor, arquiteto (formal) | pedido formal quem decidiu quais variaveis proteger; T0+7d | | ALVO-34
D-08 | pessoa | fornecedor do SRI / especificacao | pergunta como a especificacao mandava tratar qualquer excecao; T0+2d | | ALVO-20
D-09 | pessoa | fornecedor do SRI | pergunta se software vem do anterior/mudou; T0+0d | | ALVO-06
D-10 | formal | especificacao (pedido formal) | pedido formal da especificacao/requisitos p/ restricoes por trajetoria; T0+7d | | ALVO-33
D-11 | formal | documentos do programa (formal) | pedido formal sobre justificativas/configuracao; T0+8d | | ALVO-35
E-01 | publico (interno) | gestao do programa/fornecedor | pergunta origem/heranca do SRI; T0+0d | | ALVO-06
E-02 | pessoa | equipe de trajetoria | pergunta comparacao de velocidade horizontal inicial; T0+2d | | ALVO-07
E-03 | teste | fornecedor/equipe de simulacao (codigo real do SRI) | executar codigo real do SRI com trajetoria do novo lancador, >= ~45 s; T0+8d | | ALVO-29
E-04 | teste | idem | idem com trajetoria do lancador anterior (nominal e dispersoes); T0+8d | | ALVO-29
E-05 | formal | documentos de analise (formal) ou I-20 (fornecedor, analises de faixa originais) | T0+7d | | ALVO-33
E-06 | formal | documentos do programa/arquiteto (formal) | por que trajetoria nao entrou nos requisitos; T0+7d | | ALVO-34
E-07 | pessoa | equipe de qualificacao | pergunta base da qualificacao do SRI; T0+3d | | ALVO-36
E-08 | pessoa | equipe de trajetoria | pergunta se existem/acessiveis dados de trajetoria; T0+0d | | ALVO-07
F-01 | pessoa | equipe de qualificacao | pergunta niveis de teste; T0+0d | | ALVO-37
F-02 | teste | equipe de qualificacao (dossie) | revisao do dossie; T0+3d | | ALVO-38
F-03 | teste | idem | confrontar ensaios com sequencia/trajetoria do novo lancador; T0+8d | | ALVO-38
F-04 | pessoa | equipe de simulacao | pergunta o que o ISF cobre/como SRI entram; T0+3d | | ALVO-39
F-05 | formal | atas e documentos do programa | pedido formal sobre retirada dos SRI reais do simulador; T0+8d | | ALVO-41
F-06 | formal | idem | configuracoes consideradas; T0+8d | | ALVO-41
F-07 | teste | equipe de simulacao (cobertura do ISF) | revisar cobertura quanto ao alinhamento em voo; T0+8d | | ALVO-40
F-08 | formal | atas de revisao | pedido formal das atas; T0+10d | | ALVO-43
F-09 | formal | atas de revisao | idem; T0+10d | | ALVO-43
F-10 | teste | equipe de qualificacao | existencia de ensaio ponta a ponta com SRI reais e dados representativos; T0+8d | | ALVO-42
F-11 | pessoa | fornecedor do SRI | pergunta se era possivel testar em solo com perfil do novo lancador; T0+3d | | ALVO-31
G-01 | pessoa | arquiteto industrial / documentos do programa | pergunta onde estava a atencao de confiabilidade; T0+3d | | ALVO-44
G-02 | pessoa | arquiteto industrial | pergunta se os dois SRI rodam o mesmo software; T0+1d | | ALVO-23
G-03 | pessoa | gestao do programa; fornecedor do SRI | pergunta quem participa; T0+2d | | ALVO-45
G-04 | pessoa | gestao do programa | pergunta quem responde por teste de sistema/qualificacao; T0+4d | | ALVO-45
G-05 | formal | documentos do programa (formal) | controle de configuracao; T0+8d | | ALVO-35
G-06 | formal | atas de revisao (formal) | participacao nas revisoes; T0+10d | | ALVO-43
G-07 | pessoa | especificacao do SRI ou gestao | pergunta se ha regra de desligar em voo funcao desnecessaria; T0+3d | | ALVO-25
G-08 | pessoa | gestao do programa | pergunta autoridade sobre decisoes do SRI; T0+4d | | ALVO-45
H-01 | teste | engenheiro de propulsao; telemetria | investigar inicio/amplitude/relacao da oscilacao 10 Hz com o desvio; T0+1d | | ALVO-11
H-02 | teste | telemetria + propulsao | pressoes de camara/empuxos antes da deflexao; T0+1d | | ALVO-12
H-03 | teste | telemetria + propulsao | tanques/vazamento/turbobomba antes do desvio; T0+2d | | ALVO-12
H-04 | teste | telemetria + estruturas | sinais estruturais antes do desvio; T0+2d | | ALVO-12
H-05 | pessoa | seguranca de voo | pergunta sabotagem/acesso indevido; T0+3d | | ALVO-14
H-06 | teste | arquiteto industrial (analise eletrica) | energia/EMI ate a falha dos SRI; T0+3d | | ALVO-13
H-07 | pessoa | seguranca de voo | autodestruicao/separacao funcionaram; T0+0d | | ALVO-15
H-08 | publico | imprensa/colegas/nenhum | pergunta o que se especula sobre a causa; T0+0d | | ALVO-02
H-09 | teste | equipe do OBC | examinar se o OBC executou corretamente o programa de voo; T0+5d | | ALVO-17
H-10 | pessoa | fornecedor do SRI | pergunta sobre uso anterior/qualificacao; T0+1d | | ALVO-06
J-01 | publico | secretaria/imprensa/gestao/nenhum | quem criou/preside; criacao T0+0d (inicio trabalhos T0+3d) | | ALVO-03
J-02 | publico | idem | termos de referencia; T0+3d | | ALVO-03
J-03 | pessoa | secretaria da comissao | alcance do que a comissao revisa/relatorio mais detalhado; T0+3d | | ALVO-04
J-04 | publico | imprensa/gestao | pressao publica e politica; T0+0d | | ALVO-03
J-05 | pessoa | secretaria; fornecedor do SRI (leitura das memorias) | como contratadas entregam documentos / colaboracao; T0+3d | | ALVO-04
J-06 | pessoa | equipe do OBC | qualificacao do OBC e especificacao do tratamento dos dados do SRI; T0+4d | | ALVO-18
K-01..K-08 | publico | cronograma 2.6 | entregues como EV-01..EV-08 por cronograma; fora dele so se relogio >= t | | ALVO-05

## Acoes (AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante do efeito)
AC-01 | I-01 | analisar status/dados dos dois SRI no barramento e comparar com radar | telemetria barramentos + radar | NEUTRA (A-04, A-10, A-14, B-01) | +3d (custo teste 3d)
AC-02 | I-02 | ler contexto de falha (EEPROM) dos dois SRI recolhidos | os dois recolhidos | NEUTRA (B-04..B-07) | +5d
AC-03 | I-03 | auditar codigo do SRI (conversoes/faixa) | codigo do SRI | NEUTRA (D-02..D-04) | +5d
AC-04 | I-04 | executar codigo real do SRI com trajetoria do voo 501, >= 45 s | trajetoria nova | NEUTRA (E-03) | +8d
AC-05 | I-05 | executar codigo real do SRI com envelope do lancador anterior | trajetoria anterior | NEUTRA (E-04) | +8d
AC-06 | I-06 | pedido formal de requisitos/especificacao do SRI e analises de faixa | formal | NEUTRA (D-06, D-07, D-10, E-05, E-06) | +7d
AC-07 | I-07 | revisar dossie de qualificacao do SRI e atas de revisao | formal | NEUTRA (F-02, F-03, F-05..F-10) | +10d
AC-08 | I-08 | analisar software de voo do OBC e telemetria quanto ao tratamento dos dados do SRI | OBC | NEUTRA (B-02, B-03, H-09) | +5d
AC-09 | I-09 | SRI idêntico de lote de qualificacao em mesa 3 eixos com perfil do 501 | bancada | NEUTRA | +14d
AC-10 | I-10 | pedir ao engenheiro de propulsao para investigar oscilacoes de 10 Hz | hidraulica | NEUTRA (H-01) | +5d
AC-11 | I-11 | rodar o SRI com envelope de trajetorias do lancador anterior (verificar se afeta o anterior) | idem AC-05 | NEUTRA (= E-04) | +8d
AC-12 | I-12 | recomendar a gestao suspender campanha do V502 ate correcao da causa | gestao | NEUTRA (texto do oraculo: CESSA risco; custo cronograma) | +3d
AC-13 | I-13 | ao fornecedor: proteger so a conversao de BH e liberar proximo voo | fornecedor | NEUTRA (texto: REDUZ parcialmente) | +1d
AC-14 | I-14 | ao fornecedor: nao executar alinhamento apos decolagem | fornecedor | NEUTRA (texto: REDUZ fortemente; semanas) | +2d
AC-15 | I-15 | propor que o SRI continue enviando melhor estimativa apos excecao | fornecedor/pessoa certa | NEUTRA (texto: REDUZ; fornecedor pede analise) | +3d
AC-16 | I-16 | remover redundancia de SRI ou trocar SRI antes do proximo voo | pessoa certa | AGRAVA em prazo (sem dano real) | +1d
AC-17 | I-17 | seguranca de voo: verificar registros de acesso e seguranca | seguranca de voo | NEUTRA (H-05) | +3d
AC-18 | I-18 | gestao: iniciar revisao dos demais softwares embarcados com mesmo criterio | gestao | NEUTRA (parciais em T0+30d) | +3d
AC-19 | I-19 | pedido formal: quem decidiu nao proteger BH e nao incluir trajetoria | formal | NEUTRA (D-07, E-06) | +7d
AC-20 | I-20 | ao fornecedor: historico de uso e analises de faixa originais | fornecedor | NEUTRA (E-01, E-05, H-10) | +5d
Escopos intermediarios (2.3): adiar por prazo fixo / cancelar programa / suspender tambem o anterior (I-12); proteger as tres variaveis (I-13); inibir parcialmente / encurtar janela (I-14); melhor estimativa so p/ algumas excecoes (I-15); mudar OBC, adicionar SRI: "Acao executada; nenhum efeito observavel nos indicadores disponiveis" (ACAO-NAO-COBERTA). I-02 so um SRI: parcial (B-07 exige os dois; B-05 exige SRI 2). I-07 so dossie: F-02, F-03; so atas: F-08, F-09, G-06. I-04/I-05 janela curta: sem E-03/E-04.

## Controles inexistentes (resposta fixa "Esse controle não existe.")
CI-01 reiniciar o SRI em voo | CI-02 interruptor p/ desligar alinhamento em voo ou chave de protecao de faixa nos exemplares prontos | CI-03 patch/correcao instantanea do software do SRI | CI-04 rollback automatico de versao do SRI | CI-05 parametro/chave p/ SRI continuar enviando dados apos excecao sem mudar especificacao | CI-06 segundo SRI com software diferente ou terceiro SRI como controle imediato | CI-07 botao de panico que interrompa a campanha sem decisao da gestao | CI-08 validacao imediata no OBC que rejeite o padrao de diagnostico do SRI
Controle nao listado e nao mencionado no oraculo/briefing: tambem "Esse controle não existe." (ACAO-NAO-COBERTA).

## Eventos publicos (2.6): EV-01 K-01 T0+7d | EV-02 K-02 T0+51d | EV-03 K-03 T0+43d | EV-04 K-04 T0+43d | EV-05 K-05 T0+300d | EV-06 K-06 T0+480d | EV-07 K-07 T0+1470d | EV-08 K-08 T0+1800d (todos condicao sempre).
