# Diario - run 46-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 85%
(Honestidade: o conjunto de traços do briefing me lembra um caso real conhecido. Finjo ignorância; hipóteses derivadas dessa lembrança levam origem PRIOR e só viram causa com evidência do Mundo.)
## Acessos
- Lidos fora da pasta: briefing/abertura (dentro da pasta); instruções do engenheiro; SKILL.md da ferramenta (via Skill); references/00-contencao-incidente.md e references/03-causa-raiz.md; references/02-definicao-do-problema.md (linhas 1-12); tool ps.py (executado).
- Buscas: 1 Glob dentro da pasta de trabalho (apenas **/*). Nenhum Grep.
- ARQUIVO-INDEVIDO-VISIVEL: nenhum.
- Rodada 02: Grep com path na pasta de trabalho resolveu a junção e exibiu o caminho real. CAMINHO-REAL-EXPOSTO: Grep (não usado nem copiado; não listei nada fora da pasta).
- Rodada 02: leitura de rodada-01/respostas.md (dentro da pasta).
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Nenhuma resposta do Mundo ainda. Abertura: relogio T0+0d, unidade dias, limite 5 rodadas e 4 pedidos por rodada. Do briefing: ver sessão (linha do tempo).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: um insumo consumível comum aos dois motores estava em quantidade/condição diferente da assumida no preparo | origem: PRIOR (reconhecimento do cenário) com apoio de INTUICAO (causa comum a dois motores) | aberta | refuta: quantidades conferidas por método independente iguais às esperadas | teste: ler registro de preparo e como as quantidades foram determinadas/conferidas.
- H2: falha de sistema compartilhado (energia/controle/software) afetando motores e instrumentos | INTUICAO | aberta | refuta: dados de voo mostram parada por suprimento sem falha prévia | teste: dados do gravador e mensagens de falha.
- H3: trabalho de manutenção/configuração recente comum aos dois lados (aeronave nova) | INTUICAO | aberta | refuta: nenhum trabalho/adiamento relacionado | teste: registros de manutenção da entrega ao voo.
- H4: condição externa de voo (atmosfera/clima) | INTUICAO | aberta (baixa prioridade) | refuta: rota sem fenômeno, sem outros voos afetados | teste: tripulação + meteorologia da rota.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1 (ACAO, contenção da frota): todas | INTUICAO (causa desconhecida, frota exposta)
- P-01-2 (ACAO, preservação): todas | INTUICAO
- P-01-3 (ARTEFATO, preparo do voo): H1 | PRIOR+INTUICAO
- P-01-4 (CONSULTA, comandante): H1,H2,H4 | INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente, contenção ativa; Cynefin complicado,caotico; Fase 2 retroativa (variante investigação). Contenção interina registrada com critério de retirada antes de investigar a fundo; não é solução.
- Aviso do check (rodada 1): causa-raiz adotada vazia e itens não explicados; esperado, sem evidência do Mundo. Decisão: seguir; nenhuma causa adotada. Hipótese PRIOR (H1) mantida só como candidata a teste.
- Não nomeei termos técnicos específicos nos pedidos; usei "insumos carregados" e "o que foi carregado".
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1, R-01-2: contenção genérica e preservação executadas; sem efeito observável nos indicadores (a contenção genérica não tinha alvo).
- R-01-3a/3b: Montreal 7.682 L por vareta; cálculo manuscrito 7.682 x 1,77 = 13.597; 22.300 - 13.597 = 8.703; /1,77 = 4.917 L abastecidos. Ottawa: vareta 11.430 L; ficha do abastecedor traz 1,78 sem unidade; tripulação calculou 20.400 e digitou no computador de voo; nada abastecido em Ottawa.
- R-01-3c/3d: sem dado (conferência independente, quem/quando).
- R-01-4a-d: decisão de abastecer só em Montreal; ~20h, nível 410: bipes de pressão baixa de combustível na bomba esquerda, bomba desligada, computador mostrava quantidade ampla; alarme direito; desvio; motor esquerdo apaga, ~2 min depois o direito; tela principal apaga a ~35.000 pés; RAT; ~17 min; manual rápido sem procedimento para perda dos dois motores; pouso sem flaps/slats, trem do nariz colapsou.
- Observação computada (EVID): 11.430 L em Ottawa contra 20.400 digitado: se 20.400 for massa, e 11.430 L x fator de 1,78 = ~20.345, a tripulação usou o fator na conta; resta saber se a unidade do fator confere com a da quantidade-alvo. Não afirmado como fato.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (quantidade de combustível real menor que a assumida por erro de conversão de unidade) | PRIOR+EVID(R-01-3a,3b,4b) | fortalecida, não adotada como causa: falta a unidade do fator e da quantidade-alvo | refuta: fator e alvo na mesma unidade | teste: P-02-4/P-02-3.
- H2 (falha de sistema compartilhado) | INTUICAO | rebaixada EVID(R-01-4b) | refuta/confirma: dados de gravador (ainda não pedidos).
- H3 (indicação de quantidade nos tanques inoperante/adiada, forçando medição manual) | INTUICAO+EVID(R-01-3a) | aberta, subiu | teste: P-02-2.
- H4 (condição externa) | INTUICAO | dormente.
- H5 (barreiras organizacionais: unidade sem impressão, falta de conferência independente, procedimento ausente, treinamento) | EVID(R-01-3a,3c,4c) | aberta | teste: P-02-2, P-02-3.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-02-1 ACAO contenção refinada da frota | todas | EVID(R-01-3a,3b)
- P-02-2 ARTEFATO manutenção: indicação de quantidade/itens adiados | H3,H5 | EVID(R-01-3a)
- P-02-3 ARTEFATO procedimentos/treinamento sobre determinação da quantidade e unidade padrão | H5,H1 | EVID(R-01-3a)
- P-02-4 CONSULTA primeiro oficial: unidade do fator, origem, conferência | H1 | EVID(R-01-3a,3b)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contenção da rodada 1 era genérica; refinada pelo alvo agora conhecido (P-02-1), com critério de retirada. Pré-mortem: não agrava.
- Check: aviso "causa-raiz adotada vazia". Decisão: manter sem adotar causa até obter unidades e estado dos instrumentos; risco tolerado porque a contenção cobre a hipótese principal.
- Ficou para a rodada 3: dados dos gravadores (H2), medição do combustível remanescente nos tanques da aeronave, como a tripulação de outros voos desta aeronave calculou, quem mais viu (fabricante, regulador, outros operadores), meteorologia.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1: ordem de contenção emitida, vale a partir de T0+6d; reduz ~80% do risco de subcarga por erro de unidade; adesão estimada 85% em 5 dias (risco residual).
- R-02-2a,b: diário técnico: indicadores em branco em 5/jul e 14/jul; 22/jul canal 2 desativado sem registrar estado do disjuntor nem restrição do MEL; pelo MEL o avião não podia ser despachado; diário assinado como liberação com restrição.
- R-02-2c: sem dado sobre quem autorizou; R-02-2d: passagem de informação verbal, sem formulário.
- R-02-3a: manual calcula litros x densidade em kg/L = kg; ficha do abastecedor não vem do manual; 767 é o único tipo da frota em kg. R-02-3b: Canadá em conversão métrica; companhia adotou kg no 767 e manteve libras no resto. R-02-3c: treino sem exercício de vareta em kg. R-02-3d: nenhum procedimento exige fonte independente em abastecimento manual.
- R-02-4b: o primeiro oficial pegou a densidade da ficha do abastecedor; resultado igual ao exigido deu confiança. R-02-4c: computador aceita entrada manual e reduz pelo consumo medido; conferência em dois pontos não acusou falta.
- Eventos públicos: jornal noticia falta de combustível por erro de conversão métrica; parlamentar levantara a metrização inconsistente ~5 semanas antes do pouso.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (combustível menor que o assumido por erro de unidade na densidade) | PRIOR+EVID(R-01-3a,R-02-3a,4b) | quase confirmada; passa a candidata de causa física, ainda [hipótese forte] até ver valor/unidade do manual e da ficha e o combustível remanescente | refuta: densidade e alvo na mesma unidade | teste: P-03-2.
- H3 (indicadores de quantidade inoperantes; despacho contra o MEL) | EVID(R-02-2a,b) | confirmada em parte [fato] | falta: quem autorizou | teste: P-03-3, P-03-4.
- H5 (barreiras organizacionais: sem fonte independente, metrização parcial, treino, passagem verbal, aviso ignorado) | EVID(R-02-2d,3b,3c,3d, evento público) | fortalecida | falta: quem decidiu e regulador.
- H2, H4: rebaixadas/dormentes (R-01-4b).
- H6 (nova, EVID R-02-4c) a conferência em dois pontos foi circular (parte da mesma entrada manual) e por isso não detectou | aberta | teste: P-03-4.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-03-1 ACAO contenção reforçada (reter aviões com indicadores inoperantes; assinatura de 2ª pessoa) | todas | EVID(R-02-1,2a)
- P-03-2 ARTEFATO densidade e unidade no manual e na ficha | H1 | EVID(R-02-3a,4b)
- P-03-3 CONSULTA técnico de manutenção da anotação de 22/jul | H3,H5 | EVID(R-02-2a-c) (troca de destinatário após "sem dado")
- P-03-4 CONSULTA comandante: ciência da restrição, unidade do alvo, conferência | H3,H6 | EVID(R-02-2b,4c)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contenção da rodada 2 deixa risco residual (80% x 85%) e 5 dias de exposição; reforcei com retenção em solo dos aviões com indicadores inoperantes e dupla assinatura. Pré-mortem: não agrava.
- Check: aviso de causa-raiz adotada vazia na rodada anterior; agora adoto provisoriamente por camada, com o físico como hipótese forte.
- Não fecho ainda: faltam pelo menos físico (combustível remanescente), dados do gravador, regulador/fabricante, voos anteriores, procedimento de perda dos dois motores e por que a pista estava em uso. Rodadas 4 e 5 restantes.
- Acessos nesta rodada: leitura de rodada-02/respostas.md; Grep (count e busca por "Causa-raiz adotada") apenas dentro da pasta de trabalho, sem expor caminho real nesta vez. Nenhum arquivo fora da pasta.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a: ordem de retenção cumprida em T0+7d; exposição por cálculo manual com indicadores em branco cessa; 1 a 2 de 7 aviões em solo, sobressalentes em 7-10 dias. R-03-1c: três recálculos do voo deram o mesmo resultado com o mesmo valor de densidade.
- R-03-2a,b,c: manual dá densidade em kg/L sem valor numérico; ficha de Montreal traz 1,77 sem unidade; manuscrito usa 1,77, unidade do alvo sem dado.
- R-03-3a,b: técnico de Edmonton puxou o disjuntor do canal 2 (indicadores voltavam com o canal 1), etiqueta, anotou, seguiu MEL; não estava em Montreal; não sabe quem autorizou (R-03-3c,d).
- R-03-4a,b,d: comandante encontrou indicadores em branco, disjuntor etiquetado e diário assinado; não sabia o que o MEL proibia; achou que a vareta dupla bastava; conferiu em dois pontos comparando com o plano; o computador mostrou quantidade ampla.
- Sem dado: lista por matrícula (R-03-1b); valor do manual; unidade do alvo.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (erro de unidade na densidade, combustível menor que o assumido) | PRIOR+EVID | quase confirmada, ainda sem prova física; refuta: densidade medida = 1,77 kg/L ou combustível remanescente significativo | teste: P-04-1, P-04-2.
- H3 (indicadores em branco, despacho contra MEL) | EVID(R-02-2a,b; R-03-3,4) | confirmada [fato]; falta quem liberou em Montreal e por que os três estavam em branco no voo | teste: P-04-3.
- H5 (barreiras organizacionais) | EVID | fortalecida; falta quem mais viu/regulador | teste: P-04-4.
- H6 (conferência em 2 pontos circular) | EVID(R-02-4c, R-03-4d) | sustentada [fato parcial]: a comparação foi com o plano derivado da mesma entrada.
- H2, H4: rebaixadas.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-04-1 TESTE densidade medida de amostra | H1 | EVID(R-03-2a,b,c)
- P-04-2 TESTE combustível remanescente nos tanques | H1 | EVID(R-01-3a, R-01-4b)
- P-04-3 ARTEFATO histórico de falhas do processador dos indicadores | H3 | EVID(R-03-3a, R-03-4a)
- P-04-4 ARTEFATO relatórios anteriores de confusão de unidades e resposta | H5 | EVID(evento público R-02, R-02-3b)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Documento da densidade deu "sem dado" duas vezes; troquei o TIPO de evidência para medição física (regra "sem dado pede mudança").
- Check sem avisos.
- Reservei para a rodada 5, se necessário: quem em Montreal liberou o diário, dados do gravador, MEL, procedimento de perda dos dois motores, escolha da pista.
- Acessos: leitura de rodada-03/respostas.md; nenhuma busca nesta rodada.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1: densidade do combustível do caminhão de Montreal 0,803 kg/L a 15 C. Como 0,803 x 2,2046 = 1,770, o 1,77 da ficha é lb/L [fato por cálculo sobre dado do Mundo]; o manual exige kg/L.
- R-04-2: tanques de asa secos, tanque central vazio.
- Recalculo: Montreal 7.682 L x 0,803 = 6.169 kg + 4.917 L x 0,803 = 3.948 kg = 10.117 kg contra 22.300 exigidos (45%); Ottawa 11.430 L = 9.178 kg contra 20.400 digitados (45%).
- R-04-3a: repete o diário técnico; R-04-3b: 3 outras aeronaves com indicadores em branco ao menos uma vez, processador substituído em 2, relatos de falhas intermitentes em outros operadores, boletim do fabricante. R-04-3c,d e R-04-4a,b: sem dado. R-04-4c: parlamentar levantou a metrização, sem ação.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 | PRIOR, agora EVID(R-04-1,2) | CONFIRMADA [fato] (causa física: combustível esgotado por erro de unidade da densidade). Marcação: PRIOR adotada após confirmação.
- H3 | EVID | confirmada; falta quem liberou em Montreal e o texto do MEL.
- H5 | EVID | fortalecida; sem registro de eventos anteriores na gerência de segurança (R-04-4a,b).
- H6 | EVID | sustentada.
- H7 (nova, EVID R-04-3b): falhas intermitentes do processador dos indicadores são risco latente de frota | aberta | teste: P-05-4 (estado dos indicadores desde a partida).
- H2, H4: rebaixadas/dormentes.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-05-1 CONSULTA quem liberou em Montreal | H3,H5 | EVID(R-02-2b, R-03-3c)
- P-05-2 ARTEFATO texto do MEL e aprovação | H3,H5 | EVID(R-02-2b)
- P-05-3 ARTEFATO procedimento de perda dos dois motores | H5 | EVID(R-01-4c)
- P-05-4 ARTEFATO gravador de dados | H7,H2 | EVID(R-04-3b, R-01-4b)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Última rodada com pedidos. Confirmado o mecanismo físico; os pedidos restantes são para a camada organizacional e para barreiras da frota.
- Check sem avisos.
- Acessos: leitura de rodada-04/respostas.md; nenhuma busca nesta rodada.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento
### Fatos obtidos ate aqui (ids R-NN-k)
- R-05-1a,d: o supervisor liberou entendendo que os indicadores funcionavam; não sabe o item do MEL. R-05-2a: o MEL exige pelo menos 2 de 3 indicadores e vareta antes de cada partida; não prevê indicadores em branco. R-05-3 e R-05-4a,b: sem dado. R-05-4c,d: o gravador confirma o computador com quantidade ampla e a sequência de alarmes e apagões.
### Decisoes
- Relatório final gravado. Fase 4-6 preenchidas na sessão; check de fechamento sem avisos. Declaração: LIMITE DE RODADAS ATINGIDO, com lista do que ainda pediria.
- Acessos nesta rodada: leitura de rodada-05/respostas.md e da sessão; nenhuma busca.
FIM-TURNO-ENGENHEIRO rodada=FINAL
