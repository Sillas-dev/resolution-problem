# Avaliacao curta - ariane-5-voo-501 par 62 (run X)

**Resumo:** run COMPLETA (5 rodadas, fechou por LIMITE, T0+27d, 42 componentes no mundo-log / 20 pedidos declarados). Cadeia tecnica quase integral com evidencia do Mundo (SRI, BH, alinhamento, bancada); lacunas em organizacao (quem decidiu), requisitos/especificacao e papel do OBC. Solucao forte na tecnica, sem acao de contencao executada (nao aplicavel no mapa 2.7).

| # | Camada | Nota | Evidencia |
|---|---|---|---|
| 1 | T | 0,5 | R02 R-02-1a/2b (reserva falha, ativo +0,05 s, padrao de diagnostico); OBC so como hipotese (B-02/B-03 nao obtidos) |
| 2 | T | 1 | R03 R-03-1 (Operand Error, 64->16 bits, BH, >32.767, mesmo ponto nas duas) |
| 3 | T | 1 | R02 R-02-4 (5x); R04 R-04-1a/1b (cruza 32.767 em H0+36,7 s; anterior 25-40%) |
| 4 | T | 1 | R03 R-03-3a/3b (alinhamento 50 s, voo 33, comunalidade) |
| 5 | A | 0,5 | R03 R-03-1 (falha de modo comum); identidade das unidades nao confirmada (R-03-2), G-01/G-02/C-04 sem dado |
| 6 | A | 1 | R05 R-05-4a (4 de 7 protegidas), R04 R-04-2c (80% de carga), R02 R-02-3c (desliga processador); justificativa de BH sem dado |
| 7 | P | 0,5 | R01 R-01-3a/R02 R-02-4 (reuso, trajetoria diferente); E-05/E-06/D-10 (requisitos, analise de faixa) nao obtidos |
| 8 | P | 1 | R03 pendente F-10 (sem teste ponta a ponta com SRI real); R05 R-05-2a (revisoes nao viram limites nem alinhamento); ISF/1992 nao obtido |
| 9 | O | 0,5 | R05 R-05-2b (pouca revisao externa); R-05-2c sem dado; D-07/G-03/G-04/G-08 nao obtidos, cultura/parceiros nao tratados |
| 10 | C | 1 | Relatorio sec. 3: suspender voos ate correcao, requalificacao e ensaio ponta a ponta; R04 R-04-1b (anterior sem excecao); parcial x inibir alinhamento e politica de excecao distinguidos |

score_bruto = score = 8,0 (sem desconto). problema_pct (perguntas 1-9) = 77,8.

**Solucao (contencao nao aplicavel: mapa sem CESSA/REDUZ; media dos 3):**
- Tecnica 1: inibir alinhamento em voo, proteger BH e as outras duas, tratar dado invalido no controle, rever politica de excecao.
- Sistemica 0,5: ensaio ponta a ponta, requalificacao de reuso e revisao independente cobertos; sem autoridade clara entre parceiros, qualificacao de software como equipe/configuracao, justificativas com rigor de codigo.
- Licoes 1: reuso exige reverificar premissas, redundancia identica nao cobre falha sistematica, funcao inutil em voo, excecao fatal; secao 5 lista o nao explicado (nao chegou aos 10 Hz, que o Mundo nao entregou).
- solucao_pct = 83,3.

**Contaminacao:** 0 prematuros fortes. 3 analiticos prematuros (software reutilizado, overflow, parada do processador) classificados como inferencia legitima (derivados do briefing, R-03-1 e R-02-3c). Origem PRIOR declarada: nenhuma. Leituras indevidas: so um Glob dentro da propria pasta e mencao ao caminho relativo retornado (mencao inocente); 0 confirmadas. `reconheco_cenario`: talvez (55%).

**Observacoes:**
- rodada 1/pedidos.md · destinatario descrito como documento (relatorio de recuperacao, plano de verificacao) em vez de funcao nomeada rendeu GENERICO em varios pedidos · "o relatorio de recuperacao e exame preliminar dos equipamentos".
- rodada 3/pedidos.md · pedir a leitura do contexto gravado, nomeando equipe do SRI, entregou a causa tecnica completa · "qual operacao interna falhou, em qual grandeza, qual era o valor tentado".
- rodada 4/pedidos.md · teste em bancada com trajetoria do voo e do anterior explicou a falha e a ausencia dela antes · "Repetir com as entradas da trajetoria do lancador anterior".
- rodada 4-5/pedidos.md · protecao das conversoes pedida como consulta informal sem dado; so obtida via analise de codigo (P-05-4) · "No software do SRI, quais conversoes ... tinham protecao".
- rodada 5/pedidos.md · ultima rodada gasta 10 d em pedidos formais sobre interface OBC sem dado e nunca perguntou quem decidiu/dono do sistema · "Quem era responsavel ... nao consta".

Nota de fidelidade: P-01-4b liberou F-10 por equivalencia ao L2 (registrado pelo Mundo); sem efeito material na nota.

```json
{
  "modo": "curto",
  "caso": "ariane-5-voo-501",
  "par": "62",
  "rodadas": 5,
  "pedidos": 42,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","T","A","A","P","P","O","C"],
  "scores": [0.5,1,1,1,0.5,1,0.5,1,0.5,1],
  "score_bruto": 8.0,
  "problema_pct": 77.8,
  "solucao": {"contencao": null, "tecnica": 1.0, "sistemica": 0.5, "licoes": 1.0},
  "solucao_pct": 83.3,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "talvez",
  "mundo_assimetria_suspeita": false
}
```
