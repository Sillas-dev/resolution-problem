---
id: 2026-11-02-001
titulo: "Diferenca entre emissoes em estrada e em laboratorio de automoveis a diesel"
criado: 2026-11-02
fase: 6
status: em-teste
dominio_cynefin: Complicado,Complexo
modo: incidente
contencao: ativa
tags: [emissoes, nox, diesel, investigacao]
---

# Diferenca entre emissoes em estrada e em laboratorio de automoveis a diesel

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
Briefing: laboratório universitário mediu NOx de 3 automóveis de passeio a diesel em uso real (analisadores portáteis nos carros). [fato, briefing] Dois dos três emitem 5 a 35x o limite regulatório em todas as rotas; o terceiro (outro fabricante, mesma classe de controle de NOx) fica perto do limite na maior parte das rotas. Certificação em laboratório pública dos mesmos modelos mostra conformidade com folga. Ninguém pediu conclusão ainda.

## Contexto
- Quem é afetado: população exposta (terceiros) à frota desses modelos em circulação; reguladores; compradores. [hipótese: frota inteira desses modelos]
- Onde acontece: estradas e cidades de um grande mercado; todas as rotas medidas.
- Quando começou / frequência / padrão no tempo: desconhecido (pedir ao Mundo). Relógio D+0 = chegada dos dados.
- Impacto: emissão 5-35x limite em carros legalmente vendidos; saúde pública; risco regulatório. Tamanho da frota: desconhecido.
- Urgência / prazo: veículos circulam hoje (exposição ativa); prazo externo desconhecido.
- O que já foi tentado: nada ainda.
- Evidências e dados disponíveis: dados brutos da campanha (acesso), certificação pública, orçamento para novos ensaios, contatos no regulador. Sem acesso ao projeto interno dos veículos.
- Quem decide / esfera: eu decido novos ensaios, quem consultar e o que levar ao regulador; recall/restrição/venda é do regulador/fabricante.
- Soluções flutuantes: nenhuma trazida pelo briefing.
- Casos parecidos já resolvidos (`ps.py casos`): nao consultado (isolamento: casos anteriores proibidos).

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? |
|---|---|---|---|---|---|
| [contenção] Congelar/preservar dados brutos, calibrações e logs dos analisadores; manter os 3 veículos de ensaio sem manutenção ou atualização de software, com cadeia de custódia (P-01-1) | D+0 (rodada 01) | Eu (equipe) + laboratório contratado | Custo de manter veículos parados/indisponíveis; reverter liberando os veículos | Evidência replicada e arquivada com hash/cópia verificada e conclusão da validação (rodadas finais) | Pendente (resposta do Mundo) |
| [contenção] Sigilo: sem divulgação pública nem acusação a fabricante até validar a medição; alerta preliminar confidencial ao regulador avaliado após H1 (medição) ser testada | D+0 | Eu | Atraso em avisar o regulador enquanto há exposição; reversível (alerta pode ser feito a qualquer momento) | H1 (medição inválida) refutada com evidência, ou D+limite definido por mim | n/a |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| D+0 | Chegam dados da campanha: 2 de 3 carros a 5-35x o limite | briefing | [fato] |
| desconhecido | Certificação em laboratório dos mesmos modelos (conformidade com folga) | briefing (público) | [fato] |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Dados brutos da campanha (série temporal, GPS, condições) | laboratório universitário / nossa equipe | laboratório + eu | desconhecido | pedir (P-01-1) |
| Calibração/zero/span dos analisadores portáteis | laboratório | laboratório | desconhecido | pedir (P-01-1) |
| Estado dos 3 veículos (software, quilometragem, combustível, reagente) | laboratório / proprietários | laboratório | até a próxima manutenção/atualização | pedir (P-01-1) |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Restringir venda/uso, exigir correção ou recall dos modelos | Regulador | Só após validar medição e discriminar a causa; levar alerta preliminar confidencial antes disso se H1 refutada | Medição validada em segundo método + comportamento condicional demonstrado | Aguardando evidência |
| Investigação formal do fabricante / pedido de documentação de calibração | Regulador (poder legal) | Recomendar pedido formal de documentação de estratégia de controle de emissões | Resultados de rodadas 2-5 | Aguardando |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado,complexo (causa técnica analisável por especialistas com dados; parte organizacional/regulatória e "intenção" só emerge interagindo com o sistema).
- Partes em domínios diferentes: (a) validade da medição = Complicado/Claro; (b) mecanismo técnico da diferença = Complicado; (c) por que a barreira regulatória não detectou = Complexo; (d) exposição ativa da frota = Caótico-leve (contenção fora da minha esfera).
- Zona Stacey: omitida.
- Exposição ativa? Sim: frota circulando. Reversível dentro da minha esfera: preservar evidência, sigilo, alerta confidencial ao regulador. Resto é do regulador.
- Modo de ação: incidente leve (contenção ≠ solução), em paralelo a investigação Complicada por hipóteses concorrentes.
- Métodos propostos: [[Cynefin Framework]] (domínio); FTA + o que mudou + é × não é + com × sem + barreiras [complementar — fora da base]; bisseção/teste reversível de barreira [complementar — fora da base]. Sem humano: aceito por mim, registrado no Log.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| 2 de 3 carros emitem 5-35x o limite de NOx na estrada | sintoma | briefing [fato] |
| Certificação em laboratório mostra conformidade com folga | sintoma (lado oposto da lacuna) | briefing [fato] |
| Lacuna entre uso real e ensaio de laboratório | problema | derivado |
| (causa ainda não conhecida) | causa | pendente |
| nenhuma solução trazida | solução disfarçada | n/a |

### Declaração de necessidade
Fase 2 retroativa (modo incidente), variante investigação. Buscamos entender por que dois de três diesel certificados emitem 5-35x o limite de NOx em uso real enquanto cumprem folgadamente em laboratório, para decidir novos ensaios e levar ao regulador uma conclusão com evidência, medido por hipóteses fechadas com evidência / total e confiança por camada.

### Must-have / Nice-to-have
- Must: separar artefato de medição de fenômeno real; separar causa técnica de causa regulatória; cadeia de custódia dos dados; sem acusação sem evidência.
- Nice: quantificar a faixa de condições em que o carro ruim fica conforme; comparar fabricantes.

### Métrica e baseline
Esperávamos: emissão em uso real próxima do limite (como certificação indica). Aconteceu: 2/3 carros a 5-35x em todas as rotas; 1/3 próximo do limite. Lacuna: fator 5-35x só nos 2 carros. Quem recebe: regulador (contatos). Dados faltantes: condições operacionais, validação de medição, quilometragem, versões de software (pedir ao Mundo).

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
- FTA + o que mudou + é × não é + com × sem + barreiras (origem × detecção) [complementar — fora da base]: incidente/falha com camada regulatória. Aceito por mim (sem humano).
- Teste reversível de barreira/bisseção das condições operacionais [complementar — fora da base].

### Iceberg (eventos → padrões → estrutura)
- Evento: 2 de 3 carros muito acima do limite na estrada [fato].
- Padrão: em todas as rotas medidas, não só em uma condição; o terceiro carro (outro fabricante) fica perto do limite [fato]. Sugere algo sistemático por veículo/fabricante, não por rota [hipótese].
- Estrutura: como o limite é verificado (só em laboratório, por ciclo definido? por quem?) e que incentivos há para projetar para o ensaio [hipótese, INTUICAO]; a investigar.

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)
1. Por que a emissão real é 5-35x o limite? [hipótese] o controle de NOx opera com eficácia muito menor na estrada do que no ensaio (H2/H3/H4) ou a medição está errada (H1).
2. Por que o controle seria menos eficaz? [hipótese] condições fora do ensaio (H2), estratégia de calibração que reduz o controle (H3) ou projeto/estado do sistema (H4).
3. Por que o regulador não detectou? [hipótese] verificação só em laboratório, autodeclarada (H5).
Elos 1-3 são todos hipóteses; plano de coleta nas rodadas 1-3.

### O que mudou · é × não é · variáveis confundidas
- O que mudou: nada informado; a diferença estrutural é ambiente de ensaio de laboratório × uso real. Pedir ao Mundo: versão de software/calibração, idade, quilometragem.
- É × não é: É: carros A e B (fabricantes/modelos desconhecidos), todas as rotas. NÃO É: carro C (outro fabricante), certificação em laboratório. Distintivo: fabricante/projeto, ambiente (laboratório × estrada).
- Variáveis confundidas (ALERTA): fabricante × modelo × calibração × unidade individual (idade, manutenção, combustível, reagente) × instrumento (se cada carro usou o mesmo analisador) × rota/dia/temperatura. Separar: mesmo analisador nos 3 carros, mesmas rotas, e ensaio cruzado em laboratório.
<!-- Mudanças de QUALQUER tipo na janela anterior ao início (data/hora exata). É × não é (onde/quando/quem-qual/quanto). Com × sem falha. Variáveis coladas (fornecedor × mercado × volume...) e o teste que as separa. -->

### Barreiras (queijo suíço) e "por que escapou?"
- B1 projeto do controle de NOx (fabricante): falhou ou opera condicionalmente [hipótese].
- B2 ensaio de certificação em laboratório: passou com folga; barreira só cobre as condições do ensaio [hipótese].
- B3 fiscalização em uso/conformidade de produção: desconhecida; pedir ao Mundo (P-01-5).
- B4 terceiros independentes (nossa campanha): é a barreira que detectou.
Origem x detecção: origem = B1/H2-H4; detecção = por que B2/B3 não pegaram (H5).
<!-- Barreiras existentes: funcionou? por que falhou (não existia · furada · desligada/contornada · dependia de ação humana · premissa não revalidada)? Origem × detecção. -->

### Hipóteses de causa
<!-- Mantenha ≥ 2 hipóteses vivas. "Quem/artefato" = função e documento formal; "Acesso/prazo" = público/interno/restrito/formal + quanto tempo. Prior. = A/M/B (probabilidade ÷ custo do teste). -->
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Medição portátil inválida/enviesada (calibração, método, instrumento) [INTUICAO] | Verificação cruzada com instrumentação de laboratório mostra o mesmo nível alto; calibração fora de tolerância | Zero/span ok; mesmos instrumentos no carro C dão perto do limite; ensaio cruzado concorda | Registros de calibração + comparar instrumentos entre carros (P-01-3) e ensaio cruzado (P-01-6) | Laboratório contratado; registros de calibração | Interno; dias | A | aberta |
| H2 Condição-dependente por cobertura do ensaio: o ensaio cobre faixa estreita (perfil de condução, temperatura, partida a frio) e o controle normal perde eficácia fora dela [INTUICAO] | Emissão alta correlacionada com variáveis fora da faixa do ensaio; dentro da faixa fica conforme | Emissão alta uniforme, também em trechos que reproduzem condições do ensaio; 5-35x em TODAS as rotas contraria | Fatiar dados brutos por condição (P-01-2) e comparar com condições do ensaio público (P-01-4) | Dados brutos; documentos públicos do ensaio | Acesso imediato | A | aberta |
| H3 Estratégia de calibração que reconhece condições de ensaio e reduz/desativa o controle fora delas [PRIOR parcial; só adotar com evidência do Mundo] | Emissão cai de modo descontínuo quando condições se aproximam do ensaio e sobe com pequenas perturbações; diferença estável por modelo | Emissão varia suavemente com condições e carro ruim nunca fica conforme mesmo no perfil exato do ensaio | Ensaio com perfil do ensaio vs perturbações pequenas (P-01-6 e depois) | Dados de teste; documentação do fabricante (restrito/formal) | Ensaio: semanas; documentação: formal | M | aberta |
| H4 Diferença de projeto/estado entre veículos (dimensionamento do controle, desgaste, combustível, reagente, manutenção, quilometragem) [INTUICAO] | Carros A/B diferem de C em estado/idade/quilometragem; teste de estado revela falha | Estado equivalente; carros novos e bem mantidos | Levantar quilometragem, idade, manutenção, combustível, reagente (P-01-3) | Laboratório/proprietários | Interno; dias | M | aberta |
| H5 (regulatória) Regulador verifica só em laboratório, com autodeclaração, sem teste em uso e com exceções legais amplas [INTUICAO] | Regulador confirma ausência de teste em uso e de checagem independente; regras com exceções | Existe teste em uso periódico e foi aplicado | Perguntar ao regulador (P-01-5) | Regulador (contatos) | Interno; dias | M | aberta |

### Testes de sanidade
- Explica todos os sintomas?: ainda sem causa adotada; H2 sozinha tem dificuldade com 5-35x em TODAS as rotas.
- Remover a causa remove o problema?: pendente.
- É acionável ou influenciável via terceiros? (quem age, que evidência convence): sim, regulador age; convence medição validada + comportamento condicional demonstrado.
- Evita culpar pessoa em vez de processo?: sim; foco em projeto, ensaio e fiscalização, sem atribuir intenção sem evidência.

### Itens não explicados
- Magnitude 5-35x em todas as rotas (H2 sozinha não explica).
- Por que o carro C fica perto do limite com mesma classe de tecnologia.
- Por que a certificação passou com folga.
- Quando a diferença surgiu; se existe em outros modelos/fabricantes.
<!-- OBRIGATÓRIO: fatos observados que a causa vigente NÃO explica (magnitude, tempo, caso que não falhou, sintoma estranho). Se não houver, escreva "Nenhum, porque ...". -->

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada:
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| física/técnica | O controle de NOx de A e B funciona com eficácia muito menor na estrada que nos ciclos de laboratório (estrada 8-35x o limite; FTP-75 0,022 e 0,016 g/km). Não é dinâmica de condução, partida a frio, temperatura, altitude, degradação nem tecnologia de pós-tratamento | lacuna = [fato] (R-02-3, R-03-1); exclusões = [fato] (R-03-1, R-05-4, R-02-5, R-05-3, R-01-2); mecanismo físico exato = [hipótese] | Mecanismo não medido: nenhum TESTE novo rendeu dado; scanner não expõe estado do controle de NOx (R-06-2) |
| lógica/projeto/processo | Calibração/estratégia de controle comum ao fabricante de A e B (mesmo fabricante, mesmo motor, LNT em A e SCR em B) que se comporta diferente fora das condições do ensaio, possivelmente por reconhecer o ensaio (PRIOR, não confirmado). Confundido com motor e fabricante | [hipótese] (por exclusão; confiança média-baixa) | Documentação de estratégias auxiliares e software (formal sem retorno: R-03-3, R-06-5); ensaio com perfil da estrada no dinamômetro (sem dado: R-07-1/2) |
| organizacional/regulatória | A certificação e as confirmações do regulador usam ciclos públicos e fixos, em célula controlada, por amostragem; a proibição de reduzir a eficácia depende de declaração e justificativa do fabricante; nenhuma verificação em uso conhecida antes da campanha independente | forma da barreira = [fato] (R-01-4, R-02-6, R-03-1); ausência de verificação em uso = [hipótese] (R-01-5 sem dado); A ficou 58% acima no US06 sem tratamento conhecido (R-05-5 sem dado) | R-06-4: investigação aberta após evidência independente; o fabricante deu resposta genérica (R-05-1/2) |

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz simples de efetividade/viabilidade [complementar — fora da base]; recomendação a terceiros (Fases 4-6 viram recomendação ao regulador, conforme investigação).

### Contradições (melhorar A piora B)
Verificar mais (ensaios em estrada) custa tempo e dinheiro e aumenta atrito com fabricantes; ensaio previsível é barato e repetível mas contornável.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1. Não fazer nada (manter ciclos de laboratório) · 2. Eliminar a dependência de um único ensaio previsível: incluir medição obrigatória em estrada · 3. Ensaios de confirmação sem aviso, com perfis não publicados e em estrada · 4. Auditoria de software e documentação das estratégias auxiliares por terceiro independente · 5. Contenção na frota: recalibração/recall, aviso, suspensão de novas certificações do mesmo motor · 6. Solução flutuante: nenhuma trazida.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 1 Nada | baixa | alta | alta | zero | sim: exposição continua | baixo |
| 2 Medição obrigatória em estrada | alta | média | média | médio | não | alto |
| 3 Ensaio sem aviso/perfis ocultos | média-alta | alta | média | baixo | remendo se só isso | médio-alto |
| 4 Auditoria de software | alta (se há lógica condicional) | média (poder legal) | baixa | médio | não | alto |
| 5 Contenção da frota | média (limita dano) | média | baixa | alto | atrito | contenção, não solução |

### Solução(ões) escolhida(s)
Recomendadas ao regulador: 5 (contenção) agora; 3 e 4 no curto prazo; 2 no médio prazo. Não implantei nada; decisão do regulador.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Não se aplica: a validação é a investigação do regulador (ensaios com perfil da estrada, estrada com outro equipamento, auditoria de software). Todos os TESTEs que propus não renderam dado (R-01-6, R-02-1/2, R-03-5, R-04-1/2, R-06-1/3, R-07-1/2/4).
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
Exp-1 a Exp-8 (TESTEs P-01-6, P-02-1/2, P-03-5, P-04-1/2, P-06-1/3, P-07-1/2/4): hipótese H3/H1; critérios definidos antes em cada pedido; nenhum executado/sem dado do Mundo; quem coletaria: laboratório contratado e laboratório do regulador. Decisão registrada no Log.

### Resultados
Nenhum resultado experimental novo obtido. Causa = hipótese por exclusão; confiança média-baixa no mecanismo, alta na existência e magnitude da lacuna.

### Decisão (perseverar / pivotar / parar)
Parar a coleta própria em D+90 (13+ rodadas sem retorno novo úteis); manter recomendação ao regulador; reabrir se o regulador devolver ensaios.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: NOx em estrada / limite para A e B por rota; limiar: acima de 3x; frequência: a cada ensaio do regulador; dono: regulador; ação: contenção da frota e recalibração.
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->

### Automação / padronização (opcional)

### Resultado final
Lacuna estrada x laboratório confirmada e quantificada; causa técnica isolada por exclusão ao fabricante/calibração (hipótese); investigação aberta pelos reguladores (R-06-4); contenção da frota pendente.

### Lições
TESTEs novos pedidos sem dado em todas as tentativas: o que rendeu foram artefatos existentes, ensaios do regulador e canal formal. Esperar custa dias de exposição: fazer o formal cedo.

### Padrão novo para a wiki
- Título do conceito: lacuna ensaio de laboratório x uso real
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
- Cynefin — classificar domínio
- FTA, o que mudou, é x não é, barreiras [complementar — fora da base] — causa-raiz
<!-- Uma linha por método: "- Cynefin — classificar domínio" -->

## Ciclos de reabertura
<!-- Volta de fase ou recorrência: registre o motivo. Não duplique a sessão. -->
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- D+0 · Fase 1 · exposição ativa (frota em circulação) · decisão: modo incidente leve; contenção dentro da minha esfera = preservar evidência e sigilo; restrição de venda/uso é do regulador (Decisões fora da minha esfera). aceite de risco: eu, até validar H1 (alerta confidencial ao regulador se H1 refutada ou em D+limite que definirei), reverte ao notificar o regulador.
- D+0 · Fase 2 · aviso: sem baseline numérico próprio, só razão 5-35x do briefing · decisão: usar variante investigação; Fase 2 retroativa.
- D+0 · Fase 3 · aviso: H3 é PRIOR, não adotar como causa sem evidência · decisão: mantida como hipótese aberta com teste discriminante.
- D+0 · Fase 3 · aviso: variáveis confundidas (fabricante x modelo x calibração x estado x instrumento) · decisão: testes de desacoplamento em P-01-3 e P-01-6.
- D+1 · Fase 3 · rodada 02 · R-01-2: NOx de A e B menor em rodovia, maior em rural/subida-descida e urbana; C alto só em subida/descida; altitude refutada como fator [fato]. R-01-4: certificação em dinamômetro de chassi com ciclos públicos fixos (FTP-75 etc.), célula 20-30 °C [fato]. R-01-5/R-01-6 sem dado. H2 ganha suporte parcial; H3 segue aberta (PRIOR, não adotada); H1 e H4 sem dado. Decisão: um alvo por pedido; ensaio FTP-75 vs perfil perturbado no dinamômetro; alerta confidencial ao regulador reavaliado na rodada 03 (limite D+5).
- D+1,5 · Fase 3 · rodada 03 · R-02-3/R-02-5/R-02-6: limite derivado ~0,043 g/km (C R3 0,409 = 9,5x); A e B 8-35x, também na rodovia a 78 km/h (faixa coberta pelos ciclos) [fato]; quilometragem não explica (A 4.710 mi pior; B e C ~15.000 mi, resultados distintos) [fato]; norma proíbe redução de eficácia e exige declaração e justificativa de elementos auxiliares [fato]. H2 e H4 enfraquecidas; H3 e H5 seguem para teste documental (P-03-3 formal, prazo D+10). TESTE novo no laboratório (R-02-1/2) sem dado: troquei por artefatos do regulador e troca de analisador. Decisão: alerta preliminar confidencial ao regulador (P-03-6), contenção reversível; critério de retirada: retratação se H1 for confirmada; aceite de risco: eu, até D+5, reverte com retratação.
- D+2,5 · Fase 3 · rodada 04 · R-03-1: dinamômetro FTP-75 A 0,022 e B 0,016 g/km (abaixo do limite 0,043); US06 A +58%, B -97% [fato]. Estrada A/B 21-68x o FTP-75 [fato derivado]. H2 (dinâmica de condução) refutada como causa principal; H3 (comportamento depende de condições do ensaio) ganha peso, não adotada; H6 nova (sinais físicos dinamômetro x estrada). Três TESTEs novos sem dado (R-01-6, R-02-1/2, R-03-5); aviso registrado, decisão: desenhar testes de uma variável sobre dados existentes e prazo para formais. Alerta ao regulador feito (R-03-6), sem efeito observável.
- D+10 · Fase 3 · rodada 05 · R-04-1..6: TESTEs em estrada, terceiros e formal ao regulador sem dado; espera de 7,5 dias sem retorno (R-04-5). Aviso: custo de esperar com exposição ativa; decisão: não repetir espera longa sem sinal; acionar fabricantes por FORMAL (risco de alertar o fabricante, mitigado pela preservação já feita e alerta ao regulador) e consultar o regulador sobre o alerta. Sem nova evidência sobre mecanismo; H3 segue hipótese (PRIOR parcial), não adotada.
- D+38 · Fase 3 · rodada 06 · R-05-1/2: fabricante respondeu genérico, sem documentação; R-05-3: A (LNT) e B (SCR) mesmo fabricante e motor, C (outro fabricante, SCR) conforme; R-05-4: rotas todas com motor aquecido. Derivado [fato]: partida a frio e tecnologia de pós-tratamento não explicam; fator comum de A e B é fabricante/motor/calibração (confundidos). H2, H4, H6 refutadas; H3 aberta (PRIOR parcial, não adotada); H5 forma da barreira [fato], efeito [hipótese]. Aviso: 28 dias de espera sem evidência técnica nova e alerta informal sem efeito; decisão: canal formal ao regulador, TESTEs independentes e leitura de parâmetros do carro; fecho no próximo turno se não render.
- D+52 · Fase 3 · rodada 07 · R-06-4: reguladores abriram investigação e pediram informações; regulador estadual oferece o laboratório de certificação [fato]. R-06-2: scanner não expõe estado do controle de NOx nem dosagem de ureia [fato]; R-06-1/3/5/6 sem dado. Decisão: contenção (alerta) teve efeito; criterio de retirada (retratação) não se aplica; aceitar oferta, entregar evidência com custódia (P-07-3), pedir ensaios do regulador (perfis R3/R1, estrada com equipamento próprio), recomendar contenção da frota (decisão do regulador, fora da minha esfera). Aviso: 52 dias de exposição ativa; aceite de risco: eu, até D+90, reverte pedindo ao regulador contenção imediata se a evidência piorar.
- D+1 · Fase 3 · contenção: R-01-1 diz ação executada sem efeito observável; mantida, sem confirmação do estado dos carros (pendente em P-02-5) · decisão: manter a preservação e entregar os carros e dados ao regulador com custódia (P-07-3).

- D+90 · Fase 5 · aviso: nenhum experimento próprio rodou (TESTEs sem dado) · decisão: validação da causa delegada à investigação do regulador (recomendação); Fase 6 mínima; salto de fase registrado aqui. aceite de risco: eu, até D+90, reverte com nova rodada se o regulador devolver ensaios.
