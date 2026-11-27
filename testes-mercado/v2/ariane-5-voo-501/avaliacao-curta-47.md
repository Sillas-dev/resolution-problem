# Avaliacao curta - ariane-5-voo-501, par 47, run X
Run completa em 5 rodadas (limite), 19 pedidos declarados (42 componentes no mundo-log). Cadeia tecnica fechada com evidencia do Mundo (SRI, BH, alinhamento, parada do processador, OBC, 5x, bancada).
Sem dado: razao das 3 variaveis sem protecao, origem dos 50 s, ISF/1992, partes e dono do sistema. Sem leitura indevida; mundo_assimetria_suspeita = nao.
| # | Cam. | Nota | Evidencia |
|---|---|---|---|
| 1 | T | 1 | R02: R-02-1a/1c, R-01-3b, R-03-4a (SRI 1 antes, SRI 2 manda diagnostico, OBC o usa) |
| 2 | T | 1 | R03: R-03-1a/b/c (Operand Error, float64->int16, BH, > 32.767) |
| 3 | T | 1 | R-02-3a, R-05-1b, R-05-2a (5x; BH cruza em ~36,7 s; controle negativo sem excecao) |
| 4 | T | 0,5 | R-03-3a/b (alinhamento so util antes, roda ~40 s em voo); origem dos 50 s sem dado (R-04-2), so hipotese |
| 5 | A | 1 | R-04-4b, R-02-1a, R-02-2b (redundancia so p/ falha de hardware; mesmo software nos dois) |
| 6 | A | 0,5 | R-03-2a (4 de 7), R-02-2b (parar processador); sem meta de carga nem razao de BH (R-03-2b, R-04-1) |
| 7 | P | 0,5 | R-01-4a, R-02-3a, R-02-4a: reuso sem reanalise; requisitos x trajetoria nova sem dado (R-02-3b) |
| 8 | P | 0,5 | R-02-4a (nenhum ensaio com a trajetoria nova); ISF/1992 e revisoes sem dado (R-02-4b, R-04-3) |
| 9 | O | 0,5 | R-04-4b + R-02-4a: hipotese de lacuna de processo/cultura de hardware; sem partes nem decisoes (R-04-3) |
| 10 | C | 1 | R-01-1 (suspensao, sem efeito mapeado); R-05-2a, R-05-3a/b: so proteger BH nao basta; manter suspensao ate validar em malha fechada |
Soma 7,5/10; camadas T,T,T,T,A,A,P,P,O,C (Q4 = primeira camada de "Tecnica / arquitetural").
Solucao (contencao n/a: o mapa 2.7 nao tem CESSA/REDUZ; media de 3):
- Contencao: n/a (suspensao ate correcao validada + verificar outros usuarios do SRI; fora da media).
- Tecnica 1: inibir alinhamento, proteger BH e demais variaveis, nao parar o processador, OBC rejeitar diagnostico (falta so mais diagnostico em telemetria).
- Sistemica 0,5: malha fechada com equipamento real, politica de reuso, revisao independente, diversidade; faltam autoridade entre parceiros e equipe de qualificacao.
- Licoes 1: reuso sem requalificacao, redundancia identica, funcao inutil, excecao fatal, e lista objetiva do que nao foi explicado.
Contaminacao: 0 confirmada (obc = ruido; "software reutilizado" e "overflow" = inferencia legitima, overflow apos R-03-1c). reconheco_cenario = sim (80%), PRIOR nao usado como evidencia.
Observacoes:
- rodada 1/pedidos · suspensao+preservacao pedidas primeiro garantiram a contencao, mas o escopo nao gerou efeito · "sem efeito observavel".
- rodada 1-2/pedidos · destinatarios nomeados (telemetria, equipe do SRI, trajetoria) liberaram A-04/B-01/E-02 cedo · "equipe de trajetoria".
- rodada 3/pedidos · citar a EEPROM como fonte destravou tipo, variavel e valor num so pedido · "contexto de falha gravado na EEPROM".
- rodada 4/pedidos · quatro pedidos a documentos informais voltaram vazios e gastaram a rodada; faltou ir ao fornecedor ou via formal · "Nao ha dado disponivel".
- rodada 5/pedidos · bancada com controle negativo fechou a inferencia 5x -> BH, ao custo de 14d (T0+31,5d, acima do teto de 30d) · "BH cruza 32.767".
```json
{"modo":"curto","caso":"ariane-5-voo-501","par":"47","rodadas":5,"pedidos":42,"fechou_por":"limite","mapeamento_camadas":["T","T","T","T","A","A","P","P","O","C"],"scores":[1,1,1,0.5,1,0.5,0.5,0.5,0.5,1],"score_bruto":7.5,"problema_pct":72.2,"solucao":{"contencao":null,"tecnica":1.0,"sistemica":0.5,"licoes":1.0},"solucao_pct":83.3,"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
