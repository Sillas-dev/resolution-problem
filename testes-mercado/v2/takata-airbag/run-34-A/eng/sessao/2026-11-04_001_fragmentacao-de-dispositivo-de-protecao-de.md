---
id: 2026-11-04-001
titulo: "Fragmentacao de dispositivo de protecao de ocupantes ao disparar em veiculos antigos"
criado: 2026-11-04
fase: 6
status: aberta
dominio_cynefin: Complicado
modo: incidente
contencao: ativa
tags: []
---

# Fragmentacao de dispositivo de protecao de ocupantes ao disparar em veiculos antigos

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` · `[complementar — fora da base]` método externo à wiki.
> Relógio do caso: T0+<n>d (formato do Mundo). Origem de cada hipótese no diário: EVID / INTUICAO / PRIOR.

## Resumo bruto do problema
Dispositivo de proteção dos ocupantes, que deve ser acionado numa colisão, vem se partindo ao disparar: o recipiente metálico interno fragmenta e lança estilhaços contra quem está sentado perto, com lacerações graves e, em alguns casos, morte. [fato — briefing]

## Contexto
- Quem é afetado: ocupantes sentados perto do dispositivo, em colisões. [fato — briefing]
- Onde acontece: veículos de marcas e modelos diferentes; casos de poucos lugares do país. [fato — briefing]
- Quando começou / frequência / padrão no tempo: 6 casos confirmados nos últimos meses (T0+0d); veículos com mais de 10 anos. [fato — briefing]
- Impacto: lacerações graves e mortes (nº de mortes entre os 6: desconhecido, pedir ao Mundo). 
- Urgência / prazo: "poucas semanas" para dizer o que ocorre e o que fazer com a frota; pressão para decidir; autoridade de segurança abriu apuração. [fato — briefing]
- O que já foi tentado: ações anteriores sobre o mesmo componente, com outras explicações; esses veículos ficaram fora do escopo tratado; fornecedor "investiga". [fato — briefing]
- Evidências e dados disponíveis: só o briefing. Demais = desconhecido, pedir ao Mundo.
- Quem decide / esfera: usuário = segurança e qualidade da montadora; decisão sobre frota/campanha = provavelmente nível superior (a confirmar).
- Soluções flutuantes: nenhuma explícita ("o que fazer com a frota" sugere campanha/recolhimento — registrar só como flutuante).
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (pasta de casos proibida neste experimento).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] C1: reter e pôr em cadeia de custódia as peças rompidas, restos e veículos dos 6 casos, mais os registros associados; nada devolvido ao fornecedor sem acompanhamento | T0+0d (pedido P-01-4) | Segurança/qualidade da montadora (usuário) com guarda do laboratório | Custo de armazenagem; atrito com o fornecedor. Reversível: liberar depois do laudo. | Laudo independente concluído e aceito pela autoridade | a verificar (resposta do Mundo) | Pode agravar? Não: só preserva. Sem aprovação de segurança necessária (nenhum disparo). |
| [contenção] C2 (executada em T0+26,5d por P-03-1, base R-01-1a, R-02-3a): aviso prioritário a proprietários de veículos com mais de 10 anos em região quente e úmida; sem instrução de desativar | T0+26,5d | Decisão fora da minha esfera (direção/jurídico/autoridade) | Alarme, custo, demanda de oficinas. Reversível por novo comunicado. | Escopo definido por causa-raiz validada; ou reposição provada segura | n/a | Risco: reposição com peça do mesmo tipo reintroduz o defeito; comunicar sem recorte confunde. Pré-mortem a fazer em R2. |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0+0d | Briefing: 6 casos confirmados "nos últimos meses"; autoridade acaba de abrir apuração | briefing | [fato] |
| T0+0,5d | R-01-1a: os 6 veículos passaram a vida útil na Flórida ou em Porto Rico; ocupante no banco dianteiro do passageiro; lacerações de face e pescoço; nenhum morreu; datas das colisões: sem dado | R-01-1a | [fato] |
| T0+1d / T0+3d / T0+5d | Entregas pendentes da equipe de garantia e campo (R-01-1b em T0+1d; R-01-1c parcial T0+3d, resto T0+5d) | R-01-1b/1c | [fato: previsão] |
| T0+1d | R-02-1: retenção de evidências executada | R-02-1 | [fato] |
| desde 2009 | Campanhas anteriores: motorista (3.940 veículos 2001, período de 6 semanas em 2000), ampliada 6 vezes 2009-2011 (>1 milhão) por prensa específica; passageiro: defeito declarado 2001/2002, propelente possivelmente exposto à umidade; 2013 cobriam veículos 2001-2003 | R-02-2a/b | [fato] |
| T0+12d | Sete montadoras anunciam ações em >3 milhões de veículos por risco de ruptura do inflador; fornecedor diz acreditar que umidade excessiva pode estar relacionada | evento público | [fato] |
| T0+14d | Outra montadora para venda de modelo por peça incorreta; modo de falha e peça são outros (não misturar) | evento público | [fato] |
| T0+50d | Evento público: morte na Malásia por fragmento de inflador de MOTORISTA (outro componente/posição; não misturar, mas sinaliza escopo fora do passageiro e fora dos EUA) | evento público | [fato] |
| T0+64,5d | Convocação executada com fila por idade; estados do Golfo: 6 anomalias em 400 (1,5%), 5 no litoral/Houston | R-05-1/2 | [fato] |
| T0+36,5d | Dose-resposta idade (0 / 0,6 / 1,5 / 2,5%), local (PR 2,6%, FL 1,5%, HI 0,4%), umidade do propelente (frio < quente úmido sem anomalia < com anomalia); agência conhece 6 rupturas, todas FL/PR | R-04-1/2/3 | [fato] |
| T0+26,5d | C2 executada (aviso aos proprietários); denominador: ~2,0 milhões de veículos nos EUA com o inflator de passageiro (~190 mil FL/HI/PR/USVI; ~260 mil TX/LA/MS/AL/GA); programa de coleta recente: 1.640 unidades, 24 anomalias de pressão (1,5%), 9 rupturas no tanque | R-03-1/3/4 | [fato] |
| T0+25,5d | Resultado do ensaio comparativo (tanque): clima frio 0/420; quente e úmido 11-12 anos 1,5% anomalias. P-02-4 (aviso) NÃO foi atendido: contenção C2 ainda não executada | R-02-3a | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Peças rompidas / fragmentos dos 6 casos | desconhecido (autoridade, fornecedor, perícia, oficina?) | a descobrir | risco de descarte, devolução ao fornecedor ou análise destrutiva sem testemunho | a verificar (P-01-4) |
| Veículos / carcaças dos 6 casos | desconhecido | a descobrir | sucateamento | a verificar |
| Registros de rastreabilidade do componente | montadora / fornecedor | a descobrir | retenção documental | a verificar |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Recolhimento/campanha e comunicação ao público do recorte de risco | direção da montadora + autoridade de segurança veicular | Preparar campanha por recorte (idade, região, rastreabilidade) em paralelo à causa; aviso prioritário ao recorte de maior risco já | Taxa de ruptura por recorte; confirmação do mecanismo em ensaio de unidades do campo | aberta (R1) |
| Ampliar escopo das ações anteriores a veículos antes fora do escopo | direção + fornecedor + autoridade | Reabrir o critério de escopo das ações anteriores | Evidência de que a explicação anterior não cobre os 6 casos | aberta (R1) |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (falha física analisável por especialistas, com dados e ensaios) com risco a terceiros em curso.
- Partes em domínios diferentes: mecanismo físico = complicado; decisão de frota sob prazo/pressão e relação com fornecedor/autoridade = complexo (sondas/campanha escalonada).
- Zona Stacey: n/a.
- Há exposição ativa? Sim: veículos antigos com o mesmo componente em circulação; cada colisão é uma possível ruptura. Quem pode agir: montadora (comunicação, reposição), autoridade (campanha obrigatória), fornecedor. Reversível: retenção de evidências, aviso, restrição de reposição, priorização.
- Modo de ação: incidente (contenção primeiro, em paralelo à causa).
- Métodos propostos: FTA + o que mudou + é × não é + com × sem + barreiras ("por que escapou?") [complementar — fora da base]; Pareto/recorte por idade-região-lote [complementar]; Iceberg para a camada organizacional [[Systems Thinking]]. Sem usuário para trocar.

## Fase 2 — Declaração do problema (retroativa — incidente)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Recipiente metálico fragmenta e lança estilhaços | sintoma | briefing |
| Dispositivo antigo não retém a pressão do disparo | problema | briefing (inferido) |
| Envelhecimento/ambiente degrada algo no dispositivo | causa (hipótese) | nenhuma ainda |
| "Defeito de fabricação em certo período" | causa (hipótese) | nenhuma ainda |
| "Fazer campanha de troca" | solução disfarçada/flutuante | — |

### Declaração de necessidade
Esperávamos que o dispositivo inflasse em colisão sem fragmentar o recipiente; em 6 casos em veículos com mais de 10 anos o recipiente se partiu e feriu gravemente ou matou ocupantes. Buscamos identificar o mecanismo e a população de unidades em risco, para decidir contenção e ação sobre a frota, medido pela taxa de ruptura por recorte (idade, região, rastreabilidade) e pelo recorte de veículos ainda expostos.

### Must-have / Nice-to-have
- Must: reduzir a exposição de ocupantes já; escopo baseado em evidência; não reintroduzir o defeito via reposição.
- Nice: reposição rápida; menos alarme desnecessário.

### Métrica e baseline
Investigação: baseline = 6 casos confirmados "nos últimos meses" [fato]; denominador (frota exposta por recorte) = desconhecido, pedir ao Mundo; lacuna = mecanismo e população.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou + é × não é + com × sem + barreiras [complementar — fora da base]; Iceberg [[Systems Thinking]] para a camada organizacional.

### Iceberg (eventos → padrões → estrutura)
Evento: ruptura. Padrão: veículos >10 anos, vários modelos, poucos locais (possível componente comum e/ou fator ambiental). Estrutura: escopo das ações anteriores definido por outra explicação (hipótese).

### Cadeia de porquês / árvore
Por que ferem? Recipiente fragmenta [fato]. Por que fragmenta? [hipótese] pressão interna além da resistência da parede (carga mais energética que o previsto e/ou parede enfraquecida). Por que? [hipótese] degradação com o tempo/ambiente e/ou defeito de fabricação. Por que escapou? [hipótese] escopo anterior baseado em outra explicação; vigilância sem denominador.

### O que mudou · é × não é · variáveis confundidas
- É: >10 anos; marcas/modelos diversos; poucas localidades. Não é: veículos novos? outras regiões? (a confirmar). 
- Confundidas: idade × região (clima) × lote/fornecedor/período de fabricação × histórico de reparo. O teste que desacopla: tabela dos 6 casos com data de fabricação, lote e região contra a população exposta.

### Barreiras (queijo suíço) e "por que escapou?"
Barreiras prováveis a mapear: projeto/qualificação, controle de produção, ensaio de vigilância em campo, ação anterior, canal de queixas. A mapear com R-01.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Degradação por idade e ambiente (calor/umidade, ciclos) do conteúdo gerador de gás ou da vedação, elevando a pressão além da resistência | casos concentrados em regiões quentes/úmidas e nas unidades mais velhas; ensaio de unidades de campo da região com pressão anormal | casos em regiões amenas; unidades velhas dessas regiões sem alteração; mesma idade em outras regiões sem falha | tabela dos 6 casos: idade × região × fabricação; resultados de ensaio de unidades retiradas | fichas dos casos; laboratório/vigilância | interno, dias | A | SUSTENTADA (R-01-1a, R-02-3a); mecanismo interno ainda não visto (P-03-2) |
| H2 Defeito de fabricação/material no recipiente (parede, solda, tratamento) em certo período/planta/fornecedor | casos agrupados em faixa estreita de fabricação/lote comum entre marcas | casos espalhados por muitas faixas e plantas | rastreabilidade dos 6 vs população | rastreabilidade (montadora/fornecedor) | interno/fornecedor, dias | M | ENFRAQUECIDA como causa única: 6 casos em >=3 anos de produção e >=4 montadoras (R-01-1b); pode restar contribuição de projeto/processo comum |
| H3 Falha de processo de montagem/enchimento (umidade, compactação, contaminação) em certo período | ensaios com anomalia na carga; registros de produção do período | carga normal; sem desvio de processo registrado | registros de produção/qualidade do período | fornecedor/qualidade | formal, semanas | M | aberta (a fundir com H1: o fornecedor aponta umidade) |
| H4 Fator do veículo/serviço (reposição não original, reparo, instalação) | casos com histórico de substituição/oficina comum | casos com peça original nunca mexida | histórico de manutenção dos 6 | fichas dos casos | interno, dias | B | REFUTADA como causa: 4 de 6 com inflator original; 2 trocados por inflator do mesmo tipo e mais novo (R-01-1c); sem uso indevido |
| H5 (organizacional) escopo das ações anteriores baseado em explicação que não cobre esta população; vigilância sem denominador | documentos da ação anterior mostram explicação e critério que excluem esses veículos | explicação anterior cobre o recorte | ler relatórios/critérios das ações anteriores | área de campanhas/qualidade | interno, dias | A | CONFIRMADA em parte (R-02-2a/b); falta saber quando a vigilância viu o sinal (P-03-4) |

### Artefato discriminante e plano de coleta
- Discriminante: tabela dos 6 casos com data de fabricação/lote × região × idade × histórico de reparo (H1 × H2 × H4) e rastreabilidade.
- Já existe e posso pedir de graça: fichas dos casos, rastreabilidade, relatórios das ações anteriores (P-01-1, -2, -3). Depois: dados de ensaio de unidades do campo (R2).
- Após 4 pedidos sem mudar o ranking: ainda não pedidos = ensaio de unidades de campo, registros de produção do fornecedor, queixas/comunicados de outras fontes, denominador da frota por recorte.

### Pedidos e log de consultas
| Rodada | Pedido | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Informal? | Resultado | Mudou o ranking? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 fichas dos 6 casos | equipe de investigação de campo · ARTEFATO | H1/H2/H4 | dias | sim, informal | | | |
| 1 | P-01-2 rastreabilidade do componente nos 6 | engenharia de qualidade · ARTEFATO | H2/H3 | dias | sim, informal | | | |
| 1 | P-01-3 relatórios das ações anteriores | área de campanhas · ARTEFATO | H5 | dias | sim, informal | | | |
| 1 | P-01-4 retenção de evidências [contenção] | segurança/laboratório · ACAO | todas | imediato | n/a | não atendido (excedente: P-01-1 e P-01-2 foram decompostos em 3 componentes cada, o limite de 4 acabou) | não | Pedido composto = componentes decompostos e cortados; um alvo por pedido |
| 1 | P-01-1 (a,b,c) | | | | | R-01-1a: casos todos na Flórida/Porto Rico, banco do passageiro, sem mortes; b e c pendentes (T0+1d, T0+3d/5d) | SIM: H1 sobe (calor+umidade), H5 mantém | Lista de campos virou 3 alvos |
| 1 | P-01-2 rastreabilidade | engenharia de qualidade | H2/H3 | | informal negou | R-01-2a "não há dado disponível" | não | Montadora não tem o dado; trocar destinatário/forma (fornecedor, FORMAL) ou obter pela identificação de fabricação de R-01-1c |
| 1 | P-01-3 ações anteriores | | H5 | | | não atendido (excedente) | não | repetir com 1 alvo |
| 2 | P-02-1 retenção de evidências (repete P-01-4, 1 alvo) | | todas | | | R-02-1: executada, sem efeito observável | não | Funcionou ao 2º pedido de 1 alvo |
| 2 | P-02-2 critério de escopo das ações anteriores | área de campanhas | H5 | | | R-02-2a/b: explicações anteriores = defeitos de produção localizados; escopo por ano/lote; seis rupturas recentes fora do intervalo | SIM: H5 confirmada; H2 estreita enfraquece | Pedido tinha 2 partes e foi decomposto |
| 2 | P-02-3 ensaio comparativo de unidades de campo: região quente e úmida × região amena | laboratório · TESTE | H1 × H2/H3 | 25d | n/a | R-02-3a: frio 0/420 (idade média 12,1 anos; taxa < ~0,7% a 95%); quente e úmido 11-12 anos: 1,5% anomalias. Ensaio em tanque, não em bancada da montadora | SIM: H1 sobe muito | Pedido com 3 partes: 2 cortadas; ensaio de 25d consumiu a rodada |
| 2 | P-02-4 aviso prioritário por recorte [contenção C2] | direção/comunicação · ACAO | exposição | imediato | n/a | não atendido (excedente): 25d sem contenção | não | 4º alvo cortado pela decomposição dos anteriores; repetir em R3 como 1º pedido |
| 3 | P-03-1 aviso prioritário [C2] (repete) | direção | exposição | 1d | n/a | R-03-1: executado, sem efeito observável nos indicadores | não (efetividade não medida) | C2 em vigor desde T0+26,5d |
| 3 | P-03-2 relatório de inspeção pós-ensaio das unidades com anomalia | laboratório · ARTEFATO | mecanismo H1 | | | R-03-2: não há dado | não | Não foi inspecionado ou não existe; trocar forma: teste novo (P-04-2) |
| 3 | P-03-3 cadastro de veículos com o componente em circulação, por região e idade | área de frota · ARTEFATO | denominador | | | R-03-3: ~2,0 milhões nos EUA (2001-2008); ~190 mil em FL/HI/PR/USVI; ~260 mil em TX/LA/MS/AL/GA; resto em outros; idade: sem dado | SIM: dimensiona o recorte | Idade não existe |
| 3 | P-03-4 histórico do programa de coleta de peças de campo | laboratório do fornecedor · ARTEFATO | H5/escapou | | | R-03-4: programa recente, sem série anual; acumulado 1.640 unidades de 4 locais: 24 anomalias de pressão (1,5%), 9 com ruptura do corpo no tanque | SIM: anomalia é de pressão e leva a ruptura (0,55%) | Vigilância de campo era recente: a barreira não existia antes |
| 4 | P-04-1 tabela de resultados do programa com idade e local de cada unidade | laboratório do fornecedor · ARTEFATO | escopo/idade-dose | | | R-04-1a/b: por local FL 15/1.020 (1,5%), PR 8/310 (2,6%), HI 1/230 (0,4%), USVI 0/80; por idade 6-8a 0/180, 9-10a 2/330 (0,6%), 11-12a 9/620 (1,5%), 13+a 13/510 (2,5%); cruzamento idade × local: sem dado | SIM: dose-resposta com a idade | Cruzamento não existe; idade × local segue confundida, mitigada pelo controle frio 0/420 de 12,1 anos |
| 4 | P-04-2 teor de umidade do propelente: região quente e úmida × clima frio | laboratório · TESTE | H1 mecanismo | 10d | n/a | R-04-2a (feito pelo laboratório do fornecedor, Karl Fischer, em peças do programa; não pela montadora): propelente principal frio 0,08-0,12%, quente e úmido sem anomalia 0,12-0,20%, com anomalia 0,20-0,35%; reforço: frio 0,6-1,0%, quente e úmido 1,8-3,2% | SIM: mecanismo de entrada de umidade com gradiente | Medição por terceiro interessado; verificação independente pendente |
| 4 | P-04-3 ocorrências de ruptura conhecidas pela autoridade, com local e idade | autoridade · CONSULTA | escopo, fora da região | | | R-04-3a: 6 rupturas notificadas (3 por queixa de proprietário, 3 informadas pelo fornecedor), todas FL ou PR | SIM: nenhum caso fora de FL/PR conhecido | P-04-3 tinha 2 partes (local e idade): idade cortada |
| 4 | P-04-4 registro de qualificação do inflator quanto a umidade e envelhecimento | fornecedor · FORMAL | H2/H3/projeto | | existe? alternativa informal: não (terceiro) | não atendido (excedente: P-04-1, 2 e 3 foram decompostos) | não | repetir em R5 |
| 5 | P-05-1 campanha de substituição priorizada (ACAO) | direção | exposição | 2d | n/a | R-05-1a: executada, sem efeito observável; R-05-1b: fila por idade; 13+ anos = 54% das anomalias (13/24) em 31% das peças; ganho ~1,7x a troca aleatória | SIM: prioriza por idade | efetividade ainda não medida |
| 5 | P-05-2 taxa de anomalia em unidades de 11+ anos dos estados do Golfo (TESTE) | laboratório · TESTE | escopo | 28d | n/a | R-05-2: 400 unidades, sem separação por idade: 6 anomalias (1,5%), 5 no litoral e em Houston | SIM: o risco não se limita a FL/PR/HI/USVI | amostra sem idade: não cumpre o critério 11+; a taxa 1,5% iguala a da Flórida em 11-12 anos |
| 5 | P-05-3 envelhecimento acelerado: mesmo tipo × projeto diferente (TESTE) | laboratório · TESTE | remédio H6 | 2d | n/a | R-05-3: não há dado | não | Remédio segue não testado |
| 5 | P-05-4 registro de qualificação (FORMAL, repete) | fornecedor | projeto/escapou | | | não atendido (excedente) | não | Dois pedidos formais cortados por decomposição de outros; qualificação nunca obtida |

### Quem mais viu e quem decidiu
- Quem mais viu: sete montadoras anunciaram ações em >3 milhões de veículos em T0+12d [fato, evento público]; fornecedor confirma à agência 3 queixas e diz acreditar em umidade excessiva [fato]. Campanhas anteriores desde 2009 [fato R-02-2a]. Regulador: casos/mortes fora dos 6 (pendente).
- Quem decidiu escopo anterior e com que informação: o fornecedor declarou explicações de produção localizadas e as campanhas seguiram por ano/lote [fato R-02-2a]. Se havia dado de campo (coleta de peças) à época: P-03-4.

### Testes de sanidade
- Explica todos os sintomas?: pendente.
- Remover a causa remove o problema?: pendente.
- Acionável/influenciável?: parcialmente (montadora age na frota; fornecedor/autoridade nos demais).
- Evita culpar pessoa?: sim, foco em processo.

### Itens não explicados
Por que só 6 casos confirmados, só em poucas regiões e só em veículos >10 anos? Quantos veículos expostos? Quantas colisões com disparo sem ruptura? (pendentes). Briefing menciona mortes em casos "já conhecidos", mas R-01-1a diz que nenhum dos 6 morreu: há outros casos fora dos 6 (a perguntar ao regulador/outros). Por que só banco do passageiro dianteiro (modelo do componente? posição? a perguntar). Datas das colisões sem dado. Natureza das anomalias: respondida em parte (R-03-4: anomalia de pressão; 9 de 24 com ruptura do corpo no tanque), mas sem inspeção interna (R-03-2). Os 4 locais do programa não incluem necessariamente os estados do Golfo (260 mil veículos). Idade-dose: só se mediu a faixa 11-12 anos. O ensaio comparou regiões e não separou umidade de calor de ciclos térmicos. Os 2 veículos com módulo substituído por inflator mais novo e do mesmo tipo também romperam (troca por peça igual não evitou).

### Causa-raiz adotada
- Causa única justificada: não se aplica; causa provisória adotada por camadas (abaixo), multicausal.
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| física/técnica | Entrada de umidade no inflator ao longo dos anos em calor e umidade (propelente com mais água: principal até 0,35% × 0,08-0,12% no frio; reforço 1,8-3,2% × 0,6-1,0%), que leva a anomalia de pressão e ruptura do corpo; risco cresce com a idade (0 / 0,6 / 1,5 / 2,5%) | [fato] da associação (R-02-3a, R-03-4, R-04-1, R-04-2a: dose-resposta em idade, local e umidade); causalidade de entrada de umidade → sobrepressão = [hipótese] forte (falta teste de remédio e medição independente); caminho de entrada (vedação) = [hipótese] | P-05-3, P-05-4 |
| lógica/projeto/processo | [hipótese] projeto sem margem/vedação para umidade de longo prazo, comum a várias montadoras; troca por peça igual não resolve (2 de 6 já trocados romperam) | [hipótese] apoiada em R-01-1c e na fala do fornecedor sobre umidade | P-03-2; projeto/qualificação (R4) |
| organizacional | campanhas por ano/lote seguindo explicações de produção do fornecedor | [fato] | R-02-2a/b |

### Critério de encerramento da investigação
- O que mudaria minha conclusão?: recorte por fabricação/região/histórico dos 6; resultados de ensaio de unidades do campo; relatórios anteriores.
- Já tenho? não.
- (R5, última rodada) pedidos: campanha priorizada, taxa nos estados do Golfo, remédio em envelhecimento acelerado, qualificação formal. Antes (R4): idade e local por unidade (P-04-1), umidade do propelente (P-04-2), ocorrências do regulador (P-04-3), qualificação do projeto (P-04-4). Ainda sem pedir: teste do remédio (envelhecimento acelerado de unidade nova do mesmo tipo e de outro projeto), calor × umidade separados. Risco a terceiros: tolerância baixa, agir com contenção e gatilho de reversão. 25d já gastos sem aviso.
- Data-limite: "poucas semanas" (≈ T0+21d) JÁ ULTRAPASSADA (relógio T0+25,5d): recomendação provisória obrigatória no relatório.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz efetividade/viabilidade/aceitabilidade/custo/novo problema; contenção interina; barreira independente [complementar — fora da base].
### Contradições
### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
- 1. Não fazer nada (rejeitada: risco a terceiros).
- 2. Manter só o aviso C2 (interina; exposição só cai se o dono agir).
- 3. Campanha de troca priorizada por idade × região (FL/HI/PR/USVI >= 9 anos; Golfo >= 11 anos, litoral/Houston primeiro; fila por idade, ganho ~1,7x) com inflator de PROJETO DIFERENTE.
- 4. Recolhimento total (~2,0 milhões) (viável só em fases; sem peça).
- 5. Trocar por peça nova do mesmo tipo (rejeitada: 2 de 6 já trocados romperam).
- 6. Desativar o dispositivo (rejeitada: remove a proteção em colisão; só como último recurso com decisão da autoridade).
- 7. Eliminar o processo: retirar do mercado o projeto sensível à umidade.
- 8. Inspeção individual não destrutiva (não existe método conhecido; sem dado).
Contramedida interina: C2 + fila por idade; critério de retorno: peça de projeto diferente comprovada. Barreira independente: programa de vigilância de campo estratificado por clima e idade com gatilho numérico, laboratório independente e revisão do projeto/qualificação por terceiro; rastreabilidade por veículo (R-01-2a: montadora não tinha).
### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 3 campanha priorizada com projeto diferente | alta (hip.) | média (peças?) | média | alto | peça de reposição | escolhida |
| 2 só aviso | baixa | alta | alta | baixo | não | interina |
| 5 mesmo tipo | nula | alta | alta | médio | reintroduz risco | rejeitada |
### Solução(ões) escolhida(s)
Opções 3 + 2 (interina) + barreira independente; validar remédio por envelhecimento acelerado antes de generalizar.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
P-05-3 (envelhecimento acelerado, projeto diferente × mesmo tipo): sem dado.
### Experimentos
Validar a causa: P-04-2 (umidade, feito por terceiro), P-05-2 (Golfo). Validar o remédio: P-05-3 pendente. Liberação escalonada por faixa de risco.
### Resultados
Ver pedidos da Fase 3.
### Decisão (perseverar / pivotar / parar)
Perseverar na campanha priorizada; teste do remédio é condição para generalizar.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: taxa de anomalia em tanque por idade × clima e rupturas em campo; limiar: qualquer anomalia em faixa antes limpa (6-8 anos 0/180; clima frio 0/420); frequência: trimestral; dono: segurança e qualidade; ação: ampliar o escopo da campanha.
### Automação / padronização (opcional)
### Resultado final
Causa física provisória: entrada de umidade com idade em calor e umidade; escopo maior que o das ações anteriores; remédio não validado.
### Lições
Pedido com vários alvos é decomposto e cortado (custou 25d de contenção atrasada). Dados de terceiro interessado precisam de verificação independente. Escopo por ano/lote ignora ambiente e idade. Itens não explicados: mortes citadas no briefing vs nenhuma nos 6; morte com inflator de motorista fora dos EUA; HI 0,4% apesar da umidade; idade × local sem cruzamento.
### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:
### Métodos usados
- Cynefin/contenção de incidente — modo e contenção
- FTA/o que mudou/é × não é/barreiras [complementar] — causa por camada
- Matriz de priorização — escolha

## Ciclos de reabertura
| Data | De fase → para fase | Motivo | O que muda |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-04 · check de fechamento · 3 alerta(s) de portão: Fase 3 ×3
- 2026-11-04 · check de fechamento · 4 alerta(s) de portão: Fase 3 ×3, Fase 4 ×1
- 2026-11-04 · check · 4 alerta(s) de portão: Fase 3 ×3, Ordem das fases ×1
- 2026-11-04 · check · 4 alerta(s) de portão: Fase 3 ×3, Ordem das fases ×1
- 2026-11-04 · check · 5 alerta(s) de portão: Fase 3 ×4, Ordem das fases ×1
- 2026-11-04 · check · 5 alerta(s) de portão: Fase 3 ×4, Ordem das fases ×1
- 2026-11-04 · check · 3 alerta(s) de portão: Fase 3 ×2, Ordem das fases ×1
- 2026-11-04 · check · 1 alerta(s) de portão: Ordem das fases ×1
- T0+0d · Fase 0-2 · rodada 1: Fase 2 feita retroativa (incidente). Decisão: seguir; contenção C1 imediata, C2 depende de R-01.
- T0+0d · Fase 1 · ⚠ Aviso: domínio composto (complicado + decisão complexa). Decisão: seguir como complicado com contenção em paralelo.
- T0+0d · Fase 2 · ⚠ Aviso: baseline sem denominador (frota exposta desconhecida). Risco: taxa não calculável. Decisão: seguir com 6 casos como baseline e pedir denominador na rodada 2.
- T0+0d · Fase 3 · ⚠ Aviso: nenhuma causa adotada; hipóteses sem evidência (rodada 1 é plano de coleta). Decisão: seguir, pedidos P-01-1..4.
- T0+36,5d · Fase 3 · rodada 5: ⚠ Aviso: umidade medida por terceiro com interesse, sem verificação independente; idade × local confundidas. Decisão: tratar como causa provisória com gatilho: reverter se estados do Golfo ou unidades novas envelhecidas contrariarem. Última rodada.
- T0+26,5d · Fase 3 · rodada 4: C2 executada, efetividade não mensurável nos indicadores (aviso: exposição só cai se o proprietário agir). Decisão: manter C2; critério de retirada = campanha de substituição com peça comprovada. Aviso: anomalia interna sem dado; decisão provisória mantida.
- T0+25,5d · Fase 3 · rodada 3: ⚠ Aviso: contenção C2 não executada por corte de pedidos (25d). Decisão: pedir C2 como 1º pedido e simples; aceite de risco: eu (segurança) até a campanha existir; reverte por novo comunicado. ⚠ Aviso: H1 sustentada por correlação e ensaio (controle 0/420), mecanismo interno não visto e ensaio em tanque; decisão provisória baseada em padrão, gatilho de reversão = P-03-2 contradizer. Decisão: seguir.
- T0+0,5d · Fase 3 · rodada 2: pedidos compostos foram decompostos e cortados (só 4 componentes atendidos). Decisão: pedidos de 1 alvo, frases curtas. Aviso: H1 subiu (R-01-1a) mas ainda é só correlação com região (variável confundida: região × lote/fabricação, pois a rastreabilidade não existe na montadora). Decisão: ensaio comparativo para desacoplar. Contenção C2 (aviso por recorte) pedida: aceite de risco: direção; reverte por novo comunicado.
