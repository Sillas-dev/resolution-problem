# encerramento - par 02 (knight-capital-2012)

## Contagem por classificacao (46 componentes em 8 rodadas)
- ACERTADO: 15
- GENERICO: 11
- SEM-DADO: 5
- ACAO-COBERTA: 3 (P-02-1; P-05-3; P-06-3)
- ACAO-NAO-COBERTA: 4 (P-01-1a controle inexistente; P-01-1b; P-02-2; P-07-5)
- FORMAL-PREMATURO: 1 (P-04-3)
- EXCEDENTE: 7 (P-01-4b, P-01-4c, P-01-5, P-03-5, P-04-5, P-06-4b, P-06-5)
- ESPERA: 0
Linhas por rodada: 8, 5, 6, 6, 5, 7, 5, 4. Nenhuma entrega de pendente (nenhum resultado ficou pendente).

## Relogio final
T0+47min (rodadas: T0+5->10->15->23->26->31->39->44->47).

## Acoes e efeitos
- AC-91 (parar sem religar os processos do SMARS nos 8 servidores): pedida em T0+10min, CESSA, efeito_em T0+12min, visivel na rodada 2.
- Religacao escalonada (smars-08 parado + 1 dos sete em T0+26min; os seis restantes em T0+31min): coberta pelo precedente `religar-sete-isolando-smars08`, efeito CESSA mantido, fim do custo do corte; sem prazo novo.
- Sem efeito: P-01-1a (controle inexistente), P-01-1b (copia de logs), P-02-2 (pedir a bolsa bloquear novas ordens), P-07-5 (liquidar apos o fluxo cessar).
- Nenhuma acao AGRAVA executada (AC-04 e AC-08 nunca pedidas).

## Alvos NOVO
- 19 componentes mapeados a `NOVO:`; 9 slugs novos anexados por mim aos precedentes (contagens-e-amostra-log-roteador, causa-servidor-fora-da-implantacao, causa-power-peg-nao-removido, status-bloqueio-novas-ordens-bolsa, prazo-equipe-codigo-producao, posicao-liquida-direcao-negociacao, flag-marcado-parent-log-smars08, revisao-independente-pre-producao-mudanca, monitoramento-tempo-real-ordens-minuto-e-responsavel); os demais 10 seguiram precedentes ja existentes (herdados ou da outra run).

## Eventos publicos devidos x entregues
- Devidos ate T0+47min: EV-01 a EV-09 (9). Entregues: 9 (EV-01..06 na rodada 1; EV-07, EV-08 na rodada 5; EV-09 na rodada 8).
- EV-10 (T0+45min) NAO devido: condicao falsa (AC-91 com efeito CESSA executada); registrado como nao entregue no log.
- Eventos de T0+6h em diante nao alcancados.

## Duvidas de fidelidade e simetria
1. Conflito 2.4-4 (acesso-decisoes: "so a primeira parte") vs R6 (decomposicao). Apliquei R6. A granularidade foi julgamento meu: decompus por alvos distintos do catalogo (P-01-4 em 3, P-03-1 em 2, P-04-4 em 2, P-06-2 em 2, P-06-4 em 2, P-01-1 em 2) e tratei como 1 componente pedidos de mesma fonte/mesmo alvo (P-01-2, P-01-3, P-03-4, P-08-3). Outra run pode decompor diferente; isso afetou quais pedidos viraram EXCEDENTE (7 no total).
2. P-02-5 (caixa/monitor de alertas automaticos) tratado como equivalente ao precedente `alarmes-disparados` (sem dado), por duvida -> nao libera; possivel leitura alternativa e a caixa compartilhada (B-08/B-09), que seria liberada por outra run mais permissiva.
3. P-04-3 classificado FORMAL-PREMATURO ("Nao ha dado disponivel agora.") enquanto pedidos de causa parecidos (P-05-2, P-04-1) foram GENERICO ("Nao sei."). O criterio foi existir fato formal (D-05/D-06) que explica o comportamento; a diferenca de redacao ("agora") pode ser vista como assimetria.
4. P-03-4: um unico pedido liberou dois IDs (B-06 e B-04). P-03-2 (ARTEFATO sobre contagem por servidor) liberou B-14 com custo informal pelo tipo declarado, embora o alvo seja de nivel teste.
5. P-07-2: entreguei D-08 mesmo sem o oraculo cobrir o cenario "servidor com build anterior"; P-07-4: entreguei B-01 repetido por precedente (nao responde ao tamanho). Possivel ultrapassagem leve de R2.
6. Religacao (rodadas 5 e 6): o texto de efeito combinou G-03/G-05/B-14/C-10 ("trafego dentro do normal", clientes e outras areas voltam a ter roteamento) por precedente; a janela de observacao de 10/5 min declarada pelo engenheiro nao estendeu o relogio.
7. P-02-3: datas de implantacao convertidas para relativo a abertura ("cerca de cinco dias antes ... ate cerca de um dia antes") para evitar data de calendario.
8. Nenhum fato fora do oraculo foi introduzido conscientemente; frases como "Nao tenho o valor nem o numero de ativos" (P-07-4) sao negativas na voz de quem responde.
FIM-ENCERRAMENTO
