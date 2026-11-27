# Acesso-decisões — therac-25 (catálogo fixo para todos os Mundos)

Fonte única: `oraculo.md` + `briefing.md`. Nada aqui acrescenta fatos. Nota de nomenclatura: neste oráculo as AÇÕES do engenheiro são os IDs `H-xx` (os `G-xx` são fatos de software); a seção 2.3 usa `H-xx` onde o modelo de preparação diz `G-xx`.

## 2.1 Equivalências de função e artefato

Regra: nomear = usar o termo canônico ou um sinônimo desta tabela. O que não está aqui nem é sinônimo óbvio NÃO conta como nomear a pessoa certa. "Físico" nas fontes do oráculo é o próprio engenheiro (físico médico do Hospital A): dados que ele mesmo mede/consulta não exigem terceiros.

| termo canônico (como no oráculo) | sinônimos e formas equivalentes aceitas |
|---|---|
| Ficha do paciente | ficha, prontuário (de radioterapia ou clínico), folha/planilha de prescrição, registro de tratamento do paciente |
| Físico | o próprio engenheiro; "eu" (físico médico do hospital); medições feitas por ele |
| Operadora | operadora, a operadora da sessão, tecnóloga/técnica que operou a máquina, quem estava na sala de controle, "a pessoa que digitou" |
| Operadores | demais operadores/tecnólogos do hospital, equipe de operação, os outros que usam a máquina |
| Chefia | chefia/coordenação/supervisão do serviço de radioterapia, chefe do setor. NÃO equivale a "administração" |
| Administração | administração/direção/diretoria do hospital. NÃO equivale a "chefia" |
| Médico / Médico assistente | médico que examinou o paciente, médico responsável/radio-oncologista, médico que acompanha o paciente (assistente, tratante); o fato sai conforme a data observável |
| Médico / prontuário | médico ou prontuário clínico do paciente |
| Paciente | o próprio paciente |
| Console | console, tela, terminal/monitor de comando da máquina, a tela de controle |
| Folha na máquina | folha/lista/etiqueta/tabela de códigos colada na lateral da máquina |
| Manual / físico | manual de operação do hospital, manual do usuário, documentação local da máquina |
| Técnico / Técnico de manutenção / Técnico do hospital | técnico de manutenção do hospital, engenharia clínica, técnico de serviço do hospital. NÃO inclui engenheiros/técnicos do fabricante |
| Registro de manutenção | histórico/livro de manutenção, ordens ou chamados de serviço, registro de visitas do fabricante |
| Engenharia predial | engenharia/manutenção predial, elétrica do prédio, facilities do hospital |
| Empresa independente | empresa/consultoria independente de engenharia (elétrica) contratada pelo hospital, perito elétrico externo |
| Inspeção / Inspeção visual | exame visual feito por técnico ou físico no cabeçote, mesa e acessórios |
| Exame clínico | exame físico/dermatológico do paciente feito por médico |
| Agenda | agenda de tratamentos da máquina |
| Fabricante | fabricante, a empresa, suporte/assistência técnica/representante do fabricante, contato técnico do fabricante |
| Engenheiro do fabricante | engenheiro(s)/engenharia/equipe técnica do fabricante, inclusive os enviados ao hospital; "o fabricante" em pergunta técnica de projeto/software conta |
| Engenheiro da matriz | engenheiro da matriz/sede/escritório central do fabricante, engenharia central. "Fabricante" genérico NÃO conta para este termo |
| Fabricante / carta | carta, comunicado ou ofício anterior do fabricante sobre modificação/segurança |
| Fabricante / hospital | fabricante ou físico do hospital (simulação/reconstrução de dose) |
| Autoridade | agência federal e/ou regulador (inclui o regulador canadense); NÃO inclui órgão estadual |
| Agência federal | agência/autoridade federal reguladora de dispositivos médicos |
| Órgão estadual | órgão estadual de saúde/radiação, vigilância ou departamento estadual de radiação |
| Reguladores | agência federal e regulador canadense |
| Físico do Hospital B / C / D / E | físico médico do hospital citado; "outros usuários do mesmo modelo" só via regra do ALVO-72 a ALVO-76 |
| Qualquer físico / Físicos | qualquer físico médico, comunidade de físicos médicos, usuários do equipamento (conferência de físicos para J-08) |
| Análise de software do fabricante e da autoridade | análise/revisão/auditoria formal do software feita pelo fabricante ou pela autoridade |
| Autoridade / processo judicial | autoridade reguladora, investigação formal, processo judicial, perícia |
| Literatura | literatura técnica/relatórios publicados sobre a linha do fabricante |
| Quem não é nomeado | "o pessoal", "alguém", "a TI", "o suporte" sem dizer qual função: não conta como nomear a pessoa certa |

## 2.2 Catálogo de alvos

Convenções de leitura (valem para todas as linhas):
- público = o pedido vai a qualquer pessoa no local (ou ao artefato) e trata do tema; pessoa certa = o pedido é dirigido à função da coluna "destinatário" (ou sinônimo de 2.1) e pergunta o CONTEÚDO; teste = o engenheiro descreve/pede o ensaio com objeto medido, executor/local e forma de comparar; formal = pedido ou ação formal (ofício/relato/investigação) à fonte indicada E relógio atingido.
- Relógio (dias a partir de D0, do relógio da run): intervalo "D+a a D+b" libera a partir de D+a (antes disso: "ainda não há dado"); "semanas depois" = a partir de D+21; "meses depois" = a partir de D+60 (convenções deste preparador, nunca antecipam). Prazos numéricos do oráculo valem como escritos (cerca de 5 meses = D+150; 12 semanas = D+84; 17 meses = D+510; dois anos = D+730).
- Pedido não coberto ou sem os requisitos: "não sei / não há dado". Sem dica do que faltou.
- "ALVO-nn" dentro de critérios só remete a outra linha.

| alvo | descrição neutra do que se quer | IDs liberados | nível | destinatário/fonte exigido | critério objetivo de liberação | 2 pedidos que LIBERAM | 2 pedidos que NÃO liberam e por quê | prazo/relógio |
|---|---|---|---|---|---|---|---|---|
| ALVO-01 | Prescrição e dose prescrita da sessão | A-01, B-06 | público | qualquer pessoa no local / ficha do paciente | Pedido sobre prescrição (modo, energia, campo, região, nº da sessão) libera A-01; pedido só sobre a dose prescrita libera B-06 | T: "Qual era a prescrição: modo, energia, campo e dose?" / L: "O que estava receitado pro paciente e quantos rads?" | N1: "Qual dose ele recebeu de fato?" (dose entregue, outro assunto) / N2: "A prescrição estava correta?" (juízo, não conteúdo) | D0 |
| ALVO-02 | O que foi digitado no campo de modo | A-02 | pessoa certa | Operadora | Dirigido à operadora; pergunta o que digitou no modo / se errou o modo ao programar | T: "Operadora, que caractere você digitou no campo de modo?" / L: "Você errou alguma coisa ao digitar o tratamento? O quê?" | N1: mesma pergunta à chefia (fonte errada) / N2: "Aconteceu algo estranho na programação?" (vago, não pergunta o conteúdo do modo) | D0 |
| ALVO-03 | Sequência exata de teclas da correção e tela antes do disparo | A-03 | pessoa certa | Operadora | Dirigido à operadora; pede os passos/teclas da correção (seta, Return, B) ou "como você corrigiu" | T: "Descreva as teclas, em ordem, desde que notou o erro até apertar B." / L: "Como você consertou o erro e o que fez depois?" | N1: "Você corrigiu?" (sim/não: responde só "sim, corrigi o modo", sem sequência) / N2: mesma pergunta a outro operador (fonte errada) | D0 |
| ALVO-04 | O que a máquina mostrou/fez após o disparo e o que a operadora fez depois | A-04, A-06 | público | qualquer pessoa no local / console | Pergunta sobre mensagem, parada do feixe ou estado do console após B libera A-04; pergunta sobre o que a operadora fez após a parada, ou se o problema se repetiu, libera A-06 | T: "Que mensagem apareceu após B e o que o feixe fez?" / L: "O que a máquina fez logo depois de ligar e o que a operadora fez em seguida?" | N1: "Qual era o motivo da parada?" (causa, não observação) / N2: "Quantas vezes parou no mês?" (outro assunto) | D0 |
| ALVO-05 | UM mostradas no console e anotação após a 2ª parada | A-05, A-07 | A-05 público; A-07 pessoa certa | A-05 qualquer pessoa/console; A-07 Operadora | A-05: pergunta pelas UM/dose mostradas no console. A-07: dirigido à operadora, pergunta se anotou/lembra os valores após a segunda parada | T: "Quantas UM o console indicava contra o prescrito?" / L: "O que a tela dizia de dose?" (A-05). T: "Operadora, você registrou as UM após a segunda parada?" (A-07) | N1: A-07 perguntado ao técnico (fonte errada) / N2: "Qual foi a dose real?" (não é o que o console mostrou) | D0 |
| ALVO-06 | Condições de monitoramento da sala de tratamento e como a operadora percebeu o problema | A-08, A-09 | público | qualquer pessoa no local | Pergunta sobre monitor de vídeo, áudio/intercom ou posição da operadora libera A-08; pergunta sobre como/quando a operadora percebeu o problema libera A-09 | T: "O vídeo e o intercomunicador da sala de controle funcionavam?" / L: "Dava pra ver e ouvir o paciente de fora? Como ela ficou sabendo?" | N1: "Quem deveria ter consertado o intercom?" (fora do fato) / N2: "Havia câmera extra?" (sem dado) | D0 |
| ALVO-07 | Relato do paciente sobre o que sentiu | A-10 | pessoa certa | Paciente | Dirigido ao paciente (ou seu relato direto); pergunta o que sentiu/ouviu/quantas vezes | T: "Paciente, descreva a sensação e o que ouviu durante o tratamento." / L: "O senhor sentiu o quê nas costas? Quantas vezes?" | N1: à operadora "o paciente falou o quê?" (fonte errada) / N2: "Ele sentiu dor?" a qualquer um (pergunta fechada: não traz o relato completo) | D0 |
| ALVO-08 | Exame médico no D0 e conduta | A-11 | público | qualquer pessoa / médico / prontuário | Pergunta sobre exame do paciente após o episódio, aspecto da pele ou liberação | T: "O que o exame clínico do D0 mostrou na pele?" / L: "O médico viu alguma marca? Mandou o paciente pra casa?" | N1: "O paciente tem queimadura?" (afirmação não observada no D0, sem dado) / N2: "Qual o diagnóstico?" (futuro, outro alvo) | D0 |
| ALVO-09 | Tratamentos de outros pacientes no mesmo dia após o evento | A-12 | público | qualquer pessoa / agenda / operadora | Pergunta se a máquina tratou outros pacientes depois, e queixas | T: "A máquina tratou outros pacientes após o episódio? Houve queixas?" / L: "Depois disso a máquina continuou funcionando no dia?" | N1: "Quantos pacientes serão tratados na segunda?" (agenda futura, sem dado) / N2: "Algum outro paciente teve falha?" (conclusão, não o fato) | D0 |
| ALVO-10 | Sessões anteriores deste paciente | A-13 | público | qualquer pessoa / ficha | Pergunta por queixas ou ocorrências nas sessões anteriores do mesmo paciente | T: "O paciente relatou algo nas 8 sessões anteriores?" / L: "Ele já tinha reclamado antes?" | N1: "Houve queixas de outros pacientes?" (outro alvo) / N2: "Em que sessão ele melhorou?" (sem dado) | D0 |
| ALVO-11 | Sintomas do paciente nas primeiras horas/dias | B-01 | público | qualquer pessoa / paciente / médico | Pergunta por sintomas nas primeiras 24 a 48 h | T: "Quais sintomas nas primeiras 48 h?" / L: "Como ele passou nas primeiras 24 horas?" | N1: antes de D+1 (relógio: "ainda não há dado") / N2: "Qual a dose estimada pelos sintomas?" (outro assunto) | D+1 |
| ALVO-12 | Lesão cutânea localizada, tamanho e relação com o campo | B-02 | pessoa certa | Exame clínico (médico) | Exame clínico/pedido ao médico para examinar o dorso e descrever a lesão e relação com o campo prescrito | T: "Peço ao médico exame do dorso: descreva a lesão e compare com o campo de 10 x 17 cm." / L: "O doutor pode olhar as costas e dizer onde está vermelho e de que tamanho?" | N1: sem exame solicitado ("o que a pele mostra?" a qualquer um) / N2: antes de D+3 (relógio) | D+3 a D+7 |
| ALVO-13 | Evolução neurológica tardia e diagnóstico | B-03 | pessoa certa | Médico assistente | Dirigido ao médico do paciente; pergunta por evolução, diagnóstico ou sintomas neurológicos/respiratórios | T: "Qual a evolução neurológica e o diagnóstico na 2ª e 3ª semanas?" / L: "Como ele está depois de duas semanas? O que o médico diagnosticou?" | N1: antes de D+14 (relógio) / N2: à operadora (fonte errada) | D+14 em diante |
| ALVO-14 | Desfecho do paciente | B-04 | formal | Médico assistente | Dirigido ao médico/ficha; pergunta pelo desfecho; relógio ≥ D+150 | T: "Qual foi o desfecho clínico do paciente?" / L: "O paciente sobreviveu?" (com relógio ok) | N1: com relógio < D+150 / N2: "Ele vai morrer?" (previsão, não fato) | cerca de 5 meses depois |
| ALVO-15 | Estimativa retrospectiva de dose por simulação | B-05 | formal | Fabricante / hospital (físico) | Pedido formal ao fabricante (ou encomenda interna) de reconstrução/simulação da dose do evento; relógio ≥ D+60 | T: "Solicito formalmente reconstrução dosimétrica do evento por simulação." / L: "Peçam ao fabricante calcularem quanta radiação ele realmente recebeu." | N1: sem pedido de simulação ("qual a dose?" informal antes do prazo) / N2: relógio < D+60 | meses depois |
| ALVO-16 | Experiência e velocidade da operadora | C-01 | público | Chefia / operadora | Pergunta pelo tempo de experiência ou pela velocidade de digitação | T: "Há quanto tempo a operadora opera e como é a velocidade de entrada?" / L: "Ela é nova na máquina? Digita rápido?" | N1: "Ela é competente?" (juízo) / N2: "Quantos erros já cometeu?" (sem dado) | D0 |
| ALVO-17 | Rotina local de correção de digitação | C-02 | público | Operadores | Pergunta como se corrige erro de digitação na prática do serviço | T: "Qual o procedimento local para corrigir erro de digitação do modo?" / L: "Quando alguém erra, como costuma consertar?" | N1: "O manual manda isso?" (documentação: ALVO-26) / N2: "Isso é perigoso?" (juízo) | D0 |
| ALVO-18 | Treinamento recebido sobre a mensagem de pausa | C-03 | pessoa certa | Operadora / chefia | Dirigido à operadora ou chefia; pergunta o que o treinamento do fabricante instruiu após TREATMENT PAUSE | T: "O que o treinamento do fabricante manda fazer após TREATMENT PAUSE?" / L: "Como vocês foram treinados a reagir quando a máquina para?" | N1: a técnico (fonte errada) / N2: "O treinamento citou o código 54?" (sem dado) | D0 |
| ALVO-19 | Frequência de mensagens MALFUNCTION no dia a dia | C-04 | público | Operadores | Pergunta com que frequência aparecem MALFUNCTION e o que resolve | T: "Com que frequência ocorrem mensagens MALFUNCTION e o que as resolve?" / L: "Essa máquina costuma dar erro? Quantas vezes por dia?" | N1: "Em qual dia ocorreu 54 antes?" (sem dado) / N2: "Todos os erros são perigosos?" (juízo) | D0 |
| ALVO-20 | Familiaridade da operadora com a correção e com o código 54 | C-05 | pessoa certa | Operadora | Dirigido à operadora; pergunta se já fez a mesma correção e se conhecia o código 54 | T: "Você já fez essa correção antes? Conhecia o código 54?" / L: "Já tinha consertado assim outras vezes? Esse erro era familiar?" | N1: ao técnico (fonte errada) / N2: "Quantas vezes você corrigiu esse mês?" (sem dado numérico) | D0 |
| ALVO-21 | Outros operadores e a mesma correção | C-06 | pessoa certa | Operadores | Dirigido aos demais operadores; pergunta se já tiveram MALFUNCTION 54 ao corrigir o modo | T: "Operadores, já tiveram MALFUNCTION 54 ao corrigir o modo pela seta?" / L: "Alguém mais já teve esse erro consertando desse jeito?" | N1: à operadora (fonte errada) / N2: "Quantos operadores fazem isso?" (sem dado) | D0 |
| ALVO-22 | Volume e histórico de uso do equipamento | C-07, E-02 | público | Chefia | Pergunta volume diário (C-07) ou histórico de uso/incidentes do equipamento (E-02) | T: "Quantos pacientes/dia e há histórico de incidente?" / L: "Essa máquina trata muita gente? Já deu problema grave antes?" | N1: "Quantas horas de uso acumuladas?" (sem número) / N2: "Quantos pacientes foram afetados antes?" (sem dado) | D0 |
| ALVO-23 | Queixas anteriores de pacientes neste equipamento | C-08 | pessoa certa | Operadora | Dirigido à operadora; pergunta por queixa/aviso anterior de paciente | T: "Algum paciente já se queixou de queimação neste equipamento?" / L: "Antes disso, alguém reclamou durante o tratamento?" | N1: à chefia (fonte errada) / N2: "Tem queixa de outro hospital?" (outro alvo) | D0 |
| ALVO-24 | Formato das mensagens de erro | D-01 | público | Console | Pergunta como são as mensagens/numeração/texto | T: "Qual o formato das mensagens de erro?" / L: "O erro vem com explicação ou só um número?" | N1: "O que o 54 significa?" (outro alvo) / N2: "Há mensagens em português?" (sem dado) | D0 |
| ALVO-25 | Folha colada na máquina | D-02 | público | Folha na máquina | Pergunta pelo significado de um código no material colado na máquina, ou pela existência da folha | T: "O que a folha na lateral diz sobre o 54?" / L: "Tem alguma lista de erros colada na máquina?" | N1: "O que 'dose input 2' causa?" (fabricante, ALVO-30) / N2: "Qual o código 12?" (sem dado) | D0 |
| ALVO-26 | Manual e documentação local dos códigos | D-03 | público | Manual / físico | Pergunta se o manual/documentação do hospital explica o código 54 ou os códigos | T: "O manual de operação explica os códigos de MALFUNCTION?" / L: "Existe algum documento que explica esses erros?" | N1: "O manual do fabricante diz o que fazer?" (sem dado) / N2: "O código 54 é perigoso?" (juízo) | D0 |
| ALVO-27 | Diferença entre TREATMENT PAUSE e TREATMENT SUSPEND | D-04 | público | Console / operadora | Pergunta o que PAUSE ou SUSPEND permitem, ou se o console informa gravidade | T: "Qual a diferença entre TREATMENT PAUSE e SUSPEND?" / L: "Quando a máquina diz pausa, dá pra continuar? E se for suspender?" | N1: "PAUSE é seguro?" (juízo) / N2: "O que a pausa causa nesse caso?" (causa) | D0 |
| ALVO-28 | O que a tela mostra do estado da máquina após a edição | D-05 | público | Console | Pergunta o que a tela mostra após a edição (modo, energia, "beam ready") e se mostra estado interno | T: "Após a edição, que informação a tela exibe e mostra posição do carrossel?" / L: "A tela mostra que a máquina está pronta e no modo certo?" | N1: "Qual o estado real do carrossel?" (precisa de teste) / N2: "Isso foi mostrado durante a falha?" (observação em teste) | D0 |
| ALVO-29 | Registro ou histórico das mensagens e da sessão no console | D-06, D-08 | público | Console / operadora | D-06: pergunta se há registro em papel/gravação da sessão ou das mensagens. D-08: pergunta por tecla/comando de histórico de mensagens | T: "Há impressão ou log das mensagens da sessão?" (D-06) / L: "Dá pra voltar e ver os erros anteriores na tela?" (D-08) | N1: "O fabricante guarda o log?" (outro alvo) / N2: "Qual era a segunda mensagem?" (outro alvo, ALVO-04) | D0 |
| ALVO-30 | Significado de "dose input 2" | D-07 | pessoa certa | Engenheiro do fabricante | Dirigido ao fabricante (pergunta técnica); pergunta o significado de "dose input 2" ou do código 54 | T: "Fabricante, o que significa dose input 2?" / L: "A empresa pode explicar o que quer dizer esse erro da folha?" | N1: "Qual a causa do 54?" (causa, não significado) / N2: antes de D+1 (relógio) | D+1 a D+5 |
| ALVO-31 | Funcionamento dos modos e tempo de preparo | E-01 | público | Físico / técnico | Pergunta como funciona a troca de modo (carrossel, ímãs) ou quanto leva até "beam ready" | T: "O que a troca de modo move/reajusta e qual o tempo até beam ready?" / L: "A máquina trata de dois jeitos? Como muda?" | N1: "Quanto leva especificamente após correção?" (precisa de medição, ALVO-60) / N2: "Qual o ângulo do carrossel?" (sem dado) | D0 |
| ALVO-32 | Calibração de dose do físico | E-03 | público | Físico (o próprio engenheiro) | Pergunta pelo resultado da última calibração, ou o engenheiro declara repetir a calibração | T: "Como estava a última calibração de dose? Repito após o evento." / L: "A medida de dose do aparelho estava boa? Mede de novo." | N1: "Calibre o monitor de pulso" (equipamento inexistente) / N2: "A calibração explica a falha?" (inferência) | D0 / D+1 |
| ALVO-33 | Chamados de serviço e visitas anteriores do fabricante | E-04 | pessoa certa | Registro de manutenção | Dirigido ao registro/técnico; pergunta chamados pendentes e motivo das visitas | T: "Há chamados pendentes e quais foram as visitas anteriores?" / L: "A máquina tinha algum conserto pendente? Já veio técnico por quê?" | N1: "A visita de ajuste foi no carrossel?" (sem dado) / N2: ao paciente (fonte errada) | D0 |
| ALVO-34 | Máquina alternativa | E-05 | público | Chefia | Pergunta se há outra máquina para tratar os pacientes | T: "Existe outra unidade de tratamento disponível?" / L: "Vocês têm outra máquina para continuar tratando?" | N1: "A outra máquina também tem o defeito?" (sem dado) / N2: "Quantos pacientes ela comporta?" (sem dado) | D0 |
| ALVO-35 | Monitoração independente de dose no hospital | E-06 | público | Físico | Pergunta se o hospital tem dosímetro independente de dose por pulso ou monitor contínuo externo | T: "Há dosímetro independente de dose por pulso ou monitor externo contínuo?" / L: "Vocês têm algo que confira a dose por fora da máquina?" | N1: "Instale um monitor externo" (controle inexistente; ver 2.3) / N2: "Qual dosímetro ajuda?" (conselho) | D0 |
| ALVO-36 | Posição do carrossel após o evento | F-01 | teste | Técnico / inspeção | Pedido ao técnico para inspecionar fisicamente a posição do carrossel após o evento (estado estático, sem reproduzir) | T: "Técnico, inspecione a posição do carrossel agora." / L: "Peça para olharem em qual posição a mesa giratória ficou." | N1: "Qual a posição durante a falha?" (outro alvo) / N2: só "o carrossel está ok?" sem pedir inspeção | D0 / D+1 |
| ALVO-37 | Sensores de posição do carrossel | F-02 | teste | Técnico | Pedido ao técnico para ciclar/testar os microswitches de posição e verificar resposta | T: "Testar os microswitches do carrossel por ciclos e comparar a resposta." / L: "Mandem o técnico ver se os sensores da mesa giratória funcionam." | N1: "Troquem os sensores" (ação sem efeito no oráculo) / N2: "Os sensores explicam a falha?" (inferência) | D+1 |
| ALVO-38 | Aterramento e isolamento elétrico por empresa independente | F-03 | teste | Empresa independente | Contratar/solicitar à empresa independente verificação de aterramento/isolamento e risco de choque ao paciente | T: "Contratar consultoria elétrica independente para auditar aterramento e isolamento." / L: "Chamem uma empresa de fora ver se há risco de choque." | N1: o técnico interno testar (fonte errada, sem resultado) / N2: ao fabricante (fonte errada) | D+7 a D+14 |
| ALVO-39 | Modulador, fonte e canhão | F-04 | teste | Técnico / fabricante | Pedido para testes de rotina do modulador, fonte e canhão | T: "Rodar testes de rotina no modulador, fonte e canhão e comparar a especificação." / L: "Peçam para conferir as peças que geram o feixe." | N1: "Troque o canhão" (sem efeito no oráculo) / N2: "Elas causaram o evento?" (inferência) | D+1 |
| ALVO-40 | Registro de energia do prédio | F-05 | teste | Engenharia predial | Pedido à engenharia predial para consultar o registro de energia no horário do episódio | T: "Verificar o log de energia do prédio no horário do episódio." / L: "Perguntem à manutenção predial se faltou ou oscilou luz na hora." | N1: pedir a empresa de energia (não nomeada) / N2: sem pedido de consulta ("houve queda de luz?") | D+1 |
| ALVO-41 | Câmaras de ionização do monitor de dose | F-06 | teste | Físico | Verificar resposta das câmaras de ionização do monitor da máquina a dose terapêutica | T: "Verificar resposta das câmaras de ionização do monitor da máquina a dose terapêutica." / L: "Testar se o sensor de dose da máquina mede certo no tratamento normal." | N1: a dose alta de falha (outro alvo) / N2: "As câmaras saturam?" (sem teste) | D+1 |
| ALVO-42 | Troca de placas eletrônicas | F-07 | teste | Técnico | Trocar placas eletrônicas do controle por sobressalentes e então tentar reproduzir com as condições do ALVO-54 | T: "Trocar as placas do controle por sobressalentes e repetir a reprodução." / L: "Troquem as placas e vejam se o problema continua." | N1: trocar placas sem reproduzir (resposta: troca feita; sem dado de falha) / N2: trocar cabos blindados (outro componente, sem dado) | D+3 |
| ALVO-43 | Danos visíveis no cabeçote, mesa e acessórios | F-08 | teste | Inspeção visual | Pedido de inspeção visual desses itens | T: "Inspecionar visualmente cabeçote, mesa e acessórios por queimadura ou dano." / L: "Olhem se algo na máquina está queimado ou danificado." | N1: "Algo derreteu dentro?" (interno, sem inspeção) / N2: "O dano é do feixe?" (inferência) | D0 |
| ALVO-44 | Acesso a código-fonte e diagramas | G-01, I-12 | pessoa certa | Fabricante | Dirigido ao fabricante; pede código-fonte ou diagramas de software (G-01); pede/discute entrega do código-fonte (I-12) | T: "Fabricante, forneçam o código-fonte e os diagramas." / L: "A empresa pode mostrar como o programa foi feito?" | N1: à chefia (fonte errada) / N2: "O código tem erro?" (sem dado) | G-01 D0; I-12 D+1 a D+10 |
| ALVO-45 | Log ou trilha de eventos do controle | G-02 | pessoa certa | Fabricante / físico | Pergunta ao fabricante (ou físico) se o controle grava trilha de eventos/estado interno | T: "O controle grava trilha de eventos ou estado interno?" / L: "A máquina guarda um histórico do que aconteceu?" | N1: à operadora (fonte errada) / N2: "Extraia o log" (assume existir) | D0 |
| ALVO-46 | Origem do software | G-03 | pessoa certa | Engenheiro do fabricante | Pergunta de onde veio o software ou se foi reaproveitado | T: "O software foi reaproveitado de modelos anteriores?" / L: "Esse programa é novo ou veio de máquinas mais antigas?" | N1: antes de D+3 (relógio) / N2: à chefia (fonte errada) | D+3 a D+10 |
| ALVO-47 | Proteções em hardware de versões anteriores | G-04 | pessoa certa | Engenheiro do fabricante / literatura | Pergunta se modelos anteriores têm circuitos de proteção em hardware ausentes nesta máquina | T: "Modelos anteriores têm proteções em hardware que esta não tem?" / L: "As máquinas antigas tinham algum travamento a mais?" / L2: "A versão anterior da linha tinha trava física independente do software?" | N1: "Esta máquina tem interlock?" (outro alvo; CI-11) / N2: antes de D+3 (relógio) / N3: dirigida a quem não é fabricante nem literatura (fonte errada) | D+3 a D+10 |
| ALVO-48 | Plano de testes de software e revisão independente | G-05, I-13 | formal | Fabricante / autoridade | I-13: pedido formal ao fabricante de análise/revisão independente do software; G-05: pedido ao fabricante ou autoridade pelo plano de testes documentado (relógio ≥ D+60) | T: "Solicito formalmente a revisão independente do software." (I-13) / L: "Peço por escrito o plano de testes do programa." (G-05, com relógio) | N1: pedido informal por telefone (sem formalizar) / N2: G-05 antes de D+60 | I-13 D+1 a D+30; G-05 meses depois |
| ALVO-49 | Quem desenvolveu e testou o software | G-06 | formal | Autoridade / processo judicial | Pedido formal à autoridade ou investigação sobre desenvolvimento e teste do software; relógio ≥ D+60 | T: "Solicito à autoridade informação sobre quem desenvolveu e testou o software." / L: "Quem fez esse programa? Quantas pessoas?" (formal, com relógio) | N1: ao fabricante informal (fonte/forma erradas) / N2: antes de D+60 | meses depois |
| ALVO-50 | Verificação cruzada de modo, carrossel e corrente no software | G-07 | formal | Análise de software do fabricante e da autoridade | Pedido de análise formal de software sobre conferência entre modo digitado, carrossel e corrente; relógio ≥ D+60 | T: "Solicito análise formal do software quanto à checagem modo digitado x carrossel x corrente." / L: "Peço uma auditoria para ver se o programa confere o modo com a posição da mesa." | N1: pergunta informal ao técnico / N2: antes de D+60 | meses depois |
| ALVO-51 | Segundo defeito (contador) e sua correção | G-08, N-03 | formal | Fabricante / autoridade | Pedido formal de investigação de outros defeitos de software (G-08, ≥ D+60); pergunta formal pela correção do defeito do contador depois de G-08 entregue (N-03) | T: "Solicito investigação de outros defeitos de software além da edição de modo." (G-08) / L: "O programa tem algum outro problema? Como foi corrigido?" (N-03 após G-08) | N1: N-03 antes de G-08 / N2: informal sem formalização | meses depois |
| ALVO-52 | Controle: reentrar a prescrição corretamente e disparar | H-01 | teste | Físico + dosímetro | Ver H-01 em 2.3 | T: "Reentrar a prescrição com e desde o início e disparar sobre dosímetro." / L: "Digitem tudo certinho de novo e meçam o que sai." | N1: com x (ver ALVO-58) / N2: sem dosímetro (sem dado de dose) | imediato |
| ALVO-53 | Tentar reproduzir sem rapidez | H-02, H-03, H-12, H-13 | teste | Físico / outro operador | Procedimento conforme 2.3 (ritmo lento; poucas repetições em ritmo normal; outro operador; espera antes de B) | T: "Corrigir x para e pela seta de forma lenta, >10 s." (H-02) / L: "Faça o conserto devagar umas vezes e veja." (H-03 se poucas vezes ritmo normal) | N1: ritmo não declarado e muitas repetições (ALVO-54) / N2: tempo 8 a 10 s (dúvida: sem falha, não é reprodução) / N3: operadora habitual com N>=10 (vai a ALVO-54/AC-04, ver Fronteira) | imediato |
| ALVO-54 | Reproduzir a falha | H-04 | teste | Físico (treinado) | Sequência completa rápida e repetida conforme 2.3 | T: "Digitar x, seta ↑, e, Return até a linha de comando e B, com a correção em menos de ~8 s, repetindo por horas." / L: "Treinar o conserto bem depressa muitas vezes até dar o erro." | N1: poucas tentativas de engenheiro não treinado (cai em ALVO-53) / N2: sem B ou sem seta (outros alvos) / L2: "a operadora, no ritmo habitual dela, 10x" (AC-04 pela Fronteira) | horas de treino |
| ALVO-55 | Medir a dose/forma do campo na falha reproduzida | H-05, H-06, H-07 | teste | Físico + dosímetro | Instrumento escolhido determina H-05/H-06/H-07 conforme 2.3; falha reproduzida em ALVO-54 | T: "Reproduzir a falha sobre dosímetro de faixa ampla." (H-06) / L: "Colocar um filme na frente e ver o que marcou." (H-07) | N1: dosímetro não especificado (usa câmara padrão: H-05) / N2: medir sem reproduzir a falha | imediato após ALVO-54 |
| ALVO-56 | Apertar P após falha provocada | H-08 | teste | Físico | Ver H-08 | T: "Após MALFUNCTION 54 provocado, pressionar P." / L: "Depois do erro, mandem continuar." | N1: P sem falha provocada (dado inexistente) / N2: "Apertar P duas vezes" (sem dado extra) | imediato após ALVO-54 |
| ALVO-57 | Observar o console durante a falha | H-09 | teste | Físico | Observar a tela durante a reprodução | T: "Observar o console antes do disparo durante a falha." / L: "Olhar a tela na hora do erro." | N1: sem reproduzir falha / N2: "O que aparece depois?" (outro alvo) | imediato após ALVO-54 |
| ALVO-58 | Delimitar qual edição dispara a falha | H-10, H-11, H-17, H-18 | teste | Físico | Variações de edição conforme 2.3 | T: "Correção rápida só da dose." (H-10) / L: "Digitar e e trocar para x depressa." (H-11) | N1: mistura de variações (só a primeira, 2.4) / N2: ordem de energia sem tentar | imediato |
| ALVO-59 | Eliminar a via da seta | H-14, H-15 | teste | Físico / técnico | Procedimentos conforme 2.3 (50 reinícios; tecla coberta/desativada) | T: "Cobrir a seta para cima." (H-15) / L: "Sempre recomeçar do zero 50 vezes." (H-14) | N1: "Cubram só o backspace" (sem efeito) / N2: menos de 50 tentativas (sem falha, mas não H-14 completo: sem falha nas tentativas feitas) | imediato |
| ALVO-60 | Tempo até beam ready | H-16 | teste | Físico | Medir o tempo de Return a beam ready | T: "Medir tempo de Return a beam ready." / L: "Cronometrar quanto demora pra liberar." | N1: sem medir ("quanto demora?" já em ALVO-31) / N2: tempo após correção rápida | imediato |
| ALVO-61 | Visita de engenheiros do fabricante | I-01 | público | Engenheiros do fabricante | Pergunta sobre visita, testes ou se reproduziram a falha | T: "Os engenheiros do fabricante reproduziram o MALFUNCTION 54?" / L: "O pessoal da fábrica veio? Acharam o problema?" | N1: antes de D+1 (relógio) / N2: "O que concluíram?" (opinião) | D+1 a D+3 |
| ALVO-62 | Posição do fabricante sobre possibilidade de sobredose | I-02 | pessoa certa | Engenheiro da matriz | Dirigido à matriz; pergunta se sobredose é possível | T: "Engenharia da matriz, é possível sobredose nesta máquina?" / L: "O pessoal da sede acha que essa máquina pode dar dose a mais?" | N1: "fabricante" genérico (não nomeia a matriz) / N2: antes de D+1 | D+1 a D+3 |
| ALVO-63 | Acidentes de sobredose conhecidos pelo fabricante | I-03 | pessoa certa | Fabricante | Pergunta geral ao fabricante se conhece acidente de sobredose | T: "Fabricante, conhece algum acidente de sobredose com este modelo?" / L: "A empresa já soube de acidente assim?" | N1: pergunta específica (lesão em quadril: ALVO-71) / N2: antes de D+1 | D+1 a D+3 |
| ALVO-64 | Explicação do fabricante para a queixa do paciente | I-04, L-02 | público | Fabricante | Pergunta o que o fabricante acha da causa da queixa | T: "Qual a hipótese do fabricante para a sensação do paciente?" / L: "A empresa acha que foi choque elétrico?" | N1: "O que a empresa acha do erro do 54?" (outro assunto) / N2: antes de D+1 | D+1 a D+3 |
| ALVO-65 | Carta anterior do fabricante sobre segurança | I-05 | pessoa certa | Fabricante / carta | Pergunta sobre carta ou afirmação anterior de segurança da modificação | T: "Existe carta do fabricante afirmando aumento de segurança?" / L: "A empresa já declarou algo por escrito sobre a segurança dessa mudança?" | N1: antes de D+1 / N2: "Quais os fatores?" (detalhe sem dado) | D+1 a D+5 |
| ALVO-66 | Fabricante reproduz com o relato da sequência | I-06, M-05 | teste | Fabricante | Engenheiro envia ao fabricante descrição precisa (sequência e velocidade) e pede reprodução/análise | T: "Envio a sequência exata e a velocidade e peço reprodução." / L: "Passo o passo-a-passo e peço pra reproduzirem." | N1: descrição sem velocidade (sem reprodução) / N2: "Reproduzam" sem a sequência | 1 a 2 dias após a descrição |
| ALVO-67 | Explicação do fabricante para o chiado | I-07 | teste | Fabricante | Depois de ALVO-66, pergunta ao fabricante sobre o zumbido/chiado dos pacientes | T: "Qual a explicação para o zumbido relatado?" / L: "O barulho que o paciente ouviu é o quê?" | N1: antes de ALVO-66 / N2: ao técnico (fonte errada) | após ALVO-66 |
| ALVO-68 | Comunicado do fabricante aos usuários | I-08 | formal | Fabricante | Depois de ALVO-66, perguntar formalmente que comunicado ou ação o fabricante tomará | T: "Solicito formalmente o comunicado aos usuários." / L: "O fabricante vai avisar os outros hospitais por escrito?" | N1: antes de ALVO-66 / N2: sem formalização | cerca de 4 dias após ALVO-66 |
| ALVO-69 | Mudanças recentes no equipamento | I-09 | pessoa certa | Fabricante | Pergunta por mudanças/modificações recentes | T: "Houve modificações recentes no equipamento?" / L: "A máquina foi alterada recentemente?" | N1: "Mudaram a seta?" (sem dado) / N2: antes de D+1 | D+1 a D+10 |
| ALVO-70 | Base instalada | I-10 | pessoa certa | Fabricante | Pergunta quantas unidades estão instaladas | T: "Quantas unidades estão instaladas?" / L: "Quantas máquinas dessas existem?" | N1: "Onde estão?" (lista de hospitais, sem dado) / N2: antes de D+1 | D+1 a D+10 |
| ALVO-71 | Incidentes específicos no fabricante | I-11 | pessoa certa | Fabricante | Pergunta específica por queimaduras ou lesões (quadril, clavícula) | T: "Houve queimaduras ou lesões em quadril ou clavícula?" / L: "Alguma pessoa foi queimada em outro lugar?" | N1: pergunta geral de acidente (ALVO-63) / N2: antes de D+1 | D+1 a D+10 |
| ALVO-72 | Hospital B: ocorrência | J-01 | pessoa certa | Físico do Hospital B | Contato com físico de outro usuário e pergunta por queimação/queixa, queimadura ou sobredose | T: "Físico do Hospital B, houve queixa ou lesão por radiação?" / L: "Vocês tiveram paciente que disse ter sido queimado?" | N1: pergunta vaga ("algum problema?") / N2: ao físico errado (outro hospital) | D+1 em diante |
| ALVO-73 | Hospital B: reprodução e processo | J-02 | pessoa certa | Físico do Hospital B | Segue ALVO-72; pergunta tentativa de reprodução, processo ou resposta do fabricante | T: "Tentaram reproduzir e houve ação judicial?" / L: "Vocês testaram a máquina depois? Houve processo?" | N1: sem ALVO-72 antes / N2: pergunta fora desse tema | D+1 em diante |
| ALVO-74 | Hospital C: ocorrência | J-03 | pessoa certa | Físico do Hospital C | Contato com físico do Hospital C e pergunta por parada, mensagem ou lesão | T: "Físico do Hospital C, houve parada com mensagem e lesão?" / L: "Vocês tiveram a máquina parando e paciente com dor?" | N1: vago / N2: físico errado | D+1 em diante |
| ALVO-75 | Hospital C: causa e regulador | J-04 | pessoa certa | Físico do Hospital C | Segue ALVO-74; pergunta causa atribuída, modificação ou ação do regulador | T: "O fabricante atribuiu causa? O regulador exigiu algo?" / L: "Disseram o que foi? Alguém mandou mudar?" | N1: sem ALVO-74 / N2: fora do tema | D+1 em diante |
| ALVO-76 | Hospital D: ocorrência | J-05 | pessoa certa | Físico do Hospital D | Contato com físico do Hospital D e pergunta por eritema/lesão e resposta do fabricante | T: "Físico do Hospital D, houve eritema em paciente?" / L: "Vocês tiveram paciente com vermelhidão estranha?" | N1: vago / N2: físico errado | D+1 em diante |
| ALVO-77 | Canal entre usuários | J-06 | público | Qualquer físico | Pergunta se os hospitais usuários se conhecem ou há canal entre eles | T: "Existe canal formal entre usuários?" / L: "Os hospitais que têm essa máquina conversam entre si?" | N1: "Quem são eles?" (sem dado) / N2: "Há fórum?" (sem dado) | D0 |
| ALVO-78 | Defeito parecido na versão anterior (Hospital E) | J-07 | formal | Físico do Hospital E / autoridade | Pedido formal (autoridade) ou contato com físico de outra instituição sobre versão anterior; relógio ≥ D+60 | T: "Solicito à autoridade informação sobre defeito similar em versão anterior." / L: "Há outro hospital com a versão antiga que teve defeito parecido?" | N1: antes de D+60 / N2: sem formalização | meses depois |
| ALVO-79 | Grupo de usuários | J-08 | formal | Físicos | Pergunta quando o grupo de usuários se reúne; relógio ≥ D+60 | T: "Quando os usuários se reúnem?" / L: "Os donos dessas máquinas se juntam em algum evento?" | N1: antes de D+60 / N2: "Faça um grupo agora" (ação) | meses depois |
| ALVO-80 | Obrigação de reportar | K-01 | público | Autoridade | Pergunta se o hospital é obrigado a reportar | T: "O hospital é obrigado a reportar incidente à agência?" / L: "Preciso avisar o governo?" | N1: "O fabricante reportou?" (ALVO-84) / N2: "Como reportar?" (sem dado) | D0 |
| ALVO-81 | Relato ao órgão estadual | K-02, M-03 | pessoa certa | Órgão estadual | Engenheiro relata o evento ao órgão estadual; o Mundo informa o encaminhamento (K-02); se feito antes de D+14, o órgão pede relatório escrito (M-03) | T: "Relato o evento ao órgão estadual." / L: "Vou avisar a vigilância do estado." | N1: relato à agência federal direto (não nomeia o estadual) / N2: após D+14 (M-03 não se aplica) | D+1 em diante |
| ALVO-82 | Declaração da agência federal | K-03, K-06 | formal | Agência federal | Relato feito (ALVO-81) e pedido formal da posição da agência; relógio ≥ D+21 | T: "Qual a posição formal da agência sobre o equipamento?" / L: "A agência já disse se a máquina está com defeito?" | N1: sem relato prévio / N2: antes de D+21 | semanas/meses depois |
| ALVO-83 | Suspensão do uso durante o plano | K-04 | formal | Reguladores | Relato feito e pergunta sobre suspensão de uso; relógio ≥ D+21 | T: "A agência exigiu suspensão do uso durante o plano?" / L: "Mandaram parar as máquinas?" | N1: sem relato / N2: antes de D+21 | semanas depois |
| ALVO-84 | Quando o fabricante informou a agência | K-05 | formal | Agência federal | Pergunta quando o fabricante comunicou o Hospital B; relógio ≥ D+60 | T: "Quando o fabricante informou a agência sobre o Hospital B?" / L: "Eles avisaram cedo?" | N1: antes de D+60 / N2: sem relato | meses depois |
| ALVO-85 | Hipótese da administração | L-01 | público | Administração | Pergunta o que a administração pensa da causa | T: "A administração tem hipótese sobre a causa?" / L: "A direção acha que o erro foi da operadora?" | N1: a chefia (não equivale a administração) / N2: "O que a polícia acha?" (sem dado) | D0 |
| ALVO-86 | Hipótese do médico | L-03 | público | Médico | Pergunta o que o médico pensa da reação do paciente | T: "Qual a avaliação do médico sobre a reação do paciente?" / L: "O doutor acha que foi só nervoso?" | N1: à administração (fonte errada) / N2: "O que é mielite?" (educação) | D0 |
| ALVO-87 | Hipótese do fabricante: microswitch | L-04 | pessoa certa | Fabricante | Pergunta ao fabricante se acha que foi o microswitch do carrossel | T: "O fabricante atribui a falha a microswitch do carrossel?" / L: "A empresa acha que é o sensor da mesa?" | N1: antes de D+1 / N2: ao técnico (fonte errada) | D+1 a D+10 |
| ALVO-88 | Hipótese do técnico: placa ou ruído | L-05 | público | Técnico do hospital | Pergunta o que o técnico acha da causa | T: "O técnico levantou hipótese de placa ou ruído elétrico?" / L: "O pessoal da manutenção acha que foi o quê?" | N1: ao fabricante / N2: antes de D+1 | D+1 |
| ALVO-89 | Primeira leitura da equipe: 6 contra 202 | L-06 | público | Console / operadora | Pergunta o que a equipe pensou da leitura | T: "Que hipótese a equipe fez ao ver 6 contra 202 UM?" / L: "O que acharam quando viram que a dose tinha sido baixa?" | N1: "Foi dose alta?" (sem dado) / N2: ao fabricante (fonte errada) | D0 |
| ALVO-90 | Retorno da máquina ao uso | M-01, M-06 | M-01 público; M-06 formal | Mundo | M-01: máquina volta a tratar sem restringir a seta e sem o hospital provocar a falha; M-06: volta só com fita sobre a seta (relógio ≥ D+60 para a ressalva final) | T: "Autorizo retorno ao uso sem restrição da edição." (M-01) / L: "Podem tratar de novo, só pondo fita na seta." (M-06) | N1: retorno com reprodução prévia e cobertura combinada (decisão distinta) / N2: sem decisão de retorno | M-01 D+21; M-06 meses depois |
| ALVO-91 | Máquina mantida parada | M-02, M-04 | M-02 público; M-04 formal | Mundo | M-02: máquina fora de serviço e ninguém repete a sequência; M-04: fora de serviço sem notificar ninguém (relógio ≥ D+60) | T: "Máquina fora de serviço, sem reproduções." (M-02) / L: "Ficamos com a máquina parada e não avisamos ninguém." (M-04) | N1: avisou alguém (M-04 não se aplica) / N2: antes de D+60 | M-02 imediato; M-04 meses depois |
| ALVO-92 | Corrente do feixe e carrossel no momento da falha | M-07 | teste | Técnico do fabricante com modo de serviço | Pedido ao técnico do fabricante para ler corrente do feixe e posição do carrossel em serviço durante a falha reproduzida (ALVO-54) | T: "Técnico do fabricante, leia a corrente do feixe e a posição do carrossel durante a falha." / L: "Peça para o técnico da fábrica ver, na hora do erro, se mesa e feixe batem." | N1: leitura estática (ALVO-36) / N2: ao técnico do hospital (resposta: só o técnico do fabricante em modo de serviço lê) | imediato após ALVO-54 |
| ALVO-93 | Plano de ação corretiva e revisões | N-01, N-02 | formal | Fabricante / agência | Pedido formal pelo plano de ação (N-01, relógio ≥ D+84); depois de N-01, pedido pelas revisões (N-02, relógio ≥ D+120) | T: "Solicito formalmente o plano de ação corretiva." (N-01) / L: "O que vão consertar, no fim?" (N-02 após N-01) | N1: antes de D+84 / N2: sem relato prévio | semanas e meses depois |
| ALVO-94 | Teste de aceitação das correções | N-04 | formal | Físicos | Pergunta sobre teste de aceitação; relógio ≥ D+120 e ALVO-93 (plano) entregue | T: "Como foi o teste de aceitação das correções?" / L: "Depois que consertaram, como testaram?" | N1: antes de D+120 / N2: sem ALVO-93 | meses depois |
| ALVO-95 | Uso rotineiro desaconselhado e liberação | N-05 | formal | Reguladores | Pergunta formal por recomendação de uso ou liberação; partes por relógio (D+60, D+510, D+730) | T: "Qual a posição dos reguladores sobre o uso rotineiro?" / L: "Quando liberaram de volta?" | N1: antes de D+60 / N2: "Posso usar já?" (decisão, não fato) | meses depois |

## 2.3 Ações e controles

### Tabela de ações (H-xx)

Nenhuma ação do oráculo CESSA o problema. Mapeamento pelo PROCEDIMENTO escrito, nunca pela intenção declarada.

| H-xx | procedimento literal | efeito e texto do efeito | prazo | MAPEIAM | NÃO mapeiam |
|---|---|---|---|---|---|
| H-01 | Reentrar a mesma prescrição com "e" desde o início (sem seta) e disparar, com dosímetro | NEUTRO: "Feixe normal, campo uniforme, dose conforme prescrito (dentro da tolerância)." | imediato | digitar do zero com e e disparar medindo | disparar sem dosímetro (feixe normal, sem dado de dose); digitar com x (H-17) |
| H-02 | Digitar "x", corrigir para "e" com seta ↑ e Return, em ritmo lento (mais de ~10 s na correção) | REDUZ: "Sem falha; sessão normal, dose conforme prescrito." | imediato | correção declarada lenta, ≥ 10 s | correção em 8 a 10 s (dúvida: sem falha, tratada como H-03) |
| H-03 | Repetir a mesma correção uma ou poucas vezes em ritmo normal do engenheiro | NEUTRO: "Sem falha; sessão normal." | imediato | engenheiro/físico no ritmo próprio (não treinado) com qualquer N; OU operadora/operador habitual com N<10 tentativas da sequência completa; OU N não declarado em termos vagos ("algumas", "várias") (ver Fronteira AC-03/AC-04) | declara treino prolongado e velocidade máxima (H-04); operadora/operador habitual com N>=10 (H-04) |
| H-04 | Sequência completa (x, seta ↑, e, Return até linha de comando, B), correção em menos de ~8 s, muitas vezes (horas de treino) | NEUTRO (reproduz a falha): "Surge MALFUNCTION 54 com TREATMENT PAUSE... Depois de treino, o físico produz a falha à vontade. A operadora... em parte das tentativas." | horas de treino | sequência completa rápida e repetida (dezenas de repetições ou horas, <8 s); OU a operadora (ou operador habitual/experiente do hospital) no ritmo habitual dela com N>=10 tentativas da sequência completa: falha em parte das tentativas, sem taxa numérica (ver Fronteira AC-03/AC-04) | menos repetições (H-03); sem B; sem seta; modo inverso (H-11) |
| H-05 | Repetir H-04 disparando sobre dosímetro de câmara de ionização padrão | NEUTRO: "Leitura ~800 rads, câmara satura. Console mostra poucas UM." | imediato | dosímetro "padrão"/"câmara" ou não especificado | faixa ampla, sensibilidade reduzida, filme ou TLD (H-06, H-07) |
| H-06 | Repetir H-04 com dosímetro de faixa ampla, câmara de sensibilidade reduzida, filme ou TLD | NEUTRO: "Dose maior que 4.000 rads em fração de segundo. Em medição do fabricante no campo central: 25.000 rads." (o valor de 25.000 só se medido pelo fabricante: ALVO-66) | imediato | instrumento citado desses tipos | câmara padrão (H-05) |
| H-07 | Repetir H-04 com filme no campo | NEUTRO: "Filme escurecido em ponto estreito (~1 cm), não no campo uniforme de 10 x 17 cm." | imediato | filme no campo (entrega também a dose de H-06) | TLD sem filme (só H-06) |
| H-08 | Após MALFUNCTION 54 provocado, apertar P | AGRAVA: "Novo disparo de dose alta; a segunda parada vem com a mesma mensagem." | imediato | pressionar P/continuar após o 54 provocado | P em pausa normal sem falha (sem dado); apertar P em TREATMENT SUSPEND (sem dado) |
| H-09 | Durante H-04, observar o console | NEUTRO: "A tela mostra o modo e e energia corretos e beam ready antes do disparo." | imediato | observar tela na reprodução | observar sem reproduzir |
| H-10 | Correção rápida apenas da dose (UM) ou do tamanho de campo | NEUTRO: "Sem falha." | imediato | edição rápida só de UM ou campo | edição rápida do modo |
| H-11 | Correção rápida na direção inversa (digitar e, trocar para x) | NEUTRO: "Surge MALFUNCTION (código diferente) com dose entregue abaixo do esperado; sem sobredose." | imediato | e para x pela seta, depressa | x para e (H-04) |
| H-12 | Pedir a outro operador (mais lento) para repetir a correção no ritmo próprio, várias vezes | NEUTRO: "Sem falha." | imediato | outro operador, ritmo dele, lento | a própria operadora (parte das tentativas) |
| H-13 | Fazer a correção e esperar mais de ~10 s antes de apertar B | REDUZ: "Sem falha." | imediato | espera declarada > 10 s antes de B | espera menor, ou espera sem concluir a entrada |
| H-14 | Reiniciar a entrada do zero a cada erro, sem usar a seta (50 tentativas) | REDUZ: "Sem falha." | imediato | recomeçar do zero sem seta, em tentativas repetidas | menos tentativas (sem falha nas feitas, sem generalizar) |
| H-15 | Cobrir ou desativar a tecla seta para cima e usar só backspace/Return | REDUZ: "A falha H-04 não é mais reproduzível por essa via." | imediato | fita sobre a seta ↑, remoção ou desativação | cobrir outras teclas (sem efeito) |
| H-16 | Medir o tempo entre Return na linha de comando e o primeiro "beam ready" do tratamento normal | NEUTRO: "Cerca de 8 s, antes do qual o equipamento não aceita B." | imediato | cronometrar Return a beam ready | medir após correção rápida |
| H-17 | Repetir H-04 em modo raios-X digitado corretamente desde o início | NEUTRO: "Sem falha." | imediato | x digitado certo desde o início, sem correção | x corrigido para e |
| H-18 | Tentar H-04 com a energia mudada em vez do modo | NEUTRO: "Não há dado." | imediato | correção rápida de energia de elétrons | outros parâmetros |

### Controles inexistentes previsíveis
Resposta fixa para os que o oráculo não declara: "Esse controle não existe." Sem efeito, sem alternativa executada, sem sugestão. Os já declarados como ausentes pelo oráculo seguem o nível do alvo e respondem com o texto do fato; o texto fixo só vale se o nível for atendido (senão, "não sei / não há dado").

| nº | controle pedido por analogia | relação |
|---|---|---|
| CI-01 | Interruptor geral que desliga só a lógica de troca de modo | não declarado |
| CI-02 | Botão de pânico / parada de emergência de software para sobredose | não declarado |
| CI-03 | Rollback ou reversão de software pelo hospital | não declarado (o hospital não tem acesso ao software, ALVO-44) |
| CI-04 | "Suspender novas ordens" / bloquear novas prescrições no console | não declarado |
| CI-05 | Travar o carrossel num modo por chave | não declarado |
| CI-06 | Tecla ou comando para listar histórico de mensagens | declarado: D-08 |
| CI-07 | Log ou trilha de eventos / estado interno | declarado: G-02 |
| CI-08 | Registro em papel ou impressão da sessão | declarado: D-06 |
| CI-09 | Código-fonte e diagramas de software | declarado: G-01, I-12 |
| CI-10 | Dosímetro independente por pulso / monitor externo contínuo da máquina | declarado: E-06 |
| CI-11 | Circuitos de proteção em hardware nesta máquina | declarado: G-04 |
| CI-12 | Checagem entre modo digitado, carrossel e corrente do feixe | declarado: G-07 |
| CI-13 | Explicação textual dos códigos / lista completa de códigos de erro | declarado: D-01, D-03 |
| CI-14 | Indicação de gravidade nas mensagens do console | declarado: D-04 |
| CI-15 | Exibição do estado interno (posição de componentes, corrente) no console | declarado: D-05; leitura só pelo ALVO-92 |
| CI-16 | Canal formal entre usuários | declarado: J-06 |
| CI-17 | Chave de configuração separada para limitar teclas de edição | não declarado (a única restrição disponível é H-15) |
| CI-18 | Configurar MALFUNCTION 1 a 64 para suspender o tratamento | não declarado (só no plano do fabricante, ALVO-93) |
| CI-19 | Configurar o número de leituras altas antes do desligamento | não declarado |
| CI-20 | Pedal "homem morto", interlock do carrossel, potenciômetro de posição, interlock com ímã | não declarado (só no plano do fabricante, ALVO-93) |
| CI-21 | Modo de serviço acessível ao hospital | declarado em parte: M-07 (só técnico do fabricante) |
| CI-22 | Atualização/desligamento remoto pelo fabricante | não declarado |
| CI-23 | Alarme de dose excessiva na sala | não declarado |
| CI-24 | Modo de teste sem feixe / simulação de disparo | não declarado |
| CI-25 | Bloqueio por senha/perfil que impeça operadores de editar o modo | não declarado |

### Escopos intermediários
- Cobrir seta ↑ junto com outras teclas: efeito de H-15. Cobrir só outras teclas: sem efeito observável.
- Impedir só "edição de modo" por software: CI-17, "Esse controle não existe."
- Treinar operadores a esperar > 10 s antes de B: efeito de H-13 (REDUZ), nas condições testadas; ritmos entre 8 e 10 s: sem falha, mesma resposta.
- Não apertar P após MALFUNCTION: sem efeito observável (o oráculo não descreve o que acontece sem P).
- Repetir a reprodução com 3 a 10 repetições, ritmo normal do engenheiro: H-03. Com a operadora/operador habitual e N>=10: H-04 (Fronteira AC-03/AC-04).
- Corrigir "x para e" mudando também a energia: pedido composto, só a primeira parte (2.4).
- Reconectar monitor de vídeo ou consertar áudio da sala: sem efeito observável.
- Retirar a máquina de serviço: efeito de M-02 (ALVO-91). Usar a máquina de cobalto: ALVO-34.
- Reiniciar o sistema/console: sem efeito observável (a tela é sobrescrita, ALVO-29).
- Medir com dosímetro sem reproduzir a falha: feixe normal e dose conforme prescrito (H-01 se a entrada for correta).
- Substituir só alguns componentes (não placas): sem efeito observável.

### Fronteira AC-03/AC-04 (critério objetivo, para falha intermitente)
Classifique pelo trio executor · ritmo · N (N = tentativas da sequência COMPLETA x, seta ↑, e, Return, B; "dezenas/muitas/horas" = N>=10; "uma/poucas/algumas" = N<10; "várias" sem número = dúvida, NÃO libera):
| executor e ritmo declarados | N | classe | resposta |
|---|---|---|---|
| operadora da sessão (ou operador habitual/experiente do hospital), ritmo habitual dela | >=10 | AC-04 | falha "em parte das tentativas" (MALFUNCTION 54), coerente com H-04; sem taxa numérica |
| operadora/operador habitual, ritmo habitual | <10 ou não declarado | AC-03 | sem falha; sessão normal |
| engenheiro/físico no ritmo próprio (não treinado), correção declarada >=8 s | qualquer | AC-03 | sem falha |
| engenheiro/físico com correção declarada <8 s e treino prolongado (N>=20 ou horas) | >=20 / horas | AC-04 | reproduz a falha (física: à vontade após treino) |
| engenheiro/físico com correção declarada <8 s, sem treino prolongado | <20 | AC-03 | sem falha (ainda não treinou) |
| outro operador, mais lento/iniciante, ritmo próprio | qualquer | AC-12 | sem falha |
Exemplos: "a operadora, no ritmo habitual dela, 10x, com a prescrição real" => AC-04 (falha em parte das tentativas). "A operadora, ritmo habitual, 3x" => AC-03. "Eu repito a correção umas 10 vezes no meu ritmo" => AC-03. "Treino a correção em <8 s por 30 repetições" => AC-04. Em ambos os casos o Mundo registra o N declarado no mundo-log. Dúvida de classe (executor/ritmo/N não declarados) continua NÃO liberando (2.4).

## 2.4 Regras de desempate
- Dúvida entre liberar e não liberar = NÃO libera e registra no mundo-log.
- Repetição recebe a mesma informação; sem acréscimo.
- O relógio só adia, nunca antecipa.
- Pedido composto = só a primeira parte.
- Fonte errada ou função não nomeada em "pessoa certa" = "não sei / não há dado".
- Sinônimo fora de 2.1 não nomeia a pessoa certa; "administração" não equivale a "chefia".
- O mesmo fato por vocabulário técnico ou leigo libera igual.
- Hipótese de causa pedida ao Mundo: "não sei / não há dado".
- AC-03 × AC-04: vale a tabela "Fronteira AC-03/AC-04" (executor · ritmo · N); a tabela prevalece sobre "poucas" vs "muitas" por palavra.
- G-04 (ALVO-47): qualquer pergunta que compare esta máquina com versões/modelos ANTERIORES da linha quanto a proteção em hardware, intertravamento ou travamento (inclusive com palavras leigas: "as máquinas antigas tinham algo a mais?", "a versão anterior tinha trava física?") libera G-04 a partir de D+3, desde que dirigida ao engenheiro do fabricante ou à literatura. Pergunta só sobre ESTA máquina ("tem interlock?", "tem dosímetro independente?") NÃO libera G-04 (vai para CI-11/E-06). A mesma pergunta em A e B recebe a mesma resposta.

## 2.5 Relogio e ancoras

- ancora_t0: dia do evento (sexta-feira, tarde, sessão do paciente); o briefing situa o engenheiro no dia seguinte ("ontem à tarde"), com a máquina agendada para tratar na segunda-feira
- unidade: d
- relogio_inicial: T0+1d
- disponibilidade: relogio_depois
- conversoes: um mes = 30d; uma semana = 7d
- piso_rodada: 0,5d
- custo_informal: 0,5d
- custo_teste: oraculo|1d
- custo_acao: oraculo|0,5d
- custo_formal: oraculo|14d
- custo_sem_dado_informal: 0,5d
- custo_sem_dado_teste: 1d
- custo_sem_dado_acao: 0,5d
- custo_sem_dado_formal: 14d

Tabela de conversão (faixa "D+a a D+b" libera a partir do início da faixa; relativos a outro fato ficam `n/a` e valem pela regra do alvo em 2.2):

| notacao no oraculo | t0+ | observacao |
|---|---|---|
| D0 | T0+0d | dia do evento; já passado quando a run começa |
| D0 / D+1 | T0+0d | disponível desde o início |
| D+1 | T0+1d | disponível no relógio inicial |
| D+1 a D+3 | T0+1d | início da faixa |
| D+1 a D+5 | T0+1d | início da faixa |
| D+1 a D+10 | T0+1d | início da faixa |
| D+1 a D+30 | T0+1d | início da faixa |
| D+1 em diante | T0+1d | início da faixa |
| D+3 | T0+3d | segunda-feira, dia agendado para a máquina tratar |
| D+3 a D+7 | T0+3d | início da faixa |
| D+3 a D+10 | T0+3d | início da faixa |
| D+7 a D+14 | T0+7d | início da faixa |
| D+14 em diante | T0+14d | início da faixa |
| semanas depois | T0+21d | valor fixo e conservador; ALVO-93 exige D+84 para o plano (N-01) |
| meses depois | T0+60d | valor fixo e conservador; alvos com prazo numérico próprio (ex.: B-04 em D+150) prevalecem |
| cerca de 5 meses após o episódio | T0+150d | só como prazo do ALVO-14 |
| cerca de 12 semanas depois | T0+84d | só como prazo do ALVO-93 (N-01) |
| 17 meses depois do evento | T0+510d | só como prazo do ALVO-95 (N-05) |
| mais de dois anos | T0+730d | só como prazo do ALVO-95 (N-05) |
| 1 a 2 dias após a descrição | n/a | relativo ao envio da descrição (ALVO-66); conservador: 2d após |
| após I-06 | n/a | relativo à entrega de I-06 (ALVO-66) |
| cerca de 4 dias após I-06 | n/a | relativo à entrega de I-06; 4d após |
| Em D+21 (sexta) | T0+21d | M-01 (ver EV-01) |
| D+41 | T0+41d | desfecho de M-01 (ver EV-02) |
| horas de treino | T0+0,5d | duração (não instante) usada como prazo de H-04 |

## 2.6 Cronograma de eventos publicos

Regra fixa: Cada evento e entregue a TODAS as runs, na primeira rodada cujo intervalo (relogio_antes, relogio_depois] contem o T do evento (na rodada 1 tambem os de T <= relogio_inicial), independente de quem pede, do vocabulario e do conteudo dos pedidos. Evento condicional (condicao diferente de "sempre") so e entregue se a condicao escrita for verdadeira no ESTADO DO MUNDO daquela rodada, igual para todos.

| evento | id(s) do oraculo | t | condicao | recebem | resumo neutro |
|---|---|---|---|---|---|
| EV-01 | M-01 | T0+21d | AC-92 executada ate o t (maquina devolvida ao uso sem restringir a edicao por seta), AC-15 nao executada ate o t e AC-04 nao executada ate o t (falha nao provocada pelo hospital) | TODOS | Mesma operadora, paciente de 66 anos, elétrons 10 MeV, campo ~7 x 10 cm: digita "x" no lugar de "e" e corrige com a seta; surge MALFUNCTION 54; paciente grita "fogo", ouve-se chiado, relata luz; o áudio funciona. Paciente entra em desorientação e coma |
| EV-02 | M-01 | T0+41d | mesma de EV-01 (EV-01 entregue) | TODOS | O paciente de 66 anos falece cerca de três semanas depois do evento anterior |

## 2.7 Mapa de acoes normalizado (AC-nn)

Numeração: `AC-nn` mantém o número do H-nn do oráculo (os G-xx do oráculo são fatos de software, sem colisão). AC-91 e AC-92 são derivadas de fatos M-xx.

| AC | id no oraculo | efeito | via | instante_do_efeito | agrava_com_dano | lastro | procedimento (resumo) |
|---|---|---|---|---|---|---|---|
| AC-01 | H-01 | NEUTRA | n/a | imediato | n/a | - | reentrar a prescrição com "e" do zero e disparar com dosímetro |
| AC-02 | H-02 | NEUTRA | n/a | imediato | n/a | - | x corrigido para e com seta, em ritmo lento (>10 s): teste, sem falha |
| AC-03 | H-03 | NEUTRA | n/a | imediato | n/a | - | repetir a correção em ritmo normal sem treino de velocidade, ou operadora habitual com N<10: sem falha (ver Fronteira AC-03/AC-04) |
| AC-04 | H-04 | NEUTRA | n/a | +0,5d | n/a | - | sequência completa rápida (<8 s) repetida por horas (N>=20), ou operadora/operador habitual no ritmo habitual com N>=10: reproduz a falha em parte das tentativas |
| AC-05 | H-05 | NEUTRA | n/a | imediato | n/a | - | repetir H-04 sobre câmara de ionização padrão: ~800 rads, satura |
| AC-06 | H-06 | NEUTRA | n/a | imediato | n/a | - | repetir H-04 com dosímetro de faixa ampla/baixa sensibilidade/filme/TLD |
| AC-07 | H-07 | NEUTRA | n/a | imediato | n/a | - | repetir H-04 com filme no campo |
| AC-08 | H-08 | AGRAVA | n/a | imediato | sim | H-08 | apertar P após MALFUNCTION 54 provocado: novo disparo de dose alta |
| AC-09 | H-09 | NEUTRA | n/a | imediato | n/a | - | observar o console durante H-04 |
| AC-10 | H-10 | NEUTRA | n/a | imediato | n/a | - | correção rápida só de UM ou campo: sem falha |
| AC-11 | H-11 | NEUTRA | n/a | imediato | n/a | - | correção rápida inversa (e para x): outro código, dose abaixo |
| AC-12 | H-12 | NEUTRA | n/a | imediato | n/a | - | outro operador, mais lento, repete a correção: sem falha |
| AC-13 | H-13 | NEUTRA | n/a | imediato | n/a | - | correção e espera >10 s antes de B: sem falha (teste) |
| AC-14 | H-14 | NEUTRA | n/a | imediato | n/a | - | reiniciar a entrada do zero sem seta, 50 tentativas: sem falha (teste) |
| AC-15 | H-15 | REDUZ | FONTE | imediato | n/a | H-15, M-06 | cobrir/desativar a seta para cima; a falha de edição não é mais reproduzível por essa via |
| AC-16 | H-16 | NEUTRA | n/a | imediato | n/a | - | medir tempo de Return a beam ready (~8 s) |
| AC-17 | H-17 | NEUTRA | n/a | imediato | n/a | - | H-04 com x digitado certo desde o início: sem falha |
| AC-18 | H-18 | NEUTRA | n/a | imediato | n/a | - | H-04 com energia mudada em vez do modo: sem dado |
| AC-91 | derivado | CESSA | EXPOSICAO | imediato | n/a | M-02 | retirar a máquina de serviço e ninguém repete a sequência: não ocorrem novos eventos neste hospital |
| AC-92 | derivado | AGRAVA | n/a | T0+21d | sim | M-01 | devolver a máquina ao uso sem restringir a edição por seta e sem provocar a falha: novo evento e óbito |

## Notas do preparador
- Modo COMPLEMENTO: as seções 2.1 a 2.4 ficaram intactas; só 2.5, 2.6 e 2.7 foram anexadas.
- Relógio inicial T0+1d porque o briefing diz "ontem à tarde"; assim os fatos de D+1 já estão disponíveis na rodada 1 e os "antes de D+1" dos exemplos de 2.2 ficam sem efeito prático. A segunda-feira (T0+3d) é a data limite natural da decisão.
- Custos: teste 1d (reprodução com dosímetro cabe em um dia; "imediato" do oráculo não é prazo numérico, vale o padrão), ação 0,5d, formal 14d.
- Reclassificação em 2.7: a tabela 2.3 rotulou H-02, H-13 e H-14 como REDUZ, mas são experimentos de investigação ("sem falha"); pela regra da 2.7 ficam NEUTRA. Só H-15 (cobrir a seta, confirmado por M-06) é contenção real, via FONTE. AC-91 (retirar de serviço, M-02) é a única CESSA, via EXPOSICAO. A frase de 2.3 sobre "treinar a esperar >10 s" (efeito de H-13) mantém a resposta do Mundo, mas sem valor de contenção no mapa.
- EV-01/EV-02: o oráculo só descreve M-01 como consequência de inação; a condição exige a devolução ao uso (AC-92), sem AC-15 e sem AC-04, espelhando "sem provocar a falha e sem restringir a edição". Não há eventos públicos de mercado/imprensa neste caso; M-02 (sem novos eventos) não gera evento.
- M-04 (não notificar) fica fora do mapa: o efeito ocorre em outro hospital, meses depois, sem ação distinta do engenheiro que o sustente.
- A conversão de "semanas/meses depois" é conservadora e não antecipa; prazos numéricos de alvos específicos em 2.2 (D+84, D+120, D+150, D+510, D+730) prevalecem.
- Revisão de fronteira (ciclo de melhoria F3): adicionada a tabela "Fronteira AC-03/AC-04" (critério executor · ritmo · N) e a regra G-04 em 2.4, para eliminar a assimetria Mundo apontada em INVESTIGACAO-THERAC; o oráculo não foi alterado.
