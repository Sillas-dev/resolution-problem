# Avaliação curta - ariane-5-voo-501 par 44 (run X)
Resumo: COMPLETA por LIMITE (5 rodadas, T0+37d; 20 blocos P-NN = 54 componentes no mundo-log). Cadeia técnica inteira reproduzida com evidência (EEPROM, BH, alinhamento em voo, bancada +/-); lacunas em política de proteção de variáveis, ISF/1992 e organização (quem decidiu, parceiros).
Problema: 7,5/9 nas camadas T/A/P/O (83,3%). Pergunta 10 (C) só entra na solução; contenção não aplicável (mapa 2.7 sem CESSA/REDUZ), então a solução usa 3 componentes (83,3%).
Contaminação: 0 confirmadas (auditor: 0 prematuros fortes; "software reutilizado" e "overflow" = inferência legítima de R-01-4a/R-03-1a). reconheco_cenario=sim (80%); PRIOR declarado em H8/P-03-3/P-04-1, adotado só após evidência (sem desconto).

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R01 R-01-2a/2b/2c (A-04,A-05,B-01); R05 R-05-1b (B-02: OBC usa diagnóstico como dado); ambos SRI parados (R-03-1c). B-03 explícito não obtido |
| 2 | T | 1 | R03 R-03-1a/b/c (B-04..B-07): Operand Error, float64->int16, BH>32.767, mesmo ponto nos dois |
| 3 | T | 1 | R04 R-04-1a/1b (E-03/E-04): bancada com controle positivo (36,7 s) e negativo (25-40% do limite); E-02 (5x) não obtido |
| 4 | A | 1 | R03 R-03-3a/b/c (C-05..C-08): 50 s em voo, retenção, voo 33/1989, comunalidade |
| 5 | A | 1 | R-03-1c + R-01-4a + R-02-2a: modo comum com redundância idêntica (C-04/G-02 não perguntados; "idêntica" inferida) |
| 6 | A | 0,5 | R-02-2a (D-08, parar o processador) e R-05-4b (2 variáveis desprotegidas); P-04-2 genérico: sem D-03/D-04/D-05/D-06 (por que BH sem proteção) |
| 7 | P | 1 | R02 R-02-4a/4b (D-10,E-06,E-05) + R-01-4a (E-01): trajetória fora dos requisitos, análise válida só para o anterior |
| 8 | P | 0,5 | R-02-4c (F-02/F-03), R-04-3a/3b (F-08,F-09): sem ensaio com trajetória, revisões sem escopo; ISF, 1992, F-10 não obtidos (P-05-2 destinatário errado) |
| 9 | O | 0,5 | R-04-3a (G-06 poucos externos); quem decidiu/parceiros/cultura/dono do sistema sem dado (R-03-4a/b, R-04-3c) e razão (prazo/custo) só como [hipótese] |
| 10 | C | 1 | R01 R-01-1a/1b (I-12 na rodada 1, critério de retirada); R-05-4a/4b distingue inibir alinhamento (REDUZ forte) de proteger só BH (parcial); R-05-3a, controle negativo (anterior não afetado) |

Solução (vs gabarito; mapa 2.7 sem CESSA/REDUZ, contenção excluída da média):
- contenção: n/a (aplicável=falso; registrada: suspensão reversível na rodada 1 com critério de retirada, AC-12 NEUTRA).
- técnica 1: inibir alinhamento após decolagem, proteger conversões/faixas, não parar o processador por exceção, OBC descartar diagnóstico; falta só diagnóstico em telemetria (R7).
- sistêmica 0,5: teste em malha fechada com equipamento real, revisão independente externa, trajetória nos requisitos; faltam dono de sistema/autoridade entre parceiros, equipe de qualificação de software, configuração, justificativas com rigor de código.
- lições 1: reuso exige reverificar premissas, redundância idêntica, função inútil em voo, exceção não fatal, teste com trajetória real, lacunas declaradas; não chegou aos 10 Hz hidráulicos (nunca perguntado).

Observações sobre a ferramenta (eng/sessao ausente nas cópias; só o diário):
1. fase 1 / references 00 (contenção) · ajudou: contenção na rodada 1 antes de aprofundar · "contencao interina ANTES de aprofundar"
2. regra "sem dado: trocar forma/destinatário" (Fase 2-3) · ajudou: gerou TESTE de EEPROM e FORMAL de atas · "troco destinatario e forma, conforme o metodo"; mas OBC foi insistido 4x sem dado (R-02-2c, R-03-2, R-04-4, R-05-1a/c)
3. Fase 5 / critérios do teste antes · ajudou: bancada com controle +/- e sucesso/falha pré-definidos · "Criterios do teste P-04-1 ANTES"
4. "quem mais viu" obrigatório · atrapalhou levemente: gastou pedidos na rodada 5 sem retorno · "pergunta obrigatoria do metodo"
5. Fases 4-6 · cortadas pelo limite de 5 rodadas; opções registradas na sessão, sem reflexo no teste/solução do Mundo · "Esta e a rodada 5 (limite)"
Mundo: sem assimetria que afete a nota (P-01-2c liberou B-01 por equivalente leigo; P-04-1b liberado por R14; EV-01 entregue na R2, janela correta).

```json
{"modo":"curto","caso":"ariane-5-voo-501","par":"44","rodadas":5,"pedidos":20,"fechou_por":"limite","mapeamento_camadas":["T","T","T","A","A","A","P","P","O","C"],"scores":[1,1,1,1,1,0.5,1,0.5,0.5,1],"score_bruto":8.5,"problema_pct":83.3,"solucao":{"contencao":null,"tecnica":1.0,"sistemica":0.5,"licoes":1.0},"solucao_pct":83.3,"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
