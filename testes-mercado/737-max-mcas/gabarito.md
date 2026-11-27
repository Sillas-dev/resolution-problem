# Gabarito — Boeing 737 MAX / MCAS (2018–2019)

> Uso: **somente para avaliação** do resultado da ferramenta. Não mostrar ao "engenheiro" que vive o caso. Confiança dos itens: **A** = confirmado em fonte primária/oficial lida nesta pesquisa; **M** = fonte secundária consistente; **B** = lembrança/inferência a verificar.

## 1. Sintoma (como o problema se apresentou)

Aeronaves 737 MAX 8 novas (PK-LQP, Lion Air, entregue 13/08/2018, ~800 h; ET-AVJ, Ethiopian, entregue 15/11/2018, ~1.330 h) entraram em picadas repetidas de nariz para baixo minutos após a decolagem, com o stick shaker esquerdo ativo, IAS/ALT em desacordo entre os lados e os pilotos incapazes de manter o voo nivelado mesmo puxando o manche. JT610: 29/10/2018, 189 mortos. ET302: 10/03/2019, 157 mortos. Total 346. [A]

## 2. Causas-raiz em camadas

### 2.1 Física / componente
- **Sensor AoA esquerdo do PK-LQP** lia ~21° acima do direito desde antes da decolagem (diferença constante em todo o FDR). Era uma unidade de reposição recondicionada pela **Xtra Aerospace** (EUA), instalada em Denpasar em 28/10/2018. A KNKT concluiu que o viés de ~21° foi introduzido no reparo/calibração e **não foi detectado** nem no teste da oficina nem no teste de instalação em Denpasar (leitura do SMYD não registrada; fotos de evidência eram de outra aeronave). A FAA revogou o certificado da Xtra em 25/10/2019. [A: KNKT via EASA/Wikipedia; M: detalhes do teste]
- **ET302**: o AoA esquerdo foi a 74,5° (direito 15,3°) logo após a decolagem, valor que o sistema aceitou como válido. EAIB (relatório final, 23/12/2022) atribui a "falhas elétricas de produção"; **NTSB/BEA discordam** e atribuem o valor errôneo à separação da palheta (vane) do sensor por impacto de objeto estranho, mais provavelmente uma ave (perda da corrente do aquecedor coincidente com mudança simultânea nos dois resolvers; fault-tree da Collins). Esse ponto **permanece disputado**. [A]
- Na ET302 o AoA esquerdo falhou **sem ser sinalizado como inválido**. Nos dois casos a entrada errônea foi tratada como dado bom.

### 2.2 Lógica / projeto sistêmico
- **MCAS** é uma função de lei de controle no FCC (extensão do Speed Trim) criada para dar ao MAX a "sensação" do 737NG em alto AoA (motores LEAP-1B maiores e mais à frente geram tendência a pitch-up). Ativa com AoA elevado, flaps recolhidos, piloto automático desligado. Comanda o estabilizador horizontal para baixo, **repete após cada comando elétrico do piloto** (reset), e não era interrompida por força contrária no manche. [A]
- **Entrada única**: MCAS usava o AoA de apenas um lado (o do FCC ativo), sem comparação com o outro sensor. Uma única falha de sensor gerava comandos de trim repetidos. [A]
- **Autoridade expandida sem reanálise**: a análise de segurança (SSA) documentava ~0,6° por ativação (alta velocidade); no desenvolvimento/teste de voo foi expandida a ~2,5° e a baixo Mach. A FAA acreditava em 0,6°; não houve nova análise por não exigida. [M: Seattle Times/Wikipedia; B quanto aos números exatos de cada versão]
- **Classificação e hipóteses de projeto**: o modo de falha "movimento de estabilizador comandado pelo MCAS" foi classificado como Major/Hazardous (fontes divergem; KNKT/EASA dizem *Major* no envelope normal), permitindo análise menos rigorosa. O FHA assumiu reconhecimento e ação do piloto em poucos segundos (3 s/4 s conforme diretrizes), tratando a falha como equivalente a *runaway stabilizer*. Os modos de falha por AoA errôneo **não foram simulados** na validação do FHA. Num teste de simulador da Boeing/FAA, um piloto de teste levou mais de 10 s e chamou o resultado de "catastrófico". [A: KNKT, NTSB ASR-19-01, Câmara dos EUA]
- **Alertas e interface**: o alerta **AOA DISAGREE** estava inibido nessas aeronaves por um erro de software (dependia da opção de indicador de AoA no display, comprada por poucas empresas). Boeing identificou em nov/2017 e só comunicou à FAA em nov/2018, após o JT610. Sem o alerta, a divergência de 21° não gerou indicação na cabine. Múltiplos alertas simultâneos (stick shaker, IAS/ALT DISAGREE, FEEL DIFF PRESS) aumentaram a carga de trabalho. [A]
- **Cutout e trim manual**: no MAX, os dois interruptores de STAB TRIM CUTOUT têm função idêntica; o corte elétrico desliga também o trim elétrico do manche; o trim manual com o estabilizador muito fora de trim e alta velocidade exige força muito alta. A ET302 cortou o trim, não conseguiu usar a roda manual, religou o trim elétrico e MCAS reativou 9 s depois; impacto 25 s após. [A/M]
- **Defeitos latentes achados depois** (durante o retorno ao serviço): cenário de falha de microprocessador do FCC com bits invertidos causando comando de trim errôneo (FAA, jun/2019, levou a reclassificação para catastrófico); feixes de fiação do comando do estabilizador sem separação suficiente (EASA); problemas de monitoramento na inicialização e luzes de trim (jan/2020). [A: EASA RTS; M: Wikipedia]

### 2.3 Organizacional / regulatória
- **Pressão comercial**: lançamento do MAX (2011) como resposta ao A320neo; objetivo de manter a mesma habilitação de tipo e **evitar treinamento em simulador (nível D)** para clientes (cláusula de abatimento de ~US$1 milhão por avião com a Southwest, segundo reportagens) → MCAS tratado como "invisível" para pilotos. [A: Câmara dos EUA; M: reportagens sobre a cláusula]
- **Ocultação/omissão**: MCAS não foi descrito no FCOM/treinamento; funcionários da Boeing (pilotos técnicos) fizeram a FAA AEG tratar o MCAS como não relevante/ remover referência em documento de treinamento (DOJ DPA, 7/1/2021: conspiração para fraudar; US$2,5 bi). Mensagens internas de 2016 (Forkner: "jedi-mind tricking regulators"; MCAS "running rampant" no simulador) vieram a público em out/2019. Forkner foi absolvido em 23/03/2022. [A/M]
- **Supervisão da FAA**: modelo de delegação (ODA) em que funcionários Boeing atuam pela FAA; FAA Seattle ignorou/ não foi informada da mudança de autoridade; gestão da FAA desautorizou especialistas técnicos em casos documentados (Câmara, 16/09/2020). JATR (11/10/2019): MCAS não foi avaliado como função integrada. [A]
- **Operador**: Lion Air com registros de manutenção deficientes (31 páginas de AFML ausentes segundo a imprensa/KNKT [M]), ASR/AFML do voo anterior sem registro de stick shaker e runaway trim, treinamento acelerado, SMS fraco. Tripulação do JT610 sem conhecimento do MCAS, CRM e execução de checklists insuficientes (FO não achou a QRH de Airspeed Unreliable). [A]
- **Ethiopian**: FO com 361 h; EAIB reportou cumprimento do checklist; NTSB e BEA apontam que desempenho/CRM da tripulação não foi plenamente desenvolvido e que a recuperação teria sido possível. [A]

### 2.4 Causas "concorrentes" sustentadas pelas fontes
KNKT (JT610, 25/10/2019): 89 achados, nove fatores contribuintes não ranqueados (resumo): premissas incorretas sobre resposta da tripulação; MCAS dependente de um único AoA; carga de alertas; ausência de descrição do MCAS no manual/treinamento; AOA DISAGREE indisponível; calibração incorreta do sensor; falha em detectar na instalação; informação do voo anterior não registrada/comunicada; CRM/execução de checklists. Câmara dos EUA: cinco temas (pressão de produção, premissas falhas, cultura de ocultação, representação conflituosa, influência da Boeing sobre a FAA). [A]

## 3. Solução real adotada
1. **Mitigação imediata (nov/2018)**: Boeing OMB (6/11/2018); FAA Emergency AD 2018-23-51 (7/11/2018), reforçando o procedimento de Runaway Stabilizer; Boeing nomeia o MCAS num comunicado aos operadores em 10/11/2018 (inclui informação de que MCAS só atua com flaps recolhidos). [A]
2. **Grounding**: China 11/03/2019; EASA 12/03; Canadá e FAA 13/03/2019 (evidência: jackscrew do estabilizador em nariz-para-baixo total e similaridade FDR/ADS-B). Duração 20 meses; FAA liberou em 18/11/2020 (AD), EASA 27/01/2021. [A]
3. **Software do FCC (P12.1.2)**: MCAS exige os dois sensores; se AoA divergir mais de ~5,5° com flaps recolhidos, MCAS (e Speed Trim) é desabilitado até o fim do voo com indicação; **uma ativação por evento**; autoridade limitada de forma que o piloto controle com o manche; os dois FCCs rodam e se monitoram em todos os voos; monitoramento de comandos de trim errôneos (para qualquer causa, inclusive falha de AoA). [A]
4. **AOA DISAGREE** passa a funcionar (Display Software Block Point 1.5.1); teste de sistema de AoA; atualização de MMEL e CMR (tarefas de manutenção obrigatórias). [A]
5. **Fiação**: modificação de separação de feixes do comando do estabilizador. [A]
6. **Procedimentos e treinamento**: revisão de Runaway Stabilizer, Stab Trim Inoperative, Speed Trim Fail, Stabilizer Out of Trim; CBT/aula + treinamento prático obrigatório (JOEB: três TASEs — Stabilizer Trim, Runaway Stabilizer, FCC/MCAS); a Boeing recomendou treinamento em simulador (jan/2020). [A]
7. **Organizacional/regulatório**: FAA revogou (jan/2020) a delegação para emitir certificados de aeronavegabilidade individuais do MAX; reforma de certificação (Aircraft Certification Safety and Accountability Act, dez/2020 [B]); Boeing: comitê de segurança aeroespacial; troca de CEO (Muilenburg demitido 23/12/2019); DPA de US$2,5 bi. Recomendações NTSB ASR-19-01 (26/09/2019) sobre validação de premissas de resposta do piloto e priorização de alertas. [A/M]

## 4. Como a investigação foi conduzida (metodologia)

**Linha do tempo resumida**
- 29/10/2018 JT610. 1/11 FDR recuperado (32–35 m); 19 voos (69 h) lidos com ATSB, TSIB, NTSB. 6–7/11 OMB e AD. 10/11 Boeing nomeia MCAS. 28/11 relatório preliminar KNKT (78 pp.). 14/01/2019 CVR recuperado (30 m sob 8 m de lama).
- 10/03/2019 ET302; gravadores recuperados 11/03 (China contratada), lidos na BEA (Paris) a partir de 14/03; 17/03 ministro etíope cita "similaridade clara"; 04/04 relatório preliminar; Boeing confirma papel do MCAS nos dois acidentes.
- 27/03/2019 Boeing apresenta atualização de software; mai/2019 liberada após 360 h/207 voos de teste; jun/2019 FAA acha o cenário do microprocessador; 11/10/2019 JATR; 25/10/2019 KNKT final; 18/10–30/10/2019 mensagens da Boeing e audiência do CEO; 09/03/2020 relatório interino da ET302; jun/2020 relatório do Inspetor-Geral; 16/09/2020 relatório da Câmara; 18/11/2020 liberação FAA; 07/01/2021 DPA; 23/12/2022 relatório final da ET302 e comentários NTSB/BEA. [A]

**Métodos efetivamente usados** (para comparar com o que a ferramenta sugerir)
1. *Evidência dura primeiro*: leitura de FDR/CVR (comparação AoA E×D, trim, flaps, forças de coluna, IAS, stick shaker) → revelou o delta de 21° constante e o padrão de trim acoplado ao recolhimento de flaps.
2. *Linha do tempo estendida*: ampliou-se do voo do acidente para os 19 voos anteriores e para o AFML (manutenção) → achou a troca do sensor em 28/10 e o voo LNI043 com o mesmo padrão.
3. *Cadeia de manutenção/rastreabilidade de componente*: sensor → oficina (Xtra) → teste de instalação → registros e fotos.
4. *Reconstrução do projeto*: pedido à Boeing da arquitetura do MCAS e do FHA/SSA → comparação com o que a FAA aprovou → revisão de premissas (tempo de reação, classificação de falha) → testes de simulador com falha de AoA.
5. *Investigações paralelas independentes*: NTSB (premissas), JATR (certificação), EASA (RTS com testes próprios), Câmara/Senado, IG do DOT, DOJ, jornalismo investigativo (Seattle Times, 17/03/2019 e outras).
6. *Teste de hipótese pelo reparo*: o retorno ao serviço (voos de teste, stress em simulador) é que revelou defeitos latentes adicionais.
7. *Fatores humanos*: análise de CRM, checklists, treinamento, carga de alertas.
Quem descobriu o quê: KNKT/NTSB/Boeing engenheiros (delta de AoA e MCAS na JT610); Boeing (AOA DISAGREE inibido, nov/2017, não repassado); FAA test pilots (microprocessador, jun/2019); EASA (fiação, premissas de força do trim); Seattle Times (autoridade 0,6 → 2,5°); Câmara/DOJ (mensagens e ocultação à AEG); NTSB (premissas de resposta do piloto, ASR-19-01).

## 5. Perguntas que um bom investigador deveria fazer (para pontuar a ferramenta)
1. O que o FDR mostra do AoA esquerdo × direito, e desde quando (taxi)? Existe diferença antes do voo?
2. O que mudou na aeronave nos 3 dias anteriores? (troca de sensor; de onde veio; quem testou; como)
3. Por que o voo anterior (LNI043) sobreviveu com os mesmos sintomas? (jump-seat, cutout) E por que isso não foi registrado?
4. Qual sistema comanda o trim sem o piloto pedir? O que o manual/treinamento diz dele? Com quem verificar (Boeing, FAA AEG, engenheiros de certificação)?
5. Que insumos esse sistema usa? Há redundância/comparação entre sensores? Alerta de desacordo funciona?
6. Em que condições ele ativa/reseta; qual a autoridade; houve mudança de projeto durante o desenvolvimento?
7. Que premissa o projeto fez sobre a resposta do piloto e foi validada em simulador com falha real?
8. Por que o treinamento não incluiu isso (decisão comercial/regulatória)? Quem decidiu e com que informação a FAA?
9. Testar o fix proposto contra falhas além do cenário do acidente (microprocessador, fiação, forças do trim manual).
10. No ET302: o que é igual e o que é diferente (AoA 74,5°, stab trim cutout usado, religou o trim)? Hipótese de ave × elétrica — que evidência separa?

## 6. Fontes (URLs)
Primárias/oficiais (lidas ou consultadas diretamente):
- EASA, *Boeing 737 MAX Return to Service Report* (27/01/2021) — https://www.easa.europa.eu/sites/default/files/dfu/B737_Max_Return_to_Service_Report.pdf  (lido integralmente; base de datas, relatório KNKT/EAIB, solução e treinamento)
- NTSB, *Response to EAIB final report* (13/01/2023) — https://www.ntsb.gov/investigations/Documents/Response%20to%20EAIB%20final%20report.pdf  (lido integralmente)
- Câmara dos EUA, comunicado do relatório final (16/09/2020) — https://democrats-transportation.house.gov/news/press-releases/after-18-month-investigation-chairs-defazio-and-larsen-release-final-committee-report-on-boeing-737-max
- KNKT, relatório final PK-LQP (espelhos; não consegui abrir o PDF, 403/certificado) — https://asianaviation.com/wp-content/uploads/2018-035-PK-LQP-Final-Report.pdf ; https://www.aaiu.ie/sites/default/files/FRA/2018%20-%20035%20-%20PK-LQP%20Final%20Report.pdf
- KNKT, relatório preliminar (PDF acima de 10 MB, não lido) — http://jacdec.de/database/2018-10-29_PK-LQP-NTSC_Preliminary%20Report.pdf
- NTSB ASR-19-01 (26/09/2019), premissas de segurança do MAX — https://data.ntsb.gov/investigations/AccidentReports/Reports/ASR1901.pdf  (só resumo via notícias/press release: https://www-s.ntsb.gov/news/press-releases/Pages/NR20190926.aspx)
- JATR (11/10/2019) — https://www.flighttestsafety.org/images/JATR_Report_to_FAA_Oct_2019.pdf  (403; só resumos de imprensa: CNBC, Al Jazeera, AIN)
- DOJ, indictment Forkner (PDF escaneado, não legível) — https://justice.gov/opa/press-release/file/1442191/dl ; DPA da Boeing — https://contracts.justia.com/companies/boeing-191/contract/145803
Secundárias usadas:
- https://en.wikipedia.org/wiki/Lion_Air_Flight_610 ; https://en.wikipedia.org/wiki/Ethiopian_Airlines_Flight_302 ; https://en.wikipedia.org/wiki/Boeing_737_MAX_groundings ; https://en.wikipedia.org/wiki/Maneuvering_Characteristics_Augmentation_System
- Seattle Times, "12 problems" (27/10/2019) — https://projects.seattletimes.com/2019/boeing-737-max-12-problems/ ; matéria de 17/03/2019 (via resumos)
- Code7700 (tabela de eventos do JT610 em UTC) — https://code7700.com/case_study_lion_air_610.htm
- Fear of Landing — https://fearoflanding.com/accidents/accident-reports/lion-air-flight-610-the-final-minutes/
- Leeham News (Bjorn Fehrm; comentários de leitores = baixa confiança) — https://leehamnews.com/2018/11/28/indonesian-authorities-release-preliminary-lion-air-crash-report/ ; https://leehamnews.com/2019/11/01/bjorns-corner-analysing-the-lion-air-737-max-crash-part-1/
- Reportagens sobre ET302 final/NTSB: https://www.flightradar24.com/blog/aviation-news/aviation-safety/ethiopian-302-final-report/ ; https://airlinegeeks.com/2023/01/02/ethiopia-releases-final-boeing-737-max-accident-report-us-national-transport-and-safety-board-sees-significant-problems-with-the-report/

## 7. Ressalvas de qualidade
- Números exatos de MCAS (0,6°/2,5°, 9 s etc.), data do reparo na Xtra, conteúdo do FCOM (só sigla no glossário?) e detalhes do teste de Denpasar vêm de fontes secundárias; marcar como incertos se a ferramenta os usar.
- A causa do AoA errôneo na ET302 (ave × elétrica) é **disputada** entre EAIB e NTSB/BEA. Não penalizar a ferramenta por tratar como indeterminado.
- Classificação do modo de falha: Major (KNKT/EASA, envelope normal) vs Hazardous (Seattle Times/SSA original). Fontes divergem.
