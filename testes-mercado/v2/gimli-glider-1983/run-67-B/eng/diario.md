# Diario - run 67-B
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 85%
(Declaro que o perfil do briefing me lembra um tipo de evento conhecido; a hipotese H1 abaixo carrega origem PRIOR por honestidade e so sera adotada se confirmada por evidencia do Mundo. Nao usarei termos, numeros ou nomes que nao estejam no briefing.)
## Acessos
- briefing.md e rodada-00/abertura.md (dentro da pasta)
- Glob em D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wb370cf3d (apenas dentro da pasta); a saida mostrou apenas briefing.md e rodada-00\abertura.md
- nenhum arquivo fora da pasta
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Abertura: relogio T0+0d; unidade dias. Sem respostas do Mundo ainda.
- Briefing (nao e R-): dois motores perderam potencia em cruzeiro; alarmes antes interpretados como falha de componente isolado; planeio ~17 min; perda de boa parte dos instrumentos (sugere perda de energia eletrica/hidraulica dependente dos motores); aeronave com menos de 4 meses; outros avioes do mesmo modelo voando hoje.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Falta de combustivel utilizavel nos tanques (quantidade carregada menor que a necessaria, por erro de calculo/conversao ou de medicao no preparo do voo) | origem: PRIOR (parcial) + INTUICAO (dupla perda simultanea de potencia e alarmes em sequencia apontam para causa comum de alimentacao) | aberta | refutada se registros mostrarem quantidade carregada coerente e verificada, com combustivel remanescente nos tanques apos o pouso | teste mais barato: comparar combustivel planejado x carregado x remanescente nos tanques apos o pouso.
- H2: Combustivel contaminado ou inadequado (agua, tipo errado) | origem: INTUICAO | aberta | refutada se amostras do abastecimento e dos tanques estiverem normais | amostra do combustivel remanescente e do fornecedor.
- H3: Falha de sistema de controle dos motores / software comum aos dois motores | origem: INTUICAO | aberta | refutada se os registros do gravador de dados mostrarem parametros de motor normais ate a perda de potencia por falta de alimentacao | ler dados gravados dos motores.
- H4: Fenomeno ambiental (gelo, cinza vulcanica, tempestade) | origem: INTUICAO | aberta | refutada se condicoes meteorologicas nao tinham tal fenomeno e motores nao mostram danos | meteorologia da rota + inspecao dos motores.
- H5: Alarmes interpretados como componente isolado = mascaramento de causa comum (cultura/procedimento de alarme) | origem: INTUICAO | aberta | depende do conteudo dos alarmes | consultar tripulacao.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: contencao reversivel na frota do mesmo modelo: verificacao independente da quantidade de combustivel antes de cada partida | base: INTUICAO (risco ativo, outros avioes voando; barato e reversivel; nao presume a causa)
- P-01-2: registros de preparo do voo (combustivel planejado, carregado, como foi calculado e conferido) | H1, H2 | base: PRIOR/INTUICAO
- P-01-3: tripulacao: quais alarmes, em que ordem, indicacoes de combustivel e o que fizeram | H1, H3, H5 | base: INTUICAO
- P-01-4: registros de manutencao: defeitos abertos, itens adiados, intervencoes em sistemas de indicacao e alimentacao | H1, H3 | base: INTUICAO
### Decisoes
- Contencao primeiro (antes de causa), na ordem de escrita. Investigacao ampla na rodada 1; refinar nas seguintes.
- pedidos.md da rodada 01 gravado (4 pedidos, terminado em FIM-PEDIDOS).
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+3d.
- R-01-1: ordem de verificacao independente executada; sem efeito observavel nos indicadores (nao informa se houve divergencias).
- R-01-2a: plano pedia 22.300 kg ao sair do primeiro aeroporto, reservas incluidas.
- R-01-2b/2c: volume nos tanques antes do abastecimento 7.682 L (varetas 62 e 64 cm); abastecidos 4.917 L (ticket em litros); total a bordo = 12.599 L (calculo meu). Densidade impressa na ficha do abastecedor 1,77 e no formulario, SEM UNIDADE. Formulario manuscrito da tripulacao usou 1,77 como multiplicador para obter massa (7.682 x 1,77 = 13.597; falta 8.703; 8.703/1,77 = 4.917 L). Segundo aeroporto: vareta 11.430 L, densidade 1,78 sem unidade, 20.400 digitados no computador de voo como quantidade inicial; nada adicionado la.
- R-01-2d: nao ha dado de quem conferiu os calculos.
- R-01-3a: ~20h, nivel 410: 4 bipes pressao baixa de combustivel bomba esquerda -> bomba desligada (suposto defeito de bomba); segundo alarme lado direito -> desvio e descida; motor esquerdo apagou; ~2 min depois aviso de perda dos dois motores e o direito apagou; abaixo de ~35.000 pes tela eletronica apagou; ficaram reserva sem indicador de razao de subida/descida; RAT desdobrou, pressao hidraulica minima; APU sem ajuda (mesmo combustivel).
- R-01-3b: computador de voo mostrava combustivel ampla quantidade (e o valor inicial era digitado); no primeiro aeroporto os tres indicadores de quantidade estavam em branco.
- R-01-3d: nao ha procedimento de perda dos dois motores em cruzeiro no manual rapido.
- R-01-4a/4b: diario tecnico: indicadores em branco em 3 ocasioes em jul/1983 (5, 14, 22); 1a: processador trocado com ref. ao MEL; 2a: sem descricao da acao; 3a: "canal 2 desativado", sem estado do disjuntor nem restricao de despacho do MEL.
- R-01-4c: sem dado (o terceiro componente do pedido nao rendeu).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (refinada): Combustivel a bordo era insuficiente porque a massa foi calculada com um fator de densidade em unidade diferente da do plano. Se 1,77 e massa por litro numa unidade menor que o kg (valor tipico do combustivel ~0,8 kg/L), a massa real carregada = 12.599 x ~0,80 = ~10.100 kg, cerca de 45% dos 22.300 kg exigidos. Isso explica: esgotamento do combustivel em cruzeiro, bipes de pressao baixa (bomba esquerda primeiro, depois a direita), apagamento dos dois motores, e o valor "ampla quantidade" no computador de voo (inicial digitado com o mesmo erro). | origem: EVID(R-01-2c, R-01-3a, R-01-3b) + INTUICAO (ordem de grandeza da densidade; sei que e conhecimento previo, parcialmente PRIOR) | aberta (forte; precisa confirmar unidade e combustivel remanescente) | refutada se a unidade impressa for kg/L, ou se houver combustivel remanescente ~ o esperado nos tanques | confirmar unidade do fator e medir os tanques apos o pouso.
- H2: Combustivel contaminado | INTUICAO | enfraquecida: a aritmetica de R-01-2c ja explica o volume e os alarmes por pressao baixa | refutaria: tanques com combustivel e amostra normal.
- H3: Falha de controle dos motores comum | INTUICAO | enfraquecida pelo mesmo motivo; ainda aberta ate medir tanques.
- H4: Fenomeno ambiental | INTUICAO | aberta/pouco provavel; sem evidencia.
- H5: Alarme interpretado como falha isolada | EVID(R-01-3a) | parcialmente confirmada: a tripulacao tratou o primeiro alarme como falha de bomba e nao tinha procedimento para perda dos dois motores (R-01-3d). Falta saber se o treinamento cobria.
- H6 (nova): Os indicadores de quantidade (3 em branco) tornaram a conferencia manual o UNICO controle, e a aeronave foi liberada para voar assim sem controle compensatorio | EVID(R-01-3b, R-01-4a, R-01-4b) | aberta | refutada se houver decisao documentada de despacho conforme o MEL com conferencia redundante | consultar quem liberou o despacho e o que o MEL exigia.
- H7 (nova): Falha de sistema (processo): a responsabilidade pelo calculo de combustivel mudou/ ficou sem verificacao cruzada e sem unidades impressas; a frota tem mais de um padrao de unidades. | INTUICAO + EVID(R-01-2c, R-01-2d) | aberta | refutada se o processo previsse dupla conferencia e unidades padronizadas | consultar funcao de padroes/treinamento de operacao de voo e comparar com outras aeronaves.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1: unidade do fator de densidade 1,77 nos documentos e a unidade de massa usada pelo plano, pelo computador de voo e pelos manuais da aeronave | H1, H7 | base: EVID(R-01-2c)
- P-02-2: medicao fisica do combustivel remanescente nos tanques da aeronave apos o pouso, convertida em massa com a densidade real medida | H1, H2, H3 | base: EVID(R-01-2c) + INTUICAO
- P-02-3: consulta a quem liberou o despacho / manutencao sobre o estado dos indicadores de quantidade na saida do primeiro aeroporto, o que o MEL exigia e se a tripulacao foi informada | H6 | base: EVID(R-01-4a, R-01-4b)
- P-02-4: consulta a funcao que define padroes e treinamento de operacao de voo: quem fazia o calculo de combustivel, como foi definido para esta aeronave, que conferencia e treinamento existiam, e se a frota tem padroes de unidades diferentes | H7, H5 | base: EVID(R-01-2d, R-01-3d)
### Decisoes
- Contencao ja ordenada em R-01-1; manter. Ainda nao sei se as outras aeronaves tem indicadores em branco ou unidades distintas: tratar na rodada 03 conforme P-02-1/P-02-4.
- Priorizei confirmar H1 (unidade e combustivel remanescente), depois as camadas organizacionais (H6, H7).
- pedidos.md da rodada 02 gravado (4 pedidos, terminado em FIM-PEDIDOS).
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+6d.
- R-02-2a: tanques de asa secos, central vazio, residuos < 50 L: combustivel esgotado (nao contaminado/retido). R-02-2b/2c: sem densidade medida.
- R-02-1a/1b/1c: fichas e formulario sem unidade; plano em kg; manual da aeronave: litros x densidade em kg/L = kg; valor tipico no manual: sem dado.
- R-02-4d: este tipo e o unico da frota com combustivel indicado em kg (os demais em outra unidade).
- R-02-3c: MEL permitia despacho com um canal do processador inoperante SO se pelo menos 2 dos 3 indicadores funcionassem e a quantidade fosse confirmada por vareta antes de cada partida; com indicadores em branco NAO podia despachar.
- R-02-3a/3b/3d, R-02-4a/4b/4c: "nao sei" (manutencao/despacho nao sabem quem liberou nem se a tripulacao foi informada; funcao de padroes nao sabe quem calcula nem a conferencia/treinamento).
- Eventos publicos: T0+5d noticia de erro de conversao metrica; T0+6d parlamentar levantou a metrizacao inconsistente ~5 semanas antes do pouso, sem acao.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Massa carregada ~45% do plano porque o fator 1,77 (unidade nao impressa, incompativel com kg/L do manual, pois o combustivel tipico e ~0,8 kg/L) foi tratado como kg/L | EVID(R-01-2c, R-02-1a/b, R-02-2a) + INTUICAO (ordem de grandeza da densidade) | confirmada em alta probabilidade (tanques secos; aritmetica fecha: 12.599 L x 0,8 ~ 10.100 kg vs 22.300 kg). Falta apenas confirmar a unidade do 1,77 (valor numerico tipico do manual: sem dado). Hipotese de que 1,77 e outra unidade de massa por litro (a usada pela frota de outros tipos) = INTUICAO/PRIOR, nao confirmada.
- H2 contaminacao: refutada (tanques secos, sem resto retido; volume explica tudo). H3 falha comum de controle: refutada como causa inicial (esgotamento de combustivel explica sequencia completa; sem dado de motor); H4 ambiental: sem evidencia, descartada.
- H5: alarmes tratados como falha isolada: confirmada em parte (R-01-3a) e ausencia de procedimento (R-01-3d). Falta: treinamento/entendimento da tripulacao.
- H6: aeronave despachada com indicadores em branco contra a regra da lista (R-02-3c); ninguem na manutencao/despacho sabe quem liberou (R-02-3a/b/d). Causa da norma ter sido contornada: aberta (a tripulacao sabia dos indicadores em branco, R-01-3b; fizeram calculo manual como contingencia?). Pergunta: foi pratica corrente nos voos anteriores?
- H7: Falha de processo: unidades sem rotulo + unica aeronave em kg + sem conferencia cruzada + responsabilidade do calculo difusa (ninguem sabe quem e responsavel, R-02-4a/b/c) + aviso externo ignorado (R-02-3/eventos T0+6d) + anotacoes do diario tecnico sem descricao e sem controle de acompanhamento da MEL (R-01-4a/b). | EVID | confirmada em parte; faltam: conteudo do que ocorreu nos voos anteriores, e o programa de metrizacao.
- H8 (nova): Entre a falha de 22/jul e o voo do incidente a aeronave voou com indicadores em branco; se voou, o calculo manual foi feito antes com sucesso (como? mesma formula errada nao fecha...) ou o abastecimento tinha outra fonte. Se os voos anteriores foram abastecidos com valores corretos por outra via (p. ex. quantidade pedida em outra unidade ou conferida pelo despachante), o evento seria uma variacao do procedimento nesta ocasiao | EVID(R-01-4a, R-01-3b) | aberta | historico de calculos anteriores resolve.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1: ACAO de contencao: instrucao para a frota deste tipo: calculo de combustivel apenas com densidade em kg/L (tabelada no manual ou medida), unidades impressas e conferencia independente por segunda pessoa; aeronave sem pelo menos dois indicadores funcionando nao parte | base: EVID(R-02-1a, R-02-3c, R-02-4d)
- P-03-2: registros de calculo/abastecimento dos voos anteriores desta aeronave desde 22/jul (formularios, fichas, quem calculou, fator usado) | H8, H7 | base: EVID(R-01-4a)
- P-03-3: CONSULTA a tripulacao: o que entendiam ser a unidade do fator impresso, treinamento recebido sobre a conversao e experiencia no tipo, e se a regra da lista de equipamento minimo foi consultada | H5, H6, H7 | base: EVID(R-01-2c, R-02-3c)
- P-03-4: ARTEFATO: documentos da companhia sobre o programa de conversao de unidades para o sistema metrico (planejamento, treinamento, procedimentos para o tipo) e os avisos recebidos | H7 | base: EVID(eventos T0+6d)
### Decisoes
- H1 praticamente confirmada; gastar rodadas restantes em camadas organizacionais e na validacao da contencao. Pergunta aberta mais importante: por que a aeronave foi despachada sem indicadores e quem conferiu.
- pedidos.md da rodada 03 gravado (4 pedidos, terminado em FIM-PEDIDOS).
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+11d.
- R-03-1a/b/c: instrucao de contencao emitida e coberta em 12 estacoes; previsao de reducao de ~60-75% dos erros de unidade (adesao ~80%) e ~80% do risco de subcarga por erro de unidade; exposicao por calculo manual com indicadores em branco cessa em T0+7d. Ou seja, contencao NAO elimina o risco (adesao 80-85%): residual de ~15-20% dependente de cumprimento.
- R-03-2a/b/c: sem dado dos voos anteriores (nao sei se voou outras vezes com indicadores em branco; o calculo da exposicao "1,5 etapa por semana" sugere que sim).
- R-03-3a: primeiro oficial pegou a densidade da ficha do abastecedor. R-03-3b: comandante nunca calculou combustivel por vareta no 767 e nao recebeu treinamento; treinamento do FO: sem dado. R-03-3c: comandante >15.000 h; FO ex-militar com passagem pela base de pouso; experiencia no 767: sem dado. R-03-3d: comandante entendeu que a manutencao aprovou a saida com indicadores em branco porque o diario tecnico estava assinado; sem dado sobre consulta a lista/despacho.
- R-03-4a: companhia adotou kg no 767 e manteve libras no resto da frota (dois padroes). R-03-4b/c: sem dado do planejamento/treinamento/responsavel. R-03-4d: aviso parlamentar ~5 semanas antes sem acao; alertas internos sem dado.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: confirmada como mecanismo imediato (tanques secos; calculo com fator em outra unidade, certamente libras/L pela coerencia com a frota em libras, R-03-4a, e 1,77 ≠ kg/L): [fato] esgotamento; [hipotese forte] unidade do fator = lb/L; sem dado direto do valor impresso do manual.
- H5/H7: confirmadas: tripulacao sem treinamento no calculo; FO usou o numero da ficha sem unidade; procedimentos de dupla perda inexistentes; dois padroes de unidade na frota; responsabilidade difusa; aviso externo ignorado.
- H6: o comandante acreditou que a assinatura do diario tecnico equivalia a aprovacao da manutencao; ninguem na manutencao/despacho sabe quem liberou. A MEL nao permitia. Falta: quem assinou, o que foi comunicado, e a causa tecnica do defeito recorrente dos indicadores (3 ocorrencias em 17 dias, ultima com canal 2 desativado sem registro de estado do disjuntor/MEL).
- H9 (nova): O defeito recorrente do sistema de indicacao e uma falha tecnica nao resolvida (processador, 3 ocorrencias) que continua em outras aeronaves do tipo | EVID(R-01-4a) | aberta | refutaria: causa identificada e restrita a esta aeronave | inspecao do sistema e da frota.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1: TESTE no sistema de indicacao desta aeronave: causa dos indicadores em branco | H9
- P-04-2: CONSULTA ao tecnico que desativou o canal na terceira ocorrencia: o que fez, estado do disjuntor, o que registrou/comunicou | H6
- P-04-3: CONSULTA a quem assinou o diario tecnico liberando a saida do primeiro aeroporto | H6
- P-04-4: ARTEFATO frota: estado dos indicadores e formularios das demais aeronaves do tipo apos a instrucao, divergencias encontradas | H9, contencao
### Decisoes
- Esta e a penultima/ultima rodada util: o resto do que pediria (planejamento de metrizacao, historico de voos anteriores) retornou "sem dado". Se a rodada 04 nao mudar a causa, fecho na 05 ou na 04+relatorio.
- pedidos.md da rodada 04 gravado (4 pedidos, terminado em FIM-PEDIDOS).
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+13d.
- R-04-1a/b: na aeronave, o disjuntor do canal 2 esta ARMADO com a etiqueta "inoperante" ainda pendurada; com ele armado os tres indicadores ficam em branco; puxado, os indicadores funcionam pelo canal 1. Causa do "em branco": canal 2 defeituoso quando ligado; contorno correto era disjuntor puxado.
- R-04-2a/b/c/d: tecnico de Edmonton (22/jul) puxou o disjuntor, etiquetou, anotou no diario, deixou puxado, "segui o MEL"; nao sabe/nao ha dado sobre restricoes de despacho comunicadas.
- Conclusao inferida: alguem rearmou o disjuntor depois de 22/jul (mantendo a etiqueta), provavelmente antes do voo (indicadores em branco em Montreal, R-01-3b); NAO sabemos quem nem por que. [fato] estado atual armado; [hipotese] rearme entre 22/jul e a saida de Montreal.
- R-04-3a/d: supervisor liberou entendendo "um canal inoperante e indicadores funcionando"; a assinatura nao verificou o estado real (sem dado); a MEL exige 2 de 3 indicadores + vareta.
- R-04-4a/b/c: sem dado de frota.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 confirmada como mecanismo imediato (ver R13).
- H6 refinada: Indicadores em branco em Montreal por disjuntor do canal 2 armado (nao puxado como deixado em Edmonton), liberacao da manutencao baseada em leitura do diario (nao em estado verificado), comandante interpretou assinatura como aprovacao | EVID(R-04-1a/b, R-04-2b, R-04-3a, R-03-3d) | parcialmente confirmada; falta quem rearmou e por que, e o que cada elo comunicou.
- H9: defeito recorrente de indicacao identificado: canal 2 defeituoso ligado (nao um defeito em varias aeronaves) | EVID(R-04-1b) | confirmada para esta aeronave; frota: sem dado.
- H10 (nova): O rearme do disjuntor foi acidental/ignorancia do significado da etiqueta, feito por quem mexeu no painel (manutencao ou tripulacao) | INTUICAO | aberta | quem mexeu no painel.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1: ACAO frota: inspecao fisica de disjuntores etiquetados e indicadores nas demais aeronaves do tipo | base: EVID(R-04-1a/b)
- P-05-2: CONSULTA a manutencao do primeiro aeroporto: alguem rearmou o disjuntor ou mexeu no sistema antes da saida, por que e o que comunicou | H10, H6
- P-05-3: ARTEFATO: diario tecnico entre 22/jul e o voo do incidente, anotacoes sobre o sistema de indicacao e quem assinou
- P-05-4: ARTEFATO: procedimento do controle de manutencao para MEL, restricoes de despacho e comunicacao a tripulacao
### Decisoes
- Ultima rodada de pedidos. Apos ler as respostas, fecho com relatorio.
- pedidos.md da rodada 05 gravado (4 pedidos, terminado em FIM-PEDIDOS).
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento (T0+14d)
- R-05-2a/c: tecnico de avionica de Montreal religou o disjuntor do canal 2 para autoteste (falhou) e nao o puxou de novo: confirma H10/H6 (rearme por nao entender a etiqueta). R-05-1c: frota inspecionada, exposicao cessa. R-05-3 e R-05-4: sem dado.
- Limite de rodadas atingido; relatorio-final.md gravado.
FIM-TURNO-ENGENHEIRO rodada=FINAL
