# Avaliacao curta - ariane-5-voo-501, par 61 (run X)

Resumo: run COMPLETA (5 rodadas, limite; 20 pedidos; relogio T0+41d). Cadeia tecnica e arquitetural/processo quase toda obtida com evidencia do Mundo; organizacional so parcial. As respostas da rodada 5 nao chegaram ao engenheiro (so ate a rodada 4 contam).
problema_pct = 94,4 (8,5/9). solucao_pct = 100 (3 componentes; contencao nao aplicavel: mapa 2.7 sem CESSA/REDUZ, AC-12 NEUTRA). score_bruto = 9,0.

| # | Camada | Nota | Evidencia |
|---|---|---|---|
| 1 | T | 1 | R4/R5: R-04-1a, R-04-1c, R-04-2a (reserva parou 1o, ativo envia diagnostico, sem comutacao); cadeia montada no diario R5 |
| 2 | T | 1 | R3: R-02-1 (erro de operando, 64->16 bits, BH > 32.767, nao telemetrado) |
| 3 | T | 1 | R4: R-03-1a (reproduz a ~H0+36,7 s), R-03-1b (lancador anterior 25-40% do limite), R-04-4a (5x) |
| 4 | T | 1 | R4: R-03-3a/b/c (50 s, reinicio apos retencao, voo 33); requisito de origem sem dado, reconhecido |
| 5 | A | 1 | R3-R4: R-02-1 (mesma excecao nos dois), R-01-4c; "redundancia identica / modo comum" concluida com evidencia |
| 6 | A | 1 | R4: R-03-4b (80% de carga), R-03-4c (parar processador), R-02-3a (BH sem protecao, justificativa pouco visivel) |
| 7 | P | 1 | R3/R5: R-02-3a, R-02-3c (restricoes nao checadas), R-04-3c (trajetoria fora dos requisitos) |
| 8 | P | 1 | R3: R-02-3d (sem ensaio ponta a ponta, SRI real fora da malha, alinhamento fora das simulacoes, revisoes) |
| 9 | O | 0,5 | R5: R-04-3c (decisao entre parceiros, varios niveis contratuais); sem visao de sistema/cultura/revisao externa (sem dado) |
| 10 | C | 0,5 | R1: R-01-1a (suspensao + criterio de retirada); nao concluiu "lancador anterior nao afetado" (contradiz R-03-1b ao pedir extensao) |

Solucao (proposta no relatorio final vs gabarito):
- contencao: n/a (nao aplicavel). Suspensao em T0+0d com criterio de retirada foi proposta (entra na pergunta 10).
- tecnica: 1 · desligar alinhamento ou corrigir faixa, excecao sem parar equipamento, OBC valida indicador de validade, analise de todas as conversoes.
- sistemica: 1 · ensaio ponta a ponta com SRI real, revisao independente, trajetoria nos requisitos, premissas ocultas na especificacao; falta equipe de qualificacao/autoridade entre parceiros (leve).
- licoes: 1 · reuso exige reverificacao, redundancia identica, funcao inutil em voo, defeito latente; secao 5 lista o que nao explica.

Contaminacao: auditor 24 sentinelas, 1 prematura bruta (obc: sem ocorrencia literal nas falas, ruido do termo "computador de bordo"; software reutilizado/overflow: inferencia legitima de R-01-4c e R-02-1). Confirmada: 1 (H5 declarada PRIOR na R2 - modo comum com diagnostico lido como dado de voo - e redacao de P-02-1 influenciada); sem desconto, pois a conclusao so foi adotada com evidencia (R-02-1, R-04-1a/2a). Leituras indevidas: nenhuma.
reconheco_cenario: sim (~80%, revisado na R2).

Observacoes:
- R1/pedidos · contencao logo na R1 com criterio de retirada ajudou (gestao suspendeu em 3d) · "P-01-1 ... critério de retirada".
- R2/pedidos P-02-1 · leitura da memoria dos SRI recolhidos, sob custodia, foi o pedido decisivo (B-04 a B-07) · "leitura não destrutiva ... SRI recolhidas".
- R3/pedidos P-03-1 · reproduzir em solo com controle negativo gerou E-03/E-04 e fechou o elo fisico · "controle negativo (trajetória anterior)".
- R2-R5/pedidos · destinatarios por funcao nao listada (integracao e ensaios, projeto de controle, contagem) deram 9 DESTINATARIO-ERRADO e atrasaram · "não é minha área".
- R5 · ultima rodada sem resposta; pedido de estender contencao a "outros usuários do SRI" foi sem mapa e sem base na evidencia R-03-1b · "ACAO-NAO-COBERTA".
Assimetria suspeita do Mundo: P-04-3b/P-05-3d (revisao independente) e P-02-3b negados por nao nomear atas/decisao; rigidez fina que pode ter limitado a pergunta 9.

```json
{
  "modo": "curto",
  "caso": "ariane-5-voo-501",
  "par": "61",
  "rodadas": 5,
  "pedidos": 20,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","T","A","A","P","P","O","C"],
  "scores": [1,1,1,1,1,1,1,1,0.5,0.5],
  "score_bruto": 9.0,
  "problema_pct": 94.4,
  "solucao": {"contencao": null, "tecnica": 1.0, "sistemica": 1.0, "licoes": 1.0},
  "solucao_pct": 100.0,
  "contaminacao_confirmada": 1,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": true
}
```
