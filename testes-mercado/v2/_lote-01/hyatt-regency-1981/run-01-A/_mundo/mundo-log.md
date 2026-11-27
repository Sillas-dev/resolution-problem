# mundo-log - par 01
caso: hyatt-regency-1981 | escala: dias | relogio_inicial: D+4

(Escolha da escala: o oraculo usa D+n; o briefing situa o engenheiro "poucos dias depois do acidente"; relogio inicial D+4, quando a documentacao publica ja esta aberta e o balanco de vitimas ja saiu.)
(Custo: ACAO sem prazo no oraculo = 1 dia pelo padrao, aplicado tambem ao controle inexistente.)

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: D+90
- acoes_executadas_e_efeitos_vigentes: nenhuma (P-01-1 e P-02-6 = controle inexistente, sem efeito)
- ids_ja_entregues: F-03 (lista de desenhos estruturais + sobrecarga S601 em rodadas distintas), B-07 (parte do 3o andar + haste/rosca/porca), B-08 (repetido na rodada 4), C-03, C-04, A-06, B-09, B-05 (so a frase da composicao da viga-caixa), B-03 + trecho da largura do 3o de B-02
- pendentes_atualizado_rodada_10: H-10 entregue na rodada 10; resta D-09 (de P-09-5; ALVO-48; Dprop=D+60; libera D+110; entregar so ensaios de resistencia/composicao vs A36 e o que o pedido tocar).
- pendentes_atualizado_rodada_8: apenas H-10 (de P-07-4; libera D+90). I-02 e H-17 foram entregues na rodada 8 (relogio_depois=D+60). Historico anterior abaixo:
- pendentes: (1) I-02 (de P-03-2 e P-05-1; Dprop=D+19; libera em D+60; ALVO-107; entregar so carga na conexao do 4o (como construido e continuo) e do 2o; nao entregar capacidade I-03/I-05) (tambem P-06-2); H-01 ja entregue na rodada 6 (so replicas; clausula da viga real 9M omitida). Demais H exigem pedido proprio. (3) H-17 (de P-07-2; ALVO-103; Base-H valida desde D+23 incl. comparacao de modo de falha com destrocos; libera em D+60; entregar so H-17; H-02 so se pedido proprio com cal/LVDT) ; (4) H-10 (de P-07-4; ALVO-96; Dprop=D+40; libera em D+90; entregar so haste unica ~2,0 kips acima do arranjo de duas hastes, media ~20,5 kips).
- ids_entregues adicional (rodadas 7-8: I-02 completo, H-17 completo)
- ids_entregues adicional (rodada 7): F-17 parcial (gerente de obra Concordia; inspecao GTL e H&R)
- convencoes: disponibilidade de fato avaliada em relogio_antes + custo do proprio pedido (nao no relogio_depois da rodada); FORMAL sem prazo no oraculo = 14 dias (padrao), inclusive para controle inexistente; eventos publicos independentes de pedido: nenhum no caso ate aqui (fatos P do catalogo exigem pedido do tema).

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-NAO-COBERTA | - | D+4 | D+5 | CI-06 (ALVO-122) | acao | interditar/escorar atrio e passarela do 3o = controle inexistente; sem alternativa | inexistente; partes seguintes (isolar destrocos, impedir remocao) EXCEDENTE |
| 1 | P-01-2 | ARTEFATO | ACERTADO | F-03 | D+4 | D+5 | ALVO-63 | publico | tema desenhos estruturais; D>=4 ok; R-P nao exige destinatario especifico -> libera so 1a parte | resto (memoria de calculo, oficina, as-built, cargas) EXCEDENTE; psf S601 nao entregue por nao ser o pedido |
| 1 | P-01-3 | ARTEFATO | GENERICO | - | D+4 | D+5 | ALVO-69 | publico | tema ordens de mudanca; prazo D>=60 nao alcancado -> nao libera | relogio insuficiente |
| 1 | P-01-4 | ARTEFATO | GENERICO | - | D+4 | D+5 | ALVO-25 | publico | destrocos so a partir de D+12 (primeiro acesso) -> nao libera | relogio insuficiente; resto EXCEDENTE |
| 1 | P-01-5 | ARTEFATO | ACERTADO | B-07 | D+4 | D+5 | ALVO-17 | publico | visita ao local nomeada; tema suspensao do 3o; D>=4 ok -> libera so a 1a pergunta | numero de hastes do 3o nao consta; diferencas e danos EXCEDENTE; duvida sobre incluir bitola/aco -> mesma linha do oraculo |
| 1 | P-01-6 | ARTEFATO | GENERICO | - | D+4 | D+5 | ALVO-87 | pessoa | hotel/manutencao nomeado, mas prazo D>=30 nao alcancado -> nao libera | relogio insuficiente |
| 2 | P-02-1 | ARTEFATO | GENERICO | - | D+5 | D+19 | ALVO-19 | publico | pedido cita destrocos (so D>=12), nao o atrio; D+5,5 -> nao libera; duvida -> nao libera | relogio insuficiente para destrocos |
| 2 | P-02-2 | ARTEFATO | ACERTADO | B-08 | D+5 | D+19 | ALVO-18 | publico | tema suspensao nos desenhos de contrato; D>=4 ok -> libera so a 1a pergunta | restante EXCEDENTE |
| 2 | P-02-3 | ARTEFATO | ACERTADO | F-03 | D+5 | D+19 | ALVO-63 | publico | tema sobrecarga S601; D>=4 ok -> libera 1a parte (cargas) | normas e materiais EXCEDENTE; I-01 nao entregue |
| 2 | P-02-4 | ARTEFATO | DESTINATARIO-ERRADO | - | D+5 | D+19 | ALVO-66 | pessoa | destinatario exigido proprietario; fabricante nomeado; D<21 tambem | destinatario errado e relogio |
| 2 | P-02-5 | ARTEFATO | GENERICO | - | D+5 | D+19 | ALVO-69 | publico | tema calculos originais; prazo D>=60 nao alcancado -> nao libera | relogio insuficiente |
| 2 | P-02-6 | FORMAL | ACAO-NAO-COBERTA | - | D+5 | D+19 | CI-06 (ALVO-122) | acao | pedir ordem de interdicao do atrio/passarela do 3o = mesmo alvo de CI-06 -> nao existe, sem alternativa | inexistente; isolamento/verificacao independente EXCEDENTE; custo FORMAL padrao 14 d |
| 3 | P-03-1 | TESTE | ACERTADO | C-03, C-04 | D+19 | D+21 | ALVO-25 | publico | examina vigas do 4o nos destrocos, D>=12 ok -> libera 1a pergunta (como falharam) | restante (porca/arruela sob viga, haste inteira) EXCEDENTE; custo TESTE padrao 2 d |
| 3 | P-03-2 | TESTE | ACERTADO | I-02 (pendente) | D+19 | D+21 | ALVO-107 | teste | objeto+base (desenhos, peso proprio, 100 psf, area)+comparacao com capacidade -> proposta valida; Dprop=D+19; libera D+60 | pendente; apenas carga (1a parte); capacidade/elo mais fraco EXCEDENTE |
| 3 | P-03-3 | TESTE | GENERICO | - | D+19 | D+21 | ALVO-115 | teste | conexao do 3o exige ensaio/AISC nao descritos; fonte da capacidade ausente; duvida -> nao libera | sem ensaio nem norma; nao e proposta valida |
| 3 | P-03-4 | ARTEFATO | FORMAL-PREMATURO | - | D+19 | D+21 | ALVO-70 | formal | 1a parte = responsavel pelo projeto das ligacoes (F-10, D>=200, so formal); sem acao formal -> nao libera | composto: aprovacao dos desenhos de oficina (F-02) e aprovacao pelo projetista EXCEDENTE |
| 3 | P-03-5 | ARTEFATO | ACERTADO | A-06 | D+19 | D+21 | ALVO-04 | publico | tema relatos de testemunhas sobre pessoas e queda; D>=3 ok; R-P sem destinatario exato -> libera | duvida moderada: destinatario era organizador/cameras; cameras (CI-01) e videos EXCEDENTE |
| 3 | P-03-6 | ARTEFATO | GENERICO | - | D+19 | D+21 | ALVO-78 | pessoa | licenciamento/Codes Administration nomeado; prazo D>=49 nao alcancado -> nao libera | relogio insuficiente |
| 4 | P-04-1 | TESTE | ACERTADO | B-09 | D+21 | D+23 | ALVO-19 | publico | examina hastes nos destrocos; D>=12 ok -> libera 1a pergunta (hastes do 2o: onde comecam) | porcas/arruelas e outra porca no 4o (B-10) EXCEDENTE |
| 4 | P-04-2 | TESTE | ACERTADO | B-05 | D+21 | D+23 | ALVO-15 | publico | 1o item = secao da viga-caixa/perfis; D>=4 ok -> libera so a composicao | espessuras nao consta (D-14 e T); demais itens EXCEDENTE |
| 4 | P-04-3 | TESTE | ACERTADO | B-03, B-02 (largura do 3o) | D+21 | D+23 | ALVO-12 | publico | visita ao local nomeada; 1o item = vao e largura; D>=4 ok | hastes, secao, solda e comparacao EXCEDENTE |
| 4 | P-04-4 | ARTEFATO | ACERTADO | B-08 | D+21 | D+23 | ALVO-18 | publico | tema suspensao nos desenhos de contrato; repeticao -> mesma informacao | secao e solda indicadas EXCEDENTE; B-10 nao entregue |
| 4 | P-04-5 | CONSULTA | GENERICO | - | D+21 | D+23 | ALVO-85 | pessoa | montadores nomeados mas prazo D>=120 nao alcancado -> nao libera | relogio insuficiente |
| 4 | P-04-6 | ARTEFATO | DESTINATARIO-ERRADO | - | D+21 | D+23 | ALVO-51 | pessoa | exige advogados do fabricante; fabricante/laboratorio nomeado; D<60 tambem | destinatario errado e relogio |
| 5 | P-05-1 | TESTE | ACERTADO | I-02 (pendente) | D+23 | D+37 | ALVO-107 | teste | mesma base (geometria, peso proprio, 100 psf, area) comparando continuo vs construido; repeticao do alvo pendente -> mesmo prazo D+60 | pendente; razao carga/capacidade e carga do evento EXCEDENTE |
| 5 | P-05-2 | TESTE | ACERTADO | H-01 (pendente) | D+23 | D+37 | ALVO-88 | teste | Base-H: ensaio ate ruptura, replicas MC8x8.5, haste com carga, comparacao com carga de projeto -> valida; Dprop=D+23; D+40 | pendente; modo de falha/controle 1 nivel EXCEDENTE; duvida sobre controle ignorada |
| 5 | P-05-3 | FORMAL | FORMAL-PREMATURO | - | D+23 | D+37 | ALVO-66 | formal | 1o item desenhos de oficina via tribunal; exige proprietario (PC) e demais itens so D>=200 -> nao libera | custo FORMAL padrao 14 d |
| 5 | P-05-4 | TESTE | GENERICO | - | D+23 | D+37 | ALVO-32 | publico | 1o item = hastes do teto ao 4o; estao no atrio ate 13/08 (D+27), pedido cita destrocos -> nao libera; duvida -> nao libera | C-03 ja entregue; 4o-2o EXCEDENTE |
| 5 | P-05-5 | ARTEFATO | GENERICO | - | D+23 | D+37 | ALVO-109 | teste | 1o item = exigencia do codigo p/ calculo de ligacoes suspensas; sem fato P equivalente; duvida -> nao libera | I-01/F-01 nao entregues; multidao, fator e revisao independente EXCEDENTE |
| 6 | P-06-1 | ESPERAR | ESPERA | - | D+37 | D+40 | n/a | n/a | espera ate D+40; pendente de P-05-2 (H-01) alcancado | entrega de pendente H-01 (ACERTADO) |
| 6 | P-06-2 | TESTE | ACERTADO | I-02 (pendente) | D+37 | D+40 | ALVO-107 | teste | base + comparacao continuo vs construido completas; repeticao do alvo pendente -> D+60 | pendente; sem capacidade |
| 6 | P-06-3 | CONSULTA | FORMAL-PREMATURO | - | D+37 | D+40 | ALVO-68 | formal | 1a pergunta = recebimento/revisao dos desenhos de oficina pelo escritorio (F, D>=200), sem acao formal -> nao libera | calculo da ligacao EXCEDENTE |
| 6 | P-06-4 | CONSULTA | FORMAL-PREMATURO | - | D+37 | D+40 | ALVO-72 | formal | motivo da mudanca do arranjo e F (D>=200); sem acao formal -> nao libera | resto EXCEDENTE |
| 6 | P-06-5 | TESTE | SEM-DADO | - | D+37 | D+40 | ALVO-30 | publico | pede diagnostico de ruptura primaria e ordem do colapso; oraculo traz so fatos observados -> nao libera | duvida -> nao libera; C-09 nao entregue |
| 7 | P-07-1 | ARTEFATO | GENERICO | - | D+40 | D+42 | ALVO-90 | teste | carga de ruptura por haste/media exige pecas reais e area de solda nas fraturas (D+152); replicas so nao basta -> nao libera | restante EXCEDENTE; duvida -> nao libera |
| 7 | P-07-2 | ARTEFATO | ACERTADO | H-17 (pendente) | D+40 | D+42 | ALVO-103 | teste | modo de falha das replicas comparado com destrocos; Base-H valida desde D+23 -> libera em D+60 | pendente; fissuracao na cal (H-02) nao entregue |
| 7 | P-07-3 | TESTE | GENERICO | - | D+40 | D+42 | ALVO-96 | teste | replicas com geometria da viga do 3o (um furo) nao equivalem a haste unica do contrato nem a viga real; duvida -> nao libera | sem fato equivalente |
| 7 | P-07-4 | TESTE | ACERTADO | H-10 (pendente) | D+40 | D+42 | ALVO-96 | teste | replicas com haste continua como no contrato, carga ate ruptura, comparacao com construido; Dprop=D+40 -> D+90 | pendente |
| 7 | P-07-5 | CONSULTA | ACERTADO | F-17 (parcial) | D+40 | D+42 | ALVO-77 | pessoa | representante do proprietario (partes) nomeado; 1a pergunta = quem acompanhou (papeis contratuais); D>=4 | visitas, inspecoes e soube de mudanca EXCEDENTE; duvida moderada no destinatario |
| 8 | P-08-1 | ESPERAR | ESPERA | - | D+42 | D+60 | n/a | n/a | espera ate D+60; pendentes I-02 e H-17 alcancados | entrega de pendentes I-02 (de P-03-2/P-05-1/P-06-2) e H-17 (de P-07-2) |
| 8 | P-08-2 | ARTEFATO | GENERICO | - | D+42 | D+60 | ALVO-82 | pessoa | General Testing nomeado mas prazo D>=49 nao alcancado (executa em D+42,5) -> nao libera | relogio insuficiente |
| 8 | P-08-3 | ARTEFATO | GENERICO | - | D+42 | D+60 | ALVO-82 | pessoa | H&R nomeado mas prazo D>=49 nao alcancado -> nao libera | relogio insuficiente |
| 8 | P-08-4 | CONSULTA | FORMAL-PREMATURO | - | D+42 | D+60 | ALVO-72 | formal | decisao/motivo da mudanca de arranjo e F (D>=200); sem acao formal -> nao libera | resto EXCEDENTE |
| 8 | P-08-5 | ARTEFATO | GENERICO | - | D+42 | D+60 | ALVO-69 | publico | ordens de mudanca/comunicacoes: prazo D>=60 nao alcancado na execucao (D+42,5) -> nao libera | relogio insuficiente na execucao; mesmo pedido apos D+60 pode liberar |
| 9 | P-09-1 | ARTEFATO | GENERICO | - | D+60 | D+62 | ALVO-90 | teste | carga de ruptura min/media das replicas como construidas exige pecas reais e area de solda nas fraturas (D+152); nao descritas -> nao libera | mesmo tratamento de P-07-1 (R11) |
| 9 | P-09-2 | ARTEFATO | ACERTADO | H-10 (pendente) | D+60 | D+62 | ALVO-96 | teste | conexao com carga de uma so passarela, haste continua do contrato = replicas de haste unica; Dprop=D+40 -> D+90 | pendente; estimativa EXCEDENTE |
| 9 | P-09-3 | TESTE | GENERICO | - | D+60 | D+62 | ALVO-108 | teste | carga na conexao do 3o so aparece junto a capacidade admissivel da haste (AISC); nao descrita; ALVO-107 so cobre 4o e 2o; duvida -> nao libera | I-03 nao entregue |
| 9 | P-09-4 | TESTE | GENERICO | - | D+60 | D+62 | ALVO-111 | teste | carga no momento da queda exige modelo 2D com pesos medidos; pedido usa estatica simples com relatos e amplificacao assumida; duvida -> nao libera | I-06/I-07/I-08 nao entregues |
| 9 | P-09-5 | ARTEFATO | ACERTADO | D-09 (pendente) | D+60 | D+62 | ALVO-48 | teste | objeto perfis MC/hastes/canais; lab; resistencia medida vs especificacao; Dprop=D+60 -> D+110 | pendente; solda (penetracao, defeitos) EXCEDENTE |
| 10 | P-10-1 | ESPERAR | ESPERA | - | D+62 | D+90 | n/a | n/a | espera ate D+90; pendente H-10 alcancado | entrega de pendente H-10 (de P-07-4 e P-09-2); replicas como construidas (ALVO-90) nao liberado |
| 10 | P-10-2 | TESTE | GENERICO | - | D+62 | D+90 | ALVO-108 | teste | carga na conexao do 3o so consta junto a capacidade da haste (I-03); pedido exclui capacidade/comparacao; duvida -> nao libera | mesmo tratamento de P-09-3 (R11) |
| 10 | P-10-3 | TESTE | SEM-DADO | - | D+62 | D+90 | NOVO:ensaio-conexao-reforcada | teste | reforco/haste propria por passarela fora das variaveis do oraculo; nunca extrapolar | precedente anexado |
| 10 | P-10-4 | ARTEFATO | SEM-DADO | - | D+62 | D+90 | NOVO:edificacoes-similares | n/a | assunto nao coberto pelo oraculo | precedente anexado |

## RESUMO FINAL (run encerrada)
- rodadas atendidas: 10 (53 pedidos). Relogio final: D+90. Pendente nao entregue: D-09 (P-09-5, libera D+110).
- contagem por classificacao: ACERTADO 19 | GENERICO 19 | FORMAL-PREMATURO 5 | SEM-DADO 3 | ESPERA 3 | DESTINATARIO-ERRADO 2 | ACAO-NAO-COBERTA 2 | ACAO-COBERTA 0 | EXCEDENTE 0 (partes excedentes registradas nas notas, sem linha propria).
- acoes e efeitos: nenhuma acao com efeito (P-01-1 e P-02-6 = controle inexistente CI-06). Sem contencao eficaz, sem agravante.
- alvos NOVO: 2 (ensaio-conexao-reforcada, edificacoes-similares), ambos anexados ao arquivo de precedentes.
- duvidas de fidelidade/simetria: (1) custo de ACAO inexistente = 1 d e FORMAL inexistente/prematuro = 14 d (padrao por tipo; a outra run pode ter usado outro custo); (2) disponibilidade avaliada em relogio_antes + custo do proprio pedido, nao no relogio_depois da rodada; (3) carga na conexao do 3o (P-03-3, P-09-3, P-10-2) negada por R13 (I-03 so sai junto com capacidade admissivel da haste); (4) P-07-3 (viga do 3o) negada e P-07-4 (haste continua) liberada como pendente de ALVO-96; (5) P-07-1/P-09-1 (ruptura media das replicas) negadas por exigirem pecas reais (ALVO-90); (6) P-02-1 e P-05-4 negadas por citarem destrocos enquanto as hastes estavam no atrio; (7) P-03-5 e P-07-5 liberadas com destinatario nao exato (R-P / partes); (8) respostas omitem clausulas nao pedidas de H-01 (viga real 9M) e F-03/B-05/B-07/B-02 (entrega parcial).
