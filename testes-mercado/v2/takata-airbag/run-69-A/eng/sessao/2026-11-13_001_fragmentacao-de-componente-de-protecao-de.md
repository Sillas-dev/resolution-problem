---
id: 2026-11-13-001
titulo: "Fragmentacao de componente de protecao de ocupantes ao acionar em veiculos antigos"
criado: 2026-11-13
fase: 6
status: encerrada
dominio_cynefin: complicado,caotico
modo: incidente
contencao: ativa
tags: []
---

# Fragmentacao de componente de protecao de ocupantes ao acionar em veiculos antigos

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.
> Simulação: o "usuário" sou eu (engenheiro); só uso o briefing e respostas do Mundo. Relógio do caso: T0+0d.

## Resumo bruto do problema
Briefing: "um dispositivo de proteção dos ocupantes, que deve ser acionado numa colisão, vem se partindo ao disparar: o recipiente metálico interno se fragmenta e lança estilhaços contra quem está sentado perto, com lacerações graves e, em alguns casos já conhecidos, morte." Seis casos confirmados nos últimos meses. Poucas semanas para dizer o que acontece e o que fazer com a frota. [fato — briefing]

## Contexto
- Quem é afetado: ocupantes sentados perto do dispositivo, em veículos com mais de dez anos, marcas e modelos diferentes. [fato — briefing]
- Onde acontece: casos vieram de poucos lugares do país. [fato — briefing]
- Quando começou / frequência / padrão no tempo: 6 casos confirmados "nos últimos meses"; data exata de cada um desconhecida (pedir). [fato/desconhecido]
- Impacto: lacerações graves e mortes (número de mortes: desconhecido). [fato parcial]
- Urgência / prazo: poucas semanas; autoridade de segurança veicular abriu apuração; pressão para decidir. [fato — briefing]
- O que já foi tentado: ações anteriores sobre o mesmo componente, com outras explicações; estes veículos ficaram fora do que foi tratado. Fornecedor "investiga". [fato — briefing]
- Evidências e dados disponíveis: só os relatos; nada mais conhecido (peças, lotes, datas, regiões: pedir).
- Quem decide / esfera: sou da área de segurança e qualidade da montadora; decisão de campo/comunicação é da direção e da autoridade (fora da minha esfera).
- Soluções flutuantes: "decidir o que fazer com a frota" (ação de campo sobre toda a frota) — não avaliada; só contenção seletiva nesta fase.
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (isolamento da simulação; pasta de casos é proibida).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] C1: aviso de segurança aos proprietários dos veículos com o mesmo tipo de componente nas localidades dos casos e em localidades de clima semelhante, orientando levar à oficina para inspeção/substituição prioritária e, até lá, adotar a precaução possível para o assento afetado | proposta T0+0d | Direção/comitê de decisões de campo da montadora (fora da minha esfera; eu recomendo) | Alarme, pico de demanda em oficinas, falta de peças; reverte com comunicado de encerramento | Escopo da população de risco definido com evidência E substituição/inspeção concluída na população, OU causa refutada com dado de campo | Não; medir por nº de veículos atendidos e novos casos na população tratada | Pode agravar: falsa sensação de segurança fora do escopo; sobrecarga que atrasa quem está em maior risco. Mitigação: escopo revisado a cada rodada; priorizar por risco. Sem teste em equipamento nesta ação |
| [contenção] C3 (proposta R2, T0+10d): campanha de substituição prioritária nos ~190 mil veículos de Flórida/Havaí/Porto Rico/Ilhas Virgens, depois nos ~260 mil do Golfo, por ordem de idade, com peça de reposição que NÃO seja do mesmo tipo (R-01-2a: reposto do mesmo tipo também rompeu); dispositivos removidos coletados com custódia | T0+10d | Comitê de segurança de produto (recomendo) | Falta de peça, filas, risco de peça de reposição inadequada; reverte reduzindo escopo se a evidência refutar o fator clima | Causa de clima/idade refutada com ensaios comparativos, OU população substituída | Não; medir por nº substituído e novos casos | Pode agravar: reposição do mesmo tipo repete o risco; priorização errada. Mitigação: exigir especificação da peça e coletar removidos. Sem teste em equipamento |
| [contenção] C4 (proposta R3, T0+28d): enquanto a peça de reposição não chega, restringir o uso do assento dianteiro de passageiro nos veículos >=9 anos de Flórida/Havaí/Porto Rico/Ilhas Virgens e do Golfo (aviso aos proprietários, revendas e locadoras), com oferta de transporte alternativo | T0+28d | Comitê de segurança de produto | Inconveniente ao uso; passageiro no banco traseiro sem as mesmas proteções do dianteiro; reverte com troca do dispositivo | Dispositivo substituído por peça de tipo diferente, ou causa refutada | Não | Pode agravar: criança/adulto mal acomodado atrás; comunicar posição segura. Sem teste |
| [contenção] C2: reter e custodiar as peças fragmentadas, os veículos dos 6 casos e unidades não acionadas retiradas em substituição, com cadeia de custódia | proposta T0+0d | Qualidade/garantia (minha área) + autoridade | Nenhum relevante; reverte liberando as peças após laudo | Laudo conclusivo aceito por montadora, fornecedor e autoridade | Não | Baixo: risco de contaminação/perda se manuseio informal |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0+0d | Briefing recebido: 6 casos confirmados "nos últimos meses"; autoridade acaba de abrir apuração | briefing | [fato] |
| (desconhecido) | Datas dos 6 casos, das ações anteriores e das mudanças de fornecedor/processo | pedir R1 | [lacuna] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Fragmentos e restos dos dispositivos dos 6 casos | Com polícia/perícia/oficina/seguradora (desconhecido) | Autoridade + qualidade | Alto risco de descarte | Não (C2 pede) |
| Unidades não acionadas da mesma população (retiradas em ações anteriores ou em reparos) | Estoque de pós-venda/fornecedor/sucata | Garantia/fornecedor | Médio | Não |
| Registros de produção, ensaios de qualificação e de lote do fornecedor; amostras de retenção | Fornecedor/montadora | Qualidade do fornecedor | Retenção contratual pode expirar | Não |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Avisar proprietários / ação de campo seletiva (C1) | Direção/comitê de produto + autoridade | Seletiva por risco já agora; ampliar com evidência | Distribuição por idade/região/lote dos casos e quase-eventos | Pedido P-01-1 |
| Ampliar ou restringir escopo das ações anteriores | Direção + autoridade + fornecedor | Rever o critério de escopo adotado antes | Registro de decisão e dados que a sustentaram | Pedido P-01-4 |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (causa técnica analisável por especialistas e ensaios) com parte caótica (exposição ativa de terceiros enquanto se investiga). `dominio_cynefin=complicado,caotico`.
- Partes do problema em domínios diferentes: exposição imediata de ocupantes (caótico → conter); causa física (complicado → análise de falha e ensaios); decisão sobre a frota e escopo (complexo/político → decisão sob incerteza com gatilho de reversão).
- Zona Stacey: perto do acordo no que se quer (parar mortes), longe da certeza de como/onde → exige investigação.
- Há exposição ativa? SIM. Quem age: direção/comitê de campo e autoridade; eu preservo evidência e recomendo. Reversível: aviso seletivo, retenção de peças. `modo=incidente contencao=ativa`.
- Métodos propostos (seletor): FTA + o que mudou + é × não é + barreiras + 5 Porquês até camada organizacional [complementar — fora da base] por ser acidente; Iceberg/loops [[Systems Thinking]] para o padrão "ação anterior com outra explicação"; bisseção/ensaio comparativo (com × sem falha) para separar variáveis confundidas. Aceito troca (simulação: sem usuário para trocar).

## Fase 2 — Declaração do problema (retroativa: contenção registrada primeiro; ver Log)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Recipiente metálico fragmenta ao acionar e fere/mata | sintoma | briefing |
| Não sabemos por que esses veículos antigos fragmentam nem quantos mais estão em risco | problema | briefing |
| Envelhecimento/ambiente degrada algo interno | causa (hipótese) | nenhuma ainda |
| "Recolher a frota" | solução disfarçada | — |
| Ações anteriores com outras explicações não cobriram estes veículos | sintoma organizacional / possível causa de escape | briefing |

### Declaração de necessidade
Buscamos identificar o mecanismo de fragmentação e a população de veículos em risco, em poucas semanas, para decidir com evidência quais veículos tratar primeiro, medido por: hipóteses fechadas com evidência por camada, população de risco quantificada por idade/região/lote e nenhum novo caso na população tratada.

### Must-have / Nice-to-have
- Must: reduzir exposição já (seletiva); preservar evidência; escopo baseado em dados; decisão revisável. Nice: mecanismo único explicando todos os casos; relação com ações anteriores esclarecida.

### Métrica e baseline
Investigação (variante): Esperávamos que o recipiente metálico contivesse o acionamento sem fragmentar; aconteceu fragmentação com ferimentos e mortes em 6 casos confirmados em poucos meses, em veículos >10 anos de várias marcas, poucas localidades; lacuna: mecanismo, população e por que ações anteriores não cobriram. Denominador de exposição (nº de veículos com o componente por idade/região/lote) desconhecido: baseline indicativo. Quem recebe a conclusão: direção/comitê de campo e autoridade.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou + é × não é + com × sem + barreiras + 5 Porquês [complementar — fora da base]; Iceberg [[Systems Thinking]].

### Iceberg (eventos → padrões → estrutura)
Evento: fragmentação em 6 veículos. Padrão: >10 anos, poucas localidades, várias marcas (componente comum?). Estrutura: [hipótese] escopo de ações anteriores definido por explicação prévia que excluiu estes veículos; verificação possivelmente delegada ao fornecedor.

### Cadeia de porquês / árvore
1. Por que feriu? Recipiente metálico fragmentou ao acionar. [fato — briefing]
2. Por que fragmentou? [hipótese] pressão interna acima do que o recipiente suporta (carga anômala) OU recipiente com resistência abaixo do projetado (defeito/degradação).
3. Por que isso aparece só com idade/em certos locais? [hipótese] degradação dependente de tempo e ambiente OU defeito concentrado em uma população de produção.
4. Por que não foi detectado/contido antes? [hipótese] escopo anterior baseado em outra explicação; sinais fracos descartados.

### O que mudou · é × não é · variáveis confundidas
- É: >10 anos, várias marcas/modelos, poucas localidades. Não é (a verificar): veículos novos; outras localidades; veículos já tratados nas ações anteriores. Com × sem falha: pedir unidades antigas que acionaram normalmente e as não acionadas.
- Variáveis confundidas: idade × clima/local × lote/data de fabricação × fornecedor × histórico de reparo (marca/modelo variam, o componente é provavelmente comum). Teste que desacopla: unidades de mesma idade de locais diferentes, e de mesmo local com lotes diferentes (R2+).

### Barreiras (queijo suíço) e "por que escapou?"
Barreiras a mapear: qualificação do projeto (envelhecimento), controle de lote, ensaio de vigilância de unidades em campo, análise de reclamações/quase-eventos, escopo das ações anteriores. Origem × detecção: pendente de evidência.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Degradação com tempo e ambiente do conteúdo interno altera o comportamento do acionamento (sobrepressão) e rompe o recipiente [hipótese] (origem INTUICAO; reconheço possível viés) | Casos concentrados em locais de clima severo; unidades não acionadas dessas regiões com comportamento/composição alterados | Casos sem relação com clima/idade; unidades antigas de todas as regiões idênticas às novas | Dados de campo por local/idade (P-01-2) e depois ensaio comparativo | Garantia/pós-venda; laboratório de falhas | Interno, dias | Alta | aberta; REFORÇADA R1: 6/6 casos em Flórida/Porto Rico (R-01-2a), mas colada a idade (variável confundida); sobrepressão confirmada (R-01-3) | R2: CONFIRMADA como fator [fato]: anomalia só com idade >=9 anos E clima quente/úmido (0/420 em clima frio com 12,1 anos; 0/600 com 6-8 anos em FL/PR; 24/1640 total), umidade do propelente 0,20-0,35% nas anomalias vs 0,08-0,12% no controle (R-02-2a, R-02-2c, R-02-4a). Causalidade da umidade ainda correlacional |
| H2 Defeito de fabricação do recipiente metálico (material, espessura, soldas, inclusões) em população específica [hipótese] (INTUICAO) | Origem da fratura no metal com defeito; concentração em lotes/data de fabricação | Fratura sem defeito metálico; sem concentração por lote | Análise de fratura dos fragmentos (P-01-3) | Laboratório de análise de falhas; qualidade do fornecedor | Interno/formal, 1-3 semanas | Alta | REFUTADA para os corpos examinados (R-01-3: fratura dúctil de sobrecarga, sem fadiga/corrosão/trinca/solda, resistência dentro do projeto); ressalva: N, espessura e microestrutura não informados |
| H3 Defeito de processo na produção do conteúdo interno (densidade, mistura, umidade na origem) em certos lotes/planta [hipótese] (INTUICAO) | Registros de lote com desvio; casos agrupados em data/planta | Casos dispersos em lotes sem desvio | Registros de produção/ensaios de lote (R2) | Qualidade do fornecedor, projetista | Formal, semanas | Média | aberta; casos em >=3 anos de produção (R-01-2a) enfraquecem defeito de um lote único; lote/fábrica sem dado | R2: REFUTADA como causa principal: anomalias em lotes de 2001-2004, nenhum lote com mais de 4, razão semelhante entre plantas EUA/México, densidade inicial dentro da especificação, aceite de lote passou (R-02-2a, R-02-3b). Ressalva: 9% sem data de lote, prensagem 2001-2002 incompleta |
| H4 Escape organizacional: ações anteriores com escopo e explicação inadequados; sinais ignorados/limiar; verificação delegada ao fornecedor [hipótese] (INTUICAO) | Registro de decisão, relatórios de auditoria e quase-eventos prévios | Escopo bem fundamentado em dados que excluíam estes veículos | Registros de decisão/auditoria (P-01-4) | Auditoria interna/qualidade/segurança; comitê de campo | Interno, dias | Alta | PARCIALMENTE CONFIRMADA [fato]: montadora adotou a posição do fornecedor a cada campanha e só ampliou após novas rupturas (R-01-4a); sem dados de sustentação nem de exclusão (R-01-4a/b/c/d) | R2: reforçada: 2 de 6 relatórios de validação entregues omitem eventos de pressão alta/ruptura presentes nos arquivos originais ("dados não validados", R-02-3a); sem dado sobre por que o projeto não impedia/detectava (R-02-3c) |
| H5 Fator pós-venda: reparos/peças de reposição fora de especificação, acionamento prévio parcial ou colisão anterior nos veículos dos casos [hipótese] (INTUICAO) | Casos com histórico de reparo/reposição comum | Casos com peça original sem intervenção | Histórico de cada veículo (R2) | Oficinas, seguradora, garantia | Interno, dias | Baixa | REBAIXADA: 4/6 com inflador original; nos 2 com módulo substituído o inflador era do mesmo tipo e mais novo e também rompeu (R-01-2a): reposição do mesmo tipo não protege; reparo não é causa |

### Atualização R2 (evidência R1, relógio T0+10d)
- Mecanismo físico [fato, R-01-3]: sobrepressão da câmara, não defeito do metal. Pergunta passa a ser: por que a pressão de câmara fica acima do normal nestes inflador(es)? H1 (degradação ambiente/tempo) vs H3 (defeito de produção do material gerador de gás) vs desenho sensível a clima.
- É × não é [fato, R-01-2a]: é Flórida/Porto Rico, 10-13 anos, MY2001-2004, >=3 anos de produção, colisão 25-55 km/h com acionamento comandado normal. Não é: colisão severa (a sobrepressão não vem do impacto), um único ano de produção, um único modelo/marca.
- Taxa indicativa [hipótese de cálculo]: 6 casos em ~190 mil veículos de clima quente/úmido nos EUA em alguns meses; denominador por idade desconhecido. Casos em outras regiões: sem dado (não confirmado que "não é").
- Confundidas: idade × clima (todos velhos e todos no mesmo clima) × lote (sem rastreio). Separa: ensaio de unidades não acionadas por região × idade (e as do módulo reposto, mais novas, no clima quente).
- Barreiras [fato parcial]: projeto/qualificação (não vista; pedir dados brutos); controle de lote (sem rastreio de lote no campo, R-01-2a); vigilância de campo (coleta de exemplares iniciada após ruptura no Japão e em Porto Rico, R-01-2b; sem registro de quase-eventos); decisão de escopo (posição do fornecedor, reativa, R-01-4a); auditoria/avisos prévios (sem dado, R-01-4c/d). Por que escapou [hipótese forte]: escopo definido pela explicação do fornecedor, sem dado próprio; região quente/úmida não priorizada.
- Itens novos não explicados: por que só 6 casos em ~190 mil (taxa baixa: cauda de população degradada?); reposto mais novo também rompeu (quão novo?); por que ensaios de resistência do corpo estão no projeto mas a pressão excede.

### Atualização R3 (evidência R2, relógio T0+28d)
- Mecanismo [fato com ressalva]: unidades >=9 anos em clima quente/úmido ganham umidade no propelente principal (0,20-0,35% vs 0,08-0,12%), e as anomalias mostram subida abrupta e inclinada da pressão no meio da queima (pico 80-100 MPa vs normal ~40), rompendo o corpo (R-02-2a, R-02-4a, R-02-2c). Interação idade × clima: nenhum dos dois sozinho gera anomalia na amostra (0/420 frio, 12 anos; 0/600 quente, 6-8 anos). Taxa nas peças coletadas: 24/1640 (1,5%); >=13 anos 13/510 (2,5%); FL 1,5%, PR 2,6%. Viés: peças vêm de programa de coleta de veículos "considerados em risco" (R-01-2b), taxa não generaliza sem amostragem aleatória.
- Hipóteses novas: H7 desenho/validação não capturou a degradação (dados de 2 de 6 relatórios omitidos, R-02-3a) [fato parcial]; H8 caminho de entrada da umidade (permeabilidade do selo/montagem vs propelente higroscópico sem barreira) [hipótese, sem dado: R-02-3c].
- Variáveis confundidas restantes: umidade do propelente × tempo de exposição a temperatura/ciclos térmicos (sem separar); umidade como causa direta vs marcador. Teste que separa: condicionar unidades novas a faixas de umidade e ensaiar (P-03-3).
- Escopo geográfico: sem dado para Golfo (260 mil), Geórgia etc. (P-03-2). Rupturas anteriores no Japão (sucata) sugerem outros climas úmidos.
- Evento público T0+12d: 7 montadoras anunciam ações em >3 milhões de veículos; fornecedor diz acreditar que umidade excessiva pode estar relacionada [fato público]; coerente com os ensaios. Evento T0+14d (peça incorreta em outro modelo) tem outro modo de falha; não explica este caso [fato público].
- Contenção: C3 executada; fila por idade, exposição cai mais por peça trocada que em ordem aleatória (R-02-1b); sem efeito observável nos indicadores de novos casos (R-02-1a/c/d), prematuro.

### Atualização R4 (evidência R3, relógio T0+33d)
- Gradiente geográfico [fato]: frio 0/420; intermediária 1/300 (0,3%); quente/úmido FL 1,5%, PR 2,6%, Golfo 6/400 (1,5%, concentradas no litoral/Houston), HI 1/230 (R-02-2a, R-03-2a/b). Compatível com umidade ambiente como fator; escopo precisa incluir o Golfo litorâneo.
- Contenção C4: eficaz só para o banco dianteiro direito, adesão 35-50%, motorista sem proteção (R-03-1a). Lacuna: o inflador do motorista (mesmo fornecedor/período) foi ensaiado? Casos: qual assento? Sem dado ainda.
- Sem dado: umidade por região/idade; dose-resposta (P-03-3 não existe); especificação e aprovação na montadora (R-03-4): H4/H7 com "ausência de registro de verificação" como achado.
- Hipótese H8 (entrada da umidade) segue sem dado de projeto.

### Atualização R5 (evidência R4, relógio T0+43d)
Pedidos R4 e resultados (mudou o ranking? quase nada): P-04-1 ACAO reforço de adesão executada, sem efeito observável (R-04-1a/b/c; fila por idade já em vigor, por local sem efeito observável); P-04-2 ARTEFATO motorista: 540 infladores de motorista (batwing) de FL/PR/HI, 0 rupturas, 3 (0,6%) com pico >=15% acima da mediana do lote novo, sem dado por local/idade/umidade (R-04-2a/b/c) → H9 parcial: motorista bem menos afetado, não excluído; P-04-3 CONSULTA agência: campanhas regionais só FL/HI/PR/VI; agência considera ampliar ao litoral úmido do Golfo; fornecedor entrega dados gradualmente; conferência contra originais: sem dado (R-04-3a/b/c/d); P-04-4 FORMAL condicionamento por umidade: sem dado em T0+43d, prazo aceito T0+50d (R-04-4a/c); desenho: vedações O-ring, iniciador com vedação plástica e fita sobre os bocais; sem secante no inflador da família; como a umidade entra: sem dado (R-04-4b) → H8: ausência de secante [fato]; via de entrada [hipótese].
Lacuna de escopo [fato]: o Golfo litorâneo (5/6 anomalias em 400, R-03-2a) está fora das campanhas regionais (R-04-3c). Ação: ampliar já (R5).

### Artefato discriminante e plano de coleta
- Artefato discriminante: dados de campo por caso (local, idade, data de fabricação/lote, histórico) + análise de fratura dos fragmentos (separa H1 de H2/H3: degradação vs defeito de metal).
- Já existe e posso pedir de graça: relatórios de ocorrência/garantia, registros de decisão das ações anteriores, laudos preliminares do fornecedor/autoridade.
- Após 4 pedidos sem mudar o ranking: a listar.

### Pedidos e log de consultas
| Rodada | Pedido | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| R1 | P-01-1 ACAO aviso seletivo (C1) | Direção/comitê de campo | contenção (todas) | baixo, imediato | sim | Executada; sem efeito observável nos indicadores (R-01-1a/b); reação da direção/autoridade: "não sei" (R-01-1c) | n/a | Efeito inconclusivo (cedo; sem indicador definido) |
| R1 | P-01-2 ARTEFATO dados de campo dos casos | Garantia/pós-venda | H1 vs H2/H3/H5 | baixo, dias | existe, informal | 6/6 em Flórida/Porto Rico, 10-13 anos, MY2001-2004, >=3 anos de produção, 2/6 com inflador reposto do mesmo tipo; população EUA ~2,0 M (190 mil FL/HI/PR/VI; 260 mil Golfo); lote/fábrica/data/idade da população/quase-eventos: sem dado (R-01-2a..d) | Sim: H1 sobe (colada a idade), H5 cai, H3-lote único cai | Lote/fábrica não rastreados no registro de campo |
| R1 | P-01-3 TESTE análise de fratura dos fragmentos | Laboratório de falhas do fornecedor | H1/H2/H3 | médio, 10d | sim | Fratura dúctil de sobrecarga; sem defeito no metal; pressão de câmara bem acima do normal (R-01-3); N/espessura/microestrutura: sem dado | Sim: H2 refutada; causa física = sobrepressão da câmara | Poder: N não declarado |
| R1 | P-01-4 ARTEFATO registro de decisão das ações anteriores | Qualidade/segurança/auditoria | H4 | baixo, dias | existe | Montadora adotou a posição do fornecedor; ampliações reativas; sem dados, sem relatórios de auditoria/avisos prévios (R-01-4a..d) | Sim: H4 sobe | Ausência de registro é achado em si |

| R2 | P-02-1 ACAO C3 substituição prioritária por região/idade, peça de tipo diferente, custódia | Comitê/executora | contenção; gera amostras p/ H1 vs H3 | médio, semanas | sim | pendente | — | — |
| R2 | P-02-2 ARTEFATO resultados existentes de ensaios em tanque dos exemplares coletados | Laboratório de materiais do fornecedor | H1 vs H3 | baixo | existe (coleta iniciada, R-01-2b) | pendente | — | — |
| R2 | P-02-3 FORMAL dados brutos de qualificação/produção + fábricas/anos | Engenharia/qualidade do fornecedor | H3, H4, barreira de projeto | alto, 14d | informal negado em R-01-3 | pendente | — | — |
| R2 | P-02-4 TESTE comparativo 4 grupos (N>=30, um fator por vez) | Laboratório independente/fornecedor | H1 vs H3 (idade × clima) | alto, semanas | não existe (novo) | pendente | — | — |

Resultados R2: P-02-1 executada, fila por idade reduz mais a exposição (R-02-1b), sem efeito observável em indicadores; P-02-2 totais 24/1640 por local/idade/lote/planta e umidade (individual sem dado); P-02-3 relatórios omitem eventos em 2/6, lotes dentro da especificação, sem dado sobre por que o projeto não detectava nem lista por fábrica/ano; P-02-4 grupos a, b, c respondidos (grupo d controle de umidade apenas). Mudou o ranking: sim (H1 confirmada como fator, H3 refutada, H7/H8 novas).
| R3 | P-03-1 ACAO C4 restrição de uso do assento dianteiro de passageiro | Comitê | contenção | baixo | sim | Aviso enviado; elimina exposição do banco dianteiro direito se seguido; não protege motorista; adesão 35-50% (R-03-1a) | Não; contenção parcial | Adesão baixa; motorista sem proteção |
| R3 | P-03-2 TESTE ensaio por região (Golfo e outras úmidas) e idade, N declarado | Lab fornecedor/independente | escopo, H1 | médio, semanas | não existe | Golfo 6/400 (1,5%, 5 no litoral/Houston); intermediária 1/300 (0,3%); idade e umidade por região: sem dado (R-03-2a/b/c) | Reforça H1 (gradiente) | Sem N por faixa de idade |
| R3 | P-03-3 TESTE condicionar unidades novas/jovens a faixas de umidade e ensaiar | Lab | H1 causal vs H8 | alto, semanas | não existe | Sem dado (R-03-3) | Não | Ensaio não existe: trocar para FORMAL com prazo (P-04-4) |
| R3 | P-03-4 ARTEFATO especificação de qualificação da montadora e aprovação dos relatórios | Qualidade de fornecedores da montadora | H7/H4 | baixo | existe | Sem dado nos três itens (R-03-4a/b/c) | H4 sobe: sem registro de verificação | Registro inexistente ou não retido (achado em si) |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais já viu isto: fornecedor (investiga), autoridade (apuração); demais: desconhecido, pedir.
- Quem decidiu, e com que informação: ações anteriores, desconhecido (P-01-4).

### Testes de sanidade
- Explica todos os sintomas?: nenhuma causa adotada ainda.
- Remover a causa remove o problema?: n/a.
- É acionável via terceiros?: sim (fornecedor, comitê, autoridade).
- Evita culpar pessoa?: sim, foco em processo e dados.

### Itens não explicados
- Por que só 6 casos (taxa baixa), só poucas localidades e só veículos antigos; por que ações anteriores não cobriram estes veículos; por que marcas diferentes (componente comum?).

### Causa-raiz adotada
- Causa única justificada: não aplicável (multicausal, três camadas abaixo). Causa física ADOTADA provisoriamente (R4): umidade acumulada no propelente com idade e clima quente/úmido; pendente validação causal (P-04-4).
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| física/técnica | Umidade acumulada no propelente com idade >=9 anos em clima quente/úmido gera queima anômala e sobrepressão que rompe o corpo (provisória, até P-03-3) | [fato] correlação forte (R-02-2a, R-02-2c, R-02-4a, R-01-3); causalidade direta [hipótese] | falta dose-resposta, escopo regional aleatório |
| lógica/projeto/processo | Projeto/qualificação não impedia nem detectava a degradação por umidade; 2 de 6 relatórios omitiram eventos de pressão alta/ruptura | [fato] omissão (R-02-3a); [hipótese] causa do projeto/entrada de umidade (H8) | falta P-03-3/P-03-4, dados de projeto |
| organizacional/regulatória | Montadora adotou a posição do fornecedor sem dados próprios e ampliou só após novas rupturas; sem auditoria dos dados originais | [fato] parcial (R-01-4a..d); [hipótese] sem verificação (P-03-4) | falta especificação e aprovação |

### Critério de encerramento da investigação
- O que mudaria minha conclusão?: origem da fratura, distribuição por lote/região/idade, registros de decisão.
- Já tenho essa evidência? não.
- Se não, o que falta pedir: os 4 pedidos desta rodada e, depois, ensaio comparativo de unidades não acionadas e registros de produção.
- Tolerância a risco / data-limite: baixa (terceiros expostos); contenção seletiva já, ampliação por gatilho; prazo "poucas semanas".

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz efetividade/viabilidade/aceitabilidade/custo [complementar — fora da base]; TRIZ/ERRC não usado (sem trade-off de projeto a resolver nesta fase).
### Contradições
Trocar muito, rápido, em toda a frota aumenta a proteção, mas falta peça adequada e atrasa os mais velhos nas áreas de maior risco: resolvido por fila por idade × local com gatilho de ampliação.
### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1. Não fazer nada além do fornecedor investigar (solução flutuante; inaceitável: mortes e 1,5-2,6% de anomalia em peças coletadas nos locais de maior risco).
2. Recolher toda a frota igualmente, sem prioridade.
3. Substituição seletiva por idade × clima (FL/HI/PR/VI e litoral do Golfo, depois Golfo todo e regiões intermediárias por gatilho), peça de tipo diferente, lado passageiro e lado motorista, com vigilância aleatória por região e idade.
4. Substituir apenas por peça do mesmo tipo (rejeitada: o reposto do mesmo tipo e mais novo também rompeu, R-01-2a).
5. Desabilitar o dispositivo nos veículos de maior risco (rejeitada como regra geral: remove a proteção do ocupante em colisão).
6. Contenção interina: restrição do assento dianteiro de passageiro até a troca (C4; parcial, adesão 35-50%, não protege o motorista).
7. Eliminar a causa no projeto: material sensível à umidade/secante, vedação, corpo que não fragmente (longo prazo, outro mecanismo independente do propelente).
Interina: C1, C3, C4 e ampliação ao Golfo litorâneo; critério de retorno ao serviço: dispositivo trocado por peça de tipo diferente e validada.
### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |
| 3 seletiva | alta | média (peças, filas) | média | alto | filas, alarme | recomendada |
| 2 total sem prioridade | média | baixa | alta | muito alto | atrasa os mais velhos | rejeitada |
| 4 reposição mesmo tipo | baixa | alta | alta | médio | repete o risco | rejeitada |
| 1 nada | nula | alta | baixa | zero | mortes | rejeitada |
### Solução(ões) escolhida(s)
Opção 3 + opção 6 até a troca + opção 7 como barreira independente de longo prazo, com revisão independente de projeto e de dados do fornecedor (a recomendação ao comitê e à autoridade, fora da esfera da qualidade). Corrigir o gatilho achado (umidade) não encerra o risco: assumir defeito latente adicional (lado do motorista, via de entrada da umidade, outras famílias).

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Não aplicável: validação da causa por pedidos TESTE (sem scripts).
### Experimentos
Validação da causa: ensaio de condicionamento por umidade com controle negativo (seco) e positivo (anomalia conhecida), N>=30 por grupo; ensaio do lado do motorista por idade, N>=100; amostragem aleatória por região. Critério ANTES: a causa umidade é validada se a taxa e o pico de pressão crescem com a umidade e o grupo seco não apresenta anomalia; refutada se não houver gradiente.
### Resultados
R5 (T0+65d): ensaio de condicionamento: sem dado (não entregue); motorista por idade: sem dado (R-05-2, R-05-3a/b). Evento público T0+50d: morte na Malásia com fragmento de inflador de motorista a 30 km/h (lado do motorista pode romper).
### Decisão (perseverar / pivotar / parar)
Perseverar nas ações reversíveis; incluir o lado do motorista na prioridade nas áreas úmidas; manter a causa física como adotada provisoriamente, sem validação experimental.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicadores: novos casos por região/idade; taxa de anomalia e umidade em amostra aleatória por região e faixa de idade (limiar: qualquer anomalia em região/idade ainda sem campanha amplia o escopo); adesão e fila de troca semanais; divergências entre dados originais e relatórios. Dono: comitê de segurança de produto; ação ao desvio: ampliar escopo e informar a autoridade.
### Automação / padronização (opcional)
### Resultado final
Causa física adotada provisoriamente (umidade × idade × clima); projeto sem secante e validação com eventos omitidos; escopo reativo baseado no fornecedor. Relatório final entregue em T0+65d (limite de rodadas). Ensaio causal e lado do motorista por idade seguem abertos.
### Lições
Amostra de ensaio enviesada pelo programa de coleta; "sem dado" repetido exige trocar forma de pedido; o lado do motorista não pode ser descartado (R5 evento público); dados originais divergem dos relatórios.
### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:
### Métodos usados
- Cynefin — classificar domínio (complicado,caótico) · FTA/o que mudou/é × não é/barreiras [complementar — fora da base] · Iceberg [[Systems Thinking]] · matriz de priorização [complementar — fora da base]

## Ciclos de reabertura
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-13 · check de fechamento · 0 alerta(s) de portão (limpo)
- 2026-11-13 · check de fechamento · 1 alerta(s) de portão: Ordem das fases ×1
- 2026-11-13 · check · 1 alerta(s) de portão: Ordem das fases ×1
- 2026-11-13 · check · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- 2026-11-13 · check · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- 2026-11-13 · check · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- 2026-11-13 · check · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- T0+0d · fase 0-1 · Incidente: risco a terceiros; `modo=incidente contencao=ativa` · decisão: contenção interina C1/C2 registrada antes de investigar a fundo; aceite de risco: direção/comitê de campo, até a próxima rodada, reverte com comunicado de encerramento.
- T0+0d · fase 2 · Fase 2 retroativa (variante investigação) · decisão: seguir; baseline sem denominador de exposição, a obter.
- T0+0d · fase 3 · Portão: hipótese única evitada (5 hipóteses); causa não adotada; decisão: seguir com 4 pedidos, um por alvo.
- T0+43d · fase 3 · Rodada 5 (última) · ranking estável (H1 reforçada pela ausência de secante; motorista menos afetado); P-04-4 sem dado até T0+43d (prazo até T0+50d): ESPERAR até T0+65d; escopo do Golfo litorâneo fora das campanhas: ACAO para ampliar já; perícia independente dos dados do fornecedor; aceite de risco: comitê de segurança de produto, até a conclusão, reverte com refutação por ensaio.
- T0+33d · fase 3 · Rodada 4 · ranking não mudou (H1 reforçada pelo gradiente); P-03-3 e P-03-4 sem dado: troco de forma (FORMAL com prazo; consulta à autoridade); contenção C4 parcial (adesão 35-50%, não protege motorista): reforço adesão e investigo motorista; aceite de risco: comitê de segurança de produto, até R5, reverte com troca ou refutação.
- T0+28d · fase 3 · Rodada 3 · ranking mudou (H1 confirmada como fator idade×clima×umidade; H3 refutada; H7/H8 novas); decisão: restringir assento dianteiro como contenção interina (C4) enquanto aguarda peças; ensaiar região e dose-resposta de umidade; pedir especificação/aprovação da montadora; aceite de risco: comitê de segurança de produto, até R4, reverte com troca do dispositivo ou refutação.
- T0+10d · fase 3 · Rodada 2 · ranking mudou (H2 refutada, H5 rebaixada, H1/H3/H4 sobem); contenção C1 sem efeito observável (cedo, sem indicador); decisão: ampliar contenção seletiva (C3) por região/idade e pedir dados brutos de qualificação e ensaios de unidades coletadas; aceite de risco: comitê de segurança de produto, até a R3, reverte reduzindo escopo se clima for refutado.
- T0+0d · fase 3 · Aviso do check R1 (causa adotada sem elo [fato]; cabeçalhos de Fase 4 vazios): decisão: nenhuma causa adotada ainda, aviso esperado na R1; seguir e revisar ao fim de cada rodada.
