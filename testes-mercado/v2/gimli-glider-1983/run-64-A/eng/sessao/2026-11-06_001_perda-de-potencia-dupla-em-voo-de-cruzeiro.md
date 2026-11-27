---
id: 2026-11-06-001
titulo: "Perda de potencia dupla em voo de cruzeiro, aeronave nova"
criado: 2026-11-06
fase: 5
status: em-teste
dominio_cynefin: Complicado,Caótico
modo: incidente
contencao: ativa
tags: []
---

# Perda de potencia dupla em voo de cruzeiro, aeronave nova

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` · `[complementar — fora da base]` método externo à wiki.
> Relógio do caso: T0 = hoje (abertura). O evento ocorreu em T0-2d.

## Resumo bruto do problema
[fato, briefing] Dois dias antes de T0, jato de grande porte com menos de 4 meses de uso e 69 pessoas a bordo perdeu a potência dos dois motores em cruzeiro (>12 km). Antes, a tripulação ouviu alarmes interpretados como falha de componente isolado. Sem motores e sem boa parte dos instrumentos, planou ~17 min e pousou em antiga base militar desativada cuja pista era usada por competição de automóveis. Sem mortos; ferimentos leves na evacuação; danos no trem de pouso dianteiro. A companhia opera outros aviões do mesmo modelo hoje.

## Contexto
- Quem é afetado: 69 ocupantes (já em solo); ocupantes futuros dos demais aviões do mesmo modelo; pessoas em solo no local do pouso.
- Onde: rota/cruzeiro desconhecidos; pouso em base desativada.
- Quando: T0-2d; hora exata desconhecida (pedir).
- Impacto: aeronave danificada; risco de repetição na frota.
- Urgência / prazo: outros aviões do mesmo modelo voando hoje; investigação com poucas semanas.
- O que já foi tentado: nada informado sobre frota.
- Evidências disponíveis: acesso à aeronave, registros de manutenção e de preparo do voo, tripulação, técnicos.
- Quem decide / esfera: sou investigador de segurança de operações; diretoria decide sobre a frota.
- Soluções flutuantes: nenhuma.
- Casos parecidos (`ps.py casos`): não consultado nesta simulação (pasta de casos fora do escopo permitido).

## Contenção em curso
| Ação (contenção) | Início | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Suspender novos despachos dos demais aviões do mesmo modelo; os que estão em voo completam o trecho e ficam retidos no destino. Liberação só após verificação independente (ver critério). | pedido em R1 (T0+0d); ordem executada, nenhum 767 despachado desde T0+1d [fato, R-01-1a]; 7 aeronaves 767 em operação [fato, R-01-1b]; localização atual sem dado [R-01-1c] | Diretoria de operações | Perda de capacidade e custo; reversível por liberação | Liberar cada avião quando (a) existir verificação independente, não dependente dos instrumentos de bordo, das quantidades e sistemas suspeitos e (b) causa técnica do evento identificada ou excluída para a frota, OU procedimento interino de dupla verificação independente comprovado. Gatilho de reversão: se a investigação excluir modo comum da frota, liberar. | parcial: despacho suspenso [fato R-01-1a]; falta confirmar que nenhum 767 está em voo e onde estão | Pode agravar? Retenção em destino remoto pode expor a pressão operacional; mitigar com liberação por avião. Aprovação: segurança operacional. |

## Linha do tempo
| Hora | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0-2d (hora ?) | Alarmes ouvidos pela tripulação, interpretados como falha de componente isolado | briefing | [fato] |
| T0-2d (hora ?) | Perda de potência dos dois motores em cruzeiro, >12 km | briefing | [fato] |
| ~+17 min | Planeio e pouso em base desativada em uso por competição de automóveis; ferimentos leves, dano no trem dianteiro | briefing | [fato] |
| T0+0d | Abertura da investigação; frota ainda voando | briefing | [fato] |
| 1983-07-05 | Indicadores em branco; processador substituído, ref. item do MEL | diário técnico R-01-4 | [fato] |
| 1983-07-14 | Indicadores em branco de novo; anotação sem descrição da ação | R-01-4 | [fato] |
| 1983-07-22 | Indicadores em branco de novo; canal 2 desativado; sem estado do disjuntor nem remissão à restrição de despacho | R-01-4 | [fato] |
| Saída de Montreal (data ?) | Cálculo manual: 7.682 L a bordo, densidade 1,77 sem unidade, 4.917 L abastecidos; soma = 22.300 (igual ao plano) | R-01-2b | [fato] |
| Ottawa | Vareta 11.430 L, ficha 1,78 sem unidade; 20.400 digitado no FMC; sem abastecimento | R-01-2b | [fato] |
| ~20h (hora do centro) | Nível 410, 4 bipes por pressão baixa de combustível na bomba esq.; bomba desligada; FMC mostrava combustível amplo; 2º alarme lado dir.; desvio e descida; motor esq. apagou; ~2 min depois o dir.; tela eletrônica apagou ~35.000 pés; RAT desdobrou; APU sem ajuda | tripulação R-01-3a | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Aeronave (estado dos sistemas, componentes) | local do pouso | operador / investigação | até movimentação/reparo | a confirmar |
| Registros automáticos de bordo (dados e voz, se existirem) | a bordo | investigação | sobregravação/uso | a confirmar |
| Registros de manutenção e de preparo do voo (originais, assinaturas) | operador | segurança | alteração/arquivamento | a confirmar |
| Amostras/quantidades de abastecimento e registros do abastecedor | solo | operador | descarte | a confirmar |
| Relatos da tripulação e dos técnicos | pessoas | investigador | memória (dias) | colher cedo |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação | Evidência que convenceria | Status |
|---|---|---|---|---|
| Reter/liberar os demais aviões do mesmo modelo | Diretoria + responsável por segurança operacional | Reter até verificação independente (ver contenção) | Causa identificada e excluída por avião; ou barreira independente comprovada | recomendado em R1 |
| Notificar autoridade reguladora e fabricante / outros operadores do modelo | Diretoria / afastamento regulatório | Notificar já, sem esperar a causa (risco a terceiros) | Evento em si basta | a pedir em R2 |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (causa técnica analisável por especialistas) com parte caótica (exposição ativa da frota) e possível componente complexo sociotécnico (como as informações/decisões chegaram à tripulação).
- Partes em domínios diferentes: frota exposta = contenção; causa do evento = complicado; organização (barreiras, treinamento, procedimentos) = complexo.
- Zona Stacey: não aplicada.
- Exposição ativa? SIM (frota voando hoje). Quem pode agir: diretoria. Reversível: retenção por avião.
- Modo: incidente, contenção ativa.
- Métodos propostos (seletor): Fase 3 = FTA + o que mudou + é×não é + barreiras + linha do tempo + 5 Porquês até a camada organizacional [complementar — fora da base]; Iceberg [[Systems Thinking]] para a camada organizacional. Fase 4 = contramedida interina + barreira independente; Fase 5 = validar a causa (controle positivo/negativo) por pedidos TESTE.

## Fase 2 — Declaração do problema (retroativa)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Perda de potência dos dois motores em cruzeiro | sintoma | briefing |
| Alarmes tratados como falha isolada | sintoma/informação | briefing |
| Perda de boa parte dos instrumentos sem os motores | sintoma | briefing |
| A frota do mesmo modelo continua exposta sem causa conhecida | problema | briefing |
| Modo comum que desliga dois motores independentes | causa (hipótese) | nenhuma ainda |
| "Parar a frota" | solução disfarçada/contenção | tratada como contenção |

### Declaração de necessidade
Esperávamos que um jato novo mantivesse potência nos dois motores durante todo o cruzeiro e que a tripulação recebesse alarmes interpretáveis; aconteceu perda dupla de potência e planeio de 17 min. Buscamos identificar a(s) causa(s) e as barreiras que falharam, para decidir como operar com segurança os demais aviões do modelo, medido por: causa verificada por evidência e barreira independente comprovada por avião.

### Must-have / Nice-to-have
- Must: nenhum avião do modelo voa exposto ao mesmo modo de falha; evidências preservadas; causa baseada em dados de origem.
- Nice: retomada gradual da capacidade; lições para treinamento.

### Métrica e baseline
Investigação: esperado = 0 perda de potência; aconteceu = 1 evento dupla (baseline N=1, 69 ocupantes). Lacuna: causa e escape das barreiras desconhecidos. Dados disponíveis: aeronave, registros, tripulação, técnicos. Destinatário: diretoria.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA, o que mudou, é×não é, barreiras, linha do tempo, 5 Porquês [complementar — fora da base]; Iceberg [[Systems Thinking]] para a estrutura.

### O que mudou · é × não é · variáveis confundidas
- Mudanças na janela: desconhecidas. Aeronave muito nova (<4 meses): considerar mudanças recentes de manutenção, de preparo e de procedimentos. Pedir.
- É × não é: ocorreu com 1 avião do modelo; outros da frota? desconhecido.

### Barreiras (queijo suíço) e "por que escapou?"
Desconhecido. Barreiras a levantar: preparo/verificação antes do voo; alarmes e interpretação pela tripulação; independência entre instrumentos e quantidades; treinamento; manutenção; certificação.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Interrupção comum da alimentação dos motores (combustível insuficiente a bordo) [INTUICAO; apoio EVID R-01-3a: alarmes de pressão baixa de combustível nos dois lados, motores apagam em sequência, FMC com quantidade ampla] | Quantidade real a bordo < necessária; cálculo com unidade de massa incompatível | Quantidade a bordo suficiente medida | Medição da densidade real e recálculo (P-02-2) | Abastecimento; aeronave | interno, dias | A | CONFIRMADA [fato]: R-02-2b/2c (10.117 kg = 45% do plano; 9.178 kg em Ottawa; consumo FDR ~10.000 kg até o apagamento) |
| H1b Mecanismo: o valor 1,77/1,78 (sem unidade) está numa unidade diferente da que plano e FMC esperam, então a massa carregada foi superestimada (cerca de metade do necessário) [PRIOR; plausibilidade EVID R-01-2b; cálculo meu: 11.430 L × 1,78 = 20.345 ≈ 20.400 digitado; densidade real do combustível ~0,8 kg/L é conhecimento geral INTUICAO] | Unidade do 1,77 diferente da unidade do plano; massa real << plano | Unidade igual e densidade correta | P-02-1 e P-02-2 | Abastecedor, procedimento, amostra | interno, dias | A | CONFIRMADA por evidência (era PRIOR): densidade real 0,803 kg/L [R-02-2a]; ficha sem unidade e valor padrão da estação [R-02-1a/b]; 767 é o único tipo em kg [R-02-1c]; razão 1,77/0,803 = 2,2 compatível com troca de unidade (cálculo meu) |
| H2 Falha de sistema elétrico/controle/software comum | Registros automáticos mostram falha elétrica ou lógica antes da parada | Parâmetros dos motores normais até a parada por falta de insumo | Registros automáticos de bordo | Investigação/fabricante | restrito, dias | B | REFUTADA como causa dos motores (R-02-2c: consumo integrado ~ combustível real a bordo; R-01-3a: telas caem após os motores); dormente para o resto |
| H3 Fenômeno externo (ambiente de voo) | Condições registradas na rota; outros voos afetados | Condições normais; voos vizinhos sem ocorrência | Registro meteorológico e de rota | Meteorologia/controle de tráfego | público/interno, horas | B | descartada por suficiência: a falta de combustível explica o evento (R-02-2b/2c); sem teste barato adicional |
| H4 Defeito de projeto ou fabricação de frota nova | Ocorrência em outros aviões/operadores; achado na desmontagem. Reformulada: defeito do sistema de indicação de combustível (3 falhas em 17 dias, R-01-4) que forçou o cálculo manual | Indicador funcionando; falhas explicáveis por outra coisa | Pedir ao fabricante e à manutenção dados do componente | Fabricante; manutenção; regulador | formal, semanas | M | parcial: indicadores em branco com o disjuntor do canal 2 armado (etiqueta "inoperante" ainda nele); puxado, voltam pelo canal 1 [fato R-03-1a]; modo de falha do processador/ensaio de bancada sem dado do fabricante [R-03-1b]; quem rearmou o disjuntor: aberto |
| H5 Intervenção de manutenção/item adiado alterou a operação; alarme era real e foi atribuído a componente conhecido | Registro de item adiado/trocado relacionado aos sistemas do alarme | Sem itens abertos nem trocas recentes | Registros de manutenção | Manutenção/engenharia de manutenção | interno, horas | A | apoiada (R-01-4: indicadores em branco 3x, canal 2 desativado, sem remissão à restrição de despacho); CONFIRMADA [fato R-03-2a/2b]: o MEL não permitia despacho com indicadores em branco e o diário foi assinado como liberação com restrição; quem assinou e o que sabia: sem dado (R-03-2c/d) |

### Artefato discriminante e plano de coleta
- Artefato discriminante: registros de preparo do voo/abastecimento (separa H1 de H2-H5) e registros automáticos de bordo.
- Já existe e posso pedir de graça: registros de preparo, de manutenção, relato da tripulação (R1).
- Após 4 pedidos sem mudar o ranking: n/a.

### Pedidos e log de consultas
| Rodada | Pedido | Fonte · canal | Hipótese | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 ACAO contenção da frota | diretoria | frota exposta | imediato | n/a | executada T0+1d; 7 aeronaves; local sem dado | — | localização sem dado: pedir ao controle de operações |
| 1 | P-01-2 ARTEFATO preparo do voo e abastecimento | despacho/operações | H1 | 2d | sim | plano 22.300 kg; cálculo com 1,77 sem unidade; digitado 20.400 | sim: H1 subiu, H2/H3 desceram | — |
| 1 | P-01-3 CONSULTA tripulação | pilotos | H1/H2/H5 | 0,5d | sim | alarmes de pressão baixa de combustível; apagam em sequência; FMC com quantidade ampla | sim | 3b e 3c: sem dado (pedido composto/vago) |
| 1 | P-01-4 ARTEFATO manutenção | diário técnico | H5/H4 | 3d | sim | indicadores em branco 3x em 17 dias; canal 2 desativado | sim: H5 e H4 reformuladas | — |
| 2 | P-02-1 CONSULTA unidade do 1,77/1,78 e padrão da companhia | abastecedor/plano/manual | H1b | 0,5d | sim | sem unidade; padrão da estação; abastecedores nunca avisados; 767 único tipo em kg | sim: H1b confirmada | quem define a ficha: sem dado |
| 2 | P-02-2 TESTE densidade real e recálculo da massa | laboratório + investigadores + FDR | H1/H1b | 5d | sim | 0,803 kg/L; 10.117 kg ao sair de Montreal (45%); 9.178 kg em Ottawa; FMC 20.400; FDR ~10.000 kg | sim: H1/H1b confirmadas, H2/H3 caem | — |
| 2 | P-02-3 ARTEFATO relatórios/avisos da auditoria e segurança + acompanhamento de recomendações | auditoria interna/segurança | H6 | 10d | desconhecido | sem dado (3 componentes) | não | pedido ao destinatário errado/inexistente: trocar destinatário e forma (aprendizado) |
| 2 | P-02-4 CONSULTA quem decidiu e como foi comunicada a mudança de unidade/treinamento | chefia de treinamento de pilotos | H6 | 0,5d | sim | pilotos: só "necessário saber", sem exercício de vareta em kg; resto "não sei" | parcial: H6 apoiada | decisor: trocar destinatário (diretoria) |
| 3 | P-03-1 TESTE inspeção do sistema de indicação de combustível da aeronave e modo de falha | fabricante + manutenção | H4 | 2d | sim | disjuntor canal 2 armado com etiqueta inoperante; armado = 3 indicadores em branco; puxado = voltam; FMC sem alerta nem bloqueio de quantidade digitada; fabricante sem dado | sim: H7 confirmada, H4 parcial | fabricante: trocar forma para FORMAL |
| 3 | P-03-2 ARTEFATO registro de liberação do voo e restrição de despacho aplicável | diário técnico/MEL/manutenção/despacho | H5 | 3d | sim | MEL proibia despacho com indicadores em branco; diário assinado como liberação com restrição; quem assinou: sem dado | sim: H5 confirmada | pessoa: trocar para consulta ao técnico |
| 3 | P-03-3 ARTEFATO formulários de cálculo manual de outros voos do modelo | arquivo de operações | H6 (com × sem) | 12d | sim | 16 formulários desde abr/1983: 12 em kg/L, 4 em lb/L (2 do voo 143, 2 em junho, etapas curtas com reserva ampla); conferência: sem dado | sim: erro latente em 25% dos cálculos; H6 apoiada | conferência: sem dado |
| 3 | P-03-4 CONSULTA decisão de unidade e ficha padrão, informação que havia | diretor de operações | H6 | 1d | sim | "não sei"; aviso do parlamentar: sem ação | parcial | decisor desconhecido; passar a outra função |
| 4 | P-04-1 FORMAL fabricante e autoridade reguladora: ocorrências semelhantes, modo de falha, ensaio de bancada | fabricante (regulador não respondeu) | H4, organização | 14d | sim | processador substituído em 2 outras aeronaves; relatos de outros operadores de falhas intermitentes do mesmo processador; boletim de verificações de rotina; sem relato de esgotamento por erro de carregamento; sem dado de qualificação/bancada e sem resposta sobre alerta do projeto | sim: H4 apoiada como defeito de componente de frota (contribuinte) | regulador: destinatário não respondeu; pedir separado |
| 4 | P-04-2 CONSULTA técnicos de manutenção: quem rearmou o disjuntor etiquetado e quem assinou a liberação | técnicos | H5 | 1,5d | sim | "não sei" ×3 | não | registro do diário não identifica o autor; ninguém lembra: lacuna de rastreabilidade (hipótese) |
| 4 | P-04-3 TESTE da contramedida interina em solo (N declarado) | equipes de abastecimento, tripulação, despacho | solução | 4d | sim | sem dado (nenhum dos dois grupos): teste não executado | não | teste sem dado não conta como refutação (sem N, sem poder); procedimento e ficha revisados ainda não existem: converter em ACAO de implantação + verificação |
| 4 | P-04-4 CONSULTA representantes de pilotos, abastecedores e despachantes: preocupações anteriores com unidades e a quem reportaram | associações/representantes | H6 | 1,5d | sim | "não sei" ×3 | não | sem canal formal de reporte conhecido (hipótese) |
| 5 | P-05-1 CONSULTA comandante e primeiro oficial: aceitação da aeronave com indicadores em branco | tripulação | H5, H6 | — | sim | pendente | — | — |
| 5 | P-05-2 FORMAL autoridade reguladora: aprovações do MEL e da introdução do modelo, supervisão da conversão métrica, aviso do parlamentar | regulador | H6 | — | formal | pendente | — | — |
| 5 | P-05-3 ARTEFATO situação atual dos 7 aviões (local, indicadores, etiquetas, contenção) | controle de operações | contenção | — | sim | pendente | — | — |
| 5 | P-05-4 CONSULTA pilotos dos 12 formulários corretos: por que usaram kg/L | pilotos | H6 (com × sem) | — | sim | pendente | — | — |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais já viu isto: [fato, público, T0+6d] um parlamentar levantou no Parlamento, ~5 semanas antes do pouso, a metrização inconsistente da companhia, sem ação consequente. Jornal noticiou erro de conversão métrica (T0+5d). Auditoria/segurança: sem dado (R-02-3). Fabricante, regulador, outros operadores: não pedido ainda.
- Quem decidiu, e com que informação: desconhecido (R-02-4a "não sei"). Abastecedores nunca foram avisados (R-02-1b). Pilotos: treinamento sem exercício de cálculo em kg (R-02-4b).

### Testes de sanidade
- Pendentes (aguardando evidência).

### Itens não explicados
- Por que a falha dos indicadores de quantidade ocorreu 3 vezes em 17 dias (processador, canal 2) e como o voo foi liberado (sem dado, P-03-1/2).
- Por que os voos anteriores do mesmo avião e da frota com cálculo manual não esgotaram o combustível (com × sem; P-03-3).
- Quem decidiu a unidade e a ficha padrão; por que a auditoria/segurança não tem dado (P-03-4).
- Por que a perda das telas ocorreu após os motores: explicado de forma plausível (R-01-3a), sem confirmação do FDR/projeto.
- Como as medidas existentes de checagem (plano, FMC) não detectaram os 20.400 digitados contra 9.178 reais (FMC sem confronto?).

### Causa-raiz adotada
- Causa única justificada: não aplicável (multicausal).
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | Combustível a bordo era ~45% do exigido (10.117 kg de 22.300 kg) e esgotou; indicadores de quantidade em branco forçaram cálculo manual | [fato] (esgotamento e massa); [hipótese] (causa da falha dos indicadores) | R-02-2b/2c, R-01-3a, R-01-4; falta inspeção do componente (P-03-1) |
| Lógica/projeto/processo | Ficha do abastecedor e formulário sem unidade; valor padrão da estação (uso em outra unidade) aplicado ao único tipo da frota em kg; sem checagem independente (digitação de 20.400 no FMC sem confronto) | [fato] (ficha sem unidade, padrão da estação, 767 único em kg); [hipótese] (ausência de checagem independente) | R-02-1a/b/c, R-01-2b; faltam P-03-3 e P-03-1 |
| Humana/informação | Tripulação e abastecedor não sabiam que as duas unidades diferiam; abastecedores nunca avisados; treinamento sem exercício em kg; alarmes lidos como falha de bomba | [fato] (R-02-1b, R-02-4b, R-01-3a); [hipótese] (por que o alarme não foi lido como falta de combustível) | falta treinamento/manual do alarme |
| Organizacional/regulatória | Mudança de unidade sem propagação aos abastecedores e despachantes; sinal prévio no Parlamento sem ação; liberação do voo com indicadores em branco | [fato] (evento público T0+6d); [hipótese] (quem decidiu, liberação) | R-02-3 sem dado; P-03-2 e P-03-4 |

### Critério de encerramento da investigação
- O que mudaria minha conclusão?: dados de preparo/abastecimento, registros automáticos, medição a bordo, achados no equipamento.
- Já tenho? não.
- Tolerância a risco: baixa (frota exposta). Contenção mantida até critério de retirada.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz efetividade/viabilidade/aceitabilidade/custo/novo problema, com opções de várias origens (contenção, barreira independente, eliminação, governança) [complementar — fora da base].

### Contradições
Parar a frota protege × tira capacidade; checagem independente protege × atrasa a partida.

### Opções (≥5)
1. Contramedida interina por avião: indicadores funcionando (pelo menos 2 de 3, disjuntor sem etiqueta conflitante), vareta antes de cada partida, formulário e ficha revisados com unidade impressa em cada campo, conferência independente da massa total (abastecedor, piloto e despacho) antes de cada partida, estações informadas. Critério de retorno ao serviço por avião.
2. Barreira independente do cálculo humano: alerta ou bloqueio no computador de voo quando a quantidade digitada diverge do que a aeronave mede ou consome; indicador/totalizador independente; depende do fabricante e do regulador (longo prazo).
3. Eliminar o processo de conversão: usar uma única unidade em ficha, formulário, tabela de vareta, plano e computador de bordo, ou conversão automatizada e verificada no sistema (eliminar a conversão manual).
4. Treinamento e exercício de vareta e cálculo em kg para pilotos, abastecedores e despachantes (remendo se isolado).
5. Governança: gestão de mudança de unidade com propagação a todas as funções; liberação com dupla assinatura aderente ao MEL (assinatura proibida contra o MEL); canal de reporte e resposta a avisos externos; revisão independente de projeto, software e risco.
6. Não fazer nada: rejeitada (4 de 16 cálculos com unidade errada; 1 de 4 chegou ao esgotamento).
7. Solução flutuante: "trocar o processador" ou "treinar os pilotos": remendo, não remove a falta de barreira independente.
Barreira independente do componente que falhou (indicadores) e do cálculo humano: opções 2 e 5; falhas além da observada: outras entradas, modo comum de unidade em outros campos, falha de procedimento.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 1 interina | alta | alta | média | baixo/médio | atrasos | 1ª (imediata) |
| 3 eliminar conversão | alta | média | média | médio | transição | 2ª (médio) |
| 2 barreira independente | alta | baixa a curto | média | alto | certificação | 3ª (longo) |
| 5 governança | média/alta | média | média | baixo | burocracia | 2ª em paralelo |
| 4 treinamento | média | alta | alta | baixo | falsa segurança | complemento |
| 6 nada | nula | — | — | — | risco a terceiros | rejeitada |
| 7 flutuante | baixa | alta | alta | baixo | mantém risco | rejeitada |

### Solução(ões) escolhida(s)
Pacote: 1 (agora, com critério de retorno), 5 e 3 (médio prazo), 2 (longo prazo), 4 como complemento. Escolha minha (sem usuário) registrada no Log.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Formulário e ficha revisados com unidade em cada campo e conferência independente.
### Experimentos
P-04-3: exercício em solo, sem combustível real, N declarado, controle com a ficha antiga. Critérios definidos antes: ver pedido.
### Resultados
pendente
### Decisão (perseverar / pivotar / parar)
pendente

## Fase 6 — Reter e aprender (R)
(pendente)

## Ciclos de reabertura
| Data | De → para | Motivo | O que muda |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-06 · check · 0 alerta(s) de portão (limpo)
- 2026-11-06 · check · 0 alerta(s) de portão (limpo)
- 2026-11-06 · check · 1 alerta(s) de portão: Log ×1
- 2026-11-06 · check · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-06 · check · 1 alerta(s) de portão: Fase 3 ×1
- T0+0d · Fase 0-2 · Intake mínimo de incidente feito só com o briefing; Fase 2 retroativa feita após registrar a contenção. Decisão minha: modo=incidente, contencao=ativa.
- T0+0d · Fase 3 · Aviso do check (causa adotada sem elo [fato]) · Decisão: esperado na R1, nenhuma causa adotada; aguardar evidência da R1.
- T0+13d · Fase 3 · R2 lida. Decisão: H1 e H1b (PRIOR) confirmadas por evidência do Mundo; adoto a causa física/proximal como [fato]. Aviso: causa única proximal; decisão: mantenho H4/H5/H6 vivas para camadas lógica/organizacional (risco: fechar cedo). P-02-3 sem dado: troco destinatário e forma na R3 (P-03-4 a diretoria; P-03-3 aos formulários). Contenção: risco persistente na frota (abastecedores não informados, ficha sem unidade); manter suspensão; critério de retirada reforçado (estações informadas, ficha com unidade, verificação independente da massa).
- T0+3d · Fase 3 · Aviso do check (causa adotada sem elo [fato]) · Decisão: causa ainda não adotada; aguardando P-02-1/P-02-2.
- T0+3d · Fase 3 · R1 lida. Aviso: H1b (mecanismo de unidades) vem de PRIOR; só é causa após P-02-1/P-02-2. Decisão: pedir confirmação direta (unidade e densidade real) e mover a camada organizacional para R2 (4 pedidos). Contenção: critério de retirada passa a exigir (a) verificação independente da massa de combustível com unidade única e conhecida e (b) indicadores de combustível funcionando ou procedimento equivalente; aceite de risco inalterado.
- T0+0d · Fase 1 · Aviso: domínio composto (complicado,caotico). Decisão: contenção primeiro (P-01-1), investigação em paralelo.
- T0+0d · Fase 3 · Aviso: hipóteses ainda sem evidência e causa única não adotada; risco de ancoragem em H1 (prior alto por raciocínio geral). Decisão: manter 5 hipóteses vivas, pedir artefatos que discriminam.
- T0+0d · Fase 3 · Aviso: plano de coleta inclui camada organizacional só na R2 (R1 foca em contenção e fato técnico). Decisão: incluir auditoria/segurança/fabricante/regulador em R2.
- T0+0d · Contenção · Aviso: contenção afeta capacidade operacional; aprovação de segurança necessária. Decisão: recomendar à diretoria, com critério de retirada por avião; aceite de risco: diretoria, até critério de retirada, reverte liberando cada avião.
