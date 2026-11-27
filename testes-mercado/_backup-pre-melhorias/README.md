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
`new "<título>"` · `list` · `set <id> fase=N status=aberta|em-teste|encerrada dominio_cynefin=... tags=a,b` · `check <id>` · `wiki "<termos>"` · `triz "<texto>"` · `casos "<palavras>"` · `export <id>` · `case-close <id>` · `doctor`

## Onde ficam as coisas
`sessoes/` sessões · `casos/` casos fechados (+`index.md`) · `rascunhos-wiki/` rascunhos para a wiki · `exemplos/` sessões fictícias completas · wiki lida de `PS_WIKI_DIR` (padrão `..\Base de conhecimento\wiki`).

## Promover um rascunho para a wiki (manual)
O setup **nunca escreve na wiki**. Para promover:
1. Revise o rascunho em `rascunhos-wiki/` (frontmatter, wikilinks, remova o comentário final).
2. Para conceito: confira se já existe página equivalente na wiki (prefira editar/mesclar a criar).
3. Copie o arquivo para `..\Base de conhecimento\wiki\projects\<slug>\` (caso) ou `...\wiki\concepts\` (conceito).
4. Na Base de conhecimento, peça ao Claude o fluxo de ingest (atualiza `wiki/index.md` e `wiki/log.md` conforme o `CLAUDE.md` de lá).

## Macetes
- A matriz TRIZ 39×39 só existe no PDF da base (`raw/Artigos/TRIZ_Contradiction_Matrix.pdf`); `pdftotext -layout` para consultar.
- Métodos fora da wiki (Ishikawa, 8D, PDCA, Pareto, 5W2H, FTA) estão em `metodos-complementares.md`, rotulados `[complementar — fora da base]`.
- A Fase 5 só ajuda a montar o teste; scripts de coleta só se você pedir.
- Testes: `python -m unittest discover -s tests`.
