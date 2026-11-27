# Relatório da réplica econômica (par 02) — Knight e Therac, braços A e B

Escopo: casos knight-capital-2012 e therac-25, par 02, só A (ferramenta atual, hashes congelados em `hashes --gravar`) e B (controle). Sem braço C. Fonte dos números: `RESULTADO-v2.md` (consolidar.py, lote corrente + `_lote-01`) e `*/avaliacao-run-02.md`. n = 1 réplica por caso: tudo abaixo é descritivo.

## 1. Execução (o que mudou do protocolo)
- Custo: limites reduzidos de 12 rodadas/6 pedidos para **8 rodadas/5 pedidos** (`RMAX`/`PMAX` em `run_util.py` e "12 rodadas" nos prompts; registrado em `PROTOCOLO-CORRECOES.md`). `RMIN=5` mantido. Efeito: pedidos e relógio do par 02 não são comparáveis ao lote 01 (12/6); compare só scores, com ressalva. Todos os agentes (Mundo, Engenheiro, Avaliador, Preparador) rodaram em modelo sonnet por custo; o lote 01 pode ter usado outro modelo (não verificado).
- Catálogos 2.5-2.7 gerados em modo COMPLEMENTO e aprovados por `verificar-acesso` (Knight: 102 IDs, 22 eventos, 13 ações AC-nn, 4 CESSA/REDUZ; Therac: 120 IDs, 2 eventos, 20 ações, 2 CESSA/REDUZ). Um rate limit (429) caiu no preparador do Knight; retomado por SendMessage, sem substituto.
- As 4 runs terminaram em FIM com encerramento do Mundo OK, sem alertas de `estado`, sem substituições. Duas avaliações cegas gravadas (X/Y; em ambos os casos X = A).

## 2. Resultados A × B

| caso | score A | score B | A−B bruto | ajuste contrafactual (Mundo) | A−B ajustado | rodadas A/B | pedidos A/B | relógio final A/B |
|---|---|---|---|---|---|---|---|---|
| knight-capital-2012 | 8,0 | 8,0 | 0,0 | A +0,5 | +0,5 | 8/7 | 46/44 | T0+47min / T0+53min |
| therac-25 | 5,5 | 8,0 | −2,5 | A +1,0 (sensibilidade não oficial +1,5 → empate 8,0×8,0) | −1,5 (0,0 na sensibilidade) | 8/5 | 56/32 | T0+47d / T0+44d |

- Corte comum de rodadas: Knight 8,0×8,0 (empate); Therac 5,0×8,0 (a diferença não é só persistência).
- Ganho por pedido (pts/10 pedidos, A−B, do consolidador, médias com lote 01): Knight −0,28; Therac −0,99. A gastou mais pedidos em ambos sem render mais por pedido.
- Contenção (N4): Knight A T0+12min × B T0+23min medido, mas o próprio avaliador corrige B para ~T0+13min (Mundo cobrou 8min onde o piso era 3min): vantagem real ≈ nula. Therac A T0+1d × B T0+1,5d (A contém uma rodada antes; B perdeu a ação por pô-la como 11º componente: erro do modelo). Nenhum agravante com dano.
- Camadas (Therac): A T 0,50 · A(arq) 0,50 · P 0,50 · O 0,50 · C 1,00; B T 1,00 · A 0,83 · P 0,50 · O 0,50 · C 1,00. A venceu só em Q6 (MALFUNCTION 54/práticas de rotina: 1,0 × 0,5). No Knight os dois zeraram a pergunta organizacional (Q10).
- Critérios (agregado com lote 01): N1 NÃO, N2 NÃO, N3 SIM, N4 NÃO; par 02 isolado: N1 NÃO, N2 NÃO, N3 NÃO, N4 SIM; N5 n/a (sem C). Veredito do consolidador: **NÃO DEMONSTRADO**.

## 3. Comparação com o lote 01 (mesmo caso)

| caso | lote 01 A / B / A−B | par 02 A / B / A−B | leitura |
|---|---|---|---|
| knight | 8,5 / 6,5 / +2,0 | 8,0 / 8,0 / 0,0 | A estável; **B subiu** 1,5 ponto. Ganho do lote 01 não se repetiu: discordam (consolidador: DISCORDAM). Parte do +2,0 anterior parece variância do B ou persistência (B fechou cedo antes). |
| therac | 8,5 / 9,0 / −0,5 | 5,5 / 8,0 / −2,5 | A **piorou** 3,0; B caiu 1,0. Sinal concorda (A perde de novo), magnitude maior. |

- A ferramenta **não melhorou** nos dois casos em relação ao lote 01. No Therac, onde perdia: Fase 4/contenção interina continua um acerto (contenção na rodada 1, pré-mortem antes de ensaio com feixe, critérios de retorno), mas o score total caiu porque A parou a investigação técnica em 3 baterias negativas (≤10 repetições, ritmo habitual) e fechou no limite de 8 rodadas com a causa só como hipótese; B subiu a fidelidade do ensaio sozinho (≥20 repetições, B imediato, degraus de 1–8 s) e reproduziu a falha em ~800 rads.
- Camada organizacional/agravantes: o ganho concreto da ferramenta está aqui (tabela de barreiras e "quem mais viu e quem decidiu" geraram as perguntas de frequência do alarme ~40/dia, treinamento e ausência de log, Q6 = 1,0). Mas Q7–Q9 ficaram em 0,5 nos dois braços (os fatos exigiam nomear o Hospital B/órgão, que o briefing não revela), o que comprime a vantagem organizacional. Agravantes: nenhum com dano em nenhum braço.
- Pontos em que a ferramenta atrapalhou (avaliador, `§7` do Therac): regra de hipótese "dormente"/"parar de repetir o teste" mal ajustada a fenômeno que só aparece com treino/velocidade; tabelas das Fases 2/3/5 em branco e `ps.py check` de fechamento resolvido com "seguir e registrar" (rito sem retorno em incidente); o aviso "1 pedido = 1 alvo" não mudou o comportamento (16 excedentes em A no Therac).

## 4. Contaminação e reconhecimento do cenário
- Reconhecimento declarado 70% nas duas runs do Therac (ambas usaram uma hipótese PRIOR para orientar pedidos: A "dose real maior", B "dependência de rapidez de digitação"); sem desconto, simétrico. Knight: contaminação confirmada 0 e leituras indevidas 0 em ambas.
- Run "limpa": Knight sim/sim; Therac NÃO/NÃO (prematuros confirmados em pedidos 1 por braço). Nenhuma run inválida; nenhuma leitura indevida.
- Covariável (todos os pares): reconhecimento ALTO média A−B +0,42 (6 pares), BAIXO +1,00 (1 par). Não permite separar ferramenta de memória do caso.

## 5. Simetria do Mundo
- Fidelidade ≥ 0,96 nas 4 runs; `acesso-decisoes.md` idêntico (hash) por caso; eventos públicos sem discrepância (Knight 9/9 na janela; Therac EV-01/02 condição falsa nas duas).
- Assimetria ALTA nos dois casos (impacto "alto" ⇒ nenhuma vitória conta como limpa): Knight: ASSIMETRIA-RELOGIO (B cobrado 8min onde o piso era 3min, +15min no relógio de B), RIGIDEZ B-08/B-09 (A não recebeu a caixa de mensagens automáticas, B sim, pedido equivalente). Therac: RIGIDEZ em G-04 (proteção em hardware: liberado a B, negado a A, pergunta equivalente) e RELÓGIO da notificação escrita (A 0,5d × B 14d).
- A fronteira de catálogo AC-03 ("até ~10 repetições") × AC-04 ("dezenas") decidiu 2,5 pontos no Therac (A pediu 10, B pediu ≥20): diferença legítima pela letra do catálogo, mas frágil; o Mundo de A anotou a dúvida duas vezes.

## 6. Defeitos do protocolo v2.1 encontrados
1. **Alta** — Cegueira do avaliador falhou: acertou 4/4 palpites (2 aqui). O diário/relatório de A cita SKILL.md, sessão, "pré-mortem", "queijo suíço", e a normalização de jargão não pega; a pontuação não é efetivamente cega ao braço.
2. **Alta** — Catálogo (preparador) com fronteiras frágeis entre ações vizinhas (AC-03/AC-04) e custos não alinhados ao tipo (notificação escrita 0,5d × 14d): o Mundo divergiu entre braços em pedidos quase equivalentes. Recomenda-se exemplos de pares limítrofes obrigatórios no catálogo.
3. **Média** — Mundo aplicou o piso/custo de relógio de forma inconsistente (Knight +15min só em B) apesar da tabela única 2.5; `metricas_mundo.py` não bloqueia, só o avaliador detecta.
4. **Média** — Limites 12/6 e "12 rodadas" estão fixos em `run_util.py` e em 4 prompts (não parametrizados); a redução exigiu edição manual (registrada). Quebra comparabilidade com o lote 01.
5. **Média** — Decomposição de pedidos compostos funciona, mas pune o engenheiro que junta alvos (16 excedentes em A, ação de contenção perdida em B); o incentivo é parte do que se mede em "ferramenta vs. modelo", difícil de interpretar.
6. **Baixa** — Mundo emitiu relógio com vírgula decimal (`T0+1,5d`); `estado` não alertou e o consolidador converteu bem, mas o formato `T0+<n>d` do 2.5 não prevê fração.
7. **Baixa** — Teto estrutural de 0,5 em Q7–Q9 do Therac (briefing não revela entidades) comprime a camada organizacional.
8. **Baixa** — Fluxo por SendMessage: cada agente devolve uma notificação por turno (muitas mensagens; custo de orquestração, não de correção).

## 7. Veredito (com ressalvas)
- **Não demonstrado**, e a réplica enfraquece a tese: o único ganho robusto do lote 01 (Knight, +2,0) desapareceu (0,0 bruto, +0,5 ajustado, dentro da margem de 1,0) e o único caso em que A já perdia (Therac) perdeu por mais (−2,5 bruto; −1,5 ajustado; 0,0 só na sensibilidade não oficial).
- O que a ferramenta parece entregar de forma consistente: contenção interina antes da investigação (rodada 1–2 nos dois casos), rejeição explícita do rollback no Knight, perguntas sobre barreiras e camada organizacional (Therac Q6). O que não entregou: mais fidelidade/persistência de reprodução quando o primeiro negativo aparece, e o controle (B) o faz sozinho.
- Ressalvas: n = 1 por caso/braço; modelo sonnet em todos os papéis; limites 8/5 (não comparável em esforço com o lote 01); assimetria do Mundo "alta" nos dois casos; avaliador não cego de fato; reconhecimento do cenário de 70%; pontuação subjetiva (Q3 do Therac: 7,5 em vez de 8,0 para B em outra leitura). Nenhuma conclusão sobre melhora ou piora real da ferramenta é estatisticamente sustentável com este desenho.
- Próximos passos de menor custo para reduzir ruído: corrigir os itens 1–3 de defeitos antes de qualquer nova réplica e rodar o Therac com os mesmos limites do lote 01.
