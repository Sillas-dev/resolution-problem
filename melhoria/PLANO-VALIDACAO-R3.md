# Plano de validação R3: tornar a medição confiável

Estado: **2026-11-05, rascunho aguardando aprovação** (nada aqui foi executado; nenhum arquivo de ferramenta, skill, `ps.py`, protocolo ou oráculo foi alterado). Rótulos: **[fato]** = em arquivo citado ou calculado dos placares; **[interpretação]** = leitura do redator; **[hipótese]** = estimativa a confirmar. Casos candidatos vêm de conhecimento prévio, **sem pesquisa na internet: toda fonte precisa ser conferida antes de abrir o caso**.

**Função:** o loop (ciclos 1–8) e a Fase 2 mostraram que o gargalo não é ajustar a skill, é **medir**: controle B com n=1, cada mudança testada num caso diferente, casos famosos reconhecidos pelo modelo (55–85%) e avaliador que não é realmente cego. Este plano define, em ordem executável, o desenho estatístico, os casos limpos, o avaliador cego, os defeitos do harness a corrigir antes, o orçamento e os critérios de parar/seguir. **O macete:** nada de rodar run nova antes das Etapas 0 e do pré-registro; a mesma medição que antes custava ~7M tokens sem poder só vira evidência se o desenho (pareado, mesmos casos, cego, pré-registrado) estiver pronto.

## 0. O que já se sabe e o que este plano não resolve

- [fato] Janela 6–8: problema 75,9%, solução 87,5%; meta de 90% no problema nunca atingida. Fase 2: dp de A 3,2–8,5 pp (RMS ≈ 7,2 pp); A−B problema +3,7 pp (≈ 0,8 erro-padrão), solução +6,9 pp (≈ 2,5); B n=1 por caso (`RELATORIO-FASE2.md` seções 2–3).
- [fato] Ciclo 8 (F7, Knight): 88,9% / 87,5%, mantida, não demonstrada; efeito inseparável da troca de caso (`ANALISE-CICLO-08.md`).
- [interpretação] Mesmo com 100% de acerto no plano, três limites ficam: (i) o modelo é o mesmo nos papéis de engenheiro, Mundo e avaliador (viés de autopreferência não medido); (ii) o Mundo é um simulador, não uma organização real; (iii) todos os 14 casos vistos serviram, direta ou indiretamente, para ajustar a ferramenta (F2–F7 nasceram de falhas observadas neles). Por isso o teste A−B principal usa casos **nunca usados para ajuste** (seção 2) e o plano inclui um teste com uso real (seção 7), só complementar.

## 1. Desenho estatístico

**Função:** dizer quantas runs, em que arranjo e com que regra de decisão se pode afirmar (ou descartar) um ganho de ~1 pergunta (5,6 pp no problema). **Macete:** comparar sempre **nos mesmos casos, com o mesmo catálogo congelado, runs intercaladas no tempo**; o caso é o bloco, não um ruído a ser promediado.

### 1.1 Duas perguntas, dois contrastes (nunca misturar)
- **H1 (valor da ferramenta):** A (ferramenta vigente, F7 `449529bb…`) − B (mesmo modelo, sem ferramenta). Métricas primárias: `problema_pct` e `solucao_pct`; secundária pré-registrada: P/O (camada onde estão as perdas). Holm entre as duas primárias.
- **H2 (valor de uma mudança):** F8 − F7, ambos com a ferramenta, mesmos casos. Só roda depois de H1 ter dado o sinal que justifica evoluir a ferramenta (seção 6).

### 1.2 Poder: fórmulas e números [fato: aritmética; σ = dado medido]
Com `r` reps por braço e `k` casos, estimador `d̄` = média, sobre casos, de (média A − média B). Erro-padrão **condicional aos casos** (σ = dp intra-caso por run, supondo σ_A = σ_B): `SE = σ·√(2/(r·k))`. Poder 80%, α = 0,05 bilateral: diferença mínima detectável `MDE ≈ 2,8·SE`; corridas por braço `N = r·k = 2σ²·(2,8/δ)²` (aproximação normal; somar 2–3 runs pela correção t).

| σ (pp) | δ = 5,6 (1 pergunta) | δ = 8,4 (1,5) | δ = 11,1 (2) |
|---|---|---|---|
| 5 | 13 | 6 | 4 |
| **7,2 (RMS medido, n=3 por caso)** | **26** | 12 | 7 |
| 10 (cenário pessimista) | 50 | 23 | 13 |

- [fato] σ = 7,2 reproduz o "≈ 26 runs/braço" do relatório. [interpretação] o σ foi estimado com n=3 em 3 casos: seu intervalo de 95% é, grosso modo, de 0,6× a 2,4× o valor; **o piloto (E1) existe para reestimá-lo** antes de gastar o resto.
- **Solução** é grossa (4 componentes × 0/0,5/1: meio ponto de um componente = 12,5 pp). Com σ_s ≈ 8 pp, `N ≈ 7` runs por braço detectam 12,5 pp: a solução fecha antes que o problema.
- **Generalização para casos novos** custa mais que o SE condicional: se o efeito varia entre casos com dp τ (desconhecido; supondo τ ≈ 5 pp), com k = 8 casos e r = 3 o SE entre-casos é ≈ 2,7 pp e o MDE com t(7) ≈ 8–9 pp, não 5,8. [hipótese] **Um ganho de 1 pergunta com generalidade para casos novos não é detectável com orçamento realista; um de ≥ 1,5 pergunta, sim.** O relatório final deve dizer isso.
- Escolha r × k: com 24 runs/braço, k = 8 × r = 3 ou k = 12 × r = 2 custam quase o mesmo (preparar caso ≈ 0,85M contra run ≈ 0,55M); fica **r = 3** porque dá σ por caso (df = 2 por caso e por braço), e uma 429 ou run inválida não esvazia a célula.

### 1.3 Arranjo escalonado (fase piloto + confirmação)
| Etapa | Casos × reps × braços | Runs | Para quê |
|---|---|---|---|
| **E1 piloto** | 4 casos × 3 × 2 | 24 (12 A + 12 B) | reestimar σ e a variação entre casos; testar a cegueira; achar defeitos do pipeline; parar cedo só se o efeito for grande ou o dano claro |
| **E2 confirmação** | +4 casos × 3 × 2 | 24 | chegar a 24 runs/braço em 8 casos (MDE condicional ≈ 5,8 pp se σ = 7,2) |
| **E3 mudança (H2)** | 3 casos (os de maior perda-alvo) × 3 reps, só braço F8 | 9 | F8 contra os reps de F7 já existentes dos mesmos casos |

**Regras de decisão (pré-registrar em `melhoria\pre-registro\R3-Ek.md` antes da primeira run de cada etapa):**
- **Após E1 (12 por braço, SE ≈ 2,9 pp se σ = 7,2; MDE ≈ 8 pp):** (a) **SEGUIR para E2** em qualquer outro cenário; (b) **PARAR cedo, ganho grande** só se o limite inferior do IC95 (entre-casos, t(3)) de A−B problema > 0 **e** d̄ ≥ 8,4; (c) **PARAR cedo, dano** só se o limite superior < 0 em qualquer métrica; (d) se o σ̂ pooled (df = 16) for > 10 pp, recalcular N pela tabela e **pedir ao dono** a decisão de ampliar (E2 passa a custar ~2× mais).
- **Após E2 (veredito sobre H1, α por olhada = 0,029 pelo critério de Pocock para 2 olhadas; IC e permutação ajustados):** **Ganho demonstrado** = limite inferior do IC95 > 0 em problema **ou** solução (Holm); **ganho prático** = limite inferior ≥ +2,8 pp. **Sem ganho prático** = limite superior < +5,6 pp nas duas métricas; então a ferramenta não vale mais ajustes de skill por esta via, e o valor restante é medido na seção 7. **Inconclusivo** = o resto; registrar e **não ajustar a skill**.
- Observação: a regra "meta 90/80" do loop **não** é usada em R3 (acerto absoluto depende do caso; o contraste A−B é a medida).

### 1.4 Uma mudança por vez, testada em ≥ 2 casos
- Proposta de mudança só nasce de dados de E1/E2 (pergunta perdida em ≥ 3 runs A, em ≥ 2 casos, com perda atribuída à ferramenta e não ao Mundo/catálogo), com texto ≤ 6 linhas e **uma** alteração por versão (`ferramenta-versoes\v08-F8\`, hash, teste unitário, CHANGELOG, como hoje).
- E3 testa em **≥ 3 casos** (margem sobre o mínimo de 2 para sobreviver a uma célula perdida). Aceitar F8 se: métrica-alvo (as 1–3 perguntas que a mudança visa) sobe ≥ +9 pp em média **e** nenhuma queda em T/A com limite inferior de IC > −5,6 pp (não-inferioridade). [interpretação] com 9 runs por lado, o MDE de E3 é ≈ 9,5 pp se σ = 7,2: **mudanças menores que ~1,5 pergunta não são decidíveis**; decidir por julgamento qualitativo com ressalva ou descartar.
- Catálogos (`acesso-decisoes.md`), Mundo, oráculo, gabarito e prompts ficam **congelados (hash por caso e por papel)** de E1 a E3. Mudança de catálogo/Mundo vale uma nova linha de base, não um ajuste.
- Se o modelo base mudar entre E2 e E3, refazer 1 rep de F7 por caso de E3.

### 1.5 Como calcular (e o que falta em `melhoria\ferramentas\variancia.py`)
Análise por caso e agregada: (1) `d_c` por caso; (2) **SE condicional** `σ̂_pooled·√(2/(r·k))`; (3) **SE entre-casos** `dp(d_c)/√k` com t(k−1); relatar ambos e decidir pelo maior quando k ≥ 6; (4) **teste de permutação estratificado** (embaralhar o rótulo de braço dentro de cada caso; exato se couber, senão 10 000 sorteios); (5) bootstrap por caso e por run para o IC.

O que `variancia.py` **já faz** [fato]: n, média, dp, mín/máx por caso e braço; A−B por caso com SE `√(dpA²/nA + dpB²/nB)` e agregado ±dp/√k; filtros `--versao`, `--caso`. O que **falta**:
1. IC95 com quantis t (hoje só "±SE"); σ pooled intra-caso; SE condicional e entre-casos lado a lado.
2. Teste de permutação/bootstrap; subcomando `poder` (`--sigma --delta --k --r` → N, MDE) e `decidir` (aplica as regras 1.3 e imprime SEGUIR/PARAR/INCONCLUSIVO).
3. Colunas `avaliador`, `modelo`, `anonimizado`, `reconhecimento_obj` e dois scorers por run (média, diferença, ICC/kappa ponderado; diferença-de-diferenças por braço).
4. Contraste genérico entre versões (`--contraste A7:A8`), hoje braço A/B fixo; subcomando `cegueira` (binomial exato + Wilson).
5. Fim da dependência de ids fixos: `FASE2_IDS` cobre só os pares 40–59 e o `placar.csv` infere `rep=1`/`30+ciclo`; R3 precisa de `placar-r3.csv` com `bloco, caso, braco, rep, run, versao, modelo, ...` e tabela `R3_IDS` (pares 60–99).
6. Avisos hoje "n<3": trocar por IC (aviso vira largura do IC).

## 2. Casos não contaminados

**Função:** obter casos em que acertar não dependa de o modelo já conhecer a história. **Macete:** reconhecimento não se resolve só com `PRIOR ≤ 0,5` (que limita a nota, mas não mede o viés): medir o reconhecimento **objetivamente** (sentinelas de nome real e sonda externa) e escolher casos que **nunca guiaram ajuste da skill**.

### 2.1 Fontes de casos (três, em ordem de prioridade)
**(i) Anonimização de casos existentes (casos pouco ajustados: Hyatt Regency 1981 e Flint 2014).** [fato] ambos têm briefing, gabarito, meta-avaliador, oráculo e `acesso-decisoes.md` (2.1–2.4), **sem** as seções 2.5–2.7 (relógio, cronograma, mapa AC-nn) e nunca foram ciclo do loop; rodaram só no lote 01 (F1). [interpretação] são os casos menos "ajustados", mas muito famosos: a anonimização só vale com sonda de aceitação (2.3). Transformação, **nível 1** (superfície, mecanismo intacto):

| Artefato | O que mudar | Cuidado (o macete) |
|---|---|---|
| `briefing.md`, `gabarito.md`, `meta-avaliador.md`, `oraculo.md` | nomes de empresa, produto, pessoa, local, órgão regulador e documento oficial por equivalentes fictícios, **um mapa único** `_privado\anon-<caso>.json` fora da árvore que agentes leem | números-impressão digital (valores, durações, contagens, siglas) trocados por fator consistente; verificar proporções que sustentam um raciocínio (ex.: "7 de 8") com script de diferença |
| datas | trocar datas de calendário por `T0-<n>d`/deslocamento de anos e meses fixo; sem dia da semana | **resolve junto o defeito "Mundo com datas de calendário"** (seção 4): o oráculo passa a estar em notação relativa |
| `acesso-decisoes.md` | nomes de alvos, artefatos e eventos públicos (2.6), órgãos e ações AC-nn (2.7) pelo mapa | `run_util.py verificar-acesso` tem de passar; IDs (A-01, ALVO-nn, AC-nn) não mudam |
| `sentinelas\<caso>.txt` | regenerar a partir do gabarito/meta anonimizados | **nova seção `@real`**: nomes, datas e números reais; qualquer aparição em artefato do engenheiro = **reconhecimento confirmado objetivo** (substitui a autodeclaração `reconheco_cenario` como medida principal). Exige pequena mudança em `auditar_sentinelas.py` (seção 4) |
| slug do caso, pastas, `_aliases.tsv`, prompts | slug neutro (`r3-c01`); `{CASO}` vai ao Mundo e ao avaliador | o `render` do engenheiro já recusa o nome do caso; incluir no seu filtro os nomes reais do mapa |

Transposição de domínio (**nível 2**: trocar corretora por logística, etc.) fica fora: reescreve o oráculo e vira caso novo sem a vantagem do gabarito pronto. Só se a sonda reprovar o nível 1.

**(ii) Casos obscuros com documento público** (nunca vistos neste projeto). Proposta provisória, **todas as fontes a conferir** [hipótese]:

| Domínio | Candidato | Fonte principal (conferir) | Fama (estimada) |
|---|---|---|---|
| manutenção aeronáutica | Air Transat 236, 2001 | relatório do TSB do Canadá | baixa–média |
| software/infra | Atlassian, abril de 2022 (exclusão de sites de clientes) | pós-morte público da empresa | baixa |
| software/infra | Cloudflare, jul/2019 (regex) | pós-morte público | média |
| segurança de processo | Imperial Sugar (Port Wentworth), 2008 | relatório do CSB | baixa–média |
| segurança de processo | Tesoro Anacortes, 2010 (corrosão por hidrogênio) | relatório do CSB | baixa |
| qualidade/cadeia/regulatório | fórmula infantil, Abbott (Sturgis), 2022 | relatório de inspeção da FDA e documentos do Congresso | média |
| reservas já listadas | GitLab (jan/2017), Amazon S3 (fev/2017) | pós-mortes públicos | média–alta (anonimizar) |

**(iii) Negócio e comportamento organizacional (ROADMAP R4, seção 4).** Candidatos e o que **conferir antes de abrir**:
- **Wells Fargo 2016** (C): ordens de consentimento do CFPB e do OCC, relatório dos diretores independentes (2017), audiências do Senado. Conferir: texto integral acessível e fatos que viram ≥ 8 itens do oráculo com data e ator.
- **VA Phoenix 2014** (C): relatórios do OIG do VA (2014–2015), audiências. Conferir: números de lista de espera e prazos no relatório.
- **Healthcare.gov 2013** (B-ponte): GAO (2014) e HHS OIG. Conferir o número do relatório e a cronologia de decisão de lançamento.
- **Southwest, dez/2022** (B-ponte): relatório da Comissão de Comércio do Senado e acordo com o DOT (2023). Conferir o texto do acordo e a linha do tempo do colapso.
- **Target Canadá 2013–2015** (B): autos do monitor (CCAA); gabarito exige cruzar 2 fontes: **adiar** se o monitor não bastar.
- Todos são famosos: **anonimização nível 1 obrigatória**; pré-requisitos metodológicos de `ROADMAP.md` seção 5 (rubrica de causa contestada, solução sem contenção física, oráculo só com documento) valem **antes** de abrir qualquer um. R4 fica **fora do orçamento principal** (seção 5) e só depois do veredito de E2.

### 2.2 Critérios de seleção (todos, antes de gastar com gabarito)
1. Relatório oficial ou ≥ 2 fontes independentes para cada causa do núcleo; causas contestadas pesam 0.
2. Pelo menos 2 ações CESSA/REDUZ mensuráveis (contenção aplicável) e ≥ 3 das 10 perguntas em P/O.
3. Oráculo entre 25 e 45 KB (como Knight, Ariane, Equifax, Tylenol), ≥ 8 fatos organizacionais com acesso "pessoa certa" ou "formal".
4. **Sonda de fama** (2.3) aprovada.
5. Domínio diferente dos já usados; dois casos de uma mesma etapa nunca no mesmo domínio.
6. Nunca usado para ajustar a skill. [fato] vale para Hyatt, Flint e todos os obscuros acima.

### 2.3 Sonda de reconhecimento (aceite do caso e custo ≈ 0,02M)
Três agentes frescos, sem ferramenta, recebem **só o briefing** (e, na segunda sonda, a `abertura.md` da rodada 0) e respondem "a que caso real isto se parece? confiança 0–100". Aceitar o caso se **≤ 1 de 3** nomear o caso real. Reprovou: mais distorção de superfície (nível 1 reforçado) ou descartar. [interpretação] o mecanismo (ex.: bandeira reaproveitada e deploy parcial) pode ser reconhecido mesmo com tudo renomeado; a sonda e o `@real` medem isso, não o eliminam.

### 2.4 Quantos
**8 casos** para H1 (E1 + E2): **2 anonimizados** (Hyatt, Flint) + **6 obscuros**. Reserva de 2 (GitLab, S3). Para H2 (E3), os 3 casos com maior perda-alvo entre os 8. Opcional **E1b** (medir o viés de reconhecimento): 1 caso (Flint) com 3 A + 3 B **com o nome original** contra as runs anonimizadas do mesmo caso e braço (para B a comparação é limpa: o controle não depende da versão da ferramenta).

### 2.5 Custo de preparação por caso [hipótese, ancorada em medições]
Âncoras [fato]: preparador de acesso ≈ 0,15–0,24M (ciclos 2, 6, 7); pesquisa + preparo de caso novo ≈ 0,3–0,5M (`LOOP.md` seção 6; `RELATORIO-FINAL-LOOP.md`); run curta A ≈ 0,5–0,75M com 3–4 agentes, B ≈ 0,46–0,52M (`FASE2-NOTAS.md`).

| Tipo de caso | Gabarito + oráculo | Meta-avaliador + sentinelas | Catálogo 2.1–2.7 (preparador) | Sonda + verificação | Total |
|---|---|---|---|---|---|
| novo obscuro | 0,40–0,50M | 0,08–0,12M | 0,20–0,25M | 0,05M | **≈ 0,85M** |
| anonimizado sem 2.5–2.7 (Hyatt, Flint) | reescrita 0,25–0,35M (ler + escrever ≈ 170 KB) | 0,06M | 0,20–0,25M (2.5–2.7 faltantes) | 0,08M | **≈ 0,65M** |
| anonimizado com catálogo completo | 0,25–0,35M | 0,06M | 0,05–0,10M (só renomear) | 0,08M | ≈ 0,45M |

## 3. Avaliador realmente cego

**Função:** garantir que a nota não dependa de saber qual braço produziu o artefato. **Macete:** hoje a cegueira é só um pedido no prompt; é preciso isolar arquivos, retirar as pistas de formato e medir a cegueira com um palpite (e não declará-la).

### 3.1 O que impede hoje [fato: `run_util.py`, `prompts\avaliador.md`]
1. **Isolamento por promessa.** O avaliador é um agente com acesso ao sistema de arquivos inteiro; o mapa rótulo→braço está em `v2\_cego\_mapa\<caso>-<par>.json` na mesma árvore, e o prompt só pede "não procure". Na seção 5 (modo curto) a lista do que não ler é só `_mapa`, `_aliases.tsv`, `_work`, `_render`: **não proíbe** `avaliacao-curta-NN.md` das outras runs do mesmo caso nem `run-*` (âncora e vazamento).
2. **`sessao\` na cópia cega fora da Fase 2.** `run_util.py` ~linha 825: `liberar_sessao = liberar_sessao or (curto and not sessao_oculta)`; só `cego_sessao=nao` no `modo.txt` a esconde. Ciclos 6–8 foram julgados **com** `sessao\` (que só o braço A tem). Para A−B isso entrega o braço por construção.
3. **Marcador `[termo-metodologico]`.** A normalização troca o jargão da ferramenta por um marcador visível; só o braço A o tem. O prompt (item 3d) pede ao avaliador que **conte** os marcadores por rótulo. É um indicador perfeito do braço.
4. **Pistas de formato.** `diario.md` (seção "Acessos" lista `.claude\skills\…` no A, normalizada mas ainda visível como marcador), rótulos de método ("hipótese", "Cynefin", "5 porquês") na prosa do relatório, estrutura da sessão. Os artefatos de protocolo (`pedidos.md`, `respostas.md`, formato do relatório) são iguais nos dois braços por desenho [fato: `engenheiro-B-controle.md`]; as pistas ficam no diário, no relatório e na sessão.
5. **O próprio prompt do modo curto** descreve o controle B e pede "observações sobre a ferramenta (ou, se a run não usou nenhum método estruturado, sobre o método do engenheiro)" com "fase/arquivo da skill": o avaliador é induzido a raciocinar sobre o braço antes de fixar a nota.
6. **Mapeamento de camadas do exemplo do prompt errado:** `["T","T","T","A","A","P","P","O","C","O"]` rotula Q8 como O, o `meta-avaliador.md` do Knight diz arquitetural (`ANALISE-CICLO-08.md`, `LICOES-APRENDIDAS.md`). Sem efeito no problema % (as 9 contam); distorce o subtotal por camada e P/O, a métrica secundária de R3.
7. **Mesmo modelo** em engenheiro, Mundo e avaliador (autopreferência não medida) e um avaliador por run (sem estimativa de erro de medição).

### 3.2 Correções propostas
- **Sandbox por avaliação.** O orquestrador monta `_aval\<caso>-<run>\` contendo apenas: gabarito, meta-avaliador, oráculo, briefing do caso e **a cópia cega da run**; o prompt só cita esse caminho. O mapa fica fora da árvore (`_privado\`, sem junção) e só o `consolidar` o lê. O avaliador registra "Acessos" (arquivos lidos fora do sandbox = avaliação inválida). [interpretação] sem sandbox do sistema operacional isso continua sendo disciplina, mas reduz a superfície a quase zero e torna a violação auditável.
- **`sessao\` nunca vai ao avaliador de nota**, em nenhum modo (inverter o padrão: `cego_sessao=nao` sempre). Ela só entra em um segundo agente, **não cego e posterior**, que escreve a atribuição ferramenta × Mundo × ruído depois de a nota estar travada (hash do JSON de notas gravado antes).
- **Dossiê canônico gerado por script.** O avaliador de nota recebe: tabelas P-NN-k × R-NN-k (já em formato único nos dois braços), lista de hipóteses com origem e status, e o `relatorio-final.md` **parafraseado em prosa neutra** por um normalizador sem acesso a braço nem a gabarito (≈ 0,06M por run; **contingente**: só se o teste de cegueira da Etapa 0 reprovar). Sem marcador visível: o texto do jargão é removido ou parafraseado, não sinalizado. Risco: o normalizador perder evidência; mitigar pontuando primeiro por pedidos/respostas (cruas) e usando o relatório só para a solução.
- **Prompt do avaliador de nota:** sem menção a ferramenta, controle, sessão ou "observações sobre a ferramenta"; sem o exemplo de camadas (o avaliador deriva o mapeamento do `meta-avaliador.md` do caso, e um script `conferir_mapeamento` compara o JSON com a coluna de camada do meta).
- **Segundo avaliador, outro modelo (família ou camada diferente do engenheiro), cego e independente**, em todas as runs de E1 e em ~⅓ de E2 (amostra aleatória): concordância (ICC/kappa ponderado) e **diferença-de-diferenças por braço** (se `nota₁−nota₂` difere entre A e B, há viés de avaliador relacionado ao braço; alarme se > 2,8 pp).
- **Ordem e instâncias:** um avaliador novo por run, ordem de avaliação sorteada e registrada, sem ver notas de outras runs.

### 3.3 Teste de cegueira (como medir "≈ acaso")
Um **palpiteiro** (agente fresco, mesmo dossiê que o avaliador de nota, sem acesso ao gabarito) recebe **pares** A/B do mesmo caso e rep, com rótulos X/Y, e diz qual usou método estruturado. Sob cegueira perfeita o acerto é 50% (binomial). Reprovação, pelo p exato [fato: cálculo]: E1 com 12 pares, **≥ 10/12** (p = 0,019); E2 com 24 pares, **≥ 17/24** (p = 0,032); 9/12 (p = 0,073) e 15–16/24 (p = 0,15–0,08) são alerta. [interpretação] 1) com n = 12 só se exclui cegueira grosseira (IC95 do acerto ≈ ±28 pp); "≈ acaso" nunca é provado, só não refutado. 2) Parte da adivinhação pode ser **conteúdo legítimo** (A pergunta mais coisas organizacionais por causa da ferramenta); não é vazamento. Por isso o teste de viés usa o **segundo avaliador** (3.2), que mede se a nota muda com o braço.

Base de comparação para a Etapa 0: palpiteiro sobre as 3 duplas já existentes (Ariane 41-A × 47-B, Takata 42-A × 48-B, Gimli 43-A × 49-B), mais as reutilizações (A 44/45/46 contra o mesmo B): 9 pares **não independentes**, só um indicativo do estado atual (≈ 0,8M).

## 4. Defeitos do harness a corrigir antes de qualquer run (Etapa 0)

**Função:** nenhum dos defeitos invalida resultados já obtidos [fato: `RELATORIO-FASE2.md` seção 8], mas todos corromperiam ou atrasariam uma campanha de 48+ runs. **Macete:** corrigir com teste unitário em `melhoria\tests\` e `tests\` e **não** misturar com mudança de skill (a regra de backup e hash vale para `run_util.py`, `loop_util.py` e prompts: `testes-mercado\v2\FERRAMENTA-HASHES.txt`).

| # | Defeito | Causa / correção |
|---|---|---|
| 1 | `loop_util.py registrar` não aceita `manter` | `DECISOES = (implementar, descartar, nenhuma, invalido)`; ciclos 6–7 foram gravados como `descartar` com nota. Incluir `manter`, sem efeito na regra de parada, e teste |
| 2 | `avancar` apaga os hashes de `versao:` | [hipótese forte] o `ESTADO.md` tinha `versao:` truncada em `…backup ferramenta-versoes` (fim antes de `\v07-F7`): `\v` virou caractere de controle (VT), e `ler_estado` usa `bloco.splitlines()`, que quebra em VT/FF/NEL/U+2028; o resto da linha é descartado na regravação. Corrigir com `re.split(r"\r?\n", bloco)` e teste com `\x0b` no valor |
| 3 | `PASSOS[1]` desatualizado | cita "max. 4 rodadas nos ciclos 1–2; 5 do ciclo 3", sem `--braco`/`--curto` nem a Fase 2/R3; `MAX_CICLOS = 5` como padrão. Ler RMAX/PMAX/braço do estado e aceitar `r3_*` |
| 4 | Mundo com datas de calendário | o prompt do Mundo proíbe data de calendário (linha 60) mas os oráculos as trazem; o auditor de datas não é automático. Gerar `oraculo.rel.md` com notação `T0±n` e validar `respostas.md`/log por expressão regular de datas (a anonimização da seção 2 já força esse passo) |
| 5 | Catálogos 2.5–2.7 pendentes em Hyatt e Flint | gerar com o preparador de acesso e passar `run_util.py verificar-acesso` (≈ 0,2M cada) |
| 6 | `sessao\` na cópia cega e mapa em `_cego\_mapa` | seção 3.2 (padrão `cego_sessao=nao`; mapa fora da árvore) |
| 7 | Exemplo de camadas errado no prompt do avaliador | seção 3.1 item 6 |
| 8 | Modelo não registrado por run; limites fixos | gravar modelo e versão por papel em `modo.txt`; RMAX/PMAX parametrizados; `metricas_mundo.py` bloquear relógio inconsistente (já listado em `VALIDACAO.md` seção 9, item 3) |

## 5. Orçamento, ordem de execução e pontos de parada

**Função:** dar custo total e ordem resumível. **Macete:** 1 caso por vez e no máximo 2 runs em paralelo (`LOOP.md` seções 6 e 8.2); a unidade de trabalho é o **bloco de caso** (3 reps × 2 braços = 6 runs ≈ 3,3M tokens, 2–3 h de relógio [hipótese]); cada bloco termina com a linha gravada em `melhoria\placar-r3.csv` e `r3_bloco` em `ESTADO.md`. Uma 429 não perde nada: o retomo é por `SendMessage` ao mesmo agente (idempotente, já praticado na Fase 2).

Custos unitários [fato: `FASE2-NOTAS.md`, ciclos 7–8]: run A ≈ 0,60M (0,49–0,75), run B ≈ 0,50M, ambas com o avaliador incluído (≈ 0,15M); segundo avaliador ≈ 0,10M [hipótese]; palpiteiro ≈ 0,08M por par [hipótese].

| Etapa | Conteúdo | Runs | Tokens (M) |
|---|---|---|---|
| **E0** | corrigir defeitos 1–8 (agente de código, ≈ 0,6M); sandbox, dossiê e prompt do avaliador; palpiteiro de base nas 9 duplas existentes (≈ 0,8M); `variancia.py` novo | 0 | ≈ 1,4 |
| **E1a** preparar 4 casos | 2 anonimizados (Hyatt, Flint: 2 × 0,65) + 2 obscuros (2 × 0,85) | 0 | ≈ 3,0 |
| **E1b** rodar piloto | 12 A (7,2) + 12 B (6,0); 2º avaliador 24 × 0,10 = 2,4; palpiteiro 12 pares ≈ 1,0 | 24 | ≈ 16,6 |
| **Decisão D1** | regra 1.3, reestimar σ, cegueira, pré-registro de E2 | | |
| **E2a** preparar 4 obscuros | 4 × 0,85 | 0 | ≈ 3,4 |
| **E2b** rodar | 12 A + 12 B = 13,2; 2º avaliador em ⅓ ≈ 0,8; palpiteiro 12 pares ≈ 1,0 | 24 | ≈ 15,0 |
| **Decisão D2** | veredito H1 (1.3); decide se há F8 | | |
| **E3** (condicional) | 3 casos × 3 reps do F8 = 9 runs (5,4); 2º avaliador 100% (0,9); palpiteiro (0,5) | 9 | ≈ 6,8 |
| **Subtotal núcleo (E0–E3)** | | **57** | **≈ 46** |
| E1b-extra (opcional) | viés de reconhecimento: Flint original 3 A + 3 B | 6 | ≈ 3,3 |
| contingência | normalizador/parafraseador se a cegueira reprovar (48 × 0,06) | 0 | ≈ 2,9 (só se acionado) |
| margem de retrabalho (429, runs inválidas, ≈ 10%) | | | ≈ 4,6 |
| **Total máximo** | | **≤ 63** | **≈ 55–57** |
| **Mínimo útil (E0 + E1a + E1b)** | para σ real, cegueira e decisão de seguir | 24 | **≈ 21** |

- [interpretação] O número está **acima** da estimativa antiga do `ROADMAP.md` (R3 ≈ 14–18M), porque aquela supunha menos runs e um só avaliador. A Fase 2 inteira custou ≈ 7M. O plano é escalonado justamente para que o dono possa **parar em D1 (≈ 21M)**.
- **Fora do orçamento principal:** R4 (4 casos B/C, 1 ciclo cada com A + B; preparo ≈ 1,0M + 1,1M de runs por caso) ≈ 8M, depois de D2; Etapa 6 (uso real, seção 7) praticamente sem custo de tokens.
- **Ordem:** E0 → pré-registro de E1 → E1a → E1b (um bloco por vez, abortando se o `sha256` de `SKILL.md`, `ps.py`, catálogo, oráculo ou prompts divergir) → D1 → pré-registro de E2 → E2a → E2b → D2 → (E3 se houver F8) → relatório `RELATORIO-R3.md`.
- **Parada por limite de uso (resumível):** `ESTADO.md` ganha `r3_etapa`, `r3_bloco` e `r3_proxima_acao`; ao interromper no meio de um bloco, gravar quais runs terminaram (`estado`/`esperar` de `run_util.py` são a fonte da verdade); recomeçar pela próxima run não terminada, nunca por uma nova sorteada (a ordem e a semente ficam no pré-registro).
- **Randomização:** ordem de runs intercalada A/B por bloco, sorteada com semente registrada; o mesmo `acesso-decisoes.md` e o mesmo oráculo em todos os braços e reps de um caso.

## 6. Critérios para decidir sobre a F8

**Função:** impedir que a F8 repita o padrão "mudou, mas não sei se foi o caso, a mudança ou o acaso". **Macete:** a F8 só é escolhida **depois** de D2, com dados dos 8 casos limpos; nada é aplicado antes.

Candidatas já registradas [fato: `ANALISE-CICLO-08.md`, `RELATORIO-FASE2.md`], com o tratamento previsto:
1. **Ampliar a camada organizacional** para procedimento de incidente, critério de desconexão e incidentes anteriores (Knight F-01/F-02/E-09/I-02 nunca pedidos; Q10 = 0,5): candidata de **skill** (Fase 3, ≤ 6 linhas).
2. **FORMAL-PREMATURO de registro interno** (8/71 no ciclo 7; 5/47 no ciclo 8): é ajuste de **catálogo/Mundo**, não de skill. Entra como mudança de harness com nova linha de base (seção 1.4), nunca no meio de E1–E3.
3. **Contenção genérica na R1:** hoje arquivada (modelo + caso); só sobe se, em E1/E2, ≥ 4 runs A em ≥ 3 casos perderem contenção com ação "genérica sem efeito" **e** o B também (então é do modelo, não da ferramenta).

Critério de aceite para virar F8: (a) a perda se repete em ≥ 3 runs A de ≥ 2 casos **de E1/E2** (não só dos 14 casos antigos); (b) atribuída à ferramenta e não ao Mundo/catálogo (revisão de `mundo-log` por run); (c) texto ≤ 6 linhas, uma mudança; (d) pré-registro com métrica-alvo (1–3 perguntas) e margem de não-inferioridade para T/A; (e) E3 nos ≥ 3 casos da regra 1.4 com o MDE (≈ 9,5 pp) dito de antemão; (f) o dono aprova o aplicar (backup `v08-F8`, hash, teste, CHANGELOG). **Se H1 deu "sem ganho prático", F8 não é aplicada**; o investimento passa à simplificação da ferramenta e à seção 7.

## 7. Teste com uso real (complementar, não substitui a seção 1)

**Função:** capturar valor que o simulador não mede (utilidade, seguimento, resolução) com problemas reais do dono. **Macete:** não há gabarito; a evidência é a **mudança de crença validada depois pela realidade**. Rotular sempre **exploratório, sem inferência estatística** (n pequeno, autoavaliação, viés de expectativa).

Protocolo simples, por problema real (idealmente 8–10 problemas, em semanas):
1. **Antes** (2 min, antes de abrir a ferramenta): escrever em `melhoria\uso-real\REGISTRO.csv` a data, a descrição em uma linha, **a causa que você acha que é**, a confiança (0–100%) e a ação que tomaria hoje.
2. Rodar `/resolver-problema` normalmente (sessão em `sessoes\`, sem o orquestrador interferir).
3. **Logo depois:** utilidade percebida (1–5), mudou a causa suspeita? (sim/não), mudou a ação? (sim/não), que pergunta ou hipótese você não teria feito sozinho (campo livre), tempo gasto, avisos do `ps.py check` que atrapalharam.
4. **Em 14 e 30 dias:** a ação recomendada foi seguida? (sim/parcial/não, e por quê), o problema foi resolvido? (sim/parcial/não), a causa inicial ou a nova se confirmou? ("quem estava certo").
5. **Opcional, para 1 em cada 2 problemas** (sorteio por moeda, registrado): resolver **sem** a ferramenta (só pensar ou conversar livremente com o modelo) e fazer os passos 1, 3 e 4 do mesmo jeito. Se o sorteio for seguido a sério, dá um contraste grosseiro; com 8–10 problemas só serve para olhar a direção e os casos extremos.
- **Resultado que decide algo:** a ferramenta só ganha crédito por esta via se mudou a causa ou a ação em ≥ 50% dos problemas **e** a mudança se confirmou depois em ≥ 2 de 3 casos em que mudou. [interpretação] é um critério de plausibilidade, não de prova.

## 8. Decisões que dependem do dono

1. Aprovar o plano e o teto de tokens (mínimo útil ≈ 21M; núcleo ≈ 46M; máximo ≈ 57M).
2. Aprovar a Etapa 0 (alterar `run_util.py`, `loop_util.py`, `variancia.py`, `auditar_sentinelas.py` e prompts do avaliador/Mundo, com backup e hash).
3. Qual **segundo avaliador** (outro modelo) está disponível e autorizado.
4. Lista de casos obscuros (a conferir) e se Hyatt e Flint podem ser os dois anonimizados.
5. Fazer ou não o E1b-extra (viés de reconhecimento, ≈ 3,3M).
6. Participar da seção 7 (≈ 5 min por problema, durante semanas).
