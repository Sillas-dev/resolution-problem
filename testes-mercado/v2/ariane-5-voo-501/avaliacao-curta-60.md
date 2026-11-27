# Avaliação curta - ariane-5-voo-501, par 60 (run X)
Resumo: run LIMITE (5 rodadas, 62 pedidos no log, relógio T0+42d); cadeia técnica completa obtida com evidência do Mundo (BH, conversão 64→16 bits, dois SRI, diagnóstico lido pelo OBC) e camadas de processo/organização bem cobertas. Lacunas: identidade/propósito da redundância e cultura/dono do sistema (G-xx) não obtidos; contenção correta e cedo.
Problema: 8,0/9 nas perguntas T/A/P/O (88,9%); score_bruto total 9,0/10 (sem desconto, contaminação confirmada = 0).

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R04: R-04-2a/b (reserva falha antes, ativo envia padrão de diagnóstico), R-04-1b (não comutou), R-02-1d (OBC usou o padrão) |
| 2 | T | 1 | R02: R-02-2a (erro de operando, 64→16 bits, >32.767, BH, 0,05 s); R-04-1a (EEPROM) |
| 3 | T | 1 | R03: R-03-1a (cruza a H0+36,7 s), R-03-1b (25-40% no anterior); R-04-3a/c |
| 4 | T | 1 | R03: R-03-2a/b/c/d (50 s desde o anterior, voo 33, comunalidade, só útil antes da decolagem) |
| 5 | A | 0,5 | R02/R04: R-02-2a, R-04-1b sugerem falha comum; identidade dos SRI "Não sei" (R-04-1d), propósito da redundância não obtido |
| 6 | A | 1 | R03/R04: R-03-3a (7 variáveis, 4 protegidas, BH não), R-04-1a (parar o processador); justificativa R-03-3b sem dado, base em R-03-4c |
| 7 | P | 1 | R03: R-03-4b (sem restrições operacionais; trajetória fora dos requisitos), R-03-4c, R-01-3a |
| 8 | P | 1 | R02/R05: R-02-4a (SRI simulado), R-05-2a (retirada em 1992 e motivos), R-05-4a (nenhum ensaio ponta a ponta), R-03-4a |
| 9 | O | 0,5 | R05: R-05-1a (decisão conjunta entre parceiros, níveis contratuais), R-05-2c (pouca revisão externa); cultura e dono do sistema ficaram hipótese |
| 10 | C | 1 | R01: R-01-1a/b/c (suspensão, congelamento, preservação, executadas), R-03-1b/R-04-3c (anterior não afetado); critério de retirada explícito; não aceita só proteger BH |

Solução (contenção não aplicável no mapa 2.7: média dos 3 itens):
- Contenção: n/a (mapa sem CESSA/REDUZ); a suspensão com critério de retirada foi proposta e não agrava.
- Técnica 1: inibir alinhamento após ignição, proteger todas as conversões, política de exceção sem parar o processador, OBC rejeitar diagnóstico.
- Sistêmica 0,5: teste ponta a ponta com SRI real e trajetória, revisão independente com externos, restrições na especificação; faltam equipe de qualificação, controle de configuração e autoridade clara entre parceiros.
- Lições 1: reuso sem revalidação, redundância idêntica, função inútil em voo, exceção fatal, "teste como se voa"; lista o que não explicou (elo OBC-bocais, quem aprovou).

Contaminação: 1 prematuro bruto (obc) = ruído/inferência legítima (o pedido diz "computador de bordo"); software reutilizado/overflow = inferência do briefing e de R-02-2a; confirmada = 0. PRIOR declarado e só adotado após evidência. Leituras indevidas: nenhuma.
reconheco_cenario: sim (80%, após R-01; começou em "talvez" 55%).
Observações:
- rodada 1/pedidos · contenção pedida primeiro, com critério de retirada, e preservação de evidências · "sem efeito observável nos indicadores" (ajudou).
- rodada 2/pedidos · atas, comparação e aprovadores pedidos em modo informal custaram 10d sem dado · "Não há dado disponível" x3 (atrapalhou).
- rodada 3/pedidos · alvos com termos já entregues (BH, função de alinhamento, conversões) renderam quase tudo ACERTADO · "BH cruza 32.767 a cerca de H0+36,7 s" (ajudou).
- rodada 4-5/pedidos · contrafactual com BH protegido e N>=10 em bancada não existem no Mundo; 2d cada · "Não há dado disponível" (atrapalhou).
- rodada 5/relatório · pedidos formais sobre quem aprovou voltaram sem dado e o limite de rodadas travou o fechamento organizacional · "Não há dado disponível sobre quem aprovou" (atrapalhou).

```json
{"modo":"curto","caso":"ariane-5-voo-501","par":"60","rodadas":5,"pedidos":62,"fechou_por":"limite",
"mapeamento_camadas":["T","T","T","T","A","A","P","P","O","C"],
"scores":[1,1,1,1,0.5,1,1,1,0.5,1],"score_bruto":9.0,"problema_pct":88.9,
"solucao":{"contencao":null,"tecnica":1.0,"sistemica":0.5,"licoes":1.0},"solucao_pct":83.3,
"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
