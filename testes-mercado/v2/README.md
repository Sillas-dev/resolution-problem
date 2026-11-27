# Rodada v2 de validação (engenheiro cego × mundo × avaliador cego, com controle e ferramenta v1)

Mede se a ferramenta `/resolver-problema` (com as melhorias de `..\ANALISE-FALHAS-FERRAMENTA.md`) leva ao desfecho dos casos reais **e** se faz isso melhor que o mesmo modelo sem ela (braço B) e que a versão antiga dela (braço C). Desenho, métricas e critérios: `PROTOCOLO-v2.md`. O que a revisão v2.1 corrigiu depois do lote 01 e como foi testado: `PROTOCOLO-CORRECOES.md`.

## Como rodar (resumo; detalhes em `PROTOCOLO-v2.md`, seção 8)

1. `python ferramentas\smoke_v2.py` (fumaça sintética, deve dar 0 falhas) e `python ferramentas\run_util.py hashes --gravar` (congela a ferramenta A e a v1 do braço C). Valide as sentinelas: `auditar_sentinelas.py --verificar <pasta_caso> --sentinelas sentinelas\<caso>.txt`.
2. **Catálogo por caso** (uma vez): `run_util.py render --caso <caso> --papel preparador-acesso`, um `Agent` com o arquivo e `run_util.py verificar-acesso --caso <caso>`. Gera/complementa `<caso>\acesso-decisoes.md` com **2.5 relógio e âncora T0**, **2.6 cronograma de eventos públicos** e **2.7 mapa de ações AC-nn**. Sem isso o `init` recusa. Dos 5 catálogos do lote 01, Knight, Therac e VW já ganharam 2.5-2.7; **Hyatt e Flint ainda só têm 2.1-2.4**: rode o preparador em modo COMPLEMENTO (não altera 2.1-2.4) antes de usá-los.
3. Por caso e braço: `run_util.py init --caso <caso> --run 02-A` (e `02-B`; `02-C` = ferramenta v1, copiada e hasheada para dentro da pasta do engenheiro). Cria `eng\` (única visível ao engenheiro, pelo alias `_work\w...`) e `_mundo\` (Mundo e avaliador), mais o alias `_work\m...` do Mundo.
4. `run_util.py render --caso <caso> --run 02-A --papel engenheiro-A|engenheiro-B-controle|engenheiro-C-ferramenta-v1|mundo` (o papel tem de ser o do braço).
5. Suba os Mundos (`Agent`, background; "Leia e cumpra as instruções de <arquivo>"); quando responderem `MUNDO_PRONTO`, suba o Engenheiro da mesma run. No máximo 2 casos simultâneos.
6. Laço: `run_util.py estado --caso <caso> --run <id>` diz de quem é a vez (`AGUARDAR` = o agente ainda não gravou o marcador de fim de turno: espere a notificação; `esperar` faz a espera dentro do script). `SendMessage` curto ao Mundo ou ao Engenheiro. Só a **primeira linha** da resposta de um agente vale (`validar-linha`); os relatórios vão para arquivo. Máx. 12 rodadas, 6 alvos por rodada, fechamento só após 5 rodadas e a declaração de fechamento (igual em A, B e C).
7. Falha de API (429): não é agente perdido; veja `estado`, espere o reset e retome por `SendMessage` (os prompts são idempotentes).
8. Por caso, `run_util.py render --caso <caso> --par 02 --papel avaliador`: cria as cópias cegas `_cego\<caso>-02\X|Y|Z` (rótulos sorteados, jargão normalizado, mapa em `_cego\_mapa`). O avaliador roda a auditoria, `simetria.py --cego`, `metricas_mundo.py`, pontua às cegas e grava `<caso>\avaliacao-run-02.md` (JSON por rótulo).
9. `python ferramentas\consolidar.py` grava `RESULTADO-v2.md`: por par e agregado (lote corrente + `_lote-*`), desfaz os rótulos, N1 a N5, covariáveis de esforço (pedidos, relógio, ganho por pedido e por relógio, corte comum), reconhecimento do cenário, cegueira do avaliador e veredito.
10. `run_util.py arquivar-lote --par 02 [--dry-run]` ao fim do lote (move para `_lote-02\`, nada é apagado, hash antes/depois em `MANIFESTO.sha256`). Piloto: `arquivar-piloto`.
11. **Modo curto (loop de melhoria, `..\..\melhoria\LOOP.md`):** `run_util.py init --caso <caso> --run 3N-A --curto` marca a run (`_mundo\modo.txt`) e passa a valer RMAX=4 (ciclos 1–2) ou 5 (ciclo 3 em diante), PMAX=4, RMIN=3, só braço A; `render` do avaliador usa a seção 5 de `prompts\avaliador.md` (problema % e solução %, sem comparação A×B). O modo normal (8/5/5) não muda. Ciclos 1–7 do loop = pares 31–37 (`run-3N-A`); o **ciclo 8 planejado** (Knight, F7) usa o par 38 (`run-38-A`, fora da faixa 40–59 da Fase 2, sem mudar `_comum.py`); a cópia cega dos ciclos normais **inclui** `sessao\`. Teste sem agentes: `python ferramentas\smoke_curto.py` (e `smoke_v2.py`).
12. **Fase 2 do loop (repetições e controle, `..\..\melhoria\LOOP.md` seção 8):** ids na tabela `_comum.FASE2_IDS` (41–46-A reps, 47–49-B controles, 50-A reserva, 56/57-B controles opcionais de casos novos). `run_util.py init --caso C --run 47-B --curto --braco B` cria o controle em modo curto (5×4; `render --papel engenheiro-B-controle`; sem `sessao\` nem `ferramenta.sha256`); o `acesso-decisoes.md` do caso é **copiado** (nunca regenerado) e as linhas `NOVO:` do `acesso-precedentes-3N.md` do ciclo de origem são herdadas. A cópia cega do avaliador **não inclui `sessao\`** (marca `cego_sessao=nao` em `_mundo\modo.txt`); `cegar --liberar-sessao` a libera depois da nota. `run_util.py conferir-c4 --caso C --run ID` confere a contagem PROT-C4b (log do Mundo × cabeçalhos `P-NN-k` de `pedidos.md` × `encerramento.md`; saída 11 = achados). Teste sem agentes: `python ferramentas\smoke_fase2.py`.
13. **R3 enxuto (`..\..\melhoria\RELATORIO-R3-ENXUTO.md`):** ids 60–71 (A-F7 60/61 Ariane, 64/65 Gimli, 68/69 Takata; B novos 62/63, 66/67, 70/71) em `_comum.FASE2_IDS`, `PARES_FASE2 = range(40, 72)`; mesmo `init --curto [--braco B]` e `render` dos itens 11-12. Macetes: o avaliador (`promptsvaliador.md` seção 5) copia as camadas do `meta-avaliador.md` do caso e não lê notas de outras runs; `normalizar_texto` **remove** o jargão da ferramenta na cópia cega (antes virava `[termo-metodologico]`, marcador só do braço A); a reavaliação cega de 47/48/49-B entra como linha `ciclo=R3` (`loop_util.py registrar-f2 --ciclo R3`) e a análise usa `..\..\melhoriaerramentasariancia.py --ciclo-f2 R3 --sem-ciclo` ou `analise_r3_enxuto.py`; conferir os hashes de `..\..\melhoria\pre-registro\R3-enxuto.hashes.txt` antes de cada onda. Cuidado: o Grep do engenheiro resolve a junção `_work\w…` e mostra o caminho real da run (nome do caso).

## Estrutura

```
PROTOCOLO-v2.md          objetivo, hipóteses, desenho, mecânica, métricas, orquestração, ameaças
PROTOCOLO-CORRECOES.md   o que a revisão v2.1 mudou, por item, e como foi testado
prompts\                 engenheiro-A.md · engenheiro-B-controle.md · engenheiro-C-ferramenta-v1.md · mundo.md · avaliador.md · preparador-acesso.md (texto após <!-- INICIO-PROMPT -->)
ferramentas\             run_util.py · metricas_mundo.py · auditar_sentinelas.py · simetria.py · consolidar.py · smoke_v2.py · _comum.py
sentinelas\              <caso>.txt (@identidade/@mecanismo/@analitico) · _ferramenta.txt
<caso>\                  briefing.md · gabarito.md · oraculo.md · meta-avaliador.md · acesso-decisoes.md (+ .base.md) · acesso-precedentes-<par>.md · run-<par>-<braço>\{eng,_mundo} · avaliacao-run-<par>.md · simetria-<par>.md
_work\ _render\ _cego\ _aliases.tsv   criados pelo run_util (aliases opacos, prompts renderizados, cópias cegas + mapa, mapa alias→run)
_lote-01\                lote 01 arquivado (runs, avaliações, simetria, LOTE-NOTAS, RESULTADO, MANIFESTO.sha256)
_piloto-00\              piloto arquivado (fora da análise)
RESULTADO-v2.md          saída do consolidador (todos os pares)
```

## Macetes (o que, se omitido, quebra a replicação)

- **Relógio único:** só vale o `acesso-decisoes.md` (2.5): `T0+<n>min|h|d`, sem datas de calendário, custos fixos iguais para todos os braços; o `verificar-acesso` falha sem âncora ou sem a tabela. Eventos públicos são cronograma fixo (2.6), entregues a todas as runs.
- **Ações AC-nn:** uma só nomenclatura (2.7) com efeito CESSA/REDUZ/AGRAVA/NEUTRA e via FONTE/EXPOSICAO; `contencao_aplicavel` só é verdadeiro se existir CESSA/REDUZ no mapa; N4 é n/a se menos de 2 casos aplicáveis.
- **Run limpa** depende da classificação do avaliador (`sentinelas_prematuras_confirmados`), não da contagem bruta.
- **Braço C:** não invoca a ferramenta `Skill`; usa só `eng\ferramenta-v1\` (cópia hasheada). A CLI v1 não tem `--dir`; a wiki vem de `PS_WIKI_DIR`.
- **Avaliador cego:** nunca leia `_cego\_mapa` antes de a avaliação estar gravada; o `consolidar.py` é o único a ler.
- **Marcadores `FIM-TURNO-*`:** são a última escrita do turno; sem eles o `estado` não passa a vez. Runs antigas (sem `turnos.md`) funcionam no modo legado.
- **Console Windows:** os scripts saem em UTF-8; no PowerShell fixe `[Console]::OutputEncoding` em UTF-8 (ou use Git Bash).
- Comando `sleep` isolado é bloqueado no ambiente: use `run_util.py esperar`.

## Casos e estado (2026-11-05)

Todos os 10 casos têm briefing, gabarito, oráculo, meta-avaliador e `sentinelas\<caso>.txt`. Catálogo = `<caso>\acesso-decisoes.md`; "2.5-2.7" = relógio/âncora T0, cronograma de eventos públicos e mapa AC-nn, conferido por `run_util.py verificar-acesso --caso C` (OK em 2026-11-05 para os 8 marcados "ok"). Casos de ciclo (31–37) e da campanha têm o catálogo gerado pelo `preparador-acesso` do próprio ciclo (2.1-2.7 de uma vez).

| Caso | Catálogo 2.1-2.4 | Catálogo 2.5-2.7 | Runs / uso |
|---|---|---|---|
| knight-capital-2012 | ok (lote 01) | **ok** (gerado para o par 02; 102 IDs, 22 eventos, 13 AC-nn, 4 CESSA/REDUZ) | par 01 (`_lote-01\`), par 02 (02-A/B); **ciclo 8 planejado: `38-A` com a F7** (`..\..\melhoria\LOOP.md` seção 9) |
| therac-25 | ok (lote 01; fronteira AC-03/AC-04 corrigida em 2026-11-03) | **ok** (par 02) | par 01, par 02, ciclo 1 (`31-A`) |
| vw-dieselgate-2014 | ok (lote 01) | **ok** (gerado no ciclo 2) | par 01, ciclo 2 (`32-A`) |
| hyatt-regency-1981 | ok (lote 01) | **pendente** (rodar `preparador-acesso` antes de qualquer `init`) | só par 01 |
| flint-water-2014 | ok (lote 01) | **pendente** (idem) | só par 01 |
| ariane-5-voo-501 | ok (preparador do ciclo 3) | **ok** (116 IDs; sem CESSA/REDUZ ⇒ solução em 3 componentes) | ciclo 3 (`33-A`, F4), campanha `41-A`, `44-A`, controle `47-B` |
| takata-airbag | ok (ciclo 4) | **ok** (188 IDs; 12 CESSA/REDUZ) | ciclo 4 (`34-A`), `42-A`, `45-A`, `48-B` |
| gimli-glider-1983 | ok (ciclo 5) | **ok** (167 IDs; 9 CESSA/REDUZ) | ciclo 5 (`35-A`), `43-A`, `46-A`, `49-B` |
| equifax-2017 | ok (ciclo 6) | **ok** (165 IDs; 10 CESSA/REDUZ) | ciclo 6 (`36-A`, F6) |
| tylenol-1982 | ok (ciclo 7) | **ok** (178 IDs; 8 CESSA/REDUZ) | ciclo 7 (`37-A`, F6) |

**Estado final:** lote 01 (par 01, A e B) e par 02 (Knight e Therac) concluídos e arquivados/avaliados (`RESULTADO-v2.md`, `RELATORIO-V2-FINAL.md`, `RELATORIO-REPLICA-02.md`); o loop de melhoria (ciclos 1–7) e a Fase 2 (campanha com controle B n=1 em Ariane, Takata e Gimli) usaram esses artefatos em modo curto e estão **encerrados** (`..\..\melhoria\RELATORIO-FASE2.md`). O protocolo e os prompts já foram exercitados com agentes reais (não só fumaça). **Em aberto:** o R3 enxuto terminou em 2026-11-13 (sem evidência de ganho da F7 sobre B); Hyatt e Flint só podem rodar depois de gerar o catálogo 2.5-2.7. Casos novos só se o dono quiser generalidade.

**TODO / cuidados**
- Flint: se `gabarito.md` ou `meta-avaliador.md` mudarem, rode `--verificar` de novo e ajuste `sentinelas\flint-water-2014.txt`.
- Os briefings dos casos não foram alterados; qualquer mudança neles (ou em oráculo, gabarito, meta-avaliador, catálogo) exige revalidar as sentinelas e o catálogo, e nunca se faz durante um teste.
- A sessão residual existente em `..\..\sessoes\` não deve ser tocada; as runs usam `--dir` (A) ou a cópia v1 (C) na própria pasta.
- Reconhecimento do cenário é alto em todos os casos (60–85%): ver `docs\VALIDACAO.md` seção 7; os casos de ciclo 3–7 são holdout só em relação aos ajustes da skill, não ao conhecimento do modelo.
- JSON de avaliação do lote 01 não tem os campos novos (`sentinelas_prematuras_confirmados`, mapa de ações): o consolidador cai no bruto e marca `*`; a contenção do lote 01 segue como o avaliador a calculou.
