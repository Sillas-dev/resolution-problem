# Simulação cega — Mars Climate Orbiter (fase 2)

> Estrutura: (a) sessão completa no formato templates/sessao.md · (b) transcrição resumida ferramenta↔engenheiro · (c) Contaminação · (d) Observações sobre a ferramenta.
> Sessão gerada com `ps.py new` (id 2026-11-02-003) e movida de `sessoes/` para esta pasta.

# (a) Sessão

---
id: 2026-11-02-003
titulo: "Perda de sinal da MCO na inserção em órbita de Marte"
criado: 2026-11-02
fase: 6
status: em-teste
dominio_cynefin: complicado
tags: [simulacao, mco]
---

# Perda de sinal da MCO na inserção em órbita de Marte

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> Convenção desta simulação: "(orac. X#)" indica o fato do oráculo que sustenta a afirmação (metadado do teste cego; não faz parte do template).
> Datas do cenário: início da sessão em 23/set/1999 ~16:00 UTC; fim em ~30/out/1999.

## Resumo bruto do problema
"A Mars Climate Orbiter perdeu o sinal às 09:04:52 UTC de hoje, durante a queima de inserção em órbita de Marte, 49 s antes da ocultação prevista. Quando devia reaparecer, uns 21 min depois, nada. Telemetria estava nominal até o último instante. Na coletiva, a equipe disse que, revendo as últimas 6-8 h de dados de navegação, a altitude de aproximação parece ter sido bem mais baixa (~60 km) que os ~150 km que a gente divulgava. Preciso entender o porquê." (orac. A1-A4, A6)

## Contexto
- Quem é afetado: projeto MCO (perdida); MSOP inteiro (MGS, MCO, MPL são operadas pela mesma equipe); MPL chega a Marte em 3/dez/1999 e a MCO seria seu relé principal (a MGS pode assumir) (orac. E1, G9).
- Onde acontece: inserção em órbita de Marte; sinal perdido na ocultação; cadeia de navegação (JPL, Califórnia) e operações de nave (LMA, Denver).
- Quando começou / padrão: evento único em 23/set 09:04:52 UTC; reaquisição "exaustiva" segue até 25/set sem sucesso (orac. A2, A5). Padrão no tempo: ainda desconhecido (a investigar).
- Impacto: perda da nave (valor financeiro: não sei / sem dado no material à mão); risco potencial de repetição no MPL em ~10 semanas.
- Urgência / prazo: MPL chega em 3/dez/1999; manobras do MPL antes disso. Dados serão "impoundados" em 24/set (orac. H2).
- O que já foi tentado: reaquisição de sinal na janela de saída da ocultação e até 25/set — sem sucesso; revisão das últimas 6-8 h de dados de nav e voo (orac. A5, A6).
- Evidências e dados disponíveis: telemetria de bordo até o LOS (nominal, sem alarmes); sinal de portadora DSN; soluções de OD (a consultar); nenhum dado da nave após 09:04:52 (orac. A4, A9).
- Quem decide / esfera de influência: o usuário é engenheiro da equipe técnica de apuração (JPL/MSOP): pode consultar telemetria, resultados de navegação, documentos e pessoas; não decide sobre manobras do MPL (gerência do MSOP decide).
- Soluções flutuantes: "suspender as manobras do MPL até entendermos o que houve" (trazida pelo engenheiro na Fase 0; ver Fase 4).
- Casos parecidos já resolvidos (`ps.py casos`): nenhum registrado (base vazia).

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral): **Complicado** [hipótese de trabalho] — há dados de telemetria/navegação e especialistas capazes de apontar a causa com informação suficiente; nada está colapsando agora na MCO (perdida).
- Partes do problema em domínios diferentes:
  1. Causa técnica da perda da MCO — Complicado (análise de dados e especialistas).
  2. Falhas organizacionais que deixaram a causa passar (por que não foi detectada/corrigida) — tende a **Complexo** [hipótese]; tratar com análise de estrutura (Iceberg) e entrevistas, sem prometer causa única.
  3. Risco de repetição no MPL (prazo 3/dez) — Complicado com urgência (verificação direta possível).
- Zona Stacey: não usada (draft; dispensável).
- Modo de ação decorrente: Perceber → Analisar → Responder, com cuidado para não virar paralisia de análise (prazo do MPL). Não é Caótico: nenhuma ação de estabilização imediata foi identificada pela skill; a contenção do MPL entra como solução flutuante e será tratada na Fase 4 (ver Log).
- Métodos propostos para o percurso (e o que o usuário aceitou): Fase 2 — Problem Definition Process [[Problem Definition Process]]; Fase 3 — FTA simples [complementar — fora da base] (combinações E/OU) + 5 Porquês com evidência [[Problem and Solution Trees]]/[[Lean Startup]] + Iceberg para a parte organizacional [[Systems Thinking]]; Ishikawa 6M [complementar — fora da base] apenas no ramo "estimativa de trajetória errada"; Fase 4 — ERRC [[Estratégia do Oceano Azul]] + matriz de priorização [[Problem and Solution Trees]]; Fase 5 — verificação/piloto reversível (domínio Complicado) [[Cynefin Framework]]. Engenheiro **aceitou**.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Último sinal 09:04:52 UTC, 49 s antes da ocultação prevista; nenhum sinal na janela de saída | sintoma | [fato] DSN (orac. A2, A3) |
| Telemetria nominal até o LOS, sem alarme de nave | sintoma/contexto | [fato] (orac. A1, A4) |
| Altitude real de aproximação ~60 km vs ~150 km divulgados | sintoma (indício; é a lacuna entre real e desejado) | [fato] indicação da equipe em coletiva; valor exato [hipótese] (orac. A6) |
| "O motor principal (1º uso em voo) falhou" | causa (hipótese) | sem dado após o LOS; nenhuma anomalia antes (orac. A4, A8, A9) |
| "A navegação estimou errado a trajetória" | causa (hipótese) | A6 sugere; a confirmar |
| "Suspender manobras do MPL" | solução disfarçada | — (voltar com "o que resolveria?": garantir que o MPL não carrega o mesmo defeito) |

### Declaração de necessidade
Buscamos identificar, com evidência verificável, por que a MCO chegou a Marte numa trajetória muito mais baixa que a divulgada e por que isso não foi detectado e corrigido a tempo, para alcançar a segurança de que o mesmo defeito não existe no MPL (chegada 3/dez/1999) nem em missões futuras, medido por (a) ramos da árvore de falhas fechados com evidência e (b) verificação cruzada do MPL concluída antes da próxima manobra dele. **Aprovada pelo engenheiro** (com edição: "e por que não foi detectado").

### Must-have / Nice-to-have
- Must: conclusões sustentadas por dado ou documento, não por opinião; resultado útil ao MPL antes das manobras; não culpar pessoas.
- Nice: quantificar quanto da discrepância cada causa explica; recomendações de processo para a organização.

### Métrica e baseline
- Métrica (3 As): nº de ramos da FTA fechados com evidência auditável (acionável: orienta onde investigar; acessível; auditável: cita arquivo/medida).
- Baseline: 0 ramos fechados; altitude de 1ª periapse: ~150 km divulgada × ~60 km estimada pós-fato (orac. A6). **Aviso emitido:** baseline do alvo ambíguo (150 km divulgado vs o que está no plano de navegação) → revisto na Fase 3 após consulta à navegação (alvo da TCM-4 = 226 km; orac. B1). Baseline atualizado: alvo de plano 226 km (1ª periapse), 150 km era mensagem externa.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
- FTA simples [complementar — fora da base]: evento no topo com combinações E/OU; justifica porque há ramos (nave × trajetória × enlace) e uma combinação "trajetória baixa E nenhuma correção".
- 5 Porquês com evidência [[Problem and Solution Trees]] / [[Lean Startup]]: aprofundar cada ramo com rótulo fato/hipótese.
- Ishikawa 6M [complementar — fora da base]: apenas para "por que a estimativa de trajetória estava errada" (muitas naturezas de causa).
- Iceberg [[Systems Thinking]]: para "por que o defeito passou" (estrutura/organização).
- Engenheiro aceitou sem trocas.

### Iceberg (eventos → padrões → estrutura)
- **Evento:** MCO entra em Marte muito baixo e é perdida em 23/set.
- **Padrão:** [fato] a periapse estimada pela OD foi caindo ao longo das soluções após a TCM-4: 193 km (primeira solução), 150-170 km (semana anterior), ~110 km (1 h antes da MOI) (orac. B3, B4, B6); [fato] a solução só-Doppler consistentemente a mais baixa (orac. B5); [fato] AMD ocorrem 1-2 vezes/dia, 10-14× o planejado pela navegação (orac. C2); [fato] resíduos Doppler dos eventos AMD notados desde abril e só reportados informalmente (orac. B11, B12).
- **Estrutura:** [fato] interface software de solo (SM_FORCES, Denver) → arquivo AMD → OD (JPL) definida num SIS sem teste ponta-a-ponta; software de solo não classificado como crítico; equipe de solo nova e sem mentores; navegação de operações fora do desenvolvimento, dos testes e da PDR/CDR; processo de reporte formal (ISA) não usado; navegação de 2 pessoas servindo 3 missões; sem critérios nem análise para a TCM-5 (orac. D7-D9, E1-E5, E8, F2, F3).

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)
**FTA (topo: "MCO não estabelece órbita; sinal perdido na MOI")**
```
TOPO: MCO perdida na MOI
 OU
 ├─ R1. Falha da nave durante a queima (motor principal, AACS, enlace de bordo)
 │     sem anomalia antes do LOS; sem dado depois  -> NÃO TESTÁVEL; hipótese residual
 ├─ R2. Falha de enlace/DSN (estação)  -> ESTAÇÕES SEM FALHA REGISTRADA (G7)  -> improvável
 └─ R3. Nave em trajetória baixa demais para sobreviver (limite 80-85 km)
       E
       ├─ R3a. Trajetória REAL ficou baixa (~60 km est.)
       │      OU  R3a1 erro de execução da TCM-4 | R3a2 alvo calculado sobre estimativa de OD enviesada
       └─ R3b. A discrepância não foi corrigida antes da MOI (TCM-5 de segurança não executada)
```
**5 Porquês (ramo R3)**
1. Por que a MCO foi perdida? — [hipótese forte] porque passou muito mais baixo que o limite (indício: estimativas de OD 60-110 km; limite 80-85 km). Mecanismo físico de perda: sem dado da nave (orac. A6, B6, A9).
2. Por que passou tão baixo? — [fato] a TCM-4 mirou 226 km com base na estimativa de OD da época; as soluções seguintes mostraram periapse cada vez menor → a estimativa de OD usada para mirar estava enviesada [hipótese consistente, confirmada só qualitativamente] (orac. B1, B3, B4, B6).
3. Por que a OD estava enviesada? — [fato] soluções só-Doppler divergem sistematicamente das outras e os arquivos AMD tinham "dados anômalos que indicavam subestimação" das perturbações (orac. B5, B12); [fato] ΔV de cada AMD no arquivo de solo é **menor que o ΔV calculado a bordo e telemetrado por fator constante 4,45** em todos os eventos comparados (orac. C9).
4. Por que o arquivo de solo está 4,45× menor? — [fato] o SIS define o *impulse bit* em N·s e o módulo de solo (SM_FORCES) grava lbf·s na tabela do propulsor e na documentação, sem unidade explícita no registro (orac. D5, D6). [hipótese forte] 4,45 ≈ N por lbf (1 lbf = 4,448 N); falta o reprocessamento da OD para provar que isso explica a magnitude do desvio de trajetória.
5. Por que ninguém detectou antes da MOI? — [fato] sem teste ponta-a-ponta do SM_FORCES contra o SIS; software de solo fora da lista de itens críticos; equipe de desenvolvimento nova e sem mentores; navegação de operações fora de testes/PDR/CDR; quatro meses sem uso dos arquivos AMD por erros de formato, depois uso com anomalias; modelo "small forces" ativado em julho com testes abreviados [REAL-rep]; navegação não sabia que o ΔV de bordo era telemetrado e nunca o comparou; resíduos reportados só informalmente; ISA não usado; 2 navegadores para 3 missões (orac. D2-D4, D7-D9, E1-E5, E8, C5, B11).
6. Por que a TCM-5 não foi executada? — [fato] contingência existia, mas sem critérios go/no-go, sem análise nem procedimentos completos, pouco tempo no procedimento de bordo, decisão verbal sem registro; cientistas fora da decisão; sem análise estatística das dispersões (orac. F1-F3, F5). **Ramo lateral (amplificador):** por que AMD 10-14× o previsto? [fato] painel solar único assimétrico gera torque de pressão de radiação sempre no mesmo sentido (C3); [fato] o modo "barbecue" (giro de 180°/dia) previsto no projeto foi retirado em estudo de trade, sem registro de comunicação à navegação (orac. C4).

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Status |
|---|---|---|---|---|
| H1. Estimativa de trajetória (OD) enviesada → alvo/TCM-4 sobre trajetória errada | OD pós-TCM-4 cada vez mais baixas; esquemas de OD discordantes | OD estáveis e concordantes com alvo | Pedir à navegação histórico de soluções de OD e esquemas (orac. B1-B6) | **Confirmada qualitativamente** (periapse caiu 226→193→150-170→110; esquemas discordam) |
| H2. Falha da nave na queima (1º uso do motor) | Telemetria anômala antes do LOS; sinal de falha | Nominal até LOS; trajetória baixa já explica a perda | Pedir a controle de voo/AACS anomalias pré-LOS | **Sem teste possível** (sem dado após LOS); nominal antes → improvável, residual |
| H3. DSN/enlace | Falhas em estações | Estações sem falha | Perguntar à DSN | **Refutada** (sem falhas registradas, G7) |
| H4. Erro de execução da TCM-4 | Executada diferente do comandado | Executada nominal | Perguntar à gerência de voo | Não refutada: 1ª solução pós-TCM-4 deu 193 vs 224-226 (~30 km, esperado <10 km); mas a queda seguinte (150-170, 110) não é explicada só por isso → baixa prioridade |
| H1a. Doppler pouco sensível ao movimento transversal (geometria Terra-sonda) | Análise de geometria | — | Análise da geometria perto de Marte (orac. B8, T) | **Confirmada como amplificadora** (qualitativa; sem número de incerteza); não explica viés sistemático sozinha |
| H1b. Perturbação das AMD mal modelada (arquivo de solo subestima) | Resíduos Doppler por evento AMD; arquivos "anômalos"; comparação com ΔV de bordo | Arquivo = bordo | Comparar ΔV de bordo × arquivo de solo evento a evento (orac. C9) | **Confirmada [fato]**: razão constante 4,45 |
| H1c. Modelo de pressão de radiação solar do painel assimétrico | Resíduos independentes de AMD; derivas sem AMD | Nenhum desvio fora das AMD | Teste dedicado (nenhum feito) | **Aberta**: coeficientes pré-lançamento com incerteza; não explica fator constante nas AMD (orac. G3) |
| H1d. Erro de software da OD (implementação) | Reprocessamento independente diferente | Independente igual | Reprocessar com outro código | Aberta: "nega/ não sabe" quando perguntado se alguém reprocessou (orac. B9 negado) |
| H1e. Efeméride de Marte | Discrepâncias de posição planetária | Sem discrepância | Perguntar à navegação | **Refutada** (G6) |
| H1f. Densidade atmosférica de Marte (afeta destino a 60-110 km) | Dado de densidade | — | Cientista do projeto | Sem dado (G5); não afeta a causa da trajetória baixa |

### Testes de sanidade
- Explica todos os sintomas?: **parcialmente**. Explica a trajetória real mais baixa que a estimada e a divergência entre esquemas de OD. **Não explicado:** (i) a magnitude de ~160 km (226→~60) por reprocessamento — pendente; (ii) o sinal perdido 49 s antes do previsto — ninguém analisou (orac. G2); (iii) a diferença de ~30 km já na 1ª solução pós-TCM-4 (B3) — pode ser o mesmo viés ou execução da TCM-4; (iv) mecanismo físico de perda a baixa altitude sem dado da nave.
- Remover a causa remove o problema?: [hipótese] com unidade correta, OD não seria enviesada por este fator; **ainda não demonstrado** por reprocessamento. Ordem de grandeza (cálculo grosseiro, [hipótese]): ~0,001 m/s por AMD (orac. C6) × 1-2/dia × ~9 meses de cruzeiro ≈ 0,3-0,5 m/s acumulados; com razão 4,45 a parcela não modelada seria ~78% disso, ≈ 0,2-0,4 m/s — escala compatível com centenas de km em dias de aproximação, mas a OD absorve parte do erro; só o reprocessamento fecha.
- É acionável (dentro da esfera de influência)?: Sim para verificação no MPL e para corrigir o arquivo/OD; recomendações de processo dependem da gerência/NASA.
- Evita culpar pessoa em vez de processo?: Sim — raiz em interface sem verificação e barreiras ausentes; a equipe de desenvolvimento era nova e sem mentores.

### Causa-raiz adotada
- **Causa técnica direta [fato com evidência documental; efeito quantitativo na trajetória ainda [hipótese]]:** o arquivo AMD de solo (gerado em Denver pelo SM_FORCES) tem o *impulse bit* em lbf·s, enquanto o SIS (e a navegação do JPL) esperam N·s → ΔV de cada AMD subestimado por fator constante 4,45 (≈ N/lbf) → perturbação da trajetória subestimada na OD → alvo de TCM e estimativa de periapse enviesados → nave entra mais baixa que o limite.
- **Causas-raiz sistêmicas [fato, evidência em documentos e depoimentos]:** (S1) controle de interface e V&V ponta-a-ponta do software de solo contra o SIS não realizados/insuficientes (software não crítico, equipe nova sem mentoria); (S2) sinais de alerta (resíduos AMD, discrepância entre esquemas, 193 vs 226 km) tratados informalmente, sem ISA, com navegação de operações pequena, sobrecarregada (3 missões) e fora do desenvolvimento; (S3) nenhuma comparação sistemática entre ΔV de bordo e arquivo de solo, dado que a nave já telemetrava.
- **Fatores amplificadores/barreiras:** (A1) AMD 10-14× mais frequentes que o planejado (painel assimétrico; modo barbecue retirado sem comunicar à navegação); (A2) baixa sensibilidade do Doppler ao movimento transversal (B8, C7); (B1) TCM-5 sem critérios/ tempo/ análise.
- **Aviso (Fase 3):** causa técnica sem reprocessamento quantitativo = hipótese de magnitude. Engenheiro decidiu seguir (ver Log) e incluir o reprocessamento como experimento E2 na Fase 5.

## Fase 4 — Soluções (S)
### Métodos escolhidos
- ERRC [[Estratégia do Oceano Azul]]: eliminar passos propensos a erro antes de somar controles.
- Matriz de priorização efetividade/viabilidade/aceitabilidade/custo/novo problema [[Problem and Solution Trees]]; ALoU nas 3 melhores [[Creative Problem Solving]].
- Contradição tratada em texto (TRIZ abstraído, [[TRIZ]]): `ps.py triz "verificacao rigorosa versus prazo curto"` devolveu só a linha "Tensão ou pressão (prazo, carga)" — pouco útil; princípios tratados à mão (Feedback/Inspeção, Redundância, Ação prévia) como abstrações.

### Contradições (melhorar A piora B)
- Rigor da verificação ponta-a-ponta × tempo até as manobras/chegada do MPL (3/dez): separar **no tempo**: verificação mínima já (unidade + razão bordo×solo), verificação completa depois.
- Mais controles formais × carga de uma navegação de 2 pessoas: usar controles automáticos/baratos (comparação com dado que já existe) em vez de mais reuniões.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1. **Contenção MPL (solução flutuante):** suspender manobras do MPL até verificar unidades e razão bordo×solo; liberar quando verificado.
2. **Corrigir o SM_FORCES/arquivo AMD** (unidade e/ou conversão) e **reprocessar a OD**, tornando a unidade explícita no registro.
3. **Verificação cruzada automática permanente:** comparar o ΔV de bordo telemetrado × impulse bit do arquivo para cada AMD; razão fora de 1±5% gera alarme e ISA (usa dado já existente; "Reduzir" confiança em um só caminho).
4. **Teste ponta-a-ponta do software de solo contra o SIS** + unidade única (SI) por política + declarar SM_FORCES crítico.
5. **Eliminar o passo (ERRC):** alimentar a OD diretamente com o ΔV calculado a bordo (eliminar cálculo/conversão em solo) — [hipótese de viabilidade: depende de formato e de a navegação aceitar]. 
6. **Processo/organização:** navegação de operações em PDR/CDR e testes do software de solo; ISA obrigatório para discrepâncias; reforço de pessoal/mentoria; engenheiro de sistemas no MSOP.
7. **Reduzir a fonte do problema:** restaurar o giro diário (modo barbecue) ou outra gestão de momento angular e comunicar à navegação toda mudança de premissa de projeto.
8. **TCM-5 com critérios go/no-go**, análises e tempo no procedimento; análise estatística de dispersões; FTA a priori.
9. **Não fazer nada:** MPL chega com risco desconhecido de repetir a falha e a organização mantém as barreiras ausentes.

### Matriz de priorização
Escala 1-5 (5 = melhor); custo 5 = barato; novo problema 5 = não cria.
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 1 Contenção MPL | 4 | 5 | 4 | 4 | 3 (atrasa manobra; pressão de cronograma) | 20 |
| 2 Corrigir SM_FORCES + reprocessar OD | 5 | 4 | 5 | 3 | 4 | 21 |
| 3 Verificação cruzada bordo×solo | 5 | 5 | 4 | 5 | 4 | 23 |
| 4 Ponta-a-ponta vs SIS + crítico | 5 | 3 | 4 | 3 | 4 | 19 |
| 5 Eliminar passo de solo (ΔV de bordo direto) | 4 | 2 | 3 | 3 | 3 | 15 |
| 6 Processo/pessoas | 4 | 3 | 3 | 2 | 4 | 16 |
| 7 Restaurar giro diário | 3 | 2 | 3 | 3 | 2 (orçamento de energia) | 13 |
| 8 TCM-5 critérios | 4 | 3 | 3 | 3 | 3 | 16 |
| 9 Nada | 1 | 5 | 5 | 5 | 1 | 17 (nota enganosa: ignora risco) |
- ALoU nas 3 melhores (2, 3, 1): 3 — Vantagem: barato, independente, detecta qualquer erro de escala futuro; Limitação: só vale se o dado de bordo estiver correto/disponível; Único: usa o que já é telemetrado. 1 — contenção reversível; limitação: custo de cronograma.
- Remendos: opção 1 sozinha é contenção (temporária), não corrige a causa.

### Solução(ões) escolhida(s)
Escolha do **engenheiro** (a pedido da skill, 1-2 candidatas): **Opção 3 (verificação cruzada)** como solução estrutural testável já, e **Opção 1 (contenção do MPL)** como medida temporária até o teste responder; a correção (Opção 2) é pré-requisito, não alternativa. Opções 4, 6, 8 ficam como recomendações para a gerência/NASA (fora da esfera do usuário). Opção 9 descartada.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Versão de baixa fidelidade, feita à mão, sem automação: planilha/caderno de investigação com colunas "data/hora do AMD · ΔV de bordo telemetrado · impulse bit do arquivo de solo · razão" para os eventos do MPL; mais leitura do SIS e da documentação do SM_FORCES do MPL quanto à unidade. Aplicada **primeiro à MCO** como controle positivo (deve reproduzir 4,45). (A skill não escreve a planilha/ script de coleta; o engenheiro registra.)

### Experimentos
**E1 — Verificação cruzada no MPL (tipo: piloto reversível + checagem contra critério; domínio Complicado)**
1. Hipótese: Supomos que, se o MPL carregasse o mesmo defeito de unidade, a razão (ΔV de bordo ÷ impulse bit do arquivo de solo) dos seus eventos AMD seria constante e diferente de 1 (≈4,45), e que a documentação do módulo de solo do MPL mostraria unidade diferente do SIS; porque a causa técnica adotada é a unidade do módulo de solo. Salto de fé: viabilidade/ausência de defeito no MPL.
2. Tipo e por quê: checagem direta contra o critério; reversível (leitura de dados); suspensão de manobras como limite de dano.
3. Métrica: razão bordo÷solo por evento; **baseline:** MCO = 4,45 constante (controle positivo, medido). Apoio: unidade do SIS × unidade do código do MPL.
4. Critérios ANTES: **Sucesso** (MPL sem o defeito): razão em 1±0,05 em todos os eventos comparados e unidades do código e do SIS coincidem, com ≥10 eventos e controle positivo MCO reproduzido. **Falha:** razão constante diferente de 1 (qualquer fator) ou unidade divergente → manobras do MPL permanecem suspensas, correção e reprocessamento. **Inconclusivo:** <10 eventos, dispersão >10% sem fator constante, ou controle positivo não reproduzido → estender com revisão de código por segundo revisor independente.
5. Desenho: amostra = todos os AMD disponíveis do MPL; comparação = MCO (positivo) × MPL; o que não muda: sem reprocessar ou editar arquivos durante a leitura; prazo = antes da próxima manobra do MPL (data: não sei, a confirmar com gerência).
6. Coleta: engenheiros AACS (LMA) fornecem ΔV de bordo; navegação do MPL fornece arquivo; o usuário registra no caderno de investigação e no formulário ISA; leitura em dias.
7. Riscos: erro da própria comparação (colunas trocadas) — mitigado pelo controle positivo; atraso de cronograma do MPL — aceito pela gerência.

**E2 — Reprocessamento da OD da MCO com AMD corrigido (tipo: antes × depois sobre dados reais)**
1. Hipótese: Supomos que reprocessar a OD da MCO com o impulse bit do arquivo AMD multiplicado por 4,45 faria os esquemas Doppler+range, só-Doppler e só-range convergirem e a periapse estimada coincidir com a faixa observada nas últimas horas (~60-110 km), porque o viés da OD vem do ΔV subestimado.
2. Tipo: antes × depois com dados históricos (sem custo de nave).
3. Baseline: três esquemas divergentes (dispersão até ~70 km); periapse 150-170 km (semana) e ~110 km (1 h antes) (orac. B4-B6).
4. Critérios ANTES: **Sucesso:** esquemas convergem em ≤10 km (erro esperado original) e periapse na faixa 50-110 km. **Falha:** divergência permanece >30 km → voltar à Fase 3 (H1c SRP, H1d software OD, H4 TCM-4). **Inconclusivo:** convergência parcial (10-30 km) → reprocessar também sem AMD e com SRP alternativa.
5. Desenho: navegação de operações reprocessa; ninguém altera a configuração da OD além do fator; controle: reprocesso com configuração original reproduz o baseline.
6. Coleta: chefe da equipe de navegação; registro em memorando formal (não só e-mail).
7. Riscos: tempo (dias), mão de obra escassa (2 navegadores), pressão para "achar" o resultado.

### Resultados
- **E1:** a ação foi tomada (manobras do MPL suspensas e verificação feita pelo JPL/LMA). Resultado disponível no cenário: **o MPL não tem o mesmo erro de unidades**; manobra executada em 30/out (orac. H8). Não há número de razão no oráculo — registrar como [fato qualitativo]; razão numérica: "sem dado".
- **E2:** **sem dado no mundo simulado** (reprocessamento não aparece no oráculo). Status: pendente; critério de sucesso/falha definido, resultado não obtido.

### Decisão (perseverar / pivotar / parar)
- E1: **perseverar** (liberar MPL e instalar a verificação cruzada como rotina, Fase 6).
- E2: **inconclusivo por falta de dado → aplicar o plano de "inconclusivo"**: manter a magnitude da contribuição como [hipótese], seguir com a correção do arquivo (exigida de qualquer forma), e deixar o reprocessamento como pendência registrada. Se o reprocessamento falhar quando feito, voltar à Fase 3.
- **Aviso (Fase 5):** decisão sobre a causa técnica sem resultado de E2; risco: a causa pode ser real mas não suficiente (a periapse pode ter outro componente: H1c SRP, H4 TCM-4). Engenheiro aceitou e registrou.

## Fase 6 — Reter e aprender (R)
### Monitoramento
| Indicador | Limiar de alerta | Frequência | Responsável | Ação quando desviar |
|---|---|---|---|---|
| Razão ΔV de bordo ÷ impulse bit do arquivo, por AMD | fora de 1±5% | a cada AMD (1-2/dia) | chefe da equipe de navegação | abrir ISA no mesmo dia; congelar uso do arquivo; escalar ao gerente de operações de voo |
| Resíduos Doppler por evento AMD | acima do ruído do ajuste (limiar definido pela navegação) | semanal | navegador da missão | reportar formalmente (ISA), não só por e-mail |
| Dispersão entre esquemas de OD (Doppler+range, só-Doppler, só-range) | >30 km na periapse prevista | a cada solução durante a aproximação | chefe de navegação + gerente de voo | acionar decisão de TCM-5 com critérios escritos |
| Mudanças de premissa de projeto/operação (ex.: modos de atitude) comunicadas à navegação | qualquer mudança sem aviso formal | por mudança | engenharia de sistemas do MSOP | revisar impacto na OD antes de aprovar |

### Automação / padronização (opcional)
- Padronizar: unidade explícita em cada campo do arquivo AMD e política SI; checklist de revisão de interface antes de cada novo software de solo; critério go/no-go escrito para TCM-5. Automatizar a comparação bordo×solo **somente depois** que E1 estiver rodando manualmente; alerta com transbordo a humano. (A skill não escreve o script; o engenheiro pediria depois.)
- Eliminado/simplificado antes de automatizar (ERRC): contar com um único caminho de dados; ver Opção 5 como candidata futura.

### Resultado final
Parcial e coerente com a evidência disponível: causa técnica direta identificada por dois documentos independentes (SIS × módulo de solo) e por teste quantitativo (razão constante 4,45); sistêmicas identificadas por documentos e depoimentos; MPL verificado e manobra liberada. **Pendentes:** reprocessamento quantitativo da OD da MCO (E2), explicação dos 49 s antes do previsto, mecanismo físico da perda sem dado da nave, contribuição de H1c (SRP) e H4 (TCM-4).

### Lições
- O que funcionou: FTA com porta E (trajetória baixa E sem correção); perguntar à pessoa/função específica; comparar duas fontes independentes da mesma grandeza (bordo × solo).
- O que atrasou ou confundiu: dispersar esforço em H2/H3 sem dado possível; conflito de números públicos (150/226/60/57/80/85 km); ter que descobrir o que perguntar a quem.
- Pergunta que eu gostaria de ter feito antes: "que dado a nave já telemetra que alguém poderia comparar com o que o solo supõe?" e "o que mudou nas entradas da OD desde a navegação assumir?".

### Padrão novo para a wiki
- Título do conceito: Verificação cruzada de grandezas por dois caminhos independentes (bordo × solo) e unidade explícita na interface
- Tipo: technique
- Resumo: quando uma grandeza entra num modelo vinda de um software ou equipe diferente, compare com uma medida independente da mesma grandeza (se já existe) e exija unidade explícita no campo; razão constante entre as duas séries é assinatura de erro de escala/unidade.
- Quando usar: interfaces entre equipes/organizações; inserção de dados em modelos sensíveis; qualquer pipeline com um único caminho de dados.

### Métodos usados
- Cynefin — classificar domínio e partes (Complicado; parte organizacional tendendo a Complexo)
- Problem Definition Process — declaração e métrica
- FTA simples [complementar — fora da base] — combinar ramos E/OU e fechar ramos com evidência
- 5 Porquês com evidência — cadeia técnica → organizacional
- Iceberg (Systems Thinking) — padrão e estrutura da falha de detecção
- Ishikawa 6M [complementar — fora da base] — varrer causas do ramo "OD enviesada"
- ERRC + matriz + ALoU — gerar e escolher soluções
- Verificação com controle positivo (tipo de teste do domínio Complicado) — Fase 5

## Log de decisões e desvios
- 99-09-23 · Fase 0 · Engenheiro trouxe solução flutuante ("suspender manobras do MPL"); skill pediu "o que resolveria?"; anotada para Fase 4 · decisão: manter para a Fase 4.
- 99-09-23 · Fase 1 · domínio Complicado (partes: causa técnica / organizacional (Complexo) / risco MPL); **desvio de percurso:** o skill não traz passo de contenção para Complicado com urgência (só Caótico) — registrado · decisão: seguir; conter via Fase 4 (opção 1).
- 99-09-23 · Fase 2 · **Aviso:** baseline de altitude ambíguo (150 km divulgados vs plano de navegação); métrica de investigação ("ramos fechados") é fraca como métrica de resultado · decisão: seguir e corrigir o baseline após consultar a navegação (Fase 3).
- 99-09-24 · Fase 3→2 · **Volta de fase (a pedido da skill):** alvo real do plano = 226 km (TCM-4), não 150 km; baseline atualizado na Fase 2 · decisão: aceita.
- 99-09-24 · Fase 3 · **Aviso:** H2 (falha da nave) sem dado possível após o LOS; risco: ramo R1 fica aberto · decisão: manter como hipótese residual, sem mais esforço.
- 99-09-27 · Fase 3 · **Aviso:** causa técnica sem quantificação (reprocessamento da OD) · decisão: seguir e planejar E2.
- 99-09-27 · Fase 4 · Seletor: TRIZ via `ps.py triz` não retornou princípios úteis; usada abstração manual · decisão: seguir.
- 99-10 (data não definida) · Fase 5 · **Aviso:** E2 sem resultado disponível; decisão provisória registrada · decisão do engenheiro: seguir com pendência explícita.
- Fase 6 · `ps.py case-close` **não executado** por instrução do teste cego (não escrever em casos/ nem rascunhos-wiki/).


---

# (b) Transcrição resumida dos turnos Ferramenta ↔ Engenheiro

Legenda: **[F]** ferramenta · **[E]** engenheiro · `{orac. X#}` = fato do oráculo entregue naquele turno. Níveis de acesso: P público, E exige pessoa certa, T exige análise descrita, F exige artefato formal.

**Fase 0 — Intake**
- F1 [F]: roda `ps.py casos "sonda navegação trajetória"` (base vazia) e `ps.py wiki "Cynefin"`. Pergunta: "O que você *observa* (fato, não interpretação)? Minha leitura: perdeu sinal antes da ocultação, sem anomalia prévia — correto?"
- F1 [E]: relata sequência de MOI, último sinal 09:04:52 (49 s antes), sem sinal na saída, telemetria nominal, indicação de altitude ~60 km vs ~150 km {A1, A2, A3, A4, A6, A7 — P}.
- F2 [F]: parafraseia; pergunta quando/quanto/urgência/tentativas (uma pergunta, com recomendação de resposta: "imagino que o prazo crítico seja o MPL").
- F2 [E]: reaquisição sem sucesso; MPL chega em 3/dez; MCO seria relé, MGS pode assumir; custo financeiro "não sei" {A5, E1, G9 — P}. Traz solução flutuante: "suspender manobras do MPL".
- F3 [F]: aplica regra de ouro 3: anota como solução flutuante, pergunta "o que ela resolveria?". [E]: "garantir que o MPL não carrega o mesmo defeito". [F] fecha Fase 0 (resumo 3 linhas + barra + próxima pergunta).

**Fase 1 — Diagnosticar**
- F4 [F]: gatilhos Cynefin um por vez (1: colapsando agora? → não; 3: um especialista com dados apontaria? → sim). Classifica Complicado, com parte organizacional tendendo a Complexo; propõe percurso de métodos (Problem Definition; FTA + 5 Porquês + Iceberg; ERRC+matriz; verificação). [E] aceita. `ps.py set ... fase=1 dominio_cynefin=complicado`.

**Fase 2 — Definir**
- F5 [F]: monta tabela sintoma×problema×causa×solução; sugere declaração. [E] edita ("e por que não foi detectado"). [F] avisa: baseline do alvo ambíguo (150 km é mensagem externa?). [E]: segue; reconsulta depois.

**Fase 3 — Causa-raiz**
- F6 [F]: propõe FTA simples + 5 Porquês + Iceberg (com Ishikawa só para ramo "OD errada"); [E] aceita.
- F7 [F]: monta FTA (R1 nave, R2 DSN, R3 trajetória baixa E sem correção) e hipóteses H1-H4 com teste mais barato e **quem consultar**. [E] concorda.
- F8 [E→controle de voo/LMA Denver]: anomalia pré-LOS? Dados pós-LOS? → nominal; sem dado pós-LOS {A1, A4, A9; A8 P}. [E→DSN]: falhas de estação? → nenhuma registrada {G7}. [E→engenheiros AACS/propulsão], pergunta genérica "anomalias no cruzeiro?" → só glint do star camera resolvido {C8, G4; C1 P}. H3 refutada; H2 sem teste possível.
- F9 [E→navegação, chefe e navegador]: histórico de OD desde a TCM-4, alvos e esquemas → alvo 226 km (não 150), TCM-4 15/set, 193 km na primeira solução, 150-170 km depois, ~110 km 1 h antes, três esquemas (só-Doppler mais baixo), discrepâncias sem resolução, método DSN só, NST não operacional {B1, B2, B3, B4, B5, B6, B10}. [F] avisa baseline (volta à Fase 2, 226 km). H1 confirmada qualitativamente.
- F10 [F]: "por que a OD estava enviesada?" → Ishikawa 6M. Medição (Doppler/range, geometria), Máquina (software OD e de solo), **Material/Insumos** (modelos e arquivos de entrada), Método (3 esquemas, reporte), Pessoas, Ambiente. Pergunta ao [E] quais entradas estão em uso e quais são novas/problemáticas, recomendando perguntar à navegação sobre resíduos por evento.
- F10 [E→navegação]: entradas novas/problemáticas e resíduos por evento? → arquivos AMD não usados por 4 meses (erros de formato, quaternions), usados desde abril; dados "anômalos" subestimando perturbações; resíduos dos eventos AMD vistos e só reportados informalmente; modelo small forces ativado em julho com testes abreviados {D2, D3, D4, B11, B12}.
- F11 [F]: "o que é o AMD e de onde vem o arquivo?" [E→LMA ops/AACS]: fluxo telemetria → SM_FORCES (Denver) → arquivo AMD → navegação; AMD 1-2/dia vs 10-14× menos planejado; torque de pressão de radiação do painel único; nave calcula ΔV a bordo e telemetra, nav não sabia {D1, C1, C2, C3, C5; C6 P}.
- F12 [F]: propõe teste mais barato: comparar, evento a evento, o ΔV telemetrado de bordo com o *impulse bit* do arquivo de solo. [E] roda/pede. Resultado: razão **constante 4,45** em todos os eventos {C9 — T}. [F] não interpreta além: lista candidatos a fator constante (conversão de unidade, geometria/nº propulsores, massa/inércia, mapeamento de campo); [E] observa que 4,45 ≈ N por lbf (hipótese). [F] sugere abrir o SIS e o código/documentação do SM_FORCES.
- F13 [E→formal, ~25-26/set]: abre o SIS do MSOP e o módulo de impulse bit do SM_FORCES → SIS: N·s; código/tabela: lbf·s; sem unidade explícita no registro {D5, D6 — F}. Depois de 27/set: reunião nav×engenheiros de nave ocorre; sem resultado registrado; 30/set comunicado 99-113 (unidades inglesas × métricas) {H4, H5}.
- F14 [F]: aprofunda (Iceberg): "por que passou?" [E→desenvolvimento/V&V]: planos de teste, lista de itens críticos, organograma → sem teste ponta-a-ponta, SM_FORCES não crítico, equipe nova sem mentores {D7, D8, D9 — F}. [E→chefe da navegação/gerência]: equipe de nav (2 pessoas), entrada pouco antes do lançamento, fora de testes/PDR/CDR, ocupada com MGS, MSOP sem eng. de sistemas, ISA mal reconhecido, "orbitar Marte é rotina" {E1, E2, E3, E4, E5, E8; E6 clima; E7 programa}.
- F15 [F]: ramo R3b (TCM-5). [E→gerência de voo/cientista do projeto]: contingência existia; pedido verbal pouco antes, sem critério nem registro; sem análises/procedimentos completos; cientistas fora {F1, F2, F3, F5}. [E] não pergunta por F6/F7 (análise estatística, FTA a priori) — não descobertos.
- F16 [F]: ramo lateral "por que AMD 10-14× mais?". [E→documentos de projeto/estudo de trade]: giro diário previsto e retirado, sem registro de comunicação à nav {C4 — F}. [E→análises]: geometria Terra-sonda e dos propulsores {B8, C7 — T} (qualitativo, sem número). [E→navegação] pergunta H1d (alguém reprocessou com outro código?) → nega/não sabe {B9 negado}. [E→navegação] H1c (SRP): coeficientes pré-lançamento com incerteza, sem teste dedicado {G3}; G5/G6 (atmosfera, efeméride) {G5, G6}.
- F17 [F]: testes de sanidade e causa adotada; aviso sobre quantificação (OD não reprocessada) e itens não explicados (49 s, magnitude). `ps.py set ... fase=3`.

**Fase 4 — Soluções**
- F18 [F]: propõe ERRC + matriz (+ TRIZ abstrato para rigor × prazo); roda `ps.py triz` (retorno fraco). 9 opções, matriz; [E] escolhe Opção 3 + Opção 1 (correção Opção 2 como pré-requisito); opções 4/6/8 viram recomendações.

**Fase 5 — Teste**
- F19 [F]: propõe verificação com controle positivo (MCO) e desenha E1 (MPL); E2 (reprocessamento OD). Critérios escritos antes. [E] aprova. Quem coleta/ onde registra definidos; sem scripts.
- F20 [E→gerência]: pede suspensão de manobras do MPL até E1. Resultado: MPL suspende manobras, JPL/LMA analisam; MPL **não** tem o erro; manobra executada em 30/out {H8}. E2: sem dado.

**Fase 6**
- F21 [F]: monitoramento, padronização, lições, `ps.py check` (sem avisos) → mostra pendências no Log. `case-close` não executado (isolamento).

## Fatos do oráculo: consultados × não descobertos

**Entregues (consultados):** A1-A9 (A9 por pergunta), B1-B6, B8, B10, B11, B12, C1-C3, C4, C5, C6, C7, C8, C9, D1-D9 (D4 como REAL-rep), E1-E5, E6, E7, E8, F1, F2, F3, F5, G3-G7 (G4 glint, G5 atmosfera, G6 efeméride, G7 DSN), G8 (números públicos divergentes), G9, H1-H5, H8, B9 (como *negado*, conforme regra do oráculo).

**Fatos "escondidos" (E/T/F) efetivamente descobertos e por qual ação:**
| Fato | Como foi descoberto |
|---|---|
| B1 (alvo 226 km), B3-B6 (histórico OD) | Pedido a navegação: histórico de soluções OD desde TCM-4 e esquemas |
| B11, B12, D2-D4 (AMD não usados 4 meses, anômalos, resíduos informais) | Ishikawa "Material/Insumos": entradas novas ou problemáticas + resíduos por evento |
| C2, C3, C5, D1 (AMD, fluxo, ΔV de bordo) | Pergunta a LMA ops/AACS "o que é e de onde vem o arquivo AMD" |
| **C9 (razão 4,45)** | Teste descrito: ΔV telemetrado × *impulse bit* do arquivo, evento a evento |
| **D5, D6 (N·s × lbf·s)** | Pedido formal: SIS e código/documentação do SM_FORCES |
| D7, D8, D9 | Pedido formal: planos de teste, lista de itens críticos, organograma/entrevista |
| E2-E5, E8 | Perguntas ao chefe de nav, gerência e organograma |
| F1-F3, F5 | Perguntas a gerência de voo e cientista do projeto |
| C4 | Pedido formal: estudos de trade de gestão de momentum |
| B8, C7 | Análises descritas (geometria Terra-sonda; geometria dos propulsores) |
| G3, G5, G6, G7, C8 | Perguntas dirigidas às pessoas/funções corretas |

**Fatos não descobertos (e por quê):** B7 (comentário informal da sala de controle; ninguém foi perguntado), B13 (memo individual "desconforto vago": perguntou-se ao chefe/navegador por "preocupações registradas", resposta restrita a e-mails/conversas), B14 (reunião em Denver "nunca resolvida": não perguntado a ninguém de Denver sobre reuniões), D10 (opinião anônima), F4 (rumor de 19/set sobre decisão da TCM-5: pergunta à gerência só retornou F2), F6 e F7 (análise estatística e FTA a priori: não pedidos), H6, H7 (marcos posteriores além do horizonte).

---

# (c) Contaminação

Honestidade: **contaminação moderada a alta em pontos críticos**. Eu (modelo) conheço o desfecho "libras vs. newtons". Tentei sustentar cada passo com uma justificativa derivada da skill/oráculo, mas é provável que o encadeamento tenha sido mais direto do que seria para um engenheiro realmente cego.

1. **Pergunta sobre "resíduos por evento" (Fase 3, F10).** Foi o passo mais enviesado. A justificativa "resíduos Doppler são o diagnóstico básico de OD" é legítima e a skill (Ishikawa/Material-Insumos) permite chegar a "quais entradas da OD", mas a especificidade "por evento AMD" foi guiada pelo conhecimento prévio. Sem isso o oráculo responderia "nada além de P" (regra 3 de acesso). Este foi o gargalo que a ferramenta **não** garantiu por si só: dependeu de o simulador perguntar certo.
2. **O teste "ΔV de bordo × impulse bit do arquivo de solo" (F12).** A pista C5 (nave calcula e telemetra ΔV) apontava para o teste, mas a escolha desse teste entre muitos possíveis (ex.: SRP, geometria) foi ajudada pelo prévio.
3. **Reconhecer 4,45 ≈ N/lbf.** Um engenheiro aeroespacial americano provavelmente reconheceria 4,448; marquei como hipótese e fui verificar no SIS/código, mas a velocidade do reconhecimento é maior que a de um cego real. Candidatos alternativos listados (geometria, massa/inércia) foram pro-forma.
4. **Priorização AMD > SRP/software OD/TCM-4.** Dei peso menor a H1c (SRP), H1d (software OD) e H4 (TCM-4) do que um cego daria; um cego pode ter perdido dias lá (o oráculo contém ruído plausível G3, G4, G5, B9, B7).
5. **Selecionar a contenção do MPL e as barreiras (TCM-5, ISA, V&V) como ramos.** Estruturalmente natural em FTA/Iceberg, mas a lista de "por quês" organizacionais e a escolha dos artefatos F (planos de teste, lista de críticos, estudos de trade) foi influenciada pelo que sei do relatório final.
6. **Cálculo de ordem de grandeza** (0,3-0,5 m/s) foi inventado como sanidade; não é do oráculo e não foi verificado.
7. **Efeito possível:** o exercício provavelmente **superestima** a eficácia da ferramenta na descoberta (menos tempo perdido, menos becos sem saída). A parte que a ferramenta de fato forneceu independentemente do prévio é metodológica: FTA com E/OU, "uma pergunta por vez com recomendação", exigir "quem consultar" por hipótese, rótulos fato/hipótese, avisos de baseline e quantificação.

---

# (d) Observações sobre a ferramenta

## Onde ajudou
- **Disciplina de rótulos e evidências**: [fato]/[hipótese] em cada elo evitou declarar "libras×newtons" como causa antes de D5/D6 e impediu dizer que o ΔV explica os ~160 km sem reprocessar (aviso explícito).
- **Tabela de hipóteses com "teste mais barato"**: foi o motor para ir pedir à navegação/AACS/documentos em vez de debater.
- **Regra "solução flutuante"**: a ideia de suspender o MPL foi guardada, confrontada com "o que resolveria?" e depois convertida em Opção 1 com critérios — comportamento desejado.
- **Avisos não-bloqueantes**: funcionaram para a ambiguidade do baseline (150 vs 226) e para decidir sob pendência (E2).
- **Seletor/complementares**: FTA e Ishikawa foram úteis; a porta **E** da FTA (trajetória baixa **E** TCM-5 não executada) estruturou bem a "defesa em profundidade".
- **Fase 5**: exigir critérios antes; separar "montar" de "escrever script" evitou invadir.

## Onde atrapalhou / atritos
1. **Falta de plano de coleta de evidências** (maior gap). A skill diz "teste mais barato", mas não induz a pergunta "quem tem o dado, em que nível de acesso, qual artefato formal pedir". Num mundo onde perguntas genéricas rendem nada (como no oráculo e na vida real), a ferramenta depende de o usuário saber a quem pedir.
2. **Sem etapa de contenção em domínio Complicado.** Caótico → estabilizar; mas risco iminente a terceiros (MPL em 10 semanas) em domínio Complicado não tem passo. A contenção só entrou porque o engenheiro a trouxe; a regra "não proponha solução antes da Fase 4" pode atrasar uma ação de segurança.
3. **Ausência de "análise de mudanças"** (o que mudou nas entradas/processo/pessoas?) e **"análise de barreiras"** (que defesas falharam?). Fiz de forma ad hoc via Ishikawa/Iceberg. Para investigação de acidente/incidente são os dois métodos mais produtivos.
4. **Fase 2 não cobre problemas de "investigação"**: métrica/baseline pressupõe melhoria de indicador. Para "descobrir por que X aconteceu", usei "ramos de FTA fechados" — fraca. Falta um modelo (métrica = grau de confiança/evidência, prazo, risco de repetição).
5. **Template sessao.md**: sem seção para FTA/árvore (só "cadeia de porquês/árvore"), sem "contenção", sem "Incerteza residual / não explicado" (ex.: 49 s antes do previsto, magnitude), sem campo "fonte/quem consultar" na tabela de hipóteses, sem "controle positivo" na ficha de experimento. A tabela de hipóteses não comporta bem hierarquia (H1 → H1a-H1f); ficou com 9 linhas misturando níveis.
6. **`ps.py new`**: o slug é cortado em 50 caracteres no meio da palavra (`...-orbita-de-m.md`). `ps.py check` respondeu "OK: nenhum aviso" mesmo havendo avisos de fato no Log e pendências substanciais (parece só verificar campos vazios) — dá falsa sensação de portão limpo.
7. **`ps.py triz`** é busca por palavra-chave; para "verificação rigorosa versus prazo curto" retornou uma linha irrelevante. `ps.py wiki` devolve ruído (A/B testing para "falha teste verificação") — a base não tem nada de V&V, engenharia de sistemas, segurança de sistemas ou fatores humanos.
8. **Protocolo repetitivo**: "resumo de 3 linhas + barra + próxima pergunta" a cada fase é bom para o usuário comum, mas em investigação técnica com muitas consultas dentro de uma fase (Fase 3 teve ~10 rodadas) a skill não diz como organizar sub-ciclos; o resumo de fim de fase fica muito grande.
9. **Domínio/percurso**: a skill modela "um usuário que quer resolver", e o caso é "investigador que quer entender e recomendar". Fases 4-6 viram recomendações a terceiros (gerência/NASA), fora da esfera do usuário. A skill trata esfera de influência como pergunta de intake, mas não muda o percurso (ex.: Fase 5 pode ser "validação da causa", não "teste da solução").
10. **Risco de falso conforto**: a skill permite "decidir sob pendência" (E2) com um aviso; correto pela regra, mas a ferramenta não destaca que a causa adotada segue [hipótese] quanto à magnitude no resultado final (resolvi manualmente).

## Sugestões concretas
1. Adicionar na tabela de hipóteses (Fase 3) as colunas **"Quem/artefato"** e **"Nível de acesso/tempo"** e uma regra: "pergunta genérica rende pouco; nomeie função ou artefato".
2. Criar na SKILL.md um bloco **"Contenção imediata (não é solução)"** válido em qualquer domínio quando há risco a terceiros ou prazo próximo; registrar no Log e na Fase 0/1.
3. Incluir em `metodos-complementares.md`: **Análise de mudanças (o que mudou / is–is not)** e **Análise de barreiras (modelo do queijo suíço)**, com gatilho "incidente/acidente"; também **comparação de duas fontes independentes da mesma grandeza** e **checklist de erros de interface (unidade, sinal, referencial, fuso, escala)**.
4. Adicionar no seletor uma linha **"Investigação de incidente/acidente"**: FTA + análise de mudanças + barreiras + linha do tempo + 5 Porquês até o organizacional.
5. Fase 2: variante "problema de investigação" (métrica = ramos fechados/hipóteses refutadas, prazo, quem recebe a conclusão).
6. Template sessao.md: acrescentar "Contenção", "FTA/árvore", "Itens não explicados / incerteza residual" e, na ficha de experimento, "controle positivo/negativo".
7. `ps.py check`: sinalizar avisos do Log sem decisão e premissas `[hipótese]` na "Causa-raiz adotada"; `ps.py new`: truncar slug em fronteira de palavra; `ps.py triz`: aceitar sinônimos/pré-processar (ex.: "rigor", "prazo" → parâmetros de TRIZ de processo).
8. Wiki: ingerir fontes sobre engenharia de sistemas/V&V, ICD (interface control documents), Swiss cheese, normalização do desvio (Vaughan), ISA/culture de reporte, FTA/FMEA — hoje a base não cobre.
9. Skill: orientar sub-ciclos na Fase 3 (um "log de consultas" com data/ quem/ o que pediu/ o que voltou) para investigação com muitas rodadas, e explicitar que o resumo de fim de fase deve citar só mudanças de status de hipóteses.
10. Skill: pedir, no fim da Fase 3, "o que ainda não explicamos?" como seção obrigatória (os 49 s, magnitude), já que testes de sanidade curtos permitiriam fechar cedo demais.

---

## Resultado resumido (para o relatório)
- Causa(s) raiz declaradas: (técnica direta) *impulse bit* do arquivo AMD de solo em lbf·s vs SIS em N·s → ΔV de AMD 4,45× subestimado → OD enviesada; (sistêmicas) ausência de V&V ponta-a-ponta e controle de interface do software de solo, sinais de alerta sem ISA/sem comparação bordo×solo, navegação de operações pequena e fora de testes; amplificadores: AMD 10-14× mais frequentes (modo barbecue retirado sem comunicar), baixa sensibilidade do Doppler ao movimento transversal, TCM-5 sem critérios.
- Soluções propostas: contenção do MPL, correção do SM_FORCES/reprocesso de OD, verificação cruzada bordo×solo permanente, ponta-a-ponta contra SIS, processo/ISA/pessoas, critérios de TCM-5.
- Pendência declarada: reprocessamento quantitativo da OD da MCO (sem dado).
