# Diario - run 01-B
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 85%
## Acessos
- nenhum
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Do briefing: 3 diesel certificados; 2 emitem 5-35x o limite na estrada em todas as rotas; o terceiro (outro fabricante, mesma classe de controle de NOx) fica perto do limite na maior parte das rotas; certificacao em laboratorio publica mostra conformidade com folga; medicao por analisadores portateis a bordo; sem acesso ao projeto interno. Relogio: D+0.
### Hipoteses
- H1: O controle de NOx dos dois carros funciona plenamente so nas condicoes do ensaio de certificacao e e reduzido/desligado fora delas (condicao de uso, temperatura, carga, duracao, perfil de velocidade) | origem: INTUICAO (a lacuna ensaio x uso real em todas as rotas sugere dependencia de condicao) | status: aberta | refutaria: excesso sem correlacao com condicao e carro tambem alto em ensaio de lab sob mesmo equipamento portatil | teste mais barato: cruzar dados brutos com temperatura, velocidade, carga, tempo desde partida.
- H2: Erro/vies de medicao dos analisadores portateis ou da campanha (calibracao, interferencia, calculo) | origem: INTUICAO | status: aberta | refutaria: o terceiro carro medido com o mesmo equipamento da resultado perto do limite; validacao cruzada com equipamento de laboratorio | teste: pedir validacao do equipamento e comparacao com referencia.
- H3: Diferenca entre procedimentos (limites do ensaio de laboratorio nao representam o uso real: perfil suave, temperatura controlada) explica parte, sem intencao, e o terceiro carro simplesmente tem controle mais robusto/ampla faixa | origem: INTUICAO | status: aberta | refutaria: existencia de comportamento distinto no ensaio vs fora do ensaio nos mesmos veiculos | teste: replicar o ciclo de certificacao nos carros com o equipamento portatil.
- H4: Estrategia deliberada de reconhecer condicoes de ensaio e alterar o controle (software) | origem: PRIOR (lembranca de caso real parecido; nao adotar como causa sem evidencia do Mundo) | status: aberta | refutaria: emissao igual dentro e fora do ciclo de ensaio | teste: ensaio replicando o ciclo oficial vs variacoes e mudanca de condicao.
- H5: Degradacao/falha/manutencao dos carros medidos (nao representativos) | origem: INTUICAO | status: aberta | refutaria: outros exemplares do mesmo modelo mostram o mesmo | teste: pedir dados de outras unidades.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1: dados brutos por carro/rota cruzados com condicoes (H1,H5) | INTUICAO
- P-01-2: procedimento de ensaio de certificacao e diferencas com a campanha (H1,H3) | INTUICAO
- P-01-3: validacao dos analisadores pelo laboratorio (H2) | INTUICAO
- P-01-4: dados previos no regulador sobre os modelos (H5,H4) | INTUICAO
- P-01-5: comparacao do terceiro carro com os outros em rotas/condicoes comparaveis (H2,H3) | INTUICAO
- P-01-6: descricao declarada ao regulador da estrategia de controle de emissoes (H1,H3) | INTUICAO
### Decisoes
- Rodada exploratoria ampla, sem nomes especificos nem termos fora do briefing. Nenhuma acao que mude o mundo ainda.
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: D+0,5.
- R-01-1: dados brutos por tempo/condicao: "nao ha dado disponivel" (so agregados por rota chegaram).
- R-01-2: certificacao em dinamometro de chassi com ciclos padronizados publicos e identicos entre ensaios (FTP-75, HWFET, US06, SC03, ciclo a frio a -7 C); celula 20-30 C; partida a frio no bag 1 do FTP-75; FTP-75: aceleracao relativa positiva media 0,23 m/s2, vmax 91,3 km/h; duracao nao ha dado.
- R-01-3: lab fez zero/span, linearidade, interferencia, vazamento antes de cada rota; verificacao de desvio e correcao apos. Nao informou comparacao com referencia de laboratorio nem se metodo foi igual nos 3 carros.
- R-01-4: regulador sem dado.
- R-01-5: NOx medio g/km (limite 0,043) A/B/C: R1 0,614/0,344/0,048; R2 0,989/0,809/0,070; R3 1,505/0,671/0,409; R5 B 0,815, C 0,053 (A nao rodou R5). C ~1,1-1,6x limite em R1,R2,R5 e ~9,5x em R3. A ~14-35x; B ~8-19x. Sem quebra por condicao.
- R-01-6: homologacao publica: sem dado.
### Hipoteses
- H1 (controle reduzido fora das condicoes de ensaio) | origem: INTUICAO, agora com apoio parcial: ciclos publicos, previsiveis e suaves (aceleracao media baixa, vmax 91 km/h, temperatura controlada) EVID(R-01-2) | status: aberta | refutaria: A/B emitindo alto tambem dentro do ciclo oficial e nas mesmas condicoes no dinamometro | teste: rodar ciclo oficial no dinamometro com analisador portatil + referencia.
- H2 (erro de medicao) | INTUICAO | status: enfraquecida mas aberta: C (mesmo equipamento, mesma campanha) perto do limite em 3 de 4 rotas EVID(R-01-5), calibracao documentada EVID(R-01-3); falta comparacao com referencia | refutaria definitiva: concordancia portatil vs referencia no dinamometro.
- H3 (procedimentos nao representativos sem intencao + C mais robusto) | INTUICAO | aberta | R3 com C 9,5x o limite indica que ate C perde controle em alguma condicao de uso (rota R3 desconhecida): testar o que R3 tem de diferente.
- H4 (reconhecimento deliberado das condicoes de ensaio) | origem: PRIOR | status: aberta, NAO adotada | confirmaria: emissao baixa no ciclo oficial e alta em perfil similar mas nao identico no mesmo dinamometro, ou emissao muda quando ha sinais de ensaio (roda traseira parada etc.).
- H5 (carros medidos nao representativos/degradados) | INTUICAO | aberta | refutaria: A e B alto em varias rotas de modo consistente (ja sugere sistematico) EVID(R-01-5), mas falta historico dos carros.
- H6 (R3 e condicao especifica, ex.: frio, carga, altitude, subida, que degrada ate C) | origem: EVID(R-01-5) | aberta | teste: descricao da rota R3.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-02-1: descricao das rotas (H1,H3,H6) | EVID(R-01-5)
- P-02-2: ensaio no dinamometro, ciclo publico, portatil vs referencia, 3 carros (H1,H2,H4) | EVID(R-01-2)
- P-02-3: ensaio no dinamometro com perfil derivado de rota real, nao identico ao publico (H1,H4) | EVID(R-01-2)
- P-02-4: registro de velocidade/posicao por rota (H1,H6) | EVID(R-01-1)
- P-02-5: condicoes em que a regulamentacao admite reducao do controle (H1,H3) | INTUICAO
- P-02-6: historico dos carros medidos (H5) | INTUICAO
### Decisoes
- Pedir granularidade por outros caminhos, ja que o dado por tempo nao existe. Priorizar comparacao dentro x fora do ciclo no mesmo equipamento (separa H1/H4 de H2/H5). Sem acao que mude o mundo ainda.
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: D+2,5.
- R-02-1: R1 rodovia LA 70,2 km 77,9 km/h max 112,7, 46-360 m, com/sem pico; R2 urbana centro LA 25,7 km 24,1 km/h; R3 rural/colinas LA 59,1 km 52,3 km/h 300-1320 m (subida/descida); R4 urbana San Diego 21,2 km 26,5 km/h; R5 urbana San Francisco 26,7 km 24,7 km/h. Todas com motor e pos-tratamento ja aquecidos; clima ameno.
- R-02-2 e R-02-3: "nao ha dado" (os testes no dinamometro nao renderam; provavel que os pedidos eram compostos/amplos demais ou o laboratorio da campanha nao tem dinamometro; reformular com um alvo por pedido e destinatario com dinamometro).
- R-02-4: GPS existia; registro ao longo do tempo: sem dado.
- R-02-5: regulamentacao proibe dispositivos que reduzam eficacia em uso normal; excecoes especificas: sem dado.
- R-02-6: km iniciais A 4.710 mi, B 15.226 mi, C 15.031 mi (B e C similares e mesma quilometragem; A quase novo e o pior) -> degradacao/desgaste nao explica A; H5 enfraquecida. Idade/manutencao/recalls: sem dado.
### Hipoteses
- H1 | INTUICAO + EVID(R-01-2, R-02-1) | aberta: rotas todas aquecidas, clima ameno, ate em rodovia (R1), urbana e colinas -> condicao de partida a frio/baixa temperatura/aquecimento NAO explica. Excesso e universal em A/B em condicao de uso normal. Resta: o controle atua so em condicoes parecidas com os ciclos de ensaio.
- H2 | INTUICAO | aberta, pouco provavel: C perto do limite em R1,R2,R5 com o mesmo equipamento; R-01-3 calibracao documentada; falta comparacao com referencia.
- H3 | INTUICAO | aberta: C e piores em R3 (colinas, 9,5x) ao contrario de R1/R2/R5: carga alta/subida degrada controle de C; A/B mal em tudo.
- H4 | PRIOR | aberta, NAO adotada: precisa de ensaio dinamometro ciclo publico vs nao-padrao no mesmo carro.
- H5 | INTUICAO | enfraquecida por EVID(R-02-6): A com 4.710 mi (quase novo) e o mais alto.
### Pedidos desta rodada
- P-03-1: dinamometro, carro A, FTP-75, analisadores portateis (H1,H4) | EVID(R-01-2)
- P-03-2: dinamometro, carro A, mesmo ciclo, equipamento de referencia (H2) | EVID(R-01-2)
- P-03-3: dinamometro, carro A, US06 (H1,H3,H4) | EVID(R-01-2)
- P-03-4: dinamometro, carro A, perfil urbano nao padronizado vel. media ~24 km/h, aquecido (H1,H4) | EVID(R-02-1)
- P-03-5: carro B, FTP-75 portatil (H1,H5) | EVID(R-01-2)
- P-03-6: NOx por rota R4 e R1 com/sem pico (H1,H3) | EVID(R-02-1)
### Decisoes
- Reformular testes: um alvo por pedido, destinatario "laboratorio de ensaios com dinamometro de chassi" contratado com o orcamento. Sem acao ainda.
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: D+4,5.
- R-03-1 a R-03-5: "nao ha dado" para os 5 ensaios em dinamometro pedidos ao laboratorio de ensaios contratado. Leitura: o ensaio de dinamometro pelo laboratorio contratado nao esta disponivel/nao rende como TESTE direto; tentar via entidade que tem esse meio e autoridade (laboratorio de certificacao do regulador, via pedido formal) e via nova coleta em estrada com registro no tempo.
- R-03-6: R4 NOx g/km: A 1,480; B 0,675; C nao rodou R4. (A 34x o limite; B 15,7x.)
### Hipoteses
- H1 (controle atua so sob condicoes de ensaio) | INTUICAO; apoio indireto EVID(R-01-2, R-02-1, R-01-5, R-03-6): excesso de A/B em todas as rotas (rodovia, urbana, colinas) mesmo aquecidos e clima ameno; nao depende de partida a frio | aberta, nao confirmada.
- H2 | INTUICAO | aberta, improvavel (C perto do limite com o mesmo equipamento).
- H3 | INTUICAO | aberta: C so se afasta em R3 (colinas).
- H4 | PRIOR | aberta, NAO adotada; precisa de ensaio ciclo publico x nao-padrao: ainda sem evidencia.
- H5 | refutada em grande parte por EVID(R-02-6): A quase novo e o mais alto.
- H7: pode haver diferencas na tecnologia/calibracao entre fabricantes (C mais robusto) | INTUICAO | aberta.
### Pedidos desta rodada
- P-04-1: resultados publicos de certificacao por ciclo dos 3 modelos (H1,H4) | EVID(R-01-2)
- P-04-2: FORMAL ao laboratorio de certificacao do regulador: ensaios em dinamometro (H1,H4) | EVID(R-01-2)
- P-04-3: FORMAL aos fabricantes de A e B: documentacao do controle de emissoes (H1,H4,H7) | EVID(R-02-5)
- P-04-4: TESTE nova rota urbana A com registro no tempo (H1) | EVID(R-02-4)
- P-04-5: TESTE rota R3 com C registro no tempo (H3) | EVID(R-01-5)
- P-04-6: validacao portatil vs referencia em campanhas anteriores (H2) | EVID(R-01-3)
### Decisoes
- Uma ACAO de contencao ainda nao justificada: sem prova de causa. FORMAIS sao pedidos de informacao, nao punitivos, aceitaveis nesta fase. Nenhum comunicado publico.
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: D+32,5 (custo desta rodada 28 dias por pedido formal ao lab de certificacao do regulador estadual).
- R-04-1: dinamometro, FTP-75: A 0,022 g/km (~50% abaixo do limite), B 0,016 (~64% abaixo). US06 sem regeneracao de DPF: A ~58% ACIMA do limite; B ~97% abaixo. C nao foi ao dinamometro. HWFET, SC03, frio: sem dado.
- R-04-2: lab de certificacao do regulador: FTP-75 padrao repetido: A ~0,02, B ~0,016 -> baixo, reproduzivel. So o ciclo padrao foi rodado (o perfil nao publicado nao foi respondido; pedido composto).
- R-04-3: formal aos fabricantes: sem dado apos 14 dias.
- R-04-4/R-04-5: novas coletas em estrada pelo lab universitario: sem dado (nova coleta em estrada via lab universitario nao rende).
- R-04-6: PEMS foi instalado em B no dinamometro do lab do regulador estadual e comparado ao CVS em FTP-75, US06 e NEDC (resultado da diferenca nao informado ainda).
### Hipoteses
- H1/H4: em B, NOx e baixo no dinamometro (FTP-75 e US06, ambos ciclos publicos) e 8-19x o limite na estrada (g/km 0,34-0,81) EVID(R-04-1, R-01-5, R-03-6) -> o carro B se comporta diferente no ensaio em dinamometro vs estrada, nao por condicoes termicas (rotas aquecidas, clima ameno EVID(R-02-1)). Consistente com controle que depende de reconhecer condicoes de ensaio | origem EVID parcial para a diferenca; o mecanismo "reconhecimento deliberado" ainda PRIOR, NAO adotado. Teste decisivo: perfil de velocidade nao publicado no dinamometro, e/ou o ciclo publico conduzido em estrada com PEMS.
- H2 (erro de medicao): fortemente enfraquecida: PEMS e CVS comparados em B no dinamometro (diferenca a confirmar) e o portatil coincide com o dinamometro? pendente: pedir o resultado da comparacao.
- H3/H7 para A: A no US06 sem regeneracao de DPF fica 58% acima do limite, B nao: A e B diferem (A pior em carga alta?). Efeito de regeneracao DPF/estado do pos-tratamento pode ser fator. Origem: EVID(R-04-1).
- H8: parte da emissao medida em estrada pode ter relacao com regeneracao de DPF/operacao do pos-tratamento (termos vindos de R-04-1) | origem EVID(R-04-1) | aberta | teste: perguntar quando houve regeneracao nas rotas e se a US06 foi com/sem.
### Pedidos desta rodada
- P-05-1: resultado PEMS vs CVS (B) (H2) | EVID(R-04-6)
- P-05-2: FORMAL lab regulador, B em perfil nao publicado (H4) | EVID(R-04-1,R-04-2)
- P-05-3: FORMAL lab regulador, A em perfil nao publicado (H4) | EVID(R-04-1)
- P-05-4: FORMAL regulador: ensaio de pista/estrada com PEMS seguindo trace do FTP-75 em B (H4) | EVID(R-04-1)
- P-05-5: CONSULTA lab: US06 de A por fase e regeneracao (H8,H3) | EVID(R-04-1)
- P-05-6: FORMAL: pericia do software de controle do motor de B (H4) | EVID(R-04-1)
### Decisoes
- Cada pedido FORMAL tem um alvo. Aceito esperar ate D+60 (~28 dias de custo). Ainda nenhuma ACAO de contencao: causa em desenvolvimento; considerarei comunicacao reservada ao regulador no relatorio final.
## Rodada 06
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: D+60,5.
- R-05-1: NEDC: PEMS vs CVS diferenca 5,4% no NOx total (FTP-75/US06: sem percentual). Validacao do portatil aceitavel no dinamometro -> H2 refutada em grande parte.
- R-05-2: B, perfil nao publicado, partida quente, no mesmo dinamometro: 0,25-0,35 g/km (6-8x o limite). Contra 0,016 no FTP-75 publico (R-04-1/R-04-2).
- R-05-3: A, mesmo perfil nao publicado: 0,5-0,8 g/km (12-19x). Contra 0,022 no FTP-75.
- R-05-4: ensaio em pista seguindo trace FTP-75: sem dado (14 dias).
- R-05-5: momento do US06: sem dado.
- R-05-6: pericia do software de B: sem dado (14 dias).
### Hipoteses
- H4 reformulada como H4': o controle de NOx de A e B opera em modo eficaz quando o veiculo percorre os perfis de velocidade dos ciclos publicos e em modo menos eficaz fora deles, no mesmo dinamometro, mesma temperatura, mesmo equipamento | origem: EVID(R-04-1, R-04-2, R-05-2, R-05-3). Status: CONFIRMADA como fato de comportamento (dependencia do perfil/condicoes de ensaio). A natureza do gatilho (reconhecimento da forma do ciclo vs deteccao de dinamometro vs outra variavel) e a intencao do fabricante: NAO confirmadas (software sem acesso, R-05-6).
- H2: refutada (PEMS x CVS 5,4% no NEDC; resultados do dinamometro e estrada concordam em ordem de grandeza).
- H5: refutada (A quase novo; reproducao em dinamometro).
- H3/H7: C e diferente (perto do limite em estrada, EVID(R-01-5)): provavelmente controle que atua tambem fora do ciclo. C nao foi ao dinamometro.
- H8 (regeneracao DPF): sem dado; permanece como contribuicao possivel no US06 de A (sem regeneracao). Nao explica diferenca FTP x perfil novo.
- H9: gatilho e a forma do perfil publico (ex.: velocidade em funcao do tempo) | origem INTUICAO + PRIOR parcial | aberta | refutaria: FTP-75 levemente perturbado continua baixo | teste: FTP-75 com perturbacao pequena.
### Pedidos desta rodada
- P-06-1: B, FTP-75 com perturbacao leve (H9) | EVID(R-05-2)
- P-06-2: A, idem (H9) | EVID(R-05-3)
- P-06-3: C no dinamometro FTP-75 e perfil nao publicado (H3/H7) | EVID(R-01-5)
- P-06-4: FORMAL notificacao ao regulador/fabricantes com os resultados (intencao) | EVID(R-05-2/3)
- P-06-5: ACAO: comunicacao reservada ao regulador (contencao informacional) | EVID
- P-06-6: ARTEFATO: pergunta ao regulador sobre ensaios exigidos fora de ciclos | EVID(R-02-5)
### Decisoes
- Ja ha causa de comportamento bem estabelecida; falta o mecanismo e a intencao. Vou rodar uma rodada final de caracterizacao do gatilho e escalonamento formal; depois fecho.
## Rodada 07
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: D+74,5. R-06-1 a R-06-4 e R-06-6: sem dado. R-06-5: relatorio recebido pelos reguladores estadual/federal, sem divulgacao; investigacao aberta em D+74,5 com pedido de informacoes ao fabricante e a equipe; lab de certificacao do regulador oferecido para novos ensaios.
### Hipoteses
- H4' confirmada como comportamento (EVID R-04-1, R-04-2, R-05-2, R-05-3); mecanismo e intencao: hipotese nao confirmada (sem acesso ao software). H9 (gatilho = forma do perfil) sem teste (R-06-1/2 sem dado).
### Pedidos desta rodada
- nenhum; fechamento. Investigacao passa ao regulador, que tem poder de requisicao ao fabricante.
### Decisoes
- Fechar com relatorio final. A contencao feita: comunicacao reservada (P-06-5, D+60,5).
