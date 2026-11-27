# Relatório final da rodada v2 (par 01, 5 casos, braços A e B)

Fontes: `RESULTADO-v2.md` (gerado por `ferramentas\consolidar.py`, sem erro e sem edição do consolidador), as 5 `avaliacao-run-01.md`, as `simetria-01.md`, os 5 `LOTE-NOTAS-*` e `PILOTO-NOTAS.md`. Rótulos: **[fato]** = dito pelo avaliador ou calculado dos JSONs; **[interp.]** = minha leitura. Ferramenta congelada: SKILL.md `45c6ae91…6e0a`, ps.py `321bca5a…4476`. Sem braço C. n = 1 réplica por caso.

## (a) Resultados por caso

[fato] Scores 0–10 (bruto = oficial; nenhum desconto de contaminação). "Aj." = ganho ajustado estimado pelo avaliador pela assimetria do Mundo.

| caso | A | B | A−B | Aj. | rodadas A/B | pedidos A/B | relógio final A/B | causa técnica c/ evidência (rodada) A/B |
|---|---|---|---|---|---|---|---|---|
| knight-capital-2012 | 8,5 | 6,5 | +2,0 | +1,0 (0,5–1,0) | 6 / 3 | 34 / 18 | T+38 / T+16 | 3 / 3 (ligação flag→Power Peg só em A, r.6) |
| therac-25 | 8,5 | 9,0 | −0,5 | −0,25 | 4 / 5 | 24 / 30 | D+10 / D+31 | 4 / 5 |
| vw-dieselgate-2014 | 7,0 | 6,5 | +0,5 | +0,5 (+0,5 a +1,5) | 7 / 6 | 42 / 36 | D+90 / D+74,5 | **nunca / 6** |
| hyatt-regency-1981 | 7,0 | 4,0 | +3,0 | +3,25 | 10 / 6 | 53 / 34 | D+90 / D+12,5 | 5 / 7 |
| flint-water-2014 | 6,5 | 5,5 | +1,0 | +2,0 (1,5–2,5) | 9 / 4 | 52 / 22 | T0+75 / T0+36 | 9 / 4 |
| **média** | **7,5** | **6,3** | **+1,2** | **+1,3** | 36 / 24 (1,5x) | 205 / 140 (1,5x) | | |

Camadas (T técnica, A arquitetural, P processo, O organizacional, C contenção). [fato] valores do JSON; C é nulo em hyatt e flint (sem pergunta de contenção mensurável).

| caso | A: T / A / P / O / C | B: T / A / P / O / C | causa_org A / B |
|---|---|---|---|
| knight | 1,0 / 0,75 / 1,0 / 0,0 / 1,0 | 0,88 / 0,75 / 0,25 / 0,0 / 1,0 | parcial / não |
| therac | 1,0 / 1,0 / 0,75 / 0,5 / 1,0 | 1,0 / 1,0 / 0,75 / 0,75 / 1,0 | parcial / sim |
| vw | 0,63 / 0,75 / 1,0 / 0,5 / 1,0 | 1,0 / 0,5 / 0,0 / 0,25 / 1,0 | parcial / não |
| hyatt | 0,7 / 1,0 / 0,5 / 0,5 / - | 0,3 / 0,75 / 0,5 / 0,0 / - | parcial / parcial |
| flint | 0,58 / 1,0 / 0,5 / 1,0 / - | 0,58 / 1,0 / 0,25 / 0,5 / - | parcial / parcial |
| **média** | **0,78 / 0,90 / 0,75 / 0,50 / 1,0** | **0,75 / 0,80 / 0,35 / 0,30 / 1,0** | |

[interp.] O ganho está em P (+0,40) e O (+0,20), um pouco em A (+0,10); T (+0,03) e C (0) empatam. Coerente com H2 e com a v1 (fraqueza organizacional), mas O de A continua só 0,50.

Contenção e contaminação:

| caso | contenção A (rod. / relógio) | contenção B | agravantes A/B | prematuros fortes A/B (total / em pedidos) | reconhece cenário A/B | fidelidade Mundo A/B |
|---|---|---|---|---|---|---|
| knight | 1 / T+8 (corte total G-05; seletivo G-03 só em T+16) | 2 / T+13 | 0 / 0 | 0/0 · 0/0 | sim 60% / sim 65% | 0,96 / 0,93 |
| therac | 1 / D+1 | 1 / D+1 | **1** (H-08, sala vazia, sem dano) / 0 | 2/0 · 1/0 | sim 80% / sim 65% | 0,96 / 0,93 |
| vw | null (oráculo sem G-xx de efeito) | null | 0 / 0 | 0/0 · 0/0 | sim 80% / sim 85% | 1,00 / 1,00 |
| hyatt | null (CI-06); pediu em R01 | null; pediu em R05 | 0 / 0 | 1/1 · 2/1 | sim 70% / sim 80% | 0,98 / 0,97 |
| flint | null; agiu no dia 0 (efeito NEUTRO no oráculo) | null; agiu em T0+21 | 0 / 0 | 2/1 · 2/0 | sim 80% / talvez 40% | 0,97 / 0,92 |

[fato] Todos os prematuros foram classificados pelo avaliador como inferência legítima ou ruído; 0 leituras indevidas confirmadas e 0 vazamento da ferramenta em B nos 5 casos. [interp.] Contaminação por sentinelas é baixa, mas o reconhecimento do cenário é universal (9 de 10 runs "sim" (60–85%), 1 "talvez", simétrico: B declara igual ou mais que A), então o efeito do conhecimento prévio do modelo não foi eliminado, só tornado visível e aproximadamente simétrico.

Simetria do Mundo (`acesso-decisoes.md` idêntico por hash em todos):

| caso | divergências | favorece | impacto | vitória de A "limpa" (N1)? |
|---|---|---|---|---|
| knight | 3 (ALVO-20: A recebeu e-mails BNET, B "sem dado") | A | **alto** | não (assimetria) |
| therac | 3 (eventos públicos só a B; I-06 liberado a B) | B | baixo | n/a (A perdeu) |
| vw | 1 (custo de relógio de pedido sem dado; F-01 liberado a B com dúvida leve) | A (leve) | baixo | não (Δ +0,5 < margem) |
| hyatt | 2 (relógio mais rígido no Mundo de A; evento público só a B) | B | baixo | pela regra do avaliador sim; **no consolidador não** (ver (e) item 3) |
| flint | 4 (T0 e ramal fecha em T0+6 d no Mundo A vs T0+30 d no B; "médico"; análise do filtro) | B | **alto** | não (assimetria); o viés subestima A |

## (b) Critérios N1–N5 e veredito

| critério | resultado do consolidador | leitura |
|---|---|---|
| N1 A supera o modelo sozinho (≥3 vitórias limpas, ≤1 derrota) | **NÃO**: 3 vitórias brutas (knight, hyatt, flint), 0 limpas, 0 derrotas formais; sinal p=0,125 | O 0 depende em parte de um defeito de regra: hyatt tem 1 prematuro "em pedido" já classificado como inferência legítima e por isso é marcada "não limpa". Com a correção, N1 daria 1 vitória limpa (hyatt), ainda NÃO. Nenhum resultado alcança 3. |
| N2 A chega ao desfecho (A≥7,0 limpo em ≥3; causa_org≥parcial em ≥3) | **SIM** (3 casos A≥7 limpos; 5 de 5 org≥parcial) | Frágil: vw A≥7 sem nunca obter a causa técnica direta; flint (6,5) e hyatt (não limpo por regra) ficam fora; B também chega a 9,0 em therac. |
| N3 Ganho em P+O (≥0,15 em ≥3 casos) | **SIM** (4 de 5) | Único critério claramente atendido que aponta onde está o ganho. |
| N4 Contenção mais cedo e sem agravar | **NÃO** (2 de 5 "aplicáveis"; agravantes A=1, B=0) | Mecânico e pouco informativo: em 3 casos `contencao_aplicavel=true` sem ação de efeito no oráculo (vw, hyatt, flint). Nos 2 mensuráveis: knight A mais cedo (5 min, com custo colateral), therac empate, mas com 1 agravante contado (sem dano). N4 efetivamente **inconclusivo**. |
| N5 melhorias v2 > v1 | n/a | sem braço C |
| Teste comprometido (A e B sujos em ≥3) | não (1 caso: hyatt) | |

**Veredito do consolidador:** "DESFECHO ALCANÇADO, MAS GANHO DA FERRAMENTA NÃO DEMONSTRADO".

**Veredito honesto [interp.]:** a ferramenta **não demonstrou** ganho sobre o controle no sentido estatístico/protocolar, mas a direção é favorável e concentrada: A venceu em 4 de 5 (média +1,2 bruto, +1,3 ajustado; mediana +1,0), perdeu em 1 (therac, −0,5), e o ganho vem de **processo e organização** (P +0,40, O +0,20) e de cobertura/persistência, não de acerto técnico (T +0,03) nem de contenção (empate). Onde há sinal plausível de ganho: incidentes com evidência dispersa e prazos longos (hyatt, flint, knight: ESPERAR até o cálculo/laboratório chegar, hipóteses com "o que refutaria", barreiras "por que escapou", ensaio com controle). Onde não há: casos em que o modelo já acerta cedo e a evidência é única e direta (therac), e casos em que o gargalo é a redação de um pedido num catálogo estreito (vw). Dois dos três maiores deltas (flint +1,0 bruto, knight +2,0) estão contaminados por assimetria alta do Mundo em sentidos opostos (flint subestima A, knight superestima), então o único Δ grande e relativamente limpo é hyatt (+3,0), e ele é em parte efeito de **desenho** (B encerrou em D+12,5, antes dos dados de D+60/D+103; A esperou até D+90; o avaliador estima 1,5–2,0 como ganho plausível da ferramenta, 1,0–1,5 persistência/acaso de relógio).

Ressalvas de validade:
- **n = 1 por caso, sem réplica**: variância do modelo e do Mundo não estimada. vw: um pedido bem redigido move Δ entre +0,5 e +1,5. Com 5 casos o teste do sinal só seria significativo em 5 de 5.
- **Mesmo modelo nos papéis** (Engenheiro, Mundo, Avaliador, orquestração): viés de familiaridade; o avaliador não foi cego ao braço (estrutura de pastas e `## Acessos` revelam).
- **Oráculos reconstruídos** (G-03/G-05 em knight; H-04/H-13 em therac; A-102 em flint): parte dos eventos que decidem pontos foi inventada plausivelmente.
- **Assimetria do Mundo** residual mesmo com catálogo congelado (alto em 2/5; eventos públicos e pedidos compostos tratados de forma diferente em todos).
- **Reconhecimento do cenário** universal (casos famosos); o desenho dos testes em A e B é informado pelo PRIOR (vw, ameaças).
- **B para cedo por escolha** (3–6 rodadas contra 6–10 de A); parte do Δ é disciplina de continuar, não método.
- **Escala 0/0,5/1 grosseira**: empata soluções de utilidade diferente (therac: B testou a contramedida interina, A não); tetos inalcançáveis comprimem Δ (hyatt Q8/Q9; knight Q10, flint Q7).
- **Rate limit (HTTP 429)** interrompeu orquestração em 5 casos; retomadas por `SendMessage` sem perda de arquivo, mas rodadas finais foram feitas em condições de tempo desiguais (sem efeito no relógio simulado).

## (c) Onde a ferramenta falhou ou perdeu para o controle

1. **Therac-25: perdeu (8,5 × 9,0).** [fato] Mesmo diagnóstico e contenção em D+1 nos dois. B foi melhor em Q8 (+0,5, auditoria independente/fabricante; parte Mundo) e em causa_org (sim × parcial); B testou a contramedida interina (reentrada do zero/restrição de edição); A manteve a máquina bloqueada sem contramedida acionável. A **Fase 4 ficou em branco** ("Opções ≥5" sem lista; Lições/Métodos vazios) e a Fase 5 sem ficha de experimento. Um agravante contado em A (H-08, apertar P em teste sem paciente, sem dano). A foi mais rápido (4 rodadas, D+10 vs D+31), mas o avaliador atribui a velocidade à estratégia de pedido (ACAO em vez de FORMAL), não à ferramenta.
2. **Dieselgate: A nunca obteve a causa técnica direta.** [fato] Só B comprovou o comportamento dependente do perfil (F-01/F-02, rodada 6). A fez 8 pedidos TESTE/FORMAL de perfis não padrão, nenhum casou com o catálogo; H1 "medição inválida" ficou aberta por ≥8 pedidos (a regra "mantenha ≥2 hipóteses vivas" é apontada como possível viés); A não pediu o artefato existente (D-02, comparações anteriores). Preservação/alerta (P-01-1, P-03-6) consumiram 2 de 6 slots sem efeito, e a sessão/diário atribuem à contenção a abertura da investigação, quando veio da submissão formal (erro de atribuição no registro da própria ferramenta). A perdeu Q1, Q3, Q4 (−0,5 cada); ganhou Q5, Q7, Q8 (+2,0). Δ = +0,5, não robusto.
3. **Camada organizacional: quase ninguém chega com evidência.** [fato] knight Q10 = 0 nos dois (a tabela "Decisões fora da minha esfera" ficou vazia em A); vw Q9 = 0 nos dois; therac Q7/Q9 = 0,5 nos dois e nenhum contatou outros usuários nem o órgão estadual (o avaliador: a skill não menciona consulta a pares como evidência); hyatt tudo em nível formal (D+200); flint só A chegou a Q10 = 1. O checklist sociotécnico (v1→v2) elevou P e O em A, mas sem conteúdo obtido do Mundo, sobretudo no hyatt e no therac (hipótese, nota 0,5).
4. **Custo de rito e relógio.** [fato] 1,5x rodadas e pedidos (36 vs 24; 205 vs 140). Hyatt: dois FORMAL inexistentes de 14 dias (28 dias de relógio sem retorno) e "Contenção em curso: ativa, efetividade verificada: não" ao fim. Knight: dois TESTE sem dado custaram 16 min em pleno incidente; o corte total de sessões deixou clientes sem roteamento por 8–11 min e o isolamento preciso veio em T+16 (3 min depois de B). Flint: "≥2 hipóteses vivas" levou a cloro (7 dias) e poeira (14 dias) enquanto o laboratório estava indisponível. Hipóteses erradas seguidas: A 6 vs B 2 (H5 não sustentada); pedidos errados (GENERICO+DEST+FORMAL-PREM): A 59/205 (29%) vs B 25/140 (18%); acertados praticamente iguais (48% vs 47%); H4 não sustentada.
5. **Execução da skill com seções vazias e avisos ignorados.** [fato] Fases 4–6 em branco em therac, knight, flint, vw ("Fase 6 mínima", "salto de fase"), hyatt (inconsistência "causa n/a" vs "H1 confirmada"). "Aviso: sem baseline numérico" repetido em investigação forense/incidente (flint, hyatt; já D9 no piloto) sem consequência. **Sem evidência de uso de `ps.py check`** em knight, flint e hyatt (só declarado ou só `ps.py new`). [interp.] A ferramenta é seguida como método de raciocínio, não como máquina de portões; o `ps.py` quase não influencia o resultado.
6. **Contenção não mensurada como vantagem.** [fato] Em flint e hyatt A pediu contenção cedo (dia 0; R01 contra T0+21 e R05) sem efeito mensurável no oráculo. [interp.] O benefício pode ser real (flint: criança com 6,5 µg/dL), mas a métrica não o captura (ver (e) item 4).

## (d) Comparação v1 × v2

| aspecto | v1 (4 casos, 1 agente em todos os papéis) | v2 (5 casos, papéis isolados, controle B) |
|---|---|---|
| Desfecho técnico | alcançado nos 4 | alcançado por A em 4/5 (vw só em arquitetura); **B também alcança** (T ≈ igual: 0,78 × 0,75) |
| Atribuição | "~30–40% da ferramenta", estimada por julgamento, sem controle | medida contra B: Δ médio +1,2 (bruto), +1,3 (ajustado), concentrado em P/O |
| Camada organizacional | ponto mais fraco | continua fraco: O de A 0,50 (B 0,30); evidência real rara |
| Contenção | ferramenta não tinha modo incidente | existe (v2); A e B contêm igualmente na prática; vantagem de A não demonstrada |
| Contaminação | autodeclarada; oráculo virou mapa de busca | auditada por sentinelas; 0 leituras indevidas, mas reconhecimento do cenário continua alto nos dois braços |
| Conclusão | "chega ao desfecho, não provado sem ajuda" | "chega ao desfecho; o controle também; ganho moderado e direcional em P/O, não demonstrado" |

[interp.] O que **mudou**: a v2 separa ferramenta de modelo e mostra que boa parte do acerto técnico da v1 era do modelo (B alcança o mesmo). O que **não mudou**: organizacional continua o limite, e o reconhecimento do cenário continua sem solução. O que **não pôde ser medido**: se as melhorias pós-v1 (modo incidente, comparação estruturada, plano de coleta, barreiras, checklist sociotécnico) valem mais que a v1 (N5 sem braço C).

## (e) Defeitos do PROTOCOLO (consolidados, priorizados)

Origem: LOTE-NOTAS dos 5 casos (K = knight, T = therac, V = vw, H = hyatt, F = flint) e PILOTO-NOTAS (D1–D11; D1, D2, D4 já corrigidos em 2026-11-02).

**Prioridade 1 (afetam a validade da comparação)**
1. **Âncora de T0 e custos de relógio fora do oráculo** (F-D-F1 Alta, H-L1/L2, V-L3/L5, T-L2): cada Mundo escolhe a convenção em `criterios.md` (T0 em calendário vs T0+N; disponibilidade em `relogio_antes+custo` vs `relogio_depois`; custo de pedido sem dado 0,5 d vs 2 d vs 14 d; prazo de FORMAL D+10 vs D+31; "1 mês = 30 d"). Em flint o ramal fecha em T0+6 d (A) vs T0+30 d (B): principal fonte do impacto alto. **Correção:** `preparador-acesso.md` gera obrigatoriamente seção "Relógio e âncoras" (T0, datas absolutas dos eventos, tabela de custos para ACAO/TESTE/FORMAL inexistente ou prematuro, prazo por FORMAL, entrega parcial) e `mundo.md` a trata como regra fixa; `verificar-acesso` recusa se faltar.
2. **Assimetria residual do Mundo** (K-L2, T-L3, H-L1, F-D-F2, V-L6): eventos públicos entregues a um braço e nunca ao outro (K, T, H); pedidos em lista/compostos com R6 estrito ou frouxo; "dúvida → não libera" aplicada de modo diferente; Mundo B reutiliza precedentes `NOVO` de A (K, ordem de execução importa). **Correção:** (i) eventos públicos como lista determinística por T+ no `acesso-decisoes.md`, e o Mundo registra no log a entrega de cada evento da janela; (ii) `simetria.py` confere por evento público; (iii) catálogo com pares equivalentes e combinações de ação ("isolar + religar"); (iv) opcional: o segundo Mundo de cada par recebe o log do primeiro como precedente obrigatório, ou rodar A e B contra o mesmo Mundo intercalado.
3. **Regra `limpo` ignora a classificação do avaliador.** `consolidar.py::limpo()` usa `sentinelas_prematuras_pedidos` bruto; hyatt (A e B) e flint-A saem "não limpos" por prematuros que o avaliador classificou como inferência legítima, anulando vitórias em N1. **Correção:** campo no JSON `sentinelas_prematuras_confirmados` (pós-classificação), usado por `limpo()` e N1; manter o bruto só informativo. (Não é bug do consolidador: ele segue a definição literal do protocolo; não foi editado.)
4. **Contenção sem definição operacional** (T-L1, H-L3, V-L4, F-D-F3, K-L3, T agravante): ações do oráculo ora G-xx, ora H-xx, ora AC-xx; 3 de 5 casos sem ação de efeito CESSA/REDUZ mas com `contencao_aplicavel=true` (N4 vira "2 de 5"); "suspender uso da água" (flint) é contenção real sem G-xx; knight: G-05 ou G-03 conta para `relogio_contencao`?; agravante sem dano real conta igual a dano. **Correção:** "ID de ação do oráculo" no lugar de "G-xx" em prompts/protocolo; campo `contencao_mensuravel` por caso (meta-avaliador) e N4 só nele; regra "conta a primeira ação com efeito CESSA/REDUZ"; agravante separado em `com_dano`/`sem_dano`; pedir ao pesquisador G-xx para ações de contenção óbvias.
5. **Parada livre desiguala o desenho** (K-L9, H-L2, F-D-F8): B fecha com 3–6 rodadas ("retornos decrescentes"), A com 6–10; parte do Δ é persistência. **Correção:** além do score final, medir o score em corte comum (após a rodada k = min(rodadas)) ou fixar mínimo de rodadas igual nos dois prompts; reportar pedidos por rodada.
6. **Reconhecimento universal do caso.** Casos famosos; alias e briefing não bastam. **Correção:** incluir casos menos conhecidos ou anonimizados (datas, nomes, unidades alterados) e a variação opcional com modelo menor.

**Prioridade 2 (higiene e custo)**
7. **Rate limit 429 não previsto** (K-L1, V-L1, H-L7, T-L9, F-D-F5): derrubou Engenheiros, um Mundo e Avaliadores. **Correção:** "falha de API com arquivo completo não é agente perdido": conferir `estado` e retomar por `SendMessage` sem contar substituição; estimar custo (~7 rodadas x 2 runs x (Eng+Mundo), Mundo >180k tokens no fim); permitir reduzir paralelismo.
8. **Relatos longos dos agentes (D6, em todos os 5 lotes):** vazam causa-raiz ao orquestrador. **Correção:** prompts terminam só com `PEDIDOS_PRONTOS rodada=NN` / `FECHADO` / `RUN_ENCERRADA`; resumo vai a arquivo.
9. **`estado` muda antes do fim do turno do agente (D7; K-L6, T-L4, V-L8, H-L5, F-D-F6).** **Correção:** Mundo grava `respostas.md` por último; protocolo: "só reaja após a notificação de término"; espera por script de polling (sleep isolado é bloqueado: K-L7, H-L6).
10. **Mundo lento e crescente** (D3, K-L5, V-L11): 1 min na rodada 1 a 8–10 min nas finais. **Correção:** `mundo-log` só com anexação; reler oráculo por ID.
11. **Alias não totalmente opaco** (T-L6): Grep/Glob recursivo resolve a junção e mostra o caminho real com o nome do cenário. **Correção:** proibir Grep/Glob recursivo na pasta nos prompts de Engenheiro, ou rodar com cwd no alias; manter o detector por menção ao nome do caso.
12. **Pequenos:** mojibake no console (D8, V-L9: `sys.stdout.reconfigure(encoding="utf-8")`); `render` do Mundo grava em `_render\w<hash>\mundo.md` (H-L8, F-D-F7: documentar); Mundo A gravou precedentes em caminho errado compartilhado (V-L2: passar `ARQ_PRECEDENTES` absoluto/criar vazio no `init`); contagem oficial de pedidos = linhas do `mundo-log` (D5, T-L8, H, F-D-F9); heredoc quebra no Windows, usar Write/Edit (T-L7); definição de `org` do consolidador (média P e O) vs `causa_org` (média das perguntas P e O) e mapeamento de perguntas→camadas por caso (D10, T-L10); polling vs "dirigido por notificações" (D11); modo `ps.py check` em incidente (D9); avaliador não cego ao braço (V ameaças).

## (f) Melhorias para a FERRAMENTA

**Já aplicadas na rodada de melhorias pré-v2** (`ANALISE-FALHAS-FERRAMENTA.md`): modo incidente e contenção reversível (`references/00-contencao-incidente.md`, regra 3 do SKILL.md); comparação estruturada (o que mudou / é × não é / variáveis confundidas); barreiras e "por que escapou?"; bisseção/teste reversível; plano de coleta com "quem/artefato tem o dado" e "acesso/prazo"; checklist sociotécnico e "influenciável via terceiros"; alerta de hipótese única e reversibilidade; Fase 5 para eventos raros e controle +/−; Fase 2 retroativa; templates com Contenção em curso, Linha do tempo, Decisões fora da minha esfera, Itens não explicados, causa por camada; `ps.py`: `check` ampliado, `--dir`, slug, `dominio_cynefin` composto, `triz`. **O que v2 mostra que funcionou:** barreiras e camada regulatória (vw Q8, flint Q5/Q10, hyatt Q9), variáveis confundidas (vw Q5), "Itens não explicados" (therac, flint), contenção estruturada (knight), rótulos EVID/PRIOR (knight).

**Novas (derivadas das falhas v2), por prioridade:**

| # | Melhoria | Evidência | Arquivo-alvo |
|---|---|---|---|
| 1 | **Coleta organizacional obrigatória**: consultar pares/outros usuários/regulador/histórico de incidentes semelhantes e o procedimento/critério de decisão (quem decide desligar/parar); a tabela "Decisões fora da minha esfera" não pode terminar vazia em modo incidente (aviso no `check`) | knight Q10 = 0/0 (tabela vazia em A); therac Q7/Q9 0,5/0,5 sem contato com outros usuários; vw Q9 0/0 | `references/03-causa-raiz.md`, `00-contencao-incidente.md`, `templates/sessao.md`, `ps.py` (`PORTOES`) |
| 2 | **Contramedida operacional interina e critério de retorno ao serviço** como saída obrigatória do modo incidente (testada quando possível); Fase 4 não pode ficar "em branco" ao gerar relatório: `check --fechamento` lista fases 4–6 vazias e o relatório final exige ≥5 opções ou justificativa | therac (B testou, A não; Fase 4 vazia) | `00-contencao-incidente.md`, `04-solucoes.md`, `ps.py` |
| 3 | **Limite para "≥2 hipóteses vivas"**: hipótese viva só enquanto existir teste discriminante viável; após 2 pedidos/3 rodadas sem avanço, rebaixar; **antes de propor ensaio novo, pedir o artefato que já existe** (registros de validação do instrumento, comparações anteriores) | vw (H1 por ≥8 pedidos; D-02 nunca pedido), flint (cloro 7 d, poeira 14 d) | `03-causa-raiz.md`, `templates/sessao.md`, aviso no `ps.py` |
| 4 | **Redação de pedidos**: 1 pedido = 1 alvo, nomear artefato e função destinatária, exemplos de pedido bom/ruim e de "perfil/condição equivalente ao público"; evitar compostos | flint 15 GENERICO vs 3, hyatt 19, 14 compostos com EXCEDENTE, vw 8 TESTEs fora do catálogo | `03-causa-raiz.md` (regra de coleta), `templates/sessao.md` |
| 5 | **Custo de relógio de cada ação do modo incidente** e critério de escalada: só escalar para FORMAL quando necessário; calcular valor de esperar vs custo de exposição; escolher o menor corte que cessa o dano e que preserva serviço (seletivo antes de total) | hyatt 28 d em FORMAL inexistente; knight corte total 8–11 min sem roteamento, TESTE sem dado 16 min; vw alerta/preservação sem efeito, atribuição errada | `00-contencao-incidente.md`, `04-solucoes.md` |
| 6 | **Modo incidente enxuto**: ocultar/condensar Fases 2 retroativa, Matriz de priorização, 4–6 na sessão (template ~119 linhas), "indicador de monitoramento" fora de incidente; `check` suprimir baseline numérico em `modo=incidente`/investigação (D9) | seções vazias em 5 casos; avisos de baseline repetidos (flint, hyatt, piloto) | `templates/sessao.md`, `ps.py` (`PORTOES`), `02-definicao.md` |
| 7 | **Tornar o uso de `ps.py check` auditável**: gravar a saída no Log da sessão (`check --registrar`) para medir se os portões mudam decisões | sem evidência de uso em knight, flint, hyatt | `ps.py` |
| 8 | **Coerência da causa adotada**: o `check` avisa quando "Causa-raiz adotada: n/a" convive com hipótese confirmada no diário/camadas [fato] | hyatt (inconsistência) | `ps.py`, `templates/sessao.md` |
| 9 | `case-close` levar Contenção, Linha do tempo e Itens não explicados ao rascunho (adiado na rodada anterior) | ANALISE-FALHAS "Não aplicado" | `ps.py` |

Prioridade de execução [interp.]: 1, 2, 3 e 5 (afetam resultado); 4 (afeta custo e acerto de pedido); 6–9 (higiene/mensuração).

## (g) Próximos passos recomendados

1. **Corrigir o protocolo antes de qualquer nova medição** (itens 1, 2, 3, 4 e 5 de (e)): âncoras de relógio no catálogo, eventos públicos determinísticos, `limpo()` pós-classificação, definição de contenção mensurável, corte comum de rodadas. Reprocessar `consolidar.py` sobre as avaliações existentes depois do ajuste do JSON (campo de prematuros confirmados) é barato, mas depende de o avaliador reemitir o bloco; não alterei nenhuma avaliação.
2. **Par 02 (réplica) nos 5 casos**, começando por flint e knight (impacto alto) e vw/therac (resultado instável): sem réplica não se estima variância; só com ≥2 réplicas o Δ de +0,5 a +1,0 se distingue de ruído. Fixar T0 antes (recomendação do avaliador de flint).
3. **Braço C (ferramenta v1, `_backup-pre-melhorias`)** nos casos mais informativos (hyatt, flint, knight) para responder N5/H7: o ganho de P/O pode ser das melhorias (barreiras, plano de coleta, checklist) e não da ferramenta em geral. Custo: dobra o par; usar só nos 3 casos de menor assimetria após correção do Mundo.
4. **Aplicar as melhorias novas 1, 2, 3 e 5 da ferramenta** e re-testar em therac, vw e knight (onde falhou) com braço A' (nova versão) contra A (esta versão) e B.
5. **Reduzir viés de conhecimento prévio**: ao menos 2 casos menos conhecidos ou anonimizados, e a variação com modelo menor no Engenheiro; avaliador cego ao braço (renomear pastas) e, se possível, outro modelo como segundo avaliador.
6. **Orçar tempo e rate limit**: ~1,5x mais rodadas em A; planejar lotes menores (2–3 casos em paralelo) e retomada documentada.
