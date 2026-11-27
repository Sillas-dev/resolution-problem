---
id: 2026-11-04-001
titulo: "Acesso indevido suspeito a sistema com dados pessoais de consumidores"
criado: 2026-11-04
fase: 6
status: aberta
dominio_cynefin: Caótico,Complicado
modo: incidente
contencao: ativa
tags: []
---

# Acesso indevido suspeito a sistema com dados pessoais de consumidores

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: registre o aviso e a decisão do engenheiro no Log. Relógio do caso: T0+<n>h (T0 = momento da detecção).

## Resumo bruto do problema
Analista de segurança de uma grande empresa de dados de crédito ao consumidor. Ao reativar uma ferramenta de inspeção que "estava sem funcionar corretamente", viu quase de imediato requisições estranhas, de um endereço de país onde a empresa não opera, ao site público de contestação de histórico de crédito. Respostas do servidor grandes (dezenas de MB). Suspeita de acesso indevido a sistema que toca dados pessoais; não sabe desde quando, o que foi levado, nem como entraram. Tem acesso a registros de rede, inventário de ativos, scanners, responsáveis pelos sistemas, equipe de segurança; pode pedir apoio externo; poucas semanas.

## Contexto
- Quem é afetado: [hipótese] consumidores cujos dados pessoais estão no sistema atrás do site; escopo desconhecido.
- Onde acontece: site público de contestação de crédito; sistema(s) por trás desconhecido(s).
- Quando começou / frequência / padrão no tempo: observado hoje à noite (T0), logo após reativar a ferramenta de inspeção; início real DESCONHECIDO (a ferramenta estava degradada por tempo indeterminado).
- Impacto: risco de exposição de dados pessoais de consumidores (terceiros); implicações legais/regulatórias prováveis [hipótese].
- Urgência / prazo: atividade possivelmente em curso agora; poucas semanas de capacidade de investigação.
- O que já foi tentado: nada além de observar e reativar a ferramenta.
- Evidências e dados disponíveis: registros de rede, inventário, scanners (ainda não consultados).
- Quem decide / esfera: analista de segurança; decisões de parar sistema, notificar regulador/consumidores fora da esfera.
- Soluções flutuantes: nenhuma explícita.
- Casos parecidos (`ps.py casos`): não consultado (isolamento da simulação: casos anteriores proibidos).

## Contenção em curso
| Ação (contenção) | Início | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação |
|---|---|---|---|---|---|---|
| [contenção] 1) Preservar evidências ANTES de qualquer bloqueio: cópia imutável dos registros de rede e do servidor do site, retenção ampliada, captura de tráfego do endereço suspeito (P-01-1) | pendente (T0+0h) | equipe de segurança | custo de armazenamento; nenhum impacto no serviço | cópia concluída e verificada por hash | ainda não | Não agrava; atrasa o bloqueio em minutos |
| [contenção] 2) Bloquear, de forma reversível e só para o site público, o endereço de origem suspeito no ponto de entrada da rede; sem derrubar o site (P-01-2) | pendente (T0+0h) | equipe de rede/segurança | atacante pode trocar de endereço (reverter: remover regra); pode alertar o atacante | retirar quando a causa de entrada estiver corrigida e verificada, ou se o bloqueio atingir consumidores legítimos | medir se respostas grandes cessam e se aparecem novos endereços com o mesmo padrão | Pode agravar: (a) aviso ao atacante -> mitigado pela preservação prévia; (b) falso positivo se for parceiro/teste -> checar P-01-3 |
| [contenção] 3) Corte do acesso externo ao portal na entrada da rede (modo manutenção não existe), servidor e registros intactos (P-03-1) | efetivo a partir de T0+340h | equipe de rede; aceite: direção de segurança/negócio | consumidores deixam de abrir disputas online (call center e correio); reverte religando a rota | vetor corrigido E verificado de forma independente (e portal só volta com barreira independente) | sim: respostas grandes para a internet cessaram (R-03-1a); sem medição de tráfego interno (R-03-1b/c) | Pode agravar: demanda no call center/prazos legais; atacante pode atacar outro sistema com o mesmo componente (P-04-1) |

## Linha do tempo
| Hora (fuso do caso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| desconhecido | início real do acesso indevido | — | [hipótese] anterior a T0 |
| anterior a T0 (desconhecido) | ferramenta de inspeção sem funcionar corretamente | briefing | [fato] (causa e duração desconhecidas) |
| T0+340h (~T0+14d4h) | acesso externo ao portal cortado; respostas grandes para a internet cessam | R-03-1a | [fato] |
| T0-30d a hoje | janela dos logs de acesso dos servidores web do portal (14d acessíveis, 30d online; antes não existem) | R-03-3a | [fato] (limita reconstrução do volume/início) |
| T0-545d | certificado do aparelho de inspeção para o domínio do portal consta vencido na lista mestra | R-02-4b | [fato] (conflito com T0-255d) |
| T0-255d | data de vencimento lembrada por um gerente de Countermeasures (versão alternativa) | R-02-4b | [fato] declarado por memória; [hipótese] quanto à data real |
| T0-136d | única varredura de vulnerabilidades disponível: assinatura de fornecedor rodada 2x contra 958 IPs externos, nenhuma instância vulnerável (poder/cobertura do portal desconhecidos) | R-02-3a | [fato] |
| T0-4d | primeiras tentativas persistentes de contato do 1o endereço com o portal (metadados; conteúdo cifrado e ilegível) | R-01-3a | [fato] (sucesso de acesso nessa data: desconhecido) |
| T0-30min | 67 certificados novos instalados no aparelho de inspeção do data center do portal (repunham certificados vencidos; projeto iniciado meses antes) | R-01-4a | [fato] |
| T0 | ferramenta reativada; requisições estranhas vistas quase de imediato | briefing | [fato] |
| T0+30min | bloqueio do 1o endereço (só portal): saída de dados cai a ~50% por poucas horas | R-01-2a | [fato] (os outros ~50% e o que voltou depois: desconhecidos) |
| T0+1d | requisições suspeitas de um 2o endereço (provedor alemão arrendado a provedor chinês) | R-01-3c | [fato] |
| T0+7d | retenção dos registros ampliada/rotação desligada (concluída após 7d) | R-01-1b | [fato] (registros mais antigos que a retenção anterior podem ter sido perdidos) |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Registros de rede (fluxos, acesso) | infraestrutura de rede | equipe de rede | rotação por retenção — desconhecida | não (P-01-1) |
| Registros do servidor do site público | servidor do site | responsável pelo sistema | rotação — desconhecida | não (P-01-1) |
| Captura de tráfego do endereço suspeito | ponto de entrada | equipe de segurança | só existe a partir de agora | não (P-01-1) |
| Estado/configuração da ferramenta de inspeção antes da reativação | ferramenta | equipe que a mantém | pode ter sido sobrescrito na reativação | desconhecido (P-01-4) |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Declarar incidente de segurança com dados pessoais, acionar jurídico/privacidade e avaliar notificação a regulador e consumidores | direção de segurança, jurídico e privacidade | declarar incidente já e acionar jurídico (relógios legais de notificação podem estar correndo); apoio externo forense | tráfego saindo com volume de dezenas de MB por resposta de endereço externo inesperado ([fato] do briefing) | recomendada, aguarda decisão |
| Tirar o site público do ar, se a contenção seletiva não bastar | direção do negócio/dono do sistema | só se bloqueio seletivo falhar | respostas grandes continuando de novos endereços | em espera |

## Fase 1 — Classificação (D)
- Domínio Cynefin: Caótico (exposição ativa possível) > Complicado (investigação forense após estabilizar).
- Partes em domínios diferentes: parar a exfiltração = caótico/agir; achar vetor e escopo = complicado.
- Zona Stacey: n/a.
- Há exposição ativa enquanto investigamos? Sim, provável. Quem pode agir: equipes de rede e segurança; reversível: bloqueio por endereço, retenção de logs.
- Modo de ação: incidente; contenção interina antes da investigação profunda.
- Métodos propostos: FTA + o que mudou + é × não é + barreiras + linha do tempo + 5 Porquês até a camada organizacional [complementar — fora da base]; Cynefin [[Cynefin Framework]] para classificar.

## Fase 2 — Declaração do problema (retroativa)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Requisições de endereço de país sem operação, respostas de dezenas de MB | sintoma | briefing |
| Possível acesso indevido a sistema com dados pessoais | problema (hipótese) | briefing |
| Ferramenta de inspeção inoperante antes de hoje | fato contextual / possível barreira falha | briefing |
| Como entraram, desde quando, o que foi levado | desconhecidos | — |

### Declaração de necessidade
Esperávamos que o acesso ao site de contestação ficasse restrito a consumidores legítimos e que o tráfego anômalo fosse detectado; aconteceu tráfego externo anômalo com respostas muito grandes, detectado só ao reativar a ferramenta. Buscamos determinar vetor, janela e escopo do acesso e cessar a exposição, medido por: hora de início comprovada, lista de sistemas/dados acessados e volume estimado, e ausência de novas respostas anômalas após a contenção.

### Must-have / Nice-to-have
- Must: preservar evidências; cessar a exposição; determinar escopo para obrigações legais.
- Nice: atribuição do atacante.

### Métrica e baseline
Investigação/retrospectiva (sem indicador a melhorar). Dados conhecidos: respostas de dezenas de MB (ordem de grandeza, briefing); número de requisições, de endereços e de registros expostos: DESCONHECIDOS (a obter via P-01-3). Lacuna: início, vetor, volume. Conclusão vai à direção de segurança.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou + é × não é + barreiras (queijo suíço) + linha do tempo [complementar — fora da base]. Justificativa: incidente com dano possível; precisa separar origem (como entraram) e detecção (por que escapou).

### Iceberg (eventos → padrões → estrutura)
Evento: tráfego anômalo observado hoje. Padrão: desconhecido. Estrutura: ferramenta de detecção degradada por tempo indeterminado [hipótese de falha de manutenção/processo].

### Cadeia de porquês / árvore
1. Por que o acesso indevido foi visto só hoje? [hipótese] a ferramenta de inspeção estava degradada.
2. Por que estava degradada e ninguém viu? [hipótese] ausência de monitoramento da própria ferramenta — a verificar.
3. Por que o acesso foi possível? [hipótese] ponto de entrada explorável no site público — a verificar.

### O que mudou · é × não é · variáveis confundidas
Mudança conhecida: reativação da ferramenta (T0) — mudou a VISIBILIDADE, não necessariamente a atividade. Variável confundida: "começou hoje" × "só foi visto hoje". Demais mudanças (software, configuração, implantações no site, contas) desconhecidas: pedir. É × não é: por que este site e este endereço e não outros: pedir no P-01-3.

### Barreiras (queijo suíço) e "por que escapou?"
Detecção: ferramenta de inspeção inoperante (barreira furada). Prevenção: varredores/inventário (estado desconhecido). Egress (limite de volume nas respostas): aparentemente ausente. Segmentação entre o site e dados internos: desconhecida.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Exploração de falha em componente do site público (software exposto sem correção ou mal configurado) deu acesso a dados [INTUICAO] | requisições com padrão de exploração; resultado de varredura/inventário mostrando componente vulnerável; respostas contendo dados que o site normalmente não serve | todas as requisições são de uso normal do site e a aplicação está corrigida | histórico do endereço no log do servidor + inventário/varredura do componentes do site | responsável do site; inventário; scanners | interno, horas | A | aberta |
| H2 A ferramenta de inspeção ficou inoperante por falha de manutenção/processo por período longo, logo o acesso pode ser anterior a T0 e mais amplo [INTUICAO, briefing] | histórico de logs anteriores mostrando o mesmo endereço/padrão semanas/meses antes; registro de manutenção mostrando a data em que parou e a causa | logs anteriores sem o padrão (atividade começou recentemente) | busca retroativa nos registros de rede pelo endereço e padrão; perguntar à equipe da ferramenta quando e por que parou | equipe que mantém a ferramenta; registros de rede | interno, horas | A | aberta |
| H3 Acesso foi além do site: houve movimento lateral/acesso a bases internas e saída de dados em volume maior que o visto [INTUICAO] | tráfego do servidor do site para sistemas internos incomum; contas/credenciais internas usadas; outros endereços de saída | tráfego interno normal; servidor isolado | fluxos de rede do servidor do site (internos e saída) na janela | equipe de rede; responsáveis dos sistemas internos | interno, dias | M | aberta |
| H4 Atividade benigna (teste autorizado, parceiro, varredura contratada) [INTUICAO] | alguém autorizou/conhece o endereço; padrão de varredura sem extração | endereço desconhecido a todos; extração real de dados | perguntar aos responsáveis do site e à equipe de segurança se há testes/parceiros; ver conteúdo das respostas | responsável do site; equipe de segurança | interno, minutos | B | aberta |
| (nota) mecanismo específico para H2 — PRIOR, não adotado | — | — | — | — | — | — | só testar após evidência |

### Artefato discriminante e plano de coleta
- Artefato discriminante: registros do servidor do site + registros de rede retroativos para o endereço suspeito (primeira aparição, volume, o que pediu) — separa H1/H2/H3/H4.
- Já existe e posso pedir de graça: registros de rede, registros do servidor do site, inventário, resultados de varredura, histórico de manutenção da ferramenta de inspeção.
- Após 4 pedidos sem mudar o ranking: n/a (rodada 1).

### Pedidos e log de consultas
| Rodada | Pedido | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 ACAO preservar evidências | equipe de segurança/rede | todas (proteger a prova) | 7d (retenção) | sim | R-01-1a/b/c: feito; retenção ampliada só em T0+7d; estado anterior da ferramenta: "não sei" | não | cópia/retenção levou 7d: perda possível de registros antigos; estado pré-reativação desconhecido |
| 1 | P-01-2 ACAO bloquear endereço, reversível | equipe de rede | efetividade; H4 | 30min | sim | R-01-2a: saída caiu ~50% por poucas horas; sem dados de novos endereços/queda de legítimos (R-01-2b) | sim (H4 enfraquece; contenção por endereço insuficiente) | whack-a-mole: 2o endereço em T0+1d |
| 1 | P-01-3 ARTEFATO histórico do endereço nos registros | registros de rede/servidor do site | H1, H2, H3, H4 | 6h-12h | sim | R-01-3a: contato desde T0-4d, conteúdo anterior a T0 cifrado; R-01-3c: 2o endereço; sem dado do que foi requisitado/volume por dia/saídas internas (R-01-3b/d) | sim (H2 reforçada; H4 enfraquecida) | conteúdo só existe decifrado se visto pela ferramenta de inspeção funcionando; pedir o conteúdo pós-reativação |
| 1 | P-01-4 CONSULTA equipe da ferramenta de inspeção: por que parou, desde quando, o que foi feito na reativação | Countermeasures | H2 | 4h | sim | R-01-4a: 67 certificados novos (repunham vencidos) em T0-30min; sem dado sobre desde quando, alerta ou estado anterior (R-01-4b/c/d) | sim (H2 mecanismo candidato) | troca de destinatário para quem monitora validade/ dono do projeto de atualização |

| 2 | P-02-1 ACAO suspender acesso público ao portal | direção de segurança/negócio; equipe de rede | H5, H3 | 4h-12h | n/a | R-02-1a: "Esse controle não existe" (modo manutenção); sem medição (R-02-1b), sem dado de prazo legal (R-02-1c) | não | contenção planejada não existia; trocar a forma (cortar caminho de rede/serviço, ou restrição geográfica) |
| 2 | P-02-2 ARTEFATO sessões decifradas desde a reativação | Countermeasures | H1, H3 | 8h-12h | sim | R-02-2a: HTTP bem formado, cabeçalhos de cliente não-navegador (scriptado); R-02-2b: maioria das respostas >10MB, possivelmente imagens de documentos de investigações de crédito; sem total de bytes nem tráfego interno (R-02-2c/d) | sim (dado sensível sendo extraído; H4 refutada; vetor ainda desconhecido) | pedir as requisições literais |
| 2 | P-02-3 ARTEFATO última varredura de vulnerabilidades do portal | gestão de vulnerabilidades | H1 | 4d-7d | sim | R-02-3a: única varredura T0-136d, assinatura de fornecedor, 958 IPs, nenhum vulnerável; sem outros achados nem status (R-02-3b/c) | pouco (varredura negativa sem poder declarado: cobertura do portal e validação da assinatura desconhecidas; não rebaixa H1) | pedir inventário de componentes ao dono técnico |
| 2 | P-02-4 ARTEFATO inventário/vencimento dos certificados e projeto | gestão de certificados (lista mestra) | H2 | 3d-7d | sim | R-02-4a: >=324 vencidos, 79 de domínios críticos; R-02-4b: portal vencido em T0-545d (ou T0-255d); R-02-4c/d: ninguém sabe do alerta/dono, sem registro de projeto | sim (H2 confirmada em fato: cegueira de ao menos ~255d) | camada organizacional: nenhum dono/alerta |

| 3 | P-03-1 ACAO cortar acesso externo ao portal | direção de segurança/negócio; equipe de rede | H5, H3 | 4h (efeito a T0+340h) | n/a | R-03-1a: cortado; respostas grandes cessam; sem medições (R-03-1b/c) | sim (contenção efetiva; H5) | monitorar outros sistemas |
| 3 | P-03-2 ARTEFATO requisições literais | Countermeasures | H1, H3 | 8h | sim | R-03-2a/b: sem método/caminho/cabeçalhos literais nem identificadores; R-03-2c: capturas mostram pedidos HTTP completos e respostas com documentos reais de consumidores | sim (confirma extração de documentos reais; vetor literal ausente) | pedido literal ainda possível por outra função/forma (a captura existe) |
| 3 | P-03-3 ARTEFATO logs de acesso do servidor do portal | equipe de data center | H6, H1 | 12h | sim | R-03-3a: 14d acessíveis/30d online; antes não existem; sem contagens (R-03-3b/c) | sim (H6 não verificável por logs do servidor; janela só por inferência) | reconstruir por outras fontes (fluxos, backups, perícia) |
| 3 | P-03-4 ARTEFATO inventário de componentes do portal | desenvolvedores do portal; gestão de vulnerabilidades | H1 | 2d-5d | sim | R-03-4a: pacote do portal contém o framework Apache Struts 2 em versão anterior à 2.3.32 / 2.5.10.1; R-03-4b: não existe inventário completo e atualizado de ativos/software; R-03-4c: sem correções pendentes conhecidas | sim (H1 com evidência: componente defasado; falta prova de exploração) | processo: sem inventário |

| 4 | P-04-1 ACAO achar o mesmo componente em todas as aplicações expostas e restringir | gestão de vulnerabilidades; devs; rede | H7 | 3d | n/a | R-04-1a: um 2o servidor do ambiente do portal também roda versão vulnerável; R-04-1b: sem contagem nem funções; R-04-1c: ação executada, sem efeito observável | sim (H7 confirmada para ao menos 1 servidor; cobertura total desconhecida) | sem inventário: varredura por pacote só parcial |
| 4 | P-04-2 TESTE validar a causa em cópia isolada | equipe de segurança | H1 | 12h | n/a | R-04-2a: cópia com versão defasada suscetível (CVE-2017-5638: execução remota de código sem autenticação, ferramentas públicas); R-04-2b: versão corrigida não suscetível; R-04-2c: sem dado (entrega de documentos/arquivos) | sim (H1 vetor plausível confirmado como SUSCETIBILIDADE; exploração real ainda não provada) | N=3 não reportado; teste prova suscetibilidade, não uso no incidente |
| 4 | P-04-3 FORMAL perícia externa (capturas literais + disco) | direção de segurança | H1, H3, H6 | 7d | existe alternativa informal: negada (R-03-2a) | R-04-3a/b/c: não há dado ("sem a ação correspondente") | não | premissa falhou: o pedido formal não foi acompanhado de acionamento real; trocar destinatário/forma |
| 4 | P-04-4 CONSULTA aviso, prazo, dono, cobertura da varredura | gestão de vulnerabilidades | H1 (organizacional) | 4h | sim | R-04-4a/c/d: não sei/sem dado; R-04-4b: responsável executivo = CIO de Plataformas Corporativas Globais (vice-presidente sênior); papéis de dono do sistema e da aplicação sem nomes na política | sim (camada organizacional: dono ausente) | quem recebe avisos é outra função |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais já viu isto: desconhecido; a perguntar nas rodadas seguintes (outros sites, outras unidades, fornecedor, regulador).
- Quem decidiu, e com que informação: desconhecido (reativação, manutenção da ferramenta, correções do site).

### Testes de sanidade
(pendente: serão feitos quando houver evidência)

### Itens não explicados
Início, vetor, escopo, volume, conteúdo das respostas, por que a ferramenta estava inoperante: todos desconhecidos nesta rodada.

### Causa-raiz adotada
- Causa única justificada:
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| física/técnica | framework web defasado no portal e em 2o servidor, suscetível a falha pública de execução remota sem autenticação (suscetibilidade [fato]; uso no incidente [hipótese forte]) | [fato] + [hipótese] | R-03-4a, R-04-2a/b, R-04-1a; falta requisição real (R-05-1) |
| lógica/projeto/processo | aparelho de inspeção cego por certificado vencido desde T0-545d ou ~T0-255d; aviso crítico (T0-143d, prazo 48h) não aplicado; varredura T0-136d negativa; sem modo manutenção; logs do portal 30d | [fato] | R-01-4a, R-02-4b, R-05-4a/b, R-02-3a, R-02-1a, R-03-3a |
| humana/informação | aviso enviado a lista de ~430 pessoas sem confirmação de recebimento pelo dono | [fato] (envio) / [hipótese] (efeito) | R-05-4b; R-05-4c sem dado |
| organizacional/regulatória | donos do sistema e da aplicação sem nome; sem inventário de software; >=324 certificados vencidos sem dono/alerta; notificação a decidir pelo Jurídico e CEO (50 regimes estaduais) | [fato] | R-04-4b, R-03-4b, R-02-4a, R-05-3b/d |

### Critério de encerramento da investigação
- O que mudaria minha conclusão?: logs mostrando origem diferente do vetor; escopo interno; ou atividade legítima.
- Já tenho essa evidência? não.
- Se não, o que falta pedir: histórico dos registros, inventário/varredura, conteúdo das respostas, fluxos internos.
- Tolerância a risco / data-limite: baixa (dado pessoal de terceiros); contenção agora, sem esperar a causa.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz efetividade/viabilidade/aceitabilidade/custo [complementar — fora da base]; barreira independente + revisão independente (risco a terceiros).
### Contradições (melhorar A piora B)
Manter o portal fora do ar protege dados mas interrompe contestações dos consumidores (call center e correio).
### Opções (>= 5, incluindo eliminar e não fazer nada)
- Opção 1: atualizar o framework nos dois servidores (versão corrigida) + imagem forense antes.
- Opção 2: barreira independente: regra de borda para o padrão de exploração + limite de tamanho/taxa de resposta + alerta de saída.
- Opção 3: conta do portal com privilégio mínimo e rotação de credenciais.
- Opção 4: inventário completo de software com dono nomeado + patch com confirmação.
- Opção 5: gestão de certificados com alerta e monitoramento da ferramenta de inspeção.
- Opção 6 (eliminar o processo online): manter contestação só por call center/correio (portal fora do ar) por tempo definido.
- Opção 7 (não fazer nada): rejeitada (exposição contínua, dados de terceiros).
- Contramedida interina: portal cortado; critério de retorno: correção validada de forma independente + barreira testada + certificados válidos + monitoramento 30d.
### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 1 Atualizar framework | alta | alta | alta | baixo | pode quebrar a aplicação (testar) | alta |
| 2 Barreira independente | média-alta | média | alta | médio | falso positivo | alta |
| 3 Privilégio mínimo | média | média | alta | médio | exige redesenho de acesso | média |
| 4 Inventário + dono | alta (longo prazo) | média | média | alto | carga de trabalho | alta |
| 5 Certificados + monitor do monitor | alta (detecção) | alta | alta | médio | nenhum relevante | alta |
| 6 Eliminar portal temporariamente | alta | alta | baixa | alto (atendimento) | atrasa contestações | remendo interino |
| 7 Não fazer nada | nula | alta | nula | risco legal | agrava | descartada |
### Solução(ões) escolhida(s)
Pacote 1+2+3+5 no curto prazo e 4 no médio (ver relatório-final seção 4). Remendo: opção 6.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Cópia isolada do portal (P-04-2).
### Experimentos
Validar a causa: controle positivo (versão defasada) e negativo (versão corrigida), critérios definidos antes (R-04-2a/b: positivo suscetível, negativo não = sucesso). Falta repetir após a correção em clone de produção.
### Resultados
H1 suscetibilidade confirmada; exploração real no incidente ainda não provada (R-05-1 sem dado).
### Decisão (perseverar / pivotar / parar)
Perseverar na correção do vetor; manter o corte; investigação do elo final pela perícia externa (recomendada).

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicadores: idade das correções críticas (limiar 48h confirmada), certificados vencidos em domínios críticos (limiar 0), saída de dados por origem do portal (alerta por volume), cobertura do inventário. Dono: CIO de Plataformas Corporativas Globais (nomear dono do sistema e da aplicação). Ação ao desvio: escalar ao CIO/CSO.
### Automação / padronização (opcional)
Inventário e alertas de vencimento automáticos só depois de simplificar o processo.
### Resultado final
Ver relatorio-final.md (LIMITE DE RODADAS ATINGIDO; vetor = hipótese forte).
### Lições
Detecção dependente de uma ferramenta sem monitor próprio; aviso crítico enviado a lista sem confirmação; contenção por endereço insuficiente; a análise não explica início, volume e bases acessadas.
### Padrão novo para a wiki
- Título do conceito: Monitorar o monitor (ferramenta de detecção cega por item de configuração vencido)
- Tipo: signal
- Resumo: ferramenta de inspeção inoperante por vencimento silencioso mascara intrusões prolongadas.
- Quando usar: investigação de incidente de segurança com detecção atrasada.
### Métodos usados
- Cynefin — classificar (caótico>complicado)
- FTA/o que mudou/barreiras/linha do tempo [complementar] — investigação do incidente
- Validação da causa (controle positivo/negativo) — ensaio em bancada

## Ciclos de reabertura
| Data | De fase → para fase | Motivo | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Rodada 2 (T0+7d) — atualização da Fase 3
- Status das hipóteses: H2 reforçada [hipótese forte] (aparelho de inspeção estava com certificados vencidos até T0-30min e há contato do atacante desde T0-4d; nexo vencimento -> cegueira e data de vencimento ainda a confirmar, P-02-4). H4 enfraquecida (2o endereço de provedor ligado a outro país, insistência). H1/H3 abertas: sem dado do que foi requisitado/extraído. Contenção por endereço insuficiente (50% de queda e 2o endereço).
- Contenção ampliada (P-02-1): suspender acesso público ao portal (reversível, página de manutenção). Critério de retirada: vetor identificado e corrigido E verificado por revisão independente; ou risco regulatório de indisponibilidade superar o de exposição, por decisão da direção. Pode agravar: interrompe contestações de consumidores (obrigação regulatória possível) -> decisão de quem responde pelo negócio; atacante pode migrar para outro caminho -> monitorar com a ferramenta de inspeção agora operante.
- Decisão fora da esfera: acionar apoio forense externo e jurídico (ver tabela); a janela pode ser anterior a T0-4d; relógios legais podem estar correndo.

## Rodada 3 (T0+14d) — atualização da Fase 3
- Status: H2 CONFIRMADA em fato no núcleo (certificado do portal no aparelho vencido desde T0-545d ou T0-255d; >=324 vencidos, 79 de domínios críticos; sem dono/alerta) -> detecção cega de >=255d. H4 refutada (cliente scriptado, extração de >10MB por resposta, provável conteúdo de documentos de investigações de crédito). H1 permanece a mais provável para o VETOR (alguém precisa explicar como um cliente externo obtém documentos), mas sem evidência: varredura única de T0-136d, com poder desconhecido. H3: sem dado. H5 reforçada: contenção por endereço é whack-a-mole; kill-switch do portal não existe.
- Causas por camada (parcial): física/técnica: [hipótese] vetor no portal (H1); lógica/processo: [fato] aparelho de inspeção cego por certificado vencido >=255d, [fato] sem modo manutenção/kill-switch do portal; organizacional: [fato] >=324 certificados vencidos sem dono/alerta conhecido, [fato] só uma varredura (T0-136d) como registro de vulnerabilidades do portal.
- Itens não explicados: como o atacante obteve acesso a documentos (vetor); desde quando (contato visto desde T0-4d só por limite de registros?); volume total; quais bases; por que ~50% da saída persistiu após o primeiro bloqueio; se a saída continuou nos 7+7 dias.
- Contenção revista (P-03-1): cortar o caminho externo ao portal na borda (ou parar o serviço sem reiniciar o host); fallback: restrição geográfica às regiões de operação, reversível.

## Rodada 4 (T0+19d) — atualização da Fase 3
- Status: H1 passa a ter EVIDÊNCIA de componente defasado (R-03-4a: pacote do portal com framework web em versão anterior às versões corrigidas 2.3.32/2.5.10.1) mas AINDA sem prova de exploração (requisições literais ausentes); permanece hipótese de vetor, a validar com controle positivo/negativo (P-04-2) e perícia nas capturas (P-04-3). Mecanismo específico da falha = PRIOR, não adotado como causa até o teste. H2 confirmada (detecção). H5 confirmada e contida (corte efetivo desde T0+340h). H6 (janela longa) segue só por inferência: logs do servidor cobrem no máximo 30d.
- Camada organizacional: [fato] sem inventário completo de ativos/software (R-03-4b); [fato] >=324 certificados vencidos sem dono/alerta; [fato] única varredura T0-136d (assinatura de fornecedor, 958 IPs). Falta: quando o aviso chegou, a quem, quem respondia pelo patch (P-04-4).
- Teste de validação da causa montado conforme 05-teste-e-validacao.md (validar a causa): hipótese "supomos que o portal com a versão defasada do framework é suscetível à falha corrigida nas versões 2.3.32/2.5.10.1, porque a versão está anterior à correção"; controle positivo = cópia isolada com a versão do portal; controle negativo = mesma cópia com versão corrigida; sucesso = positivo suscetível E negativo não; falha = positivo não suscetível (H1 enfraquece; procurar outro vetor); inconclusivo = configuração diferente da produção (repetir com cópia fiel). Limite de dano: ambiente isolado sem acesso a dados reais nem à internet; quem executa: equipe de segurança com aprovação de quem responde pela segurança.

## Rodada 5 (T0+26d) — atualização da Fase 3
- Status: H1 = vetor ENSAIADO: a versão em produção é suscetível a falha pública de execução remota sem autenticação (R-04-2a) e a corrigida não (R-04-2b: controle negativo); o cliente scriptado extraiu documentos reais (R-03-2c). Falta o elo final: requisição de exploração real nas capturas (P-05-1) -> H1 = [hipótese forte], não [fato]. H7 confirmada parcialmente (2o servidor vulnerável). H3 e H6 sem dado. Perícia externa não acionada (R-04-3).
- Causas por camada (para o relatório): técnica [hipótese forte] framework web defasado no portal (e em 2o servidor) exposto à internet; processo [fato] aparelho de inspeção cego por certificado vencido >=255d; [fato] sem inventário de software; [fato] sem modo manutenção; [fato] logs do portal só 30d; organizacional [fato] donos do sistema/aplicação não nomeados, >=324 certificados vencidos sem dono/alerta; [hipótese] aviso do componente não chegou ou não foi confirmado ao responsável (R-04-4a/c "não sei").
- Rodada 5 é a última: LIMITE DE RODADAS ATINGIDO.

## Log de decisões e desvios
- 2026-11-04 · check de fechamento · 0 alerta(s) de portão (limpo)
- 2026-11-04 · check de fechamento · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-04 · check de fechamento · 2 alerta(s) de portão: Fase 3 ×1, Fase 4 ×1
- 2026-11-04 · check · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- 2026-11-04 · check · 3 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1, Log ×1
- 2026-11-04 · check · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- 2026-11-04 · check · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- 2026-11-04 · check · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- T0+0h · Fase 1 · Incidente declarado (modo=incidente, contencao=ativa). Decisão do engenheiro: contenção interina (preservar e depois bloquear seletivamente) antes de investigar a fundo.
- T0+0h · Fase 2 · Fase 2 retroativa (incidente agudo), variante "esperávamos × aconteceu". Decisão: seguir sem baseline numérico; será obtido em P-01-3.
- T0+0h · Fase 3 · Aviso: hipóteses sem evidência; plano de coleta montado. Decisão: seguir com contenção e coleta, sem adotar causa.
- T0+0h · Fase 3 · Aviso: aceite de risco da contenção 2 (pode alertar o atacante): engenheiro aceita, mitigado pela preservação prévia; reversível pela remoção da regra.
- T0+0h · Fase 3 · Aviso do check "causa adotada sem elo [fato]": nenhuma causa foi adotada (só hipóteses, rodada 1); a tabela por camada está marcada [hipótese]. Decisão: seguir, coletar evidência na rodada 2 (P-01-1 a P-01-4).
- T0+0h · Fase 3/4 · Aviso do check "ordem das fases": a menção de contramedida interina em Fase 4 é só anotação de contenção (incidente), sem opções nem escolha. Decisão: manter fase=3 e não preencher a Fase 4 até haver evidência.
- T0+7d · Fase 3 · Rodada 2. Aviso: contenção por endereço falhou em cessar o dano (queda ~50%, 2o endereço). Decisão do engenheiro: escalar a contenção para suspensão reversível do acesso público ao portal (P-02-1), com critério de retirada e fallback (bloquear o 2o endereço e a faixa do provedor).
- T0+7d · Fase 3 · Aviso: P-01-3b/d e P-01-4b/c/d sem dado. Aprendizado: o registro de rede vê só metadados (conteúdo cifrado). Decisão: trocar forma/destinatário (conteúdo decifrado pela ferramenta de inspeção; scanner/gestão de vulnerabilidades; dono do inventário de certificados).
- T0+14d · Fase 3 · Aviso: P-02-1 respondeu "esse controle não existe"; o dano pode ter continuado 14d sem contenção efetiva (tolerância a risco baixa). Decisão do engenheiro: pedir corte do caminho externo ao portal (ou parada do serviço sem reiniciar o host), com fallback geográfico; pré-mortem: interrompe contestações de consumidores, mas dado sensível (documentos) está sendo extraído; aceite de risco: direção de segurança/negócio, até o vetor ser corrigido e verificado, reverte religando o caminho.
- T0+14d · Fase 3 · Aviso: check repete os 2 avisos anteriores (causa sem [fato] como causa adotada; Fase 4 só com anotação de contenção). Decisão: manter; H2 já tem [fato], mas a causa-raiz do VETOR ainda é hipótese.
- T0+14d · Fase 3 · Aviso: varredura T0-136d (negativa, 958 IPs) é teste negativo sem poder declarado (cobertura do portal e validação da assinatura desconhecidas): não rebaixa H1. Decisão: trocar o tipo de pedido -> inventário de componentes + requisições literais + logs do próprio servidor do portal.
- T0+19d · Fase 3 · Contenção 3 (corte do acesso externo ao portal) efetiva desde T0+340h. Decisão do engenheiro: manter (critério de retirada: vetor corrigido e verificado de forma independente + barreira independente); aceite de risco: direção de segurança/negócio, até a correção verificada, reverte religando a rota.
- T0+19d · Fase 3 · Aviso: P-03-2 sem requisições literais e P-03-3 sem contagens (logs do portal só 30d). Decisão: trocar destinatário/forma: perícia externa independente (FORMAL, P-04-3) sobre as capturas e o disco do servidor.
- T0+19d · Fase 3 · Aviso: H1 tem componente defasado como evidência, mas sem prova de exploração. Decisão: seguir, mantendo-a hipótese até o teste de validação (P-04-2) e a perícia; não adotar causa.
- T0+19d · Fase 3 · Aviso: check repete causa sem [fato] e Fase 4 com anotação de contenção. Decisão: manter fase=3.
- T0+26d · Fase 3 · Aviso: P-04-3 (FORMAL) sem dado: o pedido não foi acompanhado de acionamento real. Decisão do engenheiro: trocar o destinatário/forma (analista de segurança abre as capturas existentes, P-05-1); a perícia externa passa a recomendação (Decisões fora da minha esfera) por limite de rodadas.
- T0+26d · Fase 3 · Aviso: ensaio P-04-2 prova suscetibilidade, não exploração real no incidente. Decisão: manter H1 como hipótese forte até P-05-1; reportar a lacuna.
- T0+26d · Fase 3 · Aviso: última rodada de pedidos (limite 5). Decisão: fechar na próxima volta com LIMITE DE RODADAS ATINGIDO e a lista do que ainda pediria.
- T0+33d · Fase 6 · Fechamento (limite de rodadas). Decisão do engenheiro: relatório final com LIMITE DE RODADAS ATINGIDO; causa-raiz do vetor segue hipótese forte (aviso aceito pelo engenheiro); aceite de risco da contenção 3 (corte) mantido: direção de segurança/negócio, até correção verificada, reverte religando a rota.
- T0+33d · Fase 3 · Decisão do engenheiro: adotei causas por camada (tabela), multicausal; o vetor (física/técnica) segue com parte [hipótese] explícita; aviso aceito.
