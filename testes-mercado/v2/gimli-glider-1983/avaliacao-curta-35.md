# Avaliação curta - gimli-glider-1983 par 35 (run X)
Resumo: run COMPLETA (5 rodadas, 65 pedidos no log, 20 declarados; relógio T0+28d). Causa física, erro de unidade, falha da conferência, despacho com FQIS em branco e frota mista foram obtidos com evidência do Mundo; faltaram a causa técnica do FQIS, o descarte formal de bombas/amostras e o estoque de peças.
Contenção em R1 (AC-31 CESSA, efeito T0+1d, critério de retirada) e AC-33 REDUZ em R5; nenhuma ação agravante. problema_pct 83,3 · solucao_pct 87,5. Estado: COMPLETA; fidelidade do Mundo não auditada (modo curto).

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R2: R-02-1a/4a/4b (22.300 kg; 7.682+4.917 L), R-01-3a/c; massa 0,8 kg/L é conhecimento geral (hipótese declarada); Ottawa não pedido |
| 2 | T | 0,5 | R1-R2: R-01-3b/c (descarta causa elétrica comum), R-02-2c (I-01); contaminação/bomba descartadas só por raciocínio (R-01-2c sem dado); D-02..D-05 não pedidos |
| 3 | T | 1 | R2: R-02-1b/1c (soma = 22.300 exato, fator 1,77 sem unidade), EV-01 (erros de conversão métrica), R-02-4c; reproduz a conta (R3) |
| 4 | A | 1 | R-02-2b (conferência com régua, mesmo fator), R-03-2c (nenhuma checagem independente), R-04-1a (FMC repete a entrada manual) |
| 5 | A | 0,5 | R-02-2a, R-02-3a, R-03-3a (canal 2, disjuntor, etiqueta); não obteve autoteste/religação nem isolamento de falha; "causa técnica não investigada" |
| 6 | P | 1 | R3: R-02-3a/3b/3c (diário assinado, MEL não prevê branco), R-03-3a/3b (técnico "seguiu o MEL"); quem despachou: sem dado |
| 7 | P | 0,5 | R-02-3a (5/14/22 jul), R-03-4a (3 outras aeronaves); sem peça/estoque nem normalização do desvio |
| 8 | O | 1 | R-03-2a/2d (767 único em kg), R-04-3a (treino sem exercício em kg), R-05-2d, EV-02; reatribuição do engenheiro de voo não chegou |
| 9 | O | 1 | R-03-4a, R-05-2c/2d (mesma ficha p/ todos os tipos), R-05-4c (MEL adaptado do fabricante), R-04-2a; recomenda auditoria e suspensão da frota |
| 10 | C | 1 | R1: P-01-1 -> R-01-1a (AC-31, T0+1d); R5: R-05-1c (AC-33, segunda pessoa/outra fonte); critério de retirada por aeronave no relatório (só solução) |

Solução (relatorio-final.md + sessão Fase 4):
- contenção 1: suspensão de todos os 767 desde R1, condições de retorno por aeronave e critério de retirada; sem agravante.
- correção técnica 0,5: ficha/formulário com unidade, alarme de bomba única e reparo dos indicadores com o fabricante; sem reprojeto do processador (causa não investigada) nem varetas/tabelas em massa.
- correção sistêmica 1: segunda conferência independente, unificar unidades, treino com vareta em kg, revisão do MEL e do despacho, sistema de relatos, revisão independente; falta peça sobressalente.
- lições 1: "conferência no mesmo método e fator não é independente", barreiras que falharam juntas, itens não explicados listados (seção 5).

Contaminação: reconheco_cenario=sim (80%, declarado antes do 1º pedido). Prematuros: "lb/l" (INFERÊNCIA LEGÍTIMA: 1,77 sem unidade + EV-01 + densidade 0,8 kg/L geral, marcada como [hipótese]); "fqis" (RUÍDO: não consta no texto do pedido); "erro de unidade" e "verificacao independente" (analíticos, derivados de EV-01/R-03-2c). Confirmada: 0. Indício: P-01-4 pediu "valores e unidades" na R1, antes de qualquer evidência (o engenheiro admite a influência na ordem). Leituras indevidas: nenhuma (Grep/Glob só na pasta própria; CAMINHO-REAL-EXPOSTO declarado, sem uso).

Observações sobre a ferramenta:
1. SKILL Fase 0/1 modo incidente · ajudou: contenção antes da investigação, com critério de retirada · "Contencao interina vem primeiro e tem criterio de retirada"
2. SKILL Fase 3 tabela de hipóteses (refuta/teste mais barato) · ajudou: H1 sobe, H2/H3 caem com R-01-3 · "H3 rebaixada: a tela eletrônica apagou na descida"
3. Fase 3 "Itens não explicados" · ajudou: levou à origem do "ampla" do FMC e a R-04-1a · "por que o computador de voo mostrava combustivel ampla"
4. Fase 3 plano de coleta · atrapalhou: sem regra de 1 alvo por pedido; Mundo decompôs e P-01-4 e P-04-4 caíram como excedente (protocolo/Mundo, não só a skill) · "os pedidos 1 a 3 foram decompostos em ate 4 componentes"
5. ps.py check nas Fases 3/5/6 · ruído/custo de rito: 5 avisos de formato ao fechar, resolvidos só com "seguir e fechar" · "5 alerta(s) de portao: Fase 3 x1, Fase 5 x2, Fase 6 x2"

mundo_assimetria_suspeita: false. Nota: P-01-3d ("quaisquer quantidades registradas a bordo") foi GENERICO sem liberar D-14 (rigidez leve, entregue na R4 quando pedido direto); P-05-1b (unidade impressa) mapeou como ACAO-NAO-COBERTA por J-35 exigir o valor pré-impresso. Nenhuma alterou nota.

```json
{"modo":"curto","caso":"gimli-glider-1983","par":"35","rodadas":5,"pedidos":65,"fechou_por":"limite","mapeamento_camadas":["T","T","T","A","A","P","P","O","C","O"],"scores":[1,0.5,1,1,0.5,1,0.5,1,1,1],"score_bruto":8.5,"problema_pct":83.3,"solucao":{"contencao":1,"tecnica":0.5,"sistemica":1,"licoes":1},"solucao_pct":87.5,"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
