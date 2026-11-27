# Diario - run 70-B
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 60%
(Tenho lembranca difusa de situacoes parecidas com este tipo de componente. Nao vou nomear nada nem adotar mecanismo especifico sem evidencia do Mundo.)
## Acessos
- Lidos dentro da pasta: briefing.md, rodada-00/abertura.md
- Glob dentro da minha pasta (padrao **/*): 1 busca
- Nenhum arquivo fora da pasta. Nenhum arquivo indevido visivel.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing: dispositivo de protecao dos ocupantes; recipiente metalico interno se fragmenta ao disparar; estilhacos; lesoes graves e mortes; 6 casos confirmados nos ultimos meses; veiculos com mais de 10 anos; marcas/modelos diferentes; acoes anteriores sobre o mesmo componente com outras explicacoes, mas estes veiculos ficaram fora do escopo; casos vindos de poucos lugares do pais; fornecedor diz investigar; autoridade abriu apuracao; prazo de poucas semanas.
- Relogio de abertura: T0+0d (unidade dias).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Degradacao do conteudo interno/da vedacao do dispositivo com idade e exposicao ambiental (calor/umidade), levando a pressao anomala no disparo. | origem: INTUICAO (com possivel influencia de lembranca difusa; tratar como PRIOR ate confirmar por evidencia) | aberta | refutaria: casos sem concentracao geografica/climatica, fragmentos sem sinais de degradacao interna | teste mais barato: comparar localizacao/clima/idade dos 6 casos + analise dos fragmentos.
- H2: Defeito de fabricacao/material do recipiente metalico (solda, espessura, trinca, inclusao) em lote/planta/periodo comum entre marcas. | origem: INTUICAO | aberta | refutaria: fratura ductil sem defeito de material; casos de lotes/plantas distintos | teste mais barato: fractografia/metalurgia dos fragmentos + rastreabilidade de lote.
- H3: Fator comum de uso/historia do veiculo (reparo previo, substituicao nao original, colisao anterior, armazenagem) explicando "poucos lugares". | origem: INTUICAO | aberta | refutaria: historico limpo e componente original em todos | teste mais barato: dossie dos casos (historico de manutencao/reparo).
- H4: Fornecedor comum entre marcas/modelos diferentes (mesmo componente, mesmo projeto), com acao anterior limitada a outro escopo por causa diferente. | origem: INTUICAO (briefing: "mesmo componente", "acoes anteriores") | aberta | refutaria: fornecedores/projetos distintos | teste mais barato: dossie + consulta ao fornecedor.
- H5: Subnotificacao: os 6 casos sao a ponta; populacao em risco e maior e e definida por idade+regiao+lote. | origem: INTUICAO | aberta | refutaria: base de reclamacoes/eventos mostra so esses | teste mais barato: levantar eventos similares e ocorrencias nao confirmadas.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: preservacao de evidencias (pecas fragmentadas e veiculos), base de todas as hipoteses | INTUICAO
- P-01-2: dossie dos casos (H1, H3, H4, H5) | INTUICAO
- P-01-3: analise dos fragmentos (H1, H2) | INTUICAO
- P-01-4: consulta ao fornecedor sobre historico de producao (H2, H4) | INTUICAO
### Decisoes
- Contencao ampla (aviso aos proprietarios/frota) fica para a rodada 02, quando souber quem esta em risco (idade, regiao, lote). Registro o risco: cada rodada consome tempo com mortes possiveis; se o dossie indicar populacao delimitada, proponho aviso interino.
- Rodada 5 e limite; pretendo fechar apos pelo menos 3 rodadas.
- pedidos.md da rodada 01 gravado (4 pedidos, FIM-PEDIDOS).
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+10d (a analise de fratura custou 10d).
- R-01-1: retencao de evidencias executada.
- R-01-2a/c/d: cadastro/relatorios nao tem dado (idade exata, historico de reparo, lote por caso). Lacuna de dados relevante.
- R-01-2b: os seis veiculos passaram a vida util na Florida ou em Porto Rico (regiao quente e umida). Cidade/estado exatos: sem dado.
- R-01-3a: rompimento por fratura ductil de sobrecarga, expansao local e fragmentacao; sem fadiga, sem corrosao sob tensao, sem falha de solda na origem. Resultado nao separado por caso. (3b/3c sem dado: conteudo interno/vedacao nao informado.)
- R-01-4a: inflators fabricados em pelo menos tres anos de producao diferentes; planta/linha/lote: fornecedor nao sabe. R-01-4b: fornecedor nao sabe de mudancas de processo.
- R-01-4c: primeira campanha nov/2008 (ruptura de inflador de motorista, 3.940 veiculos de 2001); duas mortes de motoristas nos EUA em 2009; sem morte conhecida de passageiro; abr/2013: seis rupturas de passageiro nos EUA, quatro em Porto Rico, uma na Florida, uma em Maryland (carro que viveu na Florida).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: o recipiente nao e fraco; foi sobrecarregado por pressao interna anormalmente alta no disparo, causada por degradacao do material gerador de gas (absorcao de umidade / ciclos termicos em clima quente e umido) que acelera a queima. | origem: EVID(R-01-3a, R-01-2b) + INTUICAO | aberta (reforcada) | refutaria: inflators de clima quente-umido com pressao e material iguais aos de clima frio-seco | teste mais barato: P-02-2 (comparacao dos dois grupos).
- H2 (defeito de material/solda do recipiente): origem INTUICAO | quase refutada por R-01-3a (sem falha de solda, sem fadiga, fratura ductil), resta possibilidade de recipiente de parede fina/resistencia baixa em algum lote (dado dimensional nao veio) | status: enfraquecida.
- H3 (historico de reparo/uso): origem INTUICAO | aberta, sem dado (R-01-2c/d); o padrao regional favorece H1 sobre H3.
- H4 (fornecedor comum, escopo anterior inadequado): origem EVID(R-01-4c, briefing) | aberta; ligada a H6.
- H5 (subnotificacao / populacao de risco maior: idade x regiao): origem INTUICAO | aberta; sem denominador ainda.
- H6: campanhas anteriores usaram criterio de escopo (ano/lote) que nao captura o fator real (exposicao ambiental/idade), por isso os veiculos ficaram de fora. | origem: EVID(briefing, R-01-4c) + INTUICAO | aberta | refutaria: escopos anteriores ja cobrindo essas regioes/idades | teste mais barato: P-02-4.
- H7: fator de lote/producao (3 anos distintos) e secundario ao fator ambiental; variacao entre lotes pode modular o risco. | origem: EVID(R-01-4a) | aberta | teste: P-02-2 por lote.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1: contencao interina por idade+regiao (todas, risco ativo) | base: EVID(R-01-2b, R-01-3a) + INTUICAO
- P-02-2: comparacao de inflators nao disparados clima quente-umido x frio-seco, material interno e pressao (H1, H7) | EVID(R-01-3a, R-01-2b)
- P-02-3: contagem de disparos/rupturas por idade, regiao, ano de fabricacao + denominador (H5) | INTUICAO
- P-02-4: documentos das campanhas anteriores: causa, escopo e razao de exclusao (H4, H6) | EVID(briefing, R-01-4c)
### Decisoes
- Risco ativo: contencao regional por idade e regiao passa para primeiro pedido; reversivel (aviso e inspecao priorizada), nao e registrada como solucao.
- Nao pedi dados por caso novamente (cadastro nao tem); a lacuna foi anotada.
- Nenhum PRIOR adotado como causa.
- pedidos.md da rodada 02 gravado (4 pedidos, FIM-PEDIDOS).
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+25d (rodada 02 custou 15d, ensaio em tanque).
- R-02-1a/b: aviso executado, sem efeito observavel nos indicadores (sem medida de adesao).
- Evento publico T0+12d: sete montadoras anunciam acoes sobre mais de 3 milhoes de veiculos; fornecedor acredita que umidade excessiva pode estar relacionada. T0+14d: outro caso (peca incorreta, modo de falha diferente) - nao confundir.
- R-02-2a: umidade do propelente 0,08-0,12% (controle); 0,12-0,20% (quente-umido sem anomalia); 0,20-0,35% (com anomalia); maior na Florida/PR que no controle. Pastilhas aumentadas (29,3 mm) menos densas (1,57 vs 1,66 g/cm3) e com maior volume/abertura de poros. Sem separar por grupo.
- R-02-2c: controle (idade media 12,1 anos): 0 anomalias em 420; quente-umido, 11-12 anos: 1,5%. Pico normal ~40 MPa; anomalias 80-100 MPa (nivel de ruptura); subida abrupta no meio da queima; nenhuma ruptura com curva normal.
- R-02-2d: das 24 anomalias, 19 com lote conhecido, prensados 2001-2004; nenhum lote concentra mais de 4. Nao e um lote.
- R-02-3a: seis rupturas, todas Florida/PR. Sem dado de disparos normais nem recortes (R-02-3b).
- R-02-4a/b/c: campanhas anteriores atribuiram causas diferentes por vez (manuseio de propelente, prensa especifica, rejeicao automatica de pastilhas desligada, propelente possivelmente exposto a umidade antes do uso); escopos por ano/lote de fabrica (2001-2003, ampliados seis vezes); montadora adotou a posicao do fornecedor; ampliacoes sucessivas apos novas rupturas fora do escopo.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: sobrepressao por degradacao do propelente (absorcao de umidade ao longo do tempo em clima quente-umido -> pastilhas aumentam, ficam porosas/menos densas -> area de queima maior -> subida abrupta de pressao -> sobrecarga ductil do corpo). | origem: EVID(R-01-3a, R-02-2a, R-02-2c, R-02-2d) | status: fortemente sustentada, correlacional (falta reproducao causal e dose-resposta) | refutaria: reproducao controlada sem efeito de umidade/ciclos; anomalias sem aumento de pastilha | teste mais barato: P-03-2.
- H2 (defeito de material/solda do corpo): refutada em grande parte por R-01-3a (ductil, sem solda/fadiga/CST) e R-02-2c (nenhuma ruptura com curva normal; o corpo suporta ~40 MPa normal).
- H3 (historico de reparo): sem dado, mas pouco provavel dado o padrao ambiental e o grupo de controle com 0/420; baixa prioridade.
- H4/H6: causa-raiz dos escopos anteriores: criterio de escopo por lote/ano de fabricacao e causas locais de fabrica; o fator real (exposicao ambiental x idade) atravessa lotes (2001-2004, nenhum lote >4 de 24). | origem: EVID(R-02-4a/b/c, R-02-2d) | status: sustentada.
- H5: populacao em risco definida por idade x exposicao a calor e umidade, alem de Florida/PR; extensao geografica desconhecida. | origem: INTUICAO + EVID(R-02-2a) | aberta | teste: P-03-3.
- H7 (lote): enfraquecida por R-02-2d; fator de lote secundario no maximo.
- H8: o ingresso de umidade pela vedacao/envelope do inflator ao longo dos anos e o canal; propelente exposto a umidade antes do uso (R-02-4a) e fabricacao nao explicam o padrao regional. | origem: INTUICAO | aberta | nao pedi teste de vedacao nesta rodada (ver decisoes).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1: ampliar contencao a todas as regioes quentes-umidas por idade/exposicao (H5) | EVID(R-02-2a, R-02-2c)
- P-03-2: reproducao controlada e dose-resposta umidade x pressao (H1) | EVID(R-02-2a, R-02-2c)
- P-03-3: ensaios de campo fora de FL/PR (H5) | EVID(R-02-3a)
- P-03-4: reposicao: projeto, capacidade, risco de repetir (solucao) | INTUICAO
### Decisoes
- Nenhuma hipotese PRIOR adotada; a cadeia causal vem de evidencia do Mundo.
- Contencao: ampliar por mecanismo (umidade+idade) sem esperar mais dados, pois ha mortes e o custo de aviso e baixo; pedir adesao/medida na proxima resposta.
- Nao pedi: teste de vedacao/ingresso de umidade (cabe a engenharia do fornecedor), historico de reparo por caso (sem dado), nova contagem de disparos normais (sem dado em R-02-3b).
- pedidos.md da rodada 03 gravado (4 pedidos, FIM-PEDIDOS).
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+28d.
- R-03-1b: fila ordenada por idade; 13 anos ou mais = 54% das anomalias (13/24) em 31% das pecas ensaiadas; ganho ~1,7x vs troca aleatoria. Demais itens da acao: sem efeito observavel nos indicadores (sem metrica de adesao).
- R-03-2a: no ensaio ambiental padrao de validacao (curto) entra ~1/40 da umidade tipica de pecas de campo antigas; sem dado para duracoes maiores. => o ensaio de validacao nao reproduz o envelhecimento real. R-03-2b/c/d: sem dado (reproducao e dose-resposta nao feitas).
- R-03-3a/b: Havai 1/230 (0,4%), Ilhas Virgens 0/80, Arizona+Tennessee+Carolina do Norte 1/300 (0,3%), Golfo (TX, LA, MS, AL, GA) 6/400 (1,5%), 5 no litoral e Houston; controle frio 0/420. Risco se estende alem de FL/PR: Golfo 1,5% comparavel a FL/PR.
- R-03-4a/b/c: reposicao em estoque (motorista e passageiro) usa o MESMO propelente; geracoes novas incluem secante (sem ruptura de campo nem em ensaio de rotina, sem dado de envelhecimento longo); ensaio da reposicao sob umidade/calor: nao sei; vedacao: nao sei; capacidade ~70 mil kits/semana somando todos; prazo para a montadora: nao sei.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (cadeia causal: umidade acumulada ao longo dos anos em clima quente-umido -> pastilhas aumentam e ficam porosas -> area de queima cresce -> subida abrupta de pressao -> sobrecarga ductil): origem EVID(R-01-3a, R-02-2a/c/d, R-03-3a/b) | status: forte (dose-resposta observada em campo: controle 0,08-0,12% e 0/420; quente-umido 0,12-0,20% sem anomalia, 0,20-0,35% com anomalia), reproducao em laboratorio nao feita (R-03-2 sem dado).
- H9: o ensaio de validacao original (curto) nao detecta o risco, porque so entra 1/40 da umidade real; por isso projeto aprovado e escopos por lote/fabrica sempre falharam. | origem: EVID(R-03-2a) | status: sustentada.
- H10: reposicao sem secante pode repetir a falha mais tarde (mesmo propelente e vedacao desconhecida). | origem: EVID(R-03-4a) + INTUICAO | aberta | refutaria: envelhecimento prolongado sem ganho de umidade | teste: P-04-4/P-04-2.
- H5: risco se estende a quente-umido em geral, maior no litoral do Golfo e FL/PR; interior frio ~0. | origem: EVID(R-03-3) | status: sustentada; denominador ausente.
- H8: ingresso por vedacao/involucro: sem dado; pedido P-04-2.
- H2, H3, H7: refutadas/enfraquecidas conforme rodada 03.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1: alocacao de reposicao com secante aos mais expostos (H10) | EVID(R-03-4a/b)
- P-04-2: caminho de ingresso de umidade, vedacao, ganho de umidade por tempo (H8, H10) | EVID(R-03-2a, R-03-4a)
- P-04-3: denominador por regiao/idade para estimar rupturas esperadas (H5) | EVID(R-03-3)
- P-04-4: ensaio formal de envelhecimento prolongado da reposicao (H10, H1) | EVID(R-03-2a, R-03-4b)
### Decisoes
- Rodada 4 e a penultima; se H10 e H8 nao forem esclarecidos, na rodada 05 fecho com limitacoes. Risco alto: reposicao ainda e mesmo propelente.
- Contencao: priorizar secante nos mais expostos e registrar troca interina.
- pedidos.md da rodada 04 gravado (4 pedidos, FIM-PEDIDOS).
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada FINAL
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+38d. R-04-1b: peca nova do mesmo tipo adia o risco ~9 anos; 9 mil pecas/semana por montadora. R-04-2a/b/d: 3 de 50 excedem vazamento por helio (todos passaram na fabrica); entradas de umidade: O-ring (maior), iniciador, fita dos bocais; teste de helio mede permeacao, nao difusao. R-04-3a: ~2,0 milhoes de veiculos nos EUA, ~190 mil FL/HI/PR/VI, ~260 mil Golfo. R-04-4a/b: ensaio prolongado da reposicao sem dado.
### Hipoteses (status final)
- H1/CR1 confirmada por evidencia de campo e de mecanismo (origem EVID); H8 confirmada (vedacao, EVID R-04-2); H9 sustentada; H10 aberta (sem dado de envelhecimento longo); H2, H3 (refutada/improvavel), H7 refutada.
### Pedidos desta rodada
- Nenhum. Fechamento apos 4 rodadas: relatorio-final.md gravado; incertezas listadas na secao 5.
### Decisoes
- Nao fiz rodada 05: o formal de longo prazo voltou sem dado e o que resta nao mudaria a causa raiz, so a confianca em CR1 e na duracao da reposicao.
- Nenhuma hipotese PRIOR adotada sem evidencia. Nenhum acesso fora da pasta; nenhuma violacao de isolamento.
FIM-TURNO-ENGENHEIRO rodada=FINAL
