# Processo de melhoria da ferramenta

Estado: **2026-11-05 (Fase 2 encerrada, PARADO por limite de 7 ciclos, `melhoria\RELATORIO-FASE2.md`; loop reaberto no mesmo dia só para o ciclo 8 com a F7 aplicada; ciclo 8 concluído e loop PARADO por limite de 8 ciclos: `melhoria\LOOP.md` seção 9; próxima fase: `melhoria\PLANO-VALIDACAO-R3.md`)**. Rótulos: **[fato]** = em arquivo citado; **[interpretação]** = estimativa do redator/investigador. A especificação executável do ciclo está em `melhoria\LOOP.md`; o ponto de retomada, em `melhoria\ESTADO.md`; o histórico de versões, em `docs\CHANGELOG-FERRAMENTA.md`; as lições, em `docs\LICOES-APRENDIDAS.md`.

## 1. Função e limite do que o processo prova

Função: decidir, com custo baixo e regra predefinida, se uma mudança no texto da skill (ou no `ps.py`) melhora, não muda ou piora o resultado, **sem repetir a validação completa a cada edição**.

**Limite de poder estatístico [interpretação: `testes-mercado\v2\INVESTIGACAO-THERAC.md` §5]:** com σ≈1,5 pontos por run (swings de até 3,0 no mesmo braço/case), α=0,05 e poder 0,8, detectar um ganho δ=1,0 sobre o controle exige ~35 runs por braço e δ=2,5 exige ~6. **O loop adotado mede acerto absoluto em testes curtos (1 run, só braço A, sem controle B): ele NÃO mede ganho sobre o modelo sem ferramenta** e não separa uma mudança de ±1 ponto do ruído de uma run. Serve para: achar falhas grandes e repetidas, checar se uma mudança regrediu algo óbvio, e acompanhar se a ferramenta chega a ≥ 90% (problema) e ≥ 80% (solução) em cases que ela nunca viu. Quem precisar de “a ferramenta melhora o resultado?” precisa de runs completas com controle em marcos (seção 3, camada 4), com ≥ 2 repetições e cases novos.

## 2. O loop (resumo; detalhe em `melhoria\LOOP.md`)

1 case por ciclo: **testar** (modo curto: braço A, ≤ 4 rodadas nos ciclos 1–2 e ≤ 5 do ciclo 3 em diante, × 4 pedidos, fechamento a partir da rodada 3) → **validar** (1 avaliador cego → problema % e solução %) → **analisar** (atribuir cada perda a ferramenta × Mundo/protocolo × ruído) → **decidir** (implementar UMA mudança isolada, com backup, hash, teste unitário e CHANGELOG; ou descartar com motivo) → **lições** → **documentação** → **checar parada**. Fila: ciclo 1 Therac-25 (reteste da F3), ciclo 2 VW-Dieselgate, ciclos 3–5 cases reais novos. **Para** quando a média das últimas 3 avaliações válidas for ≥ 90% (problema) e ≥ 80% (solução), com ≥ 3 ciclos, ou ao completar 5 ciclos.

**Fase 2 (muda o processo; executada, 2026-11-04/05):** função: dar ao loop variância e controle. Antes de qualquer nova mudança na ferramenta rodou-se uma campanha de 9 runs (3 casos × {2 reps de A, 1 controle B}, F5 e PROT-C4b fixos, modo curto 5×4), que mede a variância (`melhoria\ferramentas\variancia.py`; registro por `loop_util.py registrar-f2`) e a diferença A−B; só então se ajustou **uma** técnica (F6, regras em `LOOP.md` 8.3) e rodaram-se os ciclos 6 e 7 com casos novos (limite `max_ciclos: 7`, `meta_encerra: nao`). A contagem do Mundo é conferida por script (`run_util.py conferir-c4`) antes de aceitar uma nota. **Macete:** o ganho do F6 nos ciclos 6–7 **não é separável da troca de caso** (n=1, sem B), então a Fase 2 mede variância e A−B, não o efeito da F6. Resultado: dp de A 3,2–8,5 pp; A−B problema +3,7 pp (ruído), solução +6,9 pp (sugestivo), B n=1.

**Reabertura para o ciclo 8 (decidida em 2026-11-05):** função: dar uma primeira medição à candidata F7 (pedido já na R1/R2 aos avisos prévios da Auditoria Interna ou equivalente, recomendações anteriores e quem decidiu) em caso ainda não usado como ciclo (Knight Capital 2012), sem esperar o desenho de R3. **Macete:** reabrir é só texto no `ESTADO.md` (`status`, `ciclo`, `caso`, `max_ciclos: 8`, `fila`); a F7 é aplicada **antes** do passo 1 com o mesmo rito do passo 4 (backup `v07-F7\`, hash, teste unitário, CHANGELOG), e o ciclo 8 é o último, então a decisão é manter ou reverter, nunca uma nova mudança. Mede só a exequibilidade (n=1, sem controle, efeito inseparável da troca de caso); critérios (a)–(d) em `LOOP.md` 9.3.

## 3. Camadas de verificação (da mais barata para a mais cara)

| # | Camada | O que testa | Custo | Quando roda |
|---|---|---|---|---|
| 1 | **Testes unitários** (`tests\`, hoje 93: `test_ps.py` e `test_loop_util.py`; mais `melhoria\tests\test_fase2.py`, 31) | regras do `check`, CLI, estrutura de skill/templates, placar e parada do loop de melhoria | zero agentes | a cada mudança |
| 2 | **Teste curto do loop** (1 case, 1 run) | acerto absoluto no case do ciclo | ≈ 0,4–0,7M tokens [hipótese] | todo ciclo |
| 3 | **Evals de cenário-instantâneo** (estados congelados de investigação; pedir só a próxima rodada) e **Mundo mecânico** para falha intermitente (script) | comportamento-alvo de uma mudança (ex.: C1/C2) | 20 amostras por cenário [hipótese] | ainda **não implementados**; por candidata, se o loop apontar |
| 4 | **Runs completas com controle só em marcos** (≈ 5 mudanças aceitas) | 3 cases novos ou disfarçados × 2 repetições × {nova, anterior, controle}; avaliador cego de fato | alto (≈ 18 runs) | confirmar “sem regressão grande”, não provar ganho |

## 4. Regras que valem para qualquer camada

- **Uma mudança por versão-candidata** (a rodada 2 aplicou 8 juntas e não deixou contrafactual). Texto adicionado compensado por texto removido quando possível (orçamento: `SKILL.md` 119 linhas hoje).
- **Backup antes de editar:** o git guarda só o estado atual. `ferramenta-versoes\vNN-FX\` (skill + references, templates, `tools\ps.py`, `tests\test_ps.py`, `HASHES.txt` com SHA256 de `SKILL.md` e `ps.py`). **Rollback** = restaurar a versão anterior.
- **Reprovou, reverte.** Critérios de uma mudança aceita (propostos, ver `INVESTIGACAO-THERAC.md` §6): comportamento-alvo +≥ 25 pp com n=20 em eval; nenhuma regressão > 10 pp nos cenários-guarda (contenção primeiro, não fechar por rito, camada organizacional); tokens por rodada não sobem > 10%. No loop de testes curtos, o critério prático é: perda atribuída à ferramenta com evidência citável, repetida (≥ 2 pontos ou ciclos) e correção de ≤ 6 linhas.
- **Congelamento por hash:** `run_util.py hashes` cobre só `SKILL.md` e `ps.py`; mudança em `references\` ou `templates\` **não** é detectada pelo harness: o backup em `ferramenta-versoes\` é a proteção.
- **Mundo/protocolo corrigem-se entre ciclos**, não durante: catálogo, relógio e limites mudam o resultado tanto quanto o texto da skill (no Therac, G-04 e a fronteira AC-03/AC-04 somaram até 2,5 pontos da diferença A×B).
- **Validade:** separar treino (Therac, 737, Note 7, MCO, Cloudflare, Knight, VW, Hyatt, Flint — já vistos) de holdout (cases novos ou disfarçados: nomes, datas e domínio trocados, mesmo mecanismo). Os ciclos 3–7 do loop são holdout, mas o modelo reconheceu todos os casos (60–85%). O ciclo 8 (Knight Capital) **não é holdout**: é caso de treino da v2, escolhido por já ter catálogo 2.5–2.7 e nunca ter sido ciclo do loop.

## 5. Critério de parada do programa de melhoria

Além da regra de parada do loop (meta ou 5 ciclos; 7 na Fase 2; 8 após a reabertura, com `meta_encerra: nao`): parar também se (i) 3 mudanças aceitas seguidas movem < 10 pp; (ii) o texto da skill estoura o orçamento; (iii) as falhas restantes são atribuídas a Mundo/protocolo, não ao texto; (iv) o custo por mudança aceita supera o dano esperado.

## 6. Custos

Camada 1: zero agentes. Camada 2: ≈ 0,4–0,7M tokens por ciclo com case existente, +0,3–0,5M para preparar um case novo [medido no ciclo 1: ≈ 0,47M tokens, 3 agentes, ~17 min]. Camada 4: ≈ 18 runs por marco; uma run normal custou ~7 rodadas e >180k tokens só no Mundo; política de rate limit: 1 case por vez, retomar o mesmo agente por `SendMessage` (`melhoria\LOOP.md` seção 6).

## 7. Lições do processo (fim do loop e da Fase 2; o que fazer diferente na próxima rodada)

- **Fixar o protocolo antes de medir a ferramenta.** Nos ciclos 2–5 o Mundo/limite mudou e foi o principal responsável pelas perdas; versão, caso e protocolo variaram juntos. Congelar protocolo (limites, contagem, catálogo) e variar só a ferramenta.
- **Repetir, não só avançar:** 1 run por caso não separa efeito de ruído (uma pergunta = 5,6 pp). Prefira 3 runs por caso com a versão fixa a 5 casos com 1 run; sem braço de controle não há resposta a "a ferramenta ajuda?".
- **Conferir o `encerramento.md` do Mundo no passo 1** (contagem de EXCEDENTE, pedidos nunca avaliados) antes de aceitar a nota: o defeito de contagem apareceu duas vezes só na análise.
- **Ligar cada EXCEDENTE à pergunta-chave que ele sustentaria** antes de atribuir a perda; ler o Log da sessão do engenheiro antes de atribuir atraso ao `check`.
- **Regra de decisão manteve a ferramenta estável** (3 de 5 ciclos sem mudança): manter o critério "perda atribuída (i) + repetida + ≤ 6 linhas"; reservar o último ciclo à medição, não à mudança.
- **Escrever com `Write`/`Edit` (não `printf`) arquivos com caminhos Windows**; ferramenta Bash mata comandos em 120 s (`esperar` ≤ 100 s).
- Custo real ≈ 0,5–0,8M tokens/ciclo (+0,3–0,5M por case novo): cabe em 1 sessão por ciclo; planejar pausa por rate limit (retomar o mesmo agente por `SendMessage`, `ESTADO.md` como fonte de verdade).
- **Fase 2:** a dispersão real de A (3,2–8,5 pp) foi menor que a assumida, então ≈ 26 runs/braço (não 35) detectam 1 pergunta; B n=1 por caso só dá indício. Próximo desenho: avaliador realmente cego, B com n ≥ 3 por caso e a candidata F7 testada em reps (`melhoria\RELATORIO-FASE2.md` seção 10). Defeitos do harness (`registrar` sem "manter", `avancar` apagando hashes, cópia cega com `sessao\` fora da Fase 2) são lições de ferramenta de processo, listados no mesmo relatório.
- **Ciclo 8:** decidir a mudança e o caso **antes** de medir e registrar o que cada critério significa para aquele caso (as perguntas Q7/Q9 dos ciclos 6–7 são Q6/Q7/Q10 no Knight); escrever os critérios de aceite e as ressalvas (n=1, caso trocado) no `LOOP.md` antes do passo 1, para a análise não reinterpretá-los depois. Mudança "planejada" entra no CHANGELOG como **não aplicada**, para o próximo agente não medir a versão errada.
