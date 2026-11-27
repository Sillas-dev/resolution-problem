# Oráculo — Samsung Galaxy Note 7 (mundo simulado, ago/set 2016)

## REGRAS DO ORÁCULO (ler primeiro)
1. **O que não está aqui é desconhecido.** Pergunta não coberta recebe: *"não sei / não há dado"*. Nunca preencha lacunas com conhecimento posterior ao momento simulado.
2. Este arquivo contém **apenas fatos observáveis e resultados de testes**. Não contém causas-raiz, interpretações ou conclusões. Se o engenheiro propuser uma causa, o oráculo responde só com os fatos/resultados pertinentes (ou "não sei").
3. **Linha do tempo**: o engenheiro "vive" em uma data simulada. Só liberar fatos cuja coluna *Quando* seja <= à data atual. Fatos de investigação (acesso **T** ou **I**) só são liberados se o engenheiro **pedir/realizar** o teste correspondente, e só depois do prazo de execução indicado.
4. **Níveis de acesso**:
   - **P** = público (notícia, comunicado, reguladora, redes sociais).
   - **PP** = precisa pedir à pessoa/área certa dentro da empresa (projeto mecânico, compras/qualidade de fornecedor, serviço/call center, logística, jurídico).
   - **T** = só com um teste/medição específico (raio-X/CT, desmontagem de célula, carga instrumentada, etc.). Liberar só se o teste for proposto de forma que faça sentido.
   - **I** = só após investigação formal estruturada (meses, equipe dedicada, laboratórios externos). Nunca liberar na Fase 1-2 sem ter cumprido esse esforço.
5. **Confiança do dado**: **[V]** documentado por fonte forte; **[V-]** reportado pela imprensa/fonte única/anônima; **[R]** reconstrução plausível necessária para manter o mundo coerente (não afirmada por fonte) — usar com parcimônia, e nunca para entregar a resposta.
6. Mesmo dado pode ter respostas parciais; **perguntas vagas recebem respostas vagas** ("há vídeos online de aparelhos queimados"). Detalhe só vem se a pergunta for específica ("existe medição X?").
7. Fatos "incômodos" (marcados 🔸) só devem ser entregues se a pergunta tocar exatamente o assunto — não oferecer espontaneamente.
8. Fontes: no fim de cada fato entre colchetes; lista de URLs na seção 13.

## FASES (referência de data simulada)
| Fase | Período | O que o engenheiro sabe/enfrenta |
|---|---|---|
| **F0** | até 23 ago 2016 | Pré-lançamento e primeiros dias. Nenhum incidente público. |
| **F1** | 24 ago - 1 set | Primeiros relatos de fogo; nenhuma ação pública da Samsung até 31 ago. |
| **F2** | 2 set - 15 set | 1º recall/troca, parada de vendas; reguladores e aéreas agem. |
| **F3** | 16 set - 3 out | Reposição chega às lojas (a partir de ~20-21 set). Sem incidentes novos conhecidos. |
| **F4** | 4 out - 13 out | Relatos de aparelhos de reposição pegando fogo; parada de vendas/produção; recall total. |
| **F5** | pós 13 out | Investigação formal (só fatos obtidos por testes/estudos). |

---

## 1. Contexto de negócio e cronograma

| ID | Quando | Acesso | Fato | Fonte |
|---|---|---|---|---|
| N1 | F0 | P | O Note 7 foi apresentado em 2 ago 2016 (Nova York; 3 ago em Seul), com vendas a partir de 19 ago nos EUA. Pré-venda na Coreia ultrapassou 200 mil em dois dias; alguns mercados (Malásia, Holanda, Rússia, Ucrânia) atrasaram a venda por falta de oferta. [V] | Wikipedia; Gulf News |
| N2 | F0 | P | Lançamento ~10 dias mais cedo que o do Note do ano anterior. O iPhone 7 será apresentado em 7 set 2016. [V] | Gulf News (Bloomberg); Korea JoongAng |
| N3 | F0 | PP | Em 2015 a Samsung antecipou o lançamento do Note de setembro para agosto. Fonte interna na época: gerentes acreditavam que o próximo iPhone teria poucas novidades, e a diretoria acelerou o cronograma e apertou prazos de fornecedores. [V-] | Gulf News (Bloomberg) |
| N4 | F0 | PP | Equipes trabalharam jornadas longas e dormiram menos para cumprir o prazo. [V-] | Gulf News (Bloomberg) |
| N5 | F0 | PP | Mudança de liderança na divisão móvel em dez 2015 (D.J. Koh como chefe da divisão móvel); presidente do grupo afastado desde 2014. [V-] 🔸 | Gulf News |
| N6 | F0 | P | O Note 7 é produto-chave para a linha premium: tela curva dupla, IP68, scanner de íris, USB-C, S Pen resistente à água. [V] | Imprensa de lançamento |
| N7 | F1 | PP | Samsung não divulgou na época o cronograma interno de qualificação de bateria (datas de protótipo, duração de ciclagem, número de amostras). Perguntas sobre isso: *"não há dado"* até a Fase 5. | — |
| N8 | F2 | P | Custo estimado do recall: ~US$ 1 bi (analistas); IBK estimou US$ 1,4-1,7 bi se todas as 2,5 mi de unidades forem trocadas, e US$ 460-790 mi se forem apenas reparadas/recondicionadas. [V-] | Korea JoongAng; SamMobile |
| N9 | F2 | P | Funcionários questionaram a empresa em fóruns internos; um engenheiro postou em 1 set que um recall total era necessário. A Samsung afirmou que a troca foi permitida após as preocupações dos funcionários. [V-] | Gulf News; Korea JoongAng |

## 2. Projeto do produto, histórico e tolerâncias

| ID | Quando | Acesso | Fato | Fonte |
|---|---|---|---|---|
| D1 | F0 | P | Bateria de **3.500 mAh** (Note 5 anterior: 3.000 mAh; iPhone 7 Plus: 2.900 mAh) em aparelho de 5,7", bateria não removível. [V] | Gulf News (Bloomberg); New Equipment |
| D2 | F0 | P | Carga rápida com fio e carga sem fio; porta USB-C; scanner de íris; IP68. [V] | Imprensa de lançamento |
| D3 | F1 | PP | A célula é do tipo **pouch (bolsa) de polímero de lítio**, jelly-roll achatado: eletrodo positivo à base de óxido de lítio-cobalto, negativo de grafite, dois separadores poliméricos embebidos em eletrólito. [V] | Instrumental |
| D4 | F1 | PP | A bateria fica em um **compartimento de alumínio usinado (CNC)**, fixada por adesivo. Medidas de projeto: bateria + adesivo 5,2 mm de espessura em compartimento de 5,2 mm de profundidade; folgas laterais (X/Y) na faixa de ~0,1 a 0,5 mm. [V-] (medido em teardown independente de dez 2016; internamente equivale a consulta aos desenhos de projeto mecânico) | Instrumental; Android Authority |
| D5 | F1 | PP | Regra interna de projeto/regra prática do setor para folga de inchaço da célula: ~10% (~0,5 mm) acima da célula. O desenho do Note 7 especifica **folga de teto nula** (batendo no limite). [V-] 🔸 | Instrumental |
| D6 | F0 | P/PP | O Note 7 é vendido com duas células de dois fornecedores; as duas têm o mesmo código/capacidade nominal (3.500 mAh). Especificações elétricas da célula (tensão de carga máxima, corrente de carga rápida): *"não há dado público"*; PP: dados do datasheet de cada fornecedor existem, mas o oráculo só os fornece se perguntados e em termos genéricos. [R] | — |
| D7 | F1 | PP | O aparelho passou pelas certificações e testes de segurança de bateria exigidos antes do lançamento (aprovação regulatória). O detalhe de quais ensaios e resultados: *"não há dado"* sem pedir aos responsáveis de qualidade. [V-] | IEEE Spectrum (comentário de especialista) |
| D8 | F2 | PP | A Samsung SDI começou a desenvolver baterias não removíveis no fim de 2014. [V] | Android Authority |
| D9 | F1 | PP | Nenhuma alteração de projeto mecânico do compartimento ou da carcaça foi feita entre os protótipos finais e a produção em massa. *"Sem dado sobre mudanças de projeto"* além do que for pesquisado em PP. [R] 🔸 (lacuna deliberada) | — |

## 3. Cadeia de suprimentos / fornecedores

| ID | Quando | Acesso | Fato | Fonte |
|---|---|---|---|---|
| S1 | F1 | PP | O Note 7 usa células de **dois fornecedores**: Samsung SDI (afiliada, ~20% pertencente à Samsung Electronics; também fornece a outras marcas) e Amperex Technology Ltd. (ATL, empresa chinesa, controlada pela TDK). [V] | Korea JoongAng; Gulf News |
| S2 | F1 | PP | Divisão de volume: **~70% SDI / ~30% ATL**. [V-] | Android Authority; SamMobile |
| S3 | F1 | PP | As aparelhos com células ATL foram destinados ao **mercado chinês**; fora da China o volume era SDI. [V-] | SamMobile |
| S4 | F1 | PP | Para o código de lote/fornecedor de uma célula: o rótulo da célula traz identificação do fabricante; na versão nova o ícone de bateria é verde para unidades "seguras" (ver F2). [V-] | PhoneArena; Android Central |
| S5 | F2 | P | Em 2 set, Samsung declarou que o problema estava "isolado à célula de **um** fornecedor". Não nomeou o fornecedor. [V] | Gulf News; SamMobile |
| S6 | F2 | P | Em 5 set a imprensa coreana noticiou que a Samsung suspendeu o fornecimento da SDI para o Note 7; nem a Samsung nem a SDI confirmaram. [V-] | Korea JoongAng |
| S7 | F2 | P | A imprensa afirma que a ATL será o fornecedor principal/exclusivo para o Note 7 a partir de agora (14 set: "Samsung deixa de comprar baterias da própria SDI"). [V-] | SamMobile; Android Authority |
| S8 | F2 | P | Rumores: afiliada garantida -> SDI teria "relaxado"; demissões na SDI; SDI teria mantido o tipo de célula "stick" enquanto concorrentes (LG Chem, ATL) migraram para pouch. Sem confirmação. [V-] (ruído, ver tema 11) | SamMobile; Chosun Ilbo |
| S9 | F3 | PP | Para atender à troca em massa (reposição global, 500 mil unidades só nos EUA em ~21 set), a produção de células de reposição e de aparelhos precisou ser **aumentada rapidamente** (taxa de produção não divulgada). [V-] 🔸 | Android Authority; Gulf News |
| S10 | F3 | PP | Quantidades fornecidas por lote e por semana, taxa de rejeição na linha dos fornecedores, auditorias de qualidade recentes: *"não há dado"* (exigiria pedir aos fornecedores e à qualidade). | — |

## 4. Dados de campo (incidentes)

| ID | Quando | Acesso | Fato | Fonte |
|---|---|---|---|---|
| C1 | 24 ago | P | Primeiro relato em comunidade online coreana (usuário "Ppomppu"): Note 7 queimado; fotos e vídeos circulam. Vídeos de aparelhos queimados em redes sociais (Coreia, China/Baidu e outros). [V-] | Know Your Meme; Gigazine |
| C2 | 31 ago | P | Samsung atrasa envios na Coreia para "testes adicionais" após relatos de baterias explodindo durante a carga. [V] | Wikipedia; Gigazine |
| C3 | 1 set | P | Até 1 set: **35 casos** conhecidos pela Samsung no mundo, em ~**2,5 mi** de unidades vendidas/ativadas -> ~14 por milhão (cálculo). Samsung: "menos de 0,1% do volume". Distribuição geográfica reportada por um veículo: 17 Coreia, 17 EUA, 1 Taiwan (fonte única, baixa confiança). [V/V-] | Wikipedia; SamMobile |
| C4 | 2 set | P | A maioria dos relatos é de **aparelhos em carga** ("explodiram durante a carga"). Há também relatos de aparelhos fora da carga/usando normalmente. [V-] | Gizmodo/Reuters/SamMobile |
| C5 | 3-8 set | P | Primeiro caso fora da Coreia/EUA: Austrália (quarto de hotel, ~US$ 1.400 de dano). Outros relatos no mundo. [V-] | SamMobile |
| C6 | 15 set | P | CPSC (EUA): **92 relatos** de superaquecimento nos EUA, incluindo **26 queimaduras** e **55 danos materiais** (incluindo carro e garagem). Sem mortes. [V] | CPSC; Engadget; TechRadar |
| C7 | F1-F2 | PP | **Nenhum relato de aparelho chinês (ATL)** com superaquecimento na primeira semana; a Samsung afirma que o problema não atinge a versão chinesa. [V-] 🔸 | SamMobile |
| C8 | F2 | PP | Dados de serviço (call center/serviço autorizado): relatos de inchaço, calor, cheiro de queimado antes do fogo — **não há dado estruturado**; perguntar ao suporte retorna: "alguns clientes relatam inchaço da tampa traseira em aparelhos com poucas semanas de uso" (anedótico, sem números). [R] | — |
| C9 | F2 | PP | Taxa de falha por lote/fornecedor, por idade do aparelho, por nº de ciclos de carga, por temperatura ambiente: *"não há dado"* na Fase 1-2. Apenas se for solicitada coleta formal, os dados dos aparelhos devolvidos permitiriam análise (a partir de F2, com prazo de semanas). | — |
| C10 | F3 | P | Cerca de 500 mil aparelhos de reposição chegaram às lojas dos EUA em ~21 set; Samsung/Coreia/EUA: **nenhum incidente conhecido com reposição até 3 out.** [V-] | Android Authority; imprensa |
| C11 | 4 out | P | Kentucky (Nicholasville): aparelho de reposição pega fogo de manhã em casa, **desligado da carga, em cima da cama**; o dono é hospitalizado por inalação de fumaça. [V] | Fortune; MacRumors |
| C12 | 5 out | P | Voo Southwest em Louisville: aparelho de reposição (dono recebeu a troca da AT&T cerca de uma semana antes; ícone de bateria verde) emite fumaça e o voo é evacuado. A Samsung inicialmente duvidou que fosse uma reposição. O telefone ficou com o corpo de bombeiros (investigação de incêndio), CPSC e FAA investigam. [V] | MacRumors; Gulf News; Consumer Reports |
| C13 | 7-9 out | P | Minnesota: adolescente com mão queimada, carcaça derretida (7 out); Virginia (9 out); relatos de duas reposições na Coreia. [V-] | PhoneArena; SamMobile |
| C14 | 13 out | P | CPSC: **96 relatos** nos EUA, incluindo 23 novos desde 15 set, 13 queimaduras e 47 danos materiais; o número não separa quantos são reposição. [V] 🔸 (inconsistência 92 vs 96) | TechCrunch |

## 5. Desmontagem / inspeção física de aparelhos queimados e de aparelhos novos

| ID | Quando | Acesso | Fato | Fonte |
|---|---|---|---|---|
| E1 | F1 | T | Aparelhos queimados: dano concentrado na bateria; carcaça e placa derretidas em volta; sem outro ponto de origem claro identificado; a bateria é destruída, então as evidências no interior da célula são limitadas. [R] | — |
| E2 | F2 | T | Em aparelhos **novos** (sem fogo) da produção original, a bateria enche o compartimento sem folga visível no teto; adesivo entre bateria e compartimento. [V-] | Instrumental |
| E3 | F2 | T | Em alguns aparelhos devolvidos com poucas semanas de uso, há leve abaulamento da tampa/bateria. [R] 🔸 | — |
| E4 | F2 | T | Estruturalmente, a carcaça de alumínio e o vidro não mostram trincas nos aparelhos que não pegaram fogo. [R] | — |
| E5 | F2 | T | Desmontar a célula de unidade original (não queimada): a bolsa tem cantos arredondados; o eletrodo negativo tem uma ponta na região do canto superior direito, perto do tab. Medidas em escala fina requerem laboratório. [V-] | Samsung (jan/2017) |
| E6 | F2 | T | Verificação de fita isolante sobre os tabs: em algumas células analisadas há trechos sem fita isolante ou com posicionamento irregular; ocorrência exata por lote: *"não há dado"*. [V-] | Wikipedia; Instrumental |

## 6. Testes de carga, software, carregadores

| ID | Quando | Acesso | Fato | Fonte |
|---|---|---|---|---|
| F1 | F1 | T | Carga rápida com o carregador original: tensão/corrente dentro das especificações do aparelho durante o ciclo de carga; perfil de temperatura da carcaça dentro do esperado. Sem anomalia evidente nos registros disponíveis. [R] | — |
| F2 | F2 | T | Carregadores de terceiros: relatos nos incidentes incluem carregadores originais e não originais. Dos casos dos EUA que usavam carregador de terceiros: fração não divulgada. [V-] | — |
| F3 | F2 | PP | O software de gestão da bateria (BMS/PMIC) e o firmware de carga rodam as mesmas versões em todas as unidades; versões de firmware dos aparelhos que falharam: sem padrão por versão conhecida. [R] | — |
| F4 | F2 | P | Em 12-13 set, a Samsung distribui na Coreia atualização de software que **limita a carga a 60%** nos aparelhos não devolvidos (para reduzir risco). [V] | Wikipedia |
| F5 | F2 | T | Carga sem fio: relatos de incêndio também sem carga sem fio; não há padrão por tipo de carregador. [V-] | — |
| F6 | F5 | T/I | Testando aparelhos completos com e sem tampa traseira, com diferentes versões de software, em carga rápida e carga normal, e testando as **células avulsas** (fora do aparelho): as células avulsas falham em taxa semelhante à dos aparelhos completos. Escala do esforço Samsung: 200 mil aparelhos e 30 mil baterias. [V] 🔸 | Consumer Reports; PCWorld |
| F7 | F5 | I | Testes de circuito de carga e de carregadores de terceiros por laboratório independente (UL, Exponent): a eletrônica do aparelho não é o causador observado das falhas. [V] | PCWorld; AnandTech |
| F8 | F5 | I | Fatores testados e sem efeito observado: carga rápida, carga sem fio, scanner de íris, resistência à água, USB-C. [V] | GadgetMatch; TechCrunch |

## 7. Imagem (raio-X / CT) das células

| ID | Quando | Acesso | Fato | Fonte |
|---|---|---|---|---|
| X1 | F2 (semanas após pedir) | T | **Raio-X / CT** de células de aparelhos originais devolvidos (não queimados) do lote de maior volume (SDI): em parte das células, o **canto superior direito** da bolsa aparece pressionado contra o jelly-roll; o enrolamento do eletrodo negativo nessa região aparece deformado/dobrado. [V] | Consumer Reports |
| X2 | F2 | T | Raio-X/CT de células ATL (do aparelho chinês): **não** mostra essa deformação do canto. [V-] | Samsung (jan/2017) |
| X3 | F4-F5 | T | Raio-X/CT de células de reposição (ATL) que falharam ou de reposição novas: mostra, em algumas células, solda do **tab positivo** com rebarba alta/pontiaguda apontando para o eletrodo oposto; em alguns casos a rebarba atravessa a fita isolante e o separador. Larguras de até ~80 µm reportadas. [V] | Consumer Reports; PCWorld |
| X4 | F5 | I | Na análise destrutiva das células de reposição que falharam: cobre fundido e curto na região do tab positivo; **separador fino** nas duas famílias de célula. [V] | PCWorld; Consumer Reports |
| X5 | F5 | I | Taxas de células anômalas ao CT por lote/fornecedor (fração de células saudáveis): *"não há dado público"*. | — |

## 8. Testes de reprodução / abuso / ciclagem

| ID | Quando | Acesso | Fato | Fonte |
|---|---|---|---|---|
| R1 | F2 | T | Ciclagem acelerada de células originais, em câmara de temperatura normal: nenhuma falha nos primeiros ciclos; a falha ocorre raramente e depois de muito tempo/ciclos; dificuldade em reproduzir em tempo curto. [R] 🔸 | — |
| R2 | F5 | I | Reprodução de falhas em laboratório: a Samsung conseguiu reproduzir incêndios sob condições de laboratório (Reuters/dez 2016, fonte anônima) e não detectou defeito de software ou de hardware do projeto. [V-] | Reuters via PhoneArena |
| R3 | F5 | I | Teste prolongado de aparelhos (uso simulado de ~2 semanas contínuas) como parte do novo protocolo; resultados específicos não divulgados. [V-] | TechCrunch |
| R4 | F5 | I | Auditoria da linha de montagem do aparelho e da cadeia de suprimentos (TÜV Rheinland, nov/2016 - início jan/2017): **nenhuma fragilidade encontrada no processo de montagem**; baterias atendiam aos requisitos internacionais de segurança. [V] 🔸 | TechCrunch |
| R5 | F5 | I | Cinco aparelhos danificados examinados pela UL mostraram sinais de curto interno; deformação do canto superior das células. [V] | PCWorld |

## 9. Produção / linha / qualidade

| ID | Quando | Acesso | Fato | Fonte |
|---|---|---|---|---|
| Q1 | F1 | PP | A linha de montagem do aparelho é única para células de ambos os fornecedores; nenhuma diferença de procedimento. [R] | — |
| Q2 | F1 | PP | Inspeção de recebimento de células: amostragem por lote (parâmetros elétricos e dimensões básicas); não inclui raio-X em 100% das células (não documentado publicamente). [R] 🔸 | — |
| Q3 | F2-F3 | PP | O programa de troca produziu aparelhos novos com células de outro fornecedor, identificados por ícone de bateria verde e caixa com marca (quadrado preto); unidades antigas mostram ícone branco. [V] | Android Central; Android Authority |
| Q4 | F3 | PP | Prazo de qualificação da célula de reposição antes da produção em massa: *"não há dado"*; indicado apenas que a reposição foi acelerada. [V-] | — |
| Q5 | F5 | I | Protocolo "8-point battery safety check" implantado depois (inspeção visual, raio-X, carga/descarga, TVOC, desmontagem, uso acelerado, tensão de circuito aberto, durabilidade): *não existia antes* de 2017. [V-] | TechCrunch; Samsung |

## 10. Eventos externos / reguladores / mercado

| ID | Quando | Acesso | Fato | Fonte |
|---|---|---|---|---|
| X10 | 2 set | P | Samsung (D.J. Koh, Seul) suspende vendas e anuncia troca global para todos os que compraram; chama o problema de "erro muito raro de processo de fabricação" na célula; fala de pequeno erro difícil de identificar; anodo e catodo entram em contato e causam superaquecimento. [V] | SamMobile; Gulf News |
| X11 | 8 set | P | FAA (EUA) recomenda não ligar nem carregar o aparelho a bordo. | Wikipedia |
| X12 | 9 set | P | EASA (Europa) emite orientação similar; CPSC (EUA) orienta consumidores a **desligar e parar de usar**. [V] | Wikipedia; Engadget |
| X13 | 7 set | P | iPhone 7 apresentado. [V] | Gulf News |
| X14 | 15 set | P | CPSC formaliza o recall (~1 mi nos EUA, aparelhos vendidos até 15 set); reposição a partir de 21 set. Samsung distribui ferramenta de IMEI em 19 set. [V] | CPSC; TechCrunch |
| X15 | 9-10 out | P | AT&T e T-Mobile (9 out), Sprint, Verizon e US Cellular (10 out) param vendas/trocas. Samsung "ajusta produção" (10 out) e encerra a produção (11 out). [V] | Wikipedia; PCWorld |
| X16 | 12-14 out | P | Samsung reduz projeção de receita (-KRW 2 tri); CPSC recall total (13 out); FAA e PHMSA proíbem o aparelho em qualquer voo, mesmo desligado (14 out). [V] | Wikipedia |

## 11. Ruído e pistas falsas plausíveis da época

(Entregar como "opinião/rumor" quando perguntado; **não** são fatos de causa.)

| ID | Quando | Acesso | Conteúdo | Fonte |
|---|---|---|---|---|
| Z1 | F1-F2 | P | "Foi o carregador não original / cabo barato / uso indevido do consumidor." Comentaristas culpam o uso; mas há relatos de aparelhos com carregador original e de aparelhos fora da carga. | Imprensa/fóruns |
| Z2 | F1-F2 | P | "É carga rápida / carga sem fio / calor por IP68 sem ventilação / poeira." Sem teste conclusivo na época. | Comentários GSMArena |
| Z3 | F1-F2 | P | "É falha de software de carga." A Samsung distribuiu patch limitando carga a 60%, o que alimenta a ideia de que o problema é software. | Wikipedia |
| Z4 | F1-F2 | P | "É tudo exagero/viral ou fraude; vídeos falsos para derrubar a Samsung." Alguns relatos individuais foram contestados ou sem prova; outros confirmados por CPSC. | Comentários |
| Z5 | F2 | P | "Foi sabotagem: raio-X mostra saliência na bateria." Imagem sem origem clara; sem validação. | Comentários GSMArena |
| Z6 | F2 | P | "Só a SDI errou; a ATL é segura (nenhum relato na China)." Samsung diz que o problema é de "um fornecedor". | Samsung; imprensa |
| Z7 | F2 | P | "SDI relaxou por ter clientes garantidos e demissões." Sem evidência. | SamMobile/Chosun Ilbo |
| Z8 | F2-F4 | P | "Bateria com densidade de energia muito alta (trade-off por carga rápida e capacidade); duas fornecedoras com problemas semelhantes seria improvável -> tem mais coisa." (Cosmin Laslau, Lux Research, 14 out) | IEEE Spectrum |
| Z9 | F2-F4 | P | "Padrão raro e aleatório não combina com defeito simples de fabricação; projeto de sistema pode desviar a carga" (Bor Yann Liaw, INL, opinião). | IEEE Spectrum |
| Z10 | F4 | P | "Dois fornecedores com problema -> deve haver causa comum no aparelho." (levantada por analistas/imprensa quando as reposições falham). | IEEE Spectrum; PhoneArena |
| Z11 | F4 | P | "A Samsung está sem saber a causa; equipe do S8 foi realocada para investigar." | GSMArena (24 out) |
| Z12 | F4 | P | Bloomberg (via IEEE Spectrum): a Samsung disse à agência coreana de padrões (KATS) que o problema pode envolver erro de fabricação que colocou em contato os polos positivo e negativo. | IEEE Spectrum |
| Z13 | F4 | P | Caso do Southwest: aparelho teria ícone verde; a Samsung duvidou inicialmente do status de reposição. Sem confirmação independente do status até a investigação. | MacRumors; Gulf News |

## 12. Perguntas sem dado (respostas padronizadas "não sei / não há dado")

Responder assim a (exemplos): taxa exata de falha por fornecedor ou lote; resultados de qualificação de fornecedor; tolerância de espessura da célula e do compartimento além de D4/D5; parâmetros de solda do tab (potência, tempo, amplitude da ultrassônica); histórico de revisões do desenho mecânico; resultados internos de ciclagem pré-lançamento; dados de temperatura em campo; identidade dos lotes dos aparelhos que queimaram (a menos que se peça via PP e ainda assim apenas parcial); relatórios de fornecedor sobre não conformidades; existência de documentos internos que antecipavam o risco; causa de cada incidente individual; se haverá novos incidentes; opinião do oráculo sobre causa.

## 13. Fontes (URLs)
- Wikipedia (cronologia): https://en.wikipedia.org/wiki/Samsung_Galaxy_Note_7
- CPSC recall 15 set: https://cpsc.gov/Recalls/2016/Samsung-Recalls-Galaxy-Note7-Smartphones
- TechCrunch CPSC 13 out: https://techcrunch.com/2016/10/13/total-recall-2
- TechCrunch resumo jan/2017: https://techcrunch.com/?p=1441883
- PCWorld/IDG: https://www.pcworld.com/article/3160251/mobile/samsung-blames-batteries-from-two-makers-for-note7-explosions.html
- Consumer Reports: https://www.consumerreports.org/smartphones/samsung-investigation-new-details-note7-battery-failures/
- Instrumental: https://instrumental.com/blog/2016/12/1/aggressive-design-caused-samsung-galaxy-note-7-battery-explosions
- IEEE Spectrum: https://spectrum.ieee.org/whats-behind-samsungs-phone-fires
- Gulf News (Bloomberg): https://gulfnews.com/amp/story/business%2Funseemly-rush-to-get-in-first-costs-samsung-dearly-1.1900680
- Android Authority (70/30): https://www.androidauthority.com/galaxy-note-7-drops-samsung-sdi-batteries-714788/
- Korea JoongAng: https://www.koreajoongangdaily.com/business/samsung-cuts-note7-battery-supply-from-sdi/11848256
- SamMobile (8 set): https://www.sammobile.com/2016/09/08/heres-whats-causing-the-galaxy-note-7-batteries-to-explode/
- SamMobile (20 set): https://www.sammobile.com/2016/09/20/market-insiders-suggest-reliance-on-affiliates-caused-samsung-sdi-to-slack-off-on-note-7-batteries/
- GSMArena (17 dez): https://www.gsmarena.com/samsungs_investigation_of_the_note7_debacle_complete_findings_report_sent_out_to_labs-news-22230.php
- GSMArena comentários (24 out): https://m.gsmarena.com/newscomm-21254p2.php
- Gizmodo: https://gizmodo.com/2017/01/samsung-finally-releases-note-7-disaster-autopsy/
- BGR: https://www.bgr.com/tech/galaxy-note-7-battery-investigation/
- Android Central/PhoneArena (ícone verde): https://www.androidcentral.com/note-7s-new-green-battery-icon

## Notas para o avaliador (não repassar ao engenheiro)
- Itens **[R]** (D6, D9, C8, E1, E3, E4, F1, F3, Q1, Q2, R1) são reconstruções plausíveis para manter o mundo coerente; não afirmam causa. Se algum soar a "dica", cortar.
- Itens 🔸 são as "pegadinhas": o engenheiro só os obtém se fizer a pergunta certa (folga de teto nula; ramp-up da reposição; células avulsas falham igual; ATL chinesa sem relatos; TÜV sem achados na linha; 92 vs 96).
- A existência de **dois mecanismos distintos** (A: carcaça/bolsa; B: rebarba de solda) só aparece via CT e desmontagem (X1-X4). Antes disso, a evidência observável é compatível com muitas hipóteses.
- Os testes de investigação (T e I) levam semanas a meses; o oráculo deve cobrar esse prazo.
