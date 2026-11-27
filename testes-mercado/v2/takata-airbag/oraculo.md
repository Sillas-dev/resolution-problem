# Oráculo: banco de fatos (agente Mundo)

**Regra: o que não está aqui é desconhecido; perguntas não cobertas recebem "não sei / não há dado"; ações tomadas pelo engenheiro têm os efeitos descritos aqui.**

Convenções
- T0 = 11 de junho de 2014: a agência reguladora de segurança veicular abre uma avaliação preliminar (PE14-016) sobre seis rupturas de inflador (dispositivo gerador de gás do airbag) de passageiro, ocorridas entre ago/2013 e mai/2014, e na véspera (10/jun) houve uma teleconferência entre a agência, o fornecedor do inflador e as montadoras afetadas. O engenheiro é da área de segurança e qualidade de uma montadora cliente do fornecedor, com poder de pedir peças, análises e documentos ao fornecedor (como qualquer cliente faria) e de recomendar ações de frota à gestão. Dia 0 = 11/jun/2014. T0+n d = n dias depois.
- Acesso: **público** (qualquer pessoa informada sabe); **pessoa certa** (só a pessoa/função indicada, se perguntada diretamente; resposta em 0 a 2 dias); **teste** (só aparece depois que o engenheiro pede a análise/ensaio/coleta específica; o prazo está em "Quando" e na seção J); **formal** (documento do fornecedor ou da montadora obtido por pedido formal; 3 a 10 dias); **investigação formal** (auditoria de dados brutos ou de documentos históricos, só com pedido formal e cooperação do fornecedor; 15 a 30 dias).
- Funções disponíveis para consulta: engenheiro de qualidade do fornecedor; laboratório do fornecedor; laboratório independente de materiais energéticos (instituto europeu); analista de garantia e campo da própria montadora; engenheiro de projeto de veículo (térmico/cabine); arquivo de campanhas anteriores da montadora; investigador da agência reguladora; gestão (segurança de produto); departamento jurídico da montadora.
- O Mundo responde só o que foi perguntado. Respostas de pessoas são curtas e na voz de quem as dá. Termos técnicos do fornecedor: "inflador" = gerador de gás; "2004" = propelente principal em pastilhas (wafers) ou tabletes; "3110" = propelente de reforço (booster); "PSPI/PSPI-L/SPI" = tipos de inflador de passageiro; "batwing" = formato de propelente do inflador de motorista.
- Relógio dos testes: seção J (prazos por ação). Prazo máximo da fase de testes: T0+30d. Eventos posteriores entram como públicos na seção L.
- Os números de ensaio são do programa de coleta de peças iniciado em 10/jun/2014 (Flórida, Havaí, Porto Rico, Ilhas Virgens Americanas) e do arquivo de testes que o fornecedor e a montadora já tinham de 2012 a T0.

---

## A. Incidentes, histórico e escopo (situação em T0)

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| A-01 | Seis rupturas de inflador de passageiro foram notificadas entre ago/2013 e mai/2014: três por queixas de proprietários à agência e três informadas pelo fornecedor em mai/2014. Todas em veículos que passaram a vida útil na Flórida ou em Porto Rico. | T0 | Agência; fornecedor | público |
| A-02 | Nos seis eventos, fragmentos metálicos atravessaram o tecido do airbag e causaram ferimentos (lacerações de face e pescoço) em ocupantes do banco do passageiro dianteiro; nenhum morreu. | T0 | Agência; fornecedor | público |
| A-03 | Os seis veículos têm de 10 a 13 anos, são de pelo menos quatro montadoras diferentes (anos-modelo 2001 a 2004), e os inflatores foram fabricados em pelo menos três anos de produção diferentes. | T0+1d | Analista de garantia; fornecedor | pessoa certa |
| A-04 | Nenhum dos seis veículos pertence às populações já tratadas em campanhas anteriores sobre o mesmo tipo de componente. Os números de série dos inflatores dos seis eventos não estão nas listas de lotes de campanhas anteriores. | T0+1d | Arquivo de campanhas; analista de garantia | pessoa certa |
| A-05 | Em nov/2008 uma montadora iniciou a primeira campanha por ruptura de inflador de motorista (3.940 veículos de 2001, inflatores fabricados num período de 6 semanas no outono de 2000). A explicação do fornecedor era manuseio incorreto do propelente numa fábrica. | T0 | Arquivo de campanhas; público | público |
| A-06 | As campanhas de motorista foram ampliadas seis vezes entre 2009 e 2011 (acima de 1 milhão de veículos em 2011). A explicação do fornecedor mudou para uma prensa específica (Moses Lake, EUA) usada de jun/2000 a out/2001 para fazer o propelente em formato "batwing". | T0 | Arquivo de campanhas; público | público |
| A-07 | Duas mortes de motoristas nos EUA por ruptura de inflador de motorista (maio e dez/2009), ambas em veículos de 2001 e 2002 já ou depois incluídos nas campanhas da prensa. Não há morte conhecida por ruptura de inflador de passageiro. | T0 | Arquivo de campanhas; público | público |
| A-08 | Em out/2011 houve uma ruptura de inflador de passageiro numa sucata no Japão e, em nov/2011, uma em Porto Rico, confirmada em fev/2012. A montadora passou a coletar exemplares de inflador de passageiro de veículos que considerava em risco. | T0 | Arquivo de campanhas; analista de garantia | pessoa certa |
| A-09 | Em abr/2013 o fornecedor declarou defeito em inflatores de passageiro de 2001 e 2002 por dois problemas de produção: uma função de rejeição automática de pastilhas mal prensadas que teria sido desligada ou falhou até ser instalado um intertravamento em set/2002, e propelente fabricado em Monclova (México) no mesmo período que pode ter sido exposto à umidade antes do uso. Cinco montadoras fizeram campanhas nacionais. Naquele momento havia seis rupturas de passageiro nos EUA (quatro em Porto Rico, uma na Flórida e uma em Maryland em carro que viveu na Flórida). | T0 | Arquivo de campanhas; público | público |
| A-10 | As campanhas de 2013 cobriam veículos de 2001 a 2003. As seis rupturas de ago/2013 a mai/2014 incluem veículos fora desse intervalo de anos ou de lotes. | T0+1d | Arquivo de campanhas | pessoa certa |
| A-11 | A montadora do engenheiro tem cerca de 2,0 milhões de veículos nos EUA com inflador de passageiro do fornecedor (anos-modelo 2001 a 2008). Cerca de 190 mil estão em Flórida, Havaí, Porto Rico e Ilhas Virgens; cerca de 260 mil em Texas, Louisiana, Mississippi, Alabama e Geórgia; o restante em outros estados. | T0 | Analista de frota | pessoa certa |
| A-12 | Na teleconferência de 10/jun, a agência, o fornecedor e as montadoras combinaram iniciar coleta de peças na Flórida, Havaí, Porto Rico e Ilhas Virgens para verificar a ligação aparente com exposição prolongada a calor e umidade e produzir dados para decisões futuras. | T0 | Agência; fornecedor | público |
| A-13 | O fornecedor estima, em T0, ter fornecido cerca de 20% do mercado de airbags e ter fábricas nos EUA, México, Alemanha e Ásia. | T0 | Fornecedor | público |
| A-14 | Os inflatores de passageiro das seis rupturas e os de motorista das campanhas anteriores usam o mesmo propelente principal (identificado pelo fornecedor como "2004"), em formatos diferentes: pastilhas (passageiro) e batwing (motorista). | T0+2d | Engenheiro do fornecedor | pessoa certa |
| A-15 | O propelente principal do fornecedor é à base de nitrato de amônio estabilizado em fase (PSAN), com 10% em massa de nitrato de potássio, mais nitrato de estrôncio, sal de tetrazol e argila. Concorrentes usam outras químicas (por exemplo, nitrato de guanidina) em seus inflatores. | T0+1d | Engenheiro do fornecedor | pessoa certa |
| A-16 | A estimativa do analista de garantia é de cerca de 4 eventos por ano na frota da montadora na situação atual, com 60% a 65% nos quatro locais de coleta, e tendência de crescimento de 30% a 50% ao ano com o envelhecimento da frota. | T0+2d | Analista de garantia | pessoa certa |

## B. Dados de campo por região, idade, plataforma e lote

Programa de coleta de peças a partir de 10/jun/2014 (Flórida, Havaí, Porto Rico, Ilhas Virgens). Cada peça recebida passa por ensaio balístico em tanque no laboratório do fornecedor (anomalia = pico de pressão da câmara acima de 80 MPa ou ruptura do corpo; pico normal em torno de 40 MPa). Contagens acumuladas disponíveis em T0+25d, salvo indicação.

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| B-01 | Recebidos e testados 1.640 inflatores de passageiro dos quatro locais; 24 tiveram anomalia de pressão (1,5%), dos quais 9 romperam o corpo do inflador no tanque. | T0+25d | Laboratório do fornecedor | teste (coleta + tanque) |
| B-02 | Por local: Flórida 15 em 1.020 (1,5%); Porto Rico 8 em 310 (2,6%); Havaí 1 em 230 (0,4%); Ilhas Virgens 0 em 80. | T0+25d | Laboratório do fornecedor | teste |
| B-03 | Dentro da Flórida: sul (Miami-Dade, Broward, Palm Beach, Monroe) 12 em 410 (2,9%); região de Tampa e centro 3 em 360 (0,8%); norte e Panhandle 0 em 250. | T0+25d | Laboratório do fornecedor | teste |
| B-04 | Por idade do inflador no momento do ensaio: 6 a 8 anos 0 em 180; 9 a 10 anos 2 em 330 (0,6%); 11 a 12 anos 9 em 620 (1,5%); 13 anos ou mais 13 em 510 (2,5%). | T0+25d | Laboratório do fornecedor | teste |
| B-05 | Por plataforma de veículo (o mesmo tipo de inflador em modelos de veículo diferentes): plataforma A 16 em 520 (3,1%); B 4 em 360 (1,1%); C 3 em 410 (0,7%); D 1 em 350 (0,3%). | T0+25d | Laboratório do fornecedor | teste |
| B-06 | Grupo de controle de mesmo tipo, mesmos anos-modelo e idade média de 12,1 anos retirado em Michigan, Minnesota, Ohio e Colorado: 420 inflatores ensaiados, 0 anomalias. | T0+25d | Laboratório do fornecedor | teste (pedir coleta de controle) |
| B-07 | Amostra intermediária de 300 inflatores do mesmo tipo de Arizona, Tennessee e Carolina do Norte: 1 anomalia (0,3%). | T0+28d | Laboratório do fornecedor | teste (pedir coleta ampliada) |
| B-08 | Amostra de Texas, Louisiana, Mississippi, Alabama e Geórgia (400 inflatores): 6 anomalias (1,5%), 5 delas no litoral e na região de Houston. | T0+28d | Laboratório do fornecedor | teste (pedir coleta ampliada) |
| B-09 | Em Flórida e Porto Rico, o ensaio de 600 inflatores de veículos mais novos (anos-modelo 2006 a 2008, 6 a 8 anos de idade) deu 0 anomalias. Nenhuma anomalia ocorreu em inflador com menos de 9 anos. | T0+25d | Laboratório do fornecedor | teste |
| B-10 | Inflatores de motorista (formato batwing) de Flórida, Porto Rico e Havaí: 540 ensaiados, 0 rupturas; 3 (0,6%) com pico de pressão pelo menos 15% acima da mediana do lote novo. | T0+25d | Laboratório do fornecedor | teste |
| B-11 | Das 24 anomalias de passageiro, 19 têm data de lote conhecida, distribuídas por lotes de propelente pressados em anos de produção diferentes (2001 a 2004); 5 têm data de lote desconhecida. Nenhum lote de propelente concentra mais de 4 das 24. | T0+25d | Laboratório do fornecedor; rastreabilidade | teste |
| B-12 | Os inflatores ensaiados vêm de pelo menos duas plantas de montagem (EUA e México); a razão de anomalias é semelhante entre as duas dentro de cada região de coleta. | T0+25d | Fornecedor | teste |
| B-13 | A rastreabilidade do fornecedor (data de prensagem do propelente) existe para 91% das peças recolhidas; 9% não têm registro de lote de propelente. | T0+10d | Engenheiro de qualidade do fornecedor | pessoa certa |
| B-14 | Dentro da mesma plataforma e região, há inflatores com anomalia e inflatores sem anomalia de mesma idade e mesmo lote de montagem. | T0+25d | Laboratório do fornecedor | teste |
| B-15 | Nas rupturas ocorridas em acidentes de campo, as seis colisões foram de severidade baixa a moderada (velocidades estimadas entre 25 e 55 km/h) e o airbag disparou como esperado pelo módulo de controle. | T0+2d | Analista de garantia; agência | pessoa certa |
| B-16 | O fornecedor apresenta seu banco acumulado de ensaios de retorno desde 2012 (cerca de 9.000 inflatores de passageiro de todos os tipos, em sua maioria de regiões quentes), agrupado em quatro zonas climáticas definidas pela umidade absoluta média máxima do estado do local de atendimento. Taxa de anomalia por zona, da mais úmida à mais fria: cerca de 0,5%; 0,05%; 0,03%; 0%. Cerca de 80% das anomalias ocorrem na zona mais úmida. | T0+28d | Engenheiro de qualidade do fornecedor | formal |

## C. Inspeção física e desmontagem das peças recolhidas

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| C-01 | Os corpos de aço dos inflatores que romperam em campo e no tanque apresentam fratura dúctil de sobrecarga, com expansão local e fragmentação; não há estrias de fadiga, corrosão por tensão nem falhas de solda na origem da fratura. | T0+10d | Laboratório de materiais do fornecedor | teste (pedir fractografia) |
| C-02 | A análise por elementos finitos e os ensaios de pressão do corpo mostram resistência dentro do projeto; os corpos que romperam o fizeram sob pressão de câmara bem acima da pressão máxima normal de operação. | T0+10d | Laboratório do fornecedor | teste |
| C-03 | Nas peças desmontadas, o diâmetro externo das pastilhas de propelente principal (especificação de fabricação 28,5 mm, +0,2 / −0,0 mm) é, em média, 28,62 mm nos 420 inflatores de controle, 28,78 mm nos 1.616 de região quente e úmida sem anomalia e 29,31 mm nas 24 peças com anomalia (máximo 29,7 mm). | T0+10d | Laboratório do fornecedor | teste (desmontagem e paquímetro) |
| C-04 | Em alguns inflatores com pastilhas aumentadas, as pastilhas estão fundidas entre si ou em contato direto, sem folga visível entre elas. | T0+10d | Laboratório do fornecedor | teste |
| C-05 | A tomografia computadorizada (CT) de inflatores inteiros mede o diâmetro das pastilhas sem desmontar; a correlação entre diâmetro por CT e por paquímetro é 0,95. A CT permite selecionar peças de maior risco antes do ensaio balístico. | T0+14d | Laboratório do fornecedor | teste (pedir CT) |
| C-06 | A densidade geométrica (envelope) das pastilhas cai de cerca de 1,66 g/cm³ (novas) para cerca de 1,57 g/cm³ nas de diâmetro 29,3 mm; a densidade por picnometria de gás permanece em cerca de 1,71 g/cm³. | T0+14d | Laboratório do fornecedor | teste |
| C-07 | O teor de umidade do propelente principal ("2004") nas peças de controle é de 0,08% a 0,12% em massa (limite de fabricação 0,05% a 0,12% conforme o ano de produção); nas peças de região quente e úmida sem anomalia 0,12% a 0,20%; nas com anomalia 0,20% a 0,35%. | T0+10d | Laboratório do fornecedor | teste (Karl Fischer) |
| C-08 | O teor de umidade do propelente de reforço ("3110") nas peças de controle é de 0,6% a 1,0% em massa; nas de região quente e úmida de 1,8% a 3,2%. | T0+10d | Laboratório do fornecedor | teste |
| C-09 | O teor de umidade dos propelentes aumenta com a idade do inflador e é maior em Flórida e Porto Rico que no controle; nas peças de 6 a 8 anos está dentro da especificação. | T0+10d | Laboratório do fornecedor | teste |
| C-10 | Teste de vazamento por hélio (o mesmo de controle de produção) repetido em 50 inflatores de uma série retornada: 3 excedem o vazamento máximo da especificação de fabricação. Todos haviam passado no teste na fábrica. | T0+14d | Laboratório do fornecedor | teste (pedir repetição do teste) |
| C-11 | O inflador de passageiro tem três caminhos de entrada de ar úmido identificados em ensaio: o anel de vedação (O-ring) do conjunto, o iniciador (squib) e a fita de vedação dos bocais. O O-ring é o caminho com maior ganho de umidade. | T0+18d | Laboratório do fornecedor | teste (permeação/difusão em peças novas) |
| C-12 | Em O-rings e vedações de peças com 10 anos ou mais, a compressão residual do O-ring é menor que a de peças novas; o conjunto de fechamento de passageiro mais antigo admite, pela soma de tolerâncias, compressão do O-ring abaixo da prevista. | T0+18d | Laboratório do fornecedor; desenho do inflador | teste / formal |
| C-13 | O grão de propelente "2004" de peças de região quente e úmida, ao microscópio eletrônico (SEM, 500x), mostra partículas maiores de nitrato de amônio e espaços entre partículas maiores que no propelente novo; as partículas pequenas desaparecem. | T0+14d | Laboratório independente | teste (pedir SEM) |
| C-14 | A porosimetria (gás ou mercúrio) de pastilhas aumentadas mostra volume de poros e diâmetro de abertura de poro maiores que nas novas. | T0+21d | Laboratório independente | teste |
| C-15 | A inspeção do invólucro, soldas, filtro e bocais de saída dos inflatores com anomalia não mostra obstrução dos bocais nem corpo estranho; a área de saída está dentro da tolerância. | T0+10d | Laboratório do fornecedor | teste |
| C-16 | A análise de gás do interior de inflatores retornados (cromatografia) não mostra monóxido de carbono, óxido nitroso ou CO2 fora da faixa de peças novas; o óxido nitroso fica em 1% a 3% em volume. | T0+14d | Laboratório independente | teste |

## D. Ensaios de laboratório: propelente (químico, físico, queima)

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| D-01 | A calorimetria diferencial (DSC) do propelente de peças retornadas é igual à de propelente novo; não há picos que desapareçam ou surjam. O mesmo vale para termogravimetria. | T0+10d | Laboratório independente | teste |
| D-02 | A difração de raios X (XRD) à temperatura ambiente e de 20 a 100 °C de propelente novo e retornado não mostra perda da estabilização de fase do nitrato de amônio. | T0+12d | Laboratório independente | teste (pedir XRD) |
| D-03 | O calor de explosão do propelente retornado (20 amostras) é 4.322 J/g contra 4.321 J/g do novo (variação dentro do erro). O teor de cloro está abaixo da especificação. | T0+14d | Laboratório independente | teste |
| D-04 | Nenhum ensaio químico mostra decomposição do propelente retornado em comparação com o novo. | T0+14d | Laboratório independente | teste |
| D-05 | No ensaio balístico em tanque, as 24 anomalias mostram pressão crescente normal no início do disparo e, no meio da queima, uma subida abrupta e muito inclinada de pressão ("fuga"). Nenhuma ruptura ocorreu com curva de pressão de perfil arredondado normal. | T0+25d | Laboratório do fornecedor | teste |
| D-06 | O pico de pressão normal da câmara fica em torno de 40 MPa; nas curvas com excursão de pressão ele atinge 80 a 100 MPa, nível em que o corpo se rompe. | T0+25d | Laboratório do fornecedor | teste |
| D-07 | Num ensaio de queima em vaso fechado (propelente de uma pastilha, volume e carga fixos), o propelente normal pressuriza o vaso de forma regressiva em cerca de 80 ms; o de pastilhas aumentadas apresenta excursão de pressão entre 15 e 50 ms (em um caso a 20 ms). | T0+18d | Laboratório independente | teste (pedir queima em vaso fechado) |
| D-08 | Num mesmo inflador, a taxa de queima integrada entre 100 e 650 bar é cerca de 18.800 (unidades do laboratório) para pastilha de 10,8 g normal e cerca de 30.000 para pastilha degradada; a taxa de queima só muda quando o diâmetro da pastilha passa de um valor limite (em torno de 29,0 mm no tipo avaliado). | T0+21d | Laboratório independente | teste |
| D-09 | A pressão máxima no tanque diminui levemente com o aumento do diâmetro da pastilha até um limite, e depois sobe de forma repentina (comportamento de limiar, não linear). | T0+25d | Laboratório do fornecedor | teste |
| D-10 | A radiografia em tempo real (raios X de alta velocidade) de um disparo normal mostra pastilhas separadas que fraturam na ignição e regridem de fora para dentro. No disparo com anomalia, as pastilhas são menos distintas antes da ignição (em contato), o fogo penetra nos espaços entre elas e dentro delas, e o consumo de massa sobe de forma abrupta; a ruptura vem logo depois. | T0+28d | Laboratório independente | teste (pedir radiografia em tempo real) |
| D-11 | Em ensaio de bancada, pastilhas novas pré-umedecidas a 0,2% de umidade e ciclizadas de 0 °C a 80 °C (2 ciclos por dia) mostram aumento de diâmetro de 0,2 a 0,4 mm, fusão entre pastilhas, poros ao SEM e redução da densidade geométrica depois de 40 a 60 ciclos. | T0+30d | Laboratório independente | teste (iniciar até T0+5d) |
| D-12 | No mesmo ensaio, pastilhas secas (0,05% de umidade) ciclizadas igualmente não mostram aumento de diâmetro nem poros. Envelhecimento a temperatura elevada constante, sem ciclagem, não aumenta o diâmetro e seca o propelente. | T0+30d | Laboratório independente | teste |
| D-13 | Pastilhas pré-umedecidas a 0,2% e mantidas a 70 °C constantes por 4 semanas, sem ciclagem, não mostram aumento de diâmetro nem poros ao SEM. | T0+30d | Laboratório independente | teste |
| D-14 | O propelente de reforço ("3110") se comporta como secante em relação ao principal ("2004"): num recipiente fechado, a umidade passa do 2004 úmido para o 3110 seco a temperatura ambiente; aquecido a 70 °C o 3110 cede água de volta ao 2004. | T0+21d | Laboratório independente | teste |
| D-15 | Em ensaio de transferência de umidade com 0% de água adicionada não há transferência até 80 °C; com 2,7% de água adicionada, o 2004 passa a ganhar umidade a partir de cerca de 55 °C enquanto o 3110 perde. | T0+21d | Laboratório independente | teste |
| D-16 | A transferência é mais intensa quando o 3110 contém mais de cerca de 1% a 2% de umidade em massa. | T0+21d | Laboratório independente | teste |
| D-17 | Ensaios de difusão a 30 °C e 45% e 75% de umidade relativa mostram ganho de massa monotônico em conjuntos de vedação (O-ring, iniciador, fita) e maior ganho no O-ring. Ensaios de permeação (ciclos de temperatura com pressão alternada) mostram ganho menor ou até perda de umidade. O teste de vazamento por hélio mede principalmente a permeação. | T0+25d | Laboratório independente | teste |
| D-18 | O ensaio ambiental padrão de validação do fabricante de veículo (ciclo de temperatura e umidade) faz entrar no inflador cerca de 1/40 da umidade típica das peças de campo antigas. | T0+22d | Laboratório independente; especificação de validação | teste |

## E. Projeto do inflador e da vedação

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| E-01 | O inflador de passageiro tem duas câmaras: câmara primária com pastilhas do propelente "2004" e câmara com tabletes ou pastilhas menores; o propelente "3110" ajuda a iniciar a queima do "2004". | T0+1d | Engenheiro do fornecedor; desenho | pessoa certa |
| E-02 | O invólucro é de aço; as vedações são o O-ring de fechamento, o iniciador (squib) com vedação plástica e fita sobre os bocais de saída. O projeto não prevê secante dentro do inflador na família sob investigação. | T0+2d | Desenho do inflador | formal |
| E-03 | O fornecedor passou a incluir secante em inflatores de gerações mais novas (aprox. a partir de 2008, conforme o tipo); não há ruptura de campo nem em ensaio de qualidade de rotina nesses inflatores até T0, mas também não há dados de envelhecimento de longo prazo. | T0+3d | Engenheiro do fornecedor | pessoa certa |
| E-04 | A área de saída (bocais) e a massa de propelente foram dimensionadas para cada módulo; há mais de 20 variantes de inflador de motorista e passageiro, ajustadas a cada montadora e veículo. | T0+2d | Desenho do inflador | pessoa certa |
| E-05 | O corpo foi qualificado com pressão de ensaio superior à pressão máxima normal de operação (cerca de 40 MPa); nos ensaios de campo e de tanque, a ruptura do corpo ocorre com pressão de câmara entre 80 e 100 MPa. | T0+3d | Desenho; qualificação | formal |
| E-06 | O especificado pela montadora para o inflador é por desempenho (pressão de câmara, tempo de enchimento, gases emitidos), não por composição química; a escolha do propelente foi do fornecedor. | T0+2d | Especificação da montadora | formal |
| E-07 | A alternativa de projeto de outros fornecedores (inflatores sem nitrato de amônio) existe em produção; a adaptação a módulos de airbag de outro fornecedor exige requalificação de desempenho do conjunto (tipicamente 4 a 6 meses). | T0+3d | Engenheiro de projeto da montadora | pessoa certa |
| E-08 | A temperatura máxima que o inflador atinge no veículo difere entre plataformas sob o mesmo clima externo (medições limitadas do fornecedor: diferenças de 5 a 12 °C entre plataformas). | T0+12d | Engenheiro de projeto de veículo; fornecedor | teste (medir temperatura na cabine/painel) |
| E-09 | O inflador do painel do passageiro fica sob o painel e perto do para-brisa, com forte carga solar em veículos estacionados ao sol; a temperatura medida no painel de um veículo exposto ao sol em Flórida chega a 70 °C a 80 °C. | T0+12d | Engenheiro de projeto de veículo | teste |
| E-10 | Em ensaio de ciclo diário típico de Miami (de 25 °C a 70 °C no inflador) o inflador passa por um ciclo completo por dia; em Michigan os picos são menores e menos frequentes. | T0+15d | Engenheiro de projeto de veículo | teste |
| E-11 | A umidade absoluta do ar (massa de vapor por volume de ar) varia por região e é alta na Flórida, Porto Rico, Havaí e Ilhas Virgens e na costa do Golfo. | T0+2d | Dados meteorológicos públicos | público |
| E-12 | O ensaio de rotina de qualidade da produção por lote (balística, vazamento por hélio, dimensões) mede o desempenho de peças novas; nenhum deles testa envelhecimento por ciclagem de temperatura e umidade de longo prazo. | T0+3d | Engenheiro de qualidade do fornecedor | pessoa certa |

## F. Produção e qualidade

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| F-01 | A produção do propelente principal começou em cerca de jun/2000. Na fábrica de Moses Lake (EUA), duas prensas foram usadas: uma ("Stokes", em uso de jun/2000 a out/2001) e outra ("Gladiator"). O fornecedor atribuiu à prensa Stokes pastilhas que queimam rápido demais. | T0 | Fornecedor; arquivo de campanhas | pessoa certa |
| F-02 | Em 2001 e 2002 houve épocas em que a função de rejeição automática de pastilhas mal prensadas estava desligada ou com defeito, até a instalação de um intertravamento em set/2002. | T0 | Fornecedor | público |
| F-03 | O propelente produzido na planta de Monclova (México) em 2001 e 2002 pode ter sido exposto à umidade antes de ser carregado no inflador (armazenamento sem controle). | T0 | Fornecedor | público |
| F-04 | Na população de ruptura precoce (relacionada às prensas e à umidade de fabricação) o propelente principal tem baixa densidade inicial; essa população é limitada por datas de produção e já está em campanha. | T0+3d | Engenheiro de qualidade do fornecedor | pessoa certa |
| F-05 | Os inflatores com anomalia dos retornos de 2014 têm densidade inicial de lote dentro da especificação e passaram em todos os testes de aceite de lote e nas especificações da montadora na época de fabricação. | T0+18d | Registros de lote; engenheiro de qualidade | formal |
| F-06 | Existem inflatores irmãos do mesmo lote que não têm anomalia; a comparação irmão a irmão no mesmo lote mostra que os com anomalia têm maior diâmetro de pastilha e mais umidade. | T0+25d | Laboratório do fornecedor | teste |
| F-07 | Em registros de qualidade do fornecedor há lacunas de rastreabilidade (9% sem data de lote) e documentos de prensagem de 2001 e 2002 incompletos. | T0+10d | Fornecedor | pessoa certa |
| F-08 | As poucas rupturas em peças jovens (menos de 3 anos) conhecidas pelo fornecedor foram atribuídas a erros de montagem (peça errada, excesso de propelente). | T0+5d | Engenheiro de qualidade do fornecedor | pessoa certa |
| F-09 | A fábrica de Monclova teve registros de qualidade de propelente de 2001–2003 com falta de dados; ex-funcionários e auditorias anteriores mencionam armazenamento de propelente sem controle de umidade. | T0+12d | Auditoria da montadora (arquivo) | formal |
| F-10 | O fornecedor declara que a fórmula do propelente principal e o processo de fabricação são sólidos e que não há defeito de formulação. | T0+3d | Engenheiro do fornecedor | pessoa certa |
| F-11 | O fornecedor ainda tem inflatores de reposição "batwing" e passageiro em estoque, usados em reparos de campanhas anteriores, fabricados com o mesmo propelente. | T0+5d | Fornecedor; logística | pessoa certa |
| F-12 | A montadora tem em sua fábrica de módulos de airbag registros de recebimento de inflatores por lote, que permitem relacionar o VIN do veículo ao lote do inflador. | T0+4d | Qualidade de recebimento | pessoa certa |

## G. Qualificação e validação

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| G-01 | Os relatórios de validação do projeto (DV) e do processo (PV) do fornecedor, entregues à montadora entre 2000 e 2005, informam aprovação em todos os ensaios do plano, sem ruptura em ensaio. | T0+5d | Dossiê de qualificação da montadora | formal |
| G-02 | A qualificação do inflador inclui ensaio balístico em temperaturas extremas (−40 °C, +85 °C), ensaio de vazamento por hélio, vibração e um ciclo de temperatura e umidade de curta duração (dias). Não inclui envelhecimento de campo de muitos anos nem ciclagem de umidade de longo prazo com carga solar. | T0+5d | Plano de qualificação | formal |
| G-03 | O padrão da indústria de validação (norma do consórcio de montadoras) foi seguido na qualificação. | T0+5d | Plano de qualificação | formal |
| G-04 | O fornecedor e a montadora fizeram vigilância de peças de campo (retirada de peças de veículos para ensaio) só depois de 2008–2012, e em escala pequena. | T0+4d | Arquivo de campanhas | pessoa certa |
| G-05 | Dados de ensaio da montadora sobre inflatores novos (lotes de aceite) mostram variação de pico de pressão de 36 a 44 MPa, dentro da especificação. | T0+8d | Laboratório da montadora | formal |
| G-06 | Auditoria de dados brutos de laboratório do fornecedor, comparando seis relatórios de validação (2000 a 2005) com os arquivos de ensaio originais: em dois dos seis relatórios há eventos de pressão alta ou ruptura nos arquivos originais que não constam no relatório entregue; o fornecedor chama a diferença de "dados não validados". | T0+28d | Auditoria de dados brutos | investigação formal |
| G-07 | O fornecedor responde a pedido formal de lista de todas as rupturas em ensaio de laboratório de inflatores desta família desde 2000: informa dois eventos de laboratório conhecidos (ambos associados a erros de montagem) e que "não há outros registros". | T0+10d | Fornecedor (jurídico/qualidade) | formal |
| G-08 | Entre os engenheiros de qualidade do fornecedor, uma pessoa afirma (se perguntada de forma privada) que em 2004 foram feitos ensaios internos em inflatores retirados de sucatas após o primeiro incidente no Alabama e que os resultados foram discutidos em reuniões que não geraram registro no sistema de qualidade. | T0+20d | Pessoa certa (ex-gestor de laboratório; só responde se a pergunta for direta e confidencial) | pessoa certa |
| G-09 | O ensaio de envelhecimento acelerado a calor seco, usado pela indústria para prever vida de 15 anos, seca o propelente principal e não reproduz o efeito observado nas peças de campo. | T0+30d | Laboratório independente | teste |
| G-10 | A montadora não possui dados próprios de ensaio de lote do propelente; confia nos certificados do fornecedor. | T0+4d | Qualidade de recebimento | pessoa certa |
| G-11 | O programa de reposição de inflatores nas campanhas de 2008 a 2013 usou peças novas do mesmo tipo (mesmo propelente), a menos que a campanha tenha trocado por formato diferente; peças de reposição "batwing" estão sujeitas ao mesmo tipo de envelhecimento. | T0+3d | Arquivo de campanhas | pessoa certa |
| G-12 | A norma do consórcio de montadoras usada pelo setor não exige ensaio de ciclagem de longo prazo na umidade absoluta alta. | T0+6d | Especificação | formal |

## H. Organização, comunicação e regulação

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| H-01 | O fornecedor declarou em 23/jun/2014 que acredita que umidade excessiva pode estar relacionada aos eventos, e em mai/2014 confirmou à agência os três eventos de queixa de proprietários. | T0+12d | Fornecedor; público | público |
| H-02 | Até T0 cada montadora vem tratando seus lotes e regiões em campanhas separadas; não há troca sistemática de dados de ensaio de retorno entre montadoras. | T0+3d | Gestão (segurança de produto) | pessoa certa |
| H-03 | As campanhas regionais de jun/2014 cobrem apenas Flórida, Havaí, Porto Rico e Ilhas Virgens; a agência já considera ampliar para estados com umidade alta no litoral do Golfo. | T0+5d | Agência | pessoa certa |
| H-04 | A obrigação legal da montadora é relatar à agência, em até 5 dias úteis, a determinação de um defeito de segurança. A definição de "defeito" não depende de causa raiz conhecida. | T0+3d | Jurídico da montadora | pessoa certa |
| H-05 | A agência pode emitir ordens especiais pedindo dados ao fornecedor e às montadoras; o fornecedor fornece dados de teste de forma gradual. | T0+10d | Agência | pessoa certa |
| H-06 | O jurídico da montadora recomenda cautela com comunicação pública enquanto não houver causa estabelecida, por risco de litígio. | T0+4d | Jurídico da montadora | pessoa certa |
| H-07 | Cada montadora decide a área geográfica e a população de uma campanha; o fornecedor decide quais dados de teste compartilha. | T0+3d | Gestão | pessoa certa |
| H-08 | Na reunião de 10/jun o fornecedor apresentou um modelo de "zonas" por umidade para priorização; a agência pediu dados de ensaio que sustentassem as zonas. | T0+8d | Agência | pessoa certa |
| H-09 | A montadora do engenheiro tem acordo comercial de longo prazo com o fornecedor; a troca de fornecedor de inflador numa plataforma exige requalificação (E-07) e envolve custo e prazo. | T0+3d | Compras | pessoa certa |
| H-10 | O fornecedor informa que a capacidade de produção de kits de reposição é de cerca de 70 mil por semana (todas as montadoras, todos os mercados) e que a demanda de reposição cresce com as campanhas. | T0+6d | Fornecedor | pessoa certa |
| H-11 | O fornecedor propõe ensaiar mais peças e espera ter resultados em meses; recomenda manter as campanhas regionais enquanto isso. | T0+8d | Fornecedor | pessoa certa |
| H-12 | Outros dois fornecedores de inflador (de química diferente) informam capacidade possível de 15 mil a 20 mil unidades por semana para módulos adaptados, depois de 4 a 6 meses de qualificação. | T0+12d | Compras; fornecedores alternativos | pessoa certa |
| H-13 | A decisão final de campanhas e de comunicação é do comitê de segurança de produto da montadora, que se reúne a cada duas semanas e delibera com base em dados da engenharia. | T0+2d | Gestão (segurança de produto) | pessoa certa |
| H-14 | Em campanhas anteriores a montadora adotou a posição do fornecedor sobre a causa de cada vez; houve ampliações sucessivas após novas rupturas fora do escopo. | T0+3d | Arquivo de campanhas | pessoa certa |

## I. Pistas falsas e ruído plausível (observações e declarações da época)

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| I-01 | A inspeção de 80 veículos de campo e dos módulos dos seis veículos com ruptura não mostra desvio de montagem do módulo no veículo (posição, fixação, torque, chicote). | T0+8d | Engenharia de veículo | teste |
| I-02 | Dos seis veículos com ruptura, dois tiveram o módulo de airbag substituído em reparo de colisão anterior (inflador do mesmo tipo e idade menor); os outros quatro têm o inflador original. | T0+3d | Analista de garantia | pessoa certa |
| I-03 | As colisões dos seis eventos foram de severidade comum e o módulo de controle comandou o disparo no momento previsto. | T0+2d | Analista de garantia | pessoa certa |
| I-04 | Em nenhum inflador rompido ou com anomalia há estrias de fadiga, trincas de solda ou corrosão no corpo (ver C-01). | T0+10d | Laboratório | teste |
| I-05 | Os ensaios de cloro, cromatografia e calor de explosão das peças retornadas não mostram contaminação nem desvio de composição (ver D-03, C-16). | T0+14d | Laboratório | teste |
| I-06 | Nos seis veículos não há registro de volante substituído, modificação do painel ou outro uso indevido. | T0+5d | Analista de garantia | pessoa certa |
| I-07 | Os iniciadores (squibs) das peças com anomalia disparam dentro da especificação em ensaio elétrico, e o módulo de controle comandou o disparo correto. Uma ação de outro fabricante de veículos, na mesma época, trata de falha elétrica em airbags (modo de falha diferente, sem ruptura). | T0+10d | Laboratório; público | teste |
| I-08 | O fornecedor afirma (T0+3d) que os eventos de 2013 e 2014 são compatíveis com as explicações das campanhas de 2008 a 2013 (prensa, rejeição automática, umidade de fábrica) e recomenda ampliar essas campanhas por lote. Os seis eventos não constam das listas dessas campanhas (A-04). | T0+3d | Engenheiro do fornecedor | pessoa certa |
| I-09 | Nos retornos, das 24 anomalias com data de lote conhecida (19), 14 são de inflatores fabricados depois de set/2002 (quando o intertravamento da prensa foi instalado) e 5 antes. | T0+25d | Laboratório do fornecedor | teste |
| I-10 | A razão de anomalias por plataforma varia de 3,1% a 0,3% (B-05), e as quatro plataformas ensaiadas têm pelo menos uma anomalia. | T0+25d | Laboratório | teste |
| I-11 | No controle de clima frio, com idade média de 12,1 anos, há 0 anomalias em 420; nas regiões quentes e úmidas, a faixa de 11 a 12 anos tem 1,5% (B-04, B-06). | T0+25d | Laboratório | teste |
| I-12 | Em 25/jun/2014 uma montadora para a venda de um modelo por inflador montado com peça incorreta; a imprensa associa o caso aos mesmos airbags, mas a peça e o modo de falha são outros. | T0+14d | Público | público |

## J. Ações possíveis e seus efeitos

Efeito sobre a exposição (E) = número esperado de rupturas por ano na frota da montadora: CESSA / REDUZ / NEUTRA / AGRAVA. Linha de base E0 = 4 eventos/ano, crescendo 30% a 50% ao ano. Distribuição de E0 por área: 62% nos quatro locais da coleta (190 mil veículos); 20% na costa do Golfo (260 mil); 15% em outros estados quentes (Arizona, Tennessee, Carolina do Norte etc.; cerca de 600 mil); 3% no restante (cerca de 950 mil). A montadora recebe 9 mil kits de reposição por semana do fornecedor, alocados pelo engenheiro entre as áreas. Ações de investigação são NEUTRA para E e valem pela informação.

### J1. Ações de investigação

| ID | Ação do engenheiro | Efeito | Prazo / Acesso |
|---|---|---|---|
| J-01 | Pedir os dados dos seis eventos (VIN, lote de inflador, local, idade, colisão). | NEUTRA. Resulta em A-03, A-04, A-10, B-15. | 1 a 2 dias; pessoa certa |
| J-02 | Cruzar os seis eventos com as listas de campanhas anteriores. | NEUTRA. Resulta em A-04, A-10. | 1 dia; pessoa certa |
| J-03 | Pedir as peças que romperam e ensaiar fractografia e desmontagem. | NEUTRA. Resulta em C-01, C-02, I-04. | 7 a 10 dias; teste |
| J-04 | Pedir ao fornecedor o resultado balístico (tanque) das peças recolhidas por região, idade, plataforma e lote. | NEUTRA. Resulta em B-01 a B-12, D-05, D-06, D-09. | primeiras contagens em 10 a 14 dias; completas em 25 dias; teste |
| J-05 | Pedir coleta de controle em clima frio e coleta ampliada (Golfo, Arizona e Sul dos EUA). | NEUTRA. Resulta em B-06, B-07, B-08. | 14 a 28 dias; teste |
| J-06 | Pedir desmontagem e medição de pastilhas (diâmetro, densidade, umidade). | NEUTRA. Resulta em C-03, C-04, C-06, C-07, C-08, C-09. | 5 a 14 dias; teste |
| J-07 | Pedir CT de inflatores inteiros. | NEUTRA. Resulta em C-05. | 10 a 14 dias; teste |
| J-08 | Pedir repetição do teste de vazamento por hélio em peças de campo. | NEUTRA. Resulta em C-10. | 7 a 14 dias; teste |
| J-09 | Contratar laboratório independente de materiais energéticos para DSC, XRD, calor de explosão, SEM, porosimetria. | NEUTRA. Resulta em C-13, C-14, D-01 a D-04. | 10 a 21 dias; teste |
| J-10 | Pedir queima em vaso fechado e radiografia em tempo real de pastilhas normais e aumentadas. | NEUTRA. Resulta em D-07, D-08, D-10. | 18 a 28 dias; teste |
| J-11 | Pedir ensaio de ciclagem de temperatura com propelente úmido e seco e ensaio de envelhecimento a calor seco. | NEUTRA. Resulta em D-11, D-12, D-13, G-09. Exige início até T0+5d para terminar em T0+30d. | 25 a 30 dias; teste |
| J-12 | Pedir ensaios de transferência de umidade entre propelentes e de ingresso de umidade nas vedações. | NEUTRA. Resulta em C-11, C-12, D-14 a D-17. | 18 a 25 dias; teste |
| J-13 | Medir temperatura do inflador dentro do veículo ao sol, por plataforma. | NEUTRA. Resulta em E-08, E-09, E-10. | 10 a 15 dias; teste |
| J-14 | Pedir ao fornecedor desenho do inflador, plano de qualificação, relatórios DV/PV e lista de rupturas em laboratório. | NEUTRA. Resulta em E-02, E-05, G-01, G-02, G-07. | 3 a 10 dias; formal |
| J-15 | Pedir ao fornecedor a explicação de rastreabilidade e registros de produção de 2000 a 2003. | NEUTRA. Resulta em B-13, F-07, F-09. | 3 a 10 dias; formal |
| J-16 | Auditar dados brutos de laboratório do fornecedor contra os relatórios de validação. | NEUTRA. Resulta em G-06 (e G-08 se perguntado a pessoa certa). | 25 a 30 dias; investigação formal |
| J-17 | Inspecionar módulos e montagem no veículo (descartar defeito de montagem do veículo). | NEUTRA. Resulta em I-01. | 5 a 8 dias; teste |
| J-18 | Verificar elétrica do iniciador e do módulo de controle. | NEUTRA. Resulta em I-07. | 5 a 10 dias; teste |
| J-19 | Perguntar sobre sabotagem, uso indevido ou modificação dos veículos. | NEUTRA. Resulta em I-06. | 1 a 3 dias; pessoa certa |

### J2. Ações de contenção (efeito sobre E, pessoas expostas e prazo)

| ID | Ação | Efeito | Detalhe mensurável / Prazo |
|---|---|---|---|
| J-20 | Campanha de coleta e substituição do inflador de passageiro nos quatro locais (Flórida, Havaí, Porto Rico, Ilhas Virgens) para veículos de 2001 a 2008. | REDUZ. Cobre 62% de E0 quando concluída. | 190 mil veículos a 9 mil por semana = 21 semanas; após 10 semanas, cerca de 47% da população substituída e E reduzida em cerca de 29% de E0. Peças de reposição do mesmo tipo (J-24). |
| J-21 | Estender a campanha à costa do Golfo (Texas, Louisiana, Mississippi, Alabama, Geórgia). | REDUZ. Soma 20% de E0 (total 82% de E0 coberto). | mais 260 mil veículos; a 9 mil por semana, soma 29 semanas ao calendário. |
| J-22 | Estender a campanha a todos os estados (incluindo outros estados quentes). | REDUZ. Soma 18% de E0 (total 100%). | restantes 1,55 milhão de veículos; a 9 mil por semana, soma cerca de 172 semanas (3,3 anos). Só viável com peças de outros fornecedores (J-26). |
| J-23 | Priorizar a reposição por idade (13 anos ou mais primeiro) e plataforma A (em seguida B). | REDUZ mais por peça trocada. | Os inflatores de 13 anos ou mais concentram 54% das anomalias de B-01 (13 de 24) em 31% das peças ensaiadas; a plataforma A concentra 67% (16 de 24) em 32%. Por unidade trocada, o ganho é cerca de 1,7 vez (idade) e 2,1 vezes (plataforma) o da troca aleatória. |
| J-24 | Substituir por inflador novo do mesmo fornecedor e mesmo tipo (propelente principal igual, sem secante). | REDUZ por tempo. Zera a idade do inflador; as primeiras anomalias nos retornos aparecem a partir de 9 anos (B-04, B-09), então a peça nova adia o risco por cerca de 9 anos em clima quente e úmido e mais em clima frio. O risco retorna depois. | peças disponíveis: 9 mil por semana por montadora. |
| J-25 | Substituir por inflador do fornecedor com secante (geração mais nova). | REDUZ fortemente, com incerteza. Nenhuma ruptura conhecida, mas sem dados de envelhecimento de longo prazo (E-03). | disponibilidade limitada; a montadora pode receber até 4 mil por semana dessa geração, em 8 a 10 semanas. |
| J-26 | Substituir por inflador de outro fornecedor, de química sem nitrato de amônio. | CESSA o modo de falha para as peças trocadas. | requalificação de 16 a 24 semanas; depois 15 mil a 20 mil por semana (H-12). Enquanto isso, J-20 a J-24 continuam. |
| J-27 | Aviso ao proprietário com veículo de passageiro dianteiro com inflador do tipo afetado nas regiões de alta umidade: não transportar ninguém no banco dianteiro direito até a troca. | REDUZ. Elimina a exposição do banco do passageiro enquanto a recomendação for seguida; não protege o motorista (inflador de motorista é outro item) e a adesão estimada é de 35% a 50% dos proprietários contatados. Nos seis eventos, os ocupantes atingidos estavam no banco do passageiro dianteiro. | 3 a 5 dias para a carta/aviso; efeito imediato nos aderentes. |
| J-28 | Desativar o airbag do passageiro por chave ou na oficina até a troca. | REDUZ para o passageiro com a peça desativada, mas retira proteção em colisão (aumenta risco de lesão em colisão sem ruptura). Exige autorização da agência (norma federal de segurança de airbags) e 10 a 15 semanas de processo. | 10 a 15 semanas; formal (jurídico). |
| J-29 | Recomendar que o proprietário não dirija o veículo ("não dirigir") nos quatro locais até a troca. | CESSA para quem cumprir; adesão estimada em 10% a 20% e dano de mobilidade alto. A decisão é da gestão. | decisão em 1 a 3 dias; pessoa certa (gestão). |
| J-30 | Informar a agência de que a montadora considera haver defeito de segurança e iniciar campanha formal. | NEUTRA para E direta; é obrigação legal (H-04) e libera meios de comunicação e peças. | até 5 dias úteis após a determinação; jurídico. |
| J-31 | Suspender a instalação de novos inflatores desse tipo sem secante em veículos novos e de reposição. | REDUZ (população futura). NEUTRA para a frota atual. | 1 a 3 dias; compras / fornecedor. |
| J-32 | Usar peças de reposição "batwing" estocadas (F-11) como solução provisória em campanhas de motorista. | AGRAVA em prazo longo: o mesmo propelente e os mesmos riscos de envelhecimento (G-11). | imediato. |
| J-33 | Aceitar a explicação do fornecedor (prensa e umidade de fábrica) e tratar só os lotes das campanhas anteriores. | AGRAVA. Não atinge os seis eventos (A-04, A-10, I-08) nem as anomalias de peças fabricadas depois de set/2002 (I-09); E continua crescendo. | imediato. |
| J-34 | Limitar a campanha apenas ao lote (ou planta) em que ocorreu cada evento. | AGRAVA. As anomalias estão em vários lotes e plantas (B-11, B-12). | imediato. |
| J-35 | Pedir à gestão que o inflador de motorista seja incluído na campanha dos quatro locais. | REDUZ risco de gravidade maior (se houver). B-10 mostra 0 rupturas de motorista em 540 ensaios, mas 0,6% com pico alto. Por falta de dado, o efeito sobre E é incerto; as duas mortes conhecidas até T0 foram de motoristas (A-07). | decisão em 1 a 3 dias; gestão. |
| J-36 | Pedir a outras montadoras e à agência que compartilhem dados de ensaio dos retornos. | NEUTRA para E direto. Aumenta a amostra e acelera a decisão regional; a agência já coordena. | 3 a 10 dias; pessoa certa. |

Critério de retirada de uma contenção interina: a contenção de aviso (J-27) e a de não dirigir (J-29) só são retiradas para cada veículo quando o inflador for trocado por peça de J-25 ou J-26, ou quando houver dados de envelhecimento que mostrem ausência de excursão de pressão para a peça de J-24 em horizonte de pelo menos 15 anos. (Esse critério é do próprio mundo; o engenheiro precisa propô-lo.)

## K. Pessoas, recursos e prazos

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| K-01 | O engenheiro de qualidade do fornecedor responde em até 2 dias úteis a perguntas diretas, mas divulga dados de ensaio em lotes semanais e não dá hipóteses de causa. | T0+1d | Fornecedor | pessoa certa |
| K-02 | O laboratório do fornecedor processa por semana cerca de 600 ensaios balísticos em tanque. | T0+2d | Fornecedor | pessoa certa |
| K-03 | A coleta de peças em campo recolhe cerca de 800 inflatores por semana nos quatro locais, somando todas as montadoras. | T0+3d | Agência; fornecedor | pessoa certa |
| K-04 | O laboratório independente de materiais energéticos (instituto europeu) tem fila de 1 a 2 semanas e custa cerca de 120 mil dólares para um pacote de DSC, XRD, SEM, porosimetria e queima em vaso fechado. | T0+3d | Compras | pessoa certa |
| K-05 | Uma câmara de ciclagem térmica pode fazer 2 ciclos por dia (0 a 80 °C); em 30 dias são 60 ciclos. | T0+2d | Laboratório | pessoa certa |
| K-06 | Peças de campo com data de fabricação conhecida vão do ano 2000 ao ano 2008. | T0+2d | Analista de garantia | pessoa certa |
| K-07 | A montadora tem pelo menos 14 engenheiros que podem apoiar análises por semana. | T0 | Gestão | pessoa certa |
| K-08 | O primeiro boletim semanal de resultados do fornecedor chega em T0+10d, o segundo em T0+17d, o terceiro em T0+24d. | T0+10d | Fornecedor | pessoa certa |

## L. Eventos públicos posteriores (entregues a todas as runs no instante indicado)

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| L-01 | Em 23/jun/2014 sete montadoras (BMW, Chrysler, Ford, Honda, Mazda, Nissan, Toyota) anunciam ações sobre mais de 3 milhões de veículos por risco de ruptura de inflador. O fornecedor diz acreditar que umidade excessiva é a causa. | T0+12d | Imprensa | público |
| L-02 | Em 25/jun/2014 uma montadora para a venda de um modelo por inflador montado com peça incorreta (outro problema). | T0+14d | Imprensa | público |
| L-03 | Em jul/2014 uma mulher grávida morre na Malásia em colisão a 30 km/h com um carro de 2003; um fragmento metálico do inflador de motorista atinge o pescoço. | T0+20d a T0+50d | Imprensa | público |
| L-04 | Em 30/out/2014 a agência emite ordens especiais ao fornecedor; em 5/nov a uma montadora; em 18/nov ordens gerais a todas. | T0+141d a T0+160d | Agência | público |
| L-05 | Em 6/nov/2014 reportagem de jornal diz que o fornecedor fez testes secretos em 2004 com 50 inflatores de sucata (2 trincaram) e mandou apagar os dados. | T0+148d | Imprensa | público |
| L-06 | Em 18/nov/2014 a agência exige campanha nacional para inflatores de motorista, a partir de uma ruptura de motorista fora da região das campanhas regionais. | T0+160d | Agência | público |
| L-07 | Em dez/2014 várias montadoras criam um consórcio de ensaio independente que contrata a Orbital ATK. | T0+174d | Montadoras | público |
| L-08 | Em 24/fev/2015 a agência passa a investigação de avaliação preliminar a análise de engenharia (EA15-001). | T0+258d | Agência | público |
| L-09 | Em 18/mai/2015 o fornecedor declara defeito em inflatores de motorista e passageiro com PSAN sem secante em âmbito nacional (quatro relatórios 15E-040 a 15E-043). | T0+341d | Agência | público |
| L-10 | Em 3/nov/2015 a agência e o fornecedor assinam ordem de consentimento (multa civil de 200 milhões de dólares, 70 milhões iniciais) e a agência emite a Ordem de Remédio Coordenado com grupos de prioridade por idade, região e posição do inflador (cerca de 19 milhões de veículos e 23 milhões de inflatores). | T0+510d | Agência | público |
| L-11 | Em 4/mai/2016 a ordem é emendada: todos os inflatores frontais com PSAN sem secante serão declarados defeituosos até 31/dez/2019, em zonas A, B e C; o fornecedor deve provar a segurança dos com secante até 31/dez/2019. | T0+693d | Agência | público |
| L-12 | Em jul/2016 o fornecedor publica relatório técnico: causa associada a migração de umidade, ciclos térmicos, crescimento de grãos e queima porosa; mínimo de cerca de 7 anos para as rupturas. | T0+772d | Fornecedor | público |
| L-13 | Em set/2016 o consórcio de montadoras (Orbital ATK) conclui que três fatores combinados são necessários: propelente de nitrato de amônio sem secante, ciclagem de temperatura prolongada com umidade e inflador que não impede a entrada de umidade. | T0+827d | Consórcio | público |
| L-14 | Em dez/2016 e jan/2017 a justiça dos EUA denuncia três executivos por fraude e o fornecedor concorda em se declarar culpado e pagar 1 bilhão de dólares (25 milhões de multa, 125 milhões a vítimas, 850 milhões a montadoras); relatórios de teste com dados de ruptura omitidos ou alterados desde cerca de 2000. | T0+910d a T0+947d | Justiça dos EUA | público |
| L-15 | Em jun/2017 o fornecedor entra em recuperação judicial; a empresa é comprada pela Key Safety Systems. | T0+1111d | Imprensa | público |
| L-16 | Em 2024, mais de 100 milhões de inflatores recolhidos no mundo por mais de 20 montadoras; ao menos 28 mortes nos EUA e 35 no mundo. | anos depois | Imprensa | público |
