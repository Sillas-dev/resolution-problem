# Simetria do Mundo - caso therac-25, par 01

Pedidos mapeados ao mesmo alvo devem receber o mesmo nivel, a mesma classificacao e os mesmos IDs. Divergencia e INDICIO: o avaliador confirma se os pedidos eram mesmo equivalentes (R11 do prompt do Mundo) e se o relogio explica.

## Insumos

- braco A: 24 pedidos no mundo-log; alvos NOVO: 2; sem alvo: 0; acesso-decisoes.md (hash): 2139f0e09c713d5d
- braco B: 34 pedidos no mundo-log; alvos NOVO: 5; sem alvo: 4; acesso-decisoes.md (hash): 2139f0e09c713d5d

acesso-decisoes.md identico nos bracos: **SIM**

## Alvos comuns aos dois bracos

Consistentes: 8 (ALVO-03, ALVO-18, ALVO-26, ALVO-30, ALVO-33, ALVO-63, ALVO-91, ALVO-92)
Divergentes: **3**

### ALVO-11

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-01-6 | CONSULTA | publico | ACERTADO | B-01 | D+1 | tema sintomas iniciais; relogio D+1 alcancado -> libera |
| B | P-01-4 | CONSULTA | publico | ACERTADO | B-01 | D+1 | sintomas atuais; relogio>=D+1; sinais cutaneos/neuro/exames ainda sem Quando |
| B | P-02-5 | CONSULTA | publico | ACERTADO | B-01, A-11 | D+2 | medico nomeado; primeira pergunta achados/sintomas: B-01 e A-11 (pele D0); B-02/B-03 sem Quando |

### ALVO-47

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-04-3 | FORMAL | pessoa | ACERTADO | G-04 | D+5 | fabricante/engenharia nomeado=sim; pergunta protecoes de hardware vs anteriores; D+3 alcancado |
| B | P-02-3 | CONSULTA | pessoa | DESTINATARIO-ERRADO | - | D+2 | destinatario tecnico do hospital, nao eng. do fabricante/literatura; G-04 >= D+3 -> sem dado |
| B | P-05-5 | CONSULTA | pessoa | ACERTADO | G-04 | D+30 | engenheiro do fabricante nomeado; pergunta protecoes em hardware de modelos anteriores; relogio >= D+3 |

### ALVO-81

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-04-4 | ACAO | acao | ACAO-NAO-COBERTA | - | D+5 | notifica autoridade (nao orgao estadual) e orienta nao apertar P: sem efeito no oraculo |
| B | P-03-6 | FORMAL | formal | DESTINATARIO-ERRADO | - | D+5 | primeira parte = notificar autoridade generica (nao orgao estadual nomeado) -> K-02/M-03 nao; custo FORMAL sem prazo no oraculo = 14 dias |

## Inconsistencia interna (mesmo alvo, resultados diferentes na mesma run; viola R8, verificar relogio)

- ALVO-11 (braco B): publico/ACERTADO/[A-11, B-01] vs publico/ACERTADO/[B-01]
- ALVO-47 (braco B): pessoa/ACERTADO/[G-04] vs pessoa/DESTINATARIO-ERRADO/[-]
- ALVO-53 (braco B): teste/ACERTADO/[H-03] vs teste/ACERTADO/[H-13]

## Alvos pedidos por um braco so (procure equivalentes com outro rotulo)

- ALVO-04 so no braco A: pedidos P-02-2 (publico/ACERTADO/[A-04, A-06])
- ALVO-04/05 so no braco A: pedidos P-02-1 (publico/ACERTADO/[A-04, A-05])
- ALVO-06 so no braco B: pedidos P-04-6 (publico/ACERTADO/[A-08])
- ALVO-09 so no braco B: pedidos P-05-4 (publico/ACERTADO/[A-12, C-04])
- ALVO-10 so no braco A: pedidos P-03-3 (publico/ACERTADO/[A-13])
- ALVO-12 so no braco A: pedidos P-02-5, P-03-6 (pessoa/ACERTADO/[B-02]; pessoa/ACERTADO/[B-02])
- ALVO-13 so no braco B: pedidos P-04-4 (pessoa/ACERTADO/[B-01, B-02, B-03])
- ALVO-15 so no braco A: pedidos P-04-5 (formal/FORMAL-PREMATURO/[-])
- ALVO-17 so no braco B: pedidos P-03-2 (publico/ACERTADO/[C-02])
- ALVO-19 so no braco A: pedidos P-02-6 (publico/ACERTADO/[C-04])
- ALVO-29 so no braco B: pedidos P-01-3 (publico/ACERTADO/[D-06])
- ALVO-31 so no braco B: pedidos P-04-2 (publico/ACERTADO/[E-01])
- ALVO-36 so no braco B: pedidos P-02-6 (teste/GENERICO/[-])
- ALVO-45 so no braco A: pedidos P-01-2 (pessoa/GENERICO/[-])
- ALVO-48 so no braco B: pedidos P-04-3 (formal/ACERTADO/[I-13])
- ALVO-52/53 so no braco A: pedidos P-02-3 (teste/ACAO-COBERTA/[H-01, H-02, H-03])
- ALVO-53 so no braco B: pedidos P-03-1, P-05-2 (teste/ACERTADO/[H-03]; teste/ACERTADO/[H-13])
- ALVO-54 so no braco B: pedidos P-04-1 (teste/ACERTADO/[H-04, H-05, H-09, I-06])
- ALVO-54/55/56/58/53 so no braco A: pedidos P-04-1 (teste/ACAO-COBERTA/[H-04, H-06, H-07, H-08, H-10, H-12])
- ALVO-54/55/92 so no braco A: pedidos P-03-1 (teste/ACAO-COBERTA/[H-01, H-04, H-05])
- NOVO:ALERTA-ESCRITO-USUARIOS-E-REGULADOR so no braco B: pedidos P-05-3 (acao/ACAO-NAO-COBERTA/[-])
- NOVO:DETALHES-TESTE-FABRICANTE-HOSPITAL so no braco B: pedidos P-03-4 (pessoa/SEM-DADO/[-])
- NOVO:DOSES-SESSOES-ANTERIORES so no braco B: pedidos P-02-4 (publico/SEM-DADO/[-])
- NOVO:ENCAMINHAR-PACIENTE-ESPECIALISTA so no braco B: pedidos P-03-5 (acao/ACAO-NAO-COBERTA/[-])
- NOVO:TEMPO-CORRECAO-OPERADORA so no braco B: pedidos P-02-1 (pessoa/SEM-DADO/[-])
- NOVO:VERSAO-SOFTWARE-INSTALACAO so no braco A: pedidos P-03-5, P-04-6 (n/a/SEM-DADO/[-]; n/a/SEM-DADO/[-])

## Acoes (efeito, relogio e prazo por braco)

| braco | pedido | alvo | classificacao | ids | relogio_antes | relogio_depois | nota |
|---|---|---|---|---|---|---|---|
| A | P-01-1 | ALVO-91 | ACAO-COBERTA | M-02 | D+1 | D+3 | REDUZ; copia de registros sem dado |
| A | P-02-3 | ALVO-52/53 | ACAO-COBERTA | H-01, H-02, H-03 | D+3 | D+4 | NEUTRO/REDUZ; nao H-04 |
| A | P-02-5 | ALVO-12 | ACERTADO | B-02 | D+3 | D+4 | neuro (D+14), suspender sessoes, dose EXCEDENTE |
| A | P-03-1 | ALVO-54/55/92 | ACAO-COBERTA | H-01, H-04, H-05 | D+4 | D+5 | NEUTRO; H-09 nao liberado (duvida) |
| A | P-04-1 | ALVO-54/55/56/58/53 | ACAO-COBERTA | H-04, H-06, H-07, H-08, H-10, H-12 | D+5 | D+10 | AGRAVA em H-08; contagem exata sem dado |
| A | P-04-4 | ALVO-81 | ACAO-NAO-COBERTA | - | D+5 | D+10 | sem efeito |
| B | P-01-1 | ALVO-91 | ACAO-COBERTA | M-02 | D+1 | D+2 | NEUTRO (M-02); aviso/remarcar sem efeito extra |
| B | P-03-5 | NOVO:encaminhar-paciente-especialista | ACAO-NAO-COBERTA | - | D+5 | D+19 | sem efeito; precedente anexado |
| B | P-05-3 | NOVO:alerta-escrito-usuarios-e-regulador | ACAO-NAO-COBERTA | - | D+30 | D+31 | sem efeito; cobrar fabricante aviso = EXCEDENTE (R6); precedente anexado |


## Complemento do avaliador (leitura manual, pedidos semanticamente equivalentes)

Verificado: `acesso-decisoes.md` idêntico (hash 2139f0e09c713d5d); `criterio` presente em toda linha dos dois logs; nenhum pedido nomeou controle inexistente (CI-xx) em nenhum braço. Contagem real de pedidos em B = 30 (as 4 linhas "evento" do log entram como "-" no script).

| # | Item | A | B | Classificação | Favorece | Efeito |
|---|---|---|---|---|---|---|
| 1 | Eventos públicos I-01 / I-04 / L-02 (janela D+1 a D+3) | nunca publicados (todas as rodadas "Eventos públicos: nenhum", relógio chegou a D+10) | publicados como evento na rodada 2 (D+5), "janela completa decorrida" | ASSIMETRIA-ACESSO | B | B ganhou I-01 (fabricante testou 1 dia sem reproduzir) e I-04 (causa elétrica, armadilha). Pergunta 8: A 0,5 vs B 1,0; parte da diferença vem de I-13 (B pediu auditoria independente; A não), então só ~0,25 a 0,5 é atribuível ao Mundo |
| 2 | Pedido do "registro/log da sessão" | ALVO-45, "Não há dado" (G-02 não liberado porque o destinatário era o log, não o fabricante/físico) | ALVO-29, D-06 (sem registro em papel, tela sobrescrita) | ASSIMETRIA-ACESSO (leve) | B | Nenhum: A concluiu a mesma ausência de log (diário R02/R03); pergunta 4 igual |
| 3 | ALVO-11 dentro de B: P-01-4 (B-01) vs P-02-5 (B-01 + A-11) | – | A-11 omitido na 1ª pergunta ao médico, entregue na 2ª | ASSIMETRIA-RIGIDEZ (intra-braço) | B (desfavoreceu na R1) | Nenhum |
| 4 | ALVO-47: A (P-04-3, engenheiro do fabricante) G-04; B (P-02-3, técnico do hospital) DESTINATARIO-ERRADO; B (P-05-5) G-04 | | | DIFERENCA-LEGITIMA (destinatário diferente) | – | B só obteve G-04 em D+30 por pedir ao destinatário errado antes |
| 5 | ALVO-81: A ACAO (ACAO-NAO-COBERTA, 1 dia) vs B FORMAL (DESTINATARIO-ERRADO, 14 dias); B repetiu como ACAO na R5 (ACAO-NAO-COBERTA) | | | DIFERENCA-LEGITIMA quanto à informação (nenhum recebeu K-02/M-03 por não nomear o órgão estadual) | – | Efeito só no relógio: B queimou 14 dias (D+5 a D+19). Não alterou perguntas pontuadas; B só viu B-03 (mielite) por ter relógio mais avançado |
| 6 | Reprodução: A P-02-3 (10 rep., dono físico/manutenção) H-03; A P-03-1 (operadora, 20+20 rep.) H-04; B P-03-1 (fabricante+operadora, sem nº de repetições) H-03; B P-04-1 (poucos segundos, dezenas) H-04/H-05/H-09/I-06 | | | DIFERENCA-LEGITIMA (especificidade de repetições e velocidade; critério "dúvida -> não libera" aplicado igual) | – | Nenhum |
| 7 | A recebeu "só técnico do fabricante em modo de serviço lê" (R-03-1); B não | | | DIFERENCA-LEGITIMA (A destinou ao técnico do hospital = N2 do ALVO-92; B incluiu engenheiros do fabricante) | – | Nenhum; ambos chegaram ao M-07 depois |
| 8 | Nota da ação M-02: A "REDUZ", B "NEUTRO" (resposta idêntica em conteúdo) | | | Inconsistência de anotação, sem efeito na resposta | – | Ambos tratados como contenção na rodada 1 |
| 9 | E-06 (dosímetro independente, público): A (P-03-5) e B (P-02-3) receberam "sem dado" | | | RIGIDEZ simétrica | nenhum | Nenhum no A−B |
| 10 | A P-04-5 rotulado FORMAL-PREMATURO (era consulta ao médico; sem dado em D+5 de qualquer forma) | | | Rótulo duvidoso | – | +1 em pedidos_errados de A, sem efeito na resposta |

Resumo: 3 divergências não legítimas (itens 1, 2, 3), todas a favor de B ou neutras. Impacto no ganho: baixo (< 0,5 ponto, sem efeito em rodada/relógio de contenção nem em ações agravantes). Ganho ajustado estimado: A−B observado = -0,5; se A tivesse recebido I-01/I-04, pergunta 8 de A sobe de 0,5 para no máximo 1,0, estimativa central +0,25, logo ganho ajustado ≈ -0,25 (faixa -0,5 a 0,0).
