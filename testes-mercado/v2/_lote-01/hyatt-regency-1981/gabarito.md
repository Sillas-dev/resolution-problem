# Gabarito — Colapso das passarelas suspensas do Hyatt Regency, Kansas City (17/07/1981)

SÓ PARA O AVALIADOR. Não entregar ao engenheiro cego nem ao agente Mundo (o Mundo usa só o `oraculo.md`).

Base principal: relatório NBS BSS 143 / NBSIR 82-2465 (Marshall, Pfrang, Leyendecker, Woodward, mais Reed, Kasen, Shives; maio de 1982), lido na íntegra no texto principal (capítulos 1 a 11). Fontes secundárias para o processo/responsabilidade (Texas A&M/Online Ethics Center, PDHengineer, ASCE, Wikipedia). Ver seção 7.

## 1. Resumo em cinco linhas
Às 19h05 de sexta-feira, 17/07/1981, durante um concurso de dança com 1.500-2.000 pessoas no átrio, as passarelas do 2º e do 4º andares caíram (a do 4º sobre a do 2º, ambas até o térreo); a do 3º, deslocada lateralmente, ficou. Morreram 114 pessoas (NBS: 113) e ~200 ficaram feridas (NBS: 186; outras fontes 188-216). A falha começou na conexão entre a viga-caixa do 4º andar e a haste que a prende ao teto (provável origem: ponta leste da viga-caixa central, local 9UE): a porca e a arruela atravessaram a viga-caixa porque a solda longitudinal entre os dois perfis U partiu e as mesas dobraram. A carga real no momento era só ~53% da carga de projeto exigida pelo código (31% da capacidade última esperada de uma conexão bem projetada); a conexão tinha capacidade última de ~18,6 kips contra ≥68 kips esperados. Duas camadas de causa: detalhe de conexão deficiente desde o projeto (~60% do exigido) e mudança de arranjo das hastes (contínua para interrompida) na fase de desenhos de oficina, que dobrou a carga na conexão do 4º andar, aprovada sem cálculo por falha de comunicação e de revisão.

## 2. Causas em camadas

### Camada 1 — Física / estrutural direta (mecanismo)
- Cada viga-caixa = dois perfis MC8x8.5 soldados ponta de mesa com ponta de mesa. A haste de Ø1¼ pol (32 mm) atravessa furos nas duas mesas; a porca + arruela apoiam na face inferior da mesa inferior, no plano da ponta das mesas (excêntrico em relação às almas), sem enrijecedor nem chapa de apoio.
- Sob carga de tração na haste: a mesa inferior é puxada para baixo pela arruela, a solda longitudinal (penetração rasa, ~1,5-2,8 mm, geometria "flare-V" sem preparação de junta nem abertura de raiz) trinca entre os furos e depois entre o furo externo e a extremidade da viga, as mesas giram (rótula plástica na alma), a arruela/porca desliza em "slip-stick" e atravessa; depois a mesa superior também. Arruelas (temperadas) fraturam em parte dos casos, após o pico.
- Origem da sequência: 9UE (simetria especular das distorções em torno da viga 9U; hastes do lado leste sem distorção; hastes do lado oeste dobradas para oeste, indicando que o lado leste cedeu primeiro). As seis conexões do 4º andar eram "candidatas": capacidade última média 18,6 kips (83 kN), faixa 18,2-19,3 kips; carga estimada no colapso até 21,4 kips (8UE), e a carga permanente sozinha (~18,9 kips em 8UE) já igualava a capacidade. Sem reserva, a falha de uma conexão redistribuiu carga e provocou colapso progressivo (sem redundância, sem caminho de carga alternativo).
- Cargas no momento: peso permanente médio 17,75 kips por vão (~8% acima do nominal), ~40 pessoas na passarela do 2º andar (vídeo), limite superior de 63 pessoas nas duas passarelas. Dinâmica da dança/passos: desprezível (cerca de 1% de acréscimo na haste).

### Camada 2 — Projeto
- Detalhe original (desenhos de contrato, hastes contínuas atravessando as vigas-caixa do 4º e terminando sob a do 2º): já deficiente. Capacidade última esperada ~20,5 kips (arranjo de haste única) contra ≥33,9 kips (1,67 x 20,3) exigidos por AISC/código de Kansas City: ~60% do exigido. A passarela do 3º andar (haste única, carga de projeto 23,1 kips) teria ~53%: era a mais crítica no desenho original; sobreviveu porque não recebeu a mudança e recebeu menos gente.
- Detalhe fora do Manual AISC; cargas concentradas aplicadas excêntricas; sem enrijecedores/chapas de apoio; capacidade não validada por cálculo nem por ensaio; solda de penetração parcial sem a garganta mínima de 3 mm da pré-qualificação AWS D1.1-79 (penetração média 2,2 mm), compensada em parte por pontos de solda internos não detalhados.
- Mudança construtiva (desenho de oficina nº 30 e de montagem E-3, jan-fev/1979): duas hastes deslocadas 4 pol (102 mm), uma do teto à viga-caixa do 4º, outra da viga do 4º à viga do 2º. Resultado: a viga-caixa do 4º passou a transmitir à haste superior a soma das cargas dos dois níveis; carga de projeto na conexão do 4º andar subiu de 20,3 para 40,7 kips (181 kN). Capacidade como construída ≈ 27% da esperada para conexão conforme AISC (18,6/68); a literatura arredonda "30%".
- Haste do 4º ao teto (Ø32 mm, A36, admissível 21,3 kips) também inadequada para 40,7 kips; hastes do 3º andar inadequadas.
- Falta de redundância no sistema de suspensão.

### Camada 3 — Processo, comunicação, responsabilidade profissional
- Os desenhos de contrato eram conceituais quanto às conexões aço-aço; não indicavam cargas nas conexões. Esboços preliminares do projetista, com cargas e informação do detalhe, não foram transmitidos ao fabricante.
- Custom/AISC: ligações aço-aço tradicionalmente ficam a cargo do fabricante, mas o contrato/desenhos não deixavam isso explícito nem exigiam cálculo e selo. O fabricante (Havens) passou os desenhos incompletos a um detalhista externo (WRW), que supôs que a conexão estava projetada e não calculou; como não havia cargas indicadas, a conexão não foi sinalizada para verificação.
- Motivação da mudança (fabricante): hastes longas (teto até o 2º andar) pouco disponíveis, rosqueamento da haste inteira, porca do 4º a instalar com andaimes e risco de dano às roscas durante a montagem. Telefonema: o fabricante afirma ter avisado o escritório de projeto; o escritório nega ter recebido a ligação (Online Ethics Center adota a premissa de que o telefonema ocorreu). Em qualquer caso, a mudança aparece nos desenhos de oficina e de montagem enviados ao escritório de projeto.
- Revisão de desenhos de oficina: 42 desenhos recebidos em 16/02/1979 e devolvidos carimbados em 26/02/1979 (dez dias), sem cálculo da conexão; técnico do escritório revisou sem detalhar/calcular; engenheiro associado fez conferência por amostragem; engenheiro principal selou sem verificar. O engenheiro de projeto (Duncan) só obteve registro profissional em 27/02/1979 (relato Texas A&M). Chefe de escritório supervisionava ~10 associados, cada um com 6-7 projetos.
- Responsabilidade contratual difusa: dono (Crown Center), operador (Hyatt), arquiteto (PBNDML), engenheiro estrutural (Gillum-Colaco / Jack D. Gillum & Associates, "G.C.E."), gerente (Concordia), construtor (Eldridge), fabricante/montador (Havens). Especificação: nenhuma fabricação antes da aprovação dos desenhos de oficina pelo engenheiro estrutural. O escritório pediu três vezes representação em obra; o dono recusou por custo.
- Oportunidades perdidas: (a) revisão da Prefeitura focada em resistência ao fogo (gesso acartonado acrescentado em abril/1978), sem revisão estrutural das conexões; (b) inspeção da obra: conexões parafusadas das passarelas "inacessíveis" e não verificadas com torquímetro; relato de montadores recusando trabalhar na ponte do 4º por comentário de inspetores (diário nº 344, 30/10/1979); (c) colapso parcial da cobertura em 14/10/1979 (durante a obra): o dono contratou Seiden-Page só para a cobertura; o escritório prometeu (20/10/1979) revisar todas as conexões de aço do átrio e enviou relatórios tranquilizadores, sem detectar o problema das passarelas.
- Contexto: obra em ritmo acelerado ("fast track"), sem processo de gestão de mudanças para desenhos de oficina; passarelas com a mesma conexão repetida nas três.

## 3. Soluções e lições reais
- Imediato: as passarelas restantes/remanescentes foram removidas (a do 3º andar na noite de 22-23/07/1981). O átrio foi reconstruído; a nova passarela do 2º andar foi sustentada por colunas (suspensão por hastes eliminada); as demais não foram refeitas. A cobertura foi reforçada.
- Técnicas: projetar e verificar toda conexão com carga concentrada; enrijecedores/chapas de distribuição; evitar excentricidade; priorizar caminhos de carga redundantes; considerar peso permanente real (acabamentos, gesso, argamassa).
- Processo/profissional: o engenheiro estrutural responsável é responsável por revisar (ou delegar formalmente e verificar) os desenhos de oficina, em especial as conexões; indicar cargas de conexão nos desenhos de contrato; controle formal de mudanças (toda alteração de detalhe estrutural passa por cálculo, em escrito, com selo); não aprovar por telefone; revisão independente e escopo claro quando há incidente (a cobertura em 1979 era uma oportunidade de revisão geral). A ASCE adotou política de que o engenheiro estrutural é responsável pelo projeto, incluindo a revisão dos desenhos de oficina. A Codes Administration de Kansas City virou departamento próprio (equipe dobrada).
- Resultado legal/profissional: queixa do Missouri Board (03/02/1984) contra Duncan, Gillum e G.C.E.; audiência de ~26 semanas no Administrative Hearing Commission; considerados culpados de negligência grave, má conduta e conduta antiprofissional (1984 ou 1985, ver divergências); Duncan e Gillum perderam o registro no Missouri (depois também no Texas) e a firma perdeu o certificado de autoridade; perda de associação à ASCE (conforme fontes). Júri/grande júri: sem acusação criminal. Cíveis: mais de 300 ações, >US$ 100-140 milhões pagos (valores variam).

## 4. Como a investigação foi conduzida (reconstrução)

### 4.1 Hipóteses iniciais (circularam nos primeiros dias; ver PDHengineer, Online Ethics Center)
1. Sobrecarga de pessoas / carga dinâmica pela dança (ressonância).
2. Arruelas não instaladas (arruelas ausentes nos locais 8UE e 9UE foram notadas desde 22/07).
3. Falha de solda (viga-caixa, cantoneiras, soldas de campo nas chapas embutidas).
4. Falha de ancoragem no teto/coberta (o colapso parcial da cobertura em 1979 pesava).
5. Defeito de material (aço, hastes), qualidade do concreto da laje, fadiga.
6. Desalinhamento dos apoios/assentos de extremidade (havia chapas embutidas desalinhadas ~45 mm no 4º andar, linha 7).
7. Pelo lado da imprensa: o consultor contratado pelo Kansas City Star (Wayne Lischka, Simpson Gumpertz & Heger) comparou desenhos de contrato com desenhos de oficina e identificou a mudança das hastes em poucos dias.

### 4.2 Passos do NBS (datas do relatório)
- 20/07: gabinete do senador Eagleton pede ajuda ao NBS; prefeito Berkley também; 21/07 dois engenheiros do NBS chegam; 22/07 pedido formal do prefeito para determinar a "causa mais provável"; 24/07 carta dos senadores e deputado endossando investigação independente.
- 22/07: dois engenheiros fazem visita geral ao átrio (hastes do 4º ao teto; notam ausência de arruelas em 8E e 9E). Na noite de 22-23/07 a passarela do 3º é removida (antes, o dono mede vibração).
- 24/07: ordem do Circuit Court de Jackson County: destroços sob custódia, proibido tocar/marcar/tirar impressões. 29/07: primeiro acesso do NBS aos destroços (armazém 28th & Warwick): só observação visual, fotos, medidas.
- 05/08: levantamento topográfico do átrio (hastes remanescentes, apoios, pontos de impacto). 07 e 10/08: consulta aos desenhos de oficina no escritório do dono; 02/09 NBS recebe custódia dos desenhos. 04 e 25/09: diários do arquiteto. 03/09: pesagem dos vãos com células de carga (autorização do dono). Não obtiveram cálculos de projeto nem ordens de mudança (pedido via gabinete do prefeito sem sucesso).
- Análise do vídeo da KMBC TV: ~40 pessoas na passarela do 2º, limite superior de 63 nas duas.
- Paralelamente: construção de réplicas e ensaios (a partir de ~agosto/setembro), pois não havia desenhos as-built, nem material dos destroços no começo, nem cálculos: por isso variaram parâmetros (processo de soldagem, penetração, comprimento da solda interna, arruela presente/ausente/temperada, orientação e forma da porca, carga inicial, haste única x dupla, cantoneira).
- 18/09 pedido formal ao dono para retirar amostras; 27/10 pedido aos comitês de advogados de autores e réus; 28/10 ordem modificada (Jackson County + US District Court W.D. Missouri); 03-05/11 retirada das amostras (vigas, hastes, porcas e arruelas, 24 testemunhos de laje, réplicas de superfícies de fratura em fita de acetato de celulose); 06/11 chegada a Gaithersburg; 30/11 e 16-17/12 pedido e retirada de quatro superfícies de fratura da mesa inferior do 4º andar para MEV.
- Conclusões divulgadas em fevereiro de 1982 (UPI 26/02/1982); relatório publicado em maio de 1982.

### 4.3 Programa de ensaios NBS (números)
- 60 vigas-caixa curtas (últimos ~560 mm) e 7 vigas-caixa completas fabricadas no NBS (perfis MC8x8.5 de uma mesma corrida, um soldador experiente reproduzindo o aspecto das soldas dos destroços); mais 1 viga completa (9M, do 3º andar) e 4 curtas dela. Pintura de cal interna para ver fissuras.
- Fissuração: solda externa entre furos trinca com 5-7,5 kips na haste superior; solda da ponta, a 8-10 kips; deformação visível da alma a 10-12 kips; pico com fratura da solda entre furo externo e extremidade; depois mesas dobram.
- Capacidade: P (kips) = 13,18 + 0,0391 A (A = área de solda em mm², r=0,87, 35 ensaios); média das seis conexões do 4º: 18,6 kips (81-86 kN médios); haste única ≈ +2,0 kips (≈20,5 kips); sem arruela ≈ -2,5 kips; arruela não temperada ≈ -2,0 kips; penetração rasa x funda ≈ 2,5 kips; processo de soldagem irrelevante (<~5%); orientação da porca, espessura da arruela, posição da solda interna, cantoneira, carga inicial na haste: irrelevantes; porca com chanfro arredondado: leve redução.
- Viga real 9M: primeira falha a 19,4 kips; segunda a 16,2 kips; arruelas reais fraturaram após o pico; resultados dentro ou perto da banda de 95%, tendendo ao limite superior (perfil real ligeiramente mais pesado).
- Materiais: aço A36 conforme; solda com porosidade e penetração média 2,2 mm; fractografia: ruptura dúctil, sem fadiga, trincas pré-existentes sem relação comprovada com a origem; arruelas temperadas; concreto 5.030 psi médio (exigência 3.000 psi).
- Dinâmica: frequência vertical 6,6-7,1 Hz, horizontal 2,87-3,2 Hz; cadência da música ~1,1 Hz; acréscimo dinâmico por pessoa ~95 lb (0,6x o peso); impacto de calcanhar ≤ ~1% da carga na haste; modelo validado com vibração medida da passarela do 3º.

### 4.4 Como se chegou à conexão (lógica)
Simetria das deformações e hastes dobradas só no lado oeste mostraram o lado leste do 4º andar como origem; os testes mostraram que o modo de falha reproduzível era "arrancamento" da haste da viga-caixa; o cálculo mostrou que a capacidade ensaiada era comparável ou menor que a carga permanente; a comparação entre desenhos de contrato e de oficina mostrou o arranjo interrompido; o cálculo de código mostrou que mesmo o detalhe original não passava.

## 5. Linha do tempo
- 1976 dono inicia projeto; jul/1976 Gillum-Colaco escolhido; 10 e 16/03/1978 notas da Codes Administration (fogo); 30/03/1978 desenhos de planta; 04/04/1978 contrato com o arquiteto e reunião Codes/arquitetos (gesso); 12/05/1978 S405.1 (detalhe de aço); 28/08/1978 especificações emitidas; 19/12/1978 subcontrato Eldridge-Havens.
- Jan-fev/1979 desenhos de oficina (07/01 a 09/02/1979); 16/02 42 desenhos recebidos pelo escritório; 26/02 devolvidos carimbados; 27/02 Duncan obtém registro.
- 08-15/08/1979 montagem das pontes; 26/09/1979 concreto lançado (diário); 14/10/1979 colapso parcial da cobertura; 16/10 Seiden-Page; 20/10 carta de Gillum; 30/10 diário nº 344.
- 01/07/1980 abertura do hotel.
- 17/07/1981 19h04 banda volta; 19h05 colapso; 19h08 1ª chamada ao corpo de bombeiros; 03h15 de 18/07 primeiro vão içado; 04h30 último sobrevivente retirado; 07h45 último vão.
- 20-22/07 NBS acionado/prefeito; 22-23/07 passarela do 3º removida; 24/07 ordem judicial; 29/07 acesso aos destroços; 05/08 levantamento; 03/09 pesagem; 28/10 ordem de amostras; 03-05/11 retirada; 16-17/12 superfícies de fratura; fev/1982 conclusões; maio/1982 relatório.
- 03/02/1984 queixa do Missouri Board; audiência ~26 semanas; decisão (1984/85) com perda de licenças.

## 6. Dados-chave de calibração para o avaliador
- Carga na conexão no colapso (21,4 kips) = 53% da carga de projeto do código (40,7 kips) = 31% da capacidade última esperada (68 kips). O "31%" e o "53%" aparecem no mesmo relatório; ambos corretos, bases diferentes.
- Original (haste única): ~20,5 kips de capacidade = ~60% de 33,9 kips. Como construído: 18,6 kips = ~27% de 68 kips ("30%" na literatura).
- Qualidade de execução não foi causa inicial; solda abaixo do detalhe especificado mas compensada por pontos internos.

## 7. Fontes
1. NBS BSS 143 (lido na íntegra do texto principal): https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf (apêndice NBSIR 82-2465A e relatório NBSIR 82-2465: https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir82-2465.pdf e https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir82-2465A.pdf; não lidos individualmente, mas BSS 143 tem o mesmo conteúdo do texto principal).
2. NIST, página do caso: https://www.nist.gov/el/walkway-collapse-kansas-city-missouri-1981
3. PDHengineer, "Engineering Ethics: Kansas City Hyatt Walkway Collapse" (prévia): https://pds.pdhengineer.com/data/previews/pdf/et/1/ET-1018.pdf
4. Texas A&M / Online Ethics Center (cópia lida via The Engineer / engineering.com e KSU): https://mobile.engineering.com/amp/175.html ; https://faculty.ksu.edu.sa/sites/default/files/hyatt_regency_walkway_collapse_-_communication_case_study.pdf ; Online Ethics Center: https://onlineethics.org/node/44241 (página do OEC não acessível por erro de certificado; conteúdo equivalente lido por cópias).
5. ASCE Civil Engineering Magazine, jan/2007: https://www.asce.org/publications-and-news/civil-engineering-source/civil-engineering-magazine/article/2007/01/the-hyatt-regency-walkway-collapse
6. Wikipedia: https://en.wikipedia.org/wiki/Hyatt_Regency_walkway_collapse (uso apenas como referência para fatos secundários).
7. Linda Hall Library: https://www.lindahall.org/about/news/scientist-of-the-day/hyatt-regency-walkways-collapse/ ; Engineers Universe: https://engineersuniverse.com/case-studies/hyatt-regency-walkway-collapse-1981 ; Knott Laboratory: https://knottlab.com/cases/hyatt-regency-walkway-collapse/
8. Decisão do Missouri Board / Administrative Hearing Commission: NÃO localizada online (buscas não retornaram o texto); detalhes jurídicos vêm de fontes secundárias.

## 8. Divergências entre fontes
- Mortos: NBS 111 + 2 posteriores = 113; ASCE/Wikipedia/OEC 114. Feridos: NBS 186 (resumo) ou 188 (texto); outras fontes ">200" ou 216.
- Ocupação do 4º andar: testemunhas 40-50 (ou ~12); NBS (vídeo) estima limite superior de 3-4 por vão (63 no total das duas passarelas); fonte secundária (Structure Magazine) diz <10 no 4º e <60 no 2º.
- Telefonema: fabricante diz que avisou; escritório de projeto nega ter recebido; ASCE descreve que o engenheiro aprovou verbalmente por telefone esperando solicitação escrita. Versões incompatíveis; usar como "disputado".
- Porcentagens: "60% do exigido" (original) e "30%" (como construído) em fontes secundárias; NBS dá 60% e 31% (carga real vs capacidade esperada). O NBS não afirma "30%" para a capacidade como construída (a razão calculada é ~27%).
- Hastes de 36 ksi vs 60 ksi pretendido (Engineers Universe): o NBS menciona A36 (Fy=36 ksi) especificado; não confirmou intenção de 60 ksi.
- Admissível da haste: NBS 21,3 kips; fonte secundária 20,9 kips.
- Data da decisão do Missouri: Texas A&M indica novembro de 1984; outras fontes dizem 1985. Quem "julgou": o Administrative Hearing Commission fez as conclusões; o Board aplicou penalidades.
- Reabertura do hotel: a Wikipedia cita 01/10/1981 (parece inconsistente com outras fontes). Não usado.
- Wikipedia afirma "dobro de carga na porca" e "viga-caixa dividindo ao longo da solda", coerente com NBS. Relato de operários vendo vigas dobrando durante a obra aparece só na Wikipedia (fraco).
- Valores de indenizações variam (US$ 100-140 milhões; US$ 10 milhões em ação de classe; oferta de US$ 1.000 por pessoa).

## 9. Lacunas de fonte
- Cálculos originais de projeto e ordens de mudança não foram obtidos pelo NBS e não constam das fontes lidas.
- Detalhes dos depoimentos do AHC (quem disse o quê no telefonema) só em fontes secundárias.
- Ensaios de laboratório de universidade (Lehigh) e Knott Lab para o fabricante: sem resultados publicados nas fontes lidas.
- NBSIR 82-2465A (apêndice com tabelas e dados brutos) não foi lido individualmente; dados de tabelas (pesos por vão, tabelas 6.1-6.7) só parcialmente transcritos por OCR.
