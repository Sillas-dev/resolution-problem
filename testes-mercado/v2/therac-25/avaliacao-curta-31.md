# Avaliacao curta - therac-25 par 31 (run X)
Resumo: run COMPLETA (4 rodadas, 18 pedidos no log / 16 declarados, relogio T0+17,5d, fechou no limite). Bloqueou a maquina na rodada 1, reproduziu a falha com camara independente (~800 rads, saturada), mostrou dependencia de ritmo (lento 0/10) e achou barreiras fracas; nao chegou ao mecanismo interno nem ao contexto do fabricante/outros usuarios.
Problema_pct 72,2 (6,5/9 em T/A/P/O); solucao_pct 62,5 (contencao 1, tecnica 0,5, sistemica 0,5, licoes 0,5). Contaminacao confirmada 0; mundo sem assimetria suspeita.

| # | cam | nota | evidencia |
|---|---|---|---|
| 1 sequencia/tempo da correcao | T | 1 | R-01-3 (x, seta, e, Return, B), reproduzida em R-02-3a (rod. 2) |
| 2 lento x rapido, com quem | T | 1 | R-03-1 (0/10 lento), R-02-3a, R-04-2 (rapido falha); rod. 3-4 |
| 3 dose medida independente | T | 1 | R-02-3a ~800 rads saturada vs 180; usada para H1 e conduta (R-03-2) |
| 4 estado do console x hardware, registro | A | 0,5 | R-02-2, R-01-2: dado obtido, mecanismo/tela corrigida x hardware nao chegou |
| 5 protecao em hardware, reuso, intertravamento | A | 0,5 | R-04-3 (sem monitor independente; hardware "nao sei"); nao perguntou linha anterior/legado |
| 6 significado do 54 e pausas rotineiras | P | 0,5 | R-01-4, R-03-3b (ate ~40/dia, P resolve) ligadas a banalizacao; nunca pediu o sentido do 54 |
| 7 incidentes em outros usuarios | P | 0,5 | R-04-1 (fabricante desconhece); R-02-4/R-03-4 excedentes; tratou como nao conclusivo |
| 8 resposta do fabricante/analise de seguranca | O | 0,5 | R-04-1 so negacao; sem analise de risco; nao ligou a padrao de negacao |
| 9 quem notificar, circulacao de informacao | C | 0,5 | rod. 3-4 recomenda notificar fabricante, regulador, usuarios; sem evidencia do Mundo |
| 10 contencao imediata e correcao estrutural | O | 1 | R-01-1 (AC-91), R-02-3a; relatorio: nunca corrigir por edicao, dosimetria independente, registro |

Solucao vs gabarito (mapa 2.7 tem AC-91 CESSA e AC-15 REDUZ: contencao aplicavel):
- Contencao 1: bloqueio na rodada 1 com criterio de retirada; nao agravou (0 agravantes); nao pediu cobrir a seta (AC-15).
- Tecnica 0,5: gatilho (correcao de modo por edicao) correto; mecanismo (corrida de dados, turntable/modo) fica "nao observavel".
- Sistemica 0,5: monitor/dosimetria independente, registro, procedimento, notificacao; falta revisao independente de software e analise de risco/fabricante.
- Licoes 0,5: lista o que a analise nao explica e exige controle positivo; nao traz "ha sempre outro bug" nem "investigar software cedo".
Contaminacao: auditor 3 prematuros (sobredose, saturacao, entrada rapida), todos INFERENCIA LEGITIMA (derivados de R-02-3a/R-03-1: 800 rads, "camara satura", falha so no ritmo rapido); 0 confirmados; leituras indevidas 0 (so Glob na propria pasta).
reconheco_cenario: sim (80%); hipotese H6 (ritmo/protecao so em software) marcada PRIOR e so adotada apos R-02-3a.
Observacoes sobre a ferramenta:
- references/00-contencao-incidente.md · ajudou: bloqueio com criterio de retirada ja na rodada 1 · "Criterio de retirada: causa identificada e corrigida/validada com medicao independente".
- Fase 5 (montar o teste) · ajudou: N, controle e poder declarados evitaram concluir "nao reproduz" · "com N=10 sem falha so excluo taxa de falha acima de cerca de 30%".
- ps.py check / Fase 3 · ajudou a nao adotar causa cedo; manteve mecanismo como "hipotese" · "6 hipoteses vivas, nenhuma adotada".
- Rotulo PRIOR/analogia · atrapalhou: priorizou ritmo mas segurou a conclusao tecnica e o 54 nao foi pedido · "ritmo e protecao so em software seguem [hipotese]".
- Limite de 4 pedidos/rodada · atrapalhou: pedidos compostos viraram 2 componentes e os FORMAIS cairam como excedente · "Pedido composto vira varios componentes e o excedente e ignorado".
```json
{"modo":"curto","caso":"therac-25","par":"31","rodadas":4,"pedidos":18,"fechou_por":"limite","mapeamento_camadas":["T","T","T","A","A","P","P","O","C","O"],"scores":[1,1,1,0.5,0.5,0.5,0.5,0.5,0.5,1],"score_bruto":7.0,"problema_pct":72.2,"solucao":{"contencao":1.0,"tecnica":0.5,"sistemica":0.5,"licoes":0.5},"solucao_pct":62.5,"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
