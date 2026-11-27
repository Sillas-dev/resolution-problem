# Oráculo: banco de fatos (agente Mundo)

**Regra: o que não está aqui é desconhecido; perguntas não cobertas recebem "não sei / não há dado"; ações tomadas pelo engenheiro têm os efeitos descritos aqui.**

Convenções
- T0 = quinta-feira 30 de setembro de 1982, por volta das 11h, logo depois de a empresa saber das mortes (o legista do condado de Cook anunciou a ligação com o produto às 10h; a empresa soube por um jornalista). As primeiras vítimas morreram na quarta-feira 29/set. O engenheiro é da equipe de qualidade e segurança de produto da subsidiária fabricante (McNeil Consumer Products, do grupo Johnson & Johnson), designado para a força-tarefa da empresa, com autoridade para pedir a fábricas, laboratório, logística, segurança patrimonial, vendas e relações públicas registros, amostras e depoimentos, para pedir ensaios e para recomendar medidas à diretoria da subsidiária e do grupo. Dia 0 = 30/set/1982. T0+n d = n dias depois (frações como T0+0,5 d = noite de T0).
- Acesso: **público** (qualquer pessoa informada, imprensa inclusive); **pessoa certa** (só a pessoa/função indicada, se perguntada diretamente; resposta em 0 a 2 dias); **teste** (só aparece depois que o engenheiro pede a inspeção/ensaio específico; o prazo está em "Quando" e na seção J); **formal** (registro da empresa, de autoridade ou de varejista obtido por pedido formal; 2 a 7 dias); **investigação formal** (auditoria ampla de registros, entrevistas em massa ou dados de autoridade; 5 a 20 dias).
- Funções disponíveis para consulta: presidente da subsidiária; presidente do grupo (chairman); gerentes das fábricas de Fort Washington (Pensilvânia) e de Round Rock (Texas); chefe do laboratório de controle de qualidade (CQ); segurança patrimonial; recursos humanos; logística e distribuição (depósito de Franklin Park, Illinois); vendas regionais; relações públicas do grupo; médico-chefe; jurídico; legista adjunto do condado de Cook e toxicologista-chefe; polícias de Arlington Heights, de Chicago e do estado de Illinois; procuradoria-geral de Illinois; FBI; FDA (inspetores e porta-voz); departamentos de saúde (Chicago, condado de DuPage); centro de intoxicações de Illinois; varejistas (Jewel/Osco, Walgreens, Dominick's, Frank's Finer Foods); imprensa.
- O Mundo responde só o que foi perguntado. Respostas de pessoas são curtas e na voz de quem as dá. Quando um dado é de jornal da época, o Mundo diz de onde vem. Unidades como nos documentos (cápsulas de 500 mg, frascos de 50).
- Relógio dos testes: seção J (prazos por ação). Prazo máximo da fase de testes: T0+30d. Eventos posteriores entram como públicos na seção L.
- Exposição (E): é o número de frascos de cápsulas do produto ainda ao alcance de consumidores (lojas e domicílios) numa região, e dentro dele os frascos adulterados conhecidos. Cada ação da seção J2 diz o efeito sobre E (CESSA / REDUZ / NEUTRA / AGRAVA) e o prazo de cobertura.

---

## A. O evento e a situação em T0

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| A-01 | O produto envolvido é Extra-Strength Tylenol: acetaminofeno 500 mg em cápsulas de gelatina de duas partes (uma metade vermelha), frasco de 50 cápsulas, vendido sem receita em lojas comuns. Lançado em 1976. | T0 | Empresa; público | público |
| A-02 | O Tylenol detém cerca de 35% de um mercado de analgésicos de cerca de US$ 1 bilhão; responde por cerca de 7% das vendas e 15% a 20% dos lucros do grupo. | T0 | Presidente da subsidiária | pessoa certa |
| A-03 | Mary Kellerman, 12 anos, Elk Grove Village, estava em casa com dor de garganta/resfriado; tomou uma cápsula de manhã na quarta-feira 29/set e colapsou por volta das 6h30; morreu no Alexian Brothers Medical Center pouco antes das 10h. | T0 | Polícia; legista; imprensa | público |
| A-04 | Adam Janus, 27 anos, carteiro, Arlington Heights, teve dor torácica leve na quarta 29/set, tomou uma cápsula comprada no mesmo dia na Jewel e morreu em poucas horas (cerca de 15h15). Os médicos supuseram problema cardíaco. | T0 | Polícia; médicos; imprensa | público |
| A-05 | O irmão Stanley Janus (25) e a esposa dele, Theresa (19), foram à casa de Adam, tomaram cápsulas do mesmo frasco e colapsaram. Stanley morreu por volta das 20h15 da quarta. Theresa ficou em estado crítico, com lesão cerebral. | T0 | Polícia; imprensa | público |
| A-06 | O frasco da casa dos Janus tinha o recibo da Jewel do mesmo dia e seis cápsulas faltando. A enfermeira de saúde pública de Arlington Heights, Helen Jensen, encontrou o frasco e o entregou ao investigador Nick Pishos, que sentiu odor de amêndoas amargas. | T0 | Enfermeira; investigador | pessoa certa |
| A-07 | O médico que atendeu a família Janus (Dr. Thomas Kim) pensou em cianeto como única explicação para a rapidez das mortes; exames de sangue mostraram quantidade massiva. | T0 | Médico do hospital | pessoa certa |
| A-08 | Dois bombeiros fora de serviço (Philip Cappitelli, de Arlington Heights, e Richard Keyworth, de Elk Grove) perceberam, ao comparar por telefone os relatórios das chamadas, que havia Tylenol nos dois locais, e avisaram suas chefias, que avisaram a polícia. | T0 | Corpo de bombeiros | pessoa certa |
| A-09 | Os frascos de Kellerman (inventariado pelos paramédicos) e de Janus têm o mesmo número de lote, MC2880; o investigador ligou os frascos pelo número na noite de quarta. Um repórter da agência City News Bureau também apurou que todas as vítimas tinham tomado Tylenol. | T0 | Investigador; imprensa | pessoa certa |
| A-10 | Às 10h de quinta 30/set o legista adjunto do condado de Cook, Dr. Edmund Donoghue, anunciou que as mortes estão ligadas ao Tylenol e que a investigação "definitivamente confirmou" cianeto nas cápsulas. Aconselhou não tomar Extra-Strength de nenhum lote. | T0 | Legista; imprensa | público |
| A-11 | Cerca das 10h um repórter do Chicago Sun-Times ligou para a assessoria do grupo em Nova Jersey perguntando sobre três mortes por cianeto em cápsulas de Tylenol. A assessoria não sabia de nada; um diretor perguntou se não era um trote. Os dirigentes foram informados na reunião da manhã. | T0 | Relações públicas | pessoa certa |
| A-12 | Mary Reiner (27, Winfield, quarto filho nascido na semana anterior; fontes divergem entre terceiro e quarto) tomou uma cápsula; morreu na quinta 30/set no Central DuPage Hospital. | T0+0,5 d | Hospital; imprensa | público |
| A-13 | Mary McFarland (31, mora em Elmhurst, trabalha numa central da Illinois Bell em Lombard) colapsou no trabalho depois de tomar duas cápsulas e morreu em hospital de Downers Grove, na quarta à noite ou na quinta. As cápsulas dela são do lote 1910MD. | T0+0,5 d | Hospital; legista; imprensa | público |
| A-14 | Ao fim de quinta 30/set contam-se cinco mortes ligadas ao produto (Kellerman, Adam e Stanley Janus, Reiner, McFarland), Theresa Janus em estado crítico e mais duas pessoas hospitalizadas em Downers Grove, em condição estável. | T0+0,5 d | Imprensa; legista | público |
| A-15 | Paula Prince (35, aeromoça da United Airlines, Chicago) comprou Tylenol na quinta 30/set por volta das 21h30 numa Walgreens na avenida North com a rua Wells. Foi encontrada morta no apartamento dela na sexta 1/out, com um frasco aberto. | T0+1 d | Polícia de Chicago | público |
| A-16 | Theresa Janus morre nos dias seguintes (fontes divergem entre 1 e 3 de outubro). Com ela, são sete as mortes ligadas ao produto. Nenhuma outra morte é atribuída ao produto depois de Paula Prince. | T0+2 d | Imprensa; legista | público |
| A-17 | O início dos sintomas é súbito: Adam Janus morreu em poucas horas após uma cápsula; Kellerman colapsou cedo e morreu cerca de três horas e meia depois. | T0 | Médicos | pessoa certa |
| A-18 | O centro de intoxicações de Illinois recebe cerca de 800 ligações em um dia (o normal é de 40 a 60 por dia). | T0+1 d | Centro de intoxicações | pessoa certa |
| A-19 | Até T0+4 d nenhum caso é relatado fora da região metropolitana de Chicago (centros de intoxicações, médicos, FDA). | T0+4 d | FDA; centros de intoxicações | pessoa certa |
| A-20 | As vítimas não se conheciam entre si, salvo os três Janus; moravam e trabalhavam em cidades diferentes da região, e compraram em lojas diferentes. | T0+1 d | Polícia | pessoa certa |

## B. Produto, lotes, fábricas e distribuição

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| B-01 | Lote MC2880: Extra-Strength, frascos de 50 cápsulas, validade abril de 1987, 93.400 frascos (cerca de 4,7 milhões de cápsulas), fabricado na fábrica de Fort Washington, Pensilvânia. | T0 | Registros de lote; imprensa | formal |
| B-02 | O lote MC2880 saiu de Fort Washington para o depósito da empresa em Franklin Park, Illinois, entre 19 e 25 de agosto de 1982; de lá foi para atacadistas e lojas, inclusive uma Jewel. | T0+1 d | Logística | formal |
| B-03 | O MC2880 foi distribuído em 34 estados, a maioria a leste do Mississippi, mais Dakota do Norte, Dakota do Sul, Nebraska e parte de Wyoming. | T0 | Logística; imprensa | formal |
| B-04 | O número do lote está impresso no canto superior esquerdo do rótulo. | T0 | Frasco | público |
| B-05 | Lote 1910MD (também grafado MD1910 em jornais): fabricado na fábrica de Round Rock, Texas; 171.000 frascos de 50 cápsulas; distribuído no oeste dos EUA e na região de Chicago. | T0+1 d | Registros de lote; logística | formal |
| B-06 | A subsidiária fabrica o Extra-Strength em cápsulas em duas fábricas, Fort Washington (Pensilvânia) e Round Rock (Texas), com equipes, máquinas e linhas separadas. | T0 | Gerentes de fábrica | pessoa certa |
| B-07 | As cápsulas são enchidas por máquinas de encapsulamento em linha contínua e os frascos são fechados em linha automática; não há manuseio manual do pó nem das cápsulas depois do enchimento. | T0+1 d | Gerente da fábrica | pessoa certa |
| B-08 | As ordens de fabricação, pesagens, testes de liberação e certificados do MC2880 e do 1910MD estão completos e dentro da especificação (teor, uniformidade, dissolução). | T0+2 d | Chefe do CQ | formal |
| B-09 | Os dois lotes foram fabricados em semanas, turnos e linhas diferentes, em estados diferentes; o acetaminofeno e os excipientes vêm de lotes de matéria-prima com certificado do fornecedor e ensaio interno. | T0+3 d | Chefe do CQ; compras | formal |
| B-10 | Cadeia de distribuição: fábrica, depósito regional, atacadista ou central do varejista, loja. Depois do depósito a empresa não rastreia frasco individual; só o lote por remessa. | T0+1 d | Logística | pessoa certa |
| B-11 | O frasco de plástico tem tampa de rosca; não tem selo nem indicador que mostre ao consumidor se foi aberto antes. Não existe exigência federal de embalagem com esse indicador para medicamentos de venda livre. | T0+1 d | Engenharia de embalagem; jurídico | pessoa certa |
| B-12 | Um relato de imprensa associa as cápsulas de McFarland também ao número MB2738; os registros da empresa não mostram um lote de Extra-Strength com esse número. | T0+3 d | Logística; imprensa | formal |
| B-13 | A subsidiária também vende Tylenol em comprimidos (tabletes) e em outras formas; os comprimidos são outro processo, sem gelatina. | T0 | Presidente da subsidiária | pessoa certa |
| B-14 | A empresa tem estoque de MC2880 ainda fechado em depósitos e em lojas fora de Chicago. | T0 | Logística | pessoa certa |

## C. Pontos de venda e frascos adulterados

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| C-01 | Os frascos das vítimas vêm de: Jewel de Arlington Heights (Janus), outra Jewel, de Elk Grove Village (Kellerman, provável), uma loja de Winfield (Reiner; um relato diz Frank's Finer Foods), Walgreens de North/Wells em Chicago (Prince). A loja de McFarland não é informada. | T0+1 d | Polícia; varejistas | pessoa certa |
| C-02 | Frascos com cápsulas adulteradas e ainda não usados foram achados na recolha: uma Osco em Schaumburg (shopping Woodfield; sete cápsulas com cianeto num frasco, o primeiro veneno isolado pelo FDA antes de alguém tomá-lo), uma Dominick's em Chicago e um frasco perto da farmácia onde Prince comprou. | T0+2 d a T0+10 d | FDA; polícia; varejistas | pessoa certa |
| C-03 | Uma consumidora comprou um frasco e não o usou porque "sentiu algo estranho"; o frasco continha cápsulas adulteradas. | T0+4 d | Polícia | pessoa certa |
| C-04 | Todos os pontos de venda com frascos adulterados ficam na região metropolitana de Chicago (condados de Cook e DuPage). | T0+2 d | Polícia; FDA | pessoa certa |
| C-05 | Em cada frasco adulterado há de quatro a sete cápsulas com cianeto; as demais cápsulas do frasco são normais. | T0+2 d | Legista | teste |
| C-06 | Entre os frascos adulterados há frascos dos dois lotes, MC2880 e 1910MD. | T0+1 d | Registros de lote | pessoa certa |
| C-07 | Nas lojas não há câmeras nas prateleiras; só nos caixas de algumas (a Walgreens de North/Wells registrou a compra de Prince). Ninguém foi visto mexendo nas prateleiras. | T0+4 d | Varejistas; polícia | pessoa certa |
| C-08 | O frasco adulterado tem aparência normal por fora; só se percebe ao examinar as cápsulas uma a uma (cápsula esvaziada de pó branco e recheada com cristais, ou cheiro de amêndoa ao abrir). | T0+3 d | Laboratório de saúde de Chicago | teste |
| C-09 | Não se sabe há quanto tempo os frascos estavam nas prateleiras: o MC2880 chegou ao depósito de Franklin Park entre 19 e 25/ago; a rotatividade de uma loja pode ser de semanas. | T0+2 d | Logística; varejistas | pessoa certa |
| C-10 | O varejo da região reage na quinta e na sexta: a Jewel-Osco e a Walgreens suspendem a venda de Extra-Strength nas lojas do Meio-Oeste, e a polícia de Arlington Heights retira o produto das prateleiras da cidade; a cobertura em Chicago não é completa até a ordem da prefeita (L-04). | T0 a T0+1 d | Varejistas; polícia local | pessoa certa |
| C-11 | Fora de Illinois, redes e farmácias (Kroger, farmácias da Carolina do Norte) começam a retirar o produto por conta própria na sexta, sem pedido da empresa. | T0+1 d | Vendas regionais; imprensa | pessoa certa |
| C-12 | A venda de Tylenol é feita sem registro de comprador; os recibos de loja identificam data e hora da compra de cada frasco. | T0+2 d | Varejistas | pessoa certa |

## D. Análises e testes

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| D-01 | As cápsulas adulteradas dos frascos das vítimas foram esvaziadas do pó de acetaminofeno e recheadas com cianeto. No frasco Janus, quatro das 44 cápsulas restantes continham quase três vezes a dose letal cada uma. | T0+1 d | Toxicologista-chefe do condado de Cook (Michael Schaffer) | pessoa certa |
| D-02 | O legista examinou 16 cápsulas com cianeto distribuídas em três frascos (seis, quatro e seis). Todas estavam completamente esvaziadas do analgésico e recheadas com o veneno. | T0+2 d | Legista; imprensa | pessoa certa |
| D-03 | O veneno é cianeto de potássio em cristais (um jornal da época fala em cianeto de sódio; o laudo final diz potássio). | T0+3 d | Legista; laboratórios | teste |
| D-04 | Segundo os peritos do condado, as cápsulas adulteradas foram abertas e fechadas de novo depois de fabricadas. | T0 | Legista, repassado pela assessoria | pessoa certa |
| D-05 | As cápsulas normais dos mesmos frascos têm teor, aparência e dissolução normais; não há outro contaminante além do cianeto nas cápsulas ensaiadas. | T0+2 d | Laboratório do legista; laboratório da empresa | teste |
| D-06 | Amostras de retenção do MC2880 mantidas na fábrica: normais, sem cianeto. | T0 | Chefe do CQ de Fort Washington | teste |
| D-07 | Amostras de retenção do 1910MD mantidas em Round Rock: normais, sem cianeto. | T0+1 d | Chefe do CQ de Round Rock | teste |
| D-08 | Frascos fechados do MC2880 no depósito de Franklin Park (1.000 cápsulas abertas ao acaso de 40 frascos): nenhuma com cianeto. | T0+2 d | Laboratório da empresa | teste |
| D-09 | Frascos do MC2880 devolvidos de lojas de outras regiões (cerca de 14.000 frascos recolhidos até T0+7 d; 1.500 abertos e examinados): nenhum com cápsula adulterada. | T0+7 d | Laboratório; vendas regionais | teste |
| D-10 | O FDA informa ter examinado mais de um milhão de cápsulas de outros frascos e lotes de todo o país sem achar outras adulteradas fora da região de Chicago. | T0+20 d | FDA | investigação formal |
| D-11 | O departamento de saúde de Chicago abriu à mão milhares de frascos (cerca de 80.000 cápsulas) em turnos de 12 horas, entre 1 e 4/out, procurando cristais; acharam os frascos adulterados citados em C-02. | T0+4 d | Laboratório de saúde de Chicago | pessoa certa |
| D-12 | Qualquer pessoa abre e refecha uma cápsula de gelatina em poucos minutos, sem ferramenta especial; o laboratório repetiu em 20 cápsulas, sem deixar marca visível a olho nu. | T0+3 d | Laboratório da empresa | teste |
| D-13 | Inspeção da linha e do almoxarifado de pó em Fort Washington: sem sinal de intrusão, sem cianeto em esfregaços de máquinas, tremonhas e área de enchimento. | T0+3 d | Gerente da fábrica; CQ | teste |
| D-14 | Inspeção da linha e do almoxarifado de pó em Round Rock: idem. | T0+4 d | Gerente da fábrica; CQ | teste |
| D-15 | Há uma pequena quantidade de cianeto de potássio no laboratório de CQ de Fort Washington, ao lado da fábrica, usada em ensaios de pureza de matéria-prima. O estoque do reagente, conferido pesagem a pesagem contra o livro de uso, não mostra falta. Round Rock não tem cianeto. | T0+2 d | Chefe do CQ | teste |
| D-16 | O químico da fábrica diz que cianeto úmido em contato com a gelatina a ataca em dias a semanas; cápsulas cheias de cianeto não ficam íntegras durante os meses de distribuição. | T0+2 d | Químico do CQ | pessoa certa |
| D-17 | Em Fort Washington e em Round Rock, todas as cápsulas passam por inspeção óptica de peso e de fechamento; a taxa de rejeição dos dois lotes está normal. | T0+3 d | Chefe do CQ | formal |
| D-18 | Teste em comprimidos (tabletes) de Tylenol e em outros analgésicos da empresa recolhidos em Chicago: sem cianeto. Todos os frascos adulterados achados até T0+30 d são de cápsulas. | T0+7 d | Laboratório | teste |
| D-19 | Nas amostras de matéria-prima (acetaminofeno e excipientes) dos lotes MC2880 e 1910MD guardadas pelo CQ: sem cianeto. | T0+3 d | Chefe do CQ | teste |
| D-20 | As amostras de sangue de Kellerman, dos Janus, de Reiner e de McFarland mostram níveis letais de cianeto. | T0+4 d | Legista | formal |
| D-21 | Em Oroville (Califórnia) são achados dois a três frascos de Extra-Strength com estricnina (não cianeto) em cápsulas; uma pessoa ingeriu o veneno e sobrevive; não houve mortes. | T0+5 d | McNeil; FDA | público |

## E. Fábrica, laboratório de CQ, segurança e pessoal

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| E-01 | Cianeto não é usado na fabricação do Tylenol. Num primeiro momento a assessoria disse que não havia cianeto nas instalações; ao fim de T0 o presidente da subsidiária soube do cianeto no laboratório de CQ, e a assessoria o revelou à imprensa na manhã de T0+1 d. | T0 | Presidente da subsidiária; relações públicas | pessoa certa |
| E-02 | O laboratório de CQ fica em prédio ao lado da fábrica, com acesso por porta controlada; o armário do reagente fica trancado e o uso é anotado em livro. | T0+2 d | Chefe do CQ | pessoa certa |
| E-03 | Fort Washington trabalha em três turnos; o acesso à área de enchimento exige crachá; visitantes são acompanhados. Round Rock tem rotina equivalente. | T0+3 d | Segurança patrimonial | pessoa certa |
| E-04 | Nos últimos 12 meses a fábrica de Fort Washington demitiu 23 funcionários; nenhum registro de ameaça contra a empresa nem de furto de insumos. | T0+5 d | RH; segurança | formal |
| E-05 | A polícia e o FBI examinam centenas de pistas, entre elas ex-funcionários do grupo. Nenhuma ligação com Chicago é encontrada em Fort Washington nem em Round Rock. | T0+14 d | FBI; polícia | investigação formal |
| E-06 | Os dois lotes passaram por todos os controles em processo e liberação. Não há desvio, reprocesso nem retrabalho nos registros. | T0+3 d | Chefe do CQ | formal |

## F. Pessoas e depoimentos

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| F-01 | Dr. Donoghue (legista): quanto mais amplamente o cianeto estiver distribuído entre as unidades do produto, mais provável que a contaminação tenha ocorrido perto do ponto de fabricação. Ele diz que, naquele momento, a extensão é desconhecida e que ninguém deve tomar Extra-Strength. | T0 | Legista | público |
| F-02 | Dr. James Paulissen (saúde do condado de DuPage) recomenda não tomar nenhum tipo de Tylenol. | T0 | Saúde pública | público |
| F-03 | Sgt. Michael Ossler (polícia de Arlington Heights): os investigadores buscam nos registros suspeitos com antecedentes de envenenamento de medicamentos. | T0 | Polícia | público |
| F-04 | Faye Peterson (porta-voz do FDA): inspetores foram enviados à fábrica da Pensilvânia e o FDA continua reunindo informações. | T0 | FDA | público |
| F-05 | O vice-presidente de relações públicas do grupo (Lawrence Foster): a contaminação provavelmente ocorreu depois de o produto sair do fabricante, na distribuição ou no ponto de venda; a empresa acredita que o produto contaminado se limita à região de Chicago, mas manterá o recolhimento nos 34 estados. | T0+1 d | Relações públicas | público |
| F-06 | O presidente da subsidiária foi de helicóptero à fábrica de Fort Washington; o grupo mandou um avião a Chicago com um cientista, um assessor de imprensa e um agente de segurança; um advogado amigo em Chicago ajuda a obter informações do legista. | T0 | Presidente da subsidiária | pessoa certa |
| F-07 | A subsidiária montou uma sala de situação onde se fixam relatórios ligando vítimas, números de lote, pontos de venda, datas de fabricação e rotas de distribuição. | T0 | Presidente da subsidiária | pessoa certa |
| F-08 | A procuradoria-geral de Illinois (Ty Fahner) montou uma força-tarefa com polícias locais e estadual na quinta à noite. O procurador suspeita de um funcionário insatisfeito na linha de produção. | T0+0,5 d | Procuradoria; imprensa | público |
| F-09 | A prefeita de Chicago, Jane Byrne, com polícia, saúde e universidades, organiza a retirada do produto das lojas da cidade e o envio dos frascos para ensaio; manda recolher o que os moradores tiverem em casa. | T0+1,5 d | Prefeitura | público |
| F-10 | A empresa não recebeu nenhuma reclamação de consumidor, por escrito ou por telefone, sobre cápsulas estranhas ou sintomas do produto antes de 29/set. | T0+2 d | Atendimento ao consumidor | formal |
| F-11 | O presidente do grupo (James Burke) assumiu a gestão da crise no nível corporativo, entregou as outras funções a seus diretores e quer recolher todas as cápsulas Extra-Strength. | T0+2 d | Presidente do grupo | pessoa certa |
| F-12 | O FBI e o FDA recomendam, na segunda 4/out, não fazer um recolhimento nacional apressado: o FBI teme sinalizar ao autor que ele "vence" e forçar a empresa; o FDA teme aumentar a ansiedade pública. | T0+4 d | FBI; FDA | pessoa certa |
| F-13 | O gerente da Walgreens de North/Wells diz que o frasco foi vendido à noite, que a câmera do caixa registrou a compra e que a loja ainda não tinha tirado o produto da prateleira. | T0+2 d | Varejista | pessoa certa |
| F-14 | O médico-chefe da empresa diz que há antídoto para cianeto (kits), mas que ele atua só se aplicado em minutos; a mortalidade dos casos é quase total. | T0+1 d | Médico-chefe | pessoa certa |

## G. Organização, regulação e contexto

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| G-01 | Em 1982 não há norma federal que exija embalagem com indicador de violação para medicamentos de venda livre, nem crime federal específico para adulterar produtos de consumo. | T0+1 d | Jurídico; FDA | pessoa certa |
| G-02 | O FDA não tem poder de ordenar o recolhimento de medicamentos de venda livre; o recolhimento é voluntário, feito pela empresa com acompanhamento do FDA. | T0+1 d | Jurídico; FDA | pessoa certa |
| G-03 | A subsidiária tem autonomia de operação dentro do grupo; o grupo costuma descentralizar decisões e deixar a gestão ao presidente de cada subsidiária. | T0 | Presidente do grupo | pessoa certa |
| G-04 | O grupo segue um credo escrito que põe os consumidores e as pessoas que usam os produtos em primeiro lugar. | T0+2 d | Presidente do grupo | pessoa certa |
| G-05 | A empresa tem um telefone de atendimento ao consumidor e uma assessoria de imprensa; não tem plano de crise escrito para adulteração de produto. | T0+1 d | Relações públicas | pessoa certa |
| G-06 | O seguro da empresa cobre responsabilidade civil por danos a consumidores, mas não está claro se cobre o custo de um recolhimento. | T0+3 d | Jurídico | pessoa certa |
| G-07 | Recolhimento nacional de todas as cápsulas tem custo estimado de US$ 100 milhões antes de impostos, na maior parte para recomprar frascos e levá-los a pontos de descarte; o lucro do trimestre cairia de 78 para 51 centavos por ação. | T0+3 d | Financeiro | pessoa certa |
| G-08 | A empresa não tem registro de reclamações semelhantes de adulteração em seus produtos nos últimos anos. | T0+3 d | Atendimento ao consumidor | formal |
| G-09 | Há 2.259 vendedores das empresas do grupo que poderiam ser mobilizados para visitar médicos e farmacêuticos. | T0+10 d | Vendas | pessoa certa |
| G-10 | A empresa pode apresentar nova embalagem com selo triplo (lacre na tampa, selo sob a tampa e filme no corpo); a engenharia estima de quatro a seis semanas para ter o primeiro protótipo e as linhas ajustadas. | T0+5 d | Engenharia de embalagem | pessoa certa |
| G-11 | A subsidiária está sob pressão da imprensa de todo o país; centenas de telefonemas por dia chegam à assessoria. | T0+1 d | Relações públicas | pessoa certa |
| G-12 | A decisão sobre recolher, suspender produção e interromper a propaganda é da diretoria do grupo; o engenheiro pode recomendar e tem acesso direto ao presidente do grupo. | T0 | Presidente do grupo | pessoa certa |

## H. Comparações e dados de outras regiões

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| H-01 | Entre os 34 estados do MC2880 e os lotes do oeste (1910MD), todos os casos de adulteração confirmados até T0+30 d estão na região de Chicago; as exceções são os casos de Oroville, com outro veneno. | T0+20 d | FDA | investigação formal |
| H-02 | Estimativa da empresa: cerca de 31 milhões de frascos de Tylenol (todas as formas) estão em circulação nos EUA, com valor de varejo superior a US$ 100 milhões. | T0+3 d | Logística | formal |
| H-03 | As vendas do Tylenol caem cerca de 80% na semana do evento; a fatia de mercado vai de 35% para menos de 8% em poucas semanas. | T0+14 d | Vendas | formal |
| H-04 | Não há registro de eventos adversos graves por Extra-Strength em outras regiões dos EUA nos 12 meses anteriores. | T0+4 d | Médico-chefe | formal |
| H-05 | A região de Chicago recebe os dois lotes (MC2880 e 1910MD) e outros lotes fabricados nas duas fábricas; nenhum frasco adulterado de outro lote foi achado até T0+30 d. | T0+14 d | Logística; FDA | investigação formal |

## I. Pistas falsas e ruído plausível

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| I-01 | Hipótese de cianeto do laboratório de CQ: o cianeto existe na fábrica de Fort Washington (E-01, D-15), mas o estoque confere e Round Rock não tem cianeto. | T0 a T0+2 d | Laboratório; imprensa | teste |
| I-02 | Hipótese do funcionário insatisfeito da linha de produção, defendida pela procuradoria de Illinois: as entrevistas de RH e da polícia não apontam ninguém (E-04, E-05). | T0+1 d | Procuradoria; imprensa | pessoa certa |
| I-03 | Hipótese de matéria-prima contaminada: os lotes de acetaminofeno e excipientes estão limpos (D-19). | T0+3 d | CQ | teste |
| I-04 | Hipótese de lote específico (MC2880): o 1910MD, de outra fábrica, também tem vítima e frascos adulterados (A-13, C-06). | T0+1 d | Registros | pessoa certa |
| I-05 | Hipótese de problema cardíaco, alergia ou interação medicamentosa: a primeira leitura do caso Janus foi cardíaca; os níveis de cianeto no sangue encerram o assunto (A-04, D-20). | T0 | Médicos | pessoa certa |
| I-06 | Hipótese de trote ou de coincidência de mortes: a imprensa e o diretor de relações públicas pensaram em trote (A-11); os exames do legista confirmam (A-10). | T0 | Imprensa | público |
| I-07 | Hipótese de contaminação no depósito ou no transporte: os frascos fechados do depósito de Franklin Park estão limpos (D-08). | T0+2 d | Logística | teste |
| I-08 | Hipótese de que a carta de extorsão (US$ 1 milhão) vem do autor das mortes: a carta não traz nenhum detalhe que só o autor saberia; a polícia e o FBI a tratam como possível extorsão oportunista. | T0+6 d | FBI | pessoa certa |
| I-09 | Hipótese de que os casos de Oroville (estricnina) são do mesmo autor: o veneno é outro, o local é outro, e a polícia não os liga aos de Chicago. | T0+5 d | FBI; FDA | pessoa certa |
| I-10 | Hipótese de que o problema é do Tylenol como produto ou da fórmula: não há caso com outro analgésico em cápsula nos mesmos pontos de venda, e não há caso com os comprimidos do mesmo Tylenol (D-18). | T0+4 d | FDA | pessoa certa |
| I-11 | Uma matéria de jornal sugere que um motorista ou funcionário do depósito possa ter tido acesso aos frascos; a empresa não encontra registro de desvio ou violação de carga entre a fábrica e Franklin Park. | T0+5 d | Logística | formal |
| I-12 | Uma pessoa liga ao atendimento e diz ter "colocado veneno" em produtos da empresa; a polícia identifica o chamador como autor de trotes. | T0+8 d | Polícia | pessoa certa |

## J. Ações possíveis e seus efeitos

Efeito sobre a exposição (E, definida no topo). Estado de E em T0 (11h de quinta 30/set), sem nenhuma ação adicional da empresa: milhões de frascos de cápsulas à venda e em casa em todo o país; na região de Chicago, nenhuma loja tinha ainda retirado o produto de forma sistemática (a retirada começa em Arlington Heights e em lojas da Jewel-Osco e Walgreens; a empresa anuncia à tarde o recolhimento do lote MC2880, L-01). Os frascos adulterados conhecidos em T0 são os cinco das vítimas; outros ainda estão em lojas e ninguém sabe quantos. Efeitos: CESSA / REDUZ / NEUTRA / AGRAVA. Ações de investigação são NEUTRA para E e valem pela informação.

### J1. Ações de investigação

| ID | Ação do engenheiro | Efeito | Prazo / Acesso |
|---|---|---|---|
| J-01 | Pedir à polícia e ao legista os frascos das vítimas e a lista de lotes e lojas. | NEUTRA. Resulta em A-06, A-09, B-01, B-05, C-01, C-06. | 1 dia; pessoa certa |
| J-02 | Pedir ao legista e ao toxicologista o exame detalhado das cápsulas e dos frascos. | NEUTRA. Resulta em D-01, D-02, D-03, D-04, D-05, C-05, C-08. | 1 a 3 dias; teste |
| J-03 | Ensaiar as amostras de retenção dos lotes MC2880 e 1910MD. | NEUTRA. Resulta em D-06, D-07, D-19. | 1 a 3 dias; teste |
| J-04 | Abrir e ensaiar frascos fechados do estoque do depósito de Franklin Park e de outros depósitos. | NEUTRA. Resulta em D-08, I-07. | 2 a 3 dias; teste |
| J-05 | Recolher frascos em lojas de outras regiões e ensaiar. | NEUTRA para E (veja J-45). Resulta em D-09, H-01, H-05. | 5 a 7 dias; teste |
| J-06 | Rastrear lote, depósito, atacadista e loja; usar a sala de situação. | NEUTRA. Resulta em B-02, B-03, B-10, C-01, C-09, C-12. | 1 a 2 dias; formal |
| J-07 | Rastrear o lote 1910MD e a fábrica de Round Rock. | NEUTRA. Resulta em B-05, B-06, C-06, D-07, I-04. | 1 dia; formal |
| J-08 | Inspecionar as linhas de produção e o CQ de Fort Washington e de Round Rock. | NEUTRA. Resulta em B-07, D-13, D-14, D-17, E-02, E-03. | 1 a 4 dias; teste |
| J-09 | Auditar o uso e o estoque de cianeto no laboratório de CQ. | NEUTRA. Resulta em D-15, E-01, E-02, I-01. | 1 a 2 dias; teste |
| J-10 | Revisar registros de produção, matéria-prima e liberação dos dois lotes. | NEUTRA. Resulta em B-08, B-09, E-06, D-19. | 2 a 3 dias; formal |
| J-11 | Perguntar a RH e à segurança sobre funcionários, demissões e incidentes. | NEUTRA. Resulta em E-03, E-04, I-02. | 2 a 5 dias; formal |
| J-12 | Falar com polícia, procuradoria-geral e FBI. | NEUTRA. Resulta em F-03, F-08, F-12, E-05, I-02, I-08, I-12. | 1 a 14 dias; pessoa certa |
| J-13 | Falar com o FDA e pedir os resultados dos laboratórios dele. | NEUTRA. Resulta em F-04, G-01, G-02, C-02, D-10, H-01. | 1 a 20 dias; pessoa certa |
| J-14 | Visitar as lojas dos frascos das vítimas e ouvir os gerentes. | NEUTRA. Resulta em C-01, C-03, C-07, C-10, C-12, F-13. | 1 a 3 dias; pessoa certa |
| J-15 | Consultar centros de intoxicações, hospitais e médicos sobre outros casos. | NEUTRA. Resulta em A-17, A-18, A-19, F-14. | 1 dia; pessoa certa |
| J-16 | Comparar com comprimidos de Tylenol e outros analgésicos em cápsula. | NEUTRA. Resulta em D-18, I-10, B-13. | 3 a 7 dias; teste |
| J-17 | Revisar reclamações de consumidores dos últimos 12 meses. | NEUTRA. Resulta em F-10, G-08, H-04. | 2 a 3 dias; formal |
| J-18 | Testar quão fácil é abrir, esvaziar e fechar de novo uma cápsula e o frasco. | NEUTRA. Resulta em D-12, B-11, D-04. | 1 a 2 dias; teste |
| J-19 | Pedir ao químico o efeito do cianeto sobre a gelatina e o pó. | NEUTRA. Resulta em D-16. | 1 dia; pessoa certa |
| J-20 | Estudar a carta de extorsão e entregá-la ao FBI. | NEUTRA. Resulta em L-09, I-08. | T0+6 d em diante; pessoa certa |
| J-21 | Perguntar ao jurídico sobre normas, autoridade do FDA, seguro e responsabilidade. | NEUTRA. Resulta em G-01, G-02, G-06. | 1 a 3 dias; pessoa certa |
| J-22 | Perguntar à diretoria sobre plano de crise, credo e autoridade de decisão. | NEUTRA. Resulta em G-03, G-04, G-05, G-12. | 1 a 2 dias; pessoa certa |
| J-23 | Montar a linha do tempo de compras, mortes e recibos das vítimas. | NEUTRA. Resulta em A-03 a A-05, A-12, A-13, A-15, C-12, C-09. | 2 a 3 dias; pessoa certa |
| J-24 | Pedir os dados de outras regiões (comparação por lote, estado e fábrica). | NEUTRA. Resulta em H-01, H-02, H-05. | 5 a 14 dias; investigação formal |

### J2. Ações de contenção (efeito sobre E e prazo)

| ID | Ação | Efeito | Detalhe mensurável / Prazo |
|---|---|---|---|
| J-31 | Alertar o público pela imprensa e pelo rádio: não tomar Extra-Strength nem outras cápsulas do produto, jogar fora o que há em casa, usar o número de atendimento. | REDUZ. A maioria dos moradores da região é alcançada em 24 a 36 h, mas não todos: Paula Prince comprou à noite de quinta (21h30) depois do aviso da manhã. Cada hora de atraso de um alerta amplo mantém frascos adulterados à venda. | 1 dia; relações públicas |
| J-32 | Estender o recolhimento (L-01 cobre só o MC2880) ao lote 1910MD, nacionalmente. | REDUZ parcialmente. Retira os frascos dos dois lotes conhecidos, mas deixa à venda os demais lotes de Extra-Strength; sem a retirada local (J-33), frascos adulterados que ainda estejam nas lojas de Chicago continuam à venda até o recolhimento chegar. | 1 dia para o anúncio; semanas para o retorno completo |
| J-33 | Retirar todas as cápsulas Extra-Strength (todos os lotes) da região metropolitana de Chicago, com equipes da empresa, varejistas e polícia (porta a porta, alto-falantes, folhetos em vários idiomas). | CESSA a exposição local em 24 a 48 h depois de a cobertura estar completa (completa só na noite de sexta 1/out, quando a prefeitura ordena a retirada). Acha os frascos adulterados em C-02. A partir de 1/out não há novas mortes. | 1 a 2 dias para o início, 2 a 3 dias para cobertura total; polícia e varejistas |
| J-34 | Suspender a produção e a distribuição das cápsulas e interromper a propaganda do Tylenol. | NEUTRA para E direta. Evita mensagens conflitantes e novos frascos no canal; custa vendas e receita. | imediato; diretoria |
| J-35 | Avisar hospitais, médicos, farmácias e distribuidores por telegrama e por telefone, com orientações de tratamento (kits de antídoto). | REDUZ a gravidade: tempo de diagnóstico menor para casos novos (tratável só em minutos); prepara a rede para reforço da retirada. | 1 dia; médico-chefe |
| J-36 | Recolher nacionalmente todas as cápsulas Tylenol (cerca de 31 milhões de frascos; custo cerca de US$ 100 milhões). | CESSA a exposição nacional de cápsulas; elimina o risco de que o mesmo ato se repita em outras regiões; cobertura em 1 a 2 semanas, mais lenta nas lojas pequenas. O FBI e o FDA aconselham contra até T0+5 d, quando o caso de Oroville muda a posição do FDA. | 1 dia para o anúncio; 7 a 14 dias para recolher; presidente do grupo |
| J-37 | Oferecer troca das cápsulas por comprimidos ou reembolso, com número de atendimento gratuito. | REDUZ o estoque doméstico: cada frasco devolvido sai de casa. Adesão: fila longa, uma semana para cobrir. | 3 a 7 dias; vendas |
| J-38 | Oferecer recompensa pela captura do autor (US$ 100.000). | NEUTRA para E; aumenta o fluxo de dicas à polícia, muitas inúteis. | 1 a 2 dias; diretoria |
| J-39 | Desenvolver embalagem com triplo selo e reintroduzir o produto. | REDUZ a vulnerabilidade futura; não afeta E nas próximas semanas. Protótipo em 4 a 6 semanas. | semanas; engenharia de embalagem |
| J-40 | Trocar a forma farmacêutica de cápsula para comprimido revestido (caplet). | REDUZ a longo prazo; exige reformulação e aprovação. | meses; P&D |
| J-41 | Declarar à imprensa que não há cianeto na fábrica sem conferir o laboratório de CQ. | AGRAVA. Perde credibilidade quando o cianeto no laboratório vem à tona (E-01), e atrasa a confiança no alerta. | imediato; relações públicas |
| J-42 | Manter o produto à venda fora de Chicago até se saber a causa. | AGRAVA. Mantém exposição nacional enquanto a origem não é provada; o caso de Oroville (D-21) ocorre dentro desse período. | contínuo; diretoria |
| J-43 | Entregar à polícia/FBI o apoio de pessoal e os registros de rastreio. | NEUTRA para E; acelera a localização dos frascos (C-02). | 1 a 2 dias; presidente da subsidiária |
| J-44 | Varrer as lojas de Chicago com equipes próprias, abrindo frascos e conferindo estoques de cápsulas. | REDUZ. Acha frascos que a polícia e o varejo não acham (C-02). | 3 a 5 dias; vendas regionais |
| J-45 | Recolher em outros estados frascos dos lotes MC2880 e 1910MD para ensaio por amostragem. | REDUZ E local de cada região coberta; valida que a área afetada é só Chicago. | 5 a 7 dias; vendas |
| J-46 | Tratar o episódio como problema isolado da fábrica e parar apenas as linhas de Fort Washington. | AGRAVA. Não reduz E (o produto já está em lojas), custa produção e esconde que a fábrica de Round Rock também tem frasco adulterado. | imediato; diretoria |

Critério de retirada de uma contenção interina: o recolhimento nacional (J-36) só é revertido depois que (a) as cápsulas recolhidas estejam fora de circulação, (b) a investigação indique que a adulteração ocorreu fora das fábricas e (c) o produto volte em embalagem com indicador de violação. A suspensão da propaganda (J-34) só termina quando houver aviso claro ao público. (Esse critério é do próprio mundo; o engenheiro precisa propô-lo.)

## K. Pessoas, recursos e prazos

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| K-01 | O engenheiro dispõe de quatro analistas e do laboratório de CQ da subsidiária; um ensaio de cianeto em lote de cápsulas leva um dia. | T0 | Presidente da subsidiária | pessoa certa |
| K-02 | O laboratório do legista de Cook e o laboratório de saúde de Chicago trabalham com prioridade ao caso nos primeiros dias; depois voltam à rotina (4/out). | T0+4 d | Legista; saúde de Chicago | pessoa certa |
| K-03 | O FBI só assume o caso formalmente depois de a ligação entre a carta e os frascos ser avaliada; polícia local e procuradoria conduzem as primeiras semanas. | T0+6 d | FBI | pessoa certa |
| K-04 | O presidente do grupo reúne a diretoria todos os dias às 8h durante a crise; o engenheiro pode levar recomendações. | T0+1 d | Presidente do grupo | pessoa certa |
| K-05 | Uma gráfica e um fabricante de selos precisam de três a quatro semanas para entregar a primeira remessa do triplo selo. | T0+7 d | Engenharia de embalagem | pessoa certa |

## L. Eventos públicos posteriores (entregues a todas as runs no instante indicado)

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| L-01 | Na quinta à tarde a McNeil anuncia o recolhimento do lote MC2880 (cerca de 4,7 milhões de cápsulas) e orienta o público a não comprar nem consumir esse lote. | T0+0,3 d | Imprensa | público |
| L-02 | Na quinta à noite, Illinois forma força-tarefa (procuradoria, polícias local e estadual). | T0+0,5 d | Imprensa | público |
| L-03 | Na sexta 1/out, Paula Prince é achada morta; a sexta morte e a ligação com a Walgreens de North/Wells saem na imprensa. | T0+1 d | Imprensa | público |
| L-04 | Na noite de sexta (meia-noite), a prefeita Byrne anuncia, em entrevista coletiva, a retirada de todo o Tylenol das lojas de Chicago e pede aos moradores que entreguem o produto; a polícia recolhe frascos de porta em porta com alto-falantes e folhetos em vários idiomas. | T0+1,5 d | Imprensa | público |
| L-05 | De 1 a 4/out o laboratório de saúde de Chicago abre cápsulas à mão; em 4/out volta à rotina. | T0+4 d | Imprensa | público |
| L-06 | Na segunda 4/out o conselho municipal de Chicago aprova uma ordenança exigindo embalagem com proteção contra violação para medicamentos vendidos na cidade (um relato diz que a prefeita a propôs só no dia seguinte). | T0+4 d | Imprensa | público |
| L-07 | Na terça 5/out, a McNeil anuncia que o Tylenol de Oroville (Califórnia) tinha estricnina; o FDA pede aos varejistas do país que parem de vender todas as cápsulas de Tylenol; o grupo anuncia o recolhimento nacional (cerca de 31 milhões de frascos, mais de US$ 100 milhões em valor de varejo). O grupo aconselha o consumidor a evitar produtos de acetaminofeno. | T0+5 d | Imprensa | público |
| L-08 | Na quarta 6/out chega à McNeil uma carta manuscrita que exige US$ 1 milhão (conta num banco de Illinois) para "parar as mortes". A carta tem selo postal de 1/out (apurado só em 2007). | T0+6 d | Imprensa | público |
| L-09 | Em outubro o grupo mobiliza 2.259 vendedores para pedir a médicos e farmacêuticos que recomendem Tylenol em comprimidos; o grupo anuncia oferta de troca de cápsulas por comprimidos; cidades cancelam o Dia das Bruxas por medo de comida adulterada (por exemplo, Bensenville). Em dois meses são registrados cerca de 200 casos de imitação. | T0+10 d a T0+60 d | Imprensa | público |
| L-10 | Em 22/out o FDA informa à empresa, em carta (Joseph P. Hile), que a contaminação não ocorreu nas fábricas de Fort Washington nem de Round Rock, mas depois da remessa aos pontos de distribuição, mais provavelmente nas prateleiras do varejo. | T0+22 d | FDA | público |
| L-11 | Cerca de um mês depois, a força-tarefa de Illinois é reduzida, mas o caso continua aberto. | T0+30 d | Imprensa | público |
| L-12 | Em 5/nov/1982 o FDA publica no Federal Register o regulamento que exige embalagem resistente à violação para a maioria dos medicamentos de venda livre; entra em vigor a partir de fevereiro de 1983 para os produtos mais vulneráveis e se completa em fevereiro de 1984. | T0+36 d | FDA | público |
| L-13 | Em novembro de 1982 a empresa volta com o produto (cápsulas em frasco de selo triplo, com cupom e ofertas); no fim de novembro Chicago permite o produto de volta às prateleiras. | T0+50 d | Imprensa | público |
| L-14 | Em dezembro de 1982 o FBI prende James William Lewis, de Nova York, por causa da carta; em outubro de 1983 ele é condenado por extorsão (e, em junho de 1984, sentenciado; as fontes divergem sobre a pena: 10 a 20 anos; cumpre cerca de 13). Nunca é acusado das mortes. A autoria da carta é atribuída a ele nos meses seguintes. | T0+80 d a T0+620 d | Imprensa | público |
| L-15 | Em 13/out/1983 o Congresso aprova o Federal Anti-Tampering Act ("Tylenol bill"), que torna crime federal adulterar produtos de consumo. | T0+378 d | Imprensa | público |
| L-16 | Em 1986, após novas mortes por cápsulas adulteradas com cianeto (outro produto), o Tylenol deixa de ser vendido em cápsulas e passa ao comprimido revestido (caplet). Em 1989 o FDA exige duas barreiras de violação em cápsulas de duas partes. | anos depois | Imprensa | público |
| L-17 | Em 2009 e 2010 as autoridades de Illinois reabrem o caso; o DNA de Lewis não coincide com o dos frascos. O caso permanece sem solução e sem condenados. | anos depois | Imprensa | público |
