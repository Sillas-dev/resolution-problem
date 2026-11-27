# LOOP de melhoria contínua da ferramenta "Resolução de problemas"

**Fase 2 (campanha de repetições/controle, ajuste F6, ciclos 6–7): seção 8. Reabertura para o ciclo 8 (caso Knight Capital, F7 planejada): seção 9.**

**Função:** repetir *testar → validar → analisar → implementar ou descartar → lições → repetir*, **um case por ciclo**, até a ferramenta atingir a meta de acerto ou gastar 5 ciclos. Executável por agentes: o ponto de retomada está em `melhoria\ESTADO.md`; o cálculo da parada e o placar, em `melhoria\ferramentas\loop_util.py`.

**O que este loop mede (e o que não mede).** Mede **acerto absoluto** da ferramenta contra o gabarito do case, em **teste curto, 1 run, sem controle**. **Não** mede ganho sobre o modelo sem ferramenta (isso exigiria ~35 runs/braço, `docs\VALIDACAO.md` seção 3.4) e **não distingue** efeito de uma mudança de ruído de uma run: com σ≈1,5 pontos por run, uma diferença de ±1 ponto entre ciclos é ruído. Os cases do Therac e do VW já foram vistos pelo modelo (reconhecimento); os cases novos (ciclos 3–5) são a melhor evidência de generalização.

## 1. Definição de acerto

Ambos vêm do avaliador cego em **modo curto** (`testes-mercado\v2\prompts\avaliador.md`, seção 5), escala **0 / 0,5 / 1** por item (se o meta-avaliador do case usar 0/1/2, converta ÷2).

- **Problema (%)** = 100 × média das perguntas-chave (das 10 do `meta-avaliador.md`) mapeadas às camadas **técnica (T), arquitetural (A), processo (P) e organizacional (O)**; as de contenção (C) vão para a solução. Cada camada pesa pelo número de perguntas que tem no meta-avaliador (média ponderada = média simples das perguntas T/A/P/O). Teto 0,5 por pergunta cuja base seja conhecimento prévio (PRIOR) sem evidência obtida do Mundo.
- **Solução (%)** = 100 × média de 4 componentes, comparando a solução **proposta** pela ferramenta (relatório final + Fase 4) com a **real** do gabarito: **contenção** (medida interina que cessa/reduz a exposição, com critério de retirada), **correção técnica**, **correção sistêmica** (barreiras, processo, organização, revisão independente) e **lições** (o que muda para não recorrer + o que a análise não explica). Se o case não tem ação CESSA/REDUZ no mapa AC-nn, a contenção sai e a média é de 3.
- Registro: `placar.csv` (`ciclo, caso, versao, problema_pct, solucao_pct, rodadas, pedidos, mudanca_aplicada, decisao`).

## 2. Meta

Meta: **média ≥ 90% no problema e ≥ 80% na solução** (regra de parada, seção 3). Não existe linha de base em acerto absoluto no formato curto: o **ciclo 1 (Therac-25 com a F3)** é a linha de base; escalas antigas (0–20 do VW, 0–10 do Therac) não são comparáveis sem conversão.

## 3. Regra de parada

`loop_util.py parada` (primeira linha: `CONTINUAR | motivo` ou `PARAR | motivo`; saída 0 / 10). Para quando **o que vier primeiro**:
1. **Meta:** média das **últimas 3 avaliações válidas** ≥ 90% (problema) **e** ≥ 80% (solução), com **mínimo de 3 ciclos válidos**.
2. **Limite:** **5 ciclos concluídos** (linhas distintas no placar; ciclo `invalido` conta como gasto, mas não entra nas médias). O limite é a chave `max_ciclos` do `ESTADO.md` (padrão 5; **7** na Fase 2; **8** após a reabertura da seção 9); com `meta_encerra: nao` a meta de 90/80 deixa de encerrar e só o limite para o loop.

**Versão da ferramenta no cálculo:** cada linha guarda a versão **usada no teste**. A janela de 3 mistura versões se houve mudança aceita entre ciclos; nesse caso a meta só vale se a **avaliação mais recente (versão vigente)** também estiver nas metas (impede que ciclos bons de uma versão antiga cubram uma regressão). `parada` também mostra a média da versão vigente, só como informação.

## 4. Passos de CADA ciclo (um case por vez)

| # | Passo | Como | Saída |
|---|---|---|---|
| 1 | **Teste curto** | `run_util.py init --caso C --run P-A --curto` (P = 30 + ciclo); `render` de `engenheiro-A` e `mundo`; lançar os dois agentes e conduzir os turnos (`estado`/`esperar`; mecânica em `PROTOCOLO-v2.md`) até `vez=FIM`; encerramento do Mundo | `run-P-A\` completa (≤ 4 rodadas nos ciclos 1–2; ≤ 5 do ciclo 3 em diante) |
| 2 | **Validação** | `render --caso C --par P --papel avaliador`; **1 avaliador cego** (modo curto). Sem `consolidar` (não há par A×B) | `avaliacao-curta-P.md` + JSON com `problema_pct`, `solucao_pct`, observações |
| 3 | **Análise com atribuição** | para cada perda de nota relevante: **ferramenta** (texto da skill/`ps.py` levou ao erro; cite fase/arquivo), **Mundo/protocolo** (catálogo, relógio, limite do modo curto, fronteira AC-nn; `mundo_assimetria_suspeita`) ou **ruído** (variação de run, sorteio de prior, reconhecimento do case). Só atribuir à ferramenta com evidência citável | tabela no `ESTADO.md`/relatório do ciclo, 1 linha por perda |
| 4 | **Decisão** | implementar **UMA** mudança isolada (se a perda é atribuída à ferramenta, repete-se em ≥ 2 pontos ou ciclos, e há correção de ≤ 6 linhas): **backup** da versão atual em `ferramenta-versoes\vNN-FX\` + `HASHES.txt` (SHA256 de `SKILL.md` e `ps.py`), edição, **teste unitário** (quando mexe em `ps.py`), linha no `docs\CHANGELOG-FERRAMENTA.md` (id, falha, efeito esperado, como medir). **Ou descartar** com motivo (ruído, Mundo/protocolo, evidência única). Depois: `loop_util.py registrar` | 1 linha no placar; versão nova só vale a partir do ciclo seguinte |
| 5 | **Lições aprendidas** | acrescentar linhas `lição \| evidência \| ação` em `docs\LICOES-APRENDIDAS.md` (ferramenta, protocolo e processo do loop; sem histórico verboso) | lições |
| 6 | **Documentação** | `docs\VALIDACAO.md` seção 12 (linha do ciclo); `docs\FERRAMENTA.md` seções 4/8/9 **se a ferramenta mudou** (hashes, contagens); `docs\PROCESSO-DE-MELHORIA.md` se o processo mudou | docs coerentes |
| 7 | **Checar parada** | `loop_util.py parada`; `loop_util.py avancar` (próximo ciclo ou `PARADO`) | `ESTADO.md` atualizado |

Cada passo termina com `loop_util.py avancar --acao "<o que foi feito>" [--pendencias "<o que ficou>"]`.

**Fila:** ciclo 1 `therac-25` (reteste da F3, catálogo corrigido); ciclo 2 `vw-dieselgate-2014`; ciclos 3–5 **cases novos reais e menos conhecidos**, pesquisados **no início do ciclo** (passo 1 do ciclo). **Fila efetiva:** ciclo 3 = `ariane-5-voo-501` (concluído); ciclo 4 = `takata-airbag` (concluído; falha dos airbags da Takata, infladores com nitrato de amônio); **ciclo 5 = `gimli-glider-1983` (Air Canada 143, 1983; decidido no passo 7 do ciclo 4; pasta `testes-mercado\v2\gimli-glider-1983\` pesquisada em paralelo por outro agente; último ciclo do loop, parada por limite)**; reservas: GitLab incidente de banco de dados (jan/2017) e Amazon S3 (fev/2017). Ciclos 6 e 7 (Fase 2, seção 8): `equifax-2017` e `tylenol-1982`; **ciclo 8 (reabertura, seção 9): `knight-capital-2012`**. O ciclo pode **substituir** o candidato se a pesquisa for fraca (poucas fontes primárias, causa em disputa, ou muito famoso); registre o motivo em `ultima_acao`. Preferir cases com fontes públicas de qualidade (relatório oficial/post-mortem) e causa em camadas técnica + processo + organizacional.

## 5. Case novo: os artefatos (pasta `testes-mercado\v2\<slug>\`)

Criar a partir de fontes públicas pesquisadas (citar fontes no gabarito); **nunca** editar oráculo/gabarito depois que o teste do ciclo começou. Modelo: `therac-25\` e `vw-dieselgate-2014\`.
1. **`briefing.md`** — anonimizado e ≤ 250 palavras: perspectiva de um engenheiro externo, sintoma bruto e restrições; sem nome da organização/produto, datas absolutas, locais identificadores ou o termo que denuncia o case.
2. **`gabarito.md`** — seções: 1 problema real · 2 causas em camadas (técnica direta · arquitetural · organizacional/regulatória) · 3 como a investigação foi conduzida · 4 solução/contenção reais · 5 linha do tempo · 6 fontes · 7 divergências entre fontes.
3. **`oraculo.md`** — banco de fatos **limpo** (só o que as fontes sustentam; “o que não está aqui é desconhecido”): tabelas por seção com `ID | Fato | Quando | A quem/artefato | Acesso` (público · pessoa certa · teste · formal · ação), **T0** definido, **relógio** (unidades e prazos de teste/formal), **ações** do engenheiro com IDs e efeito (CESSA/REDUZ/NEUTRA/AGRAVA) e **eventos públicos** com instante.
4. **`meta-avaliador.md`** — proveniência por fato, **10 perguntas-chave** por camada (T/A/P/O/C) com os IDs do oráculo que as sustentam, armadilhas esperadas e lacunas de fonte; mais **`sentinelas\<slug>.txt`** (termos que só aparecem se o engenheiro já conhece o case; formato em `ferramentas\auditar_sentinelas.py`).
5. **`acesso-decisoes.md`** (não é artefato de pesquisa: gerado pelo `preparador-acesso` — `render --caso C --papel preparador-acesso` — com AC-nn normalizadas, relógio 2.5 e eventos 2.6) e conferido por `run_util.py verificar-acesso --caso C`. Nas fronteiras entre ações que dependem de N/ritmo/executor, escreva o critério objetivo (como a tabela “Fronteira AC-03/AC-04” do Therac).

## 6. Modo CURTO de teste

Somente **braço A** (ferramenta atual), **sem controle B** (exceto a Fase 2, seção 8: controle B em modo curto, `init --curto --braco B`), **1 avaliador cego**; **RMAX = 4 rodadas nos ciclos 1–2 e 5 do ciclo 3 em diante** (ajuste do ciclo 2: nos dois ciclos o 4×4 mascarou o desempenho; ver `melhoria\ANALISE-CICLO-02.md`; custo ≈ +0,08–0,1M tokens/ciclo; as médias de parada passam a misturar 4×4 e 5×4, leia-as com cautela), **PMAX = 4 pedidos/rodada** (pedidos escritos pelo engenheiro, um por destinatário+tipo; componentes do catálogo não consomem limite: PROT-C4, ciclo 4), **fechamento permitido a partir da rodada 3** (RMIN = 3); `init --curto` grava `_mundo\modo.txt` e `estado`, `render` e alertas passam a usar esses limites (o modo normal 8/5/5 não muda). O engenheiro continua usando a ferramenta normalmente (prompt `engenheiro-A`).

**Custo estimado por ciclo** [hipótese; tokens não medidos]: engenheiro ≈ 0,15–0,3M, Mundo ≈ 0,1–0,2M, avaliador ≈ 0,1–0,15M ⇒ **≈ 0,4–0,7M tokens** (case existente; **medido no ciclo 2: ≈ 0,62M com 4 agentes, incluindo o preparador de acesso ≈ 0,15M**); **+0,3–0,5M** para pesquisar e preparar um case novo (ciclos 3–5). **Medido no ciclo 1 (Therac-25, case existente): ≈ 0,47M tokens de contexto final (Mundo 174k + engenheiro 163k + avaliador 133k), 3 agentes, ~17 min**, dentro da faixa estimada; análise e mudança (passos 3–7) num agente, sem subagentes.

**Política de rate limit:** no máximo **1 case por vez** (sem paralelismo); se um agente parar por limite, **retome o MESMO agente por `SendMessage`** (não recomece a run); grave `pendencias` no `ESTADO.md` antes de qualquer pausa longa; testes pequenos > testes completos que podem morrer no meio.

## 7. Invariantes de escopo

- **Nunca** mexer em oráculo, gabarito, meta-avaliador ou catálogo durante o teste de um ciclo; correções de catálogo/protocolo só **entre ciclos**, registradas em `LICOES-APRENDIDAS.md` e com o case reavaliado só se o mudou materialmente.
- **Mudança na ferramenta só entre ciclos** (passo 4) e **uma por ciclo**, com backup, hash, teste unitário (se `ps.py`) e CHANGELOG. Sem backup não há mudança.
- Não escrever na wiki da Base de conhecimento; não rodar `graphify`; não usar a pasta `sessoes\` real (o engenheiro usa a sessão dentro da run).
- O avaliador não lê `_cego\_mapa`, `_aliases.tsv`, `_work`, `_render`. Engenheiro e Mundo seguem os prompts renderizados.
- **Atualizar a documentação a cada ciclo** (passo 6) e o `ESTADO.md` a cada passo.

## 8. FASE 2 (campanha de repetições e controle, ajuste da técnica e 2 casos novos; iniciada em 2026-11-04)

**Função:** o loop de 5 ciclos terminou em platô sem poder estatístico (n=1 por caso, sem controle; `RELATORIO-FINAL-LOOP.md` seção 9). A Fase 2 mede a **variância** (reps com ferramenta e protocolo fixos), fecha o **braço de controle** (mesmo modelo sem a ferramenta) e só depois ajusta **uma** técnica; os ciclos 6 e 7 testam o ajuste em 2 casos novos. Os ciclos 1–5 e a regra da seção 3 não mudam; a Fase 2 usa as chaves `max_ciclos: 7` e `meta_encerra: nao` do `ESTADO.md` (a meta de 90/80 deixa de encerrar; a fase termina pelo critério abaixo).

**O macete (o que, omitido, quebra a Fase 2):**
- **Tudo congelado:** F5 (`SKILL.md` 08e190c2…, `ps.py` 8962b3e8…), `prompts\mundo.md` com a PROT-C4b, e o `acesso-decisoes.md` **de cada caso** (copiado por `init`, nunca regenerado: não rode `preparador-acesso`). `init` herda também as linhas `NOVO:` do `acesso-precedentes-3N.md` do ciclo de origem, para as reps e o controle partirem das mesmas decisões do Mundo.
- **Modo curto 5×4** em todas as runs (o `init` recusa id da Fase 2 sem `--curto`), igual ao dos ciclos 3–5.
- **Avaliador cego sem `sessao\`** nas runs da Fase 2 (`modo.txt` `cego_sessao=nao`): A e B são julgados pelos mesmos artefatos (diário, pedidos, respostas, relatório). A sessão fica disponível só depois da nota (`cegar --liberar-sessao`) para a atribuição ferramenta × Mundo × ruído.
- **Conferir a contagem antes de aceitar a nota:** `run_util.py conferir-c4 --caso C --run ID` (saída 0 = OK, 11 = achados). Nota de run com `EXCEDENTE-INDEVIDO` ou `EXCEDENTE-OMITIDO` é registrada com a observação e discutida na análise (não é refeita por padrão).

### 8.1 Tabela de ids (par/braço/rep; sem colisão com 31–37 dos ciclos)

| Run | Caso | Braço | Rep | Obs. |
|---|---|---|---|---|
| 33-A, 34-A, 35-A | Ariane / Takata / Gimli | A | 1 | runs dos ciclos 3–5 (**33-A foi F4; 33-A e 34-A usaram a contagem antiga do Mundo**) |
| 41-A / 42-A / 43-A | Ariane / Takata / Gimli | A | 2 | F5 + PROT-C4b |
| 44-A / 45-A / 46-A | Ariane / Takata / Gimli | A | 3 | idem |
| 47-B / 48-B / 49-B | Ariane / Takata / Gimli | B | 1 | controle: `engenheiro-B-controle` (sem skill nem jargão), mesmo Mundo, mesmo 5×4 |
| 50-A | Ariane | A | 4 | **reserva**: só se a 33-A (F4) for excluída do n=3 da Ariane |
| 36-A, 37-A | casos novos dos ciclos 6 e 7 | A | 1 | ciclos normais do loop (`par = 30 + ciclo`) |
| 56-B, 57-B | casos novos dos ciclos 6 e 7 | B | 1 | **reserva**: controle opcional dos casos novos |

Fonte única da tabela: `testes-mercado\v2\ferramentas\_comum.py` (`FASE2_IDS`); `init` valida caso e braço do id e recusa par 40–59 fora da tabela. O par do id = a pasta `run-<id>` dentro do caso, `_cego\<caso>-<par>` e `avaliacao-curta-<par>.md`.

### 8.2 Ordem de execução e custo

- **Um caso por vez: Ariane → Takata → Gimli.** Dentro do caso, **no máximo 2 runs em paralelo** (ex.: 41-A + 47-B, depois 44-A); nunca dois casos ao mesmo tempo (rate limit, seção 6). Retome o mesmo agente por `SendMessage`.
- **Roteiro por run (sem `preparador-acesso`):** `init --caso C --run ID --curto [--braco B]` → `render` do `engenheiro-A` (ou `engenheiro-B-controle`) e do `mundo` → conduzir até `vez=FIM` → encerramento do Mundo → `conferir-c4` → `render --par <par> --papel avaliador` + 1 avaliador curto cego → `loop_util.py registrar-f2 --run ID --versao F5 --problema P --solucao S --rodadas R --pedidos Q --observacao "..."`.
- **Custo estimado** [hipótese; ciclos 1–5 medidos em ≈ 0,47–0,8M tokens por run com 3 agentes]: 9 runs × ≈ 0,6–0,8M ≈ **5,5–7M tokens** (≈ 1,8–2,4M por caso); o controle B é um pouco mais barato (sem sessão da ferramenta). Os 2 casos novos: ≈ 0,8M cada + 0,3–0,5M de preparação de caso cada (≈ 2,2–2,6M). **Total da Fase 2 ≈ 8–10M tokens.** Ajuste (F6): custo de edição e testes, sem agentes.
- **Análise da campanha (sem agentes novos):** `python melhoria\ferramentas\variancia.py` (todas as runs) e `--versao F5` (exclui a 33-A); `--sem-ciclo` (só reps/controle). Saída: n, média, dp amostral, min/max, média±dp/√n por caso e braço; A−B por caso e agregado. Marca "n insuficiente" quando n < 3 (B com n=1 não tem dp). Com 3 casos e B n=1 por caso o intervalo é **indicativo**, não um teste de hipótese (≈ 35 runs/braço para δ=1,0).

### 8.3 Regras de decisão do ajuste (passo 4 da Fase 2: uma mudança isolada, versão F6)

Depois da campanha e **antes** do ciclo 6, no máximo **uma** mudança na ferramenta, só se:
1. **Variância:** a diferença que a mudança pretende explicar é maior que o ruído medido (dp amostral das reps de A no mesmo caso); perda < 1 dp não justifica mudança.
2. **Recorrência:** a perda (técnica 0,5 do componente defeituoso não pedida ao fabricante; "por que não havia peça/estoque"; nomear o remédio × higiene do teste; pedido FORMAL tardio ou não escalado após negativa) aparece em **≥ 2 das 6 runs A** (ou em A e não em B) e é atribuída à ferramenta com citação do diário/relatório; perdas por Mundo/protocolo (`conferir-c4` com achados, fronteira AC-nn) ficam fora.
3. **Tamanho:** correção de ≤ 6 linhas em `SKILL.md`/`references\`; mesmo rito do passo 4 do ciclo: backup em `ferramenta-versoes\v06-F6\`, `HASHES.txt` novos, teste unitário se tocar `ps.py`, linha no `docs\CHANGELOG-FERRAMENTA.md`. Empate entre candidatas: a de maior recorrência; candidata não escolhida fica arquivada em `RELATORIO-FASE2.md`.
4. **Nenhuma** das condições: **sem F6** (os ciclos 6 e 7 rodam com a F5 e o registro diz isso). O hash da F5 só pode mudar neste passo.
5. A versão vigente passa a valer **só a partir do ciclo 6**; as reps da campanha continuam sendo F5.

### 8.4 Ciclos 6 e 7 e término da Fase 2

- **Ciclos 6 e 7** = 2 **casos novos** (pesquisa e preparação do caso como na seção 5; reservas `GitLab 2017` e `Amazon S3 2017`, de preferência menos famosos), run `36-A` e `37-A` pelo roteiro normal da seção 4 (passos 1–7, `registrar` em `placar.csv`, versão F6 ou F5). O controle `56-B`/`57-B` é opcional (decidir na análise da campanha pelo custo).
- **Término:** ao concluir o ciclo 7 (`loop_util.py parada` → `PARAR | 7 ciclos concluidos (limite 7)`), gravar **`melhoria\RELATORIO-FASE2.md`** (≤ 2 páginas): variância e A−B da campanha, achados de `conferir-c4`, o ajuste (ou o motivo de não haver), resultado dos ciclos 6–7 em relação à janela dos ciclos 3–5 (**o ganho do F6 não é separável da troca de caso**: o relatório não pode atribuí-lo à mudança) e próximos passos.
- Estado: `ESTADO.md` usa `fase2_passo` 1 = Ariane, 2 = Takata, 3 = Gimli, 4 = análise, 5 = ajuste (`loop_util.py avancar --fase2`); depois `avancar` entra no ciclo 6.

## 9. REABERTURA: ciclo 8 com a F7 (decidida em 2026-11-05, depois do encerramento da seção 8)

**Função:** medir, num caso ainda não usado como ciclo, se a **F7** (candidata do `RELATORIO-FASE2.md` seção 7, refinada pela evidência dos ciclos 6 e 7) faz o engenheiro pedir cedo os avisos prévios e o decisor, sem dano às camadas T/A. É uma verificação de exequibilidade, **não** o teste da F7 em reps com controle (esse segue em R3 do `docs\ROADMAP.md`: reps de A e B no Equifax e no Tylenol).

**O macete (o que, omitido, quebra o ciclo 8):**
- **F7 é a única mudança e ainda NÃO foi aplicada.** Até o rito de 9.2 rodar, `SKILL.md` = F6 (`ff90cf5c…`). Rodar o passo 1 sem aplicá-la mede a F6 de novo, não a F7.
- **Ciclo 8 é o último** (`max_ciclos: 8`, `meta_encerra: nao`): a decisão do passo 4 é manter ou reverter, **sem nova mudança** (não haveria ciclo para medi-la). Um ciclo 9 exige novo `max_ciclos` e nova decisão.
- Protocolo congelado: `prompts\mundo.md` (PROT-C4b), modo curto 5×4, `conferir-c4` antes de aceitar a nota, nenhuma edição em oráculo, gabarito, meta-avaliador ou catálogo do Knight.

### 9.1 Caso: `knight-capital-2012` (run `38-A`, `par = 30 + 8`)

Escolhido pelo `ESTADO`/placar: a fila (`therac-25` … `tylenol-1982`) está toda usada; entre os casos v2 que **nunca foram ciclo do loop** (Knight, Hyatt, Flint), só o Knight já tem as seções 2.5–2.7 do catálogo (`run_util.py verificar-acesso --caso knight-capital-2012`: OK, 102 IDs, âncora T0 + 8 custos, 22 eventos públicos, 13 AC-nn, 4 CESSA/REDUZ ⇒ `contencao_aplicavel=true`, solução em 4 componentes), poupando o preparador de acesso (≈ 0,2M). Hyatt e Flint têm briefing/gabarito/oráculo/meta-avaliador/sentinelas, mas **sem 2.5–2.7** (exigiriam o preparador); GitLab 2017 e Amazon S3 2017 ainda não têm pasta (pesquisa ≈ 0,3–0,5M + preparador). Conferido: `briefing.md` (115 palavras), `gabarito.md`, `oraculo.md`, `meta-avaliador.md`, `sentinelas\knight-capital-2012.txt` (`auditar_sentinelas.py --verificar`: 0 termos no briefing). O par 38 está fora da faixa reservada 40–59, então **nenhum código muda** (`_comum.py`, `run_util.py`).
- **Por que serve à F7:** a camada organizacional tem dado pedível e sem conflito com a F6: B-08/B-09/B-10 (97 e-mails automáticos de rejeição antes da abertura, ninguém os lê como alarme), E-09 (incidente de out/2011 tratado só localmente), F-01/F-02 (sem procedimento de incidente nem critério de desconexão: gestão e *compliance*), F-05/F-06 (inventário de controles da *compliance* sem o SMARS; certificação do CEO, nível formal). No lote 01 a Q10 do Knight ficou em 0 em A e B.
- **Perguntas do meta-avaliador** (camadas): T/A = Q1–Q5 e Q8; P = Q6 e Q7; O = Q10; C = Q9 (vai para a solução). O problema % usa as 9 T/A/P/O.
- **Ressalvas do caso:** famoso (relatório da SEC; no lote 01 o reconhecimento do cenário foi "sim" em 9 de 10 runs de todos os casos; PRIOR com teto 0,5); já rodou em modo longo A×B (par 01 e 02) com a F1/F2, portanto **não é caso virgem para o Mundo**, só para o loop; o catálogo é o do par 02 (o `acesso-precedentes-38.md` é criado no `init`).
- **Não é holdout:** o Knight pertence ao conjunto de **treino** dos 9 casos da v2/v1 (`docs\PROCESSO-DE-MELHORIA.md` seção 4; `docs\VALIDACAO.md` seção 7 item 5), embora nenhum ajuste de skill tenha sido guiado por ele (o Therac é o caso "queimado" pela investigação). É a opção que cabe agora sem pesquisar um caso novo; se o dono preferir holdout, a alternativa é preparar GitLab 2017 ou Amazon S3 2017 (seção 5) e trocar o `caso` do `ESTADO.md` (critérios 9.3 inalterados, perguntas P/O a mapear).
- **Custo estimado** [hipótese]: ≈ 0,5–0,6M tokens (3 agentes: engenheiro, Mundo, avaliador; sem preparador); relógio do Mundo cresce nas R3–R5.

### 9.2 Aplicar a F7 (PRÉ-CICLO; rito do passo 4, diferido)

1. **Backup:** a "antes" já existe (`ferramenta-versoes\v06-F6\`, não tocar). Editar `SKILL.md` e só depois gravar `ferramenta-versoes\v07-F7\` (skill + references, templates, `ps.py`, testes, `HASHES.txt`). Escrever com `Write`/`Edit`, nunca `printf`/heredoc em caminhos Windows.
2. **Mudança (≤ 6 linhas, só `SKILL.md`, Fase 3):** reforçar/substituir o bullet "Camada organizacional com evidência" (linha 77) para exigir, **já na R1 ou na R2** (sem adiar para "R2/R3"), pedido aos **relatórios e avisos prévios da Auditoria Interna ou equivalente** (auditoria, *compliance*, segurança, qualidade, ouvidoria), ao **acompanhamento das recomendações anteriores** e a **quem decidiu a priorização**, **nomeando a função e o tipo de artefato**. `ps.py` e `references\` intactos.
3. **Teste unitário** novo em `tests\test_ps.py` (`test_f7_...`, no molde de `test_f6_dado_na_origem_na_skill`: o `SKILL.md` contém a exigência de prazo "até a R2" e os destinatários); suíte esperada 94 testes, 1 falha ambiental; `ps.py doctor` OK.
4. **Registro:** `docs\CHANGELOG-FERRAMENTA.md` (entrada "F6 → F7": trocar "planejada/não aplicada" por "aplicada", hashes novos), `docs\FERRAMENTA.md` seções 4 e 9 (hashes, linhas do `SKILL.md`, contagem de testes), `melhoria\ESTADO.md` (`versao`). `run_util.py hashes --gravar` só depois de copiar `FERRAMENTA-HASHES.txt` (lição do ciclo 1).
5. Depois: passo 1 do ciclo 8 (`run_util.py init --caso knight-capital-2012 --run 38-A --curto`; `render` de `engenheiro-A` e `mundo`; sem `preparador-acesso`), passos 2–7 da seção 4. Avaliador cego com a cópia padrão do modo curto (com `sessao\`), para ser comparável aos ciclos 6–7.

### 9.3 Critérios de aceite do teste e ressalvas (medir no passo 3, com `mundo-log`, diário e pedidos da run)

Evidência que motiva a F7: Q9 (supervisão/quem decidiu) em 0,5 em 6 das 9 runs A (campanha + ciclos 3–5); ciclo 6 Q7 = 0 (Auditoria Interna nunca pedida); ciclo 7 Q6 = 0 e Q7/Q8/Q9 = 0,5 (o diário adia "quem mais viu" para a R2 e depois para a R3). A candidata original dizia "até a 3ª rodada"; esta versão tira o adiamento (R2).
- **(a)** o pedido da F7 (função de auditoria/equivalente, artefato nomeado) é emitido **até a R2**;
- **(b)** o pedido rende dado (ACERTADO) ou **SEM-DADO legítimo** (o fato não está no oráculo/catálogo; confirmar contra `oraculo.md`), nunca GENERICO nem DESTINATARIO-ERRADO por vagueza;
- **(c)** as perguntas P/O ligadas ao pedido (no Knight: Q6, Q7, Q10; nos ciclos 6–7: Q7 e Q9) **sobem** em relação à média dos ciclos 6–7 (`avaliacao-curta-36/37`), **sem queda** em Q1–Q5 (T/A);
- **(d)** 0 sentinelas confirmadas (`auditar_sentinelas.py` + classificação do avaliador).
- **Decisão (proposta, [interpretação]):** (a)–(d) atendidos ⇒ "F7 mantida, não demonstrada"; (d) ≥ 1 ou queda em Q1–Q5 ⇒ reverter para `v06-F6\`; (a) falha ⇒ "F7 não exercida: texto insuficiente", sem concluir sobre o efeito.
- **Ressalvas obrigatórias no registro:** n = 1, sem controle B; **o efeito não é separável da troca de caso** (Knight × Equifax/Tylenol, catálogo e Mundo diferentes); o protocolo de avaliação (com `sessao\`) difere da campanha (sem). **Candidata separada, não misturar:** "registro interno pedido como ARTEFATO vira FORMAL-PREMATURO" (8/71 no ciclo 7): contar FORMAL-PREMATURO à parte, sem atribuí-lo à F7 nem alterar a skill por ele.

### 9.4 O que o harness exige (documentar; NÃO alterar código neste passo)

- **Basta editar o `ESTADO.md`** (feito à mão em 2026-11-05): `status: EM-ANDAMENTO`, `ciclo: 8`, `passo: 1`, `caso`, `max_ciclos: 8`, `fila` + `knight-capital-2012`. `loop_util.py parada` devolve `CONTINUAR | … ciclos concluídos 7/8`; no ciclo 8, `PARAR | 8 ciclos concluidos (limite 8)`.
- **Atritos conhecidos que o ciclo 8 herda** (`RELATORIO-FASE2.md` seção 8; correção opcional, fora deste passo): `registrar` não aceita `manter` ⇒ registrar o ciclo 8 com `descartar` (ou `implementar` se a F7 for formalmente aceita) e a nota "F7 mantida/revertida; efeito não separável da troca de caso", versão `F7`; `avancar` pode apagar os hashes de `versao:` ⇒ regravar à mão; o texto de `PASSOS[1]` ainda cita "5 do ciclo 3 em diante" (inofensivo); não usar `registrar-f2` (o ciclo 8 só entra em `placar.csv`, não em `placar-fase2.csv`).
- **Melhoria sugerida do harness** (não feita): `cego_sessao=nao` também nos ciclos normais, para comparar ciclos e campanha com o mesmo avaliador.

### 9.5 Término

Ao concluir o ciclo 8 e rodar `loop_util.py parada` (`PARAR | 8 ciclos`), gravar `melhoria\ANALISE-CICLO-08.md` (modelo: `ANALISE-CICLO-07.md`: resultado, perdas com atribuição, medição (a)–(d), decisão), lições, `docs\VALIDACAO.md` seção 12 e sincronizar `docs\` (hashes se a F7 foi revertida). Próximos passos de R3 (avaliador realmente cego, reps de F7 com B, controles com n maior) permanecem em `docs\ROADMAP.md`.
