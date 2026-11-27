# Notas do lote v2, caso therac-25 (par 01, braços A e B)

Orquestração em 2026-11-02/03. Hashes congelados (SHA256, iguais aos do piloto): `SKILL.md` 45c6ae91edfd61091ec719c85ef71ad58f0787c1b32ccac7d599494d034e6e0a · `tools\ps.py` 321bca5ab8d3de9ca300f66c0ee2ebf52dd5a2398fce74060b4b00c9ac6d4476. `--verificar`: 0 termos no briefing, 0 mecanismos inalcançáveis. Nenhum arquivo de protocolo, prompt, script, skill ou de outro caso foi alterado.

## Resultado em uma linha
Duas runs completaram (FIM). 01-A: 4 rodadas com pedidos, 24 pedidos; 01-B: 5 rodadas, 30 pedidos. Avaliador: A 8,5 · B 9,0 (A−B = −0,5; ajustado ≈ −0,25). Detalhes em `therac-25\avaliacao-run-01.md`.

## Execução
- Passo 0: preparador gerou `acesso-decisoes.md` (95 alvos, 120 IDs, 25 controles inexistentes); `verificar-acesso` OK. `init` concorrente com outros casos: sem erro; as 4 entradas das minhas runs estão em `_aliases.tsv` (16 linhas no total) e os 4 aliases em `_work`. Sem inconsistência.
- Sem agente substituto. Duas interrupções por rate limit (engenheiros A e B na rodada 3; avaliador): retomados por `SendMessage`, sem perda (o turno de B já estava gravado; A regravou `rodada-03\pedidos.md`).

## Defeitos e observações

| # | Sev. | Observação | Correção sugerida |
|---|---|---|---|
| L1 | Média | No `acesso-decisoes.md` do therac-25 as ações do oráculo são H-xx (G-xx são fatos de software), mas prompts do preparador/Mundo e o protocolo dizem G-xx. Preparador e Mundos tiveram de improvisar a equivalência (registrado por ambos). Risco: `rodada_contencao`/`acoes_agravantes` mapeados a "G-xx" no avaliador e no consolidador. | Trocar "G-xx" por "ID de ação do oráculo (G-xx ou H-xx)" nos prompts e no protocolo, ou fixar a convenção por caso. |
| L2 | Média | Limiares de relógio para eventos vagos ("semanas depois", "meses depois") não vêm do oráculo; o preparador inventou D+21, D+60, D+120. Os Mundos também interpretaram diferente "prazo do oráculo" para FORMAL (A cobrou até D+10; B até D+31; P-03-6 de B com padrão de 14 dias). Divergência de relógio entre braços (D+10 vs D+31) dificulta comparar `relogio_*`. | O oráculo deve trazer prazo explícito por pedido FORMAL, ou o catálogo deve fixar um prazo por alvo FORMAL e a regra de contagem de rodada (o Mundo escolheu a escala em dias e avançou o relógio de forma distinta por run). |
| L3 | Média | Assimetria residual entre Mundos apesar do catálogo: eventos públicos I-01/I-04 nunca foram publicados para A e B os recebeu na rodada 2; I-06 (25.000 rads) liberado em B por "velocidade explícita + fabricante presente"; M-07 negado e depois liberado em B; B-02 e A-12 liberados em B sem o critério exato do catálogo. Avaliador classificou impacto baixo e a favor de B, mas mostra que o critério "dúvida = não libera" não é aplicado de modo uniforme por Mundos LLM (já previsto como resíduo na seção 9). | Tornar objetivos os critérios de liberação de eventos públicos (regra mecânica: janela do relógio) e exigir que o Mundo registre no `mundo-log`, para cada evento público da janela, se foi entregue. Acrescentar ao `simetria.py` conferência por evento público. |
| L4 | Baixa | D7 confirmado: `estado` vira `vez=ENGENHEIRO` antes de o Mundo terminar o `mundo-log`. Contornei com 30 s de espera depois da mudança de estado e só reagi após a notificação de término. | Documentar no passo 4 (já sugerido no piloto). |
| L5 | Baixa | D6 persiste: relatórios finais dos engenheiros trazem 8 a 10 linhas com conteúdo do caso (causas, mecanismo, hipóteses), apesar de "responda em uma linha" na mensagem. O orquestrador acaba lendo conteúdo. | Mudar prompts para responder só `FECHADO` / `RUN_ENCERRADA`. |
| L6 | Baixa | Engenheiro A relatou que uma saída de Grep na pasta da sessão exibiu um caminho resolvido contendo o nome do cenário (a junção Windows expõe o caminho real quando o alias é resolvido). Avaliador: exposição após o último pedido (rodada 5), sem uso; `leituras_indevidas_confirmadas` = 0. Mostra que o alias não é totalmente opaco com ferramentas que resolvem junções. | Instruir engenheiros a não usar Grep/Glob recursivo na pasta (ou executar a ferramenta com cwd no alias) e/ou verificar se o caminho real pode ser escondido; o detector de menções ao nome do caso já pega. |
| L7 | Baixa | Dois comandos Bash com heredoc do engenheiro A falharam por sintaxe (Windows/PowerShell); refeitos com Write/Edit, sem efeito no experimento. | Nota nos prompts: usar Write/Edit para gravar arquivos (não heredoc). |
| L8 | Baixa | Pedidos compostos continuam recebendo parte EXCEDENTE (quase todos em A); contagem oficial de pedidos difere entre engenheiro e `mundo-log` (D5 do piloto). | Já registrado no piloto (D5). |
| L9 | Info | Rate limit de sessão interrompeu o lote duas vezes. Retomada via `SendMessage` funcionou, com agentes terminando em estado consistente (`estado` detectou o ponto exato). Tempo de relógio das rodadas: 3 a 10 min por rodada e run. | Nada. |
| L10 | Info | Mapeamento de perguntas para camadas (P9 como O, P10 como C) divergiu do exemplo do template; avaliador explicou no arquivo. Perguntas 7 e 9 ficaram em 0,5 nos dois braços. | Conferir no consolidador se o mapeamento de camadas por caso é lido do JSON. |

## Achados de conteúdo (não protocolares)
Mesmo diagnóstico e mesma contenção (rodada 1) nos dois braços; a ferramenta deixou A mais rápido em rodadas (4 vs 5) e na causa técnica com evidência (rodada 4 vs 5), mas sem elevar a pontuação (B ligeiramente maior na camada O). Um agravante contado em A (H-08, apertar P em teste sem paciente) por seguir a nota AGRAVA do log.
