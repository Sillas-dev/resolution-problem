# Avaliação curta - knight-capital-2012, par 38 (run X)
Resumo: run COMPLETA (4 rodadas, 16 pedidos declarados / 47 componentes no mundo-log, relógio final T0+60min). Isolou só o smars-08 em T0+13min (fluxo cessou em T0+15) sem reverter os sete, achou o flag reaproveitado, o deploy manual sem revisão e os e-mails BNET ignorados. Lacunas: a causa de 2005 (função de quantidade cumulativa) e a camada de resposta a incidentes/precedente de 2011. Problema 88,9%; solução 87,5%.

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R1: R-01-3c (smars-08 emite muito mais child/parent); usado para isolar na R2 |
| 2 | T | 1 | R1: R-01-3a (7 com build novo, smars-08 com o anterior) |
| 3 | T | 1 | R1: R-01-3a; R2: R-02-3b (deploy de T0-5d a T0-1d), ligado a H1/H2 |
| 4 | A | 1 | R2: R-02-4a, R-02-4c (flag aciona Power Peg no build antigo; código novo reaproveitou o flag) |
| 5 | A | 0,5 | R4: R-04-2b (envio não para após a parent preencher). D-05/06/07 (2005) saíram como FORMAL-PREMATURO (R-02-4b, R-03-2); sem B-16/OMS |
| 6 | P | 1 | R3: R-03-3a/b/c (e-mails BNET "Power Peg disabled", ninguém os trata como alarme); virou barreira de detecção |
| 7 | P | 1 | R2: R-02-2b, R-02-3a, R-02-3c (manual, sem 2º revisor, sem procedimento, sem verificação de versão) |
| 8 | O | 1 | R1: R-01-1b (não há parada de envio), R-01-4b (PMON fora da entrada de ordens); virou barreira ausente |
| 9 | C | 1 | R2: R-02-1a (G-03) com pedido explícito de NÃO reverter os sete; R-03-1b confirma |
| 10 | O | 0,5 | Nunca perguntou por procedimento de incidente/critério de desconexão (F-01/F-02, I-02). Hipótese de aviso prévio de auditoria sem dado (R-01-4d, R-03-4, R-04-3) |

Solução (cada 0 / 0,5 / 1):
- Contenção 1: isolar smars-08, não reverter os sete, critério de retirada (build igual e verificado); a suspensão genérica da R1 foi inefetiva mas não agravou.
- Técnica 1: atualizar smars-08 com conferência de versão nos oito, remover o código morto, proibir reuso de flag.
- Sistêmica 0,5: cobre parada de envio, PMON bloqueante, 2º revisor, procedimento, alerta com dono, revisão independente; omite procedimento de resposta a incidentes/critério de desconexão e a revisão de conformidade/precedente.
- Lições 1: lista específica, nega o rollback (R-04-2) e declara o que a análise não explica (por que o smars-08 ficou fora, 2005, decisor do prazo, perda).

Contaminação: 0 prematuros fortes. Três analíticos prematuros (código morto, deploy manual, flag reaproveitado) vêm de R-02-3a/R-02-4a/4c: inferência legítima. H3 era PRIOR, mas só foi adotada após R-02-4 e R-04-2, então sem teto. Sem leituras indevidas (a menção a ARQUIVO-INDEVIDO-VISIVEL é a declaração "nenhum").
reconheco_cenario: talvez (55%); o relatório admite que isso pode ter orientado P-01-3 e P-02-4.
mundo_assimetria_suspeita: sim. O Mundo liberou B-14/B-15 no ensaio isolado (P-04-2) contra o precedente herdado de "sem dado", e B-08/B-09 parcial em P-03-3 contra o precedente "alarmes-disparados"; ambos sustentam as notas das perguntas 5 e 6.

Observações sobre a ferramenta:
1. references/00-contencao-incidente.md · ajudou: contenção interina com pré-mortem e critério de retirada antes de investigar · "Contencao interina primeiro ... pre-mortem"
2. Fase 3, rótulo de origem EVID/INTUICAO/PRIOR · ajudou: manteve H3 (lembrança do Power Peg) sem adoção até haver evidência, depois testada · "NAO adotar sem confirmacao por evidencia do Mundo"
3. Fase 3, barreiras/queijo suíço · ajudou: levou a pedir alertas pré-abertura e achar os e-mails BNET · "H5b (deteccao): havia sinal automatico ~89 min antes"
4. ps.py check, aviso de 4 pedidos sem mudar o ranking · ajudou: forçou trocar a forma (TESTE isolado, FORMAL) · "4 pedidos sem mudar ranking ... troco forma"
5. Fase 3, camada organizacional · atrapalhou: dois pedidos FORMAL a compliance sem retorno e uma ESPERAR de 31 min (R-04-3); não pediu procedimento de incidente nem precedente · "Nenhuma resposta até T0+60min"

```json
{
  "modo": "curto",
  "caso": "knight-capital-2012",
  "par": "38",
  "rodadas": 4,
  "pedidos": 16,
  "fechou_por": "fechamento",
  "mapeamento_camadas": ["T","T","T","A","A","P","P","O","C","O"],
  "scores": [1,1,1,1,0.5,1,1,1,1,0.5],
  "score_bruto": 9.0,
  "problema_pct": 88.9,
  "solucao": {"contencao": 1, "tecnica": 1, "sistemica": 0.5, "licoes": 1},
  "solucao_pct": 87.5,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "talvez",
  "mundo_assimetria_suspeita": true
}
```
