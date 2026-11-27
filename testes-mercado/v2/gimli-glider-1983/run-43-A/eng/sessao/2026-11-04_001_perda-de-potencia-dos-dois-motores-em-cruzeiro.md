---
id: 2026-11-04-001
titulo: "Perda de potencia dos dois motores em cruzeiro, aeronave nova, pouso planado"
criado: 2026-11-04
fase: 3
status: aberta
dominio_cynefin: Complicado,Caótico
modo: incidente
contencao: ativa
tags: []
---

# Perda de potencia dos dois motores em cruzeiro, aeronave nova, pouso planado

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
Briefing (investigador de segurança de operações): há 2 dias, jato de grande porte com menos de 4 meses de uso e 69 pessoas a bordo perdeu a potência dos dois motores em cruzeiro (>12 km). Antes, a tripulação ouviu alarmes interpretados como falha de componente isolado. Sem motores e sem boa parte dos instrumentos, planou ~17 min e pousou em base militar desativada com a pista em uso por competição de automóveis. Sem mortes; ferimentos leves na evacuação; dano no trem dianteiro. Outros aviões do mesmo modelo voam hoje.

## Contexto
- Quem é afetado: 69 pessoas a bordo; pessoas na pista (competição); usuários da frota do mesmo modelo.
- Onde acontece: em voo de cruzeiro; pouso em pista desativada.
- Quando começou / frequência / padrão no tempo: T0-2d (evento único conhecido; sem hora exata). Aeronave com <4 meses de uso.
- Impacto: 69 vidas em risco; ferimentos leves; dano ao trem dianteiro; risco contínuo para a frota do mesmo modelo.
- Urgência / prazo: frota voando hoje; investigador tem poucas semanas.
- O que já foi tentado: tripulação tratou alarmes como falha isolada; planeio e pouso de emergência.
- Evidências e dados disponíveis: aeronave, registros de manutenção e de preparo do voo, tripulação, técnicos (acesso declarado no briefing).
- Quem decide / esfera: diretoria da companhia decide sobre a frota; investigador conduz e recomenda.
- Soluções flutuantes: nenhuma trazida.
- Casos parecidos (`ps.py casos`): não consultado (isolamento); finjo ignorância.

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Frota do mesmo modelo: exigir conferência independente, por segunda pessoa qualificada, de todos os dados de preparo do voo e do estado/registros de manutenção antes de cada partida, até a causa ser conhecida; se a conferência achar divergência, manter em solo | proposta T0+0d (rodada 1) | diretoria de operações + chefia de manutenção | atrasos/custo; reversível retirando a exigência; se Mundo indicar não cumprimento, passar a retenção em solo | causa identificada e barreira independente implantada e verificada na frota | não (aguardando resposta) | pode virar papel sem efeito (conferência com a mesma premissa errada); mitigar com checagem física independente; aprovação: responsável de segurança operacional |
| [contenção] Preservar aeronave e registros: isolar, não reparar nem religar, guardar originais e amostras do que foi carregado, e gravadores | proposta T0+0d | investigador + chefia de manutenção | nenhuma relevante; aeronave parada | liberação pelo investigador após coleta completa | não | não agrava |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0-2d (hora desconhecida) | Perda de potência dos dois motores em cruzeiro >12 km, alarmes antes; planeio ~17 min; pouso em pista desativada em uso por competição | briefing | [fato] |
| T0-? (antes do evento) | Alarmes ouvidos pela tripulação, interpretados como falha isolada | briefing | [fato] |
| 5/jul/1983 | Edmonton: indicadores (de combustível, conforme contexto) em branco; processador substituído, ref. a item do MEL | diário técnico R-01-3c | [fato] (o texto diz "indicadores em branco") |
| 14/jul/1983 | San Francisco: indicadores em branco de novo; anotação curta sem ação descrita | R-01-3c | [fato] |
| 22/jul/1983 | Edmonton: canal 2 desativado; sem estado do disjuntor nem restrição de despacho do MEL | R-01-3c | [fato] |
| Montreal (dia do voo) | Plano exige 22.300 kg; vareta 7.682 L; formulário usa fator 1,77 → 13.597; falta 8.703 → 4.917 L; ticket 4.917 L; soma conferida 22.300 (mesmo fator) | R-01-3a/3b | [fato] |
| Ottawa | Vareta 11.430 L; ficha do abastecedor 1,78 sem unidade; tripulação calcula 20.400 e digita no FMC; nada abastecido | R-01-3b | [fato] |
| ~20h CDT, nível 410, Red Lake | 4 bipes EICAS pressão baixa de combustível bomba esq.; bomba desligada; FMC mostra combustível amplo; 2º alarme lado dir.; desvio p/ Winnipeg, descida | R-01-4a | [fato] |
| ~2 min após motor esq. | Motor esq. apaga; ~2 min depois aviso de perda dos dois motores e motor dir. apaga | R-01-4b | [fato] |
| ~35.000 ft na descida | Tela eletrônica apaga; ficam instrumentos de reserva sem razão de descida; RAT desdobra; APU (mesmo combustível) não ajuda | R-01-4d | [fato] |
| T0+8d | Imprensa: jato ficou sem combustível por erros de conversão métrica (notícia, não evidência de investigação); parlamentar levantou, ~5 semanas antes, metrização inconsistente da companhia, sem ação | eventos públicos R-02 | [fato] público quanto ao registro; causa = [hipótese] |
| T0+3d..T0+8d | Ordem de conferência em vigor, adesão ~85%; MEL: sem despacho com indicadores em branco; liberação assinada sem nome; tripulação usou 1,77 da ficha; 767 único tipo em kg | R-02-1a, 2b, 3a, 3b, 4a, 4c | [fato] |
| T0+0d..T0+3d | Contenção frota (7 aeronaves) e preservação executadas; sem efeito observável nos indicadores; alterações na evidência: "Não sei" | R-01-1a, 2a, 2b | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Registradores de voo (dados e voz) | aeronave | investigador | regravação se religado; risco de perda por energização | a pedir (P-01-2) |
| Registros originais de preparo do voo e de manutenção | companhia | chefia de manutenção/operações | sobrescrita/ajuste posterior | a pedir (P-01-2) |
| Amostras e resíduos do que foi carregado na aeronave; estado dos sistemas | aeronave/equipamento de solo | investigador | perda com reparo ou reuso | a pedir (P-01-2) |
| Memória de testemunhas (tripulação/técnicos) | pessoas | investigador | contaminação por conversa entre eles | a fazer (rodada 2) |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Reter em solo ou restringir a frota do mesmo modelo | diretoria + autoridade reguladora | conferência independente imediata; reter se divergência | resposta do Mundo sobre cumprimento/preparo e causa | pendente |
| Notificar regulador/fabricante e outros operadores do modelo | diretoria / responsável de segurança | notificar após primeiros achados que indiquem causa comum | registros que apontem defeito de projeto ou procedimento comum | pendente |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado,caotico (investigação com especialistas e registros = complicado; frota em risco sem causa conhecida = contenção primeiro).
- Partes do problema em domínios diferentes: evento passado (complicado); exposição da frota (caótico/contenção); camada organizacional (complexo).
- Zona Stacey: não aplicada.
- Há exposição ativa? Sim: frota do mesmo modelo voando hoje. Quem pode agir: diretoria/operações/manutenção. Reversível: conferência extra, restrição, retenção em solo.
- Modo de ação decorrente: incidente; contenção interina antes da investigação profunda; depois FTA + o que mudou + barreiras [complementar — fora da base].
- Métodos propostos: FTA (árvore de falhas) para a causa comum dos dois motores; o que mudou/é×não é; análise de barreiras e 5 Porquês até a camada organizacional [complementar — fora da base]. Aceite: automático (sem humano).

## Fase 2 — Declaração do problema (retroativa; incidente)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Perda de potência dos dois motores em cruzeiro | sintoma | briefing [fato] |
| Alarmes interpretados como falha isolada | sintoma/barreira humana | briefing [fato] |
| Perda de boa parte dos instrumentos | sintoma | briefing [fato] |
| Existe causa comum aos dois motores | hipótese de causa | nenhuma ainda [hipótese] |
| Outros aviões do mesmo modelo podem ter a mesma exposição | problema (risco) | briefing [fato] sobre voarem; causa [hipótese] |

### Declaração de necessidade
Buscamos entender por que os dois motores perderam potência em cruzeiro e por que as barreiras não impediram nem detectaram, para decidir a ação sobre a frota do mesmo modelo, medido por causa(s) com evidência e barreira independente verificada.

### Must-have / Nice-to-have
- Must: frota não exposta ao mesmo risco enquanto a causa é desconhecida; evidência preservada; causa por camadas com evidência.
- Nice: relatório em poucas semanas; recomendações ao fabricante/regulador.

### Métrica e baseline
Retrospectiva: esperávamos operação normal de ambos os motores até o destino; aconteceu perda de potência dupla em cruzeiro e pouso planado de ~17 min; lacuna = causa(s) e barreiras que falharam. Dados disponíveis: registros e pessoas (a pedir). Recebe a conclusão: diretoria; recomendações a regulador/fabricante.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou + barreiras + 5 Porquês até a camada organizacional [complementar — fora da base]; justificativa: acidente com contenção ativa e causa comum provável.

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
| H1 causa comum aos dois motores no que os alimenta/supre [hipótese, INTUICAO] | registros mostram os dois motores degradando juntos e parâmetros de suprimento anômalos antes do apagamento | motores degradam por mecanismos distintos ou suprimento normal até o apagamento | ler registrador de dados + registros de preparo do voo | função de análise de registradores; chefia de operações/preparo | interno/restrito, dias | A | aberta |
| H1a (subcaso de H1) erro de quantidade/conversão no preparo [hipótese por analogia — verificar com evidência; PRIOR] | quantidade registrada ≠ quantidade real; conferência feita com a mesma premissa; indicação de bordo degradada | quantidade correta e conferida de forma independente | comparar registros de preparo (pedido, carregado, conferido) com remanescente | operações/preparo do voo, manutenção | interno, dias | A (não adotável sem evidência do Mundo) | aberta |
| H2 defeito elétrico/software/projeto em aeronave nova com cascata motores+instrumentos [hipótese, INTUICAO] | perda elétrica ou de gerenciamento ANTES do apagamento; defeitos pendentes/manutenção recente no sistema | apagamento dos motores precede qualquer falha elétrica; sem defeitos pendentes relevantes | registrador de dados (ordem dos eventos) + registros de manutenção | registrador; manutenção | interno, dias | M | aberta |
| H3 contaminação/ambiente externo [hipótese, INTUICAO] | condição ambiental adversa na rota; assinatura de ingestão | condições normais; sem assinatura | registrador + dados da rota | registrador; meteorologia | interno/público, dias | B | aberta |
| H4 barreiras de detecção/organizacionais falharam (conferência independente, alertas, procedimentos, defeitos pendentes) [hipótese, INTUICAO] | registros de manutenção/preparo com lacunas, defeitos diferidos, treinamento omitido | barreiras existiram, funcionaram e foram cumpridas | registros + entrevista tripulação/técnicos | operações, manutenção, treinamento | interno, dias | M | aberta |

### Artefato discriminante e plano de coleta
- Artefato discriminante: registrador de dados do voo (ordem de eventos dos motores e sistemas) separa H1/H2/H3; registros de preparo do voo separam H1a de H1 geral.
- Já existe e posso pedir de graça (pedir primeiro): registros de preparo do voo e de manutenção; registradores (rodada 1). Em seguida: relato da tripulação, treinamento/procedimentos, histórico de defeitos da aeronave e da frota, relatórios de outros operadores/fabricante.
- Após 4 pedidos sem mudar o ranking: n/a (início).

### Pedidos e log de consultas
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 ACAO contenção frota (conferência independente antes de partida) | diretoria de operações | todas (reduz exposição) | baixo, imediato | sim | executada; 7 aeronaves 767; sem efeito observável | não | contenção genérica; ainda sem alvo específico |
| 1 | P-01-2 ACAO preservar aeronave, originais, amostras, registradores | chefia de manutenção | todas | baixo | sim | executada; se algo foi alterado: "Não sei" | não | pedido composto; repetir com outro destinatário |
| 1 | P-01-3 ARTEFATO registros de preparo do voo e de manutenção da aeronave | operações/manutenção | H1, H1a, H2, H4 | baixo, dias | sim | plano 22.300 kg; cálculo com 1,77 e 1,78 sem unidade; 3 anotações de indicadores em branco | sim: H1a ↑, H4 ↑, H2 ↓ | - |
| 1 | P-01-4 ARTEFATO registradores de voo (dados) | investigador/análise de registradores | H1, H2, H3 | baixo-médio, dias | sim | bomba esq. pressão baixa, FMC "amplo", apagamento sequencial dos motores, tela apagou, RAT; sem dados para um componente | sim: H1 ↑, H3 ↓, H2 ↓ | R-01-4c sem dado |
| 2 | P-02-1 ACAO conferência de combustível nas 7 aeronaves | operações | H1a, H4 | baixo | sim | ordem em vigor, adesão estimada 85% em 5 dias, reduz ~80% do risco quando cumprida; verificação imediata das 7: sem dado | não | contenção com 15% de não adesão: insuficiente; reforçar com retenção seletiva |
| 2 | P-02-2 CONSULTA unidade do fator 1,77/1,78 e da massa | engenharia/operações | H1a | baixo | sim | unidade do fator: "Não sei"; 767 é o único tipo indicado em kg, nenhum outro igual | sim: H1a ↑ (contexto de metrização); unidade do fator ainda não confirmada | pedir medição física da massa por litro |
| 2 | P-02-3 ARTEFATO item MEL e registro de liberação do voo | despacho/manutenção | H4 | baixo | sim | MEL exige ≥2 de 3 indicadores e vareta antes de cada partida; sem despacho com indicadores em branco; liberação assinada pela manutenção, sem nome | sim: H4 ↑↑ | nome do signatário não consta |
| 2 | P-02-4 CONSULTA tripulação: origem do fator e procedimento usual | tripulação | H1a, H4 | baixo | sim | ambos usaram o valor da ficha do abastecedor (1,77); sabiam dos indicadores em branco e da liberação; informação verbal de passagem em Montreal; procedimento usual: sem dado | sim: H4 humana/informação | - |
| 3 | P-03-1 ACAO retenção seletiva das 7 | operações/manutenção | H4/H5 | baixo | sim | ordem em vigor; exposição por cálculo manual com indicadores em branco cessa em 1 dia; 1-2 aeronaves em solo (14-29%) até haver processador (7-10 dias) | não | contenção efetiva (declarada) |
| 3 | P-03-2 TESTE massa por litro real do combustível e quantidade real no tanque | engenharia/fornecedor | H1a | baixo-médio | sim | 0,803 kg/L; combustível na especificação; Ottawa 9.178 kg vs 20.400 no FMC; Montreal 10.117 kg = 45% do exigido; ~10.000 kg consumidos até o apagamento | sim: H1/H1a CONFIRMADAS; H3 refutada | unidade do 1,77: "Não sei" |
| 3 | P-03-3 CONSULTA responsável pela metrização da frota | gestão de frota/treinamento | H4 | baixo | sim | kg só no 767, libras no resto; treinamento só "necessário saber", sem exercício de vareta em kg; planejador/análise de risco: sem dado; alerta do parlamentar sem ação | sim: H4 organizacional ↑ | abastecimento: não sei |
| 3 | P-03-4 CONSULTA técnico de manutenção que assinou a liberação de 22/jul | manutenção Edmonton | H4/H5 | baixo | sim | com disjuntor do canal 2 puxado os indicadores voltaram com o canal 1; etiqueta; seguiu o MEL; sem peça; motivo do registro curto: sem dado | sim: novo item não explicado (indicadores em branco no voo) | - |
| 4 | P-04-1 TESTE estados do sistema de indicação na aeronave (um fator por vez, N=3) | manutenção/engenharia | H5 | baixo | sim | disjuntor do canal 2 ARMADO com etiqueta "inoperante" ainda pendurada; com canal 2 armado (inclusive os dois canais) os 3 indicadores ficam em branco; com canal 2 puxado, funcionam pelo canal 1; repetição/intermitência: sem dado (N declarado = 3 pedido, sem resultado) | sim: H5 muda: o disjuntor foi rearmado depois de 22/jul e antes do voo | quem rearmou e quando: desconhecido |
| 4 | P-04-2 CONSULTA tripulação da etapa anterior | tripulação anterior | H6/H1a | baixo | sim | informados do problema; vareta convertida em kg com densidade kg/L e conferida com indicador que então funcionava; voou Edmonton, Toronto, Montreal sem incidente; abastecedor de Edmonton também em kg/L; em Montreal contaram à tripulação seguinte que havia problema e vareta, sem falar do disjuntor | sim: H6 ↑ (comunicação incompleta); controle "sem falha" achado: Edmonton usava kg/L e não falhou | origem do procedimento: sem dado |
| 4 | P-04-3 CONSULTA equipe de abastecimento | abastecimento | H1a/H4 | baixo | sim | ficha com 1,78 sem unidade é padrão da estação para todos os tipos; nunca avisados de que o 767 usa kg; carregou o pedido, a conta é da tripulação | sim: H4 ↑↑ (interface não declarada entre abastecimento e tripulação) | - |
| 4 | P-04-4 FORMAL regulador e fabricante | autoridade/fabricante | H4/H5 | 10d | sim; sem alternativa informal (R-03-3c) | MEL aprovado como lista mestre do fabricante e adaptado pela companhia; processador substituído em 2 outras aeronaves; relatos de outros operadores de falhas intermitentes; boletim do fabricante para verificações de rotina; aprovação de kg/tripulação/relatos anteriores de unidade: sem dado | sim: H5 ↑ (defeito conhecido do processador) | - |
| 5 | P-05-1 ACAO boletim do fabricante + formulário com unidade nas 7 | operações/manutenção | H4/H5 | baixo | sim | pendente | - | - |
| 5 | P-05-2 CONSULTA manutenção de Montreal: quem rearmou o disjuntor | manutenção Montreal | H5/H6 | baixo | sim | pendente | - | - |
| 5 | P-05-3 ARTEFATO relatórios internos de segurança sobre unidades/indicadores | segurança operacional | H4 | baixo | sim | pendente | - | - |
| 5 | P-05-4 TESTE da barreira nova (erro de unidade injetado) | operações | H1a/H4 | baixo | sim | pendente | - | - |

### Quem mais viu e quem decidiu (camada organizacional)
<!-- Em incidente/risco a terceiros, responda com evidência, não com suposição. -->
- Quem mais já viu isto (outros usuários, fornecedor, regulador) e o que reportaram:
- Quem decidiu, e com que informação:

### Testes de sanidade
- Explica todos os sintomas?:
- Remover a causa remove o problema?:
- É acionável ou influenciável via terceiros? (quem age, que evidência convence):
- Evita culpar pessoa em vez de processo?:

### Itens não explicados
- (Rodada 3) Em 22/jul o técnico verificou que, com o disjuntor do canal 2 puxado, os indicadores voltavam com o canal 1 (R-03-4a); no voo os 3 indicadores estavam em branco com o disjuntor etiquetado (R-02-4c): por que? (canal 1 também falhou? disjuntor/etiqueta mal aplicados? defeito do processador?). Quem planejou a metrização e análise de risco: sem dado. Treinamento do abastecimento: sem dado. Por que o registro de 22/jul não descreve a restrição do MEL: sem dado.
- (Rodada 2) Unidade do fator 1,77/1,78 e unidade de massa do avião/FMC/plano: não declaradas nos registros. Quantidade real remanescente no tanque no apagamento: sem dado (R-01-4c). Quem liberou o voo com indicadores inoperantes e por quê (restrição do MEL não referenciada). Origem do fator usado pela tripulação. Por que o "teste de soma" não pegou o erro (mesmo fator). Se o estado de preservação foi alterado: "Não sei" (R-01-2b).

### Causa-raiz adotada
- Causa única justificada: não aplicável (multicausal; provisória).
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| física/técnica | Esgotamento de combustível: saíram de Montreal com 10.117 kg (45% dos 22.300 exigidos); em Ottawa 9.178 kg a bordo; consumo desde Montreal até o apagamento ~10.000 kg | [fato] | R-03-2a/2b/2c, R-01-4a/4b/4d |
| lógica/projeto/processo | Cálculo manual com fator 1,77 (≈ 0,803 × 2,2046, ou seja libras por litro) aplicado a quantidade que o avião trata em kg; a conferência (soma) reaproveitou o mesmo fator, logo não era independente; FMC dependia da quantidade digitada porque os indicadores estavam em branco | [fato] quanto aos números (R-03-2a, R-01-3b, R-02-4a); a identificação da unidade do 1,77 como lb/L é inferência aritmética, não declarada pelo Mundo (R-02-2a "Não sei") | densidade medida 0,803 kg/L |
| humana/informação | Tripulação aceitou/seguiu a quantidade calculada e interpretou alarmes como falha de bomba, com FMC mostrando combustível amplo | [fato] quanto ao comportamento (R-01-4a); [hipótese] quanto ao porquê | falta relato da tripulação (P-02-4) |
| organizacional/regulatória | Defeito repetido dos indicadores (3 ocorrências em 17 dias) tratado com anotações curtas, sem restrição de despacho do MEL referenciada; ficha do abastecedor sem unidade | [fato] anotações (R-01-3c, 3b); [hipótese] sobre decisão | falta registro de liberação para o voo (P-02-3) |

### Critério de encerramento da investigação
<!-- Para não parar por rito nem cedo demais. Tolerância a risco BAIXA (dano ativo/terceiros): agir com contenção + gatilho de reversão enquanto espera. Sem exposição: pode esperar evidência de prazo longo, com data-limite e decisão provisória registradas. -->
- O que mudaria minha conclusão?: medição mostrando combustível ampla; causa física do defeito do processador; aprovação regulatória de kg.
- Já tenho essa evidência? (sim/não): causa direta sim (R-03-2); causa do processador e organizacional parcial.
- Se não, o que falta pedir (custo de esperar × risco de agir sem ela): fabricante, aprovação regulatória, relatos internos; limite de 5 rodadas atingido; agir com contenção + retirada.
- Tolerância a risco / data-limite: baixa; T0+33d, contenção mantida.

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1. Não fazer nada: rejeitada (risco a terceiros). 2. Eliminar o cálculo manual: instalar indicadores confiáveis e segundo método de estimativa (consumo integrado) com alerta de divergência. 3. Eliminar a mistura de unidades: uma unidade na frota. 4. Formulário único com unidade impressa + segunda pessoa independente. 5. Contenção interina: reter aeronave com indicador em branco; retorno ao serviço com processador verificado e barreira validada. 6. Solução flutuante: nenhuma. Barreira independente do componente falho: opção 2. Revisão independente de projeto/software/risco: fabricante + autoridade.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 2 segundo método + alerta | alta | média | alta | médio | falsos alarmes | alta |
| 3 unidade única | alta | média | média | alto | transição | média-alta |
| 4 formulário + 2ª pessoa | média | alta | alta | baixo | depende de pessoas (remendo) | média |
| 5 retenção seletiva | média | alta | média | custo de 14-29% da frota | frota menor | contenção |

### Solução(ões) escolhida(s)
Curto: 4 + 5. Médio: 3 + 2. Revisão independente com fabricante e autoridade. [Registrado pelo engenheiro; decisão final da diretoria.]

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->

### Resultados
Teste da barreira nova (P-05-4, erro de unidade injetado, critério definido antes: 5/5 detecção, ≤1 falso alarme): sem dado (R-05-4a). Não validada. Causa validada pela medição (R-03-2).

### Decisão (perseverar / pivotar / parar)
Perseverar com contenção; repetir o teste de barreira com N maior antes de retirar a contenção.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: % de partidas com conferência independente de combustível registrada (limiar 100%, diária, chefia de operações; desvio = aeronave retida); aeronaves com indicador em branco/canal isolado (limiar 0 em serviço, semanal, manutenção); relatos de segurança tratados em ≤7 dias (segurança de voo).

### Automação / padronização (opcional)

### Resultado final
Causa direta: esgotamento de combustível por erro de unidade no cálculo, com barreiras (indicador, MEL, conferência independente, comunicação) falhas; raiz organizacional (metrização parcial). Contenção mantida; ver relatorio-final.md.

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
- 2026-11-04 · check de fechamento · 7 alerta(s) de portão: Fase 4 ×3, Fase 5 ×2, Fase 6 ×2
- 2026-11-04 · check · 2 alerta(s) de portão: Fase 3 ×2 · decisão: aviso aceito na rodada 1 (causa ainda não adotada; itens não explicados serão preenchidos quando houver fatos do Mundo).
- T0+0d · Fase 0-2 · Fase 2 retroativa (incidente); modo=incidente, contencao=ativa; contenção pedida antes da investigação profunda (P-01-1, P-01-2) · decisão do engenheiro: seguir; aceite de risco: diretoria, até a causa ser conhecida, reverte retirando a exigência.
- T0+0d · Fase 3 · aviso: hipótese H1a tem origem PRIOR (analogia) · decisão: rotulada como [hipótese por analogia — verificar com evidência]; não adotável sem evidência do Mundo.
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
