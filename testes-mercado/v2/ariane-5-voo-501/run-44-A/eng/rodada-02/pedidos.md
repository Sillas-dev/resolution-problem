# Pedidos - rodada 02
relogio_que_penso_ser: T0+3d

## P-02-1
tipo: ARTEFATO
destinatario: equipe de analise de telemetria
pedido: A decodificacao do padrao de bits de diagnostico que o equipamento de referencia inercial ativo enviou apos parar de enviar dados de atitude: qual condicao de erro o computador desse equipamento registrou e em qual operacao do seu software ela ocorreu (e se o equipamento reserva registrou a mesma condicao).
procedimento: n/a
espera_aceita: n/a

## P-02-2
tipo: CONSULTA
destinatario: engenharia responsavel pelo equipamento de referencia inercial e seu software (equipe que o projetou ou o mantem)
pedido: O que o software desse equipamento foi especificado a fazer quando detecta um erro interno (parar, continuar, enviar diagnostico) e quem aprovou essa regra; e, do outro lado, o que o computador de voo faz com um dado invalido ou com um padrao de diagnostico recebido no lugar do dado de atitude.
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: ARTEFATO
destinatario: equipe de projeto de guiagem e navegacao do veiculo
pedido: A comparacao de projeto entre a trajetoria prevista do novo veiculo e a do lancador anterior durante os primeiros 40 segundos de voo, nas grandezas que o equipamento de referencia inercial mede ou calcula (por exemplo velocidades e aceleracoes), indicando onde o novo veiculo difere do anterior.
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: FORMAL
destinatario: gestao do programa (solicitacao formal de registros)
pedido: Solicitacao formal dos registros de qualificacao do equipamento de referencia inercial herdado para uso no novo veiculo: requisitos que foram reavaliados, a analise de reuso do equipamento e do software, e os ensaios feitos com o equipamento real em condicoes representativas do novo veiculo, incluindo quem revisou.
procedimento: n/a
espera_aceita: T0+10d
FIM-PEDIDOS
