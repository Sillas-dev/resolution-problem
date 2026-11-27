---
id: 2026-11-06-001
titulo: "Perda de potencia em voo de aeronave de grande porte"
criado: 2026-11-06
fase: 6
status: encerrada
dominio_cynefin: Complicado
modo: incidente
contencao: ativa
tags: []
---

# Perda de potencia em voo de aeronave de grande porte

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: registro o aviso e a MINHA decisão no Log (não há usuário humano nesta simulação).
> Relógio do caso: T0+0d (abertura). Rodada 01 cobre Fases 0 a 2 + contenção + hipóteses iniciais + plano de coleta.

## Resumo bruto do problema
Briefing (única fonte até aqui): há dois dias (T0-2d) um jato de grande porte, com menos de 4 meses de uso e 69 pessoas a bordo, perdeu a potência dos dois motores em cruzeiro, a mais de 12 km. Antes, a tripulação ouviu alarmes que interpretou como falha de um componente isolado. Sem motores e sem boa parte dos instrumentos, planou ~17 min e pousou em antiga base militar desativada cuja pista estava em uso por competição de automóveis. Sem mortes; ferimentos leves na evacuação; danos no trem de pouso dianteiro. A empresa tem outros aviões do mesmo modelo voando hoje.

## Contexto
- Quem é afetado: 69 pessoas a bordo (todas vivas); pessoas no solo/competição (exposição); ocupantes futuros dos demais aviões do mesmo modelo da frota.
- Onde acontece: em voo de cruzeiro (>12 km); frota do mesmo modelo.
- Quando começou / frequência / padrão no tempo: evento único conhecido, T0-2d; aeronave com <4 meses de uso. Hora exata, fase do voo, histórico: desconhecido, pedir ao Mundo.
- Impacto: 69 pessoas em risco de vida; feridos leves; dano ao trem dianteiro; frota exposta.
- Urgência / prazo: outros aviões do mesmo modelo voam HOJE; "poucas semanas" para concluir.
- O que já foi tentado: tripulação interpretou alarmes como falha isolada; planeio e pouso. Nada mais conhecido.
- Evidências e dados disponíveis: acesso à aeronave, registros de manutenção e de preparo do voo, tripulação e técnicos (conteúdo ainda não lido).
- Quem decide / esfera: sou investigador de segurança de operações; a diretoria decide sobre a frota; reguladores/fabricante: desconhecido.
- Soluções flutuantes: nenhuma trazida.
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (isolamento: casos anteriores proibidos).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] C1: conferência independente, por 2ª pessoa qualificada, dos registros de preparo de cada voo contra a medição direta do estado real da aeronave, antes de cada partida, nos demais aviões do mesmo modelo | proposta T0+0d (P-01-1) | Diretoria de operações / chefia de despacho | Atrasos e custo operacional; reverter suspendendo a conferência | Causa explicada e correção validada; ou conferência substituída por barreira independente permanente aprovada | Não (a pedir) | Pode dar falsa segurança se a causa não for da preparação; por isso é interina e não impede outras ações. Não envolve teste em equipamento; sem risco de ação. |
| [contenção] C2: preservar aeronave no estado, gravadores, registros de preparo/manutenção e amostras do que foi reposto/abastecido e da fonte | proposta T0+0d (P-01-2) | Investigador (eu) + guarda do local | Imobiliza a aeronave e os registros; reverter após laudo | Conclusão da investigação e liberação formal | Não (a pedir) | Não agrava; risco é perda de evidência se não feita. |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0-2d | Perda de potência dos dois motores em cruzeiro (>12 km), planeio ~17 min, pouso em base militar desativada com competição de automóveis | briefing | [fato] |
| antes do evento | Alarmes ouvidos pela tripulação, interpretados como falha de componente isolado | briefing | [fato] (relato) |
| ~T0-4 meses | Aeronave entrou em uso (<4 meses) | briefing | [fato] |
| T0+0d | Início da investigação; outros aviões do mesmo modelo voando | briefing | [fato] |
| T0-2d ~20h CDT | Em nível 410 perto de Red Lake: 4 bipes de pressão baixa de combustível na bomba esquerda; tripulação desliga a bomba; computador de voo mostra combustível ampla | R-01-3a | [fato] |
| T0-2d (+min) | 2º alarme (direito); desvio para Winnipeg e descida; motor esquerdo apaga; ~2 min depois aviso de perda dos dois motores e motor direito apaga; tela eletrônica apaga ~35.000 pés, ficam instrumentos de reserva; RAT desdobra; APU não ajuda | R-01-3a | [fato] |
| antes da partida (Montreal) | Vareta 62 e 64 cm = 7.682 L a bordo; ficha do abastecedor com densidade 1,77 sem unidade; caminhão forneceu 4.917 L; formulário manuscrito: 7.682×1,77=13.597; 22.300−13.597=8.703; 8.703÷1,77=4.917 L | R-01-4a | [fato] |
| antes da partida (Ottawa) | Vareta 11.430 L; ficha com 1,78 sem unidade; tripulação calculou 20.400 e digitou no FMC como quantidade inicial; nada abastecido | R-01-4a | [fato] |
| T0+5d / T0+6d | Notícia de jornal diz que ficou sem combustível por erro de conversão métrica; parlamentar levantara metrização inconsistente da companhia ~5 semanas antes do pouso, sem ação | eventos públicos | [hipótese]/pista (fonte não coletada por mim) |
| 5/jul/1983 | Edmonton: indicadores de quantidade em branco; processador substituído, ref. a item do MEL | R-02-2a | [fato] |
| 14/jul/1983 | San Francisco: indicadores em branco de novo; anotação curta sem ação descrita | R-02-2a | [fato] |
| 22/jul/1983 | Anotação: canal 2 desativado; sem estado do disjuntor nem remissão à restrição de despacho do MEL; diário assinado como liberação com restrição | R-02-2a/2b | [fato] |
| regra | MEL: despacho com um canal inoperante só se indicadores funcionarem (≥2 de 3) e quantidade confirmada por vareta; sem previsão de despacho com indicadores em branco | R-02-2b | [fato] |
| regra | Plano exigia 22.300 kg em Montreal; aeronave indica em kg; manual manda litros × densidade em kg/L = kg; ficha do abastecedor (1,77/1,78) sem unidade e fora do manual; formulário com "peso específico" sem unidade | R-02-3b/c/d | [fato] |
| T0+10d a T0+20d | Medida de unidade explícita em vigor, adesão estimada 85%, efeito a partir de T0+15d; sem dado de quais voos partiram; auditoria/qualidade/segurança: sem dado | R-02-1a/b, R-02-4 | [fato] |
| T0+20d a T0+25d | Medidas de formulário/registro/auditoria executadas; bloqueio de despacho de 767 com indicador em branco ou condição de adiamento não cumprida em vigor desde T0+21d (exposição por cálculo manual com indicadores em branco: de 1,5 para 0 etapa/semana) | R-03-1a..d | [fato] |
| 22/jul/1983 (reinterpretação) | Técnico de Edmonton: indicadores em branco; puxou o disjuntor do canal 2, indicadores voltaram com canal 1; etiqueta "inoperante"; seguiu o MEL; não sabe a causa. Anotação de 14/jul: ninguém; supervisor: não sabe | R-03-3a/b/c | [fato] |
| decisão de transição | Canadá em conversão métrica desde anos 1970; companhia adotou kg no 767 e manteve libras no resto da frota; 767 único em kg; quem decidiu/avaliação de risco/revisão de treinamento e fichas: ninguém sabe; parlamentar alertou ~5 semanas antes, sem ação | R-03-4a..d | [fato] |
| T0+0d a T0+10d | C1 e C2 executadas (sem efeito observável nos indicadores); 7 aeronaves 767 na frota | R-01-1a/b, R-01-2 | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Gravadores de voo (dados e voz) | aeronave | desconhecido (a pedir) | risco de sobrescrita/limpeza | a confirmar (P-01-2) |
| Aeronave e sistemas no estado pós-evento (incl. quantidades a bordo) | local de pouso | desconhecido | liberação da aeronave/reparo do trem | a confirmar (P-01-2) |
| Registros de preparo do voo e de manutenção | empresa | desconhecido | alteração/arquivamento | a confirmar (P-01-2) |
| Amostras do que foi abastecido/reposto e da fonte | aeronave/fornecimento | desconhecido | uso/descarte | a confirmar (P-01-2) |
| Depoimentos de tripulação e técnicos (frescos) | pessoas | investigador | memória decai | a coletar na R02 |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Manter, restringir ou suspender os demais aviões do mesmo modelo | Diretoria da companhia / chefia de operações | Restrição seletiva (C1) já; suspensão total só se a evidência apontar causa de projeto/comum | Causa comum à frota ou a primeira evidência de falha de projeto | pendente |
| Comunicar autoridade reguladora, fabricante e outros operadores do modelo | Diretoria / responsável legal de segurança | Comunicar já o evento e o que se sabe, sem esperar a causa | Qualquer indício de causa de projeto/fabricação | pendente |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (causa-efeito existe e exige análise técnica; peritos apontariam), com parte caótica já encerrada (o evento) e parte complexa possível se a causa for sociotécnica.
- Partes do problema em domínios diferentes: (i) causa técnica imediata: complicado; (ii) exposição da frota hoje: contenção; (iii) camada organizacional/processos: complexo/complicado.
- Zona Stacey: não usada.
- Exposição ativa? SIM: outros aviões do mesmo modelo voam hoje. Quem age: diretoria/despacho. Reversível: conferência independente, restrições de despacho, preservação.
- Modo de ação: incidente; contenção interina antes da investigação profunda; depois Fase 3 com FTA + o que mudou + barreiras.
- Métodos propostos: FTA + linha do tempo + "o que mudou" + é × não é + análise de barreiras (origem × detecção) + 5 Porquês até organizacional [complementar — fora da base]; seletor aceito por mim.

## Fase 2 — Declaração do problema (retroativa, variante "esperávamos × aconteceu")
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Perda de potência dos dois motores em cruzeiro | sintoma | briefing [fato] |
| Alarmes interpretados como falha isolada; instrumentos perdidos | sintoma | briefing [fato] (relato) |
| Outros aviões do mesmo modelo voam sem causa conhecida | problema (exposição) | briefing [fato] |
| Mecanismo que fez os dois motores perderem potência | causa | desconhecida |
| Tripulação confiou em indicação que não representava a situação | hipótese (humano/informação) | [hipótese] |

### Declaração de necessidade
Buscamos entender por que dois motores perderam potência em cruzeiro e que barreiras falharam, para decidir com evidência o que fazer com os demais aviões do modelo e evitar recorrência, medido por: causa(s) por camada com evidência, decisão sobre a frota em dias e ausência de nova ocorrência.

### Must-have / Nice-to-have
- Must: não expor mais pessoas enquanto a causa é desconhecida; preservar evidências; decisão de frota em prazo curto; ≥1 barreira independente ao final.
- Nice: aprendizado transferível a outros operadores; custo operacional mínimo.

### Métrica e baseline
Esperávamos: motores fornecendo potência durante todo o voo e alarmes refletindo a situação real. Aconteceu: perda dos dois motores em cruzeiro, planeio ~17 min, 69 a bordo, 0 mortes. Lacuna: causa e escape das barreiras desconhecidos. Baseline: 1 evento, aeronave <4 meses, nº de aviões do modelo na frota: desconhecido (pedir). Destinatário: diretoria + regulador.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou + é × não é + barreiras + 5 Porquês [complementar — fora da base]. Justificativa: acidente com dano e risco a terceiros.

### Iceberg (eventos → padrões → estrutura)
(Rodada 01) Evento: perda dupla de potência. Padrão/estrutura: desconhecidos.

### Cadeia de porquês / árvore
- [fato] Os dois motores perderam potência (briefing).
- [hipótese] A perda dupla tem causa comum aos dois motores (um evento que afeta ambos), pois falhas independentes simultâneas são muito improváveis.
- [hipótese] Os alarmes de "componente isolado" eram sintoma parcial da causa comum.

### O que mudou · é × não é · variáveis confundidas
Aeronave nova (<4 meses): tudo é "mudança recente" (entrada em serviço). Mudanças na janela do voo e no preparo: desconhecidas, pedir. Variáveis confundidas: aeronave × preparo do voo × equipe × rota: ainda não separáveis.

### Barreiras (queijo suíço) e "por que escapou?"
Candidatas (a verificar): conferência de preparo do voo, procedimentos da tripulação para alarmes, alarmes/instrumentos redundantes, manutenção/liberação, projeto/certificação do sistema, treinamento. Nenhuma avaliada ainda.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1: Combustível insuficiente por erro de quantidade carregada (cálculo/conferência do preparo com densidade sem unidade e possível mistura de unidades entre ficha, plano e aeronave) [INTUICAO; reforçada por EVID R-01-3a, R-01-4a] | Densidade real e unidade do plano divergentes do usado (unidade); soma a bordo+abastecido < necessário em unidade consistente | Plano e densidade na mesma unidade e quantidade real suficiente | Pedir unidade do plano, densidade real do fornecido, indicações da aeronave (P-02-3) | Fornecedor/ticket; despacho; plano de voo | interno; dias | A | CONFIRMADA em T0+25d: densidade medida 0,803 kg/L; total saindo de Montreal 10.117 kg = 45% de 22.300 kg; consumo integrado do gravador ~10.000 kg até o apagamento (corrobora de forma independente); 1,77 = 0,803 × 2,2046 (aritmética minha: ficha em libras por litro) [fato: R-03-2a/b/c; a leitura da unidade da ficha é inferência] |
| H1b: o computador de voo mostrava quantidade "ampla" por refletir valor digitado e não medição (barreira de indicação inoperante/desabilitada) [hipótese, EVID R-01-3a/4a] | Indicador de quantidade da aeronave inoperante/diferido; FMC alimentado por entrada manual | Indicador operante e coerente com o real | Registros de manutenção e diferimentos (P-02-2) | Manutenção/controle de qualidade | interno; dias | A | aberta |
| H2: Falha comum de equipamento/sistemas (mau funcionamento de sistema compartilhado, elétrico/controle) [INTUICAO] | Gravador com falhas de sistemas correlatas aos alarmes; achados em inspeção; defeito conhecido do modelo | Dados dos dois motores respondendo normalmente até o fim da energia disponível; sem defeito nos sistemas | Gravadores + registros de manutenção | Gravadores; manutenção; fabricante | interno/FORMAL (fabricante); dias-semanas | M | aberta |
| H3: Manutenção ou intervenção recente incorreta/desligamento de proteção (aeronave nova, liberação) [INTUICAO] | Registros de manutenção com intervenção/diferimento recente relacionado | Nenhuma intervenção ligada aos sistemas envolvidos | Registros de manutenção e diferimentos | Manutenção; controle de qualidade | interno; dias | M | aberta |
| H4: Fator externo (ambiente/atmosférico) no nível de cruzeiro [INTUICAO] | Dados de rota/ambiente anômalos; outras aeronaves reportando | Condições normais e outras aeronaves sem problemas | Dados de rota e reportes de outras aeronaves | Meteorologia/controle de tráfego | externo; dias | B | aberta |
| H5: Informação/humano/organizacional: tripulação ou preparo operaram com indicação/procedimento que não refletia o estado real; premissa de projeto/mudança não propagada [INTUICAO] | Depoimentos, treinamento, procedimentos e mudança recente mal propagada | Procedimentos e informação consistentes com estado real | Entrevistas e documentos | Tripulação; treinamento; qualidade; auditoria | interno; dias | M | aberta |

### Artefato discriminante e plano de coleta
- Artefato discriminante: gravadores de voo (dados e voz): sequência temporal e parâmetros dos motores/sistemas separam H1/H2/H4; registros de preparo do voo separam H1 de H2/H3.
- Já existe e posso pedir de graça (pedir primeiro): gravadores; registros de preparo do voo; registros de manutenção e diferimentos; depoimentos. Rodada 02+: relatórios e avisos prévios da auditoria/qualidade/segurança, acompanhamento de recomendações, quem decidiu a priorização, quem mais viu isto (outros operadores/fabricante/regulador), dado na origem (fabricante).
- Após 4 pedidos sem mudar o ranking: n/a.

### Pedidos e log de consultas
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| 01 | P-01-1 ACAO: conferência independente por partida nos demais aviões do modelo | diretoria/despacho | contenção (todas) | baixo | sim | pendente | n/a | |
| 01 | P-01-2 ACAO: preservar aeronave, gravadores, registros, amostras | guarda/investigador | todas | baixo | sim | pendente | n/a | |
| 01 | P-01-3 ARTEFATO: gravadores de dados de voo e voz | órgão com acesso aos gravadores | H1/H2/H4 | dias | sim | pendente | | |
| 01 | P-01-4 ARTEFATO: registros de preparo do voo | despacho/preparo | H1 vs H2/H3 | dias | sim | Montreal/Ottawa: dados completos; voos anteriores: sem dado | sim: H1 sobe (densidade sem unidade, cálculo circular); H2/H4 caem | Registros de voos anteriores não existem/indisponíveis: possível padrão não verificável |
| R01-res | P-01-3 resultado | gravadores | H1/H2/H4 | 5d (voz) | sim | alarmes de pressão baixa de combustível, sequência dos dois motores, FMC "ampla", conferência em Montreal coincidia com o plano | sim | H4 refutada na prática; H2 enfraquecida |
| R01-res | P-01-1/P-01-2 resultado | operações / guarda | contenção | 1d | sim | executadas; 7 aeronaves 767; sem dado de partidas | n/a | C1 sem efeito mensurável conhecido |
| 03 | P-03-1 ACAO reforço da contenção (formulário com unidade, registro por partida, auditoria, inspeção das 6) | operações | contenção | 5d | sim | pendente | | |
| 03 | P-03-2 TESTE densidade medida da amostra e recálculo em kg | laboratório | H1 | dias | sim | pendente | | |
| 03 | P-03-3 CONSULTA técnico de manutenção 14 e 22/jul | manutenção | H1b, H3 | dias | sim | pendente | | |
| 03 | P-03-4 CONSULTA coordenação da transição métrica / 767 | gestão | H5 | dias | sim (conversa; mudança de forma após FORMAL sem dado) | pendente | | |
| R02-res | P-02-1..4 resultados | ver diário | H1/H1b/H3/H5 | 10d | | indicadores em branco em 3 datas; MEL violado; plano em kg e aeronave em kg; ficha sem unidade; auditoria sem dado | sim: H1b e H3 sobem (fato de MEL), H1 forte | P-02-4 FORMAL sem dado: trocar forma (conversa com quem decidiu) |
| 05 | P-05-1 CONSULTA Weir | manutenção/preparo | H1b, H3 | dias | sim | pendente | | |
| 05 | P-05-2 CONSULTA direção de operações/segurança (dono do procedimento) | companhia | H5 | dias | sim | pendente | | |
| 05 | P-05-3 CONSULTA regulador | autoridade | H5 | dias | sim | pendente | | |
| 05 | P-05-4 TESTE processador e fiação | fabricante/investigação | H1b | semanas | sim | pendente | | |
| R04-res | P-04-1..4 | ver diário | H1b/H3/H5/H6 | 10d | | tripulação: 3 indicadores em branco, cálculos com mesmo 1,77; abastecedor: padrão da estação; fabricante e checklist sem dado | sim: H5/H3 sustentadas; H6 sem resposta | Cálculo 3x com mesmo dado não é independente |
| 04 | P-04-1 CONSULTA tripulação (comandante/copiloto) | tripulação | H1b, H5 | dias | sim | respondida | | |
| 04 | P-04-2 ARTEFATO diário técnico e registro de liberação entre 22/jul e o voo | manutenção/despacho | H1b, H3 | dias | sim | pendente | | |
| 04 | P-04-3 CONSULTA fabricante da aeronave (projeto de indicação e computador) | fabricante | H1b/projeto | dias | informal (suporte técnico) | pendente | | |
| 04 | P-04-4 CONSULTA abastecedor (unidade das fichas, quem definiu) | abastecedor Montreal | H1/H5 | dias | sim | pendente | | |
| R03-res | P-03-1..4 | ver diário | H1/H1b/H3/H5 | 5d | | densidade 0,803; subcarga 45%; MEL cumprido formalmente em 22/jul; ninguém sabe quem decidiu a transição | sim: H1 confirmada; H5 sustentada por "ninguém sabe" | |
| 02 | P-02-1 ACAO: contenção reforçada nas 7 aeronaves (unidade explícita + checagem independente) | operações | contenção | 1d | sim | pendente | | |
| 02 | P-02-2 ARTEFATO: registros de manutenção e diferimentos (indicação de quantidade) | manutenção/qualidade | H1b vs H1/H2 | dias | sim | pendente | | |
| 02 | P-02-3 ARTEFATO: unidade do plano/indicações e densidade real do combustível fornecido | despacho/fornecedor | H1 | dias | sim | pendente | | |
| 02 | P-02-4 ARTEFATO: relatórios e avisos prévios de auditoria/qualidade/segurança sobre metrização e acompanhamento das recomendações | auditoria interna | H5 | dias | provavelmente sim | pendente | | |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais já viu isto: desconhecido (pedir na R02: outros operadores, fabricante, regulador, histórico da própria aeronave).
- Quem decidiu, e com que informação: desconhecido (liberação do voo, preparo, priorização).

### Testes de sanidade
- Explica todos os sintomas?: ainda sem causa adotada.
- Remover a causa remove o problema?: n/a.
- Acionável/influenciável via terceiros?: sim (diretoria, regulador, fabricante).
- Evita culpar pessoa?: sim; foco em barreiras e processo.

### Itens não explicados
Nenhum para a causa física. Não explicados: (a) por que os indicadores ficam em branco com o canal 2 energizado e quem re-armou o disjuntor após a manhã de 23/jul (R-05-4b; indicador funcionava na manhã, R-05-1a); (b) causa raiz do defeito do processador (ensaio sem dado); (c) projeto do computador de voo (fabricante sem dado); (d) por que Ottawa foi liberado sem registro; (e) quem decidiu as unidades e quem é dono do procedimento; (f) por que a lista de verificação não existe/não há dado; (g) falta de dado de voos anteriores.

### Causa-raiz adotada
- Causa única justificada: não é causa única: multicausal por camada (tabela abaixo). Causa física adotada [fato]: combustível a bordo 45% do exigido por erro de unidade no preparo.
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| física/técnica | Esgotamento de combustível: 10.117 kg ao sair de Montreal contra 22.300 kg exigidos | [fato] | R-03-2a/b/c, R-01-3a |
| lógica/projeto/processo | Cálculo de preparo com densidade sem unidade (ficha em libras/L por inferência, formulário rotulando kg), conferência que repetiu a mesma aritmética (não independente); computador de voo com quantidade digitada sem cruzamento com a medição | [fato] (cálculo, ficha, conferência); [hipótese] (projeto do computador) | R-01-4a, R-01-3b, R-02-3d; falta fabricante |
| humana/informação | Aeronave despachada com indicadores em branco / informação da restrição não chegou a quem preparou o voo; tripulação tratou alarme como bomba | [hipótese] (parcial [fato] diário 22/jul) | R-02-2a/b, R-03-3a; falta tripulação, liberação |
| organizacional/regulatória | Transição métrica parcial (só o 767 em kg), sem revisão comprovada de fichas, formulários, treinamento e avaliação de risco; alerta público prévio sem ação; auditoria sem dado | [fato] (parcial: ninguém sabe quem decidiu; sem dado de auditoria) / [hipótese] (causa) | R-03-4a..d, R-02-4 |

### Critério de encerramento da investigação
- O que mudaria minha conclusão?: evidência objetiva (gravadores, medições, registros) discordante.
- Já tenho essa evidência? não.
- O que falta pedir: ver plano; custo de esperar alto com frota exposta, por isso contenção primeiro.
- Tolerância a risco / data-limite: baixa; decisão de frota em dias; investigação em poucas semanas.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz efetividade/viabilidade/aceitabilidade/custo; barreiras independentes [complementar — fora da base].

### Contradições (melhorar A piora B)
Mais conferências manuais (A) aumentam atraso e carga de trabalho (B); resolvido tirando a dependência de cálculo manual e unidades mistas, não acrescentando passos.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1. Não fazer nada além da contenção atual (reprovada: deixa barreira única e dependente de ação humana).
2. Eliminar o cálculo manual: aeronave não despacha com indicação de quantidade inoperante (sem exceção de vareta) até haver sistema que não dependa de conversão manual.
3. Eliminar a mistura de unidades: uma única unidade (massa em kg) em todos os documentos, fichas dos abastecedores e aeronaves, com unidade impressa em cada campo; abastecedores informados e treinados.
4. Barreira independente: verificação cruzada obrigatória da quantidade (indicação da aeronave × vareta × consumo planejado × requerido, por pessoas e método diferentes) e checagem de razoabilidade (massa plausível em relação à tabela do manual).
5. Treinamento e procedimento: cálculo por vareta no 767 treinado, dono formal do procedimento e do cumprimento do MEL, passagem de informação por escrito sobre restrições (disjuntor etiquetado, estado, o que exige o MEL).
6. Projeto: pedir ao fabricante cruzamento do valor digitado no computador de voo com indicação e consumo e alerta de divergência; revisão independente da análise de segurança.
7. Governança: gestão de mudança para a conversão métrica (dono, avaliação de risco, revisão de formulários, treinamento), canal para alertas externos e auditoria com acompanhamento de recomendações.
8. Solução flutuante: nenhuma trazida.
Contramedida interina: bloqueio de despacho do 767 com indicador em branco ou condição do MEL não cumprida; critério de retorno: itens 3, 4 e 5 em vigor e processador investigado.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 2 eliminar cálculo manual/despacho com indicação inoperante | alta | média | média | médio | atrasos | alto |
| 3 unidade única | alta | média | alta | baixo/médio | transição | alto |
| 4 verificação cruzada independente | alta | alta | alta | baixo | trabalho extra | alto |
| 5 treinamento/dono do procedimento | média | alta | alta | baixo | nenhum | médio |
| 6 projeto do computador | alta | baixa (prazo) | média | alto | — | médio |
| 7 governança da mudança | alta | média | média | médio | burocracia | alto |
| 1 nada | baixa | alta | baixa | zero | risco mantido | baixo |

### Solução(ões) escolhida(s)
Curto: manter bloqueio; 3 e 4 em vigor. Médio: 5 e 7. Longo: 6 e 2. Barreira independente do componente que falhou: sim (4 e 6). Revisão independente (regulador/fabricante): recomendada.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Piloto do formulário novo e do registro por partida nas 6 aeronaves, com auditoria diária (em vigor desde T0+20d).

### Experimentos
E1: voos com divergência intencional simulada no despacho (unidade trocada) para ver se a barreira 4 a detecta antes da partida. Critérios: detecção em 100% (N declarado; liberação escalonada); parada se 1 falha. Não executado; não escrevo scripts.

### Resultados
Sem resultado de teste da solução (fora do escopo das 5 rodadas). Efeito reportado pela operação: ~80% de redução do risco com adesão estimada 85% (R-02-1a) [estimativa da empresa, não medida].

### Decisão (perseverar / pivotar / parar)
Perseverar com contenção; validar E1 antes de retirar o bloqueio.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: % de partidas com registro completo em kg (alvo 100%); divergências detectadas por mês; voos despachados com indicador em branco (alvo 0); dono: chefia de operações; desvio: parar despacho.

### Automação / padronização (opcional)
Só após simplificar a unidade; não automatizar o que ainda mistura unidades.

### Resultado final
Causa física e de processo estabelecidas com evidência; camada organizacional parcial; causa dos indicadores em branco e do projeto do computador não fechadas. LIMITE DE RODADAS ATINGIDO.

### Lições
O mesmo número, mesma fonte e mesmo método três vezes dão consistência, não independência. A ficha sem unidade e a conversão métrica parcial criaram a oportunidade; a liberação de manutenção sem remissão ao MEL e sem passagem de informação à tripulação tirou a barreira da indicação. A análise não explica quem re-armou o disjuntor e por que a causa dos indicadores em branco segue desconhecida.

### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
- Cynefin — classificar domínio; contenção/modo incidente; FTA/o que mudou/barreiras e 5 Porquês [complementar — fora da base]; recálculo com densidade medida (teste de causa); matriz de soluções.

## Ciclos de reabertura
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-06 · check de fechamento · 0 alerta(s) de portão (limpo)
- 2026-11-06 · check de fechamento · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- T0+37d · Fechamento · Limite de rodadas atingido (5). Decisão minha: fechar com a lista do que ainda pediria; aviso: camada organizacional e projeto do computador sem evidência decisiva; aceite de risco: investigador, até nova evidência; reverte-se mantendo bloqueio de despacho e revisão independente.
- T0+35d · Rodada 05 · Tripulação: encontrou 3 indicadores em branco, disjuntor etiquetado e liberação assinada; foi informada por Weir de problema e vareta, não do disjuntor; 3 cálculos independentes na aparência usaram o mesmo 1,77 sem unidade e o resultado igual ao exigido deu confiança (conferência não independente, [fato] R-04-1b); sem treinamento em vareta no 767; abastecedor: valor padrão da estação para qualquer aeronave, nunca avisado do kg [fato R-04-4c/d]. Fabricante: sem dado sobre o projeto (H6 não resolvida). Lista de verificação: sem dado (10d).
- T0+35d · Rodada 05 · Decisão: última rodada com pedidos: Weir, direção de operações/segurança (dono do procedimento, MEL), regulador, ensaio do processador. Aviso: a causa organizacional e o projeto do computador podem ficar sem evidência; aceite meu, registrado no relatório. Contenção inalterada (bloqueio de despacho vigente).
- T0+25d · Rodada 04 · H1 confirmada com evidência (densidade medida + consumo do gravador). Causa provisória registrada na tabela de causa-raiz como [fato] técnico/projeto; camada organizacional ainda [hipótese]. Decisão: pedir tripulação, liberação, fabricante, abastecedor na R04; regulador e processador removido na R05. Aviso: faltam respostas sobre quem decidiu; aceito o risco.
- T0+25d · Rodada 04 · Contenção: bloqueio de despacho em vigor desde T0+21d; decisão: sem nova ACAO nesta rodada; critério de retirada inalterado; sugerir barreira independente na Fase 4 (verificação cruzada indicação × vareta × computador, treinamento, formulário).
- T0+20d · Rodada 03 · Adesão de 85% e efeito de ~80% quando cumprida deixam risco residual relevante e sem registro de voos; decisão minha: reforço P-03-1 (formulário, registro por partida, auditoria, inspeção das 6 aeronaves).
- T0+20d · Rodada 03 · Auditoria interna sem dado (FORMAL): aprendizado registrado; decisão: trocar a forma, perguntar a quem decidiu a transição (P-03-4) e não repetir FORMAL ao mesmo destino. Camada organizacional ainda sem evidência própria: aviso, decisão de seguir.
- T0+20d · Rodada 03 · Hipótese H1 (subcarga por unidade) forte, mas só adotarei como causa com a densidade medida (P-03-2). H1b/H3: MEL violado pela liberação (fato); falta o que o técnico sabia/fez.
- 2026-11-06 · check · 3 alerta(s) de portão: Fase 3 ×2, Log ×1
- T0+10d · Rodada 02 · Mundo informou 7 aeronaves; C1/C2 executadas sem efeito observável. Decisão minha: reforçar contenção (P-02-1: unidade explícita em todo número de combustível e checagem por método independente, não repetição do mesmo cálculo), porque a conferência em Montreal repetiu o mesmo cálculo (barreira não independente) [fato R-01-3b/4a].
- T0+10d · Rodada 02 · Notícia/parlamentar: pistas de fonte não coletada; não as uso como evidência; viram pedido P-02-4 (auditoria/recomendações). Aviso: camada organizacional ainda sem evidência própria; decisão: pedir já na R02.
- T0+10d · Rodada 02 · decisão: manter lista de itens não explicados e cobrir nas R03: por que a aeronave tinha só vareta e cálculo manual (indicador de quantidade?); por que cálculo "circular" (abastecimento deduzido do plano) não detectou; voos anteriores sem registro (padrão?); por que dois motores apagaram em sequência com ~2 min (esperado se cada tanque esgotou?) a verificar; por que "ninguém ouviu" o aviso de perda dupla (treinamento/projeto).
- 2026-11-06 · check · 1 alerta(s) de portão: Fase 3 ×1
- T0+0d · Fase 0/1 · Incidente com exposição ativa da frota: modo=incidente, contencao=ativa; decisão minha: contenção interina C1/C2 antes de investigar a fundo.
- T0+0d · Fase 2 · Fase 2 retroativa (variante "esperávamos × aconteceu"); decisão minha: aceitar declaração sem baseline numérico da frota (desconhecido, pedir). Aviso registrado.
- T0+0d · Fase 3 · Aviso: hipóteses sem dado de evidência ainda; decisão: seguir com plano de coleta da R01 e pedir camada organizacional na R02 (auditoria/qualidade, recomendações anteriores, quem decidiu, quem mais viu, dado na origem).
- T0+0d · Fase 1 · Pré-mortem C1: "pode agravar?" pode gerar falsa segurança; decisão: aceitar como interina, com critério de retirada; aceite de risco: investigador (eu), até a causa ser explicada, reverte ao suspender a conferência.
