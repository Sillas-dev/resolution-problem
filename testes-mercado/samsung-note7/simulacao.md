# Simulação cega — Samsung Galaxy Note 7 (fase 2)

> Simulador: um único modelo encarnando (1) a ferramenta `/resolver-problema` seguindo `SKILL.md` e (2) o engenheiro de qualidade da época, que só sabe o que `oraculo.md` permite. Data simulada: 1/set/2016 a 13/out/2016, com um epílogo de investigação formal (meses depois).
> Não foram lidos `gabarito.md`, outros casos, nem fontes externas. `ps.py case-close` **não** foi executado. A sessão foi criada com `ps.py new` (id 2026-11-02-004) e movida para este arquivo (removida de `sessoes/`).

Conteúdo: **(A)** sessão completa no template · **(B)** transcrição resumida ferramenta↔engenheiro com os fatos do oráculo consultados · **(C)** fatos consultados × não consultados · **(D)** Contaminação · **(E)** Observações sobre a ferramenta.

---

# (A) SESSÃO

---
id: 2026-11-02-004
titulo: "Note 7 superaquecendo e pegando fogo (simulação cega)"
criado: 2026-11-02
fase: 6
status: em-teste
dominio_cynefin: Desordenado
tags: [recall, bateria, seguranca-produto, simulacao-cega]
---

# Note 7 superaquecendo e pegando fogo (simulação cega)

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> Datas = data simulada do engenheiro (qualidade/engenharia de produto, Samsung). Entre colchetes `(ID)` = fato do oráculo consultado.

## Resumo bruto do problema
"Desde 24/ago circulam fotos e vídeos de Note 7 queimados (Coreia, China, outros). Dia 31 a gente atrasou os envios na Coreia para 'testes adicionais'. Até hoje [1/set] são 35 casos conhecidos em uns 2,5 milhões de aparelhos, os relatos falam em aparelho pegando fogo durante a carga. Não sabemos a causa." (C1, C2, C3)

## Contexto
- Quem é afetado: usuários do Note 7 (risco de queimadura/incêndio em casa, carro, quarto); a Samsung (imagem, custo, calendário). [fato]
- Onde acontece: 35 casos: 17 Coreia, 17 EUA, 1 Taiwan (fonte única, baixa confiança). Vídeos da China circulam, sem caso confirmado em unidade chinesa (ver Fase 3). (C3, C1)
- Quando começou / frequência / padrão no tempo: 1º relato 24/ago, 5 dias após a venda nos EUA (19/ago). Idade do aparelho e nº de ciclos dos casos: **sem dado** (C9). Vendas começaram escalonadas por país. (N1, C1)
- Impacto: 35/2,5 mi ≈ **14 por milhão** [cálculo, sobre unidades vendidas/ativadas, sem normalizar por tempo em serviço]. Samsung diz "<0,1%" (cota frouxa). Risco à segurança de pessoas; recall custaria ordem de US$ 1 bi (estimativa de analistas, depois). (C3, N8)
- Urgência / prazo: risco crescendo a cada unidade vendida/em uso; iPhone 7 sai em 7/set; pressão interna para manter calendário. (N2)
- O que já foi tentado: adiamento de envios na Coreia para testes adicionais (31/ago). Nada além. (C2)
- Evidências e dados disponíveis: aparelhos queimados podem ser recolhidos para análise; não há análise ainda. Sem dados estruturados de falha por lote/fornecedor/idade. (C9)
- Quem decide / esfera de influência: engenheiro de qualidade/produto: pode pedir análises, levantar dados com Compras/Qualidade/Serviço/Projeto e **recomendar** contenção. Decisão de parar vendas/recall é da diretoria.
- Soluções flutuantes: (1) "recolher tudo"; (2) "é o carregador do consumidor, basta orientar" (rumor Z1); (3) "é só software, limitar a carga" (Z3). → entram na Fase 4 como opções, não como ponto de partida.
- Casos parecidos já resolvidos (`ps.py casos "bateria superaquecimento"`): nenhum (índice vazio). Wiki (`ps.py wiki "bateria"`, "qualidade defeito", "segurança recall"): **nada sobre baterias, qualidade industrial ou recall**; só métodos genéricos ([[Cynefin Framework]], [[Problem and Solution Trees]], [[Systems Thinking]], [[Lean Startup]]).

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral): **Desordenado → dividido em partes** (a ferramenta divide, não classifica o todo).
- Partes do problema em domínios diferentes:
  - **Contenção/segurança do usuário em campo = Caótico** (dano pode crescer agora, sem tempo de analisar; ~2,5 mi de unidades em uso). Modo: agir → estabilizar → sentir.
  - **Causa técnica = Complexo-para-Complicado** (especialistas não apontam a resposta hoje; evento raro, 2 fornecedores, muitas variáveis). Modo: hipóteses concorrentes + sondas em paralelo + análise de especialista; **não** forçar cadeia linear.
  - **Comunicação/reputação = Complexo** (reação de mercado e reguladores só se vê agindo). Fora do foco técnico desta sessão.
- Zona Stacey: objetivo claro (nenhum incêndio), como fazer **incerto** → Complicado/Complexo. (Stacey está como draft na wiki; só triagem.)
- Modo de ação decorrente: **estabilizar antes de investigar** (desvio de percurso registrado no Log): contenção na Fase 1, investigação em paralelo, definição formal (Fase 2) feita já com a contenção em curso.
- Métodos propostos para o percurso (e decisão do usuário):
  - Contenção: roteiro **8D** D0–D3 `[complementar — fora da base]` — *aceito* (formato conhecido pela Qualidade).
  - Definir: [[Problem Definition Process]] + tabela sintoma×problema. *Aceito.*
  - Causa-raiz: **FTA simples** `[complementar]` (combinações E/OU) + **Ishikawa 6M** `[complementar]` + "comparar casos com/sem falha" (da [[Systems Thinking]]/03-causa-raiz) + **sondas safe-to-fail** ([[Cynefin Framework]]); **Pareto** `[complementar]` proposto mas *recusado pelo usuário por ora*: não há dados de ocorrência por categoria (C9).
  - Soluções: matriz + ERRC ([[Estratégia do Oceano Azul]]) + TRIZ se houver contradição capacidade×segurança.
  - Teste: antes×depois com coorte (sem grupo de controle possível) + monitoramento.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Note 7 queimando durante a carga | sintoma | 35 casos (C3), vídeos (C1); "durante a carga" (C2) |
| Risco de ferir usuários e perder a confiança no produto | problema | CPSC depois confirmaria queimaduras e danos materiais (C6, 15/set) |
| "É o carregador de terceiros / mau uso" | causa **[hipótese]** (rumor Z1) | nenhuma; há relatos com carregador original |
| "É o software de carga" | causa **[hipótese]** (rumor Z3) | nenhuma |
| "É a bateria de um fornecedor" | causa **[hipótese]** (corrente interna) | ainda não medida |
| "Recolher tudo" / "limitar a carga" | solução disfarçada | — |
| "É tudo viral/fraude" | causa **[hipótese]** (rumor Z4) | contestada: casos individuais, CPSC depois confirma |

### Declaração de necessidade
Buscamos **eliminar o risco de superaquecimento e incêndio dos Galaxy Note 7 (em campo e produzidos daqui para frente) e identificar o(s) mecanismo(s) de falha com evidência**, para que nenhum usuário seja ferido e o produto volte a ser seguro de usar, medido por **incidentes confirmados de fumaça/fogo por milhão de unidades-semana em serviço (meta: zero; baseline ≈ 14 por milhão de unidades vendidas, ~2 semanas de venda)**. *Aprovada pelo usuário em 2/set após um ajuste (retirou "trocar bateria" que ele havia escrito: solução embutida).*

### Must-have / Nice-to-have
- Must: segurança do usuário primeiro; preservar evidências (guardar toda unidade queimada/devolvida); não declarar causa sem evidência; comunicação honesta com reguladores.
- Nice: manter calendário de vendas (iPhone 7 em 7/set); custo do recall mínimo; reaproveitar a plataforma Note 7.

### Métrica e baseline
- Métrica: incidentes confirmados de fumaça/fogo/superaquecimento por milhão de unidades-semana. Passa nos 3 As? **Acionável** (liga a mudança ao efeito), **acessível** (contagem), **auditável** (CPSC/serviço/imprensa — mas **subnotificação provável** [hipótese]).
- Baseline: 35 casos / ~2,5 mi unidades (C3) = 14 por milhão **por unidade vendida**, **sem tempo em serviço** (denominador impreciso; expos. média ~1–2 semanas porque as vendas começaram 19/ago) [cálculo; confiança baixa]. Primeira ação de medição: pedir ao Serviço a idade e nº de ciclos de cada caso (C9 diz que não existe dado estruturado).
- **Aviso emitido (Fase 2):** baseline sem normalização por exposição e sem segmentação (fornecedor/lote/mercado). *Risco:* qualquer queda futura pode ser só efeito de menos tempo em serviço. *Decisão do usuário:* seguir assim e começar a coletar idade/ciclos/lote (registrado no Log).

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA simples `[complementar]` para estruturar o evento "célula entra em fuga térmica no aparelho" (OU: célula defeituosa · aparelho estressa a célula · carga/eletrônica · abuso/ambiente · E: defeito latente + estresse); Ishikawa 6M `[complementar]` para varrer as categorias; comparação "com falha × sem falha" ([[Systems Thinking]]/03); sondas em paralelo ([[Cynefin Framework]]); Iceberg ([[Systems Thinking]]) na volta de fase, depois dos incidentes de reposição. 5 Porquês só depois, com elos `[fato]`.

### Iceberg (eventos → padrões → estrutura) — preenchido na 2ª passada (13/out)
- **Evento:** células pouch entrando em curto interno e fuga térmica no aparelho (original e reposição).
- **Padrão:** raro (ordem de 10 por milhão), aparece em **dois fornecedores com defeitos distintos**, dentro e fora da carga, com carga rápida ou normal, original ou terceiros; reposição acelerada falha depois de ~2 semanas em campo.
- **Estrutura `[hipótese com evidência indireta]`:** projeto de bateria sem margem (3.500 mAh em 5,2 mm, sem folga de teto, separador fino) + cronograma comprimido (antecipado em 2015 e ~10 dias mais cedo em 2016) + regime de aceitação que pega só o que a amostragem pega (inspeção de recebimento por amostragem, sem CT 100%) + ramp-up de reposição sem qualificação formal. (D1, D4, D5, N2, N3, N4, Q2, S9, Q4, X4)

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência) — versão final
1. Por que o aparelho pegou fogo? → Fuga térmica da célula. `[fato]` (E1: dano concentrado na bateria, sem outro ponto de origem).
2. Por que a célula entrou em fuga térmica? → Curto interno entre eletrodos. `[fato]` (R5 UL: sinais de curto interno; X4: cobre fundido/curto na região do tab positivo; X10: "anodo e catodo em contato").
3. Por que houve curto interno? → Dois modos de defeito de fabricação, um por família de célula: **(A)** canto superior direito do eletrodo negativo deformado/dobrado e pressionado contra a bolsa (células SDI originais: X1, E5, R5); **(B)** rebarba alta/pontiaguda na solda do tab positivo atravessando a fita e o separador (células ATL de reposição: X3, X4). `[fato]` quanto à existência; `[hipótese]` quanto à taxa relativa (X5 sem dado).
4. Por que os defeitos chegaram ao campo? → Células com defeito raro passaram a inspeção de recebimento por amostragem (sem CT 100%) e a qualificação; a reposição foi acelerada. `[fato]` (Q2, S9, Q4 "sem dado de qualificação") + `[hipótese]` de que o prazo comprimido contribuiu (N3, N4).
5. Por que o sistema não tolerou o defeito raro? → Sem margem no projeto (folga de teto nula, separador fino, alta densidade). `[hipótese]` parcialmente apoiada (D4, D5, X4); **F6 mostra que a célula avulsa falha igual ao aparelho**, então a falta de folga **não é causa necessária** (agravante não comprovado).

### Hipóteses de causa
Tabela inicial (2/set) e status em 14/set, 3/out e 13/out e depois da investigação formal.

| Hipótese | Confirmaria | Refutaria | Teste mais barato | Status (evolução) |
|---|---|---|---|---|
| **H1** Defeito de fabricação na célula (lote/processo) | casos concentrados num fornecedor/lote; anomalia interna visível em célula não queimada do mesmo grupo | casos nos dois fornecedores com célula sã | segmentar casos por fornecedor/mercado (PP, dias); CT/desmontagem de células novas **dos dois** fornecedores (semanas) | 2/set aberta → 14/set **forte para SDI** (S1–S3, C7, X1, X2) → 4/out **insuficiente como causa única** (reposição ATL falha) → 13/out **ampliada**: defeito de célula nos 2 fornecedores, modos diferentes (X3) |
| **H2** O aparelho tensiona a célula (compartimento/folga/adesivo/térmico) | folga nula; abaulamento em devolvidos; falha reproduz no aparelho e não na célula avulsa | célula avulsa falha igual; alívio de pressão não muda | desenhos mecânicos (dias); inspecionar devolvidos (dias); aparelho × sem tampa × célula avulsa (meses, `I`) | 14/set aberta (D4/D5/E3 compatíveis) → **depois da investigação formal: refutada como causa necessária** (F6); permanece como agravante `[hipótese]` |
| **H3** Carga/eletrônica/software (BMS, firmware, carga rápida/sem fio) | falha só durante carga; padrão por versão de FW; logs anômalos | falhas fora da carga; sem padrão por versão; medições normais | logs de carga, versões de FW (dias) | 14/set **enfraquecida** (C4, F1, F3, F5) → **refutada como causa observada** pelo laboratório independente (F7, F8) |
| **H4** Uso/carregador de 3os/ambiente/fraude | concentração em carregador não original; casos sem prova | casos com carregador original; confirmação oficial | perguntar ao Serviço o carregador de cada caso; checar reguladores | 14/set **enfraquecida** (C4, C6, F2, F5) — fração não divulgada, mas casos com original existem |
| **H5** Combinação E: defeito latente raro na célula **e** estresse/margem do aparelho | falha só com os dois; sem falha de célula sã; sem falha de célula defeituosa fora do aparelho | célula defeituosa avulsa falha igual | desenho do teste de H2 (célula avulsa × aparelho) | aberta até F6 → **não necessária** (célula avulsa falha em taxa semelhante) |
| **H6** (criada 5/out) Falha independente nas células ATL de reposição (qualidade do ramp-up) | CT de células de reposição novas mostra defeito diferente do de SDI | CT limpo | CT de amostra de reposição nova (dias) | **confirmada em parte** (X3: rebarba no tab positivo em algumas células) |

### Testes de sanidade
- Explica todos os sintomas?: **Camada técnica sim** (curto interno explica fogo em carga, fora da carga, com qualquer carregador, nos dois fornecedores). **Não explica** por que só uma fração ínfima falha nem por que a reposição demorou ~2 semanas (X5 sem dado).
- Remover a causa remove o problema?: o teste cru foi a reposição ATL: **não removeu** (4/out). Por isso a causa "SDI" foi rejeitada como única. A causa de camada de processo (qualificação/aceitação/margem) só será testada pelo novo protocolo.
- É acionável?: sim — qualidade de entrada, qualificação, margem de projeto, ramp-up são decisões da empresa.
- Evita culpar pessoa/fornecedor?: **exige disciplina**: "um fornecedor" (S5, Z6) é culpa de terceiros e foi o que fechou cedo demais; a causa adotada é de processo e dos dois fornecedores com a Samsung, não de uma empresa.

### Causa-raiz adotada
**Em 14/set (provisória, 1º recall em curso):** "defeito de fabricação nas células SDI (canto do eletrodo negativo pressionado/deformado), possivelmente agravado por folga de teto nula do compartimento". `[fato]` CT mostra deformação em parte das células SDI e não em ATL; `[hipótese]` nexo causal com os incêndios e papel da folga. **Aviso emitido** (ver Log): H2 e H5 não refutadas; reposição com ATL é o teste da causa.

**Em 13/out (após falha da reposição):** descartada a causa única. Adotada **multicausa em duas camadas**:
1. *Mecanismo* `[fato]`: curto interno por dois defeitos de fabricação de célula distintos (A: canto negativo em SDI; B: rebarba do tab positivo em ATL de reposição), com separador fino nas duas famílias.
2. *Por que escapou e por que não havia tolerância* `[hipótese]`: regime de qualificação/aceitação de célula incapaz de ver defeitos raros (amostragem, sem CT 100%, sem protocolo estruturado de segurança de bateria), cronograma comprimido e ramp-up da reposição, sobre um projeto de bateria sem margem.

**Depois da investigação formal (meses):** F6 (célula avulsa falha igual), F7/F8 (eletrônica e recursos novos sem efeito), R2 (reproduzido em laboratório sem defeito de software/hardware de projeto), R4 (TÜV: linha de montagem sem fragilidade) → o mecanismo está na **célula**; a camada de processo/margem segue `[hipótese com evidência indireta]`.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Duas passadas. **Passada 1 (15/set)** — reposição: espelhar a árvore (causa → solução) + matriz; ERRC (eliminar antes de somar). **Passada 2 (7–13/out)** — após falha: ERRC (inclui "eliminar o produto") + TRIZ para a contradição capacidade×margem de segurança + matriz. Tudo registrado como `[[Estratégia do Oceano Azul]]`, `[[TRIZ]]`, `[[Problem and Solution Trees]]`.

### Contradições (melhorar A piora B)
- Quero **mais capacidade (3.500 mAh) e carga rápida em 5,2 mm, bateria não removível e IP68** (A), mas isso **reduz a margem de segurança** (folga de inchaço, espessura do separador, tolerância a defeito de célula) (B). Contradição técnica. `ps.py triz "aumentar capacidade da bateria piora a margem de segurança"` devolveu só parâmetros ("Volume de objeto estacionário", "Potência") — pouco útil; abstração manual: **Ação prévia/amortecimento prévio** (reservar margem no projeto), **Segmentação** (detectar célula ruim antes de montar — inspeção 100% por lote), **Retroalimentação** (monitorar sinais de curto interno). `[[TRIZ]]` com a ressalva de que os 40 princípios vêm de patentes físicas.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
Passada 1 (reposição, 15/set): (1) recall com troca global por unidades com células ATL (já em curso); (2) trocar só a bateria nas unidades recolhidas (reparo/recondicionamento; custo menor, N8); (3) atualização de software limitando a carga a 60% nos aparelhos não devolvidos (F4) — **contenção**; (4) comunicado "use carregador original/não carregue à noite" (solução flutuante Z1 — remendo); (5) **não fazer nada** além de comunicado; (6) **eliminar o produto** (recolher e não repor, reembolso); (7) reposição ATL **com** CT de amostra ampliada e remessa escalonada.
Passada 2 (13/out): (A) encerrar produção e fazer recall total com reembolso/troca por outro modelo; (B) continuar reposição ATL com CT 100% e auditoria de fornecedor (remendo sobre causa não consolidada); (C) re-spin com margem (folga de teto, separador, menor densidade) — leva meses, não salva o lote vendido; (D) protocolo de qualificação e aceitação de baterias multi-ponto para todo produto futuro; (E) manter 60% e ampliar a todos os mercados como contenção; (F) não fazer nada (rejeitada: dano contínuo).

### Matriz de priorização (passada 2, 13/out; 1–5, 5 = melhor)
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| A. Encerrar + recall total | 5 | 3 | 2 | 2 | 4 | 16 |
| B. Reposição ATL + CT 100% | 2 | 3 | 4 | 3 | 2 (repete risco) | 14 |
| C. Re-spin com margem | 4 | 2 | 4 | 2 | 4 | 16 |
| D. Protocolo multi-ponto de aceitação/qualificação | 4 | 4 | 4 | 3 | 5 | 20 |
| E. Limite 60% global (contenção) | 3 | 5 | 2 | 4 | 3 | 17 |
| F. Não fazer nada | 1 | 5 | 1 | 5 | 1 | 13 |

(Passada 1 produziu matriz própria que favoreceu a opção 7, "reposição ATL com amostra de CT ampliada e escalonada".) A nota **orienta**, não decide; efetividade de B é baixa porque a causa de camada 2 não é tratada (remendo).

### Solução(ões) escolhida(s)
- **15/set (passada 1), escolha do usuário:** opção 1+3+7 — reposição ATL escalonada com CT ampliado, mais limite de 60% nos não devolvidos.
- **13/out (passada 2), escolha do usuário:** **A + E como contenção imediata; D agora; C para o próximo produto** (opção B rejeitada como remendo). Aceitação: o usuário observou que A depende da diretoria e foi decidida pelo mundo (X15/X16).

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
**Piloto de reposição (16/set–3/out):** reposição escalonada em ondas com monitoramento semanal e critério de parada. **Novo protocolo (pós-13/out):** aplicar CT 100% + medições elétricas a um lote real de células de cada fornecedor antes de montar (pré-piloto; sem resultado no oráculo).

### Experimentos
Fichas resumidas (modelo `templates/experimento.md`).

**EXP-1 — Reposição com células ATL (piloto em campo, 20/set).**
1. Hipótese: Supomos que trocar as unidades originais por unidades com células ATL e inspeção reforçada fará cair a taxa de incidentes para próximo de zero nas unidades de reposição, porque H1 (defeito de canto nas células SDI) é a causa dominante. Salto de fé: **valor** (o produto de reposição é seguro?).
2. Tipo: antes×depois com coorte (sem controle possível; produto é de segurança). Mitigação de risco: remessa em ondas, ícone/embalagem de identificação (Q3).
3. Métrica: incidentes confirmados por milhão de unidades-semana. Baseline: ≈ 14 por milhão por unidade vendida (exposição média ~1–2 semanas), de 35/2,5 mi. Apoio: nº de relatos em reposição vs originais; reclamações de inchaço/calor.
4. Critérios (escritos em 19/set, antes): **Sucesso** = zero incidentes em ≥ 500 mil unidades de reposição por ≥ 4 semanas de serviço (≈ 2 mi unidades-semana → limite superior 95% pela regra dos três ≈ 1,5 por milhão unidade-semana [cálculo], uma ordem abaixo do baseline). **Falha** = ≥ 1 incidente confirmado de fumaça/fogo em unidade de reposição → **suspender distribuição** e voltar à Fase 3. **Inconclusivo** = zero incidentes mas < 4 semanas de exposição → seguir, **sem declarar a solução confirmada**.
5. Amostra: toda a reposição (≥ 500 mil nos EUA a partir de ~21/set). Duração: 4 semanas desde a chegada (até ~19/out).
6. Coleta: Serviço/Qualidade (dono: gerente de Qualidade) consolida semanalmente relatos + CPSC + imprensa; registro em planilha da Qualidade (campos: data, país, nº de série/IMEI, condição, carregador, idade). O assistente não escreve script de coleta.
7. Riscos/limite de dano: reposição que falha → pessoas feridas. Parada pré-definida acima. Em paralelo: CT em amostra de células de reposição **antes** da remessa (n = algumas centenas; **não** detecta defeito de ordem de 1 em 10⁵ — registrado na ficha).
8–9. Execução e resultado: reposição chegou às lojas ~21/set; **zero incidentes conhecidos até 3/out** (C10) = 12 dias de serviço → **inconclusivo pelo critério** (abaixo de 4 semanas). 4/out: aparelho de reposição pega fogo em casa (C11); 5/out: fumaça em voo (C12) → **falha por critério**.
10. Decisão: **parar a distribuição e voltar à Fase 3** (recomendação escalada em 5/out; a diretoria só agiu em 9–10/out, linha do tempo do mundo, X15). Aprendizado: o critério detectou a falha, mas o teste foi o produto em campo; o CT de amostra pequena não protegeu (rever amostra).

**EXP-2 — CT/raio-X de células (X1/X2 em 2/set; X3 em 5/out).** Hipótese: Supomos que células de unidades originais não queimadas de SDI mostram defeito interno que as de ATL não mostram, porque H1. Tipo: sonda safe-to-fail destrutiva (amostra de células novas e devolvidas, ambos fornecedores). Critério antes: **sucesso** = diferença visível e repetível entre os grupos; **falha** = nenhuma diferença; **inconclusivo** = achado em < 10% da amostra sem repetibilidade. Resultado: X1/X2 → diferença no canto (SDI) → H1 "forte". A repetição em 5/out em células de reposição → X3.

**EXP-3 — Investigação formal de causa comum (iniciada 3/out; resultados meses depois).** Hipótese: Supomos que, se o aparelho (H2/H3/H5) é causa necessária, células avulsas falharão menos que aparelhos completos; se a célula é o problema, falharão igual. Tipo: A/B/C (aparelho completo × aparelho sem tampa × célula avulsa) em volume (200 mil aparelhos/30 mil células, escala do esforço) com laboratórios independentes para eletrônica/carregadores (UL, Exponent), TÜV para linha. Critérios antes: sucesso (H2 sustentada) = taxa de falha de célula avulsa ≪ aparelho; falha = taxa semelhante; inconclusivo = < N falhas observáveis. Resultado: ver "Resultados".

### Resultados (resumo)
- Passada 1: EXP-1 falhou em 4/out por critério pré-definido; EXP-2 deu o achado mais forte antes do recall (14/set).
- EXP-3 (pós-13/out): células avulsas falham em taxa semelhante aos aparelhos (F6); eletrônica/carregadores/recursos novos sem efeito (F7, F8); lab reproduz o incêndio sem defeito de software/hardware de projeto (R2); TÜV não achou fragilidade na linha de montagem (R4); UL examinou 5 aparelhos: curto interno, deformação do canto (R5); destrutiva de reposição: cobre fundido/curto no tab positivo, separador fino nas duas famílias (X4).
- Não obtido (sem dado): taxa de células anômalas por lote/fornecedor (X5); resultado do piloto do novo protocolo.

### Decisão (perseverar / pivotar / parar)
- EXP-1: **parar** a distribuição e **voltar à Fase 3** (a causa estava incompleta).
- Plano: **pivotar** para multicausa; **perseverar** em A+E+D; C para o próximo produto. Não declarar solução da causa de camada 2 até o novo protocolo ser medido.

## Fase 6 — Reter e aprender (R)
### Monitoramento
| Indicador | Limiar | Frequência | Responsável | Ação quando desviar |
|---|---|---|---|---|
| Incidentes confirmados de fumaça/fogo em qualquer produto com bateria pouch nova | ≥ 1 | semanal nas 8 primeiras semanas, depois mensal | Qualidade de produto | suspender remessa daquele lote, preservar unidade, abrir análise (CT + destrutiva) em 48 h |
| % de células com anomalia no CT de entrada (por lote/fornecedor) | acima de baseline medido no pré-piloto | por lote | Qualidade de recebimento | segregar lote; auditar fornecedor |
| Abaulamento/inchaço reportado por Serviço (semanas de uso) | qualquer aumento vs. baseline do Serviço | mensal | Serviço | cruzar com lote; análise de devolvidos |
| Tempo entre recebimento de reclamação e decisão de contenção | > 7 dias | por incidente | Diretoria de Qualidade | revisão do rito de decisão |

### Automação / padronização (opcional)
Padronização, não automação: protocolo escrito de qualificação e aceitação de célula (raio-X em 100% das células de lotes novos, medição elétrica de curto lento, ciclagem estendida, desmontagem amostral, teste de uso prolongado em aparelho completo, auditoria externa de processo), **antes** de qualquer produto com ramp-up acelerado. Alerta e transbordo para humano quando o CT automático falhar. (Detalhe do protocolo = design do engenheiro; ver Contaminação.)

### Resultado final
Em ordem cronológica: contenção com recall global 2/set (X10); 1ª causa adotada "um fornecedor" (14/set); reposição ATL em 21/set; incidentes em reposição 4–13/out; produção encerrada 11/out; recall total 13/out (X15/X16). Métrica final não é "zero": os incidentes continuaram na reposição até o encerramento. Causa-raiz técnica identificada com evidência (dois modos de defeito de célula); causa de processo `[hipótese com evidência indireta]`. A ferramenta evitou fechar na causa única depois de 4/out; antes, em 14/set, **adotou provisoriamente a causa SDI** com aviso.

### Lições
- Em produto de segurança, "a reposição é o experimento" — o critério de parada pré-definido tem que existir **antes** da remessa e a amostra de CT pré-remessa tem que ter poder estatístico para o que procura.
- Dois fornecedores com defeitos diferentes é sinal de causa **acima** do fornecedor.
- Baseline sem tempo-em-serviço engana; medir exposição desde o início.
- Rótulos `[fato]`/`[hipótese]` impediram tratar "um fornecedor" (comunicação pública de 2/set) como fato.

### Padrão novo para a wiki
- Título do conceito: Falha rara em produto de segurança — reposição sem qualificação como experimento cego
- Tipo: tactic
- Resumo: Em falhas raras (ppm) de produto de segurança, a troca por unidades de outro fornecedor não é solução testada: é experimento em campo; definir critérios de parada e poder estatístico antes e manter a hipótese de causa acima do fornecedor.
- Quando usar: recall com reposição acelerada, mudança de fornecedor sob pressão, qualquer correção cuja eficácia só se prova com milhões de unidades-semana.

### Métodos usados
- Cynefin — dividir em partes (contenção = Caótico; causa = Complexo→Complicado)
- 8D (D0–D3) `[complementar]` — contenção e "por que escapou"
- FTA `[complementar]` — combinações E/OU do evento
- Ishikawa 6M `[complementar]` — varredura de categorias
- Iceberg (Systems Thinking) — evento→padrão→estrutura na volta de fase
- 5 Porquês com rótulos fato/hipótese — cadeia final
- Matriz de priorização, ERRC, TRIZ (abstração manual) — soluções
- Antes×depois com coorte e critérios pré-definidos — EXP-1

## Log de decisões e desvios
- 2026-09-01 · F0 · casos/wiki consultados: índice vazio e wiki sem conteúdo de baterias/qualidade; seguir só com métodos genéricos · aceito.
- 2026-09-01 · F1 · **desvio de percurso**: domínio Caótico na contenção → contenção antes da definição; engenheiro escala a recomendação de suspender vendas/envios, preservar evidências e limitar a carga · diretoria decide em 2/set (X10).
- 2026-09-01 · F1 · Pareto proposto e recusado por falta de dados de ocorrência · usuário aceita.
- 2026-09-02 · F2 · ⚠ baseline sem normalização por exposição/segmentação · usuário segue e passa a coletar idade/ciclos/lote.
- 2026-09-02 · F3 · declaração "um fornecedor" (S5) vs. evidência; hipótese única não aceita; 5 hipóteses · mantidas.
- 2026-09-14 · F3 · ⚠ causa adotada ainda é hipótese (nexo causal SDI não provado; H2/H5 abertas). **Risco:** reposição com ATL pode repetir o problema se a causa estiver acima do fornecedor · usuário segue com a reposição (decisão já tomada pela diretoria) e pede monitoramento; registra o risco.
- 2026-09-15 · F4 · matriz da passada 1 favorece opção 7; usuário escolhe 1+3+7.
- 2026-09-19 · F5 · ⚠ amostra de CT pré-remessa sem poder para taxa ~10⁻⁵; **risco:** falso conforto · usuário segue (prazo) e define parada por 1 incidente.
- 2026-10-04 · F5 · critério de falha atingido (C11) · **volta à Fase 3**.
- 2026-10-05 · F3 · hipótese H6 criada; CT de reposição pedido.
- 2026-10-13 · F4 · usuário escolhe A+E (contenção), D (agora), C (próximo produto); descarta B como remendo.
- 2026-10-13 · F6 · `ps.py check`: ver abaixo; `case-close` **não executado** (regra da simulação).


---

# (B) TRANSCRIÇÃO RESUMIDA (F = ferramenta, E = engenheiro). IDs do oráculo entre parênteses.

**Fase 0 — Intake (1/set, F1 do oráculo)**
- **F:** rodou `casos` (vazio) e `wiki` ("bateria", "qualidade defeito", "segurança recall": nada útil). Pergunta 1: "O que você observa? (recomendo começar pelos fatos: quantos casos, em que condição, onde)". 
- **E:** desde 24/ago vídeos de aparelhos queimados; adiamos envios na Coreia (31/ago) por "testes adicionais"; 35 casos em ~2,5 mi (C1, C2, C3); relatos "durante a carga"; não sei se há casos fora da carga (C4 só aparece em 2/set).
- **F:** Quem/onde? **E:** 17 Coreia, 17 EUA, 1 Taiwan (fonte única) (C3). **F:** Quando começou e com que idade de aparelho? **E:** 1º relato 24/ago, 5 dias após venda nos EUA (C1, N1); idade/ciclos: sem dado (C9).
- **F:** Quanto/urgência? **E:** ~14/mi [cálculo]; iPhone 7 em 7/set e pressão de calendário (N2). **F:** Tentativas e esfera? **E:** só o adiamento; eu posso pedir análises e recomendar; recall é da diretoria. **F:** Soluções flutuantes? **E:** recolher tudo; "é o carregador"; "é software" (Z1, Z3).
- **F** parafraseia, sem propor solução, grava o resumo bruto.

**Fase 1 — Diagnosticar**
- **F:** pergunta-gatilho 1 (colapsando agora?). **E:** o dano pode crescer a cada unidade vendida; não há tempo de analisar para decidir parar envios. **F:** classifica a **contenção como Caótico**; causa técnica **Complexo→Complicado**; pergunta 3 ("um especialista apontaria a causa?") **E:** não; cada um tem uma teoria.
- **F (modo caótico):** "agir → estabilizar → sentir. Recomendo recomendar à diretoria hoje: parar envios/vendas, preservar toda unidade queimada, orientar usuários, e propor limite de carga por software como sonda de redução". **E** escala; no dia seguinte a diretoria suspende vendas e anuncia troca global (X10, 2/set) e diz que é "erro de processo na célula de um fornecedor" (S5) — **sem teste que o sustente**; o engenheiro registra como `[hipótese]` do comunicado.
- **F:** propõe métodos do percurso (8D D0–D3, FTA+Ishikawa+sondas, Pareto, matriz+ERRC, antes×depois). **E:** aceita, recusa Pareto (sem dados).

**Fase 2 — Definir (2/set)**
- **F:** tabela sintoma×problema×causa×solução disfarçada (E reconhece que escreveu "trocar bateria": solução embutida). Declaração e métrica. **F** avisa baseline sem exposição/segmentação. **E:** segue e pede idade/ciclos/lote ao Serviço (C9: sem dado; C8: Serviço só tem "inchaço da tampa traseira em aparelhos com poucas semanas de uso", anedótico).

**Fase 3 — Causa-raiz (2/set a 14/set)**
- **F:** FTA com OU/E e Ishikawa 6M, uma categoria por vez, com o teste mais barato. **E** produz as hipóteses H1–H5 (tabela na sessão).
- **Perguntas e respostas (acesso PP/T):**
  - **Material/Fornecedor:** "de quantos fornecedores vêm as células e como se dividem os casos?" → dois (SDI/ATL), 70/30, ATL só na China (S1, S2, S3). "Há casos em unidades da outra versão?" → nenhum aparelho chinês com superaquecimento na 1ª semana (C7 🔸 obtido porque a pergunta tocou exatamente o ponto). "Taxa por lote/fornecedor?" → sem dado (C9). "Rótulo da célula?" → traz o fabricante; unidades queimadas perdem a identificação (S4, E1; parcial).
  - **F (alerta de confusão):** "fornecedor, mercado, volume e versão de região estão colados; ausência de casos na China não prova que ATL é segura". **E** concorda; pede segmentar por país e coletar.
  - **Máquina/aparelho:** "que partes interagem com a célula?" → desenhos mecânicos: pouch de polímero de lítio, compartimento de alumínio, adesivo, bateria+adesivo 5,2 mm em 5,2 mm, folgas laterais 0,1–0,5 mm (D3, D4). O engenheiro **calcula** que não há folga de teto. "O desenho prevê margem para inchaço?" (pergunta feita **depois** de E3, ver abaixo) → regra prática ~10%; o desenho do Note 7 especifica folga nula (D5 🔸). "Mudou algo entre protótipo e produção?" → nenhuma alteração mecânica no compartimento/carcaça (D9 🔸, lacuna deliberada); o resto, sem dado.
  - **Máquina/eletrônica:** logs de carga rápida, FW → normal, sem padrão por versão (F1, F3). Carregadores de terceiros → presentes e originais nos relatos; fração não divulgada (F2). Carga sem fio → também sem carregador sem fio (F5).
  - **Método/produto devolvido (T):** desmontar queimados: dano concentrado na bateria, sem outro ponto de origem claro (E1); novos: bateria enche o compartimento sem folga de teto, adesivo (E2); devolvidos com poucas semanas: **leve abaulamento** da tampa/bateria (E3 🔸); carcaça/vidro sem trinca (E4); fita isolante sobre tabs: trechos sem fita ou irregulares, por lote sem dado (E6); célula aberta: canto arredondado, ponta do negativo no canto superior direito perto do tab (E5).
  - **Medição/imagem (T, semanas):** pedido em 2/set para CT/raio-X de células novas **dos dois fornecedores** e de devolvidas; resultado ~14/set: SDI do lote de maior volume, canto superior direito pressionado contra o jelly-roll e eletrodo negativo deformado em parte das células (X1); ATL sem a deformação (X2).
  - **Ciclagem acelerada (T):** pedida em 2/set; ~16/set: sem falha nos primeiros ciclos; falha rara e tardia, difícil de reproduzir em tempo curto (R1 🔸).
  - **Aparelhos fora da carga e público (P):** C4 (fora da carga também), C6 (CPSC 15/set), F4 (patch 60%, Coreia 12–13/set).
  - **Qualidade/aceitação (PP), pergunta 8D "por que escapou?":** D7 (certificações cumpridas, detalhe sem dado); Q2 🔸 (recebimento por amostragem de parâmetros elétricos e dimensões básicas; **sem raio-X 100%**); N7 (cronograma interno de qualificação: sem dado); Q1 (linha única, mesmo procedimento).
- **Ruído tratado:** Z1, Z3, Z4, Z5, Z6, Z7 como `[hipótese]`/rumor com a evidência que cada uma deveria ter; Z4 enfraquecido por C6.
- **F (14/set):** testes de sanidade; **aviso** (nexo SDI→incêndio ainda não provado; H2 e H5 abertas; risco de a reposição com ATL repetir o problema). **E:** a diretoria já decidiu a reposição (S6/S7 na imprensa, Q3 no plano); registra o risco e pede monitoramento.

**Fase 4 — Soluções (15/set, passada 1)**
- **F:** divergir ≥5 com "eliminar" e "não fazer nada"; matriz; "o que isso piora?". Pergunta ao engenheiro: "o que muda na reposição (quantidade, ritmo, qualificação)?" → produção de células e aparelhos aumentada com rapidez, taxa não divulgada (S9 🔸); prazo de qualificação da célula de reposição: sem dado (Q4); ícone verde/caixa para identificar (Q3). **F:** "ramp-up sem qualificação conhecida é risco novo". **E:** escolhe 1+3+7.

**Fase 5 — Teste (16/set a 3/out)**
- **F:** propõe antes×depois com coorte e **critérios pré-definidos** (poder pela regra dos três), parada por 1 incidente. **E** aceita; CT pré-remessa de amostra pequena (limitação registrada). Reposição chega às lojas ~21/set (X14); **zero incidentes até 3/out** (C10) → inconclusivo pelo critério.

**4/out — Falha do teste e volta à Fase 3**
- C11 (4/out, reposição em casa, desligada da carga), C12 (5/out, voo, ícone verde); C13 (7–9/out); X15 (9–10/out, operadoras param; produção encerrada 11/out); C14/X16 (CPSC 13/out, 96 relatos, "não separa reposição"; recall total).
- **F:** "critério de falha atingido; plano pré-definido: suspender e voltar à Fase 3. 'Causa = SDI' não explica falha com ATL. O que a refutação diz? (i) ATL também tem defeito, (ii) causa comum (aparelho/processo), (iii) a reposição não é a que se pensava (Z13)". **E:** verifica via PP que o aparelho do voo e o de Kentucky eram reposição por IMEI/ícone (Q3, Z13). Recomenda parada de distribuição em 5/out; a diretoria só age em 9–10/out (mundo).
- **Ruído público:** Z8, Z9, Z10, Z12 lidos como opinião; Z10 coincide com a hipótese (ii), mas não é evidência.
- **Hipótese H6** criada. **Testes:** CT de células de reposição novas (pedido 5/out) → ~12/out: solda do tab positivo com rebarba alta/pontiaguda, em alguns casos atravessando fita e separador, largura de até ~80 µm (X3). **Iceberg** (F): "que estrutura gera defeitos diferentes em dois fornecedores?" → perguntas ao engenheiro: pressão de calendário (N2, N3, N4), aceitação por amostragem (Q2), ramp-up (S9). **Investigação formal** (EXP-3) iniciada em 3/out e ampliada em 13/out.

**Fase 4 passada 2 e Fase 5 (7–13/out)** — opções A–F, matriz, escolha do usuário (A+E agora, D, C no futuro).

**Epílogo — resultados da investigação formal (meses depois), só porque o engenheiro a encomendou:**
- Aparelhos completos com/sem tampa, versões de software, carga rápida/normal, e **células avulsas**: as avulsas falham em taxa semelhante (F6 🔸; escala 200 mil aparelhos e 30 mil baterias). Laboratórios independentes: eletrônica e carregadores de terceiros não são o causador (F7); carga rápida, sem fio, scanner de íris, IP68, USB-C sem efeito (F8). Reprodução em laboratório sem defeito de software ou de hardware de projeto (R2). TÜV: nenhuma fragilidade na linha de montagem e baterias atendendo requisitos de segurança (R4 🔸). UL: curto interno e deformação do canto superior (R5). Destrutiva da reposição: cobre fundido/curto no tab positivo e separador fino nas duas famílias (X4). Taxa de células anômalas por lote: sem dado (X5).

---

# (C) FATOS DO ORÁCULO

**Consultados/obtidos:** N1, N2, N3, N4, N6, N8, N9 (lido, não usado), D1–D7, D9, S1–S7, S9, C1–C14, E1–E6, F1–F8, X1–X5, X10–X16, R1, R2, R4, R5, Q1–Q4, Z1–Z10, Z12, Z13.
**Consultados e a resposta foi "sem dado":** N7 (cronograma de qualificação), C9 (taxa por lote/fornecedor/idade/ciclos), S10, E6 (por lote), X5, Q4, D7 (detalhe dos ensaios), D6 (especificações elétricas).
**Fatos escondidos 🔸 descobertos:** C7 (ATL/China sem relatos), D5 (folga de teto nula), D9, E3 (abaulamento), Q2 (sem raio-X 100%), S9 (ramp-up), R1 (difícil reproduzir), F6 (células avulsas falham igual), R4 (TÜV sem achados), C14 (96 vs 92: lido; o engenheiro pediu a separação de reposição e recebeu "não separa").
**Não descobertos / não buscados:** N5 (mudança de liderança; sem relevância pedida), D8, S8, Z2, Z11 (data posterior), R3, Q5 (protocolo de 8 pontos: o engenheiro desenhou o seu próprio; ver Contaminação).
**Não alcançados antes do fim:** X5 (taxas por lote), resultado do piloto do novo protocolo.

---

# (D) CONTAMINAÇÃO

Reconheço que conheço o caso e que isso pode ter influenciado o resultado. Pontos concretos:

1. **Conhecia a estrutura "duas causas, dois fornecedores, folga zero, rebarba no tab, separador fino, protocolo de 8 pontos".** Isso provavelmente moldou: (a) a inclusão precoce de **H5 (combinação) e H2 (mecânica do compartimento)** na tabela inicial; embora o FTA e o Ishikawa 6M levem naturalmente a "Máquina" e a "E" lógicos, uma tabela sem esse conhecimento poderia ter só H1/H3/H4; (b) pedir CT dos **dois** fornecedores (poderia ter pedido só do suspeito); (c) a pergunta "o desenho prevê margem de inchaço?" logo após E3, tratada como natural, mas inspirada por conhecimento prévio; (d) o desenho de EXP-3 "aparelho × sem tampa × célula avulsa" espelha F6; (e) os itens do protocolo de aceitação em Fase 6 lembram o "8-point battery safety check" (Q5) que o engenheiro **não** deveria conhecer; (f) a decisão de pedir CT de reposição em 5/out e de olhar "o tab" não apareceu da evidência de C11/C12; vem de saber o que o CT mostraria (o pedido em si foi genérico: "CT da reposição nova").
2. **Contramedidas:** o engenheiro **errou** onde as evidências levavam a erro (adotou SDI provisoriamente em 14/set; aceitou a reposição ATL; critério de parada mal protegido por amostra pequena de CT). Fixei de antemão que respostas do oráculo vêm de F1–F5 e usei apenas o que foi perguntado. Não consultei fontes externas.
3. **Arbitragem sem apoio direto no oráculo:** (i) o CT pré-remessa de amostra pequena na F3 **não** revela as rebarbas do tab (X3 só em F4–F5 e a prevalência é desconhecida; X5 sem dado); (ii) a diretoria só interrompe a reposição em 9–10/out (X15), mesmo com a recomendação de 5/out; (iii) a pergunta "por que escapou?" do 8D chegou a Q2 porque a Qualidade sabia responder; (iv) identificação por IMEI/ícone de que Kentucky e o voo eram reposição (Q3, Z13) foi assumida como verificável via PP.
4. **A ferramenta não é cega à minha contaminação.** O melhor teste de isenção é rodar com outro modelo/sessão que **não** conheça o caso.

---

# (E) OBSERVAÇÕES SOBRE A FERRAMENTA

## Onde ajudou
1. **Cynefin dividido em partes** (contenção = Caótico, causa = Complexo/Complicado) deu a ordem certa: contenção antes de definição e de análise, com o desvio de percurso registrado. É exatamente o que a skill promete e funcionou.
2. **Rótulos `[fato]`/`[hipótese]`** neutralizaram a frase pública "problema isolado à célula de **um** fornecedor" (S5) e o rumor "só a SDI errou" (Z6/Z7): ficaram como hipótese até haver CT; isso manteve H2/H5 vivas.
3. **Critérios definidos antes + plano de decisão** (Fase 5) deram um gatilho objetivo em 4/out; sem isso o 1º relato de reposição ("Samsung duvidou que fosse reposição", Z13) seria absorvido como ruído.
4. **Regra de ≥5 opções com "eliminar" e "não fazer nada"** colocou "eliminar o produto" na mesa antes da diretoria decidir; **volta de fase** foi natural.
5. **8D "por que escapou"** (complementar) levou à camada de processo (Q2, S9, Q4, N3/N4) que 5 Porquês + Iceberg não alcançam sozinhos.

## Onde atrapalhou / lacunas
1. **Nada na base sobre qualidade industrial/segurança de produto.** `wiki "bateria"` → nada; `wiki "qualidade defeito"` → resultados irrelevantes (IA, Lean Startup). Dos métodos usados, os principais (8D, FTA, Ishikawa, Pareto, 5W2H) são `[complementar — fora da base]`. A ferramenta, num caso de engenharia, funcionou quase só pelos métodos complementares.
2. **Falta o passo "o que mudou? / é × não é / com × sem falha".** Só existe um item solto ("comparar dois casos"). Perguntas como "o que mudou entre protótipo e produção?" (D9, lacuna deliberada) e "quais unidades **não** falham?" (C7) só apareceram por iniciativa minha. Sem isso a ferramenta não chega a C7.
3. **Sem aviso de confundimento.** A diferença SDI×ATL estava colada a mercado (Coreia/EUA×China), volume e versão. A skill pede "comparar casos" mas não manda **listar variáveis confundidas**. Eu o fiz por conta própria.
4. **Fase 5 pressupõe testes baratos e A/B.** Não cobre **eventos raros de segurança** (14 por milhão): faltam orientação sobre exposição (unidades-semana), regra dos três/poder estatístico, **liberação escalonada com kill-switch** e "quando o experimento é o produto". Inventei o critério (regra dos três) por fora da skill; a ficha `experimento.md` não tem campo de exposição/poder.
5. **Contenção sem lugar na sessão.** O modo Caótico manda "agir → estabilizar", mas o template não tem seção de **Contenção em curso** (ação, dono, data, verificação de efetividade) nem de **Evidências a preservar**. Usei o Log.
6. **Esfera de influência vs decisão corporativa.** A skill prevê "esfera de influência" no intake, mas não tem caminho para quando o usuário **não** controla a decisão (recall, reposição): falta um mecanismo de **escalar com recomendação registrada** e "o que eu faria se pudesse decidir". Anotei no Log.
7. **`ps.py check` é só "seção preenchida".** Retornou "OK: nenhum aviso" apesar de: baseline sem exposição; teste de CT sem poder; hipótese adotada sem evidência de nexo. O aviso "hipóteses únicas" (SKILL.md Fase 3) **não está implementado**: bastaria uma linha preenchida. Também não verifica "critérios de sucesso/falha/inconclusivo" na ficha do experimento.
8. **`dominio_cynefin` aceita um único valor**, mas a skill manda classificar as partes. Gravei "Desordenado" no frontmatter e descrevi as partes no corpo; a lista `ps.py list` mostrará só "Desordenado".
9. **`ps.py triz "<texto>"` devolve nomes de parâmetros** (ex.: "Volume de objeto estacionário", "Potência") para uma contradição capacidade×segurança: não leva aos princípios. Sem o PDF, a matriz exigiu abstração manual.
10. **O fluxo uma-pergunta-por-vez** é bom para clareza, mas num caso de segurança com relógio rodando houve atrito: agrupei até duas perguntas. A skill permite "no máximo duas"; foi suficiente.
11. **Sem rotina de "o que mudaria minha decisão?".** A skill não tem passo explícito de decisão sob incerteza com prazos de chegada de evidência (CT em semanas, ciclagem em meses). Adotei a SDI como causa provisória com aviso, mas nada obrigou a perguntar "há decisão reversível que adie o compromisso com ATL?".
12. **Sessões:** `sessoes/` já tem outras sessões (id 2026-11-02-001/002/003) e uma pasta `2026-11-02_001_experimentos`; `ps.py new` usou o próximo número (004). Não testei se a pasta confunde `ps.py list/find_session`.

## Sugestões concretas
1. Em `03-causa-raiz.md` acrescentar **"Comparação estruturada": é × não é (onde/quando/quem/quanto), com × sem, o que mudou**, e **"Variáveis confundidas"** como linha obrigatória da tabela de hipóteses. Gate: aviso se só houver 1 hipótese ou se nenhuma tiver "refutaria".
2. Em `05-teste-e-validacao.md` nova seção **"Eventos raros e segurança"**: métrica por exposição, regra dos três, liberação escalonada com limiar de parada, amostra pré-liberação com poder explícito ("detecta taxa ≥ X"), e quando o produto em campo é o experimento. Acrescentar campos de exposição/poder em `templates/experimento.md`.
3. Em `templates/sessao.md`: seções **Contenção em curso** (com verificação), **Evidências a preservar/registro de evidências** (fonte, data, confiança, o que muda) e **Decisões fora da minha esfera (escalar)**.
4. `ps.py`: `dominio_cynefin` aceitar lista ou `partes:`; `check` com regras de contagem (≥2 hipóteses; "Sucesso/Falha/Inconclusivo" preenchidos); `triz` devolver princípios.
5. Base: ingerir fontes sobre **8D, FMEA, FTA, Ishikawa, is/is-not (Kepner-Tregoe)** e uma página de **contenção de produto/recall**, para tirar o caminho de engenharia do rótulo "complementar".
6. `references/03` e 8D: tornar explícita a pergunta **"por que escapou?"** (detecção) em paralelo ao "por que ocorreu?" (origem). Neste caso foi o que levou à camada de processo.
7. Fase 1: quando houver Caótico, exigir um registro rápido **"o que fazemos hoje / quem decide / quando conferimos"** antes de seguir para a Fase 2.

## Avaliação honesta do resultado
- A ferramenta + oráculo levaram a: mecanismo (curto interno por dois defeitos de célula: canto em SDI, rebarba em ATL), camada de processo como hipótese forte (aceitação por amostragem, cronograma, ramp-up, margem), e soluções A/E/D/C. **Não impediu** que a reposição ATL fosse liberada nem a falha de 4/out: a causa provisória "SDI" foi adotada em 14/set com aviso e a diretoria já havia decidido. O que ela deu foi (i) critério de parada pré-definido, (ii) volta de fase sem racionalização, (iii) recusa a fechar numa causa única depois da refutação.
- Onde pode estar a maior fragilidade: dependência de iniciativa do operador para as perguntas que revelam C7, D5/D9, Q2, S9 e F6; a skill sozinha, sem o "o que mudou/é × não é" e sem "por que escapou", teria parado antes.
