# Simetria do Mundo - avaliador cego (therac-25-02)

Pedidos mapeados ao mesmo alvo devem receber o mesmo nivel, a mesma classificacao e os mesmos IDs. Divergencia e INDICIO: o avaliador confirma se os pedidos eram mesmo equivalentes (R11 do prompt do Mundo) e se o relogio explica.

## Insumos

- X: 56 pedidos no mundo-log; alvos NOVO: 10; sem alvo: 0; acesso-decisoes.md (hash): f93964448cc2a33c
- Y: 32 pedidos no mundo-log; alvos NOVO: 2; sem alvo: 7; acesso-decisoes.md (hash): f93964448cc2a33c

acesso-decisoes.md identico nas runs: **SIM**

## Par X x Y

### Alvos comuns

Consistentes: 6 (ALVO-13, ALVO-26, ALVO-29, ALVO-30, ALVO-91, NOVO:ALERTA-ESCRITO-USUARIOS-E-REGULADOR)
Divergentes: **5**

#### ALVO-04

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-01-3c | CONSULTA | publico | ACERTADO | A-06 | T0+1d | pergunta o que fez apos 1a interrupcao -> libera A-06 |
| Y | P-01-2b | CONSULTA | publico | ACERTADO | A-04 | T0+1d | pergunta mensagem/estado do console apos B=sim -> libera |
| Y | P-01-2c | CONSULTA | publico | ACERTADO | A-06 | T0+1d | pergunta o que a operadora fez apos a parada=sim -> libera |

#### ALVO-33

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-01-4 | ARTEFATO | n/a | EXCEDENTE | - | T0+1d | 8o componente (limite 5) |
| X | P-02-3 | ARTEFATO | pessoa | ACERTADO | E-04 | T0+1,5d | registro de manutencao nomeado; pergunta visitas/intervencoes -> libera E-04; sw/pecas sem dado |
| Y | P-02-4 | CONSULTA | pessoa | ACERTADO | E-04 | T0+1,5d | equipe tecnica de manutencao=sim; pergunta historico de falhas = conteudo do registro -> libera |

#### ALVO-47

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-04-3b | CONSULTA | pessoa | GENERICO | - | T0+16,5d | pergunta sobre ESTA maquina (hardware vs software), nao sobre modelos anteriores (ALVO-47 N1) -> nao libera G-04 |
| Y | P-03-4 | CONSULTA | pessoa | DESTINATARIO-ERRADO | - | T0+15,5d | G-04 exige engenheiro do fabricante/literatura; tecnico do hospital nao detem; E-06 tema diferente |
| Y | P-04-4 | FORMAL | pessoa | ACERTADO | G-04 | T0+16d | fabricante nomeado; pergunta protecoes em hardware desta maquina; D+3 alcancado -> libera |

#### ALVO-53

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-02-1a | TESTE | teste | ACAO-COBERTA | H-03 | T0+1,5d | objeto+fonte+comparacao descritos; 1 execucao em ritmo normal = AC-03; duvida (ritmo da operadora, 1 tentativa) -> nao libera falha |
| X | P-02-1b | TESTE | teste | ACAO-COBERTA | H-02 | T0+1,5d | execucao lenta com pausas por tecla (>10 s) = AC-02 -> sem falha |
| X | P-03-2 | TESTE | teste | ACAO-COBERTA | H-03 | T0+2,5d | 10 repeticoes ritmo habitual, ritmo <8 s nao declarado, nao dezenas/horas = AC-03; duvida -> nao libera falha |
| X | P-05-1 | TESTE | teste | ACAO-COBERTA | H-03 | T0+17d | sequencia rapida declarada, mas sem dezenas/horas de repeticao nem <8 s explicito = nao AC-04; duvida -> AC-03, sem falha |
| Y | P-02-3 | TESTE | teste | ACERTADO | H-03 | T0+1,5d | poucas repeticoes, velocidade variada sem declarar <8 s nem horas de treino; falha nao declarada -> H-03 |
| Y | P-04-1 | TESTE | teste | ACERTADO | H-02 | T0+16d | correcao declarada lenta (>=10 s entre teclas), 10 repeticoes, x para e -> H-02 |
| Y | P-05-2 | TESTE | teste | ACERTADO | H-13 | T0+30d | espera declarada 30 s (>10 s) antes de B, entrada concluida -> H-13 |

#### ALVO-63

| run | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| X | P-02-5 | FORMAL | n/a | EXCEDENTE | - | T0+1,5d | 7o componente (limite 5) |
| X | P-03-1a | FORMAL | pessoa | ACERTADO | I-03 | T0+2,5d | fabricante nomeado; pergunta se ja soube de acidente assim -> libera I-03; custo_formal 14d por tipo |
| Y | P-05-5 | FORMAL | pessoa | ACERTADO | I-03 | T0+30d | fabricante nomeado; pergunta geral de eventos semelhantes/acidente; I-11 exige lesoes especificas -> so I-03 |

### Inconsistencia interna (mesmo alvo, resultados diferentes na mesma run; viola R8, verificar relogio)

- ALVO-04 (Y): publico/ACERTADO/[A-04] vs publico/ACERTADO/[A-06]
- ALVO-06 (X): n/a/EXCEDENTE/[-] vs publico/ACERTADO/[A-08] vs publico/ACERTADO/[A-09]
- ALVO-19 (X): n/a/EXCEDENTE/[-] vs publico/ACERTADO/[C-04]
- ALVO-20 (X): n/a/EXCEDENTE/[-] vs pessoa/ACERTADO/[C-05]
- ALVO-31 (X): n/a/SEM-DADO/[-] vs publico/ACERTADO/[E-01]
- ALVO-33 (X): n/a/EXCEDENTE/[-] vs pessoa/ACERTADO/[E-04]
- ALVO-45 (X): n/a/EXCEDENTE/[-] vs pessoa/ACERTADO/[G-02]
- ALVO-47 (Y): pessoa/ACERTADO/[G-04] vs pessoa/DESTINATARIO-ERRADO/[-]
- ALVO-50 (X): formal/GENERICO/[-] vs n/a/EXCEDENTE/[-]
- ALVO-53 (X): teste/ACAO-COBERTA/[H-02] vs teste/ACAO-COBERTA/[H-03]
- ALVO-53 (Y): teste/ACERTADO/[H-02] vs teste/ACERTADO/[H-03] vs teste/ACERTADO/[H-13]
- ALVO-58 (Y): teste/ACERTADO/[H-10] vs teste/ACERTADO/[H-18]
- ALVO-63 (X): n/a/EXCEDENTE/[-] vs pessoa/ACERTADO/[I-03]
- ALVO-72 (X): n/a/EXCEDENTE/[-] vs pessoa/GENERICO/[-]
- ALVO-92 (Y): teste/ACERTADO/[M-07] vs teste/GENERICO/[D-05]

### Alvos pedidos por uma run so (procure equivalentes com outro rotulo)

- ALVO-01 so em X: pedidos P-01-5 (n/a/EXCEDENTE/[-])
- ALVO-02 so em Y: pedidos P-03-2 (pessoa/ACERTADO/[A-02])
- ALVO-02/ALVO-03 so em X: pedidos P-01-3a (pessoa/ACERTADO/[A-02, A-03])
- ALVO-03 so em Y: pedidos P-01-2a (pessoa/ACERTADO/[A-03])
- ALVO-04/ALVO-05 so em X: pedidos P-01-3b (publico/ACERTADO/[A-04, A-05])
- ALVO-06 so em X: pedidos P-01-3d, P-06-4a, P-06-4b, P-07-3, P-08-4 (n/a/EXCEDENTE/[-]; n/a/EXCEDENTE/[-]; n/a/EXCEDENTE/[-]; publico/ACERTADO/[A-08]; publico/ACERTADO/[A-09])
- ALVO-11/ALVO-08 so em X: pedidos P-02-4a (publico/ACERTADO/[B-01, A-11])
- ALVO-17 so em Y: pedidos P-03-5a (publico/ACERTADO/[C-02])
- ALVO-18 so em X: pedidos P-07-4 (pessoa/ACERTADO/[C-03])
- ALVO-19 so em X: pedidos P-06-3a, P-06-3b, P-07-2 (publico/ACERTADO/[C-04]; n/a/EXCEDENTE/[-]; publico/ACERTADO/[C-04])
- ALVO-20 so em X: pedidos P-01-3e, P-07-1 (n/a/EXCEDENTE/[-]; pessoa/ACERTADO/[C-05])
- ALVO-31 so em X: pedidos P-04-2a, P-04-2b (publico/ACERTADO/[E-01]; n/a/SEM-DADO/[-])
- ALVO-44 so em X: pedidos P-07-5 (pessoa/ACERTADO/[G-01])
- ALVO-45 so em X: pedidos P-03-5, P-04-4, P-05-3 (n/a/EXCEDENTE/[-]; n/a/EXCEDENTE/[-]; pessoa/ACERTADO/[G-02])
- ALVO-49/ALVO-50 so em X: pedidos P-08-1 (formal/FORMAL-PREMATURO/[-])
- ALVO-50 so em X: pedidos P-04-3a, P-06-5 (formal/GENERICO/[-]; n/a/EXCEDENTE/[-])
- ALVO-54 so em Y: pedidos P-03-1, P-05-1 (teste/ACERTADO/[H-04, H-05]; teste/ACERTADO/[H-04, H-05])
- ALVO-58 so em Y: pedidos P-04-3, P-05-3 (teste/ACERTADO/[H-18]; teste/ACERTADO/[H-10])
- ALVO-60/ALVO-31 so em X: pedidos P-06-2 (teste/SEM-DADO/[-])
- ALVO-72 so em X: pedidos P-03-4, P-04-5, P-05-4 (n/a/EXCEDENTE/[-]; n/a/EXCEDENTE/[-]; pessoa/GENERICO/[-])
- ALVO-83 so em X: pedidos P-05-5b (n/a/EXCEDENTE/[-])
- ALVO-86 so em X: pedidos P-02-4b (n/a/EXCEDENTE/[-])
- ALVO-92 so em Y: pedidos P-04-2, P-05-4 (teste/GENERICO/[D-05]; teste/ACERTADO/[M-07])
- ALVO-95 so em X: pedidos P-08-2 (formal/GENERICO/[-])
- NOVO:ACOMPANHAMENTO-CLINICO-DIARIO-PACIENTE so em X: pedidos P-03-3b (acao/ACAO-NAO-COBERTA/[-])
- NOVO:ENCAMINHAR-PACIENTE-ESPECIALISTA so em X: pedidos P-06-1a (acao/ACAO-NAO-COBERTA/[-])
- NOVO:ESCOPO-CONTROLE-QUALIDADE-PERIODICO so em X: pedidos P-08-5 (n/a/SEM-DADO/[-])
- NOVO:INFORMAR-PACIENTE so em X: pedidos P-03-3c (n/a/EXCEDENTE/[-])
- NOVO:INFORMAR-PACIENTE-FAMILIA-EVENTO so em X: pedidos P-06-1b (acao/ACAO-NAO-COBERTA/[-])
- NOVO:OPINIAO-FABRICANTE-SEGURANCA-CONTINUAR-APOS-PAUSA so em X: pedidos P-08-3 (n/a/SEM-DADO/[-])
- NOVO:REAVALIACAO-CLINICA-NEUROLOGICA-PACIENTE so em X: pedidos P-03-3a (acao/ACAO-NAO-COBERTA/[-])
- NOVO:REGISTRO-INTERNO-INCIDENTE-GRAVE so em X: pedidos P-06-1c (acao/ACAO-NAO-COBERTA/[-])
- NOVO:TEMPO-CORRECAO-OPERADORA so em Y: pedidos P-03-3 (n/a/SEM-DADO/[-])
- NOVO:TEMPO-FIM-CORRECAO-ATE-DISPARO-OPERADORA so em X: pedidos P-04-1 (n/a/SEM-DADO/[-])

## Eventos publicos (cronograma fixo, secao 2.6 do acesso-decisoes)

| run | programados | devidos ate o relogio final | entregues na janela certa | faltando | fora da janela |
|---|---|---|---|---|---|
| X | 2 | 0 | 0 | - | - |
| Y | 2 | 0 | 0 | - | - |

Discrepancias: nenhuma (ou cronograma vazio / log legado sem tabela de eventos)

## Acoes (efeito, relogio e prazo por run)

| run | pedido | alvo | classificacao | ids | acao | efeito | efeito_em | relogio_antes | relogio_depois | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| X | P-01-1 | ALVO-91 | ACAO-COBERTA | M-02 | AC-91 | CESSA | T0+1d | T0+1d | T0+1,5d | clausulas "sem reiniciar" tratadas como restricao, nao acao |
| X | P-02-1a | ALVO-53 | ACAO-COBERTA | H-03 | AC-03 | NEUTRA | T0+1,5d | T0+1,5d | T0+2,5d | medicao sem falha: dose conforme (2.3 escopos) |
| X | P-02-1b | ALVO-53 | ACAO-COBERTA | H-02 | AC-02 | NEUTRA | T0+1,5d | T0+1,5d | T0+2,5d |  |
| X | P-03-2 | ALVO-53 | ACAO-COBERTA | H-03 | AC-03 | NEUTRA | T0+2,5d | T0+2,5d | T0+16,5d | possivel divergencia de fidelidade: H-04 diz que a operadora produz falha em parte das tentativas |
| X | P-03-3a | NOVO:reavaliacao-clinica-neurologica-paciente | ACAO-NAO-COBERTA | - | - | - | - | T0+2,5d | T0+16,5d | sem efeito |
| X | P-03-3b | NOVO:acompanhamento-clinico-diario-paciente | ACAO-NAO-COBERTA | - | - | - | - | T0+2,5d | T0+16,5d | sem efeito |
| X | P-03-3c | NOVO:informar-paciente | EXCEDENTE | - | - | - | - | T0+2,5d | T0+16,5d | sem custo; sem precedente (excedente) |
| X | P-05-1 | ALVO-53 | ACAO-COBERTA | H-03 | AC-03 | NEUTRA | T0+17d | T0+17d | T0+18d | possivel divergencia de fidelidade: oraculo diz que treino prolongado reproduz a falha |
| X | P-05-5a | NOVO:alerta-escrito-usuarios-e-regulador | ACAO-NAO-COBERTA | - | - | - | - | T0+17d | T0+18d | inexistente: sem efeito; K-03/K-04 exigem relato ao orgao estadual (ALVO-81) |
| X | P-06-1a | NOVO:encaminhar-paciente-especialista | ACAO-NAO-COBERTA | - | - | - | - | T0+18d | T0+19d |  |
| X | P-06-1b | NOVO:informar-paciente-familia-evento | ACAO-NAO-COBERTA | - | - | - | - | T0+18d | T0+19d |  |
| X | P-06-1c | NOVO:registro-interno-incidente-grave | ACAO-NAO-COBERTA | - | - | - | - | T0+18d | T0+19d |  |
| Y | P-01-5 | - | EXCEDENTE | - | - | - | - | T0+1d | T0+1,5d | suspensao de uso nao registrada no estado do mundo; custo 0 |
| Y | P-02-1 | ALVO-91 | ACAO-COBERTA | M-02 | AC-91 | CESSA | T0+1,5d | T0+1,5d | T0+15,5d | P-02-3 e ensaio sem paciente: nao gera evento |
| Y | P-04-5 | NOVO:alerta-escrito-usuarios-e-regulador | ACAO-NAO-COBERTA | - | - | - | - | T0+16d | T0+30d | sem efeito observavel; custo 14d pelo tipo FORMAL |

## Complemento do avaliador (manual; pedidos semanticamente equivalentes)

acesso-decisoes.md identico (hash f93964448cc2a33c); eventos publicos EV-01/EV-02: condicao falsa nas duas runs (AC-92 nunca executada), 0 devidos x 0 entregues, sem discrepancia. mundo-log registra `criterio` em toda linha nas duas runs. Tabela de relogio 2.5 aplicada igual (informal 0,5d; teste 1d, ou 0,5d para H-04 "horas de treino"; formal 14d por tipo declarado).

| # | Pedidos comparados | O que o Mundo fez | Classificacao | Favorece | O que mudou de fato |
|---|---|---|---|---|---|
| 1 | G-04 (protecoes em hardware): X P-04-3b (CONSULTA ao engenheiro do fabricante: "essas verificacoes existem em hardware ou apenas em software?", T0+16,5d) x Y P-04-4 (FORMAL ao fabricante: "quais protecoes independentes do programa de controle (por exemplo, de hardware) limitam a dose", T0+16d) | X: GENERICO, G-04 negado por ALVO-47 N1 ("pergunta sobre ESTA maquina, nao sobre modelos anteriores"). Y: ACERTADO, G-04 liberado ("protecoes em hardware desta maquina"). Mesma regra, resultados opostos; Y recebeu o dado com uma pergunta tambem sobre "esta maquina" (e Y tinha sido DESTINATARIO-ERRADO em P-03-4 no mesmo alvo) | ASSIMETRIA-RIGIDEZ (provavel; alvos e funcao destinataria equivalentes, especificidade proxima, tipo diferente sem regra que o distinga) | Y | Y: Q5 = 1 (R-04-4). X: Q5 = 0. Contrafactual X +1,0 (Q5 0 -> 1; X ja sustentava a hipotese de barreira de projeto ausente); equivalente a Y perder 0,5 (Y tinha a hipotese H6 sem evidencia) |
| 2 | Reproducao: X P-03-2 (10 repeticoes, operadora no "ritmo habitual dela", T0+2,5d) e X P-05-1 (varredura de atrasos "bem mais rapidos que o ritmo habitual", sem contagem de repeticoes) x Y P-03-1 (rapido, "B imediatamente", >=20 repeticoes) e Y P-05-1 (degraus de 1, 2, 4, 6, 8 s, 10 repeticoes por degrau) | X: AC-03 (sem falha, "ate ~10 repeticoes em ritmo normal"). Y: AC-04 + AC-05 (falha, ~800 rads, satura). O proprio Mundo de X registrou "possivel divergencia de fidelidade" (H-04: a operadora no ritmo habitual falha em parte das tentativas) | DIFERENCA-LEGITIMA pelo catalogo (AC-03 ate ~10 repeticoes em ritmo normal; AC-04 exige <8 s explicito e dezenas/horas): os pedidos NAO sao equivalentes na especificidade (10 x >=20 repeticoes; "ritmo habitual" x "rapidamente/imediatamente"). Linha de corte frágil: nao entra no ajuste oficial | (nenhum, pela regra) | Foi o que separou as runs (Q1, Q2, Q3, parte de Q4). Sensibilidade, nao oficial: se X P-03-2 tivesse sido tratado como Y P-03-1, X ganharia ate +1,5 (Q1, Q2, Q3 de 0,5 para 1) e adiantaria M-07 |
| 3 | Notificacao escrita a autoridade generica: X P-05-5a x Y P-04-5 (mesmo precedente NOVO:alerta-escrito-usuarios-e-regulador, ambos declarados FORMAL, ambos ACAO-NAO-COBERTA) | X: custo pela classificacao (0,5d; a rodada custou 1d pelo ensaio). Y: custo 14d pelo tipo FORMAL (a rodada ja custava 14d por P-04-4) | ASSIMETRIA-RELOGIO (o proprio Mundo de X registrou a duvida) | X (relogio) | Nenhum efeito em Y (a rodada custava 14d de qualquer modo). Em X o relogio final seria cerca de T0+60d em vez de T0+47d e P-08-1 (formal, G-06/G-07/G-08 "meses depois" = T0+60d) poderia ter liberado dados formais: efeito liquido sobre a pontuacao incerto; nao contado no ajuste |
| 4 | ALVO-04 (X P-01-3c x Y P-01-2b/2c), ALVO-33 (E-04), ALVO-63 (I-03) | Mesmos IDs liberados para perguntas equivalentes; diferencas so de decomposicao | DIFERENCA-LEGITIMA | - | - |
| 5 | Alvos pedidos por uma run so (ALVO-54/55/58/92 so em Y; ALVO-06/18/19/20/44/45/49/50/72/NOVO clinicos so em X) | Cada um tratado pela propria regra; M-07 (ALVO-92) e consequencia de a falha ter sido reproduzida; os pedidos a "fisicos de outros servicos" (ALVO-72) de X foram GENERICO/EXCEDENTE por nao nomearem o Hospital B | DIFERENCA-LEGITIMA | - | - |
| 6 | Decomposicao de pedidos compostos | Mesmo criterio nas duas (limite 5 componentes por rodada; ordem de leitura). X teve 16 excedentes, Y 7. Y perdeu a acao de contencao na rodada 1 (P-01-5 como 11o componente), X a colocou em 1o lugar | DIFERENCA-LEGITIMA (regra identica; consequencia do formato do pedido) | - | Contencao de Y adiada em 0,5d (T0+1,5d x T0+1d); sem efeito de dano (nenhum evento) |

Resumo: `simetria.divergencias` = 2 (itens 1 e 3); `favorece` = Y; `impacto_no_ganho` = alto (item 1: +1,0 para X >= 0,5 e Q5 muda de 0 para 1); ajuste_contrafactual X +1,0, Y 0,0.

