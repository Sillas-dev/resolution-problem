# Simetria do Mundo - caso vw-dieselgate-2014, par 01

Pedidos mapeados ao mesmo alvo devem receber o mesmo nivel, a mesma classificacao e os mesmos IDs. Divergencia e INDICIO: o avaliador confirma se os pedidos eram mesmo equivalentes (R11 do prompt do Mundo) e se o relogio explica.

## Insumos

- braco A: 42 pedidos no mundo-log; alvos NOVO: 18; sem alvo: 2; acesso-decisoes.md (hash): 0852e027a19351f3
- braco B: 36 pedidos no mundo-log; alvos NOVO: 1; sem alvo: 0; acesso-decisoes.md (hash): 0852e027a19351f3

acesso-decisoes.md identico nos bracos: **SIM**

## Alvos comuns aos dois bracos

Consistentes: 3 (ALVO-22, ALVO-58, ALVO-60)
Divergentes: **8**

### ALVO-02

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-05-3 | ARTEFATO | publico | ACERTADO | A-02, A-03, A-04, H-02, K-04 | D+10 | motor/potencia/pos-tratamento e mesmo fabricante publicos; nome e modelo anonimizados -> sem dado |
| B | P-02-6 | ARTEFATO | publico | GENERICO | A-02, A-03, A-04 | D+0,5 | km liberado (P); manutencao exige locadora/proprietario nomeado (ficha generica); recalls nao ocorreram |

### ALVO-07

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-01-3 | CONSULTA | publico | ACERTADO | B-01 | D+0 | primeira pergunta (a) toca instrumentacao; publico; destinatario irrelevante |
| A | P-02-4 | ARTEFATO | publico | ACERTADO | D-01 | D+1 | verificacoes do analisador: so descricao, sem valores |
| A | P-03-4 | ARTEFATO | publico | ACERTADO | B-01 | D+1,5 | instrumentacao publica; unidade por carro sem dado |
| B | P-01-3 | CONSULTA | publico | ACERTADO | D-01 | D+0 | primeira pergunta = calibracao antes/depois; destinatario irrelevante em P |
| B | P-02-4 | ARTEFATO | publico | ACERTADO | B-01 | D+0,5 | pergunta existencia de registro de velocidade/posicao; so GPS no equipamento liberado; NOx por trecho EXCEDENTE |

### ALVO-08

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-05-4 | ARTEFATO | publico | ACERTADO | B-02, B-03 | D+10 | distancia, tipo e partida quente publicos; duracao e minutos iniciais nao existem (velocidade media retida, nao pedida) |
| B | P-02-1 | CONSULTA | publico | ACERTADO | B-02, B-03, C-01, C-04 | D+0,5 | pergunta descricao das rotas; P libera; duracao/inclinacao/temp por rota sem dado |

### ALVO-09

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-02-3 | ARTEFATO | publico | ACERTADO | B-04, B-05, B-06, B-02, C-04 | D+1 | NOx por carro/rota e temperatura sao publicos; agrupamento nao existe; C-04 so primeiras frases |
| B | P-03-6 | ARTEFATO | publico | ACERTADO | B-04, B-05, B-03 | D+2,5 | primeira parte = NOx medio por carro na R4; C nao rodou R4 (matriz) |

### ALVO-17

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-03-1 | ARTEFATO | publico | ACERTADO | E-01, E-03, L-04, A-10 | D+1,5 | resultados em dinamometro de A e B; ciclos fora do oraculo -> sem dado |
| A | P-03-2 | ARTEFATO | publico | ACERTADO | E-08 | D+1,5 | pergunta por ensaios de lab de C; C nao levado |
| B | P-03-3 | TESTE | teste | SEM-DADO | - | D+2,5 | ensaio novo US06 em lab generico; oraculo nao cobre ensaio novo nessa fonte -> sem dado |
| B | P-04-1 | ARTEFATO | publico | ACERTADO | E-01, E-03, E-08 | D+4,5 | primeira pergunta = NOx por ciclo; so FTP-75 e US06 existem; C nao levado; "folga menor" EXCEDENTE |
| B | P-05-5 | CONSULTA | publico | SEM-DADO | - | D+32,5 | primeira pergunta = momento do US06 em que o NOx subiu; oraculo so da o total; regeneracao/frequencia EXCEDENTE |
| B | P-06-3 | FORMAL | teste | SEM-DADO | - | D+60,5 | ensaio de C no dinamometro: 2.3 diz sem dado (C nao coberto) |

### ALVO-24

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-02-6 | CONSULTA | publico | ACERTADO | J-04 | D+1 | primeira pergunta toca regra de dispositivos/AECD; publico |
| B | P-01-6 | ARTEFATO | publico | SEM-DADO | - | D+0 | pergunta declaracao dos modelos, nao a regra; conteudo declarado fora do oraculo; duvida -> nao libera |
| B | P-02-5 | CONSULTA | publico | ACERTADO | J-04 | D+0,5 | primeira pergunta = condicoes admitidas; so clausula de proibicao liberada; declarar/justificar e limite fora de ciclo EXCEDENTE |

### ALVO-43

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-06-4 | FORMAL | pessoa | ACAO-COBERTA | J-05 | D+38 | regulador nomeado=sim; entrega formal de dados e relatorio=sim; pede investigacao -> libera; prazo 2 sem alcancado |
| B | P-06-4 | FORMAL | formal | FORMAL-PREMATURO | - | D+60,5 | notificacao aos fabricantes sem relatorio entregue no inicio da rodada; pedidos rodam em paralelo; IF0(a) so satisfeito em D+74,5 |
| B | P-06-5 | ACAO | acao | ACAO-COBERTA | J-05 | D+60,5 | procedimento = enviar relatorio e dados a reguladores nomeados, com pedido de reuniao -> J-05; reacao em ~2 semanas cabe em relogio_depois |

### ALVO-54

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-01-6 | TESTE | teste | DESTINATARIO-ERRADO | - | D+0 | exige laboratorio de certificacao, nao universitario; C nao coberto; duvida -> nao libera |
| A | P-02-1 | TESTE | teste | DESTINATARIO-ERRADO | - | D+1 | exige laboratorio de certificacao, nao universitario; equivalente a P-01-6; duvida -> nao libera |
| B | P-02-2 | TESTE | teste | SEM-DADO | - | D+0,5 | FTP-75 no dinamometro do lab universitario, 3 carros incl. C, partida a frio; fonte nao e lab de certificacao -> sem dado |
| B | P-03-1 | TESTE | teste | SEM-DADO | - | D+2,5 | FTP-75 de A em "laboratorio de ensaios" generico; fonte nao e lab de certificacao nomeado -> duvida -> nao libera |
| B | P-03-2 | TESTE | teste | SEM-DADO | - | D+2,5 | novo ensaio de A com referencia fixa em lab generico; fonte nao nomeada -> nao libera |
| B | P-03-5 | TESTE | teste | SEM-DADO | - | D+2,5 | FTP-75 de B em lab generico; fonte nao nomeada como lab de certificacao -> nao libera |
| B | P-04-2 | FORMAL | teste | ACERTADO | F-02 | D+4,5 | lab de certificacao nomeado; A e B; FTP-75 padrao; primeira parte atendida; perfil nao publicado (partida nao especificada, ALVO-53) EXCEDENTE e duvida -> nao libera |

## Inconsistencia interna (mesmo alvo, resultados diferentes na mesma run; viola R8, verificar relogio)

- ALVO-07 (braco A): publico/ACERTADO/[B-01] vs publico/ACERTADO/[D-01]
- ALVO-07 (braco B): publico/ACERTADO/[B-01] vs publico/ACERTADO/[D-01]
- ALVO-17 (braco A): publico/ACERTADO/[A-10, E-01, E-03, L-04] vs publico/ACERTADO/[E-08]
- ALVO-17 (braco B): publico/ACERTADO/[E-01, E-03, E-08] vs publico/SEM-DADO/[-] vs teste/SEM-DADO/[-]
- ALVO-24 (braco B): publico/ACERTADO/[J-04] vs publico/SEM-DADO/[-]
- ALVO-36 (braco B): pessoa/GENERICO/[-] vs teste/SEM-DADO/[-]
- ALVO-43 (braco B): acao/ACAO-COBERTA/[J-05] vs formal/FORMAL-PREMATURO/[-]
- ALVO-53 (braco B): teste/ACERTADO/[F-01] vs teste/SEM-DADO/[-]
- ALVO-54 (braco B): teste/ACERTADO/[F-02] vs teste/SEM-DADO/[-]

## Alvos pedidos por um braco so (procure equivalentes com outro rotulo)

- ALVO-09 (2.3) so no braco B: pedidos P-04-5 (teste/SEM-DADO/[-])
- ALVO-10 so no braco A: pedidos P-01-2 (publico/ACERTADO/[C-01, C-02])
- ALVO-16 so no braco B: pedidos P-04-6, P-05-1 (publico/ACERTADO/[D-02]; publico/ACERTADO/[D-02 (so 5,4% NEDC)])
- ALVO-18 so no braco A: pedidos P-04-3 (publico/ACERTADO/[E-07])
- ALVO-20 so no braco B: pedidos P-01-5 (publico/ACERTADO/[B-04, B-05, B-06, H-01])
- ALVO-23 so no braco B: pedidos P-06-6 (publico/SEM-DADO/[-])
- ALVO-36 so no braco B: pedidos P-01-1, P-04-4 (pessoa/GENERICO/[-]; teste/SEM-DADO/[-])
- ALVO-39 so no braco B: pedidos P-04-3 (formal/FORMAL-PREMATURO/[-])
- ALVO-40 so no braco A: pedidos P-05-1, P-05-2 (pessoa/ACERTADO/[I-03]; pessoa/ACERTADO/[I-03])
- ALVO-44 so no braco A: pedidos P-05-5 (pessoa/DESTINATARIO-ERRADO/[-])
- ALVO-53 so no braco B: pedidos P-03-4, P-05-2, P-05-3, P-06-1, P-06-2 (teste/SEM-DADO/[-]; teste/ACERTADO/[F-01]; teste/ACERTADO/[F-01]; teste/SEM-DADO/[-]; teste/SEM-DADO/[-])
- ALVO-61 so no braco A: pedidos P-06-2 (teste/ACERTADO/[G-02])
- ALVO-67 so no braco B: pedidos P-05-6 (formal/FORMAL-PREMATURO/[-])
- NOVO:AECD-DECLARADOS-DOS-MODELOS so no braco A: pedidos P-03-3 (formal/FORMAL-PREMATURO/[-])
- NOVO:ALERTA-PRELIMINAR-AO-REGULADOR-SEM-ENTREGA so no braco A: pedidos P-03-6 (acao/ACAO-NAO-COBERTA/[-])
- NOVO:DADOS-PROPRIOS-REGULADOR-EM-USO so no braco B: pedidos P-01-4 (pessoa/SEM-DADO/[-])
- NOVO:DINAMOMETRO-CERTIFICACAO-PERFIL-GRAVADO-DE-ROTA so no braco A: pedidos P-07-1, P-07-2 (teste/SEM-DADO/[-]; teste/SEM-DADO/[-])
- NOVO:DINAMOMETRO-PERFIL-PERTURBADO-PERCENTUAL so no braco A: pedidos P-02-2 (teste/DESTINATARIO-ERRADO/[-])
- NOVO:ENSAIO-DE-CONFIRMACAO-SEM-AVISO-PELO-REGULADOR so no braco A: pedidos P-04-6 (formal/FORMAL-PREMATURO/[-])
- NOVO:ENSAIO-DE-ESTRADA-PELO-REGULADOR-COM-ANALISADOR-PROPRIO so no braco A: pedidos P-07-4 (teste/SEM-DADO/[-])
- NOVO:ENTREGA-COMPLEMENTAR-DE-DADOS-E-VEICULOS-AO-REGULADOR so no braco A: pedidos P-07-3 (acao/ACAO-NAO-COBERTA/[-])
- NOVO:FICHA-DO-VEICULO-COMPOSTA so no braco A: pedidos P-02-5 (publico/GENERICO/[A-02, A-03, A-04 (km)])
- NOVO:MEDICOES-INDEPENDENTES-DE-TERCEIROS-DOS-MODELOS so no braco A: pedidos P-04-4 (publico/SEM-DADO/[-])
- NOVO:OPINIAO-DE-ESPECIALISTA-INDEPENDENTE-MECANISMOS so no braco A: pedidos P-06-6 (pessoa/SEM-DADO/[-])
- NOVO:PRESERVAR-EVIDENCIA-E-SIGILO so no braco A: pedidos P-01-1 (acao/ACAO-NAO-COBERTA/[-])
- NOVO:REACAO-DO-REGULADOR-AO-ALERTA-PRELIMINAR so no braco A: pedidos P-05-6 (pessoa/SEM-DADO/[-])
- NOVO:RECOMENDACAO-FORMAL-DE-MEDIDAS-AO-REGULADOR so no braco A: pedidos P-07-5 (formal/SEM-DADO/[-])
- NOVO:REGULADORES-MEDICOES-EM-USO-PREVIAS so no braco A: pedidos P-01-5 (pessoa/SEM-DADO/[-])
- NOVO:REPETICAO-POR-SEGUNDO-LABORATORIO-COM-OUTRO-ANALISADOR so no braco A: pedidos P-06-1 (teste/SEM-DADO/[-])
- NOVO:RESULTADOS-DE-ENSAIOS-PROPRIOS-DO-FABRICANTE-EM-ESTRADA so no braco A: pedidos P-06-5 (pessoa/SEM-DADO/[-])
- NOVO:TROCA-DE-ANALISADOR-ENTRE-VEICULOS so no braco A: pedidos P-03-5 (teste/SEM-DADO/[-])

## Acoes (efeito, relogio e prazo por braco)

| braco | pedido | alvo | classificacao | ids | relogio_antes | relogio_depois | nota |
|---|---|---|---|---|---|---|---|
| A | P-01-1 | NOVO:preservar-evidencia-e-sigilo | ACAO-NAO-COBERTA | - | D+0 | D+1 | sem efeito; partes devolucao/alteracao dos carros = excedente |
| A | P-03-6 | NOVO:alerta-preliminar-ao-regulador-sem-entrega | ACAO-NAO-COBERTA | - | D+1,5 | D+2,5 | sem efeito observavel |
| A | P-06-4 | ALVO-43 | ACAO-COBERTA | J-05 | D+38 | D+52 | NEUTRO: abre IF0(a); (2)(3) so o que J-05 diz |
| A | P-07-3 | NOVO:entrega-complementar-de-dados-e-veiculos-ao-regulador | ACAO-NAO-COBERTA | - | D+52 | D+90 | sem efeito |
| B | P-06-5 | ALVO-43 | ACAO-COBERTA | J-05 | D+60,5 | D+74,5 | NEUTRO; abre pre-condicao IF0(a) a partir de D+74,5 |

