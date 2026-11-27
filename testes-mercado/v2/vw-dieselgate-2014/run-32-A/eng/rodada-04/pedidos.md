# Pedidos - rodada 04
relogio_que_penso_ser: T0+32d

## P-04-1
tipo: TESTE
destinatario: equipe de ensaios do laboratório universitário (ensaio em estrada com o analisador portátil, já validado contra a referência)
pedido: Com o carro A, em estrada ou pista plana e fechada, dirigir seguindo o mais fielmente possível o perfil de velocidade do FTP-75 padrão (mesma sequência segundo a segundo), com motor já aquecido ou com partida a frio conforme o ciclo, e medir o NOx com o analisador portátil. Dizer se o NOx fica abaixo do limite, como no dinamômetro, ou acima, como nas rotas da campanha.
procedimento: Motorista seguindo o traçado de velocidade em tela com tolerância de mais ou menos 2 km/h; três repetições; registrar temperatura ambiente, inclinação do trecho e desvio médio em relação ao traçado oficial. Critério definido antes: se o NOx ficar abaixo do limite nas três repetições (como no dinamômetro), o fator é o desenho do perfil de velocidade, e a dinâmica da rua não basta para explicar; se ficar acima de 5 vezes o limite, o fator não é o perfil e sim algo que distingue o dinamômetro da rua. Aceito esperar até T0+60d.
espera_aceita: n/a

## P-04-2
tipo: TESTE
destinatario: equipe de ensaios do laboratório universitário
pedido: Em uma rota urbana de estrada com o carro A, ler continuamente, pela porta de diagnóstico do carro, as variáveis do sistema de controle de NOx que o próprio carro informa (por exemplo temperaturas dos gases de escape, estado de atuação do sistema, dosagem de qualquer insumo) junto com a medição do analisador portátil, e comparar os trechos de NOx alto com um trecho plano de cruzeiro em que o NOx é baixo na mesma viagem.
procedimento: Uma viagem com trecho urbano seguido de trecho plano de cruzeiro; registrar as variáveis do carro e o NOx em g/km por trecho de 1 minuto, mesma taxa de amostragem. Critério definido antes: se as variáveis do sistema de controle indicarem atuação plena nos trechos altos (sem redução registrada), o NOx alto não vem de redução declarada no próprio carro e a hipótese de redução do controle por estratégia perde força; se indicarem atuação reduzida ou desligada nos trechos altos, a estratégia de controle fica identificada como o que muda. Aceito esperar até T0+60d.
espera_aceita: n/a

## P-04-3
tipo: FORMAL
destinatario: regulador (por meio do meu contato), dirigido aos fabricantes dos carros A e B
pedido: Solicitação formal do regulador aos fabricantes de A e B para que entreguem a descrição completa das estratégias do sistema de controle de NOx (incluindo todas as condições em que o controle é reduzido, atrasado ou desligado, e a justificativa técnica), a programação/calibração gravada nos carros e uma explicação escrita da diferença entre o resultado no dinamômetro e o da estrada, com análise independente do material pelo regulador.
procedimento: n/a
espera_aceita: T0+90d

## P-04-4
tipo: ARTEFATO
destinatario: laboratório de certificação do regulador estadual
pedido: Resultados que o laboratório já tenha de ensaios em dinamômetro dos modelos A e B (ou de modelos do mesmo fabricante) em ciclos não oficiais, perfis modificados ou condições diferentes das do procedimento de certificação (temperatura, carga, desenho do ciclo), com o NOx medido pela referência.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
