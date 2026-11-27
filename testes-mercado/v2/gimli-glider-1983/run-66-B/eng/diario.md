# Diario - run 66-B
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 75%
(Reconheco o perfil geral do evento; a partir daqui derivo tudo de evidencia recebida. Qualquer hipotese que venha dessa lembranca fica marcada PRIOR e nao sera adotada sem confirmacao do Mundo.)
## Acessos
- nenhum arquivo lido fora da pasta; leitura de briefing.md e rodada-00/abertura.md; 1 Glob dentro da pasta propria (ver pasta de trabalho).
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Abertura (relogio T0+0d, unidade dias, 5 rodadas, 4 pedidos/rodada). Sem respostas do Mundo ainda.
- Do briefing (nao-Mundo): aeronave grande, <4 meses de uso, 69 a bordo, perda de potencia dos dois motores em cruzeiro >12 km; alarmes antes, lidos pela tripulacao como falha de componente isolado; perda de boa parte dos instrumentos; planeio ~17 min; pouso em pista desativada em uso por competicao; sem mortes; frota do mesmo modelo voando hoje.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Falta de energia propulsiva por esgotamento/insuficiencia do suprimento para os motores (quantidade carregada menor do que a necessaria; erro em calculo/medicao/conversao no preparo do voo). | origem: INTUICAO (dois motores falhando juntos em cruzeiro aponta para causa comum a montante); o mecanismo especifico de erro de conversao e PRIOR e NAO sera adotado sem EVID | aberta | refutada se os registros de preparo mostrarem quantidade a bordo suficiente e os gravadores mostrarem consumo normal | cruzar, nos registros do preparo, o que foi calculado como necessario x o que foi efetivamente carregado, e os gravadores de voo.
- H2: Contaminacao/degradacao do suprimento para os motores (qualidade) ou condicao externa (ambiente atmosferico) que afeta os dois motores. | origem: INTUICAO | aberta | refutada se os gravadores mostrarem parametros dos motores normais ate o apagamento abrupto, sem sinal de condicao externa | gravadores de voo + historico de abastecimento.
- H3: Falha de sistema comum (software/controle de motores, ou geracao eletrica comum) que provoca perda dupla e de instrumentos. | origem: INTUICAO (perda dupla + perda de instrumentos sugere barramento/energia comum) | aberta | refutada se o desligamento for precedido de alarmes que sigam logica de falta de suprimento e nao de falha eletrica primaria | sequencia de alarmes nos gravadores.
- H4: Erro humano/processual na manutencao recente (aeronave nova, mas com intervencoes) | origem: INTUICAO | aberta | refutada se registros de manutencao nao mostrarem item aberto/adiado relacionado | registros de manutencao (rodada seguinte).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1: contencao para frota do mesmo modelo, reversivel | base: INTUICAO (risco ativo; causa desconhecida; dupla verificacao independente do preparo e barata)
- P-01-2: gravadores de voo (dados e vozes) | H1,H2,H3 | base: INTUICAO
- P-01-3: registros do preparo do voo (calculos, quantidades carregadas, quem fez e conferiu) | H1,H2 | base: INTUICAO
- P-01-4: entrevista do comandante: sequencia cronologica de indicacoes/alarmes/decisoes | H1,H3 | base: INTUICAO
### Decisoes
- Contencao primeiro (frota em operacao). Maintenance records ficam para rodada 2 conforme o que sair. Nao uso termos tecnicos fora do briefing nos pedidos.
- Pedidos gravados em rodada-01/pedidos.md.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
(Acessos nesta rodada: li apenas rodada-01/respostas.md na pasta propria; nenhuma busca; nada fora da pasta.)
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio do Mundo: T0+10d (a rodada 01 custou 10d por causa de um componente sem dado, P-01-3 4o componente: licao, evitar pedir registros que podem nao existir).
- R-01-1: contencao (dupla conferencia independente do preparo) executada; sem efeito observavel nos indicadores disponiveis.
- R-01-2a: perto das 20h, nivel 410: quatro bipes de pressao baixa de combustivel na bomba esquerda; tripulacao desligou a bomba supondo falha de bomba; computador de voo mostrava combustivel em quantidade ampla; segundo alarme (lado direito); motor esquerdo apagou; ~2 min depois aviso sonoro de perda dos dois motores e o direito apagou. Sem serie cronologica de parametros.
- R-01-2b: na conferencia em Montreal o resultado coincide com o plano; o comandante perguntou se a bomba poderia ser a causa; o aviso de dupla perda foi "um som que ninguem ouviu antes".
- R-01-3a: calculo manuscrito: 7.682 x 1,77 = 13.597; 22.300 - 13.597 = 8.703; 8.703 / 1,77 = 4.917 L a abastecer.
- R-01-3b: Montreal forneceu 4.917 L. Em Ottawa: vareta = 11.430 L nos tanques; ficha do abastecedor com 1,78, sem unidade impressa; tripulacao calculou 20.400 e digitou 20.400 no FMC como quantidade inicial; nada foi abastecido em Ottawa.
- R-01-3c: Montreal: vareta 62 e 64 cm = 3.758 + 3.924 L = 7.682 L a bordo; ficha do abastecedor traz "densidade / peso especifico" = 1,77, sem unidade; soma 13.597 + 8.703 = 22.300 = valor do plano.
- R-01-4a: calculo feito a mao pelo primeiro oficial, conferido pelo comandante com regua de calculo; refeito 3 vezes pela tripulacao e pelo engenheiro de manutencao de solo; todos usaram 1,77 e chegaram ao mesmo resultado.
- R-01-4b: alarmes iniciais indicavam bomba esquerda; suspeita de falha de bomba e de computador; bomba desligada; computador mostrava quantidade ampla.
- R-01-4c: comandante decidiu abastecer em Montreal o trajeto inteiro ate o destino, sem reabastecer em Ottawa; aceitou o aviao por haver manutencao assinada e verificacao com vareta ("a verificacao dupla era suficiente"). Primeiro oficial, com o controle, calculou que a cidade intermediaria nao seria alcancada e propos a antiga base.
- R-01-4d: na cabine, tres indicadores em branco e um disjuntor com etiqueta; diario tecnico com liberacao da manutencao assinada.
- Eventos publicos: T0+5d imprensa diz que o jato ficou sem combustivel apos erros de conversao metrica; T0+6d: um parlamentar levantou, ~5 semanas antes do pouso, a metrizacao inconsistente da companhia, sem acao.
### Hipoteses
- H1: Os motores apagaram por falta de combustivel; a quantidade carregada foi bem menor que a requerida porque o fator 1,77 e 1,78 foi usado como se fosse a relacao massa/volume na unidade do plano, quando 1,77 nao e plausivel como kg/L para combustivel de aviacao (~0,8); 1,77 e plausivelmente lb/L; logo o "a abastecer" foi subestimado por um fator ~2,2. Conferencias repetidas pelo mesmo metodo e mesmo fator nao detectam. | origem: EVID(R-01-2a,R-01-3a,R-01-3b,R-01-3c,R-01-4a,R-01-4b) para a sequencia; a plausibilidade fisica do fator e INTUICAO; o rotulo "erro de conversao" confere com o evento publico mas nao o uso como prova | status: fortemente apoiada, falta confirmar a unidade esperada pelo plano e pelo FMC | refutada se a unidade do plano e do FMC for a mesma em que 1,77 estaria correto, ou se registros mostrarem combustivel adicional nao contabilizado | pedir as unidades usadas pelo plano, pelo FMC e pela tabela de referencia do abastecedor (P-02-1).
- H2 (contaminacao/condicao externa): enfraquecida (alarme de pressao baixa de combustivel + apagamento sequencial coerente com esgotamento). | origem: INTUICAO | status: quase refutada | refutaria-se por analise do combustivel residual/qualidade (nao necessaria agora).
- H3 (falha eletrica/software comum): enfraquecida; a perda de instrumentos pode ser consequencia da perda dos geradores com a perda dos motores. | origem: INTUICAO | status: aberta/baixa.
- H5: A medicao automatica de quantidade de combustivel estava inoperante (tres indicadores em branco, disjuntor etiquetado), o que eliminou a unica verificacao independente e obrigou a dependencia de calculo manual por vareta e digitacao no FMC; o FMC apenas desconta consumo da quantidade digitada, por isso mostrava "quantidade ampla" mesmo sem combustivel. | origem: EVID(R-01-4d, R-01-3b, R-01-2a) para os fatos; mecanismo de funcionamento do FMC e INTUICAO | status: aberta | refutada se a manutencao mostrar que o defeito era outro/irrelevante ou que havia outra forma independente de verificar | pedir o registro do defeito e da liberacao (P-02-2).
- H6 (organizacional): a companhia operava a transicao para unidades metricas com desenho inconsistente (documentos sem unidade impressa, aviao novo em unidade diferente da frota antiga, sem treinamento/procedimento para conversao e sem verificacao de razoabilidade); alertas previos (parlamentar) nao produziram acao. | origem: EVID(R-01-3b,R-01-3c, eventos publicos T0+6d) | status: aberta | refutada se a companhia mostrar procedimento e treinamento adequados, com unidades impressas | consultar quem define padroes/treinamento (P-02-3).
- H7: Os outros avioes do mesmo modelo e outros voos da companhia estao expostos ao mesmo erro (mesmos formularios/fichas/tabelas, mesma convivencia de unidades) e possivelmente com o mesmo defeito de indicadores diferido. | origem: INTUICAO + EVID(R-01-3c,R-01-3b) | status: aberta | refutada se os outros avioes usarem sistemas e documentos consistentes | verificar status dos outros avioes (P-02-4).
- H8: Falha de resposta de emergencia: alarmes de bomba interpretados como falha de bomba (diagnostico errado por viés de ancoragem por indicador "ampla quantidade"), sem consideracao de esgotamento; sem procedimento/treinamento para dupla perda. | origem: EVID(R-01-2a,R-01-2b,R-01-4b) | status: aberta (fator contribuinte, nao causa) | depois.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-02-1: unidades do plano de voo, do FMC e da tabela de referencia do abastecedor | H1 | base: EVID(R-01-3a,3b,3c)
- P-02-2: registro do defeito dos indicadores de quantidade, quem diferiu/liberou e sob que condicoes | H5 | base: EVID(R-01-4d)
- P-02-3: a funcao da companhia que define padroes de unidades/procedimentos e treinamento para esse modelo | H6 | base: EVID(eventos T0+6d, R-01-3b)
- P-02-4: status dos outros avioes do mesmo modelo (indicadores e documentos) | H7 | base: INTUICAO + EVID
### Decisoes
- Cada pedido com um unico alvo e sobre coisas que muito provavelmente existem, para nao repetir o custo de 10d.
- Contencao em vigor (dupla conferencia). Reforco depois, conforme P-02-1/4: obrigar unidade impressa e verificacao de razoabilidade.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
(Acessos nesta rodada: li apenas rodada-02/respostas.md na pasta propria; nenhuma busca; nada fora da pasta.)
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio do Mundo: T0+13d. Rodada 02 custou 3d.
- (Rodada 01, ver acima) R-01-1 a R-01-4d continuam validos.
- R-02-1a: o plano exige 22.300 kg ao sair de Montreal, inclusive reservas legais. (Confirma: o plano e em quilogramas.)
- R-02-1b: sem dado sobre manual/registro do FMC (unidade do FMC nao confirmada diretamente; ver R-02-4b).
- R-02-1c: fichas de Montreal (1,77) e Ottawa (1,78) sem unidade impressa; a unidade/relacao na tabela de referencia do abastecedor: sem dado. R-02-1d: ninguem sabe qual o fator correto.
- R-02-2a: diario tecnico: 5/jul/1983 Edmonton indicadores em branco, processador substituido com referencia a item do MEL; 14/jul San Francisco, em branco de novo, anotacao curta sem acao descrita; 22/jul Edmonton, em branco de novo, anotacao diz que o canal 2 foi desativado, sem descrever o estado do disjuntor nem remeter a restricao de despacho do MEL.
- R-02-2b: o diario foi assinado pela manutencao como liberacao com restricao; pela regra do MEL, aeronave com indicadores em branco nao podia ser despachada.
- R-02-2c: o item do MEL permite despacho com um canal do processador inoperante desde que os indicadores funcionem (pelo menos 2 de 3) e a quantidade seja confirmada por vareta antes de cada partida; nao prevê despacho com indicadores em branco.
- R-02-3a: o 767 e o unico tipo da frota com a quantidade de combustivel indicada em quilogramas; o pais esta em conversao metrica desde os anos 1970; a companhia adotou kg no 767 e manteve libras no resto da frota.
- R-02-3b/3c: ninguem sabe (treinamento/procedimento de calculo, conferencia de razoabilidade): pedi a uma funcao mal definida. R-02-3d: alerta parlamentar ~5 semanas antes, sem acao consequente.
- R-02-4a: sem dado dos diarios dos outros avioes. R-02-4b: o 767 indica combustivel em kg; unidade das fichas dos outros avioes: sem dado.
### Hipoteses
- H1 (esgotamento por fator de densidade em unidade errada): CONFIRMADA EM GRANDE PARTE. Plano em kg (R-02-1a), aviao/FMC em kg (R-02-4b), ficha do abastecedor sem unidade (R-02-1c), fator 1,77 usado como se fosse kg/L (R-01-3a). Para combustivel de aviacao 1,77 e fisicamente impossivel como kg/L (~0,8 kg/L, INTUICAO) e coerente com lb/L; a quantidade real a bordo na partida de Montreal ficou em ~12.600 L x ~0,8 = ~10 t contra 22,3 t exigidas (aritmetica minha sobre EVID R-01-3a/3c; falta a confirmacao por medicao de densidade). A ficha de Ottawa repetiu o erro (20.400 digitados contra ~9,1 t reais: 11.430 L x ~0,8). Origem: EVID + INTUICAO. Falta: confirmar a densidade real por medicao (P-03-2).
- H2: refutada na pratica (nenhum indicio de contaminacao/condicao externa; alarmes de pressao baixa na bomba e apagamentos sequenciais coerentes com falta de combustivel nos tanques). Origem: INTUICAO + EVID(R-01-2a).
- H3: perda dos instrumentos explicada como consequencia de perda dos motores (geracao) — nao e causa; baixa. Origem: INTUICAO.
- H5 (indicadores de quantidade fora de servico, despachados contra o MEL): CONFIRMADA em fatos: defeito recorrente em 5/jul, 14/jul, 22/jul (3 vezes em 17 dias, sem acao corretiva efetiva descrita), canal 2 desativado, disjuntor etiquetado, liberacao assinada embora o MEL proibisse despacho com indicadores em branco (R-02-2a,b,c; R-01-4d). Efeito: sem a unica verificacao independente de quantidade; o FMC mostrava "quantidade ampla" porque so desconta consumo da quantidade digitada (mecanismo: INTUICAO; consistente com R-01-2a, R-01-4b). Origem: EVID.
- H6 (organizacional): confirmada em parte: frota mista (kg no 767, lb no resto), documentos sem unidade, alerta publico ignorado (R-02-3a,d); treinamento/procedimento/conferencia de razoabilidade: desconhecido (R-02-3b,c). Origem: EVID.
- H7 (frota exposta): aberta; sem dado dos outros avioes (R-02-4a,b). A exposicao estrutural (fichas sem unidade, frota mista) persiste. Origem: EVID(R-02-3a, R-02-1c) + INTUICAO.
- H8 (resposta a emergencia): fator contribuinte; o diagnostico de falha de bomba foi apoiado pelo indicador de "quantidade ampla" enganoso; fora do foco da causa. Origem: EVID(R-01-4b).
- H9: Nao ha barreira cognitiva contra "numeros plausiveis": refizeram o calculo 3 vezes com o mesmo fator (R-01-4a), logo a conferencia independente do metodo nao e conferencia da premissa. Origem: EVID(R-01-4a).
- H10: Como foi calculado o abastecimento nos voos anteriores desde 22/jul (se o mesmo erro ocorreu e foi mascarado por trechos curtos/ reabastecimento em pontos com mais folga). Origem: INTUICAO | aberta | refuta: fichas anteriores mostrando fator correto | P-03-4.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-03-1: reforco de contencao na frota (unidade impressa, razoabilidade, MEL, indicadores) | H7, H5, H9 | base: EVID(R-02-1c,R-02-2c,R-02-4b)
- P-03-2: medicao da densidade real e reconstituicao da massa de combustivel na partida | H1 | base: EVID + INTUICAO
- P-03-3: consulta ao tecnico/engenheiro que etiquetou o disjuntor e assinou a liberacao | H5 | base: EVID(R-02-2a,b)
- P-03-4: fichas e formularios de abastecimento dos voos anteriores desde a data do defeito | H10, H1 | base: EVID(R-02-2a)
### Decisoes
- Um alvo por pedido; destinatarios mais precisos que na rodada 02 (aprendizado das respostas "Nao sei").
- Treinamento/gestao ficam para a rodada 04 com destinatarios nomeados por funcao (primeiro oficial, chefe de operacoes de voo / treinamento, orgao regulador de manutencao).
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
(Acessos nesta rodada: li apenas rodada-03/respostas.md e fiz um Grep de cabecalhos em diario.md, ambos na pasta propria; nada fora da pasta.)
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio do Mundo: T0+23d (rodada 03 custou 10d; R-03-4 pedido de registros de voos anteriores voltou vazio, 10d).
- R-03-1a/b: contencao reforcada executada; ordem em vigor desde T0+14d: nenhum 767 com indicadores de combustivel em branco e despachado. R-03-1c: sem dado sobre o estado por aviao. R-03-1d: tres outros 767 alem do acidentado registraram indicadores em branco ao menos uma vez desde a entrega.
- R-03-2a: Jet A-1 dentro da especificacao, sem agua/contaminacao; densidade 0,803 kg/L a 15 C (refuta contaminacao).
- R-03-2b: Montreal: 7.682 L = 6.169 kg a bordo + 4.917 L = 3.948 kg carregados = 10.117 kg ao sair, 45% dos 22.300 kg exigidos; faltavam 16.131 kg (20.088 L).
- R-03-2c: Ottawa: 11.430 L x 0,803 = 9.178 kg a bordo; FMC recebeu 20.400. Consumo integrado do gravador de dados de Montreal ate o apagamento: ~10.000 kg (coincide com os 10.117 kg carregados: combustivel acabou).
- R-03-2d: fichas 1,77 e 1,78 sem unidade; densidade medida 0,803 kg/L. (Calculo meu: 0,803 x 2,2046 = 1,770 lb/L: o fator usado e exatamente a densidade em libras/litro. Origem: INTUICAO/aritmetica sobre EVID.)
- R-03-3a-d: tecnico de Edmonton (22/jul): "sem peca, segui o MEL, anotei no diario"; nao sabe sobre outra comunicacao a tripulacao/despacho; nao estava em Montreal; nada sobre a partida.
- R-03-4: sem dado sobre voos anteriores.
### Hipoteses
- H1: CONFIRMADA [fato] por evidencia independente: densidade real 0,803 kg/L (R-03-2a), massa carregada 10.117 kg vs 22.300 exigidos (R-03-2b), consumo integrado ~10.000 kg ate o apagamento (R-03-2c). Mecanismo de erro: fator em lb/L aplicado em calculo cujo resultado devia ser kg (aritmetica minha, consistente). Refutacao: nenhuma pendente.
- H2: refutada (R-03-2a).
- H3: refutada/irrelevante como causa (R-03-2c: o combustivel acabou).
- H5: confirmada em fatos (R-02-2, R-03-3). Nova duvida: quem em Montreal avaliou o despacho com os indicadores em branco; a manutencao de Edmonton so seguiu o MEL na sua parte; a falha de comunicacao/ controle do despacho e o elo aberto. Origem: EVID.
- H6: aberta; o que falta: treinamento/ procedimento do calculo para o novo tipo; habito do piloto de usar lb/L nos outros tipos (induz o uso de 1,77). Origem: EVID(R-02-3a) + INTUICAO.
- H7: parcialmente confirmada: tres outros 767 ja tiveram indicadores em branco (R-03-1d) e a ordem de nao despachar esta em vigor desde T0+14d; permanece o risco estrutural das fichas sem unidade.
- H10: sem dado (R-03-4); nao reperguntar.
- H11 (nova): a conferencia dupla feita por varias pessoas (R-01-4a) falhou porque todos partilhavam a mesma premissa de densidade; uma verificacao de razoabilidade (massa/volume) ou o uso de unidades escritas teria detectado. Origem: EVID(R-01-4a, R-03-2b) + INTUICAO.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-04-1: engenheiro de manutencao de solo de Montreal: despacho com indicadores em branco | H5 | base: EVID(R-01-4a, R-01-4d, R-02-2b)
- P-04-2: primeiro oficial: densidade e unidade habituais nos outros tipos, treinamento no novo | H6, H11 | base: EVID(R-02-3a, R-01-4a)
- P-04-3: responsavel por operacoes de voo / padroes e treinamento: procedimento e treinamento do calculo; resposta ao alerta publico | H6 | base: EVID(R-02-3a,d)
- P-04-4: controle de manutencao/despacho: quem garante a conformidade do despacho com o MEL e o que se sabia na data da partida | H5 | base: EVID(R-02-2b, R-03-3)
### Decisoes
- Depois desta rodada pretendo fechar (rodada 5 reservada para eventual lacuna); os dados ja suportam causa proxima confirmada; falta so a camada organizacional.
FIM-TURNO-ENGENHEIRO rodada=04
## Fechamento
Respostas da rodada 04 lidas (R-04-1 a R-04-4): confirmam elo de despacho sem controle (R-04-4c) e premissa de densidade nao questionada (R-04-1d, R-04-2b). Restam "nao sei" sobre comunicacao e procedimento escrito, que nao mudariam a conclusao. relatorio-final.md gravado. Acessos: apenas arquivos da pasta propria.
FIM-TURNO-ENGENHEIRO rodada=FINAL
