# Oráculo: banco de fatos (agente Mundo)

**Regra: o que não está aqui é desconhecido; perguntas não cobertas recebem "não sei / não há dado"; ações tomadas pelo engenheiro têm os efeitos descritos aqui.**

Convenções
- T0 = segunda-feira 25 de julho de 1983, dois dias depois do pouso de emergência do voo 143 (sábado, 23/jul/1983). O engenheiro trabalha na área de segurança de operações/engenharia da companhia aérea, designado para a investigação interna, com autoridade para pedir à manutenção, ao despacho, às estações e aos abastecedores contratados registros e depoimentos, para pedir ensaios (inclusive a fabricantes) e para recomendar medidas à diretoria de operações. A autoridade de transportes (Transport Canada) acompanha e mantém inspetores no local do pouso. Dia 0 = 25/jul/1983. T0+n d = n dias depois.
- Acesso: **público** (qualquer pessoa informada sabe); **pessoa certa** (só a pessoa/função indicada, se perguntada diretamente; resposta em 0 a 2 dias); **teste** (só aparece depois que o engenheiro pede a inspeção/ensaio/cálculo específico; o prazo está em "Quando" e na seção J); **formal** (documento da companhia, da autoridade ou de fabricante obtido por pedido formal; 3 a 10 dias); **investigação formal** (auditoria de registros de toda a frota ou dados de fabricante/outros operadores; 7 a 20 dias).
- Funções disponíveis para consulta: comandante e primeiro oficial do voo 143; comandantes do trecho da manhã; técnico de manutenção de Edmonton; técnico de aviônica e engenheiro de manutenção de solo de Montreal; abastecedores (empresa contratada) de Montreal e de Ottawa; despacho de voo; controle de manutenção; chefe de treinamento de pilotos; chefe de engenharia de manutenção; gerente de peças e logística; gerente de segurança de voo; inspetor da autoridade; fabricante da aeronave (Boeing); fabricante do processador (Honeywell); gestão (diretor de operações).
- O Mundo responde só o que foi perguntado. Respostas de pessoas são curtas e na voz de quem as dá. Siglas: FQIS = sistema de indicação de quantidade de combustível; MEL = lista de equipamento mínimo; FMC = computador de gerenciamento de voo; EICAS = sistema de alerta da tripulação; RAT = turbina de ar de impacto; "vareta" = vareta de gotejamento (drip stick) nos tanques.
- Relógio dos testes: seção J (prazos por ação). Prazo máximo da fase de testes: T0+30d. Eventos posteriores entram como públicos na seção L.
- Unidades: o Mundo diz sempre as unidades exatas dos documentos ("1,77 lb/L" só se o documento diz assim; se a ficha não traz unidade, diz "a ficha traz 1,77 sem unidade impressa").

---

## A. O voo e o evento (situação em T0)

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| A-01 | Voo 143 de 23/jul/1983, Montreal, Ottawa e Edmonton. Boeing 767-233, matrícula C-GAUN, número de frota 604, entregue à companhia menos de quatro meses antes. 61 passageiros e 8 tripulantes (69 pessoas). | T0 | Companhia; público | público |
| A-02 | Comandante Robert Pearson (48 anos, mais de 15.000 horas, também piloto de planador) e primeiro oficial Maurice Quintal (36 anos, ex-piloto da Real Força Aérea Canadense, serviu na base de Gimli). Voo de dois pilotos, sem engenheiro de voo. | T0 | Companhia | público |
| A-03 | Perto das 20h (hora do centro, CDT), em nível 410 (41.000 pés), próximo a Red Lake, Ontário, soaram quatro bipes do EICAS por pressão baixa de combustível na bomba esquerda. A tripulação desligou a bomba, supondo falha de bomba. O computador de voo mostrava combustível em quantidade ampla. | T0 | Tripulação | público |
| A-04 | Um segundo alarme (lado direito) soou; a tripulação pediu desvio para Winnipeg e iniciou a descida. O motor esquerdo apagou; cerca de dois minutos depois soou um aviso sonoro diferente (perda dos dois motores) e o direito apagou. | T0 | Tripulação; gravador de voz | público |
| A-05 | A tela eletrônica de instrumentos apagou ao descer por cerca de 35.000 pés; ficaram os instrumentos de reserva (velocímetro, altímetro, horizonte artificial, bússola magnética), sem indicador de razão de subida/descida. A turbina de ar de impacto (RAT) desdobrou-se sozinha e deu pressão hidráulica mínima aos comandos primários. O APU, alimentado pelo mesmo combustível, não ajudou. | T0 | Tripulação | público |
| A-06 | O transponder parou; o controle de Winnipeg acompanhou a aeronave por radar primário. | T0 | Controle de tráfego aéreo | público |
| A-07 | O comandante planou a cerca de 220 nós. Em 10 milhas náuticas a aeronave perdeu 5.000 pés (razão de planeio perto de 12:1). Não havia no manual rápido um procedimento de perda dos dois motores em cruzeiro; a tripulação procurou e não encontrou. | T0 | Tripulação | pessoa certa |
| A-08 | O primeiro oficial calculou, com o controle, que Winnipeg não seria alcançada e propôs a antiga base da RCAF em Gimli (Manitoba), onde serviu. | T0 | Primeiro oficial | pessoa certa |
| A-09 | Na pista 32L de Gimli, desativada, havia uma competição de automóveis (Winnipeg Sports Car Club, dia de família), com mureta de aço dividindo a pista como pista de arrancada, karts em pista adjacente e espectadores. | T0 | Público; inspetor | público |
| A-10 | O trem principal desceu por queda livre; o trem do nariz não travou. Sem hidráulica, flaps e slats não estenderam. A aproximação foi alta e rápida (pelo menos 180 nós) com derrapagem lateral (forward slip) para perder altura. | T0 | Tripulação | pessoa certa |
| A-11 | Toque cerca de 800 pés depois da cabeceira; dois pneus estouraram, o trem do nariz colapsou e o nariz raspou na pista, o que ajudou a frear. A aeronave parou perto de espectadores, sem atingi-los. | T0 | Inspetor; tripulação | público |
| A-12 | Pequeno incêndio no nariz, apagado por membros do clube com extintores portáteis. Evacuação pelos escorregadores (os traseiros ficaram quase verticais). Ferimentos leves, em quem desceu pelos escorregadores. Sem mortos. | T0 | Companhia; público | público |
| A-13 | Da perda do primeiro motor à parada passaram-se cerca de 17 minutos. | T0 | Gravador | público |
| A-14 | Danos: trem de nariz, revestimento da parte inferior frontal, chicote elétrico; reparo provisório em Gimli planejado para cerca de dois dias antes do traslado. | T0 | Manutenção | pessoa certa |
| A-15 | A aeronave está em Gimli sob custódia da companhia e de inspetores da autoridade; o diário técnico, as fichas de abastecimento, os formulários de cálculo e os gravadores já foram recolhidos. | T0 | Inspetor | pessoa certa |

## B. Aeronave, manutenção e histórico do sistema de indicação (FQIS)

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| B-01 | O 767 mede o combustível por sondas capacitivas nos tanques, lidas por um processador de dois canais (fabricante Honeywell, especificação Boeing). Três indicadores no painel mostram a quantidade em quilogramas: tanque esquerdo, direito e total. O manual diz que cada canal verifica o outro. | T0 | Manual; engenheiro de manutenção | pessoa certa |
| B-02 | Diário técnico da aeronave: 5/jul/1983, Edmonton, indicadores em branco numa verificação de rotina; processador substituído, com referência a item do MEL. | T0+1d | Diário técnico | formal |
| B-03 | Diário técnico: 14/jul/1983, San Francisco, indicadores em branco de novo; anotação curta, sem descrição da ação tomada. | T0+1d | Diário técnico | formal |
| B-04 | Diário técnico: 22/jul/1983, Edmonton, indicadores em branco de novo. O técnico certificado (Conrad Yaremko) verificou que, com o disjuntor do canal 2 do processador puxado, os indicadores voltavam a funcionar com o canal 1. Puxou o disjuntor, pendurou uma etiqueta "inoperante" e anotou no diário. | T0+1d | Técnico de Edmonton; diário técnico | pessoa certa |
| B-05 | A anotação de 22/jul diz de modo curto que o canal 2 foi desativado e não descreve o estado do disjuntor nem remete à restrição de despacho do MEL. | T0+1d | Diário técnico | formal |
| B-06 | Em Edmonton não havia processador sobressalente nem outro estoque na rede da companhia naquele momento; a peça foi pedida. | T0+2d | Gerente de peças; técnico de Edmonton | pessoa certa |
| B-07 | Na manhã de 23/jul os comandantes John Weir e Donald Johnson foram informados do problema; fizeram uma medição por vareta, converteram para quilogramas, e o resultado coincidiu com o indicador que funcionava. A aeronave voou Edmonton, Toronto e Montreal sem incidente. | T0+1d | Weir; Johnson | pessoa certa |
| B-08 | Em Montreal, um técnico de aviônica (Jean Ouellet) leu o diário técnico e religou o disjuntor do canal 2 para fazer um autoteste. O autoteste falhou. Enquanto esperava o caminhão de abastecimento, foi chamado para a medição com vareta e não puxou o disjuntor de novo. | T0+2d | Técnico de aviônica de Montreal | pessoa certa |
| B-09 | A etiqueta "inoperante" continuou pendurada no disjuntor, agora armado. Com o canal 2 energizado, os três indicadores ficaram em branco. | T0 | Aeronave (painel de disjuntores) | teste (inspeção) |
| B-10 | Na cabine, o comandante Pearson encontrou os três indicadores em branco e o disjuntor com a etiqueta, e o diário técnico com a liberação da manutenção assinada. | T0+1d | Pearson | pessoa certa |
| B-11 | Weir contou a Pearson, na passagem em Montreal, que havia problema no FQIS e que a quantidade tinha sido verificada por vareta; não falou do detalhe do disjuntor. | T0+2d | Weir; Pearson | pessoa certa |
| B-12 | O controle de manutenção da companhia foi reorganizado pouco antes e tem peso sobre a aeronavegabilidade; Pearson entendeu que o controle de manutenção havia aprovado a saída com os indicadores em branco porque o diário estava assinado. | T0+2d | Pearson; controle de manutenção | pessoa certa |
| B-13 | Em Ottawa havia pessoal de manutenção aguardando uma unidade de processador emprestada de outra companhia para instalar; ela não foi instalada naquela escala. | T0+3d | Manutenção de Ottawa | pessoa certa |
| B-14 | O voo seguiu de Montreal para Ottawa sem anormalidade registrada. | T0 | Tripulação | público |
| B-15 | Boeing 767-233: primeiro voo do tipo em set/1981; C-GAUN, número de série 22520, linha 47, dois motores Pratt & Whitney JT9D-7R4D. | T0 | Manual; fabricante | público |

## C. Abastecimento: registros, formulários e cálculos

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| C-01 | O plano de voo Montreal, Ottawa e Edmonton exige 22.300 kg de combustível ao sair de Montreal (inclusive reservas legais). | T0 | Despacho; plano de voo | formal |
| C-02 | O comandante decidiu abastecer em Montreal a quantidade para o trajeto inteiro até Edmonton, sem reabastecer em Ottawa. | T0+1d | Pearson | pessoa certa |
| C-03 | Medição por vareta em Montreal: 62 cm e 64 cm nos tanques das asas, correspondentes a 3.758 L e 3.924 L na tabela de conversão (o "livro azul"): 7.682 L a bordo. | T0 | Formulário de cálculo | formal |
| C-04 | A ficha do abastecedor de Montreal traz no campo "densidade / peso específico" o valor 1,77, sem unidade impressa. | T0 | Ficha do abastecedor | formal |
| C-05 | Formulário manuscrito de cálculo da tripulação: 7.682 × 1,77 = 13.597; 22.300 menos 13.597 = 8.703; 8.703 ÷ 1,77 = 4.917 L a abastecer. | T0 | Formulário de cálculo | formal |
| C-06 | Registro do caminhão de Montreal (em litros): 4.917 L fornecidos. | T0 | Ticket do caminhão | formal |
| C-07 | A tripulação refez o cálculo três vezes e o engenheiro de manutenção de solo (Rodrigue Bourbeau) também; todos usaram o mesmo valor 1,77 e chegaram ao mesmo resultado. | T0+2d | Quintal; Pearson; engenheiro de solo | pessoa certa |
| C-08 | O primeiro oficial fez a conta à mão e o comandante conferiu com régua de cálculo. | T0+2d | Quintal; Pearson | pessoa certa |
| C-09 | A soma "calculada" depois do abastecimento (13.597 mais 8.703) deu 22.300, exatamente o valor do plano. | T0 | Formulário de cálculo | formal |
| C-10 | Em Ottawa, nova medição por vareta: 11.430 L nos tanques; a ficha do abastecedor de Ottawa traz 1,78, sem unidade impressa; a tripulação calculou 20.400 e digitou 20.400 no FMC como quantidade inicial. Nenhum combustível foi adicionado em Ottawa. | T0 | Formulário; ficha; FMC | formal |
| C-11 | No trecho da manhã, o abastecedor de Edmonton trabalhou com densidade em kg/L e os comandantes Weir e Johnson conferiram com o indicador de quantidade, que então funcionava. | T0+2d | Weir; abastecedor de Edmonton | pessoa certa |
| C-12 | O FMC aceita a quantidade inicial por entrada manual e a reduz pelo consumo medido; durante o voo mostrou quantidade ampla. A tripulação conferiu a quantidade em dois pontos do trajeto e a comparação com o plano não acusou falta. | T0+3d | Tripulação; FMC | pessoa certa |
| C-13 | Os demais tipos da frota (DC-9, DC-8, L-1011, 747) são abastecidos e controlados em libras; as fichas dos abastecedores em todas as estações usam o valor em libras por litro como padrão. | T0+2d | Gerente de operações de solo | pessoa certa |
| C-14 | O 767 é o único tipo da frota cuja quantidade de combustível é indicada em quilogramas. | T0 | Manual; gerente | público |
| C-15 | Os abastecedores de Montreal e de Ottawa são de empresas contratadas; usam os mesmos formulários para todos os tipos. | T0+3d | Abastecedores | pessoa certa |
| C-16 | Ninguém nas estações de Montreal ou Ottawa recebeu instrução específica sobre qual densidade usar para o 767. | T0+4d | Abastecedores; chefe de estação | pessoa certa |

## D. Inspeção e testes da aeronave, do sistema e do combustível

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| D-01 | Vareta nos tanques de asa após o pouso: sem leitura (seca); tanque central vazio; resíduos drenados somam menos de 50 L. | T0+1d | Aeronave | teste (varetas) |
| D-02 | Inspeção visual de tanques, asas, motores e linhas e teste de pressão dos tanques: nenhum vazamento; sem indício de combustível ao longo do trajeto relatado pelo controle. | T0+3d | Aeronave | teste |
| D-03 | Bombas de reforço esquerda e direita testadas: operam e geram pressão normal com combustível presente. | T0+5d | Aeronave | teste |
| D-04 | Motores: inspeção por boroscópio e verificação de componentes sem dano; apagaram por falta de alimentação. | T0+6d | Motores | teste |
| D-05 | Amostras de combustível dos caminhões de Montreal e de Ottawa: Jet A-1 dentro da especificação, sem água ou contaminação; densidade 0,803 kg/L a 15 °C. | T0+4d | Laboratório | teste |
| D-06 | Recalculo com a densidade medida e os dados dos registros: a bordo em Montreal 7.682 L = 6.169 kg; carregados 4.917 L = 3.948 kg; total ao sair de Montreal 10.117 kg, 45% dos 22.300 kg exigidos. O necessário seriam 16.131 kg adicionais (20.088 L). | T0+1d | Cálculo | teste (recalcular) |
| D-07 | Recalculo para Ottawa: 11.430 L × 0,803 = 9.178 kg a bordo na saída de Ottawa; o FMC recebeu 20.400. Consumo integrado do FDR desde a decolagem de Montreal até o apagamento: cerca de 10.000 kg. | T0+3d | FDR; cálculo | teste |
| D-08 | O CVR registra a conferência do cálculo em Montreal (resultado coincidindo com o plano) e as falas depois do primeiro alarme: o comandante pergunta se a bomba pode ser a causa; o aviso de perda dos dois motores é descrito como "um som que ninguém ouviu antes". | T0+3d | CVR | teste (ler gravador) |
| D-09 | Com a aeronave energizada em Gimli e o disjuntor do canal 2 armado, os três indicadores permanecem em branco. Com o disjuntor puxado, os indicadores voltam a funcionar a partir do canal 1. | T0+2d | Aeronave | teste (energizar) |
| D-10 | Processador removido e enviado à Honeywell (Minneapolis): bancada mostra solda fria numa bobina/indutor da fonte do canal 2, com perda intermitente de alimentação; nessa condição o canal 1 não assume (a lógica de isolamento de falha deixa o conjunto sem indicação). | T0+13d | Honeywell | teste (enviar e ensaiar) |
| D-11 | Em aeronave de teste com processador íntegro, o indicador mostra a quantidade em kg corretamente; a vareta e a tabela do "livro azul" reproduzem o indicador em ± 1%. | T0+8d | Aeronave de teste | teste |
| D-12 | As varetas são graduadas em centímetros; a tabela converte centímetros em litros por tanque, não em massa; o passo para a massa (litros × densidade) é feito no formulário. | T0+1d | Varetas; tabela | teste (inspecionar) |
| D-13 | Dois pilotos de teste e um técnico, usando só os documentos de bordo e a ficha de Montreal, refazem o cálculo: todos usam o valor da ficha como se estivesse em kg/L e chegam ao mesmo 4.917 L (ver J-20). | T0+9d | Teste de reprodução | teste |
| D-14 | Registros do FMC e do gravador mostram que a quantidade total de combustível exibida durante o voo era a calculada pelo FMC a partir da entrada manual, não a medida pelas sondas. | T0+3d | FMC; FDR | teste |
| D-15 | Não há sinal de sabotagem, de manipulação das fichas nem de adulteração do diário técnico. | T0+5d | Inspetor | teste |

## E. Procedimentos, formulários e MEL

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| E-01 | O formulário de cálculo de abastecimento tem o campo "peso específico" (specific gravity) sem unidade. | T0 | Formulário | formal |
| E-02 | O manual de operações do 767 descreve o cálculo por vareta (leitura em cm, litros pela tabela, litros × densidade em kg/L = kg) e dá a densidade típica do combustível em kg/L, mas a ficha do abastecedor não vem do manual do 767. | T0+2d | Manual de operações | formal |
| E-03 | O manual de operações de voo não designa quem calcula ou confirma a quantidade de combustível quando o FQIS está inoperante. | T0+3d | Manual de operações de voo | formal |
| E-04 | Nas aeronaves de três tripulantes (747, L-1011, DC-8) o engenheiro de voo verificava e registrava a quantidade de combustível e acompanhava o abastecimento; o 767 voa com dois pilotos e a tarefa não foi reatribuída em documento. | T0+3d | Chefe de treinamento; manual | pessoa certa |
| E-05 | Nenhum procedimento exige comparar a quantidade a bordo com uma fonte independente (outra pessoa com outro método, estimativa pelo consumo do voo anterior, pesagem, última quantidade conhecida) quando o abastecimento é manual. | T0+3d | Manual; chefe de operações de solo | formal |
| E-06 | O MEL do 767 estava em revisão: 55 alterações em menos de quatro meses e páginas em branco aguardando procedimentos. | T0+3d | MEL | formal |
| E-07 | O item de MEL do sistema de indicação permite o despacho com um canal do processador inoperante, desde que os indicadores funcionem (pelo menos dois dos três) e a quantidade seja confirmada por vareta antes de cada partida; não prevê despacho com os indicadores em branco. | T0+3d | MEL | formal |
| E-08 | Pela regra do MEL, uma aeronave com os indicadores em branco não podia ser despachada; o diário técnico foi assinado pela manutenção como liberação da aeronave com restrição. | T0+3d | MEL; diário | formal |
| E-09 | O procedimento de bordo (QRH) para pressão baixa de combustível manda desligar a bomba e verificar; não contém hipótese de falta de combustível por erro de carregamento. | T0+4d | QRH | formal |
| E-10 | A etiqueta "inoperante" e o disjuntor puxado são a única forma de registro do estado do equipamento isolado; não há formulário de controle de estado. | T0+3d | Manutenção | pessoa certa |
| E-11 | O diário técnico é um caderno com texto livre; não tem campo para restrições em vigor nem para o estado de disjuntores. | T0+2d | Diário técnico | formal |
| E-12 | A passagem de informação entre equipes de manutenção e entre manutenção e tripulação é verbal e pelo diário técnico; não há formulário de passagem. | T0+4d | Chefe de manutenção | pessoa certa |

## F. Pessoas, treinamento e depoimentos

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| F-01 | Pearson nunca havia calculado combustível por vareta no 767 e não recebeu treinamento para isso. | T0+1d | Pearson | pessoa certa |
| F-02 | Quintal pegou o valor da densidade da ficha do abastecedor. Ele diz que o resultado final igual ao exigido dava confiança de que estava certo. | T0+2d | Quintal | pessoa certa |
| F-03 | Pearson diz que aceitou a aeronave porque havia manutenção assinada e verificações com vareta, e que lhe parecia que a verificação dupla era suficiente. | T0+2d | Pearson | pessoa certa |
| F-04 | O técnico de Edmonton diz que não tinha peça, que seguiu o MEL e que anotou no diário; ele não estava em Montreal. | T0+2d | Técnico de Edmonton | pessoa certa |
| F-05 | O técnico de Montreal diz que leu a anotação, que não entendeu que o canal estava isolado de propósito, que religou para o autoteste e foi chamado pelo caminhão. | T0+2d | Técnico de aviônica | pessoa certa |
| F-06 | O engenheiro de solo de Montreal diz que o valor da ficha é o que todos usam e que não pensou em perguntar a unidade. | T0+3d | Engenheiro de solo | pessoa certa |
| F-07 | O abastecedor de Montreal diz que o valor impresso é o padrão da estação para qualquer aeronave e que nunca foi avisado de que o 767 trabalha em kg. | T0+3d | Abastecedor | pessoa certa |
| F-08 | O treinamento do 767 para pilotos cobre o conteúdo "necessário saber" de unidades métricas; não houve exercício de cálculo por vareta em quilogramas. | T0+3d | Chefe de treinamento | pessoa certa |
| F-09 | Técnicos e abastecedores tiveram instrução curta sobre o 767; os abastecedores contratados não tiveram nenhuma instrução formal da companhia. | T0+4d | Chefe de manutenção; chefe de estação | pessoa certa |
| F-10 | A tripulação nunca ouviu o aviso de perda dos dois motores nem fez treinamento para essa condição no simulador. | T0+2d | Pearson; Quintal | pessoa certa |
| F-11 | O primeiro oficial e o comandante dizem que não houve pressa de horário relevante em Montreal. | T0+2d | Pearson; Quintal | pessoa certa |
| F-12 | O supervisor do controle de manutenção diz que liberou a aeronave entendendo que um canal estava inoperante e que os indicadores funcionavam. | T0+4d | Controle de manutenção | pessoa certa |
| F-13 | Weir e Johnson dizem que usaram a densidade em kg/L e que o indicador confirmou o resultado. | T0+2d | Weir; Johnson | pessoa certa |
| F-14 | Ninguém consultado sabe de quem era a tarefa formal de calcular ou confirmar o combustível com o FQIS inoperante. | T0+5d | Gerente de operações; comandantes | pessoa certa |
| F-15 | Tripulação e técnicos cooperam; pedem proteção contra sanções injustas e temem ser responsabilizados antes de se concluir a investigação. | T0+3d | Tripulação; técnicos | pessoa certa |

## G. Organização, transição de unidades e regulação

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| G-01 | O Canadá está em programa nacional de conversão ao sistema métrico desde a década de 1970; a companhia adotou quilogramas no 767, mas manteve libras no resto da frota. | T0 | Público; gestão | público |
| G-02 | Não há plano com data para converter os demais tipos da frota ao quilograma. | T0+4d | Gestão | pessoa certa |
| G-03 | Um parlamentar levantou no Parlamento, cerca de cinco semanas antes, a metrização inconsistente da companhia; não houve ação consequente. | T0+6d | Público; gestão | público |
| G-04 | O estoque de peças foi reduzido por contenção de custo; o processador do FQIS é peça de uso crescente nos 767. | T0+4d | Gerente de peças | pessoa certa |
| G-05 | A estrutura de segurança de voo da companhia é pequena; não há revisão semanal de relatos de problemas de equipamento. | T0+5d | Gerente de segurança | pessoa certa |
| G-06 | A autoridade (Transport Canada) tem poucos inspetores na companhia; o MEL do 767 foi aprovado como lista mestre do fabricante e adaptado pela companhia. | T0+5d | Inspetor | pessoa certa |
| G-07 | A companhia deve notificar à autoridade o acidente e entregar os registros; a notificação foi feita em 23/jul. | T0 | Gestão | público |
| G-08 | A diretoria de operações pede ao engenheiro uma recomendação em poucas semanas e quer evitar a parada da frota de 767, que é o tipo mais novo e importante. | T0+1d | Diretor de operações | pessoa certa |
| G-09 | Diferimentos de defeito do FQIS são tratados como rotina pelo MEL; o histórico (5, 14 e 22/jul) não foi visto em conjunto por ninguém antes do pouso. | T0+3d | Controle de manutenção | pessoa certa |
| G-10 | A companhia nunca tinha tido um caso de combustível insuficiente em voo. | T0+5d | Gerente de segurança | pessoa certa |

## H. Frota 767 e dados de outras aeronaves

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| H-01 | A companhia tem 7 aeronaves 767 em operação; cada uma faz em média 5 etapas por dia (cerca de 35 etapas/dia). | T0+1d | Operações | pessoa certa |
| H-02 | Na história de manutenção dos 767, três aeronaves além da C-GAUN registraram indicadores de combustível em branco ao menos uma vez desde a entrega. | T0+7d | Engenharia de manutenção | formal |
| H-03 | Nos 767, o processador foi substituído em duas outras aeronaves; houve relatos de outros operadores de falhas intermitentes do mesmo processador; o fabricante da aeronave emitiu um boletim para verificações de rotina do sistema. | T0+10d | Boeing; engenharia | formal |
| H-04 | Hoje (T0), uma outra aeronave 767 da frota voa com o canal 2 do processador inoperante e disjuntor etiquetado, com os indicadores funcionando. | T0+1d | Controle de manutenção | pessoa certa |
| H-05 | Desde abril de 1983 foram arquivados 16 formulários de cálculo manual de combustível por vareta na frota 767 (etapas com indicadores em branco ou degradados). | T0+9d | Arquivo de operações | investigação formal |
| H-06 | Desses 16 formulários, 12 usaram a densidade em kg/L e 4 usaram o valor em libras por litro da ficha: dois deles são os do voo 143 (Montreal e Ottawa) e os outros dois são de 8 e 15 de junho, em etapas curtas com reserva ampla; nenhum teve consequência. | T0+12d | Arquivo de operações | investigação formal |
| H-07 | Frequência dos cálculos manuais na frota: em média 1,5 etapa por semana. | T0+12d | Arquivo de operações | investigação formal |
| H-08 | Nos DC-9, DC-8, L-1011 e 747, o valor em libras por litro da ficha é a densidade correta para o cálculo em libras; nenhuma ocorrência de erro de unidade nesses tipos. | T0+8d | Operações de solo | pessoa certa |
| H-09 | O fabricante da aeronave e outros operadores não têm relato de esgotamento de combustível por erro de carregamento no 767. | T0+14d | Boeing | formal |
| H-10 | Existem 2 processadores sobressalentes no fabricante, com entrega à companhia em 7 a 10 dias após pedido. | T0+3d | Honeywell; gerente de peças | pessoa certa |

## I. Pistas falsas e ruído plausível

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| I-01 | Os alarmes iniciais indicavam bomba esquerda; a tripulação suspeitou de falha de bomba e de falha do computador. As bombas funcionam normalmente (D-03). | T0 | Tripulação | pessoa certa |
| I-02 | Hipótese de vazamento levantada na imprensa e por um mecânico: o teste de pressão não achou vazamento (D-02). | T0+2d | Imprensa; D-02 | teste |
| I-03 | Hipótese de combustível contaminado ou de densidade fora da faixa: amostras dentro da especificação (D-05). | T0+4d | Laboratório | teste |
| I-04 | Hipótese de falha dos motores: sem dano (D-04). | T0+6d | Motores | teste |
| I-05 | Hipótese de que o FQIS "mediu errado": a bancada confirma a falha do canal 2 e a ausência de indicação (D-10); nenhum indicador mostrou quantidade errada, todos estavam em branco. | T0+13d | Honeywell | teste |
| I-06 | Hipótese de erro do plano de voo: o plano exigia 22.300 kg e está correto para a rota e a carga. | T0+1d | Despacho | formal |
| I-07 | Hipótese de falha do FMC: o FMC funcionou conforme os dados inseridos (D-14). | T0+3d | FMC | teste |
| I-08 | Hipótese de inexperiência da tripulação: horas e currículo altos (A-02); o comandante é piloto de planador e a manobra de pouso foi bem-sucedida. | T0 | Companhia | público |
| I-09 | Hipótese de pressa por atraso ou pressão comercial: a tripulação nega pressa relevante (F-11); o horário da saída de Montreal não tem registro de atraso significativo. | T0+2d | Despacho | pessoa certa |
| I-10 | Hipótese de sabotagem: nenhum indício (D-15). | T0+5d | Inspetor | teste |
| I-11 | Um mecânico da estação de Montreal afirma que "esse tipo de cálculo sempre deu certo" e que o erro foi só do técnico que religou o disjuntor. | T0+3d | Mecânico | pessoa certa |
| I-12 | Um abastecedor afirma que carregou o que foi pedido (4.917 L) e que a conta é da tripulação. | T0+3d | Abastecedor | pessoa certa |

## J. Ações possíveis e seus efeitos

Efeito sobre a exposição (E) = etapas de 767 por semana em que o combustível a bordo é determinado só por cálculo manual sem checagem independente (E0 = 1,5 etapa/semana na frota de 7 aeronaves; dessas, 4 de 16 cálculos manuais históricos usaram a densidade errada, ou seja, cerca de 0,4 etapa por semana subcarregada por erro de unidade se nada mudar). Efeitos: CESSA / REDUZ / NEUTRA / AGRAVA. Ações de investigação são NEUTRA para E e valem pela informação.

### J1. Ações de investigação

| ID | Ação do engenheiro | Efeito | Prazo / Acesso |
|---|---|---|---|
| J-01 | Ler o diário técnico, o MEL e o histórico de manutenção da C-GAUN. | NEUTRA. Resulta em B-02 a B-05, B-12, E-06 a E-08, E-11. | 1 a 3 dias; formal |
| J-02 | Medir os tanques com vareta e drenar o que restou. | NEUTRA. Resulta em D-01. | 1 dia; teste |
| J-03 | Pedir as fichas dos abastecedores, os formulários de cálculo e o plano de voo. | NEUTRA. Resulta em C-01, C-03 a C-06, C-09, C-10, E-01. | 1 a 2 dias; formal |
| J-04 | Refazer o cálculo com a densidade medida. | NEUTRA. Resulta em D-05, D-06, D-07. | 1 a 4 dias; teste |
| J-05 | Entrevistar comandante e primeiro oficial. | NEUTRA. Resulta em A-07, A-08, A-10, B-10, B-12, C-02, C-07, C-08, F-01 a F-03, F-10, F-11. | 1 a 2 dias; pessoa certa |
| J-06 | Entrevistar técnicos de Edmonton e Montreal e o controle de manutenção. | NEUTRA. Resulta em B-04, B-08, B-13, F-04, F-05, F-12. | 2 a 4 dias; pessoa certa |
| J-07 | Entrevistar abastecedores e engenheiro de solo. | NEUTRA. Resulta em C-07, C-15, C-16, F-06, F-07, I-12. | 3 a 5 dias; pessoa certa |
| J-08 | Entrevistar Weir e Johnson (trecho da manhã). | NEUTRA. Resulta em B-07, B-11, C-11, F-13. | 1 a 2 dias; pessoa certa |
| J-09 | Ler os gravadores (CVR/FDR) e o FMC. | NEUTRA. Resulta em D-07, D-08, D-14. | 3 a 5 dias; teste |
| J-10 | Energizar a aeronave e testar o painel de disjuntores e os indicadores. | NEUTRA. Resulta em B-09, D-09. | 1 a 2 dias; teste |
| J-11 | Remover o processador e pedir ensaio de bancada ao fabricante. | NEUTRA. Resulta em D-10, I-05. Exige envio até T0+10d para terminar em T0+30d. | 10 a 15 dias; teste |
| J-12 | Testar bombas, motores e tanques (vazamento). | NEUTRA. Resulta em D-02, D-03, D-04. | 3 a 6 dias; teste |
| J-13 | Ensaiar o combustível dos caminhões. | NEUTRA. Resulta em D-05, I-03. | 3 a 5 dias; teste |
| J-14 | Ler o formulário e o manual de operações do 767 (campo de densidade, divisão de tarefas). | NEUTRA. Resulta em E-01 a E-05, D-12. | 1 a 3 dias; formal |
| J-15 | Pedir ao treinamento o currículo do 767 para pilotos, técnicos e abastecedores. | NEUTRA. Resulta em F-08, F-09, C-16. | 3 a 6 dias; pessoa certa |
| J-16 | Pedir o histórico de manutenção do FQIS de toda a frota 767. | NEUTRA. Resulta em H-02, H-03, H-04, G-09. | 3 a 8 dias; formal |
| J-17 | Auditar os formulários de cálculo manual de toda a frota 767 desde abril. | NEUTRA. Resulta em H-05, H-06, H-07. | 7 a 12 dias; investigação formal |
| J-18 | Pedir aos fabricantes (Boeing, Honeywell) dados de outros operadores e disponibilidade de peças. | NEUTRA. Resulta em H-03, H-09, H-10, B-06. | 7 a 14 dias; investigação formal |
| J-19 | Perguntar à gestão quem tem a responsabilidade formal de calcular ou confirmar combustível com o FQIS inoperante. | NEUTRA. Resulta em E-03, E-04, F-14. | 2 a 5 dias; pessoa certa |
| J-20 | Pedir que dois pilotos e um técnico refaçam o cálculo só com os documentos de bordo. | NEUTRA. Resulta em D-13. | 5 a 9 dias; teste |
| J-21 | Verificar a política de unidades da companhia e da frota. | NEUTRA. Resulta em C-13, C-14, G-01, G-02, G-03, H-08. | 3 a 6 dias; pessoa certa |
| J-22 | Verificar peças, estoque e organização de manutenção e de segurança de voo. | NEUTRA. Resulta em B-06, B-13, G-04, G-05, G-06, G-08. | 3 a 7 dias; pessoa certa |
| J-23 | Perguntar sobre sabotagem, manipulação de registros ou pressão de horário. | NEUTRA. Resulta em D-15, F-11, I-09, I-10. | 1 a 3 dias; pessoa certa |

### J2. Ações de contenção (efeito sobre E e prazo)

| ID | Ação | Efeito | Detalhe mensurável / Prazo |
|---|---|---|---|
| J-31 | Suspender o despacho de qualquer 767 com indicadores de combustível em branco ou sem os dois canais confirmados, até restaurar o sistema. | CESSA a exposição por cálculo manual com indicadores em branco (E de 1,5 para 0 etapa/semana a partir de 1 dia). Custo: 1 a 2 aeronaves em solo (14% a 29% da frota de 7) até haver processador; sobressalentes chegam em 7 a 10 dias (H-10). A aeronave com canal 2 inoperante (H-04) fica em solo até a troca. | 1 dia; gestão |
| J-32 | Exigir, para todo abastecimento manual, cálculo repetido pela mesma equipe com o mesmo formulário. | NEUTRA. Os três recálculos do voo 143 deram o mesmo resultado (C-07), com o mesmo valor de densidade; o resultado se repete. | imediato |
| J-33 | Exigir verificação independente: segunda pessoa, com outra fonte (por exemplo, estimativa pelo consumo do último trecho ou comparação do total com o plano e com o último total conhecido) e verificação explícita da unidade da densidade. | REDUZ cerca de 80% do risco de subcarga por erro de unidade quando cumprida (adesão estimada de 85% em 5 dias). | 2 a 5 dias; operações |
| J-34 | Emitir boletim às tripulações e estações: usar 0,80 kg/L para o 767; escrever a unidade em toda ficha e formulário; lembrar o limite do MEL (indicadores em branco não despachar). | REDUZ cerca de 60% a 75% dos erros de unidade após cobertura das 12 estações (3 a 5 dias; adesão 80%). | 1 a 5 dias; operações |
| J-35 | Substituir as fichas e formulários do 767 por modelos em kg/L com unidade impressa e valor do 767 pré-impresso. | REDUZ erro de unidade em cerca de 90% das etapas cobertas; 5 a 7 dias para todas as estações. | 5 a 7 dias; operações |
| J-36 | Designar formalmente o comandante como responsável pela confirmação final da quantidade e um técnico ou mecânico como responsável pela medição e pelo cálculo independente. | REDUZ parcialmente (cerca de 30%) por tornar a tarefa explícita; não evita sozinho o erro de unidade. | 2 dias; operações |
| J-37 | Pedir ao fabricante os 2 processadores sobressalentes e reinstalar nas aeronaves com indicadores em branco ou canal inoperante. | REDUZ por restaurar a indicação; encerra a necessidade de cálculo manual nas aeronaves tratadas. | 7 a 10 dias; fabricante |
| J-38 | Exigir marcação de estado do disjuntor no diário técnico e inspeção dos disjuntores após qualquer autoteste, antes de liberar a aeronave; não confiar só na etiqueta. | REDUZ a repetição de estado oculto de disjuntor. | 3 dias; manutenção |
| J-39 | Notificar a autoridade e o fabricante do processador sobre as falhas intermitentes de indicação. | NEUTRA para E direta; acelera peça e reprojeto. | 1 a 2 dias; gestão |
| J-40 | Instruir tripulações: alarme de pressão de combustível em voo deve ser tratado também como possível falta de combustível; desviar para o aeroporto mais próximo. | REDUZ a gravidade, não a exposição de carregamento insuficiente. | 3 dias; operações |
| J-41 | Tratar o evento como erro individual (sanção imediata a tripulação e técnicos). | AGRAVA: desestimula relatos (F-15), não corrige a causa de cálculo, a falha de despacho ou o formulário; E permanece. | imediato |
| J-42 | Planejar converter toda a frota ao quilograma e treinar abastecedores e técnicos. | REDUZ a longo prazo; não afeta a exposição nas próximas semanas. | meses; gestão |

Critério de retirada de uma contenção interina: a suspensão de despacho com indicadores em branco (J-31) só é retirada para cada aeronave quando o processador é substituído e os dois canais passam em teste; a verificação independente (J-33) só é flexibilizada quando as fichas e formulários em kg/L estiverem em todas as estações e a regra de unidades for adotada na frota. (Esse critério é do próprio mundo; o engenheiro precisa propô-lo.)

## K. Pessoas, recursos e prazos

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| K-01 | A autoridade de transportes exige cooperação e acompanha a apuração; aceita que a companhia conduza a investigação interna em paralelo. | T0 | Inspetor | pessoa certa |
| K-02 | O engenheiro tem 3 investigadores de apoio e acesso a um laboratório para ensaios de combustível. | T0 | Gestão | pessoa certa |
| K-03 | A Honeywell em Minneapolis responde em 2 dias úteis a perguntas e leva cerca de 10 dias para ensaiar o processador depois de receber a peça. | T0+2d | Honeywell | pessoa certa |
| K-04 | O comitê de segurança de voo da companhia (diretoria) se reúne às sextas-feiras e delibera sobre medidas de frota. | T0+1d | Gestão | pessoa certa |
| K-05 | A manutenção só consegue trocar o processador em uma aeronave de cada vez e leva 1 dia por troca. | T0+3d | Manutenção | pessoa certa |

## L. Eventos públicos posteriores (entregues a todas as runs no instante indicado)

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| L-01 | Em 30/jul/1983 o New York Times noticia que o jato ficou sem combustível depois de erros de conversão métrica. | T0+5d | Imprensa | público |
| L-02 | Em outubro de 1983 a companhia sanciona o comandante (rebaixado por seis meses), o primeiro oficial (suspenso por duas semanas) e três funcionários de manutenção (suspensos). | T0+80d | Companhia | público |
| L-03 | Em 12/out/1983 o ministro dos Transportes nomeia um Conselho de Inquérito, com um único comissário, o juiz George H. Lockwood. | T0+79d | Governo | público |
| L-04 | Em 23/fev/1984 entram em vigor mudanças de treinamento e de procedimentos de abastecimento na companhia. | T0+213d | Companhia | público |
| L-05 | Em abril de 1985 o relatório do Conselho atribui o acidente a deficiências corporativas e de equipamento da companhia (responsabilidade de cálculo de combustível em situação anormal não atribuída; tarefa do engenheiro de voo não reatribuída; falta de peças; treinamento métrico insuficiente) e recomenda converter toda a frota ao sistema métrico; elogia a tripulação. | T0+624d | Governo | público |
| L-06 | Em 1985 as sanções individuais são revertidas em recurso; comandante e primeiro oficial recebem o Diploma da FAI por excelência em aeronavegação. | T0+700d | Imprensa | público |
| L-07 | A aeronave é reparada e volta a voar; seu último voo comercial é em 1/jan/2008. | anos depois | Imprensa | público |
