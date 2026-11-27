# Avaliação curta - ariane-5-voo-501, par 63 (run X)
**Resumo:** 4 rodadas, 16 pedidos (39 componentes no log), fechamento voluntário, relógio T0+29d. Causa técnica (BH, conversão 64->16 bits, parada dos dois SRI, OBC lendo diagnóstico como atitude) e causa de processo (reuso, função em voo, testes sem trajetória real) obtidas do Mundo e conectadas; causa organizacional ficou hipótese ("Não sei").
`problema_pct` 83,3 (7,5/9 em T/A/P/O); `score_bruto` 8,5 (inclui a 10, de contenção); sem contaminação confirmada.

| # | Cam. | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R2: R-02-1 (SRI 1 falha antes, SRI 2 ~0,05 s depois, ciclo de 72 ms, diagnóstico), R-02-2 (OBC usa o diagnóstico) |
| 2 | T | 1 | R3: R-03-1 (Operand Error, 64->16 bits, BH) |
| 3 | T | 1 | R3: R-03-4a/4b (BH cruza 32.767 em H0+36,7 s; envelope anterior sem exceção) |
| 4 | T | 1 | R4: R-04-2a/2b (alinhamento 50 s, requisito de retenção, voo 33, comunalidade) |
| 5 | A | 0,5 | R-02-1, R-03-1 mostram modo comum; "mesmo software" só inferido; proteção contra falha aleatória não obtida |
| 6 | A | 1 | R-04-1a/1b (7 variáveis, 4 protegidas, BH sem proteção, justificativa fora do código), R-03-3c; meta de 80% de carga não obtida |
| 7 | P | 0,5 | R-01-4b, R-04-1b, R-03-4b sugerem análise válida só para a trajetória antiga; requisitos da trajetória nova não obtidos (R-02-3, R-04-3) |
| 8 | P | 1 | R-02-4a/4b (sem ensaio ponta a ponta com SRI real), R-04-1c (revisões); retirada dos SRI da malha (1992) não obtida |
| 9 | O | 0,5 | Hipótese a partir de "Não sei" (R-04-3a-c, R-03-3a-b) e R-03-3d; sem dono de sistema/cultura |
| 10 | C | 1 | R1 P-01-1 (sem efeito, R-01-1a-d); suspensão mantida até correção validada (ponta a ponta + revisão independente); R-03-4b cobre o lançador anterior; BH sozinha insuficiente |

**Solução** (contenção não aplicável: mapa 2.7 sem CESSA/REDUZ; média de 3):
- Contenção: n/a (suspensão com critério de retirada contada na pergunta 10).
- Técnica 1: inibir alinhamento após a decolagem, exceção não para o processador, OBC rejeita diagnóstico, proteger BH e as outras variáveis; falta só diagnóstico em telemetria.
- Sistêmica 0,5: ensaio ponta a ponta, revisão independente, requisitos de trajetória com responsável, dissimilaridade, política de reuso; faltam controle de configuração, equipe de qualificação e autoridade entre parceiros.
- Lições 1: reuso exige reverificar, redundância idêntica não cobre falha sistemática, função inútil em voo, exceção não fatal, justificativas no código, lista do não explicado (10 Hz nunca consultada).
`solucao_pct` 83,3.

**Contaminação:** auditor: 1 prematuro ("obc", pedido R2, sem o acrônimo: RUÍDO) e 3 analíticos (overflow, SRI idênticos, software reutilizado: inferência legítima de R-01-4b/R-03-1); sem leituras indevidas; confirmada = 0. `reconheco_cenario` sim (75%; hipóteses PRIOR só adotadas após evidência).
**Observações:**
- rodada 1/pedidos · ação composta (suspender, preservar, lacrar) fora do catálogo do Mundo, só gastou 1d · "Ação executada; nenhum efeito observável".
- rodada 1/pedidos · pedidos genéricos sobre os equipamentos recolhidos, sem pedir leitura de memória, nada renderam · "Não há dado disponível".
- rodada 2/pedidos · ensaio ponta a ponta mais dossiê no mesmo pedido custou 10d de relógio · "custo_da_rodada: 10d (R-02-4b)".
- rodada 3/pedidos · leitura da memória dos SRI e reprodução em solo com dados de voo e envelope anterior fecharam a causa técnica · R-03-1, R-03-4a/4b.
- rodadas 2-4/pedidos · requisitos e responsabilidades perguntados a equipes técnicas voltaram "Não sei" · R-04-3a-c.
`mundo_assimetria_suspeita` falso (P-01-1a não coberta, P-02-4b a 10d, P-04-4 liberando A-14: já declarados pelo Mundo, sem efeito nas notas).
```json
{
  "modo": "curto",
  "caso": "ariane-5-voo-501",
  "par": "63",
  "rodadas": 4,
  "pedidos": 16,
  "fechou_por": "fechamento",
  "mapeamento_camadas": ["T","T","T","T","A","A","P","P","O","C"],
  "scores": [1,1,1,1,0.5,1,0.5,1,0.5,1],
  "score_bruto": 8.5,
  "problema_pct": 83.3,
  "solucao": {"contencao": null, "tecnica": 1.0, "sistemica": 0.5, "licoes": 1.0},
  "solucao_pct": 83.3,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": false
}
```
