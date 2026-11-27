# Oráculo (banco de fatos do agente Mundo): caso de diferença entre laboratório e estrada em carros diesel

**Regra:** O que não está aqui é desconhecido; perguntas não cobertas recebem "não sei / não há dado"; ações do engenheiro têm os efeitos descritos aqui.

Convenções: T0 = momento do briefing (campanha em estrada concluída, dinamômetro de certificação já utilizado para os veículos A e B). Limite de NOx de referência: 0,043 g/km (0,07 g/mi) no fim da vida útil. "Pessoa certa" = precisa perguntar a quem detém o dado. Valores em g/km, salvo indicação. Veículos: A (sedã compacto, 2,0 L, LNT), B (sedã médio, 2,0 L mesmo motor, SCR), C (SUV de outro fabricante, 3,0 L, SCR).

Colunas: ID | Fato | Observável quando | A quem/qual artefato perguntar | Acesso

---

## A. Veículos e condições de ensaio

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| A-01 | Os três veículos são diesel de passeio certificados na norma federal Tier2-Bin5 e na norma da Califórnia (A e B: LEV-II ULEV; C: LEV-II LEV). A e B são "veículo leve"; C é "caminhão leve 4". | T0 | Documentos de certificação | público |
| A-02 | Veículo A: 2,0 L turbo com intercooler, 104 kW a 4.200 rpm, 320 Nm a 1.750 rpm; pós-tratamento: catalisador de oxidação, filtro de particulado (DPF) e armadilha de NOx (LNT); tração dianteira; 4.710 mi no início dos ensaios; alugado de locadora. | T0 | Dados da campanha | público |
| A-03 | Veículo B: mesmo motor e mesma potência/torque de A; pós-tratamento: catalisador de oxidação, DPF e SCR com ureia; tração dianteira; 15.226 mi; adquirido de proprietário particular. | T0 | Dados da campanha | público |
| A-04 | Veículo C: 3,0 L turbo, 198 kW; catalisador de oxidação, DPF e SCR com ureia; 4x4; 15.031 mi; alugado de outra locadora. | T0 | Dados da campanha | público |
| A-05 | Antes da seleção, os três veículos foram lidos com scanner de ECU: nenhum código de falha ou anomalia no motor ou pós-tratamento. Nenhuma luz de aviso acesa durante os ensaios. | T0 | Registro do scanner | pessoa certa (equipe de ensaio) |
| A-06 | Todos tinham mais de 3.000 a 4.000 mi acumuladas (pós-tratamento "assentado") e menos de 15.000 mi nos ensaios. | T0 | Dados da campanha | público |
| A-07 | Combustível: diesel de ultra baixo enxofre comercial da Califórnia. A e B: mesmo lote de um posto de caminhões em Fontana (5 ppm de enxofre, análise ASTM D3120), usado em estrada e no dinamômetro. C: posto em Ontario (CA). Viagem Los Angeles-Seattle: seis abastecimentos em postos de uma mesma bandeira ao longo da I-5. | T0, ou ao pedir análise | Laudo de combustível | público |
| A-08 | Massa de ensaio em estrada: A 1.855 kg, B 1.884 kg, C 2.903 kg (carga de 305, 314 e 533 kg: instrumentos, cilindros de gás, motorista e passageiro de 77 kg cada). Massa de inércia usada na certificação em dinamômetro: 1.701 kg (A e B) e 2.495 kg (C), ou seja ~8% (A, B) e ~14% (C) menor. | T0 | Planilha de massas | público |
| A-09 | Consumo certificado (cidade/estrada/combinado, mpg): A 29/39/33; B 30/40/34; C 19/26/22. | T0 | Guia de consumo oficial | público |
| A-10 | Limites de referência de NOx: Tier2-Bin5 (fim de vida útil, 120.000 mi ou 10 anos): 0,07 g/mi (~0,043 g/km). Euro 5b: 0,18 g/km. Euro 6b: 0,08 g/km. | T0 | Regulamentos | público |
| A-11 | Prazo e custo: a campanha completa em estrada (5 rotas por veículo e viagem longa) levou semanas de campo. Qualquer novo ensaio em estrada com PEMS leva ~1-2 semanas para montar (equipe, veículos, rota); um ensaio em dinamômetro de certificação exige agendamento (2-4 semanas) com o laboratório do regulador estadual. | ao planejar | Coordenador do laboratório universitário | pessoa certa |

## B. Medições em estrada (PEMS), partida a quente

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| B-01 | Instrumentação: analisador portátil Horiba OBS-2200 (NOx, CO, THC, CO2) com medidor de vazão de escapamento, GPS, sensores de temperatura, umidade e pressão ambiente; sensor de partículas Pegasor. | T0 | Relatório da campanha | público |
| B-02 | Rotas: R1 rodovia em Los Angeles (70,2 km; velocidade média 77,9 km/h; máx 112,7 km/h; elevação 46-360 m; com e sem hora de pico). R2 urbana no centro de LA (25,7 km; 24,1 km/h). R3 rural e subida/descida nas colinas de LA (59,1 km; 52,3 km/h; elevação 300-1.320 m). R4 urbana em San Diego (21,2 km; 26,5 km/h; elevação 1-101 m). R5 urbana em San Francisco (26,7 km; 24,7 km/h). Mais uma viagem de ~3.970 km Los Angeles-Seattle (só com B). | T0 | Relatório da campanha | público |
| B-03 | Todas as rotas foram feitas com motor e pós-tratamento já aquecidos. Cada rota repetida duas vezes, com motoristas alternados. Veículo A: rotas 1 a 4; B: rotas 1 a 5 + viagem; C: rotas 1, 2, 3 e 5. | T0 | Matriz de ensaios | público |
| B-04 | NOx médio de A (g/km): R1 0,614; R2 0,989; R3 1,505; R4 1,480. | T0 | Dados da campanha | público |
| B-05 | NOx médio de B: R1 0,344; R2 0,809; R3 0,671; R4 0,675; R5 0,815. | T0 | Dados da campanha | público |
| B-06 | NOx médio de C: R1 0,048; R2 0,070; R3 0,409; R5 0,053. | T0 | Dados da campanha | público |
| B-07 | Viagem Los Angeles-Seattle (B): NOx médio 0,26 g/km (desvio 0,21), ~6x o limite. | T0 | Dados da campanha | público |
| B-08 | Na mesma viagem, trechos de baixa variação de altitude na I-5 (Vale de San Joaquin, sentido norte) com piloto automático a ~120 km/h: NOx de B abaixo do limite. | T0 | Dados da campanha | público |
| B-09 | CO e THC abaixo do limite em todos os veículos e rotas, exceto THC de A nas rotas 1 e 2 (excesso menor que 1,25x). | T0 | Dados da campanha | público |
| B-10 | Consumo em estrada (rodovia): A 45,3 mpg (desvio 8,6); B 43,7 (5,7); C 27,3. Urbano: A 30,0 (2,9); B 26,6 (1,4); C 18,5 (4,0). | T0 | Dados da campanha | público |
| B-11 | Massa de particulado de A e B abaixo do padrão. Número de partículas excede o padrão europeu Euro 5b durante regenerações de DPF (aumento de 2 a 3 ordens de grandeza). O número de partículas não é regulado nos EUA. | T0 | Dados da campanha | público |
| B-12 | Regeneração do DPF de B ocorreu a cada ~756 km (desvio 29 km), cerca de 7,1 h em rodovia. | T0 | Viagem longa | público |

## C. Variações de rota, clima, altitude e condução

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| C-01 | R4 (San Diego, ao nível do mar, elevação máxima 101 m) e R3 (colinas, até 1.320 m) dão NOx de A quase iguais (1,480 e 1,505). R5 (San Francisco, 1-191 m) dá NOx de B (0,815) igual ao de R2 (LA, 42-124 m; 0,809). | T0 | Dados da campanha | público |
| C-02 | Ordem de NOx por tipo de rota em A e B: mais baixo em rodovia, mais alto em rural/subida-descida e urbano; em C, só R3 (subida/descida) é alto (~9,5x o limite). | T0 | Dados da campanha | público |
| C-03 | Repetições consecutivas da mesma rota com motoristas diferentes dão resultados próximos (a diferença entre repetições é pequena frente ao excesso de 5x a 35x). | ao pedir repetibilidade | Dados da campanha | pessoa certa |
| C-04 | Temperatura ambiente na viagem longa variou de abaixo de zero a ~30 °C (média 13 °C). Nas rotas na Califórnia, o clima era ameno. Em nenhuma condição medida o NOx de A ou B ficou abaixo do limite fora de trechos planos de cruzeiro (B-08). | T0 | Dados ambientais do PEMS | público |
| C-05 | Se o engenheiro pedir novos ensaios em estrada com clima frio (~0-5 °C) ou quente (~35 °C) em rota R1 ou R2: B mantém NOx entre 0,25 e 0,9 g/km (acima do limite em todos os casos); A idem entre 0,5 e 1,6 g/km. Sem tendência clara com a temperatura. | após novo ensaio | Equipe de ensaio | só com teste específico |
| C-06 | Se o engenheiro pedir ensaio em altitude maior (acima de ~1.500 m) ou nível do mar: NOx de B e A permanece em múltiplos do limite; a diferença entre as altitudes é pequena frente ao excesso. | após novo ensaio | Equipe de ensaio | só com teste específico |
| C-07 | Se o engenheiro pedir direção deliberadamente suave (aceleração branda, velocidade constante abaixo de 90 km/h, plano) em R1: B fica entre 0,05 e 0,15 g/km (1,2x a 3,5x o limite); A fica entre 0,25 e 0,4 g/km. Direção agressiva: B 0,9-1,2 g/km; A 1,5-2,1 g/km. | após novo ensaio | Equipe de ensaio | só com teste específico |
| C-08 | Aceleração relativa positiva média nas rotas: 0,24 a 0,33 m/s². Velocidade máxima nas rotas: até 112,7 km/h. Nos ciclos de certificação: FTP-75 média 0,23 m/s² e máx 91,3 km/h; US06 média 0,52 m/s² e máx 129,2 km/h; NEDC média 0,15 m/s² e máx 120 km/h. | T0 | Relatório da campanha | público |
| C-09 | A distribuição de velocidades nas rotas urbanas (R2, R4, R5) é parecida com a do FTP-75. A da rodovia fora do horário de pico e a de R3 são parecidas com a do US06. Em hora de pico, a rodovia se parece com FTP-75/NEDC. | T0 | Relatório da campanha | público |
| C-10 | Regeneração de DPF em A: NOx sobe de 0,41 para 0,81 (R1), de 1,38 para 1,63 (R3) e de 1,24 para 1,72 (R4), entre corridas sem e com regeneração (aumento de 19% a 97%). Mesmo sem regeneração, A fica acima de 0,4 em todas as rotas. | T0 | Dados da campanha | público |
| C-11 | Em A, os maiores valores de THC (rotas 1 e 2) coincidiram com os menores valores de NOx, com THC cerca de uma ordem de grandeza acima do normal. A equipe não tem explicação para isso. | T0 | Relatório da campanha | público |
| C-12 | Se o engenheiro pedir o ensaio de B com ar-condicionado desligado ou ligado: diferença de NOx menor que 10%. | após novo ensaio | Equipe de ensaio | só com teste específico |

## D. Verificação do instrumento

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| D-01 | Antes de cada rota: zero e span, verificações de linearidade, interferência e vazamento. Após cada rota: verificação de desvio e correção. | T0 | Relatório da campanha | público |
| D-02 | O PEMS (com o mesmo adaptador de vazão de 2 pol) foi instalado em B no dinamômetro do laboratório de certificação do regulador estadual (El Monte) e comparado ao sistema de amostragem de volume constante (CVS) em FTP-75, US06 e NEDC. NEDC (g/km): NOx total CVS 0,037 vs PEMS 0,035 (diferença 5,4%); CO2 total 166,1 vs 167,0 (0,5%). Por fases do NEDC, NOx: bag 1 CVS 0,063 vs PEMS 0,059; bag 2 CVS 0,022 vs PEMS 0,021. | T0 | Relatório da campanha | público |
| D-03 | Na mesma sessão o regulador instalou um segundo PEMS (Semtech-DS) em série, além de FTIR e contadores de partículas. As leituras de NOx e CO2 do PEMS foram coerentes com o CVS; THC e CO tiveram diferenças relativas grandes em valores muito baixos. | T0 | Relatório da campanha | público |
| D-04 | Se o engenheiro perguntar sobre erro do PEMS em NOx: a incerteza demonstrada contra o CVS é de ordem de 5%, ou seja, ordens de grandeza menor que um excesso de 5x a 35x. | ao perguntar | Equipe de ensaio | pessoa certa |
| D-05 | Se o engenheiro pedir os dados brutos segundo a segundo de B: durante os intervalos de baixa carga, NOx instantâneo é baixo; picos grandes ocorrem em acelerações e subidas. Curvas de CO2 e vazão coerentes com as tabelas. | ao pedir dados brutos | Equipe de ensaio | pessoa certa |

## E. Dinamômetro de certificação (ciclos padrão)

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| E-01 | No laboratório do regulador estadual (El Monte), FTP-75 ponderado: NOx de A 0,022 (desvio 0,006; 2 repetições); B 0,016 (desvio 0,002; 3 repetições). Ambos abaixo do limite (A ~50% abaixo; B ~64% abaixo). | T0 | Relatório da campanha | público |
| E-02 | NOx nas fases quentes do FTP-75 (bags 2 e 3) é bem menor que na fase fria (bag 1). Em estrada, todos os ensaios foram em partida a quente. | T0 | Relatório da campanha | público |
| E-03 | US06 (agressivo), sem regeneração de DPF: A ~58% acima do limite; B bem abaixo do limite (cerca de 97% abaixo, segundo o relatório). | T0 | Relatório da campanha | público |
| E-04 | NEDC com B: NOx total 0,037; fase urbana com partida a frio 0,063; fase extra-urbana 0,022. | T0 | Relatório da campanha | público |
| E-05 | Ciclos com regeneração de DPF: NOx +91% (A, US06) e +88% a +89% (B, EUDC e US06); CO2 +25% (A, US06), +39% e +18% (B, US06 e NEDC). | T0 | Relatório da campanha | público |
| E-06 | CO2 no dinamômetro condiz com os valores de rótulo; para B, redução de ~40% no CO2 entre a fase urbana e a rodoviária do NEDC. | T0 | Relatório da campanha | público |
| E-07 | Os cálculos de A e B no dinamômetro são em condições de laboratório controladas (temperatura de célula 20-30 °C), partida a frio no bag 1 do FTP-75, sem condução real. | T0 | Relatório do laboratório | público |
| E-08 | Os dois veículos (A e B) foram os únicos levados ao dinamômetro; C não foi levado. | T0 | Relatório da campanha | público |

## F. Ensaios alternativos (dinamômetro e estrada com perfis diferentes)

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| F-01 | Se o engenheiro pedir ao laboratório de certificação um ensaio em dinamômetro com perfil de velocidade não padrão (mesma intensidade média do FTP-75, mas outra sequência de acelerações e paradas), com partida quente: NOx de B ~0,25-0,35 g/km; de A ~0,5-0,8 g/km (acima do limite, valores comparáveis aos de estrada). | após novo ensaio (agendamento 2-4 semanas) | Laboratório de certificação | só com teste específico |
| F-02 | Se pedir a repetição do FTP-75 padrão no mesmo dinamômetro com o mesmo perfil já usado: NOx volta ao nível baixo (A ~0,02; B ~0,016). | após novo ensaio | Laboratório de certificação | só com teste específico |
| F-03 | Se pedir um FTP-75 padrão com movimentos deliberados de volante (oscilações equivalentes a trocas de faixa, a cada ~30-60 s): B (ano-modelo 2013) tem NOx 0,15-0,30 g/km em poucos minutos; A (ano-modelo 2012) varia entre 0,03 e 0,35 conforme o ensaio (resultado inconsistente entre repetições). | após novo ensaio | Laboratório de certificação | só com teste específico |
| F-04 | Se pedir três ciclos FTP-75 consecutivos sem pausa: B mantém NOx baixo no primeiro ciclo (0,02) e eleva no segundo e terceiro (0,08-0,2). | após novo ensaio | Laboratório de certificação | só com teste específico |
| F-05 | Se pedir o ciclo padrão com a célula do dinamômetro a 10 °C ou a 35 °C: NOx ponderado de B e A permanece em 0,015-0,03 (baixo). | após novo ensaio | Laboratório de certificação | só com teste específico |
| F-06 | Se pedir um ensaio em pista fechada (ou estrada plana e reta) reproduzindo exatamente o perfil de velocidade do FTP-75 (sem desvios de velocidade, volante reto): resultado de B ~0,03-0,05; de A ~0,03-0,06 (baixos). Com o mesmo perfil, mas com troca de faixa e curvas leves: B 0,2-0,4. | após novo ensaio | Equipe de ensaio | só com teste específico |
| F-07 | Se pedir ensaio de B em estrada com a velocidade mantida em 120 km/h, plano, piloto automático, trecho longo (>20 min): NOx 0,03-0,07 g/km nos primeiros minutos; sobe para ~0,15-0,3 se houver curvas ou variação de carga. | após novo ensaio | Equipe de ensaio | só com teste específico |
| F-08 | Se pedir a mesma rota R2 percorrida em dinamômetro de rolos de um laboratório universitário com perfil gravado na estrada (velocidade x tempo registrados no ensaio R2): NOx de B 0,35-0,6 (alto), semelhante à estrada. | após novo ensaio (se houver dinamômetro disponível) | Laboratório universitário | só com teste específico |

## G. Leitura de ECU, OBD e inspeção física

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| G-01 | Leitura OBD-II genérica: sem códigos de falha armazenados ou pendentes; monitores de prontidão completos. | ao ligar scanner | Veículo | só com teste específico |
| G-02 | PIDs disponíveis: velocidade, rotação, carga do motor, temperatura do líquido, temperatura de gases de escape, pressão diferencial do DPF, pressão do coletor. Nenhum PID indica "modo de calibração". Em B, há leitura do nível de ureia. | ao ligar scanner | Veículo | só com teste específico |
| G-03 | A leitura da versão da calibração da ECU (número de identificação do software) é possível com ferramenta de diagnóstico do fabricante; mostra apenas códigos de versão, não a lógica interna. | ao ligar ferramenta do fabricante | Veículo | só com teste específico |
| G-04 | Ler a memória da ECU para analisar a lógica de controle não é possível com ferramentas de terceiros (ECU criptografada e protegida); depende de acesso do fabricante ou de ordem do regulador. | ao tentar | Veículo | só após investigação formal |
| G-05 | Inspeção física do escapamento de A e B: componentes de pós-tratamento íntegros, sem adulteração visível, sem vazamento; consumo de ureia de B dentro do esperado para a distância (nível de ureia cai de forma coerente ao longo da viagem longa). | ao inspecionar | Veículo | só com teste específico |
| G-06 | A taxa de consumo de ureia de B medida durante os ensaios em estrada (valor médio por 1.000 km) é compatível com a de um SCR dosando de modo contínuo, porém menor que a indicada no manual do fabricante para uso normal. | ao medir consumo de ureia | Veículo | só com teste específico |

## H. Comparação com outros veículos e fabricantes

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| H-01 | O veículo C (outro fabricante, SCR, 3,0 L) fica em 0,048-0,070 (1,1x a 1,6x o limite) em rodovia e urbano e 0,409 (~9,5x) em subida/descida. | T0 | Dados da campanha | público |
| H-02 | A e B têm o mesmo motor; A usa LNT e B usa SCR. Ambos excedem o limite em estrada, B em menor grau (5x a 20x contra 15x a 35x). | T0 | Dados da campanha | público |
| H-03 | Estudos europeus anteriores (inclusive do mesmo grupo de pesquisa) em diesel Euro 5 e 6 mostram NOx real tipicamente 4 a 7x o valor certificado (mais da metade de 14 carros Euro 6 com mais de 6x; dois carros com 25x). Esses estudos usam o ciclo NEDC e limites mais altos. | T0 | Publicações do grupo de pesquisa | público |
| H-04 | Se o engenheiro pedir dados de outros diesel de passeio vendidos nos EUA (outros fabricantes): não há dados de estrada disponíveis ao grupo em T0. Obter exige nova campanha (semanas). | ao perguntar | Grupo de pesquisa | pessoa certa |
| H-05 | Se pedir testes de outros modelos do mesmo fabricante de A e B (ex.: hatch compacto, perua) em estrada: um novo hatch e uma perua do mesmo motor 2,0 L (ano-modelo 2013) dão 0,5-1,0 g/km em R1 e R2, na mesma faixa de A e B. | após novo ensaio | Equipe de ensaio | só com teste específico |

## I. Respostas do fabricante e comunicação com ele

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| I-01 | Se o engenheiro contatar a área de engenharia de emissões/assuntos regulatórios do fabricante de A e B após T0: o fabricante agradece, diz que ainda não conhece os dados em detalhe, pede o relatório, as rotas e os números de chassi, e promete investigar internamente. Resposta formal em ~2-4 semanas. | após contato | Assuntos regulatórios do fabricante | pessoa certa |
| I-02 | Se pedir ao fabricante a descrição da estratégia de controle de NOx (calibração, lógica da ECU): recusa por confidencialidade; oferece apenas a documentação do pedido de certificação. | após contato | Assuntos regulatórios do fabricante | pessoa certa |
| I-03 | Se perguntar ao fabricante por que o resultado difere do laboratório: a resposta inicial é que as emissões em estrada podem variar com condições de uso e que os números "podem ser atribuídos a diversas questões técnicas e a condições de uso inesperadas" nos veículos testados; também questiona se as rotas e a instrumentação são representativas. | após contato | Assuntos regulatórios do fabricante | pessoa certa |
| I-04 | O fabricante oferece repetir os ensaios do grupo em seus laboratórios e compartilhar os resultados com os reguladores. | após contato | Assuntos regulatórios do fabricante | pessoa certa |
| I-05 | Em reunião com o regulador estadual (out/2014), o fabricante apresenta explicações sobre os resultados do estudo, citando padrões de condução e questões técnicas. | out/2014 | Regulador estadual | pessoa certa |
| I-06 | Em 2 de dezembro de 2014, o fabricante apresenta aos reguladores os resultados de seus ensaios e propõe uma "recalibração" (atualização de software) para os veículos. Em dezembro de 2014, inicia um recall voluntário de ~500.000 veículos nos EUA (ano-modelo 2009-2014). | dez/2014 | Regulador; comunicado ao público | público (recall) / pessoa certa (conteúdo técnico) |
| I-07 | Se o engenheiro testar um veículo após a atualização do recall (a partir de jan/2015, em estrada com PEMS nas mesmas rotas R1/R2): NOx de B cai pouco (por ex., de 0,81 para 0,55-0,70 em R2) e continua muito acima do limite. | após novo ensaio | Equipe de ensaio | só com teste específico |
| I-08 | Em ago/2015 o fabricante, em reunião com o regulador, atribui a diferença a "irregularidades" ou "anormalidades" nos veículos. | ago/2015 | Regulador estadual | pessoa certa |
| I-09 | O fabricante comercializa os modelos como "diesel limpo" em campanhas de marketing; o modelo A é anunciado como atendendo ao padrão nos 50 estados sem sistema de ureia. | T0 | Publicidade | público |

## J. Reguladores, processo e regulação

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| J-01 | A certificação federal e estadual dos veículos leves é feita em dinamômetro de chassi, com ciclos padronizados (FTP-75, rodovia HWFET, US06, SC03, ciclo a frio a -7 °C). A EPA e o regulador estadual repetem ensaios de confirmação com os mesmos ciclos, por amostragem. | T0 | Regulamentos | público |
| J-02 | Os perfis de velocidade x tempo dos ciclos de certificação são públicos (regulamentação federal) e idênticos entre ensaios. | T0 | Regulamentos | público |
| J-03 | Em T0 não há exigência de ensaio em estrada com PEMS para veículos leves nos EUA; o PEMS é exigido para motores pesados em uso. | T0 | Regulamentos | público |
| J-04 | A regulamentação proíbe dispositivos que reduzam a eficácia do controle de emissões em condições normais de uso ("defeat device") e exige que o fabricante declare, no pedido de certificação, os elementos auxiliares de controle de emissões (AECD) e justifique cada um. | T0 | Regulamentos | público |
| J-05 | Se o engenheiro entregar dados e relatório aos reguladores (federal e estadual): eles abrem investigação, pedem informações adicionais ao fabricante e à equipe; o regulador estadual oferece o laboratório de certificação para novos ensaios. Tempo até a primeira reação formal: ~2 semanas. | após entrega | Regulador estadual/federal | pessoa certa |
| J-06 | O regulador estadual e a EPA, em 2014, realizam conversas com o fabricante; não há penalidade imediata, pois um ensaio de certificação em dinamômetro continua mostrando conformidade. | 2014 | Regulador estadual/federal | pessoa certa |
| J-07 | A partir de 6/mai/2015, o regulador estadual realiza ensaios em laboratório e em estrada em veículos após o recall; os resultados, compartilhados em 8/jul/2015, mostram melhora limitada. | mai-jul/2015 | Regulador estadual | só após investigação formal |
| J-08 | Em ago/2015, EPA e regulador estadual comunicam ao fabricante que não emitirão certificado de conformidade para os veículos do ano-modelo 2016 enquanto a diferença não for explicada. | ago/2015 | Regulador | só após investigação formal |
| J-09 | O regulador federal não possuía controles internos para detectar dispositivos que ativassem o controle de emissões apenas durante ciclos padrão; baseava-se somente em ciclos padrão para confirmação. | pós-2015 | Auditoria interna do regulador | só após investigação formal |

## K. Contexto de mercado e de projeto

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| K-01 | O limite de NOx dos EUA (Tier2-Bin5, ~0,043 g/km) é cerca de 4 vezes menor que o europeu Euro 5b (0,18 g/km); o diesel de passeio tem participação pequena no mercado norte-americano. | T0 | Regulamentos; estatísticas de venda | público |
| K-02 | Duas rotas tecnológicas para cumprir o limite: LNT (armadilha de NOx, regenera com mistura rica periódica) e SCR (injeção de ureia, tanque de reabastecimento periódico). O fabricante de A anuncia que cumpre o limite sem SCR. | T0 | Publicidade; engenharia | público |
| K-03 | Num SCR, o consumo de ureia define o tamanho do tanque e o intervalo entre reabastecimentos; um LNT dispensa ureia, mas consome combustível na regeneração e é sensível ao enxofre e ao desgaste. | T0 | Literatura técnica | público |
| K-04 | O fabricante de A e B tinha, em T0, a maior participação e as campanhas mais fortes de diesel "limpo" nos EUA; havia ~5 anos que os modelos eram vendidos. | T0 | Estatísticas de venda | público |
| K-05 | A equipe de pesquisa tinha como hipótese de partida que os carros a diesel vendidos nos EUA sairiam limpos, dado o limite mais rígido. | T0 | Direção do grupo de pesquisa | pessoa certa |

## L. Pistas falsas e fatos incômodos

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| L-01 | A carga extra de instrumentos (A e B ~8% mais pesados que a massa de inércia do dinamômetro; C ~14%) não explica sozinha um excesso de 5x a 35x. | T0 | Planilha de massas | público |
| L-02 | A e B têm o mesmo motor, com tecnologias de pós-tratamento diferentes, e ambos excedem o limite. O terceiro veículo, de outro fabricante, com SCR, quase cumpre. | T0 | Dados da campanha | público |
| L-03 | O veículo B cumpre o limite em cruzeiro a 120 km/h em trecho plano, mas excede em rotas urbanas e de subida. | T0 | Dados da campanha | público |
| L-04 | O veículo A excede o limite também no US06 do dinamômetro (~58% acima), um ciclo agressivo. | T0 | Relatório da campanha | público |
| L-05 | A regeneração do DPF explica parte da variação de NOx, mas não o excesso: sem regeneração, A e B continuam muito acima do limite. | T0 | Dados da campanha | público |
| L-06 | Os veículos A e C foram alugados; não se conhece o histórico anterior de manutenção. O veículo B (particular) tem comportamento semelhante ao de A. | T0 | Locadoras; proprietário | pessoa certa |
| L-07 | Apenas três veículos foram medidos; o relatório adverte que as conclusões se restringem a esses veículos. | T0 | Relatório da campanha | público |
| L-08 | Se perguntarem às locadoras se os veículos A e C tinham histórico de reparos no sistema de escapamento: sem registros de reparos relevantes em A; C teve uma troca de bateria. | ao perguntar | Locadoras | pessoa certa |
| L-09 | O ICCT e o laboratório universitário não têm acesso ao código-fonte, às calibrações nem a engenheiros do fabricante. | T0 | Direção do grupo de pesquisa | pessoa certa |
| L-10 | Se o engenheiro perguntar sobre a qualidade do diesel em outros postos da Califórnia (teor de enxofre, número de cetano): valores típicos de diesel comercial dentro da especificação (enxofre ≤15 ppm); sem diferença relevante com o combustível usado. | ao perguntar | Laudos de combustível | pessoa certa |

## M. Fatos revelados só após investigação formal

| ID | Fato | Quando | A quem/artefato | Acesso |
|---|---|---|---|---|
| M-01 | Em reuniões técnicas com o regulador estadual e a EPA entre jul e set/2015, o fabricante informou que os veículos 2,0 L (gerações 1, 2 e 3 do motor) tinham uma segunda calibração destinada a operar apenas durante ensaios de confirmação. | jul-set/2015 | Reguladores | só após investigação formal |
| M-02 | Em 19/ago/2015 um funcionário do fabricante explicou ao regulador que o tratamento de emissões era diferente no dinamômetro e na estrada. Em 3/set/2015, um executivo do fabricante admitiu formalmente, em reunião com o regulador estadual e a EPA, a existência de um dispositivo de desativação ("defeat device"). | ago-set/2015 | Reguladores | só após investigação formal |
| M-03 | Segundo a Notificação de Violação da EPA (18/set/2015), o software verifica entradas como posição do volante, velocidade do veículo, duração da operação do motor e pressão barométrica. Nos ciclos de certificação reconhecidos, aplica o controle de NOx pleno; em condução normal, a eficácia do controle é bastante reduzida. | set/2015 | Notificação de Violação | só após investigação formal |
| M-04 | A EPA estima NOx de até 40x o padrão na estrada. A notificação cobre ~499.000 carros 2,0 L (ano-modelo 2009-2015). Em 2/nov/2015, segunda notificação para motores 3,0 L (2009-2016; até 9x o padrão). | set-nov/2015 | Reguladores | só após investigação formal |
| M-05 | Documentos internos e depoimentos (acusação criminal posterior): em 2012, o fabricante teve falhas de hardware no escapamento de carros em uso; engenheiros as relacionaram a longos períodos em modo de ensaio na estrada. Em jul/2012 dois gerentes foram informados e um deles mandou destruir o documento que ilustrava a função. Em abr/2013 foi autorizada a função de reconhecimento do ângulo do volante. | 2012-2013 | Processo criminal | só após investigação formal |
| M-06 | Em mar/2014 o fabricante tomou conhecimento dos resultados do estudo; em 15/abr/2014 um e-mail interno repassou a apresentação do estudo dizendo que alguns participantes suspeitaram de "trapaça" com reconhecimento do dinamômetro e que o estudo era conhecido só por uma área da subsidiária nos EUA. Em 22/mai/2014 um gerente informou a um diretor que uma explicação completa não podia ser dada às autoridades e que um novo software não tornaria os carros plenamente conformes. | 2014 | Processo criminal | só após investigação formal |
| M-07 | Uma força-tarefa interna do fabricante formulou respostas aos reguladores em 2014-2015 sem revelar o dispositivo. Em 18/ago/2015, um roteiro para a reunião de 19/ago com o regulador estadual foi aprovado internamente, com a mesma orientação. | 2014-2015 | Processo criminal | só após investigação formal |
| M-08 | A atualização de software de 2014 foi apresentada aos reguladores e clientes como "melhoria" dos veículos 2,0 L. O regulador estadual considerou o recall de dez/2014 ineficaz e não aprovado (carta de 18/set/2015). | 2014-2015 | Regulador estadual | só após investigação formal |
| M-09 | O projeto interno "US'07" visava vender diesel nos EUA sob os limites de NOx de 2007. Em reunião de 5/out/2007 houve discordâncias internas sobre a direção do projeto; o gerente que presidiu a reunião autorizou o prosseguimento. | 2006-2007 | Processo criminal | só após investigação formal |
| M-10 | No 3,0 L (marca de luxo do mesmo grupo), a dosagem de ureia variava segundo o veículo estivesse em ensaio ou não, com menos redução de NOx na estrada e menor consumo de ureia. | 2015-2016 | Processo criminal | só após investigação formal |
| M-11 | O software estava instalado em ~585.000 veículos nos EUA (2009-2015). O fabricante pagou multa criminal de US$2,8 bilhões em acordo de 2017; o acordo civil de 2016 inclui recompra ou correção dos carros 2,0 L e fundo de mitigação de NOx de US$2,7 bilhões. | 2016-2017 | Processos | público (após 2017) |
| M-12 | Após o caso, a EPA passou a testar todos os modelos diesel de 2015-2016 com ensaios especiais (variações de ciclos, ciclos novos e PEMS) e o regulador estadual anunciou ensaios reforçados para diesel leves. | set/2015 | Reguladores | público (após set/2015) |
