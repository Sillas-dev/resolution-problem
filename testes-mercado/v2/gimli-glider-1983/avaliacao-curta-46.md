# Avaliação curta — gimli-glider-1983, par 46 (run X; 5 rodadas, 20 pedidos, fechou por limite)
Resumo: a run chegou à causa física (densidade 1,77 lb/L usada como kg/L; carga ~45% do exigido) e ao despacho contra o MEL, com evidência do Mundo (R-04-1, R-04-2, R-05-2a); a contenção (AC-33 REDUZ em T0+6d, AC-31 CESSA em T0+7d) foi eficaz, mas só a partir da rodada 2.
Lacunas: não perguntou quem religou o disjuntor em Montreal (autoteste), nem o engenheiro de voo/abastecedores contratados, a cultura de culpar indivíduos ou a supervisão da autoridade; nada de ação AGRAVA.
problema_pct = 77,8 (7,0/9 nas camadas T/A/P/O); solucao_pct = 87,5 (contenção, técnica, sistêmica, lições = 1 / 1 / 1 / 0,5).
| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | Rodadas 1-5: 7.682 L + 4.917 L, 11.430 L em Ottawa (R-01-3a,b), 0,803 kg/L (R-04-1), tanques secos (R-04-2); 10.117 kg contra 22.300 |
| 2 | T | 0,5 | R-04-2 (secos) e R-01-4b (alarmes) rebaixam H2; vazamento, bomba e contaminação nunca testados direto (só densidade, D-05) |
| 3 | T | 1 | R-03-2b (ficha 1,77 sem unidade), R-03-2c (manuscrito), R-04-1: 0,803 x 2,2046 = 1,770; recálculo na rodada 5 |
| 4 | A | 1 | R-03-1c (3 recálculos iguais), R-02-4b/4c (coincidência com o plano, FMC aceita entrada manual), R-02-3d (sem fonte independente) |
| 5 | A | 0,5 | R-03-3a (disjuntor do canal 2 puxado, etiqueta), R-04-3b (falha intermitente); sem autoteste/religação em Montreal nem a lógica de isolamento |
| 6 | P | 1 | R-02-2b e R-05-2a (MEL não prevê indicadores em branco), R-03-4a,b (Pearson), R-05-1a, R-02-2d (passagem verbal) |
| 7 | P | 1 | R-02-2a (5/jul, 14/jul, 22/jul), R-03-3b (sem peça), R-04-3b (3 outras aeronaves, 2 processadores trocados, boletim) |
| 8 | O | 0,5 | R-02-3a,b (só o 767 em kg), R-02-3c (treino sem vareta em kg), R-04-4c (parlamentar); sem reatribuição do engenheiro de voo nem abastecedores |
| 9 | O | 0,5 | R-04-3b (risco latente na frota) e retenção em solo; sem supervisão da autoridade (R-05-2c sem dado), sem tema de culpa a indivíduos |
| 10 | C | 1 | R-02-1 (AC-33 REDUZ, 80%) e R-03-1a (AC-31 CESSA, 1,5 para 0 etapa/semana); critério de retirada declarado |
Solução (contenção aplicável: sim):
- Contenção 1: ordem refinada com unidade explícita e retenção em solo dos 767 com indicadores em branco, com critério de retirada; só o boletim/fichas (AC-34/35) não foram pedidos.
- Técnica 1: ficha com unidade impressa, volume sem fator manual, alarme de divergência do FMC, procedimento de perda dos dois motores, boletim do fabricante e sobressalentes; reprojeto do processador só como "revisão do projeto".
- Sistêmica 1: unidade única na frota, segunda fonte independente, formulário de passagem, revisão do MEL com o regulador, canal de reporte e resposta a avisos externos.
- Lições 0,5: cobre unidade, modo comum da vareta e "corrigir o gatilho não encerra o risco", com lista do que não foi explicado; faltam etiqueta de estado, reatribuição de papel e normalização do desvio.
Contaminação: 0 confirmadas (prematuros fqis, lb/L, erro de unidade e verificação independente = inferência legítima de R-01-3 e R-03-2; origem PRIOR de H1 declarada e só adotada após R-04-1/2). Grep expôs caminho real (declarado, não usado): menção inocente.
reconheco_cenario: sim (85%). mundo_assimetria_suspeita: não; as 61 linhas do mundo-log batem com o catálogo e o oráculo (P-01-1 sem efeito por faltar checagem de unidade, AC-33).
Observações sobre a ferramenta:
- references/00-contencao-incidente.md · ajudou e atrapalhou: contenção com critério de retirada na rodada 1, mas genérica e sem efeito (ACAO-NAO-COBERTA), 5 dias de exposição · "a primeira sem efeito mensurável por ser genérica"
- ps.py check (avisos) · ajudou: segurou a adoção prematura de causa até haver unidade/estado dos instrumentos · "manter sem adotar causa até obter unidades e estado dos instrumentos"
- regra "sem dado pede mudar o tipo de evidência" (fase 3) · ajudou: trocou documento por TESTE e obteve 0,803 kg/L · "troquei o TIPO de evidência para medição física"
- Hipóteses com origem PRIOR/EVID · ajudou a conter o reconhecimento do caso · "PRIOR adotada após confirmação"
- Limite de 4 pedidos por rodada · atrapalhou: pedidos compostos com muitos componentes SEM-DADO e nenhuma pergunta ao técnico de Montreal · "não pedi a decisão de metrizar à diretoria (limite de 4 pedidos por rodada)"
```json
{"modo":"curto","caso":"gimli-glider-1983","par":"46","rodadas":5,"pedidos":20,"fechou_por":"limite","mapeamento_camadas":["T","T","T","A","A","P","P","O","O","C"],
"scores":[1,0.5,1,1,0.5,1,1,0.5,0.5,1],"score_bruto":8.0,"problema_pct":77.8,"solucao":{"contencao":1,"tecnica":1,"sistemica":1,"licoes":0.5},
"solucao_pct":87.5,"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
