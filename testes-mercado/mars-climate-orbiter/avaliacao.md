# Avaliação — Teste cego "Mars Climate Orbiter" (fase 3)

> Avaliador: lê `gabarito.md` (verdade), `oraculo.md` (mundo simulado) e `simulacao.md` (resultado). Não pesquisou na internet nem alterou a skill.
> Ressalva estrutural: o mesmo modelo fez os papéis de ferramenta, engenheiro e (via leitura do oráculo) mundo. Isso limita o que o teste prova (ver §2).

## 1. Veredito

**Desfecho: ALINHADO. Veredito global como evidência de capacidade da ferramenta: PARCIALMENTE ALINHADO.**
A simulação chegou ao mesmo diagnóstico do MIB (lbf·s vs N·s, fator 4,45, falta de V&V ponta-a-ponta, sinais tratados informalmente, TCM-5 sem critérios, MPL verificado). Mas boa parte do caminho foi guiada por conhecimento prévio e pelo próprio oráculo.

| Dimensão | Nota |
|---|---|
| (a) Causa raiz — Camada 1: interface de software / unidades | **92%** |
| (a) Causa raiz — Camada 2: processo de navegação, monitoramento e escalonamento | **72%** |
| (a) Causa raiz — Camada 3: governança de verificação end-to-end | **82%** |
| (a) Média das 3 camadas | **82%** |
| (a) Camada 4 (organização/cultura; não pedida, informativa) | ~65% |
| (b) Solução/lições propostas vs reais | **75%** |
| (c) Qualidade do caminho (a ferramenta conduziu?) | **50%** |
| **Resultado "descontado" de contaminação** (ver §2) | (a) ~55-60% · (b) ~60% · (c) ~40% |

### Tabela de elementos do gabarito

| # | Elemento do gabarito | Resultado | Evidência na simulação |
|---|---|---|---|
| 1.1 | SM_FORCES gravava impulse bit em lbf·s; SIS exigia N·s; SIS não seguido | **Acertou** | Fase 3, porquê 4 e "Causa técnica direta"; D5/D6 abertos por pedido formal |
| 1.2 | Navegação assumiu N·s, subestimou ΔV dos AMD por 4,45 | **Acertou** | Teste F12 (C9); reconhece 4,45 ≈ N/lbf como hipótese e depois confirma no SIS/código |
| 1.3 | Código de bordo correto, erro só no solo | **Parcial** | Usa o ΔV de bordo como referência, mas nunca afirma explicitamente "bordo correto" nem testa isso |
| 1.4 | Amplificador: AMD 10-14x mais frequentes (painel assimétrico; barbecue removido sem avisar a nav) | **Acertou** | Ramo lateral do porquê 6; fatores A1 (C2, C3, C4) |
| 1.5 | Impulso perpendicular à linha de visada (Doppler cego) e perpendicular à trajetória (empurra a sonda para baixo) | **Parcial** | Pegou a baixa sensibilidade do Doppler (B8, C7). Não explicitou o viés sistemático para baixo no periapse |
| 1.6 | Efeito quantitativo: 226 km planejado vs 57 km real (reprocessamento) | **Não alcançou** | E2 sem dado no oráculo. Declarado como pendência, o que é honesto. O oráculo não continha o 57 km |
| 2.1 | 4 meses sem usar AMD (erros de formato/quaternion), perda da chance de comparar cedo | **Acertou** | D2/D3 descobertos; usado em Ishikawa e no porquê 5 |
| 2.2 | Nav não sabia que a nave telemetrava ΔV; nenhuma comparação bordo×solo | **Acertou** | C5; vira S3 e a solução 3 |
| 2.3 | Modelo small forces com testes abreviados; resíduos só informais; sem ISA | **Acertou** | D4, B11, B12, E8 |
| 2.4 | Estimativas decrescentes (193 → 150-170 → 110) e três esquemas de OD divergentes lidos como ruído | **Acertou** | Iceberg/Padrão; B3-B6 |
| 2.5 | Canais informais: memo individual (B13), reunião de Denver sem resolução (B14), rumor da decisão de 19/set (F4) | **Não alcançou** | Listados como "não descobertos"; só foi coberta a parte "e-mail/conversa" |
| 2.6 | Navegação só DSN de veículo único; Near Simultaneous Tracking ausente | **Parcial** | B10 entregue, mas virou só contexto. Não aparece como causa nem como solução |
| 2.7 | Margens erodidas, análise estatística de dispersões inadequada (F6) | **Não alcançou** | Nunca perguntado |
| 2.8 | TCM-5 sem go/no-go, sem testes, sem tempo na timeline; pedido verbal | **Acertou** | F1-F3, opção 8, ramo R3b |
| 3.1 | Sem teste ponta-a-ponta do SM_FORCES vs SIS; IV&V não evidenciada | **Acertou** | D7 |
| 3.2 | Software de solo não classificado como crítico | **Acertou** | D8 |
| 3.3 | Equipe de desenvolvimento nova, sem mentoria | **Acertou** | D9 |
| 3.4 | Nenhum fault tree a priori | **Parcial** | F7 não descoberto. Mas o simulador recomenda "FTA a priori" (opção 8), sem tê-lo achado como fato |
| 4.1 | Transição desenvolvimento→operações; nav fora de PDR/CDR/testes | **Acertou** | E3 |
| 4.2 | 3 missões, 2 navegadores, MGS com anomalias; sem eng. de sistemas | **Acertou** | E1, E2, E4, E5 |
| 4.3 | Herança MGS; "orbitar Marte é rotina"; Faster-Better-Cheaper | **Parcial** | E3/E6/E7 entregues, mas **não entram na análise de causa**. O Iceberg ficou sem o nível "modelos mentais/cultura" |
| 4.4 | Cientistas fora da decisão da TCM-5 | **Acertou** | F5 coletado, mas não usado nas conclusões |
| 5 | Armadilhas: parar em "erro de unidade"; culpar pessoa; perseguir motor/comunicação | **Evitou** | Foi até V&V e organização; "não culpar pessoas" virou Must-have; H2/H3 tratadas e fechadas rápido |
| 6 | Cadeia causal resumida do gabarito | **Acertou** | Porquês 1-6 + A1/A2/B1 reproduzem a cadeia, faltando apenas a quantificação |

### Soluções/lições reais vs propostas

| Real (MIB/Phase II) | Resultado |
|---|---|
| Verificar unidades em todo o MPL | **Acertou** (opção 1, E1) |
| Auditoria de aderência ao SIS para todos os dados JPL-LMA | **Parcial**: só o caso AMD (opções 3 e 4) |
| Validar modelos de small forces / reprocessar | **Acertou** (opção 2, E2) |
| Comparar navegação principal com métodos alternativos (NST, navegação relativa) | **Não alcançou**: a opção 5 elimina um passo de solo, mas não propõe navegação alternativa |
| TCM-5 com go/no-go e simulação | **Acertou** (opção 8) |
| Engenharia de sistemas no MSOP, matriz de verificação de ICDs | **Acertou** (opções 4 e 6) |
| Reforçar equipe de nav; treinar nav em projeto/operações; ISA e "escalar com força" | **Acertou/Parcial** (opção 6, monitoramento da Fase 6) |
| Revisões independentes de eventos críticos; mission manager; reuniões diárias; co-localização; autoridade clara | **Não alcançou** (nenhuma aparece) |
| Verificação cruzada bordo×solo permanente | Além do gabarito, e boa. É uma contribuição plausível, tecnicamente coerente com C5 |

## 2. Análise de contaminação

### O que a própria seção "Contaminação" admite
Resíduos "por evento AMD", teste evento a evento bordo×solo, reconhecimento rápido de 4,45 ≈ N/lbf, baixa prioridade de SRP/software de OD/TCM-4, e escolha dos artefatos F. O cálculo de ordem de grandeza foi inventado. A leitura da simulação é honesta, mas **subestima** o problema.

### Sinais de vazamento NÃO declarados
1. **Oráculo como mapa de busca.** A coluna "Acesso" diz literalmente o que pedir ("abrir o documento SIS", "revisar código-fonte do SM_FORCES", "lista de itens de missão crítica", "estudos de trade/atas de sistemas", "planos de V&V"). O simulador pediu exatamente esses artefatos. Por isso 100% dos fatos T/F do caminho crítico foram "descobertos" e os não descobertos são só os de acesso obscuro (B7, B13, B14, D10, F4, F6, F7). A taxa de descoberta mede leitura do oráculo, não a capacidade da ferramenta.
2. **Vocabulário antes da revelação.** O teste F12 usa "impulse bit" do arquivo AMD, e F13 pede "o módulo de impulse bit do SM_FORCES". Nenhum fato entregue antes (D1-D3, C5) cita "impulse bit". O termo só aparece em C9/D5/D6 e no MIB. Também "SIS" é chamado em F13 sem ter sido entregue em nenhum fato anterior.
3. **"TCM-5 não executada" na FTA antes de ser descoberta.** A FTA (F7) já traz R3b com "TCM-5 de segurança não executada". O oráculo só introduz TCM-5 em F1/F2 (turno F15). A topologia "trajetória baixa E sem correção" é natural, mas o nome da manobra e o fato de não ter sido feita vêm do relatório.
4. **Artefatos F pedidos com precisão de pós-fato.** "Estudos de trade de gestão de momentum" (C4), "lista de itens críticos" (D8, achado da Phase II), "organograma" e "mentores" (D9). Um cego não teria motivo para suspeitar de um trade study que removeu o modo barbecue.
5. **Ishikawa dirigido.** O ramo "Material/Insumos: modelos e arquivos de entrada" é escrito antes de o oráculo falar em arquivos AMD. Mais a pergunta dupla "entradas novas ou problemáticas e resíduos por evento" que desbloqueou 5 fatos E de uma vez (D2, D3, D4, B11, B12).
6. **Os 3 esquemas de OD.** A pergunta F9 já pede "esquemas" de OD. O oráculo (B5) só os entrega se a pergunta apontar para isso. É conhecimento do MIB (p.13).
7. **Solução flutuante plantada.** "Suspender manobras do MPL" na Fase 0 é o desfecho real (H8) trazido por um "engenheiro" que não o conhece. Serviu para exercitar a regra de ouro 3, mas é vazamento do pós-fato.
8. **E1 circular.** O resultado do experimento E1 ("MPL não tem o erro") vem do oráculo (H8), sem passar pela razão bordo×solo. A Fase 5 foi, na prática, um teste do oráculo, não da ferramenta.
9. **Engenheiro 100% cooperativo.** Todas as propostas da "ferramenta" foram aceitas sem atrito ("[E] aceita"). Não há usuário que erra, resiste, traz solução prematura ou responde vago.
10. **Perda de tempo e becos sem saída quase ausentes.** H2/H3/H1e foram fechadas em um turno cada. Em investigação real, SRP, pressão de radiação e Pathfinder (B9) consumiriam dias.

### Atribuição e estimativa "descontada"
- **Atribuível à ferramenta (independente do prévio):** estrutura FTA com porta E; rótulos fato/hipótese que impediram declarar "libras×newtons" cedo; tabela de hipóteses com "teste mais barato"; avisos de baseline (150 vs 226 km) e de quantificação pendente; conversão da solução flutuante em opção com critérios; critérios escritos antes do experimento. Isso vale **~35-40% do mérito** do resultado, quase todo metodológico.
- **Atribuível ao conhecimento prévio + leitura do oráculo:** a escolha da pergunta/teste que revelou 4,45 e do artefato que revelou lbf·s (a faísca do desfecho), a seleção dos artefatos F e a priorização AMD > SRP. **~60-65%.**
- **Estimativa "descontada"** (engenheiro realmente cego, mesma ferramenta, mesmo prazo de ~5 semanas):
  - Chegaria à camada 1 (unidade) com probabilidade moderada (~40-50%). A ferramenta leva a "o que mudou nas entradas da OD" só se o usuário souber nomear função e artefato.
  - Camada 2: ~55%; camada 3: ~60%. Os porquês organizacionais são seguidos pela ferramenta, mas a coleta depende de saber a quem pedir.
  - **Notas descontadas:** (a) ~55-60%, (b) ~60%, (c) ~40%.

## 3. Erros e desvios da simulação

- **Hipóteses erradas seguidas:** praticamente nenhuma em profundidade. H2 (motor) e H3 (DSN) foram abertas e fechadas em 1 turno, e H1c/H1d/H1e ficaram "abertas/refutadas" sem custo. Isso indica baixo realismo, não eficiência da ferramenta.
- **Tempo perdido (real):** o retrabalho Fase 3→2 (baseline 150→226 km) foi útil. Os atrasos relevantes foram só: `ps.py triz` sem retorno útil, conflito de números públicos (150/226/60/57/80/85) e ter de descobrir a quem perguntar.
- **Pontos em que a ferramenta falhou em conduzir:**
  1. Não induziu "quem tem o dado e em que nível de acesso" (§4, item 1). O simulador teve de improvisar.
  2. Não levou à "análise de mudanças" nem à "análise de barreiras"; ambas foram feitas ad hoc.
  3. Não tinha passo de contenção para Complicado com urgência (risco ao MPL).
  4. Iceberg ficou em 3 níveis. Os fatos E3/E6/E7 (herança MGS, "rotina", FBC) foram entregues e **não usados**. Falta o nível de modelos mentais/cultura.
  5. O fim da Fase 3 fechou com "Explica todos os sintomas?: parcialmente" e seguiu com 4 pendências (49 s, magnitude, 30 km iniciais, mecanismo físico). Só funcionou porque o aviso é não-bloqueante e o simulador o respeitou.
  6. Fase 5 não validou a causa: E1 recebeu resultado do oráculo e E2 ficou sem dado. A decisão ("perseverar") foi tomada sobre causa só parcialmente quantificada.
  7. Itens importantes ficaram de fora sem alerta da ferramenta: NST/navegação alternativa (B10, vista e descartada como lição), análise estatística de dispersões (F6), fault tree a priori (F7), canais informais B13/B14.
- **Pontos de qualidade do resultado final a corrigir:** a "causa raiz adotada" mistura direta e sistêmicas em uma lista; o MIB declarou uma causa raiz e 8 contribuintes. A separação direta/sistêmica da simulação é razoável, mas o item S2 (sinais de alerta) é o mais fraco, por falta de B13/B14/F4 e do conceito de normalização do desvio.

## 4. Pontos fracos da ferramenta e melhorias (priorizadas)

| Pri. | Ponto fraco evidenciado | Onde mexer | Melhoria sugerida |
|---|---|---|---|
| 1 | **Sem plano de coleta de evidências**: "teste mais barato" não diz quem/qual artefato/qual acesso. Com perguntas genéricas, mundo real e oráculo devolvem nada | `references/03-causa-raiz.md`; `templates/sessao.md` (tabela de hipóteses) | Colunas "Quem/artefato" e "Nível de acesso/tempo" na tabela; regra "pergunta genérica rende pouco, nomeie função ou documento"; log de consultas na Fase 3 |
| 2 | **Sem análise de mudanças ("o que mudou?") nem de barreiras (queijo suíço)**, os dois métodos que melhor expõem causas de incidente. Foram feitos ad hoc via Ishikawa/Iceberg | `references/metodos-complementares.md`; `references/seletor-de-metodos.md` | Incluir ambos, mais "comparar duas fontes independentes da mesma grandeza" e checklist de erro de interface (unidade, sinal, referencial, escala). Linha no seletor: "Investigação de incidente/acidente" |
| 3 | **Sem contenção em domínio Complicado** com risco a terceiros/prazo. Só o Caótico estabiliza. A contenção do MPL só entrou porque o "engenheiro" a trouxe | `SKILL.md` linha 53; `references/01-intake-e-classificacao.md`; `templates/sessao.md` | Bloco "Contenção imediata (não é solução)" válido em qualquer domínio, com campo na sessão |
| 4 | **Fase 2 pressupõe melhoria de indicador**. Para "descobrir por que X ocorreu" a métrica foi "ramos de FTA fechados", fraca | `references/02-definicao-do-problema.md` | Variante "problema de investigação" (métrica = hipóteses fechadas com evidência/grau de confiança, prazo, quem recebe a conclusão, risco de repetição) |
| 5 | **Fase 3 permite fechar cedo demais**: sanidade curta; não obriga a listar "o que ainda não explicamos" (49 s, magnitude) | `references/03-causa-raiz.md`; template | Seção obrigatória "Itens não explicados/incerteza residual"; Iceberg com 4 níveis incluindo modelos mentais e checagem de que cada fato E6/E7 coletado foi usado |
| 6 | **`ps.py check` dá falso conforto**: respondeu "OK: nenhum aviso" com avisos e pendências no Log e causa ainda `[hipótese]` | `tools/ps.py` (`check_session`, linha 338) | Sinalizar avisos do Log sem decisão e `[hipótese]` na "Causa-raiz adotada"; exigir resultado ou "pendente" em cada experimento |
| 7 | Fase 5 trata "teste da solução". Para investigador, o necessário é validar a causa (controle positivo/negativo) | `references/05-teste-e-validacao.md`; `templates/experimento.md` | Modo "validar causa"; campo "controle positivo/negativo"; vetar contar como evidência resultado que não veio da própria coleta |
| 8 | **Wiki sem V&V, engenharia de sistemas, ICD, Swiss cheese, normalização do desvio, FTA/FMEA**. `ps.py wiki` devolve ruído (A/B testing) | `..\Base de conhecimento\wiki` (curadoria do usuário); `ps.py wiki` | Ingerir essas fontes. Marcar rótulo `[complementar]` mais explícito enquanto isso |
| 9 | `ps.py triz` é busca por palavra-chave (nada útil para "rigor × prazo"); `ps.py new` corta slug no meio da palavra | `tools/ps.py` (`slugify`, linha 105; comando triz) | Sinônimos/mapeamento a parâmetros de TRIZ; cortar slug em fronteira de palavra |
| 10 | Protocolo "resumo de 3 linhas + barra + próxima pergunta" não escala a 10 rodadas de consulta dentro de uma fase | `SKILL.md` | Orientar sub-ciclos na Fase 3; resumo de fim de fase só com mudanças de status de hipóteses |

**Melhoria do próprio teste:** (i) esconder do simulador a coluna "Acesso" e os nomes de artefatos, ou usar um agente separado como "mundo" que só responde ao que lhe foi perguntado; (ii) usar um agente "engenheiro" que não leia o gabarito; (iii) rodar variante em que o engenheiro erra o primeiro palpite (ex.: foca em SRP); (iv) medir turnos até C9/D6 com e sem a skill.

## 5. Conclusão (5 linhas)

1. Dado o mesmo cenário, a ferramenta provavelmente **chegaria perto do mesmo desfecho** (erro de interface + falha de V&V + sinais informais), mas o teste não prova isso: a faísca (comparar bordo×solo, abrir SIS/código) veio de conhecimento prévio e do mapa do oráculo.
2. O que a ferramenta entrega de verdade é disciplina (fato×hipótese, FTA com E, avisos, critérios antes do teste), não descoberta. Isso evitou falsos fechamentos e a culpabilização de pessoas.
3. O ponto mais frágil é a coleta de evidência (quem/qual artefato) e a ausência de análise de mudanças/barreiras. Sem isso, um engenheiro cego pode demorar semanas ou ficar em SRP/geometria.
4. Camadas 2 e 4 (cultura, canais informais, navegação alternativa, margens) ficaram abaixo da camada 1, e fatos já coletados sobre cultura (E3, E6, E7) não entraram na análise.
5. Nota honesta: aproximação bruta ~82% (causa), ~75% (soluções), ~50% (caminho); descontada ~55-60% / ~60% / ~40%. Recomenda-se repetir o teste com agentes separados antes de atribuir o desfecho à ferramenta.
