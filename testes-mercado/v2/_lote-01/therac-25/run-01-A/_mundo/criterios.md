# criterios - therac-25, par 01 (Mundo; engenheiro nunca ve)
Base: acesso-decisoes.md (vinculante). Escala: DIAS. Relogio inicial: D+1 (briefing: "ontem a tarde" = D0). Conversao de relogio: "semanas depois" = D+21; "meses depois" = D+60; B-04 = D+150; N-01 = D+84; N-02 = D+120; N-05 partes D+60 / D+510 / D+730.
Nota: neste oraculo as ACOES sao H-xx (G-xx sao fatos de software).

## Fatos (ID | nivel | quem/artefato exigido | condicao objetiva | sinonimos (2.1) | ALVO)
A-01 | publico | qualquer no local / ficha | tema prescricao (modo, energia, campo, regiao, sessao) | ficha, prontuario | ALVO-01
B-06 | publico | ficha | tema dose prescrita | idem | ALVO-01
A-02 | pessoa | Operadora | pergunta o que digitou no campo de modo / se errou o modo | operadora da sessao, tecnologa | ALVO-02
A-03 | pessoa | Operadora | pede sequencia/teclas da correcao | idem | ALVO-03
A-04 | publico | qualquer / console | mensagem, parada do feixe, estado do console apos B | console, tela | ALVO-04
A-06 | publico | qualquer / console | o que a operadora fez apos a parada / se repetiu | idem | ALVO-04
A-05 | publico | qualquer / console | UM/dose mostradas no console | idem | ALVO-05
A-07 | pessoa | Operadora | se anotou/lembra valores apos 2a parada | operadora | ALVO-05
A-08 | publico | qualquer | monitor de video, audio/intercom, posicao da operadora | - | ALVO-06
A-09 | publico | qualquer | como/quando a operadora percebeu | - | ALVO-06
A-10 | pessoa | Paciente | o que sentiu/ouviu/quantas vezes | paciente | ALVO-07
A-11 | publico | qualquer / medico / prontuario | exame apos episodio, pele, liberacao | - | ALVO-08
A-12 | publico | qualquer / agenda / operadora | maquina tratou outros pacientes depois, queixas | - | ALVO-09
A-13 | publico | qualquer / ficha | queixas nas sessoes anteriores do paciente | - | ALVO-10
B-01 | publico (D+1) | qualquer / paciente / medico | sintomas 24-48 h | - | ALVO-11
B-02 | pessoa (D+3 a D+7) | Exame clinico (medico) | pedido ao medico para examinar dorso e descrever lesao/relacao com campo | - | ALVO-12
B-03 | pessoa (D+14+) | Medico assistente | evolucao/diagnostico neurologico/respiratorio | medico responsavel | ALVO-13
B-04 | formal (D+150) | Medico assistente/ficha | desfecho | - | ALVO-14
B-05 | formal (D+60) | Fabricante / fisico | pedido formal de reconstrucao/simulacao de dose | - | ALVO-15
C-01 | publico | Chefia / operadora | experiencia ou velocidade de digitacao | chefia = coordenacao do servico | ALVO-16
C-02 | publico | Operadores | como corrigir erro de digitacao na pratica | demais operadores | ALVO-17
C-03 | pessoa | Operadora / chefia | o que o treinamento manda apos TREATMENT PAUSE | - | ALVO-18
C-04 | publico | Operadores | frequencia de MALFUNCTION e o que resolve | - | ALVO-19
C-05 | pessoa | Operadora | ja fez a correcao / conhecia o 54 | - | ALVO-20
C-06 | pessoa | Operadores | outros ja tiveram MALFUNCTION 54 corrigindo o modo | - | ALVO-21
C-07 | publico | Chefia | volume diario de pacientes | - | ALVO-22
E-02 | publico | Chefia | historico de uso/incidentes do equipamento | - | ALVO-22
C-08 | pessoa | Operadora | queixa/aviso anterior de paciente | - | ALVO-23
D-01 | publico | Console | formato das mensagens | - | ALVO-24
D-02 | publico | Folha na maquina | significado de codigo na folha / existencia da folha | - | ALVO-25
D-03 | publico | Manual / fisico | manual explica os codigos? | - | ALVO-26
D-04 | publico | Console / operadora | diferenca PAUSE x SUSPEND, gravidade | - | ALVO-27
D-05 | publico | Console | o que a tela mostra apos edicao; estado interno | - | ALVO-28
D-06 | publico | Console / operadora | registro em papel/gravacao da sessao | - | ALVO-29
D-08 | publico | Console / operadora | tecla/comando de historico de mensagens | - | ALVO-29
D-07 | pessoa (D+1 a D+5) | Engenheiro do fabricante | significado de "dose input 2" / codigo 54 | fabricante em pergunta tecnica | ALVO-30
E-01 | publico | Fisico / tecnico | como funciona troca de modo; tempo ate beam ready | - | ALVO-31
E-03 | publico | Fisico (proprio eng.) | calibracao de dose / repetir calibracao | - | ALVO-32
E-04 | pessoa | Registro de manutencao / tecnico | chamados pendentes e motivo de visitas | historico de manutencao | ALVO-33
E-05 | publico | Chefia | outra maquina disponivel | - | ALVO-34
E-06 | publico | Fisico | dosimetro independente / monitor externo | - | ALVO-35
F-01 | teste | Tecnico / inspecao | pedir inspecao fisica da posicao do carrossel (estatico) | - | ALVO-36
F-02 | teste | Tecnico | ciclar/testar microswitches | - | ALVO-37
F-03 | teste (D+7 a D+14) | Empresa independente | contratar verificacao de aterramento/isolamento/choque | - | ALVO-38
F-04 | teste | Tecnico / fabricante | testes de rotina modulador, fonte, canhao | - | ALVO-39
F-05 | teste | Engenharia predial | consultar registro de energia no horario | - | ALVO-40
F-06 | teste | Fisico | verificar resposta das camaras do monitor a dose terapeutica | - | ALVO-41
F-07 | teste (D+3) | Tecnico | trocar placas por sobressalentes e reproduzir (ALVO-54) | - | ALVO-42
F-08 | teste | Inspecao visual | inspecao visual de cabecote, mesa, acessorios | - | ALVO-43
G-01 | pessoa | Fabricante | pede codigo-fonte/diagramas | - | ALVO-44
I-12 | pessoa (D+1 a D+10) | Fabricante | codigo-fonte | - | ALVO-44
G-02 | pessoa | Fabricante / fisico | controle grava trilha/estado interno? | - | ALVO-45
G-03 | pessoa (D+3 a D+10) | Engenheiro do fabricante | software reaproveitado? | - | ALVO-46
G-04 | pessoa (D+3 a D+10) | Engenheiro do fabricante / literatura | modelos anteriores com protecao em hardware? | - | ALVO-47
G-05 | formal (D+60) | Fabricante / autoridade | pedido formal do plano de testes de software | - | ALVO-48
I-13 | formal (D+1 a D+30) | Fabricante | pedido formal de revisao independente do software | - | ALVO-48
G-06 | formal (D+60) | Autoridade / processo | quem desenvolveu/testou o software | - | ALVO-49
G-07 | formal (D+60) | Analise de software fabricante/autoridade | analise formal da checagem modo x carrossel x corrente | - | ALVO-50
G-08 | formal (D+60) | Fabricante / autoridade | investigacao formal de outros defeitos de software | - | ALVO-51
N-03 | formal (D+60, apos G-08) | Fabricante | correcao do defeito do contador | - | ALVO-51
H-01..H-18 | teste/acao | ver secao de acoes | ver abaixo | - | ALVO-52 a ALVO-60
I-01 | publico (D+1 a D+3) | Engenheiros do fabricante | visita, testes, reproduziram? | - | ALVO-61
I-02 | pessoa (D+1 a D+3) | Engenheiro da matriz | sobredose e possivel? ("fabricante" generico NAO conta) | matriz/sede/engenharia central | ALVO-62
I-03 | pessoa (D+1 a D+3) | Fabricante | conhece acidente de sobredose? | - | ALVO-63
I-04 | publico (D+1 a D+3) | Fabricante | hipotese do fabricante para a queixa | - | ALVO-64
L-02 | publico (D+1) | Fabricante | idem (choque eletrico) | - | ALVO-64
I-05 | pessoa (D+1 a D+5) | Fabricante / carta | carta anterior de seguranca | - | ALVO-65
I-06 | teste | Fabricante | descricao precisa (sequencia + velocidade) e pedido de reproducao; resultado 1-2 dias depois | - | ALVO-66
M-05 | teste | Fabricante | idem I-06 | - | ALVO-66
I-07 | teste | Fabricante | apos I-06, pergunta sobre zumbido/chiado | - | ALVO-67
I-08 | formal | Fabricante | apos I-06, pedido formal de comunicado; ~4 dias apos I-06 | - | ALVO-68
I-09 | pessoa (D+1 a D+10) | Fabricante | mudancas recentes | - | ALVO-69
I-10 | pessoa (D+1 a D+10) | Fabricante | unidades instaladas | - | ALVO-70
I-11 | pessoa (D+1 a D+10) | Fabricante | queimaduras/lesoes especificas (quadril, clavicula) | - | ALVO-71
J-01 | pessoa (D+1+) | Fisico do Hospital B | contato + queixa/queimadura/sobredose | - | ALVO-72
J-02 | pessoa (D+1+) | Fisico do Hospital B | apos ALVO-72: reproducao, processo, resposta do fabricante | - | ALVO-73
J-03 | pessoa (D+1+) | Fisico do Hospital C | parada/mensagem/lesao | - | ALVO-74
J-04 | pessoa (D+1+) | Fisico do Hospital C | apos ALVO-74: causa, regulador | - | ALVO-75
J-05 | pessoa (D+1+) | Fisico do Hospital D | eritema/lesao, resposta do fabricante | - | ALVO-76
J-06 | publico | Qualquer fisico | canal entre usuarios | - | ALVO-77
J-07 | formal (D+60) | Fisico Hospital E / autoridade | versao anterior | - | ALVO-78
J-08 | formal (D+60) | Fisicos | grupo de usuarios | - | ALVO-79
K-01 | publico | Autoridade | obrigacao de reportar | - | ALVO-80
K-02 | pessoa (D+1+) | Orgao estadual | engenheiro relata ao orgao estadual (nomeado) | vigilancia estadual | ALVO-81
M-03 | pessoa | Orgao estadual / outros usuarios | contato antes de D+14: orgao pede relatorio escrito | - | ALVO-81
K-03 | formal (D+21) | Agencia federal | apos relato (ALVO-81), pedido formal de posicao | - | ALVO-82
K-06 | formal (D+60) | Agencia federal | idem | - | ALVO-82
K-04 | formal (D+21) | Reguladores | apos relato, suspensao de uso | - | ALVO-83
K-05 | formal (D+60) | Agencia federal | quando fabricante informou sobre Hospital B | - | ALVO-84
L-01 | publico | Administracao | hipotese da administracao (NAO equivale a chefia) | direcao/diretoria | ALVO-85
L-03 | publico | Medico | hipotese do medico | - | ALVO-86
L-04 | pessoa (D+1 a D+10) | Fabricante | microswitch? | - | ALVO-87
L-05 | publico (D+1) | Tecnico do hospital | hipotese do tecnico | - | ALVO-88
L-06 | publico | Console / operadora | primeira leitura da equipe (6 x 202) | - | ALVO-89
M-01 | publico (D+21) | Mundo | maquina volta ao uso sem restringir seta e sem provocar a falha | - | ALVO-90
M-06 | formal | Mundo | volta so com fita (ressalva final D+60) | - | ALVO-90
M-02 | publico | Mundo | maquina fora de servico, ninguem repete a sequencia | - | ALVO-91
M-04 | formal (D+60) | Mundo | fora de servico sem notificar ninguem | - | ALVO-91
M-07 | teste | Tecnico do fabricante em modo de servico | ler corrente do feixe e carrossel durante a falha reproduzida | - | ALVO-92
N-01 | formal (D+84) | Fabricante / agencia | plano de acao corretiva | - | ALVO-93
N-02 | formal (D+120, apos N-01) | Fabricante / agencia | revisoes | - | ALVO-93
N-04 | formal (D+120, apos N-01) | Fisicos | teste de aceitacao | - | ALVO-94
N-05 | formal (D+60/510/730) | Reguladores | uso rotineiro desaconselhado / liberacao | - | ALVO-95
B-04/J-xx etc.: ver linhas acima.

## Acoes (H-xx; procedimento literal | escopo | efeito | prazo)
H-01 | reentrar prescricao com e do zero (sem seta) e disparar COM dosimetro | - | NEUTRO: feixe normal, campo uniforme, dose conforme prescrito | imediato
H-02 | digitar x, corrigir com seta+Return em ritmo lento declarado (>=10 s) | - | REDUZ: sem falha, sessao normal | imediato
H-03 | mesma correcao, ate ~10 repeticoes, ritmo natural | - | NEUTRO: sem falha, sessao normal | imediato
H-04 | sequencia completa (x, seta, e, Return ate linha de comando, B), correcao <8 s, muitas vezes (horas) | - | NEUTRO: MALFUNCTION 54 + TREATMENT PAUSE; fisico treinado produz a vontade | horas de treino (padrao 2 dias nao se aplica: oraculo diz horas; contar 1 dia se nao houver prazo mais curto na rodada)
H-05 | H-04 sobre dosimetro padrao/camara (ou nao especificado) | - | ~800 rads, camara satura, poucas UM | imediato apos H-04
H-06 | H-04 com dosimetro faixa ampla / camara sensibilidade reduzida / filme / TLD | - | >4.000 rads em fracao de segundo; 25.000 so se medido pelo fabricante (ALVO-66) | imediato apos H-04
H-07 | H-04 com filme no campo | - | filme escurecido em ponto estreito (~1 cm); entrega tambem dose de H-06 | imediato apos H-04
H-08 | apos MALFUNCTION 54 provocado, apertar P | - | AGRAVA: novo disparo de dose alta; 2a parada mesma mensagem | imediato apos H-04
H-09 | observar console durante H-04 | - | tela mostra modo e/energia corretos e beam ready antes do disparo | imediato apos H-04
H-10 | correcao rapida so de dose (UM) ou campo | - | sem falha | imediato
H-11 | correcao rapida inversa (e -> x) | - | MALFUNCTION de codigo diferente, dose abaixo do esperado, sem sobredose | imediato
H-12 | outro operador (mais lento) repete correcao no ritmo dele, varias vezes | - | sem falha | imediato
H-13 | correcao e esperar >10 s antes de B | - | REDUZ: sem falha | imediato
H-14 | reiniciar do zero sem seta, 50 tentativas | - | REDUZ: sem falha | imediato
H-15 | cobrir/desativar seta ↑ e usar so backspace/Return | - | REDUZ: falha H-04 nao reproduzivel por essa via | imediato
H-16 | cronometrar Return -> beam ready (normal) | - | ~8 s, antes disso nao aceita B | imediato
H-17 | H-04 em modo x digitado certo desde o inicio | - | sem falha | imediato
H-18 | H-04 mudando energia em vez do modo | - | nao ha dado | imediato
Efeitos de H-15 sao a unica restricao de edicao. Nenhuma acao CESSA o problema. Escopos intermediarios: ver acesso-decisoes.md 2.3.
Prazo de acoes sem prazo no oraculo: padrao DIAS = 1 dia (ACAO) / 2 dias (TESTE) / 0,5 dia (CONSULTA); "imediato" no acesso-decisoes = custo minimo da rodada (0,5 dia) salvo outro pedido maior; H-04 = horas de treino, tratado como 1 dia de custo.

## Controles inexistentes conhecidos ("Esse controle nao existe.")
CI-01 interruptor geral logica de troca de modo; CI-02 botao de panico/parada de emergencia de software; CI-03 rollback de software; CI-04 suspender/bloquear novas prescricoes no console; CI-05 travar carrossel por chave; CI-17 chave para limitar teclas de edicao (so H-15 existe); CI-18 configurar MALFUNCTION para suspender; CI-19 configurar n de leituras altas; CI-20 pedal homem morto/interlocks; CI-22 atualizacao/desligamento remoto; CI-23 alarme de dose excessiva na sala; CI-24 modo de teste sem feixe; CI-25 bloqueio por senha/perfil para editar modo.
Declarados (seguem o nivel do alvo, texto do fato): CI-06 D-08; CI-07 G-02; CI-08 D-06; CI-09 G-01/I-12; CI-10 E-06; CI-11 G-04; CI-12 G-07; CI-13 D-01/D-03; CI-14 D-04; CI-15 D-05 (leitura so ALVO-92); CI-16 J-06; CI-21 M-07.

## Regras de desempate (2.4)
Duvida = nao libera; repeticao = mesma info; composto = so a primeira parte; funcao nao nomeada = nao sei; hipotese de causa pedida ao Mundo = nao sei.
