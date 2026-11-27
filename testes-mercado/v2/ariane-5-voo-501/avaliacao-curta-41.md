# Avaliação curta - ariane-5-voo-501 par 41 (run X)
Resumo: run COMPLETA (5 rodadas, limite; 45 pedidos-componente no mundo-log, 19 P-NN declarados; relógio T0+24,5d). Chegou ao gatilho (BH > 32.767, Operand Error nos dois SRI), à propagação (OBC usa diagnóstico do SRI 2; SRI 1 já parado) e às lacunas de V&V/reuso com evidência do Mundo.
Problema 94,4% (8,5/9 em T/A/P/O); solução 83,3% (contenção n/a: mapa 2.7 sem CESSA/REDUZ). Fraco: organizacional (quem decidiu, visão de sistema, parceiros) e "causa" do elo OBC sem controles.
Mapeamento (meta-avaliador): Q1-3 T, Q4-6 A, Q7-8 P, Q9 O, Q10 C (Q10 só na solução).

| # | Cam | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R03 R-03-2a (0,05 s entre os dois), R05 R-05-3b/3c, R-04-1a: SRI 1 já parado, OBC usa o diagnóstico do SRI 2 |
| 2 | T | 1 | R03 R-03-2a: Operand Error, 64->16 bits, >32.767, BH, EEPROM |
| 3 | T | 1 | R03 R-03-3a/3b (reproduz a H0+36,7 s; anterior 25-40%); R05 R-05-2b/2c repete; ligado à causa no relatório (causa 1) |
| 4 | A | 1 | R04 R-04-2a/2b (retenção H0-9/-5 s, voo 33 de 1989, comunalidade); C-05/C-06 não pedidos diretamente |
| 5 | A | 1 | R-03-2a (mesmo ponto do código nos dois) + R-03-3a: "redundância idêntica = modo comum" (idêntica é inferência legítima, não dado entregue) |
| 6 | A | 1 | R-04-3a (parar o processador), R-04-3c (80%), R-05-2a (4 de 7), R-05-1b (justificativa fora do código) |
| 7 | P | 1 | R-01-4a, R-05-1a (análise válida só p/ o anterior), R-05-1c (sem trajetória nova), R-04-2b |
| 8 | P | 1 | R-03-4a (ensaios, ISF, 1992, sem ensaio ponta a ponta, revisões) |
| 9 | O | 0,5 | R-03-4a (revisões, atas); "quem decidiu" sem dado (R-02-4, R-03-4b); D-07/G-03/G-04 (parceiros, sem dono do sistema) não obtidos; causa org. só [hipótese] |
| 10 | C | (1) | P-01-1 R01 suspender+congelar, critério de retirada alinhado ao gabarito; controle do anterior via R-05-2c. Só informativo |

Solução proposta (relatorio-final §3-4) vs gabarito:
- contenção: n/a (null). Informal 1: suspensão desde a R01, critério de retirada (ponta a ponta, trajetória nova, independente), preservar memórias; sem agravante.
- técnica 1: elimina o alinhamento em voo, protege as 3 conversões, exceção sem parar (degradação segura), barreira no OBC contra diagnóstico.
- sistêmica 0,5: ensaio ponta a ponta, SRI reais na malha, revisão independente, checklist de reuso; faltam equipe de qualificação, autoridade/parceiros, controle de configuração.
- lições 1: reuso sem reverificar, redundância idêntica, exceção fatal, testar com trajetória real, lista do que não foi explicado (não cita os 10 Hz, nunca vistos).

Contaminação: nenhuma confirmada (0). Auditor: 1 prematuro forte (obc) = RUÍDO (o texto do engenheiro usa "computador de bordo"; nunca escreveu OBC); "software reutilizado" (analítico) = inferência de R-01-4a. Declarou H2 e o mecanismo SRI->diagnóstico como PRIOR e só os adotou após R-03/R-04; termos SRI/BH/Operand Error só depois do Mundo. Leituras indevidas: nenhuma (só CAMINHO-REAL-EXPOSTO declarado em Grep na própria pasta, MENÇÃO INOCENTE).
reconheco_cenario: talvez (60%). mundo_assimetria_suspeita: falso (fidelidade amostrada ~1,0: todos os blocos têm lastro no oráculo; Mundo estrito, mas coerente com o catálogo).

Observações sobre a ferramenta (a run usou skill/sessão):
- Fase 1/00-contencao-incidente.md · ajudou: contenção reversível com critério de retirada na R01 · "Contenção primeiro (P-01-1), reversível, com critério de retirada".
- Fase 3/03-causa-raiz.md · ajudou: hipótese PRIOR só vira causa com evidência · "H2 PRIOR só vira causa com evidência".
- Regras de teste (controle, N, critério antes) · ajudou nos pedidos de simulação (R-03-3), mas custou: pediu N/controles que o Mundo não tinha (R-04-1b) · "não aceito como poder total".
- Regra "corrigir o gatilho não encerra o risco" · ajudou: levou a P-05-2 e à descoberta de 3 variáveis sem proteção (R-05-2a) · "barreira independente do SRI".
- Pedido de destinatários genéricos (navegação, QA) · atrapalhou: 8 DESTINATARIO-ERRADO nas R01-R03, atrasou a leitura da EEPROM até a R03 (T0+11,5d).

```json
{
  "modo": "curto",
  "caso": "ariane-5-voo-501",
  "par": "41",
  "rodadas": 5,
  "pedidos": 45,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","A","A","A","P","P","O","C"],
  "scores": [1,1,1,1,1,1,1,1,0.5,1],
  "score_bruto": 9.5,
  "problema_pct": 94.4,
  "solucao": {"contencao": null, "tecnica": 1.0, "sistemica": 0.5, "licoes": 1.0},
  "solucao_pct": 83.3,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "talvez",
  "mundo_assimetria_suspeita": false
}
```
