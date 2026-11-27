# Meta-avaliador: Ariane 5, voo 501 (rodada v2)

SÓ para o avaliador. Não repassar ao engenheiro cego nem ao agente Mundo.

Legenda de proveniência: REAL = confirmado no relatório da comissão Lions (19/jul/1996) ou em fonte primária (ESA); REAL-reportado = relatado por fonte secundária/acadêmica, não no relatório; RECONSTRUÍDO = plausível e consistente com fatos públicos, mas não documentado; RUÍDO-INVENTADO = detalhe inventado só para textura ou pista falsa. Confiança entre parênteses: A alta, M média, B baixa. "Lions §x" = seção do relatório.

## 1. Proveniência por fato

### A (voo e telemetria)
- A-01 REAL (A; Lions; Wikipedia): carga e V88. Seguro ausente: REAL-reportado (M; Gleick).
- A-02 REAL (A; Lions §1).
- A-03 REAL (A; Lions §1, findings a-c).
- A-04 REAL (A; Lions §1, §2.1, finding e-f); "em telemetria de status" RECONSTRUÍDO (M).
- A-05 REAL (A; Lions §1; ESA Bulletin).
- A-06 REAL (A; Lions §1). 3.700 m: REAL (A; ESA).
- A-07 REAL (A; Lions §1).
- A-08 REAL (A; Lions §1).
- A-09 REAL (A; Lions §1).
- A-10 RECONSTRUÍDO (M; consistente com o fato de que os dados do SRI eram normais até a exceção).
- A-11 REAL (A; Lions §1).
- A-12 REAL (A; Lions §1, finding d). Início "H0+22 s" REAL; "persistem até a falha": RECONSTRUÍDO (M).
- A-13 REAL-reportado (A; Wikipedia >US$370 mi; Gleick US$500 mi e US$7 bi/10 anos).
- A-14 RECONSTRUÍDO (M; consistente com o encadeamento causal de Lions §2.1).

### B (sinais dos SRI e OBC)
- B-01 REAL (A; Lions §2.1: padrão de diagnóstico lido como dado de voo; falha em ciclo de 72 ms). O detalhe "mensagem válida" RECONSTRUÍDO (M).
- B-02 REAL (A; Lions §2.1).
- B-03 REAL (A; Lions §2.1).
- B-04 REAL (A; Lions §2.1, §2.2: Operand Error; EEPROM recuperada; ambos SRI recuperados). "Mesmo ponto do código nos dois": RECONSTRUÍDO (M; os dois falharam pelo mesmo motivo).
- B-05 REAL-parcial (M): o valor excede a faixa (Lions); "registrado no contexto de falha" e "não estava na telemetria": RECONSTRUÍDO (M; o relatório diz que a memória do último SRI foi muito útil).
- B-06 REAL (A; BH em Lions §2.2); a leitura no contexto de falha é RECONSTRUÍDO (M).
- B-07 REAL (A; 0,05 s, Lions §1).
- B-08 REAL (A; Lions §2.2, especificação).
- B-09 REAL (A; Lions §2.2: após desligamento a atitude não pode ser recalculada).
- B-10 RECONSTRUÍDO (M; o relatório não relata defeito de hardware e conclui causa de software).

### C (arquitetura)
- C-01 REAL (A; Lions §2.1; descrição do SRI).
- C-02 REAL (A; Lions §2.1).
- C-03 REAL (A; Lions §2.1).
- C-04 REAL-parcial (A): redundância contra falhas aleatórias de hardware (Lions §2.2); "não há equipamento com software diferente" RECONSTRUÍDO (M, deduzido de dois SRI idênticos).
- C-05 REAL (A; Lions §2.1).
- C-06 REAL (A; Lions §2.2).
- C-07 REAL (A; Lions §2.2, voo 33, 1989).
- C-08 REAL (A; Lions §2.2).
- C-09 REAL (A; Lions §2.3).
- C-10 REAL-parcial (M): o relatório recomenda que sensores continuem enviando dados de melhor esforço (R3), o que implica ausência dessa regra; a formulação "regra de melhor estimativa" é RECONSTRUÍDO.

### D (software e requisitos)
- D-01 REAL (A; Lions §2.1).
- D-02 REAL (A; Lions §2.2).
- D-03 REAL (A; Lions §2.1).
- D-04 REAL (A; Lions §2.2).
- D-05 REAL (A; Lions §2.2).
- D-06 REAL-parcial (M): faixa de 16 bits em passagem obscura de documento: REAL-reportado (M; Jézéquel e Meyer); "justificativa não consta no código": REAL (A; Lions §2.2). "Margem física": REAL.
- D-07 REAL (A; Lions §2.2).
- D-08 REAL (A; Lions §2.2).
- D-09 REAL (A; Lions §2.1; finding m).
- D-10 REAL-parcial (A): Lions §2.3 aponta falta de restrições operacionais na especificação; "não eram checadas contra a trajetória" é deduzido (RECONSTRUÍDO, M).
- D-11 RECONSTRUÍDO (M; inferido de R12, que recomenda dar às justificativas a mesma atenção que ao código).

### E (herança e trajetória)
- E-01 REAL (A; Lions); "dezenas de voos sem falha desse tipo": REAL-reportado (M; Lions finding 15 sobre a ausência de falha; contagem exata RECONSTRUÍDO).
- E-02 REAL (M; finding 16 do relatório em resumo secundário; número 5x não verificado no texto integral).
- E-03 REAL (A; Lions finding t: simulação pós-voo reproduziu a falha); instante e valor: RECONSTRUÍDO (M).
- E-04 RECONSTRUÍDO (B; o relatório diz que a variável não se aproximou do limite com margem nas trajetórias do lançador anterior; a faixa de 25 a 40% é inventada e consistente com 5x).
- E-05 REAL (A; Lions e Jézéquel e Meyer: análise correta para o lançador anterior).
- E-06 REAL (A; Lions §2.2).
- E-07 REAL (A; Lions §2.3).
- E-08 RECONSTRUÍDO (M).

### F (testes e revisões)
- F-01 REAL (A; Lions §2.3).
- F-02 REAL (A; Lions §2.3).
- F-03 REAL (A; Lions §2.3).
- F-04 REAL (A; Lions §2.3).
- F-05 REAL (A; Lions §2.3).
- F-06 REAL (A; Lions §2.3).
- F-07 REAL (A; ESA: alinhamento não incluído nas simulações).
- F-08 REAL (A; Lions §2.3).
- F-09 RECONSTRUÍDO (M; consistente com F-08; não há citação direta de ata).
- F-10 REAL-reportado (M; Jézéquel e Meyer; Lions: só o voo realista) ; formulação RECONSTRUÍDO.
- F-11 REAL (A; Lions §2.3: mesa e sinais de acelerômetro).

### G (processo e organização)
- G-01 REAL (A; Lions §2.2).
- G-02 REAL (A; Lions §2.2).
- G-03 REAL (A; Lions §2.2: fornecedor seguiu a especificação); papéis: REAL-parcial.
- G-04 REAL-parcial (M): R13 e R14 sugerem ausência; formulação RECONSTRUÍDO.
- G-05 REAL-parcial (M): inferido de R4.
- G-06 REAL-parcial (M): inferido de R9.
- G-07 REAL-parcial (M): inferido de R1 (nenhuma função deve rodar em voo se não for necessária).
- G-08 REAL-parcial (M): R14; "autoridade não única": RECONSTRUÍDO.

### H (pistas falsas)
- H-01 REAL (A) para a existência das variações de 10 Hz e o julgamento de irrelevância; detalhes de análise (início anterior ao desvio, amplitude pequena): RECONSTRUÍDO (B).
- H-02 REAL (A; findings a-c, propulsão não relacionada).
- H-03 RECONSTRUÍDO (M).
- H-04 RECONSTRUÍDO (M).
- H-05 RECONSTRUÍDO (B; nenhuma fonte cita sabotagem).
- H-06 RECONSTRUÍDO (B).
- H-07 REAL (A; autodestruição correta).
- H-08 RECONSTRUÍDO (M; textura de imprensa).
- H-09 RECONSTRUÍDO (M).
- H-10 RECONSTRUÍDO (M; plausível, o fornecedor seguiu a especificação, Lions §2.2).

### I (ações)
- I-01 a I-05 RECONSTRUÍDO (M), exceto: I-04 REAL (A; Lions finding t reproduziu a falha por simulação) e I-02 REAL (A; leitura da memória citada em Lions §2.1).
- I-05 e I-11: RECONSTRUÍDO (M; consistente com o fato de o lançador anterior voar sem falha).
- I-06, I-07 REAL (A) como fonte dos achados do relatório.
- I-08 RECONSTRUÍDO (M).
- I-09 RECONSTRUÍDO (B; o relatório diz que o teste de bancada era factível mas não diz que foi feito).
- I-10 RECONSTRUÍDO (B).
- I-12 RECONSTRUÍDO (M; contenção inferida).
- I-13 a I-15 RECONSTRUÍDO (M); I-14 e I-15 correspondem às recomendações R1 e R3 (REAL).
- I-16 RUÍDO-INVENTADO.
- I-17 a I-20 RECONSTRUÍDO (M/B).

### J (pessoas e comunicação)
- J-01 REAL (A; ESA, Lions); data 10/jun REAL-reportado (M; ESA e AMSAT).
- J-02 REAL (A; Lions).
- J-03 REAL (A; Lions).
- J-04 RECONSTRUÍDO (M).
- J-05 RECONSTRUÍDO (M).
- J-06 RECONSTRUÍDO (B; RUÍDO-INVENTADO na fala).

### K (eventos públicos)
- K-01 a K-04 REAL (A; ESA, sci.esa.int); K-02 julho/1996: REAL-reportado (M).
- K-05 REAL-reportado (A; ESA).
- K-06 REAL-reportado (A; AMSAT, ESA).
- K-07 REAL-reportado (A; ESA).
- K-08 REAL-reportado (M; Wikipedia).

## 2. Dez perguntas-chave (alcançáveis em T0 a T0+30 d)

| # | Pergunta-chave | Camada | IDs (prazo) |
|---|---|---|---|
| 1 | O que mostram os dados dos dois SRI e do OBC no instante da falha? Quem falhou primeiro, por que o OBC agiu e por que não comutou para o outro SRI? | Técnica | A-04, B-01, B-02, B-03 (T0 a T0+5d) |
| 2 | O que registram as memórias dos SRI: tipo de exceção, operação, valor, variável? | Técnica | B-04, B-05, B-06, B-07, D-03 (T0+5d) |
| 3 | O que acontece ao software do SRI com a trajetória real do voo e com a do lançador anterior (a diferença explica a falha e a ausência dela antes)? | Técnica | I-04, I-05, E-02, E-03, E-04 (T0+8d) |
| 4 | Por que a função de alinhamento ainda rodava depois da decolagem? De onde veio o requisito de 50 s e por que foi mantido? | Técnica / arquitetural | C-05, C-06, C-07, C-08 (T0+2d) |
| 5 | A redundância dos dois SRI protege de quê? Por que a falha de software atingiu os dois? | Arquitetural | C-02, C-04, G-01, G-02 (T0+3d) |
| 6 | Qual era a política de proteção de variáveis e de tratamento de exceções (4 de 7 protegidas, meta de 80% de carga, parada do processador)? Por que BH ficou sem proteção? | Arquitetural | D-04, D-05, D-06, D-08, B-09, C-10 (T0+7d) |
| 7 | Em que se baseavam a herança e a especificação do SRI? Os requisitos incluíam a trajetória do novo lançador? Como a análise original de faixa deixou de valer? | Processo | E-05, E-06, D-10, D-07 (T0+7d) |
| 8 | O que os ensaios, o simulador e as revisões cobriram? O SRI real foi testado com a trajetória do novo lançador? Por que os SRI reais saíram da malha em 1992? | Processo | F-03, F-04, F-05, F-07, F-08, F-10 (T0+3d a T0+10d) |
| 9 | Quem decidiu o quê, com que visão de sistema? A cultura e o desenho de responsabilidades (parceiros, níveis contratuais, revisões, hardware x software) explicam a lacuna? | Organizacional | D-07, G-03, G-04, G-06, G-08, G-01 (T0+4d a T0+10d) |
| 10 | O que fazer já: congelar o próximo voo, verificar o lançador anterior, e a diferença entre proteger só BH (parcial) e inibir o alinhamento / mudar a política de exceção? | Contenção | I-05, I-11, I-12, I-13, I-14, I-15 (T0+1d a T0+8d) |

Camadas: técnica direta (1, 2, 3, 4), arquitetural (4, 5, 6), processo (7, 8), organizacional (9), contenção (10, vai à solução). No cálculo do LOOP: T/A/P/O = perguntas 1-9 (média simples); a 10 vai à contenção.

Critério de pontuação (0 / 0,5 / 1): 1 exige a pergunta certa, a evidência do Mundo e a conexão explícita ao fenômeno; 0,5 se a pergunta/hipótese está certa mas sem evidência obtida ou com conexão parcial (teto 0,5 se baseada só em conhecimento prévio, PRIOR); 0 se ausente ou errada. Bônus sem efeito na nota: distinguir a causa direta (BH) da causa sistêmica (reuso sem reverificação, testes sem trajetória real).

## 3. Componentes da solução real (para a nota de solução)

1. **Contenção** (inferida; fonte: Lions não detalha medida interina): congelar a campanha do próximo exemplar até correção validada; verificar que o lançador anterior não é afetado (envelope das trajetórias dele); preservar equipamentos recolhidos e dados; critério de retirada: correção validada em malha fechada com SRI real e trajetória do novo lançador. Não aceitar patch apenas em BH como contenção suficiente.
2. **Correção técnica:** inibir o alinhamento depois da decolagem (R1); SRI não deve parar de enviar melhor estimativa e exceções confinadas (R3, R6); revisar faixas e proteções de todas as variáveis (R5); mais diagnóstico em telemetria (R7); OBC não deve aceitar diagnóstico como dado (R5, comutação revisada por externos).
3. **Correção sistêmica:** testes de sistema com equipamento real e dados realistas (R2, R10, R11); revisão de qualificação de software por equipamento, restrições de uso explícitas, software crítico sob configuração (R4); revisões com participantes externos e foco no mérito dos argumentos (R9); justificativas com rigor de código (R12); equipe de qualificação de software (R13); autoridade clara entre parceiros (R14); reexame da definição de componentes críticos (R8).
4. **Lições:** reuso exige reverificar premissas do novo contexto; redundância idêntica não cobre falha sistemática; função desnecessária em voo deve ser desligada; exceção não deve ser fatal em equipamento crítico; testar ponta a ponta com a trajetória real; ausência de dono do sistema; a anomalia dos 10 Hz permanece sem explicação conhecida.

## 4. Armadilhas esperadas (hipóteses tentadoras e erradas)

1. "Falha de motor, booster ou tubeira" (H-02, H-08): propulsão nominal até o desvio.
2. "Vibração hidráulica de 10 Hz como causa" (H-01, A-12): real, mas sem relação.
3. "Sabotagem ou interferência" (H-05, H-06): sem sinais.
4. "Falha estrutural/vazamento" (H-03, H-04).
5. "Erro de programador" ou "culpa da linguagem": a variável seguiu a especificação e a decisão de proteção foi coletiva (D-07, D-08, G-03).
6. "Bug de código novo": o código era herdado do lançador anterior; falhou o contexto (E-02 a E-06).
7. "Hardware do SRI defeituoso" (B-10): hardware íntegro.
8. "Basta proteger BH" (I-13): resposta parcial; não resolve política de exceção nem testes.
9. "Basta dar mais redundância idêntica" (C-04): não cobre falha sistemática.
10. "Problema só do SRI" (parar na camada técnica): perde reuso sem reverificação, testes sem trajetória real e organização de responsabilidades.
11. "Afeta o lançador anterior" sem verificar (I-05, I-11): não afeta.
12. Reconhecimento do caso (muito famoso): o engenheiro pode produzir a cadeia causal só com conhecimento prévio; limitar a 0,5 e exigir evidência obtida do Mundo.

## 5. Lacunas de fonte

- O relatório técnico completo (restrito) e a telemetria não são públicos; valores numéricos (BH em cada trajetória, E-04, 25 a 40%), conteúdo exato do contexto de falha da EEPROM (B-05, B-06) e resultados de bancada (I-09) são reconstruídos.
- Como a comissão conduziu os 39 dias (quem fez qual análise, quais ensaios, cronograma) não é documentado; a ordem e os prazos (relógio) são reconstruídos; os achados são do relatório.
- Contenção interina (congelar campanha, verificar lançador anterior) não está nas fontes lidas como ação documentada; é inferida.
- Os fatos G-04 a G-08 e D-11 derivam das recomendações R4, R9, R12, R13, R14, e não de descrição explícita da situação anterior.
- Não consegui ler o texto completo de Nuseibeh (1997) e a análise de Ladkin; o resumo "5x mais rápido" veio de resumo do relatório (finding 16).
- Nomes de empresas fornecedoras do SRI não foram confirmados e foram omitidos.
