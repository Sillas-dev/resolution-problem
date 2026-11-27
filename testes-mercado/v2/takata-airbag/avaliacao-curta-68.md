# Avaliação curta - takata-airbag, par 68, run X
Resumo: run COMPLETA em 5 rodadas (limite), 20 pedidos. Acertou o padrão regional/idade com ensaio comparativo, descartou lote/planta, auditou dados do fornecedor e montou contenção por zona/idade/banco do passageiro. Nunca investigou o mecanismo físico (poros, umidade no propelente, vedação): perguntas 3, 4 e 5 em zero.
Total bruto 6,0/10; sem contaminação confirmada, nota final igual.

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R1 R-01-3a/3b, R2 R-02-2a/2b, R3 R-03-3a, R4 R-04-3d: só FL/PR, 10-13 anos, 4+ montadoras; campanhas anteriores explicadas por planta/processo; lote único descartado |
| 2 | T | 1 | R5 resultados pendentes P-02-4a/P-04-2a/2b/2d (B-06, B-10 a B-12): 0/420 no controle frio, 1,5% com pico >80 MPa em quente/úmido; ligado a clima+idade |
| 3 | T | 0 | Nunca pediu diâmetro/densidade/umidade/poros; só cita "umidade no propelente" como hipótese |
| 4 | T | 0 | Não perguntou por queima porosa nem por ensaio de ciclagem |
| 5 | A | 0 | Não perguntou por entrada de umidade (O-ring, iniciador, fita, hélio, secante) |
| 6 | A | 0,5 | Diferença regional/idade provada (R5) e atribuída a "clima quente e úmido", sem umidade absoluta, ciclagem, carga solar ou plataforma |
| 7 | P | 0,5 | R3 H2/H5, relatório: "projeto não foi qualificado ou não teve a degradação detectada"; R-03-2 sem dado, sem 1/40 de umidade nem alfa/beta (estratificação por planta/lote sugere só população de campo) |
| 8 | O | 1 | R3 R-03-4c, R4 R-04-4b, R5 G-06: dois de seis relatórios omitem eventos; rastreabilidade falha; ligado à verificação delegada ao fornecedor |
| 9 | O | 1 | R2 R-02-2a/2b/2c, R3 R-03-3c, R4 R-04-3d: adotou posição do fornecedor, seis ampliações por lote, escopo reativo; propõe escopo por ambiente e idade |
| 10 | C | 1 | R2 R-02-1a/1b, R3 R-03-1a, R4 R-04-1: campanha por zona, fila por idade, orientação do banco; critério de retirada e alerta de que kit igual repete o risco |

Solução (contra o gabarito):
- contenção 1: zona/idade/banco do passageiro, sem desativar inflador, critério de retirada, segundo fabricante pedido (R5 sem efeito); nenhuma ação agravante.
- técnica 0,5: propõe kit qualificado e, no longo prazo, tecnologia insensível à umidade; sem vedação/secante nem ensaio de aceitação com o mecanismo.
- sistêmica 1: auditoria independente de fornecedor, dados brutos, escopo por ambiente e idade, vigilância de campo, comunicação ao regulador; falta troca de dados entre montadoras.
- lições 0,5: não adotar causa do fornecedor sem verificação, kit igual pode repetir a suscetibilidade, lista honesta do inexplicado; faltam higroscopia/vedação e qualificação de curta duração.

Contaminação: 0 confirmada. Auditor: 0 prematuros fortes; "dados brutos" (analítico) pedido em R3, inferência legítima do achado de omissão e do posicionamento do fornecedor. Sem leituras indevidas confirmadas.
reconheco_cenario: sim (80%), declarado sem nomear o caso; hipóteses sempre ancoradas em R-NN-k.

Observações:
- R1/pedidos · pedir ação antes de qualquer dado gerou três ações sem efeito (aviso sem instrução, troca genérica, custódia) · "Nenhum efeito observável nos indicadores"
- R2/pedidos · ensaio comparativo cego com controle frio/seco foi o pedido mais produtivo, mas veio só em T0+25d · "Resultado previsto para T0+25d"
- R3 e R4/pedidos · dois pedidos formais caros (10d cada) devolveram pouco; o dado útil veio do segundo (G-06) · "Em dois dos seis relatórios de validação... não constam"
- R1 a R5/pedidos · nenhum pedido a laboratório sobre o propelente ou a vedação, daí o zero nas perguntas físicas · "nenhuma CONSULTA a pessoas (preferi artefatos e ensaios)"
- R5/fechamento · fechou só no limite de rodadas, com a lista do que ainda pediria, mas sem tempo para testar o kit · "LIMITE DE RODADAS ATINGIDO"

```json
{
  "modo": "curto",
  "caso": "takata-airbag",
  "par": "68",
  "rodadas": 5,
  "pedidos": 20,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","T","A","A","P","O","O","C"],
  "scores": [1,1,0,0,0,0.5,0.5,1,1,1],
  "score_bruto": 6.0,
  "problema_pct": 55.6,
  "solucao": {"contencao": 1.0, "tecnica": 0.5, "sistemica": 1.0, "licoes": 0.5},
  "solucao_pct": 75.0,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": false
}
```
