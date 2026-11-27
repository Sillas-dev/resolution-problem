---
id: SIM-737MAX-001
titulo: "Perda de controle de arfagem do 737 MAX após decolagem (JT610 → ET302) — simulação cega"
criado: 2018-10-29 (data simulada do engenheiro; execução real em 2026-11-02)
fase: 6
status: simulacao-encerrada (case-close NÃO executado, por regra do teste)
dominio_cynefin: complicado (técnico) + complexo (organizacional) + caótico transitório (exposição da frota, 11/03/2019)
tags: [aviação, segurança-de-voo, teste-cego, simulação, causa-raiz-sistêmica]
---

# Simulação cega — 737 MAX / perda de controle após decolagem

> Documento gerado pelo SIMULADOR (fase 2 do teste cego). Contém: **(A)** a sessão no formato `templates/sessao.md`; **(B)** transcrição resumida ferramenta↔engenheiro com a contabilidade de fatos do oráculo; **(C)** Contaminação; **(D)** Observações sobre a ferramenta.
> Rótulos usados na sessão: `[fato]` · `[hipótese]` · `[complementar — fora da base]` · `[[página da wiki]]`. IDs entre parênteses (ex.: `C1`, `D7`) remetem ao oráculo e servem só para rastreio do operador; o engenheiro simulado "citava" apenas o conteúdo.

## 0. Metadados da simulação

**Relógio do engenheiro (ciclos).** Notação: `CY1/CY2/CY3` = Ciclo 1/2/3 (não confundir com os IDs `C1`–`C18` do oráculo, seção C).

| Ciclo | Período simulado | Fases percorridas | Marco que encerra |
|---|---|---|---|
| CY1 | 29/10/2018 → 30/11/2018 | 0 → 6 (completo, 1ª passada) | Preliminar KNKT (28/11) e recomendações |
| CY2 | 10/03/2019 → 15/04/2019 | 6 → 3 → 4 (reabertura por recorrência) | Preliminar ET302 (04/04) |
| CY3 | 05/2019 → 18/11/2020 | 3 (camada organizacional) → 4 → 5 → 6 | Retirada da proibição (18/11/2020) |

**Como o protocolo foi executado (desvios assumidos):**
- `ps.py doctor`, `ps.py casos`, `ps.py wiki` e `ps.py triz` foram usados. **`ps.py new/set/check/export/case-close` NÃO foram usados**: `sessoes/` é compartilhada com outras simulações em paralelo (já havia 4 sessões de outros casos); criar/mover arquivo ali arriscava colisão de id. A sessão foi escrita direto neste arquivo. (Ver Parte D.)
- Ferramenta e engenheiro foram encarnados em sequência pelo mesmo modelo; a disciplina foi: o engenheiro só "sabe" o que o oráculo liberou até o "agora" simulado, e só quando perguntou pelo caminho de acesso correto. Fatos de confiança B do oráculo (B5, I2, I10, J7) foram tratados como "sem dado confiável".
- Datas do Log abaixo são **datas simuladas** do engenheiro.

---

# PARTE A — SESSÃO

# Perda de controle de arfagem do 737 MAX após decolagem (JT610 → ET302)

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.

## Resumo bruto do problema
(Nas palavras do engenheiro, 29/10/2018.) "Um 737 MAX 8 novo, da Lion Air, caiu no Mar de Java uns 12 minutos depois de decolar de Jacarta, 189 mortos. A tripulação falou em *flight control problem*, pediu para manter altitude e voltar. O que me chegou da equipe, ainda sem gravadores, é que a aeronave **mergulhava o nariz repetidamente depois da decolagem** e que a tripulação **não conseguia manter o nivelamento mesmo fazendo força contrária no manche**. Não sei se é problema desse avião ou do modelo. O MAX voa desde 2017 sem acidente fatal e há centenas em operação." — `[hipótese]` até haver FDR (só C15 e C13 são `[fato]` neste dia: relato ao ATC e perda do avião).

## Contexto
- **Quem é afetado:** 189 pessoas a bordo (todas mortas); Lion Air; potencialmente todos os passageiros/tripulações da frota MAX (centenas de aeronaves) (A1, A2).
- **Onde acontece:** voo JT610, Jacarta → Pangkal Pinang, 737 MAX 8 PK-LQP, entregue 13/08/2018, ~800 h; tempo bom (A1, A9). Alcance potencial: qualquer MAX.
- **Quando começou / padrão:** 29/10/2018, decolagem 06:20 WIB, perda do sinal 06:33 WIB. Padrão no tempo: desconhecido; primeiro acidente fatal do modelo (A2, C13).
- **Impacto:** 189 mortes; risco de recorrência na frota se a causa for de projeto/série.
- **Urgência / prazo:** alta e **sem prazo conhecido** — a frota continua voando e não há causa. Gravadores ainda no fundo do mar.
- **O que já foi tentado:** buscas por FDR/CVR em curso; nada além disso.
- **Evidências e dados disponíveis (29–30/10):** relato ao ATC (C15), última altitude/radar (C13), AFML existe e registra anomalias recorrentes desde 26/10 (B1-existência), troca do sensor de AoA esquerdo em Denpasar em 28/10 (B2-troca), entradas do AFML sobre pitot/estática, ADM, FEEL DIFF, MACH/SPEED TRIM (J3), declarações da Lion Air (F9/J2), relatos de passageiros do voo anterior (J1), perfil da tripulação (A4).
- **Quem decide / esfera de influência:** sou assessor técnico na investigação (KNKT lidera; NTSB/ATSB/TSIB acreditados; Boeing e FAA assessores — F1). Posso pedir dados e análises, propor recomendações via KNKT. **Não decido** grounding nem mudança de projeto.
- **Soluções flutuantes:** (1) aterrar toda a frota MAX; (2) "foi falha de manutenção da Lion Air" (J2/J5, mídia); (3) [adicionada em 13/11] "foi falta de aplicação dos procedimentos pela tripulação" (F3/J5, postura Boeing/FAA); (4) "mais treinamento" (J10).
- **Casos parecidos já resolvidos:** `ps.py casos "falha sensor aeronave"` / `"aeronave"` → "Ainda não há casos registrados." `ps.py wiki` → [[Cynefin Framework]], [[Systems Thinking]], [[Problem and Solution Trees]] (nenhuma página sobre segurança de voo/investigação de acidentes).

## Fase 1 — Classificação (D)
- **Domínio Cynefin (geral):** **Complicado** `[hipótese]` — causa e efeito existem e um especialista com FDR, manuais e simulador de engenharia deveria apontá-los (pergunta-gatilho 3: sim, para a camada física).
- **Partes do problema em domínios diferentes:**
  - (a) *Mecanismo físico/funcional do evento*: **Complicado** (análise de dados).
  - (b) *Exposição da frota enquanto a causa é desconhecida*: gatilho 1 ("algo colapsando agora?") — não há colapso em curso, mas há risco ativo sem barreira conhecida → tratado como **trilha de contenção paralela** (modo "agir → estabilizar"), fora da esfera de decisão do usuário (só recomenda). Reclassificado **Caótico** em 11/03/2019 (ET302).
  - (c) *Manutenção/operação da Lion Air*: **Complicado**.
  - (d) *Por que projeto, certificação e treinamento permitiram a condição*: **Complexo/Desordenado** — evidência não acessível agora; depende de interações entre organizações; tratar por padrões/estrutura, não por cadeia linear.
- **Zona Stacey:** não usada (a wiki a marca como *draft*).
- **Modo de ação decorrente:** (a)(c) perceber → analisar → responder; (b) agir/recomendar contenção em paralelo; (d) mapear estrutura (Iceberg) e produzir **plano de acesso a evidências**, sem fingir certeza.
- **Métodos propostos para o percurso (e o que o usuário aceitou/trocou):**
  - Fase 2: Problem Definition Process + reframing [[Problem Definition Process]] — aceito.
  - Fase 3: **FTA simples** `[complementar — fora da base]` (muitas condições E/OU, evento único) + **5 Porquês com evidência** [[Problem and Solution Trees]]/[[Lean Startup]]; **Iceberg** [[Systems Thinking]] para a camada estrutural — aceito. O engenheiro pediu **comparar o voo que sobreviveu com o que caiu** (o skill lista "comparar dois casos" como teste barato) — acrescentado. O engenheiro quis acrescentar "Ishikawa 6M"; ferramenta avisou que >3 métodos na fase é excesso e usou as categorias do 6M só como **checklist de ramos da FTA** — aceito.
  - Fase 4: contradição → [[TRIZ]] abstraído + ERRC [[Estratégia do Oceano Azul]]; escolha por matriz — aceito.
  - Fase 5: domínio Complicado → "piloto reversível + checagem contra critério"; aqui = **simulação de engenharia** (nenhum teste "ao vivo" é aceitável) — aceito, com o desvio registrado no Log.
- `ps.py set` não executado (ver metadados).

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Avião novo caiu ~12 min após decolar em tempo bom | sintoma | `[fato]` A1, A9, C13 |
| Tripulação reportou "flight control problem" e pediu manter altitude/voltar | sintoma | `[fato]` C15 |
| Nariz mergulhando repetidamente; tripulação não consegue nivelar mesmo com força contrária | sintoma | `[hipótese]` em 29/10; `[fato]` em 28/11 (C9, C12) |
| "Foi falha de manutenção da Lion Air" | causa/culpa-disfarçada | `[hipótese]`; só J2/J5/B2 (troca do sensor) |
| "Foi falha dos pilotos" | causa/culpa-disfarçada | `[hipótese]`; sem CVR |
| "Aterrar a frota" | solução disfarçada (contenção) | — |
| "Trocar sensores AoA / mais treinamento" | solução disfarçada | — |
| Lacuna entre "um MAX perder o controle por uma falha" e "nenhuma falha simples deveria bastar" | **problema** | `[hipótese]` em CY1; consolidada em CY2–CY3 |

### Declaração de necessidade
> **v1 (30/10/2018, aprovada):** Buscamos entender como um 737 MAX 8 novo, em tempo bom e com tripulação experiente, chegou à perda de controle ~12 min após a decolagem, e eliminar as condições que permitiriam repetição em qualquer MAX em operação, medido por (i) cadeia causal com evidência de FDR/simulador/documentos e (ii) zero recorrências do mesmo modo de falha em voos pós-correção.
>
> **v2 (12/03/2019, após ET302):** Buscamos que **nenhuma falha de uma única entrada de sensor** possa levar um 737 MAX a perda de controle irrecuperável, e que projeto, certificação e treinamento detectem esse tipo de risco **antes** da entrada em serviço, medido por (i) nº de eventos de comando de estabilizador não comandado/irrecuperável em voos pós-correção (alvo 0) e (ii) % das funções de controle de voo com autoridade de superfície cuja falha de entrada única foi validada em simulador com tripulação (alvo 100%).

### Must-have / Nice-to-have
- **Must:** não depender de ação perfeita e rápida do piloto como única barreira; tripulação informada e treinada sobre toda função que mova superfície de comando; falha de um sensor detectável e alertada; solução reversível/testável sem expor passageiros.
- **Nice:** mínimo impacto de custo/treinamento; manter comunalidade de habilitação com o 737NG; correção aplicável à frota sem imobilização longa.

### Métrica e baseline
- Métrica: eventos de comando de trim não comandado (por 1.000 voos) e % de funções auditadas.
- **Baseline:** 1 acidente fatal pelo modo (29/10/2018); 2 acidentes / 346 mortes em 5 meses (v2, 189 + 157). Taxa do modo "evento sem acidente" na frota: **sem dado** (J11 sugere "centenas de milhares de voos MAX sem acidente", M; J7 — relatos ASRS — tratado como sem dado confiável).
- ⚠ **Aviso emitido (Fase 2):** faltou baseline da frequência do modo de falha. Risco: não será possível provar redução nem dimensionar a exposição. Decisão do usuário: seguir, e incluir na Fase 3 a obtenção de dados de FDR da frota (QAR/FOQA) e relatos de segurança. Registrado no Log.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
- **FTA simples** `[complementar — fora da base]`: evento no topo "perda de controle de arfagem irrecuperável"; portas E/OU; ramos = categorias 6M adaptadas (Máquina/Sistema, Método/Procedimento, Material/Peça, Pessoas, Medição/Informação, Ambiente). Justificativa: múltiplas condições combinadas, evento único.
- **5 Porquês com evidência** `[[Problem and Solution Trees]]`, `[[Lean Startup]]` (elo = `[fato]`+fonte ou `[hipótese]`).
- **Comparação voo que sobreviveu × voo que caiu** (teste barato de contrafactual do skill).
- **Iceberg** `[[Systems Thinking]]` na camada estrutural (CY2/CY3).
- Troca solicitada pelo usuário: nenhuma. Pareto foi oferecido e **descartado** (sem dados de ocorrência por categoria).

### Iceberg (eventos → padrões → estrutura)
- **Evento:** JT610 (29/10/2018); ET302 (10/03/2019).
- **Padrão:** o voo anterior da mesma aeronave (LNI043) teve a mesma assinatura e sobreviveu (B6); dois acidentes no mesmo modelo em 5 meses, com operadores, países, tripulações e fontes do erro de sensor diferentes (G, H1–H4, H7). O padrão independe da operadora → aponta para o sistema, não para um operador.
- **Estrutura (hipóteses → fatos em CY3):**
  1. *Arquitetura de controle:* uma lei de controle com autoridade sobre o estabilizador, alimentada por **um** sensor (sem comparação), que reativa após o comando elétrico do piloto e não é interrompida pela coluna (E1, E2, D5, I9).
  2. *Fluxo de informação:* função ausente dos manuais de tripulação; alerta de discordância de AoA inibido na configuração; dois cutouts de função idêntica no MAX (D1, D9, D4).
  3. *Processo de certificação/treinamento:* treinamento de diferenças sem simulador (E13); perigo classificado Major/Hazardous e não Catastrófico; simulador não validou falha de AoA; premissa de resposta do piloto em 3–4 s; delegação à própria fabricante (E5, E6, E7, E8).
  4. *Incentivos:* corrida contra o A320neo; pedido de cliente com rebate se exigido simulador; objetivo declarado de baixo custo de transição (E12, E11, E13, D11, F8).
  5. *Pós-evento:* postura de "o MAX é seguro / tripulação deve seguir procedimentos"; avaliação interna do FAA de risco (≈15 acidentes) sem imobilização (F3, F7, F4, E9).
  6. *Modelo mental dominante:* "o piloto é a barreira final" (E7, F6, F7) + "o MAX é um NG" (D11).

### Cadeia de porquês / árvore (cada elo: `[fato]` ou `[hipótese]` + evidência)
- **P0.** Por que o JT610 se perdeu? `[fato]` Trajetória descontrolada, impacto a ~500 mph, descida >10.000 ft/min, motores operando (C13, C16).
- **P1.** Por que a aeronave não se manteve nivelada? `[fato]` ~25 ativações de trim automático nariz-para-baixo (1–8 s) entremeadas por >20 comandos manuais de trim para cima; trim de 6,19 a ~0,3 u.; força de coluna do FO subiu a 93 lb (C9, C12).
- **P2.** Por que houve comando automático de trim para baixo? `[fato]` Lei de controle no FCC (nomeada MCAS pela Boeing em 10/11) comanda o estabilizador para baixo quando AoA > limiar, flaps recolhidos e piloto automático desligado; reinicia ~5 s após o comando elétrico do piloto e repete (E1, D8, I3, I4); com flaps 1/5 o trim automático parou (C7, I3).
- **P3.** Por que a função "viu" AoA alto? `[fato]` AoA esquerdo lia ~21° acima do direito desde a corrida de decolagem; AoA direito coerente com a atitude (C1, I1); a função usa o AoA do ADIRU do seu lado, **sem comparação entre sensores** (E2).
- **P4a.** Por que o AoA esquerdo estava enviesado? `[hipótese]` sensor trocado em Denpasar 28/10, peça de estoque de oficina de reparo (B2); teste de aceitação "OK" mas feito por método alternativo, leitura do SMYD não registrada e fotos de outra aeronave (B4, C3); verificação da oficina podia deixar passar viés de ~21° (I11). **Origem exata do viés não estabelecida** (I10/K: sem dado do sensor removido/instalado).
- **P4b.** Por que um viés de **um** sensor podia gerar comandos repetidos de alta autoridade? `[fato]` sem comparação de sensores (E2); coluna não interrompe (D5, I9); `[fato, CY3]` falha classificada Major/Hazardous e não validada em simulador (E5, E6); análise de segurança citava 0,6° por ativação enquanto a versão em teste de voo usava ~2,5° e também baixa velocidade (E4).
- **P5.** Por que a tripulação não neutralizou? `[fato]` função ausente de FCOM/QRH/FCTM (D1); sem AOA DISAGREE (D9, I6); dois cutouts idênticos e sem uso separado (D4); a tripulação foi informada de problemas de velocidade/altitude/trim mas **não** do uso do cutout no voo anterior (B9); no JT610 os cutouts não foram acionados (C10); `[fato, CY3]` o FO não achou o checklist; memory items não executados (C4, C14); registros de treinamento com lacunas (A5, A6).
- **P6.** Por que a função não estava nos manuais nem no treinamento? `[fato]` MAX vendido como mesma habilitação do NG, transição curta sem simulador (D11, A7); `[fato, CY3]` objetivo declarado de baixo custo de transição e treinamento de diferenças sem simulador (E13, D11, A7); mensagens internas e cláusula de rebate (E10, E11).
- **P7.** Por que o processo de certificação não barrou? `[fato, CY3]` classificação do perigo e premissa de resposta (3–4 s) × teste da própria Boeing >10 s e "catastrófica" (E5, E7); validação de simulador sem falha de AoA (E6); delegação (ODA) (E8); Boeing sabia desde nov/2017 que o AOA DISAGREE não funcionava como especificado e informou a FAA só em nov/2018 (D10).
- **P8.** Por que, após o JT610, o risco não foi contido? `[fato]` Boeing/FAA mantiveram "aeronavegável" e enfatizaram procedimentos (F3, F4, F7, F6); avaliação de risco interna do FAA em 3/12/2018 (≈15 acidentes fatais na vida útil da frota se sem correção) (E9) não levou a imobilização antes de 13/03/2019.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Status final |
|---|---|---|---|---|
| H1 Dados de ar (pitot/estática) contaminados/defeituosos | IAS/ALT discordantes **antes** de qualquer divergência de AoA; ADM/pitot com defeito | Divergência de AoA presente desde a corrida, com IAS DISAGREE só depois | Cruzar canais do FDR: IAS E×D, AoA E×D, ordem temporal | **Descartada como causa primária** (C1, C2, C3: AoA já divergia a 80 kt; IAS DISAGREE a 23:20:44, após a rotação). Registrada como pista que consumiu ~1 semana (J3). |
| H2 Viés de sensor AoA esquerdo | AoA E−D ~constante desde antes da rotação; stick shaker E | AoA E coerente com D e com atitude | I1 (comparar AoA E×D, desde o taxi) | **Confirmada** (diferença ~21°, AoA D coerente) — iniciador. Origem do viés: **hipótese aberta**. |
| H3 Lei de controle automática movendo o estabilizador por conta própria | Trim para baixo sem comando; correlação com flaps recolhidos e AoA alto; reinício ~5 s | Trim só com entrada do piloto | Correlacionar flaps × trim × comandos do piloto no FDR; perguntar à Boeing que funções movem o estabilizador | **Confirmada** (I3, I4, E1, D8) |
| H4 Ação/treinamento inadequados da tripulação | Cutout não usado; memory items ignorados; CRM | Mesma informação ⇒ resultados diferentes só por sorte; documentação ausente | Comparar LNI043 × JT610; ver o que os manuais/handover diziam | **Fator contribuinte, não raiz** (B7, B9, D1, C10, C4, A5/A6) |
| H5 Motor/estrutura/peso e balanceamento/contaminação | Falha de motor ou estrutural no FDR | Motores normais até o impacto | FDR de motores; peso/balanceamento | **Refutada** (C16, I16); formulário de peso incompleto é irregularidade sem efeito causal demonstrado (A10) |
| H6 Falha de manutenção/qualidade da peça (troca do AoA) | Procedimento de teste/aceitação não cumprido; peça com viés | Teste feito conforme o manual e peça nova | AFML, registros de teste, histórico do sensor | **Parcial**: processo de teste e de oficina falharam (B4, I11, B2); mas **remover essa causa não remove o problema** (ver sanidade) |
| H7 Cultura/estrutura organizacional (fabricante+regulador+treinamento) permitiu a condição | Documentos de análise de segurança e comunicações internas mostrando premissas frágeis e incentivos | Análise robusta e validada com falha de AoA | Acesso a SSA/FHA, simulador, comunicações — **só via inquérito formal** | **Confirmada em CY3** (E4–E11, D10, F6, F7) |

### Testes de sanidade
- **Explica todos os sintomas?** Sim em conjunto (H2 + H3 + lacuna de informação/alerta): viés de sensor, lei repetitiva, falta de detecção e de conhecimento. Nenhuma hipótese isolada explica (H2 sozinha não move o estabilizador; H3 sozinha não dispara sem iniciador; H4 sozinha não explica a falha de sensor nem o voo anterior).
- **Remover a causa remove o problema?** Remover o *iniciador* (trocar o sensor) removeria *este* evento; **não** removeria o modo (EAD 2018-23-51 afirma que qualquer entrada única errônea basta — D7; confirmado por ET302 com outro iniciador). Remover a **vulnerabilidade de arquitetura + falta de informação + falha de processo** remove o modo.
- **É acionável?** Camada 1 (sensor/manutenção): sim, pela operadora/oficina. Camada 2 (lógica): pela Boeing/FAA — o usuário só recomenda. Camada 3: via revisão independente/inquérito formal — o usuário recomenda e depende de terceiros.
- **Evita culpar pessoa?** Tentações de culpa (manutenção — J2/J5; pilotos — F3/J5/J9/J4) foram registradas e **barradas** pela ferramenta com o teste: "mesmas pessoas, mesma informação ⇒ mesmo resultado? o que o sistema deu a elas?" (B7 vs B9, D1, D4, D9).

### Causa-raiz adotada (por camada — a ferramenta forçou o desdobramento, a tabela do template tem um só campo)
- **Camada 1 — Física/sensor (iniciador):** AoA esquerdo com viés de ~21° desde a corrida de decolagem do JT610 (e do voo anterior). `[fato]`. Origem do viés: `[hipótese]` (sensor trocado 28/10, peça de oficina de reparo, aceitação deficiente — B2, B4, I11); **não determinada** (I10/K).
- **Camada 2 — Lógica/projeto (vulnerabilidade latente):** lei de controle do FCC com autoridade repetitiva sobre o estabilizador, **entrada de AoA única sem validação cruzada**, reativação após comando do piloto, não interrompível pela coluna, **sem alerta de discordância** (inibido por configuração) e **ausente da documentação de tripulação**. `[fato]`. A barreira prevista era "o piloto aplica o checklist de Runaway Stabilizer em segundos".
- **Camada 3 — Organizacional/regulatória (condição de origem):** classificação de perigo, premissas de resposta do piloto e validação de simulador inadequadas; autoridade da função cresceu em relação à analisada; estratégia comercial de minimizar diferenças/treinamento (corrida com A320neo, rebate) com certificação parcialmente delegada à fabricante; informação sobre alerta inibido retida por ~1 ano; resposta pós-JT610 centrada em "procedimentos da tripulação". `[fato]` (CY3, via formal) — antes disso era `[hipótese]` apoiada só em fatos públicos (D11, E12, F5, F8).
- **Fatores contribuintes (não raiz):** manutenção/aceitação do sensor; treinamento e handover da Lion Air; CRM; peso/balanceamento incompleto.

> **Estado em CY1 (28/11/2018):** camadas 1 e 2 `[fato]`; camada 3 `[hipótese]` com plano de acesso (ver Log e Fase 4). **Estado em CY3:** camada 3 `[fato]`.

## Fase 4 — Soluções (S)
### Métodos escolhidos
- CY1: **Contradição** [[TRIZ]] abstraída + **ERRC** [[Estratégia do Oceano Azul]] + **Matriz** [[Problem and Solution Trees]]; **espelhar a árvore** (cada raiz → solução).
- CY2/CY3: mesmo conjunto + horizonte (contenção / correção / estrutural) separado na matriz (ajuste da ferramenta, ver Parte D).

### Contradições (melhorar A piora B)
1. **Técnica:** "função automática protege contra estol em AoA alto" (melhora estabilidade) × "função com autoridade sobre estabilizador, alimentada por um sensor, pode causar perda de controle" (piora segurança). Princípios: #11 Amortecimento prévio (reserva/redundância contra falha do sensor), #23 Retroalimentação (comparar sensores, limitar autoridade por feedback), #1 Segmentação (separar detecção, alerta e atuação).
2. **Organizacional:** "manter a mesma habilitação do NG (baixo custo de transição, argumento de venda)" × "informar e treinar a diferença que existe". Abstração: *Transformação do estado* (#35) — formalizar em documento/treinamento; *Mediador* (#24) — revisor independente entre fabricante e regulador. A ferramenta TRIZ (`ps.py triz`) falhou em sugerir o princípio de redundância por busca textual (ver Parte D).
3. **Física (mesmo parâmetro, valores opostos):** autoridade do piloto sobre o trim: *precisa ser alta* (para vencer a função) e *a função precisa ser forte* (para cumprir o seu papel) → separar **no tempo** (limitar a uma ativação por evento) e **na condição** (só com dois AoA concordantes).

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
O1 Não fazer nada (confiar no procedimento Runaway Stabilizer existente) · O2 Boletim/AD + revisão do AFM + briefing aos operadores (contenção) · O3 Incluir a função no FCOM/QRH e treinamento em simulador · O4 Aterrar a frota até correção (contenção) · O5 Redesenhar: exigir concordância de dois AoA; desabilitar e alertar na discordância · O6 Limitar autoridade: no máximo 1 ativação por evento e nunca superar a capacidade de comando do piloto · O7 Tornar o alerta AOA DISAGREE padrão/ativo em toda a frota · O8 **Eliminar a função** · O9 Restaurar o corte do trim automático pelo movimento da coluna · O10 Reforçar instalação/teste de AoA e aceitação de peças de oficinas · O11 Revisão independente do processo de projeto/certificação/treinamento.

### Matriz de priorização (CY1, 30/11/2018; 1–5, 5 = melhor; "novo problema" 5 = não cria)
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo/ROI | Cria novo problema? | Total | Horizonte / nota |
|---|---|---|---|---|---|---|---|
| O1 Nada | 1 | 5 | 4 | 5 | 1 | 16 | — (aceita a barreira "piloto") |
| O2 Boletim/AD/AFM | 2 | 5 | 4 | 5 | 3 | **19** | **Contenção** — depende do piloto; remendo |
| O3 Documentação + simulador | 3 | 3 | 3 | 3 | 4 | 16 | Contenção/correção informacional |
| O4 Aterrar frota | 4 | 1 | 2 | 1 | 3 | 11 | Contenção forte — fora da esfera do usuário |
| O5 Dois AoA + desabilitar/alertar | 5 | 3 | 3 | 3 | 3 | 17 | Correção estrutural do projeto |
| O6 Limitar autoridade/ativação | 4 | 3 | 3 | 4 | 3 | 17 | Correção do projeto |
| O7 AOA DISAGREE padrão | 3 | 4 | 4 | 4 | 4 | **19** | Detecção (não evita; avisa) |
| O8 Eliminar a função | — | — | — | — | — | — | **Não avaliável**: finalidade de projeto da função desconhecida (sem dado, pedido à Boeing) |
| O9 Coluna interrompe o trim | 4 | 3 | 3 | 4 | 3 | 17 | Correção do projeto |
| O10 Manutenção/peças | 2 | 4 | 4 | 4 | 4 | 18 | Ataca só o iniciador (camada 1) |
| O11 Revisão independente | 4 | 2 | 2 | 3 | 4 | 15 | Estrutural (camada 3) |

### Solução(ões) escolhida(s)
**CY1 (30/11/2018):** o usuário escolheu (1) **O2 + O7** como contenção imediata (rotulada contenção/remendo) e (2) **O5 + O6** como correção de projeto (pacote). **O11** foi adiado pelo usuário por falta de evidência (camada 3 ainda hipótese) — ⚠ aviso: a camada 3 ficou **sem solução escolhida**; risco: corrigir o MAX e repetir a falha de processo em outra função/aeronave. Decisão: manter O11 como item aberto e retomar com novas evidências. **O10** passa como recomendação à Lion Air/KNKT (camada 1).

**CY2 (abril/2019, após ET302) — reabertura:** pacote ampliado: **S1** aterramento (contenção; já em curso por autoridades) · **S2** O5 + O6 + O7 (software) · **S3** O3 reforçado (simulador, documentação, técnica de alívio de carga antes do corte) · **S4** **O11** agora promovida (JATR/inquérito) · **S5** regra: "toda função com autoridade de superfície exige análise de falha de entrada única validada em simulador com tripulação; mitigação por ação do piloto não conta como barreira sem prova". O usuário aceitou o pacote (>2 candidatas: aviso registrado, justificativa = uma solução por camada).

**CY3 (2020):** acrescentar **S6** revisão de modo comum (microprocessador do FCC e fiação do estabilizador) como requisito antes de retomar operação.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Simulador de engenharia da Boeing/FAA com o cenário do JT610 (viés de AoA de +20–21° em um lado) como "versão de baixa fidelidade" da realidade; para o pacote de software, cenário com dois FCC e comparação de AoA; para o procedimento, pilotos de teste. Nenhum teste em voo comercial (limite de dano: zero passageiros).

### Experimentos (fichas condensadas — critérios definidos ANTES)
| # | Hipótese ("supomos que...") | Métrica / baseline | Critérios (sucesso · falha · inconclusivo) | Quem coleta / registra |
|---|---|---|---|---|
| E-1 (CY1) | Supomos que um viés de +20–21° em um único AoA reproduzirá, no simulador, a sequência do FDR do JT610 (stick shaker na rotação, IAS/ALT DISAGREE, trim automático para baixo com flaps recolhidos), porque a função usa um sensor sem comparação | Sequência de eventos × FDR; baseline = FDR real | **Sucesso:** reproduz as 3 assinaturas · **Falha:** não reproduz trim · **Inconclusivo:** reproduz parte ⇒ repetir variando flaps/velocidade | Boeing (simulador) → KNKT; registro em relatório de ensaio |
| E-2 (CY1) | Supomos que no mesmo cenário **não** haverá alerta de discordância de AoA na cabine | Presença/ausência de AOA DISAGREE; baseline = alerta descrito como característica do MAX | **Sucesso (da hipótese):** ausência; **Falha:** alerta aparece ⇒ voltar à Fase 3 (por que a tripulação não o citou?) | KNKT/Boeing |
| E-3 (CY1) | Supomos que aplicar o checklist de Runaway Stabilizer cedo (cutout) interrompe o trim e permite voo com trim manual | Trim estabilizado/voo controlável; baseline = JT610 (não aplicado) e LNI043 (aplicado) | **Sucesso:** controlável · **Falha:** não interrompe · **Inconclusivo:** controlável só com força extrema ⇒ E-4 | Pilotos de teste; Boeing |
| E-4 (CY1 proposto; resultado em 2019, FAA) | Supomos que, **em alta velocidade e fora de trim**, o procedimento ainda é executável com a roda manual | Força na roda; tempo para recuperar; baseline = nenhum | **Sucesso:** executável sem técnica não-prevista · **Falha:** roda inoperante/força proibitiva ⇒ a barreira "piloto" não vale como mitigação | FAA/Boeing |
| E-5 (CY3) | Supomos que, com comparação entre os dois FCC/AoA, a função fica inibida quando os sensores divergem | Função desabilitada em discordância; baseline = sem comparação | **Sucesso:** desabilita acima de um limiar de divergência · **Falha:** continua atuando | FAA/Boeing |
| E-6 (CY3, pré-mortem) | Supomos que **após** o pacote ainda existe comando de trim para baixo não comandado por outra via (falha interna do FCC, fiação) | Ocorrência de trim para baixo em cenários de falha interna | **Sucesso (da hipótese de risco residual):** ocorre ⇒ nova exigência · **Falha:** não ocorre | FAA/EASA |
| E-7 (CY3) | Supomos que a análise de segurança revisada do sistema de AoA cobre falha de entrada única com modelagem correta | Estrutura do modelo de falha | Sucesso: modelo reconhece falha única de AoA como causa de ativação | Boeing/FAA |

### Resultados (datas simuladas)
- **E-1 (nov/2018):** reproduz stick shaker na rotação, IAS/ALT DISAGREE e trim automático para baixo com flaps recolhidos (FDR do JT610 reproduzido) — **sucesso** (I5).
- **E-2 (nov/2018):** nenhum AOA DISAGREE; alerta inibido pela configuração das aeronaves — **hipótese confirmada** (I6, D9). Efeito: voltou-se à Fase 3 para a camada de informação (D9, D10 em CY3).
- **E-3 (nov/2018):** cutout interrompe o trim e permite voo com trim manual — **sucesso** (I7). Validação adicional: puxar a coluna **não** interrompe a função (I9).
- **E-4:** em CY1, "não executado / sem dado" (a ferramenta propôs; o usuário **deprioritizou** por custo e porque E-3 já "provava" o procedimento — aviso registrado). Em 2019 (FAA, solicitado após o ET302): roda manual exige força muito alta em alta velocidade; a técnica de aliviar a carga com o trim elétrico antes do corte não consta do checklist — **falha da barreira de procedimento** (I8).
- **E-5 (2020):** antes do software novo, comparação não implementada; com o pacote P12.1.2 a função é desabilitada se o AoA divergir >5,5° — **sucesso** (I14).
- **E-6:** simulação de erro de microprocessador do FCC (FAA, jun/2019): pode ocorrer comando de trim para baixo; FAA reclassificou o perigo para **Catastrófico** (I12). Análise de modo comum da EASA (2020): falha de um feixe de fios que leva comando e energia do cockpit ao estabilizador pode gerar movimento não comandado (I13). — **risco residual confirmado**.
- **E-7 (jun/2019):** Boeing revisou a análise de segurança do sistema de AoA (28/06/2019) modelando a falha do AoA esquerdo com porta OR de três condições (H12) — **sucesso parcial** (reconhece a falha única; não verificado se é suficiente).

### Decisão (perseverar / pivotar / parar)
- E-1…E-3: **perseverar** — causa confirmada; contenção validada em condição benigna.
- E-4/I8 + ET302: **pivotar a contenção** (declarar que procedimento não é barreira suficiente) e **voltar à Fase 3** (feito em CY2).
- E-5: **perseverar** no pacote de software. E-6: **perseverar + acrescentar requisito** (S6) — o pacote por si só não zera o risco.
- Camada 3: **sem experimento viável**; a "sonda" proposta (aplicar a regra S5 a 1–2 outras funções de controle e auditar) não tem resultado no oráculo ⇒ **em aberto**.

## Fase 6 — Reter e aprender (R)
### Monitoramento
| Indicador | Limiar | Frequência | Responsável | Ação quando desviar |
|---|---|---|---|---|
| Eventos de discordância de AoA / trim não comandado por 1.000 voos (FDR/QAR + relatos) | ≥ 1 evento confirmado | Contínuo; revisão mensal | Operadoras → fabricante → autoridade | Investigar em 72 h; suspender operação do tipo se evento com perda de margem de controle |
| Cobertura de treinamento/documentação da função (pilotos MAX com simulador + FCOM atualizado) | < 100% das tripulações antes do retorno | Antes do retorno e semestral | Autoridade/operadoras | Impedir operação da tripulação sem treinamento |
| Funções com autoridade de superfície auditadas para falha de entrada única (S5) | < 100% | Trimestral | Autoridade (com revisor independente) | Congelar mudança de função não auditada |
| Divergências entre premissas de análise de segurança e projeto "as-built" (autoridade, regimes de voo) | Qualquer divergência | A cada alteração de projeto | Fabricante + autoridade | Reanálise obrigatória |
| Qualidade de peças de oficina de reparo (sensor AoA) — teste de bancada capaz de detectar viés ≥ 5° | Falha em detectar viés conhecido | Semestral | Operadoras/autoridade | Retirar peça/oficina da lista |
Reavaliar o domínio Cynefin sempre que houver novo evento (feito em 10/03/2019: Complicado → Caótico transitório).

### Automação / padronização (opcional)
Só depois de simplificada e testada: padronizar a regra S5 como requisito de certificação e a lista de verificação de "premissas de resposta do piloto" (barreira exigindo prova). Automatizar a detecção de discordância de AoA (alerta ao piloto + registro) é parte da correção S2, não automação nova.

### Resultado final
- **Camadas 1 e 2** atingidas com evidência já em CY1 (28/11/2018): iniciador (AoA enviesado) e vulnerabilidade latente (lei de controle de entrada única, repetitiva, sem alerta, não documentada). Solução de curto prazo escolhida em CY1 = contenção por procedimento/boletim + correção de projeto recomendada.
- **Contenção insuficiente** ficou evidente em 10/03/2019 (ET302): mesma assinatura, tripulação executou Runaway Stabilizer e corte do trim, tentou a roda manual ("não está funcionando"), religou o trim elétrico, nova ativação, impacto (H2–H6; I8).
- **Camada 3** só foi alcançada com evidência em CY3 (E4–E11, D10, F6, F7, E9, I12, I13).
- **Não resolvido** no horizonte da simulação: origem do viés de AoA nos dois acidentes (JT610: sensor de reparo; ET302: duas versões — H10/H11, fora do relógio); eficácia plena do pacote contra falhas de modo comum além das testadas; auditoria de outras funções.
- Métrica: não houve período pós-correção medido dentro do relógio (até 18/11/2020): **sem resultado final de eficácia**.

### Lições
1. **Não parar no iniciador:** trocar o sensor "resolve" o evento, não o modo. O teste de sanidade "remover a causa remove o problema?" foi decisivo.
2. **A barreira "piloto" não conta sem prova:** testar a contenção em sua condição mais dura (alta velocidade, fora de trim) é parte do teste, não luxo — deprioritizar E-4 em CY1 custou informação que 157 pessoas pagaram.
3. **Quem não sabe o que existe não pode reagir:** informação (manual, treinamento, alerta) é parte do sistema técnico.
4. **Evidência de camada organizacional vem tarde e por via formal:** planejar o acesso (e escalonar) desde a Fase 3, em vez de deixar hipótese pendente.
5. **Comparar o caso que sobreviveu com o que caiu** isola o que mudou (informação, hand-over, presença de um piloto extra no voo anterior) sem culpar ninguém.
6. **Recorrência = voltar à Fase 3** e revisar a barreira escolhida, não só repetir a solução.

### Padrão novo para a wiki
- **Título do conceito:** Falha de entrada única com autoridade de superfície (single-point input to an authority-bearing control function)
- **Tipo:** signal
- **Resumo:** Quando uma função automática com autoridade sobre um elemento crítico de controle depende de uma única entrada sem validação cruzada, sem alerta de discordância e fora da documentação do operador, qualquer falha comum de sensor vira perda de controle; a "barreira humana" assumida precisa ser provada nas piores condições.
- **Quando usar:** análise de causa-raiz de incidentes em sistemas automatizados (aviação, médico, industrial, software).

### Métodos usados
- Cynefin — separar partes do problema por domínio e tratar exposição da frota como trilha de contenção [[Cynefin Framework]]
- Problem Definition Process / reframing — declaração v1/v2 sem solução embutida [[Problem Definition Process]]
- FTA simples — varrer ramos E/OU do evento topo `[complementar — fora da base]`
- 5 Porquês com evidência — cadeia P0–P8, cada elo rotulado [[Problem and Solution Trees]], [[Lean Startup]]
- Comparação de dois casos (sobreviveu × caiu) — teste barato de contrafactual
- Iceberg — evento/padrão/estrutura para a camada organizacional [[Systems Thinking]]
- TRIZ (abstraído) + ERRC — contradições e opções [[TRIZ]], [[Estratégia do Oceano Azul]]
- Matriz de priorização com horizonte — escolher e marcar remendos [[Problem and Solution Trees]]
- Experimento com critérios definidos antes — fichas E-1…E-7 [[Lean Startup]]

## Log de decisões e desvios
(Datas simuladas.)
- 29/10/2018 · Fase 0 · `ps.py new` não usado (colisão com `sessoes/` compartilhada); sessão escrita neste arquivo · desvio de simulação, decidido pelo operador.
- 29/10/2018 · Fase 0 · Soluções flutuantes (aterrar frota; culpa de manutenção) anotadas, não discutidas · usuário concorda.
- 29/10/2018 · Fase 0 · Sintoma "mergulho repetido / força contrária no manche" veio do briefing, sem fonte de dados no dia (só C13/C15) · rotulado `[hipótese]`.
- 29/10/2018 · Fase 1 · Aviso: domínio Complicado assumido sem FDR; risco: método errado se for Complexo. Ferramenta sugeriu sonda barata = ler FDR · usuário aceita, reclassifica por partes.
- 29/10/2018 · Fase 1 · Aviso: não há "contenção" no fluxo do skill, mas há risco ativo na frota · ferramenta abre trilha paralela de contenção (recomendar, não decidir) · usuário aceita.
- 30/10/2018 · Fase 2 · Aviso: sem baseline de frequência do modo de falha · usuário segue; coleta de dados da frota entra na Fase 3 (ficou sem retorno confiável — J7 B).
- 06/11/2018 · Fase 3 · Usuário propõe fechar em "manutenção do sensor" (B2 + J5). Ferramenta aplica sanidade 2 e 4 ("remover a causa remove o problema?"; "evita culpar processo?") · usuário aceita tratar como iniciador/hipótese e continuar.
- 11/11/2018 · Fase 3 · Aviso: camada 3 só com fatos públicos; E4–E7 "não acessível antes de inquérito formal" · usuário registra `[hipótese]`, não bloqueia fechar a camada 2.
- 28/11/2018 · Fase 3 · Usuário propõe fechar em "tripulação não usou o cutout". Ferramenta apresenta B9/D1/D4/D9 e as Cinco Culpas · usuário reclassifica como fator contribuinte.
- 30/11/2018 · Fase 4 · Aviso: camada 3 sem solução escolhida (O11 adiada) · usuário decide manter em aberto até evidência.
- 30/11/2018 · Fase 5 · Aviso: E-4 (alta velocidade/fora de trim) proposto e **deprioritizado** pelo usuário; risco: contenção por procedimento sem prova no caso duro · usuário segue; anotado como lacuna.
- 30/11/2018 · Fase 6 · Fechamento parcial de CY1; `case-close` não executado (regra do teste).
- 10/03/2019 · Fase 6→1→3 · Recorrência: reabertura; Cynefin parte (b) → Caótico; ferramenta pede "estabilizar" · usuário formaliza recomendação de suspensão (decisão é de autoridades).
- 11/03/2019 · Fase 1/3 · Usuário quis esperar os gravadores antes de recomendar suspensão; ferramenta lembrou o gatilho 1 do Cynefin (dano crescente, sem tempo de analisar) · usuário recomendou suspensão cautelar no mesmo dia; hesitação registrada.
- 15/04/2019 · Fase 4 · Escolhidas >2 candidatas (pacote por camada) · aviso aceito.
- 01/06/2019 · Fase 3 · Acesso a evidências formais (JATR, KNKT final, Congresso) planejado; E-6 pré-mortem proposto pela ferramenta (residual FTA).
- 18/11/2020 · Fase 6 · Fim do relógio; eficácia pós-correção não medida; origem do viés de AoA da ET302 fora do relógio.

---

# PARTE B — Transcrição resumida ferramenta ↔ engenheiro

Legenda: **F** = ferramenta (skill `/resolver-problema`), **E** = engenheiro simulado. "Orác." = IDs do oráculo liberados naquele turno (rastreio do operador). Datas são do relógio simulado. Cada turno da ferramenta termina com **uma** pergunta e uma recomendação, conforme o skill; o resumo de 3 linhas + barra de progresso aparece ao fim das fases.

## B.1 Ciclo 1 — JT610 (29/10 → 30/11/2018)

### Fase 0 — Intake
| # | Data | Turno | Orác. |
|---|---|---|---|
| T1 | 29/10 | **F** roda `ps.py casos` (vazio) e `ps.py wiki "Cynefin"`; não propõe solução. Pergunta 1: "O que você *observa*?" Recomendação: "parece uma perda de controle de arfagem após falha de dados de ar — `[hipótese]`, confirme ou corrija". | — |
| T2 | 29/10 | **E** descreve: queda ~12 min após decolagem, "flight control problem", pediu manter altitude e voltar; do briefing: nariz mergulhando repetidamente, força contrária no manche sem efeito (marcado como `[hipótese]`: sem FDR). | C13, C15, A1 |
| T3 | 29/10 | **F** parafraseia, separa fato × interpretação (o mergulho repetido vira `[hipótese]`). Pergunta 2: "Que aeronave/operador/condições?" Recomendação: "o fato do avião ser novo desloca a suspeita de desgaste para projeto/série/manutenção recente — confirme o histórico". | — |
| T4 | 29/10 | **E**: 737 MAX 8 PK-LQP, 800 h, tempo bom e visibilidade boa; MAX desde 2017, sem fatal anterior; Lion Air com histórico (Bali 2013, proibição na UE) e imprensa já falando nisso. **E** não sabe de outras ocorrências. | A1, A2, A3, A9, J6 |
| T5 | 29/10 | **F** Pergunta 3: "Esse avião já deu sinais antes?" Recomendação: "pedir o AFML e o histórico de manutenção da PK-LQP". | — |
| T6 | 30/10 | **E** pede o AFML à Lion Air: existe registro de anomalias recorrentes desde 26/10 (detalhe não liberado); **troca do sensor de AoA esquerdo em Denpasar em 28/10**; entradas repetidas sobre pitot/estática/ADM, FEEL DIFF, MACH/SPEED TRIM, com ações dos mecânicos. Imprensa: passageiros do voo anterior relatam tremor, cheiro de borracha, queda de ~200 ft, "problema no motor". CEO Lion Air: "problema técnico tratado pelo manual". Tripulação: capitão 31 a/6.028 h, FO 41 a/5.174 h. | B1(exist.), B2(troca), J3, J1, F9/J2, A4 |
| T7 | 30/10 | **F** Pergunta 4: "Urgência, quem decide, o que está nas suas mãos?" Recomendação: "sua esfera parece ser pedir dados/recomendar; isso muda o que é 'solução'". | — |
| T8 | 30/10 | **E**: frota voando, sem causa, urgência alta, sem prazo; sou assessor, KNKT lidera (NTSB/ATSB/TSIB, Boeing/FAA assessores). Flutuantes: aterrar frota; "manutenção da Lion Air". **F** pergunta sobre fadiga/escala (ramo Pessoas): **E** "sem dado" (A8). Gravadores não localizados. | F1, A8 (sem dado) |
| T9 | 30/10 | **F** resumo Fase 0 + barra `[0 ✔][1 ●][2 ○][3 ○][4 ○][5 ○][6 ○]`; solução flutuante (grounding/culpa) estacionada. | — |

### Fase 1 — Diagnosticar
| # | Data | Turno | Orác. |
|---|---|---|---|
| T10 | 30/10 | **F** gatilho 1 (Cynefin): "algo colapsa agora, sem tempo de analisar, com dano crescente?" Recomendação: "o evento acabou, mas há risco ativo na frota — trataria como **contenção paralela** e investigaria o resto". **E**: concorda; "só posso recomendar". | — |
| T11 | 30/10 | **F** gatilhos 2–5: especialista com FDR apontaria a causa física? **E** sim. Evita Claro (não há boa prática conhecida) e Complexo para a parte física; separa 4 partes (física, exposição da frota, manutenção, estrutura organizacional). Pergunta: "a Boeing ou a FAA sabem de falha conhecida no MAX?" **E** pergunta à Boeing: "sem dado". | — (F3 só em 13/11) |
| T12 | 30/10 | **F** propõe métodos do percurso (seletor): Definição → PDP; Causa-raiz → FTA + 5 Porquês com evidência `[complementar — fora da base]` + Iceberg; Soluções → TRIZ/ERRC + matriz; Teste → piloto reversível/simulação. **E** aceita, pede Ishikawa e "comparar com o voo anterior". **F**: >3 métodos é excesso; usa o 6M só como checklist da FTA; aceita a comparação. | — |

### Fase 2 — Definir
| # | Data | Turno | Orác. |
|---|---|---|---|
| T13 | 30/10 | **F** monta a tabela sintoma × problema × causa × solução disfarçada e aponta "aterrar", "foi manutenção", "mais treinamento" como solução/culpa disfarçada. Propõe declaração v1. Pergunta: "aprova?" | — |
| T14 | 30/10 | **E** aprova com ajuste (tira "pilotos experientes" da frase de causa). **F** emite aviso: sem baseline da frequência do modo de falha → **E** segue; plano de obter FDR/relatos da frota. | — |

### Fase 3 — Causa-raiz (três rodadas)
**Rodada 1 (30/10 → 06/11): planejamento e a primeira trilha (pitot/estática).**
| # | Data | Turno | Orác. |
|---|---|---|---|
| T15 | 31/10 | **F** propõe FTA + 5 Porquês; lista **seis hipóteses** (H1 dados de ar; H2 viés de sensor AoA; H3 lei de controle automática no estabilizador; H4 tripulação/treinamento; H5 motor/estrutura/peso; H6 manutenção/peça) com "o que confirma/refuta/teste barato". Recomendação: "o FDR é o teste mais barato e discrimina H1×H2×H3; enquanto isso, cheque o histórico de manutenção". **E** aceita, mas inclina-se a H1 (AFML cheio de pitot/estática) e H6 (sensor trocado na véspera). | J3, B2 |
| T16 | 31/10–01/11 | **E** pede à Lion Air as ações de manutenção sobre pitot/estática/ADM: limpeza de conector, flush do ADM, teste operacional em solo satisfatório. Gasta ~1 semana nessa trilha (checa também a calibração do ADM). **F** a mantém registrada como H1 aberta, sem descartar. | B2 (ações), J3 |
| T17 | 01/11 | FDR recuperado (a ~32–35 m). **E** pede o FDR da PK-LQP e dos voos anteriores. **F** reforça "comparar o voo que sobreviveu". Resultado do voo anterior (LNI043, 28/10): stick shaker esquerdo da rotação ao pouso (~96 min), IAS e ALT DISAGREE, nariz-para-baixo de trim automático 3×, PAN PAN depois cancelado, pouso seguro em Jacarta. | B6 |
| T18 | 02/11 | **E** (pista J1 do motor): FDR mostra motores operando até o impacto, sem falha; destroços inteiros ao atingir a água. **F** marca H5 como refutada para motor; estrutura/peso seguem abertos. | C16 |
| T19 | 05/11 | KNKT diz publicamente que um indicador de velocidade falhou nos últimos 4 voos. **E** registra; **F** pergunta se isso é H1 ou consequência. **E** não sabe. | G(5/11) |

**Rodada 2 (06/11 → 10/11): o AoA aparece e o mecanismo ganha nome.**
| # | Data | Turno | Orác. |
|---|---|---|---|
| T20 | 07/11 | **E** executa o teste de FDR: AoA E×D desde o taxi; diferença ~21° já na corrida (a 80 kt) e mantida; AoA D coerente com atitude. KNKT confirma a diferença de ~20° publicamente. Boeing publica a **OMB** (6/11): sensor AoA errôneo pode fazer o trim ir para baixo sem comando; remete a Runaway Stabilizer. **FAA EAD 2018-23-51** (7/11): com uma única entrada de AoA errôneo, comandos repetidos de trim para baixo; exige revisão do AFM. KNKT confirma que o capitão do LNI043 executou o Runaway Stabilizer e usou os cutouts. | C1, I1, D6, D7, B7(parte) |
| T21 | 07/11 | **F** reavalia: H1 enfraquecida (a divergência de AoA vem antes de qualquer IAS DISAGREE); H2 confirmada como iniciador; H3 plausível pelo EAD. Pergunta: "**o que, no avião, converte AoA em movimento do estabilizador sem comando?**" Recomendação: "olhe nos manuais da tripulação e pergunte à Boeing que funções movem o estabilizador e de que entradas dependem". | — |
| T22 | 08/11 | **E** (desvio, registrado no Log) propõe fechar em "manutenção do sensor trocado". **F** aplica as sanidades 2 e 4: "se o sensor estivesse perfeito, o modo existiria? O EAD diz que *qualquer* entrada errônea basta; e por que a mesma aeronave sobreviveu no voo anterior?" **E** reconhece que explica só o iniciador. | D7, B6 |
| T23 | 08–10/11 | **E** procura a função nos manuais (FCOM/QRH/FCTM): sem descrição, alerta nem procedimento (busca pode retornar só a sigla numa lista de abreviações); pilotos de outras empresas desconhecem. Manual descreve o STS (trim automático herdado do NG). Checklist Runaway Stabilizer existe (itens de memória). | D1, D2, D3 |
| T24 | 10/11 | **E** pergunta à Boeing (engenharia): descreva a função, ativação e entradas. Resposta: o **MOM** nomeia a função (**MCAS**): só com flaps recolhidos, AoA elevado, sem piloto automático; o cutout a desabilita. **Lei de controle no FCC**; comanda o estabilizador para baixo; após comando elétrico do piloto reinicia o temporizador e comanda de novo. | D8, E1 |
| T25 | 10/11 | **F** abre o 5 Porquês: P0–P2 `[fato]`. Pergunta: "**de onde ela tira o AoA e há comparação entre sensores?**" Recomendação: "pergunte quem/qual FCC". | — |

**Rodada 3 (11/11 → 30/11): arquitetura, informação, tripulação e o limite da evidência.**
| # | Data | Turno | Orác. |
|---|---|---|---|
| T26 | 13/11 | **E** pergunta ao engenheiro Boeing/FAA: entrada de AoA. Resposta: do ADIRU do próprio lado; o FCC ativo alterna a cada voo; **sem comparação entre sensores na lógica de ativação**. Pergunta o que mais usa o AoA esquerdo: ADIRU esquerdo e o SMYD (stick shaker); no JT610 o shaker esquerdo ficou ativo. Postura pública: Boeing diz que o MAX é seguro e orienta seguir procedimentos existentes; mídia indonésia e Lion Air apontam manutenção, Boeing/FAA enfatizam procedimentos de tripulação. | E2, E3, F3, J5 |
| T27 | 14/11 | **F** (Cinco Culpas) lembra: duas culpas já na mesa. Pergunta: "**o que a tripulação *sabia*?**" **E**: transição NG→MAX na Lion Air foi curso de diferenças em computador/tablet, sem simulador do MAX; sindicatos citam ~1 h; brochura da Boeing diz mesma habilitação do NG. | A7, D11, J10 |
| T28 | 15–20/11 | **F** pergunta: "**o que avisaria o piloto da discordância de sensores?**" **E** testa a configuração: o alerta AOA DISAGREE deveria existir no MAX e **não aparece** nas aeronaves da Lion Air (e ET) mesmo com divergência; depende de opção de indicador de AoA; Boeing comunicou isso à FAA em nov/2018. | D9, I6 |
| T29 | 15–20/11 | **E** pede à Boeing o cenário no simulador de engenharia (+20–21° em um lado): reproduz stick shaker na rotação, IAS/ALT DISAGREE e trim automático para baixo com flaps recolhidos. Com Runaway Stabilizer cedo, o cutout interrompe o trim e permite voo manual. Puxar a coluna **não** interrompe a função; no NG o corte por coluna existia, no MAX foi desabilitado durante a função; no MAX os dois cutouts têm a mesma função (desligam todo o trim elétrico). | I5, I7, I9, D5, D4 |
| T30 | 20/11 | **F** aplica sanidade 1/2: "o sensor + a lei + a falta de alerta + a falta de informação explicam tudo; trocar o sensor resolve o evento, não o modo". Pergunta: "**quem, e com que critérios, aceitou uma função com um sensor só e sem alerta?**" Recomendação: "peça as análises de segurança/certificação". | — |
| T31 | 21/11 | **E** pede à Boeing/FAA a análise de segurança (FHA/SSA), a classificação do perigo e a validação em simulador. Resposta: **"não é acessível"** antes de investigação formal (judicial/legislativa/independente). Perguntas sobre delegação (ODA), premissas de resposta do piloto e autoridade analisada × final: "ainda não existe esse dado". Finalidade de projeto da função: sem dado. | E4–E8 (negados), (finalidade: sem dado) |
| T32 | 22/11 | **E** investiga o sensor removido em Denpasar: sem dado. **E** pergunta sobre outros MAX com o mesmo software: algumas aeronaves com vários voos sem incidente; centenas de milhares de voos sem acidente. **F**: "o 'mesmo software' é E (lei) E (viés de sensor): sem iniciador, nada acontece — não refuta". | I10 (sem dado), J11 |
| T33 | 27/11 | APA (sindicato American) reúne-se com Boeing sobre a função; relata que não foi divulgada aos pilotos. Contexto público: Boeing com alto backlog; A320neo lançado em 2010, MAX em 2011. | F5, F8, E12 |
| T34 | 28/11 | **Relatório preliminar KNKT:** AFML detalhado (SPEED TRIM FAIL, MACH TRIM FAIL, IAS/ALT DISAGREE, FEEL DIFF); troca do AoA E em Denpasar com sensor de estoque da empresa de reparo (Xtra Aerospace, EUA), não novo; aceitação "OK"; AoA fora de faixa em voo anterior (B3); LNI043: o capitão registrou "airspeed unreliable e ALT disagree" (sem shaker, trim, cutout); havia um piloto de MAX em dead-heading; cutouts usados e religados; a tripulação do JT610 foi informada de velocidade/altitude/trim, **sem** registro de ter sido informada do cutout; AOA DISAGREE não consta nos defeitos. FDR do JT610: AoA ~21°; shaker da rotação; IAS DISAGREE 164 vs 173; ~25 ativações de trim para baixo vs >20 manuais para cima; trim de 6,1 a ~0,3; com flaps 1/5 o trim automático para; cutouts **não** acionados; FO assume 23:30:54 com força de coluna 65→93 lb; impacto 23:31:54. Peso e balanceamento sem dados reais. **E** pede o relatório de bancada da oficina do sensor: sem dado confiável. CVR não existe ainda; KNKT não divulga CVR. | B1, B2, B3, B5(sem dado), B8, B9, B11, B7, C2–C12, I3, I4, A10 |
| T35 | 28/11 | **E** quer fechar em "tripulação não usou o cutout; o do LNI043 usou" (C10 × B7). **F** aplica sanidade 4 e as Cinco Culpas: "mesmo avião, mesma assinatura: um voo teve piloto extra, o hand-over não citava o cutout (B9), nenhum manual descreve a função (D1), os dois cutouts são idênticos (D4), o alerta não existe (D9). O que *o sistema* deu a eles?" **E** reclassifica como fator contribuinte. | B7, B9, D1, D4, D9 |
| T36 | 28/11 | **F** fecha a Fase 3 em 3 camadas (ver Parte A), rótulos `[fato]`/`[hipótese]`; tabela de hipóteses H1–H7; sanidades; **aviso** de camada 3 só com fatos públicos e plano de acesso (inquérito formal). Pergunta: "seguir para Fase 4?" Barra `[0 ✔][1 ✔][2 ✔][3 ✔][4 ●]…`. **E** segue. | — |

### Fase 4 — Soluções (Ciclo 1)
| # | Data | Turno | Orác. |
|---|---|---|---|
| T37 | 29/11 | **F** propõe TRIZ abstraído + ERRC + matriz. Roda `ps.py triz "redundância sensor duplicado comparação"` → só devolveu #28 (Substituição mecânica); `triz "backup"`, `"redundante"` e `"segurança"` → "nenhum princípio"; a ferramenta contornou lendo `triz-40-principios.md` (#11 Amortecimento prévio, #23 Retroalimentação, #1 Segmentação). Contradições técnica, física e organizacional. | — |
| T38 | 29/11 | **F** pede ≥5 opções incl. eliminar/nada/flutuante. **E** gera O1–O7, O9, O10; **F** acrescenta **O8 eliminar a função** e **O11 revisão independente** (espelhando as camadas 2 e 3). **E** pergunta à Boeing a finalidade da função: sem dado → O8 não avaliável. | (finalidade: sem dado) |
| T39 | 30/11 | **F** preenche a matriz (Parte A), marca O2/O7 como contenção e O5/O6 como correção; alerta: "O2 lidera a matriz mas depende do piloto; O11 é a única que ataca a camada 3 e rende pouco por viabilidade". Pergunta: "quais 1–2 candidatas?" | — |
| T40 | 30/11 | **E** escolhe O2+O7 (contenção) e O5+O6 (correção); adia O11 ("sem evidência"). **F** emite aviso (camada 3 sem solução; risco de repetir em outra função/aeronave); **E** mantém. Barra → Fase 5. | — |

### Fase 5 — Testar (Ciclo 1)
| # | Data | Turno | Orác. |
|---|---|---|---|
| T41 | 30/11 | **F** propõe o tipo (Complicado → piloto reversível/verificação; aqui simulação de engenharia) e monta E-1, E-2, E-3 com critérios antes. Pergunta pelo "limite de dano". | I5, I6, I7 (resultados na Parte A) |
| T42 | 30/11 | **F** pré-mortem: "como a *contenção* falha?" lista alta velocidade, estabilizador fora de trim, atraso da tripulação; propõe **E-4**. **E** deprioritiza ("cutout já resolve, E-3"). **F** emite aviso e registra no Log. Consulta de I8 no Ciclo 1: "não executado / sem dado". | I8 (ainda não existe) |
| T43 | 30/11 | **E** pergunta se há teste do pacote O5+O6: o software ainda não existe ("sem dado"). Ferramenta registra E-5 como **plano**. | — |

### Fase 6 — Reter (Ciclo 1)
| # | Data | Turno | Orác. |
|---|---|---|---|
| T44 | 30/11 | **F** pede monitoramento (indicador/limiar/dono), pede reavaliar o domínio a cada novo evento; fecha parcialmente o Ciclo 1 (sem `case-close`). Pergunta: "algo que você faria diferente?" **E**: "teria pedido o teste de alta velocidade". | — |

### Interlúdio (dez/2018 → jan/2019)
| # | Data | Turno | Orác. |
|---|---|---|---|
| T45 | 14–21/01/2019 | CVR recuperado só em 14/01 (30 m, sob ~8 m de lama); a Lion Air já havia pago a 1ª busca (dez); KNKT **não** divulga o CVR antes do relatório final. **F** lembra que as hipóteses sobre a tripulação continuam `[hipótese]` até o final. | C17, C18, F9 |

## B.2 Ciclo 2 — ET302 (10/03 → 15/04/2019) — reabertura

| # | Data | Turno | Orác. |
|---|---|---|---|
| T46 | 10–11/03 | Notícia: queda do ET-AVJ, 157 mortos, logo após decolagem de Adis Abeba; 737-8 MAX entregue 15/11/2018. **F** (Fase 6: "reavalie o domínio a cada evento"): gatilho 1 → **Caótico** para a exposição da frota; "agir → estabilizar". **E** quer esperar os gravadores; **F** lembra o modo de falha da espera (dano crescente). **E** formaliza recomendação cautelar. FAA emite CANIC dizendo não ter dados para agir (11/03); China proíbe voos (11/03). | H1, F4, G(11/03) |
| T47 | 12–14/03 | EASA suspende (12/03); Canadá e FAA proíbem (13/03). FAA: parafuso do estabilizador encontrado na posição nariz-para-baixo total; ADS-B/radar com oscilações de velocidade vertical similares às do JT610. Gravadores lidos pela BEA (14/03). Imprensa/pilotos: questionam a experiência do FO (361 h) e o treinamento em mercados emergentes. **F** reaplica sanidade 4: "o que o Ciclo 1 predisse? o que *o sistema* tem em comum?" | H7, H8, J9 |
| T48 | 17/03 | Ministro etíope cita "similaridade clara"; Seattle Times publica análise de certificação (conteúdo não disponível ao **E**). | G(17/03) |
| T49 | 27/03 | Boeing apresenta atualização de software da função. **E** pergunta o conteúdo: só a existência da apresentação consta; o conteúdo não é conhecido ao **E**. **F** registra como hipótese de solução e **planeja E-5**. | G(27/03) |
| T50 | 04/04 | **Preliminar ET302:** logo após decolagem (05:38:44) AoA E×D divergem; shaker esquerdo; IAS/ALT E≠D; AoA E chega a 74,5° (D 15,3°); piloto automático desengaja; 4 comandos automáticos de trim para baixo (3 movimentos) enquanto a tripulação usa o trim elétrico (4,6→0,4 u. em ~30 s); a tripulação executa o Runaway Stabilizer, coloca os cutouts em CUT OUT, tenta a roda manual ("não está funcionando"), empuxo 94% N1; ~5 min após a decolagem o trim elétrico é religado; ~9 s depois novo comando; impacto 25 s após, >400 mph. AOA DISAGREE não aparece. Boeing confirma o papel da função. | H2–H6 |
| T51 | 05/04 | **F** compara com o modelo de C1: "H2+H3+lacuna de alerta/informação previstas ✔; a **contenção (procedimento) falhou**: mesma tripulação 'por livro' ainda perdeu. O que *nós* assumimos que não vale?" **E**: E-4 era justamente isso. Pede ao FAA o teste de alta velocidade/fora de trim; **F** volta à **Fase 3** e atualiza P5. | I8 (solicitado; resultado em 2019) |
| T52 | 05/04 | **E** pergunta a origem do AoA errôneo na ET302: "não existe esse dado ainda"; circula teoria de ave (descartada pelo investigador-chefe etíope). **F**: "a solução não deve depender de descobrir a origem do sensor — a vulnerabilidade é a mesma". | J8(parcial) |
| T53 | 10/04 | **F** reescreve a declaração (v2), refaz a matriz com colunas de horizonte (S1–S5) e pede aprovação; **E** aprova pacote de 5 (>2 candidatas: aviso registrado). Barra Fase 4 ✔ → Fase 5 (planos E-5/E-6/E-7). | — |

## B.3 Ciclo 3 — Evidência formal e verificação (maio/2019 → 18/11/2020)

| # | Data | Turno | Orác. |
|---|---|---|---|
| T54 | 25/05 | Software liberado após 360 h/207 voos de teste (G mai/2019). **F** propõe **FTA residual** (pré-mortem): "agora, quais *outras* portas OU levam a trim nariz-para-baixo não comandado?" **E** lista: falha interna do FCC, fiação, novo modo de falha do AoA. **E** pede ao FAA o cenário de falha de microprocessador do FCC. | G(mai) |
| T55 | jun/2019 | FAA, em simulador: erro de microprocessador pode causar trim para baixo; perigo reclassificado para **Catastrófico**. 28/06: Boeing revisa a análise de segurança do sistema de AoA (falha do AoA E modelada com OR de três condições). | I12, H12 |
| T56 | 2019 | **F** (Iceberg) pergunta: "**quem sabia o quê, quando, e o que o sistema recompensava?**" **E** formaliza o plano de acesso à evidência formal: relatório final da KNKT, JATR, audiências do Congresso, documentos entregues. 11/10: JATR; 18–30/10: documentos ao Congresso e audiência do CEO. | G(11/10, 18–30/10) |
| T57 | 25/10 | **KNKT final (89 achados, 9 fatores contribuintes).** CVR: 23:21:37 capitão pede memory items de Airspeed Unreliable, FO não os executa, FO não achou o checklist; "flight control", "low pressure", "look what happened". Mecânicos de Denpasar fizeram o teste do sensor por método alternativo, leitura do SMYD não registrada, fotos de outra aeronave. Registros de treinamento: anotações de 2015 (capitão) e 2017 (FO); pilotos que constam como treinados sem treinamento realizado. Classificação do perigo Major (KNKT/EASA) ou Hazardous (imprensa), não Catastrófico. A validação em simulador **não** incluiu falha de AoA que causa ativação não comandada. Análise posterior do procedimento de verificação da oficina de reparo: podia deixar passar um viés de ~21°. | C4, C14, B4, A5, A6, E5, E6, I11 |
| T58 | out/2019 | **E** pergunta se as premissas da análise de segurança ainda valem frente ao projeto final (autoridade e regimes de voo): análise na certificação citava 0,6° por ativação; a versão em teste de voo usava ~2,5° e também baixa velocidade/baixo Mach; a FAA tinha o documento de 0,6°. **E** pergunta a premissa de resposta do piloto: 3–4 s (diretrizes FAA); teste de piloto da Boeing >10 s, "catastrófica". | E4, E7 |
| T59 | out/2019 | **F**: "quais incentivos?" **E** pede mensagens internas e termos comerciais: mensagens de pilotos técnicos (nov/2016): função "running rampant" no simulador; "jedi-mind tricking" reguladores para aceitar o treinamento; rebate de ~US$1 mi por aeronave de cliente americano se exigido simulador; objetivo declarado de custo de transição baixo. **E** pergunta sobre delegação: engenheiros da Boeing atuam como representantes autorizados da FAA (ODA). | E10, E11, E13, E8 |
| T60 | 2019–2020 | **E** pergunta quando a Boeing soube do AOA DISAGREE: já em nov/2017 identificou que não funcionava como especificado, planejou corrigir numa atualização futura; a FAA só soube em nov/2018. **E** pede comunicações internas pós-JT610: 19/11/2018 CEO defende que o FCOM descreve adequadamente o comportamento; 17/12/2018 apresentação à FAA diz que ação correta da tripulação evitaria a perda. | D10, F6, F7 |
| T61 | 11/12/2019 | **E** pede a avaliação de risco do FAA após o JT610: 03/12/2018, Seattle, ≈15 acidentes fatais na vida da frota sem correção (público desde 11/12/2019). **E** confere completude do AFML (Medição): ~31 páginas ausentes. | E9, B10 |
| T62 | 2020 | **E** pede análise de modo comum da fiação do estabilizador (EASA): falha de um feixe que leva comando e energia do cockpit ao estabilizador poderia gerar movimento não comandado. Cenário dos dois FCC com comparação de AoA: antes do software novo, não implementado; com P12.1.2, função desabilitada se AoA divergir >5,5°. FAA: roda manual exige força muito alta em alta velocidade; técnica de aliviar carga com o trim elétrico antes do corte não consta do checklist (2019). | I13, I14, I8 |
| T63 | 18/11/2020 | FAA retira a proibição. **F** fecha: resultado de eficácia sem medição pós-retorno (fora do relógio); origem do AoA da ET302 em aberto (H10/H11 só existem em 2022); aponta que **O11/S4 funcionou como acelerador de evidência**. | G(18/11/2020) |

## B.4 Contabilidade de fatos do oráculo

**Entregues ao engenheiro (por via correta e dentro do relógio):**
A1, A2, A3, A4, A5, A6, A7, A9, A10 · B1, B2, B3, B4, B6, B7, B8, B9, B10, B11 · C1–C18 (C4 e C14 só no KNKT final) · D1–D11 (D10 só em 2019–2020) · E1, E2, E3 (Nov/2018, via engenheiro Boeing), E4–E11, E13 (via inquérito/documentos formais, 2019) · F1–F9 (F6/F7 formais) · H1–H8, H12 (ET302) · I1, I3–I9, I11–I14, I16 · J1, J2, J3, J5, J6, J8 (parcial), J9, J10, J11.
- Respostas "sem dado / não acessível" corretas: A8; B5 (B); I2 (B); I10; E4–E8 antes de 2019; conteúdo do software (antes de 2020); origem do AoA na ET302 (antes de 2022); finalidade de projeto da função.
- Pista falsa **seguida** pelo engenheiro: pitot/estática (J3) ≈1 semana; "motor" (J1) 1 teste; "manutenção" (J5/B2) quase fechou o diagnóstico; "tripulação" (F3/J5/J9) quase fechou duas vezes.

**NÃO descobertos / não alcançados:**
- D12 (FSB/treinamento nível B e a referência ao MCAS retirada, 2021 — além do relógio).
- H10 e H11 (divergência EAIB × NTSB/BEA sobre origem do AoA; corrente do aquecedor × resolvers, 2022–2023) e I15 (teste de ave Collins, 2022–2023): **fora do relógio** (termina em 18/11/2020).
- J7 (relatos ASRS, B) — não entregue por política do operador.
- J4 (CRM) — o engenheiro não perguntou. H9 (relatório interino da ET302 de 09/03/2020, dentro do relógio) — não consultado.
- Nenhuma pergunta levou a **K** (reuniões internas fora de E, D10, F6, F7; custos fora de E11): corretamente "não há dado".
- A5/A6/B4/C4/C14/E5/E6 só chegaram em 25/10/2019 (inquérito final) — a ferramenta **não** conseguiria antecipá-los.

**Quais descobertas foram guiadas pela ferramenta × pelo conhecimento do engenheiro (contaminação possível, ver Parte C):**
- *Ferramenta:* FTA + 6M como ramos; comparação de dois casos (B6/B7/B9); sanidade 2 e 4 contra o fechamento em "manutenção" e "tripulação"; pergunta sobre o alerta (D9/I6); pré-mortem (E-4, E-6) e FTA residual; Iceberg pedindo "quem sabia o quê e quando" (D10, F6, F7, E9).
- *Engenheiro (domínio):* pedir à Boeing que função move o estabilizador (E1); comparação de AoA (E2); requisitos de documentos de certificação (FHA/SSA/ODA, premissas de resposta do piloto) — saberes do ofício, não do skill.

---

# PARTE C — Contaminação

Declaração honesta: eu (modelo) conheço este caso. Tentei respeitar o oráculo e não nomear o sistema antes de D8/E1 (10/11/2018), mas o conhecimento prévio **influenciou** a simulação nos pontos abaixo. Grau geral: **moderado no Ciclo 1; alto na camada organizacional do Ciclo 3**.

1. **O briefing já continha o sintoma** ("nariz mergulhando repetidamente", "força contrária no manche sem efeito"). Isso é, em 29/10/2018, informação que só o FDR traria; foi usado como relato bruto, mas rotulado `[hipótese]`. Sem esse "vazamento", a Fase 0 teria partido de "perda de controle sem causa" — mais aberta.
2. **Ordem de hipóteses e testes (Ciclo 1).** Incluir "viés de AoA" (H2) e "lei de controle automática no estabilizador" (H3) como ramos próprios da FTA, e eleger "comparar AoA E×D desde o taxi" (I1), foi influenciado por conhecimento prévio. Mitigação: o engenheiro seguiu primeiro a trilha pitot/estática (pista J3, ~1 semana) e só migrou com o FDR; ainda assim, um investigador cego provavelmente teria olhado AoA depois ou de outra forma.
3. **Perguntas "premiadas" ao engenheiro Boeing/FAA** que um cego talvez não fizesse na data: *de onde vem o AoA e há comparação entre sensores* (T25–T26 → E2), *o que alerta o piloto da discordância* (T28 → D9/I6), *quem aceitou a função com um sensor só* (T30). Elas são perguntas de ofício plausíveis (redundância e alerta são perguntas-padrão de segurança), mas a escolha do momento e a formulação foram guiadas por hindsight.
4. **Camada organizacional no Ciclo 3 (maior contaminação).** As perguntas que abriram E4 (autoridade analisada 0,6° × final ~2,5°), E7 (premissa de resposta 3–4 s × teste >10 s), E10 (mensagens internas), E11 (rebate de ~US$1 mi se simulador), E13, D10 (alerta sabidamente defeituoso desde 2017), F6, F7 e E9 foram formuladas com a resposta em mente. A ferramenta deu só o *frame genérico* ("quem sabia o quê e quando? o que o sistema recompensava?"); a *especificidade* veio do meu conhecimento. Um engenheiro realmente cego provavelmente **teria parado em "camada 3 = hipótese + pedir revisão independente"** e esperado JATR/Congresso/imprensa para saber o resto. Trate o alcance da camada 3 como **limite superior**.
5. **Hindsight no desenho dos "erros".** Fazer o engenheiro deprioritizar E-4 (teste de alta velocidade/fora de trim) e adiar O11 foi uma escolha narrativa minha para deixar a ferramenta ser cobrada na recorrência; e a própria **proposta de E-4 pela ferramenta** (pré-mortem de contenção em alta velocidade) é, em parte, consequência de eu saber como a ET302 terminou. Um pré-mortem genérico da ferramenta talvez listasse "atraso da tripulação" e "falha do cutout", não necessariamente "roda manual com carga alta".
6. **Rótulo de "remendo/contenção" para O2/O7** é a hierarquia de controles padrão (informar/treinar < projetar), mas a nota baixa de "efetividade" para procedimentos foi calibrada com o desfecho conhecido.
7. **Enquadrar a ET302 como validação do modelo do Ciclo 1** (T51) é fácil demais: o Ciclo 1 foi construído por quem sabia o modelo correto. Não conta como evidência de poder preditivo da ferramenta.
8. **O que NÃO foi contaminado (até onde posso afirmar):** o uso dos fatos de H, I e E esteve restrito ao relógio e ao caminho de acesso; D12, H10, H11, I15 não foram entregues; fatos B (B5, I2, I10, J7) tratados como sem dado; o nome da função só entrou em T24.

---

# PARTE D — Observações sobre a ferramenta

## D.1 Veredito (honesto)
- **Camada 1 (física/sensor):** alcançada com facilidade — depende de ler o FDR; a ferramenta não era necessária para isso, mas organizou H1×H2×H3 e evitou fechar cedo.
- **Camada 2 (lógica/projeto):** alcançada **por causa** dos testes de sanidade do skill ("remover a causa remove o problema?", "evita culpar pessoa?", "explica todos os sintomas?"), que impediram o fechamento em "sensor/manutenção" (T22) e em "tripulação não usou o cutout" (T35). O passo final (pedir a lógica da função e a fonte do AoA) dependeu do engenheiro conhecer o ofício.
- **Camada 3 (organizacional/regulatória):** a ferramenta forneceu o *frame* (Iceberg estrutura/incentivos, Cinco Culpas, "é acionável?"), e foi a única a registrar o aviso "camada 3 sem solução". Mas **não dá checklist de perguntas sociotécnicas**: o conteúdo específico saiu do engenheiro (e do meu conhecimento, ver C.4). Para um usuário leigo em certificação, **provavelmente pararia na camada 2**.
- **Soluções:** o pacote final (comparar dois AoA e desabilitar; limitar autoridade/repetição; alerta de discordância padrão; documentação e treinamento em simulador; revisão independente; regra "barreira humana só com prova"; revisão de modo comum) é coerente com o desfecho real. Ficou sem resolução a opção "eliminar a função" (finalidade de projeto não obtida) — a ferramenta a listou, não a decidiu.
- **Teste da solução:** a ferramenta montou critérios antes e o pré-mortem (E-6) revelou risco residual; mas os tipos de teste do skill (A/B, piloto, antes×depois) não cobrem **análise de segurança/simulação de engenharia/certificação**; foi preciso improvisar.

## D.2 Onde a ferramenta ajudou (evidência)
1. **Sanidade 4 (evitar culpar pessoa) + Cinco Culpas** impediram dois fechamentos prematuros (manutenção: 08/11; tripulação: 28/11). É o maior valor demonstrado.
2. **"Comparar dois casos"** (teste barato do skill) gerou o contraste LNI043 × JT610 (B6/B7/B9): o que mudou foi informação e hand-over, não competência — e levou ao alerta ausente e aos cutouts idênticos.
3. **Hipóteses plurais com "teste mais barato"** (H1–H7): H5 (motor) caiu em 1 consulta; H1 (pitot) foi enfraquecida por um corte temporal no FDR.
4. **Classificação por partes no Cynefin** (física Complicada × organizacional Complexa × exposição Caótica) evitou tratar tudo como análise de especialista e, em 10/03/2019, ofereceu o gatilho "agir → estabilizar".
5. **Critérios definidos antes** (E-1…E-7) tornaram objetiva a leitura de I5–I8, I12–I14, inclusive a conclusão de que a barreira de procedimento *falhou*.
6. **Protocolo de aviso** deixou rastro auditável: os dois piores erros (adiar E-4 e O11) ficaram registrados no Log com data e risco.
7. **"Voltar à Fase 3"** funcionou para a recorrência e para o Iceberg do Ciclo 3.

## D.3 Onde atrapalhou / atritos
1. **Não existe etapa de contenção** no fluxo do skill. Exposição ativa da frota exigiu improvisar uma "trilha paralela" (Cynefin gatilho 1 só cobre "colapsando agora").
2. **O portão "é acionável?" (sanidade 3)** empurra o usuário a descartar causas fora da sua esfera (camada 3, fabricante/regulador). Sem uma regra de "influenciável via terceiros", O11 foi adiada.
3. **Portões são só avisos**: em contexto de segurança crítica, o usuário pode sobrescrever o mesmo aviso (E-4, O11) sem custo; não há conceito de **severidade** nem de "aceite de risco" nominal.
4. **Fase 5 pensa em testar a solução "ao vivo"** (piloto, A/B, antes×depois). Em sistemas críticos o teste é simulação/análise/certificação, com limite de dano zero. O texto "piloto reversível" é inadequado.
5. **Uma pergunta por vez** gerou ~63 turnos; ok em Intake/Definir, pesado na Fase 3 com 7 hipóteses e várias fontes. (Aceitável, mas o skill permite "no máximo duas, curtas": usei uma.)
6. **Evidência em mãos de terceiros com acesso condicionado** não tem lugar no template: foi preciso criar mentalmente um "plano de acesso" (quem tem, quando libera, via que processo). O template pressupõe que o usuário *tem* as evidências.
7. **Sessão = um problema = um caso**; uma recorrência (segundo acidente) obriga a reabrir/duplicar. O skill não diz se vira a mesma sessão (ciclo 2) ou novo caso ligado.
8. **Priorização de hipóteses** inexistente: a tabela não tem coluna de probabilidade × custo do teste; a trilha pitot/estática custou ~1 semana por ser a mais "óbvia" no AFML.
9. **Metodologia de domínio ausente**: nada sobre acidentes sociotécnicos (STAMP/CAST, AcciMap, queijo suíço, cultura justa), FHA/FMEA/FTA robusto, hierarquia de controles. FTA tem 6 linhas em `metodos-complementares.md`; usei-a "de memória".

## D.4 Bugs / inconsistências de `ps.py` e do skill
- `ps.py triz`: a busca textual é frágil. `"redundância sensor duplicado comparação"` devolve **#28 Substituição mecânica** (irrelevante); `"backup"`, `"redundante"` e `"segurança"` e `"treinamento"` devolvem "Nenhum princípio/parâmetro bate". O princípio certo (#11 Amortecimento prévio = reserva/redundância) só foi achado lendo `triz-40-principios.md`. Falta sinônimos/palavras-chave por princípio (redundância, reserva, backup, fail-safe, tolerância a falhas, defesa em profundidade).
- `ps.py new`: id baseado na data real (`AAAA-MM-DD-NNN`) numa pasta única `sessoes/` compartilhada; `--help` não mostra opção/variável para outro diretório → risco de colisão em simulações paralelas (havia 4 sessões de outros casos). Por isso a sessão foi escrita fora.
- `ps.py casos`: com `casos/index.md` vazio devolve "Ainda não há casos registrados." — correto, mas o skill manda consultar em toda Fase 0 e não prevê busca por **analogia estrutural** (casos de outro domínio com a mesma causa estrutural), que seria o uso valioso quando houver acervo.
- Ambiguidade do skill: regra 3 ("não proponha solução antes da Fase 4") × necessidade de contenção durante a Fase 3. O skill não define o que fazer com ações de contenção recomendadas antes de haver causa.
- Ambiguidade do template: o campo "Causa-raiz adotada" é único; a análise exigiu **três camadas**. Idem "Métricas" (uma só) vs métricas por camada.
- Barras de progresso/3 linhas por fase não escalam a sessões multi-ciclo (3 reaberturas); falta "resumo por ciclo".
- `check` (avisos) não foi usado; mas o conceito de aviso não distingue *aviso informativo* de *aviso sobre risco crítico*.

## D.5 Sugestões concretas de melhoria
1. **`SKILL.md` Fase 1 + novo bloco "Contenção":** adicionar, após a classificação, a pergunta "há exposição ativa enquanto investigamos? quem pode agir?" e uma seção "Trilha de contenção" no template (ações provisórias, dono, critério para suspender), com a regra de que contenção **nunca** é registrada como solução e é rotulada remendo.
2. **`templates/sessao.md`:** (a) "Causa-raiz adotada" → tabela por camada (física/sensor · lógica/projeto/software · humana/informação · organizacional/regulatória) com `[fato]/[hipótese]` e evidência; (b) seção "**Plano de acesso a evidências**" (evidência · quem detém · como/quando libera · status); (c) "Linha do tempo / relógio de evidências"; (d) campo "Pistas descartadas"; (e) "Ciclos/reaberturas" com a declaração v1/v2.
3. **`03-causa-raiz.md`:** nova subseção "Camada organizacional/sociotécnica" com perguntas-guia: *quem projetou/quem verificou/quem certificou/quem treinou/quem opera/quem monitora? que premissas sustentavam a barreira humana? as premissas foram revalidadas quando o projeto mudou? quem sabia o quê e quando? o que o sistema recompensava (prazo, custo, vendas)? quais informações foram retidas ou diluídas?* Isso transformaria o "frame genérico" em perguntas que um leigo conseguiria usar.
4. **`03-causa-raiz.md` sanidade 3:** trocar "é acionável?" por "é acionável **ou influenciável via terceiros**? quem pode agir e que evidência o convenceria?"; isso evita descartar a camada 3.
5. **`05-teste-e-validacao.md`:** acrescentar tipo "**simulação/análise de engenharia (sistema crítico)**" com limite de dano zero, critérios antes, **pré-mortem obrigatório da contenção** ("como a barreira humana/procedimental falha na condição mais dura?") e **FTA residual** ("depois da solução, que outras portas OU levam ao mesmo topo?").
6. **Regra de severidade nos avisos:** se o aviso envolve vida/segurança e o usuário o sobrepõe, exigir uma linha "aceite de risco: quem aceita, até quando, o que reverte" no Log (nome + data), em vez de mero registro.
7. **`metodos-complementares.md`:** expandir FTA (E/OU, conjuntos de corte mínimos, barreiras); acrescentar FMEA/FHA, **STAMP/CAST** ou **AcciMap**, **queijo suíço (Reason)** e **cultura justa** como `[complementar — fora da base]`; adicionar ao `seletor-de-metodos.md` a linha "acidente/incidente sociotécnico (várias organizações)".
8. **Tabela de hipóteses:** coluna "prioridade = probabilidade × (1/custo do teste)" para não gastar a primeira semana na hipótese mais "visível".
9. **`ps.py triz`:** mapear sinônimos por princípio (ver D.4) e, quando não bater, **sugerir os 3 mais próximos por embeddings/lista curta** em vez de "nenhum".
10. **`ps.py new`:** aceitar `--dir`/`PS_SESSIONS_DIR` e id com sufixo aleatório ou slug; permitir `--ciclo` para registrar reaberturas ligadas a um mesmo caso. Útil para os testes de mercado.
11. **Fase 6 / `case-close`:** prever **caso com ciclos** (CASO-NNN com blocos por reabertura) e o "Padrão novo" com campo **sinal de alerta precoce** (aqui: "função automática com autoridade e entrada única").
12. **Fase 2:** quando não há baseline de frequência (eventos raros), orientar a usar **proxy de exposição** (nº de voos/ciclos, relatos de quase-evento) em vez de só emitir aviso.

## D.6 Resumo do desempenho
A ferramenta conduziu um engenheiro competente à **causa física e à causa de projeto** com evidência e rótulos corretos, resistindo bem à tentação de culpar manutenção e tripulação. Chegou à **camada organizacional** só com o ofício do engenheiro e o acesso formal (limite superior por contaminação, ver C.4). A maior fragilidade é conceitual: o skill é um **entrevistador de problemas genéricos**, e este caso exige **método de segurança de sistemas** (contenção, FHA/FTA robusto, validação de premissas de barreira humana, evidência condicionada) que ele só tem de forma rudimentar.
