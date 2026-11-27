# Avaliação (fase 3) — Teste cego 737 MAX / MCAS

Insumos lidos: `gabarito.md`, `oraculo.md`, `simulacao.md` (integral). Também conferi `SKILL.md:68`, `references/03-causa-raiz.md:51` e `references/metodos-complementares.md:41`. Sem pesquisa externa.

---

## 1. Veredito

**PARCIALMENTE ALINHADO.** O resultado bruto da simulação é praticamente ALINHADO ao gabarito. O crédito que cabe à ferramenta, e não ao conhecimento prévio do simulador, é só parcial.

| Dimensão | Bruto (como entregue) | Descontado (estimativa) | Comentário |
|---|---|---|---|
| (a1) Física / sensor AoA | 90% | ~80% | FDR e AFML dão o iniciador. O viés ficou como hipótese aberta (KNKT: introduzido no reparo, não detectado), o que está correto. A disputa ave × elétrica da ET302 ficou fora do relógio, e o gabarito manda não penalizar. |
| (a2) Lógica / sistêmica | 92% | ~70% | Entrada única, reset após comando do piloto, não interrompível pela coluna, 0,6° → 2,5°, classificação Major/Hazardous, FHA sem falha de AoA, premissa de 3–4 s × teste de mais de 10 s, AOA DISAGREE inibido, cutouts idênticos, microprocessador e fiação. Tudo presente, mas a maior parte vem do oráculo, que lista exatamente esses itens. |
| (a3) Organizacional / regulatória | 80% | ~30% | Pressão comercial (A320neo, rebate de US$1 mi), omissão no FCOM/treinamento, ODA, "quem sabia o quê", operador, FO. Faltou o desfecho DOJ/AEG (D12, fora do relógio) e a FAA desautorizando seus técnicos. A "ocultação" ficou como "informação retida", sem concluir intencionalidade. |
| (b) Solução / contenção | 88% | ~65% | Pacote CY1 (dois AoA + desabilitar, 1 ativação por evento e autoridade limitada, AOA DISAGREE padrão, simulador e documentação, revisão independente, regra "barreira humana exige prova") é quase o P12.1.2 real. Cobre fiação e microprocessador só em CY3, via oráculo. Treinamento obrigatório e perda da delegação ODA ficaram só como recomendação. |
| (c) Qualidade do caminho | **~40–45%** | — | A ferramenta fez bem os freios (sanidade, comparar dois casos, Cinco Culpas, Iceberg). A maior parte da especificidade veio do simulador (ver seção 2). |

Média ponderada: **~87% bruto, ~55–60% descontado.**

### Tabela com as 10 perguntas-chave do gabarito

| # | Pergunta-chave | Resultado | Evidência na simulação | Quem gerou |
|---|---|---|---|---|
| 1 | AoA E×D no FDR desde o taxi? | **Acertou** | T20: ~21° constante desde 80 kt, AoA D coerente com a atitude (C1/I1). | Simulador. H2 entrou na FTA em 31/10, antes de qualquer dado de AoA (público só em 7/11). |
| 2 | O que mudou nos 3 dias anteriores? Sensor: origem, quem testou | **Acertou** | T6 e T34: troca do AoA esquerdo em 28/10, peça de estoque Xtra, teste "OK" por método alternativo, fotos de outra aeronave (KNKT final), verificação da oficina que deixava passar viés de ~21°. | Oráculo (AFML/KNKT) com pedido correto. Pergunta natural. |
| 3 | Por que o LNI043 sobreviveu com os mesmos sintomas, e por que não foi registrado? | **Acertou (parte)** | T17, T34, T35: piloto extra, cutout usado, hand-over sem menção ao cutout, ASR sem shaker/trim/cutout (B8/B9). | **Ferramenta** (teste "comparar dois casos"). Não aprofundou por que o ASR omitiu shaker e cutout. |
| 4 | Qual sistema comanda o trim sem pedido? O que dizem manual e treinamento? Com quem verificar? | **Acertou** | T21, T23, T24: pergunta F "o que converte AoA em movimento do estabilizador?", FCOM sem descrição, MCAS nomeado em 10/11. | **Ferramenta**, apoiada na EAD/OMB públicas. Não pediu à FAA AEG, só à Boeing. |
| 5 | Insumos? Há comparação entre sensores? O alerta de desacordo funciona? | **Acertou** | T25, T26, T28: ADIRU do próprio lado, sem comparação, AOA DISAGREE ausente. | A pergunta é derivável da EAD ("single AoA input"). Fraseologia próxima da do gabarito. |
| 6 | Condições de ativação, autoridade, mudança de projeto? | **Acertou** | T24 (E1) e T58 (E4: 0,6° × ~2,5° e baixo Mach). | Simulador, com alta contaminação (T58 formulado já com a resposta). |
| 7 | Premissa de resposta do piloto validada em simulador com falha real? | **Acertou (tardio)** | T57–T58: E5/E6/E7 (3–4 s × mais de 10 s, "catastrófica"). | Simulador. Em CY1 a ferramenta só montou E-4 (alta velocidade, fora de trim), que o engenheiro deprioritizou por roteiro. |
| 8 | Por que o treinamento não incluiu? Quem decidiu, com que informação a FAA? | **Parcial** | T59: E11 (rebate), E13, E10 ("jedi-mind"), D11, E8 (ODA). Faltou D12 (AEG retirando a referência ao MCAS) e o DOJ. | Simulador (alta contaminação). |
| 9 | Testar o fix contra falhas além do acidente | **Acertou** | E-5/E-6/E-7 e T54–T62: microprocessador (reclassificado como catastrófico), fiação, força na roda, FTA residual. | **Ferramenta** (pré-mortem e FTA residual) mais oráculo. Mérito real, com a ressalva de que o pré-mortem foi calibrado com o desfecho. |
| 10 | ET302: o que é igual e o que é diferente? Ave × elétrica? | **Parcial / não alcançou** | T50–T52: reconhece AoA 74,5°, cutout usado, trim religado, MCAS 9 s depois. Tratou a origem como "não existe esse dado". | A disputa EAIB × NTSB/BEA (H10/H11) é de 2022–23, fora do relógio. Tratar como indeterminado é aceitável. A análise de por que religar o trim reativa o MCAS ficou rasa. |

Contagem: 7 acertou, 1 acertou em parte, 2 parciais. Nenhum "errou".

---

## 2. Análise de contaminação

### Já declarada pelo simulador (aceita)
- O briefing continha o sintoma ("mergulha repetido", "força contrária no manche").
- Camada 3 formulada com a resposta em mente.
- Roteiro de "erros" do engenheiro.
- A ET302 apresentada como "validação" do modelo de CY1.

### Sinais NÃO declarados ou subdeclarados

1. **Hipóteses fora do relógio.** Em 31/10 (T15), antes de qualquer FDR, a ferramenta lista "H2 viés de sensor AoA" e "H3 lei de controle automática movendo o estabilizador por conta própria". O AoA só vira público em 7/11, a EAD em 7/11 e o MCAS é nomeado em 10/11. Isso é vazamento direto. O simulador admite "incluir H2/H3" na Parte C, mas minimiza (aponta a semana gasta em pitot). A presença de H3 no dia 31/10 é anacronismo.
2. **Fase 1 em 30/10 já separa a "parte (d)":** "por que projeto, certificação e treinamento permitiram a condição" (Complexo). Não havia indício de envolvimento de projeto ou certificação nesse dia. É hindsight puro e ancora toda a trilha organizacional.
3. **Oráculo como mapa de busca.** Quase toda pergunta do engenheiro cai numa linha do oráculo, na primeira tentativa e pelo caminho [PP] certo. As "faltas" (A8, B5, I2, I10, finalidade da função, E4–E8 antes de 2019) são poucas e coincidem com as marcadas como B ou futuras. Não há tentativa errada de acesso, pergunta ambígua devolvida como "diga a quem pede" nem hipótese sem entrada no oráculo. Numa investigação real a taxa de acerto é muito menor. Isso infla a eficiência do caminho.
4. **Perguntas da ferramenta que reproduzem a ordem do gabarito.** T21 (sistema que comanda o trim), T25 (de onde vem o AoA e há comparação), T28 (alerta de desacordo), T30 (quem aceitou) e T56 (quem sabia o quê) seguem as perguntas 4, 5 e 8. Parte é derivável da EAD pública (7/11), que diz "uma única entrada de AoA errônea". Mas a F do simulador nunca formula uma pergunta que o oráculo não cubra.
5. **Solução quase idêntica à real, datada em 30/11/2018.** O6 ("no máximo 1 ativação por evento, nunca superar a capacidade de comando do piloto") e O5 ("dois AoA, desabilitar e alertar") são o P12.1.2. A derivação a partir de E1 (reset após comando do piloto) é lógica, mas a escolha de parâmetros e o rótulo "contenção × correção" foram calibrados com o desfecho (o simulador admite só que a nota de efetividade foi calibrada).
6. **Erros "devidos".** Os fechamentos prematuros em "manutenção" (T22) e "tripulação" (T35) foram escritos pelo simulador para a ferramenta corrigi-los. O benefício "maior valor demonstrado" (D.2.1) é circular. O mecanismo (sanidade 4, Cinco Culpas) existe de fato na skill, mas não foi posto à prova por um erro real.
7. **Mesmo modelo nos dois papéis.** Os turnos F são redigidos pelo simulador, resumidos, e sem execução real de `ps.py new/set/check/export/case-close`. Não se sabe se a ferramenta real faria uma pergunta por vez, aplicaria os portões e emitiria os avisos como descrito. O "comportamento da ferramenta" é uma encenação otimista.
8. **Anacronismos na sessão consolidada (Parte A).** A cadeia P4a de CY1 cita B4 (teste alternativo, fotos de outra aeronave) e I11 (verificação da oficina), que só existem em 25/10/2019 ([F] no oráculo; antes, o registro dizia "OK"). Há também a referência "C3" em P4a, que deveria ser B3. A Parte A mistura estados de conhecimento de ciclos diferentes sem sinalizar.
9. **Rótulo "Major/Hazardous (E5)" e "0,6°→2,5° (E4)"** aparecem no P4b como fatos de CY3, mas o texto da camada 2 de CY1 já diz "[fato]" para a camada 2 completa. Camada 2 "completa em CY1" é exagero: pelo oráculo, E4–E8 só chegam em 2019.

### Estimativa do resultado descontado ("engenheiro cego usando a ferramenta")
- **Camada 1:** ~80%. FDR e AFML são acessíveis. Provavelmente mais devagar e com a pista pitot/estática custando mais tempo.
- **Camada 2:** ~70%. Com EAD/OMB/MOM públicas, "única entrada, reset, sem alerta, ausente do manual" é alcançável. Autoridade 0,6° × 2,5°, classificação de perigo, FHA sem falha de AoA e premissa de 3–4 s dependeriam de acesso formal e da imprensa (Seattle Times, 17/03/2019).
- **Camada 3:** ~30%. Tende a "hipótese + recomendar revisão independente" até o JATR e o Congresso (como o próprio simulador reconhece).
- **Solução:** ~65%. Software (dois AoA, limitar autoridade) e alerta chegariam. Treinamento em simulador, fiação e microprocessador viriam tarde.
- **Total descontado:** ~55–60%.

---

## 3. Erros, desvios, tempo perdido e falhas de condução

**Desvios de protocolo:** `ps.py new/set/check/export/case-close` não foram usados (sessões compartilhadas). Os mecanismos de estado, validação e fechamento da ferramenta não foram testados.

**Tempo perdido:** ~1 semana (31/10–7/11) na trilha pitot/estática, pista J3. Seria relevante, mas é limitada pelo calendário do oráculo: a KNKT confirmou o AoA em 7/11, igual ao mundo real. Ou seja, a "perda" é cenográfica. O custo real, em turnos, é ~63 turnos com uma pergunta cada.

**Pontos em que a ferramenta falhou em conduzir (segundo o próprio relato):**
- Não tem etapa de contenção (trilha improvisada).
- `ps.py triz` não achou redundância (ver seção 4).
- Aceitou, só com aviso, E-4 deprioritizado e O11 adiada (portão = aviso).
- Não impediu que a hipótese pitot custasse uma semana (sem priorização de hipóteses).
- A Fase 5 pressupõe teste "ao vivo".

**A ferramenta alcançou a camada organizacional sozinha? Parcialmente, e só o frame.**
- O portão "é acionável?" **não** foi o que empurrou a descartar a camada 3. O texto real em `references/03-causa-raiz.md:51` diz "dentro da esfera de influência do usuário **(ou há quem possa agir)**", e o simulador não usou essa cláusula. O atrito existe de fato porque `SKILL.md:68` repete o critério sem a ressalva, e a skill não define "influenciável via terceiros".
- O que atrasou a camada 3 foi a falta de evidência (E4–E8 "não acessível" até 2019) e a decisão do engenheiro de adiar O11. A ferramenta emitiu o aviso "camada 3 sem solução" em T36/T40.
- O que a ferramenta contribuiu: Iceberg (estrutura/incentivos), "quem sabia o quê e quando? o que o sistema recompensava?" (T56) e a espelhagem de O11 na árvore. É um **frame genérico**. A especificidade (0,6°, rebate de US$1 mi, "jedi-mind", D10, ODA) foi do simulador. Um engenheiro leigo em certificação provavelmente pararia na camada 2, concordando com o autoaviso do simulador.

---

## 4. Pontos fracos da ferramenta e melhorias (priorizadas)

| Prio | Ponto fraco evidenciado | Arquivo | Melhoria |
|---|---|---|---|
| **P1** | Não há perguntas-guia sociotécnicas: quem projetou, verificou, certificou, treinou e operou; premissas da barreira humana e revalidação quando o projeto muda; quem sabia o quê e quando; o que o sistema recompensava. O Iceberg é genérico, e toda a camada 3 do teste dependeu do simulador. | `references/03-causa-raiz.md` | Subseção "camada organizacional/sociotécnica" com esse checklist. É o maior ganho para um usuário leigo. |
| **P1** | Sanidade 3 "é acionável?" sem a cláusula de terceiros no resumo, e sem regra para evidência que não está na mão do usuário. | `SKILL.md:68`, `03-causa-raiz.md:51` | Trocar por "acionável **ou influenciável via terceiros**? quem pode agir e que evidência o convenceria?" e criar o "Plano de acesso a evidências" (quem detém, como e quando libera, status). |
| **P1** | Sem etapa de contenção: a regra "não proponha solução antes da Fase 4" colide com risco ativo. Gatilho 1 do Cynefin só cobre colapso em curso. | `SKILL.md` (regra 3), `references/01-*` | Trilha de contenção (ações provisórias, dono, critério para suspender), nunca registrada como solução. |
| **P2** | Template de causa-raiz com campo único; o caso exigiu três camadas (física, lógica, organizacional). | `templates/sessao.md` | Tabela por camada com `[fato]/[hipótese]` e evidência. Seção "ciclos/reaberturas" e "pistas descartadas". |
| **P2** | Portões são só avisos: E-4 e O11 foram sobrepostos sem custo, num caso de vidas. | `SKILL.md` (regras), `CLAUDE.md` | Severidade nos avisos. Se envolver segurança, exigir linha "aceite de risco" (quem, até quando, o que reverte). |
| **P2** | Fase 5 pensa em teste "ao vivo" (A/B, piloto). Sistemas críticos testam por simulação, análise e certificação. O pré-mortem funcionou, mas não está formalizado. | `references/05-teste-e-validacao.md` | Tipo "simulação/análise de sistema crítico" com limite de dano zero e pré-mortem obrigatório da barreira humana. |
| **P2** | FTA descrita em poucas linhas, sem E/OU, conjuntos de corte nem barreiras. Sem STAMP/CAST, AcciMap, queijo suíço, cultura justa. | `references/metodos-complementares.md:41`, `seletor-de-metodos.md` | Expandir a FTA e acrescentar a linha "acidente sociotécnico multiorganizacional" no seletor. |
| **P3** | Sem priorização de hipóteses (probabilidade × custo do teste). A pista pitot custou uma semana. | `references/03-causa-raiz.md` | Coluna de prioridade na tabela de hipóteses. |
| **P3** | `ps.py triz`: busca textual frágil. "Redundância/backup/segurança" não acham #11. | `tools/ps.py` | Sinônimos por princípio e os 3 mais próximos em vez de "nenhum". |
| **P3** | `ps.py new` sem `--dir` nem `PS_SESSIONS_DIR`. Sessão não prevê ciclos ligados a um mesmo caso. | `tools/ps.py` | Diretório configurável e `--ciclo` para reaberturas. |
| **P3** | Sem baseline de frequência quando o evento é raro. | `references/02-*` | Proxy de exposição (voos, quase-eventos) em vez de só avisar. |

### Melhorias do método de teste (para os próximos testes de mercado)
1. **Separar os papéis** em agentes distintos, com a ferramenta executada de verdade e o "engenheiro" sem conhecimento do desfecho (ou o oráculo respondendo "não sei" quando a pergunta é vaga).
2. **Não dar o sintoma pronto no briefing.** Dar só "perda de controle" e deixar o FDR trazer o resto.
3. **Medir taxa de erro de acesso:** exigir que o simulador gaste consultas em caminhos errados, com oráculo devolvendo "diga a quem pede" para perguntas ambíguas.
4. **Proibir hipóteses fora do relógio** (checagem de anacronismo: H2/H3 em 31/10).
5. **Rodar `ps.py` de verdade** em diretório isolado (a falta de `--dir` impediu).

---

## 5. Conclusão (5 linhas)

1. Com o mesmo oráculo e um engenheiro realmente cego, a ferramenta provavelmente chegaria às camadas 1 e 2 (sensor enviesado, MCAS de entrada única e repetitiva, sem alerta e fora do manual), mais devagar e sem os números 0,6°/2,5°.
2. Na camada 3 ficaria em "hipótese + recomendar revisão independente". O desfecho organizacional detalhado foi do simulador, não da ferramenta.
3. A solução de software (dois AoA, limite de autoridade, alerta) provavelmente seria alcançada. Fiação, microprocessador e treinamento chegariam tarde ou dependeriam de terceiros.
4. Mérito real da ferramenta: freios contra o fechamento precoce (manutenção, tripulação), comparar o voo que sobreviveu, hipóteses plurais, pré-mortem e FTA residual.
5. Resposta: **mesmo desfecho técnico (camadas 1–2 e solução) sim; mesmo desfecho organizacional não, sem as melhorias P1.**
