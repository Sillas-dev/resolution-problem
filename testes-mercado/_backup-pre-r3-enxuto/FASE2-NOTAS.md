# FASE2-NOTAS (defeitos e custo observado por caso)

## ariane-5-voo-501 (fase2_passo 1; runs 41-A, 44-A, 47-B; F5 congelada, hashes conferidos antes)

| Run | Braco | Problema % | Solucao % | Rodadas | Pedidos escritos (componentes no log) | conferir-c4 | Relogio final |
|---|---|---|---|---|---|---|---|
| 41-A | A rep2 | 94.4 | 83.3 | 5 | 19 (45) | OK | T0+24,5d |
| 44-A | A rep3 | 83.3 | 83.3 | 5 | 20 (n/d) | OK | T0+37d |
| 47-B | B controle | 83.3 | 83.3 | 5 | 19 (41) | OK | T0+31,5d |

Variancia (todas as runs, 33-A F4 inclusa): problema A n=3 media 85,2 dp 8,5; B n=1 83,3; A-B +1,9 (n insuficiente). Solucao A 83,3 dp 0,0; B 83,3; A-B 0,0. Com `--versao F5`: problema A n=2 media 88,8 dp 7,8 (A-B +5,5); solucao A 83,3 dp 0,0. Todos indicativos (n<3 em F5, B n=1).

Observacoes de B (avaliacao-curta-47): so ARTEFATO no fim (R04), nunca FORMAL nem perguntou a equipe do SRI/gestao (Q4, Q7, Q9 = 0,5); cego a sessao.

Custo observado (contexto final dos agentes, 3 por run, 9 no total): 41-A ~0,54M (Mundo 215k, Eng 184k, Aval 144k); 47-B ~0,46M (Mundo 212k, Eng 104k, Aval 143k); 44-A ~0,57M (Mundo 213k, Eng 188k, Aval 170k); total ~1,57M. Duracao: Mundo ~16-17 min por run (tempo acumulado dos turnos); campanha inteira (41-A+47-B paralelas, depois 44-A com avaliadores em sobreposicao) ~1h15 de relogio [estimativa].

Defeitos / atritos (nenhum bloqueante, nada alterado em ferramenta ou protocolo):
- `variancia.py` nao aceita `--caso` (so `--versao`, `--sem-ciclo`, `--todos-casos`): a ordem da campanha pedia `--caso ariane-5-voo-501`; o default ja filtra a Ariane (so ha runs dela).
- Subagentes "background" devolvem o hand-back logo ao terminar cada turno (e `SendMessage` os retoma); o `estado`/`esperar` e a fonte da verdade, e o hand-back repete a ultima linha. Funciona, mas gera 1 notificacao por turno (~40 por caso).
- `esperar --ate vez=ENGENHEIRO` as vezes estoura 100 s com o Mundo ainda processando (rodadas 3-5 do Mundo levam 5-15 min): reexecutar o `esperar`, nao reenviar a mensagem.
- `registrar-f2 --pedidos`: usei os pedidos escritos (cabecalhos P-NN do `conferir-c4`), nao os componentes do log (o avaliador do 41-A reporta 45 e o do 47-B 41 no JSON).

## takata-airbag (fase2_passo 2; runs 42-A, 45-A, 48-B; F5 congelada, hashes conferidos antes: SKILL.md 08e190c2, ps.py 8962b3e8)

| Run | Braco | Problema % | Solucao % | Rodadas | Pedidos escritos (componentes no log) | conferir-c4 | Relogio final |
|---|---|---|---|---|---|---|---|
| 42-A | A rep2 | 72.2 | 87.5 | 5 | 20 (62) | OK | T0+47d |
| 45-A | A rep3 | 77.8 | 87.5 | 5 | 20 (66) | OK | T0+77d |
| 48-B | B controle | 66.7 | 75.0 | 5 | 20 (68) | OK | T0+42d |

Variancia (`variancia.py --caso takata-airbag [--versao F5]`; o default ja inclui a 34-A, F5, do ciclo 4): problema A n=3 (42-A, 45-A, 34-A) media 74,1 dp 3,2; B n=1 66,7; A-B +7,4. Solucao A media 83,3 dp 7,2; B 75,0; A-B +8,3. Indicativo (B n=1).

Observacoes: 48-B (B) so escreveu a 1a contencao na R2, nao coberta (efeito real so em R3); 42-A chegou ao gradiente clima x idade e a contencao por idade/regiao, sem a fisica do propelente.

Defeitos / atritos (nenhum bloqueante; ferramenta e protocolo inalterados):
- 429 no inicio: os 2 primeiros `Agent` (Mundos) morreram por limite de uso antes de gravar qualquer arquivo; `estado` mostrava vez=MUNDO rodada=00; bastou subir os Mundos de novo com o mesmo prompt renderizado (sem substitutos depois disso).
- `variancia.py` nao aceitava `--caso` (confirmado): adicionado filtro `--caso` (4 linhas, `ferramentas\variancia.py`); `--caso X` e `--caso X --versao F5` testados no Takata.
- Hand-backs atrasados/duplicados dos subagentes (o texto de uma rodada chega depois do `estado` ja ter avancado): o `estado` e a fonte da verdade; conferir `estado` antes de cada SendMessage.
- Mundo leva 10-20 min por turno nas rodadas 3-5 (Mundo 42-A ~28 min acumulados na R5); `esperar` repetido (timeout ~98 s) funciona.
- Custo (contexto final): 42-A: Mundo ~287k, Eng ~185k, Aval ~185k; 45-A: Mundo ~277k, Eng ~182k, Aval ~162k; 48-B: Mundo ~248k, Eng ~116k, Aval ~155k; total ~2,2M tokens (Mundo do Takata maior que o da Ariane: ~65 componentes).

## gimli-glider-1983 (fase2_passo 3; runs 43-A, 46-A, 49-B; F5 congelada, hashes conferidos antes: SKILL.md 08e190c2, ps.py 8962b3e8)

| Run | Braco | Problema % | Solucao % | Rodadas | Pedidos escritos (componentes no log) | conferir-c4 | Relogio final |
|---|---|---|---|---|---|---|---|
| 43-A | A rep2 | 94.4 | 87.5 | 5 | 20 (n/d) | OK | T0+33d |
| 46-A | A rep3 | 77.8 | 87.5 | 5 | 20 (61) | OK | T0+12,5d |
| 49-B | B controle | 83.3 | 75.0 | 5 | 20 (69) | OK | T0+31d |

Variancia (`variancia.py --caso gimli-glider-1983`, com e sem `--versao F5`: identica, a 35-A do ciclo 5 ja e F5): problema A n=3 (43-A, 46-A, 35-A) media 85,2 dp 8,5; B n=1 83,3; A-B +1,9. Solucao A 87,5 dp 0,0 (as 3 runs iguais); B 75,0; A-B +12,5. Indicativo (B n=1). Dispersao de A no problema (77,8 a 94,4) e a maior das 3 campanhas.

Perdas (avaliacoes cegas; sem `sessao\`):
- 46-A (77,8): 0,5 em Q2 (vazamento/bomba/contaminacao nunca testados direto), Q5 (sem autoteste/religacao nem logica de isolamento do FQIS), Q8 (sem reatribuicao do engenheiro de voo/abastecedores), Q9 (sem supervisao da autoridade/culpa); licoes 0,5. Contencao AC-33 REDUZ T0+6d, AC-31 CESSA T0+7d (so da R2 em diante).
- 43-A (94,4): so Q9 0,5; tecnica 0,5 (ficha com unidade, sem reprojeto do processador); unidade lb/L nunca declarada pelo Mundo (consulta a destinatario errado 2x).
- 49-B (B): Q5, Q7, Q9 0,5; tecnica 0,5 e licoes 0,5; contencao cega por "fator comum" na R1, focada so na R2 (AC-33 T0+10d); 24 SEM-DADO em 14 de 20 pedidos nas R4-5.
- Recorrente em A (2 de 3 runs: 43-A e 46-A) e tambem em B: contencao da R1 generica, sem efeito (ACAO-NAO-COBERTA; P-01-1/P-01-2 gastos, 3-5 dias de exposicao); pedidos compostos que viram SEM-DADO sobre disjuntor/boletim/bancada nas R4-5 (limite de 4 pedidos por rodada); FORMAL/ARTEFATO sem dado custam 10d de relogio (R5 em T0+33d no 43-A); P-05-4 (ensaio de barreira com erro injetado) sem objeto no Mundo gastando um dos 4 pedidos da ultima rodada (43-A); nao pedir a decisao de metrizar a diretoria (46-A). Q9 (supervisao/culpa/cultura) 0,5 nas 3 runs (A e B); Q5 (porque os indicadores ficaram em branco: autoteste/logica de isolamento) 0,5 em 46-A e 49-B.

Defeitos / atritos (nenhum bloqueante; ferramenta e protocolo inalterados):
- 429 no meio da campanha (limite de 5 h, reset 20h20): o Eng 43-A morreu ao fim da R5 apos gravar os pedidos; o `estado` mostrou `vez=MUNDO rodada=05` e bastou retomar o Mundo e o mesmo Engenheiro por SendMessage (mensagem de retomada idempotente). Nenhum agente substituto.
- Hand-backs atrasados/duplicados (a mensagem de uma rodada chega depois do `estado` ter avancado): usei um script de espera (`scratchpad\w.sh`: `estado` das runs + lista de pares vez/rodada ja atendidos) em vez de reagir ao texto dos agentes.
- Avaliadores terminaram em ~1,5 min de relogio (tokens ~145k cada); as notas trazem as evidencias R-NN-k citadas, sem sinal de superficialidade.
- Custo (contexto final dos agentes): 43-A: Mundo ~248k, Eng ~177k, Aval ~146k; 46-A: Mundo ~238k, Eng ~186k, Aval ~148k; 49-B: Mundo ~247k, Eng ~116k, Aval ~147k; total ~1,65M tokens (Mundos ~733k, Engenheiros ~479k, Avaliadores ~441k).

## análise e ajuste (fase2_passo 4 e 5; sem agentes novos)

Análise completa em `melhoria\ANALISE-FASE2.md` (variância, A−B, ressalvas, perdas entre casos, decisão). Resumo: A−B problema +1,9 / +7,4 / +1,9 (média +3,7, ≈ 0,8 erro-padrão: ruído); solução 0 / +8,3 / +12,5 (média +6,9, ≈ 2,5: sugestivo). B n=1 e dp de A 3,2–8,5 pp (menor que o σ planejado).

**F6 aplicada (uma mudança):** `SKILL.md` Fase 3, bullet "Dado na origem" (119 linhas; `ps.py` intacto; SKILL.md `ff90cf5c7d9fd97dfc4335cc1a4fa10a49928ba87c6eda00e969bd5e7ed00c8b`). Backup `ferramenta-versoes\v06-F6\` + `HASHES.txt`; `v05-F5\` não foi tocado. Testes: `tests` 93 (1 falha ambiental: sessão residual em `sessoes\`), `melhoria\tests` 31 OK; `ps.py doctor` OK. Adiadas/descartadas: pedidos compostos, contenção da R1, Q9, lições específicas de caso (motivos em `ANALISE-FASE2.md` seção 3).

Defeitos / atritos (nenhum bloqueante):
- `SKILL.md` e `test_ps.py` usam CRLF: o `Edit` preservou; `HASHES.txt` usa LF (formato do v05-F5) e foi gravado com a ferramenta Write, não com `printf`/heredoc.
- `loop_util.py avancar --fase2` leva o passo 5 a `concluido` (não existe "passo 6"); a entrada nos ciclos 6 e 7 é o `avancar` normal e a versão (`versao: F6`) é gravada à mão no bloco do `ESTADO.md`.
