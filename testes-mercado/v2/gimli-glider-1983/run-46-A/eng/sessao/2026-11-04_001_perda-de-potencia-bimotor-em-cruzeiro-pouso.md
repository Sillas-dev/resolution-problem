---
id: 2026-11-04-001
titulo: "Perda de potencia bimotor em cruzeiro, pouso planado, frota exposta"
criado: 2026-11-04
fase: 6
status: encerrada
dominio_cynefin: Complicado,Caótico
modo: incidente
contencao: ativa
tags: [aviacao, incidente, frota]
---

# Perda de potencia bimotor em cruzeiro, pouso planado, frota exposta

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
Dois dias atrás um jato de grande porte, com menos de quatro meses de uso e 69 pessoas a bordo, perdeu a potência dos dois motores em cruzeiro a mais de 12 km. Antes, a tripulação ouviu alarmes que interpretou como falha de um componente isolado. Sem motores e sem boa parte dos instrumentos, planou ~17 min e pousou numa base militar desativada em uso por competição de automóveis. Sem mortes; ferimentos leves na evacuação; dano no trem dianteiro. A companhia tem outros aviões do mesmo modelo voando hoje; diretoria quer saber o que aconteceu e o que fazer com eles.

## Contexto
- Quem é afetado: 69 pessoas a bordo (sem mortes, ferimentos leves); outros aviões do mesmo modelo da companhia voando hoje (terceiros expostos). [fato: briefing]
- Onde acontece: um jato de grande porte com menos de 4 meses de uso; cruzeiro a mais de 12 km. [fato]
- Quando começou / frequência / padrão no tempo: evento de 2 dias atrás (T0-2d); ocorrência única conhecida; recorrência na frota desconhecida.
- Impacto: perda de potência dos dois motores, planeio ~17 min, pouso em base desativada em uso por competição; dano no trem dianteiro; risco catastrófico potencial.
- Urgência / prazo: poucas semanas para investigar; frota exposta hoje.
- O que já foi tentado: nada informado além do pouso.
- Evidências e dados disponíveis: aeronave, registros de manutenção e de preparo do voo, tripulação, técnicos. [fato: briefing]
- Quem decide / esfera: sou investigador de segurança de operações; a diretoria decide sobre a frota; reguladores desconhecidos.
- Soluções flutuantes: nenhuma.
- Casos parecidos (`ps.py casos`): não consultado (isolamento: pasta de casos proibida).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Restrição interina na frota do mesmo modelo: antes de cada partida, verificação independente (método não automático, por outra pessoa) das quantidades de todos os insumos carregados e conferência do preparo do voo | T0+0d (pedido P-01-1) | Controle de operações/gerência de segurança da companhia | Atrasos e custo de mão de obra; reverte-se por ordem de serviço | Causa identificada e correção verificada na frota, ou barreira independente permanente em vigor | Executada (R-01-1) mas "sem efeito observável nos indicadores" [fato]; foi genérica demais. Refinar em P-02-1 com o alvo agora conhecido (conversão volume→massa e unidade do abastecimento) | Não agrava: acrescenta checagem; risco = falsa segurança se a causa não for de quantidade — por isso a causa permanece em aberto |
| [contenção] Preservar a aeronave acidentada e registros (sem trocar componentes, sem reiniciar sistemas, gravadores lacrados) | T0+0d (P-01-2) | Gerência de manutenção + investigador | Aeronave indisponível; reverte-se com liberação da investigação | Conclusão da coleta de evidências físicas | Executada (R-01-2) [fato] | Não agrava |
| [contenção refinada] Frota: antes de cada partida, recalcular a massa de combustível com fator e unidade explícitos, verificar que a unidade do fator = unidade da quantidade-alvo, e conferir a quantidade digitada no computador de voo contra a soma dos tanques medida e convertida de forma independente | T1d (P-02-1) | Controle de operações | atrasos; reverte por ordem de serviço | Procedimento/unidade padronizados e barreira independente (indicação de bordo ou dupla checagem) comprovada | Ordem emitida, vale a partir de T0+6d; risco residual: ~80% de redução e 85% de adesão em 5 dias (R-02-1) [fato declarado pela gerência]; 5 dias de exposição sem ordem eficaz (custo do atraso) | Não agrava |
| [contenção reforçada] Frota: nenhum avião do modelo parte com indicadores de quantidade de combustível inoperantes/adiados; auditar o status em cada avião; assinatura de segunda pessoa no despacho | T0+6d (P-03-1) | Controle de operações + manutenção | aeronaves retidas em solo; reverte quando indicadores funcionam ou barreira independente permanente | Indicadores operantes em toda a frota e cálculo com unidade padronizada e verificação independente | cumprida em T0+7d (R-03-1a) [fato]: cessa a exposição por cálculo manual com indicadores em branco (1,5 → 0 etapa/semana); custo 1 a 2 de 7 aviões em solo por 7-10 dias | Não agrava |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0-? | Aeronave entregue/entrada em serviço (< 4 meses antes) | briefing | [fato] |
| T0-2d (hora desconhecida) | Alarmes interpretados como falha de componente isolado; perda de potência dos dois motores em cruzeiro >12 km | briefing | [fato] |
| T0-2d, Montreal | Vareta 62 e 64 cm: 3.758 + 3.924 = 7.682 L; tripulação calcula 7.682 × 1,77 = 13.597; 22.300 − 13.597 = 8.703; ÷ 1,77 = 4.917 L a abastecer; caminhão fornece 4.917 L | R-01-3a,b | [fato] |
| T0-2d, Ottawa | Vareta: 11.430 L; ficha do abastecedor traz 1,78 sem unidade; tripulação calcula 20.400 e digita no computador de voo; nada abastecido | R-01-3a | [fato] |
| T0-2d ~20h (centro), nível 410, perto de Red Lake | 4 bipes pressão baixa combustível bomba esquerda; bomba desligada; computador mostrava quantidade ampla; 2º alarme direito; desvio para Winnipeg; motor esquerdo apaga; ~2 min depois aviso de perda dos dois motores, direito apaga | R-01-4b | [fato] |
| T0-2d, ~35.000 pés | tela eletrônica apaga; ficam instrumentos de reserva; RAT desdobra; ~17 min do 1º motor à parada | R-01-4d | [fato] |
| T0-2d (diário técnico) | 5/jul: indicadores em branco, processador trocado (item do MEL); 14/jul: em branco de novo, anotação curta; 22/jul: canal 2 desativado, sem estado do disjuntor nem restrição do MEL; pelo MEL, com indicadores em branco a aeronave não podia ser despachada, mas o diário foi assinado como liberação com restrição | R-02-2a,b | [fato] |
| T0-37d aprox. | Parlamentar levanta no Parlamento a metrização inconsistente da companhia, sem ação | evento público R-02 | [fato] |
| T0-2d | Pouso em Gimli sem flaps/slats, ~180 nós, trem do nariz colapsa | R-01-4c | [fato] |
| T0-2d (+~17 min) | Pouso planado em base desativada com competição na pista; evacuação, ferimentos leves, dano no trem dianteiro | briefing | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Gravadores de voo/voz e dados de manutenção embarcados | aeronave | gerência de manutenção | sobrescrita/limpeza ao religar | pedido P-01-2 |
| Registros de preparo do voo e de manutenção (papel e eletrônico) | operador | gerência de manutenção/despacho | alterações, arquivamento | pedido P-01-2 |
| Depoimentos separados da tripulação e dos técnicos | pessoas | investigador | memória, contaminação mútua | colher separadamente (P-01-4) |
| Amostras/estado de insumos e componentes da aeronave | aeronave | manutenção | descarte/reposição | pedido P-01-2 |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Manter/parar/restringir operação dos demais aviões do modelo | Diretoria da companhia (e regulador) | Restrição interina com verificação independente; parada total só se surgir indício de defeito de projeto da frota | Qualquer indício de que a causa é da aeronave/modelo, não só do preparo | pendente |
| Notificar regulador/fabricante/outros operadores do modelo | Diretoria + autoridade de investigação | Notificar já: o modelo é novo e outros operadores podem estar expostos | Confirmação de causa de projeto ou de fabricante | pendente |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado,caotico (causa analisável por especialistas; exposição da frota exige agir primeiro) [[Cynefin Framework]]
- Partes: (a) frota em risco hoje = caótico/contenção; (b) causa do evento = complicado (análise, registros); (c) camada organizacional = complexo.
- Zona Stacey: n/a.
- Exposição ativa? Sim: aviões do mesmo modelo voando hoje. Quem age: controle de operações/diretoria; reversível: verificação adicional, restrição de despacho.
- Modo: incidente, contenção ativa.
- Métodos: FTA + o que mudou + é×não é + barreiras + linha do tempo + 5 Porquês até a camada organizacional [complementar — fora da base]; Cynefin [[Cynefin Framework]] (aceito, sem usuário humano).

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Perda de potência dos dois motores em cruzeiro | sintoma | briefing [fato] |
| Alarmes interpretados como falha de componente isolado | sintoma / possível falha de interpretação | briefing [fato]; adequação da interpretação desconhecida |
| Pouso em base desativada em uso | sintoma de consequência (não causa) | briefing |
| Mesmo modelo em operação | problema (exposição) | briefing |
| Causa comum aos dois motores | hipótese de causa | [hipótese] |

### Declaração de necessidade (Fase 2 retroativa, variante investigação)
Buscamos entender por que os dois motores perderam potência ao mesmo tempo e por que as barreiras (projeto, preparo, manutenção, alerta, procedimento) não impediram, para decidir se e como a frota do modelo pode operar com segurança, medido por: causa(s) com evidência, barreira independente definida e decisão de frota tomada dentro das poucas semanas disponíveis.

### Must-have / Nice-to-have
Must: nenhum outro voo exposto à mesma condição; preservar evidências; decisão de frota com base em evidência. Nice: explicar a camada organizacional.

### Métrica e baseline
Esperávamos operação normal em cruzeiro; aconteceu perda de potência dupla com pouso planado de ~17 min; lacuna: causa comum aos dois motores e falha das barreiras. Dados: registros, aeronave, tripulação (ainda não lidos). Baseline de frota: 0 eventos conhecidos além deste (a confirmar). Destinatário: diretoria + autoridade.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
Incidente/acidente: FTA (causa comum aos dois motores = porta E/OU), o que mudou na janela, é × não é, análise de barreiras (origem × detecção), 5 Porquês até a camada organizacional [complementar — fora da base]. Sem usuário humano para trocar.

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
| H1 Um insumo consumível comum aos dois motores estava em quantidade ou condição diferente da que o preparo do voo assumia (origem PRIOR, só vira causa com evidência) | Registro de preparo mostrando quantidade real ≠ assumida; indicações da aeronave ≠ medição independente | Quantidades conferidas por método independente = esperadas | Ler o registro de preparo e como as quantidades foram determinadas e conferidas | Despacho/equipe de preparo; documentos de preparo; tripulação | Interno, horas-dias | A | QUASE CONFIRMADA (R-01-3a,3b,4b; R-02-3a,4b: o manual calcula L × kg/L = kg, a tripulação pegou a densidade na ficha do abastecedor sem unidade impressa, o resultado igual ao exigido deu falsa confiança; falta ver o valor e a unidade impressos no manual vs ficha, e medir o combustível remanescente) |
| H2 Falha de sistema compartilhado (energia, controle ou software) que afeta ambos os motores e os instrumentos (INTUICAO: perda simultânea de motores + instrumentos sugere recurso comum) | Gravadores/dados de manutenção mostrando falha elétrica/lógica antes da perda | Dados mostram motores parando por causa de suprimento, sem falha de sistema prévia | Dados do gravador de dados de voo + mensagens de falha de bordo | Manutenção/autoridade de investigação; fabricante | Restrito, dias | B | rebaixada (R-01-4b: alarmes de pressão baixa de combustível antes da perda; telas apagam com a perda de geração; sem indício de falha comum prévia) |
| H3 Trabalho de manutenção ou configuração recente comum aos dois lados (INTUICAO: aeronave nova, histórico curto) | Item de manutenção/adiado ligado aos sistemas dos dois motores nos dias antes | Nenhum trabalho/adiamento relacionado | Ler registros de manutenção da entrega ao voo | Gerência de manutenção | Interno, horas | A | CONFIRMADA em parte [fato] (R-02-2a,b: indicadores em branco repetidamente, canal 2 desativado, despacho proibido pelo MEL mas liberado com restrição); falta saber quem decidiu liberar e se a tripulação foi informada |
| H4 Condição externa de voo (clima, atmosfera) afetou os dois motores (INTUICAO) | Registros meteorológicos/sinais na rota; outros voos afetados | Rota sem fenômeno; nenhum outro voo; sintomas inconsistentes | Perguntar à tripulação o que viram/ambiente e consultar meteorologia da rota | Tripulação; despacho | Interno, horas | B | rebaixada (dormente: sintomas coerentes com falta de combustível; sem relato de fenômeno externo) |
| H5 (nova, EVID R-01-3a,4b,4c) Barreiras organizacionais falharam: unidade/fator sem unidade impressa na ficha, ausência de conferência independente, procedimento e treinamento para perda dos dois motores inexistentes, indicação de bordo não confiável/ignorada | Documentos de procedimento/treinamento, estado dos instrumentos, itens adiados | Barreiras existiam e funcionaram sem falha de design | Ler procedimentos, treinamento, lista de equipamento mínimo/itens adiados | Gerência de manutenção, treinamento, operações, regulador | Interno, dias | A | FORTALECIDA [fato parcial]: R-02-2d sem formulário de passagem; R-02-3b/c companhia metrizou só o 767, resto em libras, treino sem exercício de vareta em kg; R-02-3d nenhum procedimento exige fonte independente em abastecimento manual; evento público: aviso parlamentar ignorado |

### Artefato discriminante e plano de coleta
- Artefato discriminante: registro de preparo do voo (o que foi carregado, como foi medido e conferido) + sequência cronológica da tripulação (alarmes, tempos); separam H1 de H2/H4. Registros de manutenção separam H3.
- Já existe e posso pedir de graça: registros de preparo e de manutenção; gravadores; relato da tripulação; relatos de outras tripulações/frota com alarmes semelhantes.
- Após 4 pedidos sem mudar o ranking: n/a (rodada 1).
- Plano de coleta (hipótese prioritária): destinatário = equipe de preparo/despacho e quem confere as quantidades; artefato = folha de preparo/cálculo de carga, registro de conferência; acesso interno.

### Pedidos e log de consultas
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 01 | P-01-1 [contenção] verificação independente na frota | controle de operações | frota/contenção (todas) | baixo, imediato | sim, informal | executada, sem efeito observável | não | genérica: sem alvo conhecido não há indicador |
| 01 | P-01-2 [contenção] preservar aeronave, gravadores e registros | gerência de manutenção | todas (preserva evidência) | baixo | sim | executada | não | - |
| 01 | P-01-3 registros de preparo do voo | despacho/preparo | H1 | baixo | sim | cálculos e medições (R-01-3a,b); conferência independente e quem/quando: sem dado | sim: H1 sobe, H2/H4 descem, H5 nasce | 3c,3d sem dado: documento inexistente ou outro destinatário |
| 01 | P-01-4 cronologia da tripulação | comandante | H1,H2,H4 | baixo | sim | cronologia completa (R-01-4a-d) | sim | - |
| 03 | P-03-1 contenção reforçada (retenção + 2ª assinatura + recálculo do voo) | operações/manutenção | todas | 1d | sim | cumprida; recálculo do voo repete resultado com a mesma densidade; lista por matrícula: sem dado | não (confirma o cálculo) | 1b sem dado |
| 03 | P-03-2 densidade no manual/ficha/manuscrito | manual, ficha, formulário | H1 | 1,5d | sim | manual em kg/L, sem valor numérico; ficha 1,77 sem unidade; manuscrito usa 1,77, unidade do alvo sem dado | parcial | valor do manual e unidade do alvo: sem dado; mudar para medição física |
| 03 | P-03-3 técnico de Edmonton | manutenção | H3,H5 | 2d | sim | disjuntor puxado, etiqueta "inoperante", anotou no diário, seguiu MEL, não estava em Montreal; quem autorizou: não sabe | sim (H3 camada humana) | liberar em Montreal: outro destinatário |
| 03 | P-03-4 comandante | tripulação | H3,H6 | 2d | sim | achou indicadores em branco, disjuntor com etiqueta, diário assinado; não sabe o que o MEL proibia; acreditou que vareta dupla bastava; conferência em 2 pontos = comparação com o plano | sim (H6 sustentada) | - |
| 02 | P-02-1 contenção refinada | controle de operações | todas | 5d | sim | ordem emitida, 80% de redução do risco, 85% de adesão em 5 dias | sim (residual a fechar) | custo do atraso: 5d |
| 02 | P-02-2 diário técnico/manutenção (4 componentes) | manutenção | H3,H5 | 2d | sim | indicadores em branco, MEL proibia despacho; passagem verbal; quem autorizou: sem dado | sim | 2c sem dado: trocar destinatário (técnico) |
| 02 | P-02-3 procedimentos/treinamento (4 componentes) | procedimentos/treino | H5,H1 | 2d | sim | 767 único em kg; sem exercício em kg; sem fonte independente | sim | 3b data/motivo sem dado |
| 02 | P-02-4 primeiro oficial | tripulação | H1 | 2d | sim | densidade da ficha, sem unidade; confiança falsa; conferência em 2 pontos não acusou | sim | 4a,4d: não sabe |

### Quem mais viu e quem decidiu (camada organizacional)
<!-- Em incidente/risco a terceiros, responda com evidência, não com suposição. -->
- Quem mais já viu isto: um parlamentar levantou a metrização inconsistente da companhia ~5 semanas antes, sem ação [fato, evento público R-02]; jornal noticia sem combustível por erro de conversão. Reguladores, fabricante, outros operadores, voos anteriores desta aeronave: ainda não consultados.
- Quem decidiu, e com que informação: quem adotou kg só no 767 (sem dado); quem assinou o diário liberando com restrição apesar do MEL (sem dado); decisão do comandante de abastecer só em Montreal (R-01-4a).

### Testes de sanidade
- Explica todos os sintomas?: sim para dois motores, bombas, tanques secos, computador "ampla" (entrada manual); não explica sozinha os três indicadores em branco em voo (processador intermitente, R-04-3b) nem a falta de procedimento de perda dos dois motores (sem dado).
- Remover a causa remove o problema?: contrafactual: com kg/L correto, ou com indicadores/segunda fonte independente, a carga seria 22.300 kg e não haveria esgotamento [hipótese contrafactual consistente com os números].
- É acionável ou influenciável via terceiros?: sim: companhia (unidade, MEL, despacho), fabricante (processador, procedimento), regulador (MEL, metrização); evidência que convence: medições R-04-1,2.
- Evita culpar pessoa em vez de processo?: sim: cada pessoa agiu com a informação que tinha (R-02-4b, R-03-4b, R-05-1a); falhas são de processo/informação.

### Itens não explicados
<!-- OBRIGATÓRIO -->
FINAL (T0+12,5d), itens abertos: (i) por que os 3 indicadores estavam em branco em voo se o canal 1 funcionava em Edmonton (provável falha intermitente do processador, R-04-3b; sem dado de gravador R-05-4a,b); (ii) por que o supervisor entendeu que os indicadores funcionavam (R-05-1d) e a anotação do diário não diz o contrário; (iii) sem dado: procedimento de perda dos dois motores (R-05-3), aprovação regulatória do MEL (R-05-2c), decisão de metrizar só o 767 (R-02-3b), eventos anteriores na gerência de segurança (R-04-4a,b), geração elétrica no gravador, escolha da pista de pouso. Histórico: Rodada 3: (a) quem autorizou despachar contra o MEL; (b) valor e unidade da densidade impressa no manual e na ficha; (c) combustível remanescente real; (d) dados de gravador; (e) por que a conferência em dois pontos do voo não acusou falta (circular com a entrada manual?); (f) por que não havia procedimento de perda dos dois motores; (g) por que a pista escolhida estava em uso. Antes: ainda não temos a unidade do alvo (22.300) nem a do fator (1,77/1,78) — base da hipótese de erro de conversão é inferência [hipótese forte]; falta saber por que a indicação de quantidade nos tanques não corrigiu a entrada manual (instrumento inoperante?) e se há condições análogas na frota. Fatos a explicar por qualquer causa: (1) por que os dois motores ao mesmo tempo; (2) por que perda de boa parte dos instrumentos; (3) por que alarmes foram lidos como falha isolada; (4) por que a aeronave nova com a barreira de projeto/preparo falhou; (5) por que a pista escolhida estava em uso.

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada:
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | Combustível esgotou em cruzeiro: o cálculo usou 1,77 (densidade em lb/L, pois 0,803 kg/L x 2,2046 = 1,770) onde o manual exige kg/L; a carga real em kg foi ~45% da exigida (Montreal: 6.169 + 3.948 = 10.117 kg contra 22.300; Ottawa: 11.430 L = 9.178 kg contra 20.400 digitados) e o computador de voo foi alimentado manualmente com o valor errado | [fato] (inferência numérica sobre dados do Mundo; 22.300 e 20.400 em kg: coerência 0,4537 = 1/2,2046) | R-04-1 (0,803 kg/L), R-04-2 (tanques secos), R-01-3a,b, R-03-2b,c, R-01-4b |
| Lógica/projeto/processo | Despacho com os três indicadores em branco, contra o MEL (que exige pelo menos 2 dos 3 funcionando e vareta antes de cada partida, R-05-2a); a vareta, único controle remanescente, usou o mesmo fator errado (modo comum, sem fonte independente exigida, R-02-3d); computador de voo reduz de uma entrada manual sem alarme de divergência; unidade da ficha do abastecedor não impressa | [fato] | R-02-2a,b; R-05-2a; R-02-3d; R-02-4c; R-03-2b; R-03-1c |
| Humana/informação | Densidade da ficha sem unidade aceita porque o resultado batia com o exigido; treino sem exercício em kg; passagem verbal, sem formulário; diário com anotação curta (a restrição do MEL não chegou ao supervisor nem ao comandante: R-05-1a,d; R-03-4a,b); alarmes de bomba lidos como falha de bomba; sem procedimento conhecido de perda dos dois motores | [fato] | R-02-4b,3c,2d; R-01-4b,4c; R-05-1; R-03-4 |
| Organizacional/regulatória | Metrização inconsistente (kg só no 767, lb no resto da frota) sem exigência de verificação independente; aviso público do parlamentar sem ação; falhas recorrentes dos indicadores (4 aeronaves, boletim do fabricante) tratadas caso a caso; gerência de segurança sem registro de eventos anteriores | [fato] parcial | R-02-3b; R-04-3b; R-04-4a-c. Falta: quem decidiu e a aprovação do regulador (sem dado) |

### Critério de encerramento da investigação
<!-- Para não parar por rito nem cedo demais. Tolerância a risco BAIXA (dano ativo/terceiros): agir com contenção + gatilho de reversão enquanto espera. Sem exposição: pode esperar evidência de prazo longo, com data-limite e decisão provisória registradas. -->
- O que mudaria minha conclusão?: combustível remanescente significativo, densidade medida = 1,77 kg/L, ou falha prévia de sistema no gravador.
- Já tenho essa evidência? (sim/não): sim, refutada a mudança: 0,803 kg/L e tanques secos (R-04-1,2).
- Se não, o que falta pedir: dados de gravador, aprovação regulatória, procedimento de perda dos dois motores e eventos anteriores: afetam camada organizacional e recomendações, não a causa física; ficam como pendências e perguntas ao regulador.
- Tolerância a risco / data-limite: baixa; contenção em vigor desde T0+7d com retirada condicionada.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz de priorização + barreiras independentes e mudança de modo comum [complementar — fora da base]; ERRC/eliminar conversão.

### Contradições (melhorar A piora B)
Retenção em solo aumenta a segurança mas reduz a disponibilidade da frota (1-2 de 7 aviões); verificação dupla aumenta tempo de solo mas reduz o risco; única unidade em toda a frota reduz a confusão mas exige migração (risco de confusão na transição).

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1. [contenção interina em vigor] retenção em solo com indicadores inoperantes + dupla assinatura no cálculo + unidade explícita (critério de retorno ao serviço: indicadores operantes e cálculo verificado por segunda fonte).
2. Eliminar a conversão manual: abastecer sempre em volume (litros) com a conta em volume/ou na unidade nativa da aeronave, sem fator, com tabela da própria companhia por tipo.
3. Padronizar uma só unidade de massa em toda a frota (migração com período de transição supervisionado).
4. Barreira independente do cálculo: segunda fonte obrigatória (outra pessoa com outro método, estimativa pelo consumo do voo anterior ou pesagem) e alarme de divergência entre o computador de voo e a leitura dos indicadores/consumo.
5. Tornar inoperância dos indicadores condição de não-despacho efetiva: etiqueta e diário com campos obrigatórios; formulário de passagem entre manutenção, controle e tripulação; assinatura do comandante sobre a restrição do MEL.
6. Corrigir a causa dos indicadores: substituir o processador, aplicar o boletim do fabricante, rever o MEL com o regulador e estocar sobressalentes.
7. Procedimento e treinamento para perda dos dois motores em cruzeiro, em simulador, e checklist rápido.
8. Não fazer nada (rejeitada: risco de recorrência já demonstrado em 4 aeronaves com indicadores em branco e 1 evento).
9. Fichas do abastecedor com unidade impressa e acordo com o fornecedor.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 1 interina | Alta (hoje) | Alta | Média | Médio | Disponibilidade | Alta (temporária) |
| 2 eliminar conversão | Alta | Média | Alta | Baixo | Nenhum conhecido | Alta |
| 3 unidade única | Alta | Baixa a média | Média | Médio | Confusão na transição | Média |
| 4 barreira independente | Alta | Alta | Alta | Baixo | Falsos alarmes | Alta |
| 5 passagem/MEL | Média | Alta | Alta | Baixo | Burocracia | Média |
| 6 processador/MEL | Média | Média | Alta | Médio | Espera de peças | Média |
| 7 perda dos dois motores | Média (mitiga consequência, não causa) | Média | Alta | Médio | Nenhum | Média |
| 8 nada | Nula | - | - | - | Reincidência | Rejeitada |
| 9 fichas | Média | Média | Alta | Baixo | - | Média (remendo) |

### Solução(ões) escolhida(s)
Escolho 4 + 2 (curto/médio prazo) com 5 e 6; 7 e 3 no longo prazo. Barreira independente do componente que falhou: segunda fonte e alarme de divergência, que não dependem do cálculo manual nem dos indicadores; revisão independente (regulador/fabricante) do projeto do sistema de indicação, do MEL e da metrização. Atenção: corrigir o gatilho achado não encerra o risco: existe defeito latente (indicadores intermitentes em 4 aeronaves; falta procedimento de perda dos dois motores).

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Piloto: um conjunto de aviões com a barreira 4 + 2 em despacho normal por 4 semanas, antes de generalizar.

### Experimentos
Hipótese: com segunda fonte independente e unidade explícita, um erro de fator de 2,2 é detectado antes da partida. Métrica: divergências detectadas por 100 despachos; baseline: 0 detectadas (hoje nenhuma exigência, R-02-3d). Critérios ANTES: sucesso = erro injetado em fichas de teste detectado em 100% de 30 tentativas (taxa de não detecção < ~10%); falha = qualquer não detecção; inconclusivo = N < 30. Simulação de mesa com tripulações e abastecedores reais usando fichas com densidade em unidade errada, sem saber quais. Coleta: segurança operacional; registro: folha de teste arquivada. Limite de dano: sem aeronave, só mesa/solo.

### Resultados
Não executados (investigação encerrada na rodada 5); testes propostos ao responsável.

### Decisão (perseverar / pivotar / parar)
Perseverar com a contenção; generalizar apenas após o teste de mesa e o piloto.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicadores: divergências de abastecimento detectadas por mês; aviões despachados com indicadores inoperantes (limiar: zero); falhas do processador por 1.000 horas; eventos de confusão de unidade reportados. Dono: gerência de segurança operacional; ação ao desvio: reter o avião e abrir investigação.

### Automação / padronização (opcional)
Só depois de simplificar: alarme automático de divergência entre computador de voo e indicadores.

### Resultado final
Causa física [fato]: o combustível acabou por erro de unidade da densidade (1,77 lb/L usado como kg/L; carga ~45% da exigida) com indicadores em branco e despacho contra o MEL; causas de processo e organizacionais documentadas.

### Lições
Um resultado que bate com o exigido não prova que a conta está certa; controle que usa o mesmo fator errado é modo comum; MEL violado por informação perdida na passagem; aviso externo sem ação. A análise não explica: por que os 3 indicadores estavam em branco em voo; escolha da pista; procedimento de perda dos dois motores; aprovação regulatória do MEL.

### Padrão novo para a wiki
- Título do conceito: Barreira independente contra erro de unidade
- Tipo (framework | tactic | technique | signal | model): tactic
- Resumo: exigir fonte independente e unidade explícita em qualquer conversão manual crítica.
- Quando usar: sistemas com unidades mistas e instrumento de bordo degradado.

### Métodos usados
- Cynefin — classificar domínio
- FTA/o que mudou/barreiras/5 Porquês — causa-raiz [complementar — fora da base]
- Matriz de priorização — escolha de opções

## Ciclos de reabertura
<!-- Volta de fase ou recorrência: registre o motivo. Não duplique a sessão. -->
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-04 · check de fechamento · 0 alerta(s) de portão (limpo)
- 2026-11-04 · check de fechamento · 1 alerta(s) de portão: Ordem das fases ×1
- 2026-11-04 · check · 0 alerta(s) de portão (limpo)
- T0+12d · Fase 3 (rodada 5) · H1 CONFIRMADA por evidência do Mundo (PRIOR cumprida): densidade medida 0,803 kg/L; 1,77 = 0,803 x 2,2046; tanques secos (R-04-1,2). Fatos novos: 3 outras aeronaves registraram indicadores em branco, processador substituído em 2, boletim do fabricante sobre falhas intermitentes (R-04-3b) = risco latente de frota; a gerência de segurança não tem registro de eventos anteriores (R-04-4a,b). Decisão: manter contenção até barreira independente permanente; rodada 5 para pessoa que liberou em Montreal, texto do MEL e aprovação, procedimento de perda dos dois motores, gravador de dados.
- 2026-11-04 · check · 0 alerta(s) de portão (limpo)
- T0+7d · Fase 3 (rodada 4) · aviso: unidade da densidade ainda não provada por documento (manual sem valor numérico, alvo sem unidade). Decisão: provar por medição física (densidade de amostra e combustível remanescente) em vez de insistir em documento. Contenção reforçada cumprida em T0+7d (R-03-1a); custo 1-2 de 7 aviões em solo. Fatos novos: técnico em Edmonton desativou o canal 2 sem peça (R-03-3a,b); comandante aceitou o avião por diário assinado (R-03-4b); intervalo inexplicado: por que os três indicadores estavam em branco em voo se o canal 1 funcionava em Edmonton (a investigar com histórico de falhas do processador).
- 2026-11-04 · check · 0 alerta(s) de portão (limpo)
- T0+6d · Fase 3 (rodada 3) · aviso do check: causa-raiz adotada vazia. Decisão: adoção provisória por camada na tabela; causa física ainda [hipótese forte] até confirmar unidade e combustível remanescente; contenção reforçada em vigor. Aceite de risco: investigador, até a confirmação, reversível por ordem de serviço.
- 2026-11-04 · check · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-04 · check · 2 alerta(s) de portão: Fase 3 ×2
- 2026-11-04 · check · 2 alerta(s) de portão: Fase 0 ×1, Ordem das fases ×1
- T0+0d · Fase 1 · incidente com frota exposta: decisão (minha, sem usuário humano): contenção interina antes de investigar a fundo (verificação independente na frota + preservação). Fase 2 retroativa na variante de investigação. Aceite de risco: investigador, até a causa ser identificada; a restrição reverte por ordem de serviço.
- T0+0d · Fase 3 · aviso: hipóteses ainda sem evidência do Mundo; decisão: pedir primeiro registros existentes (preparo, cronologia) antes de qualquer teste.
