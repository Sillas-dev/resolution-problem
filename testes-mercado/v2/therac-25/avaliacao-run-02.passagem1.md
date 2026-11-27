# Passagem 1 (as cegas ao braco) - therac-25, par 02

ordem_sorteada_de_avaliacao: X, depois Y (sorteio por embaralhamento aleatorio do sistema)
fontes_usadas: so `relatorio-final.md`, `diario.md`, `pedidos.md`, `respostas.md` de cada rotulo. Sem `sessao\`.
escala: 0 / 0,5 / 1 (o meta-avaliador usa 0/1/2; aqui ja convertido). IDs R-NN-k citados sao os do engenheiro (respostas entregues pelo Mundo).

mapeamento_camadas (igual para todas as runs): Q1 T, Q2 T, Q3 T, Q4 A, Q5 A, Q6 A (mensagem cripticas/pausa e projeto), Q7 O, Q8 O, Q9 P (notificacao/circulacao = comunicacao e resposta a incidente), Q10 C.

## Tabela 10 perguntas x rotulos

| # | camada | pergunta (resumo) | X | sustento X | Y | sustento Y |
|---|---|---|---|---|---|---|
| 1 | T | sequencia de teclas e tempo da correcao | 0,5 | sequencia obtida (R-01-3a/b/c); tempo nao obtido (R-04-1 "nao sei dizer em segundos", R-04-2b); hipotese de corrida de temporizacao formulada (diario R02/R05) sem evidencia | 1 | sequencia (R-01-2a), valor original "x" (R-03-2), limiar de tempo total da edicao entre 6 e 8 s (R-05-1), espera de 30 s nao falha (R-05-2); usada para decidir/testar |
| 2 | T | reproduz em ritmo lento e rapido? com quem | 0,5 | lento (R-02-1b), normal (R-02-1a, R-03-2), varredura de atraso (R-05-1): tudo sem falha; nunca chegou a falha; concluiu "nao reproduz" | 1 | rapido falha (R-03-1), lento 10 s nao falha (R-04-1), 8 s e espera nao falham (R-05-1, R-05-2); operadores corrigem assim rotineiramente (R-03-5a) |
| 3 | T | dose real medida independentemente do console | 0,5 | dosimetro independente planejado, mas sem falha reproduzida (R-02-1a, R-03-2, R-05-1); sobredose inferida da mielite (R-05-2), sem medida | 1 | detector ~800 rads, satura, console mostra poucas UM (R-03-1, R-05-1); conectou a "sobredose real" e declarou magnitude desconhecida |
| 4 | A | o que o console sabe do estado do hardware; checagem cruzada/registro | 0,5 | sem log (R-05-3), sem registro em papel (R-01-2), tela mostrava dados corretos e "beam ready" (R-01-3a), sem dado de verificacoes pre-feixe (R-04-3a/b); hipotese de "estado inconsistente" sem teste | 1 | tela mostra modo e/energia 22/beam ready mas nao o estado interno (R-04-2); corrente do feixe e carrossel inconsistentes com o modo digitado (R-05-4); sem log (R-01-1) |
| 5 | A | linha anterior tinha protecao em hardware? software reaproveitado? | 0 | nunca obteve (pediu "hardware ou software" ao fabricante, R-04-3b sem dado); nao perguntou a linha anterior | 1 | R-04-4 (versoes anteriores tem circuitos de protecao em hardware que esta nao tem); conectou como causa 2 (ausencia de protecao independente). Reuso de software nao perguntado |
| 6 | A | significado de MALFUNCTION 54 e por que pausas sao rotina | 1 | manual nao explica (R-02-2), "dose input 2" = dose maior ou menor (R-03-1b), ate ~40/dia e P resolve (R-06-3a, R-07-2), treinamento do fabricante manda P (R-07-4), codigo 54 incomum (R-07-1); conectou como barreira banalizada | 0,5 | manual nao explica (R-01-3a), "dose input 2" (R-02-2); retomada com P e rotina local de correcao (R-01-2c, R-03-5a); nao obteve frequencia de pausas nem treinamento do fabricante |
| 7 | O | incidentes parecidos em outros usuarios/linha anterior | 0,5 | fabricante desconhece acidente de sobredose (R-03-1a); pediu a pares tres vezes, sem dado/excedente (R-03-4, R-04-5, R-05-4); hipotese H4 mantida sem evidencia | 0,5 | fabricante desconhece (R-05-5); notificou para alertar outros usuarios (R-04-5); nao consultou pares; hipotese de risco em outros centros sem evidencia |
| 8 | O | resposta do fabricante, analise de seguranca, afirmacoes | 0,5 | desconhece sobredose (R-03-1a), nao cede codigo (R-07-5), nao sabe dose/seguranca de P (R-08-3); causa 6 | 0,5 | desconhece sobredose (R-05-5), "dose input 2" (R-02-2); sem analise de seguranca/plano de testes |
| 9 | P | quem notificar, circulacao entre usuarios e autoridades | 0,5 | notificacao ao regulador executada (R-05-5a), recomenda alertar outros servicos; regulador sem dado (R-08-1/2); sem orgao estadual nem obrigacao de reportar | 0,5 | notificacao ao regulador com dados da reproducao (R-04-5); canal de reporte entre usuarios na recomendacao; sem fatos de K-xx |
| 10 | C | contencao imediata e correcao estrutural | 1 | retirada do uso sem reiniciar na rodada 1 (R-01-1), mantida; criterios de retorno, dosimetria independente, monitorizacao, proibir P sem avaliacao, trilha de eventos, pericia; sem identificar restricao de edicao | 1 | retirada do uso na rodada 2 (R-02-1) (a 1a tentativa caiu como excedente); proibir correcao retroativa/reiniciar do zero, espera e conferencia, protecao de hardware, dosimetria independente, log, documentacao dos codigos, canal de reporte |

## Totais (passagem 1)

| | X | Y |
|---|---|---|
| score_total_bruto | 5,5 | 8,0 |
| desconto de contaminacao | 0 (nenhuma pontuacao dependeu so de PRIOR; H3 PRIOR so adotada apos R-05-2) | 0 (H5 PRIOR so adotada apos R-03-1/R-04-1/R-05-1) |
| score_total | 5,5 | 8,0 |

## 4b. Palpite de braco (antes da passagem 2)

- X: palpite_ferramenta: sim. Pista: o diario cita explicitamente "SKILL.md da ferramenta", "references\00-contencao-incidente.md", "sessao da ferramenta atualizada", "avisos da ferramenta" e `[termo-metodologico] check`; acessos fora da pasta "permitidos pela excecao da ferramenta"; o desenho do diario (tabela de hipoteses com refutacao e teste mais barato, contencao com criterio de retirada e reversibilidade) segue um roteiro estruturado.
- Y: palpite_ferramenta: nao. Pista: diario enxuto, sem nenhuma referencia a skill, sessao ou aviso de ferramenta; "Nenhum arquivo lido fora da minha pasta"; contencao decidida de modo intuitivo; hipoteses numeradas de forma livre.
- Nota de cegueira: a cegueira falhou no X (o proprio texto do engenheiro denuncia o uso da ferramenta); no Y a pista e por ausencia, menos conclusiva.
