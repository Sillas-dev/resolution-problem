---
id: 2026-11-02-001
titulo: "Colapso de duas passarelas suspensas em atrio durante evento"
criado: 2026-11-02
fase: 6
status: encerrada
dominio_cynefin: complicado
modo: incidente
contencao: ativa
tags: []
---

# Colapso de duas passarelas suspensas em atrio durante evento

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
Briefing: numa sexta à noite, em evento dançante com 1.500–2.000 pessoas num átrio coberto (~15 m de pé-direito) de edifício público com cerca de 1 ano de operação, duas passarelas suspensas, uma sobre a outra, caíram até o piso. Uma terceira passarela, no mesmo átrio, ficou no lugar. Mais de 100 mortos, centenas de feridos (maioria no piso e sobre a passarela inferior). [fato — briefing]

## Contexto
- Quem é afetado: ocupantes do átrio e das passarelas; famílias; usuários futuros do edifício e de estruturas semelhantes. [fato]
- Onde acontece: átrio coberto de edifício de uso público. [fato]
- Quando começou / frequência / padrão no tempo: evento único, sexta à noite; hoje é D+4. Hora exata: desconhecido, pedir ao Mundo.
- Impacto: >100 mortes, centenas de feridos. [fato]
- Urgência / prazo: há passarela remanescente no mesmo átrio e destroços sob custódia judicial; risco a terceiros se algo for reaberto/ocupado. Estado de interdição: desconhecido.
- O que já foi tentado: desconhecido, pedir ao Mundo.
- Evidências e dados disponíveis: acesso ao local, destroços (observação, fotos, medições), documentos que as partes liberarem. [fato — briefing]
- Quem decide / esfera: sou o engenheiro investigador; não decido interdição, custódia nem liberação de documentos (partes, tribunal, autoridade).
- Soluções flutuantes: nenhuma.
- Casos parecidos (ps.py casos): não consultado (isolamento da simulação).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? |
|---|---|---|---|---|---|
| [contenção] Interditar o átrio e a passarela remanescente; isolar a área dos destroços; avaliar necessidade de escoramento provisório | proposta R01 (D+4) | proprietário/operador do edifício e autoridade competente | Perda de uso do edifício; reversível por reabertura após verificação estrutural; escoramento não pode alterar evidências sem registro | Verificação estrutural independente da passarela remanescente e do átrio, concluída e aceita | Não (aguardando Mundo) |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| ~1 ano antes | Início da operação do edifício | briefing | [fato] |
| Sexta, noite (D-4+) | Colapso das duas passarelas sobrepostas durante evento dançante | briefing | [fato] |
| D+4 | Abertura da investigação | abertura | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Destroços, em especial peças de ligação e suspensão | Local | Custódia judicial | Remoção/limpeza/corte; desconhecido | Em custódia (briefing); detalhe a confirmar |
| Passarela remanescente (ligações, deformações, estado) | Átrio | Proprietário | Risco de reabertura/obras | Desconhecido |
| Projeto, memória de cálculo, desenhos de fabricação, registros de mudança | Projetista, fabricante, construtora, proprietário | Partes | Desconhecido | Desconhecido |
| Registros de lotação, vídeos/fotos do evento | Organizador, público, câmeras | Organizador/polícia | Sobrescrita de gravações | Desconhecido |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Interdição do átrio/passarela remanescente | Proprietário/autoridade | Interditar até verificação | Existência de ao menos uma passarela do mesmo tipo e mesma época | Pedido na R01 |
| Verificação de outras edificações com o mesmo detalhe | Autoridades/profissionais | Só após identificar o mecanismo | Mecanismo confirmado | Futuro |
| Liberação de documentos e destroços para ensaio | Tribunal/partes | Pedido formal | n/a | Futuro |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (falha estrutural analisável por especialistas, causa-efeito determinável com análise e ensaio). Parte caótica/contenção: risco da passarela remanescente e do local.
- Partes em domínios diferentes: contenção (agir já) × causa física (complicado) × causa organizacional (complexo, a revelar por documentos e entrevistas).
- Zona Stacey: n/a.
- Há exposição ativa? Sim, potencial: passarela remanescente e átrio. Quem pode agir: proprietário e autoridade. Reversível: interdição.
- Modo de ação: incidente (`modo=incidente contencao=ativa`).
- Métodos propostos para o percurso: FTA + o que mudou + é × não é (passarela que caiu × que ficou) + barreiras + 5 Porquês até a camada organizacional [complementar — fora da base]; Iceberg [[Systems Thinking]] para a estrutura; na Fase 5, validação da causa por ensaio/análise com controle positivo/negativo.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Duas passarelas sobrepostas caíram até o piso | sintoma/evento | briefing |
| A terceira passarela, no mesmo átrio, não caiu | sintoma (distintivo) | briefing |
| Centenas de vítimas, maioria no piso e na passarela inferior | impacto | briefing |
| Colapso de componente de suspensão/ligação | causa [hipótese] | nenhuma ainda |
| Carga excessiva de multidão | causa [hipótese] | nenhuma ainda |

### Declaração de necessidade
Buscamos estabelecer o mecanismo e a causa mais provável do colapso das duas passarelas, explicando também por que a terceira não caiu, e o que deve mudar para que não se repita, medido pela consistência entre evidência física, documental e de cálculo.

### Must-have / Nice-to-have
- Must: mecanismo consistente com a evidência física; explicar a passarela que ficou; camada organizacional; recomendação para estruturas semelhantes. Nice: quantificar a margem de cada elemento.

### Métrica e baseline (variante investigação)
Esperávamos: passarelas suportando a carga de uso previsível, inclusive multidão. Aconteceu: colapso total das duas sobrepostas com >100 mortes. Lacuna: causa desconhecida. Dados disponíveis: local, destroços (observação), documentos liberados. Recebe a conclusão: autoridade/tribunal/partes.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou + é × não é + barreiras + 5 Porquês [complementar — fora da base]; sem troca (sem usuário humano).

### Iceberg
Evento: colapso. Padrão: desconhecido. Estrutura: a levantar (projeto, verificação, aprovação de mudanças).

### Cadeia de porquês
1. Por que as passarelas caíram? [hipótese] falha de algum elo da cadeia de suspensão/ligação.
2. Por que o elo falhou? [hipótese] demanda > capacidade (carga maior que a prevista, capacidade menor que a calculada, ou ambos).
(demais elos dependem de evidência)

### O que mudou · é × não é · variáveis confundidas
- É: duas sobrepostas, uma sobre a outra. Não é: a terceira (isolada? — desconhecido). Distintivo candidato: sobreposição (a de cima pode carregar mais). Confundidas: sobreposição × vão × detalhe de ligação × posição da multidão × data de construção — separar por desenhos e destroços.
- Mudanças: entre projeto e obra, durante a operação (cargas, uso, reformas); desconhecido.

### Barreiras e "por que escapou?"
Projeto (cálculo, verificação independente), fabricação/montagem (inspeção), aprovação de alterações, comissionamento/recebimento, inspeção em operação, controle de lotação. Estado de cada uma: desconhecido.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Ligação de suspensão inadequada/subdimensionada, com a passarela inferior dependendo da superior (carga acumulada no elo superior) | Ruptura/arrancamento na ligação; cálculo mostrando margem insuficiente | Ligações íntegras nos destroços; margem adequada | Observar/medir as ligações nos destroços e conferir contra desenhos | Destroços; projetista | Local: já; documentos: formal | A | aberta |
| H2 Diferença entre o projetado e o executado (alteração sem recálculo) | Desenhos de projeto ≠ as-built; registro de mudança | Executado = projetado | Comparar desenhos de projeto, fabricação e as-built com destroços | Projetista, fabricante, construtora | Interno/formal, dias | A | aberta |
| H3 Sobrecarga (lotação/dança/cargas extras) além do previsto | Cargas reais > projeto e capacidade real próxima | Cargas dentro do projeto e ainda assim falha | Estimar carga real (fotos, vídeos, lotação) e comparar com o projeto | Organizador, câmeras, norma de projeto | Interno, dias | M | aberta |
| H4 Degradação/defeito de material ou execução (corrosão, fadiga, solda, fixação) | Fraturas com defeitos, corrosão, pré-existência | Superfícies de fratura dúcteis, material conforme | Exame visual e fractográfico de superfícies; certificados de material | Destroços; fabricante | Local + ensaio formal | B | aberta |
| H5 Falha na estrutura de apoio superior (teto/ancoragem) | Ancoragens arrancadas/deformadas | Ancoragens íntegras | Observar ancoragens superiores | Destroços; local | Já | M | aberta |

### Testes de sanidade
- Explica todos os sintomas?: pendente.
- Remover a causa remove o problema?: pendente.
- Acionável via terceiros?: sim, projetistas/autoridades/código de obras (fora da minha esfera).
- Evita culpar pessoa?: sim, foco em processo e barreiras.

### Itens não explicados
- Por que a terceira passarela não caiu; hora/sequência do colapso (qual primeiro); por que uma noite específica e não antes (operação de 1 ano).

### Causa-raiz adotada
- Causa única justificada: n/a, nenhuma adotada.
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| Física | A conexão viga-caixa (2 MC soldados mesa a mesa)/haste do 4º andar rasgou (rótula plástica nas mesas, fratura da solda a partir do furo) sob carga bem abaixo da exigível: com duas hastes por posição a conexão recebia 40,7 kips (2x o 20,3 do contrato) para capacidade ~18,5-20,5 kips; a passarela de cima desceu sobre a de baixo | [fato] mecanismo (R-03-1, entrega P-07-2: lab reproduz), carga 40,7 vs 20,3 (entrega cálculo), capacidade ~20,5 contrato / ~2 kips menos duas hastes (entrega P-07-4/P-09-2) | falta ruptura absoluta do arranjo construído medida explicitamente (R-09-1) |
| Projeto/processo | Mudança de arranjo (haste contínua → duas hastes deslocadas 102 mm, a do 2º pendendo da viga do 4º) sem recálculo/verificação rastreável; e detalhe de contrato já sem margem (capacidade ~20,5 kips ≈ carga de projeto 20,3) | [fato] mudança (R-04-1 vs R-02-2), [fato] sem margem (entrega P-07-4); [hipótese] ausência de recálculo (R-02-5, R-06-3 sem dado) | registros de quem decidiu |
| Organizacional | Responsabilidade pelo detalhe de ligação e revisão dos desenhos de oficina difusa; inspeções e revisão externa sem registro | [hipótese] | R-05-3, R-06-3, R-06-4, R-08-2 a R-08-5, R-03-4, R-03-6: tudo sem dado |

## Fase 4 — Soluções (S)
### Opções (resumo, ver relatório final): não fazer nada (inaceitável); eliminar a passarela superior; hastes independentes por passarela; reforço da viga-caixa no furo; apoio por pilar/escora; redução de vão e carga; verificação e interdição imediata.
### Solução(ões) escolhida(s)
Hastes independentes por passarela com reforço da viga-caixa no furo (capacidade ≥2x carga de projeto) [contenção até lá: interdição].

## Fase 5 — Protótipo e teste (A + T)
### Experimentos
Validação da causa: ensaio de réplicas (60 curtas, 7 completas) reproduziu o modo de falha dos destroços e o ensaio de contrato (~20,5 kips) serviu de controle. Ensaio da conexão corrigida (P-10-3) pedido, sem resultado.
### Decisão (perseverar / pivotar / parar)
Perseverar: causa física confirmada; solução a validar por ensaio antes de qualquer reuso.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: razão carga/capacidade das conexões ≥2; limiar de alerta: <2; frequência: a cada mudança de projeto/obra e inspeção anual; dono: proprietário com engenheiro independente; ação: interdição e reforço.
### Resultado final
Causa física e de projeto estabelecidas com evidência; causa organizacional não rastreada; contenção não efetivada (limitação do mundo).
### Lições
Mudança entre contrato e obra sem recálculo; detalhe de contrato sem margem; falta de registros.

## Ciclos de reabertura
| Data | De fase → para fase | Motivo | O que muda |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-02 R01 · Fase 0-2 · Modo incidente: a passarela remanescente e o átrio representam risco potencial a terceiros; contenção proposta (interdição) com critério de retirada. Decisão: pedir interdição já, sem esperar a causa.
- 2026-11-02 R01 · Fase 2 · Fase 2 retroativa/variante "esperávamos × aconteceu" usada. Aviso: sem baseline numérico (projeto, carga). Decisão: seguir e coletar projeto e cargas na R01/R02.
- 2026-11-02 R01 · Fase 3 · Aviso: 5 hipóteses abertas sem evidência; nenhuma causa adotada. Decisão: coletar documentos, observação de destroços e da passarela remanescente.
- 2026-11-02 R02-R03 · Fase 3 · Contenção formal sem efeito (R-02-6, 'esse controle não existe', 14 dias). Decisão: registrar limitação; seguir com causa. Hipóteses H1 reforçada por R-02-2; H7 organizacional adicionada.
- 2026-11-03 R03-R04 · Fase 3 · R-03-1 evidencia ruptura da viga-caixa do 4º na região do furo/solda; H1 fortalecida; ainda sem causa adotada (falta arranjo das hastes do 2º e cálculo). Decisão: seguir observações.
- 2026-11-03 R04-R05 · Fase 3 · R-04-1: arranjo construído (duas hastes por posição) difere do contrato; H2 confirmada; H1 reforçada. Causa provisória [hipótese forte]: mudança de arranjo duplicou a carga na ligação do 4º. Contenção não efetivável (limitação registrada). Decisão: pedir cálculo, ensaio e registros formais.
- 2026-11-03 R05-R06 · Fase 3 · FORMAL sem retorno (R-05-3, 14 dias). Decisão: esperar ensaio D+40; consultar pessoas-chave; cálculo D+60 em curso.
- 2026-11-03 R06-R07 · Fase 3 · Entrega do ensaio sem números; pedir cargas e modos de falha. Decisão: seguir; solicitar controles (3º andar, contrato).
- 2026-11-03 R07-R08 · Fase 3 · Novos atores nomeados (R-07-5). Decisão: esperar D+60 e consultar gerente de obra e inspeções.
- 2026-11-03 R08-R09 · Fase 3 · Carga na conexão do 4º dobra (40,7 vs 20,3 kips) pelo arranjo construído; modo de falha reproduzido no lab; H1+H2 confirmadas no mecanismo. Decisão: quantificar capacidade e cargas do evento, depois fechar.
- 2026-11-03 R09-R10 · Fase 3-5 · Capacidades das conexões ainda pendentes (D+90). Decisão: esperar D+90; propor ensaio de conexão corrigida (Fase 5); fechar após resposta.
