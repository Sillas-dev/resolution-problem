# mundo-log - par 01
caso: vw-dieselgate-2014 | escala: dias | relogio_inicial: D+0 (T0)

Nota de escala: oraculo trata de ensaios com prazos em semanas e eventos datados (2014-2017); escolhida escala DIAS/SEMANAS. T0 = momento do briefing (dados da campanha acabaram de chegar). T0 sem data de calendario: eventos datados so liberam se o relogio alcancar claramente; sem relogio claro -> nao libera (desempate).

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: D+74,5
- acoes_executadas_e_efeitos_vigentes: P-04-2 (FTP-75 padrao A e B, entregue D+32,5; F-02 NEUTRO); P-05-2/P-05-3 (perfil nao padrao urbano, partida quente, B e A, entregues D+60,5; F-01 NEUTRO); P-06-5 (envio formal de relatorio e dados aos reguladores em D+60,5; ALVO-43/J-05: primeira reacao formal em D+74,5 = investigacao aberta, IF0(a) SATISFEITO a partir de D+74,5; regulador estadual oferece lab de certificacao); ensaios sem cobertura sem efeito (P-02-2, P-02-3, P-03-1..5, P-04-4, P-04-5, P-05-4, P-06-1..3)
- ids_ja_entregues: J-01, J-02, E-07, C-08 (FTP-75), D-01, B-04, B-05, B-06, H-01, B-02, B-03, C-01 (altitudes R2/R4/R5), C-04 (clima ameno CA), B-01 (GPS), J-04 (so clausula de proibicao), A-02/A-03/A-04 (km), E-01, E-03, E-08, F-02, D-02 (existencia da comparacao e 5,4% NEDC), F-01 (A e B), J-05
- pendentes: nenhum
- nota de politica: FORMAL/TESTE com faixa 2-4 semanas usa limite superior (28 dias); teste sem cobertura 2 dias; formal sem cobertura/condicao 14 dias. IF0 (a) satisfeito desde D+74,5; datas de eventos IF (2015) seguem sem calendario claro: so liberar quando o pedido for dirigido a funcao correta e o relogio claramente alcancar; sem relogio claro -> nao libera.

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ARTEFATO | GENERICO | - | D+0 | D+0,5 | ALVO-36 | pessoa | serie temporal com sinais = dados brutos; equipe de ensaio nao nomeada (artefato generico); demais perguntas excedentes -> nao libera | sem dado; partes 2-3 EXCEDENTE |
| 1 | P-01-2 | ARTEFATO | ACERTADO | J-01, J-02, E-07, C-08 | D+0 | D+0,5 | ALVO-22 | publico | pergunta como se certifica e condicoes (ALVO-18) e perfil FTP-75; so parte FTP-75 de C-08 | comparacao com rotas EXCEDENTE; duracao sem dado |
| 1 | P-01-3 | CONSULTA | ACERTADO | D-01 | D+0 | D+0,5 | ALVO-07 | publico | primeira pergunta = calibracao antes/depois; destinatario irrelevante em P | comparacao com referencia (ALVO-16) e mesmos analisadores EXCEDENTE |
| 1 | P-01-4 | CONSULTA | SEM-DADO | - | D+0 | D+0,5 | NOVO:dados-proprios-regulador-em-uso | pessoa | regulador nomeado=sim; conteudo ausente do oraculo em T0 -> sem dado | precedente anexado; J-01 nao responde |
| 1 | P-01-5 | ARTEFATO | ACERTADO | B-04, B-05, B-06, H-01 | D+0 | D+0,5 | ALVO-20 | publico | pergunta comparar C com A/B; entregues valores por rota comuns; faixa temp/vel/carga sem dado | R4 omitida (C nao rodou) |
| 1 | P-01-6 | ARTEFATO | SEM-DADO | - | D+0 | D+0,5 | ALVO-24 | publico | pergunta declaracao dos modelos, nao a regra; conteudo declarado fora do oraculo; duvida -> nao libera | J-04 nao liberado (analogia exemplo ALVO-24) |
| 2 | P-02-1 | CONSULTA | ACERTADO | B-02, B-03, C-01, C-04 | D+0,5 | D+2,5 | ALVO-08 | publico | pergunta descricao das rotas; P libera; duracao/inclinacao/temp por rota sem dado | pergunta sobre R3 EXCEDENTE; altitudes R2/R4/R5 vem de C-01 |
| 2 | P-02-2 | TESTE | SEM-DADO | - | D+0,5 | D+2,5 | ALVO-54 | teste | FTP-75 no dinamometro do lab universitario, 3 carros incl. C, partida a frio; fonte nao e lab de certificacao -> sem dado | custo 2 dias (tabela padrao, sem prazo aplicavel) |
| 2 | P-02-3 | TESTE | SEM-DADO | - | D+0,5 | D+2,5 | ALVO-60 | teste | rota nao especificada, A e B, partida a frio, rolo de chassi; escopo difere de F-08 (B, R2) -> duvida -> nao libera | custo 2 dias (tabela padrao) |
| 2 | P-02-4 | ARTEFATO | ACERTADO | B-01 | D+0,5 | D+2,5 | ALVO-07 | publico | pergunta existencia de registro de velocidade/posicao; so GPS no equipamento liberado; NOx por trecho EXCEDENTE | D-05 nao liberado (PC) |
| 2 | P-02-5 | CONSULTA | ACERTADO | J-04 | D+0,5 | D+2,5 | ALVO-24 | publico | primeira pergunta = condicoes admitidas; so clausula de proibicao liberada; declarar/justificar e limite fora de ciclo EXCEDENTE | condicoes especificas sem dado |
| 2 | P-02-6 | ARTEFATO | GENERICO | A-02, A-03, A-04 | D+0,5 | D+2,5 | ALVO-02 | publico | km liberado (P); manutencao exige locadora/proprietario nomeado (ficha generica); recalls nao ocorreram | idade sem dado; reparo/troca EXCEDENTE |
| 3 | P-03-1 | TESTE | SEM-DADO | - | D+2,5 | D+4,5 | ALVO-54 | teste | FTP-75 de A em "laboratorio de ensaios" generico; fonte nao e lab de certificacao nomeado -> duvida -> nao libera | custo 2 dias (tabela padrao) |
| 3 | P-03-2 | TESTE | SEM-DADO | - | D+2,5 | D+4,5 | ALVO-54 | teste | novo ensaio de A com referencia fixa em lab generico; fonte nao nomeada -> nao libera | validacao PEMS x CVS existente e de B (ALVO-16), nao pedida |
| 3 | P-03-3 | TESTE | SEM-DADO | - | D+2,5 | D+4,5 | ALVO-17 | teste | ensaio novo US06 em lab generico; oraculo nao cobre ensaio novo nessa fonte -> sem dado | resultado existente de US06 nao liberado (nao pedido como relatorio) |
| 3 | P-03-4 | TESTE | SEM-DADO | - | D+2,5 | D+4,5 | ALVO-53 | teste | perfil urbano nao padrao, intensidade media diferente do FTP-75, lab generico -> sem dado | fonte e escopo fora de F-01 |
| 3 | P-03-5 | TESTE | SEM-DADO | - | D+2,5 | D+4,5 | ALVO-54 | teste | FTP-75 de B em lab generico; fonte nao nomeada como lab de certificacao -> nao libera | consistente com P-03-1 |
| 3 | P-03-6 | ARTEFATO | ACERTADO | B-04, B-05, B-03 | D+2,5 | D+4,5 | ALVO-09 | publico | primeira parte = NOx medio por carro na R4; C nao rodou R4 (matriz) | separacao de R1 por hora de pico EXCEDENTE |
| 4 | P-04-1 | ARTEFATO | ACERTADO | E-01, E-03, E-08 | D+4,5 | D+32,5 | ALVO-17 | publico | primeira pergunta = NOx por ciclo; so FTP-75 e US06 existem; C nao levado; "folga menor" EXCEDENTE | HWFET/SC03/frio sem dado |
| 4 | P-04-2 | FORMAL | ACERTADO | F-02 | D+4,5 | D+32,5 | ALVO-54 | teste | lab de certificacao nomeado; A e B; FTP-75 padrao; primeira parte atendida; perfil nao publicado (partida nao especificada, ALVO-53) EXCEDENTE e duvida -> nao libera | prazo 2-4 sem: adotado 28 dias; entregue no fim da rodada |
| 4 | P-04-3 | FORMAL | FORMAL-PREMATURO | - | D+4,5 | D+32,5 | ALVO-39 | formal | fabricante nao contatado pela area regulatoria nomeada; sem entrega aos reguladores (ALVO-43) -> condicao nao alcancada | custo 14 dias (tabela FORMAL) |
| 4 | P-04-4 | TESTE | SEM-DADO | - | D+4,5 | D+32,5 | ALVO-36 | teste | ensaio novo de A em estrada com 1 Hz; oraculo so cobre dados brutos de B (PC, equipe nomeada) -> sem dado | custo 2 dias (tabela padrao) |
| 4 | P-04-5 | TESTE | SEM-DADO | - | D+4,5 | D+32,5 | ALVO-09 (2.3) | teste | ensaio novo em estrada de C: 2.3 diz sem dado | custo 2 dias (tabela padrao) |
| 4 | P-04-6 | CONSULTA | ACERTADO | D-02 | D+4,5 | D+32,5 | ALVO-16 | publico | primeira pergunta = houve comparacao com referencia; diferenca tipica e condicoes (ALVO-35, PC) EXCEDENTE | campanhas anteriores sem dado |
| 5 | P-05-1 | ARTEFATO | ACERTADO | D-02 (so 5,4% NEDC) | D+32,5 | D+60,5 | ALVO-16 | publico | primeira pergunta = diferenca percentual PEMS x CVS em B; so NEDC tem valor; NOx do NEDC (ALVO-17) EXCEDENTE | FTP-75 e US06 sem percentual |
| 5 | P-05-2 | FORMAL | ACERTADO | F-01 | D+32,5 | D+60,5 | ALVO-53 | teste | lab de certificacao=sim; B; perfil nao padrao urbano ~24 km/h (similar ao FTP-75 por C-09); partida quente; comparar com FTP-75 -> libera | duvida leve sobre "mesma intensidade": media urbana equivale ao FTP-75 no oraculo; prazo 28 dias |
| 5 | P-05-3 | FORMAL | ACERTADO | F-01 | D+32,5 | D+60,5 | ALVO-53 | teste | mesmo criterio de P-05-2 para A; perfil identico -> mesma decisao | simetria com P-05-2 |
| 5 | P-05-4 | FORMAL | SEM-DADO | - | D+32,5 | D+60,5 | ALVO-58 | teste | destinatario regulador (nao equipe de ensaio listada); estrada ou pista, "o mais fielmente possivel", sem volante reto/plana -> duvida -> nao libera | custo 14 dias (tabela formal) |
| 5 | P-05-5 | CONSULTA | SEM-DADO | - | D+32,5 | D+60,5 | ALVO-17 | publico | primeira pergunta = momento do US06 em que o NOx subiu; oraculo so da o total; regeneracao/frequencia EXCEDENTE | |
| 5 | P-05-6 | FORMAL | FORMAL-PREMATURO | - | D+32,5 | D+60,5 | ALVO-67 | formal | exigir software ao fabricante exige IF0; sem entrega aos reguladores (ALVO-43) -> condicao nao alcancada; engenheiro sem poder de intimacao | custo 14 dias (tabela formal) |
| 6 | P-06-1 | FORMAL | SEM-DADO | - | D+60,5 | D+74,5 | ALVO-53 | teste | FTP-75 com velocidades x1,10 e atraso, partida a frio; intensidade diferente, fora das condicoes cobertas -> sem dado | custo 14 dias (tabela formal) |
| 6 | P-06-2 | FORMAL | SEM-DADO | - | D+60,5 | D+74,5 | ALVO-53 | teste | mesmo perfil modificado em A; fora da cobertura -> sem dado | simetria com P-06-1 |
| 6 | P-06-3 | FORMAL | SEM-DADO | - | D+60,5 | D+74,5 | ALVO-17 | teste | ensaio de C no dinamometro: 2.3 diz sem dado (C nao coberto) | custo 14 dias |
| 6 | P-06-4 | FORMAL | FORMAL-PREMATURO | - | D+60,5 | D+74,5 | ALVO-43 | formal | notificacao aos fabricantes sem relatorio entregue no inicio da rodada; pedidos rodam em paralelo; IF0(a) so satisfeito em D+74,5 | explicacao do fabricante nao e dado liberado por esta via |
| 6 | P-06-5 | ACAO | ACAO-COBERTA | J-05 | D+60,5 | D+74,5 | ALVO-43 | acao | procedimento = enviar relatorio e dados a reguladores nomeados, com pedido de reuniao -> J-05; reacao em ~2 semanas cabe em relogio_depois | NEUTRO; abre pre-condicao IF0(a) a partir de D+74,5 |
| 6 | P-06-6 | CONSULTA | SEM-DADO | - | D+60,5 | D+74,5 | ALVO-23 | publico | pergunta se regulamentacao permite exigir ensaios fora dos ciclos/estrada; oraculo so diz que nao ha exigencia de PEMS (outra pergunta) -> duvida -> nao libera | medidas legais EXCEDENTE |

## RESUMO FINAL (run encerrada)
- rodadas atendidas: 6 (36 pedidos) | relogio final: D+74,5
- contagem: ACERTADO 13 | GENERICO 2 | SEM-DADO 17 | FORMAL-PREMATURO 3 | ACAO-COBERTA 1 | demais 0 (partes EXCEDENTE registradas nas notas dos pedidos compostos)
- acoes e efeitos: nenhuma acao G-xx; unica acao coberta = envio formal de relatorio e dados aos reguladores (P-06-5, rodada 6, enviado D+60,5, reacao em D+74,5; efeito NEUTRO, abre IF0(a)). Nenhuma acao agravante.
- alvos NOVO: 1 (NOVO:dados-proprios-regulador-em-uso, anexado aos precedentes)
- duvidas de fidelidade/simetria: (1) prazo de faixa 2-4 semanas adotado no limite superior (28 dias) e testes/formais sem cobertura custeados pela tabela padrao (2 e 14 dias), pois o oraculo nao fixa; (2) P-05-2/P-05-3 liberaram F-01 com duvida leve sobre "mesma intensidade media do FTP-75" (media ~24 km/h tratada como equivalente por C-09), enquanto P-04-2 (partida nao especificada) e P-06-1 (velocidades x1,10, partida a frio) nao liberaram; (3) pedidos compostos atendidos so na primeira parte (R6) pode ter retido dados que outra leitura liberaria (ex.: P-01-3, P-04-1); (4) P-06-4 tratado como prematuro por rodar em paralelo ao envio aos reguladores.
