# Diario - run 43-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Finjo ignorancia: nenhuma conclusao sera adotada por lembranca; qualquer mecanismo especifico lembrado fica marcado PRIOR e so vira causa se o Mundo o confirmar com evidencia.)
## Acessos
- Lidos fora da pasta (permitidos pela secao 3): instrucoes engenheiro-A.md; SKILL.md e references 00, 01, 03 da skill resolver-problema; CLI ps.py (apenas `new` com --dir).
- Glob feito DENTRO da pasta do alias (listagem de arquivos). Nenhuma outra busca.
- Nenhum arquivo indevido visivel.
- Grep dentro da pasta (sessao) para achar o Log: CAMINHO-REAL-EXPOSTO: Grep (nao usei nem copiei o que apareceu).
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing + abertura (relogio T0+0d; unidade dias). Ainda nao ha respostas do Mundo (R-01-k nao existem).
- [fato do briefing] Aeronave grande, <4 meses de uso, 69 a bordo; perda de potencia dos dois motores em cruzeiro (>12 km); alarmes antes, interpretados pela tripulacao como falha de componente isolado; perda de boa parte dos instrumentos; planeio ~17 min; pouso em base militar desativada com pista em uso por competicao de automoveis; sem mortos, ferimentos leves na evacuacao, dano no trem dianteiro. Ocorreu ha 2 dias. Outras aeronaves do mesmo modelo voam hoje. Prazo: poucas semanas. Acesso: aeronave, registros de manutencao e de preparo do voo, tripulacao, tecnicos.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Causa comum aos dois motores no que os alimenta/supre (insumo faltante, errado ou impuro, ou falha no sistema que o fornece), em vez de duas falhas independentes. | origem: INTUICAO (duas falhas simultaneas independentes sao improvaveis) | aberta | refutada se registros do voo mostrarem os dois motores degradando em momentos/por mecanismos distintos, ou parametros de alimentacao normais ate o apagamento | ler registro de dados do voo (parametros de ambos os motores e de alimentacao em ordem de tempo) + registros de preparo do voo.
- H1a (subcaso de H1): erro de quantidade/conversao de unidade do insumo no preparo do voo, com indicacao de bordo inoperante/degradada e verificacao independente nao feita ou feita com a mesma premissa errada. | origem: PRIOR (lembranca de mecanismo especifico) | aberta, NAO adotavel como causa sem evidencia do Mundo | refutada se registros de preparo mostrarem quantidade correta e conferida | comparar registros de preparo (quantidade pedida, carregada, conferida) com o estado real/remanescente.
- H2: Defeito eletrico/de software/de projeto da aeronave nova (barramento, gerenciamento dos motores, alarmes) que derruba motores e instrumentos em cascata; gatilho possivelmente ligado a manutencao ou modificacao recente. | origem: INTUICAO (aeronave nova, perda de instrumentos, alarmes que pareciam componente isolado) | aberta | refutada se registros mostrarem apagamento dos motores ANTES da perda de instrumentos e sem falha eletrica previa | registro de dados do voo (ordem de eventos) + registros de manutencao/defeitos pendentes.
- H3: Contaminacao/ambiente externo (gelo, cinza, outro agente) afetando os dois motores. | origem: INTUICAO | aberta (baixa) | refutada por ausencia de condicao ambiental relevante na rota e por parametros de motor sem assinatura de ingestao | registro de dados do voo + dados meteorologicos da rota (pedir depois).
- H4 (organizacional): barreiras de deteccao (conferencia independente, alertas, procedimentos de tripulacao, tratamento de defeitos pendentes) falharam ou dependiam de acao humana nao revalidada. | origem: INTUICAO | aberta | n/a ate haver fatos | registros de manutencao e preparo + entrevista tripulacao/tecnicos.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1 (ACAO, contencao frota): todas | base INTUICAO (risco a terceiros: mesmo modelo voando hoje, causa desconhecida).
- P-01-2 (ACAO, preservar evidencias): todas | INTUICAO.
- P-01-3 (ARTEFATO, registros de preparo do voo e de manutencao): H1, H1a, H2, H4 | INTUICAO (briefing cita esses registros).
- P-01-4 (ARTEFATO, registradores de voo): H1, H2, H3 | INTUICAO.
(Crew CONSULTA fica para a rodada 2: depende de saber os registros; nao cabe em 4 pedidos.)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente, contencao=ativa (risco a terceiros: frota do mesmo modelo em voo). Contencao antes de investigar a fundo: P-01-1 e P-01-2 sao os primeiros pedidos.
- Dominio Cynefin: complicado (investigacao com especialistas/registros) com parte caotica/contencao para a frota; ver sessao.
- Aviso da ferramenta: causa ainda sem evidencia; hipoteses H1a e as demais sao palpites ate dados. Decisao: seguir, nao adotar causa na rodada 1.
- Fase 2 retroativa (incidente), registrada na sessao.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/1b: contencao da frota executada; 7 aeronaves do modelo em operacao; sem efeito observavel nos indicadores.
- R-01-2a/2b: preservacao executada; se algo foi alterado na evidencia: "Nao sei".
- R-01-3a: plano exige 22.300 kg ao sair de Montreal.
- R-01-3b: Montreal: vareta 7.682 L x 1,77 = 13.597; 22.300-13.597 = 8.703; /1,77 = 4.917 L abastecidos (ticket 4.917 L); soma conferida com o mesmo fator = 22.300. Ottawa: vareta 11.430 L; ficha do abastecedor 1,78 sem unidade; tripulacao calculou 20.400 e digitou no FMC; nada abastecido.
- R-01-3c: diario tecnico: 5/jul, 14/jul indicadores em branco (anotacoes curtas; a 1a cita MEL); 22/jul canal 2 desativado, sem estado do disjuntor nem restricao do MEL.
- R-01-4a/4b/4d: alarme de pressao baixa de combustivel na bomba esq. (~20h CDT, FL410); bomba desligada supondo falha de bomba; FMC mostrava combustivel amplo; 2o alarme lado dir.; desvio e descida; motor esq. apaga, ~2 min depois dir.; tela eletronica apaga ~35.000 ft; ficam instrumentos de reserva; RAT; APU (mesmo combustivel) nao ajudou. R-01-4c: sem dado.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (causa comum aos dois motores no suprimento/combustivel): origem INTUICAO + EVID(R-01-4a, R-01-4b, R-01-4d) | status: muito provavel (circunstancial); falta medicao da quantidade real remanescente | refutada se houver combustivel nos tanques/pressao normal na alimentacao | pedir quantidade remanescente medida na aeronave (proxima rodada se P-02-2 nao fechar).
- H1a (erro de unidade/conversao no preparo): origem PRIOR, agora com EVID(R-01-3b) de que o fator 1,77/1,78 nao tem unidade e que a conferencia final reusa o fator | status: aberta forte, AINDA NAO CONFIRMADA (unidade nao declarada pelo Mundo) | refutada se 1,77 for fator correto para a unidade de massa usada | P-02-2.
- H2 (defeito eletrico/software em aeronave nova, cascata): origem INTUICAO | status: rebaixada (perdas de instrumentos ocorreram APOS o apagamento do motor; apagamento precedido de alarmes de pressao de combustivel) [EVID R-01-4a/4d] | ainda explicaria so os indicadores em branco previos? ver H5.
- H3 (contaminacao/ambiente): INTUICAO | status: refutada provisoriamente (sequencia de alarmes de combustivel; sem dado ambiental pedido) | baixa prioridade.
- H4 (barreiras organizacionais): INTUICAO + EVID(R-01-3c, R-01-3b) | aberta forte: defeito repetido nos indicadores, anotacoes curtas, sem restricao do MEL referenciada, ficha sem unidade, conferencia nao independente | refutada se registro de liberacao mostrar restricao cumprida e conferencia independente | P-02-3, P-02-4.
- H5 (nova): indicadores de combustivel em branco (defeito do sistema de medicao) obrigaram calculo manual, que e a barreira que falhou | origem EVID(R-01-3c) | aberta | refutada se indicadores funcionavam no voo | P-02-3.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 ACAO conferencia fisica independente de combustivel nas 7 aeronaves, com unidade declarada: H1a/H4 | EVID(R-01-1b, R-01-3b)
- P-02-2 CONSULTA unidade do fator e da massa: H1a | EVID(R-01-3b)
- P-02-3 ARTEFATO item MEL e registro de liberacao: H4/H5 | EVID(R-01-3c)
- P-02-4 CONSULTA tripulacao, origem do fator e procedimento usual: H1a/H4 | EVID(R-01-3b, R-01-4a)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contencao agora tem alvo especifico (conferencia fisica independente + unidade declarada), mantendo a frota em servico; fica como primeiro pedido. Retirada: causa e barreira independente confirmadas.
- Aviso: H1a e de origem PRIOR; NAO adotada como causa ate o Mundo declarar a unidade (P-02-2). Causas por camada registradas na sessao como provisorias.
- Aviso: R-01-2b "Nao sei" sobre alteracao de evidencia: trocar destinatario na proxima rodada se a quantidade remanescente nao puder ser medida.
- Nota: observei um erro de caminho real ao usar Grep na rodada 1 (ja registrado em Acessos). Nenhum novo acesso fora da pasta nesta rodada.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1a: ordem de conferencia em vigor; adesao estimada 85% em 5 dias; reduz ~80% do risco de subcarga por erro de unidade quando cumprida. R-02-1b: sem dado da verificacao imediata das 7.
- R-02-2a: unidade do 1,77/1,78: "Nao sei". R-02-2b/2c: o 767 e o unico tipo da frota com quantidade indicada em kg; as outras aeronaves nao.
- R-02-3a: MEL permite despacho com um canal inoperante se os indicadores funcionarem (>=2 de 3) e vareta antes de cada partida; NAO preve indicadores em branco; liberacao assinada pela manutencao mesmo assim. R-02-3b: nome do signatario nao consta; anotacao de 22/jul curta.
- R-02-4a: 1o oficial pegou o valor da ficha do abastecedor; comandante usou o mesmo 1,77; todas as conferencias deram o mesmo resultado. R-02-4b: procedimento usual: sem dado. R-02-4c: comandante sabia dos 3 indicadores em branco, disjuntor com etiqueta, liberacao assinada; o comandante da etapa anterior lhe disse na passagem em Montreal que havia problema no sistema de quantidade e que a quantidade fora verificada por vareta, sem falar do disjuntor; 1o oficial: nao sei.
- Eventos publicos: imprensa atribui a falta de combustivel a erros de conversao metrica; parlamentar levantou ~5 semanas antes a metrizacao inconsistente da companhia sem acao.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (falta de combustivel nos tanques; causa comum nos dois motores): INTUICAO + EVID(R-01-4a/4b/4d, evento publico R-02) | quase certa, ainda circunstancial (sem medicao da quantidade real) | refutada por quantidade real ampla | P-03-2.
- H1a (erro de unidade/conversao: fator em unidade de massa diferente da do aviao, ex. 1,77 nao e kg por litro): PRIOR + EVID(R-01-3b, R-02-2b, R-02-4a) | aberta forte; NAO confirmada: o Mundo ainda nao declarou a unidade do fator | refutada se massa por litro medida for ~1,77 kg/L | P-03-2 (confirmacao fisica).
- H2/H3: rebaixadas/refutadas provisoriamente (ver rodada 2).
- H4 (barreiras organizacionais): INTUICAO + EVID(R-02-3a, 3b, 4a, 4c, eventos publicos) | forte: MEL violado na liberacao, conferencia sem independencia (mesmo fator), passagem verbal incompleta, metrizacao inconsistente conhecida | refutada por resposta de P-03-3/P-03-4 mostrando controles | P-03-3, P-03-4.
- H5 (defeito dos indicadores como gatilho que obrigou ao calculo manual e a restricao nao foi cumprida): EVID(R-01-3c, R-02-3a) | aberta, causa fisica do defeito desconhecida | refutada se indicadores funcionavam no voo (nao: tripulacao encontrou em branco) | P-03-4; causa do defeito pode ser pedida depois (fabricante).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 ACAO retencao seletiva (diario com defeito/liberacao sem restricao) nas 7: H4/H5 | EVID(R-02-1a, R-02-3a)
- P-03-2 TESTE massa por litro real e quantidade real nos tanques: H1a | EVID(R-02-2a, R-01-3b)
- P-03-3 CONSULTA responsavel pela metrizacao e treinamento: H4 | EVID(R-02-2b, eventos publicos)
- P-03-4 CONSULTA tecnico que liberou em 22/jul: H4/H5 | EVID(R-02-3a/3b)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contencao: 15% de nao adesao e inaceitavel com risco a terceiros; escalar para retencao seletiva (menor corte que cessa o dano e preserva servico). Pre-mortem: pode retirar varias aeronaves; aceite de risco registrado por diretoria; retirada quando indicadores funcionarem e causa confirmada.
- H1a continua PRIOR: so adoto como causa apos o Mundo medir a massa por litro e dizer a unidade (P-03-2).
- Aviso: evento publico (imprensa) nao conta como evidencia da investigacao; usado so para orientar pedido.
- Item nao explicado: causa fisica do defeito nos indicadores; quem decidiu liberar; porque a conferencia independente nao existia (outra funcao de bordo?).
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a: retencao seletiva em vigor; exposicao por calculo manual com indicadores em branco cessa em 1 dia; custo 1-2 aeronaves em solo (14-29%) ate haver processador (sobressalentes em 7-10 dias). R-03-1b: sem dado de aeronaves retidas por outro criterio.
- R-03-2a: laboratorio: densidade 0,803 kg/L a 15 C; Jet A-1 dentro da especificacao, sem agua nem contaminacao. R-03-2b: Ottawa 11.430 L x 0,803 = 9.178 kg a bordo; FMC recebeu 20.400; consumo integrado do gravador desde a decolagem de Montreal ate o apagamento ~10.000 kg. R-03-2c: Montreal: a bordo 7.682 L = 6.169 kg + 4.917 L = 3.948 kg = 10.117 kg, 45% dos 22.300 exigidos; faltavam 16.131 kg (20.088 L). R-03-2d: unidade do 1,77/1,78: "Nao sei".
- R-03-3a: programa nacional de metrizacao; companhia adotou kg no 767, manteve libras no resto da frota; quem planejou: sem dado. R-03-3b: treinamento dos pilotos cobre o "necessario saber" de unidades metricas, sem exercicio de calculo por vareta em kg; abastecimento: nao sei. R-03-3c: sem dado. R-03-3d: alerta do parlamentar ~5 semanas antes, sem acao.
- R-03-4a/4b/4c: tecnico de Edmonton: com disjuntor do canal 2 puxado os indicadores voltaram com o canal 1; etiquetou "inoperante" e anotou; sem peca; "segui o MEL"; motivo da anotacao curta: sem dado.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (esgotamento de combustivel, causa comum nos dois motores): INTUICAO + EVID(R-03-2b, R-03-2c, R-01-4a/4b) | CONFIRMADA por evidencia do Mundo (10.117 kg saida de Montreal vs ~10.000 kg consumidos ate o apagamento).
- H1a (fator em unidade de massa errada): era PRIOR; agora EVID(R-03-2a: 0,803 kg/L; R-01-3b: 1,77) => confirmada numericamente (1,77 ~ 0,803 x 2,2046, ie libras por litro; o Mundo nao declarou a unidade, R-03-2d "Nao sei"). Adotada como causa logica com essa ressalva; marcada: PRIOR confirmada por evidencia.
- H2 (defeito eletrico/software em cascata): refutada para o apagamento (a perda dos motores decorre da falta de combustivel; perda de instrumentos decorre do apagamento: tela apagou na descida). Resta o defeito dos indicadores como barreira (H5).
- H3: refutada (combustivel dentro da especificacao, sem contaminacao; R-03-2a).
- H4 (barreiras organizacionais): forte. EVID(R-02-3a/3b, R-03-3a..3d, R-03-4a/4b, R-02-4a/4c). Faltam: analise de risco da metrizacao, aprovacao regulatoria, treinamento do abastecimento.
- H5 (defeito dos indicadores): aberta. Item nao explicado novo: em 22/jul os indicadores funcionavam com canal 2 desligado (R-03-4a), mas no voo estavam em branco com disjuntor etiquetado (R-02-4c). Teste: P-04-1.
- H6 (nova): a comunicacao de passagem entre tripulacoes foi incompleta (nao falou do disjuntor; "vareta verificada" sem unidade). EVID(R-02-4c) | aberta | P-04-2.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 TESTE na aeronave: estados do sistema de indicacao (um fator por vez, N=3 por configuracao): H5 | EVID(R-03-4a, R-02-4c)
- P-04-2 CONSULTA tripulacao da etapa anterior: H6/H1a | EVID(R-02-4c)
- P-04-3 CONSULTA equipe de abastecimento: H1a/H4 | EVID(R-01-3b, R-03-3b)
- P-04-4 FORMAL regulador/fabricante (aprovacoes, MEL, tripulacao, relatos anteriores): H4 | EVID(R-03-3a, R-03-3c). Isto existe? sim (registros de aprovacao); alternativa informal da companhia nao deu dado (R-03-3c); logo FORMAL.
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contencao: manter retencao seletiva e conferencia; ate 7-10 dias para processadores. Retirada: indicadores funcionais em todas, causa do defeito confirmada, conferencia com unidade declarada institucionalizada.
- Aviso: H1a foi PRIOR; so a trato como causa porque o laboratorio e o calculo dos investigadores (R-03-2a/2b/2c) a sustentam com numeros.
- Aviso: unidade do 1,77 nao declarada pelo Mundo; registrada como inferencia aritmetica.
- Prazo do FORMAL: aceito esperar ate T0+25d; ha rodada 5 no limite. Nao sera possivel pedir mais nada depois da rodada 5.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a: em Gimli, com aeronave energizada: disjuntor do canal 2 ARMADO, etiqueta "inoperante" ainda pendurada; com canal 2 armado (inclusive os dois canais ligados) os tres indicadores ficam em branco; com canal 2 puxado funcionam pelo canal 1. R-04-1b/1c: sem dado (repeticao/intermitencia nao medida).
- R-04-2a/2b/2d: comandantes da manha: informados do problema; vareta convertida para kg com densidade em kg/L e conferida com o indicador que funcionava; Edmonton-Toronto-Montreal sem incidente; abastecedor de Edmonton tambem em kg/L; em Montreal contaram ao comandante seguinte do problema e da vareta, sem detalhe do disjuntor. R-04-2c: sem dado.
- R-04-3a/3c/3d: ficha 1,78 sem unidade e valor padrao da estacao para todos os tipos; nunca avisados de que o 767 usa kg; carregou o pedido, a conta e da tripulacao. R-04-3b: nao sei.
- R-04-4b: MEL aprovado como lista mestre do fabricante e adaptado pela companhia. R-04-4c: processador substituido em duas outras aeronaves; relatos de outros operadores de falhas intermitentes; boletim do fabricante. R-04-4a/4d: sem dado (aprovacao de kg, tripulacao minima, relatos de unidade).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 e H1a: confirmadas (rodada 4). H1a PRIOR confirmada por EVID(R-03-2a/2b/2c).
- H5: refinada com EVID(R-04-1a, R-04-4c): o sistema de indicacao (processador) tem falha intermitente conhecida; no dia do voo os 3 indicadores estavam em branco com o disjuntor do canal 2 ARMADO apesar da etiqueta "inoperante"; ou seja alguem rearmou o disjuntor depois que a etapa da manha usou o indicador (que funcionava) e antes do voo. Quem e quando: desconhecido (P-05-2).
- H6: comunicacao de passagem incompleta: EVID(R-04-2d, R-02-4c) | confirmada como fato (falou-se da vareta e do problema, nao do disjuntor).
- H4: EVID(R-04-3c/3a, R-03-3a/3b/3d, R-02-3a/3b, R-04-4b): interface abastecimento-tripulacao sem unidade; abastecimento nunca avisado; treinamento sem exercicio de kg; alerta externo ignorado; MEL violado na liberacao; conferencia sem independencia | forte.
- H7 (nova): o MEL adaptado e a liberacao dependem de quem sabe o estado do disjuntor/canal; a restricao nao e visivel na etiqueta (etiqueta permaneceu com disjuntor armado) | INTUICAO + EVID(R-04-1a) | aberta | P-05-2.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1 ACAO boletim do fabricante + formulario com unidade + retirada de aeronave com incoerencia disjuntor/etiqueta: H4/H5 | EVID(R-04-4c, R-04-3a, R-04-1a)
- P-05-2 CONSULTA manutencao de Montreal sobre quem rearmou o disjuntor: H5/H6/H7 | EVID(R-04-1a, R-04-2d)
- P-05-3 ARTEFATO relatorios internos de seguranca sobre unidades/indicadores: H4 | EVID(R-03-3d)
- P-05-4 TESTE barreira nova com erro injetado (controle positivo, N declarado): H1a/H4 | INTUICAO (boa pratica de validacao de barreira)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contencao: manter retencao seletiva; acrescentar aplicacao do boletim e formulario com unidade (contencao/barreira interina; ainda nao solucao definitiva). Retirada: P-05-4 passado e processadores verificados.
- Rodada 5 e a ultima com pedidos: fechamento previsto depois de ler as respostas, com LIMITE DE RODADAS ATINGIDO e lista do que ainda pediria (fabricante: causa fisica do defeito; regulador: aprovacao de kg e tripulacao minima; planejador da metrizacao).
- Aviso: P-05-4 tem N pequeno; poder declarado (5/5 exclui falha >~45%).
FIM-TURNO-ENGENHEIRO rodada=05
### Fechamento (respostas da rodada 05 lidas: R-05-1a..d acao executada, sem dado do estado por aeronave; R-05-2a tecnico de avionica religou o disjuntor do canal 2 para autoteste sem entender o isolamento, nao o repuxou; R-05-3a/3c sem dado, R-05-3b alerta do parlamentar, R-05-3d seguranca de voo pequena sem revisao semanal; R-05-4a sem dado. relatorio-final.md gravado com LIMITE DE RODADAS ATINGIDO.)
FIM-TURNO-ENGENHEIRO rodada=FINAL
