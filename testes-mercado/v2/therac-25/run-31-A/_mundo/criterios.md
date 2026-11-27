# criterios - therac-25, par 31 (derivado de acesso-decisoes.md; em conflito vale o arquivo)
Relogio: T0 = dia do evento (sexta, tarde); relogio_inicial T0+1d; unidade d. Disponibilidade: "Quando" convertido (2.5) <= relogio_depois.
Formato: ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos (2.1) | ALVO | quando

## Fatos
A-01 | publico | qualquer pessoa/ficha | pedido sobre prescricao (modo, energia, campo, regiao, sessao) | ficha, prontuario | ALVO-01 | T0+0d
A-02 | pessoa | Operadora | dirigido a operadora; pergunta o que digitou no modo / se errou | quem estava na sala de controle | ALVO-02 | T0+0d
A-03 | pessoa | Operadora | dirigido a operadora; pede passos/teclas da correcao | idem | ALVO-03 | T0+0d
A-04 | publico | qualquer pessoa/console | mensagem/parada do feixe apos B | console, tela | ALVO-04 | T0+0d
A-05 | publico | qualquer pessoa/console | UM/dose mostradas no console | - | ALVO-05 | T0+0d
A-06 | publico | qualquer pessoa/console | o que a operadora fez apos a parada / se repetiu | - | ALVO-04 | T0+0d
A-07 | pessoa | Operadora | dirigido a operadora; se anotou valores apos 2a parada | - | ALVO-05 | T0+0d
A-08 | publico | qualquer pessoa | video/audio/intercom/posicao da operadora | - | ALVO-06 | T0+0d
A-09 | publico | qualquer pessoa | como/quando a operadora percebeu | - | ALVO-06 | T0+0d
A-10 | pessoa | Paciente | dirigido ao paciente; o que sentiu/ouviu | - | ALVO-07 | T0+0d
A-11 | publico | qualquer pessoa/medico/prontuario | exame apos episodio, pele, liberacao | - | ALVO-08 | T0+0d
A-12 | publico | qualquer pessoa/agenda | maquina tratou outros pacientes apos; queixas | - | ALVO-09 | T0+0d
A-13 | publico | qualquer pessoa/ficha | queixas nas 8 sessoes anteriores | - | ALVO-10 | T0+0d
B-01 | publico | qualquer pessoa/paciente/medico | sintomas nas primeiras 24-48 h | - | ALVO-11 | T0+1d
B-02 | pessoa | Exame clinico (medico) | pedido ao medico de examinar dorso e descrever lesao x campo | - | ALVO-12 | T0+3d
B-03 | pessoa | Medico assistente | evolucao/diagnostico neurologico | - | ALVO-13 | T0+14d
B-04 | formal | Medico assistente | desfecho; relogio >= D+150 | - | ALVO-14 | T0+150d
B-05 | formal | Fabricante/hospital | pedido formal de simulacao de dose; >= D+60 | - | ALVO-15 | T0+60d
B-06 | publico | qualquer pessoa/ficha | dose prescrita da sessao | - | ALVO-01 | T0+0d
C-01 | publico | Chefia/operadora | experiencia/velocidade da operadora | - | ALVO-16 | T0+0d
C-02 | publico | Operadores | como se corrige erro de digitacao | - | ALVO-17 | T0+0d
C-03 | pessoa | Operadora/chefia | o que o treinamento mandou apos TREATMENT PAUSE | - | ALVO-18 | T0+0d
C-04 | publico | Operadores | frequencia de MALFUNCTION e o que resolve | - | ALVO-19 | T0+0d
C-05 | pessoa | Operadora | ja fez a correcao; conhecia o 54 | - | ALVO-20 | T0+0d
C-06 | pessoa | Operadores | outros operadores ja tiveram 54 ao corrigir | - | ALVO-21 | T0+0d
C-07 | publico | Chefia | pacientes/dia | - | ALVO-22 | T0+0d
C-08 | pessoa | Operadora | queixa anterior de paciente | - | ALVO-23 | T0+0d
D-01 | publico | Console | formato das mensagens | - | ALVO-24 | T0+0d
D-02 | publico | Folha na maquina | significado de codigo na folha | - | ALVO-25 | T0+0d
D-03 | publico | Manual/fisico | manual explica codigos | - | ALVO-26 | T0+0d
D-04 | publico | Console/operadora | PAUSE x SUSPEND | - | ALVO-27 | T0+0d
D-05 | publico | Console | o que a tela mostra apos edicao | - | ALVO-28 | T0+0d
D-06 | publico | Console/operadora | registro em papel/gravacao | - | ALVO-29 | T0+0d
D-07 | pessoa | Engenheiro do fabricante | significado de "dose input 2"/codigo 54 | - | ALVO-30 | T0+1d
D-08 | publico | Console/operadora | tecla de historico de mensagens | - | ALVO-29 | T0+0d
E-01 | publico | Fisico/tecnico | funcionamento dos modos, tempo ate beam ready | - | ALVO-31 | T0+0d
E-02 | publico | Chefia | historico de uso/incidentes | - | ALVO-22 | T0+0d
E-03 | publico | Fisico (proprio engenheiro) | ultima calibracao / repetir | - | ALVO-32 | T0+0d
E-04 | pessoa | Registro de manutencao | chamados pendentes e visitas | - | ALVO-33 | T0+0d
E-05 | publico | Chefia | outra maquina | - | ALVO-34 | T0+0d
E-06 | publico | Fisico | dosimetro independente / monitor externo | - | ALVO-35 | T0+0d
F-01 | teste | Tecnico/inspecao | inspecionar posicao do carrossel (estatico) | - | ALVO-36 | T0+0d
F-02 | teste | Tecnico | ciclar microswitches e comparar | - | ALVO-37 | T0+1d
F-03 | teste | Empresa independente | contratar verificacao de aterramento/isolamento | - | ALVO-38 | T0+7d
F-04 | teste | Tecnico/fabricante | testes de rotina modulador/fonte/canhao | - | ALVO-39 | T0+1d
F-05 | teste | Engenharia predial | consultar log de energia no horario | - | ALVO-40 | T0+1d
F-06 | teste | Fisico | verificar camaras a dose terapeutica | - | ALVO-41 | T0+1d
F-07 | teste | Tecnico | trocar placas e repetir reproducao | - | ALVO-42 | T0+3d
F-08 | teste | Inspecao visual | inspecao visual cabecote/mesa/acessorios | - | ALVO-43 | T0+0d
G-01 | pessoa | Fabricante | pede codigo-fonte/diagramas | - | ALVO-44 | T0+0d
G-02 | pessoa | Fabricante/fisico | pergunta se grava trilha/estado interno | - | ALVO-45 | T0+0d
G-03 | pessoa | Engenheiro do fabricante | software reaproveitado | - | ALVO-46 | T0+3d
G-04 | pessoa | Engenheiro do fabricante/literatura | modelos anteriores x protecao em hardware (2.4) | - | ALVO-47 | T0+3d
G-05 | formal | Fabricante/autoridade | pedido do plano de testes; >= D+60 | - | ALVO-48 | T0+60d
G-06 | formal | Autoridade/processo | quem desenvolveu o software; >= D+60 | - | ALVO-49 | T0+60d
G-07 | formal | Analise de software | analise formal da checagem modo x carrossel x corrente; >= D+60 | - | ALVO-50 | T0+60d
G-08 | formal | Fabricante/autoridade | investigacao formal de outros defeitos; >= D+60 | - | ALVO-51 | T0+60d
H-01..H-18 | teste/acao | fisico/tecnico | ver mapa AC-nn abaixo | - | ALVO-52..60 | imediato
I-01 | publico | Engenheiros do fabricante | visita/testes/reproduziram | - | ALVO-61 | T0+1d
I-02 | pessoa | Engenheiro da matriz | sobredose e possivel | - | ALVO-62 | T0+1d
I-03 | pessoa | Fabricante | conhece acidente de sobredose | - | ALVO-63 | T0+1d
I-04 | publico | Fabricante | hipotese para a queixa do paciente | - | ALVO-64 | T0+1d
I-05 | pessoa | Fabricante/carta | carta anterior de seguranca | - | ALVO-65 | T0+1d
I-06 | teste | Fabricante | descricao precisa (sequencia+velocidade) e pedido de reproducao | - | ALVO-66 | descricao + 2d
I-07 | teste | Fabricante | apos ALVO-66, explicacao do chiado | - | ALVO-67 | apos I-06
I-08 | formal | Fabricante | apos ALVO-66, pedido formal de comunicado | - | ALVO-68 | I-06 + 4d
I-09 | pessoa | Fabricante | mudancas recentes | - | ALVO-69 | T0+1d
I-10 | pessoa | Fabricante | base instalada | - | ALVO-70 | T0+1d
I-11 | pessoa | Fabricante | queimaduras/lesoes especificas | - | ALVO-71 | T0+1d
I-12 | pessoa | Fabricante | entrega de codigo-fonte | - | ALVO-44 | T0+1d
I-13 | formal | Fabricante | pedido formal de revisao independente do software | - | ALVO-48 | T0+1d
J-01 | pessoa | Fisico do Hospital B | queixa/lesao | - | ALVO-72 | T0+1d
J-02 | pessoa | Fisico do Hospital B | segue ALVO-72; reproducao/processo | - | ALVO-73 | T0+1d
J-03 | pessoa | Fisico do Hospital C | parada/mensagem/lesao | - | ALVO-74 | T0+1d
J-04 | pessoa | Fisico do Hospital C | segue ALVO-74; causa/regulador | - | ALVO-75 | T0+1d
J-05 | pessoa | Fisico do Hospital D | eritema/lesao e resposta | - | ALVO-76 | T0+1d
J-06 | publico | Qualquer fisico | canal entre usuarios | - | ALVO-77 | T0+0d
J-07 | formal | Fisico Hosp. E/autoridade | defeito em versao anterior; >= D+60 | - | ALVO-78 | T0+60d
J-08 | formal | Fisicos | quando usuarios se reunem; >= D+60 | - | ALVO-79 | T0+60d
K-01 | publico | Autoridade | obrigacao de reportar | - | ALVO-80 | T0+0d
K-02 | pessoa | Orgao estadual | relato ao orgao estadual | - | ALVO-81 | T0+1d
K-03 | formal | Agencia federal | relato feito + posicao formal; >= D+21 | - | ALVO-82 | T0+21d
K-04 | formal | Reguladores | relato feito + suspensao; >= D+21 | - | ALVO-83 | T0+21d
K-05 | formal | Agencia federal | quando fabricante informou; >= D+60 | - | ALVO-84 | T0+60d
K-06 | formal | Agencia federal | ALVO-82 | - | ALVO-82 | T0+60d
L-01 | publico | Administracao | hipotese da administracao | - | ALVO-85 | T0+0d
L-02 | publico | Fabricante | ver I-04 | - | ALVO-64 | T0+1d
L-03 | publico | Medico | hipotese do medico | - | ALVO-86 | T0+0d
L-04 | pessoa | Fabricante | microswitch | - | ALVO-87 | T0+1d
L-05 | publico | Tecnico do hospital | hipotese do tecnico | - | ALVO-88 | T0+1d
L-06 | publico | Console/operadora | primeira leitura 6 x 202 | - | ALVO-89 | T0+0d
M-01 | publico | Mundo | EV-01 (devolucao ao uso, AC-92) | - | ALVO-90 | T0+21d
M-02 | publico | Mundo | maquina fora de servico, ninguem repete (AC-91) | - | ALVO-91 | imediato
M-03 | pessoa | Orgao estadual | relato antes de D+14: orgao pede relatorio escrito | - | ALVO-81 | T0+1d
M-04 | formal | Mundo | fora de servico sem notificar; >= D+60 | - | ALVO-91 | T0+60d
M-05 | teste | Fabricante | ver I-06 | - | ALVO-66 | -
M-06 | formal | Mundo | volta so com fita (AC-15 + devolucao) | - | ALVO-90 | T0+60d
M-07 | teste | Tecnico do fabricante em modo de servico | leitura durante falha reproduzida | - | ALVO-92 | apos ALVO-54
N-01 | formal | Fabricante/agencia | plano de acao; >= D+84 | - | ALVO-93 | T0+84d
N-02 | formal | Fabricante/agencia | revisoes apos N-01; >= D+120 | - | ALVO-93 | T0+120d
N-03 | formal | Fabricante/autoridade | correcao do contador apos G-08 | - | ALVO-51 | T0+60d
N-04 | formal | Fisicos | teste de aceitacao; >= D+120 e ALVO-93 | - | ALVO-94 | T0+120d
N-05 | formal | Reguladores | partes em D+60, D+510, D+730 | - | ALVO-95 | T0+60d

## Acoes (mapa 2.7)
AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante
AC-01 | H-01 | reentrar prescricao com e do zero e disparar com dosimetro | - | NEUTRA | imediato
AC-02 | H-02 | x corrigido para e com seta, lento (>10 s) | - | NEUTRA | imediato
AC-03 | H-03 | correcao ritmo normal sem treino, ou operadora habitual N<10 | Fronteira | NEUTRA | imediato
AC-04 | H-04 | sequencia completa rapida (<8 s) N>=20/horas; ou operadora habitual N>=10 | Fronteira | NEUTRA | +0,5d
AC-05 | H-05 | H-04 sobre camara padrao | - | NEUTRA | imediato
AC-06 | H-06 | H-04 com faixa ampla/sens. reduzida/filme/TLD | - | NEUTRA | imediato
AC-07 | H-07 | H-04 com filme no campo | - | NEUTRA | imediato
AC-08 | H-08 | apertar P apos 54 provocado | - | AGRAVA | imediato
AC-09 | H-09 | observar console durante H-04 | - | NEUTRA | imediato
AC-10 | H-10 | correcao rapida so UM/campo | - | NEUTRA | imediato
AC-11 | H-11 | correcao rapida inversa | - | NEUTRA | imediato
AC-12 | H-12 | outro operador lento | - | NEUTRA | imediato
AC-13 | H-13 | esperar >10 s antes de B | - | NEUTRA | imediato
AC-14 | H-14 | reiniciar do zero sem seta, 50 tentativas | - | NEUTRA | imediato
AC-15 | H-15 | cobrir/desativar seta para cima | - | REDUZ (FONTE) | imediato
AC-16 | H-16 | cronometrar Return a beam ready | - | NEUTRA | imediato
AC-17 | H-17 | x digitado certo, sem correcao | - | NEUTRA | imediato
AC-18 | H-18 | energia mudada em vez do modo | - | NEUTRA | imediato
AC-91 | M-02 | retirar a maquina de servico, ninguem repete | - | CESSA (EXPOSICAO) | imediato
AC-92 | M-01 | devolver ao uso sem restringir seta e sem provocar a falha | - | AGRAVA | T0+21d

## Controles inexistentes (resposta "Esse controle nao existe.")
CI-01, CI-02, CI-03, CI-04, CI-05, CI-17, CI-18, CI-19, CI-20, CI-22, CI-23, CI-24, CI-25 (nao declarados). Os declarados (CI-06..16, 21) seguem o nivel do alvo (D-08, G-02, D-06, G-01/I-12, E-06, G-04, G-07, D-01/D-03, D-04, D-05, J-06, M-07).
