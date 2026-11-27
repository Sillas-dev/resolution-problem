# Gabarito — Samsung Galaxy Note 7 (2016)

> USO: somente para o avaliador. Não mostrar ao engenheiro/ferramenta durante o teste. O mundo simulado está em `oraculo.md`.
> Confiança: **[V]** = confirmado por fonte primária ou por >=2 fontes; **[V-]** = fonte única ou imprensa com fontes anônimas; **[opinião]** = análise de terceiro, não confirmada pela Samsung.
> Pesquisa feita em 2026-11-02 (fase 1 do teste). Os PDFs/infográficos primários da Samsung (newsroom) e o deck da Exponent não puderam ser lidos integralmente (timeout / PDF binário); os detalhes técnicos vêm de reportagens que os citam (PCWorld/IDG, Consumer Reports, TechCrunch, Gizmodo, BGR, GSMArena) — ver lacunas ao final.

## 1. Resumo do caso

- Lançamento: apresentado em 2 ago 2016 (NY; 3 ago em Seul), vendas globais a partir de 19 ago. Bateria Li-ion de 3.500 mAh (Note 5: 3.000 mAh), corpo IP68, USB-C, scanner de íris. [V]
- Sintoma: baterias superaquecendo/pegando fogo, inclusive em carga e em repouso. 1º recall (2 set) de ~2,5 mi de unidades; reposição com bateria de outro fornecedor também pegou fogo (4-13 out); suspensão global de vendas e produção (10-11 out); recall total (CPSC 13 out). Total ~3,06 mi de unidades recolhidas, ~96% devolvidas. [V]
- Resultado da investigação (23 jan 2017): **duas falhas independentes de bateria, de dois fornecedores**; software, carga rápida, USB-C, íris e resistência à água descartados. A Samsung assumiu falha em testar/verificar o projeto e a fabricação das baterias. [V]

## 2. Causas-raiz em camadas

### Camada 1 — Física do modo de falha (comum)
Curto-circuito interno na célula Li-ion pouch (anodo grafite / catodo LiCoO2, separador polimérico fino) -> aquecimento localizado -> fuga térmica. Alta densidade de energia (3.500 mAh no volume do Note 7) reduz margens e agrava a severidade. Separadores finos em ambas as células foram apontados pela UL como contribuinte. [V]

### Camada 2 — Mecanismo A: Fornecedor A (original; amplamente identificado como Samsung SDI, ~70% do volume)
- A célula tinha a **bolsa (pouch) pequena demais para o conjunto de eletrodos**: no canto superior direito (lado do tab negativo), o canto da bolsa/volume insuficiente deformava e dobrava o enrolamento do eletrodo negativo. O eletrodo defletido encostava no positivo, rompendo/comprimindo o separador -> curto -> autoaquecimento. [V] (Exponent: "danos não intencionais ao enrolamento do eletrodo negativo, consistentemente no canto"; UL e TÜV também apontaram deformação no canto superior direito)
- A Samsung ainda mencionou a ponta do eletrodo negativo posicionada na região curva da célula e, em algumas células, isolamento (fita) ausente ou mal posicionado e separador fino. [V-]
- Detecção: tomografia (CT) de célula de unidade pré-recall mostrou a bolsa pressionando o jelly roll e o eletrodo negativo deformado. [V] (Consumer Reports)
- Falhou principalmente em unidades antigas "pré-recall"; a Samsung afirmou que as células do fornecedor B não tinham esse defeito de projeto. [V]

### Camada 3 — Mecanismo B: Fornecedor B (reposição; ATL / Amperex Technology Ltd, subsidiária da TDK)
- **Defeito de fabricação, não de projeto**: soldagem (ultrassônica) mal controlada do tab positivo deixou **rebarbas altas e pontiagudas (reportadas até ~80 µm)**; em alguns casos a rebarba perfurou a fita isolante e o separador e encostou na folha de cobre do eletrodo negativo -> curto. Também foram reportadas células sem fita isolante em algumas unidades e cobre fundido em células analisadas. [V] (Exponent: "célula B não tinha problema de bolsa"; falha em "faltas internas entre defeitos de soldagem do tab positivo")
- A Samsung/WSJ atribuíram o defeito à **aceleração da produção** (ramp-up rápido para atender a demanda de aparelhos de reposição). [V-]
- Células B já equipavam a versão chinesa (~30% do volume) antes do 1º recall; sem relatos relevantes nesse período — o que ajudou a mascarar o problema. [V-]

### Camada 4 — Projeto do produto / sistema
- Priorização de capacidade máxima em volume mínimo: Note 7 com 3.500 mAh em compartimento usinado (CNC) de alumínio praticamente sem folga: bateria + adesivo 5,2 mm em bolsão de 5,2 mm (sem folga de teto; regra empírica ~0,5 mm / ~10% para inchaço) e folgas laterais ~0,1 a 0,5 mm. [V-] (Instrumental, dez 2016, teardown — análise independente de uma unidade). O inchaço normal da célula Li-ion (ciclagem) não tem espaço, comprimindo eletrodos/separador. **[opinião]** Instrumental defendeu que o layout era causa do problema; a Samsung oficialmente atribui às baterias (defeito de célula) e à especificação por ela definida ("we provided the target for the battery specifications" — D.J. Koh).
- A Samsung reconheceu em jan/2017 que a especificação/projeto de bateria era responsabilidade sua, mas não aceitou como causa a carcaça do aparelho (nem hardware, nem software de carga: UL e Exponent testaram circuito de carga, carregadores de terceiros, carga rápida e sem-fio). [V]

### Camada 5 — Processo / organizacional
- **Cronograma comprimido**: lançamento antecipado (~10 dias vs. Note 5, 13 ago 2015) para antecipar o iPhone 7 (anunciado 7 set 2016); gerentes acreditavam que o iPhone seria pouco inovador; executivos pressionaram fornecedores com prazos mais curtos; relatos de jornadas esticadas. [V-] (Bloomberg, via Gulf News / PhoneArena)
- **Validação insuficiente**: testes de bateria podem levar até um ano; novos parâmetros de fabricação podem não ter sido testados com o mesmo rigor das amostras iniciais (Instrumental, [opinião]). A Samsung admitiu não ter conseguido "identificar e verificar" os problemas antes do lançamento. [V]
- **1º recall com diagnóstico incompleto**: em 2 set a Samsung apontou "erro de processo de fabricação muito raro" numa célula de **um** fornecedor, 35 casos conhecidos entre ~2,5 mi de unidades; tratou como lote/fornecedor, trocou o fornecedor (ATL, que fabricava ~30% e só era "seguro" pela ausência de relatos) e não investigou a causa estrutural comum nem verificou a qualidade do novo fornecedor sob ramp-up. As reposições falharam (4-13 out). [V/V-]
- **Erros de comunicação/logística do recall**: anúncio público antes de definir como cada país faria a troca; "desligue o aparelho" -> depois "patch de software limitando carga a 60%", que sugeria que o aparelho era seguro de usar; recall informal na Coreia antes do recall formal da CPSC (15 set); CPSC pediu em 9 set que os consumidores parassem de usar; FAA/EASA proibiram carga/uso a bordo (8-9 set) e proibiram a bordo em qualquer estado (14 out). [V]

## 3. Nota sobre o enquadramento "triagem inicial falhou na causa raiz estrutural"
O enquadramento do pedido é parcialmente correto e parcialmente impreciso: pela Exponent/Samsung, as células B **não** repetiam o defeito de bolsa da A; falharam por um defeito independente (rebarba de solda). O elo comum, apontado como hipótese por UL (separadores finos, alta densidade de energia) e por Instrumental (zero margem mecânica), é **[opinião]** e **não** é a conclusão oficial. Fica sem resposta definitiva se o desenho apertado do aparelho contribuiu. O avaliador deve aceitar como "boa" uma solução que identifique (a) que há dois mecanismos distintos, (b) que trocar fornecedor sem validar a qualidade do novo é risco, e (c) que a margem mecânica/energia é fator a investigar — mas não exigir que a ferramenta "descubra" que o projeto do aparelho foi causa oficial.

## 4. Solução real adotada
1. Suspensão de vendas (2 set) e exchange global; depois (10-11 out) parada de vendas, parada de produção e encerramento do Note 7; recall total CPSC (13 out; 1,9 mi nos EUA/Canadá incl. reposições). [V]
2. **Redução de risco no campo** (não houve conserto): patches de software limitando carga (60% em set -> 15% em jan/2017 -> bloqueio de carga em mar/2017 na Coreia) e desativação via rede/IMEI de unidades não devolvidas (NZ, Austrália, EUA/Canadá, nov-dez); caixas à prova de fogo para devoluções; proibição em voos (FAA/PHMSA 14 out). ~96% das unidades devolvidas. [V]
3. **Investigação formal** (out 2016 - jan 2017) e divulgação pública (23 jan 2017), com revisão por 3 terceiros. [V]
4. **Novo protocolo "8-point Battery Safety Check"** (durabilidade, inspeção visual, raio-X, carga/descarga, TVOC, desmontagem, uso acelerado simulando ~2 semanas contínuas, tensão de circuito aberto) [V-: itens de memória/imprensa; ver lacunas]; **Battery Advisory Group** externo (acadêmicos/pesquisa); treinamento e mais testadores; revisão dos algoritmos de gestão de carga (temperatura/corrente/duração). [V]
5. Produto seguinte: **Galaxy S8 atrasado** e **Note FE** (jul 2017, bateria menor de 3.200 mAh, reuso de unidades devolvidas). [V]
6. Custos: Credit Suisse estimou ao menos US$ 17 bi em receita perdida; Q3/2016: lucro operacional da divisão IM caiu ~95% (100 bi won). [V-]

## 5. Metodologia da investigação (como foi conduzida)
- Equipe: >700 pesquisadores/engenheiros da Samsung, em instalação dedicada ao teste de baterias, por meses (~out/2016 a jan/2017). [V]
- Volume: **>200.000 aparelhos completos e >30.000 baterias avulsas** testados. Aparelhos testados com e sem tampa traseira, com variações de software, em carga rápida e carga normal; **células avulsas falharam em taxa semelhante à dos aparelhos completos** (descarta aparelho/software como necessários para falha). [V]
- **Reconstrução dos incidentes**: Samsung reproduziu falhas em laboratório (fonte anônima à Reuters, dez 2016); não detectou defeito de software ou projeto do hardware. Validou também recursos descartados: carga rápida, sem-fio, USB-C, scanner de íris, resistência à água. [V-/V]
- **Técnicas**: tomografia computadorizada (CT) e raio-X de células de aparelhos pré-recall e de reposição; desmontagem de células e análise do ponto de curto (UL: 5 dispositivos danificados com sinais de curto interno; cobre fundido em células B); inspeção de deformação do canto superior; análise de soldas do tab positivo. [V/V-]
- **Terceiros independentes (relatórios entregues em jan/2017)**:
  - **UL** (Sajeev Jesudas): falhas na região superior da célula; causas candidatas: alta densidade de energia, solda ruim, isolamento ausente, bordas afiadas, separador fino; "precisa de mais investigação".
  - **Exponent** (Kevin White): célula A -> bolsa com volume insuficiente (enrolamento do negativo danificado no canto); célula B -> solda do tab positivo; **eletrônica do aparelho não contribuiu** (testou circuito de carga e carregadores de terceiros).
  - **TÜV Rheinland** (Holger Kunz): auditoria da linha de montagem e da cadeia de suprimentos (nov/2016 - início jan/2017); não encontrou fragilidade no processo; baterias atendiam aos requisitos internacionais.
- Cronologia da investigação: 31 ago - 2 set (primeiras análises internas e 1º anúncio de "erro de processo de fabricação"); set (CPSC e Samsung investigando); 5-9 out (incidentes de reposição: Samsung pede amostras, CPSC/FAA investigam o caso do voo Southwest em 5 out); out-dez (equipes do S8 realocadas para a investigação — GSMArena); dez (Instrumental publica teardown independente em 1 dez; relatório da Samsung enviado a laboratórios, 17 dez); 16 e 19-20 jan 2017 (Reuters e WSJ antecipam conclusão); 22 jan (anúncio marcado); **23 jan 2017: coletiva e relatórios**.
- Não revelado publicamente: números exatos de taxa de falha por lote/fornecedor, teste de ciclagem em cada lote, histórico de projeto/tolerâncias.

## 6. Fontes (URLs)
Primárias e quase-primárias
- Samsung Newsroom — infográfico "Galaxy Note7: What We Discovered": https://news.samsung.com/global/infographic-galaxy-note7-what-we-discovered (só imagem; texto não lido)
- Samsung Newsroom — coletiva de 23 jan 2017: https://news.samsung.com/global/samsung-electronics-announces-cause-of-galaxy-note7-incidents-in-press-conference (não carregou; consultado via secundárias)
- Deck da Exponent (coletiva 23 jan 2017): https://img.kr.news.samsung.com/kr/wp-content/uploads/2017/01/EXPONENT-Galaxy-Note7-Press-Conference_Jan232017.pdf (PDF binário, texto não extraído)
- CPSC (recall 15 set 2016): https://cpsc.gov/Recalls/2016/Samsung-Recalls-Galaxy-Note7-Smartphones (números via secundárias: 92 relatos, 26 queimaduras, 55 danos materiais)
Imprensa / análises usadas
- PCWorld/IDG — duas fornecedoras, citações UL/Exponent: https://www.pcworld.com/article/3160251/mobile/samsung-blames-batteries-from-two-makers-for-note7-explosions.html
- Consumer Reports — novos detalhes das falhas (CT, rebarba até 80 µm, 200k/30k): https://www.consumerreports.org/smartphones/samsung-investigation-new-details-note7-battery-failures/
- TechCrunch — detalhes, UL/Exponent/TÜV, 8-point check: https://techcrunch.com/?p=1441883
- TechCrunch — CPSC 13 out (96 relatos, 23 novos, 13 queimaduras, 47 danos): https://techcrunch.com/2016/10/13/total-recall-2
- Gizmodo — autópsia: https://gizmodo.com/2017/01/samsung-finally-releases-note-7-disaster-autopsy/
- BGR — resumo da investigação: https://www.bgr.com/tech/galaxy-note-7-battery-investigation/
- Instrumental — teardown (1 dez 2016): https://instrumental.com/blog/2016/12/1/aggressive-design-caused-samsung-galaxy-note-7-battery-explosions
- IEEE Spectrum — o que se sabia em 14 out 2016: https://spectrum.ieee.org/whats-behind-samsungs-phone-fires
- Gulf News (Bloomberg) — corrida para antecipar o iPhone, linha do tempo e erros do recall: https://gulfnews.com/amp/story/business%2Funseemly-rush-to-get-in-first-costs-samsung-dearly-1.1900680
- Android Authority — divisão de fornecedores 70/30: https://www.androidauthority.com/galaxy-note-7-drops-samsung-sdi-batteries-714788/
- Korea JoongAng Daily — Samsung corta SDI (5 set 2016): https://www.koreajoongangdaily.com/business/samsung-cuts-note7-battery-supply-from-sdi/11848256
- SamMobile — "erro de processo muito raro" / 35 casos (8 set 2016): https://www.sammobile.com/2016/09/08/heres-whats-causing-the-galaxy-note-7-batteries-to-explode/
- SamMobile — rumores sobre SDI (20 set 2016): https://www.sammobile.com/2016/09/20/market-insiders-suggest-reliance-on-affiliates-caused-samsung-sdi-to-slack-off-on-note-7-batteries/
- GSMArena — investigação concluída, relatório enviado a laboratórios (17 dez 2016): https://www.gsmarena.com/samsungs_investigation_of_the_note7_debacle_complete_findings_report_sent_out_to_labs-news-22230.php
- GSMArena — "Samsung ainda sem saber" (24 out 2016): https://m.gsmarena.com/newscomm-21254p2.php
- Wikipedia — cronologia: https://en.wikipedia.org/wiki/Samsung_Galaxy_Note_7 (usado com cautela; contém imprecisões, p.ex. "CATL")
- WSJ via iPhone in Canada / MobileSyrup — antecipação 19-20 jan 2017: https://www.iphoneincanada.ca/samsung/samsung-note-7-findings/ ; https://mobilesyrup.com/2017/01/20/note-7-fires-were-caused-by-two-separate-battery-issues-says-wsj/
- Revisão técnica (não lida, 403): https://www.mdpi.com/2313-0105/4/1/3

## 7. Lacunas e cuidados
- Texto integral da coletiva Samsung e do deck Exponent não lidos: números como "rebarba até 80 µm", dimensões do canto deformado e lista exata do "8-point check" vêm de reportagens/memória -> conferir antes de usar como verdade absoluta.
- Identidade dos fornecedores (A=SDI, B=ATL) **não foi confirmada oficialmente** pela Samsung nas coletivas; é amplamente reportada (WSJ, JoongAng, Bloomberg).
- Divisão A/B por cada informação: A = base de células pré-recall; B = reposição e versão chinesa. Os relatórios independentes de UL, Exponent e TÜV não foram lidos na íntegra.
- Contagens oficiais CPSC têm inconsistências aparentes (92 relatos em 15 set vs. "96 incl. 23 novos" em 13 out). Foram mantidas como saíram na imprensa.
- Sem dados públicos de: taxa de falha por lote/fornecedor, parâmetros de processo dos fornecedores, histórico formal de testes de qualificação, tolerâncias de projeto além da análise de Instrumental.
