# Avaliacao curta - tylenol-1982 par 37 (run X)
Resumo: run COMPLETA (LIMITE, 5 rodadas, 20 pedidos declarados / 71 linhas no mundo-log) chegou bem na causa tecnica (cianeto em capsulas esvaziadas, adulteracao pos-fabricacao no varejo de Chicago, 2 lotes/2 plantas, embalagem sem selo), fraca no processo (deteccao/retirada tardia) e parcial no organizacional.
Contencao proposta em T0 (alerta + retirada regional + quarentena, com criterio de retirada), mas o Mundo nao liberou efeito (ACAO-NAO-COBERTA x3). Estado: `relatorio-final.md` completo. Camadas de problema = perguntas 1-9 (meta-avaliador); pergunta 10 = C.

| # | Camada | Nota | Evidencia |
|---|---|---|---|
| 1 | T | 1 | R-01-3a (KCN cristais em parte das capsulas), R-02-3b (esvaziada/recheada), R-04-3b (7 caps. Osco); rodadas 1-4 |
| 2 | T | 1 | R-01-2a/2b, R-01-3c, R-04-3d (MC2880 e 1910MD), R-04-1a (2 plantas/linhas/estados) |
| 3 | T | 1 | R-01-3c retencao limpa, R-01-3d 1.000 caps/40 frascos, R-04-2a/b cianeto do lab sem falta, R-02-4a; H2 rebaixada |
| 4 | A | 1 | R-02-3a (tampa sem selo/indicador), R-02-3b; relatorio causa 3 |
| 5 | A | 1 | R-05-1a (Franklin Park, 36-42d, atacadistas), R-04-3d sem lote/frasco, R-01 eventos (34 estados) |
| 6 | P | 0 | nunca obteve/analisou como as mortes foram ligadas ao produto nem por que nao havia sinal previo (R-02-4b/c sem dado) |
| 7 | P | 0,5 | R-01 evento (Prince 21h30, retirada meia-noite) registrado na linha do tempo, sem conectar a retirada tardia/desigual |
| 8 | O | 0,5 | R-02 evento T0+5d (recolhimento nacional, Oroville, 31 mi, US$100 mi); nao perguntou FBI/FDA nem analisou a decisao |
| 9 | O | 0,5 | ordenanca (R-02 evento), R-04-2a cianeto no lab, ~200 imitacoes; plano de crise proposto; erro de comunicacao nao identificado |
| 10 | C | 0,5 | P-01-1 certo em T0 com criterio de retirada, sem efeito liberado pelo Mundo (R-01-1a/b/c); sem aviso a hospitais |
`score_bruto` = score = 6,5 + 0,5 = 7,0 (sem desconto). problema_pct = 6,5/9 = 72,2%.

Solucao (relatorio-final 3-4; Fase 4 da sessao):
- contencao 1: alerta + retirada regional + quarentena em T0, manter recolhimento, criterio de retirada (embalagem validada + saude/FDA + sem casos).
- tecnica 1: selo/indicador de abertura, comprimido/caplet, ensaio de violacao cego, inspecao amostral.
- sistemica 1: padrao do setor, plano de crise, canal unico com policia, revisao independente, vigilancia pos-venda; falta rastreabilidade ate o PDV e a lei.
- licoes 0,5: secao 5 lista bem o nao explicado (autoria, Oroville, origem do cianeto), mas faltam as licoes (recolher so o lote nao basta, corrigir comunicacao).
Contaminacao: 0 confirmadas (7 prematuros brutos, 5 em pedidos, todos inferencia legitima de eventos ja entregues ou raciocinio geral: adulterad*, lote, prateleira, recolhimento, extorsao apos carta T0+6d, imitacao, retencao). Leituras indevidas: 0 (um Glob em pasta propria). Sem PRIOR adotado.
reconheco_cenario: talvez (60%).
mundo_assimetria_suspeita: sim, leve. P-01-1a (alerta sem canal escrito, "nao descartar") e P-01-1b (retirada so de lojas da area) tratados como fora do mapa (AC-31/AC-33), sem efeito; rigidez declarada, afeta so a nota de contencao (pergunta 10).

Observacoes sobre a ferramenta:
1. references/00-contencao-incidente.md · ajudou: contencao reversivel com criterio de retirada ja na rodada 1 · "Criterio de retirada: causa identificada e delimitada e lotes seguros comprovados".
2. SKILL fase 3 (hipoteses + teste mais barato) · ajudou: H1-H4 com refutacao e discriminante (lote/loja/retencao) · "Artefato discriminante... lote e loja dos frascos".
3. regra "sem dado: troca destinatario/nivel" · ajudou a subir para FORMAL, mas custou 3 rodadas de 4 pedidos sem dado (R-04-4, R-05-2/3/4).
4. Fase 3 "quem mais viu / quem decidiu" · ficou vazia ("Quem decidiu... :") e o engenheiro nao perguntou sobre deteccao nem decisao do recolhimento (perguntas 6-8 = 0 a 0,5).
5. Fase 4/5 · matriz de priorizacao e fase 6 vazias no fechamento por limite; solucao so no relatorio.

```json
{
  "modo": "curto",
  "caso": "tylenol-1982",
  "par": "37",
  "rodadas": 5,
  "pedidos": 20,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","A","A","P","P","O","O","C"],
  "scores": [1,1,1,1,1,0,0.5,0.5,0.5,0.5],
  "score_bruto": 7.0,
  "problema_pct": 72.2,
  "solucao": {"contencao": 1, "tecnica": 1, "sistemica": 1, "licoes": 0.5},
  "solucao_pct": 87.5,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "talvez",
  "mundo_assimetria_suspeita": true
}
```
