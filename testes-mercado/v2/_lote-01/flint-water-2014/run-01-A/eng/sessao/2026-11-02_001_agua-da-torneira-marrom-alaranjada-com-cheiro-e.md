---
id: 2026-11-02-001
titulo: "Agua da torneira marrom-alaranjada com cheiro e sintomas na familia"
criado: 2026-11-02
fase: 3
status: aberta
dominio_cynefin: Complicado,Caótico
modo: incidente
contencao: ativa
tags: [agua, saude, incidente]
---

# Agua da torneira marrom-alaranjada com cheiro e sintomas na familia

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
Há cerca de 11 meses, após mudança administrativa no sistema público de abastecimento, a água da torneira de uma moradora ficou marrom-alaranjada com cheiro forte. Filtro doméstico entope em poucos dias; filhos com erupções na pele; queda de cabelo na família; exame de sangue de um filho "acima do esperado". Prefeitura e órgão estadual dizem que atende aos padrões e que o problema é o encanamento da casa. [fato: relato, briefing]

## Contexto
- Quem é afetado: família da moradora (filhos, adultos); extensão a outras casas desconhecida (pedir ao Mundo).
- Onde acontece: cidade industrial de porte médio; bairro/rede desconhecidos.
- Quando começou / frequência / padrão no tempo: ~11 meses (T0 = 28 mar, M+11); data exata e padrão desconhecidos.
- Impacto (tempo, dinheiro, saúde, relação, risco...): saúde de crianças (pele, cabelo, exame alterado); desconfiança nas autoridades.
- Urgência / prazo: exposição ativa em curso; sem prazo externo declarado.
- O que já foi tentado (e o que aconteceu): filtro doméstico (entope em dias). Autoridades responderam que o problema é interno.
- Evidências e dados disponíveis: nenhum dado analítico ainda; exame de sangue sem substância/valor.
- Quem decide / esfera de influência do usuário: moradora decide sobre o uso da água em casa; eu tenho laboratório; sem poder regulatório. Rede, tratamento e comunicação pública são do operador/prefeitura/órgão estadual.
- Soluções flutuantes (ideias que já chegaram prontas): "o problema é o encanamento da casa" (versão oficial) — tratada como H2.
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (pasta isolada; vedado).

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? |
|---|---|---|---|---|---|
| [contenção] Água lacrada de fonte alternativa para beber/cozinhar/preparar alimentos/escovar dentes; não ferver como solução; banho segue com enxágue e hidratação, suspende se pele piorar (pedido P-01-6) | 28 mar (M+11), rodada 01 | Moradora (executa); eu (oriento) | Custo da água comprada; banho ainda expõe a pele. Reverte voltando a usar a torneira. | Laboratório demonstrar água segura para o uso E rede corrigida | Não; verificar por repetição do exame do filho após semanas sem ingestão |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| ~M+0 (há ~11 meses) | Mudança administrativa no sistema público de abastecimento | briefing | [fato] (natureza desconhecida) |
| ~M+0 em diante | Água marrom-alaranjada, cheiro forte, filtro entopem | moradora (briefing) | [fato] relato; início exato desconhecido |
| desconhecida | Erupções, queda de cabelo, exame do filho "acima do esperado" | moradora (briefing) | [fato] relato |
| M+11 / 28 mar | Início da investigação independente | abertura | [fato] |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Filtro entupido e material retido | Casa da moradora | Moradora | Perde-se se lavado/descartado | Pedido P-01-6 |
| Água da torneira em frascos de reserva | Casa da moradora | Moradora | Degrada em dias | Pedido P-01-6 |
| Laudo do exame de sangue | Médico/laboratório clínico | Médico | Longo | A pedir (P-01-2) |
| Registros operacionais e de monitoramento do sistema público | Operador/órgão estadual | Operador | Retenção desconhecida: risco de perda | A pedir (P-01-3, P-01-4) |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Aviso à população / medida na rede | Operador, prefeitura, órgão estadual de saúde/ambiente | Aguardar dados; se água na entrada do imóvel e rede for anormal, recomendar aviso e fonte alternativa | Laudos pareados entrada × torneira × rede e dados de monitoramento | Pendente de evidência |

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral; composto aceito: complicado,caotico ou complexo>complicado): complicado,caotico
- Partes do problema em domínios diferentes: causa técnica da água = complicado (análise química/especialista); exposição ativa de crianças = caótico (agir/estabilizar); resposta institucional = complexo.
- Zona Stacey (clareza do que se quer × certeza de como fazer): querer claro (água segura), como fazer incerto.
- Há exposição ativa enquanto investigamos? Quem pode agir / o que é reversível?: Sim. Moradora pode trocar fonte de beber/cozinhar (reversível). Rede é do operador.
- Modo de ação decorrente: incidente; contenção primeiro, investigação em paralelo com amostras pareadas.
- Métodos propostos para o percurso (e o que o usuário aceitou/trocou): "o que mudou" + é × não é (rodada 1), hipóteses concorrentes com teste barato e análise de barreiras (Fase 3); [complementar — fora da base] FTA/barreiras para incidente. Sem usuário humano: aceito como proposto.

## Fase 2 — Declaração do problema (retroativa; modo incidente)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Água marrom-alaranjada, cheiro forte | sintoma | relato |
| Filtro entope em poucos dias | sintoma (indica particulado) | relato |
| Erupções, queda de cabelo, exame alterado | sintoma de saúde (nexo com a água não demonstrado) | relato |
| A água não é segura / está contaminada | problema [hipótese] | falta análise |
| Mudança administrativa alterou a água | causa [hipótese] | falta dados |
| "É o encanamento da casa" | causa proposta pelas autoridades [hipótese] (H2) | sem dados |

### Declaração de necessidade
Buscamos entender se a água da torneira é segura e qual a origem da alteração de cor, cheiro e das queixas de saúde, para decidir contenção e correção, medido por laudos pareados e pela normalização da água e do marcador de saúde.

### Must-have / Nice-to-have
Must: proteger crianças já; evidência rastreável (cadeia de custódia); separar rede × encanamento interno. Nice: confirmar nexo com exame; envolver autoridades de saúde.

### Métrica e baseline
Esperávamos água dentro do padrão e sem queixas; aconteceu água marrom-alaranjada, filtro entupido e sintomas; lacuna: sem dados analíticos nem identificação do exame. Baseline numérico: pendente (laudos e exame). Conclusão vai à moradora e, se houver evidência, às autoridades de saúde.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
"O que mudou" + é × não é (cronologia e distribuição espacial); hipóteses concorrentes com amostragem pareada entrada × torneira × rede (separa casa × rede); análise de barreiras (por que escapou). [[Árvore de Problemas]] e FTA [complementar — fora da base] se as camadas se confirmarem.

### Iceberg (eventos → padrões → estrutura)

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)

### O que mudou · é × não é · variáveis confundidas
<!-- Mudanças de QUALQUER tipo na janela anterior ao início (data/hora exata). É × não é (onde/quando/quem-qual/quanto). Com × sem falha. Variáveis coladas (fornecedor × mercado × volume...) e o teste que as separa. -->

### Barreiras (queijo suíço) e "por que escapou?"
<!-- Barreiras existentes: funcionou? por que falhou (não existia · furada · desligada/contornada · dependia de ação humana · premissa não revalidada)? Origem × detecção. -->

### Hipóteses de causa
<!-- Mantenha ≥ 2 hipóteses vivas. "Quem/artefato" = função e documento formal; "Acesso/prazo" = público/interno/restrito/formal + quanto tempo. Prior. = A/M/B (probabilidade ÷ custo do teste). -->
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 [hipótese]: mudança de origem/tratamento tornou a água agressiva às tubulações; produtos de corrosão dão cor/entupem filtro e podem carregar constituintes tóxicos | Água anormal já no ponto de entrada e na rede; início ligado à mudança; vizinhos afetados | Entrada limpa, só torneira suja; início sem relação com a mudança | Amostras pareadas entrada × torneira (parada/escoada) + filtro | Operador, órgão estadual (relatórios), laboratório próprio | Lab: dias; formal: semanas | A | aberta |
| H2 [hipótese]: encanamento interno da casa (versão oficial) | Entrada limpa e torneira suja; vizinhos sem problema | Outras casas afetadas; entrada já alterada | Idem + consulta a vizinhos | Moradora, laboratório | Dias | A | aberta |
| H3 [hipótese]: tratamento/desinfecção alterado causa cheiro e irritação de pele | Residual de desinfetante fora do esperado; cheiro some sem ele | Residual normal e cheiro persiste | Medir residual e comparar com relatórios | Lab; relatórios do operador | Dias | M | aberta |
| H4 [hipótese]: nova origem traz contaminação própria (cidade industrial) | Água tratada na saída já alterada; dados da origem alterados | Saída da estação limpa, piora ao longo da rede | Relatórios da saída do tratamento | Operador, órgão estadual | Formal: semanas | M | aberta |
| H5 [hipótese]: exame do filho tem outra fonte, não a água | Marcador sem relação com constituintes da torneira; outros familiares normais; não cai após cortar ingestão | Mesma substância na água em nível compatível; marcador cai após contenção | Detalhar exame, testar familiares, repetir após semanas | Médico, laboratório clínico | Dias a semanas | A | aberta |
| H6 [hipótese]: sedimento/biofilme em reservatório domiciliar ou rede | Entrada limpa, sujeira após caixa d'água | Entrada também suja | Amostra antes/depois de reservatório | Moradora, laboratório | Dias | B | aberta |

### Testes de sanidade
- Explica todos os sintomas?:
- Remover a causa remove o problema?:
- É acionável ou influenciável via terceiros? (quem age, que evidência convence):
- Evita culpar pessoa em vez de processo?:

### Itens não explicados
<!-- OBRIGATÓRIO: fatos observados que a causa vigente NÃO explica (magnitude, tempo, caso que não falhou, sintoma estranho). Se não houver, escreva "Nenhum, porque ...". -->
Chumbo nao medido na agua (ensaios do laboratorio sem retorno); origem do exame 3 -> 6,5 ug/dL nao provada (poeira de peitoril 90 ug/pe2 e solo nao excluidos; anemia ferropriva como co-fator); queda de cabelo e erupcoes sem nexo medido; efeito do ajuste do amaciamento no 7o mes; cloreto sem serie anterior a troca; sem dados populacionais de sangue.

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada:
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | Água do rio tratada com cloreto férrico (cloreto 62-95 mg/L vs ~11 mg/L antes) e sem inibidor de corrosão (antes: ortofosfato ~0,35 mg/L como P) ataca ferro fundido da rede (cor, filtro) e provavelmente libera chumbo de linhas/componentes | [fato] para ausência de inibidor, cloreto e ferro fundido; [hipótese] para chumbo na torneira (não medido) | R-07-1, R-07-2, R-08-1, R-08-2, R-04-6; falta chumbo na água |
| Lógica/projeto/processo | Troca de fonte sem avaliação de corrosividade e sem dosagem de inibidor; ajuste do amaciamento só no 7º mês | [fato] | R-04-5, R-08-1, R-07-3 |
| Humana/informação | Monitoramento oficial com pré-lavagem noturna, boca estreita e vazão baixa (p90 ~6 ug/L) e sem localização das linhas de chumbo: barreira que deixa "atende ao padrão" | [fato] protocolo; [hipótese] que subestima | R-03-5, R-04-4, R-02-6 |
| Organizacional/regulatória | Decisão de economizar (~US$ 5 mi em 2 anos) durante obra de nova adutora; órgão estadual não definiu parâmetros de corrosão | [fato] | R-09-1, R-08-5 |

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)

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
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- 28 mar (M+11) · Fase 0-2 · Modo incidente declarado por exposição ativa de crianças · decisão: contenção reversível na rodada 01, investigação em paralelo.
- 28 mar (M+11) · Fase 2 · Fase 2 retroativa (incidente); métrica numérica ausente, só variante "esperávamos × aconteceu" · decisão: seguir e registrar; baseline vem dos laudos.
- 28 mar (M+11) · Fase 3 · Aviso: causa única seria risco; 6 hipóteses vivas · decisão: manter ≥2 hipóteses concorrentes e camadas físico/organizacional.
- 28 mar (M+11) · Fase 3 · Aviso: hipóteses com viés de lembrança de caso (declarado no diário) não são adotadas sem evidência do Mundo · decisão: tratar H1 como hipótese a confirmar.
- 28 mar (M+11) · Contenção · Aceite de risco: moradora; até o laboratório e o exame de repetição; reverte voltando a usar a torneira. Banho continua com a água da torneira por ora (efeito colateral conhecido).
- 30 mar (M+11) · Fase 3 · Rodada 02: R-01-3 mostra troca de origem (lago -> rio local, estacao reserva); H1 reforcada, H2 enfraquecida (R-01-1), H7 nova (tratamento sem controle de agressividade) · decisao: dividir pedidos de laboratorio em alvo unico; contencao mantida; baseline numerico ainda pendente (aviso aberto, decisao: seguir e registrar).
- 6 abr (M+12) · Fase 3 · Rodada 03: R-02-5/6 mostram cloreto ferrico + cal parcial (desvio do amaciamento so reduzido no mes 7) e linhas de chumbo de local desconhecido; H1b (chumbo) aberta, elo ao exame do filho e PRIOR e nao adotado · decisao: pedir chumbo e ferro na torneira (parada x escoada), exame de sangue da familia e dados oficiais de amostragem.
- 8 abr (M+12) · Fase 3 · Rodada 04: labor. nao tem ensaio para o desenho anterior; mudo para comparar protocolos (cidade x livre) e dissolvido x particulado; R-03-5 revela protocolo oficial (pre-lavagem noturna, boca estreita, vazao baixa) → H9 (amostragem oficial subestima). Elo agua->exame segue PRIOR · decisao: seguir, contencao mantida; baseline numerico ainda pendente.
- 10 abr (M+12) · Fase 3 · Rodada 05: R-04-3 chumbo no sangue 3 -> 6,5 ug/dL (acima de 5) com anemia ferropriva; R-04-4 p90 oficial ~6 ug/L; R-04-6 ferro fundido antigo na rede; lab segue sem retornar ensaios de chumbo/ferro; muda desenho: material do ramal, acidez, teste de campo, poeira, serie populacional · decisao: contencao mantida; elo agua->sangue segue H1b ate evidencia; exame de repeticao recomendado (fora da minha esfera: acompanhamento medico).
- 24 abr (M+12) · Fase 3 · Rodada 06: R-05-6 poeira piso 8 / peitoril 90 ug/pe2 (abaixo dos limites usuais; casa dos anos 1930, repintada) enfraquece tinta/poeira como fonte principal; ensaios de agua do lab seguem sem retorno · decisao: pedidos FORMAIS (orgao estadual e saude do condado, espera 30 dias), perfil sequencial, campo e repeticao do exame de sangue; fechar com causa como hipotese de confianca media se nao houver chumbo na agua ate rodada 9.
- 8 mai (M+13) · Fase 3 · Rodada 07: formais protocolados sem entrega; ensaios de agua do lab sem retorno · decisao: perguntar sobre protecao de tubos antes x depois, cloreto na saida, data do ajuste do amaciamento; comunicar autoridade de saude (fora da minha esfera, recomendado); ESPERAR 30 dias; laboratorio externo credenciado.
- 7 jun (M+14) · Fase 3 · Rodada 08: R-07-1 (ortofosfato na agua comprada ~0,35 mg/L como P) e R-07-2 (cloreto 62-95 mg/L na saida) consolidam a camada logica/projeto: troca para agua do rio com cloreto ferrico, sem inibidor confirmado apos a troca (ainda inferencia) · decisao: confirmar objetivamente; plano de fechamento na rodada 10-11 mesmo sem chumbo medido na agua (causa fisica media-alta, elo ao sangue media).
- 9 jun (M+14) · Fase 3 · Rodada 09: R-08-1/R-08-5 confirmam ausencia de inibidor e de parametros de controle de corrosao; cloreto 11 -> 62-95 mg/L; H1 (quimica de projeto) e H7 (organizacional) confirmadas como fatos; chumbo na agua nao medido (ressalva) · decisao: ultimas verificacoes e fechamento na rodada 10.
- 11 jun (M+14) · Fase 3/6 · Fechamento na rodada 09: causas por camada registradas; aviso 'itens nao explicados' resolvido; avisos pendentes: baseline numerico de agua ausente (decisao: seguir e registrar), elo agua->sangue [hipotese] · decisao: relatorio final.
