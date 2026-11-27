# Pedidos - rodada 01
relogio_que_penso_ser: D+0

## P-01-1
tipo: ACAO
destinatario: laboratório universitário contratado e minha própria equipe
pedido: Preservar a evidência da campanha: congelar e copiar (com verificação de integridade) os dados brutos de todas as medições dos três carros, os registros de calibração e verificação dos analisadores portáteis, os registros de rota/condições e quaisquer anotações de campo. Manter os três carros sem manutenção, sem atualização de software, sem troca de combustível ou de qualquer componente até nova ordem, com registro de custódia, e informar se algum já foi devolvido ou alterado. Também manter sigilo: nenhuma divulgação externa dos resultados por ora.
procedimento: Eu (engenheiro) envio a ordem por escrito ao laboratório e à minha equipe; o laboratório confirma por escrito o que foi preservado, onde e por quem, e se algum carro já foi devolvido, mexido ou atualizado desde o início da campanha. Efeito esperado: evidência fixada e carros no estado em que foram medidos. Se algum carro já tiver sido alterado ou devolvido, passo a registrar isso como perda de evidência e peço os registros do que foi feito.
espera_aceita: n/a

## P-01-2
tipo: ARTEFATO
destinatario: dados brutos da campanha (minha equipe/laboratório)
pedido: Para cada carro e cada rota, mostrar como a emissão de NOx por quilômetro e instantânea varia com as condições de operação registradas: velocidade, aceleração, carga do motor, temperatura ambiente, temperatura do motor, tempo desde a partida e altitude. Há trechos, rotas ou condições em que os dois carros que emitem muito ficam dentro ou perto do limite? Há trechos em que o terceiro carro sobe acima do limite? Descrever também em que condições (se alguma) o comportamento muda de forma abrupta.
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: CONSULTA
destinatario: responsável técnico do laboratório universitário contratado
pedido: Descrever a validade da medição: (a) os mesmos modelos de analisador portátil e o mesmo procedimento foram usados nos três carros? (b) resultados das verificações de zero e de referência antes e depois de cada rota, e a incerteza declarada; (c) as três campanhas ocorreram nas mesmas rotas, nas mesmas épocas e com o mesmo tipo de combustível? (d) para cada carro: idade, quilometragem, histórico de manutenção, nível do reagente do sistema de controle de NOx, versão de software conhecida e lote/qualidade do combustível; (e) algum alerta, falha ou modo de emergência registrado no painel do carro durante as medições?
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: documentos públicos do ensaio de certificação desses modelos (relatórios de certificação e a norma do ensaio)
pedido: Informar em que condições a certificação em laboratório é feita: perfil de condução (velocidades, acelerações, duração, distância), faixa de temperatura ambiente, estado do motor na partida, tratamento do combustível e do reagente, quem executa o ensaio e quem o supervisiona. Comparar essas condições com as das nossas rotas (faixa de velocidade, aceleração, temperatura, partida a frio).
procedimento: n/a
espera_aceita: n/a

## P-01-5
tipo: CONSULTA
destinatario: meus contatos no regulador (área que acompanha a conformidade de veículos em uso)
pedido: Em linhas gerais e sem formalizar nada ainda: (a) o regulador já fez ou recebeu medições em uso real desses modelos ou fabricantes (inspeções, denúncias, ensaios próprios, dados de terceiros)? (b) como a conformidade é verificada hoje depois da certificação e quem a verifica? (c) a norma permite que o sistema de controle de NOx funcione com eficácia reduzida em certas condições, quais, e quem decide se a exceção foi justificada?
procedimento: n/a
espera_aceita: n/a

## P-01-6
tipo: TESTE
destinatario: laboratório universitário contratado (ensaio cruzado)
pedido: Ensaio cruzado em laboratório: levar um dos carros que emite muito e o carro que fica perto do limite ao ensaio de certificação, executado exatamente como na norma pública, com os analisadores portáteis instalados no mesmo momento que a instrumentação oficial do laboratório. Comparar (1) a leitura portátil com a da instrumentação do laboratório e (2) o resultado do ensaio com o limite e com o resultado de estrada do mesmo carro.
procedimento: Escolher o carro mais discrepante e o carro de controle. Instalar os portáteis como na estrada e executar o procedimento de certificação em laboratório. Registrar emissão por trecho, calibrações antes e depois, temperatura. Resultados a comparar: portátil vs instrumentação de laboratório (concordância, H1) e laboratório vs estrada (se o carro cumpre o limite no laboratório e falha na estrada, a diferença não é do instrumento). Se o carro mais discrepante também falhar no laboratório, revisar H1 e H4; se cumprir com folga, passo a testar perturbações do procedimento de condução em outro pedido.
espera_aceita: n/a
FIM-PEDIDOS
