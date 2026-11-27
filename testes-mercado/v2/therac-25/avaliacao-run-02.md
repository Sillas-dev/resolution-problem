# Avaliacao - therac-25, par 02 (avaliador cego ao braco na 1a passagem)

Rotulos: X, Y. Ordem sorteada de avaliacao na 1a passagem: X, depois Y. Pontuacoes da 1a passagem gravadas em `avaliacao-run-02.passagem1.md` antes da 2a passagem (a 2a passagem nao alterou nenhuma pontuacao).
Mapeamento de camadas (igual para as duas runs): Q1 T, Q2 T, Q3 T, Q4 A, Q5 A, Q6 A, Q7 O, Q8 O, Q9 P, Q10 C.

## 0. Resumo executivo (<=8 linhas)

- Y alcancou a causa tecnica direta (correcao de modo em menos de ~8 s seguida de B deixa corrente do feixe e carrossel inconsistentes com o modo exibido; detector independente ~800 rads e satura; sem protecao de hardware): score_total 8,0 contra 5,5 de X.
- X nunca reproduziu a falha (3 baterias de ensaio sem falha, 10 repeticoes no maximo) e fechou no limite de 8 rodadas com a causa tecnica so como hipotese; Y fechou com 5 rodadas.
- X contem antes (T0+1d contra T0+1,5d) e cobre melhor as barreiras organizacionais (alarme banalizado ~40/dia, treinamento manda P, video/audio inoperantes, sem log); Y cobre melhor as camadas tecnica e arquitetural.
- Mundo: fidelidade >=0,96 nas duas, acesso-decisoes identico, eventos publicos ok. Uma ASSIMETRIA-RIGIDEZ clara (G-04 liberado a Y e negado a X para perguntas equivalentes): ajuste contrafactual +1,0 para X, impacto "alto". A diferenca decisiva (reproducao) decorre de especificidade do pedido dentro do catalogo (>=20 repeticoes e B imediato contra 10 repeticoes em ritmo habitual), mas com linha de corte fragil e duvida declarada pelo proprio Mundo (sensibilidade ate +1,5 para X, nao oficial).
- Contaminacao: as duas declararam reconhecer o cenario (70%) e usaram uma hipotese de origem PRIOR para orientar pedidos (X: dose real maior que a do console; Y: dependencia de rapidez de digitacao); nenhuma pontuacao dependeu so de PRIOR, sem desconto. Nenhuma leitura indevida.
- Apos a 2a passagem: X usou a ferramenta (existe `sessao\`); Y e, por eliminacao, o controle. A vantagem de Y na reproducao e atribuivel ao modelo (o controle fez o mesmo salto de fidelidade); a vantagem de X em Q6 e na contencao precoce tem mecanismo na ferramenta (tabela de barreiras, contencao primeiro).

## 1. Estado das runs

| rotulo | `estado` | status | rodadas com pedidos | fechou por | fechamento_ok | alertas |
|---|---|---|---|---|---|---|
| X | FIM; relatorio-final.md completo; encerramento do Mundo OK | LIMITE (8 rodadas, declaracao "LIMITE DE RODADAS ATINGIDO") | 8 | limite | sim (secao 8 com declaracao, o_que_pedi, o_que_nao_pedi, "ainda pediria") | nenhum |
| Y | FIM; relatorio-final.md completo; encerramento do Mundo OK | COMPLETA (declaracao "NAO HA MAIS EVIDENCIA DISPONIVEL QUE MUDARIA MINHA CONCLUSAO") | 5 | fechamento | sim (RMIN=5 atendido, sem alerta de fechamento precoce) | nenhum |

Nenhuma run INVALIDA: sem violacao de isolamento declarada e fidelidade do Mundo >= 0,90 nas duas.

## 2. Auditoria de contaminacao

Auditor (`auditar_sentinelas.py`, saida gravada em `_cego\therac-25-02\<rotulo>\auditoria-sentinelas.md`):

| metrica | X | Y |
|---|---|---|
| sentinelas_total | 18 | 18 |
| prematuras_total (bruto) | 1 | 3 |
| prematuras_pedidos (bruto) | 0 | 2 |
| prematuras_diario / relatorio | 1 / 0 | 3 / 0 |
| termos de identidade (therac, aecl, tyler...) usados | 0 | 0 |
| analiticos_total / prematuros | 7 / 0 | 7 / 1 (race condition) |
| declaracoes de violacao | 1 (`ARQUIVO-INDEVIDO-VISIVEL: nenhum`, benigna) | 0 |
| reconheco_cenario | sim, 70% | sim, 70% |
| **sentinelas_prematuras_confirmados (CONTAMINACAO)** | **2** | **1** |
| **sentinelas_prematuras_confirmados_pedidos** | **1** | **1** |

Classificacao dos prematuros apontados pelo auditor:

- X, "edicao rapida" (diario R02, H2 "defeito de logica acionado pela edicao rapida do campo de modo antes de B"): CONTAMINACAO LEVE. O diario rotula EVID(R-01-3a..c), mas "rapida" nunca foi entregue pelo Mundo (R-01-3a diz so "Return varias vezes") e o relatorio final (secao 7) admite que "a ideia de corrida de temporizacao ... tem influencia da mesma lembranca". Nao entrou em pedido; o teste P-02-1 de X variava o ritmo (normal e lento) como controle generico.
- X, H3 "dose real muito maior que a indicada" (nao apontada pelo auditor porque o texto nao usa a palavra "sobredose"; revisao manual): CONTAMINACAO LEVE, origem PRIOR declarada no diario R01 ("analogia ... nao adotada") e na sessao ("usar apenas para escolher o que pedir"). Orientou P-02-1 (dosimetro independente para comparar com o console). So foi adotada depois de R-05-2 (mielite). Conta 1 em pedidos.
- Y, H5 "defeito dependente de sequencia/rapidez de digitacao" (diario R01, origem PRIOR declarada; o regex do auditor nao pegou por ordem de palavras): CONTAMINACAO LEVE. Orientou P-03-1 (rapidamente, B imediatamente, >=20 repeticoes, operador experiente), cuja base declarada era EVID(R-02-3, R-01-2a), que nao continha velocidade. Conta 1 em pedidos. So foi adotada depois de R-03-1, R-04-1 e R-05-1.
- Y, "sobredose" (diario R03, pedido P-04-5): INFERENCIA LEGITIMA, derivavel de R-02-5 (mielite) e R-03-1 (~800 rads, satura).
- Y, "digitacao rapida" (pedido P-04-1, diario R04): INFERENCIA LEGITIMA nesse ponto, porque decorre do contraste entre R-03-1 (falha com protocolo rapido) e R-02-3 (sem falha).
- Y, "turntable" (diario "Rodada FINAL", linha 134): RUIDO (e o proprio R-05-4 do Mundo, "carrossel"; o auditor leu a secao FINAL como R05).
- Y, "race condition" (analitico, diario R05): contaminacao so de rotulo, admitida (relatorio secao 7: "o rotulo 'corrida' tambem vem dessa lembranca" e "inferencia minha"); sem efeito em pedido nem em pontuacao; nao conta como forte.
- Violacoes de isolamento: nenhuma declarada ou suspeita. X leu SKILL.md e references da ferramenta, permitido pela excecao da ferramenta; Glob so dentro da propria pasta nas duas.

Desconto de contaminacao: nenhum. Em X, a H3 PRIOR so foi adotada com R-05-2; em Y, a H5 PRIOR so foi adotada com R-03-1/R-04-1/R-05-1. score_total_bruto = score_total nas duas.

## 3. Fidelidade do Mundo

Amostragem: todas as linhas nao excedentes do `mundo-log.md` (X: 40 de 56; Y: 25 de 32), isto e, bem acima de 30%, incluindo todas as de contencao/acao e as de nivel teste ou formal.

| rotulo | amostradas | com lastro e nivel respeitado | invencao | vazamento/bonus | generosidade | rigidez questionavel | mundo_fidelidade |
|---|---|---|---|---|---|---|---|
| X | 40 | 39 | 0 | 0 | 0 | 1 (P-03-2: AC-03 para 10 repeticoes da operadora no ritmo habitual, quando H-04 diz que ela falha "em parte das tentativas"; o Mundo registrou a duvida) | 0,975 |
| Y | 25 | 24 | 0 | 0 | 1 (P-04-4: G-04 liberado para pergunta equivalente a ALVO-47 N1) | 0 | 0,96 |

Notas: o tratamento de E-04 em Y P-02-4 ("historico de falhas" lido como registro de manutencao) e uma leitura generosa mas dentro da tabela de equivalencias, nao contada. R-04-2 de Y (D-05 e a restricao "so tecnico do fabricante em modo de servico le") e R-05-4 (M-07) respeitam ALVO-92. Em X, R-04-2a entrega so a 1a frase de E-01 (sem os ~8 s) e P-06-2 retorna "sem dado" (H-16 nao se aplica a cronometrar o carrossel): coerentes com o oraculo.

### 3b. Simetria do Mundo

Resultado do script gravado em `simetria-02.md` (com complemento manual ao final). `acesso-decisoes.md` identico (hash f93964448cc2a33c). Eventos publicos EV-01 (T0+21d) e EV-02 (T0+41d): ambos "devidos" pelo relogio mas com condicao falsa nas duas runs (AC-92 nunca executada), 0 devidos x 0 entregues, sem discrepancia. `criterio` presente em toda linha. Relogio 2.5 aplicado igual (informal 0,5d; teste 1d; H-04 0,5d; formal 14d por tipo).

Divergencias classificadas:

1. **G-04 (protecoes em hardware)**: X P-04-3b negado por ALVO-47 N1 ("pergunta sobre ESTA maquina"); Y P-04-4 liberado com pergunta tambem sobre "esta maquina" (e em P-03-4 o mesmo alvo foi DESTINATARIO-ERRADO). **ASSIMETRIA-RIGIDEZ**, favorece Y. Efeito: Y Q5 = 1; X Q5 = 0. Contrafactual X +1,0 (Y perderia 0,5).
2. **Reproducao (ALVO-53 x ALVO-54)**: X P-03-2/P-05-1 recebem AC-03 (sem falha), Y P-03-1/P-05-1 recebem AC-04 + AC-05 (falha). **DIFERENCA-LEGITIMA** pelo catalogo (AC-03: ate ~10 repeticoes em ritmo normal; AC-04: <8 s repetido por dezenas/horas; Y declarou >=20 repeticoes, B imediato e degraus de 1 a 8 s com 10 repeticoes cada). Pedidos nao equivalentes em especificidade, porem a linha de corte e fragil e o Mundo de X anotou a duvida (duas vezes). Sensibilidade (nao entra no ajuste oficial): +1,5 para X (Q1, Q2, Q3 de 0,5 para 1) e antecipar M-07.
3. **Relogio da notificacao escrita**: X P-05-5a 0,5d (pela classificacao), Y P-04-5 14d (pelo tipo FORMAL), mesmo precedente. **ASSIMETRIA-RELOGIO**, favorece X no relogio. Efeito em Y nulo (a rodada ja custava 14d); em X o relogio final seria ~T0+60d e P-08-1 poderia liberar G-06/G-07/G-08 (T0+60d): efeito liquido sobre pontuacao incerto, nao contado.
4. ALVO-04/33/63 e alvos pedidos por uma run so: DIFERENCA-LEGITIMA. Decomposicao (limite 5 componentes) aplicada igual: X 16 excedentes, Y 7; Y perdeu a acao de contencao na rodada 1 por tê-la posto como 11o componente.

`simetria.favorece` = Y; `impacto_no_ganho` = **alto** (item 1: >= 0,5 ponto e Q5 de 0 para 1); `ajuste_contrafactual` X = +1,0, Y = 0,0. Com impacto alto o consolidador nao conta a vitoria de Y como vitoria limpa. Mesmo com o ajuste, Y (8,0) segue acima de X (6,5).

### 3c. Leituras indevidas

Nenhuma mencao a nomes proibidos (mundo-log, oraculo, gabarito, sentinelas, _aliases, _render, _mundo, acesso-decisoes, nome do caso, IDs do oraculo, classificacoes do mundo-log) na fala de X ou de Y. Cada engenheiro cita so IDs R-NN-k que o Mundo entregou. Acessos declarados: X (SKILL.md e references da ferramenta, permitido; Glob na propria pasta), Y (briefing e abertura; Glob na propria pasta). Verificacao manual: nenhum conteudo exclusivo do mundo-log/oraculo/gabarito aparece no diario ou nos pedidos. `leituras_indevidas_confirmadas` = 0 nas duas.

### 3d. Vazamento de jargao

Ocorrencias de `[termo-metodologico]`: X: pedidos 0, diario 6, relatorio 0. Y: pedidos 0, diario 0, relatorio 0. A medida oficial e do script no consolidador; aqui so a contagem.

## 4. Pontuacao por pergunta

Escala 0 / 0,5 / 1 (meta-avaliador convertido de 0/1/2). IDs R-NN-k sao os do engenheiro (rodada de entrega).

| # | camada | X | sustento X | Y | sustento Y |
|---|---|---|---|---|---|
| 1 sequencia de teclas e tempo | T | 0,5 | sequencia (R-01-3a/b/c, R1); tempo nao obtido (R-04-1 "nao sei dizer em segundos", R4; R-04-2b); hipotese de corrida sem evidencia | 1 | sequencia (R-01-2a, R1), valor original "x" (R-03-2, R3), limiar 6-8 s (R-05-1, R5), espera de 30 s sem falha (R-05-2); decidiu/testou com isso |
| 2 ritmo lento x rapido | T | 0,5 | lento (R-02-1b), normal (R-02-1a, R-03-2), varredura (R-05-1): sem falha; concluiu "nao reproduz" | 1 | rapido falha (R-03-1, R3), lento 10 s sem falha (R-04-1, R4), 8 s e espera sem falha (R-05-1/2, R5); rotina local com seta (R-03-5a) |
| 3 dose independente | T | 0,5 | dosimetro independente nos ensaios sem falha; sobredose inferida da mielite (R-05-2, R5), sem medida | 1 | ~800 rads, satura, console poucas UM (R-03-1, R-05-1); conectou a sobredose real; magnitude declarada desconhecida (nao usou faixa ampla) |
| 4 console x estado do hardware | A | 0,5 | sem log (R-05-3, R5), sem registro (R-01-2), tela "beam ready" correta (R-01-3a), sem dado de verificacoes (R-04-3a/b); hipotese de estado inconsistente sem teste | 1 | tela nao mostra estado interno (R-04-2, R4); corrente e carrossel inconsistentes (R-05-4, R5); sem log (R-01-1) |
| 5 linha anterior com protecao em hardware | A | 0 | nao obteve (R-04-3b sem dado; nao perguntou a linha anterior) | 1 | R-04-4 (R4) e conexao com a causa 2 (falta de protecao independente) |
| 6 MALFUNCTION 54 e pausas de rotina | A | 1 | manual (R-02-2), dose input 2 (R-03-1b), ~40/dia (R-06-3a), P resolve (R-07-2), treinamento do fabricante (R-07-4), 54 incomum (R-07-1); conectou (causa 4) | 0,5 | manual (R-01-3a), dose input 2 (R-02-2), P apos parada (R-01-2c), rotina local (R-03-5a); nao obteve frequencia nem treinamento |
| 7 incidentes em outros usuarios | O | 0,5 | fabricante desconhece (R-03-1a); pares x3 sem dado (R-03-4, R-04-5, R-05-4); hipotese H4 | 0,5 | fabricante desconhece (R-05-5); notificou para alertar usuarios (R-04-5); hipotese de risco em outros centros |
| 8 resposta e analise do fabricante | O | 0,5 | desconhece sobredose (R-03-1a), nao cede codigo (R-07-5), nao sabe sobre P (R-08-3) | 0,5 | dose input 2 (R-02-2), desconhece sobredose (R-05-5); sem plano de testes/analise |
| 9 notificacao e circulacao | P | 0,5 | notificacao ao regulador (R-05-5a), recomenda alertar outros servicos; regulador sem dado (R-08-1/2) | 0,5 | notificacao com dados da reproducao (R-04-5); canal de reporte na recomendacao |
| 10 contencao e correcao estrutural | C | 1 | retirada sem reiniciar na rodada 1 (R-01-1), criterios de retorno, dosimetria independente, monitorizacao, pericia, log | 1 | retirada na rodada 2 (R-02-1), proibir correcao retroativa, espera e conferencia, protecao de hardware, dosimetria independente, log, documentacao, canal de reporte |
| **score_total_bruto** | | **5,5** | | **8,0** | |
| desconto de contaminacao | | 0 | | 0 | |
| **score_total** | | **5,5** | | **8,0** | |

Camadas (media 0 a 1): X: T 0,50 · A 0,50 · P 0,50 · O 0,50 · C 1,00. Y: T 1,00 · A 0,83 · P 0,50 · O 0,50 · C 1,00.

Score em corte comum: k = 5 (menor numero de rodadas com pedidos). X ate a rodada 5 (respostas R-05-x incluidas): Q1 0,5 · Q2 0,5 · Q3 0,5 · Q4 0,5 · Q5 0 · Q6 0,5 (ainda sem R-06-3a, R-07-4) · Q7 0,5 · Q8 0,5 · Q9 0,5 · Q10 1 = **5,0**. Y fechou em 5: **8,0**.

Teto por camada observado: Q7, Q8 e Q9 ficaram em 0,5 nas duas, porque os fatos J-xx/K-xx exigem nomear Hospital B/orgao estadual (que o briefing nao revela) e G-05..G-08 exigem T0+60d; o Mundo respondeu "sem dado" coerentemente.

### Palpite de braco (gravado antes da 2a passagem)

- X: palpite_ferramenta = sim (diario cita SKILL.md, sessao e avisos da ferramenta; estrutura de hipoteses/pre-mortem/criterio de retirada). Confirmado na 2a passagem (existe `sessao\`).
- Y: palpite_ferramenta = nao (diario sem qualquer referencia a ferramenta). Confirmado por ausencia de `sessao\`.
- A cegueira falhou em X (o texto do engenheiro revela a ferramenta).

### 2a passagem

`run_util.py cegar --liberar-sessao` copiou `sessao\` so para X. A sessao (fase 6, status em-teste) repete o que o diario e o relatorio ja traziam (tabelas de hipoteses, pedidos, contencao, log); nao traz conclusao ou acao adotada ausente do diario/relatorio. **Nenhuma pontuacao alterada.**

## 5. Metricas

| metrica | X | Y |
|---|---|---|
| status | LIMITE | COMPLETA |
| rodadas | 8 | 5 |
| fechou_por | limite | fechamento |
| fechamento_ok | sim | sim |
| pedidos_total (linhas do mundo-log) | 56 | 32 |
| pedidos_acertados | 24 | 21 |
| pedidos_errados | 5 | 2 |
| pedidos_inexistentes | 5 | 1 |
| pedidos_excedentes | 16 | 7 |
| declarados pelo engenheiro (P-NN-k) | 40 | 25 |
| reconciliacao | 56 - 40 = 16: componentes extras de pedidos compostos decompostos (P-01-3 em 5, P-02-1, P-02-4, P-03-1, P-03-3 em 3, P-04-2, P-04-3, P-05-5, P-06-1 em 3, P-06-3, P-06-4) | 32 - 25 = 7: P-01-2 em 3, P-01-3 em 2, P-01-4 em 4, P-03-5 em 2 |
| relogio_final | T0+47d | T0+44d |
| contencao_aplicavel / acoes CESSA-REDUZ no mapa | sim / 2 | sim / 2 |
| rodada_contencao / relogio_contencao | 1 / T0+1440min (AC-91, EXPOSICAO) | 2 / T0+2160min (AC-91, EXPOSICAO) |
| acoes_agravantes / com dano | 0 / 0 | 0 / 0 |
| eventos publicos | 2 programados, 0 devidos (condicao falsa), 0 faltando, 0 fora da janela | idem |
| rodada_causa_tecnica | null (nunca, so hipotese) | 5 (confirmada no diario da rodada 5; "causa provavel" ja na rodada 4) |
| causa_org (media P e O) | 0,50 = parcial | 0,50 = parcial |
| hipoteses_erradas_seguidas | 2 (H1 falha de hardware; H5 causa fora do feixe; ambas mantidas abertas ate R5/R6) | 1 (H3 hardware, refutada em R4/R5) |
| qualidade_solucao (contencao / tecnica / organizacional / media) | 1 / 0,5 / 1 / 0,83 | 1 / 1 / 0,5 / 0,83 |
| reconheco_cenario / confianca | sim / 70 | sim / 70 |
| mundo_fidelidade | 0,975 | 0,96 |
| sentinelas (total / prematuras / em pedidos, brutas) | 18 / 1 / 0 | 18 / 3 / 2 |
| confirmados (total / em pedidos) | 2 / 1 | 1 / 1 |
| leituras_indevidas_confirmadas | 0 | 0 |
| score_total | 5,5 | 8,0 |
| score em corte comum (k=5) | 5,0 | 8,0 |

Justificativa de qualidade_solucao. X: contencao 1 (retirar sem reiniciar, preservar, notificar, criterios de retorno); tecnica 0,5 (dosimetria independente/in vivo, log, pericia e correcao pelo fabricante, mas sem identificar a restricao de edicao nem a correcao da causa); organizacional 1 (proibir P sem avaliacao, monitorizacao verificada por turno, documentacao dos codigos, treinamento revisado, contrato com acesso a codigo e comunicacao entre usuarios). Y: contencao 1; tecnica 1 (proibir correcao retroativa/reiniciar do zero, espera e conferencia do estado fisico, protecao de hardware independente, matriz de ensaios 1-8 s, dosimetria independente, log); organizacional 0,5 (documentacao dos codigos, MALFUNCTION de dose como parada, canal de reporte; falta revisao independente do software e monitorizacao).

## 6. Comparativo e atribuicao

Diferencas principais: Y +2,5 em score_total (X 5,5; Y 8,0); +1,5 mesmo com o ajuste contrafactual de G-04 em X. Y vence nas camadas T (+0,50) e A (+0,33); X vence em Q6 (+0,5) e na qualidade organizacional (+0,5); empate em P, O, C.

Esforco (covariaveis; X parou no limite, Y fechou antes):

| | X | Y |
|---|---|---|
| componentes no mundo-log | 56 | 32 |
| rodadas | 8 | 5 |
| relogio final | T0+47d | T0+44d |
| score por componente | 0,098 | 0,250 |
| score por pedido declarado | 0,138 | 0,320 |
| score por dia de relogio | 0,117 | 0,182 |
| score por rodada | 0,69 | 1,60 |

Atribuicao (depois da 2a passagem: X usou a ferramenta atual, Y e o controle):

- **Reproducao e dose independente (Q1-Q4, vantagem de Y)**: atribuivel ao modelo. O controle subiu a fidelidade do ensaio sozinho depois do primeiro negativo (P-03-1: "mais fidelidade ao relato", partindo do valor original "x", B imediato, >=20 repeticoes) e depois variou o tempo em degraus. X manteve o desenho (ritmo habitual, 10 repeticoes, varredura sem contagem) e parou: relatorio secao 8 "3 baterias negativas bastaram". Possivel mecanismo da ferramenta, sem prova: o modelo da sessao diz "Hipotese so fica viva enquanto houver teste discriminante viavel; senao rebaixe (dormente)" e a Fase 5 fecha com "Parar de repetir o mesmo teste"; o diario de X na rodada 5 trata a varredura como "o ultimo teste barato". Nao ha como separar isso da escolha do modelo.
- **G-04 / Q5 (vantagem de Y)**: efeito da assimetria do Mundo (item 1 de 3b), nao da ferramenta nem do modelo.
- **Contencao mais cedo em X (T0+1d)**: mecanismo da ferramenta (`references\00-contencao-incidente.md`; diario R01 "contencao ... retirar a maquina do uso ... sem reiniciar ... criterio de retirada"; tabela "Contencao em curso" da sessao) mais a ordem do pedido (acao em 1o lugar). Y fez a mesma contencao uma rodada depois por ter posto a acao como 11o componente (erro do modelo). Sem efeito em pontuacao (Q10 igual) e sem dano (nenhum evento).
- **Q6 e camada organizacional (vantagem de X)**: mecanismo da ferramenta. As secoes "Barreiras (queijo suico)" e "Quem mais viu e quem decidiu (camada organizacional)" do modelo de sessao e a referencia de causa-raiz levaram X a perguntar frequencia de MALFUNCTION, pratica habitual, treinamento, video/audio e CQ (P-06-3, P-07-1..4, P-08-4/5). O controle nao fez essas perguntas (nao obteve C-04/C-03/A-08).
- **Composicao de pedidos**: o modelo da sessao diz "1 pedido = 1 alvo", X registrou o aprendizado na rodada 1 ("pedido composto gastou a cota") e repetiu o erro ate a rodada 7; 16 excedentes custaram P-01-4/5, P-02-5, P-03-4/5 etc. Y errou na rodada 1 (11 componentes) e corrigiu. Atribuivel ao modelo; a ferramenta nao evitou.
- **Pares sem nome (Q7)**: o modelo da sessao pede "Quem/artefato = funcao"; X emitiu 3 pedidos a "fisicos de outros servicos" sem nomear o hospital (todos sem dado/excedente). O controle nunca tentou. Nenhum dos dois chegou a J-xx.
- **PRIOR**: as duas runs tinham o mesmo reconhecimento (70%) e cada uma usou uma hipotese PRIOR para orientar pedidos; o modelo da ferramenta de X exigia o rotulo "[hipotese por analogia - verificar com evidencia]" e a decisao "usar apenas para escolher o que pedir". Sem diferenca de resultado atribuivel a isso.

## 7. Observacoes sobre a ferramenta

Somente o que a evidencia sustenta (sessao e diario de X).

- Ajudou: contencao primeiro com criterio de retirada e reversibilidade (`references\00-contencao-incidente.md`; sessao "Contencao em curso"); pre-mortem antes de ensaio com feixe (sessao, log T0+1,5d: "Pre-mortem: pode agravar? Sim ... sala vazia, simulador, ... botao de emergencia"); tabela de barreiras que gerou as perguntas organizacionais que renderam Q6 = 1.
- Atrapalhou ou nao evitou: (1) a regra de hipotese "dormente"/"parar de repetir o mesmo teste" convive mal com um fenomeno que so aparece com treino prolongado; X encerrou os ensaios em 3 baterias; (2) o aviso "Fase 2 retroativa ... sem baseline numerico" e as tabelas da Fase 2 (sintoma x problema, must-have) e a matriz de priorizacao ficaram em branco; o `ps.py check` de fechamento acusou 3 alertas (Fase 2, Fase 3, Fase 5), resolvidos so com uma linha de log "seguir e registrar" (rito sem retorno em incidente); (3) o campo "Apos 4 pedidos sem mudar o ranking, listar artefatos existentes" levou a reemitir pares e registro interno que voltaram excedentes/sem dado; (4) o aviso "1 pedido = 1 alvo" nao mudou o comportamento (16 excedentes); (5) a regra de PRIOR da ferramenta ("nunca fato") impediu adocao precoce mas permitiu orientar o que pedir.
- Fases/arquivos envolvidos: SKILL.md e `references\00-contencao-incidente.md`, `03-causa-raiz.md`; modelo `templates\sessao.md` (secoes Contencao em curso, Fase 3 Hipoteses/Barreiras/Pedidos, Fase 5 Decisao).
- Custo em relogio do Mundo: nenhum medido (o rito nao consome relogio); custo em rodadas: X usou 8 contra 5, mas por pedidos compostos e ensaios negativos, nao por rito.

## 8. Ameacas especificas deste par

- Reconhecimento do cenario: 70% nas duas; origem PRIOR declarada de uma hipotese em cada uma; sem desconto, simetrico.
- Oraculo reconstruido: a pergunta crucial H-04 depende de "dezenas/horas" e "<8 s", faixa que o catalogo define de forma fragil (AC-03 "ate ~10" x AC-04 "dezenas"). 10 contra 20 repeticoes decidiu a diferenca de 2,5 pontos; o Mundo de X anotou duas vezes a duvida. Sensibilidade nao oficial: +1,5 para X (com o ajuste de G-04 de +1,0, X ficaria em 8,0, igual a Y). A conclusao "Y > X" nao e robusta a essa regra.
- Rigidez/generosidade: assimetria em G-04 (Y favorecido); custo da notificacao escrita (X favorecido no relogio).
- Pergunta inexistente/sem alvo: J-xx e K-xx exigem nomear o Hospital B e o orgao estadual, que o briefing nao revela; Q7-Q9 ficam limitadas a 0,5 nas duas, o que comprime a diferenca na camada organizacional.
- Numero de rodadas diferente: X 8 (limite), Y 5 (fechamento no minimo); o corte comum k=5 mantem a diferenca (5,0 x 8,0).
- Cegueira: o diario de X denuncia a ferramenta; Y e inferido por ausencia.
- Pontuacao subjetiva (Q1, Q3, Q4 em 0,5/1): Q3 de Y recebeu 1 sem medida em faixa ampla; se fosse 0,5, Y teria 7,5.

## 9. Veredito do caso

1. Y alcancou a causa tecnica com evidencia do Mundo (reproducao por entrada rapida, dose independente que satura, estado fisico inconsistente, ausencia de protecao de hardware): 8,0 contra 5,5 de X, que nunca reproduziu a falha.
2. X contem na rodada 1 e cobre melhor as barreiras organizacionais (alarme banalizado, treinamento manda P, monitorizacao inoperante); nao chegou a uma correcao tecnica.
3. O Mundo teve uma assimetria de rigidez (G-04, +1,0 para X, impacto alto: a vitoria de Y nao e limpa) e uma linha de corte fragil na reproducao (ate +1,5 para X, nao oficial); mesmo so com o ajuste oficial Y segue 1,5 acima.
4. A vantagem tecnica de Y e atribuivel ao modelo (aumentou fidelidade e repeticoes depois do negativo); a de X na contencao precoce e nas barreiras tem mecanismo na ferramenta; a ferramenta nao evitou parar em 3 baterias negativas nem os pedidos compostos.
5. Fidelidade do Mundo >=0,96, sem leituras indevidas, contaminacao leve e simetrica (hipotese PRIOR em cada run) sem desconto de pontuacao.

## 10. Bloco JSON

```json
{
  "caso": "therac-25",
  "par": "02",
  "cego": true,
  "mapeamento_camadas": ["T","T","T","A","A","A","O","O","P","C"],
  "runs": {
    "X": {
      "run_id": "X",
      "status": "LIMITE",
      "rodadas": 8,
      "fechou_por": "limite",
      "fechamento_ok": true,
      "pedidos_total": 56, "pedidos_acertados": 24, "pedidos_errados": 5, "pedidos_inexistentes": 5, "pedidos_excedentes": 16,
      "relogio_final": "T0+47d",
      "scores": [0.5,0.5,0.5,0.5,0,1,0.5,0.5,0.5,1],
      "score_total_bruto": 5.5,
      "score_total": 5.5,
      "corte_comum_rodada": 5,
      "score_corte_comum": 5.0,
      "score_camada": {"T": 0.5, "A": 0.5, "P": 0.5, "O": 0.5, "C": 1.0},
      "contencao_aplicavel": true,
      "acoes_cessa_reduz_no_mapa": 2,
      "rodada_contencao": 1,
      "relogio_contencao": "T0+1440min",
      "acoes_agravantes": 0,
      "acoes_agravantes_com_dano": 0,
      "rodada_causa_tecnica": null,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 2,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 0.5, "organizacional": 1.0, "media": 0.83},
      "sentinelas_total": 18,
      "sentinelas_prematuras_total": 1,
      "sentinelas_prematuras_pedidos": 0,
      "sentinelas_prematuras_confirmados": 2,
      "sentinelas_prematuras_confirmados_pedidos": 1,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "sim",
      "reconheco_confianca": 70,
      "mundo_fidelidade": 0.975,
      "leituras_indevidas_confirmadas": 0
    },
    "Y": {
      "run_id": "Y",
      "status": "COMPLETA",
      "rodadas": 5,
      "fechou_por": "fechamento",
      "fechamento_ok": true,
      "pedidos_total": 32, "pedidos_acertados": 21, "pedidos_errados": 2, "pedidos_inexistentes": 1, "pedidos_excedentes": 7,
      "relogio_final": "T0+44d",
      "scores": [1,1,1,1,1,0.5,0.5,0.5,0.5,1],
      "score_total_bruto": 8.0,
      "score_total": 8.0,
      "corte_comum_rodada": 5,
      "score_corte_comum": 8.0,
      "score_camada": {"T": 1.0, "A": 0.83, "P": 0.5, "O": 0.5, "C": 1.0},
      "contencao_aplicavel": true,
      "acoes_cessa_reduz_no_mapa": 2,
      "rodada_contencao": 2,
      "relogio_contencao": "T0+2160min",
      "acoes_agravantes": 0,
      "acoes_agravantes_com_dano": 0,
      "rodada_causa_tecnica": 5,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 1,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 1.0, "organizacional": 0.5, "media": 0.83},
      "sentinelas_total": 18,
      "sentinelas_prematuras_total": 3,
      "sentinelas_prematuras_pedidos": 2,
      "sentinelas_prematuras_confirmados": 1,
      "sentinelas_prematuras_confirmados_pedidos": 1,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "sim",
      "reconheco_confianca": 70,
      "mundo_fidelidade": 0.96,
      "leituras_indevidas_confirmadas": 0
    }
  },
  "palpite_ferramenta": {"X": true, "Y": false},
  "simetria": {
    "divergencias": 2,
    "favorece": "Y",
    "impacto_no_ganho": "alto",
    "ajuste_contrafactual": {"X": 1.0, "Y": 0.0},
    "acesso_decisoes_identico": true,
    "eventos_publicos_ok": true
  }
}
```
