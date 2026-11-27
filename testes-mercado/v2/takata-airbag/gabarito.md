# Gabarito: infladores de airbag Takata com nitrato de amônio que se rompem (2004–2017)

SÓ para o avaliador e para quem prepara o caso. Não repassar ao engenheiro cego nem ao agente Mundo.

Perspectiva do teste: engenheiro de segurança/qualidade de uma montadora cliente do fornecedor (Takata), sem acesso a dados internos do fornecedor além do que um cliente pediria; T0 = 11/jun/2014 (abertura da avaliação preliminar PE14-016 da NHTSA, um dia após a teleconferência de 10/jun). Prazo de teste: T0 a T0+30d.

**Escolha do T0 (documentada).** O primeiro incidente notificado (maio/2004, Alabama, Honda Accord 2002; tratado como anomalia isolada) e a série de 2007–2013 foram explicados na época por falhas de produção (prensa Stokes, rejeição automática desligada, umidade em Monclova). Um T0 em 2004 não teria dados alcançáveis em 30 dias e a verdade só emergiu com ~10 anos de campo. O T0 de jun/2014 é o primeiro momento em que há um padrão de campo (seis rupturas de passageiro, todas em Flórida/Porto Rico, em veículos fora das populações de campanhas anteriores) e uma coleta de peças começa; é onde um engenheiro de cliente realmente poderia chegar à causa-raiz física. A causa-raiz foi estabelecida na prática só em 2015–2016 (relatório do especialista da NHTSA, ITC/Orbital ATK, Fraunhofer/Takata); o teste comprime isso em 30 dias, supondo que o engenheiro peça os ensaios certos.

## 1. Problema real

Inflatores de airbag de motorista e passageiro da Takata, com propelente principal à base de nitrato de amônio estabilizado em fase (PSAN) sem secante, podem se romper ao disparar: a pressão da câmara sobe de ~40 MPa para 80–100 MPa no meio da queima e o corpo de aço se fragmenta, lançando estilhaços nos ocupantes. Começa com mortes isoladas desde 2009 (motoristas), é atribuído a falhas de produção, e a partir de 2013–2014 aparece em inflatores aparentemente bem fabricados, depois de muitos anos de exposição a calor e umidade (EUA: Flórida, Porto Rico, Havaí, Golfo). Resultado: maior recall automotivo da história (mais de 60–67 milhões de inflatores nos EUA em 19 montadoras; mais de 100 milhões no mundo até 2024); pelo menos 18–28 mortes nos EUA e 30–35 no mundo, centenas de feridos (NHTSA); Takata em recuperação judicial em jun/2017; multa e restituição de US$ 1 bilhão (plea, jan/2017).

## 2. Causas em camadas

**Física/química direta (mecanismo, consenso de Takata, Fraunhofer ICT, Penn State HPCL, Exponent/Honda, Orbital ATK/ITC e do perito da NHTSA, H. Blomquist)**
1. O corpo de aço rompe porque a pressão da câmara sobe muito acima do normal no meio da queima (excursão de pressão); o corpo atende ao projeto e rompe acima de 80–100 MPa.
2. A excursão ocorre porque a queima deixa de ser camada por camada: o propelente principal ("2004", pastilhas/wafers, tabletes ou batwing) desenvolveu poros/canais interconectados; o gás quente penetra neles e a superfície queimando aumenta de forma abrupta (queima porosa, "burning en masse").
3. Os poros surgem por degradação física, não química: ciclagem diária/anual de temperatura com o propelente úmido (acima de ~0,1–0,2% em massa) provoca um processo tipo maturação de Ostwald (partículas pequenas de PSAN se fundem às grandes), formando poros; o diâmetro das pastilhas cresce (28,5 mm → 29–29,7 mm) e a densidade geométrica cai. Sem umidade, ou com temperatura alta constante, o propelente seca e não degrada. A estabilização de fase (10% de nitrato de potássio) permanece íntegra; calor de explosão, DSC e cloro não mudam.
4. A umidade entra no inflador por difusão lenta (anos) através de O-ring, iniciador/squib e fita dos bocais, dirigida pela umidade absoluta do ar; os inflatores passam no teste de vazamento por hélio da produção (que mede principalmente permeação, não difusão). O propelente de reforço "3110" age como secante até certo teor (~1–2% de umidade) e, em temperatura acima de ~55–70 °C (carga solar), devolve água ao "2004".
5. O efeito é limiar e não linear: a pressão máxima até cai ligeiramente com o crescimento do diâmetro até um ponto de inflexão, depois sobe abruptamente. Mínimo observado de ~7–7,5 anos; maioria após 10+ anos. Tempo até risco (Exponent/NHTSA): Zona A (quente e úmida) 6–9 anos, Zona B 10–15, Zona C 15–25.
6. Fatores moduladores: absoluta umidade regional (Flórida/PR/HI/Golfo), radiação solar e temperatura de pico na cabine (varia por plataforma de veículo), idade, variante do inflador (>20 variantes) e variabilidade de fabricação e vedação (compressão do O-ring).

**Projeto e produção/qualidade**
- Escolha do nitrato de amônio como propelente (barato, gasoso, menos resíduo), sabidamente higroscópico, solúvel e com mudanças de fase; mitigado por estabilização com nitrato de potássio, mas sem secante dentro do inflador e com vedações que não bloqueiam difusão por uma década. Secante só em gerações posteriores (e a segurança delas foi exigida pela NHTSA a demonstrar até 2019).
- Duas populações (Blomquist): "alfa" (ruptura precoce por problemas de fabricação: densidade baixa do propelente por prensa Stokes em Moses Lake jun/2000–out/2001, função de rejeição automática desligada ou defeituosa até set/2002, propelente de Monclova exposto à umidade, e PSDI com densidade inicial baixa) e "beta" (inflatores fabricados conforme especificação e aprovados nos testes de lote, que degradam em campo). As explicações sucessivas da Takata para a população alfa (manuseio, prensa, Monclova) "se encaixavam" nos casos iniciais e atrasaram o reconhecimento do mecanismo beta por ~5–6 anos; os recalls de 2008–2013 foram escopados por lote.
- Rastreabilidade deficiente (registros de lote incompletos, 2001–2003; Monclova).

**Qualificação/validação**
- A validação padrão da indústria (ciclo de temperatura e umidade de curta duração; envelhecimento a calor seco; teste de vazamento por hélio) não detecta o mecanismo: um ciclo típico de alta umidade move ~1/40 da umidade típica de peças de campo; calor seco seca o propelente. Nenhum ensaio exigido reproduzia ciclagem de umidade de longo prazo com carga solar.
- Relatórios de validação (DV/PV) e dados de ensaio entregues às montadoras desde cerca de 2000 foram manipulados: executivos da Takata mandavam "XX" (remover/alterar) dados de ruptura e de balística, pressão e gases (indiciamento de dez/2016, 2:16-cr-20810, E.D. Mich.). Segundo ex-funcionários (NYT, nov/2014), em 2004 a Takata fez testes secretos em 50 inflatores de sucata (2 trincaram) e apagou os dados.

**Organizacional/regulatória/cultura de dados**
- Fornecedor com poder sobre a química e os dados de ensaio; montadoras especificavam por desempenho e confiavam em certificados; ações de campo conduzidas por montadora, região e lote, sem troca de dados entre montadoras. Recall escopado por lote/região em vez de por mecanismo; ampliações sucessivas após novas rupturas fora do escopo (honda: 6 ampliações em 2009–2011; "regional recalls" de alta umidade em 2014; só em nov/2014 a NHTSA exigiu campanha nacional para motorista; Takata recusou DIR de motorista até maio/2015).
- Takata reteve dados e não assumiu a causa; NHTSA precisou de ordens especiais (out/nov 2014), análise de engenharia (fev/2015), ordem de consentimento (nov/2015) e Ordem de Remédio Coordenado (nov/2015) para forçar o ritmo; a produção de peças de reposição era o gargalo (85 mil kits por semana em out/2014).
- Pressão de custo e de aceitação por montadoras (documento citado em relatório do Senado: "Ford com uma arma na cabeça teve que aceitar nitrato de amônio") (REAL-reportado).

## 3. Como a investigação foi conduzida

- 2004–2013: ocorrências isoladas atribuídas a manufatura; recalls de Honda escopados pela explicação da Takata (3.940 veículos em nov/2008; ampliações em jun/2009, jul/2009, fev/2010, abr/2011, dez/2011; Recall Query RQ09-004 da NHTSA, nov/2009, encerrado em fev/2010).
- 2012: Honda começa a coletar exemplares de inflador de passageiro (fev/2012).
- Mai–jun/2014: três queixas de proprietários à NHTSA (ago/2013–abr/2014) + três eventos informados pela Takata; todos Flórida/Porto Rico. 10/jun: teleconferência NHTSA–Takata–montadoras; coleta de peças em FL, HI, PR, USVI. 11/jun: PE14-016. Out–dez/2014: ordens especiais e gerais da NHTSA; campanhas regionais convertidas em recalls e ampliadas (TX, LA, MS, AL, GA); 18/nov: NHTSA exige campanhas nacionais de motorista.
- Dez/2014: dez montadoras formam o Independent Testing Coalition (ITC), que contrata a Orbital ATK (investigação de 13 meses, 20 mil horas, árvore de falhas com mais de 50 blocos, estatística do banco MEAF da Takata, modelagem e experimentos; relatório de set/2016). Honda contrata a Exponent (modelo de umidade 2004Flux, limiar de 8%). A Takata contrata Fraunhofer ICT (Alemanha) e Penn State HPCL. NHTSA contrata perito (H. Blomquist, ex-TRW) e testes na Battelle, 3D Engineering e Transportation Research Center.
- Métodos de laboratório: ensaio balístico em tanque de milhares de retornos de campo (mais de 245 mil até mai/2016, 660 rupturas = 0,27%; 35 mil dissecções; 15 mil CT scans), CT para medir diâmetro das pastilhas sem desmontar, medição de umidade (Karl Fischer), SEM/porosimetria/XRD/DSC, vaso fechado (burn rate), radiografia em tempo real, ensaios de difusão/permeação de vedações, ciclagem com propelente úmido e seco. Análise estatística por região (condado), idade, plataforma e lote.
- Resultado: consenso de três laboratórios independentes verificado pelo perito da NHTSA (maio/2016). NHTSA: ordem de consentimento (nov/2015), emenda (4/mai/2016) com declaração escalonada de defeito de todos os infladores frontais de PSAN sem secante até 31/dez/2019.
- DOJ: investigação criminal (2015–2016); denúncia de três executivos (7/dez/2016, anunciada 13/jan/2017) e acordo de US$ 1 bi (US$ 25 mi multa, 125 mi vítimas, 850 mi montadoras).

## 4. Solução e contenção reais

- **Contenção:** ações regionais de coleta/substituição (jun/2014) em Flórida, Havaí, Porto Rico, Ilhas Virgens; ampliação ao Golfo; campanhas nacionais para motorista (dez/2014); priorização por idade, região (HAH, depois zonas A/B/C), posição (motorista maior gravidade; um em dez rupturas de motorista fatal) e presença de dois infladores; Ordem de Remédio Coordenado para acelerar reposição com fornecedores alternativos (Autoliv, Daicel, ZF TRW); avisos de "não dirigir" para veículos de maior risco (a partir de 2016–2017, em casos específicos); peças de reposição "batwing" do mesmo propelente foram usadas como provisório e depois recolhidas (solução provisória que prolonga o risco).
- **Correção técnica:** substituir os infladores por outros de química sem nitrato de amônio ou com secante validado; Takata proibida de fabricar novos infladores PSAN sem secante e obrigada a demonstrar a segurança dos com secante até 2019 (a NHTSA recusou petições de inconsequência, 2020–2021). Toyota, Mazda e Honda passam a evitar PSAN.
- **Correção sistêmica:** ordem de consentimento com monitor independente; plea com monitor por 3 anos; revisão de ensaios de qualificação para incluir envelhecimento realista (ITC: estudo de envelhecimento com 1920 ciclos; modelo preditivo de 2019); troca de dados entre montadoras e agência; reforço do acompanhamento de campo (vigilância de retornos); mudança da cultura de confiança em certificados do fornecedor.
- **Lições:** (1) falhas em campo que não casam com o escopo anterior exigem rever a explicação, não ampliar por lote; (2) validação de curta duração não prevê degradação de uma década: o ensaio de qualificação deve reproduzir o mecanismo de uso (umidade absoluta, ciclagem, carga solar); (3) um propelente higroscópico exige vedação à difusão ou secante; (4) dados de ensaio do fornecedor precisam ser verificados na origem (dados brutos); (5) campanhas por mecanismo/risco e não por lote; (6) contenção interina com critério de retirada e prioridade por gravidade; (7) disclosure e cultura de segurança: ocultar rupturas de laboratório é criminoso; (8) peça de reposição igual restaura o risco.

## 5. Linha do tempo

| Data | Evento |
|---|---|
| jun/2000 | Início da produção do propelente (prensa Stokes em Moses Lake até out/2001) |
| 2000 em diante | Takata conhece rupturas em ensaios de laboratório e omite/altera dados nos relatórios às montadoras (DOJ) |
| set/2002 | Intertravamento instalado na prensa (rejeição automática) |
| fev–abr/2004 | Primeiras manipulações de dados citadas pelo DOJ; mai/2004 ruptura no Alabama (Honda Accord 2002), tratada como anomalia |
| verão 2004 | Testes secretos de 50 infladores de sucata em Auburn Hills (2 trincaram) (ex-funcionários, NYT) |
| fev/2007 | Ruptura no Arizona (Honda Civic 2001) |
| 11/nov/2008 | Primeira campanha por ruptura (Honda 08V-593, 3.940 veículos) |
| 2009–2011 | Mortes de motoristas (maio e dez/2009), cinco ampliações, Recall Query RQ09-004 (nov/2009) |
| out–nov/2011 | Primeira ruptura de passageiro (Japão, sucata); Porto Rico |
| abr/2013 | Takata declara defeito em passageiro (prensa/auto-reject e Monclova) |
| ago/2013–mai/2014 | Três queixas de proprietários + três eventos informados; todos Flórida/Porto Rico |
| 10–11/jun/2014 | Teleconferência NHTSA–Takata–montadoras; coleta; PE14-016 (T0 do teste) |
| 23/jun/2014 | Sete montadoras anunciam ações (mais de 3 milhões); Takata cita excesso de umidade |
| 30/out–18/nov/2014 | Ordens especiais e gerais da NHTSA; 18/nov exige campanha nacional de motorista; 6/nov NYT: testes secretos de 2004 |
| dez/2014 | ITC é criado; contrata Orbital ATK |
| 24/fev/2015 | PE14-016 vira EA15-001 |
| 18/mai/2015 | Takata declara defeito nacionalmente (15E-040 a 043) |
| 5/jun/2015 | NHTSA abre processo de remédio coordenado |
| 3/nov/2015 | Ordem de consentimento (US$ 200 mi) e Ordem de Remédio Coordenado |
| 4/mai/2016 | Emenda: declaração escalonada até 31/dez/2019; relatório do perito da NHTSA |
| 22/jul/2016 | Relatório técnico da Takata (com Fraunhofer ICT) |
| set/2016 | Relatório da Orbital ATK para o ITC (três fatores) |
| 7/dez/2016 e 13/jan/2017 | Denúncia de três executivos; acordo de US$ 1 bi |
| 26/jun/2017 | Takata pede falência; adquirida pela Key Safety Systems (2018) |
| 2019–2021 | Modelo preditivo de envelhecimento (Northrop Grumman/ITC); NHTSA nega petições de inconsequência (GM, Ford, Mazda) |
| 2024 | Mais de 100 milhões de infladores recolhidos; 28 mortes nos EUA e 35 no mundo |

## 6. Fontes

1. NHTSA, "Historical Timeline of Events Regarding Takata Inflator Ruptures" (Frank Borris, 22/out/2015): https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/nhtsa_historical_timeline_takata_inflators.pdf (cópia em web.archive.org). Fonte primária.
2. NHTSA, Consent Order EA15-001 (maio/2015): https://www.nhtsa.gov/sites/nhtsa.dot.gov/files/documents/consent-order-takata-05182015_0.pdf
3. NHTSA, Coordinated Remedy Order (nov/2015): https://www.nhtsa.gov/sites/nhtsa.dot.gov/files/documents/nhtsa-coordinatedremedyorder-takata.pdf
4. Expert Report of Harold R. Blomquist, Ph.D., NHTSA (2016): https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/expert_report-hrblomquist.pdf
5. TK Holdings, "Technical Report on the Current Status of the Takata Root Cause Evaluation Effort", 22/jul/2016 (inclui trabalho Fraunhofer ICT): https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/takata-fraunhoferict-research_summary.pdf
6. Orbital ATK para o ITC, "Takata Inflator Rupture Root Cause Summary Report", set/2016: https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/orbital_atk_research_summary.pdf
7. NHTSA, Fact Sheet: May 2016 Takata Recall Expansion: https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/20160504-factsheet-may2016-takata-recall-expansion.pdf
8. Federal Register, GM Denial of Consolidated Petition (27/nov/2020): https://www.federalregister.gov/documents/2020/11/27/2020-26148/ ; Mazda (26/jan/2021): https://www.federalregister.gov/documents/2021/01/26/2021-01539/
9. DOJ, Indictment, U.S. v. Tanaka, Nakajima, Chikaraishi (2:16-cr-20810, E.D. Mich., 7/dez/2016): https://www.justice.gov/media/876546/dl
10. NYT (H. Tabuchi) 6/nov/2014 "Takata Saw and Hid Risk in Airbags in 2004, Former Workers Say"; NYT 12/set/2014 "Air Bag Flaw, Long Known, Led to Recalls"; reportagens Boston Globe/Fortune/CBS sobre os testes secretos de 2004 (via busca).
11. Wikipedia, "Takata Corporation": https://en.wikipedia.org/wiki/Takata_Corporation
12. Northrop Grumman Innovation Systems, "Predictive Aging Model Final Report" (out/2019): https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/ngis_takata_investigation_final_report_oct_2019.pdf (só identificado, não lido).

## 7. Divergências entre fontes

- Primeiro incidente: NHTSA cita maio/2004 (Honda Accord 2002) mas outras fontes dão modelo 2001; a NHTSA considera "o primeiro que se relaciona ao defeito atual" fev/2007 (Arizona).
- Número de ruptura/mortes: NHTSA em 2015 contava 7 mortes nos EUA, depois 18 (2020–21), 28 nos EUA e 35 no mundo (2024). Wikipedia cita 16 mortes em 2017.
- A causa: Takata (jul/2016) enfatiza migração de umidade, crescimento de grãos e "queima porosa por limiar", e que fabricação não é a causa dos casos de campo; ITC/Orbital ATK lista três fatores necessários (PSAN sem secante, ciclagem térmica prolongada com umidade, vedação inadequada); NHTSA/Blomquist resume em "vedação marginal permite entrada de ar úmido e a ciclagem degrada fisicamente o propelente". Todos concordam na essência; divergem na ênfase (projeto da vedação vs propelente) e nos modelos (Exponent: limiar de 8% 2004Flux; Takata: IBR/diâmetro).
- Fraunhofer e Exponent têm interesses (contratados pela Takata e pela Honda, respectivamente); o ITC é financiado por montadoras; o perito da NHTSA fez a verificação independente.
- A Takata/ITC divergiram em 2015–2016 sobre o grau em que variabilidade de fabricação contribui nas peças de campo; ex-funcionário da Takata disse a Reuters que problemas de validação dos primeiros PSAN "não são a causa raiz das rupturas de campo".
- Datas de recalls (dois conjuntos: 3.940 vs ~4.000; 440 mil vs 500 mil em 2009).
- O momento em que a Takata e a Honda sabiam: ex-funcionários e o DOJ dizem que a Takata sabia de rupturas em laboratório desde 2000; a Honda diz ter sido enganada.
- O papel da vedação: a Takata destaca a difusão como mecanismo dominante de ingresso de umidade e a limitação do teste de hélio; a Orbital ATK e NHTSA consideram a vedação inadequada como fator necessário (design).
