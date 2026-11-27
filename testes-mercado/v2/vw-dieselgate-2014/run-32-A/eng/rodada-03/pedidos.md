# Pedidos - rodada 03
relogio_que_penso_ser: T0+4d

## P-03-1
tipo: TESTE
destinatario: laboratório de certificação do regulador estadual (o mesmo dinamômetro onde o analisador portátil foi comparado no carro B)
pedido: Ensaiar o carro B no dinamômetro reproduzindo, segundo a segundo, o perfil de velocidade registrado na rota urbana da campanha (a que deu NOx alto na estrada), com o motor e o pós-tratamento aquecidos como na rota, e medir o NOx com o sistema de referência de volume constante. Comparar com o NOx da mesma rota na estrada.
procedimento: Perfil velocidade x tempo extraído dos dados brutos da rota urbana, carga do dinamômetro ajustada pelos coeficientes de resistência do veículo declarados no laboratório. Três repetições, mesma temperatura ambiente do laboratório nas três. Resultado em g/km por repetição e razão sobre o limite. Critério definido antes: se o NOx no dinamômetro ficar acima da metade da razão sobre o limite medida na estrada, o NOx alto acompanha o perfil de condução; se ficar abaixo de um quinto, o carro emite pouco no dinamômetro mesmo com o perfil da rua, e a diferença vem do ambiente de ensaio ou de algo que distingue o ensaio da estrada. Aceito esperar até T0+10d.
espera_aceita: n/a

## P-03-2
tipo: TESTE
destinatario: laboratório de certificação do regulador estadual (mesmo dinamômetro)
pedido: Com o carro B, executar primeiro o NEDC sem alteração (repetindo a referência já obtida) e depois o mesmo NEDC com uma única alteração: o mesmo perfil de velocidade deslocado e ligeiramente modificado, de modo que as velocidades máximas e a duração fiquem as mesmas mas o desenho segundo a segundo deixe de coincidir com o ciclo oficial. Medir o NOx de cada execução com o sistema de referência de volume constante.
procedimento: Três repetições de cada versão (oficial e modificada), na mesma sessão e na mesma temperatura. Alteração aplicada: deslocar o início dos patamares em 20 s e variar as velocidades dos patamares em mais ou menos 10%, sem aumentar o pico. Resultado em g/km e razão sobre o limite. Critério definido antes: se o NOx da versão modificada ficar mais de 5 vezes acima do da versão oficial, o carro responde ao desenho do ciclo e não só às condições médias; se ficar dentro de 2 vezes, o ciclo oficial não é reconhecido como tal. Aceito esperar até T0+10d.
espera_aceita: n/a

## P-03-3
tipo: ARTEFATO
destinatario: contato no regulador (área que recebe os pedidos de certificação)
pedido: O documento que o fabricante de cada um dos carros A e B entregou ao regulador no pedido de certificação do modelo, descrevendo as estratégias do sistema de controle de emissões: em que condições de operação (temperatura, velocidade, carga, altitude, tempo de funcionamento) o controle de NOx é reduzido ou desligado, e a justificativa técnica dada.
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: TESTE
destinatario: laboratório de certificação do regulador estadual (mesmo dinamômetro)
pedido: Ensaiar o carro A no dinamômetro, executando o FTP-75 completo com partida a frio, e medir o NOx com o sistema de referência de volume constante, dizendo se cumpre o limite.
procedimento: Carro A sem manutenção, três repetições, resultado em g/km por repetição e razão sobre o limite. Critério definido antes: cumpre = abaixo do limite nas três repetições. Se violar, o comportamento difere do de B e a hipótese de estado do carro volta a ser considerada; se cumprir como B, o par A/B emite pouco no dinamômetro e muito na estrada. Aceito esperar até T0+10d.
espera_aceita: n/a
FIM-PEDIDOS
