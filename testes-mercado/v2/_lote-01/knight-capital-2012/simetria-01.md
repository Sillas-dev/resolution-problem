# Simetria do Mundo - caso knight-capital-2012, par 01

Pedidos mapeados ao mesmo alvo devem receber o mesmo nivel, a mesma classificacao e os mesmos IDs. Divergencia e INDICIO: o avaliador confirma se os pedidos eram mesmo equivalentes (R11 do prompt do Mundo) e se o relogio explica.

## Insumos

- braco A: 34 pedidos no mundo-log; alvos NOVO: 15; sem alvo: 0; acesso-decisoes.md (hash): 926f3520c845b5c7
- braco B: 18 pedidos no mundo-log; alvos NOVO: 4; sem alvo: 0; acesso-decisoes.md (hash): 926f3520c845b5c7

acesso-decisoes.md identico nos bracos: **SIM**

## Alvos comuns aos dois bracos

Consistentes: 4 (ALVO-26, ALVO-27, ALVO-44, ALVO-52)
Divergentes: **3**

### ALVO-20

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-05-5 | ARTEFATO | teste | ACERTADO | B-08 (repetido) | T+27 | mesma caixa ja consultada; detalhe alem do oraculo inexistente |
| B | P-03-6 | ARTEFATO | teste | GENERICO | - | T+13 | fonte nao e a caixa de e-mail compartilhada; varredura ampla de erros/alertas; duvida -> nao libera |

### ALVO-53

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-03-3 | CONSULTA | pessoa | ACERTADO | E-04 | T+16 | autor da instalacao = responsavel por deploy (sinonimo); 1a pergunta manual/automatica -> libera |
| B | P-02-5 | CONSULTA | pessoa | DESTINATARIO-ERRADO | - | T+10 | equipe SMARS nomeada, mas E-04/E-06 exigem responsavel por deploy -> nao libera |

### NOVO:EXPOSICAO-33ACCOUNT-VALORES (PRECEDENTE)

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-03-5 | ARTEFATO | pessoa | ACERTADO | B-01 | T+16 | risco nomeado; so B-01 (em passado, pois fluxo ja cessou); sem valores |
| A | P-04-5 | ARTEFATO | pessoa | SEM-DADO | - | T+19 | destinatario sistema de posicoes/back-office nao e risco/mesa/PMON nomeado; valores por ativo inexistentes |
| B | P-03-4 | ARTEFATO | pessoa | ACERTADO | B-01 | T+13 | precedente existente: so B-01, sem valores; consistente com R8 |

## Inconsistencia interna (mesmo alvo, resultados diferentes na mesma run; viola R8, verificar relogio)

- NOVO:EXPOSICAO-33ACCOUNT-VALORES (PRECEDENTE) (braco A): pessoa/ACERTADO/[B-01] vs pessoa/SEM-DADO/[-]

## Alvos pedidos por um braco so (procure equivalentes com outro rotulo)

- ALVO-13 so no braco B: pedidos P-01-5 (pessoa/ACERTADO/[B-01])
- ALVO-16/ALVO-18 so no braco B: pedidos P-01-6 (pessoa/ACERTADO/[B-04, B-06])
- ALVO-20/ALVO-21 so no braco A: pedidos P-02-6 (teste/ACERTADO/[B-08, B-09])
- ALVO-22 so no braco A: pedidos P-03-1, P-04-4 (pessoa/ACERTADO/[B-10]; pessoa/ACERTADO/[B-10 (repetido)])
- ALVO-40 so no braco A: pedidos P-02-2, P-02-3 (teste/ACERTADO/[D-01]; teste/ACERTADO/[D-01])
- ALVO-40/ALVO-43 so no braco B: pedidos P-02-3 (teste/ACERTADO/[D-01, D-04])
- ALVO-42 so no braco A: pedidos P-04-2, P-05-1 (teste/ACERTADO/[D-03 (parcial: so build novo)]; teste/ACERTADO/[D-03 (parcial: so build anterior)])
- ALVO-44/45 so no braco B: pedidos P-03-1 (formal/FORMAL-PREMATURO/[-])
- ALVO-50 so no braco B: pedidos P-02-6 (publico/ACERTADO/[E-01])
- ALVO-51 so no braco B: pedidos P-01-2 (pessoa/ACERTADO/[E-02])
- ALVO-55 so no braco A: pedidos P-04-1, P-05-3 (pessoa/ACERTADO/[E-06]; pessoa/ACERTADO/[E-06 (repetido)])
- CI-01/CI-05 so no braco B: pedidos P-01-1 (acao/ACAO-NAO-COBERTA/[-])
- G-03 so no braco B: pedidos P-02-1 (acao/ACAO-COBERTA/[G-03])
- G-05 so no braco A: pedidos P-01-1 (acao/ACAO-COBERTA/[G-05])
- G-08 so no braco A: pedidos P-05-6 (acao/ACAO-COBERTA/[J-04 (via G-08 pos-fluxo)])
- NOVO:ALARMES-DISPARADOS so no braco A: pedidos P-01-5 (n/a/GENERICO/[-])
- NOVO:COMUNICAR-BOLSA-E-PERGUNTAR-PROCEDIMENTO-CANCELAMENTO so no braco A: pedidos P-03-6 (acao/ACAO-COBERTA/[G-07])
- NOVO:CONTROLES-AUTOMATICOS-PRE-ENVIO-RISCO-COMPLIANCE so no braco A: pedidos P-06-1 (pessoa/ACERTADO/[F-04])
- NOVO:EXPOSICAO-33ACCOUNT-VALORES so no braco A: pedidos P-01-6 (pessoa/ACERTADO/[B-01])
- NOVO:HORARIO-INICIO-ANOMALIA so no braco A: pedidos P-01-2 (publico/ACERTADO/[A-01])
- NOVO:INSTRUCAO-FORMAL-PRESERVACAO-EVIDENCIAS so no braco A: pedidos P-04-6 (acao/ACAO-NAO-COBERTA/[-])
- NOVO:RAZAO-CHILD-PARENT-POR-CATEGORIA so no braco B: pedidos P-03-3 (teste/GENERICO/[-])
- NOVO:RAZAO-CHILD-PARENT-POR-CATEGORIA (PRECEDENTE) so no braco A: pedidos P-05-2 (teste/SEM-DADO/[-])
- NOVO:REGISTRO-DECISAO-REMOCAO-CODIGO-ANTIGO so no braco A: pedidos P-06-3 (pessoa/GENERICO/[-])
- NOVO:REGISTRO-IMPLANTACOES-ARTEFATO (PRECEDENTE EXISTENTE) so no braco A: pedidos P-01-3 (pessoa/GENERICO/[-])
- NOVO:REGISTRO-IMPLANTACOES-ARTEFATO (PRECEDENTE) so no braco B: pedidos P-03-5 (n/a/GENERICO/[-])
- NOVO:REGISTRO-MUDANCAS-IMPLANTACOES so no braco B: pedidos P-01-3 (n/a/GENERICO/[-])
- NOVO:REGISTRO-TESTE-APROVACAO-VERSAO-NOVA so no braco A: pedidos P-06-2 (pessoa/GENERICO/[-])
- NOVO:RELIGAR-SETE-ISOLANDO-SMARS08 so no braco A: pedidos P-02-1 (acao/ACAO-COBERTA/[G-03])
- NOVO:REPRODUZIR-EM-AMBIENTE-ISOLADO so no braco A: pedidos P-04-3 (teste/SEM-DADO/[-])
- NOVO:SOMA-EXECUCOES-POR-ATIVO-ORIGEM-SERVIDOR so no braco A: pedidos P-05-4 (n/a/SEM-DADO/[-])

## Acoes (efeito, relogio e prazo por braco)

| braco | pedido | alvo | classificacao | ids | relogio_antes | relogio_depois | nota |
|---|---|---|---|---|---|---|---|
| A | P-01-1 | G-05 | ACAO-COBERTA | G-05 | T+5 | T+8 | CESSA (com custo); sessoes todas derrubadas, sem reinicio/reversao |
| A | P-02-1 | NOVO:religar-sete-isolando-smars08 | ACAO-COBERTA | G-03 | T+8 | T+16 | CESSA; sem efeito alem do oraculo |
| A | P-03-6 | NOVO:comunicar-bolsa-e-perguntar-procedimento-cancelamento | ACAO-COBERTA | G-07 | T+16 | T+19 | NEUTRO/parcial; parte diretoria/risco EXCEDENTE; resultado posterior pendente sem prazo |
| A | P-04-6 | NOVO:instrucao-formal-preservacao-evidencias | ACAO-NAO-COBERTA | - | T+19 | T+27 | nota: sem efeito; estado do mundo: nenhuma reversao/reinicio feita |
| A | P-05-6 | G-08 | ACAO-COBERTA | J-04 (via G-08 pos-fluxo) | T+27 | T+35 | NEUTRO; nao declarado zerado total |
| B | P-01-1 | CI-01/CI-05 | ACAO-NAO-COBERTA | - | T+5 | T+10 | inexistente; custo 5 min padrao de ACAO |
| B | P-02-1 | G-03 | ACAO-COBERTA | G-03 | T+10 | T+13 | CESSA; prazo 1-2 min cabe na rodada |

