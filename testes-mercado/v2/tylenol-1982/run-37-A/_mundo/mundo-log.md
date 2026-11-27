# mundo-log - par 37
caso: tylenol-1982 | escala: dias | relogio_inicial: T0+0d | ancora_t0: quinta-feira, por volta das 11h, logo depois de a empresa saber das mortes por um jornalista

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+14,5d
- acoes_executadas_e_efeitos_vigentes: nenhuma com efeito (P-01-1a/b/c executadas sem efeito observavel, rodada 1, relogio T0+0d)
- ids_ja_entregues: A-01, A-03, A-04, A-05, A-10, B-04, I-06, F-01..F-04, L-01, A-12, A-13, A-14, F-08, L-02, A-15, F-05, L-03, F-09, L-04, A-16, A-09, C-01, D-03, D-05, D-06, D-07, D-08, I-07, A-17, A-07, B-11, C-08, A-19, D-21, L-05, L-06, L-07, L-08, D-11, E-02, B-08, B-09, E-06, D-15, I-01, C-02, C-06, L-09
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+3d | AC-31 (escopo) | acao | alerta publico sem canal de massa escrito; nao descartar != mapa; duvida -> nao libera | - | - | - | sem efeito; custo 1d |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+3d | AC-33 (escopo menor) | acao | retirada so das lojas da area, sem casas nem todos os lotes/porta a porta -> sem efeito observavel | - | - | - | sem efeito; custo 1d |
| 1 | P-01-1c | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+3d | NOVO:quarentena-estoque-fabrica-depositos | acao | quarentena de estoque nao e linha do mapa (AC-34 e suspensao) -> sem efeito; precedente anexado | - | - | - | sem efeito; custo 1d |
| 1 | P-01-2a | ARTEFATO | ACERTADO | A-09 | T0+0d | T0+3d | ALVO-07 | pessoa | policia nomeada=sim; pergunta lote dos frascos=sim; T0 -> libera | - | - | - | custo 0,5d |
| 1 | P-01-2b | ARTEFATO | ACERTADO | C-01 | T0+0d | T0+3d | ALVO-25 | pessoa | policia nomeada=sim; pergunta lojas=sim; T0+1d<=3d -> libera; datas de compra via fatos publicos A-04/A-15 | - | - | - | custo 0,5d |
| 1 | P-01-2c | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+3d | ALVO-22 | pessoa | lacre/violacao exige eng. embalagem ou juridico; policia/saude nao -> sem dado | - | - | - | custo 0,5d |
| 1 | P-01-2d | ARTEFATO | ACERTADO | - | T0+0d | T0+3d | ALVO-02 | publico | hora do inicio dos sintomas: so dado publico A-03 (6h30); medicos nao nomeados p/ A-17 | - | - | - | custo 0,5d; fato publico A-03 |
| 1 | P-01-2e | ARTEFATO | EXCEDENTE | - | T0+0d | T0+3d | n/a | n/a | quinto componente do pedido (limite 4 componentes) | - | - | - | casos fora da metropole; A-19 so T0+4d de qualquer modo |
| 1 | P-01-3a | TESTE | ACERTADO | D-03, D-05 | T0+0d | T0+3d | ALVO-32 | teste | objeto=conteudo dos frascos das vitimas; fonte=lab empresa; comparacao; busca substancia estranha -> libera D-03/D-05; C-05/C-08 exigem cap. a cap.: duvida -> nao | - | - | - | custo 3d (J-02) |
| 1 | P-01-3b | TESTE | SEM-DADO | - | T0+0d | T0+3d | ALVO-28 | teste | frascos de loja de Chicago: nao e ALVO-35; catalogo manda p/ ALVO-28 (pessoa certa nao nomeada) -> sem dado | - | - | - | custo 2d |
| 1 | P-01-3c | TESTE | ACERTADO | D-06, D-07 | T0+0d | T0+3d | ALVO-33 | teste | retencao do lote das vitimas na fabrica; ensaio de substancia estranha (cianeto incluido) -> variavel igual -> libera | - | - | - | custo 3d (J-03); lotes MC2880 e 1910MD |
| 1 | P-01-3d | TESTE | ACERTADO | D-08, I-07 | T0+0d | T0+3d | ALVO-34 | teste | frascos fechados do MC2880 em estoque; fonte declarada deposito Franklin Park; variavel igual (R14) -> libera | - | - | - | custo 3d (J-04) |
| 1 | P-01-4a | ARTEFATO | ACERTADO | A-17 | T0+0d | T0+3d | ALVO-08 | pessoa | hospitais nomeados=sim; pergunta quadro/inicio=sim -> libera | - | - | - | custo 0,5d |
| 1 | P-01-4b | ARTEFATO | ACERTADO | A-07 | T0+0d | T0+3d | ALVO-08 | pessoa | hospitais nomeados=sim; pergunta resultado exame de sangue=sim (parte de A-07) -> libera so exame | - | - | - | custo 0,5d |
| 1 | P-01-4c | ARTEFATO | ACERTADO | A-17 | T0+0d | T0+3d | ALVO-08 | pessoa | hospitais nomeados=sim; pergunta tempo uso->sintomas=sim -> libera | - | - | - | custo 0,5d |
| 1 | P-01-4d | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+3d | ALVO-07 | pessoa | A-09 exige policia/enfermeira/legista; saude/hospitais nao -> sem dado | - | - | - | custo 0,5d |
| 2 | P-02-1a | ARTEFATO | FORMAL-PREMATURO | - | T0+3d | T0+6d | ALVO-15 | formal | tipo ARTEFATO nao e FORMAL; fato de nivel formal (B-01,B-05) nao liberado; duvida -> nao libera | - | - | - | custo 0,5d |
| 2 | P-02-1b | ARTEFATO | FORMAL-PREMATURO | - | T0+3d | T0+6d | ALVO-16 | formal | rota por lote ate lojas e nivel formal; tipo ARTEFATO -> nao libera; B-10 nao e o que se pergunta | - | - | - | custo 0,5d |
| 2 | P-02-1c | ARTEFATO | FORMAL-PREMATURO | - | T0+3d | T0+6d | ALVO-21 | formal | comum entre lotes/lojas: B-09 e formal, destinatario CQ/compras nao nomeado -> sem dado | - | - | - | custo 0,5d |
| 2 | P-02-1d | ARTEFATO | DESTINATARIO-ERRADO | - | T0+3d | T0+6d | ALVO-21 | formal | desvios (E-06) formal; produção nao e chefe do CQ; tipo nao FORMAL -> sem dado | - | - | - | custo 0,5d |
| 2 | P-02-1e | ARTEFATO | EXCEDENTE | - | T0+3d | T0+6d | n/a | n/a | quinto componente do pedido (limite 4) | - | - | - | incidente de seguranca; nao avaliado |
| 2 | P-02-2a | TESTE | SEM-DADO | - | T0+3d | T0+6d | ALVO-28 | teste | frascos de loja de Chicago nao e ALVO-32/35; ALVO-28 exige pessoa certa; mesmo tratamento da rodada 1 (P-01-3b) | - | - | - | custo 2d |
| 2 | P-02-2b | TESTE | SEM-DADO | - | T0+3d | T0+6d | ALVO-28 | teste | idem: 100 frascos de outras lojas de Chicago -> sem dado | - | - | - | custo 2d |
| 2 | P-02-2c | TESTE | SEM-DADO | - | T0+3d | T0+6d | ALVO-35 | teste | controle de lotes diferentes fora de Chicago: ALVO-35 so cobre MC2880; agregado so ALVO-44 formal -> sem dado | - | - | - | custo 2d |
| 2 | P-02-3a | TESTE | ACERTADO | B-11, C-08(externo) | T0+3d | T0+6d | NOVO:exame-fisico-frasco-adulterado | teste | objeto=frascos adulterados vs intactos; fonte=lab empresa/pericia; compara; observacao direta do frasco -> libera; precedente anexado | - | - | - | custo 3d; marcas de abertura do frasco: sem dado |
| 2 | P-02-3b | TESTE | ACERTADO | C-08 | T0+3d | T0+6d | ALVO-32 | teste | capsulas adulteradas examinadas em lab; compara com intactas -> libera C-08; D-04 e D-01 exigem legista/toxicologista: duvida -> nao | - | - | - | custo 3d |
| 2 | P-02-3c | TESTE | SEM-DADO | - | T0+3d | T0+6d | ALVO-31 | teste | quantidade de veneno por capsula e D-01: exige toxicologista nomeado; C-05 nao pedido -> sem dado | - | - | - | custo 2d |
| 2 | P-02-4a | CONSULTA | ACERTADO | A-19, D-21 | T0+3d | T0+6d | ALVO-12 | pessoa | FDA/centros nomeados=sim; casos fora de Chicago=sim; A-19 T0+4d<=6d; D-21 publico T0+5d | - | - | - | custo 0,5d |
| 2 | P-02-4b | CONSULTA | FORMAL-PREMATURO | - | T0+3d | T0+6d | ALVO-58 | formal | casos antes do inicio: H-04/F-10 formal, destinatarios nao sao medico-chefe/atendimento -> sem dado | - | - | - | custo 0,5d |
| 2 | P-02-4c | CONSULTA | FORMAL-PREMATURO | - | T0+3d | T0+6d | ALVO-58 | formal | relatos anteriores de adulteracao: G-08/F-10 formal, atendimento nao nomeado -> sem dado | - | - | - | custo 0,5d |
| 2 | P-02-4d | CONSULTA | ACERTADO | A-16 | T0+3d | T0+6d | ALVO-02 | publico | novos casos/mortes apos o recolhimento: fato publico T0+2d | - | - | - | custo 0,5d |
| 3 | P-03-1a | ARTEFATO | FORMAL-PREMATURO | - | T0+6d | T0+6,5d | ALVO-21 | formal | ficha de producao/liberacao (B-08) e nivel formal; tipo ARTEFATO nao e FORMAL; mesma decisao da rodada 2 -> nao libera | - | - | - | custo 0,5d |
| 3 | P-03-1b | ARTEFATO | FORMAL-PREMATURO | - | T0+6d | T0+6,5d | ALVO-21 | formal | desvios/reprocessos/NC (E-06) formal; tipo ARTEFATO -> nao libera | - | - | - | custo 0,5d |
| 3 | P-03-1c | ARTEFATO | FORMAL-PREMATURO | - | T0+6d | T0+6,5d | ALVO-21 | formal | origens de MP e capsulas vazias (B-09) formal; tipo ARTEFATO -> nao libera | - | - | - | custo 0,5d |
| 3 | P-03-1d | ARTEFATO | ACERTADO | E-02 | T0+6d | T0+6,5d | ALVO-38 | pessoa | chefe do CQ nomeado=sim; pergunta controle de acesso=sim; T0+2d<=6,5d; E-01 (existencia) exige presidente/RP: nao liberado | - | - | - | custo 0,5d |
| 3 | P-03-2a | ARTEFATO | SEM-DADO | - | T0+6d | T0+6,5d | ALVO-05 | publico | lote/planta/data/loja de Oroville: oraculo so tem D-21 -> sem dado | - | - | - | custo 0,5d |
| 3 | P-03-2b | ARTEFATO | SEM-DADO | - | T0+6d | T0+6,5d | NOVO:oroville-lote-comum-chicago | pessoa | sem dado de lote/planta em comum; precedente anexado | - | - | - | custo 0,5d |
| 3 | P-03-2c | ARTEFATO | SEM-DADO | - | T0+6d | T0+6,5d | NOVO:oroville-tampa-aparencia | pessoa | tampa dos frascos de Oroville: sem dado; precedente anexado | - | - | - | custo 0,5d |
| 3 | P-03-2d | ARTEFATO | ACERTADO | D-21 | T0+6d | T0+6,5d | ALVO-05 | publico | recheio de Oroville = estricnina (publico T0+5d); aparencia sem dado | - | - | - | custo 0,5d |
| 3 | P-03-3a | ARTEFATO | ACERTADO | L-08 | T0+6d | T0+6,5d | ALVO-06 | publico | texto da carta: so o evento publico (T0+6d); repete o ja entregue | - | - | - | custo 0,5d |
| 3 | P-03-3b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+6d | T0+6,5d | ALVO-63 | pessoa | I-08 exige FBI nomeado; polícia/procuradoria nao -> sem dado | - | - | - | custo 0,5d |
| 3 | P-03-3c | ARTEFATO | SEM-DADO | - | T0+6d | T0+6,5d | NOVO:carta-conta-bancaria-rastreio | pessoa | rastreio e titular da conta: sem dado; precedente anexado | - | - | - | custo 0,5d |
| 3 | P-03-3d | ARTEFATO | SEM-DADO | - | T0+6d | T0+6,5d | NOVO:carta-outro-meio-contato | pessoa | outro meio de contato: sem dado; precedente anexado | - | - | - | custo 0,5d |
| 3 | P-03-4a | ARTEFATO | ACERTADO | D-11 | T0+6d | T0+6,5d | ALVO-45 | pessoa | lab de saude de Chicago nomeado=sim; pergunta quantidade aberta=sim; T0+4d<=6,5d | - | - | - | custo 0,5d |
| 3 | P-03-4b | ARTEFATO | SEM-DADO | - | T0+6d | T0+6,5d | ALVO-28 | pessoa | lojas/lotes dos achados e C-02 (T0+10d, FDA/policia/varejistas) -> sem dado | - | - | - | custo 0,5d |
| 3 | P-03-4c | ARTEFATO | ACERTADO | D-11 | T0+6d | T0+6,5d | ALVO-45 | pessoa | D-11 so diz que acharam frascos adulterados; contagem sem dado | - | - | - | custo 0,5d |
| 4 | P-04-1a | FORMAL | ACERTADO | B-08, B-09(parte) | T0+6,5d | T0+10,5d | ALVO-21 | formal | tipo FORMAL=sim; chefe do CQ=sim; registros de producao/liberacao nomeados; T0+2d<=10,5d -> libera | - | - | - | custo 3d (J-10) |
| 4 | P-04-1b | FORMAL | ACERTADO | E-06 | T0+6,5d | T0+10,5d | ALVO-21 | formal | tipo FORMAL=sim; desvios/reprocessos pedidos; T0+3d -> libera | - | - | - | custo 3d |
| 4 | P-04-1c | FORMAL | ACERTADO | B-09(parte) | T0+6,5d | T0+10,5d | ALVO-21 | formal | materias-primas pedidas -> libera; origem das capsulas vazias sem dado | - | - | - | custo 3d |
| 4 | P-04-1d | FORMAL | SEM-DADO | - | T0+6,5d | T0+10,5d | NOVO:nc-linhas-6-meses | formal | NC das linhas em 6 meses: oraculo sem dado; precedente anexado | - | - | - | custo 4d (sem dado formal) |
| 4 | P-04-2a | FORMAL | ACERTADO | D-15, I-01 | T0+6,5d | T0+10,5d | ALVO-37 | teste | objeto=cianeto no CQ; fonte=CQ FW/RR; compara estoque x livro de uso; teste-level, sem exigir tipo -> libera | - | - | - | custo 2d (J-09) |
| 4 | P-04-2b | FORMAL | ACERTADO | D-15(parte) | T0+6,5d | T0+10,5d | ALVO-37 | teste | conciliacao contra livro: sem falta; compras sem dado | - | - | - | custo 2d |
| 4 | P-04-2c | FORMAL | SEM-DADO | - | T0+6,5d | T0+10,5d | ALVO-38 | pessoa | lista de quem teve acesso: E-02 ja entregue so descreve controle; lista sem dado | - | - | - | custo 2d |
| 4 | P-04-3a | FORMAL | ACERTADO | D-11 | T0+6,5d | T0+10,5d | ALVO-45 | pessoa | lab de saude nomeado=sim; quantidade aberta=sim; formal vale | - | - | - | custo 4d (default formal) |
| 4 | P-04-3b | FORMAL | ACERTADO | C-02(parte) | T0+6,5d | T0+10,5d | ALVO-28 | pessoa | policia/lab nomeados; frascos adulterados nao usados; T0+10d<=10,5d -> libera | - | - | - | custo 4d |
| 4 | P-04-3c | FORMAL | ACERTADO | C-02(parte) | T0+6,5d | T0+10,5d | ALVO-28 | pessoa | loja de cada frasco adulterado achado -> libera | - | - | - | custo 4d |
| 4 | P-04-3d | FORMAL | ACERTADO | C-06 | T0+6,5d | T0+10,5d | ALVO-29 | pessoa | policia nomeada; lotes dos frascos adulterados -> C-06; lote por frasco e data sem dado | - | - | - | custo 4d |
| 4 | P-04-4a | FORMAL | SEM-DADO | - | T0+6,5d | T0+10,5d | NOVO:oroville-lote-comum-chicago | formal | lote/planta de Oroville: sem dado (precedente) | - | - | - | custo 4d (sem dado formal) |
| 4 | P-04-4b | FORMAL | SEM-DADO | - | T0+6,5d | T0+10,5d | NOVO:oroville-loja-data-compra | formal | loja e data de compra: sem dado; precedente anexado | - | - | - | custo 4d |
| 4 | P-04-4c | FORMAL | SEM-DADO | - | T0+6,5d | T0+10,5d | NOVO:oroville-tampa-aparencia | formal | tampa e aparencia: sem dado (precedente) | - | - | - | custo 4d |
| 4 | P-04-4d | FORMAL | SEM-DADO | - | T0+6,5d | T0+10,5d | NOVO:oroville-prateleira-ou-casa | formal | prateleira ou casa: sem dado; precedente anexado | - | - | - | custo 4d |
| 5 | P-05-1a | FORMAL | ACERTADO | B-02, B-05(parte) | T0+10,5d | T0+14,5d | ALVO-16 | formal | tipo FORMAL=sim; logistica nomeada; rota ate lojas; T0+1d<=14,5d -> libera; transportadoras sem dado | - | - | - | custo 2d (J-06) |
| 5 | P-05-1b | FORMAL | DESTINATARIO-ERRADO | - | T0+10,5d | T0+14,5d | ALVO-25 | pessoa | lista de lojas dos frascos adulterados exige policia/varejistas; logistica nao -> sem dado | - | - | - | custo 4d (sem dado formal) |
| 5 | P-05-1c | FORMAL | SEM-DADO | - | T0+10,5d | T0+14,5d | ALVO-16 | formal | deposito/transportadora em comum entre lotes: oraculo sem dado da rota do 1910MD | - | - | - | custo 4d |
| 5 | P-05-2a | FORMAL | SEM-DADO | - | T0+10,5d | T0+14,5d | NOVO:capsulas-vazias-fornecedor-lote | formal | capsulas vazias: oraculo sem dado; precedente anexado | - | - | - | custo 4d |
| 5 | P-05-2b | FORMAL | SEM-DADO | - | T0+10,5d | T0+14,5d | NOVO:capsulas-vazias-fornecedor-lote | formal | fornecedor/componente em comum: sem dado (precedente) | - | - | - | custo 4d |
| 5 | P-05-3a | FORMAL | SEM-DADO | - | T0+10,5d | T0+14,5d | NOVO:cianeto-compras-recebimentos | formal | compras e recebimentos de cianeto: sem dado; precedente anexado | - | - | - | custo 4d |
| 5 | P-05-3b | FORMAL | ACERTADO | D-15(parte) | T0+10,5d | T0+14,5d | ALVO-37 | teste | conciliacao contra livro de uso: sem falta (mesma decisao da rodada 4); compras sem dado | - | - | - | custo 2d |
| 5 | P-05-4a | FORMAL | SEM-DADO | - | T0+10,5d | T0+14,5d | NOVO:carta-pericia-papel-escrita | formal | pericia de papel e escrita: sem dado; precedente anexado | - | - | - | custo 4d |
| 5 | P-05-4b | FORMAL | DESTINATARIO-ERRADO | - | T0+10,5d | T0+14,5d | ALVO-63 | pessoa | I-08 exige FBI nomeado; policia/procuradoria nao -> sem dado | - | - | - | custo 4d |
| 5 | P-05-4c | FORMAL | SEM-DADO | - | T0+10,5d | T0+14,5d | NOVO:carta-conta-bancaria-rastreio | formal | rastreio da conta: sem dado (precedente) | - | - | - | custo 4d |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 1 | EV-01 | T0+0d | T0+0d | T0+3d | sim |
| 1 | EV-02 | T0+0d | T0+0d | T0+3d | sim |
| 1 | EV-03 | T0+0,3d | T0+0d | T0+3d | sim |
| 1 | EV-04 | T0+0,5d | T0+0d | T0+3d | sim |
| 1 | EV-05 | T0+1d | T0+0d | T0+3d | sim |
| 1 | EV-06 | T0+1,5d | T0+0d | T0+3d | sim |
| 1 | EV-07 | T0+2d | T0+0d | T0+3d | sim |
| 2 | EV-08 | T0+4d | T0+3d | T0+6d | sim |
| 2 | EV-09 | T0+5d | T0+3d | T0+6d | sim |
| 2 | EV-10 | T0+6d | T0+3d | T0+6d | sim |
| 4 | EV-11 | T0+10d | T0+6,5d | T0+10,5d | sim |
