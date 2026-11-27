# Pedidos - rodada 06
relogio_que_penso_ser: D+38

## P-06-1
tipo: TESTE
destinatario: segundo laboratório independente contratado por mim
pedido: Repetir a medição de NOx na rota R3 com o carro A e com o carro C, usando um analisador portátil de outro modelo e outro fabricante, com técnicos diferentes, e informar o NOx em g/km de cada carro e a razão A/C, comparando com a razão da campanha original (A 1,505 e C 0,409).
procedimento: Rota R3 idêntica, motor aquecido, os dois carros um atrás do outro no mesmo dia, analisador independente com verificação de zero e span registrada antes e depois. Critérios definidos antes: se A ficar acima de 10x o limite com o equipamento independente, a medição original é confirmada (H1 refutada); se A ficar abaixo de 3x o limite, o equipamento original é o problema.
espera_aceita: n/a

## P-06-2
tipo: TESTE
destinatario: laboratório universitário contratado
pedido: Ler e registrar, com uma ferramenta de diagnóstico de mercado conectada ao carro B, os parâmetros do sistema de controle de NOx que o computador do carro expõe (estado do sistema, dosagem de ureia, temperaturas do sistema de escapamento) durante a rota R1 e durante o FTP-75 no dinamômetro, e informar se o estado do sistema de controle de NOx difere entre estrada e dinamômetro nos trechos de velocidade parecida.
procedimento: Registrar os parâmetros expostos em intervalos de 1 s em R1 e no FTP-75, alinhar por velocidade e temperatura, e comparar. Critérios definidos antes: se a dosagem de ureia ou o estado do sistema for claramente menor na estrada do que no dinamômetro em condições equivalentes, o controle está sendo reduzido na estrada; se forem equivalentes, a diferença está em outro lugar.
espera_aceita: n/a

## P-06-3
tipo: TESTE
destinatario: laboratório universitário contratado (dinamômetro de chassi)
pedido: Ensaiar o carro A no dinamômetro de chassi reproduzindo o perfil de velocidade por tempo da rota R3 gravado por GPS na campanha, com motor aquecido, e informar o NOx em g/km comparado a 1,505 g/km medido na estrada R3 e a 0,022 g/km do FTP-75.
procedimento: Usar o log de velocidade por GPS da rota R3 como perfil de dinamômetro, célula a 20-30 °C, motor aquecido, instrumentação do laboratório e portátil em paralelo. Critérios definidos antes: acima de 0,43 g/km (10x o limite) = o perfil da estrada reproduzido no dinamômetro explica a diferença (o ensaio padrão é que não cobre o perfil); abaixo de 0,13 g/km (3x o limite) = o perfil não explica e a diferença vem do ambiente ou de reconhecimento do ensaio.
espera_aceita: n/a

## P-06-4
tipo: FORMAL
destinatario: direção de conformidade do regulador (canal oficial, não o contato informal)
pedido: Submissão técnica formal: enviar o relatório da campanha (dados de estrada de três carros, ensaios do laboratório estadual dos dois carros do mesmo fabricante) e solicitar que o regulador (1) abra investigação sobre os dois modelos que emitem 8 a 35 vezes o limite, (2) requisite ao fabricante a documentação das estratégias auxiliares de controle e das versões de software, (3) ensaie em estrada sem aviso.
procedimento: n/a
espera_aceita: até D+60

## P-06-5
tipo: FORMAL
destinatario: fabricante dos carros A e B (engenharia de emissões, com cópia ao regulador)
pedido: Solicitação formal: fornecer os resultados dos ensaios em estrada que o próprio fabricante fez nos modelos A e B, e explicar tecnicamente por que dois sistemas de controle de NOx diferentes (armadilha no A e redução com ureia no B), com o mesmo motor, emitem muito acima do limite na estrada e abaixo no dinamômetro, enquanto o carro C com redução por ureia fica perto do limite na estrada.
procedimento: n/a
espera_aceita: até D+60

## P-06-6
tipo: CONSULTA
destinatario: especialista independente em emissões de motores diesel (universidade)
pedido: Que mecanismos técnicos poderiam fazer dois sistemas de controle de NOx diferentes, do mesmo fabricante e com o mesmo motor, emitirem muito na estrada e pouco no dinamômetro com ciclos padronizados, e quais ensaios discriminariam entre eles?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
