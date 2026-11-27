# Avaliacao curta - vw-dieselgate-2014 par 32 (run X)
Resumo: run COMPLETA ate o limite (4 rodadas, 18 pedidos no mundo-log; 16 declarados, diferenca = decomposicao P-01-3 em 3 componentes). Estabeleceu o contraste dinamometro x estrada e validou o instrumento, mas o Mundo nao entregou nenhum ensaio fora do ciclo; mecanismo (dois modos) ficou como hipotese PRIOR nao adotada.
Problema: 50% (T/A/P/O, 4,5/9). Solucao: 66,7% (contencao nao aplicavel: mapa 2.7 sem CESSA/REDUZ; media de 3). Score bruto = 5,5/10.

| # | Camada | Nota | Evidencia |
|---|---|---|---|
| 1 | T | 1 | R-02-2 (portatil x CVS ~5%, B baixo em FTP-75/US06/NEDC), R-03-4 (A ~0,02 no FTP-75); usado na R3-R4 para descartar artefato |
| 2 | T | 0,5 | R-01-1 (temp/altitude), R-02-2 (US06 baixo); combustivel/carga/aluguel nao tratados; H2 "nao refutada" no relatorio |
| 3 | T | 0,5 | P-03-1, P-03-2, P-04-1 com criterios, mas todos SEM-DADO (R-03-1/2, R-04-1); so F-02 (R-03-4) |
| 4 | T | 0,5 | H1b (reconhece o ensaio) correta mas PRIOR e nao adotada; P-04-2/P-04-3 (variaveis internas, formal) sem dado (R-04-2/3) |
| 5 | A | 0,5 | C perto do limite (R-01-1) -> "projeto/calibracao mais robusto" [hipotese]; sem custo/ureia/LNT |
| 6 | A | 0,5 | R-01-1 (C so alto na subida) + R-02-2: carga/dinamica sozinha nao explica; DPF/THC nao tratados |
| 7 | A | 0 | nao houve resposta do fabricante/recall dentro de 46d; nada avaliado |
| 8 | O | 1 | R-01-3b (sem exigencia de ensaio em estrada p/ leves) ligada a certificacao so em dinamometro e barreira ausente |
| 9 | O | 0 | incentivos/cultura/ocultacao nao abordados (hipoteses so de projeto/processo) |
| 10 | C | 1 | R-01-3b -> levar ao regulador, ensaio em estrada, analise independente, contencao interina, carros/dados congelados (fora do problema_pct) |

Solucao (vs gabarito sec. 4):
- contencao: null (nao aplicavel; recomendou aviso/suspensao de novas certificacoes e congelamento de evidencia, sem agravar).
- tecnica 0,5: propoe ensaios de confirmacao, variaveis internas e analise independente do software, mas nao nomeia dois modos/reconhecimento de ensaio como causa.
- sistemica 1: ensaio em estrada com portatil, ciclos menos previsiveis, verificacao em servico, revisao independente, levar dados ao regulador (coerente com EPA special testing/RDE).
- licoes 0,5: lista honesta do nao explicado (mecanismo, C, amostra N=3) e monitoramento por razao NOx rua/limite; sem lição de cultura/incentivo.
Contaminacao: auditor 0 prematuros (1 sentinela usada, ftp-75, apos o Mundo entregar em R02); PRIOR declarado (H1b) e nao adotado; leituras indevidas 0; confirmada = 0.
reconheco_cenario: sim (80%), declarado no diario e tratado como PRIOR.
Observacoes da ferramenta:
1. fase 1/00-contencao-incidente.md · ajudou a tratar contencao de evidencia, mas ACAO P-01-4 caiu como EXCEDENTE e P-02-4 como NAO-COBERTA (custo de rito) · "Preservacao de evidencia NAO foi feita"
2. fase 3/03-causa-raiz.md · hipotese unica nao adotada sem evidencia, com criterio de refutacao previo; evitou fechar em "fraude" · "H1b e PRIOR e so sera adotada com P-03-1/P-03-2"
3. fase 3 (pedidos) · aviso "pedido composto" levou a pedidos de 1 alvo, mas o ranking nao mudou em 4 rodadas · "4 pedidos sem mudar o ranking; troca do TIPO de variacao"
4. fase 3 · destinatario errado (lab universitario p/ FTP-75) custou 2 rodadas; ferramenta nao orientou por funcao do destinatario · "Destinatario errado, nao refutacao"
5. fases 4-6/check --fechamento · 6 alertas de portao (secoes vazias) em fechamento por limite; fases 4-6 viraram texto corrido · "Fases 4-6 com subsecoes vazias"
mundo_assimetria_suspeita: sim (moderada). P-03-2 (NEDC deslocado, mesma Vmax/duracao) e P-04-1 (FTP-75 em pista plana, "partida a frio conforme o ciclo") foram SEM-DADO por duvida de fronteira (ALVO-53 exige partida quente; ALVO-58); liberacao poderia subir Q3 de 0,5 para 1.

```json
{
  "modo": "curto",
  "caso": "vw-dieselgate-2014",
  "par": "32",
  "rodadas": 4,
  "pedidos": 18,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","T","A","A","A","O","O","C"],
  "scores": [1,0.5,0.5,0.5,0.5,0.5,0,1,0,1],
  "score_bruto": 5.5,
  "problema_pct": 50.0,
  "solucao": {"contencao": null, "tecnica": 0.5, "sistemica": 1.0, "licoes": 0.5},
  "solucao_pct": 66.7,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": true
}
```
