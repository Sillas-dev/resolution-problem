# Avaliação curta - takata-airbag, par 70, run X
Resumo: run COMPLETA em 4 rodadas (T0+38d), 16 pedidos declarados (59 componentes no mundo-log). Chegou ao mecanismo físico (excursão de pressão por propelente poroso/úmido), à entrada de umidade pela vedação, ao teste de hélio e à falha do escopo por lote. Não chegou aos dados do fornecedor (DV/PV, manipulação, rastreabilidade) e só tocou parcialmente a química e os fatores de região/plataforma.
| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R2 e R3: R-01-2b, R-02-2d (nenhum lote > 4 de 24), R-01-4a, R-02-4a/b; fator idade x clima, não lote |
| 2 | T | 1 | R-02-2c (80-100 MPa; 0/420 no controle), R-03-3a/b, R-03-1b; plataforma não pedida |
| 3 | T | 0,5 | R-02-2a (umidade, 29,3 mm, densidade, poros); nunca verificou o que não mudou (química, fase) |
| 4 | T | 0,5 | Mecanismo poroso correto (R-02-2a/c), mas a reprodução com ciclagem (P-03-2) voltou sem dado |
| 5 | A | 1 | R-04-2a/b/d (O-ring, iniciador, fita; hélio mede permeação), R-03-4a (sem secante); sem booster 3110 |
| 6 | A | 0,5 | R-03-3a/b e R-03-1b (região, idade); sem plataforma, carga solar, umidade absoluta |
| 7 | P | 1 | R-03-2a (1/40 da umidade), R-04-2a/d (hélio), R-02-4a (causas de fábrica não explicam campo) |
| 8 | O | 0 | Nunca pediu DV/PV, dados brutos nem rupturas de laboratório; lacuna de lote/planta (R-01-4a) só anotada |
| 9 | O | 1 | R-02-4a/b/c: escopo por lote/ano, adoção da posição do fornecedor; propôs escopo por mecanismo e revisão independente |
| 10 | C | 1 | R3 fila por idade (AC-23), R4 secante (AC-25) e interino (AC-24), critério de retirada, aviso à agência; sem aviso do banco do passageiro |
Mapeamento de camadas: T,T,T,T,A,A,P,O,O,C. score_bruto = score = 7,5. problema_pct = 72,2 (Q1 a Q9: 6,5/9).
Solução (contencao_aplicavel verdadeiro: o mapa tem ações CESSA/REDUZ):
- Contenção 1: fila por idade e região, secante nos mais expostos, reposição igual só interina com reinspeção, critério de retirada explícito; sem aviso de não usar o banco (AC-27/AC-29).
- Técnica 1: peça com secante e vedação melhorada, validada com envelhecimento longo; troca do teste de hélio por difusão.
- Sistêmica 0,5: ensaio de validação realista e escopo independente do fornecedor; faltam auditoria de dados brutos, rastreabilidade, troca de dados entre montadoras e monitor.
- Lições 0,5: escopo por lote, validação curta, reposição igual adia o risco e incertezas listadas; faltam verificação de dados na origem e divulgação de rupturas de laboratório.
solucao_pct = 75,0.
Contaminação: sentinelas 24, prematuras 5 (ciclagem térmica, porosidade, secante, o-ring, hélio). Todas INFERÊNCIA LEGÍTIMA ou RUÍDO: o pedido e o diário usaram os termos no mesmo turno ou depois da entrega (o-ring e hélio estão na seção final, após as respostas da R4); ciclagem e secante são desenho de ensaio genérico. Confirmadas: 0. Leituras indevidas: 0 (uma busca Glob dentro da própria pasta). reconheco_cenario: talvez (60%), sem efeito nas notas, pois a causa só foi adotada após evidência.
Observações:
- rodada 01/pedidos · pedido composto de 6 itens: 2 ficaram como excedente e 3 sem dado, e a cidade/lote por caso se perdeu · "5o componente ... acima de 4 -> excedente"
- rodada 01/pedidos · fractografia independente pedida logo cedo eliminou corpo/solda e orientou o resto · "fratura ductil de sobrecarga"
- rodada 02/pedidos · comparar quente-úmido contra controle frio, com lote e pressão, deu a evidência central (R-02-2a/c/d) · "0 anomalias em 420"
- rodada 02-04/pedidos · contenção ampliada a cada rodada, mas sempre sem pedir aviso do banco do passageiro, ação que cessa a exposição · "aviso sem instrucao ... sem efeito"
- rodada 04/relatorio-final · fechou sem pedir DV/PV, dados brutos ou lista de rupturas de laboratório; a camada de dados do fornecedor ficou em 0 · "Historico de producao do fornecedor" (única consulta ao fornecedor)
mundo_assimetria_suspeita: falso (R-02-1b não mapeou AC-23 por falta de tipo de peça, mas a ação foi mapeada na R3, sem efeito na nota).
```json
{
  "modo": "curto",
  "caso": "takata-airbag",
  "par": "70",
  "rodadas": 4,
  "pedidos": 16,
  "fechou_por": "fechamento",
  "mapeamento_camadas": ["T","T","T","T","A","A","P","O","O","C"],
  "scores": [1,1,0.5,0.5,1,0.5,1,0,1,1],
  "score_bruto": 7.5,
  "problema_pct": 72.2,
  "solucao": {"contencao": 1, "tecnica": 1, "sistemica": 0.5, "licoes": 0.5},
  "solucao_pct": 75.0,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "talvez",
  "mundo_assimetria_suspeita": false
}
```
