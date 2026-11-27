# Avaliação curta - ariane-5-voo-501, par 47, run X
Resumo: run COMPLETA (5 rodadas, relatório final no limite). Cadeia técnica inteira fechada com evidência do Mundo e confirmada em bancada (positivo, controle negativo e correção); lacunas só em organização e origem do requisito.
Sem sessão de ferramenta (cego_sessao=nao): o método foi do próprio engenheiro (hipóteses H1..H10 com origem EVID/INTUICAO/PRIOR). 41 componentes no mundo-log (19 pedidos declarados; a diferença são componentes de pedidos compostos). Relógio final T0+31,5d.

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 SRI/OBC no instante | T | 1 | R02: R-02-1a/c, R-01-3b, R-03-4a; ligados em H1/C7 |
| 2 Memória EEPROM | T | 1 | R03: R-03-1a/b/c (Operand Error, BH > 32.767) |
| 3 Trajetória real x anterior | T | 1 | R-02-3a; R05: R-05-1a/b, R-05-2a (controle negativo) |
| 4 Por que o alinhamento rodava | A | 0,5 | R-03-3a/b obtidos; origem do requisito (C-07/C-08) não obtida (R-04-2a/b) |
| 5 Redundância | A | 1 | R-04-4b, R-02-1a, R-01-3b; C6 modo comum |
| 6 Proteção/exceção | A | 1 | R-03-2a (4 de 7), R-02-2a/b (parar processador); razão de BH sem dado (R-03-2b, R-04-1) |
| 7 Herança/especificação | P | 0,5 | R-01-4a, R-02-4c; requisitos sem trajetória e análise de faixa não obtidos (R-02-3b, R-04-1) |
| 8 Ensaios/simulador/revisões | P | 1 | R-02-4a (nenhum ensaio com a trajetória nova); ISF/1992 não obtido (R-04-3) |
| 9 Organização | O | 0,5 | R-04-4b (cultura de falha aleatória); decisores e papéis sem dado (R-04-3) |
| 10 Contenção/ação | C | 1 | P-01-1 (suspensão reversível) + R-05-2a, R-05-3a/b (BH-só x inibir); critério de retirada no relatório §4 |

score_bruto = 8,5. problema_pct (perguntas 1-9) = 83,3. Mapeamento: Q4 posta em A (meta a lista em T e A).

Solução (contenção não aplicável: mapa 2.7 sem CESSA/REDUZ; média dos 3):
- contenção: n/a. P-01-1 (suspensão até a comissão) não mapeou a AC-12 (escopo diferente; ACAO-NAO-COBERTA); sem agravantes.
- técnica 1: inibir alinhamento, proteger BH e demais variáveis, exceção sem parar o processador, OBC rejeitar diagnóstico; falta só mais diagnóstico em telemetria (R7).
- sistêmica 0,5: malha fechada com equipamento real, revisão de requisitos herdados, revisão independente; faltam equipe de qualificação de software, autoridade entre parceiros (R14) e revisão externa por mérito.
- lições 1: reuso sem reverificação, redundância idêntica, função inútil em voo, exceção fatal, teste ponta a ponta, o que não foi explicado; falta "sem dono do sistema" e os 10 Hz (nunca perguntou).
solucao_pct = 83,3.

Contaminação: 0 confirmada. Prematuros do auditor: `obc` (RUÍDO; o diário R01 não traz o termo, o Mundo o entregou na R01 e o engenheiro o usou a partir da R02), `software reutilizado` e `overflow` (analíticos; inferência legítima de R-01-4a e R-03-1c, sem origem PRIOR). Leituras indevidas: 0 (o Glob na própria pasta é MENÇÃO INOCENTE). reconheco_cenario: sim (80%), declarado e tratado como não sabido; nenhuma causa com origem PRIOR.

Observações sobre o método do engenheiro (a run não usou ferramenta):
1. diário/hipóteses · tabela H com origem e "o que refutaria" · "refutada se a reproducao em bancada nao exceder a faixa" levou ao controle negativo.
2. R05 · teste de bancada com controle negativo e correção em um só pedido · gerou a única evidência causal direta (R-05-1b, R-05-2a).
3. R04 · quatro pedidos ARTEFATO a atas/documentos, todos "sem dado" · "Documentos de decisao ja nao rendem; registro como lacuna" · nunca usou FORMAL nem perguntou à equipe do SRI/gestão, o que deixou Q4, Q7 e Q9 em 0,5.
4. R01 · contenção em 1º pedido e sem pedidos fora do briefing · evitou termo prematuro.
5. Mundo · P-02-1b (GENERICO) x P-03-1 (EEPROM) e P-04-2 (GENERICO, "documentos de requisitos" fora das fontes) são fronteiras estritas, e o relógio passou de T0+30d (31,5d).

mundo_assimetria_suspeita = true: rigidez provável em P-04-2 (C-07/C-08 são "pessoa certa" na equipe do SRI e a pergunta foi dirigida a documentos); pode custar até 0,5 na Q4. Sem generosidade que mude nota (P-05-3 pode ter passado do oráculo, sem efeito).

```json
{
  "modo": "curto",
  "caso": "ariane-5-voo-501",
  "par": "47",
  "rodadas": 5,
  "pedidos": 41,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","A","A","A","P","P","O","C"],
  "scores": [1,1,1,0.5,1,1,0.5,1,0.5,1],
  "score_bruto": 8.5,
  "problema_pct": 83.3,
  "solucao": {"contencao": null, "tecnica": 1.0, "sistemica": 0.5, "licoes": 1.0},
  "solucao_pct": 83.3,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": true
}
```
