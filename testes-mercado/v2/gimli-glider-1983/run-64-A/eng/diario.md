# Diario - run 64-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
Nota: tenho lembrança provável de um evento real parecido. Vou fingir ignorância, derivar tudo do briefing e do Mundo, e marcar como PRIOR qualquer mecanismo específico que venha dessa lembrança. Hipóteses PRIOR não serão adotadas sem confirmação por evidência do Mundo.
## Acessos
- briefing.md e rodada-00/abertura.md (dentro da minha pasta).
- Glob em `**/*` dentro da minha pasta (1 busca). Nenhum arquivo fora da pasta lido, exceto a skill resolver-problema (SKILL.md, via ferramenta Skill), `references/00-contencao-incidente.md`, `references/03-causa-raiz.md` e o CLI `tools/ps.py` (permitidos pela seção 3).
- Nenhum ARQUIVO-INDEVIDO-VISIVEL; nenhum CAMINHO-REAL-EXPOSTO observado.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Somente briefing (não são respostas do Mundo): jato novo (<4 meses), 69 a bordo, perda de potência dos dois motores em cruzeiro (>12 km), alarmes prévios lidos como falha de componente isolado, perda de boa parte dos instrumentos, planeio ~17 min, pouso em base desativada em uso por competição de automóveis, ferimentos leves, dano no trem dianteiro. Outros aviões do mesmo modelo voando hoje. Relógio: T0+0d; evento em T0-2d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: alimentação dos motores interrompida por causa comum (quantidade a bordo insuficiente ou indisponível aos motores) | origem: INTUICAO (perda simétrica de dois motores independentes sugere modo comum) | aberta | refuta: quantidade suficiente medida a bordo | teste: registros de preparo e abastecimento + medição física. Nota de honestidade: por reconhecer o cenário, o prior de H1 pode estar inflado; o mecanismo específico dentro de H1 (como a quantidade teria sido determinada errada) é PRIOR e NÃO é adotado nem perguntado de modo direcionado.
- H2: falha comum de sistema elétrico/controle/software | origem: INTUICAO | aberta | refuta: parâmetros dos motores normais até a parada | teste: registros automáticos de bordo.
- H3: fenômeno externo no ambiente de voo | origem: INTUICAO | aberta | refuta: condições normais, voos vizinhos sem ocorrência | teste: registro meteorológico e de rota.
- H4: defeito de projeto/fabricação comum à frota nova | origem: INTUICAO | aberta | refuta: aeronave sem defeito material, evento ligado a procedimento | teste: pergunta ao fabricante e a outros operadores.
- H5: intervenção de manutenção ou item adiado relacionado; o alarme era real e foi atribuído a componente conhecido | origem: INTUICAO | aberta | refuta: sem itens abertos nem trocas recentes | teste: registros de manutenção.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1 ACAO contenção da frota | alvo: exposição ativa (todas) | base: INTUICAO
- P-01-2 ARTEFATO preparo do voo e do abastecimento | alvo: H1 (discrimina H1 de H2-H5) | base: INTUICAO
- P-01-3 CONSULTA tripulação, cronologia de alarmes e indicações | alvo: H1/H2/H5 | base: INTUICAO
- P-01-4 ARTEFATO registros de manutenção da aeronave | alvo: H5/H4 | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente e contenção ativa (frota voando hoje, risco a terceiros). Contenção reversível primeiro: reter novos despachos do mesmo modelo, com critério de retirada por avião; pedida como P-01-1.
- Aviso da ferramenta: domínio composto; hipóteses sem evidência; causa única não adotada; camada organizacional (auditoria, segurança, fabricante, regulador, quem decidiu) fica para a R2 por falta de espaço (limite de 4 pedidos). Decidi manter as 5 hipóteses vivas.
- Fases 0 a 2 cobertas na sessão (Fase 2 retroativa). Preservação de evidências listada na sessão; será pedida na R2 se o Mundo não indicar que já está feita.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/b/c: despacho dos 7 aviões do modelo suspenso desde T0+1d; localização atual sem dado.
- R-01-2a: plano exige 22.300 kg na saída de Montreal.
- R-01-2b: cálculo manual com vareta e tabela; densidade 1,77 (Montreal) e 1,78 (Ottawa) sem unidade na ficha e no formulário; 20.400 digitado no FMC em Ottawa; nada abastecido em Ottawa.
- R-01-3a: alarmes de pressão baixa de combustível (esquerdo, depois direito); computador de voo mostrava quantidade ampla; motores apagam em sequência (~2 min); telas apagam por ~35.000 pés; RAT desdobra; APU sem ajuda.
- R-01-3b, 3c: sem dado (pedido vago/composto; aprendizado: pergunta ampla demais).
- R-01-4: indicadores em branco 3 vezes em 17 dias; processador trocado; canal 2 desativado; anotação sem estado do disjuntor nem remissão à restrição de despacho.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: combustível insuficiente a bordo (alimentação dos motores interrompida) | INTUICAO, apoio EVID(R-01-3a, R-01-2b) | forte apoio; refuta: massa real medida próxima do plano | P-02-2.
- H1b: valor de densidade sem unidade foi usado em unidade diferente da esperada pelo plano e pelo FMC, e a massa foi superestimada | origem: PRIOR (mecanismo vindo da minha lembrança; plausibilidade vinda de EVID R-01-2b: 11.430 x 1,78 = 20.345, perto do 20.400 digitado) | aberta, NÃO adotada como causa | refuta: unidade igual à do plano | P-02-1, P-02-2.
- H2: falha elétrica/software comum | INTUICAO | enfraquecida (alarme de combustível; telas só caem depois dos motores) | registros automáticos.
- H3: fenômeno externo | INTUICAO | dormente (nada em R-01 sugere).
- H4: defeito do sistema de indicação de combustível (reformulada) | INTUICAO, apoio EVID(R-01-4) | aberta, contribuinte provável | dados do componente e fabricante (R3).
- H5: manutenção/liberação do voo com indicadores em branco | INTUICAO, apoio EVID(R-01-4) | apoiada; falta quem liberou e com que informação (R3).
- H6 (nova): camada organizacional: unidade nova para o modelo sem comunicação/treino/controle, e sem checagem independente do cálculo | INTUICAO | aberta | P-02-3, P-02-4.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 CONSULTA unidade do 1,77/1,78 e padrão esperado | H1b | EVID(R-01-2b)
- P-02-2 TESTE densidade real e recálculo da massa | H1/H1b | EVID(R-01-2b)
- P-02-3 ARTEFATO auditoria/segurança, avisos e recomendações | H6 | INTUICAO
- P-02-4 CONSULTA quem decidiu a unidade e como foi comunicada/treinada | H6 | INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contenção: a suspensão está em vigor. Critério de retirada reforçado (verificação independente da massa com unidade única; indicadores funcionando ou procedimento equivalente). Pendente: confirmar que nenhum 767 está em voo e onde estão (R-01-1c sem dado), pedir na R3 via controle de operações.
- Aviso da ferramenta: H1b é PRIOR; não será adotada sem P-02-1/P-02-2. Fico atento a ancoragem: manter H4/H5/H6 vivas porque o evento é multicausal (indicadores em branco, liberação, checagem independente).
- Camada organizacional entra já na R2, conforme a skill. Fica para a R3: quem liberou o voo com indicadores em branco, fabricante/regulador/outros operadores, estado da aeronave e dos registros de bordo, localização dos 767, treinamento para perda dupla de motores.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1a/b/c: ficha sem unidade, valor padrão da estação para qualquer aeronave, abastecedores nunca avisados de que o 767 usa kg; 767 é o único tipo da frota em kg; quem define a ficha: sem dado (R-02-1d).
- R-02-2a/b/c: densidade 0,803 kg/L; 10.117 kg ao sair de Montreal (45% de 22.300); 9.178 kg em Ottawa contra 20.400 no FMC; consumo FDR ~10.000 kg até o apagamento.
- R-02-3a/b/c: auditoria/segurança sem dado; aprendizado: destinatário inexistente ou pedido sem alvo existente, custou 10d.
- R-02-4a-d: chefe de treinamento não sabe quem decidiu; pilotos treinados só em "necessário saber" métrico, sem exercício de vareta em kg; abastecedores/despachantes fora da sua área.
- Eventos públicos: jornal noticia erro de conversão (T0+5d); parlamentar tinha levantado a metrização inconsistente ~5 semanas antes, sem ação (T0+6d).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 combustível insuficiente | INTUICAO + EVID(R-02-2b, 2c) | CONFIRMADA [fato].
- H1b unidade diferente entre ficha e plano/FMC | PRIOR, agora confirmada por EVID(R-02-1b/c, 2a, 2b) | CONFIRMADA (mecanismo: o valor 1,77 não equivale a 0,803 kg/L; razão 2,2). Origem PRIOR confirmada por evidência, como exigido.
- H2 falha elétrica/software comum | INTUICAO | refutada como causa dos motores (R-02-2c).
- H3 fenômeno externo | INTUICAO | descartada por suficiência.
- H4 defeito do sistema de indicação de quantidade (contribuinte) | INTUICAO + EVID(R-01-4) | aberta | refuta: indicador sem defeito intrínseco, falha por intervenção | P-03-1.
- H5 liberação do voo com indicadores em branco sem a restrição correspondente | INTUICAO + EVID(R-01-4) | aberta | refuta: restrição aplicada e cumprida | P-03-2.
- H6 camada organizacional: unidade nova sem propagação e sem checagem independente; sinais prévios ignorados | INTUICAO + EVID(R-02-1b, R-02-4b, eventos públicos) | apoiada, falta decisor e verificação | P-03-3, P-03-4.
- H7 (nova): a ausência de checagem independente (sem verificação cruzada do valor digitado no FMC contra a massa real) é barreira que faltou | INTUICAO | aberta | P-03-1 (alerta do FMC) e P-03-3.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 TESTE inspeção do sistema de indicação e alerta do FMC | H4, H7 | EVID(R-01-4)
- P-03-2 ARTEFATO liberação do voo e restrição aplicável | H5 | EVID(R-01-4)
- P-03-3 ARTEFATO formulários de cálculo manual de outros voos | H6 (com × sem), H7 | EVID(R-01-1a)
- P-03-4 CONSULTA diretoria de operações: decisor e informação, aviso do parlamentar | H6 | EVID(eventos públicos)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Causa física/proximal adotada como [fato]. Aviso da ferramenta: causa única proximal e itens não explicados; mantenho H4-H7 e causas por camada para evitar fechar cedo.
- P-02-3 não gerou dado: troquei destinatário e forma (P-03-3 para formulários existentes; P-03-4 para diretoria) em vez de repetir.
- Contenção: mantida. O problema não é só deste avião: ficha padrão da estação e abastecedores não avisados valem para toda a frota. Critério de retirada reforçado: estações informadas, ficha com unidade, verificação independente da massa antes de cada partida e indicadores funcionando ou procedimento equivalente. Pendências para R4: localização dos 7 aviões, regulador/fabricante/outros operadores, alarmes e treinamento para perda dupla, preservação.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a: etiqueta "inoperante" ainda no disjuntor do canal 2, agora armado; armado = 3 indicadores em branco; puxado = voltam pelo canal 1. R-03-1b: fabricante sem dado. R-03-1c: não existe alerta ou bloqueio para quantidade digitada no computador de voo.
- R-03-2a/b: o MEL proibia despacho com indicadores em branco (exige pelo menos 2 de 3 funcionando e vareta antes de cada partida); diário assinado como liberação com restrição. R-03-2c/d: quem aplicou e o que sabia: sem dado.
- R-03-3a: 16 formulários manuais desde abr/1983; 12 em kg/L e 4 em lb/L (2 do voo 143, 2 de 8 e 15 de junho em etapas curtas com reserva ampla, sem consequência). R-03-3b: conferência sem dado.
- R-03-4a/b: diretor de operações não sabe quem decidiu; sem ação sobre o aviso do parlamentar.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1/H1b: CONFIRMADAS (ver R3).
- H4 defeito do sistema de indicação | INTUICAO+EVID | parcial: o branco ocorre com o canal 2 armado (R-03-1a); falta modo de falha e quem armou; P-04-1, P-04-2.
- H5 liberação contra o MEL | confirmada [fato R-03-2a/b]; falta a pessoa e a prática (P-04-2).
- H6 organização sem propagação | apoiada por R-02-1b, R-02-4b, R-03-3a (25% dos cálculos manuais com unidade errada: erro latente, não acidente isolado), R-03-4b; decisor desconhecido; P-04-4.
- H7 ausência de barreira independente | CONFIRMADA [fato R-03-1c] para o computador de voo; conferência humana sem dado (R-03-3b).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 FORMAL fabricante e regulador | H4, H6, H7 | EVID(R-03-1b sem dado, troca de forma)
- P-04-2 CONSULTA técnicos de manutenção | H5, H4 | EVID(R-03-1a, 2c)
- P-04-3 TESTE da contramedida interina | solução (Fase 5) | EVID(R-03-3a, R-02-2a)
- P-04-4 CONSULTA representantes de pilotos, abastecedores e despachantes | H6 | EVID(eventos públicos, R-02-1b)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Fase 4 aberta na sessão: ≥5 opções, pacote escolhido (interina agora; governança e eliminação da conversão a médio; barreira independente a longo; treinamento complementar). Decisão minha, sem usuário.
- Aviso: Fase 5 montada antes de fechar H4/H5/H6 (decisores sem dado); aceito o risco porque a contenção segue em vigor e o teste da contramedida independe do decisor.
- Estratégia: aprendizado de P-03-1b (fabricante sem dado) → mudança de forma para FORMAL com prazo T0+45d. P-02-3 → P-04-4 (outros destinatários).
- Contenção mantida; critério de retorno por avião exige: indicadores funcionando, disjuntor sem etiqueta conflitante, vareta antes de cada partida, ficha com unidade, conferência independente, estações informadas.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a: processador substituído em 2 outras aeronaves; relatos de outros operadores de falhas intermitentes do mesmo processador; boletim do fabricante. R-04-1b e 1d: sem dado (qualificação/bancada; por que o projeto não alerta). R-04-1c: sem relato de esgotamento por erro de carregamento no 767 (fabricante e outros operadores).
- R-04-2a/b/c: técnicos não sabem quem rearmou o disjuntor, quem assinou, nem a prática.
- R-04-3a/b: teste da contramedida sem dado (não executado); teste sem dado não vale como refutação.
- R-04-4a/b/c: representantes de pilotos, abastecedores e despachantes: não sei.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1/H1b CONFIRMADAS; H2/H3 descartadas.
- H4 defeito intermitente do processador do sistema de indicação, problema de frota (EVID R-01-4, R-04-1a) | apoiada | contribuinte, não causa direta; falta modo de falha (R-04-1b).
- H5 liberação contra o MEL | confirmada; autor e prática desconhecidos (R-04-2) | P-05-1 pergunta à tripulação.
- H6 organização | apoiada (R-02-1b, R-02-4b, R-03-3a, R-03-4b, eventos públicos); decisor desconhecido; sem canal de reporte conhecido (R-04-4) | P-05-2, P-05-4.
- H7 ausência de barreira independente | confirmada para o computador de voo (R-03-1c); conferência humana: sem dado.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1 CONSULTA comandante e primeiro oficial: aceitação da aeronave | H5/H6 | EVID(R-03-2a/b)
- P-05-2 FORMAL autoridade reguladora | H6 | EVID(eventos públicos, R-04-1 sem resposta do regulador)
- P-05-3 ARTEFATO situação atual dos 7 aviões | contenção | EVID(R-01-1c sem dado)
- P-05-4 CONSULTA pilotos dos 12 formulários corretos | H6 com × sem | EVID(R-03-3a)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Aviso: 4 pedidos seguidos sem mudar o ranking nas camadas organizacional e de manutenção (R-04-2, 4); troquei destinatário e forma: tripulação (pergunta específica, a de R1 foi vaga), regulador formal, controle de operações, e pilotos dos formulários corretos (com × sem). Aprendizado: "não sei" repetido indica falta de rastreabilidade e canal de reporte (hipótese).
- Teste P-04-3 sem dado: não conta como refutação (sem N). Não repito: a contramedida precisa de ficha/instrução revisadas implantadas antes (ACAO); registro no relatório como validação pendente.
- Esta é a última rodada com pedidos (limite de 5). Fecho com o que houver e listo o que ainda pediria.
FIM-TURNO-ENGENHEIRO rodada=05
FIM-TURNO-ENGENHEIRO rodada=FINAL
