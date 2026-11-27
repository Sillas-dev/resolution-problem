# Diario - run 71-B
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Declaro apenas que o quadro do briefing evoca uma familia de casos reais conhecida. Nao a nomeio. Qualquer mecanismo ou numero que me ocorra por essa lembranca sera marcado PRIOR e nao sera adotado sem confirmacao por evidencia do Mundo.)
## Acessos
- Nenhum arquivo lido fora da pasta de trabalho.
- Glob com padrao `**/*` feito dentro da pasta de trabalho (unica busca). A saida mostrou apenas caminhos relativos a partir de `testes-mercado`, sem nome de cenario alem do alias; nada usado.
- Arquivos lidos na pasta: briefing.md, rodada-00\abertura.md, e as respostas das rodadas 01 a 05.
- Fechamento: um Grep de autochecagem de vocabulario sensivel, restrito a minha pasta, foi feito. CAMINHO-REAL-EXPOSTO: Grep (a saida mostrou o caminho real da pasta; nao usei nem copiei nada dele). O termo comum "criterios" (de abrangencia/escopo) aparece em rodada-01/pedidos.md e neste diario como palavra corriqueira, sem referencia a arquivo ou pasta.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Nenhuma resposta do Mundo ainda. Do briefing (B) e abertura:
- B1: dispositivo de protecao dos ocupantes, ao disparar, tem o recipiente metalico interno fragmentado; estilhacos ferem/matam ocupantes proximos.
- B2: 6 casos confirmados nos ultimos meses; veiculos com mais de 10 anos; marcas e modelos diferentes (logo o componente e provavelmente comum, vindo de fornecedor/familia de producao compartilhada).
- B3: acoes anteriores sobre o mesmo componente, com outras explicacoes; esses veiculos ficaram fora do escopo tratado.
- B4: casos vindos de poucos lugares do pais (agrupamento geografico: clima/ambiente? ou local de montagem/reparo/distribuicao?).
- B5: fornecedor investiga; autoridade abriu apuracao; poucas semanas para decidir; pressao.
- Relogio: T0+0d. Risco ativo: sim (mortes/lesoes graves; a frota exposta segue em uso).
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: Degradacao do material/carga propelente ou do recipiente por envelhecimento + exposicao ambiental (calor/umidade sustentados) explica o agrupamento regional e a idade >10 anos. | origem: INTUICAO (agrupamento geografico + idade) | aberta | refutaria: casos tambem em regioes de clima ameno e distribuidos sem relacao com ambiente; ou ausencia de correlacao com tempo de exposicao | teste: tabular clima/regiao/idade/local de uso dos 6 casos e comparar com a distribuicao da frota.
- H2: Defeito de fabricacao (lote/periodo/planta/processo do fornecedor) comum aos 6, independente de ambiente. | origem: INTUICAO (componente comum a marcas diferentes) | aberta | refutaria: casos de datas/plantas/lotes sem sobreposicao | teste: cruzar data e planta de fabricacao do componente dos 6 casos.
- H3: Condicao introduzida em reparo/substituicao (pecas nao originais, manuseio, armazenamento) concentrada em poucos locais. | origem: INTUICAO (poucos lugares) | aberta | refutaria: todos os 6 com componente original de fabrica e sem historico de reparo | teste: historico de manutencao/colisao e rastreio de cada componente.
- H4: Escopo das acoes anteriores foi mal definido (causa anterior era incompleta), por isso estes veiculos ficaram de fora; a causa real e mais ampla que a explicada. | origem: INTUICAO (B3) | aberta | refutaria: criterio das acoes anteriores cobrir plenamente a causa e estes veiculos serem de fato distintos | teste: obter as explicacoes e criterios de escopo anteriores e confronta-los com os 6 casos.
- H5 (PRIOR, NAO ADOTAVEL como causa ate confirmacao): lembranca de mecanismo especifico da familia de casos reais que o quadro evoca. Nao a detalho; sera tratada apenas como pergunta a ser confirmada ou refutada por dados que o Mundo fornecer (ex.: se os dados de lote/ambiente/processo apontarem naquela direcao, pedirei a medicao que a confirme, formulada de modo generico).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: preservar evidencia (pecas fragmentadas recuperadas e unidades nao disparadas), cadeia de custodia | todas | INTUICAO
- P-01-2: dossie dos 6 casos (idade, local, ambiente, data/planta/lote, historico de reparo) | H1, H2, H3 | INTUICAO
- P-01-3: acoes anteriores sobre o componente (explicacao, criterio de escopo, resultados) | H4 | INTUICAO
- P-01-4: achados ate agora do fornecedor sobre os componentes fragmentados | H1, H2 | INTUICAO
### Decisoes
- Contencao especifica (aviso aos proprietarios, restricao de uso, reposicao) depende de saber qual e a populacao em risco; sem dados de agrupamento nao a defino ainda. Primeiro garanto evidencia (P-01-1) e levanto os dados que delimitam a populacao. Reavaliar na rodada 02 com o relogio informado.
- Pedidos em linguagem generica, sem termos tecnicos fora do briefing.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
Relogio informado: T0+1d.
- R-01-1: ordem de guarda de evidencia executada; sem efeito observavel nos indicadores (neutra, nao agravou).
- R-01-2a/2c/2d: registro consolidado nao tem idade/marca/modelo, fabricacao/origem/reparo, nem convocacao anterior por caso. (Lacuna de dados relevante: nao sei por caso se componente era original.)
- R-01-2b: os seis veiculos passaram a vida util na Florida ou Porto Rico. Sem dado de clima de uso/armazenamento.
- R-01-3a: acoes anteriores atribuiram causa a: manuseio de propelente numa fabrica (2008); uma prensa especifica em periodo definido (2009-2011); duas falhas de producao (rejeicao automatica de pastilhas mal prensadas desligada/falha ate 2002; propelente de outra planta possivelmente exposto a umidade antes do uso) (2013).
- R-01-3b: escopos anteriores: 3.940 veiculos de 2001 (janela de 6 semanas em 2000), ampliado a >1 milhao (2011); 2013: inflatores de passageiro 2001-2002. Todas as populacoes tratadas = janelas de fabricacao em torno de 2000-2002.
- R-01-3c/3d: sem dado de taxa de atendimento nem de falhas posteriores em tratados.
- R-01-4a: fornecedor "nao sabe" sobre exames das pecas.
- R-01-4b: os inflatores dos seis casos foram fabricados em pelo menos tres anos de producao diferentes; sem dados de processo/lotes.
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: Ambiente de uso sustentado quente/umido (Florida/Porto Rico) acelera degradacao do inflador (provavel via propelente: umidade/ciclagem termica alterando a combustao e elevando pressao ate romper o recipiente) e e o fator comum dos seis casos. | origem: EVID(R-01-2b) para a correlacao ambiente; o mecanismo especifico e INTUICAO com componente PRIOR (nao adotado como causa) | status: aberta, fortemente sugerida | refutaria: unidades envelhecidas em regiao quente/umida com taxa de falha/propelente igual a unidades de regiao amena; ou casos achados fora dessas regioes em taxa comparavel | teste mais barato: comparar unidades retiradas de veiculos antigos de regiao quente/umida vs regiao amena (disparo controlado e condicao do propelente).
- H2 (lote/periodo unico): defeito de um unico lote ou janela de fabricacao | origem: INTUICAO | status: REFUTADA como causa unica por EVID(R-01-4b) (>=3 anos de producao). Resta H2b: fragilidade de projeto/processo comum a todos os anos de producao, que so se manifesta com exposicao ambiental longa | origem: INTUICAO | aberta | refutaria: falhas so em um subconjunto de lotes dentro de cada ano | teste: rastreio de lote/planta de cada caso (hoje sem dado) e dados de vigilancia de envelhecimento.
- H3: condicao introduzida em reparo/substituicao | origem: INTUICAO | aberta (sem dado; R-01-2c) | refutaria: pecas originais de fabrica nos seis | teste: historico de cada veiculo (pendente).
- H4: escopo das acoes anteriores estava ancorado em janelas de fabricacao e causas de producao (2000-2002) e por isso nao cobre o risco real que depende do ambiente; a causa de agora e mais ampla | origem: EVID(R-01-3a, R-01-3b, R-01-4b) | aberta, apoiada | refutaria: cobertura plena, mesma causa de producao nos veiculos novos | teste: dados de rastreio dos seis (lacuna).
- H6: recipiente/montagem permite ingresso de umidade (vedacao nao estanque), explicando a sensibilidade ao ambiente | origem: INTUICAO | aberta | refutaria: unidades de regiao umida com propelente seco e integro | teste: abrir unidades e medir umidade/condicao do propelente.
- H7: o agrupamento Florida/Porto Rico e viés de notificacao ou de frota (muitos veiculos la), nao risco maior por ambiente | origem: INTUICAO | aberta | refutaria: taxa por veiculo exposto maior la que em outras regioes | teste: denominador de frota por regiao + resultados de disparo comparativos.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1: ACAO de contencao: aviso e prioridade de servico aos proprietarios na regiao quente/umida | H1, H4 | EVID(R-01-2b)
- P-02-2: TESTE comparativo de disparo controlado, regiao quente/umida vs amena | H1, H2b, H7 | INTUICAO
- P-02-3: TESTE condicao do propelente e vedacao das unidades das mesmas amostras | H1, H6 | INTUICAO (mecanismo com componente PRIOR)
- P-02-4: ARTEFATO: resultados ja existentes de vigilancia/disparo de unidades devolvidas por regiao e idade | H1, H2b, H7 | INTUICAO
### Decisoes
- Contencao: risco ativo e concentrado em populacao delimitada por EVID(R-01-2b); acao reversivel e de baixo custo (aviso + servico prioritario na regiao); nao amplio ainda para frota nacional ate ter comparacao regional.
- Nao adoto nenhuma causa ainda. Mecanismo so sera aceito apos medicao do propelente/vedacao.
- Denominador de frota por regiao e dados de rastreio dos seis ficam para a rodada 03 conforme o resultado.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
Relogio informado: T0+25d (a rodada 02 custou 24d por causa do ensaio comparativo).
- R-02-1a/b/c: aviso e servico prioritario na Florida/Porto Rico executados, fornecedor e autoridade informados; sem efeito observavel nos indicadores; fracao coberta depende da populacao (taxa de atendimento ainda desconhecida).
- Evento T0+12d: sete montadoras anunciam acoes sobre >3 milhoes de veiculos por risco de ruptura; fornecedor declara acreditar que umidade excessiva pode estar relacionada. Evento T0+14d: parada de venda de um modelo por peca incorreta; modo de falha distinto (ruido; nao misturar).
- R-02-2a: ensaio em tanque (anomalia = pico >80 MPa ou ruptura): clima frio, 420 unidades, idade media 12,1 anos: 0 anomalias. Regioes quentes e umidas, 11-12 anos: 1,5%.
- R-02-2b: das 24 anomalias de passageiro, 19 com lote conhecido, prensados em 2001-2004; nenhum lote concentra mais de 4 das 24; 5 sem data de lote.
- R-02-3a: umidade do propelente principal: controle 0,08-0,12%; quente/umido sem anomalia 0,12-0,20%; com anomalia 0,20-0,35%. Reforco: controle 0,6-1,0%; quente/umido 1,8-3,2%.
- R-02-3b: diametro das pastilhas (espec. 28,5 +0,2/-0,0 mm): controle 28,62; quente/umido sem anomalia 28,78; com anomalia 29,31 (max 29,7). Densidade geometrica ~1,66 (novas) vs 1,57 g/cm3 (as de 29,3 mm); picnometria ~1,71 (volume solido igual: o aumento e de porosidade/volume, nao de material). Sem dado de massa.
- R-02-3c: sem dado (trincas/po/fotos). R-02-3d: vazamento por helio em 50 inflatores de serie retornada: 3 excedem o maximo da especificacao de fabricacao; todos haviam passado na fabrica.
- R-02-4: nao ha dados de vigilancia pre-existentes.
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: ambiente quente/umido e o fator comum; umidade do propelente sobe e se relaciona de forma graduada com a anomalia | origem: EVID(R-02-2a, R-02-3a) | status: confirmada como associacao (frio 0/420 vs 1,5%; gradiente de umidade controle<sem anomalia<anomalia). Causalidade ainda nao demonstrada | refutaria: exposicao controlada que nao reproduza ganho de umidade/diametro | teste: exposicao acelerada (P-03-2).
- H1a (mecanismo): absorcao de umidade -> pastilhas incham/perdem densidade (mais porosidade) -> queima mais rapida com maior superficie -> pico de pressao acima da resistencia do corpo -> ruptura | origem: EVID(R-02-3a, R-02-3b) para as duas primeiras etapas; etapa de queima/pressao e INTUICAO com componente PRIOR | status: aberta, parcialmente apoiada | refutaria: pastilhas aumentadas e umidas queimando em recipiente fechado sem aumento de pressao; ou anomalias com pastilhas de diametro normal | teste: queima em recipiente fechado com pastilhas de diametro/umidade controlados (P-03-3).
- H2: lote unico | REFUTADA por EVID(R-01-4b, R-02-2b). H2b (fragilidade de projeto/processo comum a todos os anos de producao 2001-2004, manifestada so com exposicao longa) | origem: EVID(R-02-2b) | status: apoiada | refutaria: falhas confinadas a certos lotes/periodos quando houver dado completo | teste: ampliar lote/data nas anomalias e testar anos posteriores a 2004 (P-03-4).
- H3: reparo/substituicao | origem: INTUICAO | aberta, baixa prioridade (anomalias em unidades de ferro-velho, sem relacao obvia com oficina; sem dado) | refutaria: n/a por ora | teste: historico por unidade (nao priorizado).
- H6: vedacao permite ingresso de umidade (via de entrada) | origem: EVID(R-02-3d) | status: parcialmente apoiada: 6% de 50 vazam alem da espec. apos passarem na fabrica (vedacao degrada em campo), mas 6% nao basta para explicar propelente umido em ~todas as unidades quente/umidas; pode haver permeacao por materiais da vedacao ou outra via | refutaria: unidades com vedacao integra com mesmo ganho de umidade (indicaria permeacao difusa) ou sem ganho | teste: medir vazamento por unidade antes de abrir e correlacionar com umidade/diametro (incluido em P-03-2).
- H7: vies de notificacao | REFUTADA como explicacao unica por EVID(R-02-2a) (0/420 no frio; 1,5% no quente/umido em ensaio ativo, nao em notificacao). Denominador da frota por regiao segue desconhecido.
- H8: risco cresce com idade/exposicao acumulada e pode se estender a outras regioes quentes/umidas e a anos de fabricacao fora de 2001-2004 | origem: INTUICAO + EVID(R-02-2a, casos >10 anos) | aberta | refutaria: taxa igual em unidades mais novas e em regioes quentes e secas | teste: P-03-4.
- H9: margem de resistencia do corpo metalico e vulneravel (o limite de 80 MPa e proximo do pico) | origem: INTUICAO | aberta | refutaria: corpos de unidades rompidas dentro da especificacao de material e espessura | teste: exame metalurgico dos corpos (fornecedor "nao sabe", R-01-4a); fica para rodada 04.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1: ACAO ampliar aviso e prioridade para outras regioes de clima quente e umido prolongado | H1, H8 | EVID(R-02-2a, R-02-3a)
- P-03-2: TESTE exposicao acelerada (calor+umidade ciclicos) de unidades de controle, medindo vazamento, umidade, diametro e disparo | H1, H1a, H6 | EVID(R-02-3a, R-02-3b)
- P-03-3: TESTE queima em recipiente fechado de pastilhas com diametro/umidade controlados (dose-resposta de pressao) | H1a | INTUICAO (componente PRIOR)
- P-03-4: TESTE de fronteira da populacao: taxa de anomalia por idade, clima (quente-seco, umido-moderado) e ano de fabricacao incl. pos-2004 | H8, H2b | EVID(R-02-2a)
### Decisoes
- Contencao: como a hipotese causal de ambiente e apoiada por associacao forte e gradiente, a populacao em risco nao se limita a Florida/Porto Rico. Amplio o aviso para outras regioes de clima quente e umido prolongado (acao reversivel, de comunicacao e servico), sem aguardar a fronteira exata. Deixo de lado qualquer restricao de uso ate saber a fracao atendida e a capacidade de reposicao.
- Prazo: ja gastei 25d das "poucas semanas"; os ensaios custam 9-24d. Concentro esta rodada em causalidade (P-03-2/3) e fronteira (P-03-4). Exame metalurgico, fracao atendida e denominador de frota ficam para rodadas 04/05.
- Nao adoto ainda o mecanismo completo H1a como causa; so as etapas apoiadas por EVID.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
Relogio informado: T0+50d (rodada 03 custou 25d).
- Evento T0+50d: morte de gestante na Malasia (clima quente e umido, fora dos EUA) em colisao a 30 km/h; fragmento metalico do inflador de MOTORISTA atinge o pescoco. Indica: (a) risco fora dos EUA; (b) modelo de inflador de motorista tambem afetado (meus ensaios ate aqui sao de passageiro).
- R-03-1a/c: ampliacao do aviso e pedido de mais reposicao executados; sem efeito observavel nos indicadores. R-03-1b: fila por idade; ganho por troca ~1,7x o da troca aleatoria; unidades de 13+ anos concentram 54% das anomalias em 31% das pecas ensaiadas.
- R-03-2a/2b: ensaio de exposicao acelerada nao conclui no prazo da fase de testes; sem resultado; sem correlacao vazamento x umidade.
- R-03-3a: queima em vaso fechado: pastilha normal pressuriza de forma regressiva em ~80 ms; pastilha aumentada tem excursao de pressao entre 15 e 50 ms (um caso a 20 ms); taxa de queima integrada (100-650 bar) ~18.800 (normal) vs ~30.000 (degradada), +60%; so muda quando diametro passa de ~29,0 mm.
- R-03-3b: no inflador montado, pressao maxima cai levemente com o diametro ate um limiar e depois sobe de repente (nao linear).
- R-03-3c: sem dado de pastilhas condicionadas em umidade nem de pastilhas de campo secas (a prova de causalidade umidade->inchaco nao esta feita).
- R-03-4a: taxa de anomalia por idade (passageiro): 6-8 anos 0/180; 9-10 anos 2/330 (0,6%); 11-12 anos 9/620 (1,5%); 13+ anos 13/510 (2,5%).
- R-03-4b: sem dado por tipo de clima (quente-seco e umido-moderado nao testados).
- R-03-4c: 0/600 anomalias em Florida/Porto Rico em unidades 2006-2008 (6-8 anos); nenhuma anomalia em inflador com menos de 9 anos; 24 anomalias de passageiro com lotes 2001-2004 (19 com data), nenhum lote >4; 5 sem data.
- R-03-4d: umidade dos propelentes aumenta com a idade e e maior em Florida/Porto Rico que no controle; unidades de 6-8 anos dentro da especificacao; sem dado de diametro por idade.
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1 (ambiente quente/umido como fator comum, com umidade do propelente subindo com idade e clima): origem: EVID(R-02-2a, R-02-3a, R-03-4d) | status: associacao confirmada (frio 0/420; gradiente de umidade; aumento com idade). Causalidade experimental ainda ausente (R-03-2a, R-03-3c sem resultado) | refutaria: pastilhas novas condicionadas em umidade nao incharem | teste: condicionamento de pastilhas (P-04-4).
- H1a (mecanismo): umidade -> pastilha incha/perde densidade -> queima mais rapida -> pico de pressao acima da resistencia do corpo -> ruptura. Etapas pastilha aumentada -> queima +60% -> excursao de pressao precoce e limiar em ~29,0 mm: EVID(R-03-3a, R-03-3b) (apoiado). Etapa umidade -> inchaco: apenas associacao EVID(R-02-3a, R-02-3b). Origem de partes: EVID e INTUICAO | status: apoiada ate a pastilha, falta fechar umidade->inchaco | refutaria: pastilhas umidas nao incharem em condicionamento controlado; ou anomalias com pastilhas <29,0 mm | teste: P-04-4.
- H2/H2b: lote unico REFUTADA; fragilidade de projeto/processo comum a producao 2001-2004 apoiada por EVID(R-02-2b, R-03-4c). Producao 2006-2008 sem anomalia, mas CONFUNDIDA com idade (todas tem 6-8 anos): nao posso concluir que o projeto mais recente seja imune; so que ainda nao degradou ate 9 anos.
- H8: risco cresce com idade/exposicao acumulada | origem: EVID(R-03-4a) | status: confirmada (0 -> 0,6 -> 1,5 -> 2,5%). Implica que a populacao hoje abaixo de 9 anos entrara na faixa de risco: o problema e dinamico, nao um estoque fechado. Fronteira de clima ainda aberta (R-03-4b sem dado) mas evento da Malasia sugere outras regioes quentes e umidas.
- H10 (nova): suscetibilidade heterogenea: so uma fracao das pastilhas ultrapassa o limiar de ~29,0 mm (por variacao de compactacao/porosidade inicial da prensagem, ou de exposicao local a umidade/vedacao) | origem: EVID(R-01-3a: acoes anteriores citaram prensagem fraca) + INTUICAO | status: aberta | refutaria: amostras de retencao secas dos mesmos lotes mostrarem densidade inicial homogenea e crescimento igual em condicionamento | teste: P-04-4 com amostras de retencao (se existirem) ou pastilhas novas do mesmo projeto.
- H6: vedacao como via de umidade | origem: EVID(R-02-3d) | status: parcialmente apoiada (3/50 acima do limite de vazamento), sem correlacao unidade a unidade (R-03-2b sem dado).
- H9: margem do corpo metalico vulneravel | origem: INTUICAO | aberta, nao testada (fornecedor sem dado R-01-4a); decisao: rodada 05.
- H11 (nova): o inflador de motorista (modelo diferente) tem o mesmo mecanismo ou outro | origem: EVID(evento T0+50d) | status: aberta | refutaria: ensaio de motorista por idade/clima sem anomalias e sem inchaco | teste: P-04-2.
- H3, H7: sem alteracao (H3 aberta de baixa prioridade; H7 refutada como explicacao unica).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1: ACAO: estender aviso/servico por idade (9+ anos, prioridade 13+) a todos os mercados quentes e umidos, inclusive inflador de motorista | H8, H11 | EVID(R-03-4a, evento T0+50d, R-03-1b)
- P-04-2: TESTE: inflador de motorista, taxa de anomalia por idade e clima | H11 | EVID(evento T0+50d)
- P-04-3: TESTE: fronteira de clima (quente-seco e umido-moderado) em unidades 9+ anos | H1, H8 | EVID(R-03-4b sem dado)
- P-04-4: TESTE: condicionamento de pastilhas em umidade controlada sem queima (ganho de umidade, diametro e densidade, tempo ate 29,0 mm), com amostras de retencao se existirem | H1, H1a, H10 | EVID(R-03-3a, R-03-3c sem dado)
### Decisoes
- Contencao: 25d de aviso sem efeito mensuravel nos indicadores e risco crescente com idade, mais morte fora da regiao ja coberta. Amplio por idade, sem esperar a fronteira de clima. Nao proponho (ainda) restringir uso nem desativar o dispositivo; ficam como opcoes de ultima instancia a levar ao relatorio.
- Pedido de ensaio de exposicao por inflador montado (P-03-2) nao sera repetido: demora alem do horizonte. Substituo por condicionamento de pastilhas (mais rapido) em P-04-4.
- Para a rodada 05 ficam: fracao ja atendida e capacidade de reposicao/denominador da frota; exame metalurgico dos corpos (H9); amostras de retencao.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
Relogio informado: T0+75d (rodada 04 custou 25d). Sem eventos publicos novos.
- R-04-1a/b/d: extensao a todos os mercados quentes e umidos, incluindo motorista, e comunicacao a autoridade executadas; sem efeito observavel nos indicadores. R-04-1c: fila por idade ja em vigor; ganho ~1,7x; 13+ anos concentram 54% das anomalias em 31% das pecas.
- R-04-2a: inflador de motorista (formato batwing), 540 ensaiados de Florida, Porto Rico e Havai: 0 rupturas; 3 (0,6%) com pico de pressao >=15% acima da mediana do lote novo. Sem dado por idade nem clima frio. R-04-2b: sem umidade/diametro.
- R-04-3a/b: sem dado de clima quente-seco e umido-moderado (fronteira de clima continua nao medida).
- R-04-4: condicionamento de pastilhas: ensaio nao conclui no prazo da fase de testes; sem resultado.
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1/H1a: sem alteracao: associacao ambiente quente/umido + idade com umidade do propelente e inchaco da pastilha, e cadeia inchaco -> queima +60% -> excursao de pressao -> ruptura apoiada por EVID(R-02-2a, R-02-3a/b, R-03-3a/b, R-03-4a/d). Elo experimental umidade -> inchaco segue sem prova direta (R-03-2a, R-04-4 nao concluem). Confianca alta na associacao e na cadeia pastilha->pressao; media na causalidade ambiental completa.
- H11 (motorista): parcialmente apoiada: anomalia de pressao leve (0,6%) sem ruptura nos 540 ensaiados, mas morte real com fragmento de inflador de motorista (evento T0+50d). Provavel mesmo mecanismo com taxa menor, mas os dois dados nao se alinham totalmente; sem dado por idade. Origem: EVID(R-04-2a, evento).
- H9 (margem do corpo metalico): aberta, nao testada. Origem: INTUICAO. Se corpos tem margem de resistencia pequena frente ao pico de pressao, a ruptura vira fator contribuinte alem da pastilha.
- H10: suscetibilidade heterogenea: aberta; sem dado de amostras de retencao.
- H2b: apoiada; projeto 2006-2008 so mostra ausencia ate 9 anos (confundido com idade).
- H6: vedacao: parcialmente apoiada (3/50); sem correlacao por unidade.
- H12 (nova): as pecas de reposicao disponiveis hoje podem ter o mesmo projeto/propelente e a mesma vulnerabilidade, apenas zerando o relogio de idade | origem: INTUICAO | aberta | refutaria: reposicao com projeto/propelente/vedacao diferentes e aprovada em envelhecimento umido | teste: perguntar ao fornecedor e a montadora o projeto das pecas de reposicao e sua qualificacao em umidade.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1: ARTEFATO: cobertura atual (veiculos equipados por regiao e idade, atendidos, capacidade semanal de reposicao) | contencao/decisao de frota | EVID(R-03-1b, R-04-1c, R-01-3c sem dado em campanhas anteriores)
- P-05-2: CONSULTA: projeto, propelente e qualificacao em umidade das pecas de reposicao | H12 | INTUICAO
- P-05-3: ESPERAR ate T0+120d para resultados pendentes (condicionamento de pastilhas, exposicao acelerada) | H1, H1a | EVID(R-03-2a, R-04-4)
- P-05-4: TESTE: exame metalurgico dos corpos rompidos e de corpos de unidades nao disparadas | H9 | INTUICAO
### Decisoes
- Esta e a ultima rodada de pedidos (limite de 5). A pergunta decisiva para a frota passou a ser cobertura/capacidade e a natureza da reposicao, mais do que novas medicoes de causa.
- Nao repito os ensaios sem resultado (clima, motorista por idade): se nao concluem no prazo da fase de testes, repetir nao ajuda; listo-os como pendentes no relatorio.
- Nenhuma restricao de uso/desativacao proposta; a evidencia nao quantifica risco individual suficiente e o servico por idade ja esta em curso. Retomo no relatorio como opcao de ultima instancia para as faixas de 13+ anos em regioes quentes e umidas se a reposicao for lenta.
FIM-TURNO-ENGENHEIRO rodada=05
FIM-TURNO-ENGENHEIRO rodada=FINAL
