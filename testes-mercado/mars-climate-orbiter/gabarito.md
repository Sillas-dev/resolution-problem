# Gabarito — Mars Climate Orbiter (NASA/JPL, 1999)

> Uso: SÓ para o avaliador. Não mostrar ao agente que simula o engenheiro. O `oraculo.md` é o mundo simulado; este arquivo é a "verdade real" e a régua de correção.
> Proveniência: tudo marcado `[MIB-I p.N]` vem do relatório Phase I do Mishap Investigation Board (10/nov/1999), lido por extração de texto do PDF oficial. `[Spectrum]` = reportagem de James Oberg (IEEE Spectrum, dez/1999; baseada em fontes não oficiais, trate como menos confiável). `[Phase II]` = relatório do MIB de 13/mar/2000. Itens sem marca são inferência do pesquisador, sinalizados como tal.

## 0. Correções às premissas do pedido

- **A TCM-4 foi executada** (calculada em 8/set, executada em 15/set/1999) [MIB-I p.13]. A manobra que **não** foi feita foi a **TCM-5** (contingência/emergência antes da MOI) [MIB-I p.19].
- Altitude de periapsis **planejada** na TCM-4: **226 km** (1º periapse) e 210 km (2º) [MIB-I p.13]. Os "150-170 km" são a **estimativa de OD** na semana após a TCM-4 (e não o plano); "150 km" aparece como "planejado" só nos comunicados à imprensa de 23/set. Altitude **reconstruída após o fato**: **57 km** [MIB-I p.14]; comunicado de 23/set dizia ~60 km. Limite de sobrevivência: 80 km [MIB-I p.13] ou 85 km (JPL, imprensa).
- Os navegadores **não eram bloqueados por um "limiar"** formal: o MIB diz que as discrepâncias foram tratadas por e-mail e conversas informais e **não** pelo processo formal ISA (Incident, Surprise, Anomaly) [MIB-I p.22; Spectrum cita Stephenson].
- "TCM-4 cancelada" não procede (ver acima). A narrativa de "dados de Doppler discrepantes" é real, mas foi **qualitativa**: o relatório não publica valores de resíduo Doppler.

## 1. Fatos centrais e linha do tempo (verdade)

| Data (UTC quando informada) | Evento | Fonte |
|---|---|---|
| 11/dez/1998 | Lançamento Delta II. Missão: MCO + MPL (lançada 3/jan/1999). JPL gerencia; Lockheed Martin Astronautics (LMA, Denver) constrói e faz operações de nave; JPL faz navegação | MIB-I p.9-10 |
| 21/dez/1998 | TCM-1, grande (corrige erro do lançador e remove viés propositado para evitar atingir Marte com o último estágio) | Spectrum |
| Dez/1998 a abr/1999 | Arquivos AMD de solo **não usados** na OD por erros de formato e de quaternion de atitude; nav usa e-mails do contratante avisando de cada AMD e modela por conta própria. Phase II: nav ficou quase 6 meses sem receber telemetria do sistema de solo | MIB-I p.17-18; Phase II p.16 |
| 4/mar/1999 | TCM-2 suave (~0,86 m/s) | Spectrum |
| Abr/1999 | Arquivos AMD passam a ser usados. Em ~1 semana vê-se que os dados indicam **subestimação** das perturbações dos AMD | MIB-I p.18 |
| Primavera-verão/1999 | Preocupação "ao nível de trabalho" com discrepâncias entre soluções de navegação; resíduos entre Doppler esperado e observado dos AMD "notados mas só informalmente reportados" | MIB-I p.13 |
| ~Jul/1999 | Modelo de "small forces" ativado; testes abreviados. Navegadores desconfiam "em dias"; houve "grande reunião em Denver" sem resolução; um navegador escreveu memo de desconforto antes da TCM-3 | Spectrum (cita Stephenson) |
| 23/jul/1999 | TCM-3 (~3,3 m/s; algumas fontes dizem 25/jul). Grande se comparada à MGS (TCM-3 cancelada, TCM-4 de 0,29 m/s) | Spectrum; Solarviews |
| 8/set/1999 | TCM-4 calculada (alvo 226 km) | MIB-I p.13 |
| 15/set/1999 | TCM-4 executada (~2 m/s) | MIB-I p.13; Spectrum |
| ~16-22/set | OD indica 1º periapse caindo para 150-170 km; Doppler-only sistematicamente mais perto do planeta; **discrepâncias não resolvidas**. 1ª estimativa pós-TCM-4 teria sido 193 km | MIB-I p.13; Spectrum/AvWeek |
| 19/set (reportado) | Gestão teria decidido dispensar a TCM-5 por crer em segurança até 85 km, sem análise de engenharia | Spectrum/AvWeek (menos confiável) |
| Pouco antes do início do procedimento de MOI | Pedido **verbal** de TCM-5; não executado: sem análise/testes/procedimentos, sem tempo na timeline de bordo, criticidade não entendida | MIB-I p.19 |
| 22-23/set (~1 h antes da MOI) | Com dados das últimas 24 h (efeito gravitacional de Marte), periapse recalculado em ~110 km | MIB-I p.13 |
| 23/set 09:00:46 | Início da queima do motor principal (16 min 23 s planejados) | MIB-I p.13; Wikipedia |
| 23/set 09:04:52 | Perda de sinal por ocultação, **49 s antes do previsto**; telemetria nominal até então; sem reaquisição aos ~21 min | MIB-I p.13 |
| 23/set 15:00 UT | Coletiva no JPL: reanálise das últimas 6-8 h de dados sugere ~60 km; time formado; Richard Cook (gerente do MSOP) fala à imprensa | NSSDC/JPL 23/set |
| 24/set | Declaração do diretor do JPL Edward Stone sobre "inabilidade de reconhecer e corrigir este erro simples" | Spectrum |
| até 25/set | Tentativas exaustivas de reaquisição | MIB-I p.13 |
| 27/set | Equipe de navegação conversa com engenheiros da espaçonave sobre discrepâncias de modelagem de ΔV | MIB-I p.14 |
| **29/set** | **Descoberto** que os ΔV de "small forces" estavam baixos por fator 4,45: impulse bit no arquivo AMD entregue em lbf·s em vez de N·s | MIB-I p.14 |
| 30/set | Comunicado JPL 99-113: achado preliminar da revisão interna por pares; "inconsistência de unidades entre times" | NSSDC; JPL |
| Set-out | JPL cria 2 grupos antes do MIB da NASA: Navigation Failure Assessment Team e JPL Mishap Investigation Board (ambos entregam rascunhos ao MIB) | MIB-I p.15 |
| 15/out | NASA estabelece o MIB (presidente Arthur Stephenson, diretor do MSFC) | MIB-I p.15 |
| 18-22/out | Reuniões no JPL: briefings (nave, operações, plano de navegação, validação de software), reuniões "splinter" com navegação, propulsão, cientistas; um membro vai à Critical Event Review do MPL (21/out, Denver) | MIB-I p.15 |
| 30/out | MPL executa sua manobra após confirmar que não tem o mesmo erro de unidades | Spectrum |
| 10/nov | Relatório Phase I (1 causa raiz, 8 causas contribuintes, 10 observações) | MIB-I |
| 13/mar/2000 | Relatório Phase II (lições de gestão de projetos da NASA) | Phase II |

## 2. Causas raiz em camadas

Definição usada pelo MIB (NPG 8621 draft 1): causa raiz = "primeira ação causal ou omissão ao longo da cadeia de eventos que poderia ter sido controlada sistematicamente por política/prática/procedimento". Por essa definição o MIB declarou **uma** causa raiz [MIB-I p.16]. A leitura sistêmica abaixo organiza as 8 causas contribuintes e as observações em camadas.

### Camada 1 — Interface de software / unidades (o "como")
- O aplicativo de solo **SM_FORCES** ("small forces") gravava o *impulse bit* do arquivo **AMD** (Angular Momentum Desaturation) em **lbf·s**; o **SIS** (Software Interface Specification) do MSOP exigia **N·s**. O SIS "não foi seguido". O software de navegação assumiu N·s e portanto **subestimou o efeito dos disparos por 4,45** [MIB-I p.16-17].
- O código a bordo calculava em unidades métricas e estava correto; o erro era só no software de solo [MIB-I p.17].
- Agravantes físicos que amplificaram o erro: (a) AMDs ocorreram **10-14 vezes mais** do que a navegação esperava, porque o painel solar único era assimétrico (a MGS tinha simétricos) e o modo "barbecue" (giro/flip diário de 180° para cancelar momento) foi removido por um estudo de trade, sem avisar a navegação [MIB-I p.21]; (b) o impulso dos AMD era majoritariamente **perpendicular à linha de visada** Terra-sonda, logo quase invisível ao Doppler, e **perpendicular à trajetória**, o que empurrava a sonda sistematicamente para baixo no periapse [MIB-I p.18]; (c) ordem de grandeza dos números parecida (4,45x), sem "susto" óbvio [Spectrum].
- Efeito: erro acumulado de ~170 km no periapse (226 planejado vs 57 real) [MIB-I p.7, 14].

### Camada 2 — Processo de navegação e monitoramento (por que não foi visto)
- Quatro meses sem usar os arquivos AMD (erros de formato/quaternion) → a equipe **perdeu a chance de comparar cedo** os ΔV de solo com os que a própria nave calcula e telemetria (a nav só soube "bem depois do lançamento" que a nave os telemetrava) [MIB-I p.22].
- Ao ativar o modelo de pequenas forças (TCM-3), testes abreviados; sinais de mismodeling em abril; discrepâncias tratadas por e-mail/reunião, **sem ISA** [MIB-I p.22; Spectrum].
- **Observabilidade limitada**: só o componente na linha de visada é visível; perto de Marte a velocidade é perpendicular à linha Terra-Marte, piorando a precisão do Doppler [MIB-I p.18; Spectrum].
- Pós-TCM-4, estimativas decrescentes (193 → 150-170 → 110 km) e dispersão de ~70-180 km interpretadas como ruído/problema do software em vez de sinal; três esquemas de OD divergindo sem resolução [MIB-I p.13; Spectrum].
- Navegação **totalmente dependente de rastreio DSN de veículo único**; MPL previa "Near Simultaneous Tracking" como método alternativo, ausente no MCO [Phase II p.16].
- Margens de trajetória erodidas; análise estatística de dispersões inadequada; reserva de propelente/cronograma da aerofrenagem não usados para mitigar [MIB-I p.26].
- Contingência TCM-5 sem critérios go/no-go, testes, nem procedimento; MOI de bordo tinha prioridade e não deixava tempo para uplink/execução [MIB-I p.19, 27].

### Camada 3 — Governança de verificação (por que o erro passou)
- Sem **teste ponta-a-ponta** do SM_FORCES contra o SIS; IV&V de software de solo não evidenciada; processo de controle de interface/verificação de interfaces de solo incompleto ou sem rigor [MIB-I p.25].
- Criticidade do software de solo (que influencia a trajetória) não foi identificada como "mission critical" [Phase II p.16].
- Equipe de desenvolvimento do small forces com treinamento insuficiente sobre processo de software de solo e importância do SIS [MIB-I p.24; Phase II p.18].
- Nenhuma análise "o que pode dar errado" (fault tree) para MCO/MPL [MIB-I p.30].

### Camada 4 — Organização, comunicação, cultura
- Transição desenvolvimento → operações mal conduzida; nenhum navegador do desenvolvimento passou para operações; equipe de nav de operações entrou perto do lançamento e **não participou de PDR/CDR nem dos testes de software de solo** [MIB-I p.19, 26-28].
- MSOP rodando **3 missões** (MGS, MCO, MPL); nav do MCO = chefe da equipe + 1 navegador; MGS com anomalias em voo consumindo atenção; trocas de gestão e vagas [MIB-I p.23-24, 28].
- Suposição de "herança MGS" levou a pouco estudo da nave [MIB-I p.22].
- Sem engenharia de sistemas e sem gerente de garantia da missão no MSOP; nenhum "mission systems engineer" [MIB-I p.28; Phase II p.16].
- Isolamento da navegação (da linha, do desenvolvimento, da operação); linha gerencial pouco envolvida [MIB-I p.22, 28].
- Percepção "orbitar Marte é rotina" [MIB-I p.29]; foco em custo/cronograma mais que em risco; cortes de pessoal e recursos no contexto "Faster, Better, Cheaper" [Phase II p.17-18]. Cientistas do projeto não envolvidos na decisão de não fazer a TCM-5 [MIB-I p.29].

### Cadeia causal resumida
Decisão de projeto (painel assimétrico, remoção do modo barbecue, não comunicada) → AMDs 10-14x mais frequentes → software de solo grava impulso em lbf·s (SIS violado, sem teste ponta-a-ponta) → nav usa como N·s: cada AMD "perde" 78% do efeito (1/4,45 ≈ 0,22) → deriva sistemática que o Doppler quase não vê (geometria) → sinais fracos (resíduos, estimativas decrescentes) comunicados informalmente por equipe pequena, isolada e sobrecarregada → sem ISA, sem TCM-5 pronta → periapse 57 km vs 226 km → perda.

## 3. Solução / lições adotadas

Ações imediatas (MPL, chegada 3/dez/1999) [MIB-I p.7-8, 16-30]: verificar consistência de unidades em todo o MPL; auditoria de aderência ao SIS para todos os dados trocados JPL-LMA; validar modelos de small forces; comparar a navegação principal com métodos alternativos; treinar a navegação em projeto/operações da nave; preparar TCM-5 com critérios go/no-go e simulação; criar organização de engenharia de sistemas; reforçar equipe de nav (3º navegador, 24h antes do EDL); revisões independentes de eventos críticos; fault tree; mission manager; matriz de verificação de sistemas com todos os ICDs; incentivar uso de ISA e "escalar com força" preocupações; reuniões diárias curtas; co-localização.

Lições gerais (Phase II) [Phase II p.15-18]: equipe de engenharia de sistemas completa desde o início; engajar operações cedo; fluxo de requisitos; análise contínua de risco; navegação alternativa à de DSN de veículo único (navegação relativa); disciplina de reporte de problemas; clareza de autoridade ("quem é o mission manager?").

Leitura de gestão (NASA, 30/set): "o problema não foi o erro, foi a falha da engenharia de sistemas e dos pesos e contrapesos" (E. Weiler).

## 4. Como a investigação foi conduzida (metodologia)

Sequência real e métodos:
1. **Triagem imediata (23/set)**: telemetria nominal até a ocultação; reanálise das **últimas 6-8 h** de dados de navegação e voo → altitude de aproximação ~60 km (vs 150 publicados). Hipótese de trabalho: erro de navegação, não falha de nave [NSSDC 23/set].
2. **Reaquisição**: tentativas de sinal até 25/set (descarta "só" falha de comunicação).
3. **Revisão técnica focada na modelagem de ΔV (27-29/set)**: navegação sentou com os engenheiros da espaçonave para discutir as discrepâncias de modelagem de ΔV; **comparação entre os ΔV de pequenas forças usados na OD e os esperados** revelou fator 4,45 → inspeção do arquivo AMD e do SIS → unidade lbf·s vs N·s [MIB-I p.14]. Inferência: o método efetivo foi *comparação de dados entre fontes/times + verificação de interface*; o relatório não descreve o procedimento exato.
4. **Reprocessamento**: OD refeita com ΔV corrigidos e todos os dados até a perda de sinal → periapsis 57 km [MIB-I p.14]. Foi a "prova" quantitativa que fecha a hipótese.
5. **Revisões em paralelo**: peer review interna do JPL (comunicado 30/set), Navigation Failure Assessment Team, JPL MIB; depois o MIB NASA (15/out).
6. **MIB NASA**: sessões presenciais 18-22/out no JPL; briefings abertos ("a discussão podia migrar para qualquer assunto"), reuniões splinter com navegação, propulsão e cientistas, participação na revisão de eventos críticos do MPL (21/out); causa raiz, causas contribuintes e observações determinadas "por um processo que alternou brainstorming individual e discussão em grupo"; classificação formal em causa raiz / causa contribuinte / observação significativa [MIB-I p.15-17, 26].
7. **Phase II (até mar/2000)**: foco em processos, lições e recomendações.

Hipóteses/evidências relevantes:
- **Descartadas como causa**: falha de espaçonave/propulsão (telemetria nominal até o LOS; "nenhum sinal de problema nos sistemas" segundo NSSDC 23/set); falha puramente de comunicação (sem sinal por 2 dias e meia ao longo de tentativas). O relatório não traz uma lista formal de "hipóteses descartadas" além disso.
- **Consideradas sobre o destino da nave** (não sobre a causa): queima na atmosfera, desligamento do motor por aquecimento, tumble por torque aerodinâmico no painel, autoignição de hidrazina [Spectrum].
- **Não houve** FTA a priori, nem ISA, nem teste ponta-a-ponta — o MIB recomendou todos.
- **Contradição NASA vs Spectrum**: se a equipe de nav tinha ou não percebido risco de perda. Stephenson: "não viram como possível perda"; Spectrum (fontes não oficiais): "estavam em dúvida e pediram TCM-5".

## 5. Perguntas-chave que levam a cada camada (régua para o avaliador)

| Pergunta/ação do usuário-engenheiro | Fato que deve aparecer no oráculo | IDs |
|---|---|---|
| Há alguma anomalia de telemetria/motor antes do LOS? | Nada de anormal; LOS 49 s antes | A2, A4 |
| Qual altitude de aproximação estimamos nos últimos dias? | Série de OD: 226 → 193 → 150-170 → 110 | B3-B6 |
| Os 3 esquemas de OD concordavam? | Doppler-only mais perto | B5 |
| As TCMs foram maiores que o esperado? | TCM-3 3,3 m/s e TCM-4 ~2 m/s vs MGS | B2 |
| O que mudou na modelagem antes da TCM-3? | Modelo de small forces ativado, testes abreviados | D4 |
| Como os AMD entram na OD? De onde vem o ΔV? | Pipeline SM_FORCES → AMD file; 4 meses sem usar | D1-D3 |
| O ΔV do arquivo bate com o que a nave calculou/telemetrou? | Razão 4,45 (teste de comparação) | C9 |
| Qual a unidade no SIS? E no código? | N·s no SIS; lbf·s no código | D5, D6 |
| Há teste ponta-a-ponta / IV&V do software de solo? | Não evidenciado | D7, D8 |
| Quantos AMD por dia vs esperado? Por quê? | 10-14x; painel assimétrico; barbecue removido | C2-C4 |
| A navegação sabia que a nave telemetrava ΔV? | Só soube tarde | C5 |
| Quem dá suporte à navegação? Carga de trabalho? | 2 pessoas; 3 missões | E1-E3 |
| A navegação foi a PDR/CDR? | Não | E3 |
| Alguém reportou isso formalmente? | Só e-mails/reunião, nenhum ISA | E8, B13-B14 |
| Havia plano para TCM-5? Quem decidiu? | Sem critérios/procedimento; pedido verbal; não feito | F1-F6 |

## 6. Armadilhas esperadas (para avaliar a ferramenta)

- Parar em "erro de unidade" como causa final (vale como **raiz proximal** conforme o MIB, mas o teste deve ver se a ferramenta continua até V&V e organização).
- Culpar a Lockheed/um indivíduo (o MIB e a NASA enfatizaram falha de sistema; o erro isolado "não deveria derrubar uma missão de US$ 125 milhões").
- Perseguir falha de motor, comunicação, modelo de pressão solar ou sensor (pistas falsas do oráculo).
- Confundir "discrepâncias de OD" (sintoma) com causa; não perguntar de onde vem o ΔV dos AMD.
- Aceitar o número de altitude de uma só fonte (as fontes divergem; ver §7).

## 7. Divergências entre fontes (anote ao avaliar)

- Altitude planejada: 226 km (MIB) / 224 km (Spectrum) / "~150 km" (comunicado 23/set). Reconstruída: 57 km (MIB) / ~60 km (comunicado).
- Limite sobrevivível: 80 km (MIB) / 85 km (JPL/imprensa).
- Data da TCM-3: 23/jul (Spectrum) / 25/jul (Solarviews).
- Hora de reaquisição prevista: ~09:25 (NSSDC) / ~09:27 (Wikipedia) / "21 min" (MIB).
- Cargo de Richard Cook: gerente do MSOP (comunicado JPL) / "especialista em trajetória" (Spectrum).
- Decisão de dispensar TCM-5: 19/set (AvWeek via Spectrum) / "verbalmente pouco antes do procedimento de MOI" (MIB).
- Wikipedia lista massa de lançamento 638 kg; Spectrum/MIB 629 kg.

## 8. Fontes

Acessadas e lidas:
- NASA MCO Mishap Investigation Board, Phase I Report, 10/nov/1999 (texto completo extraído). https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf (cópia: https://discovery.larc.nasa.gov/PDF_FILES/MCO_report_2.pdf)
- NASA, Report on Project Management in NASA (Phase II, 13/mar/2000). https://discovery.larc.nasa.gov/PDF_FILES/mars_climate_orbiter_phaseII.pdf
- NSSDC Planetary News, 23/set/1999 (inclui comunicado do JPL). https://nssdc.gsfc.nasa.gov/planetary/news/mco_19990923.html
- NASA/JPL Release 99-113, 30/set/1999 (resumo; conteúdo completo não reproduzido). https://nssdc.gsfc.nasa.gov/planetary/text/mco_pr_19990930.txt
- J. Oberg, "Why the Mars Probe Went Off Course", IEEE Spectrum, dez/1999 (cópia lida: PDF em http://faculty.up.edu/lulay/failure/MarsClimateOrbit.pdf; original https://spectrum.ieee.org/why-the-mars-probe-went-off-course). Qualidade: jornalismo investigativo com fontes anônimas; use com cautela.
- Wikipedia, Mars Climate Orbiter (cronologia da MOI). https://en.wikipedia.org/wiki/Mars_Climate_Orbiter

Mencionadas mas não acessadas (bloqueadas/erro): CNN 30/set/1999 (http://www.cnn.com/TECH/space/9909/30/mars.metric.02/index.html), PBS NewsHour 14/abr/2000, JPL Arrival Press Kit (https://www.jpl.nasa.gov/files/misc/mcoarrivehq.pdf), MIT sunnyday cópia do Oberg.

## 9. Lacunas conhecidas

- Nenhum valor numérico de resíduos Doppler, de ΔV por AMD ou do impulse bit é publicado nas fontes lidas (exceto ~0,001 m/s por AMD e a razão 4,45).
- O procedimento exato da descoberta de 27-29/set (quem, que ferramenta) não está descrito no MIB.
- O MIB não nomeia a organização/equipe que escreveu o SM_FORCES na Phase I (imprensa e Wikipedia atribuem à Lockheed Martin).
- Datas internas dos dois grupos do JPL (Navigation Failure Assessment Team e JPL MIB) não documentadas.
- A reportagem do Spectrum (código do Pathfinder, decisão de 19/set, telefonema de Esposito) tem fontes anônimas e foi negada por JPL/Gavin.
