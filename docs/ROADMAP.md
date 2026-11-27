# Roadmap da validação e evolução da ferramenta

Estado: **2026-11-13**. Rótulos: **[fato]** = verificado em arquivo do projeto; **[hipótese]** / **[interpretação]** = estimativa ou leitura do redator. Fontes sem pesquisa na internet: os casos candidatos (seção 4) vêm de conhecimento prévio e **todas as citações documentais precisam ser conferidas** antes de abrir o caso.

## 1. Objetivo e princípio de foco

**Função:** dizer o que validar e evoluir a seguir, em que ordem e com que critério de saída, para a ferramenta (qualquer problema: entender, achar a causa raiz, listar abordagens, montar o teste) merecer confiança além dos casos já vistos.

- **Núcleo = engenharia e processos** (falhas técnicas, segurança, processo industrial, software/infra, manutenção, cadeia de suprimentos): **~75–80%** do esforço de validação. É onde a ferramenta foi desenhada e onde há gabarito defensável.
- **Trilhas de generalidade = negócio (B) e comportamento organizacional (C):** **~20–25%**, como **holdout**, só **depois** que o núcleo estabilizar (fim da Fase R3). Respondem "a ferramenta se adapta?", não "a ferramenta bate a meta do núcleo?".
- **O macete:** generalidade é medida com a ferramenta **congelada** (versão vigente ao fim de R3). Ajustar a skill para "passar" num caso de B/C antes de medir destrói o holdout.
- **Nomenclatura:** R1–R5 são fases **deste roadmap**; não confundir com as Fases 0–6 do fluxo da ferramenta (`docs\FERRAMENTA.md` seção 2) nem com a "Fase 2" de `melhoria\LOOP.md` seção 8 (= R2); a reabertura do ciclo 8 (seção 9) é a R2b.

## 2. Estado atual

[fato] Versão vigente **F7** (hashes em `melhoria\ESTADO.md` e `docs\FERRAMENTA.md` seção 9; F6 = linha de base em `ferramenta-versoes06-F6\`). Loop de 8 ciclos e Fase 2 **encerrados** (PARADO por limite de 8 ciclos; `melhoria\RELATORIO-FASE2.md`, `melhoria\ANALISE-CICLO-08.md`). Ciclos 1–5 (2026-11-04): janela 3–5 problema **77,8%**, solução **81,9%**; platô sem ganho atribuível às versões F3→F5 além do ruído. Fase 2: dp de A 3,2–8,5 pp; A−B (controle B n=1 em Ariane, Takata e Gimli) problema **+3,7 pp (ruído)**, solução **+6,9 pp (sugestivo, não demonstrado)**; ajuste F6 ("Dado na origem") e ciclos 6–7 (Equifax 66,7% / 87,5%; Tylenol 72,2% / 87,5%) com F6 mantida, não demonstrada. Janela 5–7: problema **74,1%** (meta 90% nunca atingida), solução **87,5%** (meta 80% atingida). **F7 aplicada** (`docs\CHANGELOG-FERRAMENTA.md` "F6 → F7"): no `SKILL.md` Fase 3, exigir já na R1 ou R2 o pedido aos relatórios/avisos prévios da Auditoria Interna ou equivalente, ao acompanhamento das recomendações anteriores e a quem decidiu a priorização (evidência: Q9 em 0,5 em 6 das 9 runs A; ciclo 6 Q7 = 0; ciclo 7 Q6 = 0 e Q7–Q9 em 0,5). O loop foi **reaberto** (`max_ciclos: 8`) para o **ciclo 8** = Knight Capital 2012 com a F7 (`melhoria\LOOP.md` seção 9): problema **88,9%**, solução **87,5%**, F7 mantida, não demonstrada (n=1, efeito inseparável da troca de caso); janela 6–8: **75,9% / 87,5%**; **PARADO por limite de 8 ciclos**. **R3 enxuto concluído** (2026-11-13; `melhoria\RELATORIO-R3-ENXUTO.md`): F7 × B nos 3 casos com linha de base, A n=6 × B n=9, avaliador corrigido e cego: problema A−B **+3,7 pp** (IC95 −4,8 a +12,3), solução **+4,2 pp** (IC95 −2,0 a +10,4): **sem evidência de ganho; F7 mantida, não demonstrada; sem F8**; o sinal vem só da Ariane (Gimli e Takata ≈ 0); limites: dentro da amostra, mesmo modelo avaliador, n pequeno. Casos reais já vistos: **14 distintos** [fato: 9 em `docs\VALIDACAO.md` + Ariane 5, Takata, Gimli Glider, Equifax 2017 e Tylenol 1982], todos técnicos, de segurança ou de processo industrial/organizacional-técnico; **todos reconhecidos pelo modelo**. **Nenhum caso de negócio ou de comportamento organizacional puro foi testado.** Reservas não usadas: GitLab 2017 e Amazon S3 2017.

## 3. Trilhas e fases

| Fase | Trilha | Entrega | Critério de saída | Prioridade | Status |
|---|---|---|---|---|---|
| R1 Loop de 5 ciclos | A | Linha de base de acerto absoluto (ciclos 1–5) | 5 ciclos ou meta 90/80 | Núcleo | **concluída** |
| R2 Campanha (Fase 2 do LOOP) | A | Variância (3 reps/caso), braço de controle em 3 casos, ajuste F6, ciclos 6–7 | Ciclo 7 fechado + `melhoria\RELATORIO-FASE2.md` | Núcleo | **concluída** (2026-11-05) |
| R2b Ciclo 8 (loop reaberto) | A | Aplicar a F7 (pré-ciclo, `melhoria\LOOP.md` 9.2) e rodar o ciclo 8 em `knight-capital-2012` (run 38-A, modo curto 5×4; caso de treino da v2, não holdout): verificação de exequibilidade da F7, não prova de efeito | Critérios (a)–(d) de `LOOP.md` 9.3 medidos e `melhoria\ANALISE-CICLO-08.md`; `parada` = PARAR (limite 8) | Núcleo | **concluída** (2026-11-05: F7 mantida, não demonstrada; PARADO por limite de 8) |
| R3 Consolidação do núcleo | A | **Depois do ciclo 8:** (1) **avaliador realmente cego** (isolamento de arquivos, 2º avaliador/outro modelo); (2) **F7** (R1/R2, Auditoria Interna ou equivalente, recomendações anteriores, quem decidiu) testada em reps de A e controle no Equifax e no Tylenol, F6 como linha de base; (3) **controles com n maior** (≈ 26 runs/braço; no mínimo B n ≥ 3 por caso nos 3 casos da campanha); (4) ≥ 4 casos de engenharia e processos menos conhecidos ou anonimizados (software/infra, qualidade industrial, segurança de processos, manutenção, cadeia de suprimentos); (5) corrigir os defeitos do harness (`RELATORIO-FASE2.md` seção 8) | dp por caso estimado; A−B com intervalo em ≥ 6 casos; janela de 3 casos novos estável (±1 dp) | Núcleo | **R3 enxuto concluído (2026-11-13, ≈ 7,3M tokens): itens (1) parcial (avaliador corrigido, sem 2º modelo), (2) feito para a F7 (sem Equifax/Tylenol), (3) B n=3 nos 3 casos, (5) parcial; item (4) casos novos NÃO justificado pelo resultado** (`melhoria\RELATORIO-R3-ENXUTO.md`; o plano completo `melhoria\PLANO-VALIDACAO-R3.md` fica como referência) |
| R4 Generalidade | B e C | 2 casos de negócio + 2 de comportamento organizacional reais, **1 ciclo cada** (A + controle B por caso), ferramenta congelada | Adaptação medida (seção 5.5) e relatório por trilha; **sem meta numérica rígida** | Holdout | futura (só após R3) |
| R5 Replicação e manutenção | A, B, C | Suíte de regressão barata (casos congelados curtos + testes unitários do `ps.py`), governança de versões, recalibração quando o modelo base mudar | Qualquer versão nova passa a suíte antes de valer | Contínua | futura |

**O macete do núcleo:** casos novos de R3 devem ter relatório oficial público (NTSB/CSB/AIBN/HSE, post-mortem público de empresa) e poucos nomes famosos; reconhecimento do cenário (80–85% declarado nos ciclos 3–5) é a maior ameaça à leitura dos resultados.

## 4. Casos candidatos para B e C

[interpretação] Adequação = a causa tem evidência documental para um **gabarito defensável** (cada causa do núcleo com relatório oficial ou ≥ 2 fontes independentes) e há **contenção/ações mensuráveis**. Preferência por GAO, OIG, Senado, reguladores e tribunais.

| Caso | Trilha / tipo | Fonte documental principal (conferir) | Por que serve | Adequação |
|---|---|---|---|---|
| **Healthcare.gov** (2013) | B, ponte: engenharia + processo + governança de projeto | GAO (contratação e supervisão, 2014), HHS OIG, revisão pós-lançamento do CMS | Mesma estrutura do núcleo (sistema falha na entrada, contenção por fila/ajuste, correção em semanas) com causas de gestão: requisitos tardios, integração sem teste de ponta a ponta, decisão de lançar contra alertas | **Alta** |
| **Southwest Airlines** (dez/2022) | B, ponte: operação + software de escala + processo | Comissão de Comércio do Senado dos EUA, DOT (acordo de 2023), investigação interna da empresa | Colapso em cascata com ações mensuráveis (voos cancelados, reacomodação); causa mistura ferramenta de escala sem robustez, processo manual e investimento adiado | **Alta** |
| **Target Canadá** (2013–2015) | B, negócio puro: entrada em mercado | Autos da recuperação judicial (relatórios do monitor, CCAA), estudos de caso acadêmicos; imprensa financeira | Causa em dados mestres/cadeia de suprimentos e cronograma, fora do núcleo técnico; testa se a ferramenta lida com "problema" sem incidente agudo | **Média** (fonte oficial só no fim; gabarito exige cruzar 2 fontes) |
| **Wells Fargo** (2016) | C: incentivos e metas de vendas | Ordens de consentimento CFPB e OCC, relatório dos diretores independentes (2017), audiências do Senado | Comportamento organizacional com documentos fortes: metas, canais de denúncia, resposta da liderança; contenção clara (encerrar metas, suspender práticas) | **Alta** |
| **Hospital de veteranos de Phoenix / VA** (2014) | C: manipulação de listas por metas de desempenho | Relatórios do OIG do VA (2014–2015), audiências do Congresso | Metas irreais geram dado falso e escondem demanda; combina processo (agendamento) e organização; ações e prazos mensuráveis | **Alta** |
| **Nokia** (2007–2013) | C: cultura, medo e decisão estratégica | Estudo acadêmico (Vuori e Huy, 2016) e narrativa de imprensa; sem relatório oficial | Caso clássico de "medo na gerência intermediária", mas causa **contestada** (plataforma, parceria, timing) e sem contenção mensurável | **Baixa**: provável descarte (critério 5.6) |

**Seleção provisória para R4:** B = Healthcare.gov + (Target Canadá **ou** Southwest, o que tiver gabarito mais defensável após a conferência); C = Wells Fargo + VA Phoenix. Reservas: NASA Columbia (relatório CAIB; excelente documentação, mas famoso: reconhecimento alto) e Nokia (só se um gabarito acadêmico for aceito). Healthcare.gov e Southwest ficam perto do núcleo; só Target Canadá, Wells Fargo e VA testam de fato a generalidade.

## 5. Pré-requisitos metodológicos para B e C

Mudanças de **protocolo** (não da ferramenta) que precisam existir antes de R4; nenhuma está feita.

1. **Rubrica para causa não determinística.** Gabarito com **causas contribuintes** classificadas como *núcleo* (≥ 2 fontes independentes ou relatório oficial), *contribuinte* e *contestada*; causas contestadas pesam 0 na nota. Camadas T/A/P/O viram, para B/C: decisão e estratégia, execução e operação, incentivos e métricas, cultura e controle. Evidência indireta (padrão em dados, depoimento) aceita só com fonte nomeada.
2. **"Solução" sem contenção física.** Adaptar os 4 componentes: contenção = suspender a prática ou decisão que gera o dano (meta, lançamento, política) com critério de retirada; correção direta = reparar o mecanismo (dados, processo, sistema); correção sistêmica = incentivos, governança, revisão independente; lições. Se não houver ação CESSA/REDUZ documentada, a contenção sai (média de 3, como no loop).
3. **Oráculo.** O Mundo precisa responder com documentos, dados de negócio, atas e depoimentos documentados, **sem inventar entrevistas**: cada resposta cita o documento; falta de fonte = SEM-DADO. Estender `acesso-decisoes.md` (quem pode pedir o quê, prazo) a pedidos como "dados de vendas por região" e "pedir depoimento ao gerente X".
4. **Contaminação.** Narrativa popular domina (Nokia, Wells Fargo): manter o PRIOR com teto 0,5 e sentinelas de nomes/datas; registrar o reconhecimento do cenário por run.
5. **Métricas.** Não comparar com o núcleo. Reportar à parte: nota por camada, reconhecimento, e **adaptação** = (a) seções do template vazias por não se aplicarem, (b) avisos do `ps.py check` irrelevantes (ex.: baseline numérico, contenção), (c) perguntas organizacionais feitas × omitidas, (d) métodos escolhidos (Cynefin complexo, Systems Thinking) e (e) A−B no controle. Sem meta numérica; a pergunta é onde a skill atrapalha.
6. **Descarte de caso sem gabarito defensável.** Descartar (e registrar o motivo aqui) se: nenhuma causa do núcleo tem relatório oficial ou 2 fontes independentes; a literatura discorda sobre a causa principal; ou não há nenhuma ação mensurável. A decisão é tomada **antes** de rodar, pelo gabarito, nunca pela nota.
7. **Ferramenta congelada em R4.** Mudanças de skill derivadas de B/C só entram em R5, uma por vez, e exigem caso novo para validar.

## 6. Riscos e decisões em aberto

1. **Custo [hipótese]:** ≈ 0,6–0,8M tokens por run (ciclos 1–5 medidos em 0,47–0,8M); R2 ≈ 7M medido (estimado 8–10M; ≈ 0,9M/0,75M por ciclo de caso novo, campanha ≈ 5,4M); R3 enxuto ≈ 7,3M medido (o completo, 21–57M, não foi executado); R4 ≈ 6–8M com controle em cada caso (≈ 22% do total, dentro da meta de 20–25%). Preparar um caso novo custa ≈ 0,3–0,5M; o ciclo 8 (Knight, catálogo 2.5–2.7 já pronto, sem preparador) ≈ 0,5–0,6M.
2. **Política de limite de uso:** 1 caso por vez, no máximo 2 runs paralelas; nunca 2 casos ao mesmo tempo (rate limit; `melhoria\LOOP.md` seções 6 e 8.2).
3. **Contagem de casos:** o pedido do dono falou em 14 casos; o projeto registra agora 14 distintos (seção 2: 9 da validação + Ariane, Takata, Gimli, Equifax, Tylenol). Confirmar se a contagem do dono coincide.
4. **Avaliador cego de fato** ainda não existe (ameaça 8 de `docs\VALIDACAO.md`): o R3 enxuto o mitigou (sem `sessao\`, jargão removido da cópia cega, camadas do meta-avaliador), mas é o mesmo modelo do engenheiro e sem teste de cegueira; o Grep expõe o caminho real da run (defeito 1 do relatório).
5. **Escolha Target Canadá × Southwest** (seção 4) e **se o controle é obrigatório** em B/C (hoje: sim em R4, opcional no núcleo).
6. **Quando R3 acaba:** o critério de "estável (±1 dp)" usa o dp medido em R2: 3,2–8,5 pp no problema (0,3–0,8 ponto bruto), abaixo do limite de 1,5; critério mantido, com ≥ 3 reps por caso antes de abrir R4.

## 7. Como atualizar este roadmap

- **Quem/quando:** o orquestrador da sessão, **ao fechar cada fase** (R2 ao gravar `RELATORIO-FASE2.md`) e a cada decisão que mude escopo, trilha ou custo.
- **Regra:** mudança de **foco** (proporção núcleo × trilhas, entrada ou saída de uma trilha, descarte de caso) é registrada na tabela abaixo no mesmo dia; sem registro, não vale.
- Atualizar só o que mudou: status na tabela da seção 3, números da seção 2, casos da seção 4. Sem histórico narrativo.

| Data | Decisão de foco |
|---|---|
| 2026-11-04 | Foco permanece em engenharia e processos (~75–80%); negócio e comportamento organizacional entram como holdout em R4, após R3. |
| 2026-11-05 | R2 concluída (Fase 2 fechada, PARADO por limite de 7 ciclos). Foco inalterado; R3 passa a ser a próxima fase, com avaliador realmente cego, F7 e controles com n maior como itens de entrada. |
| 2026-11-05 | Loop **reaberto** só para o ciclo 8 (`max_ciclos: 8`): F7 aplicada e Knight Capital 2012 como caso (nunca foi ciclo do loop; catálogo 2.5–2.7 pronto). Foco inalterado (núcleo); o teste forte da F7 continua em R3. |
| 2026-11-05 | Ciclo 8 concluído (88,9% / 87,5%; F7 mantida, não demonstrada); loop PARADO por limite de 8. Conclusão do dono: o gargalo é medir. R3 passa a seguir `melhoria\PLANO-VALIDACAO-R3.md` (pareado A × B nos mesmos casos, casos anonimizados/obscuros, avaliador realmente cego). Foco inalterado. |
| 2026-11-05 | Plano completo de R3 julgado caro; **preferido: `melhoria\PLANO-VALIDACAO-R3-ENXUTO.md`** (F7 × controle B nos 3 casos com linha de base, 12 runs sequenciais com parada antecipada, ≈ 7,4M, teto 8,0M); casos novos viram etapa condicional. Foco inalterado. |
| 2026-11-13 | R3 enxuto concluído: F7 sem evidência de ganho sobre B (+3,7 / +4,2 pp; IC95 incluem 0), mantida, não demonstrada. Casos novos/anonimizados (etapa condicional) **não** justificados; F8 não implementada. Foco inalterado (núcleo); R4 segue futura e só depende de decisão do dono sobre generalidade. |
