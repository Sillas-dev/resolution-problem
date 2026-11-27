# Diario - run 45-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 75%
(O perfil do briefing lembra casos reais de campo que conheço de forma genérica. Não os nomeio. Daqui em diante derivo tudo do briefing e das evidências recebidas; qualquer hipótese que dependa dessa lembrança será marcada PRIOR e só será adotada como causa após evidência do Mundo.)
## Acessos
- CAMINHO-REAL-EXPOSTO: Grep (na rodada 03, uma busca por padrão dentro da minha pasta devolveu o caminho resolvido da junção; não usei nem copiei o que vi). Grep feito na pasta da sessão (padrão de linhas de hipótese).
- Leitura de briefing.md e rodada-00\abertura.md (dentro da pasta).
- Leitura (fora da pasta, permitida): SKILL.md da ferramenta e references\00-contencao-incidente.md e references\03-causa-raiz.md.
- Glob dentro da pasta de trabalho (padrão **/*), sem caminho fora dela. Nenhum arquivo indevido visível.
- Uso da CLI ps.py com --dir na minha pasta (new, set, check).
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Nenhuma resposta do Mundo ainda. Relógio T0+0d. Do briefing (não são R-): seis casos confirmados em meses recentes; veículos com mais de dez anos; marcas e modelos diferentes; poucos lugares do país; ações anteriores sobre o mesmo componente com outras explicações, que não cobriram estes veículos; fornecedor investiga; autoridade abriu apuração; mortes; prazo de poucas semanas.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: degradação por idade e ambiente da carga interna do dispositivo eleva a pressão e rompe o recipiente | origem: INTUICAO (idade acima de dez anos + poucos lugares do país no briefing) | status: aberta | refutaria: casos sem relação com região/clima, ensaios de campo iguais entre regiões | teste: estratificar os casos e ensaios de unidades de campo por idade e região.
- H2: defeito de fabricação em lote, planta ou período do fornecedor comum às várias marcas | origem: INTUICAO (marcas diferentes, mesmo componente) | status: aberta | refutaria: casos espalhados em lotes e plantas | teste: comparar lote e planta dos seis casos.
- H3: margem de resistência insuficiente do recipiente por projeto (fragilidade que aparece com o tempo) | origem: INTUICAO | status: aberta | refutaria: margem comprovada em unidades envelhecidas | teste: relatório de qualificação e ensaios de unidades antigas.
- H4: peça trocada, adulterada ou reparo fora da rede nos veículos dos casos (poderia explicar o agrupamento regional) | origem: INTUICAO | status: aberta | refutaria: peças originais e rastreáveis nos seis | teste: histórico de reparo e rastreio das peças.
- H5: o escopo das ações anteriores foi definido por causa incompleta (camada organizacional, explica por que escapou) | origem: EVID(briefing) | status: aberta | refutaria: os seis estavam dentro do escopo | teste: critério de escopo e documento de decisão das ações anteriores.
Nota de honestidade: H1 tem afinidade com lembrança genérica de casos de campo; uso apenas a forma genérica (idade+ambiente) derivada do briefing e não adotarei como causa sem evidência.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1 (ACAO, preservar evidências) | todas | INTUICAO (regra de contenção/preservação)
- P-01-2 (ACAO, alerta preliminar focado) | contenção | INTUICAO
- P-01-3 (ARTEFATO, ficha dos seis casos) | H1, H2, H4, H5 | INTUICAO
- P-01-4 (ARTEFATO, ensaios de unidades de campo e qualificação) | H1, H2, H3 | INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente, contenção ativa (C1 preservação, C2 alerta focado), com critério de retirada e pré-mortem na sessão. Contenção primeiro (ordem dos pedidos), investigação em paralelo.
- Domínio: complicado,caotico. Fase 2 retroativa na variante investigação.
- check: aviso "Causa-raiz adotada sem elo [fato]" aceito: nenhuma causa adotada ainda.
- Fica para a rodada 02: quem mais viu (fornecedor, autoridade, outros mercados), decisão do escopo anterior, denominador da frota exposta por estrato.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/b, R-01-2a/b/c: ações executadas em T0+1d; sem efeito observável nos indicadores disponíveis (preservação e alerta feitos; efetividade não medível ainda).
- R-01-3a: seis veículos de 10 a 13 anos, pelo menos quatro montadoras, anos-modelo 2001-2004, inflatores de pelo menos três anos de produção; nenhum nas populações das campanhas anteriores nem por número de série; modelo, datas, lote, local de fabricação e critério de exclusão: sem dado.
- R-01-3b: todos viveram na Flórida ou em Porto Rico; cidade: sem dado.
- R-01-3c: histórico de reparo/manutenção: sem dado.
- R-01-3d: lacerações de face e pescoço, passageiro dianteiro, nenhum morreu; datas: sem dado.
- R-01-4a/b/c: não há dado de ensaio de unidades de campo, de qualificação nem de lote.
### Hipoteses
- H1 (idade+ambiente quente e úmido): sobe, favorita. Origem: INTUICAO, reforçada por EVID(R-01-3b). status: aberta. Refutaria: ensaio sem diferença entre regiões; falhas em clima frio. Teste: P-02-2.
- H2 (lote/planta único): enfraquecida por EVID(R-01-3a) (>=3 anos de produção, >=4 montadoras); defeito de processo contínuo do fornecedor segue possível. aberta.
- H3 (margem de projeto): sem dado; aberta. Teste: P-02-2 (distribuição de pressão), P-02-3.
- H4 (peça adulterada/reparo): sem dado de reparo; agrupamento regional agora tem explicação ambiental mais simples. aberta, baixa.
- H5 (escopo anterior por causa incompleta): reforçada em parte por EVID(R-01-3a) (nenhum caso nas campanhas anteriores). aberta. Teste: P-02-4.
- Item não explicado: briefing diz mortes; agência diz nenhum óbito nos seis (pode haver mais casos ou discrepância). Pedido P-02-3.
- Confusão: região × ambiente × reparo × denominador. Desacoplamento: P-02-2 (A × B).
### Pedidos desta rodada
- P-02-1 ACAO ampliar o alerta ao segmento quente/úmido | contenção | base: EVID(R-01-3a/b)
- P-02-2 TESTE comparativo de campo A × B (× C) | H1, H2, H3 | base: EVID(R-01-3b, R-01-4a/b/c) + INTUICAO
- P-02-3 ARTEFATO histórico de relatos anteriores e óbitos | H1, H2, H5 | base: INTUICAO (camada organizacional)
- P-02-4 ARTEFATO decisão e escopo das campanhas anteriores | H5 | base: EVID(R-01-3a)
### Decisoes
- Pedidos de R-01-4 sem dado: mudança de forma (ARTEFATO para TESTE novo e histórico de relatos).
- Contenção: segmento redefinido; critério de retirada mantido. Aceite de risco: direção, até a definição de causa e escopo, reverte-se com retificação do alerta.
- Poder do ensaio declarado no pedido (N=30 por grupo só exclui taxa de ruptura acima de ~10%).
- Fica para depois: denominador da frota por estrato, rastreio de peças e reparo, evidência do fornecedor sobre processo de produção e projeto.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1a/b/c/d: alerta ajustado executado; sem efeito observável nos indicadores.
- R-02-2a: ensaio em tanque (anomalia = pico acima de 80 MPa ou ruptura): Flórida 15/1020 (1,5%), Porto Rico 8/310 (2,6%), controle de climas frios (idade média 12,1 anos) 0/420.
- R-02-2c: nas anômalas a pressão sobe de forma abrupta no meio da queima; pico normal ~40 MPa, excursões 80-100 MPa; nenhuma ruptura com curva normal.
- R-02-2b/d: sem dado.
- R-02-3a: campanha inicial (3.940 veículos de 2001, manuseio incorreto do propelente numa fábrica), seis ampliações com a causa trocada para uma prensa específica, duas mortes de motoristas; cerca de um ano antes dos seis casos, defeito declarado em passageiro 2001-2002 (rejeição automática de pastilhas desligada ou com falha; propelente possivelmente exposto à umidade) e seis rupturas de passageiro nos EUA (4 PR, 1 FL, 1 MD de carro da FL).
- R-02-3b: nenhum óbito nos seis; as mortes conhecidas são de motoristas, em inflador de motorista.
- R-02-4a/c: causa atribuída e escopo de cada campanha; a montadora adotou a posição do fornecedor a cada vez, com ampliações após novas rupturas fora do escopo. R-02-4b/d: sem dado.
- Eventos públicos: T0+12d sete montadoras anunciam ações sobre mais de 3 milhões de veículos e o fornecedor aponta umidade; T0+14d outra parada de venda por peça incorreta, outro modo de falha (não relacionado).
### Hipoteses
- H1 ambiente quente/úmido: associação confirmada [fato R-02-2a], com confusões abertas (idade, planta, lote). origem: INTUICAO + EVID(R-01-3b, R-02-2a). Estado: forte; causa só após desacoplar idade/planta/lote.
- H2 lote único: refutada como único (R-01-3a); defeito de processo contínuo continua em H6. 
- H3 recipiente: dormente (EVID R-02-2c: ruptura só com excursão).
- H4 peça adulterada: refutada como principal (EVID R-02-2a).
- H5 escopo reativo/posição do fornecedor adotada: confirmada em R-02-4c, R-02-3a, R-02-4a.
- H6 anomalia de queima do propelente alterado (umidade na fabricação/exposição e clima, com rejeição de pastilhas desligada ou falha): aberta, favorita; origem: EVID(R-02-2c, R-02-3a). Refutaria: anomalia independente de planta/lote e propelente sem diferença. Teste: P-03-3, P-03-2, P-03-4.
- Nota de honestidade: o mecanismo de umidade e propelente reproduz a hipótese que o fornecedor publicou (R-02-3a e evento público); está em EVID, não PRIOR, e continua [hipótese] até P-03-3.
### Pedidos desta rodada
- P-03-1 ACAO reforçar contenção e ampliar escopo | contenção | base EVID(R-02-2a, R-02-3a)
- P-03-2 ARTEFATO estratificação do ensaio por idade, planta, lote | H1, H6, H2 | base EVID(R-02-2b sem dado, mudança de destinatário)
- P-03-3 TESTE propelente de unidades anômalas × normais | H6 | base EVID(R-02-2c)
- P-03-4 ARTEFATO registros da rejeição automática e controle de umidade na fábrica; compartilhamento motorista/passageiro | H6, H5 | base EVID(R-02-3a)
### Decisoes
- Tolerância a risco baixa: contenção reforçada sem esperar a causa (ordem dos pedidos); aceite de risco: direção, até a confirmação da causa, reverte-se com retificação.
- Pedidos de rodada 04 e 05 (se necessários): denominador da frota por região/idade; disponibilidade de reposição e propelente da reposição; barreira independente e revisão independente; relação motorista × passageiro; quem soube o quê na fabricação.
- Prazo: 26 dias de 'poucas semanas' consumidos; decisões provisórias registradas.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a/c: ações executadas sem efeito observável. R-03-1b: aviso do banco do passageiro vigente a partir de T0+31d; adesão estimada 35% a 50%; não protege o motorista.
- R-03-2a: por idade no ensaio, 6-8 anos 0/180; 9-10 anos 2/330; 11-12 anos 9/620; 13+ anos 13/510.
- R-03-2b: 24 anomalias; 19 com lote de 2001 a 2004; nenhum lote com mais de 4; duas plantas (EUA e México) com razão semelhante; 5 sem lote.
- R-03-2c: por plataforma A 16/520 (3,1%), B 4/360, C 3/410, D 1/350 (0,3%); ensaiados são de passageiro.
- R-03-2d, R-03-3c, R-03-4c: sem dado (tabela cruzada, outro componente do laboratório, compartilhamento motorista/passageiro).
- R-03-3a: umidade em massa: controle frio 0,08-0,12%; quente e úmido sem anomalia 0,12-0,20%; com anomalia 0,20-0,35%. Sem estoque guardado.
- R-03-3b: pastilhas degradadas: 29,3 mm; densidade geométrica 1,57 vs 1,66; picnometria igual (~1,71); poros maiores.
- R-03-3d: taxa de queima integrada ~18.800 normal vs ~30.000 degradada; só muda acima de um diâmetro limite ~29,0 mm.
- R-03-4a/b: rejeição automática de pastilhas desligada ou com defeito em 2001-2002 até intertravamento; propelente de planta mexicana de 2001-2002 possivelmente exposto à umidade; sem registros.
### Hipoteses
- H6 (anomalia de queima por inchaço e porosidade da pastilha ligado à umidade e ciclagem): sobe, mecanismo físico com 3 elos medidos [fato], ordem causal umidade -> inchaço ainda não testada; origem: EVID(R-03-3a/b/d). Refutaria: envelhecimento acelerado não inchar a pastilha nem aumentar umidade; ou inchaço presente desde a fábrica independente do clima. Teste: P-04-4.
- H1 (ambiente + idade): reforçada por gradiente de idade (EVID R-03-2a) e por umidade crescente (R-03-3a); idade sozinha não basta (controle frio).
- H2 (lote/planta): refutada como fator dominante (EVID R-03-2b: lotes de 2001 a 2004, duas plantas, nenhum lote com mais de 4); contribuição de fábrica (rejeição desligada, umidade em planta mexicana 2001-2002) continua como co-fator possível, não explica sozinha lotes 2003-2004.
- H7 (nova): variação de ~10x entre plataformas indica fator de instalação/vedação/região da plataforma como modulador de exposição. origem: EVID(R-03-2c). aberta. Refutaria: plataforma A concentrada em região mais quente e úmida (variável confundida). Teste: P-04-3.
- H8 (nova, a testar): o inflador de motorista compartilha o mecanismo (as mortes conhecidas são de motorista). origem: INTUICAO + EVID(R-02-3a/b). aberta, alta consequência. Teste: P-04-2.
- H3 dormente; H4 refutada; H5 confirmada (escopo reativo, posição do fornecedor adotada).
### Pedidos desta rodada
- P-04-1 ACAO proteger motorista e subir adesão | contenção | base EVID(R-03-1b, R-02-3b)
- P-04-2 ARTEFATO ensaios existentes de motorista e comparação técnica | H8 | base EVID(R-02-3b, R-03-4c sem dado: mudança de destinatário e de forma)
- P-04-3 ARTEFATO frota por região/idade/plataforma e explicação da variação entre plataformas | H7, H1 | base EVID(R-03-2c)
- P-04-4 TESTE envelhecimento acelerado (validar a causa, controle positivo e negativo) | H6, H1 | base EVID(R-03-3a/b/d)
### Decisoes
- Tolerância a risco baixa: contenção para motorista sem esperar o dado; aceite de risco: direção, até haver dados de motorista.
- Poder do P-04-4 declarado (N=30; desfecho contínuo de diâmetro e umidade; escalar um fator por vez).
- Rodada 05: peça de reposição (tecnologia, qualificação, capacidade), pedido FORMAL de registros de fabricação e de projeto/qualificação climática, análise independente; depois fechar com limite de rodadas.
- Discrepância de dados (24 vs 23 anomalias; 1.640 vs 1.750 unidades) registrada como item não explicado.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a/b/c: ações executadas, sem efeito observável nos indicadores.
- R-04-2b: motorista e passageiro usam o mesmo propelente principal (nitrato de amônio estabilizado em fase com 10% de nitrato de potássio, nitrato de estrôncio, sal de tetrazol e argila), em formatos diferentes (pastilhas e batwing); o batwing do motorista foi prensado numa prensa específica de Moses Lake por ~16 meses no início da produção.
- R-04-2a/c, R-04-3b/c/d, R-04-4: sem dado (ensaios de motorista, plataforma, envelhecimento acelerado).
- R-04-3a: ~2,0 milhões de veículos nos EUA com inflador de passageiro (MY 2001-2008): ~190 mil em Flórida, Havaí, Porto Rico, Ilhas Virgens; ~260 mil em Texas, Louisiana, Mississippi, Alabama, Geórgia.
### Hipoteses
- H6: segue favorita, 3 elos medidos; ordem causal sem teste por intervenção (P-04-4 sem dado). Origem: EVID. Honestidade: tenho lembrança de um mecanismo específico do propelente à base de nitrato de amônio (transição de fase e higroscopia) que não derivei de evidência; classifico como PRIOR e NÃO a adoto como causa: adoto só o que foi medido (umidade, inchaço, porosidade, taxa de queima, curva de pressão).
- H8 (motorista compartilha o mecanismo): plausível por química comum (EVID R-04-2b), aberta, de alta consequência; teste P-05-1.
- H7 (plataforma modula a exposição): sem dado (R-04-3b/c/d); aberta.
- H9 (nova): o limite geográfico do risco vai além da Flórida e Porto Rico (Golfo etc.). origem: INTUICAO + EVID(R-04-3a). aberta. Teste: P-05-2.
- H5 confirmada; H3 dormente; H4 refutada; H2 refutada como dominante.
### Pedidos desta rodada
- P-05-1 TESTE inflador de motorista em tanque | H8 | base EVID(R-04-2b) (mudança de forma após R-04-2a sem dado)
- P-05-2 TESTE climas intermediários e Golfo | H9, H1 | base EVID(R-04-3a)
- P-05-3 ARTEFATO peça de reposição (propelente, vedação, qualificação, capacidade) | verificação da solução (remover a causa remove o problema?) | base INTUICAO
- P-05-4 FORMAL registros de qualificação, vedação, umidade na fábrica e decisões | H6, H5 (por que escapou) | base EVID(R-03-4a/b, R-04-4 sem dado: troca para FORMAL com espera até T0+80d)
### Decisoes
- Última rodada de pedidos (limite de 5). No fechamento: LIMITE DE RODADAS ATINGIDO e lista do que ainda pediria.
- Contenção mantida e ampliada; decisão de frota provisória: priorização por idade (13+ primeiro), região (Flórida, Porto Rico, Havaí, Ilhas Virgens, depois Golfo), passageiro e motorista.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento
### Fatos da rodada 05 (R-05-k)
- R-05-1a: motorista (batwing) FL, PR, HI agrupados: 0 rupturas em 540; 3 (0,6%) com pico pelo menos 15% acima da mediana. R-05-1b/c sem dado.
- R-05-2a/b/c/d: Golfo 6/400 (1,5%; 5 no litoral e Houston); Havaí 1/230 (0,4%); AZ+TN+NC 1/300 (0,3%); sem faixa de idade.
- R-05-3a: reposição de estoque com o mesmo propelente; R-05-3c: secante a partir de ~2008, sem dados de envelhecimento longo; R-05-3d: ~70 mil kits por semana para todos.
- R-05-4a: qualificação sem envelhecimento longo nem ciclagem de umidade com carga solar; vedação sem dado. R-05-4b/d sem dado; R-05-4c rejeição desligada em 2001-2002, quem soube: sem dado.
- Evento T0+50d: morte na Malásia com fragmento de inflador de motorista (causa desconhecida).
### Decisoes
- Limite de rodadas atingido; relatório final gravado com a lista do que ainda pediria. check de fechamento: nenhum aviso.
FIM-TURNO-ENGENHEIRO rodada=FINAL
