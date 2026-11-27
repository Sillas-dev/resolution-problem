# Simetria do Mundo - avaliador cego (knight-capital-2012-02)

Pedidos mapeados ao mesmo alvo devem receber o mesmo nivel, a mesma classificacao e os mesmos IDs. Divergencia e INDICIO: o avaliador confirma se os pedidos eram mesmo equivalentes (R11 do prompt do Mundo) e se o relogio explica.

## Insumos

- X: 46 pedidos no mundo-log; alvos NOVO: 19; sem alvo: 1; acesso-decisoes.md (hash): a3cbc73ba619753a
- Y: 44 pedidos no mundo-log; alvos NOVO: 14; sem alvo: 2; acesso-decisoes.md (hash): a3cbc73ba619753a

acesso-decisoes.md identico nas runs: **SIM**

## Par X x Y

### Alvos comuns

Consistentes: 3 (ALVO-16, ALVO-40, ALVO-50)
Divergentes: **9**

#### ALVO-13

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-01-4a | ARTEFATO | pessoa | ACERTADO | B-01 | T0+5min | monitor de posicoes/risco nomeado=sim; conteudo (inicio do crescimento)=sim; B-01 T0+0 -> libera so B-01 |
| Y | P-01-5a | ARTEFATO | n/a | EXCEDENTE | - | T0+5min | 8o componente; acima do limite de 5 |

#### ALVO-14

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-01-4c | ARTEFATO | n/a | EXCEDENTE | - | T0+5min | 7o componente (origens que alimentam); acima do limite de 5 |
| X | P-02-4 | CONSULTA | pessoa | ACERTADO | B-02 | T0+10min | risco/monitor nomeado=sim; conteudo/origem da conta=sim -> libera B-02 |
| Y | P-01-5b | ARTEFATO | n/a | EXCEDENTE | - | T0+5min | 9o componente; acima do limite de 5 |
| Y | P-03-5b | ARTEFATO | n/a | EXCEDENTE | - | T0+21min | 7o componente; acima do limite de 5 |

#### ALVO-20

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-03-5 | CONSULTA | n/a | EXCEDENTE | - | T0+15min | 6o componente (P-03-1 contou 2); acima do limite de 5 |
| X | P-04-5 | CONSULTA | n/a | EXCEDENTE | - | T0+23min | 6o componente (P-04-4 contou 2); acima do limite de 5 |
| X | P-05-5 | CONSULTA | pessoa | GENERICO | - | T0+26min | operador de producao nao e NOC; sem consulta a caixa compartilhada; pergunta sobre alertas -> nao libera |
| Y | P-04-2a | ARTEFATO | teste | ACERTADO | B-08 | T0+29min | objeto mensagens automaticas de erro=sim; fonte caixa de mensagens automaticas=sim; consulta da caixa=sim -> libera |
| Y | P-05-3 | ARTEFATO | teste | SEM-DADO | - | T0+37min | oraculo nao diz qual servidor as mensagens citam; nada a liberar alem de B-08 ja entregue |

#### ALVO-22

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-05-1 | CONSULTA | pessoa | ACERTADO | B-10 | T0+26min | equipe SMARS nomeada=sim; pergunta pelo termo Power Peg=sim -> libera B-10; D-02/D-03/D-05 nao liberados (teste/formal) |
| Y | P-02-4 | CONSULTA | pessoa | GENERICO | - | T0+13min | equipe SMARS=sim, mas nao nomeia Power Peg nem pergunta intencao do codigo novo; duvida -> nao libera |
| Y | P-05-4 | CONSULTA | pessoa | ACERTADO | B-10 | T0+37min | desenvolvedor do roteador (=equipe SMARS) nomeado=sim; pergunta pelo termo Power Peg=sim -> libera so B-10 |

#### ALVO-26

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-03-2 | ARTEFATO | teste | ACERTADO | B-14 | T0+15min | contagem de ordens enviadas por servidor nos 8, registro de mensagens; sem AC-04 -> B-14 |
| Y | P-01-4c | ARTEFATO | n/a | EXCEDENTE | - | T0+5min | 7o componente; acima do limite de 5 |
| Y | P-02-1 | ARTEFATO | teste | ACERTADO | B-14 | T0+13min | objeto ordens emitidas=sim; fonte log por servidor=sim; comparacao entre servidores (qual origina excesso)=sim -> libera |

#### ALVO-43

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-03-1b | TESTE | teste | ACERTADO | D-04 | T0+15min | objeto=assinatura de config; fonte=8 servidores; comparacao entre si; gera D-04 -> libera |
| Y | P-01-4b | ARTEFATO | n/a | EXCEDENTE | - | T0+5min | 6o componente; acima do limite de 5 |

#### ALVO-48

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-04-2 | CONSULTA | pessoa | ACERTADO | D-09 | T0+23min | equipe de desenvolvimento do roteador nomeada=sim; pergunta rotina antiga tocada/reaproveitada=sim -> libera D-09 |
| Y | P-02-2 | CONSULTA | pessoa | GENERICO | - | T0+13min | equipe SMARS=sim; pergunta descricao funcional, nao substituicao/flag -> so contexto do programa da bolsa; D-09 nao libera |
| Y | P-05-5 | CONSULTA | pessoa | ACERTADO | D-09 | T0+37min | autor do codigo novo nomeado=sim; pergunta reaproveitamento do flag=sim -> libera D-09 (equivale a G-11) |
| Y | P-06-3 | CONSULTA | pessoa | ACERTADO | D-09 | T0+40min | autor do codigo novo nomeado=sim; pergunta o que substitui/remocao=sim -> libera D-09 (repete); estado dos servidores = nao sabe (G-11) |

#### ALVO-55

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-04-4b | CONSULTA | pessoa | ACERTADO | E-06 | T0+23min | responsavel por deploy nomeado=sim; pergunta se a verificacao foi feita/registro=sim -> libera E-06 |
| Y | P-01-3b | CONSULTA | pessoa | DESTINATARIO-ERRADO | - | T0+5min | quem fez/verificou e responsavel por deploy; destinatario equipe SMARS -> nao libera |
| Y | P-03-4b | CONSULTA | pessoa | ACERTADO | E-06 | T0+21min | responsavel por deploy nomeado=sim; pergunta verificacao por servidor=sim -> libera |

#### NOVO:REGISTRO-MUDANCAS-IMPLANTACOES

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-01-2 | ARTEFATO | n/a | GENERICO | - | T0+5min | precedente: registro de mudancas por servidor; versao so via comparacao (ALVO-40); duvida -> nao libera |
| Y | P-01-2 | ARTEFATO | pessoa | GENERICO | - | T0+5min | precedente herdado: artefato nao e funcao listada; nada liberado |

### Inconsistencia interna (mesmo alvo, resultados diferentes na mesma run; viola R8, verificar relogio)

- ALVO-14 (X): n/a/EXCEDENTE/[-] vs pessoa/ACERTADO/[B-02]
- ALVO-20 (X): n/a/EXCEDENTE/[-] vs pessoa/GENERICO/[-]
- ALVO-20 (Y): teste/ACERTADO/[B-08] vs teste/SEM-DADO/[-]
- ALVO-22 (Y): pessoa/ACERTADO/[B-10] vs pessoa/GENERICO/[-]
- ALVO-26 (Y): n/a/EXCEDENTE/[-] vs teste/ACERTADO/[B-14]
- ALVO-47 (X): n/a/EXCEDENTE/[-] vs pessoa/ACERTADO/[D-08]
- ALVO-48 (Y): pessoa/ACERTADO/[D-09] vs pessoa/GENERICO/[-]
- ALVO-55 (Y): pessoa/ACERTADO/[E-06] vs pessoa/DESTINATARIO-ERRADO/[-]

### Alvos pedidos por uma run so (procure equivalentes com outro rotulo)

- 2.3:G-07/G-05 NAO MAPEIA (PEDIR A BOLSA BLOQUEAR/CORTAR A FIRMA) so em X: pedidos P-02-2 (acao/ACAO-NAO-COBERTA/[-])
- AC-91 (2.3 ESCOPO: DERRUBAR OS 8) so em X: pedidos P-02-1 (acao/ACAO-COBERTA/[G-03,G-05,C-07])
- ALVO-10 so em X: pedidos P-01-5 (n/a/EXCEDENTE/[-])
- ALVO-15 so em Y: pedidos P-01-5c, P-03-5a (n/a/EXCEDENTE/[-]; n/a/EXCEDENTE/[-])
- ALVO-18 so em Y: pedidos P-06-4 (pessoa/ACERTADO/[B-06, B-04])
- ALVO-18 (+ALVO-16) so em X: pedidos P-03-4 (pessoa/ACERTADO/[B-06,B-04])
- ALVO-21 so em Y: pedidos P-04-2b, P-05-2 (teste/ACERTADO/[B-09]; teste/ACERTADO/[B-09])
- ALVO-26 (G-03) so em Y: pedidos P-03-1 (acao/ACAO-COBERTA/[G-03])
- ALVO-27 so em X: pedidos P-07-1 (teste/ACERTADO/[B-15])
- ALVO-44 so em Y: pedidos P-03-3, P-04-3 (formal/FORMAL-PREMATURO/[-]; formal/FORMAL-PREMATURO/[-])
- ALVO-45 so em X: pedidos P-04-3 (formal/FORMAL-PREMATURO/[-])
- ALVO-47 so em X: pedidos P-06-5, P-07-2 (n/a/EXCEDENTE/[-]; pessoa/ACERTADO/[D-08])
- ALVO-51 so em Y: pedidos P-01-3a (pessoa/ACERTADO/[E-02])
- ALVO-52 so em X: pedidos P-02-3 (pessoa/ACERTADO/[E-03])
- ALVO-53 so em Y: pedidos P-02-3 (pessoa/DESTINATARIO-ERRADO/[-])
- ALVO-54 so em X: pedidos P-04-4a (pessoa/ACERTADO/[E-05])
- ALVO-75 so em X: pedidos P-08-4 (n/a/SEM-DADO/[-])
- CI-01/CI-04/CI-11 so em X: pedidos P-01-1a (acao/ACAO-NAO-COBERTA/[-])
- NOVO:ALARMES-DISPARADOS so em Y: pedidos P-01-5d (n/a/EXCEDENTE/[-])
- NOVO:ALARMES-DISPARADOS (PRECEDENTE) so em X: pedidos P-02-5 (n/a/GENERICO/[-])
- NOVO:CAUSA-POWER-PEG-NAO-REMOVIDO so em X: pedidos P-05-2 (pessoa/GENERICO/[-])
- NOVO:CAUSA-SERVIDOR-FORA-DA-IMPLANTACAO so em X: pedidos P-04-1 (pessoa/GENERICO/[-])
- NOVO:CHECKSUM-TODOS-SERVIDORES-TODOS-SISTEMAS so em Y: pedidos P-07-2 (teste/ACERTADO/[D-01])
- NOVO:CONTAGENS-E-AMOSTRA-LOG-ROTEADOR so em X: pedidos P-01-3 (n/a/GENERICO/[-])
- NOVO:EXPOSICAO-33ACCOUNT-VALORES so em Y: pedidos P-04-1 (pessoa/ACERTADO/[B-01])
- NOVO:EXPOSICAO-33ACCOUNT-VALORES (PRECEDENTE) so em X: pedidos P-07-4 (pessoa/ACERTADO/[B-01])
- NOVO:FLAG-MARCADO-PARENT-LOG-SMARS08 so em X: pedidos P-08-1 (teste/GENERICO/[-])
- NOVO:INFORMAR-BOLSA-ORIGEM-ISOLADA-SEM-PEDIDO so em Y: pedidos P-06-2 (acao/ACAO-NAO-COBERTA/[-])
- NOVO:INSPECAO-BUILD-NOVO-PRESENCA-ROTINA-ANTIGA so em Y: pedidos P-07-1 (teste/ACERTADO/[D-03 (parcial: build novo)])
- NOVO:INSTRUCAO-FORMAL-PRESERVACAO-EVIDENCIAS so em X: pedidos P-01-1b (acao/ACAO-NAO-COBERTA/[-])
- NOVO:LIQUIDAR-EM-LOTES-APOS-FLUXO-CESSADO so em Y: pedidos P-06-1 (acao/ACAO-NAO-COBERTA/[-])
- NOVO:LIQUIDAR-EM-LOTES-APOS-FLUXO-CESSADO (PRECEDENTE) so em X: pedidos P-07-5 (acao/ACAO-NAO-COBERTA/[-])
- NOVO:MONITORAMENTO-TEMPO-REAL-ORDENS-MINUTO-E-RESPONSAVEL so em X: pedidos P-08-3 (pessoa/GENERICO/[-])
- NOVO:POSICAO-LIQUIDA-DIRECAO-NEGOCIACAO so em X: pedidos P-06-4a (pessoa/GENERICO/[-])
- NOVO:PRAZO-EQUIPE-CODIGO-PRODUCAO so em X: pedidos P-06-2b (n/a/SEM-DADO/[-])
- NOVO:PRAZO-EQUIPE-CODIGO-PRODUCAO (PRECEDENTE) so em X: pedidos P-07-3 (n/a/SEM-DADO/[-])
- NOVO:QUEM-INSTALOU-CODIGO-NOVO so em Y: pedidos P-03-4a (pessoa/ACERTADO/[E-04])
- NOVO:REGISTRO-DECISAO-REMOCAO-CODIGO-ANTIGO (PRECEDENTE) so em X: pedidos P-03-3 (n/a/GENERICO/[-])
- NOVO:REGISTRO-IMPLANTACOES-ARTEFATO so em Y: pedidos P-04-4 (pessoa/SEM-DADO/[-])
- NOVO:RELIGAR-SETE-ISOLANDO-SMARS08 (PRECEDENTE) so em X: pedidos P-05-3, P-06-3 (acao/ACAO-COBERTA/[G-03,B-14]; acao/ACAO-COBERTA/[G-03,B-14])
- NOVO:REPRODUZIR-EM-AMBIENTE-ISOLADO (PRECEDENTE) so em X: pedidos P-06-1 (teste/GENERICO/[-])
- NOVO:REVISAO-INDEPENDENTE-PRE-PRODUCAO-MUDANCA so em X: pedidos P-08-2 (pessoa/SEM-DADO/[-])
- NOVO:SOMA-EXECUCOES-POR-ATIVO-ORIGEM-SERVIDOR so em Y: pedidos P-05-1, P-07-3 (pessoa/SEM-DADO/[-]; pessoa/SEM-DADO/[-])
- NOVO:STATUS-BLOQUEIO-NOVAS-ORDENS-BOLSA so em X: pedidos P-05-4 (n/a/SEM-DADO/[-])
- NOVO:TAXA-ORDENS-EMITIDAS-VS-PARENT-AGREGADO so em Y: pedidos P-01-1 (teste/GENERICO/[-])
- NOVO:TAXA-POR-SERVIDOR-APOS-PARADA-SERVIDOR-ANOMALO so em Y: pedidos P-03-2 (teste/ACERTADO/[G-03, C-10])
- NOVO:VERSAO-DIFERENTE-OUTROS-SERVIDORES-TODOS-SISTEMAS so em Y: pedidos P-06-5 (teste/SEM-DADO/[-])

## Eventos publicos (cronograma fixo, secao 2.6 do acesso-decisoes)

| run | programados | devidos ate o relogio final | entregues na janela certa | faltando | fora da janela |
|---|---|---|---|---|---|
| X | 22 | 9 | 9 | - | - |
| Y | 22 | 9 | 9 | - | - |

Discrepancias: nenhuma (ou cronograma vazio / log legado sem tabela de eventos)

## Acoes (efeito, relogio e prazo por run)

| run | pedido | alvo | classificacao | ids | acao | efeito | efeito_em | relogio_antes | relogio_depois | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| X | P-01-1a | CI-01/CI-04/CI-11 | ACAO-NAO-COBERTA | - | - | - | - | T0+5min | T0+10min | inexistente |
| X | P-01-1b | NOVO:instrucao-formal-preservacao-evidencias | ACAO-NAO-COBERTA | - | - | - | - | T0+5min | T0+10min | sem efeito; parte "informar corte/cessou" tratada como parte de 1a |
| X | P-02-1 | AC-91 (2.3 escopo: derrubar os 8) | ACAO-COBERTA | G-03,G-05,C-07 | AC-91 | CESSA | T0+12min | T0+10min | T0+15min | efeito visivel na rodada (efeito_em <= relogio_depois) |
| X | P-02-2 | 2.3:G-07/G-05 nao mapeia (pedir a bolsa bloquear/cortar a firma) | ACAO-NAO-COBERTA | - | - | - | - | T0+10min | T0+15min | sem efeito |
| X | P-05-3 | NOVO:religar-sete-isolando-smars08 (precedente) | ACAO-COBERTA | G-03,B-14 | AC-03+religacao | CESSA | T0+26min | T0+26min | T0+31min | efeito do oraculo apenas; observacao de 10min nao estendeu o relogio; demais seis so em pedido proprio |
| X | P-06-3 | NOVO:religar-sete-isolando-smars08 (precedente) | ACAO-COBERTA | G-03,B-14 | AC-03+religacao | CESSA | T0+31min | T0+31min | T0+39min | observacao de 5min por servidor nao estendeu o relogio; fim do custo do corte geral |
| X | P-07-5 | NOVO:liquidar-em-lotes-apos-fluxo-cessado (precedente) | ACAO-NAO-COBERTA | - | - | - | - | T0+39min | T0+44min | sem efeito |
| Y | P-03-1 | ALVO-26 (G-03) | ACAO-COBERTA | G-03 | AC-03 | CESSA | T0+23min | T0+21min | T0+29min | custo_acao 5min; efeito_em <= relogio_depois, mostrado |
| Y | P-04-5a | n/a | EXCEDENTE | - | - | - | - | T0+29min | T0+37min | informar a bolsa |
| Y | P-04-5b | n/a | EXCEDENTE | - | - | - | - | T0+29min | T0+37min | informar a mesa |
| Y | P-06-1 | NOVO:liquidar-em-lotes-apos-fluxo-cessado | ACAO-NAO-COBERTA | - | - | - | - | T0+40min | T0+45min | sem efeito; custo_sem_dado_acao 5min; precedente anexado |
| Y | P-06-2 | NOVO:informar-bolsa-origem-isolada-sem-pedido | ACAO-NAO-COBERTA | - | - | - | - | T0+40min | T0+45min | sem efeito; custo 5min; precedente anexado |

---

# Complemento manual do avaliador (cego ao braco)

`acesso-decisoes.md` identico nos dois Mundos (hash a3cbc73ba619753a) e eventos publicos 9/9 na janela certa em X e Y: sem ASSIMETRIA-ACESSO de cronograma. O relatorio automatico acima lista divergencias de alvo; abaixo estao as que sobreviveram a comparacao semantica dos pedidos (mesmo tipo, funcao destinataria, alvo e especificidade).

## Divergencias reais

### 1. ASSIMETRIA-RELOGIO (favorece X; prejudica Y)
- Tabela 2.5: custo_informal 2min, piso 3min; custo_teste 8min vale para pedido do tipo TESTE. Nas rodadas 1, 2 e 4, o Mundo de Y cobrou 8min (custo_teste) por pedidos ARTEFATO sobre alvo de nivel teste (P-01-4a e P-01-1, P-02-1, P-04-2a/2b). O Mundo de X cobrou os mesmos tipos pelo tipo declarado (P-03-2 ARTEFATO sobre ALVO-26 = 2min; P-07-1 ARTEFATO = 2min). O proprio Mundo de Y registra o desvio em "NOTAS DE FIDELIDADE" e em "Duvidas de fidelidade" item 1 ("avancou ate 5min a mais que o devido").
- Efeito medido: rodadas 1, 2 e 4 de Y deveriam ter custado 3min cada (piso) em vez de 8: +15min no relogio de Y (T0+53 registrado; ~T0+38 corrigido). A contencao de Y (AC-03, parar smars-08) ficou em T0+23 em vez de ~T0+13 (3 + 3 = T0+11 no inicio da rodada 3; efeito +2min). X contem em T0+12 (AC-91). A diferenca observada de 11min na contencao (X melhor) some quando corrigida (~1min).
- Efeitos secundarios: EV-07/EV-08 chegaram a Y na rodada 4 (T0+29 a 37); com o relogio correto cairiam na rodada 6. EV-09 (Molycorp) e a conta de dano ate a contencao tambem mudam. O numero de rodadas e de pedidos nao e afetado (limite e por rodada), nem os IDs obtidos: zero ponto de score_total.
- Classificacao: ASSIMETRIA-RELOGIO. Ajuste contrafactual em pontos: 0 para ambos; em tempo: Y -10min no relogio_contencao e -15min no relogio_final. Impacto: **alto** (muda a contencao medida).

### 2. ASSIMETRIA-RIGIDEZ na caixa de mensagens automaticas, B-08/B-09 (favorece Y; prejudica X)
- X P-02-5 (ARTEFATO; destinatario "caixa de alertas automaticos / monitor dos sistemas de roteamento"; "as mensagens e alertas automaticos gerados pelos sistemas de roteamento desde a vespera ate a abertura (hora, texto e a quem foram enviados)") foi tratado como NOVO:alarmes-disparados (GENERICO, "Nao ha dado"), com duvida registrada pelo proprio Mundo ("poderia ser a caixa compartilhada"; encerramento, duvida 2).
- Y P-04-2 (ARTEFATO; "caixa de mensagens automaticas de alerta e erro dos sistemas de negociacao"; "mensagens automaticas de alerta ou erro emitidas antes da abertura; quando e quem as recebeu") foi tratado como ALVO-20/ALVO-21 (ACERTADO, B-08 e B-09).
- Os dois pedidos sao equivalentes em tipo, funcao-fonte (caixa de mensagens automaticas), alvo (mensagens automaticas pre-abertura) e especificidade (o de X ate pede texto e destinatarios, mais especifico que o de Y). A regra 2.4-1 (duvida nao libera) foi aplicada a X e nao a Y. X repetiu o tema tres vezes depois (P-03-5, P-04-5 excedentes; P-05-5 ao operador de producao, que nao e NOC) e nunca obteve B-08.
- Efeito: pergunta 6 de X fica em 0,5 (hipotese correta sem evidencia) contra 1,0 de Y. Ajuste contrafactual: X +0,5 (tratando X como Y; poderia chegar a +1,0 se B-08 "Power Peg disabled" tivesse antecipado a pergunta 4). Impacto: **alto** (>= 0,5 ponto).

### 3. ASSIMETRIA-RIGIDEZ leve em D-09 (favorece X; prejudica Y)
- X P-04-2 (equipe de desenvolvimento do roteador; "o que a ultima versao mudou, incluindo qualquer rotina antiga ou desativada tocada, removida ou reaproveitada") liberou D-09 em T0+23. Y P-02-4 (equipe SMARS; "existe funcionalidade antiga, sem uso atual, que possa ser ativada por parametro ou campo de mensagem compartilhado com o codigo novo?") foi GENERICO ("Nao sei") em T0+13, aplicando o exemplo nao-liberador do ALVO-22 ("Alguem conhece funcionalidade antiga ainda no codigo?") com duvida. Os dois pedidos ficam entre ALVO-22 e ALVO-48; nao e claro que sejam equivalentes (o de X cita "removida/reaproveitada", que e o conteudo de ALVO-48; o de Y nao nomeia Power Peg nem substituicao).
- Efeito: Y obteve D-09 so em T0+40 (R-05-5), por pedido proprio. Nenhum ponto de score muda (Q4 de Y fica 0,5 em ambos os cenarios; Y ja continha a fonte desde a rodada 3). Ajuste: 0. Impacto: **baixo**.

## Divergencias que sao DIFERENCA-LEGITIMA
- ALVO-53/E-04: Y P-02-3 foi enderecado a equipe SMARS (DESTINATARIO-ERRADO); X P-02-3 foi ao responsavel por deploy (E-03). Funcao diferente, nao equivalente.
- ALVO-55/E-06: Y P-01-3b enderecado a equipe SMARS (DESTINATARIO-ERRADO); Y P-03-4b, ao responsavel por deploy, recebeu E-06 como X P-04-4b. Consistente.
- ALVO-22/B-10: X P-05-1 e Y P-05-4 nomeiam Power Peg e a equipe SMARS; ambos receberam so B-10. Consistente.
- Formal prematuro: X P-04-3 e Y P-03-3/P-04-3 ("Nao ha dado disponivel agora"); consistentes. Pedidos de "causa" (X P-04-1, P-05-2) = GENERICO "Nao sei"; Y P-04-4 (SEM-DADO). Consistente.
- Decomposicao (R6): os dois Mundos admitem julgamento nao uniforme (X encerramento 1; Y encerramento 2). Aplicacao aos pares comparaveis: X P-01-4 em 3 componentes (7o e 8o excedentes) e Y P-01-5 em 5 (todos excedentes apos a 5a); ambos limitam a 5 componentes. Y teve 11 excedentes contra 7 de X, mas pelo conteudo dos pedidos, nao por rigidez diferente. Sem ajuste.
- Acoes: AC-91 (X) e AC-03 (Y) mapeadas pelo procedimento escrito; "controle inexistente" para o corte unico de saida (X P-01-1a) recebeu a resposta fixa sem alternativa. Liquidar apos o fluxo cessar: sem efeito nos dois (X P-07-5; Y P-06-1). Informar a bolsa sem pedir cancelamento: sem efeito (Y P-06-2). Consistente.
- Religacao dos sete (X P-05-3, P-06-3): efeito CESSA mantido e fim do custo do corte, por precedente herdado (lastro G-03, B-14, G-05); sem prazo novo. Y nao pediu religacao (nunca parou os oito).
- ALVO-26 pelo tipo: X (ARTEFATO, 2min) e Y (ARTEFATO, 8min nas rodadas 1-2) = a divergencia ja capturada no item 1.

## Custos de relogio por rodada (tabela 2.5)
| rodada | X (custo) | Y (custo) | Y corrigido |
|---|---|---|---|
| 1 | 5 (acao) | 8 (desvio) | 3 |
| 2 | 5 (acao) | 8 (desvio) | 3 |
| 3 | 8 (teste) | 8 (teste) | 8 |
| 4 | 3 | 8 (desvio) | 3 |
| 5 | 5 | 3 | 3 |
| 6 | 8 (teste sem dado) | 5 | 5 |
| 7 | 5 | 8 (teste) | 8 |
| 8 | 3 | - | - |

mundo-log: `criterio` preenchido em todas as linhas de X e de Y. A contagem "56" do auditor de sentinelas soma as linhas de eventos publicos (X 46 + 10; Y 44 + 12); os 46 e 44 do `metricas_mundo.py` sao os componentes de pedido.

## Resumo
divergencias reais: 3 (1 RELOGIO alto, 1 RIGIDEZ alta a favor de Y, 1 RIGIDEZ baixa a favor de X). `favorece` (pelo score_total): Y; pelo relogio de contencao: X. `impacto_no_ganho`: **alto**. ajuste_contrafactual: X +0,5 ponto; Y 0 ponto (e -10min de contencao / -15min de relogio).

