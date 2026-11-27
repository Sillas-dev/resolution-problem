# Avaliação (fase 3) — Samsung Galaxy Note 7 (teste cego)

> Base: `gabarito.md` (verdade), `oraculo.md` (mundo simulado), `simulacao.md` (resultado). Só leitura da skill/`ps.py` para citar arquivos. Sem pesquisa externa.
> Convenção: nota = proximidade com o gabarito, 0–100%. "Bruta" = como a simulação saiu. "Descontada" = estimativa se o simulador não conhecesse o caso e não tivesse lido o oráculo inteiro.

## 1. Veredito

**PARCIALMENTE ALINHADO.** O desfecho bruto é praticamente **ALINHADO** com o gabarito. A prova de que a *ferramenta* levaria lá é fraca, por causa de contaminação, de um oráculo generoso e de um caminho conduzido pelo operador.

| Dimensão | Nota bruta | Nota descontada (estimada) |
|---|---|---|
| (a) Causa raiz por camada | **78%** | **~45%** |
| (b) Solução/contenção | **80%** | **~60%** |
| (c) Qualidade do caminho (a ferramenta conduziu?) | **45%** | **~30%** |

### (a) Causa raiz por camada

| Camada | Bruta | Descontada | Justificativa curta |
|---|---|---|---|
| Fornecedor A / SDI (bolsa pequena, canto do negativo deformado) | 80% | 55% | Mecanismo, local e consequência corretos (X1/E5/R5). Perda: a simulação rotulou como "defeito de fabricação"; o gabarito (Exponent) diz **bolsa com volume insuficiente**, isto é, **projeto da célula**. |
| Fornecedor B / ATL (rebarba de solda do tab positivo) | 88% | 45% | Correto e literal do oráculo (X3/X4). Atribuição ao ramp-up da reposição ficou como hipótese (S9/Q4), como no gabarito (V-). |
| Projeto / margem de tolerância | 70% | 35% | Folga de teto nula, separador fino e alta densidade foram registrados como **agravante `[hipótese]`**, sem exigir que fosse causa oficial. Isso é o que o gabarito pede (§3). A simulação ainda disse que F6 "refuta como causa necessária". É razoável, mas passa do ponto: o gabarito deixa "sem resposta definitiva". |
| Processo (cronograma, validação, 1º recall) | 70% | 45% | Cronograma comprimido (N2–N4), aceitação por amostragem e qualificação insuficiente aparecem. O erro do 1º recall ("um fornecedor") foi **identificado como hipótese**, mas **reproduzido na ação** (ver §3). |

Média (a): bruta ≈ 78%, descontada ≈ 45%.

### Tabela elemento a elemento do gabarito

| Elemento do gabarito | Resultado | Evidência na simulação |
|---|---|---|
| Física: curto interno em pouch Li-ion, fuga térmica, separador fino nas duas famílias | **Acertou** | Fase 3, porquês 1–2; X4 e R5. O "separador fino" veio direto do oráculo (X4), não da análise. |
| A: bolsa pequena demais, enrolamento do negativo deformado no canto superior direito | **Acertou (parcial na natureza)** | "Canto do eletrodo negativo pressionado/deformado" (X1/E5). Classificou como defeito de fabricação, não de projeto de célula. |
| A: fita isolante ausente/ponta do negativo na curva (V-) | **Acertou (suporte)** | E5/E6 consultados. Sem peso causal, como no gabarito. |
| A: CT mostra o defeito (Consumer Reports) | **Acertou** | EXP-2: CT de células dos dois fornecedores pedido em 2/set. |
| A: falhou em pré-recall, B não tinha esse defeito | **Acertou** | X2. A simulação concluiu corretamente que o defeito de A não se repete em B. |
| B: rebarba de solda do tab positivo (~80 µm), perfura fita e separador | **Acertou** | H6 e X3. |
| B: pressão de produção (ramp-up) como contribuinte | **Acertou (hipótese)** | S9/Q4 rotulados `[hipótese]`; sem dado de qualificação. |
| B: versão chinesa já usava B sem relatos, o que mascarou o problema | **Parcial** | C7/S3 obtidos. A simulação tratou "sem relatos na China" como **confundido** (mercado, volume e versão colados), o que é uma boa leitura. Não ligou isso ao "mascaramento" do 1º recall. |
| Projeto: 3.500 mAh em 5,2 mm, folga de teto nula (V- / opinião) | **Acertou (como hipótese)** | D4/D5. Marcado `[hipótese com evidência indireta]`. Alinha com a nuance do gabarito. |
| Projeto: Samsung define a especificação da bateria (responsabilidade) | **Não alcançou** | Não aparece. O oráculo não contém a frase de D.J. Koh. |
| Processo: cronograma comprimido, iPhone 7 | **Acertou** | N2–N4 no Iceberg. Informação entregue pelo oráculo. |
| Processo: validação insuficiente (Samsung admite não "identificar e verificar") | **Parcial** | Regime de aceitação por amostragem (Q2). Q2 é **[R] (reconstrução do oráculo, não fato)**; a hipótese de processo se apoia em invenção do mundo simulado. |
| 1º recall: diagnóstico incompleto ("um fornecedor"), troca para ATL sem validar o novo | **Parcial** | Rotulou S5 como `[hipótese]` e avisou o risco em 14/set. Mas adotou "SDI" provisoriamente, escolheu a reposição ATL (opção 1+3+7) e o risco se materializou em 4/out. |
| Nuance: "falha de triagem estrutural comum" é hipótese de terceiros (Z8–Z10), não oficial | **Acertou** | Z10 lido como opinião; Iceberg marcou a estrutura como `[hipótese]`; descartou "causa comum necessária" via F6. |
| Comunicação/logística do recall (patch 60% sugerindo segurança, anúncio sem plano por país, FAA/EASA) | **Parcial** | Patch 60% usado como contenção E; não critica o risco de sinalizar "seguro". Voos e logística só como fatos do oráculo (X11–X16). Fora do foco técnico declarado. |
| Solução: suspensão, recall total, encerrar produção | **Acertou** | Opção A (13/out). Decisão do mundo (X15/X16), não da ferramenta. |
| Solução: patches de carga (60%→15%→bloqueio), desativação via rede/IMEI | **Parcial** | Patch 60% (E) sim. Desativação por IMEI/rede, caixas à prova de fogo e proibição em voo não foram propostas pelo engenheiro. |
| Solução: investigação formal com 3 terceiros (UL, Exponent, TÜV), revisão externa | **Acertou (contaminado)** | EXP-3 cita UL/Exponent/TÜV e 200 mil/30 mil **no desenho**, antes dos resultados. Ver §2. |
| Solução: "8-point Battery Safety Check" + Battery Advisory Group + treinamento | **Parcial** | Protocolo D com raio-X 100%, ciclagem, desmontagem, uso prolongado, auditoria externa. Conteúdo muito próximo (contaminado). **Battery Advisory Group** não apareceu. |
| Solução: produto seguinte com bateria menor e S8 atrasado (re-spin com margem) | **Acertou** | Opção C (re-spin com margem, "próximo produto"). |
| Metodologia da investigação (aparelho vs. célula avulsa, CT/raio-X, desmontagem, reprodução) | **Acertou (contaminado)** | EXP-3 A/B/C espelha F6 e a descrição do gabarito §5. |
| Dois mecanismos independentes | **Acertou** | Fase 3, porquê 3. |

## 2. Análise de contaminação

### Sinais que o simulador declarou (seção D)
Ele conhecia "duas causas, dois fornecedores, folga zero, rebarba, separador fino, 8 pontos". Isso moldou H5/H2 desde 2/set, o CT pedido para **os dois** fornecedores, a pergunta sobre margem de inchaço logo após E3, o desenho de EXP-3 e o protocolo da Fase 6. Os itens (a) a (f) da seção D são corretos e suficientes. A avaliação **acrescenta os pontos abaixo**.

### Vazamentos não declarados ou subdeclarados
1. **O oráculo foi lido inteiro, incluindo "Notas para o avaliador (não repassar ao engenheiro)"** (final de `oraculo.md`). Essa seção diz:
   - que existem **dois mecanismos distintos** (A: carcaça/bolsa; B: rebarba de solda);
   - quais itens são as "pegadinhas" 🔸 (folga de teto nula, ramp-up, células avulsas, ATL chinesa, TÜV, 92×96);
   - que os itens [R] são reconstruções.

   Sinal observável: a simulação lista como "descobertos" **todos os 🔸 relevantes** (C7, D5, D9, E3, Q2, S9, R1, F6, R4, C14) e usa o mesmo símbolo 🔸 no seu inventário (seção C). Pela regra do oráculo, 🔸 só sai se a pergunta "tocar exatamente o assunto". Acertar ~10 de 10 sem tentativa registrada de errar é improvável para quem não tem o mapa. Nunca é dito que esta seção foi lida.
2. **Consulta de ~90% do oráculo.** A lista de "consultados" cobre quase todos os IDs, exceto N5, D8, S8, Z2, Z11, R3 e Q5. Um engenheiro real não conhece o índice das perguntas que tem resposta. O oráculo funcionou como **mapa de busca**, não como mundo a explorar.
3. **Termos e números usados antes de serem apresentados.** Em EXP-3 (planejado em 3/out) aparecem "UL, Exponent", "TÜV para linha", "200 mil aparelhos/30 mil células" e a variante "sem tampa". Esses itens só existem no oráculo como resultado da investigação (F6/F7/R4, fase F5). A seção D cita só "espelha F6".
4. **Anacronismos no Iceberg de 13/out.** Cita X4 (separador fino; acesso `I`, só pós-investigação, meses depois) e R5/F6 no "porquê final". O texto marca "versão final", mas a coluna de 13/out já usa dados que o engenheiro, naquela data, não teria.
5. **Informação em F2 que no mundo real chegou só em jan/2017.** X1/X2 (CT com o canto deformado de SDI e sem deformação em ATL) estão liberados em ~14/set. Na realidade só foram públicos pela Consumer Reports/Samsung em jan/2017. O oráculo é **mais generoso que a história**: em 14/set a hipótese "SDI" ficou mais bem suportada do que estaria de fato.
6. **Arbitragens que protegeram a fidelidade à história**, não decididas pela ferramenta (seção D.3):
   - o CT pré-remessa "não detecta" a rebarba (oráculo X3 só em F4–F5, mas EXP-1 planeja CT de reposição);
   - a diretoria só age em 9–10/out;
   - Kentucky e o voo identificados como reposição via IMEI/ícone.
7. **Inconsistência interna da EXP-1.** "Remessa em ondas com kill-switch" (mitigação) vs. amostra "toda a reposição (≥500 mil EUA a partir de ~21/set)" e C10 (500 mil chegaram juntas). O kill-switch é nominal.

### Estimativa do resultado descontado
Decomposição aproximada do que levou ao desfecho bruto (≈78% em causa, ≈80% em solução):

| Fonte do acerto | Peso estimado |
|---|---|
| Conhecimento prévio do simulador e leitura das notas do avaliador (perguntas certas, H5/H2, desenho de EXP-3 e protocolo) | **~35–40%** |
| Generosidade do oráculo (X1–X4, F6, R2–R5 entregam o mecanismo e o veredito assim que o teste é pedido; X1 antecipado) | **~25–30%** |
| Método da ferramenta (Cynefin dividido, rótulos fato/hipótese, critérios pré-definidos, ≥5 opções, volta de fase) | **~30–35%** |

Resultado descontado: um engenheiro sem prévio conhecimento, seguindo só a skill, provavelmente:
- contém cedo (Caótico), mantém "um fornecedor" como hipótese e pede CT, mas só do suspeito (SDI);
- só descobre B após a falha de 4/out (CT da reposição);
- não monta o desenho completo de investigação (aparelho × sem tampa × célula avulsa) nem o protocolo multi-ponto detalhado.

Notas descontadas: causa ≈45%, solução ≈60%, caminho ≈30%. O erro do 1º recall teria sido **reproduzido com probabilidade alta**.

## 3. Erros e desvios da simulação

1. **Adoção provisória de SDI (14/set).** A hipótese foi marcada como `[hipótese]` com aviso, mas virou base do EXP-1 ("H1 dominante") e da escolha 1+3+7. O aviso foi registrado e ignorado; "decisão já tomada pela diretoria". A ferramenta **não preveniu** o erro do 1º recall: ela o **documentou e o reproduziu**. Se o aviso tivesse algum efeito, seria o critério de parada por 1 incidente (que funcionou em 4/out).
2. **A ferramenta evitou fechar na causa única apenas depois da refutação.** Em 13/out ampliou a multicausa. Esse ganho (volta de fase sem racionalização) é real.
3. **CT de amostra pequena na pré-remessa** (centenas) sem poder para ~10⁻⁵. O próprio simulador reconhece falso conforto; usuário seguiu "por prazo". A ferramenta tem o conceito (amostra, poder) mas sem aplicação a eventos raros (ver §4).
4. **Tempo perdido (mundo simulado):** 2/set a 14/set para CT; 21/set a 4/out sem sinal (C10); 5/out a 9/out entre recomendação de parada e ação da diretoria (X15); CT da reposição só em 12/out. Com um olhar diferente ("a reposição é o experimento", amostra e limites decididos antes), a janela 21/set–4/out poderia ter sido usada para CT em maior escala.
5. **Rotulagem A como "fabricação".** Perde a distinção do gabarito (A = projeto da célula, B = fabricação). Isso importa para a ação corretiva (revisar projeto de bolsa/enrolamento vs. controle de soldagem).
6. **Q2 [R] usado como evidência estrutural.** "Inspeção por amostragem, sem raio-X 100%" é reconstrução do oráculo ("não documentado publicamente") e sustenta a hipótese de processo. Rotulou como `[fato]` em Fase 3, porquê 4 ("Q2, S9, Q4 'sem dado'"), apesar de o oráculo marcar [R].
7. **Comunicação do recall quase fora do escopo.** O gabarito registra o patch de 60% como sinal ambíguo ("o aparelho seria seguro") e a ausência de plano por país; a simulação usou o patch como contenção E sem tratar esse risco.

## 4. Pontos fracos da ferramenta evidenciados e melhorias (priorizadas)

| # | Ponto fraco concreto | Arquivo | Melhoria |
|---|---|---|---|
| 1 | **Não força "é × não é / com × sem / o que mudou" nem "variáveis confundidas".** A ida a C7 (ATL/China) e D9 dependeu do operador. Em `03-causa-raiz.md` só há "comparar dois casos" (linha 46). | `references/03-causa-raiz.md`; coluna "Hipóteses de causa" em `templates/sessao.md` | Seção "Comparação estruturada" (é/não é, com/sem, o que mudou) e linha obrigatória "variáveis confundidas" na tabela de hipóteses. |
| 2 | **Fase 5 não cobre eventos raros de segurança** (exposição, regra dos três, liberação escalonada com kill-switch, quando o produto é o experimento). O critério foi improvisado. | `references/05-teste-e-validacao.md` (A/B e antes×depois, linhas 25–26 e 43); `templates/experimento.md` | Seção "Eventos raros e segurança" e campos de exposição/poder no template. |
| 3 | **`ps.py check` verifica só "seção preenchida"** (`PORTOES`, linhas ~311–335). Não pegou: baseline sem exposição, hipótese adotada sem nexo causal, 1 hipótese, ficha sem Sucesso/Falha/Inconclusivo. O aviso "hipóteses únicas" do SKILL.md (linha 70) **não existe em código**. | `tools/ps.py` | Regras de contagem: ≥2 hipóteses; "refutaria" preenchido; critérios de sucesso/falha/inconclusivo; aviso quando `causa adotada` aparece sem `[fato]` de nexo. |
| 4 | **Sem lugar na sessão para contenção em curso, evidências a preservar e decisões fora da esfera** (escalar com recomendação registrada). O modo Caótico existe na skill, mas o template o ignora; foi tudo para o Log. | `templates/sessao.md`; `references/01-intake-e-classificacao.md` | Seções "Contenção em curso" (ação/dono/data/verificação), "Evidências a preservar" e "Decisões fora da minha esfera". |
| 5 | **"Por que escapou?" só existe no 8D complementar (D4)**, não no fluxo principal. O simulador sugeriu "tornar explícito" (já está em `metodos-complementares.md`, linha 21, mas fora da base). | `references/03-causa-raiz.md`; `metodos-complementares.md` | Trazer "origem × detecção" para o passo de causa-raiz como par obrigatório. |
| 6 | **Falta de conteúdo de engenharia/qualidade/recall na wiki**; os métodos usados (8D, FTA, Ishikawa, Pareto) são `[complementar]`. | wiki da Base de conhecimento (`PS_WIKI_DIR`) | Ingerir 8D, FMEA, FTA, Ishikawa, is/is-not (Kepner-Tregoe) e contenção/recall. |
| 7 | **`dominio_cynefin` aceita um valor só** (`ps.py`, linhas ~293–316), mas a skill manda classificar partes. | `tools/ps.py` | Aceitar lista/`partes:` e validar presença em `check`. |
| 8 | **`ps.py triz` devolve nomes de parâmetros** em vez de princípios (relato do simulador). | `tools/ps.py`; `references/triz-40-principios.md` | Devolver princípios sugeridos pela matriz. |
| 9 | **Nenhum passo "o que mudaria minha decisão? / decisão reversível enquanto a evidência não chega"** (CT em semanas, ciclagem em meses). Teria questionado o compromisso com ATL. | `references/04-solucoes.md` / `SKILL.md` | Adicionar a pergunta "qual opção é reversível até a evidência X chegar?" na matriz. |
| 10 | **Aviso de gate não impede erro operacional.** O aviso de 14/set ("reposição ATL pode repetir o problema") não tem seguimento obrigatório (plano de contingência, gatilho de reversão). | `SKILL.md` (portões) | Quando houver aviso de risco, exigir "gatilho de reversão + dono". |

**Melhoria de teste (não da ferramenta):** separar `oraculo.md` das "Notas para o avaliador", ou entregar ao simulador uma cópia sem essa seção; sorteio de perguntas ou resposta com latência ("semanas") para limitar a consulta total; rodar com um modelo/sessão que não conheça o caso.

## 5. Conclusão (5 linhas)

1. O desfecho bruto bate com o gabarito: dois mecanismos de célula (A: canto do negativo; B: rebarba do tab), margem de projeto como agravante hipotético, processo/cronograma como camada estrutural, e solução A+E+D+C.
2. O acerto vem em boa parte do oráculo (que entrega CT e investigação quando o teste é pedido) e do simulador, que leu as notas do avaliador e conhecia o caso.
3. A ferramenta contribuiu com método: dividir o Cynefin, rotular fato/hipótese, critérios pré-definidos e volta de fase. Mas **não evitou o erro do 1º recall**, que foi reproduzido (SDI provisória, reposição ATL) e só corrigido depois da falha de 4/out.
4. Sem prévio conhecimento, o resultado esperado é parcial: contenção correta, causa multicausal reconhecida só após a falha da reposição, protocolo e investigação menos específicos.
5. Respondendo à pergunta: **chegaria perto do mesmo desfecho técnico, tardiamente e por um caminho mais caro**; a ferramenta precisa de "é × não é", de eventos raros na Fase 5 e de `check` com regras reais para conduzir, não só registrar.
