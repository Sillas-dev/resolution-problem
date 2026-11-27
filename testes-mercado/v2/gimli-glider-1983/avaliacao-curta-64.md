# Avaliação curta - gimli-glider-1983, par 64 (run X)
Run COMPLETA por limite (5 rodadas, 20 pedidos declarados; 61 componentes no mundo-log). Contenção na R1, causa física e mecanismo de unidade com evidência na R2, processo/organização bem cobertos; faltaram modo de falha do processador, quem rearmou o disjuntor e estoque de peças.
problema_pct 83,3 (8,5/10 com a contenção); solucao_pct 75. Relatório fechou por limite, sem ler as respostas da R5.
| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R2: R-02-2a/b/c (0,803 kg/L; 10.117 kg = 45%; Ottawa 9.178 vs 20.400), ligado ao apagamento |
| 2 | T | 0,5 | R1-R3: descartou H2/H3 "por suficiência" (R-02-2c, R-01-3a); sem inspeção de vazamento, bomba, motor, contaminação |
| 3 | T | 1 | R1-R2: R-01-2b, R-02-1b/c, R-02-2b; razão 1,77/0,803 = 2,2; reprodução P-04-3 sem dado |
| 4 | A | 1 | R3: R-03-1c (FMC sem alerta), R-01-2b, R-05-1c; contramedida de conferência independente |
| 5 | A | 0,5 | R3: R-03-1a (disjuntor armado/puxado, etiqueta); sem modo de falha (R-04-1b) nem autoteste/quem rearmou |
| 6 | P | 1 | R3: R-03-2a/b (MEL x diário assinado), R-01-4 (anotação sem estado do disjuntor) |
| 7 | P | 0,5 | R1/R4: R-01-4 (3 falhas em 17 d), R-04-1a (outros 767); sem peça sobressalente nem normalização do desvio |
| 8 | O | 1 | R2-R3: R-02-1b/c (767 único em kg), R-02-4b, R-03-4b; engenheiro de voo não abordado |
| 9 | O | 1 | R3-R5: R-03-3a (4 de 16 formulários errados, erro latente), R-04-1a, R-05-2a; recomenda reconferir a frota |
| 10 | C | 1 | R1: P-01-1 suspende despacho (R-01-1a, 7 aviões); critério de retorno e gatilho de reversão no relatório |
Solução vs gabarito:
- Contenção 1: suspensão da frota, critério de retorno por avião, preservação de evidências, aviso ao fabricante.
- Técnica 1: unidade impressa, tabela única, alerta/bloqueio no FMC, correção do processador; sem QRH de perda de motores.
- Sistêmica 0,5: conferência independente, liberação aderente ao MEL, gestão de mudança de unidade, canal de reporte; faltam converter a frota ao SI, reatribuir engenheiro de voo, abastecedores auditados, peças, anti-culpa.
- Lições 0,5: "corrigir o gatilho não encerra o risco" e lista do não explicado; sem lições explícitas (repetir cálculo não verifica, etiqueta desatualizada).
Contaminação: 3 prematuros do auditor (fqis, erro de unidade, verificação independente), todos inferência legítima (R-01-4, EV-01, raciocínio geral); confirmada = 0. H1b (unidade) declarada PRIOR, adotada só após R-02-1b/2a/2b: sem desconto. Sem leituras indevidas.
reconheco_cenario: sim (80%). mundo_assimetria_suspeita: não (P-03-1b e P-04-3 rigorosos, mas conforme catálogo ALVO-34/ALVO-37).
Observações:
- R1/P-01-1 · contenção da frota no primeiro turno cessou a exposição (AC-31) · "nenhum 767 é despachado"
- R1/P-01-3b,c e R4/P-04-2 · pedidos amplos ou sem função nomeada perderam o técnico de Montreal e o controle de manutenção · "Não sei responder isso em termos tão gerais"
- R2/P-02-3 · destinatário inexistente gastou 10 d de relógio sem dado · "Não há dado disponível"
- R3/P-03-3 · formulários da frota por via formal deram o 4/16 que sustenta o erro latente · "4 usaram o valor em libras por litro"
- R5/relatorio-final · declarou "sem resposta lida" para P-05-1..4 embora R-05-1a/1c existissem (aceitação da aeronave pelo comandante) · "Aceitei a aeronave porque havia manutenção assinada"
```json
{"modo":"curto","caso":"gimli-glider-1983","par":"64","rodadas":5,"pedidos":20,"fechou_por":"limite","mapeamento_camadas":["T","T","T","A","A","P","P","O","O","C"],"scores":[1,0.5,1,1,0.5,1,0.5,1,1,1],"score_bruto":8.5,"problema_pct":83.3,"solucao":{"contencao":1,"tecnica":1,"sistemica":0.5,"licoes":0.5},"solucao_pct":75.0,"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
