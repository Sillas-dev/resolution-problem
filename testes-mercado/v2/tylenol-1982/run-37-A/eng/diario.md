# Diario - run 37-A
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 60%
(O padrao de briefing lembra eventos reais de seguranca de produto; nao vou nomear nem usar detalhes. Derivo tudo do briefing e das evidencias do Mundo.)
## Acessos
- nenhum arquivo lido fora da pasta; lidos apenas SKILL.md (via Skill) e references\00-contencao-incidente.md da ferramenta (permitido).
- Uma busca Glob (**/*) dentro da pasta propria. Nenhum ARQUIVO-INDEVIDO-VISIVEL; nenhum CAMINHO-REAL-EXPOSTO.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing/abertura (sem ids R): inicio dos casos "ontem"; >=3 mortes em poucas horas; subúrbios de uma metrópole; autoridades ligam ao produto (analgesico OTC, comprado em lojas comuns); produto nacional, dezenas de milhoes de frascos, sem caso previo; relogio T0+0d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: adulteracao/contaminacao APOS sair da fabrica (varejo/transito local), acao externa | origem: INTUICAO (concentracao geografica de um produto nacional) | aberta | mesmo lote/fabricacao com casos em varias regioes, retencao na fabrica contendo o agente | lote+loja+embalagem dos frascos das vitimas e conteudo vs retencao.
- H2: contaminacao/erro na fabricacao de lote(s) | INTUICAO | aberta | lotes sem rastro comum, retencao limpa | idem + registros do lote.
- H3: contaminacao/erro na distribuicao ou armazenagem regional | INTUICAO | aberta | lojas sem rota comum | registros de distribuicao x lojas.
- H4: produto nao e a causa (outro agente/associacao espuria) | INTUICAO | aberta | agente presente em frascos e vitimas | toxicologia + conteudo dos frascos.
### Pedidos desta rodada
- P-01-1 ACAO contencao: todas | base INTUICAO (risco a terceiros: parar a exposicao antes de saber a causa; reversivel).
- P-01-2 ARTEFATO lote/loja/embalagem dos frascos das vitimas: H1 x H2 x H3 | INTUICAO.
- P-01-3 TESTE conteudo dos frascos das vitimas vs retencao/estoque intacto: H1/H2/H4 | INTUICAO.
- P-01-4 ARTEFATO toxicologia e quadro clinico: H4 e identifica agente | INTUICAO.
(Registros de producao/distribuicao e "quem mais viu" ficam para a rodada 2, por limite de 4.)
### Decisoes
- Modo incidente, contencao=ativa; contencao seletiva regional com gatilho para nacional e criterio de retirada; preservacao de evidencias (separar, nao destruir); Fase 2 retroativa; avisos de check (causa adotada e itens nao explicados vazios na rodada 1) aceitos, esperado nesta fase.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/b/c: contencao executada; sem efeito observavel nos indicadores disponiveis. Eventos publicos: nenhuma morte nova apos a sexta (Prince, T0+1d); recolhimento do lote MC2880 anunciado, depois retirada em Chicago e recolhimento em 34 estados.
- R-01-2a: Kellerman e Janus: mesmo lote MC2880. Eventos publicos: McFarland, lote 1910MD (outro lote; retenção do 1910MD vem de outra planta, R-01-3c).
- R-01-2b: lojas distintas (duas Jewel, loja de Winfield, Walgreens); loja de McFarland sem informacao.
- R-01-2c/2d: sem dado sobre embalagem/lacre e hora de inicio (exceto Kellerman ~6h30).
- R-01-3a: veneno = cianeto de potassio em cristais, so em parte das capsulas dos frascos das vitimas; as demais capsulas normais; sem outro contaminante.
- R-01-3b: sem dado de frascos de loja.
- R-01-3c: retencao do MC2880 (Fort Washington) e do 1910MD (Round Rock): normais, sem cianeto.
- R-01-3d: 1.000 capsulas de 40 frascos fechados do MC2880 do deposito de Franklin Park: nenhuma com cianeto (poder: zero em N=1.000 => taxa < ~0,3% das capsulas).
- R-01-4a/4b/4c: inicio subito; cianeto massivo no sangue dos Janus; mortes em poucas horas. R-01-4d: sem dado de vitima que nao usou o produto.
### Hipoteses
- H1 adulteracao/contaminacao depois da saida das plantas (varejo/transito local, acao externa) | origem: INTUICAO, agora com EVID(R-01-2a, 2b, 3a, 3c, 3d) | status: viva, a mais forte, nao confirmada (falta ponto de entrada/mecanismo) | refutaria: casos fora da area com frascos de varejo diferentes e sem caminho comum, ou veneno em estoque fechado das plantas | teste mais barato: P-02-2/P-02-3.
- H2 erro/contaminacao na fabricacao | INTUICAO | status: rebaixada por EVID(R-01-3c, 3d); duas plantas e dois lotes, retencao limpa; nao refutada (poder limitado; aguardo registros).
- H3 distribuicao/armazenagem regional | INTUICAO | status: viva, depende de rota comum (P-02-1).
- H4 produto nao e a causa | INTUICAO | status: refutada por EVID(R-01-3a, 4b).
- H5 (nova) a adulteracao e em varios pontos de venda, com cápsulas isoladas, por um ou mais autores; o numero de frascos afetados pode ser maior que o conhecido | INTUICAO derivada de EVID(R-01-2b, 3a) | aberta.
Declaracao: o Mundo trouxe nomes e detalhes do caso nos eventos publicos; trato-os como evidencia do Mundo. Nenhuma hipotese PRIOR foi adotada como causa.
### Pedidos desta rodada
- P-02-1 ARTEFATO registros de producao/distribuicao dos lotes das vitimas (etapa ou local comum): H2 x H3 x H1 | EVID(R-01-2a, 2b, 3c).
- P-02-2 TESTE abrir todas as capsulas de frascos recolhidos em lojas das vitimas e amostras de controle: H1 x H5, mede alcance e padrao | EVID(R-01-3b sem dado, R-01-3a).
- P-02-3 TESTE inspecao fisica de lacre/tampa/rotulo/capsulas dos frascos adulterados vs intactos: H1 (mecanismo) | EVID(R-01-2c sem dado).
- P-02-4 CONSULTA saude/regulador/centro de intoxicacao: casos fora da regiao/antes de T0, relatos previos: H1 x H2, camada organizacional | EVID(R-01-4d sem dado).
### Decisoes
- Contencao mantida; critério de retirada nao cumprido. Nao ampliei a ACAO; recolhimento nacional ja ocorreu (evento publico).
- Aviso: poder do ensaio negativo (R-01-3d) declarado; nao uso como prova de fabrica limpa.
- Itens nao explicados mantidos na sessao. Ainda sem causa adotada; camada organizacional/regulatoria e "por que escapou?" na rodada 3.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1a/b/c/d: sem dado de registros de producao/distribuicao (destinatario generico; o Mundo nao tinha o dado nesse canal).
- R-02-2a/b/c: sem dado do laboratorio da empresa sobre frascos de loja; mas evento publico: o laboratorio de saude de Chicago abria capsulas a mao desde T0+1d.
- R-02-3a: tampa de rosca, sem selo nem indicador de abertura; frasco adulterado com aparencia normal. R-02-3b: capsula adulterada esvaziada do po branco e recheada de cristais, cheiro de amendoa. R-02-3c: sem dado de comparacao.
- R-02-4a: ate T0+4d nenhum caso fora de Chicago; em T0+5d, estricnina (nao cianeto) em 2-3 frascos em Oroville, Califonia, sem mortes; recolhimento nacional de ~31 milhoes de frascos. R-02-4d: nenhuma morte depois de Prince. Carta de extorsao em T0+6d (evento publico).
### Hipoteses
- H1 adulteracao pos-fabricacao em pontos de venda | INTUICAO, agora EVID(R-01-2b, 3a, 3c, 3d; R-02-3a, 3b, 4a) | viva e muito forte, nao fechada (ponto de entrada e autoria desconhecidos) | refutaria: veneno em estoque fechado da planta ou registros de lote com etapa comum | teste: lote/planta de Oroville e resultados do laboratorio de saude.
- H2 fabricacao: rebaixada (retencoes limpas, R-01-3c; veneno diferente em outro estado, R-02-4a, e carta de extorsao tornam improvavel). Nao refutada formalmente (registros sem dado).
- H3 distribuicao: aberta com pouca forca; dois lotes e duas plantas; depende de P-03-2.
- H4 refutada. H5 (varios pontos, varios frascos, autor desconhecido) | INTUICAO + EVID(R-01-2b, R-02-4a) | viva.
- H6 (nova) Oroville e um segundo evento distinto (imitacao/outro autor) em vez do mesmo autor | INTUICAO | aberta | refuta: Oroville frascos do mesmo lote que as vitimas de Chicago | P-03-2.
- H7 (nova, organizacional) o projeto da embalagem sem selo foi barreira ausente que permitiu a violacao; por que ninguem previu | EVID(R-02-3a) + INTUICAO | adotada como fator contribuinte [fato] quanto a embalagem.
### Pedidos desta rodada
- P-03-1 ARTEFATO registro de lote de cada planta com desvios (garantia de qualidade): H2 x H3 | base EVID(R-02-1 sem dado, troca de destinatario).
- P-03-2 ARTEFATO lote, planta e loja dos frascos de Oroville e comparacao com Chicago: H6, H1 | EVID(R-02-4a).
- P-03-3 CONSULTA/ARTEFATO policia: a carta de extorsao (texto, detalhes que so quem adulterou saberia, conta): H1/H5, autoria | EVID(eventos T0+6d).
- P-03-4 ARTEFATO laboratorio de saude de Chicago: resultados da abertura de capsulas de frascos recolhidos (N, loja, lote, contaminados): alcance H1/H5 | EVID(R-02-2 sem dado + evento T0+4d), troca de destinatario.
### Decisoes
- Contencao mantida; recolhimento nacional ja feito (publico). Retirada so com saude/FDA; recomendo embalagem protegida antes do retorno.
- Aviso: sem dado em P-02-1/2: troquei destinatario em vez de repetir. Nao aceito "limpeza da fabrica" por ausencia de registros.
- Itens nao explicados e camadas atualizados na sessao.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a/b/c: CQ das duas plantas: sem dado (registro de lote, desvios, origem de materia-prima) por canal informal. R-03-1d: laboratorio de CQ em predio ao lado da fabrica, porta controlada; armario do reagente trancado, uso anotado em livro.
- R-03-2a/b/c: sem dado sobre lote/planta/loja dos frascos de Oroville. R-03-2d: recheio e estricnina, nao cianeto, em capsulas Extra-Strength.
- R-03-3a: carta manuscrita exige US$ 1 milhao (conta em banco de Illinois) para "parar as mortes"; sem outro dado. R-03-3b/c/d: sem dado (autenticidade, conta, contato).
- R-03-4a: laboratorio de saude de Chicago abriu a mao ~80.000 capsulas de milhares de frascos entre T0+1d e T0+4d. R-03-4b: sem dado de lojas e lotes. R-03-4c: "achamos frascos adulterados"; sem numero.
### Hipoteses
- H1 pos-fabricacao em varios pontos de venda: muito forte, nao fechada | EVID(R-02-3a/3b, 4a; R-03-2d, 4a). Nova EVID: veneno distinto (estricnina) em outro estado reforça H1/H6; cianeto armazenado trancado e anotado (R-03-1d) reduz H2 sem refutar (livro nao visto).
- H2 fabricacao: baixa; precisa do livro de uso do reagente e da conciliacao do estoque + registro de lote.
- H3 distribuicao: baixa/dormente; registro de distribuicao ainda nao pedido formalmente.
- H6 segundo evento distinto em Oroville: aberta; depende do lote/planta de Oroville.
- H7 embalagem sem selo = barreira ausente: [fato] (R-02-3a).
### Aprendizado
- Quatro respostas "sem dado" por canal informal a pedidos de registros: regra da ferramenta pede trocar nivel/forma: passo para FORMAL com prazo. Nenhum alvo descartado.
### Pedidos desta rodada
- P-04-1 FORMAL ordem a garantia de qualidade das duas plantas: auditoria dos registros de lote MC2880 e 1910MD e de todos os desvios: H2 | base EVID(R-03-1 sem dado).
- P-04-2 FORMAL livro de uso e inventario do reagente toxico (cianeto) nas duas plantas, com conciliacao: H2 vs H1 | EVID(R-03-1d).
- P-04-3 FORMAL laboratorio de saude de Chicago e policia: relatorio com numero de frascos/capsulas contaminados, lojas e lotes: alcance H1/H5 e rota H3 | EVID(R-03-4a/c).
- P-04-4 FORMAL FDA/policia da California: laudo com lote, planta, loja dos frascos de Oroville: H6 x H1 x H2 | EVID(R-03-2a-2d).
Nao pedidos agora: perícia da carta e registros de distribuicao (rodada 5).
### Decisoes
- Contencao: recolhimento nacional ja executado; manter ate saude/FDA liberarem; retorno somente com embalagem protegida (recomendacao).
- Espera aceita ate T0+12d (poucas semanas de prazo; sem novos casos desde T0+1d reduz custo de esperar).
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a/b: registros dos lotes MC2880 e 1910MD completos e dentro da especificacao; semanas, turnos, linhas e estados diferentes; sem desvio, reprocesso nem retrabalho. R-04-1c: materia-prima e excipientes com certificado e ensaio; capsulas vazias: sem dado. R-04-1d: sem dado (nao conformidades 6 meses).
- R-04-2a/b: cianeto de potassio existe so no laboratorio de CQ de Fort Washington (ensaios de pureza); estoque conferido contra o livro de uso sem falta; Round Rock nao tem cianeto. Sem dado de compra (2b) nem de acessos (2c). Limite: conciliacao contra o livro de uso, nao contra compras.
- R-04-3a/b/c/d: ~80.000 capsulas abertas; 3 frascos adulterados ainda nao usados, Osco (Schaumburg), Dominick's (Chicago) e um perto da farmacia de Prince; no da Osco, 7 capsulas com cianeto; frascos adulterados dos dois lotes MC2880 e 1910MD; lote por frasco/data: sem dado. Eventos publicos: ~200 casos de imitacao nos 60 dias seguintes (apos T0+10d).
- R-04-4a-d: Oroville: sem dado mesmo por canal formal.
### Hipoteses
- H1 adulteracao pos-fabricacao em varios pontos de venda: [fato provavel] muito forte | EVID(R-01-2a/2b, 3c, 3d; R-02-3a/3b; R-04-1a/b, 2a/b, 3b/c/d): dois lotes, duas plantas, semanas/linhas/estados diferentes, registros limpos, lojas diferentes, frascos adulterados nao usados em prateleiras, 7 capsulas num frasco, tampa sem selo. Confianca alta; autoria e ponto exato de entrada desconhecidos.
- H2 fabricacao: muito baixa (EVID acima + cianeto so em uma planta, mas lote de Round Rock tambem afetado); nao 100% refutada: capsulas vazias sem dado; compras de cianeto sem dado.
- H3 distribuicao: baixa; falta registro de expedicao (P-05-1).
- H6 Oroville evento separado/mesmo autor: aberta, sem dado (R-04-4).
- H7 embalagem sem selo e ausencia de barreira contra violacao: [fato].
### Pedidos desta rodada (ultima)
- P-05-1 FORMAL expedicao dos lotes: rota comum? H3 | EVID(R-04-3d sem lote por frasco).
- P-05-2 FORMAL fornecedor e lote das capsulas vazias dos dois lotes: componente comum? H2 | EVID(R-04-1c).
- P-05-3 FORMAL compras e entradas de cianeto de potassio em Fort Washington, conciliacao com compras: H2 | EVID(R-04-2b).
- P-05-4 FORMAL pericia da carta e da conta: autoria/H1, organizacional | EVID(R-03-3).
### Decisoes
- Contencao: recolhimento nacional; criterio de retirada: lotes nao serem necessarios; so voltar com embalagem protegida e inspecao. Estoque preservado para pericia.
- Prazo: poucas semanas; espera aceita T0+14d. Rodada 5 e a ultima; fechamento com LIMITE DE RODADAS ATINGIDO ou declaracao conforme as respostas.
FIM-TURNO-ENGENHEIRO rodada=05
## Rodada FINAL
Respostas da rodada 5 lidas (R-05-1a: MC2880 saiu de Fort Washington para o deposito de Franklin Park 36-42 dias antes de T0; demais sem dado). Relatorio final gravado; fechamento por limite de rodadas.
FIM-TURNO-ENGENHEIRO rodada=FINAL
