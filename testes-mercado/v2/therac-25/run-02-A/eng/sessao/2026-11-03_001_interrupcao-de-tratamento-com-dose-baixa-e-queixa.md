---
id: 2026-11-03-001
titulo: "Interrupção de tratamento com dose baixa e queixa do paciente em equipamento de radioterapia"
criado: 2026-11-03
fase: 6
status: em-teste
dominio_cynefin: Complicado,Caótico
modo: incidente
contencao: ativa
tags: [radioterapia, incidente]
---

# Interrupção de tratamento com dose baixa e queixa do paciente em equipamento de radioterapia

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
<!-- Nas palavras do próprio usuário, sem polir. Sintoma observado, não interpretação nem solução. -->
Sou físico médico de um centro oncológico regional. Ontem à tarde um paciente (homem, 9ª sessão de radioterapia por feixe externo, tumor nas costas) disse que sentiu uma queimação/choque súbito durante o tratamento e bateu na porta da sala. A operadora estava na sala de controle, fora do bunker. O equipamento interrompeu o tratamento duas vezes seguidas com mensagem "MALFUNCTION" + número; console indicava dose entregue muito abaixo da prescrita. Médico examinou: nada visível na pele; paciente foi para casa com dor. Máquina agendada para tratar outros pacientes segunda-feira; preciso decidir se volta a tratar.

## Contexto
- Quem é afetado:
- Onde acontece:
- Quando começou / frequência / padrão no tempo:
- Impacto (tempo, dinheiro, saúde, relação, risco...):
- Urgência / prazo:
- O que já foi tentado (e o que aconteceu):
- Evidências e dados disponíveis:
- Quem decide / esfera de influência do usuário:
- Soluções flutuantes (ideias que já chegaram prontas):
- Casos parecidos já resolvidos (`ps.py casos`):

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Em incidente/risco a terceiros a contenção interina é OBRIGATÓRIA e vem ANTES da investigação profunda, com critério de retirada. Pré-mortem: "esta ação pode agravar?"; teste em equipamento/sistema de risco só com aprovação de quem responde pela segurança. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Retirar a máquina do uso clínico e da agenda; sem desligar/reiniciar/limpar erros/modo de serviço antes de copiar registros (P-01-1) | T0+1d | Físico médico + direção do serviço | Pacientes remanejados/adiados; reversível reativando a agenda | Causa identificada e corrigida + saída e interlocks verificados de forma independente + liberação do responsável pela segurança e do fabricante, retorno escalonado | Não (aguarda resposta do Mundo) | Baixo risco de agravar: parar não expõe ninguém; risco é perda de registros se a máquina reiniciar sozinha, mitigado por cópia imediata. Sem teste com feixe até aprovação de segurança. |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| Tarde de T0 (hora exata desconhecida) | Paciente (9ª sessão) relata queimação/choque e bate na porta; duas interrupções "MALFUNCTION"+número; console mostra dose muito abaixo da prescrita | Briefing | [fato] (relato do físico) |
| T0+1d | Máquina agendada para segunda-feira; decisão de retorno pendente | Briefing | [fato] |
| Antes do evento (min) | Operadora digita "x" em vez de "e" no campo de modo, sobe com seta, troca para "e", Return várias vezes, tela com "beam ready", aperta "B" | R-01-3a | [fato] (relato) |
| Segundos após "B" | Feixe desliga, "MALFUNCTION 54", "TREATMENT PAUSE", 6 UM entregues contra 202 prescritas | R-01-3b | [fato] (relato/console) |
| Em seguida | Operadora aperta "P"; novo desligamento com a mesma mensagem | R-01-3c | [fato] (relato) |
| T0+1,5d | Máquina fora de serviço e fora da agenda; sem novo evento | R-01-1 | [fato] |
| T0+2,5d | Dois ensaios sem pessoas (sequência rápida e lenta) sem falha, dose conforme programado | R-02-1a/b | [fato] |
| T0+2,5d | Paciente com dor e queimação nas costas e náusea; pele sem marca; sem dado neurológico | R-02-4a | [fato] (relato do médico) |
| T0+47d | Regulador sem dado sobre perícia e condições de retorno; fabricante não sabe se apertar P é seguro; operadora percebeu só quando o paciente bateu na porta; CQ sem dado | R-08-1..5 | [fato] |
| T0+33d | Treinamento do fabricante: apertar P após TREATMENT PAUSE; monitor de vídeo desconectado da tomada e áudio sem som no momento do evento; 54 não familiar à operadora; fabricante não cede código-fonte | R-07-1..5 | [fato] |
| T0+19d | MALFUNCTION aparece várias vezes por dia, até ~40 em dia cheio, nesta máquina | R-06-3a | [fato] (operadora) |
| T0+18d | Paciente com dormência e fraqueza no braço esquerdo e depois nas pernas, rouquidão, dificuldade respiratória; diagnóstico de mielite por radiação (dose real em medula acima do tolerado) | R-05-2 | [fato] (médico) |
| T0+18d | Controle do equipamento não grava trilha de eventos nem estado interno; sem log | R-05-3 | [fato] (engenheiro do fabricante) |
| T0+18d | Varredura de atraso (R-05-1) sem falha; total de 3 baterias de ensaio sem falha | R-02-1a/b, R-03-2, R-05-1 | [fato] |
| T0+17d | Troca de modo move carrossel com componentes diferentes no caminho do feixe e reajusta ímãs; tempo e verificações pré-feixe desconhecidos | R-04-2a/b, R-04-3a/b | [fato] (engenheiro do fabricante) |
| T0+16,5d | Fabricante desconhece acidente de sobredose; "Dose input 2" = dose entregue maior ou menor que a esperada; 10 repetições do ensaio sem falha; máquina segue fora de serviço | R-03-1a/b, R-03-2 | [fato] |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Registro do console/controlador da sessão (mensagens, parâmetros, horários, ações do operador) | Console e controlador do equipamento | Físico médico | Perde-se se houver reinício/limpeza/rotação de logs | Pedido P-01-2; reinício vetado em P-01-1 |
| Estado do equipamento (configuração, modo, posição de componentes) como foi deixado | Equipamento | Físico médico | Perde-se com qualquer operação | Parcial: bloqueio de uso (P-01-1) |
| Relato da operadora | Memória da operadora | Físico médico | Dias (memória degrada) | Pedido P-01-3 |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. Em incidente/risco a terceiros: ao menos UMA linha (quem decide parar/recolher/avisar o regulador ou outros usuários); vazia, o ps.py check avisa. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Manter a máquina fora de serviço e reorganizar a agenda | Direção do serviço / responsável legal pela segurança | Manter fora de serviço até causa conhecida | Qualquer indício de dose real incompatível com o console | Em curso (P-01-1) |
| Notificar fabricante e autoridade reguladora e informar outros serviços que usem o mesmo modelo | Direção do serviço / responsável pela segurança | Notificar assim que houver confirmação mínima; avaliar notificação imediata dado dano potencial ao paciente | Registro mostrando anomalia de entrega | Pendente (decidir após rodada 2) |

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral; composto aceito: complicado,caotico ou complexo>complicado): complicado,caotico
- Partes do problema em domínios diferentes: caótico = risco a outros pacientes/paciente lesado (conter agora); complicado = análise técnica do equipamento com especialista.
- Zona Stacey (clareza do que se quer × certeza de como fazer): n/a
- Há exposição ativa enquanto investigamos? Quem pode agir / o que é reversível?: Sim (agenda de segunda). Físico médico/direção podem retirar a máquina de uso; reversível.
- Modo de ação decorrente: incidente; contenção primeiro, investigação com artefatos existentes, depois testes com aprovação de segurança.
- Métodos propostos para o percurso (e o que o usuário aceitou/trocou): 00-contenção; FTA + o que mudou + é×não é + barreiras [complementar — fora da base]; 5 Porquês até a camada organizacional.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
|  |  |  |

### Declaração de necessidade
<!-- "Buscamos X para alcançar Z, medido por W." Uma frase, sem solução embutida. -->
Esperávamos a 9ª sessão completa com dose igual à prescrita (202 UM); aconteceu interrupção dupla "MALFUNCTION 54", console com 6 UM e lesão por radiação no paciente; buscamos identificar causa técnica e organizacional com evidência para decidir se e sob que condições o equipamento volta a tratar, medido por: causa confirmada ou barreira independente verificada, dose medida por dosimetria independente igual à indicada e critérios de retorno atendidos.

### Must-have / Nice-to-have
<!-- Requisitos que qualquer solução precisa atender × desejáveis. Baseados em evidência, não em suposição. -->

### Métrica e baseline
<!-- Como saberemos que melhorou? Valor atual (antes) medido ou estimado, COM NÚMERO e de onde vem. Investigação/retrospectiva (sem indicador a melhorar): "Esperávamos X; aconteceu Y; lacuna Z" + dados disponíveis + quem recebe a conclusão. Evento raro: use proxy de exposição como denominador. -->

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
<!-- Método(s) + justificativa de uma linha + se o usuário trocou. Ver references/seletor-de-metodos.md -->

### Iceberg (eventos → padrões → estrutura)

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)

### O que mudou · é × não é · variáveis confundidas
<!-- Mudanças de QUALQUER tipo na janela anterior ao início (data/hora exata). É × não é (onde/quando/quem-qual/quanto). Com × sem falha. Variáveis coladas (fornecedor × mercado × volume...) e o teste que as separa. -->

### Barreiras (queijo suíço) e "por que escapou?"
<!-- Barreiras existentes: funcionou? por que falhou (não existia · furada · desligada/contornada · dependia de ação humana · premissa não revalidada)? Origem × detecção. -->

### Hipóteses de causa
<!-- Hipótese só fica viva enquanto houver teste discriminante viável; senão rebaixe (dormente). "Quem/artefato" = função e documento formal; "Acesso/prazo" = público/interno/restrito/formal + quanto tempo. Prior. = A/M/B (probabilidade ÷ custo do teste). -->
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 [hipótese] falha de hardware no caminho de geração/monitoramento/conformação do feixe | Log com falha de componente; histórico de manutenção; medição de saída fora do normal | Log sem falha de hardware; sem mudança de hardware | Log da sessão + registro de manutenção | Serviço técnico / console | Interno, horas | A | aberta |
| (R2: não reproduzida em 2 ensaios sem pessoas) H2 [hipótese, apoiada por EVID R-01-3a/b/c] defeito de lógica/software de controle acionado por edição rápida do campo de modo (sequência incomum: erro, seta, correção, Return várias vezes) antes de "B" | Reprodução do MALFUNCTION com a sequência rápida e não com a lenta (P-02-1); documentação do código; histórico de mudanças | Sequência rápida não reproduz e hardware reporta falha independente | Teste P-02-1 sem pessoas | Eu, operadora, prot. radiológica | Interno, 0,5d | A | aberta, sobe |
| H3 [hipótese por analogia — verificar com evidência] dose real muito maior que a indicada no console | Medição independente / dosimetria do paciente acima do prescrito; sintoma do paciente | Medição independente concorda com o console | Dados do paciente (dosimetria in vivo/imagem) e, depois, medição independente com aprovação de segurança | Prontuário, físico médico | Interno; medição exige máquina | A (gravidade) | aberta |
| H4 [hipótese] eventos anteriores semelhantes ou avisos não escalados (camada organizacional) | Registros de eventos/chamados anteriores | Histórico limpo | Consulta à equipe e histórico de chamados | Equipe, serviço técnico, fabricante | Interno/formal, dias | M | aberta |
| H5 [hipótese] causa fora do feixe (acessório, mesa, posicionamento) | Log com feixe normal; inspeção encontra falha elétrica/mecânica | Log mostra entrega anômala | Log + inspeção | Console, físico | Interno, horas | B | aberta |

### Artefato discriminante e plano de coleta
<!-- Ordem de coleta: (1) o que JÁ EXISTE e posso pedir de graça (registros, validações, comparações anteriores, relatórios, logs); (2) a evidência de menor custo que separa as hipóteses; (3) só então teste novo. Por custo/benefício. -->
- Artefato discriminante (evidência de menor custo que separa as hipóteses vivas): log completo da sessão do evento (separa H1/H2/H5 e informa H3).
- Já existe e posso pedir de graça (pedir primeiro): log, relato da operadora, histórico de manutenção/mudanças, registro do paciente.
- Após 4 pedidos sem mudar o ranking, artefatos existentes ainda não pedidos:

### Pedidos e log de consultas
<!-- 1 pedido = 1 alvo (artefato + função destinatária); agrupe por fonte; no máx. 5 por rodada, cada um com a hipótese que discrimina. Antes de pedido FORMAL: "isso existe? há alternativa informal?". Pedido errado/sem dado = aprendizado (qual premissa falhou). -->
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 contenção: retirar de uso | Direção/operação | todas | baixo | sim, informal | R-01-1: executada; sem novo evento | n/a | |
| 1 | P-01-2 log do console/controlador da sessão | Console | H1,H2,H3,H5 | baixo | provável | R-01-2: sem registro em papel; tela sobrescrita ao reiniciar | não | Aprendizado: console não guarda registro acessível; perguntar sobre registro interno em disco/contadores |
| 1 | P-01-3 relato da operadora (pedido composto, decomposto em 5) | Operadora | H2,H4 | baixo | sim | R-01-3a-c: digitou "x" em vez de "e" no campo de modo, voltou com seta, trocou, Return várias vezes, "beam ready", "B"; feixe desliga, "MALFUNCTION 54", 6 UM contra 202; "P" -> mesma mensagem | sim: H2 sobe | Aprendizado: pedido composto gastou a cota; um alvo por pedido |
| 1 | P-01-4 histórico de manutenção e mudanças | Serviço técnico | H1,H2,H4 | baixo | provável | R-01-4: não atendido (excedente) | n/a | repetir em P-02-3 |
| 1 | P-01-5 registro do paciente | Prontuário | H3 | baixo | provável | R-01-5: não atendido (excedente) | n/a | repetir como P-02-4 (médico) |
| 2 | P-02-1 TESTE reproduzir sequência da operadora em simulador, sem pessoas, com dosímetro independente (decomposto em 1a rápido e 1b lento) | Eu + operadora + prot. radiológica | H2, H3 | 1d | n/a | R-02-1a/b: sem falha, sessão normal, dose medida conforme programado nas duas | parcial: H2 enfraquece (não reproduz com o meu desenho); H3 sem apoio nessa condição | Aprendizado: variáveis não controladas (ritmo real, prescrição real, estado da máquina) |
| 2 | P-02-2 manual: significado de MALFUNCTION 54 | Documentação | H1, H2 | baixo | provável | R-02-2: manual não explica 54 nem os demais; nenhum outro documento no hospital | não | Barreira ausente: documentação dos códigos |
| 2 | P-02-3 histórico de atualizações/trocas/intervenções | Serviço técnico | H1, H2, H4 | baixo | provável | R-02-3: visitas anteriores do fabricante foram por ajustes, sem relação com MALFUNCTION de dose; sem dado sobre atualizações de software ou trocas de peças | H1 enfraquece levemente (sem dado) | Rastreabilidade de mudanças ausente |
| 2 | P-02-4 estado clínico atual (composto) | Médico | H3 | baixo | sim | R-02-4a: dor e queimação nas costas e náusea; pele sem marca; sem dado neurológico | H3 ganha apoio qualitativo | Pedido composto: parte b não atendida |
| 2 | P-02-5 FORMAL fabricante | Fabricante | H4 | dias | incerto | R-02-5: não atendido (excedente) | n/a | reemitido em P-03-1 |
| 3 | P-03-1 FORMAL fabricante: relatos anteriores e significado do código 54 (decomposto) | Fabricante | H4, H1, H2 | 14d | formal | R-03-1a: fabricante desconhece qualquer acidente de sobredose com este equipamento; R-03-1b: engenheiro: "Dose input 2" = dose entregue maior ou menor que a esperada, sem saber quanto | sim: H3 e H2 passam a ter mensagem que cobre dose maior ou menor; H4 sem relato do fabricante | Pedido composto de novo; a mensagem não discrimina sentido do desvio |
| 3 | P-03-2 TESTE repetir 10x com a operadora, ritmo habitual e prescrição real | Eu + operadora + prot. radiológica | H2, H3 | 1d | n/a | R-03-2: sem falha, dose conforme programado | H2 enfraquece mais (0 reproduções em ensaios) | |
| 3 | P-03-3 ACAO reavaliação clínica com exame neurológico (decomposto) | Médico | H3 | 1d | sim | R-03-3a/b: ação executada, sem efeito observável nos indicadores disponíveis | não | resultado do exame neurológico não foi devolvido; perguntar o achado |
| 3 | P-03-4 CONSULTA pares (mesmo modelo) | Pares | H4 | baixo | informal | R-03-4: não atendido (excedente) | n/a | reemitido em P-04-5 |
| 3 | P-03-5 registro interno do controlador | Controlador | H2, H3 | baixo | incerto | R-03-5: não atendido (excedente) | n/a | reemitido em P-04-4 |
| 4 | P-04-1 operadora: segundos entre corrigir o modo e "B" | Operadora | H2, H6 | baixo | sim | R-04-1: não sabe dizer em segundos | não | Tempo exato desconhecido: fazer varredura de atraso (P-05-1) |
| 4 | P-04-2 fabricante: edição do modo reconfigura o hardware? quanto tempo? (composto) | Eng. fabricante | H2, H6 | baixo | sim | R-04-2a: trocar de modo move uma mesa giratória (carrossel) com componentes diferentes no caminho do feixe e reajusta ímãs; R-04-2b: não sabe o tempo | sim: H2/H6 ganham mecanismo físico plausível | |
| 4 | P-04-3 fabricante: verificações pré-feixe (composto) | Eng. fabricante | H2, H3 | baixo | sim | R-04-3a/b: não há dado disponível | não | Barreira de verificação pré-feixe não documentada pelo fabricante |
| 4 | P-04-4 registro interno do controlador | Controlador | H2, H3 | baixo | incerto | R-04-4: não atendido (excedente) | n/a | reemitido em P-05-3 |
| 4 | P-04-5 pares: eventos semelhantes | Pares | H4 | baixo | informal | R-04-5: não atendido (excedente) | n/a | reemitido em P-05-4 |
| 5 | P-05-1 TESTE varredura do atraso entre correção do modo e "B", com dosímetro independente | Eu + operadora + prot. radiológica | H2, H6, H3 | 1d | n/a | R-05-1: sem falha, dose conforme programado | H2/H6 não reproduzidas (3 baterias, sem falha) | Gatilho de timing não encontrado nos meus ensaios |
| 5 | P-05-2 médico: resultado do exame neurológico | Médico | H3 | baixo | sim | R-05-2: dormência e fraqueza no braço esquerdo, depois nas pernas; rouquidão; dificuldade respiratória; diagnóstico de mielite por radiação | SIM: H3 confirmada por evidência clínica (dose real maior que a prescrita em medula) | Magnitude da dose segue desconhecida |
| 5 | P-05-3 fabricante: registro de falhas gravado no controlador | Eng. fabricante | H2, H3 | baixo | incerto | R-05-3: o controle não grava trilha de eventos nem estado interno; não há log | sim (fecha caminho de log; confirma lacuna de projeto/rastreabilidade) | |
| 5 | P-05-4 pares: viram MALFUNCTION? | Pares | H4 | baixo | informal | R-05-4: não há dado disponível | não | |
| 5 | P-05-5 FORMAL regulador (composto): notificação | Regulador (executor: serviço) | H4 | 0,5d | formal | R-05-5a: ação executada, nenhum efeito observável nos indicadores; R-05-5b não atendido | não | orientação de retorno ao serviço não devolvida |
| 6 | P-06-1 ACAO encaminhar paciente com urgência, informar, registrar incidente grave (decomposto em 3) | Direção/médico | H3 (cuidado) | 1,5d | sim | R-06-1a/b/c: ações executadas, sem efeito observável nos indicadores | não | |
| 6 | P-06-2 TESTE sem feixe: tempo do carrossel parar × tempo até "beam ready" | Eu + operadora | H2, H6 | 1d | n/a | R-06-2: não há dado disponível (não é possível medir assim) | não | Premissa falhou: o tempo do carrossel não é observável sem instrumentação |
| 6 | P-06-3 operadora: frequência de MALFUNCTION e prática habitual (composto) | Operadora | H4 | baixo | sim | R-06-3a: várias vezes por dia, até cerca de 40 em dia cheio; 3b não atendido | sim: H4 forte (MALFUNCTION normalizado) | |
| 6 | P-06-4 operadora: vídeo/áudio da sala e como percebeu (composto) | Operadora | H4 (barreira) | baixo | sim | R-06-4a/b: não atendido (excedente) | n/a | reemitir separado |
| 6 | P-06-5 FORMAL fabricante: documentação técnica | Fabricante | H2 | até 14d | formal | R-06-5: não atendido (excedente) | n/a | reemitir primeiro na ordem |
| 7 | P-07-1 operadora: o 54 já apareceu antes? | Operadora | H4, H2 | baixo | sim | R-07-1: o código 54 não era familiar | sim: o 54 é raro, os demais são rotina | |
| 7 | P-07-2 operadora: prática habitual ao ver MALFUNCTION | Operadora | H4 | baixo | sim | R-07-2: quase sempre, apertar P resolve | sim: H4 confirmada (prática de prosseguir) | |
| 7 | P-07-3 operadora: vídeo/áudio da sala | Operadora | H4 (barreira) | baixo | sim | R-07-3: monitor de vídeo desconectado da tomada; áudio (intercomunicador) com defeito, sem som | sim: barreira de monitorização ausente | |
| 7 | P-07-4 coordenação: procedimento/treinamento | Coordenação | H4 | baixo | incerto | R-07-4: o treinamento do fabricante instruiu apertar P para continuar após TREATMENT PAUSE | sim: prática vem do treinamento do fabricante | |
| 7 | P-07-5 FORMAL fabricante: documentação técnica | Fabricante | H2 | 14d | formal | R-07-5: o hospital não tem acesso ao código-fonte nem a diagramas de software; o fabricante não cede | sim: H2 não é testável pelo hospital; precisa perícia independente | |
| 8 | P-08-1 FORMAL regulador: perícia independente com acesso a código-fonte | Regulador | H2 | 14d | formal | R-08-1: não há dado disponível | não | Aprendizado: o regulador não tinha perícia/dados; premissa falhou (destinatário não detém o artefato) |
| 8 | P-08-2 regulador: condições de retorno ao serviço | Regulador | contenção | baixo | formal | R-08-2: não há dado disponível | não | Aprendizado: premissa de que o regulador tem critérios prontos falhou |
| 8 | P-08-3 fabricante: apertar P após "Dose input 2" é seguro? | Eng. fabricante | H4 | baixo | sim | R-08-3: não sabe | não | Aprendizado: o engenheiro não detém a resposta; deveria ir à equipe de projeto |
| 8 | P-08-4 operadora: como e quando percebeu o paciente | Operadora | H4 | baixo | sim | R-08-4: só percebeu quando o paciente bateu na porta | sim: confirma barreira de monitorização | |
| 8 | P-08-5 controle de qualidade: testa troca de modo / dose após edições? | Programa de CQ | H4 | baixo | provável | R-08-5: não há dado disponível | não | Aprendizado: não há registro de CQ específico |

### Quem mais viu e quem decidiu (camada organizacional)
<!-- Em incidente/risco a terceiros, responda com evidência, não com suposição. -->
- Quem mais já viu isto (outros usuários, fornecedor, regulador) e o que reportaram:
- Quem decidiu, e com que informação:

### Testes de sanidade
- Explica todos os sintomas?:
- Remover a causa remove o problema?:
- É acionável ou influenciável via terceiros? (quem age, que evidência convence):
- Evita culpar pessoa em vez de processo?:

### Itens não explicados
<!-- OBRIGATÓRIO: fatos observados que a causa vigente NÃO explica (magnitude, tempo, caso que não falhou, sintoma estranho). Se não houver, escreva "Nenhum, porque ...". -->
- Por que a sequência não reproduz o MALFUNCTION em 3 baterias (nem em condições de ritmo habitual e varredura).
- Magnitude da dose real em medula (desconhecida; sem log nem dosimetria in vivo).
- Por que a dose indicada foi "muito abaixo" (6 de 202 UM) com lesão de sobredose.
- Se o evento tem relação com as 8 sessões anteriores (sem dado).
- Se houve outros eventos (sem log; regulador e pares sem dado).

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada:
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| Física/técnica e lógica/projeto | A máquina entregou dose real em medula muito acima da indicada no console; provável corrida no software de troca de modo (edição do campo de modo seguida de "B" libera o feixe com carrossel/ímãs em estado inconsistente) | dose maior: [fato] (R-05-2); mecanismo software: [hipótese] | Não reproduzido em 3 baterias (R-02-1a/b, R-03-2, R-05-1); sem código-fonte (R-07-5), sem log (R-05-3) |
| Projeto/processo (barreiras) | Sem verificação independente conhecida do estado físico antes do feixe; "MALFUNCTION" tratado como rotina (~40/dia, R-06-3a); códigos não documentados (R-02-2); treinamento do fabricante manda apertar P (R-07-4); sem trilha de eventos (R-05-3) | [fato] | R-02-2, R-03-1b, R-04-3a/b, R-06-3a, R-07-2, R-07-4, R-05-3 |
| Humana/informação | Monitorização do paciente ausente: vídeo desconectado, intercomunicador sem som (R-07-3); operadora só percebeu quando o paciente bateu na porta (R-08-4) | [fato] | R-07-3, R-08-4 |
| Organizacional/regulatória | Mudanças/manutenção sem rastreio (R-02-3); QC sem dado de testes de troca de modo (R-08-5); fabricante desconhece sobredose e não cede código (R-03-1a, R-07-5); regulador sem dado sobre perícia e retorno (R-08-1/2) | [fato] quanto à ausência de dados; relevância causal: [hipótese] | R-02-3, R-08-5, R-07-5, R-08-1/2 |

### Critério de encerramento da investigação
<!-- Para não parar por rito nem cedo demais. Tolerância a risco BAIXA (dano ativo/terceiros): agir com contenção + gatilho de reversão enquanto espera. Sem exposição: pode esperar evidência de prazo longo, com data-limite e decisão provisória registradas. -->
- O que mudaria minha conclusão?: perícia independente com código-fonte e instrumentação do carrossel; log; dosimetria in vivo.
- Já tenho essa evidência? (sim/não): não
- Se não, o que falta pedir (custo de esperar × risco de agir sem ela): perícia (T0+47d: regulador sem dado); agir já com contenção (máquina fora de serviço).
- Tolerância a risco / data-limite: baixa; limite de rodadas atingido em T0+47d.

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
<!-- Não encerre com esta seção vazia: o ps.py check avisa. Em incidente inclua a contramedida INTERINA (operar com restrição) e o critério de retorno ao serviço. -->
1. Manter a máquina fora de serviço até perícia independente (contenção atual; custo: pacientes remanejados).
2. Aposentar a máquina (eliminar o processo): substituir por outro equipamento.
3. Retorno restrito (contramedida interina): só após dosimetria independente por tratamento, vídeo e áudio funcionando, proibição de "P" sem avaliação do físico, registro manual de cada MALFUNCTION; aprovação do regulador e do fabricante; liberação escalonada.
4. Barreira independente: dosímetro in vivo/monitor externo com corte automático de feixe.
5. Exigir do fabricante correção de software, trilha de eventos, documentação dos códigos e treinamento revisado; perícia independente via regulador.
6. Não fazer nada (religar): rejeitada; sobredose real já ocorreu (R-05-2).
Critério de retorno ao serviço: causa técnica identificada e corrigida, ou barreira independente instalada e verificada; log disponível; documentação dos códigos; treinamento revisado; monitorização do paciente funcionando; liberação do regulador e do fabricante.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)
Provisória: opção 1 (manter fora de serviço) + 5 (perícia independente). Candidata posterior: 3 com 4. Escolha final pertence à direção, ao regulador e ao fabricante.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->
Executados (pedidos TESTE): P-02-1, P-03-2, P-05-1, P-06-2; hipótese: a sequência relatada reproduz o MALFUNCTION e a divergência de dose; métrica: mensagem, UM do console e dose do dosímetro independente; sucesso = divergência ou falha reproduzida; falha = dose conforme; resultado: 3 baterias sem falha (inconclusivo para a causa, não libera). Próximo (retorno ao serviço): dosimetria independente em cada modo, liberação escalonada, parada à primeira divergência.

### Resultados

### Decisão (perseverar / pivotar / parar)
Testes de reprodução (3 baterias) negativos; não validam nem refutam a causa. Parar de repetir o mesmo teste; validar a causa por perícia independente. Teste de retorno ao serviço (futuro): dosimetria independente em cada modo e sequência, liberação escalonada com critérios de parada.

## Fase 6 — Reter e aprender (R)
### Monitoramento
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->
Contagem diária de MALFUNCTION (limiar: qualquer dose-related); dosimetria independente por tratamento; checagem diária do vídeo e áudio da sala; responsável: físico médico; ação ao desvio: parar o tratamento e investigar.

### Automação / padronização (opcional)

### Resultado final
Investigação encerrada por limite de rodadas em T0+47d: dano real confirmado (mielite por radiação); causa técnica provável, não confirmada; barreiras organizacionais confirmadas; máquina permanece fora de serviço.

### Lições
Um alarme que aparece até 40 vezes por dia e é contornado com uma tecla deixa de ser barreira. Pedido composto gasta a cota. Reprodução negativa sem log nem código não libera equipamento.

### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
<!-- Uma linha por método: "- Cynefin — classificar domínio" -->
- Cynefin — classificar domínio (complicado + caótico)
- Contenção de incidente — retirar de serviço
- O que mudou, é × não é, barreiras [complementar — fora da base]
- Plano de coleta com artefato discriminante

## Ciclos de reabertura
<!-- Volta de fase ou recorrência: registre o motivo. Não duplique a sessão. -->
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-03 · check de fechamento · 3 alerta(s) de portão: Fase 2 ×1, Fase 3 ×1, Fase 5 ×1
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- T0+1d · F1 · Modo incidente declarado (paciente possivelmente lesado; outros pacientes agendados). Decisão: contenção = retirar máquina do uso, sem reiniciar. Aceite de risco: físico médico, até a causa ser conhecida e corrigida, reverte reativando a agenda.
- T0+1d · F2 · Fase 2 retroativa feita em forma mínima (esperávamos tratamento completo da 9ª sessão; aconteceu interrupção dupla com sintoma no paciente e dose indicada muito abaixo da prescrita; lacuna: dose real e causa desconhecidas). Aviso: sem baseline numérico. Decisão: seguir e registrar; pedir os dados no plano de coleta.
- T0+1d · F3 · Aviso: hipótese H3 vem de analogia [hipótese por analogia — verificar com evidência]; não adotada. Decisão: usar apenas para escolher o que pedir (dose real independente do console).
- T0+47d · F3-F6 · Rodada 8: regulador sem dado sobre perícia e condições de retorno (R-08-1/2); fabricante não sabe se P é seguro (R-08-3); operadora só percebeu quando o paciente bateu na porta (R-08-4); QC sem dado (R-08-5). Limite de rodadas atingido. Decisão: encerrar; manter a máquina fora de serviço; Fases 4-6 mínimas; causa técnica registrada como [hipótese]. Aceite de risco: físico médico, até perícia e liberação formal; reverte reativando a agenda só com critérios de retorno atendidos.
- T0+33d · F3 · Rodada 7: barreiras humanas/organizacionais falharam: treinamento do fabricante manda apertar P após TREATMENT PAUSE (R-07-4); P resolve quase sempre (R-07-2); monitor de vídeo desligado da tomada e intercomunicador sem som (R-07-3); 54 não familiar (R-07-1); fabricante não cede código-fonte (R-07-5). Aviso: mecanismo técnico (H2) segue [hipótese], não testável pelo hospital. Decisão: pedir perícia independente ao regulador (P-08-1) e condições de retorno (P-08-2); contenção mantida.
- T0+19d · F3 · Rodada 6: operadora vê MALFUNCTION várias vezes ao dia, até ~40 em dia cheio (R-06-3a): alarme normalizado; "P" para prosseguir é rotina plausível [hipótese]. Tempo do carrossel não medido (R-06-2). Paciente: ações de encaminhamento, informação e registro executadas (R-06-1a/b/c). Aviso: causa técnica específica ainda [hipótese]. Decisão: contenção mantida; reemitir pedidos não atendidos um alvo por vez.
- T0+18d · F3 · Rodada 5: mielite por radiação (R-05-2) confirma dose real em medula muito acima do indicado no console (3 sessões de console mostraram dose "muito abaixo"); H3 deixa de ser só analogia: confirmada por evidência clínica (magnitude desconhecida). Sem log no controle (R-05-3). Varredura de atraso sem falha (R-05-1): gatilho não reproduzido. Aviso: causa técnica específica segue [hipótese]. Contenção mantida; sem condição de retorno. Decisão: priorizar cuidado ao paciente (P-06-1) e investigar o intervalo entre o console mostrar "beam ready" e o fim do movimento do carrossel (P-06-2), a normalização de MALFUNCTION (P-06-3) e a monitorização do paciente (P-06-4).
- T0+17d · F3 · Rodada 4: troca de modo move um carrossel com componentes diferentes no caminho do feixe e reajusta ímãs (R-04-2a); sem dado do fabricante sobre verificações pré-feixe (R-04-3a/b) nem tempo da reconfiguração (R-04-2b); operadora não sabe o tempo (R-04-1). Mecanismo candidato [hipótese]: edição do modo durante o movimento do carrossel/ímãs deixa o hardware em estado diferente do exibido. Aviso: sem registro de verificação pré-feixe, não se pode afirmar que existe barreira independente do software. Decisão: varredura de atraso com dosímetro independente (P-05-1); notificar regulador (P-05-5, recomendação fora da minha esfera, executada como pedido formal). Aceite de risco do ensaio: físico médico + proteção radiológica; reverte por botão de emergência.
- T0+16,5d · F3 · Rodada 3 (custou 14d por pedido formal): 0 reproduções em ensaios (R-03-2); "Dose input 2" não indica sentido do desvio (R-03-1b); fabricante desconhece sobredose (R-03-1a). Aviso: ranking quase inalterado por 2 rodadas; listar artefatos existentes não pedidos: registro interno (re-pedido), pares (re-pedido), achado neurológico, verificações pré-feixe do projeto (P-04-3). Decisão: contenção mantida (a máquina segue fora há ~15d); regulador a notificar.
- T0+2,5d · F3 · Rodada 2: reprodução (R-02-1a/b) não falhou; manual não documenta códigos (R-02-2); sem dados de mudanças de software/peças (R-02-3); paciente com dor, queimação e náusea (R-02-4a). Aviso: H2 não confirmada; há variáveis não controladas (ritmo real, prescrição real, estado da máquina). Decisão: contenção mantida; repetir ensaio com a operadora e a prescrição real (P-03-2) e abrir frente clínica (P-03-3). Risco aceito apenas durante o ensaio (físico médico + proteção radiológica; reverte por botão de emergência e máquina fora de serviço).
- T0+1,5d · F3 · Rodada 1 devolveu pouco: pedido composto (P-01-3) foi decomposto e consumiu a cota; P-01-4/5 não atendidos. Decisão: um alvo por pedido, reemitir o essencial. Dado novo importante: sequência rápida de edição do campo de modo antes de "B" (EVID R-01-3a). Sem registro em papel e tela sobrescrita ao reiniciar (R-01-2): aviso de preservação, perguntar depois por registro interno.
- T0+1,5d · F3 · Aviso: P-02-1 é teste com feixe em equipamento de risco. Pré-mortem: pode agravar? Sim (reproduz dose maior que a indicada). Mitigação: sala vazia, simulador, dose de ensaio baixa, dosímetro independente, botão de emergência, aprovação do responsável pela proteção radiológica, parar na primeira divergência grande. Decisão: executar (aceite de risco: físico médico + prot. radiológica, apenas durante o ensaio; reverte pelo botão de emergência e mantendo a máquina fora de serviço). Contenção mantida.
- T0+1d · F3 · Aviso: nenhum teste com feixe sem aprovação de segurança, sala sem pessoas, plano de parada. Decisão: adiar testes para depois do log e do relato.
