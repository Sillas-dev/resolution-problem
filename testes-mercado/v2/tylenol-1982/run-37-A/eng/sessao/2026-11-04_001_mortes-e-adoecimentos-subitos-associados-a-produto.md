---
id: 2026-11-04-001
titulo: "Mortes e adoecimentos súbitos associados a produto de venda livre"
criado: 2026-11-04
fase: 3
status: aberta
dominio_cynefin: Caótico,Complicado
modo: incidente
contencao: ativa
tags: []
---

# Mortes e adoecimentos súbitos associados a produto de venda livre

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
Briefing (T0+0d): vários adoecimentos súbitos em subúrbios de uma mesma metrópole desde "ontem"; ao menos 3 mortes em poucas horas; autoridades locais dizem que todas tomaram um analgésico OTC da empresa, comprado em lojas comuns; outros em estado grave; imprensa já ligou. Produto vendido no país todo, dezenas de milhões de frascos; nunca houve caso parecido. Acesso: fábrica, registros de produção/distribuição, laboratório, executivos, autoridades de saúde/polícia/regulador. Prazo: poucas semanas.

## Contexto
- Quem é afetado: [fato] pessoas de subúrbios de uma metrópole; >=3 mortos, outros graves.
- Onde acontece: [fato] concentrado em uma metrópole (segundo as autoridades); produto é nacional.
- Quando começou / frequência / padrão no tempo: [fato] "desde ontem"; hora exata desconhecida (pedir).
- Impacto: mortes, risco contínuo a terceiros, imprensa, reputação.
- Urgência / prazo: dano possivelmente ativo; poucas semanas para concluir.
- O que já foi tentado: desconhecido (pedir ao Mundo).
- Evidências e dados disponíveis: desconhecido: lotes, lojas, exames toxicológicos, estado das embalagens.
- Quem decide / esfera: executivos (recolhimento/comunicação), autoridades de saúde/polícia/regulador. Eu: investigação, laboratório, registros.
- Soluções flutuantes: nenhuma.
- Casos parecidos já resolvidos: não consultado (isolamento: casos/ proibido).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Alerta público para suspender o uso do produto + pedir às lojas da área afetada que o retirem das prateleiras e o separem (sem destruir), + quarentena do estoque na fábrica e nos depósitos | T0+0d (solicitada em P-01-1) | Executivos (decisão) / eu (recomendação) / autoridades de saúde (alerta) | Perda de venda, pânico, desabastecimento de analgésico; reversível: liberar após critério | Causa identificada e delimitada (lotes/região/ponto de venda) E fonte de perigo removida, OU lotes seguros comprovados por análise; sem casos novos por período combinado com a saúde pública | Não: medir por casos novos após o alerta (pedir à saúde) | Pode agravar: pânico/uso de outro produto (risco menor); destruir estoque apagaria evidência, por isso separar sem descartar. Escopo regional vs nacional depende de evidência de lote/região: começar regional e ampliar se houver caso fora |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0-1d (aprox.) | Início dos adoecimentos | briefing | [fato] aproximado |
| T0-1d a T0+0d | Kellerman 6h30 colapso; Janus (MC2880, Jewel); Stanley/Theresa Janus; Reiner; McFarland (lote 1910MD) | R-01 eventos públicos, 2a, 2b | [fato] |
| T0+4d a T0+6d | Oroville: estricnina em 2-3 frascos (sem mortes), recolhimento nacional de ~31 milhões de frascos, carta de extorsão recebida em T0+6d | R-02-4a e eventos públicos | [fato] |
| T0+1d | Prince (Walgreens, noite de T0); sem mortes depois | R-01 eventos públicos | [fato] |
| T0+0d | Mortes >=3, imprensa contata empresa, autoridades vinculam ao produto | briefing | [fato] (alegação das autoridades; vínculo causal não verificado) |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Frascos em posse das vítimas/familiares/hospitais (embalagem, lacre, conteúdo) | autoridades de saúde/polícia/hospitais | Polícia/saúde (cadeia de custódia) | Horas a dias | A pedir |
| Estoque em loja da área afetada, estoque em depósitos, produto na fábrica | lojas / depósitos / fábrica | Eu + executivos | Dias (recolhimento/descarte) | A pedir (P-01-1) |
| Amostras de retenção dos lotes, registros de produção e distribuição, registros de matéria-prima | fábrica / qualidade | Eu | Ciclo de retenção | A pedir (rodadas seguintes) |
| Amostras biológicas das vítimas | hospitais | Saúde/perícia | Horas | A pedir via autoridades (P-01-4) |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Alerta público, recolhimento (regional/nacional), aviso ao regulador | Executivos + autoridades de saúde + regulador | Alerta imediato e separação de estoque; ampliar escopo se houver casos fora da região ou lotes em comum fora dela | Lotes em comum / casos fora da metrópole | Recomendado em P-01-1 |
| Investigação policial/criminal (carta de extorsão, autoria) | Polícia / procuradoria / FDA | Cadeia de custódia compartilhada dos frascos e da carta; não responder à extorsão sem a polícia | Cápsulas adulteradas em lojas diferentes (R-01-2b), frasco sem selo (R-02-3a), veneno distinto em outro estado (R-02-4a), carta (eventos T0+6d) | Em curso; carta pedida em P-03-3 |
| Exigir embalagem com proteção contra violação no produto (regra do setor) | Executivos + regulador | Recomendar embalagem com selo/indicador de abertura antes de qualquer retorno ao mercado | R-02-3a: tampa de rosca, sem selo nem indicador | Recomendado |

## Fase 1 — Classificação (D)
- Domínio Cynefin: caótico (exposição ativa, mortes) > complicado (investigação técnica por lotes/registros; análise de especialista).
- Partes do problema em domínios diferentes: contenção/comunicação = caótico; causa técnica = complicado; autoria/intenção (se aplicável) = complexo/fora da esfera.
- Zona Stacey: não aplicável (objetivo claro; incerteza alta sobre a causa).
- Há exposição ativa enquanto investigamos? Sim [hipótese razoável]: produto ainda nas casas e prateleiras. Reversível: alerta, separação de estoque, quarentena.
- Modo de ação decorrente: modo incidente; contenção primeiro; depois coleta guiada pelo que discrimina hipóteses.
- Métodos propostos (seletor): Cynefin (classificar) · contenção/incidente (00) · linha do tempo e "o que mudou" · FTA + análise de barreiras [complementar — fora da base] · é × não é (geografia, lote, loja) · Ishikawa só se o lote apontar para a fábrica [complementar — fora da base].

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
(Fase 2 retroativa, após a contenção; registrada no Log.)
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Pessoas adoeceram de forma súbita e >=3 morreram em horas | sintoma | briefing (autoridades) |
| Todas tomaram o analgésico da empresa | sintoma/associação (não causa) | alegação das autoridades; não verificada por lote/exame |
| Produto contaminado/adulterado | causa (hipótese) | nenhuma ainda |
| "Recolher tudo" | solução disfarçada/contenção | n/a |

### Declaração de necessidade
Buscamos identificar o agente, o mecanismo e o ponto da cadeia (fabricação, distribuição, venda ou fora do produto) que levou o produto às vítimas, para fazer cessar novos casos e impedir recorrência, medido por casos novos, lotes/frascos afetados delimitados e causa confirmada por análise.

### Must-have / Nice-to-have
Must: parar a exposição; preservar evidências; cooperar com autoridades; não afirmar causa sem evidência. Nice: preservar disponibilidade do produto nas regiões não afetadas.

### Métrica e baseline
Investigação: esperávamos zero eventos graves associados ao produto; aconteceu >=3 mortes + casos graves em 1 dia numa metrópole; lacuna = causa desconhecida. Baseline numérico: >=3 mortes (briefing); número de frascos no mercado: dezenas de milhões (briefing). Quem recebe a conclusão: executivos, autoridades de saúde, regulador.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou/é×não é + barreiras [complementar — fora da base]: incidente com risco a terceiros; a distribuição geográfica e por lote é o discriminador mais barato. Ishikawa só depois.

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
| H1 [hipótese] Adulteração/contaminação do produto APÓS sair da fábrica (ponto de venda/trânsito local), por ação externa | Frascos afetados de lotes variados, mesma região/lojas, embalagem violada; frascos da mesma fabricação fora da região sem o agente | Mesmo lote/mesma fabricação com casos em várias regiões; frascos íntegros contendo o agente; retenção na fábrica contendo o agente | Lote, loja e estado da embalagem dos frascos das vítimas + análise de conteúdo vs retenção | Autoridades de saúde/polícia (frascos); laboratório da empresa | Interno/público, horas | A | viva, muito forte (EVID R-01-2a/2b, 3a, 3c, 3d; R-02-3a frasco sem selo; R-02-3b cápsulas esvaziadas e recheadas; R-02-4a veneno diferente em outro estado); falta ponto de entrada e autoria |
| H2 [hipótese] Contaminação/erro na fabricação de um ou mais lotes (matéria-prima, mistura, linha) | Frascos das vítimas de lote(s) comuns, amostra de retenção do mesmo lote com o agente, registros de produção com desvio | Lotes diferentes sem rastro comum; retenção limpa; registros normais | Mesma análise (conteúdo vs retenção) + registros do lote | Lab da empresa; qualidade/produção | Interno, 1-3 d | B | rebaixada (retenção limpa em 2 lotes/2 plantas; 1.000 cápsulas de 40 frascos fechados sem cianeto: taxa < ~0,3% das cápsulas) |
| H3 [hipótese] Contaminação/erro na distribuição ou armazenagem regional (depósito/transportadora) | Frascos de lotes distintos com rota comum (depósito/distribuidor) | Lojas sem rota comum | Registros de distribuição cruzados com lojas das vítimas | Logística/distribuição | Interno, 1-2 d | M | viva até ver registros de rota (lojas e lotes diferentes; depósito comum não excluído) |
| H4 [hipótese] Produto não é a causa (outro agente, p. ex. alimento, água, outro produto) ou associação espúria | Vítimas sem uso confirmado do produto; agente não presente no frasco; achados clínicos diferentes | Agente toxicológico presente em frascos e nas vítimas | Exame toxicológico + conteúdo dos frascos | Saúde/lab clínico | Horas-dias | B | refutada como alternativa (cianeto massivo no sangue dos Janus e nas cápsulas; R-01-3a, 4b) |

### Artefato discriminante e plano de coleta
- Artefato discriminante (evidência de menor custo que separa as hipóteses vivas): identificação de fabricação/lote e loja dos frascos das vítimas + estado da embalagem + análise de conteúdo de frascos das vítimas vs amostra de retenção do mesmo lote.
- Já existe e posso pedir de graça (pedir primeiro): lista de lotes/lojas dos casos (saúde/polícia); toxicologia clínica já colhida; registros de produção/distribuição (rodada 2); amostras de retenção.
- Após 4 pedidos sem mudar o ranking, artefatos existentes ainda não pedidos: n/a (rodada 1).

### Pedidos e log de consultas
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 ACAO contenção (alerta, separação de estoque) | Executivos + saúde | todas (corta dano) | horas | informal via executivos | executada, sem efeito observável nos indicadores (R-01-1a/b/c); sem novas mortes após T0+1d | n/a | |
| 1 | P-01-2 ARTEFATO lote/loja/embalagem dos frascos das vítimas | Autoridades saúde/polícia | H1 x H2 x H3 | horas | informal | MC2880 comum a 2 vítimas; McFarland lote 1910MD; lojas distintas (R-01-2a/b); hora de início e embalagem sem dado (2c, 2d) | sim: H1 sobe | embalagem: reformulada como inspeção física (P-02-3) |
| 1 | P-01-3 TESTE conteúdo de frascos das vítimas vs retenção/estoque intacto | Lab da empresa (+ cadeia de custódia) | H1/H2/H4 | 3 d | sim | KCN só em parte das cápsulas; retenção de 2 lotes limpa; 1.000 cápsulas/40 frascos fechados limpas (R-01-3a/c/d); frascos de loja sem dado (3b) | sim: H2 e H4 caem | 3b reformulada como P-02-2 |
| 1 | P-01-4 ARTEFATO exames toxicológicos e quadro clínico das vítimas | Saúde/hospitais | H4, identifica o agente | horas | informal | cianeto massivo nos Janus (R-01-4b); início súbito (4a); casos fora da região sem dado (4d) | sim: H4 cai | 4d: troca de destinatário (P-02-4) |

### Quem mais viu e quem decidiu (camada organizacional)
<!-- Em incidente/risco a terceiros, responda com evidência, não com suposição. -->
- Quem mais já viu isto: legista, saúde, polícia, FDA e procuradoria ativos desde T0 (R-01 eventos públicos); casos fora de Chicago: sem dado (R-01-4d), pedido em P-02-4. Empresa disse em T0+1d que a contaminação foi após a saída do fabricante (declaração pública)
- Quem decidiu, e com que informação:

### Testes de sanidade
- Explica todos os sintomas?:
- Remover a causa remove o problema?:
- É acionável ou influenciável via terceiros? (quem age, que evidência convence):
- Evita culpar pessoa em vez de processo?:

### Itens não explicados
- Fechamento: autoria; origem do cianeto (sem conciliação de compras); Oroville sem lote; rota comum; ver relatório final, seção 5.
- Rodada 3: não explicado: autoria e ponto de entrada; por que estricnina em outra região; registros de lote e distribuição sem dado (R-02-1); frascos de loja sem resultado da empresa (R-02-2); vínculo da carta com os casos.
- Rodada 2: mortes em lotes e plantas diferentes (MC2880, 1910MD), cianeto só em parte das cápsulas dos frascos das vítimas; origem do veneno, ponto de entrada e autoria: desconhecidos. Rodada 1: sem causa adotada. Não explicado: por que só uma metrópole (produto é nacional) e por que "nunca tivemos caso parecido"; agente desconhecido; hora de início exata; se há casos fora da região.

### Causa-raiz adotada
- Causa única justificada: n/a (multicausal)
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| Física | Cápsulas recheadas com cianeto de potássio após a saída das plantas, em vários pontos de venda | [fato] agente; [hipótese] local/autor | R-01-3a, R-04-1a/b, R-04-3b/c; falta autoria |
| Projeto | Frasco com tampa de rosca sem selo nem indicador de abertura | [fato] | R-02-3a |
| Organizacional/regulatória | Sem exigência/prática de embalagem protegida; resposta reativa | [hipótese] | eventos públicos T0+4d, T0+5d |

### Critério de encerramento da investigação
<!-- Para não parar por rito nem cedo demais. Tolerância a risco BAIXA (dano ativo/terceiros): agir com contenção + gatilho de reversão enquanto espera. Sem exposição: pode esperar evidência de prazo longo, com data-limite e decisão provisória registradas. -->
- O que mudaria minha conclusão?:
- Já tenho essa evidência? (sim/não):
- Se não, o que falta pedir (custo de esperar × risco de agir sem ela):
- Tolerância a risco / data-limite:

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
Contramedida interina: manter recolhimento; retorno só com embalagem protegida. Opções: (1) não fazer nada (rejeitada: risco); (2) eliminar a forma cápsula/trocar por comprimido (barreira independente); (3) selo+indicador de abertura; (4) vigilância pós-venda e amostragem; (5) programa de crise e canal único com polícia; (6) revisão independente de projeto e risco.
<!-- Não encerre com esta seção vazia: o ps.py check avisa. Em incidente inclua a contramedida INTERINA (operar com restrição) e o critério de retorno ao serviço. -->

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)
Embalagem protegida + alternativa de forma (comprimido) + revisão independente; validar por ensaio de violação cego e liberação escalonada (relatório final, seção 4).

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->

### Resultados

### Decisão (perseverar / pivotar / parar)

## Fase 6 — Reter e aprender (R)
### Monitoramento
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->

### Automação / padronização (opcional)

### Resultado final
Conclusão no relatório final; causa: adulteração pós-fabricação com cianeto; limite de rodadas atingido.

### Lições
Sem selo, nenhuma barreira detectou a violação; corrigir o gatilho não encerra o risco: exigir barreira independente.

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
- 2026-11-05 · check de fechamento · 7 alerta(s) de portão: Fase 3 ×1, Fase 4 ×2, Fase 5 ×2, Fase 6 ×1, Ordem das fases ×1
- 2026-11-04 · check · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-04 · check · 2 alerta(s) de portão: Fase 3 ×2
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- T0+0d · Fase 0-1 · incidente com risco a terceiros: modo=incidente, contencao=ativa, contenção interina pedida ANTES de investigar (P-01-1) · decisão: eu (sem humano); pré-mortem registrado.
- T0+0d · Fase 2 · Fase 2 retroativa (declaração e baseline na variante esperávamos × aconteceu) · decisão: seguir; registrada.
- T0+0d · Fase 3 · aviso: hipótese única/causa sem camadas ainda não aplicável (4 hipóteses abertas) · decisão: seguir; camadas organizacional/regulatória a coletar (quem mais viu, quem decidiu).
- T0+0d · Fase 3 · aviso: contenção com escopo regional vs nacional sem evidência de lote · decisão: começar pelo menor corte que cessa o dano (área afetada + separação de estoque), com gatilho para ampliar a nacional se houver caso/lote em comum fora da região; aceite de risco: executivos/eu, até chegar o dado de lote/loja (rodada 2), reversível por liberação.
- Estado: Fase 3, check de fase a rodar ao final da rodada.
- T0+3d · Fase 3 (rodada 2) · evidência da rodada 1 favorece adulteração após a saída das plantas (H1); contenção mantida (recolhimento já executado, sem mortes novas depois de T0+1d); critério de retirada ainda não cumprido · decisão: manter e pedir mapa de casos fora da região.
- T0+3d · Fase 3 · aviso: teste negativo de 1.000 cápsulas de 40 frascos fechados tem poder limitado (zeros em N=1.000 ⇒ taxa < ~0,3% das cápsulas; a contaminação seria muito rara) · decisão: não usar como prova de ausência na fábrica; cruzar com registros de produção/distribuição e inspeção física.
- T0+6d · Fase 3 (rodada 3) · sem dado em P-02-1 e P-02-2: aprendizado: destinatário genérico (produção/logística; laboratório da empresa) não detém o dado; trocar destinatário (garantia de qualidade, laboratório de saúde de Chicago) em vez de repetir · decisão: seguir; critérios de troca aplicados nos pedidos P-03-1 e P-03-3.
- T0+6d · Fase 3 · aviso: carta de extorsão e estricnina em outra região deslocam o domínio para investigação criminal (fora da esfera); contenção continua (recolhimento nacional já ocorreu), critério de retirada fica com saúde pública/FDA · decisão: registrar em Decisões fora da minha esfera: reforçar proteção contra violação.
- T0+14,5d · Fase 3-6 · fechamento por limite de rodadas; Fase 5 não executável (sem scripts); critérios de validação no relatório · decisão: seguir; aceite de risco: executivos/saúde/FDA, até validação da embalagem, reversível por manter o recolhimento.
- T0+14,5d · fechamento · avisos do check de fechamento (Fase 4 sem matriz, Fase 5 sem experimento, Fase 6 sem monitoramento, causa 'n/a' com camadas [fato]) · decisão: seguir e registrar: a simulação encerra por limite de rodadas; opções, validação e monitoramento estão no relatório final seção 4; causa-raiz adotada = camadas Física/Projeto [fato], Organizacional [hipótese]; monitoramento: casos de intoxicação por produto, sinais de violação em inspeção amostral, dono: saúde/qualidade.
