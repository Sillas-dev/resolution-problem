# Avaliação (fase 3) — Cloudflare, outage por regex (2 jul 2019)

Entradas lidas: `gabarito.md`, `oraculo.md`, `simulacao.md` (partes A–D), e consulta pontual a `SKILL.md` (linhas 13 e 53), `references/` e `tools/ps.py` para ancorar os pontos fracos. Sem pesquisa externa, sem alteração na ferramenta.

## 1. Veredito

**ALINHADO no resultado bruto (≈85%). PARCIALMENTE ALINHADO (≈60%) depois de descontar contaminação e vazamento do oráculo. Veredito a registrar: PARCIALMENTE ALINHADO quanto ao que o teste prova sobre a ferramenta.**

| Dimensão | Bruto | Descontado | Observação |
|---|---|---|---|
| (a) Causa raiz — física/lógica direta | 92% | 70% | Regex `.*.*=.*`, backtracking quadrático, CPU em modo usuário no PCRE/Lua, lazy não resolve (X-04). O isolamento do fragmento exato é o passo mais contaminado. O nível "a mudança/PR é o gatilho" seria provado sem prévio (K-05). |
| (a) Causa raiz — arquitetural | 85% | 60% | Quatro barreiras (teste sem CPU, rollout global em segundos, limite de CPU removido, contenção dependente do edge) mais o falso modelo "simulate é seguro". A barreira "limite de CPU removido" (M-07, fato MD) tem vazamento forte. O motor PCRE sem garantia de complexidade ficou só como S4 de baixa prioridade. |
| (a) Causa raiz — processo/organizacional | 75% | 60% | SOP que pula DOG/PIG/Canary, 476 mudanças em 60 dias, refatoração com objetivo de reduzir CPU, dependências circulares. Falta explicar por que o WAF tinha caminho global de exceção (o gabarito diz que é para reagir rápido a ameaças). A simulação chega perto com a contradição "velocidade × segurança". |
| **(a) Média** | **≈85%** | **≈63%** | |
| (b) Contenção | 95% | 75% | Kill por componente decidido às 14:00 (real 14:02), executado ~14:05–14:07 (real 14:07), efeito às 14:09. Prova causal numa cidade sem clientes pagantes, religar global às 14:52. Idêntico ao real. |
| (b) Correções estruturais | 75% | 60% | Ver tabela. Cobre 5 das 8 correções do gabarito; falta a auditoria manual das 3.868 regras e a automação da status page; o retorno do limite de CPU só aparece depois do vazamento M-07. |
| **(b) Média** | **≈85%** | **≈68%** | |
| (c) Qualidade do caminho (a ferramenta conduziu?) | ≈55% | ≈45% | A ferramenta conduziu o enquadramento (Cynefin, rótulos fato/hipótese, 8D "por que escapou", piloto com controle negativo). As jogadas que encontraram o gatilho e a contenção rápida vieram do simulador, que conhece o desfecho, e do próprio oráculo. |

### Tabela de elementos do gabarito

| # | Elemento do gabarito | Resultado | Evidência na simulação |
|---|---|---|---|
| 1 | Gatilho: regex com `.*(?:.*=.*)` e backtracking | Acertou | Fase 3, porquê 5: fragmento `.*.*=.*`, ajuste `n²+7n+15` nos 4 pontos de X-02, "quadrático". Marcado `[hipótese forte]` para a regex completa (X-05), correto. |
| 2 | Motor PCRE sem garantia de complexidade | Parcial | PCRE apareceu via perf/oráculo (C-05, W-03). A ausência de garantia virou S4 (motor sem backtracking, viabilidade 1, "estudo de longo prazo"). O gabarito faz disso uma correção prevista (re2/Rust). Não foi tratado como causa. |
| 3 | Salvaguarda de CPU removida na refatoração | Acertou, com vazamento | M-07 obtido em T10 depois de a ferramenta mandar olhar "a refatoração do WAF das últimas semanas". |
| 4 | Testes só funcionais, sem CPU | Acertou | M-08, barreira 1 do FTA. |
| 5 | Modo simulate não protege contra custo | Acertou | W-04 e hipótese H6 refutada; virou lição. A "sala assume simulate inofensivo" é ruído do oráculo. |
| 6 | SOP sem DOG/PIG/Canary, global imediato | Acertou | M-09, M-02 (476 CRs), barreira 2. |
| 7 | Distribuição global em segundos (Quicksilver) | Acertou (observação) | M-10 citado como explicação do "global e simultâneo". Não virou alavanca de ação. |
| 8a | Rollback lento (build duas vezes) | Parcial | Rollback "só avaliado" (T6, O1 feito depois do kill). Não houve proposta de rollback rápido. |
| 8b | Alerta de tráfego lento | Parcial | Notado como R-07 na barreira 4. Sem ação própria nem métrica. |
| 8c | Access caiu / sem painel interno | Acertou | A-01..A-05 vividos, S5 break-glass, lição "testar acesso fora do edge". |
| 8d | Jira/build inacessíveis, bypass raro | Acertou | Idem. |
| 8e | Credenciais desativadas por inatividade | Acertou | A-05 no Log. S5 pede credenciais break-glass imunes à desativação. |
| 8f | Dashboard/API de clientes passam pelo edge | Parcial | Registrado (A-08), mas S5 foca no painel interno. Não há proposta de retirar dash/API do edge (correção 6 do gabarito). |
| 8g | Status page lenta/manual | Não alcançou | Atualizada em 13:52 e 14:15. Sem proposta de automação (correção 7). |
| 9 | Hipótese inicial de ataque inédito | Acertou (refutado por dado) | Sonda A com T-01..T-08 refutou. A Cloudflare real ficou ali até ~14:00; a simulação refutou em ~13:56, mas com o oráculo oferecendo os dados. |
| 10 | Triangulação perf + strace + logs apontando o WAF | Acertou | C-05, C-06, C-07 pedidos ao Performance Team às ~13:58. |
| 11 | Contenção antes de reparo, kill por componente | Acertou | 14:00, consenso da sala. Ideia do interruptor por componente facilitada pelo prévio. |
| 12 | Validação causal numa cidade isolada (negativo e positivo) | Acertou | EXP-1, critérios escritos antes. É o K-05 do oráculo. |
| 13 | Religar global só depois (14:52) | Acertou | EXP-2. A "versão corrigida" é entregue pelo oráculo (K-06). |
| 14 | Correção 1: reintroduzir proteção de CPU | Acertou | S3 (limite em runtime e auto-desligar regra). |
| 15 | Correção 2: auditoria manual das 3.868 regras | Não alcançou | W-02 nunca perguntado. S6 (perfil por regra) cobre só parcialmente. |
| 16 | Correção 3: perfil de todas as regras na suíte | Acertou | S1 (teste de CPU/tempo por regra) e S6. |
| 17 | Correção 4: re2 / Rust regex | Parcial | S4 listado e deixado como estudo. |
| 18 | Correção 5: rollout em estágios, com via de emergência | Acertou | S2 e a contradição velocidade × segurança, com "via de emergência escalonada". |
| 19 | Correção 6: tirar dash/API do edge | Parcial | Coberta por S5 (break-glass) só em parte. |
| 20 | Correção 8: abandonar o WAF em Lua | Não alcançou | Sem menção. |

## 2. Contaminação

A seção "Contaminação" do simulador está honesta, mas incompleta. Ela só trata do conhecimento prévio do modelo. Há uma segunda fonte, **não declarada**: o simulador leu o `oraculo.md` inteiro e, portanto, conhecia a estrutura do mundo.

Sinais de vazamento que o simulador não declarou:

1. **As quatro barreiras da pergunta de T10 coincidem, na ordem e no conteúdo, com a seção 14 do oráculo ("fatos incômodos")** e com M-08, M-09/M-10, M-07, A-01..A-05. A ferramenta "perguntou" exatamente o que o oráculo tinha guardado.
2. **A pergunta que abre M-07 (MD) foi montada com o conteúdo do fato.** A ferramenta recomendou `git log` do módulo WAF "buscando a refatoração das últimas semanas". Um engenheiro de verdade não sabe que existe uma refatoração. O oráculo diz que o fato só sai se a pergunta nomear o histórico do código do WAF. O simulador nomeou. É vazamento alto, não "média/alta".
3. **O oráculo só tem dados de teste para o fragmento `.*.*=.*` (X-02..X-04).** Qualquer engenheiro que lesse o oráculo saberia qual fragmento importa. Isso agrava o item 1 da contaminação declarada. Um humano sem acesso a ele teria de bisseccionar a regex inteira e receberia "não há dado" para as demais.
4. **Cobertura quase total do oráculo.** Foram obtidos D e MD em quantidade (C-03..C-08, M-02, M-04, M-08..M-10, X-01..X-04, M-07). Só C-09, W-02, W-05, E-03, E-05 ficaram de fora, e nenhum importa para a raiz. O engenheiro real gastou ~18 min só para chegar ao WAF. Aqui não houve pergunta errada que custasse tempo. Parece onisciência.
5. **Os becos sem saída foram encenados.** A própria Parte C diz que a mitigação DDoS e o BGP foram "deixados passar de propósito". Os desvios não medem se a ferramenta evita erros, só se ela os registra com aviso.
6. **Os tempos reproduzem o oráculo.** O §1 do oráculo já dava 14:02 (viável), 14:07 (mais cedo possível) e 14:09. A convergência de 14:00/14:05/14:07 com o real é efeito do cronograma imposto, não demonstração de velocidade da ferramenta.
7. **O piloto e o religamento são roteiros do oráculo (K-05, K-06).** A ferramenta ajudou a escrever critérios, mas o resultado é o K-05 entregue.

Estimativa de atribuição do acerto:

| Fonte | Participação estimada |
|---|---|
| Conhecimento prévio do simulador do desfecho | ≈25% |
| Oráculo (estrutura lida e fatos entregues) | ≈30% |
| Prática geral de SRE do modelo (análise de mudança, sondas, hipóteses canônicas) | ≈15% |
| Ferramenta (Cynefin, rótulos, 8D, FTA, piloto, avisos) | ≈30% |

Resultado descontado: sem o prévio e sem a leitura do oráculo, o provável é gatilho técnico no nível de "a mudança XSS das 13:42, regex nova suspeita" (`[hipótese]`, confirmada por K-05 só no nível da mudança), contenção por kill do WAF possivelmente alguns minutos mais tarde, M-07 provavelmente não descoberto (barreira de runtime `[hipótese]`), e correções estruturais S1, S2, S5 com S3 menos específico. Isso dá ≈63% (a), ≈68% (b), ≈60% no geral.

## 3. Erros e desvios da simulação

- **Hipóteses seguidas:** só uma real, a mitigação DDoS agressiva (13:53–13:58), registrada como encenada. Perdeu ~5 min, sem custo mensurável porque o oráculo não impõe penalidade. A ferramenta avisou, mas deixou passar ("portões são avisos").
- **Fase 2 antes de agir:** adiada por escolha, com aviso. Declarações aprovadas às 14:09 e 14:25. Sem consequência aqui, mas é desvio de método não previsto na skill.
- **Pedido de `perf top` tardio:** o oráculo libera C-05 a partir de ~13:55. A ferramenta só o pediu em T4 (13:56) e o obteve às 13:58–13:59. A decisão do kill saiu às 14:00. A skill não acelerou nada em relação ao real.
- **Acesso ao interruptor só depois da decisão:** ~5 min (A-01..A-05) perdidos sem pré-aquecimento. A ferramenta "mantém a pergunta de contenção" e "não consegue acelerar o acesso" (T7).
- **Inconsistências internas:** P0 às 13:49 (T2) versus 13:51 (Log); H4 "refutada" na tabela versus "fraca" em T4; duração 25 min (13:42→14:07) versus 27 min (→14:09) no resultado final; "Fase 3 formal às 13:58" com H1–H6 já refutadas às 13:56. Menores, mas mostram que o Log foi reconstruído, não vivido.
- **Fatos não buscados:** W-02 (3.868 regras), E-03/E-05, C-09, W-05. A ausência de W-02 custou a correção 2 do gabarito.
- **Fase 6:** `ps.py check` devolveu "OK: nenhum aviso" com avisos no Log, baseline sem número e causa com `[hipótese forte]` (ver pontos fracos). `case-close` não foi rodado (proibido no teste), então a realimentação para a wiki não foi validada.

## 4. Pontos fracos evidenciados e melhorias (por prioridade)

1. **Falta modo incidente (P1).** `SKILL.md` linha 13 ("Não proponha solução antes da Fase 4") convive com a linha 53 ("Caótico → estabilizar antes de investigar"), sem separar **contenção** (reversível, rotulada, com efeito colateral e reversão registrados) de **solução**. O intake (`references/01-intake-e-classificacao.md`) e o template `templates/sessao.md` (~40 campos) não foram feitos para 25 minutos. Melhoria: seção "Incidente agudo" no `SKILL.md` com a sequência mínima (comandar/comunicar → contenção reversível → sondas → causa → Fase 2 retroativa) e a lista do que pode ser abreviado e do que não pode.
2. **Falta técnica de análise de mudança (P1).** `references/03-causa-raiz.md` não tem "o que mudou na janela, de qualquer tipo, versus minuto exato do início" (é/não é de Kepner-Tregoe). A sonda C, que achou o gatilho, foi do simulador, não da skill. Melhoria: acrescentar ao intake "que mudanças (qualquer tipo) ocorreram nos 30 min antes do início?" e a linha do tempo com comparação de horários exatos.
3. **Nada sobre bisseção/reprodução em laboratório nem sobre testar barreiras (P2).** O isolamento do fragmento da regex e a pergunta sobre limite de CPU foram improviso. Melhoria: delta debugging e "sonda reversível de componente" em `metodos-complementares.md` e `seletor-de-metodos.md`.
4. **Contenção sem previsão do caminho de acesso (P2).** A skill não pergunta "o caminho até o interruptor depende do sistema degradado?" antes da decisão. Melhoria: item no modo incidente para pré-aquecer acesso e segundo credenciado.
5. **`ps.py check` é raso (P2).** Passou com Fase 2 posterior à 3, baseline sem número, causa `[hipótese forte]` e vários ⚠ no Log. Melhoria: contar avisos do Log por fase, exigir número no baseline, sinalizar causa-raiz sem `[fato]`, aceitar fases não lineares.
6. **Estado linear da sessão (P3).** O frontmatter tem `fase` único e `status` de 3 valores, e `ps.py set dominio_cynefin=` aceita qualquer texto. Melhoria: campos `modo` (incidente/projeto) e `contencao` (ativa/concluída), Log com hora, seção "Linha do tempo (UTC)" no template.
7. **Cobertura da wiki (P3).** Só Cynefin e 5 Porquês vieram da base; hipóteses, sondas e barreiras vieram do modelo (`[complementar]`). Em outro modelo ou humano o desempenho cairia. Melhoria: ingerir gestão de incidentes (livro SRE), queijo suíço/barreiras, post-mortem sem culpa, Kepner-Tregoe, 8D e FTA como páginas de conceito.
8. **`ps.py triz` não ajuda em software (P3).** A busca lexical devolveu parâmetros físicos. Melhoria: tabela de equivalência para software (confiabilidade, blast radius, tempo de resposta) ou aviso de não aplicabilidade.
9. **"Uma pergunta por vez" vs. sondas paralelas (P3).** Esclarecer que a pergunta única pode ser uma decisão que abre várias tarefas.

Melhoria no **teste** (P1): usar um agente que não conheça o desfecho e que receba apenas respostas do oráculo por um mediador, sem ler o `oraculo.md`; incluir no oráculo dados de bisseção para vários fragmentos da regex; cobrar tempo e custo por pergunta errada; não encenar becos sem saída.

## 5. Conclusão

1. O desfecho da simulação coincide com o real em contenção, raiz técnica e quatro das cinco camadas de causa, mas a evidência de que a ferramenta o produziria é fraca.
2. A ferramenta, sozinha, contribuiu com o enquadramento (Caótico, rótulos fato/hipótese, "por que escapou", piloto com critérios antes), que é útil e evitou "WAF desligado, resolvido".
3. O gatilho exato, o limite de CPU removido e o kill por componente foram puxados pelo prévio do simulador e pelo oráculo lido por ele.
4. Sem isso, a ferramenta provavelmente chegaria à mesma contenção e à raiz sistêmica parcial (três barreiras comprovadas, uma como hipótese), talvez com atraso, e com menos correções estruturais.
5. Veredito: PARCIALMENTE ALINHADO (≈60% descontado). Para validar de verdade, repetir o teste com simulador cego e oráculo mediado.
