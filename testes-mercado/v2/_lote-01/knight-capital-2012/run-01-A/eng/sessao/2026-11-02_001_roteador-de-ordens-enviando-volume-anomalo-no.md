---
id: 2026-11-02-001
titulo: "Roteador de ordens enviando volume anomalo no inicio do pregao"
criado: 2026-11-02
fase: 6
status: encerrada
dominio_cynefin: Caótico
modo: incidente
contencao: ativa
tags: []
---

# Roteador de ordens enviando volume anomalo no inicio do pregao

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
<!-- Nas palavras do próprio usuário, sem polir. Sintoma observado, não interpretação nem solução. -->
[fato-briefing] Nos primeiros minutos do pregão, o roteador automático de ordens despeja volume muito acima do que pedidos de clientes justificariam; várias ações com preços/volumes estranhos; a conta interna de posições temporárias cresce sem parar e passou do limite; mesa e bolsa ligando; fluxo continua.

## Contexto
- Quem é afetado: mercado (várias ações), clientes, a própria casa (conta interna), bolsa.
- Onde acontece:
- Quando começou / frequência / padrão no tempo: primeiros minutos do pregão (relógio T+5 min na abertura da investigação); hora exata desconhecida.
- Impacto (tempo, dinheiro, saúde, relação, risco...):
- Urgência / prazo: máxima; dano crescendo a cada minuto.
- O que já foi tentado (e o que aconteceu):
- Evidências e dados disponíveis:
- Quem decide / esfera de influência do usuário:
- Soluções flutuantes (ideias que já chegaram prontas):
- Casos parecidos já resolvidos (`ps.py casos`):

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? |
|---|---|---|---|---|---|
| [contenção] Cortar a saída de ordens do roteador automático ao mercado (sem reiniciar, sem apagar, logs preservados) | pedida em T+5 min (R1, P-01-1) | quem tem autoridade operacional sobre o roteador (a confirmar) | Retém também o fluxo legítimo de clientes (tratamento manual). Reverter religando a saída. | Causa identificada e corrigida + teste em subconjunto com limite baixo e controle | Estreitada em T+8 (R-02-1): 7 religados, smars-08 isolado. Parcial anterior [fato R-01-1]: novas ordens cessam; posições acumuladas permanecem; ordens abertas em alguns centros podem persistir. Estreitar para só smars-08 (R2 P-02-1) |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T+5 min | Início da investigação; fluxo anômalo em curso | briefing | [fato] |
| logo após abertura do pregão | Início do comportamento anômalo | R-01-2 | [fato] |
| T+5 a T+8 | Sessões com as bolsas derrubadas (contenção ampla); novas ordens param | R-01-1 | [fato] |
| T+8 | Apenas smars-08 (1 de 8) emite excesso de ordens child por parent | R-01-4 | [fato] |
| 27-31/jul | Build com código novo instalado em 7 de 8 servidores; smars-08 ficou no build anterior | R-02-2, R-02-3 | [fato] |
| ~08:01 (pré-abertura) | Primeira de 97 mensagens automáticas de rejeição citando função desabilitada; ninguém leu como alarme | R-02-6 | [fato] |
| T+35 | Liquidação das posições iniciada pelos sete; firma comunicou questão de tecnologia ao mercado | R-05-6, evento | [fato] |
| T+27 | Instrução formal emitida: não reverter os sete; smars-08 isolado; sem reversão/reinício registrados | R-04-6 | [fato] |
| T+19 | 7 servidores religados com tráfego normal (controle negativo OK); implantação foi manual sem script | R-03-3, R-03-4 | [fato] |
| T+8 a T+16 | smars-08 isolado; 7 servidores religados; 5 ações em pausa por circuit breaker | R-02-1, eventos | [fato] |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Logs do smars-08 e estado em memória (não reiniciar); build antigo; e-mails de rejeição | servidores do roteador | equipe de operação do roteador | perde com reinício/rotação | pedido junto com a contenção (R1) |
| Registro de implantações/mudanças por servidor | repositório/sistema de mudanças | equipe de mudanças | baixo | a coletar |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
|  |  |  |  |  |

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral; composto aceito: complicado,caotico ou complexo>complicado): caótico (dano em curso) -> conter, depois investigar [hipótese de classificação]
- Partes do problema em domínios diferentes:
- Zona Stacey (clareza do que se quer × certeza de como fazer):
- Há exposição ativa enquanto investigamos? Quem pode agir / o que é reversível?: SIM. Cortar saída do roteador é reversível; quem executa a confirmar.
- Modo de ação decorrente: incidente; contenção primeiro, Fase 2 retroativa.
- Métodos propostos para o percurso (e o que o usuário aceitou/trocou): linha do tempo + o que mudou na janela [complementar — fora da base]; FTA e análise de barreiras [complementar — fora da base]; 5 Porquês com evidência. Sem usuário humano: decisão minha.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
|  |  |  |

### Declaração de necessidade
<!-- x -->
Fase 2 retroativa. Esperávamos que o roteador enviasse ordens proporcionais aos pedidos de clientes; aconteceu que um servidor gerou ordens child em excesso desde a abertura e a conta interna passou do limite; lacuna: origem e mecanismo. Buscamos parar o fluxo anômalo, limitar a exposição e remover a causa, medido por razão child/parent normal nos oito servidores e saldo da conta interna caindo.

### Must-have / Nice-to-have
<!-- Requisitos que qualquer solução precisa atender × desejáveis. Baseados em evidência, não em suposição. -->

### Métrica e baseline
Baseline: razão child/parent extremamente maior no smars-08 que nos outros sete (R-01-4); sem número disponível. Saldo por ativo: sem dado (R-05-4). Retrospectiva: esperávamos X; aconteceu Y; lacuna Z (acima).
<!-- Como saberemos que melhorou? Valor atual (antes) medido ou estimado, COM NÚMERO e de onde vem. Investigação/retrospectiva (sem indicador a melhorar): "Esperávamos X; aconteceu Y; lacuna Z" + dados disponíveis + quem recebe a conclusão. Evento raro: use proxy de exposição como denominador. -->

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA e o que mudou na janela [complementar — fora da base]; análise de barreiras [complementar — fora da base]; 5 Porquês com evidência. Sem usuário humano para trocar.

### Iceberg (eventos → padrões → estrutura)

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)
Ordens em excesso <- smars-08 gera child sem parar [fato R-01-4, R-02-4] <- smars-08 no build anterior [fato R-02-3] <- implantação manual sem verificação [fato parcial R-03-3, R-04-1]; marcador reaproveitado: build anterior aciona Power Peg, build novo aciona lógica nova [fato R-04-2, R-05-1]; Power Peg não para ao preencher [hipótese].

### O que mudou · é × não é · variáveis confundidas
Mudou: build novo em 7 de 8 servidores (27-31/jul) [fato]. É: smars-08. Não é: os outros sete [fato R-01-4, R-03-4]. Sem confundidas relevantes (mesmas entradas).
<!-- Mudanças de QUALQUER tipo na janela anterior ao início (data/hora exata). É × não é (onde/quando/quem-qual/quanto). Com × sem falha. Variáveis coladas (fornecedor × mercado × volume...) e o teste que as separa. -->

### Barreiras (queijo suíço) e "por que escapou?"
Sem verificação de versão pós-implantação (não existia); sem teste/revisão conhecidos (sem dado); alertas pré-abertura de e-mail ignorados (não desenhado para alertar); sem controles bloqueantes de capital (não existia, R-06-1); interruptor de emergência existia só como derrubada total de sessões.
<!-- Barreiras existentes: funcionou? por que falhou (não existia · furada · desligada/contornada · dependia de ação humana · premissa não revalidada)? Origem × detecção. -->

### Hipóteses de causa
<!-- Mantenha ≥ 2 hipóteses vivas. "Quem/artefato" = função e documento formal; "Acesso/prazo" = público/interno/restrito/formal + quanto tempo. Prior. = A/M/B (probabilidade ÷ custo do teste). -->
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 mudança recente de software/config no roteador | hora de implantação colada ao início | nenhuma mudança recente | registro de mudanças + hora de início | equipe do roteador / sistema de mudanças | interno, rápido | A | aberta |
| H2 mudança aplicada de forma inconsistente (só parte das instâncias) [origem PRIOR] | instâncias diferentes em versão/comportamento | todas idênticas | comparar versão e volume por instância | registro de mudanças, log por instância | interno | A | aberta |
| H3 laço de realimentação: ordens-filhas não reconhecidas como cumpridas e reenviadas | razão enviadas/ordens-pai >> 1 por ordem | razão ~1 | log: ordens-filhas por ordem-pai | log do roteador | interno | A | aberta |
| H4 funcionalidade antiga/teste ativada por reuso de parâmetro [origem PRIOR] | parâmetro reaproveitado no conteúdo da mudança | nada legado | revisar conteúdo da mudança | equipe do roteador | interno | M | aberta |
| H5 origem externa (clientes/dados de mercado) | entrada de clientes anormal | entrada normal | comparar entrada x saída | log de entrada, dados de mercado | interno | B | aberta |
| H6 barreira: limite/controle pré-negociação só alerta ou não cobre o caminho | limite não bloqueante | bloqueio automático e falhou por outro motivo | descrição dos controles e alarmes | risco/conformidade, painel de alarmes | interno | A | aberta |

### Testes de sanidade
- Explica todos os sintomas?: sim para volume, posições e pausas; o motivo de não parar após preencher é hipótese.
- Remover a causa remove o problema?: isolar smars-08 parou o excesso [fato R-03-4].
- É acionável ou influenciável via terceiros? (quem age, que evidência convence): sim; equipe SMARS e operações; bolsa decide cancelamentos (R-03-6).
- Evita culpar pessoa em vez de processo?: sim; foco em processo de implantação sem verificação.

### Itens não explicados
<!-- OBRIGATÓRIO ... -->
Rodada 1: causa ainda não adotada; tudo é item não explicado (por que o volume excede os pedidos; por que a conta ultrapassou o limite sem bloqueio; por que só agora).

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada: não aplicável (multicausal).
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | smars-08 no build anterior | [fato] | R-02-3 |
| Lógica/projeto | marcador reaproveitado; Power Peg no build antigo | [fato] reuso (R-04-2, R-05-1); [hipótese] não parar ao preencher | R-02-4 sintoma; falta código |
| Processo/organizacional | implantação manual sem verificação; sem controles bloqueantes; alertas ignorados | [fato] | R-03-3, R-04-1, R-06-1, R-02-6 |

## Fase 4 — Soluções (S)
### Métodos escolhidos
Comparar opções com critérios de efetividade e risco [complementar — fora da base].

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1 atualizar smars-08 e verificar checksum nos oito; 2 reverter os sete ao build antigo (remendo, reativa o defeito); 3 eliminar o Power Peg e o reuso de marcadores no código; 4 automatizar implantação com verificação; 5 controles bloqueantes e alertas reais; 6 não fazer nada (inaceitável); 7 eliminar a implantação manual.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)
Opções 1, 3, 4, 5 (curto a médio prazo). Opção 2 descartada.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
Validação da causa por pedidos: comparação de versão por checksum (R-02-3, controle positivo/negativo). Teste isolado do Power Peg (R-04-3) e comparação com x sem marcador (R-05-2) sem dado; ficam como teste pendente.
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->

### Resultados
Smars-08 isolado e sete normais confirmam a localização (R-03-4, R-06-4). Mecanismo do Power Peg não validado por teste.

### Decisão (perseverar / pivotar / parar)
Perseverar: atualizar smars-08 só após cópia de evidências; testar em ambiente isolado antes de religar.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Razão child/parent por servidor · limiar acima do normal · contínuo · operações com escala · cortar o servidor e acionar equipe. Versão (checksum) dos oito servidores · igualdade · a cada implantação · equipe SMARS.
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->

### Automação / padronização (opcional)

### Resultado final
Causa localizada em 6 rodadas; contenção estreitada ao smars-08; liquidação em curso; relatório final gravado.

### Lições
Implantação manual sem verificação, reuso de marcador, código morto, ausência de controles bloqueantes e alertas ignorados.

### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
- Contenção e modo incidente — conter antes de investigar
- FTA, o que mudou, barreiras — [complementar — fora da base]
- 5 Porquês com evidência
<!-- Uma linha por método: "- Cynefin — classificar domínio" -->

## Ciclos de reabertura
<!-- Volta de fase ou recorrência: registre o motivo. Não duplique a sessão. -->
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- T+5 min · Fase 1 · Dano ativo: declarado modo incidente, contenção pedida (cortar saída do roteador). Decisão: executar sem esperar causa; critério de retirada registrado.
- T+5 min · Fase 2 · Fase 2 retroativa (incidente). Decisão: adiar a declaração para depois da contenção e da coleta da rodada 1.
- T+5 min · Fase 3 · Aviso: hipóteses sem evidência ainda; plano de coleta montado. Decisão: seguir coletando (rodada 1).
- T+8 min · Fase 3 · Aviso: R-01-4 aponta smars-08, mas R-01-3 e R-01-5 sem dado; causa sem evidência da diferença real. Decisão: comparar software/config e ler log de smars-08 (R2).
- T+8 min · Fase 1 · Aviso: contenção ampla tem custo alto. Decisão: estreitar para smars-08 só, religação gradual com monitor; smars-08 isolado e preservado, sem reinício.
- T+16 min · Fase 3 · Aviso: causa técnica (build defasado em smars-08) é [fato]; mecanismo exato e causa organizacional (implantação sem verificação) ainda [hipótese]. Decisão: rodada 3 de coleta sobre mecanismo, implantação, controle negativo e posições.
- T+16 min · Fase 1 · Decisão: smars-08 só volta depois de atualizado; liquidação de posições depende de dimensionamento e decisão de gestão (fora da minha esfera, registrada).
- T+19 min · Fase 3 · Aviso: mecanismo (função antiga acionada) segue [hipótese]; liquidação aguarda dimensionamento e decisão da bolsa/gestão. Decisão: rodada 4 com teste isolado (build anterior x novo), registro de alterações do código, técnico de deploy e instrução formal de não reverter.
- T+27 min · Fase 3 · Aviso: teste isolado sem dado (R-04-3); mecanismo final ainda [hipótese]. Decisão: substituir por comparação no log real (com × sem marcador) e perguntar ao repositório o que o marcador aciona no build antigo; iniciar dimensionamento e liquidação ordenada sob gestão de risco.
- T+35 min · Fase 3 · Reuso do marcador confirmado (R-04-2 + R-05-1); lacunas: por que o Power Peg não para após preenchimento, por que smars-08 ficou fora, controles de limite e testes. Decisão: rodada 6 sobre barreiras e processo, depois relatório.
- T+38 min · Fase 6 · Fechamento (decisão): relatório gravado; aviso: mecanismo do Power Peg e motivo da omissão do smars-08 seguem [hipótese]; saldo financeiro desconhecido. Decisão: relatar como incertezas.
- T+38 min · Fase 4/5 · Aviso: solução escolhida sem teste dedicado (testes isolados sem dado). Decisão: validação por checksum, razão child/parent e teste isolado antes de religar smars-08.
