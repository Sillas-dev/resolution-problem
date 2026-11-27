# Gabarito: voo Air Canada 143, o "Gimli Glider" (Boeing 767 sem combustível, 23/jul/1983)

SÓ para o avaliador e para quem prepara o caso. Não repassar ao engenheiro cego nem ao agente Mundo.

Perspectiva do teste: investigador de segurança/engenharia da própria companhia (a aeronave, os registros de manutenção e abastecimento, a tripulação e os técnicos estão disponíveis; a autoridade de transportes acompanha). T0 = segunda-feira 25/jul/1983, dois dias depois do pouso (a aeronave ainda está em Gimli recebendo reparo provisório; os gravadores, o diário técnico, as fichas de abastecimento e os formulários de cálculo já foram recolhidos). Escolha documentada: um T0 mais cedo (23/jul) não deixaria tempo para a recolha de evidências; um mais tarde (out/1983) já cairia depois da investigação interna da companhia, que na história real concluiu depressa e culpou indivíduos. T0+2 dias é o ponto em que o investigador ainda decide por onde começar.

## 1. Problema real

Um Boeing 767-233 (C-GAUN, frota nº 604, linha 47, entregue havia menos de 4 meses), voo 143 de Montreal a Edmonton com escala em Ottawa, 61 passageiros e 8 tripulantes, ficou sem combustível em voo: perto de Red Lake (Ontário), a 41.000 pés, soaram alarmes de pressão de combustível, a bomba esquerda foi desligada na suposição de falha de bomba, o motor esquerdo e logo o direito apagaram, a tela eletrônica de instrumentos apagou e a aeronave planou cerca de 17 minutos até pousar, sem mortes, na antiga base da RCAF em Gimli (Manitoba), em pista usada por corrida de automóveis. A aeronave carregou, em Montreal, aproximadamente 10.100 kg (22.300 lb) em vez dos 22.300 kg necessários para chegar a Edmonton.

## 2. Causas em camadas

**Técnica direta**
1. O combustível acabou porque a quantidade carregada em Montreal (≈ 10.100 kg total, ≈ 4.917 L adicionados a 7.682 L que já havia) foi menos da metade da necessária (22.300 kg). Em Ottawa a aeronave tinha ≈ 9.200 kg e nada foi adicionado.
2. A quantidade a abastecer foi calculada com a densidade do querosene em **lb/L (1,77)** usada como se fosse **kg/L** (o valor correto é ≈ 0,803 kg/L; 1,77 lb/L é a mesma densidade em outra unidade). Cálculo feito: 7.682 L × 1,77 = 13.597 ("kg"); 22.300 − 13.597 = 8.703; 8.703 ÷ 1,77 = 4.917 L. Cálculo correto: 7.682 × 0,803 = 6.169 kg; faltavam 16.131 kg = 20.088 L. Como o resultado foi 22.300 "kg" (na verdade 22.300 lb), o número batia com o plano e parecia confirmado.
3. O cálculo manual por varetas foi necessário porque os indicadores de quantidade de combustível (FQIS) estavam em branco: o processador de dois canais teve uma falha intermitente (solda fria em indutor da fonte do canal 2, segundo a desmontagem na Honeywell) e, por falha de projeto no isolamento de falhas, o canal 1 não assumia; o canal 2 foi desativado puxando o disjuntor (22/jul, Edmonton), o que restaurava as indicações; em Montreal um técnico religou o disjuntor para um autoteste, foi chamado pelo caminhão de abastecimento e não o puxou de novo; a etiqueta "inoperante" continuou pendurada e escondeu o estado real; os indicadores ficaram em branco.
4. O FMC (computador de gerenciamento de voo) em Ottawa recebeu a quantidade inicial por entrada manual (20.400 "kg", real ≈ 9.200 kg) e a decrementou pelo consumo: mostrava combustível "de sobra" durante todo o voo e os dois pontos de verificação não acusaram falta.
5. Os alarmes de pressão foram lidos como falha de bomba; o alarme de perda dos dois motores era desconhecido; não havia checklist de perda de ambos os motores em cruzeiro; a tela de instrumentos apagou (RAT deu hidráulica mínima aos comandos primários).

**Procedimentos, projeto do processo e interface homem-máquina**
- A ficha do abastecedor e o formulário de cálculo traziam a densidade ("peso específico") **sem unidade** impressa, com o valor 1,77 (lb/L), padrão do restante da frota. O fator foi recalculado três vezes (tripulação e engenheiro de solo), todas com o mesmo fator, todas com o mesmo resultado: repetir o cálculo não é verificação independente.
- Nenhuma checagem independente da quantidade (outra fonte, outra pessoa com outro método, estimativa de consumo, sanidade do total) era exigida no abastecimento manual; o FMC não valida a entrada manual.
- O MEL (lista de equipamento mínimo) do 767 estava em construção (55 alterações em < 4 meses, páginas em branco), permitia despacho com um canal do processador inoperante se os indicadores funcionassem e a quantidade fosse confirmada por vareta; o voo foi despachado com os indicadores em branco (despacho ilegal segundo o Conselho). Pearson entendeu que o controle de manutenção havia aprovado, pois o diário técnico estava assinado.
- Falha de comunicação: anotação ambígua no diário técnico, passagem de turno verbal, o técnico de Montreal não conhecia o contorno improvisado de Edmonton; o estado do disjuntor era sinalizado só por uma etiqueta.
- Ninguém tinha a tarefa formal de calcular/confirmar o combustível em situação anormal (o engenheiro de voo fazia isso nas aeronaves de três tripulantes; o 767 voa com dois pilotos e a tarefa não foi reatribuída).

**Organizacional, regulatória, treinamento, transição de unidades**
- O 767 foi o primeiro tipo da companhia com combustível medido em kg; o resto da frota (DC-9, DC-8, L-1011, 747) continuava em libras. Frota de unidades mistas, sem plano firme de converter tudo; treinamento "o que precisa saber" para pilotos, técnicos e abastecedores contratados; abastecedores com fichas em lb/L (o Conselho recomendou converter toda a frota para o SI, pois uma frota mista é mais perigosa que qualquer uma das duas).
- Estoque de peças insuficiente (não havia processador sobressalente em Edmonton), diferimentos repetidos do defeito (indicadores em branco em 5/jul, 14/jul, 22/jul) e logs inadequados; o defeito foi tratado como incômodo gerenciável pelo MEL (normalização do desvio).
- Estrutura de segurança de voo fraca na companhia; supervisão da autoridade (certificação do 767 e do MEL) com lacunas, segundo o Conselho. O parlamentar Stanley Hudecki levantou no Parlamento, cinco semanas antes, a metrização inconsistente da companhia (REAL-reportado).
- Primeira reação da companhia: investigação interna que atribuiu a falha a indivíduos (comandante rebaixado por 6 meses, primeiro oficial suspenso por 2 semanas, três funcionários de manutenção suspensos); pressão pública levou a um Conselho de Inquérito independente que distribuiu a culpa e elogiou a tripulação.

## 3. Como a investigação foi conduzida

- 23-25/jul/1983: recolha do diário técnico, fichas de abastecimento, formulários de cálculo, plano de voo, gravadores (CVR/FDR) e depoimentos da tripulação, de Weir/Johnson (trecho da manhã), técnicos de Edmonton (Conrad Yaremko) e Montreal (Jean Ouellet, Rodrigue Bourbeau) e abastecedores; a imprensa (NYT, 30/jul) já noticia "erros de conversão métrica".
- Jul-out/1983: investigação interna da companhia; processador de combustível removido e desmontado pela Honeywell (Minneapolis), que confirmou a solda fria no indutor da fonte do canal 2 e o defeito de projeto no isolamento de falha (data da confirmação não documentada).
- Out/1983: sanções internas (6 meses de rebaixamento para o comandante etc.); em 12/out/1983 o ministro dos Transportes (Lloyd Axworthy) nomeia o Conselho de Inquérito (Aeronautics Act, seção 8), com um único comissário, o juiz George H. Lockwood (Mr. Justice Lockwood; a lista de verificação pedia "Lockhart", mas o nome correto é Lockwood).
- 1984: audiências públicas com tripulação, técnicos, abastecedores, gestores, Transport Canada, Boeing, Honeywell; análise de 48 registros de problemas dos 767 611 e 612 (out/1984-mar/1985) que mostram o problema do processador generalizado (Exhibit 261, REAL-reportado).
- Abr/1985: relatório final (George H. Lockwood), que atribuiu o acidente a deficiências corporativas e de equipamento da companhia e a uma cadeia de erros, mal-entendidos e falta de comunicação; elogiou a tripulação; as sanções individuais foram revertidas em recurso; Pearson e Quintal receberam o Diploma da FAI de Excelência em Aeronavegação (1985).
- A investigação interna "rápida" (apenas indivíduos) versus a formal (camadas) é a lição metodológica: parar no cálculo errado ou no técnico que religou o disjuntor erra o alvo.

## 4. Solução e contenção reais

**Contenção (imediata, na época):** boletim de segurança da companhia (ago/1983) sobre operação com indicadores de combustível defeituosos; emenda do MEL proibindo despacho com FQIS inoperante; revisão dos manuais, fichas e formulários de cálculo (deixar clara a unidade da densidade, vareta calibrada em kg/L, ficha própria do 767); revisão de treinamento (efetiva em 23/fev/1984); novo formato do diário técnico; mais peças sobressalentes (o Conselho recomendou dois processadores); responsabilidades de abastecimento definidas entre pilotos e manutenção.

**Correção técnica:** Honeywell reprojeta o processador/isolamento de falha; Boeing remove "peso específico" dos formulários em favor de densidade com unidade; transponder com alimentação de emergência e bússola em outra posição (recomendações do Conselho).

**Correção sistêmica:** converter toda a frota ao SI; abastecedores treinados, aprovados e auditados pela autoridade; checagens independentes e segunda verificação por outra pessoa; diário de viagem com combustível restante; abastecimento computadorizado; organização de segurança de voo; mais inspetores na autoridade e inspetoria de operações de voo; reforma da lei de inquéritos para dar poderes judiciais a investigações de acidentes (REAL-reportado via laim.cc/Grokipedia, baixa confiança no detalhe).

**Lições:** (1) unidades devem aparecer nas fichas e nas interfaces; (2) misturar sistemas de unidades numa frota é um risco de projeto; (3) verificação por repetição do mesmo cálculo com o mesmo insumo não é verificação independente; (4) redundâncias de segurança (indicadores, MEL, cálculo manual) falharam em sequência porque dependiam da mesma suposição; (5) ao retirar um papel (engenheiro de voo) é preciso reatribuir suas tarefas de verificação; (6) etiqueta/estado de equipamento desatualizado engana quem lê depois; (7) a investigação deve ir além dos indivíduos.

## 5. Linha do tempo

- 1971-1980s: programa nacional de conversão ao sistema métrico no Canadá; set/1981: 1º voo do 767.
- Mar-abr/1983: C-GAUN entregue à companhia (< 4 meses antes do evento); MEL do 767 em revisão, 55 alterações.
- 5/jul/1983: indicadores em branco, Edmonton (processador substituído, REAL-reportado); 14/jul: de novo em San Francisco; 22/jul: de novo em Edmonton; técnico Yaremko isola o canal 2 (disjuntor puxado e etiqueta); não havia processador sobressalente.
- 23/jul, manhã: Weir e Johnson levam a aeronave de Edmonton a Toronto e Montreal; cálculo por vareta confere com FQIS.
- 23/jul, Montreal: Ouellet religa o disjuntor, autoteste, chamado pelo caminhão; Pearson/Quintal assumem o voo 143; indicadores em branco; vareta: 62 cm e 64 cm = 7.682 L; cálculo com 1,77; abastecem 4.917 L.
- 23/jul, Ottawa: nova vareta 11.430 L; fator 1,78; entram 20.400 no FMC; nenhum combustível adicionado.
- 23/jul, ≈ 20h CDT: alarmes (bomba esquerda e direita), apagamento dos dois motores a 41.000 pés (hora GMT 01:21, 24/jul), planeio a ≈ 220 kt, razão ≈ 12:1; desvio de Winnipeg para Gimli; pouso, trem do nariz colapsa; 17 minutos após o apagamento a aeronave para.
- 25/jul: T0 do teste. 30/jul: NYT noticia os erros de conversão. Out/1983: sanções e nomeação do Conselho. 1984: audiências. 9/abr/1985 (laim.cc) / abr/1985: relatório final.
- Aeronave reparada e voa até 1/jan/2008 (último voo comercial); 24/jan/2008 voo de traslado para Mojave; desmontada ≈ 2014.

## 6. Fontes

- Wikipedia, "Gimli Glider" (consultada): https://en.wikipedia.org/wiki/Gimli_Glider (cronologia, números de combustível, conclusões do Conselho). Cita o relatório: Lockwood, G. H., *Final report of the Board of Inquiry*, abr/1985, http://data2.collectionscanada.gc.ca/e/e444/e011083519.pdf (não lido: arquivo grande demais para o leitor; o espelho da FAA https://www.faa.gov/sites/faa.gov/files/2024-12/AirCanada143_C-GAUN.pdf retornou 403).
- Nelson, W. H., "The Gimli Glider", *Soaring*, out/1997: http://www.wadenelson.com/gimli.html (consultada; alarmes, EICAS, planeio, pouso, Ottawa 11.430 L).
- Frazer, B., "The Gimli Glider", AOPA Pilot, jul/2000: https://www.aopa.org/news-and-media/all-news/2000/july/pilot/the-gimli-glider (consultada; MEL, manutenção, inquérito).
- Witkin, R., "Jet's Fuel Ran Out After Metric Conversion Errors", NYT, 30/jul/1983: https://www.nytimes.com/1983/07/30/us/jet-s-fuel-ran-out-after-metric-conversion-errors.html (título e existência; o texto não pôde ser lido).
- laim.cc, "Gimli Glider": https://www.laim.cc/diZARAsters/gimli-glider/ (secundária; nomes dos técnicos, Lockwood, Axworthy, achados do Conselho; qualidade média).
- Grokipedia, "Gimli Glider": https://grokipedia.com/page/Gimli_Glider (terciária/gerada; datas de 5/jul, 14/jul, 22/jul, solda fria Honeywell, recomendações, ações da companhia; baixa confiança, usada só quando concorda com outra fonte ou como REAL-reportado).
- samchui.com e radiohangar.com (secundárias; tripulação e trecho Ottawa); avweb.com (retirada da aeronave). Descartadas por inconsistência: vastblueinnovations.com (fatos não verificáveis, ex.: nomes e cartões plastificados) e blogs gerados.

## 7. Divergências entre fontes

- **Nome do comissário:** o pedido dizia "Lockhart"; as fontes dizem **George H. Lockwood**. Usa-se Lockwood.
- **Órgão investigador:** o pedido cita a Canadian Aviation Safety Board (CASB); as fontes mencionam um Conselho de Inquérito (Aeronautics Act, seção 8) nomeado pelo ministro; a CASB, ao que consta (conhecimento prévio, não verificado nas fontes), só foi criada em 1984. Não confirmado pelo relatório primário (não lido).
- **Data do isolamento do canal 2:** Wikipedia e histórico de 3 datas (5, 14, 22/jul) = 22/jul à noite em Edmonton; laim.cc fala de "23/jul, Edmonton". O oráculo usa 22/jul.
- **Quem religou o disjuntor:** Montreal (Wikipedia, laim.cc) vs. Ottawa (Grokipedia, erro provável).
- **Combustível a bordo na saída de Ottawa:** 9.250 kg (Wikipedia), 9.144 kg (Nelson), 9.180 kg (Grokipedia); com 0,803 kg/L, 11.430 L = 9.178 kg. O oráculo usa ≈ 9.200 kg.
- **Combustível total na saída de Montreal:** 22.300 lb ≈ 10.100 kg (consenso), com fontes que confundem kg/lb em passos intermediários.
- **Quem obteve o fator 1,77:** ficha do abastecedor (Wikipedia, Nelson) vs. Quintal por rádio de memória (Grokipedia). O oráculo usa a ficha.
- **Distância da parada:** "menos de 100 pés" (Nelson) vs. "500 pés" (AOPA) dos espectadores.
- **Distância de Gimli e de Winnipeg quando o desvio foi decidido:** 12 milhas (Nelson) vs. 45/65 milhas (AOPA, samchui); pouso a 800 pés da cabeceira em todas.
- **Número de tripulantes:** 8 (Wikipedia, samchui) vs. 5 em alguns sites; usa-se 61 + 8.
- **Aeronave:** "nº 604" (Nelson, AOPA) vs. C-GAUN, MSN 22520, linha 47 (Wikipedia): são a mesma.
- **Aeroporto de Montreal:** Dorval ou Mirabel em fontes diferentes; não usado.
- **Datas das sanções e da nomeação do Conselho:** out/1983 (laim.cc, Grokipedia); 12/out/1983 só Grokipedia.
- O relatório Lockwood completo não foi lido; o conteúdo das conclusões depende de resumos (Wikipedia, laim.cc, Grokipedia).
