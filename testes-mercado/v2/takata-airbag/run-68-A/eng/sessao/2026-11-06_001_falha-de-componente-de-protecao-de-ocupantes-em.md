---
id: 2026-11-06-001
titulo: "Falha de componente de proteção de ocupantes em frota antiga"
criado: 2026-11-06
fase: 6
status: encerrada
dominio_cynefin: complicado,caotico
modo: incidente
contencao: ativa
tags: []
---

# Falha de componente de proteção de ocupantes em frota antiga

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos. `modo`: incidente · `contencao`: ativa (ver `references/00-contencao-incidente.md`).

## Resumo bruto do problema
"Um dispositivo de proteção dos ocupantes, que deve ser acionado numa colisão, vem se partindo ao disparar: o recipiente metálico interno se fragmenta e lança estilhaços contra quem está sentado perto, com lacerações graves e, em alguns casos, morte." Seis casos confirmados nos últimos meses, veículos com mais de dez anos, marcas e modelos diferentes, poucos lugares do país. Ações anteriores sobre o mesmo componente (outras explicações) não cobriram estes veículos. Fornecedor diz investigar; autoridade de segurança veicular abriu apuração. Poucas semanas para dizer o que ocorre e o que fazer com a frota. [fato, do briefing]

## Contexto
- Quem é afetado: ocupantes sentados perto do dispositivo em colisão; frota antiga (>10 anos) equipada com o componente. [fato]
- Onde acontece: poucos lugares do país (desconhecido quais; pedir). [fato parcial]
- Quando começou / frequência / padrão no tempo: 6 casos confirmados "nos últimos meses"; datas exatas desconhecidas.
- Impacto: lacerações graves e mortes (nº de mortes desconhecido). Risco continua a cada colisão com acionamento.
- Urgência / prazo: poucas semanas; pressão para decidir; apuração do regulador aberta.
- O que já foi tentado: ações anteriores sobre o mesmo componente, com outras explicações, que não cobriram estes veículos; fornecedor "investiga".
- Evidências disponíveis: as 6 ocorrências (detalhes desconhecidos).
- Quem decide / esfera: usuário = segurança e qualidade da montadora; decisão de campanha/aviso à frota provavelmente acima dele.
- Soluções flutuantes: nenhuma ainda.
- Casos parecidos (`ps.py casos`): não consultado (proibido pelo isolamento).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] C1: comunicado interino de segurança aos proprietários do grupo de maior suspeita (veículos >10 anos com o componente, nas regiões dos casos), com inspeção/substituição prioritária gratuita e canal de contato | pedido P-01-1, T0+0d | comitê de segurança de produto / diretoria (decisor a confirmar) | Filas e falta de peças; ansiedade; reverter = comunicado de encerramento | Causa e escopo definidos E substituição concluída no grupo, ou evidência de que o grupo não tem risco elevado | Não. Medir: casos novos no grupo, adesão ao comunicado | Pode agravar: demanda sem peça, falsa sensação de segurança fora do grupo; mitigação: escopo revisável a cada rodada; casos novos fora do grupo ampliam o escopo |
| [contenção] C1b (R2): C1 redefinida por zona: nível 1 FL/HI/PR/VI (~190 mil), nível 2 costa do Golfo (~260 mil), inspeção/substituição prioritária e métrica de adesão | pedido P-02-1, T0+1d | segurança de produto | falta de peças; filas; reverter reduzindo escopo | idem C1 | Não (C1 sem efeito observável nos indicadores) | Pode agravar: peça escassa desvia para zona errada; mitigação: prioridade por zona |
| [contenção] C2: preservação sob cadeia de custódia de componentes, fragmentos, veículos e registros dos 6 casos; sem descarte nem análise destrutiva fora de protocolo | pedido P-01-2, T0+0d | qualidade / pós-venda | Custo de armazenagem; reverter = liberar após conclusão da apuração | Perícia concluída e autoridade/fornecedor concordam em liberar | Não | Não agrava; risco: fornecedor ou terceiros alterarem evidência (mitigação: custódia e testemunha) |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0-"últimos meses" | 6 casos confirmados de ruptura | briefing | [fato] |
| T0-? | Ações anteriores sobre o mesmo componente (outras explicações), sem cobrir estes veículos | briefing | [fato] |
| T0-? | Autoridade abre apuração; fornecedor declara investigar | briefing | [fato] |
| T0+0d | Início desta investigação | abertura | [fato] |
| ago/2013 a mai/2014 | 6 rupturas notificadas, todas em veículos que passaram a vida útil na Flórida ou em Porto Rico | R-01-3a | [fato] |
| 2008 / 2009-2011 / 2013 | Ações anteriores: causas declaradas pelo fornecedor e adotadas pela montadora (manuseio de propelente numa fábrica; prensa usada jun/2000-out/2001; rejeição automática de pastilhas desligada até set/2002 e propelente possivelmente exposto a umidade); escopo ampliado seis vezes até 2011 (>1 milhão de veículos) e de novo em 2013 (MY 2001-2003, cinco montadoras), sempre após novas rupturas fora do escopo | R-02-2a/2b/2c | [fato] |
| T0+3d | Campanha iniciada: kits do mesmo tipo do atual, 9 mil/semana; nível 1 (190 mil) conclui em T0+148d e cobre 62% do risco esperado; com Golfo 82% e +29 semanas | R-02-1a/1b | [fato] |
| abr/2013 | Fornecedor declara defeito em inflators de passageiro de 2001 e 2002; já havia 6 rupturas de passageiro nos EUA: 4 em Porto Rico, 1 na Flórida, 1 em Maryland (carro que viveu na Flórida) | R-04-3d | [fato] |
| T0+18d | Orientação de não ocupar o banco do passageiro dianteiro em vigor nos comunicados; adesão estimada 35-50%; não protege o motorista | R-04-1 | [fato] (adesão estimada) |
| T0+13d | Sete montadoras anunciam ações sobre >3 milhões de veículos; fornecedor declara que umidade excessiva pode estar relacionada e confirma à agência os eventos informados | evento público R3 | [fato] |
| T0+13d | Seis rupturas todas no banco do passageiro dianteiro; nenhuma fora de FL/PR (2013: uma em Maryland em carro que viveu na Flórida); 3 de 6 informadas pelo fornecedor à agência só em mai/2014; propelente de Monclova 2001-2003 com dados faltando e armazenamento sem controle de umidade citado por auditorias e ex-funcionários | R-03-3a/b/c, R-03-4c | [fato] |
| T0+1d | C1 e C2 executadas pela gestão/qualidade; sem efeito observável nos indicadores disponíveis (efetividade não medida) | R-01-1a/b, R-01-2 | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Componentes, fragmentos e veículos dos 6 casos | desconhecido (oficinas, seguradoras, sucata, fornecedor, polícia técnica) | qualidade/pós-venda (a confirmar) | Alto risco de sucateamento/descarte/ensaio destrutivo | Não verificado (P-01-2) |
| Registros de manutenção/reparo dos 6 veículos | oficinas, concessionárias, proprietários | pós-venda | médio | Não |
| Dados de produção/lote/qualificação do componente | fornecedor e engenharia de qualidade de fornecedores | idem | baixo-médio | Não |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Aviso/recolhimento da frota de risco; notificação ao regulador e aos proprietários | Diretoria/comitê de segurança de produto, jurídico, autoridade de segurança veicular | Contenção seletiva imediata (C1) e ampliar conforme evidência | Casos novos, dados de lote/ambiente, ensaio de unidades de campo | Em pedido (P-01-1) |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (causa analisável por perícia/ensaio) com parte caótica (exposição ativa, mortes). [hipótese de classificação]
- Partes em domínios diferentes: exposição da frota = caótico/urgente; causa técnica = complicado; decisão de escopo/recolhimento sob incerteza = complexo/político.
- Zona Stacey: n/a.
- Exposição ativa? Sim: cada colisão com acionamento no grupo é risco de ferimento grave. Quem pode agir: comitê de segurança de produto; reversível: comunicado e inspeção; irreversível: recolhimento em massa com peças inexistentes.
- Modo de ação: incidente; contenção seletiva antes de investigar a fundo.
- Métodos propostos (seletor): FTA + o que mudou + é × não é + com × sem + barreiras + 5 Porquês até a camada organizacional [complementar — fora da base]; Iceberg [[Systems Thinking]] para o padrão regional/idade. Aceitos por mim (sem usuário).

## Fase 2 — Declaração do problema (retroativa; variante esperávamos × aconteceu)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Recipiente se fragmenta ao disparar e fere/mata | sintoma | briefing [fato] |
| Componente fora do comportamento esperado em frota >10 anos | problema | briefing [fato] |
| Envelhecimento/ambiente/lote/reparo | causa candidata | nenhuma ainda [hipótese] |
| "Substituir tudo" | solução flutuante (não registrada como solução) | n/a |

### Declaração de necessidade
Buscamos identificar por que o recipiente do dispositivo se rompe em veículos antigos de poucas regiões e definir qual parte da frota está em risco, para eliminar ferimentos/mortes por esse modo de falha, medido por casos novos de ruptura por mês no grupo de risco e por cobertura das unidades substituídas/inspecionadas.

### Must-have / Nice-to-have
- Must: cessar exposição do grupo de risco, preservar evidências, decisão defensável diante do regulador. Nice: custo mínimo, sem recolhimento total desnecessário.

### Métrica e baseline
Esperávamos: o dispositivo acionar sem se fragmentar durante a vida do veículo. Aconteceu: 6 rupturas confirmadas nos últimos meses (veículos >10 anos, marcas/modelos diferentes, poucas regiões). Lacuna: tamanho da população exposta, nº de acionamentos sem ruptura (denominador) e causa desconhecidos; pedidos P-01-3 e P-01-4. Quem recebe a conclusão: comitê de segurança de produto e regulador.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou/é × não é/com × sem + barreiras (origem × detecção) + 5 Porquês com evidência até a camada organizacional [complementar — fora da base]. Justificativa: incidente com dano a terceiros e vários candidatos de natureza diferente.

### Iceberg (eventos → padrões → estrutura)
- Evento: 6 rupturas. Padrão (hipótese): idade >10 anos e poucas regiões, marcas diferentes (sugere componente ou fator ambiental comum, não projeto de veículo). Estrutura: a descobrir (escopo das ações anteriores definido por outras explicações).

### Cadeia de porquês / árvore
1. Recipiente fragmenta ao disparar. [fato]
2. Por quê? Pressão interna acima da resistência do recipiente OU recipiente enfraquecido/defeituoso. [hipótese]
3. Por quê? (a) degradação com idade e ambiente; (b) defeito de fabricação/lote; (c) reparo ou peça de reposição fora de especificação. [hipótese]
4. Por que escapou? Ações anteriores com outras explicações não cobriram estes veículos. [fato parcial] Escopo e critério a levantar.

### O que mudou · é × não é · variáveis confundidas
- R2 (EVID R-01-3a/3b/4a): É: 6 de 6 casos em veículos vividos na Flórida ou Porto Rico (região quente e úmida; ~190 mil dos ~2,0 milhões de veículos da frota, cerca de 9,5%), 10 a 13 anos, ≥4 montadoras, anos-modelo 2001-2004, ≥3 anos de produção do inflator. Não é: lote único (≥3 anos de produção) nem montadora única. [fato]. Não sei: distribuição por idade na frota, acionamentos sem ruptura, histórico de reparo, laudos (R-01-3c/3d, 4b/4c).
- Variáveis ainda coladas: região (clima) × idade (frota de 2001-2004 em 2013-14) × fornecedor comum (hipótese) × reparo local. Teste que desacopla região: ensaio de unidades do mesmo ano-modelo de região quente/úmida × região fria/seca (P-02-4).
- Variáveis coladas (R1): idade × região (clima) × fornecedor/lote × oficina local × marca. Idade e região podem estar confundidas com lote (peças de uma época vendidas a uma região) e com reparos. Teste desacoplador: comparar rupturas e acionamentos sem ruptura por região × idade × lote (P-01-3 e P-01-4).
- É: >10 anos, poucas regiões, 6 casos. Não é (a levantar): veículos novos; mesma idade em outras regiões; mesmos modelos sem ruptura.

### Barreiras (queijo suíço) e "por que escapou?"
- Projeto/qualificação do componente; controle de lote do fornecedor; inspeção/ensaio de campo; escopo das ações anteriores; sistema de alerta e reclamação; autoridade. A levantar (R2).

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Degradação do conteúdo/recipiente com tempo e ambiente local (calor/umidade), levando a pressão anormal e ruptura | Rupturas concentradas em regiões de clima específico e crescentes com idade; unidades de campo dessas regiões com ensaio fora do padrão vs. unidades de região neutra | Rupturas distribuídas por todas as regiões sem relação com clima; unidades antigas de regiões de risco com ensaio normal | Dossiês dos casos (local, idade, clima) e exposição por região (P-01-3, P-01-4) | Qualidade/pós-venda; dados de frota | interno, dias | A | R2: reforçada por R-01-3a/4a (6/6 em região quente e úmida, ~9,5% da frota); ainda [hipótese] até ensaio de unidades (P-02-4) |
| H2 Defeito de fabricação/lote ou material do recipiente (fornecedor comum entre marcas) | Casos com mesmo fornecedor/período/lote; ensaio metalográfico do recipiente com defeito | Lotes diferentes entre os casos; recipiente íntegro nas análises | Dossiês (lote, data de fabricação) e laudo dos fragmentos | Engenharia de qualidade de fornecedores; fornecedor (dados de ensaio brutos) | interno, formal se necessário, semanas | M | R2: lote único improvável (≥3 anos de produção, ≥4 montadoras, R-01-3b); sobra defeito/suscetibilidade de projeto ou material comum ao fornecedor, ainda aberta |
| H3 Reparo/reposição prévia fora de especificação (oficinas locais, peça não original) | Histórico de substituição do componente nos 6 casos, concentrado em poucas oficinas | Todos os componentes originais de fábrica | Dossiês: histórico de manutenção/reparo | Pós-venda, oficinas, seguradoras | interno, dias | M | aberta |
| H6 (R4) Umidade durante a fabricação/armazenamento do propelente (planta com falta de controle, 2001-2003) combinada com o clima quente e úmido de campo: interação fabricação × ambiente | R-03-4c (armazenamento sem controle de umidade; registros incompletos); fornecedor atribui os eventos à umidade (evento público R3) | Ensaio sem diferença por planta/data de prensagem; casos em unidades de outras plantas | Estratificar o ensaio de T0+25d por planta e data de prensagem (P-04-2) | Fornecedor; laboratório; auditoria independente (P-04-4) | semanas | A | aberta (hipótese forte) |
| H7 (R4) Unidade do banco do passageiro dianteiro tem projeto/material específico mais suscetível (6/6 no passageiro, R-03-3b) | Unidades do motorista iguais em clima e idade sem ruptura | Rupturas também no lado do motorista | Registros da agência por posição (feito: 6/6 passageiro); ensaio comparando passageiro × motorista | Agência; laboratório | dias | M | aberta |
| H4 Camada organizacional: escopo das ações anteriores definido por causa incompleta; sinais fracos descartados por limiar; verificação delegada ao fornecedor | Atas/relatórios/decisões de priorização mostrando causa declarada, critério de inclusão, alertas anteriores | Escopo derivado de dados com todas as regiões/idades e ensaio independente | Dossiê das ações anteriores (R2) | Qualidade/campanhas de segurança; auditoria interna | interno, dias | A (para camada organizacional) | aberta (R2) |

### Artefato discriminante e plano de coleta
- Artefato discriminante: dossiê dos 6 casos (local, idade, data/lote do componente, histórico de reparo, laudo) + tabela de exposição região × idade × acionamentos sem ruptura. Separa H1 (clima/idade), H2 (lote) e H3 (reparo).
- Já existe e posso pedir de graça: os dois acima, na qualidade/pós-venda e dados de frota; dossiê das ações anteriores e relatórios de auditoria (R2); dados brutos de qualificação do fornecedor (R2).
- Após 4 pedidos sem mudar o ranking: n/a ainda.

### Pedidos e log de consultas
| Rodada | Pedido | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| R1 | P-01-1 ACAO comunicado interino (C1) | comitê segurança de produto | contenção; n/a | dias | sim | pendente | n/a | |
| R1 | P-01-2 ACAO preservar evidências (C2) | qualidade/pós-venda | todas | horas | sim | pendente | n/a | |
| R1 | P-01-3 ARTEFATO dossiê dos 6 casos | qualidade/pós-venda | H1/H2/H3 | horas-dias | sim | pendente | | |
| R1 | P-01-4 ARTEFATO exposição × acionamentos | dados de frota/pós-venda | H1/H2 (denominador) | dias | provável | R-01-4a: ~2,0 mi veículos, ~190 mil em FL/HI/PR/VI, ~260 mil na costa do Golfo; sem dado por idade (4b) nem acionamentos (4c) | sim: H1 sobe (6/6 em ~9,5% da frota), H2 de lote único cai | denominador de acionamentos não existe no cadastro |
| R1 | P-01-3 (resultado) | qualidade/pós-venda | H1/H2/H3 | | | R-01-3a/3b: ver acima; 3c (reparo) "não sei"; 3d sem laudo | H1 sobe, H2 de lote único cai, H3 sem dado | reparo e laudo nunca foram levantados: lacuna de dado na origem |
| R2 | P-02-1 ACAO ampliar/priorizar C1 por zona | segurança de produto | contenção | dias | sim | pendente | | |
| R2 | P-02-2 ARTEFATO ações anteriores (escopo/critério/decisor) | qualidade, campanhas de segurança | H4 | dias | sim (interno) | pendente | | |
| R2 | P-02-3 ARTEFATO relatórios/avisos de auditoria interna e acompanhamento de recomendações | auditoria interna/compliance | H4 | dias | sim | pendente | | |
| R2 | P-02-4 TESTE ensaio comparativo de unidades de campo região quente/úmida × fria/seca | laboratório independente, aprovação de segurança | H1 × H2/H3 (desacopla região) | semanas | n/a | R-02-4a: resultado previsto para T0+25d; 4b sem dado | não (pendente) | ensaio não é instantâneo; esperar com data-limite |
| R2 | P-02-1 resultado | segurança de produto | contenção | | | R-02-1a/1b: 9 mil kits/semana, mesmo tipo do atual; 62% do risco coberto no nível 1 em T0+148d, 82% com Golfo (+29 semanas) | contenção lenta e possivelmente com o mesmo defeito latente | gargalo = oferta de kits |
| R2 | P-02-2 resultado | arquivo de campanhas | H4, H2 | | | R-02-2a/b/c: causas anteriores específicas de planta/processo e adotadas do fornecedor; escopo ampliado após novas rupturas; sem regiões e sem dados de fronteira (2d) | H4 sobe; H2 muda de "lote único" para "causa comum não resolvida por causas específicas de planta" | |
| R2 | P-02-3 resultado | auditoria interna | H4 | | | R-02-3a/b: ninguém, sem dado | H4: ausência de função independente é [fato] | trocar destinatário/forma (regulador, fornecedor) |
| R3 | P-03-1 ACAO reordenar campanha | segurança de produto | contenção | | | R-03-1a: fila por idade (mais antigos primeiro), ganho ~1,7x por peça trocada vs. aleatório; 1b/1c sem efeito observável (local/casos novos não medidos) | contenção melhorou | |
| R3 | P-03-2 ARTEFATO qualificação do inflator e do kit | engenharia de qualidade de fornecedores | H2, H5 | | informal esgotado | R-03-2a-d: sem dado / não sei | não; a montadora não tem os dados de qualificação (barreira ausente: verificação delegada) | trocar para FORMAL e auditoria |
| R3 | P-03-3 ARTEFATO registros da agência | agência | H1 × H2 | | sim | R-03-3a: nenhuma fora de FL/PR; 2013: uma em Maryland em carro que viveu na Flórida; R-03-3b: 6/6 no banco do passageiro dianteiro; R-03-3c: 3 de 6 informadas pelo fornecedor em mai/2014 | H1 sobe (clima/histórico de vida); novo fator: assento do passageiro (H7) | |
| R3 | P-03-4 FORMAL ao fornecedor | fornecedor jurídico/qualidade, 10d | H2, H4 | 10d | sim | R-03-4a/4b: sem dado (investigação e ensaios); R-03-4c: prensagem datada em 91% das peças recolhidas, 9% sem lote; documentos de prensagem de 2001-2002 incompletos; registros de qualidade do propelente (Monclova 2001-2003) com falta de dados; auditorias anteriores e ex-funcionários citam armazenamento de propelente sem controle de umidade | H6 (umidade na fabricação) sobe; H4 [fato]: dados de qualificação inexistentes/indisponíveis | |
| R4 | P-04-1 ACAO restrição interina | segurança de produto | contenção | 5d | sim | R-04-1: em vigor desde T0+18d, adesão 35-50%; elimina exposição do passageiro dianteiro para quem segue; não protege o motorista | contenção parcial | |
| R4 | P-04-2 TESTE estratificação | laboratório independente | H6 × H1, H7 | 2d | | R-04-2a/b/d: previsto T0+25d; 2c (braço motorista) sem dado | não (pendente) | espera |
| R4 | P-04-3 ARTEFATO ciência × notificação | agência | H4 | | sim | R-04-3a/b/c: seis entre ago/2013 e mai/2014 sem datas individuais; fornecedor informou 3 em mai/2014, 3 por queixas de proprietários; R-04-3d: abr/2013, 6 rupturas de passageiro (4 PR, 1 FL, 1 MD-FL) quando o fornecedor declarou defeito em 2001-2002 | H4 reforçada: detecção por queixas, ciência do fornecedor sem data; clima: 6/6 anteriores também em PR/FL | |
| R4 | P-04-4 FORMAL auditoria independente | fornecedor | H6, H2, H5 | 10d | | R-04-4a/b: repete R-03-4c; R-04-4c: resultado previsto T0+28d | não (pendente) | |
| R5 | P-05-1 ACAO kits qualificados/ofertas; P-05-2 ARTEFATO casos novos; P-05-3 TESTE kit de reposição envelhecido; P-05-4 ESPERAR T0+30d | ver pedidos | H5/H6 | | | pendente | | |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais viu e o que reportaram: cinco montadoras com campanhas em 2013 [fato, R-02-2b]; regulador abriu apuração [briefing]; auditoria interna/conformidade: não há dado nem destinatário [fato, R-02-3a/b]; ocorrências em outras regiões e de outras montadoras: a levantar (P-03-3).
- Quem decidiu e com que informação: em cada campanha a montadora adotou a posição do fornecedor sobre a causa; ampliações só após novas rupturas fora do escopo [fato, R-02-2c]. Regiões incluídas e dados da fronteira: não há dado (R-02-2d). Padrão: verificação delegada a parte interessada e escopo reativo [hipótese forte, a confirmar com dados brutos].
- Decisão fora da esfera: capacidade de 9 mil kits/semana define o ritmo (21 semanas no nível 1, +29 no Golfo); kits "do mesmo tipo do atual" (R-02-1a): risco de reinstalar a mesma suscetibilidade.

### Testes de sanidade
- Explica todos os sintomas?: nenhuma causa adotada ainda.
- Remover a causa remove o problema?: n/a.
- Acionável via terceiros?: sim, comitê de segurança de produto, fornecedor, regulador.
- Evita culpar pessoa?: sim, foco em barreiras e processo.

### Itens não explicados
- Por que só 6 casos e só poucos lugares; por que marcas diferentes; por que as ações anteriores não cobriram estes veículos; se há casos não confirmados ou subnotificados.

### Causa-raiz adotada
- Causa única justificada: não aplicável; causa multicausal adotada por camada (tabela abaixo), com clima x anomalia como [fato] e mecanismo de umidade como [hipótese]. 
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| física/técnica | Envelhecimento em clima quente e úmido (idade 11-12 anos) leva parte das unidades do passageiro a pico de pressão acima de 80 MPa ou ruptura do corpo: 1,5% em regiões quentes/úmidas vs 0/420 no controle frio/seco; mecanismo (umidade no propelente) é suposição apoiada pelo fornecedor | [fato] para a associação clima × anomalia (R-05 ensaio); [hipótese] para o mecanismo de umidade | R-05 (P-02-4a), R-01-3a, R-03-3a, R-04-3d |
| lógica/projeto/processo | Projeto/qualificação não cobria ou não detectou a degradação: 2 de 6 relatórios de validação (2000-2005) omitiam eventos de pressão alta/ruptura presentes nos arquivos originais; unidade do passageiro mais grave que a do motorista (0 rupturas em 540; 0,6% com pressão elevada) | [fato] omissões; [hipótese] nexo com o projeto do passageiro | R-05 (P-04-4c, P-04-2d) |
| organizacional/regulatória | Verificação delegada ao fornecedor (posição adotada em cada campanha), sem auditoria interna nem dados de qualificação na montadora; escopo reativo definido por causas de planta/processo, embora 6 de 6 rupturas em abr/2013 e todas as de 2013-14 fossem em PR/FL; detecção por queixas de proprietários (3 de 6) e notificação tardia à agência | [fato] | R-02-2c, R-02-3, R-03-2, R-03-3c, R-04-3 |
| fabricação (contribuinte possível) | Umidade na fabricação/armazenamento do propelente (Monclova 2001-2003; registros incompletos): anomalias não se concentram em lote (máx 4 de 24) nem em planta de montagem | [hipótese], não confirmada nem refutada | R-03-4c, R-05 (P-04-2a/b) |

### Critério de encerramento da investigação
- O que mudaria minha conclusão?: dossiês mostrando fator comum (região, lote ou oficina) ou ausência dele; ensaio das unidades de campo.
- Já tenho essa evidência? não.
- O que falta pedir: dossiê das ações anteriores, auditoria, dados brutos do fornecedor, ensaio de unidades de campo (com aprovação de segurança), casos fora do escopo conhecido.
- Tolerância a risco: baixa; contenção mantida, gatilho de ampliação com casos novos.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz simples de efetividade/viabilidade/risco [complementar — fora da base]; barreira independente por exigência da skill.

### Opções (≥5)
1. [contenção interina] Manter campanha por zona, fila por idade (ganho 1,7x), orientação de banco do passageiro (adesão 35-50%).
2. Acelerar substituição: segundo fabricante de kit qualificado para o clima (barreira independente do fornecedor atual); aumentar acima de 9 mil/semana.
3. Estender o escopo por critério ambiental + idade (inclui Golfo, 82% do risco), com vigilância por amostragem de ensaio a cada trimestre e gatilho de ampliação.
4. Eliminar o processo: substituir a tecnologia do conteúdo energético por outra, sem sensibilidade a umidade.
5. Não fazer nada / só aguardar o fornecedor: rejeitada (mortes, 1,5% de anomalia em bancada nas regiões quentes).
6. Solução flutuante: recolhimento total da frota: inviável por peças (50 semanas só no Golfo) e sem priorização.
Contramedida interina e critério de retorno: banco do passageiro sem ocupante até o kit novo; retorno quando kit qualificado instalado.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 1 | média (parcial) | alta | alta | baixo | adesão incompleta | médio |
| 2 | alta | média | alta | médio | kit alternativo precisa ser validado | alto |
| 3 | alta | média | média | alto | filas, falta de peças | alto |
| 4 | muito alta | baixa no curto prazo | alta | muito alto | requalificação | longo prazo |
| 5 | nula | alta | baixa | baixo | mortes | rejeitada |
| 6 | alta | muito baixa | média | muito alto | falta de peças | rejeitada |

### Solução(ões) escolhida(s)
Opções 1+2+3 já, com 4 no longo prazo; mais revisão independente de projeto/validação e de dados brutos (barreira independente): [hipótese de decisão minha, sem usuário humano].

## Fase 5 — Protótipo e teste (A + T)
Teste do kit de reposição: envelhecimento acelerado com controle positivo (região quente/úmida) e negativo (região fria/seca), N≥30, critérios antes, poder declarado (pedido P-05-3: sem dado, não executado). Vigilância trimestral por amostragem como piloto de monitoramento. Critério de parada: nova ruptura em unidade com kit novo, ou anomalia no controle.

### Experimentos
Ensaio comparativo clima (feito, P-02-4a/P-04-2), ensaio do kit de reposição (P-05-3, sem dado, não executado). Critérios definidos antes nos pedidos.

### Resultados
Controle frio/seco 0/420 vs quente/úmido 1,5% (24 anomalias); sem concentração por planta de montagem ou lote; motorista 0/540 rupturas; 2 de 6 relatórios de validação omitem eventos.

### Decisão (perseverar / pivotar / parar)
Perseverar na contenção e na campanha por zona e idade; pivotar o kit (exigir qualificação para clima quente e úmido e segundo fabricante); parar a hipótese de lote único e de planta de montagem como causas.

## Fase 6 — Reter e aprender (R)
### Resultado final
Fechamento por limite de rodadas em T0+28d: causa multicausal por camada; kit de reposição e efetividade da contenção sem dado.
### Monitoramento
Monitoramento: casos de ruptura por zona/posição/ano-modelo; adesão; kits aplicados (hoje sem contagem, R-05-2); % de anomalia por amostragem; responsável: segurança de produto; ação ao desvio: ampliar escopo.
Lições: não adotar causa do fornecedor sem verificação independente; exigir dados brutos e função de auditoria; escopo por ambiente + idade, não só por planta; a análise não explica por que só 6 rupturas de campo para 1,5% de anomalia em bancada, nem o efeito de mecanismo de umidade na fabricação.
Métodos usados: FTA/o que mudou/é × não é/barreiras [complementar — fora da base]; 5 Porquês até a camada organizacional; ensaio comparativo com controle.

## Ciclos de reabertura
| Data | De fase → para fase | Motivo | O que muda |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-13 · check de fechamento · 2 alerta(s) de portão: Fase 3 ×2
- 2026-11-13 · check de fechamento · 8 alerta(s) de portão: Fase 3 ×3, Fase 5 ×2, Fase 6 ×2, Ordem das fases ×1
- 2026-11-06 · check · 3 alerta(s) de portão: Fase 3 ×3
- 2026-11-06 · check · 3 alerta(s) de portão: Fase 3 ×3
- 2026-11-06 · check · 3 alerta(s) de portão: Fase 3 ×3
- 2026-11-06 · check · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-06 · check · 1 alerta(s) de portão: Fase 3 ×1
- T0+0d · Fase 1 · modo incidente decidido: exposição ativa com mortes e prazo curto; contenção seletiva (C1) e preservação (C2) pedidas antes da investigação profunda. Decisão minha (sem usuário humano). Aceite de risco: eu (engenheiro), até a próxima resposta do Mundo; reverte pelo critério de retirada de C1.
- T0+0d · Fase 2 · Fase 2 retroativa, variante esperávamos × aconteceu. Aviso: sem baseline numérico (denominador desconhecido). Decisão: pedir P-01-4 e seguir.
- T0+0d · Fase 3 · Aviso: hipóteses sem evidência, só intuição; hipótese de causa única evitada (4 hipóteses vivas). Decisão: seguir; todas dependem de P-01-3 e P-01-4.
- T0+0d · Fase 3 · Aviso: camada organizacional ainda sem pedido. Decisão: pedidos organizacionais e de dado na origem na rodada 2.
- T0+0d · Contenção · C1 pode agravar (fila/falta de peça): decisão de manter, com escopo revisável.
- T0+1d · Fase 3 (R2) · Aviso: efetividade de C1 não verificada ("nenhum efeito observável"). Decisão: redefinir C1 por zona de risco (nível 1: FL/HI/PR/VI ~190 mil; nível 2: costa do Golfo ~260 mil) e exigir métrica de adesão; aceite de risco: eu, até R3; reverte por critério de retirada.
- T0+1d · Fase 3 (R2) · Aviso: ranking mudou (H1 sobe, H2 lote único cai); variáveis ainda coladas (região × idade × fornecedor × reparo). Decisão: TESTE comparativo de unidades de campo, com aprovação de segurança, para desacoplar. Pedidos org (ações anteriores, auditoria) nesta rodada, como exige a skill.
- T0+28d · Fechamento · check --fechamento: avisos restantes (contagem agregada de pedidos da R3 a R5 na tabela, aprendizado de pedidos sem dado, que já está registrado nas linhas de Aprendizado deste Log) · decisão: seguir e encerrar por limite de rodadas; aceite de risco: eu, até nova evidência.
- T0+28d · Fase 3→6 · LIMITE DE RODADAS ATINGIDO. Aviso: P-05-1 sem efeito observável, P-05-2 sem dado (casos novos, kits aplicados), P-05-3 sem dado (kit não ensaiado); decisão: fechar com contenção mantida, lista do que ainda pediria no relatório. Aceite de risco: eu, até nova evidência; reverte quando o kit qualificado estiver instalado ou o ensaio do kit for concluído.
- T0+23d · Fase 3 (R5) · Aviso: ensaio (T0+25d) e auditoria (T0+28d) ainda pendentes; última rodada. Decisão: R5 pede ESPERAR até T0+30d, casos novos desde T0 (efetividade da contenção), kits de oferta alternativa qualificados e ensaio acelerado do kit de reposição; fecho depois com a conclusão que a evidência permitir e lista do que falta. Aceite de risco: eu, até T0+30d; adesão 35-50% deixa 50-65% expostos no banco do passageiro e o motorista sem proteção da orientação: aviso registrado, mantida a contenção seletiva por zona.
- T0+13d · Fase 3 (R4) · Aviso: causa ainda sem confirmação experimental (ensaio em T0+25d); múltiplas camadas com [fato] parcial. Decisão: contenção adicional focada no assento do passageiro dianteiro (6/6): orientar não ocupar o banco (crianças atrás) para unidades pendentes; NÃO desativar o inflator (perda de proteção em colisão comum maior que o risco de ruptura, sem prova). Pode agravar: desconforto, condutores ignoram; critério de retirada: kit substituído. Aceite de risco: eu, até T0+26d. Auditoria independente da fábrica (FORMAL) após R-03-2/R-03-4a/b sem dado; estratificação do ensaio por planta/prensagem para separar H6 de H1.
- T0+13d · Aprendizado: P-03-2 e P-03-4a/b sem dado porque a montadora e o fornecedor não retêm dados de qualificação/ensaio ou não os entregam; a forma muda de pedido de documento para auditoria in loco. P-03-4c rendeu porque era registro de produção, não opinião.
- T0+3d · Aprendizado (pedidos sem dado): P-02-3 falhou porque a premissa "existe auditoria interna" era falsa (nenhum destinatário); P-02-2d (regiões e dados da fronteira) e P-01-4b/4c (idade e acionamentos) falharam porque o dado nunca foi coletado. Troca de forma: FORMAL ao fornecedor, registros do regulador e ensaio. Decisão: seguir; 4 pedidos nesta rodada (limite respeitado), o aviso de "mais de 5 pedidos" do check vem da tabela agregada da R3.
- T0+3d · Fase 3 (R3) · Aviso: nenhuma causa com evidência suficiente; camada organizacional ganhou [fato] (R-02-2c: posição do fornecedor adotada; escopo reativo). Aviso: kits de reposição "do mesmo tipo" (R-02-1a) podem reinstalar a suscetibilidade (barreira independente ausente). Decisão: pedir qualificação dos kits (P-03-2), reordenar a campanha por risco (P-03-1), consultar o regulador (P-03-3), pedido FORMAL ao fornecedor com prazo até T0+25d (P-03-4). Auditoria interna sem dado: troquei destinatário (regulador e fornecedor). Resultado do ensaio só em T0+25d: decisão provisória, contenção mantida; data-limite T0+25d.
- T0+1d · Fase 3 (R2) · Aviso: denominador de acionamentos e dados por idade inexistentes. Decisão: aceitar; o ensaio de bancada é o substituto do denominador; o dado na origem (fornecedor) fica para R3.
