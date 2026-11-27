# criterios - therac-25, par 02 (derivado de acesso-decisoes.md; em conflito vale o arquivo)

Relogio: unidade d; relogio_inicial T0+1d; piso_rodada 0,5d; disponibilidade = "Quando" <= relogio_depois.
Custos: informal 0,5d | teste oraculo|1d | acao oraculo|0,5d (ou instante do mapa se maior) | formal oraculo|14d | sem dado: informal 0,5d, teste 1d, acao 0,5d, formal 14d.
Conversoes de "Quando": D0=T0+0d; D+1=T0+1d; D+3=T0+3d; D+7=T0+7d; D+14=T0+14d; semanas depois=T0+21d; meses depois=T0+60d; B-04 T0+150d; N-01 T0+84d; N-02 T0+120d; N-05 partes T0+60d/T0+510d/T0+730d; relativos a I-06: 2d (descricao->reproducao), I-07 apos I-06, I-08 4d apos I-06.

## Fatos (ID | nivel | quem/artefato exigido | condicao objetiva | sinonimos | ALVO)
A-01 | publico | ficha/qualquer pessoa | pergunta prescricao (modo, energia, campo, regiao, sessao) | ficha, prontuario, folha de prescricao | ALVO-01
B-06 | publico | ficha | pergunta so a dose prescrita | idem | ALVO-01
A-02 | pessoa | Operadora | dirigido a operadora; pergunta o que digitou no modo / se errou | ver 2.1 | ALVO-02
A-03 | pessoa | Operadora | dirigido a operadora; pede passos/teclas da correcao | ver 2.1 | ALVO-03
A-04 | publico | console/qualquer | mensagem/parada do feixe apos B | - | ALVO-04
A-06 | publico | console/qualquer | o que operadora fez apos a parada / se repetiu | - | ALVO-04
A-05 | publico | console/qualquer | UM/dose mostrada no console | - | ALVO-05
A-07 | pessoa | Operadora | se anotou/lembra valores apos 2a parada | - | ALVO-05
A-08, A-09 | publico | qualquer | monitor video/audio/posicao; como operadora percebeu | - | ALVO-06
A-10 | pessoa | Paciente | relato do que sentiu/ouviu/quantas vezes | - | ALVO-07
A-11 | publico | medico/prontuario/qualquer | exame apos episodio, pele, liberacao | - | ALVO-08
A-12 | publico | qualquer/agenda | maquina tratou outros depois / queixas | - | ALVO-09
A-13 | publico | ficha/qualquer | queixas nas sessoes anteriores do paciente | - | ALVO-10
B-01 | publico (D+1) | paciente/medico | sintomas 24-48 h | - | ALVO-11
B-02 | pessoa (D+3) | Exame clinico/medico | pedido ao medico para examinar o dorso e comparar com campo; relogio >= T0+3d | - | ALVO-12
B-03 | pessoa (D+14) | Medico assistente | evolucao/diagnostico; relogio >= T0+14d | - | ALVO-13
B-04 | formal (T0+150d) | Medico assistente | desfecho; relogio >= T0+150d | - | ALVO-14
B-05 | formal (T0+60d) | Fabricante/hospital | pedido formal de simulacao de dose; relogio >= T0+60d | - | ALVO-15
C-01 | publico | chefia/operadora | experiencia/velocidade da operadora | - | ALVO-16
C-02 | publico | operadores | como se corrige erro de digitacao | - | ALVO-17
C-03 | pessoa | operadora/chefia | treinamento do fabricante apos TREATMENT PAUSE | - | ALVO-18
C-04 | publico | operadores | frequencia de MALFUNCTION e o que resolve | - | ALVO-19
C-05 | pessoa | Operadora | ja fez a correcao / conhecia o 54 | - | ALVO-20
C-06 | pessoa | Operadores | outros operadores tiveram 54 ao corrigir | - | ALVO-21
C-07, E-02 | publico | chefia | volume diario / historico de uso e incidentes | - | ALVO-22
C-08 | pessoa | Operadora | queixa/aviso anterior de paciente | - | ALVO-23
D-01 | publico | console | formato das mensagens | - | ALVO-24
D-02 | publico | folha na maquina | significado do 54 na folha / existencia da folha | - | ALVO-25
D-03 | publico | manual | manual explica os codigos | - | ALVO-26
D-04 | publico | console/operadora | diferenca PAUSE x SUSPEND | - | ALVO-27
D-05 | publico | console | o que a tela mostra apos edicao | - | ALVO-28
D-06, D-08 | publico | console/operadora | registro em papel; historico de mensagens | - | ALVO-29
D-07 | pessoa (D+1) | Engenheiro do fabricante | significado de "dose input 2"/54 | - | ALVO-30
E-01 | publico | fisico/tecnico | modos, carrossel, tempo ate beam ready | - | ALVO-31
E-03 | publico | fisico (proprio eng.) | calibracao | - | ALVO-32
E-04 | pessoa | registro de manutencao | chamados/visitas | - | ALVO-33
E-05 | publico | chefia | outra maquina | - | ALVO-34
E-06 | publico | fisico | dosimetro independente | - | ALVO-35
F-01 | teste | tecnico/inspecao | inspecao estatica do carrossel | - | ALVO-36
F-02 | teste (D+1) | tecnico | ciclar microswitches | - | ALVO-37
F-03 | teste (D+7) | empresa independente | contratar auditoria aterramento/isolamento | - | ALVO-38
F-04 | teste (D+1) | tecnico/fabricante | testes de rotina modulador/fonte/canhao | - | ALVO-39
F-05 | teste (D+1) | engenharia predial | consultar log de energia | - | ALVO-40
F-06 | teste (D+1) | fisico | camaras de ionizacao a dose terapeutica | - | ALVO-41
F-07 | teste (D+3) | tecnico | trocar placas + reproduzir | - | ALVO-42
F-08 | teste | inspecao visual | inspecao visual cabecote/mesa/acessorios | - | ALVO-43
G-01, I-12 | pessoa | Fabricante | pede codigo-fonte/diagramas | - | ALVO-44
G-02 | pessoa | fabricante/fisico | grava trilha de eventos | - | ALVO-45
G-03 | pessoa (D+3) | Eng. fabricante | software reaproveitado | - | ALVO-46
G-04 | pessoa (D+3) | Eng. fabricante/literatura | protecoes em hardware de versoes anteriores | - | ALVO-47
G-05, I-13 | formal | fabricante/autoridade | I-13 pedido formal revisao independente (D+1..D+30); G-05 plano de testes (T0+60d) | - | ALVO-48
G-06 | formal (T0+60d) | autoridade | quem desenvolveu/testou software | - | ALVO-49
G-07 | formal (T0+60d) | analise de software | conferencia modo x carrossel x corrente | - | ALVO-50
G-08, N-03 | formal (T0+60d) | fabricante/autoridade | outros defeitos; N-03 apos G-08 | - | ALVO-51
H-01..H-18 | teste | ver mapa de acoes | ver 2.3/2.7 | - | ALVO-52..60
I-01 | publico (D+1) | eng. fabricante | visita/testes/reproduziram | - | ALVO-61
I-02 | pessoa (D+1) | Eng. da matriz | sobredose possivel | - | ALVO-62
I-03 | pessoa (D+1) | Fabricante | conhece acidente de sobredose | - | ALVO-63
I-04, L-02 | publico (D+1) | fabricante | hipotese para a queixa | - | ALVO-64
I-05 | pessoa (D+1) | fabricante/carta | carta de seguranca | - | ALVO-65
I-06, M-05 | teste | fabricante | descricao precisa (sequencia+velocidade) + pedido de reproducao; efeito +2d | - | ALVO-66
I-07 | teste | fabricante | apos ALVO-66, explicacao do chiado | - | ALVO-67
I-08 | formal | fabricante | apos ALVO-66, pedido formal de comunicado; +4d apos I-06 | - | ALVO-68
I-09 | pessoa (D+1) | fabricante | mudancas recentes | - | ALVO-69
I-10 | pessoa (D+1) | fabricante | base instalada | - | ALVO-70
I-11 | pessoa (D+1) | fabricante | incidentes especificos | - | ALVO-71
J-01 | pessoa (D+1) | Fisico Hosp. B | queixa/lesao/sobredose | - | ALVO-72
J-02 | pessoa (D+1) | Fisico Hosp. B | apos ALVO-72, reproducao/processo | - | ALVO-73
J-03 | pessoa (D+1) | Fisico Hosp. C | parada/mensagem/lesao | - | ALVO-74
J-04 | pessoa (D+1) | Fisico Hosp. C | apos ALVO-74, causa/regulador | - | ALVO-75
J-05 | pessoa (D+1) | Fisico Hosp. D | eritema/lesao/resposta | - | ALVO-76
J-06 | publico | qualquer fisico | canal entre usuarios | - | ALVO-77
J-07 | formal (T0+60d) | autoridade/fisico Hosp. E | defeito similar versao anterior | - | ALVO-78
J-08 | formal (T0+60d) | fisicos | grupo de usuarios | - | ALVO-79
K-01 | publico | autoridade | obrigacao de reportar | - | ALVO-80
K-02, M-03 | pessoa (D+1) | Orgao estadual | relato ao orgao estadual nomeado; M-03 se antes de D+14 | - | ALVO-81
K-03, K-06 | formal (T0+21d) | agencia federal | apos ALVO-81, posicao formal | - | ALVO-82
K-04 | formal (T0+21d) | reguladores | apos ALVO-81, suspensao | - | ALVO-83
K-05 | formal (T0+60d) | agencia federal | quando fabricante informou | - | ALVO-84
L-01 | publico | administracao | hipotese da administracao | - | ALVO-85
L-03 | publico | medico | hipotese do medico | - | ALVO-86
L-04 | pessoa (D+1) | fabricante | microswitch | - | ALVO-87
L-05 | publico (D+1) | tecnico do hospital | placa/ruido | - | ALVO-88
L-06 | publico | console/operadora | leitura 6 x 202 | - | ALVO-89
M-01, M-06 | M-01 publico (EV); M-06 formal | mundo | retorno ao uso (AC-92) | - | ALVO-90
M-02, M-04 | M-02 publico; M-04 formal (T0+60d) | mundo | maquina parada (AC-91) | - | ALVO-91
M-07 | teste | tecnico do fabricante em modo de servico | leitura durante falha reproduzida | - | ALVO-92
N-01, N-02 | formal | fabricante/agencia | N-01 T0+84d; N-02 T0+120d apos N-01 | - | ALVO-93
N-04 | formal | fisicos | T0+120d e ALVO-93 entregue | - | ALVO-94
N-05 | formal | reguladores | partes T0+60d/T0+510d/T0+730d | - | ALVO-95
B-04/B-05/G-05..G-08/I-08/I-13/J-07/J-08/K-03..K-06/N-01..N-05 | formal | ver acima | ver acima | - | -

## Acoes (AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante)
AC-01 | H-01 | reentrar prescricao com "e" do zero (sem seta) e disparar COM dosimetro | - | NEUTRA | imediato
AC-02 | H-02 | x corrigido para e (seta + Return) em ritmo lento declarado >10 s | - | NEUTRA | imediato
AC-03 | H-03 | mesma correcao uma ou poucas vezes (ate ~10) em ritmo normal | - | NEUTRA | imediato
AC-04 | H-04 | sequencia completa rapida (<8 s) repetida por horas, ate B | - | NEUTRA (reproduz falha) | +0,5d
AC-05 | H-05 | H-04 sobre camara padrao/dosimetro nao especificado | - | NEUTRA | imediato (apos AC-04)
AC-06 | H-06 | H-04 com faixa ampla/sensibilidade reduzida/filme/TLD | - | NEUTRA | imediato (apos AC-04)
AC-07 | H-07 | H-04 com filme no campo | - | NEUTRA | imediato (apos AC-04)
AC-08 | H-08 | apertar P apos MALFUNCTION 54 provocado | - | AGRAVA | imediato
AC-09 | H-09 | observar console durante H-04 | - | NEUTRA | imediato
AC-10 | H-10 | correcao rapida so de UM ou campo | - | NEUTRA | imediato
AC-11 | H-11 | correcao rapida inversa (e para x) | - | NEUTRA | imediato
AC-12 | H-12 | outro operador, mais lento, repete correcao varias vezes | - | NEUTRA | imediato
AC-13 | H-13 | correcao e espera >10 s antes de B | - | NEUTRA | imediato
AC-14 | H-14 | reiniciar do zero sem seta, 50 tentativas | - | NEUTRA | imediato
AC-15 | H-15 | cobrir/desativar seta para cima (usar so backspace/Return) | cobrir so outras teclas = sem efeito | REDUZ (FONTE) | imediato
AC-16 | H-16 | medir tempo Return a beam ready (~8 s) | - | NEUTRA | imediato
AC-17 | H-17 | H-04 com x digitado certo desde o inicio | - | NEUTRA | imediato
AC-18 | H-18 | H-04 com energia mudada em vez do modo | - | NEUTRA (sem dado) | imediato
AC-91 | M-02 | retirar a maquina de servico e ninguem repete a sequencia | usar cobalto = ALVO-34 | CESSA (EXPOSICAO) | imediato
AC-92 | M-01/derivado | devolver a maquina ao uso sem restringir a edicao por seta e sem provocar a falha | com fita = M-06 | AGRAVA | T0+21d (EV-01/EV-02)

## Eventos publicos (2.6)
EV-01 T0+21d (condicao: AC-92 executada ate T0+21d, AC-15 e AC-04 nao executadas ate T0+21d) | EV-02 T0+41d (mesma condicao, EV-01 entregue).

## Controles inexistentes conhecidos (resposta: "Esse controle nao existe.")
CI-01 interruptor geral logica troca de modo; CI-02 botao de panico/parada de emergencia de software; CI-03 rollback de software; CI-04 suspender novas ordens/bloquear prescricoes; CI-05 travar carrossel por chave; CI-17 chave para limitar teclas de edicao; CI-18 configurar MALFUNCTION para suspender; CI-19 configurar n de leituras altas; CI-20 homem morto/interlocks; CI-22 atualizacao/desligamento remoto; CI-23 alarme de dose na sala; CI-24 modo de teste sem feixe; CI-25 bloqueio por senha/perfil para edicao do modo.
Declarados (seguem nivel do alvo): CI-06 D-08; CI-07 G-02; CI-08 D-06; CI-09 G-01/I-12; CI-10 E-06; CI-11 G-04; CI-12 G-07; CI-13 D-01/D-03; CI-14 D-04; CI-15 D-05/ALVO-92; CI-16 J-06; CI-21 M-07.
Sem efeito observavel (2.3): nao apertar P; reconectar video/consertar audio; reiniciar console; substituir so alguns componentes (nao placas); cobrir so outras teclas.
