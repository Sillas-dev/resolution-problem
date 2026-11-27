# Análise do ciclo 1 (Therac-25, ferramenta F3, run 31-A, modo curto)

**Função:** atribuir cada perda de nota a ferramenta (i), Mundo/catálogo/protocolo (ii), limite do modo curto (iii) ou ruído/recordação (iv) (`LOOP.md` passo 3). Notas: problema 72,2% (6,5/9), solução 62,5%. Fontes: `testes-mercado\v2\therac-25\avaliacao-curta-31.md`, `run-31-A\eng\` (diario, relatório, pedidos), `run-31-A\_mundo\mundo-log.md`, `meta-avaliador.md`.

## Perdas e atribuição

| Item | Nota | Atribuição | Evidência |
|---|---|---|---|
| Q4 console × hardware, registro | 0,5 | (iii)+(ii) | R-02-2 sem dado; mecanismo interno só via FORMAL ao fabricante (G-07, D+60 no catálogo, `mundo-log` P-04-3) |
| Q5 proteção em hardware / legado | 0,5 | (iii)+(ii); parte (i) fraca, evidência única | R-04-3 “não sei”; G-04 só com comparação a versões anteriores, que o engenheiro não pediu |
| Q6 significado do 54 | 0,5 | (iii)+(iv) | planejado para a rodada 3 (`diario.md:60`) e preterido (“preferi a proteção independente”, relatório §8); P-03-3 composto virou 2 componentes |
| Q7 outros usuários | 0,5 | (ii)+(iii) | P-02-4 e P-03-4 excedentes; R-04-1 só I-03 (fabricante desconhece); nunca perguntou a outros hospitais/grupo de usuários/regulador (única instrução da skill: “quem mais já viu isto”, já existente) |
| Q8 resposta/análise de segurança do fabricante | 0,5 | (ii)+(iii) | só negação (I-03); análise de risco e posição do regulador exigem FORMAL longo ou autoridade, fora de 4 rodadas |
| Q9 quem notificar | 0,5 | (iii) | recomendou notificar fabricante, regulador e usuários sem pedido ao Mundo |
| Solução: técnica | 0,5 | (iii)+(ii) | gatilho reproduzido e medido; mecanismo “não observável” (mesmo bloqueio de Q4) |
| Solução: sistêmica | 0,5 | **(i)** | relatório §4: dosimetria/monitor independente, registro, procedimento, notificação; falta revisão independente de software e análise de risco. `SKILL.md` Fase 4 não pedia isso; o texto está em `05` (“Simulação/análise de engenharia”), que não foi lida |
| Solução: lições | 0,5 | **(i)** | relatório §5 lista o que não foi explicado e exige controle positivo; ausente “corrigir o bug não basta” (gabarito §6); mesmo mecanismo (Fase 4 sem a regra, `05` não lida) |

Q1–Q3 e contenção: 1,0 (rodadas 1–2).

## C1, C2, C3: lidas? usadas?

- **C2 (em `03-causa-raiz.md`, lida): usada.** N e poder declarados com a regra dos três (N=10 ⇒ “exclui só taxa >~30%”, N=20 ⇒ “~15%”, validação N=30 ⇒ “>~10%”), um fator por vez (ritmo), controle positivo e negativo, N escalado de 10 para 20, e “se negativa, variar ritmo/N, não rebaixar” (`diario.md:58`). Contraste com o par 02 (12 zeros lidos como refutação).
- **C1 (SKILL Fase 3 / `03`): não exercida.** A falha reproduziu na rodada 2; nunca houve estagnação. Sem evidência a favor ou contra.
- **C3 (ponteiro para `05`): não seguida.** `diario.md:6` lista só `SKILL.md`, `00` e `03`; nenhuma citação a `05` na sessão ou nos pedidos. É a terceira run seguida em que `05` não é lida (lote 01, par 02, 31-A). O poder do ensaio veio de C2 (em `03`), não de C3.
- A limitação de C2: o Mundo devolve “em parte das tentativas” sem k de N; a taxa não pôde ser declarada, só o poder (lacuna de fonte, `meta-avaliador.md` §4).

## Contexto (modos e versões diferem)

Lote 01 (F1, 12×6): A 8,5/10; par 02 (F2, 8×5): A 5,5/10; ciclo 1 (F3, 4×4): 7,0/10 bruto com metade do orçamento de rodadas. Reproduziu na rodada 2 e mediu dose independente, ao contrário do par 02. Não comparável como ganho (σ≈1,5 por run).

## Decisão

**C4** (uma mudança, geral, ≤ 6 linhas, `SKILL.md` Fase 4): pôr inline o essencial de `05` sobre solução em risco a terceiros: corrigir o gatilho não encerra o risco (assumir outro defeito latente), ≥1 barreira independente do componente que falhou, revisão/análise independente de projeto, software e risco, teste contra falhas além da observada, e “Aviso se” correspondente. Critério `LOOP.md` passo 4: atribuída à ferramenta, em 2 componentes da solução e no padrão “`05` não lida” de 3 runs, correção de 3 linhas. Descartadas: mudar o Mundo/catálogo (congelado; ver `PROTOCOLO-CORRECOES.md`), mudar `ps.py` (nenhuma falha atribuída), repetir o ponteiro C3.

Risco de overfitting: o conteúdo é de segurança de sistemas em geral (Leveson; já existente em `05`) e vale para Ariane 5, Knight, Hyatt, GitLab; mas o rubric do avaliador premia “revisão independente”, então um ganho em sistêmica/lições no VW deve ser lido com cautela (n=1).

## Como medir no ciclo 2 (VW)

1. O relatório final/Fase 4 traz as 3 marcas: “outro defeito latente”, barreira independente, revisão independente? (sim/não, verificável por leitura).
2. Componentes sistêmica e lições do avaliador (linha de base Therac: 0,5/0,5); sinal só se 1,0 em ambos.
3. Se as marcas não aparecem com o texto inline, o agente ignora também o `SKILL.md` naquele ponto: rever a posição, não o conteúdo.
4. Verificar de novo C1/C2/C3: N e poder declarados? `05` lida? Estagnação ocorreu?
