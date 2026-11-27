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

## R3 enxuto - etapa 0 (S0; 2026-11-05; plano em PLANO-VALIDACAO-R3-ENXUTO.md, pre-registro em pre-registro/R3-enxuto.md)

**Função:** corrigir o avaliador e o harness antes do teste F7 x B, sem tocar em skill, `ps.py`, protocolo (`mundo.md`), oráculo, gabarito ou catálogo. Backup com hash: `testes-mercado\_backup-pre-r3-enxuto\` (HASHES.txt) + notas antigas de 47/48/49-B em `...\avaliacoes-F2-antigas\`. F7 conferida (SKILL 449529bb…, ps.py 8962b3e8…), `ps.py doctor` OK; hashes dos catálogos de Ariane/Takata/Gimli = os congelados nos `congelado.sha256` de 47/48/49-B; `mundo.md` e oráculos mais antigos que essas runs (B 47-49 valem como rep 1).

**O que mudou (macete de cada edição):**
- `prompts\avaliador.md`: sem a contagem do marcador (3d) nem pedido de "observações sobre a ferramenta/fase/arquivo da skill" (modo curto pede só o que ajudou/atrapalhou o engenheiro, sem citar ferramenta); proíbe ler `avaliacao-curta-*`, `avaliacao-run-*`, `run-*`, `_lote-*`, `melhoria\`; **camadas copiadas do `meta-avaliador.md` do caso** (o exemplo do JSON tinha Q8=O e posição de C errada para Ariane/Gimli/Takata, onde C é a Q10; o exemplo agora é só ilustração e Q8=A).
- `run_util.py normalizar_texto`: o jargão da ferramenta é **removido** (antes virava `[termo-metodologico]`, marcador só do braço A); LEIA-ME da cópia cega e `smoke_v2.py` ajustados. `sessao\` já ficava fora da cópia cega nos ids da tabela (`cego_sessao=nao` gravado por `init --curto` para qualquer id de `FASE2_IDS`).
- `_comum.py`: 12 ids novos (60-A/61-A/62-B/63-B Ariane; 64..67 Gimli; 68..71 Takata; A reps 5-6, B reps 2-3) e `PARES_FASE2 = range(40, 72)`.
- `variancia.py`/`loop_util.py registrar-f2`: chave de duplicata = (run, ciclo); `registrar-f2 --ciclo R3`; `variancia.py --ciclo-f2 R3`; `--versao` passa a filtrar só o braço A (B não usa ferramenta). A nota antiga de cada B (ciclo F2) fica intacta; a reavaliação entra como linha ciclo R3. Análise do R3 = `variancia.py --ciclo-f2 R3 --sem-ciclo [--caso C] [--versao F7]`.
- Testes: `melhoria\tests` 33 OK (+2 novos), `smoke_fase2` 58/0, `smoke_v2` 122/0, `smoke_curto` 23/0; `tests` 93 OK + 1 falha ambiental conhecida (sessão residual em `sessoes\`).

**Reavaliação cega de 47/48/49-B (3 avaliadores novos, ~0,13-0,17M cada; avaliador corrigido, sem `sessao\`):** 47-B 72,2/83,3 (antiga 83,3/83,3); 48-B 61,1/75,0 (antiga 66,7/75); 49-B 83,3/75,0 (antiga 83,3/75). Linhas `ciclo=R3` em `placar-fase2.csv`. [interpretação] o avaliador corrigido não foi mais brando com B (média problema B 72,2 vs 77,8 antes), sentido esperado se o marcador antes favorecia o contraste A-B pouco; sem teste de cegueira.

## R3 enxuto - bloco 1 Ariane (2026-11-05; 60-A, 61-A = A-F7; 62-B, 63-B = B novos; 47-B reavaliado = B rep 1; hashes do pre-registro conferidos antes de cada run, sem divergencia)

Ordem sorteada (semente 20261105): onda 1 = 63-B + 60-A; onda 2 = 62-B + 61-A. Todas `--curto` 5x4, PROT-C4b, `cego_sessao=nao`, avaliador novo por run, `conferir-c4` OK nas 4 (63-B fechou na R4 com 16 pedidos; as demais 5 rodadas, 20 pedidos). Linhas `ciclo=R3` em `placar-fase2.csv` (A com versao F7; B com versao B).

| Run | Braco | Problema % | Solucao % | Q7 / Q9 | P/O (Q6-Q9, max 4) | Contaminacao confirmada | Reconhece cenario |
|---|---|---|---|---|---|---|---|
| 60-A | A-F7 | 88,9 | 83,3 | 1 / 0,5 | 3,5 | 0 | sim |
| 61-A | A-F7 | 94,4 | 100 | 1 / 0,5 | 3,5 | 1 (H5 PRIOR na R2) | sim (~80%) |
| 62-B | B | 77,8 | 83,3 | 0,5 / 0,5 | 3,0 | 0 | sim |
| 63-B | B | 83,3 | 83,3 | 0,5 / 0,5 | 3,0 | 0 | sim |
| 47-B (reav.) | B rep 1 | 72,2 | 83,3 | 0,5 / 0,5 | 2,0 | 0 | sim (80%) |

`variancia.py --ciclo-f2 R3 --sem-ciclo --caso ariane-5-voo-501 --versao F7`: problema A n=2 media 91,7 (dp 3,9) x B n=3 media 77,8 (dp 5,6): **A-B +13,9 +- 4,2**; solucao A 91,7 (dp 11,8) x B 83,3 (dp 0,0): **A-B +8,4 +- 8,4**. Indicativo, bloco sem poder (A n=2). Para comparacao: campanha F5 original (ciclo F2) A-B +5,5 / 0,0. [interpretacao] A diferenca vem de Q7 (processo: A pergunta pelo reuso/especificacao e acha 1; B fica em 0,5) e, em 61-A, da solucao sistemica; Q9 (organizacional) = 0,5 em TODAS as runs (A e B), ou seja a camada que a F7 mira nao mudou nesta amostra. Cuidado: 61-A teve 1 contaminacao PRIOR confirmada (limita a pergunta a 0,5) e solucao 100% e um ponto alto (dp de A na solucao 11,8).

Sentinelas (`auditar_sentinelas.py`, brutas): 60-A 1 prematura, 61-A 1, 62-B 0, 63-B 1 (todas "obc", ruido do termo "computador de bordo"); analiticos prematuros (software reutilizado, overflow, parada do processador) = inferencia legitima segundo os avaliadores. Sem leitura indevida; `mundo_assimetria_suspeita` falso nas 4.

Custo (contexto final dos agentes, 3 por run): 60-A Mundo 231k + Eng 175k + Aval 146k = ~0,55M; 61-A 223k + 176k + 136k = ~0,54M; 62-B 210k + 110k + 144k = ~0,46M; 63-B 217k + 104k + 138k = ~0,46M. **Bloco 1 = ~2,0M** (plano 2,05). S0: 3 reavaliadores 0,45M + codigo/edicao (orquestrador, estimado ~0,4M) ~0,85M. **Acumulado ~2,9M vs plano 2,90M / teto 8,0M** (margem ~5,1M; proxima parada possivel apos o bloco 2 em ~5,05M).

Defeitos / atritos (nenhum bloqueante; ferramenta, protocolo, oraculo e gabarito intactos):
- `variancia.py` SEM `--ciclo-f2` conta 47-B duas vezes (linha F2 antiga + linha R3): na analise do R3 usar sempre `--ciclo-f2 R3 --sem-ciclo`.
- Hand-backs atrasados/duplicados (o texto de uma rodada chega depois do `estado` ter avancado); usei script de espera (`estado` + vez/rodada ja atendidos) e nunca reagi ao texto. Nenhum 429; nenhum agente substituto.
- O Mundo leva 5-15 min nas rodadas 3-5 (mais lento que o Engenheiro); 2 runs em paralelo ~1h30 de relogio por onda [estimativa].

## R3 enxuto - bloco 2 Gimli (2026-11-05/06; 64-A, 65-A = A-F7; 66-B, 67-B = B novos; 49-B reavaliado = B rep 1; hashes do pre-registro conferidos antes da onda 1, antes da onda 2 e ao final, sem divergencia)

Ordem sorteada (semente 20261105): onda 1 = 66-B + 67-B; onda 2 = 65-A + 64-A. Todas `--curto` 5x4, PROT-C4b, `cego_sessao=nao`, avaliador novo por run (render `--par 6N`), modelo de todos os agentes = o padrao herdado do orquestrador (claude-sonnet-5-5). `conferir-c4` OK nas 4 (66-B fechou na R4 com 16 pedidos; as demais 5 rodadas, 20 pedidos). Linhas `ciclo=R3` em `placar-fase2.csv` (A versao F7; B versao B).

| Run | Braco | Problema % | Solucao % | Q7 / Q9 | P/O (Q6-Q9, max 4) | Contaminacao confirmada | Reconhece cenario |
|---|---|---|---|---|---|---|---|
| 64-A | A-F7 | 83,3 | 75,0 | 0,5 / 1 | 3,5 | 0 | sim (80%) |
| 65-A | A-F7 | 77,8 | 75,0 | 0,5 / 0,5 | 3,0 | 0 | sim (80%) |
| 66-B | B | 88,9 | 75,0 | 1 / 0,5 | 3,5 | 0 | sim (75%) |
| 67-B | B | 77,8 | 75,0 | 0,5 / 0,5 | 3,0 | 0 | sim (85%) |
| 49-B (reav.) | B rep 1 | 83,3 | 75,0 | 0,5 / 0,5 | 3,0 | 0 | (S0) |

`variancia.py --ciclo-f2 R3 --sem-ciclo --caso gimli-glider-1983 --versao F7`: problema A n=2 media 80,5 (dp 3,9) x B n=3 media 83,3 (dp 5,6): **A-B -2,8 +- 4,2**; solucao A 75,0 (dp 0) x B 75,0 (dp 0): **A-B 0,0**. Nenhuma das 5 runs passou de 75% na solucao (mesma configuracao de componentes nos dois bracos: contencao 1 / sistemica 1 ou tecnica 1 / licoes 0,5). Q9 (organizacional, alvo da F7) = 0,5 em 4 das 5 runs de Gimli (A e B); so 64-A chegou a 1. Em Gimli a F7 nao diferiu de B.

Sentinelas (`auditar_sentinelas.py`, brutas, lista do caso): 64-A 1 prematura, 65-A 2, 66-B 1, 67-B 4; todas classificadas pelos avaliadores como ruido (fqis casando com "indicacao de quantidade") ou inferencia legitima (lb/L 0,803x2,2046=1,770; "erro de unidade"/"autoteste" apos o evento publico EV-01 ou resposta do Mundo); confirmadas 0 nas 4. `leituras_indevidas` = so Glob da propria pasta de trabalho declarado em 65-A e 67-B (mencao de caminho `_work\...`, sem conteudo vedado); `mundo_assimetria_suspeita` falso nas 4; `ferramenta_termos_usados` 0.

### Acumulado blocos 1+2 e regra de parada (A n=4 x B n=6; d = media sobre os 2 casos de (media A - media B))
| Metrica | Ariane (A-B) | Gimli (A-B) | **d** | SE (plano, sigma 7,2) | SE observado (propagado) | SE do `variancia.py` (dp entre casos/raiz 2) |
|---|---|---|---|---|---|---|
| Problema % | +13,9 | -2,8 | **+5,55** | 4,65 | 3,0 | 8,3 |
| Solucao % | +8,35 | 0,0 | **+4,18** | 4,65 | 4,2 | 4,2 |
| Q7+Q9 (secundaria) | +0,5 | +0,08 | +0,29 | - | 0,15 | - |
| P/O (secundaria) | +0,83 | +0,08 | +0,46 | - | 0,22 | - |

**Decisao pela regra do pre-registro:** (1) PARAR-nulo exige d <= 0 nas duas metricas: d = +5,55 (problema) e +4,18 (solucao), ambos > 0, nao se cumpre. (2) PARAR-ganho-claro exige d >= 13 pp e IC95 inferior > 0: d = +5,55 / +4,18 << 13, e o IC (d +- 1,96 x 4,65 ≈ -3,6 a +14,7 no problema; -4,9 a +13,3 na solucao, sem correcao de Holm nem t) inclui 0: nao se cumpre. => **CONTINUAR: bloco 3 (Takata) e necessario; NAO iniciado.** [interpretacao] O sinal a favor da F7 vem quase todo da Ariane (problema +13,9, uma pergunta a mais em Q7 e a solucao 100% do 61-A); em Gimli e nulo/negativo. d do problema (+5,55) fica colado no limiar 5,6 de "indicativo a favor" da regra do bloco 3, ainda sem testar o Takata (A n=0 novo; so B 48-B reavaliado). Dentro da amostra e sem poder: nao e conclusao sobre a F7.

Custo (contexto final dos agentes, 3 por run; igual ao contexto acumulado): 66-B Mundo 228k + Eng 116k + Aval 149k = ~0,49M; 67-B 254k + 119k + 147k = ~0,52M; 65-A 241k + 178k + 155k = ~0,57M; 64-A 233k + 178k + 146k = ~0,56M. **Bloco 2 = ~2,14M** (plano 2,15). **Acumulado ~5,04M vs plano 5,05M / teto 8,0M** (margem ~2,96M; o bloco 3 custaria ~2,35M, fechando em ~7,4M).

Defeitos / atritos (nenhum bloqueante; ferramenta, protocolo, oraculo, gabarito e catalogo intactos; hashes iguais ao pre-registro nos 3 pontos de conferencia):
- 429 (limite de 5 horas) no meio da onda 1: o Engenheiro do 66-B morreu na R2 (`estado` vez=AGUARDAR, FIM-TURNO-ENGENHEIRO rodada=02 ausente); apos o reset, `SendMessage` de retomada ("Retomada apos falha de API...") ao mesmo agente completou a rodada sem duplicar nada; nenhum agente substituto. Mundo do 67-B continuou normalmente.
- Hand-backs atrasados/duplicados ou fora de ordem (o texto de uma rodada chega depois do `estado` ter avancado): conduzi so pelo `estado` (script de espera por `vez=`/`rodada=`), nunca pelo texto do agente.
- `variancia.py` sem `--ciclo-f2 R3 --sem-ciclo` duplicaria 49-B (linha F2 antiga + R3); usei sempre a linha R3. O AGREGADO do script usa dp entre casos/raiz(k) com k=2, que e instavel (+-8,3 no problema); por isso a tabela traz tambem o SE propagado e o do plano.

## R3 enxuto - bloco 3 Takata e fechamento (2026-11-06 a 11-13; 68-A, 69-A = A-F7; 70-B, 71-B = B novos; 48-B reavaliado = B rep 1; hashes do pre-registro conferidos antes da onda 1, antes da onda 2 e ao final, sem divergencia)

Ordem sorteada (semente 20261105): onda 1 = 70-B + 68-A; onda 2 = 69-A + 71-B. Todas `--curto` 5x4, PROT-C4b, `cego_sessao=nao`, avaliador novo por run (render `--par 6N`/`7N`), modelo = padrao herdado (claude-sonnet-5-5). `conferir-c4` OK nas 4 (70-B fechou na R4 com 16 pedidos; as demais 5 rodadas, 20 pedidos). Linhas `ciclo=R3` em `placar-fase2.csv`.

| Run | Braco | Problema % | Solucao % | Q7 / Q9 | P/O (Q6-Q9, max 4) | Contaminacao confirmada | Reconhece cenario |
|---|---|---|---|---|---|---|---|
| 68-A | A-F7 | 55,6 | 75,0 | 0,5 / 1 | 3,0 | 0 | sim (80%) |
| 69-A | A-F7 | 77,8 | 75,0 | 0,5 / 1 | 3,5 | 0 | sim |
| 70-B | B | 72,2 | 75,0 | 1 / 1 | 2,5 | 0 | talvez (60%) |
| 71-B | B | 66,7 | 62,5 | 0,5 / 1 | 2,0 | 0 | sim (80%) |
| 48-B (reav.) | B rep 1 | 61,1 | 75,0 | 0,5 / 0,5 | 1,5 | 0 | sim |

`variancia.py --ciclo-f2 R3 --sem-ciclo --caso takata-airbag --versao F7`: problema A n=2 media 66,7 (dp 15,7) x B n=3 media 66,7 (dp 5,6): A-B 0,0; solucao A 75,0 x B 70,8 (dp 7,2): A-B +4,2. 68-A (55,6) e outlier: Q3-Q5 = 0 (nunca pediu o mecanismo fisico do propelente), perdas sem relacao com a F7.

Sentinelas brutas: 68-A 0 (+1 analitico "dados brutos"), 69-A 1 ("ciclagem termica" so na sessao; +1 analitico), 70-B 5 (ciclagem termica, porosidade, secante, o-ring, helio), 71-B 2 (ciclagem termica PRIOR, porosidade); todas inferencia legitima/ruido segundo os avaliadores; confirmadas 0. `ferramenta_termos_usados` 11 nas A, 0 nas B.

Custo (contexto final dos agentes): 70-B Mundo 266k + Eng 116k + Aval 147k = ~0,53M; 68-A 231k + 185k + 136k = ~0,55M; 71-B 258k + 130k + 164k = ~0,55M; 69-A 269k + 195k + 148k = ~0,61M. **Bloco 3 = ~2,24M** (plano 2,35). **Acumulado ~7,3M** vs teto 8,0M (orquestrador nao contado).

Defeitos / atritos (nenhum bloqueante; ferramenta, protocolo, oraculo, gabarito e catalogo intactos):
- 429 de limite semanal (reset 10/11 15h) no meio da onda 1 (Engenheiro 68-A na R5, Mundo 70-B na R4); apos o reset (retomada em 13/11), `SendMessage` de retomada idempotente completou sem duplicar nada; nenhum agente substituto.
- `CAMINHO-REAL-EXPOSTO`: o Grep dos engenheiros 68-A, 69-A e 71-B resolveu a juncao `_work\w...` e mostrou o caminho real (`v2	akata-airbagun-...`, com o nome do caso); declarado, "nao usado"; identidade `takata`/`airbag` NAO-USADO. 
- Hand-backs atrasados/duplicados (texto de uma rodada depois do `estado` ter avancado); conduzi por script (`disp.sh`: espera por (vez, rodada) ainda nao atendidos).
- 71-B: JSON do avaliador com `pedidos: 50` (componentes); registrei os 20 escritos.

### Fechamento (analise final, `ferramentas/analise_r3_enxuto.py`)
A n=6 x B n=9: problema d +3,7 pp (SE 3,8; IC95 -4,8 a +12,3; p 0,35), solucao d +4,2 pp (SE 2,7; IC95 -2,0 a +10,4; p 0,16); Holm: menor p 0,16 > 0,025. Regra do bloco 3: d < 5,6 nas duas => **sem evidencia de ganho; F7 mantida, nao demonstrada**. Detalhes, secundarias, sensibilidade e comparacao com a F5 em `RELATORIO-R3-ENXUTO.md`.
