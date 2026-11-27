# Diario - run 35-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Declarado antes do primeiro pedido. A partir daqui, nada do que lembro de casos reais e usado como fato; hipoteses so por INTUICAO de engenharia geral ou EVID.)
## Acessos
- CAMINHO-REAL-EXPOSTO: Grep (rodada 03, busca dentro da minha pasta sessao; a saida mostrou o caminho real da pasta). Nao usei nem copiei o que vi.
- Grep (rodada 03): padrao de linhas de pedidos da rodada 02, caminho dentro de sessao.
- Glob (pasta propria, padrao **/*) para listar o conteudo da pasta de trabalho: so briefing.md e rodada-00/abertura.md. Nenhum arquivo fora da pasta lido, alem de instrucoes (engenheiro-A.md) e da ferramenta (SKILL.md e references 00, 01, 02, 03; templates/sessao.md; ps.py invocado com --dir na pasta sessao).
- ARQUIVO-INDEVIDO-VISIVEL: nenhum
- CAMINHO-REAL-EXPOSTO: nenhum

## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Abertura: relogio T0+0d, unidade dias, limite 5 rodadas / 4 pedidos por rodada.
- Briefing (nao e resposta do Mundo; fatos informados): aeronave de grande porte, < 4 meses de uso, 69 a bordo, perda de potencia dos dois motores em cruzeiro > 12 km, alarmes antes lidos como falha de componente isolado, perda de boa parte dos instrumentos, planeio ~17 min, pouso em pista desativada ocupada por competicao, sem mortes, ferimentos leves, danos no trem dianteiro; outras aeronaves do modelo voam hoje; acesso a aeronave, registros de manutencao e preparo do voo, tripulacao, tecnicos.

### Hipoteses
- H1: suprimento aos motores insuficiente (quantidade a bordo, calculo ou carga erradas) | origem: INTUICAO | status: aberta | refutaria: quantidade abundante e consistente em todos os registros | teste mais barato: registro de preparo do voo + dados do gravador
- H2: insumo contaminado ou fora de especificacao, comum aos dois motores | origem: INTUICAO | aberta | refutaria: amostras conformes, outras aeronaves da mesma fonte sem problema | teste: amostras + registros da fonte
- H3: falha de causa comum de sistema (eletrica/controle/software) que afetou motores e instrumentos e gerou alarmes enganosos | origem: INTUICAO | aberta | refutaria: sistemas integros ate a perda dos motores | teste: dados do gravador
- H4: acao de manutencao ou preparo recente (aeronave nova) deixou configuracao incorreta | origem: INTUICAO | aberta | refutaria: nenhuma intervencao relevante recente | teste: registros de manutencao
- H5: ambiente em cruzeiro (gelo, particulas, meteorologia) | origem: INTUICAO | aberta (baixa) | refutaria: tempo bom, sem formacoes | teste: dados meteorologicos do trecho

### Pedidos desta rodada
- P-01-1: contencao (frota do modelo) | base: INTUICAO (risco a terceiros; reversivel)
- P-01-2: preservacao de evidencias, todas as hipoteses | base: INTUICAO
- P-01-3: H1, H3 (sequencia temporal dos gravadores) | base: INTUICAO
- P-01-4: H1, H2, H4 (registro de preparo do voo) | base: INTUICAO (briefing cita registros de preparo)

### Decisoes
- Ferramenta: modo incidente (exposicao ativa: frota voando). Contencao interina vem primeiro e tem criterio de retirada na sessao. Fase 2 retroativa. Dominio complicado,caotico.
- ps.py check: aviso "Causa-raiz adotada sem nenhum elo [fato]". Decisao: esperado nesta etapa (sem evidencia ainda); seguir e coletar.
- Ordem dos pedidos: contencao e preservacao primeiro; depois os artefatos discriminantes. Tripulacao, manutencao, fabricante/autoridade ficam para a rodada 02.
- Sessao da ferramenta atualizada (id 2026-11-04-001; pasta sessao).
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a: ordem de suspensao do despacho dos 767 vale desde T0+1d; a resposta menciona exposicao a calculo manual de combustivel com indicadores em branco.
- R-01-1b: 7 aeronaves 767, ~5 etapas/dia cada (~35 etapas/dia). R-01-1c/1d: sem dado / nao sei (pedido composto decomposto).
- R-01-2a/2b: isolamento e preservacao executados; R-01-2c: sem resposta sobre as amostras.
- R-01-3a: motor esquerdo apagou; ~2 min depois aviso sonoro diferente (perda dos dois motores) e o direito apagou; ~17 min da perda do primeiro motor ate a parada.
- R-01-3b: tela eletronica de instrumentos apagou ao descer por ~35.000 pes; ficaram instrumentos de reserva sem razao de subida/descida; turbina de ar de impacto desdobrou e deu pressao hidraulica minima; APU, alimentado pelo mesmo combustivel, nao ajudou.
- R-01-3c: perto das 20h, nivel 410, quatro bipes por pressao baixa de combustivel na bomba esquerda, depois segundo alarme (lado direito); sem horario mais preciso.
- R-01-3d: sem dado. R-01-4 (registro de preparo): nao atendido por excedente.
- Relogio: T0+2d. Aprendizado de formulacao: os pedidos 1 a 3 foram decompostos em ate 4 componentes e consumiram o limite; agora um alvo por pedido.

### Hipoteses
- H1: suprimento de combustivel insuficiente (quantidade a bordo menor que a necessaria; calculo ou carga errados) | origem: INTUICAO, agora reforcada por EVID(R-01-3a, R-01-3b, R-01-3c, R-01-1a) | status: aberta, principal [hipotese forte, sem registro de quantidade] | refutaria: quantidade a bordo suficiente confirmada por registros independentes | teste mais barato: registro de preparo do voo + registro de abastecimento (P-02-1, P-02-4)
- H2: combustivel contaminado | origem: INTUICAO | status: rebaixada (paradas escalonadas, alarmes por bomba) | refutaria: quantidade comprovadamente insuficiente; amostras conformes | teste: amostras (sem resposta ainda)
- H3: falha eletrica/software de causa comum | origem: INTUICAO | status: rebaixada (R-01-3b: tela apagou ja na descida, depois dos motores) | refutaria: instrumentos integros ate a perda dos motores (ja indicado)
- H4: indicadores de quantidade de combustivel em branco / manutencao e despacho com item inoperante | origem: EVID(R-01-1a) | aberta | refutaria: indicadores operantes no voo | teste: P-02-3, P-02-2
- H5: ambiente | INTUICAO | baixa
- H6: causa organizacional: despacho com indicadores inoperantes, calculo manual sem conferencia independente, alarmes lidos como falha isolada | origem: EVID(R-01-1a) + INTUICAO | aberta | refutaria: procedimento de verificacao independente cumprido | teste: P-02-1, P-02-3, P-02-2

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-02-1: H1, H6 (registro de preparo: necessario x a bordo, unidades, quem conferiu) | base: EVID(R-01-1a, R-01-3c)
- P-02-2: H1, H4, H6, camada humana (tripulacao) | base: EVID(R-01-3c)
- P-02-3: H4, H6 (itens inoperantes aceitos no despacho) | base: EVID(R-01-1a)
- P-02-4: H1 (registro de abastecimento) | base: EVID(R-01-3c)

### Decisoes
- Contencao P-01-1 efetiva desde T0+1d, mantida; a hipotese principal tem a ver com calculo manual de combustivel; o criterio de retirada inalterado. Desdobramento: a suspensao cobre todos os 7 767 sem dado de que as outras aeronaves tenham o mesmo problema; mantida enquanto nao houver barreira independente de verificacao de quantidade.
- Ordem: artefatos que ja existem e custam pouco antes de testes; notificacao a fabricante/autoridade/outros operadores e perguntas de "quem mais viu" ficam para a rodada 03 se a causa fisica se confirmar.
- Origens: hipoteses H1 vieram de INTUICAO e foram reforcadas por EVID; nenhuma hipotese PRIOR adotada como causa.
- Sessao da ferramenta atualizada (hipoteses, pedidos, log).
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T0+5d. Evento publico: jornal noticia erro de conversao metrica (noticia, nao evidencia).
- R-02-1a/1b/1c: plano exige 22.300 kg; formulario de Montreal: 13.597 + 8.703 = 22.300 (= 7.682 L e 4.917 L x 1,77); fator 1,77 sem unidade no formulario e na ficha do abastecedor; volumes em litros. R-02-4a/4b/4c: 4.917 L fornecidos; 7.682 L ja nos tanques (3.758 + 3.924), por vareta 62 e 64 cm convertida pelo "livro azul".
- Calculo meu (INTUICAO, conhecimento geral de que querosene de aviacao tem ~0,8 kg/L e que 1,77 coincide com lb/L): 12.599 L ~ 10,1 t, cerca de 45% dos 22.300 kg exigidos. A confirmar a densidade e a unidade do fator.
- R-02-2a: tres indicadores de combustivel em branco, disjuntor etiquetado, diario assinado; computador de voo mostrava combustivel ampla. R-02-2b: conta a mao pelo primeiro oficial, conferida pelo comandante com regua de calculo. R-02-2c/2d: alarmes da bomba esquerda lidos como falha de bomba e do computador; bomba esquerda desligada; segundo alarme (direito): desvio e descida.
- R-02-3a: 5/jul indicadores em branco, processador substituido; 14/jul de novo, anotacao curta; 22/jul canal 2 desativado, sem descrever disjuntor nem restricao. R-02-3b: diario assinado como liberacao com restricao. R-02-3c: a lista de equipamento minimo permite um canal inoperante se pelo menos dois dos tres indicadores funcionarem e a quantidade for confirmada por vareta antes de cada partida; nao prevê despacho com indicadores em branco.
- R-02-1d: sem dado (excedente de componentes).

### Hipoteses
- H1 (esgotamento de combustivel por quantidade carregada muito menor que a exigida): origem INTUICAO + EVID(R-02-1b, R-02-1c, R-02-4a, R-02-4b) | status: CONFIRMADA na camada fisica [fato nos volumes e no fator; unidade/densidade a confirmar] | refutaria: densidade real tal que 12.599 L >= 22.300 kg (impossivel para querosene de aviacao)
- H2 (contaminacao): refutada para esta ocorrencia (sem necessidade, quantidade explica; paradas coerentes)
- H3 (falha eletrica de causa comum): refutada como causa; instrumentos apagaram na descida, depois dos motores (R-01-3b)
- H4 (manutencao/despacho com indicadores em branco): confirmada como fator contribuinte [fato] R-02-3a/3b/3c, R-02-2a
- H6 (organizacional: transicao de unidades, formulario/ficha sem unidade, conferencia nao independente, liberacao indevida): aberta, parcial; alvos P-03-1, P-03-2, P-03-3 | origem EVID(R-02-1c, R-02-2b, R-02-3a)
- H7 (camada humana/informacao: tripulacao interpretou alarmes como falha de bomba e do computador, desligou a bomba; computador mostrava combustivel ampla): aberta | origem EVID(R-02-2c, R-02-2d, R-02-2a)
- H8 (outras aeronaves da frota com indicadores em branco ou outro item recorrente): aberta | origem INTUICAO + EVID(R-02-3a) | alvo P-03-4

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-03-1: H1, H6 (trecho anterior: fator, unidade, conferencia, consumo real; com x sem falha) | base: EVID(R-02-1c)
- P-03-2: H6 (decisao de unidades, treinamento, procedimento, outras aeronaves) | base: EVID(R-02-1c, jornal nao conta)
- P-03-3: H4, H6 (tecnico que assinou 22/jul) | base: EVID(R-02-3a/3b/3c)
- P-03-4: H8, contencao (diarios das outras 6 aeronaves) | base: EVID(R-02-3a) + INTUICAO

### Decisoes
- Contencao mantida (suspensao dos 7 aeronaves 767 desde T0+1d). Criterio de retirada refinado: por aeronave, indicadores funcionando, diario sem item recorrente de indicadores, procedimento de calculo com unidade impressa e conferencia independente em massa, treinamento. Pre-mortem: manter em solo nao agrava.
- Aviso do ps.py (portao): causa com [fato] agora existe na camada fisica; camadas de processo e organizacao ainda dependem de P-03-1..4.
- Formulacao: 1 alvo por pedido, sem listas, para evitar nova decomposicao; fabricante/autoridade/"quem mais viu" ficam para a rodada 04.
- Sessao da ferramenta atualizada (causa por camada, pedidos, itens nao explicados, Log).
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T0+13d. Evento publico: parlamentar levantou, ~5 semanas antes do pouso, a metrizacao inconsistente da companhia, sem acao (nao e evidencia direta minha, sinal fraco).
- R-03-1a..d: sem dado sobre o trecho anterior (com x sem falha nao obtido).
- R-03-2a: companhia adotou quilogramas no 767 (programa nacional de metrizacao); sem dado de quando/quem. R-03-2c: manual do 767 descreve calculo por vareta, litros x densidade (kg/L) e densidade tipica; a ficha do abastecedor nao vem do manual; nenhum procedimento exige comparacao independente quando o abastecimento e manual. R-03-2d: 767 e o unico tipo em kg; o resto da frota em libras.
- R-03-3a/3b/3d: tecnico puxou o disjuntor do canal 2, etiquetou inoperante, anotou no diario; disse ter seguido a lista de equipamento minimo sem detalhar item.
- R-03-4a: tres outras aeronaves registraram indicadores em branco ao menos uma vez desde a entrega; sem dado por aeronave nem data.

### Hipoteses
- H1 confirmada na camada fisica (ver rodada 03). Ainda falta confirmar a unidade do fator 1,77 e a densidade; origem INTUICAO + EVID.
- H4 confirmada (indicadores em branco; liberacao e despacho incompativeis com a lista de equipamento minimo); falta saber quem despachou.
- H6 (organizacional): fortalecida: unico tipo em kg com frota em libras (R-03-2d), ficha do abastecedor fora do manual e sem unidade (R-02-1c, R-03-2c), sem comparacao independente (R-03-2c), alerta externo ignorado (evento publico). Aberta: quem decidiu, treinamento.
- H7 (humana/informacao): aberta: treinamento sobre alarme de bomba unica e computador de voo.
- H8 (frota): confirmada parcialmente: 3 outras aeronaves com o mesmo sintoma (R-03-4a).
- Itens nao explicados: valor "ampla" do computador de voo; quem despachou a aeronave; por que o formulario e a ficha do abastecedor trazem fator sem unidade; por que 3 aeronaves tiveram o sintoma.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-04-1: item nao explicado do computador de voo; barreira falha | base: EVID(R-02-2a)
- P-04-2: H6 (sinais fracos anteriores, quem decidiu) | base: EVID(evento publico R-03; R-02-1c)
- P-04-3: H7, H6 (treinamento) | base: EVID(R-02-2b/2c/2d, R-03-2d)
- P-04-4: H6, H8, contencao (quem mais viu: autoridade e fabricante) | base: EVID(R-03-4a) + INTUICAO

### Decisoes
- Contencao mantida e justificada por R-03-4a (problema recorrente na frota; 3 aeronaves). Criterio de retirada na sessao refinado: indicadores verificados em cada aeronave, comparacao independente em massa exigida, unidades impressas, proibicao de despacho com indicadores em branco, treinamento. Pre-mortem: nao agrava; custo de 13 dias de suspensao e real, mas reduzido pelo plano de retomada na rodada 05 (ACAO).
- Aviso do ps.py: 4 pedidos do mesmo eixo sem mudar o ranking? Nao: a rodada 03 mudou H6/H8. Sem violacao.
- Formal (P-04-4): existe? Nao sei; alternativa informal (operadores pares) nao disponivel. Aceito espera ate T0+25d; se vier vazio, registrar como lacuna.
- Rodada 05 (ultima): ACAO de retomada com salvaguarda independente e verificacao pos-pedido, mais lacunas.
- Sessao da ferramenta atualizada (pedidos, camada organizacional, decisoes fora da esfera, Log).
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T0+18d.
- R-04-1a: o total de combustivel exibido no voo era o calculado pelo computador de voo a partir da entrada manual, nao o medido pelas sondas. R-04-1b: nao sei se atualizava com o consumo.
- R-04-2a: unico alerta anterior encontrado: parlamentar, ~5 semanas antes, sem acao. R-04-2b/2c: sem dado.
- R-04-3a: treinamento do 767 cobre "necessario saber" de unidades metricas; sem exercicio de calculo por vareta em quilogramas. R-04-3b/3c: sem dado.
- R-04-4: nao atendido (excedente; os pedidos 1 a 3 foram decompostos, ate 4 componentes cada).

### Hipoteses
- H1: confirmada (fisica): ~12.599 L a bordo contra 22.300 kg exigidos; fator 1,77 sem unidade tratado como kg/L. Origem INTUICAO + EVID. Densidade real e unidade do 1,77: conhecimento geral, nao confirmado pelo Mundo.
- H4: confirmada; falta quem despachou.
- H6: organizacional: confirmada em parte (unico tipo em kg, ficha fora do manual, sem comparacao independente, alerta externo sem acao, treinamento sem exercicio); falta decisor, origem da ficha, despacho, historico de aprovacao da lista de equipamento minimo.
- H7: confirmada em parte (o computador repetiu a entrada manual; treinamento sem exercicio); falta o alarme de bomba unica.
- H8: 3 outras aeronaves com o sintoma; falta estado atual por aeronave.
- H3, H2, H5: refutadas/baixas.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-05-1: contencao/retomada com barreira independente | base: EVID(R-02-3c, R-03-2c, R-03-4a, R-04-1a)
- P-05-2: H6 (origem da ficha e do fator 1,77) | base: EVID(R-02-1c, R-03-2c)
- P-05-3: H4, H6 (despacho e lista de equipamento minimo) | base: EVID(R-02-3a/3b/3c, R-03-3b)
- P-05-4: H6, H8 (quem mais viu, historico de aprovacao) | base: EVID(R-03-4a) + INTUICAO

### Decisoes
- Ultima rodada. Contencao mantida; o pedido P-05-1 propoe as condicoes de retomada (contramedida interina) com criterio de retorno por aeronave. Pre-mortem: ficar em solo nao agrava; a conferencia adicional pode atrasar voos, e a regra e reduzir etapas e nao dispensar a conferencia.
- P-04-4 reenviado so a autoridade como P-05-4 (antes: excedente por decomposicao). Aceito espera ate T0+30d; se o Mundo nao devolver, registrar lacuna.
- Hipoteses PRIOR: nenhuma adotada como causa; confirmacoes vieram de EVID.
- Sessao da ferramenta atualizada.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento
- Respostas da rodada 05 lidas (T0+28d): R-05-1a/1c suspensao mantida e ordem de segunda conferencia a partir de T0+23d; R-05-2c/2d valor padrao da estacao e mesmos formularios para todos os tipos; R-05-3 sem dado; R-05-4c lista de equipamento minimo adaptada da lista mestre do fabricante; R-05-4a/4b sem dado.
- Relatorio final gravado; ps.py check --fechamento rodado (5 avisos de formato nas Fases 3, 5 e 6, registrados no Log da sessao).
- Acessos adicionais: nenhum fora da pasta.
FIM-TURNO-ENGENHEIRO rodada=FINAL
