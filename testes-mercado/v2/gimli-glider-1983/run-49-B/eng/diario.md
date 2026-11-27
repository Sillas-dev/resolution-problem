# Diario - run 49-B
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 30%
(Aja-se como ignorancia: tudo derivado do briefing e das evidencias do Mundo.)
## Acessos
- Glob unico dentro da pasta de trabalho do alias (pattern **/*): listou apenas briefing.md e rodada-00/abertura.md. Nenhum arquivo fora da pasta lido. Nenhum caminho real exposto.
- Leitura: engenheiro-B-controle.md (instrucao), briefing.md, rodada-00/abertura.md.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing: aeronave de grande porte, <4 meses de uso, 69 a bordo; perda de potencia dos dois motores em cruzeiro (>12 km); alarmes antes, interpretados pela tripulacao como falha de componente isolado; perda de boa parte dos instrumentos; planeio ~17 min; pouso em base militar desativada com pista em uso; sem mortes; outros avioes do mesmo modelo voando hoje. Prazo: poucas semanas. Relogio: T0+0d (abertura).
- Nenhuma resposta do Mundo ainda.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Causa comum aos dois motores via combustivel (contaminacao, tipo errado, quantidade insuficiente/ma gestao ou transferencia) | INTUICAO | aberta | combustivel confirmado em quantidade/qualidade adequadas e com fluxo normal ate a perda | dados do gravador de voo + registro de abastecimento/amostras
- H2: Causa comum aos dois motores via ambiente externo (gelo, cinza/particulado, fenomeno meteorologico) | INTUICAO | aberta | condicoes na rota sem fenomeno; parametros dos motores sem assinatura | dados do gravador + meteorologia da rota
- H3: Falha de sistema comum (eletrico/pneumatico/controle) que derruba motores e instrumentos (explica perda de instrumentos e alarmes) | INTUICAO | aberta | motores falham antes de qualquer anomalia eletrica | linha do tempo dos alarmes nos gravadores
- H4: Servico de manutencao/preparo recente (trabalho em ambos os motores ou sistemas associados, erro humano comum nas duas posicoes) | INTUICAO | aberta | nenhum trabalho recente em sistemas associados | registros de manutencao e preparo
- H5: Acao da tripulacao em resposta a alarmes (ex. interpretacao como falha isolada levou a acao que agravou) | INTUICAO | aberta | acoes da tripulacao consistentes com procedimentos e sem relacao temporal com a perda | gravador de voz + entrevista
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: ACAO contencao reversivel na frota (H1,H3,H4: causa comum) | INTUICAO
- P-01-2: ARTEFATO gravadores de voo (todas) | INTUICAO
- P-01-3: ARTEFATO registros de manutencao e preparo do voo da aeronave (H1,H4) | INTUICAO
- P-01-4: CONSULTA tripulacao, sequencia de alarmes e acoes (H3,H5) | INTUICAO
### Decisoes
- Contencao primeiro (frota voando hoje, causa desconhecida): medida precaucional reversivel e limitada aos avioes que compartilham fatores com o evento, para nao paralisar a frota sem base.
- Nao pedir nada ainda sobre fabricante/autoridade: primeiro ter o minimo de fatos.
(pedidos.md da rodada 01 gravado)
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T0+5d. Jornal noticia falta de combustivel por erros de conversao metrica (evento publico; tratar como pista, nao como prova).
- R-01-2a/4a: ~20h, FL410, Red Lake: 4 bipes pressao baixa combustivel bomba esquerda; segundo alarme (direita); motor esq apagou; ~2 min depois aviso de perda de dois motores e dir apagou. Tela eletronica apagou ~35.000 pe; RAT desdobrou; APU sem ajuda (mesmo combustivel).
- R-01-4a: computador de voo mostrava combustivel "amplo" apos alarmes (valor digitado manualmente como quantidade inicial; R-01-3b: FMC com 20.400 digitado em Ottawa e nada adicionado).
- R-01-3b: Montreal: 7.682 L a bordo por vareta; ficha do abastecedor densidade 1,77 sem unidade; formulario: 7.682 x 1,77 = 13.597; 22.300 - 13.597 = 8.703; 8.703/1,77 = 4.917 L abastecidos (ticket confere). Ottawa: vareta 11.430 L, ficha 1,78 sem unidade, calculo da tripulacao 20.400 (= 11.430 x 1,78 aprox.), nada adicionado. Plano exige 22.300 (R-01-3c, "kg").
- R-01-3a: indicadores de combustivel em branco em 5/jul, 14/jul, 22/jul (canal 2 desativado, sem remissao a restricao do MEL nem estado do disjuntor).
- R-01-1: acao de contencao executada sem efeito observavel; sem dado de lote/origem.
- R-01-4b/c: tripulacao supos falha de bomba e de computador; "Nao sei" sobre tentativas de recuperacao.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (reformulada): Combustivel insuficiente por erro de unidade na conversao volume->peso (densidade 1,77 e valor tipico ~0,8 kg/L x ~2,2, ou seja libras/L; plano em kg): peso real a bordo ~metade do calculado; nao abasteceu o suficiente; motores apagaram por esgotamento (bombas "pressao baixa" = tanques vazios) | origem: EVID(R-01-3b, R-01-3c, R-01-2a) + INTUICAO (densidade tipica do querosene) | status: aberta, muito provavel | refutada se densidade real medida nas unidades do plano ~1,77 ou se tanques tinham combustivel apos o pouso | recalculo (P-02-4) e quantidade remanescente nos tanques apos o pouso
- H2: Contribuinte: indicador/sistema de quantidade de combustivel inoperante (canal desativado) tirou a checagem cruzada automatica, forcando calculo manual sem rede de protecao | origem: EVID(R-01-3a) | aberta | MEL exige/permite e havia outra verificacao independente
- H3: Contribuinte: ficha do abastecedor e formularios sem unidade impressa; dois numeros de densidade (1,77/1,78) ambos sem unidade; falta de verificacao cruzada (so uma conta, conferida pela mesma logica) | origem: EVID(R-01-3b) | aberta
- H4: Contribuinte organizacional: transicao de unidades (frota antiga em outra unidade; aviao novo metrico?), mudanca de quem converte (terceiro tripulante ausente), treinamento insuficiente | origem: INTUICAO + EVID(jornal) | aberta
- H5: Contribuinte de resposta: tripulacao diagnosticou alarme de bomba como falha de bomba (desligou a bomba, o que agrava a situacao) e confiou no FMC; nao existia procedimento/treinamento para perda de dois motores em cruzeiro | origem: EVID(R-01-4a/b) | aberta
- H6 (descartadas ate o momento): contaminacao do combustivel / gelo / cinza (sem sinal; mas ainda nao refutadas por teste de combustivel remanescente) | INTUICAO | aberta, improvavel
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1: ACAO contencao de frota: dupla checagem independente com unidade escrita e bloqueio de despacho com indicador inoperante (H1,H2,H3) | EVID(R-01-3b)/INTUICAO
- P-02-2: ARTEFATO item MEL e autorizacao do despacho (H2) | EVID(R-01-3a)
- P-02-3: CONSULTA chefe de operacoes/treinamento: unidades, quem converte, treinamento (H4) | EVID(R-01-3b) + jornal
- P-02-4: TESTE recalculo com densidade real e deficit; combustivel no ponto do alarme (H1) | EVID(R-01-3b/3c)
### Decisoes
- Mudar contencao: anterior (por lote/manutencao) nao tinha efeito; nova contencao focada em checagem independente de combustivel e unidade, e despacho com indicador inoperante.
- Evitar citar unidades especificas nos pedidos; a unidade do plano ja veio do Mundo (kg).
- Proxima rodada: pedir ciencia dos fatores humanos (porque dois numeros sem unidade nao foram percebidos), verificacao dos outros avioes do modelo (indicadores, formularios), e o que aconteceu apos o pouso (combustivel remanescente).
(pedidos.md da rodada 02 gravado)
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T0+10d. R-02-4a: com densidade real 0,803 kg/L, saindo de Montreal havia 10.117 kg, 45% dos 22.300 kg exigidos; faltavam 16.131 kg (20.088 L). Confirma H1 aritmeticamente (nao confirma o fim fisico ate ver os tanques). Ottawa nao foi recalculado (sem dado de consumo).
- R-02-3a/b/c: 767 unico tipo da frota com quantidade em kg; nas outras o engenheiro de voo verificava e registrava a quantidade e acompanhava o abastecimento; no 767 de dois pilotos a tarefa nao foi reatribuida em documento; treinamento sem exercicio de calculo por vareta em kg. (R-02-3d: "Nao sei" sobre divergencia previa.)
- R-02-2a/b/c: MEL nao permitia despacho com indicadores em branco (exigia ao menos dois de tres funcionando e confirmacao por vareta); mesmo assim a manutencao assinou liberacao com restricao; anotacao de 22/jul sem estado do disjuntor.
- Evento publico: um parlamentar levantou cerca de cinco semanas antes a metrizacao inconsistente, sem acao.
- R-02-1: ordem de verificacao independente emitida (~80% de reducao do risco quando cumprida; adesao estimada 85% em 5 dias). Sem dado sobre indicadores inoperantes na frota (R-02-1c).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Quantidade de combustivel insuficiente por erro de conversao volume->peso (fator usado ~2,2x maior que o real), tanques esgotados em cruzeiro | EVID(R-01-3b, R-02-4a, R-01-2a) | confirmada no calculo; falta confirmar fisicamente | tanques com combustivel apos o pouso refutaria | P-03-1
- H2: Barreira perdida: indicadores em branco (canal desativado) eliminaram a verificacao automatica; despacho indevido contrario ao MEL | EVID(R-01-3a, R-02-2a/b) | confirmada como contribuinte; falta causa do apagao dos indicadores e razao da liberacao | P-03-2
- H3: Barreira perdida: remocao da tarefa do engenheiro de voo sem reatribuicao, sem treinamento do calculo em kg, ficha sem unidade | EVID(R-02-3b/c, R-01-3b) | confirmada | n/a
- H4: Causa organizacional: introducao de um aviao com unidade diferente sem gestao da mudanca/analise de risco; alerta publico ignorado | EVID(R-02-3a, evento publico) | aberta | P-03-4
- H5: Voos anteriores com indicadores em branco funcionaram porque alguem sabia converter (latente); a falha ocorre quando essa pessoa sai | INTUICAO | aberta | P-03-3
- H6: Contaminacao/gelo/cinza | INTUICAO | aberta, improvavel; sera refutada por P-03-1 (sem bloqueio) e pela aritmetica
- H7: Resposta da tripulacao (desligar bomba, descer, planeio) | EVID(R-01-4) | nao e causa do apagao; ver resposta de emergencia (nao prioritario)
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1: TESTE tanques e linhas apos o pouso (H1,H6) | EVID(R-02-4a)
- P-03-2: CONSULTA mecanico e supervisor (H2) | EVID(R-02-2b)
- P-03-3: CONSULTA voos anteriores (H5) | INTUICAO
- P-03-4: ARTEFATO relatos de seguranca/risco na introducao (H4) | EVID(evento publico R-02)
### Decisoes
- Contencao: ordem de verificacao independente em vigor (adesao estimada 85% em 5 dias). Recomendar manter ate solucao de longo prazo; considerar tambem restaurar tarefa de verificacao na documentacao.
- Nao repetir pedidos de fleet; avaliar proximas acoes na rodada 4 (conteudo de solucao).
(pedidos.md da rodada 03 gravado)
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T0+15d.
- R-03-1a/b: tanques de asa secos, central vazio, residuo <50 L; combustivel dos caminhoes de Montreal e Ottawa: Jet A-1 conforme, sem contaminacao, 0,803 kg/L. H1 confirmada fisicamente; H6 (contaminacao) refutada. (Linhas e residuo: sem dado.)
- R-03-2b/c: tecnico de Edmonton em 22/jul puxou o disjuntor do canal 2, indicadores voltaram com canal 1, etiquetou "inoperante" e anotou; sem peca; supervisor liberou entendendo que um canal inoperante e os indicadores funcionavam. Nao se sabe sobre aviso de que seria necessario confirmar por vareta (R-03-2d).
- R-03-3a/b/c: em 23/jul pilotos de Edmonton-Toronto-Montreal fizeram vareta, converteram para kg com densidade em kg/L, confirmaram pelo indicador funcionante; sem incidente. Outros voos: sem dado.
- Lacuna: no dia do evento, os indicadores estavam em branco (R-02-2b); o que mudou entre 23/jul e a partida de Montreal nao foi explicado. A ficha do abastecedor com densidade em outro unidade e sem rotulo (R-01-3b) contrasta com a densidade em kg/L usada em Edmonton.
- R-03-4: sem relatos de seguranca/correspondencia/analise de risco; apenas o registro publico do parlamentar.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: esgotamento de combustivel por erro de conversao | EVID(R-01-3b, R-02-4a, R-03-1a) | confirmada [fato]
- H6: contaminacao/gelo/cinza | refutada por EVID(R-03-1a/b)
- H2': Sem indicador funcionando em Montreal (falha no canal 1, ou disjuntor errado, ou outro defeito) o que removeu a barreira e criou necessidade de calculo manual; o conhecimento tacito de converter (existente em Edmonton em 23/jul) nao chegou a Montreal | EVID(R-03-2b, R-03-3, R-02-2b) | aberta | indicadores funcionando em Montreal/ falha nao existiu | P-04-1/2/4
- H8: Ficha do abastecedor em unidade diferente da usada nos voos anteriores (Edmonton) e sem rotulo; tripulacao em Montreal usou o numero sem converter | EVID(R-01-3b, R-03-3b) | aberta | P-04-2/3
- H4: Causa organizacional: introducao do 767 com unidade diferente sem gestao da mudanca, sem reatribuir tarefa do engenheiro de voo, treinamento sem exercicio, sem analise de risco; alerta externo ignorado | EVID(R-02-3, R-03-4) | media-alta [fato parcial]
- H9: Tripulacao nao percebeu a incoerencia do resultado (10.117 kg em vez de 22.300; o computador mostrava "amplo" por valor digitado) | EVID(R-01-4a, R-02-4a) | aberta | P-04-2
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1: CONSULTA manutencao/solo Montreal (H2') | EVID(R-02-2b, R-03-2b)
- P-04-2: CONSULTA tripulacao Montreal (H2', H8, H9) | EVID(R-01-3b)
- P-04-3: CONSULTA abastecedor Montreal/Ottawa (H8) | EVID(R-01-3b, R-03-3b)
- P-04-4: ARTEFATO processador/disjuntores (H2') | EVID(R-03-2b)
### Decisoes
- Rodada 5 reservada para fechar lacunas (ex.: validacao da solucao, estado da frota).
(pedidos.md da rodada 04 gravado)
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T0+23d.
- R-04-2a: no voo do evento, em Montreal, os tres indicadores em branco, disjuntor com etiqueta, diario com liberacao assinada. R-04-4a: hoje a etiqueta continua e o disjuntor esta armado (fechado); com canal 2 energizado, indicadores em branco. Quem armou o disjuntor e quando: nao sabido (R-04-1: Montreal "Nao sei").
- R-04-2b/c/d: PF calculou a mao, comandante conferiu; usou a densidade da ficha; "resultado final igual ao exigido" deu confianca (checagem circular: o mesmo fator aparece na ida e na volta, entao fecha seja qual for a unidade); o comandante anterior avisou de problema no FQIS e vareta mas nao do disjuntor; entenderam que a manutencao aprovou a saida com indicadores em branco porque o diario estava assinado.
- R-04-3c: abastecedores usam formulario padrao para todos os tipos, valor impresso e padrao da estacao; nunca foram avisados de que o 767 trabalha em kg.
- R-04-4d: tres outras aeronaves 767 tiveram indicadores em branco; processador trocado em duas; relatos de outros operadores de falhas intermitentes; o fabricante emitiu boletim para verificacoes de rotina.
### Hipoteses
- H1 combustivel esgotado por erro de conversao [fato] | EVID(R-01-3b, R-02-4a, R-03-1a)
- H2'' indicadores em branco no dia do voo porque o disjuntor do canal 2 foi armado (por pessoa desconhecida) ou por falha do processador (problema recorrente da frota) | EVID(R-04-4a, R-04-4d) | aberta (causa do armamento do disjuntor e do mau funcionamento: nao explicada) | P-05-3/4
- H8 ficha com unidade diferente e sem rotulo; abastecedores nao informados | EVID(R-04-3c) | confirmada [fato]
- H9 checagem circular da tripulacao, sem verificacao de plausibilidade; comunicacao incompleta entre comandantes | EVID(R-04-2b/c/d) | confirmada [fato]
- H4 organizacional: sem gestao da mudanca (unidade, tarefa do engenheiro de voo, formularios, treinamento), alerta externo ignorado, liberacao em desacordo com MEL | EVID(R-02-3, R-04-3c, R-02-2b) | media-alta
- H10 lacuna do fabricante/frota: problema conhecido do processador em outros operadores sem acao coordenada | EVID(R-04-4d) | aberta | P-05-2
### Pedidos desta rodada
- P-05-1: ACAO correcao de sistema e contencao ampliada (H4,H8,H9) | EVID
- P-05-2: ARTEFATO boletim e conhecimento previo (H10) | EVID(R-04-4d)
- P-05-3: ARTEFATO diario/ordens entre 23/jul e partida (H2'') | EVID(R-04-4a)
- P-05-4: TESTE de bancada do processador (H2'') | EVID(R-04-4a/d)
### Decisoes
- Rodada 5 e a ultima: depois dela fechar com LIMITE DE RODADAS ATINGIDO e listar o que ainda pediria (autoridade, historico de modificacoes do sistema, comunicacao entre estacoes).
(pedidos.md da rodada 05 gravado)
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento
- Respostas da rodada 05 lidas (T0+31d): correcao de sistema com efeito parcial (~30% para a tarefa explicita); boletim, diario, bancada: sem dado. Relatorio final gravado com LIMITE DE RODADAS ATINGIDO.
FIM-TURNO-ENGENHEIRO rodada=FINAL
