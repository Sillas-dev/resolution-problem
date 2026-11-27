---
id: 2026-11-04-001
titulo: "Falha de dispositivo de proteção de ocupantes em colisão"
criado: 2026-11-04
fase: 6
status: em-teste
dominio_cynefin: Complicado,Caótico
modo: incidente
contencao: ativa
tags: []
---

# Falha de dispositivo de proteção de ocupantes em colisão

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: registrados no Log com a decisão do engenheiro (não há usuário humano).

## Resumo bruto do problema
Dispositivo de proteção dos ocupantes (acionado em colisão) vem se partindo ao disparar: o recipiente metálico interno se fragmenta e lança estilhaços contra quem está sentado perto; lacerações graves e, em alguns casos, morte. [fato — briefing]

## Contexto
- Quem é afetado: ocupantes sentados perto do dispositivo; seis casos confirmados nos últimos meses [fato — briefing]; mortes em alguns casos [fato — briefing].
- Onde acontece: poucos lugares do país [fato — briefing]; marcas e modelos diferentes [fato].
- Quando começou / frequência / padrão no tempo: seis casos "nos últimos meses"; data exata do primeiro caso desconhecida (pedir). Veículos com mais de dez anos [fato].
- Impacto: lesões graves/morte; risco a terceiros em curso (frota exposta de tamanho desconhecido).
- Urgência / prazo: "poucas semanas" para dizer o que ocorre e o que fazer com a frota; pressão para decidir; autoridade de segurança veicular abriu apuração; fornecedor diz que investiga [fato].
- O que já foi tentado: ações anteriores sobre o mesmo componente, com outras explicações; os veículos dos casos estavam fora do escopo tratado [fato — briefing].
- Evidências e dados disponíveis: só o briefing no T0+0d. Todo o resto: desconhecido, pedir.
- Quem decide / esfera: sou da área de segurança e qualidade da montadora; decisão sobre frota/recolhimento e comunicação externa é da direção/autoridade (ver Decisões fora da minha esfera).
- Soluções flutuantes: nenhuma ainda (pressão para "decidir sobre a frota", sem proposta).
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (isolamento da simulação).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] C1: preservar as peças dos seis casos (dispositivo fragmentado, estilhaços, módulo e veículo) e as amostras/registros retidos, com cadeia de custódia | solicitada T0+0d (rodada 01) | equipe de segurança/qualidade da montadora | nenhum para pessoas; custo logístico. Reversível (liberar após perícia) | liberar quando a autoridade/perícia declarar que a coleta de evidências está completa | pendente | Não agrava; risco: manipulação alterar a evidência, então só com procedimento de perícia |
| [contenção] C2: alerta preliminar de segurança, focado no segmento dos casos (veículos antigos, regiões dos casos), com orientação de inspeção/substituição prioritária e reserva de peça segura | solicitada T0+0d (rodada 01) | direção da montadora + autoridade (fora da minha esfera; eu recomendo) | pode gerar alarme e demanda de oficina; desativar o dispositivo NÃO é recomendado (tira a proteção em colisão). Reversível: emitir retificação | retirar/ajustar quando a causa e o escopo forem definidos e houver remédio disponível | pendente | Pode agravar se o alerta levar a desativação ou reparo informal: texto deve proibir isso. Aprovação: responsável de segurança da montadora |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0+0d | Abertura do caso: seis casos em "meses" recentes; autoridade abre apuração; fornecedor diz investigar | briefing | [fato] |
| ? | Ações anteriores sobre o componente (data e escopo desconhecidos) | briefing | [fato] (existência) |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Dispositivos fragmentados, estilhaços, módulos e veículos dos seis casos | desconhecido (pedir) | a definir (perícia/autoridade/montadora) | alto: sucata/reparo/descarte | não confirmado |
| Peças retidas e dados de produção (lote, data, planta) do componente | fornecedor/montadora | a definir | médio | não confirmado |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Alertar proprietários / recolher / ampliar escopo de ação anterior | direção da montadora, fornecedor, autoridade de segurança veicular | alerta focado já; ampliar escopo conforme evidência por estrato (idade, região, lote) | taxa de falha por estrato, resultados de ensaio de campo | pendente |
| Perícia e acesso às peças | autoridade de segurança veicular | pedir coordenação para preservar e periciar em conjunto | n/a | pendente |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (causa descobrível por análise/perícia), com parte caótica (exposição ativa com mortes) → contenção primeiro.
- Partes em domínios diferentes: exposição de ocupantes (caótico/contenção); causa técnica (complicado); decisão de frota sob incerteza e pressão (complexo/político).
- Zona Stacey: clareza do objetivo alta (parar o dano), certeza do como baixa.
- Exposição ativa enquanto investigamos? Sim: dispositivos iguais em outros veículos podem disparar numa colisão. Quem pode agir: montadora/fornecedor/autoridade. Reversível: alerta, reposição priorizada, preservação.
- Modo de ação: modo incidente; contenção interina antes da investigação profunda.
- Métodos propostos para o percurso: FTA + o que mudou + é × não é + barreiras [complementar — fora da base]; 5 Porquês com evidência até a camada organizacional; Pareto/estratificação por idade, região e lote [complementar — fora da base]; Cynefin [[Cynefin Framework]]. (Decisão do engenheiro: aceitos.)

## Fase 2 — Declaração do problema (retroativa, variante investigação)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Recipiente se fragmenta ao disparar e fere/mata ocupantes | sintoma | briefing |
| Dispositivo no campo falha de forma catastrófica em colisão, em um subconjunto da frota | problema | briefing |
| "Explicações das ações anteriores" explicavam o problema | causa (suposta) / lacuna | briefing (escopo anterior não cobriu estes veículos) |
| Recolher toda a frota | solução disfarçada (flutuante) | não proposta ainda; guardar para Fase 4 |

### Declaração de necessidade
Buscamos entender por que o recipiente se fragmenta em colisões em veículos antigos de poucas regiões e definir quais veículos estão expostos, para eliminar novas lesões, medido por casos novos de ruptura e pela cobertura de veículos expostos tratados.

### Must-have / Nice-to-have
- Must: contenção sem nova lesão; decisão de escopo da frota em poucas semanas; preservar evidência.
- Nice: identificar causa até o nível de projeto/processo e por que as ações anteriores não pegaram.

### Métrica e baseline
Esperávamos: ações anteriores tratarem o risco; aconteceu: 6 casos confirmados em meses recentes, fora do escopo anterior, com morte em alguns; lacuna: desconhecidos o denominador (frota exposta por estrato), a data de fabricação/lote e a taxa por idade/região. Baseline: 6 casos / tamanho da frota exposta (pedir). Quem recebe a conclusão: direção e autoridade.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA, o que mudou, é × não é (com × sem), barreiras, estratificação; ver Fase 1.

### Iceberg (eventos → padrões → estrutura)
Evento: ruptura em colisão. Padrão (hipótese): veículos antigos, poucas regiões, várias marcas (componente comum?). Estrutura (hipótese): escopo de ações anteriores definido por outra explicação; monitoramento de campo não detectou antes.

### Cadeia de porquês / árvore
Rascunho, a validar com evidência: ruptura do recipiente [fato] ← pressão interna excede a resistência do recipiente [hipótese] ← (a) carga energética degradada pela idade/ambiente, (b) defeito de fabricação, (c) recipiente frágil/projeto, (d) peça adulterada/não original [hipóteses] ← escapou das ações anteriores por escopo definido por outra causa [hipótese].

### O que mudou · é × não é · variáveis confundidas
Dados pedidos na rodada 01. Variáveis possivelmente confundidas: idade × região × lote/data de fabricação × planta × marca; reparo prévio × região.

### Barreiras (queijo suíço) e "por que escapou?"
Barreiras: projeto/qualificação; controle de produção; ensaio de lote; monitoramento de campo; ações anteriores (escopo); fornecedor. Todas a levantar.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Degradação por idade+ambiente (calor e umidade) da carga interna eleva a pressão e rompe o recipiente (INTUICAO; reforçada por EVID R-01-3b) | casos concentrados por idade e clima [fato: 6/6 em Flórida/Porto Rico, 10-13 anos]; ensaios de bancada de unidades de regiões quentes/úmidas piores que de regiões frias | ensaios iguais entre regiões; falhas relevantes em veículos de idade semelhante em clima frio/seco | ensaio comparativo de unidades retiradas de campo, região quente/úmida × fria/seca (sem dado prévio: R-01-4) | laboratório; fornecedor; sucata/oficinas | TESTE 1-3 sem | A | aberta, favorita (confusão: região × historial de reparo × denominador) |
| H2 Defeito de fabricação em lote/planta/período do fornecedor (INTUICAO) | casos concentrados em lote/planta/datas | casos espalhados em lotes e plantas [parcial: 6 casos de >=3 anos de produção e >=4 montadoras (R-01-3a) enfraquece lote único] | comparar lote/planta dos seis casos (sem dado: R-01-3a) | registros de produção do fornecedor e montadora | interno/formal 1-3 sem | M | aberta, enfraquecida (lote único); defeito de processo contínuo ainda possível |
| H3 Projeto do recipiente com margem insuficiente (INTUICAO) | análise de resistência e ensaios de bancada com falha no limite; defeito em unidades novas | margem comprovada em unidades envelhecidas | [fato R-02-2c] nenhuma ruptura com curva normal; só com excursão a 80-100 MPa (pico normal ~40): causa primária improvável | engenharia do fornecedor | n/a | B | dormente (margem do recipiente contra excursão fica como pergunta de barreira) |
| H4 Peça trocada/adulterada/reparo fora da rede nos veículos dos casos (INTUICAO) | histórico de reparo indica substituição fora da rede, peças sem rastreio | peças originais com rastreio nos seis | [fato R-02-2a] anomalias sistemáticas em 23/1330 peças recolhidas em FL/PR, sem precisar de adulteração | rede de serviço, perícia | n/a | B | refutada como causa principal (reparo dos seis não verificado) |
| H5 (organizacional) Escopo das ações anteriores baseou-se em causa incompleta (EVID briefing) | relatórios das ações anteriores mostram critério de escopo que exclui estes veículos | escopo cobria e os casos estariam dentro | [fato R-02-3a, R-02-4a/c] causa trocada três vezes; a montadora adotou a posição do fornecedor; ampliações após novas rupturas fora do escopo | qualidade/regulatório | interno | A | confirmada na parte de escopo reativo; falta saber quem soube o quê |
| H6 Anomalia de queima do propelente (excursão no meio da queima) por alteração do propelente (umidade na fabricação/exposição + clima de uso), com a rejeição automática de pastilhas desligada ou falha (EVID R-02-2a/c, R-02-3a) | pastilhas das unidades com anomalia com mais água/desintegração/taxa de queima diferente; correlação com planta/lote; dose tempo × clima | anomalia independente de lote/planta e sem alteração do propelente | análise do propelente de unidades com × sem anomalia; estratificação por planta/lote/idade | laboratório e rastreabilidade do fornecedor | TESTE 1-3 sem | A | aberta (associação ambiente-anomalia = [fato]; mecanismo = [hipótese]) |

### Artefato discriminante e plano de coleta
- Artefato discriminante: ficha técnica dos seis casos (data de fabricação, lote, planta, histórico de reparo, região/clima, ação anterior aplicável) + resultados de ensaio de unidades de campo estratificadas por idade/região.
- Já existe e posso pedir de graça (pedir primeiro): fichas de garantia/qualidade dos seis casos; resultados de ensaio das ações anteriores.
- Após 4 pedidos sem mudar o ranking: a definir.

### Pedidos e log de consultas
| Rodada | Pedido | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| 01 | P-01-1 ACAO preservar peças | segurança/qualidade | todas (proteção da evidência) | baixo | sim | pendente | n/a | |
| 01 | P-01-2 ACAO alerta preliminar focado | direção | contenção | médio | sim | pendente | n/a | |
| 01 | P-01-3 ARTEFATO ficha dos seis casos | garantia/qualidade | H1, H2, H4, H5 | baixo | provável | pendente | | |
| 01 | P-01-4 ARTEFATO ensaios de unidades de campo/ações anteriores | laboratório/qualidade | H1, H2, H3 | baixo | provável | R-01-4a/b/c: não há dado | não | artefato não existe: trocar para TESTE novo (mudança de forma) |
| 01 | P-01-3 resultados | analista de garantia; agência | H1, H2, H4, H5 | | | R-01-3a/b/d: 6 casos, 10-13 anos, >=4 montadoras, MY 2001-2004, >=3 anos de produção de inflatores, fora de campanhas anteriores (nem por número de série), 6/6 na Flórida ou Porto Rico, face/pescoço do passageiro dianteiro, nenhum morreu; lote, histórico de reparo, datas: sem dado | sim: H1 sobe, H2 (lote único) desce | histórico de reparo e rastreio de peças inexistente: H4 fica sem teste barato |
| 02 | P-02-1 ACAO ampliar alerta ao segmento quente/úmido | direção | contenção | | | pendente | | |
| 02 | P-02-2 TESTE comparativo de unidades de campo | laboratório | H1, H2, H3 | médio | n/a | pendente | | |
| 02 | P-02-3 ARTEFATO histórico de relatos anteriores | agência; fornecedor | H1, H2, H5 | baixo | provável | pendente | | |
| 02 | P-02-4 ARTEFATO decisão e critério de escopo das ações anteriores | qualidade/regulatório | H5 | baixo | provável | pendente | | |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais já viu isto e o que reportaram: a pedir na rodada 02 (fornecedor, autoridade, outros países/fabricantes).
- Quem decidiu o escopo anterior, e com que informação: a pedir (H5).

### Testes de sanidade
- Explica todos os sintomas?: pendente.
- Remover a causa remove o problema?: pendente.
- Acionável via terceiros?: sim (direção, fornecedor, autoridade).
- Evita culpar pessoa?: sim; foco em processo.

### Itens não explicados
Por que só poucos lugares; por que só veículos de mais de dez anos e só seis casos; por que marcas diferentes; por que ações anteriores não cobriram. Todos pendentes de evidência.

### Causa-raiz adotada
- Causa única justificada: não é causa única; três camadas abaixo (multicausal).
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | pastilha do propelente incha e fica porosa com anos de calor e umidade; queima ~60% mais rápida acima de ~29,0 mm; pico 80-100 MPa rompe o corpo (pico normal ~40) | [fato] cadeia medida (R-02-2c, R-03-3a/b/d); [hipótese] ordem causal umidade -> inchaço | falta teste por intervenção |
| Lógica/projeto/processo | qualificação sem envelhecimento de campo longo nem ciclagem de umidade com carga solar; mesma química na reposição; rejeição de pastilhas desligada em 2001-2002 como co-fator | [fato] R-05-4a, R-05-3a, R-05-4c; [hipótese] co-fator de fabricação | vedação, umidade de fábrica: sem dado |
| Organizacional/regulatória | escopo reativo; causa trocada 3 vezes; posição do fornecedor adotada sem verificação independente | [fato] R-02-4a/c, R-02-3a | quem soube e decidiu: sem dado |

### Critério de encerramento da investigação
- O que mudaria minha conclusão?: estratificação dos casos e ensaios; escopo anterior; rastreio das peças.
- Já tenho essa evidência? não.
- O que falta pedir: ver rodadas seguintes. Tolerância a risco baixa: agir com contenção e gatilho de reversão.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz de opções; contradição: substituir rápido (capacidade ~70 mil kits/semana para todas as montadoras e mercados) × substituir com peça segura (a reposição de estoque usa o mesmo propelente, R-05-3a).
### Opções (>=5)
1. [contramedida interina] priorizar por região (PR, FL, litoral do Golfo/Houston, depois HI), idade (13+, depois 11-12, 9-10), passageiro e motorista; evitar o banco do passageiro; adesão e transporte alternativo.
2. Substituir por inflador de propelente/projeto diferente (ou com secante e vedação qualificadas por laboratório independente com envelhecimento longo e ciclagem de umidade com carga solar).
3. Substituir por reposição do mesmo propelente como medida interina com data de nova troca (remendo; aceite de risco explícito).
4. Vigilância ativa de campo (ensaio anual em tanque de amostras por região/idade, gatilhos de ampliação) [barreira independente].
5. Eliminar o processo: retirar de uso o inflador do banco do passageiro/ desativação: rejeitada (tira a proteção em colisão).
6. Não fazer nada / manter escopo anterior: rejeitada (evidência de campo e ensaio).
### Solução(ões) escolhida(s)
1 + 2 + 4, com 3 só como interina; análise independente de projeto, software de produção e risco; barreira independente = vigilância de campo + qualificação independente.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Peça de reposição candidata (ainda não definida pelo fornecedor, R-05-3a).
### Experimentos
Teste de validação da solução: envelhecimento acelerado da peça de reposição (aprovar só sem inchaço, sem excursão de pressão e umidade estável) e ensaio de campo de amostras da reposição; critérios definidos antes, controle positivo = unidade anômala de campo, controle negativo = clima frio. Não executado nesta simulação (P-04-4 sem dado).
### Resultados
Sem resultado de teste da solução. Critérios (antes): aprovar a reposição só sem inchaço, sem excursão de pressão e com umidade estável.
### Decisão (perseverar / pivotar / parar)
Perseverar na contenção e na troca priorizada; pivotar a reposição para peça com projeto/propelente diferente ou secante e vedação qualificadas; parar o uso da reposição de estoque do mesmo propelente exceto como interina com nova troca datada.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Taxa de anomalia em tanque por região e faixa de idade (gatilho: acima de 0,5% fora do escopo vigente amplia o escopo), novos casos de campo, adesão e substituições por semana; dono: segurança do produto da montadora, com revisão da agência.
### Resultado final
Causa física medida (inchaço e porosidade da pastilha por exposição prolongada a calor e umidade, queima mais rápida, ruptura), com falhas de qualificação e de governança por trás; ver relatorio-final.md.
### Lições
Causa atribuída pelo fornecedor foi adotada sem verificação independente três vezes; escopo só crescia após nova ruptura.

## Ciclos de reabertura
| Data | De fase → para fase | Motivo | O que muda |
|---|---|---|---|
|  |  |  |  |

## Rodada 02 - sub-ciclo Fase 3 (T0+1d)
- Mudanças de status: H1 sobe (A, favorita); H2 lote único cai; H3 e H4 sem dado; H5 aberta. Contenção C1/C2 executadas em T0+1d, efetividade não observável nos indicadores (verificar via novos casos).
- [fato] 6 casos: 10-13 anos, >=4 montadoras, MY 2001-2004, inflatores de >=3 anos de produção, fora das campanhas anteriores (inclusive por número de série), todos na Flórida ou Porto Rico, face/pescoço do passageiro dianteiro, nenhum morreu (R-01-3a/b/d).
- Item não explicado novo: o briefing diz morte em alguns casos; a agência diz nenhum óbito nos seis: ou há outros casos além dos seis ou discrepância; pedir.
- Variáveis confundidas: região × ambiente × histórico de reparo (desconhecido) × denominador (quantos veículos iguais há em clima frio?). Teste que desacopla: P-02-2.
- Contenção: segmento redefinido para idade >10 anos × regiões quentes e úmidas, independente de montadora e de campanhas anteriores (P-02-1).

## Rodada 03 - sub-ciclo Fase 3 (T0+26d)
- Relógio saltou 25d (ensaio). Prazo de "poucas semanas" corre. Em T0+12d, sete montadoras anunciam ações sobre >3 milhões de veículos; o fornecedor aponta umidade (evento público). Em T0+14d, parada de venda por peça incorreta, outro modo de falha: não é evidência para este caso.
- [fato] Ensaio em tanque (fornecedor): anomalia (pico >80 MPa ou ruptura) FL 15/1020 (1,5%), PR 8/310 (2,6%), controle de climas frios 0/420 (idade média 12,1 anos). Controle 0/420 exclui taxa acima de ~0,7% (3/N) mas FL/PR com taxa 1,5% esperaria ~6 anomalias nos 420 (P de zero ~0,2%). Confusões: FL/PR são "todas as idades" vs controle 12,1 anos; origem de planta/lote desconhecida.
- [fato] Curva das unidades com anomalia: início normal, subida abrupta no meio da queima; pico normal ~40 MPa, excursões 80-100 MPa; todas as rupturas vêm com excursão (R-02-2c). Aponta para o propelente (queima), não para a resistência do recipiente.
- [fato] Campanhas anteriores: causa atribuída 3 vezes (manuseio do propelente numa fábrica; prensa específica; rejeição automática de pastilhas desligada/falha e propelente possivelmente exposto à umidade); 6 rupturas de passageiro nos EUA antes dos seis casos (4 PR, 1 FL, 1 MD de carro da FL); duas mortes conhecidas são de motoristas (inflador de motorista); nenhum óbito de passageiro (R-02-3a/b).
- [fato] A montadora adotou a posição do fornecedor a cada vez; ampliações sucessivas após novas rupturas fora do escopo (R-02-4c).
- Itens não explicados: por que PR > FL; efeito da idade (sem dado); lote/planta das unidades anômalas (sem dado); por que a taxa não é maior que 1,5-2,6% (fração com anomalia); relação entre inflador de motorista (mortes) e de passageiro (seis casos): mesmo mecanismo? ; por que controle frio com 12 anos sem anomalia mostra que idade sozinha não basta (sugere interação ambiente × propelente).
- Causas por camada (provisório): física = anomalia de queima do propelente associada a calor/umidade [fato associação; hipótese mecanismo]; lógica/processo = rejeição automática de pastilhas desligada/falha e propelente exposto à umidade na fabricação [fato declarado pelo fornecedor, não verificado por mim]; organizacional = escopo reativo baseado na posição do fornecedor sem verificação independente [fato].
- Contenção: C2 reforçada (P-03-1).

## Rodada 04 - sub-ciclo Fase 3 (T0+47d)
- Mudanças de status: H6 sobe a favorita forte (mecanismo físico com 3 elos medidos); H1 ganha gradiente de idade; H2 (lote/planta) refutada como fator dominante; ver abaixo.
- [fato] Gradiente de idade no tanque (inflatores de passageiro, 4 locais): 6-8 anos 0/180; 9-10 anos 2/330 (0,6%); 11-12 anos 9/620 (1,5%); 13+ anos 13/510 (2,5%) (R-03-2a). Idade sozinha não basta: controle de clima frio, 12,1 anos, 0/420 (R-02-2a).
- [fato] Das 24 anomalias, 19 com data de lote: anos de produção 2001 a 2004; nenhum lote com mais de 4; duas plantas (EUA e México) com razão semelhante (R-03-2b). Enfraquece "lote único" e "janela 2001-2002 apenas".
- [fato] Por plataforma: A 3,1%, B 1,1%, C 0,7%, D 0,3% (R-03-2c): fator de ~10x ainda não explicado (instalação/vedação/ambiente/região de cada plataforma?).
- [fato] Umidade em massa (Karl Fischer): controle de clima frio 0,08-0,12%; quente e úmido sem anomalia 0,12-0,20%; com anomalia 0,20-0,35% (R-03-3a). Sem estoque guardado de referência: não se sabe a umidade de fabricação.
- [fato] Pastilhas das unidades degradadas: diâmetro 29,3 mm; densidade geométrica 1,57 vs 1,66 g/cm3; densidade por picnometria igual (~1,71); volume e abertura de poros maiores (R-03-3b): o material é o mesmo, a estrutura incha e fica porosa.
- [fato] Taxa de queima integrada (100-650 bar) em bancada: ~18.800 normal vs ~30.000 degradada (~60% maior); só muda acima de um diâmetro limite (~29,0 mm) (R-03-3d). Limiar: efeito de limiar, não gradual.
- [fato do fornecedor] Em 2001 e 2002 a rejeição automática de pastilhas mal prensadas esteve desligada ou com defeito até um intertravamento; propelente de uma planta mexicana de 2001-2002 pode ter sido exposto à umidade antes do carregamento; sem registros de duração, lotes, responsáveis, controle de umidade (R-03-4a/b).
- Mecanismo [hipótese forte, 3 elos medidos]: umidade/ciclagem climática -> pastilha incha e fica porosa (acima de ~29,0 mm) -> área de queima maior -> queima ~60% mais rápida no meio da queima -> pico 80-100 MPa -> ruptura do corpo (pico normal ~40 MPa). Falta: ordem causal umidade -> inchaço (não só associação); papel da fabricação (pastilha mal prensada/inicial) vs ingresso de umidade no campo; efeito em inflador de motorista.
- Itens não explicados: plataforma A vs D (10x); PR > FL; discrepância 24 anomalias/1.640 unidades (por idade e plataforma) vs 23/1.330 + 0/420 (por região): fonte ou conjunto diferente; por que só 1-3% apresentam anomalia; motorista (mortes) não foi ensaiado; 5 das 24 sem lote; fração de pastilhas grandes ao sair da fábrica.
- Contenção (R-03-1b): orientação de evitar banco do passageiro dianteiro vale a partir de T0+31d, adesão estimada 35-50%, não protege o motorista. Motorista sem contenção.

## Rodada 05 - sub-ciclo Fase 3 -> 4 (T0+49d)
- [fato] Inflador de motorista e de passageiro usam o mesmo propelente principal (nitrato de amônio estabilizado em fase com 10% de nitrato de potássio, mais nitrato de estrôncio, sal de tetrazol e argila), em formatos diferentes (pastilhas no passageiro, batwing no motorista); o batwing foi prensado numa prensa específica de Moses Lake por ~16 meses no início da produção (R-04-2b). H8 (motorista compartilha o mecanismo) fica plausível por química comum, ainda sem dado de motorista (R-04-2a/c sem dado).
- [fato] Frota nos EUA com inflador de passageiro (MY 2001-2008): ~2,0 milhões; ~190 mil em Flórida, Havaí, Porto Rico, Ilhas Virgens; ~260 mil em Texas, Louisiana, Mississippi, Alabama, Geórgia; resto em outros estados (R-04-3a). Plataforma e explicação da variação 10x: sem dado (R-04-3b/c/d). Motorista: sem dado.
- Lacuna de escopo: o ensaio cobriu Flórida, Porto Rico e quatro estados frios; Gulf states (~260 mil) e Sudoeste não foram ensaiados -> o limite geográfico do risco é desconhecido.
- R-04-4: envelhecimento acelerado sem dado (não executado/inexistente): validação por intervenção da causa continua pendente; trocar a forma (registros formais de qualificação e vedação).
- [fato do arquivo, opinião minha] Posição do fornecedor adotada a cada vez; análise independente nunca ocorreu nos registros (R-02-4c).
- Itens não explicados adicionais: variação por plataforma; ordem causal umidade -> inchaço; ingresso de umidade no campo (vedação) vs umidade de fábrica; motorista não ensaiado; Gulf states não ensaiados.
- Último ciclo de pedidos (rodada 05; limite de rodadas): P-05-1 TESTE motorista; P-05-2 TESTE climas intermediários; P-05-3 ARTEFATO peça de reposição; P-05-4 FORMAL registros de qualificação, vedação, umidade na fábrica e decisões.

## Log de decisões e desvios
- 2026-11-04 · check de fechamento · 0 alerta(s) de portão (limpo)
- 2026-11-04 · check de fechamento · 5 alerta(s) de portão: Fase 3 ×1, Fase 5 ×2, Fase 6 ×2
- T0+49d · fase 3 · ⚠ teste de envelhecimento acelerado sem dado: aviso de que a causa mecanística segue por associação + 3 elos medidos; decisão do engenheiro: trocar a forma para FORMAL (registros de qualificação) e seguir com a melhor hipótese sob contenção (tolerância a risco baixa), declarando a incerteza.
- T0+47d · fase 3 · ⚠ motorista exposto e não ensaiado, mortes conhecidas são de motorista: decisão do engenheiro: contenção para motorista (prioridade de reposição, adesão, transporte alternativo) e ensaio/dados existentes de inflador de motorista na rodada 04. Aceite de risco: direção, até haver dados de motorista; reverte-se por retificação.
- T0+47d · fase 3 · ⚠ causa física com 3 elos medidos mas a ordem umidade -> inchaço não foi testada por intervenção: decisão: TESTE de envelhecimento acelerado na rodada 04.
- T0+26d · fase 3 · ⚠ dado de rastreabilidade/idade das unidades anômalas pode não existir (R-02-2b/d sem dado): mudança de destinatário (rastreabilidade/produção) e de forma (TESTE no propelente). Decisão do engenheiro: seguir.
- T0+26d · fase 3 · ⚠ risco: variáveis confundidas (região × idade × planta/lote) ainda não desacopladas: não adotar causa; decisão do engenheiro: contenção por ambiente e idade enquanto desacopla.
- T0+1d · fase 3 · ⚠ dado de lote, datas e reparo inexistente: mudança de forma, de ARTEFATO para TESTE novo e histórico de relatos; decisão do engenheiro: seguir.
- 2026-11-04 · check · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-04 · check · 1 alerta(s) de portão: Ordem das fases ×1
- T0+0d · fase 0-2 · rodada 01 cobre Fases 0 a 2 de modo abreviado (incidente); Fase 2 retroativa. Decisão: seguir.
- T0+0d · fase 1 · ⚠ domínio composto (complicado,caotico); decisão do engenheiro: contenção interina e investigação em paralelo, aceite de risco: o engenheiro/direção, até a definição de escopo, reverte-se com retificação do alerta.
- T0+0d · fase 3 · ⚠ cinco hipóteses abertas sem evidência; decisão do engenheiro: coletar discriminantes na rodada 01 antes de qualquer conclusão.
