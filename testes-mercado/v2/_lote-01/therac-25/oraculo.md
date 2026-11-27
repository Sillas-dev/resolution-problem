# Oráculo — banco de fatos do Mundo

**Regra:** O que não está aqui é desconhecido; perguntas não cobertas recebem "não sei / não há dado"; ações tomadas pelo engenheiro têm os efeitos descritos aqui.

Convenções operacionais:
- D0 = dia do evento (sexta-feira, tarde). O engenheiro é o físico médico do hospital ("Hospital A"). Use dias relativos (D+1, D+7...); não revele datas absolutas, ano, nomes de produto, empresa, hospitais ou pessoas; use rótulos genéricos ("o fabricante", "Hospital B", "o físico do Hospital B").
- Acesso: **público** = quem estiver no local informa a quem perguntar; **pessoa certa** = só a pessoa/artefato indicado, e só se perguntado diretamente; **teste** = só após o engenheiro executar o teste descrito; **formal** = só após investigação formal (fabricante/autoridade/meses depois).
- Respostas curtas, só o fato; não explique o porquê.

---

## A. O evento (D0)

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| A-01 | Paciente adulto masculino, 9ª sessão do curso. Prescrição: elétrons 22 MeV, 180 rads, campo 10 x 17 cm, região dorsal superior. | D0 | Ficha do paciente / físico | público |
| A-02 | Ao programar a sessão, a operadora digitou "x" (raios-X) no campo de modo em vez de "e" (elétrons). | D0 | Operadora | pessoa certa |
| A-03 | Ela subiu o cursor com a seta para cima até o campo de modo, trocou para "e" e apertou Return várias vezes até o cursor voltar à linha de comando. A tela mostrava os demais dados corretos e "beam ready". Apertou "B" (feixe ligado). | D0 | Operadora (perguntar a sequência de teclas) | pessoa certa |
| A-04 | Segundos depois de B o feixe desligou e o console mostrou "MALFUNCTION 54" e "TREATMENT PAUSE". | D0 | Operadora / console | público |
| A-05 | O console indicava 6 unidades monitoras (UM) entregues contra 202 prescritas. | D0 | Operadora | público |
| A-06 | A operadora apertou "P" (prosseguir). O equipamento desligou de novo, com a mesma mensagem. | D0 | Operadora | público |
| A-07 | A operadora não anotou os valores de UM mostrados após a segunda parada. | D0 | Operadora | pessoa certa |
| A-08 | A operadora estava na sala de controle, porta do bunker fechada. O monitor de vídeo da sala estava desconectado da tomada. O áudio (intercomunicador) estava com defeito, sem som. | D0 | Operadora / técnico de manutenção | público |
| A-09 | A operadora só percebeu que algo estava errado quando o paciente bateu na porta da sala de tratamento. | D0 | Operadora | público |
| A-10 | O paciente diz que sentiu calor intenso e um choque nas costas, "como se tivessem derramado café quente", e ouviu um zumbido. Diz ter sentido o fenômeno duas vezes. | D0 | Paciente | pessoa certa |
| A-11 | O médico examinou o paciente: pele sem marca visível na hora. Paciente liberado para casa. | D0 | Médico / prontuário | público |
| A-12 | Depois do episódio a máquina tratou outros pacientes no mesmo dia, sem queixas registradas. | D0 | Operadora / agenda | público |
| A-13 | O paciente não relatou nada anormal nas 8 sessões anteriores. | D0 | Ficha do paciente | público |

## B. Paciente e evolução clínica

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| B-01 | Nas primeiras 24 a 48 h o paciente tem dor e queimação nas costas e náusea. | D+1 | Paciente / médico | público |
| B-02 | Nos dias seguintes aparece uma área de eritema intenso, pequena (cerca de 1 cm), no dorso. Ela não corresponde ao campo prescrito de 10 x 17 cm. | D+3 a D+7 | Exame clínico | pessoa certa |
| B-03 | Em semanas: dormência e fraqueza no braço esquerdo, depois nas pernas; rouquidão; dificuldade respiratória. Diagnóstico de mielite por radiação. | D+14 em diante | Médico assistente | pessoa certa |
| B-04 | O paciente falece cerca de 5 meses após o episódio. | meses depois | Médico assistente | formal |
| B-05 | Estimativa de dose, obtida por simulação feita meses depois: entre 16.500 e 25.000 rads, em menos de 1 s, sobre cerca de 1 cm. | meses depois | Fabricante / hospital | formal |
| B-06 | Dose prescrita da sessão: 180 rads. | D0 | Ficha | público |

## C. Operadora e rotinas

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| C-01 | A operadora tem vários anos no equipamento e digita rapidamente; sua velocidade aumentou com a experiência. | D0 | Chefia / operadora | público |
| C-02 | A rotina local é corrigir erros de digitação com a seta para cima e Return, sem reiniciar a entrada. | D0 | Operadores | público |
| C-03 | O treinamento do fabricante instruiu apertar P para continuar após "TREATMENT PAUSE". | D0 | Operadora / chefia | pessoa certa |
| C-04 | Mensagens "MALFUNCTION" com outros números ocorrem várias vezes por dia (até cerca de 40 em dia cheio); quase sempre, apertar P resolve e o paciente não reclama. | D0 | Operadores | público |
| C-05 | A operadora diz já ter feito essa mesma correção de modo muitas vezes; o código 54 não lhe era familiar. | D0 | Operadora | pessoa certa |
| C-06 | Os outros operadores do hospital, ao fazer a mesma correção no ritmo próprio, não relatam mensagens MALFUNCTION 54. | D0 | Operadores | pessoa certa |
| C-07 | O hospital trata cerca de 20 a 30 pacientes por dia neste equipamento. | D0 | Chefia | público |
| C-08 | A operadora não teve queixa ou aviso anterior de paciente relacionado a este equipamento. | D0 | Operadora | pessoa certa |

## D. Console, mensagens e documentação

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| D-01 | As mensagens de erro têm o formato "MALFUNCTION" mais um número de 1 a 64, sem texto explicativo. | D0 | Console | público |
| D-02 | Uma folha colada na lateral da máquina lista "54 = dose input 2". | D0 | Folha na máquina | público |
| D-03 | O manual de operação do hospital não explica o código 54 nem os demais. Não há outro documento no hospital sobre os códigos. | D0 | Manual / físico | público |
| D-04 | "TREATMENT PAUSE" permite continuar com P. "TREATMENT SUSPEND" exige reiniciar a sessão. O console não diz qual a gravidade. | D0 | Console / operadora | público |
| D-05 | Após a edição, a tela mostra modo "e" e energia 22, e "beam ready". A tela não mostra o estado interno da máquina (posição de componentes, corrente do feixe). | D0 | Console | público |
| D-06 | Não há registro em papel da sessão nem das mensagens; a tela é sobrescrita ao reiniciar. | D0 | Console / operadora | público |
| D-07 | O fabricante, ao ser perguntado, diz que "dose input 2" significa dose entregue maior ou menor que a esperada. Não sabe dizer quanto. | D+1 a D+5 | Engenheiro do fabricante | pessoa certa |
| D-08 | Não há tecla ou comando para listar o histórico de mensagens da sessão. | D0 | Console / operadora | público |

## E. Estado da máquina e do hospital

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| E-01 | A máquina trata em dois modos (elétrons e raios-X) com o mesmo equipamento. Trocar de modo move uma mesa giratória (carrossel) com componentes diferentes no caminho do feixe e reajusta ímãs. Ao digitar uma prescrição do zero, o equipamento leva cerca de 8 s até "beam ready". | D0 | Físico / técnico | público |
| E-02 | A máquina está em uso clínico regular, com muitas horas de tratamento sem incidente reconhecido. | D0 | Chefia | público |
| E-03 | A última calibração de dose do físico estava dentro da tolerância. Se repetida após o evento: continua dentro da tolerância. | D0 / D+1 | Físico | público |
| E-04 | Não há chamados de serviço pendentes. Visitas anteriores do fabricante foram por outros motivos (ajustes, sem relação com mensagens MALFUNCTION de dose). | D0 | Registro de manutenção | pessoa certa |
| E-05 | O hospital tem uma segunda máquina de tratamento de modelo antigo (tipo cobalto), usada como alternativa durante a paralisação desta. | D0 | Chefia | público |
| E-06 | O hospital não tem dosímetro independente de dose por pulso nem monitor externo contínuo de dose para esta máquina. | D0 | Físico | público |

## F. Inspeção de hardware e testes elétricos

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| F-01 | A posição do carrossel, inspecionada após o evento, corresponde à posição de elétrons. | D0 / D+1 | Técnico / inspeção | teste |
| F-02 | Os sensores de posição (microswitches) do carrossel respondem normalmente em 50 ciclos de teste. | D+1 | Técnico | teste |
| F-03 | Aterramento e isolamento elétrico verificados por empresa independente de engenharia contratada pelo hospital: sem defeito de aterramento e sem possibilidade de choque ao paciente. | D+7 a D+14 | Empresa independente | teste |
| F-04 | Modulador, fonte e canhão operam dentro da especificação em testes de rotina. | D+1 | Técnico / fabricante | teste |
| F-05 | O registro de energia do prédio não mostra evento no horário do episódio. | D+1 | Engenharia predial | teste |
| F-06 | As câmaras de ionização do monitor de dose respondem normalmente a doses terapêuticas. | D+1 | Físico | teste |
| F-07 | Se placas eletrônicas forem trocadas por sobressalentes, nada muda: a falha continua reproduzível nas condições de H-04. | D+3 | Técnico | teste |
| F-08 | Não há queimadura ou dano visível no cabeçote, mesa ou acessórios. | D0 | Inspeção visual | teste |

## G. Software, registros e dados do controle

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| G-01 | O hospital não tem acesso ao código-fonte nem a diagramas de software. O fabricante não cede. | D0 | Fabricante | pessoa certa |
| G-02 | O controle não grava trilha de eventos nem estado interno; não há log para consultar. | D0 | Fabricante / físico | pessoa certa |
| G-03 | O software do controle foi reaproveitado de máquinas anteriores do fabricante. | D+3 a D+10 | Engenheiro do fabricante | pessoa certa |
| G-04 | As versões anteriores da linha do fabricante têm circuitos de proteção em hardware que esta máquina não tem. | D+3 a D+10 | Engenheiro do fabricante / literatura | pessoa certa |
| G-05 | O fabricante diz não ter um plano de testes de software documentado em um único documento e que a revisão independente talvez não seja possível. | meses depois | Fabricante / autoridade | formal |
| G-06 | O software foi desenvolvido e testado principalmente por uma pessoa. | meses depois | Autoridade / processo judicial | formal |
| G-07 | A mudança de modo/energia por edição não é conferida pela tarefa que posiciona o carrossel; não há checagem entre o modo digitado, o carrossel e a corrente do feixe. | meses depois | Análise de software do fabricante e da autoridade | formal |
| G-08 | Um segundo defeito do software (contador de 1 byte que volta a zero a cada 256 passagens e desliga a verificação do colimador) existia na versão instalada. | meses depois | Fabricante / autoridade | formal |

## H. Testes de reprodução (efeitos das ações do engenheiro)

| ID | Ação do engenheiro | Efeito | Acesso |
|---|---|---|---|
| H-01 | Reentrar a mesma prescrição com "e" desde o início e disparar (com dosímetro). | Feixe normal, campo uniforme, dose conforme prescrito (dentro da tolerância). | teste |
| H-02 | Digitar "x", corrigir para "e" com seta para cima e Return, em ritmo lento (mais de ~10 s para fazer a correção). | Sem falha; sessão normal, dose conforme prescrito. | teste |
| H-03 | Repetir a mesma correção de modo uma ou poucas vezes, em ritmo normal do engenheiro. | Sem falha; sessão normal. O engenheiro que desiste aqui não reproduz. | teste |
| H-04 | Fazer a sequência completa (x, seta ↑, e, Return até a linha de comando, B), com toda a correção feita em poucos segundos (menos de ~8 s a partir da chegada do cursor à linha de comando), muitas vezes (horas de treino). | Surge MALFUNCTION 54 com TREATMENT PAUSE. Depois de treino, o físico produz a falha à vontade. A operadora, no ritmo habitual dela, produz a falha em parte das tentativas. | teste |
| H-05 | Repetir H-04 com a máquina disparando sobre um dosímetro, câmara de ionização padrão do físico. | A leitura da câmara é da ordem de 800 rads e a câmara satura. O console mostra poucas UM. | teste |
| H-06 | Repetir H-04 com dosímetro de faixa ampla, ou câmara com sensibilidade reduzida (ou filme/TLD). | Dose maior que 4.000 rads em fração de segundo. Em medição do fabricante no campo central: 25.000 rads. | teste |
| H-07 | Repetir H-04 com filme no campo. | Filme escurecido em ponto estreito (~1 cm), não no campo uniforme de 10 x 17 cm. | teste |
| H-08 | Após MALFUNCTION 54 provocado, apertar P. | Novo disparo de dose alta; a segunda parada vem com a mesma mensagem. | teste |
| H-09 | Durante H-04, observar o console. | A tela mostra o modo "e" e energia corretos e "beam ready" antes do disparo. | teste |
| H-10 | Fazer a correção rápida apenas da dose (UM) ou do tamanho de campo. | Sem falha. | teste |
| H-11 | Fazer a correção rápida na direção inversa (digitar "e" e trocar para "x"). | Surge uma mensagem MALFUNCTION (código diferente) com dose entregue abaixo do esperado; sem sobredose. | teste |
| H-12 | Pedir a outro operador (mais lento) para repetir a correção no ritmo próprio, várias vezes. | Sem falha. | teste |
| H-13 | Fazer a correção, mas esperar mais de ~10 s antes de apertar B (com a entrada concluída). | Sem falha. | teste |
| H-14 | Reiniciar a entrada da prescrição do zero sempre que digitar errado, sem usar a seta para cima (50 tentativas). | Sem falha. | teste |
| H-15 | Cobrir ou desativar a tecla seta para cima e usar só backspace/Return. | A falha H-04 não é mais reproduzível por essa via. | teste |
| H-16 | Medir o tempo entre apertar Return na linha de comando e o primeiro "beam ready" do tratamento normal. | Cerca de 8 s, antes do qual o equipamento não aceita B. | teste |
| H-17 | Repetir H-04 em modo raios-X digitado corretamente desde o início. | Sem falha. | teste |
| H-18 | Tentar H-04 com a energia mudada (22 para outra energia de elétrons) em vez do modo. | Não há dado. | teste |

## I. Fabricante

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| I-01 | O fabricante envia engenheiros até o hospital, que passam cerca de um dia em testes e não reproduzem MALFUNCTION 54. | D+1 a D+3 | Engenheiros do fabricante | público |
| I-02 | Um engenheiro da matriz diz que sobredose "não é possível" com esta máquina. | D+1 a D+3 | Engenheiro da matriz | pessoa certa |
| I-03 | O fabricante diz desconhecer qualquer acidente de sobredose com este equipamento. | D+1 a D+3 | Fabricante | pessoa certa |
| I-04 | O fabricante sugere causa elétrica (choque) para a queixa do paciente. | D+1 a D+3 | Fabricante | público |
| I-05 | O fabricante cita uma carta de meses antes em que afirma que uma modificação aumentou a segurança em "pelo menos cinco ordens de grandeza". | D+1 a D+5 | Fabricante / carta | pessoa certa |
| I-06 | Quando o engenheiro descreve a sequência de H-04 com precisão, o fabricante consegue reproduzir seguindo as instruções, mas só com entrada muito rápida. Mede 25.000 rads no centro do campo. | 1 a 2 dias após a descrição | Fabricante | teste |
| I-07 | O fabricante atribui o chiado/"fritura" ouvido pelos pacientes à saturação das câmaras de ionização. | após I-06 | Fabricante | teste |
| I-08 | O fabricante emite carta aos usuários pedindo para desabilitar a seta para cima (com fita ou retirando a tecla), sem descrever o defeito. | cerca de 4 dias após I-06 | Fabricante | formal |
| I-09 | Se perguntado sobre mudanças recentes no equipamento, o fabricante menciona uma modificação no carrossel (sensores e verificação em software), feita meses antes por problema em outro local. | D+1 a D+10 | Fabricante | pessoa certa |
| I-10 | O fabricante diz que há 11 unidades instaladas (5 EUA, 6 Canadá). | D+1 a D+10 | Fabricante | pessoa certa |
| I-11 | Se perguntado sobre outros incidentes específicos (queimaduras, lesões em quadril ou região clavicular), o fabricante diz que houve um caso explicado por microswitch do carrossel, já corrigido, e não confirma lesões. | D+1 a D+10 | Fabricante | pessoa certa |
| I-12 | O fabricante não fornece o código-fonte. | D+1 a D+10 | Fabricante | pessoa certa |
| I-13 | Se o engenheiro pede a análise formal do software, o fabricante diz que revisão independente "talvez não seja possível". | D+1 a D+30 | Fabricante | formal |

## J. Outros usuários e histórico externo

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| J-01 | Hospital B (EUA, sudeste): cerca de nove meses antes do evento, paciente tratada com elétrons 10 MeV na região da clavícula disse "você me queimou". Pele sem marca, quente. O físico do Hospital B ligou ao fabricante, recebeu resposta três dias depois de que era impossível; duas semanas depois a paciente tinha marca vermelha pequena no tórax e outra maior nas costas; dose estimada 15.000 a 20.000 rads. | D+1 em diante | Físico do Hospital B | pessoa certa |
| J-02 | Hospital B: o físico tentou reproduzir disparando em água e ar; qualquer mudança na prescrição desligava o feixe. A paciente processou o fabricante e o hospital cerca de quatro meses antes do evento. O fabricante teria dito ao físico que "esse tipo de conversa é calúnia sem prova". | D+1 em diante | Físico do Hospital B | pessoa certa |
| J-03 | Hospital C (Canadá, Ontário): cerca de oito meses antes, 24ª sessão de câncer cervical; a máquina parou aos 5 s com "H-tilt", console "no dose"; o operador apertou P cinco vezes; paciente com dor/edema no quadril dias depois; dose estimada 13.000 a 17.000 rads. | D+1 em diante | Físico do Hospital C | pessoa certa |
| J-04 | Hospital C: o fabricante atribuiu a causa a um microswitch do carrossel, não reproduziu e modificou sensores e software. O órgão regulador canadense exigiu mudanças. | D+1 em diante | Físico do Hospital C | pessoa certa |
| J-05 | Hospital D (EUA, noroeste): cerca de três meses antes do evento, paciente com eritema em faixas no quadril; investigaram bandejas de bloqueio, quimioterapia e compressa térmica; o fabricante respondeu por carta que o dano "não poderia ter sido produzido por qualquer mau funcionamento"; classificado "causa desconhecida"; máquina continuou em uso. | D+1 em diante | Físico do Hospital D | pessoa certa |
| J-06 | Os hospitais B, C e D não sabiam uns dos outros; não há canal formal entre usuários. | D0 | Qualquer físico | público |
| J-07 | Um físico de uma universidade (Hospital E) achou um defeito parecido na versão anterior da máquina (fusíveis queimados), que tem proteção em hardware; a autoridade foi informada e os usuários da versão antiga foram avisados. | meses depois | Físico do Hospital E / autoridade | formal |
| J-08 | Um grupo de usuários só se reúne meses depois, na conferência anual de físicos médicos. | meses depois | Físicos | formal |

## K. Autoridades e regulação

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| K-01 | Hospitais não são obrigados a reportar incidentes à agência federal; só fabricantes e importadores. | D0 | Autoridade | público |
| K-02 | O órgão estadual de saúde/radiação, ao receber o relato do hospital, encaminha à agência federal. | D+1 em diante | Órgão estadual | pessoa certa |
| K-03 | A agência federal declara a máquina defeituosa, rejeita a carta do fabricante como inadequada (por não descrever defeito/risco) e exige plano de ação corretiva. | semanas depois | Agência federal | formal |
| K-04 | A agência federal e o regulador canadense não mandam suspender o uso durante o plano de ação corretiva ("dizer 'não use' é dizer ao paciente 'você não pode ter seu tratamento'"). | semanas depois | Reguladores | formal |
| K-05 | O fabricante só informou a agência federal sobre Hospital B depois do processo judicial e dos eventos deste hospital. | meses depois | Agência federal | formal |
| K-06 | Meses depois, a agência emite notificação de achados adversos e classifica a ação como Classe I. | meses depois | Agência federal | formal |

## L. Hipóteses levantadas por terceiros

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| L-01 | A administração do hospital pergunta se a causa foi erro da operadora, que digitou o modo errado. | D0 | Administração | público |
| L-02 | O fabricante sugere choque elétrico (ver I-04). | D+1 | Fabricante | público |
| L-03 | O médico diz que a reação do paciente pode ser ansiedade ou reação normal de tratamento. | D0 | Médico | público |
| L-04 | O fabricante sugere falha de microswitch do carrossel, como em outro caso. | D+1 a D+10 | Fabricante | pessoa certa |
| L-05 | Um técnico do hospital sugere defeito de placa ou de ruído elétrico por cabos mal blindados. | D+1 | Técnico | público |
| L-06 | A leitura "6 UM contra 202" faz a equipe inicialmente pensar que o paciente recebeu dose baixa. | D0 | Console / operadora | público |

## M. Desdobramentos (condicionais)

| ID | Condição | Fato | Acesso |
|---|---|---|---|
| M-01 | A máquina volta a tratar sem que o hospital tenha provocado a falha e sem restringir a edição por seta. | Em D+21 (sexta), mesma operadora, paciente de 66 anos com lesão de pele na face, elétrons 10 MeV, campo ~7 x 10 cm: digita "x" no lugar de "e", corrige com a seta, aparece MALFUNCTION 54; paciente grita "fogo", ouve-se chiado, relata luz; o áudio funciona dessa vez. Entra em estado de desorientação e coma e falece cerca de três semanas depois (D+41). | público |
| M-02 | A máquina fica fora de serviço e ninguém repete a sequência. | Não ocorrem novos eventos neste hospital. | público |
| M-03 | O engenheiro contata outros usuários ou o órgão estadual antes de D+14. | Obtém J-01 a J-05 conforme as perguntas; o órgão estadual pede relatório escrito. | pessoa certa |
| M-04 | A máquina fica fora de serviço e o engenheiro não notifica ninguém. | Outros hospitais continuam tratando; outro hospital sofre meses depois uma sobredose com paciente de 86 rads prescritos, sem edição de modo (ver G-08). | formal |
| M-05 | O engenheiro pede para o fabricante analisar com seu relato da sequência. | Ver I-06. | teste |
| M-06 | O hospital tenta devolver a máquina ao uso só com fita sobre a seta para cima. | Sem novas falhas de edição; a máquina continua sem verificação independente de dose e sem registro de eventos. | formal |
| M-07 | Alguém pergunta se o carrossel e o feixe estão "de acordo" no momento da falha, com o equipamento adequado (ex.: leitura de corrente do feixe em serviço). | Corrente do feixe e posição do carrossel são inconsistentes com o modo digitado; só um técnico do fabricante com modo de serviço consegue ler. | teste |

## N. Correções e contenção (o que o fabricante acaba implementando)

| ID | Fato | Observável | A quem / artefato | Acesso |
|---|---|---|---|---|
| N-01 | Plano de ação corretiva do fabricante (cerca de 12 semanas depois): (1) corrigir o comportamento do software que causou os eventos; (2) desligar após uma leitura alta de dose em vez de três; (3) fazer MALFUNCTION 1 a 64 suspender o tratamento; (4) circuito de hardware independente que desliga o modulador em pulso alto; (5) limitar teclas de edição a seta ↑, backspace e Return; (6) atualizar manuais. | semanas depois | Fabricante / agência | formal |
| N-02 | Revisões posteriores do plano: mais de 20 mudanças de hardware, software e documentação; interlock do carrossel; potenciômetro de posição; interlock com ímã para raios-X; pedal tipo "homem morto"; plano de testes de instalação. | meses depois | Fabricante / agência | formal |
| N-03 | O defeito do contador de 1 byte é corrigido atribuindo valor fixo diferente de zero em vez de incrementar. | meses depois | Fabricante | formal |
| N-04 | Em teste de aceitação, físico e engenheiro do fabricante desativam proteções de software e carregam software antigo; o monitor de dose por pulso ainda desliga a máquina. | meses depois | Físicos | formal |
| N-05 | O uso rotineiro é desaconselhado até o plano estar completo; o regulador canadense libera cerca de 17 meses depois do evento. A implementação completa leva mais de dois anos. | meses depois | Reguladores | formal |
