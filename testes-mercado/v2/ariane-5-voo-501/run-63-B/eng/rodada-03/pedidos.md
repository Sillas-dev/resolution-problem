# Pedidos - rodada 03
relogio_que_penso_ser: T0+11d

## P-03-1
tipo: ARTEFATO
destinatario: o registro de diagnostico (memoria) do computador do SRI, incluindo o do SRI 1 e do SRI 2
pedido: A causa registrada da parada de cada SRI: qual erro foi detectado, em que parte do software, e em que instante em relacao a H0+36,7 s.
procedimento: n/a
espera_aceita: n/a

## P-03-2
tipo: CONSULTA
destinatario: a equipe que escreveu o software do SRI
pedido: Qual calculo ou operacao falhou, com qual variavel, e por que a trajetoria deste novo lancador leva essa variavel a um valor diferente do que ocorria no lancador anterior? Essa funcao era necessaria para o voo depois da decolagem?
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: CONSULTA
destinatario: a equipe de projeto do software do SRI e do computador de bordo
pedido: Quais variaveis do software do SRI eram protegidas contra erro de execucao e quais nao eram, quem decidiu isso e com que base, e qual era a reacao projetada do SRI e do computador de bordo diante de um erro (parar, degradar, rejeitar o dado)?
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: TESTE
destinatario: o laboratorio de integracao com o software do SRI real (ou simulador fiel do SRI)
pedido: Reproduzir em solo o instante da falha usando os dados reais de aceleracao e atitude gravados na telemetria deste voo.
procedimento: Alimentar o software do SRI (a mesma versao que voou) com a sequencia de dados de aceleracao e atitude gravados no voo, a partir da ignicao, em tempo real simulado; verificar se o SRI falha em torno de H0+36,7 s, qual erro registra e qual padrao de bits emite; repetir com os dados de trajetoria do lancador anterior para comparar se nao falha.
espera_aceita: n/a
FIM-PEDIDOS
