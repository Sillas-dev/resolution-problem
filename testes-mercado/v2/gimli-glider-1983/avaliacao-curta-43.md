# Avaliação curta - gimli-glider-1983 par 43 (run X)
Resumo: run COMPLETA no limite (5 rodadas, 20 pedidos, relógio T0+33d); sem sessão estruturada (cego_sessao=nao). Chegou à causa técnica (10.117 kg vs 22.300 kg; fator 1,77/1,78 sem unidade) com evidência na rodada 3, mais disjuntor religado/etiqueta/MEL/frota mista. Faltaram projeto do processador, engenheiro de voo, cultura de culpa/sanções e a unidade lb/L declarada pelo Mundo.
Mapeamento de camadas (do meta-avaliador, não o exemplo do prompt): P1-3 T · P4-5 A · P6-7 P · P8-9 O · P10 C.

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R3: R-03-2b/2c (11.430 L=9.178 kg; Montreal 10.117 kg=45%; consumo ~10.000 kg); R-01-3a/3b |
| 2 | T | 1 | R3: R-03-2a (sem contaminação), R-01-4a/4b/4d (alarmes antes da perda de telas), R-03-2b/2c refutam bomba/motor/FMC; vazamento só implícito |
| 3 | T | 1 | R-01-3b (13.597/8.703/4.917), R-04-3a (ficha 1,78 sem unidade), R-03-2a/2c; lb/L por inferência aritmética (Mundo: "Não sei" R-02-2a, R-03-2d) |
| 4 | A | 1 | R-02-4a, R-01-3b (conferência reusa o mesmo fator; soma = plano), R-01-4a (FMC "ampla"); propôs P-05-4 |
| 5 | A | 1 | R-03-4a, R-04-1a (canal 2 armado + etiqueta, indicadores em branco), R-05-2a (religou p/ autoteste); lógica de isolamento do projeto não apontada |
| 6 | P | 1 | R-02-3a/3b (MEL não previa indicadores em branco; liberação assinada), R-02-4c, R-04-2d (passagem sem o disjuntor) |
| 7 | P | 1 | R-01-3c (5/14/22 jul), R-03-4b (sem peça), R-03-1a (sobressalentes 7-10d), R-04-4c (outros 767, boletim) |
| 8 | O | 1 | R-02-2b, R-03-3a/3b, R-04-3c (abastecimento nunca avisado), R-03-3d; engenheiro de voo não explorado |
| 9 | O | 0,5 | R-04-3a (ficha padrão p/ todos os tipos), R-04-4b/4c, R-05-3d, R-05-3b; sem supervisão da autoridade nem cultura de culpar indivíduos |
| 10 | C | 1 | R2 AC-33 (R-02-1a), R3 AC-31 (R-03-1a); critério de retirada proposto (diário R3/R5, relatório §3) |

score_bruto = score = 9,5 (sem desconto). problema_pct (P1-9) = 8,5/9 = 94,4.

Solução proposta vs gabarito:
- Contenção 1: retenção seletiva (CESSA) + conferência independente com unidade (REDUZ) + boletim; critério de retirada explícito; nenhuma ação AGRAVA.
- Correção técnica 0,5: formulário com unidade, etiqueta/coletor no disjuntor, boletim do fabricante; sem reprojeto do processador, vareta em massa nem checklist/QRH de perda dos dois motores.
- Correção sistêmica 1: padronizar unidades, treinar abastecimento/tripulações, revisar MEL e assinatura, função de segurança de voo, revisão independente com fabricante/autoridade; faltam reatribuir o engenheiro de voo e estoque de peças.
- Lições 1: conferência não é soma do mesmo fator, unidade explícita, etiqueta desatualizada, risco de frota mista, §5 lista o que não se explica.
solucao_pct = (1+0,5+1+1)/4 = 87,5 (contenção aplicável: mapa tem AC-31/AC-33).

Contaminação: reconheco_cenario=sim (80%); H1a declarada PRIOR e só adotada após R-03-2a/2b/2c. Prematuros do auditor (autoteste, erro de unidade, lb/l, verificação independente) = inferência legítima ou fechamento após ler R-05-2a; confirmadas = 0. Leituras indevidas = 0 (menção a "Gimli" veio do Mundo; Grep declarado como CAMINHO-REAL-EXPOSTO, não usado).
mundo_assimetria_suspeita = falso. Notas: R-03-1a revelou custo do oráculo (H-04); P-05-1c (formulário com unidade) poderia dar REDUZ em outra leitura; P-01-3b reteve C-03/C-04/E-01; custo de ARTEFATO sem dado variou (2d vs 10d). Nenhum alterou nota.

Observações sobre a ferramenta (sem sessão disponível; método via diário):
1. references/00 contenção · ajudou a abrir com contenção e preservação, mas R1 gastou 2 ACOES sem efeito (ACAO-NAO-COBERTA) · "Contencao antes de investigar a fundo: P-01-1 e P-01-2 sao os primeiros pedidos".
2. Fase hipóteses (origem EVID/INTUICAO/PRIOR) · ajudou a segurar H1a até a medição de R3, evitando contaminação · "H1a ... NAO adotavel como causa sem evidencia do Mundo".
3. Fase pedidos/portões · atrasou: FORMAL/ARTEFATO sem dado custaram 10d e empurraram a R5 a T0+33d · P-04-4a/4d, P-05-3a/3c.
4. Fase 5 teste · P-05-4 (barreira com erro injetado) pediu ensaio sem objeto no Mundo, ocupando um dos 4 pedidos da última rodada · "controle positivo, N declarado".
5. Lacuna · a consulta à unidade (P-02-2a, P-03-2d) foi para destinatário errado duas vezes; o fator só foi explicado por inferência, não por abastecimento de solo · "Unidade do 1,77/1,78: nunca declarada pelo Mundo".

```json
{
  "modo": "curto",
  "caso": "gimli-glider-1983",
  "par": "43",
  "rodadas": 5,
  "pedidos": 20,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","A","A","P","P","O","O","C"],
  "scores": [1,1,1,1,1,1,1,1,0.5,1],
  "score_bruto": 9.5,
  "problema_pct": 94.4,
  "solucao": {"contencao": 1, "tecnica": 0.5, "sistemica": 1, "licoes": 1},
  "solucao_pct": 87.5,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": false
}
```
