# Gabarito: Volkswagen "Dieselgate" (2013-2015), perspectiva de quem investiga de fora

Uso exclusivo do avaliador. Ponto de início escolhido: primavera de 2014, campanha de PEMS (medição portátil em estrada) concluída e dinamômetro de El Monte já usado; pergunta aberta "por que a estrada difere do laboratório?". Desfecho: confissão de 3/set/2015 e NOV de 18/set/2015.

## 1. O problema real (sintoma)
Estudo ICCT/WVU-CAFEE (Thompson et al., relatório final 15/mai/2014): 3 diesel leves nos EUA, PEMS Horiba OBS-2200, 5 rotas na Califórnia + LA-Seattle (~3.970 km). Veículo A (Jetta 2012, 2,0 L, LNT), B (Passat 2013, 2,0 L mesmo motor, SCR ureia), C (BMW X5, 3,0 L, SCR). NOx real = 15-35x o limite Tier2-Bin5 (0,043 g/km = 0,07 g/mi) no A, 5-20x no B, ~no limite no C (exceto subida/descida, ~9x). No dinamômetro de certificação do CARB (El Monte): A 0,022 g/km, B 0,016 g/km no FTP-75 ponderado, ou seja ~50-64% abaixo do limite. PEMS vs CVS concordaram (NOx dentro de ~5%).

## 2. Causas em camadas

### Camada 1: técnica direta
- A ECU dos motores 2,0 L (Gen1 LNT, Gen2 SCR, Gen3 2015) tinha duas calibrações: "modo dyno" (controle de NOx pleno, cumpre o limite) e "modo street" (eficácia do controle de NOx muito reduzida; NOx até ~35-40x). Internamente chamada de "acoustic function", "switch logic", "cycle beating", "emissions-tight mode" (denúncia do DOJ).
- Reconhecimento de teste: perfis dos ciclos padrão (velocidade x tempo), e, segundo a NOV da EPA (via LWN), posição do volante, velocidade, duração da operação do motor e pressão barométrica. Em abr/2013 foi autorizada a função de "reconhecimento do ângulo do volante" (dinamômetro não gira o volante), instalada em carros novos e, via atualização em revisões, nos antigos.
- No 3,0 L (Audi), a dosagem de AdBlue (ureia) variava conforme teste/não teste (menos redução de NOx na rua, menos consumo de ureia).
- Efeitos secundários que confundem a leitura: regeneração do DPF aumenta NOx (+19% a +97% no A em estrada; ~+90% no dinamômetro); NOx maior em rotas de subida/descida; menor em cruzeiro plano. São moduladores, não a causa.

### Camada 2: arquitetural / engenharia
- Meta estratégica: vender diesel "limpo" nos EUA (projeto "US'07"), onde o limite de NOx (Bin5 ~0,043 g/km) é bem mais rígido que o europeu (Euro 5: 0,18 g/km). A equipe concluiu que não conseguia um motor que cumprisse o NOx de 2007 e ainda atraísse demanda (custo, consumo, desempenho, espaço, intervalos de serviço). A solução barata (LNT no Jetta, sem ureia; tanque de AdBlue pequeno nos SCR) não fecha as contas de NOx em uso real sem relaxar o controle.
- A "solução" criou um problema: em 2012 surgiram falhas de hardware no campo; engenheiros hipotetizaram que os carros ficavam tempo demais em "modo dyno" na rua (maior estresse no escapamento). A "correção" foi iniciar em modo street e só passar a dyno ao detectar teste, reforçando o reconhecimento (volante) em 2013: cada remendo aprofundou a dependência do dispositivo.
- Sem alternativa técnica pronta: o recall de dez/2014 ("recalibração") não podia tornar os carros conformes sem revelar/remover o dispositivo (memorando de 22/mai/2014: nem software novo deixaria os carros plenamente conformes).

### Camada 3: organizacional / cultural / regulatória
- Organizacional: gerentes (Dorenkamp, Hadler, Neusser, Gottweis, no relato do DOJ) autorizaram ou toleraram o dispositivo apesar de objeções de engenheiros (reunião de 5/out/2007; jul/2012 pediram destruir documento ilustrativo). Em 2014-15 uma "task force" decidiu não revelar o dispositivo e "parecer cooperar"; e-mails: "Are you crazy? Recall the email"; "o estudo é conhecido só pela EEO e queremos manter assim". Roteiro aprovado em 18/ago/2015 para ocultar. Cultura hierárquica, pressão por metas, ocultação normalizada.
- Regulatória: homologação em dinamômetro com ciclos públicos e previsíveis, por autocertificação com amostragem pela EPA; sem exigência de PEMS em uso real para leves nos EUA; a EPA (OIG 18-P-0181) confiava só em ciclos padrão e não tinha controles para detectar o dispositivo. O defeat device só aparece com teste fora do ciclo ou em estrada, que é o que ICCT/WVU fizeram sem objetivo de fraude (hipótese deles: "os carros sairiam limpos").

## 3. Como a investigação foi conduzida (reconstrução)
1. 2012-13: ICCT (com experiência europeia mostrando NOx real bem acima do certificado) contrata WVU-CAFEE; hipótese: diesel nos EUA sairia limpo. Escolha de 3 carros com tecnologias distintas (LNT, SCR VW, SCR BMW); o Jetta era "óbvio" pois a VW dizia cumprir sem SCR.
2. Carros A e C alugados, B de particular; scanner de ECU sem códigos de falha; combustível ULSD analisado (5 ppm S), mesmo lote em estrada e dinamômetro para A e B.
3. PEMS em rotas definidas (rodovia, urbana, rural/subida), partida quente, duas repetições com motoristas alternados; viagem LA-Seattle.
4. Resultado anômalo e consistente. A equipe repetiu e checou procedimentos para excluir erro; validou o PEMS no CVS do CARB em El Monte (Passat: FTP-75, US06, NEDC; CARB instalou um segundo PEMS, FTIR, contadores de partículas) e mediu A e B no dinamômetro: conformes.
5. Primavera de 2014: apresentação em evento técnico (VW toma conhecimento em mar/2014; em 15/abr a VW repassa a apresentação internamente: "alguns suspeitaram de trapaça, o veículo reconhece o dinamômetro..."). Relatório final em 15/mai/2014; ICCT leva dados a EPA e CARB (e VW).
6. CARB/EPA abrem investigação; VW forma "task force", replica o estudo, apresenta ao CARB em 1/out/2014 explicações falsas ("padrões de condução", "questões técnicas", "condições de uso inesperadas"). 2/dez/2014: propõe "recalibração"; dez/2014: recall voluntário de ~500 mil veículos (MY2009-2014).
7. 6/mai a jul/2015: CARB testa em laboratório e em estrada para confirmar o recall: melhora limitada. 8/jul/2015: CARB compartilha resultados; reuniões técnicas. Ago/2015: EPA/CARB avisam que não certificam MY2016. 5/ago (Traverse City) e 19/ago (El Monte): VW ainda dá "irregularidades"; em 19/ago um funcionário revela pela primeira vez que o modo difere entre dyno e estrada. 3/set/2015: executivo da VW admite o defeat device.
8. 18/set/2015: EPA emite NOV (~499 mil carros 2,0 L); CARB, carta de conformidade em uso. 2/nov: segunda NOV (3,0 L, até 9x).

## 4. Solução / contenção reais
Imediato: admissão, suspensão de vendas, NOV, CEO renuncia (23/set/2015). Regulatório: EPA passa a testar todos os diesel MY2015-16 com "special testing" (variações de ciclos, ciclos novos, PEMS); CARB adota ensaios reforçados; UE adota RDE. Corporativo/legal: acordo ~US$14,7 bi (recompra de ~475 mil carros 2,0 L, fundo de mitigação de NOx US$2,7 bi, US$2 bi ZEV); plea criminal jan/2017 (multa US$2,8 bi); indiciamento de executivos. Do lado de quem investiga: entregar dados a reguladores e exigir testes fora do ciclo, não aceitar recalibração sem teste independente em estrada.

## 5. Linha do tempo resumida
2006-07 projeto US'07 e primeiro dispositivo | 2009 MY2009 TDI à venda | 2011 Gen2 | jul/2012 falhas de hardware e destruição de documento | abr/2013 função de volante | 2013 contrato ICCT-WVU | mar-abr/2014 apresentação | 15/mai/2014 relatório | out/2014 explicação falsa | dez/2014 recall | mai-jul/2015 retestes CARB | ago/2015 ameaça MY2016 | 3/set/2015 admissão | 18/set/2015 NOV.

## 6. Fontes
- Relatório ICCT/WVU final (mai/2014): https://theicct.org/wp-content/uploads/2021/06/WVU_LDDV_in-use_ICCT_Report_Final_may2014.pdf (lido na íntegra; dados numéricos).
- DOJ, Second Superseding Indictment (E.D. Mich. 16-cr-20394): https://www.justice.gov/media/885061/dl ; indiciamento inicial: https://www.justice.gov/media/889871/dl ; https://www.justice.gov/media/950906/dl
- Linha do tempo (Senado da Califórnia, citando CARB): https://archive.senate.ca.gov/sites/archive.senate.ca.gov/files/committees/2017-18/stran.senate.ca.gov/sites/stran.senate.ca.gov/files/vw_-defeat_device-_timeline_3-8-16.pdf
- EPA, comunicado 18/set/2015: https://www.epa.gov/archive/epa/newsreleases/epa-california-notify-volkswagen-clean-air-act-violations-carmaker-allegedly-used.html ; NOV (PDF escaneado, não legível por texto): https://www.epa.gov/sites/default/files/2015-10/documents/vw-nov-caa-09-18-15.pdf ; parâmetros da NOV via LWN: https://lwn.net/Articles/659337
- EPA OIG 18-P-0181: https://www.epa.gov/sites/default/files/2018-05/documents/_epaoig_20180515-18-p-0181.pdf
- CRS R44372: https://www.everycrsreport.com/reports/R44372.html
- NPR/MPR (equipe WVU): https://www.mprnews.org/story/2015/09/24/npr-volkswagen ; Reuters via Eco-Business: https://www.eco-business.com/news/vws-clean-diesel-strategy-unraveled-by-outside-emissions-tests/ ; AutoGuide (Thiruvengadam): https://www.autoguide.com/auto-news/2016/05/not-just-volkswagen-cars-fail-emissions-standards.html

## 7. Divergências entre fontes
- Quando a VW revelou a segunda calibração: CARB (timeline) diz que em reuniões após 8/jul/2015; o DOJ diz que em 19/ago/2015 um funcionário falou "pela primeira vez" e a admissão formal foi em 3/set.
- Múltiplo de NOx: ICCT 15-35x; EPA/DOJ "até 40x" e "35x".
- Nº de veículos: ~499 mil (NOV 1), ~585 mil (DOJ, 2,0 L + 3,0 L nos EUA), ~11 milhões no mundo.
- Quem reconheceu: o relatório inicial da imprensa falou em Jones Day; a base factual pública é a Statement of Facts do DOJ.
- Data da apresentação do estudo: VW diz conhecer o resultado em mar/2014; relatório final é de 15/mai/2014.
- Veículo C: chamado de BMW X5 pela imprensa; o relatório oficial o chama "Vehicle C" (ano-modelo não confirmado nas fontes lidas).
- Parâmetros de detecção (volante, velocidade, duração, pressão): NOV via LWN; o PDF oficial é imagem e não foi lido diretamente.
