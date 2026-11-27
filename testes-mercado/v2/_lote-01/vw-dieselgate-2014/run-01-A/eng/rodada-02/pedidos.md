# Pedidos - rodada 02
relogio_que_penso_ser: D+1

## P-02-1
tipo: TESTE
destinatario: laboratório universitário contratado (dinamômetro de chassi)
pedido: Ensaiar no dinamômetro de chassi o carro mais discrepante dos dois que emitem muito, executando o FTP-75 exatamente como na norma pública, com o analisador portátil Horiba instalado como na estrada e, ao mesmo tempo, a instrumentação do laboratório. Informar o resultado de NOx em g/km por bag e total (instrumentação do laboratório e portátil) e comparar com o limite e com o resultado dele na estrada.
procedimento: Partida a frio em célula a 20-30 °C, perfil de velocidade do FTP-75 idêntico ao público, sem desvios do motorista. Registrar zero e referência do portátil antes e depois. Calcular a razão portátil/laboratório e NOx total/limite. Critérios definidos antes: concordância portátil/laboratório dentro de 15% = medição ok; NOx total acima de 3x o limite no ensaio = o carro falha mesmo no ensaio (a certificação não seria reproduzida); abaixo do limite com folga = o carro cumpre o ensaio padrão mas falha na estrada.
espera_aceita: n/a

## P-02-2
tipo: TESTE
destinatario: laboratório universitário contratado (dinamômetro de chassi)
pedido: Logo depois do P-02-1, no mesmo carro e mesmo dinamômetro, repetir o FTP-75 com uma pequena perturbação do perfil: mesmos tempos, mas velocidades 10% maiores e acelerações 20% maiores em cada ponto, partida a frio igual. Informar o NOx total e por bag, e comparar com o do FTP-75 exato do P-02-1.
procedimento: Mesmo carro, mesma célula e temperatura, partida a frio idêntica, intervalo de repouso igual ao do P-02-1 para repetir a condição de partida. Critérios definidos antes: variação de NOx total maior que 3x entre o perfil exato e o perturbado = comportamento descontínuo (indício de reconhecimento do perfil); variação menor que 30% = comportamento contínuo (a diferença vem de outra coisa que não o perfil do ensaio); intermediário = inconclusivo.
espera_aceita: n/a

## P-02-3
tipo: ARTEFATO
destinatario: dados brutos da campanha (minha equipe/laboratório)
pedido: Para cada carro e cada rota, mostrar NOx em g/km agrupado por faixa de temperatura ambiente e por faixa de velocidade média, e informar se alguma combinação de temperatura e velocidade deixa os carros que emitem muito dentro ou perto do limite.
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: ARTEFATO
destinatario: registros de verificação do analisador portátil (relatório da campanha)
pedido: Informar os resultados das verificações de zero e de gás de referência do analisador portátil antes e depois de cada rota, para cada um dos três carros, e se o mesmo equipamento foi usado nos três.
procedimento: n/a
espera_aceita: n/a

## P-02-5
tipo: ARTEFATO
destinatario: ficha de cada veículo no relatório da campanha
pedido: Informar para cada um dos três carros: ano-modelo, quilometragem, histórico de manutenção e recalls, versão de software conhecida, nível do reagente do sistema de controle de NOx e qualquer luz de falha ou modo de emergência registrado durante as medições; e se algum carro foi alterado ou atualizado desde o início da campanha.
procedimento: n/a
espera_aceita: n/a

## P-02-6
tipo: CONSULTA
destinatario: área do regulador que executa os ensaios de confirmação em laboratório
pedido: Quais estratégias de funcionamento que alteram a eficácia do controle de NOx conforme a condição de operação (temperatura, velocidade, carga) a norma exige que o fabricante declare no pedido de certificação, e o regulador já verificou, por ensaio, se o veículo se comporta no ensaio como na estrada para esses modelos?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
