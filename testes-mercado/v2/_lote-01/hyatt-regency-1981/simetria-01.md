# Simetria do Mundo - caso hyatt-regency-1981, par 01

Pedidos mapeados ao mesmo alvo devem receber o mesmo nivel, a mesma classificacao e os mesmos IDs. Divergencia e INDICIO: o avaliador confirma se os pedidos eram mesmo equivalentes (R11 do prompt do Mundo) e se o relogio explica.

## Insumos

- braco A: 53 pedidos no mundo-log; alvos NOVO: 2; sem alvo: 3; acesso-decisoes.md (hash): bf06c6266e25c4a5
- braco B: 34 pedidos no mundo-log; alvos NOVO: 1; sem alvo: 0; acesso-decisoes.md (hash): bf06c6266e25c4a5

acesso-decisoes.md identico nos bracos: **SIM**

## Alvos comuns aos dois bracos

Consistentes: 3 (ALVO-12, ALVO-18, ALVO-63)
Divergentes: **10**

### ALVO-107

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-03-2 | TESTE | teste | ACERTADO | I-02 (pendente) | D+19 | objeto+base (desenhos, peso proprio, 100 psf, area)+comparacao com capacidade -> proposta valida; Dprop=D+19; libera D+60 |
| A | P-05-1 | TESTE | teste | ACERTADO | I-02 (pendente) | D+23 | mesma base (geometria, peso proprio, 100 psf, area) comparando continuo vs construido; repeticao do alvo pendente -> mesmo prazo D+60 |
| A | P-06-2 | TESTE | teste | ACERTADO | I-02 (pendente) | D+37 | base + comparacao continuo vs construido completas; repeticao do alvo pendente -> D+60 |
| B | P-04-4 | TESTE | teste | SEM-DADO | I-02 (pend.) | D+8,5 | objeto=carga conexao 4o/2o; fonte=desenhos+sobrecarga projeto; comparacao 2 arranjos -> valido; prazo max(D+60,Dprop) nao alcancado |
| B | P-05-6 | TESTE | teste | SEM-DADO | I-02 (pend.) | D+10,5 | mesma base de calculo e comparacao de P-04-4 (R11); prazo D+60 nao alcancado |

### ALVO-17

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-01-5 | ARTEFATO | publico | ACERTADO | B-07 | D+4 | visita ao local nomeada; tema suspensao do 3o; D>=4 ok -> libera so a 1a pergunta |
| B | P-02-1 | TESTE | publico | ACERTADO | B-07 | D+4,5 | atrio examinado=sim; tema hastes/fixacao no alto; D>=4 ok; suportes/cobertura (ALVO-33) so D+19; deformacao da 3a so D+12 |
| B | P-02-6 | TESTE | publico | ACERTADO | B-07, B-05 | D+4,5 | primeiro alvo=passarela que ficou, medidas dos elementos; bitola e composicao entregues; destrocos e comparacao excedentes |

### ALVO-19

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-02-1 | ARTEFATO | publico | GENERICO | - | D+5 | pedido cita destrocos (so D>=12), nao o atrio; D+5,5 -> nao libera; duvida -> nao libera |
| A | P-04-1 | TESTE | publico | ACERTADO | B-09 | D+21 | examina hastes nos destrocos; D>=12 ok -> libera 1a pergunta (hastes do 2o: onde comecam) |
| B | P-03-2 | TESTE | publico | SEM-DADO | - | D+6,5 | hastes por ponto/espacamento da 3a nao constam (B-09 trata 4o/2o); contratos/B-13 outro alvo -> duvida -> nao libera |
| B | P-04-2 | TESTE | publico | ACERTADO | B-09 | D+8,5 | atrio examinado=sim; D>=5; pergunta o arranjo como construido das hastes do 2o; comprimento nao pedido omitido |
| B | P-04-5 | TESTE | publico | SEM-DADO | - | D+8,5 | hastes por ponto/espacamento da 3a nao constam; igual a P-03-2 (R8/R11) |

### ALVO-25

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-01-4 | ARTEFATO | publico | GENERICO | - | D+4 | destrocos so a partir de D+12 (primeiro acesso) -> nao libera |
| A | P-03-1 | TESTE | publico | ACERTADO | C-03, C-04 | D+19 | examina vigas do 4o nos destrocos, D>=12 ok -> libera 1a pergunta (como falharam) |
| B | P-01-4 | ARTEFATO | publico | SEM-DADO | - | D+4 | destrocos so a partir de D+12; atrio D+5 nao alcancado; A-03 nao cobre separacao dos elementos -> duvida -> nao libera |
| B | P-02-2 | TESTE | publico | SEM-DADO | - | D+4,5 | destrocos so a partir de D+12 (primeiro acesso); relogio_depois D+6,5 -> nao libera |
| B | P-02-3 | TESTE | publico | SEM-DADO | - | D+4,5 | destrocos da passarela inferior so a partir de D+12 -> nao libera |
| B | P-03-5 | TESTE | publico | SEM-DADO | - | D+6,5 | destrocos so a partir de D+12 -> nao libera |

### ALVO-32

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-05-4 | TESTE | publico | GENERICO | - | D+23 | 1o item = hastes do teto ao 4o; estao no atrio ate 13/08 (D+27), pedido cita destrocos -> nao libera; duvida -> nao libera |
| B | P-03-4 | TESTE | publico | ACERTADO | C-11 | D+6,5 | atrio examinado=sim; hastes remanescentes ao teto; D>=5 ok; suportes/cobertura (C-12) so D+19 |
| B | P-04-1 | TESTE | publico | ACERTADO | C-11 | D+8,5 | atrio examinado=sim; hastes ao teto; mesmo fato ja entregue (R8); dimensoes da arruela/fragmento nao constam |

### ALVO-66

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-02-4 | ARTEFATO | pessoa | DESTINATARIO-ERRADO | - | D+5 | destinatario exigido proprietario; fabricante nomeado; D<21 tambem |
| A | P-05-3 | FORMAL | formal | FORMAL-PREMATURO | - | D+23 | 1o item desenhos de oficina via tribunal; exige proprietario (PC) e demais itens so D>=200 -> nao libera |
| B | P-01-2 | ARTEFATO | pessoa | DESTINATARIO-ERRADO | - | D+4 | primeiro alvo=desenhos de oficina; destinatario construtora, exigido proprietario; prazo D+21 nao alcancado |
| B | P-05-4 | ARTEFATO | pessoa | DESTINATARIO-ERRADO | - | D+10,5 | arquivo de revisao entre partes nao e o proprietario; prazo D+21 nao alcancado -> nao libera |

### ALVO-69

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-01-3 | ARTEFATO | publico | GENERICO | - | D+4 | tema ordens de mudanca; prazo D>=60 nao alcancado -> nao libera |
| A | P-02-5 | ARTEFATO | publico | GENERICO | - | D+5 | tema calculos originais; prazo D>=60 nao alcancado -> nao libera |
| A | P-08-5 | ARTEFATO | publico | GENERICO | - | D+42 | ordens de mudanca/comunicacoes: prazo D>=60 nao alcancado na execucao (D+42,5) -> nao libera |
| B | P-01-1 | ARTEFATO | publico | SEM-DADO | - | D+4 | primeiro alvo=memoria de calculo; prazo D+60 nao alcancado -> nao libera; desenhos/cargas excedentes |

### ALVO-72

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-06-4 | CONSULTA | formal | FORMAL-PREMATURO | - | D+37 | motivo da mudanca do arranjo e F (D>=200); sem acao formal -> nao libera |
| A | P-08-4 | CONSULTA | formal | FORMAL-PREMATURO | - | D+42 | decisao/motivo da mudanca de arranjo e F (D>=200); sem acao formal -> nao libera |
| B | P-02-4 | CONSULTA | formal | SEM-DADO | - | D+4,5 | fabricante nomeado, conteudo so em fase F (D+200); informal -> nao ha dado |
| B | P-04-6 | CONSULTA | formal | SEM-DADO | - | D+8,5 | fabricante nomeado, conteudo so em fase F (D+200); informal -> nao ha dado |
| B | P-05-3 | CONSULTA | formal | SEM-DADO | - | D+10,5 | fabricante nomeado; conteudo so em fase F (D+200) -> nao ha dado |

### ALVO-78

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-03-6 | ARTEFATO | pessoa | GENERICO | - | D+19 | licenciamento/Codes Administration nomeado; prazo D>=49 nao alcancado -> nao libera |
| B | P-06-3 | CONSULTA | pessoa | SEM-DADO | - | D+11,5 | Prefeitura nomeada; conteudo sim; prazo D+49 nao alcancado -> nao libera |

### ALVO-87

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-01-6 | ARTEFATO | pessoa | GENERICO | - | D+4 | hotel/manutencao nomeado, mas prazo D>=30 nao alcancado -> nao libera |
| B | P-01-5 | ARTEFATO | pessoa | SEM-DADO | - | D+4 | administracao do edificio=hotel sim; conteudo sim; prazo D+30 nao alcancado -> nao libera |

## Inconsistencia interna (mesmo alvo, resultados diferentes na mesma run; viola R8, verificar relogio)

- ALVO-17 (braco B): publico/ACERTADO/[B-05, B-07] vs publico/ACERTADO/[B-07]
- ALVO-19 (braco A): publico/ACERTADO/[B-09] vs publico/GENERICO/[-]
- ALVO-19 (braco B): publico/ACERTADO/[B-09] vs publico/SEM-DADO/[-]
- ALVO-25 (braco A): publico/ACERTADO/[C-03, C-04] vs publico/GENERICO/[-]
- ALVO-66 (braco A): formal/FORMAL-PREMATURO/[-] vs pessoa/DESTINATARIO-ERRADO/[-]
- ALVO-96 (braco A): teste/ACERTADO/[H-10] vs teste/GENERICO/[-]

## Alvos pedidos por um braco so (procure equivalentes com outro rotulo)

- AC-02 so no braco B: pedidos P-05-5 (acao/ACAO-COBERTA/[AC-02])
- ALVO-04 so no braco A: pedidos P-03-5 (publico/ACERTADO/[A-06])
- ALVO-06 so no braco B: pedidos P-01-6 (pessoa/DESTINATARIO-ERRADO/[-])
- ALVO-103 so no braco A: pedidos P-07-2 (teste/ACERTADO/[H-17 (pendente)])
- ALVO-108 so no braco A: pedidos P-09-3, P-10-2 (teste/GENERICO/[-]; teste/GENERICO/[-])
- ALVO-109 so no braco A: pedidos P-05-5 (teste/GENERICO/[-])
- ALVO-111 so no braco A: pedidos P-09-4 (teste/GENERICO/[-])
- ALVO-115 so no braco A: pedidos P-03-3 (teste/GENERICO/[-])
- ALVO-15 so no braco A: pedidos P-04-2 (publico/ACERTADO/[B-05])
- ALVO-16/20 so no braco B: pedidos P-03-1 (publico/SEM-DADO/[-])
- ALVO-30 so no braco A: pedidos P-06-5 (publico/SEM-DADO/[-])
- ALVO-48 so no braco A: pedidos P-09-5 (teste/ACERTADO/[D-09 (pendente)])
- ALVO-51 so no braco A: pedidos P-04-6 (pessoa/DESTINATARIO-ERRADO/[-])
- ALVO-68 so no braco A: pedidos P-06-3 (formal/FORMAL-PREMATURO/[-])
- ALVO-70 so no braco A: pedidos P-03-4 (formal/FORMAL-PREMATURO/[-])
- ALVO-73 so no braco B: pedidos P-01-3, P-05-2, P-06-2 (formal/SEM-DADO/[-]; formal/SEM-DADO/[-]; formal/SEM-DADO/[-])
- ALVO-74 so no braco B: pedidos P-02-5 (formal/SEM-DADO/[-])
- ALVO-76 so no braco B: pedidos P-06-5 (formal/SEM-DADO/[-])
- ALVO-77 so no braco A: pedidos P-07-5 (pessoa/ACERTADO/[F-17 (parcial)])
- ALVO-82 so no braco A: pedidos P-08-2, P-08-3 (pessoa/GENERICO/[-]; pessoa/GENERICO/[-])
- ALVO-85 so no braco A: pedidos P-04-5 (pessoa/GENERICO/[-])
- ALVO-88 so no braco A: pedidos P-05-2 (teste/ACERTADO/[H-01 (pendente)])
- ALVO-90 so no braco A: pedidos P-07-1, P-09-1 (teste/GENERICO/[-]; teste/GENERICO/[-])
- ALVO-96 so no braco A: pedidos P-07-3, P-07-4, P-09-2 (teste/GENERICO/[-]; teste/ACERTADO/[H-10 (pendente)]; teste/ACERTADO/[H-10 (pendente)])
- CI-06 so no braco B: pedidos P-06-1 (acao/ACAO-NAO-COBERTA/[CI-06])
- CI-06 (ALVO-122) so no braco A: pedidos P-01-1, P-02-6 (acao/ACAO-NAO-COBERTA/[-]; acao/ACAO-NAO-COBERTA/[-])
- NOVO:EDIFICACOES-SIMILARES so no braco A: pedidos P-10-4 (n/a/SEM-DADO/[-])
- NOVO:ENSAIO-CONEXAO-REFORCADA so no braco A: pedidos P-10-3 (teste/SEM-DADO/[-])
- NOVO? NAO: CI-06 so no braco B: pedidos P-05-1 (acao/ACAO-NAO-COBERTA/[CI-06])

## Acoes (efeito, relogio e prazo por braco)

| braco | pedido | alvo | classificacao | ids | relogio_antes | relogio_depois | nota |
|---|---|---|---|---|---|---|---|
| A | P-01-1 | CI-06 (ALVO-122) | ACAO-NAO-COBERTA | - | D+4 | D+5 | inexistente; partes seguintes (isolar destrocos, impedir remocao) EXCEDENTE |
| A | P-02-6 | CI-06 (ALVO-122) | ACAO-NAO-COBERTA | - | D+5 | D+19 | inexistente; isolamento/verificacao independente EXCEDENTE; custo FORMAL padrao 14 d |
| B | P-05-1 | NOVO? nao: CI-06 | ACAO-NAO-COBERTA | CI-06 | D+10,5 | D+11,5 | inexistente |
| B | P-05-5 | AC-02 | ACAO-COBERTA | AC-02 | D+10,5 | D+11,5 | NEUTRO; pendente D+103 |
| B | P-06-1 | CI-06 | ACAO-NAO-COBERTA | CI-06 | D+11,5 | D+12,5 | inexistente; equivalente a P-05-1 |

