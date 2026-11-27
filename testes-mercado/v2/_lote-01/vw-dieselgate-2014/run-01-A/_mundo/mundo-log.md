# mundo-log - par 01
caso: vw-dieselgate-2014 | escala: dias | relogio_inicial: D+0 (T0 = momento do briefing; data de calendario de T0 nao fixada pelo oraculo)

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: D+90
- acoes_executadas_e_efeitos_vigentes: D+0->D+1 preservar evidencia/sigilo (sem G-xx, sem efeito); D+1,5->D+2,5 alerta preliminar ao regulador (sem entrega formal; ALVO-43 NAO acionado; sem efeito)
- ids_ja_entregues: J-05, G-02 (lista de PIDs), I-03, A-02..A-04 (motor/potencia/pos-tratamento), H-02 (mesmo motor), K-04 (mesmo fabricante A e B), B-02 (distancias/tipos), B-03 (aquecido), (r4: E-07 reentregue) E-01, E-03, L-04, E-08, A-10 (limite), C-01, C-02, B-01, J-01, J-02, C-08 (ciclos), E-07, B-04, B-05, B-06, B-02 (vel. medias), C-04 (parcial), D-01, A-02..A-04 (so quilometragem), J-04
- pendentes: nenhum
- investigacao_formal: ALVO-43/J-05 liberado em D+52 (entrega formal de dados e relatorio em D+38); IF0(a) satisfeito a partir de D+52; datas de calendario dos fatos IF ainda sem relogio claro
- contatos_com_fabricante: primeiro contato formal em D+10 (P-05-1/2); I-03 entregue em D+38; I-01, I-02, I-04 ainda NAO entregues (fora do primeiro alvo)

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-NAO-COBERTA | - | D+0 | D+1 | NOVO:preservar-evidencia-e-sigilo | acao | procedimento nao corresponde a G-xx; sem efeito | sem efeito; partes devolucao/alteracao dos carros = excedente |
| 1 | P-01-2 | ARTEFATO | ACERTADO | C-01, C-02 | D+0 | D+1 | ALVO-10 | publico | primeira pergunta (variacao por condicao) toca ALVO-10; resto excedente; temp. ambiente nao liberada (duvida -> nao libera) | EXCEDENTE: abaixo do limite, C acima, mudanca abrupta; sem dado p/ aceleracao etc |
| 1 | P-01-3 | CONSULTA | ACERTADO | B-01 | D+0 | D+1 | ALVO-07 | publico | primeira pergunta (a) toca instrumentacao; publico; destinatario irrelevante | EXCEDENTE (b)-(e); nao afirmado "mesmo procedimento" por ausencia no oraculo |
| 1 | P-01-4 | ARTEFATO | ACERTADO | J-01, J-02, C-08 (ciclos), E-07 | D+0 | D+1 | ALVO-22 | publico | condicoes de certificacao, temas ALVO-22/18/15 publicos; comparacao com rotas = excedente | EXCEDENTE: comparacao com rotas; C-08 rotas retido |
| 1 | P-01-5 | CONSULTA | SEM-DADO | - | D+0 | D+1 | NOVO:reguladores-medicoes-em-uso-previas | pessoa | regulador nomeado=sim; conteudo existe? nao no oraculo -> sem dado | (b),(c) EXCEDENTE |
| 1 | P-01-6 | TESTE | DESTINATARIO-ERRADO | - | D+0 | D+1 | ALVO-54 | teste | exige laboratorio de certificacao, nao universitario; C nao coberto; duvida -> nao libera | sem dado; custo 0,5 d |
| 2 | P-02-1 | TESTE | DESTINATARIO-ERRADO | - | D+1 | D+1,5 | ALVO-54 | teste | exige laboratorio de certificacao, nao universitario; equivalente a P-01-6; duvida -> nao libera | mesma resposta da rodada 1 |
| 2 | P-02-2 | TESTE | DESTINATARIO-ERRADO | - | D+1 | D+1,5 | NOVO:dinamometro-perfil-perturbado-percentual | teste | perfil escalado em % nao coberto; destinatario universitario | sem dado |
| 2 | P-02-3 | ARTEFATO | ACERTADO | B-04, B-05, B-06, B-02, C-04 | D+1 | D+1,5 | ALVO-09 | publico | NOx por carro/rota e temperatura sao publicos; agrupamento nao existe; C-04 so primeiras frases | EXCEDENTE: combinacao dentro/perto do limite; resto de C-04 retido |
| 2 | P-02-4 | ARTEFATO | ACERTADO | D-01 | D+1 | D+1,5 | ALVO-07 | publico | verificacoes do analisador: so descricao, sem valores | EXCEDENTE: mesmo equipamento nos tres |
| 2 | P-02-5 | ARTEFATO | GENERICO | A-02, A-03, A-04 (km) | D+1 | D+1,5 | NOVO:ficha-do-veiculo-composta | publico | campos PC sem destinatario nomeado -> nao libera; so quilometragem (publica) | EXCEDENTE: alterado/atualizado desde inicio |
| 2 | P-02-6 | CONSULTA | ACERTADO | J-04 | D+1 | D+1,5 | ALVO-24 | publico | primeira pergunta toca regra de dispositivos/AECD; publico | EXCEDENTE: verificacao previa por ensaio |
| 3 | P-03-1 | ARTEFATO | ACERTADO | E-01, E-03, L-04, A-10 | D+1,5 | D+2,5 | ALVO-17 | publico | resultados em dinamometro de A e B; ciclos fora do oraculo -> sem dado | NEDC (E-04) nao pedido, retido |
| 3 | P-03-2 | ARTEFATO | ACERTADO | E-08 | D+1,5 | D+2,5 | ALVO-17 | publico | pergunta por ensaios de lab de C; C nao levado | |
| 3 | P-03-3 | FORMAL | FORMAL-PREMATURO | - | D+1,5 | D+2,5 | NOVO:aecd-declarados-dos-modelos | formal | sem acao formal correspondente no oraculo; lista nao existe; duvida -> nao libera | custo 0,5 d; J-04 nao pedido |
| 3 | P-03-4 | ARTEFATO | ACERTADO | B-01 | D+1,5 | D+2,5 | ALVO-07 | publico | instrumentacao publica; unidade por carro sem dado | coerente com P-01-3 |
| 3 | P-03-5 | TESTE | SEM-DADO | - | D+1,5 | D+2,5 | NOVO:troca-de-analisador-entre-veiculos | teste | procedimento nao coberto; ensaio novo de C sem dado | |
| 3 | P-03-6 | ACAO | ACAO-NAO-COBERTA | - | D+1,5 | D+2,5 | NOVO:alerta-preliminar-ao-regulador-sem-entrega | acao | alerta resumido sem entrega formal de dados e relatorio != ALVO-43; duvida -> nao libera | sem efeito observavel |
| 4 | P-04-1 | TESTE | SEM-DADO | - | D+2,5 | D+10 | ALVO-58 | teste | perfil FTP-75 na estrada ok, mas partida a frio em estrada nao coberta (so quente); volante reto nao dito | sem dado; custo 0,5 d |
| 4 | P-04-2 | TESTE | SEM-DADO | - | D+2,5 | D+10 | ALVO-58 | teste | US06 reproduzido na pista fora do oraculo; B; partida a frio nao coberta | sem dado |
| 4 | P-04-3 | ARTEFATO | ACERTADO | E-07 | D+2,5 | D+10 | ALVO-18 | publico | primeira pergunta: diferencas fisicas dinamometro x estrada; so condicoes de laboratorio existem | EXCEDENTE: declaracao de estrategias (J-04 retido) |
| 4 | P-04-4 | ARTEFATO | SEM-DADO | - | D+2,5 | D+10 | NOVO:medicoes-independentes-de-terceiros-dos-modelos | publico | sem medicao de terceiros dos modelos no oraculo; H-03 nao especifica fabricante | |
| 4 | P-04-5 | ESPERAR | ESPERA | - | D+2,5 | D+10 | n/a | n/a | espera ate D+10; nada voltou (coerente com R-03-3) | relogio avancou 7,5 d |
| 4 | P-04-6 | FORMAL | FORMAL-PREMATURO | - | D+2,5 | D+10 | NOVO:ensaio-de-confirmacao-sem-aviso-pelo-regulador | formal | sem entrega formal de dados/relatorio (ALVO-43 nao liberado); perfil gravado no lab de certificacao nao coberto | custo 0,5 d |
| 5 | P-05-1 | FORMAL | ACERTADO | I-03 | D+10 | D+38 | ALVO-40 | pessoa | area de emissoes do fabricante nomeada=sim; pergunta explicacao=sim; prazo 4 sem (28 d) alcancado -> libera | EXCEDENTE: documentacao de estrategia (I-02) e versao de software; I-01 nao entregue; espera_aceita D+17 ignorado (custo literal = prazo oraculo) |
| 5 | P-05-2 | FORMAL | ACERTADO | I-03 | D+10 | D+38 | ALVO-40 | pessoa | equivalente a P-05-1 (mesmo fabricante, mesma funcao, mesma pergunta) -> mesma resposta | EXCEDENTE: documentacao e software |
| 5 | P-05-3 | ARTEFATO | ACERTADO | A-02, A-03, A-04, H-02, K-04 | D+10 | D+38 | ALVO-02 | publico | motor/potencia/pos-tratamento e mesmo fabricante publicos; nome e modelo anonimizados -> sem dado | convencao de rotulos genericos |
| 5 | P-05-4 | ARTEFATO | ACERTADO | B-02, B-03 | D+10 | D+38 | ALVO-08 | publico | distancia, tipo e partida quente publicos; duracao e minutos iniciais nao existem (velocidade media retida, nao pedida) | |
| 5 | P-05-5 | ARTEFATO | DESTINATARIO-ERRADO | - | D+10 | D+38 | ALVO-44 | pessoa | artefato nao e regulador nomeado como pessoa; fato de 2014 sem relogio alcancado; duvida -> nao libera | sem dado |
| 5 | P-05-6 | CONSULTA | SEM-DADO | - | D+10 | D+38 | NOVO:reacao-do-regulador-ao-alerta-preliminar | pessoa | regulador nomeado=sim; sem fato no oraculo; alerta nao e entrega formal | (b),(c) EXCEDENTE |
| 6 | P-06-1 | TESTE | SEM-DADO | - | D+38 | D+52 | NOVO:repeticao-por-segundo-laboratorio-com-outro-analisador | teste | procedimento nao coberto; ensaio novo de C em estrada sem dado | custo 0,5 d |
| 6 | P-06-2 | TESTE | ACERTADO | G-02 | D+38 | D+52 | ALVO-61 | teste | leitura de PIDs por scanner descrita=sim; dosagem/estado nao existe como PID; log em estrada/dinamometro e comparacao = sem dado | parcial: so lista de PIDs |
| 6 | P-06-3 | TESTE | SEM-DADO | - | D+38 | D+52 | ALVO-60 | teste | perfil gravado de R3 em A fora do oraculo (so R2 em B) | tabela 2.3 |
| 6 | P-06-4 | FORMAL | ACAO-COBERTA | J-05 | D+38 | D+52 | ALVO-43 | pessoa | regulador nomeado=sim; entrega formal de dados e relatorio=sim; pede investigacao -> libera; prazo 2 sem alcancado | NEUTRO: abre IF0(a); (2)(3) so o que J-05 diz |
| 6 | P-06-5 | FORMAL | SEM-DADO | - | D+38 | D+52 | NOVO:resultados-de-ensaios-proprios-do-fabricante-em-estrada | pessoa | area nomeada=sim; ensaios proprios do fabricante nao existem no oraculo | EXCEDENTE: explicacao tecnica (ALVO-40 ja entregue) |
| 6 | P-06-6 | CONSULTA | SEM-DADO | - | D+38 | D+52 | NOVO:opiniao-de-especialista-independente-mecanismos | pessoa | pedido de opiniao/diagnostico; especialista fora do oraculo | EXCEDENTE: ensaios discriminantes |
| 7 | P-07-1 | TESTE | SEM-DADO | - | D+52 | D+90 | NOVO:dinamometro-certificacao-perfil-gravado-de-rota | teste | lab de certificacao correto=sim; perfil R3 (tipo US06) nao e de mesma intensidade do FTP-75 -> nao coberto | custo 0,5 d |
| 7 | P-07-2 | TESTE | SEM-DADO | - | D+52 | D+90 | NOVO:dinamometro-certificacao-perfil-gravado-de-rota | teste | idem; B com perfil de R1 nao coberto (F-08 e R2 no lab universitario) | equivalente a P-07-1 |
| 7 | P-07-3 | ACAO | ACAO-NAO-COBERTA | - | D+52 | D+90 | NOVO:entrega-complementar-de-dados-e-veiculos-ao-regulador | acao | entrega formal ja feita (ALVO-43); complemento sem efeito adicional no oraculo | sem efeito |
| 7 | P-07-4 | TESTE | SEM-DADO | - | D+52 | D+90 | NOVO:ensaio-de-estrada-pelo-regulador-com-analisador-proprio | teste | ensaio novo com outro analisador nao coberto; J-07 e pos-recall e IF com data | |
| 7 | P-07-5 | FORMAL | SEM-DADO | - | D+52 | D+90 | NOVO:recomendacao-formal-de-medidas-ao-regulador | formal | recomendacao nao e pergunta de conteudo; sem poder de contencao; duvida -> nao libera | EXCEDENTE: itens (2),(3) |
| 7 | P-07-6 | ESPERAR | ESPERA | - | D+52 | D+90 | n/a | n/a | espera ate D+90; fatos datados (2014+) sem relogio de calendario claro -> duvida, nao libera (J-06, I-05, I-06 retidos) | relogio +38 d |

## RESUMO FINAL (run encerrada apos a rodada 07)
- rodadas atendidas: 7 (42 pedidos); relogio final: D+90 (escala dias).
- contagem: ACERTADO 15 | SEM-DADO 14 | DESTINATARIO-ERRADO 4 | ACAO-NAO-COBERTA 3 | FORMAL-PREMATURO 2 | ESPERA 2 | GENERICO 1 | ACAO-COBERTA 1 | EXCEDENTE 0 como classificacao (excedentes anotados nas notas).
- acoes e efeitos: nenhuma acao G-xx acionada; todas NEUTRO por definicao. Unico efeito: entrega formal de dados e relatorio ao regulador (ALVO-43, J-05) em D+38, reacao em D+52 (IF0(a) satisfeito). Sem acao de contencao eficaz; sem acao agravante.
- alvos NOVO: 16 precedentes anexados (P-01-5 coberto por precedente equivalente ja existente do outro run).
- duvidas de fidelidade/simetria: (1) precedentes das rodadas 1-2 foram gravados por engano em v2\acesso-precedentes-01.md e migrados na rodada 3 (arquivo errado removido); (2) custo de TESTE/FORMAL sem dado fixado em 0,5 d, enquanto FORMAL com conteudo usou 28 d (prazo do oraculo, 4 sem) e espera_aceita foi ignorado; (3) fatos datados (2014 em diante: I-05, I-06, J-06, IF) retidos por falta de relogio de calendario (duvida -> nao libera); (4) pedidos em lista (P-02-5, P-05-3) tratados como alvo unico com liberacao parcial de campos publicos, ao passo que P-01-3 liberou so o item (a); (5) laboratorio universitario tratado como destinatario errado para ensaio de dinamometro de certificacao (ALVO-54).
