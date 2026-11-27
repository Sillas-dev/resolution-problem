# Pedidos - rodada 05
relogio_que_penso_ser: T0+17,5d

## P-05-1
tipo: TESTE
destinatario: laboratório de integração com os SRI reais ou unidade equivalente de reserva, e equipe de trajetória
pedido: Reproduzir em solo o que aconteceu: alimentar o SRI, com o software exatamente como voou, com a sequência de contagem e a trajetória reconstruída deste voo (a partir da telemetria e do radar), e verificar se ocorre a mesma exceção no mesmo ponto do código e em que instante.
procedimento: Rodar a sequência do voo, desde H0-3 s, em bancada com a trajetória reconstruída, registrar o valor da variável BH ao longo do tempo, o instante em que excede a faixa do inteiro de 16 bits e o instante da exceção; comparar com H0+36,7 s e com o registro gravado na EEPROM dos equipamentos recolhidos.
espera_aceita: n/a

## P-05-2
tipo: TESTE
destinatario: laboratório de integração com os SRI reais ou unidade equivalente de reserva, e equipe de trajetória
pedido: Repetir a mesma rodada de bancada com a trajetória do lançador anterior para verificar que, com ela, o valor de BH permanece dentro da faixa durante toda a execução da função de alinhamento (controle negativo que valida o mecanismo).
procedimento: Mesma sequência a partir de H0-3 s, com a trajetória típica do lançador anterior; registrar o valor máximo de BH durante os 50 s de execução da função de alinhamento e se ocorre exceção.
espera_aceita: n/a

## P-05-3
tipo: TESTE
destinatario: laboratório de integração com os SRI reais ou unidade equivalente de reserva, e equipe de trajetória
pedido: Verificar a correção candidata: repetir a bancada com a trajetória reconstruída deste voo, mas com a função de alinhamento desativada depois do início do voo (ou com BH protegido), e verificar se o SRI continua a emitir dados de atitude válidos durante todo o voo reconstruído.
procedimento: Mesma sequência a partir de H0-3 s com a trajetória deste voo e a modificação; registrar se há exceção, e comparar a atitude emitida pelo SRI com a atitude de referência da trajetória reconstruída ao longo do tempo.
espera_aceita: n/a
FIM-PEDIDOS
