# Ferramenta "Resolução de problemas": como funciona

Estado descrito: **2026-11-05**, ferramenta vigente "F7" (aplicada em 2026-11-05 no pré-ciclo 8 do loop reaberto, que já terminou: loop PARADO por limite de 8 ciclos; F6 = linha de base congelada em `v06-F6\`) (ver hashes na seção 9; histórico em `docs\CHANGELOG-FERRAMENTA.md`). Rótulos: **[fato]** = verificado no arquivo citado; **[interpretação]** = leitura do redator. Para a evidência de que ela funciona (ou não), veja `docs\VALIDACAO.md`.

## 1. Função

Assistente guiado (Claude, via skill `/resolver-problema`) que conduz **qualquer problema** da dor bruta até a causa-raiz, as soluções e o teste, por entrevista (uma pergunta por vez, com recomendação junto). Existe para evitar dois erros típicos: propor solução antes de entender o problema e fechar a causa cedo demais. O assistente **facilita o diagnóstico; não executa soluções**. Metodologia: DESATAR, apoiada na wiki da Base de conhecimento (Cynefin, Systems Thinking, Árvore de Problemas, TRIZ, Lean Startup...). [fato: `CLAUDE.md`, `SKILL.md`]

## 2. Fluxo

| Fase | Pergunta | Referência (`.claude\skills\resolver-problema\references\`) |
|---|---|---|
| 0 Intake | o que acontece? (sintoma bruto, sem solução) | `01-intake-e-classificacao.md` |
| 1 Diagnosticar (D) | domínio Cynefin; há exposição ativa? | `01-...` |
| 2 Definir | é o problema certo? declaração + métrica/baseline (ou "esperávamos × aconteceu" em investigação) | `02-definicao-do-problema.md` |
| 3 Causa-raiz (E) | hipóteses com artefato discriminante, plano de coleta, camadas, itens não explicados, critério de encerramento | `03-causa-raiz.md` |
| 4 Soluções (S) | ≥ 5 opções (incl. "eliminar" e "não fazer nada"), matriz, contramedida interina em incidente | `04-solucoes.md`, `triz-40-principios.md` |
| 5 Prototipar e testar (A+T) | montar o teste (critérios antes dos dados); eventos raros/segurança; validar a causa com controle +/- | `05-teste-e-validacao.md` |
| 6 Reter e aprender (R) | monitorar, lições, `case-close` | `06-reter-e-aprender.md` |

Transversais: `seletor-de-metodos.md` (o assistente propõe o método de cada fase em uma linha e aceita troca), `metodos-complementares.md` (Ishikawa, 8D, PDCA, Pareto, 5W2H, FTA, análise de mudanças, barreiras, bisseção; sempre rotulados `[complementar — fora da base]`), `00-contencao-incidente.md`.

**Modo incidente / contenção.** Dano ativo ou risco a terceiros, em **qualquer domínio** → `ps.py set <id> modo=incidente contencao=ativa` e contenção **antes** de investigar a fundo. Contenção ≠ solução: é reversível, rotulada `[contenção]`, com dono, efeito colateral e **critério de retirada**, e nunca vai para o registro de soluções. Em incidente é obrigatória a contenção interina, o pré-mortem "esta ação pode agravar?" e a aprovação de quem responde pela segurança para qualquer teste em equipamento de risco. `modo=incidente` abrevia o rito (intake mínimo, Fase 2 retroativa, resumo de 1 linha), nunca os rótulos fato/hipótese. [fato: `SKILL.md` regra 3, `00-contencao-incidente.md`]

**Portões são avisos.** Se o critério de saída de uma fase falha, o assistente diz o que falta e o risco, registra no Log e o usuário decide. Nunca bloqueia. [fato: `SKILL.md` regra 4]

## 3. Regras de ouro (resumo de `SKILL.md`, 11 regras)

1 entrevista, uma pergunta por vez, com hipótese própria · 2 pesquisar antes de perguntar (`ps.py casos`, `ps.py wiki`) · 3 sem solução antes da Fase 4, **exceto contenção** · 4 portões são avisos · 5 rotular `[fato]`/`[hipótese]`/`[complementar — fora da base]` · 6 citar a fonte do método · 7 universal (não presumir domínio) · 8 propor método e aceitar troca · 9 pode voltar/pular fase (registra risco no Log) · 10 wiki somente leitura · 11 analogia ("isso parece o caso X") = `[hipótese por analogia — verificar com evidência]`, nunca fato.

## 4. Componentes

| Componente | Onde | Função | Macete |
|---|---|---|---|
| Skill | `.claude\skills\resolver-problema\SKILL.md` (119 linhas) | roteiro das fases e regras; **referências são lidas sob demanda**, só a da fase atual | o texto da skill é o produto: mudar uma frase muda o comportamento do agente; regra que importa vai **inline** no `SKILL.md` (ponteiro para `references\` não é seguido: `05` não foi lida em 7 runs). Fase 3 tem o bullet "Dado na origem" (F6): ao menos 1 pedido a quem projeta/fabrica o componente que falhou, pedindo inspeção/auditoria/medição (não opinião), nomeando função e tipo de artefato |
| References | `...\references\` (10 arquivos) | detalhe por fase | no teste do Therac o agente leu só `SKILL.md`, `00` e `03`; conteúdo útil que está só em `05` (ex.: regra dos três) não foi alcançado [fato: `testes-mercado\v2\INVESTIGACAO-THERAC.md` D5]; a F3 mandou ler `05` antes do 1º teste (C3) e **no ciclo 1 isso não foi seguido** (`05` não lida); por isso a F4 (C4) põe o essencial de `05` sobre solução (barreira/revisão independente, falhas além da observada) **inline** na Fase 4 do `SKILL.md`. Regra prática: o que importa tem de estar em `SKILL.md`, `00` ou `03` |
| Templates | `templates\sessao.md` (197 linhas), `experimento.md`, `caso.md` | estrutura que o `ps.py check` lê | o `check` **só enxerga o que está na estrutura do template** (nomes de seção e cabeçalhos de tabela) |
| CLI | `tools\ps.py` (1178 linhas, só stdlib) | cria/edita sessões, avisos de portão, buscas, fechamento de caso | ver seção 5 |
| Testes | `tests\test_ps.py` (79) e `tests\test_loop_util.py` (15) = **94 testes** | regressão do `ps.py`, checagens estruturais da skill/templates e placar/parada do loop de melhoria | passam em clone limpo; falha só com sessões reais locais em `sessoes\` (seção 8) |
| Exemplos | `exemplos\` (2 sessões fictícias) | documentação viva; geram avisos novos do `check` (esperado) | fictícios: não citar como casos reais nem indexar em `casos\` |
| Atalho | `iniciar.bat` | roda `ps.py doctor` e abre `claude "/resolver-problema"` | `chcp 65001` para acentos |

## 5. `tools\ps.py`

Uso: `python tools/ps.py [--dir <pasta>] <subcomando>`. Subcomandos [fato: `--help`]:

| Subcomando | Função / flags |
|---|---|
| `new "<título>"` | cria `sessoes\AAAA-MM-DD_NNN_slug.md`, id `AAAA-MM-DD-NNN`. `--dir <pasta>` (antes ou depois do subcomando) ou env `PS_SESSOES_DIR` desviam **só as sessões** |
| `list` | lista sessões |
| `set <id> campo=valor ...` | edita frontmatter: `fase=N`, `status=aberta\|em-teste\|encerrada`, `modo=projeto\|incidente`, `contencao=nenhuma\|ativa\|concluida`, `tags=a,b`, `dominio_cynefin=` (aceita composto: `complicado,caotico`, `complexo>complicado`; separadores `>`, `->`, `/`, `;`, `+`; rejeita valores fora dos 5 domínios). `status=encerrada` equivale a `check --fechamento` |
| `check <id>` | avisos de portão (**nunca bloqueia**). `--resumo` (contagem por fase + 1 linha por aviso), `--registrar` (grava no Log que rodou, sem as palavras que o próprio `check` lê como pendência), `--fechamento` (confere **todas** as fases; Fases 4–6 vazias só passam com justificativa no Log) |
| `wiki "<termos>"` | busca na wiki (somente leitura) |
| `triz "<texto>"` | princípios/parâmetros TRIZ por radicais-sinônimo (redundância, backup, segurança, unidade...); sem resultado, mostra 4 pontos de partida de leitura geral |
| `casos "<palavras>"` | busca em `casos\index.md` |
| `export <id>` | resumo executivo |
| `case-close <id>` | encerra: ficha `casos\CASO-NNN_*.md`, atualiza `casos\index.md`, gera **rascunhos** em `rascunhos-wiki\`; usa o modo de fechamento do `check`. Não leva *Contenção*, *Linha do tempo* e *Itens não explicados* para a ficha (lacuna conhecida) |
| `doctor` | verifica ambiente: Python, wiki, skill, referências, templates, pastas graváveis, PDF da matriz TRIZ, `pdftotext` |

Variáveis de ambiente [fato: `ps.py:7-8,78-81`]: `PS_ROOT` (raiz do projeto; isola **tudo**, inclusive `casos\` e `rascunhos-wiki\`), `PS_WIKI_DIR` (padrão `..\Base de conhecimento\wiki`), `PS_SESSOES_DIR`.

**Regras do `check`** (todas avisos; heurísticas de texto): baseline sem número (aceita "esperávamos × aconteceu"; **não cobrado em `modo=incidente`**); hipótese única; hipótese sem "refutaria"; hipótese sem artefato discriminante; pedido sem hipótese que discrimina; FORMAL sem "existe?"; rodada com > `LIMITE_PEDIDOS_RODADA`=5 pedidos; pedido errado/sem dado sem aprendizado; `LIMITE_SEM_MUDAR`=4 pedidos seguidos sem mudar o ranking sem "já existe e posso pedir de graça" (`ps.py:29`; "n/a" e teste negativo sem N/poder **não** contam como "não mudou"); teste negativo sem N/taxa/poder/fidelidade declarados (F3); causa adotada sem `[fato]`; causa única/sem camadas (exceção: linha `Causa única justificada:`); causa "n/a" com hipótese confirmada; itens não explicados vazios; critério de encerramento vazio ao entrar na Fase 4; Fase 4 sem opções (≥ 5 ou justificativa); contenção sem critério de retirada, sem "pode agravar?", `contencao=ativa` sem registro, `modo=incidente` sem contenção registrada; *Decisões fora da minha esfera* vazia em incidente; fases fora de ordem (volta aceita em *Ciclos de reabertura* ou "Fase N retroativa/pulada" no Log); linhas de Log com aviso/⚠/pendente sem `decisão`/`resolvido`/`aceito`. [fato: `testes-mercado\ANALISE-FALHAS-FERRAMENTA.md` C1, rodada 2]

## 6. Integração com a wiki

Somente leitura. A wiki (`..\Base de conhecimento\wiki`, curada, regras no `CLAUDE.md` de lá) é consultada por `ps.py wiki` e pelo `index.md`; **nunca** se escreve nela daqui. `case-close` só gera **rascunhos** em `rascunhos-wiki\`; a promoção é manual (README, "Promover um rascunho"). O grafo `graphify-out` da Base cobre código, não a wiki; **nunca rodar `graphify`** em desenvolvimento/testes. Lacunas da wiki reveladas pelos testes (SRE/incidentes, qualidade industrial/segurança de produto, V&V/ICD, Swiss cheese, 8D/FTA/FMEA/Ishikawa): hoje entram como `[complementar — fora da base]`. [fato: `ANALISE-FALHAS-FERRAMENTA.md` §4]

## 7. Onde ficam as coisas

| Pasta | Conteúdo |
|---|---|
| `sessoes\` | uma sessão por problema (frontmatter: id, fase, status, dominio_cynefin, modo, contencao) |
| `casos\` | fichas `CASO-NNN` + `index.md` (vazio hoje; nenhum caso real fechado) |
| `rascunhos-wiki\` | rascunhos gerados no fechamento (vazia hoje) |
| `exemplos\` | sessões fictícias |
| `docs\` | esta documentação (+ `CHANGELOG-FERRAMENTA.md`, `LICOES-APRENDIDAS.md`, `PROCESSO-DE-MELHORIA.md`) |
| `ferramenta-versoes\` | backups congelados `vNN-FX\` (skill+references, templates, `ps.py`, testes, `HASHES.txt`): `v02-F2`, `v03-F3`, `v04-F4`, `v05-F5`, `v06-F6`, `v07-F7` |
| `melhoria\` | loop de melhoria contínua: `LOOP.md` (seção 8 = Fase 2, 9 = ciclo 8), `ESTADO.md` (retomar daqui), `placar.csv` (ciclos), `placar-fase2.csv` (campanha), `ANALISE-CICLO-NN.md`, `ANALISE-FASE2.md`, `RELATORIO-FASE2.md`, `RELATORIO-FINAL-LOOP.md`, `ferramentas\loop_util.py` e `variancia.py`, `tests\test_fase2.py` (31 testes) |
| `testes-mercado\` | validação com casos reais e backups da ferramenta (`docs\VALIDACAO.md`) |

## 8. Gotchas

- **O git guarda só o estado atual; o rollback de versões da ferramenta é pelos backups congelados** (hashes só batem em CRLF: `.gitattributes`, README "Clonando o repositório"). Pontos de restauração: `testes-mercado\_backup-pre-melhorias\` (F0), `testes-mercado\_backup-pre-melhorias-v2\` (F1), `ferramenta-versoes\v02-F2\` a `v07-F7\` (cada um com `HASHES.txt`). `testes-mercado\v2\FERRAMENTA-HASHES.txt` registra (anexando) os hashes de cada congelamento até a F7. **Antes de qualquer alteração**, copie a versão atual para `ferramenta-versoes\vNN-FX\` (veja `docs\PROCESSO-DE-MELHORIA.md`).
- **Sessões reais em `sessoes\` quebram 1 teste.** `sessoes\*` está no `.gitignore` (só `.gitkeep` é versionado) e `test_exemplos_nao_poluem_indice_real` exige `sessoes\` sem `.md`. Em clone limpo: **94 testes OK** (2 pulados sem wiki em `PS_WIKI_DIR`) e `melhoria\tests` 33 OK; com sessões reais locais, 1 falha por ambiente. Simulações usam `--dir`/`PS_SESSOES_DIR`.
- **`--dir` isola só sessões.** `case-close` ainda grava em `casos\` e `rascunhos-wiki\`; use `PS_ROOT` para isolar tudo.
- **Avisos nunca bloqueiam**, e nada força o agente a rodar `check`: só a instrução da skill; `--registrar` torna o uso auditável. Nos testes com agentes cegos o `check` quase não foi usado. [fato: `RELATORIO-V2-FINAL.md` (c)5]
- `check` lê **cabeçalhos de tabela** (ex.: *Pedidos e log de consultas* com colunas rodada, pedido, fonte, hipótese, existe, resultado, ranking, aprendizado). Um bullet de seção com `:` no meio ou > 90 caracteres conta como "preenchido". Uma linha de tabela escrita **acima** do cabeçalho não é reconhecida. Aviso no Log conta como pendente até a linha ter `decisão`/`resolvido`/`aceito`.
- **Bug corrigido na F3:** o contador de estagnação (`ps.py`, `_pedidos_ok`, quesito `estagnado`) contava `"n/a"` como "não mudou o ranking" (`re.match(r"(nao|n)\b")` casa `n/a`); agora `(nao|n)\b(?!/)`, com teste unitário.
- **O congelamento por hash cobre só `SKILL.md` e `ps.py`** (`run_util.py:246`). Alterar `references\` ou `templates\` não é detectado pelos testes de mercado: o backup completo em `ferramenta-versoes\` é a proteção. O harness v2 tem um **modo curto** (`run_util.py init --curto`: só braço A, 4 rodadas × 4 pedidos nos ciclos 1–2 e 5 × 4 do ciclo 3 em diante, fechamento a partir da 3ª) usado pelo loop de melhoria (`melhoria\LOOP.md`). Na Fase 2 o `init --curto --braco B` roda o controle (sem a ferramenta), `conferir-c4` confere a contagem de pedidos do Mundo antes de aceitar uma nota e a cópia cega pode omitir `sessao\` (`modo.txt` `cego_sessao=nao`).
- A matriz TRIZ 39×39 só existe como PDF da base (`raw\Artigos\TRIZ_Contradiction_Matrix.pdf`); consultar com `pdftotext -layout`.
- A Fase 5 só ajuda a **montar** o teste; scripts de coleta/medição só se o usuário pedir depois.
- `slugify` corta na última fronteira de palavra (palavra única gigante: corte duro).
- Ambiente: Python 3.10; `doctor` confirmou wiki com 32 conceitos e 38 fontes.

## 9. Versões e hashes (SHA256)

Nomenclatura deste documento (os relatórios antigos chamam F0 de "v1"):

| Versão | Origem | Usada em | SKILL.md | ps.py |
|---|---|---|---|---|
| **F0** original | backup `testes-mercado\_backup-pre-melhorias\` | v1 (4 casos) e braço C (nunca rodou) | `f218d69e5d0f9947a1b9117f6b201b1ae9c2fa19c1a8474c2f8dd7c6a6752f41` | `3e284a9fdbac5578bf72305d40f97f941ec71cb6a84c3cc81745b7d19efb39e3` |
| **F1** rodada de melhorias 1 | backup `_backup-pre-melhorias-v2\` (`HASHES.txt` "ANTES") | lote 01 da v2 (par 01); 53 testes | `45c6ae91edfd61091ec719c85ef71ad58f0787c1b32ccac7d599494d034e6e0a` | `321bca5ab8d3de9ca300f66c0ee2ebf52dd5a2398fce74060b4b00c9ac6d4476` |
| **F2** rodada 2 | backup `ferramenta-versoes\v02-F2\` (editada em 2026-11-03 09:30) | par 02 (Knight, Therac); 71 testes | `d4f16eb77c054045e4c836561048150add9c537bf974043036d55d8061848215` | `ff611005b18724165445b4a6dbdb4979a7068f62be471a1a1a947aff51684a71` |
| **F3** opção A | projeto, 2026-11-03; backup `ferramenta-versoes\v03-F3\` | ciclo 1 do loop (Therac-25: 72,2% / 62,5%); 90 testes | `e6ea98e0214d2dfae016923ed664ebf4ea5300947dbcbf09c37286fb2e37a1b7` | `8962b3e85e7c618a10d1611ffa4b77ff5f36f04d9a0a074abae3d6186b6dd37b` |
| **F4** ciclo 1 | loop, 2026-11-03; backup `ferramenta-versoes\v04-F4\`; só `SKILL.md` (C4) | testada no ciclo 2 (VW: problema 50,0% / solução 66,7%); sem mudança no ciclo 2, testada no ciclo 3 (Ariane: 77,8% / 83,3%); 91 testes | `ce68e9109e33f69b57c28da6b9c180357b5a8fe23ece78be8cf241b5c3985265` | `8962b3e85e7c618a10d1611ffa4b77ff5f36f04d9a0a074abae3d6186b6dd37b` (= F3) |
| **F5** ciclo 3 (vigente até a campanha da Fase 2) | loop, 2026-11-04; backup `ferramenta-versoes\v05-F5\`; só `SKILL.md` (C5: “sem dado” pede mudança de destinatário/nível/forma; informal negado escala a FORMAL) | testada nos ciclos 4 (Takata: 72,2% / 75,0%) e 5 (Gimli Glider: 83,3% / 87,5%); sem F6 (ciclo 5 descartou mudança); 92 testes, 1 falha ambiental | `08e190c2b4fb4c224df6cce00a90d4e3b0ce226f1edf020a5932fe4133d9e577` | `8962b3e85e7c618a10d1611ffa4b77ff5f36f04d9a0a074abae3d6186b6dd37b` (= F3) |
| **F6** Fase 2 (vigente nos ciclos 6 e 7) | loop, 2026-11-04; backup `ferramenta-versoes\v06-F6\`; só `SKILL.md` (Fase 3, bullet "Dado na origem": pedido na origem do componente/fornecedor que falhou, por inspeção/auditoria, com função e tipo de artefato nomeados) | ciclos 6 (Equifax: 66,7% / 87,5%) e 7 (Tylenol: 72,2% / 87,5%): **não falsificada, não demonstrada** (caso novo, n=1, sem controle); 93 testes, 1 falha ambiental | `ff90cf5c7d9fd97dfc4335cc1a4fa10a49928ba87c6eda00e969bd5e7ed00c8b` | `8962b3e85e7c618a10d1611ffa4b77ff5f36f04d9a0a074abae3d6186b6dd37b` (= F3) |
| **F7** ciclo 8 (**vigente**, vale desde o ciclo 8) | pré-ciclo 8, 2026-11-05; backup `ferramenta-versoes\v07-F7\` (a "antes" é `v06-F6\`); só `SKILL.md` (Fase 3, bullet "Camada organizacional com evidência", linha 77: já na R1 ou R2, ≥ 1 pedido aos relatórios/avisos prévios da Auditoria Interna ou equivalente, ao acompanhamento das recomendações anteriores e a quem decidiu a priorização, com função e tipo de artefato nomeados); `ps.py` e `references\` intactos | ciclo 8 (Knight Capital: 88,9% / 87,5%; **mantida, não demonstrada**; `melhoria\ANALISE-CICLO-08.md`); 94 testes, 1 falha ambiental | `449529bb3c0b54007d3c2b5d7ff079d223001007e2768569ee3f8112cc187d33` | `8962b3e85e7c618a10d1611ffa4b77ff5f36f04d9a0a074abae3d6186b6dd37b` (= F3) |

[fato] Hashes calculados em 2026-11-03 (SHA256) e iguais aos de `ferramenta-versoes\vNN\HASHES.txt` (conferido em 2026-11-05 para a F7: `SKILL.md` `449529bb…` e `ps.py` `8962b3e8…` batem com o disco e com `v07-F7\HASHES.txt`; `run_util.py hashes --gravar` os registrou em `testes-mercado\v2\FERRAMENTA-HASHES.txt`). O que mudou entre as versões está em `docs\CHANGELOG-FERRAMENTA.md` (com efeito esperado e status de medição), `docs\VALIDACAO.md` seção 8 e `testes-mercado\ANALISE-FALHAS-FERRAMENTA.md`.

## 10. Como a ferramenta evolui

Pelo loop de melhoria (`melhoria\LOOP.md`, estado em `melhoria\ESTADO.md`): 1 case por ciclo, teste curto, avaliador cego, **uma** mudança por ciclo com backup em `ferramenta-versoes\`, hash, teste unitário (se `ps.py`) e entrada no `docs\CHANGELOG-FERRAMENTA.md`. Cada mudança aceita exige atualizar **esta página** (seções 4, 8 e 9: hashes e contagens de linhas/testes). Limite: o loop mede acerto absoluto em testes curtos, não ganho sobre controle (`docs\PROCESSO-DE-MELHORIA.md`). **Estado: a Fase 2 parou por limite de 7 ciclos (2026-11-05); o loop foi reaberto no mesmo dia só para o ciclo 8 (`max_ciclos: 8`) e está de novo PARADO, por limite de 8 ciclos.** O loop de 5 ciclos terminou em F5 (`melhoria\RELATORIO-FINAL-LOOP.md`); a Fase 2 (`melhoria\LOOP.md` seção 8) congelou a F5 na campanha de repetições/controle, aplicou a **F6** no passo 5 e a testou nos ciclos 6 e 7 sem demonstrar efeito (`melhoria\RELATORIO-FASE2.md`). **Macete:** a versão só muda entre ciclos, e o hash da F6 (SKILL.md `ff90cf5c…`) é a linha de base da F7. A **F7** (pedido, já na R1 ou R2, ao detentor interno de aviso e decisão: Auditoria Interna ou equivalente, recomendações anteriores, quem priorizou) foi aplicada com o rito do passo 4 (backup `v07-F7\`, hash, teste unitário, CHANGELOG) **antes** do passo 1 do ciclo 8 (Knight Capital 2012, run 38-A) e ficou **mantida, não demonstrada** (n=1; `melhoria\ANALISE-CICLO-08.md`). Mudanças futuras (F8) só após o plano de medição `melhoria\PLANO-VALIDACAO-R3.md`.
