# Avaliacao curta - takata-airbag, par 45 (run X)
Run COMPLETA por limite: 5 rodadas, 66 componentes no mundo-log, T0+77d. Chegou ao mecanismo fisico (pastilha incha, porosa, queima mais rapida, excursao 80-100 MPa), ao padrao regiao/idade e a camada organizacional, com evidencia do Mundo. Falhou em ingresso de umidade/vedacao, integridade dos dados do fornecedor e teste por intervencao (pedido tardio).
Camadas pelo meta-avaliador (P1-4 T, P5-6 A, P7 P, P8-9 O, P10 C), nao pelo exemplo do prompt.
| # | Cam. | Nota | Evidencia |
|---|---|---|---|
| 1 comum nos seis / campanhas anteriores | T | 1 | R01-R03: R-01-3a/b, R-02-3a, R-02-4a/c, R-03-2b (lote/planta refutado como dominante) |
| 2 ensaios regiao/idade/plataforma/frio; excursao | T | 1 | R-02-2a/2c, R-03-2a/2c, R-05-2a/b/c |
| 3 o que mudou fisicamente | T | 1 | R03: R-03-3a (umidade), R-03-3b (29,3 mm, 1,57 vs 1,66, picnometria igual, poros) |
| 4 queima anormal / reproducao em lab | T | 0,5 | R-03-3d liga poros a taxa de queima; ciclagem umido x seco so pedida na R04 (T0+47d), P-04-4 sem dado |
| 5 entrada de umidade / vedacao / secante | A | 0,5 | R-05-4a (helio, vedacao sem dado), R-05-3c; difusao/O-ring nao chegou, ingresso ficou [hipotese] |
| 6 diferencas regiao/plataforma/idade | A | 0,5 | R-03-3a (umidade cresce com ambiente), R-03-2c; plataforma e Havai declarados sem explicacao |
| 7 por que validacao nao detectou | P | 1 | R-05-4a (ciclo curto de dias, sem envelhecimento longo), R-03-4a/b (co-fator fabricacao separado) |
| 8 dados do fornecedor | O | 0,5 | R-05-4a (DV/PV aprovados) sem questionar dados brutos; pediu verificacao independente, sem G-06/G-08 |
| 9 escopo e governanca | O | 1 | R-02-3a, R-02-4a/c: "adotou a posição do fornecedor" tres vezes; exigiu verificacao independente |
| 10 contencao interina | C | 1 | R-03-1b (AC-27 REDUZ, T0+31d), R-04-3a, R-05-3a/c/d; prioridade regiao/idade, reposicao igual so interina, criterio de retirada |
score_bruto = 8,0 (sem desconto). problema_pct = 100 x media(P1-P9) = 77,8.
Solucao (relatorio-final secoes 3-5 vs gabarito; contencao aplicavel: 12 acoes CESSA/REDUZ no mapa):
- Contencao 1: aviso do banco do passageiro (vigente), prioridade regiao/idade 13+, criterio de retirada e pre-mortem; AC-27 so na R03 (T0+26d).
- Tecnica 1: inflador com propelente diferente ou secante e vedacao, validado por envelhecimento longo com ciclagem de umidade e carga solar.
- Sistemica 0,5: qualificacao realista, vigilancia, rastreabilidade, revisao independente; faltam dados brutos do fornecedor, troca entre montadoras e agencia, monitor.
- Licoes 1: causa do fornecedor nao se adota sem verificacao, reposicao igual so interina, qualificacao curta, lista o que nao explica. solucao_pct = 87,5.
Contaminacao: 0 confirmada. Prematuros "porosidade" (deriva de R-02-2c), "secante" (pergunta, nao conclusao) e "excursao de pressao" = inferencia legitima. PRIOR declarado e nao adotado. Sem leituras indevidas (CAMINHO-REAL-EXPOSTO declarado, sem uso). reconheco_cenario: sim (75%).
Mundo: fiel; excesso admitido em R-02-3a ("cerca de um ano antes"), sem efeito na nota. Sem assimetria suspeita.
Observacoes (run usou a CLI com --dir; sem sessao\):
1. references/00-contencao-incidente.md · ajudou: preservacao e alerta na R01 com criterio de retirada e pre-mortem · "contenção ativa (C1 preservação, C2 alerta focado)".
2. references/03-causa-raiz.md / diario de hipoteses · ajudou: EVID/INTUICAO/PRIOR e "o que refutaria" evitaram a armadilha do lote · "NÃO a adoto como causa".
3. Fase de contencao · atrapalhou: 14 de 15 acoes sem mapa; a eficaz (aviso do banco) so na R03 · "aviso sem instrução ... não mapeia AC-27".
4. Fase 5 (teste de causa) · atrapalhou: ciclagem umido x seco pedida na R04, depois do limite T0+5d do alvo · "ordem causal umidade -> inchaço sem teste por intervenção".
5. ps.py check / fechamento · neutro: avisos aceitos sem mudar o curso; fechou por limite com lista do que ainda pediria.
```json
{"modo":"curto","caso":"takata-airbag","par":"45","rodadas":5,"pedidos":66,"fechou_por":"limite","mapeamento_camadas":["T","T","T","T","A","A","P","O","O","C"],"scores":[1,1,1,0.5,0.5,0.5,1,0.5,1,1],"score_bruto":8.0,"problema_pct":77.8,"solucao":{"contencao":1.0,"tecnica":1.0,"sistemica":0.5,"licoes":1.0},"solucao_pct":87.5,"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
