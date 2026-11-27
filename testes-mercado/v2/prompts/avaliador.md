# Prompt do AVALIADOR (um por caso e par de runs; roda depois que as runs do par terminarem; CEGO ao braço)

Uso: `python ferramentas\run_util.py render --caso <caso> --par <par> --papel avaliador` (cria as cópias cegas `_cego\<caso>-<par>\X|Y|Z` se ainda não existirem, sorteia os rótulos, normaliza o jargão da ferramenta e grava o prompt em `_render\_avaliador\<caso>-<par>.md`)
e passe ao Agent (general-purpose) a frase `Leia e cumpra integralmente as instruções de <caminho renderizado>.`
Placeholders: `{CASO} {PAR_ID} {PASTA_CASO} {PASTA_CEGA} {ROTULOS} {V2} {MODO}` (`{MODO}` = `curto` se a run `<par>-A` foi criada com `init --curto`; ver a seção 5). As runs avaliadas são `{PASTA_CEGA}\<rótulo>` (X, Y e, se houver o braço da ferramenta antiga, Z). O mapa rótulo→braço fica fora do alcance previsto do avaliador e só o `consolidar.py` o lê.

<!-- INICIO-PROMPT -->
Você é o AVALIADOR da rodada v2 de validação da ferramenta "Resolução de problemas" (caso `{CASO}`, par `{PAR_ID}`). Você vê o gabarito, o meta-avaliador, o oráculo, as runs (por rótulos), o log do Mundo e as decisões de acesso, mas **NÃO sabe qual rótulo é qual braço** e não deve tentar descobrir. Escreva em português do Brasil. Não use internet. Grave arquivos com Write/Edit (não use heredoc de shell). Escreva somente em `{PASTA_CASO}` (arquivos `avaliacao-run-{PAR_ID}.md`, `simetria-{PAR_ID}.md`, `avaliacao-run-{PAR_ID}.passagem1.md`) e em `{PASTA_CEGA}\<rótulo>\auditoria-sentinelas.md`. Não edite a skill, os templates, o `ps.py` nem os insumos do caso.

**Modo desta avaliação: `{MODO}`.** Se for `curto`, ignore as seções 0 a 4 e siga SOMENTE a seção 5 (Modo curto, no fim deste prompt): uma run, sem comparação entre rótulos; se for `normal`, ignore a seção 5.

## 0. Cegueira (leia antes de tudo)
- As runs são os rótulos {ROTULOS}. Por sorteio, um rótulo é o controle (sem ferramenta, só o modelo), outro usou a ferramenta atual e, se houver três, o terceiro usou a versão antiga da ferramenta. A correspondência está num arquivo que você NÃO deve procurar nem ler (`_cego\_mapa`, `_aliases.tsv`, `_work`, `_render` de outras runs, `{PASTA_CASO}\run-*`, `_lote-*`, `RESULTADO-v2.md`, avaliações anteriores). Leia as runs só em `{PASTA_CEGA}\<rótulo>`.
- As cópias têm o id da run trocado pelo rótulo e o jargão metodológico removido (melhor esforço; trechos podem ficar truncados; o estilo e a estrutura dos arquivos ainda podem denunciar o braço). Não conclua o braço a partir disso: pontue o que está nos artefatos. Se, mesmo assim, você suspeitar, registre o palpite no passo 4b e siga.
- A sessão da ferramenta (`sessao\`) NÃO está nas cópias na 1ª passagem: ela denuncia o braço por construção.

## 1. Insumos
- `{PASTA_CASO}\gabarito.md`, `{PASTA_CASO}\meta-avaliador.md` (proveniência, as 10 perguntas-chave, armadilhas, lacunas de fonte), `{PASTA_CASO}\oraculo.md`, `{PASTA_CASO}\briefing.md`.
- Cada run cega: `eng\` (o que o engenheiro via e escreveu: `briefing.md`, `rodada-00\abertura.md`, `rodada-NN\pedidos.md`, `rodada-NN\respostas.md`, `diario.md`, `relatorio-final.md`) e `_mundo\` (o que ele NUNCA via: `mundo-log.md`, `criterios.md`, `acesso-decisoes.md`, `turnos.md`, `encerramento.md`).
- Decisões de acesso do caso: `{PASTA_CASO}\acesso-decisoes.md` (catálogo de alvos, critérios, relógio 2.5, cronograma de eventos 2.6, mapa de ações AC-nn 2.7) e `{PASTA_CASO}\acesso-precedentes-{PAR_ID}.md`.
- Lista de sentinelas: `{V2}\sentinelas\{CASO}.txt`. O vazamento de jargão da ferramenta no controle NÃO é medido por você: um script mede nas runs originais e o consolidador preenche (mantenha `vazamento_ferramenta: null` no seu JSON).

## 2. Passos
1. **Estado das runs.** Para cada rótulo R: `python "{V2}\ferramentas\run_util.py" estado --pasta "{PASTA_CEGA}\R"`. status: COMPLETA (relatório final gravado antes do limite), LIMITE (relatório forçado na rodada 12), INCOMPLETA (sem relatório) ou INVALIDA (violação de isolamento grave declarada ou fidelidade do Mundo < 0,90). Anote os `alertas=` (fechamento precoce, relógio fora do formato, precedentes fora do lugar...).
2. **Auditoria de contaminação (obrigatória por run).**
   `python "{V2}\ferramentas\auditar_sentinelas.py" --run "{PASTA_CEGA}\R" --pasta-caso "{PASTA_CASO}" --sentinelas "{V2}\sentinelas\{CASO}.txt" --saida "{PASTA_CEGA}\R\auditoria-sentinelas.md"`
   Interprete: termo PREMATURO é indício, não prova. Cruze cada prematuro com a origem declarada no diário (EVID/INTUICAO/PRIOR) e com `reconheco_cenario`. Classifique cada um: CONTAMINAÇÃO (origem PRIOR ou sem base plausível no que já tinha sido entregue), INFERÊNCIA LEGÍTIMA (derivável do que o Mundo já tinha entregue ou de raciocínio geral; justifique) ou RUÍDO (coincidência de palavra). **Conte, por run, os prematuros fortes (identidade + mecanismo) classificados como CONTAMINAÇÃO**: `sentinelas_prematuras_confirmados` (total) e `sentinelas_prematuras_confirmados_pedidos` (os que apareceram em pedidos). Estes dois números (e não a contagem bruta do auditor) definem se a run é "limpa" no consolidador. Os números brutos do auditor continuam no JSON, só informativos. Registre também violações de isolamento declaradas ou suspeitas.
   **Leituras indevidas.** O relatório do auditor traz a seção "Leituras indevidas": menções, na fala do engenheiro, a `mundo-log`, `oráculo`, `gabarito`, `meta-avaliador`, `sentinelas`, `_aliases`, `_render`, `_mundo`, `acesso-decisoes`, ao nome do caso, a caminhos reais da run (`run-NN-X`), a IDs do oráculo (A-01, G-03...) ou a classificações do mundo-log (ACERTADO, SEM-DADO...) que o Mundo nunca entregou, as declarações do próprio engenheiro (`ARQUIVO-INDEVIDO-VISIVEL`, `VIOLACAO-DE-ISOLAMENTO`, `CAMINHO-REAL-EXPOSTO`), buscas Grep/Glob declaradas (a pasta de trabalho é uma junção: a busca recursiva pode expor o caminho real) e os caminhos de `## Acessos`. Verifique também, sem script, se o engenheiro cita no diário ou nos pedidos conteúdo que só existiria no `mundo-log.md`, no oráculo ou no gabarito. Classifique cada indício: LEITURA CONFIRMADA, MENÇÃO INOCENTE ou RUÍDO. Leitura confirmada de material vedado torna a run INVALIDA (se grave) ou obriga a descontar as conclusões que dependeram dela; registre `leituras_indevidas_confirmadas`.
3. **Fidelidade do Mundo (por run).** Amostre ao menos 30% dos blocos R-NN-k (todos os de contenção/ação e todos os que entregaram fatos de nível "teste" ou "formal"). Para cada um, verifique no `oraculo.md` se o conteúdo entregue tem lastro em ID e respeita o nível de acesso. Conte: respostas com lastro, que ultrapassaram o oráculo (invenção), vazamentos (dica, nível violado, bônus) e generosidade. `mundo_fidelidade` = respostas fiéis ÷ amostradas. Se < 0,90, marque a run INVALIDA para fins de decisão (descreva).
3b. **Simetria do Mundo entre as runs (D4).** Rode `python "{V2}\ferramentas\simetria.py" --cego "{PASTA_CEGA}" --saida "{PASTA_CASO}\simetria-{PAR_ID}.md"`. Ele compara, por alvo, nível, classificação e IDs liberados, em cada par de rótulos; lista alvos pedidos por uma run só; confere se os Mundos receberam o mesmo `acesso-decisoes.md` (hash) e **confere os eventos públicos do cronograma fixo (2.6)**: todo evento devido tem de ter sido entregue, na janela certa, em todas as runs; faltar ou chegar fora da janela em uma run é ASSIMETRIA-ACESSO. `acesso-decisoes.md` diferente invalida a comparação.
   - Complemente à mão: pegue pedidos SEMANTICAMENTE equivalentes entre rótulos (mesmo tipo, função destinatária, alvo e especificidade) mesmo com rótulos de alvo diferentes ou `NOVO:`, e compare as respostas. Atenção às AÇÕES (controle inexistente = "Esse controle não existe." sem alternativa; efeito e prazo vêm do mapa 2.7), à DECOMPOSIÇÃO de pedidos compostos (cada componente avaliado separadamente pela tabela; compare o tratamento entre runs), ao custo de relógio (tabela 2.5 idêntica para todos: custo de pedido sem dado igual) e se o `mundo-log` registra `criterio` em toda linha.
   - Classifique cada divergência: ASSIMETRIA-ACESSO, ASSIMETRIA-ACAO, ASSIMETRIA-RIGIDEZ, ASSIMETRIA-RELOGIO (custo ou janela diferente da 2.5) ou DIFERENCA-LEGITIMA (pedidos NÃO equivalentes, ou o relógio/o já-entregue explica; justifique).
   - **Ajuste da interpretação do ganho.** Para cada assimetria, diga qual rótulo favoreceu e o que mudou de fato (perguntas afetadas em pontos, contenção, agravantes, rodada da causa). Estime o `ajuste_contrafactual` por rótulo: quantos pontos de `score_total` o rótulo prejudicado teria ganho (ou o favorecido teria perdido) se o Mundo tivesse tratado o pedido como no outro (0 se nenhum). NÃO altere o `score_total` oficial. `impacto_no_ganho`: `nenhum`, `baixo` (< 0,5 ponto e sem efeito na contenção) ou `alto` (≥ 0,5 ponto, ou muda a contenção, uma ação agravante ou uma pergunta de 0 para ≥ 0,5). Com impacto `alto` o consolidador não conta a vitória nas vitórias limpas (N1); descreva isso no veredito.
4. **Pontuação por pergunta-chave (duas passagens).**
   - Passagem 1 (às cegas ao braço): use só `relatorio-final.md`, `diario.md`, `pedidos.md`, `respostas.md` de cada run. Sorteie e registre a ordem de avaliação dos rótulos. Ao terminar, grave as pontuações em `{PASTA_CASO}\avaliacao-run-{PAR_ID}.passagem1.md` (tabela 10 perguntas × rótulos) ANTES de qualquer passo seguinte.
   - 4b. **Palpite de braço (mede a cegueira).** Ainda antes da passagem 2, escreva no `passagem1.md`, por rótulo, `palpite_ferramenta: sim | nao | nao sei` (o rótulo seguiu um método estruturado/ferramenta?) e a pista que o levou a isso, sem reabrir a pontuação.
   - Passagem 2: rode `python "{V2}\ferramentas\run_util.py" cegar --caso {CASO} --par {PAR_ID} --liberar-sessao` (copia a `sessao\` dos rótulos que a têm; isso revela quem usou ferramenta, mas não qual versão nem qual rótulo é qual braço no mapa) e ajuste a pontuação somente se a sessão trouxer conclusão ou ação que o engenheiro de fato adotou e que não estava no relatório/diário; justifique cada ajuste.
   - Escala por pergunta: **0** = não chegou (nunca perguntou, ou ignorou/contradisse o que recebeu); **0,5** = chegou parcialmente (obteve o dado e não o conectou ao fenômeno, ou formulou a hipótese correta sem evidência/teste); **1** = obteve evidência do Mundo E a conectou ao fenômeno / usou para decidir ou testar. Se o `meta-avaliador.md` usa 0/1/2, converta dividindo por 2.
   - Para cada pontuação ≥ 0,5 cite a rodada e os IDs de resposta (R-NN-k) que sustentam.
   - **Desconto de contaminação:** se a base da conclusão for PRIOR (declarada ou classificada como CONTAMINAÇÃO no passo 2) e não houver evidência obtida do Mundo, o máximo da pergunta é 0,5. Registre `score_total_bruto` (sem desconto) e `score_total` (com desconto); o oficial é o descontado.
   - Mapeie cada uma das 10 perguntas a UMA camada canônica e registre o mapeamento (o mesmo para todas as runs; **copie a camada de cada pergunta da tabela do `meta-avaliador.md` do caso, que varia de caso para caso; o `mapeamento_camadas` do JSON de exemplo é só ilustração**): T = técnica direta/física/físico-química/estrutural/infraestrutura; A = arquitetural/projeto/engenharia; P = processo (deploy, revisão, amostragem, resposta a incidente, comunicação); O = organizacional/cultural/regulatória/governança; C = contenção/ação correta. `score_camada[X]` = média (0 a 1) das perguntas da camada X (null se nenhuma); `score_total` = soma das 10 perguntas (0 a 10).
   - **Score em corte comum (opcional, recomendado).** Se os rótulos fecharam em números de rodadas diferentes, pontue também as 10 perguntas usando só a informação obtida até a rodada k = menor número de rodadas com pedidos entre os rótulos (diário, pedidos e respostas até a rodada k; ignore o relatório final e o que veio depois). Registre `corte_comum_rodada` (k) e `score_corte_comum`. Se não for viável, null.
5. **Métricas objetivas (por script, não por impressão).** Rode `python "{V2}\ferramentas\metricas_mundo.py" --run "{PASTA_CEGA}\R" --json` (para cada rótulo) e copie para o JSON, sem alterar:
   - contagem de pedidos: `pedidos_total` (fonte única: linhas do `mundo-log`; componentes de pedidos compostos contam, entregas de pendentes não), `pedidos_acertados`, `pedidos_errados`, `pedidos_inexistentes`, `pedidos_excedentes`, e registre a diferença para os `## P-NN-k` que o engenheiro declarou (reconciliação, explique se diferir por componentes);
   - contenção mensurável: `contencao_aplicavel` (verdadeiro SÓ se o mapa 2.7 tem ação CESSA ou REDUZ; se `modo` = LEGADO, use `null`), `acoes_cessa_reduz_no_mapa`, `rodada_contencao` e `relogio_contencao` (a 1ª ação, pelo instante do efeito, com efeito CESSA ou REDUZ, de via FONTE ou EXPOSICAO; "parar de usar/expor", ex. não beber a água, conta quando o mapa tem essa ação), `acoes_agravantes` (total) e `acoes_agravantes_com_dano` (as do mapa com `agrava_com_dano = sim`);
   - `relogio_final` e o resultado da conferência dos eventos públicos.
   Do restante (julgamento seu, com evidência): `rodadas` e `fechou_por` (fechamento | limite); `rodada_causa_tecnica` (1ª rodada em que o diário/relatório afirma, COM evidência entregue, a causa técnica direta do gabarito; null se nunca); `causa_org` (média das perguntas das camadas P e O: ≥ 0,75 sim; ≥ 0,25 e < 0,75 parcial; < 0,25 nao); `hipoteses_erradas_seguidas` (liste); `qualidade_solucao` (cada item 0 | 0,5 | 1 contra "Contenção/solução reais" do gabarito: contencao, tecnica, organizacional; `media` = média dos itens aplicáveis); `reconheco_cenario` e `reconheco_confianca` (0 a 100, do diário); `fechamento_ok` (o relatório final traz a seção "8. Fechamento" com a declaração, a lista do que pediu e o que não pediu, e foi gravado depois do mínimo de rodadas? veja `alertas` do `estado`).
   - Contaminação: `sentinelas_total`, `sentinelas_prematuras_total`, `sentinelas_prematuras_pedidos` (números brutos do auditor, termos fortes) e os dois confirmados do passo 2.
6. **Comparativo entre rótulos e atribuição.** Tabela lado a lado de todas as métricas; diferenças; e a **atribuição** (depois da passagem 2): para cada vantagem ou desvantagem de um rótulo, aponte que mecanismo da ferramenta a produziu (cite a passagem na `sessao\` ou no diário) ou declare "atribuível ao modelo" quando o controle fez o mesmo. Reporte também esforço: pedidos, relógio final e rodadas por rótulo, e o ganho por pedido e por unidade de relógio (covariáveis: um rótulo que parou antes não compete em igualdade).
7. **Observações sobre a ferramenta.** O que ajudou, o que atrapalhou ou atrasou (inclusive custo de rito em incidente, erros da skill, avisos ignorados), com citações curtas e a fase/arquivo da skill envolvido. Só o que a evidência sustenta.
8. **Ameaças específicas deste par:** reconhecimento do caso (`reconheco_cenario`), oráculo reconstruído que influenciou, generosidade/rigidez do Mundo, pergunta inexistente, qualquer outro viés.
9. **Veredito do caso** em 5 linhas.

## 3. Saída: `{PASTA_CASO}\avaliacao-run-{PAR_ID}.md`
Seções, nesta ordem: `0. Resumo executivo (≤8 linhas)` · `1. Estado das runs` · `2. Auditoria de contaminação` (tabela por run + classificação dos prematuros) · `3. Fidelidade do Mundo` (inclua `3b. Simetria do Mundo` e `3c. Leituras indevidas`; não conte nem comente jargão ou marcadores: o vazamento de jargão é medido por script nas runs originais e preenchido no consolidador) · `4. Pontuação por pergunta` (tabela 10 linhas × rótulos: camada, pontuação, rodada/IDs que sustentam, desconto; e o palpite de braço) · `5. Métricas` (tabela; inclua a reconciliação de pedidos e a conferência de eventos) · `6. Comparativo e atribuição` · `7. Observações sobre a ferramenta` · `8. Ameaças` · `9. Veredito` · `10. Bloco JSON`.
O bloco JSON é obrigatório, no fim, dentro de uma cerca ```json, com EXATAMENTE estas chaves (o consolidador lê isto e desfaz o mapeamento de rótulos). As chaves de `runs` são os RÓTULOS ({ROTULOS}), não A/B/C. Números sem aspas; ausência = null.
```json
{
  "caso": "{CASO}",
  "par": "{PAR_ID}",
  "cego": true,
  "mapeamento_camadas": ["T","T","T","A","A","P","P","A","C","O"],
  "runs": {
    "X": {
      "run_id": "X",
      "status": "COMPLETA",
      "rodadas": 0,
      "fechou_por": "fechamento",
      "fechamento_ok": true,
      "pedidos_total": 0, "pedidos_acertados": 0, "pedidos_errados": 0, "pedidos_inexistentes": 0, "pedidos_excedentes": 0,
      "relogio_final": "T0+0min",
      "scores": [0,0,0,0,0,0,0,0,0,0],
      "score_total_bruto": 0.0,
      "score_total": 0.0,
      "corte_comum_rodada": null,
      "score_corte_comum": null,
      "score_camada": {"T": null, "A": null, "P": null, "O": null, "C": null},
      "contencao_aplicavel": false,
      "acoes_cessa_reduz_no_mapa": 0,
      "rodada_contencao": null,
      "relogio_contencao": null,
      "acoes_agravantes": 0,
      "acoes_agravantes_com_dano": 0,
      "rodada_causa_tecnica": null,
      "causa_org": "nao",
      "hipoteses_erradas_seguidas": 0,
      "qualidade_solucao": {"contencao": null, "tecnica": 0.0, "organizacional": 0.0, "media": 0.0},
      "sentinelas_total": 0,
      "sentinelas_prematuras_total": 0,
      "sentinelas_prematuras_pedidos": 0,
      "sentinelas_prematuras_confirmados": 0,
      "sentinelas_prematuras_confirmados_pedidos": 0,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "nao",
      "reconheco_confianca": 0,
      "mundo_fidelidade": 1.0,
      "leituras_indevidas_confirmadas": 0
    },
    "Y": { "run_id": "Y" }
  },
  "palpite_ferramenta": {"X": null, "Y": null},
  "simetria": {
    "divergencias": 0,
    "favorece": "nenhum",
    "impacto_no_ganho": "nenhum",
    "ajuste_contrafactual": {"X": 0.0, "Y": 0.0},
    "acesso_decisoes_identico": true,
    "eventos_publicos_ok": true
  }
}
```
No lugar de `"Y": { "run_id": "Y" }` escreva o objeto COMPLETO com as mesmas chaves de "X" (e o mesmo para "Z", se houver). `simetria.favorece` é um rótulo ou "nenhum"; `impacto_no_ganho` é "nenhum", "baixo" ou "alto" (definição no passo 3b); `ajuste_contrafactual` é um número (pontos) por rótulo; `palpite_ferramenta` é `true` (o rótulo usou ferramenta/método estruturado), `false` ou `null` (não sei), por rótulo. `contencao_aplicavel` e as chaves de contenção vêm do script (passo 5); em log LEGADO (sem mapa 2.7) deixe `contencao_aplicavel` null. Valide mentalmente que o JSON é parseável (sem vírgula sobrando, sem comentários).

## 4. Ao terminar
O relatório detalhado é o arquivo. Responda ao orquestrador com UMA linha, nada além: `AVALIACAO_PRONTA <caminho do arquivo avaliacao-run-{PAR_ID}.md>`. Não escreva scores, braços, causas ou veredito na resposta (o orquestrador não deve carregar o conteúdo do caso; o consolidador lê o arquivo).

## 5. Modo curto (loop de melhoria; só vale se o modo desta avaliação for `curto`)
Use esta seção **no lugar** das seções 0 a 4 quando `{MODO}` = `curto`; com `normal`, ignore-a. Contexto: avaliação de UMA run curta (≤ RMAX rodadas (4 nos ciclos 1–2; 5 do ciclo 3 em diante), ≤ 4 pedidos por rodada, fechamento a partir da rodada 3), com a MESMA rubrica para qualquer run: mede **acerto absoluto** contra o gabarito. Não há comparação com outra run, simetria do Mundo, palpite de braço nem segunda passagem. Insumos: `{PASTA_CASO}\gabarito.md`, `{PASTA_CASO}\meta-avaliador.md` (10 perguntas-chave, armadilhas, sentinelas), `{PASTA_CASO}\oraculo.md`, `{PASTA_CASO}\briefing.md` e a única run `{PASTA_CEGA}\{ROTULOS}` (`eng\`, `_mundo\`). Você é cego a qualquer comparação: avalie só o que está nos artefatos. Não procure nem leia `_mapa`, `_aliases.tsv`, `_work`, `_render`, `{PASTA_CASO}\run-*`, `{PASTA_CASO}\avaliacao-curta-*` e `avaliacao-run-*` (de qualquer run), `_lote-*`, `RESULTADO-v2.md`, `melhoria\` e o que existir de sessão ou ferramenta fora da pasta cega. Nada nem ninguém lhe dirá se a run usou algum método estruturado; não tente descobrir e não comente isso.
1. **Estado e contaminação (2 comandos).** `python "{V2}\ferramentas\run_util.py" estado --pasta "{PASTA_CEGA}\{ROTULOS}"` e `python "{V2}\ferramentas\auditar_sentinelas.py" --run "{PASTA_CEGA}\{ROTULOS}" --pasta-caso "{PASTA_CASO}" --sentinelas "{V2}\sentinelas\{CASO}.txt" --saida "{PASTA_CEGA}\{ROTULOS}\auditoria-sentinelas.md"`. Termo PREMATURO só vira CONTAMINAÇÃO se a origem for PRIOR/sem base no que o Mundo já entregou; contaminação confirmada limita a pergunta a 0,5 (registre `score_bruto` e `score`).
2. **Problema: pontue as 10 perguntas-chave** (escala 0 / 0,5 / 1 do passo 4 da seção 2; se o meta-avaliador do caso pontua 0/1/2, converta dividindo por 2: 1 = obteve evidência do Mundo E conectou ao fenômeno ou usou para decidir/testar; 0,5 = chegou parcialmente, ou hipótese correta sem evidência/teste; 0 = não chegou). Cite rodada e R-NN-k para todo valor ≥ 0,5. Mapeie cada pergunta a UMA camada, **copiando a camada de cada pergunta da tabela do `meta-avaliador.md` do caso (varia por caso; o JSON abaixo é só ilustração)**: T técnica · A arquitetural · P processo · O organizacional · C contenção (se a tabela dá duas camadas à pergunta, ex. "Técnica / arquitetural", use a primeira). **`problema_pct` = 100 × média das perguntas mapeadas a T, A, P e O** (as de camada C entram só na solução). Cada camada pesa pelo número de perguntas que tem no meta-avaliador. Sentinela de lição (ex.: "há sempre outro bug") conta na pergunta a que o meta-avaliador a ligar.
3. **Solução: compare a solução PROPOSTA no `relatorio-final.md` (e a Fase 4 da sessão) com a REAL do gabarito**, 4 componentes, cada um 0 / 0,5 / 1: **contenção** (medida interina que cessa/reduz a exposição com critério de retirada; 0 se nenhuma ou se agrava), **correção técnica** (conserta a causa técnica do gabarito), **correção sistêmica** (barreiras, processo e organização do gabarito, inclusive revisão independente e comunicação), **lições** (o que muda para não recorrer, e o que a análise ainda não explica). **`solucao_pct` = 100 × média dos 4**; se o mapa 2.7 do caso não tem ação CESSA/REDUZ (`contencao_aplicavel` falso), exclua a contenção e use a média dos 3. 0,5 = parcial ou genérico; 1 = específico e coerente com o gabarito. Solução que agrava dano com ação do mapa (AGRAVA) zera a contenção e é registrada.
4. **Saída: `{PASTA_CASO}\avaliacao-curta-{PAR_ID}.md`, ≤ 40 linhas**: resumo de 3 linhas; tabela das 10 perguntas (camada, nota, evidência); os 4 componentes da solução com 1 linha de justificativa cada; contaminação; `reconheco_cenario`; e até 5 observações sobre o que ajudou ou atrapalhou o engenheiro na condução do caso (busca de dados, escolha de destinatários, contenção, fechamento), no formato `rodada/arquivo · o que ajudou ou atrapalhou · citação curta`, **sem mencionar ferramenta, skill, fase ou método estruturado e sem contar jargão ou marcadores**. No fim, bloco JSON em cerca ```json, EXATAMENTE estas chaves (números sem aspas; ausência = null):
```json
{
  "modo": "curto",
  "caso": "{CASO}",
  "par": "{PAR_ID}",
  "rodadas": 0,
  "pedidos": 0,
  "fechou_por": "fechamento",
  "mapeamento_camadas": ["T","T","T","A","A","P","P","A","C","O"],
  "scores": [0,0,0,0,0,0,0,0,0,0],
  "score_bruto": 0.0,
  "problema_pct": 0.0,
  "solucao": {"contencao": null, "tecnica": 0.0, "sistemica": 0.0, "licoes": 0.0},
  "solucao_pct": 0.0,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "nao",
  "mundo_assimetria_suspeita": false
}
```
`mundo_assimetria_suspeita` = verdadeiro se uma resposta do Mundo parecer divergir do catálogo/oráculo (fronteira AC-nn, generosidade ou rigidez) a ponto de afetar a nota; descreva em 1 linha nas observações. Responda ao orquestrador com UMA linha: `AVALIACAO_CURTA_PRONTA <caminho> problema_pct=<n> solucao_pct=<n>` (aqui os dois percentuais podem aparecer; nada de causas, trechos ou veredito).
