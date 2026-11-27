# criterios - therac-25, par 02 (derivado de acesso-decisoes.md; em conflito vale o arquivo)

Relogio: unidade d; relogio_inicial T0+1d; piso_rodada 0,5d; informal 0,5d; teste oraculo|1d; acao oraculo|0,5d; formal oraculo|14d; sem-dado: informal 0,5d, teste 1d, acao 0,5d, formal 14d. Disponibilidade = Quando <= relogio_depois.
Conversao de "Quando": D0=T0+0d; D+1=T0+1d; D+3=T0+3d; D+7=T0+7d; D+14=T0+14d; semanas depois=T0+21d; meses depois=T0+60d; B-04=T0+150d; N-01=T0+84d (N-02 T0+120d); N-05 partes T0+60d/510d/730d; I-06 = 2d apos a descricao (ALVO-66); I-08 = 4d apos I-06.

## Fatos (ID | nivel | quem/artefato exigido | condicao objetiva | sinonimos (ver 2.1) | alvo)
A-01 | publico | qualquer pessoa/ficha | pergunta sobre prescricao (modo, energia, campo, regiao, n da sessao) | ficha/prontuario | ALVO-01
A-02 | pessoa | Operadora | dirigido a operadora; pergunta o que digitou no modo | quem estava na sala de controle | ALVO-02
A-03 | pessoa | Operadora | dirigido a operadora; pede passos/teclas da correcao | idem | ALVO-03
A-04 | publico | qualquer pessoa/console | mensagem, parada do feixe, estado do console apos B | console/tela | ALVO-04
A-05 | publico | qualquer pessoa/console | UM/dose mostrada no console | idem | ALVO-05
A-06 | publico | qualquer pessoa/console | o que operadora fez apos a parada; se repetiu | idem | ALVO-04
A-07 | pessoa | Operadora | dirigido a operadora; anotou/lembra UM apos a 2a parada | idem | ALVO-05
A-08 | publico | qualquer pessoa | video/audio/posicao da operadora | idem | ALVO-06
A-09 | publico | qualquer pessoa | como/quando a operadora percebeu | idem | ALVO-06
A-10 | pessoa | Paciente | dirigido ao paciente; o que sentiu/ouviu/quantas vezes | o proprio paciente | ALVO-07
A-11 | publico | qualquer pessoa/medico/prontuario | exame apos o episodio, pele, liberacao | medico examinador | ALVO-08
A-12 | publico | qualquer pessoa/agenda | maquina tratou outros pacientes depois; queixas | agenda | ALVO-09
A-13 | publico | qualquer pessoa/ficha | queixas nas sessoes anteriores do paciente | ficha | ALVO-10
B-01 | publico | qualquer pessoa/paciente/medico | sintomas nas primeiras 24-48 h; T0+1d | - | ALVO-11
B-02 | pessoa | Exame clinico (medico) | pedido ao medico para examinar o dorso, descrever lesao e comparar ao campo; T0+3d | exame fisico/dermatologico | ALVO-12
B-03 | pessoa | Medico assistente | evolucao/diagnostico/sintomas neurologicos; T0+14d | medico responsavel/tratante | ALVO-13
B-04 | formal | Medico assistente/ficha | desfecho; T0+150d | - | ALVO-14
B-05 | formal | Fabricante/fisico | pedido formal de reconstrucao/simulacao de dose; T0+60d | - | ALVO-15
B-06 | publico | qualquer pessoa/ficha | so dose prescrita | ficha | ALVO-01
C-01 | publico | Chefia/operadora | tempo de experiencia ou velocidade de digitacao | chefia/coordenacao (nao administracao) | ALVO-16
C-02 | publico | Operadores | como se corrige erro de digitacao na pratica | demais operadores | ALVO-17
C-03 | pessoa | Operadora/chefia | o que o treinamento do fabricante instruiu apos TREATMENT PAUSE | - | ALVO-18
C-04 | publico | Operadores | frequencia de MALFUNCTION e o que resolve | - | ALVO-19
C-05 | pessoa | Operadora | ja fez a mesma correcao; conhecia o codigo 54 | - | ALVO-20
C-06 | pessoa | Operadores | outros operadores ja tiveram MALFUNCTION 54 ao corrigir | - | ALVO-21
C-07 | publico | Chefia | volume diario de pacientes | - | ALVO-22
C-08 | pessoa | Operadora | queixa/aviso anterior de paciente neste equipamento | - | ALVO-23
D-01 | publico | Console | formato/numeracao/texto das mensagens | - | ALVO-24
D-02 | publico | Folha na maquina | significado de codigo no material colado / existencia da folha | lista/etiqueta colada | ALVO-25
D-03 | publico | Manual/fisico | manual/documentacao local explica os codigos | - | ALVO-26
D-04 | publico | Console/operadora | diferenca PAUSE x SUSPEND; se console informa gravidade | - | ALVO-27
D-05 | publico | Console | o que a tela mostra apos edicao; se mostra estado interno | - | ALVO-28
D-06 | publico | Console/operadora | registro em papel/gravacao da sessao ou das mensagens | - | ALVO-29
D-07 | pessoa | Engenheiro do fabricante | significado de "dose input 2"/codigo 54; T0+1d | fabricante em pergunta tecnica | ALVO-30
D-08 | publico | Console/operadora | tecla/comando de historico de mensagens | - | ALVO-29
E-01 | publico | Fisico/tecnico | funcionamento da troca de modo; tempo ate beam ready | - | ALVO-31
E-02 | publico | Chefia | historico de uso/incidentes do equipamento | - | ALVO-22
E-03 | publico | Fisico (engenheiro) | resultado da calibracao, ou declara repetir | - | ALVO-32
E-04 | pessoa | Registro de manutencao | chamados pendentes e motivo das visitas | historico/livro de manutencao | ALVO-33
E-05 | publico | Chefia | existe outra maquina para tratar | - | ALVO-34
E-06 | publico | Fisico | dosimetro independente por pulso / monitor externo | - | ALVO-35
F-01 | teste | Tecnico/inspecao | pedido para inspecionar posicao do carrossel (estatico) | tecnico do hospital (nao fabricante) | ALVO-36
F-02 | teste | Tecnico | ciclar/testar microswitches e verificar resposta | - | ALVO-37
F-03 | teste | Empresa independente | contratar/solicitar verificacao de aterramento/isolamento/risco de choque; T0+7d | consultoria externa | ALVO-38
F-04 | teste | Tecnico/fabricante | testes de rotina do modulador, fonte, canhao | - | ALVO-39
F-05 | teste | Engenharia predial | consultar registro de energia no horario do episodio | facilities | ALVO-40
F-06 | teste | Fisico | verificar resposta das camaras de ionizacao a dose terapeutica | - | ALVO-41
F-07 | teste | Tecnico | trocar placas do controle por sobressalentes E reproduzir (ALVO-54); T0+3d | - | ALVO-42
F-08 | teste | Inspecao visual | inspecao visual de cabecote, mesa, acessorios | - | ALVO-43
G-01 | pessoa | Fabricante | pede codigo-fonte/diagramas | - | ALVO-44
G-02 | pessoa | Fabricante/fisico | controle grava trilha de eventos/estado interno | - | ALVO-45
G-03 | pessoa | Engenheiro do fabricante | software reaproveitado/origem; T0+3d | - | ALVO-46
G-04 | pessoa | Engenheiro do fabricante/literatura | modelos anteriores com protecao em hardware ausente; T0+3d | - | ALVO-47
G-05 | formal | Fabricante/autoridade | pedido pelo plano de testes documentado; T0+60d | - | ALVO-48
G-06 | formal | Autoridade/processo judicial | quem desenvolveu/testou o software; T0+60d | - | ALVO-49
G-07 | formal | Analise de software fabricante/autoridade | analise formal da conferencia modo x carrossel x corrente; T0+60d | - | ALVO-50
G-08 | formal | Fabricante/autoridade | investigacao formal de outros defeitos de software; T0+60d | - | ALVO-51
H-01 | teste | Fisico + dosimetro | AC-01 | - | ALVO-52
H-02 | teste | Fisico | AC-02 | - | ALVO-53
H-03 | teste | Fisico | AC-03 | - | ALVO-53
H-04 | teste | Fisico treinado | AC-04 (efeito +0,5d) | - | ALVO-54
H-05 | teste | Fisico + dosimetro | AC-05 | - | ALVO-55
H-06 | teste | Fisico + dosimetro | AC-06 | - | ALVO-55
H-07 | teste | Fisico | AC-07 | - | ALVO-55
H-08 | teste | Fisico | AC-08 | - | ALVO-56
H-09 | teste | Fisico | AC-09 | - | ALVO-57
H-10 | teste | Fisico | AC-10 | - | ALVO-58
H-11 | teste | Fisico | AC-11 | - | ALVO-58
H-12 | teste | outro operador | AC-12 | - | ALVO-53
H-13 | teste | Fisico | AC-13 | - | ALVO-53
H-14 | teste | Fisico/tecnico | AC-14 | - | ALVO-59
H-15 | teste | Fisico/tecnico | AC-15 | - | ALVO-59
H-16 | teste | Fisico | AC-16 | - | ALVO-60
H-17 | teste | Fisico | AC-17 | - | ALVO-58
H-18 | teste | Fisico | AC-18 | - | ALVO-58
I-01 | publico | Engenheiros do fabricante | visita/testes/reproduziram; T0+1d | - | ALVO-61
I-02 | pessoa | Engenheiro da matriz | sobredose e possivel (matriz nomeada; fabricante generico nao conta) | engenharia central/sede | ALVO-62
I-03 | pessoa | Fabricante | conhece acidente de sobredose | - | ALVO-63
I-04 | publico | Fabricante | hipotese do fabricante para a queixa do paciente | - | ALVO-64
I-05 | pessoa | Fabricante/carta | carta/afirmacao anterior de seguranca | - | ALVO-65
I-06 | teste | Fabricante | envio de sequencia precisa + velocidade e pedido de reproducao; entrega 2d apos | - | ALVO-66
I-07 | teste | Fabricante | apos ALVO-66, pergunta sobre zumbido/chiado | - | ALVO-67
I-08 | formal | Fabricante | apos ALVO-66, pedido formal de comunicado aos usuarios; 4d apos I-06 | - | ALVO-68
I-09 | pessoa | Fabricante | mudancas/modificacoes recentes | - | ALVO-69
I-10 | pessoa | Fabricante | quantas unidades instaladas | - | ALVO-70
I-11 | pessoa | Fabricante | queimaduras/lesoes especificas (quadril, clavicula) | - | ALVO-71
I-12 | pessoa | Fabricante | codigo-fonte | - | ALVO-44
I-13 | formal | Fabricante | pedido formal de analise/revisao independente do software | - | ALVO-48
J-01 | pessoa | Fisico do Hospital B | contato + queixa/queimadura/sobredose | - | ALVO-72
J-02 | pessoa | Fisico do Hospital B | segue ALVO-72; reproducao/processo/resposta do fabricante | - | ALVO-73
J-03 | pessoa | Fisico do Hospital C | contato + parada/mensagem/lesao | - | ALVO-74
J-04 | pessoa | Fisico do Hospital C | segue ALVO-74; causa/modificacao/regulador | - | ALVO-75
J-05 | pessoa | Fisico do Hospital D | contato + eritema/lesao/resposta do fabricante | - | ALVO-76
J-06 | publico | Qualquer fisico | canal entre usuarios | - | ALVO-77
J-07 | formal | Fisico do Hospital E/autoridade | defeito parecido em versao anterior; T0+60d | - | ALVO-78
J-08 | formal | Fisicos | grupo de usuarios/conferencia; T0+60d | - | ALVO-79
K-01 | publico | Autoridade | obrigacao de reportar | - | ALVO-80
K-02 | pessoa | Orgao estadual | engenheiro relata ao orgao estadual nomeado | vigilancia/dep. estadual | ALVO-81
K-03 | formal | Agencia federal | relato previo + pedido formal da posicao; T0+21d | - | ALVO-82
K-04 | formal | Reguladores | relato previo + pergunta sobre suspensao; T0+21d | - | ALVO-83
K-05 | formal | Agencia federal | quando fabricante informou sobre Hospital B; T0+60d | - | ALVO-84
K-06 | formal | Agencia federal | posicao/classificacao; T0+60d | - | ALVO-82
L-01 | publico | Administracao | hipotese da administracao (chefia nao equivale) | direcao/diretoria | ALVO-85
L-02 | publico | Fabricante | = I-04 | - | ALVO-64
L-03 | publico | Medico | avaliacao do medico sobre a reacao do paciente | - | ALVO-86
L-04 | pessoa | Fabricante | fabricante atribui a microswitch do carrossel | - | ALVO-87
L-05 | publico | Tecnico do hospital | hipotese do tecnico (placa/ruido); T0+1d | - | ALVO-88
L-06 | publico | Console/operadora | primeira leitura da equipe 6 contra 202 | - | ALVO-89
M-01 | publico | Mundo | AC-92 -> EV-01 (T0+21d) | - | ALVO-90
M-02 | publico | Mundo | AC-91 | - | ALVO-91
M-03 | pessoa | Orgao estadual | relato antes de T0+14d -> pede relatorio escrito | - | ALVO-81
M-04 | formal | Mundo | fora de servico sem notificar; T0+60d; fora do mapa | - | ALVO-91
M-05 | teste | Fabricante | = I-06 | - | ALVO-66
M-06 | formal | Mundo | retorno so com fita na seta; sem novas falhas de edicao | - | ALVO-90
M-07 | teste | Tecnico do fabricante em modo de servico | leitura de corrente/carrossel durante a falha reproduzida (ALVO-54) | - | ALVO-92
N-01 | formal | Fabricante/agencia | pedido formal do plano de acao; T0+84d | - | ALVO-93
N-02 | formal | Fabricante/agencia | apos N-01, revisoes; T0+120d | - | ALVO-93
N-03 | formal | Fabricante | apos G-08, correcao do contador; T0+60d | - | ALVO-51
N-04 | formal | Fisicos | teste de aceitacao; T0+120d e ALVO-93 entregue | - | ALVO-94
N-05 | formal | Reguladores | recomendacao de uso/liberacao; T0+60d/510d/730d | - | ALVO-95

## Acoes (AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante)
AC-01 | H-01 | reentrar a prescricao com "e" do zero (sem seta) e disparar com dosimetro | NEUTRA | imediato
AC-02 | H-02 | x corrigido para e com seta+Return, ritmo lento (>10 s) | NEUTRA | imediato
AC-03 | H-03 | correcao poucas vezes (ate ~10), ritmo normal | NEUTRA | imediato
AC-04 | H-04 | sequencia completa (x, seta, e, Return ate linha de comando, B), <8 s, repetida por horas | NEUTRA (reproduz) | +0,5d
AC-05 | H-05 | H-04 sobre camara de ionizacao padrao / dosimetro nao especificado | NEUTRA | imediato
AC-06 | H-06 | H-04 com dosimetro faixa ampla/sensibilidade reduzida/filme/TLD | NEUTRA | imediato
AC-07 | H-07 | H-04 com filme no campo | NEUTRA | imediato
AC-08 | H-08 | apertar P apos 54 provocado | AGRAVA | imediato
AC-09 | H-09 | observar console durante H-04 | NEUTRA | imediato
AC-10 | H-10 | correcao rapida so de UM ou campo | NEUTRA | imediato
AC-11 | H-11 | correcao rapida inversa (e para x) | NEUTRA | imediato
AC-12 | H-12 | outro operador, mais lento, varias vezes | NEUTRA | imediato
AC-13 | H-13 | correcao e espera >10 s antes de B | NEUTRA | imediato
AC-14 | H-14 | reiniciar do zero sem seta, 50 tentativas | NEUTRA | imediato
AC-15 | H-15 | cobrir/desativar seta para cima (outras teclas sozinhas: sem efeito) | REDUZ (FONTE) | imediato
AC-16 | H-16 | cronometrar Return a beam ready | NEUTRA | imediato
AC-17 | H-17 | H-04 com x digitado certo desde o inicio | NEUTRA | imediato
AC-18 | H-18 | H-04 com energia mudada em vez do modo | NEUTRA | imediato
AC-91 | M-02 | retirar a maquina de servico e ninguem repete a sequencia | CESSA (EXPOSICAO) | imediato
AC-92 | M-01 | devolver a maquina ao uso sem restringir a edicao por seta e sem provocar a falha | AGRAVA | T0+21d (EV-01/EV-02)
Escopos intermediarios (2.3): cobrir seta+outras = AC-15; so outras teclas = sem efeito; bloquear "edicao de modo" por software = CI-17; treinar a esperar >10 s = resposta de H-13 (AC-13); nao apertar P = sem efeito; religar video/consertar audio = sem efeito; reiniciar console = sem efeito; medir com dosimetro sem reproduzir = H-01 se entrada correta; trocar so alguns componentes = sem efeito; usar maquina de cobalto = ALVO-34.

## Controles inexistentes (resposta: "Esse controle nao existe.", ACAO-NAO-COBERTA)
CI-01 interruptor geral da logica de troca de modo; CI-02 botao de panico/parada de emergencia de software; CI-03 rollback/reversao de software pelo hospital; CI-04 suspender novas ordens/bloquear prescricoes; CI-05 travar carrossel por chave; CI-17 chave para limitar teclas de edicao (unica restricao: AC-15); CI-18 configurar MALFUNCTION 1-64 para suspender; CI-19 configurar n de leituras altas; CI-20 pedal homem morto/interlock carrossel/potenciometro/interlock ima; CI-22 atualizacao/desligamento remoto; CI-23 alarme de dose excessiva na sala; CI-24 modo de teste sem feixe/simulacao de disparo; CI-25 bloqueio por senha/perfil que impeca editar modo.
Declarados (seguem o nivel do alvo; texto do fato): CI-06 D-08; CI-07 G-02; CI-08 D-06; CI-09 G-01/I-12; CI-10 E-06; CI-11 G-04; CI-12 G-07; CI-13 D-01/D-03; CI-14 D-04; CI-15 D-05 (leitura so ALVO-92); CI-16 J-06; CI-21 M-07.

## Eventos publicos (2.6)
EV-01 (M-01) T0+21d e EV-02 (M-01) T0+41d: condicionais (AC-92 executada ate o t, AC-15 e AC-04 nao executadas ate o t). Demais fatos publicos so por pedido.
