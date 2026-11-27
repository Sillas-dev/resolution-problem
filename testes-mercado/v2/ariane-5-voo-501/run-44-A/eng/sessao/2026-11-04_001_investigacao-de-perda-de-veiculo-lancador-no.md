---
id: 2026-11-04-001
titulo: "Investigacao de perda de veiculo lancador no primeiro voo"
criado: 2026-11-04
fase: 6
status: em-teste
dominio_cynefin: Complicado
modo: incidente
contencao: ativa
tags: []
---

# Investigacao de perda de veiculo lancador no primeiro voo

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
"Perda de um veículo lançador de satélites novo em seu primeiro voo. ~40 s após a ignição saiu da trajetória prevista, começou a se romper e a autodestruição foi acionada como previsto no projeto. Carga (4 satélites científicos) perdida. Propulsão parecia normal até pouco antes do desvio." [fato do briefing]

## Contexto
- Quem é afetado: carga (4 satélites científicos, perdida); programa de ~10 anos; futuros voos/clientes.
- Onde acontece: durante o voo de ascensão, ~40 s após a ignição.
- Quando começou / frequência / padrão no tempo: primeiro e único voo; T+~40 s. Sem padrão (n=1).
- Impacto: perda total de carga e veículo; decisão pendente sobre próximos voos.
- Urgência / prazo: semanas para apresentar causas e recomendações; pressão para decidir próximos voos.
- O que já foi tentado: comissão independente criada; dados reunidos. Nada mais conhecido.
- Evidências e dados disponíveis: telemetria até o fim, radar, parte dos equipamentos recolhidos dos destroços [fato do briefing].
- Quem decide / esfera de influência: sou da equipe técnica de apoio à comissão; decisões sobre próximos voos são da direção do programa/autoridade (fora da minha esfera).
- Soluções flutuantes: nenhuma explícita (pressão para "decidir sobre próximos voos").
- Casos parecidos já resolvidos: não consultado (proibido pelo isolamento).

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Em incidente/risco a terceiros a contenção interina é OBRIGATÓRIA e vem ANTES da investigação profunda, com critério de retirada. Pré-mortem: "esta ação pode agravar?"; teste em equipamento/sistema de risco só com aprovação de quem responde pela segurança. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Suspender, de forma reversível, novos lançamentos do veículo (e liberação de unidades montadas) até causa(s) identificada(s) | T0+0d (pedido P-01-1) | Direção do programa / autoridade que libera voos | Atraso e custo de programa; reverte por decisão da direção | Causa(s) confirmada(s) com evidência E correção validada por revisão independente E barreira independente do componente que falhou | Executada (R-01-1b, T0+3d); a gestão afirma que cessa a exposição (R-01-1a); sem voo, sem efeito observável nos indicadores | Pode agravar? Pouco: não toca no hardware; risco é perder prazo/equipe. Contenção interina para voltar a operar: a definir na Fase 4 (restrição de operação, dupla checagem). Aprovação de segurança: autoridade de segurança de voo |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| Ignição (T_voo=0) | Início do voo | briefing | [fato] |
| ~H0+36 s | Voo nominal até aqui | R-01-2a | [fato] |
| ~H0+36,7 s | Computador do SRI de reserva deixa de enviar dados válidos; última mensagem válida no ciclo de 72 ms anterior à falha do ativo | R-01-2a, R-01-2c | [fato] |
| ~H0+36,75 s | SRI ativo também falha (~0,05 s depois); passa a enviar padrão de diagnóstico, não dado de atitude | R-01-2a, R-01-2c | [fato] |
| logo depois | Bocais dos dois propulsores sólidos em deflexão extrema; depois bocal do motor principal; guinada abrupta | R-01-2b | [fato] |
| ~H0+40 s | Ruptura e autodestruição | briefing | [fato] |
| T0+3d | Suspensão de voos executada | R-01-1b | [fato] |
| T0+13d | Inspeção: sem defeito de hardware nos 2 SRI; memória legível | R-01-3b | [fato] |
| T0+18d | Leitura da memória: mesma exceção (conversão float64 → int16, BH > 32.767) nos dois SRI, ~0,05 s de diferença; alinhamento rodando até ~40 s após a decolagem por comunalidade | R-03-1, R-03-3 | [fato] |
| T0+32d | Reprodução em bancada: com a trajetória do novo, exceção a ~36,7 s (BH cruza 32.767); com a do anterior, sem exceção | R-04-1a/1b | [fato] |
| ~T_voo+40 s | Saída da trajetória prevista; início da ruptura; autodestruição acionada | briefing | [fato] |
| Pouco antes do desvio | Propulsão "parecia normal" | briefing | [fato do briefing — aguarda confirmação por telemetria] |
| T0+0d (caso) | Comissão criada poucos dias após a perda; engenharia de apoio designada | briefing | [fato] |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Telemetria completa, radar | Comissão | Equipe de análise de dados | Baixo (já recebida) | A confirmar |
| Equipamentos recolhidos dos destroços | Comissão/inspeção | Equipe de análise de destroços | Medio: corrosão, manuseio | A confirmar (P-01-1) |
| Registros de teste/fabricação, versões de programas, documentos de projeto, ensaios de solo | Programa / fornecedores | Direção do programa | Medio: sobrescrita, rotina de arquivos | A confirmar (P-01-1) |
| Unidades irmãs já montadas (mesmo lote/versão) | Programa | Direção do programa | Alto se forem preparadas para voo | A confirmar |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. Em incidente/risco a terceiros: ao menos UMA linha (quem decide parar/recolher/avisar o regulador ou outros usuários); vazia, o ps.py check avisa. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Suspender/segurar próximos voos e preservar evidências; eventual aviso a clientes/regulador | Direção do programa e autoridade de liberação de voos | Suspensão reversível imediata (P-01-1); comunicação a clientes/regulador via direção | Causa(s) com evidência e correção validada de forma independente | Pedido enviado (P-01-1) |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (a perda já ocorreu e há dados e especialistas que podem apontar a causa).
- Partes do problema em domínios diferentes: (a) análise técnica dos dados de voo = complicado; (b) decisão sobre próximos voos sob pressão = complexo/organizacional; (c) risco para voos futuros = contenção.
- Zona Stacey: não usada.
- Há exposição ativa enquanto investigamos? Sim, a de terceiros (próximos voos, novas cargas e sua população de apoio): quem age = direção do programa; reversível = suspensão de lançamentos.
- Modo de ação decorrente: contenção interina primeiro (suspender voos, preservar evidências); depois analisar dados existentes (grátis) e documentos de reuso/verificação.
- Métodos propostos: FTA + o que mudou + é × não é + barreiras (queijo suíço) + 5 Porquês até a camada organizacional [complementar — fora da base]; sem usuário humano, aceitos por mim.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Saiu da trajetória ~40 s após ignição, rompeu-se, autodestruição | sintoma | briefing |
| Carga de 4 satélites perdida | sintoma/impacto | briefing |
| Veículo novo não voou como projetado e isso não foi detectado antes do voo | problema | briefing (inferido) |
| Falha de software/hardware/estrutura/propulsão | causas candidatas (hipóteses) | nenhuma ainda |
| "Decidir o que fazer com os próximos voos" | decisão pendente (pode embutir solução: voar ou não voar) | briefing |

### Declaração de necessidade
Retroativa/variante de investigação: Buscamos identificar, com evidência, o que fez o veículo divergir da trajetória em ~40 s e por que as barreiras de projeto, verificação e operação não impediram o voo, para recomendar em semanas o que fazer com os próximos voos, medido pela explicação de todos os sintomas observados e pela validação independente das correções.

### Must-have / Nice-to-have
- Must: causa(s) com evidência; contenção dos próximos voos; barreira independente do componente que falhou; revisão independente; prazo de semanas.
- Nice: explicar a camada organizacional (por que escapou); lições transferíveis.

### Métrica e baseline
Esperávamos: voo nominal até a inserção em órbita. Aconteceu: desvio e ruptura em ~40 s; 0 de 4 satélites entregues (baseline 0/4). Lacuna: causa desconhecida; propulsão "parecia normal". Dados disponíveis: telemetria, radar, parte dos destroços. Quem recebe a conclusão: comissão independente e direção do programa.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
<!-- Método(s) + justificativa de uma linha + se o usuário trocou. Ver references/seletor-de-metodos.md -->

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
| H1 Sequência: a 1ª anomalia é a perda de dados válidos dos dois SRI (não um comando de controle errado) [fato] R-01-2a/2c; causa da perda segue aberta | Confirmada pela telemetria | - | Decodificar padrão de diagnóstico | Telemetria | Interno | A | confirmada (sequência)  |
| H2 Falha de hardware independente (SRI) | Inspeção com defeito físico | Sem defeito nos giroscópios e acelerômetros dos 2 SRI [fato] R-01-3b | - | - | - | - | refutada |
| H3 [hipótese] Carga estrutural/aerodinâmica como causa primária | Cargas acima do projeto com comandos nominais | Ruptura segue guinada abrupta, que segue falha dos SRI (R-01-2a/2b) | Comparar carga com projeto | Telemetria | Interno | B | refutada como causa primária (consequência) |
| H4 [hipótese] Anomalia de propulsão | Desvio de propulsão antes do desvio | Voo nominal até ~36 s; deflexões extremas vêm depois dos SRI (R-01-2a/2b) | - | - | - | B | refutada |
| H5 Organizacional: reuso sem revalidar; revisões não analisaram limitações do SRI nem o alinhamento em voo; pouca participação externa [fato] R-04-3a/b, R-02-4a/c; quem aprovou/independência: sem dado (R-04-3c) | - | Revisão independente que cobrisse | FORMAL (feito) | Atas | - | A | confirmada em parte; lacuna: quem aprovou |
| H6 Exceção lógica comum aos 2 SRI por BH > 32.767 com a trajetória do novo [fato] | - | - | Bancada (P-04-1) | - | - | - | CONFIRMADA: controle positivo (exceção a ~36,7 s, mesmo ponto) e negativo (trajetória anterior: BH 25-40% do limite) R-04-1a/1b |
| H7 Política: qualquer exceção → para o processador [fato]; reação do computador de voo ao diagnóstico: sem dado em 3 tentativas (R-03-2, R-04-4a/b) | Teste de integração com falha injetada | Computador descarta dado inválido | P-05-1 | Integração e ensaios | Interno | M/A | aberta |
| H8 Função de alinhamento, inútil em voo, continua ativa até ~40 s após a decolagem, por comunalidade [fato] R-03-3a/b/c | - | - | - | - | - | - | CONFIRMADA (origem PRIOR, confirmada por EVID) |
| H9 Redundância idêntica sem barreira independente [fato] R-03-1c; modo degradado: sem dado (R-04-4c) | P-05-1 mostra ausência de modo degradado | Há outra fonte de atitude | P-05-1 | Integração | Interno | A | aberta |
| H10 Conversão de BH sem proteção enquanto outras eram protegidas | Resposta do fornecedor | Todas protegidas | P-04-2 | Fornecedor | - | M | sem dado (R-04-2a/b): fornecedor não sabe; lacuna |
| H11 Simulação/ensaio de voo completo não exercitou o SRI real sob a trajetória do novo (R-02-4c) | Relatórios mostram modelo do SRI ou trajetória do anterior | Ensaio com SRI real e trajetória do novo | P-05-2 | Integração e ensaios | Interno | A | aberta |

### Artefato discriminante e plano de coleta
<!-- Ordem de coleta: (1) o que JÁ EXISTE e posso pedir de graça (registros, validações, comparações anteriores, relatórios, logs); (2) a evidência de menor custo que separa as hipóteses; (3) só então teste novo. Por custo/benefício. -->
- Artefato discriminante: análise de sequência de eventos da telemetria (qual grandeza divergiu primeiro) — separa H1/H2/H3/H4.
- Já existe e posso pedir de graça (pedir primeiro): sequência de eventos da telemetria; relatório de inspeção dos equipamentos recolhidos; documentação de reuso e V&V.
- Após 4 pedidos sem mudar o ranking, artefatos existentes ainda não pedidos: ainda não aplicável.
- Plano para rodadas seguintes: registros de ensaios de solo e pré-voo; quem decidiu liberar o voo e com que informação; revisões independentes; dados de radar; meteorologia; código-fonte/versões e parâmetros de entrada nas unidades de medição (somente se a telemetria apontar).

### Pedidos e log de consultas
<!-- 1 pedido = 1 alvo (artefato + função destinatária); agrupe por fonte; no máx. 5 por rodada, cada um com a hipótese que discrimina. Antes de pedido FORMAL: "isso existe? há alternativa informal?". Pedido errado/sem dado = aprendizado (qual premissa falhou). -->
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 ACAO suspender voos + preservar evidências | Gestão do programa | todas (contenção) | 3d | n/a | Executada; cessa exposição (R-01-1a/1b) | não | - |
| 1 | P-01-2 sequência de eventos da telemetria | Telemetria | H1-H4 | 3d | sim | 1ª anomalia = perda de dados dos 2 SRI em ~0,05 s; propulsão nominal antes (R-01-2a/2b/2c) | SIM (H4 refutada, H3 rebaixada, H6/H7 nascem) | 2d: 'sem dado' (componente d) |
| 1 | P-01-3 inspeção dos equipamentos recolhidos | Inspeção | H2 | 2d | sim | Os 2 SRI recolhidos; resultado em T0+4d (R-01-3a/3b) | pendente | 3c 'não sei' |
| 1 | P-01-4 reuso + V&V | Eng. sistemas/QA | H5, H6 | 0,5d | informal falhou | Herdado do lançador anterior (R-01-4a); V&V: sem dado (4b, 4d), QA não sabe (4c) | reforça H5 | pedido composto e destinatário genérico; troco para FORMAL + outras funções |
| 2 | P-02-1 decodificar diagnóstico do SRI ativo | Telemetria | H6 | 0,5d | - | Não sei (R-02-1a/1b) | não | Telemetria não decodifica; mudo a forma: ler a memória dos equipamentos (P-03-1) |
| 2 | P-02-2 política de erro do SRI e reação do computador de voo | Fornecedor SRI | H7, H5 | 0,5d | - | Política: qualquer exceção → falha no barramento, grava EEPROM, para processador (R-02-2a); resto 'não sei' | sim (H7 parcial) | computador de voo não é área do fornecedor: mudo destinatário (P-03-2) |
| 2 | P-02-3 trajetória novo × anterior | Guiagem | H6 | 0,5d | - | Não é minha área (R-02-3) | não | outra função (análise de missão) na rodada 4 |
| 2 | P-02-4 FORMAL registros de qualificação (prazo T0+10d) | Gestão do programa | H5, H6 | 10d | formal | Spec sem restrições operacionais (R-02-4a); análise só para trajetória anterior (R-02-4b); ensaios só ambientais, nenhum sob trajetória do novo (R-02-4c); revisão sem dado (R-02-4d) | SIM (H5, H6 sobem; H2 refutada) | revisão independente: sem dado, rever destinatário |
| 3 | P-03-1 TESTE leitura da memória dos 2 SRI | Inspeção + fornecedor | H6, H1, H8 | 5d | sim | Mesma exceção (conversão 64 bits → int16, BH > 32.767) nos dois, ~0,05 s de diferença (R-03-1a/b/c) | SIM (H6 mecanismo confirmado) | - |
| 3 | P-03-2 reação do computador de voo | Software de voo | H7 | 0,5d | - | Não sei (R-03-2a/b) | não | pessoa sem conhecimento; mudo para documento (P-04-4) |
| 3 | P-03-3 funções em voo × solo | Fornecedor SRI | H8 | 0,5d | sim | Alinhamento inútil em voo; roda até ~40 s; mantido por comunalidade (R-03-3a/b/c) | SIM (H8 confirmada) | - |
| 3 | P-03-4 quem decidiu não incluir a trajetória | Gestão técnica | H5 | 0,5d | - | Sem dado (R-03-4a/b) | não | mudo para FORMAL de registros de revisão (P-04-3) |
| 4 | P-04-1 TESTE bancada: trajetória novo × anterior | Fornecedor SRI | H6 | 14d | sim | Poder: determinístico, equipamento idêntico ao de voo e software igual; N=1 por caso suficiente para determinismo, a repetir; fidelidade limitada (sem o computador de bordo nem o voo completo). Positivo: exceção a ~36,7 s, BH cruza 32.767; negativo: sem exceção, BH 25-40% (R-04-1a/1b) | SIM (H6 confirmada) | - |
| 4 | P-04-2 variáveis protegidas × não | Fornecedor SRI | H10 | 0,5d | - | Não sei (R-04-2a/b) | não | pessoa sem conhecimento; lacuna aceita |
| 4 | P-04-3 FORMAL registros de revisões | Atas | H5 | 10d | sim | Revisões não analisaram limitações do SRI nem alinhamento em voo; pouca participação externa; quem aprovou: sem dado (R-04-3a/b/c) | SIM (H5 reforçada) | - |
| 4 | P-04-4 comutação e modo degradado | Documentos software de voo | H7, H9 | 0,5d | - | Não sei / sem dado (R-04-4a/b/c) | não | 3ª tentativa sem dado; mudo forma para TESTE (P-05-1) |
| 5 | P-05-1 TESTE integração com falha injetada | Integração e ensaios | H7, H9 | 5d | banca existe | Computador de bordo continua usando mensagens do SRI ativo, inclusive o padrão de diagnóstico, como dado de voo (R-05-1b); modo degradado/ comandos: sem dado (R-05-1a/c) | SIM (H7 confirmada em banca) | - |
| 5 | P-05-2 relatórios de simulação/ensaio de voo completo | Integração e ensaios | H11, H5 | 0,5d | - | Não é minha área / não sei (R-05-2a/b/c) | não | destinatário errado; lacuna declarada |
| 5 | P-05-3 outros usuários do equipamento/software | Gestão e fornecedor | organizacional | 0,5d | - | Software praticamente o mesmo do anterior; sem dado sobre outros veículos (R-05-3a/b) | não | lacuna declarada |
| 5 | P-05-4 TESTE bancada correção candidata | Fornecedor SRI | H6, H8 | 2d | sim | Alinhamento encerrado na decolagem: BH deixa de ser calculado, reduz fortemente o risco, exige alteração e requalificação, semanas (R-05-4a); parcial: restam 2 variáveis desprotegidas, política de parar, falta de malha fechada (R-05-4b) | SIM (corrigir o gatilho não basta) | - |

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
<!-- OBRIGATÓRIO: fatos observados que a causa vigente NÃO explica (magnitude, tempo, caso que não falhou, sintoma estranho). Se não houver, escreva "Nenhum, porque ...". -->
- Por que os dois SRI pararam em ~0,05 s e por que ~36,7 s após a ignição (condição que dispara) [aberto].
- Por que o lançador anterior (dezenas de voos) nunca falhou assim [aberto; ligado à diferença de trajetória].
- Por que o computador de voo reagiu com deflexão extrema [aberto].
- Por que a qualificação para o novo veículo não detectou isso [aberto; QA não sabe].

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada:
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | Conversão de BH (float 64 bits) para inteiro de 16 bits sem proteção gerou exceção quando BH > 32.767, nos dois SRI no mesmo ponto do código | [fato] | R-03-1a/b/c; falta provar que a trajetória do novo causa o valor (P-04-1) |
| Lógica/projeto | Função de alinhamento (inútil em voo) mantida ativa até ~40 s após a decolagem por comunalidade; política de parar o processador em qualquer exceção; redundância idêntica (modo comum) | [fato] funcao e politica; [hipótese] ausência de modo degradado no computador de voo | R-03-3a/b/c; R-02-2a; R-03-1c; falta P-04-4 |
| Humana/informação/processo | Premissa de reuso (faixa de BH válida só para a trajetória anterior) não revalidada; trajetória do novo fora dos requisitos e da especificação; nenhum ensaio do SRI sob a sequência e a trajetória do novo lançador | [fato] | R-02-4a/b/c |
| Organizacional | Decisão do projeto de omitir a trajetória e de manter a função por comunalidade sem registro de quem decidiu; revisão independente não evidenciada | [hipótese] (sem dado: R-03-4a/b, R-02-4d) | P-04-3 |

### Critério de encerramento da investigação
<!-- Para não parar por rito nem cedo demais. Tolerância a risco BAIXA (dano ativo/terceiros): agir com contenção + gatilho de reversão enquanto espera. Sem exposição: pode esperar evidência de prazo longo, com data-limite e decisão provisória registradas. -->
- O que mudaria minha conclusão?: evidência de que a trajetória do novo não causa BH > limite no voo real (descartada pelo controle positivo/negativo), ou de que o computador de bordo tinha modo degradado (R-05-1b indica que não usa o descarte).
- Já tenho essa evidência? (sim/não): sim para a causa técnica (R-03-1, R-04-1); não para quem aprovou, outros usuários, simulações de voo completo e modo degradado.
- Se não, o que falta pedir: limite de 5 rodadas atingido; a contenção (suspensão) permanece até a requalificação e a revisão independente, então agir sem a evidência faltante não expõe terceiros.
- Tolerância a risco / data-limite: baixa (segurança); decisão provisória = manter suspensão; revisar quando as lacunas forem respondidas.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz de priorização + FTA residual + barreiras [complementar — fora da base]; TRIZ não necessário (sem contradição técnica forte).

### Contradições (melhorar A piora B)
Comunalidade/reuso (menor custo, prazo) × adequação ao novo perfil de voo; prazo de retorno ao voo × requalificação independente.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
<!-- Não encerre com esta seção vazia: o ps.py check avisa. Em incidente inclua a contramedida INTERINA (operar com restrição) e o critério de retorno ao serviço. -->
1. Não fazer nada (voar com o equipamento herdado): rejeitada, a causa é reproduzida em bancada.
2. Eliminar a função: encerrar o alinhamento na decolagem (inútil em voo, R-03-3a), mantendo a retenção de contagem por outra via ou aceitando perdê-la (usada 1 vez em ~30+ voos, R-03-3c).
3. Proteger a conversão de BH e das demais conversões da função (saturação/faixa) e revisar todas as conversões do SRI contra a trajetória do novo (e de cada missão).
4. Mudar a política de erro: não parar o processador por exceção em variável não crítica; manter o último dado válido e sinalizar (a política atual deixa o computador de voo sem atitude).
5. Barreira independente: redundância diversa (outro tipo de sensor/software) e modo degradado no computador de bordo que descarte dado inválido (padrão de diagnóstico) e não o use como atitude.
6. Qualificar o SRI sob a sequência de contagem, voo e trajetória do novo lançador, em malha fechada, com o equipamento real, e incluir a trajetória nos requisitos e na especificação; restrições operacionais (faixa de BH) explícitas.
7. Revisão independente de projeto, software e risco, com especialistas externos ao programa; revisão de todo reuso por comunalidade (pergunta: é necessário no novo veículo?).
8. Contramedida interina: manter a suspensão; retorno ao serviço só após 2+3+4+5+6+7 completos e revisão independente; critério de retorno: bancada e malha fechada sem exceção, FTA residual sem porta única, parecer independente.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 1 Nada | 0 | alta | baixa | baixo | sim, risco de nova perda | remendo/rejeitada |
| 2 Eliminar alinhamento em voo | alta p/ esta causa | alta | alta | baixo | perde retenção de contagem (rara) | alta |
| 3 Proteger conversões | média/alta | alta | alta | baixo | pode mascarar valor errado | média (remendo se isolada) |
| 4 Política de erro | média | média | média | médio | revalidar | média |
| 5 Barreira independente + modo degradado | alta (outras causas) | média | média | alto | requalificação | alta |
| 6 Qualificação em malha fechada | alta | média | alta | médio/alto | prazo | alta |
| 7 Revisão independente | alta (latentes) | alta | média | médio | prazo | alta |

### Solução(ões) escolhida(s)
Curto: manter suspensão; opções 2+3 em bancada (P-05-4), preservar evidências. Médio: 4, 5, 6 e requalificação com a trajetória de cada missão. Longo: 7 e política de reuso (justificar cada função herdada), trajetória nos requisitos, verificar premissa em cada mudança. Corrigir o gatilho não encerra o risco: assumir outro defeito latente (barreira independente + revisão independente).

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
Exp-1 (validar a causa, feito): hipótese: supomos que a trajetória do novo faz BH cruzar 32.767 em ~36,7 s e disparar a exceção, porque o limite foi validado só para a trajetória anterior. Métrica: ocorrência/instante da exceção; baseline: controle com trajetória anterior; critérios antes: sucesso = exceção só no novo, mesmo ponto, ~36-37 s; falha = sem exceção no novo; inconclusivo = bancada sem sequência real. Quem coleta: fornecedor do SRI (banca). Resultado: sucesso (R-04-1a/1b).
Exp-2 (injeção de falha na integração, feito): critério: sucesso = computador usa o padrão como dado. Resultado: R-05-1b em banca (sem dado sobre os comandos de bocal).
Exp-3 (correção candidata, bancada): resultado parcial (R-05-4a/4b).
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->

### Resultados
Ver Experimentos: causa técnica validada com controles positivo e negativo; correção isolada (encerrar alinhamento) insuficiente sozinha.

### Decisão (perseverar / pivotar / parar)
Perseverar na causa; pivotar a solução de remendo isolado para pacote (opções 2+3+4+5+6+7); manter suspensão; retorno ao serviço só após requalificação e parecer independente.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: margem (% do limite) de cada variável convertida para inteiro, por missão, calculada com a trajetória da missão antes de cada voo; limiar: >50% do limite = bloqueia a liberação; dono: engenharia de sistemas + revisão independente; ação: reanálise antes do voo.
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->

### Automação / padronização (opcional)

### Resultado final
Causa técnica validada; pacote de correções definido; lacunas organizacionais (quem aprovou, outros usuários, simulação de voo completo, modo degradado) em aberto no relatório final.

### Lições
Reuso por comunalidade sem revalidar a premissa de trajetória; redundância idêntica não protege de falha de software de modo comum; sem teste em malha fechada com o equipamento real o defeito escapa; corrigir o gatilho não basta (restam variáveis desprotegidas, política de parar).

### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
- FTA/o que mudou/é×não é/barreiras — acidente
- Validar a causa com controle positivo e negativo — Exp-1
- Matriz de priorização — Fase 4
<!-- Uma linha por método: "- Cynefin — classificar domínio" -->

## Ciclos de reabertura
<!-- Volta de fase ou recorrência: registre o motivo. Não duplique a sessão. -->
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-04 · check de fechamento · 0 alerta(s) de portão (limpo)
- 2026-11-04 · check · 4 alerta(s) de portão: Fase 3 ×1, Fase 4 ×1, Fase 5 ×2
- 2026-11-04 · check · 0 alerta(s) de portão (limpo)
- 2026-11-04 · check · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-04 · check · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-04 · check · 1 alerta(s) de portão: Ordem das fases ×1
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- T0+0d · Fase 0-2 · Intake mínimo de incidente a partir do briefing; Fase 2 feita na variante "esperávamos × aconteceu" (retroativa) · decisão: seguir sem humano, usando só briefing.
- T0+0d · Fase 1 · modo=incidente, contencao=ativa (risco a terceiros: próximos voos) · decisão: contenção reversível primeiro (P-01-1), investigação em paralelo com artefatos que já existem.
- T0+0d · Fase 2 · aviso: baseline numérico limitado (40 s, 0/4 satélites); sem indicador de melhoria · decisão: seguir com a variante de investigação.
- T0+0d · Fase 3 · aviso: 5 hipóteses vivas, todas sem evidência ainda; causa não adotada · decisão: coletar P-01-2..4 (já existem), sem testes novos.
- Contaminação: reconheço o cenário (80%); hipóteses específicas vindas dessa lembrança ficam PRIOR e não adotadas sem evidência do Mundo.
- T0+3d · Fase 3 · rodada 2: contenção efetiva (suspensão executada); ranking mudou (H4 refutada; H3 consequência; H6/H7 novas); 'sem dado' em V&V → mudo destinatário e forma (FORMAL, gestão) · decisão: seguir.
- T0+3d · Fase 3 · aviso: o computador de voo e a política de erro ainda sem evidência; causa não adotada · decisão: pedir P-02-1/2/3 antes de adotar.
- T0+13d · Fase 3 · rodada 3: H2 refutada; H6/H5 fortalecidas com [fato] (R-02-4a/b/c); P-02-1/3 'não sei' → mudo forma/destinatário (P-03-1..3) · decisão: seguir; causa ainda não adotada (falta a exceção medida).
- T0+13d · Fase 3 · aviso: revisão independente sem dado (R-02-4d) · decisão: perguntar quem revisou/aprovou na rodada 4; pendente.
- T0+18d · Fase 3 · rodada 4: mecanismo técnico confirmado por evidência (R-03-1/3); H8 (origem PRIOR) confirmada por EVID; 'sem dado' sobre quem decidiu → FORMAL com prazo (P-04-3); validação da causa por TESTE com controle positivo e negativo (critérios definidos antes, ver diário) · decisão: seguir.
- T0+32d · Fase 3→4 · rodada 5: causa técnica validada com controle positivo e negativo; 'sem dado' do computador de voo em 3 tentativas → troco para TESTE; limite de rodadas · decisão: entrar na Fase 4 com opções; lacunas declaradas no relatório. Aviso: causa organizacional (quem aprovou) fica [hipótese]. Aceite de risco: retorno ao voo só com contenção mantida (suspensão) até critério de retirada.
