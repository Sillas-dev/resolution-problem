# mundo-log - par 32
caso: vw-dieselgate-2014 | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que os dados da campanha em estrada chegam e o briefing e entregue, antes de qualquer contato com fabricante ou reguladores

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+46d
- acoes_executadas_e_efeitos_vigentes: nenhuma (P-02-4 sem efeito, ACAO-NAO-COBERTA)
- ids_ja_entregues: C-01, C-02, C-04, B-08, B-03 (parcial: motor aquecido), J-03, D-01, D-02, D-04, F-02 (so A)
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ARTEFATO | ACERTADO | C-01, C-02, C-04, B-08, B-03 (so motor aquecido) | T0+0d | T0+2d | ALVO-10 (+ALVO-14, ALVO-11, ALVO-08) | publico | tema tocado; relogio ok; entrega so partes perguntadas; carga/aceleracao sem dado | - | - | - | tratado como 1 componente (1 pergunta, lista de variaveis) |
| 1 | P-01-2 | TESTE | DESTINATARIO-ERRADO | - | T0+0d | T0+2d | ALVO-54 | teste | FTP-75 completo com CVS exige laboratorio de certificacao; lab universitario -> sem dado (custo sem dado teste 2d) | - | - | - | determinou custo da rodada |
| 1 | P-01-3a | CONSULTA | SEM-DADO | - | T0+0d | T0+2d | NOVO:dados-proprios-regulador-em-uso | pessoa | regulador nomeado=sim; oraculo sem dado de uso real do regulador; precedente herdado seguido | - | - | - | sem anexo (precedente existente) |
| 1 | P-01-3b | CONSULTA | ACERTADO | J-03 | T0+0d | T0+2d | ALVO-23 | publico | tema exigencia de estrada para leves; relogio ok; resultados da verificacao sem dado | - | - | - | |
| 1 | P-01-3c | CONSULTA | EXCEDENTE | - | T0+0d | T0+2d | n/a | n/a | 5o componente da rodada; limite 4 | - | - | - | custo 0 |
| 1 | P-01-4 | ACAO | EXCEDENTE | - | T0+0d | T0+2d | n/a | n/a | 6o componente da rodada; limite 4 | - | - | - | custo 0 |
| 2 | P-02-1 | TESTE | DESTINATARIO-ERRADO | - | T0+2d | T0+4d | ALVO-54 | teste | FTP-75 com referencia exige laboratorio de certificacao; lab universitario -> sem dado; equivalente a P-01-2 | - | - | - | custo sem dado teste 2d |
| 2 | P-02-2 | ARTEFATO | ACERTADO | D-01, D-02, D-04 | T0+2d | T0+4d | ALVO-07 (+ALVO-16, ALVO-35) | publico/pessoa | verificacoes e comparacao com CVS publicas; equipe de ensaio nomeada e erro do PEMS pedido -> libera | - | - | - | D-03 nao pedido, nao entregue |
| 2 | P-02-3 | TESTE | SEM-DADO | - | T0+2d | T0+4d | ALVO-60 | teste | so perfil gravado de R2 em B no rolo universitario coberto; aqui R3 em A -> sem dado | - | - | - | custo sem dado teste 2d |
| 2 | P-02-4 | ACAO | ACAO-NAO-COBERTA | - | T0+2d | T0+4d | NOVO:preservar-evidencia-e-sigilo | acao | sem AC no mapa para congelar veiculos/arquivar dados; precedente herdado seguido (sem anexo) | - | - | - | sem efeito; custo 1d |
| 3 | P-03-1 | TESTE | SEM-DADO | - | T0+4d | T0+32d | NOVO:dinamometro-certificacao-perfil-gravado-de-rota | teste | lab de certificacao correto, mas perfil gravado de rota nao coberto (so perfil nao padrao de mesma intensidade); precedente herdado; duvida -> nao libera | - | - | - | custo sem dado teste 2d; sem anexo |
| 3 | P-03-2 | TESTE | SEM-DADO | - | T0+4d | T0+32d | NOVO:dinamometro-perfil-perturbado-percentual | teste | NEDC repetido e perfil deslocado/variado em percentual nao cobertos; precedente herdado | - | - | - | tratado como 1 componente (desenho base+variante); custo 2d; sem anexo |
| 3 | P-03-3 | ARTEFATO | SEM-DADO | - | T0+4d | T0+32d | NOVO:aecd-declarados-dos-modelos | pessoa | oraculo so traz regra publica, nao o documento do fabricante; precedente herdado; duvida -> nao libera | - | - | - | custo 0,5d; sem anexo |
| 3 | P-03-4 | TESTE | ACERTADO | F-02 (so A) | T0+4d | T0+32d | ALVO-54 | teste | objeto A, lab de certificacao com CVS, FTP-75 padrao, comparacao com limite descritos; prazo 28d cumprido | - | - | - | determinou custo da rodada (28d) |
| 4 | P-04-1 | TESTE | SEM-DADO | - | T0+32d | T0+46d | ALVO-58 | teste | perfil FTP-75 em pista plana descrito, mas "partida a frio conforme o ciclo" (estrada a frio sem dado) deixa condicao ambigua; duvida -> nao libera | - | - | - | custo sem dado teste 2d; ponto de simetria: sem a clausula de partida a frio liberaria F-06 |
| 4 | P-04-2 | TESTE | SEM-DADO | - | T0+32d | T0+46d | ALVO-61 | teste | log continuo de PIDs em estrada com comparacao e PID de atuacao/dosagem: nao mapeia G-02 (log em estrada sem dado) | - | - | - | custo sem dado teste 2d |
| 4 | P-04-3 | FORMAL | FORMAL-PREMATURO | - | T0+32d | T0+46d | ALVO-39 / IF0 | formal | sem entrega formal de dados e relatorio aos reguladores (ALVO-43 nao liberado); engenheiro sem poder de intimacao | - | - | - | custo sem dado formal 14d; determinou custo da rodada |
| 4 | P-04-4 | ARTEFATO | SEM-DADO | - | T0+32d | T0+46d | NOVO:resultados-preexistentes-dinamometro-ciclos-nao-oficiais | pessoa | lab de certificacao nomeado, mas oraculo so tem esses resultados como ensaio novo, nao acervo; precedente anexado | - | - | - | custo 0,5d |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
