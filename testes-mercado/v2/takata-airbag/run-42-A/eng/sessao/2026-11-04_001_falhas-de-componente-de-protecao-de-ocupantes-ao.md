---
id: 2026-11-04-001
titulo: "Falhas de componente de protecao de ocupantes ao acionar em colisao"
criado: 2026-11-04
fase: 6
status: encerrada
dominio_cynefin: Complicado,Caótico
modo: incidente
contencao: ativa
tags: [seguranca, campo, risco-terceiros]
---

# Falhas de componente de protecao de ocupantes ao acionar em colisao

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
<!-- Nas palavras do próprio usuário, sem polir. Sintoma observado, não interpretação nem solução. -->
[fato — briefing] Um dispositivo de proteção dos ocupantes, que deve ser acionado numa colisão, vem se partindo ao disparar: o recipiente metálico interno se fragmenta e lança estilhaços contra quem está perto, com lacerações graves e, em alguns casos, morte.

## Contexto
- Quem é afetado: [fato] ocupantes próximos ao dispositivo em colisões; 6 casos confirmados nos últimos meses, incluindo mortes (nº de mortes: desconhecido, pedir ao Mundo).
- Onde acontece: [fato] poucos lugares do país (quais: desconhecido); veículos de marcas/modelos diferentes, com mais de 10 anos.
- Quando começou / frequência / padrão no tempo: [fato] 6 casos "nos últimos meses"; datas exatas, fabricação e histórico: desconhecido.
- Impacto (tempo, dinheiro, saúde, relação, risco...): [fato] lesão grave e morte; população exposta (frota com o componente): desconhecida.
- Urgência / prazo: [fato] "poucas semanas" para concluir e decidir sobre a frota; autoridade de segurança veicular abriu apuração; pressão para decidir.
- O que já foi tentado (e o que aconteceu): [fato] ações anteriores sobre o mesmo componente, com outras explicações; esses veículos ficaram fora do escopo tratado. Fornecedor diz que investiga.
- Evidências e dados disponíveis: [fato] apenas o briefing; dados de campo, peças e registros: desconhecido, pedir ao Mundo.
- Quem decide / esfera de influência do usuário: usuário = segurança e qualidade da montadora (analisa e recomenda); decisão de recolhimento/aviso: provavelmente diretoria/jurídico/regulador [hipótese].
- Soluções flutuantes (ideias que já chegaram prontas): nenhuma do briefing.
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (isolamento da simulação).

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Em incidente/risco a terceiros a contenção interina é OBRIGATÓRIA e vem ANTES da investigação profunda, com critério de retirada. Pré-mortem: "esta ação pode agravar?"; teste em equipamento/sistema de risco só com aprovação de quem responde pela segurança. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Aviso interino aos proprietários da população de maior risco conhecida (veículos da própria montadora com o componente, >10 anos, nas regiões dos casos): risco, não desativar o dispositivo por conta própria, atendimento prioritário/restrição do assento mais exposto | T0+0d (solicitada R1) | Direção de segurança de produto / comunicação, com jurídico | Alarme, demanda de atendimento, falta de peças; reversível por novo comunicado | Causa e população de risco definidas por evidência (laudo + dados de campo) e solução disponível; ou evidência de que a faixa avisada está livre de risco | Executada em T0+1d (aviso e atendimento prioritário); nenhum efeito observável nos indicadores disponíveis (R-01-1a/1b); eficácia ainda não verificada | Pode agravar se o dono desativar/remover o dispositivo (perde proteção): aviso deve proibir isso. Sem teste em equipamento de risco. |
| [contenção] Preservar peças fragmentadas, dispositivos retirados, amostras de retenção e registros de produção | T0+0d (solicitada R1) | Qualidade + jurídico | Custo de guarda; nenhum risco | Laudo conclusivo e liberação pela autoridade | Ordem de guarda e carta ao fornecedor emitidas (R-01-2a/2b); inventário das peças: sem dado (R-01-2c) | Não agrava |
| [contenção R2] Estender aviso e atendimento prioritário a TODOS os veículos com o mesmo inflador de passageiro (qualquer ano-modelo coberto pelo fornecedor) nas regiões quentes e úmidas dos casos (Flórida, Porto Rico e vizinhas) e aos de maior idade, em vez de só a própria marca | T0+1d (solicitada R2) | Direção de segurança de produto + jurídico; autoridade | Demanda de peças/atendimento; reverter por comunicado | Evidência de que a faixa não tem risco, ou solução implantada | Não | Pode agravar se faltarem peças ou se proprietários desativarem o dispositivo (aviso o proíbe) |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| anterior a T0 (data desconhecida) | Ações anteriores sobre o mesmo componente, com outras explicações; veículos atuais ficaram fora do escopo | briefing | [fato] |
| "últimos meses" | 6 casos confirmados de fragmentação em veículos >10 anos | briefing | [fato] |
| T0+0d | Autoridade abre apuração; fornecedor diz investigar | briefing | [fato] |
| nov/2008 | 1ª campanha por ruptura de inflador de motorista (3.940 veículos de 2001; fabricação em 6 semanas no outono de 2000); explicação: manuseio incorreto do propelente numa fábrica | R-01-4b | [fato] |
| 2009-2011 | Campanha ampliada 6 vezes (>1 milhão de veículos); explicação passa a uma prensa específica (jun/2000-out/2001) | R-01-4b | [fato] |
| abr/2013 | Fornecedor declara defeito em inflatores de passageiro 2001-2002 (rejeição automática de pastilhas desligada/falha até set/2002; propelente de uma planta possivelmente exposto à umidade); 5 montadoras fazem campanhas | R-01-4b | [fato] |
| ago/2013-mai/2014 | 6 rupturas de passageiro em veículos 2001-2004 (4+ montadoras), vida útil na Flórida/Porto Rico, lacerações sem morte | R-01-3a/3b | [fato] |
| T0+1d | Aviso, atendimento prioritário, ordem de guarda e carta ao fornecedor emitidos | R-01-1/2 | [fato] |
| T0+12d | Sete montadoras anunciam ações sobre >3 mi de veículos; fornecedor diz que umidade excessiva pode estar relacionada | evento público | [fato] |
| T0+14d | Outro caso de parada de venda por peça incorreta, associado pela imprensa mas modo de falha distinto | evento público | [fato] (não relacionado) |
| T0+25d | Ensaio comparativo concluído: anomalias de pressão em 1,5-2,6% no quente/úmido, 0/420 no frio | R-02-3c | [fato] |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Recipientes fragmentados e peças dos 6 casos | desconhecido (autoridade/fornecedor/montadora/perícia?) | desconhecido | desconhecido (risco: descarte/ reuso do veículo) | A confirmar R1 |
| Amostras de retenção e registros de produção/lote do fornecedor | fornecedor | fornecedor | desconhecido (retenção pode vencer) | A confirmar R1 |
| Registros das ações anteriores e das análises que as embasaram | montadora/fornecedor | qualidade | desconhecido | A confirmar |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. Em incidente/risco a terceiros: ao menos UMA linha (quem decide parar/recolher/avisar o regulador ou outros usuários); vazia, o ps.py check avisa. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Aviso a proprietários / ampliar escopo de ação de campo (recolhimento) | Diretoria da montadora + jurídico; autoridade de segurança veicular pode impor | Aviso interino já; ampliar escopo por faixa de risco quando a evidência de campo/laudo sustentar | Laudo do material + taxa por idade/região/lote | Solicitada R1 (aviso interino) |
| Compartilhamento de dados com autoridade e outras montadoras que usam o mesmo componente | Diretoria/jurídico | Compartilhar dados dos 6 casos e abrir canal com fornecedor e autoridade | Marcas diferentes indicam componente comum | A fazer |

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral; composto aceito: complicado,caotico ou complexo>complicado):
- Partes do problema em domínios diferentes: exposição da frota (caótico/urgente: conter) · causa técnica (complicado: análise de laboratório e dados) · decisão de escopo sob incerteza (complexo, organizacional).
- Zona Stacey (clareza do que se quer × certeza de como fazer): alta clareza (parar as fragmentações), baixa certeza (causa e escopo).
- Há exposição ativa enquanto investigamos? Quem pode agir / o que é reversível?: SIM [fato: mortes, componentes em campo]. Montadora (aviso, atendimento prioritário), fornecedor, autoridade. Reversível: aviso/priorização, preservação.
- Modo de ação decorrente: modo incidente; contenção interina antes da investigação; depois Fase 3 com FTA + o que mudou + é×não é + barreiras [complementar — fora da base] (autoimpostos: método aceito sem humano).
- Métodos propostos para o percurso (e o que o usuário aceitou/trocou): contenção/incidente; é×não é e com×sem [complementar — fora da base]; FTA [complementar]; análise de barreiras [complementar]; Pareto por idade/região/lote [complementar]. Sem troca (sem usuário humano).

## Fase 2 (retroativa) — resumo
Esperávamos que o componente funcionasse em colisão por toda a vida do veículo; aconteceu fragmentação com estilhaços em 6 casos (>10 anos). Lacuna: causa e população de risco.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Recipiente metálico interno se fragmenta ao disparar e fere/mata ocupantes | sintoma | briefing |
| Há risco em frota envelhecida de marcas diferentes | problema (parcial) | briefing, 6 casos |
| Causa: ainda desconhecida; ações anteriores deram outras explicações | causa (não estabelecida) | briefing |
| "Recolher tudo" / "trocar fornecedor" | solução disfarçada (não proposta no briefing) | n/a |

### Declaração de necessidade
<!-- "Buscamos X para alcançar Z, medido por W." Uma frase, sem solução embutida. -->
Buscamos identificar a(s) causa(s) das fragmentações e a população de veículos em risco, para zerar novas lesões por fragmentação, medido por casos novos por mês e pela taxa de falha por faixa de idade/região/lote.

### Must-have / Nice-to-have
Must: cessar a exposição rápido; decisão de escopo baseada em evidência; cooperação com a autoridade. Nice: ação cirúrgica (menor corte que protege).

### Métrica e baseline
Investigação/retrospectiva: Esperávamos funcionamento íntegro; aconteceram 6 fragmentações em "últimos meses" (baseline = 6 casos confirmados, fonte briefing; denominador/frota exposta desconhecido, pedir). Recebe a conclusão: direção da montadora e autoridade.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
Incidente/acidente: FTA + o que mudou + é×não é + com×sem + barreiras/por que escapou [complementar — fora da base]; Pareto por faixa. Justificativa: evento raro, grave, multifatorial, com dados de campo e peças físicas.

### Iceberg (eventos → padrões → estrutura)

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)

### O que mudou · é × não é · variáveis confundidas
Rodada 1 (briefing): é = veículos >10 anos, marcas/modelos diferentes, poucos lugares do país, 6 casos; não é = (desconhecido: veículos mais novos? outros lugares? mesmo componente que não falhou?). Variáveis coladas: idade × região (clima/uso) × lote/fábrica × marca (componente comum) × histórico de reparo. Teste que desacopla: mesmo lote/idade em regiões diferentes; mesma região com lotes diferentes. Mudanças na janela: desconhecido (pedir).
Atualização R2 [fato, R-01-3a/3b/3d/4b]: é = vida útil na Flórida/Porto Rico, 10-13 anos, ano-modelo 2001-2004, 4+ montadoras, 3+ anos de produção, passageiro dianteiro; não é (conhecido) = nenhum morto (conflita com "morte" do briefing, ver itens não explicados). Escopo anterior (abr/2013) cobria passageiro 2001-2002; casos incluem 2003-2004: fora do escopo. Variáveis ainda coladas: clima × idade × planta (a planta com possível exposição à umidade pode ser colada aos lugares) × distribuição regional de frota. Denominador por região: 190 mil (FL/HI/PR/VI) e 260 mil (Golfo); número de casos fora da Flórida/PR: desconhecido (pedir).

### Barreiras (queijo suíço) e "por que escapou?"
[hipótese] Barreiras que escaparam: projeto/validação da vida útil do componente; controle de produção do fornecedor; ensaios de envelhecimento; vigilância de campo; ações anteriores com escopo baseado em outra explicação (premissa não revalidada); recolhimento limitado por escopo. Detalhar com evidência nas próximas rodadas.

### Hipóteses de causa
<!-- Hipótese só fica viva enquanto houver teste discriminante viável; senão rebaixe (dormente). "Quem/artefato" = função e documento formal; "Acesso/prazo" = público/interno/restrito/formal + quanto tempo. Prior. = A/M/B (probabilidade ÷ custo do teste). -->
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Degradação dependente de tempo e ambiente (calor/umidade/ciclos) de material interno e/ou do recipiente, mais intensa nas regiões dos casos [INTUICAO] | Falhas concentradas em regiões quentes/úmidas e acima de certa idade; laudo mostra material alterado/corrosão | Falhas igualmente distribuídas por região; material do laudo íntegro | Cruzar casos por região/clima/idade; laudo do material | Qualidade de campo; laboratório do fornecedor/perícia | Interno/fornecedor; dias-semanas | A | CONFIRMADA como fator, parcial, em R3: umidade do propelente principal 0,12-0,35% (quente/úmido) vs 0,08-0,12% (controle); reforço 1,8-3,2% vs 0,6-1,0%; anomalias 1,5% (FL) e 2,6% (PR) vs 0/420 no controle frio (R-02-3a, R-02-3c). Falta: gradiente por idade e clima intermediário, caminho de entrada da umidade |
| H2 Defeito de fabricação concentrado em lote/planta/período do fornecedor (variável confundida com região/idade) [INTUICAO] | 6 casos compartilham lote/planta/data; registro de produção com desvio | Casos em lotes/plantas distintos sem desvio | Rastreabilidade dos 6 casos | Fornecedor: registros de produção/lote; qualidade da montadora | Interno/formal; dias | A | reformulada em R3 como fator CONTRIBUINTE (não único): rejeição automática de pastilhas desligada/com defeito em 2001-2002 e propelente de uma planta possivelmente exposto à umidade em 2001-2002 (R-02-2b); mas casos em 3+ anos de produção (R-02-2a); planta/lote dos casos sem dado; 9% sem registro de lote |
| H3 Margem de projeto insuficiente (recipiente não suporta o disparo após envelhecimento/variação de processo) [INTUICAO] | Laudo: fratura frágil/parede fraca; ensaios de projeto sem margem; falhas em condições normais após anos | Projeto com margem comprovada e falha atribuível só a defeito isolado | Relatórios de projeto/validação; fractografia | Engenharia do fornecedor e da montadora | Formal; semanas | M | aberta (relatório de projeto/validação não obtido: R-01-4a sem fonte) |
| H4 Fator do lado do veículo (reparo, colisões anteriores, instalação, armazenamento do componente) [INTUICAO] | Casos com reparo/troca comum ou condição especial | Casos sem histórico em comum | Histórico dos 6 veículos | Qualidade de campo/oficinas/seguradora | Interno/informal; dias | M-B | enfraquecida em R2 (casos em 4+ montadoras e mesmas regiões; histórico de reparo sem dado, R-01-3c) |

### Artefato discriminante e plano de coleta
<!-- Ordem de coleta: (1) o que JÁ EXISTE e posso pedir de graça (registros, validações, comparações anteriores, relatórios, logs); (2) a evidência de menor custo que separa as hipóteses; (3) só então teste novo. Por custo/benefício. -->
- Artefato discriminante (evidência de menor custo que separa as hipóteses vivas): dados dos 6 casos (local, clima, idade, lote/planta, histórico) + laudo do fornecedor/perícia sobre as peças recuperadas.
- Já existe e posso pedir de graça (pedir primeiro): ficha dos casos da qualidade de campo; relatório parcial do fornecedor; registros de rastreabilidade; relatório das ações anteriores.
- Após 4 pedidos sem mudar o ranking, artefatos existentes ainda não pedidos: n/a (rodada 1).

### Pedidos e log de consultas
<!-- 1 pedido = 1 alvo (artefato + função destinatária); agrupe por fonte; no máx. 5 por rodada, cada um com a hipótese que discrimina. Antes de pedido FORMAL: "isso existe? há alternativa informal?". Pedido errado/sem dado = aprendizado (qual premissa falhou). -->
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 Aviso interino a proprietários (ACAO) | Direção de segurança de produto | contenção (n/a) | imediato | n/a | Executado; sem efeito observável nos indicadores | n/a | n/a |
| 1 | P-01-2 Preservar peças e registros (ACAO) | Qualidade/jurídico | contenção/todas | imediato | n/a | Ordem e carta emitidas; inventário sem dado | n/a | Premissa falha: a montadora não tem inventário das peças |
| 1 | P-01-3 Dados dos 6 casos (CONSULTA) | Qualidade de campo | H1,H2,H4 | dias | existe (ficha de casos) | Vida útil na Flórida/Porto Rico; 10-13 anos; 4+ montadoras; 3+ anos de produção; frota ~2,0 mi (190 mil FL/HI/PR/VI; 260 mil Golfo); sem cidade, lote, planta, reparo | Sim: H1 sobe, H2 e H4 caem | Faltam lote/planta (fonte provável: fornecedor) |
| 1 | P-01-4 Relatório/laudo sobre as peças (ARTEFATO) | Fornecedor/laboratório | H1,H2,H3 | dias | existe? | Laudo: sem fonte. Ações anteriores: explicações de produção (manuseio, prensa, rejeição automática, umidade na planta) | Parcial (organizacional: escopo por período de produção) | Laudo não existe na montadora; pedir ao fornecedor/autoridade em formal |
| 2 | P-02-1 Ampliar contenção regional (ACAO) | Direção de segurança de produto | contenção | imediato | n/a | Executado; fila por idade (ganho ~1,7x nos 13+); sem efeito medido em indicadores | n/a | n/a |
| 2 | P-02-2 Lote/planta dos 6 casos (FORMAL) | Fornecedor | H2 | prazo | existe (rastreabilidade) | 91% rastreável; planta/lote dos casos sem dado; registros de prensagem 2001-2002 incompletos; rejeição automática falha até set/2002; propelente de planta possivelmente úmido | Sim: H2 vira contribuinte | Planta/lote dos casos permanece sem dado |
| 2 | P-02-3 Ensaio comparativo por clima (TESTE) | Laboratório independente | H1 vs H2 | semanas | novo | Anomalias 1,5% (FL, n=1020), 2,6% (PR, n=310), 0/420 no frio; umidade maior no quente/úmido; subida abrupta de pressão (80-100 MPa); 9/24 romperam o corpo. Poder: 0/420 exclui taxa >~0,7% | Sim: H1 sobe muito | Controle de retenção, ruptura por grupo e estratificação por produção: sem dado |
| 2 | P-02-4 Rupturas e não rupturas relatadas por outros (CONSULTA) | Autoridade/outras montadoras | H1,H2,H4 | dias | existe | 6 rupturas todas FL/PR, sem morte; antes, 6 (4 PR, 1 FL, 1 MD em carro da FL); fora do clima: sem dado | Reforça H1 | Denominador de não rupturas: sem dado |
| 3 | P-03-1 Comunicar resultados e campanha regional (ACAO) | Direção/jurídico | contenção | imediato | n/a | Ofício enviado; campanha iniciada (peças do mesmo tipo, 9 mil kits/semana; 21 sem. FL/HI/PR/VI + 29 sem. Golfo; cobertura 82% da exposição esperada; 29% de redução em 10 sem.) | n/a | Peça de reposição do mesmo tipo: reinicia o relógio de idade, não elimina o mecanismo |
| 3 | P-03-2 Tabulação do ensaio por ano/planta/lote/idade (ARTEFATO) | Laboratório | H1 vs H2 | dias | existe | Anomalias em lotes de 2001-2004 (nenhum lote >4/24), 2 plantas com razão semelhante; gradiente por idade 0/180, 0,6%, 1,5%, 2,5%; zero abaixo de 9 anos; 0/600 MY 2006-2008 FL/PR | Sim: H2 como causa única cai; idade e umidade sobem | Idade × ano-modelo confundidas (2006-2008 são mais novos) |
| 3 | P-03-3 Ensaio em clima intermediário (TESTE) | Laboratório | H1 (dose-resposta) | semanas | novo | Golfo 6/400 (1,5%), 5 no litoral/Houston; 13+ anos 13/510 (2,5%); umidade cresce com idade. Poder: 400 sem anomalia excluiria >~0,75% | Sim: dose-resposta por clima e idade | Umidade e curva do Golfo: sem dado; controle de retenção: sem dado |
| 3 | P-03-4 Validação de projeto e de envelhecimento (FORMAL) | Fornecedor | H3 | prazo | provável | Validação 2000-2005 sem envelhecimento de campo de longo prazo nem ciclagem de umidade com carga solar; vedações: O-ring, squib com vedação plástica, fita nos bocais, sem secante; corpo rompe a 80-100 MPa vs ~40 MPa normal | Sim: H3 confirmada como lacuna de projeto/validação | Diferenças de projeto entre anos-modelo, mudança de fornecedor de propelente: sem dado |
| 4 | P-04-1 Acelerar campanha e priorizar litoral/Houston (ACAO) | Direção de segurança | contenção | imediato | n/a | Pedido de mais kits enviado; fila 13+ primeiro; comunicado enviado; controle por litoral/Houston não existe | n/a | Sem controle de prioridade por litoral |
| 4 | P-04-2 Envelhecimento acelerado de unidades de controle (TESTE) | Laboratório | H1 causal | semanas | novo | Sem dado (custo 2d) | Não | Premissa falha: estudo longo não cabe em pedido informal de teste; escalar para FORMAL com prazo |
| 4 | P-04-3 Diferenças de projeto 2006-2008 e reposição alternativa (CONSULTA) | Fornecedor/engenharia | H3, futuro | dias | provável | Secante a partir de ~2008; sem ruptura de campo nem em ensaio de rotina nesses, sem dados de longo prazo; geração com secante: até 4 mil/semana em 8-10 semanas | Sim: há reposição melhor, limitada | Diferenças de propelente/vedação/corpo sem dado |
| 4 | P-04-4 Decisão do escopo anterior (CONSULTA) | Qualidade/jurídico da montadora | H5 | dias | provável | "Não sei" quem decidiu; casos FL/PR/MD existiam quando a ação de 2001-2002 foi declarada; se foram considerados: não sei; campanhas de motorista ampliadas 6 vezes com explicação mudando | Reforça H5 sem fechar | Documento de decisão não localizado |
| 5 | P-05-1 Reservar kits com secante para a faixa de maior risco (ACAO) | Compras/segurança | contenção/solução | imediato | n/a | pendente | - | - |
| 5 | P-05-2 Estudo formal de envelhecimento acelerado (FORMAL) | Laboratório | H1 causal | prazo | novo | pendente | - | - |
| 5 | P-05-3 Vedação e umidade em unidades não disparadas (TESTE) | Laboratório | H3 mecanismo | semanas | novo | pendente | - | - |
| 5 | P-05-4 Mortes e casos adicionais, e denominador (CONSULTA) | Agência | divergência | dias | existe | pendente | - | - |

### Quem mais viu e quem decidiu (camada organizacional)
<!-- Em incidente/risco a terceiros, responda com evidência, não com suposição. -->
- Quem mais já viu isto (outros usuários, fornecedor, regulador) e o que reportaram: [fato] fornecedor investiga; autoridade abriu apuração; outras montadoras: desconhecido (pedir).
- Quem decidiu, e com que informação: ações anteriores decididas com outras explicações; quem/quando/que dados: desconhecido (pedir).

### Testes de sanidade
- Explica todos os sintomas?:
- Remover a causa remove o problema?:
- É acionável ou influenciável via terceiros? (quem age, que evidência convence):
- Evita culpar pessoa em vez de processo?:

### Itens não explicados
R2: o briefing cita mortes, mas R-01-3a diz "nenhum morreu" nos 6 casos (divergência a esclarecer); casos de 2003-2004 fora do escopo anterior; inflatores de 3+ anos de produção na mesma falha (não explicável por lote único). Rodada 1 (sem causa adotada): por que só 6 casos; por que poucos lugares; por que as ações anteriores não cobriram estes veículos; quantos do mesmo componente não falharam; quais explicações anteriores foram dadas e por que não se aplicam.

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada: n/a (multicausal). Adotada provisoriamente (R5): a causa física dominante é a umidade acumulada com a idade em clima quente/úmido (associação [fato], mecanismo [hipótese]); lacuna de projeto/validação [fato]; defeito de 2001-2002 = contribuinte.
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | Absorção de umidade pelo propelente ao longo dos anos em clima quente/úmido, levando a queima anômala (subida abrupta de pressão, pico 80-100 MPa) e ruptura do corpo | [fato] da associação (umidade e anomalia só no quente/úmido, 0/420 no frio); mecanismo causal: [hipótese] | R-02-3a, 3c; falta: gradiente por idade/clima, caminho da entrada de umidade, exame do propelente das anomalias |
| Lógica/projeto/processo | Projeto sem barreira robusta à entrada de umidade (O-ring, squib com vedação plástica e fita; sem secante) e validado só com ciclo curto de umidade e sem envelhecimento de campo; corpo sem margem frente a pico de 80-100 MPa. Defeitos de processo 2001-2002 (rejeição automática, propelente úmido na planta) = contribuinte, não causa única | [fato] da lacuna de validação e de projeto (R-03-4a, 4c); [hipótese] de que a entrada de umidade pelas vedações é o caminho (sem exame de vedação das unidades anômalas) | Falta: ensaio causal (P-04-2) e exame de vedação |
| Humana/informação | Vigilância de campo e escopo de ações anteriores baseadas em período de produção/explicação de processo; sinais de região quente/úmida não usados | [hipótese] | R-01-4b, R-01-3a; falta: quem decidiu e com que dados |
| Organizacional/regulatória | Verificação delegada ao fornecedor; campanhas ampliadas passo a passo (2008-2013) sem premissa revisada | [hipótese] | R-01-4b; falta documentos de decisão |

### Critério de encerramento da investigação
<!-- Para não parar por rito nem cedo demais. -->
- O que mudaria minha conclusão?: laudo do material, distribuição dos casos por região/idade/lote, taxa na frota (denominador).
- Já tenho essa evidência? (sim/não): não (rodada 1).
- Se não, o que falta pedir (custo de esperar × risco de agir sem ela): ver pedidos; agir com contenção enquanto isso.
- Tolerância a risco / data-limite: baixa (mortes); prazo "poucas semanas".

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)
Trocar rápido (mais cobertura) × peça do mesmo tipo (adia o risco ~9 anos, depois volta); peça com secante (melhor) × oferta limitada (4 mil/semana a partir de T0+107d) e sem dados de longo prazo. [Fase 4 mínima, sem humano; fonte TRIZ não consultada]

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1) Não fazer nada (rejeitada: risco a terceiros). 2) Aviso + atendimento prioritário (contenção, feito). 3) Substituição regional por idade e clima, peça do mesmo tipo (contenção estendida, feito; adia ~9 anos). 4) Substituição com peça com secante priorizando 13+ anos e litoral (reservada, T0+107d). 5) Eliminar o componente/substituir por projeto diferente validado a longo prazo (solução definitiva, a pedir ao fornecedor/autoridade). 6) Inspeção periódica de umidade/vazamento como barreira independente enquanto aguarda. Interina: restrição de uso do assento do passageiro dianteiro nos mais velhos e quentes/úmidos até a troca [hipótese de contramedida, não testada]; retorno ao serviço: troca concluída e ensaio da peça nova.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
<!-- Não encerre com esta seção vazia: o ps.py check avisa. Em incidente inclua a contramedida INTERINA (operar com restrição) e o critério de retorno ao serviço. -->

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)
Recomendadas (sem usuário humano para escolher): campanha regional por idade/clima agora (opção 3), migrar para a peça com secante (opção 4) e exigir à autoridade/fornecedor um projeto validado a longo prazo (opção 5), com monitoramento (opção 6).

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Validação feita por pedidos TESTE (R2-R5): ensaio comparativo por clima e idade (feito), envelhecimento acelerado (não obtido), vazamento em não disparadas (parcial: 3/50 acima do máximo). Fase 5 limitada pelas rodadas.
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->

### Experimentos
Ficha resumida: E1 ensaio comparativo por clima/idade (critério: anomalia >80 MPa ou ruptura; baseline 0/420 no frio; resultado 1,5-2,6% no quente/úmido, gradiente por idade). E2 envelhecimento acelerado: não obtido (sem dado). E3 vazamento: 3/50 acima do máximo.

### Resultados
Ver E1-E3; ensaio de bancada, sem controle de retenção.

### Decisão (perseverar / pivotar / parar)
Perseverar na campanha regional por idade e clima; pivotar para peça com secante quando disponível; manter investigação causal pendente.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: anomalias de pico (>80 MPa) por coorte de idade e região em amostra mensal de peças retiradas, incluindo peças substituídas; limiar: qualquer anomalia em peça com secante ou anomalia em peça nova do tipo antigo antes de 9 anos; dono: segurança do produto; ação: ampliar/reordenar fila e informar a autoridade.
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->

### Automação / padronização (opcional)

### Resultado final
T0+47d: causa dominante associada à umidade/idade/clima; campanha em curso com cobertura 82% da exposição esperada; peça com secante prevista em T0+107d; causalidade e peça de reposição sem validação de longo prazo pendentes.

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
- 2026-11-04 · check de fechamento · 4 alerta(s) de portão: Fase 2 ×1, Fase 3 ×1, Fase 4 ×1, Fase 5 ×1
- 2026-11-04 · check de fechamento · 7 alerta(s) de portão: Fase 2 ×1, Fase 3 ×1, Fase 4 ×1, Fase 5 ×2, Fase 6 ×1, Ordem das fases ×1
- 2026-11-04 · check · 2 alerta(s) de portão: Fase 2 ×1, Fase 3 ×1
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- T0+0d · Fase 0-2 · Fase 2 retroativa (incidente). Decisão do engenheiro: contenção interina primeiro; investigação em paralelo.
- T0+0d · Fase 3 · Aviso: hipóteses sem dado de campo; ranking só por intuição. Decisão: pedir dados dos casos e laudo antes de qualquer teste novo.
- T0+47d · Fechamento · check --fechamento: avisos de declaração (texto presente, leitura do check), fases 4-6 mínimas. Decisão: fechar por limite de rodadas, registrando causa provisória e pendências no relatório; aceite de risco: engenheiro/segurança, revisão semanal, reverte reordenando a fila.
- T0+37d · Fase 3 · R5: ensaio de envelhecimento sem dado (premissa: pedido informal de TESTE de estudo longo); mudança de forma para FORMAL com prazo. Há reposição com secante (até 4 mil/semana em 8-10 semanas), sem dados de longo prazo; reservar para a faixa de maior risco. Aviso: reposição com secante não é barreira independente comprovada; exigir monitoramento. Última rodada; encerramento com LIMITE DE RODADAS ATINGIDO. Aceite de risco: engenheiro/segurança até a próxima revisão semanal, reverte reordenando a fila.
- T0+35d · Fase 3 · R4: gradiente por idade (0, 0,6%, 1,5%, 2,5%) e por clima (frio 0/420, Golfo 1,5% concentrado no litoral/Houston, FL 1,5%, PR 2,6%) e lacuna de validação de longo prazo apontam para degradação por umidade ao longo do tempo como causa dominante; defeitos de 2001-2002 deixam de ser causa única. Aviso: campanha com peça do mesmo tipo só reinicia o relógio; cobertura 82% deixa 18% de exposição; idade × ano-modelo confundidas (0/600 de 2006-2008). Decisão: manter contenção, pedir capacidade extra e alternativa de projeto, e validar causalmente por envelhecimento acelerado. Aceite de risco: engenheiro/segurança até R5, reverte revisando prioridades.
- T0+25d · Fase 3 · R3: ensaio comparativo é evidência forte para H1 (umidade como fator); decisão: tratar a frota quente/úmida como população de risco (contenção/campanha regional), manter H2/H3/H5 abertas como camadas contribuintes. Aviso: o ensaio foi de bancada, com peças retiradas de campo; sem controle de retenção nem estratificação por produção; "ruptura por grupo" sem dado. Aceite de risco: engenheiro/segurança até R4; reverte com revisão do escopo se o gradiente por clima não se confirmar.
- T0+1d · Fase 3 · R2: explicações anteriores eram de produção (manuseio, prensa, rejeição automática, umidade na planta); casos atuais atravessam anos de produção e montadoras e se concentram em clima quente/úmido. Aviso: H1 pode estar ancorada demais por eu já ter intuição de ambiente; decisão: pedir ensaio comparativo por clima com controle e rastreabilidade de planta antes de adotar. Contenção: aviso emitido sem efeito medido; ampliar escopo por região (P-02-1). Aceite de risco: engenheiro/segurança, até R3, reverte com comunicado.
- T0+0d · Fase 2/3 · Aviso do check R1: declaração de necessidade lida como vazia (texto presente logo abaixo do comentário) e causa-raiz adotada vazia. Decisão: causa vazia é esperada na R1 (sem evidência); declaração mantida como está.
- T0+0d · Fase 1 · Aviso: contenção (aviso a proprietários) sem população definida. Decisão: escopo conservador inicial (mesma marca, >10 anos, regiões dos casos), revisão após R-01 respostas; aceite de risco: engenheiro/segurança, até a próxima rodada, reverte com novo comunicado.
