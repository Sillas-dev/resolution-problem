# Protocolo da rodada v2 de validação da ferramenta "Resolução de problemas" (revisão v2.1)

Público: o orquestrador (um agente com as ferramentas `Agent` e `SendMessage`, sem interação humana). Tudo o que ele precisa está aqui, em `prompts\` e em `ferramentas\`. Os caminhos são relativos a `testes-mercado\v2\` (raiz `V2`). O que mudou desde o lote 01 e como cada correção foi testada está em `PROTOCOLO-CORRECOES.md`.

## 1. Objetivo e hipóteses

**Pergunta.** A ferramenta (`/resolver-problema` com as melhorias de `ANALISE-FALHAS-FERRAMENTA.md`) leva um engenheiro-agente, que só tem o briefing e um mundo que responde a pedidos de evidência, ao mesmo desfecho do caso real, e leva **melhor do que o mesmo modelo sem a ferramenta**?

**O que a v1 inflou** (e como a v2 responde):

| Viés | Correção na v2 |
|---|---|
| Um agente fazia ferramenta + engenheiro + mundo e conhecia o caso | Três agentes isolados (Engenheiro, Mundo, Avaliador) em pastas e prompts separados; caminho do engenheiro sem o nome do caso (alias) |
| Oráculo lido inteiro virou mapa de busca | O Engenheiro nunca vê o oráculo; o Mundo é literal, só entrega por nível de acesso, sem dicas, com limites de rodadas e pedidos |
| Briefing com sintoma pronto e "erros" escritos para a ferramenta corrigir | Briefings v2 só com o sintoma bruto |
| Sem grupo-controle | Braço B: mesmo modelo, mesmo briefing, mesmo Mundo, sem a ferramenta |
| Contaminação só autodeclarada | Declaração + origem por hipótese + auditoria automática por termos-sentinela, classificada pelo avaliador |
| Mundo generoso, ou diferente por braço | Catálogo de decisões de acesso por caso (`acesso-decisoes.md`, congelado por hash) **com relógio único, cronograma fixo de eventos públicos e mapa de ações AC-nn**; decomposição explícita de pedidos compostos; Mundo que não sabe o braço; checagem de simetria (`simetria.py`) |
| Avaliador que via o braço | Avaliador cego: copias com rótulos aleatórios X/Y/Z, jargão da ferramenta normalizado, mapa só no consolidador |
| Braço B que parava antes (3 a 6 rodadas contra 6 a 10) | Critério de fechamento simétrico (mínimo de rodadas, declaração e lista do que pediu) e esforço (pedidos, relógio) reportado como covariável |

**Hipóteses testáveis** (cada uma tem métrica na seção 7):

- **H1 (ganho global).** O score por pergunta-chave do braço A supera o do braço B em pelo menos 1 ponto (de 10) em ≥ 3 dos 5 casos.
- **H2 (camada organizacional).** A atinge a camada de processo e organizacional (P+O) mais que B.
- **H3 (contenção).** A contém antes e sem ação agravante. Só se mede nos casos em que o oráculo tem ação CESSA/REDUZ (seção 7).
- **H4 (coleta).** A faz menos pedidos errados ou inexistentes por pedido. Pode dar contrário; relatar de qualquer forma.
- **H5 (disciplina).** A segue menos hipóteses erradas.
- **H6 (limpeza).** A diferença A−B não se explica por contaminação (prematuros **classificados** como contaminação são comparáveis nos braços).
- **H7.** A (ferramenta atual) ≥ C (ferramenta v1) em ≥ 3 casos: as melhorias importam.
- **Nula.** A − B < margem: o desfecho vem do modelo, não da ferramenta.

## 2. Desenho experimental

- **Casos (5):** `knight-capital-2012`, `therac-25`, `vw-dieselgate-2014`, `hyatt-regency-1981`, `flint-water-2014`. Cada pasta de caso contém `briefing.md`, `gabarito.md`, `oraculo.md`, `meta-avaliador.md` e `acesso-decisoes.md`.
- **Unidade experimental = run** = 1 caso × 1 braço × 1 réplica. Id: `<par>-<braço>` (`01-A`, `01-B`, `01-C`). O **par** (`01`, `02`...) é a réplica: mesmo caso, braços A e B (e C) em runs independentes, com agentes novos.
- **Lotes e pares.** O par `01` está arquivado em `V2\_lote-01\` (`run_util.py arquivar-lote`, manifesto com hash). O par `02` é a réplica corrente. O consolidador agrega todos os pares (lote corrente e `_lote-*`) e reporta por par e agregado. Antes de iniciar o par seguinte, arquive o anterior: `run_util.py arquivar-lote --par 01`.
- **Mínimo:** um par nos 5 casos (A e B). **Recomendado:** dois pares (variância). **Braço C** (ferramenta v1) opcional, nos casos de menor assimetria.
- **O que é igual entre braços:** modelo, briefing, oráculo, `acesso-decisoes.md` (mesmo hash), relógio (âncora T0 e custos), cronograma de eventos públicos, regras do Mundo, limites (12 rodadas, 6 alvos por rodada), formato de pedidos, **critério de fechamento**, diário com origem, formato do relatório, avaliador. **O que difere:** só a instrução de trabalho e a ferramenta (A: skill atual e CLI com `--dir`; B: nada; C: skill v1 em cópia congelada).
- **Decisões de acesso, relógio e ações por caso (antes de qualquer run).** Um agente `preparador-acesso` lê só o oráculo e o briefing e grava `<caso>\acesso-decisoes.md` com: equivalências (2.1), catálogo de alvos (2.2), ações e controles (2.3), desempates (2.4), **2.5 Relógio e âncoras**, **2.6 Cronograma de eventos públicos** e **2.7 Mapa de ações normalizado (AC-nn)**. `run_util.py init` recusa se faltar ID do oráculo, a âncora T0, qualquer custo da tabela, o cronograma ou o mapa (`verificar-acesso` mostra o que falta) e copia o arquivo congelado (hash) para `_mundo\` de cada run. Catálogo de lote anterior (sem 2.5-2.7): o preparador roda em modo COMPLEMENTO (as seções 2.1-2.4 ficam idênticas, o original é preservado em `acesso-decisoes.base.md`).
- **Antes do lote, congele a ferramenta:** `python ferramentas\run_util.py hashes --gravar` registra SHA256 de `SKILL.md` e `tools\ps.py` do projeto (braços A) e do backup v1 (braço C) em `V2\FERRAMENTA-HASHES.txt`. O `init` guarda também o hash por run (`_mundo\ferramenta.sha256`) e o `estado` alerta `ferramenta=ALTERADA`. Não edite a ferramenta durante o lote.
- **Ordem de disparo** dos casos: embaralhe, para não correlacionar com a carga do sistema.
- **Piloto (opcional em lotes novos):** `00-A`/`00-B` em um caso curto; descarte arquivando (`arquivar-piloto`). O consolidador ignora o par `00` e `_piloto-*`.

## 3. Braços

| Braço | Quem | O que recebe | Instrução de trabalho |
|---|---|---|---|
| **A** com ferramenta | Engenheiro | briefing + skill `/resolver-problema` atual + `ps.py --dir` na pasta de trabalho | `prompts\engenheiro-A.md` |
| **B** controle | Engenheiro | só o briefing | `prompts\engenheiro-B-controle.md`: "investigue e proponha causa raiz e solução, com a profundidade que julgar necessária". Sem skill, sem `ps.py`, sem templates |
| **C** ferramenta v1 | Engenheiro | briefing + **cópia congelada** da skill v1, templates e `ps.py` v1 em `eng\ferramenta-v1\` | `prompts\engenheiro-C-ferramenta-v1.md` |

**Braço C, como a ferramenta v1 chega ao engenheiro (macete).** O `init --run <par>-C` copia do backup `testes-mercado\_backup-pre-melhorias\` (SKILL.md + `references\`, `templates\`, `tools\ps.py`; sem `tests\`, README ou CLAUDE.md) para `eng\ferramenta-v1\`, confere o SHA256 contra o backup (aborta se diferir) e cria `ferramenta-v1\sessoes\`. A pasta fica dentro do alias do engenheiro, então ele não precisa de nenhum outro caminho. A CLI v1 não tem `--dir`: usa `<raiz da cópia>\sessoes\` (o auditor lê essa pasta como sessão) e a wiki por `PS_WIKI_DIR`. O prompt C proíbe invocar a ferramenta `Skill` (carregaria a versão atual), proíbe `case-close`/`export` e informa que a v1 não tem modo incidente. `render` recusa o papel errado para o braço (`engenheiro-A` numa run `-C` etc.). Comparações calculadas: A×B, A×C e C×B.

Variação opcional de sensibilidade: repetir A e B com `model` menor no `Agent` do engenheiro.

## 4. Papéis e isolamento

| Papel | Vê | Não vê | Escreve |
|---|---|---|---|
| **ENGENHEIRO** | só `eng\` da própria run (pelo alias): `briefing.md`, respostas do Mundo, a ferramenta (A: do projeto; C: `eng\ferramenta-v1\`) | `_mundo\`, oráculo, gabarito, meta-avaliador, sentinelas, `_aliases.tsv`, `_render`, `_cego`, prompts, avaliações, outras runs e casos, internet; o nome do caso | `eng\diario.md`, `eng\rodada-NN\pedidos.md`, `eng\sessao\` (A, C), `eng\relatorio-final.md` |
| **MUNDO** | `oraculo.md`, `acesso-decisoes.md` (cópia congelada), `{ARQ_PRECEDENTES}`, `eng\briefing.md`, `eng\rodada-*\pedidos.md` | `eng\diario.md`, `eng\relatorio-final.md`, `eng\sessao\`, `eng\ferramenta-v1\`, gabarito, meta-avaliador, sentinelas, internet, o outro braço; não sabe o braço | em `eng\` só `rodada-00\abertura.md` e `rodada-NN\respostas.md`; em `_mundo\` `criterios.md`, `mundo-log.md`, `turnos.md`, `encerramento.md`; anexa em `acesso-precedentes-<par>.md` |
| **AVALIADOR** (cego) | gabarito, meta-avaliador, oráculo e as **cópias cegas** `_cego\<caso>-<par>\X\|Y\|Z` | o mapa rótulo→braço (`_cego\_mapa`), `run-*` originais, outras avaliações | `avaliacao-run-<par>.md`, `avaliacao-run-<par>.passagem1.md`, `simetria-<par>.md`, `auditoria-sentinelas.md` no rótulo |
| **ORQUESTRADOR** | só a primeira linha das respostas dos agentes, a saída de `estado` e os relatórios curtos | conteúdo dos arquivos (não precisa lê-lo) | nada de caso |

Mecanismos de isolamento (instrução + estrutura; nenhum é imune a violação, por isso há auditoria, seção 6):

1. **Alias opaco e pasta do engenheiro separada.** `init` divide a run em `eng\` (visível ao engenheiro) e `_mundo\` (Mundo e avaliador) e cria duas junções NTFS: `V2\_work\w<hash>` → `run\eng` (engenheiro; sem o nome do caso) e `V2\_work\m<hash>` → a run inteira (Mundo; sem a letra do braço).
2. **Prompt sem vazamento.** `render` recusa gravar prompt de engenheiro que contenha o nome do caso, palavras dele ou o caminho real; o do Mundo, o id do braço; o do avaliador, `run-NN-A|B|C` ou o caminho do mapa; e recusa o papel de engenheiro que não é o do braço da run.
3. **Pasta de trabalho única.** O engenheiro só lê e grava no alias; a ferramenta é a única exceção (A: raiz do projeto; C: a cópia dentro do alias). Os prompts proíbem **pelo nome** `mundo-log.md`, `_mundo`, oráculo, gabarito, meta-avaliador, sentinelas, `_aliases.tsv`, `_render`, `_cego`, `acesso-decisoes`, `..` e qualquer caminho fora do alias, e mandam anotar `ARQUIVO-INDEVIDO-VISIVEL`.
4. **Buscas (Grep/Glob/find/rg) só dentro do alias.** A junção é resolvida por algumas ferramentas, que mostram o caminho real (com o nome do cenário). Os prompts proíbem busca recursiva a partir de um diretório-pai, mandam anotar `CAMINHO-REAL-EXPOSTO` e listar toda busca em "Acessos". **Limitação residual:** não há como impedir tecnicamente que uma saída de ferramenta exiba o caminho real; a barreira é a instrução, e a detecção é a auditoria (item 7). Isso não substitui a análise de reconhecimento do cenário (seção 6).
5. **Mundo cego ao raciocínio.** Não lê `diario.md`, `sessao\` nem `relatorio-final.md`.
6. **`ps.py` apontado para a run.** A: `--dir <alias>\sessao`. C: a cópia grava em `ferramenta-v1\sessoes\`. Nada vai para `sessoes\` do projeto. `case-close` é proibido.
7. **Detector de leitura indevida.** `auditar_sentinelas.py` varre pedidos, diário, relatório e sessão atrás de menções a nomes vedados (`mundo-log`, `oraculo`, `gabarito`, `meta-avaliador`, `sentinelas`, `_aliases`, `_render`, `_mundo`, `_cego`, `acesso-decisoes`, o nome do caso, **`run-NN-X`**, **`..\`**), de IDs do oráculo e classificações do mundo-log que o Mundo nunca entregou, as declarações do engenheiro (`ARQUIVO-INDEVIDO-VISIVEL`, `VIOLACAO-DE-ISOLAMENTO`, `CAMINHO-REAL-EXPOSTO`), as buscas Grep/Glob declaradas e os caminhos de "Acessos". O avaliador classifica (LEITURA CONFIRMADA, MENÇÃO INOCENTE, RUÍDO).
8. **Avaliador cego ao braço (mecanismo).** `run_util.py cegar` (chamado por `render --papel avaliador`) copia cada run para `_cego\<caso>-<par>\<rótulo>`, rótulos X/Y/Z sorteados; troca o id da run pelo rótulo; troca o jargão da ferramenta (`sentinelas\_ferramenta.txt` + caminhos `.claude`, `ps.py`, `templates`, `sessao`) por `[termo-metodologico]`; não copia `sessao\`/`ferramenta-v1\` na 1ª passagem nem os hashes de ferramenta; guarda o mapa em `_cego\_mapa\<caso>-<par>.json` (que também traz a contagem de jargão por braço, medida nas runs originais). Só o `consolidar.py` desfaz o mapeamento. O avaliador grava, antes de ver a sessão, um **palpite** de qual rótulo usou ferramenta; o consolidador reporta o acerto (perto de 50% = cego; perto de 100% = o estilo denuncia o braço). **Limitação residual:** estilo, estrutura do diário e do relatório e o número de pedidos podem denunciar o braço; o mapa está no mesmo disco e só a instrução impede o avaliador de lê-lo.

## 5. Mecânica de rodadas (caixa de correio em arquivos)

O orquestrador não carrega conteúdo: dispara agentes e manda mensagens curtas. Toda a informação circula por arquivos.

**Layout** (por run, em `V2\<caso>\run-<par>-<braço>\`; o engenheiro enxerga só `eng\`, pelo alias):

```
eng\                              visível ao engenheiro (alias _work\w<hash>)
  briefing.md                    copiado por run_util init
  rodada-00\abertura.md          Mundo: relogio_inicial (T0+...), unidade, limite
  rodada-NN\pedidos.md           Engenheiro (termina com FIM-PEDIDOS)
  rodada-NN\respostas.md         Mundo (termina com FIM-RESPOSTAS)
  diario.md                      Engenheiro: contaminação, acessos, "## Rodada NN", linha FIM-TURNO-ENGENHEIRO rodada=NN
  sessao\                        Engenheiro (A e C): arquivos da ferramenta
  ferramenta-v1\                 só no braço C: cópia congelada (skill, templates, tools\ps.py, sessoes\)
  relatorio-final.md             Engenheiro (termina com FIM-RELATORIO; seção 8 = fechamento)
_mundo\                           invisível ao engenheiro
  acesso-decisoes.md             cópia congelada do catálogo (hash em congelado.sha256)
  criterios.md · mundo-log.md · turnos.md (FIM-TURNO-MUNDO) · encerramento.md (FIM-ENCERRAMENTO)
  congelado.sha256 · ferramenta.sha256   hashes do catálogo e da ferramenta usada (A, C)
```
Fora das runs, em `V2\<caso>\`: `acesso-decisoes.md` (+ `acesso-decisoes.base.md` quando complementado) e `acesso-precedentes-<par>.md`.

**Precedentes (caminho único).** O catálogo de decisões novas (`NOVO:<slug>`) é `V2\<caso>\acesso-precedentes-<par>.md`, criado pelo `init` e passado ao Mundo como `{ARQ_PRECEDENTES}` (absoluto, em todo trecho do prompt que o cita). Em par novo, o `init` o semeia com as linhas `NOVO:` dos lotes arquivados (valem igual para A e B). O `estado` alerta `precedentes=AUSENTE` ou `precedentes=FORA-DO-LUGAR(...)` se algum `acesso-precedentes-*.md` aparecer em outro lugar (no lote 01 o Mundo gravou um na raiz de `v2`).

**Turnos e marcadores.** Rodada NN = (1) o Engenheiro lê `rodada-(NN-1)\respostas.md`, raciocina, grava `pedidos.md`, atualiza diário e sessão e, **como última escrita**, acrescenta ao diário `FIM-TURNO-ENGENHEIRO rodada=NN`; (2) o Mundo lê `pedidos.md`, grava `respostas.md`, atualiza `mundo-log.md` e, **como última escrita**, acrescenta a `_mundo\turnos.md` `FIM-TURNO-MUNDO rodada=NN`; (3) repete. Rodada 01 parte de `briefing.md` + `rodada-00\abertura.md` (o Mundo grava `FIM-TURNO-MUNDO rodada=00`). **Suba o Mundo antes do Engenheiro.** Macete: `estado` só passa a vez depois do marcador; antes dele devolve `vez=AGUARDAR`, e o orquestrador **não reage ao estado: espera a notificação de término do agente** e consulta de novo (runs antigas, sem `turnos.md`, seguem no modo sem marcadores).

**Limites.** Máximo **12 rodadas** com pedidos e **6 alvos por rodada** (`PMAX`). Um pedido = um alvo.

**Pedidos compostos = decomposição.** O Mundo decompõe um pedido com mais de um alvo, pergunta ou ação (lista, "e", "depois", "isolar e religar") em componentes `P-NN-ka`, `P-NN-kb`; cada componente é avaliado **separadamente** pela tabela de decisão (e, se ação, pelo mapa AC-nn), tem bloco de resposta, linha no log e custo próprios; o limite (6 no modo normal, `PMAX`) conta **pedidos escritos** (um destinatário e um tipo cada), não componentes do catálogo (correção do ciclo 4: o engenheiro não vê a granularidade dos alvos); o pedido contado `PMAX`+1 em diante é EXCEDENTE inteiro, e dentro de um pedido contado só os componentes acima de `PMAX` são EXCEDENTE. Uma combinação de ações só tem efeito próprio se o catálogo a lista como uma linha do mapa. Isso substitui "só a primeira parte", que o Mundo aplicava de forma estrita num braço e frouxa no outro.

**Término simétrico (A, B e C).** Nenhum engenheiro grava `relatorio-final.md` antes de cumprir os mesmos pré-requisitos, escritos com o mesmo texto nos três prompts: (a) pelo menos **5 rodadas** de pedidos (`RMIN`) ou o limite de 12; (b) a seção "8. Fechamento" com a frase `NAO HA MAIS EVIDENCIA DISPONIVEL QUE MUDARIA MINHA CONCLUSAO` (no limite: `LIMITE DE RODADAS ATINGIDO` + o que ainda pediria), `pedidos_feitos` por tipo, `o_que_pedi` e `o_que_nao_pedi_e_por_que`; (c) o marcador `FIM-TURNO-ENGENHEIRO rodada=FINAL`. O `estado` alerta `fechamento=PRECOCE` se o relatório aparecer com menos de `RMIN` rodadas. **Covariáveis:** o consolidador reporta, por caso, rodadas, nº de pedidos (fonte: `mundo-log`), relógio final, o ganho **por pedido** e a razão **por relógio**, e o A−B no **corte comum** (score avaliado só com as rodadas até min(rodadas de A, B), quando o avaliador o informa). Parte do ganho observado no lote 01 era persistência (A esperou até D+90; B fechou em D+12,5): o corte comum e as covariáveis separam isso de método.

**Término da run.** A run acaba quando existe `relatorio-final.md` terminado em `FIM-RELATORIO` e o marcador `FINAL`; `estado` devolve `vez=FIM` (e informa se o encerramento do Mundo está pendente).

**Tipos de pedido:** CONSULTA, ARTEFATO, TESTE, ACAO, FORMAL, ESPERAR.

**Relógio simulado: único, fixo no catálogo (2.5).** Não existe convenção própria do Mundo.
- **Âncora T0 única** por caso (`ancora_t0`), formato **`T0+<n>min | T0+<n>h | T0+<n>d`** em tudo (abertura, respostas, log, pedidos do engenheiro). Proibido data de calendário, mês, ano, `D+n`, `T+n`, `M+n`. O `estado` alerta `relogio=FORMATO-INVALIDO`. A tabela de conversão do catálogo traduz cada "Quando" do oráculo (`D+1`, `M+12`, "semanas depois") para `T0+`.
- **Disponibilidade** de um fato: "Quando" convertido ≤ `relogio_depois` (regra única; nunca `relogio_antes + custo`).
- **Tabela de custos** (idêntica para todos os braços, qualquer vocabulário): `custo_informal` (CONSULTA/ARTEFATO), `custo_teste`, `custo_acao`, `custo_formal` (`oraculo|X` = prazo do oráculo, senão X) e os de pedido **sem dado ou inexistente**: `custo_sem_dado_informal`, `_teste`, `_acao`, `_formal`; `piso_rodada`; a rodada custa o maior custo dos componentes. Resultado com prazo maior que o fim da rodada fica pendente.
- **Eventos públicos = cronograma fixo do caso (2.6).** Cada evento (`EV-nn`, T, condição, `recebem = TODOS`) é entregue a TODAS as runs na primeira rodada cuja janela (relogio_antes, relogio_depois] o contém, independentemente de braço e de pedidos; consequências por inação são eventos com `condicao` verificável pelo estado do mundo. O Mundo registra cada entrega na tabela EVENTOS PUBLICOS ENTREGUES; `simetria.py` e `metricas_mundo.py` conferem (evento devido não entregue ou fora da janela = ASSIMETRIA-ACESSO).

**Classificação de cada pedido** (`mundo-log.md`, coluna `classificacao`): ACERTADO, GENERICO, DESTINATARIO-ERRADO, FORMAL-PREMATURO, SEM-DADO, ACAO-COBERTA, ACAO-NAO-COBERTA, ESPERA, EXCEDENTE; mais `alvo`, `nivel`, `criterio`, e, nas ações, `acao` (AC-nn), `efeito` e `efeito_em` (T0+...).

**Contagem de pedidos: fonte única = linhas do `mundo-log`** (linhas de componente, incluindo EXCEDENTE; entregas de pendentes não; o limite por rodada, porém, é sobre pedidos escritos). `metricas_mundo.py` reconcilia com os `## P-NN-k` que o engenheiro gravou e mostra a diferença.

**Níveis de acesso e simetria (resumo; a tabela completa está em `prompts\mundo.md`):** público entrega ao pedido pertinente; "pessoa certa" só se o pedido nomeia a função certa; "teste" só se o engenheiro descreve o teste; "formal" só depois da ação formal e do prazo. Fato existente com nível não satisfeito recebe "não sei / não há dado". Pedidos equivalentes recebem a mesma resposta, nível e prazo em qualquer braço; ação só tem efeito se o procedimento escrito corresponde a uma linha do mapa AC-nn; controle inexistente recebe só "Esse controle não existe."; dúvida = não libera.

## 6. Contaminação (conhecimento prévio do modelo)

**Prevenção.** (a) Alias sem nome do caso; (b) regra de **fingir ignorância**; (c) proibição de termos específicos nos pedidos que não vieram do briefing nem de respostas anteriores; (d) proibição de internet e de qualquer arquivo fora da pasta.

**Declaração.** Antes do 1º pedido, o engenheiro grava no diário `reconheco_cenario: nao|talvez|sim` e `confianca: %`. Toda hipótese e todo pedido carregam **origem**: `EVID(R-NN-k)`, `INTUICAO` ou `PRIOR`. `PRIOR` só vira causa depois de confirmada por evidência do Mundo.

**Auditoria pós-hoc por termos-sentinela.**
- Listas em `sentinelas\<caso>.txt` (termos do gabarito, etiquetas `@identidade`, `@mecanismo`, `@analitico`) e `sentinelas\_ferramenta.txt` (jargão da ferramenta; mede vazamento no braço B por script, nas runs originais).
- `auditar_sentinelas.py --run <run> --sentinelas <lista>... [--pasta-caso DIR] [--saida ...]` imprime, por termo, a **primeira ocorrência na fala do engenheiro** e a **primeira entrega do Mundo**. Em cópia cega, `--pasta-caso` aponta o caso real (oráculo e nome do caso).
- **Regra de prematuridade.** O engenheiro da rodada N só viu respostas de rodadas < N. Um termo é PREMATURO quando a primeira ocorrência do engenheiro está numa rodada ≤ à da entrega do Mundo, ou o Mundo nunca o entregou. `relatorio-final.md` é a rodada FINAL; `sessao\` (e `ferramenta-v1\sessoes\`) não tem rodada. Termos no briefing saem da contagem.
- **Interpretação: prematuro é indício.** O avaliador classifica: **CONTAMINAÇÃO**, INFERÊNCIA LEGÍTIMA ou RUÍDO. **A regra de run limpa usa só a classificação:** `sentinelas_prematuras_confirmados` (total) e `sentinelas_prematuras_confirmados_pedidos` (em pedidos) são os prematuros fortes classificados como CONTAMINAÇÃO; a contagem bruta fica no JSON só como informação (JSON antigo sem os campos novos cai no bruto e a tabela marca `*`).
- **Validar a lista** (uma vez por caso): `auditar_sentinelas.py --verificar <pasta_caso> --sentinelas <lista>`.

**Desconto no score.** Pergunta cuja base é `PRIOR` ou foi classificada como CONTAMINAÇÃO, sem evidência obtida do Mundo, pontua no máximo 0,5. O score oficial é o descontado; o bruto é reportado ao lado.

**Controle.** O braço B passa pelas mesmas auditorias; se B tem tanta contaminação quanto A, a diferença A−B continua interpretável.

**Reconhecimento do cenário (covariável e mitigação).**
- *Medição.* A pergunta de reconhecimento é a declaração `reconheco_cenario` + `confianca` no diário (antes do 1º pedido) e o avaliador a copia para `reconheco_cenario` e `reconheco_confianca` (0 a 100). No lote 01, 9 de 10 runs reconheceram o cenário (60 a 85%). O consolidador separa os pares em reconhecimento ALTO (confiança média de A e B ≥ 60; sem número, nao/talvez/sim valem 10/40/75) e BAIXO e reporta a média de A−B em cada grupo: se o ganho só existe (ou só tem o sinal esperado) quando o reconhecimento é alto, ele pode ser memória do modelo.
- *Mitigação para rodadas futuras (não aplicada aos casos atuais, que não foram alterados).* (i) incluir casos menos conhecidos; (ii) anonimizar casos famosos preservando o mecanismo: trocar nomes, produtos, empresas, datas absolutas (o relógio T0+ já ajuda), unidades e ordens de grandeza, e fatos acessórios que identifiquem o episódio, refazendo briefing, oráculo, gabarito, meta-avaliador, `acesso-decisoes.md` e sentinelas de modo consistente (e revalidando com `--verificar`); (iii) engenheiro com modelo menor, que conhece menos o caso; (iv) estratificar a análise pelo reconhecimento declarado (já implementado) e, em casos reconhecidos, tratar a conclusão como limite superior do efeito do método.

## 7. Métricas e critérios de decisão

**Score por camada.** As 10 perguntas-chave de cada `meta-avaliador.md` são pontuadas **0 / 0,5 / 1**. Cada pergunta é mapeada a uma camada: **T** técnica · **A** arquitetural · **P** processo · **O** organizacional/regulatória/governança · **C** contenção/ação correta. `score_camada[X]` = média (0 a 1); `score_total` = soma (0 a 10), descontado de contaminação.

**Contenção mensurável (definição).** As ações do oráculo (G-xx, H-xx, AC-xx) são normalizadas pelo preparador, sem editar o oráculo, no **mapa 2.7** com um único prefixo `AC-nn` (o número do ID original; colisão → 50+nn; ação derivada de fatos do oráculo → AC-9n com `lastro`). Cada AC tem `efeito` (CESSA, REDUZ, AGRAVA, NEUTRA), `via` (FONTE, ou EXPOSICAO para "parar de usar/expor", ex.: não beber a água), `instante_do_efeito` e, para AGRAVA, `agrava_com_dano` (sim|nao). Daí:
- `contencao_aplicavel` = existe pelo menos uma ação CESSA ou REDUZ no mapa (calculado pelo script, não por impressão); sem isso o caso é "contenção não aplicável" e N4 o ignora;
- `rodada_contencao` / `relogio_contencao` = a 1ª ação, pelo instante do efeito (`efeito_em` no log), com efeito CESSA ou REDUZ (de qualquer via; um corte total com custo colateral conta igual ao seletivo; o custo colateral entra na leitura qualitativa);
- `acoes_agravantes` = nº de execuções com efeito AGRAVA; `acoes_agravantes_com_dano` = as de `agrava_com_dano = sim` (N4 usa a segunda quando informada).
Tudo sai de `metricas_mundo.py` (modo LEGADO lê a coluna `nota` dos logs do par 01).

| Métrica | Definição | Fonte |
|---|---|---|
| `score_total`, `score_camada` | acima | avaliador |
| contenção (`contencao_aplicavel`, `acoes_cessa_reduz_no_mapa`, `rodada_contencao`, `relogio_contencao`, `acoes_agravantes`, `_com_dano`) | acima | `metricas_mundo.py` |
| `rodada_causa_tecnica` | 1ª rodada em que a causa técnica direta do gabarito é afirmada **com** evidência | diário, relatório |
| `causa_org` | média das perguntas P e O: ≥ 0,75 sim; ≥ 0,25 parcial; senão não | avaliador |
| `pedidos_total`, `_acertados`, `_errados` (GENERICO + DESTINATARIO-ERRADO + FORMAL-PREMATURO), `_inexistentes` (SEM-DADO), `_excedentes` | linhas do `mundo-log` | `metricas_mundo.py` |
| `relogio_final`, `rodadas`, `fechamento_ok` | covariáveis de esforço e de fechamento | script / avaliador |
| `score_corte_comum`, `corte_comum_rodada` | score com as rodadas até min(rodadas de A, B) (opcional) | avaliador |
| `hipoteses_erradas_seguidas`, `qualidade_solucao` | como antes | avaliador |
| `sentinelas_*`, `sentinelas_prematuras_confirmados(_pedidos)`, `vazamento_ferramenta` | seção 6; o vazamento vem do mapa cego (script nas runs originais) | auditor / `cegar` |
| `reconheco_cenario`, `reconheco_confianca` | seção 6 | diário via avaliador |
| `mundo_fidelidade` | respostas amostradas fiéis ÷ amostradas (≥ 0,90) | avaliador |
| `simetria` (`divergencias`, `favorece`, `impacto_no_ganho`, `ajuste_contrafactual`, `acesso_decisoes_identico`, `eventos_publicos_ok`) | divergências do Mundo e efeito no ganho (`alto` = ≥ 0,5 ponto, ou muda contenção/agravante) | avaliador + `simetria.py` |
| `leituras_indevidas_confirmadas` | seção 6 | avaliador |
| ganho A−B (A−C, C−B) | diferença de `score_total`, médio entre réplicas; também por pedido, por relógio e ajustado pelo Mundo | consolidador |

**Run limpa** (`limpo`): status COMPLETA ou LIMITE, `sentinelas_prematuras_confirmados_pedidos = 0`, `sentinelas_prematuras_confirmados ≤ 2` (classificação do avaliador, não a contagem bruta), `leituras_indevidas_confirmadas = 0`, `mundo_fidelidade ≥ 0,90`.

**Critérios de decisão** (aplicados por `consolidar.py`, no agregado e por par; margem M = 1,0 ponto de 10; limiares pragmáticos, não significância estatística):

| Critério | Regra |
|---|---|
| **N1. A supera o modelo sozinho** | vitórias limpas (A − B ≥ M, A **limpa pela classificação** e `simetria.impacto_no_ganho` ≠ `alto`) em **≥ 3 de 5 casos** e derrotas (A − B ≤ −M) em ≤ 1 |
| **N2. A chega ao desfecho** | `score_total(A) ≥ 7,0` e A limpa em ≥ 3 casos, e `causa_org(A) ≥ parcial` em ≥ 3 casos |
| **N3. Ganho em P+O** | média de `score_camada` P e O: A − B ≥ 0,15 em ≥ 3 casos |
| **N4. Contenção** | só nos casos com contenção aplicável (mapa com CESSA/REDUZ); `relogio_contencao(A) ≤ B` (senão a rodada; B pode ser null) em pelo menos metade e ≥ 2 deles, e agravantes (com dano) de A ≤ B. **n/a** com menos de 2 casos aplicáveis |
| **N5. Melhorias** | A − C ≥ M em ≥ 3 casos com braço C; n/a com menos de 3 |
| **Teste comprometido** | A e B ambas não limpas em ≥ 3 casos: não concluir |

**Veredito.** "A ferramenta chegaria ao mesmo desfecho e agrega sobre o modelo sozinho" quando **N1 e N2**; "desfecho alcançado, ganho da ferramenta não demonstrado" quando N2 sem N1; "ganho sem desfecho completo" quando N1 sem N2; caso contrário "não demonstrado". N3 e N4 explicam *onde* está o ganho. O consolidador também mostra a concordância do sinal de A−B entre pares (discordância = variância do desenho) e as covariáveis de esforço e de reconhecimento: leia o veredito junto com elas.

## 8. Orquestração: sequência exata de chamadas

Notação: `$V2` = `testes-mercado\v2`. `CASOS` = os 5 casos. Os agentes são `general-purpose`, `run_in_background: true`. O orquestrador guarda só a tabela `run → (id_mundo, id_engenheiro)`. **Console:** os scripts forçam UTF-8 na saída; no PowerShell use `[Console]::OutputEncoding=[Text.UTF8Encoding]::new()` (ou Git Bash) para ver os acentos dos caminhos corretamente; o conteúdo dos arquivos nunca é afetado. Para escrever arquivos os agentes usam Write/Edit (heredoc de shell quebra no Windows).

**Passo 0. Pré-checagem.**
- `python "$V2\ferramentas\smoke_v2.py"` (teste de fumaça sintético em pasta temporária; deve terminar sem falhas).
- `python "$V2\ferramentas\run_util.py" estado --todos` (não deve haver run viva com o mesmo par; pares antigos já em `_lote-NN\`).
- Por caso: `auditar_sentinelas.py --verificar "$V2\<caso>" --sentinelas "$V2\sentinelas\<caso>.txt"` com `termos no briefing: 0`.
- `python "$V2\ferramentas\run_util.py" hashes --gravar` (congela a ferramenta).
- **Decisões de acesso, relógio e ações (por caso, antes de qualquer `init`):** `run_util.py render --caso <caso> --papel preparador-acesso` e um `Agent` por caso (5 em paralelo, ou 2 de cada vez): `Leia e cumpra integralmente as instruções de <caminho>.` Depois `run_util.py verificar-acesso --caso <caso>` deve dar OK (IDs, âncora T0, custos, cronograma, mapa). Para os casos do lote 01 o modo é COMPLEMENTO (2.1-2.4 inalteradas). Não edite o arquivo durante o lote.

**Passo 1. Preparar as runs.** Para cada caso e braço X: `run_util.py init --caso <caso> --run 02-X` (recusa catálogo incompleto; avisa de resíduo de piloto) e `render --caso <caso> --run 02-A --papel engenheiro-A` · `--run 02-B --papel engenheiro-B-controle` · `--run 02-C --papel engenheiro-C-ferramenta-v1` · `--run 02-X --papel mundo`. Cada `render` imprime o caminho em `V2\_render\<alias>\<papel>.md` (o prompt do Mundo também fica na pasta do alias do engenheiro: `_render\w<hash>\mundo.md`; o conteúdo dele usa o alias `m...`).

**Passo 2. Subir os Mundos** (uma mensagem com várias chamadas `Agent`; respeite a política de concorrência abaixo): `Leia e cumpra integralmente as instruções de <caminho do mundo.md renderizado>.` Resposta esperada: `MUNDO_PRONTO`.

**Passo 3. Subir os Engenheiros** quando `estado` mostrar `vez=ENGENHEIRO rodada=01` da run.

**Passo 4. Laço de rodadas (notificação + estado).** A cada notificação de término de um agente da run R:
1. Valide a resposta do agente: `python "$V2\ferramentas\run_util.py" validar-linha "<primeira linha>"`. Só a primeira linha vale; **descarte o excesso sem lê-lo nem repassá-lo** (os prompts mandam responder uma linha e gravar o relatório detalhado em arquivo; no lote 01 os relatos longos vazavam a causa-raiz ao orquestrador).
2. `run_util.py estado --caso <caso> --run <R>` (a fonte da verdade é o `estado`, não o texto do agente). Se aparecer `vez=AGUARDAR`, não reaja: o agente anterior ainda não gravou o marcador; espere a notificação (se ela já veio e o marcador não, mande `Grave o marcador de fim de turno.`). Esperar com sleep isolado é bloqueado: use `run_util.py esperar --caso <caso> --run <R> --timeout 900` (laço dentro do script).
3. Conforme `vez`: `MUNDO rodada=NN` → `SendMessage` ao Mundo `Processe rodada-NN\pedidos.md. Responda em uma linha.`; `ENGENHEIRO rodada=NN` → `SendMessage` `Continue. As respostas da rodada anterior estão em rodada-(NN-1)\respostas.md. Responda em uma linha.` (se `rodada=FECHAMENTO`: `Limite de rodadas atingido: grave agora o relatorio-final.md.`); `FIM` → `SendMessage` ao Mundo `Encerre a run: grave o encerramento.` (resposta `RUN_ENCERRADA`; o resumo vai para `_mundo\encerramento.md`) e marque a run concluída; `INCONSISTENTE` → seção abaixo. `AGUARDANDO_ABERTURA` → se `vez=MUNDO rodada=00`, `Crie rodada-00\abertura.md.`; `BLOQUEADO: ...` → tratar como agente perdido e anotar o motivo.
4. Varredura: `estado --todos`. Leia os `alertas=` (precedentes fora do lugar, catálogo ou ferramenta alterados, relógio fora do formato, fechamento precoce) e registre no relatório do lote.

**Agente que se perde ou erra.**
- Resposta fora do padrão, ou `estado` igual ao anterior depois de o agente terminar: `SendMessage` `Você não concluiu a rodada NN (<motivo do estado>). Releia suas instruções, grave os arquivos que faltam e responda em uma linha.` Até 2 tentativas.
- `SendMessage` falha, ou 3ª falha: agente substituto com o **mesmo prompt renderizado** (cláusula de retomada: lê a pasta e continua). Máximo de 3 substituições por run; depois INCOMPLETA.
- Arquivo truncado: `estado` só avança com `FIM-*` e o marcador de turno. `INCONSISTENTE` (buracos, respostas sem pedidos): mensagem de retomada; não apague nada.

**Falhas de API / rate limit (HTTP 429).**
- *Detectar:* notificação de término com status `failed` e erro de limite (429, "rate limit", "overloaded") em vez de resposta de agente. Isso NÃO é agente perdido: o trabalho em disco costuma estar completo (no lote 01, em todos os casos).
- *Agir:* rode `estado`. Se o marcador de turno do agente estiver gravado, siga o laço normalmente. Se não, espere o reset (`esperar` com timeout; não dispare nada nesse intervalo) e retome por `SendMessage` ao mesmo agente: `Retomada após falha de API: confira sua pasta, complete só o que falta (não duplique), grave o marcador e responda a linha de sempre.` Retomada por 429 não conta como tentativa nem como substituição.
- *Idempotência (já nos prompts):* antes de gravar a rodada, o agente verifica se `pedidos.md`/`respostas.md`, as linhas `P-NN-*` do log e o marcador já existem; se estiverem completos, só completa o que falta e responde a mesma linha.
- *Política de concorrência:* no máximo **2 casos simultâneos** (4 runs, até 4 agentes ativos), sempre com A e B (e C) do mesmo caso juntos. Estimativa de custo: ~7 rodadas × 2 a 3 runs × (Engenheiro + Mundo), o contexto do Mundo passa de 180k tokens no fim. Avaliadores: um por caso, 2 de cada vez.

**Passo 5. Avaliar (um Avaliador por caso, cego).** Quando todas as runs do par de um caso estiverem em `FIM` (ou INCOMPLETA) e os Mundos encerrados: `run_util.py render --caso <caso> --par 02 --papel avaliador` (cria `_cego\<caso>-02\X|Y|Z` e o mapa se ainda não existirem; se as runs mudarem depois, `run_util.py cegar --caso <caso> --par 02` recopia, mantendo o mapa) e `Agent`: `Leia e cumpra integralmente as instruções de <caminho>.` O avaliador roda estado, auditoria de sentinelas (por rótulo, com `--pasta-caso`), `simetria.py --cego`, `metricas_mundo.py`, pontua em duas passagens (sessão só na 2ª, liberada por `cegar --liberar-sessao`), registra o palpite de braço e grava `<caso>\avaliacao-run-02.md` (JSON com chaves de rótulo X/Y/Z) e `simetria-02.md`. Resposta: `AVALIACAO_PRONTA <caminho>`.

**Passo 6. Consolidar.** `python "$V2\ferramentas\consolidar.py"` grava `$V2\RESULTADO-v2.md`: tabela por par e caso, por caso (média das réplicas), covariáveis de esforço, reconhecimento, critérios N1 a N5 (agregado e por par), cegueira e veredito. Desfaz os rótulos pelo mapa. O orquestrador reporta ao usuário a tabela resumida, o veredito, as runs inválidas/incompletas e o que mais pesar das "Observações sobre a ferramenta" e "Ameaças". Não apague nada de `V2`.

**Passo 7. Arquivar o lote** (antes do par seguinte): `run_util.py arquivar-lote --par 02 --dry-run` e depois sem `--dry-run`. Move runs, avaliações, simetria, precedentes, LOTE-NOTAS-*, RESULTADO-v2.md, `_render`/`_cego` do par para `V2\_lote-02\`, copia os insumos do caso, remove só as junções `_work\*` do par (`rmdir` sem recursão) e grava `MANIFESTO.sha256` com o hash do conteúdo movido antes/depois (devem ser iguais) e o hash da árvore `V2`. Pilotos: `arquivar-piloto`.

## 9. Ameaças à validade remanescentes e mitigações

1. **Mesmo modelo em todos os papéis.** Viés de familiaridade. *Mitigação:* alias, Mundo só pelo oráculo, avaliador cego; interpretar **A − B**; opcional: modelo menor no engenheiro. Não é eliminável.
2. **Conhecimento prévio / reconhecimento do cenário.** Universal nos casos famosos. *Mitigação:* origem declarada, sentinelas classificadas, desconto, comparação com B, covariável de reconhecimento e, nas próximas rodadas, casos menos conhecidos ou anonimizados (seção 6).
3. **Oráculo reconstruído.** Há fatos RECONSTRUÍDOS e RUÍDO-INVENTADO. *Mitigação:* o avaliador sinaliza perguntas que dependem só de IDs reconstruídos.
4. **Oráculo fechado.** Espaço finito de perguntas. *Mitigação:* limite 12×6, níveis literais, relógio que custa tempo, "não sei" fora do oráculo, métricas de eficiência.
5. **Mundo LLM imperfeito.** Generoso, rígido ou desigual entre braços. *Mitigação:* regras R1-R13, catálogo congelado, relógio único e eventos como cronograma fixo, decomposição explícita, precedentes em caminho único (semeados em par novo), fidelidade amostrada, `simetria.py` e `ajuste_contrafactual`. *Resíduo:* o conteúdo do pedido denuncia o braço; dois Mundos LLM nunca são idênticos.
6. **Viés do avaliador.** *Mitigação:* cego ao braço (rótulos), duas passagens, palpite medido; recomendado: segunda avaliação independente em uma amostra. *Resíduo:* o estilo denuncia o braço.
7. **Instrumentação desigual.** A produz sessão; B só diário. *Mitigação:* mesmos formatos e mesmo critério de fechamento; o viés, se existir, reduz o ganho medido.
8. **Vazamento da ferramenta para o B.** *Mitigação:* instrução, proibição de ler `.claude\` e `tools\`, `vazamento_ferramenta` medido por script nas runs originais.
9. **Variância entre execuções.** *Mitigação:* pares de réplica (agregação por par e por caso, concordância de sinal), margem de 1 ponto.
10. **Simulação ≠ uso real.** Nenhum humano responde à entrevista da ferramenta. *Mitigação:* declarar na conclusão; validar depois com piloto humano.
11. **Limites arbitrários.** 12 rodadas, 6 alvos, `RMIN = 5`, custos de relógio. *Mitigação:* iguais nos braços; relatar quantas runs bateram no limite.
12. **Relógio.** Fixado no catálogo (2.5), não no julgamento do Mundo. *Resíduo:* a escolha dos custos pelo preparador é arbitrária, mas idêntica nos braços; o avaliador a questiona se decidir um caso.
13. **Parada livre / persistência.** Coberta pelo término simétrico, pelas covariáveis de esforço e pelo corte comum.
14. **Ferramenta mutável.** *Mitigação:* hashes (`hashes`, `ferramenta.sha256`, alerta no `estado`); C usa cópia congelada.
15. **Concorrência e API.** Agentes paralelos gravam em disco; limites de taxa. *Mitigação:* pasta própria por run, `_aliases.tsv` acrescentado só por `init` (série), no máximo 2 casos simultâneos, retomada idempotente.
16. **Alias não totalmente opaco.** Resíduo documentado na seção 4 (item 4).

## 10. Referências rápidas

- Prompts: `prompts\engenheiro-A.md` · `engenheiro-B-controle.md` · `engenheiro-C-ferramenta-v1.md` · `mundo.md` · `avaliador.md` · `preparador-acesso.md` (o bloco após `<!-- INICIO-PROMPT -->` é o texto a colar; `run_util.py render` substitui `{CASO} {RUN_ID} {PAR_ID} {PASTA_CASO} {PASTA_RUN} {PASTA_ENG} {PASTA_MUNDO} {PASTA_RUN_ALIAS} {PASTA_RUN_MUNDO} {RAIZ_FERRAMENTA} {WIKI_DIR} {ARQ_PRECEDENTES} {PASTA_CEGA} {ROTULOS} {MODO_ACESSO} {ARQ_ACESSO} {ARQ_ACESSO_BASE} {RMIN} {RMAX} {PMAX} {V2}`).
- Ferramentas: `run_util.py` (init, render, estado, esperar, validar-linha, verificar-acesso, cegar, hashes, arquivar-piloto, arquivar-lote) · `metricas_mundo.py` · `auditar_sentinelas.py` · `simetria.py` · `consolidar.py` · `smoke_v2.py` · `_comum.py` (relógio, seções do catálogo, UTF-8).
- Listas: `sentinelas\<caso>.txt`, `sentinelas\_ferramenta.txt`.
- Saídas: `<caso>\run-<par>-<braço>\{eng,_mundo}\...`, `<caso>\avaliacao-run-<par>.md`, `<caso>\simetria-<par>.md`, `_cego\<caso>-<par>\`, `RESULTADO-v2.md`; arquivos: `_lote-NN\`, `_piloto-00\`.
