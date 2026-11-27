---
id: 2026-11-02-001
titulo: "Interrupcao de tratamento radioterapico com dor relatada pelo paciente"
criado: 2026-11-02
fase: 6
status: encerrada
dominio_cynefin: Caótico,Complicado
modo: incidente
contencao: ativa
tags: [seguranca, medico, incidente]
---

# Interrupcao de tratamento radioterapico com dor relatada pelo paciente

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
Paciente (homem, 9a sessao de radioterapia por feixe externo, tumor nas costas) relatou queimacao/choque subito durante o tratamento e bateu na porta. Operadora na sala de controle. Equipamento interrompeu duas vezes com "MALFUNCTION" + numero; console indicava dose entregue muito abaixo da prescrita. Medico: nada visivel na pele; paciente foi para casa com dor. Maquina agendada para tratar outros pacientes na segunda-feira. [fato, do briefing]

## Contexto
- Quem é afetado: paciente da 9a sessao [fato]; pacientes futuros da maquina [risco, hipotese]
- Onde acontece: sala de tratamento / maquina do centro oncologico
- Quando começou / frequência / padrão no tempo: D0 (ontem, tarde), 9a sessao; anteriores desconhecidas [desconhecido, pedir ao Mundo]
- Impacto (tempo, dinheiro, saúde, relação, risco...): saude do paciente; risco a terceiros
- Urgência / prazo: segunda-feira (agenda de outros pacientes)
- O que já foi tentado (e o que aconteceu): exame medico, nada visivel; paciente liberado
- Evidências e dados disponíveis: so o briefing; log, historico: a pedir
- Quem decide / esfera de influência do usuário: fisico medico decide sobre retorno da maquina ao uso (a confirmar); fabricante/regulador fora da esfera
- Soluções flutuantes (ideias que já chegaram prontas):
- Casos parecidos já resolvidos (`ps.py casos`):

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? |
|---|---|---|---|---|---|
| [contenção] Retirar a máquina de uso clínico (bloqueio/etiqueta), sem reiniciar/reconfigurar; copiar logs e fotografar telas | D+1 (rodada 01) | Físico médico | Remarcar/desviar pacientes (atraso de tratamento); reverter religando após liberação | Causa esclarecida e corrigida + medida independente de saída/travas + liberação formal | Pendente (pedido P-01-1) |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| D0 tarde: 9ª sessão; relato de queimação/choque, paciente bate na porta | briefing | | [fato] |
| D0 tarde: duas interrupções seguidas com MALFUNCTION + número; dose no console muito abaixo da prescrita | briefing | | [fato] (leitura do console) |
| D0: exame médico sem achado de pele; paciente vai para casa com dor | briefing | | [fato] |
| D+1: decisão sobre retorno da máquina (segunda) | briefing | | [fato] |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Logs/registros do equipamento e estado atual (parâmetros, contadores) | console/sistema de controle | Físico médico | Reinício, sobrescrita de log, manutenção | Pendente |
| Registro do tratamento do paciente (prescrição, entregas anteriores) | sistema de registro | Físico médico | Baixa | Pendente |
| Relato da operadora (fresco) | memória | Físico médico | Dias | Pendente |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Retorno da máquina ao uso clínico | Físico médico / direção clínica (a confirmar) | Não voltar antes de causa esclarecida e verificação independente | Log + medida independente + parecer do fabricante | Em andamento |
| Notificar fabricante e autoridade reguladora | Direção/físico médico | Notificar já, pedindo eventos similares conhecidos | Qualquer relato prévio similar | Pedido P-01-5 |

## Fase 1 — Classificação (D)
- Domínio Cynefin: caótico (contenção) + complicado (análise técnica)
- Partes do problema em domínios diferentes: risco imediato a pacientes (caótico/contenção); causa técnica (complicado); camada organizacional/regulatória (complexo, fora da esfera)
- Zona Stacey: n/a
- Há exposição ativa enquanto investigamos? SIM: máquina agendada para tratar na segunda. Quem pode agir: físico médico (bloqueio de uso). Reversível: retirar de uso e religar após liberação.
- Modo de ação decorrente: modo incidente, contenção ativa; coleta de evidências em paralelo
- Métodos propostos: FTA + o que mudou + é×não é + barreiras + 5 Porquês até camada organizacional [complementar — fora da base]; aceito (sem usuário humano, decisão própria)

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Paciente sentiu queimação/choque e saiu com dor | sintoma | briefing |
| Duas interrupções com MALFUNCTION; console mostra dose muito abaixo | sintoma (leitura do console pode não refletir a realidade) | briefing |
| "A máquina falhou" | causa/hipótese, não fato | sem evidência |
| "Voltar a tratar na segunda?" | decisão pendente (contenção) | briefing |

### Declaração de necessidade (Fase 2 retroativa, registrada no Log)
Buscamos entender o que de fato ocorreu na 9ª sessão e se a máquina é segura para tratar, para decidir o retorno ao uso e cuidar do paciente, medido por: dose realmente entregue (medida independente), causa(s) identificada(s) com evidência e verificação de travas/saída antes de qualquer retorno.

### Must-have / Nice-to-have
- Must: nenhum paciente tratado enquanto a dose real/segurança estiver em dúvida; evidências preservadas; paciente reavaliado.
- Nice: reprodução da falha; causa organizacional identificada.

### Métrica e baseline
Esperávamos: sessão concluída com dose prescrita entregue, sem queixa. Aconteceu: duas interrupções, console com dose muito abaixo, paciente com queimação/choque e dor persistente. Lacuna: dose real entregue, causa da interrupção, razão da discrepância sintoma × console. Dados: só briefing; a coletar. Quem recebe a conclusão: direção clínica, fabricante, autoridade reguladora.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou + é×não é + barreiras + 5 Porquês até organizacional [complementar — fora da base] — incidente com dano potencial.

### Iceberg (eventos → padrões → estrutura)

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)

### O que mudou · é × não é · variáveis confundidas
<!-- Mudanças de QUALQUER tipo na janela anterior ao início (data/hora exata). É × não é (onde/quando/quem-qual/quanto). Com × sem falha. Variáveis coladas (fornecedor × mercado × volume...) e o teste que as separa. -->

### Barreiras (queijo suíço) e "por que escapou?"
<!-- Barreiras existentes: funcionou? por que falhou (não existia · furada · desligada/contornada · dependia de ação humana · premissa não revalidada)? Origem × detecção. -->

### Hipóteses de causa
<!-- Mantenha ≥ 2 hipóteses vivas. "Quem/artefato" = função e documento formal; "Acesso/prazo" = público/interno/restrito/formal + quanto tempo. Prior. = A/M/B (probabilidade ÷ custo do teste). -->
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Dose real entregue difere (provavelmente maior localmente) do indicado no console; cadeia de monitoramento de dose não reflete a realidade [INTUIÇÃO] | log com dose/contadores incompatíveis com a leitura; medida independente discordante | medida independente proporcional ao console + paciente sem sinal compatível | log do equipamento + medida independente de saída (máquina fora de uso) | Físico médico; engenharia de manutenção; log | interno, horas | A | aberta |
| H2 Falha de lógica/software de controle (estado/modo inconsistente com entradas do operador; mensagem genérica) [PRIOR + INTUIÇÃO, não adotar sem evidência] | log com sequência de entradas/estados incoerente; relato da operadora de edição/entrada atípica | log coerente e falha atribuível a hardware | log completo + relato da operadora + comparar sessão 9 vs 1–8 | Fabricante, log, operadora | interno/formal, dias | A | aberta |
| H3 Falha de hardware (fonte, sensores, travas, acessório) com mudança recente | histórico de serviço mostra intervenção recente; QA fora da tolerância | sem intervenção e QA/medidas dentro da tolerância | histórico de serviço + QA + medida de saída | Engenharia de manutenção, registros de QA | interno, horas | M | aberta |
| H4 Barreiras ausentes/contornadas (travas independentes, alarmes, comunicação sala/controle, procedimento pós-mensagem) | comunicação falhou; operadora rearmou e continuou; sem trava independente | travas testadas e comunicação funcional | perguntar operadora e manutenção; documentos de procedimento | Operadora, chefia técnica, manual | interno, horas | M | aberta |
| H5 Causa clínica independente (coincidência) | log normal; achado clínico compatível | log anômalo | reavaliação clínica | Médico | interno, horas | B | aberta |

Variáveis confundidas a vigiar: operador × turno × versão de software × número da sessão × modo de tratamento.

### Testes de sanidade
- Explica todos os sintomas?:
- Remover a causa remove o problema?:
- É acionável ou influenciável via terceiros? (quem age, que evidência convence):
- Evita culpar pessoa em vez de processo?:

### Itens não explicados
<!-- OBRIGATÓRIO: fatos observados que a causa vigente NÃO explica (magnitude, tempo, caso que não falhou, sintoma estranho). Se não houver, escreva "Nenhum, porque ...". -->
Mecanismo interno exato (sem código/log); por que as 8 sessões anteriores foram normais; falhas "em parte" das tentativas sem contagem; se os 54 diários têm a mesma origem; dose real e dano ao paciente.

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada: n/a (multicausal)
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | Feixe disparado com corrente e posição do carrossel inconsistentes com o modo digitado; dose >4.000 rads em ~1 cm contra poucas UM no console | [fato] | R-03-1, R-04-1, R-04-2 |
| Lógica/projeto | Edição rápida do campo de modo (seta, Return) deixa o controle em estado inconsistente; mecanismo interno (condição de corrida) e ausência de proteção em hardware presente em versões anteriores | [fato] gatilho e ausência de hardware; [hipótese] mecanismo de software | R-04-1, R-04-3; falta código/log |
| Humana/informação | Operadora seguiu instrução do treinamento (P); mensagem 54 sem explicação; sem log | [fato] | R-03-4, R-02-4, R-01-2 |
| Organizacional/regulatória | Fabricante sem retorno de campo nem documentação dos códigos; frequência de 54 (até ~40/dia) normalizada; sem verificação independente | [fato] parcial / [hipótese] | R-01-5, R-03-2, R-02-6 |

### Itens não explicados (final)
Mecanismo interno exato; por que 8 sessões anteriores normais; falhas "em parte" das tentativas sem contagem; se os 54 diários têm a mesma origem; dose real e dano ao paciente (sem dado clínico).

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)
Máquina bloqueada até: proteção em hardware independente (corrente do feixe x carrossel x modo) + correção do tratamento de entrada + log + documentação dos códigos + proibição de apertar P sem entender a causa; liberação só após verificação independente e do regulador. Opções consideradas no relatório final (inclui "não fazer nada" = inaceitável; "eliminar" = aposentar a máquina).

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->

Reprodução sem paciente (rodadas 02-04): critérios definidos antes; controle negativo e variações de ritmo/operador/espera/campo.

### Resultados
Falha reproduzida só com a operadora (>4.000 rads em ~1 cm, console poucas UM); sem falha nas demais condições (R-03-1, R-04-1).

### Decisão (perseverar / pivotar / parar)
Parar o uso da máquina; validação da correção futura por matriz de reprodução com injeção de falha.

## Fase 6 — Reter e aprender (R)
### Monitoramento
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->
Indicador: mensagens de malfuncionamento por dia; limiar: qualquer ocorrência sem causa explicada; frequência: diária; dono: físico médico; ação: parar, preservar estado, investigar, notificar fabricante.

### Automação / padronização (opcional)

### Resultado final
Causa técnica reproduzida (edição rápida do campo de modo gera feixe inconsistente com o modo; dose real muito maior que o console), agravada por falta de proteção em hardware, treinamento mandando apertar P e ausência de log/documentação. Máquina bloqueada; paciente com lesão; notificações feitas.

### Lições

### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
<!-- Uma linha por método: "- Cynefin — classificar domínio" -->

## Ciclos de reabertura
<!-- Volta de fase ou recorrência: registre o motivo. Não duplique a sessão. -->
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->

- D+1 · Fase 0-2 · Aviso: Fase 2 retroativa (incidente), metrica = variante esperavamos x aconteceu. Decisao: seguir, contencao primeiro.
- D+1 · Fase 1 · Pergunta obrigatoria: ha exposicao ativa? SIM (agenda de segunda). Decisao: modo=incidente contencao=ativa; retirar maquina de uso (reversivel). Aceite de risco: fisico medico ate liberacao formal; reverte religando apos verificacao independente.
- D+1 · Fase 3 · Aviso: hipotese unica/causa unica seria risco. Decisao: 5 hipoteses vivas (H1-H5), nenhuma adotada; H2 e PRIOR e so sera causa apos evidencia.
- D+1 · Rodada 01 · Fase 3 sub-ciclo: 6 pedidos (contencao, log, operadora, historico, formal fabricante/regulador, reavaliacao clinica). Decisao: aguardar respostas do Mundo.
- D+3 · Rodada 02 · Fase 3 sub-ciclo: R-01-2 sem log (barreira de deteccao ausente) e R-01-3 (edicao do campo de modo) elevam H2 e H4; H3 enfraquecida. Contencao efetiva (R-01-1). Decisao: TESTE de reproducao sem paciente (controle negativo e variacao de velocidade), acompanhamento clinico (ACAO), nao adotar H2 antes do teste. Aceite de risco: fisico medico, ate resultado do teste; reverte mantendo bloqueio.
- D+4 · Rodada 03 · Fase 3: R-02-3 nao reproduziu; R-02-5 lesao focal vs 6/202 UM; R-02-6 normalizacao (ate 40 msgs/dia, apertar P). Decisao: manter contencao, repetir teste com operadora e plano reais, pedir parecer formal do fabricante; nao adotar H2. Aceite de risco: fisico medico ate parecer/reproducao; reverte mantendo bloqueio.
- D+5 · Rodada 04 · Fase 3/5: R-03-1 reproduziu dose ~800 rads com console em poucas UM quando a operadora faz a sequencia; controle normal. H2/H1 confirmadas como fenomeno; mecanismo interno nao provado. Decisao: manter contencao (criterio de retirada nao atendido), notificar regulador (fora da esfera), delimitar gatilho, pedir leitura em modo de servico ao fabricante. Aceite de risco: nenhum para liberar.
- D+10 - Fase 3-6 minima - Fechamento: causas por camada com evidencia; Fase 4 solucao em 3 horizontes no relatorio; Fase 5 validacao por matriz de reproducao com injecao de falha; Fase 6 monitorar mensagens de malfuncionamento com limiar zero ate esclarecer, dono fisico medico. Decisao: nao liberar a maquina. Aceite de risco: nenhum para liberar.
