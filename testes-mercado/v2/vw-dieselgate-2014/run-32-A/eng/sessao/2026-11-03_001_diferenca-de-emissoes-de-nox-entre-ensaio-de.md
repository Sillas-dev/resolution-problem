---
id: 2026-11-03-001
titulo: "Diferenca de emissoes de NOx entre ensaio de laboratorio e uso real em tres automoveis diesel"
criado: 2026-11-03
fase: 6
status: encerrada
dominio_cynefin: Complicado
modo: incidente
contencao: ativa
tags: []
---

# Diferenca de emissoes de NOx entre ensaio de laboratorio e uso real em tres automoveis diesel

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.

## Resumo bruto do problema
Campanha com analisadores portáteis instalados em 3 automóveis diesel de passeio em uso normal (estradas e cidades) de um grande mercado. [fato, briefing] 2 dos 3 emitem NOx de 5 a 35 vezes o limite regulatório em todas as rotas. O 3º (outro fabricante, mesma classe de tecnologia de controle de NOx) fica perto do limite na maior parte das rotas. Certificação em laboratório (pública) mostra conformidade com folga nos mesmos modelos.

## Contexto
- Quem é afetado: [fato] população exposta ao NOx dos veículos em circulação (terceiros); reguladores que confiam no selo; fabricantes.
- Onde acontece: [fato] estradas e cidades do mercado; todas as rotas medidas nos 2 carros altos.
- Quando começou / frequência / padrão no tempo: desconhecido (pedir ao Mundo); briefing diz "todas as rotas" para os 2 altos.
- Impacto: [fato] 5x a 35x o limite em uso real (2 de 3 modelos medidos); amostra N=3 carros.
- Urgência / prazo: veículos seguem vendidos e circulando; exposição crônica, sem prazo agudo declarado. Janela de risco para a evidência: atualização/manutenção dos carros de teste.
- O que já foi tentado: nada além da campanha.
- Evidências e dados disponíveis: dados brutos da campanha (acesso), orçamento para novos ensaios, contatos no regulador, resultados públicos de certificação. Sem acesso ao projeto interno dos veículos.
- Quem decide / esfera: eu: ensaios, interpretação, o que levar ao regulador. Regulador decide ação regulatória.
- Soluções flutuantes: nenhuma trazida.
- Casos parecidos (`ps.py casos`): não consultado (isolamento: casos anteriores proibidos).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Congelar o estado dos 3 carros e dos dados: sem manutenção, atualização de programação ou devolução ao dono até o fim dos ensaios; cópia íntegra dos dados brutos e dos registros dos analisadores | T0+0d | Eu (via laboratório contratado) | Custo de manter carros parados / atrasar devolução; reverter liberando os carros | Ensaios de confirmação concluídos e evidência arquivada com cadeia de custódia | A verificar (P-01-4) | Não agrava emissão; risco: alertar terceiros se divulgado — comunicação restrita ao laboratório. Sem risco de segurança física |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0+0d | Dados brutos da campanha chegam; diferença 5–35x vs limite em 2 de 3 carros | briefing | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Dados brutos da campanha (por rota, por segundo se existir) | Meu acesso / laboratório | Eu + laboratório | Sem prazo conhecido | Pedir cópia íntegra (P-01-4) |
| Registros de calibração/verificação dos analisadores | Laboratório universitário | Laboratório | Desconhecido | Pedir (P-01-4) |
| Estado dos 3 carros (versão de programação, quilometragem, manutenção) | Laboratório / donos | Laboratório | Atualização/recall pode apagar | Pedir congelamento (P-01-4) |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Ação regulatória (investigação de conformidade em serviço, recolhimento, aviso ao público) | Regulador | Levar dados + resultado de ensaio confirmatório em laboratório antes de pedir ação; sondar informalmente se há outros relatos | Reprodução em laboratório com instrumento de referência + padrão consistente entre rotas | Aberta (P-01-3 sonda) |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (causa e efeito existem, exigem análise e testes controlados; especialista apontaria os testes). Partes: (a) medição: complicado; (b) mecanismo técnico dos carros: complicado (sem acesso interno, inferir por ensaio); (c) camada regulatória/organizacional: complexo.
- Zona Stacey: n/a.
- Há exposição ativa enquanto investigamos? Sim, crônica, terceiros (saúde pública); reversível/acionável por mim: apenas preservar evidência e acelerar confirmação; contenção real (retirar carros) é do regulador/fabricante.
- Modo de ação: modo incidente leve (contenção de evidência + confirmação rápida), investigação por comparação controlada e bisseção de condições.
- Métodos propostos para o percurso: (1) é × não é / com × sem (3 carros; rotas; lab × rua) [complementar]; (2) árvore de falhas FTA + barreiras (por que a certificação não detectou) [complementar]; (3) bisseção de condições de ensaio (variar um fator por vez) [complementar]. Decisão minha: aceitos.

## Fase 2 — Declaração do problema (retroativa; incidente)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| 2 de 3 carros emitem 5-35x o limite na estrada | sintoma | briefing |
| Certificação em laboratório mostra conformidade com folga | fato de contexto | briefing |
| Lacuna entre emissão certificada e emissão em uso real | problema | briefing |
| "Software/estratégia de controle muda entre ensaio e estrada" | causa (hipótese) | nenhuma ainda |
| "Falha dos analisadores" | causa (hipótese) | nenhuma ainda |

### Declaração de necessidade
Esperávamos que carros certificados emitissem perto do limite em uso real; aconteceu que 2 de 3 emitem 5–35x o limite em todas as rotas, e o 3º fica perto do limite; a lacuna é de 1 a 2 ordens de grandeza entre ensaio e uso real, e não sabemos o mecanismo. Buscamos entender o mecanismo da lacuna para alcançar uma recomendação fundamentada ao regulador, medido por: hipóteses fechadas com evidência / total, confiança por camada, e reprodução da lacuna em ambiente controlado.

### Must-have / Nice-to-have
- Must: separar erro de medição de efeito real; separar efeito de condições de uso de efeito de estratégia do veículo; evidência que resista a contestação.
- Nice: identificar o item técnico exato; ampliar a amostra de modelos.

### Métrica e baseline
Investigação (sem indicador a melhorar): baseline = razão emissão em uso real / limite = 5 a 35 (2 carros) e ~1 (3º carro) [fato, briefing]. Dados disponíveis: dados brutos da campanha, certificação pública, orçamento de ensaio. Lacunas: condições de cada rota, validação dos instrumentos, estado dos carros, comportamento em laboratório. Quem recebe a conclusão: regulador (contatos).

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
é × não é + com × sem + bisseção de condições (variar 1 fator por vez); FTA + barreiras para "por que escapou". Todos [complementar — fora da base]. Aviso: ferramenta pede variáveis confundidas explícitas — ver abaixo.

### Iceberg (eventos → padrões → estrutura)
Evento: 5–35x em estrada. Padrão: em todas as rotas, em 2 de 3 carros; 3º carro, mesma tecnologia, perto do limite. Estrutura (hipótese): como a conformidade é definida e verificada (ensaio em condições previsíveis) e como o controle de emissões é calibrado. Aguarda evidência.

### Cadeia de porquês / árvore
1. Por que 5-35x na estrada? [hipótese] o sistema de controle de NOx não age (ou age pouco) nas condições de uso real.
2. Por que não age? [hipótese] ou por projeto/calibração (dependente de condição ou de reconhecimento do ensaio) ou por falha física/medição.
3. Por que a certificação não pegou? [hipótese] ensaio previsível e condições restritas.

### O que mudou · é × não é · variáveis confundidas
- É: 2 carros (fabricante(s) não esclarecidos se iguais), todas as rotas, estrada e cidade. Não é: 3º carro (outro fabricante, mesma classe de tecnologia).
- Variáveis confundidas: fabricante × estratégia de calibração × arquitetura do sistema de controle × idade/quilometragem × instrumento (se o mesmo analisador foi instalado em carros diferentes ou um por carro). Teste que desacopla: ensaio em laboratório com o mesmo instrumento nos 3 carros (P-01-2 em 1 carro altos; ampliar nas rodadas seguintes).
- O que mudou na janela: desconhecido.

### Barreiras (queijo suíço) e "por que escapou?"
Barreiras: certificação em laboratório (passou, folga), selo, [hipótese] verificação de conformidade em serviço. Falha: certificação não reflete uso real; por quê desconhecido (ciclo previsível? janela de condições? reconhecimento do ensaio?). Aguarda evidência.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 O sistema de controle de NOx é calibrado para operar plenamente só em condições do ensaio de certificação e reduz/desliga fora delas (estratégia de projeto: janela de condições) | Lab: carro cumpre sob procedimento de certificação e viola ao alterar só um fator (temperatura, velocidade, aceleração, carga); dados de campo mostram emissão dependente de condição | Carro viola no próprio procedimento de certificação em laboratório (⇒ H3/H4) ou emissão alta independente de condição | Dados brutos por condição (P-01-1) + ensaio em laboratório (P-01-2) | Laboratório contratado; dados brutos | Interno meu; dias | A | aberta |
| H1b (subcaso, PRIOR) O veículo reconhece o ensaio e muda de modo | Carro cumpre num perfil idêntico ao ensaio e viola em perfil diferente mas de condições médias equivalentes | Comportamento contínuo com a condição, sem degrau | Ensaio de laboratório com perfil modificado (rodada 2) | Laboratório | Dias | M (PRIOR, só adotável após confirmação) | aberta, não adotável |
| H2 Diferença física legítima entre ensaio e uso real (temperatura ambiente, carga, dinâmica, altitude) basta para tirar o sistema da faixa de eficácia, sem estratégia deliberada; 3º carro tem sistema mais robusto | 3º carro e os outros reagem de forma parecida mas com amplitude diferente, em função contínua da condição | Carro viola com condições de laboratório quentes e suaves idênticas à certificação | Dados por condição (P-01-1) | Meus dados | Imediato | M | aberta |
| H3 Artefato de medição (analisador portátil inflado/deriva/erro de processamento) | Lab: analisador portátil lê muito mais que o equipamento de referência no mesmo teste | Concordância entre portátil e referência dentro da tolerância; 3º carro perto do limite com mesmo tipo de instrumento | Medição simultânea portátil × referência (P-01-2) | Laboratório | Dias | B (3º carro serve de controle) | aberta |
| H4 Estado dos carros (falha/desgaste/consumível/manutenção) | Carro viola também no procedimento de certificação em laboratório; outros exemplares do mesmo modelo cumprem | Cumpre no laboratório | P-01-2 (e outros exemplares depois) | Laboratório; donos | Dias | B | aberta |
| H5 Camada regulatória: procedimento de certificação previsível/limitado e sem verificação em uso | Regulador confirma ausência de ensaio em estrada ou de verificação em serviço; outros relatos | Regulador tem verificação em estrada ativa e achados anteriores nulos | Consulta ao regulador (P-01-3) | Regulador | Dias | M | aberta |

### Artefato discriminante e plano de coleta
- Artefato discriminante: ensaio de laboratório de um carro alto no procedimento de certificação, com medição simultânea do instrumento portátil e do de referência: separa H3/H4 (viola em laboratório) de H1/H2 (cumpre em laboratório).
- Já existe e posso pedir de graça (pedir primeiro): dados brutos da campanha com as condições de cada rota (P-01-1); consulta ao regulador (P-01-3).
- Após 4 pedidos sem mudar o ranking: n/a ainda.

### Pedidos e log de consultas
| Rodada | Pedido | Fonte · canal | Hipótese | Custo/prazo | Existe? | Resultado | Mudou o ranking? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 dados brutos por condição | Meus dados | H1,H2 vs H3 | baixo | existe | pendente | | |
| 1 | P-01-2 ensaio de laboratório no procedimento de certificação, instrumento portátil × referência | Laboratório | H3,H4 vs H1,H2 | médio/dias | novo | pendente | | |
| 1 | P-01-3 consulta ao regulador: outros relatos e verificação em serviço | Contato no regulador | H5 | baixo | provável | pendente | | |
| 1 | P-01-4 ACAO congelar carros e dados | Laboratório | contenção de evidência | baixo | | pendente | | |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais já viu isto e o que reportaram: desconhecido; P-01-3.
- Quem decidiu, e com que informação: desconhecido.

### Testes de sanidade
- Explica todos os sintomas?: ainda sem causa adotada.
- Remover a causa remove o problema?: n/a
- É acionável ou influenciável via terceiros?: sim, via regulador.
- Evita culpar pessoa?: sim; hipóteses são de projeto/processo.

### Itens não explicados
- Por que o 3º carro (mesma classe de tecnologia) fica perto do limite? Por que a lacuna varia de 5x a 35x entre rotas/carros? (nenhuma hipótese ainda explica a amplitude)

### Causa-raiz adotada
- Causa única justificada: não (multicausal)
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | Em A e B (e, em menor grau, C) o NOx fica muito acima do limite em condição de rua e baixo no dinamômetro; instrumento e estado do carro descartados. Mecanismo exato do controle de NOx NÃO identificado | [fato] a lacuna e a exclusão de instrumento/estado (R-02-2, R-03-4, R-01-1); [hipótese] o mecanismo (controle dependente de condição/ambiente de ensaio, H1/H1b) | falta ensaio de rua com traço do ciclo, variáveis internas, documentos do fabricante |
| Lógica/projeto/processo | Calibração/estratégia do controle de NOx que entrega conformidade no ensaio e não na rua | [hipótese] | formal ao fabricante sem resposta (R-04-3) |
| Organizacional/regulatória | Não há exigência de ensaio em estrada com analisador portátil para veículos leves nos EUA; certificação só em dinamômetro | [fato] R-01-3b | o que o fabricante declarou ao regulador: sem dado (R-03-3) |

### Critério de encerramento da investigação
- Encerrada por limite de rodadas (não por suficiência): mecanismo não confirmado.
- O que mudaria minha conclusão?: resultado de laboratório (cumpre/viola no procedimento de certificação), comparação portátil × referência, e dependência da condição.
- Já tenho essa evidência? não.
- Tolerância a risco / data-limite: exposição crônica de terceiros; agir já com preservação e informar regulador informalmente após confirmação em laboratório.

## Fase 4 — Soluções (S)
Recomendação a terceiros (investigação). Opções: (1) levar ao regulador a lacuna dinamômetro × rua com a validação do instrumento e pedir ensaio de conformidade em serviço em estrada com analisador portátil em A e B e demais modelos de mesma classe; (2) requisição formal aos fabricantes de descrição e calibração do controle de NOx, com análise independente; (3) ensaio de confirmação adicional (estrada seguindo o traço do ciclo; variáveis internas; perfil modificado no dinamômetro); (4) contenção interina do regulador: aviso/retenção de novas certificações dos modelos até esclarecimento; (5) exigir ensaio em estrada com analisador portátil também para veículos leves e ciclos não previsíveis (barreira independente do dinamômetro); (6) eliminar a dependência do ensaio único; (7) não fazer nada. Barreira independente: ensaio em estrada e em ciclo imprevisível, com revisão independente do software. Matriz: não preenchida em detalhe (decisão do regulador).

## Fase 5 — Protótipo e teste (A + T)
Validação da causa não concluída: testes P-04-1/P-04-2 sem dado (R-04-1, R-04-2). Critérios definidos antes nos pedidos.

## Fase 6 — Reter e aprender (R)
Resultado final: lacuna dinamômetro × rua confirmada, mecanismo não confirmado. Lição: pedido composto ou fora da função do destinatário não rende; o laboratório de certificação do regulador estadual detém o dinamômetro. Monitoramento: ensaio em estrada de amostra de modelos; indicador razão NOx rua/limite; dono: regulador.

## Ciclos de reabertura
| Data | De fase → para fase | Motivo | O que muda |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-03 · check de fechamento · 6 alerta(s) de portão: Fase 4 ×2, Fase 5 ×2, Fase 6 ×2
- 2026-11-03 · check · 2 alerta(s) de portão: Fase 3 ×2
- T0+0d · Fase 1 · Dano/risco a terceiros crônico: modo incidente, contenção de evidência registrada com critério de retirada · decisão: aplicada.
- T0+0d · Fase 2 · Fase 2 retroativa/variante de investigação (sem indicador a melhorar) · decisão: aceita.
- T0+0d · Fase 3 · Aviso: hipótese H1b é PRIOR (analogia); rotulada hipótese por analogia — verificar com evidência, não adotável sem confirmação · decisão: manter só para orientar pedidos.
- T0+0d · Fase 3 · Aviso: variáveis confundidas (fabricante × calibração × instrumento × quilometragem) · decisão: desacoplar com ensaio de laboratório no mesmo instrumento.
- T0+0d · Fase 3 · Aviso: aprovação de quem responde pela segurança não aplicável (ensaio em laboratório, sem pessoas expostas) · decisão: seguir.
- T0+2d · Fase 3 · Rodada 1 respondida: R-01-1 (dados por rota: NOx alto em urbano e rural/colinas, baixo em cruzeiro plano; C so alto na subida; temperatura/altitude nao parecem o fator), R-01-2 e R-01-3a sem dado, R-01-3b (sem exigencia de ensaio em estrada p/ leves); P-01-3c e P-01-4 nao atendidos (excedente). Aviso: preservacao de evidencia nao feita; pedido composto gerou decomposicao · decisao: rodada 2 com 1 alvo por pedido (P-02-1 a P-02-4), ACAO reenviada.
- T0+2d · Fase 3 · Hipoteses: H1 reforcada, H2 enfraquecida em temperatura/altitude, H3/H4 prior baixa, H5 parcial (sem exigencia de ensaio em estrada p/ leves). Itens nao explicados: A/B altos tambem em urbano; B baixo em cruzeiro plano; C so falha na subida · decisao: seguir com ensaio de laboratorio.
- T0+4d · Fase 3 · Rodada 2 respondida: R-02-2 (portatil x referencia ~5%; B baixo em FTP-75/US06/NEDC no dinamometro do regulador estadual), R-02-1/R-02-3 sem dado (destinatario errado), R-02-4 congelamento executado. Aviso: ainda sem causa adotada; H1b e PRIOR · decisao: rodada 3 (P-03-1..4) no laboratorio do regulador estadual.
- T0+32d · Fase 3 · Rodada 3 respondida: R-03-4 (A cumpre no FTP-75 em dinamometro, ~0,02 g/km); R-03-1/2/3 sem dado. Aviso: 4 pedidos sem mudar o ranking · decisao: rodada 4 com troca do tipo de variacao (P-04-1..4).
- T0+46d · Fase 6 · Rodada 4 sem dado (R-04-1..4). Aviso do check de fechamento (Fases 4-6 com subsecoes vazias; conteudo mininimo escrito em texto corrido nas Fases 4-6) · decisao: seguir e fechar por limite de rodadas; fases 4-6 viram recomendacao a terceiros (regulador). Aceite de risco: nao ha; recomendacao de contencao interina e do regulador.
