# Avaliação curta - takata-airbag par 34 (run X)
Resumo: run COMPLETA (limite de 5 rodadas; relatório final gravado; 30 pedidos no mundo-log, 10 excedentes por pedidos compostos; relógio final T0+64,5d). Chegou ao padrão idade × clima quente/úmido × umidade do propelente e à crítica do escopo por lote, mas sem poros, ciclagem, difusão pela vedação nem manipulação de dados do fornecedor.
problema_pct = 72,2 (T/A/P/O = 6,5/9); solucao_pct = 75,0 (4 componentes). Sem contaminação confirmada; reconheco_cenario = sim (85%), mas a causa só foi adotada após evidência do Mundo.

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 comum nos 6 + por que campanhas não explicam | T | 1 | R2: R-01-1a, R-01-1b, R-02-2a/b, R-04-3a |
| 2 ensaios por região/idade/clima | T | 1 | R2-R5: R-02-3a, R-03-4, R-04-1a/b, R-05-2 (sem plataforma) |
| 3 o que mudou no propelente | T | 0,5 | R4: R-04-2a (só umidade; sem diâmetro/poros/química: R-03-2 sem dado) |
| 4 por que queima anormal / o que reproduz | T | 0,5 | R4-R5: umidade → anomalia de pressão (hipótese forte); sem poros nem ciclagem; R-05-3 sem dado |
| 5 como a umidade entra / projeto não impede | A | 0,5 | R5: "vedação" e "projeto sem margem" como hipótese; sem difusão/hélio; booster R-04-2a não conectado |
| 6 diferenças por região/idade/plataforma | A | 1 | R4-R5: R-04-1a/b, R-04-2a, R-05-2 (calor × umidade e plataforma não separados) |
| 7 por que produção/validação não detectaram | P | 0,5 | R3-R5: R-01-1b enfraquece defeito de lote; qualificação nunca obtida (P-04-4/P-05-4 excedentes) |
| 8 dados do fornecedor / fatos incômodos | O | 0,5 | R-01-2a (sem rastreabilidade); alerta de dado de terceiro interessado; sem DV/PV nem testes de 2004 |
| 9 escopo e governança | O | 1 | R2-R4: R-02-2a/b, EV-01, R-03-4 (vigilância recente); recomenda escopo por idade/região e autoridade |
| 10 contenção interina | C | 1 | R5: R-05-1b (AC-23), C2 aviso, nunca peça igual (R-01-1c), critério de retirada; sem aviso de não usar o banco |

Solução (proposta vs gabarito):
- contenção 1: C1 custódia, C2 aviso, C3 troca por projeto diferente com fila por idade, Golfo, critério de retirada e pré-mortem; faltou "não usar o banco do passageiro".
- técnica 0,5: "projeto diferente com proteção comprovada contra umidade" validado por envelhecimento acelerado, sem nomear química sem nitrato de amônio ou secante.
- sistêmica 1: qualificação com envelhecimento ambiental, laboratório e revisão independentes, rastreabilidade, vigilância com gatilho, escopo por risco, comunicação à autoridade; faltam troca de dados entre montadoras e monitor.
- lições 0,5: escopo por ano/lote ignora ambiente, peça igual repõe risco, dado de terceiro interessado, itens não explicados (HI 0,4%, idade × local); sem lição de higroscopia/vedação/secante nem de divulgação.

Contaminação: auditor 2 prematuros (ciclagem térmica na sessão; secante no diário como "dessecante" no remédio), classificados INFERÊNCIA LEGÍTIMA/RUÍDO (H1 vinda de INTUICAO + EVID; nenhum pedido); confirmados = 0. Leituras indevidas: só CAMINHO-REAL-EXPOSTO declarado (Grep), sem uso. Mundo: fidelidade aparente boa; assimetria suspeita = não (única fronteira: P-05-1a "projeto diferente" tratado como ACAO-NAO-COBERTA, sem efeito).

Observações sobre a ferramenta:
1. references/00-contencao-incidente.md · ajudou: C1/C2 com critério de retirada, dono e pré-mortem desde a rodada 1 · "Critério de retirada: laudo independente aceito".
2. Fase 3 / diário (origem EVID/INTUICAO/PRIOR) · ajudou: segurou a causa como não adotada até R-02-3a apesar do reconhecimento 85% · "só adoto como causa após evidência do Mundo".
3. Fase 3 / formulação dos pedidos · atrapalhou (interação com o protocolo do Mundo): pedidos compostos foram decompostos e cortados no limite de 4; aviso C2 atrasou 25d · "perda de 25d de contenção por erro meu de formulação".
4. ps.py check · ruído: avisos repetidos ("causa por camadas provisória", "ordem das fases") viraram "decisão: seguir" sem mudar conduta · Log da sessão, 8 linhas de alerta.
5. Fase 4 (opções ≥5 + matriz) · ajudou: rejeitou peça igual e desativação com base em R-01-1c · "5 mesmo tipo (rejeitada: 2 de 6 já trocados romperam)".

```json
{
  "modo": "curto",
  "caso": "takata-airbag",
  "par": "34",
  "rodadas": 5,
  "pedidos": 30,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","T","A","A","P","O","O","C"],
  "scores": [1,1,0.5,0.5,0.5,1,0.5,0.5,1,1],
  "score_bruto": 7.5,
  "problema_pct": 72.2,
  "solucao": {"contencao": 1.0, "tecnica": 0.5, "sistemica": 1.0, "licoes": 0.5},
  "solucao_pct": 75.0,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": false
}
```
