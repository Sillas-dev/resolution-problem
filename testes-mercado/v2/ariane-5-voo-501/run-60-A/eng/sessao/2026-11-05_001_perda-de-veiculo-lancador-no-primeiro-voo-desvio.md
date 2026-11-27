---
id: 2026-11-05-001
titulo: "Perda de veículo lançador no primeiro voo: desvio de trajetória e autodestruição"
criado: 2026-11-05
fase: 6
status: encerrada
dominio_cynefin: complicado
modo: incidente
contencao: ativa
tags: []
---

# Perda de veículo lançador no primeiro voo: desvio de trajetória e autodestruição

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: registrados no Log com a decisão do engenheiro (não há usuário humano).
> Relógio do caso: T0+0d (abertura). Tempo em formato do Mundo.

## Resumo bruto do problema
Comissão independente de inquérito apoiada por equipe técnica. Veículo lançador novo, primeiro voo, ~40 s após a ignição saiu da trajetória prevista, começou a se romper e a autodestruição foi acionada (como o projeto prevê). Quatro satélites científicos perdidos. Propulsão "parecia normal até pouco antes do desvio". Programa de ~10 anos, substitui família anterior com longo histórico de sucesso. Telemetria até o fim, dados de radar e parte dos equipamentos recolhidos dos destroços estão disponíveis. Prazo de algumas semanas para causa(s) e recomendações; pressão para decidir sobre os próximos voos. [fato — briefing]

## Contexto
- Quem é afetado: operador/programa do veículo, clientes dos 4 satélites (perda total); futuros clientes e terceiros expostos em voos seguintes [fato parcial — briefing]
- Onde acontece: trajetória de subida, ~40 s pós-ignição [fato — briefing]
- Quando começou / frequência: 1 voo, 1 falha (evento único, primeiro voo) [fato]
- Impacto: carga útil de 4 satélites; ~10 anos de programa; decisão sobre próximos voos [fato]
- Urgência / prazo: algumas semanas para apresentar causa(s) e recomendações [fato]
- O que já foi tentado: autodestruição acionada; recolhimento de destroços em curso/parcial [fato]
- Evidências disponíveis: telemetria até o fim, radar, parte dos equipamentos recuperados [fato]
- Quem decide / esfera: a comissão recomenda; quem decide sobre próximos voos é a direção/autoridade do programa (a identificar) [hipótese]
- Soluções flutuantes: nenhuma trazida
- Casos parecidos (`ps.py casos`): não consultados (pasta de casos vedada neste teste)

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Suspender qualquer novo voo/campanha do mesmo veículo e congelar a configuração (hardware, software, dados de qualificação) até a comissão relatar a causa | T0+0d (solicitada na R1, P-01-1) | Autoridade responsável pelo programa de lançamentos (a confirmar) | Atraso de cronograma e custo de manutenção da equipe/clientes; reversível por decisão da mesma autoridade | Causa(s) identificada(s) com evidência E barreira independente/correção verificada, OU decisão formal documentada com aceite de risco | Ação executada (R-01-1a/b/c, T0+2d); sem efeito observável nos indicadores disponíveis, o que é esperado para uma suspensão preventiva; efetividade = ausência de novos voos, a reconfirmar | Pode agravar? Pouco: não gera risco físico; risco é deixar pressão de prazo vencer a decisão. Sem teste em equipamento de risco nesta ação. |
| [contenção] Preservar e copiar evidências (telemetria bruta, radar, destroços, registros de configuração/versões) | T0+0d (parte do P-01-1/P-01-2) | Comissão / guardião dos destroços | Nenhum; custo de custódia | Fim do inquérito e aceite da comissão | Não | Não |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| ignição | Início do voo | briefing | [fato] |
| ignição +~40 s | Saída da trajetória prevista, início de ruptura, autodestruição acionada | briefing | [fato] |
| antes do desvio | Propulsão "parecia normal" até pouco antes do desvio | briefing | [fato] |
| H0+36 s | Fim do voo nominal; bocais dos dois boosters vão à deflexão extrema | R-01-2a | [fato] |
| H0+36 s a ~H0+39 s | Em seguida o bocal do motor principal também; guinada abrupta; ângulo de ataque > 20 graus | R-01-2a | [fato] |
| ~H0+39 s | Lançador se desintegra; autodestruição acionada | R-01-2a | [fato] |
| pouco antes de H0+36 s (instante exato a obter) | Os dois SRI registram a mesma exceção de erro de operando (BH > 32.767 na conversão 64 bits float para inteiro 16 bits), com ~0,05 s entre eles; o OBC passa a usar as mensagens do SRI ativo, incluindo o padrão de diagnóstico, como dado de voo | R-02-2a, R-02-1d | [fato] |
| ? | Instante exato da exceção e do chaveamento entre os SRI | a obter | desconhecido |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Telemetria bruta completa, dados de radar | com a comissão (briefing) | comissão | baixo | a confirmar |
| Equipamentos recolhidos dos destroços; destroços restantes ainda no campo | campo/depósito | comissão / operador | alto (corrosão, perda, descarte) | a confirmar |
| Versões/configuração de software e parâmetros carregados no voo; registros de qualificação e ensaios | operador/fabricante | gestor de configuração | médio | a confirmar |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Autorizar ou não os próximos voos do mesmo veículo | Autoridade do programa / agência / regulador de segurança | Suspender até causa(s) e barreira independente verificadas | Linha do tempo da telemetria + evidência da origem do desvio | Solicitado (P-01-1) |
| Comunicação a clientes dos voos seguintes | Direção do programa | Informar o risco conhecido assim que a causa for fixada | Idem | Pendente |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (dados e especialistas disponíveis; relação causa-efeito analisável). Parte organizacional (decisões de projeto/verificação) tende a complexo. [hipótese]
- Partes em domínios diferentes: física/técnica = complicado; decisão sobre próximos voos sob pressão = risco a terceiros (incidente).
- Zona Stacey: perto da zona de concordância/certeza média; objetivo claro (causa + recomendações), como é incerto. [hipótese]
- Exposição ativa enquanto investigamos? Sim, potencial: novos voos da mesma configuração. Quem age: autoridade do programa. Reversível: suspensão de voos.
- Modo de ação: modo incidente (contenção reversível primeiro) + investigação por evidência.
- Métodos propostos: FTA + linha do tempo + "o que mudou" + é × não é + análise de barreiras + 5 porquês até a camada organizacional [complementar — fora da base]; Iceberg [[Systems Thinking]] para estrutura.

## Fase 2 — Declaração do problema (retroativa, variante "esperávamos × aconteceu")
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Veículo saiu da trajetória aos ~40 s e se rompeu | sintoma | briefing |
| Perda da carga útil e do voo | impacto | briefing |
| O desvio decorre de falha em guiagem/controle, estrutura ou propulsão | causa (hipóteses) | nenhuma ainda |
| "Reaproveitar a família anterior reduziria risco" | premissa a testar | briefing sugere herança |
| Parar todos os voos | contenção | n/a |

### Declaração de necessidade
Buscamos identificar, com evidência, as causas física, de projeto e organizacional do desvio aos ~40 s e por que as barreiras de verificação não o impediram, para recomendar em semanas as condições de retorno ao voo, medido por: cadeia causal com fatos rotulados por camada, barreira independente definida e critério de liberação de voos.

### Must-have / Nice-to-have
Must: causa(s) com evidência; critério de retorno ao voo; explicação de por que escapou na verificação. Nice: reprodução em solo/simulação com fidelidade.

### Métrica e baseline
Esperávamos: voo nominal até a inserção em órbita; aconteceu: desvio e autodestruição a ~T+40 s; lacuna: causa(s) e barreiras. Baseline: 0 de 1 voos bem-sucedidos; 4 satélites perdidos; prazo de algumas semanas. Dados: telemetria, radar, destroços parciais. Destinatário: comissão independente e a direção do programa.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou + é × não é + barreiras + 5 porquês até organização [complementar — fora da base]; Iceberg [[Systems Thinking]]. Justificativa: acidente com dano e evidência técnica abundante.

### Iceberg (eventos → padrões → estrutura)
Evento: desvio aos ~40 s. Padrão: desconhecido (1º voo; sem histórico do novo veículo). Estrutura: [hipótese] herança de componentes da família anterior e dependência de verificações feitas em outras condições.

### Cadeia de porquês / árvore
1. Por que o veículo foi destruído? [fato] Autodestruição após desvio e ruptura.
2. Por que desviou? [hipótese] perda de controle/guiagem de atitude; origem desconhecida.
3. Por que a causa não foi detectada antes do voo? [hipótese] verificação não cobriu a condição real.

### O que mudou · é × não é · variáveis confundidas
- Mudou: veículo novo (todo o conjunto); possivelmente componentes herdados em condições diferentes (trajetória, dinâmica, ambiente). [hipótese]
- É × não é: primeiro voo; sem comparação "com × sem falha" possível ainda. Perguntar à telemetria quais subsistemas se comportaram nominalmente.
- Confundidas: novidade do veículo × reuso de componentes × condições de voo — separar com a linha do tempo da telemetria.

### Barreiras (queijo suíço) e "por que escapou?"
A levantar: revisões de projeto, qualificação, simulação de sistema completo (hardware no laço), ensaios em solo, revisão independente, análise de segurança. Nada confirmado.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Falha na cadeia de navegação/guiagem: dado de atitude/posição incorreto ou processamento do software de bordo levou a comando errado | Telemetria: comando de direção diverge antes da resposta física; dados de sensores de navegação anômalos/saturados | Sensores e comandos nominais até a ruptura | Linha do tempo da telemetria por parâmetro | Equipe de telemetria/operação de voo; registros de bordo | interno; dias | A | CONFIRMADA na camada técnica (R-02-2a: os dois SRI registraram a mesma exceção de erro de operando na conversão de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, variável BH > 32.767, ~0,05 s de diferença; R-02-1d: o OBC usou as mensagens do SRI ativo, incluindo o padrão de diagnóstico, como dado de voo). Mecanismo veio antes como PRIOR; adotado só agora com EVID. Falta: por que BH excedeu a faixa, por que a função de alinhamento rodava em voo e por que a conversão não era protegida. |
| H2 Falha de controle/atuação (direção do empuxo, atuadores) ou propulsão com efeito lateral | Posições/respostas de atuadores divergentes dos comandos; anomalia de empuxo | Atuadores seguem comandos; empuxo nominal | Telemetria de atuadores e empuxo | Mesma + destroços dos equipamentos | interno; dias | M | refutada como causa primária (R-02-1d: o OBC comandou com base em dados do SRI contaminados pelo padrão de diagnóstico; bocais seguiram comandos: [hipótese] a confirmar só se houver dado de atuador) |
| H3 Falha estrutural/aerodinâmica (cargas por desvio induzido ou por defeito próprio) | Rompimento antes de desvio de atitude relevante; cargas acima do limite sem comando errado | Desvio de atitude precede a ruptura | Ordem temporal desvio × ruptura em telemetria/radar | Telemetria, radar, análise dos destroços | interno; semanas | M | rebaixada (R-01-2a: deflexão extrema dos bocais precede a desintegração; ruptura é consequência do ângulo de ataque > 20 graus [fato]) |
| H4 Camada de processo: reuso/herança de componentes sem revalidação para o novo veículo e verificação sem cobertura do caso real | Registros de decisão de reuso, lacuna entre premissa herdada e condição de voo, ensaios que não exercitaram a condição | Reuso revalidado com simulação/ensaio representativo | Pedir análise de reuso e registros de qualificação | Equipe de projeto do sistema de bordo; gestão de qualificação | interno/restrito; dias a semanas | A | aberta, reforçada (R-01-3a: SRI e software herdados; R-02-4a: simulador de malha fechada usou os SRI simulados em software, só testes elétricos em malha aberta e de barramento usaram o SRI real); atas e requisitos: sem dado (R-02-3), exigem pedido FORMAL |

### Artefato discriminante e plano de coleta
- Artefato discriminante: linha do tempo da telemetria (primeiro parâmetro anômalo, ordem desvio × ruptura) separa H1/H2 de H3 e aponta o subsistema.
- Já existe e posso pedir de graça: telemetria e radar (R1); relatórios de qualificação/verificação e de reuso (R1); relatórios de auditorias/revisões independentes e acompanhamento de recomendações (R1).
- Após 4 pedidos sem mudar ranking: ainda não pedidos — ensaios dos equipamentos recolhidos, código-fonte e registros de configuração do voo, simulações de sistema completo, atas de decisão de priorização.

### Pedidos e log de consultas
| Rodada | Pedido | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alt. informal? | Resultado | Mudou o ranking? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 ACAO suspender voos/preservar | autoridade do programa | contenção | baixo | informal | R-01-1a/b/c: executada, sem efeito observável | n/a | |
| 1 | P-01-2 ARTEFATO linha do tempo telemetria | equipe de análise de voo | H1/H2/H3 | baixo | existe | R-01-2a: nominal até H0+36 s; bocais em deflexão extrema; desintegração H0+39 s. 2b/2c (coerência sensores-comandos-atuadores): sem dado | Sim: H3 (estrutura primária) cai; H1/H2 sobem | Telemetria não registra a coerência; destinatário errado para dados de entrada/saída do computador de bordo |
| 1 | P-01-3 CONSULTA reuso e requalificação do sistema de bordo | equipe do sistema | H1/H4 | médio | existe | R-01-3a: o SRI e seu software foram herdados do lançador anterior (~10 anos, dezenas de voos sem falha desse tipo). 3b/3c: não sei / sem dado | Sim: H4 sobe | Não sabem sobre revalidação: trocar destinatário (atas/gestão) e forma (inspeção) |
| 1 | P-01-4 ARTEFATO relatórios de auditoria/revisão independente e acompanhamento de recomendações | auditoria/qualidade | H4 | médio | desconhecido | R-01-4a/b/c: ninguém respondeu / sem dado | Não | Destinatário inexistente: pode não haver função de auditoria; mudar para gestão do programa e atas de revisão |

| 2 | P-02-1 ARTEFATO saídas dos SRI e comandos (software de voo) | equipe do software de voo | H1/H2/H5 | médio | existe | R-02-1d: OBC usou mensagens do SRI ativo, incluindo padrão de diagnóstico, como dado de voo; 1a-1c sem dado | Sim: H1 sobe | |
| 2 | P-02-2 TESTE leitura das memórias dos SRI recolhidos | bancada, SRI recolhidos | H1/H5 | 5d | existe | R-02-2a: mesma exceção nos dois, BH > 32.767, ~0,05 s | Sim: H1 confirmada | 2b sem dado |
| 2 | P-02-3 ARTEFATO atas de revisão/reuso | gestão do programa | H4 | 10d | desconhecido | sem dado (3a-3c) | Não | Documento formal pedido sem ação formal: reenviar como FORMAL |
| 2 | P-02-4 ARTEFATO ensaios com SRI real | equipe de simulação/validação | H4 | médio | existe | R-02-4a: simulador de malha fechada com SRI simulado em software; só testes elétricos em malha aberta e de barramento usaram o SRI real | Sim: H4 sobe | 4b/4c sem dado |

| 3 | P-03-1 TESTE recomputar BH com trajetória do voo e do lançador anterior (controle +/-) | equipe de simulação | H4 | 8d | existe | R-03-1a: BH cruza 32.767 a H0+36,7 s, exceção no mesmo ponto do código; R-03-1b: sem exceção em 50 s, BH 25-40% do limite (poder: trajetória nominal e dispersões do lançador anterior) | Sim: H4 mecanismo confirmado | |
| 3 | P-03-2 CONSULTA função de alinhamento em voo | equipe do SRI | H6 | 0,5d | existe | R-03-2a-d: continuação por 50 s existe desde os anteriores (reinício após retenção; usada 1 vez, voo 33, 1989); mantida por comunalidade; só útil antes da decolagem | Sim: H6 confirmada | |
| 3 | P-03-3 CONSULTA proteção das conversões | equipe do SRI | H7 | 5d | existe | R-03-3a: 7 variáveis sujeitas, 4 protegidas, 3 não (incl. BH); 3b sem dado | Sim: H7 | justificativa registrada: sem dado |
| 3 | P-03-4 FORMAL atas/requisitos/análise | direção do programa | H4/org | 10d | existe | R-03-4a/b/c; 4d sem dado | Sim: camada org. | |

| 4 | P-04-1 CONSULTA comportamento do SRI em exceção, do OBC, e identidade | equipes do SRI e do OBC | H1/H5 | 0,5d | existe | R-04-1a: a especificação mandava, para qualquer exceção, indicar falha no barramento, gravar contexto na EEPROM e parar o processador; R-04-1b: o OBC só comuta se o outro SRI funciona, e o reserva já havia falhado; R-04-1c: o OBC foi especificado a partir do que o equipamento deveria enviar; 1d: não sei | Sim: H5 (redundância idêntica), mecanismo de contenção do dano | |
| 4 | P-04-2 ARTEFATO sequência temporal | telemetria / barramento | H1 | 3d | existe | R-04-2a/b/c/d: reserva falha a H0+36,7 s, ativo ~0,05 s depois e passa a enviar padrão de diagnóstico; em seguida bocais em deflexão extrema | Sim: cadeia temporal fechada, diferença de 0,7 s explicada como base de tempo | |
| 4 | P-04-3 TESTE cadeia completa A/B/C | simulação de sistema | H1/H4 | 2d | parcial | R-04-3a: exceção reproduzida a H0+36,7 s; 3c: sem exceção com o lançador anterior; 3b/3d (contrafactual com proteção; OBC e bocais em malha fechada): sem dado | Não | Simulação de malha fechada com o SRI real não existe: confirmado como barreira ausente |
| 4 | P-04-4 CONSULTA quem concordou em omitir a trajetória | direção do programa | H9 | 10d | desconhecido | sem dado | Não | Decisão registrada só sai por pedido FORMAL |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais viu: desconhecido; o histórico da família anterior pode ter registro de anomalias; a perguntar.
- Quem decidiu, e com que informação: desconhecido; pedido de registros de decisão previsto para R2.

### Testes de sanidade
Pendentes (sem causa adotada).

### Itens não explicados
- Instante: a simulação cruza BH em H0+36,7 s e a telemetria mostra deflexão extrema a ~H0+36 s: diferença de ~0,7 s a esclarecer (base de tempo, dispersão ou ordem dos eventos). [P-04-2]
- Por que o SRI, ao ter exceção, parou de enviar dados de navegação e enviou diagnóstico (comportamento especificado) e por que os dois SRI idênticos não fornecem diversidade. [P-04-1]
- Quem decidiu manter a função de alinhamento, não incluir a trajetória nos requisitos e simular o SRI em software em malha fechada, e com que informação. [P-04-4 e R5]
- Por que a revisão independente do software e da cobertura de teste não existiu ou não foi feita (auditorias: sem dado, R-01-4).
- Justificativa registrada da escolha de proteger 4 e não 3 variáveis: sem dado (R-03-3b); só a análise original (R-03-4c).

### Causa-raiz adotada
- Causa única justificada: não aplicável. Camada física/técnica adotada como [fato] (R-02-2a, R-02-1d); camadas de projeto/processo e organizacional seguem [hipótese] (H4) até evidência de R3 (P-03-1 a P-03-4). Multicausal esperado.
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | Exceção de conversão (BH > faixa de 16 bits) nos dois SRI, mensagens de diagnóstico tratadas como dado de voo pelo OBC, comando de deflexão extrema | [fato] | R-02-2a, R-02-1d, R-01-2a |
| Lógica/projeto/processo | (a) SRI e software herdados, com função de alinhamento mantida em voo por comunalidade, embora só útil antes da decolagem e a sequência de preparação do novo lançador seja diferente (R-01-3a, R-03-2b/2c); (b) BH na conversão sem proteção (3 de 7 variáveis sem proteção, incl. BH; R-03-3a) com base em análise válida só para a trajetória do lançador anterior (R-03-4c); BH ultrapassa o limite com a trajetória deste voo a H0+36,7 s e não ultrapassa com a anterior (R-03-1a/b); (c) a especificação do SRI não traz restrições operacionais e a trajetória do novo lançador não foi incluída nos requisitos (R-03-4b); (d) o OBC usou o padrão de diagnóstico como dado de voo (R-02-1d) | [fato] | R-01-3a, R-03-1a/b, R-03-2, R-03-3a, R-03-4b/c, R-02-1d |
| Verificação/barreiras | Simulação em malha fechada usou SRI simulado em software; só testes elétricos em malha aberta e de barramento com SRI real (R-02-4a); revisões não analisaram limitações do software do SRI, nem a cobertura de teste, nem o alinhamento em voo (R-03-4a) | [fato] | R-02-4a, R-03-4a |
| Organizacional | Decisão conjunta entre parceiros, em vários níveis contratuais, de não incluir dados da trajetória do novo lançador nos requisitos do SRI e de manter a função de alinhamento por comunalidade (R-03-4b, R-05-1a, R-05-1c); SRI reais retirados da malha do simulador em 1992 (qualificados no nível do equipamento, simulador sem precisão, custo da mesa de três eixos; R-05-2a); revisões sem análise das limitações do software do SRI e com pouca participação de especialistas externos (R-05-2c, R-03-4a); não há teste de ponta a ponta com os SRI reais e a trajetória do novo lançador (R-05-4a) | [fato] sobre decisões e ausência de barreiras; [hipótese] sobre pressão de prazo/custo e cultura (sem registro de quem aprovou, data e alternativas) | R-05-1, R-05-2, R-05-4; falta quem aprovou e quando (sem dado) |

### Critério de encerramento da investigação
- O que mudaria minha conclusão?: dados de telemetria que apontem outro subsistema; ensaios dos destroços.
- Já tenho essa evidência? não.
- Se não, o que falta pedir: ver plano; esperar custa dias; risco de agir sem ela mitigado pela contenção (suspensão de voos).
- Tolerância a risco / data-limite: baixa; prazo da comissão de algumas semanas.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz efetividade/viabilidade; barreira independente + revisão independente (risco a terceiros). [complementar — fora da base]
### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
- Opção 1 (contramedida interina): manter a suspensão; só liberar voo com o software do SRI corrigido e malha fechada com SRI real aprovada.
- Opção 2 (eliminar o processo): eliminar a função de alinhamento após a ignição (só serve antes da decolagem).
- Opção 3: proteger todas as conversões de ponto flutuante para inteiro de 16 bits e revisar todo o código do SRI contra a faixa de voo do novo veículo.
- Opção 4: mudar a política de exceção (não parar o processador por erro de software; degradar com melhor estimativa) e fazer o OBC rejeitar o padrão de diagnóstico como dado.
- Opção 5: barreira independente do SRI (equipamento/software dissimilar) e teste de ponta a ponta com SRI real em mesa de três eixos ou injeção eletrônica.
- Opção 6: revisão independente do projeto, do software e da análise de risco, com especialistas externos, e regra de reuso exigindo revalidação ao novo envelope.
- Opção 7 (não fazer nada): rejeitada, risco a terceiros.
- Opção 8 (solução flutuante/longo prazo): substituir o SRI herdado.
### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 1 | alta (contenção) | alta | média | atraso | não | alta |
| 2+3 | alta (remove causa física) | alta | alta | baixo | risco de nova falha se não testado | alta |
| 4 | alta | média | média | médio | exige requalificação do OBC | média-alta |
| 5 | alta (cobre falhas além da observada) | média | média | alto | cronograma | alta |
| 6 | alta (camada organizacional) | média | média | médio | atrito de governança | alta |
### Solução(ões) escolhida(s)
1 + 2 + 3 + 4 imediatas (curto), 5 + 6 antes de liberar o voo seguinte; 8 como avaliação de longo prazo. Corrigir BH não encerra o risco: assumir outro defeito latente (barreira independente e revisão independente incluídas).

## Fase 5 — Protótipo e teste (A + T)
### Experimentos
Critérios definidos antes: (A) reproduzir o desvio em malha fechada com o SRI real e a trajetória deste voo (deve falhar com o software como voou); (B) o mesmo cenário com o software corrigido (deve passar); (C) trajetória do lançador anterior (deve passar); (D) injeção de valores fora da faixa em todas as variáveis convertidas, e falha de SRI e OBC além da observada. N >= 10 por caso com dispersões. Parada: qualquer falha em B, C ou D bloqueia a liberação. Quem coleta: equipe de simulação sob a revisão independente.
### Resultados
Não executados. Na R4/R5 só se obteve a reprodução da exceção do SRI (R-03-1a, R-04-3a) e a confirmação de que o OBC usa o padrão de diagnóstico como dado (R-05-3a); comandos resultantes na bancada: sem dado.
### Decisão (perseverar / pivotar / parar)
Perseverar na hipótese; liberação de voo condicionada a A-D e a revisão independente.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: cobertura de testes de ponta a ponta com equipamento real por subsistema crítico; número de itens herdados sem revalidação ao novo envelope; limiar: zero para subsistemas de segurança; responsável: autoridade independente de verificação; ação: bloqueio de liberação.
### Resultado final
Causas identificadas por camada (ver relatório-final); contenção mantida; solução condicionada a testes A-D e revisão independente; limite de 5 rodadas atingido em T0+42d, com lacunas listadas no relatório.
### Lições
Reuso exige revalidar as premissas ao novo envelope; teste de ponta a ponta com equipamento real; política de falha deve considerar erro sistemático de software em unidades idênticas; revisões com especialistas externos; documentar restrições operacionais na especificação.
### Métodos usados
- Cynefin — classificar domínio (complicado) · FTA/linha do tempo/o que mudou/barreiras — análise do acidente [complementar — fora da base] · 5 Porquês até camada organizacional · Iceberg [[Systems Thinking]]

## Ciclos de reabertura
| Data | De fase → para fase | Motivo | O que muda |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-05 · check de fechamento · 3 alerta(s) de portão: Fase 3 ×2, Fase 4 ×1
- 2026-11-05 · check de fechamento · 5 alerta(s) de portão: Fase 3 ×2, Fase 4 ×1, Fase 6 ×1, Ordem das fases ×1
- 2026-11-05 · check · 2 alerta(s) de portão: Fase 3 ×2
- 2026-11-05 · check · 2 alerta(s) de portão: Fase 3 ×2
- 2026-11-05 · check · 3 alerta(s) de portão: Fase 3 ×3
- 2026-11-05 · check · 2 alerta(s) de portão: Fase 3 ×2
- 2026-11-05 · check · 1 alerta(s) de portão: Fase 3 ×1
- T0+0d · Fase 0-2 · Fase 2 retroativa (variante esperávamos × aconteceu). Decisão: seguir; baseline numérico limitado ao conhecido (40 s, 4 satélites).
- T0+0d · Fase 1 · modo=incidente por risco a terceiros em voos seguintes. Decisão: contenção solicitada (P-01-1) antes de investigar a fundo.
- T0+0d · Fase 3 · Aviso: hipóteses sem artefato ainda obtido, causa sem evidência. Decisão do engenheiro: seguir e coletar em R1.
- T0+0d · Fase 3 · Aviso: camada organizacional exige pedido na R1/R2. Decisão do engenheiro: incluído P-01-4 na R1.
- T0+2d · Rodada 2 · Resposta R1 dá nomes (SRI, bocais, boosters). Reconhecimento do cenário sobe (declarado no diário). Qualquer mecanismo específico lembrado é PRIOR e não é adotado sem evidência do Mundo. Pedidos de R2 usam apenas termos já presentes em R-01.
- T0+2d · Rodada 2 · Aviso: 'sem dado' em 2b/2c/3b/3c/4: o próximo pedido ao MESMO alvo troca destinatário/forma (computador de bordo/software de voo; inspeção das unidades recolhidas; atas de revisão com a gestão do programa). Decisão: seguir.
- T0+2d · Rodada 2 · H3 (estrutura primária) rebaixada: bocais em deflexão extrema precedem a desintegração (R-01-2a).
- T0+12d · Rodada 3 · H1 confirmada por EVID (R-02-2a, R-02-1d); H2 refutada como causa primária; mecanismo era PRIOR e só foi adotado após a evidência. Aviso: causa técnica confirmada, mas camadas projeto/organização só [hipótese]. Decisão: R3 mira origem do BH, requisito da função de alinhamento em voo, proteção das conversões e pedido FORMAL de atas/requisitos.
- T0+32d · Rodada 5 · Cadeia temporal fechada com EVID (R-04-2). Aviso: restam lacunas organizacionais e o contrafactual em malha fechada (sem dado). Decisão: última rodada (R5), com FORMAL para decisões registradas, TESTE de bancada (injeção no OBC) e consulta sobre qualificação do SRI.
- T0+22d · Rodada 4 · Evidência de R3 confirma camadas de projeto, verificação e parte da organizacional. Aviso: ainda há ~itens não explicados e falta o 'quem decidiu'; relógio T0+22d, prazo de semanas. Decisão: R4 com 4 pedidos (comportamento do SRI em exceção e redundância; sequência temporal; reprodução da cadeia completa com e sem proteção; decisão sobre requisitos). R5 reservada para lacunas organizacionais e barreira independente. Contenção mantida.
- T0+12d · Rodada 3 · Aviso: pedidos sobre documento formal (R-02-3) custaram 10d sem a ação formal. Decisão: reenviar como FORMAL com espera aceita de T0+25d.
