---
id: 2026-11-04-001
titulo: "Perda de potencia em voo de aeronave de grande porte, pouso sem motores"
criado: 2026-11-04
fase: 6
status: aberta
dominio_cynefin: Complicado,Caótico
modo: incidente
contencao: ativa
tags: []
---

# Perda de potencia em voo de aeronave de grande porte, pouso sem motores

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` · `[complementar — fora da base]` método externo à wiki.
> Relógio do caso: T0+0d (abertura). Evento ocorreu em T0-2d.

## Resumo bruto do problema
Jato de grande porte, menos de 4 meses de uso, 69 pessoas a bordo, perdeu a potência dos dois motores em cruzeiro, >12 km. Antes, a tripulação ouviu alarmes que interpretou como falha de componente isolado. Sem motores e com boa parte dos instrumentos inoperante, planou ~17 min e pousou em antiga base militar desativada cuja pista estava em uso por competição de automóveis. Sem mortes; ferimentos leves na evacuação; danos no trem dianteiro. [fato — briefing]

## Contexto
- Quem é afetado: 69 pessoas a bordo; terceiros no solo (competição na pista); passageiros futuros da frota do mesmo modelo.
- Onde acontece: cruzeiro, >12 km; pouso em pista desativada.
- Quando começou / frequência: evento de T0-2d; evento único conhecido.
- Impacto: aeronave danificada; risco de repetição na frota do mesmo modelo (voando hoje).
- Urgência / prazo: frota do mesmo modelo em operação agora; "poucas semanas" para investigar.
- O que já foi tentado: tripulação tratou alarmes como falha isolada; planeio e pouso de emergência.
- Evidências e dados disponíveis: acesso à aeronave, registros de manutenção e de preparo do voo, tripulação e técnicos. Demais (gravadores, logs): desconhecido, pedir.
- Quem decide / esfera: diretoria quer saber o que aconteceu e o que fazer com a frota; eu sou o investigador de segurança de operações (investigo e recomendo; decisão de operar/parar frota é da diretoria / autoridade).
- Soluções flutuantes: nenhuma.
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (isolamento: proibido usar casos anteriores).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Suspender despacho das demais aeronaves do mesmo modelo até haver evidência que identifique a categoria de causa e uma verificação independente de pré-voo (R01 pedida em P-01-1) | pedido em T0+0d | Diretoria / controle operacional da companhia | Cancelamentos e custo; reversível por liberação de despacho. Aeronaves já em voo concluem o voo e ficam retidas no destino | Identificada a categoria de causa com evidência e barreira independente verificada na frota (ou inspeção sem achado equivalente ao da aeronave acidentada) | A verificar (resposta do Mundo) | Pode agravar? Improvável: ficar em solo não cria exposição; o risco é deslocar passageiros para outro meio. Sem teste em equipamento de risco. |
| [contenção] Isolar e preservar aeronave, gravadores, registros e amostras de fluidos de bordo | pedido em T0+0d | Equipe de investigação / manutenção | Nenhum; impede manutenção na aeronave | Conclusão da investigação e liberação pela autoridade | A verificar | Não agrava; evita perda de evidência |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0-4 meses (aprox.) | Aeronave entra em uso | briefing | [fato] |
| T0-2d | Alarmes -> perda de potência dos dois motores em cruzeiro -> planeio ~17 min -> pouso | briefing | [fato] |
| T0+0d | Início da investigação (relógio do Mundo) | abertura | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Gravadores de dados e de voz da aeronave | aeronave | investigação | Sobrescrita/ transferência | pedido P-01-2 |
| Amostras de fluidos de bordo e das fontes de abastecimento | aeronave / fornecimento | manutenção / investigação | Alto (descartes rotineiros) | pedido P-01-2 |
| Registros de manutenção e de preparo do voo (cópias fiéis) | companhia | manutenção / operações | Médio | pedido P-01-2 |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Suspender / manter operação da frota do mesmo modelo | Diretoria; autoridade de aviação | Reter a frota até categoria de causa identificada e barreira independente | Qualquer evidência de causa comum a aeronaves da frota; ou ausência dela após verificação | Suspensão em vigor desde T0+1d (R-01-1a); manter por R-03-4a |
| Adotar comparação independente de combustível a bordo, unidades impressas, e nova regra de despacho com indicadores em branco | Diretoria; autoridade de aviação; fabricante | Antes de retomar: barreira independente (segunda fonte da quantidade a bordo) e proibição de despacho com indicadores em branco, com auditoria da lista de equipamento mínimo | R-02-3c, R-03-2c, R-03-4a | A propor no relatório |
| Avisar fabricante, autoridade e outros operadores do modelo | Diretoria / autoridade | Notificar já, sem esperar a causa | Outros operadores com o mesmo modelo expostos | A pedir na próxima rodada |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado,caotico (acidente passado = complicado para investigação; exposição ativa da frota = tratar com contenção).
- Partes: (a) evento ocorrido: Complicado (investigação por especialistas/dados); (b) frota em operação com causa desconhecida: Caótico leve -> contenção primeiro; (c) camada organizacional/projeto: a determinar.
- Zona Stacey: não usada.
- Exposição ativa? SIM: outras aeronaves do modelo voam hoje. Quem age: diretoria/controle operacional. Reversível: reter despacho; preservar evidência.
- Modo de ação: incidente; contenção interina antes de aprofundar; Fase 2 retroativa.
- Métodos propostos: linha do tempo + o que mudou + é × não é + FTA + análise de barreiras + 5 Porquês até a camada organizacional [complementar — fora da base]; Cynefin [[Cynefin Framework]] para classificação.

## Fase 2 — Declaração do problema (retroativa)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Os dois motores perderam potência em cruzeiro | sintoma | briefing |
| Alarmes foram interpretados como falha isolada de componente | sintoma / possível barreira falha (humana-informação) | briefing |
| Perda de boa parte dos instrumentos | sintoma | briefing |
| Pouso em pista ocupada por competição | consequência / risco a terceiros | briefing |
| Causa (qualquer) | desconhecida | — |

### Declaração de necessidade (variante de investigação)
Esperávamos operação normal de cruzeiro com dois motores e sistemas íntegros; aconteceu perda simultânea de potência dos dois motores e de boa parte dos instrumentos, com 17 min de planeio e pouso em local não preparado; a lacuna é a causa (ou causas) comum capaz de derrubar dois motores ao mesmo tempo e de se repetir em outras aeronaves do mesmo modelo. Buscamos identificar as causas por camada e a barreira que impeça a repetição, medido por: hipóteses fechadas com evidência / total, confiança por camada, antes de a frota voltar ao despacho normal.

### Must-have / Nice-to-have
- Must: nenhuma aeronave do modelo opera com a causa-gatilho ainda ativa; preservar evidências; entender por que a tripulação viu "falha isolada" (detecção).
- Nice: identificar fatores organizacionais e de certificação.

### Métrica e baseline
Variante de investigação: baseline indicativo; evento raro: proxy de exposição = voos/ciclos da frota do modelo (a pedir). Quem recebe a conclusão: diretoria (decide frota); autoridade/fabricante (fora da esfera). Dados disponíveis: registros de manutenção e preparo, aeronave, tripulação, técnicos. Lacunas: tudo o mais.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou + é × não é + barreiras + linha do tempo + 5 Porquês até a camada organizacional [complementar — fora da base]. Motivo: acidente com risco a terceiros e múltiplas causas prováveis.

### Iceberg (eventos → padrões → estrutura)
A preencher.

### Cadeia de porquês / árvore
- Por que o pouso ocorreu sem motores? Perda de potência dos dois motores [fato]. Por que dois motores ao mesmo tempo? [hipótese] causa comum (suprimento do motor, controle/software, elétrica, ambiente).

### O que mudou · é × não é · variáveis confundidas
Aeronave com menos de 4 meses: mudanças recentes? Preparo do voo? Manutenção recente? Voo específico: o que foi diferente dos voos anteriores da mesma aeronave e da frota? Variáveis confundidas: aeronave nova × operação específica × rota × lote de insumos × versão de software.

### Barreiras (queijo suíço) e "por que escapou?"
Barreiras prováveis: preparo/verificação do voo, alarmes/alertas, procedimento da tripulação, manutenção, projeto/certificação. A levantar.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 [hipótese] Suprimento insuficiente aos motores (falta de algo que os alimenta: quantidade a bordo menor que a necessária, cálculo/carga errados) — origem INTUICAO | Registros do voo mostram quantidade a bordo/consumo incompatível com a rota; motores param por esgotamento | Quantidade abundante e consistente em todas as fontes | Registro de preparo do voo + dados do gravador (P-01-3, P-01-4) | Operações/preparo do voo; gravador | interno, dias | A | aberta |
| H2 [hipótese] Insumo contaminado ou fora de especificação (comum a ambos motores) — origem INTUICAO | Análise de amostras do insumo a bordo/na fonte; outros voos da mesma fonte com problema | Amostras conformes; outras aeronaves abastecidas na mesma fonte sem problema | Amostras (P-01-2) e registros da fonte | Manutenção / fornecimento | interno, dias | M | aberta |
| H3 [hipótese] Falha de causa comum de sistema (eletricidade/controle/software) que derrubou motores e instrumentos e gerou alarmes enganosos — origem INTUICAO (alarmes parecendo de componente isolado + perda de instrumentos sugerem barramento comum) | Gravador mostra queda de barramentos/alimentações antes ou junto com a perda de potência | Instrumentos e sistemas íntegros até a perda dos motores | Gravador de dados (P-01-3) | Investigação; fabricante | interno/formal | M | aberta |
| H4 [hipótese] Ação de manutenção ou preparo recente (aeronave nova) que deixou componente/configuração incorreta | Registros mostram intervenção recente relacionada | Nenhuma intervenção relevante nos últimos voos | Registros de manutenção (próximas rodadas) | Manutenção | interno | M | aberta |
| H5 [hipótese] Ambiente em cruzeiro (gelo, partículas, meteorologia) | Dados meteorológicos/ambientais do trecho | Tempo bom, sem formações | Dados meteorológicos (próximas rodadas) | Meteorologia/operações | público/interno | B | baixa (R-01-3a/3c: sequência de pressão baixa de combustível nas bombas, motor esquerdo e depois direito, ~2 min; sem sinal ambiental) |
| **Atualização rodada 02:** H1 sobe a principal [hipótese forte, ainda sem registro de quantidade]: alarmes de pressão baixa de combustível por bomba (esq., depois dir.) antes das paradas (R-01-3c); motor esq. apaga e o dir. ~2 min depois (R-01-3a); APU alimentado pelo mesmo combustível não ajudou (R-01-3b); indicadores em branco e cálculo manual de combustível (R-01-1a). H3 rebaixada: a tela eletrônica apagou na descida, depois da perda dos motores (R-01-3b), compatível com consequência e não causa. H2 rebaixada (paradas escalonadas com alarmes por bomba, mais compatível com esgotamento por lado; amostras ainda sem resultado: R-01-2c "não sei"). H4/H6 novas: H4 (manutenção: indicadores de quantidade em branco na aeronave; despacho com item inoperante) origem EVID(R-01-1a); H6 [hipótese] organizacional: despacho com indicadores inoperantes, cálculo manual sem verificação independente, e alarmes treinados como falha isolada — origem EVID(R-01-1a) + INTUICAO | | | | | | | |

### Artefato discriminante e plano de coleta
- Artefato discriminante: dados do gravador (sequência temporal motores, sistemas, alarmes, quantidades) + registro de preparo do voo.
- Já existe e posso pedir de graça: registros de preparo do voo, gravadores (acesso concedido), manutenção, tripulação.
- Após 4 pedidos sem mudar o ranking: —

### Pedidos e log de consultas
| Rodada | Pedido | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alt. informal? | Resultado | Mudou o ranking? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| 01 | P-01-1 ACAO reter despacho da frota do modelo | diretoria/controle operacional | contenção | imediato | sim | — | — | — |
| 01 | P-01-2 ACAO preservar evidências | investigação/manutenção | todas | imediato | sim | — | — | — |
| 01 | P-01-3 ARTEFATO dados do gravador | investigação | H1,H3 | dias | existe | — | — | — |
| 01 | P-01-4 ARTEFATO registro de preparo do voo | operações | H1,H2,H4 | imediato | existe | NÃO ATENDIDO (excedente: os pedidos 1 a 3 foram decompostos em até 4 componentes cada e consumiram o limite) | não | aprendizado: 1 pedido = 1 alvo estrito; o mais importante vai primeiro |
| 01 | R-01-1a/b: suspensão do despacho dos 767 vale desde T0+1d; 7 aeronaves, ~35 etapas/dia; R-01-3a/b/c: sequência dos gravadores | — | H1 forte, H3/H2 rebaixadas | — | — | alarmes de pressão baixa de combustível por bomba, esq. depois dir.; motor esq. apaga, dir. ~2 min depois; ~17 min até a parada; tela eletrônica apaga na descida por ~35.000 pés; turbina de ar de impacto desdobra; APU não ajuda | SIM | — |
| 02 | P-02-1 ARTEFATO registro de preparo do voo (comparar necessário × a bordo, unidades) | operações | H1, H6 | 2d | existe | exige 22.300 kg; 13.597 + 8.703 = 22.300 = (7.682 + 4.917 L) × 1,77; fator 1,77 sem unidade no formulário e na ficha do abastecedor | SIM: H1 confirmada | — |
| 02 | P-02-2 CONSULTA tripulação: indicações e decisões | tripulação | H1, H6, humana | 0,5d | existe | 3 indicadores em branco, disjuntor etiquetado, diário assinado; computador de voo mostrava combustível ampla; conta à mão com régua de cálculo; alarmes: bomba esquerda desligada; desvio ao segundo alarme | SIM | — |
| 02 | P-02-3 ARTEFATO registro de itens inoperantes aceitos para o despacho | manutenção/despacho | H4, H6 | 3d | existe | 5/jul, 14/jul, 22/jul indicadores em branco; liberação com restrição; lista de equipamento mínimo não prevê despacho com indicadores em branco | SIM: H4/H6 | — |
| 02 | P-02-4 ARTEFATO registro do abastecimento (quantidade lançada) | abastecimento | H1 | 2d | existe | 4.917 L fornecidos; 7.682 L já nos tanques (3.758 + 3.924 L), vareta 62 e 64 cm convertida por tabela | SIM | — |
| 03 | P-03-1 ARTEFATO formulário de cálculo do trecho anterior (com × sem) | despacho/operações | H1, H6 | 2d | existe | sem dado (R-03-1a..d): a ficha e o formulário do trecho anterior não foram obtidos | NÃO | aprendizado: com × sem falha não disponível; registro do trecho anterior não existe ou não foi guardado |
| 03 | P-03-2 ARTEFATO registro da adoção de unidades da frota | gestão de frota/procedimentos | H6 | 4d | existe | companhia adotou kg no 767 por programa nacional de metrização; sem dado de quando/quem decidiu; 767 é o único tipo em kg, resto da frota em libras; manual do 767 descreve cálculo por vareta e densidade típica em kg/L, mas a ficha do abastecedor não vem do manual do 767; nenhum procedimento exige comparação independente com abastecimento manual | SIM: H6 [fato] | — |
| 03 | P-03-3 CONSULTA técnico que assinou a liberação de 22/jul | manutenção | H4, H6 | 2d | existe | puxou o disjuntor do canal 2 e pendurou etiqueta; indicadores voltavam com canal 1; seguiu a lista de equipamento mínimo sem detalhar o item; anotou no diário | SIM (parcial): H4 | aprendizado: o técnico não identificou a restrição do despacho; quem despachou? |
| 03 | P-03-4 ARTEFATO diários técnicos das outras aeronaves da frota | manutenção | contenção / H4 | 8d | existe | três outras aeronaves com indicadores em branco ao menos uma vez desde a entrega; sem dado por aeronave nem data | SIM: H8 | aprendizado: o problema é da frota, não só da aeronave do evento |
| 04 | P-04-1 CONSULTA engenharia/fabricante: origem do valor ampla no computador de voo | engenharia/fabricante | itens não explicados | 5d | existe | o total exibido era calculado pelo computador de voo a partir da entrada manual, não medido pelas sondas (R-04-1a); atualização com consumo: não sei (R-04-1b) | SIM: explica "ampla" [fato]; o computador repetiu o erro de entrada | — |
| 04 | P-04-2 ARTEFATO relatos e alertas anteriores sobre unidades | segurança operacional | H6 | 1,5d | existe | só o alerta do parlamentar ~5 semanas antes, sem ação (R-04-2a); sem dado de outros relatos nem de decisões | SIM: H6 sinal fraco ignorado [fato] | formal ao regulador não atendido |
| 04 | P-04-3 CONSULTA treinamento de tripulações | treinamento | H7 | 1,5d | existe | treinamento cobre o "necessário saber" de unidades métricas; sem exercício de cálculo por vareta em kg (R-04-3a); sem dado de despachantes nem do alarme de bomba única | SIM: H7/H6 [fato] | — |
| 04 | P-04-4 FORMAL ocorrências semelhantes com o modelo | autoridade e fabricante | H6, contenção | — | formal: ver se existe | NÃO ATENDIDO (excedente: pedidos anteriores decompostos) | não | reenviar só à autoridade na rodada 05 |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais já viu isto: 3 outras aeronaves da frota com indicadores em branco (R-03-4a); parlamentar levantou a metrização inconsistente cerca de 5 semanas antes (evento público do intervalo, sem ação). Outros operadores/fabricante/autoridade: pedido formal P-04-4.
- Quem decidiu, e com que informação: adoção de kg no 767: sem dado de quem/quando (R-03-2a); despacho com indicadores em branco: o técnico declara ter seguido a lista de equipamento mínimo (R-03-3b); quem despachou e com que informação: a perguntar.

### Testes de sanidade
(a fazer)

### Itens não explicados
- Atualizado em T0+5d: (1) por que o computador de voo mostrava combustível ampla (valor e origem desconhecidos); (2) por que a conferência com régua de cálculo não pegou o erro (mesmo fator, sem unidade: hipótese) e o que os voos anteriores da mesma aeronave usaram; (3) por que o diário foi assinado como liberação com restrição se a lista de equipamento mínimo não permite indicadores em branco; (4) quem definiu o fator 1,77 e se a mudança de unidades foi treinada; (5) o que a tripulação sabia da lista de equipamento mínimo; (6) por que a tripulação desligou a bomba esquerda; (7) se a pista ocupada era sabida do controle (fora da causa técnica); (8) o resto da frota: mesmo problema de indicadores/fator? Resolvido: dois motores e instrumentos (esgotamento e consequência elétrica).

### Causa-raiz adotada
- Causa única justificada: —
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| física/técnica | Esgotamento de combustível: a aeronave partiu com ~12.599 L (7.682 + 4.917) = ~10,1 t a 0,8 kg/L (densidade típica de querosene de aviação, conhecimento geral), contra 22.300 kg exigidos pelo plano; o fator 1,77 (que bate com lb/L) foi tratado como kg/L, e 12.599 × 1,77 = 22.300 | [fato] para os volumes e o fator 1,77 sem unidade (R-02-1b/1c, R-02-4a/4b); [hipótese] para o valor exato de kg/L real (conhecimento geral, confirmar com especificação do combustível) | Falta confirmar a unidade do fator 1,77 e a densidade real |
| lógica/projeto/processo | Procedimento de cálculo manual sem unidade impressa no formulário e na ficha do abastecedor (campo do fator sem unidade), sem verificação independente em massa; despacho com os 3 indicadores em branco apesar de a lista de equipamento mínimo exigir ao menos 2 de 3 funcionando e vareta antes de cada partida | [fato] formulário/ficha sem unidade (R-02-1c); [fato] lista de equipamento mínimo (R-02-3c) | Falta: quem definiu o fator/formulário e por quê |
| humana/informação | Tripulação fez a conta à mão, conferida com régua de cálculo (mesmo fator, mesmo erro: conferência não independente); interpretou alarmes de bomba esquerda como falha de bomba/computador e desligou a bomba; computador de voo mostrava combustível "ampla" | [fato] R-02-2b/2c/2d; "por que o computador mostrava ampla" [hipótese] | Falta: treinamento, valor mostrado e origem |
| organizacional/regulatória | Liberação de manutenção assinada com restrição indevida (22/jul: canal desativado, disjuntor com etiqueta, indicadores em branco, sem remissão à restrição); problema de indicadores recorrente (5/jul, 14/jul, 22/jul) sem correção definitiva; possível transição métrica sem preparo | [fato] R-02-3a/3b/3c; transição métrica [hipótese] (R-02-1 evento público do jornal, não evidência) | Falta: decisão de adoção, treinamento, quem assinou e por quê, autoridade/fabricante |

### Critério de encerramento da investigação
- O que mudaria minha conclusão?: dados do gravador, registros de preparo/manutenção, análise de amostras, relato da tripulação.
- Já tenho essa evidência? não.
- Tolerância a risco: baixa (frota voando); contenção ativa.

## Fase 4 — Soluções (S)
### Opções (≥ 5)
1. Contramedida interina: manter suspensão e liberar por aeronave com indicadores funcionando, unidade impressa, segunda conferência em kg por outra pessoa/outro método, sem despacho com indicadores em branco.
2. Barreira independente automática: comparar o combustível medido pelas sondas com o plano antes da partida.
3. Unificar unidades da frota (tudo em kg ou tudo em libras) ou isolar cada tipo.
4. Treinamento com exercício de vareta em kg e de alarme de bomba única.
5. Revisar a adaptação da lista de equipamento minimo e a verificação no despacho.
6. Eliminar o cálculo manual (abastecimento com leitura em massa pelo caminhão/aeronave).
7. Não fazer nada: rejeitada (risco de repetição; frota com o mesmo defeito).
8. Revisão independente de projeto/processo e do sistema de relatos.
Retorno ao serviço: por aeronave, com condições auditadas.
### Solução(ões) escolhida(s)
Recomendação à diretoria: 1 (já), 4, 5, 2 e 3 (médio/longo). Barreira independente do componente falho: opção 2; revisão independente: opção 8.

## Fase 5 — Protótipo e teste (A + T)
Validação da causa: feita por registros (R-02-1b/1c, R-02-4a/4b). Sem teste novo (sem script). Teste recomendado à terceira parte: simulação de fator trocado para ver se a segunda conferência detecta.

## Fase 6 — Reter e aprender (R)
Monitoramento: aeronaves despachadas com indicadores em branco (limiar 0), aderência à segunda conferência (>=95%), relatos de seguranca de unidades (dono e prazo). Lição: conferência no mesmo método e no mesmo fator não é independente; o computador repetiu a entrada manual (R-04-1a).

## Ciclos de reabertura
| Data | De fase → para fase | Motivo | O que muda |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-04 · check de fechamento · 5 alerta(s) de portão: Fase 3 ×1, Fase 5 ×2, Fase 6 ×2
- 2026-11-04 · check · 1 alerta(s) de portão: Fase 3 ×1
- T0+0d · Fase 0/1 · modo incidente: exposição ativa (frota voando). Decisão do engenheiro: contenção interina primeiro (P-01-1, P-01-2), investigação em paralelo.
- T0+0d · Fase 2 · Fase 2 retroativa (variante de investigação). Decisão: seguir; baseline numérico não aplicável (evento raro, proxy a pedir).
- T0+0d · Fase 1 · aviso: domínio composto, risco de método errado aceito. Decisão: seguir com complicado,caotico.
- T0+2d · Fase 3 · rodada 02: contenção P-01-1 efetiva desde T0+1d (R-01-1a); frota de 7 aeronaves retida. Decisão: manter; critério de retirada inalterado. Preservação P-01-2: executada (R-01-2a/b); amostras sem resultado (R-01-2c). Decisão: pedir de novo só se H2 voltar.
- T0+2d · Fase 3 · aviso: pedido P-01-4 não atendido por excedente (decomposição). Decisão: reenviar como P-02-1, sem pedidos compostos.
- T0+28d · Fechamento · avisos do check (hipótese sem refutação formal na tabela; Fases 5-6 sem experimento, decisão e monitoramento no formato do modelo). Decisão: seguir e fechar; a validação da causa foi por registros (sem teste novo); monitoramento e resultado final estão no relatório-final.md (seções 3 e 4). Resultado final: causa física confirmada, camadas de processo e organização com lacunas listadas; contenção segue ativa (frota suspensa) até as condições por aeronave. Aceite de risco: diretoria, até a auditoria por aeronave, reverte-se religando o despacho.
- T0+18d · Fase 3→4 · rodada 05 (última): H1 [fato físico] + barreiras falhas por camada. Novo [fato]: o computador de voo exibia o total calculado a partir da entrada manual (R-04-1a), não o medido: a conferência do computador não era independente. Treinamento sem exercício de vareta em kg (R-04-3a). Aviso: causa organizacional (quem decidiu a metrização e despacho) segue sem decisor identificado. Decisão: usar a rodada 05 para: ACAO de retomada com salvaguardas, FORMAL só à autoridade, CONSULTA ao abastecimento (origem da ficha/fator) e ao controle operacional (quem verifica condições da lista de equipamento mínimo no despacho). Depois fechar com Fases 4-6 mínimas.
- T0+13d · Fase 3 · rodada 04: R-03-2c/2d e R-03-4a: 767 é o único tipo em kg (resto em libras); nenhum procedimento exige comparação independente com abastecimento manual; ficha do abastecedor fora do manual; 3 outras aeronaves com indicadores em branco ao menos uma vez. Evento público (parlamentar levantou metrização inconsistente ~5 semanas antes, sem ação) não é evidência minha, mas indica sinal fraco ignorado: hipótese de camada organizacional. Contenção mantida (13 dias de suspensão); critério de retirada: indicadores de cada aeronave verificados + procedimento com comparação independente + unidades impressas. Decisão: R-03-4a mostra que o risco é da frota, então não liberar aeronaves.
- T0+5d · Fase 3 · rodada 03: H1 confirmada com [fato] (R-02-1b/1c, R-02-4a/4b: ~12.599 L a bordo; plano 22.300 kg; fator 1,77 sem unidade; cálculo ≈ 22.300 só com 1,77). Evento público (jornal) não conta como evidência. Contenção mantida; critério de retirada refinado: indicadores funcionando em cada aeronave, procedimento de cálculo com unidade impressa e conferência independente em massa, e checagem do diário/lista de equipamento mínimo de cada aeronave. Decisão: seguir para camadas (processo, treinamento, manutenção, organização) com 4 pedidos únicos.
- T0+2d · Fase 3 · aviso: causa-raiz ainda sem elo [fato] sobre a quantidade a bordo. Decisão: seguir; H1 é hipótese forte, depende de P-02-1/P-02-4.
