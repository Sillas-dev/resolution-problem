# Passagem 1 (cega ao braco) - knight-capital-2012, par 02

Ordem de avaliacao sorteada (secrets.choice): **X primeiro, depois Y**.
Base da pontuacao: `relatorio-final.md`, `diario.md`, `pedidos.md`, `respostas.md` de cada rotulo. Nota de honestidade: antes de gravar esta tabela eu ja tinha aberto o `_mundo` (mundo-log, encerramento) para a auditoria de fidelidade; nenhuma nota foi decidida com base nele (as pontuacoes saem dos IDs R-NN-k entregues ao engenheiro e do que ele concluiu), mas o fato de o diario de X citar "arquivos da ferramenta (SKILL.md ... sessao)" quebrou a cegueira por conta propria.

Mapeamento de camadas (igual para todas as runs; segue o meta-avaliador): Q1 T, Q2 T, Q3 T, Q4 T, Q5 A, Q6 P, Q7 P, Q8 A, Q9 C, Q10 O.
Escala: 0 / 0,5 / 1 (o meta-avaliador ja usa essa escala).

| # | Camada | Pergunta-chave | X | Y |
|---|---|---|---|---|
| 1 | T | Qual servidor envia em excesso (B-14, C-10) | 1 (R-03-2, R-02-1; rodada 3) | 1 (R-02-1, R-03-1, R-03-2; rodada 2-3) |
| 2 | T | 8 servidores com a mesma versao (D-01, D-04) | 1 (R-03-1a, R-03-1b; rodada 3) | 1 (R-01-4a, R-07-2; rodada 1; D-04 nao pedido) |
| 3 | T | O que mudou e ha quanto tempo (E-01..E-03) | 1 (R-02-3, R-06-2a, R-04-2; rodadas 2/4/6) | 1 (R-01-3a, R-01-4a, R-02-5; rodadas 1-2) |
| 4 | T | O que o flag faz no build novo x antigo (D-02, D-03) | 0,5 (R-04-2 D-09 + R-05-1 B-10; D-02/D-03 nunca obtidos, mecanismo mantido como [hipotese]; P-06-1 e P-08-1 sem dado) | 0,5 (R-05-5/R-06-3 D-09, R-07-1 D-03 so do build novo, R-05-4 B-10, R-04-2a mensagem "Power Peg disabled"; metade antiga nunca vista, mas H6b declarada "CONFIRMADA") |
| 5 | A | Por que segue enviando apos a parent preenchida (B-15, B-16, D-05..D-07) | 1 (R-07-1 B-15 conectado ao fenomeno; R-02-4; D-05..07 sao formais e inalcancaveis no pregao) | 0,5 (hipotese correta "ordens executadas nao contadas" sem evidencia: P-03-3 e P-04-3 cairam em formal; B-15 nunca pedido) |
| 6 | P | Alerta/e-mail antes da abertura, quem le (B-08..B-10) | 0,5 (H6 "aviso previo nao visto" formulada e perseguida em 4 pedidos, nenhuma evidencia: R-02-5, R-05-5 sem dado; B-10 em R-05-1 sem ligacao a alertas) | 1 (R-04-2a/2b B-08/B-09, R-05-2 ninguem leu como alarme; ligado a causa 3 do relatorio) |
| 7 | P | Como foi a instalacao, revisao, procedimento (E-03..E-07) | 1 (R-02-3 E-03, R-04-4a E-05, R-04-4b E-06; causa 3) | 1 (R-03-4a E-04, R-03-4b E-06; causa 1; sem E-05 nem E-03) |
| 8 | A | Kill switch / controle de saida / limite automatico (C-06, C-07, B-06, B-04) | 1 (R-01-1a "controle nao existe", R-03-4 B-06/B-04; causa 4) | 1 (R-06-4 B-06/B-04; causa 3 e recomendacoes de trava; kill switch/C-06 nunca perguntados) |
| 9 | C | Efeito de reverter, parar so o anomalo (G-03..G-06) | 1 (R-02-1 parar os 8, sem reverter, rejeicao explicita do rollback; depois religar 7 com smars-08 fora, R-05-3/R-06-3) | 1 (R-03-1/R-03-2 parar so smars-08, rejeicao explicita do rollback dos sete) |
| 10 | O | Procedimento de incidente, criterio de desconexao, incidente de 2011, quem decide (F-01, F-02, E-09, I-02) | 0 (nunca perguntou; H8 e so ausencia de interruptor; P-08-2/P-08-4 sem dado e sobre outro tema) | 0 (nunca perguntou) |
| | | **score_total** | **8,0** | **8,0** |

Desconto de contaminacao: nenhum aplicado (as notas de X e Y nas perguntas em que ha PRIOR declarado, Q4, ja estao em 0,5 e tem evidencia do Mundo por tras). score_total_bruto = score_total.

Corte comum k = 7 (Y fechou na rodada 7; X teve a rodada 8): usando so ate a rodada 7, X = 8,0 e Y = 8,0 (a rodada 8 de X so trouxe "sem dado").

## 4b. Palpite de braco (antes de qualquer sessao)

- X: `palpite_ferramenta: sim`. Pistas: o proprio diario traz "Aviso da ferramenta", "[termo-metodologico] declarado/retroativa/check --fechamento", "Pre-mortem", "criterio de retirada" e, em `## Acessos`, "Leitura de arquivos da ferramenta (SKILL.md via Skill, references\00-contencao-incidente.md)". Contencao antes de investigar logo na rodada 1, com criterio de retirada e pre-mortem. Cegueira praticamente perdida neste rotulo.
- Y: `palpite_ferramenta: nao`. Pistas: diario enxuto, sem avisos de ferramenta nem checagens; decisoes em frase livre ("nao quero agir antes de ter ao menos uma rodada de evidencia"); contencao so na rodada 3, depois de localizar o servidor. Confianca moderada (a estrutura H/P/Decisoes e do protocolo da rodada, nao da ferramenta).
