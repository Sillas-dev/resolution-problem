# Pedidos - rodada 04
relogio_que_penso_ser: T0+18d

## P-04-1
tipo: TESTE
destinatario: fornecedor do equipamento de referencia inercial, em banca de ensaio com um equipamento igual ao de voo (nao os recolhidos)
pedido: Reproduzir em bancada a falha: executar o software identico ao de voo, com a mesma sequencia de contagem regressiva e de decolagem, alimentado com os dados de movimento da trajetoria prevista do novo lancador, e verificar se ocorre a mesma excecao no mesmo ponto do codigo e em que instante. Repetir com os dados de movimento de um voo do lancador anterior como controle.
procedimento: Bancada isolada, sem pessoas expostas e sem tocar nos equipamentos recolhidos. (1) Caso positivo: dados do novo lancador (prever tambem uma rodada com os dados medidos neste voo, se existirem) e sequencia real de contagem; registrar se ha excecao, em que ponto do codigo e em que instante apos a decolagem, e o valor da variavel convertida. (2) Controle negativo: mesma bancada, mesma sequencia, dados de um voo do lancador anterior; deve nao haver excecao. (3) Repetir cada caso no minimo 3 vezes para checar que e deterministico; se houver variacao, escalar o N e variar um fator por vez. Criterios definidos antes: sucesso = excecao so no caso do novo lancador, no mesmo ponto do codigo, perto de 36-37 s; falha = nenhuma excecao no caso do novo (a causa da magnitude seria outra); inconclusivo = excecao em instante muito diferente ou bancada sem a sequencia real. Se o controle negativo tambem falhar, parar e reportar.
espera_aceita: n/a

## P-04-2
tipo: CONSULTA
destinatario: fornecedor do equipamento de referencia inercial (equipe que escreveu o software)
pedido: Entre as variaveis convertidas para inteiro nessa funcao do software, quais tinham protecao contra valor fora da faixa e quais nao tinham, e qual foi a razao de nao proteger a variavel BH.
procedimento: n/a
espera_aceita: n/a

## P-04-3
tipo: FORMAL
destinatario: gestao do programa e comissao responsavel pelas revisoes formais de projeto e de qualificacao (solicitacao formal de registros)
pedido: Solicitacao formal dos registros das revisoes formais de projeto e de qualificacao do equipamento herdado e de seu software para o novo lancador: atas, escopo examinado, participantes, quem revisou de forma independente e o que ficou registrado sobre a necessidade de manter a funcao de alinhamento em voo e sobre a trajetoria do novo lancador.
procedimento: n/a
espera_aceita: T0+28d

## P-04-4
tipo: ARTEFATO
destinatario: documentos de projeto do software de voo do computador de bordo (especificacao e descricao da logica de falha)
pedido: A regra de comutacao entre o equipamento de referencia inercial ativo e o reserva e o que o computador de bordo especifica fazer quando os dois indicam falha ou enviam dado invalido, incluindo se existe algum modo degradado ou outra fonte de atitude.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
