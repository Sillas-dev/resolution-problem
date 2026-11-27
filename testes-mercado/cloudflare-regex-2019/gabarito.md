# Gabarito — Cloudflare, outage por regex (2 de julho de 2019)

> Uso: APENAS para o avaliador. Não mostrar ao engenheiro/facilitador que vive o incidente.
> Legenda de confiança: **[D]** documentado literalmente no post-mortem oficial ou em fonte primária; **[C]** comentário de terceiro/autor (análise, não fato do incidente); **[?]** não documentado (lacuna).

## 1. Resumo do fato

Um engenheiro da equipe de firewall publicou uma mudança "menor" nas regras de detecção de XSS do WAF (Managed Rules). Ela continha uma regex com backtracking excessivo. O deploy foi automático e global em segundos. Todos os cores de CPU que atendem HTTP/HTTPS na rede inteira foram a ~100%, e os clientes receberam 502. Duração: 27 minutos (13:42 a 14:09 UTC). O WAF só foi religado globalmente às 14:52. Não foi ataque. [D]

## 2. Causas em camadas (da mais próxima do sintoma à mais distante)

| Camada | Causa | Confiança |
|---|---|---|
| 1. Gatilho | Regex nova com `.*(?:.*=.*)` dentro de uma regex maior. O post simplifica para `.*.*=.*`. Dois `.*` adjacentes seguidos de `=` geram muitíssimo backtracking quando não há casamento. | [D] |
| 2. Motor | O WAF é em Lua e usa PCRE (a lib de regex que acompanha o Lua), que faz backtracking e não oferece garantia de complexidade nem proteção contra expressão descontrolada. | [D] |
| 3. Salvaguarda ausente | Uma proteção contra uso excessivo de CPU por regex foi removida por engano numa refatoração do WAF semanas antes (a refatoração visava reduzir o uso de CPU do WAF). | [D] |
| 4. Teste | A suíte de testes (TeamCity) verificava correção funcional (requisições que devem/não devem ser bloqueadas) mas não consumo de CPU nem regressão de tempo de execução. Passou verde. | [D] |
| 5. Modo "simulate" | A mudança iria em modo simulate (tráfego passa pela regra, nada é bloqueado). Mesmo assim a regra é executada, então o custo de CPU existe. Simulate não protege contra custo. | [D] |
| 6. Processo de deploy | O SOP permitia que mudanças de regra WAF (não emergenciais) fossem globais de imediato, sem DOG, PIG, Canary. Software normal passa por DOG (PoP só de funcionários), PIG (pequena fração de tráfego de clientes gratuitos) e 3 Canary PoPs. O WAF pula isso para reagir rápido a ameaças. Cerca de 476 mudanças de Managed Rules em 60 dias (uma a cada ~3 h). | [D] |
| 7. Distribuição | Quicksilver (KV distribuído) propaga a mudança globalmente em segundos (p99 de 2,29 s; ~350 mudanças/s em média). | [D] |
| 8. Amplificadores de duração | (a) Rollback exigiria rodar o build completo do WAF duas vezes, lento demais. (b) Alerta de queda global de tráfego disparou devagar. (c) Cloudflare Access caiu, então não havia autenticação no painel de controle interno. (d) Jira e sistema de build inacessíveis, exigindo mecanismo de bypass raramente usado. (e) Credenciais não usadas haviam sido desativadas por recurso de segurança, e alguns SREs perderam acesso. (f) Dashboard e API dos clientes passam pelo próprio edge, ficando fora do ar. (g) Status page atualizada devagar. | [D] |

Nota técnica [C]: comentaristas do HN (jsnell, isaacg) corrigem que o crescimento é quadrático, não exponencial. Quadrático já é fatal em dados reais. Reprodução do apêndice do post, padrão `.*.*=.*`: `x=x` 23 passos; `x=` + 20 x: 555; 20 x sem `=`: 4.067; com `;` no fim: 5.353 para `x=` + 20 x. Quantificadores lazy não resolvem de forma geral.

Regex completa (post oficial): `(?:(?:\"|'|\]|\}|\\|\d|(?:nan|infinity|true|false|null|undefined|symbol|math)|\`|\-|\+)+[)]*;?((?:\s|-|~|!|{}|\|\||\+)*.*(?:.*=.*)))`

## 3. Cronologia real (UTC)

| Hora | Evento | Conf. |
|---|---|---|
| 13:31 | Engenheiro faz merge do PR (aprovado) com a mudança de regra XSS. | [D] |
| 13:37 | TeamCity builda as regras e roda os testes; verde. | [D] |
| 13:42 | TeamCity inicia o deploy automático. Gera Change Request no Jira e aviso no chat interno. Início da queda de tráfego e do pico de CPU. | [D] |
| ~13:45 ("três minutos depois") | Primeiro PagerDuty: teste sintético do WAF, executado de fora da Cloudflare (existem centenas desses testes). Em seguida: muitos outros testes end-to-end falhando, alerta de queda global de tráfego, 502 generalizado, relatos de PoPs em várias cidades com CPU exaurida. | [D] |
| Entre o 1º alerta e 14:00 (hora exata [?]) | Líder de Solutions Engineering informa perda de ~80% do tráfego. Especulação inicial de "ataque de um tipo nunca visto". SRE declara P0 e escala a liderança de engenharia e a systems engineering. Equipe de Londres interrompe uma tech talk e se reúne numa sala (outros por conferência). | [D] |
| 13:52 | Primeira atualização na status page ("HTTP 502 errors", Investigating). | [D] status |
| ~13:5x a 14:00 (hora exata [?]) | Performance Team puxa dados de CPU ao vivo de uma máquina mostrando o WAF como responsável. Outro engenheiro usa strace e confirma. Logs de erro mostram o WAF com problema. | [D] |
| 14:00 | WAF identificado como o componente; ataque descartado. | [D] |
| 14:02 | Decisão de usar o "global terminate", mecanismo embutido para desligar um componente em toda a rede. | [D] |
| 14:02 a 14:07 | Obstáculos: Access fora do ar (sem login no painel interno), credenciais desativadas por inatividade, Jira/build inacessíveis; usaram o bypass raramente usado. | [D] |
| 14:07 | Engenheiro executa o global WAF terminate. | [D] |
| 14:09 | Tráfego e CPU de volta ao normal no mundo todo. Demais proteções seguem funcionando. | [D] |
| 14:15 | Status page: correção aplicada, monitorando. | [D] status |
| Após 14:09 | Testes negativos (confirmar que a mudança específica causa o problema) e positivos (confirmar que o rollback funciona) em uma única cidade, depois de retirar dela o tráfego de clientes pagantes. | [D] |
| 14:52 | Equipe 100% segura da causa, com correção; WAF reativado globalmente. | [D] |
| 14:57 | Status page: resolvido. | [D] status |

Discrepância de horário: o brief do teste fala em "alerta de 13:42". Nas fontes, 13:42 é deploy/início do impacto e o primeiro PagerDuty é ~13:45. Blog de terceiro (Vivian Voss) traz horários inconsistentes; ignorado.

## 4. Como a investigação foi conduzida (metodologia real)

1. **Detecção por sinais sintéticos e agregados**: teste sintético do WAF, testes end-to-end, alerta de queda global de tráfego, 502, CPU em PoPs. O padrão (global, simultâneo, todas as cidades) indicava incidente de severidade máxima já nos primeiros minutos. [D]
2. **Primeira hipótese: ataque inédito**, comentada pelo CTO como especulação inicial. Foi o enquadramento dominante até ~14:00. [D] Um comentarista do HN (neom) perguntou por que não olharam deploys antes; a resposta (jgrahamc) apenas repetiu a especulação. O aviso do Change Request no chat às 13:42 existia, mas o post não diz se ou quando foi usado na investigação. [?]
3. **Escalonamento estruturado**: SRE declara P0, mobiliza liderança e times com expertise (Performance, WAF, Systems). [D]
4. **Triangulação de evidências independentes** (apontada por Hochstein como ponto forte [C]): (i) CPU ao vivo de máquina real (Performance Team), (ii) strace de outro engenheiro, (iii) logs de erro. As três apontaram para o WAF. [D] Detalhes de saída (perf top, símbolos) NÃO são públicos [?].
5. **Descarte do ataque** às 14:00, junto com a identificação do WAF. Como exatamente se descartou não está documentado. [?]
6. **Contenção antes de reparo**: em vez de rollback (build duas vezes, lento), usar o kill switch global por componente. Decidido às 14:02 em reunião. Quem autorizou: Hochstein sugere deferência ao CTO [C, frágil]. [?]
7. **Execução atrasada por dependências circulares** (Access, Jira, build dependentes do próprio edge) e por credenciais expiradas; uso do bypass. 5 minutos entre decisão e execução. [D]
8. **Verificação de recuperação** por tráfego e CPU (14:09). [D]
9. **Validação causal controlada**: testes negativo e positivo numa cidade isolada, sem clientes pagantes, antes de religar globalmente (14:52). [D]

Padrão metodológico resumido: alerta, hipótese de ataque, coleta de dados diretos do host, convergência no WAF, contenção reversível de menor escopo (desligar o componente), mitigação, prova causal em ambiente reduzido, só então restauração.

## 5. Correções adotadas / prometidas [D]

1. Reintroduzir a proteção contra CPU excessiva de regex (feito).
2. Inspeção manual das 3.868 regras do WAF Managed Rules quanto a backtracking (concluída).
3. Perfil de desempenho de todas as regras na suíte de testes (previsto 19/jul/2019).
4. Migrar para re2 ou Rust regex (garantia de tempo de execução; previsto 31/jul/2019).
5. Mudar o SOP: rollout em estágios para regras, mantendo deploy global de emergência para ataques ativos.
6. Meio de emergência para retirar Dashboard e API do edge da Cloudflare.
7. Automatizar atualizações da status page.
8. Longo prazo: abandonar o WAF em Lua e portá-lo para o novo motor de firewall.

## 6. Lacunas conhecidas (não documentadas publicamente)

- Saída real de perf/strace/logs; horários exatos do ~80% de perda, da declaração de P0 e das evidências (entre 13:45 e 14:00).
- Como o ataque foi descartado; quem autorizou o kill; por que um regex patológico nunca causou falha antes; motivação exata da refatoração que removeu a proteção; por que o WAF só suportava deploy global.
- O oráculo preenche algumas dessas lacunas com fatos **reconstruídos** (marcados [R]) ou **inventados como ruído** (marcados [I]). Servem para a simulação, mas não são história real.

## 7. Fontes

- Post-mortem oficial (12/jul/2019): https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/
- Status page do incidente "HTTP 502 errors": https://www.cloudflarestatus.com/incidents/tx4pgxs6zxdr
- Discussão no Hacker News (698 pontos, 149 comentários; jgrahamc, eastdakota, jsnell etc.): https://news.ycombinator.com/item?id=20421538
- Análise de Lorin Hochstein (contribuintes, mitigadores, riscos): https://surfingcomplexity.blog/2019/08/02/contributors-mitigators-risks-cloudflare-2019-07-02-outage/
- Evento de ruído anterior, route leak Verizon/DQE/Noction de 24/jun/2019: https://blog.cloudflare.com/how-verizon-and-a-bgp-optimizer-knocked-large-parts-of-the-internet-offline-today/
- Resumo secundário: https://hub.packtpub.com/cloudflare-rca-major-outage-was-a-lot-more-than-a-regular-expression-went-bad/amp/
