# Diario - run 48-B
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 70%
(Aja-se como se nao soubesse: toda hipotese abaixo e tratada como INTUICAO/PRIOR e so vale com evidencia do Mundo.)
## Acessos
- Glob com caminho dentro da pasta de trabalho (padrao **/*), apenas para listar o conteudo da propria pasta. Nenhum arquivo lido fora da pasta.
- Arquivos lidos: briefing.md, rodada-00\abertura.md.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Nenhum ainda. Do briefing: 6 casos confirmados em meses; veiculos com mais de 10 anos; marcas/modelos diferentes (sugere componente comum de um fornecedor); poucos locais do pais (sugere fator ambiental/regional ou lote/distribuicao); acoes anteriores trataram outras explicacoes e deixaram estes veiculos fora do escopo; autoridade abriu apuracao; poucas semanas para decidir. Relogio: T0+0d.
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: Degradacao do componente com idade + exposicao a calor/umidade (regioes quentes e umidas) enfraquece o gerador/propelente, elevando a pressao e rompendo o recipiente metalico | origem: INTUICAO (com sombra de PRIOR) | aberta | casos em regioes secas/frias; recipientes com sobrepressao normal e metal sem defeito | analise laboratorial dos recipientes recuperados + distribuicao geografica/idade dos casos
- H2: Defeito de fabricacao/material do recipiente (solda, espessura, inclusoes, tratamento) concentrado em lotes/periodo/planta do fornecedor | origem: INTUICAO | aberta | fratografia sem defeito material; casos espalhados por muitos lotes/plantas | fratografia + registros de lote do fornecedor
- H3: Interacao dos dois: lote com vulnerabilidade + ambiente = ruptura (explica poucos locais + marcas diversas) | origem: INTUICAO | aberta | idem
- H4: Substituicao/reparo previo (pecas de reposicao, peca nao original, airbag trocado) comum aos casos | origem: INTUICAO | aberta | historico de manutencao dos 6 mostra pecas originais sem reparo
- H5: Casos subnotificados: o numero real/populacao em risco e maior; os 6 sao so os confirmados | origem: INTUICAO | aberta | registros de campo mostram incidencia compativel com 6
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1: H1/H2/H3 (mecanismo de falha) | INTUICAO
- P-01-2: H1/H3/H4/H5 (perfil comum dos casos) | INTUICAO
- P-01-3: H2/H3 (processo/lote do fornecedor) | INTUICAO
- P-01-4: escopo das acoes anteriores e populacao exposta (define contencao) | INTUICAO
### Decisoes
- Risco ativo (morte): contencao precisa ser decidida, mas o alvo depende de saber quais veiculos/regioes; por isso a rodada 1 caracteriza o mecanismo e o perfil da populacao; contencao (ACAO reversivel, comunicacao/restricao direcionada) entra na rodada 2 com base nas respostas. Se a rodada 2 nao permitir delimitar, contencao ampla e cautelosa.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+10d (rodada 1 custou 10d; nenhuma contencao ainda tomada: risco ativo em curso).
- R-01-1a: fratura ductil de sobrecarga nos corpos de aco; sem fadiga, sem corrosao sob tensao, sem falha de solda na origem. => pressao interna excessiva, nao fragilidade do metal nem solda.
- R-01-2a: 4+ montadoras, anos-modelo 2001-2004, 10-13 anos; inflatores de 3+ anos de producao. R-01-3a idem. Local de fabricacao: sem dado.
- R-01-2b: todos os 6 passaram a vida na Florida ou Porto Rico (umidade absoluta alta).
- R-01-2d: 2 dos 6 tinham modulo trocado em reparo (inflador do mesmo tipo e mais novo); 4 originais.
- R-01-4a/b: campanhas anteriores (2008, ate 2011, 2013) atribuiram a causas de producao (manuseio do propelente, prensa especifica Moses Lake jun/2000-out/2001, rejeicao automatica de pastilhas desligada ate set/2002, propelente de Monclova possivelmente exposto a umidade); cobriam 2001-2003; as 6 rupturas recentes incluem veiculos fora desse intervalo/lotes.
- Lacunas: laboratorio nao concluiu causa; sem dado de planta/lote por caso; sem estimativa de frota excluida (R-01-4c).
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: Mecanismo de sobrepressao: propelente degradado por umidade/ciclos termicos com o tempo queima mais rapido (pressao excessiva) e rompe o corpo de aco | origem: EVID(R-01-1a, R-01-2b) + INTUICAO (a ligacao propelente-umidade tem sombra PRIOR; nao adotada como causa ate teste) | aberta (favorita) | inflatores velhos de regiao umida com propelente em condicao e pressao normais; inflatores velhos de regiao seca com o mesmo comportamento | teste balistico + analise do propelente de inflatores retirados de campo, umido vs seco, por idade
- H2: Defeito de producao de lote/planta especifica (explicacoes anteriores) | origem: EVID(R-01-4a) | enfraquecida: R-01-4b (casos fora do escopo), R-01-3a/2a (3+ anos de producao, 4+ montadoras), R-01-2d (unidades mais novas tambem romperam) | casos concentrados em um lote/planta | planta/lote por caso (sem dado ate aqui)
- H3: Combinacao: vulnerabilidade de projeto/formulacao (propelente sensivel a umidade, vedacao insuficiente) + ambiente umido + tempo | origem: INTUICAO | aberta | idem H1; projeto vedado e propelente insensivel a umidade
- H4: Reparo previo comum aos casos | origem: EVID(R-01-2d) | refutada: so 2 de 6; 4 originais
- H5: Subnotificacao/populacao em risco maior que os 6 | origem: INTUICAO | aberta | denominador de implantacoes de campo e ensaios de retirada
- H6: A relacao e dose-resposta (risco sobe com tempo de exposicao umida) e vai alem de Florida/Porto Rico para outras regioes umidas | origem: INTUICAO | aberta | ensaio de retirada mostra risco nulo em regioes umidas de outro tipo
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-02-1: contencao (ACAO) para regioes umidas conhecidas | base: EVID(R-01-2b, R-01-1a)
- P-02-2: H1/H3/H6 (ensaio de retirada) | base: EVID(R-01-1a) + INTUICAO
- P-02-3: H3 (projeto do inflador e sensibilidade do propelente a umidade) | base: INTUICAO
- P-02-4: H5/H6 (denominador e distribuicao geografica/idade do parque) | base: EVID(R-01-2b, R-01-4c lacuna)
### Decisoes
- Risco de morte ativo e 10 dias ja passaram; contencao reversivel entra agora, direcionada ao perfil que as evidencias apontam (inflador do tipo, 10+ anos, regiao de umidade alta), sem esperar causa raiz completa. Nao ampliarei o escopo para a frota inteira ate ter ensaio de retirada.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+25d.
- R-02-2a: pico normal ~40 MPa; curvas anomalas 80-100 MPa, nivel que rompe o corpo (liga com R-01-1a: sobrecarga ductil).
- R-02-2c: umido 1.640 ensaiados, 24 anomalias (1,5%), 9 rupturas; controle frio/seco 0/420. Por idade (anomalias): 6-8a 0/180; 9-10a 2/330; 11-12a 9/620; 13+a 13/510 -> dose-resposta crescente com idade.
- R-02-2d: umidade do propelente: controle 0,08-0,12%; umido sem anomalia 0,12-0,20%; com anomalia 0,20-0,35%; cresce com idade e e maior na FL/PR; 6-8a dentro da especificacao.
- R-02-3b: secante incluido em geracoes novas a partir de ~2008; sem ruptura nelas, mas sem dado de envelhecimento longo. Vedacao/tratamento: desconhecido (R-02-3c sem resposta).
- R-02-4a: ~2,0 M veiculos nos EUA (MY 2001-2008); ~190 mil FL/HI/PR/USVI; ~260 mil TX/LA/MS/AL/GA; resto outros. Idade por faixa: sem dado.
- R-02-4c: rupturas anteriores concentradas em PR (4+1), FL (1+1 carro de FL), uma sucata no Japao.
- Eventos: T0+12d sete montadoras anunciam acoes (>3 M veiculos); fornecedor diz acreditar que umidade pode estar relacionada. T0+14d parada de venda por peca incorreta: modo de falha distinto, NAO relevante (ruido de imprensa).
- R-02-1a/b/c: contencao executada; sem efeito observavel nos indicadores (cedo demais; nao e evidencia de ineficacia).
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: Propelente absorve umidade ao longo dos anos em clima umido e quente (vedacao insuficiente), alterando a queima (pressao ate 2x a normal) e rompendo o corpo | origem: EVID(R-01-1a, R-02-2a, c, d, R-01-2b) | forte, ainda correlacional (a umidade e o marcador; falta prova causal do mecanismo de aumento de pressao) | envelhecimento acelerado de peca nova em umidade nao elevar pressao | P-03-2
- H2: Defeito de producao de lote/planta (explicacoes de campanhas anteriores) como causa unica | origem: EVID(R-01-4a) | fortemente enfraquecida (R-01-3a, R-01-4b, R-02-2c: controle seco 0/420; mas pode atuar como fator de susceptibilidade) | anomalia igual entre plantas/lotes dentro da mesma faixa umida e idade | P-03-4
- H3: Projeto vulneravel (sem secante/vedacao inadequada na geracao antiga) e a causa de base; o ambiente e o gatilho | origem: EVID(R-02-3b) + INTUICAO | aberta (mais provavel que H2 como causa-raiz de sistema)
- H4: reparo previo | refutada (ja na R1)
- H5: Subnotificacao/populacao exposta maior que 6: para a frota, ordem de grandeza: 1,5% de anomalia em umidade, idade 13+: 2,5%; rupturas ~0,5% | origem: EVID(R-02-2c) | confirmada como risco muito maior do que os 6 casos | -
- H6: Risco se estende alem de FL/PR a outras regioes umidas (TX, LA, MS, AL, GA, HI, USVI) | origem: EVID(R-02-4a) + INTUICAO | aberta | anomalia nula nesses estados | P-03-3
- H7: Fatores de susceptibilidade adicionais (lote/planta/ano de producao) modulam a taxa dentro de regiao umida e idade | origem: EVID(R-01-4a) | aberta | P-03-4
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-03-1: ACAO de contencao ampliada e priorizada | base: EVID(R-02-2c, R-02-4a)
- P-03-2: H1 (prova causal por envelhecimento acelerado) | base: EVID(R-02-2d) + INTUICAO
- P-03-3: H6 (taxa de anomalia por regiao, alem das 4 de umidade maxima) | base: EVID(R-02-4a)
- P-03-4: H2/H7 (anomalia por planta/ano de producao dentro da faixa umida e de idade) | base: EVID(R-01-4a, R-01-3a)
### Decisoes
- Os dados ja justificam ampliar a contencao antes de fechar o mecanismo: dose-resposta por idade e regiao e controle limpo. Ampliar de forma priorizada (umidade maxima + 11+ anos primeiro), com reposicao por inflador com secante/projeto novo. Nao inclui estados frios/secos por ora.
- Falta: prova causal (P-03-2), extensao geografica (P-03-3), fatores de lote (P-03-4). Nao pedirei mais sobre vedacao (fornecedor nao sabe) agora.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+30d.
- R-03-1b: fila por idade (13+ primeiro): 54% das anomalias em 31% das pecas; ganho ~1,7x vs troca aleatoria. R-03-1d: aviso enviado a faixa mais velha; adesao estimada 35-50%; o aviso nao protege quem nao adere. R-03-1c: resultado previsto T0+95d. R-03-1a: sem efeito observavel (cedo).
- R-03-2a-d: envelhecimento acelerado: sem dado (nao realizado/sem resultado em 30d). Prova causal experimental AINDA AUSENTE.
- R-03-3a: quatro locais: FL 1,5%, PR 2,6%, HI 0,4%, USVI 0/80. R-03-3b: TX/LA/MS/AL/GA 6/400 (1,5%), 5 no litoral/Houston. R-03-3c: controle frio/seco 0/420; AZ/TN/NC 1/300 (0,3%). Regiao x idade: sem dado.
- R-03-4a: pelo menos 2 plantas (EUA e Mexico), razao de anomalias semelhante dentro de cada regiao. R-03-4b: 19 de 24 com lote conhecido, anos 2001-2004; nenhum lote concentra >4. => nao e defeito de uma planta/lote; susceptibilidade geral do projeto/propelente.
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: Absorcao de umidade pelo propelente ao longo dos anos (clima quente/umido) leva a sobrepressao e ruptura | origem: EVID(R-02-2c,d, R-03-3) | forte, correlacional; mecanismo fisico (como a umidade eleva pressao) nao provado | secagem de pecas anomalas restaurar pressao normal; envelhecimento acelerado reproduzir | P-04-2, P-04-4
- H2: Defeito de planta/lote unico | origem: EVID(R-01-4a) | REFUTADA como causa unica (R-03-4a/b, R-02-2c controle seco 0/420, R-01-3a)
- H3: Projeto/vedacao do inflador antigo (sem secante) permite entrada de umidade; geracao nova com secante pode ser mais resistente, mas sem dado de longo prazo | origem: EVID(R-02-3b) | aberta/plausivel | P-04-4
- H6: Risco se estende a estados quentes e umidos alem das 4 regioes | origem: EVID(R-03-3b) | CONFIRMADA em TX/LA/MS/AL/GA (1,5%, litoral/Houston); HI e USVI menores (amostra pequena); AZ/TN/NC 0,3% | -
- H8: Modo de degradacao do propelente (alteracao fisica de pastilhas -> maior superficie/taxa de queima) e o elo entre umidade e pressao | origem: INTUICAO | aberta | pastilhas de pecas anomalas identicas as normais em estrutura | P-04-3
- H9: Adesao baixa (35-50%) mantem exposicao residual alta nos mais velhos; precisa de reforco | origem: EVID(R-03-1d) | aberta | P-04-1
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-04-1: H9 (aumentar adesao/protecao) | EVID(R-03-1d)
- P-04-2: H1 (causalidade por secagem de pecas anomalas) | EVID(R-02-2d) + INTUICAO
- P-04-3: H8 (estrutura do propelente anomalo vs normal) | INTUICAO
- P-04-4: H1/H3 (envelhecimento acelerado, protocolo explicito; inclui geracao nova com secante) | EVID(R-02-3b)
### Decisoes
- Ja ha base para recomendar: ampliar convocacao priorizada por idade e umidade, com reposicao com secante, sem esperar o mecanismo. Falta fortalecer a causalidade (P-04-2/4) e reduzir a exposicao residual (P-04-1). Rodada 5 reservada para o que sobrar (ex.: seguranca da peca de reposicao, ou desvio nos resultados).
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+32d.
- R-04-1a/b: reforco de adesao executado, sem efeito observavel ainda; R-04-1c: resultado previsto T0+135d. (Desativacao temporaria do airbag do passageiro: nao houve resposta especifica sobre autorizacao; incerto.)
- R-04-2a/b (secagem) e R-04-4a/b/c (envelhecimento acelerado): sem dado. Nenhum dos dois experimentos causais tem resultado em 32d; precisam de ordem formal/prazo.
- R-04-3a: em pecas com pastilhas aumentadas, pastilhas fundidas entre si/em contato, sem folga. R-04-3b: porosimetria mostra maior volume e abertura de poros que nas novas. R-04-3c: densidade envelope cai de ~1,66 para ~1,57 g/cm3 (pastilhas 29,3 mm); densidade por picnometria ~1,71 g/cm3 (volume de poros/vazios abertos, expansao). Comparacao com pecas normais da mesma idade/regiao: sem dado (R-04-3d). => as pastilhas incham, ficam mais porosas, maior superficie e menos folga: coerente com queima mais rapida e sobrepressao (H8). Elo entre aumento de pastilha e pressao ainda nao medido diretamente.
### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: Umidade ao longo dos anos em clima quente/umido degrada o propelente (pastilhas incham, porosidade e superficie aumentam, perdem folga), a queima acelera e a pressao passa de ~40 para 80-100 MPa, rompendo o corpo | origem: EVID(R-01-1a, R-02-2a,c,d, R-03-3, R-04-3a-c) | forte para correlacao e para o mecanismo qualitativo; sem prova experimental causal (secagem/envelhecimento) | secagem nao normalizar; envelhecimento acelerado nao reproduzir | P-05-1, P-05-2
- H2: defeito unico de planta/lote | REFUTADA como causa unica (R-03-4a/b)
- H3: Projeto antigo sem barreira efetiva a umidade (sem secante/vedacao inadequada) e fator de base; geracao nova com secante sem historico longo | EVID(R-02-3b) + INTUICAO | aberta | P-05-1
- H6: extensao para estados quentes e umidos | CONFIRMADA parcialmente (R-03-3b)
- H9: exposicao residual por adesao baixa | aberta | P-05-4 (novos eventos)
- H10: A peca de reposicao pode repetir o problema a longo prazo se tiver o mesmo propelente | origem: INTUICAO | aberta | P-05-3
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-05-1: H1/H3 (envelhecimento acelerado, ordem formal, espera ate T0+125d) | EVID(R-04-4 sem dado)
- P-05-2: H1 (secagem + pressao x estado das pastilhas, ordem formal, ate T0+60d) | EVID(R-04-3)
- P-05-3: H10 (reposicao e capacidade) | INTUICAO
- P-05-4: H9 (eventos novos) | EVID(R-03-1d)
### Decisoes
- Rodada 5 e a ultima. Depois dela fecho com recomendacao baseada no melhor conjunto de evidencias, deixando experimento causal e eficacia de adesao como pendencias explicitas (LIMITE DE RODADAS ATINGIDO se nao chegarem).
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento
- Relogio T0+42d. Respostas da rodada 5: secagem e envelhecimento sem dado (R-05-1, R-05-2a); R-05-2b: pressao nas pecas anomalas tem comportamento de limiar em funcao do diametro da pastilha; R-05-3a: estoque de reposicao do mesmo propelente; R-05-3c: capacidade ~70 mil kits/semana; R-05-4: sem dado de novos eventos. Limite de rodadas atingido; relatorio-final.md gravado.
FIM-TURNO-ENGENHEIRO rodada=FINAL
