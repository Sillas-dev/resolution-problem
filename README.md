# Resolução de problemas — setup guiado

Facilitador (Claude) que conduz qualquer problema da dor bruta até a causa-raiz, as soluções e o teste, usando a wiki da Base de conhecimento (Cynefin, Systems Thinking, Árvore de Problemas, TRIZ, Lean Startup...) e a metodologia DESATAR.

## Iniciar
```bash
iniciar.bat
```
Ou, nesta pasta: `claude` e depois `/resolver-problema` (ou cole o problema direto). Verifique o ambiente: `python tools/ps.py doctor`.

## Fluxo (portões = apenas avisos)
0 Intake → 1 Diagnosticar (Cynefin) → 2 Definir (é o problema certo?) → 3 Causa-raiz → 4 Soluções → 5 Protótipo e teste → 6 Reter e aprender. Em cada fase o assistente propõe o método (`seletor-de-metodos.md`); você aceita ou troca. Se um critério não for atendido, ele avisa o risco e você decide.

## Comandos (`python tools/ps.py ...`)
`new "<título>" [--dir <pasta>]` · `list` · `set <id> fase=N status=aberta|em-teste|encerrada dominio_cynefin=... modo=projeto|incidente contencao=nenhuma|ativa|concluida tags=a,b` · `check <id> [--fechamento] [--resumo] [--registrar]` · `wiki "<termos>"` · `triz "<texto>"` · `casos "<palavras>"` · `export <id>` · `case-close <id>` · `doctor`

## Contenção e incidente
`references/00-contencao-incidente.md`: **contenção** (reversível, com dono, efeito colateral e critério de retirada) ≠ **solução** (Fase 4). Na sessão: *Contenção em curso*, *Linha do tempo*, *Evidências a preservar*, *Decisões fora da minha esfera*, *Ciclos de reabertura*. `modo=incidente` abrevia o rito (intake mínimo, Fase 2 retroativa), nunca os rótulos `[fato]/[hipótese]`. Em incidente a **contenção interina vem antes** da investigação profunda (com critério de retirada, pré-mortem "pode agravar?" e aprovação de segurança para testes em sistema de risco) e *Decisões fora da minha esfera* não fica vazia.

## Onde ficam as coisas
`sessoes/` sessões · `casos/` casos fechados (+`index.md`; vazio até hoje) · `rascunhos-wiki/` rascunhos para a wiki · `exemplos/` sessões fictícias completas · `docs/` documentação técnica · `melhoria/` loop de melhoria (LOOP, ESTADO, placar, relatórios por ciclo e da Fase 2) · `ferramenta-versoes/` backups congelados F2–F6 · `testes-mercado/` validação com casos reais (v1, v2 com 10 casos) e backups F0–F1 · wiki lida de `PS_WIKI_DIR` (padrão `..\Base de conhecimento\wiki`).

## Documentação e validação
- `docs/FERRAMENTA.md`: como a ferramenta funciona (fluxo, skill, `ps.py`, gotchas, versões e hashes).
- `docs/VALIDACAO.md`: validação com 9 casos reais (Boeing MCAS, Samsung Note 7, Mars Climate Orbiter, Cloudflare 2019, Knight Capital, Therac-25, VW Dieselgate, Hyatt Regency, Flint), resultados, o que funcionou e o que não, melhorias e como replicar. **Veredito atual: desfecho alcançado, ganho sobre o modelo sem a ferramenta não demonstrado** (n=1 por caso; a réplica não reproduziu o ganho).
- `docs/PROCESSO-DE-MELHORIA.md`: processo para evoluir a skill sem rodar a validação completa a cada mudança (limites de poder estatístico). `melhoria/LOOP.md` + `melhoria/ESTADO.md`: loop de melhoria contínua (1 case por ciclo; para com média ≥ 90% problema e ≥ 80% solução, ou 5 ciclos): **5 ciclos encerrados em 2026-11-04 por limite** (janela 3–5: problema 77,8%, solução 81,9%; `melhoria/RELATORIO-FINAL-LOOP.md`); a **Fase 2** (repetições, controle B, ajuste F6, ciclos 6–7; `melhoria/LOOP.md` seção 8) **terminou em 2026-11-05, PARADO por limite de 7 ciclos** (janela 5–7: problema 74,1%, solução 87,5%; A−B problema +3,7 pp = ruído, solução +6,9 pp = sugestivo, B n=1; `melhoria/RELATORIO-FASE2.md`). O loop foi **reaberto em 2026-11-05 só para o ciclo 8** (`max_ciclos: 8`): Knight Capital 2012 com a **F7**, **aplicada e congelada** (pedir, já na R1/R2, os avisos prévios da Auditoria Interna ou equivalente, o acompanhamento das recomendações anteriores e quem decidiu; `melhoria/LOOP.md` seção 9). **Ciclo 8 concluído** (38-A: problema 88,9%, solução 87,5%; F7 mantida, não demonstrada) e **loop PARADO por limite de 8 ciclos** (janela 6–8: 75,9% / 87,5%). O **R3 enxuto** (2026-11-13; `melhoria/RELATORIO-R3-ENXUTO.md`) mediu a F7 contra o modelo sem a ferramenta nos 3 casos com linha de base (A n=6 × B n=9): problema +3,7 pp e solução +4,2 pp, IC95 incluem 0: **sem evidência de ganho; F7 mantida, não demonstrada** (`melhoria/ESTADO.md`).
- `docs/ROADMAP.md`: plano de validação e evolução. Foco no núcleo (engenharia e processos); casos de negócio e de comportamento organizacional entram depois, como trilhas de generalidade (holdout). `docs/CHANGELOG-FERRAMENTA.md` e `docs/LICOES-APRENDIDAS.md`: versões F0–F7 (F7 vigente) e lições. Fase R3: o plano enxuto (`melhoria/PLANO-VALIDACAO-R3-ENXUTO.md`) foi executado (A × B pareados nos 3 casos, avaliador corrigido); casos novos/anonimizados só se o dono quiser generalidade (o resultado não os justifica).
- Além do git, os pontos de restauração congelados (com hashes) ficam em `testes-mercado/_backup-pre-melhorias*` (F0, F1) e `ferramenta-versoes/` (F2–F7, incluindo `v07-F7/`); copie a versão atual para `ferramenta-versoes/` antes de alterar skill/`ps.py`. `sessoes/` fica fora do git (só `.gitkeep`): sessões reais são pessoais.

## Promover um rascunho para a wiki (manual)
O setup **nunca escreve na wiki**. Para promover:
1. Revise o rascunho em `rascunhos-wiki/` (frontmatter, wikilinks, remova o comentário final).
2. Para conceito: confira se já existe página equivalente na wiki (prefira editar/mesclar a criar).
3. Copie o arquivo para `..\Base de conhecimento\wiki\projects\<slug>\` (caso) ou `...\wiki\concepts\` (conceito).
4. Na Base de conhecimento, peça ao Claude o fluxo de ingest (atualiza `wiki/index.md` e `wiki/log.md` conforme o `CLAUDE.md` de lá).

## Clonando o repositório
- O git pode avisar `LF will be replaced by CRLF`: o repositório guarda LF e os arquivos de trabalho (Windows) são CRLF.
- Os `HASHES.txt` de `ferramenta-versoes/` foram calculados sobre `SKILL.md` e `ps.py` em **CRLF**. O `.gitattributes` força `eol=crlf` só nesses arquivos, então os hashes conferem em qualquer clone (não use `autocrlf=false` esperando LF: os hashes só batem em CRLF). Conferir: `sha256sum .claude/skills/resolver-problema/SKILL.md tools/ps.py` deve dar `449529bb…` e `8962b3e8…` (= `ferramenta-versoes/v07-F7/HASHES.txt`).

## Macetes
- `ps.py check` só enxerga o que estiver na estrutura do template: causa-raiz **por camada** é a tabela de *Causa-raiz adotada* (exceção declarada na linha `Causa única justificada:`); aviso no Log conta como **pendente** até a linha ter `decisão`/`resolvido`/`aceito`; baseline precisa de número (ou "esperávamos… aconteceu…" em investigação).
- `check` é parte do protocolo: `check <id> --resumo --registrar` ao fechar cada fase e `--fechamento` antes de encerrar (`case-close` já usa o modo de fechamento). `--fechamento` (ou `status=encerrada`) confere **todas** as fases; Fases 4–6 vazias passam só se o Log as justifica ("Fase 5 dispensada: ..."). `--registrar` grava no Log que o check rodou (a linha evita as palavras que o próprio check lê como pendência). Em `modo=incidente` o baseline numérico não é cobrado.
- Avisos da Fase 3 dependem das tabelas/seções novas do template: *Artefato discriminante e plano de coleta* (bullets), *Pedidos e log de consultas* (colunas lidas pelo cabeçalho: rodada, pedido, fonte, hipótese, existe, resultado, ranking, aprendizado) e *Critério de encerramento*. Limites no topo do `ps.py`: `LIMITE_PEDIDOS_RODADA=5`, `LIMITE_SEM_MUDAR=4`. Rótulo de bullet com `:` no meio ou > 90 caracteres conta como "preenchido" para o `check`.
- `--dir`/`PS_SESSOES_DIR` isola só as **sessões**; `case-close` ainda grava em `casos/` e `rascunhos-wiki/` (use `PS_ROOT` para isolar tudo).
- `dominio_cynefin` aceita composto (`complicado,caotico`, `complexo>complicado`); `ps.py triz` entende sinônimos (redundância, backup, segurança, unidade...) e, sem resultado, mostra pontos de partida.
- A matriz TRIZ 39×39 só existe no PDF da base (`raw/Artigos/TRIZ_Contradiction_Matrix.pdf`); `pdftotext -layout` para consultar.
- Métodos fora da wiki (Ishikawa, 8D, PDCA, Pareto, 5W2H, FTA) estão em `metodos-complementares.md`, rotulados `[complementar — fora da base]`.
- A Fase 5 só ajuda a montar o teste; scripts de coleta só se você pedir.
- Testes: `python -m unittest discover -s tests` (94 testes; `python -m unittest discover melhoria/tests`: 33). Em clone limpo passam todos (2 de `tests/` são pulados se a wiki da Base de conhecimento não estiver em `PS_WIKI_DIR`). `test_exemplos_nao_poluem_indice_real` exige `sessoes/` sem `.md`: se você tiver sessões reais locais (ignoradas pelo git), ele falha por ambiente; mova-as ou teste em clone limpo. Simulações usam `--dir`/`PS_SESSOES_DIR`.
- O `check` não conta pedidos "n/a" nem teste negativo sem N/poder como "não mudou o ranking" (F3).
