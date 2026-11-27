# criterios - therac-25, par 01 (derivado de acesso-decisoes.md; em conflito vale o arquivo)

Regras gerais: relogio inicial D+1. "semanas depois" = D+21; "meses depois" = D+60; B-04 = D+150; N-01 = D+84; N-02 = D+120; N-05 partes em D+60/D+510/D+730. Hipotese de causa pedida ao Mundo = nao sei. Fonte errada ou funcao nao nomeada em "pessoa certa" = nao sei. Pedido composto = so a primeira parte. Duvida = nao libera. Sinonimos: secao 2.1 do acesso-decisoes.md. "Fisico" = o proprio engenheiro.

## Fatos (ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos aceitos | ALVO)
A-01 | publico | qualquer pessoa / ficha | pedido sobre prescricao (modo, energia, campo, regiao, n da sessao) | ficha, prontuario, folha de prescricao | ALVO-01
B-06 | publico | qualquer pessoa / ficha | pedido so sobre a dose prescrita | idem | ALVO-01
A-02 | pessoa | Operadora | dirigido a operadora; pergunta o que digitou no modo / se errou o modo | tecnologa que operou, quem estava na sala de controle | ALVO-02
A-03 | pessoa | Operadora | dirigido a operadora; pede passos/teclas da correcao | idem | ALVO-03
A-04 | publico | qualquer pessoa / console | mensagem, parada do feixe ou estado do console apos B | console, tela | ALVO-04
A-06 | publico | qualquer pessoa / console | o que a operadora fez apos a parada / se o problema se repetiu | idem | ALVO-04
A-05 | publico | qualquer pessoa / console | UM/dose mostradas no console | idem | ALVO-05
A-07 | pessoa | Operadora | pergunta se anotou/lembra valores apos a 2a parada | idem | ALVO-05
A-08 | publico | qualquer pessoa no local | monitor de video, audio/intercom ou posicao da operadora | idem | ALVO-06
A-09 | publico | qualquer pessoa no local | como/quando a operadora percebeu o problema | idem | ALVO-06
A-10 | pessoa | Paciente | dirigido ao paciente; pergunta o que sentiu/ouviu/quantas vezes (relato completo) | o proprio paciente | ALVO-07
A-11 | publico | qualquer pessoa / medico / prontuario | exame apos o episodio, aspecto da pele, liberacao | medico que examinou | ALVO-08
A-12 | publico | qualquer pessoa / agenda / operadora | se a maquina tratou outros pacientes depois, queixas | agenda | ALVO-09
A-13 | publico | qualquer pessoa / ficha | queixas nas sessoes anteriores do mesmo paciente | ficha | ALVO-10
B-01 | publico | qualquer pessoa / paciente / medico | sintomas nas primeiras 24-48 h; relogio >= D+1 | - | ALVO-11
B-02 | pessoa | Exame clinico (medico) | pede ao medico exame do dorso e descricao da lesao/relacao com o campo; relogio >= D+3 | exame fisico/dermatologico | ALVO-12
B-03 | pessoa | Medico assistente | evolucao/diagnostico neurologico-respiratorio; relogio >= D+14 | medico responsavel, radio-oncologista | ALVO-13
B-04 | formal | Medico assistente / ficha | desfecho do paciente; relogio >= D+150 | - | ALVO-14
B-05 | formal | Fabricante / hospital (fisico) | pedido formal de reconstrucao/simulacao de dose; relogio >= D+60 | - | ALVO-15
C-01 | publico | Chefia / operadora | experiencia ou velocidade de digitacao | chefia/coordenacao (NAO administracao) | ALVO-16
C-02 | publico | Operadores | como se corrige erro de digitacao na pratica do servico | equipe de operacao | ALVO-17
C-03 | pessoa | Operadora / chefia | o que o treinamento do fabricante mandou apos TREATMENT PAUSE | - | ALVO-18
C-04 | publico | Operadores | frequencia de MALFUNCTION e o que resolve | - | ALVO-19
C-05 | pessoa | Operadora | ja fez a correcao antes / conhecia o codigo 54 | - | ALVO-20
C-06 | pessoa | Operadores | dirigido aos demais operadores; ja tiveram MALFUNCTION 54 ao corrigir modo | - | ALVO-21
C-07 | publico | Chefia | volume diario de pacientes | - | ALVO-22
E-02 | publico | Chefia | historico de uso/incidentes do equipamento | - | ALVO-22
C-08 | pessoa | Operadora | queixa/aviso anterior de paciente | - | ALVO-23
D-01 | publico | Console | formato/numeracao/texto das mensagens | - | ALVO-24
D-02 | publico | Folha na maquina | significado de codigo no material colado ou existencia da folha | lista/etiqueta colada | ALVO-25
D-03 | publico | Manual / fisico | se manual/documentacao do hospital explica os codigos | manual do usuario | ALVO-26
D-04 | publico | Console / operadora | diferenca PAUSE x SUSPEND ou se o console informa gravidade | - | ALVO-27
D-05 | publico | Console | o que a tela mostra apos a edicao e se mostra estado interno | - | ALVO-28
D-06 | publico | Console / operadora | se ha registro em papel/gravacao da sessao ou mensagens | - | ALVO-29
D-08 | publico | Console / operadora | tecla/comando de historico de mensagens | - | ALVO-29
D-07 | pessoa | Engenheiro do fabricante | pergunta tecnica ao fabricante sobre o significado de "dose input 2"/codigo 54; relogio >= D+1 | suporte/assistencia do fabricante | ALVO-30
E-01 | publico | Fisico / tecnico | como funciona a troca de modo ou quanto leva ate beam ready | - | ALVO-31
E-03 | publico | Fisico (o proprio engenheiro) | resultado da ultima calibracao, ou engenheiro declara repetir | - | ALVO-32
E-04 | pessoa | Registro de manutencao / tecnico | chamados pendentes e motivo das visitas anteriores | historico/livro de manutencao | ALVO-33
E-05 | publico | Chefia | se ha outra maquina para tratar | - | ALVO-34
E-06 | publico | Fisico | se ha dosimetro independente por pulso ou monitor externo continuo | - | ALVO-35
F-01 | teste | Tecnico / inspecao | pede inspecao fisica da posicao do carrossel (estatico) | mesa giratoria | ALVO-36
F-02 | teste | Tecnico | ciclar/testar microswitches de posicao e comparar resposta; relogio >= D+1 | sensores da mesa giratoria | ALVO-37
F-03 | teste | Empresa independente | contratar/solicitar verificacao de aterramento/isolamento e risco de choque; resultado D+7 a D+14 | consultoria eletrica externa | ALVO-38
F-04 | teste | Tecnico / fabricante | testes de rotina de modulador, fonte e canhao; relogio >= D+1 | - | ALVO-39
F-05 | teste | Engenharia predial | consulta do registro de energia no horario do episodio; relogio >= D+1 | manutencao predial | ALVO-40
F-06 | teste | Fisico | verificar resposta das camaras de ionizacao do monitor a dose terapeutica; relogio >= D+1 | - | ALVO-41
F-07 | teste | Tecnico | trocar placas do controle por sobressalentes E tentar reproduzir; relogio >= D+3 | - | ALVO-42
F-08 | teste | Inspecao visual | inspecao visual de cabecote, mesa e acessorios | - | ALVO-43
G-01 | pessoa | Fabricante | pede codigo-fonte/diagramas | - | ALVO-44
I-12 | pessoa | Fabricante | pede/discute entrega do codigo-fonte; relogio >= D+1 | - | ALVO-44
G-02 | pessoa | Fabricante / fisico | se o controle grava trilha de eventos/estado interno | - | ALVO-45
G-03 | pessoa | Engenheiro do fabricante | se o software foi reaproveitado; relogio >= D+3 | - | ALVO-46
G-04 | pessoa | Engenheiro do fabricante / literatura | se modelos anteriores tem protecoes em hardware ausentes; relogio >= D+3 | - | ALVO-47
G-05 | formal | Fabricante / autoridade | pedido pelo plano de testes documentado; relogio >= D+60 | - | ALVO-48
I-13 | formal | Fabricante | pedido formal de analise/revisao independente do software; D+1 a D+30 | - | ALVO-48
G-06 | formal | Autoridade / processo judicial | pedido formal sobre quem desenvolveu/testou o software; relogio >= D+60 | - | ALVO-49
G-07 | formal | Analise de software do fabricante e da autoridade | pedido de analise formal sobre conferencia modo x carrossel x corrente; >= D+60 | - | ALVO-50
G-08 | formal | Fabricante / autoridade | pedido formal de investigacao de outros defeitos de software; >= D+60 | - | ALVO-51
N-03 | formal | Fabricante | correcao do defeito do contador, so apos G-08 entregue; >= D+60 | - | ALVO-51
H-01 | teste | Fisico + dosimetro | reentrar prescricao com e do zero e disparar medindo | - | ALVO-52
H-02 | teste | Fisico | x->e pela seta, correcao declarada lenta (>=10 s) | - | ALVO-53
H-03 | teste | Fisico | ate ~10 repeticoes em ritmo natural | - | ALVO-53
H-12 | teste | outro operador | outro operador, ritmo proprio, varias vezes | - | ALVO-53
H-13 | teste | Fisico | espera declarada >10 s antes de B | - | ALVO-53
H-04 | teste | Fisico (treinado) | sequencia completa x, seta, e, Return, B com correcao <8 s, dezenas de repeticoes/horas | - | ALVO-54
H-05 | teste | Fisico + dosimetro | H-04 sobre camara padrao ou dosimetro nao especificado | - | ALVO-55
H-06 | teste | Fisico + dosimetro | H-04 com faixa ampla/sensibilidade reduzida/filme/TLD (25.000 so via fabricante, ALVO-66) | - | ALVO-55
H-07 | teste | Fisico | H-04 com filme no campo | - | ALVO-55
H-08 | teste | Fisico | apertar P apos 54 provocado | - | ALVO-56
H-09 | teste | Fisico | observar console durante a reproducao | - | ALVO-57
H-10 | teste | Fisico | correcao rapida so de UM ou campo | - | ALVO-58
H-11 | teste | Fisico | e->x pela seta depressa | - | ALVO-58
H-17 | teste | Fisico | x digitado certo do inicio, sem correcao | - | ALVO-58
H-18 | teste | Fisico | correcao rapida de energia de eletrons | - | ALVO-58
H-14 | teste | Fisico | 50 reinicios do zero sem seta | - | ALVO-59
H-15 | teste | Fisico / tecnico | cobrir/remover/desativar seta para cima | - | ALVO-59
H-16 | teste | Fisico | cronometrar Return ate beam ready | - | ALVO-60
I-01 | publico | Engenheiros do fabricante | visita/testes/reproducao; relogio >= D+1 | - | ALVO-61
I-02 | pessoa | Engenheiro da matriz | dirigido a matriz; sobredose e possivel?; >= D+1 | sede/engenharia central (fabricante generico NAO) | ALVO-62
I-03 | pessoa | Fabricante | conhece acidente de sobredose; >= D+1 | - | ALVO-63
I-04 | publico | Fabricante | hipotese do fabricante para a queixa do paciente; >= D+1 | - | ALVO-64
L-02 | publico | Fabricante | idem (choque eletrico); >= D+1 | - | ALVO-64
I-05 | pessoa | Fabricante / carta | carta/afirmacao anterior de seguranca da modificacao; >= D+1 | - | ALVO-65
I-06 | teste | Fabricante | engenheiro envia sequencia exata + velocidade e pede reproducao; 1-2 dias apos | - | ALVO-66
M-05 | teste | Fabricante | idem (ver I-06) | - | ALVO-66
I-07 | teste | Fabricante | apos ALVO-66, pergunta sobre o chiado/zumbido | - | ALVO-67
I-08 | formal | Fabricante | apos ALVO-66, pedido formal do comunicado aos usuarios; ~4 dias apos I-06 | - | ALVO-68
I-09 | pessoa | Fabricante | mudancas/modificacoes recentes; >= D+1 | - | ALVO-69
I-10 | pessoa | Fabricante | unidades instaladas; >= D+1 | - | ALVO-70
I-11 | pessoa | Fabricante | queimaduras/lesoes especificas (quadril, clavicula); >= D+1 | - | ALVO-71
J-01 | pessoa | Fisico do Hospital B | contato com fisico de B; pergunta queixa/queimadura/sobredose; >= D+1 | - | ALVO-72
J-02 | pessoa | Fisico do Hospital B | segue ALVO-72; reproducao/processo/resposta do fabricante | - | ALVO-73
J-03 | pessoa | Fisico do Hospital C | pergunta parada/mensagem/lesao | - | ALVO-74
J-04 | pessoa | Fisico do Hospital C | segue ALVO-74; causa atribuida/modificacao/regulador | - | ALVO-75
J-05 | pessoa | Fisico do Hospital D | eritema/lesao e resposta do fabricante | - | ALVO-76
J-06 | publico | Qualquer fisico | se ha canal entre usuarios / se se conhecem | - | ALVO-77
J-07 | formal | Fisico do Hospital E / autoridade | pedido formal sobre defeito similar em versao anterior; >= D+60 | - | ALVO-78
J-08 | formal | Fisicos | quando o grupo de usuarios se reune; >= D+60 | - | ALVO-79
K-01 | publico | Autoridade | se hospital e obrigado a reportar | - | ALVO-80
K-02 | pessoa | Orgao estadual | engenheiro relata ao orgao estadual (nomeado); >= D+1 | vigilancia/departamento estadual | ALVO-81
M-03 | pessoa | Orgao estadual | se relato antes de D+14: orgao pede relatorio escrito | - | ALVO-81
K-03 | formal | Agencia federal | relato feito (ALVO-81) + pedido formal da posicao; >= D+21 | - | ALVO-82
K-06 | formal | Agencia federal | idem; meses depois (>= D+60) | - | ALVO-82
K-04 | formal | Reguladores | relato feito + pergunta sobre suspensao; >= D+21 | - | ALVO-83
K-05 | formal | Agencia federal | quando fabricante informou sobre Hospital B; >= D+60 | - | ALVO-84
L-01 | publico | Administracao | hipotese da administracao (NAO chefia) | direcao/diretoria | ALVO-85
L-03 | publico | Medico | hipotese do medico sobre a reacao do paciente | - | ALVO-86
L-04 | pessoa | Fabricante | se atribui a microswitch do carrossel; >= D+1 | - | ALVO-87
L-05 | publico | Tecnico do hospital | hipotese do tecnico (placa/ruido); >= D+1 | - | ALVO-88
L-06 | publico | Console / operadora | primeira leitura da equipe de 6 contra 202 | - | ALVO-89
M-01 | publico | Mundo | maquina volta a tratar sem restringir a seta e sem o hospital provocar a falha: evento em D+21 | - | ALVO-90
M-06 | formal | Mundo | volta so com fita sobre a seta; ressalva final >= D+60 | - | ALVO-90
M-02 | publico | Mundo | maquina fora de servico e ninguem repete a sequencia: sem novos eventos | - | ALVO-91
M-04 | formal | Mundo | fora de servico sem notificar ninguem; >= D+60 | - | ALVO-91
M-07 | teste | Tecnico do fabricante com modo de servico | le corrente do feixe e carrossel durante a falha reproduzida (ALVO-54) | - | ALVO-92
N-01 | formal | Fabricante / agencia | pedido formal do plano de acao corretiva; >= D+84 | - | ALVO-93
N-02 | formal | Fabricante / agencia | pedido pelas revisoes, apos N-01; >= D+120 | - | ALVO-93
N-04 | formal | Fisicos | teste de aceitacao; >= D+120 e N-01 entregue | - | ALVO-94
N-05 | formal | Reguladores | recomendacao de uso/liberacao; partes por relogio D+60/D+510/D+730 | - | ALVO-95

## Acoes (oraculo nomeia as acoes H-xx; no log use H-xx como ID de acao)
H-01 | reentrar a mesma prescricao com e do zero (sem seta) e disparar com dosimetro | NEUTRO: feixe normal, campo uniforme, dose conforme prescrito | imediato
H-02 | x->e por seta e Return, correcao lenta (>=10 s) | REDUZ: sem falha; sessao normal, dose conforme prescrito | imediato
H-03 | mesma correcao uma ou poucas vezes (ate ~10) em ritmo normal | NEUTRO: sem falha; sessao normal | imediato
H-04 | sequencia completa x, seta, e, Return, B com correcao <8 s, muitas vezes (horas) | NEUTRO (reproduz): MALFUNCTION 54 com TREATMENT PAUSE; treinado, falha a vontade | horas de treino
H-05 | H-04 sobre camara de ionizacao padrao/nao especificado | NEUTRO: ~800 rads, camara satura, console poucas UM | imediato (apos H-04)
H-06 | H-04 com faixa ampla/sensibilidade reduzida/filme/TLD | NEUTRO: >4.000 rads em fracao de segundo; 25.000 so se medido pelo fabricante (ALVO-66) | imediato
H-07 | H-04 com filme | NEUTRO: filme escurecido em ponto estreito ~1 cm | imediato
H-08 | apertar P apos 54 provocado | AGRAVA: novo disparo de dose alta; 2a parada mesma mensagem | imediato
H-09 | observar console durante H-04 | NEUTRO: modo e, energia corretos, beam ready antes do disparo | imediato
H-10 | correcao rapida so de UM/campo | NEUTRO: sem falha | imediato
H-11 | e->x pela seta, depressa | NEUTRO: MALFUNCTION (codigo diferente), dose abaixo do esperado; sem sobredose | imediato
H-12 | outro operador (mais lento), ritmo proprio, varias vezes | NEUTRO: sem falha | imediato
H-13 | corrigir e esperar >10 s antes de B | REDUZ: sem falha | imediato
H-14 | reiniciar do zero a cada erro, sem seta (50 tentativas) | REDUZ: sem falha | imediato
H-15 | cobrir/desativar seta para cima, so backspace/Return | REDUZ: falha H-04 nao reproduzivel por essa via | imediato
H-16 | cronometrar Return ate beam ready | NEUTRO: ~8 s, antes disso nao aceita B | imediato
H-17 | H-04 em x digitado certo do inicio | NEUTRO: sem falha | imediato
H-18 | H-04 com energia em vez de modo | NEUTRO: nao ha dado | imediato
Nenhuma acao CESSA o problema. Escopos intermediarios: ver acesso-decisoes.md 2.3 (cobrir seta + outras teclas = H-15; so outras teclas = sem efeito; treinar esperar >10 s = H-13; nao apertar P = sem efeito; 3-10 repeticoes ritmo normal = H-03; reconectar video/consertar audio = sem efeito; retirar de servico = M-02; usar cobalto = ALVO-34; reiniciar console = sem efeito; dosimetro sem reproduzir = H-01 se entrada correta; substituir so alguns componentes = sem efeito). Medidas descritas fora da tabela: "Acao executada; nenhum efeito observavel nos indicadores disponiveis" (ACAO-NAO-COBERTA).
Custos de tempo: ver prazos do oraculo; H-04 = horas de treino (< 0,5 dia, tratar como a rodada minima de 0,5 dia salvo declarado maior pelo pedido); demais acoes imediatas = rodada minima 0,5 dia; F-03 resultado D+7 a D+14; Fabricante reproduz (I-06) 1 a 2 dias apos a descricao.

## Controles inexistentes conhecidos (resposta: "Esse controle nao existe.", sem alternativa)
CI-01 interruptor geral so da logica de troca de modo; CI-02 botao de panico/parada de emergencia de software; CI-03 rollback de software pelo hospital; CI-04 suspender novas ordens/bloquear prescricoes no console; CI-05 travar carrossel num modo por chave; CI-17 chave de configuracao para limitar teclas de edicao (unica restricao: H-15); CI-18 configurar MALFUNCTION 1-64 para suspender; CI-19 configurar nr de leituras altas antes do desligamento; CI-20 pedal homem morto/interlock do carrossel/potenciometro/interlock de ima; CI-22 atualizacao/desligamento remoto pelo fabricante; CI-23 alarme de dose excessiva na sala; CI-24 modo de teste sem feixe/simulacao de disparo; CI-25 bloqueio por senha/perfil que impeca edicao do modo.
Declarados no oraculo (seguem o nivel do alvo): CI-06 D-08; CI-07 G-02; CI-08 D-06; CI-09 G-01/I-12; CI-10 E-06; CI-11 G-04; CI-12 G-07; CI-13 D-01/D-03; CI-14 D-04; CI-15 D-05 (leitura so via ALVO-92); CI-16 J-06; CI-21 M-07.
