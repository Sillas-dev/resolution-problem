# Simulação cega (fase 2) — Cloudflare, 2 de julho de 2019

Execução da skill `/resolver-problema` contra o oráculo `oraculo.md`, com o simulador encarnando (1) a ferramenta e (2) o SRE on-call que não conhece o desfecho. Gerada em 2026-11-02. `gabarito.md` e demais casos **não** foram lidos. Sem pesquisa na internet. `ps.py case-close` **não** foi executado; wiki e `casos/` intactos.

Conteúdo: **Parte A** sessão completa (template `sessao.md`) · **Parte B** transcrição ferramenta ↔ engenheiro e cobertura do oráculo · **Parte C** contaminação · **Parte D** observações sobre a ferramenta.

Frontmatter da sessão (`sessoes/` → movida para esta pasta; `ps.py check` ao final: "OK: nenhum aviso"):

```yaml
id: 2026-11-02-002
titulo: "Cloudflare 100% CPU borda 502 global (simulacao)"
criado: 2026-11-02
fase: 6
status: aberta
dominio_cynefin: caotico (contencao) -> complicado (diagnostico e prevencao)
tags: [incidente, sre, waf, cpu, simulacao-cega]
```

---

# PARTE A — Sessão (template sessao.md)

# Cloudflare 100% CPU borda 502 global (simulação)

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> Horários em UTC (t0 do mundo simulado = 13:42). Referências `(oráculo X-nn)` servem só ao avaliador.

## Resumo bruto do problema
Nas palavras do engenheiro on-call (13:47): "Caiu o page às 13:45: teste sintético do WAF falhando. Logo depois vieram vários outros testes end-to-end falhando, alerta de queda global de tráfego, onda de 502 e relatos de PoPs de várias cidades com CPU esgotada. Preciso saber o que está acontecendo, rápido."

## Contexto
- Quem é afetado: clientes da rede (sites atrás da borda, dashboard e API dos clientes), usuários finais. Solutions Eng relata "perdemos ~80% do tráfego" (~13:53). `[fato]`
- Onde acontece: global; todos os PoPs ao mesmo tempo, inclusive os de pouco tráfego (C-02). `[fato]`
- Quando começou / padrão no tempo: **13:42** nos gráficos de CPU e tráfego servido, 3 min **antes** do primeiro page (13:45). Contínuo desde então, sem oscilação. `[fato]`
- Impacto: 502 com marca da Cloudflare em sites de clientes; sites fora da Cloudflare normais; dash/API também fora (E-01, E-02); ~80% do tráfego servido perdido. `[fato]`
- Urgência / prazo: máxima, dano em curso. Sem prazo formal; cada minuto = milhões de sites fora. Rede de contingência não existe: clientes não conseguem sair da Cloudflare pelo dashboard (A-08). `[fato]`
- O que já foi tentado (cronológico, preenchido ao longo da sessão): ver Log. Resumo: P0 + status page; sondas paralelas (ataque, rede, mudanças, host); mitigação anti-DDoS agressiva (sem efeito, revertida); reinício de processos em 1 máquina (efeito transitório); desligar o WAF globalmente (restaurou).
- Evidências e dados disponíveis: dashboards de CPU/tráfego/erros (F); SSH nas máquinas (lento); Performance Team; chat de mudanças; Jira/TeamCity só via bypass; PagerDuty.
- Quem decide / esfera de influência: SRE on-call declara P0 e escala; quem autoriza kill global = "não sei", na prática consenso na sala. `[fato]` (P-06)
- Soluções flutuantes (ideias prontas, tratadas só na Fase 4): (1) ligar mitigação DDoS agressiva / "I'm Under Attack"; (2) reiniciar processos do proxy; (3) "rollback do PR" (surgiu 13:59); (4) trocar `.*` por lazy `.*?` (surgiu 14:20); (5) religar tudo já (pressão da sala, 14:12).
- Casos parecidos já resolvidos (`ps.py casos "cpu"`, `"incidente producao"`): nenhum (base vazia).

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral): **Caótico** no momento 13:49 (gatilho 1: colapso agora, sem tempo de analisar, dano crescendo). Reclassificado para **Complicado** às 14:08, após estabilização: causa → efeito existe e é analisável por especialistas com dados.
- Partes do problema em domínios diferentes: (a) *conter o dano* = Caótico (agir → estabilizar → sentir); (b) *achar o gatilho técnico* = Complicado (dados, perf, diff, especialistas); (c) *por que uma mudança chegou a toda a rede* = Complicado/sistêmico (processo); (d) *coordenação humana/acesso a ferramentas* = Complexo (não se sabe de antemão quem consegue entrar no painel). `[hipótese]` sobre (d), confirmada na prática (A-01..A-05).
- Zona Stacey: não usada (urgência; Cynefin bastou).
- Modo de ação decorrente: estabilizar antes de definir (Fase 2 adiada e feita depois, sob aviso); sondas safe-to-fail baratas em paralelo para *sentir*; análise profunda só depois de estável. Documento de desvio: Fases 2 e 4 foram executadas em versão comprimida durante o incidente (ver Log).
- Métodos propostos para o percurso (e o que o usuário aceitou): **aceitos** — contenção Caótico + sondas paralelas (Cynefin, [[Cynefin Framework]]); **8D como roteiro** do incidente, D3 contenção → D4 causa (inclusive "por que escapou") → D5/D6 correção → D7 prevenção `[complementar — fora da base]`; **5 Porquês com evidência** ([[Lean Startup]]) para a cadeia; **FTA simples** para "por que escapou" (barreiras E/OU) `[complementar — fora da base]`; Fase 4 comprimida com matriz ([[Problem and Solution Trees]]); Fase 5 = safe-to-fail / piloto reversível numa só cidade ([[Cynefin Framework]]). Engenheiro: "ok, mas sem burocracia; resumo curto".

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| 502 em sites de clientes; dash/API fora | sintoma | E-01, E-02 `[fato]` |
| Alerta "queda global de tráfego" / "80% do tráfego perdido" | sintoma | T-02, P-07 `[fato]` |
| CPU ~100% em todos os PoPs desde 13:42 | sintoma/medida do problema | C-01, C-02 `[fato]` |
| É um ataque de um tipo nunca visto | causa (palpite da sala) | refutada em ingress, pacotes, top talkers, mitigação DDoS (T-01, T-03..T-06) `[fato]` |
| Houve problema de BGP como em 24/jun | causa (palpite) | BGP estável, sem mudança de rede (N-02, M-06) `[fato]` |
| "Religar já" / "rollback do PR" / "lazy .*?" | solução disfarçada | — (Fase 4) |
| Os processos do proxy HTTP gastam CPU de usuário na fase do WAF dentro de uma biblioteca de regex | problema técnico (lacuna: CPU consumida × capacidade) | C-03..C-07 `[fato]` |

### Declaração de necessidade
Duas declarações, uma por horizonte (aprovadas pelo engenheiro às 14:09 e 14:20):
1. **Imediata:** "Buscamos restabelecer o atendimento HTTP/HTTPS normal em todos os PoPs mantendo (ou voltando a ter) a proteção WAF ativa, medido por CPU dos hosts de borda no patamar normal do horário, 502 no nível normal e eventos WAF > 0, hoje em CPU ≈100%, ~80% de tráfego servido perdido e WAF desligado a partir de 14:05."
2. **Estrutural:** "Buscamos que nenhuma mudança de regra WAF consiga degradar a borda globalmente sem ser detectada e contida antes de atingir toda a rede, medido por (a) fração da rede exposta a uma mudança antes de passar por gate de CPU e (b) tempo do início da degradação até a contenção, hoje (a) 100% em segundos e (b) 25 min (13:42 → 14:07)."

### Must-have / Nice-to-have
- Must: não derrubar o serviço de novo ao religar; reversível em minutos; proteção WAF de volta o quanto antes (K-04: clientes sem XSS/injeção enquanto desligado); caminho de contenção que não dependa do próprio edge.
- Nice: reescrever a regra com cobertura equivalente de XSS; perfil de CPU por regra; telemetria da contenção.

### Métrica e baseline
- CPU média dos hosts HTTP/HTTPS de borda: baseline = "patamar normal do horário" (C-01); **valor numérico: sem dado** (limite do mundo).
- Tráfego servido: normal = antes das 13:42; queda relatada ~80% (T-02, P-07).
- 502: nível normal antes de 13:43 (E-04); **valor numérico sem dado**.
- Tempo até contenção: 25 min do início, 22 min do 1º page. `[fato]`
- ⚠ Aviso Fase 2 (registrado): baseline numérico ausente; usar *"mesma hora dos dias anteriores"* como comparação relativa (T-03 já fornece esse padrão).

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
- **Cynefin Caótico → sondas** (agir/estabilizar/sentir) enquanto o diagnóstico corria; [[Cynefin Framework]].
- **5 Porquês com evidência** (cada elo `[fato]`/`[hipótese]`) — [[Lean Startup]].
- **8D (D3/D4 com "por que escapou")** — `[complementar — fora da base]`.
- **FTA simples** para as barreiras que falharam (E/OU) — `[complementar — fora da base]`.
- Troca do usuário: nenhuma; pediu para pular Ishikawa/Pareto por falta de tempo.

### Iceberg (eventos → padrões → estrutura)
- **Evento:** 13:42, CPU global ~100%, 502, dash fora.
- **Padrão:** mudanças de regra WAF são rotina (476 CRs em 60 dias, 1 a cada ~3 h, M-02) e **nunca** causaram isso antes (R-09, dito na sala). Só esta mudança + esta data. `[fato]`
- **Estrutura:** (i) mudança de regra WAF publica globalmente em segundos via Quicksilver, sem DOG/PIG/Canary (M-09, M-10); (ii) suíte de testes não mede CPU (M-08); (iii) refatoração semanas antes removeu o mecanismo que limitava CPU por regex (M-07); (iv) contenção depende de ferramentas atrás do mesmo edge (A-01..A-05); (v) modo "simulate" ainda avalia a regra (W-04) — modelo mental "simulate = inofensivo" era falso. `[fato]` em (i)(ii)(iii)(iv)(v).

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)
1. Por que o serviço caiu? Os workers do proxy HTTP/HTTPS estavam com CPU ≈100% em todo o mundo, sem conseguir atender; saturados penduram, com CPU livre devolvem 502. `[fato]` C-01, C-02, E-03, E-04.
2. Por que a CPU saturou? Tempo de CPU em **modo usuário**, nos workers do nginx; sys/iowait/swap/memória/disco normais; sem OOM, core ou reinício (C-03, C-04, C-10). `[fato]`
3. Em que código? `perf top`: amostras na biblioteca de regex PCRE (`match`/`pcre_exec`) e no interpretador Lua; `strace` quase sem syscalls; mais requisições presas na fase de firewall (WAF) que em outra (C-05, C-06, C-07). `[fato]`
4. Por que o WAF começou a queimar CPU às 13:42? A mudança de regras XSS publicada às 13:42 (merge 13:31, build 13:37, deploy automático 13:42; M-01, M-03, M-10) incluiu uma regex nova (X-01). Desligar o componente WAF normalizou tudo em ~2 min (K-01) e religar a mudança numa cidade reproduziu o pico (K-05). `[fato]` para "a mudança (PR) é o gatilho"; `[hipótese forte]` para "a regex nova é a parte que consome" (a PR é um conjunto de regras; teste do PR inteiro, não da regex isolada; X-05 não há dado para a regex completa).
5. Por que essa regex consome tanto? Contém o trecho `.*(?:.*=.*)`, i.e. `.*.*=.*`. No testador PCRE, passos para `x=x…`: 23, 33, 45 (n=1,2,3) e 555 (n=20); ajuste exato `n² + 7n + 15` nos 4 pontos → **crescimento quadrático** no tamanho da entrada; sem `=`, 20 "x" custam 4.067 passos (≈7× mais) e com `;` final 90 / 5.353 passos (X-02, X-03). `[fato]` para o fragmento; extrapolar para entradas reais de produção (milhares de bytes) é `[hipótese]` (X-05: não há dado).
6. Por que uma regex lenta pôde derrubar toda a frota? (FTA, E/OU de barreiras que **todas** falharam) `[complementar — fora da base]`:
   - **E** barreira de teste: testes unitários e de requisições HTTP existem, **sem teste de CPU/tempo por regra** (M-08). `[fato]`
   - **E** barreira de rollout: SOP de regra WAF permite publicação global imediata; não passou por DOG/PIG/Canary (M-09), chave mudou em todos os PoPs em segundos (M-10). `[fato]`
   - **E** barreira de runtime: o mecanismo que limitava o CPU por regex foi **removido numa refatoração** (cujo objetivo era reduzir CPU do WAF) semanas antes (M-07). `[fato]` (detalhe técnico exato: sem dado)
   - **E** barreira de detecção/contenção: sem perfil de CPU por regra em produção (X-06); alerta de tráfego global atrasou (R-07); contenção exigiu bypass raro e credenciais desativadas (A-01..A-05). `[fato]`
   - Facilitador cognitivo: regra marcada "simulate" parecia inofensiva (P-03, W-04) e mudanças de WAF são rotina (R-08, M-02).

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Status |
|---|---|---|---|---|
| H1 Ataque DDoS/tráfego anormal | rampa de ingress, top talkers concentrados, mitigações acionadas | ingress normal e sem pico, mitigação sem acionamento | olhar dashboards de ingress/DDoS (5 min) | **Refutada** (T-01, T-03..T-06, T-07) |
| H2 Rede/BGP (como 24/jun) | prefixos suspeitos, flapping, perda em ping/traceroute | BGP estável, TCP abre, ping responde | painel BGP + ping/curl -v | **Refutada** (N-02, N-03, M-06) |
| H3 Mudança implantada às 13:42 (WAF/regras ou software de borda) | mudança com carimbo 13:42 + CPU no código dessa mudança + normaliza ao desativá-la | nada mudou, ou mudança não toca código quente | chat de mudanças + `perf top` + desativar o componente (reversível) | **Confirmada no nível do componente (K-01); regex como parte culpada = hipótese forte** |
| H4 Release de proxy em Canary | CPU alta só nos 3 PoPs canary | CPU igual em todos | painel de releases (M-05) | **Refutada** (M-05, R-03) |
| H5 Esgotamento de host (mem/disco/swap/processo preso) | sys/iowait alto, OOM, swap, reinícios | user-time puro, sem reinício | `top`/`vmstat`/`dmesg` em 1 host | **Refutada** (C-03, C-10); reiniciar o proxy: CPU volta a 100% em segundos (efeito do §12) |
| H6 A regra "simulate" não pode causar isso | — | W-04: simulate avalia e só registra o resultado | perguntar à equipe WAF o que "simulate" faz | **Refutada** (W-04): simulate não pula a avaliação |
| H7 (estrutural) Faltavam barreiras (teste CPU, rollout, limite em runtime) | M-08, M-09, M-10, M-07 | existirem e terem funcionado | ler pipeline/SOP/git log do módulo WAF | **Confirmada** |

### Testes de sanidade
- Explica todos os sintomas?: sim — CPU de usuário em PCRE/Lua na fase WAF (C-05, C-07), global e simultâneo porque a chave de configuração mudou em todos os PoPs em segundos (M-10), dash/API caem porque passam pelo próprio edge (A-08), 502/timeouts por saturação (E-03). Não explica sozinho "por que ~80% e não 100% de perda" (máquinas com algum CPU livre respondem 502 e outras penduram, E-03 — compatível, não verificado).
- Remover a causa remove o problema?: `[fato]` no nível do componente (K-01, +2 min) e da mudança numa cidade (K-05, positivo e negativo). Para a regex isolada: **não testado** (só por inferência).
- É acionável?: sim (desligar, reverter, reescrever, melhorar pipeline); o engenheiro tem esfera para declarar P0 e propor; a decisão do kill é consenso da sala.
- Evita culpar pessoa?: sim. 476 mudanças em 60 dias comprovam que o processo permite isso; o autor não é nomeado e a análise termina em barreiras ausentes.

### Causa-raiz adotada
**Gatilho técnico:** a regra de XSS publicada às 13:42 contém uma regex com backtracking superlinear (`.*.*=.*`) que, avaliada (mesmo em "simulate") em cada requisição pelos workers do proxy, esgota a CPU de usuário. `[fato]` sobre o fragmento e a mudança; `[hipótese forte]` de que o fragmento domina o custo da regex completa.
**Raiz sistêmica (o que permitiu escalar para 100% da rede):** ausência simultânea de barreiras — (1) pipeline sem teste de CPU/tempo por regra, (2) publicação global imediata sem estágios, (3) remoção prévia do limite de CPU por regex em runtime, (4) contenção dependente do mesmo edge. Plus modelo mental "simulate é seguro". `[fato]`.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Comprimidos (incidente): **ERRC** (eliminar antes de somar), **TRIZ abstraído** para a contradição velocidade × segurança, **matriz** efetividade/viabilidade/aceitabilidade/custo/novo problema; `ps.py triz` não achou parâmetro aderente (sem resultado útil). Aceito pelo engenheiro.

### Contradições (melhorar A piora B)
Quero **publicar regra WAF globalmente em segundos** (contra ataques novos) mas isso **piora a segurança do rollout** (uma regra ruim atinge 100% da rede). Contradição de *objetivo*: separar **no tempo/escala** (estágios curtos automáticos: 1 cidade → poucos PoPs → global, com gates de CPU em segundos/minutos; "Ação prévia" abstraída = medir CPU antes da publicação; "Amortecedor" = limite em runtime). Não sacrificar nenhum lado: regra de emergência continua rápida, mas escalonada em minutos e com kill switch por regra.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
*Horizonte imediato (religar o WAF):*
- O1 Reverter a mudança (religar o conjunto sem a regra nova). (flutuante #3)
- O2 Reescrever a regex (tirar o `.*` redundante) e religar.
- O3 Trocar `.*` por lazy `.*?` e religar. (flutuante #4)
- O4 **Eliminar**: não restaurar essa regra; aceitar lacuna de detecção XSS temporária.
- O5 **Não fazer nada**: manter WAF desligado até a correção completa (exposição para todos os clientes, K-04).
- O6 Religar tudo de uma vez agora, sem teste. (flutuante #5)
*Horizonte estrutural:*
- S1 Teste de CPU/tempo por regra no pipeline.
- S2 Rollout escalonado das regras WAF (DOG/PIG/Canary ou equivalente).
- S3 Limite de CPU/tempo por regex no runtime + auto-desligar a regra que estoura.
- S4 Motor de regex com tempo de execução garantido (sem backtracking catastrófico) `[complementar — fora da base]`.
- S5 Caminho de contenção fora do edge: painel/kill switch com break-glass, credenciais break-glass imunes à desativação automática, exercício periódico.
- S6 Perfil de CPU por regra em produção.
- S7 Não fazer nada estrutural.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| O1 Reverter | 5 | 5 | 5 | 5 | 4 (some detecção XSS da regra nova) | 24 |
| O2 Reescrever | 3 (não dá para validar a regex completa, X-05) | 2 | 4 | 3 | 3 | 15 |
| O3 Lazy | 1 (X-04: não resolve com `;`) | 4 | 4 | 4 | 2 | 15 |
| O4 Eliminar a regra | 4 | 5 | 4 | 5 | 3 | 21 |
| O5 WAF desligado | 1 (só contém) | 5 | 1 | 5 | 1 | 13 |
| O6 Religar já | 1 (se for a versão ruim, volta a 100% em segundos) | 5 | 2 | 5 | 1 | 14 |
| S1 Teste de CPU | 4 | 4 | 5 | 4 | 5 | 22 |
| S2 Rollout escalonado | 5 | 3 | 3 | 3 | 3 (atrasa regras de emergência) | 17 |
| S3 Limite em runtime | 5 | 3 | 4 | 3 | 3 (regra pode ser desligada em falso) | 18 |
| S4 Motor sem backtracking | 5 | 1 | 3 | 1 | 3 | 13 |
| S5 Break-glass | 4 | 4 | 4 | 4 | 4 | 20 |
| S6 Perfil por regra | 3 | 3 | 5 | 3 | 5 | 19 |
| S7 Nada | 1 | 5 | 1 | 5 | 1 | 13 |

Remendo: O5 e O6 são contenção/atalho, não solução. O3 é "remendo" (corrige a aparência, não o padrão).

### Solução(ões) escolhida(s)
Pelo engenheiro/sala: **imediata** = O1 (religar o conjunto sem a regra nova, após piloto numa cidade — Fase 5); **estrutural** (backlog pós-incidente, donos a definir): S1, S3, S2, S5, depois S6; S4 como estudo de longo prazo. Aceitação (5Ws): quem resiste = equipe WAF/segurança por S2 (velocidade de resposta a ataques); mitigar com via de emergência escalonada.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Piloto reversível em **uma única cidade da qual o tráfego de clientes pagantes foi removido** (drenado), com o WAF religado em duas condições: (a) com a mudança problemática (controle negativo); (b) sem ela (solução O1). Depois escalonar para poucas cidades e então global.

### Experimentos (ficha templates/experimento.md, resumida; critérios definidos ANTES de rodar — escritos 14:26–14:30)
**EXP-1 — Controle negativo + solução numa cidade**
1. *Hipótese:* Supomos que religar a mudança das 13:31 numa cidade sem clientes pagantes fará a CPU dos hosts voltar a ~100%, e que reverter a mudança nela normalizará a CPU, porque o gatilho é essa mudança (e não o WAF em geral nem tráfego).
2. *Tipo:* safe-to-fail probe (piloto reversível com controle) — [[Cynefin Framework]].
3. *Métrica/baseline:* CPU média dos hosts HTTP da cidade; baseline = patamar normal pré-13:42 e CPU atual com WAF desligado (normal). Apoio: eventos WAF > 0, 502 na cidade.
4. *Critérios:* **Sucesso** = (a) CPU ≥ ~100% em ≤ 2 min após religar a mudança E (b) CPU volta ao patamar normal em ≤ 2 min após reverter. **Falha** = (a) CPU normal com a mudança religada → a causa estava errada → volta à Fase 3 (outro gatilho). **Inconclusivo** = CPU alta em (a) mas também alta em (b) → suspeitar do WAF em geral/do refactor/de outro gatilho; manter WAF desligado.
5. *Desenho:* 1 cidade, sem clientes pagantes; ordem a→b; sem mudar nada mais.
6. *Coleta:* quem = SRE de plantão + Performance Team (leitura no dashboard por PoP/cidade); registro = canal do incidente com timestamp, a cada ~30 s durante a janela.
7. *Riscos/limite de dano:* só 1 cidade, sem tráfego pagante; interromper revertendo imediatamente; abort se CPU ≥ ~100% por mais de 2 min.
8-11. *Execução/Resultado (oráculo K-05):* religar → pico de CPU naquela cidade apenas; reverter → CPU normalizou. **Decisão:** perseverar (causa confirmada ao nível da mudança; gatilho = a mudança, não "WAF em geral").
**EXP-2 — Religar escalonado sem a regra nova**
Hipótese: religar o WAF *sem* a regra nova em mais cidades/PoPs e depois globalmente manterá CPU/tráfego normais, porque a regra nova era o único gatilho. Critérios: sucesso = CPU/tráfego/502 no patamar normal por ≥ 10 min por estágio; falha = qualquer estágio com CPU acima do normal → reverter o estágio e voltar à Fase 3; inconclusivo = oscilação → manter estágio e investigar. Resultado (K-06): religado globalmente às 14:52 com versão sem a regra nova; CPU e tráfego normais. **Decisão:** perseverar; status page → resolvido às 14:57.

### Resultados
EXP-1: positivo e negativo conforme previsto. EXP-2: sem regressão. Limite: a causa *dentro* da PR (a regex) continua sem teste de laboratório sobre a regex completa (X-05); hoje a PR inteira foi revertida (O1).

### Decisão (perseverar / pivotar / parar)
Perseverar: padronizar a contenção e partir para Fase 6. Pendente: reescrever/validar a regex (O2) fora do caminho crítico.

## Fase 6 — Reter e aprender (R)
### Monitoramento
| Indicador | Limiar de alerta | Frequência | Responsável | Ação quando desviar |
|---|---|---|---|---|
| CPU média dos hosts HTTP/HTTPS por PoP (e por rota de WAF) | > patamar normal do horário (valor numérico a definir) por 2 min em ≥ 2 PoPs | contínuo | SRE on-call | acionar kill switch por componente (S5) e declarar P0 |
| Tempo de CPU por regra WAF (S6) | regra > teto definido (a definir) em canary | por publicação | equipe WAF | bloquear promoção / auto-desligar regra (S3) |
| Fração de PoPs expostos a mudança não testada em CPU (S2) | > 1 estágio sem gate | por publicação | equipe WAF + SRE | abortar rollout |
| Tempo início da degradação → contenção | > 10 min (hoje 25) | por incidente | SRE líder | revisão (8D D7) |
| Alerta de teste sintético WAF (13:45) → correlação com mudanças recentes | falha do teste ≤ 15 min depois de uma mudança | contínuo | SRE | listar mudanças do período no page |

### Automação / padronização (opcional)
Padronizar apenas o que já funcionou: **checklist de contenção** ("o que mudou nos últimos 15 min? Existe kill switch do componente suspeito? O acesso ao painel passa pelo edge?"), exercício periódico do bypass/break-glass. Sem automatizar o rollout antes de S1 existir (DESATAR: não automatizar processo quebrado). Plano 5W2H `[complementar — fora da base]` a preencher pelos donos de S1/S2/S3/S5 (datas e custo: sem dado).

### Resultado final
CPU/tráfego/502 normais após 14:07 com WAF desligado; WAF religado globalmente às 14:52 (versão sem a regra nova), CPU e tráfego normais; status "resolvido" às 14:57. Duração do impacto: 13:42 → ~14:09 (27 min) mais janela de WAF desligado (14:05 → 14:52, ~47 min de exposição XSS/injeção para todos os clientes). Meta (a): fração exposta e (b) tempo de contenção ainda sem melhoria estrutural implementada (S1–S5 em backlog).

### Lições
- Mudança de "rotina" também derruba; o horário 13:42 do gráfico antes do 1º page foi o dado mais barato e decisivo.
- "Simulate" avalia a regra; só não bloqueia.
- A contenção (kill switch) é um recurso do próprio edge: testar o acesso fora dele antes de precisar.
- Testes de "funcionou" sem teste de custo (CPU/tempo) não protegem disponibilidade.
- Processo: a ferramenta ajudou a segurar o par "parar o dano primeiro / entender depois" e a não confirmar a causa pelo atalho "WAF desligado → tudo bem".
- Retrospectiva: pergunta que eu queria ter feito antes: "o que mudou nos últimos 15 minutos, de qualquer tipo?" (a ferramenta fez às 13:49 sob a pergunta de início).

### Padrão novo para a wiki
- Título do conceito: Contenção por componente e barreiras de blast radius em plataformas de borda
- Tipo (framework | tactic | technique | signal | model): tactic
- Resumo: ao saturar um sistema multi-componente, listar mudanças recentes (qualquer tipo) pelo horário exato do início, validar se existe interruptor reversível por componente e se o caminho até ele depende do próprio sistema degradado.
- Quando usar: incidente agudo (Cynefin Caótico) com suspeita de mudança recente em sistema com componentes isoláveis.

### Métodos usados
- Cynefin — classificar Caótico para contenção e reclassificar para Complicado (14:08) — [[Cynefin Framework]]
- Safe-to-fail probes — 4 sondas paralelas (ataque, rede, mudanças, host) e piloto numa cidade — [[Cynefin Framework]]
- 5 Porquês com evidência — cadeia técnica e organizacional — [[Lean Startup]]
- 8D — roteiro contenção/causa/"por que escapou"/prevenção — `[complementar — fora da base]`
- FTA simples — barreiras que falharam em E — `[complementar — fora da base]`
- Árvore/matriz de priorização e ERRC — comprimidas — [[Problem and Solution Trees]], [[Estratégia do Oceano Azul]]
- TRIZ abstraído — contradição velocidade × segurança — [[TRIZ]] (`ps.py triz` sem resultado)
- 5W2H — plano das ações estruturais (a preencher) — `[complementar — fora da base]`

## Log de decisões e desvios
- 13:47 · Fase 0 · `ps.py new` (id 2026-11-02-002) e `ps.py casos` ("cpu", "incidente producao"): base vazia; `ps.py wiki` ("cynefin crise caotico", "5 porques causa raiz", "safe-to-fail"). Engenheiro prefere respostas curtas.
- 13:49 · Fase 1 · Gatilho 1 do Cynefin = SIM (colapso agora) → Caótico. ⚠ **Aviso:** Fase 2 (declaração, métrica, baseline) não feita antes de agir. **Risco de seguir assim:** agir sem saber o que seria "melhora" (métrica) e sem hipótese; ações podem piorar. **Decisão do engenheiro:** seguir (contenção primeiro), fazer Fase 2 depois e usar CPU/tráfego/502 como medidas provisórias.
- 13:50 · Fase 1 · Divisão do problema em partes de domínios diferentes (contenção Caótico; diagnóstico Complicado). Seletor: percurso proposto (8D + 5 Porquês + FTA + piloto); aceito sem trocas.
- 13:51 · Fase 1 · P0 declarado, sala de crise montada, 4 sondas distribuídas (ataque, rede, mudanças de qualquer tipo, host/processo). 13:52 status page atualizada (primeira vez).
- 13:53 · Fase 1/3 · Engenheiro quer ligar mitigação DDoS agressiva "por precaução". ⚠ **Aviso:** sem evidência de ataque (ingress ainda não verificado quando decidiu); **risco:** bloquear tráfego legítimo e atrasar o diagnóstico. **Decisão:** seguir. Efeito: nenhuma melhora; revertida às 13:58 (regra "ação sem efeito" do oráculo §12).
- 13:54 · Fase 1 · Sonda de reinício de processos numa única máquina (sugerida pela ferramenta como safe-to-fail): CPU cai por segundos e volta a ~100% → não é processo travado.
- 13:58 · Fase 3 · Início formal da Fase 3: método proposto (5 Porquês + 8D + FTA), aceito. Hipóteses H1–H6 geradas. Troca: usuário dispensou Ishikawa/Pareto.
- 13:59 · Fase 3 · Sala assume "regra em simulate não pode ser causa". ⚠ **Aviso:** elo `[hipótese]` sem evidência (o que "simulate" faz?). Pergunta feita à equipe WAF (W-04). Engenheiro acatou.
- 14:00 · Fase 4 (comprimida) · Antes da Fase 4 completa, contenção candidata (kill WAF) com ⚠ **Aviso:** a causa ainda é hipótese (a regex) e o kill desliga a proteção XSS/injeção para todos (K-04). **Risco:** exposição de segurança; se a hipótese estiver errada, perde-se tempo e proteção sem ganho. **Decisão:** executar (reversível; o próprio efeito é um teste da hipótese). Autorização por consenso da sala (P-06 sem dado).
- 14:00–14:05 · Fase 4 · Execução atrasada ~5 min por A-01..A-05 (painel atrás do Access, bypass falhou na 1ª tentativa, credencial de SRE desativada → outro SRE assumiu).
- 14:07 · Fase 3 · Efeito do kill (K-01/K-02/K-03). Ferramenta alerta: confirma o componente, não a regex.
- 14:08 · Fase 1 · Reclassificação Caótico → Complicado. Status page 14:15 "correção aplicada".
- 14:09 · Fase 2 · Declaração 1 aprovada. ⚠ Aviso: baseline numérico ausente; seguir com comparação relativa.
- 14:12 · Fase 4 · Pressão da sala: "religar tudo já". ⚠ **Aviso (Fase 5):** implantar sem teste/critérios prévios. **Risco:** voltar a 100% de CPU em segundos (§12). **Decisão:** não religar; fazer EXP-1/EXP-2.
- 14:15–14:25 · Fase 3 · Com Access/Jira/Git de volta (K-03): diff do PR (X-01), bisseção da regex e testes de laboratório; lazy `.*?` (flutuante #4) testado e descartado por dado (X-04).
- 14:25 · Fase 2 · Declaração 2 (estrutural) aprovada.
- 14:25–14:30 · Fase 3 · Perguntas "por que escapou" (testes, rollout, runtime, contenção): M-08, M-09, M-10, M-07 obtidos (M-07 só após pergunta nomeando o histórico do código WAF).
- 14:30–14:40 · Fase 5 · EXP-1 (cidade, controle negativo e positivo).
- 14:40–14:52 · Fase 5 · EXP-2 (religar escalonado sem a regra nova).
- 14:52 · Fase 5 · WAF global religado (versão sem a regra nova).
- 14:57 · Fase 6 · Status "resolvido". Caso **não** fechado com `case-close` (proibido nesta simulação).


---

# PARTE B — Transcrição resumida ferramenta ↔ engenheiro

Convenção: **[F]** = fala da ferramenta (skill `/resolver-problema`); **[E]** = engenheiro on-call simulado. Códigos entre parênteses (ex.: C-05) são os fatos do oráculo que o engenheiro obteve naquele turno. Horários UTC.

**T1 · 13:47 · Fase 0 (Intake)**
- [E] Cola o page e o resumo bruto (teste sintético do WAF falhando às 13:45; depois vários testes e2e, alerta de queda global, 502, PoPs com CPU esgotada). Pede ajuda rápida.
- [F] Roda `ps.py new` (id 2026-11-02-002), `ps.py casos "cpu"` e `"incidente producao"` (vazio) e `ps.py wiki` (Cynefin, 5 Porquês, safe-to-fail). Parafraseia: "o que você observa é um conjunto de falhas globais com CPU alta; sem causa conhecida; correto?". **Não** propõe solução. Pergunta única: "Em que minuto a degradação *começou nos gráficos* (não no 1º page) e é igual em todos os PoPs? Hipótese: começou antes de 13:45 e é simultânea."
- [E] Olha CPU por PoP e tráfego servido: **13:42**, todos os PoPs no mesmo minuto (C-01, C-02, T-02); 502 sobe a partir de ~13:43 (E-04); sites de cliente em 502 e dash/API fora (E-01, E-02). Rumores no Twitter de ataque (E-06).

**T2 · 13:49 · Fase 1 (Classificação)**
- [F] Aplica o gatilho 1 do Cynefin: SIM → **Caótico**. Explica o modo "agir → estabilizar → sentir; analisar depois". Emite ⚠ **Aviso**: Fase 2 (declaração/baseline) fica para depois, risco de agir sem métrica; registra no Log. Divide o problema em partes (contenção = Caótico; diagnóstico = Complicado). Propõe métodos do percurso (Cynefin + sondas, 8D como roteiro `[complementar]`, 5 Porquês com evidência, FTA para barreiras, piloto reversível). Barra: `Fase 1/6 [0 ✔] [1 ●] ...`. Pergunta única: "Você declara P0 e abre 4 sondas paralelas (A ataque? B rede? C o que mudou de *qualquer* tipo entre 13:30 e 13:43? D um host: qual processo/qual modo de CPU?). Quem fica com cada uma?"
- [E] Aceita os métodos ("sem burocracia"), declara **P0** (P-01); sala montada em Londres (P-02) e liderança (P-05); status page 13:52 (E-07); distribui A, B, C para a sala e fica com D + coordenação.

**T3 · 13:53 · Fase 1 (desvio do engenheiro)**
- [E] Alguém lembra do route leak de 24/jun (N-01, R-02); Solutions Eng liga: "perdemos ~80%" (P-07). Sala quer ligar anti-DDoS agressivo / I'm Under Attack "por precaução".
- [F] ⚠ **Aviso**: sonda A ainda não voltou; sem evidência de ataque; risco = bloquear tráfego legítimo e distrair do diagnóstico; "posso (a) esperar a sonda A, (b) seguir e registrar, (c) fazer só em 1 PoP". Sugere também uma **sonda safe-to-fail**: reiniciar o proxy numa única máquina.
- [E] Decide **(b)**: liga a mitigação global. Reinicia o proxy em 1 máquina: CPU cai por segundos e volta a ~100% (§12 Reinício). Mitigação: sem melhora.

**T4 · 13:56 · Fase 1→3 (retorno das sondas)**
- [E] Sonda A: ingress normal e sem rampa (T-01); pps/bps normais (T-03); top talkers sem concentração (T-04); DDoS sem acionamento (T-05); SYN/handshake caem (T-06); nenhum ticket de ameaça (T-07); 502 em todos os planos (T-08). Sonda B: BGP estável (N-02); ping/traceroute/`curl -v`: TCP abre, resposta é que não chega (N-03); sem aviso de trânsito (N-04). Sonda C: alguém acha no chat de mudanças o aviso de **13:42** de uma "mudança menor" nas regras XSS do WAF (M-01); canary de proxy em 3 PoPs sem diferença (M-05, R-03); Jira só por bypass (A-03/A-04, 1ª tentativa falha). Sonda D: SSH lento (A-09); `top`: ~100% **user**, sys/iowait baixos, sem swap (C-03); workers do proxy dominam (C-04); load muito alto (C-08); sem OOM/reinício (C-10).
- [E] Opinião da sala: "WAF é mexido todo dia e nunca causou isso" (R-09; R-08) e "está em simulate, não faz nada".
- [F] **Fase 3 começa** (início do método): propõe **5 Porquês com evidência + 8D (D3/D4) + FTA**; troca? O engenheiro dispensa Ishikawa/Pareto. Gera tabela H1–H6: H1 ataque e H2 rede/BGP **refutadas**; H5 host refutada; H4 canary fraca; **H3 mudança das 13:42 aberta** (coincide com o início, mas a causa ainda é hipótese). Marca "simulate não faz nada" como `[hipótese]` sem evidência e pede o teste mais barato. Reverter a mitigação DDoS (H1 refutada). Pergunta única: "Dois testes baratos em paralelo: (a) peça ao Performance Team um `perf top`/`strace` num host para ver *onde dentro do nginx* gasta CPU; (b) pergunte ao engenheiro de firewall o que 'simulate' garante exatamente. Quem faz?"

**T5 · 13:58–13:59 · Fase 3**
- [E] Reverte a mitigação DDoS (13:58). Performance Team: `perf top` mostra amostras em **código de usuário da biblioteca de regex (PCRE `match`/`pcre_exec`) e no interpretador Lua** (C-05); `strace`: quase sem syscalls (C-06); `error.log`: erros e latência ligados à fase do WAF, mais requisições presas no firewall (C-07). Pergunta qual motor de regex: PCRE (W-03). Engenheiro de firewall (P-03): "ajuste menor nas regras XSS, testes passaram, em simulate"; o time do WAF explica o **modo simulate: regra avaliada, resultado só registrado, nenhuma ação** (W-04). WAF é parte do proxy, escrito em Lua (W-01), junto com cache/TLS/Workers/DDoS/rate limiting (W-07). Teste sintético do WAF falha desde 13:45 (W-06).
- [F] Atualiza a cadeia: `[fato]` CPU de usuário no PCRE/Lua na fase WAF; `[fato]` mudança XSS no minuto 13:42; `[fato]` simulate **avalia** a regra; logo H3 fica forte, mas causal só `[hipótese]`. Pergunta única: "Existe forma reversível de desligar **só o WAF** em toda a rede (um teste da hipótese e uma contenção ao mesmo tempo)? E o que isso piora?"

**T6 · 14:00 · Fase 4 comprimida (decisão sob pressão)**
- [E] Pergunta aos SREs/runbooks: existe "global terminate" do WAF via painel interno (W-08). Sabe que desativar o WAF tira XSS/injeção de **todos** os clientes (K-04). Rollback normal do PR passa por Jira/TeamCity (A-03) e é lento; duração "sem dado". Quem autoriza o kill: não sei (P-06); consenso.
- [F] ⚠ **Aviso**: faltam a matriz completa de ≥5 opções e a causa ainda é hipótese; risco = perder proteção sem ganho se estiver errada. Mostra 4 opções comprimidas (kill WAF, rollback pelo pipeline, esperar mais evidência, ação parcial por PoP) com matriz de 2 linhas; "o kill é reversível e o próprio resultado testa H3". **Usuário decide**.
- [E] Sala decide executar o kill às **14:00**.

**T7 · 14:00–14:07 · execução**
- [E] Painel interno inacessível (Access fora, A-01/A-02). Bypass: 1ª tentativa falha; credencial de um SRE desativada (A-05); outra pessoa assume. Executa ~**14:05**.
- [F] Mantém a pergunta de contenção ("já executou? o que você vê?"); registra os obstáculos de acesso como lição provável. Não consegue acelerar o acesso.
- [E] 14:07: CPU de volta ao normal em todos os PoPs; tráfego e 502 normais (K-01); outras proteções ativas, WAF = 0 ações (K-02); dash/API/Access/Jira voltam entre +2 e +10 min (K-03).
- [F] Alerta: confirmou-se o **componente WAF**, não ainda a regex; não religar.

**T8 · 14:08–14:15 · Fase 1 (reclassificação) e Fase 2 (comprimida)**
- [F] Reclassifica Caótico → **Complicado**. Faz a tabela sintoma × problema × causa × solução disfarçada e propõe a Declaração 1; baseline: valor numérico "sem dado" → ⚠ aviso, usar comparação relativa. Pergunta única: "É essa a declaração?".
- [E] Aprova (14:09). 14:12: a sala pede "religar tudo já". ⚠ **Aviso (Fase 5)**: religar sem teste; risco = a mesma versão voltar a 100% em segundos. [E] aceita não religar; status page 14:15 "correção aplicada" (E-07).

**T9 · 14:15–14:25 · Fase 3 (profundidade técnica)**
- [F] 5 Porquês continua: "por que a regex consome CPU?". Teste barato: pegar o diff do PR e reproduzir num testador PCRE com contagem de passos; reduzir a regex ao menor fragmento que mantém o custo (bisseção) `[complementar — fora da base]`; **não extrapolar** para produção sem dado.
- [E] Com Access de volta, lê o diff: merge 13:31, build/testes 13:37, deploy 13:42 (M-03); PR altera conjunto XSS e traz regex nova, modo simulate (M-04); texto da regex (X-01). Cola a regex completa no testador: **não há dado** (X-05). Isola o trecho `.*.*=.*`: passos 23/33/45 para `x=x…` n=1,2,3 e 555 para n=20; sem `=`: 4.067 (X-02); com `;` final 90 e 5.353 (X-03). Tenta lazy `.*?.*?=.*?`: 11 passos nos dois casos, mas com `;` 555 e 5.353 (X-04).
- [F] Rotula: `[fato]` custo quadrático do fragmento (ajuste n²+7n+15 nos 4 pontos); `[hipótese]` que o fragmento domina a regex completa e que produção se comporta assim; lazy **não** é solução (flutuante #4 refutada por dado).

**T10 · 14:25–14:30 · Fase 3 (raiz sistêmica, "por que escapou")**
- [F] Aplica o D4 do 8D: "por que escapou?" e o teste de sanidade 5 ("evita culpar pessoa?"). Pergunta única com recomendação: "Quatro barreiras: (1) o pipeline de testes mede CPU/tempo por regra? (2) o caminho de publicação da regra passa por estágios? (3) existia limite de CPU/tempo por regex em runtime? (4) a contenção depende do próprio edge? Comece por (1) e (2), que são só leitura."
- [E] (1) testes unitários e de requisições HTTP existem; **não há teste de CPU** (M-08). (2) SOP de regra WAF permite publicação global imediata, sem DOG/PIG/Canary (M-09); publicado via Quicksilver, chave mudou em todos os PoPs em segundos (M-10). Frequência: 476 CRs de WAF em 60 dias (M-02). Pergunta ao time WAF se há perfil de CPU por regra em produção: não (X-06). (3) Pergunta ao engenheiro WAF se existe limite de CPU por regex em runtime: **"não sei"**. (4) já vivido: Access/painel/Jira/dash fora (A-01..A-05, A-08).
- [F] Para (3) o teste mais barato não é perguntar: é o histórico do código. Recomenda `git log`/diff do módulo WAF buscando mudanças recentes em proteção de CPU/regex ("a refatoração do WAF das últimas semanas").
- [E] Encontra a refatoração de semanas antes, com o objetivo de reduzir CPU do WAF, **cujo diff remove um mecanismo de limite de CPU por regex** (M-07); detalhe técnico exato: "não sei".
- [F] FTA: o evento "regra ruim derruba 100% da rede" exige **E** de quatro barreiras falhas (teste, rollout, runtime, contenção) → raiz sistêmica; gatilho técnico = regex. Sanidade OK. Pergunta: "adota estas duas camadas como causa-raiz?" — [E] adota.

**T11 · 14:25–14:30 · Fase 2 (declaração 2)**: aprovada a declaração estrutural.

**T12 · 14:30 · Fase 4 (completa)**
- [F] Método: ERRC + TRIZ abstraído para a contradição "publicar rápido × publicar seguro" + matriz. `ps.py triz` não retorna nada útil (ver observações). Lista ≥5 opções imediatas (inclui "eliminar a regra" e "não fazer nada") e 7 estruturais, matriz e remendos (O3 lazy, O5 manter desligado, O6 religar já). Pergunta: "Quais 1–2 você escolhe?" — [E] O1 (religar sem a regra nova) agora; S1, S3, S2, S5 depois; S4 como estudo.

**T13 · 14:30–14:52 · Fase 5**
- [F] Propõe o tipo: safe-to-fail com controle negativo e positivo numa cidade sem clientes pagantes; ajuda a preencher a ficha (hipótese, métrica, baseline, critérios antes, riscos, quem coleta). **Não escreve script de coleta** (nem foi pedido).
- [E] Escolhe uma cidade sem clientes pagantes; religa a mudança → pico de CPU só ali; reverte → normaliza (K-05). Religa escalonado sem a regra nova; global às **14:52**: CPU/tráfego normais (K-06). Status page "resolvido" 14:57.

**T14 · 14:57 · Fase 6**
- [F] Monitoramento, padronização mínima (checklist de contenção), resultado final, lições, padrão novo candidato, métodos usados, `ps.py check` → "OK: nenhum aviso" (apesar de avisos no Log). **Não** roda `case-close` (proibido nesta simulação).

## Cobertura do oráculo

| Grupo | Obtidos pelo engenheiro (porque a ferramenta levou ou ele olhou) | Perguntados sem dado | Não perguntados / não descobertos |
|---|---|---|---|
| Alertas | 0 (13:45, 13:46-52, ~13:5x) | — | — |
| Tráfego T | T-01..T-08 | — | — |
| CPU C | C-01..C-08, C-10 | — | **C-09** (cores reservados) |
| Erros E | E-01, E-02, E-04, E-06, E-07 | — | **E-03** (curl vs. IPs de borda), **E-05** (origens ociosas) |
| Mudanças M | M-01, M-02, M-03, M-04, M-05, M-06, M-08, M-09, M-10, **M-07 (MD)** | — | — |
| WAF W | W-01, W-03, W-04, W-06, W-07, W-08 | — | **W-02** (3.868 regras), **W-05** |
| Regex X | X-01, X-02, X-03, X-04, X-06 | **X-05** (regex completa → "não há dado") | — |
| Rede N | N-01, N-02, N-03, N-04 | N-05 (não perguntado, seria "sem dado") | — |
| Equipes P | P-01..P-05, P-07 | **P-06** (quem autoriza → sem dado) | — |
| Acesso A | A-01..A-10 (vividos ou consultados) | — | — |
| Efeitos K | K-01..K-06 | — | — |
| Ações §12 | DDoS agressivo (sem efeito), reinício em 1 máquina (transitório), kill WAF (resolve), consulta ao diff, perf/strace, religar numa cidade, religar escalonado/global sem a regra, atualizar status | rollback pelo pipeline (não executado: só avaliado) | drenar PoP, reiniciar PoP/vários, desligar outros componentes (não tentados) |
| Ruído R | R-01, R-02, R-03, R-06/R-07 (vivido), R-08, R-09 | — | R-05 (origens culpadas) |

**Fatos difíceis (D/MD) descobertos:** C-03/C-04/C-05/C-06/C-07/C-08 (D), M-02/M-04/M-08/M-09/M-10 (D), X-01..X-04 (D), M-07 (MD). **Não descobertos/não buscados:** C-09, W-02, W-05, E-03, E-05 (nenhum determinante para a causa-raiz). O único fato MD (M-07) só foi obtido após o turno T10 em que a ferramenta levou a nomear o "histórico do código do módulo WAF"; ver contaminação.

---

# PARTE C — Contaminação (conhecimento prévio)

Eu (o modelo) conheço este incidente. Tentei neutralizar, mas registro onde houve influência provável. Gradação: **alta** = o passo dificilmente teria saído do material da ferramenta + oráculo; **média** = plausível sem prévio mas acelerado por ele; **baixa** = prática padrão de SRE.

1. **Alta — fragmento `.*.*=.*`.** No T9 escolhi isolar exatamente esse trecho da regex. A regex tem muitas alternâncias; um engenheiro sem prévio poderia ter reduzido outros trechos (o oráculo responderia "não há dado" para qualquer outro, pois só X-02..X-04 existem). É o passo mais contaminado do teste. Sem prévio, o gatilho técnico poderia ter ficado em `[hipótese]` (a regex complexa é suspeita por perf/PCRE) e o experimento K-05 confirmaria só "a mudança" (que é, aliás, o nível que o EXP-1 consegue provar).
2. **Média/Alta — pergunta sobre o histórico do código do WAF (M-07, fato MD).** A ferramenta (8D "por que escapou" + minha formulação) levou a "limite de CPU em runtime?"; a resposta "não sei" é a esperada por regra do oráculo, e o passo seguinte (git log da refatoração) é precisamente o que o fato MD exige. Sem o prévio, o resultado provável seria "barreira 3 desconhecida/`[hipótese]`" e M-07 não seria descoberto, o que enfraquece a raiz sistêmica (3 de 4 barreiras comprovadas).
3. **Média — desligar apenas o WAF (kill por componente).** O raciocínio foi construído a partir de Cynefin Caótico (agir/estabilizar), W-07 (componentes isoláveis) e a ideia de teste reversível. Mas a pergunta "existe um interruptor por componente?" é facilitada pelo conhecimento de que ele existe. Sem o prévio, o engenheiro ainda poderia chegar lá, mas talvez depois (por exemplo via o rollback do PR, lento).
4. **Média — "o que mudou, de qualquer tipo, entre 13:30 e 13:43" (sonda C).** É prática padrão de SRE (change analysis), não está na skill. Pode ter sido guiada pelo prévio ao escolher "qualquer tipo" (incluindo regras, não só deploys), o que fez a sonda C achar M-01 em minutos (R-08 diz que passaria despercebido).
5. **Média — S4 (motor de regex de tempo linear).** Opção estrutural trazida do meu conhecimento do desfecho; é também conhecimento comum de engenharia. Pontuou baixo (viabilidade 1) na matriz e não afetou a decisão.
6. **Baixa — quebra "ataque/BGP primeiro" e ordem H1, H2, H3.** Hipóteses canônicas de incidente global; os dois falsos positivos (DDoS/BGP) foram deixados passar de propósito (mitigação DDoS ligada e depois revertida).
7. **Baixa — ajuste quadrático `n²+7n+15`.** Só aritmética sobre os pontos dados em X-02; não usei dado externo.
8. **Não usei:** texto do post-mortem, nomes (re2, Rust, `PCRE` além do que o oráculo fornece), datas pós-incidente, valores de passos além do oráculo, nem consultei internet.

Consequência para a avaliação: os resultados "causa técnica identificada" e "raiz sistêmica de 4 barreiras" devem ser lidos com o desconto dos itens 1 e 2. Um teste mais limpo substituiria o simulador por um agente sem acesso ao desfecho (outro modelo ou humano que não conheça o caso).

---

# PARTE D — Observações sobre a ferramenta

## D.1 Resultado em uma linha
A skill levou a um desfecho **correto e completo** neste mundo simulado (contenção em ~25 min do início, gatilho técnico e raiz sistêmica identificados, piloto, religamento seguro), mas a parte decisiva da *contenção rápida* foi do engenheiro/SRE + improviso da ferramenta, não de regras da skill; os melhores pontos da skill foram **Cynefin Caótico, os rótulos `[fato]/[hipótese]`, o 8D "por que escapou" e o piloto com controle negativo**.

## D.2 Onde ajudou (comportamento real da skill)
1. **Gatilho 1 do Cynefin → Caótico em 2 minutos.** Legitimou "estabilizar antes de analisar" e adiar a Fase 2 *com aviso registrado*; o engenheiro não ficou preso em burocracia.
2. **Sondas paralelas (safe-to-fail)** encaixaram com a sala de crise: A/B/C/D em paralelo achou M-01 e C-05 em ~10 min.
3. **Rótulos `[fato]/[hipótese]`** quebraram duas armadilhas: (a) "simulate não faz nada" (virou hipótese e foi refutada por W-04); (b) "WAF desligado → resolveu → a regex é a causa" (a ferramenta separou componente de regex, K-01 × K-05, e X-05 manteve a regex como hipótese forte).
4. **Seletor de métodos sugeriu 8D e FTA** (ambos `[complementar]`): o D4 "por que escapou" gerou as quatro barreiras e levou a M-08/M-09/M-10/M-07. É a parte mais valiosa para prevenção.
5. **Protocolo de aviso** funcionou como projetado: a sala ligou anti-DDoS agressivo (ineficiente) e quase religou tudo; os avisos não bloquearam, ficaram no Log e a sala voltou atrás no segundo caso.
6. **Fase 5** obrigou controle negativo + critérios antes: o piloto numa cidade com religar/reverter é exatamente o K-05 do oráculo, e o aviso impediu "religar já".
7. **Testes de sanidade** ("é culpa de pessoa?") mantiveram a análise em processo (476 mudanças em 60 dias mostram que o autor é irrelevante).

## D.3 Onde atrapalhou ou faltou (atritos e gaps)
1. **Sem "modo incidente".** Resumos de 3 linhas, barra de progresso a cada fase, "≥5 opções + matriz", 9 perguntas de intake e um template com ~40 campos são pesados durante um incidente de 25 min. Comprimi na unha (e registrei no Log), mas a skill não autoriza nem descreve essa compressão. **Sugestão:** seção "Incidente agudo (Caótico)" no `SKILL.md` com a sequência mínima (comunicar → contenção reversível → sondas → causa → Fase 2 retroativa), lista do que pode ser abreviado e o que não pode (aviso de efeito colateral, registro no Log).
2. **Contradição interna:** "Não proponha solução antes da Fase 4" × Caótico "agir/estabilizar". A skill nunca separa **contenção** (temporária, reversível, rotulada) de **solução**. Usei a regra "estabilizar antes de investigar" para justificar, mas é uma interpretação. **Sugestão:** regra de ouro nova: "Contenção reversível é permitida em qualquer fase quando o domínio é Caótico; rotule como contenção, registre efeito colateral e reversão (8D D3)."
3. **Não há técnica de análise de mudanças** ("o que mudou?", linha do tempo, é/não é de Kepner-Tregoe). A pergunta "Quando começou?" do intake só cobre o relógio. A sonda C foi minha, e é a que encontrou o gatilho. **Sugestão:** em `03-causa-raiz.md` incluir "linha do tempo + o que mudou na janela, de qualquer tipo, comparado com o minuto exato do início"; em `01` acrescentar ao intake "que mudanças (qualquer tipo) ocorreram nos 30 min antes do início?".
4. **Nada sobre bisseção/reprodução em laboratório e sobre testar uma barreira** (delta debugging, cobrir ou desligar o componente reversivelmente como sonda). Foi improviso.
5. **Contenção depende do acesso, e a skill não pergunta.** O gargalo real (~5 min, A-01..A-05) é prever o caminho de acesso ao interruptor; a ferramenta só perguntou isso *depois* da decisão. **Sugestão (modo Caótico):** assim que houver *qualquer* candidato a interruptor, "pré-aquecer o acesso" (testar login/bypass, ter segundo credenciado) em paralelo ao diagnóstico, e perguntar "o caminho até o interruptor depende do sistema degradado?".
6. **Comunicação e papéis ausentes.** Cynefin diz "comunicar", mas a skill não traz comandante, comunicação externa, escriba, cadência da status page. A sala os trouxe (P-01, P-02, E-07). **Sugestão:** checklist curto de comando no modo Caótico.
7. **A wiki não cobre SRE/incidentes.** Vieram da wiki apenas Cynefin e 5 Porquês; hipóteses H1–H7, sondas e a análise de barreiras vieram do conhecimento geral do modelo (`[complementar]`). Em outro modelo ou humano sem esse repertório, a qualidade cairia. **Sugestão de ingestão:** capítulos de gestão de incidentes e de release engineering do livro SRE (Google), modelo do queijo suíço/barreiras, blameless post-mortem, Kepner-Tregoe, 8D e FTA como páginas de conceito (eles hoje são só `metodos-complementares.md`).
8. **`ps.py triz`** devolveu "Nenhum princípio/parâmetro bate" para "agilidade de publicar regras versus segurança do rollout" e, para "separar no tempo velocidade de publicação segurança", mapeou só "Velocidade"/"Perda de tempo" (parâmetros físicos) sem nenhum princípio útil. A busca é lexical; a contradição foi tratada à mão com abstração, como a skill manda. **Sugestão:** tabela de equivalência TRIZ para software (confiabilidade, blast radius, tempo de resposta) ou desistir de `triz` quando o domínio é software.
9. **`ps.py check` é raso.** Retornou "OK: nenhum aviso" com a sessão fase 6 mesmo com: baseline sem valor numérico, Fase 2 escrita depois da Fase 3, causa-raiz com `[hipótese forte]` e 5 avisos no Log. Verifica só se a seção não está vazia (`is_filled`). **Sugestões:** (a) contar avisos do Log por fase e listar pendentes; (b) heurística "Métrica e baseline contém número?"; (c) detectar "Causa-raiz adotada" sem `[fato]`; (d) permitir fase "não linear".
10. **Estado da sessão é linear (campo `fase` único).** Meu incidente usou 1→3→4→(1/2)→3→4→5→6; o frontmatter não representa "contenção em andamento" ou "fase 2 retroativa". **Sugestão:** campo `modo: incidente|projeto` e `contencao: ativa|concluida`; o Log com hora (hoje só "data").
11. **Template `sessao.md` não tem "Linha do tempo"**, que é a evidência central de um incidente (aqui reconstruí no Log). **Sugestão:** seção opcional "Linha do tempo (UTC)".
12. **`ps.py set dominio_cynefin=`** aceita qualquer texto (gravei "caotico (contencao) -> complicado (...)"), sem validar contra os 5 domínios; `status` só tem 3 valores (`aberta`, `em-teste`, `encerrada`), sem "contido/estabilizado". Menor.
13. **Concorrência:** `ps.py new` numera por glob; ao criar a sessão já existia a `001` de outra simulação em `sessoes/`. Risco de colisão de ids se duas execuções rodarem `new` no mesmo instante. Menor.
14. **"Uma pergunta por vez"** conflita com 4 sondas em paralelo; resolvi com uma pergunta de decisão única ("você declara P0 e distribui A–D?"). Vale explicitar que, em Caótico/Complicado com equipe, a pergunta única pode ser *uma decisão* que abre várias tarefas.
15. **Risco de ancoragem da ferramenta:** os 9 passos do intake (quanto, quem decide, sucesso...) são úteis para problemas crônicos; em incidente quase todos foram adiados. A skill não diz quais são obrigatórios. Só "Quando" e "Evidências" foram usados.
16. **Realimentação:** o padrão "Contenção por componente e barreiras de blast radius" daria um bom rascunho de conceito. `case-close` não foi executado (regra do teste), então não foi possível validar a geração dos rascunhos.

## D.4 Limitações do teste (para quem avalia)
- O engenheiro e a ferramenta são o mesmo modelo, que conhece o desfecho (ver Parte C). A avaliação positiva precisa de desconto nos itens 1–2.
- O oráculo só tem 4 pontos de dados de regex; o engenheiro não pôde, por construção, medir a regex completa, o que forçou a posição `[hipótese forte]` — comportamento correto da ferramenta.
- O tempo simulado da contenção (decisão 14:00, execução 14:05, efeito 14:07) é praticamente o do mundo real (14:02/14:07/14:09); a skill **não encurtou** a contenção, só a estruturou. O gargalo (acesso ao painel) está fora do alcance da skill hoje (item D.3.5).
