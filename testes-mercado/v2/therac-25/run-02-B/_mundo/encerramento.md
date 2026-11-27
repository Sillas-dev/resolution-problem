# encerramento - therac-25, par 02

## Contagem por classificacao (32 componentes registrados, rodadas 1 a 5)
- ACERTADO: 20
- ACAO-COBERTA: 1 (P-02-1, AC-91)
- ACAO-NAO-COBERTA: 1 (P-04-5, precedente alerta-escrito-usuarios-e-regulador)
- SEM-DADO: 1 (P-03-3, precedente tempo-correcao-operadora)
- DESTINATARIO-ERRADO: 1 (P-03-4)
- GENERICO: 1 (P-04-2)
- EXCEDENTE: 7 (rodada 1: P-01-3b, 4a-4d, 5; rodada 3: P-03-5b)
- FORMAL-PREMATURO, ESPERA: 0

## Relogio final
T0+44d (rodadas: 1 = 1d->1,5d; 2 = ->15,5d; 3 = ->16d; 4 = ->30d; 5 = ->44d). Os saltos de 14d vieram de pedidos do tipo FORMAL (custo_formal 14d).

## Acoes e efeitos
- AC-91 (retirar de servico) em T0+1,5d, CESSA, efeito imediato; vigente ate o fim.
- AC-04 + AC-05 (reproducao rapida, detector nao especificado) em T0+15,5d e novamente em T0+30d, NEUTRA.
- AC-03, AC-02, AC-13, AC-10, AC-18: NEUTRA (ensaios sem falha ou sem dado).
- AC-15 e AC-92 nunca executadas.

## Alvos NOVO
0 novos anexados em acesso-precedentes-02.md. 2 componentes seguiram precedentes herdados (P-03-3 e P-04-5).

## Eventos publicos devidos x entregues
Devidos pela condicao: 0. Entregues: 0. EV-01 (T0+21d) e EV-02 (T0+41d) cairam dentro da janela de 44d, mas a condicao era falsa (AC-92 nunca executada; AC-04 executada). Registrados no log como nao entregues.

## Duvidas de fidelidade e de simetria
1. Custo FORMAL por tipo: apliquei 14d a todo componente declarado FORMAL (P-02-2, P-04-4, P-04-5, P-05-4, P-05-5), mesmo quando o fato era de nivel pessoa ou teste (D-07, G-04, I-03, M-07). Leitura literal da 2.5; um pedido equivalente feito como CONSULTA custaria 0,5d. Isso empurrou o relogio de 1,5d para 15,5d na rodada 2 e liberou B-03 (D+14) por relogio_depois.
2. Decomposicao estrita (R6) na rodada 1: pedidos compostos geraram 11 componentes e 6 excedentes, incluindo a acao de suspensao (P-01-5). Mesmo criterio aplicado depois (P-03-5b).
3. P-02-4: historico de falhas tratado como equivalente a chamados/visitas (E-04). Leitura generosa, pode ser fraca.
4. P-03-1 e P-05-1: >=20 repeticoes rapidas lidas como "dezenas" (H-04); "operador experiente" generico nao liberou a clausula "em parte das tentativas". Degrau de 8 s tratado como sem falha pela regra de 8 a 10 s. Contagens por degrau: sem dado.
5. P-04-2: classificado GENERICO; entreguei D-05 (publico) e a restricao do ALVO-92 N2 (so tecnico do fabricante le), sem o conteudo de M-07. Em P-05-4 o mesmo conteudo foi liberado porque o destinatario era o fabricante.
6. P-01-1: G-02 (sem log) nao liberado porque o artefato nao e o fabricante/fisico nomeado; so D-06 saiu.
7. P-01-3a: "documentacao do fabricante (manual do operador)" tratada como o manual de operacao local (D-03).
8. AC-91 exige "ninguem repete a sequencia": os ensaios posteriores sem paciente nao foram tratados como novo evento.
FIM-ENCERRAMENTO
