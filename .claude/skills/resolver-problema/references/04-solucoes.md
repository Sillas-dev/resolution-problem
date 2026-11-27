# Fase 4 — Soluções (S de DESATAR)

Fontes: [[TRIZ]], [[Estratégia do Oceano Azul]], [[Creative Problem Solving]], [[Creativity Diamond]], [[Problem and Solution Trees]], [[Payback Period e Valor Presente Líquido (VPL)]], [[Systems Thinking]].

> Só agora se fala de solução. As "soluções flutuantes" anotadas desde a Fase 0 entram aqui como mais uma opção, não como ponto de partida.

## Antes de começar: propor o método (ver `seletor-de-metodos.md`)
| Situação | Proposta |
|---|---|
| Há trade-off ("melhorar A piora B") | Contradição → TRIZ (abstrair se não for físico) e/ou ERRC |
| Gargalo é ter poucas ideias | CPS divergir; brainstorming, analogia, metáfora (Creativity Diamond) |
| Já há causas claras na árvore | Espelhar árvore de problemas em árvore de soluções |
| Escolher entre opções | Matriz de priorização (+ ALoU; + Payback/VPL se há investimento) |

## 1. Contradições (melhorar A piora B)
1. Formule: "Quero **melhorar [A]**, mas isso **piora [B]**." (ex.: rapidez × qualidade; custo × cobertura; autonomia × controle).
2. Tipos: **técnica** (A e B são parâmetros diferentes) ou **física** (o mesmo parâmetro precisa de valores opostos).
3. Resolver **sem sacrificar nenhum lado**: separar **no tempo, no espaço ou na escala**, ou aplicar princípios inventivos (`ps.py triz "<texto>"`; lista em `triz-40-principios.md`).
4. **Limite da base:** os 40 princípios vêm de patentes (problemas físicos). Para serviços, processos, software ou vida pessoal, **abstraia o princípio** antes de usar (ex.: Segmentação → dividir o processo/atendimento em partes especializadas; Ação prévia → fazer antes do pedido; Inversão → fazer o oposto). TRIZ é método de domínio **Complicado**: use quando a contradição é analisável, não quando a solução só emerge de experimentos.
5. A matriz 39×39 (parâmetro a melhorar × parâmetro que piora → princípios sugeridos) só existe no PDF `raw/Artigos/TRIZ_Contradiction_Matrix.pdf` da Base de conhecimento.

## 2. Matriz das 4 Ações — ERRC (Oceano Azul)
Pergunte sobre o processo/oferta/rotina atual:
- **Eliminar** — o que é tido como indispensável mas não gera valor real?
- **Reduzir** — o que está bem acima do necessário (excesso de engenharia, de etapas, de espera)?
- **Elevar** — o que merece ficar bem acima do padrão?
- **Criar** — o que nunca foi oferecido/feito e traria valor?
Eliminar e reduzir cortam custo; elevar e criar aumentam valor. **A base alerta:** eliminar/reduzir são as ações mais negligenciadas — o instinto é somar. Pergunte "e se eliminássemos?" antes de "o que acrescentar?".

## 3. Divergir (CPS / Creativity Diamond)
- **Regra:** gere **≥ 5 opções** antes de avaliar nenhuma. Quantidade gera qualidade via seleção. Inclua sempre:
  - **"Eliminar o processo/atividade"** (ERRC).
  - **"Não fazer nada"** (custo de esperar; às vezes é a melhor).
  - **A solução flutuante** que o usuário trouxe.
  - Pelo menos uma opção **de baixo custo e reversível**.
- **Fixação:** apegar-se à primeira ideia e julgar todas pelas suas características. Combata explorando o espaço inteiro antes de selecionar.
- **Ferramentas (Creativity Diamond — escolha pelo gargalo):** brainstorming (várias ideias; exige seleção) · analogia (transfere conhecimento de outra área; exige bons exemplos) · metáfora (estimula; risco de aleatoriedade) · Systems Thinking (entende estrutura; fraco para ideias provocativas) · Design Thinking (voz do usuário; demora a obter insights) · pensamento analítico/crítico (separa em partes, acha causa-efeito; demorado).
- **Reformular para abrir opções:** How Might We / WIBNI (ver `02-definicao-do-problema.md`).
- **Espelhar a árvore:** transforme cada causa (negativa) em objetivo (positivo) — "baixa retenção" → "alta retenção" — e gere ideias **para cada causa**, não só para uma área. Mantenha **"soluções flutuantes"** (relevantes, sem causa específica) ao lado.

## 4. Convergir: priorizar
### 4.1 Matriz (preencher na sessão)
Nota 1–5 por critério (5 = melhor); **custo/ROI** em 5 = barato/rápido retorno; **cria novo problema?** em 5 = não cria.
| Critério | Pergunta |
|---|---|
| Efetividade | Se funcionar, ataca a **causa-raiz adotada** e move a métrica? |
| Viabilidade | Conseguimos fazer com os recursos, prazo e conhecimento atuais? |
| Aceitabilidade | Quem precisa adotar vai aceitar? (Acceptance finding: 5Ws de persuasão) |
| Custo / ROI | Esforço e dinheiro vs. ganho; payback curto? |
| Novo problema | Vira "remendo que gera novo problema"? Efeito colateral em outra parte do sistema? |
Pesos iguais por padrão; o usuário pode ponderar. A nota **orienta**, não decide.
### 4.2 ALoU antes de descartar
Para as 3–4 melhores: **A**dvantages · **L**imitations (e como superá-las) · **U**nique features. Evita matar ideia cedo.
### 4.3 Dinheiro (quando há investimento)
- **Payback** = custo ÷ ganho anual (ou periódico) médio — triagem rápida, bom sob restrição de caixa. Ignora valor do dinheiro no tempo e o que vem depois do breakeven.
- **VPL**: valor dos fluxos futuros descontados; positivo cria valor. Sensível às suposições.
- Use os dois (idealmente com ROI/TIR); nunca só o payback para decisões longas. Declare as suposições.

## 4.4 Fase 4 não fica vazia
Ao encerrar a sessão, a lista de opções (≥5, ou justificativa escrita) e a solução escolhida existem; `ps.py check --fechamento` avisa. Em **incidente**, as opções incluem a **contramedida interina** (operar com restrição enquanto a causa não é removida) e o **critério de retorno ao serviço**; escolher "manter parado" sem contramedida é uma opção com custo, não um default.

## 5. Remendos e efeitos colaterais
Para cada opção finalista pergunte: "**o que isso piora?**", "quem vai compensar o trabalho que sobrou?", "isso apenas move o problema de lugar?". Opção que só trata o sintoma entra como medida de **contenção** (temporária), rotulada como tal (`00-contencao-incidente.md`: dono, efeito colateral, critério de retirada).
- **Decisão reversível até a evidência chegar:** "qual opção é reversível até a evidência X chegar? o que mudaria minha decisão?" Prefira a opção que não compromete antes da evidência (ex.: não trocar de fornecedor/lote antes do resultado do ensaio). Se avisou o risco de uma opção, exija **gatilho de reversão + dono** no plano.

## 6. Aceitação (não esquecer)
Uma boa ideia sozinha não basta. 5Ws de persuasão: quem pode ajudar? que recursos? quando é a melhor hora? onde desenvolver? por que deve avançar? — e o espelho: quem pode resistir, o que pode faltar?

## Saída e avisos (não bloqueiam)
- **Esperado:** ≥ 5 opções (com "eliminar" e "não fazer nada"), matriz preenchida, 1–2 candidatas escolhidas **pelo usuário**, riscos de novo problema anotados.
- **Se faltar:** avise ("escolher sem comparar opções aumenta o risco de fixação na primeira ideia"), registre no Log; o usuário decide.
- Ao fim, `python tools/ps.py set <id> fase=4`.
