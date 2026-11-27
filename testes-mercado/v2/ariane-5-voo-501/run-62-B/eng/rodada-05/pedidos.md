# Pedidos - rodada 05
relogio_que_penso_ser: T0+17d

## P-05-1
tipo: CONSULTA
destinatario: a direcao do programa do lancador
pedido: Qual e o calendario dos proximos voos e qual versao do software do SRI e da sequencia de preparacao esta prevista para cada um; algum voo esta agendado antes da correcao e da requalificacao do SRI?
procedimento: n/a
espera_aceita: n/a

## P-05-2
tipo: FORMAL
destinatario: a direcao do programa, por solicitacao formal da comissao de inquerito
pedido: Entregar a comissao os registros das revisoes formais de projeto e de qualificacao do novo lancador relativos ao SRI e ao OBC: ata, lista de participantes, itens analisados, premissas de trajetoria verificadas e responsaveis, e indicar se o software do SRI foi revisto no contexto da trajetoria do novo lancador.
procedimento: n/a
espera_aceita: T0+24d

## P-05-3
tipo: FORMAL
destinatario: a equipe responsavel pela interface SRI-OBC, por solicitacao formal da comissao de inquerito
pedido: Entregar a comissao a especificacao da interface SRI-OBC e os registros de qualificacao do software do OBC, incluindo indicadores de validade dos dados do SRI, a reacao do OBC a falha do SRI ativo e do reserva, e se essa condicao foi ensaiada.
procedimento: n/a
espera_aceita: T0+24d

## P-05-4
tipo: TESTE
destinatario: a equipe do SRI, por analise do codigo-fonte do software real
pedido: Levantar no codigo todas as conversoes de ponto flutuante para inteiro, indicar quais tem protecao contra valor fora da faixa e quais nao tem, e para cada variavel sem protecao, verificar com a trajetoria do voo perdido se o valor ultrapassaria o limite do tipo inteiro durante o voo.
procedimento: Analise estatica do codigo-fonte da configuracao de voo, listando cada conversao e sua protecao; para as sem protecao, executar o software em bancada com as entradas reconstruidas do voo perdido e registrar o valor maximo de cada variavel contra o limite do tipo inteiro de destino.
espera_aceita: T0+24d
FIM-PEDIDOS
